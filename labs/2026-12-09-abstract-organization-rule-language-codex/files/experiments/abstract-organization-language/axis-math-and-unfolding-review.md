# Axis meanings, move algebra, and organization unfolding

**Status:** Proposed research analysis. No STREAM decision, version change, or owner approval.
**Prepared by:** Codex, 2026-12-09.
**Question:** What does the older F/S/M/O interpretation offer that v0.1c's operational contracts do not, what does the transition gain or lose, and what organizational structure can actually be generated from the finite algebra?

## 1. Keep three questions separate

There are three objects that share the same coordinate arithmetic but do different work:

1. **Address space:** the formula assigns an address to each setting of seven binary fields. This establishes a finite set of 128 coordinates, not a universal action ontology.
2. **Kernel contract:** v0.1c defines how encoded fields and linked records are validated and folded. Its bit meanings are operational checks.
3. **Interpretive or generative profile:** a profile can read records as roles, tasks, evidence, dependencies, proposals, decisions, etc., and can derive arrangements. Its rules are additional semantics.

A proof about one layer does not automatically prove a claim at another. In particular, a finite monoid over addresses does not by itself derive an organizational taxonomy.

## 2. What the older axis model gives—and costs

The older candidate reading asks four broad questions:

- **F: frame/world.** Is the record about the act of representing, or about the represented work/world?
- **S: sign/substance.** Is the item a sign or account of something, or the substance/work/resource itself?
- **M: fact/possible.** Is this actual, or a possibility/proposal?
- **O: self/other.** Is the relation from the focal party's perspective, or another party's?

Together with relation family R and direction D, these are potentially powerful *analytic contrasts*. They invite paired examples where one coordinate changes and a stated consequence must follow. The recovered Assemble work explored this with frame/world links, sign/substance earning, fact/possible projection, and a six-axis earning audit. Its useful result is a test method: each axis must earn its place through a source-grounded contrast and an observable rule or consequence.

The older model's main strength is breadth. It can ask whether an entry is an account of work or work itself, whether a commitment is possible or actual, and whose perspective defines a relation. Those questions can help decompose a human-described action into separate records. For example, “approve and pay an invoice” may involve a reported invoice, a review claim, a permission or decision, and one or more quantity transfers. A single natural-language action label need not map to one STREAM fact.

Its main cost is underdetermination. These are plausible semantic axes, not consequences of binary arithmetic. “Frame,” “sign,” “possible,” and “self” require a focal subject, evidence convention, and typed interpretation. One event can mix frame and world, sign and substance, and actual and possible across its component facts. The older model needs signatures, rules, evidence requirements, and a policy for ambiguity before the 128 cells can function as reliable universal operations. It risks confusing a broad analytic question with a kernel-enforced distinction.

## 3. What v0.1c gains—and what it leaves behind

v0.1c gives several fields executable local contracts:

- F is derived from source presence (reported versus enacted).
- S is derived from the subject kind's resource class.
- O is derived by comparing actor and owner.
- M is stored pending status, subject to continuation and settlement rules.
- R and D select relation and orientation under the kernel's relation rules.

This changes the design from “four broad meanings to interpret” toward “fields which can be checked against records and state.” That is a real improvement for deterministic validation, whole-state replay, resource guards, authority, and interoperability. The resource-class distinction gives a concrete place to enforce non-negative holdings; actor/owner comparison makes a perspective distinction computable; pending state supports reservations and settlement; source presence separates reported from enacted records.

It does **not** establish that the older questions were false or unimportant. It means they are not the v0.1c kernel meanings of those bits. v0.1c does not, by those four bits alone, preserve a general frame/world contrast, sign/substance contrast, epistemic possibility, or focal self/other relation. Some of these ideas can be represented by explicit types, properties, links, identities, and profile rules, but those representations are more explicit and may require more records and a declared profile. No silent migration from old meanings to current meanings is valid.

The trade is therefore not “old model wrong, new model right.” It is **semantic range versus operational commitment**. The old meanings suggest a broad meta-language for examining actions. v0.1c makes selected distinctions checkable but narrows their meaning. The kernel improves local enforceability; it does not complete universal semantics, prove organization-design universals, or implement general inference.

