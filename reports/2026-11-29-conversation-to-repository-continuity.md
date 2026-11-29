# STREAM conversation-to-repository continuity report

**Date:** 2026-11-29

**Repository baseline:** `main` at `3ddb53a` (`Merge pull request #9 from babbworks/feat/labs-record`), clean and current with `origin/main` when this report was prepared.

**Purpose:** identify ideas from the recent STREAM design conversation that have been retained, buried, reframed, or left outside the work that followed.

**Status:** descriptive continuity assessment. It is not a normative STREAM specification, an approval of any candidate semantics, or a decision to change the standard.

## Executive assessment

The conversation’s major ideas have not disappeared from the repository’s design record. The strongest ones are preserved in the current design vision, foundational synthesis, candidate seed language, codeable kernel plan, relational-operator analysis, and the unfolding lab replies. Several are now supported by a more concrete construction experiment.

The main risk is **fragmentation between three layers of work**:

1. the philosophical and mathematical ambition to derive a relational world from minimal distinctions;
2. executable experiments that specify a small construction grammar and derive consequences from its accepted structure;
3. the production STREAM v1 implementation, which uses a fixed, hashed kernel descriptor and a separate Rust log reader.

Those layers are now more honestly distinguished than they were in earlier conversation. They have not yet been joined by a canonical seed, complete bootstrap transcript, or a single accepted account of how the 128-position matrix receives its semantics. The recent mark-boundary experiment is a real step forward, but it establishes structural properties for its declared construction grammar. It does not derive the whole STREAM operator system.

The most useful summary is therefore: **the ideas are preserved, but their status and connection to the executable work can be easy to miss.**

## Scope and method

This report compares the recent conversation’s recurring themes with the current repository at the baseline above. It reviewed the current design vision, the foundational synthesis, the review notes on the reader and operators, the 128-position proposal, the mark-boundary experiment and its premise inventory, the lab replies, the current Rust descriptor/replay discussion, and the codeable kernel plan.

The classifications below mean:

- **Preserved:** a repository document directly records the idea.
- **Buried:** the idea is recorded but lives in a supporting note, open question, or older design layer rather than the active experiment.
- **Partly demonstrated:** an experiment supports a limited form of the claim under stated premises.
- **Open:** the repository identifies the obligation, but the necessary derivation, decision, or conformance evidence is missing.

## Continuity map

| Conversation idea | Current repository treatment | Assessment |
|---|---|---|
| STREAM as a system of relationships and causation, with organizational record keeping as one application | The current vision explicitly frames a constructed world, a represented world, and a philosophical proposal separately. Review 19 also says log succession alone is not causation. | **Preserved, but not exercised by the current forest experiment.** |
| A durable record layer for human-agent work, with work states that can be anticipated | The current vision distinguishes enabled, reachable, and likely future work, and requires forecasts to carry prefix, assumptions, model, horizon, and uncertainty. Review 14 supplies equations and lifecycle context. | **Preserved, but buried beneath the current primitive-construction focus.** |
| Predicting work at a point in a day or process | Forecasting, logical reachability, and probability are separated in the vision. It states that likelihood and duration need evidence and models beyond logical admissibility. | **Conceptually preserved; no predictive workload experiment or evaluation is present in the mark-boundary lab.** |
| BitLedger’s original `<` past, `>` future, `+` gain, `-` loss readings | The owner-attributed origin is recorded in the synthesis and current vision. They distinguish those original readings from the later operational Pairs table and STREAM’s proposed archetypes. | **Preserved with the key distinction intact; exact mappings remain unresolved.** |
| The MOV/register analogy and the difference between copy and conserved transfer | Review 09 records the analogy and warns that ordinary MOV copies without debiting its source. The operator analysis distinguishes information copying from quantity transfer. | **Preserved as a conceptual comparison; not translated into an implementation or formal seed law.** |
| Relations such as `IN`, `IS`, `MAY`, and `TO` should behave as equations/operators, not merely fill matrix slots | Review 08 gives candidate state operators and laws. Review 19 supplies another candidate two-by-two interpretation and explicitly compares it with the assertion/direction product. | **Preserved and deepened, but still competing candidate interpretations. No complete common evaluator is accepted.** |
| A reader learns definitions through a proposal/check/affirm/activation dialogue | Reviews 15 and 16 and the lab replies describe identity before activation, prefix-safe activation, and a reader/kernel dialogue. | **Preserved as a design proposal; no canonical seed text or end-to-end bootstrap transcript exists yet.** |
| Establishing the first log record from a mark/boundary | The mark-boundary experiment starts from an empty ordered sequence and supplies `mark` and `enclose`. It derives a forest and strict containment from those operations. | **Partly demonstrated under a stated starting contract; not derived from literal nothing and not a complete STREAM genesis.** |
| Establishing entry/exit signs from changing membership | The optional v1 relocation rule lets the reader compare before/after membership and compute signed change relative to a stable boundary. | **Partly demonstrated. Relocation is an explicitly supplied law, not a consequence of mark/enclose alone.** |
| Whether roles, kinds, registers, books, authority, rules, and seals can themselves be derived | The current vision and review notes make these dependencies visible. The premise inventory says principal, grant, evaluator, and activation rules are not generated by the construction experiment. | **Preserved as an open derivation obligation. The experiment does not answer it.** |
| Four fact roles and their relation to the six stored bits | The current vision retains subject, object, kind, and measure, and calls multiparty/evidence sufficiency an open obligation. The codeable plan retains the corpus gate and round-trip requirement. | **Preserved, unresolved, and not covered by the mark-boundary tests.** |
| A 128-position table whose dimensions arise from the primitive logic | The proposed 128 coordinates and 13-step narrative are in the design and lab notes. They clearly separate unique addresses from unique meanings, but the axes’ universal derivation remains open. | **Preserved as an ambition and candidate map; not established by the current experiment.** |
| Six-bit storage with derived context bits | The current vision distinguishes the proposed six stored bits from the larger semantic coordinates and requires an explicit correspondence. The corpus derivability test remains a gate. | **Preserved as a proposed encoding; not validated or frozen.** |
| Assembly-level grounding and the possibility that register operations clarify inside/outside | The MOV note is retained, while the broader implementation plan prioritizes an auditable high-level reader before profiling or architecture-specific assembly. | **The analogy is preserved; an assembly prototype is not an active work item.** |
| Typed deltas, conflict states, grant subsumption, separate topology/intervals, unit-aware Books, and first-class refusals | All six appear as proposed improvements in the codeable kernel plan. | **Not lost; explicitly backlog, not current normative behavior or tested implementation.** |
| Commerce and social importance across software, files, APIs, agents, and organizations | Review 04 describes STREAM as a possible shared event/evidence layer between applications, not a replacement for their databases or transports. It names governance, truth, privacy, and performance obligations. | **Preserved in the architectural assessment; the construction lab does not test market or societal viability.** |

