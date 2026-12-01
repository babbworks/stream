# Lab page generator

`generate_lab_page.py` (Python, standard library only) reads a Lab folder
(`lab.json`, `README.md`, `status.csv`, `files/` or `files.csv`,
`artifacts/`, `evidence/` + `runs.jsonl`, `notes/`, `data/`) and emits one
self-contained HTML page per Lab plus an `index.html`, in the section order
from `labs/2026-11-30-primitives-verbs-lineage-muse/notes/stream-lab-page-routine.md`:
header/status banner, question, README, files, artifacts, evidence, notes,
engages, decisions, data.

- Deterministic: same input gives the same output. No timestamps are generated.
- Read-only: it never writes into a Lab folder.
- Re-runnable: when new materials land in a Lab, run it again and the page
  updates in place.
- Fails loudly (exit 2) on a missing/unreadable `lab.json`, a `lab.json`
  missing required fields or with a non-40-hex base commit, a lab id that
  does not match its folder name, or any unreadable file.
- Artifact HTML files are listed with size + SHA-256 and linked by relative
  path from the generated page to the Lab folder (computed from the output
  directory, so the pages work wherever they are generated). They are not
  embedded.

## Re-run (in this repo)

```sh
python3 design/tools/generate_lab_page.py \
  labs/2026-11-29-unfolding-kernel-muse labs/2026-11-30-primitives-verbs-lineage-muse \
  --out-dir docs/labs/lab-pages
```

The generated pages live in `docs/labs/lab-pages/` (see its `index.html`).

## Origin

Workspace-side implementation, built 2026-12-01 because no such script
existed: the routine design is a design only, and no generator exists in
`design/tools/`. The routine design still proposes the babb-home generator
(`build-lab-pages.py`, run by `sync stream`, writing under
`standards/stream/labs/<lab-id>/`) as the publishing home; this script does
not replace that decision, which is still the owner's (routine open
questions 1–5).

## Known limits

- The built-in Markdown converter is small (headings, paragraphs, lists,
  code, tables, links, bold/italic). Lab prose needing richer rendering
  should be read in its `.md` source.