This is particularly relevant to the intended role of STREAM verbs. A STREAM relation or typed operation can be a meta-expression with an explicit record contract, not a natural-language synonym for a person's action. A real action may unfold into multiple records and profile conclusions. The layer that labels or generates those records must expose decomposition and provenance rather than claim one-to-one lexical equivalence.

## 4. The remembered `2R` expansion

The v0.1c formula is:

`c = 64F + 32S + 16M + 8O + 2R + D`

R is a two-bit value in `{0,1,2,3}`. The term `2R` is not two independently selected copies of R. It is the positional contribution of a two-bit field. If written as explicit bits, let `R = 2R_hi + R_lo`, with each sub-bit in `{0,1}`. Then:

`c = 64F + 32S + 16M + 8O + 4R_hi + 2R_lo + D`

This is a decomposition of the same four-valued relation selector into its binary digits; it does not create a fifth relation or a new dimension. The current relation mapping assigns the four codes to `in`, `is`, `may`, and `to`. The exact binary code ordering belongs to the spec/table and must be read there, rather than inferred from the English relation names.

## 5. What 128, 512, 768, and 3,072 count

### 128 coordinates

There are seven independently encoded bits: `2^7 = 128` addresses `c ∈ [0,127]`. This is the coordinate space, not proof of 128 distinct meanings or 128 valid kernel actions.

### 512 address/phase slots

The entry phase has four values, so the raw product is `128 × 4 = 512` coordinate/phase slots. Some combinations have phase-specific constraints, such as an end citing a begin. Thus 512 is a type-address space before all kernel guards, not 512 equally available actions.

### 8 transformations, 768 distinct ordered cell pairs

The three generator maps are:

- `μ(c) = c xor 1`: toggle D.
- `ν(c) = c xor 8`: toggle O.
- `σ(c) = c and not 16`: clear M.

Every map preserves F, S, and R. μ and ν are commuting involutions (`μ² = ν² = identity`); σ is idempotent (`σ² = σ`) and commutes with both. As a transformation monoid this is isomorphic to `C2 × C2 × E2`, where `E2` is the two-element identity/clear monoid. There are eight distinct maps.

There are 128×8 map applications, but not 1,024 distinct source/destination pairs. For the 64 cells with M=0, σ does nothing, so each has four distinct destinations. For the 64 cells with M=1, the eight combinations yield eight distinct destinations. Therefore:

`64×4 + 64×8 = 768`

Equivalently, from the 1,024 map applications, subtract 64×4 duplicates caused by σ acting as identity on M=0: `1,024 − 256 = 768`.

These are directed reachability pairs `(c, c')` under the generated maps. They are not 768 independent verbs, arbitrary permutations, or a proof that all such state changes are authorized. The kernel separately applies entry, citation, authority, and state guards. In particular, the mathematical σ map fixes an M=0 coordinate, while attempting a runtime σ move on an already committed item may still be refused. “Map identity” and “a logged continuation record” are different notions.

### The shape of the graph

Fix F, S, and R. The remaining coordinates are the eight combinations of M, O, and D. Within either M layer, μ and ν make a four-cell square: both axes can be toggled and reversed. σ maps each cell in the M=1 square to the corresponding O/D cell in the M=0 square. It never maps back.

There are 16 such fixed `(F,S,R)` stems. Each has a two-layer shape:

`M=1 four-cycle --σ--> M=0 four-cycle`

The whole directed graph has cycles from μ and ν, so it is not a partial order and not a lattice in the ordinary order-theoretic sense. If we quotient away the reversible μ/ν coordinates, each stem reduces to a two-node chain `pending → settled`. This quotient is a useful small ordered structure, but it intentionally forgets which O/D orientation was present. Any richer organizational lattice must say what its order means and what equivalences it quotients.

A phase-preserving raw product would yield `4×768 = 3,072` phase-tagged source/destination slots. This is a mathematical product only; phase-specific citation and continuation guards reduce actual valid logged continuations.

## 6. What the algebra can generate for organization design

The math yields a disciplined local transition grammar:

