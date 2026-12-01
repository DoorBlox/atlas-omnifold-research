# Current research and workflow checkpoint

This is the **single authoritative current checkpoint**. Edit the structured record here, then regenerate [the root handoff](../CHATGPT_HANDOFF.md) with `python scripts/project_workflow.py handoff --write`. Plans, issues, domain reports and dated receipts supply detail; they are not competing current checkpoints.

<!-- project-workflow-state:start -->
```json
{
  "schema_version": 1,
  "repository": {
    "full_name": "DoorBlox/atlas-omnifold-research",
    "default_branch": "main",
    "visibility": "public"
  },
  "timezone": "Asia/Jakarta",
  "updated_at": "2026-12-02",
  "kit": {
    "repository": "DoorBlox/workflow-template",
    "revision": "c7d01e095dd14d7a2026781baa33ff87ffc386a5",
    "route": "preserve-and-adapt"
  },
  "phase": "ready",
  "migration": {
    "status": "complete",
    "blueprint": "plans/WORKFLOW_MIGRATION_2026-12-02.md",
    "preservation": "docs/migrations/2026-12-02/PRESERVATION.md",
    "receipt": "docs/migrations/2026-12-02/RECEIPT.md",
    "recovery_receipt": "docs/migrations/2026-12-02/RECOVERY_TEST.md",
    "base_revision": "315d25e4b3aa33377bfadd47209fbab327c804a3",
    "candidate_revision": "de5acfe9992bbb35330a62e34a50e0b42cabaa33"
  },
  "purpose": "Independent descriptive four-cell secondary analysis of the 2024 ATLAS OmniFold Z+jets event-weight release.",
  "objective": "Guide the author through a complete personal rewrite of the reference manuscript, paragraph by paragraph, explaining and checking the scientific meaning; retain the prepared slides and learning package for rehearsal.",
  "selected_manuscript": {
    "filename": "ATLAS_Four_Cell_Science_Checked_Formatted_Equations.docx",
    "sha256": "e4d3e49b19e0c683bff7340769d4c646f2c1b13791551a941308aeb0182f8e62",
    "repository_path": "manuscripts/current/ATLAS_Four_Cell_Science_Checked_Formatted_Equations.docx",
    "availability": "available",
    "source_id": "manuscript-current",
    "publication_authorization": "AUTH-2026-12-02-MANUSCRIPT"
  },
  "scientific_gates": {
    "G5": "PROVISIONAL",
    "G8": "UNVERIFIED",
    "G11": "ONE_KNOWN_TARGET_CASE",
    "G12": "UNVERIFIED",
    "G15": "NO-GO"
  },
  "next_action": {
    "id": "W8-AUTHOR-REWRITE",
    "title": "Explain the reference title and abstract, then check the author’s own wording before proceeding through the manuscript in order",
    "issue_url": "https://github.com/DoorBlox/atlas-omnifold-research/issues/9"
  },
  "blockers": [
    {
      "id": "AUTHOR-REWRITE",
      "source_id": "manuscript-assessment-draft",
      "why": "The author explicitly says the assistant-generated assessment manuscript will not be the submitted version. It is a reference for a complete personal paraphrase, with guided explanations.",
      "unblock": "Work through the text in order; receive and check the author’s rewritten paragraphs, then identify the actual new manuscript by its bytes and record any real acceptance or adviser decision."
    },
    {
      "id": "AUTHOR-DECLARATIONS",
      "source_id": "manuscript-current",
      "why": "Affiliation, contributions, funding/conflicts and applicable AI-assistance or submission declarations require author/adviser facts and approval.",
      "unblock": "Provide or confirm those facts against the actual school or venue policy; do not invent them."
    },
    {
      "id": "PRESENTATION-REQUIREMENTS",
      "source_id": "presentation-template",
      "why": "The applicable assessment notice, class context, 3 December presentation date and spoken English preference are now established. Actual talk/Q&A duration, hard slide cap and submission mechanics remain unknown.",
      "unblock": "Prepare a modular core and backup slides now; adapt the timed route once the school confirms the allocation and submission steps."
    }
  ],
  "open_issues": [
    {
      "url": "https://github.com/DoorBlox/atlas-omnifold-research/issues/8",
      "role": "Exact selected original recovered, published in PR13 and remote bytes verified at 8d1d75db1260636d211ed8fe59c68cac8fd8cbe8",
      "status": "closed"
    },
    {
      "url": "https://github.com/DoorBlox/atlas-omnifold-research/issues/9",
      "role": "Reference draft verified; author will rewrite the entire manuscript with guided explanations; truthful declarations and actual author/adviser decisions remain",
      "status": "open"
    },
    {
      "url": "https://github.com/DoorBlox/atlas-omnifold-research/issues/10",
      "role": "Existing 21-slide deck recovered and checked with notes; retain for rehearsal and reconcile with the author’s future rewritten manuscript",
      "status": "open"
    },
    {
      "url": "https://github.com/DoorBlox/atlas-omnifold-research/issues/2",
      "role": "Deferred formal-inference questions; no calibrated significance",
      "status": "open"
    },
    {
      "url": "https://github.com/DoorBlox/atlas-omnifold-research/issues/1",
      "role": "Retained execution log used by existing Actions; not an active project checkpoint",
      "status": "open"
    }
  ],
  "evidence": [
    {
      "label": "Frozen numerical release",
      "path": "results/four-cell-v1/manifest.json"
    },
    {
      "label": "Semantic preservation map",
      "path": "docs/migrations/2026-12-02/PRESERVATION.md"
    },
    {
      "label": "Research review and remaining work",
      "path": "docs/KTI_REVIEW_2026-12-02.md"
    },
    {
      "label": "Presentation readiness",
      "path": "docs/PRESENTATION_READINESS.md"
    },
    {
      "label": "Detailed scientific and reproducibility review",
      "path": "docs/reviews/2026-12-02/SCIENTIFIC_REVIEW.md"
    },
    {
      "label": "Released claim/evidence map",
      "path": "docs/reviews/2026-12-02/CLAIM_EVIDENCE_MAP.md"
    },
    {
      "label": "Primary metadata audit of all 14 DOI seeds",
      "path": "docs/reviews/2026-12-02/BIBLIOGRAPHY_METADATA_AUDIT.md"
    },
    {
      "label": "Actual selected-manuscript review and custody checkpoint",
      "path": "docs/reviews/2026-12-02-manuscript/README.md"
    },
    {
      "label": "Actual manuscript scientific audit",
      "path": "docs/reviews/2026-12-02-manuscript/SCIENTIFIC_AUDIT.md"
    },
    {
      "label": "Actual manuscript citation audit",
      "path": "docs/reviews/2026-12-02-manuscript/CITATION_AUDIT.md"
    },
    {
      "label": "Manuscript revision edit ledger",
      "path": "docs/reviews/2026-12-02-manuscript/EDIT_LEDGER.md"
    },
    {
      "label": "Manuscript verification evidence",
      "path": "docs/reviews/2026-12-02-manuscript/verification.json"
    },
    {
      "label": "Current source and presentation-template readiness",
      "path": "docs/reviews/2026-12-02-manuscript/SOURCE_READINESS.md"
    },
    {
      "label": "Independent published manuscript recovery",
      "path": "docs/reviews/2026-12-02-manuscript/PUBLISHED_RECOVERY.md"
    },
    {
      "label": "Deadline assessment plan and scope",
      "path": "docs/finish/2026-12-02/ASSESSMENT_PLAN.md"
    },
    {
      "label": "Current proposal snapshot",
      "path": "docs/finish/2026-12-02/PROPOSAL_SNAPSHOT.md"
    },
    {
      "label": "Completed descriptive assessment manuscript and checks",
      "path": "docs/finish/2026-12-02/MANUSCRIPT_FINISH_SUMMARY.md"
    },
    {
      "label": "Tiered study guide",
      "path": "docs/finish/2026-12-02/STUDY_GUIDE.md"
    },
    {
      "label": "Documented decisions alternatives and gaps",
      "path": "docs/finish/2026-12-02/DECISION_MAP.md"
    },
    {
      "label": "Thirty eight oral defense practice questions",
      "path": "docs/finish/2026-12-02/DEFENSE_QUESTIONS.md"
    },
    {
      "label": "Completed presentation content and rehearsal routes",
      "path": "docs/finish/2026-12-02/SLIDES_READINESS.md"
    },
    {
      "label": "Native presentation verification",
      "path": "docs/finish/2026-12-02/SLIDES_VERIFICATION.json"
    },
    {
      "label": "Complete assessment package entry point",
      "path": "docs/finish/2026-12-02/README.md"
    },
    {
      "label": "Recovery of the saved finish branch and author rewriting decision",
      "path": "docs/finish/2026-12-02/RECOVERY_RECEIPT.md"
    },
    {
      "label": "Fresh manuscript byte numerical and visual verification",
      "path": "docs/finish/2026-12-02/RECOVERY_MANUSCRIPT_VERIFY.json"
    },
    {
      "label": "Fresh native presentation recovery and verification",
      "path": "docs/finish/2026-12-02/RECOVERY_SLIDES_VERIFY.json"
    },
    {
      "label": "Integrated learning and defence handbook",
      "path": "docs/finish/2026-12-02/LEARNING_HANDBOOK.md"
    }
  ],
  "ownership": [],
  "links": {
    "knowledge_index": "docs/KNOWLEDGE_INDEX.md",
    "authorizations": "docs/AUTHORIZATIONS.md",
    "sources": "docs/SOURCES.json",
    "plan": "plans/RESEARCH_PLAN.md",
    "issues": "docs/ISSUE_REGISTER.md",
    "capabilities": "docs/migrations/2026-12-02/CAPABILITIES.json"
  },
  "reviewed_revision": {
    "source_id": "manuscript-review-candidate",
    "repository_path": "manuscripts/revisions/2026-12-02/ATLAS_Four_Cell_Reviewed_2026-12-02.docx",
    "sha256": "07ed04929173747a10b86015fa1a303238a76cecf29cfe0c54d43cbb643664a6",
    "status": "published_review_candidate_not_author_accepted",
    "parent_sha256": "e4d3e49b19e0c683bff7340769d4c646f2c1b13791551a941308aeb0182f8e62",
    "evidence": "docs/reviews/2026-12-02-manuscript/README.md",
    "verification": "docs/reviews/2026-12-02-manuscript/verification.json",
    "bytes": 555652,
    "qa_status": "render_review_pass_13_pages",
    "rendered_pages": 13,
    "published_revision": "8d1d75db1260636d211ed8fe59c68cac8fd8cbe8"
  },
  "review_publication": {
    "revision": "8d1d75db1260636d211ed8fe59c68cac8fd8cbe8",
    "tree": "7d32a8bd8516431cd1dbbac7f221211969e60591",
    "pull_request": "https://github.com/DoorBlox/atlas-omnifold-research/pull/13",
    "original_and_candidate_remote_hashes_verified": true,
    "issue_8": "closed",
    "evidence": "docs/reviews/2026-12-02-manuscript/verification.json",
    "merge_status": "Read live PR/main; this record attests the reviewed candidate, not a future merge"
  },
  "finish_authorization": "AUTH-2026-12-02-FINISH",
  "assessment": {
    "date": "2026-12-03",
    "timezone": "Asia/Jakarta",
    "brief_status": "owner_supplied_applicable_notice_read",
    "scope": "introduction_through_results_article_writing_started",
    "spoken_language": "English",
    "timing": "unknown",
    "source_id": "school-assessment-notice",
    "plan": "docs/finish/2026-12-02/ASSESSMENT_PLAN.md"
  },
  "assessment_manuscript": {
    "source_id": "manuscript-assessment-draft",
    "repository_path": "manuscripts/revisions/2026-12-02-finish/ATLAS_Four_Cell_KTI_Assessment_Draft_2026-12-02.docx",
    "sha256": "9f244dc0e5f23501d882e00be826d6cecc912e6415bfe4de50afe8b71aee91a9",
    "bytes": 555866,
    "parent_sha256": "07ed04929173747a10b86015fa1a303238a76cecf29cfe0c54d43cbb643664a6",
    "status": "reference_draft_for_author_paraphrase_not_submission",
    "rendered_pages": 13,
    "evidence": "docs/finish/2026-12-02/MANUSCRIPT_FINISH_SUMMARY.md",
    "qa_status": "all_13_pages_visually_checked",
    "published_revision": "ec2a216d0aa029543ceec633a99f6195cc254d3d",
    "fresh_recovery_verification": "docs/finish/2026-12-02/RECOVERY_MANUSCRIPT_VERIFY.json"
  },
  "learning_materials": {
    "study_guide": "docs/finish/2026-12-02/STUDY_GUIDE.md",
    "decision_map": "docs/finish/2026-12-02/DECISION_MAP.md",
    "practice_questions": "docs/finish/2026-12-02/DEFENSE_QUESTIONS.md",
    "status": "prepared_reviewed_not_evidence_of_personal_mastery",
    "integrated_handbook": "docs/finish/2026-12-02/LEARNING_HANDBOOK.md",
    "supplement": "docs/finish/2026-12-02/LEARNING_WALKTHROUGHS.md",
    "practice_question_count": 44,
    "handbook_docx": "docs/finish/2026-12-02/ATLAS_Defence_and_Learning_Guide.docx",
    "handbook_sha256": "ab35623d341f2aee93de18fa6b3c44e40515371782d9708e628be96e09a2a29c",
    "handbook_qa": "docs/finish/2026-12-02/LEARNING_HANDBOOK_QA.json"
  },
  "presentation": {
    "source_id": "presentation-working-deck",
    "status": "private_native_copy_created_rendered_and_verified",
    "slide_count": 21,
    "main_content_slides": 14,
    "reference_slides": 2,
    "question_slides": 1,
    "technical_backup_slides": 4,
    "english_speaker_notes": 21,
    "visible_min_font_pt": 18,
    "public_content": "docs/presentations/2026-12-03/SLIDE_CONTENT.json",
    "public_notes": "docs/presentations/2026-12-03/SPEAKER_NOTES.md",
    "verification": "docs/finish/2026-12-02/SLIDES_VERIFICATION.json",
    "private_route": "Existing deck recovered from the owner-authorized folder and exact link returned privately in the current conversation. Do not publish the Google file/folder/account identifiers. Reuse the existing deck.",
    "fresh_recovery_verification": "docs/finish/2026-12-02/RECOVERY_SLIDES_VERIFY.json"
  },
  "finish_recovery": {
    "observed_main_at_start": "c7cf3b5acb8a981cf0a06bebb34d6b3c39081fce",
    "owner_identified_branch": "kti/finish-20261202",
    "recovered_revision": "ec2a216d0aa029543ceec633a99f6195cc254d3d",
    "ahead_of_starting_main": 1,
    "existing_manuscript_and_native_deck_reused": true,
    "manuscript_or_frozen_results_modified": false,
    "author_submission_choice": "Personal rewrite; generated assessment draft is reference only",
    "publication": "Inspect live branch/PR/main for the containing revision and exact-head CI; recovery is not human scientific approval"
  }
}
```
<!-- project-workflow-state:end -->

