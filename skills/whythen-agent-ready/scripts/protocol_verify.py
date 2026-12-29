"""Evidence-first protocol verification. No live payments, tool calls or state changes.

Public discovery uses previously captured HTTP evidence. Authenticated, stateful,
security and sandbox checks require independently supplied, scoped evidence. An
explicitly authorized stateless MCP tools/list request is the sole optional POST.
"""
import json
import http.client
from urllib.parse import urlsplit
import re
from datetime import datetime, timezone
from audit import target, resolve, PublicConnection, LIMIT

STAGES=("discovery","conformance","functionality","security","end_to_end")
OUTCOMES=("verified","failed","not_discovered","review","blocked","not_applicable")
# Each family has separate acceptance criteria and explicit prerequisite.
SPECS={
 "llms.txt":("llms","/llms.txt","https://llmstxt.org/","Markdown index shape, title and accurate links","Retrieve referenced content without JS","No confidential or misleading content","Independent provider retrieval"),
 "llm.txt":("llm_singular","/llm.txt","https://llmstxt.org/","Optional alias; valid text","Equivalent canonical index","No confidential content","Independent retrieval"),
 "llms-full.txt":("llms_full","/llms-full.txt","https://llmstxt.org/","Optional full text, valid representation","Factual completeness and working links","No private data","Independent retrieval"),
 "Markdown negotiation":("markdown","/ (Accept: text/markdown)","https://llmstxt.org/","Text/Markdown representation and Vary: Accept","Equivalent content to HTML","No private data","Independent retrieval"),
 "MCP":("mcp_conventional","/mcp (conventional only)","https://modelcontextprotocol.io/specification/2026-07-28/changelog","Version-matched JSON-RPC discovery and schema","Read-only tools/list and safe tool invocation","Auth, input validation, least privilege, denial and audit","Authorized fixture client workflow"),
 "WebMCP":(None,"Supported browser runtime","https://webmachinelearning.github.io/webmcp/","Inspect actual runtime registration and schema","Read-only fixture tool invocation","Consent, scope, error and side-effect controls","Authorized browser agent fixture"),
 "A2A":("a2a_card","/.well-known/agent-card.json","https://a2a-protocol.org/latest/specification/agent-card/","Version-matched card, interfaces, capabilities and skills","Safe fixture task/status flow","Identity, scope and task isolation","Authorized sandbox collaboration"),
 "Visitor skills":("visitor_skill_index","/.well-known/agent-skills/index.json","https://github.com/why-then/whythen-agent-ready","Valid declared index and referenced skills","Resolve and inspect approved skill documents","No secrets or untrusted instructions","Independent assistant fixture"),
 "OpenAPI":("openapi","/openapi.json","https://spec.openapis.org/oas/latest.html","Validate declared version and schema, operation scopes","Safe documented read-only operation","Auth, scopes, input and error handling","Authorized client fixture"),
 "OAuth metadata":("oauth_resource","/.well-known/oauth-protected-resource","https://www.rfc-editor.org/rfc/rfc9728","Validate protected-resource metadata and issuer","Authorized token flow against test client","Scope, audience, expiry and denial","Authorized sandbox client"),
 "x402":(None,"Declared payment resource, unsigned GET only","https://docs.cdp.coinbase.com/x402/how-it-works","Validate challenge, scheme, amount, network, recipient","Test quote/rejection/receipt in sandbox","Spend caps, expiry, replay, denial","Testnet or sandbox settlement; no real funds"),
 "AP2":(None,"Declared mandate integration","https://developers.googleblog.com/developers-guide-to-ai-agent-protocols/","Versioned mandate schemas and signed-intent evidence","Sandbox intent/payment mandate and receipt","Approval, caps, expiry, revocation and anti-replay","Sandbox authorized payment with receipt"),
 "ACP":(None,"Declared checkout integration","https://www.agenticcommerce.dev/docs/reference/checkout","Validate checkout and delegated payment contract","Sandbox create/read/update/cancel/complete","Credential isolation, idempotency, denial and consent","Sandbox order and receipt, no fulfillment"),
 "Ordinary checkout":(None,"Declared commercial flow","https://www.agenticcommerce.dev/docs","Accurate public offer, price, terms and destination","Authorized test checkout and cancellation","Consent, fraud handling, refund and access controls","Sandbox purchase without real charge")
}
def utc(): return datetime.now(timezone.utc).isoformat()
def row(outcome,source,observed_at,detail,acceptance):
    return dict(outcome=outcome,source=source,observed_at=observed_at,detail=detail,acceptance=acceptance)
