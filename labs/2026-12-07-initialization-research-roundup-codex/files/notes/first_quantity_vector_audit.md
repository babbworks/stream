# First quantity and first TO: exact vector comparison

## Question

Which candidate initialization paths can provide a prefix-valid typed balance before the first ordinary Plan 12 TO, and what does conservation say about each path?

## Method and source boundary

The companion `experiments/context_probe/first_quantity_vector_audit.py` computes exact rational posting vectors for routes with an explicitly supplied UnitRef and exact account balances. `first_quantity_vector_audit.csv` records pre-TO and post-TO vectors, total and internal-Books changes, type readiness, source grade, and required additions. It separately marks routes where no per-unit vector is defined. This is arithmetic under the stated candidate paths, not evidence that the accounts, unit IDs, source event, or policies are selected.

The route set cross-checks the first-balance models against the owner’s corrected Kind/Unit distinction, the later owner direction 006, and both non-adopted workshop readings. Their source record is `genesis_initial_quantity_contracts.csv`; the seven balance/prefix comparisons are in `first_balance_prefix_models.csv`.

## Calculated results

| Route | Before first ordinary TO | TO and result | Result |
|---|---|---|---|
| Internal TO from zero | `(source=0,target=0)`, total 0 | `source→target, q=1` gives `(-1,+1)`, total 0 | Does not create net quantity. If accounts must be nonnegative, the profile refuses; Plan 12's stated zero-sum equation alone does not impose that rule. A permitted negative source is a credit/liability/source, not a net mint. |
| Workshop 002 root balance | `(root=1,work=0)`, total 1 | `root→work, q=1` gives `(0,1)`, total 1 | Later TO is coherent if Genesis already provides a valid UnitRef and root balance. It does not specify how Genesis carries those fields. |
| Workshop 001 Genesis source | `(genesis-source=1,work=0)`, whole source+target total 1; internal Books total 0 | `genesis-source→work, q=1` gives `(0,1)`, whole total 1; internal Books total becomes 1 | Works as paired transfer only if Genesis is an explicitly typed source account in the conservation domain. If external to Books, the boundary effect and its authority/evidence must be explicit. Unit identity is still unresolved before the first IS unless seeded or deferred-typed. |
| Post-IS boundary issue | After issue: `(root=1,work=0)`, total 1 | `root→work, q=1` gives `(0,1)`, total 1 | First TO is ordinary and balanced. A separate authorized issue must first change internal total from 0 to 1; it is a new constructor/boundary rule, not hidden TO behavior. |
| Seed-native handoff | After Genesis handoff: `(seed-reserve=0,root=1,work=0)`, total 1 | `root→work, q=1` gives `(0,0,1)`, total 1 | Coherent only if the seed-to-Genesis handoff is committed, atomic, and nonduplicating across the accounting boundary. |
| Owner 004 separate sorts | Unit path is `Kind(kind) → Kind(unit) → UnitRef(cross)`; effective prefix and first TO are unspecified | No source-directed TO vector | Separating the sorts clarifies identity but does not produce a prefix-ready UnitRef, initial balance, or transfer. |
| Workshop 001 pending unit | Mark creates amount 1 before first IS names unit `cross`; UnitRef not specified | Per-unit vector undefined | Need stable U0 before Genesis with later name binding, or an explicit pending-unit rule. A later label cannot silently retag an earlier balance. |
| Owner 006 one-unit-of-kind | Possible KindRef(kind) or KindRef(cross); no UnitRef mapping selected | Per-unit vector undefined | Amount 1 alone cannot type a Books balance. The direction's own interpretive note asks the owner to confirm whether this is the intended reading. |

## Type and prefix finding

The arithmetic routes that can execute a first internal TO all assume a UnitRef is valid at that prefix. The source record does not settle this for cross. Owner direction 004 expressly distinguishes Kind from Unit and leaves the genesis unit unresolved; direction 006's proposed one-unit-of-kind interpretation says the first quantity is present at genesis while first IS operations define kind `kind` and `cross`, but marks that reading for confirmation. Workshop 001 says the mark creates amount 1 before the first IS supplies the unit name. Thus the numerical balance and the unit identity have separate prefix obligations.

The post-IS issue path avoids a future-defined-unit reference at Genesis, but only by adding an explicit issuance event after the UnitRef activates. It is acyclic in the dependency graph and numerically coherent for subsequent TO; it is not selected by the sources and requires a new source/authority contract. Seed-native and Genesis-root routes instead require the UnitRef and amount to be valid before the first IS unless a seed/Genesis constructor supplies them.

## Decision

Retain all five typed arithmetic paths as conditional vectors and all three unresolved sort/shape cases as unevaluable. Reject the claim that ordinary internal TO can create a nonzero total from zero. Do not infer a nonnegative-balance refusal from conservation alone; that requires an additional account policy. Do not select the Genesis, seed, or post-IS issue route. Treat TypeRef/UnitRef identity and balance existence as independent blockers until linked by a prefix-effective rule.

## Validation and limits

Ran the generator, which checked five typed TO vectors for total preservation, checked the boundary-source internal Books change 0→1, checked the explicit post-IS source delta, and refused to assign per-unit conservation results to the three untyped/unspecified routes. Parsed the generated CSV row/column shape and recomputed the reported totals from the vectors. No repository tests or reader implementations were run. These calculations do not decide book nonnegativity, source authority, legal Genesis fields, or intended meaning of owner directions.
