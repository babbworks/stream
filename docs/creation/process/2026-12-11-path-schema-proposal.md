# STREAM path schema: a shared method for tracing possibility into action

**Date:** 2026-12-11  
**Standing:** Research-method proposal. This document proposes a way to connect investigations; it does not change STREAM v0.1c semantics, Reader behavior, or any owner decision.

## Purpose

STREAM research currently approaches related questions through several forms: the 128-position and stem analysis, relation and focus mappings, kernel replay probes, Lean obligations, and organizational scenarios. Each looks at a different part of how an action or undertaking becomes possible. A shared *path schema* would let these studies describe a candidate route in a common way, while preserving their different methods and levels of certainty.

The central object is a traceable path:

> **question and intended capability → stated starting conditions → proposed sequence → constraints and derivations → observed or proved transitions → interpretation → next decision or question**

The schema is a research instrument, not a new layer of the kernel and not a claim that every organizational process should be reduced to one canonical tree. It should help researchers compare alternatives, identify dependencies, find convergence and divergence, and see exactly where a claim stops being supported by evidence.

## What “path” means

A path is an ordered, inspectable account of a possible progression from a defined starting state toward an outcome. It can describe:

- one STREAM entry and its prerequisites;
- a sequence of entries, moves, and phases;
- a user-facing construction, such as selecting a focus and then supplying relation operands;
- an organizational arrangement, such as a sole proprietor or partnership;
- a formal property to prove about a class of sequences; or
- a comparison among alternate constructions for the same intended capability.

These are related but not interchangeable. A proposed organizational path is not automatically an executable log trace. An accepted trace is not automatically evidence that an organization-level intention has been enforced. A Lean theorem proves only its stated proposition under its stated assumptions. The schema links these levels and marks the transitions between them.

Paths should be allowed to branch, rejoin, and share prerequisites. A tree is a helpful presentation for some questions, but the underlying record should be a graph: one authority condition may support many paths; several paths may converge on the same capability; and one scenario may generate multiple kernel obligations. Do not force cross-cutting dependencies into a single parent-child hierarchy.

## Proposed extension: polycursion across paths — exploratory, not adopted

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

## Flagship research program: STREAM as a record medium for polycursive worlds — proposed

**Standing:** Ambitious research objective, not a claim that STREAM is already the best recording system, not an approved roadmap, and not a change to the current spec. “Best in the galaxy” is treated as a motivating challenge whose meaning must be made operational and compared against credible alternatives. The program succeeds by finding limits and improving the system, not by confirming the slogan.

### North-star question

Can a small, stable STREAM foundation let people and agents create records that remain understandable and auditable while many distinct processes proceed, interact, and change one another over time—and can carefully layered extensions support useful action without confusing observation, inference, authority, and execution?

The intended range includes a simple personal note; a worker’s evolving document activity; a factory’s machine output, maintenance, and quality decisions; a sole proprietor’s undertaking; a partnership’s distinct yet coordinated actions; and larger operational worlds assembled from tailored rules. The ambition is one common record substrate with explicit, bounded extensions, not one universal ontology or an all-knowing kernel.

### What “best” must mean in tests

Evaluate STREAM and each proposed extension against a declared benchmark suite and alternative methods. Do not reduce “best” to feature count. Measure at least:

- **Faithful capture:** Can a person or agent record what happened, who observed or reported it, what is asserted versus measured, and what remains uncertain without inventing missing facts?
- **Traceability:** Can every interpretation, generated entry, state transition, and later correction be traced to its source, actor, time context, and governing rule?
- **Compositionality:** Can separately understandable paths be linked and combined without losing their individual history or silently changing their meanings?
- **Temporal adequacy:** Can ordering, duration, validity, anticipated futures, revised plans, and retrospective correction be represented with explicit time semantics and uncertainty?
- **Authority clarity:** Can the system distinguish who may record, who acts, on whose behalf, over which target, and which decisions require external or collective rules?
- **Polycur­sive coverage:** Can it represent concurrent paths, changing dependencies, feedback, divergence, convergence, and unresolved disagreement without forcing a single narrative?
- **Counterexample visibility:** Do invalid, unsupported, conflicting, or ambiguous paths remain discoverable rather than being normalized into a clean but false account?
- **Human and agent usability:** Can users move from brief notes or long natural-language accounts to reviewable structured records, inspect mappings, correct mistakes, and retain commentary? Measure both task accuracy and effort.
- **Interoperability and durability:** Can records be replayed, exported, checked by independent tools, and interpreted after a Reader or profile changes?
- **Extension discipline:** Can domain-specific operational rules add capability without silently rewriting core meanings or granting authority that the core does not enforce?

