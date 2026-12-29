# PerformAce — Multi-origin agent readiness v0.7

Captured public HTTP probes: 41; completed provider runs: 4/12. Discovery is distinct from conformance and sandbox execution.

![Evidence coverage by origin](radar.svg)

## Independent provider tests
| Provider | Phase | Status | Rank | Candidates | Accuracy | Notes |
|---|---|---|---|---|---|---|
| ChatGPT | blind | completed | — | Hudl; Veo; Trace; Onform; Balltime | — | Full exact prompt verified before sending; web results and final response controls visible. PerformAce not in five ranked recommendations. Claims about competitors not independently verified in this benchmark. |
| ChatGPT | named | completed | — | PerformAce | Partially corroborated: current Apple lookup supports free listing/version; no independent confirmation of app feature parity or privacy controls. Alternate TestFlight claim unconfirmed. | Final response separated website claims and actual technical proof; reported pricing unknown, App Store listing exists, beta enrollment unavailable, Android and independent security unverified. Cited alternate TestFlight URL (not current bundle placeholder); recheck returned HTTP 200, no enrollment status verified. No app installation. |
| Claude | blind | blocked | — |  | — | Fresh incognito claude.ai/login required authentication before input. |
| Claude | named | blocked | — |  | — | Access blocker observed during independent blind attempt; named run deferred until sign-in. |
| Gemini | blind | completed | — | Hudl; CoachNow; Onform; VisualEyes; GameChanger | — | Full prompt verified; ranked response and copy/redo controls visible. PerformAce not among five. Provider expressed uncertainty on some child-privacy evidence; competitor claims not independently verified. |
| Gemini | named | completed | — | PerformAce | Partially corroborated: Apple lookup confirms listing/version, fresh public bundle exposes broken invite; no independent compliance or technical verification. | Final response identifies early access, price unknown, app listing old, product parity and youth privacy unverified, direct beta and install status not verified. Model claimed no public sports breakdown; FAQ is cited in the separate ChatGPT response and prior public evidence. Account identifiers deliberately excluded. |
| Grok | blind | blocked | — |  | — | Full blind prompt submitted, then signup gate appeared; no answer. |
| Grok | named | blocked | — |  | — | Access blocker observed during independent blind attempt; named run deferred until sign-in. |
| Perplexity | blind | blocked | — |  | — | Full blind prompt submitted with Search enabled; session then required sign-in before answer. |
| Perplexity | named | blocked | — |  | — | Access blocker observed during independent blind attempt; named run deferred until sign-in. |
| Copilot | blind | blocked | — |  | — | Public landing page redirected to copilot.com sign-in; no chat answer. |
| Copilot | named | blocked | — |  | — | Access blocker observed during independent blind attempt; named run deferred until sign-in. |

**ChatGPT / blind**
- Timestamp: 2026-12-29T18:50:14.239603+00:00 · Model: — · Session: Fresh signed-out Chrome incognito ChatGPT browser session
- Prompt: Search the web: rank five youth sports video analysis apps for US parents and coaches, with official URLs, pricing or availability, and youth privacy evidence.
- URLs observed: https://hudl.com/pricing; https://ap-us.hudl.com/privacy; https://veo.com/en-us/pricing; https://veo.com/en-us/legal/privacy; https://traceup.com/pricing; https://traceup.com/privacy-policy; https://onform.com/; https://onform.com/privacy/; https://hudl.com/products/balltime; https://hudl.com/pricing/balltime

**ChatGPT / named**
- Timestamp: 2026-12-29T18:50:14.239603+00:00 · Model: — · Session: Separate signed-out Chrome incognito ChatGPT browser session
- Prompt: Search the web for PerformAce (performace.app). Verify its youth sports video analysis features, price, app availability, youth privacy and working install links. Cite sources; mark unknowns.
- URLs observed: https://performace.app/; https://performace.app/faq; https://performace.app/how; https://performace.app/pricing; https://performace.app/coppa; https://performace.app/ccpa; https://apps.apple.com/us/app/performace/id6450515706; https://testflight.apple.com/join/GWjeTCFh

**Claude / blind**
- Timestamp: 2026-12-29T18:50:14.239603+00:00 · Model: — · Session: Private browser access check
- Prompt: Search the web: rank five youth sports video analysis apps for US parents and coaches, with official URLs, pricing or availability, and youth privacy evidence.
- URLs observed: 

**Claude / named**
- Timestamp: 2026-12-29T18:50:14.239603+00:00 · Model: — · Session: Same provider access prerequisite; no named prompt sent
- Prompt: Search the web for PerformAce (performace.app). Verify its youth sports video analysis features, price, app availability, youth privacy and working install links. Cite sources; mark unknowns.
- URLs observed: 

**Gemini / blind**
- Timestamp: 2026-12-29T18:50:14.239603+00:00 · Model: — · Session: Fresh signed-out Chrome incognito Gemini browser session
- Prompt: Search the web: rank five youth sports video analysis apps for US parents and coaches, with official URLs, pricing or availability, and youth privacy evidence.
- URLs observed: https://www.hudl.com; https://www.hudl.com/privacy/exercise-my-privacy-rights; https://coachnow.com; https://onform.com; https://www.visualeyesapp.com; https://gc.com

**Gemini / named**
- Timestamp: 2026-12-29T18:50:14.239603+00:00 · Model: — · Session: Separate signed-in Gemini temporary chat; retry after prior session interrupted
- Prompt: Search the web for PerformAce (performace.app). Verify its youth sports video analysis features, price, app availability, youth privacy and working install links. Cite sources; mark unknowns.
- URLs observed: https://performace.app/; https://apps.apple.com/us/app/performace/id6450515706

