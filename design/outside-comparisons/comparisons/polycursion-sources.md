# Outside comparison — polycursion sources (five sources + note)


> **Update 2026-12-12:** source 2, Macauley & Mortveit, has since been read in full via arXiv:0909.1723 (published PDF unreachable). See `macauley-mortveit-update-sequence-stability.md`; EXT-SRC-003 is now `read_in_full`. The mapped-from-note text below is preserved as the original pass.
**Date:** 2026-12-11. **Logged by:** the owner, saved verbatim at
`polycursion-note-2026-12-11.md` in this folder.
**Baselines:** the master overview set in `../README.md` (master-overview baseline section) (v0.1c spec,
handover, Architecture and Work Breakdown space, `design/README.md` + `design/stream/`,
Dec 5 initialization-synthesis lab, `reader/python/README.md`) and the orientation map
(workspace orientation map, not landed) + open questions (workspace open-questions note, not landed).
**Standing:** research comparison only. No spec decision, no Reader change, no adoption
implied. **Evidence discipline (path schema):** only the Winskel paper was read in full
(see `winskel-ictac-2015.md`); the other four sources are recorded from the note's
account of them plus bibliographic verification — mappings that go beyond what was read
are tagged **hypothesis / open question**, never as findings. Evidence tags used:
*normative spec rule, owner decision, mathematical derivation, source inspection,
replay/test observation, formal theorem, organizational interpretation, hypothesis/open
question*. An interpretation never borrows the standing of a normative rule or a test
observation.
**Organizing method:** the path schema (`docs/creation/process/2026-12-11-path-schema-proposal.md`,
remote main `4372512b`, 439 lines) — research-method proposal, not a spec change. Each
source below is framed as paths: question + intended capability, layer, starting
conditions, predicted vs actual, outcome split into observed result / interpretation / limit.

## (a) The five sources — verified titles/authors

| # | Source (verified) | Verification |
|---|---|---|
| 1 | Berner, R., Gross, T., Kuehn, C., Kurths, J., & Yanchuk, S. (2023). "Adaptive dynamical networks." *Physics Reports* 1031, 1–59. DOI: 10.1016/j.physrep.2023.08.001. Open version arXiv:2304.05652. | Citation as given in the note; DOI and arXiv id as given. **Not independently re-checked against the publisher in this pass.** Content not read in full — see standing note above. |
| 2 | Macauley, M., & Mortveit, H. S. (2011). "Update sequence stability in graph dynamical systems." *Discrete and Continuous Dynamical Systems — Series S* 4, 1533–1541. DOI: 10.3934/dcdss.2011.4.1533. arXiv:0909.1723. | **Verified via web search** (Mendeley record + arXiv abstract: finite dynamical systems over graphs, functions applied asynchronously). Content not read in full. |
| 3 | Winskel, G. (2015). "On Probabilistic Distributed Strategies." ICTAC 2015, 20 pp. Repo copy `winskel-ictac-2015.pdf` in this folder. | **Read in full.** Compared separately: `winskel-ictac-2015.md`. |
| 4 | Grobelna, I., & Karatkevich, A. (2021). "Challenges in Application of Petri Nets in Manufacturing Systems." *Electronics* 10(18), 2305. DOI: 10.3390/electronics10182305. | **Verified via web search** (MDPI record: review, literature 2019–2020; four challenge groups — education, deadlock prevention and recovery, other analysis problems, difficulties modelling real industrial processes). Content not read in full. |
| 5 | "Domain theory", 02245 Program Verification, Fall 2022 (DTU lecture notes), lecture-04. https://cmath.eu/02245-F22/lecture-04/domain-theory.html | As given in the note. **Author UNVERIFIED** (course lecture notes; no author named in the note — do not guess). Content not read in full. |

## (b) Map of each source to the STREAM master overviews

