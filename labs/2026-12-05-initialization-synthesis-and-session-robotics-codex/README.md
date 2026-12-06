# Initialization synthesis and session robotics

## Question

How do the initialization lineage, contextual coordinates, and session-scoped robotics proposals build on the earlier Stream lab?

## Research snapshot

This open lab carries forward the [4 December initialization logic and ledger lab](../2026-12-04-initialization-logic-and-ledger-codex/), preserving that earlier snapshot. It brings the research through the 5 December white-paper and robotics discussions into one place for continuation across machines. This is working research, not an approved specification or a released kernel.

### Documents in `notes/`

- `STREAM-logic.md` and `STREAM-logic-log.md`: the detailed logic and condensed exploration record, including active paths and the frame/world frontier.
- `STREAM-initialization-white-paper.md`, `.pdf`, and `.html`: the current continuous candidate path, competing calculations, source blocks, context construction, baskets and sidecars, and master-formula/GTSR appendix.
- `STREAM-session-robotics-white-paper.md`, `.pdf`, and `.html`: a speculative application to fresh-session devices and robots, with assumptions, examples, research comparisons, and proposed experiments.

The HTML editions are self-contained and can be opened locally in a browser; the `.md` files are the editable sources. The PDFs contain portable source links. These are corresponding snapshots, not automatically synchronized live editions.

### Workbooks in `artifacts/`

- `stream-init-ledger.ods` and `.xlsx`: the master initialization workbook, now with 39 sheets including an `Open work` pickup view. The authoritative review task and 470 per-file dispositions live in the repository-owned CSV sheet set at `design/work-queue/`; its generated workbook is `design/work-queue/work-queue.xlsx`.
- `stream-research-register.ods` and `.xlsx`: the research and lineage register, including the paper's source-provenance sheet.

The workbook copies are independent files in different formats, not live-synchronized. They use repository or public source references in place of host-specific paths; formulas and sheet counts were checked when making these copies. Third-party source PDFs are linked, not redistributed.

## Continuation

For another laptop or agent, start with [HANDOFF.md](HANDOFF.md). It indexes the earlier Muse material, preserved local worktree changes, source drafts, and the complete-history bundle of remote research branches.

For content and education artifacts, open [CONTENT-INDEX.html](CONTENT-INDEX.html) locally or consult [content-catalog.csv](content-catalog.csv). The [content catalog guide](CONTENT-CATALOG.md) explains its scope, source provenance, review statuses, and maintenance. No content is marked site-ready by being indexed.

The immediate mathematical frontier is to specify and test frame/world and sign/substance classification with explicit typed inputs, then test when a coordinate can be inferred and when missing context must remain unresolved. Continue toward self/other and a concrete first-entry readiness contract. Keep the crossing/reference interpretation, kind alternatives, basket and sidecar paths, and bit-field alternatives visible. The GTSR equations are organizing schemas with open parameters, not a proof of a general theory.

The robotics paper assumes a future completed Stream and proposes comparisons and experiments; its examples are not demonstrated device capabilities. Preserve the separation between replaying a record and dispatching physical actions.

## Validation

The portable workbook copies preserve the saved originals' sheet and formula counts; workbook XML was scanned for common formula errors and machine-specific paths. Both PDF editions were rendered from the shareable Markdown-derived HTML and checked for local-machine links. Run the repository lab, design and inventory checks for this branch.
