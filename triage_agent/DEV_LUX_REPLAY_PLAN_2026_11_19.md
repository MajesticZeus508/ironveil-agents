# Dev structured-handoff diagnosis and bounded LUX replay plan

Status: **OFFLINE PHASE COMPLETE; DEV RELEASE AND BOUNDED REPLAY AUTHORIZED**.
The initial read-only diagnosis below was followed by the separately approved
offline regression/minimal fix. See [offline results](DEV_HANDOFF_OFFLINE_FIX_2026_11_19.md).
The operator subsequently authorized the permanent publisher improvement, Dev
publication and end-to-end test. Current release/run evidence is in
`DEV_HANDOFF_RELEASE_0_1_32.md` and its linked JSON records. The original diagnosis
below describes its own earlier checkpoint, not the latest deployment/test state.

## Verified environment and release baseline

Fresh `builder_env` and all API reads report profile `scalegov-dev`, tenant
`69dfa4b844ff488d98b2674f`. Spark (`mcpx-dev`), SGP (`sgp-api-dev`) and LiteLLM
forwards are up. Fresh status and exact-version GETs confirm:

| Existing IronVeil agent | ID | Published active/latest |
|---|---|---|
| IronVeil Investigation — Start Here | `7f244b84-ff27-43b0-a629-99a76791373a` | 0.1.31 |
| IronVeil Historical Enrichment | `e8dc7ffc-c6d5-4920-9c12-a25e797835d8` | 0.1.6 |
| IronVeil Recommendations | `2cf86942-3a14-40e4-95e5-4a90e752b259` | 0.1.10 |

All three exact-version reads retain requested
`external_access: ["platform-sgp-runtime-http-v8"]`, revision 1, digest
`sha256:e009dfc274fe4fa535f77bcc4b9a5935c8837f2d76dafd2653920c271c2c158f`.
Source bundle IDs match the Dev release ledger. Existing routes and LiteLLM
injection remain present. No settings were changed. Staging was neither accessed
nor freshly verified; retain its separate releases and configuration.

## Diagnosis before replay

Fresh GETs of existing invocation `inv_eedbfd35-2ec2-4369-a249-c8777871fb20`
and its output confirm actual Triage 0.1.31, completed platform status, and:

1. `run_triage` returned one accepted finding, one group, seven observations,
   zero input errors and `enrichment_handoff.status=ready`. The canonical handoff
   hash is `cf4081b27bca2a47fe86c7aaecc6a646a4082c6952ac46ab3e60b0036efca9d8`.
2. Its export was created with a matching action-scoped FileBlock, file ID
   `0eb654aa-37a1-4861-97be-80b056d48b4e`.
3. `submit_enrichment` returned `structured_handoff_unavailable`, elapsed 0.0,
   retry policy `no_submission_retry`. No child ticket appears.
4. Local `plugins/alert_triage/stages.py:270–272` returns that specific error
   before calling `submit()` when the prior prepared handoff cannot be found ready.
   This is not the SGP write failure, receiver validation, model failure or egress
   timeout path. Generic prose about a possibly running child proves no submission.

**Leading root cause: message-object serialization at the stage-state boundary.**
`stages.py:256–257` returns dict state unchanged, but calls `model_dump()` on
non-dict state. `current_results()` at lines 30–46 then exclusively uses
`getattr(message, "type"/"name"/"status")` and `message.content`. Serialized
message dictionaries are silently ignored. In contrast, routing middleware
`file_first.py:69` reads `request.state["messages"]` directly. This explains how
routing sees a ready result and schedules submission while the tool loses it.

