# Stream work queue

Project work status and ownership live in the **Backlog** sheet of
`design/registers/stream-spec-register.ods`. The former task STRM-REC-001 was
migrated to **BL53**; its `open-items.csv` row is retained as
history and is not a second active backlog. STRM-READER-001 remains a live
open item in `open-items.csv` and was not migrated.

`recovery-review.csv` remains the source of truth for individual recovered-file
reviews and dispositions. The generated `work-queue.xlsx` is a review copy;
edit the CSV detail, then rebuild with `mach sheets build design/work-queue`.

## Picking up a task

Claim BL53 in the unified Backlog sheet. For the recovered-file review, split
work by `recovery_lab` or `source_worktree`; claim rows in `recovery-review.csv`
by setting `reviewer` and `review_status` so parallel reviewers do not overlap.

For each item, use `review_status=reviewed` and choose a `disposition` such as `retain_as_research`, `link_existing_lab_or_content_index`, `propose_canonical_adoption`, `superseded_or_duplicate`, or `out_of_scope`. Include a brief rationale in `review_note`. A proposed adoption is not an approval; canonical changes require a separate explicit owner decision. Do not edit source manifests or their hashes.
