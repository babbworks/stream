# Parked proposal: polycursion across paths — interaction-link schema and program design

**Standing — parked proposal, not adopted, not a roadmap.** Extracted
2026-12-12 from PR #41 ("Expand STREAM polycursion research program", head
`4382ad5`), by owner decision that day: extract the novel parts as parked
register items, then close PR #41 as superseded by this register. PR #41
proposed inserting this material into the path-schema proposal
(`docs/creation/process/2026-12-11-path-schema-proposal.md`); that document
is unchanged by this extraction. Nothing here is a STREAM primitive, a
v0.1c semantic, an approved programme, or a queued campaign. The
path-schema pilot is **held** (owner decision, 2026-12-12); full reads of
four of the five polycursion sources remain **parked**. Registration is
not adoption.

**Provenance and sources.** The polycursion sources are already registered
as EXT-SRC-001 (Winskel, read in full), EXT-SRC-002 (Berner et al.),
EXT-SRC-003 (Macauley & Mortveit), EXT-SRC-004 (Grobelna & Karatkevich),
and EXT-SRC-005 (domain-theory lecture, author unverified) — the last four
`mapped_from_note`, not read in full. The comparison and the note as sent
are `polycursion-sources.md` and `polycursion-note-2026-12-11.md` in this
folder. Material already covered there — replay order, partial-order view,
conflict/feedback theory, Petri mapping, full reads, Lean-vs-scenario
method choice — is not repeated here; it lives in the register rows.
What follows is only what PR #41 added beyond that: (1) a path-interaction
link schema with a neighbour-state equation, (2) ten benchmark criteria,
(3) work packages A–I with a required artifact set and seven gates, and
(4) a first bounded campaign of three scenarios.

**Register cross-references.** EXT-WORK-024 parks the interaction-link
schema; EXT-WORK-025 parks the benchmark/program/gates/campaign design.
EXT-WORK-018 (review the polycursion branch before citing) is dispositioned
by the 2026-12-12 review and this extraction. Both new rows are
`revisionary_candidate`, parked, not queued; disposition requires the
owner gate, invariants stated, and the pilot un-held. A soft-hyphen defect
in the PR text was fixed in extraction; wording is
otherwise preserved as proposed.

---

## 1. Path-interaction links across paths — proposed schema, parked

**Standing:** “Polycursion” is a proposed interpretive lens supplied for research. It is not a STREAM primitive, a v0.1c semantic, a new physical law, or an owner decision. Its use here is to ask how several traceable courses of activity progress while influencing one another.

In this lens, a path is one trajectory through a changing state. A system of paths may diverge, converge, proceed concurrently, feed outcomes back into later steps, and change its own interaction structure over time. The useful research question is:

> How can independently traceable paths interact, diverge, converge, and alter one another’s future possibilities—and which parts can STREAM record, enforce, or only help interpret?

As a mathematical analogy, let (x_i(n)) denote the state of component or path (i) at step (n), and let (N_i(n)) be the set of paths whose states are relevant to its next transition:

\[
x_i(n+1) = F_i\!\left(x_i(n), \{x_j(n) : j \in N_i(n)\}\right).
\]

This is a candidate model for cross-path investigation, not a kernel equation. Before using it formally, a study must define what counts as a component state; what evidence makes two paths interact; whether (F_i) is a STREAM transition, an external process, or a profile rule; and how the neighbor set (N_i(n)) is identified and allowed to change. A permission, shared boundary, evidence link, response, or temporal relation may be a candidate connection, but none should be interpreted as a polycursive interaction without specifying its meaning and evidence.

To represent this lens without changing the core path record, add optional **path-interaction links** between existing paths or steps. Each link should capture:

- **Interaction ID** and the IDs of the source and affected paths/steps.
- **Proposed interaction kind:** observes, supplies evidence to, depends on, authorizes, responds to, changes, blocks, coordinates with, or another explicitly defined kind.
- **Temporal relation:** ordering, overlap, interval, or feedback cycle, with anchors and uncertainty recorded where relevant.
- **Mechanism and layer:** STREAM entry/reference, kernel state dependency, Reader/profile rule, external event, or organizational interpretation.
- **Predicted effect:** what state or next-step possibility should change on the affected path.
- **Observed/formal effect:** what the trace, replay, or theorem actually establishes.
- **Standing and evidence:** spec rule, implementation observation, theorem, construction choice, or hypothesis, with source pointers and scope.

