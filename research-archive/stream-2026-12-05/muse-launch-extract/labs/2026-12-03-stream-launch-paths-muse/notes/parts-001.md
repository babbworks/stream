# The parts of Stream — filed 2026-12-03

Named in chat during the fresh-design pass ("thinking afresh without bounds"),
filed here so the vocabulary survives the chat. This is a naming exercise,
not a design decision: no part is adopted, merged, or re-scoped by this note.

## The running system

| Part | What it is | Path rows |
|---|---|---|
| CLI | The command surface, the only thing the operator touches. v0.1b: init, add, show, state, trace, anchor, seal, bind, serve. v0a: kernel, init, append, adopt, seal, close, verify, view, encode, decode. | L0, L1, L2 |
| Kernel | The pipeline: bytes, chain, header, names and births, derive, links, guards, effect, commit-or-refusal. Plus the refusal vocabulary, the trace events, and the law checks at construction. | P1–P8, R1, T1, L0.1 |
| Reader | Replays a log and renders it: the fold (books, registry, members, grants, items) and the views (compact, complete, reading, trace). | L2 |
| Header codec | The 30-bit short header and 60-bit extended header: bitpack alphabet, delta, role-presence, typed absence, estimate. | P3 |
| Canonical body | Canonical JSON, and the names module: canonical names, kinds, aliases, births by first mention. | P1, P4 |
| Store | The log on disk: segments, blobs, the policy file, the packs directory, the seal and chain machinery. Today one directory store; barely a named part at all. | L2.1, L2.2 |
| Packs | Policy packs, label packs, view packs, glyph packs; the PACK/1 format; bind and adopt. | L2.4 |
| Books | Balances, reserved quantities, observed vs authoritative partitions, and the conservation rule. | P8 |
| Genesis and policy | A log's birth: roots, seed, time unit, timezone, policy values (what may be born, who may issue, wire type, step limit). | L1, L1.1, L1.2 |

## The record around it

| Part | What it is |
|---|---|
| Spec | v0.1b, the version register, the promotion queue, the kernel descriptor (SHA-256 identity). |
| Decisions log | Verdict × grounding × reversibility; the authority behind every admission rule. |
| Conformance | Vectors and expected T1 encodings / state hashes; the test suite a new implementation must pass. |
| Design record | `design/`, the elements register, the inventory. |
| Labs | The experimental record, with evidence runs. |
| Scripts | record.py, the inventory and register checkers, the site sync, the lab-page builders, the publishing queue. |
| Website and publishing | Rendered copies, lab pages, the notes queue. |

## Implicit or missing — the fresh design has to name these

| Part | What it is | Status |
|---|---|---|
| Launch contract | The named selections of opening checks. Today the exhaustive replay is the only opening; the options don't exist yet. | **The new centre.** Decides which kernel paths a given opening runs, and at what cost. |
| Cost model | Steps and compute per path. Nothing carries a cost today. | To be built (P6). |
| Multi-language contract | What every init utility and reader, in every language, must satisfy. The spec is the closest thing; the contract isn't written. | To be built (P8). |
| Time | The clock: anchors, deltas, time units, system vs NTP. Half in genesis, half in framing lines. | Unnamed as a part. |
| Transport | How logs move between machines: packs, the dispatch envelope, the sync mesh. The kernel doesn't move logs; something else does. | Unnamed as a part. |
| Operator | The human or agent running it, and the approval / attestation path. Authority is in the kernel; the operator's side isn't a part yet. | Unnamed as a part. |

## Open question (owner's, not answered here)

Where to start the fresh design: from the launch contract inward, or from
the math path outward? The chat ended with that question open. The lab does
not answer it.
