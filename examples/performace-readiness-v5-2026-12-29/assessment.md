# Agentic Readiness Assessment

**PerformAce** · 2026-12-29T17:43:13.600405+00:00 · sports-technology

## Executive summary

22 HTTP probes; 2 pass, 4 fail, 24 review, 12 untested, 0 optional_absent, 0 not_applicable.
Humans and authorized agents are first-class users. Prioritize discoverability, accurate retrieval, safe action, optional transactions and governance.
- **P0: Beta install destination is broken** — A buyer or agent cannot finish the advertised install path.
- **P1: Validate youth and AI claims** — Trust is central for families evaluating youth sport analysis.
- **P1: Verify distinct public HTML: /ai-data** — Agent retrieval and buyer navigation quality; shared root causes should be grouped in implementation.
- **P1: Verify distinct public HTML: /beta** — Agent retrieval and buyer navigation quality; shared root causes should be grouped in implementation.
- **P1: Verify distinct public HTML: /coaches** — Agent retrieval and buyer navigation quality; shared root causes should be grouped in implementation.

## Business profile

- **Name:** PerformAce
- **Audience:** Youth athletes, parents and coaches
- **Goal:** More appropriate app installs and sustained product use by families and coaches.
- **Model:** Early iOS beta / youth sports science platform; current paid offer unconfirmed.

## Readiness assessment

![Six-dimensional radar chart](radar.svg)

Pass rate = pass / (pass + fail); assessed coverage = (pass + fail + review) / eligible checks. No universal maturity score. Optional absences and owner-confirmed not-applicable items excluded.
| Dimension | Pass | Fail | Review | Untested | Determinate pass rate | Coverage |
|---|---:|---:|---:|---:|---:|---:|
| Discover | 2 | 2 | 10 | 0 | 50% (4 rated) | 100% |
| Understand | 0 | 1 | 9 | 0 | 0% (1 rated) | 100% |
| Recommend | 0 | 0 | 2 | 3 | N/A (0 rated) | 40% |
| Interact | 0 | 1 | 2 | 2 | 0% (1 rated) | 60% |
| Transact | 0 | 0 | 0 | 4 | N/A (0 rated) | 0% |
| Govern | 0 | 0 | 1 | 3 | N/A (0 rated) | 25% |

## Technical audit

