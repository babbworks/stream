# Board lifecycle authority lab

Lab only, nothing adopted, not the kernel. Independent prototype extension model; no PR128 code reused, so not independent clause evidence for PR128 and not a replay of PR113 fixture files as written. It replays F1 corpus S1-S3 scenarios translated by stated mapping.

## Mapping, no invented verbs
Fixture shorthand maps to Verb Table v1 coordinate+phase+roles+grant in lifecycle.py MAP: initiate OPEN c0 begin, spawn NEST c16 begin, grant GRANT c12 instant, reserve RESERVE c22 begin, sample INSPECT c106 sample00, hold LOCK c37 begin, promote ATTEST c10 instant, suspend SUSPEND c33 begin, resume RESUME c32 end, transfer DISBURSE c15 instant, close SEAL c1 end, close_offer OFFER c60 begin (fixture shorthand only), close_accept ACCEPT c6 end, observe NOTE c74 sample, contact SEND c79 instant, cite JOURNAL c66 instant, place PLEDGE c30 begin, admit ADMIT c8 instant.
Unmappable as acts: balance/books-zero derived fold predicates, genealogy derived view, rival merge/no-supremum Reader annotation. Mapping itself is lab proposal requiring owner/spec disposition.

## Results (report.json)
S1 centre/annotation 17/17 steps accepted, 18 entries, byte proxy 879 both, effect digest equal openings kept; centre checks 156 vs annotation 133.
S2 13/13, 13 entries, 624 both, digest equal; checks 99 vs 79.
S3 11/11, 11 entries, 557 both, digest equal; checks 108 vs 92.
Legal sequences do not discriminate centre vs annotation; illegal probes do for horizon.
Probes 18: 15 refused as intended, force-close scoped accepted, offer accepted without closing, rival unmappable. Closure spectrum: offer does not close, accept by owner closes, carry-out under close grant closes, force under scoped force-close grant+typed reason closes and marks forced, no authority/wrong scope refused. Pending gaps recorded in close entry, not absorbed.
F2 ablation: horizon discriminator refused centre / accepted ablated+annotation; reason bogus refused centre / accepted ablated; purpose and pace never checked either mode, demote to annotation unless a legality rule is supplied.
Centre verdict: horizon+reason earn kernel-check candidacy in this lab; purpose/pace annotation; entries/bytes no saving. This does not settle adoption gate: synthetic corpus, invented mapping, no PR113 files, no wire encoding, pace policy absent.

## Check discipline
| check | statement/decision | counterexample | cost | removed |
|---|---|---|---|---|
| horizon expiry | bounded initiation cannot act after horizon, d-107/F1 | act-after-horizon, resume-consuming | 1 compare/act | annotation expiry guess |
| reason relation | spawn reason in closed set | bogus reason ablation | set lookup/spawn | free-text genealogy |
| closure authority | offer/carry-out/force distinct authority paths, owner direction 2026-12-16 | force no scope, close no authority | grant lookup/close | close_offer verb |
| sample effect-free | sample00 posts nothing d-097 | sample takes reserve | amount check | reserve side effect |
| scope explicit | d-112 never silent wildcard | silent-wildcard-scope | field check/grant | wildcard default |
| suspended moves | suspended sample/resume/close only | act while suspended | state check/act | implicit pause |
All other checks reuse decided authority/conservation/refusal rules; lab checks ship nowhere.

## Limits
Synthetic scenarios, stated byte proxy not wire format, mapping unadopted, books simplified, anchor clock is integer lab clock, no crash/fault injection beyond deterministic replay digest, no independent validation. Claude handoff in HANDOFF.md.
Tests: python3 test_lifecycle.py -> 3 tests passed. Evidence: python3 lifecycle.py > report.json.
