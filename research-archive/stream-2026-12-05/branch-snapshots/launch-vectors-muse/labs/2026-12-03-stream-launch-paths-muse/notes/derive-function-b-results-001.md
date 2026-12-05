# B derive-function probe — results (2026-12-03)

**Status: probe results, not decided.** B is a leaning (owner,
2026-12-03), not a decision. This note reports the probe specified in
notes/derive-function-b-001.md (this lab), implemented in
notes/derive_function_b_probe.py (this lab) and run over the 75-entry
corpus in docs/kernel-model/test/corpus.json (SHA-256 asserted by the
probe before running). The per-entry table is
traces/derive-function-b-results-001.csv (this lab). Analysis only:
nothing here changes the kernel, the reader, the spec, or the corpus.

## Headline

B with honest inputs does **not** close the gap. The strict honest run
recovers **0 of 75** entries fully; the run that retains v2's
entity-kind table as the S source replicates v2 Mode B exactly at
**6 of 75**; the ceiling run — act table and anchor-relation table
filled from the verb, labelled VERB-KEYED — recovers **15 of 75**, with
the remaining 60 refused, all on O. The refusal breakdown is the
finding: even the ceiling leaves 60 of 75 refused, because most entries
name no O-relevant party at all.

## Counts

Per-entry fully correct (all three bits), per-bit correct / ambiguous /
wrong:

| Run | Fully correct | F | S | O |
|---|---|---|---|---|
| H-strict (honest B, spec as written) | **0/75** | 51 / 24 / 0 | 0 / 75 / 0 | 15 / 56 / 4 |
| H-prime (= v2 Mode B, replicated) | **6/75** | 51 / 24 / 0 | 42 / 33 / 0 | 15 / 56 / 4 |
| Ceiling (VERB-KEYED act + relation) | **15/75** | 75 / 0 / 0 | 75 / 0 / 0 | 15 / 60 / 0 |

- H-prime replicates v2 Mode B exactly: same 6 entries ([3], [4], [5],
  [6], [7], [74] — all CREATEs of registered principals, all context
  000), same per-bit counts. The replication is a control on the probe
  harness, not a new result.
- H-strict differs from H-prime only on S: the spec reassigns the
  effect class from the entity kind to the act, and with no act table
  there is no S source at all — so S is never decided and no entry can
  be fully correct. The 6 entries v2 recovered lose their S to the
  reassignment.
- Ceiling fully correct entries: [3], [4], [5], [6], [7], [10], [12],
  [16], [17], [19], [24], [67], [70], [71], [74] — the 6 CREATE
  principals, plus 6 ACT, 2 PAY, 1 AMEND-host. The gain over H-prime
  (+9) comes entirely from the verb-keyed act table (S for ACT/PAY) and
  the verb-keyed relation table (F for ACT/PAY/AMEND-host). No entry is
  WRONG overall in any run; the wrong bits are per-bit only (below).

Per-bit WRONG entries (bit determined and wrong): exactly 4, all the O
bit of QUERY ([13], [14], [68], [69]) in H-strict and H-prime — the
actor is in the boundary (self) while the true O is other (the intended
respondent, unnamed). The ceiling turns those 4 from WRONG into
Ambiguous (the act definition names the respondent as the O-relevant
party, and it is absent), so the ceiling has 0 wrong bits.

## Refusal breakdown by missing input

Ambiguous bits by reason code:

| Reason | H-strict | H-prime | Ceiling |
|---|---|---|---|
| F: anchor kind unknown, no relation field | 24 | 24 | 0 |
| S: no act definition | 75 | — | 0 |
| S: no kind definition (entity kind) | — | 33 | 0 |
| O: no O-relevant party | 54 | 54 | 51 |
| O: respondent unnamed (QUERY) | 0 | 0 | 4 |
| O: concerned party unnamed (ACK) | 0 | 0 | 1 |
| O: owner of noted work unnamed (NOTE) | 0 | 0 | 2 |
| O: wildcard grantee (GRANT) | 2 | 2 | 2 |
| O: no boundary declared | 0 | 0 | 0 |

