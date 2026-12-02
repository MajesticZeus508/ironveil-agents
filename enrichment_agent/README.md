# IronVeil Historical Enrichment — supporting agent

**Dev checkpoint (2026-12-02): live IP querying verified on 0.1.10**, existing Dev
agent `e8dc7ffc-c6d5-4920-9c12-a25e797835d8`. A live bounded query against
`lux.SwoopEvents` returned **five matching records plus a truncation sentinel**
for `192.168.56.126`, taken from a received LUX alert. An earlier synthetic-IP
control returned zero matches. This is a connectivity/query check, **not complete
historical coverage**. One
input IP is queried, at most five references returned; no Mongo writes. Structured
handoffs retained; both exports confirmed. Staging unchanged. See
[implementation/release evidence](DEV_LUX_BASIC_QUERY_RELEASE.md). Older AWS and
staging checkpoints below retain their original scope.

A subsequent read-only session recorded **0.1.11 active/latest**, an automatic
base-image rebuild using the same source bundle; no query was rerun on that rebuild.
Destination-port/layered-history integration is **deferred pending dependencies**.
Swoop application port means destination port; observed Mongo field
`attributes.fields_APPLICATION_PORT` is a string. Swoop supplies no domains;
source port and received-alert port transport remain unconfirmed. See the
[saved direction/checklist](LUX_LAYERED_HISTORY_PLAN_2026_12_02.md).
Tracked in [OLY-52](https://linear.app/scale-epd/issue/OLY-52).

**2026-11-18 checkpoint: staging 0.1.5 active/latest.** Accepts exactly one
managed file or explicit `triage_handoff` v3 object form. Returns a full
canonical-hashed `structured_result`; the entry verifies and forwards it to
Reporting without reading an intermediate file. Prose JSON is not input.
See [envelope and receipts](AMS_HANDOFF.md) and
[complete workflow](../triage_agent/WORKFLOW.md).

Hosted structured processing succeeded; output writes stop before dispatch with
`missing_sgp_configuration`, ValueError, request_may_have_been_sent=false. Missing
staging runtime SGP URL configuration is confirmed; production untested. No
attachments claimed, no write retry. [Diagnostic release](../triage_agent/DIAGNOSTIC_RELEASE_2026_11_18.md).

**To run the full workflow, start with IronVeil Investigation — Start Here in
Donovan**, not this receiver. The entry point calls this agent automatically
after triage, then calls IronVeil Recommendations. See the [runbook](../DEMO.md).

**Proof of concept:** AWS history is not connected; local historical examples are
synthetic. Former staging name: **Historical Enrichment POC**. The 2026-11-12
display-name/description update did not change IDs, versions or source bundles.

**Security remediation is not independently attested** without a final-image
scan/SBOM. Active status and packaging readiness do not establish a clean image.
Earlier [release](AMS_RELEASE.md) and [security evidence](IMAGE_SECURITY_2026-11-10.md)
are retained; never restore an insecure image as a documentation-driven rollback.

Consumes the Alert Triage agent's `alert-indicators/3` handoff and searches
historical network records to answer **whether an indicator or a defined activity
tuple was seen before**. The original triage agent is preserved.

This version is operational against local JSON historical-data fixtures/subsets.
AWS is not connected. The history-adapter boundary is ready for an S3-backed query
implementation once storage format, field mapping, access and coverage are known.
The deployed receiver source is in `ams/`. **IronVeil Historical Enrichment 0.1.5**
is active/latest at the Nov 18 checkpoint; structured v3 receipt/output verified,
managed writes blocked. See [AMS_RELEASE.md](AMS_RELEASE.md) for release evidence.
It does not claim to reproduce a detector's anomaly or establish benign/malicious
activity. No model or external intelligence service is required.

Latest full SDK regression: **34 passed, zero skips**; core freshness passed.
Latest hosted LUX chain retained 23 not-configured criteria and no confirmed files.
The historical five-chain evaluation confirmed files on older versions, not today.
See [team evaluation](../EVALUATION.md)
and [local backup gaps](../AMS_INVENTORY.md). No fresh source-bundle byte comparison is claimed.

## Returning to this project

For current MongoDB operation, start with
**[DEV_LUX_BASIC_QUERY_RELEASE.md](DEV_LUX_BASIC_QUERY_RELEASE.md)**.
The [layered-history checklist](LUX_LAYERED_HISTORY_PLAN_2026_12_02.md) describes
future work, not deployed behavior. The earlier **[S3_INTEGRATION.md](S3_INTEGRATION.md)** provides the historical checkpoint, data-team
intake checklist, schema/query decisions, precise implementation edit points,
test/release gates and a copy/paste prompt for the next session.
`AGENTS.md` records maintenance boundaries. No AWS database schema or query language
has been selected; the 323 prepared AWS requests are logical criteria, not SQL or
executed AWS queries. Automatic Triage → Enrichment → Recommendation handoffs
are implemented by the entry agent; see [current runbook](../DEMO.md).

## Run the synthetic example

Python 3.11+; standard library only. From `enrichment_agent/`:

```sh
python3 enrich.py --input fixtures/triage_v3.json --history fixtures/history.json --context fixtures/context.json --output-dir outputs/demo
python3 -m unittest discover -s tests -v
```

All fixtures are synthetic. The optional context file supplies explicit domain
and registration test attributes; those are not present in the v3 handoff.

Use a real triage export with a local historical dataset:

```sh
python3 enrich.py --input ../triage_agent/outputs/extracted_indicators.json --history fixtures/history.json --lookback-days 30 --output-dir outputs/triage_compatibility
```

That command tests compatibility using **synthetic** history, not actual network
coverage. To exercise explicit AWS-pending outcomes:

```sh
python3 enrich.py --input fixtures/triage_v3.json --aws-pending --output-dir outputs/aws_pending
```

Outputs: `enrichment_results.json` (full provenance and query details) and
`enrichment_report.md` (readable results). Use a fresh output directory each time;
existing artifacts are not overwritten. Exit 0 = completed, 2 = partial/empty,
1 = validation or file-access failure. An AWS-pending run intentionally exits 2.

## Search behavior

- Per-incident lookback: default 30 days, ending exclusively at incident start.
- IP prevalence searches either endpoint across the supplied dataset.
- Activity recurrence requires the same directed source, destination, protocol
  and source site. It is not a behavioral/anomaly comparison.
- Country/company and optional domain/ASN/registered-organization searches are
  separate exact attribute matches, not evidence of the same activity.
- A negative answer requires complete declared history for the requested interval,
  supported fields and valid records. Otherwise the answer is unknown/unsupported.
- Original IDs, references, supplied labels, context status, zero/null values and
  extraction errors are preserved. Matching does not execute triage suggestions.

V3 omits the full domain/registration inventory. This consumer does not change or
relabel the producer schema. Supplemental context can explicitly provide those
attributes until a separately approved producer contract exposes them.

See [HISTORICAL_SEARCH.md](HISTORICAL_SEARCH.md) for exact schemas, matching rules,
limits and the AWS data-team checklist. [DESIGN.md](DESIGN.md) retains the original
broader enrichment proposal and is superseded for this historical-search build.

## Next integration milestone

Before packaging the AMS receiver after core changes:

```sh
python3 prepare_pod.py
python3 -m unittest discover -s tests -v
python3 prepare_pod.py --check
```

The implemented sequence is **Alert Triage → Enrichment → Recommendation**,
orchestrated by Triage's five stages. This receiver does not call other agents.
Downstream Donovan discovery tags are not required.

Get a redacted export/sample plus the data team's schema, partition layout,
coverage/watermarks, AWS region and IAM role requirements. Then implement the
adapter and test it against a limited authorized dataset. Partitioned Parquet
queried through Athena is a candidate architecture; it has not been selected or
implemented. S3 bucket availability alone is not enough to determine query logic.