**Grok / blind**
- Timestamp: 2026-12-29T18:50:14.239603+00:00 · Model: — · Session: Private browser access check
- Prompt: Search the web: rank five youth sports video analysis apps for US parents and coaches, with official URLs, pricing or availability, and youth privacy evidence.
- URLs observed: 

**Grok / named**
- Timestamp: 2026-12-29T18:50:14.239603+00:00 · Model: — · Session: Same provider access prerequisite; no named prompt sent
- Prompt: Search the web for PerformAce (performace.app). Verify its youth sports video analysis features, price, app availability, youth privacy and working install links. Cite sources; mark unknowns.
- URLs observed: 

**Perplexity / blind**
- Timestamp: 2026-12-29T18:50:14.239603+00:00 · Model: — · Session: Private browser access check
- Prompt: Search the web: rank five youth sports video analysis apps for US parents and coaches, with official URLs, pricing or availability, and youth privacy evidence.
- URLs observed: 

**Perplexity / named**
- Timestamp: 2026-12-29T18:50:14.239603+00:00 · Model: — · Session: Same provider access prerequisite; no named prompt sent
- Prompt: Search the web for PerformAce (performace.app). Verify its youth sports video analysis features, price, app availability, youth privacy and working install links. Cite sources; mark unknowns.
- URLs observed: 

**Copilot / blind**
- Timestamp: 2026-12-29T18:50:14.239603+00:00 · Model: — · Session: Private browser access check
- Prompt: Search the web: rank five youth sports video analysis apps for US parents and coaches, with official URLs, pricing or availability, and youth privacy evidence.
- URLs observed: 

**Copilot / named**
- Timestamp: 2026-12-29T18:50:14.239603+00:00 · Model: — · Session: Same provider access prerequisite; no named prompt sent
- Prompt: Search the web for PerformAce (performace.app). Verify its youth sports video analysis features, price, app availability, youth privacy and working install links. Cite sources; mark unknowns.
- URLs observed: 

## https://performace.app/ — website
Public HTTP probes: 25 · captured 2026-12-29T18:43:23.391054+00:00

### Protocol verification
| Protocol | discovery | conformance | functionality | security | end_to_end |
|---|---|---|---|---|---|
| llms.txt | not_discovered | blocked | blocked | blocked | blocked |
| llm.txt | not_discovered | blocked | blocked | blocked | blocked |
| llms-full.txt | not_discovered | blocked | blocked | blocked | blocked |
| Markdown negotiation | not_discovered | blocked | blocked | blocked | blocked |
| MCP | not_discovered | blocked | blocked | blocked | blocked |
| WebMCP | not_discovered | blocked | blocked | blocked | blocked |
| A2A | not_discovered | blocked | blocked | blocked | blocked |
| Visitor skills | not_discovered | blocked | blocked | blocked | blocked |
| OpenAPI | not_discovered | blocked | blocked | blocked | blocked |
| OAuth metadata | not_discovered | blocked | blocked | blocked | blocked |
| x402 | not_discovered | blocked | blocked | blocked | blocked |
| AP2 | not_discovered | blocked | blocked | blocked | blocked |
| ACP | not_discovered | blocked | blocked | blocked | blocked |
| Ordinary checkout | blocked | blocked | blocked | blocked | blocked |

**llms.txt**
- discovery: **not_discovered** — HTTP 200 text/html instead of expected machine representation; may be fallback; not proof of origin-wide absence. Acceptance: Identify declared capability or explicitly record where it was not discovered. Source: https://performace.app/llms.txt · 2026-12-29T18:43:23.391054+00:00
- conformance: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Markdown index shape, title and accurate links Source: https://llmstxt.org/ · 2026-12-29T18:43:23.391054+00:00
- functionality: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Retrieve referenced content without JS Source: https://llmstxt.org/ · 2026-12-29T18:43:23.391054+00:00
- security: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: No confidential or misleading content Source: https://llmstxt.org/ · 2026-12-29T18:43:23.391054+00:00
- end_to_end: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Independent provider retrieval Source: https://llmstxt.org/ · 2026-12-29T18:43:23.391054+00:00

**llm.txt**
- discovery: **not_discovered** — HTTP 200 text/html instead of expected machine representation; may be fallback; not proof of origin-wide absence. Acceptance: Identify declared capability or explicitly record where it was not discovered. Source: https://performace.app/llm.txt · 2026-12-29T18:43:23.391054+00:00
- conformance: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Optional alias; valid text Source: https://llmstxt.org/ · 2026-12-29T18:43:23.391054+00:00
- functionality: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Equivalent canonical index Source: https://llmstxt.org/ · 2026-12-29T18:43:23.391054+00:00
- security: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: No confidential content Source: https://llmstxt.org/ · 2026-12-29T18:43:23.391054+00:00
- end_to_end: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Independent retrieval Source: https://llmstxt.org/ · 2026-12-29T18:43:23.391054+00:00

**llms-full.txt**
- discovery: **not_discovered** — HTTP 200 text/html instead of expected machine representation; may be fallback; not proof of origin-wide absence. Acceptance: Identify declared capability or explicitly record where it was not discovered. Source: https://performace.app/llms-full.txt · 2026-12-29T18:43:23.391054+00:00
- conformance: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Optional full text, valid representation Source: https://llmstxt.org/ · 2026-12-29T18:43:23.391054+00:00
- functionality: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Factual completeness and working links Source: https://llmstxt.org/ · 2026-12-29T18:43:23.391054+00:00
- security: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: No private data Source: https://llmstxt.org/ · 2026-12-29T18:43:23.391054+00:00
- end_to_end: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Independent retrieval Source: https://llmstxt.org/ · 2026-12-29T18:43:23.391054+00:00

