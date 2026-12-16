# STREAM Outside Comparisons Register

Imported mathematical, scientific and philosophical material, compared
against Stream: sources, tagged observations, and deduplicated suggested
work, with the comparison documents behind them in `comparisons/`.

**Provenance:** built and backfilled 2026-12-12 from the Winskel,
polycursion and origami comparisons, on the owner's approval that day; the
two postures below were affirmed by the owner on 2026-12-12; landing in
this repository was prepared 2026-12-12 and executed after Batch C merged.
The owner called the origami document superb and a model for continued
assessments of Stream against mathematical and scientific ideas, with the
direction that observations and suggested tests be logged and tracked even
when the work cannot be carried out yet, so neither is lost. This folder is
the register of record. Registration is not adoption (see Standing).

**Winskel paper copy:** `comparisons/winskel-ictac-2015.pdf` is a third-party
paper — Glynn Winskel, Computer Laboratory, University of Cambridge,
"On Probabilistic Distributed Strategies", ICTAC 2015 — downloaded
2026-12-11 from https://www.cst.cam.ac.uk/~gw104/ICTAC.pdf and included by
owner decision 2026-12-12 for permanence of the record. No licence statement
was found in the copy. Citation and the live link remain primary; the
extracted text is not included. Sha256:
`4c0f88e2904f64d2a3daec807c17c9de325c9ee0ab4225b4d91424563fd3a077`.

**Petri nets paper copy:** `comparisons/grobelna-karatkevich-petri-nets-2021.pdf`
— Grobelna & Karatkevich, "Challenges in Application of Petri Nets in
Manufacturing Systems", *Electronics* 2021, *10*(18), 2305,
DOI 10.3390/electronics10182305 — supplied by the owner 2026-12-12 and
included byte-identical (sha256
`ac2f42135825c634da6c84d0913888c8c45e5478928b77cf0a9c1cf191fcf37c`).
Licence as stated in the PDF itself: Creative Commons Attribution
(CC BY) 4.0, copyright the authors, licensee MDPI. Citation and DOI
remain primary.

## Standing — read this first

- This register is **research guidance / inspiration tracking, never normative**.
  Registration is not adoption. Preservation is not adoption. An analogy is not a
  claim about STREAM, and **no spec change flows directly from a comparison**.
- A confirmed resonance is resonance as language/structure, not a STREAM result,
  unless the row's own evidence says otherwise. An open question is a question.
  An amusing comparison is explicitly *do not build on it*. A divergence/break is
  stated so it is not forced into a match.
- Suggested work that has not been run is a hypothesis/open question, however
  testable it looks. Parked work is not queued work. Done means the row's
  `evidence_or_result` says what settled it; set-aside means deliberately not
  pursued, with the reason preserved.
- Evidence discipline follows the path schema: normative spec rule, owner decision,
  mathematical derivation, source inspection, replay/test observation, formal
  theorem, organizational interpretation, and hypothesis/open question are different
  kinds of evidence. An interpretation never borrows the standing of a normative
  rule or a test observation. Layers are the path-schema layers:
  `combinatorial_mathematical`, `semantic`, `encoding_spec`, `kernel_runtime`,
  `profile_reader`, `organizational`. Test within one layer first; carry upward
  only with an explicit bridge.

Entry point for agents: the Outside comparisons section of `AGENTS.md`.
Uniform protocol: [`METHOD.md`](METHOD.md) — canonical files vs generated
views, intake/source standing, analogy discipline, two postures, concept
extraction, principle-vs-patch classification, recurring-cost accounting,
fuse decision records in `design/synthesis/fuse-tracking.csv`, file updates
by stage, uniform findings, and falsification.
`design/RESEARCH-METHOD.md` ties the two postures below to the L0–L6 layers
and the layer transition gate.

## Two postures — compare as-is, and revisionary (owner, 2026-12-12)

Outside comparisons have **two postures**, affirmed by the owner on 2026-12-12:

- **Posture A — compare as-is** (`posture = compare_as_is`, the default): imported
  mathematical, scientific, or philosophical ideas are assessed against the
  existing STREAM spec and fundamentals as they stand. Most observations and
  probes live here: resonance, divergence, questions, and tests that settle
  something about the current system without proposing to change it.
