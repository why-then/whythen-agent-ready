"""Read-only public agent readiness checks. Python 3.10+, standard library."""
import argparse
import hashlib
from framework import PROFILES, assess, read_lighthouse
from payments import inspect_payment
import datetime
import http.client
import ipaddress
import json
import re
import socket
import ssl
import sys
from graphlib import TopologicalSorter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
from xml.etree.ElementTree import fromstring, ParseError

LIMIT = 1024 * 1024
PROBES = (
    ("html", "/", "text/html"),
    ("markdown", "/", "text/markdown"),
    ("robots", "/robots.txt", "text/plain"),
    ("sitemap", "/sitemap.xml", "application/xml"),
    ("llms", "/llms.txt", "text/markdown, text/plain;q=0.9"),
    ("llm_singular", "/llm.txt", "text/markdown, text/plain;q=0.9"),
    ("llms_full", "/llms-full.txt", "text/markdown, text/plain;q=0.9"),
    ("index_markdown", "/index.md", "text/markdown, text/plain;q=0.9"),
    ("index_html_markdown", "/index.html.md", "text/markdown, text/plain;q=0.9"),
    ("visitor_skill_index", "/.well-known/agent-skills/index.json", "application/json"),
    ("a2a_card", "/.well-known/agent-card.json", "application/json"),
    ("openapi", "/openapi.json", "application/json"),
    ("oauth_resource", "/.well-known/oauth-protected-resource", "application/json"),
    ("mcp_conventional", "/mcp", "application/json, text/event-stream"),
    ("unregistered_path", "/.well-known/whythen-agent-ready-check-not-found", "text/html"),
)
# Documented provider product tokens, not spoofed user-agent requests.
BOTS = {
    "OAI-SearchBot": ("ChatGPT", "search"),
    "GPTBot": ("OpenAI", "training"),
    "ChatGPT-User": ("ChatGPT", "user-directed retrieval"),
    "Claude-SearchBot": ("Claude", "search"),
    "ClaudeBot": ("Anthropic", "training"),
    "Claude-User": ("Claude", "user-directed retrieval"),
    "Claude-Agent": ("Claude", "agentic browser"),
    "Googlebot": ("Google", "search"),
    "Google-Extended": ("Google", "AI content-use control"),
}


def target(url):
    u = urlsplit(url)
    if (u.scheme != "https" or not u.hostname or u.port not in (443, None)
            or u.username is not None or u.path not in ("", "/") or u.query or u.fragment):
        raise ValueError("Use a public HTTPS origin without credentials, paths or parameters")
    return u.hostname.encode("idna").decode()


def resolve(host):
    # Pin the public address used for transport. Keep TLS name verification.
    ips = [r[4][0] for r in socket.getaddrinfo(host, 443, socket.AF_INET, socket.SOCK_STREAM)]
    if not ips or any(not ipaddress.ip_address(x).is_global or
                      ipaddress.ip_address(x).is_multicast for x in ips):
        raise ValueError("Requires public IPv4 addresses")
    return ips[0]


