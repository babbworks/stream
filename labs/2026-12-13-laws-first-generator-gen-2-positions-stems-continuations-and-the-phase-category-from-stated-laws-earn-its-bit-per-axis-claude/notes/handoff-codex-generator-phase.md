# Handoff for the wire-pricing lane (facts, parameters, divergences, file references)

Facts for the driver to route; not instructions. Registration is not adoption; nothing here is adopted.

## Facts

- The 128 positions, 768 continuations, 8 roots and 16 stems of seed A1 are reproduced by `gen2.py` from four stated laws, with the generator set chosen by search; the axis order is a label (720 orders, identical label-free content). They equal the draft table (coordinates, continuation neighbours, stem partition) for all 128 rows.
- 32 of the 128 positions (M=1 and D=1) can be occupied by no accepted entry: the phase laws admit no such event and the kernel refused both O twins in all 16 such pairs. 320 of the 768 continuations touch one; 448 run between positions that can be acts. A table or wire format that prices all 128 positions or all 768 continuations prices 32 and 320 that no entry can use.
- The phase relation has 8 chain states and 11 admitted coordinate rows of (phase, M, D, reference); 37 of 48 coordinate combinations are illegal on their own. Ten events; 100 ordered event pairs, 30 compose, 70 do not (`phase-composition.csv`).

## Parameters

- Event coordinates cost: phase 2 bits, M 1, D 1, reference (fresh, cites, retire) is the link kind; M=1 with D=1 is never admitted, so M and D together carry 3 usable values, not 4.
- Legal acts per axis, at the act (O twins, v0.1c kernel): earned 20 of 48 comparable O pairs; S earns across two acts (702), not on one act.

## Divergences recorded

- Legal() refused a sample reading of a closed item; alpha 8.3 rule 5 allows it. Corrected, the probe declared breaks go 822 to 774 and 32 undeclared divergences appear (v0.1c refuses 602 where alpha allows). See README Part 2.
- 254 of 442 samples accepted by v0.1c changed effect state; 50 of them were counted as agreement by the verdict-level classification (FND-092, FND-024 seen from the effect side).

## Not evidence

- The laws restate alpha 8 and the v0.1c move byte in checkable form; they are stipulations. No beta-two layout is used or invented. Names (including c117 and c125) were not compared.

## File references (in this lab, `files/experiments/generator-phase/`)

`gen2.py`, `phase_laws.py`, `phase_vs_legal.py`, `earn_o64.py`, `settle_vs_draft.py`, `generator-phase-results.json`, `phase-composition.csv`. Draft table: `design/verb-table/verb-table-draft.csv`. Seed: `kernel/v0.1c2/seed/a1/`.
