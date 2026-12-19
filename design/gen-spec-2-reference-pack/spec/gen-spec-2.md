# STREAM gen-spec-2 — ADOPTED, 2026-12-18; amended 2026-12-18 (secondary-reachable; boundary pin + no syntactic join)

Status: **ADOPTED by Morgen, 2026-12-18, as amended 2026-12-18**
(adoption record, evidence, and named residual waivers in the
reference pack FREEZE.md). This is the same gen-spec-2, amended in
place — not a separate version. **Amendment 2026-12-18
(secondary-reachable):** the 32 M=1,D=1 positions, previously
continuation-only/not initiable with no continuation path defined
(pre-amendment adopted text: 1,340 lines, SHA-256
`e413ed955484d6c42d0ba86cb311c7b64eb73af6397e7d1fc0424b22049850e4`),
become secondary-reachable under §2.8 only: never directly
initiable, usable only by generic act citing a live pending
antecedent at c−1. The amendment is a **declared break** against
the pre-amendment adopted text (§15, declared-breaks SEC-01): acts
at the 32 positions that refused 600 unconditionally may now accept
in the §2.8 form, and accepted M=1,D=0 acts now derive a pending
situation in the fold. It supersedes FREEZE residual waiver 8
("no continuation path defined yet"); it waives no other gate.
Kernel, second-implementation, and conformance-vector evidence for
§2.8 is owed (§16.3, §17) — this text is the law to implement
against, not evidence that any kernel implements it yet.
F1–F6 and G1–G3 owner decisions (2026-12-18) are
applied in this text (Appendix A trace); residual waivers are named
in FREEZE.md and waive no other gate. Drafted best-effort from
Morgen's consolidation answers Q1–Q34 (2026-12-16/17), profile answers
Q35–Q41 (2026-12-17), deep-analysis answers Q42–Q57 (2026-12-17),
decisions d-094..d-113,
gen-spec-1, v0.1d-alpha, v0.1d-beta-one, v0.1d-beta-two, Verb Table v1,
fuse statements, Reader minimum, notification-parameters proposal, and
lab evidence through PR #137 / draft PR #138. Adoption was gated on
the systematic audit program AUD-01..09 or a named waiver (Q20, Q29);
the audit evidence and named residual waivers are recorded in the
reference pack FREEZE.md. Registration and lab merges alone adopted
nothing; Morgen's explicit adoption tap adopted this frozen text.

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
  which M=1,D=1 (32) are not initiable — secondary-reachable
  positions (amendment 2026-12-18, §2.8), named and censused in
  Appendix B, at which no act may initiate directly (direct
  initiation refuses 600 at clause 3, §1.6) and which are usable
  only secondarily, by generic act citing a live pending antecedent
  at c−1 — and 96 are initiable/live. "Secondary-reachable" is not
  a licence to enact there from scratch; the position is reachable
  only through its antecedent situation, never simply by naming
  the verb. Bit weights
  are CHOSEN once, then constitutional. Names are CHOSEN labels;
  coordinate is identity (§2.4).
- **Phase [CHOSEN].** Sample/end/begin/instant as a separate 2-bit
  field (§2.2), giving 512 position-phase forms. Sample purity is a
  chosen law, not a consequence of the coordinate.
- **Roles [STIPULATED pattern].** Every act carries subject and
  object (`s`, `o`) and at least one of kind (`k`) or measure (`m`);
  there is no pure s/o signature. The per-position signature —
  which of k/m is required, optional, explicit-open, or typed-void —
  is fixed by the full census (Appendix B, §2.7), relation by relation (§8.6).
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
Compilation is judged across §1.6 clauses 1, 3, 4, 7, and 8:
clause 8 judges declared-loss completeness and promotion, not
discovery of the coordinate, because coordinate, roles, and the
canonical digest are outputs of compilation and cannot precede it.

1.5 **Precedence (Q21).** Where texts conflict: Q1–Q57 consolidation,
profile, and deep-analysis answers, then adopted owner decisions,
then candidate/proposal text.
Contradictions found by census are findings, never silent preference.
Unmarked claims are findings.

1.6 **Clause precedence (Q45, amended B7/F2).** Refusal is total and
ordered. Every act is checked against the following clauses in
exactly this order; the first failing clause is the refusal clause,
and later clauses are not evaluated for the verdict (a Reader may
show later failures only as labelled non-normative diagnostics).
Equivalence (§10.4) compares verdict, refusal clause, and refusal
code (§10.4 table), so the order is spec law, not implementation
habit; changing it is a declared break (§15). AUD-02 pre-derives
expected verdict, clause, and code from this list before any model
runs. Bridge compilation (§1.4) is judged across clauses 1, 3, 4, 7,
and 8: identity lookup is form, and each assertion the compilation
makes is judged at its own clause.
1. Form and bridge identity: canonical encoding (§10.1), decode
   bounds, header parity, field types; purpose kind listed and
   mappable (§1.4), verb present and known where the act supplies
   it; seal reversal refuses here, 601 (d-093). Derived records
   (pair, category) are derived here and held separately (§10.1b);
   claims about them are judged at clause 11. Compilation lookup only — no
   phase, state, or authority is judged at this clause.
2. Duplicate (F3): identity is the act as submitted — the
   canonical submitted act, name folding included (§2.4); no
   check may mutate the act before this clause in a way that
   changes its digest identity. An identical retry carrying the explicit
   idempotent-retry flag/citation is an accepted no-op: it records
   nothing, consumes no grant use, and never double-produces
   (§7.2). The same identical act without that flag, and a distinct
   act reusing a spent citation, refuse here, 611 — with one named
   exception: a *distinct* secondary act (§2.8) reusing a consumed
   or claimed `secondary_cite` is not a clause-2 duplicate but a
   clause-7 single-use breach, 602; an identical secondary retry
   without the idempotent-retry flag still refuses here, 611, and
   a flagged identical secondary retry is the accepted no-op above
   and never re-consumes its antecedent. A legitimate
   repeat of identical content must carry a distinguishing field;
   identical content is one act.
3. Coordinate: supplied verb folds to the bridge-compiled
   coordinate (§2.4, Appendix B), position in 0–127, signature
   census row exists (Appendix B, §2.7); and either initiable, or
   secondary-reachable in §2.8 form — M=1,D=1 (§0.2) only as a
   generic kind (`act`, `begin`, or `end`) carrying
   `data.secondary_cite` present and listed in `cites`. Direct
   initiation at M=1,D=1, a purpose kind compiling to M=1,D=1, a
   generic secondary act with no `secondary_cite`, or a
   `secondary_cite` absent from `cites` refuses here, 600.
   Whether the citation resolves and pairs correctly is clause 7,
   not this clause; failure of the rest of this clause refuses 600.
4. Roles, typed shape, and identity form: bridge role sources and
   required s/o/k/m present or explicit-open where the Appendix B
   row permits (§8.6); typed value well-formed (§8.4); absence
   typed, never wildcard (§7.1); identity fields (holder, member,
   boundary, owner, genealogy, offer and interval keys) are never
   explicit-open; opening centre fields and their closed
   vocabularies (§3.2–§3.3, §4.2), grant scope shape including
   uses ≥ 0 at creation (zero is the born-empty bottom, §5.2),
   and posting field form are
   judged here.
5. Stratum and F derivation: enacted-only kinds refuse in reported
   or projected stratum (§6.1–§6.2), 701; F/stratum tag derived
   from the coordinate and checked (d-111) in every stratum, 500
   on mismatch. O is judged at clause 6, where its comparator
   exists. Secondary acts (§2.8): only enacted stratum at F=0 can
   claim, close, consume, release, or revoke; a reported secondary
   act (F=1) and a projected secondary act (F=0) are record-only
   in every phase and effect nothing. F and stratum must match the
   antecedent exactly — that pair check is clause 7, 601, because
   the antecedent is resolved there; the F/stratum tag itself is
   judged here, 500.
6. Board, state, and O derivation: board exists at its monoid
   address (§2.6) — for GENESIS, does not yet exist; state admits
   the act, no resurrection (§4.1), suspended-board exempt kinds
   named; successor and sender boards exist and admit the act;
   close-offer liveness is board state and is judged here;
   profile identity is the opening hash (§11.2). Then O derived
   from roles against the board owner boundary and checked
   (d-113), GENESIS O=⊥, unresolvable principal or mismatch
   refuses 500 at this clause.
7. Phase, interval, and citation: bridge phase match, sample
   purity, end-without-begin, interval state (§6.3); citations
   resolve, settlement and records citations are single-use and
   kind-matched, projection citation resolves to a projection on
   the same board (§6.2). A sample posts nothing in any stratum.
   Record-only acts (sample phase, non-enacted generic act) that
   pass clauses 1–7 accept here as records: clauses 8–13 are not
   evaluated, nothing posts, no grant use is consumed (§2.2).
   Secondary citation and phase (§2.8) are judged here: the
   `secondary_cite` digest resolves to a prior accepted act or
   refuses 603; a resolved citation that is the wrong pair —
   coordinate not c−1, F/S/O/R mismatch, different board, stratum,
   or frame, s/o/k mismatch, `m` outside its relation bound,
   antecedent not a live pending situation, or cross-stratum
   citation — refuses 601; a distinct enacted secondary act citing
   an antecedent already claimed by a live secondary begin or
   already consumed refuses 602 (the completing end of that same
   secondary begin is the same use, not reuse). Record-only
   secondary form (sample phase, reported, projected) is no
   exemption from citation, pair, or phase law, and consumes
   nothing. **Strict phase in every stratum (G1):** record-only form is no
   exemption from phase law. An end-phase act with no live begin
   for its interval key refuses here, 603, in enacted, reported,
   and projected stratum alike; a reported or projected end is
   not a way to record a closure that never began. A fact that
   something ended, reported without its begin, is stated as a
   sample or instant record (NOTE), never as end phase. Which
   purpose kinds may take sample/record-only form beyond this
   exit stays named open (§17); the phase law inside the exit
   does not.
8. Bridge effect: declared-loss bridge record present and complete
   for the purpose kind (§1.4); profile promotion bridge present
   where claimed (§11.6). For base kinds with a complete bridge
   record nothing can fail at this clause; it exists so promotion
   and future kinds refuse here rather than silently.
9. Board time: horizon deadline and review state, anchor validity,
   freshness bound (§9), horizon-exempt kinds named. Grant expiry
   is not judged here; it is judged inside clause 10, because
   expiry is a property of a covering grant.
