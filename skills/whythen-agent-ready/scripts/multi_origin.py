"""Combine explicitly scoped raw audits and independently captured evidence into a v0.7 report."""
import argparse,csv,html,json,math
from collections import Counter
from pathlib import Path
from standard_report import load, normalize, area_metrics, md, pct, issues, schema_check
from scorecards import AREAS, provider_rows
from protocol_verify import STAGES, SPECS, OUTCOMES, verify, mcp_list, utc
from audit import target

VERSION="0.7.0"
ROLES=("website","api","documentation","application","commerce")
def build(config, base=Path(".")):
    if not config.get("name") or not isinstance(config.get("origins"),list) or not 1<=len(config["origins"])<=10: raise ValueError("Provide business name and 1–10 origins")
    providers=provider_rows(config.get("provider_runs",[])); reports=[]; seen=set()
    # One provider benchmark per business, never duplicate scores across origins.
    for o in config["origins"]:
        origin=o["origin"]; host=target(origin)
        if host in seen or o["role"] not in ROLES: raise ValueError("Duplicate origin or invalid role")
        seen.add(host)
        raw=load(base/o["raw"])
        if target(raw["origin"])!=host: raise ValueError("Raw origin does not match configured origin")
        # Per-origin assessments retain historical v0.6 schema for backward compatibility.
        manual=load(base/o["manual"]) if o.get("manual") else {}
        if manual.get("provider_runs"): raise ValueError("Provider runs belong at business level")
        legacy=normalize(raw,manual)
        findings=[x for x in legacy["findings"] if not x["id"].startswith("provider:") and x["id"]!="blind_recommendations"]
        # API/documentation origin does not need marketing sitemap or beta pages.
        excluded=[]
        if o["role"]=="api":
            excluded=[x for x in findings if x["id"] in ("sitemap","raw_html","structured_data","sports_product","brand_visibility","customer_intent","competitor_intelligence","claim_ledger","external_authority","conversion_readiness","commercial_roadmap")]
            findings=[x for x in findings if x not in excluded]
        protocol=verify(raw,o.get("protocol_evidence",[]),o.get("mcp_result"))
        reports.append(dict(origin=raw["origin"],role=o["role"],audit_utc=raw["utc"],http_probes=len(raw["checks"]),http_responses=sum("status" in v for v in raw["checks"].values()),http_checks=raw["checks"],findings=findings,excluded_role_findings=[x["id"] for x in excluded],area_metrics=area_metrics(findings),protocols=protocol,commercial={"business":legacy["business"],"competitors":legacy["competitors"],"buyer_intents":legacy["buyer_intents"]},limitations=legacy["limitations"]))
    counts=Counter(x["status"] for x in providers)
    stage_counts=Counter(s["outcome"] for r in reports for p in r["protocols"] for s in p["stages"].values())
    return dict(schema_version="1.0.0",toolkit_version=VERSION,name=config["name"],generated_utc=utc(),origins=reports,providers=providers,summary=dict(http_probes=sum(r["http_probes"] for r in reports),provider_completed=counts["completed"],provider_blocked=counts["blocked"],provider_total=len(providers),protocol_stage_counts={s:stage_counts[s] for s in OUTCOMES}),limitations=config.get("limitations",[]))