class PublicConnection(http.client.HTTPSConnection):
    def connect(self):
        raw = socket.create_connection((self.ip, 443), timeout=10)
        self.sock = ssl.create_default_context().wrap_socket(raw, server_hostname=self.host)


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.html = False
        self.schemas = []
        self.buffer = None
        self.directives = []
        self.body_depth = 0
        self.skip_depth = 0
        self.body_words = 0
        self.headings = 0
        self.links = 0
        self.canonical = 0
        self.canonical_urls = []
        self.schema_summary = []
        self.markdown_alternate = 0
        self.describedby = 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ("html", "head", "body", "main", "title", "div", "p", "h1"):
            self.html = True
        if tag == "body":
            self.body_depth += 1
        if tag in ("script", "style", "template", "noscript"):
            self.skip_depth += 1
        if tag == "script" and a.get("type") == "application/ld+json":
            self.buffer = []
        if tag == "meta" and (a.get("name") or "").lower() in {
                "robots", "googlebot", "oai-searchbot", "claude-searchbot"}:
            self.directives.append(a.get("content"))
        if tag == "link":
            relations = (a.get("rel") or "").lower().split()
            self.canonical += int("canonical" in relations and bool(a.get("href")))
            if "canonical" in relations and a.get("href"):
                self.canonical_urls.append(a["href"][:500])
            self.markdown_alternate += int("alternate" in relations and
                                             a.get("type") == "text/markdown" and bool(a.get("href")))
            self.describedby += int("describedby" in relations and bool(a.get("href")))
        if self.body_depth and not self.skip_depth:
            self.headings += int(tag in ("h1", "h2", "h3"))
            self.links += int(tag == "a" and bool(a.get("href")))

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        self.handle_endtag(tag)

    def handle_data(self, data):
        if self.buffer is not None:
            self.buffer.append(data)
        if self.body_depth and not self.skip_depth:
            self.body_words += len(re.findall(r"\w+", data))

    def handle_endtag(self, tag):
        if tag == "body":
            self.body_depth = max(0, self.body_depth - 1)
        if tag in ("script", "style", "template", "noscript"):
            self.skip_depth = max(0, self.skip_depth - 1)
        if tag == "script" and self.buffer is not None:
            try:
                obj = json.loads("".join(self.buffer))
                self.schemas.append("parsed")
                items = obj if isinstance(obj, list) else obj.get("@graph", [obj]) if isinstance(obj, dict) else []
                for item in (items if isinstance(items, list) else []):
                    if isinstance(item,dict):
                        result = {k:item[k] for k in ("@type","operatingSystem") if isinstance(item.get(k),(str,list))}
                        for key, fields in (("offers",("price","priceCurrency","availability")),("aggregateRating",("ratingValue","ratingCount","reviewCount"))):
                            value=item.get(key)
                            if isinstance(value,dict):
                                result[key]={k:value[k] for k in fields if isinstance(value.get(k),(str,int,float))}
                        self.schema_summary.append(result)
            except (ValueError, RecursionError):
                self.schemas.append("invalid")
            self.buffer = None


def robots_groups(body):
    """Collect exact named groups and wildcard groups; no decision for other tokens."""
    groups, names, rules = [], [], []
    for raw in body.splitlines():
        field, sep, value = raw.split("#", 1)[0].partition(":")
        if not sep:
            continue
        field, value = field.strip().lower(), value.strip()
        if field == "user-agent" and value:
            if rules:
                groups.append((names, rules))
                names, rules = [], []
            names.append(value.lower())
        elif field in ("allow", "disallow") and names:
            rules.append((field, value))
    if names:
        groups.append((names, rules))
    return groups


def robots_indication(groups, token, path):
    """Advisory matching for the fixed ASCII probe paths; not provider access."""
    exact = [rules for names, rules in groups if token.lower() in names]
    wild = [rules for names, rules in groups if "*" in names]
    selected = exact or wild
    matches = []
    if sum(len(group) for group in selected) > 10000:
        return {"indication": "review", "group": "named" if exact else "wildcard"}
    for group in selected:
        for kind, pattern in group:
            if not pattern or not pattern.startswith("/"):
                continue
            # For non-ASCII or percent-encoded patterns avoid declaring a definitive decision.
            if "%" in pattern or not pattern.isascii() or len(pattern) > 512:
                return {"indication": "review", "group": "named" if exact else "wildcard"}
            anchored = pattern.endswith("$")
            core = pattern[:-1] if anchored else pattern
            # Bounded dynamic programming for wildcards; do not compile untrusted rules.
            positions = {0}
            for char in core:
                if char == "*":
                    positions = set(range(min(positions), len(path) + 1)) if positions else set()
                else:
                    positions = {i + 1 for i in positions if i < len(path) and path[i] == char}
                if not positions:
                    break
            if positions and (not anchored or len(path) in positions):
                matches.append((len(core.replace("*", "")), kind == "allow"))
    allowed = max(matches)[1] if matches else True
    return {"indication": "allowed" if allowed else "disallowed",
            "group": "named" if exact else "wildcard" if wild else "none"}


