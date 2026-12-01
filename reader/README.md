# Readers

A reader is working software that reads a STREAM log under a spec version: a
kernel, and whatever surrounds it (a terminal, a web reader). This folder holds
each reader as its own codebase, its register and its recorded test runs.

| Path | What it is |
|---|---|
| `index.json` | The register: every variant, its revisions, the specs each targets and the runs that show it conforms |
| `<variant>/` | The current source of one variant, such as `python/`. Nothing else lives here |
| `evidence/<variant>/` | Recorded test runs: `runs.jsonl` plus each run's output |

## Variants and revisions

| Term | Meaning |
|---|---|
| **Variant** | A different implementation: the Python reader, a faster second one, a Rust one. Its own folder under `reader/` and its own register entry. |
| **Revision** | A step within one variant: `r1`, `r2`, … Each is a register entry. Only the newest is in the tree. |

Past revisions are not copied. A revision is kept by its git tag
(`reader-<variant>/<id>`, for example `reader-python/r1`), by the labs that
produced it (labs are frozen records) and by its register entry. Set `tag`
once the tag exists. A genuinely different approach is a new variant, not a
revision.

## Pairing a reader with a spec

A reader and a spec version are not paired one to one. A revision states two
separate things:

- **targets:** the spec versions it is built against, each with the SHA-256 of the exact spec file. The reader keeps a copy in `<variant>/spec/`, hashed in `SOURCES.sha256`.
- **conformance:** a recorded run that passed, per target, with the vector and test counts. Only a recorded run turns "targets" into "conforms".

`record.py reader check` fails when the spec copy inside a reader does not
match its target hash or a conformance run is missing or failed, and warns
when the canonical spec file in `spec/versions/` has moved on since the
revision was built from it. A moved spec means the reader needs a new
revision, or a new run, not a silent change.

## Testing

```sh
python3 design/tools/record.py reader test python --by <author> -- sh -c \
  'python3 -I run_vectors.py && python3 -I -m unittest discover -s tests'
python3 design/tools/record.py reader check
```

`reader test` runs the command in `reader/<variant>/`, then records the run
under `reader/evidence/<variant>/`: who ran it, the commit, whether the
reader's files had uncommitted changes, a hash of the files under test, the exit
code and the output, with machine paths replaced. Never edit `evidence/` by
hand. A run no longer counts for the current revision once the reader's files
change; run it again.

## Adding a revision

1. Change the reader's files (usually from a lab; promote what the lab learned, see `spec/versions/README.md`).
2. Commit, then run `reader test` as above.
3. Add a revision to `index.json`: new id, the labs behind it, `targets` with the spec hash, `conformance` with the run id. Set the previous revision to `superseded` and `supersedes` to its id.
4. `reader check`, then tag the commit once it is on `main`.

## Adding a variant

Make `reader/<name>/` with its own README, tests and a copy of the spec files it
reads, and add a register entry with revision `r1`.
