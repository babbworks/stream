# Stream research: shared working model

Owner affirmed the working approach on 2026-12-10: conduct patient layered research on Stream's unfolding and organizational origins, record claims and evidence across connected indexes, use Lean and executable probes to improve the draft, and prepare coherent future spec iterations. This is authorization for the workflow, not adoption of any technical hypothesis, new kernel rule, version or lab outcome. Source for decisions remains `spec/decisions/`; the version register controls spec status.

## Focus and fundamental question

Working hypothesis H-ORG-01 (owner, 2026-12-10): relationships emerging from sole proprietorship and partnership may be sufficient, through composition and unfolding, to construct the relationships in more complex organizations. This is an open hypothesis, not a proven universality theorem. 'Sufficient' needs an explicit target vocabulary, semantics-preserving construction, assumptions about time and identity, and an examination of counterexamples. Test necessity and sufficiency separately. A parent-created undertaking, federated bodies, machines and agent-assisted work are challenge cases, not reasons to hurry past the starting forms.

Return frequently to paired questions: How does an undertaking come into being from these starting conditions, and how do its relationships and actions unfold? Can existing Stream actually express and enforce the desired consequence, and what does the attempt reveal about the foundation? What has been supplied, assumed, derived, observed, decided, or left unknown? What would contradict this interpretation?

## Layers and deliberate transitions

Layers organize claims, not a one-way hierarchy of worth. An investigation can remain at one layer for multiple sessions, revisit a lower layer, or split into branches; progress never requires an invented conclusion. Each inquiry records its current layer, alternatives and exact dependencies; cross-links allow branches to diverge and rejoin.

| Layer | Question | Evidence and outputs |
| --- | --- | --- |
| L0: starting distinctions | What is being distinguished, and what is supplied versus emergent? | Definitions, alternatives, examples and counterexamples; no automatic kernel claim. |
| L1: unfolding mathematics | What follows from stated marks, axes, relations and moves? | Lean theorem or counterexample, assumptions, finite domain, native_decide trust. |
| L2: record and transition contracts | How do identities, facts, authority, time and effects work in a specific version? | Clause-level rules, constructive examples, refusals, state invariants. |
| L3: compositions | What do several actions, actors and records accomplish together? | Precisely scoped traces, alternative sequences, modeled transitions and Lean obligations. |
| L4: organizational meanings | What arrangements are formed by those compositions, and whose decision or control do they represent? | Named scenario, competing interpretations, scope and authority; not a legal assertion. |
| L5: operational world | What can people, systems or organizations actually do under the declared rules and interfaces? | Reader/implementation behavior, external effects and recovery, partial visibility; governed deployments only when implemented. |
| L6: synthesis and version | Which findings warrant decisions or a spec iteration? | Evidence-linked proposals, compatibility, owner decision, vectors and proof gaps. |

Layer transition gate: identify the source layer and destination, exact prior claims and assumptions, intended added meaning or operation, evidence that supports the bridge, failure cases and independent unresolved questions. If a bridge is not justified, record it as proposed and keep investigating locally. Mathematical reachability does not by itself establish stateful authority; kernel acceptance does not automatically establish a valid organization; a recorded decision does not necessarily enforce it; a proof does not itself ratify a rule. A discrepancy can travel back down as a new question without deleting previous work.

## A deliberate investigation cycle

1. Name the recurring questions, current layer, scenario ID, baseline and desired contrast. Do not collapse sole-proprietor or partnership options into a selected profile.
2. Identify what is supplied, uncertain and intended; name actors, perspectives, events, relationships, timing, boundaries and authority only as needed. Keep epistemic uncertainty and alternatives visible.
3. Make minimal examples, contrast one change at a time, draw consequences before encoding, and let unresolved distinctions remain unresolved. Preserve reflection, counterexamples and source references as lab notes.
4. Map candidates to current spec and implementations; state exact expected accept/refuse/state behavior and how it would be judged. Run executable traces, including negative and sequencing cases.
5. State the smallest Lean proposition with explicit model assumptions. Record proof, bounded check, counterexample or unproved conjecture. Validate correspondence with source rules separately from passing Lean.
6. Capture results with stable qualified identifiers, evidence and limitations. Connect findings to more than one branch when applicable; never infer an automatic semantic or ownership relationship from a shared label.
7. Only move results upward after the transition gate; compare variants and world families. Route proposed changes to the spec promotion queue, and keep owner decisions separate.

