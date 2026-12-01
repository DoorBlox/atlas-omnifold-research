# Actual selected manuscript: citation and editorial audit

Date: 2 December 2026 (Asia/Jakarta). Review target: the author-selected `ATLAS_Four_Cell_Science_Checked_Formatted_Equations.docx`, recovered as an attachment with a `(1)` filename suffix. SHA-256 independently checked: `e4d3e49b19e0c683bff7340769d4c646f2c1b13791551a941308aeb0182f8e62`. Repository evidence read at `b7551bfae7e2c17b87a78bd1ece25007f3a58618`.

This report describes the original, unchanged manuscript. Proposed corrections below are not evidence that a revision has been applied. Paragraph identifiers `P000`–`P111` count direct body paragraphs from zero, excluding table-contained paragraphs. They are reproducible identifiers from the source DOCX XML, not invented printed line numbers.

## Main result

The actual manuscript contains **14 unique bibliography entries, and every entry is cited in its body**. All identified author–year citations resolve to an entry; no missing or uncited bibliography entry was found. The bibliography already resolves the publication-year/title distinctions raised by the earlier DOI-seed audit. In particular, Arratia is the 2022 journal article titled *Publishing...*, Canelli is the 2026 journal publication, and Larkoski is the 2020 journal publication. The ATLAS 2024a dataset, 2024b boosted-top measurement, and 2024c OmniFold measurement remain distinct.

The main citation defect is **over-specific attribution**: P028, P033 and P082 attach general papers to exact helper-code covariance and smoothing conventions. The existing hash-pinned official-helper audit is the appropriate direct implementation evidence. A second, related correction is needed in P028: its ensemble-mean explanation does not match the parent ATLAS paper's description of median network weights. Preserve the released numerical implementation while accurately labeling what has and has not been justified.

### Actual document structure checks

| Check | Observed result |
| --- | --- |
| Source identity | Exact historical SHA-256 match |
| Body paragraphs | 112 direct body paragraphs |
| Bibliography | 14 entries, 14 unique DOI strings; 13 journal articles and one dataset |
| Citation coverage | All 14 bibliography entries used; all identified author–year citations resolved |
| Title length | 17 whitespace-separated words; no shortening needed solely for the previously reported 20-word ceiling |
| Abstract | 164 whitespace-separated words; no citations; aim, method, numerical findings and limitation present |
| Keywords | Five |
| Figures and tables | Four embedded PNG figures and three Word tables; all are called out in body text |
| Live citation fields | No `w:instrText`, `w:fldSimple`, Zotero/CSL markers or citation content controls found |
| Native bibliography XML | An empty Word `b:Sources` record labeled APA is present; this does not establish a populated bibliography manager |
| Tracked changes | No `w:ins` or `w:del` elements found in the body |
| Render verification | Not performed by this citation audit; the main document workflow separately owns full-page render inspection |

The citation text is static. This is a packaging observation, not evidence that the author never used a reference manager. Do not label this file “Zotero verified” or fabricate active fields.

## Bidirectional bibliography and claim-support map

Metadata was compared with the repository's [14-entry primary metadata audit](https://github.com/DoorBlox/atlas-omnifold-research/blob/b7551bfae7e2c17b87a78bd1ece25007f3a58618/docs/reviews/2026-12-02/BIBLIOGRAPHY_METADATA_AUDIT.md). Primary records and full text were reopened where needed to judge the actual cited statements. The support judgments below apply to the limited statements in this manuscript, not to every possible claim about the cited papers.

