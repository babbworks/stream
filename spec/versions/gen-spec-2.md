# STREAM gen-spec-2 — draft proposal, 2026-12-17

Status: **proposal, not adopted.** Drafted best-effort from Morgen's
consolidation answers Q1–Q34 (2026-12-16/17), profile answers
Q35–Q41 (2026-12-17), deep-analysis answers Q42–Q57 (2026-12-17),
decisions d-094..d-113,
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

## 0. Derivation front matter (Q42)

This section states the origin honestly, with each step graded.
Nothing here is presented as derived where it is stipulated, and no
later section may cite this front matter as proof of a stipulation.

0.1 **Five minimized stipulations.** The whole construction rests on
exactly these, named at the joints where they enter:
(1) **Reader** — a fold exists that can distinguish a mark from no
mark, replay a log in order, and refuse; the Reader's verdict, not
the author's intent, is legality.
(2) **Four operations** — mark (draw a distinction), call (name a
side), cross (cross the boundary), re-enter (draw the distinction
again inside itself). Every later construction is built from these;
no fifth operation is smuggled in.
(3) **Root trust** — a first opening (GENESIS) is self-authorising:
some principal and owner boundary are taken as given, authenticated
outside the kernel. The kernel derives everything after GENESIS and
nothing before it; a second GENESIS refuses.
(4) **Measure** — some statements can be wrong by an amount, so a
typed measure slot (`m`, §8.4, §8.6) exists; which positions force
it is fixed by the signature census (§2.7), not by taste per act.
(5) **Time** — acts have order and horizons expire; time enters only
through anchors (§9), never as wall-clock truth.
Remove any one and a named part of the spec falls: no Reader, no
refusal; no operations, no unfolding; no root, no authority; no
measure, no books; no time, no horizon or expiry.

0.2 **Graded steps.** Each step is FORCED (follows from prior steps),
CHOSEN (a decision among stated alternatives), or STIPULATED (taken
as given, §0.1). The grade is part of the claim.
- **Mark [STIPULATED].** A distinction is drawn; a boundary and two
  sides exist. `in` is the relation the mark itself creates.
- **Axes [STIPULATED meanings, CHOSEN set].** F frame/world, S
  sign/substance, M fact/possible, O self/other, R relation
  (in/is/may/to), D direction. That `is`, `may`, and `to` join `in`
  does not follow from one distinction; it is stipulated vocabulary
  (§2.3), and axis minimality is unproved.
- **128 [FORCED given the axes].** Coordinate
  `c = 64F + 32S + 16M + 8O + 2R + D` (§2.1): 128 positions, of
  which M=1,D=1 (32) are unreachable and 96 are live. Bit weights
  are CHOSEN once, then constitutional. Names are CHOSEN labels;
  coordinate is identity (§2.4).
- **Phase [CHOSEN].** Sample/end/begin/instant as a separate 2-bit
  field (§2.2), giving 512 position-phase forms. Sample purity is a
  chosen law, not a consequence of the coordinate.
- **Roles [STIPULATED pattern].** Every act carries subject and
  object (`s`, `o`) and at least one of kind (`k`) or measure (`m`);
  there is no pure s/o signature. The per-position signature —
  which of k/m is required, optional, explicit-open, or typed-void —
  is fixed by the full census (§2.7), relation by relation (§8.6).
- **Kind trees [CHOSEN].** Kinds form declared trees under a
  canonical unit (§8.5): a kind refines its parent, never widens it,
  and an undeclared kind refuses. Books key on (boundary, kind)
  (§8.1), so kind invention is book invention and is refused as
  such. Kind trees are authored vocabulary, checked for shape by
  the kernel and for sense by audit; they are not derived.
- **Authority, books, strata, absence [CHOSEN laws].** Fail-closed
  authority (§5), conservation (§8), three strata (§6), typed
  absence (§7) are laws laid over the geometry, each removable only
  by declared break (§15).
