# Verb Table — draft working table (128 positions)

Standing: **draft working table, not affirmed Verb Table v1, never
normative.** Owner direction 2026-12-12: naming attempt 1 (DIGEST
grid) and attempt 2 (seed labels) are both proposals, attempt 2 the
stronger; neither is definitive. The target is a true Verb Table v1,
affirmed by the owner and included with spec v0.1c or v0.1d after the
multi-stage analysis and improvement of the spec completes. This
folder is where that table is worked on until affirmation.

Regenerate: `python3 design/verb-table/signatures_batch1.py`,
`python3 design/verb-table/signatures_batch2.py`,
`python3 design/verb-table/signatures_batch3.py`,
`python3 design/verb-table/signatures_batch4.py`, then
`python3 design/verb-table/build_verb_table.py` (stdlib only; batches
replay constructed logs through the native kernel and write
`signatures-batch{1,2,3,4}.csv`; build reads atlas occupancy/continuation/
refusal data, focus-verb-map positions and batches 1-4, writes
`verb-table-draft.csv`).

## Address

A verb name belongs to a position `c` (0–127,
`c = 64F + 32S + 16M + 8O + 2R + D`). Phase modifies the claim, it
does not rename the verb: four phases — sample 00, end 01, begin 10,
instant 11 (opens/closes bits) — give 512 entry types addressed
`c + phase`. Sample has distinct treatment already encoded: a sample
inside an open interval cites its begin, a lone sample stands alone,
and a sample is a gauge reading that posts no quantity (d-054;
FND-013).

## Columns

`c, bits, stem, attempt1_name, attempt2_name, agreement,
proposed_v1_name, signature_s, signature_o, signature_k, signature_m,
phase_behaviour, continuation_neighbours, refusal_codes, example,
status`

- `attempt1_name`: DIGEST grid — 51 named, 35 proposed, 42 open.
- `attempt2_name`: seed labels — 127 labelled; position 117
  unlabeled in both attempts.
- `agreement`: `agree` 49, `disagree` 37,
  `attempt1_open_attempt2_labelled` 41, `both_unlabelled` 1 (c=117).
- `proposed_v1_name`: attempt 2 as draft base (stronger proposal);
  empty at c=117. A draft base is not a decision per row.
- `signature_*`: defined-proposed for batches 1-4 c 0–127 (below),
  **128/128, none undefined.** Reported positions also require
  the `src` extra (source principal), recorded in evidence. No role is forbidden by any evidence:
  all four roles encode for every relation.
- `phase_behaviour`: probed per position for batches 1-4;
  per-verb restrictions beyond probed pattern undefined.
- `continuation_neighbours`: lawful continuations from the atlas
  continuation graph (768 edges; degree 4 or 8 by M bit).
- `refusal_codes`: first refusal code per phase under the atlas
  naive template sweep, deduplicated. This charts pipeline masking,
  **not** reachability; targeted probes are staged (FND-002).
- `example`: replayed example for batches 1-4 c 0–127, all rows.
- `status`: `named` 39 (attempt 1 named and attempts agree),
  `proposed` 51, `contested` 37 (attempts disagree), `open` 1
  (c=117).

## Stem batch 1 (2026-12-12, c 0–31)

First four stems — ENCLOSURE (`in`), CLAIM (`is`), PERMISSION
(`may`), POSTING (`to`) — at F=0 enacted, S=0 record class: every
relation × M × O × D, the complete enacted record-class cube.
Evidence: v0.1b §4.2 slot table carried into v0.1c §2.6, v0.1c
§7/§8/§13, native kernel probes replayed in
`signatures_batch1.py`; per-row evidence and name judgement in
`signatures-batch1.csv`.

- Signatures defined-proposed 32/32, undefined 96. By relation:
  `in` s member + o boundary required, k member-kind and m location
  optional; `is` s bearer + o property required, k value-kind
  optional, m required D=0 / optional-ignored D=1; `may` s holder +
  o scope + k action list required, m limit optional (+unit extra);
  `to` s from-book + o to-book + k unit + m quantity ≥1 required.
- Kernel is more permissive than relation semantics: only s absent
  (501) and posting `to` absent o/k/m (704) refuse; other absent
  required roles are accepted with degenerate effect (FND-036).
  Signature required therefore means required for the named act,
  not yet kernel-enforced.
- Examples replayed 32/32: instant accepted 24, refused 8. The 8
  are M=1 D=1 positions (c 17, 19, 21, 23, 25, 27, 29, 31):
  unreachable in kernel probes — no cites 600, cites pending 602,
  cites committed 601 settlement O-flip rule (FND-037).