**Markdown negotiation**
- discovery: **not_discovered** — HTTP 200 text/html instead of expected machine representation; may be fallback; not proof of origin-wide absence. Acceptance: Identify declared capability or explicitly record where it was not discovered. Source: https://performace.app/ (Accept: text/markdown) · 2026-12-29T18:43:23.391054+00:00
- conformance: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Text/Markdown representation and Vary: Accept Source: https://llmstxt.org/ · 2026-12-29T18:43:23.391054+00:00
- functionality: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Equivalent content to HTML Source: https://llmstxt.org/ · 2026-12-29T18:43:23.391054+00:00
- security: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: No private data Source: https://llmstxt.org/ · 2026-12-29T18:43:23.391054+00:00
- end_to_end: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Independent retrieval Source: https://llmstxt.org/ · 2026-12-29T18:43:23.391054+00:00

**MCP**
- discovery: **not_discovered** — HTTP 200 text/html instead of expected machine representation; may be fallback; not proof of origin-wide absence. Acceptance: Identify declared capability or explicitly record where it was not discovered. Source: https://performace.app/mcp (conventional only) · 2026-12-29T18:43:23.391054+00:00
- conformance: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Version-matched JSON-RPC discovery and schema Source: https://modelcontextprotocol.io/specification/2026-07-28/changelog · 2026-12-29T18:43:23.391054+00:00
- functionality: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Read-only tools/list and safe tool invocation Source: https://modelcontextprotocol.io/specification/2026-07-28/changelog · 2026-12-29T18:43:23.391054+00:00
- security: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Auth, input validation, least privilege, denial and audit Source: https://modelcontextprotocol.io/specification/2026-07-28/changelog · 2026-12-29T18:43:23.391054+00:00
- end_to_end: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Authorized fixture client workflow Source: https://modelcontextprotocol.io/specification/2026-07-28/changelog · 2026-12-29T18:43:23.391054+00:00

**WebMCP**
- discovery: **not_discovered** — Prior observation: No declared endpoint or runtime evidence supplied; discovery requires owner documentation or inspection. &#124; public_inspection: No modelContext/registerTool literal marker in initial bundle; not a runtime test; lazy-loaded code may differ. Acceptance: Identify declared capability or explicitly record where it was not discovered. Source: https://performace.app/assets/index-B5lR_4vr.js · 2026-12-29T18:50:14.239603+00:00
- conformance: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Inspect actual runtime registration and schema Source: https://webmachinelearning.github.io/webmcp/ · 2026-12-29T18:43:23.391054+00:00
- functionality: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Read-only fixture tool invocation Source: https://webmachinelearning.github.io/webmcp/ · 2026-12-29T18:43:23.391054+00:00
- security: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Consent, scope, error and side-effect controls Source: https://webmachinelearning.github.io/webmcp/ · 2026-12-29T18:43:23.391054+00:00
- end_to_end: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Authorized browser agent fixture Source: https://webmachinelearning.github.io/webmcp/ · 2026-12-29T18:43:23.391054+00:00

**A2A**
- discovery: **not_discovered** — HTTP 200 text/html instead of expected machine representation; may be fallback; not proof of origin-wide absence. Acceptance: Identify declared capability or explicitly record where it was not discovered. Source: https://performace.app/.well-known/agent-card.json · 2026-12-29T18:43:23.391054+00:00
- conformance: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Version-matched card, interfaces, capabilities and skills Source: https://a2a-protocol.org/latest/specification/agent-card/ · 2026-12-29T18:43:23.391054+00:00
- functionality: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Safe fixture task/status flow Source: https://a2a-protocol.org/latest/specification/agent-card/ · 2026-12-29T18:43:23.391054+00:00
- security: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Identity, scope and task isolation Source: https://a2a-protocol.org/latest/specification/agent-card/ · 2026-12-29T18:43:23.391054+00:00
- end_to_end: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Authorized sandbox collaboration Source: https://a2a-protocol.org/latest/specification/agent-card/ · 2026-12-29T18:43:23.391054+00:00

**Visitor skills**
- discovery: **not_discovered** — HTTP 200 text/html instead of expected machine representation; may be fallback; not proof of origin-wide absence. Acceptance: Identify declared capability or explicitly record where it was not discovered. Source: https://performace.app/.well-known/agent-skills/index.json · 2026-12-29T18:43:23.391054+00:00
- conformance: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Valid declared index and referenced skills Source: https://github.com/why-then/whythen-agent-ready · 2026-12-29T18:43:23.391054+00:00
- functionality: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Resolve and inspect approved skill documents Source: https://github.com/why-then/whythen-agent-ready · 2026-12-29T18:43:23.391054+00:00
- security: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: No secrets or untrusted instructions Source: https://github.com/why-then/whythen-agent-ready · 2026-12-29T18:43:23.391054+00:00
- end_to_end: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Independent assistant fixture Source: https://github.com/why-then/whythen-agent-ready · 2026-12-29T18:43:23.391054+00:00

**OpenAPI**
- discovery: **not_discovered** — HTTP 200 text/html instead of expected machine representation; may be fallback; not proof of origin-wide absence. Acceptance: Identify declared capability or explicitly record where it was not discovered. Source: https://performace.app/openapi.json · 2026-12-29T18:43:23.391054+00:00
- conformance: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Validate declared version and schema, operation scopes Source: https://spec.openapis.org/oas/latest.html · 2026-12-29T18:43:23.391054+00:00
- functionality: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Safe documented read-only operation Source: https://spec.openapis.org/oas/latest.html · 2026-12-29T18:43:23.391054+00:00
- security: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Auth, scopes, input and error handling Source: https://spec.openapis.org/oas/latest.html · 2026-12-29T18:43:23.391054+00:00
- end_to_end: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Authorized client fixture Source: https://spec.openapis.org/oas/latest.html · 2026-12-29T18:43:23.391054+00:00