- **Purpose enters at INITIATE [CHOSEN, primitive].** Purpose is
  not in the mark, the axes, or the 128. It enters exactly once,
  at INITIATE (§3.1), where a new board is opened with horizon and
  reason-relation as kernel fields and purpose/pace as declared
  annotation (§3.2). That is why the constitution has two primitive
  layers (§1): discipline is derived-and-stipulated as above;
  purpose is admitted at initiation and compiles back through the
  bridge (§1.4) or refuses. Neither layer is a metaphor for the
  other, and this front matter does not pretend otherwise.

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

1.4 **Bridge (Q2, Q46).** Every purpose kind compiles fully to
discipline acts (128 position + phase + roles + grant) by a stated
bridge rule, or refuses. Compilation is total over the declared
purpose-kind census: every kind in the census has a bridge record,
and a kind not in the census refuses — there is no partial
compilation, no best-effort mapping, and no act whose coordinate is
optional. Each bridge rule records: purpose kind, discipline
compilation, what is lost, what becomes annotation, what refuses,
and settling vectors. Declared-loss bridge records are the only
restatement records required; DC1 as a general convention stays
parked. Fixture shorthand never becomes an invented kernel verb: an
invented kind string with no coordinate is a refusal, not a verb.

1.5 **Precedence (Q21).** Where texts conflict: Q1–Q57 consolidation,
profile, and deep-analysis answers, then adopted owner decisions,
then candidate/proposal text.
Contradictions found by census are findings, never silent preference.
Unmarked claims are findings.

1.6 **Clause precedence (Q45).** Refusal is total and ordered. Every
act is checked against the following clauses in exactly this order;
the first failing clause is the refusal clause, and later clauses
are not evaluated for the verdict (a Reader may show later failures
only as labelled non-normative diagnostics). Equivalence (§10.4)
compares this clause, so the order is spec law, not implementation
habit; changing it is a declared break (§15). AUD-02 pre-derives
expected verdict and clause from this list before any model runs.
1. Form: canonical encoding (§10.1), decode bounds, header parity.
2. Duplicate: identical retry is idempotent, never double-produces
   (§7.2); a distinct act reusing a spent citation refuses here.
3. Coordinate: position in 0–127, reachable (not M=1,D=1), name
   folds to that coordinate (§2.4), signature census row exists
   (§2.7).
4. Roles and typed shape: required s/o/k/m present or explicit-open
   where the signature permits (§8.6); typed value well-formed
   (§8.4); absence typed, never wildcard (§7.1).
5. Stratum and derivation: F/stratum tag consistent (§6.1); F, S, O
   derived from roles and checked (§2.5), O unresolvable refuses.
6. Board and state: board exists at its monoid address (§2.6),
   state admits the act, no resurrection (§4.1), profile identity
   is the opening hash (§11.2).
7. Phase: sample purity, end-without-begin, interval state (§6.3);
   a sample posts nothing in any stratum.
8. Bridge: purpose kind compiles fully or refuses (§1.4); profile
   promotion bridge present where claimed (§11.6).
9. Time: anchor scope and validity, horizon/review state,
   freshness bound (§9) — checked before authority so expiry is
   judged at the effect moment.
10. Authority at the effect moment: grant exists, covers actor,
    act, board, and uses; in-rule C both sides (§5.3); scope
    explicit (§5.4); owner under grants, no bypass (§5.7);
    outside issuance grant-scoped (§8.5).
11. Books: conservation, canonical unit, reserve discipline,
    placement within authority (§8.1–§8.2); closure disposition
    complete where the act closes (§4.4).
12. Profile: added refusals, parameter bounds, narrowing claims,
    promoted fields (§11.4–§11.6), judged after base legality.
13. Contact: homomorphism or refusal, receiver admission under the
    receiver's profile (§11.7).
An act passing all thirteen is legal in both layers (§1.3) and
commits atomically; a refused act consumes no grant uses, posts
nothing, and changes no state (§7.3).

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

2.6 **Addresses and the monoid (Q10, Q43).** Addresses are computed,
never assigned, and managed by a monoid defined here, not asserted.
- **Carrier.** The set A of finite words over the generator set G,
  where a generator is one board-opening step, identified by the
  opening act's citation (parent address + opening digest). A word
  is a board path: its letters are the openings from the root board
  down to the board addressed. Scale lives in the path.
