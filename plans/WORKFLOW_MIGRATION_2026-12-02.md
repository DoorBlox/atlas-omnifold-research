# Executable workflow migration blueprint — 2 December 2026

Target: `DoorBlox/atlas-omnifold-research`, public, main. Discovery revision `09cad08589b4245479069e5b0f673444ed53a046`. Kit `c7d01e095dd14d7a2026781baa33ff87ffc386a5`. Owner authorization: [AUTH-2026-12-02-WORKFLOW](../docs/AUTHORIZATIONS.md#auth-2026-12-02-workflow). Follow the retained-layout route in [adapter mapping](../docs/WORKFLOW_ADAPTER.md).

## Steps, dependencies and acceptance

| ID | Goal / dependency | Affected paths and owner | Acceptance and evidence | Rollback |
| --- | --- | --- | --- | --- |
| M1 | Discover live target/kit and access; none | Integrator; read-only | Pinned revisions, clean starting tree, open work and operation readbacks | No mutation |
| M2 | Inventory meaning and original bytes; M1 | Integrator; `docs/migrations/2026-12-02/PRESERVATION.md`, `BASELINE.json` | 141 original files classified; substantive artifacts/gates/author voice and scoped grants retained | Keep base and map |
| M3 | Retain one state; M2 | Integrator; `CURRENT_STATE`, root guidance, index/catalog/auth | No parallel state; missing/private sources explicit | Revert focused docs change |
| M4 | Implement recovery/validation; M3 contract | Adapter agent ONLY `scripts/project_workflow.py`, `tests/test_project_workflow.py`; integrator owns workflow YAML | Fresh handoff, valid sources, negative stale/tamper/path tests, safe bundle | Revert adapter/workflow additions |
| M5 | Analyze KTI and reconcile stale records; M1–M3 | Scientific/source review agents read-only; integrator publishes public-safe reports and small docs corrections | Real numerical evidence, unresolved manuscripts/school/venue inputs, no private disclosure | Preserve old text via Git/detailed dated notes |
| M6 | Supported GitHub setup; M3 | Integrator; Issues 8–10, issue 1 bookkeeping, existing docs CI | Readback of created/updated items; no protection weakening, no unnecessary Project board | Revert changed metadata if harmful; keep issue history |
| M7 | Validate and publish candidate; M4–M6 | Integrator; focused branch/PR | Relevant local checks and fresh exact-head remote CI; protected bytes and public-safe diff | Normal revert PR; never force history |
| M8 | Fresh-context recovery; M7 | Independent agent with no inherited conversation; read-only | Pinned published entry point, raw prompt/output/path log; correct identity, sources, limits and next action | Correct actual gap and retest affected behavior |
| M9 | Final checkpoint; M8 | Integrator; receipt/current state/generated handoff | Complete/ready only after evidence; ownership clear; final publication/CI/readback | Revert checkpoint if unsupported; keep evidence |

## Preservation and publication rules

Numerical source/data/results and historical archives are preserved. Any concrete existing reproducibility defect found during review is handled separately with its own narrow evidence and PR before workflow integration, not hidden by a broad validation exception. Keep existing required check names. No raw data downloads are needed for migration.

Author selected DOCX publication is explicitly permitted but awaits the actual file; an older school draft is not a substitute. Private Drive/Sheet material, classmate details and chat backups are excluded from public commits. The scientific scope and gates remain unchanged; domain review/claim checks do not manufacture human approval.

## Fresh session execution

Read [AGENTS](../AGENTS.md), [handoff](../CHATGPT_HANDOFF.md), [CURRENT_STATE](../docs/CURRENT_STATE.md), [index](../docs/KNOWLEDGE_INDEX.md), this blueprint and the current [receipt](../docs/migrations/2026-12-02/RECEIPT.md). Verify live main and open PR head. Complete only remaining migration steps; once ready, return to [issue 9](https://github.com/DoorBlox/atlas-omnifold-research/issues/9) and manuscript dependency [issue 8](https://github.com/DoorBlox/atlas-omnifold-research/issues/8), then presentation [issue 10](https://github.com/DoorBlox/atlas-omnifold-research/issues/10).

## Prerequisite verification

The separately evidenced roundoff comparison correction was merged in [PR #11](https://github.com/DoorBlox/atlas-omnifold-research/pull/11) after both exact-head workflows passed. Migration baseline is now `315d25e4b3aa33377bfadd47209fbab327c804a3` (142 paths, 89 protected files); the discovery inventory and correction rationale remain in the preservation map.

## Accepted recovery and final checkpoint

The published candidate `de5acfe9992bbb35330a62e34a50e0b42cabaa33` passed both exact-head workflows and the [independent no-history recovery test](../docs/migrations/2026-12-02/RECOVERY_TEST.md). A separate fresh checkout verified bytes and exposed one custody-README bundle omission; the narrow correction is covered by 35 workflow regression cases and corrected-bundle validation. The final checkpoint clears ownership, records completed acceptance and resumes W4-DOCX. [PR #12](https://github.com/DoorBlox/atlas-omnifold-research/pull/12) supplies final containing-head CI and merge evidence; [receipt](../docs/migrations/2026-12-02/RECEIPT.md) records the exact tested candidate without a self-hash loop.
