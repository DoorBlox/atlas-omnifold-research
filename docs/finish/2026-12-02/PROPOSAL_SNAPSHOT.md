# Current proposal and completed work

This snapshot describes the study actually completed and can be used to reconcile the school's proposal table with the current article. It preserves the earlier four-dimensional ambition as history rather than describing that ambition as a completed test. It does not replace or overwrite a school working document.

## Study definition

| Field | Current project |
| --- | --- |
| Title | A Reproducible Four-Cell Analysis of Leading Charged-Jet Mass and Track Multiplicity in ATLAS 2024 OmniFold Z+Jets Data |
| Design | Descriptive secondary analysis of a published particle-level event-weight release |
| Source | ATLAS Collaboration (2024), measurement DOI 10.1103/PhysRevLett.133.261803; separate dataset DOI 10.5281/zenodo.11507450 |
| Question 1 | What are the four-cell differences, low-category marginal changes and joint log-odds contrast between unfolded real data and the shared-event nominal generator? |
| Question 2 | How do four specified DD/Sherpa correlation assumptions affect conditional standard errors, and what does a separate pseudodata comparison with independent known-target truth show? |
| Observables | Leading charged-jet mass and charged-constituent multiplicity |
| Selection | Leading charged-jet transverse momentum greater than 5 GeV |
| Fixed grid | Mass below 10.594606399536133 GeV versus at or above it; multiplicity at most 11 versus greater than 11 |
| Cell order | LL, LH, HL, HH; mass category first, multiplicity second |
| Data products | Frozen cell sums, source covariance information and mixed-weight moments in phase7-v1 and phase7-v2 |
| Main quantities | Normalized cell fractions, low-category marginals, natural log odds L, binary-indicator covariance D and conditional uncertainty sensitivity |

## Contribution and boundaries

The project reconstructs an auditable joint summary from the ATLAS release and explains how cell changes contribute to the marginal and association coordinates. It also shows how uncertainty on the chosen contrasts changes under four specified DD/Sherpa source-correlation assumptions. ATLAS performed the experimental measurement and unfolding. The present project performs downstream calculations from those released products.

ATLAS already demonstrated reuse through derived observables and selected subregions, including two-dimensional checks. The present contribution is a bounded, transparent four-cell case study with source-accounting and sensitivity explanations. A claim of the first multivariate validation or a new experimental measurement is unsupported. See the [primary paper](https://arxiv.org/html/2405.20041v3) and the [actual scientific audit](../../reviews/2026-12-02-manuscript/SCIENTIFIC_AUDIT.md).

## Completed numerical findings

The signs below always mean unfolded minus the stated reference. Percentage points apply to fractions; log odds is dimensionless.

| Quantity | Real data versus shared nominal generator | Pseudodata versus independent known-target truth |
| --- | --- | --- |
| Low-mass fraction difference | +0.3680 percentage points | -2.2976 percentage points |
| Low-multiplicity fraction difference | -1.4690 percentage points | -0.1964 percentage points |
| Log-odds difference | -0.059733 | +0.052236 |
| Conditional standard error of log-odds difference across four scenarios | 0.092321 to 0.146783 | 0.056651 to 0.112847 |

The frozen [marginal and association table](../../../results/four-cell-v1/tables/marginal_association.csv) supplies these values. The [joint cell table](../../../results/four-cell-v1/tables/joint_cells.csv) supplies the component fractions. The comparison shows the selected distributions and sensitivity of conditional uncertainty; it does not establish a calibrated generator acceptance or rejection.

## Procedure and evidence

1. Identify the primary ATLAS paper and the separate 2024 weight dataset.
2. Apply the fixed leading charged-jet selection and nominal-generator thresholds.
3. Recover four weighted cell sums and normalize each sample to one.
4. Compute cell differences, marginal sums and association coordinates using the appropriate reference.
5. Propagate conditional source covariance, using paired finite-MC moments for the real comparison and an independent target contribution for pseudodata.
6. Compare four DD/Sherpa assumptions while retaining the same observed central values.
7. Verify algebra, reconstruction and hashes, then report results and limitations with exact provenance.

The code, frozen numerical release and dated review records substantiate these steps. Software tests verify computations under stated inputs and assumptions. They do not supply experimental repeated-unfolding coverage.

## Remaining work and reflection

The manuscript and presentation require the author's review and rehearsal. Any author affiliation, acknowledgments, contributions and applicable AI-use statement must reflect real facts and school rules. The author should describe personal learning in their own words; this snapshot does not fabricate such experience.

The scientific limitations remain the two-dimensional source-correlation model, the conditional treatment of the neural-network ensemble, incomplete one-to-one mapping of all project source labels to official labels and the absence of repeated independent unfolding ensembles. A single known-target case is useful evidence about that case, not full coverage calibration. Future formal inference requires additional evidence rather than a stronger conclusion from the same descriptive numbers.
