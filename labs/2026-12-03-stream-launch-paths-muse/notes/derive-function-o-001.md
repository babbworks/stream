# O-function probe — draft spec (2026-12-03)

**Status: draft probe spec, not decided.** B is a leaning (owner,
2026-12-03), not a decision. This spec is the thing to probe against
entries built in the new form before anything is decided. It builds on
the B derive-function spec (`notes/derive-function-b-001.md`, this lab)
and on the forward design (`notes/owner-direction-batch1-005.md`, this
lab). It corrects one formulation in 005 (see §5): the comparator is the
owner boundary declared in GENESIS, not the actor's boundary, and the
input is the O-relevant principal per act, not the affected thing `o`.

## The question

Does the O rule recover O correctly when the entries actually carry what
it needs — the O-relevant party, the anchor and its relation, the
fact-kind — and does the per-act definition of the O-relevant party
eliminate the C1 wrong-bit failure the B probe found (honest run O=0,
expected 1)? The B probe's verdict was about the old corpus, whose
entries do not carry these roles. This probe runs the same rule on
entries built in the new form.

## The O rule under test (B spec, refined)

The owner boundary is declared per log in GENESIS (explicit membership,
not derived). Inside the boundary → self (0); a known principal outside
it → other (1); wildcard / unregistered / absent principal → Ambiguous
(refused, never guessed).

The O-relevant principal is determined **per act**. This is the
refinement the B probe's C1 finding forces: the honest run fell back to
the actor and got O=0 WRONG, because NOTE's O-relevant party is the
owner of the noted work, not the actor. The actor is the fallback ONLY
for acts with no defined O-relevant party distinct from the actor.

| Act (fact-kind) | O-relevant principal |
|---|---|
| CREATE (create-entity) | the created principal (the subject of the CREATE) |
| ACT, ESTIMATE, MEASURE, AMEND | the actor |
| TO with legs | the boundary-crossing rule (below), not a principal |
| GRANT (grant-permission) | the grantee (`for`) |
| QUERY (query-representation) | the intended respondent (`for`) |
| ACK (acknowledge) | the party whose recording is acknowledged/refused (`for`) |
| NOTE (note-representation) | the owner of the noted work (`for`) |

**TO legs rule:** legs spanning the boundary → other (1); legs wholly
inside → self (0). The legs rule takes precedence over the principal
rule for TO facts. Operationalization for this probe: a TO fact has legs
when it carries a quantity `m` (a leg pair s→o with a measure); a TO
fact without `m` is an act, and the principal rule (the actor) applies.

**No-party rule:** if the act's O-relevant party is not named in the
entry → Ambiguous. Never fall back to the actor when the act defines a
different party. (Adopted for this probe: refusal, not a default to
self. The default alternative is recorded as open.)

**Assumptions stated as probe assumptions, not decisions:** the
anchor-relation → F mapping (defines → frame 0; amends → frame 0; uses
→ world 1; reads → world 1; about → world 1); AMEND's O-relevant party
is the actor; the owner boundary is the GENESIS declaration (the B
spec's rule). Each is falsifiable by a counterexample entry.

## The redesigned entry format (new-form)

The entry carries: R (the act — in/is/may/to = enclose/call/cross/
self-apply), `k` (the fact-kind — its definition in the kind-definition
table carries effect_class and frame_domain), anchor + anchor-relation
(defines / uses / amends / reads / about), `for` (the O-relevant party
where the act defines one), plus `s`, `o`, `m`, `rec`, `source`,
`cites`, `at`, validity. The kind-definition table is keyed by
fact-kind (a kind, defined by behaviour, with a stated falsifier per
entry) — not by verb name. The probe's falsifier is C2: an ACT carrying
a kind field must come out substance from the act effect class, not sign
from kind-field presence. The residual question — is a fact-kind just a
verb relabelled? — is open; C2 is the check.

## The fixture world (stated, not derived)

- GENESIS: log:test. Owner boundary (declared): {actor:owner, book:ops,
  book:ops2, host:build-01}. Apparatus kinds: {host, sensor}. Subject
  kinds: {task, claim}.
- Registered entities: {actor:owner, actor:alice, actor:bob, book:ops,
  book:ops2, book:acme, host:build-01, task-83, sensor:temp-01}.
  Unregistered: {actor:mallory, widget-99}.
- Owners: book:ops, book:ops2, host:build-01 owned by actor:owner;
  book:acme owned by actor:acme (outside the boundary, registered);
  task-83 owned by actor:alice (outside the boundary).
- Kind-definition table (fact-kind → effect_class): create-entity →
  representation; transfer-conserved → conserved-effect;
  query-representation → representation; note-representation →
  representation; estimate-representation → representation; amend-claim
  → representation; grant-permission → representation; acknowledge →
  representation; measure-conserved → conserved-effect.

## The entries

20 constructed entries (`traces/derive-function-o-entries-001.json`),
each with expected F/S/O (or Ambiguous). They span the four relations
and both O values, and include the B probe's counterexamples re-run in
the new form: C1 (NOTE about host:build-01 — twice, once with the noted
work's owner named, once unnamed), C2 (ACT on a conserved unit carrying
a kind field), C3 (CREATE of widget-99, never registered, anchor=log).
O01–O03 are CREATEs (in-boundary, outside-boundary, unregistered);
O04–O05 ACTs (self/other actor); O06–O08 QUERYs (respondent other,
respondent self, respondent unnamed); O09–O10 TO legs (wholly inside,
spanning); O11–O12 GRANTs (grantee other/self); O13 ACK; O14–O15 NOTE
(C1 named/unnamed); O16 AMEND; O17 ESTIMATE; O18 MEASURE; O19 C2;
O20 C3.

## What the probe measures

1. Per-entry expected vs computed O (and F/S as secondary, since the
   anchor-relation and fact-kind are now present).
2. The refusal breakdown by missing input.
3. C1–C3: does the per-act O rule get C1 right when the party is named,
   and refuse (never guess) when it is not?
4. Coverage: which of the 64 (F,S,M,R,D) positions the constructed
   entries exhibit, and which positions have a self/other pair (the
   earn-its-bit coverage). Stated honestly — partial coverage is not the
   full 64-pair test, which is follow-on work.

## Status and limits

- B is a leaning, not a decision. This spec does not decide B, the O
  rule, or the entry format.
- The probe does not change the corpus, the seed, the reader, or the
  spec. It is a probe: a draft function and constructed entries, in the
  lab only.
- The entries are constructed, not a corpus: they test the rule, they do
  not prove it over the full grid. The 64-pair earn-its-bit test needs
  pairs for every position; this probe states its coverage and does not
  pretend otherwise.