## What the mark-boundary experiment actually advances

The experiment in [`experiments/mark-boundary/`](../experiments/mark-boundary/README.md) is materially stronger than the conversation’s earlier free-term enumerator because it gives the construction operations executable state semantics and checks consequences of accepted structure.

Under its constructor-only profile:

- `mark` creates a fresh occurrence;
- `enclose` creates a boundary around a contiguous ordered block of current roots;
- a reader computes parent relationships, strict ancestry, and witness paths from the resulting forest;
- the selected construction grammar provides unique parenthood and acyclicity, so transitivity follows within that model.

The v1 profile adds `relocate`. The experiment compares membership before and after a move and calculates entry/exit signs. The premise inventory correctly marks relocation as an additional supplied transformation. It also lists the JSON parser, ordered lists, identity allocation, equality, snapshots, traversal, undefined-query handling, and resource limits as reader premises.

The recorded run reports 23 passing tests, 176 bounded constructor prefixes, 1,820 valid relocations followed by explicit inverses, and 3,018 rejected relocation candidates. Those are meaningful checks of the stated model. They do not establish that the model is mathematically minimal, that identity or order follows solely from a mark glyph, or that the four STREAM operators and 128 positions follow from this construction.

This distinction matters: the experiment demonstrates **how a declared construction can make structural facts derivable**, not that all the ingredients of that construction are generated by the mark itself.

## Ideas most at risk of being obscured

### 1. The reader/seed question can disappear behind the forest result

The conversation repeatedly asked whether a very small reader could learn later grammar and behavior from the log itself. The forest experiment gives a limited construction reader, but its premises are explicit and fixed. It does not implement sequential definition activation or a self-validating Segment 0. The repository’s unfolding proposal records that design, yet no complete transcript has been executed.

### 2. Structural `IN` is not the complete `IN` operator

The forest model supports strict containment and, under relocation, before/after membership changes. STREAM’s broader `IN` also raises temporal intervals, overlapping or multiple membership, boundary scope, and organizational topology choices. The codeable plan correctly separates structural topology from temporal membership; that distinction should remain visible when carrying the experiment forward.

### 3. The four relations are not yet one settled algebra

The original assertion × direction product and the alternative referent/transition × membership/evaluation product are both candidates. Their names and operational behavior are not automatically disjoint: membership or permission may also be represented as a claim, while `TO` can denote a broad state transition or a narrower conserved flow. A common typed evaluator still needs signatures, guards, state effects, evidence requirements, and examples that distinguish the operators.

### 4. The compact map risks appearing more settled than it is

