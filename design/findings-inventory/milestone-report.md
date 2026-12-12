# STREAM milestone report — findings, integrity, performance, and the road to v0.1d

**Date:** 2026-12-12. **Standing:** opinionated analysis and proposal.
Recommendations are labelled **Recommendation** and are not adopted spec.
Only the owner records decisions. Evidence is cited by bare finding id
(FND-001 to FND-102), atlas, signatures, state map, fence, phase, crash,
wire/time, dataset, and outside-comparison registers.
**Purpose:** create v0.1d setting up flawless integrity and performance —
integrity across seals, refusals, authority, frame fence, phase,
derivation and canonicality; performance across encoding, replay, views
and dataset scale, with measured limits and honest unmeasured areas.

## Executive opinion

STREAM's mathematical core is sound and unusually well measured for a
draft: 128 positions, 768 continuations in 32 islands of 4, regular
8-map monoid, derivation checked, quantities conserve, citations form a
matching in workshop data, signatures defined-proposed 128/128. The draft
is **not yet integrity-flawless**. Its defects are not in the coordinate
system; they are at the seams where spec, kernel, wire and Reader
disagree: crashes instead of refusals, reported authority leaking into
enacted state, phase state/effect split, amend bypassing creation guards,
spec-only authority features, seal completeness unstated, canonicality
gaps. Every one is now measured, clustered, and dispositionable. That is
the milestone: unknowns have become a finite decision queue — 102 finding
rows, 51 clusters, 55 decisions now, 10 at verb-table affirmation end,
13 parked, 24 baseline/no-decision.

**Recommendation.** v0.1d should be a *seam-closing* release, not a
feature release: refuse-never-crash invariant, authority lifecycle
completed or spec pruned, frame tag-and-filter, two-axis phase state,
wire version 2 header check with bounds and canonicality, seal
completeness stated with witness option, Verb Table v1 affirmed at the
end. No new relations, no view algebra, no sector claims in v0.1d.
Compromise: some spec-only features (reach, deference) may be deferred
explicitly rather than implemented; that is honest scope reduction, not
failure. Consequence of accepting: v0.1d logs are stricter — some
currently-accepted shapes refuse — so migration and vector updates are
part of the release, not an afterthought.

## Evidence base

Atlas batches 1–3 (continuation, twins, monoid, F/S/O census, quantity,
refusal coverage 30/30 codes probed, authority chains 45/45, contact
matching, symmetry identity-only, replay independence 20/20 narrow);
signatures batches 1–4 (128/128, examples 96 accepted 32 refused,
M1D1 unreachable in every cube); state/authority map (19 objects, 87
transitions, 24 invariants, 23 authority operations, 20 gaps); frame
fence 20 probes; phase pairing 3,392 probes; crash/dead-site 23 probes;
wire/time 17 corruption + 24 time probes; dataset three layers
(Reader 33, 52 vectors, workshop 9,108, handoffs 2,327, gap scenarios);
outside comparisons register (adaptive, domain, Ball, Petri, Winskel,
origami, Anaxagoras, Aaronson, Macauley). Inventory:
`inventory.csv`, batches A15 B10 C10 D11 E11 F16 G29.

## Integrity — what flawless means here

Flawless integrity is five invariants, each testable:
1. **Refusal totality:** every encodable entry either accepts with stated
   effect or refuses with a code; never crashes, never half-applies.
2. **Authority soundness:** no act without live authority in its frame;
   amend/revoke/validity/uses cannot widen beyond creation.
3. **Frame separation:** reported claims cannot create enacted authority,
   reserves, clock, or births except through records promotion.
4. **Phase coherence:** state transition and relation effect agree;
   sample observes, settlement posts, undo reverses effect.
5. **Canonical completeness:** one logical log, one byte identity;
   seals state exactly what completeness they prove.
Current draft violates all five in measured places. v0.1d closes them.

## Performance — measured and unmeasured

Measured: wire census W01–W13 3,721 bytes, 52 entries, 71 facts
(50 explicit, 3 context, 2 move, 16 inherited — inheritance is the
compression story); sealed flips 2,288 decoder-accepted 0; continuation
locality bounds neighbourhood work; contact matching bounds citation
fan-in at 1 in workshop shape; replay independence permits parallel
replay of contact-disconnected entries in principle.
Unmeasured, honestly: throughput entries/sec, memory at 100k/1M entries,
Reader render latency, seal cadence cost, Rust implementation parity,
view computation cost, dataset layer-3 scale. **Recommendation:** v0.1d
ships benchmark harness and budgets (replay 9,108-entry workshop and
100k generated tier, memory ceiling, Reader first-render) before any
performance claim; header parity is O(1), tag-and-filter O(1) per guard,
two-axis state O(1) per item — none of the integrity fixes is a
performance risk. Seal cadence is the real trade: frequent seals bound
unsealed exposure (1,768 unsealed flips, 530 kernel all-accepted) at
hash cost; recommend segment seal at most 256 entries or time bound,
witness/signed head external for completeness.

