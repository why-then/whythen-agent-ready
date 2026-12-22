# Build the visitor experience

## Decide what to expose

Inventory existing tools, public guide, published services, evidence, assessment, sharing controls and approved conversion path. Confirm what the owner wants visitors to do. Prefer extending working integrations. Never send account records, raw answers, leads or credentials to the generator. It writes public text verbatim. Review all values for misleading claims, private details, embedded markup and instructions.

## Generate a reviewable starter

Copy assets/example.json to a working file outside this package. Replace every sample value. Use the canonical origin, current public service terms, a factual evidence summary, real same-site paths and an existing assessment URL. Verify all pages and the assessment fragment. If an assessment does not exist, omit that capability by adapting the templates and tests before running. Never invent an endpoint.

From this skill folder, select only approved modules. Use a fresh staging directory.

```sh
python3 scripts/build_agents.py reviewed.json preview --include skill mcp webmcp
```

- **Visitor skill** — merge the generated entry into the existing public index by name. Keep unrelated entries. Serve index.json as JSON and SKILL.md as Markdown. Check that the SHA-256 digest matches the deployed bytes. Regenerate after edits. Test a real pricing request and a request to submit answers. The latter must remain a manual handoff.
- **MCP** — keep server/ outside the public web root. Use a dedicated virtual environment, install server/requirements.txt and run python server/server.py. It serves Streamable HTTP on http://127.0.0.1:8000/mcp by default. For production use the site's managed runtime and approved HTTPS reverse proxy with host and origin validation, request limits, and logs that omit request bodies. Preserve existing authentication. Never disable SDK transport protection to work around proxy issues. Check initialize, notifications/initialized, tools/list, each named tool, rejection of extra fields and exact agreement with live terms. Restart after snapshot changes. Publish the verified endpoint in the public guide only after successful checks.
- **WebMCP** — include open-assessment.js with defer on the page containing the approved element. Retain the ordinary link and form. Test registration with the browser's supported interface, invoke open_assessment and confirm only scrolling occurs. Disable the interface and verify regular navigation. A mocked test does not establish browser support.
- **Sharing** — implement separately in the existing form. Build a local preview from allowlisted scores, priorities and recommendations only. Exclude raw answers, free text, identifiers and tokens. Let the visitor edit, cancel or explicitly copy the reviewed text. Never pass it to WebMCP, analytics or the MCP server. Test cancellation, changed answers invalidating the preview, blocked clipboard and no unsolicited network requests with synthetic data.
- **Attribution** — where approved, allowlist known sources and retain an unknown option. Separate observed referral from visitor confirmation. Count qualified calls only after qualification. Test scheduling with mocks and no CRM writes.

## Release

Review the diff for sample text and unapproved destinations. Align the public guide, visible offer and generated content in the same release. Test the intended client separately from independent buyer searches. Roll back discovery links and registrations alongside the affected module. Skip empty catalogs, OAuth, A2A and signing infrastructure unless a real service requires them.
