"""Evidence-based profiles and interpretation; no network or production actions."""
import json
from pathlib import Path

DIMENSIONS = ("discover","understand","recommend","interact","transact","govern")

PROFILES = json.loads((Path(__file__).resolve().parents[1] / "references/profiles.json").read_text())

def finding(id, dimension, state, evidence, priority=None, action=None):
    return dict(id=id, dimension=dimension, state=state, evidence=evidence,
                priority=priority, action=action)

def assess(checks, profile="general", lighthouse=None):
    """Only mark observations supported by the input. Never infer agent access or rank."""
    out = []
    def add(id, dim, state, evidence, priority=None, action=None):
        out.append(finding(id, dim, state, evidence, priority, action))
    def probe(key, dim, valid, required, action):
        c = checks.get(key, {})
        s = c.get("status")
        if not c or "error" in c or s is None or s >= 500 or s in (401, 403, 429) or 300 <= s < 400:
            state = "review" if s else "untested"
        elif s == 200 and valid(c):
            state = "observed"
        elif s in (404,410) and not required:
            state = "optional_absent"
        else:
            state = "finding" if required else "review"
        add(key,dim,state,{"status":s,"media_type":c.get("media_type")},
            "P1" if state == "finding" else "P2" if state == "review" else None,
            action if state in ("finding","review") else None)
    probe("robots","discover",lambda c:c.get("plain_text"),True,"Verify crawler policy and declared sitemap.")
    probe("sitemap","discover",lambda c:c.get("sitemap_root"),True,"Serve real XML with canonical public URLs.")
    probe("llms","understand",lambda c:c.get("llms_index_candidate"),False,"If intended, serve a curated Markdown index; otherwise return 404.")
    if out[-1]["state"]=="review": out[-1]["priority"]="P1"
    for key in ("llm_singular","llms_full","index_markdown","index_html_markdown"):
        probe(key,"understand",lambda c:c.get("text_candidate"),False,"Optional resource; serve valid content or truthful 404.")
    for key in ("visitor_skill_index","a2a_card","openapi","oauth_resource"):
        if key in checks:
            probe(key,"interact",lambda c:c.get("shape_candidate"),False,"Only expose metadata for a real, approved service; otherwise return 404.")
    if "mcp_conventional" in checks:
        c=checks["mcp_conventional"]
        add("mcp_conventional","interact","review" if c.get("status") is not None else "untested",
            {"status":c.get("status"),"media_type":c.get("media_type"),"method":"GET /mcp diagnostic; no universal MCP discovery URL, no protocol negotiation."},
            "P2","Find approved declared MCP endpoint, if useful; verify transport and read-only tool discovery in a separate authorized test.")
    for id,dim,method in (
        ("mcp_live","interact","Declared endpoint and authorized MCP initialize/tools/list needed; no tool invocation."),
        ("webmcp","interact","Rendered browser registration/tool inspection required; source snippets alone are not proof."),
        ("provider_access","discover","Provider-specific access requires verified identity and operator logs, not robots policy alone."),
        ("app_checkout","transact","Review appropriate install, booking or checkout flow; no transaction."),
        ("agent_measurement","govern","Verify first-party agent traffic, attribution and business outcomes."),
    ):
        add(id,dim,"untested",{"method":method})
    h = checks.get("html", {})
    if h.get("status") == 200 and "body_words" in h:
        empty = h.get("body_words",0)==0
        add("raw_html","understand","finding" if empty else "observed",
            {k:h.get(k) for k in ("body_words","body_headings","body_links","canonical_urls","schema_summary")},
            "P1" if empty else None,"Ensure essential public content is available in initial HTML." if empty else None)
        add("structured_data","understand","review" if h.get("schema_summary") or "invalid" in h.get("json_ld",[]) else "untested",
            h.get("schema_summary",[]),"P1","Compare declared facts, offers, ratings, availability and identity against rendered pages and authoritative terms.")
        for key,c in checks.items():
            if key.startswith("page:") and c.get("status")==200 and h.get("sha256") and c.get("sha256")==h.get("sha256"):
                add(key,"discover","review",{"same_response_as_homepage":True},"P1","Verify rendered route and route-specific canonical/metadata; consider prerendering.")
    else:
        add("raw_html","understand","untested",{"status":h.get("status")})
    missing = checks.get("unregistered_path",{})
    add("soft_404","discover","finding" if missing.get("status")==200 else "observed" if missing.get("status")==404 else "review",
        {"status":missing.get("status"),"same_response_as_homepage":bool(h.get("sha256") and h["sha256"]==missing.get("sha256"))},
        "P1" if missing.get("status")==200 else None,"Return a truthful status for confirmed absent paths.")
    m=checks.get("markdown",{})
    add("markdown_negotiation","understand","observed" if m.get("representation_candidate") and m.get("vary_accept") else "review",
        {"status":m.get("status"),"representation_candidate":m.get("representation_candidate"),"vary_accept":m.get("vary_accept")},
        "P2","Optional: serve equivalent Markdown with Vary: Accept if negotiation is implemented.")
    # Never infer payment support from ordinary HTTP 200 or file presence.
    payment_observations = [(key,c) for key,c in checks.items() if key.startswith("payment:") or "payment" in c]
    for key,c in payment_observations:
        p = c.get("payment",{})
        state = "observed" if p.get("state") == "challenge_candidate" else "review"
        add("x402:"+key,"transact",state,{"status":c.get("status"),"challenge":p},
            "P2" if state=="review" else None,"Review declared endpoint; verify authorized sandbox flow separately.")
    if not payment_observations:
        add("x402","transact","untested",{"method":"No declared payment GET endpoint supplied; no x402 challenge observed on tested URLs."})
    # Profile topics deliberately remain untested until evidence is collected.
    for item in PROFILES[profile]["manual"]:
        add(item["id"],item["dimension"],"untested",{"method":item["method"]})
    add("lighthouse","interact","review" if lighthouse else "untested",lighthouse or {"method":"Import a Lighthouse JSON report for this same URL; inspect agentic browsing, accessibility, CLS and tool registration."})
    return {"profile":profile,"findings":out,"summary":{s:sum(x["state"]==s for x in out)
            for s in ("observed","finding","review","optional_absent","untested")},
            "maturity":{d:{"level":None,"reason":"Manual evidence and acceptance checks required"} for d in DIMENSIONS}}

