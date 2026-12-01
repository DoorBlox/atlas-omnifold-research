# Four-cell presentation: content and English speaker notes

Scientific content for a native presentation. The private school template and its identifiers are not included. Numerical authority is frozen four-cell-v1. This working presentation does not constitute author/adviser acceptance or school submission.

## Suggested routes

- Full explanation: slides 1–14, then references and questions. Time this aloud; no school duration has been confirmed.
- Short explanation: slides 1–3, 6–12 and 14, with reference slides retained. Keep the conditional-precision result in the short route so both parts of the research question are answered.
- Slides 18–21 are optional technical backups. Do not read every backup automatically.

## Slide 1: Four-cell patterns in ATLAS Z+jets data

### Visible content

Four-cell patterns in
ATLAS Z+jets data

Researcher identity and class appear in the private working deck.


### Speaker notes

Opening: I used a public ATLAS measurement to study how charged-jet mass and track multiplicity occur together. I summarised the two variables in four cells, compared their weighted fractions and examined how uncertainty assumptions affect precision. ATLAS performed the measurement and unfolding. My contribution is this reproducible downstream four-cell analysis. The completed study is descriptive. The earlier idea of a four-dimensional compatibility test is not a completed result.

The full article title is “A Reproducible Four-Cell Analysis of Leading Charged-Jet Mass and Track Multiplicity in ATLAS 2024 OmniFold Z+Jets Data.” The shorter slide title means the same project. Do not claim to be part of ATLAS or that ATLAS endorsed this analysis. Supervisor details are omitted pending confirmation, rather than invented.

### Evidence

- https://doi.org/10.1103/PhysRevLett.133.261803
- https://doi.org/10.5281/zenodo.11507450
- results/four-cell-v1/manifest.json

## Slide 2: Introduction: why inspect joint patterns?

### Visible content

Introduction: why inspect joint patterns?

Context

ATLAS released weighted Z+jets events for reuse (ATLAS, 2024a, 2024c).

Problem

Separate mass and multiplicity summaries do not fix how they co-occur.

This study

One transparent 2 × 2 projection with explicit uncertainty assumptions.


### Speaker notes

A jet is a collection of particles grouped by a jet definition, commonly arising from an energetic quark or gluon. A charged jet uses charged particles. Jet mass describes their combined four-momentum, whereas multiplicity counts charged constituents. These quantities are related but not identical. In a marginal histogram, the other variable is summed over. Two separate distributions can therefore hide different co-occurrence patterns.

The research gap is deliberately narrow: this project documents one fixed, reusable projection and its conditional uncertainty sensitivity. ATLAS already examined derived variables, phase-space cuts and two-dimensional subregions. I must not claim that ATLAS only checked one-dimensional marginals or that this is the first joint analysis. The project is a transparent case study, not a new measurement or proof of a flaw in ATLAS.

### Evidence

- https://doi.org/10.1103/PhysRevLett.133.261803
- https://doi.org/10.5281/zenodo.11507450
- docs/JOINT_ASSOCIATION_AUDIT.md

## Slide 3: Introduction: research question

### Visible content

Introduction: research question

Research question

What four-cell patterns appear in mass and multiplicity, and how do source-correlation assumptions affect their estimated precision?

Objectives

Describe joint differences
Check uncertainty sensitivity

Scope

Two observables
Four fixed cells
Descriptive conclusions


### Speaker notes

The main question has two parts: what changes in the joint distribution, and how sensitive is the reported uncertainty to stated assumptions? The outputs are four normalized fractions, marginal fractions, association coordinates and four covariance scenarios. I do not need a directional hypothesis for this descriptive question. In particular, I do not invent a null-hypothesis rejection after seeing the results.

My initial ambition was a joint test of four observables. I reduced the executed scope so that the projection, comparator relationship and uncertainty construction could be inspected clearly. Four cells should not be confused with four dimensions: the table uses two dimensions, each split into two categories.

### Evidence

- results/four-cell-v1/manifest.json
- docs/RESEARCH_STATUS.md

## Slide 4: Introduction: key literature

### Visible content

Introduction: key literature

