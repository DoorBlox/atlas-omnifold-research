# Binding research and writing decisions

**Checked 9 November 2026.** Historical exploratory decisions remain in [HANDOFF_HISTORY](HANDOFF_HISTORY.md). A new scientific or authorial decision must identify its owner, evidence, date and affected files.

| ID | Decision | Why / effect |
| --- | --- | --- |
| R-01 | Current KTI is a two-RQ descriptive secondary study | Full physical 2D source model and null calibration unavailable; formal generator inference deferred |
| R-02 | Use ATLAS 2024 PRL and 2024 Zenodo event-weight release | Correct source attribution; 2026 CERN Open Data set is distinct |
| R-03 | Fix four-cell selection and LL/LH/HL/HH order | Reproducible frozen projected fractions; three independent shape coordinates |
| R-04 | Real vs paired nominal generator; pseudo vs independent truth | Preserve the distinct finite-MC covariance and statistical relationships |
| R-05 | Four DD/Sherpa scenarios are conditional sensitivity | No validated physical coverage or calibrated generator test (G15 NO-GO) |
| R-06 | `results/four-cell-v1` is the canonical release | Stable naming, versioned hashes; historical date-name retained only in migration/history |
| W-01 | Author-selected science-checked equation-formatted DOCX is current | The user rewrote the manuscript and selected this file; previous v0.6 is historical |
| W-02 | One question per paragraph with minimal filler | Preserve authorial language and keep consequential limitations together |
| O-01 | One canonical CURRENT_STATE; generated root handoff plus plan/history | [2 December adaptation](#2-december-2026--workflow-and-source-custody) preserves continuity without competing checkpoints |
| O-02 | Private-by-default custody; selected manuscript has an explicit public exception | [2 December owner grant](AUTHORIZATIONS.md#auth-2026-12-02-manuscript) applies to the actual selected file only; a hash is not a backup |

All changes to these decisions require a dated reason, evidence, human authorization when needed and a verification consequence. [ARTIFACT_REGISTRY](ARTIFACT_REGISTRY.md) tracks exact Word versions.

## 2 December 2026 — workflow and source custody

- **Owner instruction:** migrate using the current Project Workflow kit, complete reversible work through verified publication/merge, preserve substantive evidence/protections and analyze the whole KTI before the final presentation. Source/scope: [AUTHORIZATIONS](AUTHORIZATIONS.md).
- **Implementation decision:** retain this repository’s effective canonical layout; store one structured current checkpoint in CURRENT_STATE and generate the handoff. Add equivalent source, preservation, capability and recovery checks; do not create competing .continuity state. [Adapter rationale](WORKFLOW_ADAPTER.md).
- **Owner authorization:** public placement of the actual selected manuscript is permitted. **Observation at the earlier migration checkpoint:** actual selected bytes were missing; older author school text could not substitute. The later recovery entry below records the newly supplied source. [Issue 8](https://github.com/DoorBlox/atlas-omnifold-research/issues/8).
- **Unresolved evidence:** DOI seed header/later-document lineage disagrees; keep identifiers and classify the conflict. Scientific gate states are unchanged by this workflow migration.

## 2 December 2026 — recovered manuscript continuation

- **Owner continuation:** review the actual selected manuscript, continue issues 8 and 9, publish verified checkpoints within the existing grants, and do not make the final presentation first. The selected-manuscript review-derivative scope is recorded in [AUTHORIZATIONS](AUTHORIZATIONS.md).
- **Observed identity:** the actual attachment exactly matches the historical selected SHA-256. Preserve it byte-for-byte at its registered path; the older v0.6 and Google Doc remain historical.
- **Revision decision:** use a separately named review candidate and an explicit edit ledger. It is not an accepted replacement; author/adviser acceptance remains unresolved.
- **Scientific decision:** retain all frozen numerical values and gates. Clarify exact helper attribution, threshold ties and the implemented NN covariance convention versus ATLAS median weights; correct only the derivative Figure 2 clipping.
- **Source/brief decision:** newly inspected folders and Pre-TOK material are private contextual sources, not proof of a final KTI template or audience/rubric. No deck is produced.
- **Publication boundary:** local preparation does not establish remote publication or merge. Read the review verification receipt and actual GitHub state for those facts.

- **Later source observation in the same continuation:** renewed authorized access succeeded for the three supplied folders and the exact template. The template was fully read; initial 404/sign-in/empty-listing states no longer block access. Its structure/design guidance does not fill unstated timing, rubric or submission requirements, and no final-deck authorization is inferred.
