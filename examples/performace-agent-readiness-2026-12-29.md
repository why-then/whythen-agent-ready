# PerformAce agent-readiness extension

Observed 2026-12-29 06:28 UTC with Agent Ready's expanded HTTP baseline. Same unchanged public origin as the [original baseline](performace-baseline-2026-12-29.md). This is an extension of the baseline, **not** a post-fix recheck or an independent ChatGPT/Claude/Grok buyer test.

Reproduce from the repository root:

```sh
python3 skills/whythen-agent-ready/scripts/audit.py https://performace.app/
```

[Raw version 2 report](performace-agent-readiness-2026-12-29.json) · [What is and is not tested](../skills/whythen-agent-ready/references/readiness.md)

| Group | Direct result | Interpretation |
| --- | --- | --- |
| Initial homepage HTML | 0 body words, 0 body headings, 0 body links; 4 parseable JSON-LD blocks | Client-side rendering likely supplies content; metadata alone is limited. |
| /llms.txt | 200 text/html, 6558 bytes; no Markdown H1 or link candidate | No valid proposed llms.txt detected. |
| /llm.txt and /llms-full.txt | 200 text/html, 6558 bytes each | No valid optional alias or full-text resource detected; not universal requirements. |
| Markdown variants | Accept negotiation, /index.md and /index.html.md returned HTML; no alternate/describedby links in HTML | No tested equivalent Markdown representation. |
| Provider policies | Wildcard rules indicate public root and /llms.txt allowed for documented named tokens | Policy only; does not prove genuine provider retrieval or indexability. Grok's crawler token and all actual independent provider results untested. |
| /.well-known/agent-skills/index.json and /.well-known/agent-card.json | 200 text/html, not JSON candidates | No detected optional discovery documents at these paths. Do not add A2A/MCP solely for a marketing site. |
| Likely-absent path | 200 text/html, 6558 bytes | Likely SPA catch-all; confirm route is absent and return correct 404. |
| Sitemap | 200 text/html, no sitemap root | Real sitemap still required for intended crawl discovery. |

## Prioritised next steps

1. Fix routing and return correct media types, including the real sitemap and a genuine 404 for absent paths. Pre-render truthful buyer-facing HTML, verify the actual installation destination and reconcile offer/release status.
2. If the owner wants an AI-readable overview, create /llms.txt from verified public facts and link only to real public product, support, pricing and privacy resources; provide Markdown equivalents where sustainable. Keep ordinary site content consistent with those resources.
3. Keep search and training crawler preferences distinct. Inspect genuine verified logs if available; run separate web-enabled ChatGPT, Claude and Grok buyer tests with the same frozen, unbranded prompt before making recommendation claims.
4. Verify an ordinary browser can complete the intended install/contact handoff. Only add visitor skills, MCP, WebMCP or A2A when they serve an actual user workflow and owners approve the specific capabilities.

No site changes, deployment, account access, simulated provider traffic, or recommendations performed.
