# STREAM gen-spec-2 — deep analysis

2026-12-17. Proposal only; nothing adopted. Adoption gated AUD-01..09 or named waiver.
Sources: amended gen-spec-2 (457 lines, Q35–Q41 in §11), extended companion (1,381 lines),
kernel lab (1,039 lines, 31 tests, 4/4 mutants), answers Q1–Q41, audit program.
Citations: G§ amended spec, E§ extended, Q answers, K kernel.

## Executive findings, weak spots first

1. **Origin missing.** Mark/distinction undefined; GENESIS labelled, not derived. Two primitive
   layers (Q1) cannot also be one derivation. Monoid asserted, not defined (no carrier/op/identity).
2. **Bridge does not exist yet.** Kernel dispatches invented kind strings (`close_offer`…),
   verb optional — exactly the fixture-verb failure E§2.4 warns against. No Genero operation
   has a normative discipline compilation yet.
3. **Projected stratum leaks.** Three strata, one-bit F, encoding open. Verified probe:
   projected auto_accept creates real grant; projected initiate creates real board.
4. **Owner is unauthenticated superuser** in kernel; actor is bare string. Spec never states
   owner-bypass rule. Auto-accept provenance act never enters history.
5. **Lifecycle guards missing (verified probes):** stranger close_refuse, stranger end interval,
   severance into itself destroys books, child with no profile under profiled parent accepted
   (Q37 escape via omission), promotion of nonexistent target succeeds, marker-only promotion.
6. **Expiry/freshness/consent numerics declared, never enforced.** Horizon deadline optional =
   omission-as-wildcard. Anchor scope unbounded. Profile added_refusals never evaluated.
7. **Performance: legality nearly free, canonical JSON is the product.** Fold ~43µs/entry,
   ~23k entries/sec lab proxy; canonicalisation ~90% of fold time. Seal/history-digest O(history)
   per call → quadratic at cadence; spec must state incremental construction.
8. **Books:** exactly half reachable positions force m; quarter posts quantity ≥1. Outside
   minting unlimited by naming; typed value undefined; kernel Books decoupled from coordinates.
9. **Refusal-clause precedence unspecified** — equivalence requires same clause, no total check
   order in spec. Kernel has an order; spec does not own it.
10. **Centre/O/profile truth are labelled bets:** centre not empirical, O beneficiary stipulated
    FND-159 open, narrower/homomorphism author-asserted, kernel checks citation only.

Bottom line: sound as chosen constitution with derived arithmetic and disciplined crossings;
unsound only where it speaks as single elementary derivation. Print stipulations at exact joints.

---

# Part A — Unfoldment spine and constitution

## A.1 Derivation step by step
Tags: FORCED / CHOSEN / STIPULATED / DERIVED / OPEN.

0. **Mark/distinction [STIPULATED/missing].** E§2.6 shorthand only. Reconstruction
   distinction→boundary→in is plausible; is/may/to do not follow from one distinction.
1. **GENESIS [CHOSEN/STIPULATED].** Opening fixing owner boundary, policy, seal cadence;
   O=⊥, O comparator = GENESIS owner boundary. First self-authorising opening forced by
   append-only fold; who/fields/authentication/root binding not fully stated. O/grants cannot
   precede it. Second GENESIS must refuse.
2. **Axes [STIPULATED]** F,S,M,O,R(in/is/may/to),D (G§2.3/E§3.3). Minimality unproved,
   96 live, test S hardest. F/S/O values derived from roles and checked; axis meanings stipulated.
   F stored+checked d-111 (src-stripped reported grant laundering). O beneficiary stipulated.
3. **Coordinate [FORCED given axes]** c=64F+32S+16M+8O+2R+D, 128 positions. Bit weights chosen,
   then constitutional. M=1,D=1 unreachable (32), 96 live. 768 continuations evidence; rule not
   stated elementarily in G/E — cannot regenerate from G/E alone. Names chosen, coordinate identity.
4. **Phase [CHOSEN]** sample00/end01/begin10/instant11, 512 forms. Sample purity strict Q7:
   posts nothing, no reserve, settles nothing, consumes no use, any stratum. Authority at effect
   moment meaningless until phase fixed; check order must be spec-owned.
