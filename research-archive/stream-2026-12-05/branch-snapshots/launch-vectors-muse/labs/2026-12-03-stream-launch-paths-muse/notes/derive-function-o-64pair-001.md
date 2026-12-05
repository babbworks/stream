# 64-pair earn-its-bit test — design (2026-12-03)

**Status: test design for the O rule (accepted as the working O function,
`notes/o-rule-accepted-001.md`, owner 2026-12-03). Analysis only: nothing
here changes the kernel, the reader, the spec, or the corpus.** This note
specifies the test; `notes/derive_function_o_64pair_probe.py` implements
it and generates the entries; `notes/derive-function-o-64pair-results-001.md`
reports the outcome.

## The question (005 §3)

For each of the 64 positions, exhibit a self entry and an other entry
differing only in O, with different calculable consequences (e.g.
authority: a self entry is authorized by the actor's own authority; an
other entry needs a grant). If it passes for all 64, step 9 is strong
(or forced) and the 128 follows the 64. If it fails for some positions,
those positions do not double and are marked invalid (R2-7).

## The grid — and a note on which 64 this is

The 64 cells are **R(2) × D(1) × M(1) × phase(2)** — the act type
(relation + direction + modality) crossed with phase. Encodings verified
from the reader and the spec (not guessed):

- **R** (2 bits, `c>>1 & 3`): `REL = ["in", "is", "may", "to"]`
  (`kernel.py:19`), `REL_INDEX = {"in": 0, "is": 1, "may": 2, "to": 3}`
  (`writer.py:5`). D=0/D=1 are the two directions per relation
  (`labels.json` roots: in enter/exit, is assert/withdraw, may
  allow/revoke, to transfer/reverse).
- **D** (1 bit, `c&1`): direction. For `to`, D=0 is a transfer (src=s,
  dst=o) and D=1 is a reversal of a cited transfer (`kernel.py:957-960`).
  For `is`, D=0 sets a definition, D=1 withdraws it. For `in`, D=0
  enters a member, D=1 releases it. For `may`, D=0 opens a grant, D=1
  revokes a cited grant.
- **M** (1 bit, `c>>4 & 1`): 0 = committed (fact), 1 = pending
  (permission). `labels.json` calls M "pending"; spec §5.7: "pending
  (M = 1): open a pending item … reserve on the `from` book" (for `to`).
- **phase** (2 bits in the header, opens/closes — *not* part of c):
  `PHASES = {"sample": (0, 0), "begin": (1, 0), "end": (0, 1),
  "instant": (1, 1)}` (`header.py:15`), spec §3.1: sample = 00, begin =
  10, end = 01, instant = 11. Effects per spec §5.7: instant/end apply
  the full effect; begin opens an in-progress item; sample adds a
  reading. An `end` cites an in-progress `begin` with the same c (spec
  §5.6, refusal 603 if it does not).

**Grid note (honest):** this is a different partition of 64 from the
derivation's 64. The derivation's 64 (steps 1–8, before step 9 doubles
them) are (F, S, M, R, D) — the 7-bit coordinate c with the O bit
stripped (`c = 64F + 32S + 16M + 8O + 2R + D`, bit views in
`header.py`). Phase is step 10, not part of c. This test's grid is the
*construction* grid: the dimensions you vary when building an entry
(the act and its phase), while F and S are derived from the template
(anchor-relation → F, fact-kind effect class → S) and held identical
within a pair. The results note therefore reports both: the 64
(R, D, M, phase) pairs, and the distinct (F, S, M, R, D) coordinate
pairs those 128 entries cover (computed with the O probe's `position()`,
which is the grid the O probe's 4/64 coverage was measured on).

## The O rule under test (R-based)

The O probe's rule, restated by relation (the task's mapping). The
derive function in the probe reuses the O probe's `derive_f`,
`derive_s`, `_side` and `AMB` (`derive_function_o_probe.py`), and
implements O by R:

| R | O-relevant principal |
|---|---|
| `to` | the legs rule (s→o): wholly inside the owner boundary → 0; spanning → 1. For D=1 (reversal), the legs are the cited transfer's legs reversed. |
| `is` | the owner of the named thing (`o`). |
| `in` | the owner of the enclosed thing (`s`, the member). |
| `may` | the beneficiary / holder (`for_party`). |

Extensions of the O probe's table (recorded as design decisions, not
decisions of the owner): the O probe's table has no `in` fact-kind
(its fallback is the actor) and no revoke/reverse fact-kind. This test
adds: `in` → the enclosed thing's owner (the task's mapping); `may`
D=1 (revoke) → the holder of the revoked grant, carried as `for_party`;
`to` D=1 (reversal) → the legs rule applied to the cited transfer's
legs reversed. For `is`, the task's "named thing's owner" coincides
with the O probe's CREATE rule (the created principal) on this fixture,
because the boundary contains both each owner and the things they own;
the probe asserts this coincidence in its self-tests.

