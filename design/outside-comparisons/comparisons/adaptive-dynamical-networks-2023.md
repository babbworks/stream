# Outside comparison — Berner et al., "Adaptive dynamical networks" (2023)

**Date:** 2026-12-12. **Introduced by:** the owner, 2026-12-11, as one of
five polycursion sources. **Full comparison explicitly asked by the owner
2026-12-12**, replacing the summary-level document of the same date; this
is the stated exception to the owner source rule for this source only
(domain theory, EXT-SRC-005, stays summary-level). **Source read status:**
read in full, section by section (§§1–16, acknowledgements; references
[1]–[577] skimmed by sampling, not entry by entry), in
arXiv:2304.05652v1 (submitted 12 April 2023). Published version:
*Physics Reports* 1031, 1–59 (2023), DOI 10.1016/j.physrep.2023.08.001;
textual identity between arXiv v1 (pre-acceptance, longer pagination)
and the published version is **not** claimed, post-April revisions are
unexamined, and licence is **not verified** for either version
(institutional records describe the journal article as open access; no
specific licence was verified against the publisher). Citation and link
only; no PDF committed. Figures not visually inspected; claims rest on
prose and captions. **Baselines:** six-document master overview set
(register `README.md`), pinned to main `00cb02e` (2026-12-12, PR #74
merged), plus dataset base `design/dataset/` (PR #71), mathematical
atlas, kernel explorations KEX-Q001/KEX-Q002, and prior comparisons
polycursion, Macauley–Mortveit, Petri nets, Winskel, Ball. Origami
comparison is the owner's model for assessment style; Ball is the recent
exemplar for layout. **Standing:** research comparison only, never
normative. Registration is not adoption; nothing here changes spec,
kernel, or Reader. v0.1c is draft, not frozen; freeze-deferred items
(O rule, case mechanism, trait set, launch cluster) and open d-093 are
not settled by anything here. Sample phase 00 is a fourth phase (gauge
reading, distinct treatment), beside end 01, begin 10, instant 11.

**Postures (owner, 2026-12-12):** Posture A (compare as-is) by default.
Two Posture B candidates are marked explicitly (DC1 Reader view, DC2
sector-model rule declaration), minor, with guardrail fields. Imported
ideas propose, the owner disposes; parked work is first-class, promotion
only by owner decision or Backlog.

**Source-layer note.** This is a review/survey, not primary research:
most results are `reported result` (attributed to cited models), the
definition/classification in §§2–3 is the authors' `synthesis`, §15
rigour assessment and §16 open problems are `authors' assessment`, and
phenomenon catalogues (§14) mix reported results with synthesis framing.
Model-specific numbers are not constants of nature. Nothing in the
review is a theorem about STREAM; every candidate carries a STREAM-side
settling test.

**Glossary and non-identities (load-bearing terms).**

| Term in source | Work it does there | Nearest STREAM term | Non-identity |
|---|---|---|---|
| adaptive network | node states and connectivity co-evolve; link change is an explicit function of node state (§2.3) | contact/entity graph changing through recorded acts | STREAM link change is authored under authority, not a function of state; temporal/scheduled change is excluded by source and is not adaptive either |
| node state | continuous/discrete dynamical variable per node | derived end state per entity (balances, grants, memberships) | STREAM state is replay-derived from entries, exact, not integrated |
| link / weight / delay | adjacency, coupling strength, transmission delay as state variables | grant, delegation, cite/contact edge, anchor timing | a grant has issuer, scope, validity, refusal; a weight has magnitude only |
| event-based adaptation | structure constant between threshold-triggered jumps (§3.3.1) | discrete log entry changing graph | STREAM events are submitted acts checked by guards; source events fire when equation crosses zero, nobody submits |
| continuous adaptation | link variable flows continuously, incl. discrete-time systems (§3.3.2) | no counterpart; nearest quantity steps | STREAM quantities are whole steps, finer refused; no flow |
| slow/fast adaptation | timescale separation parameter epsilon, analytic limits (§3.5) | phases sample/end/begin/instant; anchor clock | phases are entry coordinates, not rates; sample 00 is gauge reading, not slow variable |
| rewiring | link endpoint changes, often link number conserved | revocation plus new grant; delegation re-pointing | STREAM links not conserved, endpoints typed, re-pointing is two acts with authority each |
| topology as memory | connectivity stores history dynamics reads back (§10.2) | log as memory, graph as derived view | flagship source example is low-dimensional (three variables); STREAM memory is whole ordered history, exact |
| fragmentation / consensus | opinion groups disconnect / one opinion absorbs (§9.3) | authority fragmentation; refusal cascades; partition | STREAM fragmentation can be legitimate structure, consensus is not telos |
| synchronisation / cluster / chimera | phase coherence, frequency groups, coherent+incoherent coexistence (§14) | batch all-or-nothing; grouped entries; partial agreement views | clusters are not views; chimera terminology weak/strong must not be imported loosely |
| closure / mean-field | approximate higher moments / continuum limit (§15) | view aggregation over log | STREAM aggregation can be exact computed view; approximation is choice, not necessity |
| adaptation rule | fixed function h/H and parameters governing link change | kernel laws + genesis policy pack | rule itself does not evolve in source; STREAM policy is stated at genesis, law-level, authored |
| inverse problem | infer topology/rule from observed dynamics (§§10.5, 16) | inferred contacts from trace | STREAM contacts are recorded or inferred-labelled; inference never becomes record |

## 1. What Berner et al. actually say

### 1.1 Definition and exclusions (§§2–3)

`Synthesis/definition.` An adaptive (coevolutionary) network: nodes have
dynamical states, connectivity (links, weights, delays) is itself a
dynamical variable whose evolution **depends explicitly on node
states**, and changing connectivity feeds back on node dynamics (§2.3).
Binary, weighted, and adaptive-delay forms are given; delay adaptation
is much less studied (§13). Scope is simple pairwise networks;
higher-order interaction needs hypergraph/simplicial machinery outside
core formalism (§2.1–2.2). Excluded: temporal networks (structure on
prescribed/empirical schedule independent of state), growth models
without node dynamics, single-unit adaptivity absorbable into node
model, vertex gain control (§3.1–3.2, §7.1). Borderline cases exist in
review itself; adaptive is not synonym for time-varying.

Classification axes are independent: event-based (jump when event
function hits zero; spatial threshold or temporal periodic) vs
continuous adaptation (also applies in discrete time), and slow vs fast
link timescale, with tractable theory often in separation limits
(§3.3–3.5). Paradigm continuous model: adaptively coupled phase
oscillators, continuous surrogate for spike-timing-dependent plasticity
(STDP), small epsilon often assumed (§3.4). Whether continuous rules
approximate event rules beyond oscillator/STDP cases is open (§16).

### 1.2 Applications surveyed (§§4–13)

`Reported results`, model by model. Neuroscience: STDP weight jump
depends on pre/post spike order, sign rule not universal, form varies
and can reverse; structural plasticity creates/deletes connections for
homeostasis, slow, parameters model-specific (§4). Physiology:
two-layer oscillator multiplex, sepsis hospitalisation comparison
qualitative (§5). Machine learning: deep network adaptive during
training, static at inference; reservoir plasticity rules fixed (§6).
Control: edge-based gain adaptation, edge snapping, cluster control
(§7). Power grids: swing equations with inertia rewritten **exactly**
as adaptively coupled oscillators via pseudo-coupling weights, on
invariant submanifold, base topology unchanged, transmission-line
dynamics not covered (§8). Social: adaptive cooperation,
bounded-confidence, adaptive voter model — low rewiring metastable
then consensus absorbing, high rewiring fragmentation frozen near
initial proportions; directed variant fragments at arbitrarily small
rewiring, hypergraph variant amplifies imbalance toward consensus;
no numeric critical rewiring stated (§9.3). Epidemiology: adaptive
SIS rewiring away from infected raises invasion threshold, accumulates
susceptible–susceptible links, with sufficiently strong rewiring
bistability, hysteresis, explosive discontinuous transitions; topology
as memory written/read by dynamics, yet captured by three variables
(§10). Transport: conductance adaptation acts toward minimising
dissipation, tree/cycle balance; epidemic–transport multiplex example
explicitly **not adaptive** without feedback (§11). Climate: proposal
only, no genuinely adaptive model known to authors. Adaptive delays:
scarce, theoretically hard, history makes phase space
infinite-dimensional (§13).

### 1.3 Phenomena (§14)

`Reported results + synthesis.` Complete synchronisation (classical
master-stability fails, adaptive extension needs constant row sum),
frequency clusters even for identical oscillators, solitary states,
recurrent synchronisation from slow adaptation plus asymmetric rules
plus recurrent node dynamics, self-organised noise resistance, rich
multistability, explosive synchronisation by several mechanisms
(generic codimension-two effect, not unique to adaptivity),
heterogeneous nucleation, chimera states. Caveats stated: several
phenomena occur without adaptivity; heterogeneity/inertia/multiplexing
produce analogues; globally coupled chimera-like states, strong
chimera permanence unproved, weak chimera definition so weak ordinary
multiclusters qualify. Terminology discipline is part of source.

### 1.4 Methods and limits (§§15–16)

`Authors' assessment.` Rigorous theory still in its infancy.
Mean-field/graphon limits proven only for special local linear rules;
general adaptive case beyond current techniques, full case unresolved.
Moment equations unclosed hierarchy; closures postulated, no general
rigorous solution; pair approximation empirically good in many cases,
adaptive SIS well-behaved under almost all schemes, adaptive voter
poor under all common schemes — even sophisticated approximation
overestimates transition by about 20 percent because fragmentation
makes correlation length system diameter, breaking mixing assumption.
Slow-manifold reduction needs normal hyperbolicity, generically lost
even on triangle motif. Two-parameter bifurcation framing: static
parameter vs adaptivity strength. Open: event/continuous approximation
transfer, small-to-large generalisation, mean-field, multilayer/
hypergraph interplay little investigated, inverse problem estimating
topology/rule from dynamics little studied, no comprehensive theory of
which topological features process senses or what topology reveals
about changes that shaped it.

Adaptation rule itself is fixed in core formalism: function and
parameters given, state evolves under rule, rule does not evolve.
Meta-adaptivity examples add modulating variable to still-specified
rule form (§8.3); training adapts weights by fixed rule (§6).

## 2. Points of genuine contact with STREAM

Contact is not identity. Each row states checkable form.

| # | Contact | STREAM side | Source side |
|---|---|---|---|
| C1 | **Co-evolution, authored form.** State and interaction graph change together, each constraining next possibilities. | Grants/delegation/revocation change who can act; balances/memberships change what acts pass; T4 already decided: changing link alters later possibilities (d-067, vectors). Checkable: contact-graph history over dataset workshop/handoffs, hub outside:credit, cites matching — graph change per recorded act, not per state function. | Definition §2.3: link evolution explicit function of node state, feedback closed. |
| C2 | **Event-based rewiring nearest act shape.** Discrete jump, structure constant between events. | Entry is discrete act; graph constant between entries in replay order. Edge snapping / structural link birth-death nearest grant/revoke/birth shapes. Checkable: typology EXT-WORK-043 mapping event function, threshold, jump against issuer, guard, refusal — authority column empty on source side. | Event-based §3.3.1, edge snapping §7, structural plasticity §4.2. |
| C3 | **Order is semantic.** STDP sign depends pre/post order; sequence changes outcome. | Log order, replay order, Macauley–Mortveit update sequence, EXT-WORK-001 swap probe. Physical precedent only; STREAM order effect is guard/authority, not timing window. Checkable only by replay probe, not analogy. | STDP §4.1, order-sensitive jump, sign not universal. |
| C4 | **Topology as memory, inverted.** Current graph encodes past dynamics. | STREAM inverts: log is memory, current graph derived view; history exact and inspectable, not compressed into topology. Source flagship memory low-dimensional, warning against romanticising graph-as-record. Checkable: same current graph, different histories, different verdicts on next entry — construct vector pair. | Adaptive SIS §10.2, three-variable capture. |
| C5 | **Path dependence / hysteresis warning.** Invasion threshold differs persistence threshold; stable state depends route. | Current-state-only Reader views mislead: grant history, revocation, correction, anchor path determine admissibility. EXT-WORK-044 extract; DC1 view candidate. Checkable: view that shows route, not only state, on dataset traces. | SIS hysteresis/explosive §10.2, explosive sync §14.7, multistability. |
| C6 | **Fragmentation is regime, not failure.** High rewiring freezes partition; low rewiring consensus absorbs. | Authority fragmentation, partitioned journals, outside boundary split per counterparty (dataset layer 3) can be legitimate; consensus/absorption would erase distinctions STREAM preserves. Checkable: sector models state whether partition is intended, refused, or accidental. | Voter §9.3, directed/hypergraph opposite sensitivities. |
| C7 | **Closure failure under fragmentation.** Aggregation assumptions break when correlation spans system. | View aggregation over partitioned/fragmented log: averages, hubs, counts can mislead exactly where structure matters; exact computed views avoid closure necessity but not interpretive aggregation error. Checkable: aggregate view vs per-partition view on workshop tiers. | Moment closure §15.2, voter ~20 percent overestimate. |
| C8 | **Slow structure, fast acts — as question.** Timescale separation makes theory tractable, generically fragile. | Genesis/policy/law slow, entries fast, sample 00 gauge distinct; but phases are coordinates not rates, anchor clock authored. Contact is question: which STREAM layers may be treated quasi-static in a view, and where hyperbolicity-loss analogue — small policy change, large admissibility change — appears. | Slow/fast §3.5, slow manifold §15.4 generic loss. |
| C9 | **Rule fixed, state evolves; meta is extra variable.** | Kernel laws + genesis policy fixed for log; policy pack binding/amendment is recorded act, not rule learning. Meta-adaptivity beside pack/version change: still specified form, owner-gated. Checkable: sector model declarations DC2. | Fixed h/H §§2.3, 6, 8.3 meta-adaptivity. |
| C10 | **Inverse problem discipline.** Dynamics do not identify topology/rule. | Inferred contacts from trace are invention risk (EXT-OBS-152); dataset hub concentration is measured contact shape, not authority. Source open problem strengthens reported-not-owned labelling. Checkable: any inferred-edge view labels inference, never writes back. | Inverse §§10.5, 16 little studied. |
| C11 | **Transport/power vocabulary for stream-irl.** Conductance, dissipation, cascading failure, solitary node. | Manufacturing/industrial pilot EXT-WORK-030: cell conductance analogue is throughput under grant/resource holds; cascade analogue refusal/revocation cascade; power equivalence is reformulation, not physical rewiring — vocabulary only, thresholds stated entries. Petri deadlock/reachability remains nearer formal tool. | Transport §11, power §8 pseudo-coupling caveats. |
| C12 | **Second-log question, weak genuine contact.** Link variables promoted to state variables with own law. | KEX-Q002 two-or-more logs: process log beside verb log would promote interaction/process state to recorded layer. Source shows promotion changes dynamics and theory difficulty; does not show STREAM needs it. Checkable only in kernel explorations, settling test there. | Link variables as state §§2.3, 3.4; delay history §13. |

| C13 | **Feedback loop deliberately broken.** Sensing cannot rewire. | Sample 00 gauge reading and reported F=1 state do not move authoritative state; actor must enact grant/amend/revoke under authority. Honest coevolution analogue is two-entry authority-visible loop, gap shown not smoothed. DC1 view must separate explicit cite/under/acknowledge links from mere succession inferred. | Closed state-to-link feedback definition section 2.3. |
| C14 | **Delay as recorded pending, weight as grant terms.** | Anchors-only authority clock, valid windows, deference-pending, begin/end open intervals, anchor reversal unsupported marking: delay attributable entry, not propagation lag. Scalar weight collapse loses grant actions limit uses valid reach clipping widening-as-new-grant. | Adaptive delays section 13, weighted links sections 2-3. |
| C15 | **No hidden variables, disagreement recorded.** | Verdict-relevant state entry pack or genesis policy, unresolved bits marked; conflicting reported entries coexist observed, deference warns without refusing, link not dissolved to resolve disagreement. Node set monotonic births consume indices, nothing deleted. | Slow hidden link variables recurrent sync section 14.4, voter rewiring section 9.3. |

## 3. Points of sharp divergence — do not force matches

1. **No authority, validity, or refusal.** Links change because
   equation says so; nobody grants, nobody refused, no issuer, scope,
   expiry, or appeal. STREAM graph change is juridical act under
   authority; refusal is first-class recorded outcome. This is central
   divergence, already EXT-OBS-211.
2. **Continuous approximate statistical vs exact discrete.** ODEs,
   densities, closures, limits, simulations vs finite append-only log,
   deterministic replay, exact quantities, stored bits checked 500.
   No mean-field STREAM; approximation in STREAM is view choice.
3. **Synchronisation/consensus telos inverted.** Source success often
   coherence, consensus, stabilisation. STREAM preserves distinctions,
   order, typed absence, partitioned authority; absorption erases what
   record exists to keep.
4. **Nodes fixed homogeneous, links conserved; STREAM entities minted
   typed heterogeneous, links not conserved.** Births, boundaries,
   kinds, principals, books, resources; grant creation is not rewiring
   conserved edge.
5. **No 128/monoid/768, phases, Reader.** No combinatorial position
   algebra, no sample/end/begin/instant coordinates, clusters are not
   views, frequency is not phase. Any mapping there is verbal only.
6. **Adaptation rule given, genesis authored.** Source rule fixed by
   modeller, parameters tuned; STREAM genesis states policy, roots,
   seed — forced/authored breaking (Ball C2, EXT-WORK-035), not
   emergent rule discovery. Meta-adaptivity is not self-amending law.
7. **History compressed vs history retained.** Source topology/delay
   history is state compression, often low-dimensional or
   infinite-dimensional function space; STREAM retains ordered entries
   and replays. Hysteresis in source is warning, not mechanism import.
8. **Phenomena conditional, analogues confounded.** Clusters, chimera,
   explosive transitions regime/architecture dependent, occur without
   adaptivity, terminology weak/strong. Importing phenomenon names
   into STREAM prose without conditions would overclaim.
9. **Review, not primary source; version limits.** Reported results
   need primary citation before load-bearing use; arXiv v1 read,
   published identity/licence unverified, figures not inspected,
   references sampled. Companion Perspectives arXiv:2303.01459 not
   ingested.

## 4. Specific insights / questions

### Confirmed resonance

- **R1 — Link change alters later possibilities, already STREAM law.**
  Adaptive feedback restates T4 in outside language; STREAM form is
  stronger: recorded act, guard-checked, reversible on record (C1).
- **R2 — Current state insufficient, route matters.** Hysteresis,
  multistability, fragmentation confirm path/history views over
  snapshot views; STREAM replay already embodies route (C5).
- **R3 — Aggregation fails where structure fragments.** Closure
  failure is external evidence for per-partition, refusal-showing
  views, against smooth aggregate summaries (C7).
- **R4 — Inference humility.** Inverse problem open in source;
  inferred contact/authority in STREAM must stay labelled inference
  (C10, EXT-OBS-152).

### Open question for the owner

- **Q1 — Fragmentation: intended structure or warning?** In sector/
  organisational models, when is partitioned authority the design,
  when refusal cascade/fragmentation failure? Source regimes give
  vocabulary, owner gives norm (C6).
- **Q2 — Contact-history view wanted?** DC1 below: graph change per
  entry, route to current graph, refusals shown. Owner framing which
  edges count: grants, cites, contacts, outside boundary?
- **Q3 — Rule declaration discipline for sector models?** DC2 below:
  every stream-irl adaptive model states rule, who can change it,
  what refusal means, threshold entries. Wanted as modelling
  convention or left to pilot?
- **Q4 — Companion source scoping?** Perspectives on adaptive
  dynamical systems arXiv:2303.01459 noted not ingested; log summary
  only if introduced, or leave unscoped? Climate/multilayer gaps
  likewise unprobed.

### Amusing comparison only

- **A1 — Chimera log.** Coherent and incoherent groups coexisting
  beside a log with accepted and refused entries: verbal only, weak
  chimera definition would qualify almost anything; do not build.
- **A2 — Edge snapping grant.** A grant that snaps shut when threshold
  crossed is a nice cartoon of revocation; authority, notice, and
  record are exactly what cartoon omits.

### Design-change candidates (Posture B, revisionary)

- **DC1 — Contact-history / path-dependence Reader view.**
  - Proposed change: computed view over positions showing contact/
    authority graph changes per entry (grant, delegate, revoke, birth,
    boundary, refusal affecting graph), current graph beside route
    that produced it, partition/fragmentation state per stated edge
    definition. No kernel change, no stored data.
  - Fundamental touched: Reader views / derived quantities.
  - Layer: profile_reader. Change scale: minor.
  - Invariants preserved: views computed never written back (d-085),
    replay determinism, append-only, kernel acceptance untouched,
    inferred edges labelled never owned, refusals shown not smoothed.
  - Invariants broken/at risk: none identified; interpretive risk
    dynamics language implying state-function rewiring. Mitigation:
    discrete per-entry changes, issuer/guard shown, no interpolation.
  - Reversibility: view dropped without trace in any log.
  - Settling test/vector: sketch on dataset workshop tier and Reader
    33 log; settles if reader answers how current authority graph
    arose and what refused faster than line view, fails if decorates.
  - Owner decision: Q2, edge definition, disposition via Decisions/
    Backlog gate only.
- **DC2 — Adaptation-rule declaration for stream-irl sector models.**
  - Proposed change: modelling convention, not kernel: any sector
    model using adaptive vocabulary declares rule form (event/
    continuous), timescale claim, who may change rule/links, refusal
    counterpart, threshold entries for continuous measures, partition
    intent. Recorded in pilot note, not log format.
  - Fundamental touched: organisational modelling discipline.
  - Layer: organizational. Change scale: minor.
  - Invariants preserved: kernel/spec untouched, exact quantities,
    authority/refusal first-class, no dynamics imported into kernel,
    Petri questions remain formal check.
  - Invariants broken/at risk: none; risk bureaucratic template
    theatre. Mitigation: one-page declaration inside EXT-WORK-030
    pilot only, assessed by practitioner counterpart.
  - Reversibility: convention set aside, pilot note retained.
  - Settling test/vector: apply to one named manufacturing process
    model; settles if declaration exposes missing authority/refusal/
    threshold decisions before modelling, fails if restates obvious.
  - Owner decision: Q3, pilot process/counterpart via EXT-WORK-030.

No other Posture B candidate proposed. In particular no dynamics,
probability, continuous weights, synchronisation objective, or
self-modifying rule in kernel; KEX-Q002 remains kernel-explorations
question, C12 is contact pointer only.

## 5. Suggested work — tests, probes, sketches, questions

Registered parked unless owner queues.

1. **Contact-history view sketch (Q2, DC1).** Paper sketch on workshop
   tier + Reader 33, discrete changes, refusals, partition state.
   Settling: reader-task test in DC1. Posture revisionary_candidate,
   minor, profile_reader. Size S.
2. **Adaptation-rule declaration in sector pilot (Q3, DC2).** One-page
   declaration inside EXT-WORK-030 pilot. Settling: practitioner
   review exposes missing decisions or clean negative. Posture
   revisionary_candidate, minor, organizational. Size S, prerequisite
   pilot named.
3. **Deduplicated into existing rows, not new rows.** (a) Rewiring
   typology C2/Q1 extends EXT-WORK-043. (b) Path-dependence extract
   C5/R2 extends EXT-WORK-044, DC1 is its view form. (c) Transport/
   power/manufacturing C11/DC2 extends EXT-WORK-030. (d) Order
   sensitivity C3 extends EXT-WORK-001 replay probe origin. (e)
   Invariance/aggregation C7 notes EXT-WORK-038, no duplicate.
   (f) Licence/published check remains EXT-WORK-045. (g) KEX-Q002
   pointer C12, no register duplicate.

Scope question: companion Perspectives source Q4, not work item until
owner scopes it.

## 6. Paths through the schema (framing)

Evidence tags: source inspection (arXiv v1 full read), normative spec
rule (v0.1c/master set), measured dataset contact shape (recorded
verdicts, not re-measured), hypothesis/open question (contacts until
probe/sketch). Starting conditions given: source text, register at
main 00cb02e; derived: contact table; unknown: view utility, sector
pilot, published-version differences.

| Path | Question + capability | Layer | Predicted vs actual | Establishes / does not |
|---|---|---|---|---|
| PATH-EXT-004 contact-history view | Can route-to-graph view beat snapshot? Capability path-aware Reader summary. | profile_reader | Predicted useful workshop, decorative Reader 33. Actual not run. | View utility only; no kernel change. |
| PATH-EXT-005 rule declaration | Does declaring adaptation rule expose authority gaps in sector model? | organizational | Predicted exposes threshold/refusal gaps. Actual no pilot. | Modelling discipline; settles no mechanism. |
| PATH-EXT-006 fragmentation norm | When partition intended vs failure? | organizational; semantic | Predicted owner norm needed. Actual open Q1. | Vocabulary/norm; no dynamics import. |

Path IDs proposed framing, not adopted.

## Sources

- STREAM baselines pinned main `00cb02e`: six-document master set
  (spec/versions/v0.1c.md, docs/creation/HANDOVER-2026-12-08.md,
  design/README.md + design/stream/, initialization synthesis lab,
  reader/python/README.md + reader/index.json; Architecture space
  orientation only), design/dataset/ three-layer base, mathematical
  atlas, kernel-explorations KEX-Q001/KEX-Q002, findings register.
  Prior comparisons: polycursion, Macauley–Mortveit, Petri, Winskel,
  Ball, origami model.
- Outside source: Berner, R., Gross, T., Kuehn, C., Kurths, J. &
  Yanchuk, S. "Adaptive dynamical networks." *Physics Reports* 1031,
  1–59 (2023). DOI 10.1016/j.physrep.2023.08.001. Read arXiv:2304.05652v1
  in full §§1–16, references sampled, figures not visually inspected.
  Published identity/licence unverified, no PDF committed.
- Secondary sources inside review not separately read; cited only as
  review reports them. Companion arXiv:2303.01459 not ingested.

*Standing restated: research comparison only. Nothing changes spec,
kernel, Reader; analogy is not claim. DC1/DC2 proposals for owner
disposition. Registration is not adoption.*

---

## Register-extraction checklist (completed in same pass)

- [x] Source row EXT-SRC-002 updated: full comparison replaces summary,
  baseline main 00cb02e, read limits preserved, no duplicate source.
- [x] Every numbered item C1–C15, divergences 1–9, R1–R4, Q1–Q4,
  A1–A2, DC1–DC2 has observation row EXT-OBS-221–EXT-OBS-256;
  summary rows EXT-OBS-209–214 retained as history, not renumbered.
- [x] Suggested work: new parked EXT-WORK-048/049 for DC1/DC2;
  EXT-WORK-001/030/038/043/044 origins extended, EXT-WORK-045 unchanged.
- [x] Findings rows added uniformly for minute/unprobed items.
- [x] Tags confirmed_resonance/open_question/amusing_only/
  divergence_break; DC rows revisionary_candidate minor.