## Block A — kernel safety (15 rows)

Issues: absent-role KeyError crashes all cubes (FND-021, FND-047,
FND-075); dead/shadowed sites and 710 wire-shadowed (FND-019, FND-022,
FND-076); refusal taxonomy mismatch (FND-011); permissive absent roles
(FND-036); one-place guard narrow (FND-046); compound item identity
(FND-058, FND-095); header check, seal limits, encoding bounds
(FND-083, FND-084, FND-085, FND-090).
**Recommendation:** refuse-never-crash invariant, 704-family refusal
before guards/effects, vectors per crash shape; dead sites documented
defence-in-depth except undo-is registry fixed or idempotence affirmed;
bounds at decode (varint 2^63−1, entry 65,536); wire v2 even parity
header byte2 bit0 refusal 129 as minimum, CRC-8 entry profile if owner
wants payload cover — parity is cheaper, CRC is stronger; my opinion:
parity now, CRC profile reserved, because seals already cover payload
when present and unsealed exposure is a cadence problem.
Consequences: stricter decode, version migration, re-encoded vectors,
second implementation must match. Compromise: parity misses double-bit
and H-flip; stated, not hidden. Other considerations: canonical
spelling digest identity decision (spelling vs logical) affects every
hash; choose logical identity with canonical encoding enforced.

## Block B — authority (10 rows)

Issues: amend widening/ignored fields/resurrection (FND-023), uses
double-charge and never-consumed record grants (FND-024), validity
(FND-004, FND-025, FND-087), reach spec-only (FND-056), context
guard-rights (FND-059), deference pending spec-only (FND-060).
**Recommendation:** amend re-runs creation guards including frame;
uses consumed once per act (begin/end pair one, sample zero for
authority, pending zero settle one, record grants consumed or removed);
validity empty=infinite, inverted=refuse at creation, no-clock windowed
dead stated; reach and deference implemented with lifecycle or deferred
in spec text — opinion: implement reach (small), defer deference
lifecycle to v0.2 with warnings retained. Consequences: grant semantics
tighten, existing logs with widened amends become non-conforming;
migration note required. Compromise: deferring deference leaves
acknowledgement advisory.

## Block C — frame fence (10 rows)

Issues: obs guard agreed fenced (FND-001), leaks grants/reserves
(FND-051, FND-057, FND-077, FND-078), promotion under-checked
(FND-079), bookkeeping bypass (FND-080), reported births (FND-081),
one-place partition-local (FND-062), outside:credit catch-all (FND-008).
**Recommendation:** tag-and-filter frame on grants/reserves/used;
records sole crossing same s/o/k, one promotion, amount adjust reason
only; bookkeeping/amend F0 no-src; reported births provisional until
promotion or enacted use; outside identity split per counterparty,
boundary account retained. Consequences: reported entries lose silent
power — intended. Compromise: register numbering stays global;
birth authority separable from numbering. Performance O(1) filter.

## Block D — phase and derivation (11 rows)

Issues: M1D1 unreachable, pending begin/sample defects, state/effect
split, end identity, terminal citations, compound/move (FND-037,
FND-092 to FND-096), anchor shape/cadence/reversal (FND-086, FND-088,
FND-089), O variants (FND-006), sample vocabulary (FND-013).
**Recommendation:** two-axis modality x lifecycle, sample never
transitions or creates reserve, settlement instant-only, undo instant
or reversal interval, end identity check, terminal citations refused
except sample readings, item key pos.fact, M1D1 marked unreachable,
anchor c34 shape enforced, kernel/support clocks labelled separately.
O spec reading kept, effect-location Reader annotation. Consequences:
item-state rewrite, PPV vectors become conformance. Compromise:
pending-in-progress adds state; simpler than current split defects.

## Block E — naming and signatures, at the end (11 rows)

Signatures 128/128 defined-proposed, examples replayed, attempt 2
stronger base, 37 contested, 41 attempt1-open, c117 unlabelled
(FND-007, FND-020, FND-035 to FND-063 passim). **Recommendation:**
accept attempt 2 for all 41 attempt1-open; contested resolutions in
appendix (mostly attempt 2, attempt 1 where clearer: PREPARE, WAKE,
DELEGATE); c117 SELF_REVOKE proposed but carried explicitly open while
M1D1 unreachable. Signature enforcement semantic-first in v0.1d,
kernel tightening only absent-role crashes (Block A). Consequences:
names freeze at affirmation; renaming after is breaking. Compromise:
unreachable positions carry names for completeness, marked unreachable.

## Block F — measured baselines (16 rows)

