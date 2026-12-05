# Lab room

A local reading room for Stream labs while they are being worked on. Experiment in lab
`2026-12-01-assemble-on-stream-claude`; not yet a registered tool.

```sh
python3 experiments/lab-room/serve.py            # http://127.0.0.1:8137
python3 experiments/lab-room/serve.py --root $PROJECT_ROOT/stream --root $WORKTREE_ROOT/stream--na-0-x
```

- Finds labs in the main Stream checkout and every `$WORKTREE_ROOT/stream--*` worktree. For each lab it shows the copy with uncommitted changes, else the main checkout, else the newest.
- One thin bar: lab picker, open-file tabs, tools. Left: lab sections (Overview, Status, Notes, Evidence, Files, Artifacts, Working, ...) and a file list. Working shows uncommitted changes in the lab's working folder.
- Markdown, CSV and JSONL (as sortable, filterable tables), JSON, diffs and patches, images; HTML runs in a sandbox with scripts off unless ticked.
- Refreshes itself every 3 seconds when the lab's files change. Keys: `/` filter files, Ctrl+K search the lab, `[` `]` switch tab, `w` close tab, `t` hide the list, `+` `-` text size.
- Read-only, 127.0.0.1 only, rejects other Host headers and paths outside the lab. Standard library only.
