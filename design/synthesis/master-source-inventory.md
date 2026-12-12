# Master source inventory — outside comparisons (Phase 1, 2026-12-12)

Snapshot: register at PR #78 head (stacked on PR #76), 23 sources, 254 observations, 51 work rows. Canonical rows live in design/outside-comparisons/; this inventory audits coverage, it does not replace the register. Observation counts double-count shared cluster rows.

## Coverage summary

- Comparison depth: full 9 (EXT-SRC-001 to 005, 020 to 023), mapped cluster 13 (EXT-SRC-006 to 018, origami, one shared document, full read not claimed), abstract only 1 (EXT-SRC-019, parked by owner decision).
- Posture A: done 9 full sources; cluster-level for 13 origami sources; not done EXT-SRC-019.
- Posture B: done 7 (EXT-SRC-001, 002, 005, 020, 021, 022, 023, each with revisionary observation and DC candidate work row); partial 2 (EXT-SRC-003 one revisionary observation, no DC candidate; EXT-SRC-004 DC1 work row, thin observation base); cluster-partial 13 origami (revisionary work rows at document level, no per-source B); none 1 (EXT-SRC-019).
- B gaps flagged, not backfilled in this phase: EXT-SRC-003, EXT-SRC-006 to 018 per-source, EXT-SRC-019. Backfill queued only where concept leverage is visible and owner asks.

## Sources

