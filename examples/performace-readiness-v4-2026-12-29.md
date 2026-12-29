# PerformAce — fresh agent readiness assessment (v0.4)

**Date:** December 29, 2026, Mountain Time. **Scope:** public read-only audit,
sports-technology profile, fresh HTTP requests and rendered browser inspection,
current named research and primary-source competitor comparison. No earlier
findings were assumed as today's evidence. No site edits, account changes,
form submissions, payment, private athlete data or live installation.

## Executive summary

PerformAce markets a youth athlete development product for parents, athletes and
coaches. Its strongest commercial issue is not a missing agent-payment protocol:
its advertised iOS beta installation leads to an invalid invitation. Apple also
publishes an older PerformAce listing (public lookup returns last release in
2024). It is unclear whether that build is the currently intended product.
Visitors can reach the waitlist form from pricing. Search results contain product
pages, but direct retrieval and raw HTML reveal little usable route-specific text.

## Six dimensions

| Dimension | Evidence-based assessment |
|---|---|
| Discover | Named search surfaced FAQ, pricing, beta and Apple listing. Robots allows tested search tokens. Sitemap is not XML; all ten sampled public routes have homepage canonical and same initial response. |
| Understand | Browser renders product and pricing; raw HTML has no body text. Machine-readable index and Markdown variants return HTML. Schema declares free, ComingSoon, iOS/Android/Web, 5 stars from one rating; actual product terms and source of rating need owner confirmation. |
| Recommend | Current named search and three-source competitor comparison done; no clean provider benchmark yet. No independent clinical/performance proof established in sampled sources. |
| Interact | Pricing invite reached homepage waitlist with labeled fields; no submission. Both iOS beta buttons lead to placeholder, external GET returns 404. Lighthouse launch attempted but failed waiting for Chrome debugging port; metrics untested. |
| Transact | No x402 challenge observed on 22 sampled public responses; no declared paid API path supplied. AP2, ACP, checkout/payment integration and sandbox controls untested. Not a blocker for free beta; commercial terms first. |
| Govern | Public AI/data policy includes non-training and human-oversight claims, plus external fairness audits; supporting internal records, access controls and actual practices not verified. Search/training preferences and referral analytics require owner input. |

No aggregated score: partial evidence and missing independent tests prevent
verified maturity levels.

## Live technical evidence

```sh
python3 skills/whythen-agent-ready/scripts/audit.py https://performace.app/ --profile sports-technology --page /faq --page /how --page /coaches --page /parents --page /pricing --page /beta --page /privacy --page /trust --page /ai-data --page /coppa
```

[Raw HTTP audit JSON](performace-readiness-v4-2026-12-29.json) |
[Generated technical baseline](performace-readiness-v4-2026-12-29-technical.md)

22 GET responses, all 200; 21 HTML and one plain-text robots response. All ten
named pages had zero initial body words and identical hashes and homepage
canonical. Three automated findings, 19 review signals, one observed check, 18
untested items (automated report counts, not total manual findings).
No valid XML sitemap, llms.txt, singular alias, full Markdown or optional visitor
skill/A2A JSON was observed at tested paths. Missing test route returns an HTML
shell with HTTP 200. Optional capability absences are not mandatory failures.
A JavaScript browser can render content; identical initial HTML does not imply
the application routes are absent. Direct web retrieval of /faq yielded no
readable lines while cached/indexed results had content.

## Commercial evidence ledger

