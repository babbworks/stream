# STREAM gen-spec-2 — draft proposal, 2026-12-17

Status: **proposal, not adopted.** Drafted best-effort from Morgen's
consolidation answers Q1–Q34 (2026-12-16/17), profile answers
Q35–Q41 (2026-12-17), decisions d-094..d-113,
gen-spec-1, v0.1d-alpha, v0.1d-beta-one, v0.1d-beta-two, Verb Table v1,
fuse statements, Reader minimum, notification-parameters proposal, and
lab evidence through PR #137 / draft PR #138. Adoption is gated on the
systematic audit program AUD-01..09 or a named waiver (Q20, Q29).
Registration, lab merges, and this draft adopt nothing by themselves.

STREAM supports acting and the unfoldment of systems for actions:
goal/purpose-driven initiations of action sets, with varying time
horizons, spawning at different paces and for different reasons.
STREAM is the record, authority, and legality layer. It is not a
real-time or functional-safety controller; physical truth, attested
sensing, and motion safety belong to layers beneath/beside it.

## 1. Constitution: two layers, both primitive (Q1)

1.1 **Discipline layer.** The generative unfolding 128, its monoid,
legal continuations, computable addresses, canonical form, refusal
totality. Faithful to v0.1c intentions and geometry.

1.2 **Purpose layer.** Initiation, horizon, spawning, suspension,
closure, reason-relation. Derived from beta-two, promoted from
free-spec departure to second primitive layer; the 128 is not demoted
to a legacy/audit profile, and initiation is not reduced to annotation.

1.3 **Legality in both layers.** An act legal in one layer and illegal
in the other refuses. Neither layer may silently override the other.

1.4 **Bridge (Q2).** Every purpose act compiles to discipline acts
(128 position + phase + roles + grant) by a stated bridge rule, or is
unmappable and refuses at contact. Each bridge rule records: purpose
act, discipline compilation, what is lost, what becomes annotation,
what refuses, and settling vectors. Declared-loss bridge records are
the only restatement records required; DC1 as a general convention
stays parked. Fixture shorthand never becomes an invented kernel verb.

1.5 **Precedence (Q21).** Where texts conflict: Q1–Q41 consolidation
and profile answers, then adopted owner decisions, then
candidate/proposal text.
Contradictions found by census are findings, never silent preference.
Unmarked claims are findings.

## 2. Geometry: the 128 (Q10, Q16, Q18)

2.1 Coordinate `c = 64F + 32S + 16M + 8O + 2R + D`: F frame/world,
S sign/substance, M fact/possible, O self/other, R relation
(in/is/may/to), D direction. 128 positions; phase is a separate
2-bit field, giving 512 position-phase combinations.

2.2 Phase: sample 00, end 01, begin 10, instant 11. Sample is gauge
reading, distinct in kind: it posts nothing, takes no reserve,
settles nothing, consumes no grant use, in any stratum (Q7).

2.3 Axes are **stipulated**. Generator gen-2 derives 128 positions,
768 continuations, 16 stems matching the draft table; axis minimality
is unproved (96 live positions). Axis-deletion probes are gated
evidence (AUD-07), not spec changes. Keep F and O; test S hardest.

2.4 **Naming.** Verb Table v1 verbatim, 128/128 unique names, one
name ↔ one coordinate; name is never identity without coordinate.
Names fold case-insensitively at parse, except units, whose case is
meaning. Header alphabet case is unaffected. This closes d-039.
c117 UNPETITION, c125 UNASSIGN stand.

2.5 **Derivation.** F, S, O are derived from roles and checked, not
trusted from the wire. F is stored and checked (d-111): dropping or
deriving it would accept a src-stripped reported grant as enacted
authority and saves no bytes. O rule (d-113): O tracks where effect
lands; the O-relevant principal is destination for `to`, beneficiary
`for` for a grant, named thing's owner for `is`, noted work's owner
for NOTE, boundary/member for `in`; comparator is the owner boundary
declared in GENESIS; GENESIS itself O=⊥; unresolvable principal
refuses; mismatch refuses 500. The beneficiary choice is a stipulated
semantic commitment; step-9 O doubling remains unproven.

2.6 **Addresses.** Computed, never assigned; managed by the monoid;
path composition is address composition; scale lives in the path.
Sender and receiver both hold the fold; receiver recomputes, computes,
or refuses. Two-byte lead-and-signifier only when the shared fold
selects exactly one target; otherwise fallback forms are priced, not
assumed. Board-depth tax is declared per level, never hidden.

