# LUX Dev field discovery — 2026-12-01

**Historical attribution corrected:** the server below was later confirmed
staging-backed. These samples are not Dev Swoop evidence; see
[correct Dev target](LUX_DEV_MCP_VERIFICATION_2026_12_01.md).

Operator authorized investigating fields relevant to historical enrichment.
Target: existing MCP server `024df19c-984d-42a5-b44a-ebec2a29a912`, database
`lux`; Dev environment is operator-confirmed, not independently cluster-attested.

Enrichment behavior and schemas remain unchanged. Only the isolated temporary
diagnostic is extended. Draft 0.1.1 source file:
`35098048-87b6-4a22-bab8-73e61c9a42a3`; deployment
`43262961-1762-42f6-82c6-e10c80b01181`, agent
`f1d3e3e4-aee0-4035-b763-974cf63950b7`.

## Inspection bounds

- Fixed database and allowlisted collections: alerts, entity, entity_tracks, streams.
- Fixed read-only aggregation: `$limit:5` followed by server-side keys/types
  projection. No raw field values, IDs, geometry coordinates or document bodies
  are returned. No writes, arbitrary pipelines, joins, connection changes or retries.
- At most five sampled documents/collection; first array element only; five-level
  traversal. Twenty-second client deadline; requested response cap 32 KiB;
  local decoder cap 64 KiB / 500 path-type pairs.
- Sampling does not establish complete schema, absence, time units, retention,
  historical coverage or suitability for network-flow matching.
- No system/security/user/config collections inspected.

Local regression: 41 discovered, 37 passed, four SDK tests skipped. Core
freshness passed. Probe returned explicit mcp_proxy_not_configured locally,
zero inference. Package ready=true, security scan unknown (Semgrep unavailable).

Bundled LUX entities reference cautions that entity non-key attributes represent
latest values, while tracks are primarily position history, not necessarily
network traffic history. This is reference guidance, not a finding about these
Dev collections. The actual field inspection must decide the mapping.

## Hosted results

Draft 0.1.1 active; platform transport configured by draft-only hotswap,
HTTP 200. Four completed invocations, no document values returned and no writes:

| Collection | Examined | Invocation | Thread |
|---|---:|---|---|
| alerts | 5 | inv_95ccdabe-6fe3-479e-91aa-06cdf2b803bf | df0d6f65-5a55-4b62-948c-c0ed5e30e9fc |
| entity | 5 | inv_580d774d-2797-479b-ab2b-460bfe3fad29 | 50a1cf56-45ff-49d6-80be-c6340f776fde |
| entity_tracks | 5 | inv_b263b850-5158-45d6-b8e3-b792cd1e7328 | f9c6dc72-a9a5-4b6a-869c-3e633a4ae239 |
| streams | 3 | inv_a73b1788-fb5f-481f-bb35-3d05187a0ea4 | ee07e3f4-07cf-483c-9469-155c17e17f3d |

Observed useful paths/types:

- alerts: `_id` objectId, `engineAlertId` string, `projectId` string,
  `createdDate` date; `events[]` object with `eventId`, `eventDate`, `pubDate`,
  `streamName` strings, `attributes` object, `properties.sourceStream` and
  `properties.entity_id` strings. Sample attributes: FLAG, HEADING, MMSI,
  NAV_STATUS, VESSEL_NAME, VESSEL_SPEED. These are maritime-shaped samples,
  not established IronVeil network evidence. `classification` is string and
  `dataGroups` is array; application authorization/markings cannot be ignored.
- entity: `_id` objectId, `type` string, `timestamp` and `modified` dates;
  attributes.flag/mmsi/name strings; location object. Samples are similarly
  maritime-shaped. Not evidence of historical flow rows.
- entity_tracks: `entity_id` objectId, `type` string, `blockStartTime` and
  `blockEndTime` dates, `blockSizeMillis` long; `track[].timestamp` date and
  `track[].location` object. Position history, not observed IP activity history.
- streams: `streamName` string, `eventFields[]` with `name`, `path`, `dataType`,
  `label` strings; `lastSeen` string; supportsEntities/TimeRanges booleans.
  This is stream/schema metadata, not a demonstrated event-history collection.

No src/dst/protocol/bytes/site fields were observed in these bounded samples.
This does NOT establish absence elsewhere in the collections. Natural-order
limit-five inspection is not representative, complete, or recent-by-design.

## Proposed next discovery step (not implemented)

Read narrowly projected stream identifiers and eventFields name/path/dataType
metadata (not event values) to identify the IronVeil/Swoop stream. Then inspect
only matching alerts, with project/stream scope, to establish exact nested IP,
protocol, site, byte and incident-window fields. Do not substitute createdDate
for event time or claim raw-flow prevalence from alert-only history. Confirm
index suitability and collection/field coverage before enabling lookup behavior.

Enrichment remains unchanged. No indicator-to-query mapping is approved yet.