10. Authority at the effect moment, in this sub-order: grant held
    by the actor on this board, ancestor grants live and still
    nesting (§5.2); revoked and exhausted grants are final;
    coverage — action, scope explicit (§5.4), counterparty, kind,
    placement, amount, nesting of any grant minted, in-rule C
    both sides (§5.3), self-consent and anchor scope (§5.4, §5.6),
    posting boundary admitted and posting grant covering (§8.7,
    F4), owner under grants with no bypass (§5.7), outside
    issuance grant-scoped (§8.5); secondary authority (§2.8) —
    an enacted secondary act requires a live covering grant whose
    action names the secondary verb or is explicit-open (OPEN),
    and standing: the actor is the antecedent's actor, the board
    owner, or the holder of that verb/OPEN grant; standing is not
    a bypass, the first two still require the grant (§5.7), and a
    `may` secondary act naming `data.target_grant` additionally
    requires that grant inside the covering grant's scope and
    revoke standing under §5.2; expiry last — an
    otherwise-covering grant (own or ancestor) expired at the
    effect moment refuses 705, and only then. Citing a grant by
    id never changes the clause, and no handler may rewrap an
    authority refusal into a different code.
11. Books, category, and closure disposition: a secondary act
    (§2.8) posts no book leg, births no book, and derives no pair
    or category record in any relation; a `to` secondary act only
    releases recorded pending quantity (§2.8), and a claimed pair/
    category code on a secondary act refuses here, 712. Canonical unit
    declared and matching (§8.5); category law where declared
    (§8.8) — kind defined, axes triple legal, claimed pair or
    category equal to the derived record, no kind redefinition,
    refusal 712; conservation, balance, reserve discipline,
    one-place placement; closure disposition complete where the
    act closes (§4.4), reserves released explicitly. A kernel
    without the category layer refuses category kinds here, after
    authority, never before it.
12. Profile: added refusals, parameter bounds, narrowing claims,
    promoted fields (§11.4–§11.6), severance successor continuity,
    judged after base legality.
13. Contact: homomorphism or refusal, receiver admission under the
    receiver's profile (§11.7), unit mismatch at contact (§8.5).
An act passing all applicable clauses is legal in both layers
(§1.3) and commits atomically; a refused act consumes no grant
uses, posts nothing, and changes no state, including the submitted
act's digest identity (§7.3).
## 2. Geometry: the 128 (Q10, Q16, Q18)

2.1 Coordinate `c = 64F + 32S + 16M + 8O + 2R + D`: F frame/world,
S sign/substance, M fact/possible, O self/other, R relation
(in/is/may/to), D direction. 128 positions; phase is a separate
2-bit field, giving 512 position-phase combinations.

2.2 Phase: sample 00, end 01, begin 10, instant 11. Sample is gauge
reading, distinct in kind: it posts nothing, takes no reserve,
settles nothing, consumes no grant use, in any stratum (Q7).
Phase law is strict in every stratum (G1): end closes a live
begin or refuses 603 at clause 7, including record-only
(reported/projected/sample-adjacent) form; no stratum mints an
interval by closing it. Secondary phase (§2.8): instant closes
the pending situation at once; begin opens a secondary interval
only by claiming a live antecedent and applies no relation effect
yet; end closes that secondary interval, applies the relation
effect, and consumes the antecedent; sample cites the antecedent
as a record only and claims and consumes nothing.

2.3 Axes are **stipulated**. Generator gen-2 derives 128 positions,
768 continuations, 16 stems matching the draft table; axis minimality
is unproved (96 live positions). Axis-deletion probes are gated
evidence (AUD-07), not spec changes. Keep F and O; test S hardest.

2.4 **Naming (amendment 2026-12-19, d-131; declared break
CASE-01).** Verb Table v1 verbatim, 128/128 unique names, one
name ↔ one coordinate; name is never identity without coordinate.
c117 UNPETITION, c125 UNASSIGN stand. The normative table is
Appendix B (F1): generated, hash-bound, all 128 rows; a name or
coordinate not in Appendix B refuses at clause 1/3 (§1.6).
Names must not be case-sensitive: case is presentation, never a
distinction the log can strand value or authority behind (owner
rule 2026-12-03; Q16; mechanism cards 2026-12-19, d-131). The
pre-amendment text cited d-039 here in error: d-039 is the
2026-12-08 v0.1c scope decision, not a case decision; the
case-folding decision is d-131, appended forward-only, and no
decision id renumbers.

**Fold point.** Folding is part of canonicalisation (§10.1): at
parse, before canonical encoding and digest, every name position
(below) folds ASCII `A`–`Z` to `a`–`z`, and the folded spelling
is the canonical act. Act digest, receipt, log chain, frame,
citation, history and seal digests, and any envelope signature
(Writer/Bonjour sign the folded form) are computed over the
canonical act, so two submissions differing only in name case
are the same act: unflagged, the second refuses 611 at clause 2;
flagged idempotent retry is the accepted no-op (§1.6 clause 2,
§7.2). This is definition, not mutation: "the act as submitted"
(clause 2, §7.2) and the gross legs "exactly as submitted"
(§8.1) mean the canonical submitted act, and no check folds,
normalises, or rewrites anything after submission identity is
fixed (§10.1b). A name that cannot fold into the grammar below
refuses rather than being normalised into a different name:
canonical-or-refused (§10.1).

**Closed grammar, two tiers.** Canonical names are closed
lowercase ASCII. There is no Unicode casefold and no
normalisation: a non-ASCII character in a name position refuses,
it does not fold. Full human names — case, accents, non-Latin
scripts — live in display annotation, never in identity.
- **Core tier.** One segment:
  `[a-z][a-z0-9]*([-_][a-z0-9]+)*`, 1–32 chars after folding:
  starts with a letter, separators single and internal, never
  leading, trailing, or doubled. Core positions: verb names and
  grant actions naming verbs; purpose-kind names (`POST` folds
  to `post`, then must still be listed/mappable or refuse 600);
  board names; boundaries and book keys; substance kinds and
  amount kind, including kind declaration and reference (§8.5a:
  declaring `Coin` where `coin` is declared is redefinition of
  the same kind, and `Material` references declared `material`);
  principals in every role (actor, holder, member, owner,
  beneficiary, counterparty); grant scope name fields
  (counterparty, boundary, kind); interval and offer ids;
  genealogy references; facet names and facet values;
  profile/sector names; identity role values; and closed
  vocabulary words (horizon, reason-relation, suspension mode,
  pace, placement, phase, stratum — `Bounded` folds to
  `bounded` and is then judged against the closed set, §3.2).
- **Composition tier.** Colon and slash are composition syntax
  only, never free separators inside a core name. A boundary is
  a core name or `outside:<name>`: the `outside:` prefix is
  reserved composition owned by this section, folds with the
  name (`Outside:Stores` is `outside:stores`), and is the only
  colon form a boundary may take; the source name is core tier.
  Path ids (registry, bridge, schema, profile) are
  `segment(/segment|/version)+` with version `[0-9]+` or
  `v[0-9]+`, each segment core tier, whole id ≤64 chars. Request
  keys are composition of core/hex segments joined by `-` or
  `:` (including generated and facet-subkey forms), ≤64 chars
  whole, folded before any idempotency or directory use. The
  derived reserve book key `<boundary>:reserve` is kernel-owned
  composition: it is derived from the folded boundary, is never
  a submittable or admissible boundary name, and a submitted
  boundary `ops:reserve` refuses under this section instead of
  colliding with the reserve book of `ops` (§8.1).
- **Exact tier — never folded.** Unit values (below); the
  header alphabet, whose case is code; typed digests and
  citations (`sha256:<64 lowercase hex>` exactly, §8.4 — no
  silent normalisation; a facet-assertion subject digest in the
  `s` role position is this exact tier, not a boundary name);
  generated ids (minted grant ids and
  their kin match exactly; a case variant is a different,
  unknown id, not a fold); and explicit-open, which is a typed
  value, never a name string: `OPEN` submitted in a name
  position refuses, and `open` is reserved in name positions so
  that case never decides legality.
- **Not names.** Purpose, note, and question text, and display
  annotation, are untouched by folding and by the grammar;
  they remain digest-bound text (§8.4).

**Units, by field position.** The units exception is positional,
not lexical. A unit *value* — canonical unit in a kind
declaration or opening unit table, unit in a posting leg, grant
scope, or issuance grant (§8.5, §8.7) — is exact: case is
meaning, `KG` does not match declared `kg`, and mismatch
refuses as before (710/708 by clause, §10.4). The kind *name*
`unit` is an ordinary core name and folds (`Unit` is `unit`);
what it names does not make its values names. No other position
inherits the exception by spelling.

**Refusal.** A value in a name position that, after `A`–`Z`
folding, is outside its tier's grammar — non-ASCII, leading
digit or separator, doubled/trailing separator, over length,
free colon/slash, `*` wildcard, reserved `open`, a colon form
other than `outside:<name>` in a boundary — refuses **711 at
clause 1** (canonical form, §10.4), before duplicate identity
is judged. Grammar-valid but unknown or unlisted names keep
their existing refusals (unknown verb/purpose kind 600,
undeclared kind 712, closed-vocabulary outsider clause 4);
folding never mints vocabulary and never widens authority: a
grant action `POST` folds to `post` and authorises exactly
`post`, and `*` authorises nothing because it refuses.

**Declared break CASE-01 (§15).** Against exact case-sensitive
comparison (v0.1b §5.1) and against every log already written:
acts differing only in name case merge into one act and one
book/boundary/kind/principal; digests, citations, history, and
seals change for mixed-case logs only — a log already wholly
canonical replays unchanged in verdict, clause, code, and
digests; previously accepted outside-grammar names (for
example a colon-bearing kind such as `seed:item`, a `*` grant
action, a non-ASCII or over-length name) now refuse 711.
Migration of a mixed-case log is an explicit declared-break
conversion that folds names and re-derives digests; it is never
a silent rewrite of recorded acts.

2.5 **Derivation.** F, S, O are derived from roles and checked, not
trusted from the wire. F is stored and checked (d-111): dropping or
deriving it would accept a src-stripped reported grant as enacted
authority and saves no bytes. O rule (d-113, role sources pinned G2): O tracks where effect
lands. The O-relevant principal is read from exactly one named
role source per relation — never from the actor by default, and
never guessed from a generic principal field:
- `to` — the destination boundary's owner (`destination_owner`
  role; for a posting act, the owner of the `to_boundary`);
- `may` / grant — the beneficiary (`for` role, else the grant
  holder named in the act);
- `is` — the named thing's owner (`owner` role);
- NOTE — the noted work's owner (`noted_owner` role);
- `in` — the member being admitted/enclosed (`member` role);
  where no member is named, the boundary's owner
  (`boundary_owner` role). The member is first because the
  effect lands on the member's standing; the boundary owner is
  the fallback only when the act names no member.