| Source | Primary master-overview contact | Layer (path schema) | What it is mapped to |
|---|---|---|---|
| 1. Adaptive dynamical networks | Dec 5 initialization-synthesis lab (init ledger zones A–H; readiness predicate open); `design/stream/relations-and-matrix.md`; organization-unfolding workbook (remote/primary-checkout only) | Organizational + kernel/runtime (trajectories whose relationships evolve) | Trajectories whose interaction graph changes with state → STREAM's grants/memberships/Register changing via entries; "neighbourhood" → a principal's grants, books, open items |
| 2. Graph dynamical systems / update order | v0.1c spec §13 (kernel pipeline, guard order) + test vectors (52 v0.1c vectors); Lean work (what is provable about all traces) | Kernel/runtime + combinatorial/mathematical | Update order (synchronous vs asynchronous application of local rules) → STREAM replay order: does swapping independent entries change verdicts/end state? |
| 3. Winskel | v0.1c spec; design record; Reader (views/hiding) | Combinatorial/mathematical + profile/Reader | See `winskel-ictac-2015.md` (full comparison). Partial-order histories vs sequential log; hiding/composition; parallel causes vs duplicate handling |
| 4. Petri nets in manufacturing | Bundy lens lab (intervals, concurrency, run/actor/wall time); mixed synthetic workload lab (9,108-entry log); assemble-map traces (composition); Books (shared resources) | Organizational + kernel/runtime | Shared resources, choices, synchronisation, deadlock/reachability/safety questions → STREAM's resource contention, grant chains, batch all-or-nothing, factory handoffs and partnerships |
| 5. Domain theory / fixed points | Dec 5 init ledger (readiness predicate `Ready(B,K,L,contracts) = ?` OPEN); Lean formalisations (Muse built, Claude written-never-built); `design/stream/persistent-questions.md` ("what stays fixed") | Combinatorial/mathematical | Monotone maps on complete lattices → least fixed points → stable closures of "what follows"; Scott order (cf. Winskel §3) → what, if anything, in STREAM is a monotone closure |

## (c) The synthesis, worked through against what STREAM actually has

**The synthesis as sent:** *event paths with causal order + an interaction graph that
may change + local state-update rules*, with a lattice only where information or
permission truly orders; corrections, revocations, conflicting reports, and changing
authority may be nonmonotonic and need explicit treatment. "Polycursion likely isn't
one lattice. It is a family of interacting paths whose causal structure, state ordering,
and update rules may each require a different mathematical tool."

### The three components, against STREAM

**Component 1 — event paths with causal order.**
- **What STREAM has (normative spec rule / source inspection):** a sequential,
  append-only log (total order). Causal order is *derivable*, not stored: entries carry
  `cites`, `under`, `records`, `acknowledges` links and continuation cells (§13.5).
  **Tag: confirmed resonance** — as language (see Winskel R2). The log's position is not
  causation; the note and Winskel agree on this.
- **Layer:** encoding/spec (what is stored) vs semantic (what causality means). Do not
  collapse the two layers: the stored form is sequential; the causal reading is a view.
- **Limit:** no derived partial-order view exists yet (Winskel Q1). The claim "a partial
  order is derivable" is **hypothesis/open question** until such a view is built and
  checked — it is not established by the presence of links alone.

**Component 2 — an interaction graph that may change.**
- **What STREAM has (normative spec rule):** the interaction graph *is* the evolving
  state: births into the Register, grants (`may` with `for`, caps, validity), revocations
  and cascades (revoking a parent ends the child), grant amendment (d-067), deference
  (d-069), binds and peer pins (d-071). Every change is itself a log entry; nothing changes
  off-log. **Tag: confirmed resonance** — STREAM already has a changing interaction graph,
  and it changes only through recorded acts.
- **Interpretation (organizational interpretation, not spec):** a "neighbourhood" in the
  adaptive-networks sense maps to a principal's grants + memberships + books at a given
  log position. That mapping is suggestive, not established — the note's "neighbourhood"
  is a modelling choice, and STREAM has no neighbourhood primitive.
- **Limit:** STREAM's graph changes are *discrete, recorded, and authority-gated*;
  adaptive networks change continuously with state. The analogy holds for "graph changes
  with state", not for the dynamics of *how* it changes.

**Component 3 — local state-update rules.**
- **What STREAM has (normative spec rule):** the §13 pipeline — per-entry guards, then
  effects, then commit-or-refusal; an entry's facts take effect together or not at all.
  **Tag: confirmed resonance** — the kernel *is* a local state-update rule (entry + prior
  state → new state or refusal code).
