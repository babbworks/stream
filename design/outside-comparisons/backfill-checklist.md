# Backfill checklist — Winskel, polycursion, origami

**Date:** 2026-12-12. **Scope:** item-by-item accounting for the three existing
comparisons backfilled into the Outside Comparisons Register, so completeness can
be audited. Post-backfill additions are listed separately at the end and are
**outside** the three-document completeness count.

Documents backfilled, read in full for this build:

- `comparisons/winskel-ictac-2015.md`
- `comparisons/polycursion-sources.md`
- `comparisons/origami-folding-inspiration.md`
- plus `comparisons/polycursion-note-2026-12-11.md` and the register README master-overview baseline (workspace original)
  for source/baseline provenance.

## Counts

| Table | Backfill rows | Post-backfill | Total |
|---|---|---|---|
| `sources.csv` | 18 | +1 pending q-stability | 19 |
| `observations.csv` | 76 | +0 (no findings claimed for unread paper) | 76 |
| `suggested-work.csv` | 22 | +1 pending q-stability comparison | 23 |

Observation tags: 19 confirmed_resonance, 29 open_question, 11 amusing_only,
17 divergence_break.
Observation posture: 75 compare_as_is, 1 revisionary_candidate (EXT-OBS-025,
Winskel Q3); change_scale 75 none, 1 unknown.
Work status: 21 parked (20 backfill + 1 pending), 0 queued, 0 active, 1 done
(EXT-WORK-016, polycursion T4 already answered), 1 set_aside (EXT-WORK-006,
probability as kernel work).
Work posture: 17 compare_as_is, 6 revisionary_candidate; change_scale 16 none,
4 minor, 3 unknown.
Source read status: 1 read_in_full (Winskel), 4 mapped_from_note (polycursion),
13 consulted_via_web_full_read_not_claimed (origami), 1 abstract_only
(q-stability, pending).

## Winskel (`winskel-ictac-2015.md`) — source EXT-SRC-001

| Doc item | Register mapping |
|---|---|
| §2 contacts C1–C12 | EXT-OBS-001 – EXT-OBS-012, one row each |
| §3 divergences 1–7 | EXT-OBS-013 – EXT-OBS-019, one row each, tag divergence_break |
| §4 R1, R2, R3 | EXT-OBS-020, EXT-OBS-021, EXT-OBS-022 |
| §4 Q1 | EXT-OBS-023 → EXT-WORK-002 |
| §4 Q2 | EXT-OBS-024 → EXT-WORK-003 |
| §4 Q3 | EXT-OBS-025 → EXT-WORK-004 (revisionary_candidate, scale unknown) |
| §4 Q4 | EXT-OBS-026 → EXT-WORK-001 (deduplicated probe family) |
| §4 Q5 | EXT-OBS-027 → EXT-WORK-005 |
| §4 A1–A5 | EXT-OBS-028 – EXT-OBS-032, tag amusing_only, no work rows (by design) |
| §5 check 1 (parallel causes) | EXT-WORK-004 |
| §5 check 2 (hiding/views) | EXT-WORK-003 |
| §5 check 3 (partial-order view + replay probe) | EXT-WORK-002 (view) + EXT-WORK-001 (probe) |
| §5 check 4 (Reader receptivity) | EXT-WORK-005 |
| §5 check 5 (probability do-not-pursue) | EXT-WORK-006 set_aside (kernel) + EXT-WORK-007 parked (view framing preserved) |
| PATH-WIN-001 unfolding | path_id on EXT-OBS-001, EXT-OBS-019, EXT-OBS-020 |
| PATH-WIN-002 history shape | path_id on EXT-OBS-002, EXT-OBS-013, EXT-OBS-021, EXT-OBS-023 |
| PATH-WIN-003 hiding/composition | path_id on EXT-OBS-005, EXT-OBS-018, EXT-OBS-022, EXT-OBS-024 |
| PATH-WIN-004 parallel causes | path_id on EXT-OBS-006, EXT-OBS-025 |
| PATH-WIN-005 replay order | path_id on EXT-OBS-010, EXT-OBS-026 |
| PATH-WIN-006 probability | path_id on EXT-OBS-008, EXT-OBS-014, EXT-OBS-031; work EXT-WORK-006/007 |
| §1 exposition (event structures → edc) | Source-side exposition; captured via C/R/Q/A rows above, no separate observation rows — see "Not register-worthy as separate rows" |