**No-party rule (from the O probe):** if the act's O-relevant party is
not named → Ambiguous (refused, never guessed). All 128 entries name
their O-relevant party, so no entry in this test is expected AMB.

## Per-(R, D) templates

One template per (R, D); M and phase vary the effect (see below). The
actor is `actor:owner` in all 128 entries (the root, whose own authority
covers the owner boundary). The anchor is `log:test` with relation
`defines` (F=0) for `in` and `may`, the named thing with relation
`defines` (F=0) for `is`, and `log:test` with relation `uses` (F=1) for
`to` — matching the O probe's GRANT (defines) and TO (uses) entries.
Quantities are `10.00 EUR` for `to` (as in the O probe's TO entries).

| (R, D) | fact-kind | S | template (self / other) |
|---|---|---|---|
| (in, 0) enter | enclose-membership | 0 | s=member, o=log:test, k=member's kind. Self: member=sensor:temp-01 (owner actor:owner). Other: member=task-83 (owner actor:alice). |
| (in, 1) exit | release-membership | 0 | s=member, o=log:test. Self: member=book:ops2 (owner actor:owner). Other: member=book:acme (owner actor:acme). Member must already be in log:test (setup Struct). |
| (is, 0) assert | assert-property | 0 | s=actor:owner, o=named thing, m="active". Self: o=book:ops (owner actor:owner). Other: o=book:acme (owner actor:acme). |
| (is, 1) withdraw | withdraw-property | 0 | s=actor:owner, o=named thing, m=null. Self: o=book:ops. Other: o=book:acme. The property must exist first (setup Register). |
| (to, 0) transfer | transfer-conserved | 1 | s=source book, o=dest book, m="10.00", k="EUR". Self: ops→ops2 (both inside). Other: ops→acme (spanning). |
| (to, 1) reversal | reverse-transfer | 1 | Cites a setup transfer; legs are the cited transfer's legs reversed. Self: reverses setup #1 (ops→ops2). Other: reverses setup #2 (ops→acme). m="10.00", k="EUR". |
| (may, 0) grant | grant-permission | 0 | s=actor:owner, o=book:ops, k=["record"], for_party=grantee. Self: grantee actor:owner. Other: grantee actor:alice. |
| (may, 1) revoke | revoke-grant | 0 | Cites a setup grant; for_party=the revoked grant's holder. Self: revokes setup #3 (held by actor:owner). Other: revokes setup #4 (held by actor:alice). o=book:ops. |

All `may`, `in` and `is` fact-kinds are representation (S=0); only the
`to` fact-kinds are conserved-effect (S=1).

## M and phase — the effect

Per spec §5.7, applied by the probe's minimal state model:

- **M=0, phase instant or end:** the full effect (post both legs; set or
  withdraw; open or close membership; open or close a grant). A phase
  `end` entry cites a setup `begin` (one per (R, D), positions #5–#12);
  it closes that in-progress item and applies the full effect.
- **M=0, phase begin:** opens an in-progress item (the full effect is
  deferred; the item is recorded in the `inprogress` dict).
- **M=0, phase sample:** adds a reading (recorded in `readings`; no
  change to Struct/Register/Books/Auth). The reading is *about* the
  template's thing, so the O-relevant principal and the authorization
  still apply (reading one's own thing vs another's).
- **M=1 (any phase):** opens a pending item (for `to`, reserves the
  quantity on the `from` book). The phase is carried. Caveat: the
  M=1 + phase=end interaction is under-specified in the spec (a pending
  opening is not a closing); the probe treats it as a pending opening
  with the phase carried but inert, and lists those 8 cells as a caveat
  in the results note rather than silently passing them as full ends.

## The consequence rule (per act)

The state model is four dicts (Struct members, Register, Books,
Auth grants) plus `inprogress`, `pending`, `readings`, applied per spec
§5.7. Each entry is applied to a fresh copy of the setup state, so
entries do not interfere. The consequence is computed by separate
machinery from the derive function (the authority/state model, not the
O rule) — that is the substantive evidence; the O check itself is a
consistency check (see the honesty limit).

| R | consequence (self → other) | how it is computed |
|---|---|---|
| `to` | inside-boundary total unchanged → changes (posting cells); the recorded legs' side, inside → spanning (non-posting cells) | Sum of Books balances of books in the owner boundary, before vs after — for M=0, phase instant/end (the posting cells). Self transfer: 0 (within the boundary). Other transfer: −10.00 (quantity leaves). Self reversal: 0. Other reversal: +10.00 (quantity returns). The authorization does *not* differ for `to` (the actor owns the source book in both), so the inside-total is the consequence, not the authorization. For non-posting cells (M=1 any phase; M=0 phase begin/sample), the quantity does not move yet, so the inside-total is unchanged in both — the consequence there is the recorded legs' side in the pending / in-progress / reading record: self → the legs are wholly inside; other → the legs span the boundary. That is a weaker consequence (a record, not a balance change) and the results note says so per cell. For D=0 the distinguishing leg is the destination (source is inside in both); for D=1 (reversal) it is the source (destination is inside in both). |
| `in`, `is` | authorized by own authority → authorized by a grant | The authorization path: if the O-relevant principal's owner is inside the actor's (owner) boundary → "own"; else the model looks up a live grant in Auth from that owner to the actor over the affected thing → "grant:<id>"; if none exists → "refused". Self must be "own", other must be "grant:*". (Note: this minimal model checks authority over the O-relevant principal's thing; the reader's `in` guard checks authority over the boundary instead. The consequence here is a probe consequence, not a claim about the reader's guards.) |
| `may` | Auth effect's holder is self → is another | A grant is authorized by the granter's own authority in both cases, so the grant-dependence check does not apply. Instead the consequence is who holds the new (or revoked) permission: self → holder actor:owner; other → holder actor:alice. Checked by inspecting Auth after applying the entry. |

## The fixture (setup state)

Extended from the O probe's fixture (`derive-function-o-entries-001.json`):

- GENESIS: log:test. Owner boundary (declared): {actor:owner,
  book:ops, book:ops2, host:build-01}. Roots: [actor:owner].
- Registered: the O probe's set plus **actor:acme** (the O probe's
  owners map names actor:acme as book:acme's owner but does not list
  actor:acme as registered; this test registers it, so the other-side
  principals are known, not AMB).
- Owners: book:ops→actor:owner, book:ops2→actor:owner,
  host:build-01→actor:owner, sensor:temp-01→actor:owner,
  book:acme→actor:acme, task-83→actor:alice. An actor owns itself.
- Books (after the setup transfers): book:ops 480.00 EUR, book:ops2
  10.00 EUR, book:acme 10.00 EUR. (Funded 500.00, then setup #1
  ops→ops2 10.00 and setup #2 ops→acme 10.00.)
- Struct: log:test contains {actor:owner, book:ops, book:ops2,
  book:acme, host:build-01}. task-83 and sensor:temp-01 are not members
  (available for `in` D=0 enter).
- Register: (actor:owner, book:ops)="active",
  (actor:owner, book:acme)="active" (for `is` D=1 withdraw).
- Auth (live grants for the other-side authorizations): G1 actor:alice
  → actor:owner, enclose task-83; G2 actor:acme → actor:owner, enclose
  book:acme; G3 actor:acme → actor:owner, assert over book:acme.
- Setup entries (in the entries JSON under "setup", not counted among
  the 128): #1 transfer ops→ops2 10.00; #2 transfer ops→acme 10.00;
  #3 grant owner→owner over book:ops (for `may` D=1 self revoke); #4
  grant owner→alice over book:ops (for `may` D=1 other revoke); #5–#12
  begin entries, one per (R, D) with M=0, each opening an in-progress
  item (for the phase=end M=0 entries to cite).

## Pass criterion

A pair (one cell) passes only if **both** hold: (1) computed O matches
expected (0 for the self entry, 1 for the other) **and** computed F and
S are identical within the pair; (2) the consequence differs as
specified in the table above (inside-total / authorization path /
effect holder, per R). A cell that cannot be constructed meaningfully,
or whose consequence does not differ, is recorded as a FAIL with the
reason — not silently assumed, forced, or skipped. A failing position
is a finding (R2-7: it does not double), not a bug to hide.

## Honesty limit

The expectations are written from the same rule the derive function
implements, so a pass on check (1) confirms the rule *can* be
satisfied by entries carrying the roles, not that it is true. The
substantive evidence is check (2): the consequence is computed by
separate machinery (the state/authority model) from the derive function,
so a pass shows the O distinction tracks a real difference in
consequences — authorization path, inside-total, or effect holder — not
just a label. What this test does not prove: that the O rule is the
right rule (that is the owner's decision, already made as a working
decision, not a proof), nor that the per-R O-relevant-principal table
is complete (it is extended here for `in`, revoke, and reversal).
