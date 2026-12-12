# Outside comparison — [SOURCE SHORT NAME] ([YEAR])

**Date:** [YYYY-MM-DD]. **Introduced by:** [the owner / other, date, in their words if
a prompt]. **Source read status:** [read in full / mapped from note / bibliographic
only / abstract only — state exactly what was read; never claim a full read that did
not happen]. Local copy if any: [path].
**Baselines:** the six-document master overview set (register `README.md` master-overview baseline section —
v0.1c spec, Dec 8 handover, Architecture and Work Breakdown space, design record,
Dec 5 initialization-synthesis lab, reader register), pinned to commit [COMMIT],
plus [orientation map / prior comparisons used, if any]. If a baseline commit is
not known, write "not stated" — do not invent one.
**Standing of this file:** research comparison only. [Source] is not authority over
STREAM; nothing here is a spec change, a Reader change, or an adoption. Insights are
tagged **confirmed resonance / open question / amusing comparison only**, with
**divergence/break** stated where the analogy does not carry. An analogy is not a
claim. Registration in the Outside Comparisons Register is not adoption.

**Postures (the owner, 2026-12-12):** this comparison works in Posture A
(compare-as-is against the existing spec) by default. Where an imported idea
proposes adjusting STREAM's spec or fundamentals — Posture B, revisionary, toward
a more powerful universal system of logging activities — mark it explicitly as a
**design-change candidate** and fill the guardrail fields in §4/§5: owner decision
required, path/evidence discipline, invariants preserved/broken, layer,
minor-vs-major classification, reversibility, and the test/vector that would
settle it. A candidate is a proposal, never a disposition.

---

## 1. What [source] actually says

**Philosophical, historical or layered conceptual material** follows the
guidance adopted 2026-12-12 (EXT-WORK-036; concise form in `AGENTS.md`,
full text `comparisons/philosophical-ingestion-guidance-draft.md`).
Before mapping onto Stream, type every load-bearing claim by source
layer — `fragment` / `doxography` / `reconstruction` / `interpretation`
/ `editorial` — record layer conflicts rather than resolving them
silently, and keep a term glossary: original term, chosen and rejected
translations, work the term does, nearest Stream term, explicit
non-identity. Classify each contact as structural, verbal resemblance
(`amusing_only` unless structurally restated), or inversion
(`divergence_break`). Posture B candidates from such material require a
settling test in Stream terms; philosophy alone settles no spec
question. Record edition/licence/OCR state; copyrighted texts are not
committed or reproduced beyond short attributed quotation.

Write the source in its own terms first, before any STREAM mapping. Definitions,
main results, mechanisms, limits stated by the source itself. Cite sections/pages.
If the source was not read in full, say what this section is based on (abstract,
note, bibliographic record) and tag everything beyond that as hypothesis.

### 1.1 [First load-bearing idea]
### 1.2 [Second load-bearing idea]
[Continue as needed.]

## 2. Points of genuine contact with STREAM

| # | Contact | STREAM side | Source side |
|---|---|---|---|
| C1 | **[Name].** | [STREAM mechanism/element, with spec section, decision ID, or lab where cited.] | [Source mechanism, with section.] |

Contact is not identity. For each row, be able to say what would make the contact
checkable rather than verbal.

## 3. Points of sharp divergence — do not force matches

1. **[Divergence].** [Why the analogy breaks, what STREAM does not have, what the
   source assumes that STREAM does not. State as a break, not a puzzle to solve.]

## 4. Specific insights / questions

Tag every item. Number items stably within the document (R/Q/A, M, T, or similar)
so register rows can point at them.

### Confirmed resonance
- **R1 — [Name].** [Resonance as language/structure. State what it does not
  license: importing definitions, claiming a STREAM result, etc.]

### Open question for the owner
- **Q1 — [Question]?** [Why it matters, what layer, whether owner framing is
  needed before any probe, neighbouring register rows.]

### Amusing comparison only
- **A1 — [Name].** [Poetic resemblance. Say plainly: do not build on it.]

### Design-change candidates (Posture B, revisionary — only if any)

For each candidate, all guardrail fields are required. If there are none, write
"None — this comparison is Posture A only" rather than omitting the section.

