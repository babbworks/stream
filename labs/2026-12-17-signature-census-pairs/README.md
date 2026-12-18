# Signature census lab with pairs crosswalk folded

**Status: proposal/lab only, staged local, no push. Nothing adopted.**
Morgen tap 2026-12-17 19:07 EST; addendum 19:08 EST (Universal Domain
engineering archetypes + Petri/manufacturing nuances). Registration is
not adoption; crosswalk lab 2026-12-09 §6.1 stands: pair/archetype
code meanings do not enter the kernel. This lab tests them as an
optional profile/adapter layer beside a copy of kernel v2
(`stream_kernel/kernel.py` untouched; new `pairs.py`, `petri.py`).

## What was built

- `data/signature-census-128.csv` — 128 positions: verb, F/S/M/O/R/D,
  reachable (96; 32 M=1,D=1 unreachable), s/o/k/m
  required/optional/explicit-open, typed value (Q53), endpoint
  kind-class for `to` positions. Regenerate: `python3 build_census.py`.
- `data/pairs-crosswalk.csv` — 116 many-to-many rows across workbook
  28/56, Pairs 14+42 modes, controls 1110/1111, archetypes 16.
- `stream_kernel/pairs.py` — pair code computed from endpoint
  kind-classes + signed direction (credit book → debit book, crosswalk
  §3 candidate); claimed-code/mode mismatch, unknown category,
  closing/barter claimed as exchange, edge claimed as derived,
  compound without 1111, absent endpoint class all refuse.
  Direction/Status/Completeness → D / held-posted / phase mapping
  tested with inconsistent combinations refusing.
- `stream_kernel/petri.py` — manufacturing nuance checker (below).
- Tests: **25 OK** (`python3 -m unittest discover tests`), **8/8
  mutants killed** (`python3 mutation_check.py`, pairs layer).

## Census denominators, honest

Relation counts 32 each (in/is/may/to); `to` reachable 24/32.
Signatures are **relation-level** (kernel v2 Q53/Q57 rules):
in s/o required, k optional, m optional-or-explicit-open;
is s/o required, k optional, m required typed (explicit-open refuses,
void is the shape); may s/o/k required, m optional limit-or-open;
to s/o/k/m all required, m quantity ≥1 or typed zero, endpoint
kind-classes declared. **Per-verb exceptions: 0 evidenced, 0 claimed**
— the census table exists, per-verb discrimination does not yet.
That is the Q54 gate still open, now with a denominator to fill.

## Pairs layer denominators

14 exchange codes + 1110 correction/netting + 1111 compound; 42
normal/reversal/edge descriptions; workbook 28 rows / 56 phrases
(14 exchange + 4 closing + 4 barter-netting + 6 reclassification);
16 archetypes separate layer. Crosswalk 116 rows, **22
unmapped/conflict**: 4 closing rows have no BitLedger code; 14 edge
cases unmapped as derivation (named profile events only, crosswalk §4:
never infer edge from account types); 0101 and 0111 normal/reversal
conflict app vs workbook (0101 app mixes receivable with deferred
revenue; workbook X06 is liability release) — mode returns unmapped,
never guessed. 1010 app-normal is workbook D, handled explicitly.
Same-category rows (X12–X14, R01/R02/R04/R05): direction/mode are
identity-level conventions, flagged, not derived from categories.

All 7 categories pair into exactly the 28 workbook rows, so "illegal
pair" in this layer means: unknown category, claimed code ≠ computed
code, closing/barter/reclassification claimed as an exchange code,
edge/mode claimed against derivation, compound ≠2 legs without 1111.

## What accounting law is now legality vs annotation

Legality (in this optional profile check): endpoint kind-classes must
be declared; computed pair code is authoritative over any claim;
closing has no exchange code; income↔expense is 1110, not exchange;
mode derives from signed direction or is unmapped; edge is never
derived; compound requires 1111; Direction bit = D; accrued ⇒ held,
paid ⇒ not held; partial ⇒ begin, full ⇒ not begin; sample carries no
paid/accrued status.
Annotation only: pair code itself (derived reading, not stored verb),
archetype label, edge-case name, workbook phrase/frequency, resource
vs record class (orthogonal axis, resource-class lab), balance
convention (signed-posting vs normal-balance — **undecided**, crosswalk
§3; signed candidate assumed here and labelled).

## Universal Domain engineering archetypes (addendum)

Source read: `BitLedger_Universal_Domain.md` §§3–4, 9 (local
bitpads-standard snapshot). Session declares semantics in Layer 1
domain bits: Financial 00, Engineering 01, Hybrid 10, Custom 11.
Engineering reinterprets the same 4 bits as 16 flow archetypes and the
6-bit currency field as quantity type (64 codes: mass, energy, data,
pressure, temperature delta, time, charge, thrust, bandwidth, …,
16–62 user-defined, 63 multi-quantity). Custom extension block (§9.2)
redefines all 16 relationship codes and up to 64 quantity types for
the session, CRC-8 sealed. Conservation claimed across all 16 with
environment/null endpoints for Loss/Generation.

