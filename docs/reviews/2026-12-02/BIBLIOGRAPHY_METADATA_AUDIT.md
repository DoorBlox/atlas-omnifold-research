# Bibliography metadata audit — 14 DOI seeds

**Review date:** 2026-12-02, Asia/Jakarta
**Scope:** bounded primary-source metadata review for the descriptive ATLAS four-cell secondary study.
**Input:** [references/doi-seeds.txt at de5acfe9992bbb35330a62e34a50e0b42cabaa33](https://github.com/DoorBlox/atlas-omnifold-research/blob/de5acfe9992bbb35330a62e34a50e0b42cabaa33/references/doi-seeds.txt), 14 unique DOI strings; GitHub blob SHA `d561935ce2c2586f79d1331b307edf32ba06acaa`.

## Result and limits

All 14 seed identities were matched to publisher records, author-deposited original-paper records, or official institutional repositories. They comprise 13 journal publications and one versioned dataset. Their broad topical relevance is plausible; the judgments below are reviewer inferences from their titles, abstracts and the project's [stated study scope](https://github.com/DoorBlox/atlas-omnifold-research/blob/de5acfe9992bbb35330a62e34a50e0b42cabaa33/README.md).

**This is not a source-to-manuscript citation audit.** The selected DOCX was unavailable. Its reference wording, numbering, in-text placement, completeness, and support for individual claims remain unchecked. The seed header says the entries came from **v0.3**; the separately reported **v0.6** lineage description remains unresolved. Neither description is silently adopted as the provenance of the selected draft. No DOI seed was changed.

Titles below retain source wording with mathematical typography normalized for Markdown. Lead authors are sufficient for this check; complete author lists were not transcribed. “Preprint year” means the first recorded submission, not the last revision. An unverified preprint field does not undermine a separately verified journal record.

## Verified records, in original seed order

### 1. OmniFold method

- **DOI:** [10.1103/PhysRevLett.124.182001](https://doi.org/10.1103/PhysRevLett.124.182001).
- **Publication:** Anders Andreassen et al. *OmniFold: A Method to Simultaneously Unfold All Observables*. **Physical Review Letters 124, 182001 (2020)**; publisher date 7 May 2020.
- **Preprint:** arXiv:1911.09107, first submitted **20 November 2019**. The journal citation is a 2020 publication.
- **Relevance:** foundational method behind the released event weights; methodological background, rather than independent validation of this secondary analysis.
- **Primary evidence:** [APS](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.124.182001); [author preprint record](https://arxiv.org/abs/1911.09107).

### 2. Publishing unbinned results

- **DOI:** [10.1088/1748-0221/17/01/P01024](https://doi.org/10.1088/1748-0221/17/01/P01024).
- **Publication:** Miguel Arratia et al. *Publishing unbinned differential cross section results*. **Journal of Instrumentation 17(01), P01024 (2022)**.
- **Preprint:** arXiv:2109.13243, first submitted **27 September 2021**, titled *Presenting Unbinned Differential Cross Section Results*. The title changes from **Presenting** to **Publishing** in the journal record.
- **Relevance:** directly relevant to reusable unbinned measurements and constructing observables after publication.
- **Primary evidence:** [KIT official publication record](https://publikationen.bibliothek.kit.edu/en/1000143299); [MIT author repository](https://dspace.mit.edu/entities/publication/37514438-5956-47b5-9bf0-deb69838e65e); [preprint](https://arxiv.org/abs/2109.13243).

### 3. ATLAS charged-track jets

- **DOI:** [10.1103/PhysRevD.84.054001](https://doi.org/10.1103/PhysRevD.84.054001).
- **Publication:** G. Aad et al. (ATLAS Collaboration). *Properties of jets measured from tracks in proton-proton collisions at center-of-mass energy √s = 7 TeV with the ATLAS detector*. **Physical Review D 84, 054001 (2011)**.
- **Preprint:** arXiv:1107.3311, first submitted **17 July 2011**.
- **Relevance:** background on charged-particle jets, constituent multiplicity and generator sensitivity. Its collision energy and event selection differ from the target release.
- **Primary evidence:** [APS](https://journals.aps.org/prd/abstract/10.1103/PhysRevD.84.054001); [ATLAS preprint](https://arxiv.org/abs/1107.3311).

### 4. Underlying event in inclusive Z production

- **DOI:** [10.1140/epjc/s10052-019-7162-0](https://doi.org/10.1140/epjc/s10052-019-7162-0).
- **Publication:** G. Aad et al. (ATLAS Collaboration). *Measurement of distributions sensitive to the underlying event in inclusive Z boson production in pp collisions at √s = 13 TeV with the ATLAS detector*. **The European Physical Journal C 79, 666 (2019)**; published **8 August 2019**.
- **Preprint:** exact identifier and first-submission date **unverified in this bounded audit**.
- **Relevance:** context for charged-particle activity and underlying-event modelling in Z events; it is a different measurement from the 24-dimensional OmniFold release.
- **Primary evidence:** [publisher](https://link.springer.com/article/10.1140/epjc/s10052-019-7162-0); [CERN record](https://cds.cern.ch/record/2676100?ln=en).

### 5. ATLAS released event data

- **DOI:** [10.5281/zenodo.11507450](https://doi.org/10.5281/zenodo.11507450).
- **Dataset:** ATLAS Collaboration. *ATLAS OmniFold 24-Dimensional Z+jets Open Data*. **Zenodo, version v1, 6 June 2024**. This DOI identifies the dataset record, not a journal article or preprint.
- **Relevance:** direct source release for the four-cell analysis. The record explicitly includes real-data and pseudodata measurements, MC predictions, leading/subleading charged-jet four-momenta, and charged-constituent counts.
- **Primary evidence:** [versioned Zenodo record](https://zenodo.org/records/11507450); [linked official documentation repository](https://gitlab.cern.ch/atlas-physics/sm/wz/z-jets-omnifold-2024). The documentation repository was identified from Zenodo, not independently audited here; no dataset files were downloaded.

### 6. ATLAS boosted top jet substructure

- **DOI:** [10.1103/PhysRevD.109.112016](https://doi.org/10.1103/PhysRevD.109.112016).
- **Publication:** G. Aad et al. (ATLAS Collaboration). *Measurement of jet substructure in boosted t t̄ events with the ATLAS detector using 140 fb⁻¹ of 13 TeV pp collisions*. **Physical Review D 109, 112016 (2024)**.
- **Preprint:** arXiv:2312.03797, first submitted **6 December 2023**. Use 2024 for the journal citation.
- **Relevance:** related charged-component substructure and one-/two-dimensional differential measurements. The top-pair process and jet selection differ from the Z+jets study.
- **Primary evidence:** [APS](https://journals.aps.org/prd/abstract/10.1103/PhysRevD.109.112016); [ATLAS preprint](https://arxiv.org/abs/2312.03797).

### 7. ATLAS 24-dimensional measurement

- **DOI:** [10.1103/PhysRevLett.133.261803](https://doi.org/10.1103/PhysRevLett.133.261803).
- **Publication:** G. Aad et al. (ATLAS Collaboration). *Simultaneous unbinned differential cross-section measurement of twenty-four Z+jets kinematic observables with the ATLAS detector*. **Physical Review Letters 133, 261803 (2024)**.
- **Preprint:** arXiv:2405.20041, first submitted **30 May 2024**. Its title begins **“A simultaneous…”**; its latest listed revision is **7 February 2025**, which does not change the journal year to 2025.
- **Relevance:** principal experimental measurement underlying the secondary study; cite alongside the separate dataset DOI.
- **Primary evidence:** [ATLAS preprint and journal cross-reference](https://arxiv.org/abs/2405.20041); [White Rose official repository record for the published version](https://eprints.whiterose.ac.uk/id/eprint/222565/). APS direct retrieval was unavailable during this review.

### 8. ATLAS jet track functions

- **DOI:** [10.1016/j.physletb.2025.139680](https://doi.org/10.1016/j.physletb.2025.139680).
- **Publication:** ATLAS Collaboration. *Measurement of jet track functions in pp collisions at √s = 13 TeV with the ATLAS detector*. **Physics Letters B 868, 139680 (2025)**; journal issue September 2025.
- **Preprint:** arXiv:2502.02062, first submitted **4 February 2025**.
- **Relevance:** context for track-based jet observables and machine-learning unfolding. Track functions describe charged momentum fractions; they are not the four-cell mass–multiplicity statistic.
- **Primary evidence:** [publisher](https://www.sciencedirect.com/science/article/pii/S0370269325004411); [ATLAS preprint](https://arxiv.org/abs/2502.02062).

### 9. Event-generator review

- **DOI:** [10.1016/j.physrep.2011.03.005](https://doi.org/10.1016/j.physrep.2011.03.005).
- **Publication:** Andy Buckley et al. *General-purpose event generators for LHC physics*. **Physics Reports 504(5), 145–233 (2011)**; journal issue July 2011.
- **Preprint:** arXiv:1101.2599, first submitted **13 January 2011**.
- **Relevance:** background on showers, hadronization, underlying events, generator comparisons and tuning. It does not establish the validity of the study's provisional uncertainty model.
- **Primary evidence:** [publisher](https://www.sciencedirect.com/science/article/abs/pii/S0370157311000846); [author preprint](https://arxiv.org/abs/1101.2599).

### 10. Practical unfolding guide

- **DOI:** [10.1140/epjc/s10052-025-15265-9](https://doi.org/10.1140/epjc/s10052-025-15265-9).
- **Publication:** Florencia Canelli et al. *A practical guide to unbinned unfolding*. **The European Physical Journal C 86, 106 (2026)**; version of record **2 February 2026**.
- **Preprint:** arXiv:2507.09582, first submitted **13 July 2025**. The **“025” DOI component is not the journal publication year**.
- **Relevance:** directly relevant practical context for OmniFold, validation and reuse. This guidance is not evidence that the project's repeated-unfolding coverage or two-dimensional model has been validated.
- **Primary evidence:** [publisher](https://link.springer.com/article/10.1140/epjc/s10052-025-15265-9); [author preprint](https://arxiv.org/abs/2507.09582).

### 11. Iterative Bayesian unfolding

- **DOI:** [10.1016/0168-9002(95)00274-X](https://doi.org/10.1016/0168-9002(95)00274-X).
- **Publication:** G. D'Agostini. *A multidimensional unfolding method based on Bayes' theorem*. **Nuclear Instruments and Methods in Physics Research Section A: Accelerators, Spectrometers, Detectors and Associated Equipment 362(2–3), 487–498 (1995)**; publisher issue date **15 August 1995**.
- **Earlier report:** the official DESY record identifies **DESY-94-099**. An exact preprint date was **not independently verified**; do not derive one solely from the report number.
- **Relevance:** foundational unfolding background and historical comparator. The four-cell rebinning of released weights does not itself implement this unfolding algorithm.
- **Primary evidence:** [publisher](https://www.sciencedirect.com/science/article/abs/pii/016890029500274X); [DESY official record](https://bib-pubdb1.desy.de/record/392863).

### 12. Correlated events in unbinned inference

- **DOI:** [10.1140/epjc/s10052-025-14835-1](https://doi.org/10.1140/epjc/s10052-025-14835-1).
- **Publication:** Krish Desai, Owen Long and Benjamin Nachman. *Unbinned inference with correlated events*. **The European Physical Journal C 85, 1089 (2025)**; published **1 October 2025**.
- **Preprint:** exact identifier and first-submission date **unverified in this bounded audit**.
- **Relevance:** directly relevant caution about correlations induced by unfolding and downstream uncertainty estimates. It does not calibrate the four-cell study's own conditional standard errors or generator-compatibility significance.
- **Primary evidence:** [publisher](https://link.springer.com/article/10.1140/epjc/s10052-025-14835-1).

### 13. Quark/gluon tagging systematics

- **DOI:** [10.1007/JHEP07(2017)091](https://doi.org/10.1007/JHEP07(2017)091).
- **Publication:** Philippe Gras et al. *Systematics of quark/gluon tagging*. **Journal of High Energy Physics 2017(07), 091 (2017)**; published **18 July 2017**.
- **Preprint:** arXiv:1704.03878, first submitted **12 April 2017**.
- **Relevance:** context for jet-substructure modelling, shower and hadronization systematics. A mass–multiplicity four-cell contrast does not, by itself, identify quark/gluon composition.
- **Primary evidence:** [publisher](https://link.springer.com/article/10.1007/JHEP07(2017)091); [author preprint](https://arxiv.org/abs/1704.03878).

### 14. Jet-substructure review

- **DOI:** [10.1016/j.physrep.2019.11.001](https://doi.org/10.1016/j.physrep.2019.11.001).
- **Publication:** Andrew J. Larkoski, Ian Moult and Benjamin Nachman. *Jet substructure at the Large Hadron Collider: A review of recent advances in theory and machine learning*. **Physics Reports 841, 1–63 (2020)**; journal issue **27 January 2020**.
- **Preprint:** arXiv:1709.04464, first submitted **13 September 2017**, revised **24 April 2019**. The journal year is 2020; neither the 2017 preprint year nor the 2019 DOI suffix substitutes for it.
- **Relevance:** general theoretical and machine-learning context for jet mass and substructure observables.
- **Primary evidence:** [publisher](https://www.sciencedirect.com/science/article/abs/pii/S0370157319303643); [author preprint](https://arxiv.org/abs/1709.04464).

## Concrete reconciliation points

| Record | Bibliographic treatment to apply when the selected manuscript is recovered |
|---|---|
| 1 | Journal year 2020; preprint year 2019. |
| 2 | Use **Publishing…**, JINST **2022**, when citing the journal DOI; **Presenting…**, **2021**, identifies the preprint title and year. |
| 5 and 7 | Keep the **2024 version-v1 dataset** and the **2024 PRL measurement** as distinct references. |
| 6 | Journal year **2024**, not the 2023 first-preprint year. |
| 7 | Use the published title without the preprint's initial **A**; journal year **2024**, despite the 2025 arXiv revision. |
| 10 | Journal year **2026**, volume **86**, article **106**; first preprint **2025**. |
| 14 | Journal year **2020**, volume **841**, pages **1–63**; first preprint **2017**, revision **2019**. |

These are verified metadata distinctions, **not confirmed errors in the unavailable DOCX**. The seed file contains only DOI strings and provenance comments, so there is no evidenced need to replace a DOI. Source access included publisher search records where a direct page returned a timeout or access error; official author repositories supplied the complementary identity and version details. No books, full datasets or external code were downloaded or executed.

## Remaining work and scientific boundary

Recovery of the exact selected DOCX is required before matching these entries to its bibliography and cited sentences. Full reference-manager import, duplicate reconciliation, exact claim support, and the v0.3/v0.6 provenance conflict remain open. Unverified preprint fields above should remain blank unless a later bounded check supplies an original record.

This metadata review does not change the project's descriptive scope, validate its provisional DD/Sherpa source model, establish repeated-unfolding coverage, or lift its existing restriction on calibrated generator-compatibility significance. No Git, Drive or Library mutation, manuscript edit or publication was performed.
