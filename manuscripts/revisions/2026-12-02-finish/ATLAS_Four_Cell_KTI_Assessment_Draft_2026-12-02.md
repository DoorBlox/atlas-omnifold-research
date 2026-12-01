# A Reproducible Four-Cell Analysis of Leading Charged-Jet Mass and Track Multiplicity in ATLAS 2024 OmniFold Z+Jets Data

Muhammad Wahid Hisyam
Class X-6

## Abstract

The distribution of two jet observables contains information about their co-occurrence as well as their separate frequencies. This study examines charged-jet mass and multiplicity jointly using the ATLAS 2024 OmniFold Z+jets event-weight release. A fixed 2 × 2 grid divides leading charged jets above 5 GeV at generator-defined mass and multiplicity thresholds. For unfolded real data relative to the shared-event nominal generator, the low-mass fraction changes by +0.003680 and the low-multiplicity fraction by −0.014690, while the joint log-odds difference is −0.059733. In the separate pseudodata comparison with independent known-target truth, the respective differences are −0.022976, −0.001964 and +0.052236. Inspecting the four cells explains the opposing marginal changes. The real-data covariance of binary low-category indicators changes by −0.000169, which gives another view of association. Conditional standard errors of the real log-odds difference range from 0.092321 to 0.146783 across four DD/Sherpa correlation assumptions. The analysis provides the reconstructed fractions, association coordinates and sensitivity calculations as a reproducible descriptive analysis. The two-dimensional source correlations and repeated-unfolding coverage remain unresolved.

Keywords: OmniFold; Z+jets; jet substructure; joint distribution; systematic uncertainty

## 1. Introduction