STREAM reading: this is exactly a **profile** in gen-spec-2 terms —
session-open declaration = board opening citing profile hash (Q35);
custom redefinition = authored composed profile, never mid-session
mutation (Q36/Q38); quantity types = kind + canonical unit (Q55),
64-code cap is a wire constraint, not a kernel one; hybrid
disambiguation flag = stratum/profile tag on the act. Archetype
statuses from crosswalk §5: 6 candidate, 9 partial, 1 no direct
equivalent (1111 compound continuation ≠ STREAM compound entry).
Missing vs STREAM: archetypes carry no authority, evidence, phase,
or typed absence; environment endpoint must become explicit
`outside:<source>` with grant-scoped issuance (Q55), not a null node.

## Petri / manufacturing nuances (addendum)

Source: Grobelna & Karatkevich 2021 comparison (registered, not
adopted): PN=(P,T,F), marking, enabled, live/deadlock/bounded/
reversible; places are not positions, tokens are not quantities in
books; deadlock prevention (monitor places/siphons) vs recovery.

| Nuance | Present in STREAM/pairs | Missing / unmappable |
|---|---|---|
| Places vs books | Book (boundary,kind) balance ≈ marking per place-kind | Place identity/state semantics authored per model; no bipartite P/T graph in kernel |
| Tokens vs quantities | Conservation per kind; quantity ≥1/typed zero | Token identity/colour (which part, lot, serial) — quantity is fungible; coloured tokens unmappable without identity layer |
| Transitions vs verbs | Act with guards/refusal ≈ enabledness | Transition is authored event with many inputs/outputs; verb is 1 of 128 positions, single relation |
| Consumption/production, transformation | `to` conserves one kind; archetype 1000 named | Multi-kind consume→produce (raw+fixture→part) is compound/profile law, not kernel; yield ratios undeclared |
| WIP | WIP book balance; begin/end phase; reserve/hold | WIP ageing, queue discipline, lot genealogy — Reader/profile only |
| Scrap/yield | Loss archetype 0100; expense pairs X03/X04 | Yield balance in=good+scrap+ΔWIP+loss not in pairs; tested here in `petri.check_yield` |
| Capacity | Grant limits, reserve | Bounded place (buffer cap) not a book rule; tested here, refuses overflow |
| Timing | Anchors, horizon, phase; archetype time quantity type | Transition duration/cycle time, timed-net semantics — declared only, not kernel-checked |
| Join/split | Compound entry atomicity; distribution/aggregation archetypes 1001/1010 | Join enabledness (all inputs present) as legality; tested here |
| Place invariants | Per-kind conservation (one invariant family) | Weighted multi-kind invariants (monitor places); tested here as profile check |
| Transition invariants | Replay/digest equivalence | Firing-count vectors returning to marking — no analogue; unmappable |
| Deadlock/liveness | Refusal totality; closure/suspension states | No deadlock notion defined; bounded reachable-set check here is Reader-shaped, not proof; liveness beyond bound unclaimed |
| Deadlock prevention/recovery | Guards refuse illegal states at entry | Monitor-place synthesis, siphon control, recovery transitions — design-time, outside kernel |

Executable here (`petri.py`, 6 tests): join missing-input refusal
without mutation, split to good+scrap, capacity overflow refusal,
deadlock detection + bounded reachable deadlocks (bound stated,
completeness flagged), yield balance with declared-loss escape,
place-invariant check. Signature/pair implication: manufacturing
acts need compound `to` legs across kinds with profile-declared
consume/produce ratios — the census `to` signature (one kind, two
endpoints) is necessary and insufficient; pair code per leg still
computes, but cell-level legality (enabledness, capacity, yield)
lives in the profile, exactly where crosswalk §6 puts it.

## Open owner question

Unchanged from Dec 3, now sharper: are pairs needed once the kind
system derives them, or is the pair table the provable form the kind
system must produce? This lab shows derivation works for 12/14 codes'
modes and all 28 rows' codes, with 0101/0111 conflicts and edge cases
as the residue a pure derivation cannot settle. Same question for
archetypes vs profiles, and whether deadlock is a defined STREAM
question (Petri comparison Q1/Q2, still open).

## Gaps

Per-verb signature exceptions unevidenced; balance convention
undecided; signed-posting candidate unadopted; same-category
direction conventional; petri checker is a toy net (no coloured
tokens, no timing semantics, bounded BFS); no vector replay; kernel
v2 integration is beside-copy only, `check_to_pair` not wired into
`Kernel.apply`; mutants cover pairs layer only.