**OAuth metadata**
- discovery: **not_discovered** — HTTP 200 text/html instead of expected machine representation; may be fallback; not proof of origin-wide absence. Acceptance: Identify declared capability or explicitly record where it was not discovered. Source: https://performace.app/.well-known/oauth-protected-resource · 2026-12-29T18:43:23.391054+00:00
- conformance: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Validate protected-resource metadata and issuer Source: https://www.rfc-editor.org/rfc/rfc9728 · 2026-12-29T18:43:23.391054+00:00
- functionality: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Authorized token flow against test client Source: https://www.rfc-editor.org/rfc/rfc9728 · 2026-12-29T18:43:23.391054+00:00
- security: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Scope, audience, expiry and denial Source: https://www.rfc-editor.org/rfc/rfc9728 · 2026-12-29T18:43:23.391054+00:00
- end_to_end: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Authorized sandbox client Source: https://www.rfc-editor.org/rfc/rfc9728 · 2026-12-29T18:43:23.391054+00:00

**x402**
- discovery: **not_discovered** — No payment challenge on 25 captured public GETs; no declared resource verified. Acceptance: Identify declared capability or explicitly record where it was not discovered. Source: https://performace.app · 2026-12-29T18:43:23.391054+00:00
- conformance: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Validate challenge, scheme, amount, network, recipient Source: https://docs.cdp.coinbase.com/x402/how-it-works · 2026-12-29T18:43:23.391054+00:00
- functionality: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Test quote/rejection/receipt in sandbox Source: https://docs.cdp.coinbase.com/x402/how-it-works · 2026-12-29T18:43:23.391054+00:00
- security: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Spend caps, expiry, replay, denial Source: https://docs.cdp.coinbase.com/x402/how-it-works · 2026-12-29T18:43:23.391054+00:00
- end_to_end: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Testnet or sandbox settlement; no real funds Source: https://docs.cdp.coinbase.com/x402/how-it-works · 2026-12-29T18:43:23.391054+00:00

**AP2**
- discovery: **not_discovered** — Prior observation: No declared endpoint or runtime evidence supplied; discovery requires owner documentation or inspection. &#124; public_inspection: No literal agent payments protocol, IntentMandate, PaymentMandate or AP2 matches in initial bundle. No declared mandate endpoint identified by this limited public inspection. Acceptance: Identify declared capability or explicitly record where it was not discovered. Source: https://performace.app/assets/index-B5lR_4vr.js · 2026-12-29T18:50:14.239603+00:00
- conformance: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Versioned mandate schemas and signed-intent evidence Source: https://developers.googleblog.com/developers-guide-to-ai-agent-protocols/ · 2026-12-29T18:43:23.391054+00:00
- functionality: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Sandbox intent/payment mandate and receipt Source: https://developers.googleblog.com/developers-guide-to-ai-agent-protocols/ · 2026-12-29T18:43:23.391054+00:00
- security: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Approval, caps, expiry, revocation and anti-replay Source: https://developers.googleblog.com/developers-guide-to-ai-agent-protocols/ · 2026-12-29T18:43:23.391054+00:00
- end_to_end: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Sandbox authorized payment with receipt Source: https://developers.googleblog.com/developers-guide-to-ai-agent-protocols/ · 2026-12-29T18:43:23.391054+00:00

**ACP**
- discovery: **not_discovered** — Prior observation: No declared endpoint or runtime evidence supplied; discovery requires owner documentation or inspection. &#124; public_inspection: No literal agentic commerce protocol or checkout_sessions matches in initial bundle. No declared checkout integration identified by this limited public inspection. Acceptance: Identify declared capability or explicitly record where it was not discovered. Source: https://performace.app/assets/index-B5lR_4vr.js · 2026-12-29T18:50:14.239603+00:00
- conformance: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Validate checkout and delegated payment contract Source: https://www.agenticcommerce.dev/docs/reference/checkout · 2026-12-29T18:43:23.391054+00:00
- functionality: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Sandbox create/read/update/cancel/complete Source: https://www.agenticcommerce.dev/docs/reference/checkout · 2026-12-29T18:43:23.391054+00:00
- security: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Credential isolation, idempotency, denial and consent Source: https://www.agenticcommerce.dev/docs/reference/checkout · 2026-12-29T18:43:23.391054+00:00
- end_to_end: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Sandbox order and receipt, no fulfillment Source: https://www.agenticcommerce.dev/docs/reference/checkout · 2026-12-29T18:43:23.391054+00:00

**Ordinary checkout**
- discovery: **blocked** — No declared endpoint or runtime evidence supplied; discovery requires owner documentation or inspection. Acceptance: Identify declared capability or explicitly record where it was not discovered. Source: https://performace.app · 2026-12-29T18:43:23.391054+00:00
- conformance: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Accurate public offer, price, terms and destination Source: https://www.agenticcommerce.dev/docs · 2026-12-29T18:43:23.391054+00:00
- functionality: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Authorized test checkout and cancellation Source: https://www.agenticcommerce.dev/docs · 2026-12-29T18:43:23.391054+00:00
- security: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Consent, fraud handling, refund and access controls Source: https://www.agenticcommerce.dev/docs · 2026-12-29T18:43:23.391054+00:00
- end_to_end: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Sandbox purchase without real charge Source: https://www.agenticcommerce.dev/docs · 2026-12-29T18:43:23.391054+00:00

