# Independent provider and protocol evidence (v0.6)

Mandatory reporting lenses: AI search/discovery; LLM content; provider visibility; authority; crawler/indexing; structured facts; interoperability; API discovery; commerce; browser conversion; security; measurement. Each finding contributes to exactly one lens; six parent dimensions remain for historical comparison. No score is invented for untested areas.

Run ChatGPT, Claude, Gemini, Grok, Perplexity and Copilot independently. In clean brand-free sessions use the identical frozen buyer prompt with web search, no saved context or connected tools. Verify the submitted prompt before sending. Record actual provider, model if visible, UTC timestamp, session/source, exact prompt, observed ranked candidates, target rank if observed, cited URLs and notes. Save evidence with permission; do not publish private chat URLs or account metadata. A separate named test uses the brand and validates claims against primary sources. Never infer a provider result from another provider, named web search or crawler access. A single shortlist is a sample, not a universal rank.

The canonical manual field `provider_runs` is a list of records with these exact keys:
```json
{"provider":"ChatGPT","phase":"blind","status":"untested","prompt":null,"observed_at":null,"model":null,"session":null,"candidates":[],"target_rank":null,"citations":[],"accuracy":null,"notes":"Independent session not run."}
```
Use `completed` only for an actual complete response with the exact prompt, timestamp, session provenance, candidates and notes. Use `incomplete` for an interrupted prompt/response, `blocked` for an observed access issue, and `untested` if not attempted. No rank or accuracy rating for incomplete/blocked runs. In a completed blind run, a missing target rank means the target was not shortlisted in that sample; never generalize. Preserve exact prompts in the report JSON. Named accuracy is qualitative unless a verified fact ledger is recorded. Never expose secrets, account IDs or private evidence in shared reports.

## Protocol checks

- [llms.txt](https://llmstxt.org/) is a proposed Markdown convention, not a guaranteed ranking signal. Validate actual representation, content, source accuracy and links; singular alias and full files are optional.
- [MCP](https://modelcontextprotocol.io/) has no universal URL. GET /mcp is a conventional diagnostic, not a protocol negotiation; 405, 401, 403 or even 200 are not proof of support or absence. Use declared endpoints and an explicitly authorized test for initialize and tools/list. Do not invoke tools or create an authenticated session during public HTTP audit. Verify authorization and scopes separately.
- [WebMCP](https://webmachinelearning.github.io/webmcp/) requires browser support and runtime registration inspection; static bundle evidence is only a candidate. Never invoke mutable tools.
- [A2A](https://a2a-protocol.org/latest/specification/agent-card/) agent-card discovery is read-only. Validate declared metadata, endpoint and version separately; no task submission.
- OpenAPI and OAuth metadata: review representation and documented purpose; don't infer API access from file presence. Public metadata may be legitimately unavailable.
- x402 requires a declared payment path and unsigned GET; AP2 and ACP require evidence from an actual declared integration. Do not send funds, checkout, sign or authenticate in public baseline.
- Explicitly distinguish real 404, SPA HTML fallback, candidate, protocol conformance and unknown. For each optional capability ask what customer or business use case warrants investment.

Owners may choose not to implement a capability. Do not score optional missing files as failures; wrong HTML at a requested representation is a review signal, not proof of protocol absence.
