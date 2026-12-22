"""Read-only public homepage checks. Python 3.10+, standard library."""
import argparse
import datetime
import http.client
import ipaddress
import json
import socket
import ssl
import sys
from graphlib import TopologicalSorter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
from xml.etree.ElementTree import fromstring, ParseError

LIMIT = 1024 * 1024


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

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ("html", "head", "body", "main", "title", "div", "p", "h1"):
            self.html = True
        if tag == "script" and a.get("type") == "application/ld+json":
            self.buffer = []
        if tag == "meta" and (a.get("name") or "").lower() == "robots":
            self.directives.append(a.get("content"))

    def handle_data(self, data):
        if self.buffer is not None:
            self.buffer.append(data)

    def handle_endtag(self, tag):
        if tag == "script" and self.buffer is not None:
            try:
                json.loads("".join(self.buffer))
                self.schemas.append("parsed")
            except (ValueError, RecursionError):
                self.schemas.append("invalid")
            self.buffer = None


def inspect(path, accept, status, headers, data):
    mime = headers.get_content_type()
    result = dict(status=status, media_type=mime, bytes_read=len(data))
    if status != 200 or len(data) > LIMIT:
        return dict(result, review="Check status or response size manually")
    body = data.decode("utf-8", "replace").strip()
    if path == "/":
        page = Page()
        page.feed(body)
        page.close()
        vary = ",".join(headers.get_all("Vary", [])).lower().split(",")
        result.update(vary_accept="accept" in map(str.strip, vary),
                      link_fields=len(headers.get_all("Link", [])),
                      x_robots=headers.get_all("X-Robots-Tag", []),
                      meta_robots=page.directives, json_ld=page.schemas,
                      representation_candidate=bool(body) and mime == accept and
                      (page.html == (accept == "text/html")))
    elif path == "/robots.txt":
        result.update(plain_text=mime == "text/plain",
                      sitemap_declarations=sum(line.lower().startswith("sitemap:")
                                               for line in body.splitlines()))
    else:
        try:
            if "<!" in body.replace("\x00", "").upper().replace("<!--", ""):
                raise ValueError
            result["sitemap_root"] = fromstring(body).tag.split("}")[-1] in ("urlset", "sitemapindex")
        except (ParseError, ValueError):
            result["sitemap_root"] = False
    return result


def audit(url):
    host = target(url)
    ip = resolve(host)
    checks = {}
    for name, path, accept in [
        ("html", "/", "text/html"), ("markdown", "/", "text/markdown"),
        ("robots", "/robots.txt", "text/plain"), ("sitemap", "/sitemap.xml", "application/xml")
    ]:
        conn = PublicConnection(host, timeout=10)
        conn.ip = ip
        try:
            conn.request("GET", path, headers={"Accept": accept, "User-Agent": "WhyThenAgentReady/0.1"})
            r = conn.getresponse()
            checks[name] = inspect(path, accept, r.status, r.headers, r.read(LIMIT + 1))
        except (OSError, http.client.HTTPException, ValueError, AssertionError) as exc:
            checks[name] = {"error": type(exc).__name__}
        finally:
            conn.close()
    return dict(origin=url, utc=datetime.datetime.now(datetime.timezone.utc).isoformat(), checks=checks)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url", nargs="?")
    parser.add_argument("--plan", action="store_true", help="Print agent workflow in dependency order")
    args = parser.parse_args()
    if args.plan:
        graph = json.loads((Path(__file__).resolve().parents[1] / "references/dag.json").read_text())
        for name in TopologicalSorter(graph).static_order():
            print(name, "<-", ", ".join(graph[name]) or "start")
    elif args.url:
        try:
            report = audit(args.url)
        except (OSError, ValueError) as exc:
            parser.error(str(exc))
        print(json.dumps(report, indent=2))
        sys.exit(int(any("error" in r for r in report["checks"].values())))
    else:
        parser.error("Supply a URL or --plan")
