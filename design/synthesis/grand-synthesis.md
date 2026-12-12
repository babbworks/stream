# STREAM grand synthesis — Phase 5 cross-synthesis for v0.1d

Date: 2026-12-12. Standing: research synthesis and proposal basis only.
Nothing here is adopted; no spec text changes without owner decisions in a
Draft Spec Amendment session. Freeze-deferred items and d-093 untouched.
Naming and Verb Table affirmation remain last (batch E).

Inputs joined: outside synthesis Phases 1-4 (`design/synthesis/`, 52
concepts SYN-C001 to SYN-C052, 23 sources, 254 observations, 51 work rows)
and findings inventory (`design/findings-inventory/`, FND-001 to FND-102,
batches A15 B10 C10 D11 E11 F16 G29, milestone report). Join schema is the
shared candidate schema in `design/synthesis/README.md`. Full row-level
join: `phase5-crosswalk.csv` (71 candidate rows: 52 concept rows plus 19
finding-cluster rows with no concept). Every concept is mapped; every one
of the 102 findings is mapped, 73 through a concept row (cited finding
expanded to its dedup-cluster mates) and 29 through a Q2 cluster row.

## Headline judgement

The two syntheses agree on the shape of v0.1d and disagree only where they
should. Findings say v0.1d is a seam-closing release: refusal totality,
authority lifecycle, frame fence, phase coherence, canonical completeness.
Outside concepts, re-ranked against measured findings, mostly buy probes,
guardrails, vocabulary, and Reader sketches — not new kernel features. Only
four concepts survive as amendment-clause candidates, and all four are
rationale/labelling clauses attached to finding-driven batches, not imports:
typed absence SYN-C005 (batch A/C), approximant labelling SYN-C036 (batch
C), refusal-not-absorption SYN-C022 (batch A rationale), replay-as-fold
conformance SYN-C051 (batch A/F rationale). That is the discernment result:
outside literature strengthens how v0.1d is argued, labelled, and probed;
findings decide what v0.1d must fix.

## Quadrants

Candidate rows: Q1 finding+concept 37, Q2 finding alone 19 clusters
(29 findings), Q3 concept alone 9, Q4 concept contradicting finding/scope 6.

### Q1 — finding + concept (37, strongest)

Tier S probes remain SYN-C001 replay-order independence and SYN-C004
monotonicity catalogue. SYN-C003 invariance audit leaves tier S: FND-026
already measured symmetry identity-only, so the remaining work is an
observational-equivalence catalogue relative to named views, tier A.
Strongest Q1 amendment candidates: SYN-C036 with the nine fence findings
FND-001/051/054/057/077-081; SYN-C005 with absent-role crashes
FND-036/047/075 and typed absence FND-071; SYN-C051 with replay
independence FND-028 and canonical end-state gap FND-055; SYN-C022 with
refusal taxonomy/crash findings FND-011/021/047/074/075. Reader Q1
sketches (contact-history SYN-C011, partial-order SYN-C007 gated on
SYN-C001, path-dependence SYN-C012 promoted on measured anchor reversal
FND-089) are sketch-only until batches A-D settle, per milestone scope.

### Q2 — finding alone (19 clusters, 29 findings, internal repair)

No outside concept supplies the shape; these are decided on STREAM evidence
alone. Batch A: compound item identity FND-058, dead/shadowed sites
FND-019/022/076, encoding canonicality FND-085, header check FND-083,
one-place guard FND-046. Batch B: context authority FND-059. Batch C:
one-place partition FND-062, outside identity FND-008. Batch D: cadence/
context FND-088, compound identity FND-095, O derivation FND-006, phase
identity/terminal FND-094, phase options FND-096, phase pairing FND-037,
pending FND-093, state/effect FND-092, phase vocabulary FND-013. Batch E:
verb naming (6 findings) and verb signatures (4 findings), affirmation end.
Q2 is not a deficiency of the outside register: phase pairing, canonical
encoding, and naming are STREAM-native questions. B-backfill candidates
below name where literature might still help, owner-gated.

### Q3 — concept alone (9, opportunity/speculation)

SYN-C009 receptivity, SYN-C017 differentiation view, SYN-C023
no-utility guardrail, SYN-C027 fold distance, SYN-C029 hardness,
SYN-C030 unfolding pair, SYN-C034 view continuity, SYN-C040/C041 rejects.
Disposition: park or reject; none blocks v0.1d. SYN-C023 is the exception
that earns its keep as a guardrail precisely because no finding needs it yet.