def validate_report(r):
    schema_check(r,load(Path(__file__).resolve().parents[1]/"schemas/multi-origin.schema.json"))
    if r.get("toolkit_version")!=VERSION or r.get("schema_version")!="1.0.0" or not r.get("name") or not r.get("origins"): raise ValueError("Invalid multi-origin report")
    if provider_rows(r["providers"])!=r["providers"]: raise ValueError("Provider record mismatch")
    seen=set(); counts=Counter()
    for o in r["origins"]:
        host=target(o["origin"])
        if host in seen or o["role"] not in ROLES or o["area_metrics"]!=area_metrics(o["findings"]): raise ValueError("Origin/metric mismatch")
        seen.add(host)
        if o["http_probes"]!=len(o["http_checks"]) or o["http_responses"]!=sum("status" in v for v in o["http_checks"].values()):raise ValueError("HTTP count mismatch")
        if [p["protocol"] for p in o["protocols"]]!=list(SPECS): raise ValueError("Protocol rows mismatch")
        for p in o["protocols"]:
            if set(p["stages"])!=set(STAGES):raise ValueError("Missing stage")
            for s in p["stages"].values():
                if s["outcome"] not in OUTCOMES or not all(s.get(k) for k in ("source","observed_at","detail","acceptance")):raise ValueError("Missing verification evidence")
                counts[s["outcome"]]+=1
    ps=Counter(p["status"] for p in r["providers"])
    expected=dict(http_probes=sum(o["http_probes"] for o in r["origins"]),provider_completed=ps["completed"],provider_blocked=ps["blocked"],provider_total=len(r["providers"]),protocol_stage_counts={s:counts[s] for s in OUTCOMES})
    if r["summary"]!=expected:raise ValueError("Summary mismatch")
    return r

