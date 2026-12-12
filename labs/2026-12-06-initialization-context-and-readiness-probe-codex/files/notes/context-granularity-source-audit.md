# Candidate context granularity from the source documents

## Question

Do the handoff and proposed kernel documents decide whether context is an
entry property, a fact property, or both?

## Primary evidence

- Kernel-plan §2.2 gives the AST as `Entry = (entry_time, recorder, facts[],
  evidence_refs[])` and `Fact = (relation, direction, modality, phase,
  role_mask, role_values, qualifiers)`. It states that entry time is shared
  by the facts unless a fact supplies its own time.
- The same section describes F/S/O as a derived semantic coordinate and gives
  `derive_context(kind_definition, role_values, log_frame)`. It then says
  “Each valid fact” must derive one context or produce a specified
  refusal/unknown result. This places the candidate result on a Fact, while
  allowing shared entry-level `log_frame` or activated definitions as inputs.
- The structured-reading document defines a fact as one relation/direction
  with roles; an entry bundles one main fact and attached facts. It assigns
  modality and phase per fact.
- The initialization white paper §9.4 describes F/S inference from typed
  operand evidence for a claim or operation. This is compatible with
  fact-level context, but does not decide how a legacy payload is expanded
  into candidate facts.
- Kernel-plan Stage C asks for an audit of 75 corpus items. The source corpus
  has 75 lines; the legacy encoder expands them to 401 facts. That count
  wording does not override the AST. It exposes an audit-scope ambiguity:
  source lines and semantic facts are different cardinalities, and the legacy
  401-fact expansion is not declared to be the canonical candidate AST.

## Considered readings

1. **Entry-only context:** inconsistent with `derive_context(role_values, …)`
   and the requirement for each valid fact to derive a result.
2. **One context copied to every fact in an entry:** not stated. It could be
   an optimization only if every fact's resolved inputs provably produce the
   same result; it cannot be assumed.
3. **Per-fact context, with shared entry inputs:** directly matches the AST and
   the per-fact derivation language. Attached facts need their own result and
   may use shared entry references only through specified, prefix-effective
   definitions or frame context.

## Decision for this research candidate

Use per-Fact context as the candidate model. Treat entry time, recorder,
evidence references, and any declared log frame as entry-level inputs. Do not
automatically copy the main fact's context to attached facts. First specify
how each of the 75 source lines yields candidate `facts[]`; the current 401
legacy facts are provenance evidence and test material, not canonical AST
authority. Continue to retain explicit context or return ambiguity until each
fact's context derivation is evidenced.

This resolves the proposed AST granularity only. It does not approve the AST,
settle the 75-versus-401 audit scope, or prove F/S/O derivation.

## Remaining source and policy obligations

- The candidate replay probe already selects a type-map version at the
  historical prefix and tests next-address activation. The source/kernel
  contract still needs to bind real type definitions and `log_frame` to a
  content-addressed seed/pack and authenticated activation history; the local
  transcript supplies these as fixtures and bundles map changes with one
  binding rule.
- Define the relation-specific operand and named ownership/responsibility
  boundary used for O; unknown or changing membership must remain ambiguous
  where the history is unavailable.
- Build per-Fact crosswalks from source entries only after expansion semantics
  are specified. Keep source entry and child-fact addresses distinct.
- Do not treat the candidate single-root Genesis helper or current v1's line
  position lookup as supplying those missing facts or definitions.

## References

- `docs/creation/review/12-codeable-unfolding-kernel-plan.md` §2.2 and Stage C
- `docs/creation/review/01-structured-reading.md`, “Fact and entry”
- `labs/2026-12-05-initialization-synthesis-and-session-robotics-codex/notes/STREAM-initialization-white-paper.md` §§9.4–9.6
- `docs/creation/review/19-generative-world-model-and-matrix.md` §7
