# Spec versions

Every published version of the STREAM specification is one entry in
[`index.json`](index.json). The Spec page on the website (Stream, Spec tab) is
built from this register and the files it names. Nothing is entered on the
website by hand.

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