## Polycursion (`polycursion-sources.md` + note) — sources EXT-SRC-001–005

| Doc item | Register mapping |
|---|---|
| Source 1 adaptive networks | EXT-SRC-002, mapped_from_note |
| Source 2 graph dynamical systems | EXT-SRC-003, mapped_from_note |
| Source 3 Winskel | EXT-SRC-001 (shared with Winskel comparison, not duplicated), read_in_full |
| Source 4 Petri nets | EXT-SRC-004, mapped_from_note |
| Source 5 domain theory | EXT-SRC-005, mapped_from_note, author unknown/unverified |
| (b) source maps 1–5 | EXT-OBS-033 – EXT-OBS-037, one row each |
| (c) synthesis as sent | EXT-OBS-038 |
| (c) component 1 event paths | EXT-OBS-039 → EXT-WORK-002 |
| (c) component 2 changing graph | EXT-OBS-040 → EXT-WORK-021 (neighbourhood check), EXT-WORK-016 (T4) |
| (c) component 3 local update rules | EXT-OBS-041 |
| (c) lattice permission order | EXT-OBS-042 → EXT-WORK-022 |
| (c) lattice information order | EXT-OBS-043 |
| (c) lattice limits / no lattice of states | EXT-OBS-044, tag divergence_break |
| (c) nonmonotonic items | EXT-OBS-045 |
| (c) T1 replay order | EXT-OBS-046 → EXT-WORK-001 (deduplicated) |
| (c) T2 conflict/synchronise | EXT-OBS-047 → EXT-WORK-014 |
| (c) T3 feedback cycles | EXT-OBS-048 → EXT-WORK-015 (kernel termination form) |
| (c) T4 changing link | EXT-OBS-049 → EXT-WORK-016, status done/answered, evidence d-067 etc. |
| (c) T5 Lean vs scenario | EXT-OBS-050 → EXT-WORK-017 |
| (d) polycursion branch 4382ad5 unreviewed | EXT-OBS-051 → EXT-WORK-018 |
| PATH-POLY-001 adaptive networks | path_id EXT-OBS-033, EXT-OBS-040; work EXT-WORK-021 |
| PATH-POLY-002 update order | path_id EXT-OBS-034, EXT-OBS-041, EXT-OBS-046; work EXT-WORK-001 |
| PATH-POLY-003 Winskel history | path_id EXT-OBS-035, EXT-OBS-039 |
| PATH-POLY-004 Petri nets | path_id EXT-OBS-036; work EXT-WORK-019 |
| PATH-POLY-005 domain theory | path_id EXT-OBS-037, EXT-OBS-042–044, EXT-OBS-050; work EXT-WORK-017, EXT-WORK-022 |
| Next-check 1 T1 probe | EXT-WORK-001 |
| Next-check 2 T4 answered | EXT-WORK-016 done |
| Next-check 3 T5 pilot decision | EXT-WORK-017 |
| Next-check 4 review branch | EXT-WORK-018 |
| Next-check 5 Petri question-mapping | EXT-WORK-019 |
| Standing: four sources not read in full | EXT-WORK-020 (full reads), parked |
| Note synthesis/tests as sent | Captured via EXT-OBS-038 and T1–T5 rows; note itself is provenance in source rows |

## Origami (`origami-folding-inspiration.md`) — sources EXT-SRC-006–018

