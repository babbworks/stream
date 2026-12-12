# B derive-function — draft probe spec (2026-12-03)

**Status: draft probe spec, not decided.** B is a leaning (owner,
2026-12-03), not a decision. This spec is the thing to probe against the
corpus before anything is decided. It builds on v2
(`~/workspace/stream-unfolding-work/DERIVE-CONTEXT-V2-REPORT.md`, run
2026-11-29): v2 is the same architecture — derive F/S/O from kind,
roles and frame, never seeing the verb name — and it recovers 6/75,
refuses 69, wrong 0 (4 wrong bits, all QUERY O). The verb-keyed control
passes 75/75 by lookup. This spec is v2 plus the five inputs v2 §5/§6
says the corpus does not carry, stated in law-based-genesis form. The
probe's job is to measure whether supplying those five closes the gap,
and to name exactly what stays refused and why.

## Signature

```
derive_context(kind_definition, role_values, log_frame,
               *, owner_boundary, frame_anchor, stored6=None)
    -> Context | Ambiguous | Invalid
```

It never sees the verb name or the position code. The stored six bits
are passed only to select which role is the O-relevant principal and to
check legs balance, never to look up context. M is one of the six stored
bits, so it is given, not recovered — there is no M rule by design.
`Invalid` means the *inputs* are contradictory or malformed (bad enum in
the kind table, a principal both in and out of the boundary, legs that do
not balance per unit, no recorder). The function never raises on
well-formed input.

## F (frame/world) — from the frame anchor plus its relation

- The anchor is the log itself, a segment, or an entity whose kind is an
  apparatus kind → frame (0).
- An anchor whose kind is a declared subject kind → world (1).
- Otherwise Ambiguous, falling back to `kind_definition.frame_domain`.
- **New in this spec (v2 §5.3 gap):** the anchor carries the fact's
  relation to it — defines / uses / amends / reads / about. The relation
  decides F for AMEND-vs-NOTE on the same object: amending a claim is
  about the record → frame; noting is about the work → world. Without the
  relation, the anchor cannot separate them — v2's L3 (same object,
  different F: `task-83` AMEND F=0 vs ACT/QUERY/NOTE/ESTIMATE F=1) is
  unresolvable. The anchor-relation is a field in the entry, supplied by
  the recorder, not inferred.

## S (sign/substance) — from the act effect class only

- From `kind_definition.effect_class` ONLY. Quantity presence is
  deliberately never used: Stage C proved it fails both ways (ACT
  without `use` is substance; QUERY with `use`, ESTIMATE with q USD,
  AMEND with `legs` are sign).
- **New in this spec (v2 §5.5 gap):** the effect class belongs to the
  ACT (the fact kind), not the entity kind. v2's table had no kind with
  effect_class `conserved-effect`, because defining a unit is a
  representation act — so S=1 was never derived. Under B the
  kind-definition table is keyed by **fact-kind / act** (what the fact
  does), and a conserved-effect act (ACT, PAY, MEASURE on a conserved
  unit) → substance (1); a representation act (QUERY, ESTIMATE, NOTE,
  AMEND of a claim) → sign (0). The 33 kind-less entries in the corpus
  are the ones this fixes: they carry no entity kind, but they do carry
  an act, and the act has an effect class.
- No kind definition for the act → Ambiguous.

## O (self/other) — from the owner boundary and the O-relevant party

- The owner boundary is declared per log in GENESIS (explicit
  membership, not derived from kind=actor CREATEs — that is
  order-dependent, v2 §1). Inside the boundary → self; a known principal
  outside it → other; wildcard / unregistered / absent principal →
  Ambiguous. The recorder is NOT the comparator (CAND-A's error: every
  CREATE is self regardless of recorder).
- The O-relevant principal is the actor, else the grantee (`for`), else
  the subject if it is a principal id. For TO facts with legs, the
  boundary-crossing rule applies: legs spanning the boundary → other;
  wholly inside → self.