Define metrics and success thresholds before each evaluation. Possible measurements include fact-preservation and attribution error, omitted/unsupported-claim rate, reviewer correction rate, trace reconstruction accuracy, replay determinism, proof coverage of invariants, detection rate for planted conflicts, time-to-capture, time-to-audit, and successful cross-tool exchange. Report uncertainty and tradeoffs; do not collapse them into one score unless the weighting is explicit and justified.

### Program structure: a sequence of falsifiable work packages

**A. Establish the baseline and claims ledger.** Freeze the tested STREAM version, implementation revision, Reader behavior, and available extension mechanisms. Separate current normative guarantees, observed runtime behavior, derived mathematics, profile assumptions, and open aspirations. Build a compact benchmark corpus of real-shaped but safe scenarios: personal notes; office-document progress; machine measurements and corrections; sole proprietor; partnership; cross-book mirrored records; bounded delegation; and a parent-created undertaking. Every scenario states desired outcomes, prohibited outcomes, actors, time assumptions, evidence, and competing interpretations.

**B. Define path and interaction contracts.** Pilot the path schema and polycursive interaction links on a few cases. Give each path and interaction a stable ID; specify states, event ordering, dependencies, effects, provenance, and uncertainty. Distinguish observation, assertion, authorization, inference, intention, and external action. Define when two traces are merely co-located versus linked, dependent, causally ordered, or governed by a common rule. Record absent or disputed links explicitly.

**C. Map the finite foundation exhaustively where possible.** Recompute and check the 128 coordinate addresses, 16 stems, phases, and move relations from their source equations. Prove arithmetic partition and transition invariants in Lean where useful; compare against an independent executable enumerator. Treat mnemonic verb labels as labels until signatures are justified. For each relation and selected focus family, define operand signatures, derived coordinate constraints, phase requirements, authority targets, state effects, and counterexamples. Never treat the 1,152 focus-position pairs as 1,152 supported actions.

**D. Test the current kernel as a record and replay engine.** For every selected contract, create minimal accepted, refused, boundary, and adversarial traces. Include missing/forged provenance, incorrect ownership assumptions, grant scope and exhaustion, conflicting timestamps, duplicate or reordered records, phase mismatch, stale references, cross-book mismatch, overdraw, partial batches, correction and reversal, and conflicting reports. Preserve exact bytes or canonical inputs, hashes, verdicts, refusal reasons, state deltas, and expected-versus-actual results. Differentially compare independent implementations or a small reference model when available.

**E. Test polycursive behavior as compositions.** Move from isolated steps to networks of paths. Exercise two-path and three-path compositions first, then increase size only when a result requires it. Include independent concurrency, a shared resource, a changing membership/authority edge, feedback from an outcome into a later decision, divergent reports, convergence on a shared outcome, delayed or missing input, correction after downstream action, cycles, and a path that becomes disconnected. Test whether the model preserves path-local history while making cross-path effects inspectable. Explore dynamic neighbor sets only after the rule for adding/removing an interaction is explicit.

**F. Separate recording from inference and action.** For each scenario, test four distinct products: (1) what is directly recorded; (2) what a Reader view derives; (3) what a profile or agent infers; and (4) what an operational system executes. Require provenance for generated entries and preserve the original source text or data. Test hallucination/overreach cases: ambiguous “we decided,” uncertain measurements, conflicting partner accounts, missing authority, inferred deadlines, and outcomes attributed to the wrong actor. Require a reviewable mapping from source fragments to proposed entries, confidence/uncertainty labels, and a way to reject or amend generated structure.