def read_lighthouse(path, origin):
    """Import local report only; verify origin and preserve unavailable categories."""
    from urllib.parse import urlsplit
    r=json.loads(Path(path).read_text())
    requested=urlsplit(r.get("requestedUrl",""))
    expected=urlsplit(origin)
    final=urlsplit(r.get("finalDisplayedUrl",r.get("finalUrl","")))
    def key(u): return (u.scheme,u.hostname,u.port or 443,u.path or "/",u.query)
    if key(requested)!=key(expected) or key(final)!=key(expected):
        raise ValueError("Lighthouse requested/final URL differs from audit URL")
    categories={k:{"score":v.get("score"),"title":v.get("title")} for k,v in r.get("categories",{}).items()
                if k in ("accessibility","seo","performance","best-practices","agentic-browsing") or "agent" in k}
    audits={k:{"score":v.get("score"),"scoreDisplayMode":v.get("scoreDisplayMode"),"numericValue":v.get("numericValue")}
            for k,v in r.get("audits",{}).items() if k in ("cumulative-layout-shift","label","button-name","link-name","aria-valid-attr")
            or any(x in k for x in ("webmcp","llms-txt","agentic"))}
    return {"version":r.get("lighthouseVersion"),"fetchTime":r.get("fetchTime"),"categories":categories,"audits":audits,
            "runtime_error":bool(r.get("runtimeError")),"agentic_category_present":any("agent" in k for k in categories)}