def verify(raw, evidence=(), mcp=None):
    origin=raw["origin"]; target(origin); now=raw["utc"]; checks=raw["checks"]; result=[]
    for name,(key,path,spec,*criteria) in SPECS.items():
        c=checks.get(key,{}) if key else {}; status=c.get("status")
        source=origin.rstrip("/")+(path if path.startswith("/") else "")
        acceptance="Identify declared capability or explicitly record where it was not discovered."
        if name=="x402":
            challenges=[(k,v) for k,v in checks.items() if v.get("payment",{}).get("state")=="challenge_candidate"]
            malformed=[k for k,v in checks.items() if v.get("status")==402 or v.get("payment")]
            if challenges: outcome="review"; detail="Challenge candidate at "+", ".join(k for k,v in challenges)+". Verify scheme and terms separately."
            elif malformed: outcome="review"; detail="Payment signal without validated challenge candidate: "+", ".join(malformed)
            else: outcome="not_discovered"; detail="No payment challenge on "+str(len(checks))+" captured public GETs; no declared resource verified."
        elif key:
            if status in (404,410): outcome="not_discovered"; detail=f"HTTP {status} at tested path; no claim about other endpoints."
            elif status==200:
                valid=(c.get("llms_index_candidate") if key=="llms" else c.get("text_candidate") if key in ("llm_singular","llms_full") else c.get("representation_candidate") and c.get("vary_accept") if key=="markdown" else c.get("shape_candidate"))
                if valid: outcome="review"; detail="Candidate representation; full semantic/version validation required."
                elif c.get("media_type")=="text/html": outcome="not_discovered"; detail="HTTP 200 text/html instead of expected machine representation; may be fallback; not proof of origin-wide absence."
                else: outcome="review"; detail=f"HTTP 200 {c.get('media_type')}; no validated protocol representation."
            elif status in (401,403,405,429) or status and 300<=status<400: outcome="blocked";detail=f"HTTP {status}; no access/redirect followed; not absence."
            elif status is None: outcome="blocked";detail="No captured response; network/access or check not supplied."
            else: outcome="review";detail=f"HTTP {status}; investigate."
        else:
            outcome="blocked";detail="No declared endpoint or runtime evidence supplied; discovery requires owner documentation or inspection."
        stages={"discovery":row(outcome,source,now,detail,acceptance)}
        for stage,criterion in zip(STAGES[1:],criteria):
            stages[stage]=row("blocked",spec,now,"Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted.",criterion)
        result.append(dict(protocol=name,endpoint=path,specification=spec,stages=stages))
    by={x["protocol"]:x for x in result}
    if mcp:
        if set(mcp)!={"outcome","source","observed_at","detail"} or mcp["outcome"] not in OUTCOMES or not all(isinstance(v,str) and v.strip() for v in mcp.values()): raise ValueError("Invalid MCP evidence")
        u=urlsplit(mcp["source"])
        if u.scheme!="https" or u.hostname!=target(origin) or u.port not in (None,443) or u.username or u.password or u.query or u.fragment: raise ValueError("MCP evidence scope mismatch")
        if datetime.fromisoformat(mcp["observed_at"].replace("Z","+00:00")).tzinfo is None: raise ValueError("MCP timestamp requires timezone")
        # A tools/list response verifies only the scoped list check, never calls/security.
        by["MCP"]["stages"]["discovery"]=row(mcp["outcome"],mcp["source"],mcp["observed_at"],mcp["detail"],"Declared stateless MCP endpoint.")
        by["MCP"]["stages"]["conformance"]=row("review" if mcp["outcome"]=="verified" else mcp["outcome"],mcp["source"],mcp["observed_at"],mcp["detail"]+"; limited JSON-RPC/list shape validation, not complete conformance.","Version-matched response and schema.")
        by["MCP"]["stages"]["functionality"]=row("review" if mcp["outcome"]=="verified" else mcp["outcome"],mcp["source"],mcp["observed_at"],mcp["detail"]+"; no tool invocation.","Read-only tools/list plus authorized fixture call.")
    seen=set()
    for item in evidence:
        if set(item)!={"origin","protocol","stage","outcome","source","observed_at","detail","mode"} or item["origin"]!=origin or item["protocol"] not in by or item["stage"] not in STAGES or item["outcome"] not in OUTCOMES: raise ValueError("Invalid scoped protocol evidence")
        if item["mode"] not in ("public_inspection","authorized_sandbox","owner_decision") or not all(isinstance(item[k],str) and item[k].strip() for k in item): raise ValueError("Invalid evidence provenance")
        if datetime.fromisoformat(item["observed_at"].replace("Z","+00:00")).tzinfo is None: raise ValueError("Evidence timestamp requires timezone")
        if item["outcome"]=="not_applicable" and item["mode"]!="owner_decision": raise ValueError("Applicability needs owner decision")
        if item["stage"] in ("security","end_to_end","functionality") and item["outcome"]=="verified" and item["mode"]!="authorized_sandbox": raise ValueError("Advanced verification needs sandbox evidence")
        pair=(item["protocol"],item["stage"])
        if pair in seen: raise ValueError("Duplicate stage evidence")
        seen.add(pair)
        prev=by[pair[0]]["stages"][pair[1]]
        # Preserve automated evidence as part of record; cannot erase contradictory failure.
        if prev["outcome"]=="failed" and item["outcome"]=="verified": raise ValueError("Retest required for failed stage")
        by[pair[0]]["stages"][pair[1]]=row(item["outcome"],item["source"],item["observed_at"],"Prior observation: "+prev["detail"]+" | "+item["mode"]+": "+item["detail"],prev["acceptance"])
    return result