| Doc item | Register mapping |
|---|---|
| Sources list, 13 bullets | EXT-SRC-006 – EXT-SRC-018, one row per bullet; fold-and-cut and Huzita–Hatori bullets each keep their two URLs in one row; years unknown where doc prose does not state them |
| §1.1 fold as reflection/contact | Source exposition → M1/E1 rows EXT-OBS-052, EXT-OBS-065 |
| §1.2 crease pattern as plan | Source exposition → M2/M7 rows EXT-OBS-053, EXT-OBS-061 |
| §1.3 seven operations | Source exposition → M4/E5 rows EXT-OBS-055, EXT-OBS-069 |
| §1.4 local arithmetic, global hard | Source exposition → M5 rows EXT-OBS-057, EXT-OBS-058 |
| §1.5 design easier, TreeMaker | Source exposition → M6 rows EXT-OBS-059, EXT-OBS-060 |
| §1.6 fold-and-cut theorem | Source exposition → M8 row EXT-OBS-062 |
| M1 points into touch / minimal moves | EXT-OBS-052 → EXT-WORK-008 |
| M2 crease pattern vs log | EXT-OBS-053 |
| M3 unfolding sheet vs genesis | EXT-OBS-054 |
| M4 seven axioms vs eight moves | EXT-OBS-055 amusing_only + EXT-OBS-056 open question (completeness) → EXT-WORK-009 |
| M5 local vs global | EXT-OBS-057 confirmed_resonance + EXT-OBS-058 open question (layer-order analogue) → EXT-WORK-010 |
| M6 TreeMaker vs first distinction | EXT-OBS-059 confirmed_resonance + EXT-OBS-060 amusing attached (circles) → EXT-WORK-011 |
| M7 folded stack | EXT-OBS-061 → EXT-WORK-002 and EXT-WORK-001 (test pointer) |
| M8 fold-and-cut rhythm | EXT-OBS-062 amusing_only, no work row |
| M9 simple folds | EXT-OBS-063 amusing_only, pointer to EXT-WORK-001 only |
| M10 mountain/valley | EXT-OBS-064 amusing_only, no work row |
| E1 fold distance | EXT-OBS-065 → EXT-WORK-008 |
| E2 trace diagram | EXT-OBS-066 → EXT-WORK-002 (merged with partial-order view) |
| E3 paired Reader views | EXT-OBS-067 → EXT-WORK-012 |
| E4 shorter-trace probe | EXT-OBS-068 → EXT-WORK-001 (deduplicated probe family) |
| E5 move table | EXT-OBS-069 → EXT-WORK-013 |
| §4 breaks 1–7 | EXT-OBS-070 – EXT-OBS-076, one row each, tag divergence_break |
| §5 question 1 fold distance/minimum | EXT-WORK-008, owner decision which minimum |
| §5 question 2 trace diagram/which trace | EXT-WORK-002, owner decision view wanted + trace choice |
| §5 question 3 probe family run? | EXT-WORK-001, scheduling triage |
| §5 question 4 paired views timing | EXT-WORK-012, owner timing decision |
| §5 question 5 move table worth page? | EXT-WORK-013, low-stakes triage |
| §5 question 6 scope check | Scope/triage question, recorded here and in README routine; deliberately **not** a work row |
| "Origami indexing" not a term / zero hits | Standing note in doc; captured in M/break rows (esp. break 3, no folding-created index), no separate row |

## Deduplication decisions

1. **Replay-order / shorter-trace probe family is one row, EXT-WORK-001.**
   Winskel Q4 (swap independent entries), polycursion T1 (same test), and origami
   E4 (delete/merge for shorter equivalent) plus origami §5 Q3 explicitly say to
   run them together as one probe family, not three. The row keeps two named
   sub-probes so the shorter-trace question is not collapsed into swap-order.
   M7 and M9 point at this row as their test; they do not create extra rows.
2. **Folded stack / partial-order view / trace diagram is one row, EXT-WORK-002.**
   Winskel Q1 (derived partial-order view), polycursion component-1 limit (no
   such view exists), origami M7 (stack ordering question), and origami E2
   (crease-pattern diagram, which the doc itself calls Q1 drawn in origami
   clothes) are one thread with a specification phase and a diagram phase.
   EXT-WORK-002 is also the independence-criterion prerequisite for EXT-WORK-001.
3. **Winskel source is one row, EXT-SRC-001**, serving both the Winskel and
   polycursion comparisons (`comparison = winskel;polycursion`), with both
   baselines recorded. Not duplicated per comparison.
4. **Probability split into two rows on purpose:** EXT-WORK-006 set_aside
   (kernel work, do not pursue) and EXT-WORK-007 parked (view/estimate framing
   preserved). Merging them would either lose the framing or resurrect the
   kernel idea.
5. **Amusing-only items get observation rows but no work rows** (Winskel A1–A5,
   origami M4 numbers, M6 circles, M8, M9, M10), except where the doc itself
   attaches a real question, which is split into its own row (M4 completeness
   EXT-OBS-056, M5 layer-order EXT-OBS-058).
