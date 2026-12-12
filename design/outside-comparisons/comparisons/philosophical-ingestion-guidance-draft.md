# Guidance — ingesting philosophical, historical and conceptual material

**Date:** 2026-12-12. **Status:** adopted guidance, owner decision
2026-12-12 (EXT-WORK-036). This guidance was developed from the
Anaxagoras/Cleve ingestion (`comparisons/cleve-anaxagoras-1949.md`,
EXT-SRC-021) at the owner's request that the process itself yield custom
guidance for future material of this kind. On adoption it was incorporated
in concise protocol form into the Outside comparisons section of
`AGENTS.md`, linked from the register README and RESEARCH-METHOD, and the
comparison template gained a source-layers section. This file is the full
guidance text; its filename is retained from its draft stage so existing
references remain stable. It supplements — does not replace — the paper
protocol and the two postures. Research guidance only; nothing here is
normative over the spec, and adoption of this process guidance adopts no
imported idea.

## 0. Why this material needs a different process

A scientific paper usually arrives with its own claim discipline: stated
results, methods, limits. Philosophical and historical material arrives
layered: a thinker whose work survives in fragments, ancient reporters
with their own agendas, modern reconstructions that argue with the
reporters, translations that choose between meanings, and editions or
OCR that corrupt quietly. Comparing such material against a mathematical
model adds a second hazard: verbal resemblance is cheap ("mixture",
"seed", "mind", "order") and structural resemblance is rare. The process
below exists to keep those layers and that distinction visible, so a
comparison can be inspiring without laundering analogy into claim.

## 1. Source layers — type every claim

Before any STREAM mapping, separate the source into layers and tag every
load-bearing claim with its layer:

| Layer tag | What it is | Example (Anaxagoras/Cleve) |
|---|---|---|
| `fragment` | Surviving words of the thinker, as quoted by a named transmitter | Fragments quoted by Simplicius |
| `doxography` | Ancient report or paraphrase (Aristotle, Theophrastus, Aetius, Diogenes Laertius…) | Aristotle on homoiomere elements |
| `reconstruction` | Modern author's argued rebuilding of the system | Cleve's absolute-qualities thesis |
| `interpretation` | Modern author's gloss, analogy, or polemic beyond reconstruction | Cleve on Empedocles' character |
| `editorial` | Edition, translation, OCR, digitisation artefacts | OCR Greek corruption in the EPUB |

Rules:

- A comparison may cite any layer, but an observation row must not state
  a stronger claim than its layer supports. "Anaxagoras held X" requires
  fragment or strong doxography; otherwise write "Cleve reconstructs X".
- Where layers conflict (Aristotle vs fragments), record the conflict as
  an observation; do not silently pick a winner. The reconstruction
  author's preference is itself a claim, tagged `reconstruction`.
- Note the transmitter chain for fragments (who quotes whom) where the
  source gives it. A fragment at third hand is not the same evidence as
  a verbatim quotation with context.

## 2. Term glossary with translation variance

Philosophical comparison fails first at vocabulary. For each load-bearing
term, record in the comparison document:

- original term (transliterated; original script only if verified, since
  OCR corrupts it);
- the source author's chosen translation and any rejected alternatives
  the author discusses;
- what work the term does in the system (what it explains, what it
  excludes);
- the nearest STREAM term, if any, and the explicit non-identity
  ("nous is not the kernel; the contact is X, the break is Y").

Never map a philosophical term onto a STREAM term by name alone.
STREAM terms (kind, book, grant, view, seed) have stipulated meanings;
imported terms arrive with two millennia of commentary. The glossary is
where that asymmetry is made explicit.

## 3. Analogy discipline — structural vs verbal

Classify every proposed contact before tagging it:

- **Structural contact:** the same relation pattern holds on both sides
  and can be stated without either side's vocabulary (e.g. "identity is
  fixed at birth and never by label" vs "a thing is what predominates
  in its mixture" — a stated relation, checkable against spec text).
  Structural contacts may be `confirmed_resonance` or `open_question`.
- **Verbal resemblance:** shared words or images without shared
  relations ("seed", "rotation", "everything in everything" as a slogan).
  Tag `amusing_only` unless a structural restatement is supplied.
- **Inversion contact:** the source holds the opposite of STREAM on a
  named axis (finite 128 vs infinite mixture; predominance vs typed
  presence). Inversions are often the most informative rows; tag
  `divergence_break` and state the axis.

