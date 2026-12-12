# Outside comparison — Aaronson & Watrous, closed timelike curves (2008)

**Date:** 2026-12-12. **Introduced by:** the owner, 2026-12-12, asking whether
STREAM already had the paper and then directing ingest with a first-pass
comparison now. It was not in the register, repo docs, or workspace notes
checked that day. **Source read status:** read in full (arXiv v1, 15 pages,
Sections 1–6 and references; PDF fetched from arXiv 2026-12-12, no local copy
committed). Citation verified against the arXiv record: Scott Aaronson and
John Watrous, "Closed Timelike Curves Make Quantum and Classical Computing
Equivalent", arXiv:0808.2669, submitted 2008-08-19,
DOI 10.1098/rspa.2008.0350.
**Baselines:** the six-document master overview set (register `README.md`
master-overview baseline section — v0.1c spec, Dec 8 handover, Architecture
and Work Breakdown space for orientation only, design record, Dec 5
initialization-synthesis lab, reader register), pinned to commit `9e5649a`,
plus the path-schema proposal as method (pilot held by the owner 2026-12-12;
method only, not baseline content).
**Standing of this file:** research comparison only. The paper is not
authority over STREAM; nothing here is a spec change, a Reader change, or an
adoption. Insights are tagged **confirmed resonance / open question / amusing
comparison only**, with **divergence/break** stated where the analogy does not
carry. An analogy is not a claim. Registration in the Outside Comparisons
Register is not adoption.

**Postures (the owner, 2026-12-12):** Posture A (compare-as-is) by default.
One Posture B design-change candidate is marked explicitly in §4 (DC1) with
guardrail fields; it is a proposal, never a disposition, and its suggested
work is parked.

---

## 1. What the paper actually says

### 1.1 Causal consistency as a fixed-point condition (Section 2.1)

Following Deutsch (1991), a closed timelike curve (CTC) is treated not as a
source of paradox but as a region where nature enforces causal consistency:
the evolution operator must map the state on the initial hypersurface to
itself. Given evolution `f`, nature must find a fixed point `x` with
`f(x) = x`. A deterministic `f` may have none — that is the grandfather
paradox restated. But every quantum operation has a fixed-point density
matrix, and every Markov chain has a stationary distribution, so in
probabilistic or quantum theories a consistent state always exists. The
paper stresses this works classically-probabilistically too: what matters is
that the state space and transformations guarantee fixed points. A worked
consequence: a machine that increments non-solutions and fixes solutions,
fed its own output through a CTC, can only be causally consistent by
outputting a solution — search power obtained from the consistency
requirement, not from effort invested. The authors also reject the naive
"compute then send back" accounting: computations inside the CTC must
themselves be efficient; the speedup, if any, comes from consistency.

### 1.2 Classical CTCs have exactly PSPACE power (Section 3)

A classical CTC algorithm is a polynomial-time procedure producing a Boolean
circuit acting on a CTC register and a causality-respecting register. The
CTC register must start in a distribution satisfying the causal consistency
equation: its marginal equals the marginal after the circuit runs. Such a
distribution always exists — take a cycle in the functional graph of the
induced map and the uniform distribution over it. Acceptance is defined
for **every** consistent distribution: the algorithm accepts only if all
fixed points yield output 1, rejects only if all yield 0. The class so
defined, PCTC, equals PSPACE (polynomial memory, possibly exponential
time): simulation in PSPACE by iterating the induced map to a cyclic string,
and simulation of PSPACE by a CTC circuit whose only cycle loops over all
configurations of a space-bounded machine with a control bit holding its
final output (Lemma 2, after Fortnow).

### 1.3 Quantum CTCs also have exactly PSPACE power (Section 4)

The quantum analogue, BQPCTC, requires the CTC register's mixed state to be
a fixed point of the quantum operation obtained by running the circuit and
tracing out the causality-respecting register; acceptance again quantifies
over every fixed point, with bounded error. The technical core (Theorem 4)
constructs, for any quantum operation, a projection onto its fixed points
computable in NC (parallel, polylog-depth) via a limit of convex
combinations and Cramer's rule with Borodin–Cook–Pippenger determinant
algorithms. Hence a fixed point can be computed implicitly in polynomial
space, BQPCTC is contained in PSPACE, and classical and quantum CTC
computers are equivalent. This closed the open problem from Aaronson's 2005
survey. The proof assumes rational amplitudes and perfect gates; Section 5
addresses error.