The current Rust format, 128-coordinate proposal, and six-bit stored form are different design layers. The repository recognizes this, but the quantity of matrix and glyph material can make the encoding feel complete. Counts establish address cardinality; they do not establish unique meaning, universal inhabitation, or lossless context recovery.

### 5. High-value application tests remain separate from the foundations work

Telemetry throughput, files and external effects, agent authorization, invoice/payment, the original Pairs semantics, and prediction of likely work are important reasons to build STREAM. They have substantial design discussion, but they are not tested by the structural forest experiment. Those application paths should be brought back as discriminating examples once the operators have explicit contracts.

## Reconciliation points to keep explicit

1. **Starting condition:** distinguish an unmarked formal state, an empty expression sequence, an empty log, four empty projections, and a machine with no initialized reader. The current experiment chooses one of these combinations; it does not prove they are equivalent.
2. **Identity and order:** the experiment assigns fresh references by accepted construction order. Those are explicit reader capabilities, not meanings of the mark glyph alone.
3. **Time and modality:** actual versus possible is not the same distinction as past versus future; temporal phase and epistemic status must remain separate.
4. **Transfer and copy:** moving a structural subtree, copying information, granting authority, and transferring a conserved quantity are distinct typed operations.
5. **Authority and truth:** a valid signature or root path establishes authorization under a trust profile, not the external truth of a claim. The log cannot authenticate its initial root by merely recording that root.
6. **Derivation grades:** “forced” should be reserved for results that follow from the exact formal equations and carrier. Chosen syntax, term representatives, operation signatures, and semantic labels should be identified separately.
7. **Status:** experiments and lab narratives are not accepted changes to the standard. The repository’s design rules reserve changes in status/version to the owner.

## Suggested priority for keeping the work connected

1. Keep the mark-boundary experiment as a bounded structural result; do not present it as proof of the 128-cell table.
2. Make a small operator contract sheet for `IN`, `IS`, `MAY`, and `TO`: typed inputs, guards, evidence, projection deltas, refusal cases, and one minimal distinguishing example per operator.
3. Compare the two-by-two constructions against those contracts. Record which distinctions are generated by the formal constructors and which names or behaviors are assigned as domain interpretation.
4. Extend the activation dialogue only after the expression language and trust input are stated. Run one complete prefix trace from reader initialization through genesis, rule activation, and the first ordinary fact.
5. Use the six-item backlog as conformance obligations for the relevant operators rather than attempting to settle all implementation details at once.
6. Return to Pairs, agent work, accounting, telemetry, and prediction as application witnesses. Require each example to exercise a real semantic difference instead of merely occupying a unique coordinate.
7. Reconcile the v1 byte, 128 semantic coordinates, six stored bits, phase, and context derivation only after the operator and corpus tests produce an invertible mapping.

## Bottom line

The repository retains the conversation’s central aspiration: a small, explicit beginning from which a richer relational system can be built and interpreted, with practical importance for organizational and human-agent work. It now has a stronger executable construction experiment and a clearer record of supplied premises. What it does not yet have is the full bridge from that construction to all four operator semantics, the unfolding reader, or the universal 128-position system.

The work has not lost its ambition. The immediate discipline is to keep the layers connected while labeling every result accurately: **constructed by the experiment, derived under its rules, supplied by the reader, interpreted by a domain, or still open.**

## Sources

- [Current design vision](../docs/overview/current-design-vision.md)
- [Foundational design synthesis](../docs/creation/review/16-foundational-design-synthesis.md)
- [Candidate seed language and activation](../docs/creation/review/15-candidate-seed-language-and-activation.md)
- [Seed dependencies and bootstrap transcript](../docs/creation/review/16-seed-dependencies-and-bootstrap-transcript.md)
- [Codeable unfolding kernel plan and six-item backlog](../docs/creation/review/12-codeable-unfolding-kernel-plan.md)
- [Relations as operators: first formal attempt](../docs/creation/review/08-relations-as-operators-first-formal-attempt.md)
- [MOV/register-machine analogy](../docs/creation/review/09-mov-register-machine-as-relational-seed.md)
- [Human-agent foundation and predictive work](../docs/creation/review/14-human-agent-foundation-and-predictive-work.md)
- [Generative world model and relationship matrix](../docs/creation/review/19-generative-world-model-and-matrix.md)
- [Mark-boundary construction experiment](../experiments/mark-boundary/README.md)
- [Mark-boundary premise inventory](../experiments/mark-boundary/premises.json)
- [Unfolding 13-step lab reply](../docs/labs/unfolding-replies/03-cusp-13-step-derivation.md)
- [Issues before coding lab reply](../docs/labs/unfolding-replies/05-issues-before-coding.md)
- [STREAM v1 kernel descriptor](../spec/kernel.descriptor)
