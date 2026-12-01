# Actual author-manuscript review and revision

Date: 2026-12-02 (Asia/Jakarta). Repository baseline: `b7551bfae7e2c17b87a78bd1ece25007f3a58618`.

## Outcome and identity

The actual selected author manuscript has been recovered and reviewed. Its SHA-256 matches the historical selection exactly. The uploaded filename's `(1)` suffix is a download/upload naming difference, not a different manuscript. No assistant v0.6 or historical Google Doc was substituted.

| Artifact | SHA-256 | Bytes | Role |
| --- | --- | ---: | --- |
| `ATLAS_Four_Cell_Science_Checked_Formatted_Equations.docx` | `e4d3e49b19e0c683bff7340769d4c646f2c1b13791551a941308aeb0182f8e62` | 550867 | Immutable selected author original |
| `ATLAS_Four_Cell_Reviewed_2026-12-02.docx` | `07ed04929173747a10b86015fa1a303238a76cecf29cfe0c54d43cbb643664a6` | 555652 | Dated focused review candidate, awaiting author/adviser acceptance |

The [original](../../../manuscripts/current/ATLAS_Four_Cell_Science_Checked_Formatted_Equations.docx) is retained byte for byte. The [review candidate](https://github.com/DoorBlox/atlas-omnifold-research/blob/8d1d75db1260636d211ed8fe59c68cac8fd8cbe8/manuscripts/revisions/2026-12-02/ATLAS_Four_Cell_Reviewed_2026-12-02.docx) is separately named. Publication custody and execution evidence are recorded in [verification.json](verification.json); a candidate is not an accepted submission.

## Review evidence

| Record | What it establishes |
| --- | --- |
| [Scientific audit](SCIENTIFIC_AUDIT.md) | Actual manuscript claims, equations, numerical correspondence, source assumptions and interpretation limits |
| [Citation audit](CITATION_AUDIT.md) | All 14 actual reference entries, both directions of in-text correspondence, primary-source support and citation-manager limitations |
| [Formal assistant review](FORMAL_REVIEW.md) | A bounded editorial recommendation for the stated descriptive aim; not external peer review or approval |
| [Numerical checks](numerical_checks.json) | 56/56 Word table values and 7/7 quoted variance shares match the frozen release; independent association arithmetic |
| [Edit ledger](EDIT_LEDGER.md) and [exact operations](edit_ledger.json) | Reasons for the limited changes, with before/after paragraphs |
| [Structural verification](structural_verification.json) | Three unchanged Word tables, one unchanged native equation, three unchanged figures and 14 unchanged reference entries |
| [Figure 2 provenance](figure2_provenance.json) | Exact input/output hashes and all 12 plotted values for the separately generated repair |
| [Additional source readiness](SOURCE_READINESS.md) | Public-safe synthesis of the additional source review; private originals remain outside this repository |

The source document's stale internal subject mentioning v0.5 is recorded as metadata, not used to override the exact file hash. That subject is corrected only in the dated derivative. The original is unchanged.

## Main corrections

The revision preserves the author's structure and surrounding prose. Two abstract sentences use impersonal wording in response to recovered abstract-local style feedback; this is not imposed as a global rewrite. It makes 54 exact-span or sentence operations in 28 original paragraphs and adds one short software-provenance paragraph. It clarifies exact cell boundaries, conditional uncertainty assumptions and reference covariance, corrects the distinction between a change in the binary association coordinate D and its path-dependent contribution to log odds L, and identifies historical test counts as historical.

The network-ensemble sample-covariance division by the ensemble size remains the implemented conditional helper convention. It is not described as a demonstrated sampling variance of ATLAS's median event weight. The original paper's median-of-100 construction and the exact audited helper source are identified separately. General unfolding references no longer bear unsupported responsibility for specific helper-code prescriptions.

Figure 2's pseudodata mass-low bar previously extended below the displayed axis. Its new derivative uses a common range of −3 to +2 percentage points, preserving all plotted values and comparator order. The frozen release's SVG and manifest remain unchanged. The replacement [SVG](figures/figure2_signed_differences.svg) and its reproducible source are available for later work.

## Validation and limits

The final dated DOCX was rendered and all 13 pages were visually inspected after the last content/layout change. Text spacing, equations, three complete tables, all four figures, captions and references were checked. A run-boundary whitespace defect found during QA was corrected before this candidate was identified. Rendering is distinct from the automated structural check; the latter deliberately requires a separate visual review on every newly built candidate.

The reviewed artifact keeps G5 PROVISIONAL, G8 UNVERIFIED, G11 ONE_KNOWN_TARGET_CASE, G12 UNVERIFIED and G15 NO-GO. Real data retain the shared-event nominal-generator comparator. Pseudodata retain the independent known-target comparator. No calibrated generator acceptance/rejection, repeated-unfolding coverage, four-dimensional test, institutional approval or journal acceptance is claimed.

This work verifies and explains the archived derived calculations. It does not rerun the original multi-gigabyte experimental unfolding. No new large-data run is required to make these bounded corrections. A broader inferential claim would require the separately documented scientific inputs and validation.

## Rebuild and recovery

From the repository root, with Python, python-docx, lxml and matplotlib available:

```sh
python scripts/revise_selected_manuscript.py --output /absolute/path/to/a/new/ATLAS_Four_Cell_Reviewed_2026-12-02.docx
```

The recipe refuses the wrong parent hash, an existing output, or overwriting the original. It writes rebuild evidence to a fresh directory beside the new DOCX (or a fresh `--artifacts-dir`), preserving this published review's evidence files. It consumes [edits.json](edits.json) and the frozen CSV tables, regenerates Figure 2, and checks structural preservation. Exact output-byte identity also depends on the recorded document/plotting dependency versions; verify the output hash rather than assuming it. The publication candidate is the hash above.

The existing recovery bundle includes the verified original, review text/JSON, replacement SVG, recipe and frozen data. Its current allowlist excludes the reviewed DOCX and PNG. Obtain the candidate individually from the repository, or rebuild and recheck it. Do not describe the bundle as containing every binary derivative.

Next work is the author's review of this dated candidate, completion of genuine authorship/declaration inputs, and reconciliation of the actual presentation brief. The final deck remains deferred under issue #10. Private school sources, chat archives and unrelated files are not part of the manuscript publication grant.

## Published candidate checkpoint

Both manuscript files were fetched and byte-verified at `8d1d75db1260636d211ed8fe59c68cac8fd8cbe8` (tree `7d32a8bd8516431cd1dbbac7f221211969e60591`) in [PR 13](https://github.com/DoorBlox/atlas-omnifold-research/pull/13). Both workflows passed at that exact head. Issue 8 is closed; issues 9 and 10 retain their stated remaining scope. The follow-up documentation checkpoint records this completed evidence without changing either manuscript. Read the live PR/main revision for final merge state.

The [independent published-checkout recovery report](PUBLISHED_RECOVERY.md) and [machine receipt](published_recovery.json) verify exact remote manuscript identities, frozen evidence, privacy boundaries, and recovery from an extracted copy without Git metadata. They attest C1; this follow-up records subsequent issue/CI observations separately and pins candidate links to C1.