- **Posture B — revisionary** (`posture = revisionary_candidate`): STREAM's spec
  and fundamentals are **open to minor or major adjustment** in order to gradually
  give shape to a more powerful universal system of logging activities. An imported
  idea may therefore **propose a design-change candidate** — a new view, a new
  derived quantity, a changed duplicate/identity rule, a new primitive — rather
  than only being measured against what exists.

Guardrails, so Posture B does not open too widely. A revisionary candidate is a
**proposal, never a disposition**. Before any such candidate can change anything,
its register row (and the comparison document) must state:

1. **Owner decision required** — disposition is the owner's, through the Decisions
   log / spec-register Backlog gate. No comparison, observation, or register row
   changes the spec, a version, or a state by itself.
2. **Path/evidence discipline** — question and intended capability, starting
   conditions tagged given/derived/spec-required/construction-choice/unknown,
   layer named, evidence tagged, interpretation separated from observed result.
3. **Invariants preserved / broken** — named explicitly (`invariants_at_stake`),
   e.g. replay determinism, append-only log, d-085 view discipline, kernel
   acceptance rules. Breaking an invariant is allowed only as a stated, decided
   break, never as a side effect of an analogy.
4. **Layer** — combinatorial/mathematical, semantic, encoding/spec,
   kernel/runtime, profile/Reader, or organizational. A Reader-view addition is
   not a kernel change and must not be smuggled in as one, or vice versa.
5. **Minor-vs-major classification** (`change_scale = minor / major / unknown`).
   Unknown is honest until assessed; it blocks disposition, not registration.
6. **Reversibility** — how the change could be undone or set aside, in the spirit
   of the Decisions log (set-aside is not rejected; alternatives are preserved).
7. **Settling test/vector** — what probe, vector, lab, or scenario would settle
   whether the candidate helps, stated before adoption (`what_would_settle_it`).

Backfill application: rows default to `compare_as_is` / `change_scale = none`
unless a document explicitly proposes changing a fundamental. At backfill, the
clear case is Winskel Q3 (two-causes-one-entry / identical retry, EXT-OBS-025 /
EXT-WORK-004, scale unknown). A small number of suggested-work rows that would
add a view or derived quantity if pursued are marked `revisionary_candidate`,
`minor`, with invariants named (partial-order view, probabilistic view, fold
distance, paired Reader views, conflict theory). Everything else stays
compare-as-is until a comparison actually proposes a change, at which point the
row is reclassified with the guardrail fields filled in — reclassification is
recorded, not silent.

## Master-overview baseline

Every comparison is made against this small set of documents, or the subset
the source touches, **pinned to a commit** and recorded on the source row
(`master_baseline`). A comparison that does not state its baseline cannot be
audited later, because the spec it was compared against will have moved.

| # | Document | Standing | Use it for |
|---|---|---|---|
| 1 | [`spec/versions/v0.1c.md`](../../spec/versions/v0.1c.md) | Normative draft, current designated spec version | The spec itself: wire format, identities, batches, anchors/grants, quantities, native kernel pipeline, views, conformance. Caveats at the time this set was fixed (2026-12-11): d-093 open; O-rule and case-sensitivity divergences recorded elsewhere. Re-check caveats against the current version register before citing. |
| 2 | [`docs/creation/HANDOVER-2026-12-08.md`](../../docs/creation/HANDOVER-2026-12-08.md) | Working briefing, dated 2026-12-08, goes stale | What was decided and what was next at the v0.1c handover. Best single narrative of that state; re-check its "next" list against current `main` before citing as current. |
| 3 | STREAM Architecture and Work Breakdown (Space, slug `stream-architecture-and-work-breakdown`) | Living synthesis/dashboard; definitive master overview per the owner; not normative text, not a repo file | Orientation: finding things, seeing whole-project status. Cite the underlying repo file, never the Space, for any claim. Orientation baseline yes, citation baseline no. |
| 4 | [`design/README.md`](../README.md) + [`design/stream/`](../stream/) | Design record, versioned; only the owner changes a version or a state | What exists, how it relates, status and lineage, earlier designs, persistent questions with defaults that are explicitly not decisions. Read before changing anything about the standard's content or status. |
| 5 | [`labs/2026-12-05-initialization-synthesis-and-session-robotics-codex/`](../../labs/2026-12-05-initialization-synthesis-and-session-robotics-codex/) | Lab / working paper, not an adopted specification; readiness predicate still open | Initialization questions only: genesis, seed, first activation, what must exist before a first entry. Do not cite for kernel or spec claims. |
| 6 | [`reader/python/README.md`](../../reader/python/README.md) + [`reader/index.json`](../../reader/index.json) | Lab build documentation for the v0.1b reference reader | What a reader does, in checkable detail: reading, viewing, hiding, composing entries. Baseline for v0.1b behaviour; do not cite for v0.1c wire-format or kernel claims. |

