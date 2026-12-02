# Approved LUX destination-port and layered-history plan

**Paused by operator pending dependencies (2026-12-02).** The existing bounded
IP-query capability remains verified; port transport and layered history are
future work. Reconfirm readiness before resuming implementation. Subsequent
housekeeping authorization covers committing this documentation, not integration.

## Status and authorization

The operator approved the implementation direction below, then requested saving
the plan/checklist and moving implementation to a new session. This session's
closeout is documentation only: no additional code changes, deployments, event
replays or Git commits. Approval of the direction does not settle the exact
contract/version, operational budgets, or upstream LUX configuration changes.

Implement in two separately tested checkpoints:
1. Destination-port transport through the Triage → Enrichment handoff.
2. Bounded layered MongoDB searches and an incident-level history picture.

Target Dev only. Preserve staging, published-source snapshots, existing unrelated
workspace changes, structured handoffs, exact canonical receipts/hashes and partial
status. Changes to Triage are necessary for transport but must stay narrowly scoped
to the approved port handoff; no unrelated Triage or Reporting refactor. Confirm
exact cross-agent edit/release scope and compatibility design before those edits
or publishes. Do not interpret this document as permission to edit shared LUX
ingesters/alert mappings, create indexes, change grants, or replay uncertain runs.

## Read first

- Workspace and scoped AGENTS.md instructions.
- ../README.md, ../DEMO.md, ../triage_agent/WORKFLOW.md.
- ../triage_agent/INDICATOR_CONTRACT.md and CODE_REVIEW_2026-11-06.md, Appendix C.
- README.md, S3_INTEGRATION.md, HISTORICAL_SEARCH.md, AMS_HANDOFF.md, AMS_RELEASE.md.
- DEV_LUX_BASIC_QUERY_RELEASE.md (current Dev implementation and live evidence).
- LUX_DEV_MCP_VERIFICATION_2026_12_01.md and
  LUX_MINIMAL_QUERY_DESIGN_2026_12_02.md (historical discovery/design checkpoints;
  later approved basic-query release supersedes their hold on all live testing).

## Verified facts and deployment checkpoint

Environment: scalegov-dev, tenant `69dfa4b844ff488d98b2674f`.

| Resource | Identifier / last verified checkpoint |
|---|---|
| Correct Dev MCP server | `6f669a60-a7df-41a0-b048-19b5b2a20930`, published 1.0.0; lux-commercial |
| MongoDB target | `lux.SwoopEvents` |
| Existing Dev Enrichment | `e8dc7ffc-c6d5-4920-9c12-a25e797835d8`, published **0.1.10**, active/latest at release verification |
| Enrichment deployment | `5f258f18-0ab7-473f-af39-6b4bcb305b5e` |
| Published Enrichment source | `e1492454-204f-4c45-906c-5a9d23ad57c4` |
| Existing Dev Triage entry | `7f244b84-ff27-43b0-a629-99a76791373a`; last observed invocation version 0.1.39, recheck live |
| Existing Dev Reporting | `2cf86942-3a14-40e4-95e5-4a90e752b259`; recheck live, do not infer version from older docs |

**Never use** `024df19c-984d-42a5-b44a-ebec2a29a912`: staging-backed, not the Dev
LUX target. Do not publish to staging agent IDs found in older documentation.

### Destination port and domains

- Operator explicitly confirmed **Swoop application port = destination port**.
- Exact Mongo path: **`attributes.fields_APPLICATION_PORT`**.
- BSON type: **string**, observed in the stored five-document Dev schema sample.
- Evidence recovered via GET of schema invocation
  `inv_fad7e00f-0d04-4f3a-9e77-fd02f0a679a4/output`, thread
  `48ea6207-a00b-4176-928b-e0ecf6ccca7c`. No new Mongo query was needed to recover
  the exact path/type. This is sample evidence, not a collection-wide type guarantee.
- Operator confirmed **Swoop does not provide domain names**. Leave domains absent;
  do not infer them, reverse-resolve IPs, or add another intelligence source.
- Source port remains unconfirmed; no source-port field observed in that sample.
- Mongo field existence does NOT prove application port is in received LUX alerts.

Other observed paths: source/destination IPs and protocol at
`attributes.fields_SOURCE_IP_ADDRESS`, `attributes.fields_DESTINATION_IP_ADDRESS`,
`attributes.fields_PROTOCOL` (strings); site at `properties.src_site` (string).
Timestamp candidate `event_date_mongo` is a BSON date; meaning remains unconfirmed.

### Current basic query, not the final historical design

`ams/lux_query.py` queries the first supplied non-null endpoint IP, using a fixed
pipeline: limit 1000 documents BEFORE match, exact either-endpoint match, limit
six, project reference/timestamp. Returns five samples plus truncation indication,
20-second client deadline, 16 KiB requested response cap, no retries/Mongo writes.
Enabled by non-secret platform setting LUX_BASIC_QUERY_ENABLED=true; MCP transport
is platform injected. No credentials or connection strings belong in code/docs.

