# Work log: v0.1c prerequisites (2026-12-08, Claude)

The owner asked on 2026-12-08 to initiate v0.1c "in every regard" and to carry out the five
prerequisites before the kernel text, logging the decisions and choices made. Everything below
was decided by Claude on that delegation and is **proposed**: the owner adopts or changes it.

## What was done

| # | Prerequisite | Result | Where |
|---|---|---|---|
| 1 | Byte-layout spec and test vectors (d-046) | Wire format written; reference codec; 9 log vectors and 11 error vectors; tests pass | `spec/versions/v0.1c.md` §2; `kernel/v0.1c/wire/`; `kernel/v0.1c/vectors/wire-v0.1c.jsonl`; `kernel/v0.1c/tests/test_wire.py` |
| 2 | Identity path and batch-reference grammar (d-047, d-048) | Path grammar, global and pack forms, ref tags, Register numbering, back-references | §3 |
| 3 | Compound group edge rules (d-044) | Facts inside one entry, at most 16, atomic, ordered, no group balance rule | §4 |
| 4 | Stored-bit rule per entry form (d-045) | Store all seven bits whenever a header is written; size saved by inheritance instead | §5 |
| 5 | Who may write a time anchor (d-038) | A root or a holder of `anchor` over the log; anchors name their recorder | §6; `spec/decisions` d-038 (provisional) |

Also initiated: v0.1c registered in `spec/versions/index.json` as a draft superseding v0.1b;
this lab; `kernel/v0.1c/README.md` lists the new files.

## Choices and why

**C1 Control codes instead of framing lines.** A binary log needs bookkeeping in the same byte
stream. One byte per control keeps seals, anchors and binds cheap and makes the first byte of
every item decide its type. Would supersede d-003 for the binary form.

**C2 The lead byte.** Top bit separates entries from controls, so one table lookup on the first
byte decides everything that follows. Seven flags cover the fields that are often absent: header,
value mask, time, links, extras, move, continuation. Role presence lives in the header byte, not
the lead byte, because it changes only when the header does.

**C3 Inheritance order.** A move record takes everything from what it cites (the monoid fixes the
new c); a continuation fact takes the previous fact's header and values; otherwise the batch
context. This is the BitPads "state context once" pattern, applied three ways.

**C4 Default carry is `m` only.** In a run of readings or payments under shared context the amount
is the only thing that changes. With V clear a reading costs a lead byte plus its value (5 bytes
for a two-decimal reading in W03).

**C5 Batches as controls with context.** A batch already exists in v0.1b for all-or-nothing; making
it a control lets it carry the shared context, so batching and compression are one mechanism.
Lines are checked in order (d-048). Would supersede d-005.

**C6 Varint time.** Most deltas fit one byte; large gaps need no anchor just to fit. Anchors are
still the only authority clock (d-020). Would supersede d-037 for the binary form.

**C7 Chain over raw bytes.** v0.1b hashed hex strings because its log was text. In a binary log
the raw 32-byte values are the natural input; the chain rule is otherwise unchanged.

**C8 Store all seven bits.** d-045 chose "store M, R, D; derive F, S, O where possible" in
principle, with a revisit when the byte layout defines each form. With byte alignment the header
byte has room for all seven bits, so omitting F, S and O saves nothing, while storing them keeps
d-024's guarantee (an earlier derivation without kind information scored 6 of 75). The derivation
still runs and is checked (500). Recommended: the owner confirms d-045 option b for v0.1c.

**C9 Declared steps.** Exact integer amounts need a declared step; inferring scale from data (v0.1b)
cannot work when amounts are stored as integers. Steps are powers of ten (0-18 places), declared
by the unit's pack or by the `step` extra at the unit's birth. Per-kind precision is a separate
unit. Missing step: 412.

**C10 Refs and the Register.** Four tags cover every way to name a thing: already registered, born
here, from a pack, or back within the batch. Register indices follow birth order after the eight
seed kinds, so every reader numbers identically and a name costs one or two bytes.

**C11 Compound groups inside one entry.** BitLedger chains separate records with a continuation
marker and a completeness bit, which leaves a group open across records. Putting the facts inside
one entry makes the group atomic by construction and impossible to split by a seal. Each `to` fact
already balances itself, so no group-level rule is needed. 16 facts fit the link byte's 4-bit fact
index.

**C12 Time anchors (d-038 option b).** Anchors-only (d-020) moves trust to whoever writes anchors.
Option a (roots only) blocks delegated clocks such as a device; option c (anyone) leaves the clock
open to any recorder. Option b follows the `bind` pattern already in v0.1b. Anchors now carry
their recorder so the rule can be checked.

**C13 Move records.** Any non-empty combination of μ, ν, σ is encodable; legality stays with the
v0.1b continuation rules. A reversal's `reason` is optional on the wire so a policy can require
it without changing the format.

## Attempts that failed, and what they showed

1. **Two-pass decoding.** The first decoder read facts first and resolved inheritance after. It
   could not decode a value carried by a move record, because the value's encoding depends on the
   relation, which comes from the cited entry. Rewritten as one resolving pass that tracks each
   position's cell; this is also why references must point back.
2. **Error vector E05** first had a header byte whose role bits did not include `s`, so it failed
   with 123 instead of the intended 125. Fixed the header byte; the vector now tests the
   back-reference rule.

## Measured sizes (from the vectors)

| Entry | Bytes |
|---|---|
| GENESIS with one root | 91 |
| Grant (holder and book born, action list, limit, uses) | 14 |
| Pending payment with `under` link, unit born with step | 15 |
| Settlement (move record, σ) | 4 |
| Meter reading in a batch (two-decimal value) | 5 |
| Birth of a thing with kind and boundary | 7-9 |
| Compound: reported claim plus possible transfer | 16 |

## Open for the owner

- Adopt or change C1-C13 (§11 of the spec).
- Confirm d-038 option b (recorded provisional) and d-045 option b (C8).
- d-003, d-005 and d-037 would be superseded for the binary form when C1, C5 and C6 are adopted.

## Addendum: fuzz testing (later on 2026-12-08)

Added `kernel/v0.1c/tests/test_wire_fuzz.py`: 300 random valid logs decode and re-encode
identically; 3,000 random single-bit flips must all be refused with a WireError; truncations
must be refused or decode cleanly, never crash. It found one defect: the first segment's seal
did not cover the preamble, so the kernel hash in the preamble could be altered undetected.
Fixed in the codec to match spec §2.8; vectors regenerated (hashes and chains changed; content
unchanged). Exhaustive check after the fix: 0 of 67,448 single-bit flips undetected.
