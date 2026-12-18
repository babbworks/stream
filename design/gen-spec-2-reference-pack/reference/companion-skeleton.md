# gen-spec-2 Extended Companion — REGENERATED 2026-12-18

Builder manual, not constitution. Spec (883-line adoption candidate) wins conflicts. Regenerated skeleton + full verb table; worked examples owed.

## Diff closed vs stale 1,381-line companion

- CLOSED: Q42 derivation front matter
- CLOSED: Q43 formal monoid
- CLOSED: Q44 projected fresh-act
- CLOSED: Q45 clause precedence
- CLOSED: Q46 bridge compiles-or-refuses
- CLOSED: Q47 owner under grants
- CLOSED: Q48 incremental digest
- CLOSED: Q49 bounds
- CLOSED: Q50 profile frozen/snapshot
- CLOSED: Q51 centre discrimination-only
- CLOSED: Q52 Genero contracts
- CLOSED: Q53 typed values
- CLOSED: Q54 signature census
- CLOSED: Q55 outside issuance
- CLOSED: Q56 closure all books
- CLOSED: Q57 m shapes
- CLOSED: FND-159/160 declared break
- CLOSED: §8.7 book birth
- CLOSED: §8.8 category algebra

## Constitution outline (from candidate headings)

# STREAM gen-spec-2 — ADOPTION CANDIDATE, 2026-12-18
## 0. Derivation front matter (Q42)
## 1. Constitution: two layers, both primitive (Q1)
## 2. Geometry: the 128 (Q10, Q16, Q18)
## 3. Initiation, boards, centre (Q3, Q4)
## 4. Lifecycle (Q4)
## 5. Authority (Q5, Q13)
## 6. Strata and phase (Q6, Q7)
## 7. Absence, causality, concurrency (Q8, Q17)
## 8. Quantities, books, placement (Q9)
## 9. Time (Q15)
## 10. Canonical form, seals, equivalence (Q11, Q32)
## 11. Variant boards and profiles (Q14, Q35–Q41)
## 12. Reader (Q12)
## 13. Transmission and claims (Q10, Q27)
## 14. Fuse determinations (Q33)
## 15. Migration (Q19, Q23)
## 16. Conformance and audit gate (Q20–Q30)
## 17. Open items, named
## Appendix A — Decision trace

## Verb Table (128 rows, 96 reachable)

