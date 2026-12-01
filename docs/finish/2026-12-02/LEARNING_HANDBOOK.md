# ATLAS four cell learning and defence handbook

English study companion and oral defence practice

The completed study describes a fixed joint mass and multiplicity projection of released ATLAS weights and the sensitivity of its calculated precision to stated assumptions. The task now is to understand that result, explain the choices, and keep each conclusion within its evidence.

## Quick route through the handbook

**Begin with the core explanation and your own spoken answers.** This handbook consolidates the existing study guide, decision map and question bank. Its deeper material is a reference for weak areas and follow-up questions, not a script to deliver in full.

| Priority | What to do | Demonstrate before moving on |
| --- | --- | --- |
| 1 Core story | Read Part I sections 1–4. | Explain who measured the data, what you computed, and how the four cells work. |
| 2 Actual results | Read Part I sections 5–7. | Derive both marginal changes and explain why the uncertainty is conditional. |
| 3 Choices | Select relevant entries in Part II. | Give a benefit, an alternative and a limit for each important choice. |
| 4 Questions | Practise Part III aloud. | Answer in ordinary words before expanding to equations. |
| 5 Deep gaps | Use Part IV only where needed. | Work the examples and explain each symbol you use. |

**If only one study session remains:** prioritize questions 1–8, 12–16, 18–24 and 28–35, then rehearse the talk twice. Spend time fixing the answers you cannot explain rather than reading every historical report. These are preparation suggestions; actual talk and question timing remain unknown.

**Three statements to protect when paraphrasing:** real data use a shared nominal-generator reference; pseudodata use independently sampled known truth; changing the four source-correlation scenarios changes conditional precision while the reported central fractions stay fixed.

## Navigation