- Phase probed all 32: M=0 begin in-progress / end applies /
  sample reading; M=1 D=0 instant and begin open pending item and
  end citing that begin is refused 603 (kind pending, not
  in-progress); D=1 sample citing an establishment is accepted as
  reading yet marks the cited item undone (FND-037).
- Names: agree 10, disagree 16, attempt1-open 6. Attempt 2 retained
  as draft base on every row; contested rows stay contested,
  owner judgement at affirmation (FND-038).

## Stem batch 2 (2026-12-12, c 32–63)

Stems OPERATION (`in`), SETTING (`is`), CLEARANCE (`may`), SUPPLY
(`to`) at F=0 enacted, S=1 resource class: every relation × M × O ×
D, the complete enacted resource-class cube. S is derived
(v0.1c §13.2): S=1 iff class(kind(s)) = resource; among seed kinds
only ITEM (kind 7) is resource class, and a new kind born in a
located `in` fact is resource class. Examples pre-birth a resource
subject owned by owner (O=0) or alice (O=1); `to` from-books are
funded as resource-kind books. Per-row evidence and name judgement
in `signatures-batch2.csv`, replayed by `signatures_batch2.py`.

- Signatures defined-proposed 32/32 (64/128 cumulative), undefined
  64. Subject is resource-class in every relation: member, bearer,
  holder, from-book. Other roles as batch 1 by relation.
- Examples replayed 32/32: instant accepted 24, refused 8 — the
  M=1 D=1 positions c 49, 51, 53, 55, 57, 59, 61, 63, same
  unreachable shape as batch 1 (FND-037). Phase pattern identical:
  M=1 begin pending, end citing it refused 603; D=1 sample marks
  cited item undone.
- Resource one-place (702, d-056) guards establishing instant/end
  M=0 D=0 into a different boundary only: second place by begin,
  sample or pending c48 accepted with no membership effect, and
  same boundary again accepted despite d-056 nothing-in-same-
  boundary-twice wording (FND-046).
- Class traps: record-class subject at c32 refused 500; `may`
  holder born here is a principal owning itself, so born holder
  derives O=1 — c36 refused 500, c44 accepted; O=0 holder must
  pre-exist owned by actor. Record-class book at c38 refused 500
  (FND-048).
- Correction to batch 1 evidence: absent o in `in` instant crashes
  KeyError at both c0 and c32, not accepted degenerate; begin and
  sample absent o accepted (FND-047).
- Names: agree 4, disagree 17, attempt1-open 11. Attempt 2 retained
  draft base, contested stays contested (FND-049).

## Stem batch 3 (2026-12-12, c 64–95)

Stems ENROLMENT (`in`), NOTATION (`is`), SHARING (`may`), MESSAGE
(`to`) at F=1 reported, S=0 record class: every relation × M × O ×
D, the complete reported record-class cube. F is derived
(v0.1c §13.2, d-040): F=1 iff the `src` extra is present. Examples
name alice as source and owner as recorder, so source and recorder
differ. Per-row evidence and name judgement in
`signatures-batch3.csv`, replayed by `signatures_batch3.py`.

- Signatures defined-proposed 32/32 (96/128 cumulative), undefined
  32. Roles as batch 1 by relation, subject reported, plus `src`
  extra required on every position: absent src refused 701 in all
  four relations, src on an enacted position refused 500, src
  equal to recorder accepted, src born as a new principal accepted
  (FND-052). Signature required is still semantic where the kernel
  is permissive (FND-036); `src` is the exception, kernel-enforced.
- Examples replayed 32/32: instant accepted 24, refused 8 — the
  M=1 D=1 positions c 81, 83, 85, 87, 89, 91, 93, 95, same
  unreachable shape as batches 1-2 (FND-037). Phase pattern
  identical: M=1 begin pending, end citing it refused 603; D=1
  sample marks cited item undone; cross-frame undo refused 601
  both ways (reported undo of enacted, enacted undo of reported).
- Observation partition separation measured: reported `is`/`in`
  write obs register/members only; unfunded reported `to` accepted
  with obs balances −500/+500 and auth unchanged — no balance
  guard, as agreed (FND-001, FND-054). A `records` link turns a
  reported posting into an enacted one posting in auth.