1. Keep a relation family fixed while changing direction, actor/owner perspective, or pending status according to μ, ν, and σ.
2. Preserve F/S/R under these moves.
3. Require a new typed record or explicit higher-level operation to change relation family, source mode, or resource class.
4. Attach authority, evidence, identity, units, and profile rules to any organization-level interpretation.

This can help prevent a generator from treating every nearby cell as a free conversion. It offers a controlled way to enumerate neighboring record states and ask what invariant a transition preserves. It does not generate roots, roles, votes, tasks, capacities, or dependencies from the monoid. Those structures need initial conditions plus declared composition rules.

## 7. Organization starting primitives to compare

Do not select a representative organization pattern set yet. First compare the *starting conditions* that make any unfolding possible. These are proposed comparison cases, not adopted STREAM forms.

| Seed case | Initial condition | What may unfold | What must be specified or tested |
|---|---|---|---|
| Single root | One principal starts as a root. | All initial authority derives from one source; later delegation can branch. | Succession, accountability, root retirement, and whether root action needs evidence or peer review. |
| Several independent roots | Multiple principals each have the full root permission set under current v0.1c d-091. | Parallel authority; any root may make kernel-permitted declarations. | Whether agreement is ever required; d-091 is not a quorum or threshold model. |
| One collective principal | A board/partnership/cooperative is represented as an acting principal, with people and roles separately related to it. | The collective can be the owner or actor in records; member structure remains inspectable. | How members authorize the collective identity to act; membership alone does not define voting or quorum. |
| Role-composed authority | Authority is attached to roles or scopes, then people occupy roles. | Delegable or replaceable functions without hardcoding a person into every permission. | Whether role is `in`, `is`, or a profile concept; how assignment, qualification, and grant authority interact. |
| Threshold or weighted decision | Votes/weights and a threshold are explicit inputs to a rule profile. | A derived decision can require k-of-n, weighted support, veto, or staged approval. | Completeness, vote eligibility, abstention, revocation, ties, changes to electorate, and proof of threshold. Not native to d-091. |
| Rotating or federated authority | Multiple scoped roots or temporary authorities with validity windows and links. | Local governance, rotation, delegation, and cross-boundary authority. | Root/genesis assumptions, expiry and clock behavior, conflict policy, and how scopes relate. |

Assembly/Genero provides useful source-grounded cases for these questions: membership lifecycle, dispatch authority, stage/promotion compositions, pack activation, and publish acknowledgement. It demonstrates that one organizational workflow decomposes into multiple state and authority transitions. Its recovered notes and traces are research artifacts, not accepted STREAM semantics. Use them as a challenge set for seed cases and transition rules, not as evidence that a particular architecture is universal.

## 8. Suggested linked research workbook

Keep `design/registers/stream-init-ledger.ods` as the source of truth for its existing 128 coordinates, move algebra, monoid boundary, bit weights, stems, pair candidates, and verb candidates. It already contains much of the raw algebra. Do not make a second hand-maintained copy of those values.

Propose one additional master workbook, for example `stream-organization-unfolding.ods`, with `.xlsx` generated from the ODS master. Its purpose would be to join math, operational contracts, organization seeds, and evidence by stable references:

1. **Sources & standing:** source path/ID/version, exact row or element ID, evidence class (decision, test, proposal, historical research), and status. This prevents recovered candidates being read as decisions.
2. **Address/phase projection:** 512 generated rows keyed by `c, phase`; link to existing coordinate row; old interpretation, v0.1c operational interpretation, phase guard, whether meaning is demonstrated/open/unmapped. Generated columns should be formulas or script output, not manually curated duplicates.
3. **Move edges:** exactly 768 unique `(from_c,to_c)` rows generated from the eight maps; record which maps produce the edge, phase-preserving extension if useful, invariants, abstract identity versus logged-move status, and runtime guard/evidence reference.
4. **Seed cases:** single root, multi-root, collective principal, role composition, threshold governance, rotating/federated authority. Record assumptions, initial identities/facts/grants, profile, and what the kernel itself enforces.
5. **Unfolding traces:** ordered records generated from a seed, with record IDs, c/phase, actor, owner, relation, unit/quantity, links, kernel verdict, profile result, and Reader explanation. Allow one conceptual organizational action to produce multiple records.
6. **Composition challenge set:** exact Assemble/Genero source version and row/test IDs, candidate mapping, required evidence/authority, observed result, counterexample, and status. Preserve recovered provenance.
7. **Open questions and evidence:** link to decision IDs, design element IDs, existing workbook row IDs, vectors, and tests; append observations rather than overwriting earlier attempts.