- **New in this spec (v2 §5.4 gap): the respondent rule.** For QUERY,
  the O-relevant party is the intended respondent, named in a role the
  corpus does not yet carry (proposed: the respondent is named as the
  `for` of the query — the party the question is put to). For ACK, the
  party whose recording is acknowledged or refused. For NOTE, the owner
  of the noted work. Until the corpus names these parties, QUERY/ACK/NOTE
  O stays Ambiguous — the four wrong O bits in v2 (QUERY [13], [14],
  [68], [69]) are exactly this gap: QUERY's `other` is the intended
  respondent, who is not named in any role of the fact.

## The five genesis declarations (law-based-genesis form)

These are the inputs B needs the genesis/seed to supply, stated as
declarations rather than inferences:

1. **Kind-definition table** as a versioned, content-addressed
   interpretation pack, with `frame_domain` / `effect_class` per kind,
   keyed by **fact-kind / act** (not entity-kind), with a stated falsifier
   per entry. (v2 §6: the table is keyed by entity-kind → FSO stays
   underdetermined per L1–L4; keyed by fact-kind/verb → the no-label-lookup
   constraint is dropped and the stored form is declared "6 bits + verb
   table". B's answer: keyed by fact-kind/act, and the act is a role of
   the fact, not a label lookup — the distinction is whether the act is
   read from the entry's roles or looked up by verb name. The probe must
   state which it is.)
2. **Owner/membership declaration** in GENESIS (explicit, not derived
   from kind=actor CREATEs) plus a declared **apparatus-kind set**, so
   the boundary and the apparatus are stated, not inferred.
3. **Per-fact frame anchor** carrying the fact's relation to its anchor
   (defines / uses / amends / reads / about) — a field in the entry.
4. **O-relevant party roles** — the respondent (QUERY), the concerned
   party (ACK), the owner of the noted work (NOTE) — fields in the entry.
5. **Act effect class** for kind-less facts, carried by the
   kind-definition table keyed by act (see S above).

## The falsifier — counterexample entries

v2 §6: the corpus needs entries that break verb-proxy tables, or any
table built from kind-field presence scores spuriously (L5/L6). The three
counterexamples the probe drafts in corpus form:

- **C1:** a world fact about a registered entity — NOTE about
  `host:build-01` (registered, in-boundary) whose F must come out world
  (1) from the anchor-relation (about the work), not frame (0) from
  registration.
- **C2:** a substance fact carrying a kind — an ACT on a conserved unit
  that carries a kind field, whose S must come out substance (1) from the
  act effect class, not sign (0) from kind-field presence.
- **C3:** a frame fact about an unregistered entity — a CREATE/AMEND
  about an entity never registered, whose F must come out frame (0) from
  the anchor being the log, not Ambiguous from the anchor kind being
  unknown.

If the derive function passes the corpus *and* C1–C3, the derivation is
real. If it passes the corpus and fails C1–C3, it is another verb proxy.

## What the probe measures

1. With the five declarations supplied, how many of the 75 does B
   recover (all three bits), per bit, and which entries?
2. Which entries stay refused, and for which missing input (no kind
   definition for the act / no anchor / no O-relevant party / no
   boundary)? The refusal breakdown by missing input is the finding.
3. C1–C3: does the function give the right bits on the counterexamples?
4. The honest comparison: v2 Mode B recovered 6/75 with its inputs.
   The probe states B's count with the five declarations supplied, and
   whether the gain comes from the new inputs or from a verb proxy
   (L5/L6 check: does kind-field presence still predict F/S?).

## Status and limits

- B is a leaning, not a decision. This spec does not decide B.
- The spec does not change the corpus, the seed, the reader, or the
  spec. It is a probe: a draft function and three draft entries, in the
  lab only.
- The corpus exercises 13 of 128 positions and 8 of 16 (F,S,M,O)
  combinations. A derivation claim over the full grid needs entries that
  vary one bit at a time (witness pairs, note 19 §7) — this corpus does
  not contain them, and the probe does not pretend otherwise.
