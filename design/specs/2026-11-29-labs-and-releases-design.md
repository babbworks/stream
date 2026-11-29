# Labs and releases: design

Status: approved by `peers8862` on 2026-11-29, including the points marked
(proposed). Points marked (open) are still unanswered.
Plan: [`design/plans/2026-11-29-stream-labs.md`](../plans/2026-11-29-stream-labs.md).

Amended 2026-11-29 on the owner's word: `peers8862` is the author of all the
existing work in section 13, and the author id links to the GitHub account of
that name (`design/register/authors.csv`). Phases 0 to 2 are built.

Marks used below: **(decided)** the owner approved it; **(proposed)** the
drafter's call, open to correction; **(open)** needs the owner's answer.

## 1. Intent

STREAM needs two different things that must not be confused.

- A **lab** is a piece of work that asks a question: it alters files, makes
  something that explains an idea, or gathers evidence. Failed labs are kept,
  because they help find the next answer.
- A **release** is a published version of the standard. Version Alpha is the
  first.

The owner needs to work on variations next to the main files, on one machine,
and readers need to see and download exactly what a lab did. Stream is the
owner of this record; the website only shows it.

## 2. Goals, non-goals, anti-goals

Goals:

- Create a dated, authored lab folder with agent guidance in one command.
- Keep only what a lab altered or produced, tied to an exact starting point.
- Attach evidence that says which files it tested.
- Say what a lab engaged by referring to the project's indexes.
- Produce release notes from the record without writing them by hand.

Not in this design: hosted execution of labs; GitHub issue and discussion
integration (owned by separate work); the rest of the design register (links,
figures, sources, attribution); changing existing labels.

It would be a failure if a rejected lab could vanish, a published lab could
change unnoticed, or a release depended on files it does not contain.

## 3. Approaches considered

| Approach | Trade-off | Verdict |
|---|---|---|
| A branch per lab | Cheap and familiar, but variations are invisible beside main, readers need branch names, and this repository deletes branches on merge | Rejected |
| A full copy per lab | Easy to browse and run, but hides what changed and duplicates unchanged files | Rejected |
| A folder per lab holding only changes, evidence and artifacts | Shows exactly what was done; needs an exact base to rebuild | **Chosen (decided)** |
| A separate labs repository | Keeps main small, but splits the record from the design | Rejected |

## 4. Rules (decided)

- A lab may record an exact commit as its base. This is an exception to the
  rule that links follow the default branch.
- Labs never create GitHub releases. Releases are for versions only.
- Builds and labs are named with a date and an author.
- Rejected work stays on record and can be viewed.
- The website shows no personal name for the owner; the record cites
  `peers8862`.
- Only the owner changes a version or a state of the standard.

## 5. Names

`YYYY-MM-DD-<short-title>-<author>`, lowercase, words joined by hyphens, for
example `2026-11-24-rust-kernel-peers8862`. The date is the day the work was
created. The author is who did the work: `peers8862`, `claude`, `muse` or
another registered id. The website shows an agent's work as title, date and
author ("Relocation · 30 Nov 2026 · Claude"); for `peers8862` it shows the title
and date only.

An id never changes once published.

## 6. Where things live

```
labs/
  index.csv          sheet-set listing of the three tables below
  labs.csv           generated: one row per lab
  engagements.csv    generated: lab, reference, how
  status.csv         append-only: date, lab, status, by, learned
  <lab-id>/
releases/
  <release-id>/
tools/               tools as they are populated, with a README
design/
  register/elements.csv    element index (section 14, phase 0)
  register/tools.csv       tool register
  tools/record.py          the commands in this document
```

**(proposed)** Commands live in `design/tools/record.py`, standard library
Python, run as `python3 design/tools/record.py <lab|release> <command>`. It is
separate from the `stream` program the Rust code builds. Root `tools/` holds
product tools; `design/tools/` holds tools that keep the record.

## 7. The lab folder

`lab new` creates all of it, so every lab has the same shape.

