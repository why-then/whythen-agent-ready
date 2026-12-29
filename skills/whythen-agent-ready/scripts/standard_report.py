"""Normalize raw audit evidence, validate one report, and render JSON/MD/CSV/HTML.

No network, no mutations outside selected output directory, no score invented for
untested areas. Standard library only.
"""
import argparse
import csv
import html
import json
import math
from collections import Counter
from pathlib import Path
from urllib.parse import urlsplit
from framework import DIMENSIONS
from scorecards import AREAS, area, provider_rows, protocols

ROOT = Path(__file__).resolve().parents[1]
VERSION = "0.6.0"
STATUSES = ("pass","fail","review","untested","optional_absent","not_applicable")
SECTIONS = ("executive-summary","business-profile","readiness-assessment","technical-audit",
            "ai-visibility","competitor-analysis","agent-interoperability","transaction-readiness",
            "security-governance","prioritized-backlog","implementation-roadmap","verification")
LEGACY_SECTIONS=SECTIONS
LABELS = dict(zip(SECTIONS, ("Executive summary","Business profile","Readiness assessment","Technical audit",
    "AI visibility","Competitor analysis","Agent interoperability","Transaction readiness",
    "Security and governance","Prioritized backlog","Implementation roadmap","Verification")))
LEGACY_LABELS=LABELS.copy()
LABELS["provider-scorecard"]="Independent AI provider scorecard"
LABELS["protocol-matrix"]="Agent protocol readiness matrix"
SECTIONS=SECTIONS[:5]+("provider-scorecard","protocol-matrix")+SECTIONS[5:]
STATE_MAP = {"observed":"pass","finding":"fail","review":"review","untested":"untested","optional_absent":"optional_absent"}

def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))

def origin_key(url):
    u=urlsplit(url)
    if u.scheme!="https" or not u.hostname or u.username is not None or u.password is not None or u.query or u.fragment or u.path not in ("","/"):
        raise ValueError("Expected public HTTPS origin")
    return (u.scheme,u.hostname,u.port or 443)

def section_for(id, dim):
    if id == "competitor_intelligence": return "competitor-analysis"
    if dim == "recommend" or id == "brand_visibility": return "ai-visibility"
    if dim == "transact": return "transaction-readiness"
    if dim == "govern": return "security-governance"
    if dim == "interact": return "agent-interoperability"
    return "technical-audit"

def metrics(findings):
    def m(rows):
        c=Counter(x["status"] for x in rows)
        n=c["pass"]+c["fail"]
        eligible=sum(c[s] for s in STATUSES if s not in ("optional_absent","not_applicable"))
        reviewed=n+c["review"]
        return {"counts":{s:c[s] for s in STATUSES},"determinate":n,"eligible":eligible,
                "pass_rate":round(100*c["pass"]/n,1) if n else None,
                "coverage":round(100*reviewed/eligible,1) if eligible else None}
    return {"overall":m(findings),"dimensions":{d:m([f for f in findings if f["dimension"]==d]) for d in DIMENSIONS}}

def area_metrics(findings):
    return {k:metrics([f for f in findings if area(f)==k])["overall"] for k in AREAS}

