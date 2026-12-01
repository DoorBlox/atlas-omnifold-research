# Review of the selected ATLAS four-cell manuscript

The manuscript presents a descriptive secondary analysis of published ATLAS event weights, organizing leading charged-jet mass and multiplicity into a fixed four-cell table. It reports cell, marginal and association contrasts, distinguishes a shared-event generator reference from independent pseudodata truth, and examines conditional uncertainty under four DD/Sherpa assumptions. The two research questions, results and conclusion are aligned. This review concerns the actual recovered author manuscript, not earlier assistant drafts.

**Recommendation: MINOR REVISION**, assessed against the stated descriptive aims. This is an assistant-generated review, not adviser approval, a human peer-review decision or a finding of journal-specific readiness.

## Major Concerns

1. **Section 2.3, network-ensemble variance.** The explanation of dividing replica covariance by the number of networks describes an ensemble average. The parent ATLAS paper describes nominal weights formed from the median of 100 networks, while the inspected public helper implements the additional division. The manuscript needs to distinguish the retained helper convention from an independently established variance formula for the published estimator. The existing conditional interpretation supports reporting the calculation, but not treating this justification as settled.

2. **Sections 2.3, 2.5 and 4.3, implementation attribution.** Canelli and Desai support general unfolding and correlation considerations. They do not establish the specific DD signed-count and Sherpa bin-center smoothing prescriptions stated here. The directly relevant evidence is the public helper and the repository's hash-pinned source audit. These implementation claims currently point readers to insufficiently specific sources.

3. **Sections 3.2 and 4.1, association interpretation.** The counterfactual decomposition appropriately states its ordering, but “in addition to” makes the total log-odds change sound like a third contribution. The nine-decimal indicator-covariance values also need attribution to unrounded archived fractions rather than the rounded display table. The manuscript must preserve its distinction between descriptive changes, order-dependent attribution and inferential significance.

## Minor Concerns

1. **Figure 2:** the pseudodata mass-low bar extends below the displayed −2.0 percentage-point limit. Its −2.30 label is outside the plotting range, obscuring the full magnitude.
2. **Sections 2.1–2.6 and 3.4:** future-tense wording describes completed work, and “current” test counts refer to a historical run. The dated reproducibility record should clearly distinguish historical validation from the new checkpoint.
3. **Sections 3.1, 4.1 and 4.5:** “unrolled-minus-reference,” “marginals are removed,” and cell sums “ordered by its value” are misleading local expressions. The fixed LL/LH/HL/HH ordering and specified marginals are otherwise clear.
4. **References:** all 14 entries are cited and the publication years match the verified metadata. No live Zotero citation fields were found; static citation consistency should not be described as reference-manager verification.
5. **Declarations:** author, affiliation, contributions and submission-specific declarations remain pending. The report cannot establish their correctness or the requirements of an unspecified venue.
