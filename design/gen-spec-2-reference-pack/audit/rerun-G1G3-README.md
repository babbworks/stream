# G1–G3 applied + Phase 2/3 rerun — 2026-12-18, local, no push, NOT adopted

Morgen tapped G1–G3 one at a time, then apply + rerun bulk.
Candidate status unchanged: NOT adopted, no gate passed by text alone.

## Spec candidate
`~/workspace/your_files/gen-spec-2-adoption/gen-spec-2-adoption-candidate.md`
1,284 → **1,339 lines**. Appendix B unchanged, hash re-verified
`b9e71ed52288219db24d2fa651b15554eea7c8f3c7a40b138f1049dc2f4ad7b4`.
- G1 §1.6 clause 7 / §2.2 / §6.3: strict phase every stratum;
  record-only end without live begin refuses 603; reported ended
  fact = sample/instant NOTE, never end phase.
- G2 §2.5: O principal from exactly one named role source per
  relation (to destination_owner, may for/beneficiary/holder,
  is owner, NOTE noted_owner, in member-first then
  boundary_owner); never actor/generic principal; absent source
  or mismatch refuses 500 clause 6.
- G3 §8.1: self-post same (boundary,kind) legal, gross legs
  recorded as submitted, net zero, balance unchanged, judged net
  per (boundary,kind) over whole act; consumes uses, births book,
  Reader marks; reserve-book move is a different key.
- Appendix A G1–G3 trace; §17 narrowed (phase law in clause-7
  exit settled, purpose-kind scope beyond exit still open).

## Kernel (phase1/kernel)
- G1 interval check all strata (was enacted-only; record-only
  bypass closed).
- G2 derive_o `in` member-first; generic fallback abolished.
  One existing test relied on generic `for` for a `to` act —
  updated to destination_owner + generic-refusal assertion.
- G3 self-post net balance judgement (reserve still gross).
- Tests: **176 OK** (169 + 7 new `tests/test_g1g3.py`
  attack+legal). Mutants f1f6 12/12, bfixes 11/11, phase1 12/12.

## Second implementation (phase3/second_kernel.py)
Updated only from amended spec text; kernel not read for update.
G1 end always needs live begin (603 clause 7, item default key);
G2 role-source table at clause 6 (generic principal no longer
read); G3 net-per-key overdraw judgement, gross legs in history.

## Phase 2 rerun — EXIT MET
Runner `run_phase2_g1g3.py` (copy of rerun runner, updated):
F4 vault admitted by in-rule C in matrix/omission/C8/mutant
setups before reserve/post touches it; F6 revoke-standing
expected derivation (grantee/delegated refuse 702, victim
granter is root); G1 expected end refusal every stratum;
M11 mutant anchor updated for G3 code shape.
- Matrix **9,720/9,720 verdict+code**, precedence-divergent 0
- Omission **278/278**, 0 raised
- Probes **27/27**
- Interleavings 32,768 exhaustive + 2,000 seeded, 0 violations
- Mutants **12/12 killed**
First run before F4/F6 expectation updates: 9,718/9,720,
1 probe, 11/12 — all three were runner derivation/setup
staleness, named in runner header, not kernel bugs.

## Phase 3 rerun, same seeds — EXIT MET (independent primary)
- Independent 55,000, seed 20261219: **agree 55,000 (100.00%)**,
  divergent **0** (was 99.79% / 115: G1 75 + G2 33 + G3 7, all closed)
- Sequential 61,500, seed 20261218: agree 99.56%, divergent 272
  (was 99.46% / 335); cascades after first divergence, not the
  exit metric; classes are authority/lifecycle/duplicate echoes.
- Both-refused clause-mapped agree 44,355/52,080 (85.2%):
  verdict equivalence is exact on this corpus, clause identity
  is not — kernel clause strings vs clause numbers limit metric.
- Census: 1,339 lines, refs resolve, Q1–Q57 traced, Appendix B
  hash verified.

## Vector F4 break — disposition proposal (not decided)
Replay unchanged by G1–G3: purpose **127/173**, 17/52 full, all
46 divergences F4 702 expected-accepted (vectors carry no ADMIT
facts); coordinate 134/173 (B5 may-`m` break retained).
Options:
1. **Declared-break row (recommended):** record F4 as declared
   break vs ported vectors, restate purpose denominator as
   127/173 + 46 declared; generate new vectors with ADMIT facts
   for the adoption gate. Honest, no invented facts.
2. Adapter stipulation S8 pre-admitting named boundaries:
   restores ~173/173 but invents admission facts the vectors
   never stated and masks exactly what F4 tests. Not recommended.
3. Rewrite ported vectors with ADMIT entries: new corpus
   version + new hash + trace regeneration; cleanest long-term,
   most work, breaks comparability with PR #128 corpus.

## 32 M=1,D=1 wording — flagged, NOT decided
Inconsistency: candidate/kernel/second say "continuation-only /
not initiable", which implies some continuation path exists.
None is defined: every act at those 32 coordinates refuses 600
at clause 3 regardless of phase, stratum, or citation of a live
begin. Spec §0.2 partly hedges ("not a licence to enact"), but
the label still misleads (it misled in chat; overview shared
with Codex saying "unreachable" was accurate as behaviour).
Options + impact:
A. **Rename to unreachable/not-enactable:** wording only in
   §0.2/§1.6/§2.7/§10.4/Appendix B legend + reach values
   (Appendix B table changes ⇒ regenerate + restate hash),
   kernel/second messages. Zero behaviour change, 96 live stands.
B. **Make continuation-legal:** clause-3 exception citing a live
   begin/pending act; must define citation identity, phase
   pairing, O/roles, authority, digest form; new vectors;
   declared break; both implementations + fuzz rerun; initiable
   count and Appendix B reach change. Real spec change, owner card.
C. **Keep label, add explicit "no continuation path is defined;
   all 32 refuse 600 today":** zero behaviour/hash change,
   ambiguity named but label retained.

## Remaining before adoption claim
Vector F4 disposition (above), 32-position decision (above),
clause-identity equivalence reporting, sequential-cascade
classes, per-verb discriminating vectors, centre pilot,
parity rerun vs current kernel, debit-positive/compound/
mode-in-log, Reader/benchmark gates. G1–G3 text decisions closed.