- **Identity.** The empty word ε is the root board's address and
  the identity: ε·w = w·ε = w for every address w.
- **Composition.** Path composition is concatenation: if w addresses
  a board and g is an opening step from that board, w·g addresses
  the child. Concatenation is associative, so grouping of openings
  never changes the address. There are no inverses: this is a
  monoid, not a group. Closure, severance, and exhaustion (§4) do
  not un-compose a path; a successor board is a new word citing its
  parent, never the parent word recovered.
- **Prefix.** u is an ancestor of w iff w = u·v for some v; placement
  (§8.2) and authority attenuation are stated over prefixes. The
  monoid confers no authority by itself: a computable address is
  not a grant (§5), and posting at a prefix above one's authority
  refuses (§8.2).
Sender and receiver both hold the fold; receiver recomputes, computes,
or refuses. Two-byte lead-and-signifier only when the shared fold
selects exactly one target; otherwise fallback forms are priced, not
assumed, and only under the population bounds of §13. Board-depth
tax is declared per level, never hidden.

2.7 **Signature census (Q54).** The spec carries a census row for
every one of the 128 positions — unreachable positions marked
unreachable, not omitted — stating: coordinate and name, relation,
required/optional/explicit-open/typed-void shape of s, o, k, and m
(§8.6), typed-value type where m is a value (§8.4), admitted phases
and strata, authority required, and books effect (posts, reserves,
settles, or none). A position with no census row refuses at clause 3
(§1.6). The full census, with discriminating vectors per row, is an
adoption gate (§16.3): no adoption claim while any row is missing,
extrapolated from relation pattern, or unmodelled. Relation-pattern
counts (half the reachable positions force m, a quarter post
quantity) are evidence about the census, never a substitute for it.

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
vectors. **Centre evidence is discrimination evidence only (Q51):**
the centre gate (§16.3) is settled only by discriminating probes —
acts legal without the field or bound and refused with it, refusal
clause named, and the converse where claimed — run against the
clause order of §1.6. Pricing, byte cost, synthetic fixtures, and
proxy benchmarks are not centre evidence and settle nothing; they
may motivate a probe, never replace one. Promotion/revisit gate: a
discriminating probe, pilot evidence containing such probes, or
general promotion by owner decision. Centre evidence to date is
synthetic/proxy; this disposition is optimal-under-uncertainty, not
an empirical settlement, and the centre gate remains open (Q29).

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

4.4 **Closure disposition (Q56).** On closure, every book of the
board is dispositioned by name: the closing act enumerates every
(boundary, kind) book key (§8.1), including zero-balance and
negative-balance books, and states for each one settle, transfer
(to a named receiving boundary), or typed gap. A book omitted
because its balance is zero refuses the closure at clause 11
(§1.6); a negative book may not be cosmetically zeroed, absorbed,
or dropped — it settles, transfers as negative, or becomes a typed
gap naming the amount. Reserves are released explicitly: each
outstanding reserve states its release — returned to the reserving
boundary, transferred with its book, or converted to a typed gap —
and the release is part of the closing act, not a later cleanup.
Pending items likewise settle, transfer, or become typed gaps.
Never silent absorption. Disposition is checked before the state
flip and commits atomically with it (§1.6); a closure with any
undispositioned book or unreleased reserve refuses and the board
stays open. The seven authority cases from draft PR #138 (including
acceptance without offer, grant creation by stranger) are mandatory
settling vectors before any kernel claim.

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

5.7 **Owner under grants (Q47).** The owner is a principal, not a
bypass. Every owner act cites a grant like any other act and is
checked at clause 10 (§1.6) on the same terms: scope, uses, expiry,
board. GENESIS (§0.1) declares the initial grants explicitly —
holder, scope, uses, expiry — and those declarations are the whole
of the owner's starting authority; there is no implicit superuser,
no owner-only verb, and no act legal for the owner that would
refuse for a grantee holding the same grant. Root and anchor
holders (§5.6) likewise act only under their scoped grants; forced
closure (§4.3) is a scoped grant exercised, not an owner privilege.
An owner act with no covering grant refuses with the same clause as
a stranger's. Authentication of the owner principal is root trust
(§0.1), outside the kernel; authority inside the kernel is grants
all the way down.