5. **Strata [CHOSEN, encoding OPEN]** enacted/reported/projected; promotion sole crossing,
   enacted act + authority + same relation/class + adjust+reason + once. Strata checked before
   authority effect or reported grant spends as enacted.
6. **Authority [CHOSEN]** fail-closed matrix, only narrows, in-rule C, explicit scope,
   absence never wildcard, consent mechanics kernel/numerics profile, anchor scoped.
   Books/initiation/closure before grants collapse into unguarded shapes (FND-157 seven).
7. **Books [CHOSEN + stipulated key/units]** conservation, (boundary,kind) canonical units,
   placement main/ancestor/board, posting above authority refuses, closure disposition mandatory,
   balance/genealogy/rival Reader views. Invariant: sum over boundaries incl. outside:<source>
   invariant under posting; reserve moves, never creates.
8. **Initiation/centre [purpose CHOSEN primitive]** child board new 128, authority attenuates,
   horizon+reason kernel, purpose+pace annotation digest-bound profile-promotable. Horizon shapes
   and reason relations stipulated vocabularies. Recognition→meaning sketch only.
9. **Lifecycle [CHOSEN]** open/suspended/closed/exhausted, suspension≠closure, no resurrection,
   consuming/holding declared, closure offer/carry-out/scoped-force+typed-reason. Disposition
   checked before state flip, atomically — kernel offer-mutation bug shows failure.
10. **Profiles [CHOSEN Q35–Q41]** hash identity opening-final, one per board authored composition,
    child same-or-narrower/severance, typed params explicit no defaults, promotion
    bridge+loss+vectors+cost, contact homomorphism-or-refuse receiver admission, anyone authors
    vectors required registry never deletes. Hash algorithm/canonical form open.
11. **Canonical/digests/Reader [CHOSEN]** canonical-or-refused, split history/effect digests,
    seals irreversible prefix-only, equivalence verdict+clause+digests+loss, Reader derived/labelled.
12. **Working program** = steps made executable in one order, refusal total, commit atomic.

## A.2 Stream-init in elementary C-like form

```c
typedef unsigned char u8;
enum { R_IN=0,R_IS=1,R_MAY=2,R_TO=3 };
enum { PH_SAMPLE=0,PH_END=1,PH_BEGIN=2,PH_INSTANT=3 };
enum { ST_ENACTED=0,ST_REPORTED=1,ST_PROJECTED=2 }; /* encoding OPEN */
static int coord(int F,int S,int M,int O,int R,int D){return 64*F+32*S+16*M+8*O+2*R+D;}
static int reachable(int c){return !(((c>>4)&1)&&(c&1));} /* M=1,D=1 unreachable */

typedef struct {int code; const char *clause;} Verdict; /* 0=accept */
typedef struct Act {int kind; /* MUST compile via bridge to c+phase+roles+grant */
  int c,phase,stratum; const char *actor,*board_path,*grant_id;
  const char *s,*o,*k; long m; const char *src,*beneficiary;
  int declared_O; /* -1 bottom else checked */
  const unsigned char *canonical; int canonical_len;} Act;
typedef struct Board {const char *path,*owner_boundary; int state;
  int horizon,reason_relation; const char *purpose,*pace; int suspension_mode;
  const char *profile_hash; /* params, placement, books, offers, intervals, clock */} Board;
typedef struct Kernel {Board boards[MAX]; int n_boards;
  unsigned char history_digest[32],effect_digest[32];} Kernel;

Verdict stream_init(Kernel*k,Act genesis,Act root[],int n){
  memset(k,0,sizeof*k);                 /* empty fold */
  Verdict v=apply(k,&genesis); if(v.code)return v;
  for(int i=0;i<n;i++){v=apply(k,&root[i]); if(v.code)return v;}
  return accept("init folded");}

Verdict apply(Kernel*k,const Act*a){
  Verdict v=check_all(k,a);             /* pure, writes nothing */
  record_verdict(k,a,v);                /* totality */
  if(v.code)return v;                   /* no half-apply, no use consumed */
  commit(k,a); append_history(k,a); recompute_digests(k); return v;}

Kernel replay(const Act*log,int n){Kernel k;memset(&k,0,sizeof k);
  for(int i=0;i<n;i++)apply(&k,&log[i]); return k;}
```

