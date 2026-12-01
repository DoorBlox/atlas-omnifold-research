# Oral-defense questions and answer practice

Prepared 2 December 2026. These are sample answers to adapt after understanding them, not a script to memorize or a record of what the author has personally mastered. Use the [study guide](STUDY_GUIDE.md) for the derivations and the [decision map](DECISION_MAP.md) for tradeoffs. Short answers suit a first response; expand only when the examiner asks. All numerical claims retain the frozen descriptive scope.

## A. Purpose, originality and ownership

### 1. What is your research question?

**Short answer:** I ask what joint-cell, marginal and log-odds differences appear between the selected unfolded real-data shape and the shared nominal generator, and how four uncertainty-correlation assumptions change their conditional precision. I also inspect one known-target pseudodata comparison.

**Deeper answer:** There are two matched questions: descriptive differences, and conditional uncertainty sensitivity with a known-target check. Neither asks for a calibrated generator rejection. [Research decisions and scope.](../../../plans/KTI_DESCRIPTIVE_SCOPE_BLUEPRINT_2026_11_08.md)

### 2. What did you do that ATLAS did not do for you?

**Short answer:** ATLAS supplied the measurement, unfolding and released weights. This project made and documented the specified four-cell downstream projection, its comparison summaries and its uncertainty-assumption sensitivity calculation.

**Deeper answer:** The contribution is an auditable application, not invention of multidimensional unfolding. I must not say ATLAS only inspected separate marginals. [Contribution and citation audit.](../../../docs/reviews/2026-12-02-manuscript/CITATION_AUDIT.md)

### 3. Is this a new experiment or a secondary study?

**Short answer:** It is a quantitative secondary analysis. I did not collect new collision data.

**Deeper answer:** The new work is the choice and implementation of a fixed projection and the analysis of its outputs. Secondary research can produce a useful result when its sources, calculations and limits are explicit. [Recorded study design.](../../../docs/DECISIONS.md)

### 4. You originally proposed four variables. Why are there only two?

**Short answer:** The earlier proposal was broader. The completed study narrowed to two variables and four cells because the evidence needed for the broader formal test was not established.

**Deeper answer:** I could compute statistics, but could not yet justify all relevant nuisance dependencies and their sampling interpretation. The narrower descriptive objective lets me report verified quantities honestly. [Dated scope change.](../../../plans/KTI_DESCRIPTIVE_SCOPE_BLUEPRINT_2026_11_08.md)

### 5. Are four cells the same as four dimensions?

**Short answer:** No. There are two observables, each split into two categories, giving 2×2 = four cells.

**Deeper answer:** The four normalized fractions have three independent shape coordinates because their sum is one. That is also different from having three physical observables. [Definitions and algebra.](../../../docs/JOINT_ASSOCIATION_AUDIT.md)

### 6. What is the research gap?

**Short answer:** This project addresses a specific reuse problem: explaining this fixed joint projection and showing how its conditional precision depends on source-correlation choices.

**Deeper answer:** I do not claim that joint jet studies or multidimensional unfolding were absent. The novelty claim is deliberately modest: a reproducible, transparent application with carefully bounded interpretation. [Novelty audit.](../../../docs/KTI_BIBLIOGRAPHY_AND_NOVELTY_AUDIT_2026_11_08.md)

### 7. Why does this study matter if it does not reject a generator?

**Short answer:** It shows exactly where normalized weight differs, how the marginal changes arise, and how uncertainty assumptions affect precision.

**Deeper answer:** Those are checkable results and methodological lessons. A rejection verdict is a stronger, separate conclusion. Avoiding an unsupported verdict improves the reliability of what is reported. [Claim/evidence map.](../../../docs/reviews/2026-12-02/CLAIM_EVIDENCE_MAP.md)

### 8. What role did AI play?

**Short answer:** AI helped with parts of the project's drafting, coding or review, explanation and presentation preparation. I need to describe the actual assistance accurately and take responsibility for checking the submitted account.

**Deeper answer:** Hand paraphrasing does not change the assistance history. I should demonstrate the core calculations and explain the limitations, and follow the school's actual disclosure policy. Do not claim independent mastery of a step I cannot explain. [Authorship safeguards.](../../../AGENTS.md)

## B. Data, definitions and choices

### 9. What exactly is your source data?

**Short answer:** The ATLAS 2024 OmniFold event-weight release, DOI 10.5281/zenodo.11507450, with archived derived moments for the fixed projection.