## 6. Strata and phase (Q6, Q7)

6.1 Three kernel strata: enacted, reported, projected. The F/stratum
tag is stored and checked. Reported or projected grants, balances,
and initiations never act as enacted fact or authority. Reported
births are provisional; observed balances are unguarded, labelled,
separated.

6.2 **Crossings (Q44).** Reported material crosses only by
promotion: an enacted act, with authority, same relation/class,
adjust + reason, once. **Projected material never promotes and
never crosses.** A projection is permanent: it stays projected in
the record forever, its grants, balances, and initiations have no
enacted effect at any later time, and no act mutates a projection
into fact. Where projected material is to take effect, the crossing
is a **fresh enacted act citing the projection** by digest: the
fresh act is checked in full under §1.6 as if the projection did
not exist — its own authority, roles, books, and phase — and the
citation is provenance, not authority. The projection remains
available to the Reader, labelled projected (§12), beside the fresh
act that cited it. Stratum crossing refused for the wrong clause is
a defect (AUD-05); a projected act producing enacted effect is a
defect at clause 5.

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

8.4 **Typed values (Q53).** Where a signature row (§2.7) makes `m`
a value rather than a quantity, the value has exactly one declared
type, fixed by the census row or profile schema, never chosen per
act to evade a bound:
- **text** — canonical text, digest-bound in the fold; the
  qualitative workhorse (NOTE). Text posts nothing.
- **digest** — algorithm-tagged digest of material held outside the
  log; the kernel checks shape and citation, never the material.
- **enum** — one value from a closed set declared in the census row
  or profile; a value outside the set refuses at clause 4.
- **ordinal** — a rank in a declared order (GRADE). Ordinals
  compare; they do not add, average, or settle books. Cardinal
  arithmetic on an ordinal refuses.
- **void** — an explicit typed nothing (AGREE): the act states that
  no value is carried. Void is a value present in the record,
  distinct from absence (§7.1) and from explicit-open (§8.6);
  omission where void is required refuses.
A typed value never posts quantity, takes no reserve, and settles
nothing; quantity lives only where the census row says quantity.

8.5 **Outside issuance and canonical units (Q55).** `outside:<source>`
(§7.1) is a boundary, not a mint. Issuance from outside — the first
quantity of a kind entering the books — is grant-scoped: it requires
a grant naming source, kind, canonical unit, maximum amount, and
expiry, checked at clause 10 (§1.6), and each issuance consumes
grant uses like any act. Naming a new `outside:<source>` creates
nothing and authorises nothing. Every kind declares its canonical
unit in its kind-tree root (§0.2), stated in the board opening or
profile; books for a kind exist only in that unit. At contact, a
unit mismatch refuses at clause 13 unless a bridge rule (§1.4)
declares the conversion and its loss; silent unit conversion is
silent absorption. Conservation (§8.1) then holds over all
boundaries including outside: issuance moves quantity from the
outside boundary under grant, it does not create it from nothing
inside the fold.

8.6 **The `m` shape per relation (Q57).** Each census row (§2.7)
states the `m` shape for its relation, and the shape is checked at
clause 4 (§1.6):
- **`to`** — quantity required, integer ≥ 1 in the canonical unit
  (§8.5); this is the posting relation. Zero does not post (below).
- **`may`** — limit optional: a stated limit bounds the grant or
  allowance; explicit-open (§7.1) states no bound, typed and
  digest-bound; omission refuses.
- **`is`** — typed value required (§8.4); void where the row says
  void. A dummy quantity in place of a typed value refuses.
- **`in`** — `m` optional location reference; explicit-open where
  the row permits; omission refuses where the row requires a shape.
