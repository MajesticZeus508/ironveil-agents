# Dev LUX basic query release

## Housekeeping checkpoint — 2026-12-02

Positive MongoDB IP lookup is verified below on published 0.1.10. A subsequent
read-only session recorded automatic rebuild **0.1.11 active/latest**, deployment
`b877e18b-ba40-46d2-bd77-9d485829ed90`, same source
`e1492454-204f-4c45-906c-5a9d23ad57c4`. No fresh hosted query or publication was
performed for this documentation closeout. The 0.1.11 record is from that session,
not a fresh platform recheck by housekeeping. Port/layered-history integration is
deferred pending dependencies; IP lookup remains the implemented capability.
Track [OLY-52](https://linear.app/scale-epd/issue/OLY-52).

This housekeeping commit preserves documentation/evidence only; existing runtime
source/tests, the isolated diagnostic implementation, unrelated changes and the
other session's detailed port-contract proposal remain local and unstaged.

Operator explicitly requested modifying/publishing existing Dev Enrichment to
test a real MongoDB query, superseding the earlier requirement to hold all live
enablement pending owner semantic/retention confirmations. Those unknowns remain
limitations; this does not authorize claiming historical completeness.

## Implementation

`ams/lux_query.py` uses Agent Kit 0.50.0 public MCPProvisioner.call_tool (checked
against v0.50.0 source) and only fixed `aggregate` on Dev server
`6f669a60-a7df-41a0-b048-19b5b2a20930`, lux.SwoopEvents.

With platform setting `LUX_BASIC_QUERY_ENABLED=true`, one query runs after v3
validation and before output hashing. First non-null source/destination IP in
observation order is selected deterministically. No model query generation.
Pipeline: limit 1000 source documents, exact either-endpoint IP match, limit six,
project _id string and event_date_mongo string only. At most five references
returned with a sixth-row truncation sentinel, 16 KiB requested response cap,
32 KiB local decoding cap, 20-second client deadline, no retries or writes.
Client timeout is not a server wall-time guarantee; the prefix limit bounds
source documents considered, not storage pages/index work. No protocol, direction,
byte arithmetic, joins, regex, arbitrary pipeline, raw document export or connection
change. Database read-only grants/TTL still not independently attested.

This intentionally narrower connectivity slice has **no incident-time filter**.
It reports query_succeeded/unknown rather than historical seen/no-match results.
It does not establish retention, complete IP prevalence or same-activity recurrence.
First 1000 natural-order documents need not be recent/representative. Original
history results remain not_configured; run partial. `lux_query_check` is a separate
qualified additive diagnostic inside hashed/exported alert-enrichment/1 and tool
status; original input and canonical receipt are unchanged. No producer/consumer
source edits. Other indicators are explicitly not queried. Live source is not
marked synthetic merely because the submitted handoff is synthetic.

Offline CLI defaults unchanged. Core modules and their staged copies unchanged.
Runtime source, tests and release notes remain under enrichment_agent. No uploaded
fixture bundled. Existing staging/published snapshots not modified.

## Verification

- 48 tests discovered: **44 passed, four SDK tests skipped**; core freshness passed.
- Five new tests cover fixed predicate/bounds, malformed response/injection,
  positive sentinel, zero-result handling, failure/no retry, state propagation,
  original input preservation and final structured-result hash.
- Local builder_probe imported graph but failed closed at required Harness task
  validation (probe supplies messages); no model or Mongo calls. Not a full graph
  success. Do not weaken receiver contract for this tooling mismatch.
- builder_check ready=true, no blockers; Semgrep absent, local scan unknown.
- Draft 0.1.9 submitted to existing Dev Enrichment
  `e8dc7ffc-c6d5-4920-9c12-a25e797835d8`, source
  `e1492454-204f-4c45-906c-5a9d23ad57c4`. Published 0.1.8 remains untouched
  during draft testing. Final durable version will preserve SGP v8, existing
  routes and LiteLLM injection, add only non-secret query/MCP transport settings.

SDK reference: https://scaleapi.github.io/spark-agent-kit/reference/mcp/#spark_agent_kit.mcp.MCPProvisioner.call_tool

## Published and live verified — 2026-12-02 UTC

Existing Dev agent **0.1.10 published active/latest**, deployment
`5f258f18-0ab7-473f-af39-6b4bcb305b5e`, same validated source
`e1492454-204f-4c45-906c-5a9d23ad57c4`. Typed builder publish uploaded/checked
the source as draft 0.1.9; its interface lacks environment/external-access fields,
so the fallback publish API created 0.1.10 with query enabled and platform-managed
MCP transport seed, SGP v8, existing routes, empty existing metadata and LiteLLM
injection. No credentials supplied. Optional draft hotswap was declined and not
applied; published settings do not rely on that operation. Draft now inactive.

Representative published invocation:

- Invocation `inv_accebfc8-ab48-46c8-ae8e-e32379777244` completed.
- Thread `6291baf2-f4fe-431e-8d6a-1f74c1220c57`; stored output GET 200.
- Submitted complete existing synthetic fixtures/triage_v3.json through explicit
  triage_handoff form; selected observation-demo source IP `10.0.0.1`.
- Actual Mongo query outcome **query_succeeded**, query_executed=true,
  matched_record_count=0, samples=[], search_complete=false, writes=0.
  This verifies executing the indicator predicate against the correct Dev server;
  no positive historical match was established. No inference about entire collection.
- Code-owned full structured_result ready and upstream six-field receipt present.
  Input canonical SHA-256 `32d9a7a03f423dbb46866a3628588c63c1b8bed94bc7b572110f517a92b7e7cd`;
  returned payload SHA-256 `7b9b482e973f5002e940bf8f1ad3b72e759b7df153578d942fea427182a935c6`.
  Local tests independently exercise recomputation; hosted hashes recorded from
  stored code-owned output, not claimed as a fresh full-chain hash audit.
- Confirmed JSON export `4c4624c8-4c68-46fd-a4d4-38a549666c0b`, Markdown
  `14a6f2b6-5487-4b1b-89bc-34efaa6f16cb`, both action-scoped FileBlocks present.
  Query detail is in JSON/structured result and final status, not legacy Markdown.
- Five ordinary historical criteria remain not_configured; run correctly partial.
  No Triage/Reporting chain, browser UX or positive-row acceptance claimed.
- Fresh exact-version GET confirms SGP v8, routes, published active/latest.
  Active/security flags do not substitute for a final-image scan/SBOM.

## Positive lookup using received LUX alert — 2026-12-02

Operator requested an IP from a recent Spark-event LUX alert, not an invented
fixture address. Read the latest entry-agent threads and their stored invocation
inputs (no event replay, no new Triage invocation). Dec 1 16:00 inventory alerts
examined had null endpoints. The Dec 1 15:54:03 received LUX-form dispatch
`inv_298e5897-0bd5-4b99-8d8c-bb9b8ed2cb74`, thread
`876bf7c8-4b90-496b-a8cb-836d1ce85337`, contains finding
`a8d4858d-a414-4ef0-ae2f-3fe7b1e10f6d`, source swoop/valhalla,
icd_invalid_record, original evidence[0]: src **192.168.56.126**, dst
88.165.252.42, time 2026-12-01T15:53:26.326+0000. These are the received values,
not a fresh Events-service payload read or independently resolved Spark event ID.
Operator's prior synthetic-data approval is recorded in
../triage_agent/LUX_RECOVERY_2026_11_24.md.

Because that detector is unsupported by Triage, submitted one explicitly labeled
diagnostic projection through Enrichment's existing v3 form, preserving original
finding/evidence reference, values, entity and timestamps. Partial extraction and
unavailable analysis disclosed this is NOT a successful Triage-produced handoff.
No detector support/schema/behavior/deployment changes were made for this test.

Published Enrichment returned **query_succeeded**, query_executed=true, five
matching MongoDB references, samples_truncated=true (sixth match observed),
search_complete=false and writes=0. Exact either-endpoint match for 192.168.56.126
in the bounded first at most 1,000 documents. Returned timestamp fields:

| Mongo _id | event_date_mongo UTC |
|---|---|
| 6b0eb5ed44481a1679e790e6 | 2026-12-01T11:56:20.614Z |
| 6b0eb5ed44481a1679e790ec | 2026-12-01T11:56:20.614Z |
| 6b0eb60844481a1679e790ef | 2026-12-01T11:56:50.676Z |
| 6b0eb60844481a1679e790f2 | 2026-12-01T11:56:50.676Z |
| 6b0eb60844481a1679e790f7 | 2026-12-01T11:56:50.676Z |

These timestamp values precede the submitted alert, but event-time meaning,
source-site scope and same-activity recurrence remain unverified. This is a
positive IP-query acceptance, not proof of complete history, traffic direction,
same source scope, protocol/tuple match or independent connection counts.

- Invocation `inv_1c28058a-3382-4923-bf9f-eb2a6544254e`, completed.
- Thread `462fd2d7-6d75-48d8-84e2-fccfd9b23b61`.
- Invocation output GET 200 confirmed code-owned query result and both FileBlocks.
- JSON export `a2ae8b95-2701-45ea-b056-46a7eb8a266e`.
- Markdown export `a331332c-b11c-4886-9784-172de8d77144`.
- Input canonical receipt: f24e342e19928229bb1d56762ce8ae501d95015c3b2990344d4db376dfcc2254.
- Returned structured payload hash: 9af19ffa9d99ffacdfb6968ab07feb03e41d3cb97b02e313d7e55d1150171fb0.
- Five legacy historical criteria still not_configured and application partial;
  positive matches live in lux_query_check, not legacy results. The legacy final
  status suffix "no matches are claimed" refers to the unconfigured AWS/history
  plans and is confusing beside the positive Mongo diagnostic; JSON disambiguates.
