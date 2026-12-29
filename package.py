from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

root = Path(__file__).resolve().parent
skill = root / "skills/whythen-agent-ready"
with ZipFile(root / "whythen-agent-ready.zip", "w", ZIP_DEFLATED) as package:
    for name in ("SKILL.md", "agents/openai.yaml", "references/buyer.md", "references/changes.md",
                 "references/dag.json", "references/profiles.json", "references/framework.md", "references/benchmark.json", "scripts/framework.py", "scripts/payments.py", "scripts/report.py", "references/payments.md", "references/commercial.md", "scripts/audit.py", "scripts/build_agents.py",
                 "references/agents.md", "references/readiness.md", "assets/example.json", "assets/server.py",
                 "assets/requirements.txt", "assets/open-assessment.js", "scripts/standard_report.py", "scripts/validate_report.py", "schemas/audit.schema.json", "schemas/finding.schema.json", "references/reporting.md", "templates/manual-evidence.json", "scripts/scorecards.py", "schemas/audit-v1.schema.json", "references/provider-protocols.md", "scripts/protocol_verify.py", "scripts/multi_origin.py", "references/multi-origin.md", "templates/multi-origin.json", "schemas/multi-origin.schema.json"):
        package.write(skill / name, f"{skill.name}/{name}")
    package.write(root / "LICENSE", f"{skill.name}/LICENSE")