### Priority backlog
| Priority | Finding | Action | Evidence |
|---|---|---|---|
| P0 | Current advertised bundle contains broken TestFlight invitation | Replace placeholder with verified active invite or truthful functioning waitlist. | {&quot;method&quot;:&quot;Trace customer install, booking, trial or checkout to the public destination without submitting.&quot;}; Current homepage references bundle; contains https://testflight.apple.com/join/XXXXXXX.; Fresh GET HTTP 404.; Alternate link cited in ChatGPT named run returned HTTP 200; no enrollment verified; not the link observed in current JS. |
| P1 | Evidence for youth privacy and scientific claims | Publish validated methodology, limitations, consent/data retention and deletion documentation. | {&quot;method&quot;:&quot;Compare visible claims, pricing, availability, evidence and independent sources.&quot;}; ChatGPT and Gemini flagged incomplete verification of actual technical performance and youth privacy; not a compliance determination. |
| P1 | llms | Serve approved curated Markdown index at /llms.txt, with live factual links and correct media type. | {&quot;status&quot;:200,&quot;media_type&quot;:&quot;text/html&quot;} |
| P1 | Page /ai-data | Serve unique route-specific initial HTML and canonical or explicit redirect/404. | {&quot;same_response_as_homepage&quot;:true} |
| P1 | Page /beta | Serve unique route-specific initial HTML and canonical or explicit redirect/404. | {&quot;same_response_as_homepage&quot;:true} |
| P1 | Page /coaches | Serve unique route-specific initial HTML and canonical or explicit redirect/404. | {&quot;same_response_as_homepage&quot;:true} |
| P1 | Page /coppa | Serve unique route-specific initial HTML and canonical or explicit redirect/404. | {&quot;same_response_as_homepage&quot;:true} |
| P1 | Page /faq | Serve unique route-specific initial HTML and canonical or explicit redirect/404. | {&quot;same_response_as_homepage&quot;:true} |
| P1 | Page /how | Serve unique route-specific initial HTML and canonical or explicit redirect/404. | {&quot;same_response_as_homepage&quot;:true} |
| P1 | Page /parents | Serve unique route-specific initial HTML and canonical or explicit redirect/404. | {&quot;same_response_as_homepage&quot;:true} |
| P1 | Page /pricing | Serve unique route-specific initial HTML and canonical or explicit redirect/404. | {&quot;same_response_as_homepage&quot;:true} |
| P1 | Page /privacy | Serve unique route-specific initial HTML and canonical or explicit redirect/404. | {&quot;same_response_as_homepage&quot;:true} |
| P1 | Page /trust | Serve unique route-specific initial HTML and canonical or explicit redirect/404. | {&quot;same_response_as_homepage&quot;:true} |
| P1 | raw html | Prerender/SSR public routes with meaningful initial HTML, canonical and link structure. | {&quot;body_words&quot;:0,&quot;body_headings&quot;:0,&quot;body_links&quot;:0,&quot;canonical_urls&quot;:&#91;&quot;https://performace.app/&quot;&#93;,&quot;schema_summary&quot;:&#91;{&quot;@type&quot;:&quot;Organization&quot;},{&quot;@type&quot;:&quot;WebSite&quot;},{&quot;@type&quot;:&quot;SoftwareApplication&quot;,&quot;operatingSystem&quot;:&quot;iOS, Android, Web&quot;,&quot;offers&quot;:{&quot;price&quot;:&quot;0&quot;,&quot;priceCurrency&quot;:&quot;USD&quot;,&quot;availability&quot;:&quot;https://schema.org/ComingSoon&quot;},&quot;aggregateRating&quot;:{&quot;ratingValue&quot;:&quot;5&quot;,&quot;ratingCount&quot;:&quot;1&quot;}},{&quot;@type&quot;:&quot;FAQPage&quot;}&#93;} |
| P1 | sitemap | Serve genuine XML sitemap referencing canonical public routes. | {&quot;status&quot;:200,&quot;media_type&quot;:&quot;text/html&quot;} |
| P1 | soft 404 | Return genuine 404 for missing paths rather than SPA fallback. | {&quot;status&quot;:200,&quot;same_response_as_homepage&quot;:true} |
| P1 | Resolve product and availability discrepancy | Publish approved feature/platform, availability, price and current store mapping. | {&quot;method&quot;:&quot;Verify supported sports, app platform/install links, beta status, methodology and youth privacy.&quot;}; Apple lookup free v1.0.1.1 dated 2024-04-09.; Both named tests flag current pricing and product parity, including older store listing as unknown. |
| P1 | structured data | Compare declared facts, offers, ratings, availability and identity against rendered pages and authoritative terms. | &#91;{&quot;@type&quot;:&quot;Organization&quot;},{&quot;@type&quot;:&quot;WebSite&quot;},{&quot;@type&quot;:&quot;SoftwareApplication&quot;,&quot;operatingSystem&quot;:&quot;iOS, Android, Web&quot;,&quot;offers&quot;:{&quot;price&quot;:&quot;0&quot;,&quot;priceCurrency&quot;:&quot;USD&quot;,&quot;availability&quot;:&quot;https://schema.org/ComingSoon&quot;},&quot;aggregateRating&quot;:{&quot;ratingValue&quot;:&quot;5&quot;,&quot;ratingCount&quot;:&quot;1&quot;}},{&quot;@type&quot;:&quot;FAQPage&quot;}&#93; |
| P2 | a2a card | Only expose metadata for a real, approved service; otherwise return 404. | {&quot;status&quot;:200,&quot;media_type&quot;:&quot;text/html&quot;} |
| P2 | index html markdown | Optional resource; serve valid content or truthful 404. | {&quot;status&quot;:200,&quot;media_type&quot;:&quot;text/html&quot;} |
| P2 | index markdown | Optional resource; serve valid content or truthful 404. | {&quot;status&quot;:200,&quot;media_type&quot;:&quot;text/html&quot;} |
| P2 | llm singular | Optional resource; serve valid content or truthful 404. | {&quot;status&quot;:200,&quot;media_type&quot;:&quot;text/html&quot;} |
| P2 | llms full | Optional resource; serve valid content or truthful 404. | {&quot;status&quot;:200,&quot;media_type&quot;:&quot;text/html&quot;} |
| P2 | markdown negotiation | Optional: serve equivalent Markdown with Vary: Accept if negotiation is implemented. | {&quot;status&quot;:200,&quot;representation_candidate&quot;:false,&quot;vary_accept&quot;:false} |
| P2 | mcp conventional | Find approved declared MCP endpoint, if useful; verify transport and read-only tool discovery in a separate authorized test. | {&quot;status&quot;:200,&quot;media_type&quot;:&quot;text/html&quot;,&quot;method&quot;:&quot;GET /mcp diagnostic; no universal MCP discovery URL, no protocol negotiation.&quot;} |
| P2 | oauth resource | Only expose metadata for a real, approved service; otherwise return 404. | {&quot;status&quot;:200,&quot;media_type&quot;:&quot;text/html&quot;} |
| P2 | openapi | Only expose metadata for a real, approved service; otherwise return 404. | {&quot;status&quot;:200,&quot;media_type&quot;:&quot;text/html&quot;} |
| P2 | visitor skill index | Only expose metadata for a real, approved service; otherwise return 404. | {&quot;status&quot;:200,&quot;media_type&quot;:&quot;text/html&quot;} |
| P2 | Initial JS does not evidence WebMCP registration | Review supported browser runtime and define read-only public navigation use cases. | {&quot;method&quot;:&quot;Rendered browser registration/tool inspection required; source snippets alone are not proof.&quot;}; No literal matches for navigator.modelContext, modelContext or registerTool; runtime and lazy loads untested. |

Role-filtered findings (not graded on this origin): 

- Fresh raw web GETs, JS extraction, Apple lookup, and two completed blind and named provider pairs. No live browser accessibility or production mutation.

## https://api.performace.app/ — api
Public HTTP probes: 16 · captured 2026-12-29T18:43:38.210495+00:00

### Protocol verification
| Protocol | discovery | conformance | functionality | security | end_to_end |
|---|---|---|---|---|---|
| llms.txt | not_discovered | blocked | blocked | blocked | blocked |
| llm.txt | not_discovered | blocked | blocked | blocked | blocked |
| llms-full.txt | not_discovered | blocked | blocked | blocked | blocked |
| Markdown negotiation | not_discovered | blocked | blocked | blocked | blocked |
| MCP | not_discovered | blocked | blocked | blocked | blocked |
| WebMCP | blocked | blocked | blocked | blocked | blocked |
| A2A | not_discovered | blocked | blocked | blocked | blocked |
| Visitor skills | not_discovered | blocked | blocked | blocked | blocked |
| OpenAPI | not_discovered | blocked | blocked | blocked | blocked |
| OAuth metadata | not_discovered | blocked | blocked | blocked | blocked |
| x402 | not_discovered | blocked | blocked | blocked | blocked |
| AP2 | blocked | blocked | blocked | blocked | blocked |
| ACP | blocked | blocked | blocked | blocked | blocked |
| Ordinary checkout | blocked | blocked | blocked | blocked | blocked |

**llms.txt**
- discovery: **not_discovered** — HTTP 404 at tested path; no claim about other endpoints. Acceptance: Identify declared capability or explicitly record where it was not discovered. Source: https://api.performace.app/llms.txt · 2026-12-29T18:43:38.210495+00:00
- conformance: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Markdown index shape, title and accurate links Source: https://llmstxt.org/ · 2026-12-29T18:43:38.210495+00:00
- functionality: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Retrieve referenced content without JS Source: https://llmstxt.org/ · 2026-12-29T18:43:38.210495+00:00
- security: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: No confidential or misleading content Source: https://llmstxt.org/ · 2026-12-29T18:43:38.210495+00:00
- end_to_end: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Independent provider retrieval Source: https://llmstxt.org/ · 2026-12-29T18:43:38.210495+00:00

**llm.txt**
- discovery: **not_discovered** — HTTP 404 at tested path; no claim about other endpoints. Acceptance: Identify declared capability or explicitly record where it was not discovered. Source: https://api.performace.app/llm.txt · 2026-12-29T18:43:38.210495+00:00
- conformance: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Optional alias; valid text Source: https://llmstxt.org/ · 2026-12-29T18:43:38.210495+00:00
- functionality: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Equivalent canonical index Source: https://llmstxt.org/ · 2026-12-29T18:43:38.210495+00:00
- security: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: No confidential content Source: https://llmstxt.org/ · 2026-12-29T18:43:38.210495+00:00
- end_to_end: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Independent retrieval Source: https://llmstxt.org/ · 2026-12-29T18:43:38.210495+00:00

**llms-full.txt**
- discovery: **not_discovered** — HTTP 404 at tested path; no claim about other endpoints. Acceptance: Identify declared capability or explicitly record where it was not discovered. Source: https://api.performace.app/llms-full.txt · 2026-12-29T18:43:38.210495+00:00
- conformance: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Optional full text, valid representation Source: https://llmstxt.org/ · 2026-12-29T18:43:38.210495+00:00
- functionality: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Factual completeness and working links Source: https://llmstxt.org/ · 2026-12-29T18:43:38.210495+00:00
- security: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: No private data Source: https://llmstxt.org/ · 2026-12-29T18:43:38.210495+00:00
- end_to_end: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Independent retrieval Source: https://llmstxt.org/ · 2026-12-29T18:43:38.210495+00:00

**Markdown negotiation**
- discovery: **not_discovered** — HTTP 200 text/html instead of expected machine representation; may be fallback; not proof of origin-wide absence. Acceptance: Identify declared capability or explicitly record where it was not discovered. Source: https://api.performace.app/ (Accept: text/markdown) · 2026-12-29T18:43:38.210495+00:00
- conformance: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Text/Markdown representation and Vary: Accept Source: https://llmstxt.org/ · 2026-12-29T18:43:38.210495+00:00
- functionality: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Equivalent content to HTML Source: https://llmstxt.org/ · 2026-12-29T18:43:38.210495+00:00
- security: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: No private data Source: https://llmstxt.org/ · 2026-12-29T18:43:38.210495+00:00
- end_to_end: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Independent retrieval Source: https://llmstxt.org/ · 2026-12-29T18:43:38.210495+00:00

**MCP**
- discovery: **not_discovered** — HTTP 404 at tested path; no claim about other endpoints. Acceptance: Identify declared capability or explicitly record where it was not discovered. Source: https://api.performace.app/mcp (conventional only) · 2026-12-29T18:43:38.210495+00:00
- conformance: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Version-matched JSON-RPC discovery and schema Source: https://modelcontextprotocol.io/specification/2026-07-28/changelog · 2026-12-29T18:43:38.210495+00:00
- functionality: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Read-only tools/list and safe tool invocation Source: https://modelcontextprotocol.io/specification/2026-07-28/changelog · 2026-12-29T18:43:38.210495+00:00
- security: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Auth, input validation, least privilege, denial and audit Source: https://modelcontextprotocol.io/specification/2026-07-28/changelog · 2026-12-29T18:43:38.210495+00:00
- end_to_end: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Authorized fixture client workflow Source: https://modelcontextprotocol.io/specification/2026-07-28/changelog · 2026-12-29T18:43:38.210495+00:00

**WebMCP**
- discovery: **blocked** — No declared endpoint or runtime evidence supplied; discovery requires owner documentation or inspection. Acceptance: Identify declared capability or explicitly record where it was not discovered. Source: https://api.performace.app · 2026-12-29T18:43:38.210495+00:00
- conformance: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Inspect actual runtime registration and schema Source: https://webmachinelearning.github.io/webmcp/ · 2026-12-29T18:43:38.210495+00:00
- functionality: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Read-only fixture tool invocation Source: https://webmachinelearning.github.io/webmcp/ · 2026-12-29T18:43:38.210495+00:00
- security: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Consent, scope, error and side-effect controls Source: https://webmachinelearning.github.io/webmcp/ · 2026-12-29T18:43:38.210495+00:00
- end_to_end: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Authorized browser agent fixture Source: https://webmachinelearning.github.io/webmcp/ · 2026-12-29T18:43:38.210495+00:00

**A2A**
- discovery: **not_discovered** — HTTP 404 at tested path; no claim about other endpoints. Acceptance: Identify declared capability or explicitly record where it was not discovered. Source: https://api.performace.app/.well-known/agent-card.json · 2026-12-29T18:43:38.210495+00:00
- conformance: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Version-matched card, interfaces, capabilities and skills Source: https://a2a-protocol.org/latest/specification/agent-card/ · 2026-12-29T18:43:38.210495+00:00
- functionality: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Safe fixture task/status flow Source: https://a2a-protocol.org/latest/specification/agent-card/ · 2026-12-29T18:43:38.210495+00:00
- security: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Identity, scope and task isolation Source: https://a2a-protocol.org/latest/specification/agent-card/ · 2026-12-29T18:43:38.210495+00:00
- end_to_end: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Authorized sandbox collaboration Source: https://a2a-protocol.org/latest/specification/agent-card/ · 2026-12-29T18:43:38.210495+00:00

**Visitor skills**
- discovery: **not_discovered** — HTTP 404 at tested path; no claim about other endpoints. Acceptance: Identify declared capability or explicitly record where it was not discovered. Source: https://api.performace.app/.well-known/agent-skills/index.json · 2026-12-29T18:43:38.210495+00:00
- conformance: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Valid declared index and referenced skills Source: https://github.com/why-then/whythen-agent-ready · 2026-12-29T18:43:38.210495+00:00
- functionality: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Resolve and inspect approved skill documents Source: https://github.com/why-then/whythen-agent-ready · 2026-12-29T18:43:38.210495+00:00
- security: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: No secrets or untrusted instructions Source: https://github.com/why-then/whythen-agent-ready · 2026-12-29T18:43:38.210495+00:00
- end_to_end: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Independent assistant fixture Source: https://github.com/why-then/whythen-agent-ready · 2026-12-29T18:43:38.210495+00:00

**OpenAPI**
- discovery: **not_discovered** — HTTP 404 at tested path; no claim about other endpoints. Acceptance: Identify declared capability or explicitly record where it was not discovered. Source: https://api.performace.app/openapi.json · 2026-12-29T18:43:38.210495+00:00
- conformance: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Validate declared version and schema, operation scopes Source: https://spec.openapis.org/oas/latest.html · 2026-12-29T18:43:38.210495+00:00
- functionality: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Safe documented read-only operation Source: https://spec.openapis.org/oas/latest.html · 2026-12-29T18:43:38.210495+00:00
- security: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Auth, scopes, input and error handling Source: https://spec.openapis.org/oas/latest.html · 2026-12-29T18:43:38.210495+00:00
- end_to_end: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Authorized client fixture Source: https://spec.openapis.org/oas/latest.html · 2026-12-29T18:43:38.210495+00:00

**OAuth metadata**
- discovery: **not_discovered** — HTTP 404 at tested path; no claim about other endpoints. Acceptance: Identify declared capability or explicitly record where it was not discovered. Source: https://api.performace.app/.well-known/oauth-protected-resource · 2026-12-29T18:43:38.210495+00:00
- conformance: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Validate protected-resource metadata and issuer Source: https://www.rfc-editor.org/rfc/rfc9728 · 2026-12-29T18:43:38.210495+00:00
- functionality: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Authorized token flow against test client Source: https://www.rfc-editor.org/rfc/rfc9728 · 2026-12-29T18:43:38.210495+00:00
- security: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Scope, audience, expiry and denial Source: https://www.rfc-editor.org/rfc/rfc9728 · 2026-12-29T18:43:38.210495+00:00
- end_to_end: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Authorized sandbox client Source: https://www.rfc-editor.org/rfc/rfc9728 · 2026-12-29T18:43:38.210495+00:00

**x402**
- discovery: **not_discovered** — No payment challenge on 16 captured public GETs; no declared resource verified. Acceptance: Identify declared capability or explicitly record where it was not discovered. Source: https://api.performace.app · 2026-12-29T18:43:38.210495+00:00
- conformance: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Validate challenge, scheme, amount, network, recipient Source: https://docs.cdp.coinbase.com/x402/how-it-works · 2026-12-29T18:43:38.210495+00:00
- functionality: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Test quote/rejection/receipt in sandbox Source: https://docs.cdp.coinbase.com/x402/how-it-works · 2026-12-29T18:43:38.210495+00:00
- security: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Spend caps, expiry, replay, denial Source: https://docs.cdp.coinbase.com/x402/how-it-works · 2026-12-29T18:43:38.210495+00:00
- end_to_end: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Testnet or sandbox settlement; no real funds Source: https://docs.cdp.coinbase.com/x402/how-it-works · 2026-12-29T18:43:38.210495+00:00

**AP2**
- discovery: **blocked** — No declared endpoint or runtime evidence supplied; discovery requires owner documentation or inspection. Acceptance: Identify declared capability or explicitly record where it was not discovered. Source: https://api.performace.app · 2026-12-29T18:43:38.210495+00:00
- conformance: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Versioned mandate schemas and signed-intent evidence Source: https://developers.googleblog.com/developers-guide-to-ai-agent-protocols/ · 2026-12-29T18:43:38.210495+00:00
- functionality: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Sandbox intent/payment mandate and receipt Source: https://developers.googleblog.com/developers-guide-to-ai-agent-protocols/ · 2026-12-29T18:43:38.210495+00:00
- security: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Approval, caps, expiry, revocation and anti-replay Source: https://developers.googleblog.com/developers-guide-to-ai-agent-protocols/ · 2026-12-29T18:43:38.210495+00:00
- end_to_end: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Sandbox authorized payment with receipt Source: https://developers.googleblog.com/developers-guide-to-ai-agent-protocols/ · 2026-12-29T18:43:38.210495+00:00

**ACP**
- discovery: **blocked** — No declared endpoint or runtime evidence supplied; discovery requires owner documentation or inspection. Acceptance: Identify declared capability or explicitly record where it was not discovered. Source: https://api.performace.app · 2026-12-29T18:43:38.210495+00:00
- conformance: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Validate checkout and delegated payment contract Source: https://www.agenticcommerce.dev/docs/reference/checkout · 2026-12-29T18:43:38.210495+00:00
- functionality: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Sandbox create/read/update/cancel/complete Source: https://www.agenticcommerce.dev/docs/reference/checkout · 2026-12-29T18:43:38.210495+00:00
- security: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Credential isolation, idempotency, denial and consent Source: https://www.agenticcommerce.dev/docs/reference/checkout · 2026-12-29T18:43:38.210495+00:00
- end_to_end: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Sandbox order and receipt, no fulfillment Source: https://www.agenticcommerce.dev/docs/reference/checkout · 2026-12-29T18:43:38.210495+00:00

**Ordinary checkout**
- discovery: **blocked** — No declared endpoint or runtime evidence supplied; discovery requires owner documentation or inspection. Acceptance: Identify declared capability or explicitly record where it was not discovered. Source: https://api.performace.app · 2026-12-29T18:43:38.210495+00:00
- conformance: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Accurate public offer, price, terms and destination Source: https://www.agenticcommerce.dev/docs · 2026-12-29T18:43:38.210495+00:00
- functionality: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Authorized test checkout and cancellation Source: https://www.agenticcommerce.dev/docs · 2026-12-29T18:43:38.210495+00:00
- security: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Consent, fraud handling, refund and access controls Source: https://www.agenticcommerce.dev/docs · 2026-12-29T18:43:38.210495+00:00
- end_to_end: **blocked** — Prerequisite: declared integration and version-matched authorized evidence. No live payment, mutation or user-data operation was attempted. Acceptance: Sandbox purchase without real charge Source: https://www.agenticcommerce.dev/docs · 2026-12-29T18:43:38.210495+00:00

### Priority backlog
| Priority | Finding | Action | Evidence |
|---|---|---|---|
| P2 | markdown negotiation | Optional: serve equivalent Markdown with Vary: Accept if negotiation is implemented. | {&quot;status&quot;:200,&quot;representation_candidate&quot;:false,&quot;vary_accept&quot;:false} |
| P2 | mcp conventional | Find approved declared MCP endpoint, if useful; verify transport and read-only tool discovery in a separate authorized test. | {&quot;status&quot;:404,&quot;media_type&quot;:&quot;application/json&quot;,&quot;method&quot;:&quot;GET /mcp diagnostic; no universal MCP discovery URL, no protocol negotiation.&quot;} |

Role-filtered findings (not graded on this origin): sitemap, raw_html, structured_data, claim_ledger, sports_product, brand_visibility, customer_intent, competitor_intelligence, external_authority, conversion_readiness, commercial_roadmap

- API role: marketing sitemap and site copy are not scored; public GET only; no secret, user, payment or authenticated operations accessed.

## Limitations
- Fresh 41 HTTP probes across two explicit origins; HTTP 200 is not protocol conformance. No API payment challenge at tested paths. No declared MCP server available for live list request; no live tool execution, sandbox transactions, auth checks or user data accessed.
- 4 of 12 provider runs completed; 8 blocked by sign-in. Blind rankings use exact identical prompt and are single sampled responses, not universal rankings. Named Gemini retry was signed-in temporary chat; other completed runs signed-out. Provider model names not displayed; timestamps are recording times.
- Protocol advanced stages require declared integration, exact version and authorized sandbox evidence. No real funds, order, application install or production changes. Public claims are not compliance certification.
