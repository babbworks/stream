# Review notes: “STREAM: A Kernel That Unfolds From One Mark”

Prepared 2026-11-25 from the Markdown and PDF in `~/Downloads`, with the current `stream` repository as context. These are reader notes for discussion, not a normative spec, decision record, lineage update, or critique.

The two downloaded Markdown files have the same SHA-256. The PDF has the same title and date and extracts to the same text; it is useful for checking pagination, tables and callout presentation. I treated Markdown as the searchable source and the PDF as a layout aid.

- [01 — Structured reading](01-structured-reading.md): section-by-section account of the paper's argument, machinery, examples and stated limits.
- [02 — Model map and repository relationship](02-model-map-and-repository.md): vocabulary and how the proposal relates to the current implementation and older design docs.
- [03 — Claims, evidence and questions to carry forward](03-claims-evidence-questions.md): what the paper asserts, what it reports as tested, and unresolved points to revisit in the later assessment.
- [04 — Originality, societal role and candidate equation](04-originality-criticality-and-equation.md): comparisons to established work, an assessment of where STREAM may contribute something distinct, conditions for wider importance, equations, and a name for the initial state.
- [05 — Foundations and a smaller bootstrap](05-foundations-and-minimal-bootstrap.md): separates assumptions, derivations and interpretations; examines the operations and proposed universal hierarchy; and gives a reduced, non-circular boot sequence.
- [06 — “Spencer Brown’s Paradox” and STREAM](06-spencer-browns-paradox-and-stream.md): interpretive reading of the article’s mathematical, philosophical, social and emotional strands, with implications for STREAM’s model of nothing, hierarchy, frames, evidence and harm.
- [07 — Conceptual notes for a later return to Assemble](07-conceptual-notes-for-assemble.md): keeps the organizational and human implications separate from STREAM's kernel decisions and lists questions for Assemble's future design review.
- [08 — Relations as operators](08-relations-as-operators-first-formal-attempt.md): exploratory attempt to give `in`, `is`, `may`, and `to` algebraic laws and state effects, including containment, property evaluation, authority transitions, and conserved transfer.
- [09 — MOV and the register machine](09-mov-register-machine-as-relational-seed.md): reframes the relations as predicates and updates over machine state, with `MOV` as a state-transition equation and an explicit distinction between copying and conserved transfer.
- [10 — Response to Grok's review](10-response-to-grok-review.md): checks the review's praise and caveats against the source, separates derivation from interpretation, and turns its open questions into proof and corpus work.
- [11 — Audit of the integrated achievement assessment](11-audit-of-integrated-achievement-assessment.md): audits mathematical, bootstrap, encoding, and performance claims across the related design generations and current Rust implementation.
- [12 — Codeable unfolding-kernel plan](12-codeable-unfolding-kernel-plan.md): turns the strongest design direction into explicit layers, operator signatures, boot rules, canonical data model, release gates, benchmarks, candidate state-invariant improvements, and unratified implementation suggestions.
- [13 — Candidate input for Web Interface Design Guidance](13-web-interface-design-guidance-input.md): preserves the generative derivation model and translates it into candidate interface behaviors for an interactive Unfolding/Derivation Explorer.

- [14 — Human-agent foundations and predictive work](14-human-agent-foundation-and-predictive-work.md): observations, improvement candidates, predictive-work distinctions, and a fresh primitive review informed by the landscape grid and BitLedger mapping questions.
- [15 — Candidate seed language and sequential activation](15-candidate-seed-language-and-activation.md): eight expression forms, finite inference, dormant definitions, guarded effects, worked bootstrap examples, and explicit trust and termination boundaries.

- [16 — Foundations and sequential realization of logic](16-foundational-design-synthesis.md): the mathematical progression, Pairs connections, latent definitions, reader/kernel dialogue, and the status of the resulting technical claims.
- [17 — Conversation coverage and open design obligations](17-conversation-coverage-and-open-obligations.md): coverage of the recent dialogue, differences between design generations, publication scope, and remaining formal and engineering work.
- [16 — Seed dependencies and bootstrap transcript](16-seed-dependencies-and-bootstrap-transcript.md): addressed activation sequence, deterministic effect selection, circular-rule behavior, and the first delegated move with exact occurrence references.
- [18 — Seed reduction against the transcript](18-seed-reduction-against-the-transcript.md): removable grant fields, shared occurrence deltas, bounded traversal versus finite inference, and the arithmetic requirements introduced by TO.
- [19 — Generative world model and the relationship matrix](19-generative-world-model-and-matrix.md): foundational framing, candidate membership/evaluation product, all 128 coordinate recipes, split witnesses and backward analysis of source verbs.
- [20 — The Geometry of Reasoning and STREAM](20-geometry-of-reasoning-and-stream.md): a proposed research interpretation of representation-space trajectories, cross-domain logical mapping, Reader analytics, and boundaries between log, profile, and analysis.
- [21 — Two Visions for STREAM and Reasoning](21-stream-as-harness-and-inference-layer.md): proposed visions of STREAM as a harness for external reasoning systems and as a host for an explicit inference layer, with the boundary between inference, authority, evidence, and generation.

For the integrated direction, start with the [current design vision](../../overview/current-design-vision.md). These notes preserve their dates and proposal status; older repository observations refer to the checkout available when they were written. Existing experimental material added to `docs/kernel-model/` is distinct from conformance for the newly proposed seed language.

The notes intentionally distinguish the paper's proposals and reported results from facts independently established in the current repository. No implementation tests were added or executed as part of this documentation publication.