- **Layer:** kernel/runtime. Test within this layer first: the update rule is checkable by
  replay (test observation), not by analogy to a differential or difference equation.

**The lattice, used only where it truly orders.**
- **What STREAM has:** two genuine partial orders worth naming. (i) **Permission/grant
  order:** grants attenuate — a child is capped by its parent, children are clipped when
  the parent narrows and regain room if it widens (d-067). That is an order (by scope) with
  meets/joins in the attenuation sense. **Tag: confirmed resonance** (as structure, not as
  a claimed lattice — meets/joins have not been proved; do not call it a lattice yet).
  (ii) **Information order:** the log only grows (append-only), so "contains at least this
  much established information" grows monotonically with log position — **but** revocations,
  corrections, reversals (μ), and conflicting reports are nonmonotonic *in effect*: a later
  entry can undo what an earlier one established. **Tag: open question** — the note's
  warning is exactly right, and STREAM's own record agrees (d-092: the Reader marks entries
  after a reversed anchor unsupported while the kernel keeps its verdicts — the system
  already refuses to force reversal into a monotone story).
- **What STREAM does NOT have:** a lattice of states, a monotone update rule, or a
  fixed-point theorem about convergence. The domain-theory warning in the note is the
  operative one: monotonicity on a complete lattice guarantees fixed points; it does not
  establish that every organizational process converges or behaves monotonically.
  **Tag: hypothesis/open question** — do not import fixed-point conclusions.

**Nonmonotonic items — explicit treatment (as the note requires).**
STREAM already treats each explicitly, by mechanism rather than by monotone model:
corrections via reversal (μ, d-092) and revocation (cascading); conflicting reports via
reported entries (F=1) that are not balance-checked and live in observed, not authoritative,
state; changing authority via grant amendment, re-granting caps, and deference warnings
(9xx). **Tag: confirmed resonance** — the note's prescription matches what v0.1c already
does; the open part is whether the *set* of mechanisms is complete (X1 identical-retry gap,
d-093 bind/pin reversal open).

### The suggested tests, one by one

| # | Suggested test (as sent) | Against what STREAM actually has | Tag |
|---|---|---|---|
| T1 | Does replay order change the result for independent paths? | STREAM replay is sequential and deterministic (same bytes + packs → same verdicts + same end state, §10 conformance — **normative spec rule**). Whether *swapping causally independent entries* changes verdicts/end state has never been tested. Probe: swap independent entries across the 52 v0.1c vectors, compare end-state hashes (**replay/test observation** if run; currently **hypothesis/open question**). Needs the derived partial-order view (Q1) to say which entries are independent. | **Open question for the owner** (probe-able; no spec change) |
| T2 | When do paths conflict or synchronize? | Conflict in STREAM = refusal at a guard (702 authority, 705 anchor/issuer, 707 cap, 715 limit, 500 derived-bit mismatch — **normative spec rule**). Synchronisation = batches (all-or-nothing, d-048/d-064), continuations, `under` links, seals. What is missing is a *general* conflict theory: which pairs of paths conflict, and is conflict decidable from the entries alone? | **Confirmed resonance** (mechanisms exist and are decided) + **open question** (no general theory) |
| T3 | Can feedback cycles oscillate or stabilize? | STREAM has no continuous dynamics and no feedback-cycle concept in the kernel — a cycle would be a grant chain, a revocation cascade, or a deference-pending loop (952). Oscillation/stabilisation in the dynamical-systems sense has no STREAM counterpart. The neighbouring kernel question — can a revocation/amendment cascade terminate, and does it always terminate? — is answerable by inspection of the step limit (708) and chain tracing, but has not been asked as such. | **Open question** (kernel form) / **amusing comparison only** (dynamical-systems form) |
| T4 | Does changing an interaction link alter later possibilities? | Yes, by construction and by test: revoking a parent grant ends the child; amending a grant (d-067, **normative spec rule**) changes later admissibility; binding a pack changes later validity. This is the most directly confirmed of the five tests — it is already decided spec behaviour with vectors. | **Confirmed resonance** |
| T5 | Which properties can Lean prove about all valid traces, and which need scenario/usability tests? | Lean today proves *algebra* (128 positions, monoid, 768 continuations — **formal theorem**, Muse half, built) and, in Claude's unbuilt formalisation, the *unfolding* (seed A1). Neither proves properties *about traces* (replay, guards, end states). Trace properties live in vectors + probes (**replay/test observation**) and in the init ledger's open readiness predicate. The layer split is exactly the path schema's: formal theorem ≠ replay observation ≠ scenario test — and the schema forbids carrying a result across layers without a bridge. | **Open question for the owner** (what to prove vs what to test) |