Proposed canonical check order (AUD-02 must pre-derive; G/E do not state it):
form/canonical → duplicate → coordinate/reachable → roles/strata → F/S/O derivation →
board/state/no-resurrection → phase/end-without-begin/sample-purity → authority at effect
moment → books/conservation → profile → contact homomorphism → accept legal in both layers.

Named functions spec still owes elementary definitions: derive_O (beneficiary stipulated),
authority matrix cells, conservation unit registry, profile canonical/hash, homomorphism proof,
address monoid composition, per-verb signatures, refusal taxonomy.

## A.3 Constitution census (summary)
Missing primitive: mark. Stipulated: GENESIS, axes, horizon/reason vocabularies, roles pattern,
books key/units, recognition→meaning. Chosen: two layers, bridge, names, phase, sample purity,
F stored, strata, absence, authority, in-C, scope, anchor, conservation, initiation, centre,
lifecycle, closure, profiles Q35–41, canonical, digests, seals, Reader, equivalence, fuse,
check discipline, audit gate. Derived: coordinate/128/512 arithmetic, F/S/O values per act.
Evidence not proof: generator 128/768/16, Legal 52/3192/1043 declared breaks, centre pricing
5–13% vs 20%, F1 translations synthetic, interleavings 30, depth ~3B/level experimental.
Open: monoid op, projected encoding, check order, bridge records, profile hash/canonical,
wire encoding, refusal taxonomy, centre, O/FND-159, axis minimality.

## A.4 Bridge loss priced
Purpose→discipline: bridge record + vectors; purpose/pace demoted annotation; balance/genealogy/
rival unmappable. Annotation→profile legality: vectors both ways, base-legal becomes refused.
Reported→enacted: +1 act authority adjust/reason once-state, history retained. Name→coordinate:
connotation lost, never merge by name. Possible→fact: new act, 32 positions unreachable.
Begin→end: interval state, samples summarise. Parent→child: opening record, depth tax.
Severance: books transfer, genealogy, identity/address loss in kernel shape. Contact: map proof
burden sender, strict receiver refuses visibly. Closure offer: 2 acts vs 1 carry-out/force,
disposition per book. Kernel→Reader: recompute, labels mandatory. Log→wire: matched-sequence
pricing only, two-byte unique-target only. Migration: declared-break register, unmodelled≠agreement.
Seal: reversibility destroyed, prefix integrity only.

## A.5 Stipulation wearing derivation clothes
Generative unfolding (rule unstated), monoid-managed (undefined), authority attenuates because
carved (metaphor until function+proof), recognition→meaning (sketch), centre split (bet),
O derived-and-checked (beneficiary stipulated), homomorphism/narrower (citation-checked),
fuse layer placement (decision not proof), kernel string kinds wearing bridge clothes.


---

# Part B — Performance choices priced and measured

Lab proxy only. Machine AMD EPYC 9D25 shared VM, Python 3.12.3, single-thread, median reps,
GC disabled in loops, unique counters, accepted verified. Benchmark gate not passed (Q27).

## B.1 Measured
Replay incl deepcopy: 10 entries 0.72ms, 100 6.59ms, 1k 65.0ms, 10k 664.7ms (~66µs/entry).
Fold pre-copied: 1k 43.1ms, 10k 433.1ms, ~23,100 entries/sec, linear. Act after 50k prior
same as after zero. Deepcopy adds ~17µs/entry lab harness. Memory 10k: 11.0MB current,
~1,100B/entry retained. Canonical history ~205B/entry mix; effect state 369B small.

