# Agent readiness — executive baseline

Origin: https://performace.app/
UTC: 2026-12-29T16:08:42.593627+00:00
Profile: sports-technology

## Executive summary

22 public HTTP responses attempted; 3 automated findings, 19 review signals, 1 observed checks, 0 optional absences, 18 untested. These are not a maturity score or evidence of rankings.

| Dimension | Findings | Review | Observed | Untested |
|---|---:|---:|---:|---:|
| Discover | 2 | 10 | 1 | 1 |
| Understand | 1 | 7 | 0 | 2 |
| Recommend | 0 | 0 | 0 | 5 |
| Interact | 0 | 2 | 0 | 3 |
| Transact | 0 | 0 | 0 | 4 |
| Govern | 0 | 0 | 0 | 3 |

## Evidence and actions

| ID | State | Priority | Next action |
|---|---|---|---|
| page:/ai-data | review | P1 | Verify rendered route and route-specific canonical/metadata; consider prerendering. |
| page:/beta | review | P1 | Verify rendered route and route-specific canonical/metadata; consider prerendering. |
| page:/coaches | review | P1 | Verify rendered route and route-specific canonical/metadata; consider prerendering. |
| page:/coppa | review | P1 | Verify rendered route and route-specific canonical/metadata; consider prerendering. |
| page:/faq | review | P1 | Verify rendered route and route-specific canonical/metadata; consider prerendering. |
| page:/how | review | P1 | Verify rendered route and route-specific canonical/metadata; consider prerendering. |
| page:/parents | review | P1 | Verify rendered route and route-specific canonical/metadata; consider prerendering. |
| page:/pricing | review | P1 | Verify rendered route and route-specific canonical/metadata; consider prerendering. |
| page:/privacy | review | P1 | Verify rendered route and route-specific canonical/metadata; consider prerendering. |
| page:/trust | review | P1 | Verify rendered route and route-specific canonical/metadata; consider prerendering. |
| sitemap | finding | P1 | Serve real XML with canonical public URLs. |
| soft_404 | finding | P1 | Return a truthful status for confirmed absent paths. |
| raw_html | finding | P1 | Ensure essential public content is available in initial HTML. |
| structured_data | review | P1 | Compare declared facts, offers, ratings, availability and identity against rendered pages and authoritative terms. |
| a2a_card | review | P2 | Only expose metadata for a real, approved service; otherwise return 404. |
| visitor_skill_index | review | P2 | Only expose metadata for a real, approved service; otherwise return 404. |
| index_html_markdown | review | P2 | Optional resource; serve valid content or truthful 404. |
| index_markdown | review | P2 | Optional resource; serve valid content or truthful 404. |
| llm_singular | review | P2 | Optional resource; serve valid content or truthful 404. |
| llms | review | P2 | If intended, serve a curated Markdown index; otherwise return 404. |
| llms_full | review | P2 | Optional resource; serve valid content or truthful 404. |
| markdown_negotiation | review | P2 | Optional: serve equivalent Markdown with Vary: Accept if negotiation is implemented. |
| brand_visibility | untested | — | Check named search results and independent listings; distinguish indexed pages from brand recognition. |
| robots | observed | — | — |
| agent_security | untested | — | With authorization, review least privilege, injection defenses, consent, approvals, logs and data exposure; do not exploit live endpoints. |
| commercial_roadmap | untested | — | Prioritize by buyer impact, dependencies, estimated effort, owners and 30/60/90-day acceptance criteria. |
| traffic_governance | untested | — | With owner access, inspect verified bot access, WAF decisions, training preferences and crawl logs. |
| browser_journey | untested | — | Render navigation, accessibility labels, forms and safe CTA destinations; no submission. |
| conversion_readiness | untested | — | Trace customer install, booking, trial or checkout to the public destination without submitting. |
| lighthouse | untested | — | Import a Lighthouse JSON report for this same URL; inspect agentic browsing, accessibility, CLS and tool registration. |
| blind_recommendations | untested | — | Fresh unbranded searches in ChatGPT, Claude, Grok; capture citations, ordering and dates. |
| citation_analytics | untested | — | With owner access, review Search Console, Bing AI Performance and referral attribution; unknown stays unknown. |
| competitor_intelligence | untested | — | Compare primary-source product, price, availability and proof; do not call a brand-aware search a blind recommendation. |
| customer_intent | untested | — | Identify buyer problems and natural-language queries; label hypotheses separately from measured query demand. |
| external_authority | untested | — | Check independent reviews, directories, reporting and citations; absence in sampled results is not proof of absence. |
| agent_payment_protocols | untested | — | Review documented x402, AP2, ACP or other supported payment paths; inspect only approved public discovery and unsigned GET challenges. |
| payment_applicability | untested | — | Determine whether the business needs ordinary checkout, commerce feeds or machine-to-machine paid API access. |
| payment_controls | untested | — | With owner-approved sandbox, review amount/currency, spending caps, authority, consent, confirmation, expiry, idempotency, receipts, refunds and revocation; never transact in public audit. |
| x402 | untested | — | No declared payment GET endpoint supplied; no x402 challenge observed on tested URLs. |
| claim_ledger | untested | — | Compare visible claims, pricing, availability, evidence and independent sources. |
| sports_product | untested | — | Verify supported sports, app platform/install links, beta status, methodology and youth privacy. |

## Commercial and technical decisions (complete with owner evidence)

- Buyer intents, target audience, positioning and conversion goal.
- Named brand search, independent sources, competitor facts and frozen blind tests.
- Product, pricing and evidence ledger; verified install/booking/trial destination.
- Applicable transaction model, approved payment endpoints, sandbox controls or explicit not applicable.
- Assign owners, estimated effort (S/M/L with assumptions), dependencies, acceptance tests and rollback.

## 30/60/90-day roadmap (proposed sequencing, not an estimate)

- Days 1–30: fix confirmed conversion, discovery and factual blockers; establish baseline.
- Days 31–60: resolve verified evidence gaps, document product and test approved integrations.
- Days 61–90: repeat independent benchmarks after recrawl, measure conversion, review governance and optional payment pilots.

No payment, booking, installation, account action or privileged inspection is performed by this report. Manual evidence remains separate; see raw JSON for observations. No universal score or promised uplift.