### 1.4 Error, near-fixed-points, and sensitivity (Section 5)

Arbitrarily close operations can have disjoint fixed points, so in
principle tiny errors could flip a CTC computation's outcome. The authors
define epsilon-fixed-points, show a fixed point of one operation is an
epsilon-fixed-point of any epsilon-close operation, and bound the distance
from an epsilon-fixed-point of a classical map to a state supported on its
cycles. For their PSPACE simulation, exponentially small error suffices,
and quantum error correction can supply it. Precision is therefore a real
issue in the model, controlled in the construction, not assumed away.

### 1.5 Limits stated by the paper (Sections 1, 6)

CTCs are not known to exist; the result characterises a hypothetical
resource. Narrow (one-bit/one-qubit) CTCs, other models (communication
complexity, branching programs, finite automata), and CTCs with randomized
advice — which collapse to solving everything, as randomized advice does
elsewhere — are left as open or cautionary extensions. Nothing in the paper
claims a physical device, a record format, or a consistency discipline for
ordinary acyclic systems.

## 2. Points of genuine contact with STREAM

| # | Contact | STREAM side | Source side |
|---|---|---|---|
| C1 | **Consistency as a global constraint, not a local check.** | Replay verdicts are decided entry by entry at each position (v0.1c §13 pipeline), but some properties are global: chain and seals, anchor order, grant windows checked against a rewound clock after reversal (§6, d-092). | Causal consistency is a single global equation on the whole evolution; local steps are ordinary, the constraint is on the loop (§2.1, §3). |
| C2 | **Existence of a consistent state vs refusal/unsupported.** | STREAM does not guarantee consistency: entries are refused with codes, and after anchor reversal later entries are marked unsupported in views, never refused retroactively (d-092). | Probabilistic/quantum fixed points always exist; inconsistency is dissolved by moving to distributions (§2.1). |
| C3 | **Cycles and stationary support.** | The log itself is acyclic — references point back only, one forward pass resolves them (v0.1c §5) — but reversal creates a re-check over a suffix, a bounded return to earlier state. | Consistent distributions are supported exactly on cycles of the induced map; everything else is transient (§3, §5 Lemma 7). |
| C4 | **For-all-consistent-states acceptance.** | Kernel verdict is deterministic per log and policy; policy choices such as `resolve.unknown-bits` (d-052/d-053) can make outcomes policy-relative. | Acceptance must hold for every fixed point; mixed fixed points mean neither accept nor reject (§3, §4). |
| C5 | **Memory as the scarce resource.** | A log is a record whose replay cost and view cost grow with its length; performance at scale is unmeasured in STREAM to date. | PSPACE is polynomial memory with possibly exponential time; the CTC result equates time-with-loop to space (§2.2). |
| C6 | **Near-consistency and error sensitivity.** | Seals and chain make single-bit corruption detectable; unsupported marking is binary, with no graded near-consistent state. | Epsilon-fixed-points and disjoint fixed points under tiny perturbations; error must be exponentially small in the construction (§5). |

Contact is not identity. Each row above is checkable only as a question
about STREAM's own rules, stated in §4–§5; none imports CTC semantics.

## 3. Points of sharp divergence — do not force matches

1. **Acyclic append-only log vs closed timelike curve.** STREAM references
   point back only, positions increase, anchors must not go backwards
   except by recorded reversal. There is no loop for a fixed point to live
   on. The analogy's central object is absent by construction.
2. **No probability in the kernel.** Fixed-point existence in the paper is
   bought by distributions over states. STREAM kernel verdicts are
   deterministic; probability-as-kernel-work is already set aside in this
   register, and this paper does not reopen it.
3. **Search vs record.** The CTC machine obtains solutions from consistency
   without searching. STREAM records acts and replays them; it does not
   solve search problems, and a log entry is evidence of an act, not a
   witness found by constraint.
