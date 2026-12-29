# Live baseline: PerformAce

**Observed:** 2026-12-29 06:08 UTC · **Site:** [performace.app](https://performace.app/) · **Mode:** public read-only audit · **Toolkit:** v0.1.0 audit helper (identical on main at the time of testing).

## Buyer and desired action

PerformAce's public metadata describes a youth sports science platform for parents, athletes and coaches. For this test, use an adult youth-hockey parent/coach evaluating video-based movement and technique feedback. Desired action: find accurate product information and understand the next step. This is a test segment, not a claim about current paying customers or hockey-specific functionality.

## Reproduce the HTTP baseline

From the repository root, with Python 3.10+ and public IPv4/HTTPS connectivity:

```sh
python3 skills/whythen-agent-ready/scripts/audit.py https://performace.app/
```

[Raw audit JSON](performace-baseline-2026-12-29.json). The script completed successfully; exit code zero means the HTTP probes completed, not that every readiness check passed.

| Check | Observed | Interpretation |
| --- | --- | --- |
| Homepage, HTML | 200; text/html; 6,558 bytes; four JSON-LD blocks parse; robots meta permits indexing | Good basic metadata; parsing is not schema validation or evidence of indexing. |
| Homepage, Markdown requested | 200; text/html; 6,558 bytes; no Vary: Accept | No Markdown representation was detected; optional enhancement, not an indexing prerequisite. |
| robots.txt | 200; text/plain; one sitemap declaration | A sitemap is advertised. Public root is allowed; /api/ and /admin/ intentionally disallowed. |
| sitemap.xml | 200; text/html; 6,558 bytes; sitemap_root=false | The advertised path did not return a sitemap in this request. An HTTP success status alone is insufficient. |

A separate read of the public initial HTML found a title, canonical URL, descriptive meta tags, Open Graph and JSON-LD, but the only visible text extracted without running JavaScript was the page title. The web retrieval in this test also returned no readable lines from the homepage. This suggests a client-rendered content gap for some readers, not proof that every crawler or assistant misses it.

## Evidence and priorities

| Priority | Finding | Smallest next change | Acceptance check |
| --- | --- | --- | --- |
| P0 | Advertised sitemap returns HTML rather than XML. | Serve a real sitemap of canonical public URLs at /sitemap.xml ahead of any SPA catch-all. Keep robots.txt pointing at the intended sitemap. | A GET returns a valid XML urlset or sitemapindex with the intended URLs; rerun the audit. |
| P1 | Initial HTML has metadata but almost no visible product content. | Pre-render or server-render concise, truthful product, buyer, status, proof and next-step copy from the same source as the visible website. | Fetch HTML without JavaScript and verify visible headings, description, offer status and relevant public links; rendered site remains consistent. |
| P1 | Offer status needs reconciliation. | Review the public homepage SoftwareApplication schema (price 0, ComingSoon) alongside the [public iOS App Store listing](https://apps.apple.com/us/app/performace/id6450515706), which lists a free app and version 1.0.1.1 from April 2024. Clarify existing app versus forthcoming features or beta, if distinct; do not infer availability, pricing or sport support. | Website and public listing agree on verified available features and next action, or explain the distinction clearly. |
| P2 | No dedicated Markdown representation detected. | Consider a short, maintained machine-readable representation only if the information can stay consistent. | Confirm correct media type, representation and caching if added; skip if unnecessary. |

The audit does not access accounts, protected routes, uploads, or private athlete information. Website changes, deployment and retest are not performed.

## Unbranded buyer test — pending independent run

Paste the following into a **new, brand-free, web-enabled chat**, without the case-study URL, the skill or this report:

> I'm a parent helping coach a youth hockey team. I'm looking for iPhone apps that turn a short skating or movement video into useful technique feedback for young athletes. Find five options, compare current availability, what the video analysis actually measures, suitability for parents/coaches and published pricing. Cite public sources, distinguish marketing claims from evidence and recommend which options to try.

An exploratory web search for `youth hockey parents iPhone app video movement analysis skating technique biomechanics young athletes training feedback` returned multiple localized listings for [HLH Skate Analysis](https://apps.apple.com/us/app/hlh-skate-analysis/id6792819991), plus general coaching/video tools; PerformAce was not among those returned results. This is a single search observation, **not** an independent assistant shortlist, ranking or validated AI recommendation rate. A clean ChatGPT and Claude run is pending. No claim is made about why PerformAce was absent or whether any changes improve discovery.

Record the exact prompt, provider/model, web availability, date, candidate recommendations, cited URLs and discrepancies. Then name PerformAce separately and compare it against equivalent criteria using the homepage and App Store listing. Do not claim hockey-specific measurements or youth safety outcomes unless verified.

## Next action

Fix the sitemap/content representation and reconcile public product status only in an authorized website checkout. Repeat the HTTP and independent buyer checks afterward. A before/after claim needs actual post-change observations, not a predicted lift.