| Concept | Why it matters | Source |
| --- | --- | --- |
| OmniFold | Reusable event weights | Andreassen et al. (2020) |
| Unbinned release | Later projections | Arratia et al. (2022) |
| ATLAS Z+jets | Measurement and data | ATLAS (2024a, 2024c) |

### Speaker notes

These sources have different roles. Andreassen and colleagues introduce OmniFold, which repeatedly reweights simulated events using detector-level data. Arratia and colleagues explain why publishing unbinned results enables later projections. The ATLAS measurement and its separate dataset provide the actual source used here.

I used published weights; I did not train a new unfolding model. A paper citation establishes the measurement context, while the Zenodo citation identifies the particular data release. Those are not interchangeable. General statistical references also do not certify my exact four-cell covariance model. The helper implementation and the project protocol supply that narrower provenance.

### Evidence

- https://doi.org/10.1103/PhysRevLett.124.182001
- https://doi.org/10.1088/1748-0221/17/01/P01024
- https://doi.org/10.1103/PhysRevLett.133.261803
- https://doi.org/10.5281/zenodo.11507450

## Slide 5: Methods: research design

### Visible content

Methods: research design

Design

Quantitative secondary analysis
Fixed normalized 2 × 2 summary

Source

ATLAS 2024 weighted release
Real data and pseudodata

Variables

Leading charged-jet mass
Charged-constituent count

Tools

Python calculations
Frozen tables and checksums


### Speaker notes

The experimental events came from the ATLAS measurement, which simultaneously unfolded 24 observables. This project selects the leading charged jet with transverse momentum strictly above 5 GeV, then forms the two-variable projection. There are two comparisons, not two samples that should be pooled. Real unfolded data use the nominal generator on shared simulated event support. Pseudodata use an independent known-target truth sample.

Normalized fractions focus on shape within the selected sample, rather than total cross section. They sum to one, so the four fractions contain three independent shape coordinates. Reproducibility means that the documented inputs and code reconstruct these calculations. It does not by itself establish the physical validity of the uncertainty model.

### Evidence

- https://doi.org/10.1103/PhysRevLett.133.261803
- https://doi.org/10.5281/zenodo.11507450
- results/four-cell-v1/manifest.json

## Slide 6: Methods: a fixed 2 × 2 grid

### Visible content

Methods: a fixed 2 × 2 grid

LL

Mass < 10.5946 GeV
Multiplicity ≤ 11

LH

Mass < 10.5946 GeV
Multiplicity > 11

HL

Mass ≥ 10.5946 GeV
Multiplicity ≤ 11

HH

Mass ≥ 10.5946 GeV
Multiplicity > 11


### Speaker notes

Read each label mass first, multiplicity second. LL means low mass and low multiplicity; LH low mass and high multiplicity; HL high mass and low multiplicity; HH high in both. The mass value is rounded only for display. The calculation uses exactly 10.594606399536133 GeV, with the lower category strictly below it. For multiplicity, 11 belongs to the low category. The leading charged-jet pT requirement is strictly greater than 5 GeV. These inequalities matter for boundary events.

The thresholds come from the nominal generator's weighted medians and were fixed for all comparisons. Discrete multiplicity has ties, so its low fraction is not forced to 50%. A 2 × 2 grid makes the logic inspectable and avoids sparse fine bins, but loses within-cell information. It is not a universal optimal partition.

### Evidence

- docs/RESEARCH_STATUS.md
- docs/DERIVED_SNAPSHOT.md
- results/four-cell-v1/manifest.json

## Slide 7: Methods: from weights to results

### Visible content

Methods: from weights to results

Select the released leading charged jets above 5 GeV.

Apply the same mass and multiplicity boundaries.

Sum event weights in each cell, then normalize.

Compare samples and propagate covariance scenarios.

Source: ATLAS (2024a, 2024c). Downstream calculation: this project.


### Speaker notes

At step one I work with the released particle-level weights after the original ATLAS selection and unfolding. At step two I apply one common partition to each comparison. Step three calculates each cell's weighted sum divided by the selected total weight. At step four I calculate signed differences and propagate source covariance to the normalized observables.