Test for structural contact: delete both vocabularies and state the
relation in plain words. If nothing survives, it was verbal.

## 4. What philosophy can and cannot settle

- A philosophical source **cannot** settle a mathematical or spec
  question. It can: supply candidate distinctions, name a design axis
  STREAM had not named, suggest a view or derived quantity, or expose
  an unstated assumption (e.g. that presence must be typed rather than
  graded).
- Every Posture B candidate arising from philosophical material must
  therefore carry a **settling test in STREAM terms** — vector, probe,
  lab, or scenario — that does not depend on the philosophy being true.
  If no such test can be stated, the candidate stays inspiration
  (`amusing_only` or parked framing note), however beautiful.
- Conversely, STREAM stipulations should be named as stipulations when
  the philosophy leaves the point qualitative. "STREAM stipulates a
  finite position space; Anaxagoras leaves mixture infinite" is a
  finding about STREAM, and belongs in the comparison.

## 5. Kernel-formation and combination questions

For sources about first principles, elements, or combination mechanics,
ask in this order (the Anaxagoras pass used it):

1. What are the principle elements, and are they finite or infinite in
   number, divisible or atomic, qualitative or quantitative?
2. What is the initial condition (mixture, void, mark, genesis) and is
   it a state, an act, or a stipulation?
3. What orders or differentiates (nous, rotation, kernel rules, owner),
   and is the ordering principle inside or outside the system?
4. What is combination (aggregation, composition, continuation, grant
   chain) and what is its inverse (separation, reversal, refusal)?
5. How does identity/appearance arise (predominance, kind at birth,
   label vs identity)?
6. What is conserved, what can be created, and what is refused?

Each answer gets a layer tag (§1) on the source side and a spec citation
on the STREAM side. Unanswered on either side is recorded as such.

## 6. Copyright, editions and OCR

- Record edition, publisher, year, digitisation source and identifier,
  file hash, and licence/copyright state on the source row.
- Copyrighted texts are **not committed to the repo** and not reproduced
  beyond short attributed quotation; analysis paraphrases. (Contrast
  CC-licensed papers, where the PDF may be included with provenance.)
- OCR-generated texts: state the OCR caveat, treat Greek, formulas,
  footnotes and indexes as unreliable until verified against print,
  and never quote OCR output as the author's words without checking.
  Read status may still be `read_in_full` for the argument, with the
  caveat recorded — honesty is about what was read, not about the
  edition being perfect.
- Ancient fragments themselves are public domain; modern translations
  and reconstructions are not. Quote fragments via the source's
  translation sparingly and attribute the translator.

## 7. Modern standing check

A reconstruction from 1949 is not current scholarship. Where feasible,
check the source's headline claims against a modern reference (encyclopedia
entry, recent edition) and record: where the source is mainstream, where
it is idiosyncratic, and where later scholarship has moved. This check
is bibliographic, not a second full comparison; tag it as such and do
not let it silently override the source being ingested. The comparison
is against the book the owner supplied, with its standing noted.

## 8. Register practice for this material

- One source row per supplied work (EXT-SRC), comparison value naming
  the tradition (e.g. `anaxagoras`), read status honest, baseline
  pinned.
- Observations carry layer tags from §1 in their notes where the claim
  depends on it; posture defaults compare-as-is.
- Suggested work from philosophical material defaults parked and must
  name its settling test (§4) or be framed as a framing note for the
  owner. "Read more philosophy" is not a work row; "owner framing:
  is graded presence wanted anywhere in views?" is.
- Deduplicate against existing rows: philosophical sources often
  re-suggest probes already parked (replay order, partial-order view,
  fold distance). Extend origin items; do not duplicate.

## 9. Adoption record

Adopted by the owner on 2026-12-12 (EXT-WORK-036, dispositioned done):
adopted as guidance for philosophical, historical and conceptual
ingestion, incorporated in concise form into `AGENTS.md`, linked from
the register README and `design/RESEARCH-METHOD.md`, with a source-layers
section added to `comparison-template.md`. The options considered were
adopt, adopt in part, keep as dated draft, or set aside; the owner chose
adoption. Future amendment follows the same owner gate as the rest of
the ingestion protocol.

*Standing restated: adopted research-process guidance. Nothing here
changes the spec, the kernel, or the Reader by itself, and no imported
idea is adopted by being processed under this guidance.*
