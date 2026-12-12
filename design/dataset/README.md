# Dataset — three-layer base

Standing: **research dataset base, lab/baseline standing, never
normative.** Nothing here changes the spec, adopts a verb name, or
affirms Verb Table v1. Owner direction 2026-12-12: build the
three-layer base proposed in
`design/sessions/2026-12-12-atlas-pause.md` (FND-014), branch plus
PR, merges proposed to the owner. v0.1c is draft, not frozen.
STREAM demos and datasets are labs, not kernel.

## Why this home

`design/dataset/` sits beside `design/mathematical-atlas/`,
`design/verb-table/` and `design/outside-comparisons/`: a living
design record that points at source material elsewhere in the repo
without moving or editing it. It is not in `kernel/` (nothing here
is kernel behaviour), not in `spec/` (nothing here is normative),
and not a single lab (the base is meant to be reused across labs,
atlas batches and Reader work; labs keep their own copies of what
they produced). Source logs stay where they were made; this folder
holds manifests, labels, tier definitions, gap scenarios and
regeneration scripts that reference them by path.

## The three layers

1. **Correctness** (`layer1-correctness.md`,
   `correctness-labels.csv`): Reader-study 33-entry v0.1c log
   (32 accepted, 1 refused 500 at entry 8, anchor reversal at
   entry 30) plus the 52 native conformance vectors (213 entries,
   48 refused verdicts, 18 of 30 refusal codes covered). Curated,
   handcrafted, rule-pinning. Best correctness seed; small.
2. **Scale/contact** (`layer2-scale-contact.md`, `tiers.csv`):
   mixed-workload workshop (9,108 records, 1,200 jobs, 26 roots,
   seed 20261201, v0.1b) and handoffs (2,327 entries, 150
   episodes, v0.1b), reduced tiers regenerated reproducibly.
   Synthetic. Known contact shape: cites graph is a matching at
   every tier; hub concentration is entity-layer `outside:credit`
   (FND-008, FND-010, FND-027).
3. **Gap scenarios** (`layer3-gap-scenarios.jsonl`): scenario
   definitions ported to v0.1c semantics for what layers 1-2 do
   not contain — refusals, formal delegation and revocation,
   batches, manufacturing contention, corrections, late entries,
   anchor reversal, multi-journal, and outside-boundary identity
   split per counterparty (never a generic `outside:credit`
   catch-all). Expected verdicts are **expected, not measured**:
   no scenario in layer 3 has been replayed yet, and each row says
   so. A scenario becomes evidence only when a generator encodes
   it and a kernel replay records actual verdicts.

## Labelling discipline

- **Synthetic** (workshop, handoffs, gap scenarios), **curated**
  (Reader study, vectors) and **real** (none yet) are labelled
  separately in `manifest.json`. No real telemetry is in the base;
  process-mining sample material remains comparison only and is
  not converted or used for calibration.
- v0.1b material (workshop, handoffs) is never claimed as v0.1c
  conformance. Its replay verdicts are v0.1b verdicts under its
  pinned reader/policy.
- Replay verdicts in the manifest are **recorded** verdicts from
  source manifests and atlas batches, each with its source named.
  This base was assembled 2026-12-12 without re-running kernel or
  generator code; `scripts/regenerate.py` prints the exact
  commands to regenerate and re-measure, and
  `scripts/verify_manifest.py` checks manifest internal
  consistency (counts, sums, tier arithmetic) with stdlib only.
- Observation (F=1 reported) quantities carry no balance guard
  (FND-001): dataset views must label reported-not-owned and never
  sum the obs partition into owned balances.
- Sample is the fourth phase (00), a gauge reading with distinct
  treatment (FND-013); gap scenarios use it as such.
- Verb names, where mentioned, follow attempt 2 as the stronger
  draft base; neither attempt is definitive (FND-007, FND-020).
  O keeps the spec reading; effect-location is a Reader
  annotation, not a stored bit (FND-006).

## Findings

Minute findings and unprobed areas from assembling this base are
rows FND-030 onward in `design/registers/findings.csv`. No finding
lives only in this folder.

## Limits

- No real data, no multi-journal corpus, no late-entry corpus, no
  refusal-rich corpus: layer 3 defines those gaps, it does not
  fill them.
- Workshop contact shape is schema-shaped (matching cites,
  star/leaf entities); it cannot support hub, intensity or
  causality claims.
- Handoff parent/assignment/handoff are text assertions, not
  formal delegation; all actors are roots in both v0.1b corpora.
- Tier counts for handoffs reductions are defined by episode
  prefix and are unmeasured until regeneration runs.
