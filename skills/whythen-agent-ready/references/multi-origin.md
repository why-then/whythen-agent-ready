# Multi-origin protocol verification (v0.7)

The new multi-origin report format retains v0.6 per-origin evidence, but provides a single business-level consolidated JSON, Markdown, HTML, SVG and CSV matrices. Use exact explicitly authorized public HTTPS origins with roles website, api, documentation, application or commerce. Never scan arbitrary discovered subdomains or follow redirects automatically. The API role excludes marketing-only sitemap/content/commercial findings from its scored lens, but retains raw responses for review.

## Reproducible workflow

1. Run `audit.py` on each exact origin; name separate raw outputs. Scope public pages explicitly, including only documented safe GET resources; payment challenge inspection is unsigned, never retry with a payment.
2. Create a manifest (see templates/multi-origin.json) with raw file paths relative to the manifest and role, optional per-origin v0.6 manual evidence, and business-level `provider_runs` as defined in provider-protocols.md. Use six separate independent blind and named sessions; record exact submitted prompts, observed responses, provider provenance, and available citations. Mark sign-in blockers explicitly. Never claim that a provider was tested because another one answered.
3. Run `python3 scripts/multi_origin.py --manifest manifest.json --out report`. Validate using `python3 scripts/multi_origin.py --validate report/assessment.json`. Outputs are role-specific coverage radar, assessment.json/md, dashboard.html, protocol-matrix.csv and backlog.csv. Provider results are counted once per business. Coverage is not maturity.
4. The five stages (discovery, conformance, functionality, security, end-to-end) are assessed independently for each of 14 protocol families per origin. Outcomes are verified, failed, not_discovered, review, blocked, not_applicable. Not discovered is narrowly scoped to inspected paths and resources. Optional protocols may legitimately be absent. Blocked needs a documented prerequisite. No guessed payment requests.

## Version-specific protocol checks

For an explicitly declared, owner-authorized **stateless 2026-07-28 MCP endpoint** only:
```sh
python3 scripts/multi_origin.py --mcp-list https://example.com/ /declared-mcp 2026-07-28
```
The single JSON-RPC tools/list request validates response structure and counts unique tool definitions; no invocation, no credentials, no redirects, no session creation, bounded response. SSE-only responses and legacy versions require separately authorized evidence. Use the returned result as `mcp_result` on the matching origin after verifying scope; never present list discovery as a complete conformance or functional tool test. The July 2026 [MCP revision](https://modelcontextprotocol.io/specification/2026-07-28/changelog) removed the initialize handshake for its stateless transport; earlier revisions differ.

For advanced checks, the local report imports independently executed, scoped protocol evidence from the owner's authorized sandbox. This toolkit does not automatically implement full external conformance suites, send transactions, invoke arbitrary tools, or certify security. Each stage includes acceptance criteria and specification link. Run version-specific official tools/fixtures in the authorized sandbox where applicable, capture expected/actual, success and denial, sanitized artifact references and UTC time. Use synthetic records only. Never record tokens, child data, wallets, real payment credentials or private account identifiers in public reports. No real funds or orders.

Example per-origin `protocol_evidence` item (fictional, replace with actual evidence):
```json
{"origin":"https://example.com/","protocol":"ACP","stage":"end_to_end","outcome":"blocked","source":"owner-approved sandbox test plan","observed_at":"2026-12-29T00:00:00+00:00","detail":"Sandbox endpoint and test payment credentials required; no transaction attempted.","mode":"public_inspection"}
```
Verified security, functionality and end-to-end stages require authorized_sandbox provenance; not_applicable requires owner_decision. Imported evidence is operator-attested, not an automated certification. A fixture test of the auditor does not verify the audited business. Compare business results by same origin, role, stable finding IDs and identical prompt; never treat more coverage as better maturity.
