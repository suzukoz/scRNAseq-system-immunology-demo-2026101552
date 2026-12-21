#!/usr/bin/env python3
"""Check repository hygiene for the scRNA-seq course workflow.

This is a static repository check. It does not execute R or validate any
biological result, and it requires only the Python standard library.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MAX_TRACKED_BYTES = 2 * 1024 * 1024
ZERO_BYTE_PLACEHOLDERS = {
    "data/metadata/.gitkeep",
    "figures/figure1/.gitkeep",
    "results/tables/.gitkeep",
}

REQUIRED_FILES = (
    ".github/workflows/repository-check.yml",
    ".gitignore",
    "README.md",
    "data/metadata/.gitkeep",
    "docs/analysis_notes.md",
    "docs/git_workflow.md",
    "figures/figure1/.gitkeep",
    "results/tables/.gitkeep",
    "scripts/01_create_seurat_object.R",
    "scripts/02_qc_cluster_marker.R",
    "tools/validate_repository.py",
)

EXPECTED_R_FILES = {
    "scripts/01_create_seurat_object.R",
    "scripts/02_qc_cluster_marker.R",
}

REQUIRED_R_CALLS = {
    "scripts/01_create_seurat_object.R": (
        "Read10X(",
        "CreateSeuratObject(",
        "PercentageFeatureSet(",
        "saveRDS(",
    ),
    "scripts/02_qc_cluster_marker.R": (
        "VlnPlot(",
        "NormalizeData(",
        "FindVariableFeatures(",
        "ScaleData(",
        "RunPCA(",
        "FindNeighbors(",
        "FindClusters(",
        "RunUMAP(",
        "FindAllMarkers(",
        "DotPlot(",
        "FeaturePlot(",
        "saveRDS(",
    ),
}

REQUIRED_IGNORE_RULES = (
    "*.fastq",
    "*.bam",
    "*.h5",
    "*.h5ad",
    "*.loom",
    "*.rds",
    "*.mtx",
    "*.gz",
    "*.zip",
    "outs/",
    "filtered_feature_bc_matrix/",
    "data/raw/",
    "results/objects/",
)

FORBIDDEN_SUFFIXES = {
    ".fastq",
    ".fq",
    ".bam",
    ".sam",
    ".cram",
    ".h5",
    ".h5ad",
    ".h5seurat",
    ".loom",
    ".rds",
    ".mtx",
    ".gz",
    ".tar",
    ".zip",
}

FORBIDDEN_PREFIXES = (
    "data/raw/",
    "data/processed/",
    "results/objects/",
    "results/tmp/",
    "figures/tmp/",
    "outs/",
)


def tracked_files() -> list[str]:
    """Return tracked paths relative to ROOT, with forward slashes."""
    result = subprocess.run(
        ["git", "-C", str(ROOT), "ls-files", "-z"],
        check=False,
        capture_output=True,
    )
    if result.returncode == 0 and result.stdout:
        return sorted(
            entry.decode("utf-8").replace("\\", "/")
            for entry in result.stdout.split(b"\0")
            if entry
        )
    return sorted(
        path.relative_to(ROOT).as_posix()
        for path in ROOT.rglob("*")
        if path.is_file() and ".git" not in path.relative_to(ROOT).parts
    )


def main() -> int:
    failures: list[str] = []
    files = tracked_files()

    for relative in REQUIRED_FILES:
        path = ROOT / relative
        if not path.is_file():
            failures.append(f"required file is missing: {relative}")
        elif relative not in ZERO_BYTE_PLACEHOLDERS and path.stat().st_size == 0:
            failures.append(f"required file is empty: {relative}")

    discovered_r = {path for path in files if path.lower().endswith(".r")}
    if discovered_r != EXPECTED_R_FILES:
        failures.append(
            "expected exactly two R files in scripts/: "
            f"found {sorted(discovered_r)}"
        )

    for relative, calls in REQUIRED_R_CALLS.items():
        path = ROOT / relative
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8")
        for call in calls:
            if call not in text:
                failures.append(f"{relative}: expected call not found: {call}")

    qc_script = ROOT / "scripts/02_qc_cluster_marker.R"
    if qc_script.is_file():
        qc_text = qc_script.read_text(encoding="utf-8")
        if "percent.mt < 10" not in qc_text:
            failures.append("QC script must use the revised percent.mt < 10 threshold")
        if "percent.mt < 15" in qc_text:
            failures.append("QC script still contains the superseded percent.mt < 15 threshold")

    notes_path = ROOT / "docs/analysis_notes.md"
    if notes_path.is_file():
        notes = notes_path.read_text(encoding="utf-8")
        if "percent.mt < 10" not in notes:
            failures.append("analysis notes do not document percent.mt < 10")
        if "revision_1" not in notes:
            failures.append("analysis notes do not describe the revision history")

    ignore_path = ROOT / ".gitignore"
    if ignore_path.is_file():
        ignore_rules = {
            line.strip()
            for line in ignore_path.read_text(encoding="utf-8").splitlines()
            if line.strip() and not line.strip().startswith("#")
        }
        for rule in REQUIRED_IGNORE_RULES:
            if rule not in ignore_rules:
                failures.append(f".gitignore: required rule missing: {rule}")

    for relative in files:
        path = ROOT / relative
        if relative.startswith(FORBIDDEN_PREFIXES):
            failures.append(f"large-data directory must not be tracked: {relative}")
        if any(segment in relative.split("/") for segment in
               ("filtered_feature_bc_matrix", "raw_feature_bc_matrix")):
            failures.append(f"Cell Ranger directory must not be tracked: {relative}")
        if path.suffix.lower() in FORBIDDEN_SUFFIXES:
            failures.append(f"large or compressed data file must not be tracked: {relative}")
        if path.is_file() and path.stat().st_size > MAX_TRACKED_BYTES:
            failures.append(f"tracked file exceeds 2 MiB policy: {relative}")

    if failures:
        print("Repository checks FAILED:")
        for failure in failures:
            print(f" - {failure}")
        return 1

    print(
        "Repository checks passed: "
        f"{len(files)} tracked files; {len(REQUIRED_FILES)} required files present; "
        "2 R scripts found; revised QC threshold documented; "
        "ignore rules and size policy satisfied."
    )
    print("Static repository hygiene only; R/Seurat analysis was not executed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
