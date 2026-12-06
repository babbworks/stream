# Replay experiment worktree recovery

## Question

How can uncommitted Bundy interval and mixed synthetic workload experiments be preserved with reproducible fixtures and source provenance without adopting their methods?

## What was done

Preserved 39 changed or untracked files from two experiment worktrees: 15 Bundy projection files and 24 mixed workload files. They include Python experiment code, fixtures, policies, answer keys, workload builders and checks. Repository-relative paths are preserved. [The manifest](files/recovery-manifest.csv) records source branch, commit, status and SHA-256 values.

## What was learned

The fixtures and scripts are available for later replay and review. Their results and methods remain experimental; this recovery does not adopt them as reader behavior or a standard. See [the recovery overview](files/notes/recovery-overview.md).