The stored first, second and mixed moments support the frozen calculation. Mixed moments matter when the unfolded and nominal estimates use the same events. The uncertainty calculation includes stochastic components and systematic source variations under a documented convention. The main release can be rebuilt from the frozen derived moments without downloading and rerunning the entire original multi-gigabyte unfolding analysis. I should state this distinction explicitly if asked what was rerun.

### Evidence

- results/four-cell-v1/manifest.json
- docs/DERIVED_SNAPSHOT.md
- docs/PHASE7_PRIMARY_SOURCE_COVARIANCE_AUDIT.md

## Slide 8: Methods: two different comparators

### Visible content

Methods: two different comparators

Real data

Unfolded real data minus the shared-event nominal generator.

Pseudodata

Unfolded pseudodata minus independent known-target truth.

Uncertainty

Paired moments for real data. Independent target variance for pseudodata.


### Speaker notes

The real-data nominal generator is a model reference, not measured truth. The unfolded estimate and this reference share event support. For their difference, covariance includes cross terms. Treating them as independent would discard those terms. The implemented paired finite-Monte-Carlo contribution replaces the corresponding measurement-only term; it must not be added on top and counted twice.

Pseudodata have a known target, but the target Monte Carlo sample is independent. Its variance enters the comparison separately, with the correct gradient for each distribution. One known-target comparison checks one case. It does not demonstrate repeated-experiment coverage or establish the bias for every possible truth distribution. Desai et al. discuss correlated-event inference, but do not independently validate this project's exact covariance.

### Evidence

- docs/PHASE7_REFERENCE_MC_COVARIANCE_AUDIT.md
- src/phase7_joint_reference.py
- https://doi.org/10.1140/epjc/s10052-025-14835-1

## Slide 9: Results: real-data cell fractions

### Visible content

Results: real-data cell fractions

Same four cells, normalized separately. Rounded for display.

| Cell | Unfolded (%) | Nominal (%) |
| --- | --- | --- |
| LL | 42.8715 | 43.4163 |
| LH | 7.4963 | 6.5836 |
| HL | 13.2753 | 14.1996 |
| HH | 36.3569 | 35.8006 |

### Speaker notes

These are fractions of selected event weight, expressed as percentages. They are not raw event counts and not percentages of all proton-proton collisions. The four rows sum to approximately 100% for each distribution, with small display rounding. The actual calculations use full precision.

LL and HL are lower in unfolded real data than in the nominal reference; LH and HH are higher. Summing LL and LH gives the low-mass marginal. Summing LL and HL gives the low-multiplicity marginal. This links the joint table to the marginal results rather than treating them as independent findings. Four printed decimal places document the arithmetic, but do not imply that experimental accuracy is that precise.

### Evidence

- results/four-cell-v1/tables/joint_cells.csv

## Slide 10: Results: signed marginal differences

### Visible content

Results: signed marginal differences



Interpretation

Real: low-track fraction falls
Pseudo: low-mass fraction falls
Different comparators


### Speaker notes

Every number is unfolded minus its own reference, in percentage points. In real data the low-mass fraction increases by 0.3680 percentage points, while the low-multiplicity fraction decreases by 1.4690 percentage points. Pseudodata have a low-mass difference of minus 2.2976 percentage points and a low-multiplicity difference of minus 0.1964 percentage points. These are rounded in the chart to make it readable.

A percentage point is an absolute difference between percentages. It is not a relative percent change. The opposite real-data marginal shifts can be traced to how the four cells change. The pseudodata result is a separate known-target check. It is not a second experimental finding or a reason to declare the real nominal generator wrong.

### Evidence

- results/four-cell-v1/tables/marginal_association.csv

## Slide 11: Results: conditional precision

### Visible content

Results: conditional precision



Four assumptions

ΔL: −0.0597 (real)
ΔL: +0.0522 (pseudo)
SE: 0.092–0.147 (real)
SE: 0.057–0.113 (pseudo)
Coverage unverified


### Speaker notes