There is no incident-time filter and no complete-history claim. Query detail lives
in additive `lux_query_check` within hashed alert-enrichment/1 plus tool status.
Legacy history criteria remain not_configured/run partial. The legacy prose suffix
"no matches are claimed" is confusing alongside positive Mongo matches; correct
status/report wording deliberately during the layered-history work.

Positive live verification used source IP **192.168.56.126** from received Dec 1
LUX alert finding `a8d4858d-a414-4ef0-ae2f-3fe7b1e10f6d`, origin invocation
`inv_298e5897-0bd5-4b99-8d8c-bb9b8ed2cb74`. Enrichment invocation
`inv_1c28058a-3382-4923-bf9f-eb2a6544254e`, thread
`462fd2d7-6d75-48d8-84e2-fccfd9b23b61`, returned five references and a sixth-match
sentinel, both exports confirmed. This was an explicitly labeled diagnostic
projection because original detector icd_invalid_record is unsupported by Triage;
NOT proof of a successful automatic Triage handoff/full chain for that alert.
Live test data may expire: do not assume those rows remain or seed replacements.

## Checkpoint 1 — destination-port transport

- [ ] Inspect a recent received LUX alert and its actual mapping. Determine whether
  application port is present, under what path/type, and whether missing values
  are absent/null/empty. Do not fabricate a port from MongoDB or another row.
- [ ] If LUX omits port, identify the upstream mapping change and obtain explicit
  authorization for that separate configuration scope before applying it.
- [ ] Inspect producer extraction/deduplication, export, handoff validators and
  downstream forwarding/Reporting validation. Local source is not automatically
  byte-for-byte proof of published behavior.
- [ ] Specify the exact compatibility contract before coding: optional versioned
  extension versus explicit schema migration; retain old v3 input support as
  appropriate. No silent v4 upgrade or unreviewed downstream schema change.
- [ ] Preserve original Swoop spelling/value and source field reference; expose a
  normalized destination_port for queries when valid. Decide exact naming/type,
  representation of original value, normalization status and provenance.
- [ ] Validate decimal numeric strings/integers deliberately; decide 0 versus
  unavailable/sentinel policy from actual data, reject booleans, negatives,
  fractions and >65535. Never map empty/null/invalid values to a real port.
- [ ] Keep protocol alongside port. Do not assume 443 proves HTTPS or force a TCP/
  UDP interpretation onto ICMP/non-port protocols. Preserve unavailable semantics.
- [ ] Ensure observations differing only by destination port are not collapsed;
  decide ID/deduplication changes explicitly, keeping original refs and hashes.
- [ ] Leave domain/source-port support out until real supplied fields warrant it.

Relevant implementation starting points (inspect before editing):

- Triage `plugins/alert_triage/triage.py`: evidence validation, observation
  extraction, deduplication and identity inputs.
- Triage `plugins/alert_triage/export.py`: build_audit_export and
  build_indicator_export (compact v3); structured_handoff.py and stages.py for
  transport/receipt/forwarding compatibility.
- Enrichment root contracts.py, enrich.py and history.py own the core; stage using
  prepare_pod.py, never independently edit their ams/ copies.
- Enrichment ams/input_contract.py, hosted.py, lux_query.py and routing.py own
  hosted input, Mongo hook and public output. Maintain strict file-or-form input.
- Inspect Reporting's contract/validation against added fields; do not modify or
  release Reporting unless separately necessary and authorized.

## Checkpoint 2 — layered historical queries

For each incident, plan the following distinct questions, not a query for every
field independently:

| Layer | Criteria / purpose |
|---|---|
| Source familiarity | Source IP + site, in explicit source/network scope |
| Destination familiarity | Destination IP, scoped context across permitted sources |
| Relationship recurrence | Directed source + destination |
| Service familiarity | Destination + protocol + destination port |
| Specific activity recurrence | Directed source + destination + protocol + destination port + site |

- [ ] Deduplicate/batch shared work within the same invocation/scope; preserve all
  incident/observation links. No cross-invoker cache or model-chosen predicates.
- [ ] Missing tuple/port/scope inputs make that search insufficient/unsupported;
  never silently drop a filter and label the broader result as the exact activity.
- [ ] Replace natural-order-prefix evidence with explicitly bounded, indexed,
  time-filtered historical searches. Exclude the current incident/future records.
- [ ] Confirm event timestamp meaning, point-versus-interval semantics, site/source
  mapping, protocol vocabulary and operational limits before asserting recurrence.
- [ ] Retain requested versus attempted windows separately; do not silently shorten
  a 30-day request into one day or infer coverage from earliest/latest matches.
- [ ] One-day TTL is engineer-reported. Recorded index-tool output showed _id and
  event_date_mongo only, no TTL option/IP indexes. Recheck retention/index/query
  plan; do not create indexes or assume a small result limit bounds scan cost.
- [ ] Specify exact query-count/concurrency/total-time/response/sample limits,
  server execution safeguards and pagination/truncation policy. A client timeout
  is not server cancellation. Current MCP aggregate schema lacks maxTimeMS/hint.
- [ ] Preserve no automatic submissions/writes/retries; reconcile uncertain runs.
- [ ] Every result states criteria, scope, requested/attempted interval, execution
  status, count or lower bound, first/last qualified times, refs and limitations.
