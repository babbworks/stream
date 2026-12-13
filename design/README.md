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
| `register/` | Element index, authors and tools (more tables are planned, below) |
| `outside-comparisons/` | Outside Comparisons Register: imported sources, tagged observations and deduplicated suggested work from comparing outside mathematical, scientific and philosophical material with Stream, with the comparison documents and template. Research guidance, never normative; see its README, uniform `METHOD.md`, and the two postures in `RESEARCH-METHOD.md` |
| `synthesis/` | Outside-concept synthesis: canonical concept register, Phase 5 crosswalk, fuse-tracking decision/cost/test sheet, generated gen-spec re-mine view. Research guidance, never normative; see its README and `outside-comparisons/METHOD.md` |
| `kernel-explorations/` | Kernel Explorations Register: owner- and agent-posed structural kernel questions not yet a lab or decision, with options, invariants and settling tests. Research guidance, never normative; see its README |
| `mathematical-atlas/` | Baseline enumeration of Stream's mathematical spaces: mapped and incomplete spaces, primitive computations with reproducible scripts and data. Lab/baseline standing, never normative; see its README |
| `frame-fence/` | Frame fence isolation analysis: auth/obs partitions, reported grant/reserve/promotion leaks, isolation options. Analysis map, never normative; see its README |
| `verb-table/` | Draft 128-row Verb Table working table: naming attempts 1/2, agreement, signatures and examples still undefined, affirmation gate toward Verb Table v1. Draft standing, never normative; see its README |
| `state-authority-map/` | Baseline map of state objects, relation/phase transitions, invariants, authority operations, refusal families and gaps, with evidence and finding rows. Map standing, never normative; see its README |
| `phase-pairing/` | Phase pairing analysis: begin/end/sample/instant with pending, direction, frame and relation; reproducible probes, options, recommendation and settling vectors. Analysis standing, never normative; see its README |
| `wire-time-analysis/` | Wire and time proposal evidence: header check options/vectors, encoding census, corruption/seal limits, anchor/validity/cadence/sample probes. Proposal standing, never normative; see its README |
| `init-sketch/` | STREAM init sketch: kernel constitution in C, three-page image set, transcription and initiation-to-Reader/profile sequence. Proposal standing, not adopted, never normative; see its README |
| `sessions/` | Dated session notes: state at a pause or pivot, decisions, queued and parked work. Standing record, never normative; see its README |
| `findings-inventory/` | Amendment-basis inventory of all findings: batches A-G, dedup clusters, options, recommendations, settling vectors, decisions queued. Basis standing, never normative; see its README |
| `registers/findings.csv` | Findings Register: uniform capture of minute findings, unprobed areas, corrections and design questions between discovery and disposition. Standing record, never normative; see `registers/findings.md` |
| `visual-reference/` | Selected visual archive: seed-math and architecture diagrams, symbol-layer specimens, Sumer material, with a file-by-file classification of the 64-file archive branch (landed, held large media/print masters, duplicates, unidentified provenance). Standing reference, never normative; see its README |
| `../reader/` | Each reader as its own codebase, its register (`index.json`) and recorded test runs; see its README. Tested with `record.py reader test`, checked with `reader check` |
| `../spec/versions/` | The register of spec versions and subversions and the spec texts; see its README. Checked by `design/tools/spec_register.py` |
| `specs/`, `plans/` | Approved designs for the record's own tooling, and how to build them |
| `tools/record.py` | Builds the element index; creates, checks and publishes labs |
| `tools/stream-inventory.py` | Writes the inventory |
| `tests/` | Checks for the index, the prose, the inventory and the record tool |

Labs have their own folder, [`labs/`](../labs/), at the repository root.

## Working here

1. Edit the files in this repository.
2. Rebuild the element index after changing marked elements or questions:
   `python3 design/tools/record.py elements build`. Every question needs an
   explicit id; never change an existing one. Then check:

   ```sh
   python3 -m unittest design.tests.test_design design.tests.test_inventory \
     design.tests.test_elements design.tests.test_labs design.tests.test_working \
     design.tests.test_engage design.tests.test_evidence design.tests.test_status \
     design.tests.test_publish
   ```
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

## Labs

A lab asks a question. Its folder, `labs/<date>-<title>-<author>/`, holds only
what it changed and produced, tied to an exact commit on `main`. Run
`python3 design/tools/record.py lab <command> -h` for any command.

| Command | Does |
|---|---|
| `lab new "<title>" --question … --author …` | Creates the folder with its agent guidance |
| `lab open <id>` | Builds the working folder: the base plus the lab's files |
| `lab save <id>` | Captures what differs from the base into `files/` |
| `lab test <id> --by <author> -- <command>` | Runs it there and records the evidence |
| `lab note`, `lab attach` | Adds an observation or a file |
| `lab engage <id> <ref> --how …`, `lab find <words>` | Records and finds what the lab touched |
| `lab status <id> <status> --by …` | Adds a status row; only the owner accepts or rejects |
| `lab index` | Rewrites `labs.csv` and `engagements.csv` |
| `lab check [<id>]` | Runs every rule and writes nothing |
| `lab publish <id>` | Checks, then freezes the lab; it is published when merged to `main` |

No command commits, pushes or fetches. Labs never create GitHub releases.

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
on GitHub, made after the candidate designs have been reviewed.

Decided by the owner (`peers8862`) on 2026-11-29:

- A letter after a version number names an alternative to what exists. The
  convention applies across the company's work.
- **v0** is to be a folder assembling the considerations, goals, intentions and
  design ideas that helped generate Stream. It has not been assembled.
- **v0a** replaces the earlier `v1` label. Nothing exists at v0 yet for it to be
  an alternative to.

On 2026-12-01 the owner approved rewording the prose. Where "version 1" meant
what the Rust build does, it now says "the 24 November Rust build". It still says
"version 1" where it names the kernel or its descriptor, including quotations
from `spec/kernel.descriptor`: changing the descriptor would make a new kernel.
Headings that were reworded keep their earlier link addresses.

## Planned register

Approved in outline on 2026-11-29. `index.csv`, `elements.csv`, `authors.csv`
and `tools.csv` exist; the element table does not yet carry labels or issues.
The rest is not built.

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
