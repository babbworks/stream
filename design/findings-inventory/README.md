# Findings inventory and analysis — amendment basis

Basis for a batched Draft Spec Amendment session. Standing: inventory and
analysis only. Nothing here adopts, amends, or dispositions a finding; only
the owner records decisions, through the Decisions log or Backlog gate.

Base: `origin/main` `85c27fa` (PR #76 adaptive, #78 domain, #80 crash,
#81 fence, #82 wire, #83 phase, #84 synthesis phases 1-4 merged; findings
FND-001 to FND-101 on main, inventory row FND-102 added here). Pending: none.
 Pending snapshot
`pending-findings.csv` is now empty (header only), retained for future
parallel lanes. Total inventoried: **102 rows**, all on main after this PR.

Regenerate: `python3 design/findings-inventory/build_inventory.py`
(stdlib only; reads `design/registers/findings.csv` and
`pending-findings.csv`, writes `inventory.csv`).
Milestone report: `milestone-report.md` + `milestone-report.pdf` +
`naming-resolutions.csv`, regenerate with `build_report.py` (stdlib only;
GitHub alert callouts in the MD render as tinted commentary blocks in the
PDF, with contents page, shaded tables, and page numbers).
Material recording report: `material-recording-report.md` +
`material-recording-report.pdf` + `material-issues.csv` — twelve material
functioning/recording issues left unaddressed by v0.1d-alpha, plain and
technical terms, reader/utilization excluded appendix; regenerate PDF
with `build_material_report.py` (stdlib only, same tinted format).

## Counts

By amendment batch: A kernel safety 15, B authority 10, C frame fence 10,
D phase/derivation 11, E naming/signatures 11, F measured baselines 16,
G parked/outside/dataset 29. By register status: open 45, staged 23,
done 21, parked 13. Owner decisions queued: 55 now, 10 at verb-table
affirmation end, 13 later (parked), 24 none (done/baseline). 51
 deduplication clusters; rows in one cluster are one decision with several
evidence rows, not several decisions.

## Batches and recommendations

- **A — kernel safety (15).** Crash shapes (absent-role KeyError in all
  four cubes, settle/pending missing roles), dead/shadowed refusal sites,
  refusal taxonomy vs hundred-families, signature-enforcement permissiveness,
  one-place guard narrowness, compound item identity, header check, seal
  completeness, encoding bounds/canonicality. Recommendation: crash never
  acceptable — uniform refusal (704 family) before guards/effects, vectors
  per shape; dead sites documented as defence-in-depth or removed, undo-is
  idempotence decided explicitly; bounds enforced at decode; header parity
  (wire v2, refusal 129) or stronger check chosen with migration stated.
- **B — authority (10).** Amend bypass (third-party widening, ignored
  validity/frame, resurrection), uses lattice (begin/sample double-charge,
  record grants never consumed), validity windows, grant reach spec-only,
  context guard-rights, deference pending lifecycle spec-only.
  Recommendation: amend re-runs creation guards; reach/deference/context
  either implemented with lifecycle or revised/deferred in spec before
  freeze — spec-only authority is the recurring defect shape.
- **C — frame fence (10).** Obs balance guard agreed unguarded-but-fenced;
  measured leaks: reported grants are enacted authority, reported reserves
  block enacted postings, records promotion under-checked, bookkeeping/
  amend bypass frame derivation, reported births govern enacted use,
  one-place partition-local, outside:credit catch-all identity.
  Recommendation: tag-and-filter (frame field on grants/reserves/used,
  guards filter acting frame), records sole crossing with same s/o/k and
  one promotion, outside identity split per counterparty.
- **D — phase and derivation (11).** M1D1 unreachable, pending begin cannot
  end, pending sample negative reserve, state/effect split on
  settlement/undo, end identity skip, terminal citations, compound/move
  pairing, anchor shape/bootstrap, cadence/context, anchor-reversal two
  truths, O to-leg variants. Recommendation: two-axis item state
  (modality x lifecycle) with tightening refusals, sample never
  transitions, settlement instant-only; O spec reading kept,
  effect-location as Reader annotation (owner agreed 2026-12-12).
- **E — naming and signatures, at the end (11).** Attempt 1 DIGEST vs
  attempt 2 seed (stronger, neither definitive), 37 contested, 41
  attempt1-open, c117 unlabelled, signatures defined-proposed 128/128.
  Recommendation: judge contested names row-by-row only after A–D settle
  semantics; affirmation gate then names, signatures, replayed examples,
  phase behaviour, inclusion in v0.1c or v0.1d.
- **F — measured baselines (16).** Continuation local (32 components of
  4), cites matching, quantity conservation, monoid regularity, symmetry
  identity-only, entity contact, replay independence 20/20, refusal
  coverage closed, S/src derivation, obs separation, state map, wire/time
  and phase-pairing evidence assemblies. No amendment; cite as rationale
  and regression evidence.
- **G — parked, outside, dataset (29).** View composition/hiding, trait
  Q3, dataset gaps (handoffs tiers, gap scenarios, no real data), trace
  next-order, generated replay probes, adaptive/domain comparison
  questions, synthesis phases 1-4 inventory/concepts/ranking and register
  id-normalization rows FND-097 to FND-101. Parked is first-class; outside ideas propose, owner disposes;
  dataset layer-3 gaps gate sector/view claims.

## Conflicts and dependencies

- Spec-vs-kernel divergence is the dominant conflict class (B and A):
  reach, deference, context rights, one-place wording, phase pairing
  d-054, bounds. Each needs implement-or-revise, not silent drift.
- Fence (C) depends on authority model (B): tag-and-filter presumes grant
  and reserve objects carry frame; amend guards (B) must include frame
  (FND-080). Sequence B decisions before C implementation, C
  disposition can be decided in the same session.
- Phase (D) depends on compound item identity (A/D shared cluster):
  two-axis state needs item key pos.fact or entry-level by design.
- Wire header check (A) is the least reversible choice: format version,
  migration, second implementation. Decide after crash/bounds refusals so
  refusal-code allocation (129) is coherent.
- Naming (E) depends on D phase behaviour and signature enforcement (A):
  names for unreachable M1D1 positions (incl. c117) may carry explicitly
  open if D marks them unreachable.
- Outside synthesis (G) cross-joins this inventory; no G row blocks A–D.

## Amendment sequence proposed

1. A1 crashes and bounds (refusal-before-effect invariant).
2. B authority lifecycle (amend, uses, validity, reach, deference, context).
3. C frame fence tag-and-filter and records promotion.
4. D phase two-axis state and derivation annotations.
5. A2 wire format (header check, seal completeness, canonicality) with
   version/migration decision.
6. F baselines cited as evidence in each amendment rationale.
7. E naming/signatures affirmation at the end, Verb Table v1 gate.
8. G parked rows triaged only where owner queues a probe.

Each decision: finding cluster, evidence source, options, recommendation,
settling vector, reversibility, spec sections — all in `inventory.csv`
columns. Decisions clickable one at a time for the owner; outcomes enter
Decisions log/Backlog, then a Draft Spec Amendment document. This
inventory is the basis, not the amendment.
