# O-function probe — results (2026-12-03)

**Status: probe results, not decided.** B is a leaning (owner,
2026-12-03), not a decision. This note reports the probe specified in
`notes/derive-function-o-001.md` (this lab), implemented in
`notes/derive_function_o_probe.py` (this lab), run over the 20
constructed new-form entries in
`traces/derive-function-o-entries-001.json` (SHA-256
`ea5430208980696439a2e53c2fd14eeeb6dd35a534f0cc2827f51e01a26cc51d`). The
per-entry table is `traces/derive-function-o-results-001.csv` (this lab,
20 rows). Evidence run `20261203T171513659525Z` (exit 0, 13 self-tests
pass). Analysis only: nothing here changes the kernel, the reader, the
spec, or the corpus.

## Headline

The per-act O rule recovers O on **20 of 20** new-form entries, with 0
wrong and 0 ambiguous. The C1 failure mode is fixed: O14 (NOTE about
host:build-01 with the noted work's owner named) comes out O=1 correct
— where the B probe's honest run gave O=0 WRONG — and O15 (the same
NOTE with the owner unnamed) comes out O=AMB, a correct refusal that
never guesses. C2 (O19: S=1 from the act effect class, ignoring the kind
field) and C3 (O20: F=0 from the anchor being the log, O=AMB correct
refusal) pass.

## Counts

Per-entry fully correct (all three bits), per-bit correct / ambiguous /
wrong:

| Run | Fully correct | F | S | O |
|---|---|---|---|---|
| O probe (20 new-form entries) | **20/20** | 20 / 0 / 0 | 20 / 0 / 0 | 20 / 0 / 0 |

No entry is wrong on any bit. No entry is refused where an answer was
expected (all expected AMB are matched by computed AMB: O03, O08, O15,
O20).

## Coverage — the earn-its-bit test is 4/64

Positions exhibited (from expected bits): 11 —
[2, 4, 10, 12, 68, 74, 76, 90, 98, 102, 110]. Self/other pairs
(positions differing only in the O bit): **4/64** — [2, 4, 68, 102].
Positions with one O only: 3 — [74, 90, 98]. The full 64-pair
earn-its-bit test is follow-on work; this probe states its coverage and
does not pretend otherwise.

## What this proves and what it does not

**It proves:** the O rule is implementable and self-consistent on
entries that carry the roles it needs. The per-act definition of the
O-relevant party plus the no-party refusal eliminates the C1 wrong-bit
failure mode: the rule refuses where the old rule guessed. The TO legs
rule, the respondent rule, the grantee rule and the CREATE rule all fire
as specified on the constructed entries.

**It does not prove:** that the O rule is right. The expectations were
written from the same rule, so a 20/20 match confirms the rule can be
satisfied, not that it is true. This is circular for F in particular:
the anchor-relation → F mapping is both the rule and the expectation.
The independent evidence for F is the B probe's C1, where the relation
genuinely decided F when supplied. The O rule's correctness — including
the probe assumptions (the relation → F mapping; AMEND's O-relevant
party is the actor; the owner boundary is the GENESIS declaration) — is
the owner's decision. The probe shows the rule CAN be satisfied by
entries carrying the roles, which the old corpus could not.

## The 005 correction

`notes/owner-direction-batch1-005.md` §3 stated the O function as
"O = 0 (self) iff the affected thing (`o`) is inside the actor's
ownership boundary." That formulation is **corrected**: the comparator
is the owner boundary declared in GENESIS (not the actor's boundary),
and the input is the O-relevant principal determined per act (actor,
else grantee `for`, else subject-if-principal; the TO legs rule; the
respondent / concerned-party / noted-work-owner rules for QUERY / ACK /
NOTE). The affected-thing formulation was a simplification that differs
from the B spec in both the comparator and the input. The 128-from-64
claim stands in the corrected form: the doubling is a function of
(O-relevant principal, owner boundary, legs) — the operands — and the
earn-its-bit coverage so far is 4/64.