Method, not baseline: the path-schema proposal,
[`docs/creation/process/2026-12-11-path-schema-proposal.md`](../../docs/creation/process/2026-12-11-path-schema-proposal.md),
is the organizing method for comparisons — question and intended capability,
starting conditions tagged given/derived/spec-required/construction-choice/
unknown, observed result separated from interpretation and limit, evidence
tags, layer discipline. It is a research-method proposal, not a spec change,
and a comparison is judged by whether it follows the schema, not by whether
it agrees with any content in it. `design/RESEARCH-METHOD.md` records the
layered research method and the two postures in the repo's own terms.

Registers and workbooks (decisions, spec register, test results, labs index)
are companions to this set, cited for what was decided and what is tracked.
They are not overviews and do not replace reading the six documents.

## The three tables

CSV is the source of truth, in the same spirit as the repo's other registers.
Semicolon-separated lists are used inside `comparison`, `source_ids`, and
`observation_ids` fields. Every row points back to the exact comparison document
and section it came from, so any one-liner can be audited against its source prose.

### `sources.csv` — one row per outside source (18 backfill rows + 1 pending + 1 Aaronson-Watrous + 1 Cleve Anaxagoras + 1 Ball symmetry breaking + 1 Recursive Value of Learning claim sheet + 3 OpenAI math summary registrations + 1 Naibo & Seiller = 29)

| Column | Meaning |
|---|---|
| `source_id` | Stable ID, `EXT-SRC-NNN`. Never reused. |
| `comparison` | Which comparison(s) use it: `winskel`, `polycursion`, `origami` (semicolon list). Winskel is one row serving both winskel and polycursion. |
| `citation` | Full citation as verified/stated in the comparison doc. |
| `authors`, `year` | As stated in the doc; `unknown` where the doc does not state them. Do not guess (e.g. the domain-theory lecture author is unverified). |
| `url_or_doi` | URL and/or DOI/arXiv as given. |
| `introduced_by`, `introduced_date` | Who introduced it and when. Origami sources were gathered by web research under the owner's prompt. |
| `read_status` | `read_in_full` / `mapped_from_note` / `bibliographic_only` / `consulted_via_web_full_read_not_claimed` / `abstract_only` (pending comparison, e.g. q-stability EXT-SRC-019). Only Winskel is `read_in_full` at backfill. The other four polycursion sources are `mapped_from_note`. Origami sources were consulted via web; the doc does not claim each was read in full, so neither does this register. |
| `master_baseline` | The master-overview baseline the comparison was made against, with commit where the doc states one (Winskel: v0.1c at `eb09c64`; polycursion: path-schema proposal at `4372512b`, v0.1c commit not stated; origami: commit not stated). Unknown is written as not stated, never invented. |
| `comparison_doc` | Document(s) where the source is compared. |
| `notes` | Verification state, local copies, caveats. |

### `observations.csv` — one row per specific observation (76 rows at backfill; 136 after 2026-12-12 Macauley-Mortveit, Petri, Aaronson-Watrous and Cleve Anaxagoras full reads and trace-diagram commentary; 168 after Ball symmetry breaking; 192 after Recursive Value of Learning; 204 after adaptive networks and domain theory full-read summaries; 254 after adaptive networks and domain theory full comparisons; 280 after Merteuil and app0zai summaries)