def mcp_list(origin,path,version):
    """One explicitly authorized stateless list request; never invoke tools."""
    if version!="2026-07-28": raise ValueError("Only verified stateless revision supported; use external sandbox evidence for legacy versions")
    if not re.fullmatch(r"/[A-Za-z0-9_/-]{1,160}",path) or "//" in path: raise ValueError("Explicit same-origin path required")
    host=target(origin); conn=PublicConnection(host,timeout=10);conn.ip=resolve(host)
    src=origin.rstrip("/")+path; now=utc()
    req={"jsonrpc":"2.0","id":1,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":version,"io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"WhyThenAgentReady","version":"0.7.0"}}}}
    try:
        conn.request("POST",path,body=json.dumps(req),headers={"Content-Type":"application/json","Accept":"application/json, text/event-stream","User-Agent":"WhyThenAgentReady/0.7"})
        r=conn.getresponse(); body=r.read(LIMIT+1)
        if r.status!=200 or len(body)>LIMIT or r.headers.get_content_type()!="application/json":
            return {"outcome":"blocked" if r.status in (401,403,404,405,429) or 300<=r.status<400 else "review","source":src,"observed_at":now,"detail":f"HTTP {r.status}; non-JSON, oversized or non-success response; SSE capture unsupported."}
        obj=json.loads(body)
        result=obj.get("result",{}) if isinstance(obj,dict) else {}; tools=result.get("tools") if isinstance(result,dict) else None
        valid=isinstance(obj,dict) and obj.get("jsonrpc")=="2.0" and type(obj.get("id")) is int and obj.get("id")==1 and "error" not in obj and isinstance(tools,list) and all(isinstance(t,dict) and isinstance(t.get("name"),str) and t["name"] and isinstance(t.get("inputSchema"),dict) and t["inputSchema"].get("type")=="object" for t in tools) and len(set(t["name"] for t in tools))==len(tools)
        return {"outcome":"verified" if valid else "review","source":src,"observed_at":now,"detail":f"Stateless {version} tools/list "+(f"returned {len(tools)} unique tool definitions; pagination {'present' if result.get('nextCursor') else 'not advertised'}" if valid else "did not return validated list structure; error or version mismatch possible")}
    except (OSError,http.client.HTTPException,ValueError,TypeError,AttributeError) as ex:
        return {"outcome":"blocked","source":src,"observed_at":now,"detail":"Request/parse failed: "+type(ex).__name__}
    finally: conn.close()
