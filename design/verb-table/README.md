# Verb Table — draft working table (128 positions)

Standing: **draft working table, not affirmed Verb Table v1, never
normative.** Owner direction 2026-12-12: naming attempt 1 (DIGEST
grid) and attempt 2 (seed labels) are both proposals, attempt 2 the
stronger; neither is definitive. The target is a true Verb Table v1,
affirmed by the owner and included with spec v0.1c or v0.1d after the
multi-stage analysis and improvement of the spec completes. This
folder is where that table is worked on until affirmation.

Regenerate: `python3 design/verb-table/build_verb_table.py`
(stdlib only; reads atlas occupancy/continuation/refusal data and
focus-verb-map positions; writes `verb-table-draft.csv`).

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
- `signature_*`: **undefined for all 128.** Per-verb argument
  signatures (which of s/o/k/m are required, optional, forbidden)
  do not exist yet and are not invented here.
- `phase_behaviour`: general phase rule per d-054; per-verb phase
  restrictions are undefined.
- `continuation_neighbours`: lawful continuations from the atlas
  continuation graph (768 edges; degree 4 or 8 by M bit).
- `refusal_codes`: first refusal code per phase under the atlas
  naive template sweep, deduplicated. This charts pipeline masking,
  **not** reachability; targeted probes are staged (FND-002).
- `example`: **undefined for all 128.** No per-verb replayed
  example exists yet.
- `status`: `named` 39 (attempt 1 named and attempts agree),
  `proposed` 51, `contested` 37 (attempts disagree), `open` 1
  (c=117).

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
