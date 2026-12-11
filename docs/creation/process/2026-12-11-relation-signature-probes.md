# Relation signature probes: sole owner and two roots

**Date:** 2026-12-11 · **Standing:** Executable v0.1c examples under one fixture policy; organizational meanings remain hypotheses.

## Question and method

What do the core `is`, `in`, `may`, and `to` relation shapes let a sole owner and a two-root partnership do, and which nearby changes cause refusal?

Built fresh in-memory GENESIS logs with the current CLI's `prepare_genesis`: one with root `owner`, another with roots `owner` and `partner`. For each operation, the probe adds a sealed segment to the in-memory byte string and replays the full history using the named v0.1c seed and starter policy. It records every verdict and checks it against the expected result. No example, workspace, or user log is written. Run:

```sh
python3 design/focus-verb-map/run_relation_probes.py
```

The output is `design/focus-verb-map/relation_scenario_probes.csv`, indexed as the **Relation probes** sheet in `focus-verb-map.xlsx`. Each row records the setup, relation, case, exact cell, recorder reference, verdict, refusal code, and hash of the log prefix before that entry.

## Results

The 23 entries produced the expected results in both setups:

| Relation | Accepted construction | Near-neighbor refusal | What the pair shows |
|---|---|---|---|
| `is` | An owned assertion by a root; a delegate also records after receiving `record` on the log. | A new non-root recorder without log-write authority gets 709. | The `is` shape does not bypass the separate log-write guard. The grant's effect can be replayed by a delegate. |
| `in` | A root is entered as a member of a new boundary; in the partnership, the second root joins that same boundary. A resource enters its first boundary. | The same resource is placed in a second boundary and gets 702. | The roots can both be members without an extra grant; the resource one-place rule still refuses the second location. |
| `may` | The root grants a new principal `record` over the log. | That delegate tries to pass `record` onward but lacks `grant`; the attempt gets 707. | A right to record is narrower than a right to delegate. The failure is attenuation, not lack of log-write permission. |
| `to` | The root issues 500.00 from an outside book to an owned book. The funded balance is then posted to a second book. | A further 0.01 from the empty source gets 703. | The transfer requires books, unit, and positive quantity; replay conserves balances and refuses an overdraw. In the partnership, the second root records a transfer from the first root's book; it is accepted under root authority. |

Cells used: `is` c=2; principal membership `in` c=0; resource membership `in` c=32; `may` c=12; `to` c=6 for the sole owner and c=14 when the second root acts over the first root's book. The `to` cell changes because O is derived from the acting root's ownership of the source subject.

## Inference and boundaries

These traces confirm a few small executable compositions. They do not prove the relation laws universally, identify every focus kind, or create per-verb signatures for the mnemonic 128 names. In particular, “second root posts” is accepted because the current kernel gives each root broad authority; this does not encode a two-person approval rule. A partnership's desired governance must be tested separately from a kernel acceptance result.

The grants in this trace cover `record` on the log. They do not show that a delegate can operate on an unrelated book, that people or machines should be represented as principals, or that a relation-level role is an appropriate Reader prompt. The cell name is also not the complete entry contract: phase, identity class, actor, target, unit, and history determine the verdict.

## Next probe choices

The next useful depth is not a broad Cartesian sweep. Add one focused variant per relation: `is` with reported F=1 and a source; `in` with a non-root trying to join a boundary without authority; `may` with an explicit grant-of-grant and bounded-use chain; `to` with a pending reservation, partial settlement, and reversal. Then compare whether those patterns serve the first sole-proprietorship and partnership scenarios, and capture any organizational rule that the kernel itself does not enforce as a separate profile-level claim.