## 3. Initiation, boards, centre (Q3, Q4)

3.1 Opening moves create scaffolds. INITIATE brings a new board —
a new 128 in context — into being as a child of its parent board;
spawning is recursion; authority attenuates because the child
scaffold is carved from parent positions. Recognition → meaning are
the two valid opening moves, contingent on subsequent moves.

3.2 **Centre fields.** Horizon and reason-relation are kernel fields,
legality-bearing. Purpose and pace are typed, declared annotation,
digest-bound, present in the opening, never silently absent.
Profile identity is declared in the board opening. A sector profile
may promote purpose and/or pace to legality-bearing inside that
profile only, by bridge rule + declared loss + discriminating
vectors. Promotion/revisit gate: pilot evidence, a discriminating
probe, or general promotion by owner decision. Centre evidence to
date is synthetic/proxy; this disposition is optimal-under-uncertainty,
not an empirical settlement, and the centre gate remains open (Q29).

3.3 Horizon is a time-shape declared at initiation: instant, bounded,
standing-with-review, generational, parked. Horizon expiry/review is
legality-bearing in the purpose layer and compiles through the bridge.

## 4. Lifecycle (Q4)

4.1 States: open, suspended, closed, exhausted. Suspension is
distinct from closure and exhaustion. **No resurrection:** exhausted
or closed never returns; continuation is a new initiation citing the
closed system as parent, books inherited by transfer, genealogy
declared. Either it never died, or it is born again with parentage.

4.2 Suspension mode is declared at opening and unchangeable by amend:
suspend-while-consuming (clock/horizon keeps running; resume may
become illegal) or suspend-while-holding (horizon pauses; parent
bears holding cost, declared).

4.3 Closure spectrum, all compiling through the bridge, same end
phase, different authority path:
- offer + accept/refuse: offer alone does not close;
- direct carry-out under a close grant;
- scoped forced close under higher/emergency authority, with typed
  reason and auditable Reader mark;
- wrong or absent authority refuses.
Closure propagates as offer, not force, by default; force and
carry-out under authority are preserved as crucial abilities.

4.4 On closure, pending items and books settle, transfer, or become
typed gaps. Never silent absorption. The seven authority cases from
draft PR #138 (including acceptance without offer, grant creation by
stranger) are mandatory settling vectors before any kernel claim.

## 5. Authority (Q5, Q13)

5.1 **Fail-closed matrix.** The spec contains an act × actor × state
matrix, extended with placement, profile, and bridge cells (Q22).
Unlisted cells refuse. Expected verdict and refusal clause are
pre-derived before any model runs (AUD-02). Authority is checked at
the effect moment, never assumed from earlier state.

5.2 Authority only narrows. Amend re-runs creation guards, never
widens, never resurrects; validity nests inside the granter; uses
count once per act; revoke and exhaust are final. Amend raising
grant uses is a declared break against this law.

5.3 **In-rule C (d-110).** An `in` act requires both boundary and
member authority. Cross-owner cases cost a second grant; that cost
is declared, not optimized away.

5.4 **Auto-acceptance (d-112, Q23).** Either side may pre-consent
within declared scope — counterparty, kind, boundary, uses, expiry —
until revoked. Open scope is an explicit-open typed, digest-bound
value; omission or null refuses; absence is never wildcard. Legacy
unscoped forms (A07, C02, C03) are declared breaks. Revocation kills
pending consent; completed admissions stand. Reader distinguishes
auto from manual provenance. Broad scope is a silent-absorption back
door and is labelled as such.

5.5 **Consent mechanics** are kernel: consent-seeking is a log act,
pending-consent composition is first-class, partial consent is
first-class, standing grants carry provenance, refusal names the
missing consent. Numeric parameters — expiry, rate, delegation
depth, offline behaviour, channel — are profile-level, declared in
the opening, fail-closed by default (Q13). Notification parameters
proposal supplies candidate values, none adopted by this draft.

5.6 Anchor authority: anchor grant is delegable, root is default
holder, scoped by board/rate/max jump/validity, revocable; same
mechanism for single authorities and shared groups; reversal by
root/granter only; Reader marks unsupported after reversal (Q15).

## 6. Strata and phase (Q6, Q7)

6.1 Three kernel strata: enacted, reported, projected. The F/stratum
tag is stored and checked. Reported or projected grants, balances,
and initiations never act as enacted fact or authority. Reported
births are provisional; observed balances are unguarded, labelled,
separated.

