# Dev automatic-chain recheck — 2026-11-22

Operator requested one fresh synthetic end-to-end verification after reconnecting.
`builder_env` ready=true, profile `scalegov-dev`, tenant
`69dfa4b844ff488d98b2674f`; Spark, SGP and LiteLLM forwards up.
All three status reads confirmed active/latest: entry 0.1.32, Enrichment 0.1.6,
Recommendations 0.1.10.

Submitted the unchanged `DEV_LUX_INPUT_2026_11_18.json` form once through the
published entry point in a fresh thread. No retries, resumes, publishes or staging
requests.

- Invocation: `inv_9b7c63f5-2920-4426-8b09-00a5a6717d58`
- Thread: `615c0b7b-1a01-43fe-bd66-aba4c3bc69d5`
- Actual entry version: 0.1.32
- Created: `2026-11-22T16:08:44.269612Z`
- Started: `2026-11-22T16:08:56.962545Z`

Initial 45-second observation: running. Subsequent observation uses only GETs of
this existing invocation and its outputs; do not re-invoke to poll.

## Result: automatic-chain functional check passed

Parent completed `2026-11-22T16:09:37.324864Z` (53.055s from creation).
Both automatic children independently confirmed completed:

- Enrichment 0.1.6: `inv_2b1ba997-d55c-49a2-888e-00ad812b2735`, thread
  `21f6d61b-23ba-45fb-b540-0122650eb640`.
- Recommendations 0.1.10: `inv_b9f6d017-2d9c-426c-9eb5-0e20b7f89ad0`, thread
  `fef5dfed-6077-43af-8274-4bd77907608a`.

All five stage outcomes returned without error; each child submission reports
attempts=1. Both structured six-field receipts match submission descriptors,
with null file IDs. Triage payload digest:
`cf4081b27bca2a47fe86c7aaecc6a646a4082c6952ac46ab3e60b0036efca9d8`;
enrichment payload digest:
`9d81db2b2c7999dd0dd100ee8e6add6ae69230f2c2b61791bacf67a1762230d9`.
Recommendation reports 1/1 completed, zero failed; export_status=completed,
export_diagnostics empty. Collection transient retries=0 for both children.

Five created exports have matching action-scoped FileBlocks and independent
HTTP 200 SGP metadata reads:

| Export | File ID | Bytes |
|---|---|---:|
| extracted_indicators.json | `bcfa1ff1-67f4-448a-ad45-311c0aa0d4ed` | 5701 |
| enrichment_results.json | `e05d6f7f-c573-44eb-93d9-aedea2caf8fe` | 22497 |
| enrichment_report.md | `c8c5cf30-bbf5-4aac-882d-d8872e3fac1f` | 6627 |
| recommendation_results.json | `a47d1592-1064-4878-be7c-f0ea4838e4fc` | 29961 |
| recommendation_report.md | `092bdc13-d4e7-4a9e-a23a-60f303d3837b` | 5432 |

Recommendation Markdown content GET also returned HTTP 200; it discloses synthetic
data, unresolved identity, unknown measure semantics, unavailable history,
partial status, human review and no executed actions. This recheck did not
independently recompute raw-file hashes or download all five contents. It is an
API functional test, not a browser/UI test, reliability SLA or semantic certification.
AWS history remains unconfigured (23 criteria not_configured, no historical
searches). No configuration/source changes or staging access.
