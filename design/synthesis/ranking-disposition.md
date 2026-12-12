# Ranking and disposition — Phases 3-4 (provisional, 2026-12-12)

Provisional pending Phase 5 cross-join with the findings inventory. Axes per
concept are recorded in `concept-register.csv` (leverage, evidence strength,
invariant risk, reversibility, cost, v0.1d urgency, uncertainty) so
re-ranking after the join is cheap. Nothing adopted; every disposition is a
proposal for owner decision.

## Rubric and hard gates

- Tier S requires STREAM-side testability with existing vectors/dataset or
  measured evidence. Analogy-only candidates cannot reach S, however
  eloquent the source.
- Anything breaking a kernel invariant or changing log architecture is a
  major owner decision regardless of leverage (link-as-state/two-log,
  SYN-C045, parked).
- Vocabulary/method concepts rank in their own lane and never compete with
  kernel candidates; their tier expresses wording value only.
- Verbal analogy is quarantined (SYN-C042, SYN-C040 reject), not scored.
- Divergence guardrails are dispositions, not failures: they become spec
  rationale clauses that prevent future imports.

## Tier S — probe first (3)

- SYN-C001 replay-order independence probe. Gates partial-order and contact
  views; vectors and dataset already exist.
- SYN-C003 symmetry/invariance audit. Transformation catalogue over
  vectors/dataset.
- SYN-C004 monotonicity catalogue. Per act family, counterexamples named;
  feeds authority and fence amendment batches.

All three are probes, not amendments. That is deliberate: the strongest
outside concepts currently buy measurements, not spec text.

## Tier A highlights (16)

Reader-profile: no-supremum annotation SYN-C006, partial-order view
SYN-C007 (gated on SYN-C001), contact-history view SYN-C011, process
marking SYN-C019. Probes: views-compose SYN-C008, parallel causes X1
SYN-C010, cascade termination SYN-C034. Amendment-clause candidates:
typed absence SYN-C005, approximant labelling SYN-C038 (both wording/
guardrail clauses, Phase 5 join before drafting). Stream-irl: sector
pilot/declaration SYN-C020. Guardrails: authority-no-counterpart SYN-C015,
refusal-not-absorption SYN-C022, no-utility/probability SYN-C023, finite
exact kernel SYN-C043. Vocabulary: fragmentation-as-partition SYN-C013.
Shorter-trace SYN-C002 rides the SYN-C001 probe family.

## Adversarial second pass — what changed

- Split clusters that conflated distinct concepts: replay-order vs
  shorter-trace; invariance audit vs monotonicity catalogue; typed absence
  vs no-supremum annotation; views-compose vs Reader receptivity;
  no-utility guardrail vs probability-as-view; process marking vs sector
  pilot; contact-history vs path dependence.
- Demoted verbal/thin analogies: identifiability strata to reject,
  alpha/attention budget and for-all policy semantics to C parked,
  WP-shape to C vocabulary, conservation/nous language to C vocabulary,
  differentiation and predominance views to B (usefulness unproven,
  possible duplication among Reader views).
- Parked unmappable rather than forcing placement: local-vs-global
  hardness (hard question unnamed), conflict/synchronisation theory (too
  broad), link-as-state/two-log (architecture, KEX-Q002), path-interaction
  schema/benchmark programme (unreviewed material), fold distance
  (undefined quantity, owner-parked).
- Uncertainty recorded per concept in the register; highest-uncertainty
  A/B items are probability-as-view (fence-adjacent), graded unsupported
  distance, and Reader view duplication risk.

## Discernment limits

- Extraction inherits comparison depth: origami concepts rest on mapped
  web consultation, not full reads; EXT-SRC-019 contributes nothing.
- Convergence counts shared cluster rows; register lists independent
  sources explicitly, but cluster sources are not independent witnesses.
- Evidence strength is judgement over register text, not re-reading every
  source in this pass; top-tier probes were checked against register
  observations and known STREAM mechanisms, not against full source text.
- Ranking cannot see findings-side necessity until Phase 5; a concept
  ranked C here may rise if a finding needs its shape, and an A guardrail
  may already be covered by foundational analyses.

## Owner decision cards (Phase 5 input, not decided here)

1. Run tier-S probes SYN-C001/C003/C004 as one probe family?
2. Fragmentation: intended partition or failure norm (SYN-C013)?
3. Contact-history edge definition: explicit links only, or inferred
   succession labelled (SYN-C011)?
4. Reader view set: partial-order, contact-history, process marking,
   differentiation, predominance — sketch which first, merge which?
5. B backfill: origami per-source, EXT-SRC-003, or none until leverage
   shown?
6. Register id normalization EXT-WORK-43..47 and missing EXT-WORK-026 /
   EXT-OBS-077..092 gaps: normalize, annotate, or leave?
