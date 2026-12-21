# scRNAseq-system-immunology-demo-2026101552

[![Repository checks](https://github.com/suzukoz/scRNAseq-system-immunology-demo-2026101552/actions/workflows/repository-check.yml/badge.svg?branch=main)](https://github.com/suzukoz/scRNAseq-system-immunology-demo-2026101552/actions/workflows/repository-check.yml)

## Project overview

This repository contains R scripts for a basic scRNA-seq analysis workflow using Seurat.

The project is designed for medical omics and systems immunology research, especially for immune cell heterogeneity analysis, quality control, clustering and marker gene visualization.

This is a course project that demonstrates how to manage a single-cell analysis workflow with Git and GitHub. The scripts are a reusable template and must be run with locally stored 10X Genomics data.

## Research field

Medical omics and systems immunology.

## Analysis workflow

This demo contains two R scripts:

1. `01_create_seurat_object.R`
   Load 10X Genomics scRNA-seq data and create a Seurat object.

2. `02_qc_cluster_marker.R`
   Perform quality control, normalization, dimensional reduction, clustering, UMAP visualization, marker gene analysis and immune marker visualization.

## Revision history

The workflow is developed on short-lived branches and reviewed before integration:

| Revision | Change |
| --- | --- |
| Initial workflow | Two-script Seurat template with `percent.mt < 15`. |
| `revision_1` | Lowers the mitochondrial QC threshold to `percent.mt < 10` and updates the analysis notes. |
| `v1.0.0` | First stable release after the revision is reviewed and merged. |

The reason for the revised threshold is recorded in `docs/analysis_notes.md`. Parameters are starting values and must be checked against the dataset.

## Directory structure

```text
scRNAseq-system-immunology-demo-2026101552/
│
├── .github/
│   └── workflows/
│       └── repository-check.yml
│
├── README.md
├── .gitignore
│
├── scripts/
│   ├── 01_create_seurat_object.R
│   └── 02_qc_cluster_marker.R
│
├── data/
│   ├── raw/                 # local only; ignored by Git
│   └── metadata/
│       └── .gitkeep
│
├── results/
│   ├── objects/             # local only; ignored by Git
│   └── tables/
│       └── .gitkeep
│
├── figures/
│   └── figure1/
│       └── .gitkeep
│
├── tools/
│   └── validate_repository.py
│
└── docs/
    ├── analysis_notes.md
    └── git_workflow.md
```

## Input data

The expected input data are 10X Genomics formatted files stored locally in:

```text
data/raw/filtered_feature_bc_matrix/
```

This folder usually contains:

```text
barcodes.tsv.gz
features.tsv.gz
matrix.mtx.gz
```

The input files are not included in this repository. See `docs/analysis_notes.md` for the analysis parameters.

## Running order

From the repository root, run:

```bash
Rscript scripts/01_create_seurat_object.R
Rscript scripts/02_qc_cluster_marker.R
```

The main software requirements are R, Seurat, dplyr, ggplot2 and patchwork. The analysis code is provided for reproducibility; this repository does not include experimental data or generated objects.

## Repository checks

The `Repository checks` GitHub Actions workflow runs on pushes and pull requests. It uses only the Python standard library to check the required files, the two R scripts, the documented QC threshold, ignore rules and the tracked-file size policy.

Run the same repository-hygiene check locally from the project root:

```bash
python3 tools/validate_repository.py
```

This automated check validates repository structure and policy only. It does not execute R or Seurat, and passing it is not evidence that an analysis has been run or biologically validated.

## Git workflow

- `main` holds stable, reviewed versions.
- Short-lived topic branches isolate one change at a time. The example in this repository is `revision_1`.
- Commits explain why a change was made. Pull requests document the diff, validation and merge decision.
- Stable checkpoints are marked with Git tags and GitHub Releases.
- Parameters in code and documentation are updated together in the same commit.

See `docs/git_workflow.md` for the commands, commit conventions, review checklist and recovery steps for accidentally staged large files.

## Output files

The scripts write the following local outputs:

```text
results/objects/01_raw_seurat_object.rds
results/objects/02_processed_seurat_object.rds
results/tables/cluster_markers.csv
figures/figure1/QC_violin_before_filtering.pdf
figures/figure1/UMAP_clusters.pdf
figures/figure1/marker_dotplot.pdf
figures/figure1/featureplot_marker_genes.pdf
```

## Notes

Large sequencing data and large Seurat objects are not uploaded to GitHub.

This repository is used to store code, documentation and small result files only. Thresholds are starting values and should be adjusted according to species, tissue source, sequencing depth and biological question.

## References

- Seurat guided clustering tutorial: <https://satijalab.org/seurat/articles/pbmc3k_tutorial>
- GitHub Docs on ignoring files: <https://docs.github.com/en/get-started/git-basics/ignoring-files>