**robots** · pass
- automated (2026-12-29T17:43:13.600405+00:00): {&quot;status&quot;:200,&quot;media_type&quot;:&quot;text/plain&quot;} — https://performace.app/
**Serve a valid XML sitemap** · fail · P1
- automated (2026-12-29T17:43:13.600405+00:00): {&quot;status&quot;:200,&quot;media_type&quot;:&quot;text/html&quot;} — https://performace.app/
**Llms — representation review** · review · P2
- automated (2026-12-29T17:43:13.600405+00:00): {&quot;status&quot;:200,&quot;media_type&quot;:&quot;text/html&quot;} — https://performace.app/
**Llm Singular — representation review** · review · P2
- automated (2026-12-29T17:43:13.600405+00:00): {&quot;status&quot;:200,&quot;media_type&quot;:&quot;text/html&quot;} — https://performace.app/
**Llms Full — representation review** · review · P2
- automated (2026-12-29T17:43:13.600405+00:00): {&quot;status&quot;:200,&quot;media_type&quot;:&quot;text/html&quot;} — https://performace.app/
**Index Markdown — representation review** · review · P2
- automated (2026-12-29T17:43:13.600405+00:00): {&quot;status&quot;:200,&quot;media_type&quot;:&quot;text/html&quot;} — https://performace.app/
**Index Html Markdown — representation review** · review · P2
- automated (2026-12-29T17:43:13.600405+00:00): {&quot;status&quot;:200,&quot;media_type&quot;:&quot;text/html&quot;} — https://performace.app/
**Deliver meaningful initial HTML** · fail · P1
- automated (2026-12-29T17:43:13.600405+00:00): {&quot;body_words&quot;:0,&quot;body_headings&quot;:0,&quot;body_links&quot;:0,&quot;canonical_urls&quot;:&#91;&quot;https://performace.app/&quot;&#93;,&quot;schema_summary&quot;:&#91;{&quot;@type&quot;:&quot;Organization&quot;},{&quot;@type&quot;:&quot;WebSite&quot;},{&quot;@type&quot;:&quot;SoftwareApplication&quot;,&quot;operatingSystem&quot;:&quot;iOS, Android, Web&quot;,&quot;offers&quot;:{&quot;price&quot;:&quot;0&quot;,&quot;priceCurrency&quot;:&quot;USD&quot;,&quot;availability&quot;:&quot;https://schema.org/ComingSoon&quot;},&quot;aggregateRating&quot;:{&quot;ratingValue&quot;:&quot;5&quot;,&quot;ratingCount&quot;:&quot;1&quot;}},{&quot;@type&quot;:&quot;FAQPage&quot;}&#93;} — https://performace.app/
**Align application structured data** · review · P1
- automated (2026-12-29T17:43:13.600405+00:00): &#91;{&quot;@type&quot;:&quot;Organization&quot;},{&quot;@type&quot;:&quot;WebSite&quot;},{&quot;@type&quot;:&quot;SoftwareApplication&quot;,&quot;operatingSystem&quot;:&quot;iOS, Android, Web&quot;,&quot;offers&quot;:{&quot;price&quot;:&quot;0&quot;,&quot;priceCurrency&quot;:&quot;USD&quot;,&quot;availability&quot;:&quot;https://schema.org/ComingSoon&quot;},&quot;aggregateRating&quot;:{&quot;ratingValue&quot;:&quot;5&quot;,&quot;ratingCount&quot;:&quot;1&quot;}},{&quot;@type&quot;:&quot;FAQPage&quot;}&#93; — https://performace.app/
**Verify distinct public HTML: /faq** · review · P1
- automated (2026-12-29T17:43:13.600405+00:00): {&quot;same_response_as_homepage&quot;:true} — https://performace.app/
**Verify distinct public HTML: /how** · review · P1
- automated (2026-12-29T17:43:13.600405+00:00): {&quot;same_response_as_homepage&quot;:true} — https://performace.app/
**Verify distinct public HTML: /coaches** · review · P1
- automated (2026-12-29T17:43:13.600405+00:00): {&quot;same_response_as_homepage&quot;:true} — https://performace.app/
**Verify distinct public HTML: /parents** · review · P1
- automated (2026-12-29T17:43:13.600405+00:00): {&quot;same_response_as_homepage&quot;:true} — https://performace.app/
**Verify distinct public HTML: /pricing** · review · P1
- automated (2026-12-29T17:43:13.600405+00:00): {&quot;same_response_as_homepage&quot;:true} — https://performace.app/
**Verify distinct public HTML: /beta** · review · P1
- automated (2026-12-29T17:43:13.600405+00:00): {&quot;same_response_as_homepage&quot;:true} — https://performace.app/
**Verify distinct public HTML: /privacy** · review · P1
- automated (2026-12-29T17:43:13.600405+00:00): {&quot;same_response_as_homepage&quot;:true} — https://performace.app/
**Verify distinct public HTML: /trust** · review · P1
- automated (2026-12-29T17:43:13.600405+00:00): {&quot;same_response_as_homepage&quot;:true} — https://performace.app/
**Verify distinct public HTML: /ai-data** · review · P1
- automated (2026-12-29T17:43:13.600405+00:00): {&quot;same_response_as_homepage&quot;:true} — https://performace.app/
**Verify distinct public HTML: /coppa** · review · P1
- automated (2026-12-29T17:43:13.600405+00:00): {&quot;same_response_as_homepage&quot;:true} — https://performace.app/
**Return genuine 404 for missing paths** · fail · P1
- automated (2026-12-29T17:43:13.600405+00:00): {&quot;status&quot;:200,&quot;same_response_as_homepage&quot;:true} — https://performace.app/
**Markdown Negotiation — representation review** · review · P2
- automated (2026-12-29T17:43:13.600405+00:00): {&quot;status&quot;:200,&quot;representation_candidate&quot;:false,&quot;vary_accept&quot;:false} — https://performace.app/
**Validate youth and AI claims** · review · P1
- automated (2026-12-29T17:43:13.600405+00:00): {&quot;method&quot;:&quot;Compare visible claims, pricing, availability, evidence and independent sources.&quot;} — https://performace.app/
- public_search (2026-12-29T17:49:06.981245+00:00): Indexed text describes video-based analysis, consent, no advertising use, and human decision authority. These are public claims, not tests of controls. — https://performace.app/faq
- public_search (2026-12-29T17:49:06.981245+00:00): Apple privacy statement lists health/fitness and user content; developer-reported, not verified by Apple. — https://apps.apple.com/us/app/performace/id6450515706
**Product and availability consistency** · review · P1
- automated (2026-12-29T17:43:13.600405+00:00): {&quot;method&quot;:&quot;Verify supported sports, app platform/install links, beta status, methodology and youth privacy.&quot;} — https://performace.app/
- public_search (2026-12-29T17:49:06.981245+00:00): Indexed FAQ describes youth athletes approximately 7–18, several initial sports, and video-derived movement analysis. — https://performace.app/faq
- public_source (2026-12-29T17:49:06.981245+00:00): Apple lookup returns free v1.0.1.1, release date 2024-04-09; does not establish current app features. — https://itunes.apple.com/lookup?id=6450515706&amp;country=us
- public_search (2026-12-29T17:49:06.981245+00:00): Listing describes iOS / Apple Watch and broader AI, AR, fitness positioning; beta page emphasizes youth. More recent functionality unverified. — https://apps.apple.com/us/app/performace/id6450515706

## AI visibility

**blind recommendations** · untested
- automated (2026-12-29T17:43:13.600405+00:00): {&quot;method&quot;:&quot;Fresh unbranded searches in ChatGPT, Claude, Grok; capture citations, ordering and dates.&quot;} — https://performace.app/
**citation analytics** · untested
- automated (2026-12-29T17:43:13.600405+00:00): {&quot;method&quot;:&quot;With owner access, review Search Console, Bing AI Performance and referral attribution; unknown stays unknown.&quot;} — https://performace.app/
**Named search surfaces PerformAce** · pass
- automated (2026-12-29T17:43:13.600405+00:00): {&quot;method&quot;:&quot;Check named search results and independent listings; distinguish indexed pages from brand recognition.&quot;} — https://performace.app/
- public_search (2026-12-29T17:49:06.981245+00:00): Named search surfaced home, beta, FAQ, and COPPA pages; indexed copies may differ from the live raw HTTP response. — https://performace.app/
**Buyer intent hypotheses** · review · P2
- automated (2026-12-29T17:43:13.600405+00:00): {&quot;method&quot;:&quot;Identify buyer problems and natural-language queries; label hypotheses separately from measured query demand.&quot;} — https://performace.app/
- other (2026-12-29T17:49:06.981245+00:00): Proposed buyer questions derived from stated audience; no query volume or referral data measured. — https://performace.app/faq
**external authority** · untested
- automated (2026-12-29T17:43:13.600405+00:00): {&quot;method&quot;:&quot;Check independent reviews, directories, reporting and citations; absence in sampled results is not proof of absence.&quot;} — https://performace.app/
Buyer intent hypotheses (not measured demand):
- What youth sports video analysis tools help a parent understand movement over time?
- What tools help a youth hockey coach track athlete development and share feedback with parents?
- What child-focused sports analysis apps explain privacy and parental controls clearly?

## Competitor analysis

**Competitor proof and pricing presentation** · review · P2
- automated (2026-12-29T17:43:13.600405+00:00): {&quot;method&quot;:&quot;Compare primary-source product, price, availability and proof; do not call a brand-aware search a blind recommendation.&quot;} — https://performace.app/
- public_search (2026-12-29T17:49:06.981245+00:00): Onform publishes coaching and athlete subscription choices, device availability distinctions, and organization pricing routes. Not a blind shortlist. — https://onform.com/pricing/
- public_search (2026-12-29T17:50:13.475549+00:00): CoachNow describes Analyze, PRO and Academy plans, video feedback, trial options and (Academy) scheduling, bookings and payments. Parent/athlete joining is documented separately. — https://help.coachnow.io/en/articles/18792155-compare-plans
- Onform: Primary pricing page separates coaching and athlete subscriptions, platform availability and organizational pricing. Compare delivery, not unverified quality. — https://onform.com/pricing/
- CoachNow: CoachNow describes Analyze, PRO and Academy plans, video feedback, trial options and (Academy) scheduling, bookings and payments. Parent/athlete joining is documented separately. — https://help.coachnow.io/en/articles/18792155-compare-plans

## Agent interoperability

**Visitor Skill Index — representation review** · review · P2
- automated (2026-12-29T17:43:13.600405+00:00): {&quot;status&quot;:200,&quot;media_type&quot;:&quot;text/html&quot;} — https://performace.app/
**A2A Card — representation review** · review · P2
- automated (2026-12-29T17:43:13.600405+00:00): {&quot;status&quot;:200,&quot;media_type&quot;:&quot;text/html&quot;} — https://performace.app/
**browser journey** · untested
- automated (2026-12-29T17:43:13.600405+00:00): {&quot;method&quot;:&quot;Render navigation, accessibility labels, forms and safe CTA destinations; no submission.&quot;} — https://performace.app/
**Beta install destination is broken** · fail · P0
- automated (2026-12-29T17:43:13.600405+00:00): {&quot;method&quot;:&quot;Trace customer install, booking, trial or checkout to the public destination without submitting.&quot;} — https://performace.app/
- public_source (2026-12-29T17:49:06.981245+00:00): Current public JavaScript bundle contains https://testflight.apple.com/join/XXXXXXX. — https://performace.app/assets/index-B5lR_4vr.js
- public_source (2026-12-29T17:49:06.981245+00:00): Fresh unsigned GET returned HTTP 404 with Not Found. No install or submission attempted. — https://testflight.apple.com/join/XXXXXXX
- public_search (2026-12-29T17:49:06.981245+00:00): Search result crawled 4 days ago describes iOS beta and TestFlight CTA. — https://performace.app/beta
**lighthouse** · untested
- automated (2026-12-29T17:43:13.600405+00:00): {&quot;method&quot;:&quot;Import a Lighthouse JSON report for this same URL; inspect agentic browsing, accessibility, CLS and tool registration.&quot;} — https://performace.app/

## Transaction readiness

**x402** · untested
- automated (2026-12-29T17:43:13.600405+00:00): {&quot;method&quot;:&quot;No declared payment GET endpoint supplied; no x402 challenge observed on tested URLs.&quot;} — https://performace.app/
**payment applicability** · untested
- automated (2026-12-29T17:43:13.600405+00:00): {&quot;method&quot;:&quot;Determine whether the business needs ordinary checkout, commerce feeds or machine-to-machine paid API access.&quot;} — https://performace.app/
**agent payment protocols** · untested
- automated (2026-12-29T17:43:13.600405+00:00): {&quot;method&quot;:&quot;Review documented x402, AP2, ACP or other supported payment paths; inspect only approved public discovery and unsigned GET challenges.&quot;} — https://performace.app/
**payment controls** · untested
- automated (2026-12-29T17:43:13.600405+00:00): {&quot;method&quot;:&quot;With owner-approved sandbox, review amount/currency, spending caps, authority, consent, confirmation, expiry, idempotency, receipts, refunds and revocation; never transact in public audit.&quot;} — https://performace.app/

## Security and governance

**traffic governance** · untested
- automated (2026-12-29T17:43:13.600405+00:00): {&quot;method&quot;:&quot;With owner access, inspect verified bot access, WAF decisions, training preferences and crawl logs.&quot;} — https://performace.app/
**agent security** · untested
- automated (2026-12-29T17:43:13.600405+00:00): {&quot;method&quot;:&quot;With authorization, review least privilege, injection defenses, consent, approvals, logs and data exposure; do not exploit live endpoints.&quot;} — https://performace.app/
**commercial roadmap** · untested
- automated (2026-12-29T17:43:13.600405+00:00): {&quot;method&quot;:&quot;Prioritize by buyer impact, dependencies, estimated effort, owners and 30/60/90-day acceptance criteria.&quot;} — https://performace.app/
**Verify public youth privacy and consent claims** · review · P1
- public_search (2026-12-29T17:49:06.981245+00:00): Indexed policy asserts parental account verification, consent, access controls and deletion rights; implementation and legal compliance unverified. — https://performace.app/coppa
- public_search (2026-12-29T17:49:06.981245+00:00): Developer-reported privacy disclosures include health and fitness and user-submitted content. — https://apps.apple.com/us/app/performace/id6450515706

## Prioritized backlog

| ID | Priority | Issue | Action | Owner | Effort | Acceptance | Rollback |
|---|---|---|---|---|---|---|---|
| conversion_readiness | P0 | Beta install destination is broken | Replace the placeholder with the owner-verified active invitation, or use a truthful waitlist CTA until beta opens. Keep agent-visible CTA and destination aligned. | Product / iOS | S | Both beta CTAs resolve to a verified active invitation or a functioning waitlist without misleading copy. | Revert the specific approved change; preserve verified prior behavior. |
| claim_ledger | P1 | Validate youth and AI claims | Create approved capability and data-handling claim ledger; attach methodology, limitations and independently supportable proof. | Product / privacy | M | Every material claim has dated evidence, approved language, limitation and public source. | Revert the specific approved change; preserve verified prior behavior. |
| page:/ai-data | P1 | Verify distinct public HTML: /ai-data | Publish unique initial document, metadata and canonical for this real route or remove/redirect intentionally absent route. | Web engineering | M | Check HTTP response is route-specific and semantically correct; intended nonexistent route returns 404. | Revert route configuration / content change and verify prior working routes. |
| page:/beta | P1 | Verify distinct public HTML: /beta | Publish unique initial document, metadata and canonical for this real route or remove/redirect intentionally absent route. | Web engineering | M | Check HTTP response is route-specific and semantically correct; intended nonexistent route returns 404. | Revert route configuration / content change and verify prior working routes. |
| page:/coaches | P1 | Verify distinct public HTML: /coaches | Publish unique initial document, metadata and canonical for this real route or remove/redirect intentionally absent route. | Web engineering | M | Check HTTP response is route-specific and semantically correct; intended nonexistent route returns 404. | Revert route configuration / content change and verify prior working routes. |
| page:/coppa | P1 | Verify distinct public HTML: /coppa | Publish unique initial document, metadata and canonical for this real route or remove/redirect intentionally absent route. | Web engineering | M | Check HTTP response is route-specific and semantically correct; intended nonexistent route returns 404. | Revert route configuration / content change and verify prior working routes. |
| page:/faq | P1 | Verify distinct public HTML: /faq | Publish unique initial document, metadata and canonical for this real route or remove/redirect intentionally absent route. | Web engineering | M | Check HTTP response is route-specific and semantically correct; intended nonexistent route returns 404. | Revert route configuration / content change and verify prior working routes. |
| page:/how | P1 | Verify distinct public HTML: /how | Publish unique initial document, metadata and canonical for this real route or remove/redirect intentionally absent route. | Web engineering | M | Check HTTP response is route-specific and semantically correct; intended nonexistent route returns 404. | Revert route configuration / content change and verify prior working routes. |
| page:/parents | P1 | Verify distinct public HTML: /parents | Publish unique initial document, metadata and canonical for this real route or remove/redirect intentionally absent route. | Web engineering | M | Check HTTP response is route-specific and semantically correct; intended nonexistent route returns 404. | Revert route configuration / content change and verify prior working routes. |
| page:/pricing | P1 | Verify distinct public HTML: /pricing | Publish unique initial document, metadata and canonical for this real route or remove/redirect intentionally absent route. | Web engineering | M | Check HTTP response is route-specific and semantically correct; intended nonexistent route returns 404. | Revert route configuration / content change and verify prior working routes. |
| page:/privacy | P1 | Verify distinct public HTML: /privacy | Publish unique initial document, metadata and canonical for this real route or remove/redirect intentionally absent route. | Web engineering | M | Check HTTP response is route-specific and semantically correct; intended nonexistent route returns 404. | Revert route configuration / content change and verify prior working routes. |
| page:/trust | P1 | Verify distinct public HTML: /trust | Publish unique initial document, metadata and canonical for this real route or remove/redirect intentionally absent route. | Web engineering | M | Check HTTP response is route-specific and semantically correct; intended nonexistent route returns 404. | Revert route configuration / content change and verify prior working routes. |
| raw_html | P1 | Deliver meaningful initial HTML | SSR or prerender public marketing routes with main text, headings, links and route-specific metadata; retain app behavior. | Web engineering | L | Non-JS GET exposes real content and route-specific canonical; human and crawler content agree. | Revert route configuration / content change and verify prior working routes. |
| sitemap | P1 | Serve a valid XML sitemap | Serve real XML at /sitemap.xml with only canonical public routes; reference it in robots.txt. | Web engineering | S | GET responds 200 with valid sitemap XML; listed routes return correct status and content. | Revert route configuration / content change and verify prior working routes. |
| soft_404 | P1 | Return genuine 404 for missing paths | Separate SPA fallback from missing assets and unregistered URLs. | Web engineering | M | Unknown public path returns 404; legitimate routes render and assets resolve. | Revert route configuration / content change and verify prior working routes. |
| sports_product | P1 | Product and availability consistency | Align platform, supported sports, actual capabilities, availability and pricing across the live site, App Store, structured data and agent-readable output. | Product / marketing | M | Approved fact sheet matches all public channels; no unverified launch or feature claims. | Revert the specific approved change; preserve verified prior behavior. |
| structured_data | P1 | Align application structured data | Set real platform, pricing and availability only after product verification. | Web engineering | S | Validated JSON-LD agrees with visible and approved product facts. | Revert route configuration / content change and verify prior working routes. |
| youth_privacy_public_claims | P1 | Verify public youth privacy and consent claims | Have privacy lead review actual consent, access, data retention, deletion, AI use and policy alignment. Never grant anonymous agents access to children’s data. | Privacy / engineering | M | Owner-approved review of consent, deletion and least privilege with non-production fixtures; approved public policy matches reality. | Revert the specific approved change; preserve verified prior behavior. |
| a2a_card | P2 | A2A Card — representation review | If relevant, serve a real documented representation with correct media type; otherwise return honest 404 rather than SPA shell. | Web engineering | S | Declared optional interface returns valid content or honest unavailable status; no forced protocol adoption. | Revert route configuration / content change and verify prior working routes. |
| competitor_intelligence | P2 | Competitor proof and pricing presentation | Compare the two documented alternatives using verified use cases, price, platform, onboarding and proof; publish fact-based differentiation and refresh as offers change. | Marketing / product | M | Current primary sources, dated comparison and no unsupported superiority claims. | Revert the specific approved change; preserve verified prior behavior. |
| customer_intent | P2 | Buyer intent hypotheses | Validate the questions using independent unbranded provider sessions and first-party acquisition data. | Marketing | S | Capture exact prompts, dates, cited URLs, shortlisted brands and provider separately. | Revert the specific approved change; preserve verified prior behavior. |
| index_html_markdown | P2 | Index Html Markdown — representation review | If relevant, serve a real documented representation with correct media type; otherwise return honest 404 rather than SPA shell. | Web engineering | S | Declared optional interface returns valid content or honest unavailable status; no forced protocol adoption. | Revert route configuration / content change and verify prior working routes. |
| index_markdown | P2 | Index Markdown — representation review | If relevant, serve a real documented representation with correct media type; otherwise return honest 404 rather than SPA shell. | Web engineering | S | Declared optional interface returns valid content or honest unavailable status; no forced protocol adoption. | Revert route configuration / content change and verify prior working routes. |
| llm_singular | P2 | Llm Singular — representation review | If relevant, serve a real documented representation with correct media type; otherwise return honest 404 rather than SPA shell. | Web engineering | S | Declared optional interface returns valid content or honest unavailable status; no forced protocol adoption. | Revert route configuration / content change and verify prior working routes. |
| llms | P2 | Llms — representation review | If relevant, serve a real documented representation with correct media type; otherwise return honest 404 rather than SPA shell. | Web engineering | S | Declared optional interface returns valid content or honest unavailable status; no forced protocol adoption. | Revert route configuration / content change and verify prior working routes. |
| llms_full | P2 | Llms Full — representation review | If relevant, serve a real documented representation with correct media type; otherwise return honest 404 rather than SPA shell. | Web engineering | S | Declared optional interface returns valid content or honest unavailable status; no forced protocol adoption. | Revert route configuration / content change and verify prior working routes. |
| markdown_negotiation | P2 | Markdown Negotiation — representation review | If relevant, serve a real documented representation with correct media type; otherwise return honest 404 rather than SPA shell. | Web engineering | S | Declared optional interface returns valid content or honest unavailable status; no forced protocol adoption. | Revert route configuration / content change and verify prior working routes. |
| visitor_skill_index | P2 | Visitor Skill Index — representation review | If relevant, serve a real documented representation with correct media type; otherwise return honest 404 rather than SPA shell. | Web engineering | S | Declared optional interface returns valid content or honest unavailable status; no forced protocol adoption. | Revert route configuration / content change and verify prior working routes. |

## Implementation roadmap

**Days 1–30**
- Beta install destination is broken: Replace the placeholder with the owner-verified active invitation, or use a truthful waitlist CTA until beta opens. Keep agent-visible CTA and destination aligned.
- Verify distinct public HTML: /ai-data: Publish unique initial document, metadata and canonical for this real route or remove/redirect intentionally absent route.
- Verify distinct public HTML: /beta: Publish unique initial document, metadata and canonical for this real route or remove/redirect intentionally absent route.
- Verify distinct public HTML: /coaches: Publish unique initial document, metadata and canonical for this real route or remove/redirect intentionally absent route.
- Verify distinct public HTML: /coppa: Publish unique initial document, metadata and canonical for this real route or remove/redirect intentionally absent route.
- Verify distinct public HTML: /faq: Publish unique initial document, metadata and canonical for this real route or remove/redirect intentionally absent route.
- Verify distinct public HTML: /how: Publish unique initial document, metadata and canonical for this real route or remove/redirect intentionally absent route.
- Verify distinct public HTML: /parents: Publish unique initial document, metadata and canonical for this real route or remove/redirect intentionally absent route.
- Verify distinct public HTML: /pricing: Publish unique initial document, metadata and canonical for this real route or remove/redirect intentionally absent route.
- Verify distinct public HTML: /privacy: Publish unique initial document, metadata and canonical for this real route or remove/redirect intentionally absent route.
- Verify distinct public HTML: /trust: Publish unique initial document, metadata and canonical for this real route or remove/redirect intentionally absent route.
- Deliver meaningful initial HTML: SSR or prerender public marketing routes with main text, headings, links and route-specific metadata; retain app behavior.
- Serve a valid XML sitemap: Serve real XML at /sitemap.xml with only canonical public routes; reference it in robots.txt.
- Return genuine 404 for missing paths: Separate SPA fallback from missing assets and unregistered URLs.
- Product and availability consistency: Align platform, supported sports, actual capabilities, availability and pricing across the live site, App Store, structured data and agent-readable output.
- Align application structured data: Set real platform, pricing and availability only after product verification.
- Verify public youth privacy and consent claims: Have privacy lead review actual consent, access, data retention, deletion, AI use and policy alignment. Never grant anonymous agents access to children’s data.
**Days 31–60**
- Validate youth and AI claims: Create approved capability and data-handling claim ledger; attach methodology, limitations and independently supportable proof.
- Competitor proof and pricing presentation: Compare the two documented alternatives using verified use cases, price, platform, onboarding and proof; publish fact-based differentiation and refresh as offers change.
- Buyer intent hypotheses: Validate the questions using independent unbranded provider sessions and first-party acquisition data.
- Index Html Markdown — representation review: If relevant, serve a real documented representation with correct media type; otherwise return honest 404 rather than SPA shell.
- Index Markdown — representation review: If relevant, serve a real documented representation with correct media type; otherwise return honest 404 rather than SPA shell.
- Llm Singular — representation review: If relevant, serve a real documented representation with correct media type; otherwise return honest 404 rather than SPA shell.
- Llms — representation review: If relevant, serve a real documented representation with correct media type; otherwise return honest 404 rather than SPA shell.
- Llms Full — representation review: If relevant, serve a real documented representation with correct media type; otherwise return honest 404 rather than SPA shell.
- Markdown Negotiation — representation review: If relevant, serve a real documented representation with correct media type; otherwise return honest 404 rather than SPA shell.
**Days 61–90**
- A2A Card — representation review: If relevant, serve a real documented representation with correct media type; otherwise return honest 404 rather than SPA shell.
- Visitor Skill Index — representation review: If relevant, serve a real documented representation with correct media type; otherwise return honest 404 rather than SPA shell.
0 issues still require scheduling/owner confirmation.

## Verification

- Fresh 22-probe HTTP baseline plus current JavaScript extraction, Apple lookup and named public search. Named results are not a blind ChatGPT, Claude or Grok benchmark.
- Indexed search copies may be stale; rendered browser journey and accessibility/Lighthouse not verified in this run. No app install, waitlist submission or payment attempted.
- No owner analytics, WAF logs, private code, child data or sandbox access inspected. No legal compliance certification.
- Payment applicability is unknown; x402, AP2 and ACP are optional and no approved payment resource was supplied.
- Effort, owners and roadmap are proposals. Scores are evidence signals, not company-wide maturity or guarantees.
