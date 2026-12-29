"""Explicit agent-first lenses, protocol evidence and provider benchmark validation."""
from collections import Counter
from datetime import datetime

PROVIDERS=("ChatGPT","Claude","Gemini","Grok","Perplexity","Copilot")
AREAS={
 "ai_discovery":"AI search / discovery", "llm_content":"LLM-readable content",
 "provider_visibility":"AI provider visibility", "authority":"Brand authority / competition",
 "crawler_access":"Crawler access / indexing", "structured_data":"Structured data / product facts",
 "interoperability":"MCP / WebMCP / A2A", "api_discovery":"API / tool discovery",
 "commerce":"Agentic commerce", "browser_conversion":"Browser / conversion",
 "security":"Security / governance", "measurement":"AI traffic / analytics"}
PROTOCOLS=(
 ("llms","llms.txt","/llms.txt"),("llm_singular","llm.txt alias","/llm.txt"),
 ("llms_full","llms-full.txt","/llms-full.txt"),("index_markdown","Markdown page","/index.md"),
 ("index_html_markdown","Markdown HTML variant","/index.html.md"),("markdown_negotiation","Markdown negotiation","GET / Accept: text/markdown"),
 ("visitor_skill_index","Visitor skill index","/.well-known/agent-skills/index.json"),
 ("a2a_card","A2A Agent Card","/.well-known/agent-card.json"),("mcp_conventional","MCP conventional route","/mcp"),
 ("mcp_live","MCP live discovery","Declared endpoint only"),("webmcp","WebMCP registration","Rendered browser"),
 ("openapi","OpenAPI","/openapi.json"),("oauth_resource","OAuth protected resource","/.well-known/oauth-protected-resource"),
 ("x402","x402","Declared payment resource"),("agent_payment_protocols","AP2 / ACP","Declared payment documentation"),
 ("app_checkout","Ordinary checkout","Actual conversion journey"))
def area(f):
    i=f["id"]; d=f["dimension"]
    if i.startswith("provider:") or i=="blind_recommendations": return "provider_visibility"
    if i in ("robots","sitemap","provider_access","soft_404"): return "crawler_access"
    if i.startswith("page:") or i=="brand_visibility": return "ai_discovery"
    if i in ("llms","llm_singular","llms_full","index_markdown","index_html_markdown","markdown_negotiation","raw_html"): return "llm_content"
    if i in ("openapi","oauth_resource"): return "api_discovery"
    if i in ("visitor_skill_index","a2a_card","mcp_conventional","mcp_live","webmcp"): return "interoperability"
    if i in ("structured_data","sports_product","claim_ledger"): return "structured_data"
    if i in ("citation_analytics","traffic_governance","agent_measurement"): return "measurement"
    return {"discover":"ai_discovery","understand":"structured_data","recommend":"authority","interact":"browser_conversion","transact":"commerce","govern":"security"}[d]

def provider_rows(supplied):
    if not isinstance(supplied,list): raise ValueError("Provider runs must be an array")
    rows={}
    for r in supplied:
        if not isinstance(r,dict) or set(r)!={"provider","phase","status","prompt","observed_at","model","session","candidates","target_rank","citations","accuracy","notes"}: raise ValueError("Invalid provider run fields")
        if r["provider"] not in PROVIDERS or r["phase"] not in ("blind","named") or (r["provider"],r["phase"]) in rows: raise ValueError("Invalid or duplicate provider/phase")
        if r["status"] not in ("completed","incomplete","blocked","untested"): raise ValueError("Invalid provider status")
        for k in ("prompt","observed_at","model","session","accuracy","notes"):
            if r[k] is not None and not isinstance(r[k],str): raise ValueError("Invalid provider text field")
        for k in ("candidates","citations"):
            if not isinstance(r[k],list) or not all(isinstance(x,str) and x for x in r[k]): raise ValueError("Invalid provider list")
        if r["target_rank"] is not None and (type(r["target_rank"]) is not int or not 1<=r["target_rank"]<=len(r["candidates"])): raise ValueError("Invalid rank")
        if r["status"]=="completed":
            if not all(r[k] for k in ("prompt","observed_at","session","notes")) or not r["candidates"]: raise ValueError("Completed run requires prompt, timestamp, session, candidates and notes")
        elif r["target_rank"] is not None or r["accuracy"] is not None: raise ValueError("Incomplete run cannot be rated")
        if r["observed_at"] and datetime.fromisoformat(r["observed_at"].replace("Z","+00:00")).tzinfo is None: raise ValueError("Provider timestamp needs timezone")
        rows[(r["provider"],r["phase"])]=r
    return [rows.get((p,phase),dict(provider=p,phase=phase,status="untested",prompt=None,observed_at=None,model=None,session=None,candidates=[],target_rank=None,citations=[],accuracy=None,notes="Independent session not run.")) for p in PROVIDERS for phase in ("blind","named")]

def protocols(findings):
    by={f["id"]:f for f in findings}
    result=[]
    for id,label,endpoint in PROTOCOLS:
        fs=[by[id]] if id in by else [f for f in findings if id=="x402" and f["id"].startswith("x402:")]
        result.append(dict(id=id,label=label,endpoint=endpoint,status=fs[0]["status"] if len(fs)==1 else "review" if fs else "untested",findings=[f["id"] for f in fs],observation="; ".join(e["detail"] for f in fs for e in f["evidence"]) if fs else "No evidence captured."))
    return result
