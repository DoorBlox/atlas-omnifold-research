# Four-cell release: narrowly bounded trace-share roundoff

**Reviewed 2 December 2026. Base revision:** `09cad08589b4245479069e5b0f673444ed53a046`.
This is a regression-test portability correction. It does not change analysis code,
source moments, frozen release bytes, numerical scientific results, or gate states.

## Observed failure and diagnosis

A fresh run of the existing 116-test lightweight scientific selection on Python
3.12.14, NumPy 2.3.5, h5py 3.16.0 and pytest 9.2.0 produced **115 passed, 1 failed**.
The failure was `test_repository_four_cell_release_matches_generated_manifest`:
the rebuilt `results.json` did not have exactly the frozen serialization.

A recursive comparison found one changed scalar, with all other JSON keys,
list lengths and values unchanged:

| JSON path | Frozen value | Rebuilt value | Absolute difference |
| --- | ---: | ---: | ---: |
| `source_accounting.pseudo.notebook_1d_trace_share` | 0.6172799515656057 | 0.6172799515656058 | 1.1102230246251565e-16 |

The difference is **one binary64 ULP** at the frozen value. This is the ratio of
selected 1D-notebook source-covariance trace to the total project trace, not a new
measurement, uncertainty estimate, compatibility statistic or inference result.
The observation establishes numerical-equivalent output at this precision; it
does not identify a unique compiler, library or summation-order cause.

All 13 immutable files covered by the release manifest still matched their
recorded SHA-256 hashes. Regenerated figures, joint cells, covariance matrix,
checks and narrative products matched their frozen bytes. The three CSV files
already covered by the existing bounded numerical comparison had maximum
absolute differences of 2.78e-17, 6.66e-16 and 4.44e-16 for marginal association,
scenario sensitivity and source variance, respectively. Their existing tolerance
was not changed. Rebuilt manifest file hashes naturally reflect rebuilt bytes.

## Exact scope of the correction

The repository-release comparison now parses `results.json` only when its bytes
differ. It requires exactly the same JSON container/scalar types, dictionary keys,
list lengths/order and all values, with a single exception: the named pseudodata
trace-share scalar must be finite and differ by no more than
`math.ulp(expected_value)`. The identically named **real** scalar remains exact.

The test still verifies each frozen file against the frozen manifest and each
regenerated file against the regenerated manifest. It retains the exact-file
guard for all other release products and the previous CSV-specific guards.
No global floating-point tolerance or artifact-hash exception was added.

Fourteen regression cases exercise this boundary: identical and adjacent scalar
values pass; two-ULP changes in either direction, one-ULP changes to another
float, mutation of the real trace share, missing/added keys, reordered lists,
integer/float and boolean/integer type changes, NaN and infinity fail.

## Fresh local verification

Using the same 20 test files selected by `.github/workflows/atlas-phase7-lite.yml`,
including the 14 added cases: **130 passed in 1.10 seconds**. There was one
environment-plugin deprecation warning from `anyio` about a pytest alias; no
project-test warnings or skipped tests were reported. `git diff --check` passed.
Temporary output and caches were kept outside the repository for the corrected
run, using `PYTHONDONTWRITEBYTECODE=1`, `-p no:cacheprovider` and an external
`--basetemp` directory.

The selection was:

```bash
python -m pytest -q \
  tests/test_phase7_snapshot.py tests/test_phase7_divisor_audit.py \
  tests/test_phase7_interaction.py tests/test_phase7_target_mc.py \
  tests/test_phase7_crosscov_bounds.py tests/test_phase7_model_sensitivity.py \
  tests/test_phase7_calibration.py tests/test_phase7_replica_manifest.py \
  tests/test_phase7_reference_audit.py tests/test_phase7_v2_reconstruct.py \
  tests/test_phase7_twopoint_protocol.py tests/test_phase7_official_helper_audit.py \
  tests/test_phase7_joint_reference.py tests/test_phase7_conditional_null.py \
  tests/test_phase7_empirical_replica_null.py tests/test_phase7_replica_projection_audit.py \
  tests/test_phase7_sherpa_2d_smoothing.py tests/test_phase7_source_accounting.py \
  tests/test_phase7_kti_bundle.py tests/test_joint_association_audit.py
```

The original snapshot verification also passed, reporting source runs
42324639484 (real) and 42327464929 (pseudodata). A separate rebuild from the frozen
v1/v2 moments passed all 12 bundle checks and produced five tables and four
figures. No raw event archive was downloaded, no unfolding was rerun, and no live
CERN helper probe was executed in this local verification.

Exact-head GitHub CI and publication/merge are separate checks to be recorded by
the migration checkpoint; this note records the completed local evidence only.
**G5 PROVISIONAL; G8 UNVERIFIED; G11 one known-target case; G12 UNVERIFIED;
G15 NO-GO.** Passing these software checks does not establish experimental
coverage or authorize calibrated generator significance.