Reading the breakdown:

- **F (24 in the honest runs):** the anchor entity was never
  registered, so its kind is unknown, and no relation field is carried.
  These are the ACT/QUERY/NOTE/ESTIMATE/PAY/ACK facts on task-83 and
  payment-r18ak5, the NOTE on x, and the 6 MEASUREs on m1. The honest
  function never derives F=1 (world) at all: the anchor rule can only
  say frame or don't-know, never world, on this corpus (v2's finding,
  unchanged).
- **S (75 in H-strict, 33 in H-prime):** the strict run has no act
  definition for any entry, so S is never decided. The H-prime run's 33
  are the kind-less entries (no entity-kind definition). The 42
  kind-carrying entries' S in H-prime comes from the entity-kind table
  — the source the spec reassigns to the act, and C2 shows it misleads
  (below).
- **O (56 in the honest runs, 60 in the ceiling):** the dominant gap in
  every run. 54 entries name no O-relevant party at all: no actor, no
  grantee, and a subject that is not a principal. These are the 11 OPEN,
  5 COMMIT, 2 BIND, 10 MEASURE, 1 ESTIMATE, 2 NOTE, 2 AMEND (on
  task-83/payment-r18ak5), 1 ACK, and 20 CREATEs of non-principal
  subjects. A log has no "self" to compare for its own structure and
  readings — OPEN/COMMIT/BIND/MEASURE/ESTIMATE carry no party the O rule
  can compare. The ceiling reclassifies 3 of the 54 (ACK, 2 NOTEs) under
  their named party roles and turns the 4 QUERY wrong bits into
  respondent-unnamed refusals, but the count only grows (56 → 60): the
  O gap is structural to the corpus's role inventory, not to the
  boundary declaration.
- **O: no boundary declared — 0 in all runs.** The pack log carries no
  Genesis and hence no declared boundary, but no entry reaches the
  boundary check without a principal first: the 18 pack entries name no
  principal either, so they are counted under no-O-relevant-party. The
  boundary gap is real but masked — and declaring the pack boundary
  would change nothing on this corpus, because those 18 would still
  refuse on no principal. Declaration 2 (below) buys nothing here.

## The five declarations — honesty statement

1. **Kind-definition table keyed by fact-kind/act — VERB-KEYED.**
   Cannot be built without the verb on this corpus. The act is carried
   by no role: ACT and QUERY have identical payload key-sets
   (`actor, parent, ps, rec, run, title` and
   `actor, pool, ps, rec, run, status, use`), and the values differ only
   in content (run suffix, title text, use keys) — reading those is
   reading the verb out of prose, not reading a role. The only other
   act signals are the wire-line type (the verb name itself) and
   stored-6 + payload shape, which identifies the verb on all 75
   entries (29 distinct (stored-6, key-set) signatures, 0 mapping to
   more than one verb — measured by the probe). Any table keyed on
   either is a verb table. In the ceiling run the act table is supplied
   as an explicit verb → ActDef table, labelled VERB-KEYED in the
   script. That is Mode C (v2's control) with extra steps.
2. **Owner/membership declaration + apparatus-kind set — honestly
   constructible, buys nothing.** The membership list (Genesis roots +
   registered actors) and the apparatus-kind set (genesis, segment,
   seal, unit, profile, view, meter, actor, pool) are stated as
   declarations, not inferred. Caveat, carried over from v2: the
   membership list is assembled from the whole log (CREATEs), i.e. it
   assumes the genesis declaration knew future registrations; a
   prefix-correct boundary would resolve fewer O bits. The apparatus
   set keeps v2's judgement call (actor/pool → apparatus), whose
   sensitivity v2 measured (declaring them subject kinds moves F to
   42/24/9). As constructed, this declaration changes nothing versus
   v2's derived boundary and set (same members, same kinds), so it buys
   no gain — but it is honestly constructible and not verb-keyed.
3. **Per-fact frame anchor + relation — anchor honest, relation
   VERB-KEYED.** The anchor itself (the line object, or an explicit
   anchor field when carried, as in C3) is honest. The relation
   (defines/uses/amends/reads/about) is carried by no entry in the
   corpus and cannot be derived from roles: AMEND vs NOTE on task-83
   differ only in the verb, as do ACT vs QUERY. Supplying it means a
   verb → relation table (the ceiling run), labelled VERB-KEYED. The
   relation takes precedence over the anchor kind in the probe's F rule:
   C1 requires it (a NOTE about a registered apparatus-kind entity is
   world from the relation, not frame from registration).
4. **O-relevant party roles (respondent / concerned / owner) — NOT
   BUILDABLE AT ALL, not even from the verb.** The respondent is a
   specific party no field names; the verb tells you a respondent
   exists, not who it is. (ACK's `refused` prose names human:op-07 and
   agent:claude-07, but that is prose, not a role, and it does not
   identify which party is concerned.) This declaration is absent in
   every run, honest and ceiling alike. It is the irreducible gap: it
   accounts for the 4 QUERY + 1 ACK + 2 NOTE O-refusals in the ceiling,
   and it cannot be filled by any table.
5. **Act effect class for kind-less facts — VERB-KEYED** (same as
   declaration 1: the effect class is keyed by act, and the act is the
   verb on this corpus).

## Counterexamples C1–C3

Drafted in corpus wire-line form, each carrying the field the spec
names for it. Expected bits are the positions' FSO from the test model,
except O on C1/C3, where refusal is the spec's correct behaviour (the
party is unnamed) and is scored as a correct refusal.