The log odds L compares the product of the concordant cells LL and HH with the product of the discordant cells LH and HL, then takes the natural logarithm. It is one summary of joint association. The difference ΔL is unfolded minus its own reference. The horizontal segments show the smallest and largest conditional standard errors of the log-odds difference across four prespecified DD/Sherpa correlation assumptions. They are ranges across models, not confidence intervals. Real values are 0.092321 to 0.146783, and pseudodata values are 0.056651 to 0.112847. The central log-odds differences remain minus 0.059733 and plus 0.052236, respectively. Changing a covariance assumption changes estimated precision, not the measured central fractions.

The key result is sensitivity to assumptions. I cannot turn these values into a calibrated generator p-value, claim compatibility, or say the nominal generator is proved correct. The two-dimensional source correlations and repeated-unfolding coverage still need validation. Even a small difference relative to a conditional standard error does not prove equivalence.

### Evidence

- results/four-cell-v1/tables/scenario_sensitivity.csv
- docs/PHASE7_CORRELATION_PROTOCOL_V2.md

## Slide 12: Discussion: what the results support

### Visible content

Discussion: what the results support

Interpretation

The joint table explains opposing real-data marginal shifts.

Association adds another view of the four-cell pattern.

Uncertainty depends on source assumptions.

Limitations

Coarse grid loses detail.

Only one known-target case.

Source correlations and coverage unresolved.

No calibrated compatibility claim.


### Speaker notes

The study achieves a transparent description of a bounded joint projection. It reports what changes, and shows how conditional precision depends on the source model. A binary association coordinate adds information beyond the two marginals. However, the log odds also depend on the marginals, so I should not call its difference a pure correlation change.

The result is restricted to this selection, these variables, these thresholds and the released products. A finer grid might reveal different local patterns, but would require new support and uncertainty checks. The study does not identify a physical cause for a discrepancy or test all possible generators. ATLAS performed a much broader measurement and validation; this small downstream case does not replace it.

### Evidence

- results/four-cell-v1/manifest.json
- docs/JOINT_ASSOCIATION_AUDIT.md
- https://doi.org/10.1103/PhysRevLett.133.261803

## Slide 13: Progress and reflection

### Visible content

Progress and reflection

Completed

Historical benchmark reproduction

Fixed four-cell analysis

Released tables and figures

Manuscript and evidence audit

Lessons from the work

The comparator changes the covariance.

Reproducible code still needs scientific validation.

A narrower question supports clearer claims.


### Speaker notes

Personal reflection prompt: choose one lesson you can explain in your own words and describe a real change in your understanding. Do not claim personal mastery that you cannot demonstrate.

The early stage reproduced selected official pseudodata chi-square calculations: three matched to the printed five-decimal precision, and track multiplicity differed by about 0.000701. Those historical one-dimensional reproductions are evidence of learning the pipeline, not proof that the later joint covariance is calibrated.

The project then narrowed from an ambitious four-observable test to a fixed two-observable descriptive analysis. The most important reasoning change was to separate reproducible arithmetic from justified inference. I used AI-assisted drafting, coding and checking, and must describe that assistance truthfully under school policy. I should only claim personal understanding that I can demonstrate. The remaining scientific work is source-correlation and coverage validation, while the immediate author task is to explain and verify the current paper and presentation.

### Evidence

- docs/reviews/2026-12-02/KTI_SOURCE_REVIEW.md
- docs/reviews/2026-12-02-manuscript/README.md
- results/four-cell-v1/manifest.json

## Slide 14: Conclusion

### Visible content

Conclusion

Answer to the question

Four cells reveal joint patterns behind the marginal shifts. Their estimated precision changes with the source-correlation model.

Next scientific step

Validate source correlations and repeated-unfolding coverage before a formal generator-compatibility claim.


### Speaker notes

My conclusion is that a small, reproducible joint summary can explain the observed marginal changes and make uncertainty assumptions visible. In real data, low multiplicity falls while low mass rises slightly relative to the nominal reference. The separate pseudodata comparison has a different pattern. Conditional standard errors vary across the stated scenarios.

This answers the descriptive research question within the fixed four-cell setup. The next scientific step is not merely to calculate a p-value. It is to validate the covariance assumptions and how the full unfolding procedure behaves in repeated known-target experiments. Only then would a calibrated compatibility statement become defensible.

### Evidence