## Interpretation and authority

`ready` describes a resumable workflow checkpoint. The selected original is now available at [manuscripts/current/ATLAS_Four_Cell_Science_Checked_Formatted_Equations.docx](../manuscripts/current/ATLAS_Four_Cell_Science_Checked_Formatted_Equations.docx); the separately identified reviewed candidate does not replace it without author acceptance.

The owner attached the selected DOCX on 2 December 2026 with an upload suffix `(1)`. Its actual SHA-256 matches the historical expected `e4d3e49b19e0c683bff7340769d4c646f2c1b13791551a941308aeb0182f8e62` exactly. The preserved original is 550,867 bytes, with 112 top-level paragraphs, three tables, four embedded figures, 14 references and one native OMML equation; other equations are editable formatted Word text. The [actual-file review](reviews/2026-12-02-manuscript/README.md) and [verification record](reviews/2026-12-02-manuscript/verification.json) distinguish local preparation, checks and remote publication evidence. The earlier migration receipt correctly records the file as missing at that earlier checkpoint; it is historical evidence, not the present custody state.

The revision at `manuscripts/revisions/2026-12-02/ATLAS_Four_Cell_Reviewed_2026-12-02.docx` is an evidence-supported review candidate, not an accepted replacement or journal-ready manuscript. Its SHA-256 is `07ed04929173747a10b86015fa1a303238a76cecf29cfe0c54d43cbb643664a6` (555,652 bytes), and all 13 rendered pages passed visual review. Detailed checks and actual publication evidence belong to the verification record and [artifact registry](ARTIFACT_REGISTRY.md). Preserve authorial wording, unchanged numerical tables, the native OMML equation and the source original. The selected-file authorization and its continuation scope are in [AUTHORIZATIONS](AUTHORIZATIONS.md).

