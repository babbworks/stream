# Handoff for the wire-pricing lane (facts, parameters, divergences, file references)

Facts for the driver to route. These are facts, not instructions; registration is not adoption and nothing here is adopted.

## Facts about F on the v0.1c wire

- F is `[src present]` (d-040; v0.1c 13.2 line `F = [src present]`). The stored bit repeats it.
- A header is two bytes (v0.1c 2.5): byte 1 = a lead 0 and seven bits of c (F S M O R D), byte 2 = phase 2, estimate 1, role presence 4, a reserved bit that must be 0 (122). With F: 14 bits in use. Without F: 13. Both are two bytes, so F costs no byte; its price in bytes is 0 (v0.1c section 5).
- `src` is an extra (X flag): a register reference. It is the only wire-visible mark of "reported". Extras come last in a fact, after the header and carried values.

## Parameters for pricing

- Pricing an entry with F dropped changes no header size in the byte-aligned format. A saving needs a compact profile (d-024 option b, 6 stored bits) and is then a profile question, not an F question.
- A reader that has no F bit and no board path learns an entry's stratum only after decoding extras.
- Counts for weighting: 15,532 F-against-src comparisons over the judged entries of this lab's three sets (139 vectors, 8,129 probes, 7,264 corpora); 3,233 stratum-frame checks (continuations).

## Divergences from v0.1c (variants b and c)

- 10 entries of 15,756 surveyed (160 vector, 8,129 probe, 7,467 corpus; 1 vector, 9 corpus, 0 probe): stored F disagrees with src. v0.1c refuses them (nine 701, one 500); b and c accept. See README section 1 and FND-115.
- Measured consequence: a reported grant that loses its src becomes live enacted authority.

## Not evidence

- The board stratum is a lab stand-in field (`board_stratum`); no board-path layout or byte cost is implied. No beta-two layout is used or invented.
- A flip of the F bit in an unsealed tail was not measured.

## File references (in this lab)

- `files/experiments/fbit-variants/fbit_classify.py` (verdict counts per variant), `fbit_attacks.py` (attack cases), `survey_f.py` (F against src and cited item), `fbit-monotonicity-results.json` (all numbers), `legal_core.py` (`F_VARIANT` switch).
- Wire text: `spec/versions/v0.1c.md` sections 2.4, 2.5, 5, 13.2; design note `design/kernel-explorations/notes/f1f2-fbit-test-design.md`.
