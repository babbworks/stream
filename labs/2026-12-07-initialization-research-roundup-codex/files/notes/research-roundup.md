# STREAM initialization and unfolding-math research roundup

**Snapshot:** 7 December 2026  
**Research status:** open; no canonical design or owner policy promoted  
**Source snapshot:** `2026-12-06-initialization-context-and-readiness-probe-codex`, copied in full into this lab's change set

## Executive account

This round continued the multi-day initialization and unfolding-math research from the 4–6 December handoff. It did not produce a finished STREAM specification. Its main result is a source-linked, audit-trailed map of what the existing proposals and probes establish, what depends on extra assumptions, and which contracts still block a broad, executable kernel.

The research moved along four connected fronts:

1. **Bootstrap and first-entry readiness:** Genesis identity and authority, first-kind construction, initial balance, first TO, first claim, accepted/refused submissions, and their dependency order were kept distinct. Several conditional paths were traced; none was chosen as owner policy or made canonical.
2. **Operator coverage and meaning:** the 64 relation × direction × modality × phase cells, the 128 coordinate positions, per-fact context, and the `IN`/`IS`/`MAY`/`TO` laws were audited separately. Arithmetic address coverage was repeatedly distinguished from typed semantic witnesses.
3. **Unfolding mathematics:** the recovered 1–13 derivation order was separated from proof of necessity. Exhaustive finite searches found that the current candidate equations do not force the proposed distinctions. A typed product-state architecture was made concrete enough to expose missing sorts, deltas, and order dependencies, but remains a research hypothesis.
4. **Evidence and conformance:** application narratives were decomposed into events, forecasts, outcomes and evidence; fact identity and cross-fact links were separated; archived Reader A/B work was scoped as a bounded architecture comparison. A per-prefix evidence plan now states what Stage D conformance would actually require.

The core unresolved dependency is still the same: no single selected contract yet ties together the canonical Entry/Fact representation, typed operator cells, identity/addressing, context and role derivation, bootstrap authority and quantity, evidence/link semantics, durable refusals, and deterministic prefix replay.

## Lineage and earlier work

This snapshot depends on, and is intended to be read with, the preceding labs:

- [4 December — Initialization logic and ledger](../../../../labs/2026-12-04-initialization-logic-and-ledger-codex/README.md): early seed/first-entry alternatives, ledger and research register.
- [5 December — Initialization synthesis and session robotics](../../../../labs/2026-12-05-initialization-synthesis-and-session-robotics-codex/README.md): synthesis white papers, initialization handoff and active mathematical/contextual frontier. Begin with its [HANDOFF](../../../../labs/2026-12-05-initialization-synthesis-and-session-robotics-codex/HANDOFF.md) and [initialization white paper](../../../../labs/2026-12-05-initialization-synthesis-and-session-robotics-codex/notes/STREAM-initialization-white-paper.md).
- [6 December — Context and readiness probe](../../../../labs/2026-12-06-initialization-context-and-readiness-probe-codex/README.md): the original worktree snapshot from which this roundup's working files were copied.
- [2 December — F3/F4 probe](../../../../labs/2026-12-02-f3-f4-probe-muse/README.md): earlier authority-clock and acknowledgement evidence.
- [29 November — Unfolding-kernel Muse lab](../../../../labs/2026-11-29-unfolding-kernel-muse/README.md): early reader, derivation, seed and operator evidence, including the Reader A/B comparison audited here.

Key standing source documents in the repository include Review 08 ([relations as operators](../../../../docs/creation/review/08-relations-as-operators-first-formal-attempt.md)), Plan 12 ([codeable unfolding-kernel plan](../../../../docs/creation/review/12-codeable-unfolding-kernel-plan.md)), Review 19 ([generative world model and matrix](../../../../docs/creation/review/19-generative-world-model-and-matrix.md)), and the [seed workbook](../../../../docs/creation/process/seed-workbook.md). Version-specific behavior is checked against the [v0.1b draft](../../../../spec/versions/v0.1b.md) and its reader; it is not silently treated as Plan 12 semantics.

## What the work examined

### 1. Context, roles and source corpus

The context probes distinguish stored coordinates `(R,D,M,phase)` from candidate derived context `(F,S,O)` and distinguish field presence from a semantically complete typed signature. A working per-act O-relevant-principal function has owner-accepted working status, but that status is not spec adoption or proof that the self/other split earns its bit everywhere. Its archived probe covers 64 construction combinations but only 16/64 base `(F,S,M,R,D)` coordinate pairs; 48 lack a candidate witness.

