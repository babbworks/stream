# Serialisation parity starter — proposal only

Status: proposal / gate preparation. Nothing adopted. DC1 parked; no
restatement record. Canonical-or-refused is the working rule (card 7,
d-100); this note scopes proving it, it does not adopt a format.

## What exists

- Canonical end-state serialisation + binary workload (PR104); settlement
  move record 6 bytes, 5 without time delta, 7 if distance >127.
- stream-end-state/2 candidate (PR121): history (only grows) split from
  effect (moves), own digest each; all 52 vector kernels split lossless.
- PR128 prototype: end-state/2 digests, 74/74 vectors replay, strict
  Legal default in lab; scope flaw in auto-accept (A07) under PR138 fix,
  frozen corpus currently 71/74 under provisional scope change.
- Wire costs: unique-target two-byte form only when shared fold selects
  exactly one target; board depth tax about 3 bytes/level (PR105/#113
  proxies, not adopted encodings). FND-113: bare W02 refused 403, valid
  form is +2 bytes.

## Parity work to do

1. **Round-trip:** encode/decode identity on vectors + corpora; every
   non-canonical spelling refused typed, never normalised silently.
2. **Digest parity:** end-state/2 history/effect digests equal across
   centre/annotation and across implementations; openings kept, not
   dropped to force equality (PR132 lesson).
3. **Migration/loss report:** v0.1c -> successor translation lists every
   loss as typed gap (purpose/horizon/pace never invented); declared
   breaks enumerated rule-level, including sample r4b/r5b, strict Legal,
   O rule (d-113), scope absence (d-112/A07, C02/C03 controls).
4. **Depth/lifecycle pricing:** sequence bytes (not per entry) for
   initiate/suspend/resume/promote/close and cross-owner `in` under
   rule C, depths 1–4, focus ambiguity + fallback cost.
5. **Corruption:** single-bit flips in header/signifier refused or
   detected; seal is prefix-integrity only, finality external.

## Recommendation

Canonical-or-refused, end-state/2 as candidate, declared breaks as the
only permitted divergences ("diverges exactly where declared, nowhere
else"). No speed claim without benchmark on gen-spec sequences; PR113
replay numbers are v0.1c lab proxies.

## Gate relation

Adoption gate 5 (serialisation/conformance/migration) stays partial
until round-trip + digest parity + loss report run on legal executions,
not proxies. PR138 scope compatibility is a predecessor for A07/C02/C03.
