# Research artifacts: identity, custody and recovery

**Custody checked 2 December 2026 after the completed migration checkpoint.** The actual author attachment exactly matches the selected historical SHA-256. The byte-exact original is now registered below; a focused reviewed derivative is kept separately. [AUTHORIZATIONS](AUTHORIZATIONS.md) records the public-manuscript scope, and the [review verification record](reviews/2026-12-02-manuscript/verification.json) distinguishes local preparation from actual remote checks. A hash alone still cannot reconstruct any unavailable historical file.

## Chosen manuscript

| Item | Value |
| --- | --- |
| **Current, author-selected DOCX** | `ATLAS_Four_Cell_Science_Checked_Formatted_Equations.docx` |
| SHA-256 | `e4d3e49b19e0c683bff7340769d4c646f2c1b13791551a941308aeb0182f8e62` |
| Origin | Author rewrote the manuscript; localized scientific checking followed; mathematical notation converted to formatted editable Word equations |
| Contents checked | 550,867 bytes; 112 top-level paragraphs; 3 numerical tables; 4 embedded PNG figures; 14 references; 1 native OMML equation, other equations editable formatted Word text; original renders to 12 pages |
| Storage | [Registered byte-exact original](../manuscripts/current/ATLAS_Four_Cell_Science_Checked_Formatted_Equations.docx). The received filename ended in `(1)` but its bytes match the selected identity. [Custody and publication evidence](../manuscripts/README.md). The older school Google Doc is not a substitute. |
| Review | Actual-file scientific and citation audits completed; [review records](reviews/2026-12-02-manuscript/README.md). A separately identified candidate is proposed; author/adviser acceptance and external venue-level review remain outstanding. |
| Related numerical release | [`results/four-cell-v1/`](../results/four-cell-v1/README.md) |

## Reviewed candidate, separate from the selected original

| Item | Value |
| --- | --- |
| Candidate | `manuscripts/revisions/2026-12-02/ATLAS_Four_Cell_Reviewed_2026-12-02.docx` |
| Status | Prepared for author/adviser review; not an accepted replacement |
| Parent | Exact selected original, SHA-256 `e4d3e49b19e0c683bff7340769d4c646f2c1b13791551a941308aeb0182f8e62` |
| Candidate SHA-256 and verification | `07ed04929173747a10b86015fa1a303238a76cecf29cfe0c54d43cbb643664a6`; 555,652 bytes; all 13 rendered pages passed visual review. See [verification](reviews/2026-12-02-manuscript/verification.json) for completed checks and actual remote evidence |
| Changes | [Edit ledger](reviews/2026-12-02-manuscript/EDIT_LEDGER.md): focused source/uncertainty wording, complete boundary conventions, current reproducibility bookkeeping and Figure 2 clipping correction; frozen numbers remain unchanged |
| Evidence | [Scientific audit](reviews/2026-12-02-manuscript/SCIENTIFIC_AUDIT.md), [citation audit](reviews/2026-12-02-manuscript/CITATION_AUDIT.md) and [checkpoint](reviews/2026-12-02-manuscript/README.md) |
| Recovery | Candidate binary is outside the recovery-ZIP allowlist; retrieve it from its verified GitHub revision. Bundle includes the exact selected original, public reports and revision recipe. |

## Earlier snapshots (retained)

| Artifact | SHA-256 | Description |
| --- | --- | --- |
| `ATLAS_Four_Cell_Author_Rewrite_Science_Checked.docx` | `97ec0e48c20135192fc4f8f252904cebd36d00c711e66abf5ae1dffa36f188db` | Earlier science-checked revision before equation formatting |
| `ATLAS_Four_Cell_Author_Rewrite_With_Tables_Figures.docx` | `9515570850f50c8f4c2ba2c9335ebed98eb7818a4e3b71e27b50be5abf159776` | Original author rewrite with visuals |
| `Manuscript_Four_Cell_Question_Driven_v0.6.docx` | `df2e459445bc753da113298512c7962c7e716860b255edf24d8a5a9edc245bdc` | Earlier assistant draft, now superseded |
| `ATLAS_Four_Cell_Scientific_Validity_Review.md` | `0bf2ad0f4f993d8707948de6964959340923505e19c32210b701d4578c8b2e6f` | Scientific correction log |
| `ATLAS_Four_Cell_Independent_Review_Report.docx` | `fed4b2c66ce92f00efd64b5e84aaf03fd693e5763cbd26204d9bfba3fcd6015f` | Historical assistant-generated journal-style review report |

The 2024 primary source, source-code provenance and numerical release remain in [GitHub](../results/four-cell-v1/README.md). Earlier assistants' v0.1–v0.5 artifacts are indexed by [manuscript review](MANUSCRIPT_REVIEW.md).

## Private backup and recovery

Historical records identify a **private ZIP backup** containing the selected DOCX, prior drafts and reviews. Those bytes were not available for this migration and download success cannot be assumed. **The ZIP is not published in GitHub and is outside the selected-manuscript publication grant.** The selected original was subsequently recovered as an individual attachment; the wider private backup remains outside the grant. [SOURCES.json](SOURCES.json) distinguishes the recovered source from unavailable historical archives.

On resumption, retrieve the registered original at the same verified repository revision and compare its SHA-256. Recover a revision by its separate registered identity; never substitute v0.6 or the Google Doc ARTICLE tab. New edits get a new filename, a new hash and a section/figure/citation change log.

## School working document

Historical school working documents were inspected privately. They are earlier working material, not substitutes for the selected DOCX. Exact private routes remain in owner-provided context. Synchronization requires a separate explicit request and a content diff.

## Completed descriptive assessment draft on 2 December 2026

The owner now authorizes manuscript and slide completion. The [assessment draft](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/manuscripts/revisions/2026-12-02-finish/ATLAS_Four_Cell_KTI_Assessment_Draft_2026-12-02.docx) is separately identified from the selected original and reviewed parent. SHA-256: `9f244dc0e5f23501d882e00be826d6cecc912e6415bfe4de50afe8b71aee91a9`; 555,866 bytes; 13 rendered pages inspected. The [readable Markdown](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/manuscripts/revisions/2026-12-02-finish/ATLAS_Four_Cell_KTI_Assessment_Draft_2026-12-02.md), [28-operation ledger](finish/2026-12-02/MANUSCRIPT_EDIT_LEDGER.md), [rebuild evidence](finish/2026-12-02/MANUSCRIPT_REBUILD_VERIFICATION.json) and [author checklist](finish/2026-12-02/MANUSCRIPT_AUTHOR_CHECKLIST.md) record the exact changes and limits. No original or frozen numerical payload was altered. This is a complete descriptive draft for review, not author/adviser acceptance or official submission.