The legacy corpus work treats 75 source entries and 401 emitted attached facts as different denominators. It audits role provenance, fact expansion, JSON/object-key sensitivity, and source-locator stability. Object-key reversal changes legacy attached-fact emission order in 73/75 entries even though the multiset is preserved. Sorting structural keys is stable on that corpus, but does not prove that fact order is semantically irrelevant or that equal occurrences have stable identities.

**What this establishes:** bounded facts about the checked-in encoder/corpus and the limits of the current context and role derivations.  
**What it does not establish:** a canonical per-fact AST, a total context function, complete signatures for every relation, or all 128 meaningful typed positions.

### 2. Genesis, initial quantity and first claim

The initialization work separates several milestones that earlier narratives tended to combine: seed/reader activation, working-log Genesis, first kind identity, first quantity, first accounting TO, first attributed claim, first grant, and first protected action. It compares prefix dependency graphs and preserves the Kind/Unit sort mismatch and conservation-based need for a stated source for any nonzero initial balance.

A G4/K-PROP1 trace shows one *conditional* Genesis-to-first-claim path under added root mapping, bootstrap authority, allowlist and admissibility rules. It does not establish owner intent, authenticated root cryptography, a first-TO route, or a canonical transcript. A later audit checks this trace against the new fact-identity and link contracts: its “stable IDs” are symbolic, profile authorization is not a typed addressed dependency, and refusal/retry outcomes are not durable canonical records. Caller authentication is also kept distinct from evidence for the truth of a claim.

**What this establishes:** dependency forks, explicit assumptions and a falsifiable conditional path.  
**What it does not establish:** the first-kind rule, root-to-steward mapping, initial balance source, first-TO route, no-MAY claim policy, or first-input readiness.

### 3. Relation operators, phase and cell coverage

The candidate operator grid has 64 relation/direction/modality/phase cells; 128 positions arise only when the contextual axes are included. Existing instant defaults and historical cell occupancy do not supply complete typed signatures, guards, effects, refusals, evidence rules or independent result oracles. Forty-eight non-instant cells remain open. The temporal `IN` and ACT work separates topology membership from temporal occurrences and corrects a hypothetical nested-interval reading against the archived v0.1b reader lifecycle. The v0.1b ACT-end decision remains scoped to that draft; it does not settle Plan 12's independently written IN direction convention.

TO research distinguishes a strict paired conserved transfer from a broader transition evaluator. The latter is a current research recommendation for preserving transition machinery without weakening the specific Books conservation law; no owner choice or application-operation mapping was made. Named SEND/QUERY/DRAW/PAY/INVOICE/QUOTE examples were decomposed rather than counted as typed witnesses.

**What this establishes:** where historical occupancy and bounded probes exist, which semantics conflict, and why the full cell table needs explicit contracts.  
**What it does not establish:** a total evaluator, all-phase semantics, complete temporal policy, or closure of the 64/128 breadth claim.

### 4. Unfolding derivation and finite mathematical results

The source-attributed 1–13 sequence and owner-confirmed macro order are separated from proof that each step is necessary. The graph has 20 nodes, 20 attributed edges, 13 fork options and two structural paths; semantic duplicate/inaccessible leaves remain unassessed. A malformed step-9 CSV row was repaired and the graph regenerated without changing its interpretation or proof grade.

A complete finite search over 192 algebras on a two-element carrier (under explicit choices of marker, involution, idempotent and unconstrained binary operation) found one or two outputs for the eight candidate terms in every model. Every pair can be either identified or separated in allowed models. Thus the two stated equations do not force the candidate meanings within that model class; this neither refutes a richer intended algebra nor supplies one.

A product-cross analysis showed that eight labels cannot be represented as eight values in a four-element product carrier. Under one added before/after transition interpretation, only 3 of 30 enumerated cases produce eight distinct transition pairs; the result depends on distinct base products and a fixed-point-free lift. That interpretation is a discriminator, not a selected meaning of “positive” or “crossed.”

