# Codex PR 113 F1 fixtures against the gen-spec prototype

## Question
Do the synthetic F1 sector fixtures of PR 113 execute legally on the PR 128 gen-spec prototype, what verdicts do the illegal probes get, are end-state/2 digests equal for centre and annotation, which shapes are unmodelled, and which checks pass the check discipline?

## Read status and limits
Registration is not adoption; nothing adopted. Codex's fixtures are **pricing fixtures, not Stream traces** (its own README says so): proxy records (op selector, board path, varint tags), not decoded gen-spec entries. So this lab does not replay them; it **translates** each entry to the nearest decoded shape the prototype models (rules in `f1_run.py` TRANSLATION, each stated) or records why it cannot, then runs the translation. Verdicts are only as good as those rules. Inputs pinned: PR 113 head `249f448c554fd0bebf003db7c03dd6a8a918d027` (corpus.py 824db7b2e0dd6c97, pricing.py a01a0a7b5b85a48c); prototype modules copied from main 42eec8c (PR 128). The prototype's clause core is the Legal() lab's, so a pass is not independent evidence the clauses are right; v0.1c is not consulted. Translator inventions are named: initial funding of 1,000 units (the fixtures contain none), one unit for amounts the fixtures omit (begin, sample, end, `begin cut`), board to book routing. Not read: PR 113's evidence files beyond the fixtures, its native_*.py consent files, and any Codex discussion after head `249f448`.

