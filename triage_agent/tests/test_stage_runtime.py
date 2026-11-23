"""Stage-tool runtime-state regression; no network, storage or inference."""
import importlib.util
import json
from pathlib import Path
import sys
from types import SimpleNamespace
import unittest
from unittest.mock import AsyncMock, patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "plugins"))
HAS_KIT = importlib.util.find_spec("spark_agent_kit") is not None


@unittest.skipUnless(HAS_KIT, "Agent Kit required")
class StageRuntimeTests(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        from alert_triage import stages
        from alert_triage.contracts import TriageState
        from alert_triage.export import build_indicator_export
        from alert_triage.structured_handoff import prepare_handoff
        from alert_triage.triage import analyze, ExtractionOnlyClient
        from langchain_core.messages import HumanMessage, ToolMessage

        self.stages, self.State = stages, TriageState
        self.Human, self.Tool = HumanMessage, ToolMessage
        raw = (ROOT / "tests/fixtures/lux_staging_2026_11_13.json").read_text()
        self.prepared = prepare_handoff(build_indicator_export(await analyze(raw, ExtractionOnlyClient())))

    def message(self, name, value, **kwargs):
        return self.Tool(name=name, content=json.dumps(value), tool_call_id="test-" + name, **kwargs)

    async def execute(self, name, messages, typed):
        # Invoke the registered tool coroutine with the actual application state
        # model, forcing the branch the dict-only mocked graph did not cover.
        state = self.State(messages=messages) if typed else {"messages": messages}
        # An empty client allows construction but has no read/write methods.
        with patch("spark_agent_kit.SGPResourceClient", return_value=SimpleNamespace()):
            tools = self.stages.make_stage_tools(ROOT)
        tool = next(tool for tool in tools if tool.name == name)
        content, artifact = await tool.coroutine(runtime=SimpleNamespace(state=state))
        return json.loads(content), artifact

    async def test_submit_preserves_prepared_payload_for_typed_and_dict_state(self):
        for typed in (False, True):
            with self.subTest(typed=typed):
                result = {"enrichment_handoff": self.prepared,
                          "run": {"event_receipt": {"finding_ids": ["current"]}}}
                submit = AsyncMock(return_value={"platform_status": "submitted"})
                with patch.object(self.stages, "submit", submit):
                    output, _ = await self.execute("submit_enrichment", [self.Human(content="current"),
                        self.message("run_triage", result)], typed)
                submit.assert_awaited_once_with(self.prepared)
                self.assertEqual(output["platform_status"], "submitted")
                self.assertEqual(output["event_receipt"], result["run"]["event_receipt"])
                self.assertEqual(submit.call_args.args[0]["payload_sha256"], self.prepared["payload_sha256"])

    async def test_missing_failed_malformed_and_latest_turn_fail_closed(self):
        ready = self.message("run_triage", {"enrichment_handoff": self.prepared})
        cases = [[], [ready, self.Human(content="fresh")],
                 [self.message("run_triage", {"enrichment_handoff": self.prepared}, status="error")],
                 [self.Tool(name="run_triage", content="not JSON", tool_call_id="bad")],
                 [ready, self.message("run_triage", {"error": "newer failure"})]]
        for typed in (False, True):
            for messages in cases:
                with self.subTest(typed=typed, messages=len(messages)):
                    submit = AsyncMock(side_effect=AssertionError("unexpected submission"))
                    with patch.object(self.stages, "submit", submit):
                        output, artifact = await self.execute("submit_enrichment", messages, typed)
                    submit.assert_not_awaited()
                    self.assertEqual(output["error"], "structured_handoff_unavailable")
                    self.assertEqual(artifact["stage_exports"], [])

    async def test_collection_and_recommendation_preserve_current_stage_results(self):
        from alert_triage import demo
        ticket = {"invocation_id": "inv-current", "thread_id": "thread-current"}
        child = {"platform_status": "completed", "structured_result": {"status": "ready"}}
        for typed in (False, True):
            with self.subTest(typed=typed):
                collect = AsyncMock(return_value=dict(child))
                with patch.object(self.stages, "collect", collect):
                    await self.execute("collect_enrichment", [self.message("submit_enrichment", ticket)], typed)
                collect.assert_awaited_once_with(ticket)

                async def recommend(value, store, invoke):
                    self.assertEqual(value, child)
                    return await invoke(self.prepared)

                submit = AsyncMock(return_value=dict(ticket))
                with patch.object(demo, "recommend_from_enrichment", recommend), \
                     patch.object(self.stages, "submit", submit):
                    output, _ = await self.execute("submit_recommendation",
                        [self.message("collect_enrichment", child)], typed)
                submit.assert_awaited_once_with(self.prepared, recommendation=True)
                self.assertEqual(output["invocation_id"], "inv-current")
