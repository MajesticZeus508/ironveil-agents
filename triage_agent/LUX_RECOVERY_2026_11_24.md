# Dev LUX recovery — 2026-11-24 UTC

Operator authorized rule correction and reconciliation/replay, and confirmed all
alerts are approved synthetic data, including payloads labeled `swoop/valhalla`.
Payload labels and values were preserved, not rewritten. Source code, deployed
versions, security policies and vulnerability controls were not changed.

## Rule corrected

Tenant: `69dfa4b844ff488d98b2674f` (ScaleGov Dev).
Source: `bcda64b2-90c8-496c-8813-f6caf987cea5`.
Rule: `16717cb8-eb6f-496a-99df-d1ac17805cbd` (`IronVeil_LUX_Alerts`).

At `2026-11-24T16:57:21.742356Z`, patched only `action_config` and
verified by GET. Rule remains enabled, targeting entry
`7f244b84-ff27-43b0-a629-99a76791373a`:

```json
{"agent":"7f244b84-ff27-43b0-a629-99a76791373a","input":{"task":{"intent":"dispatch","payload":{"parts":[{"type":"form","slot":"lux_event","params":{"event":"{{event}}"}}]}}}}
```

Previously this was a text part: `Process this event: {{event}}`.
The Events source implementation `internal/actions/mcpx_agent.go` was read:
whole-value interpolation preserves the event object type. The first replay's
stored agent input independently confirmed the object arrived intact.

## Reconciliation

Before replay, Events held 104 unique findings: 47 older simulated findings,
10 subsequent alerts with failed dispatch, and 47 newly arrived simulated findings.
Every one of the 10 failed actions reported `VERSION_NOT_READY`, one attempt,
no thread. Earlier and newly arrived text-mode examples returned `missing_upload`
at `run_triage`; Events/platform `completed` did not mean analysis succeeded.

Read-only local validation using the existing `triage.validate_finding` accepted
three `protocol_mix` findings and rejected 101 findings:

| Detector | Count | First validation rejection |
|---|---:|---|
| net_new_device | 74 | unsupported entity |
| net_new_device_burst | 13 | unsupported detector/measure combination |
| net_device_moved | 6 | unsupported entity |
| net_unassigned_device | 6 | unsupported entity |
| icd_invalid_record | 2 | unsupported entity |

Local validation is not a byte-for-byte verification of the deployed bundle.
Four actual structured inventory replays below independently confirmed the
deployed detector rejection. No unsupported fields were coerced or filled in.

## Replay ledger

Each POST went through Events with the exact saved payload and idempotency key
`ironveil-structured-replay-v1:<original-event-id>`. No original event was
overwritten, and no automatic submission retry was used.

| Original event | Replay event | Observed result |
|---|---|---|
| `23aa3e1f-fe6d-49e6-b169-f6fd79f911c8` | `40d95626-82e2-4fae-bf1e-b79c46cd0803` | Full five-stage chain; 1/1 Recommendation analysis; five confirmed exports |
| `7a482817-46ec-43c4-af86-4b5ad1c180a5` | `0442647d-ee25-4b2f-9336-b8eb066ee9a2` | Triage rejected detector/measure; no child or file |
| `be57dbba-020c-4d92-8d90-b5983eca5f17` | `e3e70446-b987-49cc-930b-c0be17182e3b` | Triage rejected detector/measure; no child or file |
| `e22fd2d2-7711-4d6d-849b-8bf6743cd230` | `e73d80e2-5e23-4972-b960-59bdbbe8abc5` | Triage rejected detector/measure; no child or file |
| `3dad5332-3f2e-45e8-9bae-e42bfe731c81` | `b5c328fc-4a10-43bb-980a-0891cc43d5f4` | Triage rejected detector/measure; no child or file |
| `49879e49-cf2e-45ee-8e7d-ee0dd1150071` | `414e8fc7-c0bb-4e49-8744-5b623a32c242` | VERSION_NOT_READY at 17:00:58Z; no thread |
| `672df582-d647-4b89-af6a-edb2ec7b1dec` | `fe90db0c-cbe3-4e87-bb4b-26e772108b51` | VERSION_NOT_READY at 17:00:59Z; no thread |

Stopped recovery after the last two dispatch failures. Status readback then showed
entry 0.1.38, Enrichment 0.1.7 and Recommendations 0.1.12 all inactive, none latest.
They had been active earlier in this session. Cause of renewed inactivity was not
established; no security clearance, bypass or reactivation is claimed.

## Successful chain evidence

- Entry invocation: `inv_bed1cbdd-4ff6-4f68-8bcc-d06710bce89e` (0.1.38).
- Entry thread: `e468d8cc-3314-4568-a103-2f22428e2d28`.
- Enrichment invocation: `inv_223dc567-b5b3-42f1-aea1-d69fafba6050`.
- Recommendation invocation: `inv_e25d5a63-ef80-4cb1-be5f-0609f2bfbc4e`.
- Stored entry output confirmed both structured receipts and 1 completed,
  0 failed Recommendation analyses; application remains partial, history not configured.
- File IDs confirmed in stage results and file blocks:
  - extracted_indicators.json: `1a535039-298d-4723-87b8-d972ec94292b`
  - enrichment_results.json: `3dde17bc-45ec-4565-b1dc-be357c2dc259`
  - enrichment_report.md: `e7b656ce-b197-4c2f-9bee-3199ee79eb27`
  - recommendation_results.json: `ee0480c0-8157-4724-8b54-a4e79a253143`
  - recommendation_report.md: `1640fe8e-5dbb-4597-a15b-5e367ceb950f`

No independent file metadata/raw-byte readback was performed in this recovery.
The successful payload's source lacks `/simulated`, so derived output labels it
`synthetic: false` despite operator confirmation. This marking mismatch is open;
do not present those reports as operational incidents or alter original provenance.

## Remaining work

Resolve renewed deployment inactivity with platform/security owners before further
replay. Explicitly design support for inventory/device/message-type findings and
their null fields before changing schemas or downstream handoffs. Reconcile this
ledger and any new Events deliveries before deliberate replay; a new idempotency
key is not permission to duplicate uncertain work. The corrected enabled rule
does not itself fix unsupported finding types or inactive deployments.