**G. Formalize bounded claims, then test refinements.** Use Lean for precisely stated finite or inductive properties: coordinate bijection and partition; invariant preservation; legal move closure; grant-limit monotonicity where specified; replay determinism; path-reference integrity; correction lineage; and selected noninterference properties between independent paths. For every theorem, record its model, assumptions, excluded behavior, and relation to spec clauses and implementation. Use countermodels when assumptions are too strong. Add property-based or exhaustive tests to the executable kernel and compare generated traces against the formal model. A theorem over a model is not implementation conformance until a refinement or correspondence argument is supplied.

**H. Evaluate the human interface and agent-assisted recording.** Run task-based studies with representative users and operators. Ask them to capture a short event, a long narrative, a disputed sequence, and an evolving undertaking; then inspect, correct, link, and retrieve the resulting paths. Measure whether the interface preserves a one-focus starting option, makes additional structure optional, communicates relation and authority constraints, and avoids overwhelming users with exhaustive taxonomies. For agent-assisted transformation, evaluate source-to-entry coverage, unsupported inference rate, review effort, and recovery from user correction. Use icons and compact menus only where they clarify the structure; keep commentary available where symbols alone underdetermine meaning.

**I. Compare and decide on extensions.** For any proposed extension, state the smallest new contract, the user capability it adds, the core invariants it must preserve, competing designs, migration/replay behavior, failure modes, and what remains external. Compare against a baseline without that extension and, where useful, another representation method. Promote a proposal only when evidence shows a persistent capability gap and the extension adds measurable value without damaging provenance, replay, authority clarity, or comprehensibility. The owner’s spec/version process remains the only route to normative adoption.

### Required artifact set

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

### Gates against premature claims

- **Foundation gate:** equations, encodings, and their generators agree; no axis or verb semantics are borrowed from an earlier interpretation without explicit justification.
- **Contract gate:** each claimed operation has defined operands, authority, temporal behavior, state effect, refusal conditions, and evidence expectations.
- **Composition gate:** tested path networks expose their dependencies and retain local histories; correction and failure do not create invisible downstream inconsistencies.
- **Formal/runtime gate:** theorem assumptions are explicit; implementation correspondence and replay behavior are checked at the stated scope.
- **Human-use gate:** representative users can create and audit records with acceptable error and effort; ambiguity remains visible and correctable.
- **Extension gate:** added capabilities preserve core invariants and have a clear boundary from inference and external execution.
- **Adoption gate:** evidence, alternatives, risks, and migration implications are reviewed before the owner changes normative status or publishes a new spec iteration.

Passing a gate means only that its stated criteria were met. It is not evidence that STREAM is universally optimal. Comparative claims require published baselines, reproducible methods, representative workloads, and independent scrutiny.

### First bounded campaign

To begin without building an exhaustive taxonomy, select three connected scenarios: (1) a worker and document with a sequence of draft, review, and correction paths; (2) a machine producing measurements that a worker observes and a supervisor responds to; and (3) a sole proprietor or two partners using those records to make a bounded decision. Run them first as record-only traces, then with explicit path-interaction links, then with one carefully scoped operational profile. Include contradictory observations, missing reports, delayed events, authority removal, and post-action corrections. Use the outcomes to identify which requirements belong in the core log, which belong in a Reader view, which need profile rules, and which must remain external.

The campaign’s result is not “polycursion implemented.” It is a reproducible account of which multi-path properties the current system can represent, which it can validate, which it can enforce, which users can reliably author and inspect, and which gaps justify a proposed extension.

## Questions the schema is meant to investigate

The schema provides a disciplined way to ask a family of higher-order questions:

1. **Initiation:** What can serve as a beginning—an identity, a concern or claim, a relation, a permission, a record space, a temporal anchor, or an intended outcome? What must already exist for that beginning to be expressible or actionable?
2. **Role and relation:** Given a focus, what operand role could it fill under `in`, `is`, `may`, or `to`? What other operands must be named? Is the interpretation directly specified, a construction choice, or an open hypothesis?
3. **Encoding:** Which position, stem, relation coordinate, phase, and move describe the proposed step? Which coordinates are stored, and which are derived by the kernel from actor, subject, source, or prior state?
4. **Admissibility:** What must be true for the kernel to accept the step? Which authority checks, identity-class rules, references, units, time constraints, and state guards apply?
5. **Transition:** If accepted, what state changes? If refused, at which guard and with what reason? If pending or warned, what remains unresolved and what action can resolve it?
6. **Composition:** Can this step follow the preceding steps? Can two otherwise valid paths be composed? Do grants, continuations, paired records, or separate logs interact in the intended way?
7. **Meaning and capability:** What does the path let a person, partnership, machine, or undertaking do? Is that a user interpretation, a Reader profile behavior, a kernel-enforced capability, or a proposed spec extension?
8. **Time:** Which past anchors, present events, validity intervals, durations, deadlines, and future horizons enter the path, and what do they actually constrain? Time is not assumed to be one universal starting field.
9. **Coverage and limits:** What comparable cases have been checked? Which near-neighbor refusal or counterexample would distinguish the proposed rule from a weaker explanation? What has not been established?