The interaction link is a hypothesis until its kind and effect are supported. For example, a machine-output record, a worker’s document-progress record, and a supervisor’s response can be three separate paths. Explicit links can state whether the worker observed the output, whether the supervisor’s decision depended on either record, and whether that decision changed a permission or merely added commentary. Coexistence in one log does not by itself prove a causal or operational relationship.

This lens creates targeted investigations: distinguish coexistence from dependency; test whether different paths converge on the same capability; trace feedback into later authority or action; identify which relationships change over time; and find where a valid kernel trace fails to establish the intended organizational coordination. It also applies reflexively to the research program: the stem analysis, relation/focus mapping, Lean obligations, and organization scenarios are distinct courses of work that can cross-inform or converge while retaining separate claims and evidence.

Possible outputs include an interaction graph, path-pair comparison, convergence/divergence map, feedback-cycle trace, and gap report separating recorded links from enforced effects. Use these as views over linked path records, not as a mandate to construct a complete taxonomy of all interactions. The initial test should be a small case—such as worker progress, machine output, and supervisory response—and ask whether the proposed interaction fields preserve assumptions and evidence while clarifying what is merely recorded versus operationally actionable or governance-enforcing.

## 2. Program-design proposal: STREAM as a record medium for polycursive worlds — parked, not a roadmap

**Standing:** Ambitious research objective, not a claim that STREAM is already the best recording system, not an approved roadmap, and not a change to the current spec. “Best in the galaxy” is treated as a motivating challenge whose meaning must be made operational and compared against credible alternatives. The program succeeds by finding limits and improving the system, not by confirming the slogan.

### 2.1 North-star question

Can a small, stable STREAM foundation let people and agents create records that remain understandable and auditable while many distinct processes proceed, interact, and change one another over time—and can carefully layered extensions support useful action without confusing observation, inference, authority, and execution?

The intended range includes a simple personal note; a worker’s evolving document activity; a factory’s machine output, maintenance, and quality decisions; a sole proprietor’s undertaking; a partnership’s distinct yet coordinated actions; and larger operational worlds assembled from tailored rules. The ambition is one common record substrate with explicit, bounded extensions, not one universal ontology or an all-knowing kernel.

### 2.2 What “best” must mean in tests (ten benchmark criteria)

Evaluate STREAM and each proposed extension against a declared benchmark suite and alternative methods. Do not reduce “best” to feature count. Measure at least:

- **Faithful capture:** Can a person or agent record what happened, who observed or reported it, what is asserted versus measured, and what remains uncertain without inventing missing facts?
- **Traceability:** Can every interpretation, generated entry, state transition, and later correction be traced to its source, actor, time context, and governing rule?
- **Compositionality:** Can separately understandable paths be linked and combined without losing their individual history or silently changing their meanings?
- **Temporal adequacy:** Can ordering, duration, validity, anticipated futures, revised plans, and retrospective correction be represented with explicit time semantics and uncertainty?
- **Authority clarity:** Can the system distinguish who may record, who acts, on whose behalf, over which target, and which decisions require external or collective rules?
- **Polycursive coverage:** Can it represent concurrent paths, changing dependencies, feedback, divergence, convergence, and unresolved disagreement without forcing a single narrative?
- **Counterexample visibility:** Do invalid, unsupported, conflicting, or ambiguous paths remain discoverable rather than being normalized into a clean but false account?
- **Human and agent usability:** Can users move from brief notes or long natural-language accounts to reviewable structured records, inspect mappings, correct mistakes, and retain commentary? Measure both task accuracy and effort.
- **Interoperability and durability:** Can records be replayed, exported, checked by independent tools, and interpreted after a Reader or profile changes?
- **Extension discipline:** Can domain-specific operational rules add capability without silently rewriting core meanings or granting authority that the core does not enforce?