- results/four-cell-v1/manifest.json
- docs/PHASE7_CORRELATION_PROTOCOL_V2.md

## Slide 15: References: measurement and method

### Visible content

References: measurement and method

ATLAS Collaboration (2024c). Simultaneous unbinned differential cross-section measurement of twenty-four Z+jets observables.
Phys. Rev. Lett. 133, 261803. doi:10.1103/PhysRevLett.133.261803

ATLAS Collaboration (2024a). ATLAS OmniFold 24-Dimensional Z+jets Open Data. Zenodo. doi:10.5281/zenodo.11507450

Andreassen et al. (2020). OmniFold: A method to simultaneously unfold all observables. Phys. Rev. Lett. 124, 182001.
doi:10.1103/PhysRevLett.124.182001


### Speaker notes

These citations distinguish the original experimental paper, the exact 2024 dataset and the OmniFold method. Author-year suffixes follow the manuscript bibliography. Article titles are shortened only where needed on the slide; the DOI identifies each source unambiguously. The full manuscript contains the complete 14-entry bibliography.

### Evidence

- https://doi.org/10.1103/PhysRevLett.133.261803
- https://doi.org/10.5281/zenodo.11507450
- https://doi.org/10.1103/PhysRevLett.124.182001

## Slide 16: References: reuse and uncertainty

### Visible content

References: reuse and uncertainty

Arratia et al. (2022). Publishing unbinned differential cross section results. JINST 17, P01024.
doi:10.1088/1748-0221/17/01/P01024

Canelli et al. (2026). A practical guide to unbinned unfolding. Eur. Phys. J. C 86, 106. doi:10.1140/epjc/s10052-025-15265-9

Desai, Long and Nachman (2025). Unbinned inference with correlated events. Eur. Phys. J. C 85, 1089.
doi:10.1140/epjc/s10052-025-14835-1


### Speaker notes

These papers support the general reasoning about reusable weighted results and correlated inference. They do not approve the specific four-cell model. The project source for all displayed numerical results is the frozen release at https://github.com/DoorBlox/atlas-omnifold-research/tree/c7cf3b5acb8a981cf0a06bebb34d6b3c39081fce/results/four-cell-v1 . The official helper audit, comparator audit and scenario protocol are also in that repository. The main source archive remains the ATLAS 2024 Zenodo release.

### Evidence

- https://doi.org/10.1088/1748-0221/17/01/P01024
- https://doi.org/10.1140/epjc/s10052-025-15265-9
- https://doi.org/10.1140/epjc/s10052-025-14835-1
- results/four-cell-v1/manifest.json

## Slide 17: Questions

### Visible content

Questions

Two observables. Four cells. Explicit limits.


### Speaker notes

Pause here for questions. Ask for clarification if a question is ambiguous. Answer the part you know, distinguish an assumption from a result, and say what evidence would be needed for anything unverified. Backup slides follow for threshold choices, association measures, covariance scenarios and validation boundaries. Do not present every backup slide unless it helps answer the question.

### Evidence

- results/four-cell-v1/manifest.json

## Slide 18: Backup: why these boundaries?

### Visible content

Backup: why these boundaries?

Reference-based

Nominal-generator weighted medians define the two cuts.

Fixed partition

The same thresholds apply to both comparisons.

Discrete ties

Multiplicity ≤ 11 contains about 57.62% of nominal weight.

Tradeoff

Simple, supported cells
Less within-cell detail


### Speaker notes

The nominal weighted median gives a reference-based split without tuning thresholds to maximize a real-data difference. The mass threshold is 10.594606399536133 GeV. Multiplicity is integer-valued, so a weighted median does not guarantee an exact half when all entries at 11 are placed in the low group. The nominal low-multiplicity fraction is 0.5761582149499466. Its mass-low fraction is approximately one half, 0.4999985758184108. The four joint cells are not forced to quarters because the observables are associated.

Alternative thresholds or quantiles could be useful in a separate robustness study. They would change the estimand and require fresh support and uncertainty checks. I cannot claim that this partition is optimal or that trying many cuts and reporting the strongest pattern would be a prespecified test.

### Evidence

