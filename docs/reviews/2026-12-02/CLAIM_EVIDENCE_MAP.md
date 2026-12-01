# Released-evidence map for the KTI review

Date: 2026-12-02, Asia/Jakarta. Numerical authority: [frozen four-cell manifest](../../../results/four-cell-v1/manifest.json). This map prepares the manuscript and presentation audit from actual released evidence. It does not claim to inventory the missing selected DOCX's sentences, citations, tables or captions.

## Questions and permitted conclusions

| Research question / statement | Direct evidence | Consequence for writing and presentation |
| --- | --- | --- |
| Which four-cell, marginal and log-odds contrasts appear in real unfolded data against the nominal generator? | [Joint cells](../../../results/four-cell-v1/tables/joint_cells.csv), [marginal/association summaries](../../../results/four-cell-v1/tables/marginal_association.csv), [independent association calculation](scientific-association-check.json) | Report signed descriptive differences. The real comparator uses shared event support; it is not an independent measured truth. |
| How do four prespecified DD/Sherpa assumptions change conditional precision, and what does one known-target pseudodata comparison check? | [Scenario sensitivity](../../../results/four-cell-v1/tables/scenario_sensitivity.csv), [source variance](../../../results/four-cell-v1/tables/source_variance.csv), [correlation protocol](../../PHASE7_CORRELATION_PROTOCOL_V2.md) | Explain assumptions before comparing standard errors. The one pseudodata case checks one known target; it does not demonstrate repeated-experiment coverage. |
| The calculation is a secondary projection of the 2024 ATLAS weighted release | [ATLAS paper](https://doi.org/10.1103/PhysRevLett.133.261803), [specific dataset](https://doi.org/10.5281/zenodo.11507450), [release provenance](../../../results/four-cell-v1/README.md) | Attribute the original measurement to ATLAS and the downstream calculation to this project. Do not substitute a distinct 2026 data product. |
| Selection and partition are fixed | [Current research definitions](../../RESEARCH_STATUS.md), [source protocol](../../PHASE7_CORRELATION_PROTOCOL_V2.md), frozen cell labels | Preserve pT_trackj1 > 5 GeV, mass 10.594606399536133 GeV, multiplicity 11, LL/LH/HL/HH mass-first order. A new threshold study is a new analysis. |
| Two marginals leave one degree of freedom in a positive normalized 2 × 2 table | [Association audit](../../JOINT_ASSOCIATION_AUDIT.md), [independent reconstruction](scientific-association-check.json) | This motivates joint inspection. Distinguish binary-indicator covariance D from log odds L and the estimator covariance matrix. A change in L is not uniquely independent of changes in the marginals. |
| Comparator uncertainty must follow the comparator relationship | [Joint-reference implementation](../../../src/phase7_joint_reference.py), [reference audit](../../PHASE7_REFERENCE_MC_COVARIANCE_AUDIT.md), [scientific review](SCIENTIFIC_REVIEW.md) | Use paired mixed moments for the real reference and independent target variance for pseudodata, with each distribution's own gradient. Do not double-count the measurement-only term. |
| Normalized-shape covariance has a normalization-null direction | [Covariance table](../../../results/four-cell-v1/tables/covariance_matrix.csv), [independent eight-scenario checks](scientific_independent_checks.json) | Explain the three independent shape coordinates if needed. Positive semidefiniteness and rank checks do not establish physical coverage. |
| The released calculations can be reproduced within the specified numerical comparison | [13-file manifest](../../../results/four-cell-v1/manifest.json), [test record](validation_summary.json), [one-ULP correction](../../REPRODUCIBILITY_ROUNDOFF_2026_12_02.md) | Distinguish exact frozen payload hashes from bounded regeneration roundoff. No full raw-data or unfolding rerun is claimed. |

## Complete released table/figure crosswalk

Paths below are within `results/four-cell-v1/`. The five tables are evidence products; the historical manuscript identity reports three incorporated tables, whose actual placement cannot be checked until the DOCX is recovered.

| Table | Related released figure | What it supports | Readiness condition |
| --- | --- | --- | --- |
| `tables/joint_cells.csv` | `figures/fig1_joint_shapes.svg` and cell part of Figure 2 | Four normalized cell fractions and signed changes | Keep cell order, percentages and comparator labels exact. |
| `tables/marginal_association.csv` | `figures/fig2_cell_and_marginal_differences.svg` | Marginal/association summaries; use the separate D audit for the additional coordinate | Fix the Figure 2 label/value overlap only in a versioned derivative. |
| `tables/source_variance.csv` | `figures/fig3_joint_source_variance.svg` | Conditional observable variance contributions | Describe contributions within the stipulated source model, not causal probabilities. |
| `tables/scenario_sensitivity.csv` | `figures/fig4_correlation_sensitivity.svg` | Four source-correlation alternatives and their conditional precision | Correct the G12 footer to UNVERIFIED in a versioned derivative. |
| `tables/covariance_matrix.csv` | Method/backup material; no dedicated main figure | Full normalized comparison covariance for the recorded scenarios | Retain units, cell order, null constraint and model labels. |

The [review](SCIENTIFIC_REVIEW.md) checked all four SVGs visually and all 13 manifest-pinned payloads numerically. The two figure defects do not authorize altering frozen v1. Each presentation derivative should record its input hash, changes and output hash.

## Citation and author decisions still required

The actual manuscript audit must join each sentence/citation/caption to this evidence or to a supporting primary-source passage, check in-text citations against the bibliography in both directions, and verify citation-manager output. The [14 DOI seeds](../../../references/doi-seeds.txt) are candidates with unresolved intermediate-draft lineage; they are not proof of the selected manuscript's bibliography.

The school/adviser brief, accepted title/author details, declarations and final presentation requirements remain separate sources or human decisions. G5 PROVISIONAL, G8 UNVERIFIED, G11 one known-target case, G12 UNVERIFIED and G15 NO-GO remain unchanged. No new p-value, calibrated significance, adviser approval or journal compliance is established by this map.