Define metrics and success thresholds before each evaluation. Possible measurements include fact-preservation and attribution error, omitted/unsupported-claim rate, reviewer correction rate, trace reconstruction accuracy, replay determinism, proof coverage of invariants, detection rate for planted conflicts, time-to-capture, time-to-audit, and successful cross-tool exchange. Report uncertainty and tradeoffs; do not collapse them into one score unless the weighting is explicit and justified.

### 2.3 Program structure: work packages A–I

**A. Establish the baseline and claims ledger.** Freeze the tested STREAM version, implementation revision, Reader behavior, and available extension mechanisms. Separate current normative guarantees, observed runtime behavior, derived mathematics, profile assumptions, and open aspirations. Build a compact benchmark corpus of real-shaped but safe scenarios: personal notes; office-document progress; machine measurements and corrections; sole proprietor; partnership; cross-book mirrored records; bounded delegation; and a parent-created undertaking. Every scenario states desired outcomes, prohibited outcomes, actors, time assumptions, evidence, and competing interpretations.

**B. Define path and interaction contracts.** Pilot the path schema and polycursive interaction links on a few cases. Give each path and interaction a stable ID; specify states, event ordering, dependencies, effects, provenance, and uncertainty. Distinguish observation, assertion, authorization, inference, intention, and external action. Define when two traces are merely co-located versus linked, dependent, causally ordered, or governed by a common rule. Record absent or disputed links explicitly. [Extraction note, 2026-12-12: the path-schema pilot is held by owner decision; this package is parked and not queued.]

**C. Map the finite foundation exhaustively where possible.** Recompute and check the 128 coordinate addresses, 16 stems, phases, and move relations from their source equations. Prove arithmetic partition and transition invariants in Lean where useful; compare against an independent executable enumerator. Treat mnemonic verb labels as labels until signatures are justified. For each relation and selected focus family, define operand signatures, derived coordinate constraints, phase requirements, authority targets, state effects, and counterexamples. Never treat the 1,152 focus-position pairs as 1,152 supported actions.

**D. Test the current kernel as a record and replay engine.** For every selected contract, create minimal accepted, refused, boundary, and adversarial traces. Include missing/forged provenance, incorrect ownership assumptions, grant scope and exhaustion, conflicting timestamps, duplicate or reordered records, phase mismatch, stale references, cross-book mismatch, overdraw, partial batches, correction and reversal, and conflicting reports. Preserve exact bytes or canonical inputs, hashes, verdicts, refusal reasons, state deltas, and expected-versus-actual results. Differentially compare independent implementations or a small reference model when available.

**E. Test polycursive behavior as compositions.** Move from isolated steps to networks of paths. Exercise two-path and three-path compositions first, then increase size only when a result requires it. Include independent concurrency, a shared resource, a changing membership/authority edge, feedback from an outcome into a later decision, divergent reports, convergence on a shared outcome, delayed or missing input, correction after downstream action, cycles, and a path that becomes disconnected. Test whether the model preserves path-local history while making cross-path effects inspectable. Explore dynamic neighbor sets only after the rule for adding/removing an interaction is explicit.

**F. Separate recording from inference and action.** For each scenario, test four distinct products: (1) what is directly recorded; (2) what a Reader view derives; (3) what a profile or agent infers; and (4) what an operational system executes. Require provenance for generated entries and preserve the original source text or data. Test hallucination/overreach cases: ambiguous “we decided,” uncertain measurements, conflicting partner accounts, missing authority, inferred deadlines, and outcomes attributed to the wrong actor. Require a reviewable mapping from source fragments to proposed entries, confidence/uncertainty labels, and a way to reject or amend generated structure.

**G. Formalize bounded claims, then test refinements.** Use Lean for precisely stated finite or inductive properties: coordinate bijection and partition; invariant preservation; legal move closure; grant-limit monotonicity where specified; replay determinism; path-reference integrity; correction lineage; and selected noninterference properties between independent paths. For every theorem, record its model, assumptions, excluded behavior, and relation to spec clauses and implementation. Use countermodels when assumptions are too strong. Add property-based or exhaustive tests to the executable kernel and compare generated traces against the formal model. A theorem over a model is not implementation conformance until a refinement or correspondence argument is supplied.

