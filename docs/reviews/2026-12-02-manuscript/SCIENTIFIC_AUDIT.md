# Scientific audit of the recovered author manuscript

Date: 2 December 2026 (Asia/Jakarta). Scope: read-only audit of the actual selected author DOCX, before a separately identified revision. This report is an assistant scientific audit, not independent human peer review or adviser approval.

## Finding

The selected manuscript's reported numerical results agree with the frozen four-cell release. All **56 numerical entries in its three Word tables**, all **seven source-variance percentages in paragraph P064**, and the additional binary-indicator covariance/path calculations agree at their displayed precision. All **13 manifest-pinned payload hashes** were independently checked. No new data extraction or change to the numerical release is needed to correct the issues found here.

The important revisions concern interpretation, complete method definitions and one clipped plotted bar. The most substantive source discrepancy is the manuscript's explanation of the neural-network ensemble divisor: the project implements sample covariance divided by the number of networks, while the primary ATLAS paper describes median event weights and a median-related stability uncertainty. Retain the computed values as a conditional implementation and expose that distinction. Neither the numerical matches nor these wording corrections establish calibrated experimental coverage or generator compatibility.

## Identity, inventory and locator convention

- Actual input: `ATLAS_Four_Cell_Science_Checked_Formatted_Equations(1).docx`.
- SHA-256: `e4d3e49b19e0c683bff7340769d4c646f2c1b13791551a941308aeb0182f8e62`.
- This is exactly the recorded selected file; `(1)` is an upload-name suffix, not evidence of a different version.
- Repository baseline: [`b7551bfae7e2c17b87a78bd1ece25007f3a58618`](https://github.com/DoorBlox/atlas-omnifold-research/tree/b7551bfae7e2c17b87a78bd1ece25007f3a58618).
- The DOCX contains 112 top-level paragraphs, three tables and four embedded PNG figures. It contains **one native OMML object**, the displayed log-odds equation in P021. Other equations are editable Word text with formatting runs; calling every equation an OMML object would be inaccurate.
- `P000`–`P111` identify zero-based top-level body paragraphs, excluding paragraphs inside tables. Table numbers below are the manuscript's one-based displayed numbers.
- Full extracted text, table-cell checks and independent arithmetic were saved alongside this report as review evidence. Original DOCX and repository files were not edited by this audit.

## Quantitative audit

| Item | Check | Result |
| --- | --- | --- |
| Table 1 | Eight rows, unfolded fraction/reference fraction/difference: 24 values, correct rounding to six or four decimal places | PASS |
| Table 2 | Six rows, unfolded/reference/contrast/conditional SE: 24 values, six decimal places | PASS |
| Table 3 | Four scenarios × real/pseudodata conditional SE: eight values, six decimal places | PASS |
| P002, P044, P048, P054, P058, P080, P084, P091–P092 | Main results agree with table sources; 59% real SE increase and nearly twofold pseudo increase are supported | PASS |
| P055 | Four D values and two ΔD values recalculated from unrounded fractions | PASS numerically; state unrounded source and absence of ΔD uncertainty |
| P056 | Both path steps and their sums recalculated, intermediate shapes positive | PASS numerically; labels wrongly describe the second L contribution as a D adjustment |
| P064/P081 | Seven prose variance shares match frozen source accounting | PASS |
| Frozen release | Every file named by the manifest matches SHA-256 | PASS, 13/13 |
| Scientific calibration | Repeated experimental unfolding, complete learned-weight dependence and physical source correlations | NOT ESTABLISHED; existing gates unchanged |

Numerical source paths at the baseline revision: [`joint_cells.csv`](https://github.com/DoorBlox/atlas-omnifold-research/blob/b7551bfae7e2c17b87a78bd1ece25007f3a58618/results/four-cell-v1/tables/joint_cells.csv), [`marginal_association.csv`](https://github.com/DoorBlox/atlas-omnifold-research/blob/b7551bfae7e2c17b87a78bd1ece25007f3a58618/results/four-cell-v1/tables/marginal_association.csv), [`scenario_sensitivity.csv`](https://github.com/DoorBlox/atlas-omnifold-research/blob/b7551bfae7e2c17b87a78bd1ece25007f3a58618/results/four-cell-v1/tables/scenario_sensitivity.csv), [`source_variance.csv`](https://github.com/DoorBlox/atlas-omnifold-research/blob/b7551bfae7e2c17b87a78bd1ece25007f3a58618/results/four-cell-v1/tables/source_variance.csv), and [`manifest.json`](https://github.com/DoorBlox/atlas-omnifold-research/blob/b7551bfae7e2c17b87a78bd1ece25007f3a58618/results/four-cell-v1/manifest.json).

### Association arithmetic

| Quantity | Real versus shared nominal generator | Pseudodata versus independent target |
| --- | ---: | ---: |
| D, unfolded | 0.14591578465227484 | 0.15316560053118894 |
| D, reference | 0.14608430076338946 | 0.15170522373525935 |
| ΔD | −0.00016851611111462494 | +0.0014603767959295855 |
| Contribution to ΔL from changing the marginals at fixed reference D | −0.05535637180734376 | +0.012918789940997044 |
| Contribution to ΔL from changing D at the unfolded marginals | −0.004377105771036671 | +0.039317354856524656 |
| Total ΔL in this independent arithmetic | −0.059733477578380434 | +0.0522361447975217 |

The last few binary floating-point digits can differ by arithmetic order; all reported manuscript rounding matches. The path is descriptive and order-dependent. No standard error or hypothesis test for ΔD has been established by this check. The complete machine-readable comparison is `actual_manuscript_science_checks.json`.

## Equations and method definitions

| Location | Finding | Required action |
| --- | --- | --- |
| P018 selection/grid | Threshold numbers and mass-first LL/LH/HL/HH order are correct. Equality treatment is omitted and matters especially for integer multiplicity 11. | Specify mass low `< 10.594606399536133 GeV`, high `≥`; multiplicity low `≤ 11`, high `> 11`. This follows both `src/shape.py::four_cells` and `src/phase7_v2_extract.py::_cell_codes`. |
| P019 normalization/marginals | `p_i=h_i/H`, the two sums and three independent shape coordinates are correct. | Retain; use consistent notation and explicitly weighted cell totals. |
| P021 log odds | OMML numerator LL×HH, denominator LH×HL and natural log are correct. | Preserve native editable equation. |
| P022 D and reconstruction | `D=p_LL−MN` and all four reconstruction identities are correct. | Retain the distinction from the estimator's 4×4 covariance. |
| P023 zero log odds | Positive-cell condition and equality of cross-products are correct. Comparator distinction is correct. | Retain; real reference is shared event support, not independent truth. |
| P024 path | The defined reference-D-first path is valid; intermediate cells in the actual comparisons are positive. | Retain path dependence, avoid causal language. |
| P027 Jacobian/covariance | `J=(I−p1ᵀ)/H`, `V_p=JV_hJᵀ`, PSD/symmetry and normalization null direction are correct for a valid count covariance. | Retain; three independent shape coordinates do not by themselves prove every candidate covariance has rank three. |
| P028 replicas | R−1 sample divisor and additional /R match the implemented helper-aligned conditional model. Real/pseudo data-bootstrap counts 100/25, MC-training 25 and NN 100 match archived inventories. | Correct the mean/median explanation and distinguish the project-normalized replica calculation from the official raw-count helper. |
| P030 paired finite MC | Real and pseudo reference relationships are correctly separated. Wording about reconstructing weights from moments is reversed. | Say cross-covariance is computed from archived mixed-weight moments; do not imply individual weights were reconstructed from summaries. |
| P031 contrast variance/gradients | Variance expression and marginal/log-odds gradients are correct; each shape needs its own gradient. | Define `g_p=∇T(p)`, `g_q=∇T(q)` and `V_pp`, `V_qq`, `V_pq`. State paired term replaces measurement-only finite-MC, rather than adding it twice. |
| P033–P034 source alternatives | Full and independent count-bin alternatives before common normalization match code. No arbitrary 1D smoothing is applied. | Cite official helper provenance, define DD and Sherpa sources, say source families are treated independently in this conditional model. |

Method evidence: [`phase7_joint_reference.py`](https://github.com/DoorBlox/atlas-omnifold-research/blob/b7551bfae7e2c17b87a78bd1ece25007f3a58618/src/phase7_joint_reference.py), [`shape.py`](https://github.com/DoorBlox/atlas-omnifold-research/blob/b7551bfae7e2c17b87a78bd1ece25007f3a58618/src/shape.py), [`phase7_v2_extract.py`](https://github.com/DoorBlox/atlas-omnifold-research/blob/b7551bfae7e2c17b87a78bd1ece25007f3a58618/src/phase7_v2_extract.py), [official-helper source audit](https://github.com/DoorBlox/atlas-omnifold-research/blob/b7551bfae7e2c17b87a78bd1ece25007f3a58618/docs/PHASE7_PRIMARY_SOURCE_COVARIANCE_AUDIT.md), and [association audit](https://github.com/DoorBlox/atlas-omnifold-research/blob/b7551bfae7e2c17b87a78bd1ece25007f3a58618/docs/JOINT_ASSOCIATION_AUDIT.md).

## Source-level caution: neural-network median versus implemented divisor

The [primary ATLAS paper](https://arxiv.org/html/2405.20041v3), in the main-text discussion of the 100-network ensemble, describes median event weights and median-related stability uncertainty. The project's pinned helper audit records division of its NN covariance by 100, and the project code applies sample covariance/R to normalized replica shapes. Those observations do not prove that the latter is a validated variance estimator for the former. P028 currently presents the ensemble-mean rationale as if it were the ATLAS estimator, so revise that explanation while leaving the numerical release intact.

A suitable sentence is: “For the neural-network component, our implementation follows the public helper's additional division by the 100 ensemble members. We retain this as a conditional covariance convention: the ATLAS nominal weights are based on an ensemble median, and this calculation does not establish the sampling variance of that median.”

The [Canelli guide](https://link.springer.com/article/10.1140/epjc/s10052-025-15265-9) provides broad unfolding and reuse guidance, but a text search found no Sherpa discussion supporting P033's exact source-specific smoothing claim. Those implementation details belong to the pinned official helper, not an inferred recipe from the general guide. [Desai, Long and Nachman](https://link.springer.com/article/10.1140/epjc/s10052-025-14835-1) discusses dependence in unfolded-event inference; it does not validate a grid ordering for this four-cell analysis.

## Actual embedded figures

The four actual embedded PNGs were extracted and visually inspected. They are manuscript-specific figures and are not byte copies of the four frozen SVGs. Their order also differs: manuscript Figure 3 is sensitivity and Figure 4 is source shares. Do not apply frozen-figure defects to the DOCX without inspecting its actual images.

| Figure | Scientific/visual finding | Action |
| --- | --- | --- |
| 1 | All 16 displayed percentages match the four shapes; axes/cell labels are coherent and color scale common. | Retain. Caption already distinguishes references. |
| 2 | All 12 displayed signed values match the source to two decimals. **Pseudodata mass-low bar is clipped** because the lower axis limit is −2.0 pp while the value is −2.297566 pp. The −2.30 label is outside the frame. | Redraw only this versioned derivative from the frozen CSVs with a lower limit at least −2.6 pp, preferably −3.0 pp; preserve signs, values, ordering, units and comparator labels. |
| 3 | Eight conditional SEs are correctly rounded to three decimals. No erroneous G12 footer appears in this embedded image. | Retain or adjust layout only if the full-page render requires it. |
| 4 | Ten shares match the source; log percentage axis and paired finite-MC label are appropriate. | Retain. Explain these are model variance shares, not causal probabilities. |

The original embedded-media SHA-256 values are recorded in the extracted source inventory. A replacement Figure 2 needs separate input/output hashes and a change note. Frozen release SVGs must remain untouched.

## Targeted paragraph edits

The following are local changes, preserving the author's structure and voice. A complete replacement JSON accompanies this report for paragraphs where a direct patch is useful.

| Location | Problem | Minimal correction |
| --- | --- | --- |
| P010 | Says observed differences vary under source-correlation assumptions, although central values stay fixed. | Assess how the conditional standard errors change; keep observed differences fixed. |
| P014–P018, P033, P037 | Future tense presents already completed calculations as plans. | Change only completed-action verbs to past/present; avoid wholesale stylistic rewriting. |
| P015 | “derived record of records” is unclear. | “archived derived records.” |
| P018 | Missing threshold equality rules. | Add the exact low/high conventions above. |
| P026 | “Twenty-five are systematic” can be read as proven identity with ATLAS's 25 components. | “Twenty-five carry systematic-source labels in this project”; explicitly preserve unmatched correspondence. |
| P028 | Ensemble-mean rationale overstates source equivalence. | State the implemented divisor and median limitation. |
| P030 | “reconstructing the weights of the mixed-weight moments” reverses data flow. | Cross-covariance is computed from archived mixed-weight moments. |
| P031 | Undefined block notation. | Add gradient and covariance-block definitions. |
| P033/P082 | Exact helper/smoothing claims attributed to general papers. | Bind to the audited official software, and keep broader references only for broader claims. |
| P037/P069 | “current 116 tests” is stale and a software check can sound like universal reproducibility. | Keep historical run identification if retained; point to dated verification receipt for the current checkpoint. Explicitly limit to archived derived inputs, not full unfolding. |
| P040 | “unrolled-minus-reference” is a typo; two references are described imprecisely. | “unfolded-minus-reference”; “shared nominal generator” and “independently sampled known target.” |
| P055 | Nine-digit D values are attributed to rounded Table 1 fractions; no D uncertainty warning. | Use unrounded `joint_cells.csv`; explicitly no propagated standard error/significance for ΔD here. |
| P056 | Calls −0.004377106 an adjustment in D, although it is the L contribution; “in addition” can imply double counting. | Identify both as contributions to L and their sum as total ΔL. |
| P072 | “discordant-cell model” invents a model; “attributed” encourages causal reading. | “discordant-cell pattern”; “arithmetically reproduced by changing the marginals while holding reference D fixed in the stated path.” |
| P073 | “after marginals are removed” is imprecise. | “after the two marginals are fixed.” |
| P085 | “examine development of estimator” is vague. | Describe bootstrap/conditional Gaussian draws as checks within the stipulated model, separate from full experimental coverage. |
| P089 | “sum of each cell ordered by its value” suggests a numerical reordering. | “weighted cell sums in LL, LH, HL, HH order.” |
| P094 | “same projection as selected by the authors” is ambiguous about ATLAS versus this project. | Identify this study's fixed projection; point to a pinned repository revision for reproducibility. |

## Paragraph coverage and retained conclusions

- P000–P011: scientific motivation, data identity, two research questions and distinction between marginals and joint association are supported. Broad historical-literature citation validation is covered by the separate citation audit. P008 should make clear that other measurements provide context rather than input data.
- P012–P037: all method equations inspected; targeted clarification is needed as above, particularly boundary conventions, source accounting and the NN convention.
- P038–P069: every numerical Word table and empirical prose result checked. Original numerical values are retained. Fix Figure 2 and the D/path wording.
- P070–P092: the discussion correctly confines conclusions to descriptive contrasts and conditional precision. Preserve the explicit need for validated source dependence, full repeated-unfolding calibration and the single known-target limitation. Remove causal wording from the arithmetic path.
- P093–P096: data/code scope and pending declarations are appropriately separate from scientific completion. Clarify the four-cell results are this project's projection and keep human decisions pending.
- P097–P111: reference identity, metadata and support are the separate citation review's responsibility; no change in this audit.

## Scientific boundaries and remaining inputs

The current descriptive results can be improved and published as a reviewed revision without another multi-gigabyte download, a new full unfolding run or fresh threshold tuning. The original frozen quantities and source models remain the numerical authority. No p-value, significance, proof of absent ΔD, causal explanation or generator acceptance/rejection follows from this review.

Keep **G5 PROVISIONAL, G8 UNVERIFIED, G11 ONE_KNOWN_TARGET_CASE, G12 UNVERIFIED and G15 NO-GO**. A physical resolution of the NN median variance, learned-weight dependencies or repeated-unfolding coverage would be a separate scientific work unit with appropriate source information and validation. It is not necessary to silently change the current release to finish a clearly bounded descriptive KTI.

Human author/adviser approval, declarations and the actual school presentation brief remain distinct finalization inputs. This audit does not create those approvals. No private school source was reproduced, no presentation was produced, and no source file or frozen numerical artifact was changed.
