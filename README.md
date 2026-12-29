# Why Then Agent Ready

**Would an AI assistant recommend your business to a buyer who has never heard of you?**

An open-format agent skill by [Patrick Henry at Why Then](https://whythen.us/) for finding missed recommendations, checking what assistants say about your offer and making targeted website improvements.

[Download the skill ZIP](https://github.com/why-then/whythen-agent-ready/releases/latest/download/whythen-agent-ready.zip) · [Installation](#install) · [Get implementation help](https://whythen.us/#contact)

| Stage | Question | Output |
| --- | --- | --- |
| Discoverable | Can a buyer find you without using your name? | Blind shortlist and public HTTP checks |
| Understandable | Can assistants explain your services and fees? | Source comparisons and corrections |
| Recommendable | What makes you credible against alternatives? | Evidence gaps and proposed service copy |
| Transactable | Can an authorized agent complete a payment where relevant? | Optional x402 challenge inspection, AP2/ACP and checkout assessment |
| Governable | Can the business control, secure and measure agent interactions? | Owner-authorized crawler, analytics and security review |
| Actionable | What can a visitor safely do next? | Optional visitor skill, MCP server and WebMCP action |

## v0.7 — multi-origin and five-stage protocol verification

Audit each authorized origin (marketing, API, documentation, app, commerce) and merge via a role-aware manifest. Fourteen protocol families have distinct discovery, conformance, functionality, security and end-to-end evidence. AP2, ACP and x402 are separate. No live transaction or arbitrary tool invocation; advanced stages require scoped, authorized sandbox evidence. An explicitly authorized stateless MCP list diagnostic supports the 2026-07-28 revision. Six independent AI providers are measured once per business.

```sh
python3 skills/whythen-agent-ready/scripts/audit.py https://example.com/ > web.json
python3 skills/whythen-agent-ready/scripts/audit.py https://api.example.com/ > api.json
# Copy and edit templates/multi-origin.json, matching exact input paths and roles.
python3 skills/whythen-agent-ready/scripts/multi_origin.py --manifest manifest.json --out report
python3 skills/whythen-agent-ready/scripts/multi_origin.py --validate report/assessment.json
```

[Full v0.7 workflow](skills/whythen-agent-ready/references/multi-origin.md) · [PerformAce multi-origin example](examples/performace-readiness-v7-2026-12-29/assessment.md) · [Dashboard download](https://github.com/why-then/whythen-agent-ready/releases/download/v0.7.0/performace-agent-readiness-dashboard.html)

## v0.6 — per-origin reporting and provider visibility

Build for people **and authorized agents** from the outset. Cloudflare’s [2026 Radar Year in Review](https://blog.cloudflare.com/radar-2026-year-in-review/) reports that roughly three in five HTML requests on its network came from bots; this is not the share from AI agents and does not establish your site's traffic composition. Optimize valuable access and safe conversion, not blanket bot access.

Every fresh audit produces a consistent assessment, twelve-axis spider chart, offline visual dashboard, and prioritized implementation backlog. Scores distinguish determinate pass rate from evidence coverage; untested areas never receive invented zeros. [Reporting contract](skills/whythen-agent-ready/references/reporting.md).

```sh
python3 skills/whythen-agent-ready/scripts/audit.py https://example.com/ --profile startup > audit.json
python3 skills/whythen-agent-ready/scripts/standard_report.py audit.json --out report
python3 skills/whythen-agent-ready/scripts/validate_report.py report/assessment.json
# Optional: --manual manual.json --previous previous/assessment.json
```

Open `report/dashboard.html` locally, or share `assessment.md`, `radar.svg`, `backlog.csv` and `assessment.json`. See the [fresh PerformAce v0.6 example](examples/performace-readiness-v6-2026-12-29/assessment.md) and [dashboard download](https://github.com/why-then/whythen-agent-ready/releases/download/v0.6.0/performace-agent-readiness-dashboard.html). Every audit now includes separate blind and named runs for six AI providers, a protocol matrix, and twelve explicitly scored areas. [Provider and protocol guide](skills/whythen-agent-ready/references/provider-protocols.md).

## Expanded readiness framework

Audit six dimensions: **discover, understand, recommend, interact, transact, govern**.
Select a company or industry profile: general, small-business, startup, enterprise,
ecommerce, saas, professional-services, healthcare, hospitality, financial-services,
education or sports-technology. The [framework](skills/whythen-agent-ready/references/framework.md)
includes browser accessibility, Lighthouse agentic browsing, product feeds, API discovery,
AI traffic governance, citation measurement, reproducible blind benchmarks and security.
Use [the benchmark template](skills/whythen-agent-ready/references/benchmark.json) for independent provider runs.
Optional capabilities are not compulsory. Unknown dimensions stay unscored.

```sh
python3 skills/whythen-agent-ready/scripts/audit.py https://example.com/ --profile startup --page /pricing --page /faq
# Optional: import a separately produced, same-URL local Lighthouse JSON report
python3 skills/whythen-agent-ready/scripts/audit.py https://example.com/ --lighthouse-json lighthouse.json
```

### Commercial and transaction readiness (v0.4)

[Commercial assessment](skills/whythen-agent-ready/references/commercial.md) covers
brand visibility, buyer intent, competitor evidence, external authority, conversion
and a 30/60/90-day roadmap. [Payment assessment](skills/whythen-agent-ready/references/payments.md)
covers x402 HTTP v1/v2 challenge candidates, AP2, ACP and ordinary checkout.
Payments are optional: the scanner never signs, pays, calls a facilitator or submits checkout.
Pass only an explicitly approved public GET payment resource with `--payment-path /approved-resource`.
No guessed payment routes are probed. AP2/ACP and sandbox controls require separate evidence.

```sh
python3 skills/whythen-agent-ready/scripts/audit.py https://example.com/ --profile startup --page /pricing > audit.json
python3 skills/whythen-agent-ready/scripts/report.py audit.json > executive-baseline.md
```

## Try it in ChatGPT Work (no permanent installation required)

1. [Download the packaged skill ZIP](https://github.com/why-then/whythen-agent-ready/releases/latest/download/whythen-agent-ready.zip).
2. Open a ChatGPT Work chat, attach the ZIP and paste the prompt below. Replace the brackets with your business details.
3. Review the results. If the chat cannot unpack the archive, access the web, or run Python, use the [local workflow](#run-locally) and provide the resulting JSON. The assistant must identify any untested checks.

> Read SKILL.md and its referenced files from the attached whythen-agent-ready.zip. Audit my public website [URL]. We sell [service] to [buyer] when they struggle with [problem]. Our goal is [conversion]. Start with the public HTTP baseline. Prepare an unbranded buyer prompt for a separate clean chat, then compare the evidence on my website and other sources. Give me prioritised tickets and replacement copy. Do not change or deploy anything.

For an independent blind discovery result, start a **separate brand-free chat** with web search, no connected company tools, and the unbranded prompt. Do not provide this ZIP, brand name, or website URL to that chat. Return its answer to the audit chat. Use the [buyer protocol](skills/whythen-agent-ready/references/buyer.md) to keep the blind result separate from the named follow-up.

## Real-world example: PerformAce

The public [PerformAce baseline audit](examples/performace-baseline-2026-12-29.md) demonstrates why HTTP 200 is not the same as machine-readable content. The released helper identified a sitemap returning HTML and a homepage that returned HTML to a Markdown request. A separate source inspection found usable metadata but little text in the initial HTML response. The example includes reproducible commands, evidence, prioritised fixes and retest criteria; it does not claim recommendations or rankings improved. The [expanded agent-readiness baseline](examples/performace-agent-readiness-2026-12-29.md) shows the exact llms.txt, provider-policy and optional discovery checks against the same unchanged site. The [v0.3 multi-route audit](examples/performace-readiness-v3-2026-12-29.md) uses the sports-technology profile and tests eight explicit public routes; it records the raw evidence and untested dimensions. The [v0.4 fresh commercial and transaction-readiness audit](examples/performace-readiness-v4-2026-12-29.md) includes 22 probes, current rendered conversion evidence, named competitor research, a six-dimension review and prioritized roadmap.

If your assistant has access to your website project, follow up with this request.

> Apply the approved tickets in this checkout. Show me the diff, run the tests and prepare a rollback plan. Leave deployment to me.

## Install

Review [the skill](skills/whythen-agent-ready/SKILL.md) and its [Python helper](skills/whythen-agent-ready/scripts/audit.py). Use the packaged `whythen-agent-ready.zip` or build it with `python3 package.py` from the repository root. The GitHub source archive contains the whole project and has a different layout.

- [Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude) — enable code execution and file creation, open Skills and upload the skill ZIP.
- [ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) — where skill upload is available, use Plugins → Skills → Add → Upload from your computer. Otherwise use the no-install Work workflow above; attaching a ZIP is not a permanent skill installation. A skill-only plugin can also distribute the same files where supported.
- Claude Code or Codex — copy `skills/whythen-agent-ready` into the website project's `.claude/skills/` or `.agents/skills/` respectively.

## Build visitor tools

The installed audit skill can also generate a separate skill for your visitors, a read-only [MCP server](https://github.com/modelcontextprotocol/python-sdk) and a [WebMCP](https://webmachinelearning.github.io/webmcp/) action to open an existing assessment. Choose modules independently. This example uses fictional data and writes only to a new preview folder.

```sh
python3 skills/whythen-agent-ready/scripts/build_agents.py skills/whythen-agent-ready/assets/example.json preview --include skill mcp webmcp
```

[Integration guide](skills/whythen-agent-ready/references/agents.md) · [Example configuration](skills/whythen-agent-ready/assets/example.json)

The server supplies pricing, case studies and a link. It accepts no tool arguments. WebMCP only scrolls. Summary sharing and lead attribution require adapting the existing site. No automatic installation, publishing or account access.

To test the generated server in an isolated Python environment run `python3 -m pip install -r skills/whythen-agent-ready/assets/requirements.txt` and `python3 tests/agents_http.py`. Node.js enables the mocked browser test.

## Workflow

```mermaid
flowchart TD
  scope[Confirm audience, scope and permissions] --> http[HTTP checks]
  scope --> agent_scope[Select optional integrations] --> tickets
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

The agent follows [the DAG](skills/whythen-agent-ready/references/dag.json). Audit mode stops at tickets and reports findings. Record unavailable observations as untested. Stop dependent changes if permission, facts or tests are missing. The Python helper prints dependencies and executes only the public HTTP checks. It has no account access or deployment commands.

## Run locally

Python 3.10+ with standard library. Replace the example with your own public HTTPS origin.

```sh
python3 skills/whythen-agent-ready/scripts/audit.py --plan
python3 skills/whythen-agent-ready/scripts/audit.py https://example.com/
python3 -m unittest discover -s tests -v
python3 package.py
```

The default twelve fixed read-only GETs check HTML, Markdown negotiation and alternate root paths, robots.txt, sitemap.xml, llms.txt (plus singular alias and optional full file), optional visitor-skill/A2A metadata, and a likely-absent path. The output includes initial HTML body heuristics and advisory provider policy indications for ChatGPT/OpenAI, Claude/Anthropic and Google; Grok requires a separate web-enabled test. The [agent-readiness checklist](skills/whythen-agent-ready/references/readiness.md) explains automated vs manual checks, current provider documentation, and optional MCP/WebMCP/A2A integration verification. Selected profiles add two optional metadata probes for OpenAPI and OAuth protected resource discovery. Explicit public routes (max ten) include response hashes, canonical links and selected JSON-LD claims; identical HTML is a review signal, not proof a rendered route is absent. Schema v4 adds transaction readiness, commercial follow-up and evidence-based executive reporting. Requires public IPv4 and direct HTTPS. No redirects or credentials. Responses over 1 MiB need manual review. A representation candidate is a content-type and body heuristic. Review actual meaning, linked resources and crawler policies separately. JSON parsing alone cannot establish schema validity.

## Hypothetical example finding

A buyer asks for a technical leader to stabilise a ten-person team. The provider misses the shortlist. When named, the assistant quotes an obsolete fee. Supplying the service page corrects the price. Record three observations. Check current pages and downloadable materials for conflicting fees before editing anything. If the live sources agree, investigate the cited source and recrawl status. Avoid guessing why a model used old information.

Use [the buyer protocol](skills/whythen-agent-ready/references/buyer.md) in separate clean ChatGPT, Claude and Grok sessions. A skill cannot independently query another assistant without access. Keep blind mentions, prompted rankings and qualified leads separate.

## Work with Why Then

For a hands-on review, integration into your existing site or ongoing testing against real buyer questions, [talk to Patrick at Why Then](https://whythen.us/#contact). Keep customer data and private site reports out of public GitHub issues.

If you find the toolkit useful, star the repository. Share reproducible findings or issues without disclosing private customer data.

Released under the [MIT License](LICENSE).