A detector records reconstructed particles whose measured properties are affected by acceptance, selection and resolution. Unfolding estimates a particle-level distribution by correcting for those detector effects. In a one-dimensional histogram, the remaining measured variables are summed over within each bin. For example, a mass histogram includes the contributions from every charged-particle multiplicity within each mass bin. The general problem of obtaining a multidimensional distribution has been studied for many years using multidimensional unfolding methods (D'Agostini, 1995). In this paper we consider a more limited version of the problem: how to recover a specific two-variable summary from a previously published measurement.

Unbinned unfolded event weights allow us to construct this summary after the measurement has been released. OmniFold uses detector-level data to iteratively reweight simulated events and produce particle-level weights. For this study, we use the weights already published by ATLAS. We use the released particle-level weights to make a projection of the selected observables (Andreassen et al., 2020). Arratia et al. (2022) have discussed the advantages of releasing unfolded results in a way that allows other researchers to reuse them. The additional effort required is the treatment of uncertainties across each cell we choose to analyze. Canelli et al. (2026) have addressed some of the problems associated with using weighted unbinned results as inputs for downstream projections.

The source is ATLAS's simultaneous unfolding of 24 observables from Z+jets events using 139 fb⁻¹ of proton-proton data collected at √s = 13 TeV (ATLAS Collaboration, 2024c). The associated 2024 Zenodo record has the event weights that were applied in this work (ATLAS Collaboration, 2024a). The original ATLAS measurement selected Z→μμ events by applying a boosted dimuon requirement and also measured some properties of the two highest-pT charged-particle jets. We start our calculation from the published particle-level weights. This allows the experimental selection and unfolding to be fixed while we perform one joint projection.

The mass and charged particle constituent multiplicities provide information about different properties of the leading jet. Mass is related to how the charged particles are distributed in terms of momentum and angle; multiplicity is the number of charged particles. Therefore, it is possible for their response to radiation and hadronization to vary (Larkoski et al., 2020). ATLAS has provided data on track-based jets, charged particle activity, and joint substructure in different collision energies and event samples (ATLAS Collaboration, 2011, 2019, 2025; ATLAS Collaboration, 2024b). These measurements provide context for this paper, which uses the released OmniFold sample to examine the joint distribution of mass and multiplicity.

A four-cell table allows for easy understanding of how each jet is classified based on low/high mass and multiplicity. Each jet falls into a low/high mass and low/high multiplicity combination. The table has three independent coordinates because the four fractions add up to 1. Two of those are the low-mass and low-multiplicity marginal fractions, and the third is an association coordinate. This allows us to make direct checks on cell total, marginal sum, and uncertainty attached to joint contrasts with a compact grid.

The fundamental statistical issue is how errors propagate in making comparisons of two weighted four-cell shapes. Because weights are determined using data, they are based on common training and detector inputs. Therefore, there are relationships between entries (Desai et al., 2025). Also, the nominal generator includes decisions about hard scattering, parton showers, and non-perturbative physics (Buckley et al., 2011; Gras et al., 2017). Therefore, we first provide an analysis of the differences in cells and associations observed. Next, we assess how their conditional standard errors change under different source-correlation assumptions, while the observed differences remain fixed. This assessment helps determine the degree to which our calculated uncertainty depends upon how it was constructed.

This study answers two questions. The first question is, "What are the four-cell differences, low-category marginal changes, and joint log-odds contrast between the unfolded real data and the shared-event nominal generator?" The second question is, "How do four previously specified DD/Sherpa correlation assumptions affect the conditional standard error, and what does an additional pseudodata comparison with independent known-target truth reveal?" Both of these questions refer to a given projection whose values and construction can be verified by the released data products.

## 2. Materials and methods

### 2.1. Study design and source data

The analysis begins with the released particle-level event records from the ATLAS 2024 Z+jets unbinned measurement (ATLAS Collaboration, 2024a, 2024c; DOI 10.5281/zenodo.11507450). We then use a single selection and compute a summarized four-cell quantity based upon the weights provided by the ATLAS collaboration. The experimental event sample and the initial OmniFold training are treated as inputs. In this way, the extra analysis we perform remains reproducible using the published products.

We use archived weighted sums where we have documented the source of each sum. The unfolded real-data weights and shared-event nominal-generator summaries were extracted in GitHub Actions run 42324639484. The unfolded pseudodata weights and independent target-truth sample were obtained in GitHub Actions run 42327464929. The snapshots titled phase7-v1 and phase7-v2 represent the total cell counts, signed source variation values and paired mixed-weight moment values. The hash value of each input file is used to identify the input used in the calculation of the results presented here. By building a fixed projection from the archived derived records, we avoid having to reprocess the original multi-gigabyte archive.

Every fraction in this report depends upon the chosen charged-jet sample. We normalize the four weighted cell totals by their sum, then compare shapes formed with the same selection. All of the event weights, data bootstrap variations, model training bootstraps, network ensembles, and systematic variations are computational inputs we used to build the summary statistics and their conditional covariance. Absolute cell cross sections would require the normalization for this selected sample. The present analysis reports its normalized shape.

### 2.2. Fixed selection and the four-cell estimand

For the leading charged-particle jet, we select events with p<sub>T, track j1</sub> > 5 GeV, the transverse momentum of the leading charged jet. The nominal generator sets the low/high mass threshold at 10.594606399536133 GeV and the charged-constituent multiplicity threshold at 11 for the four-cell comparison. Our cell labels are LL, LH, HL, and HH. First is the mass category; second is the multiplicity category. All code, tables and figures use this ordering. Mass below 10.594606399536133 GeV is low and mass at or above it is high; multiplicity of 11 or fewer is low and multiplicity above 11 is high.

Both thresholds were computed as weighted-median cutoffs from the selected nominal-generator events, then frozen for all comparisons. Multiplicity is an integer, and the low category includes every event at the threshold of 11. Its reference fraction therefore need not equal one half. The four joint cells are also not constrained to contain equal fractions. These cutoffs give a compact comparison rule; they are not claimed to be unique or optimal. The threshold routines are recorded in src/shape.py and src/phase7_covariance.py.

The four weighted total values are represented by h = (h<sub>LL</sub>, h<sub>LH</sub>, h<sub>HL</sub>, h<sub>HH</sub>) and the sum of these selected values is represented by H = ∑<sub>i</sub> h<sub>i</sub>. For H > 0, the normalized fraction within cell i can be expressed as p<sub>i</sub> = h<sub>i</sub>/H. If the first two cells are combined then P(mass low) = p<sub>LL</sub> + p<sub>LH</sub>; if LL and HL are combined then P(multiplicity low) = p<sub>LL</sub> + p<sub>HL</sub>. There are only three free coordinates for the normalized vector. Because all four released cell fractions are positive, it is possible to evaluate the association measures listed below.

We describe association using the natural log odds ratio:

$$
L(p) = \ln\!\left(\frac{p_{LL}p_{HH}}{p_{LH}p_{HL}}\right).
$$

The two marginals also allow a second association coordinate. Let M = P(mass low), N = P(multiplicity low) and D = p<sub>LL</sub> - MN. For binary low category indicators, D is their covariance. These coordinates can be used to construct the contingency table: p<sub>LL</sub> = MN + D, p<sub>LH</sub> = M(1 - N) - D, p<sub>HL</sub> = N(1 - M) - D and p<sub>HH</sub> = (1 - M)(1 - N) + D. We calculate ΔD from the reported fractions in order to compare with the change in log odds. Section 2.3 defines the separate covariance matrix that was used for error propagation.

When all four fractions are positive, the condition that L=0 can be expressed as: p<sub>LL</sub> p<sub>HH</sub> = p<sub>LH</sub> p<sub>HL</sub>. Each statistic (T) is evaluated using the difference ΔT = T(p<sub>unfolded</sub>) - T(q<sub>reference</sub>). In the evaluation with respect to the real-data, q<sub>reference</sub> refers to the nominal generator evaluated over the same support as the simulated events. For pseudodata, q<sub>reference</sub> refers to an independent sample from a known target distribution. These two types of reference distributions enter into the covariance calculation presented in section 2.4.

In addition, we look into how a change in the log odds could vary from a change in D. Beginning at the reference point (M<sub>q</sub>, N<sub>q</sub>, D<sub>q</sub>), we replace each of the two marginals with their respective unfolded value while keeping D<sub>q</sub> constant. Then, we substitute D<sub>p</sub> for D<sub>q</sub> and calculate L again. The sum of these two changes gives the actual ΔL. The attribution is determined by following the exact steps in the above mentioned order; however, there are other methods available to decompose the arithmetic.

### 2.3. Source-family accounting and normalized-shape covariance

The archived calculation includes 29 source covariance components. Twenty-five carry systematic-source labels in this project. The other four are based upon finite evaluation-MC statistics, data bootstrap, MC-training bootstrap and the neural-network ensemble. ATLAS reported 25 systematic uncertainties in their original paper; a complete one-to-one mapping to the project-level labels has not been established. An official one-dimensional pseudodata example contained 15 project-equivalent source families. These inventories are recorded separately for the four-cell calculation. The conditional calculation treats the source families as independent and sums their covariance contributions.

We can propagate our source covariance from our weighted counts to our normalized fractions using the Jacobian J = (I − p1<sup>T</sup>)/H; I being a 4 × 4 identity matrix and 1 being an all-ones vector. If we have a count covariance V<sub>h</sub>, then our first order normalized covariance is given by V<sub>p</sub> = J V<sub>h</sub> J<sup>T</sup>. This is a symmetric positive-semidefinite 4 × 4 matrix and satisfies V<sub>p</sub> 1 = 0. Our normalization constraint gives us three linearly independent contrast directions which corresponds to the number of free cell fractions.

Replica covariance uses the R−1 divisor for R replicas. For the network-ensemble contribution, our implementation follows the public helper by dividing the sample covariance by R. We retain this as a conditional convention. ATLAS describes its nominal event weight as the median of 100 network weights (ATLAS Collaboration, 2024c); this calculation does not establish the sampling variance of that median. The data-bootstrap inputs contain 100 replicas for real data and 25 for pseudodata. Each sample has 25 MC-training bootstrap replicas and 100 network-ensemble members. The helper source and its audited hash are identified in Data and code availability. Applying these conventions to normalized four-cell replica shapes is a project-defined extension.

### 2.4. Different reference statistics in real and pseudodata comparisons

The real-data unfolded and nominal generator distributions have been weighted using the same underlying simulation data. As such, their finite evaluation-MC comparison includes a paired cross-covariance computed from the archived mixed-weight moments. On the other hand, the known target pseudo-data truth is independently sampled; therefore, its finite-MC contribution is added to the sensitivity study as an independent reference term. Finally, all other training and systematic contributions are assigned to the unfolded distribution's side of the equation via the conditional implementation. Therefore, there are two distinct ways in which we define how we calculate the covariances that will be used in our sensitivity study. The paired finite-MC term replaces the measurement-only evaluation-MC term in the real comparison, so that term is not counted twice.

For a differentiable statistic T, the first-order variance of its unfolded-minus-reference contrast is Var(ΔT) ≈ g<sub>p</sub><sup>T</sup> V<sub>pp</sub> g<sub>p</sub> + g<sub>q</sub><sup>T</sup> V<sub>qq</sub> g<sub>q</sub> - 2g<sub>p</sub><sup>T</sup> V<sub>pq</sub> g<sub>q</sub>. The low mass gradient is (1, 1, 0, 0), and the low multiplicity gradient is (1, 0, 1, 0). For L, the gradient is (1/p<sub>LL</sub>, -1/p<sub>LH</sub>, -1/p<sub>HL</sub>, 1/p<sub>HH</sub>), evaluated at the corresponding unfolded or reference fraction. The square root of each propagated variance is the model-conditional standard error reported in Tables 2 and 3. Here g<sub>p</sub> and g<sub>q</sub> are the gradients of T evaluated at p and q, respectively; V<sub>pp</sub> and V<sub>qq</sub> are the covariance matrices of the unfolded and reference shapes, and V<sub>pq</sub> is the cross-covariance between the two shape estimates.

### 2.5. Four source-correlation sensitivity scenarios

The audited ATLAS one-dimensional helper treats the data-driven unfolding-prior (DD) source as a signed count shift and optionally smooths the Sherpa hidden-variable shifts along the ordered bin coordinates (see Data and code availability). Applying one-dimensional smoothing to our mass-by-multiplicity grid would require a specified bin ordering. We use the archived signed four-cell inputs without one-dimensional smoothing and examine how DD and Sherpa within-source correlation assumptions affect the conditional standard errors.

A single correlated source produces one signed four-cell count-shift vector. The four-bin alternative treats the signed shift in each count bin as a separate nuisance component before applying the common shape normalization. The cross-product of these options for DD and Sherpa results in four different scenarios: full/full, four-bin/full, full/four-bin and four-bin/four-bin. We use full/full as our baseline for both table presentation and source-variance accounting. The remaining three scenarios allow us to evaluate the impact of the within-source dependence assumption.

### 2.6. Single known-target pseudodata comparison and computational checks

ATLAS also released one unfolded pseudodata sample with a defined target distribution. Using the same leading jet selection and the same four cell boundaries as applied to the public data, we evaluate the difference between the unfolded distribution and the target distribution. The independent target provides a baseline for evaluating one resulting unfolded distribution. A study of repeated-unfolding interval coverage would require independent detector-level pseudoexperiments, full-unfolding runs for each and corresponding known target distributions. These additional inputs are beyond the available release.

The historical frozen evidence package passed 12 checks. The original workflow passed 107 regression tests, and the subsequent four-cell-v1 release run passed 116 tests (GitHub Actions run 42456196595). These archived checks support reconstruction of the reported derived quantities; they do not rerun the experimental unfolding. We have verified the archived hashes, selection thresholds, normalized cell sums, source inventory, replica covariance estimators, paired generator moments, and independently sampled target precision. In addition, the matrix tests were conducted in a three-dimensional contrast space.

## 3. Results

### 3.1. Four-cell joint shapes

The four-cell fractions chosen for each unfolded sample along with its associated reference are presented in Table 1. Each group of four fractions totals to one; the four unfolded-minus-reference cell contrasts sum to zero. Figure 1 shows the shapes on a single normalized-fraction color scale. The reference columns separate the shared nominal generator from the independently sampled known target.

Table 1. Four-cell fractions of selected leading charged jets, with unfolded and reference values and their percentage-point differences. Mass category precedes multiplicity category in each label.

| Sample | Cell | Unfolded fraction | Reference fraction | Δ (percentage points) |
| --- | --- | --- | --- | --- |
| Real | LL | 0.428715 | 0.434163 | −0.5447 |
| Real | LH | 0.074963 | 0.065836 | +0.9127 |
| Real | HL | 0.132753 | 0.141996 | −0.9243 |
| Real | HH | 0.363569 | 0.358006 | +0.5563 |
| Pseudodata | LL | 0.436624 | 0.448999 | −1.2376 |
| Pseudodata | LH | 0.072535 | 0.083135 | −1.0600 |
| Pseudodata | HL | 0.120095 | 0.109683 | +1.0412 |
| Pseudodata | HH | 0.370746 | 0.358182 | +1.2564 |

Note. Real unfolded weights and the nominal generator share simulated-event support; pseudodata truth is independently sampled. Percentage-point differences are calculated from unrounded fractions.

The largest real-data changes are found in the discordant cells: HL decreases by 0.9243 percentage points while LH increases by 0.9127 points. LL decreases by 0.5447 points and HH increases by 0.5563 points. A different pattern occurs with the pseudodata comparison. Compared to the independent target, LL and LH decrease by 1.2376 and 1.0600 percentage points, while HL and HH increase by 1.0412 and 1.2564 points. The marginal calculations below are based upon these four-cell comparisons.

![Scientific figure](figures/image1.png)

Figure 1. Selected normalized four-cell distributions. Top: unfolded real data and shared nominal generator. Bottom: unfolded pseudodata and independently sampled known-target truth. The color scale is common to all panels.

### 3.2. Marginal changes and the association coordinate

Adding the two low-mass real-data cells gives a low-mass fraction of 0.503679, compared with 0.499999 for the nominal generator (+0.003680). We find that the low-multiplicity fraction is 0.561468 compared to 0.576158 (−0.014690). We also report the corresponding log odds as 2.751272 and 2.811005, giving us a difference of ΔL = −0.059733. When comparing pseudodata to independent truth, the differences in mass-low, multiplicity-low, and log-odds are −0.022976, −0.001964 and +0.052236, respectively. Table 2 provides the conditional standard errors associated with each contrast, while Figure 2 illustrates the signed cell and marginal contrasts.

Table 2. Marginal fractions and joint log odds in each unfolded/reference pair, including signed contrasts and full/full model-conditional standard errors.

| Sample | Summary | Unfolded | Reference | Signed Δ | Conditional SE |
| --- | --- | --- | --- | --- | --- |
| Real | Mass low | 0.503679 | 0.499999 | +0.003680 | 0.018401 |
| Real | Multiplicity low | 0.561468 | 0.576158 | −0.014690 | 0.011648 |
| Real | Log odds L | 2.751272 | 2.811005 | −0.059733 | 0.092321 |
| Pseudodata | Mass low | 0.509159 | 0.532135 | −0.022976 | 0.019862 |
| Pseudodata | Multiplicity low | 0.556719 | 0.558682 | −0.001964 | 0.008434 |
| Pseudodata | Log odds L | 2.922239 | 2.870003 | +0.052236 | 0.056651 |

Note. Marginal differences are changes in probability; L is a dimensionless log odds. The standard errors use first-order propagation under the stated provisional full/full source model.

![Scientific figure](figures/image2.png)

Figure 2. Signed four-cell and marginal differences, unfolded minus the corresponding reference, in percentage points. Each marginal is obtained by adding its two relevant cells.

The four cell differences account for the opposing real-data marginal changes. LL decreases by 0.005447 and LH increases by 0.009127; the total marginal change is positive. Low multiplicity marginal combines LL with HL (which decreases by 0.009243) and has a negative total marginal change. The two total marginal changes describe the allocation of probability among concordant and discordant cells.

For the real-data comparison, the binary indicator covariance D is 0.145915785 in unfolded data and 0.146084301 in the nominal generator. This gives us ΔD = -0.000168516. For pseudodata, D is 0.153165601 compared to 0.151705224 in independent truth, giving us ΔD = +0.001460377. These values are calculated from the unrounded fractions in joint_cells.csv underlying Table 1. The calculation is implemented in src/joint_association_audit.py in the repository. No propagated standard error or significance test for ΔD is reported here.

The given counterfactual divides the change in L for the real-data case (ΔL) into two separate components: one component that adjusts the marginals, changing L by −0.055356372 while holding D constant, and a second contribution to L of −0.004377106 when D is changed to its unfolded value at those marginals. The two contributions sum to ΔL = −0.059733478. For pseudodata, the same order gives a contribution to L of +0.012918790 from changing the marginals, followed by +0.039317355 from changing D. These adjustments sum to +0.052236145. The two comparisons therefore have different contributions along this path; another order of changes would give a different decomposition.

### 3.3. Sensitivity to covariance assumptions

The first option (full/full) produces a real-data conditional standard error of 0.092321 for the log-odds difference. Changing DD and Sherpa to four bins results in an increase of 59%, producing 0.146783. For pseudodata, the corresponding value increases from 0.056651 to 0.112847, nearly doubling. Table 3 and Figure 3 illustrate the intermediate choices. Each scenario used the identical unfolded and reference fractions to demonstrate the impact of the within-source correlation choice on the precision reported.

Table 3. Conditional standard errors for the unfolded-minus-reference log-odds difference under four DD/Sherpa within-source correlation assumptions.

| DD source correlation | Sherpa source correlation | Real conditional SE | Pseudo conditional SE |
| --- | --- | --- | --- |
| Full | Full | 0.092321 | 0.056651 |
| Four-bin | Full | 0.106422 | 0.078706 |
| Full | Four-bin | 0.136904 | 0.098738 |
| Four-bin | Four-bin | 0.146783 | 0.112847 |

Note. Full denotes one coherent signed four-cell source shift. Four-bin denotes separate count-bin contributions. Each case uses the same count-to-shape Jacobian.

![Scientific figure](figures/image3.png)

Figure 3. Conditional log-odds standard errors under the four stated DD/Sherpa models for the real and pseudodata comparisons.

The variance decomposition shows us that there are several major contributors to each of the summary metrics. Under the full/full model, DD unfolding, Sherpa hidden variable, and the main tracking-efficiency component are responsible for approximately 31.5%, 27.3%, and 24.4% of the modeled real-data mass-low variance, respectively. Tracking efficiency and Sherpa also account for approximately 34.7% and 22.9% of the low-multiplicity variance, respectively. Additionally, the Sherpa hidden variable is responsible for approximately 96.02% of the log-odds variance in the real calculations and approximately 87.85% in the pseudodata calculations (see Figure 4). All of the percentages shown above were obtained through the source-variance decomposition of our chosen model.

![Scientific figure](figures/image4.png)

Figure 4. The five largest modeled contributions to log-odds variance under full/full, shown separately for real data and pseudodata. Horizontal positions use a logarithmic percentage scale.

### 3.4. Single known-target comparison and verification status

The pseudodata comparison gives one independently sampled known target for the unfolded pseudodata sample. Tables 1 and 2 give its 4-cell and marginal differences, and the finite MC precision of the target is included in the covariance of the target. This checks the selected projection in one known-target case. The resulting cases can be compared with the real-data comparisons as long as they are based on the same cell definitions.

The five numerical CSV tables, four vector figures, the generated manuscript-results file and a SHA-256 manifest are included in the reproducibility package. Archives include checked normalized fractions, all 29 source components, reconstructed covariance matrices and the distinct reference-covariance treatments. The earlier numerical workflow passed 107 code tests and 12 evidence-package checks; the historical four-cell-v1 release workflow passed 116 tests (run 42456196595). This record allows for direct comparison of the reported values with the archived source sums.

## 4. Discussion

### 4.1. The information hidden by separate marginals

The use of the discordant-cell pattern helps to resolve some of what appears to be contradictory marginal changes. For example, in the actual data, we find that the low mass fraction has increased by 0.3680 percentage points as a result of LH increasing by 0.9127 percentage points, which outweighs the decline of 0.5447 percentage points in LL. At the same time, the low-multiplicity fraction has decreased by 1.4690 percentage points as both LL and HL have declined. Thus, viewing each cell individually provides a different perspective on where the differences lie. Furthermore, the two association coordinate variables provide additional qualifications: ΔL = -0.059733; ΔD = -0.000169. Finally, under the conditions specified in our counterfactual, most of the real-data log-odds contrast is arithmetically reproduced by changing the marginals while holding the reference D fixed along this stated path.

The use of a four-cell table that has been normalized will retain one of its association coordinates after the two marginals are fixed. Therefore, it is possible for two tables to have identical low-mass and low-multiplicity shares but allocate varying proportions to LL and HH. Because of this, when using a joint table, you obtain information that would otherwise be lost if you used two separate histograms. Additionally, the thresholds selected and the within-cell variation determine how much detail is present in the joint table; therefore, a four-cell table provides an understandable summary for the current comparison.

Releasing unbinned event weights allows for a downstream projection of this nature to be feasible (Arratia et al., 2022; ATLAS Collaboration, 2024c). The present contribution provides an auditable case study of a single four-cell observable: it displays the observed shifts in each of the four cells, the distinct comparative designs used, and the correlation choices made for sources of uncertainty within the same analysis. The parent ATLAS measurement already includes derived observables and validation in two-dimensional kinematic subregions (ATLAS Collaboration, 2024c). This study adds a documented four-cell projection and its conditional sensitivity analysis within that broader framework.

### 4.2. Interpreting the nominal-generator comparison

The real-data and nominal-generator fractions show which parts of the selected shapes differ. The conditional standard errors describe the size of the modeled uncertainty for each chosen DD/Sherpa covariance scenario. In order to perform a calibrated compatibility test, we would need to provide a physically motivated covariance that describes the entire difference between the two shapes, including all cross-dependencies resulting from the learning process; additionally, we would need to identify a valid reference distribution for the test statistic. Because of our inability to provide these missing components, we consider them to be limits on our ability to draw inferences from the data, which will be discussed in more detail in Section 4.5.

The relative contributions of hard scatters, showers, and non-perturbative modeling determine the resulting particle-level distributions of jet substructure (Buckley et al., 2011). These relative contributions may vary among different generators, which could result in differences in charged-jet observables (Gras et al., 2017). For the comparisons to real data, we used one nominal generator and established fixed threshold values. This comparison assesses the nominal generator as a whole and does not isolate the effect of an individual modeling component. Choosing thresholds from the nominal generator fixes one comparison rule in advance; another threshold choice could produce different cell contrasts.

The fractions reported are conditional normalized shapes for a specific sample of jets with p<sub>T, track j1</sub> > 5 GeV. However, the inclusive fiducial cross section reported in the parent measurement uses a different normalization. Therefore, if we were to calculate the absolute four-cell cross sections from our results, we would need to know what the normalization was for the sample we selected. This means that we interpret our findings based on the four fractions, and the way they change relative to each other.

### 4.3. Correlation assumptions drive the conditional precision

The use of within-source correlation assumptions has a substantial impact on the precision of our calculations. When using the exact same log odds differences from the same real data, the full/full assumption produces a value of 0.092321, and the four-bin/four-bin assumption produces a value of 0.146783. Similarly, the full/full assumption produces a value of 0.056651 for the analogous pseudo-data, and the four-bin/four-bin assumption produces a value of 0.112847. We process the signed shifts differently prior to applying the common normalization step; this explains why the standard errors vary and the central fractions remain constant. Table 3 presents the complete sensitivity pattern.

The sensitivity of the log-odds gradient to the Sherpa source in the full/full model is explained by the derivative using reciprocal-probability weighting of each of the four cells to compare those cells which are categorized as concordant vs. those categorized as discordant. Marginals use fixed coefficient sums of selected cell fractions. Therefore, the same source-shift pattern may have varying levels of contribution to both marginal and log-odds summary statistics. In the real data application, approximately 96 percent of the modeled log-odds variance was attributed to the Sherpa hidden-variable component, while the DD and tracking efficiency components contributed more to the marginal summaries. These statements relate to the decomposition chosen for analysis.

In fact, there are several source covariance matrices that meet the algebraic conditions of a normalized four cell distribution. All of these matrices can be positive semi-definite; each can contain a normalization null direction; and each can operate on three linearly independent contrasts with different variances assigned to L. The audited one-dimensional helper specifies replica treatment and signed shifts of its original projections (see Data and code availability). Applying the helper’s ordered one-dimensional Sherpa smoothing to the current 2 × 2 grid would require a justified ordering or a separate two-dimensional kernel; neither is specified by that helper. Therefore we present the four DD/Sherpa scenarios as sensitivity studies and leave the physical two-dimensional source-correlation model unresolved.

### 4.4. Interpretation of the known-target example

The pseudodata for LL and LH falls 1.2376 and 1.0600 percentage points below independent truth. The pseudodata for HL and HH are above truth by 1.0412 and 1.2564 points. The difference in low-mass and low-multiplicity are −0.022976 and −0.001964, while ΔL is +0.052236. This pattern describes the residual difference from a known target in one example. It complements the real-data comparison because the independent truth sample has a different statistical relationship to the unfolded weights.

A future coverage study would generate independent detector-level pseudoexperiments, perform a complete unfolding for each and determine how many calculated intervals contain their known truth. The ATLAS release provides one unfolded pseudodata sample used in the current analysis. Our conditional covariance includes the finite-MC uncertainty of the independent target sample. We have incorporated this uncertainty into our conditional standard errors. We use bootstrap replicas and conditional Gaussian draws to check behavior within the stipulated covariance model; a repeated full-experiment coverage study remains a distinct validation task.

### 4.5. Limitations, originality and reproducibility

The actual contribution is the complete description of the four-cell reconstruction and an evaluation of the associated conditional uncertainty. There is a long history of studies of both charged particle tracking observables and multi-dimensional jet substructure (ATLAS Collaboration, 2011, 2024b, 2025). The analysis described here provides a relatively simple, independently verifiable example based upon the 24-dimensional data set released. Its suitability for a specialized physics journal requires independent review of the methodology, originality and interpretation.

The scope of this science is defined by several limits. There is one threshold for mass and one for multiplicity, one leading charged jet and one nominal generator; however, different patterns might be obtained using other limits and generators. Of the 29 archived components, there is not a complete 1-to-1 match to the ATLAS published source labels. The four DD/Sherpa assumptions provide alternative within-source correlations across the four cells; a physically justified two-dimensional model and its cross-source correlations remain unverified for this projection. A single pseudodata comparison does not provide a repeated-unfolding coverage estimate. Therefore, the present evidence prevents us from making a calibrated generator acceptance/rejection statement.

The archive provides a means of reproducing the results obtained by using descriptive techniques. The archive contains the threshold values used in the analysis; the weighted cell sums in LL, LH, HL, HH order; the signed source moment of each cell; the mixed moments required for the shared-event comparator; the selection of scenarios and the inputs to the figures. From these records, tables can be produced. If we wish to extend this work to include more precise bins, more generators, or to use experimental calibration to determine how the models should behave, then we will have to provide additional input data and develop a specific validation procedure.

## 5. Conclusion

The four-cell projection demonstrates the manner in which charged jet mass and multiplicity differences vary in their distribution over the joint table. When compared with the common nominal generator, real unfolded data show a low-mass marginal difference (+0.003680), a low-multiplicity marginal difference (−0.014690), and a log-odds contrast (−0.059733). The cell contrasts explain the opposing directions of the two marginal changes. The binary-indicator covariance changes by -0.000169, providing another association coordinate for the same joint distribution. A second descriptive example can be found in the independent known-target pseudodata comparison.

The conditional standard error varies with the DD/Sherpa correlation structure. The real log-odds standard error for each of the four conditional models varies between 0.092321 and 0.146783. Since there are unresolved physical two-dimensional correlations and repeated-unfolding calibration in the publicly available source information, we view these as model sensitivity results. The released numerical record allows the direct examination of the joint-shape comparison and its assumptions.

## Data and code availability

The source ATLAS event weight data can be found on https://doi.org/10.5281/zenodo.11507450. The five numerical tables, four figures and SHA-256 hashes are archived in https://github.com/DoorBlox/atlas-omnifold-research/tree/b7551bfae7e2c17b87a78bd1ece25007f3a58618/results/four-cell-v1, while the underlying four-cell moments and signed source records are retained in data/derived/phase7-v1 and data/derived/phase7-v2 in the same repository. The generation script used for these four-cell results is src/phase7_kti_bundle.py, which was executed with the following command: python -m src.phase7_kti_bundle --v1 data/derived/phase7-v1 --v2 data/derived/phase7-v2 --out outputs/four-cell-v1. The script reconstructs this study’s fixed four-cell projection from the archived derived records. Credit for both the original ATLAS measurement and the subsequent secondary analysis presented in this work is given individually.

Source-specific covariance conventions refer to CERN’s public [multifold_util.py](https://gitlab.cern.ch/atlas-physics/public/sm-z-jets-omnifold-2024/-/raw/master/multifold_util.py). The file’s full SHA-256, the reviewed functions and the limits of their two-dimensional extension are documented in the [pinned source-code audit](https://github.com/DoorBlox/atlas-omnifold-research/blob/b7551bfae7e2c17b87a78bd1ece25007f3a58618/docs/PHASE7_PRIMARY_SOURCE_COVARIANCE_AUDIT.md). This audit identifies the inspected code by content hash because the upstream master branch can change.

## Acknowledgments

This independent study uses the public ATLAS measurement and event-weight release. The ATLAS Collaboration carried out the original data collection and unfolding. The secondary four-cell analysis presented here uses those released products.

## References

Andreassen, A., Komiske, P. T., Metodiev, E. M., Nachman, B., & Thaler, J. (2020). OmniFold: A method to simultaneously unfold all observables. Physical Review Letters, 124(18), 182001. https://doi.org/10.1103/PhysRevLett.124.182001

Arratia, M., Butter, A., Campanelli, M., Croft, V., Gillberg, D., Ghosh, A., Lohwasser, K., Malaescu, B., Mikuni, V., Nachman, B., Rojo, J., Thaler, J., & Winterhalder, R. (2022). Publishing unbinned differential cross section results. Journal of Instrumentation, 17(1), P01024. https://doi.org/10.1088/1748-0221/17/01/P01024

ATLAS Collaboration. (2011). Properties of jets measured from tracks in proton-proton collisions at center-of-mass energy √s = 7 TeV with the ATLAS detector. Physical Review D, 84(5), 054001. https://doi.org/10.1103/PhysRevD.84.054001

ATLAS Collaboration. (2019). Measurement of distributions sensitive to the underlying event in inclusive Z boson production in pp collisions at √s = 13 TeV with the ATLAS detector. European Physical Journal C, 79, 666. https://doi.org/10.1140/epjc/s10052-019-7162-0

ATLAS Collaboration. (2024a). ATLAS OmniFold 24-Dimensional Z+jets Open Data [Data set]. Zenodo. https://doi.org/10.5281/zenodo.11507450

ATLAS Collaboration. (2024b). Measurement of jet substructure in boosted tt̄ events with the ATLAS detector using 140 fb−1 of 13 TeV pp collisions. Physical Review D, 109(11), 112016. https://doi.org/10.1103/PhysRevD.109.112016

ATLAS Collaboration. (2024c). Simultaneous unbinned differential cross-section measurement of twenty-four Z+jets kinematic observables with the ATLAS detector. Physical Review Letters, 133(26), 261803. https://doi.org/10.1103/PhysRevLett.133.261803

ATLAS Collaboration. (2025). Measurement of jet track functions in pp collisions at √s = 13 TeV with the ATLAS detector. Physics Letters B, 868, 139680. https://doi.org/10.1016/j.physletb.2025.139680

Buckley, A., Butterworth, J., Gieseke, S., Grellscheid, D., Höche, S., Hoeth, H., Krauss, F., Lönnblad, L., Nurse, E., Richardson, P., Schumann, S., Seymour, M. H., Sjöstrand, T., Skands, P., & Webber, B. (2011). General-purpose event generators for LHC physics. Physics Reports, 504(5), 145–233. https://doi.org/10.1016/j.physrep.2011.03.005

Canelli, F., Cormier, K., Cudd, A., Gillberg, D., Huang, R. G., Jin, W., Lee, S., Mikuni, V., Miller, L., Nachman, B., Pan, J., Pani, T., Pettee, M., Song, Y., & Torales Acosta, F. (2026). A practical guide to unbinned unfolding. European Physical Journal C, 86, 106. https://doi.org/10.1140/epjc/s10052-025-15265-9

D’Agostini, G. (1995). A multidimensional unfolding method based on Bayes’ theorem. Nuclear Instruments and Methods in Physics Research Section A, 362(2–3), 487–498. https://doi.org/10.1016/0168-9002(95)00274-X

Desai, K., Long, O., & Nachman, B. (2025). Unbinned inference with correlated events. European Physical Journal C, 85, 1089. https://doi.org/10.1140/epjc/s10052-025-14835-1

Gras, P., Höche, S., Kar, D., Larkoski, A., Lönnblad, L., Plätzer, S., Siódmok, A., Skands, P., Soyez, G., & Thaler, J. (2017). Systematics of quark/gluon tagging. Journal of High Energy Physics, 2017(7), 091. https://doi.org/10.1007/JHEP07(2017)091

Larkoski, A. J., Moult, I., & Nachman, B. (2020). Jet substructure at the Large Hadron Collider: A review of recent advances in theory and machine learning. Physics Reports, 841, 1–63. https://doi.org/10.1016/j.physrep.2019.11.001
