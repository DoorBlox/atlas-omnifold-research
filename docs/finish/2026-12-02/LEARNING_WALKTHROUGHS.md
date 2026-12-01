# Further explanations for the oral defence

## How OmniFold produced weights before this project began

OmniFold alternates between detector-level and particle-level reweighting. A simulated event has both representations, which connect the two steps. First a classifier learns how reconstructed simulation differs from observed data. That correction is carried to the paired particle-level simulation. A second classifier expresses the updated correction using particle-level variables, and the improved weights are propagated back to the detector level for another iteration. The process updates weights on simulated support; it does not identify an exact hidden particle-level value for every real collision. These are the original method's operations, not new training performed by this KTI. [Andreassen et al. (2020), method description.](https://arxiv.org/html/1911.09107v2)

For equally normalized classifier samples, let f mean the predicted probability of belonging to the target class at a given feature point. With equal effective weighted class priors, a well-trained classifier can estimate the target-to-comparison density ratio through f/(1−f) wherever the comparison has support. In a teaching example, f = 0.8 gives 4: that location is represented four times as strongly in the target density as in the comparison density. It is not an 80% probability that the theory is correct. This ratio interpretation depends on the training and sample-normalization assumptions; an arbitrary neural-network score is not automatically a density ratio. The ATLAS appendix explains how its weighted binary classification implements this step. [ATLAS Collaboration (2024), Appendix, equations and reweighting description.](https://arxiv.org/html/2405.20041v3)

For this study the operational chain starts later: read released variables and weights, select the fixed region, assign the four cells, sum weights, normalize, compare, then propagate the stipulated uncertainties. You should be able to draw where the original experiment ends and your downstream calculation begins. [Projection implementation.](../../../src/projection.py)

## A normalization example you can calculate yourself

Take **illustrative weighted totals only**, h = (40, 10, 10, 40). H = 100 and p = (0.40, 0.10, 0.10, 0.40). Add one weighted unit only to LL. The exact new fractions are (41, 10, 10, 40)/101. Thus LL rises by about 0.0059406, LH and HL each fall by about 0.0009901, and HH falls by about 0.0039604. Their changes sum to zero.

The normalization derivative predicts (0.006, −0.001, −0.001, −0.004). These values are close but not identical, because the derivative is a first-order approximation. It captures two key points: adding weight to one raw cell changes every normalized fraction, and a valid shape fluctuation sums to zero. The small discrepancy here is arithmetic from using a finite shift; it does not quantify the actual ATLAS modeling uncertainty. [Normalization formula and implementation.](../../../src/phase7_joint_reference.py)

Now add 10% to **every** raw cell: h becomes (44, 11, 11, 44), H becomes 110, and p is unchanged. This is why a pure overall rate rescaling cancels from a separately normalized shape. It does not justify deleting an entire source family unless its actual effect is shown to be exactly that common scaling.

## Why a covariance cross term matters

For two illustrative scalar estimates A and B, let Var(A) = Var(B) = 0.04. If Cov(A,B) = 0, then Var(A−B) = 0.08. If their covariance is +0.03, that variance is 0.02. If it is −0.03, the variance is 0.14. The associated standard errors are the square roots, not the variances themselves.

All three cases are mathematically possible for these illustrative numbers. They show why knowing the two separate variances does not determine the precision of their difference. In the real comparison, shared-event mixed moments establish a particular finite-evaluation-MC cross contribution under fixed-weight assumptions. They do not establish every dependence induced by training and systematic variations. [Paired-reference calculation.](../../../src/phase7_joint_reference.py)

For log odds there is an additional detail. Because the gradient contains reciprocals of cell fractions, its gradient at p differs from its gradient at q. Using one gradient for both would generally compute the wrong first-order variance. Linear marginal sums have constant gradients, which is why that distinction is less visible for M and N.

## Effective support and unequal weights

The implemented effective sample size is

\[
N_{\mathrm{eff}}=\frac{(\sum_e w_e)^2}{\sum_e w_e^2}.
\]

If ten events all have weight one, Neff = 100/10 = 10. If their weights are 9 followed by nine ones, the sum is 18 and the sum of squares is 90, so Neff = 324/90 = 3.6 despite there being ten rows. A few dominant weights reduce the amount of effective information under this diagnostic. These are illustrative weights, not released event values. [Implementation.](../../../src/shape.py)

This number is useful for support screening. It does not turn dependent learned weights into independent observations or replace a covariance model. The selected nominal support has 417,401 rows, and every frozen real-grid cell passed the implemented Neff ≥ 5,000 check. That statement concerns the released simulated support, not 417,401 independent real-data measurements. [Executed source checkpoint.](../../../docs/PHASE7_ACTUAL_DATA_CHECKPOINT.md)

## What is fixed and what was not preregistered

The code explicitly describes the grid as **post-exploratory frozen** with generator-only thresholds. The implemented numerical thresholds are computed from the nominal generator, rather than fitted to real-data residuals, and kept fixed for the reported comparisons. Do not describe the entire study as preregistered, or imply that every choice was recorded before any exploration. The research record supports a narrower and more precise statement. [Bin specification construction.](../../../src/projection.py)

The practical reasons in the decision map explain tradeoffs. They are not substitutes for a dated account of your own thoughts. If asked why you personally chose something, separate “the documented method does this” from “my reason at the time was this.” Only the latter requires your own memory or contemporaneous notes.

## Six additional questions for deeper understanding

### 39. Is a classifier output a probability that the generator is right

**Short answer:** No. In the idealized equally normalized classification setting, its odds estimate a ratio of the two training densities, not the probability that a physics model is true.

**Deeper answer:** Calibration, sample balance and training quality matter for that interpretation. Here I reuse the released result; I did not train a new classifier to give a generator verdict. [ATLAS reweighting appendix.](https://arxiv.org/html/2405.20041v3)

### 40. Why does changing one raw cell change the other fractions

**Short answer:** Every fraction shares the total H. Increasing one cell increases H, so unchanged raw cells occupy a smaller fraction of the new total.

**Deeper answer:** The normalization worked example gives the exact fractions and the derivative approximation. This common denominator is why independent count fluctuations do not become independent shape fluctuations. [Normalization Jacobian.](../../../src/phase7_joint_reference.py)

### 41. Why is the number of rows not enough to describe statistical precision

**Short answer:** Weights can be unequal and the unfolded representation can be dependent. Neff diagnoses unequal-weight concentration; covariance describes additional modeled variation and dependence.

**Deeper answer:** A sample with many tiny weights and a few dominant weights can have much less effective support than its row count suggests. Neither row count nor Neff alone validates an experimental confidence interval. [Effective counts](../../../src/shape.py) and [source-dependence limits](../../../docs/PHASE7_GO_EVIDENCE_REQUIREMENTS.md).

### 42. Was the study preregistered

**Short answer:** The documented grid is post-exploratory frozen, with generator-only cuts. I should not call the whole project preregistered.

**Deeper answer:** Freezing the current projection makes its results auditable and prevents later silent tuning. It does not erase earlier exploration. Any claim about historical decision timing must match the actual record. [Recorded bin-definition policy.](../../../src/projection.py)

### 43. Why does a uniform normalization uncertainty sometimes cancel

**Short answer:** Multiplying every cell by the same positive constant also multiplies the total by that constant, leaving all fractions unchanged.

**Deeper answer:** This is an exact mathematical result for a pure common scaling. A named source can have more complicated effects, so I must inspect its actual variation before treating it as irrelevant for shape. [Shape transformation.](../../../src/phase7_joint_reference.py)

### 44. What exact new evidence would allow a stronger conclusion

**Short answer:** A justified joint source and cross-dependence model, an appropriate sampling procedure, and validation relevant to that procedure and target claim.

**Deeper answer:** Repeated full-unfolding pseudoexperiments could address coverage if their design represented the relevant uncertainties. A larger number of Gaussian draws from the same assumed covariance only reduces Monte Carlo error about that assumed model. It cannot independently establish the model. [Evidence requirements.](../../../docs/PHASE7_GO_EVIDENCE_REQUIREMENTS.md)

## A compact glossary for revision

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