6.2 Promotion is the sole crossing: only by an enacted act, with
authority, same relation/class, adjust + reason, once. Stratum
crossing refused for the wrong clause is a defect (AUD-05).

6.3 Two-axis phase: phase opens/closes separate from item state.
Strict sample purity in any stratum; sample rows r4b/r5b and strict
Legal() default are carried as declared breaks against v0.1c.

## 7. Absence, causality, concurrency (Q8, Q17)

7.1 Typed absence is kernel in both layers. Absence kinds are
incomparable; there is no supremum and no catch-all. Missing
required role refuses in all phases. Outside identity is
per-counterparty, `outside:<source>`, never `outside:credit`.
Gap objects are typed and digest-bound. Approximants are labelled.

7.2 Causality is explicit citation. Co-caused acts form a co-cause
set jointly producing one effect; identical retry is idempotent and
must not double-produce (distinct from refusal 611 cases); rival acts
claiming the same effect never silently win — no-supremum, Reader
shows rivalry. Contact-history is a derived Reader view, not kernel.

7.3 Fragmentation is intended. Replay is a fold; order-independence
holds only under a stated independence criterion, tested bounded-
exhaustively with bound and seeds reported, fuzzed beyond (Q24).
No pending act completes on dead authority; completed acts are never
undone by later revoke/expire/amend; refused acts consume no uses.

## 8. Quantities, books, placement (Q9)

8.1 Conservation is kernel. Books are keyed (boundary, kind) in
canonical units. Reserves are declared, taken only by posting acts,
never by samples.

8.2 **Placement is declared:** books and registers may live at main
level, at an ancestor board, or at the board itself. Placement is
stated in the opening, visible in the fold, and part of the matrix
(Q22). Posting above one's authority refuses. Closure disposition
of every book is mandatory: settle, transfer, or typed gap.

8.3 Balance, genealogy, and rival summaries are derived Reader
views (Q25), never kernel state.

## 9. Time (Q15)

Anchors-only clock. Wall-clock is never truth. Anchor grants are
scoped and revocable (§5.6). Entries after a reversed anchor are
marked unsupported at view build; kernel verdicts stand. Freshness
requirements are profile-level, declared, fail-closed. Clock shrink
is a named probe family (AUD-02/04), not an assumption.

## 10. Canonical form, seals, equivalence (Q11, Q32)

10.1 Canonical-or-refused: a non-canonical encoding refuses rather
than normalizes silently. End-state identity splits history digest
from effect digest (stream-end-state/2); both are carried.

10.2 Seals are irreversible (d-093): pack binds and peer pins are
seals, never reversible; correction is a later bind or pin; kernels
keep refusing 601.

10.3 Invariance status is listed per transformation — interleaving,
rename, board-path prefix, F-flip outside sealed segment — as proved,
tested with denominator, or untested. Untested is never implied.

10.4 **Equivalence (Q32).** Two implementations, variants, or a
profile promotion are equivalent only on: same verdict, same refusal
clause/code, same split history/effect digests, same declared-loss
and gap objects, on a stated corpus and bound. Anything less is
partial equivalence with denominator stated. Unmodelled is never
agreement.

## 11. Variant boards and profiles (Q14, Q35–Q41)

11.1 **Variant homomorphism (Q14).** A variant board is legitimate
only with a homomorphism to base 128 preserving composition,
conservation, refusal, and incomparability. No map means fork: it
refuses at contact. A profile is a named, declared set of extra
rules for a sector or kind of board, layered on the base kernel. It
may add legality inside the profile; it never removes a base refusal
silently, and base-kernel legality is judged before profile legality.

11.2 **Identity (Q35).** Profile identity is the content hash of the
canonical profile document, carried with a human name/version label.
Identity is declared in the board opening, digest-bound, and final
for that board: no mid-life profile change. Upgrade is a new
initiation citing the parent board, with books and genealogy handled
as in closure-continue (§4). Superseded profiles stay resolvable
forever; old boards replay under their opening hash. A name→hash
registry is Reader-side convenience, never legality: where registry
and hash disagree, the hash governs and the disagreement is a
finding. Profile documents are canonical-or-refused (§10.1), so the
hash is well-defined.

11.3 **Composition (Q36).** One profile per board; the kernel never
stacks profiles and has no strictest-wins or precedence rule.
Composition is authored: a composed profile is a new profile
document citing each parent by hash, with conflicts resolved in its
text and discriminated by its vectors. Tooling may emit composed
profiles; emission is not kernel law. This is C006 no-supremum in
profile form: composition only by authored move, no invented join.

