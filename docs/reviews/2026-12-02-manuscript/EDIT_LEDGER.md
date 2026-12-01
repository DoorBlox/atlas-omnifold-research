# Focused revision ledger

This ledger concerns the verified original with SHA-256 `e4d3e49b19e0c683bff7340769d4c646f2c1b13791551a941308aeb0182f8e62` and the separately named review candidate with SHA-256 `07ed04929173747a10b86015fa1a303238a76cecf29cfe0c54d43cbb643664a6`.

Paragraph IDs refer to the zero-based top-level paragraph sequence of the original DOCX, not page numbers. The [machine ledger](edit_ledger.json) contains all 55 operations, including the exact before/after text for 54 edits and the added provenance paragraph. The [recipe](../../../scripts/revise_selected_manuscript.py) applies the [declared edits](edits.json) only to the expected source hash.

| Original paragraph(s) | Change and reason |
| --- | --- |
| P002 | Two first-person abstract phrases changed to impersonal subjects, preserving the numerical statements and surrounding wording |
| P006, P008–P011 | Completed-study tense; contextual ATLAS measurements distinguished from this dataset; both selected observables named; conditional standard errors vary while central contrasts stay fixed |
| P014–P016 | Clarify reuse of released particle-level products, archived derived summaries and normalization of weighted cell totals |
| P018 | State exact low/high inequalities and retain LL, LH, HL, HH with mass first |
| P026 | Distinguish 25 project systematic-source labels from an unverified one-to-one ATLAS mapping; state source-family independence within the conditional model |
| P028 | Explain the R−1 sample covariance and the helper's additional division by R; retain the median-weight variance caveat and exact replica counts; cite the ATLAS source directly |
| P030–P031 | Mixed moments compute a paired covariance rather than reconstruct individual weights; avoid double counting the real finite-MC term; define gradients and covariance blocks with editable subscripts |
| P033, P082 | Define DD and attribute source-specific prescriptions to the audited helper; no unmotivated one-dimensional smoothing of the two-dimensional grid; preserve unresolved physical correlations |
| P037, P069 | Treat 107/116 test counts as historical records; derived checks are not a new experimental unfolding run |
| P040 | Correct the unrolled/unfolded typo and preserve shared-generator versus independent-target wording |
| P055 | D is computed from unrounded CSV fractions; no propagated uncertainty or significance test for ΔD is claimed |
| P056 | −0.004377106 is a contribution to ΔL from changing D along the stated path, not ΔD itself; the total is the sum of the two steps; apply the same distinction to pseudodata |
| P072–P073 | Describe a cell pattern, not a fitted model; arithmetic decomposition is path-dependent; fixing two marginals leaves one association coordinate |
| P077 | The nominal generator is assessed as a whole; no causal isolation of its physics components |
| P085 | Independent-target finite-MC uncertainty is included; conditional Gaussian/replica checks do not establish repeated-experiment coverage |
| P088–P089 | Retain within-source correlation uncertainty and fixed cell ordering; avoid implying numerical sorting |
| P094, new P094A | Pin released numerical products to b7551b; distinguish the study's projection from ATLAS; identify primary helper software and immutable hash audit |

## Visual and metadata changes

Figure 2 is regenerated from the two frozen CSV inputs recorded in [figure2_provenance.json](figure2_provenance.json). Both axes now span −3 to +2 percentage points, so the pseudodata mass-low value near −2.30 is fully visible. The cell order, signs, all 12 source values, and real/pseudodata comparator distinctions are preserved. The figure is a new manuscript derivative; no released numerical or SVG bytes were changed.

The dated derivative's internal subject and modification metadata identify this review and its parent hash. The original's internal metadata remains intact. The existing editable native log-odds equation, three Word table XML structures, all 14 reference entries, and three other embedded figures are unchanged. Surrounding formatting is retained. Explicit XML whitespace preservation prevents edited run boundaries from joining words in Word/LibreOffice rendering.

## Deliberately unresolved judgments

Author/adviser acceptance, author list and contributions, affiliation, acknowledgments, funding, conflicts, AI-use declaration, required school format, and any journal target remain human inputs. No person, declaration or approval is invented. The bibliography is static author-year text; the audit does not establish working Zotero fields. The review's minor-revision recommendation is scoped to the descriptive manuscript and is not external peer review.

See [verification.json](verification.json) for evidence status and [SCIENTIFIC_AUDIT.md](SCIENTIFIC_AUDIT.md) for the reasoning behind the scientific corrections.