**H. Evaluate the human interface and agent-assisted recording.** Run task-based studies with representative users and operators. Ask them to capture a short event, a long narrative, a disputed sequence, and an evolving undertaking; then inspect, correct, link, and retrieve the resulting paths. Measure whether the interface preserves a one-focus starting option, makes additional structure optional, communicates relation and authority constraints, and avoids overwhelming users with exhaustive taxonomies. For agent-assisted transformation, evaluate source-to-entry coverage, unsupported inference rate, review effort, and recovery from user correction. Use icons and compact menus only where they clarify the structure; keep commentary available where symbols alone underdetermine meaning.

**I. Compare and decide on extensions.** For any proposed extension, state the smallest new contract, the user capability it adds, the core invariants it must preserve, competing designs, migration/replay behavior, failure modes, and what remains external. Compare against a baseline without that extension and, where useful, another representation method. Promote a proposal only when evidence shows a persistent capability gap and the extension adds measurable value without damaging provenance, replay, authority clarity, or comprehensibility. The owner’s spec/version process remains the only route to normative adoption.

### 2.4 Required artifact set

Each work package should produce a compact, connected bundle rather than prose alone:

1. scenario and path records with stable IDs;
2. explicit contracts, assumptions, and expected outcomes;
3. reproducible fixtures and adversarial neighboring cases;
4. raw replay/test outputs and state deltas;
5. Lean model/theorems or a reason a proof is not yet appropriate;
6. traceability links to exact spec clauses, source revisions, and workbook rows;
7. human or agent evaluation results when usability is in scope;
8. findings, counterexamples, unresolved claims, and candidate changes;
9. a decision record that says whether the work remains research, becomes a profile/Reader experiment, enters implementation backlog, or is proposed for a future spec iteration.

### 2.5 Gates against premature claims (seven gates)

- **Foundation gate:** equations, encodings, and their generators agree; no axis or verb semantics are borrowed from an earlier interpretation without explicit justification.
- **Contract gate:** each claimed operation has defined operands, authority, temporal behavior, state effect, refusal conditions, and evidence expectations.
- **Composition gate:** tested path networks expose their dependencies and retain local histories; correction and failure do not create invisible downstream inconsistencies.
- **Formal/runtime gate:** theorem assumptions are explicit; implementation correspondence and replay behavior are checked at the stated scope.
- **Human-use gate:** representative users can create and audit records with acceptable error and effort; ambiguity remains visible and correctable.
- **Extension gate:** added capabilities preserve core invariants and have a clear boundary from inference and external execution.
- **Adoption gate:** evidence, alternatives, risks, and migration implications are reviewed before the owner changes normative status or publishes a new spec iteration.

Passing a gate means only that its stated criteria were met. It is not evidence that STREAM is universally optimal. Comparative claims require published baselines, reproducible methods, representative workloads, and independent scrutiny.

### 2.6 First bounded campaign (three scenarios) — not started

To begin without building an exhaustive taxonomy, select three connected scenarios: [Extraction note, 2026-12-12: not begun; campaign parked, pilot held.] (1) a worker and document with a sequence of draft, review, and correction paths; (2) a machine producing measurements that a worker observes and a supervisor responds to; and (3) a sole proprietor or two partners using those records to make a bounded decision. Run them first as record-only traces, then with explicit path-interaction links, then with one carefully scoped operational profile. Include contradictory observations, missing reports, delayed events, authority removal, and post-action corrections. Use the outcomes to identify which requirements belong in the core log, which belong in a Reader view, which need profile rules, and which must remain external.

The campaign’s result is not “polycursion implemented.” It is a reproducible account of which multi-path properties the current system can represent, which it can validate, which it can enforce, which users can reliably author and inspect, and which gaps justify a proposed extension.

---

**Standing restated.** Parked proposal extracted from PR #41, closed as
superseded by the register. Exploratory, not adopted, not a roadmap, pilot
held, full reads parked. No spec change flows from this note. Promotion of
any part requires an owner decision through the spec-register Backlog or
Decisions log, with posture, invariants, layer, change scale,
reversibility, and settling test stated on the register row.