Comparator is the owner boundary declared in GENESIS; derived
O = 0 iff the O-relevant principal is that owner boundary,
else 1. GENESIS itself O=⊥. If the named role source is absent
or does not resolve to a principal, O is unresolvable and the
act refuses 500 at clause 6 (§1.6), where the board owner
comparator exists; a declared O disagreeing with the derived O
refuses 500 at the same clause. F derivation is clause 5. The
beneficiary choice is a stipulated semantic commitment; step-9
O doubling remains unproven.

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

2.7 **Signature census (Q54, F1).** Appendix B is the normative
census: one generated, hash-bound row for every one of the 128
positions — M=1,D=1 rows marked secondary (secondary-reachable,
not initiable, §2.8; amendment 2026-12-18),
not omitted — stating coordinate, verb, F/S/M/O/R/D bits,
reachability, required/optional shape of s, o, k, m (§8.6), and
typed-value class (§8.4). A position with no Appendix B row, or a
supplied verb folding to a different coordinate, refuses at
clause 3 (§1.6). The census as applied is relation-level: shape
is fixed by relation (in/is/may/to), and **per-verb exceptions are
none evidenced** — no row claims a per-verb exception, and adding
one requires a discriminating vector and a regenerated,
re-hashed Appendix B. Admitted phases/strata, authority required,
and books effect are stated by §2.2/§6, §5, and §8.6–§8.8
respectively, not per row. Relation-pattern counts (half the
initiable positions force m, a quarter post quantity) are evidence
about the census, never a substitute for it. Discriminating
vectors per row remain an adoption gate (§16.3); F1 puts the table
in the spec, it does not manufacture that evidence.
2.8 **Secondary-reachable positions (amendment 2026-12-18).** The
32 M=1,D=1 positions are secondary-reachable, never initiable.
This section is the whole law for them; verb connotation adds no
effect beyond the relation rules below, and no per-verb exception
is evidenced (§2.7).

- **Form.** A secondary act is usable only as a generic kind —
  `act`, `begin`, or `end` — with the secondary verb supplied and
  folding to coordinate c (M=1,D=1). Direct initiation, and any
  purpose kind compiling to c, refuse 600 at clause 3 (§1.6); a
  future purpose-kind bridge to a secondary position requires a
  further declared amendment with vectors. `kind=begin` carries
  begin phase, `kind=end` end phase, `kind=act` any phase; a
  kind/phase mismatch is a bridge phase mismatch, 600 at clause 7.
- **Citation.** The act states `data.secondary_cite`, the digest
  of its antecedent act, and that digest is listed in `cites`.
  Absent `secondary_cite`, or a digest not in `cites`, refuses 600
  at clause 3. A digest in `cites` that resolves to no prior
  accepted act in the fold refuses 603 at clause 7. The citation
  is digest-bound in the canonical form like every citation
  (§10.1); naming a verb, board, or interval key is not a citation.
- **Antecedent and pending situation.** The antecedent is a prior
  accepted act at coordinate c−1 — same F, S, O, and R, M=1, D=0 —
  on the same board, in the same stratum and frame. An accepted
  M=1,D=0 act in instant or begin phase derives a *pending
  situation* in the fold, keyed by its digest and carrying its
  actor, board, stratum, roles, and (for `to`) pending quantity;
  sample phase derives none, end phase derives none (it closes
  its own interval), and a refused act derives none. A pending
  situation is *live* until an enacted secondary act consumes it,
  a live secondary begin claims it, its own begin interval ends,
  existing relation law closes it (e.g. the grant it names is
  revoked), or its board closes/severs/exhausts with the pending
  item dispositioned (§4.4). No pending TTL is invented here;
  horizon and anchor law (§9) apply as to any act. A resolved
  citation that is not exactly this antecedent — wrong coordinate,
  F/S/O/R mismatch, different board, stratum, or frame, or not a
  live pending situation — refuses 601 at clause 7. Cross-stratum
  citation is a wrong pair, 601, never a promotion (§6.2).
- **Roles.** `s`, `o`, and `k` match the antecedent's roles
  exactly, canonical equality including typed absence or
  explicit-open form where the Appendix B row permits it; identity
  roles are never explicit-open (§1.6 clause 4). `m` follows its
  relation (§8.6) against the antecedent: `in` — if stated, equal
  to the antecedent's location reference, else the row's
  optional/explicit-open shape; `is` — typed value required and
  canonically equal to the antecedent's typed value (void equals
  void); `may` — limit optional/explicit-open as the row permits,
  and a stated finite limit does not exceed a stated finite
  antecedent limit (narrowing an explicit-open antecedent limit
  to a finite limit is allowed; widening a finite one refuses);
  `to` — quantity required, integer ≥ 1, and not greater than the
  antecedent's pending quantity. Any role or `m` mismatch against
  the antecedent refuses 601 at clause 7; `m` malformed in itself
  (typed zero where quantity ≥ 1 is required, dummy quantity for a
  typed value) refuses at clause 4 as before (§8.6).
- **Phase and single use.** Enacted instant: claims, applies the
  relation effect, and consumes the antecedent in one act.
  Enacted begin: claims the antecedent and opens a secondary
  interval keyed by the `secondary_cite` digest; it applies no
  relation effect yet, and no other secondary act may cite that
  antecedent while the interval is live. Enacted end: closes that
  live secondary interval — citing the same antecedent, with the
  same roles — applies the relation effect, and consumes the
  antecedent; it is the completing half of the same secondary
  use, not reuse. An enacted end with no live secondary begin for
  its citation refuses 603 at clause 7 (G1); it does not fall back
  to instant form. Sample phase, in any stratum, cites a live
  antecedent as a record only: it claims nothing, consumes
  nothing, applies no effect, and consumes no grant use. Enacted
  secondary citation is single-use: a distinct enacted secondary
  act citing an antecedent already claimed or consumed refuses
  602 at clause 7. Duplicate law (§7.2) is unchanged around it:
  an identical secondary retry without the idempotent-retry flag
  refuses 611 at clause 2; a flagged identical retry is an
  accepted no-op and never re-consumes.
- **Strata.** F must match the antecedent and stratum must match
  exactly. Only enacted stratum at F=0 claims, closes, consumes,
  releases, or revokes. A reported secondary act (F=1) is
  record-only in every phase, citing a reported antecedent; a
  projected secondary act (F=0) is record-only in every phase,
  citing a projected antecedent, and never crosses (§6.2).
  Record-only secondary acts still pass clauses 1–7 in full —
  citation, pair, roles, and phase included — then accept as
  records under the clause-7 exit: clauses 8–13 are not
  evaluated, nothing effects, no grant use is consumed, and the
  antecedent remains live and unconsumed in its stratum.
- **Authority (clause 10).** An enacted secondary act requires a
  live covering grant at the effect moment whose action names the
  secondary verb (case-folded, §2.4) or is explicit-open (OPEN),
  with scope, counterparty, kind, amount, nesting, and expiry
  judged as for any act (§5, §1.6 clause 10); grant uses count
  once per enacted secondary act, begin and its completing end
  each counting as the acts they are. Standing: the actor is the
  antecedent's actor, the board owner, or the holder of that
  verb/OPEN grant. Standing confers no authority by itself —
  antecedent actor and board owner alike still require the
  covering grant; there is no owner or antecedent bypass (§5.7).
  No covering grant, or no standing, refuses 702 at clause 10.
- **Effect, by relation.** The effect closes the pending
  situation; the antecedent act remains in the log and history
  digest, marked closed-by the secondary act in the Reader (§12).
  Nothing is edited, deleted, or undone (§7.3). `in`: the pending
  membership/boundary situation ends; the secondary act does not
  itself admit or remove a member, close or sever a board, or
  move books — those remain their own bridge acts. `is`: the
  pending assertion/declaration situation ends; a kind, unit, or
  category definition made by the antecedent is not un-defined,
  and born books stand (§8.7). `may`: the pending
  permission/request/allowance situation ends; if
  `data.target_grant` names a grant, that grant is revoked at the
  effect moment — descendants die with it, completed acts stand,
  pending consent under it dies (§5.2) — provided the named grant
  is live, on the same board, inside the covering grant's scope,
  and the actor holds revoke standing under §5.2 (granter or
  root); an unresolved `target_grant` refuses 603 at clause 7, a
  resolved grant on another board or already revoked/exhausted
  refuses 601 at clause 7, and absent `target_grant` revokes
  nothing. `to`: the recorded pending quantity is released by the
  secondary act's quantity — the pending/reserve-like record is
  decremented and closed, and any unreleased remainder
  (antecedent quantity minus released quantity) is recorded
  explicitly in the fold as returned remainder, never silently
  absorbed and not re-citable under the consumed antecedent. A
  secondary act in any relation posts no book leg, births no
  book, takes no reserve, and derives no pair/category record
  (§8.7–§8.8); release of pending quantity is not a posting, and
  moving quantity in the books remains a posting act under F4.
- **Closure disposition.** A live pending situation and a live
  secondary interval are pending items for §4.4: a closing act
  dispositions each by name (settle, transfer, or typed gap), and
  a claimed-but-unended secondary interval is never silently
  dropped or completed by closure.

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
**Closed centre vocabularies (F5).** Horizon takes exactly one of
`instant`, `bounded`, `standing-with-review`, `generational`,
`parked` (§3.3); reason-relation takes exactly one of `serves`,
`refines`, `replaces`, `contests`, `watches`; suspension mode
takes exactly one of `suspend-while-consuming`,
`suspend-while-holding` (§4.2). A value outside its closed set,
omission, or explicit-open in place of a centre value refuses at
clause 4 (§1.6); profiles may narrow, never extend, these sets
(§11.4). Purpose and pace remain typed declared annotation (§3.2
above): present, digest-bound, never silently absent, and not
legality-bearing in the base kernel unless promoted (§11.6).
**GENESIS / opening field list (F5).** A GENESIS (and, mutatis
mutandis, a board opening) states explicitly: owner principal and
owner boundary (identity fields, never explicit-open, §1.6
clause 4); parent board citation (GENESIS: none, O=⊥, §2.5);
profile identity hash and every profile parameter value or
permitted explicit-open (§11.2, §11.5); centre fields — horizon,
reason-relation, purpose, pace, suspension mode — from the closed
vocabularies above; deadline where §3.3 requires one; placement
of books/registers (§8.2); kind-tree roots with canonical units
declared or cited (§8.5); and the initial grants explicitly —
holder, scope, uses (≥ 0, §5.2; zero states a born-empty bottom
owner grant authorising nothing), expiry — which are the whole of
the owner's starting authority (§5.7). No field on this list is
supplied by default; omission refuses at clause 4.

