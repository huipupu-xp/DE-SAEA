# FullIQ: source, data and reproducibility

Materials for **Differential evolution with full-space and supervised reduced-space
surrogates under a limited evaluation budget**.

## Public downloads

* [Frozen scientific source and environment records](source_environment_v1.zip):
  574 files covering the component, public comparison, transformation, selection,
  kernel, warm-up, optical and CEC studies. See [source instructions](SOURCE_README.md).
* [Selected evidence](selected_evidence_v1.zip): benchmark endpoints, complete CEC
  endpoint/failure tables, statistics, optical inputs and supporting checks.
* [Source integrity manifest](SOURCE_MANIFEST.json) and
  [third-party dependency hashes and upstream revisions](external_dependencies.json).

| Archive | SHA-256 |
|---|---|
| source_environment_v1.zip | e597156470dd574deec04be784892fe8c4b89712a5f8b3078be979692cc5a38d |
| selected_evidence_v1.zip | 3349b5c69ab858fa16d45933e8f8d65d1f73e19fc72bf7412be0e953dc00bf63 |

After extracting the source archive, run `python verify_source_release.py`.
After extracting the evidence archive, run `python verify_selected_release.py`
and `python CEC_Evidence/verify_endpoints.py`. These commands verify files and
rederive endpoint statistics; they do not run optimization or physical solves.

## Release scope

The repository is public. **The full raw-trajectory publication is still in
progress**, including server-held CEC records and optical fields. Neither the
source archive nor the selected evidence ZIP should be described as the complete
raw-data archive. Publication of the remaining assets is tracked separately from
successful source publication.

The source package preserves original scientific bytes, task seeds, budgets and
analysis decisions. It includes historical execution snapshots with their original
Windows paths, not a newly validated cross-platform launcher. The CEC continuation V2 amendments and dependency-restoration helpers are
available in [reproduction_support_v1.zip](reproduction_support_v1.zip). No new experiments have been
run for publication. The original controller must not be started against completed
or failed runs.

Third-party algorithms, the official CEC evaluator and commercial applications
remain subject to their original terms. Dependency hashes and pinned upstream
links are supplied rather than assuming a right to redistribute their complete
installations. MATLAB/Origin installations, credentials and private teacher
manuscripts or teacher-only source are excluded. The optical environment records
include exact observed package versions and BLAS thread settings; obtaining
licensed software and verifying dependency restoration are separate steps.

The study reports conditional performance. The CEC cohort has 12,586 completed
tasks and 14 retained terminal failures. Failed seeds are not replaced. The
selection confirmation, adverse CEC comparisons and the optical NoAFull advantage
are preserved. Development, confirmation and pilot cohorts must not be pooled.

`RELEASE_SCOPE.json` describes the earlier selected-evidence archive only;
`SOURCE_MANIFEST.json` describes the newer source/environment archive. Historic
manuscript-table CSV filenames use their original numbering, not necessarily the
latest manuscript numbering.

## Dependency restoration update

[Reproduction support](reproduction_support_v1.zip) includes the preserved CEC
continuation sources, exact provenance, and restoration of two historical
framework `addpath` guards. Its SHA-256 is
`77aec8b8504c31743fc8d6a4e1ae22a37a3f733d42793f060c46879107b0abf5`.
All 290 dependency target files (204 distinct hashes) were restored and checked
against their recorded bytes in a separate staging directory. This is a static
file-restoration check, not a rerun of MATLAB optimizers or optical solves.

The [frozen-input supplement and raw-data release](https://github.com/huipupu-xp/DE-SAEA/releases/tag/raw-v1-20261129) are public. The supplement includes fixed initialization and transformation inputs and has SHA-256
`94c6dd6f68aa829fe6306f5b142a38d3679b553f35a66bceaf65fb01f6ecc124`.
Its full anonymous download hash and ZIP CRC were verified. Each attached raw
archive is an independent ZIP; extract the data members into a common directory.
Keep each part's `PART_MANIFEST.json` under a distinct name instead of overwriting
another part's manifest.

**Large-cohort publication remains incomplete.** Only assets actually attached
to that release are available. External manifests can list planned parts that
are still in transfer. Archive-level GitHub SHA-256 digests are matched to local
packaging receipts; the original members were also read back and hashed after
packaging. Anonymous range-download checks establish public access without
claiming that multi-gigabyte files were fully downloaded again.

## Verified raw-data batch

As of 29 November 2026, all 16 parts for Component1600, Public1920,
Selection640 and Transformation640 are public (15,422,419,076 compressed bytes).
See [PUBLICATION_STATUS.json](PUBLICATION_STATUS.json) for their checksums and
direct download links. The optical, kernel-confirmation, warm-up and CEC raw
cohorts are not yet public in full. Selected endpoint evidence for those studies
is already in the repository, but it is not a substitute for raw trajectories.

Use [verify_extract_raw_archives.py](verify_extract_raw_archives.py) with the
release's `RAW_RELEASE_MANIFEST.json` to verify or safely extract the 16-part
batch. The helper checks all member hashes and rejects differing existing files;
it does not run a solver. Obtain separate manifests for later server batches.