### Q4 — concept contradicting finding or scope (6, explicit decisions)

- SYN-C002 shorter trace vs append-only recorded relation: end-state
  equivalence is not record equivalence. Probe as analysis only; never
  license history deletion. Demoted A to B.
- SYN-C008 views-compose vs milestone scope (no view algebra in v0.1d) and
  FND-016 parked: scope conflict, parked. Demoted A to B.
- SYN-C024 probability-as-view vs frame fence FND-001/051/054: estimates
  must never leak into enacted state. Relevance promoted C to B,
  disposition stays parked until tag-and-filter lands.
- SYN-C031 conflict/synchronisation theory vs fragmentation/refusal model:
  synchronisation telos rejected; scope batch atomicity concretely instead.
- SYN-C038 alpha/attention budget vs SYN-C023 no-utility guardrail: owner
  attention is scarce but is not alpha; parked.
- SYN-C045 link-as-state/two-log vs v0.1d one-log seam-closing scope:
  parked under KEX-Q002; sector juridical+process two-log vision is
  post-v0.1d and linked by citation, not a kernel architecture change now.

## Re-ranking (provisional ranking settled against findings)

Tiers after join: S2 A16 B16 C15 park1 reject2 (was S3 A18 B14 C13 park2
reject2). Eleven changes, each with reason in the crosswalk:

- Demoted: SYN-C002 A-B (Q4 history conflict), SYN-C003 S-A (FND-026
  settled core), SYN-C006 A-B (no-supremum pairs unexhibited FND-073),
  SYN-C008 A-B (view algebra out of v0.1d scope), SYN-C009 B-C,
  SYN-C017 B-C and SYN-C018 B-C (view duplication, usefulness unproven),
  SYN-C019 A-B (process marking is sector sketch, not v0.1d urgency).
- Promoted: SYN-C012 B-A (FND-089 measured path dependence), SYN-C024 C-B
  relevance (fence-adjacent, still parked), SYN-C046 park-B (benchmark
  programme: milestone performance is unmeasured, harness and budgets gate
  any performance claim; parked programme contents remain unread, so scope
  the harness fresh rather than reviving unread material).

No other tier changed. In particular tier S did not grow: findings
evidence demoted more concepts than it promoted, which is the expected
signature of a real join rather than a rubber stamp.

## Amendment batches A-G alignment

- A kernel safety: Q2 repairs lead (crashes via SYN-C005/C022 clauses,
  dead sites, bounds/canonicality, header, seal via SYN-C049 parked
  boundary), SYN-C051 conformance rationale. Sequence A1 crashes/bounds,
  A2 wire/seal/canonicality per milestone.
- B authority: SYN-C004 catalogue and SYN-C032 cascade probe feed amend/
  uses/validity/reach/deference decisions; SYN-C015/C014 guardrail and
  typology as rationale. Context authority FND-059 is Q2.
- C frame fence: SYN-C036 labelling clause plus tag-and-filter is the
  strongest Q1 join in the synthesis; SYN-C013 fragmentation norm and
  SYN-C024 parked estimate discipline attach here. Outside identity
  FND-008 and one-place partition FND-062 are Q2.
- D phase/derivation: almost entirely Q2 internal repair (two-axis state,
  pending, identity, O, cadence); SYN-C012/C025 Reader annotations and
  SYN-C016 genesis wording attach. Outside literature has least to say
  where STREAM is most itself.
- E naming/signatures last: Q2, SYN-C028 move-table sketch only at
  affirmation. 37 contested, 41 attempt1-open, c117 carried open.
- F measured baselines: SYN-C001/C003 probes, SYN-C042/C047/C051 rationale,
  SYN-C046 benchmark harness, SYN-C048 formalisation bridges. No amendment;
  cite and pin regression vectors.
- G parked/outside/dataset: Reader views, sector pilot SYN-C019/C020/C050,
  dataset layer-3 gaps FND-032/033/034, B-backfill queue, register id
  normalization FND-098/101. Parked is first-class.

## Decision cards in recommended order (owner, one at a time)

Not decided here. Each card in the crosswalk carries options,
recommendation, settling vector/probe, reversibility, consequences.

1. Batch A refusal totality: crash refusal code family + SYN-C022/C051
   rationale clauses.
2. Typed absence SYN-C005 + approximant labelling SYN-C036 clauses with
   fence tag-and-filter (batch C presentation).