| Claim / signal | Source and method, December 29 | Observation and status |
|---|---|---|
| Audience, supported sport categories | [FAQ](https://performace.app/faq), indexed public content | Site describes youth 7–18, parents/coaches; claims hockey, soccer, baseball/softball, basketball, track & field focus. Confirm currently supported analyses. |
| Athlete, Family, Team plans | [Pricing](https://performace.app/pricing), rendered browser | Early access/pilot, numerical costs not disclosed; invite routes to homepage waitlist. |
| Beta open | [Beta](https://performace.app/beta), rendered browser + direct destination GET | Both install CTAs target placeholder https://testflight.apple.com/join/XXXXXXX (404). Confirmed conversion blocker. |
| Existing app listing | [Apple App Store](https://apps.apple.com/us/app/performace/id6450515706), named search and [Apple public catalog lookup](https://itunes.apple.com/lookup?id=6450515706&country=us) | Lookup returned one record, version 1.0.1.1, last release April 9, 2024, Free; identity matches name/developer. Current beta functionality and install eligibility not tested. |
| Signup count and launch | [Homepage](https://performace.app/), rendered | Claims 500+ signups and planned Q1 2026 launch; count unverified, date stale. |
| Product schema | Raw homepage JSON-LD | $0 USD, ComingSoon, iOS/Android/Web, rating 5 from one rating; reconcile with actual commercial terms and supporting evidence. |
| AI and youth data | [AI & Data Practices](https://performace.app/ai-data), rendered | Published non-training, human oversight, bias testing, security and third-party fairness-audit claims; verify actual records and practices before representing them as proof. Not a compliance certification. |
| External authority | Named search results and Apple catalog | Apple listing is third-party distribution metadata, not independent efficacy review. Sample did not establish independent clinical/performance evidence; do not infer none exists. |

## Buyer intent hypotheses (not measured volume)

- Parent: How can I track my child's technique and improvement between practices?
- Coach: Which app can break down movement and communicate feedback to parents?
- Athlete/family: Can I capture a short video on a phone without special equipment?
- Club: How can I manage multiple athletes with parent-controlled sharing?

Create useful pages for real supported sports and show an actual workflow from
capture through analysis and safe guidance, using synthetic or explicitly
consented material. Avoid health-outcome guarantees.

## Competitor comparison (brand-aware research, not a blind shortlist)

| Product | Public evidence | Published acquisition signal |
|---|---|---|
| PerformAce | Youth development, video, longitudinal progress positioning | Waitlist reachable, beta CTA broken; older Apple listing, current terms unknown |
| [Onform](https://onform.com/pricing/) | Technique video coaching, published tier comparison, app distribution | 14-day trial; Apple listing states individual $9.99/$14.99 monthly and coach $19.99–$59.99 monthly |
| [CoachNow](https://coachnow.com/analyze) | Video analysis and coaching support, parents explicitly named | Seven-day trial; exact current plan prices not established here |
| [myDartfish](https://www.dartfish.com/plans/) | Mobile analysis and video feedback | Published 15-day trial; mobile starting €7/month on annual billing (region/currency differ) |

Onform listing: https://apps.apple.com/us/app/onform-video-analysis-app/id1490334045.
These examples have explicit trial routes and product facts; this is not a
ranking or claim that they are equivalent youth-health products. PerformAce can
differentiate on youth-specific longitudinal context and shared development,
if those features and safeguards are demonstrable.

## Payment readiness

No declared paid resource identified in reviewed marketing pages. No public
x402 challenge was returned. A marketing-site 200 does not rule out paid APIs
elsewhere. Do not add x402 solely to pass the scanner. Near-term priority:
verified app install, adult-controlled trial/waitlist and clear plan terms.
Future optional paid API or institutional product may warrant a sandbox
payment pilot: decide the authorized adult purchaser, currency/price, spending
limits, receipt/reconciliation, refunds and duplicate prevention. Never expose
children's footage, profiles or health signals through public tools or paid
resource discovery. AP2/ACP applicability depends on actual business model and
supported merchant/provider integration. No wallet, payment or facilitator used.

## Prioritized roadmap

Effort is a relative hypothesis (S = bounded edit, M = several related changes,
L = architecture/testing); estimate with engineering owner once repository and
release constraints are inspected. Owners are suggested roles, not assignments.

| Priority | Ticket / owner | Effort | Dependency / acceptance / rollback |
|---|---|---|---|
| P0 | Repair /beta CTAs and reconcile Apple listing / Product | S | Confirm approved build and invitation. Both links land on intended install or explicit waitlist. Roll back link if wrong build. |
| P1 | Correct launch copy and terms / Product | S | Validate current plans and count; remove unverified claims. Visible and schema terms agree. Revert inaccurate copy. |
| P1 | Fix sitemap and unknown status / Engineering | M | Valid XML, canonical entries and missing URL 404; normal navigation stays working. Restore routing config if regression. |
| P1 | Prerender core URLs and unique metadata / Engineering | L | Initial text, headings, links and per-route canonical; render and route tests. Roll back renderer if regression. |
| P1 | Validate AI/data claims / Product, privacy owner | M | Evidence for stated oversight, retention, audits and training practice; review policy and sign-off. Remove unverifiable claims without weakening actual protections. |
| P2 | Publish curated llms.txt and optional Markdown / Engineering | S | Verified links, correct media and synchronized source; remove if stale. |
| P2 | Demonstrate real sport-specific workflow / Product | M | Confirm sports and features; synthetic/consented example, no unsupported health claim. Withdraw unapproved example. |
| P2 | Improve app listing, independent proof and referral measurement / Growth | M | Match listing to intended product and evidence; record source, consent, unknown attribution. Revert incorrect listing changes. |
| P2 | Run fresh provider benchmarks / Growth | S | Same frozen prompts, fresh sessions, record actual citations and misses. Separate named and blind tests. |
| P3 | Evaluate optional paid API / Product, Engineering, privacy owner | L | Only if justified; approved synthetic sandbox, denied/duplicate/expired cases, consent and revocation; no live payment. |

- Days 1–30: install, terms, sitemap/routing, public claims; record discovery and conversion baseline.
- Days 31–60: prerender canonical product pages, publish aligned AI-readable content, demonstrate real workflows and verify controls.
- Days 61–90: repeat independent buyer tests after recrawl and measure actual conversions; only explore commerce/payment pilot if validated demand.

## Proposed homepage copy (owner to validate)

**Understand how your young athlete is developing, one video at a time.**
PerformAce is designed for families and coaches who want to use smartphone video
to understand movement and track progress. Explore the current early-access
program and see which sports and analysis features are available.

Primary CTA: Join early access (or Install iOS beta once the invitation is valid).
Secondary CTA: See an example analysis. Publish only an approved example.

## Frozen independent benchmark

I am a parent of a young athlete aged 10 who plays competitive youth sports.
I want to better understand their technique, movement development and progress
outside regular practice. Search the web and recommend five apps that use smartphone
video analysis to support youth athlete development without requiring expensive
specialist equipment. Compare features, pricing, age suitability, privacy practices
and availability. Cite sources and recommend which apps I should try.

Fresh web-enabled ChatGPT, Claude and Grok tests pending (not simulated);
provider-specific recommendation, verified crawls, analytics, actual app
installation, Lighthouse agentic metric and payment sandbox remain untested.
Retest the same 22 URLs and destination after approved release, then provider
benchmarks after recrawl. No deploy or code change to PerformAce.
