# Documentation cleanup record

## Current V1 closeout — 2026-11-30

- Recorded **V1 complete pending the LUX permission fix and final acceptance
  tests** in [V1_STATUS.md](V1_STATUS.md), with supported scope, exact platform
  handoff IDs, source/version checkpoints and post-repair acceptance steps.
- Reconciled the landing page, runbook, workflow, documentation map, Triage README,
  evaluation and inventory with Nov 23–25 release and Events evidence.
- Retained the compact dashboard, visualization, 0.1.39 deployment and LUX
  recovery/replay ledgers. Fresh automatic-run permission evidence is explicitly
  attributed to the earlier session; no fresh platform verification is claimed.
- Existing implementation, tests, local fixtures and unrelated workspace work
  remain outside this documentation commit. Historical snapshot/output bytes
  are preserved. No hosted test, inference, publication or platform mutation.

Validation: `python3 -B triage_agent/tests/check_documentation.py` checked **74
Markdown documents, zero link/fence errors**; `git diff --check` passed. These
checks do not certify external links, browser rendering or deployed behavior.

## Historical handoff — 2026-11-22

- Reconciled README, runbook, workflow, inventory, evaluation and documentation
  map with Dev 0.1.32 / 0.1.6 / 0.1.10 and the Nov 21/22 acceptance evidence.
- Preserved the typed-message state fix, three regression tests, single-submit
  release/acceptance helpers and exact release/acceptance JSON evidence.
- Retained the tested Slingshot publisher improvement as an applyable patch with
  its upstream base revision; it is not represented as merged or installed.
- Kept original Nov 19 failure/receipt ledgers and Nov 18 staging source/config
  checkpoint. No hosted runs, publications or platform changes for housekeeping.
- Existing untracked `icons/`, `lux/`, `projects/` and `.agents/` are separate
  user work and remain outside the implementation/evidence commit.

Validation: **63 Markdown documents checked, zero link/fence errors**; staged
whitespace check passed. Reviewed all 19 intended files, parsed both JSON records,
checked Python syntax and checked for populated credential/environment fields.
No hosted inference, publish, file write retry or staging recheck for this pass.

## Historical documentation pass — 2026-11-18

- Updated root README, operator runbook, evaluation and source inventory to the
  verified 0.1.30 / 0.1.5 / 0.1.9 checkpoint and exact source IDs.
- Consolidated contradictory READMEs: deployed LUX compatibility, both structured
  handoffs, canonical receipt validation and separate export status are current.
- Added [workflow architecture](triage_agent/WORKFLOW.md) with exact graph envelopes,
  canonical-json/1 versus original file/event hash semantics, bounds, checkpoint
  stages, failure controls and source edit points.
- Added [documentation map](triage_agent/DOCUMENTATION.md) to distinguish current
  runbooks/contracts, historical decisions, proposals and immutable evidence.
- Updated scoped maintenance guidance, receiver contracts, S3 resume checkpoint,
  verification headers, Donovan guidance and output index. Older phase records
  retain their evidence, clearly labeled or linked to the current guidance.
- Documented staging's missing sandbox SGP URL configuration: no upload dispatch,
  no confirmed attachments; not a diagnosed storage-backend outage and not proven
  staging-only. Production untested. No credential/host/policy workaround.
- Recorded latest existing SDK results (151 passed, zero skips) separately from
  hosted 1/1 diagnostics and the older 28/35 seven-incident evaluation. No full
  suite rerun, inference or hosted test was needed for this documentation pass.
- Preserved published-source snapshots, staging release trees/provenance, pod
  README bytes, fixture/output bytes and unrelated pre-existing dirty work. No
  file moves/deletions, code change, publish, platform mutation or Git commit.

Validation commands: `python3 -B triage_agent/tests/check_documentation.py` and
`git diff --check`: **55 Markdown documents checked, zero link/fence errors;
diff whitespace check passed**. These checks do not certify anchors, external
links, narrative correctness or deployed behavior.

## Historical cleanup — earlier checkpoint

- Read current agent instructions, operating documents, contracts, reviews,
  release/reliability ledgers and latest performance evaluation.
- Rechecked seven visible staging agents and current network-agent versions.
- Updated team landing page/runbook and agent-level current-state summaries.
- Consolidated test/evaluation presentation in [EVALUATION.md](EVALUATION.md),
  keeping failed runs, skipped tests and measurement limits visible.
- Removed exact duplicated maintenance and session-checkpoint paragraphs.
- Corrected historical preflight/pending/latest wording so it cannot be mistaken
  for an instruction to rerun an already completed benchmark.
- Repaired four **test-only** references to the missing fixture name using the
  existing hash-verified staging input. No production behavior changed.
- Fresh offline regression: **99 discovered, 80 passed, 19 skipped, zero failures**.
  Enrichment staged-core freshness passed. No dependency installations or inference.
- Added repeatable local Markdown link/fence check:
  `python3 -B triage_agent/tests/check_documentation.py`.

## Retention decisions

Keep dated reviews (including Appendix C), design proposals, release/reliability
ledgers and source-backup records: they retain distinct decisions, exact receipts,
failures, provenance and unresolved cautions. Superseded does not mean disposable.
Keep snapshots, staging release source/provenance, diagnostic pods, fixtures and
all generated reports unchanged. Do not rewrite old reports with today's renderer.

The `enrichment_agent/ams/README.md` is part of deployable source. It is deliberately
not edited by documentation cleanup to avoid bundle drift; its earlier checkpoint
is superseded by its parent README and AMS_RELEASE. Source snapshots likewise
retain historical wording.

## Not completed / not claimed

**Full AMS-to-local backup is incomplete.** The inventory identifies two missing
VoF implementations, current-source download/hash-comparison gaps and hosted
output recovery work, with exact source IDs and operator pull commands:
[AMS_INVENTORY.md](AMS_INVENTORY.md).
The available API tool does not save binary downloads; its lossy ZIP text cannot
be used to restore source. No shell credential workaround was attempted.

During the historical documentation-only pass: no publish, hotswap, agent restore, metadata/credential change, Git initialization
or commit. No new hosted model test, security scan, semantic-quality audit,
Dev-environment verification or complete archival of all historical AMS versions.

## Documentation review scope

The link/fence checker covers top-level workspace/agent Markdown and Recommendation's
output index. It does not certify external links, Markdown anchor spelling, browser
rendering or generated report semantics. Immutable source snapshots, pod copies
and generated evidence outputs are intentionally outside its rewrite/check scope.