## Path record: proposed fields

The initial implementation can be a human-readable Markdown record plus stable identifiers in a workbook or CSV index. Do not begin with an elaborate database if a few linked records suffice. The fields below define the information to retain; each field may point to a richer artifact rather than duplicating it.

### Identity and purpose

- **Path ID:** Stable, unique identifier (for example, `PATH-ORG-SO-001`). Do not reuse an ID when the question changes materially.
- **Title:** Short descriptive name.
- **Question ID(s):** Link to the question or questions this path addresses.
- **Intent / desired capability:** State the practical or conceptual outcome in plain language, such as “a partner records a claim on behalf of the partnership.”
- **Investigation family:** Initiation, focus/relation, position semantics, authority, time, composition, organization, Reader, or formal property. Multiple tags are allowed.
- **Status:** Proposed, ready to probe, probing, evidence recorded, interpretation open, design question, superseded, or closed. Status is research workflow, not spec adoption.

### Starting conditions

Record the minimum state needed to make the path meaningful and reproducible:

- principals, actors, recorders, subjects, and their distinct roles;
- books/logs, boundaries, resources, or other referenced identities;
- ownership, membership, grants, policies, and relevant scopes;
- prior entries or state facts required by the candidate sequence;
- time anchors, validity boundaries, and assumed ordering where relevant;
- fixture, seed, policy, source revision, and any hashes needed to reproduce a run.

Mark each starting condition as one of:

- **given** — deliberately held fixed for this study;
- **derived** — computed from earlier facts or kernel rules;
- **spec-required** — required by an identified normative clause;
- **construction choice** — selected by the researcher to test one candidate;
- **unknown** — unresolved and potentially decisive.

Avoid smuggling the desired conclusion into the setup. If the question is whether a delegate can act for principal P, do not label that delegate as authorized in the starting state unless the grant that creates the authorization is explicitly part of the path.

### Step sequence

Each path contains one or more ordered **steps**. Every step should have a stable local key, such as `PATH-ORG-SO-001.S03`, and as applicable:

- **Step kind:** proposed STREAM entry, control item, move/continuation, UI selection, external organizational event, or proof obligation.
- **Intent:** What this step is meant to accomplish.
- **Actor / recorder / represented principal:** Keep these identities separate; record `for` attribution explicitly where used.
- **Focus and operands:** Selected focus, role it occupies, companion operands, and references.
- **Relation:** `in`, `is`, `may`, `to`, or not applicable. Include the relation’s current spec-defined slot meanings when interpreting it.
- **Position / coordinates:** Position `c`, current label if any, and decoded `F,S,M,O,R,D`. Note whether a verb name is only a mnemonic label or whether a separate signature has actually been established.
- **Phase and move:** Instant, begin, sample, end, or other valid form; move/monoid operation and cited entry where applicable.
- **Payload:** Value, quantity, unit, text, action list, limit, source, evidence, horizon, or other relevant content.
- **Expected transition:** Prediction before a probe or proof, including the expected verdict and changed state.
- **Actual result:** Accepted/refused/pending/warning, refusal code and reason, proof result, or not run.
- **State delta:** What new identity, relation, permission, balance, open phase, or other modeled fact appears or changes. Include relevant unchanged facts if they resolve an ambiguity.
- **Evidence pointer:** Exact spec clause, source file and function, test vector, lab artifact, Lean theorem, workbook row, or note. Include commit/revision if findings may drift.

Not every path step is a kernel entry. Explicitly label conceptual, user-interface, external, and formal steps; never fabricate a STREAM encoding merely to make unlike events look uniform.