def normalize(raw, manual=None, previous=None):
    origin_key(raw["origin"])
    if raw.get("schema_version") not in (4,5): raise ValueError("Expected raw audit schema v4/v5")
    profile=raw["framework"]["profile"]
    manual=manual or {}
    if manual and (origin_key(manual["origin"]) != origin_key(raw["origin"]) or manual["profile"] != profile or manual["audit_utc"] != raw["utc"]):
        raise ValueError("Manual evidence must match origin, profile and exact audit timestamp")
    rows={}
    for r in raw["framework"]["findings"]:
        status=STATE_MAP[r["state"]]
        # A shape candidate is not an end-to-end pass. Retain it as review.
        if status=="pass" and (r["id"].startswith("x402:") or r["id"] in ("visitor_skill_index","a2a_card","openapi","oauth_resource","llms","llm_singular","llms_full","index_markdown","index_html_markdown")):
            status="review"
        f={"id":r["id"],"dimension":r["dimension"],"section":section_for(r["id"],r["dimension"]),
           "status":status,"priority":r["priority"],"title":r["id"].replace("_"," ").replace("page:","Page "),
           "evidence":[{"method":"automated","source":raw["origin"],"observed_at":raw["utc"],
                        "detail":json.dumps(r["evidence"],ensure_ascii=False,separators=(",",":"))}],
           "action":r["action"],"impact":None,"owner":None,"effort":None,
           "dependencies":[],"acceptance":None,"rollback":None,"phase":None}
        if status in ("pass","untested","optional_absent","not_applicable"): f["priority"]=None
        if status in ("fail","review"):
            f["priority"]=f["priority"] or "P2"
            f["action"]=f["action"] or "Review this observation against its scoped acceptance criteria."
        if f["id"] in rows: raise ValueError("Duplicate raw finding ID")
        rows[f["id"]]=f
    manual_ids=set()
    for f in manual.get("findings",[]):
        if f["id"] in manual_ids: raise ValueError("Duplicate manual finding ID")
        manual_ids.add(f["id"])
        if f["id"] in rows and rows[f["id"]]["status"] not in ("untested","review"):
            raise ValueError("Manual evidence cannot replace a determinate check; add a distinct finding")
        if f["id"] in rows and rows[f["id"]]["dimension"] != f["dimension"]:
            raise ValueError("Manual override dimension differs")
        if f["id"] in rows:
            f={**f,"evidence":rows[f["id"]]["evidence"]+f["evidence"]}
        rows[f["id"]]=f
    editable={"title","impact","owner","effort","dependencies","acceptance","rollback","phase","action"}
    for id,fields in manual.get("ticket_enrichment",{}).items():
        if id not in rows or rows[id]["status"] not in ("fail","review") or not set(fields)<=editable:
            raise ValueError("Invalid ticket enrichment: "+id)
        rows[id].update(fields)
    providers=provider_rows(manual.get("provider_runs",[]))
    # Provider observations are separately scored only for completed unbranded runs.
    for p in providers:
        if p["phase"]!="blind": continue
        id="provider:"+p["provider"]
        if id in rows: raise ValueError("Reserved provider finding ID")
        status="review" if p["status"]=="incomplete" else "untested" if p["status"]!="completed" else "pass" if p["target_rank"] is not None else "fail"
        rows[id]={"id":id,"dimension":"recommend","section":"ai-visibility","status":status,
            "priority":"P1" if status=="fail" else "P2" if status=="review" else None,
            "title":p["provider"]+" independent blind shortlist",
            "evidence":[{"method":"other","source":p["session"] or p["provider"],"observed_at":p["observed_at"] or raw["utc"],"detail":json.dumps(p,ensure_ascii=False)}],
            "action":"Repeat a complete unbranded, web-enabled test and verify the cited evidence." if status in ("fail","review") else None,
            "impact":None,"owner":None,"effort":None,"dependencies":[],"acceptance":None,"rollback":None,"phase":None}
    findings=list(rows.values())
    report={"schema_version":"2.0.0","toolkit_version":VERSION,"origin":raw["origin"],"audit_utc":raw["utc"],
            "profile":profile,"business":manual.get("business",{"name":None,"audience":None,"goal":None,"model":None}),
            "scope":{"http_probes":len(raw["checks"]),"http_responses":sum("status" in x for x in raw["checks"].values()),
                     "read_only":True,"agent_first":"Humans and authorized agents are first-class users. Prioritize discoverability, accurate retrieval, safe action, optional transactions and governance."},
            "findings":findings,"metrics":metrics(findings),"area_metrics":area_metrics(findings),"providers":providers,"protocols":protocols(findings),
            "sections":[{"id":id,"title":LABELS[id]} for id in SECTIONS],
            "competitors":manual.get("competitors",[]),"buyer_intents":manual.get("buyer_intents",[]),
            "limitations":manual.get("limitations",["Public HTTP baseline only; rendered and independent provider tests pending."]),
            "comparison":None}
    if previous:
        validate(previous)
        if origin_key(previous["origin"])!=origin_key(report["origin"]) or previous["profile"]!=profile:
            raise ValueError("Previous report must match origin and profile")
        old={x["id"]:x for x in previous["findings"]}
        matched=[{"id":x["id"],"before":old[x["id"]]["status"],"after":x["status"]}
                 for x in findings if x["id"] in old and old[x["id"]]["dimension"]==x["dimension"]]
        report["comparison"]={"previous_utc":previous["audit_utc"],"matched":matched,
                               "new_ids":[x["id"] for x in findings if x["id"] not in old],
                               "removed_ids":[x for x in old if x not in rows]}
    validate(report)
    return report