## (d) Related branch — unreviewed, not evidence

- `origin/codex/polycursion-research-program` (commit `4382ad5`, "docs: expand
  polycursion research program", on top of main `4372512`). Found in the 2026-12-11
  fetch. **Not yet reviewed.** It is not cited as evidence anywhere in this file, and
  nothing in it is treated as adopted, decided, or established. Review queue: list its
  files, match each to its question and standing, and only then decide whether any of it
  belongs in the orientation map — same treatment as the two Codex preservation branches
  (workspace orientation map §6, not landed). **UNVERIFIED:** its file list and contents were not read in this pass.

## Paths through the schema (framing for the next step)

Each source is one or more paths; the table states the path, its layer, and what it
does/does not establish. None of these paths is a spec change.

| Path | Question + intended capability | Layer | Predicted vs actual | Establishes / does not establish |
|---|---|---|---|---|
| PATH-POLY-001 (adaptive networks) | Can trajectories with evolving relationships be modelled for STREAM? Capability: describe organisations whose interaction graph changes. | Organizational → kernel/runtime | Predicted: a changing-graph model fits STREAM's grants/state. Actual (from note + spec): the graph-change part fits; the continuous-dynamics part does not. | Establishes: a vocabulary for changing graphs. Does not establish: any dynamics, any update equation, any convergence. |
| PATH-POLY-002 (graph dynamical systems) | Does update order change the outcome? Capability: know when replay order matters. | Kernel/runtime | Predicted: order-independence for independent paths. Actual: untested in STREAM. | Establishes: a testable question (T1). Does not establish: order-independence — that needs the probe. |
| PATH-POLY-003 (Winskel) | What is a history — sequence or partial order? Capability: read causality out of a log. | Combinatorial/mathematical → profile/Reader | Predicted: partial-order view is derivable. Actual: links exist; the view does not. | Establishes: language + the Q1/Q3 questions. Does not establish: the view, or any kernel change. See `winskel-ictac-2015.md`. |
| PATH-POLY-004 (Petri nets) | Can shared-resource, deadlock, reachability questions be asked of STREAM processes? Capability: analyse factory/handoff/partnership processes. | Organizational → kernel/runtime | Predicted: Petri-net analysis questions transfer. Actual: neighbouring mechanisms exist (batches, grants, Books) but no net model of a STREAM process has been built. | Establishes: a set of questions (deadlock? reachable? safe?) to ask of the Bundy/workload material. Does not establish: any analysis result. |
| PATH-POLY-005 (domain theory) | Which closures are stable, and what can be proved? Capability: separate provable trace properties from scenario-tested ones. | Combinatorial/mathematical | Predicted: fixed-point theory gives stable closures. Actual: only where monotonicity genuinely holds; corrections/revocations are nonmonotonic. | Establishes: the layer discipline (T5). Does not establish: convergence of any organisational process. |

## What to check next

1. **T1 probe (most testable):** swap causally independent entries across the v0.1c
   vectors; compare end-state hashes. Needs Q1's independence criterion first — one
   pilot path, not a programme.
2. **T4 is already answered** — cite d-067/amendment + revocation cascade; no work needed
   except pointing the note's test at the existing vectors.
3. **T5 as a pilot decision:** ask the owner which trace properties (if any) are worth a
   Lean statement vs a vector/probe — this is the path-schema pilot question in miniature.
4. **Review the polycursion branch** (`4382ad5`) before citing it for anything; until
   then it is a pointer, not a source.
5. **Petri-net thread (PATH-POLY-004):** the cheapest next step is a question-mapping
   exercise against the Bundy interval lab and the mixed synthetic workload log
   (deadlock/reachability/safety as questions, not answers) — lab work, not spec.
