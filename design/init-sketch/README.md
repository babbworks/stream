# STREAM init sketch

Standing: **proposal sketch, not adopted, never normative.** This is the
kernel constitution in C as drawn in the Alpha chat, 2026-12-12/13: the
candidate first code processed at `stream init` if the gen-spec direction
is settled. It is not the parser alone — only step 1 (`read_expr`,
recognition) is the parser. The rest is supplied-reader/kernel semantics:
meaning (containment), derivation (cross/call/acts/modality/frame/sign/
same/phase/roles/kinds), boards (INITIATE child board, address path,
strata/PROMOTE, legal moves, lifecycle, quantities, variant homomorphism,
transmission, seals/replay), then seed definitions, root authority,
genesis kind/unit/books, root board, first acts, contacts, Reader views,
and the laws.

## Files

| File | What it is |
|---|---|
| `stream-set-1.png` | Page 1: plain-language opener (line commentary), steps 1–6 |
| `stream-set-2.png` | Page 2: steps 7–22. Regenerated from the transcription so step 9 reads `same O` and `c=64F+32S+16M+8O+2R+D` (the drawn page read `80` for `8O`) |
| `stream-set-3.png` | Page 3: steps 23–33 and the laws |
| `stream-init-sketch.c` | Editable transcription of the three pages, correction flagged in its header; steps 21/32 and 22/33 near-duplicates kept as drawn |
| `stream.c` | Best-effort exact initiation → Reader/profile sequence: supplied reader, genesis, boards, legal fold with clause-ordered refusal codes, replay, Reader view, profile gate |

## The two opening moves

1. **Recognition** — tags `0 empty 1 mark 2 enclose 3 beside`, arity
   `0,0,1,2`, ordered traversal. Validates the expression; no names, IDs,
   or allocation. Identity is path.
2. **Meaning** — parent from enclose ancestry, membership before/after,
   `delta = after - before`.

Both are contingent on the subsequent moves proving the grammar generates
STREAM rather than a generic tree parser.

## Unresolved gates (why this is not yet exact)

- Generator proof: axes and roles remain stipulated (gen-2, FND-118);
  the four laws are readings, not derivations from nothing.
- Root trust/authority: supplied, not derived (genesis honesty, C016).
- Genesis unit: declared parameter, owner gate.
- F-bit disposition: pending fence test.
- Canonical end-state serialisation: required for conformance, unbuilt.
- Legal() terminal-sample defect (FND-120) and effect-level sample audit
  (FND-121) must land before refusal codes here are exact.
- No executable kernel, conformance vectors, second-implementation
  parity, or benchmark yet; v0.1c remains evidence, not oracle.

Nothing here adopts a spec, registers a version, or changes kernel
behaviour. Adoption is the owner's regular-spec decision.
