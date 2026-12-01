# Project Workflow adapter for ATLAS

Kit revision: [`c7d01e095dd14d7a2026781baa33ff87ffc386a5`](https://github.com/DoorBlox/workflow-template/tree/c7d01e095dd14d7a2026781baa33ff87ffc386a5). Route: **preserve and adapt existing continuity**, as explicitly supported by the kit's START_HERE and M3 runbook. Primary profile: research; supporting concerns: software reproducibility and school learning/assessment authority.

The existing instructions, short handoff, artifact custody, research/writing procedures and frozen scientific checks are useful. The adapter adds the missing mechanical agreement, source/access catalog, authorizations, selective knowledge index, dated evidence, safe recovery bundle and independent recovery procedure. No `.continuity/state.json` is installed, and the kit's default engine is not represented as having run.

## Canonical mapping

| Kit need | This project's authority | Check |
| --- | --- | --- |
| One current checkpoint | Structured block in [CURRENT_STATE.md](CURRENT_STATE.md) | Parsed once; repository, phase, claims, source IDs and evidence checked |
| Compact handoff | [CHATGPT_HANDOFF.md](../CHATGPT_HANDOFF.md), generated from current state | Exact deterministic comparison; direct edits fail freshness validation |
| Working contract | [AGENTS](../AGENTS.md), [AUTHORIZATIONS](AUTHORIZATIONS.md), [documentation protocol](DOCUMENTATION_PROTOCOL.md) | Linked source authority and narrow grants retained |
| Knowledge loading | [KNOWLEDGE_INDEX](KNOWLEDGE_INDEX.md) | Named domain sources and historical/current distinctions |
| Sources and recovery limits | [SOURCES.json](SOURCES.json), [ARTIFACT_REGISTRY](ARTIFACT_REGISTRY.md) | Safe repo paths, real IDs/statuses; missing selected file cannot become “available” by metadata alone |
| Decisions/questions/tasks | [DECISIONS](DECISIONS.md), [OPEN_QUESTIONS](OPEN_QUESTIONS.md), plan/issues | Actual acceptance separated from observations; Issues 8–10 carry new work |
| Migration proof | [preservation](migrations/2026-12-02/PRESERVATION.md), [receipt](migrations/2026-12-02/RECEIPT.md) | All original substantive paths inventoried; explicit diff review and recovery evidence |
| Existing gates | [legacy validator](../scripts/validate_research_docs.py), [scientific workflow](../.github/workflows/atlas-phase7-lite.yml) | Existing check names and frozen 13 payload hashes retained |
| Portable recovery | [project_workflow.py](../scripts/project_workflow.py) | Allowlisted public files, explicit missing-source limits, hash manifest, safe archive inspection |

## Commands

Run from the repository root with Python 3 (install pytest only for the focused tests). Before bundling, review and explicitly stage the intended public files; the bundle rejects unstaged payload bytes and excludes untracked files:

```sh
python scripts/project_workflow.py handoff --write
python scripts/project_workflow.py validate
python scripts/validate_research_docs.py
python -m pytest -q tests/test_project_workflow.py
python scripts/project_workflow.py preserve --manifest docs/migrations/2026-12-02/BASELINE.json
python scripts/project_workflow.py bundle --output /absolute/path/outside-repo/atlas-recovery.zip
python scripts/project_workflow.py bundle --check /absolute/path/outside-repo/atlas-recovery.zip
```

`preserve` is a dated migration comparison, not a permanent ban on all future source/test work. The release hashes remain enforced independently. A future evidence-backed numerical change needs its own version/provenance and tests. Structural checks are not independent scientific review.

## Public bundle boundary

Bundle only the documented public repo allowlist from exact stage-0 Git index bytes; no `.git`, credentials, work directories, private project-source attachments, or chat archives. The selected DOCX enters only at its registered path with exact bytes/hash and the scoped publication grant verified. That original is now recovered and included. The separately named reviewed candidate DOCX remains outside the binary allowlist; retrieve it from the verified GitHub revision. Public reports and the revision recipe remain in the bundle, while missing private sources are still declared explicitly. A bundle cannot recreate any unavailable file merely from its hash.

The GitHub documentation check creates a recovery artifact with requested 30-day retention. Its actual run/commit/artifact presence must be read back; retention is not permanent archival storage. The tracked repository and its source routes remain the durable checkpoint. Actions does not wake an ended conversational assistant.

## Close a work unit

Record evidence and source limits, update the canonical state, clear completed ownership, regenerate handoff, run relevant checks, publish a focused PR, and verify the actual head/merge/CI. Migration completion additionally requires an independent fresh-context test of a published candidate. The final receipt may cite that candidate; report the final containing commit externally rather than creating a self-hash loop.