## Outside comparisons: two postures

Imported mathematical, scientific or philosophical material is assessed
through the Outside Comparisons Register in `design/outside-comparisons/`
(source, observation and suggested-work tables, comparison documents and
template). The owner affirmed two postures for this work on 2026-12-12.
The register is research guidance, never normative; this section records
the working method, not adoption of any imported idea, hypothesis or
proposed change.

**Posture A — compare as-is** is the default. The imported idea is assessed
against the spec and fundamentals as they stand, at a named layer, against
a master-overview baseline pinned to a commit. Observations are tagged
confirmed resonance, open question, amusing only, or divergence/break.
Resonance is resonance as language or structure, not a Stream result,
unless the evidence on the row says otherwise. Most comparisons, and most
probes they suggest, stay in this posture: they settle something about the
current system without proposing to change it. In layer terms, Posture A
works within a layer and uses the transition gate only when carrying a
result upward.

**Posture B — revisionary** records that the spec and its fundamentals are
open to minor or major adjustment in order to gradually give shape to a
more powerful universal system of logging activities. An imported idea may
therefore propose a design-change candidate — a new view, a new derived
quantity, a changed identity or duplicate rule, a new primitive — rather
than only being measured against what exists. In layer terms, a revisionary
candidate is a proposed transition toward L6 synthesis, and it passes the
same layer transition gate as any other upward move, stated explicitly:

- the fundamental touched, and the intended added meaning or operation;
- invariants preserved and invariants broken, named (for example replay
  determinism, append-only log, view discipline, kernel acceptance rules).
  Breaking an invariant is allowed only as a stated, decided break, never
  as a side effect of an analogy;
- the layer the change lives at. A Reader-view addition is not a kernel
  change and must not be smuggled in as one, or vice versa;
- minor-vs-major classification, or unknown until assessed. Unknown blocks
  disposition, not registration;
- reversibility: how the change could be undone or set aside, with
  alternatives preserved as in the Decisions log;
- the settling test: the probe, vector, lab or scenario that would show
  whether the candidate helps, stated before adoption;
- failure cases and independent unresolved questions, as at any gate.

A revisionary candidate is a proposal, never a disposition. It is recorded
in the register with `posture = revisionary_candidate` and the fields
above, and it changes nothing by being recorded. Disposition is the
owner's, through the spec-register Backlog or the Decisions log, exactly as
step 7 of the investigation cycle routes proposed changes to the spec
promotion queue. Suggested work arising from either posture defaults to
parked in the register — recorded, not scheduled, not lost — and is queued
only when the owner queues it.

Philosophical, historical and other layered conceptual material follows
the guidance adopted by the owner on 2026-12-12 (EXT-WORK-036):
source-layer claim typing, term glossary with translation variance,
structural-vs-verbal analogy discipline, settling tests stated in Stream
terms, and copyright/OCR handling. Concise protocol form is in the
Outside comparisons section of `AGENTS.md`; full text is
`design/outside-comparisons/comparisons/philosophical-ingestion-guidance-draft.md`
(filename retained from its draft stage). It supplements the two
postures; it does not replace them, and it adopts no imported idea.

## Records and ownership

