# The log records acts, not calculations (2026-12-03)

**Status: owner-stated principle (candidate for P12).** The owner
(2026-12-03): "If we are writing each calculation to the log it would
mean there is a precoded understanding or statement of what that format
should be which undermines our intention to create the logic of the log
and system." This note states the principle and its consequences.
Adoption as P12 in `notes/principles-001.md` is the owner's call.

## The principle

**The log records acts, not calculations.** If we wrote each calculation
to the log, we would need a precoded understanding — a statement,
decided in advance, of what that format should be (what a calculation
looks like in the log: its type, its fields, its encoding). That
precoded format would be a stipulation (an imported structure, decided
outside the unfolding), and it would undermine the intention: to
*create* the logic of the log and system (by the unfolding, from the
monoid through the steps), not to *impose* it by a precoded format.
The precoded format would also create a circle: the log would depend on
the format, the format would depend on the logic, and the logic would
depend on the format — instead of an unfolding (the logic derived from
the acts by the kernel and the derivation).

## What the log records (the acts + the outcomes)

- **Entries (the acts):** GENESIS, transfers, grants, and so on — the
  *what* (the acts that happened).
- **Framing lines:** the preamble (K); the seals (the hash + chain —
  the *outcome* of the seal calculation); the segments; the time anchors
  (the *outcome* — the time); the binds (the pack); the refused lines
  (the refusal code + reason + digest — the *outcome* of a guard
  calculation, recorded so the position counter advances and the same
  digest gets the same receipt).
- These are *outcomes* (data), not *functions* (calculations). The log
  records what happened and the outcomes of the integrity checks — not
  how they were computed.

## What the log does NOT record (the calculations / functions)

- The derive (F/S/O from the roles), the guards (authority), the effect
  (the state updates), the law checks (the 768 comparisons, the
  operation laws), the monoid (the 8 maps, the image), the steps (the
  derivation). These are *performed* by the kernel (per entry, per
  command) and *re-performed* on replay — that is why replay works: the
  calculations are *derived* from the log (by re-running the pipeline),
  not *read* from the log. The log records the acts; the logic is
  derived from the acts.

## Where the calculations live instead

- **In the kernel (the code):** the derive, the guards, the effect, the
  law checks, the continuation bitmask — the *functions*.
- **In the derivation (the math path):** the monoid, the steps, the
  laws — the *logic*, derived from the monoid through the steps.
- **In the Lean proofs:** the *verification* of the logic (the move
  laws, the monoid, the 768) — the proof, not a part of the log.
- **In the trace (Z5.3):** the kernel's event trace — the record of the
  calculations *within a command* — a *view* (rendered on demand) and
  *evidence* (in the lab), not a part of the log. The trace is derived
  (from the replay) and ephemeral (per command). If the trace were
  written to the log, it would be exactly the problem named here (a
  precoded format for the trace, imposed on the log). The lab's evidence
  (`evidence/runs.jsonl`, the `.stderr`/`.stdout` files) records the
  *lab's* work (the test runs) — a different log (the lab's record), not
  the Stream log.

## The test (P11)

Can the logic be derived from what came before (the monoid through the
steps, the acts in the log), or does it need something from outside (a
precoded format)? If it needs a precoded format, it is a stipulation —
and the log must not record it. The log records the acts; the logic is
derived from the acts. The distinction is: the log records *what* (the
acts, the outcomes), not *how* (the calculations, the logic). The *how*
lives in the kernel, the derivation, and the Lean proofs — and is
re-derived on every opening by replay.
