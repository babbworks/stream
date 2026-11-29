# STREAM design: the standard's standing record

`design/` is the versioned, ongoing record of the whole STREAM standard: what
exists, how it relates, its status, who asserted or approved it, and the
earlier designs that led to it.

"Design" is meant in that total sense, not as visual design or one document.
Source material stays where it is made (`spec/`, `docs/`, `crates/`,
`packs/`, `web/`, `experiments/`) and `design/` points to it. The Design page
on the website is one view of this record. `babbworks/babb-home` renders
copies of these files and is never where they are edited.

## Contents

| Path | What it is |
|---|---|
| `stream.json` | The design index: sections, their part, version, state, basis, sources and change notes |
| `stream/` | The design prose, one file per section, with marked elements and `### Open questions` |
| `schema.json` | Section anatomy, authoring and voice rules, labels and review procedure |
| `dispositions.json` | Why each assessed file that is not published is held, linked or used as data |
| `inventory.json` | Generated list of tracked files outside `design/`, with hashes and publication status |
| `tools/stream-inventory.py` | Writes the inventory |
| `tests/` | Checks for the index, the prose and the inventory |

## Working here

1. Edit the files in this repository.
2. Check them: `python3 -m unittest design.tests.test_design design.tests.test_inventory`
3. After adding, removing or changing files, regenerate the inventory and
   commit it with the change. The publication register lives in babb-home:

   ```sh
   BABB_HOME=/path/to/babb-home python3 design/tools/stream-inventory.py . --write design/inventory.json
   ```

   New files must be tracked (`git add`) before they are listed.
4. After the change is on `main`, update the website's copies from a babb-home
   checkout:

   ```sh
   scripts/babb-home sync stream
   scripts/babb-home sync stream --check
   ```

The sync copies `stream.json`, `stream/*.md` and `schema.json` byte for byte
and rebuilds the website's Stream visuals. It refuses a checkout that has
uncommitted changes or is not level with `origin/main`. The dispositions,
inventory and inventory tool live only here.

`tests/test_design.py` has a twin in babb-home that also checks the built
website pages. Keep the shared checks the same and say so in the pull request
when either changes.

## Standing rules

- Only the owner changes a version or a state. The owner records decisions as
  `peers8862`, which is also the account that opens GitHub issues. The website
  shows no personal name.
- Earlier designs stay visible. All candidate designs are to be reviewed
  before a Stream Alpha version is confirmed, so mark an earlier iteration as
  earlier instead of removing or hiding it.
- Differences between design generations and implementations are findings. Show
  them.
- Link to files on the default branch unless the owner asks for a fixed commit.
- A build is not a version. The Rust implementation is built on parts of a
  design version. Implementations and experiments are to be indexed against the
  version, and any changes to it, that they work with.

## Status model

Decided by the owner on 2026-11-29. `schema.json`, the index and the website
still use the earlier labels until the register below is built; in particular
`schema.json` still gives Proposed its earlier meaning (work completed or
paused for comment). That meaning is dropped.

- **Open:** under study and research.
- **Proposed:** an adjustment to a current element. It is *contained* when it
  does not change how other parts interact with the element, and *dependent*
  when other parts must be adjusted too.
- **New:** a new element that creates new outputs for its own sake, or changes
  how other parts operate, or changes how they operate and creates outputs that
  may have nothing using them yet.

What a change is (Proposed or New) is recorded separately from how far it has
got. Work can be **rejected**. Rejected, withdrawn and superseded work stays on
record and can be viewed, because unsuccessful work often informs the next
attempt.

## Versions

No version has been released. The goal is **Version Alpha**, a landmark release
on GitHub, made after the candidate designs have been reviewed. The `v1` labels
in the index, the prose and on the website predate this, mostly describe what the
Rust build does, and have not yet been changed.

## Planned register

Approved in outline on 2026-11-29 and not yet built.

```
design/register/
  index.csv        the tables listed
  elements.csv     one row per element: labels, change, issue, replacement
  links.csv        from, relation, to, basis, evidence
  figures.csv      diagrams and graphics
  sources.csv      every file: publication, earlier or current, Alpha review
  attribution.csv  who asserted, proposed and approved
```

Relations: `follows` (derived from), `uses` (needs its term or form), `about`
(a question), `revises` (a later reading changes an earlier one), `affects`
(requires another part to change), `produces` (creates an output) and
`illustrates` (a figure explains an element). Each link states its basis:
`source`, `analysis` or `owner`. Approving this scheme does not approve the
existing links, which an AI agent asserted and the owner has not reviewed.

GitHub issues are to be linked from the register. No element links to an issue
yet.