| id | source | read | depth | obs | work | A | B | B gap |
|---|---|---|---|---|---|---|---|---|
| EXT-SRC-001 | Winskel, G. "On Probabilistic Distributed Strategies." ICTAC 2015, 20 pp. | read_in_full | full | 37 | 8 | yes | yes - EXT-OBS-025 revisionary, EXT-WORK-002/004/007 | no |
| EXT-SRC-002 | Berner, R., Gross, T., Kuehn, C., Kurths, J. & Yanchuk, S. "Adaptive dynamical n | read_in_full | full | 50 | 15 | yes | yes - EXT-OBS-252/253, EXT-WORK-048/049 | no |
| EXT-SRC-003 | Macauley, M. & Mortveit, H. S. "Update sequence stability in graph dynamical sys | read_in_full | full | 18 | 7 | yes | partial - EXT-OBS-102 revisionary only | yes - B thin: one revisionary obs, no DC candidate |
| EXT-SRC-004 | Grobelna, I. & Karatkevich, A. "Challenges in Application of Petri Nets in Manuf | read_in_full | full | 20 | 9 | yes | partial - EXT-OBS-114, EXT-WORK-029 DC1 | no |
| EXT-SRC-005 | "Domain theory - 02245 - Program Verification - Fall 2022" (DTU lecture-04 notes | read_in_full | full | 29 | 12 | yes | yes - EXT-OBS-269, EXT-WORK-050 DC1 | no |
| EXT-SRC-006 | Demaine, Demaine et al. "Recent Results in Computational Origami" (survey). | consulted_via_web_full_read_not_claimed | mapped | 14 | 5 | cluster - origami doc, not p | cluster-partial - EXT-WORK-002/008/012 revisionary at doc le | yes - per-source B missing; cluster B only |
| EXT-SRC-007 | Eppstein, D. "Computational Complexities of Folding" (OSME 2024). | consulted_via_web_full_read_not_claimed | mapped | 13 | 5 | cluster - origami doc, not p | cluster-partial - EXT-WORK-002/008/012 revisionary at doc le | yes - per-source B missing; cluster B only |
| EXT-SRC-008 | Akitaya, Cheung & Demaine. "Box Pleating is Hard". | consulted_via_web_full_read_not_claimed | mapped | 13 | 5 | cluster - origami doc, not p | cluster-partial - EXT-WORK-002/008/012 revisionary at doc le | yes - per-source B missing; cluster B only |
| EXT-SRC-009 | Akitaya, Demaine & Ku. "Simple Folding is Really Hard" (JIP 2017). | consulted_via_web_full_read_not_claimed | mapped | 14 | 5 | cluster - origami doc, not p | cluster-partial - EXT-WORK-002/008/012 revisionary at doc le | yes - per-source B missing; cluster B only |
| EXT-SRC-010 | Lang, R. "A Computational Algorithm for Origami Design" (TreeMaker). | consulted_via_web_full_read_not_claimed | mapped | 13 | 6 | cluster - origami doc, not p | cluster-partial - EXT-WORK-002/008/012 revisionary at doc le | yes - per-source B missing; cluster B only |
| EXT-SRC-011 | Lang & Demaine. "Facet Ordering and Crease Assignment in Uniaxial Bases". | consulted_via_web_full_read_not_claimed | mapped | 12 | 6 | cluster - origami doc, not p | cluster-partial - EXT-WORK-002/008/012 revisionary at doc le | yes - per-source B missing; cluster B only |
| EXT-SRC-012 | Demaine, Demaine & Lubiw. Fold-and-cut theorem / problem. | consulted_via_web_full_read_not_claimed | mapped | 12 | 5 | cluster - origami doc, not p | cluster-partial - EXT-WORK-002/008/012 revisionary at doc le | yes - per-source B missing; cluster B only |
| EXT-SRC-013 | Huzita-Hatori axioms (Wikipedia; origami-folding.com essay on the seven operatio | consulted_via_web_full_read_not_claimed | mapped | 16 | 7 | cluster - origami doc, not p | cluster-partial - EXT-WORK-002/008/012 revisionary at doc le | yes - per-source B missing; cluster B only |
| EXT-SRC-014 | Kawasaki's theorem (Wikipedia). | consulted_via_web_full_read_not_claimed | mapped | 14 | 5 | cluster - origami doc, not p | cluster-partial - EXT-WORK-002/008/012 revisionary at doc le | yes - per-source B missing; cluster B only |
| EXT-SRC-015 | Maekawa's theorem (Wikipedia). | consulted_via_web_full_read_not_claimed | mapped | 14 | 5 | cluster - origami doc, not p | cluster-partial - EXT-WORK-002/008/012 revisionary at doc le | yes - per-source B missing; cluster B only |
| EXT-SRC-016 | Tree method / flap-circle argument (origami-folding.com essay "a flap costs a ci | consulted_via_web_full_read_not_claimed | mapped | 13 | 6 | cluster - origami doc, not p | cluster-partial - EXT-WORK-002/008/012 revisionary at doc le | yes - per-source B missing; cluster B only |
| EXT-SRC-017 | Fold-and-cut construction (origami-folding.com essay "one straight cut"). | consulted_via_web_full_read_not_claimed | mapped | 12 | 5 | cluster - origami doc, not p | cluster-partial - EXT-WORK-002/008/012 revisionary at doc le | yes - per-source B missing; cluster B only |
| EXT-SRC-018 | Folding as reflection (atelierfactory.jp essay). | consulted_via_web_full_read_not_claimed | mapped | 12 | 5 | cluster - origami doc, not p | cluster-partial - EXT-WORK-002/008/012 revisionary at doc le | yes - per-source B missing; cluster B only |
| EXT-SRC-019 | Javanmard, Mirrokni & Woodruff. "A Proof of the Symmetric q-Stability Conjecture | abstract_only | abstract | 0 | 0 | no | no | yes - parked by owner decision, no comparison yet |
| EXT-SRC-020 | Aaronson, Scott; Watrous, John. "Closed Timelike Curves Make Quantum and Classic | read_in_full | full | 16 | 3 | yes | yes - EXT-OBS-122, EXT-WORK-033 DC1 | no |
| EXT-SRC-021 | Cleve, Felix M. "The Philosophy of Anaxagoras; An Attempt at Reconstruction." Ki | read_in_full | full | 19 | 4 | yes | yes - EXT-OBS-145/150, EXT-WORK-034 DC1 | no |
| EXT-SRC-022 | Ball, Philip. "Symmetry Breaking from Physics to Biology." Chapter 1, printed pp | read_in_full | full | 32 | 4 | yes | yes - EXT-OBS-184, EXT-WORK-039 DC1 | no |
| EXT-SRC-023 | OhWellMike (attributed). "The Recursive Value of Learning." X post, status 21315 | read_in_full | full | 24 | 2 | yes | yes - EXT-OBS-208, EXT-WORK-041 DC1 | no |

Licence, version actually read, full id lists, and standing notes are in master-source-inventory.csv. Lowest-standing sources: EXT-SRC-023 unverified claim sheet with a demonstrated formula error; EXT-SRC-019 abstract only; origami web essays EXT-SRC-016 to 018. Highest: primary papers read in full EXT-SRC-001, 003, 020.
