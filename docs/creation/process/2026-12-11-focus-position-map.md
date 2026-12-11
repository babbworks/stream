# Focus family × position map: first pass

**Date:** 2026-12-11 · **Status:** Exploratory study and replay evidence; no spec or verb-signature decision.

## Question

What can the nine proposed Reader focus families be paired with in the existing 128-position language, and what is required before we can say a named verb is supported for a family?

## Sources inspected

- `spec/versions/v0.1c.md` §§2.6, 5–8, and 13.2–13.8: relation slot types, stored/derived bits, phases, authority, and effects.
- `spec/versions/v0.1b.md` §§4.2, 5.2–5.7: inherited relation descriptions, identity classes, authority, and relation operations.
- `kernel/v0.1c/kernel/kernel01c.py`: role-specific births, class derivation, F/S/O derivation, continuation, guards, and effects.
- `kernel/v0.1c2/seed/a1/label_sources.json`: current stem and verb labels attached to the 128 positions.
- `kernel/v0.1c/examples/make_reader_study.py`: the fictional Reader study fixture and accepted `is` patterns.

## Operation and reproducible outputs

Decoded each position using `c = 64F + 32S + 16M + 8O + 2R + D`, where the relation index is `R` and the relation order is `in`, `is`, `may`, `to`. Joined those positions to the nine focus-family labels to compute `9 × 128 = 1,152` candidate pairs. Recorded the initial 9 × 4 relation fit judgments and role shapes; generated the position and pair tables with:

```sh
python3 design/focus-verb-map/build_focus_matrix.py
python3 design/focus-verb-map/run_seed_kind_probe.py
mach sheets build design/focus-verb-map
mach sheets lint design/focus-verb-map
```

The generated workbook has Questions, Focus relations, Positions, Focus positions, and Seed kind probes sheets. CSV files are the source of truth. Lint passed with 5 CSV files and 1,337 data rows.

## Replay probe and raw result

The seed-kind probe starts from the in-memory fictional Reader fixture. Fixture SHA-256: `b13820b3135a957b49d3cde4fce71f4f0e5c6ad4c5ea5ee3dba67454e26d0b01`; v0.1c seed SHA-256: `0698d3dbb07386f4149b9fc7cf2198180d0a8caf4a756b9301e2f8924650e268`; policy SHA-256: `90d60d2c68053642004aba9b442422abfba7ed13ce4e9d5d8ceac2c9a8a317e2`.

For each family, appended a proposed `is` assertion in memory: the focus is a newly born subject, the property is a newly born generic thing, `k` is the seed kind Register 2, `m` is text, and the recorder is root Register 14. Record-class candidate kinds use c=2; resource-class candidate kind 7 uses c=34. All nine appended entries replayed accepted: people, groups, machines, things/resources, places, information/documents, claims/ideas, events/undertakings, and time spans. Results and hashes are in `design/focus-verb-map/seed_kind_probes.csv`.

## Inference and limits

This demonstrates only that the chosen candidate seed kinds can participate in this one owned `is` assertion shape under this fixture and policy. The family-to-kind assignments are hypotheses, not spec definitions; the generic thing used for a time-span focus does not make it a temporal kind. The current Reader composer still sends every family through the same generic thing-kind record with family/name in text. It has not yet encoded the seed-kind variation tested here.

The 1,152 rows are not 1,152 validated actions. The relation fit code is repeated across each relation's 32 cells and is only a starting semantic judgment. The position labels are mnemonic labels; v0.1c does not define each of 128 named verbs as a separate typed signature. Each row keeps visible F, S, M, O, D and phase constraints: F=1 requires `src`; S follows the subject's fixed class; O follows ownership; M changes the pending posture/effect; D requires a valid continuation/undo. A beginning, ending, source report, authority target, quantity unit, or evidence link may add requirements beyond the focus relation label.

## Next step

Choose a small number of verb families under each relation and write explicit signatures before adding verb choices to the Reader. Start with: (1) one-focus `is` notes and claims, (2) `in` membership/location with the one-place resource guard, (3) `may` grants with principal, target, actions, scope, and authority, and (4) `to` postings with books, unit, quantity, and balance/issuer guards. For each family, test a sole-owner and partnership setup plus accepted and near-neighbor refused cases. Keep kernel verdicts separate from any profile or organizational judgment.
