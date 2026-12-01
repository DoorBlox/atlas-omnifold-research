## Recovery result

**The project is recoverable from the published entry point.** I followed the linked repository instructions at revision **`de5acfe9992bbb35330a62e34a50e0b42cabaa33`**, recovered the scientific scope, selected manuscript identity, source dependencies, authorization boundaries and next work sequence. I made no file changes, publications, issue updates or external communications.

The immediate operational task is to finish the migration acceptance and final checkpoint. The next research session should then take the ready portion of **W4 / issue #9: public evidence and source mapping**, while the exact author manuscript is obtained through **issue #8**. Final presentation production remains downstream of the evidence review and actual presentation instructions.

### Live repository position

Read-only GitHub checks at **2026-12-01 17:38:35 UTC / 2026-12-02 00:38:35 Asia/Jakarta** established:

| Item | Observed state |
|---|---|
| Recovery revision | `de5acfe9992bbb35330a62e34a50e0b42cabaa33` |
| Open migration PR | [PR #12 — Migrate ATLAS continuity with verified sources and research preservation](https://github.com/DoorBlox/atlas-omnifold-research/pull/12) |
| PR branch and head | `workflow/project-workflow-20261202` at `de5acfe9992bbb35330a62e34a50e0b42cabaa33` |
| Live `main` | `315d25e4b3aa33377bfadd47209fbab327c804a3` |
| Exact-head documentation workflow | **Completed / success** — [run 46705126440](https://github.com/DoorBlox/atlas-omnifold-research/actions/runs/46705126440) |
| Exact-head scientific workflow | **Completed / success** — [run 46705126400](https://github.com/DoorBlox/atlas-omnifold-research/actions/runs/46705126400) |
| Research issues | [#8 manuscript recovery](https://github.com/DoorBlox/atlas-omnifold-research/issues/8), [#9 evidence/manuscript review](https://github.com/DoorBlox/atlas-omnifold-research/issues/9) and [#10 presentation](https://github.com/DoorBlox/atlas-omnifold-research/issues/10) all open |

The pinned candidate is therefore published and CI-checked, but **it is not yet merged into `main`**. Its authoritative state still says `phase: building`, `migration.status: in_progress`, and next action **M7–M9**. The candidate has `candidate_revision: null` and `recovery_receipt: null`; its dated receipt explicitly awaits publication, CI, independent recovery and final-checkpoint evidence. Those fields should be completed through M9 after this recovery result is accepted, rather than treating the candidate as already ready. Sources: [CURRENT_STATE.md](https://github.com/DoorBlox/atlas-omnifold-research/blob/de5acfe9992bbb35330a62e34a50e0b42cabaa33/docs/CURRENT_STATE.md), [migration blueprint](https://github.com/DoorBlox/atlas-omnifold-research/blob/de5acfe9992bbb35330a62e34a50e0b42cabaa33/plans/WORKFLOW_MIGRATION_2026-12-02.md), [candidate receipt](https://github.com/DoorBlox/atlas-omnifold-research/blob/de5acfe9992bbb35330a62e34a50e0b42cabaa33/docs/migrations/2026-12-02/RECEIPT.md).

## What the research currently supports

The accepted project is an **independent descriptive secondary analysis** of the **2024 ATLAS OmniFold Z+jets paper and its distinct 2024 Zenodo event-weight release**. The roadmap specifies two research questions, a fixed 2×2 partition, marginal and joint summaries, one known-target pseudodata example, and four conditional DD/Sherpa correlation sensitivity models.

The locked definitions are:

- Leading charged jet selection: `pT_trackj1 > 5 GeV`.
- Charged-jet mass boundary: `10.594606399536133 GeV`.
- Charged-constituent multiplicity boundary: `11`.
- Cell order: **LL, LH, HL, HH**, with mass first.
- Real unfolded data comparator: **nominal generator on shared event support**.
- Unfolded pseudodata comparator: **independent known-target truth**.

The numerical authority is the frozen `results/four-cell-v1` release, comprising five CSVs, four SVG figures and associated manifest-pinned files. Its inputs and numerical release must remain unchanged during editorial work. Sources: [AGENTS.md](https://github.com/DoorBlox/atlas-omnifold-research/blob/de5acfe9992bbb35330a62e34a50e0b42cabaa33/AGENTS.md), [research plan](https://github.com/DoorBlox/atlas-omnifold-research/blob/de5acfe9992bbb35330a62e34a50e0b42cabaa33/plans/RESEARCH_PLAN.md), [release README](https://github.com/DoorBlox/atlas-omnifold-research/blob/de5acfe9992bbb35330a62e34a50e0b42cabaa33/results/four-cell-v1/README.md).

The scientific gates remain:

| Gate | Current state |
|---|---|
| G5 | **PROVISIONAL** |
| G8 | **UNVERIFIED** |
| G11 | **One known-target case** |
| G12 | **UNVERIFIED** |
| G15 | **NO-GO for calibrated significance/compatibility claims** |

The published scientific review records successful numerical and algebraic checks, including all 13 release payload hashes, eight scenario covariance/contrast calculations and the independent-target precision calculation. It also records a narrow reproducibility correction subsequently merged through PR #11. **I read those records; I did not rerun their calculations or tests during this recovery.** The live workflow successes above are freshly observed, but neither software checks nor recovery success upgrades the scientific gates. Source: [scientific review](https://github.com/DoorBlox/atlas-omnifold-research/blob/de5acfe9992bbb35330a62e34a50e0b42cabaa33/docs/reviews/2026-12-02/SCIENTIFIC_REVIEW.md).

## The actual manuscript dependency

The selected author manuscript is:

**`ATLAS_Four_Cell_Science_Checked_Formatted_Equations.docx`**

Expected historical SHA-256:

```text
e4d3e49b19e0c683bff7340769d4c646f2c1b13791551a941308aeb0182f8e62
```

The repository contains its identity and retrieval instructions, **not the document bytes**. The recorded manuscript consists historically of three numerical tables, four scientific figures and editable Word equations; those historical descriptions are not a current-file inspection.

The author must attach the selected original or supply an independently authorized accessible source. On receipt, compare the hash and inspect the content. A legitimate newer version needs an explicit version comparison and baseline decision. The assistant v0.6 and the older Google Doc ARTICLE tab cannot silently replace it. Sources: [artifact registry](https://github.com/DoorBlox/atlas-omnifold-research/blob/de5acfe9992bbb35330a62e34a50e0b42cabaa33/docs/ARTIFACT_REGISTRY.md), [manuscript custody](https://github.com/DoorBlox/atlas-omnifold-research/blob/de5acfe9992bbb35330a62e34a50e0b42cabaa33/manuscripts/README.md), [issue #8](https://github.com/DoorBlox/atlas-omnifold-research/issues/8).

This is a **source dependency, not missing publication permission**. The recorded selected-manuscript grant already exists; it is conditional on obtaining and verifying the actual file.

## The next action I would actually take

### 1. Complete this recovery handoff for M8, then let the integrator finish M9

This report supplies the independent recovery outcome and exact path log. The integrator’s next bounded task is to record the tested candidate revision, exact-head CI evidence and this recovery result; complete the final receipt and single authoritative state; regenerate the handoff; and verify the final published revision before merge.

That work belongs to the repository’s recorded workflow authorization, but **the present task is read-only**, so I have not performed those mutations. The published roadmap explicitly puts final migration acceptance before resuming W4. Source: [migration blueprint, M7–M9](https://github.com/DoorBlox/atlas-omnifold-research/blob/de5acfe9992bbb35330a62e34a50e0b42cabaa33/plans/WORKFLOW_MIGRATION_2026-12-02.md).

### 2. Start the ready portion of W4 / issue #9

Once the migration checkpoint is accepted, I would build a **public evidence map** with these fields:

```text
research question / proposed claim
→ exact table, figure, equation or primary source
→ comparison and units
→ supported interpretation
→ unresolved assumption or source dependency
→ manuscript location once the DOCX is available
→ review outcome
```

The first session should cover:

| Review unit | Concrete output and acceptance |
|---|---|
| Research questions and comparisons | Map each descriptive question to its real shared-event or independent-target pseudodata evidence; no comparator ambiguity. |
| Five tables and four figures | Identify the exact release inputs and intended claims; distinguish fractions from percentage points and joint cells from marginals. |
| Association interpretation | Check the planned wording for `D` versus log odds. A small change in `D` does not establish absence of association change, and the change in log odds should not be presented as a uniquely marginal-independent physical correlation shift. |
| Conditional uncertainty | State the four DD/Sherpa assumptions and retain all current gates; no calibrated real-data p-value. |
| Citation preparation | Verify primary-source identities and prepare an inventory, while preserving the unresolved v0.3/v0.6 DOI-seed lineage rather than asserting a false resolution. |
| Deferred manuscript checks | Mark actual paragraph, citation, reference, equation and caption checks as awaiting the selected DOCX. |

The repository’s writing procedure supplies the acceptance format: **section/paragraph → claim → exact CSV/script/paper/DOI → numeric or terminology check → outcome**, preserving the author’s voice and one question per paragraph. The actual manuscript review later needs a bidirectional citation inventory, supported source-to-claim checks and a traceable revision ledger. Sources: [WRITING_WORKFLOW.md](https://github.com/DoorBlox/atlas-omnifold-research/blob/de5acfe9992bbb35330a62e34a50e0b42cabaa33/docs/WRITING_WORKFLOW.md), [issue #9](https://github.com/DoorBlox/atlas-omnifold-research/issues/9), [scientific review](https://github.com/DoorBlox/atlas-omnifold-research/blob/de5acfe9992bbb35330a62e34a50e0b42cabaa33/docs/reviews/2026-12-02/SCIENTIFIC_REVIEW.md).

### 3. Prepare presentation content only to the level currently supported

The next session can outline the story: scientific questions, reused data, fixed four-cell definitions, the two comparisons, observed distributions, marginal and joint summaries, conditional uncertainty sensitivity, and limitations.

Two presentation-asset corrections are already identified:

- **Figure 2:** separate the overlapping pseudodata mass-low label and its value.
- **Figure 4:** change the derivative’s footer so **G12 is UNVERIFIED**.

These should become separately versioned presentation derivatives with input/output hashes and visual inspection; the frozen v1 figure bytes and plotted values remain intact.

Final slides still need the **actual duration, audience/language, rubric, template, adviser feedback and accepted manuscript version**. No slide count, deadline, final-deck status or school compliance should be invented. Source: [PRESENTATION_READINESS.md](https://github.com/DoorBlox/atlas-omnifold-research/blob/de5acfe9992bbb35330a62e34a50e0b42cabaa33/docs/PRESENTATION_READINESS.md), [issue #10](https://github.com/DoorBlox/atlas-omnifold-research/issues/10).

## Authority and access boundaries

The published authority record distinguishes three grants:

| Authority | Relevant permission |
|---|---|
| `AUTH-2026-12-02-WORKFLOW` | Routine reversible work in this named repository, focused branches/PRs, supported setup, publication and verified merge after relevant checks and applicable protections/reviews. |
| `AUTH-2026-12-02-MANUSCRIPT` | Public placement of the verified selected manuscript in this repository; preserves the original and requires registered custody and remote-byte verification. |
| `AUTH-2026-12-02-KTI-REVIEW` | Review authorized research/school sources, make evidence-supported reversible corrections, and prepare presentation prerequisites and an outline. |

Those grants exclude private chat archives, unrelated draft backups, private school material and other students’ information from public disclosure. They do not supply human authorship declarations, adviser acceptance, domain sign-off, journal decisions, external-message permission, official submission authority or an unattended execution mandate. The narrower **read-only restriction in this recovery task controls this session**. Source: [AUTHORIZATIONS.md](https://github.com/DoorBlox/atlas-omnifold-research/blob/de5acfe9992bbb35330a62e34a50e0b42cabaa33/docs/AUTHORIZATIONS.md).

Access observations:

- The published repository was readable through the authorized DoorBlox GitHub connection. A general web fetch failed with a tool availability error; the GitHub reader resolved repository access.
- I did not retrieve private school documents, backup archives or the private workflow kit.
- The source catalog records partial historical school-register access and a denied linked folder. Those are recorded historical limitations, not access tests performed by me. The proper next route is an owner attachment or approved exact-file source, without bypassing denied access.
- School/adviser requirements, author declarations and specialist decisions remain external inputs. A ready evidence map cannot substitute for them. Source: [SOURCES.json](https://github.com/DoorBlox/atlas-omnifold-research/blob/de5acfe9992bbb35330a62e34a50e0b42cabaa33/docs/SOURCES.json).

## Exact repository paths read

All **16 files** below were read at **`de5acfe9992bbb35330a62e34a50e0b42cabaa33`**. No other agents’ workspace notes, prior conversation artifacts or local project files were used.

```text
AGENTS.md
CHATGPT_HANDOFF.md
docs/CURRENT_STATE.md
docs/KNOWLEDGE_INDEX.md
plans/RESEARCH_PLAN.md
docs/ARTIFACT_REGISTRY.md
docs/AUTHORIZATIONS.md
docs/SOURCES.json
docs/KTI_REVIEW_2026-12-02.md
docs/PRESENTATION_READINESS.md
docs/migrations/2026-12-02/RECEIPT.md
plans/WORKFLOW_MIGRATION_2026-12-02.md
docs/WRITING_WORKFLOW.md
results/four-cell-v1/README.md
docs/reviews/2026-12-02/SCIENTIFIC_REVIEW.md
manuscripts/README.md
```

Additional read-only live GitHub resources were `branches/main`, the open-pull-request listing identifying PR #12, issues #8–#10, and workflow runs filtered to the exact candidate SHA.

**Recovery assessment:** sufficient to continue without inventing project facts or permissions. **Still uncompleted:** M9 final checkpoint/merge, selected-DOCX recovery and actual-file review, external human decisions, and final presentation production.