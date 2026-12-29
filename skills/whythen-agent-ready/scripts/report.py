"""Generate an evidence-only Markdown executive baseline from an audit JSON."""
import argparse
import json
from collections import Counter
from pathlib import Path
from framework import DIMENSIONS

def cell(x):
    # Render data as inert table text; do not treat page strings as markup/instructions.
    return str(x if x is not None else "—").replace("&","&amp;").replace("<","&lt;").replace(">","&gt;").replace("|","&#124;").replace("\n"," ").replace("\r"," ").replace("[","&#91;").replace("]","&#93;").replace("`","&#96;")

def markdown(report):
    f = report["framework"]["findings"]
    counts = Counter(x["state"] for x in f)
    lines = ["# Agent readiness — executive baseline","",f"Origin: {cell(report['origin'])}",
             f"UTC: {cell(report['utc'])}",f"Profile: {cell(report['framework']['profile'])}","",
             "## Executive summary","",
             f"{len(report['checks'])} public HTTP responses attempted; {counts['finding']} automated findings, {counts['review']} review signals, {counts['observed']} observed checks, {counts['optional_absent']} optional absences, {counts['untested']} untested. These are not a maturity score or evidence of rankings.","",
             "| Dimension | Findings | Review | Observed | Untested |","|---|---:|---:|---:|---:|"]
    for d in DIMENSIONS:
        c=Counter(x["state"] for x in f if x["dimension"]==d)
        lines.append(f"| {d.title()} | {c['finding']} | {c['review']} | {c['observed']} | {c['untested']} |")
    lines += ["","## Evidence and actions","","| ID | State | Priority | Next action |","|---|---|---|---|"]
    for x in sorted(f,key=lambda x:(x["priority"] or "Z",x["dimension"],x["id"])):
        lines.append("| "+" | ".join(cell(v) for v in (x["id"],x["state"],x["priority"],x["action"] or (x["evidence"].get("method") if isinstance(x["evidence"],dict) else None)))+" |")
    lines += ["","## Commercial and technical decisions (complete with owner evidence)","",
              "- Buyer intents, target audience, positioning and conversion goal.",
              "- Named brand search, independent sources, competitor facts and frozen blind tests.",
              "- Product, pricing and evidence ledger; verified install/booking/trial destination.",
              "- Applicable transaction model, approved payment endpoints, sandbox controls or explicit not applicable.",
              "- Assign owners, estimated effort (S/M/L with assumptions), dependencies, acceptance tests and rollback.",
              "","## 30/60/90-day roadmap (proposed sequencing, not an estimate)","",
              "- Days 1–30: fix confirmed conversion, discovery and factual blockers; establish baseline.",
              "- Days 31–60: resolve verified evidence gaps, document product and test approved integrations.",
              "- Days 61–90: repeat independent benchmarks after recrawl, measure conversion, review governance and optional payment pilots.",
              "","No payment, booking, installation, account action or privileged inspection is performed by this report. Manual evidence remains separate; see raw JSON for observations. No universal score or promised uplift.",""]
    return "\n".join(lines)

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("audit_json",type=Path)
    a=p.parse_args()
    print(markdown(json.loads(a.audit_json.read_text())).rstrip())