3. Authority lifecycle: amend guards, uses lattice, validity, reach,
   deference deferral; SYN-C015 guardrail recorded.
4. Phase two-axis state and tightening refusals (batch D Q2 core).
5. Monotonicity catalogue SYN-C004 probe run.
6. Replay-order probe family SYN-C001 (+ SYN-C010 framing, SYN-C002
   analysis-only boundary).
7. Invariance observational catalogue SYN-C003 scope; header parity vs
   CRC, seal cadence/witness, canonical digest (batch A2).
8. Cascade termination SYN-C032 vectors; benchmark harness SYN-C046
   budgets; formalisation bridges SYN-C048.
9. Fragmentation norm SYN-C013; outside identity split FND-008.
10. Anchor shape/clocks and unsupported grading SYN-C025 (batch D Reader).
11. Contact-history edge definition SYN-C011; path-dependence annotation
    SYN-C012.
12. Reader view set: partial-order SYN-C007, no-supremum SYN-C006 probe,
    views-compose parked SYN-C008 — sketch which, merge which.
13. Parallel-cause contract SYN-C010.
14. Sector pilot SYN-C020/C019/C050 after dataset layer-3 replay.
15. Method vocabulary: horizon SYN-C021, standing stages SYN-C037, source
    standing SYN-C043, register id normalization FND-098/101.
16. Naming affirmation batch E last, including c117 and SYN-C028 sketch.

## Probes that settle multiple findings

- SYN-C004 monotonicity catalogue: amend, revoke, attenuation, fence,
  validity (FND-023/043/051/070/077/078).
- SYN-C001 replay family: partial-order view, contact view, view stability,
  trace analysis, parallel replay claim (FND-015/028/029).
- SYN-C032 cascade vectors: amend/uses/deference lifecycle (FND-023/024/060).
- SYN-C046 benchmark harness: performance claims, seal cadence cost,
  Reader render, dataset scale (milestone unmeasured list, FND-090).
- Dataset layer-3 replay (FND-033): delegation, batches, contention,
  corrections, late entries, multi-journal, outside split — gates sector
  and several Reader claims.

## Gaps and B-backfill candidates (owner-gated, source rule applies)

Q2 clusters where outside literature might supply shape, none started:
canonical encoding/digest identity (FND-085), seal completeness/witness
(FND-084), authority lifecycle/delegation theory beyond current register
(FND-023/056/059/060), phase/state-machine pairing (batch D), naming
method (batch E). Existing B gaps stand: origami per-source B (13 cluster
sources), EXT-SRC-003/004 thin B, EXT-SRC-019 abstract-only parked.
Recommendation: no B backfill before batches A-D decisions; backfill only
where a decision card above shows leverage and owner asks.

Duplicate/overlap merges made in the join: differentiation/predominance/
unfolding views merged into contact-history/partial-order sketch queue;
view-stability SYN-C033 derivative of SYN-C001, not independent;
benchmark programme SYN-C046 merged with milestone performance gate;
approximant labelling and typed absence kept distinct (fence presentation
vs absent-role typing) after adversarial check.

## Adversarial second pass — what was challenged

- Every Q1 claim checked that the cited finding actually needs the concept,
  not merely shares vocabulary. SYN-C044 thresholds and SYN-C026 policy
  semantics kept C/parked on that test.
- Tier S challenged: SYN-C003 demoted because findings already answered
  its core; SYN-C001/C004 retained because probes are runnable now and
  gate multiple decisions.
- Amendment candidates challenged: only clauses survive; no outside
  mechanism (dynamics, probability, lattice merge, utility, synchronisation)
  enters kernel proposals.
- Inventory honesty: findings-inventory options/recommendations are
  batch-level text repeated per row, not cluster-specific; crosswalk Q2
  rows inherit that limit and say so. Milestone report says 51 clusters;
  inventory CSV contains 52 batch+cluster pairs. Concept register ids in
  ranking-disposition.md drift from concept-register.csv for several
  concepts (e.g. cascade, finite-exact, alpha); CSV is canonical here.
  These are recorded as findings FND-103 to FND-107, not silently fixed.

## Limits

Extraction inherits uneven comparison depth (origami mapped cluster,
EXT-SRC-019 contributes nothing). Convergence is not evidence. Ranking is
judgement over register and inventory text, not re-reading every source or
re-running probes. Performance remains unmeasured until SYN-C046 harness.
Nothing adopted; owner disposes, decision cards one at a time.