3.3 **Horizon (F5).** Horizon is a time-shape declared at
initiation, exactly one of the closed set `instant`, `bounded`,
`standing-with-review`, `generational`, `parked`. A `bounded`
horizon **requires a deadline**: omission or explicit-open in
place of the deadline refuses at clause 4 (§1.6), and acts after
the deadline refuse at clause 9 (board time), horizon-exempt
kinds named in the bridge record. `instant` names its instant as
its deadline; `standing-with-review` states its review point;
`generational` and `parked` require no deadline, and a deadline
stated for them is typed and digest-bound, never silently ignored.
Horizon expiry/review is legality-bearing in the purpose layer and
compiles through the bridge (§1.4).

## 4. Lifecycle (Q4)

4.1 States: open, suspended, closed, exhausted, severed
(terminal; books transferred to successor, genealogy declared). Suspension is
distinct from closure and exhaustion. **No resurrection:** exhausted
or closed never returns; continuation is a new initiation citing the
closed system as parent, books inherited by transfer, genealogy
declared. Either it never died, or it is born again with parentage.

4.2 **Suspension mode (F5)** is declared at opening, from the
closed set of exactly two values, and unchangeable by amend:
`suspend-while-consuming` (clock/horizon keeps running; resume may
become illegal, judged at clause 9) or `suspend-while-holding`
(horizon pauses; parent bears holding cost, declared). Any other
value, omission, or explicit-open refuses at clause 4 (§1.6).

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
Pending items likewise settle, transfer, or become typed gaps —
including live pending situations and claimed secondary intervals
(§2.8), which closure neither completes nor silently drops.
Never silent absorption. Disposition is checked before the state
flip and commits atomically with it (§1.6); a closure with any
undispositioned book or unreleased reserve refuses and the board
stays open. Close-offer liveness (accept/refuse without a live offer,
duplicate live offer) is board state judged at clause 6 (§1.6);
disposition completeness is clause 11, after authority. The seven
authority cases from draft PR #138 (including
acceptance without offer, grant creation by stranger) are mandatory
settling vectors before any kernel claim.

## 5. Authority (Q5, Q13)

5.1 **Fail-closed matrix.** The spec contains an act × actor × state
matrix, extended with placement, profile, and bridge cells (Q22).
Unlisted cells refuse. Expected verdict and refusal clause are
pre-derived before any model runs (AUD-02). Authority is checked at
the effect moment, never assumed from earlier state.

5.2 **Authority only narrows (F6).** Amend re-runs creation
guards, never widens, never resurrects; validity nests inside the
granter; uses count once per act; revoke and exhaust are final.
Amend raising grant uses is a declared break against this law.
**Boundary pin and no syntactic join (amendment 2026-12-18,
owner decision, card 1A).** Grant comparison — "narrower than",
the relation delegation, attenuation, and child-no-wider checks
depend on — is pinned to the board: a grant's boundary is not a
dimension of the permission order, so boundary differences neither
narrow nor widen, and chained narrowing is transitive over the
remaining dimensions (actions, counterparty/kind scope, uses,
expiry, amount limit, placement). Boundary still governs where
acts land: admission (§5.3), placement, and posting destination
scope (§8.7, F4) are judged at effect as before. **No operation
may combine two grants by syntactic join** (field-by-field union):
holding two grants means each act is authorised by one named grant
alone, never by a merged cross-term combination neither grant
authorises. A presentation of everything a principal can do is a
list of grants, never a merged grant. Meet (greatest common
narrower grant) may be computed where it exists and must refuse
where it does not; disjoint scopes have no common narrower grant
and none is invented. Evidence: EXT-WORK-022 probe — boundary in
the order gave 1,568/1,259,712 transitivity violations and 144
mutually-narrowing pairs; pinned, 46,656/46,656 triples pass;
syntactic join authorised a cross-term in 2,659/4,000 sampled
pairs. Declared break PIN-01 (§15): a minted grant naming a
different boundary than its covering grant, previously refused as
widening, may now mint if it narrows on every compared dimension;
its acts still land only where admission and destination scope
allow.
**Born-empty grant (amendment 2026-12-18, owner decision,
sub-card 1B; supersedes the F6 uses ≥ 1 creation rule).** A grant
may be minted authorising nothing: explicit empty actions and/or
uses = 0. It is the recorded bottom of the permission order —
narrower than every grant, whatever its stated scope dimensions,
so attenuation to nothing and "granted nothing, on the record" are
sayable without spelling them revocation. The bottom authorises
nothing: every act standing on it refuses 702 at clause 10 —
posting, granting, delegating, admitting, anchoring, generic acts,
and holder amend/delegate standing derived from the grant itself;
absence is never wildcard, and empty is not explicit-open.
Omission or null actions/scope still refuses 704 at clause 4;
negative uses still refuses 710. Minting a bottom grant is itself
an act judged under the granter's own covering grant; the bottom
confers no minting authority on its holder. Amend narrowing a live
grant to empty actions or zero uses is legal; amend widening a
bottom back up refuses, and revoke/exhaust remain final — no
resurrection. Granter/root revoke of a bottom grant stands on
granter standing, not on the bottom grant. Self-consent stays
admit-only (§5.4); a consent stated with uses = 0 is recorded and
admits nobody. Meet of disjoint scopes may be represented by the
bottom where a meet operation is defined; no meet operation is
invented by this amendment, and where none is defined meet still
refuses rather than inventing a grant. Declared break EMPTY-01
(§15): empty-actions mint previously refused 704 and uses = 0 mint
previously refused 710; both now accept as bottom, and no act
under either is authorised.
**Revoke addressing:** only the granter or root may revoke a
grant; a revoke by anyone else refuses at clause 10. A `may`
secondary act revoking via `data.target_grant` (§2.8) is under
this same rule, plus its verb/OPEN covering grant; secondary form
widens revoke standing for no one. Revocation
kills the grant and every descendant grant minted under it at the
effect moment; completed acts under any of them stand (§7.3), and
pending consent under a revoked grant dies with it (§5.4).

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
door and is labelled as such. **Self-consent (F6)** — pre-consent
where consenter and beneficiary/member are the same principal — is
allowed only scoped, on the same terms as any auto-acceptance:
counterparty, kind, boundary, uses, and expiry stated explicitly,
minted under a covering grant at clause 10 (§1.6), and **never
unbounded**: at least one finite bound (uses or expiry) is
required, so explicit-open on every dimension refuses at clause 4.
Self-consent creates no authority the consenter did not already
hold under grant; it is consent mechanics, not a mint.

5.5 **Consent mechanics** are kernel: consent-seeking is a log act,
pending-consent composition is first-class, partial consent is
first-class, standing grants carry provenance, refusal names the
missing consent. Numeric parameters — expiry, rate, delegation
depth, offline behaviour, channel — are profile-level, declared in
the opening, fail-closed by default (Q13). Notification parameters
proposal supplies candidate values, none adopted by this draft.

5.6 **Anchor authority (F6, Q15).** Anchor authority is
grant-scoped like every other authority: root is the default
holder, the anchor grant is delegable only within its scope —
board, rate, maximum jump, validity — and revocable; delegation
narrows, never widens (§5.2), and a delegated anchor grant nests
inside its granter. Same mechanism for single authorities and
shared groups. Reversal/revoke is by root or granter only (§5.2);
descendant anchor grants die on revoke, completed acts stand, and
the Reader marks entries after a reversed anchor unsupported (§9,
§12). Anchor validity/freshness is board time, clause 9; the
anchor act's own grant coverage and expiry are clause 10 (§1.6).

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
Strict sample purity in any stratum; strict phase in any stratum
(G1) — end without a live begin refuses 603 at clause 7 even in
record-only form, and a begin/end pair is one interval in one
stratum unless a bridge record (§1.4) states the crossing.
Sample rows r4b/r5b and strict Legal() default are carried as
declared breaks against v0.1c. Secondary acts (§2.8) follow the
same strata law: enacted F=0 effects, reported F=1 and projected
F=0 record-only, F and stratum matching the antecedent exactly,
cross-stratum citation refusing 601 at clause 7.

## 7. Absence, causality, concurrency (Q8, Q17)

7.1 Typed absence is kernel in both layers. Absence kinds are
incomparable; there is no supremum and no catch-all. Missing
required role refuses in all phases. Outside identity is
per-counterparty, `outside:<source>`, never `outside:credit`.
Gap objects are typed and digest-bound. Approximants are labelled.

7.2 Causality is explicit citation. Co-caused acts form a co-cause
set jointly producing one effect. **Duplicate classes (F3):**
identity is the act as submitted (clause 2, §1.6); an identical
retry carrying the explicit idempotent-retry flag/citation is an
accepted no-op — records nothing, consumes no grant use, never
double-produces — while the same identical act without the flag,
or a distinct act reusing a spent citation, refuses 611 — except
a distinct secondary act reusing a claimed/consumed
`secondary_cite`, which refuses 602 at clause 7 (§2.8); an
identical secondary retry is under this duplicate law, 611
unflagged, accepted no-op flagged. A
legitimate repeat of identical content must carry a distinguishing
field; identical content is one act. Rival acts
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
never by samples. **Self-post (G3):** a posting whose legs name
the same (boundary, kind) on both sides is legal where authority
and admission otherwise pass: the gross legs are recorded in the
log and digest exactly as submitted, the net effect on that book
is zero, and the balance is unchanged. Balance/overdraw is judged
on the net per (boundary, kind) over the whole act, never leg by
leg in submission order — a self-post does not refuse for
insufficient balance merely because its debit leg is read before
its credit leg. A self-post is not a no-op record: it consumes
grant uses like any posting, births the book if it is the first
committed leg naming the pair (§8.7), and the Reader marks it a
self-post. Reclassification within one boundary is the ordinary
use; a reserve move to the same boundary's reserve book is a
different (boundary, kind) key and is judged on its own balance.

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
  **Amendment 2026-12-19 (Card 1, declared break DIGEST-01):** the
  tagged form is exactly `sha256:<64 lowercase hex>`; a bare 64-hex
  typed digest value refuses 710 at clause 4. No silent
  normalisation — bare and tagged forms never compare equal;
  conversion of a pre-amendment log is an explicit declared-break
  migration. Digest fields are qualified by subject
  (`material_digest`, `act_digest`, `history_digest`,
  `sector_profile_hash`); bare "digest" names no field in schemas
  (Card 2 qualified vocabulary). Internal act/history digest
  constructions (§10.1a) are unchanged by this amendment.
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

8.5a **Kind declaration route (amendment 2026-12-19, declared
break KIND-01).** A kind is declared for a board exactly two ways:
in the board opening's unit table, or by a `define_kind` act
(c18 DECLARE) naming kind, canonical unit, and axes or explicit
no-axes, under grant. Declaration is board-scoped; a kind declared
on one board is undeclared on another. Any act referencing an
undeclared kind — in `k`, in kind data, or in a posting leg —
refuses 712 at clause 11, in every phase and stratum, reported and
sample included: record-only form does not license invented
vocabulary. The `define_kind` act itself is exempt for the kind it
declares. Redefining a declared kind refuses; the chart is
log-bound. Facet assertions (§10.1b derived records aside) ride
this route: `facet-assertion` is an ordinary declared kind, and an
assertion on an undeclared facet kind refuses 712 like any other.

