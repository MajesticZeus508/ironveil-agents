# Dev typed-state handoff release 0.1.32

Verified 2026-11-21 UTC. The earlier 2026_11_19 filenames identify the preceding
diagnosis/plan; this release and acceptance occurred on November 21.

Operator authorized the publisher improvement, Dev publication and one bounded
synthetic end-to-end acceptance run. Staging remains outside this change.

## Publisher improvement

Implemented against writable `scaleapi/slingshot` checkout base
`124108c407261ebef9d584910bbce6e4409d8703` at:

`/var/folders/xd/9sp_z7ks5_g8lb484k2c5n9w0000gp/T/opencode/slingshot-builder-publish`

The builder manifest exposes `external_access`, `extra_routes`, injection and
metadata overrides. The AMS client forwards policy/route fields on create and
version publication, distinguishes omitted values from explicit empty lists or
objects, and respects false injection. Existing-agent publication reads its
published baseline before upload, retaining names, description, requested policies,
routes, environment settings, metadata and injection unless overridden. It does
not copy resolved/default policy rows into requested attachments and does not
return environment values. Missing baseline fails before upload.

**455 tests passed**: 405 client/plugin tests plus 50 adjacent publication/activity/
bundle tests. The initial test environment lacked subprocess dependency paths;
after resolving only the isolated environment, all tests passed. Ruff format and
`git diff --check` passed; the full Ruff lint run reports existing repository
violations and is not claimed clean.

Durable patch: `BUILDER_PUBLISH_EXTERNAL_ACCESS.patch` beside this document.
It uses zero-context hunks to avoid whitespace-only context in the retained
patch file. Apply to the recorded Slingshot base with
`git apply --unidiff-zero /path/to/BUILDER_PUBLISH_EXTERNAL_ACCESS.patch`.
The checkout changes are not committed or merged, and the installed Slingshot app
was not overwritten/restarted. The tested checkout implementation was used
directly by the local operator release helper. Shipping the permanent builder
change to all installed Slingshot users still requires upstream integration and a
Slingshot release; publishing an IronVeil pod does not update the host builder.

## Dev publication

Fresh profile/tenant validation: `scalegov-dev`, `69dfa4b844ff488d98b2674f`.
Published only the changed entry source:

- Existing name: **IronVeil Investigation — Start Here**.
- Agent: `7f244b84-ff27-43b0-a629-99a76791373a`.
- New version: **0.1.32**, published lifecycle.
- Bundle: `a3b5ed91-890d-4feb-9d18-c04ba683ce7f`.
- Deployment: `4e15c86a-c082-4fc7-a308-8f08d120227d`.
- Explicit `platform-sgp-runtime-http-v8`, revision 1, same digest
  `sha256:e009dfc274fe4fa535f77bcc4b9a5935c8837f2d76dafd2653920c271c2c158f`.
- Existing name, description, six extra routes, metadata and LiteLLM injection
  retained through the patched publisher. No endpoint or credential override.
- Platform-selected default bound-authz policy is now v10, compared with v8 on
  the older release; this was resolved by the platform, not requested/copied by
  the publisher. SGP v8 remains explicitly pinned unchanged.

The source upload and publication were each submitted once. Evidence and exact
activation state: `DEV_HANDOFF_RELEASE_0_1_32.json`. Local Semgrep was unavailable;
package readiness is not an independent final-image security attestation.
Receivers remain 0.1.6 / 0.1.10; no receiver source changed or redundant publish.

## Acceptance

Performed one bounded LUX-form replay using unchanged
`DEV_LUX_INPUT_2026_11_18.json`. The acceptance helper refuses an existing run
record, captures IDs before read-only waiting, checks both structured receipts,
two child versions, 1/1 analysis and five confirmed exports with raw-byte readback.
Exact outcome is recorded in `DEV_HANDOFF_ACCEPTANCE_0_1_32.json`.

### Result: passed

0.1.32 became **active/latest**, with explicit SGP v8 revision/digest, config hash,
routes, metadata and injection confirmed by exact-version readback. Automatic
structured orchestration completed without `structured_handoff_unavailable`.

- Parent: `inv_b2a25455-24ed-4603-a7f4-51e96e41a243`.
- Thread: `0dec029c-38cb-4e08-a925-8e2f7025e35a`.
- Actual entry version 0.1.32; platform completed.
- Created `2026-11-21T15:12:53.371185Z`, started `15:13:05.691404Z`,
  completed `15:14:00.486042Z` (67.115s from creation, 54.795s after start).
- Automatic Enrichment 0.1.6: `inv_475cbb22-e853-4887-9d67-ad9395cca847`.
- Automatic Recommendations 0.1.10: `inv_bbd565ca-8e47-4b03-975e-a395e0788bd9`.
- One accepted finding, one incident, seven observations; zero input errors.
- Both six-field structured receipts verified, null file IDs. Triage canonical
  digest `cf4081b27bca2a47fe86c7aaecc6a646a4082c6952ac46ab3e60b0036efca9d8`;
  full enrichment digest `dd734e05d19cb84f2508738d37e843f0c3c5918dd2f8e3842aa5ab035cfed930`.
- All five stages returned without errors; exactly one submission per child.
- Recommendation **1/1 completed, zero failed**. Application remains partial,
  AWS history `not_configured`, unknown/null identity retained, human review,
  `actions_executed=[]`; Triage narrative remains deferred.

| Export | Confirmed ID | Raw bytes |
|---|---|---:|
| extracted_indicators.json | `3c637174-bab0-48d7-9da4-852c76b29675` | 5,701 |
| enrichment_results.json | `8e2f34b4-d83c-4fe7-8f2e-8ab3a1d0c5e3` | 22,497 |
| enrichment_report.md | `3e31ec99-d321-4e48-a3f6-a9308508d78f` | 6,627 |
| recommendation_results.json | `85e4a584-0fd4-4915-9243-4a361175bca2` | 30,007 |
| recommendation_report.md | `0be6a142-70f3-4595-8cc0-05f450431ff7` | 5,470 |

All five exports were created with matching action-scoped attachments and HTTP
200 metadata reads. Content was downloaded as raw bytes; independent SHA-256
was computed and matched export digests where supplied. Exact hashes are in the
acceptance JSON. No managed write/submission retry, resume, file-mode fallback,
Events-rule mutation, UI test, production claim or staging operation. One run is
functional acceptance, not a reliability SLA or semantic certification.
