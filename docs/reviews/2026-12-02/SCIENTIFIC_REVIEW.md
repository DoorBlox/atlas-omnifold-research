# Scientific and reproducibility review — 2 December 2026

## Outcome and scope

The preserved four-cell analysis supports a **descriptive secondary study** and a presentation of that study, subject to the wording and figure corrections below. The inspected algebra, comparator handling and frozen numerical tables were internally consistent in the checks actually performed. This review does **not** establish frequentist coverage, approve a unique two-dimensional covariance prescription, or support a calibrated real-data generator-compatibility claim.

The review baseline is [commit 09cad08589b4245479069e5b0f673444ed53a046][R0]. Repository inspection, independent calculations, bounded primary-source reading, a fresh derived-only test run and rendered figure inspection were completed. The original 116-test selection produced 115 passes and one reproducibility-test failure. That failure was isolated to a one-ULP difference in one derived JSON scalar. A separate, narrowly scoped regression-test correction passed the original selection plus 14 new boundary cases: **130 passed**. Publication and exact-head CI of that correction are owned by the migration checkpoint, and are not claimed by this report.

The selected author manuscript is identified in the repository as **ATLAS_Four_Cell_Science_Checked_Formatted_Equations.docx**, with expected SHA-256 **e4d3e49b19e0c683bff7340769d4c646f2c1b13791551a941308aeb0182f8e62**. Its bytes were unavailable during this review. The older Google Doc ARTICLE tab and assistant v0.6 are historical context. No line-by-line review, editorial decision, reference-to-claim verification, equation-format check, complete manuscript revision or journal-readiness certification is asserted for the missing DOCX. The user-selected ECC Deep Research, GRA reviewer, NewGRA drafting and NewGRA finalization guidance informed evidence discipline and readiness criteria; a manuscript peer-review report was not invented.

## 1. Scientific contract that must survive migration

| Item | Preserved meaning |
| --- | --- |
| Data source | The ATLAS 2024 OmniFold Z+jets measurement and its specific 2024 Zenodo event-weight release |
| Analysis | A project-defined, normalized 2 × 2 projection using existing released weights |
| Selection | Leading charged jet pT_trackj1 > 5 GeV |
| Thresholds | Charged-jet mass 10.594606399536133 GeV; charged-constituent multiplicity 11 |
| Cell order | LL, LH, HL, HH; mass category first |
| Real comparator | Nominal generator on shared event support |
| Pseudodata comparator | Independent known-target truth |
| Release | Five CSVs, four SVGs and the other manifest-pinned files under results/four-cell-v1 |
| Inferential limits | G5 PROVISIONAL; G8 UNVERIFIED; G11 one known-target case; G12 UNVERIFIED; G15 NO-GO |

The thresholds and source snapshots must remain fixed when comparing the four recorded source-correlation scenarios. A new threshold study, uncertainty model or manuscript interpretation is a distinct scientific change requiring its own provenance and evidence. These constraints are explicit in [AGENTS.md][R1], the [frozen results narrative][R2] and the [correlation protocol][R3].

The primary ATLAS paper concerns 24 observables in 139 fb−1 of 13 TeV collisions. The corresponding Zenodo record is the 2024 release, with archive MD5 9b838510f41e1d5a8b26d7f3c5b2ca42. This review checked source identity without downloading the multi-gigabyte archive. A separately dated CERN Open Data product is not an interchangeable replacement for this record. [Primary ATLAS paper][P1]; [exact Zenodo record][P2].

## 2. Mathematical correctness and comparator covariance

The normalized-shape Jacobian implemented in [phase7_joint_reference.py][R4] is

\[
p=h/H,\qquad H=\mathbf{1}^{T}h,\qquad
J(h)=\frac{I-p\mathbf{1}^{T}}{H}.
\]

This has the required normalization-null property. Applying it to signed count-level nuisance shifts preserves the distinction between correlated raw-count shifts and independent raw-count-bin perturbations. In particular, a four-bin alternative uses \(J\,\mathrm{diag}(\delta_i^2)\,J^T\); diagonalizing an already normalized covariance would generally destroy its null mode. The source implementation and [protocol][R3] correctly retain this distinction.

