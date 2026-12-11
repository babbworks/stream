# STREAM structure inventory and candidate organization patterns

**Status:** Proposed research analysis in the abstract-organization lab; not a STREAM decision, v0.1c change, or owner approval.
**Prepared by:** Codex, 2026-12-09.
**Question:** Which reusable elements of organization design can be derived from STREAM's mathematics and record contracts, and which need added interpretation rules?

## Finding in brief

STREAM already supplies a compact, general record substrate for identities, boundaries, claims, authority, typed quantities, ordered changes, evidence links, and replay. Those ingredients can support a candidate organizational grammar: identify actors and resources, place them in scopes, state properties or claims, delegate permissions, record flows, and follow lifecycle changes over time.

That grammar is not yet a universal organization model. The kernel does not define task, role, capability, requirement, dependency, capacity planning, objective, or optimal assignment as general concepts. These can be expressed through typed identities and relations, but their meaning and inference rules must be supplied by a profile or another logic layer. The earlier Python/clingo experiment showed that one such profile can operate over two different datasets; it did not show that the profile follows from STREAM's algebra.

The key distinction is between **address structure**, **kernel semantics**, and **candidate generative interpretation**. The same seven-bit coordinate is used in each discussion, but its axis labels must not be silently carried from one layer to another.

## 1. Structure inventory

| Structure | What the source establishes | Organizational use it could support | What it does not establish |
|---|---|---|---|
| Seven-bit coordinate `c` | A unique integer address from six fields: `c = 64F + 32S + 16M + 8O + 2R + D`; 128 addresses. Four phases yield 512 address/phase combinations. | A finite, compositional space for classifying record operations and their continuations. | 128 distinct meanings, usable operations in every cell, or a complete organization taxonomy. Unique addresses are not unique semantics. |
| Coordinate fields in the generative matrix | The older candidate interpretation reads F as frame/world, S as sign/substance, M as fact/possible, O as self/other, R as `in/is/may/to`, D as into/out. Its own ledger marks meanings and coverage as open. | A possible higher-level account of how an organization record relates to its frame, represented world, modality, party, relation, and direction. | That these meanings are uniquely derived, that each bit independently earns its place, or that current kernel behavior follows these interpretations. |
| Coordinate fields in v0.1c | The kernel derives F from source presence (reported/enacted), S from the subject kind's resource class, and O from actor/owner difference; M is a stored pending bit; R and D identify relation and orientation. The kernel checks stored/derived consistency. | Stable kernel checks for provenance mode, resource class, acting relative to ownership, pending status, relation, and direction. | The older frame/sign/possibility/self-other reading as v0.1c semantics. Those readings are candidates for a different interpretive layer, not a license to reinterpret kernel bits. |
| Four relation laws | `in` models containment/membership; `is` sets properties; `may` computes authority through grants; `to` posts paired, conserved quantities. | A sparse structural vocabulary for scope, description, permission, and resource movement. This is the strongest direct basis for an abstract organizational model. | Role, task, capability, dependency, contract, or causal semantics just from relation names. Each application needs typed operands and rules. |
| Move monoid | μ toggles D, ν toggles O, σ clears M. In the finite model these generate eight maps and 768 legal source/destination continuations. From c=0 the reachable outputs are 0,1,8,9; the moves preserve R, F, and S. | A small algebra of local continuations: reverse orientation, change the represented side, or settle a pending state, subject to continuation, authority, and state guards. | A generator of new relation families, a proof/creation of the 128 coordinates, or evidence/authorization for a change. It transforms an existing cell and leaves relation R fixed. |
| Phases and continuations | Instant, begin, end, and sample distinguish event timing; an end must cite its begin. A phase end does not by itself say work succeeded or was completed. Links distinguish continuation, evidence, actuation, anticipation, realization, and other contracts. | Lifecycle views, interval pairing, pending work, observations, and links between plan and result. | A universal task lifecycle, dependency calculus, or causal explanation. Those require profile rules and exact link meanings. |
| Identity and kinds | Birth paths and Register indices give stable identities; seed kinds include principal, boundary, kind, pack, book, thing, unit, and item; identity kind/class is part of kernel state. | A common carrier for people or machines, scopes, work objects, resources, units, and definitions without naming departments in code. | A universal ontology. Kind names and what qualifies as a task, role, team, or resource remain declared interpretations. |
| Authority and governance | Roots begin at GENESIS; `may` grants are traced to roots, constrained by the granter, and can be delegated/amended under specified rules. | Governance, access rights, delegation, and accountable adoption of declarations or actions. | Competence, moral legitimacy, truth, or sound inference. Permission is distinct from ability and evidence. |
| Units and conservation | Quantities use declared unit steps; transfers are exact and balance per unit; resource-class holdings cannot go negative except for issuers/outside books. | Measuring time, energy, materials, money, credits, usage, or other typed flows and reading them at different boundaries. | A generic capacity optimizer, arbitrary conversion, utility score, or resource-allocation policy. Those are derived calculations with explicit rules. |
| Reported claims and evidence | `src` marks a reported fact; observed and authoritative state are kept distinct. Typed links and extras preserve source, reason, model, outcome, validity, and other context. | Provenance-aware organizational knowledge, reviews, proposals, and auditable evidence trails. | External truth or a formal proof. A kernel-accepted claim is a valid record under kernel rules, not an established fact about the world. |
| Append-only history and views | Entries are ordered, sealed, attributable and replayed. A view is computed from a log prefix and does not write back. | Historical organization states, role/permission changes, comparisons across prefixes, and reproducible projections. | An inference engine. A Reader must name its profile, parameters, completeness assumptions, and method if it derives conclusions. |
| Declared profiles / Loom direction | Packs bind declarations; separate Loom research proposes expressions, rules, actions, activation, invocation, fresh identities, emission, and retirement. | A route toward generating domain schemas and rules over the shared record substrate. | That v0.1c currently parses, activates, or checks such inference rules. The candidate rule language and its evaluator are not part of the v0.1c kernel. |