def schema_check(value,schema,path="$"):
    """Validate the deliberately small JSON Schema subset used by the shipped schemas."""
    if "$ref" in schema:
        ref=schema["$ref"]
        if ref!="finding.schema.json": raise ValueError("Unknown local schema ref")
        return schema_check(value,load(ROOT/"schemas"/ref),path)
    types=schema.get("type")
    types=[types] if isinstance(types,str) else types or []
    checks={"object":lambda: isinstance(value,dict),"array":lambda:isinstance(value,list),
            "string":lambda:isinstance(value,str),"null":lambda:value is None,
            "integer":lambda:type(value) is int,"number":lambda:type(value) in (int,float) and math.isfinite(value),
            "boolean":lambda:type(value) is bool}
    if types and not any(checks[t]() for t in types): raise ValueError(path+" has wrong type")
    if "enum" in schema and value not in schema["enum"]: raise ValueError(path+" has invalid enum")
    if "const" in schema and (type(value) is not type(schema["const"]) or value!=schema["const"]): raise ValueError(path+" has wrong constant")
    if isinstance(value,dict):
        props=schema.get("properties",{})
        for k in schema.get("required",[]):
            if k not in value: raise ValueError(path+" missing "+k)
        for k,v in value.items():
            if k in props: schema_check(v,props[k],path+"."+k)
            elif schema.get("additionalProperties") is False: raise ValueError(path+" unexpected "+k)
    if isinstance(value,list):
        if len(value)<schema.get("minItems",0): raise ValueError(path+" empty array")
        for i,x in enumerate(value):
            if "items" in schema: schema_check(x,schema["items"],f"{path}[{i}]")
    if isinstance(value,str) and len(value)<schema.get("minLength",0): raise ValueError(path+" empty string")
    if type(value) in (int,float):
        if not math.isfinite(value) or value<schema.get("minimum",-math.inf) or value>schema.get("maximum",math.inf):
            raise ValueError(path+" invalid number")

def validate(report):
    from datetime import datetime
    legacy=report.get("schema_version")=="1.0.0"
    schema_check(report,load(ROOT/"schemas"/("audit-v1.schema.json" if legacy else "audit.schema.json")))
    origin_key(report["origin"])
    if [x["id"] for x in report["sections"]]!=list(LEGACY_SECTIONS if legacy else SECTIONS): raise ValueError("Unexpected section order")
    if [x["title"] for x in report["sections"]]!=[LABELS[id] for id in (LEGACY_SECTIONS if legacy else SECTIONS)]: raise ValueError("Unexpected section titles")
    ids=[x["id"] for x in report["findings"]]
    if len(ids)!=len(set(ids)): raise ValueError("Duplicate finding IDs")
    if report["metrics"]!=metrics(report["findings"]): raise ValueError("Metrics do not match findings")
    if not legacy:
        if report["area_metrics"]!=area_metrics(report["findings"]): raise ValueError("Area metrics do not match findings")
        if report["providers"]!=provider_rows(report["providers"]): raise ValueError("Provider rows missing or out of order")
        if report["protocols"]!=protocols(report["findings"]): raise ValueError("Protocol matrix does not match findings")
        by={f["id"]:f for f in report["findings"]}
        for p in report["providers"]:
            if p["phase"]!="blind": continue
            status="review" if p["status"]=="incomplete" else "untested" if p["status"]!="completed" else "pass" if p["target_rank"] is not None else "fail"
            if by.get("provider:"+p["provider"],{}).get("status")!=status: raise ValueError("Provider finding disagrees with scorecard")
    def timestamp(v):
        t=datetime.fromisoformat(v.replace("Z","+00:00"))
        if t.tzinfo is None: raise ValueError("Timestamp requires timezone")
    timestamp(report["audit_utc"])
    for f in report["findings"]:
        if f["section"] not in SECTIONS: raise ValueError("Unknown section")
        if f["status"] in ("fail","review") and (not f["action"] or not f["priority"]):
            # Some imported review signals (Lighthouse) need an action before report publication.
            raise ValueError("Action and priority required for issue: "+f["id"])
        if f["status"]=="not_applicable" and not any(e["method"]=="owner_decision" for e in f["evidence"]):
            raise ValueError("Not applicable requires owner decision evidence")
        for e in f["evidence"]: timestamp(e["observed_at"])
    return report

