from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

root = Path(__file__).resolve().parent
skill = root / "skills/ai-discovery"
with ZipFile(root / "ai-discovery.zip", "w", ZIP_DEFLATED) as package:
    for name in ("SKILL.md", "agents/openai.yaml", "references/buyer.md", "references/changes.md",
                 "references/dag.json", "scripts/audit.py", "scripts/build_agents.py",
                 "references/agents.md", "assets/example.json", "assets/server.py",
                 "assets/requirements.txt", "assets/open-assessment.js"):
        package.write(skill / name, f"{skill.name}/{name}")