### Coordinate generations must stay distinct

The 128-coordinate model and v0.1c share the arithmetic, but the current kernel derives several fields for operational checks. In v0.1c, F tracks reported versus enacted, S tracks resource class, O compares actor with owner, and M marks pending state. In the older generative interpretation, F/S/M/O were proposed as frame/world, sign/substance, fact/possible, and self/other. R and D retain relation and direction roles in both accounts, but that overlap does not settle the rest.

This is not a minor naming issue. A claim that organization design follows from a matrix needs to say whether it is derived from the **mathematical address space**, the **v0.1c operational bit contracts**, or the **older semantic interpretation**. Treating these as one layer would make the proposed derivation appear stronger than its evidence.

## 2. Candidate organization-pattern catalog

The first six rows below are kernel-level organizing primitives. The remaining rows are plausible compositions or profile-level concepts. “Candidate universal” means a useful cross-domain pattern to test; it does not mean a proved universal or an adopted STREAM term.

| Candidate pattern | STREAM substrate and direction | What may be reusable across systems | Additional semantics/evidence still needed | Current standing |
|---|---|---|---|---|
| **Identity and boundary** | Birth identities of kinds `principal`, `boundary`, `thing`, `item`, `book`, and others; `in` places an identity in a boundary. | Any system can name participants, objects, scopes, and resources with stable references. | The domain's entity types, boundary purpose, and admission criteria. | Direct carrier; domain ontology is profile-defined. |
| **Membership and scope** | `in` relation, transitive/irreflexive containment; role membership is an `in` fact; principals can be in many boundaries, resources occupy one place. | Team membership, project participation, location, scope, and nested organization structures. | Whether containment means membership, custody, location, jurisdiction, or another scoped relation; overlap rules for each kind. | Direct operation; interpretation by type/profile. |
| **Property, qualification, and claim** | `is` maps a subject/property to a typed value; reported facts and authoritative facts have different folds. | Attributes, status, skill claims, policy declarations, and organization metadata. | Value schemas, cardinality, source quality, conflict handling, and which assertions are authoritative. | Property-setting is direct; qualification semantics are profile-defined. |
| **Permission and delegation** | `may` grants actions over a target; grants trace to roots and attenuate through delegation. | Who may declare, change, approve, or perform specified actions, including delegated authority. | Authentication and governance assumptions; exact action/scope mapping. | Strong direct kernel support. It does not mean ability or obligation. |
| **Resource flow and obligation-like holds** | `to` transfers a quantity by unit; pending `to` can reserve a hold; reversals and settlement are constrained. | Money, energy, time, stock, or other additive flows; possible commitments can be kept distinct from posted effects. | Which quantities are conserved, who bears them, what releases a hold, and what constitutes fulfillment or debt. | Direct for declared units and transfer rules; domain obligation semantics remain open. |
| **Lifecycle and temporal state** | Begin/end/sample/instant phases, pending state M, cited continuations, anchors, validity windows, and append-only replay. | Opening, active, paused, completed, observed, or corrected process states. | Which lifecycle belongs to which kind; what counts as successful completion; effective time and correction policy. | Kernel supplies timing and continuation mechanics; application supplies lifecycle meanings. |
| **Role or position** | A typed property (`is`) or membership in a role boundary (`in`), associated with an identity. | Reusable slots such as reviewer, operator, owner, maintainer, or coordinator. | Whether roles are categories, memberships, permissions, qualifications, or bundles of these; multiplicity and succession rules. | Compositional candidate; no unique mapping established. |
| **Capability and requirement** | A capability may be recorded as a property/claim with evidence; requirements can be typed facts. `may` separately represents permission. | Check whether a participant has declared or evidenced qualifications needed by a task. | Credential/evidence policy, requirement logic (`all`, `any`, thresholds), expiry, and completeness of the capability scope. | Profile-level. Do not equate “can” with “may.” |
| **Assignment** | A property such as `assigned-to`, membership in a work scope, or a compound of `is` and `may`; the chosen encoding depends on whether assignment is claim, proposal, or authorization. | Express candidate and adopted allocation of work to actors/resources. | Single versus multiple assignees; acceptance, authorization, effective interval, reassignment, and distinction between assignment and execution. | Open mapping; the lab staging probe is only an example. |
| **Dependency and derivation** | Explicit typed relations plus links (`cites`, `records`, `actuates`, `anticipates`, `realises`) can preserve references. | Build prerequisite graphs, evidence chains, and derivations that can be inspected and replayed. | A named predicate/rule semantics, transitive closure, proof objects, conflict/unknown handling, and whether an edge is causal or merely referential. | Inference/profile layer; ordinary links alone do not infer dependencies. |
| **Capacity, contention, and incompatibility** | Typed unit quantities, books, boundaries, time intervals, and replayed flows supply inputs to calculations. | Detect loads, budgets, shared limits, competing allocations, or mutually exclusive assignments. | Capacity scope/window, aggregation, concurrency, optimization objective, and what happens when limits are unknown. | Profile calculation or solver; not a general kernel guard today. |
| **Evidence, review, and adoption** | Attributed reports, source/evidence links, reviewer identities, grants, and later authoritative records can be kept separately. | Track who proposed, checked, accepted, rejected, and enacted a claim or plan. | Review standard, evidence sufficiency, checker trust, conflict resolution, and adoption criteria. | Harness-friendly; formal inference checks require a named checker/profile. |
| **Plan generation and scenario comparison** | A Reader can fold a selected prefix and apply a declared profile; the log remains unchanged until the user appends selected records. | Generate feasible alternatives and inspect their premises, tradeoffs, and future effects. | Search procedure, objective, bounds, completeness, uncertainty, provenance, and user choice. | Proposed view/solver capability, not a kernel consequence. |