## 1. Do the fixtures execute? (legal executions)
**As written: no.** Every scenario starts with board openings (`initiate`, or `alpha` plus `annotate`): the prototype has no board or F2 metadata fact, so the first opening is unmodelled, and the prototype taints the log from there: all later entries are `not modelled`. With a stand-in unmodelled shape at each unmodelled entry the result is 2 accepted entries (genesis and the translator's funding) and the rest not modelled, in all three scenarios and all three forms.

**Projection** (unmodelled entries dropped, modelled ones translated; the dropped entries are listed per row in `f1-results.json`):

| scenario | centre entries | translated | unmodelled (dropped) | accepted | not accepted |
|---|---:|---:|---:|---:|---|
| S1 manufacturing | 54 | 34 | 20 | 33 | `close inspection` (a bare end) |
| S2 research | 53 | 9 | 44 | 8 | `close scan A` (a bare end) |
| S3 settlement | 50 | 35 | 15 | 34 | `close escrow` (a bare end) |

Accepted rows exercise: begin/sample/end cycles with strict phase laws (S1, 8 batches), a pending reserve (S1), plain transfers, an undo of an outflow (S3), bare samples (S2, S3). Unmodelled by operation: board openings (17), `observe` (9+8+8), `promote` (1+8), `contact` (16+1), `grant` (3, scope ordinals), `suspend`/`resume`/`hold`/`close_offer`/`cite`/`balance`. S2 has no quantity-bearing event: only samples and one end reach the kernel, so its legal-execution evidence is nearly empty. Each scenario's final close is a *board finish* with no begin to cite; the prototype reads it as a bare end and does not model it. What a board close is, in gen-spec terms, is open (FND-148).

## 2. Illegal probes (17 in PR 113)
| scenario | probe | how handled | note |
|---|---|---|---|
| S1-manufacturing | act after horizon expiry | unmodelled | no clock, horizon or expiry in the prototype |
| S1-manufacturing | resume after consuming expiry | unmodelled | no clock, horizon, suspension or pace |
| S1-manufacturing | sample takes reserve | built | P-sample-reserve |
| S1-manufacturing | reported defect moves stock without promotion | built | P-stratum |
| S1-manufacturing | child grant exceeds parent | not built | needs grant-chain authoring; the fixture's scope ordinals are not the prototype's counterparty/kind/boundary scope |
| S1-manufacturing | close parent forces child close | unmodelled | closure propagation is unspecified (gen-spec-1) and absent from the prototype |
| S2-research | identical retry counted twice | unmodelled | retry identity is an open decision (card 13); no shape |
| S2-research | rival findings merged without supremum | unmodelled | rivals and supremum are not modelled |
| S2-research | publish reported as enacted | built | P-stratum |
| S2-research | executor exceeds manifest grant | not built | needs grant-chain authoring, as above |
| S2-research | suspended-holding charged horizon | unmodelled | no clock, horizon or suspension |
| S3-settlement | transfer exceeds escrow | built | P-overspend |
| S3-settlement | release without condition grant | not built | needs grant authoring and a condition fact; conditions are unmodelled |
| S3-settlement | foreign member admitted boundary-only | analogue | frozen vector C01 (in-rule C, d-110) |
| S3-settlement | own member placed in foreign boundary | analogue | frozen vectors C01/C02 cover the foreign-owner pairing; this exact orientation is not a separate vector |
| S3-settlement | double settlement identical retry | built | P-double-settle (the settlement of a settled item; 'identical retry' identity is not modelled) |
| S3-settlement | negative book | built | P-negative |

Verdicts of the built probes: overspend refused:6 (clause 6, rule 5.1: not enough available); negative book refused:2 (clause 2, rule 5.3: quantity below 1); double settlement refused:3 (clause 3, rule 8.3-r5: st is not a move from chain state T); sample takes reserve refused:3 (clause 3, rule LAW-COORDINATE: no phase law admits the event coordinate ('sample', 1, 0, 'fresh')) (the legal sample of the same pending item: ok (clause None, rule None: )); reported stratum refused:2 (clause 2, rule 5.3: reported fact without src); in-rule C analogue (frozen C01) refused:4 (clause 4, rule d-110: in act needs both: boundary ok, member NO). The stratum probe is refused by a different check than the one the fixture means (a reported fact needs a source, 5.3), so it shows a refusal, not that stratum separation holds. Six probes (horizon x2, closure, retry, rival, holding clock) are unmodelled; three authority probes are not built (the fixture's scope ordinals are not the prototype's grant scope).

## 3. Digests, centre against annotation
- **Equal** when the unmodelled opening entries are dropped and positions renumbered: centre, alpha-separate and alpha-inline give the same four digests in all three scenarios. This is **by construction** (the projections are identical) and discriminates nothing.
- **Inline annotation equals centre** in every section even with fixture positions kept (same entry count).
- **Separate annotation differs** when the annotation entries keep their positions: `history.items_identity` differs in all three scenarios; `effect.item_state` differs in S1 and S3 (any non-live item: an undone or settled item is keyed by its absolute log position, S3: 48 against 52). S2 has no non-live item, so only history differs. The clock does not differ (the prototype has none). Business outcomes are equal; the effect digest is not, because `item_state` is position-keyed. That is a property of the candidate end-state/2 effect section, found here, not a defect of the fixtures (FND-149).

## 4. Discriminators
No translated fixture row changes outcome or digest when any of the 14 PR 128 checks is switched off (`f1-results.json`, mutation sweep). Only two probe analogues discriminate: `strict:pending-sample` (sample takes reserve) and in-rule C (C01). The fixtures therefore exercise only older clauses (5.1 balance, 5.3 quantity/F source, 8.3 r5 settled item, phase laws for ordinary begin/sample/end). The fixtures contain no grant, so authority, scope and uses checks are untouched.

## 5. Check discipline
This lab adds no kernel check and changes no clause. Its harness assertions (translation rules, taint stand-in, the sweep) are **lab-only and never ship**; the tests (`test_f1_fixtures.py`, 8) name the claim and the counterexample that breaks it. The table lists the PR 128 checks with what F1 adds:

| check (PR 128) | statement | decision | frozen counterexample (PR 128) | F1 fixture rows that change when it is off | F1 probes that change | verdict for F1 use |
|---|---|---|---|---|---|---|
| sample may cite a terminal item (relaxation of a core clause) (sample-terminal) | STMT-041 | d-097 | new/S02 | 0 | none | not exercised by any F1 fixture row or probe |
| strict coordinates: a pending sample (M=1) is refused (strict:pending-sample) | STMT-041, STMT-061 | d-097 | new/S04 | 0 | P-sample-reserve | discriminated by a probe (analogue, not the fixture) |
| strict coordinates: a begin-phase settlement is refused (strict:begin-settle) | STMT-043 | d-097 | new/S06 | 0 | none | not exercised by any F1 fixture row or probe |
| strict coordinates: the end of a pending begin with M=1 and D=1 (a pending reversal) is refused (strict:pending-reversal) | STMT-045 | d-097 | new/S08 | 0 | none | not exercised by any F1 fixture row or probe |
| strict coordinates: a begin-phase undo (the reversal interval) is refused (strict:reversal-interval) | STMT-044 | d-097 | new/S07 | 0 | none | not exercised by any F1 fixture row or probe |
| auto-acceptance scope match (counterparty, kind, boundary) (scope-match) | STMT-241 | d-112, d-110 | new/A02, new/A03, new/A04 | 0 | none | not exercised by any F1 fixture row or probe |
| an auto-acceptance grant is bounded by uses or validity (auto-accept-bounded) | none | d-112 | new/A05 | 0 | none | not exercised by any F1 fixture row or probe |
| in-rule C: standing over BOTH boundary and member (in-rule-C) | none | d-110 | new/C01, new/C02, new/C03 | 0 | C01 | discriminated by a probe (analogue, not the fixture) |
| a grant's use is consumed by the completing act only (uses-at-completion) | STMT-052 | d-096 | new/U01a, new/U01b | 0 | none | not exercised by any F1 fixture row or probe |
| a grant's use is never consumed (STMT-052) (uses-never) | none | none | new/A01, new/A07, new/C02, new/C03, new/U01a, new/U01b | 0 | none | not exercised by any F1 fixture row or probe |
| a sample citing a pending item changes nothing (sample-no-transition) | STMT-041 | d-097 | new/S01 | 0 | none | not exercised by any F1 fixture row or probe |
| an entry commits atomically (copy then one assignment) (atomic-commit) | STMT-011, STMT-287 | d-094 | R1 fault injection | 0 | none | not exercised by any F1 fixture row or probe |
| a batch is all-or-nothing (batch-atomic) | STMT-271 | d-094 | ported/KB01 | 0 | none | not exercised by any F1 fixture row or probe |
| the stored F bit is compared with the derivation (STMT-014) (f-check) | none | none | new/F02 | 0 | none | not exercised by any F1 fixture row or probe |

Shippable-after-the-gate status of each check is PR 128's (statement amendment and declared break still needed); this lab adds no vector. Candidate vectors it suggests, not added: none, because no fixture row discriminates a check. Removed or redundant: nothing removed; the F1 bare `sample` rows duplicate PR 128's S-vectors in what they test and add no kernel coverage.

## Handoff
`notes/handoff-codex-f1-fixtures.md`. Findings FND-147 to FND-151 (ids after PR 113's FND-146; the driver renumbers on collision).

## Failed attempts
- A first translation made `finish` a fresh end for every close and the kernel reported `not modelled`; kept, since that is the finding.
- A first C01 probe pointed at its last entry (accepted); corrected to the refused admission.
