# Mathematical atlas

Baseline enumeration of STREAM's mathematical spaces: what is mapped,
what is started but incomplete, and primitive computations over the
spaces already claimed understood. Lab/baseline standing, never
normative; nothing here changes the spec. Owner direction 2026-12-12:
atlas before trace testing, so views are not built before the shape
of the whole space is known. Paused queue recorded in
`design/sessions/2026-12-12-atlas-pause.md`.

Regenerate: `python3 design/mathematical-atlas/scripts/primitive_computations.py`
(stdlib only; reads `design/focus-verb-map/positions.csv`, kernel
source, and the mixed-workload workshop log; writes `data/`).

Coordinate: `c = 64F + 32S + 16M + 8O + 2R + D`. Continuation rule
and moves follow `kernel/v0.1c/tests/test_laws.py`: a continuation
may change D, O, M only, M only set-to-clear; moves mu (flip D),
nu (flip O), sigma (clear M).

## Mapped spaces (existing record)

- 128 positions, axis splits, 16 stems, phase outside c (512
  fact-forms).
- 768 lawful continuation pairs; Lean ContinuationAudit: spec rule
  iff generated monoid image on all 128x128 pairs.
- 8-element link monoid, generators and relations.
- Wire encoding and seals; fuzz checks in kernel tests.
- F/S/O derivation with refusal 500; both O readings preserved,
  freeze decides.

## Computations run (2026-12-12, `data/summary.json`)

- **Continuation graph** (`continuation-graph.csv`,
  `continuation-edges.csv`): 768 directed edges, 128 self-loops.
  Out-degree and in-degree each split 64 positions at 4, 64 at 8
  (the M bit: pending positions have more continuations). 192
  symmetric unordered pairs, 256 asymmetric ordered pairs — asymmetry
  is exactly sigma settling, M set-to-clear with no return. 32
  strongly connected components of 4: F, S, R fixed by continuation,
  so reachability never leaves the 8-position D/O/M cube, and sigma
  splits each cube into pending and committed halves of 4. Reachable
  diameter 1 beyond self within the component structure as counted
  (640 ordered pairs at distance 1, 15,616 unreachable). Plainly:
  continuation is a local relation, not a traversal of the 128;
  fold-distance-style quantities over this graph would mostly
  measure unreachability. Definitions before quantities, confirmed
  by enumeration.
- **Position twins** (`position-twins.csv`): 127 positions carry
  seed verb labels in `positions.csv`; position 117 is the
  placeholder "(unlabeled position)" (batch-1 count of 128 corrected
  in batch 2; twin axes 63 both-labelled, 1 one-labelled). Caveat:
  status for all 128 is "seed label only;
  per-verb argument signature not defined" — label presence is not
  semantic occupancy. Earlier occupancy counts (named/proposed/open)
  are not reproduced by this file and need their own source before
  reuse.
- **Monoid action** (`monoid-action.csv`): exactly 8 distinct maps;
  16 orbits of 8 under the generators — the D/O/M cubes at fixed
  F, S, R, matching the 16 stems. Fixed points and image sizes per
  map in the CSV; sigma-containing maps have image 64.
- **Refusal inventory** (`refusal-codes.csv`): 30 codes raised in
  the native kernel, by hundred-family: 1 form, 6 state/time,
  4 quantity/step, 2 derivation, 6 continuation/link,
  11 authority/guard, 0 policy raise sites in kernel source.
  Raise-site inventory only, not reachability.
- **Anchor abstract enumeration**: 84 clock states to depth 6 with
  anchor times in {1,2,3}, authority abstracted away. Shape only.
- **Workshop contact counts**: 9,108 entries parsed, 2,307 cites,
  1,441 distinct subjects, 26 recorders, 800 books touched.
  Explicit fields only; v0.1b synthetic log, no refusals. Top
  subject is `outside:credit` (560), then jobs at 7 each — contact
  concentration in this corpus sits in credit intake, not jobs.
  Recorder counts are near-uniform (top 461). Cite targets:
  resolved in batch 2 (below) — every target indegree exactly 1.

## Batch 2 computations (2026-12-12, `data/summary-batch2.json`)

Regenerate: `python3 design/mathematical-atlas/scripts/batch2_computations.py`
(stdlib; native kernel via `kernel/v0.1c/cli/stream.py`; workshop
tiers regenerated with the lab generator, seed 20261201).