## 3. What the current math contributes to organization design

The strongest direct contribution is a **small structural basis with distinct contracts**: boundaries and membership (`in`), typed properties and claims (`is`), permission and delegation (`may`), and conserved quantitative effects (`to`). Stable identities, time, links, authority, and replay make those structures attributable and historical. This is already a useful substrate for describing organizational systems without embedding department names or business labels into the kernel.

The move monoid contributes a narrower but real layer. It defines which local continuations are algebraically available from a cell and which dimensions remain invariant under them. Because the moves cannot change R, a move cannot turn a membership fact into a property claim or a transfer into a grant. A separate new fact or a different declared rule is required. That is a valuable design constraint for any organization generator: transitions should preserve relation identity unless an explicit operation changes it.

The more ambitious claim—that the same algebra **derives** universal organizational forms—remains open. The coordinate count proves address uniqueness. The move laws prove properties of the supplied finite model. The four relation laws provide operational contracts. None alone proves that all organizations reduce to these patterns, that each pattern has a unique encoding, or that a planner can infer valid assignments without external rules.

## 4. What the previous rule-profile experiment did and did not show

The Python probe used a generic predicate/rule vocabulary for a microgrid workflow and a digital archive. It computed transitive task dependencies, all-of capability eligibility, feasible assignments under capacity and incompatibility constraints, premise traces, and blocked/unknown/contested readings. A clingo encoding agreed with the Python results on those two datasets and the bounded no-solution case. These are useful executable examples of a **profile operating over generic relations**.

