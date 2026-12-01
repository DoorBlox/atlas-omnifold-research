# Complete descriptive manuscript assessment draft

Prepared on 2 December 2026 for the owner's request to finish the manuscript, slides and understanding of the project. The scientific draft remains a descriptive secondary analysis of the ATLAS 2024 release. It does not add a calibrated hypothesis test or expand the frozen analysis.

## Deliverables and identity

The new [editable Word manuscript](../../../manuscripts/revisions/2026-12-02-finish/ATLAS_Four_Cell_KTI_Assessment_Draft_2026-12-02.docx) is a complete assessment draft, with a [readable Markdown companion](../../../manuscripts/revisions/2026-12-02-finish/ATLAS_Four_Cell_KTI_Assessment_Draft_2026-12-02.md). The companion includes the same three tables, four figures, bibliography and mathematical notation. The Word version preserves the parent's existing equations and document design.

| Version | SHA-256 | Role |
| --- | --- | --- |
| Preserved selected original | `e4d3e49b19e0c683bff7340769d4c646f2c1b13791551a941308aeb0182f8e62` | Authorial baseline; unchanged |
| Reviewed parent | `07ed04929173747a10b86015fa1a303238a76cecf29cfe0c54d43cbb643664a6` | Separate reviewed candidate from the prior checkpoint; unchanged |
| New assessment draft | `9f244dc0e5f23501d882e00be826d6cecc912e6415bfe4de50afe8b71aee91a9` | New draft for author review; 555,866 bytes |

The recipe is [scripts/finish_kti_manuscript.py](../../../scripts/finish_kti_manuscript.py). It refuses to overwrite an existing output and checks both source identities before editing. New versions do not become the author's selected version merely because the assistant generated them.

## What changed

There are 28 recorded operations: 26 local text edits, an author/class byline and one explanation of threshold selection. The [complete ledger](MANUSCRIPT_EDIT_LEDGER.json) maps each change to its paragraph question, section and reason. It is not a new full rewrite of an already complete paper.

The main substantive clarification explains that the mass and multiplicity cuts come from weighted medians of the nominal-generator sample and stay fixed across comparisons. Including all events at integer multiplicity 11 explains why the low-multiplicity reference share need not be one half. Neither the two marginals nor the four joint cells are forced to divide into equal shares. This is a description of existing code in `src/shape.py` and `src/phase7_covariance.py`, not a change to the analysis.

The introduction now defines unfolding more directly. The methods distinguish independent count-bin nuisance contributions from the dependent normalized fractions. The discussion explicitly credits the original ATLAS study's derived-observable and two-dimensional subregion work. This preserves the limited contribution of this project: an auditable four-cell projection, separate comparator treatments and conditional uncertainty sensitivity. A single pseudodata comparison remains a single known-target case.

The conclusion now describes cell contrasts directly, without wording that could imply cells were altered to obtain the result. The acknowledgments retain data attribution. Unresolved personal declarations are collected in the separate [author checklist](MANUSCRIPT_AUTHOR_CHECKLIST.md), where they cannot be mistaken for established facts in the scientific paper.

## Evidence and limits

The [structural verification](MANUSCRIPT_STRUCTURAL_VERIFICATION.json) establishes that all three Word table XML objects, four embedded figure byte streams, one native OMML equation and all 14 bibliography entries are unchanged from the reviewed parent. All 13 frozen numerical-release payloads match their pinned hashes. The original and previous candidate remain byte-exact. No scientific source code, analysis input, source covariance, threshold or numerical result was changed.

The new Word file was rendered into 13 pages and each page was visually inspected. The tables, native equation, inline mathematical subscripts/superscripts, figures and captions are readable and not clipped or overlapping. Figure 2 retains the reviewed range that fully displays the pseudodata mass-low difference. The [render receipt](MANUSCRIPT_RENDER_QA.json) records the actual page hashes. Rendered PDF/PNG files are QA intermediates, not an additional manuscript version.

The paper contains all sections needed to describe its completed analysis. This does not resolve unknown institutional declarations, establish author/adviser acceptance, certify a journal's novelty standard, or replace the owner's understanding of the work. The project's scientific boundaries remain G5 PROVISIONAL, G8 UNVERIFIED, G11 ONE_KNOWN_TARGET_CASE, G12 UNVERIFIED and G15 NO-GO for calibrated generator significance or compatibility.

## Rebuild

Use the document runtime with `python-docx` and `lxml` installed:

```bash
python scripts/finish_kti_manuscript.py --output-dir /fresh/output/directory --audit-dir /fresh/audit/directory
```

The recipe recreates the DOCX and Markdown, exports the four preserved images for the Markdown companion, and writes the edit ledger and structural checks. A new or changed build still requires a fresh render/visual inspection; the recipe does not fabricate that approval.