Then link this workbook to the existing `stream-spec-register`, `stream-accounting-pairs`, `stream-research-register`, and `stream-init-ledger` using stable qualified IDs. The source sheets remain authoritative; the unfolding workbook is an analysis and generated crosswalk, not a replacement for those registers. Start with a small slice that covers all 16 stems and every algebraic move edge, then add semantic cases only as questions demand; this is coverage of the algebra, not a premature representative organization catalog.

## 9. Proposed next sequence

1. Confirm the source/version inventory for the older matrix and current kernel meanings, with explicit links to the exact design elements and relevant lab evidence.
2. Generate and inspect the 128 coordinate and 512 phase projections from the current source of truth; label raw address combinations separately from kernel-admissible entries.
3. Generate the 768 unique directed move pairs, verify the count independently, and classify abstract map images versus actual runtime move records and their guards.
4. Draw the 16 fixed `(F,S,R)` subgraphs and the reversible-axis quotient. Ask what order/lattice property is intended before calling the result a lattice.
5. Instantiate the seed cases above with minimal typed facts. Record where current kernel semantics suffice and where a profile supplies a rule.
6. Replay selected Assemble/Genero traces through the comparison, recording decomposition into several facts and distinguishing kernel verdicts from profile conclusions.
7. Only after those steps compare candidate organization patterns and decide which deserve durable semantic definitions or additional Reader views.

This order tests the generator hypothesis without forcing the output vocabulary or a representative pattern set in advance.

## 10. Limits and standing

The source proves a 128-address space, four phases, the three defined move maps, and the resulting finite algebra. Derivations above about monoid structure and edge counts follow from those definitions and are independently asserted by the kernel law tests. The organizational interpretations, candidate seed taxonomy, workbook schema, and research sequence are proposals by Codex, 2026-12-09. They are not owner decisions. No version, spec, decision register, or master workbook was changed in producing this analysis.

## Sources consulted

- `spec/versions/v0.1c.md`, especially the coordinate, phase, relation, kernel derivation, moves, several roots, and Reader/view sections; exact concordance references are listed in `design/stream/relations-and-matrix.md` and `design/stream/unfolding-kernel.md`.
- `design/stream/relations-and-matrix.md#coordinate`, `#count`, `#meaning`, `#earn`, `#can-all-128-be-inhabited`, `#can-the-stored-bits-recover-the-context`, `#what-happens-across-row-boundaries`.
- `design/stream/unfolding-kernel.md#supplied`, `#containment`, `#transition`, `#finite-closure`, `#lifecycle`.
- `design/registers/stream-init-ledger.ods`: `Bit weights explained`, `128 coordinates`, `Move algebra`, `Monoid boundary`, `Stems`, and `Core contracts` sheets/rows.
- `kernel/v0.1c/tests/test_laws.py`: move-map, continuation, and 768-pair laws.
- `docs/creation/review/19-generative-world-model-and-matrix.md`; `docs/creation/review/20-geometry-of-reasoning-and-stream.md`; `docs/creation/review/21-stream-as-harness-and-inference-layer.md`.
- Recovered, frozen research under `labs/2026-12-06-assemble-worktree-recovery-codex/files/recovered-worktrees/stream-lab--2026-12-01-assemble-on-stream-claude-home-worktree/experiments/assemble-map/`, especially `notes/composition-axis-calculus-001.md`, `notes/fact-possible-projection-001.md`, `notes/frame-world-records-link-001.md`, `notes/sign-substance-earning-001.md`, `notes/six-axis-earning-audit-001.md`, `notes/genero-architecture-001.md`, `notes/system-membership-lifecycle-001.md`, and the associated traces/crosswalks.
