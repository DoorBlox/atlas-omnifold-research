# KTI presentation readiness and evidence map

The owner wants the final presentation **after** the research review, step by step. This is a preparation outline, not a final slide deck, deadline or approved school format. Track execution in [issue 10](https://github.com/DoorBlox/atlas-omnifold-research/issues/10), after [review issue 9](https://github.com/DoorBlox/atlas-omnifold-research/issues/9) and [manuscript source issue 8](https://github.com/DoorBlox/atlas-omnifold-research/issues/8).

| Narrative section | Evidence to show | Readiness / constraint |
| --- | --- | --- |
| Scientific question and reused data | 2024 ATLAS paper/data DOI; two descriptive questions | Explain independent student secondary analysis; don't imply ATLAS collaboration authorship |
| What the four cells mean | Fixed mass/multiplicity thresholds; LL/LH/HL/HH, mass first | Explain selection and boundary inequalities from actual code |
| Two comparisons | Real shared-event nominal generator; independent known-target pseudodata | Keep comparators visually and verbally distinct |
| Descriptive distributions | `fig1_joint_shapes.svg`, `joint_cells.csv` | Verify wording against actual selected manuscript when recovered |
| Marginal and joint differences | `fig2_cell_and_marginal_differences.svg`, `marginal_association.csv`, D/log-odds audit | Correct a historical figure-label overlap only in a separately versioned presentation derivative |
| Where conditional uncertainty comes from | `fig3_joint_source_variance.svg`, `source_variance.csv` | Source labels are project-side accounting; no unverified official 2D recipe claim |
| Sensitivity to DD/Sherpa assumptions | `fig4_correlation_sensitivity.svg`, `scenario_sensitivity.csv` | Correct G12 wording to UNVERIFIED in a new derivative; preserve frozen v1 |
| What has been established and what remains open | Numerical checks, one known-target case, G5/G8/G11/G12/G15 | Conditional summaries and reproducibility are not calibrated generator verdicts |
| Contribution and next work | Reproducible transparent reuse; evidence/limitations | Domain novelty and school/adviser acceptance remain separate judgments |
| Sources and acknowledgments | Actual verified manuscript citations and approved declarations | No invented affiliations, funding, approvals or journal compliance |

## Inputs to obtain before producing the final deck

Actual presentation duration, audience/language, required template/rubric, adviser feedback and accepted manuscript version. Private guidance should be reviewed through authorized access and summarized to the owner; do not publish the original school files or other students' records here.

## Figure preservation

The 2026-12-02 review found an overlapping label in frozen Figure 2 and a Figure 4 footer that calls G12 provisional although current authoritative status is UNVERIFIED. Keep the released CSV/SVG bytes and manifest intact. When preparing presentation assets, create a clearly named new derivative with input hash, changes, output hash and visual QA; retain every plotted numeric value unless a separate analysis change is approved and verified.

The earlier four-observable notebook/ablation and benchmark outputs are historical exploratory evidence. They should not be presented as the current four-cell release or a complete calibrated multivariate test. No final deck is claimed in this checkpoint.