- Fence leaks measured: a reported `may` grant is appended live to
  the global grants list with no partition field, and a reported
  pending `to` reserve is global — reserving 995 against a funded
  book makes a later enacted posting of 10 refused 703. Reported
  authority and reported reserves therefore reach authoritative
  state even though obs books/register/members do not (FND-051).
  Whether that is intended or a defect is an owner disposition;
  the observation fence as agreed covers balances and labelling,
  not yet grants or reserves.
- Names: agree 19, disagree 0, attempt1-open 13 — the most settled
  cube so far. Attempt 2 retained draft base, no row contested
  (FND-053).


## Stem batch 4 (2026-12-12, c 96–127, final cube)

Stems PRESENCE (`in`), PROGRESS (`is`), ACCESS (`may`), MOVEMENT
(`to`) at F=1 reported, S=1 resource class: every relation × M ×
O × D, the complete reported resource-class cube. Examples
pre-birth a resource subject owned by owner (O=0) or alice
(O=1), name alice as source and owner as recorder; `to`
from-books funded as resource-kind books. Per-row evidence and
name judgement in `signatures-batch4.csv`, replayed by
`signatures_batch4.py`.

- Signatures defined-proposed 32/32, **cumulative 128/128, none
  undefined.** Roles as batch 2 by relation, subject reported
  resource, plus `src` extra required every position: absent
  src refused 701 all relations, record-class subject c96
  refused 500, absent o instant crashes KeyError c96 extending
  FND-047. Signature required still semantic where kernel
  permissive (FND-036); `src` kernel-enforced (FND-052).
- Examples replayed 32/32: instant accepted 24, refused 8 —
  M=1 D=1 c 113, 115, 117, 119, 121, 123, 125, 127, same
  unreachable shape batches 1-3 (FND-037). Phase pattern
  identical; cross-frame undo refused 601 both ways c99/c35.
- Fence leaks confirmed in resource cube (FND-051): reported
  `may` c108 grant appended live global grants, reported
  pending `to` c118 reserve 995 makes enacted c38 posting 10
  refused 703. Unfunded reported `to` c102 accepted obs
  −500/+500, auth unchanged.
- Resource one-place is partition-local (FND-066): reported
  second place instant refused 702 inside obs, same boundary
  accepted, begin/sample/pending second place accepted; but
  enacted place then reported different place accepted, and
  reported place then enacted different place accepted. One
  resource can therefore sit in two places across partitions.
- Names: agree 16, disagree 4 (c108, c110, c121, c125),
  attempt1-open 11, both-unlabelled 1. c117 ACCESS pending
  reported own-access reversal, M=1 D=1 unreachable shape; no
  name invented, owner names it or carries it explicitly open
  at affirmation (FND-067). Attempt 2 retained draft base.

## Way forward

Signatures, phase probes and replayed examples are complete for
all 16 stems. Remaining work is naming judgement: resolve 37
contested names, confirm 41 attempt1-open names, name c=117 or
carry it explicitly open, and state per-verb phase restrictions
beyond the probed pattern. Findings go to
`design/registers/findings.csv` in the same pass; no finding lives
only here.

## Affirmation gate

Verb Table v1 is affirmed only when all of these hold and the owner
affirms:

1. Every row has a v1 name; the 37 disagreements and c=117 are
   resolved or explicitly carried open by owner decision.
2. Every row has a defined argument signature (s/o/k/m required,
   optional, forbidden). Draft-proposed 128/128 batches 1-4;
   owner affirmation still required.
3. Every row has an example entry that replays with the expected
   verdict. Done batches 1-4, instant accepted 96, refused 32
   M=1 D=1 unreachable shape.
4. Phase behaviour per verb is stated, sample included. Probed
   all rows; restrictions beyond pattern still to state.
5. Inclusion target chosen: spec v0.1c or v0.1d.

Until then this table is a working draft and cites as such.

## Decisions recorded 2026-12-12 (owner agreed)

- **O reading:** keep the spec reading (O set when subject owner
  differs from actor) for v0.1c and Verb Table v1 — one rule for all
  relations, one owner lookup. The effect-location alternative is
  recorded as a Reader view annotation, not the stored bit; its
  `to`-leg variants diverge on different cells (FND-006). Freeze
  can revisit with the F/S/O census open.
- **Observation partition:** keep no balance guard on the reported
  (F=1) partition, bounded: Reader and views label it
  reported-not-owned, quantity views never sum it into owned
  balances, and FND-001 stays open until Reader design confirms the
  separation.
- **View space composition:** parked. No view algebra (combining
  views, hiding, authority-safe derivation) is defined; it does not
  block the kernel or this table (FND-016).
