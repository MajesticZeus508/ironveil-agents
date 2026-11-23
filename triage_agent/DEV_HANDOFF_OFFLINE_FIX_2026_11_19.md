# Dev structured handoff — approved offline fix results

Date: 2026-11-19. Scope: offline phase A of
[the replay plan](DEV_LUX_REPLAY_PLAN_2026_11_19.md), approved by the operator.
**Release and hosted replay still require separate approval.**

## Reproduction and change

Added `tests/test_stage_runtime.py`, exercising registered stage-tool coroutines
with both actual `TriageState` Pydantic state and dictionary state containing real
LangChain messages. Resource client construction is stubbed with an empty object;
submission/collection are mocks. No graph, model or managed service is invoked by
these targeted tests.

Before changing production source, the three tests ran with two failures, both
restricted to Pydantic state:

- Enrichment submission did not reach the mocked submit function despite a ready
  prepared handoff.
- Enrichment collection received `{}` instead of the current child ticket.

Dictionary state passed. The fail-closed cases passed. This reproduces the
suspected representation failure at the actual application stage-tool boundary.
The old hosted invocation did not expose its in-tool runtime state type; this
offline result is not a new hosted reproduction or deployed-bundle attestation.

The only production-source change is in
`plugins/alert_triage/stages.py`, its local `state(runtime)` helper:

```diff
-        return runtime.state if isinstance(runtime.state, dict) else runtime.state.model_dump()
+        # AgentState.get() preserves typed messages; model_dump() turns them into
+        # dictionaries that current_results() cannot inspect as ToolMessages.
+        return runtime.state
```

Both dict and Agent Kit 0.50.0 `AgentState` support `.get()`. Direct access retains
typed HumanMessage/ToolMessage values for the existing latest-turn result reader.
No serialized-message fallback or new caller-controlled state channel was added.
Schemas, payload hashes, receipts, receiver IDs, models, dependency pins, export
logic and retry policy are unchanged.

## Verification

Interpreter:
`/Applications/Slingshot.app/Contents/Resources/runtime/venv/bin/python`
(Python 3.13.14, spark-agent-kit 0.50.0, sling-agent 0.1.0, Pydantic 2.13.4,
LangChain 1.3.11). The local sling-agent version remains different from the
unchanged published pin 0.1.0.dev6; no dependency was installed or modified.

Targeted command from repository root:

```sh
"/Applications/Slingshot.app/Contents/Resources/runtime/venv/bin/python" -B -m unittest discover -s triage_agent/tests -p test_stage_runtime.py -v
```

After the fix: **3 passed, zero skips**. The targeted tests cover exact prepared
payload/hash forwarding once, event-receipt preservation, missing/error/malformed
results, the latest human-message boundary, newest repeated stage result,
collection ticket preservation and the Recommendation submission route.

Full Triage discovery (`test_*.py`): **94 passed, zero failures, zero skips**,
5.927 seconds. This includes both SDK/checkpointer workflow tests, actual receiver
processing with mocked transport/model/storage, intermediate-export-failure
independence, receipt tampering, freshness resets and no-retry controls. Tests
include imported downstream code; standalone downstream suites were not rerun.

The full suite ran with `socket.socket.connect` patched to raise on outbound
connections, `LITELLM_PROXY_BASE_URL=http://127.0.0.1:1`, and extraction-only mode.
LiteLLM attempted to refresh its public cost map; the guard blocked that connection
and it used its packaged fallback. No live inference, resource write or hosted
invocation occurred. The graph invocations inside these tests were local,
in-memory/checkpointer runs with external effects stubbed.

`git diff --check` passed. No fixtures, retained staging releases, published-source
snapshots or existing output evidence were edited. Existing untracked `icons/`,
`lux/` and `projects/` were left intact. No commit was created.

## Release review boundary

Ready for review of the minimal Dev entry fix. The deployed automatic chain is
still unverified/unfixed by this local work. Before an authorized release, recheck
Dev profile/tenant and exact current releases, preserve IronVeil names and explicit
SGP v8 policy attachment/pin, routes, metadata and LiteLLM injection. The existing
typed builder_publish call cannot carry external_access. Follow plan phase B;
do not silently publish with the policy omitted. Receivers need no release for
this fix. Hosted replay remains bounded by phase C and requires its own approval.