| Column | Meaning |
|---|---|
| `observation_id` | Stable ID, `EXT-OBS-NNN`. Never reused. |
| `source_ids` | `EXT-SRC-NNN` row(s) the observation comes from. |
| `comparison_doc`, `section` | Exact document and item, e.g. `M1`, `§4 Q3`, `(c) T4`, `§4 break 2`. |
| `observation` | One faithful line. No row states a stronger claim than its document. |
| `tag` | `confirmed_resonance` / `open_question` / `amusing_only` / `divergence_break`. |
| `layer` | Path-schema layer(s), semicolon list where the doc spans layers. |
| `stream_contact` | The STREAM element, mechanism, or question touched. |
| `path_id` | `PATH-WIN-NNN` / `PATH-POLY-NNN` where the doc states one; blank where it does not. Future comparisons may propose `PATH-EXT-NNN`, marked proposed until adopted as framing. |
| `posture` | `compare_as_is` (default) / `revisionary_candidate` — see Two postures below. |
| `fundamental_touched` | Fundamental the observation could touch, or `none`. |
| `change_scale` | `none` / `minor` / `major` / `unknown`. |
| `status` | `recorded` (backfill default) / `promoted_to_backlog` / `promoted_to_decision` / `set_aside`. Promotion happens only through the owner gate below. |
| `notes` | Limits, cross-references, deduplication pointers. |

Backfill coverage: Winskel contacts C1–C12, divergences 1–7, R1–R3, Q1–Q5, A1–A5;
polycursion source mappings, synthesis and its three components, lattice orders and
limits, nonmonotonic items, T1–T5 dispositions, unreviewed-branch pointer; origami
M1–M10 (plus the open/amusing sub-items inside M4, M5, M6 as their own rows),
E1–E5 framing, and §4 breaks 1–7. `backfill-checklist.md` accounts item by item.

### `suggested-work.csv` — suggested tests/questions, deduplicated (22 backfill rows + 1 pending + 2 PR #41 extraction rows + 1 Macauley-Mortveit row + 3 Petri rows + 3 Aaronson-Watrous rows + 4 Cleve Anaxagoras rows + 3 Ball rows + 2 Recursive Value rows + 5 decision-16 rows + 2 adaptive full-comparison rows + 3 domain-theory full-comparison rows + 3 OpenAI math comparison rows + 4 Naibo & Seiller rows = 60)

| Column | Meaning |
|---|---|
| `work_id` | Stable ID, `EXT-WORK-NNN`. Never reused. |
| `title`, `description` | What the work is, in STREAM terms. |
| `origin_items` | Every document item that suggested it. The replay-order/shorter-trace probe family is **one row** (`EXT-WORK-001`) with Winskel Q4, polycursion T1, and origami E4 all named. |
| `observation_ids` | Observation rows it arises from. |
| `what_would_settle_it` | The result, probe outcome, or decision that closes it — including clean negative results. |
| `prerequisites` | What must exist first (e.g. an independence criterion before swapping entries). |
| `owner_decision_needed` | `yes`/`no` plus exactly what decision, e.g. fold distance: which minimum. Scheduling/triage is distinguished from a design decision. |
| `size` | `S` / `M` / `L` with a brief basis. Estimates, not commitments. |
| `posture` | `compare_as_is` (default) / `revisionary_candidate` — see Two postures below. |
| `fundamental_touched` | Fundamental the work could touch, or `none`. |
| `change_scale` | `none` / `minor` / `major` / `unknown`. |
| `invariants_at_stake` | Invariants preserved/broken, or to be stated at disposition for revisionary candidates. |
| `status` | `parked` / `queued` / `active` / `done` / `set_aside` — see lifecycle. |
| `evidence_or_result` | For done/set-aside rows, what settled it. Blank otherwise. |
| `next_step` | The concrete next action when triaged. |
| `notes` | Deduplication, scope, and standing notes. |

