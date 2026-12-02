# Swoop collection recheck — 2026-12-01

The operator subsequently identified the existing MCP target as staging-backed.
Earlier Dev attribution in the field-discovery record and diagnostic response
was based on operator confirmation at that time and is superseded. A Dev MCPx
registration does not establish a Dev MongoDB target. Prior maritime field
inspection is not evidence about lux-commercial Dev or its SwoopEvents collection.

Fresh collection recheck requested by the operator. Initial diagnostic invoke
was refused before execution: AGENT_NOT_DEPLOYED. Versions 0.1.0 and 0.1.1 were
inactive. No database query ran in that attempt.

Submitted isolated diagnostic draft 0.1.2 using retained source
`35098048-87b6-4a22-bab8-73e61c9a42a3`, with platform MCP transport configuration.
Agent `f1d3e3e4-aee0-4035-b763-974cf63950b7`, deployment
`e3c00da0-88dd-468e-9077-93edd55f0710`, Dev tenant
`69dfa4b844ff488d98b2674f`. No Enrichment or MCP server configuration changes.

This source supports database/collection names and bounded four-collection
schema discovery, not a targeted Swoop alert or stream-value search. A missing
SwoopEvents collection would not establish absence of Swoop embedded in alerts.

Extended the isolated diagnostic with a fixed counts-only Swoop search in the
first 1,000 documents each of streams and alerts. No unbounded distinct/group
scan: `$limit` precedes the fixed match/count facets. No document values returned.
Submitted draft 0.1.3, source `ce8dbfaf-6859-4a6a-b658-de0d6721e67e`.
Local probe completed with mcp_proxy_not_configured, zero model calls; package
ready=true but local security scan unknown (Semgrep unavailable). Regression:
41 discovered, 37 passed, four SDK tests skipped; core freshness passed.

## Hosted result

Draft 0.1.3 active; 0.1.2 inactive. Draft transport hotswap HTTP 200.
Fresh collection listing returned metadata_call_or_decode_failed at
list-databases; no fresh collection inventory or SwoopEvents absence claim.
Invocation `inv_58042be6-25dd-4a7a-9eba-29133c4b7af9`, thread
`31b85f94-df52-4a2b-8be9-2e06e4c3b039`.

Independent bounded Swoop presence query succeeded:
- streams: 3 examined, 0 matching streamName/displayName.
- alerts: 1,000 examined, 0 matching events.streamName,
  events.properties.sourceStream, events.attributes.source or
  events.attributes.schema.
- Case-insensitive literal substring swoop. Natural-order prefix, not a
  complete scan; no negative coverage assertion. No raw field values returned
  or database writes.
- Invocation `inv_c235581e-f1dd-47a3-9488-13ebd2030f6f`, thread
  `6abde6b7-7e6c-42c9-bde0-33018876aa56`.
- Deployment `400c83c9-b53e-47fe-9933-d03d9bc3cf75`.

Conclusion: no Swoop evidence found within this limited staging-backed search.
No conclusion about lux-commercial Dev or its SwoopEvents collection.
Enrichment and the MCP server connection configuration remain unchanged.
