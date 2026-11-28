# FullIQ selected reproducibility evidence

This repository supports the study **Differential evolution with full-space and supervised reduced-space surrogates under a limited evaluation budget**.

This is a **partial evidence release**, not the complete executable study or full raw trajectory archive. `RELEASE_SCOPE.json` lists the exact files and SHA-256 hashes. Original records are preserved; historical paths and timestamps in provenance records describe their creation and are not execution instructions.

Included are benchmark task registers and endpoints, statistical outcomes, optical inputs and endpoint summaries, archived model-selection summaries, and selected verification/analysis scripts. CEC results contain 12,586 complete tasks and 14 retained terminal failures. No failed seeds were replaced. The development comparison, confirmation studies, CEC extension and optical case are separate datasets.

## Limits

The full MATLAB dependency tree, complete raw benchmark and field trajectories, third-party solver binaries, and deployment environment are not yet included. This repository alone cannot reproduce every optimization or electromagnetic solve. Do not interpret selected inputs as a validated complete environment.

The original manuscript-table CSVs describe the earlier pre-CEC table numbering; the current manuscript uses its revised numbering. Definitive study identities are supplied by task registers, protocols and data labels, not filenames alone.

The repository does not include private teacher manuscripts, account credentials or licensed application installers. Third-party dependencies must be obtained from their original projects under their respective licenses. No new license grant over third-party material is made here. A broader source/data release requires dependency and license review.

## Reproduction scope

`CEC_Evidence/verify_endpoints.py` verifies published endpoint statistics against the supplied endpoint records. It does not rerun objective functions or validate raw trajectories. `Reproducibility/verify_files.py` belongs to the earlier selected-input package and may refer to its original manifest; current integrity checks should use `RELEASE_SCOPE.json`.

The paper reports conditional performance, including nonsignificant selection-rule confirmation and adverse CEC and optical comparisons. Those outcomes are retained rather than filtered from this release.


Download [selected evidence v1](selected_evidence_v1.zip); after extracting, run `python verify_selected_release.py` and `python CEC_Evidence/verify_endpoints.py`.

Archive SHA-256: `3349b5c69ab858fa16d45933e8f8d65d1f73e19fc72bf7412be0e953dc00bf63`.