def provider_policy(body):
    groups = robots_groups(body)
    result = {}
    for token, (provider, purpose) in BOTS.items():
        result[token] = {
            "provider": provider, "purpose": purpose,
            "homepage": robots_indication(groups, token, "/"),
            "llms_txt": robots_indication(groups, token, "/llms.txt"),
        }
    result["Grok"] = {
        "provider": "xAI", "purpose": "web retrieval",
        "status": "untested",
        "note": "No verified provider crawler token in this toolkit; use independent web-enabled Grok test."
    }
    return result


def inspect(path, accept, status, headers, data):
    mime = headers.get_content_type()
    result = dict(status=status, media_type=mime, bytes_read=len(data), sha256=hashlib.sha256(data).hexdigest())
    if status == 402 or headers.get_all("PAYMENT-REQUIRED", []):
        result["payment"] = inspect_payment(status, headers, data)
    if status != 200 or len(data) > LIMIT:
        return dict(result, review="Check status or response size manually")
    body = data.decode("utf-8-sig", "replace").strip()
    result["body_nonempty"] = bool(body)
    if path == "/" or (accept == "text/html" and not path.endswith("-not-found")):
        page = Page()
        page.feed(body)
        page.close()
        vary = ",".join(headers.get_all("Vary", [])).lower().split(",")
        result.update(vary_accept="accept" in map(str.strip, vary),
                      link_fields=len(headers.get_all("Link", [])),
                      x_robots=headers.get_all("X-Robots-Tag", []),
                      meta_robots=page.directives, json_ld=page.schemas,
                      body_words=page.body_words, body_headings=page.headings,
                      body_links=page.links, canonical_links=page.canonical, canonical_urls=page.canonical_urls,
                      schema_summary=page.schema_summary,
                      markdown_alternate_links=page.markdown_alternate,
                      describedby_links=page.describedby,
                      representation_candidate=bool(body) and mime == accept and
                      (page.html == (accept == "text/html")))
    elif path == "/robots.txt":
        is_text = mime == "text/plain" and not re.match(r"(?is)^\s*(<!doctype|<html|<head|<body)", body)
        result.update(plain_text=is_text,
                      sitemap_declarations=sum(line.lower().startswith("sitemap:")
                                               for line in body.splitlines()))
        if is_text:
            result["provider_policy_indications"] = provider_policy(body)
            result["policy_caveat"] = "Fixed-path robots rules only; provider-specific implementation, noindex, WAF and IP access not verified."
    elif path == "/sitemap.xml":
        try:
            if "<!" in body.replace("\x00", "").upper().replace("<!--", ""):
                raise ValueError
            result["sitemap_root"] = fromstring(body).tag.split("}")[-1] in ("urlset", "sitemapindex")
        except (ParseError, ValueError):
            result["sitemap_root"] = False
    elif path.endswith((".txt", ".md")):
        text_candidate = bool(body) and mime in ("text/plain", "text/markdown") and not re.match(
            r"(?is)^\s*(<!doctype|<html|<head|<body)", body)
        result.update(text_candidate=text_candidate,
                      markdown_h1=bool(re.search(r"(?m)^#\s+\S", body)) if text_candidate else False,
                      markdown_links=len(re.findall(r"(?m)^\s*[-*]\s+\[[^\]\n]+\]\([^\)\n]+\)", body)) if text_candidate else 0)
        if path == "/llms.txt":
            result["llms_index_candidate"] = text_candidate and result["markdown_h1"]
        elif path == "/llm.txt":
            result["note"] = "Singular alias diagnostic only; /llms.txt is the proposed convention."
    elif path == "/mcp":
        result["note"] = "Conventional path GET diagnostic only; no universal MCP URL; no initialize, session, tool list or execution attempted."
    elif path.endswith(".json") or path == "/.well-known/oauth-protected-resource":
        try:
            obj = json.loads(body) if mime == "application/json" or mime.endswith("+json") else None
            result["json_object_candidate"] = isinstance(obj, dict)
            result["shape_candidate"] = isinstance(obj, dict) and isinstance(obj.get("skills"), list)
            if path == "/openapi.json":
                result["shape_candidate"] = isinstance(obj,dict) and isinstance(obj.get("openapi"),str) and isinstance(obj.get("paths"),dict)
            elif path == "/.well-known/oauth-protected-resource":
                result["shape_candidate"] = isinstance(obj,dict) and isinstance(obj.get("resource"),str)
            elif path.endswith("agent-card.json"):
                result["shape_candidate"] = result["shape_candidate"] and isinstance(obj.get("name"), str)
        except (ValueError, RecursionError):
            result.update(json_object_candidate=False, shape_candidate=False)
        result["note"] = "Optional discovery metadata; not protocol, schema or tool execution validation."
    elif path.endswith("-not-found"):
        result["soft_404_candidate"] = status == 200
    return result


