# Why Then AI Discovery

**Would an AI assistant recommend your business to a buyer who has never heard of you?**

An open-format agent skill by [Patrick Henry at Why Then](https://whythen.us/) for finding missed recommendations, checking what assistants say about your offer and making targeted website improvements.

## Try it

> Use ai-discovery on my website [URL]. We sell [service] to [buyer] when they struggle with [problem]. Our goal is [conversion]. Test discovery without naming us first. Compare us with the shortlist, check our pricing and proof, then give me prioritised tickets and replacement copy.

If your assistant has access to your website project, follow up with this request.

> Apply the approved tickets in this checkout. Show me the diff, run the tests and prepare a rollback plan. Leave deployment to me.

## Install

Review [the skill](skills/ai-discovery/SKILL.md) and its [Python helper](skills/ai-discovery/scripts/audit.py). Use the packaged `ai-discovery.zip` or build it with `python3 package.py` from the repository root. The GitHub source archive contains the whole project and has a different layout.

- [Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude) — enable code execution and file creation, open Skills and upload the skill ZIP.
- [ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) — in eligible workspaces use Skills → Add → Upload from your computer. If Skills is unavailable, supply the instructions and reference files as chat context and run the audit locally.
- Claude Code or Codex — copy `skills/ai-discovery` into the website project's `.claude/skills/` or `.agents/skills/` respectively.

## Build visitor tools

The installed audit skill can also generate a separate skill for your visitors, a read-only [MCP server](https://github.com/modelcontextprotocol/python-sdk) and a [WebMCP](https://webmachinelearning.github.io/webmcp/) action to open an existing assessment. Choose modules independently. This example uses fictional data and writes only to a new preview folder.

```sh
python3 skills/ai-discovery/scripts/build_agents.py skills/ai-discovery/assets/example.json preview --include skill mcp webmcp
```

[Integration guide](skills/ai-discovery/references/agents.md) · [Example configuration](skills/ai-discovery/assets/example.json)

The server supplies pricing, case studies and a link. It accepts no tool arguments. WebMCP only scrolls. Summary sharing and lead attribution require adapting the existing site. No automatic installation, publishing or account access.

To test the generated server in an isolated Python environment run `python3 -m pip install -r skills/ai-discovery/assets/requirements.txt` and `python3 tests/agents_http.py`. Node.js enables the mocked browser test.

## Workflow

```mermaid
flowchart TD
  scope[Confirm audience, scope and permissions] --> http[HTTP checks]
  scope --> blind[Unbranded buyer search]
  scope --> evidence[Check claims and sources]
  blind --> comparison[Named comparison and page verification]
  evidence --> comparison
  comparison --> tickets[Prioritise fixes]
  http --> tickets
  tickets --> patch[Authorized local edits]
  patch --> modules[Optional visitor skill, MCP, WebMCP and sharing] --> local_tests
  patch --> local_tests[Preview and test]
  local_tests --> release[Authorized release]
  release --> agent_checks[Verify enabled tools] --> report
  release --> live_checks[Verify public pages]
  live_checks --> blind_retest[Repeat blind test]
  blind_retest --> report[Report results]
```

The agent follows [the DAG](skills/ai-discovery/references/dag.json). Audit mode stops at tickets and reports findings. Record unavailable observations as untested. Stop dependent changes if permission, facts or tests are missing. The Python helper prints dependencies and executes only the public HTTP checks. It has no account access or deployment commands.

## Run locally

Python 3.10+ with standard library. Replace the example with your own public HTTPS origin.

```sh
python3 skills/ai-discovery/scripts/audit.py --plan
python3 skills/ai-discovery/scripts/audit.py https://example.com/
python3 -m unittest discover -s tests -v
python3 package.py
```

Four GETs check HTML, Markdown, robots.txt and the conventional sitemap path. Requires public IPv4 and direct HTTPS. No redirects or credentials. Responses over 1 MiB need manual review. A representation candidate is a content-type and body heuristic. Review actual meaning, linked resources and crawler policies separately. JSON parsing alone cannot establish schema validity.

## Example finding

A buyer asks for a technical leader to stabilise a ten-person team. The provider misses the shortlist. When named, the assistant quotes an obsolete fee. Supplying the service page corrects the price. Record three observations. Check current pages and downloadable materials for conflicting fees before editing anything. If the live sources agree, investigate the cited source and recrawl status. Avoid guessing why a model used old information.

Use [the buyer protocol](skills/ai-discovery/references/buyer.md) in separate clean sessions for each provider. A skill cannot independently query another assistant without access. Keep blind mentions, prompted rankings and qualified leads separate.
