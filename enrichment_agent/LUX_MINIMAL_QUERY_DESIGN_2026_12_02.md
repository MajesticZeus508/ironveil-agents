# LUX minimal historical query design — approved, verification gates pending

**Historical proposal:** the operator subsequently authorized a narrower bounded
connectivity query and published it. Current implemented behavior and positive
acceptance are in [DEV_LUX_BASIC_QUERY_RELEASE.md](DEV_LUX_BASIC_QUERY_RELEASE.md).
The time-filtered multi-query design below was not implemented by that release.

## Operator approval

The operator approved the IP-only first slice and qualified result additions in
this conversation. Approval does not attest the outstanding timestamp/scope,
permissions, retention, query safeguards or synthetic acceptance-data facts.
Implementation/publication remains gated on those confirmations, as stated in
the approval request. No Enrichment behavior or deployment changed on approval.

## Fresh Dev preflight

- Profile scalegov-dev, tenant `69dfa4b844ff488d98b2674f`.
- Existing Enrichment `e8dc7ffc-c6d5-4920-9c12-a25e797835d8`: published
  **0.1.8 active/latest**, deployment `dd65ad61-c3d1-423c-bcc9-903e2f9ac929`,
  source `ac7f2558-6581-408b-86e0-bf5f9fb1be55`.
- Correct MCP server `6f669a60-a7df-41a0-b048-19b5b2a20930`: published
  **1.0.0 active/latest**, remote target in lux-commercial. Fresh tools GET 200
  advertises collection-indexes, aggregate, find and explain.
- The older staging-backed server was not called. Enrichment/staging deployments,
  core implementation, structured contracts and published snapshots unchanged.
- CLI baseline: 41 discovered, 37 passed, four SDK skips. After isolated index
  decoder tests: 43 discovered, 39 passed, four SDK skips. Core freshness passed.
  This is not a full SDK regression or live MongoDB lookup acceptance.

## Verification gates before enabling Enrichment

1. Read collection-indexes for **lux.SwoopEvents only**. Record exact key order,
   TTL field/expireAfterSeconds and partial/hidden options. Engineer-reported
   one-day TTL is unverified until that read succeeds; even 86400 does not prove
   collection completeness or punctual deletion. Do not change/create indexes.
2. Owner confirms `event_date_mongo` is event observation time (not ingest time),
   its relation to eventDate/attributes.timestamp, timezone, and whether a row is
   a point event or interval. BSON date type alone does not establish meaning.
3. Owner confirms protocol vocabulary/mapping, directed source/destination roles,
   source-site vocabulary/scope, network/data-source isolation and permitted export.
   No guessed TCP/6 aliases, case mapping, NAT ownership or direction reversal.
4. Owner provides sanitized evidence of Mongo identity's collection-scoped read
   grants and MCP read-only configuration (including rejection of $out/$merge).
   Successful reads or absence of write tools do not prove DB-level restrictions.
   Never test permission by attempting a write or request connection credentials.
5. Query-planner-only explain verifies index support for exact approved predicates.
   Tool response limits/client deadlines are not server execution/scan bounds.
   Current aggregate/find schemas do not expose maxTimeMS/hint; confirm server-side
   query timeout and scan safeguards with the MCP owner before live enablement.

Index inspection is implemented only in the existing isolated diagnostic, not
Enrichment. Draft 0.1.5 source `5f83a00d-311d-4121-a7a1-167866734558` was submitted
to diagnostic agent `f1d3e3e4-aee0-4035-b763-974cf63950b7`.
Local probe correctly returned mcp_proxy_not_configured, zero model calls.
Package ready=true, no blockers; local security scan unknown (Semgrep absent).

### Hosted index result

Diagnostic draft 0.1.5 is active (drafts are not published latest). Draft-only
transport hotswap succeeded HTTP 200; no Enrichment settings changed.
Invocation `inv_4bced083-ba73-427b-a582-28a6ce33f437`, thread
`c15ad71f-8386-46cd-bfa7-1165894534aa` completed with status=ok, no document
values returned and zero writes. Reported index keys:

| Keys | partial | expireAfterSeconds returned |
|---|---|---|
| `_id: 1` | false | absent |
| `event_date_mongo: 1` | false | absent |

**The index tool did not return a TTL option or endpoint-IP indexes.** This does
not verify the reported one-day TTL. The tool could omit options, or retention
could be implemented outside a Mongo TTL index. Ask the owner for sanitized raw
listIndexes/retention configuration and confirm what this tool exposes. Do not
create indexes or infer retention from event ages. Only a timestamp index was
observed besides _id; indexed IP lookup suitability remains unverified. These
are blockers to live enablement, not permission to fall back to unbounded scans.

