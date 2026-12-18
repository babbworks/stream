# Phase 2-3 rerun after B1-B4/B7 fixes — 2026-12-18, local, no push, NO adoption claim

Kernel fixed in place: `../phase1/kernel/stream_kernel/kernel.py`
(2,154 -> 2,429 lines). Spec candidate unchanged. Second
implementation (`../phase3/second_kernel.py`) untouched — not tuned
to match.

## Fixes

- **B1 authority nesting/revoke.** `_chain_refusal`: a grant minted
  under a covering grant acts only while every ancestor is live
  (not revoked/exhausted/expired) and it still nests inside each
  ancestor as amended. Parent revoke/exhaust/amend-actions kills
  descendants at effect moment; completed acts stand. Amend uses
  clips descendants; amend amount already clipped. Auto-accept
  consent grants nest inside boundary authority and carry
  `parent_gid`; admit checks consent chain. Delegate narrowing is
  the single `_narrows` guard (placement included).
- **B2 duplicate.** Duplicate identity is the act as submitted
  (pre-handler-mutation digest stored and seen, plus final recorded
  form). Fresh identical post/grant refuses 611, same-object
  resubmission 611. Flagged `idempotent_retry` identical retry is
  an accepted no-op (`Verdict.noop`), records nothing, never
  double-produces; retry marker excluded from canonical identity.
  Consequence, declared: a legitimate repeat must carry a
  distinguishing field — identical content is one act. Duplicate
  classes remain owner item F3.
- **B3 totality.** Form checks before digest: kind/phase/stratum/
  roles/data/cites types; canonical digest failure refuses 711;
  `apply` refuses non-Act and has a last-resort 711 net. Malformed
  barrage test: 17 shapes, all refuse, legal act after accepts.
- **B4 explicit-open identity.** Actor 702, board 706, other
  identity roles/fields 704: holder/member/boundaries/kind/unit/
  owner/offer_id/interval key/genealogy/successor/sender/target
  grant/roles s/o/k/src. Scope counterparty/kind/boundary identity
  types checked (OPEN still legal there). Genesis owner null/OPEN
  refuses.
- **B7 precedence.** Kernel reordered to spec §1.6 clause order:
  form, duplicate, coordinate, roles/identity, stratum/derivation,
  board/state (incl. offer liveness), phase/interval/citation
  (bridge phase mismatch here, not form), bridge, time (horizon),
  authority, books/disposition, profile, contact. Category 712
  after authority. Expired covering grant in grant/auto-accept
  refuses 705, not 702. Remaining spec-text incoherences and a
  ready-to-insert amended §1.6: `spec-amendment-b7.md` (586 lines,
  hybrid recommendation; kernel now matches spec order for all
  matrix-modelled families, amendment still owner decision).
- Extras fixed en route: B5 may-`m` omission 704, B6 admit expiry
  clause passthrough 705, B8 projected F=1 verb 500 + act
  BEGIN/END interval discipline, P9 re-revoke 706, P10 consent
  grants die on close/sever, C10 history immutable copy vs caller.

## Tests

- Full suite **149 tests OK** (126 inherited, updated where
  identical-repeat/duplicate and §1.6 order change expected codes,
  + 23 in `tests/test_bfixes.py` attack+legal per fix).
- Mutants: bfixes **11/11**, phase1 **12/12**, bugfixes **6/6**,
  category **11/11**, Phase2 guard mutants **12/12**.
- Vector replay purpose **173/173 modelled, 52/52 full** retained.
  Coordinate family 134/173 pass: B5 may-`m` omission refuses 24
  coordinate acts the old kernel accepted — spec §8.6 decides,
  flagged as declared-break candidate, not hidden.

## Phase 2 rerun — EXIT MET (modelled families)

Runner `run_phase2_rerun.py`, results `phase2-results/`.
Expected derivation rewritten in spec clause order with Phase1/B-fix
semantics declared in the runner (amend standing, category
authority-before-712, act-END 603, admit 705, src identity OPEN
refuses).

- Matrix **9,720/9,720 verdict+code**, 0 raised, precedence
  divergent cells **0** (was 6,096).
- Omission **278/278**, 0 divergences, 0 raised (was 39/17).
- Probes **27/27**, 0 divergences (was 12).
- Interleavings exhaustive 32,768 + seeded 2,000: **0 violations**
  (nested-validity family 1,262 sequences now clean).
- Mutants **12/12 killed**.

## Phase 3 rerun — EXIT NOT MET

Harness `fuzz_harness_rerun.py`, same seeds, second implementation
untouched. Independent-entry primary: **55,000 entries, agree
43,571 (79.22%), divergent 11,429** (was 80.84% / 10,539 — agree
rate fell because B2 duplicate refusal now diverges from the
second implementation's idempotent reading; that is F3, below).
Both-refused clause-mapped agree **29,817/40,215 (74.1%)**, up
from 28,306/40,163 (70.5%) — B7 reorder effect. Sequential
secondary: 61,500 entries, agree 93.92%, divergent 3,742
(was 88.32% / 7,185).

Divergence classification (all 11,429 accounted; none is a new
kernel bug found by this rerun):

| n | class |
|---:|---|
| 4,449 | F4 boundary admission — spec-silent (§8.7 vs posting to unadmitted boundary) |
| 2,804 | F3 duplicate classes — idempotent retry vs 611, spec-silent distinction |
| 1,266 | anchor authority — spec-decided, second implementation incomplete (counted against it) |
| 1,230 | F6 self-consent authority — spec-silent |
| 567 | F1 verb/typed-m census absent from spec — second impl cannot check shapes |
| 289 | F6 record-only sample/strata scope — spec-silent |
| 257 | F6 sample-phase post bridge — spec-silent scope |
| 207 | F6 revoke addressing — spec-silent |
| 195 | F6 grant uses=0 — spec-silent |
| 87 | closure disposition coverage detail — spec-silent |
| 78 | F5 bounded-horizon deadline requirement — spec-silent |

Census rerun `census_rerun.py` -> `census.json`: spec candidate
unchanged, 884 lines, refs resolve, Q1-Q57 traced, refusal codes
named in spec still only 500/611 (F2 open).

## Remaining spec-silent owner items, ranked

1. F1 signature census + Verb Table in spec (gate §16.3).
2. F2 refusal-code table + adopt amended §1.6 (`spec-amendment-b7.md`).
3. F3 duplicate classes by citation identity (idempotent vs 611;
   identical-content repeat needs distinguishing field — confirm).
4. F4 boundary admission for posting / amend §8.7.
5. F6 authority half: self-consent, anchor scope, revoke
   addressing, uses=0, uses-budget accounting (mint consumes
   parent use; child acts do not consume ancestors).
6. F6/B8 phase half: sample/record-only scope per kind/stratum.
7. F5 centre vocabularies + deadline rule + genesis field list.
8. B5 declared break vs coordinate vectors (may-`m` omission).
9. Debit-positive / compound class / mode-in-log (category, prior).
10. F7 wording/severed-in-closure-spectrum tidy.

Phase 2 exit met does not adopt anything: Phase 3 exit requires
zero undeclared divergences, and 11,429 classified divergences
remain until owner items 1-7 are decided and the second
implementation is brought to the amended spec.