def e(v): return html.escape(str(v if v is not None else "—"),quote=True)
def md(v): return e(v).replace("|","&#124;").replace("\n"," ").replace("\r"," ").replace("[","&#91;").replace("]","&#93;").replace("`","&#96;")
def issues(r): return sorted((f for f in r["findings"] if f["status"] in ("fail","review")),key=lambda f:(f["priority"] or "Z",f["id"]))
def pct(x): return "N/A" if x is None else f"{x:g}%"

def radar(r):
    """Actual pass rate over determinate checks; unknown axes have no point or zero."""
    ds=r["area_metrics"]; axes=list(AREAS); cx,cy,rad=380,295,185
    def xy(i,v):
        a=i*math.tau/len(axes)
        return cx+rad*v/100*math.sin(a),cy-rad*v/100*math.cos(a)
    def points(values):return " ".join(f"{x:.1f},{y:.1f}" for i,v in enumerate(values) for x,y in [xy(i,v)])
    svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 640" font-family="system-ui,sans-serif" role="img" aria-label="Twelve-axis evidence coverage and determinate pass rate radar chart">']
    for v in (20,40,60,80,100):
        svg.append(f'<polygon points="{points([v]*len(axes))}" fill="none" stroke="#d5dce4"/>')
    for i,d in enumerate(axes):
        x,y=xy(i,100); lx,ly=xy(i,127)
        svg.append(f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="#d5dce4"/>')
        svg.append(f'<text x="{lx:.1f}" y="{ly:.1f}" text-anchor="middle" font-size="13" fill="#172d3a" font-weight="600">{e(AREAS[d])}</text>')
        svg.append(f'<text x="{lx:.1f}" y="{ly+18:.1f}" text-anchor="middle" font-size="12" fill="#61717a">{e(pct(ds[d]["pass_rate"]))} · {ds[d]["determinate"]} rated</text>')
    for key,col in (("coverage","#21877d"),("pass_rate","#e18d3b")):
        vals=[ds[d][key] for d in axes]
        if all(v is not None for v in vals):
            svg.append(f'<polygon points="{points(vals)}" fill="{col}" fill-opacity=".09" stroke="{col}" stroke-width="2"/>')
        else:
            for i,v in enumerate(vals):
                nxt=(i+1)%len(axes)
                if v is not None and vals[nxt] is not None:
                    x,y=xy(i,v);xx,yy=xy(nxt,vals[nxt]);svg.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{xx:.1f}" y2="{yy:.1f}" stroke="{col}" stroke-width="2"/>')
        for i,v in enumerate(vals):
            if v is not None:
                x,y=xy(i,v);svg.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{col}" stroke="white" stroke-width="1.5"/>')
    svg.append('<circle cx="185" cy="610" r="5" fill="#21877d"/><text x="198" y="614" font-size="12" fill="#172d3a">Evidence coverage</text><circle cx="397" cy="610" r="5" fill="#e18d3b"/><text x="410" y="614" font-size="12" fill="#172d3a">Determinate pass rate</text></svg>')
    return "".join(svg)

def render_markdown(r):
    out=["# Agentic Readiness Assessment","",f"**{md(r['business']['name'] or r['origin'])}** · {md(r['audit_utc'])} · {md(r['profile'])}",""]
    for s in SECTIONS:
        out += ["## "+LABELS[s],""]
        if s=="executive-summary":
            c=r["metrics"]["overall"]["counts"]
            out += [f"{r['scope']['http_probes']} HTTP probes; "+", ".join(f"{v} {k}" for k,v in c.items())+".",md(r["scope"]["agent_first"]),
                    *[f"- **{md(f['priority'])}: {md(f['title'])}** — {md(f['impact'] or f['action'])}" for f in issues(r)[:5]]]
        elif s=="business-profile":
            out += [f"- **{k.title()}:** {md(v)}" for k,v in r["business"].items()]
        elif s=="readiness-assessment":
            out += ["![Twelve-area radar chart](radar.svg)", "", "Pass rate = pass / (pass + fail); assessed coverage = (pass + fail + review) / eligible checks. No universal maturity score. Optional absences and owner-confirmed not-applicable items excluded.",
                    "| Dimension | Pass | Fail | Review | Untested | Determinate pass rate | Coverage |","|---|---:|---:|---:|---:|---:|---:|"]
            for d,m in r["metrics"]["dimensions"].items():
                c=m["counts"];out.append(f"| {d.title()} | {c['pass']} | {c['fail']} | {c['review']} | {c['untested']} | {pct(m['pass_rate'])} ({m['determinate']} rated) | {pct(m['coverage'])} |")
            out += ["", "| Agent-first area | Pass rate | Coverage |", "|---|---:|---:|"]
            for d,m in r["area_metrics"].items():out.append(f"| {AREAS[d]} | {pct(m['pass_rate'])} ({m['determinate']} rated) | {pct(m['coverage'])} |")
        elif s=="provider-scorecard":
            out += ["A completed blind test is one sampled answer, not universal ranking. Incomplete/blocked runs have no rank; named claims require actual evidence.", "| Provider | Phase | Status | Rank | Candidates observed | Accuracy | Evidence / notes |","|---|---|---|---|---|---|---|"]
            for p in r["providers"]:out.append("| "+" | ".join(md(x) for x in (p["provider"],p["phase"],p["status"],p["target_rank"],"; ".join(p["candidates"]),p["accuracy"],p["notes"]))+" |")
            for p in r["providers"]:
                if p["status"]!="untested":
                    out += ["",f"**{md(p['provider'])} / {md(p['phase'])} — evidence**",f"- Model: {md(p['model'])}; timestamp: {md(p['observed_at'])}; session: {md(p['session'])}",f"- Submitted prompt: {md(p['prompt'])}",f"- Observed URLs: {md('; '.join(p['citations']))}"]
        elif s=="protocol-matrix":
            out += ["Presence and shape are not live protocol conformance. Optional capabilities depend on business need.","| Protocol | Endpoint / scope | Evidence status | Observation | Finding IDs |","|---|---|---|---|---|"]
            for p in r["protocols"]:out.append("| "+" | ".join(md(x) for x in (p["label"],p["endpoint"],p["status"],p["observation"],", ".join(p["findings"])))+" |")
        elif s=="prioritized-backlog":
            out += ["| ID | Priority | Issue | Action | Owner | Effort | Acceptance | Rollback |","|---|---|---|---|---|---|---|---|"]
            for f in issues(r):out.append("| "+" | ".join(md(f[k]) for k in ("id","priority","title","action","owner","effort","acceptance","rollback"))+" |")
        elif s=="implementation-roadmap":
            for phase in ("30","60","90"):
                out += [f"**Days {dict(zip(('30','60','90'),('1–30','31–60','61–90')))[phase]}**",*[f"- {md(f['title'])}: {md(f['action'])}" for f in issues(r) if f["phase"]==phase]]
            unknown=[f for f in issues(r) if f["phase"] is None]
            out += [f"{len(unknown)} issues still require scheduling/owner confirmation."]
        elif s=="verification":
            out += [*["- "+md(x) for x in r["limitations"]]]
            if r["comparison"]: out += [f"Prior report: {md(r['comparison']['previous_utc'])}; {len(r['comparison']['matched'])} comparable finding IDs."]
        else:
            for f in [x for x in r["findings"] if x["section"]==s]:
                out += [f"**{md(f['title'])}** · {md(f['status'])}"+(f" · {md(f['priority'])}" if f["priority"] else ""),
                        *[f"- {md(a['method'])} ({md(a['observed_at'])}): {md(a['detail'])} — {md(a['source'])}" for a in f["evidence"]]]
            if s=="competitor-analysis":
                out += [f"- {md(x['name'])}: {md(x['evidence'])} — {md(x['source'])}" for x in r["competitors"]]
            if s=="ai-visibility":
                out += ["Buyer intent hypotheses (not measured demand):",*["- "+md(x) for x in r["buyer_intents"]]]
        out.append("")
    return "\n".join(out).rstrip()+"\n"

def render_html(r):
    c=r["metrics"]["overall"]["counts"]
    rows="".join(f'<tr><td><span class="status {e(f["status"])}">{e(f["status"].replace("_"," "))}</span></td><td>{e(f["priority"])}</td><td><strong>{e(f["title"])}</strong><small>{e(f["dimension"].title())} · {e(f["impact"] or "Commercial impact not assessed")}</small></td><td>{e(f["action"])}</td><td>{e(f["owner"])}<small>{e(f["effort"])}</small></td></tr>' for f in issues(r))
    count=sum(c.values())
    colors={"pass":"#21877d","fail":"#c84d4c","review":"#e18d3b","untested":"#a5b0bb","optional_absent":"#8293a8","not_applicable":"#d5dce4"}
    bars="".join(f'<div class="barrow"><span>{e(k.replace("_"," ").title())}</span><div class="track"><i style="width:{100*v/max(count,1):.2f}%;background:{colors[k]}"></i></div><b>{v}</b></div>' for k,v in c.items())
    dims="".join(f'<tr><td>{d.title()}</td><td>{m["counts"]["pass"]}</td><td>{m["counts"]["fail"]}</td><td>{m["counts"]["review"]}</td><td>{m["counts"]["untested"]}</td><td>{e(pct(m["pass_rate"]))} ({m["determinate"]})</td><td>{e(pct(m["coverage"]))}</td></tr>' for d,m in r["metrics"]["dimensions"].items())
    road="".join(f'<article><h3>Days {label}</h3><ul>'+ "".join(f'<li>{e(f["title"])}</li>' for f in issues(r) if f["phase"]==phase)+'</ul></article>' for phase,label in (("30","1–30"),("60","31–60"),("90","61–90")))
    details="".join(f'<details><summary>{e(f["title"])} <span class="status {e(f["status"])}">{e(f["status"])}</span></summary><p>{e(f["action"])}</p><ul>'+ "".join(f'<li>{e(a["method"])} · {e(a["observed_at"])} · {e(a["source"])}<br>{e(a["detail"])}</li>' for a in f["evidence"])+'</ul></details>' for f in r["findings"])
    comp="".join(f'<li><strong>{e(x["name"])}</strong> — {e(x["evidence"])} <small>{e(x["source"])}</small></li>' for x in r["competitors"])
    p_rows="".join("<tr>"+"".join(f"<td>{e(v)}</td>" for v in (p["provider"],p["phase"],p["status"],p["target_rank"],"; ".join(p["candidates"]),p["accuracy"],p["notes"]))+"</tr>" for p in r["providers"])
    provider_detail="".join(f'<details><summary>{e(p["provider"])} / {e(p["phase"])} evidence</summary><p>Model: {e(p["model"])} · {e(p["observed_at"])} · {e(p["session"])}</p><p>Prompt: {e(p["prompt"])}</p><p>Observed URLs: {e("; ".join(p["citations"]))}</p></details>' for p in r["providers"] if p["status"]!="untested")
    proto_rows="".join("<tr>"+"".join(f"<td>{e(v)}</td>" for v in (p["label"],p["endpoint"],p["status"],p["observation"],", ".join(p["findings"])))+"</tr>" for p in r["protocols"])
    area_rows="".join(f'<tr><td>{e(AREAS[d])}</td><td>{pct(m["pass_rate"])} ({m["determinate"]})</td><td>{pct(m["coverage"])}</td></tr>' for d,m in r["area_metrics"].items())
    compare="<p>No comparable previous normalized report supplied.</p>"
    if r["comparison"]:
        q=r["comparison"];compare=f'<p>Matched finding IDs: {len(q["matched"])} · Previous: {e(q["previous_utc"])} · Changed status: {sum(x["before"]!=x["after"] for x in q["matched"])} · New: {len(q["new_ids"])} · Removed: {len(q["removed_ids"])}.</p>'
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Agentic readiness — {e(r["business"]["name"] or r["origin"])}</title>
<style>
:root{{font-family:Inter,system-ui,sans-serif;color:#172d3a;background:#f4f7f8;font-size:15px}}*{{box-sizing:border-box}}body{{margin:0}}main{{max-width:1240px;margin:auto;padding:32px 24px 60px}}header{{border-bottom:1px solid #d5dce4;padding-bottom:24px;margin-bottom:24px}}h1{{font-size:clamp(28px,4vw,44px);margin:12px 0;letter-spacing:-.04em}}h2{{font-size:23px;margin:0 0 16px}}h3{{font-size:16px}}p,li{{line-height:1.55}}.brand{{font-weight:800;letter-spacing:.05em;color:#21877d}}.sub,small{{color:#61717a;display:block;font-size:12px}}.hero{{max-width:850px}}.kpis,.columns,.road{{display:grid;gap:16px}}.kpis{{grid-template-columns:repeat(4,1fr);margin-bottom:18px}}.columns{{grid-template-columns:1.2fr 1fr}}.road{{grid-template-columns:repeat(3,1fr)}}section,article,.kpi{{background:white;border:1px solid #dce4e8;border-radius:14px;padding:23px;margin-bottom:16px}}.kpi{{margin:0}}.kpi b{{font-size:32px;display:block}}.legend{{display:flex;gap:18px;flex-wrap:wrap;font-size:13px}}.dot{{display:inline-block;width:11px;height:11px;border-radius:50%;margin-right:5px}}svg{{width:100%;height:auto;display:block}}.barrow{{display:grid;grid-template-columns:110px 1fr 40px;align-items:center;gap:10px;margin:15px 0}}.track{{height:10px;border-radius:12px;background:#edf1f3;overflow:hidden}}.track i{{display:block;height:100%;border-radius:12px}}.barrow b{{text-align:right}}.tablewrap{{overflow-x:auto}}table{{width:100%;border-collapse:collapse;font-size:14px}}th,td{{text-align:left;vertical-align:top;padding:12px;border-bottom:1px solid #e5eaed}}th{{font-size:12px;color:#61717a}}.status{{display:inline-block;padding:4px 8px;border-radius:6px;background:#edf1f3;white-space:nowrap;font-size:12px}}.fail{{background:#fee7e6;color:#8c3030}}.review{{background:#fff0de;color:#8a4d17}}.pass{{background:#e0f3ea;color:#176357}}details{{border-bottom:1px solid #dce4e8;padding:10px 0;overflow-wrap:anywhere}}summary{{cursor:pointer;font-weight:600}}footer{{font-size:12px;color:#61717a}}@media(max-width:780px){{.kpis{{grid-template-columns:repeat(2,1fr)}}.columns,.road{{grid-template-columns:1fr}}main{{padding:20px 12px}}section,article,.kpi{{padding:17px}}}}@media print{{body{{background:white}}details{{display:none}}section,article{{break-inside:avoid}}}}
</style></head><body><main><header><div class="brand">why/then · AGENT READY</div><h1>{e(r["business"]["name"] or r["origin"])}</h1><div class="sub">{e(r["origin"])} · {e(r["audit_utc"])} · {e(r["profile"])}</div><p class="hero">{e(r["scope"]["agent_first"])}</p></header>
<div class="kpis"><div class="kpi"><small>Public HTTP probes</small><b>{r["scope"]["http_probes"]}</b></div><div class="kpi"><small>Confirmed failures</small><b style="color:#c84d4c">{c["fail"]}</b></div><div class="kpi"><small>Review signals</small><b style="color:#b87529">{c["review"]}</b></div><div class="kpi"><small>Untested</small><b>{c["untested"]}</b></div></div>
<div class="columns"><section><h2>Twelve-area agent-first readiness</h2>{radar(r)}<div class="legend"><span><i class="dot" style="background:#21877d"></i>Evidence coverage</span><span><i class="dot" style="background:#e18d3b"></i>Determinate pass rate</span></div><p class="sub">Pass rate = pass ÷ (pass + fail). Coverage = (pass + fail + review) ÷ eligible checks. N/A is omitted, not plotted as zero. Coverage is not maturity. Sparse ratings are directional only.</p></section><section><h2>Issue breakdown</h2>{bars}<p class="sub">Optional absence and confirmed not applicable are tracked separately, not penalized.</p><h3>Business goal</h3><p>{e(r["business"]["goal"])}</p><h3>Commercial context</h3><p>{e(r["business"]["audience"])}</p></section></div>
<section><h2>Independent AI provider scorecard</h2><p class="sub">Blind and named tests are distinct. Partial or blocked sessions have no rank.</p><div class="tablewrap"><table><thead><tr><th>Provider</th><th>Phase</th><th>Status</th><th>Target rank</th><th>Observed candidates</th><th>Accuracy</th><th>Evidence / notes</th></tr></thead><tbody>{p_rows}</tbody></table></div>{provider_detail}</section>
<section><h2>Protocol readiness matrix</h2><p class="sub">Review signals do not establish working protocols; only adopt appropriate capabilities.</p><div class="tablewrap"><table><thead><tr><th>Protocol</th><th>Endpoint / scope</th><th>Status</th><th>Observation</th><th>Finding IDs</th></tr></thead><tbody>{proto_rows}</tbody></table></div></section>
<section><h2>Agent-first areas</h2><div class="tablewrap"><table><thead><tr><th>Area</th><th>Pass rate (rated)</th><th>Coverage</th></tr></thead><tbody>{area_rows}</tbody></table></div></section>
<section><h2>Evidence by dimension</h2><div class="tablewrap"><table><thead><tr><th>Area</th><th>Pass</th><th>Fail</th><th>Review</th><th>Untested</th><th>Pass rate (rated)</th><th>Coverage</th></tr></thead><tbody>{dims}</tbody></table></div></section>
<section><h2>Priority backlog</h2><div class="tablewrap"><table><thead><tr><th>Status</th><th>Priority</th><th>Issue</th><th>Action</th><th>Owner / effort</th></tr></thead><tbody>{rows}</tbody></table></div></section>
<section><h2>30 / 60 / 90-day roadmap</h2><p class="sub">Proposed phases, not delivery commitments.</p><div class="road">{road}</div></section>
<section><h2>Competitor evidence</h2><ul>{comp or "<li>No competitor evidence supplied.</li>"}</ul><h3>Buyer intent hypotheses</h3><ul>{''.join('<li>'+e(x)+'</li>' for x in r["buyer_intents"]) or "<li>Not assessed.</li>"}</ul></section>
<section><h2>Comparison</h2>{compare}</section><section><h2>Verification and limitations</h2><ul>{''.join('<li>'+e(x)+'</li>' for x in r["limitations"])}</ul><h3>Individual evidence</h3>{details}</section><footer>Why Then Agent Ready {VERSION} · Read-only evidence assessment; no promised ranking, payment or conversion.</footer></main></body></html>'''

def export(r,dest):
    validate(r)
    dest=Path(dest)
    dest.mkdir(parents=True,exist_ok=True)
    (dest/"assessment.json").write_text(json.dumps(r,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    (dest/"assessment.md").write_text(render_markdown(r),encoding="utf-8")
    (dest/"dashboard.html").write_text(render_html(r),encoding="utf-8")
    (dest/"radar.svg").write_text(radar(r),encoding="utf-8")
    with (dest/"backlog.csv").open("w",newline="",encoding="utf-8") as f:
        w=csv.writer(f);keys=("id","dimension","status","priority","title","impact","action","owner","effort","dependencies","acceptance","rollback","phase")
        w.writerow(keys)
        def safe(v):
            v="; ".join(v) if isinstance(v,list) else str(v or "")
            return "'"+v if v.lstrip().startswith(("=","+","-","@")) else v
        for x in issues(r):w.writerow([safe(x[k]) for k in keys])

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("raw",type=Path);p.add_argument("--manual",type=Path);p.add_argument("--previous",type=Path);p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    export(normalize(load(a.raw),load(a.manual) if a.manual else None,load(a.previous) if a.previous else None),a.out)
