# Git and GitHub workflow

This document records how the course project is versioned. It complements the step-by-step setup in the course tutorial with a repeatable workflow for later changes.

## Branch model

| Branch or tag | Purpose |
| --- | --- |
| `main` | Stable, reviewed versions of the workflow. |
| Topic branches | One focused change per branch, for example `revision_1`. |
| `v1.0.0` tag | Stable checkpoint after `revision_1` is merged. |

Short-lived branches keep a proposed change separate from the stable code. The pull request is the place to inspect the diff, read the motivation and see whether the automated check passed.

## Everyday workflow

Run the following commands from the project root. Replace the branch name and commit message with ones that describe the actual change.

```bash
git switch main
git pull --ff-only
git switch -c revision_2

# Edit the relevant files, then inspect exactly what changed.
git status
git diff

# Run the static repository checks before committing.
python3 tools/validate_repository.py

git add scripts/02_qc_cluster_marker.R docs/analysis_notes.md README.md
git commit -m "Describe the focused change and why it is needed"
git push -u origin revision_2
```

Then open a pull request on GitHub. Check the Files changed view and the `Repository checks` result. Merge only when the change is complete and the check passes. A revision branch can remain in the repository so that the submitted history is visible, or it can be deleted after merging if its history is no longer needed.

For a documentation-only change, stage just the documentation files. Avoid using `git add .` without first reading `git status`.

## Commit messages

Use the imperative mood and say what changed and, when useful, why.

Good examples:

```text
Initial commit for scRNA-seq analysis workflow
Update mitochondrial filtering threshold for revision 1
Document branch workflow and add repository checks
Correct marker gene spelling in analysis notes
```

Avoid messages such as `update`, `final`, `test` or `111`: they do not explain the history six months later.

## The revision_1 example

1. The initial commit on `main` contained the two Seurat scripts, README, `.gitignore` and analysis notes with `percent.mt < 15`.
2. A dedicated `revision_1` branch was created from that commit.
3. The revised threshold `percent.mt < 10` was changed in `scripts/02_qc_cluster_marker.R`. The README and `docs/analysis_notes.md` were updated in the same commit so the documentation cannot silently drift from the code.
4. Repository checks and the workflow documentation were added on the same branch in a separate, clearly scoped commit.
5. A pull request compared `revision_1` with `main`; its description records what changed and how it was checked.
6. The merged commit on `main` is marked `v1.0.0`. GitHub Releases provides a readable summary, while Git keeps the exact source snapshot.

The threshold change is a teaching example. Real data require reviewing QC plots, species, tissue, sequencing depth and the biological question before choosing a cutoff.

## Review checklist

Before merging:

- The branch contains one coherent change and the commit messages explain it.
- Code and documentation agree on parameter names and values.
- No raw sequencing data, large objects, credentials, private clinical data or generated large archives are tracked.
- The repository checks pass, and any limitations of those checks are stated rather than treated as proof of a biological result.
- The README explains how a new collaborator can run the workflow.

## Keeping large files out

The `.gitignore` excludes sequencing archives, compressed matrices, Seurat `.rds` objects, Cell Ranger output folders and large intermediate directories. The local folders `data/raw/` and `results/objects/` still exist for running the workflow, but they stay on the workstation.

Store small code and documentation on GitHub. Keep raw data and large intermediates on a server or approved storage. Use a public repository only for material that is safe to disclose.

If a large file was staged but not committed:

```bash
git restore --staged path/to/large-file
```

If it was already committed but not pushed, remove it from Git tracking while keeping the local copy:

```bash
git rm --cached path/to/large-file
git commit -m "Remove large file from Git tracking"
```

If a large or sensitive file was already pushed, removing it in a new commit is not enough because it remains in history. Stop publishing, rotate any exposed secrets, and use GitHub's documented history-rewriting procedures before pushing again.

## Releases

An annotated tag records who made the release and why:

```bash
git switch main
git pull --ff-only
git tag -a v1.0.0 -m "First reviewed release of the scRNA-seq workflow template"
git push origin v1.0.0
```

The matching GitHub Release describes the stable snapshot and links to its source. Create later releases only for meaningful, merged milestones.
