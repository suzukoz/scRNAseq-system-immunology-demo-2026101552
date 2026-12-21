# scRNAseq-system-immunology-demo-2026101552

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

The reason for the revised threshold is recorded in `docs/analysis_notes.md`. Parameters are starting values and must be checked against the dataset.

## Directory structure

```text
scRNAseq-system-immunology-demo-2026101552/
│
├── README.md
├── .gitignore
│
├── scripts/
│   ├── 01_create_seurat_object.R
│   └── 02_qc_cluster_marker.R
│
├── data/
│   ├── raw/
│   └── metadata/
│
├── results/
│   ├── objects/
│   └── tables/
│
├── figures/
│   └── figure1/
│
└── docs/
    └── analysis_notes.md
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
