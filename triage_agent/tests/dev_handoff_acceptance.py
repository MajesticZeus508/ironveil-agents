"""One approved Dev synthetic chain, then read-only receipt/file verification."""
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "plugins"))
AGENT = "7f244b84-ff27-43b0-a629-99a76791373a"
TENANT = "69dfa4b844ff488d98b2674f"
TARGETS = [(AGENT, "0.1.32"), ("e8dc7ffc-c6d5-4920-9c12-a25e797835d8", "0.1.6"),
           ("2cf86942-3a14-40e4-95e5-4a90e752b259", "0.1.10")]
PATH = ROOT / "DEV_HANDOFF_ACCEPTANCE_0_1_32.json"


def results(output):
    return {m["name"]: json.loads(m["content"]) for m in output["messages"] if m["type"] == "tool"}


def main():
    from sling.ams import Client, profile, selection
    from sling.config import load
    from sling.settings.secrets import load_into_env
    from alert_triage.structured_handoff import verify_structured_receipt

    if PATH.exists():
        raise RuntimeError("Existing test record: read-only reconciliation only; do not resubmit")
    load_into_env()
    cfg = load(workdir=ROOT.parent)
    assert selection.active_profile(cfg) == "scalegov-dev"
    assert selection.tenant_for(cfg, "scalegov-dev").id == TENANT
    record = {"profile": "scalegov-dev", "tenant_id": TENANT, "status": "preflight"}

    def save():
        PATH.write_text(json.dumps(record, indent=2) + "\n")

    with Client(profile("scalegov-dev", cfg.ams.profiles), TENANT) as client:
        for agent, version in TARGETS:
            v = client.version(agent, version)
            assert v["is_latest"] and v["deployment_status"]["type"] == "active"
            assert v["external_access"] == ["platform-sgp-runtime-http-v8"]
            assert any(p["name"] == "platform-sgp-runtime-http-v8" and p["revision"] == 1
                       and p["digest"] == "sha256:e009dfc274fe4fa535f77bcc4b9a5935c8837f2d76dafd2653920c271c2c158f"
                       for p in v["outbound_policy_pins"])
        value = json.loads((ROOT / "DEV_LUX_INPUT_2026_11_18.json").read_bytes())
        record["status"] = "submission_uncertain"
        save()
        started = client.invoke(AGENT, input=value, contract="harness", version_type="published")
        record.update(started=started, status="submitted")
        save()
        print(json.dumps(started), flush=True)
        terminal = client.await_invocation(started["invocation_id"], timeout=1200,
                                          on_state=lambda s: print(s, flush=True))
        record["terminal"] = {k: terminal.get(k) for k in ("status", "agent_version", "created_at", "started_at", "completed_at", "failure_code")}
        record["status"] = terminal["status"]
        save()
        assert terminal["status"] == "completed"
        output = client.invocation_output(started["invocation_id"])
        record["output"] = output
        save()
        stages = results(output)
        assert len(stages) == 5 and not any(s.get("error") for s in stages.values())
        assert terminal["agent_version"] == "0.1.32"
        assert stages["run_triage"]["run"]["accepted_findings"] == 1
        assert stages["run_triage"]["run"]["incident_groups"] == 1
        exports = [stages["run_triage"]["indicator_export"]]
        record["children"] = []
        for index, prefix in enumerate(("enrichment", "recommendation"), 1):
            ticket = stages["submit_" + prefix]
            collected = stages["collect_" + prefix]
            assert ticket["attempts"] == 1 and ticket["agent_id"] == TARGETS[index][0]
            assert collected["platform_status"] == "completed"
            verify_structured_receipt(collected["handoff_receipt"], ticket, recommendation=prefix == "recommendation")
            child = client.request("GET", "spark", "/v1/invocations/" + ticket["invocation_id"])["body"]
            assert child["agent_version"] == TARGETS[index][1] and child["status"] == "completed"
            record["children"].append({k: child.get(k) for k in ("id", "thread_id", "agent_id", "agent_version", "status", "created_at", "completed_at")})
            exports.extend(collected["exports"])
        assert stages["collect_recommendation"]["counts"]["completed"] == 1
        assert stages["collect_recommendation"]["counts"]["failed"] == 0
        assert len(exports) == 5 and len({e["file_id"] for e in exports}) == 5
        blocks = {b["file_id"] for e in output["render_events"] if e["type"] == "OutcomeEvent"
                  for b in e["payload"]["blocks"] if b["type"] == "file"}
        record["readback"] = []
        for export in exports:
            assert export["status"] == "created" and export["file_id"] in blocks
            meta = client.request("GET", "files", "/v5/files/" + export["file_id"])
            raw = client.download_source(export["file_id"])
            assert meta["status"] == 200 and raw
            digest = hashlib.sha256(raw).hexdigest()
            if export.get("sha256"):
                assert digest == export["sha256"]
            record["readback"].append({"file_id": export["file_id"], "filename": export["filename"],
                "bytes": len(raw), "sha256": digest, "metadata_http_status": meta["status"]})
            if export["filename"] == "recommendation_results.json":
                report = json.loads(raw)
                assert report["actions_executed"] == [] and report["run"]["status"] == "partial"
                assert report["upstream"]["history_source"]["status"] == "not_configured"
                assert report["incidents"][0]["entity"] == value["task"]["payload"]["parts"][0]["params"]["event"]["entity"]
        record["status"] = "acceptance_passed"
        save()
        print(json.dumps({"status": record["status"], "files": record["readback"], "children": record["children"]}, indent=2))


if __name__ == "__main__":
    main()
