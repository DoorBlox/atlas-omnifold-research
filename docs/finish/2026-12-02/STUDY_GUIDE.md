# Understanding and defending the ATLAS four-cell study

Prepared 2 December 2026. This is a learning companion for the descriptive KTI, not a new analysis, an approved submission, or a claim that every possible examination question has been covered. The scientific baseline is repository revision `c7cf3b5acb8a981cf0a06bebb34d6b3c39081fce`; the frozen numerical release and its limitations remain unchanged. The author has chosen English for the slides and spoken presentation. The talk duration is not yet known.

**Start with Sections 1–4.** You should be able to explain those without reading. Then use the [decision map](DECISION_MAP.md) and [practice questions](DEFENSE_QUESTIONS.md) to deepen weak areas. The equations are there to support your explanation; memorizing symbols without understanding their inputs will not help you defend the work.

## 1. The study in a minute

> My project is a descriptive secondary analysis of the ATLAS 2024 OmniFold Z+jets release. ATLAS performed the measurement and unfolding. I reused its released weighted events to examine leading charged-jet mass and charged-particle multiplicity together in a fixed two-by-two table. The four cells show where the unfolded distribution differs from the nominal generator. I also calculated marginal fractions and association summaries, and examined how stated uncertainty-correlation assumptions change their conditional precision. The real-data comparison and the separate known-target pseudodata comparison use different reference relationships. I do not claim a calibrated generator-compatibility test because the required joint uncertainty and sampling assumptions remain unvalidated.

Use this as a starting explanation, then rewrite it in words you can defend. Do not present a memorized paragraph as evidence that you understand every part. The scope and comparison relationships are recorded in the [research decisions](../../../docs/DECISIONS.md), [scope blueprint](../../../plans/KTI_DESCRIPTIVE_SCOPE_BLUEPRINT_2026_11_08.md), and [actual manuscript audit](../../../docs/reviews/2026-12-02-manuscript/SCIENTIFIC_AUDIT.md).

### Ten answers to learn first

| Question | Essential answer |
| --- | --- |
| What did you study? | The joint normalized distribution of leading charged-jet mass and charged-particle multiplicity in one fixed selection. |
| What is the data source? | ATLAS's 2024 particle-level event-weight release, DOI `10.5281/zenodo.11507450`, associated with its 2024 measurement. |
| What is your contribution? | A reproducible downstream four-cell projection, its descriptive comparisons, and an explicit uncertainty-assumption sensitivity analysis. |
| Is this four-dimensional? | No. It has two observables, each split into two categories, making four cells. |
| Why examine a joint table? | Two separate marginal fractions do not uniquely determine how the categories occur together. |
| How were the cuts chosen? | The existing code uses nominal-generator weighted medians, then freezes the boundaries. Multiplicity ties mean the low category need not have exactly half the weight. |
| What changed in real data? | Relative to the shared nominal generator, mass-low rises by 0.3680 percentage points and multiplicity-low falls by 1.4690 points. The log-odds contrast is −0.059733. |
| What does pseudodata add? | One comparison where the target is known and independently sampled. It does not establish repeated-experiment coverage. |
| Why are the uncertainty numbers conditional? | They depend on the stated source inclusion, correlations, finite-MC treatment and approximations. Those assumptions are not all experimentally validated. |
| What can you conclude? | Describe the observed pattern and its model-dependent precision. Do not accept or reject the generator, quote a calibrated p-value, or claim a discovered physics effect. |

Sources for these answers: [frozen summary table](../../../results/four-cell-v1/tables/marginal_association.csv), [implementation of cuts](../../../src/phase7_covariance.py), [shape helpers](../../../src/shape.py), [reference-covariance implementation](../../../src/phase7_joint_reference.py), and [scope and inference requirements](../../../docs/PHASE7_GO_EVIDENCE_REQUIREMENTS.md).

A first study pass of roughly 60–90 minutes is a planning estimate, not a guarantee of mastery. Say each answer aloud, then answer one follow-up without looking. If you cannot explain a word, mark it and learn that word before adding more detail.

## 2. What happened, and what the record actually proves

The project has an earlier ambition and a later completed scope. Showing that change honestly is stronger than describing the original ambition as an achieved result.

