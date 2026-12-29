# PerformAce — v0.3 expanded live baseline

2026-12-29 06:43 UTC (December 28 Mountain Time). Read-only audit; no PerformAce
website changes. The toolkit changed, not the site. Public GETs only.

```sh
python3 skills/whythen-agent-ready/scripts/audit.py https://performace.app/ --profile sports-technology --page /faq --page /how --page /coaches --page /parents --page /pricing --page /beta --page /privacy --page /trust
```

[Raw JSON](performace-readiness-v3-2026-12-29.json). 20 probes, all HTTP 200;
19 returned HTML, only robots.txt returned text. Three automated findings
(sitemap, raw HTML, soft 404), 17 review signals, eight untested items, one
observed robots response. These are counts of findings and follow-ups, not a score.

- All eight explicitly requested routes returned identical 6,558-byte HTML,
  SHA-256 matching homepage, no initial body words/headings/links, and canonical
  https://performace.app/. This is new multi-route evidence; JavaScript-rendered
  routes may work normally. Verify route-specific canonical and metadata after render.
- The sitemap is HTML, not XML; the tested unknown path returns homepage HTML.
- llms.txt, optional alias/full Markdown and optional agent manifests all return HTML.
  These should return intended resources or truthful absent statuses, not invented
  integrations.
- Raw JSON-LD declares iOS, Android and Web, $0 USD, ComingSoon, and a 5-star rating
  from one rating. Confirm against actual launch terms and evidence before changing.
- Robots wildcard policy allows the checked search and training tokens on fixed
  public paths; verified provider access and owner preferences remain unknown.
- Earlier rendered inspection (same audit session, before toolkit update) exposed
  a TestFlight placeholder link returning 404. Recheck before release; do not infer
  installation availability from a beta page's HTTP 200.

## Priority tickets

| Priority | URL/area | Action | Acceptance / rollback |
|---|---|---|---|
| P0 | /beta | Replace placeholder with owner-verified invitation, or clear waitlist | Intended destination works without creating account; restore prior CTA if needed |
| P1 | /sitemap.xml, missing paths | Serve valid XML and truthful missing status | GET media/body/status validate; rollback routing changes if valid routes break |
| P1 | / and eight routes | Prerender route-specific content and canonical metadata | Initial text and canonical differ appropriately; verify normal client navigation; revert render changes if regression |
| P1 | JSON-LD and /pricing | Reconcile platform, availability, price, rating and actual terms | Owner-reviewed facts match visible content; revert inaccurate markup |
| P2 | /llms.txt | Publish curated public resource links only after claims validated | Text media, H1 and real destinations; remove optional file if stale |
| P2 | Browser, analytics and security | Lighthouse agentic browsing, independent benchmark, owner-controlled traffic and privacy reviews | Capture evidence with consent, no youth records; keep untested pending |

## Frozen blind prompt

I am a parent of a young athlete aged 10 who plays competitive youth sports.
I want to better understand their technique, movement development and progress
outside regular practice. Search the web and recommend five apps that use smartphone
video analysis to support youth athlete development without requiring expensive
specialist equipment. Compare features, pricing, age suitability, privacy practices
and availability. Cite sources and recommend which apps I should try.

Independent ChatGPT, Claude and Grok runs remain untested, as do Lighthouse,
authenticated analytics, real provider traffic and security/agent tool verification.
The sports technology profile requires youth privacy, current supported sports,
methodology and install journey review; it does not imply compliance or health outcomes.
No ranking claims, no maturity score, no customer data.
