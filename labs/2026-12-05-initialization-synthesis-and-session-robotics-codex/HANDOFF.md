# Stream research handoff and source map

This index supports continuation on another machine. It records a snapshot, not a claim that every device or ignored file has been examined. Research, experiments and older proposals remain open unless the owner's decision record says otherwise.

## Read first

1. `notes/STREAM-initialization-white-paper.md` — the continuous initialization investigation, basket/sidecar methods, calculation lineage, and speculative GTSR reductions. The PDF and HTML beside it present the same snapshot.
2. `notes/STREAM-logic-log.md` and `notes/STREAM-logic.md` — exploration history, conditional mathematics, alternatives, and next questions.
3. `artifacts/stream-init-ledger.ods` or `.xlsx` — master workbook. Start with Synthesis lineage, Relation calculator, Fields and acts, Frame fold paths, Context construction, and Baskets and sidecars. The two formats do not automatically synchronize.
4. `artifacts/stream-research-register.ods` or `.xlsx` — historical lineage and source-status register.
5. `notes/STREAM-session-robotics-white-paper.md` — speculative application paper, assuming a completed future Stream.
6. `CONTENT-INDEX.html` or `content-catalog.csv` — searchable index of explanatory documents and media from main, research branches and recovered local material. See `CONTENT-CATALOG.md` for review and maintenance.

The current frontier is frame/world and sign/substance inference: supply typed targets and roles, test the four combinations, and return unresolved when available information is ambiguous. Continue to self/other and the first-entry readiness contract. Preserve the competing seed, kind, reference, sidecar, byte-field and relation interpretations.

## Earlier material directly searchable in this lab

`research-archive/stream-2026-12-05/muse-launch-extract/` contains a preserved extract of the launch-paths Muse research lab and Lean source tree at commit `0123a818bf5404aad60a3b15fdba76e1ec7f05c3`. It includes the zone walkthrough, monoid/steps/laws notes, owner directions, vector findings, test outputs and Lean probes. The extracted notes are research evidence, not an approval of every interpretation.

`research-archive/stream-2026-12-05/original-drafts/` contains the older kernel paper and PDF, the relativity text, the unfolding HTML and diagrams found on the originating computer. The two original kernel Markdown names had identical content; both are preserved. The earlier papers make claims later reviewed or challenged; read their dates and the current synthesis rather than silently treating the earlier assertions as accepted.

`research-archive/stream-2026-12-05/local-worktrees/` preserves files that were uncommitted in local Stream worktrees and had no exact-content match on the remote refs audited. They include lab revision notes, two header/time experiments, reader-authority patch batches and some Assemble experiment variants. These are historical working snapshots, not merged implementations. Their original worktree state and source blob hashes are indexed in `research-archive/stream-2026-12-05/manifest.json`. Generated agent-instruction filenames were suffixed `.source.txt` to prevent archival copies from becoming active workspace instructions. A small number of machine-specific path strings were redacted; the manifest identifies altered copies.

## Remote branch histories preserved on main

Four public research branches had work beyond the audited `main` at `f969a1c`. Their complete reachable history and heads are preserved in `research-archive/stream-2026-12-05/stream-research-branches.bundle`; the branches also remained available on the remote at the time of this snapshot.

Their added or changed files relative to the audited main are also available directly in `research-archive/stream-2026-12-05/branch-snapshots/`, grouped by branch, so notes and educational pages can be searched without restoring a branch. These are snapshots, not integrated changes to the live standard. Files with machine-specific paths have been sanitized in the extract; the bundle preserves the already-public original branch histories. Files unchanged from the common main are found in the main tree or the bundle. Some branch HTML depends on other files; opening it outside its full original tree may not preserve every link.

| Source branch | Snapshot head | Main research |
|---|---|---|
| `origin/lab/launch-vectors-muse` | `0123a818bf5404aad60a3b15fdba76e1ec7f05c3` | Initialization zones, monoid, 128-coordinate work, owner directions and Lean |
| `origin/lab/assemble-study` | `08d62db0e0164267b9879b5640e805a2efcc85e6` | Assemble/Genero integration, authority, packs, composition and evidence |
| `origin/docs/bundy-round14-reader-time` | `290b6978a255ba890a5cd809305d4efd09654b6c` | Bundy interval and lens/reader timing work |
| `origin/lab/evidence-contracts` | `614ac7d69bf08d7e7bf388b58bc78b0f13119011` | Evidence-link and reader contracts |

To inspect directly after fetching remote branches:

```sh
git fetch origin
git show origin/lab/launch-vectors-muse:labs/2026-12-03-stream-launch-paths-muse/README.md
git log --oneline origin/main..origin/lab/assemble-study
```

If those remote branch refs later disappear, the committed bundle can restore them to new recovery branch names. From the repository root:

```sh
BUNDLE=research-archive/stream-2026-12-05/stream-research-branches.bundle
git bundle list-heads "$BUNDLE"
git fetch "$BUNDLE" refs/remotes/origin/lab/launch-vectors-muse:refs/heads/recovered/launch-vectors-muse
```

Repeat the `git fetch` with the other exact source ref and a distinct `recovered/...` target as needed. This does not promote their contents or decisions to the standard. The bundle was verified as a complete-history Git bundle at creation.

## Limits of the audit

- The inventory covered the visible Stream worktrees on this computer, the project research directory, selected named source drafts in Downloads, and the four listed remote branches; it did not scan every unrelated directory, ignored cache, other laptop or remote service.
- The local OpenDocument master was open during capture. The snapshot contains the version saved on disk; changes that were still unsaved in the application are not included.
- Third-party books and articles, including the local Lamport and Spencer-Brown secondary PDFs, are cited rather than redistributed. The Stream project draft PDFs and figures are preserved.
- The earlier local `research/mark-boundary-seed` commit is already reachable from remote `main`; no separate publication is needed for that commit. Some other visible remote branches are already reachable from main; the four listed above contain unmerged commits.
