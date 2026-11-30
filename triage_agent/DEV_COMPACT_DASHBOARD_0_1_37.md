# Dev compact findings/actions dashboard — 0.1.37

Operator authorized Dev publication after the 0.1.35 browser preview failure.
The updated renderer embeds an allowlisted summary/actions payload, not the full
Recommendation JSON. Incident selection, priority/status filters and expandable
action cards remain. Full JSON/Markdown exports and both handoffs are unchanged.
Inline HTML is bounded to 120,000 UTF-8 bytes without silent truncation.

## Verification before publication

- Managed local probe: “SDK tests and five-stage checkpoint workflow passed”.
- 102 Triage tests plus 20 Recommendation tests passed, zero skips.
- Package check ready=true, no blockers. Local Semgrep absent: scan unknown.
- Existing checkpoint type-registration warnings remain.

## Publication

- Profile: `scalegov-dev`; tenant `69dfa4b844ff488d98b2674f`.
- Entry: IronVeil Investigation — Start Here.
- Agent: `7f244b84-ff27-43b0-a629-99a76791373a`.
- Source upload: `a76e02f4-82ed-4144-8841-7c72f6a8eb28`.
- Published target: `0.1.37`.
- Deployment: `21b038b3-49bb-45a4-95ac-cf8a36ebc266`.
- Explicit SGP v8, six routes, discovery/upload metadata and LiteLLM injection
  copied from the exact 0.1.35 published version.

The installed typed publisher staged source as draft 0.1.36; its interface cannot
express explicit runtime policies. The API fallback submitted published 0.1.37
with the preserved settings. Its first request was rejected before deployment
because description was required; the corrected request succeeded. No duplicate
source upload or downstream publication. Draft cleanup was not requested.

## Hosted outcome

0.1.37 is active/latest, published. Exact-version readback confirms the source,
SGP v8, all six routes, discovery/upload metadata and injection setting, with the
same config hash as 0.1.35. Image digest:
`sha256:618804f234c8b61398d9f60bb3ca1ecf1131df16a54d249da0d051121886e9a2`.
This is not independent final-image security attestation.

One no-input smoke invocation completed and returned the expected missing-input
response, claiming no analysis:

- Invocation: `inv_047483a1-976e-4c11-a990-ecdb68b3ef67`.
- Thread: `fbf3a764-0be9-42ca-a185-ae35ff063792`.

No live findings replay was submitted. The operator will perform dashboard/browser
acceptance in a fresh Donovan Dev conversation. Smaller HTML is not yet proof of
a fix for the preview sandbox's initialization failure.
