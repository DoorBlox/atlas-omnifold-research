# Scientific and editorial issue register

**Scientific baseline:** 8 November 2026; **continuity/writing checked:** 9 November 2026. This file distinguishes **a problem resolved for a descriptive KTI** from **scientific validation still impossible with the frozen public inputs**. A work unit marked *done* is not permission to inflate a claim.

| ID | Concern | Disposition | Evidence and next action |
| --- | --- | --- | --- |
| SCI-01 | Historical four-variable C2ST generator compatibility ambition lacks full joint 2D null | **SCOPE RESOLVED**: no inferential claim in the present KTI; the earlier classifier project is archived | [status](RESEARCH_STATUS.md), [historic source audit](PHASE7_GO_EVIDENCE_REQUIREMENTS.md) |
| SCI-02 | Correct provenance and distinct comparison supports | **COMPUTATION VERIFIED**: real vs shared generator uses paired finite MC; pseudo vs independent truth includes independent target precision | [source code](../src/phase7_joint_reference.py), [fixed evidence](../results/README.md) |
| SCI-03 | Normalized four-cell covariance algebra | **NUMERICALLY VERIFIED**, not physical model validation: 4×4 rank three, sum-to-one null mode, R−1 and NN mean /R conventions | [tests](../tests/test_phase7_kti_bundle.py), [source audit](PHASE7_PRIMARY_SOURCE_COVARIANCE_AUDIT.md) |
| SCI-04 | DD/Sherpa 2D source-correlation prescription | **OPEN FOR FORMAL INFERENCE**: four predeclared *sensitivity* models suffice for the descriptive paper only | [protocol](PHASE7_CORRELATION_PROTOCOL_V2.md), [GO requirements](PHASE7_GO_EVIDENCE_REQUIREMENTS.md) |
| SCI-05 | Physical frequentist coverage and generator p-value | **BLOCKED**: a single pseudodata target and model-conditional toys cannot establish repeated-unfolding calibration | [requirements](PHASE7_GO_EVIDENCE_REQUIREMENTS.md). G8/G15 not passed |
| SCI-06 | Manuscript assumes a log-odds difference means strong standalone association shift | **SOURCE-COMPUTED AND DOCUMENTED**: D/path counterfactual added to v0.3 and automated in `src/joint_association_audit.py`; independent scientific review remains pending | [exact supplementary algebra](JOINT_ASSOCIATION_AUDIT.md) |
| SCI-07 | Novelty for a specialist HEP journal | **NOT ESTABLISHED**; limited, defensible novelty is reproducible, transparent reuse and sensitivity case study | [bibliography and novelty audit](KTI_BIBLIOGRAPHY_AND_NOVELTY_AUDIT_2026_11_08.md) |
| ED-01 | Citation/reference consistency | **PENDING**: bibliography DOI checks were partial; Zotero library and every in-text/reference bidirectional match still require audit | [manuscript review](MANUSCRIPT_REVIEW.md) |
| ED-02 | Complete school/journal template, author identity and AI disclosure | **PENDING HUMAN SIGNOFF**; school/adviser/venue policies have not been confirmed | [writing/integrity review](MANUSCRIPT_REVIEW.md) |
| ED-03 | Manuscript language, paragraph purpose and version identity | **AUTHOR REVISION SELECTED**: user-rewritten prose received localized science checks and Word equation formatting; exact file/hash registered. Older v0.6 language metrics are historical. Adviser/venue review pending | [manuscript review](MANUSCRIPT_REVIEW.md), [artifact registry](ARTIFACT_REGISTRY.md) |
| OPS-01 | Misleading date-based release name | **RESOLVED BY MIGRATION**: canonical result path, generator, tests and workflow use `four-cell-v1`; manifest updated for renamed reporting labels | [migration record](RELEASE_MIGRATION.md) |
| OPS-02 | Append-only 60-kB handoff and duplicate blueprints | **DOCUMENTATION PRESERVED / ADAPTER MIGRATION**: one structured current state, generated short handoff, indexed evidence and recovery checks; original history preserved | [adapter](WORKFLOW_ADAPTER.md), [migration receipt](migrations/2026-12-02/RECEIPT.md) |
| OPS-03 | Selected manuscript source recovery | **PUBLICATION AUTHORIZED / BYTES MISSING**: actual selected DOCX required; historical filename/hash or older Google Doc cannot substitute | [issue 8](https://github.com/DoorBlox/atlas-omnifold-research/issues/8), [artifact registry](ARTIFACT_REGISTRY.md) |
| ED-04 | Full current KTI evidence and source-to-claim review | **OPEN / READY IN PART**: public evidence review proceeds; exact manuscript-dependent audit awaits source | [issue 9](https://github.com/DoorBlox/atlas-omnifold-research/issues/9), [review](KTI_REVIEW_2026-12-02.md) |
| ED-05 | Final presentation and figure derivatives | **PREPARATION ONLY**: review and actual requirements precede final deck; correct overlap/G12 wording in new derivatives, preserve frozen v1 | [issue 10](https://github.com/DoorBlox/atlas-omnifold-research/issues/10), [readiness](PRESENTATION_READINESS.md) |

### Epistemic rule

Do **not** close SCI-04 or SCI-05 by choosing the most favorable of four models, setting a broad uncertainty range, assuming independent pseudo trials from bootstrap replicas, or extrapolating a 1D ATLAS helper to an official 2D covariance. The available evidence does not permit this. A valid descriptive paper can still be completed with explicit limitation statements.

For any issue reopened or resolved later, record the **exact source file, change in claim, test result and reviewer approval**, and update [RESEARCH_STATUS.md](RESEARCH_STATUS.md). Never backfill a scientific “PASS” from a software build badge.