**Amendment 2026-12-19 (owner decisions, declared break KIND-02;
Stream not deployed, no deployed-log migration owed).** Grant
scope is a kind reference: `scope.kind` (and `amount_kind`)
naming an undeclared kind refuses 712, in opening owner/initial
grants and in later grant/delegate/auto-accept acts alike;
prospective permission for a nonexistent kind is not admitted —
declare the kind first, then grant. Kernel built-in kinds
synthesized by bridge compilation — `grant` (revoke/amend),
`admit` (auto-accept), `category-pair` (post_pair), `close`
(closure offers/acceptance/carry-out/force), `clock` (anchor) —
are auto-declared in every genesis/initiate opening unit table:
declared kinds, visible in board units, redefinition refuses,
no board-creation friction and no hidden exemption. Service
kinds (capture, dispatch, publication, …) are not built-ins;
they enter only by board template/profile opening table or
`define_kind`, so simple boards carry no unused services.
Census of remaining synthesized `k` sources, not kind
references: grant/delegate `k` is the action vocabulary
(set-valued), initiate `k` is the parent board identity.

8.6 **The `m` shape per relation (Q57).** Each census row (§2.7)
states the `m` shape for its relation, and the shape is checked at
clause 4 (§1.6):
- **`to`** — quantity required, integer ≥ 1 in the canonical unit
  (§8.5); this is the posting relation. Zero does not post (below).
  The one non-posting `to` form is the secondary act (§2.8):
  quantity ≥ 1 and ≤ the antecedent's pending quantity, releasing
  recorded pending quantity only, posting no leg.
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
(no allowance), distinct from explicit-open (no bound stated) and
distinct from grant uses: uses = 0 mints the born-empty bottom
grant (§5.2, amendment 2026-12-18), while a zero `may` limit is a
stated bound that permits nothing under a live grant. Omission of `may` `m` refuses at clause 4;
explicit-open is the only way to state no bound.

8.7 **Book birth.** A book is not an entry and not an object in the
log. Books is one map keyed (boundary, kind), derived by fold over
`to` legs; balance is the sum of legs, never stored truth. A book
is born at the first committed `to` leg naming its (boundary, kind)
pair. Preconditions checked at admission in clause-precedence order
(§1.6): kind defined by prior `is` (canonical unit §8.5, category
axes §8.8 if declared); boundary admitted by `in`; posting grant
(`may`) whose scope covers boundary, kind, and placement level —
absence of scope refuses, explicit-open typed only (§5.4, §7.1).
**Posting rule (F4), every `to` leg, not only book birth:**
posting requires an admitted boundary **and** a covering posting
grant; a leg naming a boundary never admitted by `in`, or with no
grant covering boundary/kind/placement/amount, refuses at
clause 10 (§1.6), code 702 — there is no implicit admission by
posting and no book birth into an unadmitted boundary. The sole
exception in form is `outside:<source>`, which is not admitted as
a member: issuance from outside is instead grant-scoped, requiring
the issuance grant naming source, kind, canonical unit, maximum
amount, and expiry (§8.5), checked at the same clause. Sample-phase legs post nothing and birth nothing. A secondary
`to` act (§2.8) likewise posts nothing and births nothing: it
releases recorded pending quantity, and the F4 posting rule
neither applies to it nor is satisfied by it.
Kind defined and boundary admitted without a posting: no book
exists, nothing to disposition at closure (§4.4 applies to born
books, including zero/negative balances). Replay re-proves birth
under grants in force at that position; failure reports verdict +
clause. Revocation kills future births and postings; born books and
balances stand. Correction is by later entry, never edit. A profile
may list expected (boundary, kind) pairs in the opening scaffold as
annotation + grant scopes; the book still births only at first leg.
Counting needs a kind and a book, never a whole board; a board is
for purpose, horizon, carved authority, closure, or severance.

