# Assemble worktree recovery

## Question

Which uncommitted Assemble-on-Stream research, traces, and educational pages can be preserved with exact provenance without promoting them to canonical design or tooling?

## What was done

Preserved 362 changed or untracked files from two distinct Assemble worktrees. One snapshot contains 103 files and the other 259; their shared basename is disambiguated in the folder names. The archive includes the `assemble-map` experiments, reproducible traces and test programs, and the `lab-room` and `assemble-map/view` educational HTML. Each file retains its repository-relative source path, with source branch, commit, status, and before/after SHA-256 in [the manifest](files/recovery-manifest.csv).

## What was learned

The two worktrees overlap but are not interchangeable. Both versions remain separately reviewable. This lab preserves their research; it does not establish that the code or calculations are correct, accepted, or part of the canonical Stream system. See [the recovery overview](files/notes/recovery-overview.md).

## Continuing updates

This Lab’s question and published files are frozen. To add follow-up research without changing that record, append a dated note with `python3 design/tools/record.py lab note <lab-id> "..." --by <author>`. Then rebuild the site’s Stream pages. The note is additive; the original focus and file hashes remain fixed.