| | H-strict | H-prime (v2) | Ceiling (VERB-KEYED) |
|---|---|---|---|
| **C1** NOTE about host:build-01 (registered, in-boundary). F must be world (1) from the relation, not frame (0) from registration. | F=1 OK; S AMB; **O=0 WRONG** (expected 1) | **F=0 WRONG**; S AMB; **O=0 WRONG** | F=1 OK; S=0 OK; O=AMB (correct refusal) |
| **C2** ACT on a conserved unit, carrying kind=unit. S must be substance (1) from the act, not sign (0) from kind-field presence. | F=1 OK; S AMB; O=0 OK | **F=0 WRONG; S=0 WRONG**; O=0 OK | F=1 OK; S=1 OK; O=0 OK |
| **C3** CREATE of widget-99 (never registered), anchor=log. F must be frame (0) from the anchor being the log, not AMB from the anchor kind being unknown. | F=0 OK; S AMB; O=AMB (correct refusal) | F=0 OK; S=0 OK; O=AMB (correct refusal) | F=0 OK; S=0 OK; O=AMB (correct refusal) |

What C1–C3 show:

- **C1 (F): the relation field genuinely decides F when supplied.**
  The honest run gives F=1 from the `anchor_relation: "about"` field
  the entry carries — the first world fact the honest function ever
  derives. The H-prime run gives F=0 WRONG: v2's anchor-kind rule
  (registered apparatus-kind anchor → frame) is the registration proxy
  C1 was designed to break, and it breaks it. **C1 (O): the honest
  runs get O wrong.** With no act definition the function falls back to
  the subject as the O-relevant party (host:build-01, in the boundary →
  self), but for NOTE the O-relevant party is the owner of the noted
  work, not the subject. The ceiling correctly refuses (the act
  definition names the owner, which is absent). So C1 exposes a fifth
  wrong-O shape the corpus does not contain (NOTE via subject), in
  addition to the corpus's four (QUERY via actor).
- **C2 (S): the entity-kind table actively misleads.** The honest run
  refuses S (correct behaviour — it does not know the act). The
  H-prime run gives S=0 WRONG from kind=unit → representation, and
  F=0 WRONG from the same kind's frame_domain — the kind-field proxy
  fails both bits at once on the counterexample it was designed for.
  The ceiling recovers both bits, but only via the verb-keyed act and
  relation tables.
