"""One operator-approved Dev release using the patched publisher checkout.

Run with the checkout's isolated Python. No automatic additive-operation retries.
Never imports agent code or invokes the deployed workflow.
"""
import hashlib
import importlib.util
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
AGENT = "7f244b84-ff27-43b0-a629-99a76791373a"
TENANT = "69dfa4b844ff488d98b2674f"
VERSION = "0.1.32"
POLICY = "platform-sgp-runtime-http-v8"
PIN = "sha256:e009dfc274fe4fa535f77bcc4b9a5935c8837f2d76dafd2653920c271c2c158f"
EVIDENCE = ROOT / "triage_agent/DEV_HANDOFF_RELEASE_0_1_32.json"


def main():
    from sling.ams import Client, profile, selection
    from sling.config import load
    from sling.plugins.loader import ToolContext
    from sling.settings.secrets import load_into_env

    if EVIDENCE.exists():
        raise RuntimeError("Existing evidence: reconcile the recorded release; do not resubmit")
    checkout = Path(sys.argv[1]).resolve()
    spec = importlib.util.spec_from_file_location("reviewed_dev_publisher", checkout / "plugins/ams/plugin.py")
    publisher = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(publisher)
    load_into_env()
    cfg = load(workdir=ROOT)
    selected = selection.active_profile(cfg)
    tenant = selection.tenant_for(cfg, selected)
    assert selected == "scalegov-dev" and tenant.id == TENANT
    record = {"profile": selected, "tenant_id": TENANT, "agent_id": AGENT,
              "version": VERSION, "publisher_checkout": str(checkout), "status": "prepared"}

    def save():
        EVIDENCE.write_text(json.dumps(record, indent=2) + "\n")

    class RecordedClient(Client):
        def upload_source(self, archive, **kwargs):
            record.update(status="upload_uncertain", archive_sha256=hashlib.sha256(archive).hexdigest())
            save()
            file_id = super().upload_source(archive, **kwargs)
            record.update(status="uploaded", file_id=file_id)
            save()
            return file_id

        def publish_version(self, agent_id, **kwargs):
            assert agent_id == AGENT and kwargs["external_access"] == [POLICY]
            assert kwargs["display_name"] == "IronVeil Investigation — Start Here"
            record.update(status="publish_uncertain")
            save()
            result = super().publish_version(agent_id, **kwargs)
            record.update(status="publication_accepted", response={k: result.get(k) for k in
                ("agent_id", "id", "version", "deployment_id")})
            save()
            return result

    resolved = profile(selected, cfg.ams.profiles)
    with Client(resolved, TENANT) as client:
        baseline = client.version(AGENT, "0.1.31")
        assert baseline["is_latest"] and baseline["external_access"] == [POLICY]
        assert any(p["name"] == POLICY and p["revision"] == 1 and p["digest"] == PIN
                   for p in baseline["outbound_policy_pins"])
        assert not any(v["version"] == VERSION for v in client.versions(AGENT))
        record["previous_source"] = baseline["source_code"]["filename"]
        record["previous_version"] = "0.1.31"
    publisher._ready_client = lambda ctx: RecordedClient(resolved, TENANT)
    ctx = ToolContext(plugin="ams", workdir=ROOT)
    result = publisher.run_publish({"name": str(ROOT / "triage_agent/plugins/alert_triage"),
        "agent_id": AGENT, "version": VERSION, "external_access": [POLICY]}, ctx)
    record["result"] = result
    save()
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
