# F1–F6 applied + Phase 3 rerun — 2026-12-18, local, no push, NO adoption claim

Morgen tapped F1–F6 one at a time, then apply + rerun Phase 3 bulk.
Status remains adoption candidate, NOT adopted; applying F1–F6
passes no gate by itself.

## Spec candidate
`~/workspace/your_files/gen-spec-2-adoption/gen-spec-2-adoption-candidate.md`
884 → **1,284 lines**.
- F1 Appendix B normative: 128 generated rows (c, verb, F/S/M/O/R/D,
  reach, s/o/k/m, typed class), relation-level, per-verb exceptions
  none evidenced. M=1,D=1 = continuation-only/not initiable (32),
  96 live. Canonical table SHA-256 verified from written file:
  `b9e71ed52288219db24d2fa651b15554eea7c8f3c7a40b138f1049dc2f4ad7b4`.
- F2 §1.6 amended 13-clause order + §10.4 refusal-code table
  (500,600,601,602,603,611,701–708,710,711,712; no 709; codes do
  not identify clauses). Kernel grepped only to list codes, declared
  in §10.4; 602 was in use but absent from kernel CODES (now added).
- F3 duplicate 611 unflagged, flagged idempotent retry accepted
  no-op, legitimate repeat needs distinguishing field (§1.6/§7.2).
- F4 every `to` leg: admitted boundary + covering grant else
  702 clause 10; `outside:<source>` grant-scoped (§8.7).
- F5 closed horizon/reason/suspension vocabularies, bounded/instant
  deadline, GENESIS/opening field list (§3.2/§3.3/§4.2).
- F6 self-consent scoped never unbounded (finite bound), anchor
  grant-scoped root-default delegable, uses=0 refuses 710 clause 4,
  revoke granter/root only, descendants die, completed stand
  (§5.2/§5.4/§5.6/§8.6).
Interpretations assigned where F-text named no code/clause are stated
in spec (uses=0 710/4, F4 702/10, centre form 704/4, self-consent
finite bound, instant/standing-with-review deadline points).

## Kernel compliance (phase1/kernel, README-F1F6.md there)
Fixes: F4 posting/reserve/post_pair admitted-boundary enforcement
(was accepting unadmitted, the 4,449 class); F6 self-consent
admit-only + bounded + counterparty=member (was escalation: bob
self-minted post+issue and posted with no grant), revoke
granter/root under revoke grant; F1 in-`m` typed-if-present 710;
F2 code 602 registered. F3/F5 already compliant.
Tests: **169 OK** (149 + 20 new attack+legal), mutants f1f6 12/12,
inherited harnesses still kill.
Declared consequences: vector replay purpose 173/173 → **127/173**,
full 52/52 → 17/52, all 46 divergences F4 702 (vectors have no
ADMIT facts; declared break, adapter not tuned); Phase 2 matrix
9,720 denominator stale (setup posts to unadmitted vault; runner
expected-derivation needs F4/F6 update before any rerun claim).

## Second implementation (phase3/second_kernel.py)
Updated ONLY from amended spec text; kernel code not read for this
update. Changes: Appendix B VERBS generated from spec table (128,
unknown verb 600 clause 1, cont-only 600 clause 3, relation shapes
incl. may-limit typed class, in-`m` typed); duplicate identity
clause 2 F3; centre vocab/deadline clause 4 F5; consent finite-bound
clause 4 + covering grant clause 10 F6; grant uses=0 710;
anchor grant clause 10 (tick no longer exempt, backwards tick no
longer refused — clock shrink is probe, §9); revoke granter/root +
unknown target identity 702; F4 boundary clause 10 702 before books;
record-only exit clause 7 (sample/non-enacted generic act), sample
post bridge-phase mismatch 600 clause 7; closure disposition exact
born-book enumeration 704 clause 11. Harness adapter declares:
genesis centre fields supplied to mine as kernel adapter supplies;
revoke target_grant addressing supplied to both.

## Phase 3 rerun — EXIT NOT MET (zero undeclared required)
Same seeds. Independent primary 55,000, seed 20261219:
**agree 54,885 (99.79%)**, divergent **115** (was 79.22% / 11,429).
Both-refused 51,972, clause-agree 44,362 (85.4%; clause compared
directly where kernel reports int, else code map — kernel clause
strings limit this metric, F2 codes≠clauses).
Remaining 115, all classified, none F1–F6 text-silent:
- 75 record-only end-without-begin: mine refuses clause 7 interval,
  kernel accepts record-only bypass. Sample/record-only scope §17 open.
- 33 O principal: declared_o with adapter principal, kernel
  unresolvable 500; O role-source detail for `in` acts.
- 7 self-post gross-vs-net balance 703 books detail.
Sequential secondary 61,500, seed 20261218: **agree 99.46%**,
divergent 335 (was 93.92% / 3,742); cascades after divergence,
classes are the above plus state-cascade authority/lifecycle/
duplicate/define_kind/centre echoes — not exit metric.
Census: 1,284 lines, refs resolve, Q1–Q57 traced, Appendix B hash
verified; refusal codes named in prose subset, full table §10.4.

## Remaining before adoption claim
Record-only/sample scope decision (75), O role-source detail (33),
gross/net balance (7), clause-string vs clause-number equivalence
reporting, Phase 2 runner F4/F6 update + rerun, vector F4 declared
break disposition, per-verb vectors, centre pilot, parity rerun,
debit-positive/compound/mode-in-log, Reader/benchmark gates.
F1–F6 text decisions themselves are closed.