### Preconditions and constraints

Maintain a list of requirements that constrain one or more steps. Give each a stable constraint ID and record:

- the requirement in testable language;
- its scope: step-local, path-wide, history-dependent, profile-level, or external/organizational;
- its source and standing: spec rule, implementation rule, mathematical consequence, owner decision, construction assumption, hypothesis, or open question;
- the step(s) that depend on it;
- how it can be checked: static inspection, kernel replay, counterexample, Lean proof, Reader profile evaluation, or human interpretation;
- the observed outcome and limits.

For v0.1c paths, keep especially visible the distinction between encoded coordinates and derived facts. `F` depends on source/reporting conditions; `S` follows the subject’s fixed record/resource class; `O` follows ownership relative to actor; `D` invokes continuation/undo requirements; phase rules can require a matching begin; authority is checked on the relevant target and operation. A candidate focus or button does not choose these facts independently.

### Outcome, interpretation, and evidence standing

Every path should conclude with three separate statements:

1. **Observed/formal result:** What happened in the implementation, or what exact theorem was proved?
2. **Interpretation:** What does that result suggest about the relation, construction, or organizational capability?
3. **Limit:** What does this not establish, and which assumptions or untested cases remain?

Tag the evidence kind precisely. Useful values include:

- **normative spec rule** — text in the current designated spec version;
- **owner decision** — a recorded design choice by the owner;
- **mathematical derivation** — follows from a stated equation or definition;
- **source inspection** — behavior inferred from a specific implementation path;
- **replay/test observation** — one or more executable cases with reproducible inputs;
- **formal theorem** — a checked theorem with assumptions and code revision;
- **organizational interpretation** — a proposed meaning or capability above kernel mechanics;
- **hypothesis / open question** — not yet resolved.

One path may carry several evidence tags, but each conclusion must point to the evidence that supports it. An accepted sample is not a universal rule. A refusal establishes only the tested refusal conditions unless a general theorem or normative rule supports a broader statement.

## Method: a repeatable investigation cycle

### 1. Frame the question before encoding it

State one central question, its intended capability, and at least one plausible alternative explanation. Define what result would support, weaken, or leave the question unresolved. Separate “Can this sequence be recorded?” from “Does this sequence enforce the governance we want?”

### 2. Choose the narrowest useful layer

Name the layer being examined before testing:

- **combinatorial/mathematical:** coordinate spaces, stems, moves, invariants, graph shape;
- **semantic:** what an identity, relation, focus, or phase is proposed to mean;
- **encoding/spec:** whether the candidate is representable under a specific version;
- **kernel/runtime:** whether a concrete sequence is accepted and how state changes;
- **profile/Reader:** what choices are shown, hidden, warned, or explained;
- **organizational:** whether the construction meets a sole proprietor, partnership, or other governance intention.

Test within one layer first when possible. Carry results upward only with an explicit bridge: “the kernel accepts this trace” does not itself imply “the partnership decision is jointly controlled.”

### 3. State a minimal candidate path and alternatives

Construct the smallest sequence that could answer the question. Keep alternative paths separate when their starting assumptions differ. For a proposed capability, include a near-neighbor path that should fail if the suspected guard is real. Examples include removing a `for` grant, omitting a boundary grant, exceeding a limit, changing a cited entry, or using a mismatched phase.

Where a question concerns initiation, compare genuinely distinct beginnings rather than treating one as universal: for example, a log/recording ground, a named participant, a concern or claim, a `may` relation, a time anchor, or a `to`-framed intended outcome. The current meaning of `to` remains the spec-defined quantitative transfer; broader telos interpretations must be tagged as hypotheses unless adopted through the normal design process.

### 4. Derive expected conditions before execution

For every step, list the operands, coordinate derivations, phase requirements, authority targets, history dependencies, and predicted effects. Identify which checks are supposed to decide the result. This prediction makes a probe falsifiable and allows surprises to be preserved instead of rationalized after the fact.

### 5. Execute the right method for the claim

