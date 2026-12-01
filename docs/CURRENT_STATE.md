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
  "objective": "Continue the source-to-claim author-manuscript review; prepare final KTI presentation only after the manuscript and actual brief are ready.",
  "selected_manuscript": {
    "filename": "ATLAS_Four_Cell_Science_Checked_Formatted_Equations.docx",
    "sha256": "e4d3e49b19e0c683bff7340769d4c646f2c1b13791551a941308aeb0182f8e62",
    "repository_path": null,
    "availability": "missing",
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
    "id": "W4-DOCX",
    "title": "Recover and verify the selected author DOCX (issue 8), then audit its paragraphs, citations, equations, tables and figures against the completed evidence map (issue 9)",
    "issue_url": "https://github.com/DoorBlox/atlas-omnifold-research/issues/8"
  },
  "blockers": [
    {
      "id": "SOURCE-DOCX",
      "source_id": "manuscript-current",
      "why": "Only historical filename/hash are available; actual selected DOCX bytes have not been recovered.",
      "unblock": "Author attaches the exact selected DOCX or supplies an independently authorized accessible file."
    },
    {
      "id": "PRESENTATION-REQUIREMENTS",
      "source_id": "school-requirements",
      "why": "Final presentation duration, audience/language, rubric and current template are not established by available evidence.",
      "unblock": "Obtain the actual presentation instructions before final deck production; evidence review and outline preparation can proceed."
    }
  ],
  "open_issues": [
    {
      "url": "https://github.com/DoorBlox/atlas-omnifold-research/issues/8",
      "role": "Missing selected DOCX and its authorized public snapshot",
      "status": "open"
    },
    {
      "url": "https://github.com/DoorBlox/atlas-omnifold-research/issues/9",
      "role": "Evidence, scientific/editorial and source-to-claim review",
      "status": "open"
    },
    {
      "url": "https://github.com/DoorBlox/atlas-omnifold-research/issues/10",
      "role": "Final presentation after review and actual presentation requirements",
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
  }
}
```
<!-- project-workflow-state:end -->

## Interpretation and authority

`ready` describes the resumable workflow checkpoint. The actual manuscript, external decisions and final presentation remain unfinished as recorded below.

The selected manuscript is `ATLAS_Four_Cell_Science_Checked_Formatted_Equations.docx`, expected SHA-256 `e4d3e49b19e0c683bff7340769d4c646f2c1b13791551a941308aeb0182f8e62`. This identity is historical; the actual selected DOCX bytes have not been recovered in this session. The owner authorized its public GitHub placement on 2 December 2026, recorded in [AUTHORIZATIONS](AUTHORIZATIONS.md), but no upload has occurred. The older accessible Google Doc and assistant v0.6 are historical alternatives, not substitutes.

The study remains a descriptive secondary analysis of the 2024 ATLAS OmniFold release. Selection `pT_trackj1 > 5 GeV`, mass boundary `10.594606399536133 GeV`, multiplicity boundary `11`, cell order LL/LH/HL/HH (mass first). Real unfolded data use the paired/shared-event nominal-generator comparator; pseudodata use independent known-target truth. The numerical authority is [the frozen release](../results/four-cell-v1/manifest.json), then source moments and checked code; the selected author DOCX controls authorial wording. Software checks do not validate physical coverage, source correlations, school approval or journal acceptance.

The whole KTI remains open to evidence-based review. [Issue 9](https://github.com/DoorBlox/atlas-omnifold-research/issues/9) is the consolidated review task; manuscript-dependent parts wait on [issue 8](https://github.com/DoorBlox/atlas-omnifold-research/issues/8). [Issue 10](https://github.com/DoorBlox/atlas-omnifold-research/issues/10) follows review and actual presentation requirements. Private school sources are intentionally excluded from this public checkpoint. Their inspection/access limitations are recorded in [SOURCES.json](SOURCES.json).

Read [KNOWLEDGE_INDEX](KNOWLEDGE_INDEX.md), [the research plan](../plans/RESEARCH_PLAN.md), [open questions](OPEN_QUESTIONS.md), and [the migration receipt](migrations/2026-12-02/RECEIPT.md) selectively. Check live main, PR head and CI before writing; the recorded discovery/candidate revisions are evidence anchors, not promises that remote state is unchanged.