| Actual reference | Body locations | Claim assessed and result | Primary source |
| --- | --- | --- | --- |
| Andreassen et al. (2020), DOI `10.1103/PhysRevLett.124.182001` | P006 | Iterative simulated-event reweighting and unbinned unfolding: supported. The present project uses released weights; it does not rerun OmniFold. | [Author paper record](https://arxiv.org/abs/1911.09107) |
| Arratia et al. (2022), DOI `10.1088/1748-0221/17/01/P01024` | P006, P074 | Publishing reusable unbinned results and deriving observables after measurement: supported. The actual journal title/year are already correct. | [Journal record in KIT repository](https://publikationen.bibliothek.kit.edu/en/1000143299); [author preprint](https://arxiv.org/abs/2109.13243) |
| ATLAS Collaboration (2011), DOI `10.1103/PhysRevD.84.054001` | P008, P087 | Prior charged-track jet measurements, constituent multiplicity and generator sensitivity: supported. This is a 7 TeV minimum-bias charged-jet study, not the present Z+jets sample. | [ATLAS paper record](https://arxiv.org/abs/1107.3311) |
| ATLAS Collaboration (2019), DOI `10.1140/epjc/s10052-019-7162-0` | P008 | Charged-particle activity in Z events: supported. This measurement concerns underlying-event-sensitive distributions and has its own event selection. | [Published paper](https://link.springer.com/article/10.1140/epjc/s10052-019-7162-0) |
| ATLAS Collaboration (2024a), DOI `10.5281/zenodo.11507450` | P007, P014; DOI also P094 | Exact 2024 event-weight release: correct identity and distinct from the paper. The earlier primary metadata audit verified v1, 6 June 2024; a fresh direct Zenodo fetch timed out in this audit, so no new live dataset-content verification is claimed. | [Versioned dataset record](https://zenodo.org/records/11507450); retained metadata audit |
| ATLAS Collaboration (2024b), DOI `10.1103/PhysRevD.109.112016` | P008, P087 | Earlier one- and two-dimensional charged-component jet-substructure measurements: supported. These are boosted top-quark events with a different jet definition and kinematic selection. | [ATLAS paper record](https://arxiv.org/abs/2312.03797) |
| ATLAS Collaboration (2024c), DOI `10.1103/PhysRevLett.133.261803` | P007, P014, P074 | The 24-observable measurement, 139 fb⁻¹, 13 TeV and downstream reuse: supported. Also supplies the direct parent-method description needed for the median-ensemble clarification. | [ATLAS full text, version 3](https://arxiv.org/html/2405.20041v3) |
| ATLAS Collaboration (2025), DOI `10.1016/j.physletb.2025.139680` | P008, P087 | Track-based jet-observable context: supported. Track functions concern charged transverse-momentum fractions, not the present mass–multiplicity coordinate. | [ATLAS paper record](https://arxiv.org/abs/2502.02062) |
| Buckley et al. (2011), DOI `10.1016/j.physrep.2011.03.005` | P010, P077 | Hard scattering, showers, hadronization and other generator components influence particle-level predictions: supported as general background. It does not identify which component caused this study's observed contrast. | [Author paper record](https://arxiv.org/abs/1101.2599) |
| Canelli et al. (2026), DOI `10.1140/epjc/s10052-025-15265-9` | P006, P028, P033, P082 | Broad unbinned-unfolding, ensembling and uncertainty guidance: supported. Exact helper implementation, DD signed raw-count shifts and Sherpa bin-center smoothing: direct support is the helper source/audit, not this general citation. | [Published guide, especially §§3.5–3.7](https://link.springer.com/article/10.1140/epjc/s10052-025-15265-9) |
| D'Agostini (1995), DOI `10.1016/0168-9002(95)00274-X` | P005 | Historical multidimensional unfolding: supported. The current secondary projection does not implement this method anew. | [DESY original-publication record and abstract](https://bib-pubdb1.desy.de/record/392863) |
| Desai et al. (2025), DOI `10.1140/epjc/s10052-025-14835-1` | P010, P082 | Unfolding-induced correlations matter for downstream uncertainty: supported. It is not direct evidence for the specific Sherpa smoother or this project's conditional covariance. | [Published paper, abstract and introduction](https://link.springer.com/article/10.1140/epjc/s10052-025-14835-1) |
| Gras et al. (2017), DOI `10.1007/JHEP07(2017)091` | P010, P077 | Generator/shower/hadronization dependence of jet substructure: supported as context. No quark/gluon composition determination follows from this project's four-cell table. | [Author paper record](https://arxiv.org/abs/1704.03878) |
| Larkoski et al. (2020), DOI `10.1016/j.physrep.2019.11.001` | P008 | Broad jet-substructure interpretation: supported as background, without a causal inference about this sample. The journal year is already correct. | [Author review record](https://arxiv.org/abs/1709.04464); retained publisher-metadata audit |

The journal record for Arratia places Gillberg before Ghosh, matching the actual bibliography. Its arXiv author order places Ghosh before Gillberg. This version-specific difference is **not** a reason to “correct” the manuscript to the preprint order while citing the journal DOI. No bibliography entry needs removal or a publication-year change based on this audit. Adding dataset version v1 is a useful precision improvement if the bibliography is touched.

## Required local corrections

### C1. P028: separate helper arithmetic from a median-estimator justification

P028 explains the additional division by R as the variance of an ensemble average. The ATLAS parent paper instead says that nominal weights are the median of 100 network weights and describes an uncertainty on that median. The [existing primary-helper audit](https://github.com/DoorBlox/atlas-omnifold-research/blob/b7551bfae7e2c17b87a78bd1ece25007f3a58618/docs/PHASE7_PRIMARY_SOURCE_COVARIANCE_AUDIT.md) documents sample covariance and a further division by 100 in the code. These are different statements. The current analysis can retain that code convention as part of its stipulated conditional model; it cannot treat a mean-based explanation as verified for the released median estimator.

Suggested replacement for P028, retaining its function and counts:

> Replica covariance uses the R−1 divisor for R replicas. For the network-ensemble contribution, our implementation follows the public helper by dividing the sample covariance by R. We retain this as a convention of the conditional calculation. ATLAS describes its nominal event weight as the median of 100 network weights (ATLAS Collaboration, 2024c). The released data-bootstrap inputs contain 100 replicas for real data and 25 for pseudodata. Each sample has 25 MC-training bootstrap replicas and 100 network-ensemble members. The helper source and its audited hash are identified in Data and code availability.

The physical/calibration question remains open; no numerical divisor change is proposed. If space permits in P088, add: “The helper's network-ensemble covariance convention has not been independently calibrated here for the published median-weight estimator.” This is a scientific limitation of the current interpretation, not a failed software check.

### C2. P033 and P082: cite the implementation that establishes the claim

The published Canelli guide describes prior/hidden-variable uncertainties, but neither its accessible full text nor Desai's paper provides the specific Sherpa bin-center smoothing recipe attributed to them. The guide's Gaussian-kernel discussion concerns constructing a reweighting function; it should not be conflated with smoothing an uncertainty shift across histogram bins.

Suggested replacement for P033:

> The public one-dimensional helper represents DD unfolding by signed raw-count shifts and can smooth Sherpa shifts along ordered bin centers (see Data and code availability). Applying that smoothing to our mass-by-multiplicity grid would require an additional ordering choice or a two-dimensional kernel. We retain the signed four-cell inputs without smoothing and examine how the conditional standard error changes under different within-source DD and Sherpa correlations.

Suggested replacement for the final three sentences of P082, after its algebraic statement:

> The audited one-dimensional helper specifies replica treatment and signed shifts for its original projections (see Data and code availability). Its Sherpa smoother does not specify a two-dimensional prescription for this grid. We therefore present the four DD/Sherpa scenarios as sensitivity studies; the physical validity of a two-dimensional source model remains unverified.

Canelli and Desai remain correctly cited elsewhere, so this adjustment creates no uncited bibliography entry.

### C3. P094: give the actual helper source and the immutable audit anchor

Retain all 14 valid bibliography entries. Add a compact software-provenance sentence or paragraph in Data and code availability instead of inventing a software publication year:

> The covariance conventions were checked against `fill_cov_matrix`, `corr_matrix` and `smooth_uncertainty` in the ATLAS public `multifold_util.py` helper. The inspected file has SHA-256 `cf43074fb3635b5c484dd1f35b9dc95cea938d86d206b4a2e83ab1f739e73d7f`; its source-level audit is archived with the analysis.

Give the full links in the document:

- Official source: https://gitlab.cern.ch/atlas-physics/public/sm-z-jets-omnifold-2024/-/raw/master/multifold_util.py
- Immutable audit: https://github.com/DoorBlox/atlas-omnifold-research/blob/b7551bfae7e2c17b87a78bd1ece25007f3a58618/docs/PHASE7_PRIMARY_SOURCE_COVARIANCE_AUDIT.md

The source URL is mutable; the content hash and immutable audit supply the identity. A fresh helper web fetch failed in this audit; the successful source retrieval remains the explicitly recorded prior GitHub Actions evidence. Do not claim a newly verified official commit tag.

### C4. P037 and P069: distinguish historical test counts from the current record

The original manuscript's 107/116 counts and named run are historical records. In a newly dated revision, “the current ... workflow passed 116 tests” is stale. Refer to the historical release run explicitly and, if adding the new 130-test record, bind it to the exact completed workflow checkpoint/evidence. Avoid a floating “current tests” count that becomes false on the next commit. This is bookkeeping, not a changed physical result. The original file must remain unchanged.

## Small editorial corrections that preserve voice

| Location | Exact local issue | Minimal correction or decision |
| --- | --- | --- |
| P006, P014, P015, P018, P026, P033 | Future tense describes calculations already reported | Change only the affected “will” constructions to present/past, preserving the surrounding sentences |
| P008 | “various types of collisions” is imprecise for the cited pp measurements | “different collision energies and event samples” |
| P009 | First sentence names only low/high mass although the table classifies both observables | Add “and multiplicity”; remove duplication only if the author wants a broader language edit |
| P015 | “derived record of records” | “archived derived records” |
| P016 | “determine each ... total ... based on their sum” reverses the normalization explanation | “We normalize the four weighted cell totals by their sum” |
| P026 | “I was able to locate the archived selection” does not explain source accounting | Begin “The archived calculation includes 29 source covariance components” and retain the explicit project/ATLAS distinction |
| P040 | “unrolled-minus-reference” | “unfolded-minus-reference” |
| P055 | Nine-decimal D values are attributed to rounded Table 1 fractions | Specify “unrounded fractions in `joint_cells.csv`”; Table 1 is the display summary |
| P056 | “In addition to these two adjustments” makes the total sound like a third additive component | “The sum of these two adjustments is ...” |
| P072 | “discordant-cell model” suggests an extra model that was not defined | “discordant-cell pattern” or simply “four-cell table” |
| P073 | “after the two marginals are removed” | “after the two marginals are specified”; the operation is conditioning the parameterization, not deleting data |
| P077 | Generator configuration sounds like the sole cause of an observed data-minus-generator pattern | “This comparison assesses the nominal generator as a whole and does not isolate the effect of an individual modeling component.” |
| P085 | “This pseudodata sample includes the target finite-MC uncertainty” confuses a sample with propagated uncertainty | “Our conditional covariance includes the finite-MC uncertainty of the independent target sample.” |
| P088 | “alternative dependency within-table” | “alternative within-source correlations across the four cells” |
| P089 | “sum of each cell ordered by its value” suggests sorting by magnitude | “cell sums in the fixed LL, LH, HL, HH order” |
| P094 | Main-branch data link is mutable | Prefer an immutable release/checkpoint link for reproducibility; retain the live repo separately for development |
| P096 | Declarations remain placeholders | Leave explicitly pending author/adviser decisions; do not generate identities, funding, conflicts or AI-use declarations as if approved |

P056, the precision explanation in P055, and the repeated-use distinction in P085 merit correction because they affect meaning. Routine tense/typo fixes are low-risk. Larger style changes, removal of the first-person voice, or reorganizing all paragraphs are unnecessary for this audit.

## Paragraph-purpose review

The paper has a coherent two-question structure. The first research question is answered by the four-cell, marginal and association results; the second is answered by the four covariance scenarios and single known-target example. The conclusion preserves these two tracks. No new 4D compatibility claim should be introduced from older plans.

| Paragraph(s) | Question answered | Assessment |
| --- | --- | --- |
| P005 | Why is a joint projection different from one-variable summaries? | Appropriate opening; preserve its concrete histogram example |
| P006 | How can published unbinned weights support the projection? | Supported; tense cleanup only |
| P007 | Which ATLAS measurement and release are used? | Correct paper/dataset separation |
| P008 | Why mass and multiplicity, and what earlier measurements contextualize them? | Supported broad background; do not imply these studies use identical selections |
| P009 | Why use four cells? | Three-coordinate argument is clear; first-sentence cleanup helpful |
| P010 | Why does comparing weighted shapes require covariance care? | Correlation point supported; generator context is slightly mixed but does not require structural rewriting |
| P011 | What are the two research questions? | Explicit and aligned with reported results |
| P014–P016 | What is the design, what records implement it, and what normalization is estimated? | Three distinct paragraph roles are useful; retain them |
| P018–P019 | What is selected and how are fractions defined? | Appropriate methods placement; preserve native math |
| P020–P024 | How are L, D, comparison directions and counterfactual attribution defined? | Coherent; retain the stated order dependence |
| P026–P028 | Which source terms and covariance conventions are used? | Requires direct helper citation and mean/median clarification |
| P030–P031 | How do comparator relationships determine propagated uncertainty? | Essential real/pseudodata distinction; preserve |
| P033–P034 | Which source-correlation assumptions are varied? | Replace misplaced primary citations, not central estimates |
| P036–P037 | What does the known-target example check, and what computation was verified? | Correct scope; historical test tense needs reconciliation |
| P040, P043–P044 | What cell changes were observed and against which reference? | Table callouts and comparator note are present |
| P048, P051, P054–P056 | How do marginals and association coordinates summarize those changes? | Correct sequencing; improve unrounded-source attribution and additive wording |
| P058, P061, P064 | What changes when covariance assumptions change? | Keeps fixed central values and conditional standard errors separate |
| P068–P069 | What does the known-target case and reproducibility record establish? | No repeated-coverage claim; avoid redundant floating test counts |
| P072–P074 | What joint information do the marginals hide, and what is the contribution? | Useful interpretation; fix “removed” and “model” wording |
| P076–P078 | How far can the generator comparison be interpreted? | Restrictions are proportionate; avoid attributing data contrasts to one generator mechanism |
| P080–P082 | Why is conditional precision sensitive to source modeling? | Interpretation follows results; implementation citations need correction |
| P084–P085 | What does one target comparison mean, and what would coverage require? | Preserve the distinction between model checks and full repeated unfolding |
| P087–P089 | What is original, limited and reproducible? | Modest contribution stated; no human journal decision inferred |
| P091–P092 | What answers follow from the two questions? | Aligned descriptive conclusion; no unsupported significance claim |
| P094 | Where can the evidence and implementation be found? | Add source/hash/immutable links |
| P096 | Which author/institutional declarations are outstanding? | Correctly remains unfinished rather than invented |

The source figure media were also inspected. Figure 2 clips the pseudodata mass-low bar at −2.0 percentage points while labeling −2.30 below the axis; a derivative graphic needs enough range to show the full bar. The other figures' main labels and comparator roles were readable in the extracted media. This does not replace inspection of their size and placement in the rendered Word document.

## Acceptance boundaries

The identified changes are reversible manuscript corrections. They do not authorize editing frozen release values, changing cell definitions, silently replacing the selected source, adding calibrated p-values, asserting repeated-unfolding coverage, or claiming adviser/venue approval. The research can be improved as a descriptive KTI without solving a new inferential research problem first. Final submission still depends on the author's acceptance, actual applicable requirements, and completed declarations.

No repository or manuscript was edited by this audit. The report and its extraction are intermediate review artifacts for the main agent's evidence-backed revision.