Continuation local, matching cites, conservation, monoid regularity,
symmetry identity, entity contact, replay independence, coverage
closed, derivation measured, state/wire/phase evidence assemblies.
**Recommendation:** no amendment; cite in rationale, pin regression
vectors, benchmark against workshop tiers. Other consideration:
replay independence narrow (grant/root-heavy) — generated probes
FND-029 before parallel-replay claim.

## Block G — parked, outside, dataset (29 rows)

Views/trait, dataset gaps, trace, adaptive/domain questions.
**Recommendation:** keep parked; dataset layer-3 replay before sector
or view claims; outside Posture B candidates (contact-history view,
no-supremum annotation) sketch-only until A–D settle. Consequences:
v0.1d scope stays seam-closing. Compromise: Reader view work waits.

## v0.1d scope, sequence, gates

Sequence: A1 crashes/bounds, B authority, C fence, D phase, A2 wire
version/seal/canonicality, F evidence cited, E naming affirmation,
G triage. Gates: refusal totality fuzz, authority/fence/phase vector
suites, wire second implementation, benchmark harness budgets,
migration note for stricter acceptance, Verb Table v1 affirmation.
Non-goals: new relations, view algebra, sector models, path-schema
pilot (held), trait set, deference lifecycle if deferred.
Decision queue for owner buttons, grouped: crash refusal code, undo-is
idempotence, header parity vs CRC, seal cadence/witness, canonical
digest, amend guards, uses lattice, reach implement/defer, deference
defer, context rights, fence tag-and-filter, promotion rules, births
provisional, outside identity split, phase two-axis, M1D1 unreachable,
anchor shape, clocks labelling, O annotation, signature enforcement,
naming appendix, c117, benchmark budgets, v0.1d scope.

## Appendix — naming resolutions proposed

Full table in `naming-resolutions.csv`: 37 contested with proposed
resolution and rationale, 41 attempt1-open accepted attempt 2, c117
SELF_REVOKE carried open. Naming judged at affirmation end, after
semantics A–D, per owner direction.

## Final section — vision: the spec at its best

STREAM at its best is a universal logging system where every act that
matters can be recorded once, in a form small enough to carry anywhere
and strict enough to replay identically forever. Not a database, not a
workflow engine, not a blockchain: a log with a coordinate system. The
128 positions are the wager — that human and machine acts, across
domains, decompose into frame, substance, modality, ownership, relation
and direction, phased as sample, end, begin, instant. Atlas evidence
says the wager is coherent: continuation local in 32 islands, monoid
regular, symmetry exhausted by naming. Reachable points versus graph
disconnection is the central fitness question. Continuation reaches
only 768 of 16,384 ordered pairs; most positions cannot become most
others. Opinion: that disconnection is fitness, not defect. A universal
log should make unlawful transformations unrepresentable as continuations
and force them to be new acts with new authority. Reachability belongs
to citation, grant, and records promotion — explicit links — not to
silent coordinate drift. The graph's islands are the type system.

Integrity vision: refusal totality as hospitality. Every refusal code
is a sentence the system can say instead of crashing, corrupting, or
quietly widening authority. Seals prove prefix integrity; completeness
is witnessed externally, never pretended. Authority is a chain that can
only narrow. Reported claims are first-class citizens behind a fence,
promoted only by records acts that own their consequences. Phase tells
the truth about time: sample observes without touching, begin opens,
end closes with identity, instant completes. Derivation is checked,
never trusted. Canonical bytes make identity portable across machines,
decades, and implementations — Rust, Python, Lean agreeing bit for bit.

Performance vision: small entries, inherited context, local
continuation, matching citations, contact-disconnected parallel replay,
computed views cached against seal heads. The workshop shape — 9,108
entries, books as leaves, one intake hub — warns that real logs
concentrate at boundaries; design for boundary hubs, split outside
identity, never let a catch-all become the system. Reader vision:
views are lenses with stated hiding rules, reported-not-owned always
labelled, kernel and support clocks never conflated, contact and entity
concentration shown honestly. Sector vision: manufacturing first,
Petri nets as challenge map, two logs juridical and process linked by
citation, practitioner process before sector claims. Dataset vision:
curated, generated, real labelled forever; synthetic never masquerades.

Compromises accepted: stricter v0.1d refusals break some accepted
shapes; deference may defer; parity is minimum not maximum; names
freeze with unreachable positions marked; performance budgets precede
claims. What STREAM must not become: a general workflow platform, a
token ledger, an AI-agent permission bypass, a view framework without
hiding rules, or a spec that grows by accretion without refusal
totality. Keep the coordinate small, the fence real, the log replayable,
and every finding dispositioned in the open. That is the reachable
point worth reaching; the disconnected remainder is where new acts,
new authority, and owner judgement belong.