Per-act median µs: unlisted refused 2.2; missing role 23.3; stranger 27.2; sample 36.5;
anchor 39.4; admit in-C 41.8; auto-accept 43.5; owner act 46.0; non-owner grant 49.4;
post owner 47.2; reserve 51.2; grant explicit scope 58.9–63.5; contact 83.5–84.9;
genesis no profile 51.5, profile 2 params 95.9, 10 params 183, 50 params 619.6
(lab embeds profile document, re-hashes; spec-shape cheaper). Begin+end 76.3/pair.

Digests: history O(history) 15–18µs/entry recomputed; effect O(state) 28µs small,
1.88ms 100 boards+grants, 15.5ms 1000 boards. Seal O(history): 153.9ms at 10k.
Sealing every 256 with from-scratch digest ≈2.9s cumulative by 10k, ~293s by 100k vs
fold 0.43s/4.3s — quadratic hazard. Incremental hash chain makes seal O(1) amortised;
spec must state construction. Profile hash recomputed every access 22.4µs (2-param),
214µs (50-param), never cached; profile mutable aliasing violates Q35 finality in lab
(mutating schema after opening changes hash/digests — verified). Canonical parse 21µs
vs json 4.9µs; SHA256 193B 0.84µs. Ablation: canonicalisation ~90% fold time
(43.3→3.8µs/entry with constant). Legality nearly free; canonical JSON is product.

Depth flat in lab because depth unimplemented (path=id, placement label, no ancestor walk).
Full path per entry would tax bytes: depth64 +245B/act, depth256 +1,169B. Prior ~3B/level
wire claim neither confirmed nor refuted. Grant scans linear: act matching grant last of
1001 grants 91.1µs vs 47µs; stranger refused scan 63.6µs — DoS-shaped, index by
(board,holder)/(board,kind) removes; spec neither forbids nor requires index.

## B.2 Choices priced (checks/bytes/author-steps/state → removes)
- Authority matrix: +3.4µs non-owner, grant-id bytes, grants state → removes assumed authority FND-157.
- Explicit scope: 0.32µs validate, 85B scope, 5 fields → removes A07 wildcard, exactly 1/27. Cheapest safety.
- No defaults: ~25B/param, every opening → removes replay default-resolution. Author price, not CPU.
- Canonical-or-refused: parse 4.3× lab, 0 extra bytes → removes spelling disputes. Bytes-native wire collapses to hash received bytes.
- Split digests: 64B raw pair, effect serialisable → removes same-acts vs same-outcome conflation.
- Profile hash opening: +136B lab opening, registry permanence, upgrade=reinitiation → removes silent rule edit.
- Contact homomorphism: contact ~84µs mostly hash recompute; proof unpriced/unimplemented → removes lax→strict laundering, citation only.
- Centre: 120B genesis fields, per-act ~0 → removes horizonless purpose acts; decide gate on discrimination not cost.
- Explicit-open: +10B/field lab JSON, author steps → removes absence-as-wildcard. Wire presumably 1 tag.
- In-rule C: second grant/consent, scan risk → removes one-sided admission holes.

## B.3 Two-byte transmission structure
16 bits; position+phase 9 bits; signifier threshold on candidate-set size, not probability,
if shared fold indexes candidates. Uncoordinated floor (255/256)^(K-1): K6 .981, K16 .943,
K32 .886, K64 .782, K128 .608. Expected length 2p+F(1-p): p.9 F4/6/8 →2.2/2.4/2.6B;
p.5→3/4/5B; p.25→3.5/5/6.5B. Missing input candidate-set distribution by family/depth
from pilot log. Lab canonical acts 169–342B JSON, no wire evidence.

Weak spots: canonical paid twice, history/seal quadratic, profile hash uncached+mutable,
grant scans, depth/placement/attenuation unimplemented, homomorphism citation, genesis
embeds document, retained state unbounded no snapshot/prune, signatures relation-only floor.

---

# Part C — Architecture and operation

Genero premise from brief; no Genero source in files, Genero shapes derived guess spec-consistent.