The study remains a descriptive secondary analysis of the 2024 ATLAS OmniFold release. Selection `pT_trackj1 > 5 GeV`, mass boundary `10.594606399536133 GeV`, multiplicity boundary `11`, cell order LL/LH/HL/HH (mass first). Mass low uses `<` the boundary; multiplicity low uses `≤ 11`. Real unfolded data use the paired/shared-event nominal-generator comparator; pseudodata use independent known-target truth. Numerical authority remains [the frozen release](../results/four-cell-v1/manifest.json), source moments and checked code. The reviewed manuscript explicitly distinguishes the implemented NN covariance `/R` convention from ATLAS's median-weight estimator. No numerical release or scientific gate is changed by that clarification.

[Issue 8](https://github.com/DoorBlox/atlas-omnifold-research/issues/8) is closed after both original and candidate were read back from published revision `8d1d75db1260636d211ed8fe59c68cac8fd8cbe8` and their bytes/hashes verified. [Issue 9](https://github.com/DoorBlox/atlas-omnifold-research/issues/9) continues through candidate acceptance, declarations and applicable requirements. [Issue 10](https://github.com/DoorBlox/atlas-omnifold-research/issues/10) is now active: the later owner instruction explicitly requests manuscript and slide completion plus learning preparation, superseding the earlier sequencing deferral. Private school files and source extracts remain outside the public repository.

After the owner requested another access attempt, all three supplied folders became accessible, and the exact presentation template was fully inspected. Earlier 404/sign-in/empty-listing observations are historical access states, not current blockers. The template contains 14 pages in a 16:9 format with a research-presentation structure and design/citation guidance; it does not establish a mandatory 14-slide final deck or supply timing. The subsequently attached applicable assessment notice now establishes the scope, evaluation criteria and 3 December date; talk/Q&A timing and submission mechanics remain unconfirmed. See the [public-safe source readiness record](reviews/2026-12-02-manuscript/SOURCE_READINESS.md) and [presentation readiness](PRESENTATION_READINESS.md). No template bytes, private file identifiers or school-source extracts are published here.

The recovery bundle carries the exact selected original, public review records and the revision recipe. Its allowlist excludes the separately named candidate DOCX; retrieve that candidate from GitHub and verify its recorded hash. Read [KNOWLEDGE_INDEX](KNOWLEDGE_INDEX.md), [the research plan](../plans/RESEARCH_PLAN.md) and [open questions](OPEN_QUESTIONS.md) selectively. Recheck live main, issue/PR state and evidence before continuing. Do not repeat the completed migration.

## Assessment draft and learning continuation

The later owner request authorizes finishing the manuscript, English slides and explanation materials. The separately identified assessment draft is complete for the stated descriptive scope and has passed 13-page visual review. Its scientific numerical payloads remain unchanged. Read the [manuscript finishing record](finish/2026-12-02/MANUSCRIPT_FINISH_SUMMARY.md), [author facts checklist](finish/2026-12-02/MANUSCRIPT_AUTHOR_CHECKLIST.md), [study guide](finish/2026-12-02/STUDY_GUIDE.md), [decision map](finish/2026-12-02/DECISION_MAP.md) and [practice questions](finish/2026-12-02/DEFENSE_QUESTIONS.md). The latest explicit permission supersedes earlier slide-production deferral; it does not fabricate scientific or adviser acceptance.

## Author rewriting decision

The author has now explicitly chosen to rewrite the entire generated manuscript personally before submission and requests explanations of its meaning throughout. The generated assessment manuscript is therefore a reference draft, not the intended submission. Start with the exact title and abstract, explain each paragraph and its evidence, then check the author’s wording without changing numbers, definitions, citations or scientific limits. Preserve both earlier DOCX versions and record the future author-written version separately when it exists. The prepared presentation and learning materials remain useful; they do not establish acceptance or personal mastery.
