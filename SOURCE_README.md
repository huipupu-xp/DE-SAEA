# FullIQ frozen scientific source and environment records

This package adds the study's original MATLAB/Python implementation, task registers,
recorders, analysis routines and environment records to the already public selected
evidence. It does **not** contain the full raw trajectories or a redistributable
MATLAB installation. Those are separate from this source release.

## Study map

| Directory | Cohort | Entry / audit |
|---|---|---|
| Component1600 | Five roles, 16 cells, 20 paired repetitions | Sources/run_iq_formal_v2.py; Sources/audit_iq_formal_v1.py |
| Public1920 | Four methods, 16 cells, 30 independent seeds per method | server_main_v1.m; original server plans and recorders |
| Transformation640 | Two transformation modes, four methods, five repeats | START_TRANSFORM.m and frozen Transforms |
| Selection640 | CurrentMAE vs past-rate random timing, 20 paired repeats | management_run_v1.m; frozen original sources |
| Kernel640 | Nonlinear vs linear supervised Gram, 20 paired repeats | representation_run_v1.m |
| WarmupDevelopment | Preserved unsuccessful warm-up development | Original frozen sources / tasks |
| Optical18 | Six methods, three shared-prefix blocks | start_array_pilot.m; audit_array_pilot.py |
| CEC12600 | Seven methods, 20 functions, D30/50/100, 30 repeats | cec_formal_task_v1.m; audit_cec_records_v1.py |

These are **historical frozen execution snapshots**, not an automatically launched
demo. Some preparation/audit scripts use the original Windows paths. The CEC
continuation controllers and the remaining raw archive are being separately
assembled. The original CEC base controller deliberately refuses previously
attempted incomplete tasks: do not run it against the original results.

## Integrity and dependencies

1. Run `python verify_source_release.py` to verify this package (no solver).
2. Obtain the exact original dependency revisions in `external_dependencies.json`
   under the projects' own terms. `materialize_dependencies.py --upstream PATH ...`
   copies only hash-matching dependency bytes from those directories. It reports
   unresolved files and never silently substitutes a newer version.
3. Use licensed MATLAB R2025b for server runs (the earlier development cohort also
   includes R2025a records); required features include Parallel Computing,
   Statistics and Machine Learning, Optimization, and Deep Learning toolbox
   functions used by the reference methods. No MATLAB/Origin installer or license
   is redistributed. Python optical execution used CPython3.10.11 on Windows x64;
   exact observed packages/BLAS threads are recorded under `environment/`.
4. Optical T-matrix evaluation uses treams0.4.7, not the earlier rejected pyGDM
   discretization. The observed environment contains historical diagnostic
   packages; `optical-core-requirements.txt` gives the core optical dependencies.
5. Recompute summaries from the matching raw cohort once its archive is available.
   Never combine pilot and confirmation records or replace failed CEC seeds.

Original source bytes and scientific parameters are unchanged. Hashes can include
CRLF line endings. Historical plan admission wording is provenance, not a new
instruction to start simulations. This publication performs no new scientific
evaluation. Runtime/environment checks do not constitute physical validation.

## Scope and permissions

No private teacher manuscripts or teacher-only source files, credentials, account
profiles, desktop files, software installations or unrelated project folders are
included. Third-party code is not relicensed here: exact dependency hashes and
upstream links are supplied instead of assuming redistribution rights. Study
scripts are published by the repository owner for inspection and reproduction;
no blanket license over third-party material is asserted.

The full raw/executable release remains incomplete until all listed dependencies,
continuation amendments and raw-data assets have been supplied and verified.
Reported adverse outcomes and implementation qualifications remain unchanged.
