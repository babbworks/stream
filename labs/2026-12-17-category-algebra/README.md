# Category algebra lab (2026-12-17) — proposal/lab, nothing adopted

Plain language: can asset/liability/equity/income/expense be derived
from small axes instead of stipulated as a list, without forcing
non-financial boards into accounting costume?

Axes, opt-in per kind at definition (`is`): stock/flow, normal sign
debit/credit, claim held/owed/residual (stock) or in/out (flow).
Five categories fall out as the five legal triples. Flipped sign with
same claim = contra category (contra-asset etc.), named not hidden.
Other triples refuse. Operating/non-operating stays profile
refinement: undeclared operating refuses pair-code derivation.

Theorem vs table, honestly split:
- DERIVED: pair classification from axes. 7 workbook categories give
  28 unordered pairs = 14 exchange + 4 closing + 4 barter/netting +
  6 reclassification, counted by algebra, matches crosswalk.
- TABLE: the 4-bit code assignment (bit order stipulated). All 28
  crosswalk rows reproduce: 14 exchange codes, closing codeless,
  flow-flow 1110. Code is computed from endpoints, never stored.
- Equation A = L + E + I - X checked at seal over categorized kinds;
  uncategorized balance reported separately, never absorbed.
- Uncategorized kind: conservation only (samples count test).
  Counting needs kind + book, never a board.
- Profile mode enforced (seal refuses) / reported (warning) /
  absent (no category law). Illegal axes refuse in every mode.
- Closing: flow balances disposition into equity, pair class
  closing, codeless. Sign anomaly (negative cash) named warning,
  not refusal: overdrafts are real.
- Book birth: first leg creates (boundary, kind) key in fold.

Results: 12 tests OK, 6/6 mutants killed
(equation sign, closing class, flow-flow, unbalanced, contra, seal).

Gaps: not wired into kernel v2 apply/grants; balance convention
debit-positive assumed (crosswalk undecided); contra equation
treatment untested against real chart; multi-leg compound pair
inference absent; category axes in Register signature census owed;
tax/period policy profile, untouched. Adoption gated AUD + owner.