- [Part I Core understanding](#part-one)
- [Part II Decisions and alternatives](#part-two)
- [Part III Forty four defence questions](#part-three)
- [Part IV Worked explanations and glossary](#part-four)
- [Source and scope record](#source-record)

Word headings provide an additional navigation pane. Blue links open the source evidence at a fixed recovered repository revision. Teaching examples are explicitly distinguished from the actual frozen numbers.

# Part I Core understanding {#part-one}

Prepared 2 December 2026. This is a learning companion for the descriptive KTI, not a new analysis, an approved submission, or a claim that every possible examination question has been covered. The scientific baseline is repository revision `c7cf3b5acb8a981cf0a06bebb34d6b3c39081fce`; the frozen numerical release and its limitations remain unchanged. The author has chosen English for the slides and spoken presentation. The talk duration is not yet known.

**Start with Sections 1–4.** You should be able to explain those without reading. Then use the [decision map](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/docs/finish/2026-12-02/DECISION_MAP.md) and [practice questions](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/docs/finish/2026-12-02/DEFENSE_QUESTIONS.md) to deepen weak areas. The equations are there to support your explanation; memorizing symbols without understanding their inputs will not help you defend the work.

## 1. The study in a minute

> My project is a descriptive secondary analysis of the ATLAS 2024 OmniFold Z+jets release. ATLAS performed the measurement and unfolding. I reused its released weighted events to examine leading charged-jet mass and charged-particle multiplicity together in a fixed two-by-two table. The four cells show where the unfolded distribution differs from the nominal generator. I also calculated marginal fractions and association summaries, and examined how stated uncertainty-correlation assumptions change their conditional precision. The real-data comparison and the separate known-target pseudodata comparison use different reference relationships. I do not claim a calibrated generator-compatibility test because the required joint uncertainty and sampling assumptions remain unvalidated.

Use this as a starting explanation, then rewrite it in words you can defend. Do not present a memorized paragraph as evidence that you understand every part. The scope and comparison relationships are recorded in the [research decisions](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/docs/DECISIONS.md), [scope blueprint](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/plans/KTI_DESCRIPTIVE_SCOPE_BLUEPRINT_2026_11_08.md), and [actual manuscript audit](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/docs/reviews/2026-12-02-manuscript/SCIENTIFIC_AUDIT.md).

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

Sources for these answers: [frozen summary table](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/results/four-cell-v1/tables/marginal_association.csv), [implementation of cuts](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/src/phase7_covariance.py), [shape helpers](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/src/shape.py), [reference-covariance implementation](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/src/phase7_joint_reference.py), and [scope and inference requirements](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/docs/PHASE7_GO_EVIDENCE_REQUIREMENTS.md).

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

The dated [project history](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/docs/PROJECT_HISTORY.md), [scope decision](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/plans/KTI_DESCRIPTIVE_SCOPE_BLUEPRINT_2026_11_08.md), [source checkpoint](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/docs/PHASE7_ACTUAL_DATA_CHECKPOINT.md), and [association audit](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/docs/JOINT_ASSOCIATION_AUDIT.md) support this sequence. Older reports contain statuses valid at their own dates. Read them as history; do not overwrite the current scientific limits with an old “pass,” or treat an old missing-source warning as a current failure.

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

The first letter always describes mass. A jet exactly at the mass boundary is high mass. A jet with exactly 11 constituents is low multiplicity. A jet with pT exactly 5 GeV does not pass this strict selection. These conventions are implemented in [shape.py](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/src/shape.py) and [phase7_v2_extract.py](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/src/phase7_v2_extract.py).

### Why weighted medians, and why not four equal quarters?

The code sorts each nominal-generator variable and finds the value at which cumulative generator weight first reaches half the total. This rule is explicit in [weighted_median and multiplicity_threshold](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/src/shape.py), and the [extraction driver](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/src/phase7_covariance.py) applies it to nominal-generator weights only.

A practical rationale is to define an interpretable central split using a reference that is fixed before examining the reported residual pattern. It avoids selecting a boundary because it produces an appealing real-data difference. It is not proof that the boundary is uniquely optimal, and the finite reference sample has its own limitations.

Multiplicity is an integer. All events with count 11 are placed on one side, so a weighted median does not guarantee an exactly 50:50 split. The nominal low-multiplicity fraction is about 0.576158. Nor would two marginal half-splits force each joint cell to contain one quarter: association between the variables can put more weight in LL and HH. The release's nominal LL fraction is about 0.434163, for example. [Evidence: frozen joint and marginal tables.](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/results/four-cell-v1/tables/joint_cells.csv)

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

All values below come from the unrounded [joint-cell table](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/results/four-cell-v1/tables/joint_cells.csv) and [marginal/association table](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/results/four-cell-v1/tables/marginal_association.csv). Rounded differences were calculated from the unrounded inputs, so subtracting already rounded display values can differ in the last decimal.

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

Substituting those expressions into L shows that L depends on M, N and D together. Consequently, a change in L need not mean a change in D of a corresponding size. In the real comparison, D changes only by about −0.000169, while L changes by about −0.059733. Calling the first “statistically zero” would still be unjustified: this project has not reported a propagated standard error or significance test for ΔD. [Association audit.](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/docs/JOINT_ASSOCIATION_AUDIT.md)

### The arithmetic path, if asked in depth

Start at the reference values `(Mq,Nq,Dq)`. Replace M and N with the unfolded values while keeping Dq fixed. Then replace Dq with Dp. For real data, the two changes in L are −0.055356372 and −0.004377106, which sum to −0.059733478. This explains how much of that log-odds contrast can be reproduced by the particular marginal adjustment. It is **order-dependent arithmetic**. Reversing the order generally changes the attribution, and neither term proves a physical mechanism. The second term is a contribution to **ΔL**, not the value of **ΔD**. [Calculation and tests.](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/src/joint_association_audit.py)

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

Pseudodata is a constructed sample with a known target, which makes it useful for a validation exercise. Its independently sampled truth reference still has finite Monte Carlo precision. Ignoring that contribution would pretend the sampled target were known with infinite precision. The [joint-reference implementation](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/src/phase7_joint_reference.py) accounts for the two relationships differently.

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

The analysis works with three independent contrasts and checks the covariance there. Normalization implies **at most three** nonzero directions, not automatically three: additional degeneracy can reduce the rank further. A numerical rank-three check confirms this property for the evaluated matrices; it does not prove that the underlying source assumptions are physically correct. [Implementation and validation.](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/src/phase7_joint_reference.py)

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

The two gradients are evaluated at their **own** shapes. For M the gradient is `(1,1,0,0)`, for N it is `(1,0,1,0)`, and for L at p it is `(1/pLL,−1/pLH,−1/pHL,1/pHH)`. Small cell fractions therefore increase the magnitude of the corresponding log-odds derivatives. [Method audit.](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/docs/reviews/2026-12-02-manuscript/SCIENTIFIC_AUDIT.md)

The cross term matters for paired quantities. Its presence does not universally make uncertainty smaller: the effect depends on the covariance and the statistic. In this project the paired finite-MC term **replaces** the measurement-only finite evaluation-MC term in the real comparison. Adding both would double-count that contribution. Other source dependencies are treated according to the stated conditional implementation; the paired correction is not a claim to have captured every learned-weight dependence.

### What the four scenarios actually change

DD denotes the data-driven unfolding-prior source; the Sherpa source concerns hidden-variable/modeling sensitivity. Two options are applied to each source: one coherent signed count-shift vector across all cells, or independent raw count-bin nuisance contributions. The four combinations retain the same central fractions and source amplitudes. Only this stipulated dependence structure changes.

For one signed count-shift vector δ:

\[
C_{\mathrm{full}}=(J\delta)(J\delta)^T,\qquad
C_{\mathrm{four\ bin}}=J\operatorname{diag}(\delta_i^2)J^T.
\]

“Independent raw bins” does not mean the resulting normalized fractions become independent; the common normalization still couples them. Dropping off-diagonal entries from the already normalized covariance would be a different operation and could violate the normalization constraint. The [correlation protocol](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/docs/PHASE7_CORRELATION_PROTOCOL_V2.md) records the assumptions and formulas.

| DD / Sherpa option | Real conditional SE of ΔL | Pseudodata conditional SE of ΔL |
| --- | ---: | ---: |
| Full / full | 0.092321 | 0.056651 |
| Four-bin / full | 0.106422 | 0.078706 |
| Full / four-bin | 0.136904 | 0.098738 |
| Four-bin / four-bin | 0.146783 | 0.112847 |

These values are from [scenario_sensitivity.csv](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/results/four-cell-v1/tables/scenario_sensitivity.csv). The real range is about a 59% increase from its minimum to maximum, while the pseudodata maximum is almost twice its minimum. The scenario range is **not** a confidence interval, an exhaustive uncertainty bound, or a probability distribution over which scenario is correct. It shows sensitivity to four stated choices. “Full/full” is the reporting baseline, not a demonstrated uniquely correct physical model.

### Source families, replicas and the median issue

The project contains 29 covariance components: 25 with systematic-source labels and four stochastic families. A complete one-to-one identity mapping of the 25 project labels to all 25 publication components is not established. The official one-dimensional pseudodata example uses a smaller subset; that does not authorize dropping sources from this two-dimensional projection. [Source accounting and inferential requirements.](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/docs/PHASE7_GO_EVIDENCE_REQUIREMENTS.md)

For R replica shapes, the sample covariance uses division by `R−1`. This corrects the familiar finite-sample estimation convention under its assumptions. The network component also uses the helper's extra `/R`. However, the ATLAS nominal weights use an ensemble median. Division by R is not, by itself, proof that this procedure estimates the sampling variance of that median. The current manuscript therefore reports it as an implemented conditional convention. The real/pseudodata data-bootstrap counts are 100/25; MC-training bootstrap counts are 25 each; network ensembles contain 100 members. None of those replica counts is the number of independently repeated full experiments. [Pinned helper audit](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/docs/PHASE7_PRIMARY_SOURCE_COVARIANCE_AUDIT.md) and [current scientific correction](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/docs/reviews/2026-12-02-manuscript/SCIENTIFIC_AUDIT.md).

### Why a small residual divided by an SE is not the conclusion

A number can be calculated before its scientific interpretation is justified. A p-value needs a defined null hypothesis, a statistic and a reference distribution appropriate to the procedure. A statement about interval coverage needs justification that the intervals contain the true target at the claimed rate under the relevant repeated process. Conditional toys generated from an assumed covariance test consequences of that assumed model. They do not independently establish that the model describes the actual experimental/unfolding process.

The project therefore keeps calibrated compatibility inference out of scope. Avoid “the generator agrees,” “the generator is rejected,” “the difference is insignificant,” or “the uncertainty proves no difference.” A supported statement is: “These are the descriptive contrasts; their calculated precision depends on the stated conditional covariance models.” The [GO requirements](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/docs/PHASE7_GO_EVIDENCE_REQUIREMENTS.md) explain what additional evidence would be needed.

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

The real-data frozen-grid support record reports at least 5,000 effective nominal-MC events per cell and a data-bootstrap fractional uncertainty below 0.15 in every cell. These are the implemented support/precision checks; they are not a proof of calibrated coverage. The original selected nominal support contained 417,401 event rows, which should not be described as 417,401 independent unfolded measurements. [Source checkpoint.](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/docs/PHASE7_ACTUAL_DATA_CHECKPOINT.md)

Evidence: [shape helpers](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/src/shape.py), [joint-reference checks](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/src/phase7_joint_reference.py), [signed-moment extraction](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/src/phase7_v2_extract.py), [association calculation](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/src/joint_association_audit.py), [source-correlation protocol](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/docs/PHASE7_CORRELATION_PROTOCOL_V2.md), and [scientific review](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/docs/reviews/2026-12-02/SCIENTIFIC_REVIEW.md). Some rows give methodological consequences or recommended handling rather than claiming every edge case was encountered in the actual data.

For advanced questions, the allowed covariance-coordinate range follows directly from requiring all four reconstructed cells to be nonnegative:

\[
\max\{-MN,-(1-M)(1-N)\}\leq D\leq\min\{M(1-N),N(1-M)\}.
\]

Strictly positive cells are needed for the finite log-odds formula. This inequality is an algebraic consequence of the four reconstruction equations, not a fitted uncertainty interval for D.

## 9. The literature and the contribution

The main gap addressed by this KTI is **a specific downstream analysis task**: reconstruct and explain this fixed joint projection and expose the effect of covariance assumptions. Do not say that no one studied jets jointly, that ATLAS checked only one-dimensional marginals, or that this is the first multidimensional unfolding. The project [bibliography and novelty audit](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/docs/KTI_BIBLIOGRAPHY_AND_NOVELTY_AUDIT_2026_11_08.md) explicitly limits those claims.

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

Use the [actual citation audit](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/docs/reviews/2026-12-02-manuscript/CITATION_AUDIT.md) and manuscript bibliography for complete identities. The actual manuscript has 14 entries, including one dataset. Do not call that “14 journal articles,” and do not claim to have read every paper completely if you have only studied selected sections.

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


# Part II Decisions and alternatives {#part-two}

Prepared 2 December 2026 for the current descriptive study. Use this with the [study guide](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/docs/finish/2026-12-02/STUDY_GUIDE.md). This map distinguishes **recorded decisions**, **mathematical consequences**, **retrospective explanations of tradeoffs**, and **unresolved choices**. A reasonable justification is not automatically evidence of the author's historical motivation.

## 1. Scope, data and measurement choices


### Use a descriptive secondary analysis

**Evidence status:** Recorded scope decision, R-01

**Reasons and benefits:** Reports source-backed results now; makes assumptions visible; avoids an unjustified compatibility verdict.

**Alternatives and costs:** A calibrated test could answer a stronger inferential question but needs a defensible covariance/sampling model and appropriate validation.

**What the project established:** The completed scope answers two descriptive/sensitivity research questions. Formal inference remains outside its accepted claims.


### Use the 2024 ATLAS release

**Evidence status:** Recorded decision, R-02

**Reasons and benefits:** Gives a documented source measurement and reusable event weights; fixes the input identity.

**Alternatives and costs:** Other measurements or later releases may cover different selections and products and cannot be substituted silently.

**What the project established:** The dataset DOI and parent paper are separately identified.


### Reuse released weights

**Evidence status:** Recorded implementation

**Reasons and benefits:** Makes downstream projections possible; avoids rerunning the experimental detector correction; permits transparent source attribution.

**Alternatives and costs:** Reperforming full unfolding would require additional inputs, training/procedure choices and validation.

**What the project established:** This project's pipeline begins downstream of ATLAS's measurement and unfolding.


### Choose leading charged-jet mass and multiplicity

**Evidence status:** Recorded variables; physical motivation in manuscript

**Reasons and benefits:** Mass and count describe different features; a joint table is interpretable; the variables are available in the release.

**Alternatives and costs:** More observables could capture richer dependence but need a higher-dimensional representation, more support and more uncertainty modeling.

**What the project established:** The analysis shows this particular pair. It does not prove the pair is optimal or isolate a specific physics mechanism.


### Require leading charged-jet pT > 5 GeV

**Evidence status:** Recorded selection and source-guidance connection

**Reasons and benefits:** Defines the selected sample and implements the source usage recommendation recorded in the protocol; avoids silently mixing invalid/no-selected-jet categories with the chosen jet study.

**Alternatives and costs:** Another threshold defines another estimand and requires new extraction/support checks.

**What the project established:** The strict cut is frozen and the source protocol documents the recommendation. Do not claim optimization for maximal precision.


### Form a 2×2 table

**Evidence status:** Recorded decision, R-03; tradeoffs explanatory

**Reasons and benefits:** Compact enough to inspect by hand; retains one association coordinate beyond two marginals; easier to check support and covariance than a very fine grid.

**Alternatives and costs:** Finer bins preserve within-region detail but can have weaker support and a more demanding covariance. An unbinned statistic would need its own inference design.

**What the project established:** Four-cell arithmetic and support were checked. Coarsening loses within-cell information and other correlations.


### Use nominal-generator weighted medians for both cuts

**Evidence status:** Directly implemented

**Reasons and benefits:** Uses a reference-based and reproducible rule; avoids tuning thresholds to the reported real-data residual; targets central marginal splits.

**Alternatives and costs:** Physics-motivated fixed values, quantiles or adaptive bins could be sensible, but each changes the projection. Multiple explored cuts create selection issues.

**What the project established:** Exact mass and integer thresholds are frozen. The code uses cumulative generator weights, not unweighted row counts.


### Put count 11 in the low category

**Evidence status:** Direct code convention

**Reasons and benefits:** Gives an unambiguous exhaustive partition; respects the indivisibility of integer counts under the chosen rule.

**Alternatives and costs:** Putting ties high changes marginal fractions and all downstream statistics; splitting tied events would require another convention.

**What the project established:** The nominal low-count fraction is about 0.576158, so “the median guarantees half in each category” is false here.


### Normalize each distribution within the selected sample

**Evidence status:** Recorded estimand

**Reasons and benefits:** Compares composition with a fixed four-cell total; separates shape from rate; makes fractions directly interpretable.

**Alternatives and costs:** Absolute cross sections need the correct selected-sample normalization and its uncertainty, not arbitrary multiplication by an inclusive number.

**What the project established:** Fractions sum to one and differences sum to zero. Rate information is intentionally absent.


Sources: [binding decisions](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/docs/DECISIONS.md), [scope blueprint](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/plans/KTI_DESCRIPTIVE_SCOPE_BLUEPRINT_2026_11_08.md), [shape helpers](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/src/shape.py), [cut construction](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/src/phase7_covariance.py), [source-guided protocol](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/docs/PHASE7_CORRELATION_PROTOCOL_V2.md), and [actual manuscript scientific audit](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/docs/reviews/2026-12-02-manuscript/SCIENTIFIC_AUDIT.md). The statement about why central cuts are useful is a methodological explanation, not a claim that the record documents every personal reason for selecting them.

## 2. Summary statistics and comparison choices


### Report all four cell fractions and differences

**Why this is useful:** Shows where normalized weight differs; allows direct checking of marginal sums.

**Alternative or tradeoff:** Reporting only a scalar could conceal compensating cell changes.

**Boundary to state:** Differences are descriptive, and cells are constrained rather than independent.


### Report the two low-category marginals

**Why this is useful:** Answers understandable questions about the selected categories; links joint results to familiar one-variable summaries.

**Alternative or tradeoff:** Full one-variable histograms retain more detail within low/high regions.

**Boundary to state:** The two marginals do not determine the joint table.


### Report natural log odds L

**Why this is useful:** Summarizes concordant versus discordant cell products; has a simple positive-cell formula and a calculable gradient.

**Alternative or tradeoff:** Other association summaries exist; L is sensitive to small fractions and its interpretation depends on the table.

**Boundary to state:** ΔL does not uniquely isolate a marginal-independent physical change.


### Add D, the binary-indicator covariance

**Why this is useful:** Completes the `(M,N,D)` reconstruction and clarifies how L changes with marginals.

**Alternative or tradeoff:** A standardized binary correlation would rescale by marginal variances and be another estimand.

**Boundary to state:** D is not the 4×4 uncertainty covariance; no ΔD SE or significance test is reported.


### Use one explicit path to decompose ΔL

**Why this is useful:** Makes an otherwise ambiguous interpretation checkable.

**Alternative or tradeoff:** Reversing the order or choosing another coordinate changes the attribution.

**Boundary to state:** This is an order-dependent algebraic diagnostic, not a causal explanation.


### Compare real unfolded data with shared nominal-generator support

**Why this is useful:** Matches the available weighted representation and the scientific question.

**Alternative or tradeoff:** An independent generator sample would change the finite-MC relationship and require new input.

**Boundary to state:** The nominal generator is a model reference, not known real-data truth.


### Compare pseudodata with independent known-target truth

**Why this is useful:** Provides one setting where the target can be named; checks the same projection with a different statistical relationship.

**Alternative or tradeoff:** A repeated full-unfolding ensemble would address repeated-sampling performance more strongly.

**Boundary to state:** One case cannot establish coverage, universal closure or generator agreement in real data.


Sources: [joint table](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/results/four-cell-v1/tables/joint_cells.csv), [summary statistics](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/results/four-cell-v1/tables/marginal_association.csv), [association audit](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/docs/JOINT_ASSOCIATION_AUDIT.md), and [reference covariance](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/src/phase7_joint_reference.py).

## 3. Uncertainty choices


### Propagate count covariance through a common normalization Jacobian

**Reasons and benefits:** Maintains the shape constraint and makes the transformation explicit.

**Alternatives and unresolved issues:** Exact nonlinear propagation can differ for finite/large shifts; numerical matrix properties do not establish physical validity.

**What to say if challenged:** “This is first-order uncertainty propagation, and the source-model assumptions remain conditional.”


### Work in three independent shape contrasts

**Reasons and benefits:** Avoids the unavoidable normalization null direction of four fractions.

**Alternatives and unresolved issues:** A justified generalized inverse is another algebraic route; extra degeneracies still require diagnosis.

**What to say if challenged:** “Four bins do not mean four independent shape degrees of freedom.”


### Use paired finite evaluation-MC covariance for real data

**Reasons and benefits:** Shared support creates cross-moments; the variance of a difference must include that relationship.

**Alternatives and unresolved issues:** Assuming independence changes the estimand/model; the paired correction alone does not resolve all training/systematic dependencies.

**What to say if challenged:** “The mixed moments correct this specific shared-support contribution.”


### Include independent target MC precision for pseudodata

**Reasons and benefits:** The target is sampled, so its finite precision contributes to the contrast.

**Alternatives and unresolved issues:** An ideal exactly known distribution would be a different reference representation.

**What to say if challenged:** “Known target does not mean an infinitely precise finite target sample.”


### Retain 29 archived covariance components

**Reasons and benefits:** Preserves the frozen inventory and prevents selective removal of inconvenient terms.

**Alternatives and unresolved issues:** The complete mapping of 25 systematic labels to the paper's 25 components remains unresolved.

**What to say if challenged:** “The count is an audited project inventory, not proof of exact one-to-one official identity.”


### Sum source components independently

**Reasons and benefits:** Provides a stated, reproducible conditional covariance model.

**Alternatives and unresolved issues:** Cross-source and learning-related dependence could change the result and needs source justification.

**What to say if challenged:** “Independence is an assumption here, not an empirical finding.”


### Use replica sample covariance with R−1

**Reasons and benefits:** Matches the audited source convention and direct reconstruction.

**Alternatives and unresolved issues:** Different normalization conventions were audited; none alone validates the full experimental sampling model.

**What to say if challenged:** “The divisor is computationally verified; inference needs more than a correct divisor.”


### Apply the helper's extra /R for the network component

**Reasons and benefits:** Preserves the implemented convention and frozen numerical release.

**Alternatives and unresolved issues:** ATLAS uses median nominal weights; the sampling variance of that median is not established by this mean-like scaling.

**What to say if challenged:** “I report this as a conditional convention and identify its limitation explicitly.”


### Compare full/four-bin options for DD and Sherpa

**Reasons and benefits:** Makes sensitivity to unknown within-source dependence visible; keeps source amplitudes and central shapes fixed.

**Alternatives and unresolved issues:** Smooth or physically motivated correlations may be alternatives, but the present four scenarios are not exhaustive.

**What to say if challenged:** “The range is sensitivity across these choices, not an uncertainty envelope guaranteed to contain truth.”


### Apply independent-bin alternatives before normalization

**Reasons and benefits:** Preserves the common sum constraint after transformation.

**Alternatives and unresolved issues:** Diagonalizing a normalized covariance is a different, generally inconsistent operation.

**What to say if challenged:** “Raw count-bin independence and normalized-fraction independence are different.”


### Avoid an arbitrary 1D smoother on the 2D grid

**Reasons and benefits:** The four-cell linear order does not uniquely define 2D distances/neighbors.

**Alternatives and unresolved issues:** A justified 2D kernel would need a method and validation beyond copying a 1D helper.

**What to say if challenged:** “I did not claim that omitting smoothing establishes the true correlation structure.”


### Keep full/full as reporting baseline

**Reasons and benefits:** Gives one clearly labeled column for the main tables and source shares.

**Alternatives and unresolved issues:** It is not proven uniquely correct by being the baseline.

**What to say if challenged:** “All four choices are shown, and I do not select the preferred one from the real-data fit.”


### Do not publish a calibrated real-data p-value

**Reasons and benefits:** Required sampling and source-model evidence has not cleared the scientific criteria.

**Alternatives and unresolved issues:** A carefully justified narrower conditional inference could be a future research task.

**What to say if challenged:** “A statistic can be calculated before a p-value is defensible. My completed objective is descriptive.”


Sources: [current scientific audit](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/docs/reviews/2026-12-02-manuscript/SCIENTIFIC_AUDIT.md), [pinned helper audit](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/docs/PHASE7_PRIMARY_SOURCE_COVARIANCE_AUDIT.md), [correlation protocol](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/docs/PHASE7_CORRELATION_PROTOCOL_V2.md), [joint-reference implementation](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/src/phase7_joint_reference.py), and [requirements for stronger inference](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/docs/PHASE7_GO_EVIDENCE_REQUIREMENTS.md).

## 4. Reproducibility and deadline choices

**Freeze the release.** Hashes, exact cell definitions and versioned derived moments prevent unnoticed changes in reported results. A checksum verifies file identity, not scientific truth. Preserving the original release also makes a wording correction distinguishable from a numerical change. [Release manifest.](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/results/four-cell-v1/manifest.json)

**Rebuild from archived moments for this fixed projection.** The required first, second and mixed moments support the stated reconstructed summaries without repeatedly downloading the original archive. They do not reconstruct individual events, arbitrary alternative binning or full learning dependence. [Derived snapshot](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/docs/DERIVED_SNAPSHOT.md) and [v2 extractor limitations](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/src/phase7_v2_extract.py).

**Use targeted checks and independent arithmetic.** Tests check identities, mappings, bounds and numerical reconstruction. The manuscript audit checked its actual numbers and the clipped figure separately. It did not substitute the number of passing tests for a scientific explanation. [Actual-file audit.](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/docs/reviews/2026-12-02-manuscript/SCIENTIFIC_AUDIT.md)

**Finish the bounded story before expanding the science.** This is the current preparation recommendation, not a claim about a historical decision made months ago. With a near deadline, a new variable, generator, binning or calibration study would create new claims and new checks. Clarifying the existing manuscript, matching the slides to it and practising the reasoning directly address the presentation task.

**Preserve the distinction between drafting and approval.** An assistant can propose text, figures and questions; the author must understand and verify the account. Adviser approval, official submission, disclosure wording and external journal suitability are separate facts. Hand paraphrasing does not remove the need to acknowledge assistance or check that qualifiers survive the rewrite.

## 5. The unanswered questions worth knowing

A good answer names the consequence of an unresolved issue.

- **Which two-dimensional nuisance correlations are physically justified?** Until established, the uncertainty results remain model-dependent sensitivity calculations.
- **How should all learned-weight, training, systematic and reference dependencies be represented?** The implemented paired finite-MC correction does not settle every source dependence.
- **Is the network /R convention appropriate for the median-based estimator?** The current numerical convention is preserved transparently; its median variance is not validated.
- **What would repeated full-unfolding experiments show?** One known-target case and conditional toys do not answer experimental coverage.
- **Would other thresholds or generators produce the same pattern?** The frozen four-cell summaries cannot answer that; a new study needs appropriate event-level inputs and a fixed protocol.
- **How novel is this exact projection relative to every prior study?** The bounded literature review supports a modest reproducible application claim, not a worldwide priority claim.

These limits do not erase the descriptive computations. They determine what those computations can support. Your defense should make that connection, rather than reciting a generic list of limitations.

# Part III Forty four defence questions {#part-three}

Prepared 2 December 2026. These are sample answers to adapt after understanding them, not a script to memorize or a record of what the author has personally mastered. Use the [study guide](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/docs/finish/2026-12-02/STUDY_GUIDE.md) for the derivations and the [decision map](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/docs/finish/2026-12-02/DECISION_MAP.md) for tradeoffs. Short answers suit a first response; expand only when the examiner asks. All numerical claims retain the frozen descriptive scope.

## A. Purpose, originality and ownership

### 1. What is your research question?

**Short answer:** I ask what joint-cell, marginal and log-odds differences appear between the selected unfolded real-data shape and the shared nominal generator, and how four uncertainty-correlation assumptions change their conditional precision. I also inspect one known-target pseudodata comparison.

**Deeper answer:** There are two matched questions: descriptive differences, and conditional uncertainty sensitivity with a known-target check. Neither asks for a calibrated generator rejection. [Research decisions and scope.](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/plans/KTI_DESCRIPTIVE_SCOPE_BLUEPRINT_2026_11_08.md)

### 2. What did you do that ATLAS did not do for you?

**Short answer:** ATLAS supplied the measurement, unfolding and released weights. This project made and documented the specified four-cell downstream projection, its comparison summaries and its uncertainty-assumption sensitivity calculation.

**Deeper answer:** The contribution is an auditable application, not invention of multidimensional unfolding. I must not say ATLAS only inspected separate marginals. [Contribution and citation audit.](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/docs/reviews/2026-12-02-manuscript/CITATION_AUDIT.md)

### 3. Is this a new experiment or a secondary study?

**Short answer:** It is a quantitative secondary analysis. I did not collect new collision data.

**Deeper answer:** The new work is the choice and implementation of a fixed projection and the analysis of its outputs. Secondary research can produce a useful result when its sources, calculations and limits are explicit. [Recorded study design.](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/docs/DECISIONS.md)

### 4. You originally proposed four variables. Why are there only two?

**Short answer:** The earlier proposal was broader. The completed study narrowed to two variables and four cells because the evidence needed for the broader formal test was not established.

**Deeper answer:** I could compute statistics, but could not yet justify all relevant nuisance dependencies and their sampling interpretation. The narrower descriptive objective lets me report verified quantities honestly. [Dated scope change.](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/plans/KTI_DESCRIPTIVE_SCOPE_BLUEPRINT_2026_11_08.md)

### 5. Are four cells the same as four dimensions?

**Short answer:** No. There are two observables, each split into two categories, giving 2×2 = four cells.

**Deeper answer:** The four normalized fractions have three independent shape coordinates because their sum is one. That is also different from having three physical observables. [Definitions and algebra.](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/docs/JOINT_ASSOCIATION_AUDIT.md)

### 6. What is the research gap?

**Short answer:** This project addresses a specific reuse problem: explaining this fixed joint projection and showing how its conditional precision depends on source-correlation choices.

**Deeper answer:** I do not claim that joint jet studies or multidimensional unfolding were absent. The novelty claim is deliberately modest: a reproducible, transparent application with carefully bounded interpretation. [Novelty audit.](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/docs/KTI_BIBLIOGRAPHY_AND_NOVELTY_AUDIT_2026_11_08.md)

### 7. Why does this study matter if it does not reject a generator?

**Short answer:** It shows exactly where normalized weight differs, how the marginal changes arise, and how uncertainty assumptions affect precision.

**Deeper answer:** Those are checkable results and methodological lessons. A rejection verdict is a stronger, separate conclusion. Avoiding an unsupported verdict improves the reliability of what is reported. [Claim/evidence map.](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/docs/reviews/2026-12-02/CLAIM_EVIDENCE_MAP.md)

### 8. What role did AI play?

**Short answer:** AI helped with parts of the project's drafting, coding or review, explanation and presentation preparation. I need to describe the actual assistance accurately and take responsibility for checking the submitted account.

**Deeper answer:** Hand paraphrasing does not change the assistance history. I should demonstrate the core calculations and explain the limitations, and follow the school's actual disclosure policy. Do not claim independent mastery of a step I cannot explain. [Authorship safeguards.](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/AGENTS.md)

## B. Data, definitions and choices

### 9. What exactly is your source data?

**Short answer:** The ATLAS 2024 OmniFold event-weight release, DOI 10.5281/zenodo.11507450, with archived derived moments for the fixed projection.

**Deeper answer:** The dataset and its parent paper are separate references. A later data product cannot silently replace this source. [Source registry](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/docs/SOURCES.json) and [dataset](https://doi.org/10.5281/zenodo.11507450).

### 10. What does unfolding mean here?

**Short answer:** It estimates a particle-level distribution while accounting for detector effects. This project uses ATLAS's already released unfolded weights.

**Deeper answer:** It does not provide a perfectly known particle-level truth for each real collision. The student calculation begins downstream of the original unfolding. [OmniFold method](https://doi.org/10.1103/PhysRevLett.124.182001) and [manuscript source audit](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/docs/reviews/2026-12-02-manuscript/SCIENTIFIC_AUDIT.md).

### 11. Why mass and multiplicity?

**Short answer:** They describe different properties of the same leading charged jet: its constituent momentum structure and its charged-constituent count. Their joint occurrence is therefore informative.

**Deeper answer:** The choice is interpretable and supported by available observables. It is not proven optimal, and the table alone cannot identify a particular physics mechanism. [Manuscript contextual references.](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/docs/reviews/2026-12-02-manuscript/CITATION_AUDIT.md)

### 12. How did you choose 10.594606399536133 GeV and 11?

**Short answer:** They are the nominal-generator weighted-median boundaries recorded by the extraction code.

**Deeper answer:** The weighted cumulative distribution, rather than raw event counts, determines the cuts. The values were frozen; I did not optimize them to make the reported real-data difference larger. [Threshold construction](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/src/phase7_covariance.py) and [helper functions](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/src/shape.py).

### 13. Why is the low-multiplicity fraction not 50% if 11 is a median?

**Short answer:** Multiplicity is an integer, and all ties at 11 are included in the low category. The cumulative weight can jump past half.

**Deeper answer:** The nominal low-multiplicity fraction is about 0.576158. Even exact half-marginals would not force all joint cells to be quarters. [Marginal table.](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/results/four-cell-v1/tables/marginal_association.csv)

### 14. What happens to an event exactly on a cut?

**Short answer:** Mass equal to the mass cut is high. Multiplicity equal to 11 is low. Leading charged-jet pT equal to 5 GeV fails the strict pT selection.

**Deeper answer:** These equality rules must be consistent in extraction, tables and explanations. Rounding a display label does not change the stored threshold. [Cell assignment](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/src/shape.py) and [extraction](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/src/phase7_v2_extract.py).

### 15. Why use four coarse cells instead of a detailed histogram?

**Short answer:** Four cells make the joint pattern and assumptions easy to inspect, while retaining an association coordinate beyond the marginals.

**Deeper answer:** The cost is loss of detail within each cell. Finer bins might reveal different features but need new input extraction, support checks and uncertainty modeling. [Scope tradeoffs.](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/plans/KTI_DESCRIPTIVE_SCOPE_BLUEPRINT_2026_11_08.md)

### 16. What is the difference between a count and a weighted fraction?

**Short answer:** A raw count adds one per event; a weighted total adds each event's weight. The fraction divides that weighted total by the selected sample's total weight.

**Deeper answer:** A weight is not a claim that one literal collision occurred several times. It is a contribution to the statistical representation. All compared shapes are normalized separately. [Shape calculation.](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/src/shape.py)

### 17. Can you turn these fractions into cross sections?

**Short answer:** Not by multiplying them by an unrelated inclusive cross section. I need the appropriate normalization for this exact selected sample and its uncertainty.

**Deeper answer:** The completed estimand is normalized shape. Rate information and shape information are different questions. [Actual manuscript interpretation audit.](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/docs/reviews/2026-12-02-manuscript/SCIENTIFIC_AUDIT.md)

## C. Results and mathematical understanding

### 18. What is your most important numerical result?

**Short answer:** In real data relative to the shared nominal generator, the low-mass fraction rises by 0.3680 percentage points while low multiplicity falls by 1.4690 points; the four cells show how those opposite changes arise.

**Deeper answer:** LH increases enough to outweigh LL's decrease for mass-low, while both LL and HL decrease for multiplicity-low. [Joint and marginal results.](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/results/four-cell-v1/tables/joint_cells.csv)

### 19. Are those changes percentages or percentage points?

**Short answer:** Percentage points. For example, ΔM = 0.0036800854 becomes 0.36800854 percentage points after multiplying by 100.

**Deeper answer:** A relative percentage change would divide the difference by the reference fraction as well. That is a different quantity and not the chart label used here. [Released units.](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/results/four-cell-v1/tables/joint_cells.csv)

### 20. What can a joint table show that two marginals cannot?

**Short answer:** It shows which categories occur together. Two tables can have the same marginal halves but very different LL and HH fractions.

**Deeper answer:** The guide's synthetic `(0.25,0.25,0.25,0.25)` and `(0.40,0.10,0.10,0.40)` examples have identical marginals but different D and L. They are illustrations, not project data. [Hand calculation.](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/docs/finish/2026-12-02/STUDY_GUIDE.md#4-from-event-weights-to-the-four-cells)

### 21. What does the log odds ratio mean?

**Short answer:** It is the natural log of `(LL×HH)/(LH×HL)`. It compares concordant and discordant cell products in a positive table.

**Deeper answer:** L = 0 corresponds to independence of these two binary categories for a positive normalized 2×2 table. It does not establish independence of the original continuous variables throughout their full ranges. [Association definitions.](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/docs/JOINT_ASSOCIATION_AUDIT.md)

### 22. What is D, and why add it?

**Short answer:** D is `pLL − M×N`, the covariance of the binary low-category indicators. It helps reconstruct the table and shows that a log-odds change also depends on marginals.

**Deeper answer:** D is different from the covariance matrix used for uncertainty. The project reports descriptive ΔD but no uncertainty or significance test for it. [Association audit.](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/docs/JOINT_ASSOCIATION_AUDIT.md)

### 23. Does the small real ΔD prove there is no association change?

**Short answer:** No. Small in magnitude does not mean statistically zero, and this project did not propagate a standard error for ΔD.

**Deeper answer:** Different association coordinates have different scales and marginal dependence. Report ΔD = about −0.000169 descriptively alongside M, N and L. [Actual numerical audit.](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/docs/reviews/2026-12-02-manuscript/SCIENTIFIC_AUDIT.md)

### 24. Did the marginals cause the log-odds difference?

**Short answer:** The recorded decomposition is arithmetic, not causal. Along one specified path, changing the marginals at fixed reference D accounts for most of the real ΔL.

**Deeper answer:** Its two L contributions are approximately −0.055356372 and −0.004377106. Another order can redistribute those contributions. Neither term identifies a physical cause. [Path calculation.](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/src/joint_association_audit.py)

### 25. Can a four-cell independence result prove the original observables are independent?

**Short answer:** No. Coarsening can hide dependence within the four regions.

**Deeper answer:** A statement about two threshold indicators is weaker than a statement about the full continuous mass–multiplicity distribution. The current study does not make the latter claim. This follows from the many full distributions that can produce the same four cell totals. [Scope limits.](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/docs/JOINT_ASSOCIATION_AUDIT.md)

## D. Uncertainty, validation and difficult follow-ups

### 26. Why is the real reference different from the pseudodata reference?

**Short answer:** Real unfolded and nominal-generator shapes share simulated-event support; the pseudodata target truth is independently sampled.

**Deeper answer:** The real finite-MC difference needs paired cross-moments. The pseudodata comparison adds the independent target's finite precision. Confusing the references changes the uncertainty calculation. [Reference implementation.](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/src/phase7_joint_reference.py)

### 27. What does “conditional standard error” mean?

**Short answer:** It is the propagated precision under the particular source model and assumptions used, not a verified all-purpose experimental uncertainty.

**Deeper answer:** The source correlations, independence conventions, linearization and reference relationship matter. The term states the scope of the number; it does not discard the calculation. [Correlation protocol.](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/docs/PHASE7_CORRELATION_PROTOCOL_V2.md)

### 28. Why do the error estimates change while the results stay fixed?

**Short answer:** The four scenarios keep the same central shapes and source amplitudes but change how DD and Sherpa bin shifts are correlated.

**Deeper answer:** Real log-odds SE ranges from 0.092321 to 0.146783. This is sensitivity to assumptions, not a change in the measured central fractions. [Scenario table.](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/results/four-cell-v1/tables/scenario_sensitivity.csv)

### 29. Why not choose the model with the smallest uncertainty?

**Short answer:** Smallest does not mean most physically justified. Selecting a model because its outcome is attractive would not establish validity.

**Deeper answer:** Full/full is a reporting baseline; all four scenarios are shown. A primary physical model needs independent justification, not a preference based on real-data agreement. [Prespecified protocol.](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/docs/PHASE7_CORRELATION_PROTOCOL_V2.md)

### 30. What do 29 sources and 96% Sherpa mean?

**Short answer:** Twenty-nine is the project's archived covariance-component count. About 96.02% is the Sherpa source's share of modeled real log-odds variance under full/full.

**Deeper answer:** It is not a 96% probability that Sherpa caused the discrepancy, and the 25 systematic labels are not yet fully matched one-to-one to the publication's 25 labels. [Source table](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/results/four-cell-v1/tables/source_variance.csv) and [audit](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/docs/reviews/2026-12-02-manuscript/SCIENTIFIC_AUDIT.md).

### 31. Why is the four-by-four covariance singular?

**Short answer:** The four fractions always sum to one, so their sum has zero variance. The normalization direction is a null direction.

**Deeper answer:** The code checks three independent contrasts. There could be extra degeneracy, so “four cells imply rank three” is not automatically true for every matrix. [Contrast validation.](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/src/phase7_joint_reference.py)

### 32. What if a cell were zero or negative?

**Short answer:** The present finite log-odds expression requires positive cells. I would not silently add a pseudocount or clip a negative value.

**Deeper answer:** A signed source variation is different from a valid nominal probability table. Changing the estimator requires an explicit method and fresh validation. The released nominal fractions used here are positive. [Input checks.](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/src/joint_association_audit.py)

### 33. What is unresolved about the neural-network covariance?

**Short answer:** The implementation keeps the public helper's extra division by the ensemble size, but that does not establish the sampling variance of the median-based nominal weights.

**Deeper answer:** I therefore describe the scaling as a conditional convention, rather than claiming a validated ensemble-mean interpretation of ATLAS's median estimator. [Current scientific correction.](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/docs/reviews/2026-12-02-manuscript/SCIENTIFIC_AUDIT.md)

### 34. Why doesn't one known-target comparison prove the method works?

**Short answer:** It checks one case. It does not tell us how the complete procedure behaves over independently repeated experiments.

**Deeper answer:** Repeated coverage would require independent detector-level pseudoexperiments, the full unfolding for each and a way to check their intervals against known targets. Bootstrap replicas and model-based toys are different forms of evidence. [GO requirements.](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/docs/PHASE7_GO_EVIDENCE_REQUIREMENTS.md)

### 35. So is the nominal generator compatible with the data?

**Short answer:** This study does not establish a calibrated compatibility verdict. It reports descriptive differences and conditional precision.

**Deeper answer:** A formal answer needs a justified uncertainty model and an appropriate reference distribution for the actual testing procedure. A small calculated quadratic or residual/SE ratio is not sufficient by itself. [Inference boundary.](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/docs/PHASE7_GO_EVIDENCE_REQUIREMENTS.md)

### 36. How do you know the reported numbers are real and reproducible?

**Short answer:** They trace to the frozen source moments and CSVs, with exact definitions, generation code and checksums. The actual manuscript numbers were audited against those products.

**Deeper answer:** A checksum verifies file identity; independent arithmetic checks numerical consistency. Neither alone validates the physics assumptions or repeats ATLAS's unfolding. I can demonstrate a marginal sum directly from the table. [Manuscript numerical audit](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/docs/reviews/2026-12-02-manuscript/SCIENTIFIC_AUDIT.md) and [release manifest](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/results/four-cell-v1/manifest.json).

### 37. What would you do next if you had more time?

**Short answer:** First obtain independent review of the source-dependence and covariance assumptions. Then design a specific extension with the inputs and validation it needs.

**Deeper answer:** Possible extensions include new thresholds/generators or a carefully justified calibration study. More computation with the same assumptions is not automatically more evidence for those assumptions. [Future evidence requirements.](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/docs/PHASE7_GO_EVIDENCE_REQUIREMENTS.md)

### 38. What did you learn from changing the project scope?

**Short answer:** I learned to separate a quantity I can compute from a scientific conclusion I can justify.

**Deeper answer:** A strong personal reflection should include one concrete example you can explain, such as paired versus independent reference uncertainty, the difference between D and estimator covariance, or the median-scaling limitation. Describe your actual learning rather than claiming every listed lesson was independently discovered. [Documented decisions](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/docs/DECISIONS.md) and [AI/responsibility discussion](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/docs/finish/2026-12-02/STUDY_GUIDE.md#11-ai-assistance-and-personal-responsibility).



## Further questions


### 39. Is a classifier output a probability that the generator is right

**Short answer:** No. In the idealized equally normalized classification setting, its odds estimate a ratio of the two training densities, not the probability that a physics model is true.

**Deeper answer:** Calibration, sample balance and training quality matter for that interpretation. Here I reuse the released result; I did not train a new classifier to give a generator verdict. [ATLAS reweighting appendix.](https://arxiv.org/html/2405.20041v3)

### 40. Why does changing one raw cell change the other fractions

**Short answer:** Every fraction shares the total H. Increasing one cell increases H, so unchanged raw cells occupy a smaller fraction of the new total.

**Deeper answer:** The normalization worked example gives the exact fractions and the derivative approximation. This common denominator is why independent count fluctuations do not become independent shape fluctuations. [Normalization Jacobian.](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/src/phase7_joint_reference.py)

### 41. Why is the number of rows not enough to describe statistical precision

**Short answer:** Weights can be unequal and the unfolded representation can be dependent. Neff diagnoses unequal-weight concentration; covariance describes additional modeled variation and dependence.

**Deeper answer:** A sample with many tiny weights and a few dominant weights can have much less effective support than its row count suggests. Neither row count nor Neff alone validates an experimental confidence interval. [Effective counts](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/src/shape.py) and [source-dependence limits](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/docs/PHASE7_GO_EVIDENCE_REQUIREMENTS.md).

### 42. Was the study preregistered

**Short answer:** The documented grid is post-exploratory frozen, with generator-only cuts. I should not call the whole project preregistered.

**Deeper answer:** Freezing the current projection makes its results auditable and prevents later silent tuning. It does not erase earlier exploration. Any claim about historical decision timing must match the actual record. [Recorded bin-definition policy.](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/src/projection.py)

### 43. Why does a uniform normalization uncertainty sometimes cancel

**Short answer:** Multiplying every cell by the same positive constant also multiplies the total by that constant, leaving all fractions unchanged.

**Deeper answer:** This is an exact mathematical result for a pure common scaling. A named source can have more complicated effects, so I must inspect its actual variation before treating it as irrelevant for shape. [Shape transformation.](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/src/phase7_joint_reference.py)

### 44. What exact new evidence would allow a stronger conclusion

**Short answer:** A justified joint source and cross-dependence model, an appropriate sampling procedure, and validation relevant to that procedure and target claim.

**Deeper answer:** Repeated full-unfolding pseudoexperiments could address coverage if their design represented the relevant uncertainties. A larger number of Gaussian draws from the same assumed covariance only reduces Monte Carlo error about that assumed model. It cannot independently establish the model. [Evidence requirements.](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/docs/PHASE7_GO_EVIDENCE_REQUIREMENTS.md)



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


# Part IV Worked explanations and glossary {#part-four}

## How OmniFold produced weights before this project began

OmniFold alternates between detector-level and particle-level reweighting. A simulated event has both representations, which connect the two steps. First a classifier learns how reconstructed simulation differs from observed data. That correction is carried to the paired particle-level simulation. A second classifier expresses the updated correction using particle-level variables, and the improved weights are propagated back to the detector level for another iteration. The process updates weights on simulated support; it does not identify an exact hidden particle-level value for every real collision. These are the original method's operations, not new training performed by this KTI. [Andreassen et al. (2020), method description.](https://arxiv.org/html/1911.09107v2)

For equally normalized classifier samples, let f mean the predicted probability of belonging to the target class at a given feature point. With equal effective weighted class priors, a well-trained classifier can estimate the target-to-comparison density ratio through f/(1−f) wherever the comparison has support. In a teaching example, f = 0.8 gives 4: that location is represented four times as strongly in the target density as in the comparison density. It is not an 80% probability that the theory is correct. This ratio interpretation depends on the training and sample-normalization assumptions; an arbitrary neural-network score is not automatically a density ratio. The ATLAS appendix explains how its weighted binary classification implements this step. [ATLAS Collaboration (2024), Appendix, equations and reweighting description.](https://arxiv.org/html/2405.20041v3)

For this study the operational chain starts later: read released variables and weights, select the fixed region, assign the four cells, sum weights, normalize, compare, then propagate the stipulated uncertainties. You should be able to draw where the original experiment ends and your downstream calculation begins. [Projection implementation.](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/src/projection.py)

## A normalization example you can calculate yourself

Take **illustrative weighted totals only**, h = (40, 10, 10, 40). H = 100 and p = (0.40, 0.10, 0.10, 0.40). Add one weighted unit only to LL. The exact new fractions are (41, 10, 10, 40)/101. Thus LL rises by about 0.0059406, LH and HL each fall by about 0.0009901, and HH falls by about 0.0039604. Their changes sum to zero.

The normalization derivative predicts (0.006, −0.001, −0.001, −0.004). These values are close but not identical, because the derivative is a first-order approximation. It captures two key points: adding weight to one raw cell changes every normalized fraction, and a valid shape fluctuation sums to zero. The small discrepancy here is arithmetic from using a finite shift; it does not quantify the actual ATLAS modeling uncertainty. [Normalization formula and implementation.](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/src/phase7_joint_reference.py)

Now add 10% to **every** raw cell: h becomes (44, 11, 11, 44), H becomes 110, and p is unchanged. This is why a pure overall rate rescaling cancels from a separately normalized shape. It does not justify deleting an entire source family unless its actual effect is shown to be exactly that common scaling.

## Why a covariance cross term matters

For two illustrative scalar estimates A and B, let Var(A) = Var(B) = 0.04. If Cov(A,B) = 0, then Var(A−B) = 0.08. If their covariance is +0.03, that variance is 0.02. If it is −0.03, the variance is 0.14. The associated standard errors are the square roots, not the variances themselves.

All three cases are mathematically possible for these illustrative numbers. They show why knowing the two separate variances does not determine the precision of their difference. In the real comparison, shared-event mixed moments establish a particular finite-evaluation-MC cross contribution under fixed-weight assumptions. They do not establish every dependence induced by training and systematic variations. [Paired-reference calculation.](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/src/phase7_joint_reference.py)

For log odds there is an additional detail. Because the gradient contains reciprocals of cell fractions, its gradient at p differs from its gradient at q. Using one gradient for both would generally compute the wrong first-order variance. Linear marginal sums have constant gradients, which is why that distinction is less visible for M and N.

## Effective support and unequal weights

The implemented effective sample size is

\[
N_{\mathrm{eff}}=\frac{(\sum_e w_e)^2}{\sum_e w_e^2}.
\]

If ten events all have weight one, Neff = 100/10 = 10. If their weights are 9 followed by nine ones, the sum is 18 and the sum of squares is 90, so Neff = 324/90 = 3.6 despite there being ten rows. A few dominant weights reduce the amount of effective information under this diagnostic. These are illustrative weights, not released event values. [Implementation.](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/src/shape.py)

This number is useful for support screening. It does not turn dependent learned weights into independent observations or replace a covariance model. The selected nominal support has 417,401 rows, and every frozen real-grid cell passed the implemented Neff ≥ 5,000 check. That statement concerns the released simulated support, not 417,401 independent real-data measurements. [Executed source checkpoint.](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/docs/PHASE7_ACTUAL_DATA_CHECKPOINT.md)

## What is fixed and what was not preregistered

The code explicitly describes the grid as **post-exploratory frozen** with generator-only thresholds. The implemented numerical thresholds are computed from the nominal generator, rather than fitted to real-data residuals, and kept fixed for the reported comparisons. Do not describe the entire study as preregistered, or imply that every choice was recorded before any exploration. The research record supports a narrower and more precise statement. [Bin specification construction.](https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/src/projection.py)

The practical reasons in the decision map explain tradeoffs. They are not substitutes for a dated account of your own thoughts. If asked why you personally chose something, separate “the documented method does this” from “my reason at the time was this.” Only the latter requires your own memory or contemporaneous notes.



## Compact glossary


| Term | Meaning in this project |
| --- | --- |
| Association | A relationship in how categories occur together; it is not automatically causal. |
| Bootstrap replica | A resampling-based variation used to estimate a component of variability. |
| Calibrated inference | A statistical interpretation justified for the actual procedure and sampling assumptions. |
| Conditional | Valid only under the explicitly stipulated model or assumptions. |
| Covariance matrix | Joint modeled variability of an estimator vector; distinct from D. |
| D | Covariance of the two binary low-category indicators in one four-cell shape. |
| Data-driven prior source | The released unfolding-prior variation represented as DD in the project. |
| Density ratio | Relative local density of two distributions; can be estimated through classifier odds under assumptions. |
| Effective sample size | Unequal-weight support diagnostic, (sum w)²/sum w² here. |
| Estimand | The precise quantity the analysis intends to describe or estimate. |
| Fiducial region | The defined event/particle selection to which a measurement applies. |
| Finite MC | Variation caused by using a finite simulation sample. |
| Four-cell projection | Two observables split into two categories each, ordered LL, LH, HL, HH. |
| Gradient | Sensitivity of a scalar quantity to small changes in its inputs. |
| Hidden-variable source | Modeling sensitivity associated with detector-response features not captured by the measured inputs. |
| Jacobian | Matrix of first derivatives for a vector transformation such as normalization. |
| L | Natural logarithm of the odds ratio, ln(LL×HH/(LH×HL)). |
| Leading charged jet | The charged-particle jet with highest transverse momentum in the relevant ordering. |
| Marginal | A one-variable summary obtained by summing over the other variable's categories. |
| Nuisance | A source of variation affecting the estimate but not the target quantity itself. |
| Particle level | The specified final-state particle representation used for the measurement. |
| Percentage point | Difference between percentages; probability difference multiplied by 100. |
| Positive semidefinite | A covariance property ensuring no linear combination has negative modeled variance. |
| Pseudodata | A constructed measurement-like sample with a known target in this validation setting. |
| Reference | The comparison distribution; shared nominal generator for real data, independent known truth for pseudodata. |
| Shape | Relative composition after selected-sample normalization, distinct from overall rate. |
| Standard error | Square root of the modeled variance of an estimated quantity. |
| Unfolding | Estimating a particle-level distribution while accounting for detector effects. |

These definitions summarize the equations, implementations and cited scientific sources in the study guide. They are study aids, not extra experimental results.


# Source and scope record {#source-record}

The scientific numerical baseline is the frozen four-cell release at repository revision `c7cf3b5acb8a981cf0a06bebb34d6b3c39081fce`. The recovered learning package was read at `ec2a216d0aa029543ceec633a99f6195cc254d3d`; its existing study guide, decision map and 38-question bank supply the main text. The added walkthroughs explain existing mathematics and source context; they do not change a release value or an analysis decision.

The current scientific states remain G5 PROVISIONAL, G8 UNVERIFIED, G11 ONE_KNOWN_TARGET_CASE, G12 UNVERIFIED and G15 NO-GO for calibrated generator inference. They mean that source mapping and dependence, full repeated-unfolding coverage and a unique validated joint uncertainty model have not been established. One known-target case and numerical consistency do not remove those limitations.

The original manuscript and its separately identified derivatives remain distinct. Preparing this handbook does not attest to author/adviser acceptance, personal mastery, a funding declaration or official submission. Use the actual author checklist for facts that only the author can supply.

Primary method context added for the walkthroughs was checked against [Andreassen et al. (2020)](https://arxiv.org/html/1911.09107v2) and the [ATLAS paper and reweighting appendix](https://arxiv.org/html/2405.20041v3). Mathematical examples are illustrative calculations stated in the text. Project-specific assertions link to the recorded code, audit or frozen table.
