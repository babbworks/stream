# Reader and kernel worktree recovery

## Question

How can local reader, time-header, authority-fix, hardening, and lab-revision work be preserved with provenance without changing canonical reader or kernel behavior?

## What was done

Preserved 69 changed or untracked files from seven source worktrees. The material includes time-header and reader vectors, reader implementation and tests, authority-fix patch batches, kernel-hardening proposals and evidence, and two lab-revision design drafts. Repository-relative paths are preserved. [The manifest](files/recovery-manifest.csv) records source branch, commit, status and SHA-256 values.

## What was learned

These files include code and proposals that may change behavior. They remain isolated as recovery snapshots for review; none is promoted into the canonical reader, kernel, specification, or owner-approved design by this action. See [the recovery overview](files/notes/recovery-overview.md).