| c | verb | R | D | reach | s | o | k | m | typed value |
|---|---|---|---|---|---|---|---|---|---|
| 0 | OPEN | in | 0 | yes | required | required | optional | optional-or-explicit-open | text|digest|enum|ordinal|void|quantity if present |
| 1 | SEAL | in | 1 | yes | required | required | optional | optional-or-explicit-open | text|digest|enum|ordinal|void|quantity if present |
| 2 | CREATE | is | 0 | yes | required | required | optional | required-typed | text|digest|enum|ordinal|void (explicit-open refuses; void is the shape) |
| 3 | SUPERSEDE | is | 1 | yes | required | required | optional | required-typed | text|digest|enum|ordinal|void (explicit-open refuses; void is the shape) |
| 4 | AUTHORISE | may | 0 | yes | required | required | required | optional-limit-or-explicit-open | ordinal|quantity|void limit if present |
| 5 | SURRENDER | may | 1 | yes | required | required | required | optional-limit-or-explicit-open | ordinal|quantity|void limit if present |
| 6 | ACCEPT | to | 0 | yes | required | required | required | required-quantity | quantity int>=1, or typed quantity incl. typed zero (explicit-open refuses) |
| 7 | SPEND | to | 1 | yes | required | required | required | required-quantity | quantity int>=1, or typed quantity incl. typed zero (explicit-open refuses) |
| 8 | ADMIT | in | 0 | yes | required | required | optional | optional-or-explicit-open | text|digest|enum|ordinal|void|quantity if present |
| 9 | RELEASE | in | 1 | yes | required | required | optional | optional-or-explicit-open | text|digest|enum|ordinal|void|quantity if present |
| 10 | ATTEST | is | 0 | yes | required | required | optional | required-typed | text|digest|enum|ordinal|void (explicit-open refuses; void is the shape) |
| 11 | DISPUTE | is | 1 | yes | required | required | optional | required-typed | text|digest|enum|ordinal|void (explicit-open refuses; void is the shape) |
| 12 | GRANT | may | 0 | yes | required | required | required | optional-limit-or-explicit-open | ordinal|quantity|void limit if present |
| 13 | REVOKE | may | 1 | yes | required | required | required | optional-limit-or-explicit-open | ordinal|quantity|void limit if present |
| 14 | CREDIT | to | 0 | yes | required | required | required | required-quantity | quantity int>=1, or typed quantity incl. typed zero (explicit-open refuses) |
| 15 | DISBURSE | to | 1 | yes | required | required | required | required-quantity | quantity int>=1, or typed quantity incl. typed zero (explicit-open refuses) |
| 16 | NEST | in | 0 | yes | required | required | optional | optional-or-explicit-open | text|digest|enum|ordinal|void|quantity if present |
| 17 | UNNEST | in | 1 | no (M=1,D=1) | required | required | optional | optional-or-explicit-open | text|digest|enum|ordinal|void|quantity if present |
| 18 | DECLARE | is | 0 | yes | required | required | optional | required-typed | text|digest|enum|ordinal|void (explicit-open refuses; void is the shape) |
| 19 | RETRACT | is | 1 | no (M=1,D=1) | required | required | optional | required-typed | text|digest|enum|ordinal|void (explicit-open refuses; void is the shape) |
| 20 | REQUEST | may | 0 | yes | required | required | required | optional-limit-or-explicit-open | ordinal|quantity|void limit if present |
| 21 | EXPIRE | may | 1 | no (M=1,D=1) | required | required | required | optional-limit-or-explicit-open | ordinal|quantity|void limit if present |
| 22 | RESERVE | to | 0 | yes | required | required | required | required-quantity | quantity int>=1, or typed quantity incl. typed zero (explicit-open refuses) |
| 23 | BUDGET | to | 1 | no (M=1,D=1) | required | required | required | required-quantity | quantity int>=1, or typed quantity incl. typed zero (explicit-open refuses) |
| 24 | INVITE | in | 0 | yes | required | required | optional | optional-or-explicit-open | text|digest|enum|ordinal|void|quantity if present |
| 25 | SPLIT | in | 1 | no (M=1,D=1) | required | required | optional | optional-or-explicit-open | text|digest|enum|ordinal|void|quantity if present |
| 26 | ALLEGE | is | 0 | yes | required | required | optional | required-typed | text|digest|enum|ordinal|void (explicit-open refuses; void is the shape) |
| 27 | DISAVOW | is | 1 | no (M=1,D=1) | required | required | optional | required-typed | text|digest|enum|ordinal|void (explicit-open refuses; void is the shape) |
| 28 | DELEGATE | may | 0 | yes | required | required | required | optional-limit-or-explicit-open | ordinal|quantity|void limit if present |
| 29 | RECALL | may | 1 | no (M=1,D=1) | required | required | required | optional-limit-or-explicit-open | ordinal|quantity|void limit if present |
| 30 | PLEDGE | to | 0 | yes | required | required | required | required-quantity | quantity int>=1, or typed quantity incl. typed zero (explicit-open refuses) |
| 31 | ALLOT | to | 1 | no (M=1,D=1) | required | required | required | required-quantity | quantity int>=1, or typed quantity incl. typed zero (explicit-open refuses) |
| 32 | RESUME | in | 0 | yes | required | required | optional | optional-or-explicit-open | text|digest|enum|ordinal|void|quantity if present |
| 33 | SUSPEND | in | 1 | yes | required | required | optional | optional-or-explicit-open | text|digest|enum|ordinal|void|quantity if present |
| 34 | CONFIGURE | is | 0 | yes | required | required | optional | required-typed | text|digest|enum|ordinal|void (explicit-open refuses; void is the shape) |
| 35 | UNSET | is | 1 | yes | required | required | optional | required-typed | text|digest|enum|ordinal|void (explicit-open refuses; void is the shape) |
| 36 | REINSTATE | may | 0 | yes | required | required | required | optional-limit-or-explicit-open | ordinal|quantity|void limit if present |
| 37 | LOCK | may | 1 | yes | required | required | required | optional-limit-or-explicit-open | ordinal|quantity|void limit if present |
| 38 | CHARGE | to | 0 | yes | required | required | required | required-quantity | quantity int>=1, or typed quantity incl. typed zero (explicit-open refuses) |
| 39 | DISCHARGE | to | 1 | yes | required | required | required | required-quantity | quantity int>=1, or typed quantity incl. typed zero (explicit-open refuses) |
| 40 | INTAKE | in | 0 | yes | required | required | optional | optional-or-explicit-open | text|digest|enum|ordinal|void|quantity if present |
| 41 | RETURN | in | 1 | yes | required | required | optional | optional-or-explicit-open | text|digest|enum|ordinal|void|quantity if present |
| 42 | GRADE | is | 0 | yes | required | required | optional | required-typed | text|digest|enum|ordinal|void (explicit-open refuses; void is the shape) |
| 43 | DEGRADE | is | 1 | yes | required | required | optional | required-typed | text|digest|enum|ordinal|void (explicit-open refuses; void is the shape) |
| 44 | LICENCE | may | 0 | yes | required | required | required | optional-limit-or-explicit-open | ordinal|quantity|void limit if present |
| 45 | FORBID | may | 1 | yes | required | required | required | optional-limit-or-explicit-open | ordinal|quantity|void limit if present |
| 46 | DRAW | to | 0 | yes | required | required | required | required-quantity | quantity int>=1, or typed quantity incl. typed zero (explicit-open refuses) |
| 47 | TAP | to | 1 | yes | required | required | required | required-quantity | quantity int>=1, or typed quantity incl. typed zero (explicit-open refuses) |
| 48 | REHEARSE | in | 0 | yes | required | required | optional | optional-or-explicit-open | text|digest|enum|ordinal|void|quantity if present |
| 49 | MOTHBALL | in | 1 | no (M=1,D=1) | required | required | optional | optional-or-explicit-open | text|digest|enum|ordinal|void|quantity if present |
| 50 | AUTOMATE | is | 0 | yes | required | required | optional | required-typed | text|digest|enum|ordinal|void (explicit-open refuses; void is the shape) |
| 51 | DEPRECATE | is | 1 | no (M=1,D=1) | required | required | optional | required-typed | text|digest|enum|ordinal|void (explicit-open refuses; void is the shape) |
| 52 | APPLY | may | 0 | yes | required | required | required | optional-limit-or-explicit-open | ordinal|quantity|void limit if present |
| 53 | LAPSE | may | 1 | no (M=1,D=1) | required | required | required | optional-limit-or-explicit-open | ordinal|quantity|void limit if present |
| 54 | ORDER | to | 0 | yes | required | required | required | required-quantity | quantity int>=1, or typed quantity incl. typed zero (explicit-open refuses) |
| 55 | PROJECT | to | 1 | no (M=1,D=1) | required | required | required | required-quantity | quantity int>=1, or typed quantity incl. typed zero (explicit-open refuses) |
| 56 | TRIAL | in | 0 | yes | required | required | optional | optional-or-explicit-open | text|digest|enum|ordinal|void|quantity if present |
| 57 | RECLAIM | in | 1 | no (M=1,D=1) | required | required | optional | optional-or-explicit-open | text|digest|enum|ordinal|void|quantity if present |
| 58 | SPECIFY | is | 0 | yes | required | required | optional | required-typed | text|digest|enum|ordinal|void (explicit-open refuses; void is the shape) |
| 59 | WAIVE | is | 1 | no (M=1,D=1) | required | required | optional | required-typed | text|digest|enum|ordinal|void (explicit-open refuses; void is the shape) |
| 60 | OFFER | may | 0 | yes | required | required | required | optional-limit-or-explicit-open | ordinal|quantity|void limit if present |
| 61 | WARN | may | 1 | no (M=1,D=1) | required | required | required | optional-limit-or-explicit-open | ordinal|quantity|void limit if present |
| 62 | TENDER | to | 0 | yes | required | required | required | required-quantity | quantity int>=1, or typed quantity incl. typed zero (explicit-open refuses) |
| 63 | BILL | to | 1 | no (M=1,D=1) | required | required | required | required-quantity | quantity int>=1, or typed quantity incl. typed zero (explicit-open refuses) |
| 64 | CAPTURE | in | 0 | yes | required | required | optional | optional-or-explicit-open | text|digest|enum|ordinal|void|quantity if present |
| 65 | DISCARD | in | 1 | yes | required | required | optional | optional-or-explicit-open | text|digest|enum|ordinal|void|quantity if present |
| 66 | JOURNAL | is | 0 | yes | required | required | optional | required-typed | text|digest|enum|ordinal|void (explicit-open refuses; void is the shape) |
| 67 | STRIKE | is | 1 | yes | required | required | optional | required-typed | text|digest|enum|ordinal|void (explicit-open refuses; void is the shape) |
| 68 | SHARE | may | 0 | yes | required | required | required | optional-limit-or-explicit-open | ordinal|quantity|void limit if present |
| 69 | RESTRICT | may | 1 | yes | required | required | required | optional-limit-or-explicit-open | ordinal|quantity|void limit if present |
| 70 | LEARN | to | 0 | yes | required | required | required | required-quantity | quantity int>=1, or typed quantity incl. typed zero (explicit-open refuses) |
| 71 | GIVE | to | 1 | yes | required | required | required | required-quantity | quantity int>=1, or typed quantity incl. typed zero (explicit-open refuses) |
| 72 | JOIN | in | 0 | yes | required | required | optional | optional-or-explicit-open | text|digest|enum|ordinal|void|quantity if present |
| 73 | LEAVE | in | 1 | yes | required | required | optional | optional-or-explicit-open | text|digest|enum|ordinal|void|quantity if present |
| 74 | NOTE | is | 0 | yes | required | required | optional | required-typed | text|digest|enum|ordinal|void (explicit-open refuses; void is the shape) |
| 75 | WITHDRAW | is | 1 | yes | required | required | optional | required-typed | text|digest|enum|ordinal|void (explicit-open refuses; void is the shape) |
| 76 | ALLOW | may | 0 | yes | required | required | required | optional-limit-or-explicit-open | ordinal|quantity|void limit if present |
| 77 | BAR | may | 1 | yes | required | required | required | optional-limit-or-explicit-open | ordinal|quantity|void limit if present |
| 78 | RECEIVE | to | 0 | yes | required | required | required | required-quantity | quantity int>=1, or typed quantity incl. typed zero (explicit-open refuses) |
| 79 | SEND | to | 1 | yes | required | required | required | required-quantity | quantity int>=1, or typed quantity incl. typed zero (explicit-open refuses) |
| 80 | STAGE | in | 0 | yes | required | required | optional | optional-or-explicit-open | text|digest|enum|ordinal|void|quantity if present |
| 81 | PACK | in | 1 | no (M=1,D=1) | required | required | optional | optional-or-explicit-open | text|digest|enum|ordinal|void|quantity if present |
| 82 | ESTIMATE | is | 0 | yes | required | required | optional | required-typed | text|digest|enum|ordinal|void (explicit-open refuses; void is the shape) |
| 83 | QUESTION | is | 1 | no (M=1,D=1) | required | required | optional | required-typed | text|digest|enum|ordinal|void (explicit-open refuses; void is the shape) |
| 84 | ASK | may | 0 | yes | required | required | required | optional-limit-or-explicit-open | ordinal|quantity|void limit if present |
| 85 | VOID | may | 1 | no (M=1,D=1) | required | required | required | optional-limit-or-explicit-open | ordinal|quantity|void limit if present |
| 86 | EARMARK | to | 0 | yes | required | required | required | required-quantity | quantity int>=1, or typed quantity incl. typed zero (explicit-open refuses) |
| 87 | SAVE | to | 1 | no (M=1,D=1) | required | required | required | required-quantity | quantity int>=1, or typed quantity incl. typed zero (explicit-open refuses) |
| 88 | SCHEDULE | in | 0 | yes | required | required | optional | optional-or-explicit-open | text|digest|enum|ordinal|void|quantity if present |
| 89 | CANCEL | in | 1 | no (M=1,D=1) | required | required | optional | optional-or-explicit-open | text|digest|enum|ordinal|void|quantity if present |
| 90 | RECOMMEND | is | 0 | yes | required | required | optional | required-typed | text|digest|enum|ordinal|void (explicit-open refuses; void is the shape) |
| 91 | RESCHEDULE | is | 1 | no (M=1,D=1) | required | required | optional | required-typed | text|digest|enum|ordinal|void (explicit-open refuses; void is the shape) |
| 92 | DEPUTISE | may | 0 | yes | required | required | required | optional-limit-or-explicit-open | ordinal|quantity|void limit if present |
| 93 | DEFER | may | 1 | no (M=1,D=1) | required | required | required | optional-limit-or-explicit-open | ordinal|quantity|void limit if present |
| 94 | QUERY | to | 0 | yes | required | required | required | required-quantity | quantity int>=1, or typed quantity incl. typed zero (explicit-open refuses) |
| 95 | REMIND | to | 1 | no (M=1,D=1) | required | required | required | required-quantity | quantity int>=1, or typed quantity incl. typed zero (explicit-open refuses) |
| 96 | ACT | in | 0 | yes | required | required | optional | optional-or-explicit-open | text|digest|enum|ordinal|void|quantity if present |
| 97 | PAUSE | in | 1 | yes | required | required | optional | optional-or-explicit-open | text|digest|enum|ordinal|void|quantity if present |
| 98 | START | is | 0 | yes | required | required | optional | required-typed | text|digest|enum|ordinal|void (explicit-open refuses; void is the shape) |
| 99 | FINISH | is | 1 | yes | required | required | optional | required-typed | text|digest|enum|ordinal|void (explicit-open refuses; void is the shape) |
| 100 | UNLOCK | may | 0 | yes | required | required | required | optional-limit-or-explicit-open | ordinal|quantity|void limit if present |
| 101 | TRIP | may | 1 | yes | required | required | required | optional-limit-or-explicit-open | ordinal|quantity|void limit if present |
| 102 | LOAD | to | 0 | yes | required | required | required | required-quantity | quantity int>=1, or typed quantity incl. typed zero (explicit-open refuses) |
| 103 | EXPENSE | to | 1 | yes | required | required | required | required-quantity | quantity int>=1, or typed quantity incl. typed zero (explicit-open refuses) |
| 104 | ATTEND | in | 0 | yes | required | required | optional | optional-or-explicit-open | text|digest|enum|ordinal|void|quantity if present |
| 105 | DEPART | in | 1 | yes | required | required | optional | optional-or-explicit-open | text|digest|enum|ordinal|void|quantity if present |
| 106 | INSPECT | is | 0 | yes | required | required | optional | required-typed | text|digest|enum|ordinal|void (explicit-open refuses; void is the shape) |
| 107 | REJECT | is | 1 | yes | required | required | optional | required-typed | text|digest|enum|ordinal|void (explicit-open refuses; void is the shape) |
| 108 | CLEAR | may | 0 | yes | required | required | required | optional-limit-or-explicit-open | ordinal|quantity|void limit if present |
| 109 | DENY | may | 1 | yes | required | required | required | optional-limit-or-explicit-open | ordinal|quantity|void limit if present |
| 110 | DELIVER | to | 0 | yes | required | required | required | required-quantity | quantity int>=1, or typed quantity incl. typed zero (explicit-open refuses) |
| 111 | PAY | to | 1 | yes | required | required | required | required-quantity | quantity int>=1, or typed quantity incl. typed zero (explicit-open refuses) |
| 112 | TRY | in | 0 | yes | required | required | optional | optional-or-explicit-open | text|digest|enum|ordinal|void|quantity if present |
| 113 | PARK | in | 1 | no (M=1,D=1) | required | required | optional | optional-or-explicit-open | text|digest|enum|ordinal|void|quantity if present |
| 114 | AIM | is | 0 | yes | required | required | optional | required-typed | text|digest|enum|ordinal|void (explicit-open refuses; void is the shape) |
| 115 | CONDEMN | is | 1 | no (M=1,D=1) | required | required | optional | required-typed | text|digest|enum|ordinal|void (explicit-open refuses; void is the shape) |
| 116 | PETITION | may | 0 | yes | required | required | required | optional-limit-or-explicit-open | ordinal|quantity|void limit if present |
| 117 | UNPETITION | may | 1 | no (M=1,D=1) | required | required | required | optional-limit-or-explicit-open | ordinal|quantity|void limit if present |
| 118 | FETCH | to | 0 | yes | required | required | required | required-quantity | quantity int>=1, or typed quantity incl. typed zero (explicit-open refuses) |
| 119 | FORECAST | to | 1 | no (M=1,D=1) | required | required | required | required-quantity | quantity int>=1, or typed quantity incl. typed zero (explicit-open refuses) |
| 120 | BOOK | in | 0 | yes | required | required | optional | optional-or-explicit-open | text|digest|enum|ordinal|void|quantity if present |
| 121 | RELINQUISH | in | 1 | no (M=1,D=1) | required | required | optional | optional-or-explicit-open | text|digest|enum|ordinal|void|quantity if present |
| 122 | AGREE | is | 0 | yes | required | required | optional | required-typed | text|digest|enum|ordinal|void (explicit-open refuses; void is the shape) |
| 123 | COMPLETE | is | 1 | no (M=1,D=1) | required | required | optional | required-typed | text|digest|enum|ordinal|void (explicit-open refuses; void is the shape) |
| 124 | ASSIGN | may | 0 | yes | required | required | required | optional-limit-or-explicit-open | ordinal|quantity|void limit if present |
| 125 | UNASSIGN | may | 1 | no (M=1,D=1) | required | required | required | optional-limit-or-explicit-open | ordinal|quantity|void limit if present |
| 126 | INVOICE | to | 0 | yes | required | required | required | required-quantity | quantity int>=1, or typed quantity incl. typed zero (explicit-open refuses) |
| 127 | QUOTE | to | 1 | no (M=1,D=1) | required | required | required | required-quantity | quantity int>=1, or typed quantity incl. typed zero (explicit-open refuses) |

## Owed
- Worked examples per section
- Per-verb signature exceptions (none evidenced)
- Reader/Genero implementation guidance refresh

