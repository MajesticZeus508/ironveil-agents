# Approved Dev metadata diagnostic — 2026-12-01

**Historical target correction:** this Dev MCP registration was later confirmed
staging-backed. Its results do not describe lux-commercial Dev. Use the corrected
target/evidence in [LUX_DEV_MCP_VERIFICATION_2026_12_01.md](LUX_DEV_MCP_VERIFICATION_2026_12_01.md).

Scope: isolated temporary draft; database/collection names only. No MongoDB
document reads, writes, connection changes, or modifications to Enrichment,
Triage, Recommendations, staging, or published-source snapshots.

- Dev tenant: `69dfa4b844ff488d98b2674f`.
- MCP server: `024df19c-984d-42a5-b44a-ebec2a29a912`, 1.0.0 active/latest.
- Diagnostic agent: `f1d3e3e4-aee0-4035-b763-974cf63950b7`, draft 0.1.0.
- Deployment: `cddad3fc-eabc-43dd-bb0b-e1ef8255f101`.
- Uploaded source: `2150edce-b1ef-4613-9a54-9112d07a8d4b`.
- Source: `lux_mcp_diagnostic/`; scaffold-owned pins retained.
- SDK public MCPProvisioner verified against spark-agent-kit v0.50.0 source.
- Local probe completed: `mcp_proxy_not_configured`, zero model calls; this is
  expected locally and does not establish database connectivity.
- Local package check: ready=true, no blockers; security scan unknown because
  Semgrep unavailable. Hosted deployment still enforces its own scan.
- CLI regression: 39 tests discovered, 35 passed, four SDK tests skipped.
  Includes five metadata-decoder tests. Core freshness passed.

## Hosted verification

Draft 0.1.0 became active. Draft-only hotswap retained the uploaded source and
seeded MCPX_PROXY_BASE_URL with a non-secret placeholder for platform rewriting;
the typed publisher does not expose environment configuration. Hotswap HTTP 200.
No permission grants or MCP connection configuration changes were necessary for
the invoking operator. This does not establish access for other workflow callers.

Both explicit draft invocations completed successfully:

| Command | Invocation | Thread | Result |
|---|---|---|---|
| list-databases | `inv_268d3908-1f29-46ff-b921-f0ac70a8f0c4` | `2becad94-8e4b-44b5-90b2-257afc4932d4` | admin, config, local, lux |
| collections:lux | `inv_4e4669af-79da-4361-9da7-4de6db0be78d` | `352eb793-3a41-41f6-9de5-33e8e3b411e0` | 32 collection names |

Visible `lux` collections:

ac_command, ac_entity, ac_graph, access, alertGeoStyles, alerters, alerts,
analyticResults.chunks, analyticResults.files, analytics, aoi, change, configs,
datastores, entity, entityDefinition, entity_desc, entity_tracks, forms,
graphStyle, groups, managementrole, mapconfigs, projectLayers, projectStatus,
projects, relationshipDefinition, rules, streams, userPreferences, users,
watchlistTemplates.

Only list-databases and list-collections were called. Zero MongoDB document
reads/writes; no inference. Provider metadata was projected into names only.
Dev-to-MCP-to-Mongo connectivity is verified for the invoking identity.
The visible application database is `lux`; physical cluster/environment
(Dev versus staging), document content, historical coverage, and suitability
for network-history enrichment remain unverified. Do not infer these from names.

Temporary draft remains active; no durable published diagnostic version was
created. Its source is retained for inspection; cleanup requires a lifecycle
action. Existing Enrichment remains unchanged.