- docs/RESEARCH_STATUS.md
- results/four-cell-v1/tables/marginal_association.csv

## Slide 19: Backup: marginals and association

### Visible content

Backup: marginals and association

Marginals

Mass-low: LL + LH
Multiplicity-low: LL + HL

D coordinate

D = pLL − pMassLow × pMultLow
Covariance of binary low indicators

Log odds

L = ln[(pLL × pHH) / (pLH × pHL)]
Depends on association and marginals


### Speaker notes

A normalized positive 2 × 2 table has three independent coordinates. The two marginals leave one extra degree of freedom. D is the covariance between the two binary indicators for low mass and low multiplicity. It is not the four-by-four covariance matrix describing estimator uncertainty. Real unfolded D is 0.145915785 and nominal D is 0.146084301, giving a change of about minus 0.000168516. No propagated uncertainty or significance test for this D difference is established here.

The real log-odds difference is minus 0.059733478. A chosen path decomposition attributes minus 0.055356372 to changing marginals at fixed D and minus 0.004377106 to the subsequent change in D. The latter is a contribution to the change in L, not the numerical change in D. This decomposition depends on the chosen path. If a cell is zero or negative, the log odds cease to be defined as written. The released central cells are positive; that does not validate all possible replicas.

### Evidence

- docs/JOINT_ASSOCIATION_AUDIT.md
- docs/reviews/2026-12-02/scientific-association-check.json
- results/four-cell-v1/tables/marginal_association.csv

## Slide 20: Backup: four correlation scenarios

### Visible content

Backup: four correlation scenarios

Scenario 1

DD: correlated
Sherpa: correlated

Scenario 2

DD: independent count bins
Sherpa: correlated

Scenario 3

DD: correlated
Sherpa: independent count bins

Scenario 4

DD: independent count bins
Sherpa: independent count bins


### Speaker notes

DD and Sherpa refer to two source-family labels in the project protocol. For a fully correlated source, the model retains the coherent outer-product structure of its signed shift across the four cells. The alternative treats the four raw count-bin shifts as independent BEFORE normalization: C = J diag(delta_i²) Jᵀ, where J is the normalization Jacobian. Normalization then induces correlations in the normalized fractions. It does not mean deleting off-diagonal elements from the final normalized covariance. The four combinations are conditional modelling scenarios, not four experiments or four measurements. Other assumptions remain fixed.

The project uses 29 source-family labels, comprising 25 systematic labels and four stochastic families. An exact one-to-one mapping to every official experimental nuisance parameter has not been established. Summing families also assumes their independence at the stated level. No official two-dimensional source-correlation prescription or automatic transfer of one-dimensional smoothing is claimed. These are reasons to report sensitivity instead of calibrated significance.

### Evidence

- docs/PHASE7_CORRELATION_PROTOCOL_V2.md
- docs/PHASE7_PRIMARY_SOURCE_COVARIANCE_AUDIT.md
- results/four-cell-v1/tables/scenario_sensitivity.csv

## Slide 21: Backup: what has been verified?

### Visible content

Backup: what has been verified?

Verified calculations

Frozen file identities

Fractions and signed differences

Covariance arithmetic checks

Rebuilds from derived moments

Still unverified

Repeated-unfolding coverage

Complete 2D source model

Calibrated generator significance

Generality beyond this grid


### Speaker notes

A checksum detects whether stored bytes changed. A test checks whether a specified software behaviour matches expectations. Positive semidefiniteness checks whether a covariance is mathematically admissible. A normalization null direction checks consistency with fractions summing to one. None of these proves that experimental uncertainties have correct coverage.

One known-target pseudodata case is useful, but coverage asks what happens across repeated complete experiments and unfoldings. Conditional Gaussian or replica toys that start from an assumed covariance can test that assumed model; they do not establish the real procedure's coverage. The scientific status remains G5 provisional, G8 and G12 unverified, G11 one known-target case and G15 no-go for calibrated significance. These labels belong in backup explanation rather than being treated as an exam result or approval badge.

### Evidence

- results/four-cell-v1/manifest.json
- docs/RESEARCH_STATUS.md
- docs/reviews/2026-12-02/SCIENTIFIC_REVIEW.md
