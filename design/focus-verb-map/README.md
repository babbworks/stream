# Focus and position compatibility study

This is an exploratory, source-backed map for the Reader focus-first entry
study. The CSV files are the source of truth; `focus-verb-map.xlsx` is generated
from them with `mach sheets build design/focus-verb-map`.

`focus_relations.csv` records the current nine-family × four-relation starting
judgments. `positions.csv` indexes all 128 positions and the current mnemonic
verb/stem labels. `focus_positions.csv` is the full 9 × 128 = 1,152 candidate
join with position-level F/S/M/O/D and phase caveats. `questions.csv` records
open questions specific to the map. `seed_kind_probes.csv` records nine
replayed, in-memory candidate-kind assertions; `relation_scenario_probes.csv`
records accepted and near-neighbor-refused relation traces for sole-owner and
two-root setups. Probe scripts never change a fixture or persistent log.

Fit codes are hypotheses for interface discoverability: D = direct structural
candidate, C = needs a complementary operand or explicit type/profile, H = an
open semantic hypothesis, N = no generic fit established. None is a kernel
compatibility verdict. In particular, the 128 names are not per-verb argument
signatures, and an accepted sample is not a universal rule.

The position and pair tables can be regenerated from the v0.1c2 A1 label source
and this study's explicit nine-family relation judgments with:

```sh
python3 design/focus-verb-map/build_focus_matrix.py
python3 design/focus-verb-map/run_seed_kind_probe.py
python3 design/focus-verb-map/run_relation_probes.py
python3 design/focus-verb-map/run_deep_relation_probes.py
mach sheets build design/focus-verb-map
```

The matrix is a research aid, not a normative spec artifact or a replacement
for the STREAM test-results and organization-unfolding workbooks.