## C.1 Placement
Kernel: geometry, canonical, addresses (unimplemented), fold/digests, refusal, authority,
in-C, scope mechanics, consent mechanics, strata/promotion, phase, absence, conservation,
placement declaration, lifecycle, horizon/reason, anchor scope, profile citation checks.
Profile: consent/freshness numerics, thresholds, purpose/pace promotion, parameter values.
Reader: balances/genealogy/rivalry/contact-history/topology, labelling, registry index, search.
Genero runtime: hold fold one writer/board, act composer/bridge compiler (missing), scheduler,
notifier, adapters, Reader/indexer, transport/store, identity/auth, predicate evaluator,
seal witness. Outside irreducible: GENESIS trust root, physical truth/attested sensing,
worker competence/honesty, wall-clock truth, finality, review judgement, legal authority,
execution, RT/safety.

Dissolved: audit log, ACL service, workflow state DB, ledger store, config versioning,
join-barrier state, idempotency partially. Forced: scheduler, notifier, executor/dispatcher,
reporters, Reader/UI labelling, registry/resolver, homomorphism tooling, transport/offline,
identity/keys, predicate evaluator, witness.

Board runtime shape: root→programme→dispatch boards→worker child same-or-narrower;
review acts not board by default; severed explicit. Granularity owner question:
board-per-dispatch clean authority/budget/horizon vs depth/opening cost; board-per-programme
shadow-state risk. Adapter contract: stratum honesty F1 claims src required, no invented verbs,
explicit everything, authority at effect moment handle clause, samples free not invisible,
clock/worker fold+grant not instruction channel, work product digest outside.
Clock actor: named principal, anchor scope rate/max-jump/validity, scheduler notices expiry
and composes acts, reversed anchor Reader unsupported. Predicate evaluator: bounds closed
kernel forms in profile; quality judgement recorded GRADE/ATTEST; never Genero-evaluated legality
without evaluator identity in hash.

## C.2 Name traps
M=1,D=1 unreachable: QUESTION c83, BUDGET c23, COMPLETE c123, UNASSIGN c125, CANCEL c89,
EXPIRE c21, PARK c113, SPLIT c25, QUOTE c127 — no unassign/cancel/expire own verb.
ACCEPT c6 book act not consent. JOIN c72 F1 enrolment not join barrier. ASK/QUERY F1.
ASSIGN c124 F1 confers no authority. REJECT c107 F1 not enacted verdict. SEAL c1 ≠ d-093 seal.
NOTE c74 O1 vs JOURNAL c66 O0. RETURN c41 enclosure not result.

## C.3 Procedures
Dispatch-review-join: ASK c84/QUERY c94 reported question → RESERVE c22 own/PLEDGE c30 other
(O mismatch 500) → GRANT c12 explicit scope, DELEGATE narrows → ASSIGN c124 reported,
ADMIT c8 in-C both authorities → work outside, sample progress (611 identical repeats) →
return NOTE/INSPECT/FINISH/SEND reported citing dispatch+digest → review GRADE c42/ATTEST c10
enacted, DISPUTE reject → enact fresh acts/promotion, settlement CREDIT/DISBURSE/ACCEPT/SPEND
book-correct → join co-cause citing all returns, rival no supremum, completeness Reader
predicate scheduler watcher → seal bind d-093 witness outside.
Closure: offer OFFER shape closes nothing; accept no verb, without offer 706, disposition
mandatory; refuse recorded board open (kernel unauthorised defect); carry-out close grant;
force scoped+typed reason+Reader mark, owner bypass blurs distinction. Parent closure
offers to children, orphans legal Reader-tracked.
Severance: SPLIT unreachable; kernel successor+transfer+genealogy, identity dies, defects
self-severance/closed successor/profile unchecked. Identity continuity owner question.
Contact: sender hash+map+loss, receiver admission, then receiver ADMIT/post citing contact;
kernel omits sender hash pass, citation only, no effect. Refusal is mechanism, surface never route around.
Promotion: sole crossing spec, kernel marker no effect target unchecked — procedure does not
complete; fresh enacted act citing material legal pattern meanwhile.
Suspend/resume: mode+deadline+holding cost explicit opening; SUSPEND c33/RESUME c32 own,
anchor while suspended correct, consuming past deadline resume 706, scheduler composes expiry,
parent suspension children continue policy question. Suspension≠closure≠exhaustion.

