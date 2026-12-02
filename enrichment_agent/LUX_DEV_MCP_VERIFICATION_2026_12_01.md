# Correct LUX Dev MCP target — 2026-12-01

Engineer supplied server `6f669a60-a7df-41a0-b048-19b5b2a20930`, named
`[lux-commercial] mongodb-mcp`, version 1.0.0 published active/latest.
Dev tenant `69dfa4b844ff488d98b2674f`. Registration points to the MCP service
in lux-commercial, consistent with engineer-provided Dev deployment details.
Fresh tool discovery HTTP 200 includes aggregate and list-collections.

This replaces only the isolated diagnostic's target. Existing Enrichment,
staging-backed server, and published-source snapshots remain unchanged.
Earlier maritime inspection used server 024df19c-984d-42a5-b44a-ebec2a29a912
and is NOT evidence about lux-commercial Dev.

Diagnostic draft 0.1.4:
- Agent f1d3e3e4-aee0-4035-b763-974cf63950b7.
- Source c06ceee7-89d6-4143-bbd5-b93f6280bf23.
- Fixed schema allowlist narrowed to lux.SwoopEvents only.
- Previous staging streams/alerts presence command disabled for new target.
- Max five documents sampled, first array element, five traversal levels;
  keys/types projected server-side. No raw document values or writes.
- Local probe completed with explicit mcp_proxy_not_configured; zero model calls.
- Seven offline metadata tests passed. Package ready=true; local Semgrep absent,
  security scan unknown. Hosted deployment applies its own scan.

Engineer reports SwoopEvents has one-day TTL. This is not a verified coverage
manifest; absence cannot support a complete 30-day negative result.
No enrichment behavior/schema changes or production-data query approved here.

## Hosted verification (2026-12-02 UTC)

Draft 0.1.4 active; deployment e40a55f4-9d69-481a-948b-2a6e4a3dd5ba.
Draft transport hotswap HTTP 200. Both invocations completed:

- Collections: inv_a47354eb-60d0-4583-a6b0-4899d5bc70af, thread
  6c025ae0-f084-46e3-aec3-245555bd9f12; lux.SwoopEvents is visible.
- Schema: inv_fad7e00f-0d04-4f3a-9e77-fd02f0a679a4, thread
  48ea6207-a00b-4176-928b-e0ecf6ccca7c; five documents examined,
  field names/BSON types only. No raw values or writes.

Observed candidate mapping (not approved or implemented):

| Logical field | Mongo path | BSON type |
|---|---|---|
| Source IP | attributes.fields_SOURCE_IP_ADDRESS | string |
| Destination IP | attributes.fields_DESTINATION_IP_ADDRESS | string |
| Protocol | attributes.fields_PROTOCOL | string |
| Source site | properties.src_site | string |
| Sent bytes | attributes.fields_BYTES_SENT | string |
| Received bytes | attributes.fields_BYTES_RECEIVED | string |
| Destination company | attributes.fields_COMPANY_NAME | string |
| Destination country | attributes.fields_EXTERNAL_SERVICE_COUNTRY | string |
| Direction | attributes.fields_TRAFFIC_DIRECTION | string |
| Event timestamp candidate | event_date_mongo | date |
| Original time candidates | eventDate, attributes.timestamp | string |
| Record references | _id / eventId | objectId / string |
| Source scope candidates | attributes.data_source_id, properties.sourceStream, streamName | string |

Other fields include application port, packet counters, device ID and ingest
timestamps. Byte counters are stored as strings in the sample; numeric parsing,
units, direction, protocol vocabulary, timestamp meaning and source/site scope
need confirmation before implementing queries. event_date_mongo may be the TTL
field but indexes have not been inspected. No interval end observed; do not
silently apply whole-flow interval semantics to a point event.

Latest CLI regression: 41 discovered, 37 passed, four SDK tests skipped;
core freshness passed. Existing Enrichment remains unchanged.