**Explicit-open is per relation and per row:** it is available only
where the census row declares it, it is a typed digest-bound value
in the record, and absence is never explicit-open (§5.4, §7.1).
**Zero is a typed shape, not an absence:** zero quantity is written
as zero, is distinct from omission and from explicit-open, posts
nothing, takes no reserve, and settles nothing; where a row
requires quantity ≥ 1, a typed zero refuses at clause 4 rather than
posting a silent nothing. A zero limit under `may` is a real bound
(no allowance), distinct from explicit-open (no bound stated).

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

10.1a **Incremental digest construction (Q48).** Digests are built
incrementally, never recomputed over history. The history digest is
a hash chain over accepted acts in fold order: H₀ is the digest of
the canonical GENESIS act, and Hᵢ = hash(Hᵢ₋₁ ‖ canonical act i ‖
its clause-13 acceptance), so appending an act costs one hash of
one act — O(1) amortised per act at any history length. A seal
(§10.2) records the current chain head, the act count, and the
effect digest; sealing never re-hashes the sealed prefix, and seal
cadence therefore cannot make replay quadratic. The effect digest
is maintained over current effect state and updated from the
entries an act changes, not by re-serialising all state per act;
its construction (entry encoding, ordering, hash) is versioned with
the end-state tag, and two implementations agree on digests only
under the same construction version (§10.4). Refused acts enter
neither digest; they are recorded as refusals with their clause
(§1.6) outside the accepted chain. A snapshot (§11.9) carries chain
head, act count, and effect digest, so suffix replay continues the
chain without the prefix.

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

11.9 **Freezing, caching, snapshots (Q50).** A profile document is
frozen at its content hash (§11.2): the document that hashes to the
opening hash is the profile, mutation produces a different profile
with a different hash, and no resolution path may serve mutated
content under an old hash. Implementations cache the resolved
profile and its hash keyed by hash, computed once at opening or
first resolution; re-hashing per act is an implementation defect,
not spec behaviour, and cached content is verified against the hash
on load. Replay is bounded by snapshots: a snapshot records fold
state, history chain head and act count (§10.1a), effect digest,
and every live board's profile hash. **Snapshot equivalence:** for
any split of a log, restoring the snapshot at the split and folding
the suffix yields the same verdicts, refusal clauses, and split
digests as folding the whole log (§10.4). A snapshot is a cache,
never authority: where snapshot and full replay disagree, the full
fold wins and the disagreement is a finding. Pruning is permitted
only over a sealed prefix whose seal (§10.2) and snapshot are both
retained, so pruned history remains verifiable from the chain head.

## 12. Reader (Q12)

Reader views are derived, disposable, labelled; the fold wins over
any view. Required labelling: stratum, approximant, unsupported,
auto-vs-manual consent, forced closure, declared loss, gap objects,
rivalry, contact concentration. Views-compose algebra is parked.
Reader topology distances (coordinate neighbours, phase graph,
observed continuations) are kept separate; refused ≠ unmodelled;
distance is not semantic equivalence.

12.1 **Genero outside the kernel (Q52).** Genero — scheduler,
notifier, executor/dispatcher, adapters, transport, store, identity
and authentication, predicate evaluation, seal witnessing — lives
outside the kernel. The kernel is geometry, fold, refusal,
authority, books, strata, phase, absence, lifecycle, and profile
citation checks; everything that *does* work in the world is
Genero-side or further out. The contracts at the boundary are spec
law, and a Genero component breaking one produces refusals or
findings, never silent legality:
- **One writer per board.** Genero holds the fold and composes acts;
  concurrent composition for one board serialises before the kernel
  sees it. Rivalry (§7.2) is for acts, not for writers.
- **Compose through the bridge.** Every composed act carries a
  coordinate via a bridge record (§1.4); invented kind strings
  refuse. Genero never evaluates legality itself and never routes
  around a refusal: it handles the refusal clause (§1.6) and
  surfaces it.
- **Stratum honesty.** Adapters report what they observed as
  reported, what they intend as projected, and enact only under
  grant (§5.7, §6.2). Work product itself stays outside; its digest
  (§8.4) is cited.