A no-network, no-write pure-function check against the existing `current_results`
confirmed identical message data yields a ready result as an object, but `{}` as
a dictionary. This check did not invoke any graph or model. Agent Kit v0.50.0
source `src/spark_agent_kit/state/base.py` confirms `AgentState` is a Pydantic
BaseModel and its `get`/`__getitem__` return field values directly. Its maintained
[state documentation](https://scaleapi.github.io/spark-agent-kit/concepts/state/)
(0.50.0) says: “ChatAgentState extends it with a messages channel.”

Confidence: the representation bug is demonstrated locally and fits the hosted
symptom. The precise in-tool runtime state type was not captured in the old output;
this is not a claim of fresh byte-for-byte deployed bundle verification or a
completed hosted root-cause reproduction. No dependency internals were patched.
The existing unit test uses attribute-bearing SimpleNamespace messages; the
checkpointed chain test is mocked and does not explicitly force the Pydantic
runtime-state conversion branch. Prior green tests do not exclude this defect.

## Proposed gated work — not yet executed

### A. Offline regression and minimal-fix gate

After approval, add a targeted regression at the actual stage-tool boundary with
Pydantic runtime state as well as dict state containing real message objects.
Prove the current failure before changing production source. Stub storage,
transport and model; reject unexpected network traffic. Verify the exact prepared
object/hash reaches submission once, without an intermediate file read.

Proposed minimal fix: preserve typed messages when accessing Pydantic state,
rather than recursively serializing the whole state. Do not change schemas,
receipts, dependency pins, models, receiver IDs or submission/write retry policy.
Test missing/error/malformed results, latest-human-message isolation, repeated
stage names, fresh dispatch channel resets and both downstream submissions.
Retain fail-closed behavior; never accept caller-provided stage state as trusted.
Run the SDK/checkpointer structured-chain regressions with all external effects
stubbed, including export-failure independence and tampered-receipt rejection.

### B. Release gate — separate explicit authorization

Do not replay 0.1.31 expecting a repair. If offline evidence validates the fix,
present its diff/test results and obtain release authorization before publishing
any new Dev version. Preserve the existing agent ID/name and explicitly carry
SGP v8, existing extra routes, LiteLLM injection and metadata. A default typed
builder_publish call cannot carry external_access and must not silently drop it.
Do not republish receivers absent a demonstrated receiver defect. Read back the
exact version/policy and confirm active/latest before a separately approved run.

### C. One bounded synthetic replay — separate explicit authorization

- Replay the unchanged `DEV_LUX_INPUT_2026_11_18.json` LUX form once through the
  Dev entry point, in a **fresh thread**, with a new invocation/correlation record.
  Preserve finding ID, unknown/null identity, opaque labels, source, timestamps
  and all seven evidence rows. Do not overwrite the fixture or reuse/resume the
  old thread. Record the original finding ID separately from delivery IDs.
- This is an AMS API replay of a LUX-shaped finding, not a Spark Events ingest,
  rule activation, browser test or claim of live LUX delivery. No Events mutations.
- Budget: one entry submission, at most one automatic Enrichment and one automatic
  Recommendation submission, at most five managed-export write attempts total
  (1 + 2 + 2), at most one Recommendation incident model call; no Triage inference,
  live history, external intelligence or response actions. Serial execution only.
- No automatic/manual write or submission retries, no direct-receiver fallback,
  no file-mode downgrade, no second replay, fork or resume under this approval.
- Preserve existing 40s submission observation, 90s Enrichment collection, 720s
  Recommendation collection, 30s HTTP and 2s poll bounds with the existing
  bounded transient GET retries. Operator observation cap: 20 minutes. On cap,
  stop observing/report uncertainty; do not assume cancellation or resubmit.
- Capture parent/child invocation and thread IDs, actual versions, timestamps,
  stage outcomes, counts, both six-field structured receipts, canonical hashes,
  complete structured-result verification and action-scoped attachment matches.
  Poll only GET status/output of acknowledged IDs. Any ambiguous submission or
  write stops further operator mutation and requires read-only reconciliation.
- Independently GET metadata and permitted content for the five newly confirmed
  files only. Distinguish semantic decoded readback from an independently computed
  exact-byte hash. Never infer upload status codes from later successful GETs.

## Acceptance and stop conditions

Pass orchestration only if all five stages complete, both receipts are structured
with null file IDs and verified canonical hashes, exactly two child submissions
are evidenced, 1/1 Recommendation analysis completes and all five distinct exports
have created statuses plus matching FileBlocks and readable metadata/content.
Preserve synthetic/unknown identity, AWS `not_configured`, Triage
`narrative_deferred`, application partial status, human review and
`actions_executed=[]`. Do not relabel platform completion as a complete investigation
or claim semantic certification, live Events integration or UI download acceptance.

Stop on profile/tenant/version/policy drift, missing/mismatched handoff, integrity
failure, unexpected child/target/write count, uncertain submission/write, model or
storage failure. Preserve confirmed attachments and evidence; no retries or
workarounds. Escalate any still-unexplained runtime-state discrepancy with the
existing IDs and exact sanitized failure. Further cases require another approval.

Offline regression/minimal-fix work was approved and completed. The operator
subsequently authorized Dev publication and the single bounded replay. Staging
access and replay of earlier uncertain writes remain outside this authorization.