def audit(url, profile="general", pages=(), lighthouse=None, payment_paths=()):
    host = target(url)
    ip = resolve(host)
    checks = {}
    extra = []
    for path in pages:
        if not re.fullmatch(r"/[A-Za-z0-9_/-]{1,160}",path) or "//" in path:
            raise ValueError("Use explicit public page paths without queries, fragments or encoded characters")
        extra.append(("page:"+path,path,"text/html"))
    if len(payment_paths)>5:
        raise ValueError("At most five explicit declared public payment paths")
    for path in payment_paths:
        if not re.fullmatch(r"/[A-Za-z0-9_/-]{1,160}",path) or "//" in path:
            raise ValueError("Use explicit same-origin public GET payment paths without credentials, queries or fragments")
        extra.append(("payment:"+path,path,"application/json"))
    if len(pages)>10:
        raise ValueError("At most ten explicit public pages")
    for name, path, accept in PROBES+tuple(extra):
        conn = PublicConnection(host, timeout=10)
        conn.ip = ip
        try:
            conn.request("GET", path, headers={"Accept": accept, "User-Agent": "WhyThenAgentReady/0.7"})
            r = conn.getresponse()
            checks[name] = inspect(path, accept, r.status, r.headers, r.read(LIMIT + 1))
        except (OSError, http.client.HTTPException, ValueError, AssertionError) as exc:
            checks[name] = {"error": type(exc).__name__}
        finally:
            conn.close()
    return dict(origin=url, utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
                schema_version=5, checks=checks, framework=assess(checks,profile,lighthouse))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url", nargs="?")
    parser.add_argument("--profile", choices=sorted(PROFILES), default="general")
    parser.add_argument("--page", action="append", default=[], help="Explicit public same-origin page path (max ten)")
    parser.add_argument("--lighthouse-json", type=Path, help="Import a local Lighthouse report for the audited URL")
    parser.add_argument("--payment-path", action="append", default=[], help="Owner-approved declared public GET payment endpoint; unsigned request only, max five")
    parser.add_argument("--plan", action="store_true", help="Print agent workflow in dependency order")
    args = parser.parse_args()
    if args.plan:
        graph = json.loads((Path(__file__).resolve().parents[1] / "references/dag.json").read_text())
        for name in TopologicalSorter(graph).static_order():
            print(name, "<-", ", ".join(graph[name]) or "start")
    elif args.url:
        try:
            report = audit(args.url,args.profile,args.page,read_lighthouse(args.lighthouse_json,args.url) if args.lighthouse_json else None,args.payment_path)
        except (OSError, ValueError) as exc:
            parser.error(str(exc))
        print(json.dumps(report, indent=2))
        sys.exit(int(any("error" in r for r in report["checks"].values())))
    else:
        parser.error("Supply a URL or --plan")
