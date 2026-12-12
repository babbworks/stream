# Verb Table — draft working table (128 positions)

Standing: **draft working table, not affirmed Verb Table v1, never
normative.** Owner direction 2026-12-12: naming attempt 1 (DIGEST
grid) and attempt 2 (seed labels) are both proposals, attempt 2 the
stronger; neither is definitive. The target is a true Verb Table v1,
affirmed by the owner and included with spec v0.1c or v0.1d after the
multi-stage analysis and improvement of the spec completes. This
folder is where that table is worked on until affirmation.

Regenerate: `python3 design/verb-table/signatures_batch1.py` then
`python3 design/verb-table/build_verb_table.py` (stdlib only; batch 1
replays constructed logs through the native kernel and writes
`signatures-batch1.csv`; build reads atlas occupancy/continuation/
refusal data, focus-verb-map positions and batch 1, writes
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
- `signature_*`: defined-proposed for batch 1 c 0–31 (below),
  **undefined for c 32–127.** No role is forbidden by any evidence:
  all four roles encode for every relation.
- `phase_behaviour`: probed per position for batch 1; general phase
  rule per d-054 elsewhere, per-verb restrictions undefined.
- `continuation_neighbours`: lawful continuations from the atlas
  continuation graph (768 edges; degree 4 or 8 by M bit).
- `refusal_codes`: first refusal code per phase under the atlas
  naive template sweep, deduplicated. This charts pipeline masking,
  **not** reachability; targeted probes are staged (FND-002).
- `example`: replayed example for batch 1 c 0–31; **undefined for
  c 32–127.**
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

## Way forward

Work stem by stem: 16 stems of 8 positions, each a coherent family.
Per stem, resolve contested names, name c=117 in its stem, define
argument signatures and phase restrictions, and add one replayed
example per position. Findings go to
`design/registers/findings.csv` in the same pass; no finding lives
only here.

## Affirmation gate

Verb Table v1 is affirmed only when all of these hold and the owner
affirms:

1. Every row has a v1 name; the 37 disagreements and c=117 are
   resolved or explicitly carried open by owner decision.
2. Every row has a defined argument signature (s/o/k/m required,
   optional, forbidden).
3. Every row has an example entry that replays with the expected
   verdict.
4. Phase behaviour per verb is stated, sample included.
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