## Approved first slice (implementation gates still apply)

**Goal:** demonstrate indicator queries from the existing v3 handoff, not recreate
anomaly detection or introduce new response actions.

- Deterministic adapter; fixed MCP server/database/collection and field allowlist.
  No model-selected pipelines, arbitrary Mongo filters, writes, connection changes,
  external intelligence, raw-document exports or downstream agent calls.
- First live query kind: exact validated **IP prevalence**, either
  `attributes.fields_SOURCE_IP_ADDRESS` or
  `attributes.fields_DESTINATION_IP_ADDRESS`. Values are literal validated strings,
  not operators/regex. Confirm stored canonical IPv6 representation before claiming
  normalized-IP coverage. Preserve all incident/observation IDs and references.
- Directed activity recurrence can follow once protocol/site semantics are confirmed:
  exact src + dst + approved protocol + properties.src_site within approved source
  scope. Never silently drop missing tuple fields. Byte volume, company/country,
  domains and registration attributes are out of this first live slice; keep their
  planned results explicitly unsupported rather than pretending they were queried.
- Preserve requested 30-day interval `[incident_start-30d, incident_start)`; do not
  relabel a one-day retained subset as 30-day history. Bound the actual attempted
  interval to its intersection with the last 24 hours at query start (subject to
  confirmed TTL semantics). Record requested and attempted intervals separately.
  If empty, return unknown without querying. Do not use earliest/latest row as a
  coverage manifest. Current incident and future observations remain excluded.
- If owner confirms point-event semantics, filter event_date_mongo >= lower and
  < incident_start; explicitly identify point-event rather than whole-flow semantics.
  This is an approved adapter-specific policy change, not an alteration to offline
  LocalHistory's whole-interval rules.
- Initial safety budget: at most **5 unique IP/window/scope queries per invocation**,
  sequential, **5 projected matches + 1 truncation sentinel** per query,
  16 KiB requested response cap, 20-second per-call client deadline and 40-second
  total history budget. No automatic retries. All excess criteria explicitly
  unsearched/budget-exhausted; no silent truncation. Require supporting indexes
  and server-side safeguards, not merely result/client caps. Reuse only within the
  same invocation and scope; never cache across invokers.

## Explicit result/contract proposal

Retain `alert-indicators/3` input and `alert-enrichment/1` envelope, six-field
receipt, original embedded input and canonical full-result hash. No producer v4,
no Triage/Recommendation edits. Add adapter-specific metadata, subject to approval
and downstream compatibility tests; do not silently change meanings:

- Source: adapter identifier, MCP server, database/collection, retrieval time,
  field-map revision, retention claim/provenance and unverified coverage.
- Per query: existing query/incident/observation links, exact criteria, requested
  window; added attempted window, point-event semantics, source scope and limit.
- Samples: collection-local `_id` reference and UTC observation time only; no IPs
  beyond submitted criteria, payloads, bytes, company labels or arbitrary text.
- `seen` only after validating an actual matching retained event; otherwise
  `unknown` for successful zero-result/incomplete coverage. Unsupported kind,
  insufficient input, sanitized error and budget outcomes are explicit.
- `search_complete=false` without authoritative scope/field/window coverage.
  `matched_record_count` is the number of validated returned matches (lower bound,
  not total prevalence); first_seen/last_seen bound returned sample times only,
  never claim global first/last. Add explicit sample/lower-bound qualification.
  Sentinel is not included in displayed samples. Counts are event records, not
  distinct connections or independent corroboration.
- Preserve upstream partial status; run remains partial when coverage is unknown.
  No "never seen", benign verdict, automatic remediation or synthetic-as-live claims.

## Acceptance after approval

Use owner-approved synthetic events already in SwoopEvents, with known identifiers,
source scope and current timestamps within TTL. The agent does not seed MongoDB.
Need a positive IP match, zero-result control and historical/current boundary case.
Compare projected references/times with owner-reviewed expectations; test reversed
tuple separately if that query kind is later enabled. Test decoding/truncation,
timeouts/access denial/budgets, injection resistance, IPv6, partial status and
canonical handoff integrity offline. Stage owned core with prepare_pod.py, run
full available tests and freshness, probe/check, then publish **only** the approved
new version to existing Dev Enrichment and invoke the bounded structured test.
Preserve platform-sgp-runtime-http-v8, current routes/settings, and published-source
evidence. Staging and snapshot directories remain untouched.

**Approval recorded:** IP-only first slice and explicitly qualified result additions
above, gated on metadata/permission/index/synthetic-scope confirmation. Directed
activity/protocol/byte refinement is a separate follow-up, not implicit approval.