The predicates, requirements, permission relation, capacity values, incompatibilities, and completeness assumptions were inputs to the profile. They were not derived from the cell bits or move monoid. The independent solver comparison checks agreement between two implementations of the chosen rules; it does not prove that those rules are universal or that they are the only valid interpretation. The follow-up v0.1c staging experiment likewise showed a boundary: the kernel accepts a properly authorized record even when the profile says the assignment is blocked.

## 5. Candidate layered account

```text
STREAM math and record kernel
  identities · in/is/may/to · authority · units · time · links · replay
                          │
                          v
Interpretation profile / inference rules
  roles · capabilities · requirements · dependencies · capacities · policies
                          │
                          v
Derived organization view or candidate plan
  graph · eligibility · blockers · alternatives · derivation trace
                          │ explicit review and selection
                          v
Staged STREAM entries → kernel checks + profile checks → explicit append
```

This supports three distinct prospects:

- **Harness:** STREAM records inputs, assumptions, engine runs, derivations, reviews, authority, and resulting actions from any external solver or person.
- **Inference layer:** a declared profile defines formal rules and a checker validates derivations over selected STREAM records.
- **Generator:** a search process produces candidate structures or plans. It needs its own search, bounds, objective, completeness, and uncertainty contract; neither the kernel nor inference checking implies generation.

The most defensible near-term hypothesis is that STREAM can provide a reusable **organizational substrate and harness**, with profiles supplying organization-specific logic. A universal profile or inference language is a separate claim to test.

## 6. Next evidence needed

1. Select a small representative pattern set: membership, role, capability/requirement, assignment, dependency, delegated authority, resource capacity, and completion.
2. For each, map exact identities, relations, directions, units, evidence, state effect, Reader wording, and profile assumptions. Mark an unmapped/open result rather than inventing a semantic fit.
3. Encode the same patterns in at least three structurally different examples. Change domain labels and data first; then record every rule that must change.
4. Give one pattern two competing STREAM encodings and compare their guards, replay effects, ambiguity, and cross-boundary readings.
5. Use the monoid explicitly: enumerate which operations each candidate pattern needs and flag when a supposed transformation would need to change invariant dimensions R/F/S.
6. Compare the profile-derived result with an independent implementation, while treating agreement as implementation evidence rather than proof of universality.
7. Only after these mappings are stable should the Reader interaction contract be designed around the derived graph, blockers, alternatives, provenance, and staged entries.

## Exact source references

- `spec/versions/v0.1c.md#v01c-kernel-derivation`, `#v01c-kernel-laws`, `#v01c-kernel-effects`, `#v01c-kernel-births`, `#v01c-kernel-authority`, `#v01c-kernel-links`, `#v01c-move-record`, `#v01c-units-steps`, `#v01c-views`, `#v01c-several-roots`, `#v01c-issuer`.
- `design/stream/relations-and-matrix.md#coordinate`, `#count`, `#meaning`, `#earn`, `#can-all-128-be-inhabited`, `#can-the-stored-bits-recover-the-context`, `#what-happens-across-row-boundaries`, `#how-do-pairs-account-relations-map`; `design/stream/unfolding-kernel.md#supplied`, `#containment`, `#transition`, `#finite-closure`, `#lifecycle`; `design/stream/authority-and-packs.md#traced-authority`; `design/stream/verbs-and-phases.md#phase-claim`, `#profile`, `#do-64-verbs-cover-enough-domains`.
- `design/registers/stream-init-ledger.ods`: `128 coordinates` (c=0–127), `Bit weights explained` (rows 2–8), `Move algebra` (c=0 row 2; c=16 row 18; summary rows 131–134), `Monoid boundary` (rows 2–9), `Core contracts` (C02–C10), `Questions and evidence` (Q05–Q24), `Verb candidates` (keyed by c; candidate only), `Stems` (rows 2–17), and `Self-other pairs` (P000–P119).
- `docs/creation/review/19-generative-world-model-and-matrix.md` sections 1–11; `docs/creation/review/20-geometry-of-reasoning-and-stream.md`; `docs/creation/review/21-stream-as-harness-and-inference-layer.md`; and this lab's `probe.py`, `compare_clingo.py`, `views.md`, and `stage_entry.py`.

All candidate pattern mappings and the layered account in this note are **proposed by Codex, 2026-12-09**. No specification, decision register, design state, or workbook has been changed.