**Deeper answer:** The dataset and its parent paper are separate references. A later data product cannot silently replace this source. [Source registry](../../../docs/SOURCES.json) and [dataset](https://doi.org/10.5281/zenodo.11507450).

### 10. What does unfolding mean here?

**Short answer:** It estimates a particle-level distribution while accounting for detector effects. This project uses ATLAS's already released unfolded weights.

**Deeper answer:** It does not provide a perfectly known particle-level truth for each real collision. The student calculation begins downstream of the original unfolding. [OmniFold method](https://doi.org/10.1103/PhysRevLett.124.182001) and [manuscript source audit](../../../docs/reviews/2026-12-02-manuscript/SCIENTIFIC_AUDIT.md).

### 11. Why mass and multiplicity?

**Short answer:** They describe different properties of the same leading charged jet: its constituent momentum structure and its charged-constituent count. Their joint occurrence is therefore informative.

**Deeper answer:** The choice is interpretable and supported by available observables. It is not proven optimal, and the table alone cannot identify a particular physics mechanism. [Manuscript contextual references.](../../../docs/reviews/2026-12-02-manuscript/CITATION_AUDIT.md)

### 12. How did you choose 10.594606399536133 GeV and 11?

**Short answer:** They are the nominal-generator weighted-median boundaries recorded by the extraction code.

**Deeper answer:** The weighted cumulative distribution, rather than raw event counts, determines the cuts. The values were frozen; I did not optimize them to make the reported real-data difference larger. [Threshold construction](../../../src/phase7_covariance.py) and [helper functions](../../../src/shape.py).

### 13. Why is the low-multiplicity fraction not 50% if 11 is a median?

**Short answer:** Multiplicity is an integer, and all ties at 11 are included in the low category. The cumulative weight can jump past half.

**Deeper answer:** The nominal low-multiplicity fraction is about 0.576158. Even exact half-marginals would not force all joint cells to be quarters. [Marginal table.](../../../results/four-cell-v1/tables/marginal_association.csv)

### 14. What happens to an event exactly on a cut?

**Short answer:** Mass equal to the mass cut is high. Multiplicity equal to 11 is low. Leading charged-jet pT equal to 5 GeV fails the strict pT selection.

**Deeper answer:** These equality rules must be consistent in extraction, tables and explanations. Rounding a display label does not change the stored threshold. [Cell assignment](../../../src/shape.py) and [extraction](../../../src/phase7_v2_extract.py).

### 15. Why use four coarse cells instead of a detailed histogram?

**Short answer:** Four cells make the joint pattern and assumptions easy to inspect, while retaining an association coordinate beyond the marginals.

**Deeper answer:** The cost is loss of detail within each cell. Finer bins might reveal different features but need new input extraction, support checks and uncertainty modeling. [Scope tradeoffs.](../../../plans/KTI_DESCRIPTIVE_SCOPE_BLUEPRINT_2026_11_08.md)

### 16. What is the difference between a count and a weighted fraction?

**Short answer:** A raw count adds one per event; a weighted total adds each event's weight. The fraction divides that weighted total by the selected sample's total weight.

**Deeper answer:** A weight is not a claim that one literal collision occurred several times. It is a contribution to the statistical representation. All compared shapes are normalized separately. [Shape calculation.](../../../src/shape.py)

### 17. Can you turn these fractions into cross sections?

**Short answer:** Not by multiplying them by an unrelated inclusive cross section. I need the appropriate normalization for this exact selected sample and its uncertainty.

**Deeper answer:** The completed estimand is normalized shape. Rate information and shape information are different questions. [Actual manuscript interpretation audit.](../../../docs/reviews/2026-12-02-manuscript/SCIENTIFIC_AUDIT.md)

## C. Results and mathematical understanding

### 18. What is your most important numerical result?

**Short answer:** In real data relative to the shared nominal generator, the low-mass fraction rises by 0.3680 percentage points while low multiplicity falls by 1.4690 points; the four cells show how those opposite changes arise.

**Deeper answer:** LH increases enough to outweigh LL's decrease for mass-low, while both LL and HL decrease for multiplicity-low. [Joint and marginal results.](../../../results/four-cell-v1/tables/joint_cells.csv)

### 19. Are those changes percentages or percentage points?

**Short answer:** Percentage points. For example, ΔM = 0.0036800854 becomes 0.36800854 percentage points after multiplying by 100.

**Deeper answer:** A relative percentage change would divide the difference by the reference fraction as well. That is a different quantity and not the chart label used here. [Released units.](../../../results/four-cell-v1/tables/joint_cells.csv)

### 20. What can a joint table show that two marginals cannot?

**Short answer:** It shows which categories occur together. Two tables can have the same marginal halves but very different LL and HH fractions.

**Deeper answer:** The guide's synthetic `(0.25,0.25,0.25,0.25)` and `(0.40,0.10,0.10,0.40)` examples have identical marginals but different D and L. They are illustrations, not project data. [Hand calculation.](STUDY_GUIDE.md#4-from-event-weights-to-the-four-cells)

### 21. What does the log odds ratio mean?

**Short answer:** It is the natural log of `(LL×HH)/(LH×HL)`. It compares concordant and discordant cell products in a positive table.

**Deeper answer:** L = 0 corresponds to independence of these two binary categories for a positive normalized 2×2 table. It does not establish independence of the original continuous variables throughout their full ranges. [Association definitions.](../../../docs/JOINT_ASSOCIATION_AUDIT.md)

### 22. What is D, and why add it?

**Short answer:** D is `pLL − M×N`, the covariance of the binary low-category indicators. It helps reconstruct the table and shows that a log-odds change also depends on marginals.

**Deeper answer:** D is different from the covariance matrix used for uncertainty. The project reports descriptive ΔD but no uncertainty or significance test for it. [Association audit.](../../../docs/JOINT_ASSOCIATION_AUDIT.md)

### 23. Does the small real ΔD prove there is no association change?

**Short answer:** No. Small in magnitude does not mean statistically zero, and this project did not propagate a standard error for ΔD.

**Deeper answer:** Different association coordinates have different scales and marginal dependence. Report ΔD = about −0.000169 descriptively alongside M, N and L. [Actual numerical audit.](../../../docs/reviews/2026-12-02-manuscript/SCIENTIFIC_AUDIT.md)

### 24. Did the marginals cause the log-odds difference?

**Short answer:** The recorded decomposition is arithmetic, not causal. Along one specified path, changing the marginals at fixed reference D accounts for most of the real ΔL.

**Deeper answer:** Its two L contributions are approximately −0.055356372 and −0.004377106. Another order can redistribute those contributions. Neither term identifies a physical cause. [Path calculation.](../../../src/joint_association_audit.py)

### 25. Can a four-cell independence result prove the original observables are independent?

**Short answer:** No. Coarsening can hide dependence within the four regions.

**Deeper answer:** A statement about two threshold indicators is weaker than a statement about the full continuous mass–multiplicity distribution. The current study does not make the latter claim. This follows from the many full distributions that can produce the same four cell totals. [Scope limits.](../../../docs/JOINT_ASSOCIATION_AUDIT.md)

## D. Uncertainty, validation and difficult follow-ups

### 26. Why is the real reference different from the pseudodata reference?

**Short answer:** Real unfolded and nominal-generator shapes share simulated-event support; the pseudodata target truth is independently sampled.

**Deeper answer:** The real finite-MC difference needs paired cross-moments. The pseudodata comparison adds the independent target's finite precision. Confusing the references changes the uncertainty calculation. [Reference implementation.](../../../src/phase7_joint_reference.py)

### 27. What does “conditional standard error” mean?

**Short answer:** It is the propagated precision under the particular source model and assumptions used, not a verified all-purpose experimental uncertainty.

**Deeper answer:** The source correlations, independence conventions, linearization and reference relationship matter. The term states the scope of the number; it does not discard the calculation. [Correlation protocol.](../../../docs/PHASE7_CORRELATION_PROTOCOL_V2.md)

### 28. Why do the error estimates change while the results stay fixed?

**Short answer:** The four scenarios keep the same central shapes and source amplitudes but change how DD and Sherpa bin shifts are correlated.

**Deeper answer:** Real log-odds SE ranges from 0.092321 to 0.146783. This is sensitivity to assumptions, not a change in the measured central fractions. [Scenario table.](../../../results/four-cell-v1/tables/scenario_sensitivity.csv)

### 29. Why not choose the model with the smallest uncertainty?

**Short answer:** Smallest does not mean most physically justified. Selecting a model because its outcome is attractive would not establish validity.

**Deeper answer:** Full/full is a reporting baseline; all four scenarios are shown. A primary physical model needs independent justification, not a preference based on real-data agreement. [Prespecified protocol.](../../../docs/PHASE7_CORRELATION_PROTOCOL_V2.md)

### 30. What do 29 sources and 96% Sherpa mean?

**Short answer:** Twenty-nine is the project's archived covariance-component count. About 96.02% is the Sherpa source's share of modeled real log-odds variance under full/full.

**Deeper answer:** It is not a 96% probability that Sherpa caused the discrepancy, and the 25 systematic labels are not yet fully matched one-to-one to the publication's 25 labels. [Source table](../../../results/four-cell-v1/tables/source_variance.csv) and [audit](../../../docs/reviews/2026-12-02-manuscript/SCIENTIFIC_AUDIT.md).

### 31. Why is the four-by-four covariance singular?

**Short answer:** The four fractions always sum to one, so their sum has zero variance. The normalization direction is a null direction.

**Deeper answer:** The code checks three independent contrasts. There could be extra degeneracy, so “four cells imply rank three” is not automatically true for every matrix. [Contrast validation.](../../../src/phase7_joint_reference.py)

### 32. What if a cell were zero or negative?

**Short answer:** The present finite log-odds expression requires positive cells. I would not silently add a pseudocount or clip a negative value.

**Deeper answer:** A signed source variation is different from a valid nominal probability table. Changing the estimator requires an explicit method and fresh validation. The released nominal fractions used here are positive. [Input checks.](../../../src/joint_association_audit.py)

### 33. What is unresolved about the neural-network covariance?

**Short answer:** The implementation keeps the public helper's extra division by the ensemble size, but that does not establish the sampling variance of the median-based nominal weights.

**Deeper answer:** I therefore describe the scaling as a conditional convention, rather than claiming a validated ensemble-mean interpretation of ATLAS's median estimator. [Current scientific correction.](../../../docs/reviews/2026-12-02-manuscript/SCIENTIFIC_AUDIT.md)

### 34. Why doesn't one known-target comparison prove the method works?

**Short answer:** It checks one case. It does not tell us how the complete procedure behaves over independently repeated experiments.

**Deeper answer:** Repeated coverage would require independent detector-level pseudoexperiments, the full unfolding for each and a way to check their intervals against known targets. Bootstrap replicas and model-based toys are different forms of evidence. [GO requirements.](../../../docs/PHASE7_GO_EVIDENCE_REQUIREMENTS.md)

### 35. So is the nominal generator compatible with the data?

**Short answer:** This study does not establish a calibrated compatibility verdict. It reports descriptive differences and conditional precision.

**Deeper answer:** A formal answer needs a justified uncertainty model and an appropriate reference distribution for the actual testing procedure. A small calculated quadratic or residual/SE ratio is not sufficient by itself. [Inference boundary.](../../../docs/PHASE7_GO_EVIDENCE_REQUIREMENTS.md)

### 36. How do you know the reported numbers are real and reproducible?

**Short answer:** They trace to the frozen source moments and CSVs, with exact definitions, generation code and checksums. The actual manuscript numbers were audited against those products.

**Deeper answer:** A checksum verifies file identity; independent arithmetic checks numerical consistency. Neither alone validates the physics assumptions or repeats ATLAS's unfolding. I can demonstrate a marginal sum directly from the table. [Manuscript numerical audit](../../../docs/reviews/2026-12-02-manuscript/SCIENTIFIC_AUDIT.md) and [release manifest](../../../results/four-cell-v1/manifest.json).

### 37. What would you do next if you had more time?

**Short answer:** First obtain independent review of the source-dependence and covariance assumptions. Then design a specific extension with the inputs and validation it needs.

**Deeper answer:** Possible extensions include new thresholds/generators or a carefully justified calibration study. More computation with the same assumptions is not automatically more evidence for those assumptions. [Future evidence requirements.](../../../docs/PHASE7_GO_EVIDENCE_REQUIREMENTS.md)

### 38. What did you learn from changing the project scope?

**Short answer:** I learned to separate a quantity I can compute from a scientific conclusion I can justify.

**Deeper answer:** A strong personal reflection should include one concrete example you can explain, such as paired versus independent reference uncertainty, the difference between D and estimator covariance, or the median-scaling limitation. Describe your actual learning rather than claiming every listed lesson was independently discovered. [Documented decisions](../../../docs/DECISIONS.md) and [AI/responsibility discussion](STUDY_GUIDE.md#11-ai-assistance-and-personal-responsibility).

## Practice checklist

Before the presentation, check whether you can perform these without a script:

- Explain the study in one minute and distinguish it from the earlier four-variable ambition.
- Draw and label the four cells, including equality cases.
- Reconstruct both real marginal changes from the four cell differences.
- Demonstrate the synthetic same-marginals/different-joint-table example.
- Name the two reference relationships and why they change uncertainty treatment.
- Explain why four normalized fractions have only three independent coordinates.
- State one uncertainty assumption, its alternative, and its effect on a reported number.
- Explain why conditional toys and software checks do not prove experimental coverage.
- Give the strongest supported conclusion and one conclusion the study cannot support.
- Describe AI assistance and your own understanding accurately.

For a question outside what you checked: “I have not established that. My evidence supports ____. To answer the broader question I would need ____. That is why I limit my conclusion to ____.” Follow this with a concrete limitation, not a vague excuse.