8.8 **Category algebra (opt-in).** Classical accounting is kernel
law where declared, never costume forced on non-financial boards.
A kind may declare at definition (`is`) three axes: stock/flow;
normal sign (debit-normal / credit-normal); claim direction —
held by boundary / owed to outside / residual (stock), in / out
(flow). The five categories asset, liability, equity, income,
expense are the five legal triples, derived not stipulated; flipped
sign with same claim is a named contra category; other triples
refuse at definition in every profile mode. Operating/non-operating
is profile refinement, not kernel. Where both endpoints of a
two-leg `to` posting are categorized, pair class is computed from
endpoints, never stored as a verb: 28 unordered workbook pairs =
14 exchange (≥1 stock endpoint) + 4 closing (flow↔equity, codeless,
E' = E + I − X) + 4 barter/netting (expense↔income) + 6
reclassification (same-side flow↔flow); flow↔flow carries code
1110, compound requires 1111 continuation. The 4-bit code assignment
is a stipulated table; classification is the theorem. A claimed code
disagreeing with the computed class refuses. Equation
A = L + E + I − X is checked at seal over categorized kinds;
uncategorized balance is reported separately, never absorbed, and
uncategorized kinds remain legal under conservation alone (§8.1).
Category refusals are clause 11 (§1.6), after authority, code 712.
Profile declares category law enforced (seal refuses) / reported
(warning) / absent (no category law); a child profile may narrow
absent→reported→enforced, never loosen (§11.4). Sign anomaly
(e.g. negative cash) is a named warning, not refusal. Evidence:
category-algebra lab 12 tests, 6/6 mutants; kernel v3 wiring lab
81 tests (59 v2 + 12 + 10), 4/4 mutants, pair computed on posting,
authority via post grants. Named gaps, not hidden: `post_pair` bridge
compilation (Q46) and pair-record presence in log/digest must be
re-evidenced against the current kernel before any adoption claim
— this text settles neither; compound
>2 legs has no pair class; debit-positive convention assumed,
crosswalk convention undecided; contra equation untested against a
real chart. Factory transformation accounting (Petri/recipes) is
profile/sector discipline, not this section.


## 9. Time (Q15)

Anchors-only clock. Wall-clock is never truth. Anchor grants are
scoped and revocable (§5.6). Entries after a reversed anchor are
marked unsupported at view build; kernel verdicts stand. Freshness
requirements are profile-level, declared, fail-closed. Clock shrink
is a named probe family (AUD-02/04), not an assumption. Board
time (horizon, anchor validity, freshness) is clause 9 (§1.6);
grant expiry is judged inside clause 10, last, for an
otherwise-covering grant only.

## 10. Canonical form, seals, equivalence (Q11, Q32)

10.1 Canonical-or-refused: a non-canonical encoding refuses rather
than normalizes silently. Name folding (§2.4) is part of the
canonical encoding, defined before digest; a name outside the
closed grammar refuses 711 at clause 1 and is never normalised
into a different name. End-state identity splits history digest
from effect digest (stream-end-state/2); both are carried.

10.1b **Act immutability (amendment 2026-12-19, owner decision
canonical digest wins; declared break IMMUT-01).** An act's
canonical bytes are fixed at submission. Name folding (§2.4)
precedes that fixing: it is part of canonicalisation at parse,
not a normalisation after judging, and the recorded act carries
the folded names. No kernel process inserts,
fills, normalises, or removes fields after judging; the recorded
act is the submitted act, and the caller's act is restored
unchanged. Act identity is the canonical digest, identical at
submission, receipt, log chain, frame, citation, and replay.
Everything replay derives — covering grant, created grant,
admission provenance, category pair/category, seal digest,
normalised horizon — lives in a derived record keyed by canonical
digest, recomputable by replaying the submitted acts, disposable
like every view, never authority and never part of act identity.
Pending situations and citations key by canonical digest.
Footprints (§10.1a) derive from recorded acts plus their derived
records, themselves recomputed by replay. History digests change
where mutation previously entered identity (IMMUT-01); canonical
act identity is unchanged. Category mode is configuration, not
bound in act identity: wrong-mode replay diverges in derived
records, detected by derived comparison, not refusal.

10.1a **Canonical reorder and history digest (Q48, amendment
2026-12-18, owner card 2; declared break CANON-01).** Canonical
reorder of independent acts is law: the history digest is computed
over the canonical order defined here, not over arrival order.
Two histories differing only by permutation of independent acts
are the same history, digest-equal. Arrival order of independent
acts is not attested by the digest; the log still records arrival
sequence for replay and audit, and dependent relative order is
never changed by the canonical sort. This supersedes the Q48
incremental fold-order chain: appending is no longer O(1) by
construction, and every pre-amendment history/seal digest changes
meaning (CANON-01).

Definitions, normative. Each recorded act has a **footprint**: a
read set and a write set over named resources, derived only from
the recorded history itself — the act's canonical form plus the
opening/mint acts in the same history fixing board deadlines and
grant uses/expiry/parentage. No wall clock, arrival index, or
implementation state enters; unresolvable context degrades
conservatively (finite uses assumed, clock read, sentinel
conflict), never optimistically. Resources include: seen/history
identity and citations; history-all (written by every act, read by
seal); board-state and profile per board; clock; grant registry
per (board, holder), grant and grant-subtree per grant id, finite
uses per grant, grant naming counter; member admission per
(board, member); book per (boundary, kind), book-key set, kind
declaration, placement level and one-place placement; claim,
pending situation, assertion, interval, offer, gaps, consent.
Record-only acts (clause-7 exit) read board/citation/interval
state and write only their own identity. The footprint table per
purpose kind is the reference-kernel `act_footprint` construction
restated in the conformance pack; an implementation whose
footprint differs is a different construction version (§10.4).

Acts **conflict** iff one writes a resource the other reads or
writes, `*` matching any component. Write/write on append/set-add
resources (history-all, book-key set, member, clock) commutes and
is not a conflict; a read of such a resource against a write still
conflicts (seal reads history-all; closure reads book-keys;
posting reads member admission; horizon/expiry read clock).
**Independent** means no conflict. The criterion is sufficient,
not necessary: some conflicting pairs commute in fact (disjoint
additions to one book, grant mints whose only coupling is naming)
and are nevertheless ordered — a declared loss of the ruling, not
a licence to reorder them.

The **dependency DAG** has an edge earlier→later, by arrival, for
every conflicting pair. **Canonical order** is the
lexicographically smallest topological order of that DAG,
tie-break (act digest, canonical bytes). Histories related by
independent adjacent swaps have the same acts and the same
conflict edges, hence the same canonical order. The **history
digest** is the hash chain over canonical order:
H₀ = sha256("stream:canonical-history:v1:empty"),
Hᵢ = sha256(Hᵢ₋₁ ‖ canonical act i). A seal (§10.2) records the
canonical digest of its prefix, the act count, and the effect
digest; a seal conflicts with every other act, so it is a barrier
in canonical order and a sealed prefix is a lower set. The effect
digest is maintained over current effect state; its construction
is versioned with the end-state tag, and two implementations
agree on digests only under the same construction version
(§10.4). Refused acts enter neither digest; they are recorded as
refusals with their clause (§1.6) outside the accepted history.
A snapshot (§11.9) cannot continue the canonical digest from
chain head alone — suffix acts independent of the prefix may
canonically interleave into it — so it carries the canonical
prefix acts (or their digests with footprints) and the footprint
context, except across a seal barrier, where the sealed prefix
digest plus context suffices.

10.2 Seals are irreversible (d-093): pack binds and peer pins are
seals, never reversible; correction is a later bind or pin; kernels
keep refusing 601.

10.3 Invariance status is listed per transformation — interleaving,
rename, board-path prefix, F-flip outside sealed segment — as proved,
tested with denominator, or untested. Untested is never implied.
Interleaving of independent acts (§10.1a) is digest-invariant by
law from amendment 2026-12-18 (CANON-01); rename, board-path
prefix, and F-flip remain as listed, not implied by it.

10.4 **Equivalence and refusal codes (Q32, F2).** Two
implementations, variants, or a profile promotion are equivalent
only on: same verdict, same refusal clause, same refusal code,
same split history/effect digests, same declared-loss and gap
objects, on a stated corpus and bound. Anything less is partial
equivalence with denominator stated. Unmodelled is never
agreement. Codes do not identify clauses — several codes span
clauses — so equivalence compares clause and code separately.
The normative code table (codes actually in use; derived from
the B7 amendment and this spec, with the kernel `CODES` dict
grepped only to list codes and check for any the texts miss —
602 is in use but absent from that dict, and no 709 is assigned):

| code | clause(s) §1.6 | meaning |
|---|---|---|
| 500 | 5, 6 | derivation mismatch: F tag (clause 5); O mismatch/unresolvable (clause 6) |
| 600 | 1, 3, 7 | unlisted/unmappable purpose kind or unknown verb (1); verb≠compiled coordinate, M=1,D=1 direct initiation / purpose-kind compilation / generic form without `secondary_cite` in `cites`, no census row (3); bridge phase mismatch, incl. secondary kind/phase mismatch (7) |
| 601 | 1, 7 | seal reversal / cross-frame undo (1); settlement identity already sealed/single-use breach (7); secondary wrong pair — antecedent not c−1 same F/S/O/R, different board/stratum/frame, s/o/k or `m` mismatch, antecedent not live pending, cross-stratum citation, `target_grant` wrong board or already revoked/exhausted (7) |
| 602 | 7 | settlement/records citation already recorded or reversed; distinct enacted secondary act reusing a claimed/consumed `secondary_cite` (§2.8) |
| 603 | 7 | end without live begin; unresolved citation, incl. unresolved `secondary_cite` or `data.target_grant`, and enacted secondary end with no live secondary begin |
| 611 | 2 | duplicate: identical act without idempotent-retry flag, incl. identical secondary retry, or spent-citation reuse (F3; distinct secondary reuse is 602 at clause 7) |
| 701 | 5, 7 | stratum guard: reported/projected as enacted (5); projection citation not a projection (7) |
| 702 | 10 | authority: no live covering grant at effect moment, incl. unadmitted posting boundary / no posting grant (F4), revoke by non-granter/non-root (F6), secondary act without verb/OPEN-action covering grant or without standing (§2.8) |
| 703 | 11 | insufficient book balance / reserve; one-place placement breach |
| 704 | 4, 11 | absent required role / omission where explicit required, identity explicit-open, centre vocabulary/deadline form (4); closure disposition incomplete (11) |
| 705 | 9, 10 | board time: horizon/anchor validity/freshness (9); otherwise-covering grant expired, judged last (10) |
| 706 | 6, 11 | lifecycle state: unknown/closed/suspended board, no resurrection, offer not live (6); disposition state breach (11) |
| 707 | 12 | profile legality: added refusal, parameter bound, narrowing/promotion claim |
| 708 | 13 | contact: homomorphism absent/refused, receiver admission, unit mismatch |
| 710 | 4, 11 | quantity/unit/typed-value form, incl. negative grant uses at creation (4; uses = 0 is born-empty bottom, §5.2); canonical unit undeclared/mismatched (11) |
| 711 | 1 | canonical form: non-canonical encoding, decode bounds, field types; name outside the closed grammar / reserved `open` / `OPEN` as a name string (§2.4, CASE-01) |
| 712 | 11 | category law: axes triple, claimed pair/category, seal equation (§8.8) |

No other code is normative. A refusal with an unlisted code, or a
listed code at an unlisted clause, is a finding against the
implementation, not a new code by usage; adding a code is a
declared break (§15).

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
state, canonical history digest and act count (§10.1a), effect digest,
and every live board's profile hash. **Snapshot equivalence:** for
any split of a log, restoring the snapshot at the split and folding
the suffix yields the same verdicts, refusal clauses, and split
digests as folding the whole log (§10.4). A snapshot is a cache,
never authority: where snapshot and full replay disagree, the full
fold wins and the disagreement is a finding. Pruning is permitted
only over a sealed prefix whose seal (§10.2) and snapshot are both
retained, so pruned history remains verifiable from the sealed canonical digest (seal barrier, §10.1a).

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
placement declaration; clause precedence B7/F2 (bridge phase after
stratum/board, O at clause 6, grant expiry inside clause 10 last,
offer liveness clause 6, disposition/category clause 11 — verdicts
unchanged on the Phase 2 matrix corpus, refusal clause/code
changes recorded there); duplicate classes F3 (unflagged identical
retry refuses 611 — changes which retries refuse, separate from
B7); posting admission F4; centre vocabularies F5; self-consent/
anchor/revoke F6 (uses=0 creation refusal superseded by
born-empty amendment 2026-12-18, EMPTY-01); secondary-reachable amendment
2026-12-18 (§2.8, declared-breaks SEC-01) — the 32 M=1,D=1
positions move from unconditional 600 to secondary-reachable in
generic cited form only, accepted M=1,D=0 acts derive pending
situations, and Appendix B reachability and its table hash change
with it; logs containing no M=1,D=1 act and no secondary citation
replay unchanged in verdict, clause, code, and digests, and the
pending-situation derivation is fold state, not a log edit. Canonical-reorder amendment
2026-12-18 (§10.1a, declared-breaks CANON-01): verdicts, clauses,
codes, and effect digests replay unchanged; history and seal
digests change for every log (new H0 and canonical order), and
arrival order of independent acts is no longer digest-attested.
Tagged-digest amendment 2026-12-19 (§8.4, declared-breaks
DIGEST-01, Card 1): typed digest values carrying bare 64-hex
refuse 710; `sha256:`-tagged values accept. Logs with no typed
digest `m` replay unchanged in verdict, clause, code, and
digests; act digests of acts carrying a typed digest change
with the value form. Cards 2-12 (2026-12-19) are recorded in
the reference pack FREEZE and decision register d-119..d-130;
they bind schemas, bridges, registry, facets, frame, outcomes,
sensitivity policy, and board granularity at the
bridge/service layer and add no kernel clause.
Case-folding amendment 2026-12-19 (§2.4, declared-breaks
CASE-01, d-131): names fold `A`–`Z` before canonicalisation
and digest under a closed lowercase ASCII two-tier grammar;
case twins are the same act (611 unflagged, flagged retry
no-op); units, header alphabet, digests/citations, generated
ids, and typed explicit-open stay exact; outside-grammar names
refuse 711 at clause 1. Logs already wholly canonical replay
unchanged; mixed-case logs change digests/citations/history/
seals and merge case-twin books, boundaries, kinds, and
principals, and convert only by explicit declared-break
migration. The pre-amendment §2.4 citation of d-039 was an
error (d-039 is the 2026-12-08 v0.1c scope decision); the
case-folding decision is d-131 and nothing renumbers.
Migration from v0.1c/alpha/beta produces a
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
proxies. Current standing, after F1–F6 text application (2026-12-18):
decisions and naming done; the signature census is now in the
spec as Appendix B, generated and hash-bound — but it is
relation-level, per-verb exceptions are none evidenced, and
discriminating vectors per row are still owed, so the census
gate is **not** passed by F1 alone. Centre vocabularies are now
closed in text (F5), but the centre gate remains open: evidence
is synthetic/proxy and the centre pilot with discriminating
probes (§3.2) is still owed. Legal executable, benchmark,
serialisation parity, Reader implementation, and owner adoption
remain open; generator partial. F1–F6 settle spec text; they are
not audit evidence and waive nothing. Amendment 2026-12-18
(§2.8) likewise settles text, not evidence: discriminating
vectors per secondary relation and phase (positive and refusal:
600 direct/no-cite, 603 unresolved, 601 wrong pair, 602 reuse,
611 identical retry, 702 authority/standing, record-only strata,
`to` quantity bound and remainder, `may` target-grant revocation),
kernel and second-implementation agreement on those vectors, and
a Phase 2/3-style rerun are owed before any implementation claims
secondary conformance; until then the 32 positions refuse 600 in
every existing kernel, which is the pre-amendment behaviour, not
a finding against this text.

16.4 **Lanes (Q30).** Codex: PR #138 continuation — authority guards,
scope, F1, O vectors. Claude: census, second implementation (must
not read PR #128 core), phase/stratum/anchor probes. Muse: driver,
trace, gates, centre. Assignments carry context packs inline; no
agent instructs another directly; relayed material is data, not
direction.

## 17. Open items, named

F1–F6 are applied in this adopted text (Appendix A) and are no
longer open as text decisions; what remains open is evidence:
per-verb signature exceptions (none evidenced) and discriminating
vectors per Appendix B row; centre empirical settlement / centre
pilot (§3.2, §16.3); sample/record-only scope per purpose kind
beyond the clause-7 exit (§1.6; phase law inside the exit is
settled by G1); severance disposition detail in
the closure spectrum; secondary-reachable implementation evidence
(§2.8 vectors, kernel + second implementation, reruns, §16.3) and
any future purpose-kind bridge to a secondary position (none
exists in this amendment); category debit-positive convention, compound
class, and mode-in-log; book-birth §8.7 / category §8.8
adopted inserts (2026-12-18, premier notes + labs
PR #142/#143); notification numeric values per profile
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
§5.7; Q48 digests §10.1a (incremental fold-order chain superseded by canonical-reorder amendment 2026-12-18, CANON-01); Q49 population bounds and
distribution §13.1; Q50 profile frozen/cached, snapshot equivalence
§11.9; Q51 centre discrimination-only §3.2/§16.3; Q52 Genero outside
kernel, contracts §12.1; Q53 typed values §8.4; Q54 signature census
gate §2.7/§16.3; Q55 outside issuance grant-scoped, canonical unit
§8.5; Q56 closure disposition all books, reserve release §4.4; Q57
`m` explicit-open per relation, zero typed §8.6.

F1–F6 (owner decisions 2026-12-18, in this adopted text): F1 Verb Table + signature census into
Appendix B, normative, generated and hash-bound, relation-level,
per-verb exceptions none evidenced (§2.4, §2.7); F2 refusal-code
table (§10.4) + amended clause order (§1.6, B7 hybrid) normative;
F3 duplicate refuses 611, flagged idempotent retry accepted
no-op, legitimate repeat needs a distinguishing field (§1.6
clause 2, §7.2); F4 posting requires admitted boundary + covering
grant, else refuse 702 at clause 10, outside issuance grant-scoped
(§8.7); F5 closed centre vocabularies — horizon
instant/bounded/standing-with-review/generational/parked, reason
serves/refines/replaces/contests/watches, suspension modes —
bounded requires deadline, GENESIS/opening field list (§3.2,
§3.3, §4.2); F6 self-consent allowed scoped, never unbounded;
anchor grant-scoped, root default, delegable, scoped, revocable;
uses = 0 refused at creation under F6 as adopted, superseded
same day by born-empty amendment (sub-card 1B, EMPTY-01: empty
actions and/or uses = 0 mint the bottom, authorising nothing);
revoke granter/root only,
descendants die, completed acts stand (§5.2, §5.4, §5.6, §8.6).

G1–G3 (owner decisions 2026-12-18, in this adopted text): G1 record-only end without begin refuses
603, strict phase in every stratum (§1.6 clause 7, §2.2, §6.3);
G2 O principal read from the d-113 effect-location role source
per relation, member-first for `in`, unresolvable refuses 500
at clause 6 (§2.5); G3 self-post net zero with gross legs
recorded, balance judged net per (boundary, kind), Reader
marks it (§8.1).

Amendment 2026-12-18 (boundary pin + no syntactic join, in
place, no new version; owner card 1A): §5.2 grant comparison
pinned to board, syntactic join forbidden, meet refuse-where-absent.
Declared break PIN-01.

Amendment 2026-12-18 (born-empty grant, in place, no new version;
owner sub-card 1B): §5.2 bottom of the permission order — explicit
empty actions and/or uses = 0 mint, authorise nothing, narrower
than every grant; omission/null still 704, negative uses 710.
Declared break EMPTY-01.

Amendment 2026-12-18 (canonical reorder law, in place, no new
version; owner card 2, contrary to the Reader-view
recommendation): §10.1a history digest over canonical order of
independent acts (footprint/conflict/DAG/tie-break defined there),
§10.3 interleaving digest-invariant, §11.9 snapshot carries
canonical prefix except across a seal barrier. Declared break
CANON-01; supersedes Q48 incremental fold-order chain and every
pre-amendment history/seal digest meaning.

Amendment 2026-12-18 (secondary-reachable, in place, no new
version): §0.2, §1.6 clauses 2/3/5/7/10/11, §2.2, §2.7, §2.8,
§4.4, §5.2, §6.3, §7.2, §8.6–§8.7, §10.4 refusal table, §15,
§16.3, §17, Appendix B legend/rows/hash. Declared break SEC-01
against the pre-amendment adopted text; supersedes FREEZE waiver
8. Implementation evidence owed (§16.3).

Amendment 2026-12-19 (case-folding, in place, no new version;
owner rule 2026-12-03, Q16, mechanism cards 2026-12-19,
d-131): §2.4 closed lowercase ASCII two-tier name grammar,
fold `A`–`Z` before canonicalisation/digest, enumerated core/
composition/exact surfaces, units exact by field position,
outside-grammar names refuse 711 clause 1; §1.6 clause 2,
§10.1, §10.4, §15 reconciled. Declared break CASE-01;
corrects the erroneous d-039 citation in pre-amendment §2.4
(d-039 is the 2026-12-08 v0.1c scope decision).

Prior decisions carried: cards 1–16 (d-094..d-110), in-rule C,
auto-acceptance d-112, F-bit d-111, anchor authority, d-093 seals,
O rule d-113, Verb Table v1, check discipline, adoption gates.

## Appendix B — Verb Table and signature census (F1, normative)

This appendix is normative spec text, not a companion extract.
Generation: mechanically generated 2026-12-18 from
`signature-census-128.csv` (128 rows; cross-checked against the
regenerated companion verb table, same 128 rows) by mapping each
CSV row to one table row below — c, verb, F/S/M/O/R/D bits,
reachability, s/o/k/m shape, typed-value class — with only the
abbreviations in the legend; no row added, dropped, renamed, or
re-shaped by hand. Amendment 2026-12-18 (secondary-reachable)
changes reachability only: the 32 M=1,D=1 rows read `secondary`
in place of `cont-only`, in this table and in
`signature-census-128.csv` together; no coordinate, verb, bit,
shape, or typed class changes, and the table hash below is
restated in the same amendment. Canonical appendix table = the header line,
separator line, and 128 data lines below, exactly as printed,
joined with LF and one trailing LF. SHA-256 of that canonical
table: `9c68d02c1add031c877b5beb35655cb4e0632921589d7e9b9ccdfb002c006e99`. Any change to any row requires regenerating the
table and restating this hash in the same amendment; a table
whose hash does not match this value is not Appendix B.

Legend: reach `live` = initiable; `secondary` = M=1,D=1,
secondary-reachable/not initiable (§0.2, §2.8; amendment
2026-12-18) — named and censused, direct initiation refuses 600
at clause 3, usable only as a generic act citing a live pending
antecedent at c−1 (§2.8). Shapes: `req` required, `opt`
optional, `opt/open` optional-or-explicit-open, `lim/open`
optional-limit-or-explicit-open, `req-typed` required typed value,
`req-qty` required quantity. Typed classes: `IN-OPT` =
text|digest|enum|ordinal|void|quantity if present; `IS-TYPED` =
text|digest|enum|ordinal|void, explicit-open refuses, void is the
shape; `MAY-LIM` = ordinal|quantity|void limit if present;
`TO-QTY` = quantity integer ≥ 1, or typed quantity including typed
zero, explicit-open refuses (§8.6); `to` rows additionally carry
declared s/o book-endpoint categories, pair code computed, claimed
code must match (§8.8). Census is relation-level; per-verb
exceptions: none evidenced (§2.7).

| c | verb | F S M O R D | reach | s | o | k | m | typed |
|---|---|---|---|---|---|---|---|---|
| 0 | OPEN | 0 0 0 0 in 0 | live | req | req | opt | opt/open | IN-OPT |
| 1 | SEAL | 0 0 0 0 in 1 | live | req | req | opt | opt/open | IN-OPT |
| 2 | CREATE | 0 0 0 0 is 0 | live | req | req | opt | req-typed | IS-TYPED |
| 3 | SUPERSEDE | 0 0 0 0 is 1 | live | req | req | opt | req-typed | IS-TYPED |
| 4 | AUTHORISE | 0 0 0 0 may 0 | live | req | req | req | lim/open | MAY-LIM |
| 5 | SURRENDER | 0 0 0 0 may 1 | live | req | req | req | lim/open | MAY-LIM |
| 6 | ACCEPT | 0 0 0 0 to 0 | live | req | req | req | req-qty | TO-QTY |
| 7 | SPEND | 0 0 0 0 to 1 | live | req | req | req | req-qty | TO-QTY |
| 8 | ADMIT | 0 0 0 1 in 0 | live | req | req | opt | opt/open | IN-OPT |
| 9 | RELEASE | 0 0 0 1 in 1 | live | req | req | opt | opt/open | IN-OPT |
| 10 | ATTEST | 0 0 0 1 is 0 | live | req | req | opt | req-typed | IS-TYPED |
| 11 | DISPUTE | 0 0 0 1 is 1 | live | req | req | opt | req-typed | IS-TYPED |
| 12 | GRANT | 0 0 0 1 may 0 | live | req | req | req | lim/open | MAY-LIM |
| 13 | REVOKE | 0 0 0 1 may 1 | live | req | req | req | lim/open | MAY-LIM |
| 14 | CREDIT | 0 0 0 1 to 0 | live | req | req | req | req-qty | TO-QTY |
| 15 | DISBURSE | 0 0 0 1 to 1 | live | req | req | req | req-qty | TO-QTY |
| 16 | NEST | 0 0 1 0 in 0 | live | req | req | opt | opt/open | IN-OPT |
| 17 | UNNEST | 0 0 1 0 in 1 | secondary | req | req | opt | opt/open | IN-OPT |
| 18 | DECLARE | 0 0 1 0 is 0 | live | req | req | opt | req-typed | IS-TYPED |
| 19 | RETRACT | 0 0 1 0 is 1 | secondary | req | req | opt | req-typed | IS-TYPED |
| 20 | REQUEST | 0 0 1 0 may 0 | live | req | req | req | lim/open | MAY-LIM |
| 21 | EXPIRE | 0 0 1 0 may 1 | secondary | req | req | req | lim/open | MAY-LIM |
| 22 | RESERVE | 0 0 1 0 to 0 | live | req | req | req | req-qty | TO-QTY |
| 23 | BUDGET | 0 0 1 0 to 1 | secondary | req | req | req | req-qty | TO-QTY |
| 24 | INVITE | 0 0 1 1 in 0 | live | req | req | opt | opt/open | IN-OPT |
| 25 | SPLIT | 0 0 1 1 in 1 | secondary | req | req | opt | opt/open | IN-OPT |
| 26 | ALLEGE | 0 0 1 1 is 0 | live | req | req | opt | req-typed | IS-TYPED |
| 27 | DISAVOW | 0 0 1 1 is 1 | secondary | req | req | opt | req-typed | IS-TYPED |
| 28 | DELEGATE | 0 0 1 1 may 0 | live | req | req | req | lim/open | MAY-LIM |
| 29 | RECALL | 0 0 1 1 may 1 | secondary | req | req | req | lim/open | MAY-LIM |
| 30 | PLEDGE | 0 0 1 1 to 0 | live | req | req | req | req-qty | TO-QTY |
| 31 | ALLOT | 0 0 1 1 to 1 | secondary | req | req | req | req-qty | TO-QTY |
| 32 | RESUME | 0 1 0 0 in 0 | live | req | req | opt | opt/open | IN-OPT |
| 33 | SUSPEND | 0 1 0 0 in 1 | live | req | req | opt | opt/open | IN-OPT |
| 34 | CONFIGURE | 0 1 0 0 is 0 | live | req | req | opt | req-typed | IS-TYPED |
| 35 | UNSET | 0 1 0 0 is 1 | live | req | req | opt | req-typed | IS-TYPED |
| 36 | REINSTATE | 0 1 0 0 may 0 | live | req | req | req | lim/open | MAY-LIM |
| 37 | LOCK | 0 1 0 0 may 1 | live | req | req | req | lim/open | MAY-LIM |
| 38 | CHARGE | 0 1 0 0 to 0 | live | req | req | req | req-qty | TO-QTY |
| 39 | DISCHARGE | 0 1 0 0 to 1 | live | req | req | req | req-qty | TO-QTY |
| 40 | INTAKE | 0 1 0 1 in 0 | live | req | req | opt | opt/open | IN-OPT |
| 41 | RETURN | 0 1 0 1 in 1 | live | req | req | opt | opt/open | IN-OPT |
| 42 | GRADE | 0 1 0 1 is 0 | live | req | req | opt | req-typed | IS-TYPED |
| 43 | DEGRADE | 0 1 0 1 is 1 | live | req | req | opt | req-typed | IS-TYPED |
| 44 | LICENCE | 0 1 0 1 may 0 | live | req | req | req | lim/open | MAY-LIM |
| 45 | FORBID | 0 1 0 1 may 1 | live | req | req | req | lim/open | MAY-LIM |
| 46 | DRAW | 0 1 0 1 to 0 | live | req | req | req | req-qty | TO-QTY |
| 47 | TAP | 0 1 0 1 to 1 | live | req | req | req | req-qty | TO-QTY |
| 48 | REHEARSE | 0 1 1 0 in 0 | live | req | req | opt | opt/open | IN-OPT |
| 49 | MOTHBALL | 0 1 1 0 in 1 | secondary | req | req | opt | opt/open | IN-OPT |
| 50 | AUTOMATE | 0 1 1 0 is 0 | live | req | req | opt | req-typed | IS-TYPED |
| 51 | DEPRECATE | 0 1 1 0 is 1 | secondary | req | req | opt | req-typed | IS-TYPED |
| 52 | APPLY | 0 1 1 0 may 0 | live | req | req | req | lim/open | MAY-LIM |
| 53 | LAPSE | 0 1 1 0 may 1 | secondary | req | req | req | lim/open | MAY-LIM |
| 54 | ORDER | 0 1 1 0 to 0 | live | req | req | req | req-qty | TO-QTY |
| 55 | PROJECT | 0 1 1 0 to 1 | secondary | req | req | req | req-qty | TO-QTY |
| 56 | TRIAL | 0 1 1 1 in 0 | live | req | req | opt | opt/open | IN-OPT |
| 57 | RECLAIM | 0 1 1 1 in 1 | secondary | req | req | opt | opt/open | IN-OPT |
| 58 | SPECIFY | 0 1 1 1 is 0 | live | req | req | opt | req-typed | IS-TYPED |
| 59 | WAIVE | 0 1 1 1 is 1 | secondary | req | req | opt | req-typed | IS-TYPED |
| 60 | OFFER | 0 1 1 1 may 0 | live | req | req | req | lim/open | MAY-LIM |
| 61 | WARN | 0 1 1 1 may 1 | secondary | req | req | req | lim/open | MAY-LIM |
| 62 | TENDER | 0 1 1 1 to 0 | live | req | req | req | req-qty | TO-QTY |
| 63 | BILL | 0 1 1 1 to 1 | secondary | req | req | req | req-qty | TO-QTY |
| 64 | CAPTURE | 1 0 0 0 in 0 | live | req | req | opt | opt/open | IN-OPT |
| 65 | DISCARD | 1 0 0 0 in 1 | live | req | req | opt | opt/open | IN-OPT |
| 66 | JOURNAL | 1 0 0 0 is 0 | live | req | req | opt | req-typed | IS-TYPED |
| 67 | STRIKE | 1 0 0 0 is 1 | live | req | req | opt | req-typed | IS-TYPED |
| 68 | SHARE | 1 0 0 0 may 0 | live | req | req | req | lim/open | MAY-LIM |
| 69 | RESTRICT | 1 0 0 0 may 1 | live | req | req | req | lim/open | MAY-LIM |
| 70 | LEARN | 1 0 0 0 to 0 | live | req | req | req | req-qty | TO-QTY |
| 71 | GIVE | 1 0 0 0 to 1 | live | req | req | req | req-qty | TO-QTY |
| 72 | JOIN | 1 0 0 1 in 0 | live | req | req | opt | opt/open | IN-OPT |
| 73 | LEAVE | 1 0 0 1 in 1 | live | req | req | opt | opt/open | IN-OPT |
| 74 | NOTE | 1 0 0 1 is 0 | live | req | req | opt | req-typed | IS-TYPED |
| 75 | WITHDRAW | 1 0 0 1 is 1 | live | req | req | opt | req-typed | IS-TYPED |
| 76 | ALLOW | 1 0 0 1 may 0 | live | req | req | req | lim/open | MAY-LIM |
| 77 | BAR | 1 0 0 1 may 1 | live | req | req | req | lim/open | MAY-LIM |
| 78 | RECEIVE | 1 0 0 1 to 0 | live | req | req | req | req-qty | TO-QTY |
| 79 | SEND | 1 0 0 1 to 1 | live | req | req | req | req-qty | TO-QTY |
| 80 | STAGE | 1 0 1 0 in 0 | live | req | req | opt | opt/open | IN-OPT |
| 81 | PACK | 1 0 1 0 in 1 | secondary | req | req | opt | opt/open | IN-OPT |
| 82 | ESTIMATE | 1 0 1 0 is 0 | live | req | req | opt | req-typed | IS-TYPED |
| 83 | QUESTION | 1 0 1 0 is 1 | secondary | req | req | opt | req-typed | IS-TYPED |
| 84 | ASK | 1 0 1 0 may 0 | live | req | req | req | lim/open | MAY-LIM |
| 85 | VOID | 1 0 1 0 may 1 | secondary | req | req | req | lim/open | MAY-LIM |
| 86 | EARMARK | 1 0 1 0 to 0 | live | req | req | req | req-qty | TO-QTY |
| 87 | SAVE | 1 0 1 0 to 1 | secondary | req | req | req | req-qty | TO-QTY |
| 88 | SCHEDULE | 1 0 1 1 in 0 | live | req | req | opt | opt/open | IN-OPT |
| 89 | CANCEL | 1 0 1 1 in 1 | secondary | req | req | opt | opt/open | IN-OPT |
| 90 | RECOMMEND | 1 0 1 1 is 0 | live | req | req | opt | req-typed | IS-TYPED |
| 91 | RESCHEDULE | 1 0 1 1 is 1 | secondary | req | req | opt | req-typed | IS-TYPED |
| 92 | DEPUTISE | 1 0 1 1 may 0 | live | req | req | req | lim/open | MAY-LIM |
| 93 | DEFER | 1 0 1 1 may 1 | secondary | req | req | req | lim/open | MAY-LIM |
| 94 | QUERY | 1 0 1 1 to 0 | live | req | req | req | req-qty | TO-QTY |
| 95 | REMIND | 1 0 1 1 to 1 | secondary | req | req | req | req-qty | TO-QTY |
| 96 | ACT | 1 1 0 0 in 0 | live | req | req | opt | opt/open | IN-OPT |
| 97 | PAUSE | 1 1 0 0 in 1 | live | req | req | opt | opt/open | IN-OPT |
| 98 | START | 1 1 0 0 is 0 | live | req | req | opt | req-typed | IS-TYPED |
| 99 | FINISH | 1 1 0 0 is 1 | live | req | req | opt | req-typed | IS-TYPED |
| 100 | UNLOCK | 1 1 0 0 may 0 | live | req | req | req | lim/open | MAY-LIM |
| 101 | TRIP | 1 1 0 0 may 1 | live | req | req | req | lim/open | MAY-LIM |
| 102 | LOAD | 1 1 0 0 to 0 | live | req | req | req | req-qty | TO-QTY |
| 103 | EXPENSE | 1 1 0 0 to 1 | live | req | req | req | req-qty | TO-QTY |
| 104 | ATTEND | 1 1 0 1 in 0 | live | req | req | opt | opt/open | IN-OPT |
| 105 | DEPART | 1 1 0 1 in 1 | live | req | req | opt | opt/open | IN-OPT |
| 106 | INSPECT | 1 1 0 1 is 0 | live | req | req | opt | req-typed | IS-TYPED |
| 107 | REJECT | 1 1 0 1 is 1 | live | req | req | opt | req-typed | IS-TYPED |
| 108 | CLEAR | 1 1 0 1 may 0 | live | req | req | req | lim/open | MAY-LIM |
| 109 | DENY | 1 1 0 1 may 1 | live | req | req | req | lim/open | MAY-LIM |
| 110 | DELIVER | 1 1 0 1 to 0 | live | req | req | req | req-qty | TO-QTY |
| 111 | PAY | 1 1 0 1 to 1 | live | req | req | req | req-qty | TO-QTY |
| 112 | TRY | 1 1 1 0 in 0 | live | req | req | opt | opt/open | IN-OPT |
| 113 | PARK | 1 1 1 0 in 1 | secondary | req | req | opt | opt/open | IN-OPT |
| 114 | AIM | 1 1 1 0 is 0 | live | req | req | opt | req-typed | IS-TYPED |
| 115 | CONDEMN | 1 1 1 0 is 1 | secondary | req | req | opt | req-typed | IS-TYPED |
| 116 | PETITION | 1 1 1 0 may 0 | live | req | req | req | lim/open | MAY-LIM |
| 117 | UNPETITION | 1 1 1 0 may 1 | secondary | req | req | req | lim/open | MAY-LIM |
| 118 | FETCH | 1 1 1 0 to 0 | live | req | req | req | req-qty | TO-QTY |
| 119 | FORECAST | 1 1 1 0 to 1 | secondary | req | req | req | req-qty | TO-QTY |
| 120 | BOOK | 1 1 1 1 in 0 | live | req | req | opt | opt/open | IN-OPT |
| 121 | RELINQUISH | 1 1 1 1 in 1 | secondary | req | req | opt | opt/open | IN-OPT |
| 122 | AGREE | 1 1 1 1 is 0 | live | req | req | opt | req-typed | IS-TYPED |
| 123 | COMPLETE | 1 1 1 1 is 1 | secondary | req | req | opt | req-typed | IS-TYPED |
| 124 | ASSIGN | 1 1 1 1 may 0 | live | req | req | req | lim/open | MAY-LIM |
| 125 | UNASSIGN | 1 1 1 1 may 1 | secondary | req | req | req | lim/open | MAY-LIM |
| 126 | INVOICE | 1 1 1 1 to 0 | live | req | req | req | req-qty | TO-QTY |
| 127 | QUOTE | 1 1 1 1 to 1 | secondary | req | req | req | req-qty | TO-QTY |
