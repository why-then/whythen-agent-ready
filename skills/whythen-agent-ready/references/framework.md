# Why Then Agent Readiness Framework

Six dimensions: **Discover** (find the business), **Understand** (accurate usable facts),
**Recommend** (credible buyer shortlist), **Interact** (safe customer journey),
**Transact** (optional payment and commerce readiness), **Govern** (access, control, security and measurement). See [transaction readiness](payments.md) and [commercial assessment](commercial.md).

Choose a profile from profiles.json. The general profile fits any public site. Use a
small-business, startup, enterprise or industry profile for relevant follow-up checks.
Profiles are additive advice, not a declaration that every business needs an API.
Run multiple profiles if needed; do not add their counts as independent observations.

## Evidence and maturity

For each dimension, retain URL, timestamp, method, expected vs observed result,
supporting evidence, owner decision, limitations and next acceptance test. Findings
are not rankings. A 200 response, parser success, schema or protocol filename does
not prove availability, provider adoption, security or conversion.

| Level | Evidence requirement |
|---|---|
| 1 Initial | Observed blockers or no implemented capability (verified, not merely unknown) |
| 2 Developing | Evidence of partial implementation and documented gaps |
| 3 Functional | Representative applicable checks pass, no critical failures for the defined scope |
| 4 Verified | Independent end-to-end tests and owner-reviewed claims/controls pass |
| 5 Continuously measured | Level 4 plus ongoing monitoring, regression tests, ownership and retest history |

Leave level null for untested dimensions; exclude irrelevant optional capabilities.
Do not average levels into a universal score. Report scope, denominator, evidence
and date. The automated framework intentionally leaves maturity null because buyer,
rendered, governance and action checks need manual evidence.

## Browser and accessibility

Use current Chrome Lighthouse on a public approved page, with a local clean browser
profile; avoid authenticated pages and personal account data. If installed:
```sh
lighthouse https://example.com/ --output=json --output-path=./lighthouse.json
python3 scripts/audit.py https://example.com/ --lighthouse-json ./lighthouse.json
```
Alternatively export a JSON report via Chrome DevTools. The importer checks requested
and final URL, reports category presence, version, runtime error and selected audit results.
Check the installed version's actual categories; if agentic browsing is missing, mark
it untested. Never install software silently or imply legacy accessibility results
verify WebMCP. Inspect visible text, labels, links, form controls, focus, layout shifts
and a safe conversion destination. Test ordinary navigation separately from tools.
[Chrome agentic browsing](https://developer.chrome.com/docs/lighthouse/agentic-browsing/scoring)
and [WebMCP](https://developer.chrome.com/docs/modern-web-guidance/guides/webmcp/webmcp)
describe browser checks; WebMCP is an early-preview capability, not universal.

## Commerce and interoperability

For a merchant, verify product IDs, variant and availability consistency, current
currency/price, images, returns/shipping, checkout and feed refresh from authorized
catalog sources. Review [OpenAI merchant feeds](https://developers.openai.com/commerce/guides/submit-product-feeds)
and [Google merchant structured data](https://developers.google.com/search/docs/appearance/structured-data/merchant-listing).
Do not invent feeds or upload catalogs without permission. Test checkout in a sandbox,
never charge a payment. For SaaS and enterprise, check approved OpenAPI, MCP, A2A,
skill and OAuth declarations, actual supported actions and authorization. Public JSON
candidates alone are not protocol validation. Do not call guessed tools, access
accounts, or perform live mutation. Identity and bot authentication are distinct from
user permission. Consult [MCP authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Governance and measurement

Review search, user-agent and training policies independently; compare with
owner-approved WAF/CDN logs and verified crawler identity. Never bypass blocks.
[Cloudflare AI Crawl Control](https://developers.cloudflare.com/ai-crawl-control/)
is one implementation option. With authorized access review Search Console,
[Bing AI Performance](https://blogs.bing.com/webmaster/2026/2/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview/),
referrers, consent and conversion attribution. Separate citations from ranking,
visits from conversions and unknown from zero. Freeze buyer prompts using benchmark.json;
run each in separate clean sessions and repeat after release and recrawl.
Record competitors and exact cited URLs, not fabricated provider results.

For existing agent systems review prompt injection, minimum privileges, input validation,
data isolation, action confirmation, rate limits, audit logs, incident response and
revocation using [OWASP agent security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html).
Use synthetic data and approved environments. No vulnerability exploitation against
public sites. Keep health, financial, youth and customer records out of public reports.
Provider guidance evolves; verify official docs before implementing. Google Search
does not require llms.txt or special AI markup: [Google AI optimization guide](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide).
