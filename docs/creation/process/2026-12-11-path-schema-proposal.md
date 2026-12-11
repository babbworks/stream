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
