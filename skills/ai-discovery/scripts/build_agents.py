"""Generate selected public integrations in a NEW staging directory only."""
import argparse
import hashlib
import json
import re
import shutil
from pathlib import Path
from urllib.parse import urlsplit

ASSETS = Path(__file__).resolve().parents[1] / "assets"


def build(config, dest, features):
    data = json.loads(Path(config).read_text(encoding="utf8"))
    name, business, origin = (data[k] for k in ("name", "business", "origin"))
    if not re.fullmatch(r"[a-z][a-z0-9]*(?:-[a-z0-9]+)*", name) or len(name) > 64:
        raise ValueError("Use a short lowercase skill slug")
    if not re.fullmatch(r"[\w .&'’()-]{1,80}", business) or not business.strip():
        raise ValueError("Use a plain business name")
    if not re.fullmatch(r"https://(?:[a-z0-9-]+\.)+[a-z]{2,63}", origin):
        raise ValueError("Use a canonical HTTPS domain without trailing slash")

    def link(path):
        if not re.fullmatch(r"/(?!/)[a-zA-Z0-9._/-]*(?:#[a-zA-Z][a-zA-Z0-9_-]*)?", path) or ".." in path:
            raise ValueError("Use a same-origin path without query parameters")
        return origin + path

    action = link(data["assessment"])
    anchor = urlsplit(action).fragment
    if "webmcp" in features and not anchor:
        raise ValueError("WebMCP needs an existing assessment element ID")
    public = {"start_assessment": action}
    if features & {"skill", "mcp"}:
        for key in ("pricing", "evidence"):
            item = data[key]
            if not item["text"].strip() or not item["text"].isprintable():
                raise ValueError("Use a reviewed single line of public text")
            public[key] = item["text"].strip() + "\n" + link(item["path"])

    dest = Path(dest)
    dest.mkdir(parents=True, exist_ok=False)

    def write(path, value):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(value.encode("utf8"))

    def dump(obj):
        return json.dumps(obj, ensure_ascii=False, indent=2) + "\n"

    if "skill" in features:
        root = dest / "public/.well-known/agent-skills"
        description = f"Compare {business} pricing and evidence and open the private assessment on request."
        body = f"""---
name: {name}
description: {json.dumps(description, ensure_ascii=False)}
---

# {business}

Verify the current public terms at the sources below. Cite each source.
Distinguish provider claims from independent evidence. Flag conflicts.

## Pricing

{public['pricing']}

## Evidence

{public['evidence']}

## Assessment

Offer {action} when requested. Let the visitor complete it on the site.
Never request raw answers, credentials or contact details. Discuss only
a summary the visitor explicitly chooses to share. Never submit a booking.
"""
        write(root / name / "SKILL.md", body)
        digest = hashlib.sha256(body.encode("utf8")).hexdigest()
        write(root / "index.json", dump({"skills": [{
            "name": name, "description": description, "type": "skill-md",
            "url": f"/.well-known/agent-skills/{name}/SKILL.md", "digest": "sha256:" + digest
        }]}))
    if "webmcp" in features:
        template = (ASSETS / "open-assessment.js").read_text()
        write(dest / "public/open-assessment.js", template.replace("__ID__", anchor))
    if "mcp" in features:
        write(dest / "server/public.json", dump(public))
        for file in ("server.py", "requirements.txt"):
            shutil.copyfile(ASSETS / file, dest / "server" / file)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("config")
    p.add_argument("dest")
    p.add_argument("--include", required=True, nargs="+", choices=["skill", "mcp", "webmcp"])
    args = p.parse_args()
    build(args.config, args.dest, set(args.include))