```
labs/<lab-id>/
  AGENTS.md      guidance for any agent working on this lab
  CLAUDE.md      one line: @AGENTS.md
  README.md      the readable account: question, what was done, what was learned
  lab.json       the description (section 8)
  files/         only new or changed files, at the same paths as the repository
  artifacts/     interactive pages, diagrams and other things that explain
  evidence/      recorded runs and observations
  notes/         later additions, allowed after publication
```

Empty folders hold a `.gitkeep`, which is never counted as lab content.

### Agent guidance, written into each lab

```markdown
# Lab <lab-id>

Question: <question>
Base: <base>
Working folder: <path>

- Read `design/README.md` first.
- Change files in the working folder, never in `files/`. Run
  `record.py lab save <lab-id>` to capture them.
- Run every test through `record.py lab test <lab-id> -- <command>`.
  Never write or edit anything in `evidence/` by hand.
- Record what you touched with `record.py lab engage`.
- Keep failed attempts. Say what each one showed in `README.md`.
- Put no secrets, personal data or paths from this machine in the lab.
- Do not mark a lab accepted or rejected unless the owner decided it.
- A published lab does not change. Add to `notes/` or start a new lab.
```

## 8. `lab.json`

```json
{
  "id": "2026-11-30-relocation-claude",
  "title": "Relocation",
  "question": "Can a mark move between boundaries without new constructors?",
  "author": "claude",
  "created": "2026-11-30",
  "kind": "changes",
  "base": { "commit": "<40 characters>", "from": null },
  "removed": [],
  "engages": [
    { "ref": "element:unfolding-kernel-containment", "how": "tests" }
  ]
}
```

- `base.commit` is always a full commit on `main`. `base.from` records how it
  was chosen: `null`, a release id, or a published lab id.
- A base of another lab means that lab's base with its files applied, then
  this lab's files; `base.commit` is that lab's base commit.
- A lab with no files and a release base points straight at that version.
- `kind` is `changes`, or `in-place` for work that lives at paths on `main`
  (see section 13). An in-place lab has `paths` instead of `files/`.

Status is not in `lab.json`. It is the latest row for the lab in
`status.csv`, so a later decision revises the reading without rewriting the
lab. Statuses: `open`, `accepted`, `rejected`, `deferred`, `withdrawn`,
`superseded`. `rejected` requires `learned`.

**(proposed)** An author may mark their own lab `withdrawn` or `deferred`.
`accepted` and `rejected` record the owner's decision (`by` is `peers8862`).

## 9. Engagement

References resolve against indexes, and an unknown one is refused.

| Reference | Resolved from |
|---|---|
| `element:<id>` | `design/register/elements.csv` |
| `section:<id>` | `design/stream.json` |
| `file:<path>` | the base commit or the lab's own files |
| `tool:<id>` | `design/register/tools.csv` |
| `lab:<id>` | `labs/labs.csv` |
| `release:<id>` | `releases/` |

`how` is `tests`, `changes`, `demonstrates` or `uses`. Changed files are added
automatically as `file:` references with `changes`. `lab find <words>` searches
the indexes. When a changed file is listed as a source of a design section,
the command suggests that section and leaves the choice to the author.

## 10. Working on a lab

Commands run from the checkout that holds the lab's folder. The working folder
holds only the files being worked on.

| Command | Behaviour |
|---|---|
| `lab new <title> --question … --author … [--base …]` | Creates the folder. Base defaults to the current `origin/main` commit |
| `lab open <id>` | Creates the working folder `~/work/stream-lab--<id>`: a detached checkout of the base with the lab's files applied. Refuses to overwrite uncaptured edits |
| `lab save <id>` | Makes `files/` and `removed` equal to the working folder's differences from the base. Ignored files are skipped; symbolic links are refused |
| `lab engage <id> <ref> --how …` | Adds a reference |
| `lab test <id> -- <command>` | Saves, runs the command in the working folder, records the run |
| `lab note <id> "…"` | Records a dated observation by a person or agent |
| `lab attach <id> <path> --as artifact\|evidence` | Copies a file in |
| `lab status <id> <status> --by … [--learned …]` | Appends to `status.csv` |
| `lab check [<id>]` | Runs every rule; changes nothing |
| `lab publish <id>` | Checks, then freezes the lab (section 12) |
| `lab index` | Rewrites `labs.csv` and `engagements.csv` |

