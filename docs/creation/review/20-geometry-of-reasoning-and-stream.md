# 20 — The Geometry of Reasoning and STREAM

**Status:** Proposed research interpretation; not a STREAM decision, specification change, or claim of adoption.
**Prepared by:** Codex, 2026-12-09.
**Source paper:** Yufa Zhou, Yixiao Wang, Xunjian Yin, Shuyan Zhou, and Anru R. Zhang, [“The Geometry of Reasoning: Flowing Logics in Representation Space,” arXiv:2510.09782v2](https://arxiv.org/html/2510.09782v2).

## Question

What can this paper contribute to STREAM’s total design, especially its treatment of typed records, logical structure, Reader views, and the relationship between recorded work and reasoning?

## What the paper studies

The paper represents successive reasoning prefixes as paths through a language model’s hidden representation space. It compares examples that share a logical structure but differ in topic or language, and studies whether local changes in representation—described as velocity and curvature—retain structural similarity. Its experiments use selected Qwen3 and LLaMA models and generated reasoning examples.

The paper’s conclusions need to stay bounded. Its smooth path is an analytical interpolation over discrete inputs, not evidence that model computation is literally continuous. The reported measures concern representation similarity; the paper does not establish that they predict answer accuracy or prove the soundness of a model’s reasoning. Its results are evidence for a research hypothesis on the tested models and examples, not a general law of reasoning.

## Relevance to STREAM

STREAM records an append-only history of typed entries. Its kernel derives and checks state transitions, authority, and quantities from that history. The paper studies a different object: trajectories in a model’s latent representation space. The useful connection is therefore an optional analytical projection over a recorded process, not a replacement for the log or a new kernel rule.

### 1. Test structural invariance across carriers

The paper’s comparison of a shared logical skeleton across different topics and languages suggests a useful STREAM research method. Express a candidate workflow, proof, or account relation in multiple domains and surface forms, then compare the structure that should remain invariant: typed facts, references, guards, authority conditions, and resulting state changes.

This can help evaluate logical mappings and crosswalks, including whether a mapping preserves the relevant relation and effect. It should not presume that similar wording or similar embeddings establish equivalent STREAM meanings. Each mapping needs explicit operands, units, versions, and evidence.

### 2. Explore a derived trajectory view

The Reader could present a derived path through accepted entries, state changes, continuations, refusals, reversals, and branches. An experimental analytics layer could add representation-space measures such as local change or curvature. Such a view would be reproducible only when it records the exact log prefix and extraction choices: model and version, tokenizer, layer, pooling, step segmentation, dataset, and metric.

This fits the Reader’s role as a computed view. The trajectory and its metrics should remain attributed analytical outputs, not facts silently written into the log or verdicts produced by the kernel.

### 3. Represent checkable reasoning traces

A profile could represent premises, cited derivation steps, conclusions, and the rule set or checker used. The same formal trace could then be instantiated across subjects or languages to assess whether a proposed mapping preserves its logical structure. This is a candidate profile or research exercise, not a change to the v0.1c core.

### 4. Keep descriptive flow separate from authority

The paper’s claim that logical structure shapes representational flow is descriptive. STREAM’s `may` relation expresses authority to act. A model representation that resembles a valid inference does not establish that the inference is valid, that its premises are true, or that an action is authorized. Conversely, a kernel acceptance establishes that the record passed specified checks; it does not prove the semantic truth of every claim it records.

## A useful layered model

For future exploration, keep three layers distinct:

1. **Log:** the durable, attributable, typed event history and its checked state transitions.
2. **Interpretation profile:** domain or proof semantics that explain how a particular family of records is interpreted or checked.
3. **Analytics:** optional derived analyses, including representation trajectories, tied to an exact history cut and method.

This separation allows STREAM to preserve logical and causal structure while studying continuous models of reasoning without treating those models as the record’s authority or truth source.

## Questions for future comparative analyses

- Which properties of a workflow or derivation should remain invariant across topic, language, or application domain?
- Which properties belong to the STREAM record, which to a profile, and which only to an analytical model?
- What evidence would demonstrate that a proposed mapping preserves state effects and authority conditions?
- Can representation-space measures explain useful process differences after controlling for the exact prefix, model, layer, pooling, and segmentation choices?
- Do any such measures correlate with externally checked outcomes, and on what datasets and models?

## STREAM sources to compare

- [`spec/versions/v0.1c.md`](../../../spec/versions/v0.1c.md), especially §§13–14 on kernel derivation, guards, effects, and computed views.
- [`design/stream/relations-and-matrix.md`](../../../design/stream/relations-and-matrix.md), for the open mapping question “How do Pairs’ account relations map?”
- [`design/review/16-foundational-design-synthesis.md`](../../../design/review/16-foundational-design-synthesis.md), for the typed transition framing and distinctions among claims, evidence, and state.
- [`design/review/17-conversation-coverage-and-open-obligations.md`](../../../design/review/17-conversation-coverage-and-open-obligations.md), for outstanding mapping and design obligations.

These references identify comparison points; this note does not settle their open questions or alter their status.
