# How STREAM was created

Copies of two records from the design work, taken from
[`babbworks/ww-standard`](https://github.com/babbworks/ww-standard) at commit
`9477d5b` (branch `claude/stream-logging-handover-5juejo`), where the design
documents still live in `proposals/stream-journal/`.

| File | What it is |
| --- | --- |
| [`HANDOVER.md`](HANDOVER.md) | Where the design and the implementation stood, the agreed vocabulary and decisions, open decisions and next steps. |
| [`LINEAGE.md`](LINEAGE.md) | The lineage register: every change to a term or to how records are coded, traced to the line it changes. |
| [`lineage/lineage.json`](lineage/lineage.json) | The register's data, from which `LINEAGE.md` is generated. |

Paths in these files, such as `proposals/stream-journal/…` and `stream/…`,
are paths in `ww-standard`. In this repository, `stream/…` is the top level.
The register is still edited and checked in `ww-standard`, with
`lineage/lineage.py check` and `render`, because its pinned links point into
that repository and its siblings. These copies are a snapshot.
