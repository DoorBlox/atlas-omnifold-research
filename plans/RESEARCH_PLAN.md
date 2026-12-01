# Research plan and decision boundaries

**Working scope locked 8 November 2026.** This is the stable, forward-looking roadmap. The detailed original 35-kB change blueprint remains archived under its original filename: [KTI_DESCRIPTIVE_SCOPE_BLUEPRINT_2026_11_08.md](KTI_DESCRIPTIVE_SCOPE_BLUEPRINT_2026_11_08.md). This plan supersedes its older to-do status, not its validated numerical evidence.

## Accepted scientific outcome

The present student KTI is a reproducible descriptive secondary analysis of leading charged-jet mass and constituent multiplicity using the 2024 ATLAS 24D OmniFold release. It has **two RQs**, one fixed 2×2 grid, marginal and joint association descriptions, one separately specified known-target pseudodata example, and four explicitly *conditional* DD/Sherpa correlation sensitivity models. There is **no approved calibrated generator p-value** and no official 2D covariance claim.

The version-one four-cell numerical evidence was completed on **8 November 2026** and is available at [`results/four-cell-v1`](../results/four-cell-v1/README.md). Its name is independent of a future school schedule.

## Remaining work, in priority order

| Work ID | Owner/review | Task | Completion evidence |
| --- | --- | --- | --- |
| W1 | Analysis + human HEP review | Actual D/log-odds arithmetic and claims audited; focused wording corrections proposed; author/adviser decide scientific suitability | [Actual-file audit](../docs/reviews/2026-12-02-manuscript/SCIENTIFIC_AUDIT.md); human acceptance remains open |
| W2 | Student/adviser | Confirm descriptive KTI meets school's actual novelty, citation and writing criteria | Written adviser decision, documented requirements |
| W3 | Student/editor | Exact selected original recovered; separately identified candidate corrects bounded science/source wording and Figure 2 clipping | [Edit ledger](../docs/reviews/2026-12-02-manuscript/EDIT_LEDGER.md), preservation/render evidence and author/adviser acceptance |
| W4 **ACTUAL-FILE AUDIT COMPLETE / FINALIZATION OPEN** | Student/editor/source audit | All 14 references and identified citations reconciled; exact helper attribution corrected in the candidate; static citations do not constitute a verified Zotero export | [Citation audit](../docs/reviews/2026-12-02-manuscript/CITATION_AUDIT.md), actual revised-file verification and any genuinely required manager export |
| W5 | Student/adviser | Supply human authorship, affiliation, contributions, funding/conflict, data-license attribution and AI assistance disclosure | Author-approved declarations |
| W6 | Independent reviewer | Review domain novelty, DD/Sherpa assumptions and claim calibration | Signed/acknowledged scientific/editorial review record |
| W7 **DRAFT COMPLETE / REHEARSAL OPEN** | Student/editor | Complete the English presentation, explanation notes and rehearsal material under the latest deadline instruction; use the now-supplied assessment brief and inspected template; [issue 10](https://github.com/DoorBlox/atlas-omnifold-research/issues/10) | Visually inspected, source-mapped deck consistent with the manuscript; timing remains unknown and author/adviser acceptance is separate |
| Optional later | Experimental-statistics collaborators | Acquire independent repeated-unfolding ensembles and justify validated 2D systematic correlation if formal generator inference becomes a *new project* | Independent ensemble protocol, evidence for physical null/coverage, source signoff |

W1 can be addressed from existing CSVs. W2, W5 and W6 retain their actual human or external decisions. The owner has now authorized W7 production and supplied the applicable assessment brief; preparation can proceed while timing, rehearsal and acceptance remain open. A completed deck is not evidence of a presentation already delivered.

## Safety and rollback

Every new empirical quantity must be clearly separated from the released pinned numbers and labeled as derived or exploratory. Do not change `results/four-cell-v1`, `data/derived`, the original HDF5 DOI, or the original main inference gate through editing. If a future analysis alters bins or uncertainty assumptions, create a versioned release with tests, provenance and manifest. A writing change never reopens G15 by implication.

Current [research status](../docs/RESEARCH_STATUS.md), [issues](../docs/ISSUE_REGISTER.md), [manuscript review](../docs/MANUSCRIPT_REVIEW.md), [results](../results/README.md).

## Current author manuscript and continuity

The user-selected Word document is `ATLAS_Four_Cell_Science_Checked_Formatted_Equations.docx` (SHA-256 `e4d3e49b19e0c683bff7340769d4c646f2c1b13791551a941308aeb0182f8e62`), which supersedes assistant v0.6. Verify the registered byte-exact original using [ARTIFACT_REGISTRY](../docs/ARTIFACT_REGISTRY.md) and [WRITING_WORKFLOW](../docs/WRITING_WORKFLOW.md) before editing. The owner requests review across the whole KTI and presentation preparation step by step. Actual-file review is complete and a separately identified candidate is prepared for author/adviser review. Publication scope for the original and focused reviewed derivative is recorded in [AUTHORIZATIONS](../docs/AUTHORIZATIONS.md). The selected original remains canonical until an actual acceptance decision. W1/W2/W5/W6 retain their real human/domain decisions. The single immediate task is in [Current state](../docs/CURRENT_STATE.md); this roadmap does not create a competing checkpoint.