4. **Authority time is not spacetime.** Anchors move an authority clock
   under grant limits; reversal rewinds that clock and marks dependents
   unsupported. Nobody travels, nothing is re-lived, and the original
   entries stand.
5. **Advice collapse has no analogue.** Randomized advice plus CTCs solves
   everything (§6.3). STREAM label packs and views are computed from the
   log and never written back (d-085); there is no advice channel into
   verdicts, and inventing one would break that invariant.
6. **Complexity classes are not log properties.** PSPACE characterises
   decision problems under resource bounds. STREAM has no stated complexity
   claim for replay, view computation, or consistency re-checking; importing
   PSPACE language without a defined problem would be decoration.

## 4. Specific insights / questions

### Confirmed resonance

- **R1 — Consistency vocabulary.** "Causal consistency" as a named global
  constraint, distinct from step-by-step validity, is useful language for
  STREAM's global properties (chain, seals, anchor order, post-reversal
  support). Resonance as language only; it licenses no fixed-point
  machinery in the kernel.
- **R2 — For-all vs exists discipline.** The paper's insistence that
  acceptance quantify over every consistent state is a clean model for
  asking, wherever STREAM admits policy-relative outcomes, whether a claim
  holds under all admitted policies or merely some. Language/structure
  resonance; STREAM policies are not fixed points.

### Open question for the owner

- **Q1 — Complexity of post-reversal support checking.** After an anchor
  reversal, marking unsupported entries requires re-checking clock-dependent
  authority over a suffix. Is that check always a single forward pass, or
  can interacting grant windows and amendments make support a search
  problem? Layer: kernel_runtime. No owner framing needed for a paper
  analysis; neighbouring rows: replay-order probe family EXT-WORK-001.
- **Q2 — Policy-relative verdicts, for-all or exists?** Where policy
  (`resolve.unknown-bits`, deference, label packs) can change what a Reader
  shows, should STREAM state claims as holding for all admitted policies,
  with mixed outcomes named as neither? Layer: profile_reader / semantic.
  Owner framing needed before any probe, because it touches what a view
  asserts.
- **Q3 — Graded near-consistency.** Unsupported is binary. Would a graded
  distance-from-consistent measure for views (how much authority a reversal
  disturbed) help Readers, or does binary marking protect exactly the
  right invariant? Layer: profile_reader. See DC1.

### Amusing comparison only

- **A1 — Grandfather paradox as reversed anchor.** Reversing an anchor and
  finding later entries unsupported is a bureaucratic grandfather paradox
  with the paradox removed by marking instead of refusing. Amusing only;
  do not build on it.
- **A2 — Shakespeare bootstrap as label pack.** A label pack arriving from
  the future to name identities nobody recorded. Views are computed from
  the log and never written back; the amusement is precisely the break.
  Do not build on it.

### Design-change candidates (Posture B, revisionary)

- **DC1 — Graded unsupported distance in Reader views.**
  - Proposed change: Reader views optionally report a graded measure of how
    far an unsupported entry's authority is from passing against the
    rewound clock (e.g. seconds of anchor advance, grant-window overlap),
    alongside the binary unsupported mark. View only; no kernel change.
  - Fundamental touched: Reader view assertions about unsupported entries
    (d-092 marking).
  - Layer: profile_reader.
  - Change scale: minor.
  - Invariants preserved: append-only log; kernel verdicts unchanged;
    views computed, never written back (d-085); refusal decided once at
    position.
  - Invariants broken or at risk: none identified; risk is a graded number
    being read as partial authority, which the view must not assert.
  - Reversibility: view option can be withdrawn; no stored form changes.
  - Settling test/vector: sketch on KM03-style reversal vectors; owner
    judgement whether the grade informs or misleads.
  - Owner decision needed: whether graded unsupported distance is wanted in
    views at all; disposition through Decisions log / Backlog gate only.

## 5. Suggested work — tests, probes, sketches, questions

All suggested work is registered as parked unless the owner queues it.

