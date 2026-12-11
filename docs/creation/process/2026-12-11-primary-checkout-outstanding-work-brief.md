# Primary checkout: outstanding work brief

**Date:** 2026-12-11  
**Checkout:** `/home/morgen/make/stream` (`main`, local `HEAD` `eb09c64`)  
**Standing:** Read-only inventory of local changes; no files were staged, edited, deleted, committed, or pushed during this review.

## Summary

The primary checkout contains substantial current STREAM research alongside staged essays, workbook/index edits, and loose files of uncertain purpose. It is not ready for a blanket commit. No evidence from this review establishes that the research labs are superseded.

## Work to preserve and review

- Nine untracked labs dated Dec 6–10 cover initialization and readiness, initialization synthesis, unsupported Reader entries, resource class and account pairs, abstract organization rules, Lean preparation, flow archetypes, Reader crosswalks, and research coordination. Related lab/index records have also been added or changed. Review provenance and contents before integration; do not infer adoption from their presence.
- Two staged creation/reasoning essays and their review-index entries are proposals marked unreviewed in the design inventory. Keep their proposal standing explicit.
- The spec register, test-results workbook, organization-unfolding workbook, work queue, and inventory have staged or unstaged changes. `design/inventory.json` has both staged and unstaged edits, so inspect the combined result before committing.
- `design/RESEARCH-METHOD.md` records the working layered-research approach and its hypotheses. Treat these as research guidance, not normative spec decisions.

## Unclassified loose files

Several opaque JPEGs, `a.out`, and `download.svg` are at the repository root. `images-ref/` is a large mixed archive of images, HTML, PDFs, and videos, including apparent duplicates. Their intended status is unclear. They were left untouched and should be classified individually before any commit; avoid adding them wholesale.

## Sync condition

This checkout is at `eb09c64`. GitHub `main` was verified at `c038be3` after the Reader work was merged, while this checkout’s local `origin/main` ref was stale at review time. The dirty checkout should be fetched and integrated carefully before publishing these changes. Do not overwrite or reset the local work to update it.

## Suggested next sequence

1. Fetch the remote and confirm `main` at `c038be3` or later.
2. Review staged and unstaged inventory, workbook, and work-queue changes together; resolve generated workbook consistency from their source files.
3. Inspect the nine lab folders and match each to its index, evidence, and intended disposition.
4. Classify loose root files and `images-ref/` contents; stage only identified, intended files.
5. Integrate the reviewed research on top of current `main`, then verify status and publish through the project’s normal review path.

No cleanup or publication was performed as part of this inventory.