Build output goes to `~/.cache/stream-lab/<id>` (for Rust,
`CARGO_TARGET_DIR`), so it never enters the lab or fills the checkout.

Commands never commit or push.

## 11. Evidence

`evidence/runs.jsonl` is append-only. Each run records: run id, time (UTC),
who, the command, the base commit, a **state hash** (SHA-256 over the paths and
hashes of the lab's changes at the time), exit code, duration, and the stdout
and stderr files with their hashes.

- A failing run is recorded the same way as a passing one.
- If files change after a run, the run stays and is shown as being of an
  earlier state.
- At capture, the working folder, lab folder and home folder are written as
  `<work>`, `<lab>` and `~`. The run records how many replacements were made.
- A run that changes the lab's files is flagged.

This follows the practice already in `experiments/mark-boundary/process/`.

## 12. Publishing and permanent access

`lab publish` refuses unless all of these hold:

1. The base commit is on `origin/main`.
2. `files/` matches the working folder, when one exists.
3. Every reference resolves.
4. The lab has at least one recorded run, artifact or written account.
5. Every recorded output matches its hash.
6. No symbolic links, likely secrets or machine paths are present.
7. **(proposed)** The lab folder is 5 MB or less.

It then writes:

- `files.csv`: path, change (`new`, `changed`, `removed`), hash, base hash.
- `changes.patch`: every difference from the base, usable with `git apply`.
- `published.json`: the date and a hash of every other file in the lab.

Publication takes effect when the folder is merged into `main`. From then on
`lab check` fails if a hashed file changes or disappears. Only new files under
`notes/` may be added. The checker also fails if a base commit is no longer on
`main`.

Readers get:

| Need | How |
|---|---|
| Read | The lab's folder, and a website page showing each file's original, altered version and differences |
| Download | A zip built by the website: the lab alone, or base plus changes |
| Run | `lab open` in any clone |

Everything required is plain files in Git, so any clone holds the full record.

## 13. Existing work

Indexed where it is. Nothing moves, because published links point at it.

| Lab | Base | Paths | Note |
|---|---|---|---|
| `2026-11-24-rust-kernel-peers8862` | `4f086998c49dae31d4f8193828734ecdf12feaf0` | `crates/`, `Cargo.toml`, `Cargo.lock` | The Rust build, one of the first lab tests |
| `2026-11-28-mark-boundary-peers8862` | `1dc156307d5f6f912aa41b2513c60917f1254e0c` | `experiments/mark-boundary/` | |
| `2026-11-28-header-labs-peers8862` | `88e523e036cd0ffaf11cee5c651edb348d7896c0` | the files in `docs/labs/` at that commit | Later work added to `docs/labs/` has its own lab |
| `2026-11-29-unfolding-replies-peers8862` | merge of pull request #7 | the eleven files it added | |

`web/` is registered as a tool made by the Rust lab, not as part of the
standard. The interface mock-ups are registered as tools too.

The `mark-boundary` process logs already contain paths from the owner's
machine. An in-place lab is exempt from rule 6 for files that were public
before it was indexed; the check reports them.

The design's earlier "In v1" labels were relabelled `v0a` by the owner on
2026-11-29, after that record existed. A build is still not a version.

## 14. Order of building

0. **Element index.** Write explicit ids for the question elements whose ids
   now come from heading text, keeping each id as it is, and generate
   `elements.csv` from the prose marks.
1. **Labs:** `new`, `open`, `save`, `engage`, `test`, `note`, `attach`,
   `status`, `check`, `publish`, `index`.
2. **Existing work:** index section 13 and register tools.
3. **Website:** lab pages, rejected-work view and downloads, in babb-home,
   coordinated with the Labs tab work already under way there.
4. **Releases** and the Alpha blockers in section 16.

Each phase has tests that build a temporary repository and exercise every
refusal in this document.

## 15. Releases

### Contents

The file list is the version's `documents` in `design/stream.json`, each with a
role: `required`, `supporting` or `optional`. Alpha is added as a version with
this list. The earlier `v1` entry was relabelled `v0a` by the owner on
2026-11-29.

| Alpha contents | Role |
|---|---|
| `spec/kernel.descriptor` | required |
| `spec/conformance/` | required |
| Pack format page | required, once it stands alone |
| `packs/si-units@1.pack` | required |
| `packs/agent-ops@1.pack` | optional |
| `tools/` | supporting; a README until populated |
| `design/` | supporting: reasons and open questions |
| Run form page | left out until it stands alone |

No implementation is required for a release.

### Release folder

```
releases/<release-id>/
  intro.md        written by a person: what this release is, known gaps
  manifest.json   generated: id, commit, kernel hash, pack hashes, every file with role and hash
  NOTES.md        generated; never edited
  evidence/       recorded conformance runs
```

### Notes are generated

`release notes <id>` builds `NOTES.md` from one commit, so the same commit
always gives the same notes:

1. `intro.md`.
2. Contents with hashes, from the manifest.
3. Files added, changed and removed since the previous release.
4. Labs published since then, with status and what was learned.
5. Open questions, from the design prose.
6. Proposed, new, rejected and deferred work. Until the register records
   these, section states from the design index, and the notes say so.
7. Evidence: which builds ran the conformance cases, by whom, when, with what
   result.

### Commands

| Command | Behaviour |
|---|---|
| `release check <id>` | Lists blockers: missing files or licence, pages that defer to code, links to files outside the release |
| `release test <id> --build <lab-or-tool-id> -- <command>` | Records a run against the release's file hashes |
| `release notes <id>` | Writes the notes and manifest |
| `release build <id>` | Makes a zip of only the release files, manifest, notes and licence, in `~/.cache/stream-release/<id>/` |
| `release publish <id>` | Creates the tag and the GitHub release with the zip attached. Runs only on the owner's instruction for that release |
| `release verify <id>` | Confirms the tag and files still match the manifest |

The release folder is committed to `main` after the tag; its manifest names the
tagged commit.

Release ids are `alpha-1`, `alpha-2` and so on; the first is shown as Version
Alpha. A tag is never moved. A fix is a new release. GitHub's automatic source
download holds the whole repository, so the notes name the attached zip as the
release.

Alpha makes no compatibility promise about later versions. Each log names its
kernel by hash, so an old log still identifies what reads it.

## 16. Testing packs

| Level | Question | Today |
|---|---|---|
| File | Does it parse, is each line canonical, does its hash match the manifest? | The parser checks form; no manifest yet |
| Adoption | Is it accepted, accepted twice, refused on conflict, without authority, or with missing bytes? | A Rust test adopts both shipped packs; another checks a conflicting redefinition using an inline pack. No conformance case involves a pack |
| Meaning | Do conversions, profile requirements and view bindings behave as declared? | No code found that reads `equals`, `pairs_by`, `requires`, `reads` or `method` |

For Alpha:

- Add language-independent conformance cases, each a log with its stored pack
  and an expected outcome: adopted; pack bytes missing; pack bytes altered;
  conflicting declarations. First confirm what a reader can detect on opening
  and verifying a log. The Rust conformance test currently expects exactly six
  cases and must change with them.
- State in the notes that conversions, profile rules and view bindings are
  declared and not enforced. They get tests when something enforces them.

## 17. Alpha blockers

1. No licence file, although `Cargo.toml` says MIT. **(open)** Which licence
   for code, and which for written specification?
2. `spec/loom/LOOM-PACK-FORMAT.md` and `spec/loom/LOOM-RUN-FORM.md` both say
   that where the Rust code and the page disagree, the code is right. A release
   cannot defer to code it does not contain. Rewrite the pack format to stand
   alone; rewrite the run form or leave it out.
3. Mark the pack format page's Loom section as proposed.
4. `tools/` needs its README.
5. Pack conformance cases (section 16).

## 18. Protecting `main` (open)

A lab's base and a release tag are only as durable as the commits they name.
`main` is currently unprotected, so a forced push or a deletion could remove
those commits. Blocking those two actions leaves ordinary pushes and merges as
they are. The checker detects a lost base but cannot restore it.

## 19. Left to the builder

File layouts inside `record.py`, exact column order beyond what is named here,
the patterns used to spot secrets, and wording of messages.