- **Samples are free, not invisible.** Progress samples post nothing
  (§6.3) and are labelled; they are not a side channel for effect.
- **Clock is an actor.** The scheduler notices expiry and composes
  acts; time enters only under an anchor grant (§9), and a reversed
  anchor marks entries unsupported in the Reader (§12).
- **Predicates are identified.** Where Genero evaluates a predicate
  (completeness, quality), the evaluator's identity is part of the
  record and judgement is recorded as GRADE/ATTEST acts (§8.4),
  never as kernel legality computed off-log.
Board granularity (per dispatch vs per programme), severance
identity continuity, and predicate placement are Genero design
choices under these contracts, not kernel questions; the kernel
prices them (depth tax §2.6, opening cost, disposition §4.4) and
refuses what breaks the contracts.

## 13. Transmission and claims (Q10, Q27)

Wire format carries header parity, decode bounds, segment/control
state machine, seals/completeness/cadence/witness as in alpha/
beta-one, subject to AUD-07 parity. Matched legal sequences only:
no byte or speed claim without matched legality, sequence pricing,
depth 1–4, unique-target fallback priced, stated workload and
hardware. Experimental lengths are labelled experimental. Benchmark
before speed claims (card 8) is enforced in spec and gates.

13.1 **Population bounds and distribution before claims (Q49).**
Every byte, speed, or two-byte-address claim states its population
bounds and distribution before the number: boards, grants per board,
books per board, board depth, acts per board, and candidate-set size
for signifier addressing (§2.6), each as a bound and as a
distribution over family, depth, and kind drawn from a stated corpus
(pilot log or declared synthetic). A claim without bounds and
distribution is unmarked and a finding (§1.5). Bounds are also
operational: a board opening or profile declares the population
bounds it operates under, and exceeding a declared bound refuses
(fail-closed) rather than degrading silently into unbounded scans;
indexing by (board, holder) and (board, kind) or equivalent is the
expected implementation shape inside the bounds, and its absence is
priced, not assumed away. Candidate-set distribution is the missing
input to any two-byte claim: until a corpus supplies it, two-byte
lengths are experimental arithmetic, labelled as such.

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

16.3 **Gates (Q29, Q51, Q54).** A gate passes only on named
evidence; otherwise open-with-named-blocker. Waiver is named item +
reason + revisit, never blanket. Scorecard updated per phase.
Adoption is the owner's act alone. Two gates are sharpened by
Q42–Q57: the **signature census gate** — the full 128-row census
(§2.7) complete with discriminating vectors, no extrapolated rows —
must pass before adoption, and the **centre gate** passes only on
discrimination evidence (§3.2), never on pricing or synthetic
proxies. Current standing: decisions and naming done; centre,
signature census, Legal executable, benchmark, serialisation
parity, Reader implementation, owner adoption open; generator
partial.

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
§11.7; Q41 governance §11.8; Q42 derivation front matter §0,
purpose at INITIATE §0.2/§3.1; Q43 monoid formal §2.6; Q44
projected permanent, fresh-act crossing §6.2; Q45 clause precedence
§1.6; Q46 bridge compiles-or-refuses §1.4; Q47 owner under grants
§5.7; Q48 incremental digests §10.1a; Q49 population bounds and
distribution §13.1; Q50 profile frozen/cached, snapshot equivalence
§11.9; Q51 centre discrimination-only §3.2/§16.3; Q52 Genero outside
kernel, contracts §12.1; Q53 typed values §8.4; Q54 signature census
gate §2.7/§16.3; Q55 outside issuance grant-scoped, canonical unit
§8.5; Q56 closure disposition all books, reserve release §4.4; Q57
`m` explicit-open per relation, zero typed §8.6.

Prior decisions carried: cards 1–16 (d-094..d-110), in-rule C,
auto-acceptance d-112, F-bit d-111, anchor authority, d-093 seals,
O rule d-113, Verb Table v1, check discipline, adoption gates.
