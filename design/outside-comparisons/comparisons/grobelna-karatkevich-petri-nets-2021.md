# Outside comparison — Grobelna & Karatkevich, Petri nets in manufacturing (2021)

**Date:** 2026-12-12. **Introduced by:** the owner, 2026-12-11 as polycursion
source 4 (register row EXT-SRC-004, standing `mapped_from_note`); owner supplied
the publisher PDF on 2026-12-12 with the instruction to ingest it also for
Stream. **Source read status:** read in full from the owner-supplied PDF
(cover page plus article pages 1–24 of 24; 25 PDF pages). Local copy:
`grobelna-karatkevich-petri-nets-2021.pdf` in this folder, byte-identical to
the supplied file, sha256
`ac2f42135825c634da6c84d0913888c8c45e5478928b77cf0a9c1cf191fcf37c`.
**Licence, as stated in the PDF itself:** "Copyright: © 2021 by the authors.
Licensee MDPI, Basel, Switzerland. This article is an open access article
distributed under the terms and conditions of the Creative Commons Attribution
(CC BY) license (https://creativecommons.org/licenses/by/4.0/)." Citation and
DOI remain primary: https://doi.org/10.3390/electronics10182305.
**Baselines:** the six-document master overview set (register `README.md`
master-overview baseline section — v0.1c spec, Dec 8 handover, Architecture and
Work Breakdown space, design record, Dec 5 initialization-synthesis lab, reader
register), pinned to commit `9d3cfab`, plus the polycursion comparison
(`polycursion-sources.md`, PATH-POLY-004) and the Winskel comparison for
concurrency language. The path-schema pilot is held (owner, 2026-12-12); this
comparison does not un-hold it. **Owner direction, 2026-12-12:** the owner
senses this paper is massively applicable to STREAM and to "stream-irl" —
real-world applications of STREAM in specific sectors and industries, with
core initial focus on industrial and manufacturing assistance. That sense is
direction for this analysis (weight the sector mapping, §2.1), not an
adopted finding; observations below are tagged on evidence, not on the sense.
**Standing of this file:** research comparison only. The paper is not authority
over STREAM; nothing here is a spec change, a Reader change, or an adoption.
Insights are tagged **confirmed resonance / open question / amusing comparison
only**, with **divergence/break** stated where the analogy does not carry. An
analogy is not a claim. Registration in the Outside Comparisons Register is not
adoption.

**Postures (the owner, 2026-12-12):** Posture A (compare-as-is) by default. One
Posture B design-change candidate is marked explicitly in §4 (DC1, a derived
process-state view), with guardrail fields; it is a proposal, never a
disposition, and its suggested work is parked.

---

## 1. What the paper actually says

Grobelna & Karatkevich, "Challenges in Application of Petri Nets in
Manufacturing Systems", *Electronics* 2021, *10*(18), 2305, is a **review**,
not a new formalism or a case study. Literature was searched in Elsevier, IEEE
Xplore, MDPI and Springer between 1 January and 30 June 2021, primarily for
2019–2020, extended to 2017–2020 for essential work and unlimited for
education; English only, which the authors name as the study's main limitation
(§3.1, §8). Six research questions organise it: current application areas,
education, deadlock prevention/recovery, other analysis problems, difficulties
modelling real industrial processes, future research areas. The contribution
is a challenge taxonomy in four groups — education; deadlock prevention and
recovery; other analysis problems; modelling real industrial processes — with
recent methods surveyed under each. Claims below are the review's, about the
field; where the review reports another paper's result, that is second-hand
evidence, tagged as such.

### 1.1 The formalism, in its own terms (§2)

A Petri net is a bipartite directed graph `PN = (P, T, F)`: finite non-empty
places `P` and transitions `T`, disjoint, arcs `F ⊆ (P×T) ∪ (T×P)`; places
never connect to places, transitions never to transitions. A **marking** is a
distribution of tokens over places; the initial marking is the initial state,
and the choice of it is "crucial for the basic properties of the net". A
transition is **enabled** when each input place holds a token (in interpreted /
high-level nets, guards and input signals must also hold); firing consumes a
token from each input place and produces one in each output place. A marking
is **reachable** if some firing sequence results in it. The named behavioural
properties: **live** (any transition can be fired from any reachable marking),
**deadlock** (a reachable marking enabling no transition), **bounded** (each
place holds at most a limited number of tokens), **reversible** (initial
marking reachable again from any reachable marking). Choice, concurrency,
synchronisation and shared resources are the behaviours the formalism is
praised for representing directly (§1). Extensions surveyed include timed,
coloured, interpreted, stochastic and fuzzy nets, each bought at analysis
cost. The worked example (Figure 1) is an interpreted net sorting and
packaging two component types, with input signals on transitions and output
signals on places.

### 1.2 Where nets are applied, and the state-space cost (§3.2)

Recent applications centre on cyber-physical and flexible manufacturing
systems, Industry 4.0 production, human–machine safety, scheduling (including
timed and coloured nets, deep-reinforcement-learning hybrids, multi-objective
scheduling), maintainability/reliability/performance evaluation, anomaly
detection, traceability, and neighbouring transport/logistics domains. The
recurring practical problem is stated plainly: constructing the model and the
"enormous size of its state space in real-life applications, resulting in
great computational complexity of analysis", answered in the literature by
reachability-graph reduction, decomposition into subnets/modules, and tooling
(§3.2, §6). Modular/decomposed nets are repeatedly presented as the way large
systems stay analysable: smaller modules "allow us to exhaustively analyse the
whole state space".

### 1.3 Deadlock prevention and recovery (§5)

Deadlock is the manufacturing problem the formalism is most used on. Two
approaches: **prevention** — add control places (monitors) so siphons cannot
empty, or forbid firings that lead to deadlock — and **recovery** — detect
dead/legal markings and add recovery transitions. Optimal prevention forbids
only "bad" markings (deadlocks, and markings from which deadlock is
unavoidable) and leaves all "good" markings reachable; maximal permissiveness
is the quality measure, traded against computational complexity, monitor
simplicity, unreliable resources/failures, reconfigurability, and extended
models (inhibitor/enabling arcs). Prevention is much more investigated than
recovery, "mainly because of the problem of complexity"; recovery methods
typically need full reachability-graph exploration, and one surveyed method
may flag unreachable markings as bad and does not guarantee all legal markings
stay reachable (§5, Tables 2–3). The review's honest summary: newer methods
cover more general models, cost less, change the system less, or permit more —
"certainly, none of the methods covers all the mentioned items".

### 1.4 Other analysis problems: state explosion is permanent (§6)

Classical nets have few element kinds, yet combine into complex behaviour, and
guards complicate analysis further. Desirable properties are liveness and
deadlock-freeness first, then boundedness, reversibility, determinism, and
temporal-logic properties checked by model checking. The central challenge is
**state explosion** — exponential growth of the state space — "in a sense
permanent, in so far as some such problems are NP-complete or belong to other
classes of problems which are difficult to solve". Reachability is fundamental
because many other problems reduce to it; the surveyed reachability algorithm
(reduction plus state compression) is still exponential in the worst case.
Progress is therefore: identify polynomial-time subclasses, reduce complexity
elsewhere, approximate where justified (fault detection with high probability,
not certainty), compose/decompose big systems, and build tools (e.g. AdamMC
model checking Flow-LTL over safe nets with transits).

### 1.5 Modelling real industrial processes: time, determinism, faults (§7)

Three difficulties dominate. **Time:** real processes need clock structure;
logical time (model) and physical time (implementation) differ, logically
simultaneous actions may execute in nondeterministic physical order, and the
paper's train example — door locking and starting to move — shows why
acknowledgements ("checking if the door has really been closed before starting
to move") are the classical safety answer. **Determinism:** nets are natively
nondeterministic; determinism is bought with timed delays, contradictory
guards, or priorities, and in concurrent systems only weak (global) determinism
is typical — strongly deterministic parts compose into a weakly deterministic
whole, "necessary to benefit from the real concurrency". **Faults and change:**
fault-resistance/diagnosis/recovery, reconfigurability (standard nets do not
efficiently represent large variant sets; a "PN product line" is proposed),
compositionality and interfaces, and models that become enormous and slow to
simulate. Summary (§7): construct large fault-tolerant models, deal with large
state spaces, incorporate time correctly.

### 1.6 Education and future trends (§4, §8)

Education challenges are remote teaching and fitting interdisciplinary
material into a limited course; contributions are mostly tools, interactive
courses and project-based learning. Future trends (§8): extended/high-level
models and their analysis; reconfigurability, unreliable resources and faults;
reducing or eliminating the reachability graph in design analysis; incorporating
time; simulation; and putting nets into everyday practice. Two warnings close
the paper: classical analysis assumes **stable structure**, while faults and
reconfiguration change structure, needing new methods; and formal methods can
be "too formal" — a maximally permissive deadlock policy may still forbid
necessary behaviour, and recovery "evacuation" may be practically impossible —
so practitioner–researcher dialogue is part of the method, not decoration.
Approximate methods are acceptable only in the permissiveness direction: a
deadlock method "should not be inexact in the sense that it can miss some of
possible deadlocks… Rather, it may be not fully permissive."

## 2. Points of genuine contact with STREAM

| # | Contact | STREAM side | Source side |
|---|---|---|---|
| C1 | **Enabledness vs guard verdict.** A step is possible exactly when its preconditions hold, and refusal is a named outcome, not silence. | Kernel guards in order with refusal codes (702 resource in one place, 703 no negative balance, 705 authority, 715 anchor limit; v0.1c §13); refused entries take a position and are journaled. | Transition enabled iff every input place holds a token and guards/signals hold; firing consumes/produces tokens (§2). |
| C2 | **Shared resources and contention.** Both formalisms earn their keep where several actors contend for limited resource under rules. | Books, quantities in units, grant chains with clipped limits, batch all-or-nothing; register EXT-OBS-036 already mapped this from the note. | Shared resources, choice, synchronisation modelled directly; resource-allocation systems are the deadlock literature's home (§1, §5). |
| C3 | **Reachability vs replay.** "Can this state occur, and by what sequence?" is a first-class question with a witness sequence. | Replay derives state from the log; vectors pin verdicts and end states; reachability of a state is witnessed by the entries that produced it. | Marking reachable iff a firing sequence results in it; reachability fundamental, other problems reduce to it (§2, §6). |
| C4 | **Concurrency without a global order.** Independent activity is genuinely concurrent; a sequence is one linearisation. | Log position is not causation (EXT-OBS-021, Winskel); batches, continuations and links carry causal structure inside a sequential record. | Concurrent transitions fire independently; conflict is competition for tokens, not ordering (§1–§2, §7 weak determinism). |
| C5 | **Deadlock-shaped questions for organisations.** "Can this arrangement get stuck with nothing enabled, and is the stuck state bad or intended?" transfers as a question. | Grant chains, deference pending acknowledgement (952), unsupported entries after anchor reversal, partnership/handoff paths; no deadlock notion is defined in the spec. | Deadlock = reachable marking, no transition enabled; prevention vs recovery; permissiveness as quality measure (§2, §5). |
| C6 | **State explosion discipline.** Exhaustive state exploration does not scale; subclasses, decomposition, approximation-with-stated-direction are the honest tools. | 128 positions / 768 continuations are exhaustively checkable; log state space is not; performance at scale is unmeasured (stocktake 2026-12-12). | State explosion permanent, NP-complete problems named; polynomial subclasses, decomposition, approximation justified only in safe direction (§6, §8). |
| C7 | **Logical vs physical time; acknowledgement as safety.** Recorded order and world order differ; checking execution before proceeding is a mechanism, not a courtesy. | Anchors-only authority clock, entry deltas order without moving the clock (d-020); `acknowledges` links and deference acknowledgement (d-069); anchor reversal marks entries unsupported, never refuses retroactively (d-092). | Logical vs physical time; train door example; acknowledgements guarantee safety; weak vs strong determinism (§7). |
| C8 | **Stable-structure assumption vs changing structure.** Analysis methods assume the model does not change while being analysed; real systems reconfigure. | Grants amend, memberships change, packs bind, peers pin — the interaction graph changes by entries (polycursion synthesis); d-093 (bind/pin reversal) open. | Classical analysis assumes stable structure; faults/reconfiguration need new methods; PN product lines for variant sets (§7–§8). |
| C9 | **Composition and interfaces.** Big systems are analysed by decomposition into components with interfaces; identifying components is itself the challenge. | Books, packs, peers, logs as boundaries; composition questions in assemble-study material (unlanded branch, review queued); views computed, never written back (d-085). | Composition/decomposition with interfaces, theory of regions; modular nets for large systems (§3.2, §7). |

Contact is not identity. Each row is checkable only as a question or a
vocabulary loan until a net model of a STREAM process is actually built and
run against recorded material (EXT-WORK-019, still parked).

### 2.1 Sector mapping — STREAM-IRL in industrial / manufacturing assistance

Owner direction (above) weights this mapping. Standing: organisational
interpretation and hypothesis, not findings. The paper's manufacturing
challenges map onto what a STREAM deployment in a factory would actually face,
and the mapping is mostly about what the kernel alone does **not** provide:

| Paper challenge (§) | Factory reality | STREAM log / Reader / views contact | What STREAM-IRL would need beyond the kernel |
|---|---|---|---|
| State explosion, reachability cost (§3.2, §6) | Whole-plant state space unenumerable; analysis must decompose by cell/line. | Log replay is linear in entries; derived views over long logs and many books are the cost centre, unmeasured at scale. | Decomposition discipline (per-cell logs/books, peer pins between them), view performance budgets, approximation only in safe direction (R2). |
| Scheduling, shared resources, route flexibility (§3.2, §5) | Machines, fixtures, operators, materials contended; schedules change under failures. | Books/quantities record allocation and consumption; grants bound who may allocate how much; batches make multi-resource moves all-or-nothing. | A scheduling layer is **not** in the kernel and must not be smuggled in: STREAM records allocations and refusals; optimisation lives outside, writing entries. Interface contract for external schedulers. |
| Deadlock prevention/recovery (§5) | Circular waits on resources stop lines; recovery is physical, sometimes impossible. | Guard refusals prevent some illegal states at entry time; organisational deadlock undefined (Q1/Q2). | Declared bad states per process (Q2), monitor-like views (DC1), recovery as recorded compensating acts, never log rewrites. |
| Verification, model checking (§6–§7) | Safety properties must be proved before deployment, not discovered on the floor. | Vectors and replay give checkable verdicts; Lean work is preparation, not yet proof of process properties. | Property language for process views, model-checking or Lean statements for the properties that matter (liveness of a cell, boundedness of a buffer), evidence linked to entries. |
| Integration with control systems (§3.2, §7) | PLCs, sensors, MES/ERP, human operators; logical vs physical time; faults. | Anchors-only authority time; `acknowledges` for execution checking (R3); reported entries for sensor claims vs enacted facts. | Ingestion discipline: which entries are enacted, reported, or estimated; sensor identity and calibration as principals/books; acknowledgement protocols with machines; fault/recovery entry patterns. |
| Reconfigurability, variants (§7–§8) | Product lines, changeovers, unreliable resources. | Packs bind declared kinds; grant amendment clips below; membership changes by entries. | Variant/changeover modelling pattern, pack versioning practice, analysis under changing structure (R4). |
| Education, tools (§4, §8) | Engineers rarely use formal models; "too formal" methods are rejected. | Reader is undesigned; views are where practitioners would meet STREAM. | Teachable Reader views (DC1 shape), worked factory examples, practitioner dialogue as method — the paper's closing warning applies verbatim. |

The honest summary of the sector mapping: Petri-net practice shows where a
formal record system in manufacturing will be stressed — state-space cost,
contention, deadlock, verification, control integration, reconfiguration,
teachability — and STREAM's kernel answers only the record-keeping part of
each. The rest is profile/Reader/views, external systems writing entries, and
owner-decided process definitions. That is applicability as a **challenge
map**, which is real; applicability as a ready solution is not established by
this paper or this comparison.

## 3. Points of sharp divergence — do not force matches

1. **Places are not positions; transitions are not verbs.** STREAM's 128
   positions are coordinates of an entry (the seven bits of c) in a fixed
   combinatorial space with a monoid of moves; Petri places are authored
   per-model state holders and transitions are authored events. Nothing in
   STREAM is a bipartite graph of places and transitions, and the 768 legal
   continuations are not a reachability graph.
2. **Tokens are not quantities in books.** A token is consumed and produced
   by firing, and token count is the state. A STREAM quantity lives in a book
   in a unit with a step, moves by entries with authority, and the log — not
   the balance — is the record. Conservation intuitions do not transfer
   without a stated mapping; issuers and outside books already break naive
   conservation (703).
3. **A net is a model of a system; a log is a record of acts.** The paper's
   nets are designed before, and checked against, a plant; deadlock is a
   defect to prevent. STREAM entries record what was done, including
   refusals; a "stuck" organisation may be correctly recorded, and prevention
   by forbidding entries would be a governance decision, not an analysis
   result. Maximal permissiveness has no STREAM counterpart until someone
   defines which markings — states — are "bad".
4. **Nondeterminism has opposite standing.** Nets are natively
   nondeterministic and determinism is engineered in (§7). The STREAM kernel
   is deterministic by construction: replay of the same log gives the same
   verdicts. STREAM's open order question (does swapping independent entries
   change verdicts?) is about linearisation, not about firing choice.
5. **No probability, timing, or fuzziness in the kernel.** Timed, stochastic
   and fuzzy nets are major surveyed extensions; STREAM time is anchors-only
   authority time, estimates are declared, and probability-as-kernel-work is
   already set aside in this register. Scheduling optimisation (a large
   surveyed application) is not a STREAM kernel function.
6. **Reversibility means different things.** Net reversibility is returning
   to the initial marking. STREAM reversal (μ move records, anchor reversal)
   is a recorded act that undoes an effect while preserving history; the log
   never returns to an earlier state. Do not import the term.
7. **The paper is a review of manufacturing practice, 2019–2020.** Its
   evidence is second-hand survey evidence about factories, PLCs and
   Industry 4.0, not results about record systems. Education and tooling
   sections (§4) have no STREAM contact beyond the general lesson that formal
   methods die without teachable tools.

## 4. Specific insights / questions

### Confirmed resonance

- **R1 — Question vocabulary, now read in full.** Deadlock, liveness,
  boundedness, reachability and permissiveness are precise questions that can
  be *asked* of STREAM processes (grant chains, handoffs, partnerships,
  deference-pending states) without adopting nets. This confirms EXT-OBS-036's
  note-based mapping and sharpens it: the full read adds permissiveness and
  the prevention/recovery distinction, which the note map did not carry.
  Resonance as language; no STREAM result, no net model built.
- **R2 — Approximation must err in the safe direction.** A deadlock method may
  be less permissive but must not miss deadlocks (§8). Same shape as STREAM
  refusal discipline: a checker may refuse what it cannot verify, but must not
  accept what it has not checked. Resonance of engineering ethic, stated as
  such; it licenses no mechanism.
- **R3 — Acknowledgement is a safety mechanism.** The train-door argument
  (§7) is the same shape as `acknowledges` and deference acknowledgement:
  logical simultaneity is not physical completion, and the record of checking
  is part of the system. Confirms existing design reading; adds nothing to
  the spec.
- **R4 — Stable-structure caveat applies to STREAM analysis too.** Any future
  reachability/deadlock analysis of a STREAM process must state whether
  grants, memberships and packs are frozen during analysis, because in the
  real log they change by entries. The caveat transfers even though the
  formalism does not.

- **R5 — Sector challenge map (owner-directed weighting).** The paper's four
  challenge groups map onto STREAM-IRL industrial/manufacturing deployment
  stresses (§2.1 table) with the kernel answering only the record-keeping
  part of each. Confirmed as a map of where stress will occur, sourced from
  manufacturing practice; not evidence STREAM solves any of them.

### Open question for the owner

- **Q1 — Is "deadlock" a question STREAM wants defined for organisational
  paths?** E.g. a partnership or grant arrangement where no participant can
  act and no entry is enabled — bad state, intended rest state, or undefined
  until a process model exists? Owner framing needed before any probe; this
  is the Petri analogue of Winskel Q3's framing problem. Layer:
  organizational, then kernel_runtime.
- **Q2 — Which STREAM states, if any, are "bad markings"?** Permissiveness
  only means something against a declared set of forbidden states. STREAM
  currently forbids by guard at entry time, not by state. Is a state-level
  forbidden set wanted at profile/Reader layer, or is entry-level refusal
  the whole story? Layer: semantic / profile_reader.
- **Q3 — Does the Bundy/workload material contain a genuine contention
  example?** EXT-WORK-019's question-mapping needs one concrete shared-resource
  trace to map against; if the synthetic workload has none, the mapping stays
  verbal. This is checkable in the lab material without new theory.

- **Q4 — First sector pilot process?** If STREAM-IRL industrial assistance
  is the core initial focus, which single factory process (cell, line,
  handoff, maintenance loop) is the pilot modelling target, and who is the
  practitioner counterpart? Without a named process and counterpart, sector
  mapping stays a table. Layer: organizational. See EXT-WORK-030.

### Amusing comparison only

- **A1 — Tokens in places, quantities in books.** Both pictures invite
  "things sitting in containers" drawings. Do not build on it: §3.2 above is
  the break, and the drawing would smuggle in token conservation STREAM does
  not have.

### Design-change candidates (Posture B, revisionary — only if any)

- **DC1 — Derived process-state ("marking-like") Reader view.**
  - Proposed change: a Reader/profile view that, for a declared process
    (places = named states of a book/principal/arrangement, transitions =
    entry kinds that move between them), shows current derived state and
    which transitions are currently enabled, computed from the log. No kernel
    change; the net is a view definition, not a model the kernel enforces.
  - Fundamental touched: Reader views / derived quantities.
  - Layer: profile_reader, with organizational framing.
  - Change scale: minor (view addition), unknown until a process definition
    format exists.
  - Invariants preserved: append-only log; replay determinism; d-085 view
    discipline (computed, never written back); kernel acceptance rules.
  - Invariants broken or at risk: none identified; risk is standing
    inflation — a view that looks like a control model being read as
    enforcement.
  - Reversibility: view can be removed or redefined; no entries depend on it.
  - Settling test/vector: build the view for one Bundy/workload process and
    one grant-chain scenario; check enabled-transition display against kernel
    guard verdicts on the same entries; a mismatch in either direction
    settles against the mapping as defined.
  - Owner decision needed: whether a process-state view is wanted at all,
    and for which first process; disposition through Decisions log /
    spec-register Backlog only. Suggested work parked as EXT-WORK-029.

## 5. Suggested work — tests, probes, sketches, questions

1. **Petri-net question-mapping against Bundy/workload material
   (EXT-WORK-019, existing row, origin extended by this read).** Unchanged in
   substance; the full read removes its "Petri source full read would
   strengthen" prerequisite and adds permissiveness and prevention-vs-recovery
   to the question set. Still parked; no net model built yet. Posture:
   compare_as_is.
2. **Deadlock/bad-state framing note (Q1, Q2).** One page, owner-framed:
   candidate definitions of organisational deadlock and forbidden states, or
   an explicit decision that entry-level refusal is the whole story. What
   settles it: owner adopts, adapts, or sets aside the framing. Prerequisite:
   owner framing session; EXT-WORK-019 output would ground it. Parked as
   EXT-WORK-028. Posture: compare_as_is (framing only; any mechanism arising
   is reclassified revisionary with guardrails).
3. **Process-state view sketch (DC1).** As specified in DC1. Parked as
   EXT-WORK-029. Posture: revisionary_candidate, minor, invariants named in
   DC1.
4. **STREAM-IRL sector pilot modelling (Q4, §2.1).** Model one named
   industrial/manufacturing process end to end as STREAM entries, books,
   grants and views, with Petri questions (deadlock, reachability,
   boundedness, permissiveness) asked of the model and practitioner
   counterpart review. Parked as EXT-WORK-030. Posture: compare_as_is
   (modelling exercise; any mechanism arising reclassified revisionary).

Scope/triage question for the owner, not a work item: with EXT-SRC-004 now
read in full, EXT-WORK-020 (full reads of four polycursion sources) has three
sources left — adaptive networks, graph dynamical systems (read separately in
parallel work), domain theory. No prompt needed beyond this note; the row is
updated in the same pass.

## 6. Paths through the schema (framing)

Evidence tags: source inspection (this read), normative spec rule (v0.1c
guards/anchors as cited), organizational interpretation (C5, Q1–Q2),
hypothesis/open question (DC1, all suggested work). Starting conditions:
given — paper text, register rows EXT-OBS-036/047, EXT-WORK-019/020;
derived — contact table; spec-required — guard/anchor rules as cited;
construction choice — DC1 view shape; unknown — whether any STREAM process
has a useful net model, whether "bad state" is definable.

| Path | Question + intended capability | Layer | Predicted vs actual | Establishes / does not establish |
|---|---|---|---|---|
| PATH-POLY-004 (Petri nets, continued) | Can shared-resource, deadlock, reachability questions be asked of STREAM processes? Capability: analyse factory/handoff/partnership processes. | Organizational → kernel_runtime | Predicted (note map): questions transfer. Actual (full read): questions transfer with sharper vocabulary (permissiveness, prevention/recovery, stable-structure caveat); formalism does not transfer (places≠positions, tokens≠quantities). | Establishes: question set is real and now sourced. Does not establish: any net model, any deadlock definition for STREAM, any analysis result. |
| PATH-EXT-001 (proposed) — process-state view | Can a marking-like derived view show enabled next steps truthfully against kernel guards? Capability: Reader process view. | profile_reader | Predicted: enabled display matches guard verdicts on mapped processes. Actual: untested, parked. | Would establish: view truthfulness for one process. Would not establish: control, prevention, or kernel change. |

Pilot discipline: path-schema pilot remains held; EXT-WORK-019 is the cheapest
next step if queued, before DC1. Most testable: Q3 (does contention material
exist). Sharpest: Q1 (deadlock framing).

## Sources

- STREAM baselines: six-document master overview set pinned to `9d3cfab`;
  polycursion comparison and Winskel comparison in this folder; register rows
  EXT-SRC-004, EXT-OBS-036, EXT-OBS-047, EXT-WORK-019, EXT-WORK-020.
- Grobelna, I. & Karatkevich, A. (2021). "Challenges in Application of Petri
  Nets in Manufacturing Systems." *Electronics* 10(18), 2305.
  DOI 10.3390/electronics10182305. Read in full from owner-supplied PDF
  2026-12-12; CC BY 4.0 as stated in the PDF; local copy
  `grobelna-karatkevich-petri-nets-2021.pdf`, sha256
  `ac2f42135825c634da6c84d0913888c8c45e5478928b77cf0a9c1cf191fcf37c`.
- Secondary sources: none read for this comparison; the review's cited
  literature is reported second-hand and tagged as such where used.

*Standing restated: research comparison / inspiration only. Nothing in this
file changes the spec, the kernel, or the Reader, and no analogy here is a
claim about STREAM. DC1 is a proposal for owner disposition.*

---

## Register-extraction checklist (completed in the same pass)

- [x] Existing source row EXT-SRC-004 reused; `read_status` updated
      `mapped_from_note` → `read_in_full` in the same pass; baseline pinned
      to `9d3cfab`; licence and PDF provenance recorded.
- [x] Numbered items C1–C9, divergences 1–7, R1–R4, Q1–Q3, A1, DC1 and §5
      items extracted as EXT-OBS-103–EXT-OBS-116 or cross-referenced to
      EXT-WORK-019/027/028/029. IDs start at 093/027 to avoid collision with the
      parallel Aaronson–Watrous register work (EXT-OBS-077–092,
      EXT-WORK-024–026 in its worktree at time of writing); parallel
      Macauley work may still conflict in the CSVs — disclosed in the PR.
- [x] Tags, layers, posture fields filled; DC1/EXT-WORK-029
      `revisionary_candidate`, minor, invariants named; all else
      `compare_as_is`.
- [x] Suggested work deduplicated: EXT-WORK-019 extended, not duplicated;
      EXT-WORK-020 updated (Petri read done, three sources remain); new rows
      EXT-WORK-028/028 parked.
- [x] Triage prompt: Q1/Q2 are genuinely new owner-framing signal, surfaced
      in the PR summary; parked rows otherwise need no prompt.
- [x] Baseline unchanged by this comparison.