| Stage | What the record supports | What not to imply |
| --- | --- | --- |
| Early exploration | A four-variable classifier/two-sample or formal goodness-of-fit direction was considered. | That a final four-dimensional compatibility test was completed. |
| Source and numerical work | Official event products were processed; fixed real and pseudodata projections, covariance components and source moments were archived. | That the student collected proton-collision data or trained the original ATLAS unfolding. |
| Method audit | The project examined covariance conventions, reference relationships, signed source shifts and conditional toy calculations. | That passing these checks validated every physical uncertainty model. |
| Scope decision on 8 November | A two-question descriptive study became the working direction because formal inference required evidence that was not established. | That the result was relabeled only because a chosen test gave an inconvenient p-value. The documented reason is missing inferential justification. |
| Frozen release | Five tables, four figures, code and checksums made the descriptive quantities reproducible. | That a fixed release contains the raw information needed for arbitrary new cuts. |
| Association review | A second association coordinate, D, clarified why a log-odds change is not a unique marginal-independent physical effect. | That this extra algebra is a new detector measurement or a significance test for D. |
| Manuscript recovery and review | The selected author file was identified by its historical hash and a separate reviewed derivative was produced. | That an assistant review is adviser acceptance or peer review. |
| Current preparation | The paper, slides and explanations are being completed for the assessment. | That preparing artifacts proves personal understanding or official submission. |

The dated [project history](../../../docs/PROJECT_HISTORY.md), [scope decision](../../../plans/KTI_DESCRIPTIVE_SCOPE_BLUEPRINT_2026_11_08.md), [source checkpoint](../../../docs/PHASE7_ACTUAL_DATA_CHECKPOINT.md), and [association audit](../../../docs/JOINT_ASSOCIATION_AUDIT.md) support this sequence. Older reports contain statuses valid at their own dates. Read them as history; do not overwrite the current scientific limits with an old “pass,” or treat an old missing-source warning as a current failure.

### A truthful explanation of the change

> I initially wanted a broader multivariate compatibility test. During the work, I found that calculating a test statistic was easier than justifying its uncertainty model and reference distribution. I therefore narrowed the completed study to a transparent descriptive comparison and a sensitivity analysis. This lets me report verified results without claiming a level of statistical inference that I have not established.

The record supports this methodological explanation. Any additional personal account, such as what you personally understood in October or exactly which difficulty you encountered first, must come from your recollection or a dated record. Do not invent a polished personal journey.

## 3. The physical setting, in plain language

A **jet** is a collection of particles grouped by a specified jet definition. This project concerns **charged-particle jets**, so its mass and multiplicity describe the charged constituents used in that definition. “Leading” means the highest transverse-momentum charged jet in the relevant ordering. It does not mean the most massive jet. **Transverse momentum**, written pT, is the component perpendicular to the beam direction. Mass and transverse momentum are different observables.

**Multiplicity** here is the number of charged constituents of the selected jet. **Jet mass** summarizes the combined constituent four-momenta. Two jets can have the same constituent count but different masses because the constituent momenta and relative directions can differ. Conversely, similar masses need not imply the same count. This is a physical motivation for asking how the two variables occur together, not evidence that this study has isolated a particular radiation or hadronization mechanism. See the manuscript's contextual discussion and [Larkoski, Moult and Nachman (2020)](https://doi.org/10.1016/j.physrep.2019.11.001).