---

# Part D — Books and s/o/k/m reliance

Question: every entry forcing measured numerical statement? No — exactly half reachable
force m, quarter posts quantity ≥1, half qualitative by design. Distortion: is typed-value,
to quantity, closure/genesis quantitative edges.

Census relation-pattern extrapolation (8 representative rows §3.7, CSV not read, AUD census owed):
in 32(24 reachable) s/o req k/m optional location ref; is 32(24) s/o req k opt m typed-value req;
may 32(24) s/o/k req m limit opt; to 32(24) s/o/k/m all req quantity≥1.
m required 64/128, 48/96 reachable. k required 64/128. Every position s+o and at least k or m;
no pure s/o signature — universal relational statement is main constraint.
Sample posts-nothing 128/512, 96/384 reachable, but signature still enforced.
Kernel divergence: m required only to (24/96), is unenforced; Books decoupled coordinates,
post/reserve kinds only, to act can post nothing, post can lack coordinate.

Genesis: no endowment; first quantity exogenous outside:<source> unlimited negative minting
by naming, no consent/limit/authority stated. Conservation transfers perfect, issuance not at all.
1-unit floor integer ≥1, no zero/fraction/negative correction; quantum fixed kind/unit time.
Qualitative boards run empty books; minting may be normal under fragmentation (guess).
Conservation total within to, absent qualitative state; balanced books ≠ nothing lost.
Reserve suffix boundary lab, no release/declaration authority. Closure disposition forcing
real spec, kernel label only, zero/negative books scope open, cosmetic zeroing incentive.

Escape routes: sample effect not form; NOTE c74/JOURNAL c66 is typed-value — text/digest/enum
makes qualitative workhorse, numeric-only severe distortion, undefined highest-leverage term;
GRADE ordinal vs cardinal utility smuggling; purpose/pace annotation opening only;
typed absence/gaps name missing, present-unmeasured unstated; explicit-open m syntactically
pass kernel, posting refused. Distorts: to SEND/QUERY/LEARN quantity invention, is
START/AGREE/ATTEST dummy values, kind invention fragmentation, canonical unit authority
unstated unknown kinds bypass, reserve, outside Sybil naming, m slot four semantics.
Optional-everywhere dissolves conservation; required-everywhere invention pressure.
Current split principled: measure forced where effect can be wrong by amount.
Fix per-verb census + typed-value void/ordinal/absence, not relax m globally.
Executable reliance weaker than spec reliance today.

---

# Owner questions, dependency order

1. Origin: define mark/GENESIS elementarily or declare stipulated first act?
2. Monoid: define carrier/op/identity/address composition or rename computed path addresses?
3. Projected encoding + promotion load-bearing or fresh-act-citing permanent?
4. Check order total clause precedence AUD-02 law?
5. Bridge completeness: every purpose kind compiles c+phase+roles+grant or refuses?
6. Owner authority bypass statement or driver under grants? Identity/authentication?
7. Incremental digest construction spec statement?
8. Population bounds/index expectation AUD-07; candidate-set distribution before two-byte claims?
9. Profile freezing/hash cached spec statement? Replay bound snapshot discipline?
10. Centre gate discrimination-only evidence?
11. Genero granularity, predicate placement, clock trust/scheduler, severance identity.
12. Typed value types NOTE text/GRADE ordinal/AGREE void? is-m kernel fix or soften?
13. Per-verb signatures SEND/QUERY quantity? Full 128 census before adoption?
14. Outside minting authority/limit/consent? Canonical unit authority/contact mismatch?
15. Closure disposition zero/negative scope, settle arithmetic? Reserve shape/release?
16. m explicit-open/absence per relation? Zero quantity shape?

Verified: texts/code read, tests 31/31 mutants 4/4, probes W2/W4/W9, benchmarks lab proxy,
relation counts parsed. Guess: mark chain, check order, C structs, Genero shapes, bridge
compilations, minting-normal, dummy-value magnitude. Open named throughout.
Proposal only; adoption AUD-01..09 or named waiver.