For the real comparison, the paired finite-evaluation-MC term is

\[
J_p S_{pp}J_p^T+J_q S_{qq}J_q^T
-J_p S_{pq}J_q^T-J_q S_{pq}^T J_p^T,
\]

where the S matrices contain the retained within-cell second and mixed moments. The code checks admissible mixed moments and uses the paired term as a replacement for the measurement-only evaluation term. It does not add the same measurement term twice. Observable propagation uses each distribution's own gradient. This is the appropriate conditional algebra for the specified shared-event moment model; it is not the full learned-weight or detector/unfolding cross-covariance.

For pseudodata, the independent target term is added using the target gradient evaluated at its own normalized shape q. The fresh independent calculation reproduced

\[
\mathrm{Var}_{\mathrm{target}}(L_q)=
\sum_{i\in\{LL,LH,HL,HH\}}\frac{1}{N_{\mathrm{eff},i}},
\]

under the retained weighted-Poisson approximation. The resulting target-only log-odds standard error is **0.0013423359141068556**. This agrees with the Jacobian calculation and the historical [target-gradient audit][R5].

The source-aware construction uses sample replica covariance with the R−1 divisor and the distinct ensemble-mean treatment for the neural-network replicas. The inspected code and source audit do not equate replica counts with independently retrained experimental measurements. No mathematical defect was found in these inspected formulas for the frozen case.

## 3. Fresh numerical and reproducibility evidence

| Check actually completed | Result and limit |
| --- | --- |
| Frozen release SHA-256 verification | All 13 files named by the manifest match their hashes |
| Shape normalization | All four real/reference/pseudo/target shapes positive and normalized |
| Covariance constraints | All eight 4 × 4 scenario matrices symmetric, positive semidefinite within numerical precision, rank three at tolerance 1e−12, normalization-null residual below 1e−11 |
| Quadratic reconstruction | All eight recorded uncalibrated diagnostics independently reproduced through a three-dimensional contrast representation |
| Source accounting | All six observable source-variance sums close to their recorded full/full SE squared; variance shares sum to one |
| Target finite-MC identity | Independent effective-count and Jacobian calculations agree |
| Snapshot command | Verified v1 snapshot, 33,594 derived bytes; real source run 42324639484 and pseudo source run 42327464929 |
| Bundle regeneration | Five tables, four figures, all 12 internal checks passed; G15 remains NO_GO |
| Association CLI | Executed from committed cell fractions and produced the documented D, L and path decomposition |
| Original lightweight suite | 115 passed, 1 failed, 1 environment-plugin deprecation warning in 1.17 seconds |
| Corrected scoped suite | 130 passed, 1 environment-plugin deprecation warning in 1.10 seconds |

Independent evidence: [mathematical checks](scientific_independent_checks.json), [association calculation](scientific-association-check.json), [JSON regeneration comparison](release_regeneration_diff.json), [CSV rounding comparison](release_csv_rounding_diff.json), and [environment/test summary](validation_summary.json). The interpreter was Python 3.12.14 with NumPy 2.3.5, h5py 3.16.0 and pytest 9.2.0.

The original failure was a byte-comparison failure in results.json. Recursive comparison identified exactly one changed scalar:

| Field | Frozen | Rebuilt |
| --- | ---: | ---: |
| source_accounting.pseudo.notebook_1d_trace_share | 0.6172799515656057 | 0.6172799515656058 |

The absolute difference is **1.1102230246251565e−16**, one binary64 ULP at this value. All other JSON keys, lists and values matched. Regenerated figures, joint cells, covariance matrix, checks and narrative products matched exactly. The three CSVs already subject to bounded numerical comparison had maximum absolute differences of 2.78e−17, 6.66e−16 and 4.44e−16. This observation supports a narrowly bounded numerical-portability correction; it does not establish which library or summation detail caused the difference.

