# Stream content catalog

This discovery index helps participants and future site/documentation editors find explanatory material without treating a research artifact as an approved standard or automatically publishing it.

- Open `CONTENT-INDEX.html` from a local repository checkout for search and source/type filters.
- `content-catalog.csv` is the generated inventory. It includes repository main-tree documents and media, this lab's papers/workbooks, and preserved branch and local-worktree content. Its `access_path` is relative to this lab folder.
- `content-review.csv` is the maintained review input: use a catalog `id`, then record site status, rights, attribution, reviewer, and an explanatory note. Do not mark owner acceptance without the owner's decision. Blank values remain unreviewed or unassessed.
- Rebuild after staging new or changed tracked content with `python3 labs/2026-12-05-initialization-synthesis-and-session-robotics-codex/tools/build_content_catalog.py` from the repository root. Commit the updated catalog and HTML index alongside their source changes. The script reads only tracked files and preservation metadata; ignored/untracked files must be reviewed and staged before they can appear.
- IDs are stable for the same source scope and original path. The SHA-256 identifies the current copy and changes when the content changes; a prior review should be revisited when that hash changes.
- The `branch snapshot` and `local recovery` scopes are historical source copies, not integrated code or approved content. `source_ref`, original path and the preservation manifest identify their basis. Some extracted pages have relative dependencies outside the captured branch delta; use the original branch or the complete-history bundle to reconstruct their full environment.
- Check rights and attribution, version/status, audience, accuracy, and working links before publishing. The site system and its publication register remain the authority for actual site delivery; this catalog does not deploy or amend that site.

The initial audit covers this repo's tracked main tree, four named branch deltas and their Git histories, visible local worktree differences, and selected project-specific downloads. It is not a claim that every external service, other machine, ignored file or personal download has been searched.
