# Case-folding addendum (2026-12-19, d-131 / CASE-01) — supersedes results below

Replay regenerated against the case-folding kernel (main b862ca4 +
CASE-01) with the Phase1 adapter (S1-S7), two adapter corrections
declared here: register slot ids (`1.0.rec`, `seed:item`,
`kernel:time`) map deterministically to core names (`n1-0-rec`,
`seed-item`, `kernel-time`) because slot ids are register ids, not
names, and the closed grammar refuses them as names; a dict-shaped
`extras.src` maps by its id instead of stringifying. Both corrections
verified verdict-neutral on the pre-CASE-01 kernel (identical counts
and divergences, mapped vs unmapped). Vector file sha256
`04d42475e49d7896bb43c712b3a179a5aafeaf8494657f7d2d0a3b4270311d3a`
(N01 retitled, pos3 expectation flipped to accepted under CASE-01;
entry/end digests remain the PR #128 prototype's, not compared, as
below). Results: purpose 126/173 modelled, 17/52 full; coordinate
83/173, 9/52. Against the same adapter on the pre-CASE-01 kernel
(purpose 127/173, coordinate 84/173) the only delta is N01 pos3:
expectation now accepted, verdict still refused — purpose F4 702
(boundary not admitted; the vector carries no ADMIT fact) and
coordinate 712 (kind undeclared; coordinate mode declares no units).
The replay adapter therefore does not demonstrate N01 acceptance;
that is covered by conformance tests/test_case_folding.py. Note the
pre-CASE-01 numbers also moved since the F1-F6 addendum below
(coordinate 134 -> 84) because KIND-01 kind-declaration enforcement
landed after those results were generated; that is not a CASE-01
effect. No adoption claim.

---

# F1-F6 addendum (2026-12-18) — supersedes results below

F4 admitted-boundary posting is a declared break vs these vectors
(no ADMIT facts in the source; boundaries were never admitted):
purpose 173/173 -> 127/173 modelled, 52/52 -> 17/52 full, all 46
divergences F4 702 expected-accepted. Coordinate unchanged 134/173,
30/52 (B5 may-m declared break retained). Adapter NOT tuned to hide
F4 (no S8 pre-admission stipulation). No adoption claim.

---

# Phase1 addendum (2026-12-18) — supersedes results below

Phase1 kernel + adapter stipulations S1-S7 (see replay.py docstring
and ../../README.md): purpose 173/173 modelled, 52/52 full;
coordinate 158/173, 39/52; not-modelled 41, secondary v0.1c
agreement 26/41 purpose. No adoption claim. Text below is the
pre-Phase1 waiver record, kept for provenance.

---
# Vector replay waiver — 52 ported vectors vs kernel v3

Lab only. **No adoption claim**; adoption stays gated on AUD-01..09.
This closes the "vector replay 0/52" gap only to the extent below —
read the denominators, not the headline.

## Source and target

- Vectors: `babbworks/stream` main, PR #128 lab file
  `labs/2026-12-13-gen-spec-kernel-prototype-…-claude/files/experiments/gen-spec-kernel/gen-vectors-ported.jsonl`,
  fetched raw 2026-12-18, vendored here as `gen-vectors-ported.jsonl`,
  sha256 `cb1dd027b4ed7187e3782b978625ea7b513da53e902d45d8d09713065e050ba5`.
  52 lines (50 unique ids: `ported/H01` and `ported/H02` each appear
  twice, from different sources), 213 entries, 214 facts (KR01 entry 1
  carries two facts). A later copy under
  `labs/2026-12-16-lifecycle-validation-o-scope-codex/…` has a
  different hash (`0c671fd0…`); not used — the task named PR #128.
- Kernel: `~/workspace/your_files/kernel-v3-category/stream_kernel/`.
- Run: `python3 replay.py` → `results.json` (per-entry verdicts).

Expectations are per entry: 151 accepted, 21 refused, **41 "not
modelled" in the source itself**. Modelled denominator is therefore
173 facts (152 accepted-expected incl. KR01's second fact, 21
refused-expected), never 214. Vector end digests come from the PR #128
kernel's canonical form and are **not compared**; verdict agreement only.

## Adapter (two modes, both replay 52/52 vectors, nothing skipped)

