# Outside comparison and method-adoption method

Standing: research guidance, never normative. Registration, comparison,
extraction, ranking, re-mining, and a fuse verdict are not adoption. Only
the owner records a decision, changes a version or a state, or adopts a
concept into a spec, profile, Reader, or method.

This file is the uniform protocol for imported material and for every
later attempt to turn an outside concept into STREAM law, a test, a
Reader/profile rule, a guardrail, or a parked candidate. The register
README remains the home for register standing and lifecycle; AGENTS.md
points here so the work does not drift by lane.

## Canonical files, generated views

Consolidate joins and views, never epistemic kinds. Sources, observations,
concepts, findings, decisions, and tests are different records and stay in
their home files.

| Record | Canonical file | Rule |
|---|---|---|
| Sources | `design/outside-comparisons/sources.csv` | One row per source; read status and standing are never upgraded by synthesis. |
| Observations | `design/outside-comparisons/observations.csv` | Tagged contact points; original tag/standing preserved on promotion. |
| Suggested work | `design/outside-comparisons/suggested-work.csv` | Deduplicated tests/work; parked by default until owner queues it. |
| Concepts | `design/synthesis/concept-register.csv` | Canonical 52-concept layer; do not create a duplicate `concepts.csv`. |
| Findings | `design/registers/findings.csv` | Uniform capture in the same pass that finds them. |
| Fuse tracking | `design/synthesis/fuse-tracking.csv` | One row per concept: law, verdict, principle/patch, rule, alternatives, invariants, declared break, recurring costs, benefit, failure, test, falsifier, reversibility, migration, owner gate/decision, status, evidence. |
| Statement tracker | `design/synthesis/statements.csv` | Pure statements as points/subpoints with markers; several per source allowed; earlier principle and existing-element adjustment recorded so a new element must prove necessity. Generated story: `statements.md`. |
| Declared breaks | declared-breaks register when landed | Until then fuse-tracking records `none recorded; declared-breaks register pending` rather than inventing a break id. |
| Spec proposal | `spec/versions/gen-spec-1.md` or successor proposal | Edited only for an owner-approved proposal change; a fuse verdict alone never edits spec text. |

Generated views include `design/synthesis/gen-spec-remine-52.md`,
Phase 5 crosswalk/report snapshots, decision-card queues, and session
notes. Generated views cite canonical ids and are regenerated, not
hand-maintained as competing truth:

```sh
python3 design/synthesis/build_fuse_tracking.py --check
python3 design/synthesis/build_fuse_tracking.py --write-remine
```

The validator checks concept order, verdict counts, required fields, and
that source/observation/work/finding ids resolve in their canonical files.

## Intake and source standing

1. Log the source first, even if comparison is pending. Record citation,
   version actually read, read status (`read_in_full`, `mapped_from_note`,
   `bibliographic_only`, `abstract_only`), licence state, comparison
   document, and baseline commit.
2. Read the source in its own terms before mapping it onto STREAM.
   Submitted-source rule: logging is a given; summary/overview and quick
   relevance opinion are allowed; full analysis only on explicit owner ask,
   except exceptions the owner has already named.
3. Copyrighted texts are not committed or reproduced beyond short
   attributed quotation. OCR, edition, translation, and licence limits are
   recorded on the source row and inherited by observations.
4. For philosophical, historical, or layered material, type load-bearing
   claims by source layer (`fragment`, `doxography`, `reconstruction`,
   `interpretation`, `editorial`) before any STREAM mapping. Keep term
   glossaries and explicit non-identities; never map by name alone.
5. Check modern standing where feasible. Bibliographic standing frames a
   claim; it does not silently override the supplied source.

## Observations and analogy discipline

Every observation carries source ids, comparison section, tag, layer,
STREAM contact, posture, fundamental touched, change scale, status, and
notes. Tags are `confirmed_resonance`, `open_question`, `amusing_only`,
or `divergence_break`.

Classify analogy before tagging:

- **Structural contact:** same relation pattern, statable without either
  vocabulary. May be `confirmed_resonance` or `open_question`.
- **Verbal resemblance:** shared words or imagery only. `amusing_only`
  unless structurally restated.
- **Inversion:** opposite behaviour on a named axis. `divergence_break`.

Test: delete both vocabularies and state the relation in plain words. If
nothing survives, it was verbal. Convergence across sources is a signal,
never a vote; three weak analogies do not outweigh one measured finding.

## Two postures

- **Posture A, compare as-is:** assess the imported idea against the spec
  and fundamentals as they stand.
- **Posture B, revisionary:** propose adjusting the spec or a fundamental,
  minor or major, toward a more powerful universal logging system. A
  revisionary candidate must state fundamental touched, invariants
  preserved or broken, layer, minor/major scale, reversibility, and the
  settling test or vector. It is a proposal, never a disposition.

Imported ideas propose; the owner disposes. Philosophy and outside
mathematics may supply distinctions, shapes, labels, and probes; they do
not settle a STREAM spec question without STREAM-side tests.

