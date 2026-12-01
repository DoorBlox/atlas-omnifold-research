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
  "objective": "Review the separately identified manuscript revision with the author/adviser, resolve declarations and the actual KTI brief; keep final presentation production deferred.",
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
    "id": "W4-REVIEW",
    "title": "Review the separately identified manuscript candidate with the author/adviser; resolve declarations and the current KTI brief before final presentation work",
    "issue_url": "https://github.com/DoorBlox/atlas-omnifold-research/issues/9"
  },
  "blockers": [
    {
      "id": "MANUSCRIPT-ACCEPTANCE",
      "source_id": "manuscript-review-candidate",
      "why": "The selected original has been recovered and audited; the separately identified revision is not yet accepted by the author or adviser.",
      "unblock": "Author/adviser reviews the specific candidate and its edit ledger, then records any acceptance or requested changes."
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
      "why": "The exact presentation template is now accessible and fully inspected. It does not state the actual talk/Q&A allocation, hard final slide cap, assessment rubric, deadline or submission format; author/adviser acceptance is also still pending.",
      "unblock": "Confirm the missing timing and assessment/submission requirements when available. Use the inspected template for later planning, but keep final deck production deferred as requested."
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
      "role": "Actual-manuscript audit and reviewed candidate; author/adviser acceptance and declarations remain",
      "status": "open"
    },
    {
      "url": "https://github.com/DoorBlox/atlas-omnifold-research/issues/10",
      "role": "Final presentation explicitly deferred pending review and actual KTI requirements",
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
  }
}
```
<!-- project-workflow-state:end -->

## Interpretation and authority

`ready` describes a resumable workflow checkpoint. The selected original is now available at [manuscripts/current/ATLAS_Four_Cell_Science_Checked_Formatted_Equations.docx](../manuscripts/current/ATLAS_Four_Cell_Science_Checked_Formatted_Equations.docx); the separately identified reviewed candidate does not replace it without author acceptance.

The owner attached the selected DOCX on 2 December 2026 with an upload suffix `(1)`. Its actual SHA-256 matches the historical expected `e4d3e49b19e0c683bff7340769d4c646f2c1b13791551a941308aeb0182f8e62` exactly. The preserved original is 550,867 bytes, with 112 top-level paragraphs, three tables, four embedded figures, 14 references and one native OMML equation; other equations are editable formatted Word text. The [actual-file review](reviews/2026-12-02-manuscript/README.md) and [verification record](reviews/2026-12-02-manuscript/verification.json) distinguish local preparation, checks and remote publication evidence. The earlier migration receipt correctly records the file as missing at that earlier checkpoint; it is historical evidence, not the present custody state.

The revision at `manuscripts/revisions/2026-12-02/ATLAS_Four_Cell_Reviewed_2026-12-02.docx` is an evidence-supported review candidate, not an accepted replacement or journal-ready manuscript. Its SHA-256 is `07ed04929173747a10b86015fa1a303238a76cecf29cfe0c54d43cbb643664a6` (555,652 bytes), and all 13 rendered pages passed visual review. Detailed checks and actual publication evidence belong to the verification record and [artifact registry](ARTIFACT_REGISTRY.md). Preserve authorial wording, unchanged numerical tables, the native OMML equation and the source original. The selected-file authorization and its continuation scope are in [AUTHORIZATIONS](AUTHORIZATIONS.md).

The study remains a descriptive secondary analysis of the 2024 ATLAS OmniFold release. Selection `pT_trackj1 > 5 GeV`, mass boundary `10.594606399536133 GeV`, multiplicity boundary `11`, cell order LL/LH/HL/HH (mass first). Mass low uses `<` the boundary; multiplicity low uses `≤ 11`. Real unfolded data use the paired/shared-event nominal-generator comparator; pseudodata use independent known-target truth. Numerical authority remains [the frozen release](../results/four-cell-v1/manifest.json), source moments and checked code. The reviewed manuscript explicitly distinguishes the implemented NN covariance `/R` convention from ATLAS's median-weight estimator. No numerical release or scientific gate is changed by that clarification.

[Issue 8](https://github.com/DoorBlox/atlas-omnifold-research/issues/8) is closed after both original and candidate were read back from published revision `8d1d75db1260636d211ed8fe59c68cac8fd8cbe8` and their bytes/hashes verified. [Issue 9](https://github.com/DoorBlox/atlas-omnifold-research/issues/9) continues through candidate acceptance, declarations and applicable requirements. [Issue 10](https://github.com/DoorBlox/atlas-omnifold-research/issues/10) is explicitly deferred: the owner said not to make the presentation first. Private school files and source extracts remain outside the public repository.

After the owner requested another access attempt, all three supplied folders became accessible, and the exact presentation template was fully inspected. Earlier 404/sign-in/empty-listing observations are historical access states, not current blockers. The template contains 14 pages in a 16:9 format with a research-presentation structure and design/citation guidance; it does not establish a mandatory 14-slide final deck or supply the missing timing, rubric, deadline or submission instructions. See the [public-safe source readiness record](reviews/2026-12-02-manuscript/SOURCE_READINESS.md) and [presentation readiness](PRESENTATION_READINESS.md). No template bytes, private file identifiers or school-source extracts are published here.

The recovery bundle carries the exact selected original, public review records and the revision recipe. Its allowlist excludes the separately named candidate DOCX; retrieve that candidate from GitHub and verify its recorded hash. Read [KNOWLEDGE_INDEX](KNOWLEDGE_INDEX.md), [the research plan](../plans/RESEARCH_PLAN.md) and [open questions](OPEN_QUESTIONS.md) selectively. Recheck live main, issue/PR state and evidence before continuing. Do not repeat the completed migration.