**Z+jets** identifies the parent event class. The source measurement uses a Z-boson candidate reconstructed from two muons and measures several jet and event observables. ATLAS reports a simultaneous 24-observable unfolded result. This study takes two released observables and makes a coarse joint summary. It does not independently reproduce all 24 observables. The primary attribution is [ATLAS Collaboration (2024), PRL 133, 261803](https://doi.org/10.1103/PhysRevLett.133.261803).

### Detector level, particle level and unfolding

A detector has limited acceptance and resolution. Consequently, a distribution of reconstructed quantities differs from the particle-level distribution one wishes to describe. **Unfolding** estimates a particle-level distribution while accounting for those detector effects through a model and data. It does not reveal a perfectly known hidden value for every real collision.

OmniFold iteratively reweights simulated events using classifier-based comparisons. This project **uses the released weights**; it does not run the original ATLAS training. Read [Andreassen et al. (2020)](https://doi.org/10.1103/PhysRevLett.124.182001) for the method and [Arratia et al. (2022)](https://doi.org/10.1088/1748-0221/17/01/P01024) for the reuse rationale. The important bridge to the present project is simple: a weighted event can contribute to any chosen bin based on its released variables, so a new projection can be formed without rerunning unfolding. That convenience does not remove the need to propagate uncertainties for the new projection.

## 4. From event weights to the four cells

### The exact definition

Select the leading charged jet with `pT_trackj1 > 5 GeV`. The frozen mass boundary is `10.594606399536133 GeV`, and the charged-constituent boundary is 11. Use the same definition for all relevant comparisons.

| Cell | Mass condition | Multiplicity condition |
| --- | --- | --- |
| LL | mass < 10.594606399536133 GeV | count ≤ 11 |
| LH | mass < 10.594606399536133 GeV | count > 11 |
| HL | mass ≥ 10.594606399536133 GeV | count ≤ 11 |
| HH | mass ≥ 10.594606399536133 GeV | count > 11 |

The first letter always describes mass. A jet exactly at the mass boundary is high mass. A jet with exactly 11 constituents is low multiplicity. A jet with pT exactly 5 GeV does not pass this strict selection. These conventions are implemented in [shape.py](../../../src/shape.py) and [phase7_v2_extract.py](../../../src/phase7_v2_extract.py).

### Why weighted medians, and why not four equal quarters?

The code sorts each nominal-generator variable and finds the value at which cumulative generator weight first reaches half the total. This rule is explicit in [weighted_median and multiplicity_threshold](../../../src/shape.py), and the [extraction driver](../../../src/phase7_covariance.py) applies it to nominal-generator weights only.

A practical rationale is to define an interpretable central split using a reference that is fixed before examining the reported residual pattern. It avoids selecting a boundary because it produces an appealing real-data difference. It is not proof that the boundary is uniquely optimal, and the finite reference sample has its own limitations.

Multiplicity is an integer. All events with count 11 are placed on one side, so a weighted median does not guarantee an exactly 50:50 split. The nominal low-multiplicity fraction is about 0.576158. Nor would two marginal half-splits force each joint cell to contain one quarter: association between the variables can put more weight in LL and HH. The release's nominal LL fraction is about 0.434163, for example. [Evidence: frozen joint and marginal tables.](../../../results/four-cell-v1/tables/joint_cells.csv)

### What a weight means in the calculation

For a cell i, add the weights of events assigned to it:

\[
h_i=\sum_{e\,\mathrm{in\ cell}\ i}w_e,\qquad H=\sum_i h_i,\qquad p_i=h_i/H.
\]

If three illustrative events in a cell have weights 0.5, 2 and 1.5, their weighted total is 4, not 3. These numbers are a teaching example, not project data. Each sample is normalized using its own selected total. The four fractions then describe **shape within that selection**, not the absolute number of collisions or four absolute cross sections.

Because the fractions sum to one, increasing one component must be offset elsewhere. The two low-category marginals are

\[
M=p_{LL}+p_{LH},\qquad N=p_{LL}+p_{HL}.
\]

Four normalized cells have three independent shape coordinates. Knowing M and N supplies two of them. There is still one degree of freedom describing how the categories occur together.

### A hand-worked example of joint information

The following two tables are **synthetic illustrations only**. Neither is an ATLAS result.

| Cell | Table A | Table B |
| --- | ---: | ---: |
| LL | 0.25 | 0.40 |
| LH | 0.25 | 0.10 |
| HL | 0.25 | 0.10 |
| HH | 0.25 | 0.40 |
| Total | 1.00 | 1.00 |

In both tables, M = 0.50 and N = 0.50. Looking only at the two marginals would not distinguish A from B. In B, low mass occurs more often with low multiplicity, and high mass more often with high multiplicity. This is information in the joint table.

For the binary low-category indicators,

\[
D=p_{LL}-MN.
\]

A has D = 0.25 − 0.50×0.50 = 0. B has D = 0.40 − 0.25 = 0.15.

The natural log odds ratio is

\[
L=\ln\left(\frac{p_{LL}p_{HH}}{p_{LH}p_{HL}}\right).
\]

A has L = ln(1) = 0. B has L = ln(16) ≈ 2.772589. These calculations demonstrate why identical marginals need not imply identical joint distributions. They do not show a causal relation between mass and multiplicity.

**Explain it aloud:** “Both tables say half of the jets have low mass and half have low multiplicity. The second table also says those low categories tend to occur together. That extra information disappears when I only report the two halves.”

## 5. Reading the actual results correctly

All values below come from the unrounded [joint-cell table](../../../results/four-cell-v1/tables/joint_cells.csv) and [marginal/association table](../../../results/four-cell-v1/tables/marginal_association.csv). Rounded differences were calculated from the unrounded inputs, so subtracting already rounded display values can differ in the last decimal.

### The four real-data changes

| Cell | Unfolded fraction | Shared nominal-generator fraction | Unfolded − reference, percentage points |
| --- | ---: | ---: | ---: |
| LL | 0.428715 | 0.434163 | −0.5447 |
| LH | 0.074963 | 0.065836 | +0.9127 |
| HL | 0.132753 | 0.141996 | −0.9243 |
| HH | 0.363569 | 0.358006 | +0.5563 |

The mass-low marginal sums LL and LH. Its positive change is `−0.5447 + 0.9127 ≈ +0.3680` percentage points. The multiplicity-low marginal sums LL and HL. Its change is `−0.5447 − 0.9243 ≈ −1.4690` percentage points. There is no contradiction: these two marginals include different pairs of cells.

The table describes **redistribution of normalized weight**. It does not trace individual real jets physically moving from one cell to another. “LH increases” is shorthand for the fraction assigned to that cell being larger in one weighted distribution than in the reference.

### The principal summaries

| Quantity | Real unfolded − shared nominal generator | Pseudodata unfolded − independent truth |
| --- | ---: | ---: |
| Low-mass fraction, ΔM | +0.0036800854 | −0.0229756608 |
| Same difference in percentage points | +0.36800854 | −2.29756608 |
| Low-multiplicity fraction, ΔN | −0.0146902523 | −0.0019636003 |
| Same difference in percentage points | −1.46902523 | −0.19636003 |
| Log-odds contrast, ΔL | −0.0597334776 | +0.0522361448 |
| Binary-indicator covariance contrast, ΔD | −0.0001685161 | +0.0014603768 |

**Percentage points are not relative percentages.** A probability rising from 0.50 to 0.51 rises by 0.01, or one percentage point. Its relative percentage increase is 2%. The paper's cell and marginal difference charts use percentage points. L and D are dimensionless quantities with different meanings; neither should be relabeled as percentage points.

### Why use both L and D?

D compares the LL fraction with the product of the two marginals. L compares the product of concordant cells, LL×HH, with the product of discordant cells, LH×HL. Both describe the same four-cell table through different coordinates. Neither is the covariance matrix used for uncertainty propagation.

Given M, N and D, recover all four cells:

\[
\begin{aligned}
p_{LL}&=MN+D, &p_{LH}&=M(1-N)-D,\\
p_{HL}&=N(1-M)-D, &p_{HH}&=(1-M)(1-N)+D.
\end{aligned}
\]

Substituting those expressions into L shows that L depends on M, N and D together. Consequently, a change in L need not mean a change in D of a corresponding size. In the real comparison, D changes only by about −0.000169, while L changes by about −0.059733. Calling the first “statistically zero” would still be unjustified: this project has not reported a propagated standard error or significance test for ΔD. [Association audit.](../../../docs/JOINT_ASSOCIATION_AUDIT.md)

### The arithmetic path, if asked in depth

Start at the reference values `(Mq,Nq,Dq)`. Replace M and N with the unfolded values while keeping Dq fixed. Then replace Dq with Dp. For real data, the two changes in L are −0.055356372 and −0.004377106, which sum to −0.059733478. This explains how much of that log-odds contrast can be reproduced by the particular marginal adjustment. It is **order-dependent arithmetic**. Reversing the order generally changes the attribution, and neither term proves a physical mechanism. The second term is a contribution to **ΔL**, not the value of **ΔD**. [Calculation and tests.](../../../src/joint_association_audit.py)

## 6. The two comparison designs

The word “reference” hides a crucial difference unless you name the reference every time.

| Feature | Real-data comparison | Pseudodata comparison |
| --- | --- | --- |
| Unfolded side | Released real-data weighted estimate | Released unfolded pseudodata weighted estimate |
| Reference side | Nominal generator on shared simulated-event support | Independently sampled known-target truth |
| What can be examined? | How the selected weighted shapes differ | How one unfolded pseudodata result differs from its known target |
| Finite evaluation-MC relationship | Paired; mixed-weight cross-moments matter | Independent target contribution enters separately |
| What is not supplied? | A known true distribution for real data | A series of independently repeated full-unfolding experiments |

The real unfolded weights and nominal-generator weights can be applied to the same simulation rows. Their fluctuations therefore need not be independent. This does **not** mean the observed collider dataset and the generator are literally the same dataset. It describes the event support used to represent the compared weighted particle-level estimates.

Pseudodata is a constructed sample with a known target, which makes it useful for a validation exercise. Its independently sampled truth reference still has finite Monte Carlo precision. Ignoring that contribution would pretend the sampled target were known with infinite precision. The [joint-reference implementation](../../../src/phase7_joint_reference.py) accounts for the two relationships differently.

## 7. Uncertainty without pretending to have a calibrated test

### Three uses of similar words

| Term | Meaning here |
| --- | --- |
| D, binary-indicator covariance | A coordinate of a particular four-cell distribution: `pLL − MN`. |
| Covariance of estimated fractions | A 4×4 matrix describing the modeled variation and joint variation of the four estimated fractions. |
| Correlation assumption for a source | An assumption about how that particular nuisance shifts different bins together. |

The matrix's diagonal entries are variances. Its off-diagonal entries describe modeled joint variation. It is not a table of physical cause-and-effect probabilities.

### Why normalization creates a singular direction

For every normalized shape, `pLL + pLH + pHL + pHH = 1`. The sum cannot fluctuate if the normalization is enforced exactly. Therefore its modeled variance is zero, and the covariance has a null direction along the all-ones vector. One cannot simply invert the full 4×4 matrix as if all four components were independent.

The analysis works with three independent contrasts and checks the covariance there. Normalization implies **at most three** nonzero directions, not automatically three: additional degeneracy can reduce the rank further. A numerical rank-three check confirms this property for the evaluated matrices; it does not prove that the underlying source assumptions are physically correct. [Implementation and validation.](../../../src/phase7_joint_reference.py)

### How the errors propagate

If h is the vector of cell totals and H its sum, the derivative of normalization is

\[
J=\frac{I-p\mathbf{1}^{T}}{H},\qquad V_p\approx JV_hJ^T.
\]

J describes how a small count change affects all normalized fractions. The approximation is first order. It is exact for the derivative, but using that derivative to represent finite fluctuations is an approximation.

For a statistic T and contrast `T(p) − T(q)`,

\[
\operatorname{Var}(\Delta T)\approx g_p^TV_{pp}g_p+g_q^TV_{qq}g_q-2g_p^TV_{pq}g_q.
\]

The two gradients are evaluated at their **own** shapes. For M the gradient is `(1,1,0,0)`, for N it is `(1,0,1,0)`, and for L at p it is `(1/pLL,−1/pLH,−1/pHL,1/pHH)`. Small cell fractions therefore increase the magnitude of the corresponding log-odds derivatives. [Method audit.](../../../docs/reviews/2026-12-02-manuscript/SCIENTIFIC_AUDIT.md)

The cross term matters for paired quantities. Its presence does not universally make uncertainty smaller: the effect depends on the covariance and the statistic. In this project the paired finite-MC term **replaces** the measurement-only finite evaluation-MC term in the real comparison. Adding both would double-count that contribution. Other source dependencies are treated according to the stated conditional implementation; the paired correction is not a claim to have captured every learned-weight dependence.

### What the four scenarios actually change

DD denotes the data-driven unfolding-prior source; the Sherpa source concerns hidden-variable/modeling sensitivity. Two options are applied to each source: one coherent signed count-shift vector across all cells, or independent raw count-bin nuisance contributions. The four combinations retain the same central fractions and source amplitudes. Only this stipulated dependence structure changes.

For one signed count-shift vector δ:

\[
C_{\mathrm{full}}=(J\delta)(J\delta)^T,\qquad
C_{\mathrm{four\ bin}}=J\operatorname{diag}(\delta_i^2)J^T.
\]

“Independent raw bins” does not mean the resulting normalized fractions become independent; the common normalization still couples them. Dropping off-diagonal entries from the already normalized covariance would be a different operation and could violate the normalization constraint. The [correlation protocol](../../../docs/PHASE7_CORRELATION_PROTOCOL_V2.md) records the assumptions and formulas.

| DD / Sherpa option | Real conditional SE of ΔL | Pseudodata conditional SE of ΔL |
| --- | ---: | ---: |
| Full / full | 0.092321 | 0.056651 |
| Four-bin / full | 0.106422 | 0.078706 |
| Full / four-bin | 0.136904 | 0.098738 |
| Four-bin / four-bin | 0.146783 | 0.112847 |

These values are from [scenario_sensitivity.csv](../../../results/four-cell-v1/tables/scenario_sensitivity.csv). The real range is about a 59% increase from its minimum to maximum, while the pseudodata maximum is almost twice its minimum. The scenario range is **not** a confidence interval, an exhaustive uncertainty bound, or a probability distribution over which scenario is correct. It shows sensitivity to four stated choices. “Full/full” is the reporting baseline, not a demonstrated uniquely correct physical model.

### Source families, replicas and the median issue

The project contains 29 covariance components: 25 with systematic-source labels and four stochastic families. A complete one-to-one identity mapping of the 25 project labels to all 25 publication components is not established. The official one-dimensional pseudodata example uses a smaller subset; that does not authorize dropping sources from this two-dimensional projection. [Source accounting and inferential requirements.](../../../docs/PHASE7_GO_EVIDENCE_REQUIREMENTS.md)

For R replica shapes, the sample covariance uses division by `R−1`. This corrects the familiar finite-sample estimation convention under its assumptions. The network component also uses the helper's extra `/R`. However, the ATLAS nominal weights use an ensemble median. Division by R is not, by itself, proof that this procedure estimates the sampling variance of that median. The current manuscript therefore reports it as an implemented conditional convention. The real/pseudodata data-bootstrap counts are 100/25; MC-training bootstrap counts are 25 each; network ensembles contain 100 members. None of those replica counts is the number of independently repeated full experiments. [Pinned helper audit](../../../docs/PHASE7_PRIMARY_SOURCE_COVARIANCE_AUDIT.md) and [current scientific correction](../../../docs/reviews/2026-12-02-manuscript/SCIENTIFIC_AUDIT.md).

### Why a small residual divided by an SE is not the conclusion

A number can be calculated before its scientific interpretation is justified. A p-value needs a defined null hypothesis, a statistic and a reference distribution appropriate to the procedure. A statement about interval coverage needs justification that the intervals contain the true target at the claimed rate under the relevant repeated process. Conditional toys generated from an assumed covariance test consequences of that assumed model. They do not independently establish that the model describes the actual experimental/unfolding process.

The project therefore keeps calibrated compatibility inference out of scope. Avoid “the generator agrees,” “the generator is rejected,” “the difference is insignificant,” or “the uncertainty proves no difference.” A supported statement is: “These are the descriptive contrasts; their calculated precision depends on the stated conditional covariance models.” The [GO requirements](../../../docs/PHASE7_GO_EVIDENCE_REQUIREMENTS.md) explain what additional evidence would be needed.

## 8. Important edge cases and how to reason about them

These are the material cases for this pipeline, not an exhaustive list of all possible statistical or software failures.

| Case | Why it matters | Defensible handling |
| --- | --- | --- |
| A variable equals a boundary | A different equality convention moves observations between cells. | Use the frozen `<`/`≥` mass and `≤`/`>` multiplicity rules; distinguish display rounding from the exact stored cut. |
| A count is noninteger | Multiplicity is defined as an integer constituent count. | The threshold-building routine rejects noninteger count inputs. Validate the field meaning rather than silently rounding it. |
| Nonfinite variable or weight | NaN/infinity can contaminate sums or assignments. | Validate input arrays and selected fields; report the issue rather than dropping rows without a protocol. |
| H is zero or negative | The chosen normalized probability interpretation is undefined or invalid. | Stop. The implementation checks positive normalization. |
| Some cell fractions are zero | Log odds involves a product and division; it may be undefined or infinite. | Do not silently add a pseudocount. A changed estimand/regularization requires a new method and review. |
| Some cell fractions are negative | A signed weighted estimator is not automatically a valid probability table. | Separate signed source shifts from nominal probabilities. The association routines require a positive normalized shape. |
| Large negative/positive weights cancel | A large row count can conceal poor effective precision. | Inspect sums of squared weights and effective support; raw row count is not enough. |
| A weighted-median input has negative weights | The monotone cumulative-probability interpretation used by this code breaks. | The threshold routine requires nonnegative weights and positive total. Do not apply it blindly to signed alternatives. |
| A cell has little effective support | L's reciprocal-cell gradient can become unstable. | Use support checks and scrutinize approximation validity; the frozen grid passed its implemented checks, not every conceivable grid. |
| A covariance has a tiny negative eigenvalue | Floating-point effects and genuinely invalid covariance can look superficially similar. | Check scale, symmetry and numerical tolerances. Never declare all negative eigenvalues harmless. |
| Contrast covariance loses rank | Normalization may not be the only degeneracy. | Diagnose the additional null direction; do not invert a singular matrix and call it a valid statistic. |
| The reference uses the same events | Treating p and q as independent misstates finite-MC variation. | Use archived mixed moments and the correct paired term. |
| The target reference is finite and independent | Treating sampled truth as exact omits uncertainty. | Include its finite-MC contribution separately. |
| A scalar multiplier rescales all weights | Shape fractions stay the same while unnormalized totals change. | Keep shape and absolute cross-section estimands distinct. |
| Source shifts are replaced by their absolute values | Sign patterns determine covariance and normalization effects. | Retain signed shifts; unsigned magnitudes cannot recover all relationships. |
| Full correlation is called “all positive correlations” | A single nuisance can raise one bin and lower another. | A signed coherent shift can produce negative off-diagonal covariances. |
| A 1D smoothing rule is used on LL,LH,HL,HH | A linear ordering does not encode the full 2D neighborhood geometry. | Do not smooth without a justified ordering/kernel and validation. The current study does not add such smoothing. |
| A shifted normalized shape is far from nominal | First-order propagation may fail for large shifts. | Examine linearization; a numerical comparison of exact and linear normalization is narrower than physical-model validation. |
| Intermediate `(M,N,D)` produces negative cells | A proposed decomposition path leaves the probability simplex. | Check reconstructed cells. The recorded path's intermediate shapes are positive. |
| D is compared while marginals change | The allowed range and interpretation of D depend on M and N. | Report all coordinates and avoid calling ΔD a universal physical correlation effect. |
| A new bin boundary is requested | The frozen summaries no longer contain the needed within-cell event information. | Return to appropriate event-level inputs and issue a new versioned analysis. |
| A covariance model is chosen because it gives the best agreement | The choice depends on the observed outcome. | Keep the prespecified scenarios and report sensitivity; do not tune a model to manufacture reassurance. |
| A Gaussian toy leaves the simplex | Gaussian approximations do not automatically respect nonnegative probabilities. | Diagnose/report invalid draws and the approximation; silently clipping and renormalizing changes the toy model. |
| Another generator or phase space is considered | Current descriptive results need not transfer. | Present it as a new comparison requiring its own data and validation. |
| Six decimals appear in a table | Computational digits are not the same as six-decimal experimental accuracy. | Explain reproducible rounding and the conditional precision separately. |
| A software test passes | It verifies a specified behavior, not every scientific premise. | State which check passed and its boundary. Do not convert a CI badge into experimental validation. |

The real-data frozen-grid support record reports at least 5,000 effective nominal-MC events per cell and a data-bootstrap fractional uncertainty below 0.15 in every cell. These are the implemented support/precision checks; they are not a proof of calibrated coverage. The original selected nominal support contained 417,401 event rows, which should not be described as 417,401 independent unfolded measurements. [Source checkpoint.](../../../docs/PHASE7_ACTUAL_DATA_CHECKPOINT.md)

Evidence: [shape helpers](../../../src/shape.py), [joint-reference checks](../../../src/phase7_joint_reference.py), [signed-moment extraction](../../../src/phase7_v2_extract.py), [association calculation](../../../src/joint_association_audit.py), [source-correlation protocol](../../../docs/PHASE7_CORRELATION_PROTOCOL_V2.md), and [scientific review](../../../docs/reviews/2026-12-02/SCIENTIFIC_REVIEW.md). Some rows give methodological consequences or recommended handling rather than claiming every edge case was encountered in the actual data.

For advanced questions, the allowed covariance-coordinate range follows directly from requiring all four reconstructed cells to be nonnegative:

\[
\max\{-MN,-(1-M)(1-N)\}\leq D\leq\min\{M(1-N),N(1-M)\}.
\]

Strictly positive cells are needed for the finite log-odds formula. This inequality is an algebraic consequence of the four reconstruction equations, not a fitted uncertainty interval for D.

## 9. The literature and the contribution

The main gap addressed by this KTI is **a specific downstream analysis task**: reconstruct and explain this fixed joint projection and expose the effect of covariance assumptions. Do not say that no one studied jets jointly, that ATLAS checked only one-dimensional marginals, or that this is the first multidimensional unfolding. The project [bibliography and novelty audit](../../../docs/KTI_BIBLIOGRAPHY_AND_NOVELTY_AUDIT_2026_11_08.md) explicitly limits those claims.

| Source or source group | What to learn from it | What it does not establish for this project |
| --- | --- | --- |
| ATLAS 2024 measurement and separate dataset record | Parent measurement, data provenance and reuse setting. | That this exact derived covariance is officially validated. |
| Andreassen et al. (2020) | Why classifier-based iterative event reweighting can support unfolding. | That this student ran or invented OmniFold. |
| Arratia et al. (2022) | Why event-level released results enable later projections. | That arbitrary projections have no uncertainty complications. |
| Canelli et al. (2026) | Practical questions in unbinned unfolding and reuse. | A unique official 2D DD/Sherpa smoothing/correlation prescription. |
| D'Agostini (1995) | Multidimensional unfolding has a long methodological history. | That this calculation used a new Bayesian unfolding implementation. |
| Desai, Long and Nachman (2025) | Correlation among unfolded events matters for downstream inference. | That treating all released weighted rows as independent is justified. |
| Buckley et al. (2011), Gras et al. (2017), Larkoski et al. (2020) | Generators and jet substructure have several modeling ingredients and sensitivities. | Which physical mechanism caused any particular observed cell difference here. |
| Earlier ATLAS jet/track/underlying-event measurements | Relevant experimental context and limits on broad novelty claims. | That those other samples supplied the data used for these numerical results. |

Use the [actual citation audit](../../../docs/reviews/2026-12-02-manuscript/CITATION_AUDIT.md) and manuscript bibliography for complete identities. The actual manuscript has 14 entries, including one dataset. Do not call that “14 journal articles,” and do not claim to have read every paper completely if you have only studied selected sections.

## 10. A practical study and rehearsal sequence

These are suggested work blocks, not school timing requirements. Prioritize demonstrated understanding over the number of pages reread.

1. **Scope and ownership, about 20 minutes.** Give the one-minute explanation. State the two research questions. Distinguish the original broader ambition from the completed descriptive study. Name exactly what ATLAS did and what this project did.
2. **Four cells and results, about 30–45 minutes.** Draw the grid from memory. Classify a jet at both boundaries. Work the synthetic example by hand. Recalculate the two real marginal differences from the four cell differences.
3. **References and uncertainty, about 45–60 minutes.** Explain both comparison designs. Explain one conditional SE and why scenarios change precision without moving the central fractions. Distinguish D from estimator covariance.
4. **Choices and limitations, about 45–60 minutes.** Use the decision map. For each choice, give a benefit, a limitation and a plausible alternative. Learn the reasons for the inferential stop, not just the label “NO-GO.”
5. **First spoken rehearsal.** Present the core story without reading whole paragraphs. Record where you use an unexplained technical word. Fix those gaps before adding slides or mathematics.
6. **Questions and second rehearsal.** Answer the essential questions in the separate question bank. Then ask someone to interrupt at unexpected places. Practice a shorter version as well as the full version because the final time allocation is unknown.
7. **Final evidence pass.** Check that the article, proposal summary, slides and spoken claims use the same two-variable scope, comparator labels and numbers. Recheck any sentence you paraphrase that contains a negation, causal claim, uncertainty qualifier, or numerical unit.

### What to cut first if time runs short

Cut cosmetic polishing, memorizing every DOI, reading unrelated historical reports, new analyses and attempts to memorize entire equations. Preserve the research question, data/source attribution, method definitions, key results, uncertainty meaning, limitations and rehearsal. The backup material is for questions, not a requirement to say everything in the main talk.

### A reliable answer structure

Use **claim, reason, evidence, limit**:

> “I froze the thresholds using the nominal-generator weighted medians. This gives a reproducible reference-based split and avoids choosing a cut because of the reported real-data residual. The extraction code and frozen bin specification record the values. It remains one coarse partition, so I do not claim the same pattern would appear for all thresholds.”

If you do not know an answer:

> “I have not established that part. What I checked is ____. To answer the broader question, I would need ____. My present conclusion is limited to ____.”

This is precise scientific reasoning when the boundary is real. Do not use it to avoid learning a step that the manuscript claims you performed or understood.

## 11. AI assistance and personal responsibility

The present preparation includes assistant help with drafting, explanation, code/review and presentation material. Rewriting by hand does not change that provenance, and changing words does not by itself establish understanding. Use paraphrasing to make the explanation accurate and natural, then verify the science and citations again. Follow the applicable school policy and describe assistance truthfully; the policy's exact declaration wording must not be invented.

A useful personal audit has three columns: “I can explain and check this myself,” “I can follow it with the source/code open,” and “I have not yet understood or independently checked this.” Move the core claims into the first column through practice. It is acceptable for advanced implementation details to require a reference, provided you do not claim unsupported independent expertise. You must still be able to identify the assumptions that determine the interpretation.

The project can be a completed descriptive KTI while remaining unfinished as a formal generator-compatibility study. Your most defensible closing message is that the joint table makes the observed pattern auditable and that uncertainty assumptions materially affect reported precision. It does not deliver a new physics discovery or a calibrated acceptance/rejection verdict.