The separate fix worktree changes only the release-comparison test and its explanation. It permits at most one ULP at that named pseudodata scalar, while retaining exact JSON types, keys, list order and every other value, including the real trace share. Frozen and regenerated manifest hashes are still verified independently. Fourteen new cases cover the permitted boundary and reject larger drift, other changed values, schema/type changes and nonfinite values. No analysis source, input snapshot or frozen result was changed.

The initially available bare Python runtime lacked pytest and h5py; those first attempts did not execute the test suite or bundle generation. The later isolated environment resolved these dependency blocks. The fresh test selection is exactly the 20 scientific test files in the [lightweight workflow][R6], with the new cases confined to the existing bundle-test file. No raw-data download, complete unfolding run or networked helper retrieval was performed.

## 4. Interpretation: joint information and association

Two normalized marginal probabilities leave one independent coordinate in a positive 2 × 2 table. This supports the project's central motivation: inspecting two marginals alone does not completely specify the joint distribution. The [independent association audit][R7] correctly distinguishes the binary-indicator covariance

\[
D=p_{LL}-MN
\]

from the log odds ratio

\[
L=\log\!\left(\frac{p_{LL}p_{HH}}{p_{LH}p_{HL}}\right).
\]

It also distinguishes D from the 4 × 4 covariance matrix of the estimated shape. Those are different mathematical objects.

| Descriptive difference, unfolded minus comparator | Real vs shared generator | Pseudodata vs independent truth |
| --- | ---: | ---: |
| Low-mass marginal ΔM | +0.0036800854 | −0.0229756608 |
| Low-multiplicity marginal ΔN | −0.0146902523 | −0.0019636003 |
| Binary-indicator covariance ΔD | −0.0001685161 | +0.0014603768 |
| Log odds ΔL | −0.0597334776 | +0.0522361448 |

These figures were independently reconstructed from the committed fractions. A small numerical ΔD is not a tested absence of association change. No uncertainty for ΔD was established by the additional audit.

The real ΔL is largely reproduced by changing the marginals while holding the reference D fixed along the audit's specified path. The path is arithmetic and order-dependent; it does not establish a causal mechanism. The manuscript should describe L as a joint-association summary and avoid presenting ΔL as a uniquely marginal-independent physical correlation shift. Retain both coordinates if the author chooses to add this descriptive check, with clear definitions and without replacing the original L figures.

## 5. Uncertainty questions that remain open

The official usage recommendations support a default fully correlated treatment and consideration of alternatives for two-point uncertainties, with pseudodata checking before real-data conclusions. They also specify effective-event and statistical-precision conditions. These recommendations motivate the existing sensitivity study; they do not supply a uniquely validated normalized 2D covariance. [ATLAS paper, supplemental user guide, Section 2][P1].

The [primary helper audit][R8] records successful retrieval of the official 1D helper, its complete SHA-256 and separately pinned function hashes. The current review inspected that audit and the repository guard, but did not repeat the remote retrieval. Its 1D source verification is historical evidence, not a newly performed upstream-content verification.

The remaining uncertainties are substantive:

- The DD and Sherpa hidden-variable correlations across this 2D partition are model choices. Their four alternatives must remain prespecified, rather than selected for better real-data agreement.
- Dependencies between learned event weights, source families and the reference are not fully represented by the conditional finite-MC correction.
- The 29 project families and the narrower public notebook selection have materially different inclusion scope. The 25 systematic-labelled project entries are not proven to map one-to-one to the published components.
- One known-target pseudodata case cannot demonstrate repeated-experiment coverage. Gaussian or replica-conditional toys check the stipulated model, not every stage of experimental retraining and unfolding.
- The observed real log-odds conditional SE range, 0.092321–0.146783, and pseudo range, 0.056651–0.112847, display sensitivity to assumptions; they are not validated coverage intervals.

