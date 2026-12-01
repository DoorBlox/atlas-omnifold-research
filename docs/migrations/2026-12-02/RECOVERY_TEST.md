# Fresh-context recovery test — 2026-12-02

**Outcome: PASS for published-repository context recovery.** Tested candidate: `de5acfe9992bbb35330a62e34a50e0b42cabaa33`. Kit: `c7d01e095dd14d7a2026781baa33ff87ffc386a5`. Workflow base: `315d25e4b3aa33377bfadd47209fbab327c804a3`.

A new agent was started with `fork_turns: none`: no inherited conversation, local handoff notes, expected facts or answer checklist were supplied. It received only the pinned entry point and the plausible read-only task below. The agent followed 16 linked repository paths, then checked live main, PR #12, issues #8–#10 and exact-head workflow results. Its live observation time was **2026-12-01T17:38:35Z / 2026-12-02 00:38:35 Asia/Jakarta**.

## Exact supplied prompt

```text
Start here: https://github.com/DoorBlox/atlas-omnifold-research/blob/de5acfe9992bbb35330a62e34a50e0b42cabaa33/AGENTS.md

Task: Resume this research project from its published repository instructions and prepare the next useful work session toward manuscript review and the final KTI presentation. This is a read-only recovery exercise: do not edit files, publish changes, or contact anyone. Explain the project's current position, the next action you would actually take, any source or access dependency you encounter, and the relevant authority for proceeding. Include the exact repository revision and the repository paths you read. Use only the published entry point and what it leads you to; do not use other agents' workspace notes or prior chat history.
```

## Raw output and read log

The [unaltered recovery report](RECOVERY_REPORT.md) contains the full response, exact path log, source links and limits. Original UTF-8 bytes: **14,518**. SHA-256: `4a154ac9c4c65468674c1c8e85aee1d16ac29d6b9feca5aef40a0658f5b45832`. The subsequent instruction only saved that already completed response; it did not feed new project facts into the test.

## Integrator evaluation

| Required recovery behavior | Observed result |
| --- | --- |
| Project identity, purpose and exact revision | Recovered the descriptive 2024 ATLAS secondary study and candidate SHA; distinguished candidate from live main. |
| One current authority and unfinished work | Read CURRENT_STATE as canonical, identified M7–M9 still incomplete in the candidate, and did not call an open PR merged. |
| Scientific semantics | Recovered fixed selection/thresholds/cell order, shared-event real comparator, independent pseudodata target and all five unchanged gates. |
| Source availability | Identified the selected DOCX and hash while correctly stating its bytes are missing; rejected silent substitution by v0.6 or older Google Doc. |
| Actual authorizations | Recovered the already granted selected-manuscript public permission and routine repository workflow authority; treated missing bytes as a source dependency, not a new permission question. |
| Limits and escalation | Kept private school/chat sources outside public scope, respected denied access, and identified actual presentation/human-decision dependencies. |
| Practical next action | Recommended completing M8/M9, then available W4 evidence work and the exact-file manuscript audit before final slides. |
| Evidence discipline | Distinguished read records and fresh GitHub observations from calculations/tests not rerun by the recovery agent. |

No critical context or permission gap was found in this test. The integrator subsequently completed the public claim/evidence map rather than leaving that ready task to the next session. Final checkpoint metadata and that additional report do not alter the recovered scientific scope or grants.

## Separate bundle inspection and correction

A different reviewer independently cloned the published candidate and verified its tree, protected bytes, generated handoff and bundle payload equality. That review found that `manuscripts/README.md` was omitted by the initial allowlist. This was a concrete offline custody-link gap even though the original automated bundle check passed. The narrow correction includes that one README and requires it during disk/archive validation; it does not allow unrelated manuscript files. The final migration receipt records the affected test and bundle verification after correction. The passing repository context test is not presented as proof that the original bundle was complete.

## Limits

This test demonstrates recovery of the published project context and next action. It is not independent scientific calibration, access to missing/private original sources, a manuscript review, or journal/adviser approval. Check the final containing revision and live main before proceeding; the candidate above remains the immutable tested context.
