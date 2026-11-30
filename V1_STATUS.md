# IronVeil V1 closeout — 2026-11-30

**Version 1 complete pending the LUX permission fix and final acceptance tests.**
This is the project milestone for the bounded synthetic network-investigation
workflow. Deployed agents retain their existing 0.1.x versions. Final LUX
acceptance remains open; this milestone does not attest production readiness.

## Delivered scope

- One entry point orchestrates deterministic Triage, Historical Enrichment and
  Recommendations in five checkpoint-sized stages.
- Both internal handoffs use validated, canonical-hashed structured objects.
  Analyst exports are independent of those handoffs: Triage JSON, Enrichment
  JSON/Markdown and Recommendation JSON/Markdown.
- Recommendation analysis provides grounded hypotheses and human next checks.
  The Dev entry also includes the compact findings/actions dashboard; browser
  rendering and interaction acceptance remain pending.
- Explicit LUX object-form ingestion and the Events rule mapping are implemented.
  Supported traffic detectors: `fanout`, `protocol_mix`, `egress_volume`,
  `geo_spread`, `company_spread`, `fan_in`, and `site_volume`.

## Last recorded deployment and test evidence

ScaleGov Dev, profile `scalegov-dev`, tenant `69dfa4b844ff488d98b2674f`.
Versions below were active/latest at the Nov 25 checkpoint; no live platform
recheck was performed for this closeout.

| Agent | ID | Version | Retained source bundle |
|---|---|---|---|
| Investigation — Start Here | `7f244b84-ff27-43b0-a629-99a76791373a` | 0.1.39 | `a76e02f4-82ed-4144-8841-7c72f6a8eb28` |
| Historical Enrichment | `e8dc7ffc-c6d5-4920-9c12-a25e797835d8` | 0.1.8 | `ac7f2558-6581-408b-86e0-bf5f9fb1be55` |
| Recommendations | `2cf86942-3a14-40e4-95e5-4a90e752b259` | 0.1.13 | `2b34dedb-4ea4-42a2-8fdd-4e4589581013` |

- Nov 21/22: automatic synthetic API checks verified both handoffs, 1/1 analysis
  and five exports; Nov 21 included raw-byte/hash checks. [Evidence](triage_agent/DEV_HANDOFF_RELEASE_0_1_32.md).
- Nov 23: visualization release completed 1/1 analysis and five exports with
  `presentation_status=ready`; browser acceptance was still pending.
  [Evidence](triage_agent/DEV_VISUALIZATION_0_1_35.md).
- Compact dashboard managed local verification recorded **102 Triage + 20
  Recommendation tests passed, zero skips**. This is not a new combined
  three-agent regression. [Evidence](triage_agent/DEV_COMPACT_DASHBOARD_0_1_37.md).
- Nov 24: corrected Events mapping passed an intact finding object. One supported
  replay completed all five stages, 1/1 analysis and five confirmed exports;
  independent file readback was not performed. Inventory/ICD findings were
  rejected. [Recovery ledger](triage_agent/LUX_RECOVERY_2026_11_24.md).
- Nov 25: 0.1.39 / 0.1.8 / 0.1.13 were active/latest. Fifteen fresh network events
  arrived at 20:48:30–20:48:36 UTC, covering all seven supported traffic detectors.
  All 15 Events actions completed with one attempt and an Entry thread. Stored
  input confirmed intact object ingestion under the source service account.
  Final outputs became permission-blocked, so downstream analysis counts,
  handoffs and five-file readback remain unverified for this fresh test.

The last item is retained session evidence: session `ses_01m8a76gvbaajc0f1e6y`,
messages `msg_21476ff36001MtJnvUjx8bTJEe`, `msg_2147e90ef001My13L58cJCr9Lf`
and `msg_22cf8725a001Lw468Qg5HPGmdY`. It was reviewed during closeout, not freshly
queried from the platform. The separate [Nov 25 operator replay](triage_agent/LUX_REPLAY_2026_11_25.md)
is a different run and does not establish service-account sharing is fixed.

## Open acceptance blocker: file-lineage permissions

Automatic Events runs execute under service account
`39be18c2-ab17-4db3-98fd-891e35225a01`. The connected viewer has rule-inherited
thread access, but linked unreadable artifacts gate the investigation output:
Authz reports `BLOCKED_BY_UPSTREAM`; the first example file returned `NO_ACCESS`
for both `read` and `manage_access`. File ownership was not independently checked.

| Resource | Example 1 | Example 2 |
|---|---|---|
| Entry thread | `86c4167f-7cf4-4229-9a75-6870b232abed` | `97fd054b-7f0d-48ec-a402-271bcde720e5` |
| Invocation | `inv_9c28effc-900c-4f41-a053-21df97706434` | `inv_a3141bbc-2e9c-45ea-b2be-108f38901184` |
| Blocking file | `b7dd9777-3a41-412d-8d08-5a4d5b5061d1` | `85402623-977a-4f94-937b-e99fbbd3b568` |

The operator reported engineering confirmation that this is a lineage-permission
issue and that platform would arrange viewer access and investigate future
service-account-created files. Completion has not been confirmed. A platform
`completed` status alone cannot establish application success.

## Acceptance after platform repair

1. Confirm intended viewers can read existing threads and all linked/downstream
   artifacts above. Inspect existing runs before considering any replay.
2. Reconcile Events action, parent and child IDs; verify validation, both canonical
   receipts, Recommendation completed/failed counts and final application status.
3. Verify all five confirmed exports, metadata and permitted content readback;
   preserve IDs and hash evidence. Confirm human-review and history limitations.
4. Recheck current Dev deployments and enabled rule
   `16717cb8-eb6f-496a-99df-d1ac17805cbd`, source
   `bcda64b2-90c8-496c-8813-f6caf987cea5`. When the operator authorizes final
   testing, use fresh approved synthetic traffic under the automatic service
   account and confirm access remains readable after files are linked.
5. Record Donovan report download and dashboard rendering/interaction acceptance,
   then update this milestone with the final results and any remaining failures.

## Retained limits and follow-up

AWS history remains `not_configured`; no historical search or live intelligence
is claimed. Application `partial` must remain visible. Inventory/device and ICD
finding support requires separate design. Synthetic marking propagation remains
unresolved; approved synthetic data and human review are required, with no
autonomous response. Final-image security attestation and complete binary-safe
backup remain open. See [evaluation](EVALUATION.md) and [inventory](AMS_INVENTORY.md).

Staging retains its Nov 18 checkpoint (0.1.30 / 0.1.5 / 0.1.9, missing runtime SGP
configuration); production is untested. Preserve explicit SGP v8, existing routes,
metadata, credential injection and stable agent IDs for future authorized Dev
releases. [Deployment record](triage_agent/DEV_REDEPLOY_0_1_39.md).