The algebra review separates (a) term/derivation rules, (b) typed state operators, and (c) coordinate dispatch. Review 08's Boolean forms do not themselves supply identity, property history, authority, units or conserved quantities. A typed product state with separate Structure, Register, Capabilities, Books, Planning, EvidenceLinks and outcome-journal components is now a concrete research scaffold. Its cross-projection laws remain unproved. A conditional grant-before-transfer example makes prefix order sensitivity explicit, but its guard is an assumption.

**What this establishes:** finite countermodels to unqualified “forced by the equations” claims and a clearer list of typed proof obligations.  
**What it does not establish:** the intended carrier/equality, full derivation tree, unique meanings for all positions, or a common algebra theorem.

### 5. Fact identity, evidence, links and application narratives

Fourteen atoms across SEND, QUERY, INVOICE, QUOTE, PAY and DRAW separate dispatch, expectation, observed outcome, asserted obligation and settlement. A comparison of evidence-association alternatives provisionally favors per-fact evidence references with explicit deterministic bundle expansion. Fact-list order, positional address and logical occurrence identity are separately analyzed; explicit ordered `facts[]` is a research-favored core candidate, while rewrite-stable child IDs remain an optional unresolved extension.

A twelve-family cross-fact taxonomy separates evidence support, continuation/reporting, authorization, derivation, observation, fulfillment and causal assertion. v0.1b's concrete `records`, `actuates`, `anticipates`, `realises`, `under` and `acknowledges` guards remain version-scoped and do not define Plan 12 links.

**What this establishes:** the semantic jobs a link/evidence contract must distinguish before narratives can count as multi-fact witnesses.  
**What it does not establish:** a selected Fact schema, link vocabulary, source-trust policy, or evidence sufficiency rule.

### 6. Readers and end-to-end conformance

The archived Reader A/B package is graded as a bounded architecture comparison, not independent conformance to one frozen Plan 12 profile. It covers a Note 16b transcript, a small forest fixture, selected refusals and a harness-seeded Books transfer. A/B intentionally diverge on branching delegation: A admits a second delegator and move; B refuses because of its single-parent forest representation. Both lack canonical bytes and durable storage.

The Stage D evidence plan now enumerates eleven families and requires per-prefix canonical inputs, exact addresses, deltas, projections, durable outcome/retry state, and incremental/full replay parity. It recommends retaining a general semantic reference and admitting specialized traversals only where equivalence is shown over an explicit restricted envelope. No tests or readers were run in the 7 December audit.

## Audit trail and working files

The copied working files contain the experiment modules, generated tables, source crosswalks, and detailed audit notes from the 6 December round. The main audit log has numbered entries A-001 through A-125; read it alongside the summarized `README.md` and the focused notes below.

Start with:

- `notes/strong_spec_resolution_paths.md` — dependency-aware routes and owner choices still required.
- `notes/initialization_breadth_gate_audit.md` — A–H/BKL status map.
- `notes/operator_algebra_contract_audit.md` and `notes/operator_product_state_candidate.md` — Stage B math.
- `notes/finite_model_sensitivity.md` and `notes/crossed_act_transition_discriminator.md` — exhaustive conditional results.
- `notes/first_post_genesis_readiness_contract.md`, `notes/initialization_dependency_graph.md`, and `notes/genesis_initial_quantity_dependency_analysis.md` — bootstrap forks.
- `notes/narrative_fact_decomposition.md`, `notes/evidence_association_contract_options.md`, `notes/fact_identity_and_address_contract.md`, and `notes/cross_fact_link_contracts.md` — per-fact identity and provenance.
- `notes/stage_d_reader_evidence_scope.md` and `notes/stage_d_conformance_evidence_plan.md` — reader scope and conformance requirements.
- `experiments/context_probe/` — complete copied working fixtures, programs, ledgers and generated tables.

## Status and next work

All work remains open research. Stage A is partial; Stage B is partial; Stage C and D remain partial; Stage E/F are open; later gates depend on prior semantic closure. R01–R11 and BKL-01–06 remain partial/open. The lab is not a ratified specification, executable replacement kernel, or proof of the full capability claim.

The next high-value work is to resolve the semantic prerequisites in dependency order: type/equality and ordered Fact identity; complete operator-cell contracts; the root/first-kind/initial-quantity/first-TO profile; authority and evidence/link rules; durable accepted/refused state; then two separately implemented readers for one frozen profile, compared after every prefix. Preserve unsupported cells rather than filling them with labels.

No canonical design files were changed and no owner decision was inferred by this roundup.
