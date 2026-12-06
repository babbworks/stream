# Stream work queue

The CSV files in this folder are the source of truth for this project work queue. The generated `stream-work-queue.xlsx` is a convenient review copy; edit the CSV files, then rebuild with `mach sheets build design/work-queue`.

## Picking up a task

In `open-items.csv`, set `owner` and change `status` from `open`. For the recovered-file review, split work by `recovery_lab` or `source_worktree`; claim rows in `recovery-review.csv` by setting `reviewer` and `review_status` so parallel reviewers do not overlap.

For each item, use `review_status=reviewed` and choose a `disposition` such as `retain_as_research`, `link_existing_lab_or_content_index`, `propose_canonical_adoption`, `superseded_or_duplicate`, or `out_of_scope`. Include a brief rationale in `review_note`. A proposed adoption is not an approval; canonical changes require a separate explicit owner decision. Do not edit source manifests or their hashes.
