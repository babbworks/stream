# Spec versions

Every published version of the STREAM specification is one entry in
[`index.json`](index.json). The Spec page on the website (Stream, Spec tab) is
built from this register and the files it names. Nothing is entered on the
website by hand.

## Versions, subversions and revisions

Three different things, kept apart on purpose.

| Term | What it is | Where it is recorded |
|---|---|---|
| **Version** | A specification that stands on its own, such as `v0a` or `v0.1b`. One register entry and one source file each. | `index.json` |
| **Subversion** | A lettered step within a line: `v0.1b` is the second step of line `v0.1`. A subversion is a version in its own right, with its own entry. | `index.json`, linked by `supersedes` |
| **Revision** | A change to the text of one version before it is frozen, written as a numbered round. | The file's `Version` line and git history |

Rules:

- **Naming.** An id is `v` plus the line (`0`, `0.1`) plus an optional letter (`a`, `b`). Letters ascend. Use letters, digits and dots only; the id becomes part of page anchors and links.
- **Order.** The page lists versions newest first, in the order they appear in `index.json` reversed, so add new entries at the end. `supersedes` names the one version a new one replaces. It never rewrites the older version.
- **Never delete or rewrite an older version.** A superseded version stays readable, with its state changed to `superseded` only when the owner decides.
- **When to start a new subversion.** When the change alters what a conforming reader must do (a new or changed rule, header or refusal code). Wording fixes and additions that match what the kernel already does are revisions.
- **Revisions** are numbered rounds, noted on the file's `Version` line (for example "revised round 12"). Choices a revision proposes go in the file's own choices table, marked proposed until the owner decides.
- **State is separate from text.** Whether a version is a draft, under consideration, adopted or released is a decision recorded in `index.json`, never inferred from the text or from a lab's status.
- **Labs.** A version lists every lab that produced or revised it. Labs are published records and do not change; the version file is where the text evolves.
- **`default`** in `index.json` is the version the page opens on.

## Promoting lab work into the spec

A lab does not need to be accepted or rejected. What matters is which of its
findings are offered for the next revision or subversion, and on what
evidence. That is the **promotion queue**, [`proposals.csv`](proposals.csv): an
append-only table. Every change is a new row; the latest row for an id is its
state.

```sh
python3 design/tools/record.py lab promote <lab> <ref> --kind rule --target 'spec:v0.1b#5.6.1' \
  --summary '…' --by <author> --evidence <run id>
python3 design/tools/record.py proposal list [--state proposed]
python3 design/tools/record.py proposal state p-001 queued --by <author> --evidence <run id>
python3 design/tools/record.py proposal state p-001 adopted --by peers8862 --in v0.1b@13
python3 design/tools/record.py proposal check
```

| Field | Meaning |
|---|---|
| `lab`, `ref` | The lab and what in it (a file, a note, a decision). The lab is never changed |
| `kind` | `rule`, `choice`, `wording`, `vector` or `code` |
| `target` | `spec:<version>[#section]` or `reader:<variant>` |
| `state` | `proposed`, `queued`, `adopted`, `declined` or `superseded` |
| `evidence` | Passing runs from the lab's own evidence. `queued` and `adopted` need at least one |
| `adopted_in` | `<version>@<revision>` or a reader revision, set when adopted |

Only the owner can set `adopted` or `declined`. Anyone with a registered author
id can propose and queue. A reader revision, or the next spec revision, takes
its changes from the `queued` and `adopted` rows for its target. The choices
the spec lists as "proposed, not yet decided" are rows here (`p-001` to `p-005`
for round 12).

## What a version says about itself

The page shows these facts at the top of every version.

| Field | Meaning |
|---|---|
| `status` | `draft`, `under-consideration`, `adopted`, `released` or `superseded` |
| `labs` | Ids of labs in `labs/` that produced or revised it (empty: it predates labs) |
| `release` | A release id from `releases/` once it ships in one, else `null` |
| `issues`, `discussions` | `{ "title", "url" }` links to GitHub issues and discussions about it |
| `supersedes` | The `id` of the version this one replaces, or `null` |

`status` is a judgement the owner makes. It is never inferred from a lab's
status. `released` needs a non-null `release`, and a version with a release
may not be `draft`.

## Adding a version

1. Put the text in `spec/versions/<id>.md` (Markdown, one `#` title, numbered
   `##` parts). A text-only spec, such as the kernel descriptor, may stay where
   it is: name its path in `source` and set `format` to `text`.
2. Add the entry to `index.json`. Keep older versions; never delete one.
3. Check it: `python3 design/tools/spec_register.py check`.
4. After the change is on `main`, sync the website: `scripts/babb-home sync stream`.

A new revision of a version edits its file and says so in the file's own
`Version` line. A change of state edits the entry in `index.json`.