- **F/S/O census** (`fso-census.csv`): 64 kernel-verified contexts
  (R x F x S x owner(s) x owner(o), actor root). All 64 accepted
  with stored O = spec reading owner(s) != actor; all 64 O-flipped
  twins refused 500. Alternative effect-location reading (in:
  owner(s); is: owner(o); may: holder identity != actor; to:
  destination owner(o)) diverges in in 0/16, is 8/16, may 4/16,
  to 8/16 contexts. The `to` legs rule is not destination-only:
  spanning-XOR and not-wholly-actor's variants are in the CSV and
  diverge on different cells. Picking one silently would smuggle
  the definition; freeze still decides. Root actor bypasses most
  guards, so acceptance is derivation evidence, not authority.
- **Quantity conservation** (`quantity-sweep.csv`): 21 generated
  steps (funding, split transfers, pending/reserve, partial settle
  with adjust, retire, reversal, overdraw refused, sample, begin/
  end, reported obs transfer, second unit). Invariants stated
  before running held at every step: per partition and unit, book
  balances including outside sum to 0; reserved >= 0. The obs
  (F=1 reported) partition has no balance guard by design.
- **Refusal reachability** (`refusal-sweep.csv`): naive one-template
  sweep over all 512 c x phase cells charts pipeline masking, not
  reachability: first codes 701 x256 (F=1, no src, before
  derivation), 500 x192, 600 x24, 603 x16, 412 x6, 703 x4,
  accepted x14. Vector files cover 18 of 30 kernel codes (48
  refused verdicts); not covered: 102, 200, 212, 400, 403, 501,
  600, 603, 610, 704, 706, 708. Semantic families do not follow
  hundred-families: form 9, policy 2, derivation 1, state 6,
  state/link 5, authority 6, form/state 1 — only 6 of 11 7xx
  codes are authority. 710 zero-quantity is wire-shadowed: the
  decoder refuses before the kernel site can run. Non-reach here
  is "not reached under this template set", never "unreachable",
  except the 710 code-path argument. Targeted stateful probes per
  code remain staged.
- **Authority reachability** (`authority-sweep.csv`): grant chains
  depth 1-3 against an independent model (live iff no revoked
  ancestor; effective limit = min along chain). 45/45 pull probes
  agreed, including revocation at every chain position killing
  descendants. Widening a child limit above the parent (50 -> 100)
  refused 707 at grant time in every such scenario. Over-limit
  pull reads 705, not 707. Amend path, validity windows and uses
  exhaustion remain staged.
- **Contact graph proper** (`contact-tiers.csv`): cites resolve to
  entry positions; at every tier (100/300/1,200 jobs; 760/2,277/
  9,108 entries; 192/576/2,307 cites) the cites graph is a
  matching — every target indegree exactly 1, because end cites
  its own begin and queue-out its own queue-in. Hub concentration
  lives in the entity layer: top subject `outside:credit` at
  6.15-6.19% of subject mentions, subject HHI 0.0122/0.0066/
  0.0045 by tier (dilution as jobs accumulate), recorders
  near-uniform (HHI 0.048/0.043/0.039, 26 recorders). A computed
  contact view over this corpus would show schema, not hubs;
  richer corpora (handoffs, refusals, cross-actor cites) are the
  dataset question, still owner-gated.
- **Verb occupancy reconciliation** (`verb-occupancy.csv`): naming
  attempt 1, the DIGEST grid, 51 named / 35 proposed / 42 open,
  against naming attempt 2, 127 seed labels (position 117 unlabeled
  in both). Seed labels fill 41 of 42 open positions and agree with
  the DIGEST name on only 49 of 86 named/proposed positions — the
  seed relabelled 37. Attempt 2 is the stronger proposal; neither
  is definitive, neither is semantic occupancy, and per-verb
  argument signatures remain undefined for all 128. Owner target
  2026-12-12: a true Verb Table v1, affirmed by the owner and
  included with spec v0.1c or v0.1d after multi-stage analysis and
  improvement of the spec (FND-007).

## Incomplete spaces and staged computations

- Refusal targeted stateful probes per code (611/702/706/707/708/
  715 forms) beyond naive sweep + vector coverage.
- Authority amend path, validity windows with anchors, uses
  exhaustion lattice beyond the chain-limit-revoke model.
- View space: composition and hiding parked, undefined.
- Trait space Q3: undefined until freeze.
- Dataset space: three-layer base awaiting owner decision
  (session note).

## Standing

Enumeration confirms or finds holes in claimed maps; it adopts
nothing. Results bearing on the spec enter Backlog or Decisions
only through the owner gate. Minute findings, unprobed areas and
design questions from both batches are captured uniformly in the
Findings Register (`design/registers/findings.csv`, FND-001 to
FND-019 at backfill); this README remains the evidence behind
those rows.