- **DC1 — [Candidate].**
  - Proposed change: [what would change, in STREAM terms]
  - Fundamental touched: [e.g. duplicate handling / Reader views / derived
    quantities / none]
  - Layer: [combinatorial_mathematical / semantic / encoding_spec /
    kernel_runtime / profile_reader / organizational]
  - Change scale: [minor / major / unknown — unknown blocks disposition]
  - Invariants preserved: [named invariants]
  - Invariants broken or at risk: [named, or "none identified yet"]
  - Reversibility: [how it could be undone or set aside; alternatives preserved]
  - Settling test/vector: [probe, vector, lab, or scenario that would settle it]
  - Owner decision needed: [exact decision; disposition through Decisions log /
    spec-register Backlog gate only]

## 5. Suggested work — tests, probes, sketches, questions

Each item states what it is, what would settle it, prerequisites, owner decision
needed (distinguish scheduling triage from design decision), rough size, and
posture. Suggested work is registered as parked unless the owner queues it.

1. **[Work title] ([origin items, e.g. Q1]).** [Description. What would settle it,
   including clean negative results. Prerequisites. Posture:
   compare_as_is / revisionary_candidate + guardrail fields if revisionary.]

Scope/triage questions ("pursue this first, or file as inspiration?") go here as
questions for the owner, explicitly marked scope/triage, not as work items.

## 6. Paths through the schema (framing)

Per the path-schema proposal, this comparison is a set of paths, not a verdict.
Evidence tags: [source inspection / normative spec rule / replay/test observation /
formal theorem / organizational interpretation / hypothesis/open question, as
applicable]. Starting conditions tagged given / derived / spec-required /
construction choice / unknown.

| Path | Question + intended capability | Layer | Predicted vs actual | Establishes / does not establish |
|---|---|---|---|---|
| PATH-EXT-NNN — [name] | | | | |

State starting conditions and pilot discipline: pursue one path before opening the
next; most testable and sharpest paths named.

## Sources

- STREAM baselines: [master overviews pinned to commit, orientation map, prior
  comparisons used].
- [Outside source full citation, URL/DOI, read status.]
- [Secondary sources, each with read status. Unknown authors/years written as
  unknown — do not guess.]

*Standing restated: research comparison / inspiration only. Nothing in this file
changes the spec, the kernel, or the Reader, and no analogy here is a claim about
STREAM. Design-change candidates, if any, are proposals for owner disposition.*

---

## Register-extraction checklist (complete in the same pass as the document)

- [ ] Source row added to `sources.csv` (or existing row reused — check for
      duplicates across comparisons first, as Winskel serves two).
      `read_status` honest; baseline pinned to commit or "not stated".
- [ ] Every numbered item (C, divergence, R, Q, A, M, E, T, DC, §5 item) has an
      `observations.csv` row or an explicit cross-reference to a suggested-work
      row. Nothing dropped silently.
- [ ] Observation one-liners faithful: no row states a stronger claim than this
      document. Resonance ≠ STREAM result; analogy ≠ spec change.
- [ ] Tags correct: `confirmed_resonance` / `open_question` / `amusing_only` /
      `divergence_break`. Layers from the path-schema set.
- [ ] Posture fields filled: default `compare_as_is` / `change_scale = none`;
      `revisionary_candidate` only where a fundamental change is explicitly
      proposed, with `fundamental_touched`, `change_scale`, and (for work rows)
      `invariants_at_stake` stated.
- [ ] Suggested work deduplicated against `suggested-work.csv` before adding:
      same probe/question under a new name extends the existing row's
      `origin_items`, it does not create a duplicate row.
- [ ] New work rows `parked` unless the owner has actually queued them;
      `owner_decision_needed` distinguishes triage from design decisions;
      `what_would_settle_it` includes clean negative results.
- [ ] Scope/triage questions recorded as such, not as work rows.
- [ ] IDs stable, never reused; all `source_ids` / `observation_ids` references
      resolve; CSVs parse with no ragged rows.
- [ ] Triage prompt to the owner only for genuinely new signal (new owner decision
      surfaced, or work ready to queue). Parked rows need no prompt.
- [ ] Note whether this comparison changed what the baseline says. It should not,
      unless the owner decides otherwise through the Decisions log.
- [ ] Philosophical/historical/conceptual material only (guidance adopted
      2026-12-12, EXT-WORK-036): claims typed by source layer, layer
      conflicts recorded, term glossary with non-identities, contacts
      classified structural / verbal / inversion, modern standing
      checked, edition/licence/OCR state recorded, Posture B candidates
      carry Stream-side settling tests.