6. **Posture reclassification is minimal at backfill.** Only Winskel Q3
   observation is revisionary_candidate, because that doc explicitly asks
   whether a fundamental (duplicate/identical-retry handling) should become
   expressible differently. Six work rows that would add a view/quantity/theory
   if pursued are revisionary_candidate with scale and invariants named;
   all other rows compare_as_is. No backfill row is marked major: no document
   proposes a major fundamental change, and unknown is used where scale is
   genuinely unassessed (Q3, conflict theory, q-stability pending).

## Not register-worthy as separate rows (with reason)

- **Source-side exposition** (Winskel §1, origami §1.1–1.6): what the source says
  in its own terms. Captured through the contact/mapping rows it feeds, mapped
  in the tables above. Separate rows would duplicate the source document without
  adding a STREAM observation.
- **Origami §5 question 6 scope check:** a triage question for the owner ("pursue a
  thread first, or file as inspiration?"), not a test or observation. Recorded
  here and in the README routine.
- **Path tables as rows:** PATH-WIN/PATH-POLY paths are framing, cross-referenced
  via `path_id` on observation rows and origin items on work rows, not duplicated
  as observation rows. Every path ID appears in the tables above.
- **Master-overview set itself:** baseline provenance, recorded in each source
  row's `master_baseline`, not an outside source.

## Post-backfill additions (outside three-doc completeness count)

Added 2026-12-12 under the owner's addendum, while the backfill was running:

- **EXT-SRC-019** — Javanmard, Mirrokni & Woodruff, "A Proof of the Symmetric
  q-Stability Conjecture for Boolean Functions on [1/2,9]", arXiv:2612.11578,
  submitted 2026-12-07, Lean 4 verified, repo
  `google-research/symmetric-q-stability-lean`. Introduced by the owner 2026-12-12.
  `read_status = abstract_only` (parent verified abstract and repo existence
  only); comparison pending; baseline to be pinned at comparison time.
- **EXT-WORK-023** — parked full-comparison work row. Preliminary contact points
  (hypercube {-1,1}^7 / dictator-vs-majority, noise stability vs perturbation,
  correlation distillation vs agreement/attestation, Lean spec/proof separation
  as method) are recorded **in that row's notes, tagged hypothesis only**.
  **No observation rows** were written for this paper: it has not been read in
  full, and no findings are claimed.
- **Two-posture guardrails** (Posture A compare-as-is; Posture B revisionary with
  owner gate, invariants, layer, minor/major, reversibility, settling test)
  added to README, both CSV schemas (`posture`, `fundamental_touched`,
  `change_scale`, plus `invariants_at_stake` on work rows), and
  `comparison-template.md`. Backfill rows default compare_as_is/none except as
  noted in deduplication decision 6.

## Verification (run 2026-12-12, observed results)

Verification script over the three CSVs in this folder:

- All three CSVs parse with Python `csv` module; header rows present;
  **no ragged rows** (sources 12 fields/19 rows, observations 14 fields/76 rows,
  suggested-work 17 fields/23 rows).
- IDs unique within each table: 19 source IDs, 76 observation IDs, 23 work IDs,
  no duplicates.
- Every referenced `source_id` in observations and `observation_id` in
  suggested work resolves: **zero unresolved references**. (EXT-WORK-023 has no
  observation_ids, correctly, pending full read.)
- Enum checks pass: observation tags, posture values, change_scale values, and
  work statuses all within the defined sets.
- Replay-order probe check: exactly **one** work row cites Winskel Q4
  (EXT-WORK-001), with origin items naming Winskel Q4, polycursion T1, and
  origami E4.
- Quote-check sample against source documents: key phrases/mechanisms in
  observation rows verified present in their docs ("log position ≠ causation"
  and "611" in Winskel doc; "d-067" in polycursion doc; "768" and "Maekawa" in
  origami doc). Observation one-liners were written from the documents read in
  full for this build and state no stronger claim than their doc: resonances are
  tagged as language/structure, amusing items as do-not-build, breaks as breaks,
  and unrun probes as open questions.
- Checklist completeness: every numbered item in the three documents
  (C, divergence, R, Q, A, source maps, synthesis components, T, PATH, M, E,
  breaks, §5 questions/checks, next-checks, sources lists) is mapped in the
  tables above to an observation/work/source ID, a path cross-reference, or an
  explicit not-a-row reason. **Zero unmapped items without a reason.**