1. **Post-reversal support-check complexity note (Q1).** Paper analysis of
   whether unsupported marking after anchor reversal is single-pass under
   v0.1c grant windows, amendments, and limits, or admits search. Settles
   with a proof sketch or a counterexample log. Prerequisites: v0.1c §6
   pinned. Owner decision: none to analyse; yes before any spec claim.
   Size S–M. Posture: compare_as_is.
2. **For-all vs exists policy-semantics audit (Q2, R2).** Inventory places
   where policy can change Reader-visible outcomes and state, for each,
   whether claims should quantify over all admitted policies. Settles with
   an inventory and recommendation, including "current wording is fine".
   Prerequisites: owner framing of what a view asserts. Size M. Posture:
   compare_as_is.
3. **Graded unsupported distance sketch (Q3, DC1).** Prototype view
   annotation on reversal vectors, no kernel change. Settles with owner
   judgement on the sketch. Prerequisites: DC1 owner decision to sketch.
   Size S. Posture: revisionary_candidate, minor, invariants as in DC1.

Scope/triage question for the owner, not a work item: is complexity-of-
consistency a thread STREAM wants at all, or is this file enough as the
record? Parked rows need no prompt.

## 6. Paths through the schema (framing)

Evidence tags: source inspection (paper read in full), normative spec rule
(v0.1c §5, §6, §13, §14 at `9e5649a`), owner decision (d-052, d-053, d-085,
d-092 as cited in spec), hypothesis/open question (Q1–Q3, DC1). Starting
conditions: paper results given; STREAM rules spec-required at baseline;
contacts construction choice of this comparison; complexity answers unknown.

| Path | Question + intended capability | Layer | Predicted vs actual | Establishes / does not establish |
|---|---|---|---|---|
| PATH-EXT-001 — consistency constraint | Can fixed-point consistency language sharpen STREAM global-property statements? | semantic | Predicted verbal only; actual R1/R2 usable vocabulary | Establishes language resonance; does not establish any kernel mechanism |
| PATH-EXT-002 — reversal support | Is post-reversal unsupported checking single-pass? | kernel_runtime | Unknown | Would establish a complexity fact about v0.1c; not yet run |
| PATH-EXT-003 — graded views | Would graded unsupported distance help Readers? | profile_reader | Unknown | Would settle DC1 by sketch; parked |

Pilot discipline: path-schema pilot is held by the owner; these paths are
framing only and none is started by this comparison.

## Sources

- STREAM baselines: six-document master overview set pinned to `9e5649a`;
  path-schema proposal as method, pilot held.
- Aaronson, Scott; Watrous, John. "Closed Timelike Curves Make Quantum and
  Classical Computing Equivalent." arXiv:0808.2669, submitted 2008-08-19;
  DOI 10.1098/rspa.2008.0350. Read in full 2026-12-12.
- Deutsch, Bacon, Brun, Borodin–Cook–Pippenger as cited inside the paper;
  not separately read for this comparison, no claims made about them beyond
  the paper's account.

*Standing restated: research comparison / inspiration only. Nothing in this
file changes the spec, the kernel, or the Reader, and no analogy here is a
claim about STREAM. DC1 is a proposal for owner disposition.*

---

## Register-extraction checklist (completed in the same pass)

- [x] Source row added: EXT-SRC-020, read_in_full, baseline `9e5649a`.
- [x] Every numbered item (C1–C6, divergences 1–6, R1–R2, Q1–Q3, A1–A2,
      DC1, §5 items 1–3) has an observation row or suggested-work row.
- [x] Observation one-liners faithful; resonance is not a STREAM result.
- [x] Tags and layers from the register sets.
- [x] Posture fields filled; DC1 revisionary_candidate, minor, invariants
      stated in document and work row.
- [x] Suggested work deduplicated against existing rows: Q1 neighbours
      EXT-WORK-001 (replay order) but asks a distinct complexity question;
      no existing row covers policy quantification or graded unsupported.
- [x] New work rows parked; owner decisions distinguished from triage.
- [x] IDs stable; references resolve; CSVs parse.
- [x] This comparison does not change what the baseline says.