11.4 **Inheritance (Q37).** A child board carries the same profile
as its parent, or a declared-narrower profile: the child profile
cites the parent hash and only adds refusals or tightens parameters
within parent bounds, shown by its conformance vectors. A child may
not escape parent rules by opening under a laxer profile. Moving to
a different sector is severance, an explicit act: books transfer
(not copy), genealogy is declared, and the parent profile stops
applying because the board has visibly left, not because it was
quietly dropped. "Narrower" is author-asserted and vector-checked;
the kernel checks the citation, the audit checks the truth
(AUD-02 profile cells).

11.5 **Parameters (Q38).** A profile declares a typed parameter
schema: each parameter's name, type, unit where applicable, and
allowed range. Board opening supplies every parameter value
explicitly, or an explicit-open typed value where the schema permits
one (§7.1); omission refuses, and an out-of-range value refuses.
There are no legality defaults: a value the opener did not state
never enters legality from the profile author's choice. Tooling may
pre-fill values, but the opening record shows them, so the opening
is self-contained evidence and replay needs no default resolution.
Consent numerics (§5.5), freshness (§9), pace bounds, and authored
thresholds (C044) are parameters in this sense.

11.6 **Promotion (Q39).** Purpose and pace are annotation in the
base kernel (§3.2); a profile may promote either — or freshness,
consent parameters, authored thresholds — to legality-bearing inside
that profile only. Promotion requires, in the profile document: the
bridge rule compiling the promoted field to discipline acts, the
declared loss, discriminating vectors (an act legal without the
field or bound, refused with it, refusal clause named), and a cost
statement in checks, bytes, and state. Declaration alone promotes
nothing. A promotion that proves general across profiles triggers
the centre revisit gate (§3.2); equivalence claims for a promotion
follow §10.4 with denominator stated.

11.7 **Contact (Q40).** Contact between boards under different
profiles requires a homomorphism or refuses (§11.1). The contact act
carries the sender profile hash and, where a map is used, the map
citation and its declared loss. The receiver folds at base
resolution and admits only if the act is also legal under the
receiver's profile, or the declared map translates it with loss
stated. Base-kernel legality alone never launders an act from a lax
profile into a stricter board. Profile promotions are trusted only
within their profile (§16.2).

11.8 **Governance (Q41).** Anyone may author a profile; no central
approval gates use, and no approver is a legality dependency. A
profile document must carry: authorship, supersession pointer where
it replaces an earlier profile, typed parameter schema (§11.5), and
conformance vectors discriminating every added refusal, parameter
bound, narrowing claim (§11.4), and promotion (§11.6). The registry
indexes name→hash, records deprecation, and never deletes, so every
hash ever opened under stays resolvable. Trust is the opener's act
of choosing a hash; the Reader labels provenance, deprecation, and
declared loss (§12).

## 12. Reader (Q12)

Reader views are derived, disposable, labelled; the fold wins over
any view. Required labelling: stratum, approximant, unsupported,
auto-vs-manual consent, forced closure, declared loss, gap objects,
rivalry, contact concentration. Views-compose algebra is parked.
Reader topology distances (coordinate neighbours, phase graph,
observed continuations) are kept separate; refused ≠ unmodelled;
distance is not semantic equivalence.

## 13. Transmission and claims (Q10, Q27)

Wire format carries header parity, decode bounds, segment/control
state machine, seals/completeness/cadence/witness as in alpha/
beta-one, subject to AUD-07 parity. Matched legal sequences only:
no byte or speed claim without matched legality, sequence pricing,
depth 1–4, unique-target fallback priced, stated workload and
hardware. Experimental lengths are labelled experimental. Benchmark
before speed claims (card 8) is enforced in spec and gates.

## 14. Fuse determinations (Q33)

Fuse-approved concepts enter at their stated layer, each with its
settling test in the audit program: C007 partial-order, C010 parallel
causes, C011 contact-history (derived), C012 path dependence /
replay-fold, C014 authored co-evolution, C016 genesis honesty,
C017 differentiation (zero-shared allowed), C024 estimate discipline,
C029 local arithmetic / global hardness (global costs priced
separately), C030 unfolding/folding pair, C037 standing stages,
C044 authored thresholds (profile). C006 no-supremum is candidate
appendix material — note §7 already carries no-supremum for absence
and rivals by Q8/Q17; census must reconcile C006 against those
clauses as a finding if they differ. C040 identifiability strata is
parked, necessity unproven. Implementation/tests pending; fuse
approval is not adoption.

