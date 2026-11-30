# Authorized network-alert replay — 2026-11-25 UTC

Operator explicitly requested replay after earlier runs became unreadable through
file-lineage access gates. These are deliberate new investigations, not proof
the original runs failed. No permissions, original payloads or rules were changed.
Inventory/ICD findings remain unsupported and were not replayed.

Preflight: entry 0.1.39, Enrichment 0.1.8 and Recommendations 0.1.13 active/latest.
Existing enabled Events rule retains the structured `lux_event` mapping.

## First replay

- Original event: `f3e01da2-cd7f-4200-aed0-1c3a3a5a490e`
- Finding: `d95e9a8d-cfa0-412a-9323-c7075a387480`
- Detector: egress_volume; host `10.10.210.200`, Lake Minnetonka.
- Replay event: `e1d7bb8f-2157-46fd-8b3d-17ea304ec6ff`
- Idempotency key: `ironveil-operator-replay-20261125-v1:<original-event-id>`
- Entry thread: `2c65cb54-91fe-4ace-8bd2-fdfacd617646`
- Entry invocation: `inv_439f3341-0a9f-4312-a0cd-0af166b1b7e9`
- Enrichment invocation: `inv_9fffbc4b-8a87-4913-80c4-ad1988fe173c`
- Recommendation invocation: `inv_c367ae8b-41b2-4d9b-89fe-e7da3659edd5`

Replay submitted once through Events using the exact saved payload. Entry created
20:18:02Z; Enrichment thread completed and Recommendations started. Initial
readback was allowed under the operator identity (`created_by` differs from the
original webhook service-account runs). This does not demonstrate service-account
artifact sharing is repaired. Terminal analysis/export verification pending.

## Terminal observation

Entry completed at approximately 20:19:47Z; Recommendation invocation completed
at approximately 20:19:45Z. Enrichment output confirmed 30 history criteria all
`not_configured`, no historical searches, and two created exports:
`d404fde4-e140-42ff-af44-0f582b2a209b` and
`97a39e26-549f-4091-a09e-da61a48539cd`. Triage created
`ba0a8119-6fa7-48e4-8c96-fb318fc249e6`. Full parent/Recommendation output responses
were truncated by the tool, so Recommendation analysis counts and final file count
were not independently established in this observation.

The Events localhost:8092 connection then refused connections. No further events
were submitted. Only the first network alert was replayed; remaining alerts are
not queued by this session. Reconnect Events before continuing, and retain the
same per-original-event idempotency keys to avoid accidental duplicate submission.
