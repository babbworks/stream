# Local worktree recovery index

## Question

Which uncommitted Stream worktree artifacts can be preserved with provenance without implying adoption into canonical design or implementation?

## What was done

Created three focused recovery labs containing 470 modified, added, or untracked files from ten dirty source worktrees. Each snapshot is associated with its source branch, commit, repository-relative path, Git status, and SHA-256 hashes. Two Assemble worktrees share a basename; both versions are retained separately. The original worktrees remain untouched.

- [Assemble worktree recovery](../2026-12-06-assemble-worktree-recovery-codex/README.md) — 362 files, including research traces and educational HTML.
- [Replay experiment recovery](../2026-12-06-replay-experiment-worktree-recovery-codex/README.md) — 39 files covering Bundy and mixed synthetic workloads.
- [Reader and kernel recovery](../2026-12-06-reader-and-kernel-worktree-recovery-codex/README.md) — 69 files covering headers, reader fixes, kernel hardening, and lab-revision drafts.

See [the recovery index](files/notes/recovery-overview.md) for the snapshot map. These are preservation artifacts, not adopted design or canonical implementation.

## What was learned

The recovered files include overlapping work and alternative versions. Per-worktree snapshots and hashes retain their lineage for later review while leaving selection and adoption decisions open.

## Continuing updates

This Lab’s question and published files are frozen. To add follow-up research without changing that record, append a dated note with `python3 design/tools/record.py lab note <lab-id> "..." --by <author>`. Then rebuild the site’s Stream pages. The note is additive; the original focus and file hashes remain fixed.