- [ ] Positive samples establish presence only; zero matches with incomplete
  coverage remain unknown. Counts are records, not unique connections.

## Incident-level history picture

Combine code-owned layer results into one explanation of:
- Familiar source/destination/service components.
- Previously observed relationships and exact activity combinations.
- What was not found in the searched interval, with coverage qualifications.
- Unsupported/incomplete searches and unresolved source/site/address reuse issues.

Possible descriptive outcomes: recurring, partly familiar, potentially novel or
insufficient history, each evidence-backed and explicitly qualified. No unexplained
familiarity score, benign/compromise verdict or response action. Familiar IPs do
not prove familiar relationships, and repeated activity does not establish normal
volume. Pattern/anomaly reconstruction and byte-volume baselines are later work.
Code owns predicates/facts/provenance; any optional narrative must stay grounded.

## Regression and release checklist

- [ ] Recheck current Dev deployments/access/models; preserve existing policies,
  routes, metadata and settings, including platform-sgp-runtime-http-v8 and MCP
  transport wiring. Published/latest is not a clean-image security attestation.
- [ ] Read Agent Kit docs/source at pinned version before SDK changes. Keep scaffold
  requirements, module-level uncompiled graph, Harness output and strict input.
- [ ] Test old/new handoffs, port types/ranges/nulls, missing fields, protocol-port
  applicability, conflicting values, deduplication by port, and exact provenance.
- [ ] Test scoped same-IP/different-site, reversed relationships, endpoint/service
  matches, UTC boundaries/current-event exclusion, insufficient retention/gaps,
  unsupported fields, budgets/timeouts/permissions/truncation and sanitized errors.
- [ ] Verify upstream partial status, original input preservation, canonical hashes,
  receipts and downstream forwarding. Injected input/provider text must stay data.
- [ ] Run producer/consumer affected suites. For Enrichment core edits run
  python3 prepare_pod.py, tests, then python3 prepare_pod.py --check.
- [ ] Distinguish SDK skips from full SDK regression: last CLI checkpoint was
  48 discovered, 44 passed, four SDK skips. Local package ready=true but Semgrep
  absent/scan unknown. builder_probe messages mismatch is not grounds to loosen
  required Harness form; use representative structured hosted acceptance.
- [ ] Run builder_check and fix blockers; no shell/outbound POST in deployed code,
  no scan suppression, no production fixture uploads bundled into ams/fixture/.
- [ ] Review exact cross-agent Dev version/order and release authorization. Check
  new consumer compatibility before producer sends new fields; preserve snapshots.
- [ ] Verify known positive and zero-result control with approved synthetic data
  already retained in Dev; do not manufacture a positive or write Mongo test rows.
- [ ] Check port-specific positive/control, both structured handoffs, output hashes,
  confirmed exports and readable reports. Clearly distinguish direct receiver
  acceptance from automatic full-chain acceptance and browser acceptance.
- [ ] Record versions/source/deployment/invocation/thread/file IDs and limitations
  here in enrichment_agent; no credentials, signed URLs or raw provider exceptions.

## New-session prompt

Resume the approved LUX destination-port and layered-history work in
/Users/joseph.travers/hsb_dco/agents. Read repository/scoped instructions and
enrichment_agent/LUX_LAYERED_HISTORY_PLAN_2026_12_02.md first, then its required
workflow/contract/review/source documents. Inspect existing uncommitted changes
and preserve them. Recheck live Dev deployments rather than trusting checkpoints.

First confirm whether received LUX Spark-event alert payloads carry application
port; MongoDB presence alone does not establish Triage receives it. Operator has
confirmed Swoop application port means destination port and Swoop supplies no
domains. Verified Dev Mongo field attributes.fields_APPLICATION_PORT is a string.
Source port remains unconfirmed. Use only MCP server
6f669a60-a7df-41a0-b048-19b5b2a20930 targeting lux.SwoopEvents in lux-commercial
Dev, tenant 69dfa4b844ff488d98b2674f; never staging-backed server
024df19c-984d-42a5-b44a-ebec2a29a912.

Implement in two checkpoints: (1) narrowly scoped destination-port handoff with
original value/provenance and explicit compatibility, (2) bounded time-filtered
source/destination/relationship/service/exact-activity history with an evidence-
backed incident summary. Before cross-agent edits, present the exact contract and
edit/release scope for confirmation; do not silently migrate v3 or alter upstream
LUX mappings/indexes/grants. Keep domains absent, source port unknown and volume/
anomaly comparisons deferred. Existing Dev Enrichment e8dc7ffc-c6d5-4920-9c12-
a25e797835d8 was published 0.1.10; its current first-1000-document IP check proved
positive matching but not holistic history. Preserve structured handoffs, original
IDs/refs, hashes/receipts, partial/unknown coverage semantics and SGP/MCP settings.
Do not publish to staging, change snapshots or commit. Test both checkpoints and
confirm exact Dev release scope before publishing; record evidence only inside
enrichment_agent. Never persist credentials.
