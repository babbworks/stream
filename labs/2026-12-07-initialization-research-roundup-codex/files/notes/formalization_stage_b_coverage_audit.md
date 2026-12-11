# A-064 — Formalization evidence against Stage B

## Question and scope

What does the preserved Lean probe prove that can count toward plan 12 Stage B, and which distinction-tree obligations remain? This is a source/evidence audit of the archived Lean source and its accompanying results note. It does not rerun Lean, modify the archive, or infer approval from a proof.

## Evidence examined

- Archived project README and source: `research-archive/stream-2026-12-05/muse-launch-extract/lean/README.md`, `lean/Stream/Coordinate.lean`, `lean/Stream/Moves.lean`, `lean/Stream/Phase.lean`, `lean/lean-toolchain`, and `lean/lakefile.toml`.
- Archived results and provenance: `research-archive/stream-2026-12-05/muse-launch-extract/labs/2026-12-03-stream-launch-paths-muse/notes/lean-probe-001.md` and `notes/lean-formalization-001.md`.
- Current Stage B gate: `docs/creation/review/12-codeable-unfolding-kernel-plan.md`, Stage B; the present lab inventory is `notes/initialization_breadth_gate_audit.md` and `experiments/context_probe/initialization_breadth_gates.csv`.

The archived results note reports `lake build` exit 0 for Lean 4.36.0 and distinguishes kernel-checked `decide` proofs from `native_decide` results that carry native-evaluation trust axioms. This audit relies on that preserved report; it did not independently rebuild the archive.

## Coverage mapping

| Stage B obligation | Lean evidence | Assessment |
|---|---|---|
| Coordinate encode/decode and field round-trip | `encode_lt`, `decode_encode`, `encode_decode`, `bit_views` over the defined 7-bit model | Strong finite proof for the stated encoding model; correspondence to a canonical candidate semantic AST is outside it |
| Phase representation/independence | `phase_roundtrip`, `phase_independent` and header round-trip | Proves phase is separate in this model; it does not settle semantic legality of any relation/phase cell |
| Primitive move algebra | Defining relations, closure/associativity/identity, continuation-image and count theorems | Formalizes the selected μ/ν/σ move model; several large results use `native_decide`, whose trust boundary is documented |
| Derivation terms and operations | No encoded 13-step derivation tree, term grammar, or operation set in these modules | Missing |
| Equality/duplicates/inaccessible leaves | No generated tree enumerator, duplicate-leaf or inaccessible-leaf proof | Missing |
| Bounded derivation depth and alternate operation order | No bounded proof-grade tree or order-sensitivity comparison | Missing |
| Claim that the 128 cells or O mapping is forced | Results note explicitly says the formalization does not prove the derivation is forced or that labels are right | Not established |
| Model-to-implementation correspondence | README/results note assign correspondence to 27 conformance vectors and call the gap real | Indirect bridge only; not proved by Lean |

## Considerations and finding

The formalization is valuable Stage B-adjacent evidence: it proves properties of one explicit coordinate and move model, with a visible proof trust boundary. It cannot close Stage B because the stage requires the distinction tree itself: primitive definitions, equality, duplicate and inaccessible leaves, bounded depth, order sensitivity, and a proof/assumption/empirical grade for each edge. A bijective encoding proves the selected representation's round-trip, not that the semantic distinctions or derivation are necessary.

The legacy move laws use names and masks from their source generation. The archived source comments cite v0.1c executable tests and the Python header/reader, while the current lab concerns the proposed next-kernel initialization contract. No transfer of the move model into that candidate's normative semantics is assumed here.

## Decision and next discriminator

Count the archived coordinate and move theorems only for the properties they state. Keep Stage B partial. For a Stage B-grade continuation, define a candidate term grammar and primitive operation set from the handoff/white paper, then generate the bounded tree with duplicate and inaccessible leaves, compare alternative operation orders, and attach proof/assumption/empirical provenance to every reduction. Keep candidate labels separate from operation-derived results. This audit does not choose that grammar or claim owner approval.

## Limits

No source was edited. The archived report is the evidence of its prior build; no fresh build or runtime correspondence run was performed. Results apply to the archived model at the captured state, not the working reader, complete initialization, or external-world truth.
