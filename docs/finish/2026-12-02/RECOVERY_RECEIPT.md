# Recovery of the completed assessment package

The owner identified the saved branch `kti/finish-20261202` after resuming from an older main-branch handoff. At the start of this recovery, live main was still `c7cf3b5acb8a981cf0a06bebb34d6b3c39081fce`. The saved finish branch was `ec2a216d0aa029543ceec633a99f6195cc254d3d`, exactly one commit ahead. The existing work was recovered rather than recreated.

## What was recovered and checked

- The selected original, reviewed parent and 13-page assessment draft match their registered SHA-256 identities. The assessment draft is `9f244dc0e5f23501d882e00be826d6cecc912e6415bfe4de50afe8b71aee91a9`, 555,866 bytes.
- All 56 manuscript table values, seven quoted variance shares and 13 frozen release hashes were checked again. All 13 newly rendered manuscript pages were inspected and their image hashes match the earlier finish receipt. No manuscript correction was needed. See [manuscript recovery evidence](RECOVERY_MANUSCRIPT_VERIFY.json).
- The existing private native presentation was found through the owner-authorized folder. All 21 slide titles and notes match the saved scientific plan. The eight cell percentages, signed marginal bars and conditional standard-error ranges match the frozen values. All 21 PDF pages were freshly inspected, and the PowerPoint export retains all notes. No deck mutation or duplicate was needed. See [presentation recovery evidence](RECOVERY_SLIDES_VERIFY.json).
- The 87 protected files under the scientific code, tests, data, results and workflows are byte-identical to the starting main checkpoint. Original/reviewed/assessment manuscript bytes and all numerical artifacts remain unchanged.
- A bounded public-content scan found no newly introduced private Google file/folder/account identifiers, source exports or credentials. Private presentation exports and source snapshots remain outside this repository.

## Useful follow-up

The existing study guide, decision map and 38-question bank were consolidated into a [learning handbook](LEARNING_HANDBOOK.md), with a [Word copy](ATLAS_Defence_and_Learning_Guide.docx). All 33 pages were visually checked; the document includes 10 editable equations and five verified internal navigation links. The [QA receipt](LEARNING_HANDBOOK_QA.json) records its identities and checks. A small [supplement](LEARNING_WALKTHROUGHS.md) supplies worked explanations, a glossary and six additional questions, for 44 in total. The additions distinguish illustrative arithmetic from real results and documented implementation from historical motivation. The original learning sources are retained.

The README's stale presentation-deferral sentence was reconciled with the later completion instruction. Three manuscript recovery links were pinned to the verified finish-branch commit so they work even before a merge. The canonical state and generated handoff now direct the next session to the actual author rewriting task.

Dependency-free workflow validation passes, including the frozen payload checks. The local pytest invocation could not start because pytest is absent in this runtime; no local test-suite pass is claimed by this recovery. Final remote CI and merge status must be read at the exact published head in the live pull request. A workflow check is not scientific calibration.

## Author instruction after recovery

The author explicitly states that the generated manuscript will not be submitted. They will paraphrase the full article from start to finish and want guidance on the meaning. The generated assessment file is therefore a reference draft. Tutoring should explain each paragraph's purpose, concepts, evidence, necessary qualifications and fixed scientific details, then review the author's own wording before proceeding. A future author-written manuscript must be identified separately when supplied; it does not exist merely because this task has been recorded.

The current presentation is a prepared working deck. It should be reconciled with the author's eventual rewritten manuscript and real feedback. Author/adviser acceptance, truthful personal statements, talk/Q&A timing and submission remain separate. No school document was overwritten, no submission was made and no personal reflection was invented.

## Scientific boundaries

G5 PROVISIONAL, G8 UNVERIFIED, G11 ONE_KNOWN_TARGET_CASE, G12 UNVERIFIED and G15 NO-GO remain unchanged. Real data retain the shared-event nominal-generator comparator; pseudodata retain independent known-target truth. The neural-network median-versus-conditional-divisor limitation remains explicit. This recovery did not rerun the experimental unfolding, acquire new raw data, change thresholds or produce calibrated significance.