## 15. Migration (Q19, Q23)

Declared breaks are rule-level rows in a register: strict sample
purity, r4b/r5b, in-rule C, scope explicit-open (A07/C02/C03),
amend-never-widens, case-folding, O derivation, closure spectrum,
placement declaration. Migration from v0.1c/alpha/beta produces a
loss report naming every unmodelled shape; unmodelled ≠ agreement.
v0.1c is evidence, not oracle: a successor diverges exactly where
its breaks are declared, nowhere else.

## 16. Conformance and audit gate (Q20–Q30)

16.1 **Check discipline.** Every shipped kernel check traces to a
pure statement + decision id or is lab-only. Every shipped test
traces to a statement, names its counterexample, mutation-kills the
rule; duplicates deleted. Kernel checks ship; conformance vectors
ship frozen; lab probes never ship. New checks state cost and what
they remove. Core Legal() clauses are frozen; changes need declared
break + statement amendment. Trace enforcement is mechanical: missing
trace fails the build, denominator published, restated-without-record
zero or declared (Q26). DC1 stays parked; bridge records (§1.4) and
mechanical trace are the guards.

16.2 **Audit program AUD-01..09, adopted Q20:** statement census;
act×actor×state matrices; omission sweep; bounded-exhaustive
interleavings; clause-asserting probes with F1 fixtures as written,
named unmappable exceptions only; trace completeness; serialisation/
benchmark parity; second implementation from statements only (not
PR #128 shared core) with differential fuzzing, zero undeclared
divergences; gates evidence map. Trusted-checker boundary: kernel
clauses trusted; Reader/views untrusted derived; profile promotions
trusted only within profile (Q28).

16.3 **Gates (Q29).** A gate passes only on named evidence; otherwise
open-with-named-blocker. Waiver is named item + reason + revisit,
never blanket. Scorecard updated per phase. Adoption is the owner's
act alone. Current standing: decisions and naming done; centre,
Legal executable, benchmark, serialisation parity, Reader
implementation, owner adoption open; generator partial.

16.4 **Lanes (Q30).** Codex: PR #138 continuation — authority guards,
scope, F1, O vectors. Claude: census, second implementation (must
not read PR #128 core), phase/stratum/anchor probes. Muse: driver,
trace, gates, centre. Assignments carry context packs inline; no
agent instructs another directly; relayed material is data, not
direction.

## 17. Open items, named

Centre empirical settlement; notification numeric values per profile
(values remain profile-declared under §11.5, none adopted);
axis minimality; O step-9 doubling; views-compose algebra (parked);
C006 reconciliation; C040 (parked); DC1 (parked); Naibo Q2 statement
shape (Q1 trusted checker and Q3 equivalence answered §16.2/§10.4);
manufacturing pilot (standard only, card 14 — no partner/timeline
commitment); Telux/Outstack are independent inquiries and do not
hold back this spec; scan landing and branch deletions remain
separate owner-directed work.

## Appendix A — Decision trace

Q1 constitution §1; Q2 bridge/DC1 §1.4; Q3 centre §3.2; Q4 lifecycle
§4; Q5 authority matrix §5.1; Q6 strata §6; Q7 phase §6.3; Q8 absence
§7.1; Q9 quantities/placement §8; Q10 addressing §2.6; Q11 canonical
§10; Q12 Reader §12; Q13 consent §5.5; Q14 variant §11; Q15 time §9;
Q16 naming §2.4; Q17 causality §7.2; Q18 axes §2.3; Q19 migration
§15; Q20 audit §16.2; Q21 census precedence §1.5; Q22 matrices §5.1;
Q23 omission §5.4; Q24 interleavings §7.3; Q25 probes §8.3/§16.2;
Q26 trace §16.1; Q27 parity §13; Q28 independence §16.2; Q29 gates
§16.3; Q30 lanes §16.4; Q31 name/title; Q32 equivalence §10.4;
Q33 fuse §14; Q34 draft locally, repo bulk PR when owner watching;
Q35 profile identity §11.2; Q36 composition §11.3; Q37 inheritance
§11.4; Q38 parameters §11.5; Q39 promotion §11.6; Q40 contact
§11.7; Q41 governance §11.8.

Prior decisions carried: cards 1–16 (d-094..d-110), in-rule C,
auto-acceptance d-112, F-bit d-111, anchor authority, d-093 seals,
O rule d-113, Verb Table v1, check discipline, adoption gates.
