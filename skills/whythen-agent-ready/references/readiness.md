# Agent-readiness checklist

Read-only is the default. The objective is to make accurate public information easy to find, understand, recommend and act on, while respecting a site's access policy. Record evidence and scope, not a made-up universal readiness score. Date provider-specific claims; check the current primary docs before changing a crawler policy.

## 1. Retrieval and AI-readable content (automatic baseline + manual verification)

| Signal | Automatic check | Manual acceptance |
| --- | --- | --- |
| HTML and JS | HTTP status, HTML heuristic, initial body word/heading/link counts, canonical and robots metadata | Compare raw HTML with rendered view, real routes, accessible headings/links, browser navigation, conversion destination and valid 404s. No-JS body counts are heuristic, not accessibility scores. |
| Sitemap and robots | Root robots.txt and sitemap.xml type/body, sitemap root, policy indications for fixed paths | Verify canonical URLs, advertised alternate sitemap, page-level noindex/canonical, restrictions, assets, actual logs and independently indexed pages. |
| llms.txt | /llms.txt text media type, Markdown H1 and link candidates | Verify concise accurate overview, meaningful links and optionally Base URL; inspect real linked resources, no stale/hidden/private information. |
| llm.txt | Diagnostic alias only | The proposed convention is plural /llms.txt; do not require or confuse the singular alias. |
| llms-full.txt | Optional text candidate | Some publishers provide a combined file; ensure usefulness, size and consistency. Absence is not an error. |
| Markdown | Accept negotiation, /index.md and /index.html.md, alternate/describedby link indicators | Compare to canonical visible claims; follow approved declared alternate paths and validate type/links. No arbitrary link crawling. |
| Soft 404 | GET one fixed likely-absent path | Confirm the path really is absent and returns a truthful status, not a catch-all HTML response. |
| Structured data | Count parseable JSON-LD blocks | Validate schema types and actual claims, including availability, fees, evidence, dates and privacy. Parsing does not validate Schema.org or establish rankings. |

[llms.txt proposal](https://llmstxt.org/) describes curated Markdown navigation. When requested, draft an index with a site/project H1, a brief factual summary and sections of verified public links; preview changes and keep it synchronized with the canonical pages. Its absence does **not** establish that ChatGPT, Claude, Grok or another assistant cannot find the site. It is not a robots directive or a documented requirement for universal recommendation.

## 2. Provider access and actual retrieval

The audit reports advisory exact/wildcard robots policy indications for the homepage and /llms.txt. It uses a neutral WhyThenAgentReady user agent, never impersonates providers, and does not bypass bot controls. Rules on unknown paths, percentage encoding, provider-specific extensions, access denial and browser execution require manual review. Do not change intentional training opt-outs simply for search visibility.

| Provider | Documented controls | Verify independently |
| --- | --- | --- |
| ChatGPT / OpenAI | OAI-SearchBot (search), GPTBot (training), ChatGPT-User (user-directed visits) | Search access and training preference separately; ChatGPT-User is not the search-indexing crawler. [Official OpenAI crawlers](https://developers.openai.com/api/docs/bots). |
| Claude / Anthropic | Claude-SearchBot (search), ClaudeBot (training), Claude-User (user-directed retrieval); Claude-Agent identifies agentic browser use | Check current [crawler guidance](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) and [hosted browser guidance](https://support.claude.com/en/articles/18234133-how-do-anthropic-hosted-browsers-identify-themselves-when-they-browse-the-web-on-a-user-s-behalf). |
| Grok / xAI | Web-enabled retrieval, provider-specific crawler identity not verified here | Do not invent a GrokBot or assume a robots token. Run a fresh web-enabled Grok session using the same buyer prompt and capture citations. [xAI Responses API](https://docs.x.ai/developers/rest-api-reference/inference/responses). |
| Google / Gemini | Googlebot search; Google-Extended is a content-use product token, not an independent HTTP crawler | [Googlebot](https://developers.google.com/search/docs/crawling-indexing/googlebot) and [Google-Extended](https://developers.google.com/crawling/docs/google-extended). Keep content-use preferences distinct from indexability. |

A robot rule or simulated user-agent response cannot prove a real provider accesses, indexes or recommends a site. If owner-approved logs are available, confirm provider identity via current documented source ranges/verifications without collecting private data. For actual recommendation evidence follow [buyer.md](buyer.md) and run fresh blind, named and directed tests for ChatGPT, Claude and Grok separately (add other providers if useful).

## 3. Agent actionability (optional; not mandatory for every marketing site)

| Capability | Baseline | Verified implementation |
| --- | --- | --- |
| Ordinary browser | Raw links and headings are counted | A human or browser agent can find, navigate and understand the service and use the intended safe CTA. Test contact/download/booking destination; don't submit a real form or disclose private data. |
| Visitor Agent Skill | Optional Why Then generated /.well-known/agent-skills/index.json candidate | Review declared index, fetch the approved SKILL.md, verify hash and links; test in a skills-compatible client. The index path is a toolkit convention, not universally auto-discovered. [Agent Skills](https://agentskills.io/home). |
| Remote MCP | Not guessed or invoked by the GET baseline | Inventory declared server endpoints, protocol version, authentication, read-only tools and integration in the intended client. Use version-appropriate discovery/negotiation and tool listing only with authorization; test approved read-only tools; no client credential or account access by default. [MCP Inspector](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector). |
| WebMCP | Browser runtime not tested by HTTP | Verify client support, declarative/imperative registration, tool description, safe action and accessible non-agent fallback. [Chrome developer guidance](https://developer.chrome.com/docs/modern-web-guidance/guides/webmcp/webmcp). |
| A2A | Optional /.well-known/agent-card.json shape candidate | If the site actually hosts an A2A agent, validate the declared card, supported interfaces, authentication and safe actions against its version. [A2A Agent Card](https://a2a-protocol.org/latest/specification/agent-card/). No card is appropriate if no A2A service exists. |

Use [agents.md](agents.md) for approved implementation. Do not create an MCP, WebMCP or A2A integration merely to improve a score. A trustworthy clear install/contact journey and accurate public information take precedence.

## 4. Report and retest

Separate automated observations, direct manual checks, independent provider outputs, optional or intentional omissions, and untested capabilities. Prioritise product truth and buyer outcomes, label unknowns, propose minimal changes plus acceptance tests and rollback. If deploying is separately approved, repeat the same public probes and frozen buyer prompts after deploy and recrawl. Never claim improvement before measuring it.