Backfill status breakdown: **20 parked, 0 queued, 0 active, 1 done, 1 set_aside**, plus one post-backfill parked row for the pending q-stability comparison. On 2026-12-12 EXT-WORK-018 was dispositioned done by review/extraction and EXT-WORK-024/025 were added parked from PR #41, giving **22 parked, 0 queued, 0 active, 2 done, 1 set_aside** (25 total).
On 2026-12-12 Macauley & Mortveit (EXT-SRC-003) was read in full via arXiv:0909.1723, adding EXT-OBS-093–102 and parked EXT-WORK-027. The Petri nets source (EXT-SRC-004) was also read in full, adding EXT-OBS-103–116 and parked EXT-WORK-028/029/030, giving **26 parked, 0 queued, 0 active, 2 done, 1 set_aside** (29 total); observations rose to 100. Aaronson & Watrous (EXT-SRC-020) was then read in full, adding EXT-OBS-117–132 and parked EXT-WORK-031–033 (renumbered during merge conflict resolution before landing to avoid collisions with parallel register rows), giving **29 parked, 0 queued, 0 active, 2 done, 1 set_aside** (32 total); observations rose to 116. Cleve Anaxagoras (EXT-SRC-021) was then read in full as OCR allows, adding EXT-OBS-133-151 and parked EXT-WORK-034-037, giving **33 parked, 0 queued, 0 active, 2 done, 1 set_aside** (36 total); observations rose to 135. Copyrighted 1949 text not committed. On 2026-12-12 the owner adopted the philosophical ingestion guidance (EXT-WORK-036 dispositioned done; concise protocol in `AGENTS.md`, full text `comparisons/philosophical-ingestion-guidance-draft.md`, template source-layers section added), giving **32 parked, 0 queued, 0 active, 3 done, 1 set_aside** (36 total); sources and observations unchanged. On 2026-12-12 agent commentary on the KM03 trace-diagram sketch was logged in the trace lab and as EXT-OBS-152, observations rising to 136; EXT-WORK-002 remains parked pending owner judgement and the replay-probe independence criterion. On 2026-12-12 Ball Chapter 1 symmetry breaking (EXT-SRC-022, read in full; book mapped only, CC BY-NC-ND 4.0, PDF not committed) added EXT-OBS-153-184 and parked EXT-WORK-038-040, and extended EXT-WORK-030/035 origins, giving **35 parked, 0 queued, 0 active, 3 done, 1 set_aside** (39 total); sources rose to 22, observations to 168. On 2026-12-12 the owner supplied the whole Recursive Value of Learning message attributed to an X post (EXT-SRC-023, unverified provenance, verbatim text fenced in comparison appendix; math audit found w_lambda formula false as stated for small lambda) adding EXT-OBS-185-208 and parked EXT-WORK-041-042, and extended EXT-WORK-001/007/038 origins, giving **37 parked, 0 queued, 0 active, 3 done, 1 set_aside** (41 total); sources rose to 23, observations to 192. On 2026-12-12 decision 16 full reads completed for adaptive networks (EXT-SRC-002, arXiv v1, licence/published identity unverified) and DTU domain theory lecture (EXT-SRC-005, unsigned, no licence), summary-level docs per owner source rule, adding EXT-OBS-209-220 and parked EXT-WORK-043-047, dispositioning EXT-WORK-020 done, giving **41 parked, 0 queued, 0 active, 4 done, 1 set_aside** (46 total); sources unchanged at 23, observations rose to 204. On 2026-12-12 owner explicitly asked full comparison for adaptive networks (EXT-SRC-002 only, domain theory summary at that pass), adding EXT-OBS-221-256 and parked EXT-WORK-048/049, extending EXT-WORK-001/030/038/043/044 origins, giving **43 parked, 0 queued, 0 active, 4 done, 1 set_aside** (48 total); sources unchanged 23, observations rose to 240. On 2026-12-12 the owner asked for the full domain theory comparison also (EXT-SRC-005, baseline main 5002cfe, stacked on adaptive PR #76), adding EXT-OBS-257-270 and parked EXT-WORK-050-052 (DC1 no-supremum Reader annotation revisionary/minor), extending EXT-WORK-038/046/047 origins, giving **46 parked, 0 queued, 0 active, 4 done, 1 set_aside** (51 total); sources unchanged at 23, observations rose to 254. Nothing adopted.
On 2026-12-12 three OpenAI math manuscripts were registered at summary level on the owner's direction (EXT-SRC-024/025/026, mapped_from_note, papers not read) with parked comparison rows EXT-WORK-053/054/055, giving **49 parked, 0 queued, 0 active, 4 done, 1 set_aside** (54 total); sources rose to 26, observations unchanged at 254. (Counts in this README lagged those rows until reconciled in the Naibo & Seiller pass.) On 2026-12-13 the owner supplied Naibo & Seiller, "Mathematical proofs as algorithms, formalized proofs as programs" (EXT-SRC-027, 21-slide APMP deck read in full, CC BY-NC-ND 4.0, PDF not committed, baseline main `4728683`), adding EXT-OBS-271-290 and parked EXT-WORK-056-059 (DC1 restatement record revisionary/minor, gated on EXT-WORK-056 audit), extending EXT-WORK-001/017/027 origins, giving **53 parked, 0 queued, 0 active, 4 done, 1 set_aside** (58 total); sources rose to 27, observations to 274. Nothing adopted. On 2026-12-15 Merteuil X post (EXT-SRC-028, summary-level, text supplied by owner) added EXT-OBS-291-293 and parked EXT-WORK-060 Reader semantic-topology view, giving **54 parked, 0 queued, 0 active, 4 done, 1 set_aside** (59 total); sources rose to 28, observations to 277. Nothing adopted. On 2026-12-15 app0zai X post on claimed OpenAI tensor-geometry/Kleene argument (EXT-SRC-029, summary-level, unverified, text supplied by owner) added EXT-OBS-294-296 and parked EXT-WORK-061 axis-deletion compression/earn-dimension probe, giving **55 parked, 0 queued, 0 active, 4 done, 1 set_aside** (60 total); sources rose to 29, observations to 280. Nothing adopted.
Nothing backfilled is queued or active, because the owner has not queued it — parked
is the honest state for "not yet, but do not lose it." The done row is polycursion
T4 (changing a link alters later possibilities — already decided spec behaviour,
d-067 and vectors). The set-aside row is probability as kernel work (do not
pursue); its probability-as-view framing is preserved as its own parked row.

## Submitted-source handling (owner rule, 2026-12-12)

Logging a submitted source is a given. Summary/overview and a quick
opinion on relevance are okay by default. Full analysis does **not**
happen by default; it happens only on the owner's explicit ask.
Recorded here and in the Recursive Value of Learning comparison,
which the owner excepted: its full analysis stands.

## ID scheme

`EXT-SRC-NNN` (sources), `EXT-OBS-NNN` (observations), `EXT-WORK-NNN` (suggested
work), numbered in registration order, **stable and never reused**, including after
a row is set aside or promoted. New comparisons append; they do not renumber.
Path IDs (`PATH-WIN-*`, `PATH-POLY-*`, future `PATH-EXT-*`) remain the framing
layer from the path schema and are cross-referenced, not replaced, by register IDs.

Cite register rows by bare id (`EXT-WORK-001`). Do not prefix them with `@`
or write them as Markdown anchor links: concordance reads those forms as citations of
marked elements, and register rows are not marked elements.

## Lifecycle

**Suggested work:** `parked → queued → active → done`, or `→ set_aside` from any
state, with reason in `notes`/`evidence_or_result`.

- `parked` — recorded, not scheduled. The default for backfill and for any new
  suggestion the owner has not triaged. Parked is a first-class state, not a failure.
- `queued` — the owner (or an approved plan) has actually queued it. Only then does it
  mirror into Workwarrior as a task.
- `active` — work is under way, normally as a lab. The row links the lab.
- `done` — settled, with `evidence_or_result` naming the lab, vectors, decision,
  or existing behaviour that settled it. A clean negative result is done.
- `set_aside` — deliberately not pursued (e.g. probability in the kernel, amusing
  comparisons). Set-aside is not rejected-forever: reopening needs an owner
  decision, recorded on the row.

**Observations:** `recorded → promoted_to_backlog` or `promoted_to_decision` only
through the owner gate, or `→ set_aside`. Promotion never edits the observation's
original tag/standing; it adds a link to where it was promoted.

**Sources:** `read_status` only moves toward `read_in_full` when the source has
actually been read in full, in the same pass that updates any affected observations.

## Integration points — existing machinery, nothing new invented

- **When a suggested test runs**, it becomes a **lab entry** (`labs/` via
  `record.py lab`, preservation-is-not-adoption standing), and the work row moves
  to `active`/`done` linking the lab. Probe results are replay/test observations.
- **When a result bears on the spec**, it enters the **spec-register Backlog**
  (BL rows) or the **Decisions log** (`spec/decisions/`, d-NNN) **only through the
  owner gate**. A comparison, observation, or register row never changes the spec,
  a version, or a state by itself. Only the owner changes a version or a state.
- **Research register:** `design/registers/stream-research-register` holds
  outside sources, lineage and adoption status. This register holds what
  comparisons observed and suggested, cross-referencing sources by bare id.
  Distinct jobs, neither adopts anything, and workbook edits remain
  serialized through one integration owner. Adding research-register rows
  for a compared source is a separate workbook edit, not part of extracting
  comparison rows.
- **Test outcomes** link to **test-results workbook claims** (CL rows) where a
  claim is actually tested; untested claims stay hypotheses.
- **Work queue** (`design/work-queue/open-items.csv`) gets an item only when the
  work is an active owner item, not for parked register rows.
- **Workwarrior** mirrors **queued/active only**, one task per queued work row,
  journaled in the `stream` journal. Parked rows live here, not in the task list,
  so the approval/task queue stays lean.
- **Path schema:** each comparison is framed as paths (question + intended
  capability → starting conditions → steps → constraints → observed result /
  interpretation / limit), with evidence tags and layer discipline. Register rows
  cross-reference path IDs; paths do not replace rows.

## Routine for future outside sources

1. Log the source row first when the owner introduces it, with date, even if
   the comparison itself is pending; preserve any accompanying note verbatim.
2. Read the master-overview baseline above (or the subset the source touches) and **pin the
   baseline**: documents plus commit. Read the outside source **in full, in its
   own terms first** — or record honestly that it was mapped from a note /
   bibliographic only, and tag everything beyond what was read as
   hypothesis/open question.
3. Write the comparison document in `comparisons/` using `comparison-template.md`: source in own
   terms → genuine contact → sharp divergence/breaks → insights tagged
   resonance/open/amusing → suggested work with what-would-settle-it → paths table
   → standing restated → sources. Philosophical, historical or layered
   conceptual material additionally follows the guidance adopted
   2026-12-12 (EXT-WORK-036): source-layer claim typing, term glossary,
   structural-vs-verbal analogy discipline, Stream-side settling tests,
   copyright/OCR handling — concise form in `AGENTS.md`, full text in
   `comparisons/philosophical-ingestion-guidance-draft.md`.
4. **Extract register rows in the same pass**: source row, observation rows,
   suggested-work rows. Deduplicate against the existing register before adding —
   if the same probe/question already exists, add the new origin item to that row
   instead of creating a duplicate.
5. Triage prompt to the owner **only for genuinely new signal**: a new owner decision
   the comparison surfaces, or a suggested test that is ready to queue. Parked
   rows need no prompt. One prompt per new signal; silence is neither approval
   nor a decision.
6. Note whether the comparison changed what the baseline says. It should not,
   unless the owner decides otherwise through the Decisions log.

Scope/triage questions that are not themselves work (e.g. origami §5 question 6,
"is there a thread you want pursued first, or is this file enough for now?") are
recorded in the checklist/README, not as work rows.

## Landing and provenance record

This register was built in a workspace on 2026-12-12, backfilled from the
Winskel, polycursion and origami comparisons, and landed in
`design/outside-comparisons/` after Batch C merged, with the AGENTS.md
protocol section, RESEARCH-METHOD postures section, and index entries in
the same pull request. Comparison documents moved with provenance and
dates preserved; internal path references and CSV `comparison_doc` values
were updated to repo paths, with no findings, baselines or read-status
claims changed. The Winskel PDF was included by owner decision
2026-12-12 (see Provenance above). The backfill accounting is in
`backfill-checklist.md`. Future comparisons append rows here; ids are
never reused or renumbered. PR #41 extraction, 2026-12-12: novel parts
parked as EXT-WORK-024/025 with the program-design note above;
EXT-WORK-018 dispositioned done; observations unchanged at 76 rows (novel
parts are proposals, captured as work rows, no new observation warranted).

## Files in this folder

- `README.md` — this file.
- `sources.csv` — 29 source rows (18 backfill + 1 pending q-stability, abstract only + Aaronson-Watrous, Cleve Anaxagoras, Ball Chapter 1 and Recursive Value of Learning claim sheet read in full as supplied + 3 OpenAI math summary registrations, papers not read + Naibo & Seiller deck read in full).
- `observations.csv` — 280 observation rows (76 backfill + 10 Macauley-Mortveit + 14 Petri + 16 Aaronson-Watrous + 19 Cleve Anaxagoras + 1 trace-diagram commentary + 32 Ball symmetry breaking + 24 Recursive Value of Learning + 12 decision-16 full-read summaries + 36 adaptive networks full comparison + 14 domain theory full comparison + 20 Naibo & Seiller).
- `suggested-work.csv` — 60 suggested-work rows (55 parked incl. pending q-stability, PR #41 extraction, Macauley-Mortveit, Petri, Aaronson-Watrous, Cleve Anaxagoras, Ball, Recursive Value, decision-16, OpenAI math and Naibo & Seiller rows, 4 done incl. EXT-WORK-036 guidance adoption and EXT-WORK-020 full reads, 1 set aside).
- `comparison-template.md` — template for future comparison documents.
- `backfill-checklist.md` — item-by-item accounting for the three backfilled
  comparisons, counts, deduplication decisions, and verification results.
- `comparisons/winskel-ictac-2015.md` — Winskel ICTAC 2015 comparison.
- `comparisons/winskel-ictac-2015.pdf` — the Winskel paper (see Provenance).
- `comparisons/polycursion-sources.md` — polycursion five-source comparison.
- `comparisons/polycursion-note-2026-12-11.md` — polycursion note as sent
  2026-12-11, provenance preserved.
- `comparisons/polycursion-program-design-parked.md` — parked proposal
  extracted 2026-12-12 from PR #41 (interaction-link schema, benchmark
  criteria, work packages A–I, gates, first campaign); not adopted, pilot
  held, PR #41 closed as superseded by this register.
- `comparisons/origami-folding-inspiration.md` — origami/folding inspiration
  exploration.
- `comparisons/macauley-mortveit-update-sequence-stability.md` — Macauley &
  Mortveit full-read comparison, 2026-12-12 (EXT-SRC-003 upgraded from
  mapped_from_note).
- `comparisons/grobelna-karatkevich-petri-nets-2021.md` — Petri nets in
  manufacturing full-read comparison, 2026-12-12 (EXT-SRC-004 upgraded
  from mapped_from_note; DC1 process-state view candidate parked).
- `comparisons/grobelna-karatkevich-petri-nets-2021.pdf` — the paper,
  owner-supplied 2026-12-12, CC BY 4.0 as stated in the PDF.
- `comparisons/aaronson-watrous-ctc-2008.md` — Aaronson & Watrous closed
  timelike curves comparison, first pass 2026-12-12, baseline `9e5649a`.
- `comparisons/cleve-anaxagoras-1949.md` — Cleve Anaxagoras reconstruction
  comparison, 2026-12-12, kernel formation and combination mechanics;
  copyrighted text not committed, paraphrase only.
- `comparisons/ball-symmetry-breaking-2026.md` — Ball Chapter 1 symmetry breaking comparison, 2026-12-12, baseline `2147191`; chapter read in full, book mapped only, CC BY-NC-ND 4.0, PDF not committed.
- `comparisons/recursive-value-of-learning-x-2026.md` — Recursive Value of Learning claim-sheet comparison and math audit, 2026-12-12; owner-supplied text verbatim in appendix, provenance unverified, w_lambda formula flagged false as stated for small lambda.
- `comparisons/philosophical-ingestion-guidance-draft.md` — guidance for
  philosophical/historical/conceptual ingestion, **adopted by the owner
  2026-12-12** (EXT-WORK-036 done); concise protocol form in `AGENTS.md`,
  filename retained from its draft stage.

- `comparisons/adaptive-dynamical-networks-2023.md` — Berner et al.
  adaptive dynamical networks full comparison, 2026-12-12
  (EXT-SRC-002; arXiv v1 read in full, licence/published identity
  unverified; summary replaced on explicit owner ask, DC1/DC2 parked).
- `comparisons/domain-theory-dtu-2022.md` — DTU domain theory lecture
  full comparison, 2026-12-12 (EXT-SRC-005; unsigned page, no licence;
  summary expanded on owner ask, DC1 parked EXT-WORK-050).
- `comparisons/naibo-seiller-proofs-algorithms-2026.md` — Naibo &
  Seiller proofs-as-algorithms comparison, 2026-12-13 (EXT-SRC-027;
  21-slide APMP deck read in full, CC BY-NC-ND 4.0, PDF not committed,
  baseline main `4728683`; DC1 restatement record parked EXT-WORK-059,
  gated on EXT-WORK-056 audit).