The independent paper *Unbinned inference with correlated events* examines inference consequences of unfolding-induced event correlations. It supports careful treatment of dependence, but does not validate or invalidate this project's particular 2D prescription by itself. [Desai, Long and Nachman, 2025][P3]. A passing regression suite cannot resolve these scientific questions.

## 6. Figure inspection and presentation readiness

All four committed SVGs were rendered using Inkscape and visually inspected. Their percentages, signs and source labels were compared with the corresponding tables. Rendered review copies were inspected in the local review workspace; those PNG convenience copies are not a new scientific release. The original SVGs remain in the frozen public release.

| Figure | Finding | Action for a new presentation derivative |
| --- | --- | --- |
| 1. Joint shapes | Cell mapping, row/column categories and displayed percentages consistent | Preserve the mass-first cell definitions and identify the real reference as shared-event nominal generator |
| 2. Cell/marginal differences | The pseudodata mass-low row label overlaps its −2.298 pp value | Reserve separate label and numeric columns or increase panel width; retain the exact numeric data |
| 3. Source variance shares | Displays the five largest model-conditional contributions; values agree with tables | Explain that shares describe the chosen variance model, not causal probabilities |
| 4. Correlation sensitivity | Numeric values agree; footer says “G5/G12 provisional,” which conflicts with G12 UNVERIFIED | Use the authoritative gate wording in a separately versioned slide/figure derivative |

The frozen figures remain evidence and should retain their hashes. A corrected derivative should identify its source release, preserve numerical content and record the layout/text changes. Existing figures should not be inserted into a final deck without correcting the visible overlap and gate wording.

A defensible presentation can answer, in order: what scientific question motivates the joint view; what released ATLAS material was reused; how the fixed four-cell partition is defined; what the actual real and pseudodata fractions show; what marginals and joint summaries add; how uncertainty changes under the prespecified assumptions; and what conclusions remain unsupported. This is a content sequence, not a claim that any school rubric or journal template has been satisfied. Exact slide count, audience level and school requirements belong to the separately reviewed KTI material.

## 7. Bookkeeping contradictions requiring explicit reconciliation

These are contradictions in the reviewed baseline, not permission to erase history.

| Location | Conflicting or outdated text | Required meaning after migration |
| --- | --- | --- |
| references/doi-seeds.txt vs current README/PR wording | Seed header: “Import seeds extracted from 14 unique bibliography entries in v0.3.” Current wording attributes the seeds to assistant v0.6. | Keep the 14 DOI strings; record intermediate-draft lineage as inconsistent/unresolved until an actual source proves it |
| PHASE7_CORRELATION_PROTOCOL_V2.md | Early text says helper retrieved and SHA-256 verified; final paragraph says the 1D smoothing code “remains independently inaccessible.” | Preserve the older access history but mark it superseded by the named source audit |
| PHASE7_REFERENCE_MC_COVARIANCE_AUDIT.md | Section 4 says helper bodies remain unverified; final paragraph calls real shared-event mixed moments still missing | Mark the document's v1-era access/extraction limits historical; link v2 moments and the subsequent source verification |
| PHASE7_NOTEBOOK_METHOD_RECONCILIATION.md | Older future-extraction wording persists | Distinguish the historical proposal from completed extraction and still-open physical covariance questions |
| Current manuscript work unit | Bibliography/manuscript work can appear ready while selected DOCX bytes are absent | Record exact-file recovery as the prerequisite; permit preparatory DOI metadata work without pretending the claim audit is complete |

Relevant baseline evidence: [seed list][R9], [correlation protocol][R3], [reference-MC audit][R5], [helper audit][R8]. Historical limitations must not be restated as current failures, and successful source retrieval must not be mistaken for complete scientific validation.

## 8. References and finalization

The 14 DOI seeds provide a useful starting inventory, not a verified bibliography for the selected manuscript. A full claim audit requires the actual citation-bearing DOCX, including tables, equations, captions and references. Each citation then needs an exact claim, location, supporting source passage and a judgement of whether the passage supports that claim at the stated strength.