- Organization workbook: research questions, choices, seeds, scenario IDs, interpretation and organizational findings. Its ODS is the master; XLSX is its counterpart. Its question and finding labels were renamed on 2026-12-12 to resolve d-088 short-id collisions with `stream-init-ledger`: `Q01`–`Q14` → `OU-Q01`–`OU-Q14`, `F01`–`F21` → `OU-F01`–`OU-F21`, choice IDs likewise (`Q01-O01` → `OU-Q01-O01`); SEED, SRC and TR- labels are unchanged, as are `stream-init-ledger` IDs. The crosswalk uses `org:<ID>` as a human shorthand (for example `org:OU-Q01`); the concordance identity is the full workbook-and-sheet-qualified ID, such as `stream-organization-unfolding:questions:OU-Q01`. The shorthand is not an alternative global identifier.
- Test-results workbook: runs, claims, criteria and evidence; its ODS is the master. The crosswalk uses `test:TR07`, `test:CL04` and `test:CR-A2` as shorthand; `org:TR-07` is a different trace. Criteria use full workbook-and-sheet qualification in the concordance, for example `stream-test-results:criteria-tree:CR-A2`.
- Scenario IDs `SC-*` name a scenario across workbooks, not a verdict, legal type, or chosen default. The Scenarios sheet is the primary index. `Scenario links` is a manually maintained many-to-many crosswalk; use exact source references and evidence types.
- Qualified-only concordance support for organization rows and the criteria tree is being integrated on the organization lane. Until that code lands in a checkout, use the crosswalk checker and the workbook/sheet/row locations; do not assume its older concordance can resolve these identities.
- Init ledger and current spec/decision register retain their own meanings. Generated concordance is rebuilt by its tooling rather than hand-edited. The Backlog in the spec register is the one action backlog; do not create competing task systems.
- Outside Comparisons Register (`design/outside-comparisons/`): imported
  sources, tagged observations and deduplicated suggested work, with the
  comparison documents behind them. CSV tables are the source of truth;
  ids (`EXT-SRC-NNN`, `EXT-OBS-NNN`, `EXT-WORK-NNN`) are stable and never
  reused, cited bare, not as marked elements. It is distinct from
  `stream-research-register`, which holds outside sources, lineage and
  adoption status: the comparisons register cross-references sources and
  holds what comparisons observed and suggested. Neither register adopts
  anything; adoption remains an owner decision recorded in the Decisions
  log. The Backlog remains the one action backlog; parked register rows are
  not tasks.
- A research worktree writes proposals, code, trace logs and evidence to its lab. A single integration owner serializes ODS/XLSX edits to shared workbooks against the newest accepted state; other contributors submit ID-addressed row proposals, never merge binary workbooks line by line. Before replacing a workbook, compare hashes and preserve the existing working state. Verify both formats, formulas and links. Unmerged local lab links are explicitly identified until integrated.

## Parallel team and branch practice

`main` is the reviewed shared baseline. Two durable research lanes are local references initialized at that baseline: `research/stream-logic-verification` and `research/stream-organization-unfolding`. They are integration branches for related work, not separate sources of spec truth, published versions, or exclusive silos. Both should be kept close to main through reviewed synchronization. Each discrete task or lab uses its own worktree under `~/work/`; shared findings return to the appropriate lane and then main by review, with common baselines or dependencies made explicit. Avoid using a long-lived branch as a private replacement for the central record; do not assert a branch contains unmerged work until it actually does.

Use a short-lived integration task/worktree to join cross-lane changes. Share evidence through exact IDs and reviewed files, not binary workbooks edited independently. If multiple people need a workbook, one designated integrator serializes changes; teams can concurrently author structured proposals elsewhere. Once the integration lands, refresh or reconcile both lanes against main. Resolve semantics before merging incompatible assumptions. Retain audit history and do not discard local uncommitted work; no branch, worktree or remote ref is deleted on age alone. Check ahead/behind, local modifications, working copies, upstream and prior PRs before any proposed cleanup.

## Near-term work and milestones

1. Reconcile the isolated Lean lab and main-checkout workbook evidence with the existing organization lab while preserving their current source files. Record exact worktree and base/commit until integrated; never claim a link resolves on main before it does.
2. Establish stable sole-proprietorship and partnership scenarios; connect existing seeds, findings, claims, test runs and open questions. A scenario may have many traces and competing interpretations.
3. Work slowly from initial distinctions and first transitions. Develop sole and partnership in parallel, including the crossing points. Test one layer repeatedly before promoting consequences to another. Parent-child origin is an explicit later challenge, not a claimed immediate construction.
4. Form a minimal constructive proposition for H-ORG-01; seek a serious counterexample (e.g. new member, layered authority, unrelated parent, independent log, machine) while preserving alternative interpretations.
5. Compare executable and Lean evidence, then produce an owner-reviewable proposal. When an agreed coherent change affects reader conformance, prepare a future v0.1d under `spec/versions/README.md`; no new version or changed status without the owner's decision.