## Concept extraction and synthesis

Rank concepts, not sources. A concept is deduplicated across sources in
`concept-register.csv`, with source/observation/work ids, posture, layer,
fundamental touched, evidence type, convergence, leverage, evidence
strength, invariant risk, reversibility, cost, urgency, tier/disposition,
settling test, uncertainty, and cluster notes.

Phase 5 joins concepts against findings. The gen-spec re-mine changes the
mesh from “fix a finding?” to “strengthen a law, supply a test, or
challenge a break?” Verdicts are:

- `fused` — already present as a governing clause/shape in the proposal;
- `fuse` — candidate to strengthen a law now, owner decision pending;
- `fuse-test` — candidate whose value is a settling probe/test;
- `park` — recorded, not scheduled, with reason/horizon;
- `guardrail` — factored in by refusal or non-conflation.

A verdict is research guidance. `fused` means fused into a proposal text,
not adopted into a registered spec.

## Principle versus patch

Before recommending a fuse, classify it:

- **Principle:** derives behaviour across cases from kernel laws such as
  computed address, legal-moves-only, strata/boards, typed absence,
  authority narrowing, conservation, and replay-as-fold.
- **Patch:** annotation, warning, special case, or Reader repair added
  after the system allowed the problematic state to accumulate.
- **Mixed:** principle available, but the proposed form is patch-shaped.

Fuse only principles, or mixed candidates restated as principles. Example:
no-supremum as a Reader annotation alone is patch risk; composition only
by legal move, absence kinds as positions, and boards relating only by
authored contact/promotion is the principle form. The annotation then
displays topology that Legal() already embodies.

## Cost accounting

Every fuse recommendation prices recurring friction, not only elegance.
`fuse-tracking.csv` records, per concept:

- checks per act;
- author steps per act;
- setup declarations;
- wire bytes;
- state growth;
- Reader cost;
- latency class;
- who pays.

Distinguish setup paid once at genesis/profile/grant/initiation from cost
paid on every ordinary act. Kernel checks derived locally from computed
address/board state may be cheap; new author fields, decisions, contacts,
thresholds, or annotations on every act multiply friction and can drive
modelling into boilerplate or one mega-system. Small transmissions are a
standing test: a concept that destroys opener/signifier economy must say
so and price shared fold/context establishment separately.

Unmeasured costs are labelled unmeasured or unpriced. Do not invent byte,
latency, or state numbers to complete a row.

## Fuse decision record

Decide fuse candidates one by one. For each candidate, update its
`fuse-tracking.csv` row in the same pass:

- law strengthened and gen-spec section;
- principle/patch classification;
- exact proposed rule and alternatives;
- invariants and declared break, if any;
- recurring cost columns above;
- benefit and failure if omitted;
- settling test and falsifier;
- reversibility and migration;
- owner gate, owner decision, date/standing in status;
- evidence links to canonical rows/documents.

Status language must not inflate standing. Use forms such as
`candidate-not-adopted-owner-decision-pending`,
`probe-before-decision-not-adopted`, `parked-not-adopted`, and
`fused-in-gen-spec-1-proposal-not-adopted` until the owner records a
decision in the Decisions log/Backlog or an approved spec proposal.

## File updates by stage

| Stage | Files updated |
|---|---|
| Dialogue only | `fuse-tracking.csv` decision/cost/principle/test/status fields; pure statements distilled in the dialogue append to `statements.csv` with markers and regenerate `statements.md`. |
| Source intake/comparison | `sources.csv`, `observations.csv`, `suggested-work.csv`, comparison document. |
| Concept extraction/ranking | `concept-register.csv`; generated synthesis views regenerated. |
| New evidence/finding | `findings.csv` uniform row in the same pass. |
| Declared break | Declared-breaks register when landed; fuse-tracking break field points to it. |
| Rule accepted into proposal | Spec proposal clause plus companion/decision note, only on owner instruction. |
| Test/probe runs | Lab/vector files; suggested-work and fuse-tracking evidence/status updated. |
| Source reinterpretation | New/updated observation with standing preserved; never silently rewrite source claims. |
| Merge/PR | Generated re-mine view and inventory/index files required by repo checks. |

## Uniform findings

Minute findings, unprobed areas, corrections, register inconsistencies,
and design questions from comparison, synthesis, fuse dialogue, probes, or
reviews go in `design/registers/findings.csv` in the same pass,
deduplicated. No finding lives only in its source document. The findings
register captures; Backlog holds work status; Decisions log holds choices;
fuse-tracking holds concept adoption state. None substitutes for another.

## Falsification and parking

Every fuse/fuse-test row names what would prove it wrong: a counterexample,
an existing law already generating the behaviour, recurring author friction,
an invariant break, or a settling test that cannot be stated in STREAM
terms. Parked concepts carry reason and horizon/revalue evidence, never a
score. Guardrails record what must not be imported and why.

Nothing in this method authorizes spec adoption, version/state change,
sector claims, or performance claims. Those remain owner-gated and, where
applicable, probe- or pilot-gated.