- **C3 (F): passes in all runs, but only the honest and ceiling runs
  pass it via the supplied anchor.** H-strict and the ceiling use the
  entry's `anchor: "log"` field (frame). H-prime also gives F=0, but
  via the kind fallback (kind=actor → apparatus → frame) — the proxy
  route, right answer for the wrong reason: its anchor (the object
  widget-99) is unregistered, so the anchor rule refuses and the kind
  fallback rescues it.
- **Per the spec's falsifier criterion** ("if it passes the corpus and
  fails C1–C3, it is another verb proxy"): the honest function fails
  the corpus (0/75) and passes C1–C3's F bits only where genuine fields
  are supplied, while S on C2 passes only via verb-keying. The F rule
  is sound as a field consumer (C1, C3); the S derivation is
  verb-keyed (C2); and the O rule has a wrong-bit failure mode the
  corpus does not show (C1).

## L5/L6 check

Kind-field presence still predicts F/S in the corpus: the kind field is
present on 42 entries, and all 42 have true F=0 and true S=0. The
honest runs never break the correlation — they never derive F=1 or S=1
on a kind-less entry (0 in both honest runs), because they never derive
F=1 or S=1 at all. The ceiling breaks it (S=1 derived on 18 kind-less
entries — 6 ACT, 2 PAY, 10 MEASURE; F=1 on 15 — 6 ACT, 4 QUERY, 2
NOTE, 1 ESTIMATE, 2 PAY), but only through the verb-keyed tables. The
correlation is therefore broken in the ceiling by a verb proxy, not by
a derivation. The L1 mixed stored-6 groups and L4 (13/13 verbs
single-valued FSO) are re-confirmed by the probe's computed lemmas.

## Conclusion

B does not close the gap on this corpus, in any honest form. The five
declarations, as the corpus allows them to be constructed, add nothing
over v2: declaration 2 is honestly constructible and buys nothing;
declarations 1, 3 and 5 are verb-keyed (ceiling only); declaration 4
is unbuildable even from the verb. The strict honest run recovers 0/75
because the spec's S reassignment removes the entity-kind table as an
S source without replacing it; retaining that table (H-prime) restores
v2's 6/75 exactly. The ceiling's 15/75 is the upper bound on what the
declarations could buy if the corpus carried act and relation as
roles — and even there, 60 of 75 stay refused, all on O, because most
entries name no O-relevant party. The binding constraint is O, and it
is structural: OPEN/COMMIT/BIND/MEASURE/ESTIMATE and the non-principal
CREATEs carry no party for the O rule to compare, and the
QUERY/ACK/NOTE parties are not named anywhere. Two further findings
from the counterexamples: the relation field genuinely decides F when
supplied (C1, C3 — the F rule is sound as a field consumer), and the
entity-kind table is not merely insufficient but actively misleading
(C2 — it gives the wrong F and the wrong S on the counterexample).
What would change the verdict: a corpus that carries act, anchor,
anchor-relation and respondent/owner/concerned-party roles as fields
(the spec's declarations 3 and 4 as real entry fields, and the act as
a role rather than the wire-line type), plus an O rule that can decide
O for log-structure and measurement entries that name no party — or a
decision that B is "6 bits + verb table" after all, with the
no-label-lookup constraint lifted.

## Reproduction

From the repo root (branch lab/launch-vectors-muse, uncommitted):

```
python3 labs/2026-12-03-stream-launch-paths-muse/notes/derive_function_b_probe.py \
    --v2 <path to v2 derive_context.py>
```

`--v2` is supplied on the command line so the probe file carries no
machine path. `--corpus` and `--model-dir` default to the repo-relative
docs/kernel-model/test paths; `--out-csv` defaults to the traces path
above. The probe asserts the corpus SHA-256 before running, runs 9
self-tests (determinism, Ambiguous-on-absence, Invalid ×4, no
quantity → S, relation-beats-registration), and prints the counts,
refusal breakdown, L5/L6 check, the (stored-6, key-set) identification
check, and the C1–C3 verdicts to stdout.