Primary-source lookups in this review confirmed the central ATLAS paper and dataset identities, the original OmniFold paper, and metadata for several background sources. Two publication-year distinctions merit checking against the actual bibliography once recovered:

- *A practical guide to unbinned unfolding*, DOI 10.1140/epjc/s10052-025-15265-9, was published in EPJC 86, 106 on **2 February 2026**. The “2025” in the DOI does not make its journal publication year 2025. [Publisher record][P4].
- The Larkoski–Moult–Nachman jet-substructure review has an earlier arXiv revision history and DOI 10.1016/j.physrep.2019.11.001. The author preprint establishes the work/DOI identity; final journal-year formatting should be taken from the publisher record when generating the final bibliography. [Author preprint][P5].

No journal has been selected with supplied author guidelines for this review. Journal-specific word limits, reference style, declarations, figure resolution, data-availability text and submission package requirements therefore remain unassessed. The GRA finalization criteria cannot be converted into a compliance claim by filling a generic template.

## 9. Ordered next actions

1. Complete the migration and focused portability fix with preservation checks and exact-head CI, keeping the frozen science unchanged.
2. Recover the exact selected DOCX or obtain an explicitly designated newer author file. Verify its hash and record any supersession.
3. Audit that manuscript paragraph by paragraph against the frozen tables, current association audit and primary sources; separate confirmed results, assumptions and open questions.
4. Reconcile citations and bibliography, including draft lineage and publication metadata; preserve the author's question-driven paragraph structure.
5. Prepare separately versioned presentation figures with the two identified corrections and current gate wording.
6. Draft the presentation around the bounded descriptive findings and the actual KTI criteria. Treat any proposed inferential expansion as a new scientific work unit with its own protocol and evidence.

## Evidence links

[R0]: https://github.com/DoorBlox/atlas-omnifold-research/tree/09cad08589b4245479069e5b0f673444ed53a046
[R1]: https://github.com/DoorBlox/atlas-omnifold-research/blob/09cad08589b4245479069e5b0f673444ed53a046/AGENTS.md
[R2]: https://github.com/DoorBlox/atlas-omnifold-research/blob/09cad08589b4245479069e5b0f673444ed53a046/results/four-cell-v1/MANUSCRIPT_RESULTS.md
[R3]: https://github.com/DoorBlox/atlas-omnifold-research/blob/09cad08589b4245479069e5b0f673444ed53a046/docs/PHASE7_CORRELATION_PROTOCOL_V2.md
[R4]: https://github.com/DoorBlox/atlas-omnifold-research/blob/09cad08589b4245479069e5b0f673444ed53a046/src/phase7_joint_reference.py
[R5]: https://github.com/DoorBlox/atlas-omnifold-research/blob/09cad08589b4245479069e5b0f673444ed53a046/docs/PHASE7_REFERENCE_MC_COVARIANCE_AUDIT.md
[R6]: https://github.com/DoorBlox/atlas-omnifold-research/blob/09cad08589b4245479069e5b0f673444ed53a046/.github/workflows/atlas-phase7-lite.yml
[R7]: https://github.com/DoorBlox/atlas-omnifold-research/blob/09cad08589b4245479069e5b0f673444ed53a046/docs/JOINT_ASSOCIATION_AUDIT.md
[R8]: https://github.com/DoorBlox/atlas-omnifold-research/blob/09cad08589b4245479069e5b0f673444ed53a046/docs/PHASE7_PRIMARY_SOURCE_COVARIANCE_AUDIT.md
[R9]: https://github.com/DoorBlox/atlas-omnifold-research/blob/09cad08589b4245479069e5b0f673444ed53a046/references/doi-seeds.txt
[P1]: https://arxiv.org/html/2405.20041v3
[P2]: https://zenodo.org/records/11507450
[P3]: https://link.springer.com/article/10.1140/epjc/s10052-025-14835-1
[P4]: https://link.springer.com/article/10.1140/epjc/s10052-025-15265-9
[P5]: https://arxiv.org/abs/1709.04464
