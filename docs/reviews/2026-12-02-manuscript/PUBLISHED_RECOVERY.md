# Independent recovery of the published manuscript checkpoint

## Finding and scope

**PASS, with the publication and source-access limitations below.** A fresh checkout of the published PR #13 candidate recovered the project's current author manuscript, separate proposed revision, scientific boundaries, authority, remaining work and source limitations without needing prior conversation content. Workflow validation, recovery bundle creation/checking and validation of the extracted Git-free bundle passed. This is an independent assistant recovery and integrity check, not independent human scientific peer review or author/adviser acceptance.

- Repository: [DoorBlox/atlas-omnifold-research](https://github.com/DoorBlox/atlas-omnifold-research).
- Exact tested commit: `8d1d75db1260636d211ed8fe59c68cac8fd8cbe8`.
- Exact tree: `7d32a8bd8516431cd1dbbac7f221211969e60591`.
- Live-ref observation: 2026-12-01 19:05:55 UTC (2026-12-02 02:05:55 Asia/Jakarta).
- At that observation, `refs/pull/13/head` was the tested commit and `refs/heads/main` was `b7551bfae7e2c17b87a78bd1ece25007f3a58618`.
- The tested worktree was clean before and after checking. No tracked file was edited, no commit/push/issue mutation was performed, and no scientific test suite or experimental unfolding was rerun. Outputs were written outside the checkout.

This report attests to this exact published candidate. A subsequent receipt commit, merge commit, changed `main`, or live CI result is outside this attestation unless separately identified and checked.

## Recovery inputs

The recovery path was followed at the same exact revision: [AGENTS.md](https://github.com/DoorBlox/atlas-omnifold-research/blob/8d1d75db1260636d211ed8fe59c68cac8fd8cbe8/AGENTS.md), [CHATGPT_HANDOFF.md](https://github.com/DoorBlox/atlas-omnifold-research/blob/8d1d75db1260636d211ed8fe59c68cac8fd8cbe8/CHATGPT_HANDOFF.md), [CURRENT_STATE.md](https://github.com/DoorBlox/atlas-omnifold-research/blob/8d1d75db1260636d211ed8fe59c68cac8fd8cbe8/docs/CURRENT_STATE.md), [KNOWLEDGE_INDEX.md](https://github.com/DoorBlox/atlas-omnifold-research/blob/8d1d75db1260636d211ed8fe59c68cac8fd8cbe8/docs/KNOWLEDGE_INDEX.md), [AUTHORIZATIONS.md](https://github.com/DoorBlox/atlas-omnifold-research/blob/8d1d75db1260636d211ed8fe59c68cac8fd8cbe8/docs/AUTHORIZATIONS.md) and [SOURCES.json](https://github.com/DoorBlox/atlas-omnifold-research/blob/8d1d75db1260636d211ed8fe59c68cac8fd8cbe8/docs/SOURCES.json).

Relevant linked evidence was then read: the artifact registry and manuscript custody README; the manuscript review README, scientific audit, citation audit, edit ledger, verification JSON and source-readiness report; the frozen release manifest; and the workflow adapter and its validation/bundle implementation. Artifact identities were derived from these repository records, then tested against fetched Git blobs and checkout bytes. The verification did not substitute another workspace checkout, earlier draft, private school document or a previous chat for the selected source.

## Independently verified manuscript identities

| Role | Registered repository path | SHA-256 | Bytes | Git blob |
| --- | --- | --- | ---: | --- |
| Selected author original | `manuscripts/current/ATLAS_Four_Cell_Science_Checked_Formatted_Equations.docx` | `e4d3e49b19e0c683bff7340769d4c646f2c1b13791551a941308aeb0182f8e62` | 550867 | `c0bcf6951ec5370325a802ebf632f72f06ca8b21` |
| Separate review candidate | `manuscripts/revisions/2026-12-02/ATLAS_Four_Cell_Reviewed_2026-12-02.docx` | `07ed04929173747a10b86015fa1a303238a76cecf29cfe0c54d43cbb643664a6` | 555652 | `181c111a5916a73bfaf5c9d41b372da03b44ae36` |

For each file, SHA-256 and size were computed from the fetched checkout, and the checkout bytes were compared with `git show <tested-commit>:<registered-path>`. Both matched. These observations independently establish remote recovery of the exact two public artifacts at the tested commit. The original remains the selected authorial baseline; the candidate remains unaccepted by the author/adviser.

The original contains 112 direct body paragraphs; the candidate contains 113. Both contain three tables, four embedded PNGs and one native OMML equation. Independent XML/ZIP comparison found:

- All three table XML structures unchanged.
- The native OMML object unchanged.
- Three of the four embedded image payloads unchanged; only `word/media/image2.png` changed.
- The final 14 reference-paragraph texts unchanged.
- Only `docProps/core.xml`, `word/_rels/document.xml.rels`, `word/document.xml` and `word/media/image2.png` differ among DOCX package members.

This independently corroborates the bounded structural-preservation record. It does not re-certify the recorded 13-page visual QA: the render PDF and page images are explicitly local QA artifacts and were not published in this checkpoint. The review candidate's body does explicitly retain the median-weight versus implemented covariance `/R` caveat, the lack of a significance test for ΔD, the single-known-target/repeated-coverage distinction, and historical wording for the 107/116-test records. The [edit ledger](https://github.com/DoorBlox/atlas-omnifold-research/blob/8d1d75db1260636d211ed8fe59c68cac8fd8cbe8/docs/reviews/2026-12-02-manuscript/EDIT_LEDGER.md) and [verification receipt](https://github.com/DoorBlox/atlas-omnifold-research/blob/8d1d75db1260636d211ed8fe59c68cac8fd8cbe8/docs/reviews/2026-12-02-manuscript/verification.json) are the dated record of the larger editing and rendering work.

## Scientific contract recovered

The project is a descriptive secondary analysis of the 2024 ATLAS OmniFold Z+jets paper and its distinct 2024 Zenodo event-weight release. The fixed selection is `pT_trackj1 > 5 GeV`; the mass boundary is `10.594606399536133 GeV`; the charged-constituent multiplicity boundary is `11`. Cell order is LL, LH, HL, HH with mass first. Low mass uses `<` the mass boundary; low multiplicity uses `≤ 11`.

Real unfolded data compare with the nominal generator on shared event support, requiring the paired covariance treatment. Unfolded pseudodata compare with independent known-target truth. The covariance scenarios are conditional sensitivity calculations. They do not establish physical source correlations, the sampling variance of the released median-weight estimator, repeated experimental coverage, a calibrated generator compatibility result or a four-dimensional test.

The unchanged gates are **G5 PROVISIONAL; G8 UNVERIFIED; G11 ONE_KNOWN_TARGET_CASE; G12 UNVERIFIED; G15 NO-GO**. Passing workflow/software checks and manuscript wording changes do not promote these gates.

All 13 frozen release payload hashes were independently recomputed and matched their manifest. The manifest SHA-256 is `3fb4a62502be28a12f3b08d58799b02185f562d29a8769577cd99d76b37389e3`. The v2 moments file independently matches its manifest-pinned SHA-256 `a6cd9e96d7bb105948735043959f2360f3213944d5f8ead64f422dc8cf618619`. Comparing the tested tree with the review baseline `b7551bfae7e2c17b87a78bd1ece25007f3a58618` found all 172 baseline tracked paths retained and all 87 existing protected paths under `src/`, `tests/`, `results/`, `data/derived/` and `.github/` byte-identical. The tested tree has 189 tracked paths.

These are integrity/preservation checks, not fresh scientific validation. The recorded 56/56 table-value audit, 7/7 variance-share audit, 130 scientific regressions and 35 workflow tests belong to the preceding review's verification record; this recovery task did not rerun them or promote their scope.

## Authority, blockers and next action

The repository records four scoped grants: workflow continuation and verified publication; selected-manuscript public publication after exact-byte verification; KTI review; and a focused separately identified manuscript revision. Those grants preserve the original, require traceable changes and do not constitute human scientific approval. They are records of the owner's instruction, not credentials or exceptions to access controls.

Excluded actions remain publication of private chat archives, unrelated manuscript archives, school source documents or other students' information; credentials or access bypass; spending; production deployment; external messaging; official submission; destructive history changes; and invented declarations or acceptance. Final presentation creation is explicitly deferred. No unattended assistant execution is implied.

The recovered next action is **W4-REVIEW / issue #9**: author/adviser review of the exact candidate and its edit ledger, completion of genuine declarations, and resolution of the actual KTI brief. The current state identifies three substantive blockers:

| Blocker | Needed input |
| --- | --- |
| Manuscript acceptance | Actual author/adviser acceptance or requested changes for this candidate; the assistant cannot supply the decision |
| Author declarations | Approved affiliation, contributions, funding/conflicts and applicable AI-use/submission declarations |
| Presentation requirements | Actual speaking/Q&A allocation, hard final slide cap, rubric, deadline and submission format; final deck work remains deferred |

The tested checkpoint still describes issue #8 as open pending remote-byte verification. This task establishes the exact original/candidate byte readback at the published commit, but did not independently query or change issue state. Live issue closure, CI and merge status must be recorded by the integration workflow with its own evidence.

## Source-access state recovered

The original and candidate are independently recoverable public artifacts at the tested commit. Frozen public release data and review records are present. Older manuscript archives remain metadata-only and are not reconstructible from their listed hashes.

The catalog reports the school working document, applicable school guidance and exact presentation template as previously inspected through authorized private access; the administrative register remains partial. The source-readiness report says the earlier 404/sign-in/empty-listing observations were superseded by a later successful read. Those are repository-recorded prior observations, not private-source access freshly established by this public-checkout test. Their bytes and real source identifiers are not carried by the public snapshot. A future private comparison needs an authorized owner-supplied route or attachment.

The template record establishes 14 native pages, 16:9 format and textual/structural design guidance. It explicitly does not establish a mandatory 14-slide final deck, talk timing, Q&A allocation, slide cap, rubric, deadline or submission format. The source-readiness report also states that native-deck exports were not materialized, so rendered visual layout was not certified. The handoff's phrase “fully inspected” must be read with that text/structure-versus-render limitation. No claim of complete recursive inspection of every Drive descendant is supported or made.

The named private workflow-kit repository locator remains as explicit procedural provenance in the public source catalog and adapter. It is distinguishable from school-document locators, and it does not restore the private kit or authenticate access. This recovery test did not access that private repository.

## Executed checks and recovery bundle

| Command/check | Result |
| --- | --- |
| Fresh `git clone --no-checkout` of the named public repository, then `git checkout --detach 8d1d75db1260636d211ed8fe59c68cac8fd8cbe8` | PASS; exact requested commit materialized |
| `git rev-parse HEAD` and `git rev-parse HEAD^{tree}` | Exact commit/tree above |
| `git ls-remote origin refs/heads/main refs/pull/13/head` | Published PR #13 head matched; main still at the review baseline at observation time |
| `python scripts/project_workflow.py validate` | Exit 0; 35 current docs, local links, manuscript identity and 13 release hashes passed; generated handoff/current-state agreement passed |
| `python scripts/project_workflow.py bundle --output <outside-checkout>/published-8d1d75d-recovery.zip` | Exit 0; archive created and internally checked |
| `python scripts/project_workflow.py bundle --check <bundle>` | Exit 0; 180 recovery payload files, hashes, paths and source limitations passed |
| Extract archive to a fresh directory; verify no `.git` | PASS |
| From extracted directory: `python scripts/project_workflow.py validate` | Exit 0; same documentation/state/source/identity checks passed without Git metadata |
| From extracted directory: `python scripts/project_workflow.py bundle --check <bundle>` | Exit 0; archive check passed |
| Independent SHA-256, Git-blob, DOCX-XML, release-payload and baseline-tree comparisons | PASS, as detailed above |
| `git status --porcelain=v1` after checking | Empty; no repository content mutation |

The artifact-check harness initially used an incorrect outside-checkout evidence path and failed only while saving its result. It was corrected to use the absolute evidence directory and rerun successfully; this did not change repository bytes or any substantive verification result.

Recovery ZIP SHA-256: `836bf3fd292794f7a5e3b9809f3bdf0a7c21ae6d9ff6433f54cbd76558b08649`. Size: 1,168,606 bytes. It contains 181 archive entries: 180 declared payload files plus `MANIFEST.json`. The manifest names the exact tested commit and records a clean working tree.

The ZIP includes the exact selected original, public review text/JSON, replacement SVG, revision recipe and allowlisted frozen evidence. The original inside the ZIP independently has the same SHA-256 as the fetched original. It excludes the separately named candidate DOCX and replacement PNG exactly as documented, and contains no `.git`. A Git-free recipient must obtain the candidate individually at an immutable verified repository revision, or rebuild it and perform the required hash/render checks. This is not a complete raw-data, private-source or environment backup.

## Current-payload privacy review

A bounded scan covered all 189 tracked files and the 34 XML/relationship members inside the two DOCX packages. It looked for Google Docs/Drive locators, connected Library/source URI patterns, common external file/account identifier keys, and recognizable private-key/API-token markers. The sole Google-document match is the synthetic `EXAMPLE` fixture in `tests/test_project_workflow.py`; inspection confirms it constructs a temporary test source catalog. It is not a live school source.

No real Google Docs/Drive/Library locator, corresponding keyed source/account identifier, or credential marker was found in the tested current payload. The source catalog uses non-identifying logical source roles and owner-attachment instructions for private school/history sources. This is a current-tree, recognizable-pattern review; it does not claim to prove absence of every possible opaque identifier, authenticate historical disclosure permissions, or sanitize Git history. Earlier private locators may remain in history because no history rewrite was authorized or performed.

## Stale claims, limitations and follow-up

1. **Prepublication receipt at the published candidate.** `verification.json` still says `NOT_YET_PUBLISHED`, both remote hash flags are false, and repository checks say `LOCAL_PASS_REMOTE_CI_PENDING`. These were truthful prepublication fields in the initial candidate; they are now incomplete as a current remote-custody record. This report supplies observed remote identity/recovery evidence, but does not independently attest CI. A follow-up receipt should bind remote hashes, live CI and recovery to the exact tested commit.
2. **Candidate links to main while the PR is open.** The candidate locator in `docs/SOURCES.json` and the review README uses `blob/main`, while the observed main tree predates the candidate. Thus that particular URL cannot recover the new candidate at the observation time. Recovery still succeeds through the exact commit plus the registered path/hash. The integration agent reports preparing immutable links pinned to this tested commit for the follow-up; those uncommitted/future changes were not independently inspected here and are not covered by this report.
3. **Historical records are not present identity.** The migration candidate `de5acfe9992bbb35330a62e34a50e0b42cabaa33`, the earlier missing-manuscript checkpoint and the baseline `b7551bfae7e2c17b87a78bd1ece25007f3a58618` are historical evidence, not the containing commit. The current handoff already warns against conflating them. The original's internal v0.5 subject and its older 107/116-test wording do not override its exact hash; the separately reviewed candidate labels those test counts historically.
4. **Recorded checks are not repeated observations.** The 13-page render QA, fresh primary-source retrieval, private template/source access, current issue state, live CI, merge, and author/adviser approval were not independently repeated or inferred by this recovery check. The published reports identify their own scope. The private source catalog's note that a school location “was already linked” should be understood historically after its documented current-payload removal.

The published checkpoint is sufficient to resume the bounded manuscript review from a fresh context. The next work is an evidence-bound publication receipt and the actual human decisions already identified in W4-REVIEW; the scientific gates and presentation deferral remain in force.