- Use **arithmetic or enumeration** for finite coordinate questions, stem partitioning, combinatorial coverage, and move properties.
- Use **spec/source tracing** to locate normative and implementation conditions, keeping those sources distinct.
- Use **kernel replay** for concrete acceptance, refusal, warning, pending state, and state-delta observations.
- Use **Lean** when a property is precise enough to state over a defined model, especially invariants, closure conditions, impossibility results, and exhaustive bounded cases. Record model correspondence and assumptions; a theorem about an abstraction does not automatically prove the implementation conforms to the spec.
- Use **Reader/profile evaluation** for which options are exposed and how a result is presented, not as a substitute for kernel authorization.
- Use **organizational analysis** to judge whether a technically valid construction actually satisfies the intended decision, ownership, continuity, or recovery behavior.

### 6. Preserve the complete result, including failure

Record the actual input sequence or a reproducible fixture, hashes/revision, ordered verdicts, refusal codes/reasons, state deltas, warnings, and pending resolutions. Include accepted and refused neighboring cases. A failed prediction should trigger revision of the path assumptions or constraints, not silent editing of the expected result.

### 7. Interpret and carry upward carefully

Write the narrowest conclusion warranted by evidence, then state what it could mean at the next layer as a separate interpretation. For example:

- **Kernel result:** a recorder with log-write permission and an applicable `for` grant created a book whose owner is P.
- **Organizational interpretation:** this is a candidate mechanism for an undertaking to own a book through a human recorder.
- **Still open:** whether a parent undertaking can create P, govern P across logs, retain/revoke powers, or enforce a collective decision rule.

This separation is essential to a layered research program.

### 8. Link, compare, and revise

Connect the path to its question, constraints, spec clauses, probe, theorem, workbook rows, and relevant organization scenario. Compare paths by shared prerequisites and outcomes. Record convergence (different beginnings reach the same modeled capability), divergence (similar beginnings impose different requirements), and missing bridges (a desired organizational meaning with no tested construction).

### 9. Decide what happens next without converting evidence into policy

An investigation may result in: a new probe, a Lean obligation, a clarified interpretation, an interface-profile experiment, a backlog task, a proposed spec change, or closure as already settled. Only the appropriate owner process can adopt a normative rule or change a spec version. Evidence is input to that decision, not the decision itself.

## Outputs generated from linked paths

The schema should support multiple views of the same underlying investigation, rather than force every audience into one table:

- **Path register:** IDs, questions, intended capabilities, layer, evidence standing, status, and next action.
- **Step traces:** ordered actions with predicted and actual verdicts, reasons, and state changes.
- **Dependency graph:** prerequisites, source rules, grants, identities, and prior entries shared across paths.
- **Alternative comparison:** multiple routes to one capability, such as one shared book with multiple views versus corresponding records in separately owned books.
- **Coverage map:** explored versus unexplored relations, stems, positions, phases, focus families, authority cases, and organization families. Coverage means examined, not validated.
- **Evidence/claim map:** each claim connected to its exact source and evidence type, with scope and limitations.
- **Counterexample and gap report:** predicted paths that fail, accepted paths that do not meet the intended governance outcome, untested edges, and missing semantic bridges.
- **Design change candidates:** questions that may warrant a profile, Reader, kernel, or spec change, preserving the evidence chain and owner decision status.

## Relationship to existing STREAM work

The path schema is intended to connect current strands without replacing their specialized records:

- The **128-position/stem and move work** supplies finite coordinates and transition candidates. Paths test which distinctions matter to a proposed sequence; it does not make mnemonic verb labels into argument signatures.
- The **focus × relation × position map** supplies candidate pairings and role hypotheses. Paths can promote selected candidates into explicit signatures and tests, while preserving the current map’s exploratory standing.
- **Kernel probes and test-results records** supply executable evidence and counterexamples. A path references runs and their raw results rather than paraphrasing away refusal details.
- **Lean studies** supply formal obligations over explicit models. Paths state the intended proposition and connect theorem assumptions to the relevant spec and runtime examples.
- **Sole-proprietor and partnership studies** supply intended organizational capabilities and alternative starting families. They remain distinct scenarios that can share path steps or constraints.
- **Reader composition work** supplies a user-facing path through selections and commentary. It should expose candidate choices according to supported roles and make uncertainty visible, while the kernel remains responsible for its own rules.
- **Time and initiation inquiry** supplies questions about anchors, horizons, phases, and purposeful framing. Paths allow time to enter at multiple points without declaring it universally first or treating every time phrase as a core temporal identity.