Actor = entry recorder slot (`extras.rec`), else `s` slot. Genesis
fact → `kind=genesis`, owner = genesis recorder, owner grant OPEN
(stipulation S1: vector roots name a root; the recorder slot is its
only identity). F=1 coordinates → reported stratum, `src` only when
the vector carries it.

- **coordinate**: every other fact → `kind=act, verb=c`, roles from
  slots. No book/authority semantics invented.
- **purpose**: additionally c12 (may/GRANT) → `kind=grant` and
  c6/c14 (to, sokm) → `kind=post`. Declared scaffolding not in the
  vectors: grant actions/scope/placement OPEN (S2; the vector's
  quantity limit has no kernel scope field); post units pre-declared
  at genesis by pre-scanning k slots, unit = `extras.unit` or `"unit"`,
  source slot kind 11 → `outside:<id>` issuance (S3).

## Results

| mode | replayed | pass / modelled | accepted-exp | refused-exp | vectors fully passing* | not-modelled (got acc/ref) |
|---|---|---|---|---|---|---|
| coordinate | 52/52 | 150/173 | 142/152 | 8/21 | 32/52 | 41 (13/28) |
| purpose | 52/52 | 155/173 | 142/152 | 13/21 | 36/52 | 41 (11/30) |

\* over that vector's modelled entries only.

Purpose mode's gain is exactly conservation: overdraw/case-sensitive
book/batch-second-leg/zero-boundary refusals (N01, T02, KB01 pos4,
KB02, KV01) now refuse 703 instead of accepting as bare acts. It adds
no accepted-expected passes — authority is the binding constraint.

## Divergences by clause (purpose mode, 18)

- **702 authority, expected accepted, got refused — 10.** KG01–KG05
  pos6 (c12 is grant *amendment* by granter/holder/stranger; adapter
  maps it to fresh grant, actor holds no grant), P01/P02 c20
  (permission request by the other party), KU01 pos5 (other-side
  post), KR01 pos1–2 (second root born in GENESIS; kernel mints one
  owner grant, second root has no standing).
- **Expected refused, got accepted — 8**, by source family:
  phase/pairing 3 (T04 hold posted twice, T05 reverse twice, KP02
  settlement amount without reason), phase/identity-mismatch 1 (P02
  transfer settling a request), address/derived-bit-mismatch 1 (D01
  stored O vs derived O — adapter does not set `declared_o`; principal
  identity for d-113 derivation is not in the vector format),
  stratum/promotion 1 (E01 reported line recorded twice),
  conservation/one-place 1 (R01 resource in a second place),
  batch/all-or-nothing 1 (KB01 pos3; pos4 passes on balance, not on
  batch semantics — batches are not implemented in the adapter).

Coordinate mode divergences (23) are the same 10 authority refusals
plus 13 expected-refused accepted as bare acts (conservation/balance
4, phase/pairing 3, batch 2, and the four singletons above).

## Unmodelled, named

- **In the source (41 entries)**: move records KM01–KM03 (14),
  context entries KC01 (4), anchor limits KA01–KA03 (6), grant
  amendment tails KG01–KG05 (8), issuer declaration KI01–KI02 (4),
  other-side authority H01–H03 (4), grant-without-unit KU02 (1).
  These were replayed and their kernel verdicts recorded in
  `results.json`, but they count toward no pass rate.
- **In the adapter/kernel mapping**: grant quantity limits and unit
  scope (KU01 passes only until pos5); grant amend/narrow/widen as
  distinct from grant; batch atomicity; hold/settle/reverse pairing
  and continuation identity; d-113 O derivation from principals;
  reported-line promotion/double-record; one-place placement;
  multi-root genesis; permission-request authority (c20).
- **Not compared**: end-state/history/effect digests, clause identity
  for refusals that agree in outcome (e.g. G02 no-genesis and G03
  second-genesis refuse, under kernel clauses 706, not the vector's).

## Reading

Kernel v3 agrees with the ported vectors wherever the vector's
semantics are coordinate form, strata, genesis order, or — under the
declared purpose translation — book conservation. It does not yet
reproduce the vectors' authority, pairing, batch, placement, or
O-derivation refusals, and 41/213 entries were never modelled by the
source. That is the honest waiver position: replayed 52/52, modelled
pass 155/173 (purpose) / 150/173 (coordinate), adoption not claimed.
