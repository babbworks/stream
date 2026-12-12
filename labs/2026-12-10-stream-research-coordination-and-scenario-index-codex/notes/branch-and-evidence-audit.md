# Local branch and worktree audit

2026-12-10, Codex. Local-only observations; no fetch, deletion, merge or remote publication was performed.

Primary `main` was at `eb09c645c84736b9d76dbc216797555382d1f8ae` with substantial pre-existing staged, modified and untracked files. The Lean preparation worktree and multiple detached labs share that baseline; older initialization labs and the v0.1b Reader lab are based on earlier commits. A status inventory found changes in every existing worktree. Counts alone do not establish whether a tree is safe to remove. Preserve all until per-worktree provenance and reviewed integration establish otherwise.

Two local branch refs, `research/stream-logic-verification` and `research/stream-organization-unfolding`, were created at the current main commit. They contain no new commits yet and are not published. They are workstream integration lanes, not separate specifications. Discrete experiments still use task worktrees and labs; coordinate common workbooks through one integrator.

The Lean lab was copied without modification into the primary checkout because the live test workbook refers to it. The original worktree and source remain. The copy is uncommitted; an exact comparison passed at copy time. Preserve provenance in the lab log, run IDs and file hashes. Reviewed integration must account for concurrent main changes and regenerate lab indexes and inventory without overwriting others' work.

Remote-tracking refs were inspected locally only. Current server state, upstream PRs and safe deletion status are not established. Local `origin/HEAD` points to an older Claude branch, while main tracks `origin/main`; do not infer the server's default branch without a fresh read. No cleanup recommendation implies deleting a ref or worktree.
