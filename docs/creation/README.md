# How STREAM was created

- [`analysis/`](analysis/): the reasoning, step by step, as it happened in the design conversation (17 documents).
- [`../overview/`](../overview/): the documents the conversation produced, exported to markdown.
- [Foundations and sequential realization of logic](review/16-foundational-design-synthesis.md): the recent primitive analysis, reader/kernel dialogue, candidate seed language, technical deductions, and open design obligations.
- [`review/`](review/): the complete published review collection, including the codeable plan, detailed seed proposal, and conversation coverage audit.
- [`process/`](process/): chronological work logs and exploratory probes, kept distinct from review notes and specifications.
- The two records below.


Copies of two records from the design work, taken from
[`babbworks/ww-standard`](https://github.com/babbworks/ww-standard) at commit
`1c92a11` (branch `claude/stream-logging-handover-5juejo`), where the design
documents still live in `proposals/stream-journal/`.

| File | What it is |
| --- | --- |
| [`HANDOVER.md`](HANDOVER.md) | Where the design and the implementation stood, the agreed vocabulary and decisions, open decisions and next steps. |
| [`LINEAGE.md`](LINEAGE.md) | The lineage register: every change to a term or to how records are coded, traced to the line it changes. |
| [`lineage/lineage.json`](lineage/lineage.json) | The register's data, from which `LINEAGE.md` is generated. |
| [`lineage/lineage.py`](lineage/lineage.py) | The tool that checks the register and regenerates `LINEAGE.md`. |

Paths in these files, such as `proposals/stream-journal/…` and `stream/…`,
are paths in `ww-standard`. In this repository, `stream/…` is the top level.
The register is still edited and checked in `ww-standard`. `lineage.py`
only works from there: its pinned links point into `ww-standard` and its
sibling repositories, and the coding examples are checked with the Python
trial in `proposals/stream-journal/reference/`. Run from this repository,
`check` reports those links as problems. These copies are a snapshot.