def e(v):return html.escape(str(v if v is not None else "—"),quote=True)
def chart(r):
    # Coverage only: independent provider runs have their own evidence scorecard.
    cx,cy,rad=430,340,190; keys=list(AREAS)
    def xy(i,v):return cx+rad*v/100*math.sin(i*math.tau/12),cy-rad*v/100*math.cos(i*math.tau/12)
    def pts(vals):return " ".join(f"{x:.1f},{y:.1f}" for i,v in enumerate(vals) for x,y in [xy(i,v)])
    s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 725" font-family="system-ui,sans-serif" role="img" aria-label="Evidence coverage by origin; unknown values omitted">']
    for n in (20,40,60,80,100):s.append(f'<polygon points="{pts([n]*12)}" fill="none" stroke="#cbd5df"/>')
    for i,k in enumerate(keys):
        x,y=xy(i,100);a,b=xy(i,130)
        s.append(f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="#cbd5df"/><text x="{a:.1f}" y="{b:.1f}" text-anchor="middle" font-size="13" fill="#162e39">{e(AREAS[k])}</text>')
    palette=["#168c82","#425eb1","#ca7b24","#ad5791","#577b25"]
    for j,o in enumerate(r["origins"]):
        col=palette[j%len(palette)]; vals=[o["area_metrics"][k]["coverage"] if k!="provider_visibility" else None for k in keys]
        for i,v in enumerate(vals):
            if v is None:continue
            x,y=xy(i,v);s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{col}"/>')
            if vals[(i+1)%12] is not None:
                a,b=xy((i+1)%12,vals[(i+1)%12]);s.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{a:.1f}" y2="{b:.1f}" stroke="{col}" stroke-width="2"/>')
        x=20+(j%2)*425;y=640+18*(j//2);s.append(f'<circle cx="{x}" cy="{y}" r="4" fill="{col}"/><text x="{x+10}" y="{y+4}" font-size="12" fill="#162e39">{e(o["origin"])} ({e(o["role"])})</text>')
    return "".join(s)+"</svg>"

def markdown(r):
    s=["# "+md(r["name"])+" — Multi-origin agent readiness v0.7","",f"Captured public HTTP probes: {r['summary']['http_probes']}; completed provider runs: {r['summary']['provider_completed']}/{r['summary']['provider_total']}. Discovery is distinct from conformance and sandbox execution.","","![Evidence coverage by origin](radar.svg)","","## Independent provider tests","| Provider | Phase | Status | Rank | Candidates | Accuracy | Notes |","|---|---|---|---|---|---|---|"]
    for p in r["providers"]:s.append("| "+" | ".join(md(x) for x in (p["provider"],p["phase"],p["status"],p["target_rank"],"; ".join(p["candidates"]),p["accuracy"],p["notes"]))+" |")
    for p in r["providers"]:
        if p["status"]!="untested": s.extend(["",f"**{md(p['provider'])} / {md(p['phase'])}**",f"- Timestamp: {md(p['observed_at'])} · Model: {md(p['model'])} · Session: {md(p['session'])}",f"- Prompt: {md(p['prompt'])}",f"- URLs observed: {md('; '.join(p['citations']))}"])
    for o in r["origins"]:
        s.extend(["",f"## {md(o['origin'])} — {md(o['role'])}",f"Public HTTP probes: {o['http_probes']} · captured {md(o['audit_utc'])}","", "### Protocol verification", "| Protocol | "+" | ".join(STAGES)+" |","|---|"+"---|"*5])
        for p in o["protocols"]:s.append("| "+md(p["protocol"])+" | "+" | ".join(md(p["stages"][k]["outcome"]) for k in STAGES)+" |")
        for p in o["protocols"]:
            s.extend(["",f"**{md(p['protocol'])}**",*[f"- {k}: **{md(v['outcome'])}** — {md(v['detail'])} Acceptance: {md(v['acceptance'])} Source: {md(v['source'])} · {md(v['observed_at'])}" for k,v in p["stages"].items()]])
        s.extend(["","### Priority backlog","| Priority | Finding | Action | Evidence |","|---|---|---|---|"])
        for f in issues(o): s.append("| "+" | ".join(md(v) for v in (f["priority"],f["title"],f["action"],"; ".join(x["detail"] for x in f["evidence"])))+" |")
        s.extend(["",f"Role-filtered findings (not graded on this origin): {md(', '.join(o['excluded_role_findings']))}","",*[f"- {md(x)}" for x in o["limitations"]]])
    s.extend(["","## Limitations",*[f"- {md(x)}" for x in r["limitations"]]])
    return "\n".join(s)+"\n"

def dashboard(r):
    def table(headers,rows):
        return "<div class='scroll'><table><thead><tr>"+"".join(f"<th>{e(x)}</th>" for x in headers)+"</tr></thead><tbody>"+"".join("<tr>"+"".join(f"<td>{e(v)}</td>" for v in row)+"</tr>" for row in rows)+"</tbody></table></div>"
    p=table(["Provider","Phase","Status","Rank","Candidates","Accuracy","Notes"],[[v["provider"],v["phase"],v["status"],v["target_rank"],"; ".join(v["candidates"]),v["accuracy"],v["notes"]] for v in r["providers"]])
    provider_detail="".join(f"<details><summary>{e(v['provider'])} / {e(v['phase'])}</summary><p>{e(v['prompt'])}</p><p>{e(v['observed_at'])} · {e(v['model'])} · {e(v['session'])}</p><p>{e('; '.join(v['citations']))}</p></details>" for v in r["providers"] if v["status"]!="untested")
    parts=[]
    for o in r["origins"]:
        stage=table(["Protocol",*STAGES],[[v["protocol"],*[v["stages"][k]["outcome"] for k in STAGES]] for v in o["protocols"]])
        details="".join(f"<details><summary>{e(x['protocol'])} evidence and acceptance</summary>"+table(["Stage","Outcome","Observation","Acceptance","Source / time"],[[k,s["outcome"],s["detail"],s["acceptance"],s["source"]+" · "+s["observed_at"]] for k,s in x["stages"].items()])+"</details>" for x in o["protocols"])
        backlog=table(["Priority","Finding","Action","Owner","Acceptance"],[[f["priority"],f["title"],f["action"],f["owner"],f["acceptance"]] for f in issues(o)])
        parts.append(f"<section><h2>{e(o['origin'])} · {e(o['role'])}</h2><p>{o['http_probes']} HTTP probes · {e(o['audit_utc'])}</p><h3>Five-stage protocol matrix</h3>{stage}{details}<h3>Priority backlog</h3>{backlog}<p>Role-filtered: {e(', '.join(o['excluded_role_findings']))}</p></section>")
    counts=table(["Stage outcome","Count"],[[k,v] for k,v in r["summary"]["protocol_stage_counts"].items()])
    return f"""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{e(r['name'])} — Agent readiness v0.7</title><style>body{{margin:0;background:#f2f6f7;color:#17303c;font:15px system-ui}}main{{max-width:1200px;margin:auto;padding:28px 16px}}header,section{{padding:24px;background:white;border:1px solid #dce5e8;border-radius:14px;margin-bottom:16px}}h1{{font-size:38px;letter-spacing:-.04em}}h2{{font-size:24px}}h3{{font-size:18px}}.kpi{{display:flex;flex-wrap:wrap;gap:24px}}.kpi b{{display:block;font-size:30px;color:#168c82}}.columns{{display:grid;grid-template-columns:1.5fr 1fr;gap:16px}}svg{{width:100%;height:auto}}table{{border-collapse:collapse;width:100%;font-size:13px}}th,td{{padding:10px;text-align:left;border-bottom:1px solid #ddd;vertical-align:top}}th{{background:#eef4f5}}.scroll{{overflow-x:auto}}details{{padding:10px;border-bottom:1px solid #ddd}}summary{{cursor:pointer}}td{{overflow-wrap:anywhere}}@media(max-width:800px){{.columns{{grid-template-columns:1fr}}}}</style><main><header><small>WHY / THEN · AGENT READY v0.7</small><h1>{e(r['name'])}</h1><p>Multi-origin, evidence-first protocol verification. No live payment, tool or user-data operations without explicit sandbox evidence.</p><div class="kpi"><div>Origins<b>{len(r['origins'])}</b></div><div>HTTP probes<b>{r['summary']['http_probes']}</b></div><div>Completed provider runs<b>{r['summary']['provider_completed']}/{r['summary']['provider_total']}</b></div><div>Blocked provider runs<b>{r['summary']['provider_blocked']}</b></div></div></header><div class="columns"><section><h2>Evidence coverage by origin</h2>{chart(r)}<p>Coverage is not maturity. Provider visibility is assessed once at business level; unknown axes are omitted.</p></section><section><h2>Protocol stage results</h2>{counts}<p>Not discovered at tested path is not proof of global absence. Blocked does not mean verified.</p></section></div><section><h2>Independent AI provider results</h2>{p}{provider_detail}</section>{''.join(parts)}<section><h2>Limitations</h2><ul>{''.join('<li>'+e(x)+'</li>' for x in r['limitations'])}</ul></section></main></html>"""

def export(r,out):
    validate_report(r);out=Path(out);out.mkdir(parents=True,exist_ok=True)
    (out/"assessment.json").write_text(json.dumps(r,indent=2,ensure_ascii=False)+"\n")
    (out/"assessment.md").write_text(markdown(r));(out/"dashboard.html").write_text(dashboard(r));(out/"radar.svg").write_text(chart(r))
    def safe(v):
        s=str(v or "");return "'"+s if s.lstrip().startswith(("=","+","-","@")) else s
    with (out/"protocol-matrix.csv").open("w",newline="") as f:
        w=csv.writer(f);w.writerow(["origin","protocol","stage","outcome","source","observed_at","observation","acceptance"])
        for o in r["origins"]:
            for p in o["protocols"]:
                for k,s in p["stages"].items():w.writerow([safe(x) for x in (o["origin"],p["protocol"],k,s["outcome"],s["source"],s["observed_at"],s["detail"],s["acceptance"])])
    with (out/"backlog.csv").open("w",newline="") as f:
        w=csv.writer(f);w.writerow(["origin","id","priority","title","action","owner","acceptance"])
        for o in r["origins"]:
            for x in issues(o):w.writerow([safe(v) for v in (o["origin"],*[x[k] for k in ("id","priority","title","action","owner","acceptance")])])

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--manifest",type=Path);p.add_argument("--out",type=Path);p.add_argument("--validate",type=Path);p.add_argument("--mcp-list",nargs=3,metavar=("ORIGIN","PATH","VERSION"),help="Explicitly authorized one stateless tools/list diagnostic")
    a=p.parse_args()
    if a.mcp_list: print(json.dumps(mcp_list(*a.mcp_list),indent=2))
    elif a.validate:validate_report(load(a.validate));print("Validated multi-origin assessment")
    elif a.manifest and a.out:export(build(load(a.manifest),a.manifest.parent),a.out)
    else:p.error("Use --manifest and --out, --validate or explicitly authorized --mcp-list")