## Worked miniature example: P-owned book

**Question:** Can an employee create a book owned by undertaking principal P, and what does that establish?

**Intent:** Test whether human recording and undertaking ownership can be separate roles in one genesis path.

**Starting state:** P exists as a principal; actor A is a non-root recorder; A has log-write permission; an explicit grant permits A to record for P for the relevant book-creation action. The exact fixture and grants are linked by ID and revision. If P’s prior existence or grant provenance is being tested, that must be a separate path or included earlier in this one.

**Sequence:** (1) Establish the applicable permission and `for` relationship. (2) A records the proposed book birth attributed to P. (3) Replay the log and inspect the created identity’s owner. (4) Remove only the `for` grant in a near-neighbor fixture and replay.

**Expected:** The complete path is accepted and the new book’s owner is P; the near-neighbor is refused for the missing authority condition. Record actual codes and reasons from the run rather than assuming them.

**Interpretation:** If observed, the path supports a narrow construction in which the recorder differs from the principal that owns the born book.

**Limit:** It does not prove P’s organizational formation, parent-created or cross-log governance, a joint partner decision rule, or the continued validity of P’s authority. Those require their own paths and evidence.

This example shows why a path contains both mechanics and interpretation while keeping them separate.

## Suggested first use

Do not migrate all existing work at once. Pilot the schema on a small, contrasting set:

1. a one-focus `is` record (simple assertion path);
2. an `in` membership/location path with a boundary and a near-neighbor authority or one-place refusal;
3. a bounded `may` grant chain, including an exhaustion or over-delegation case;
4. a `to` transfer with pending/settlement or reversal, retaining its quantitative meaning;
5. a sole-proprietor and partnership comparison for one shared intended capability;
6. one initiation path beginning from a concern or intended outcome, explicitly marking any broader `to`/telos reading as hypothesis.

For each pilot, ask whether the schema made assumptions visible, predictions testable, refusals reusable, and upward interpretation more precise. Simplify fields that are consistently empty; add fields only when repeated investigations show that a distinction is lost without them.

## Candidate repository follow-up (not performed here)

When the owner chooses to operationalize this proposal, likely touchpoints are:

- `design/README.md` — explain where the shared path method sits in the design record and how it relates to labs and normative spec material.
- `design/work-queue/` — create a bounded task for a pilot, with one named owner and deliverable.
- `design/focus-verb-map/` and its workbook source CSVs — link selected focus-position rows to path IDs; avoid turning all 1,152 candidate pairs into assumed valid paths.
- `docs/creation/process/2026-12-11-focus-position-map.md`, `2026-12-11-relation-signature-probes.md`, and `2026-12-11-deep-relation-probes.md` — add path references for relevant evidence, preserving their current results and limitations.
- The **test-results workbook** — link concrete probe runs and claims to path IDs; preserve raw result provenance and evidence standing.
- The **organization-unfolding workbook** — link sole-proprietor, partnership, and later organization scenarios to path IDs, retaining its organizational interpretation layer.
- The **Lean lab and theorem index** — connect each formal obligation to a path and document the model/spec/runtime correspondence and theorem assumptions.
- `design/stream/persistent-questions.md` and the **spec register/backlog** — add only questions or tasks that remain open after the pilot; do not duplicate the path records as prose decisions.

These are candidate links, not instructions to edit every location. The pilot should reveal which repositories and registers are authoritative for each field and whether one shared index is warranted. Workbooks remain governed by their own source-of-truth and generation routines.

## Success criteria

The proposal is useful if a new investigator can take a path ID and quickly answer:

- What question is this path testing, and at what layer?
- What exact initial assumptions and sequence were used?
- What did we predict, what actually happened, and how can it be reproduced?
- Which rules were normative, which facts were derived, and which parts were assumptions?
- What organizational or interface meaning is supported, and what remains unproven?
- Which alternatives, dependencies, counterexamples, and next steps connect to it?

The resulting map should let us study STREAM’s common mathematical and logical foundation while respecting the variety of operational worlds built on it. Its organizing principle is traceability across layers—not premature unification of meanings.
