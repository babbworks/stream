# Capacity of crossed acts under an ordered two-by-two product

## Question and scope

If the four candidate relation forms are represented as ordered pairs in `Q = U × U`, where `U = {0,1}`, can applying a product-level involution produce eight distinct **result values** for the four forms and their crossed forms? This follows A-079's type audit with a complete enumeration of all involutions on Q. It distinguishes an act/result from an operation-occurrence identity.

## Conditional model

Fix `M=0`, `X_U(0)=1`, `X_U(1)=0`, and let `C:U→U` be any total idempotent map. There are exactly three such C maps: identity, constant 0, constant 1. Let `P(a,d)=(a,d)` be the actual ordered Cartesian product. The four base terms are `P(M,M)`, `P(M,X_U(M))`, `P(C(M),M)`, and `P(C(M),X_U(M))`. Define a product-level cross `X_Q:Q→Q` that is any involution. Q has four elements and exactly ten involutions (identity, six single transpositions, three disjoint transposition pairs). The generator enumerates all `3 × 10 = 30` call/lift combinations.

The lift search imposes only the involution law on X_Q; it does not require X_Q to be induced by X_U, commute with projections, preserve a role, or represent a particular meaning of “cross.” This makes the result a statement over a broad explicitly defined class of product-level actions, not a selection of intended lifts.

## Result

Across all 30 cases, the four base terms yield either two or four distinct pairs. Applying an involution preserves the number of distinct crossed results, and those results remain elements of Q. The union of base and crossed result values has at most four distinct values in every case; none has eight. The generated distribution is:

| Distinct base pairs | Distinct results across eight labeled forms | Model count |
|---:|---:|---:|
| 2 | 2 | 8 |
| 2 | 3 | 8 |
| 2 | 4 | 4 |
| 4 | 4 | 10 |

The four-base-pair cases occur when `C(M)=1`, so assertion and direction representatives each span both values and P reaches all of Q. In all ten involution cases, crossing can only permute Q; it cannot increase the result carrier's four-value capacity. When `C(M)=M=0`, the two assertion representatives collapse, leaving two base pairs.

This cardinality limit does **not** say eight acts cannot be distinguished. It says eight act labels cannot inject into four pair-valued results under this model. To preserve act distinction, a model needs additional information such as an operation/transition tag, occurrence identity, a larger act/result sort, or another explicitly defined structure. Which structure is intended remains open.

## Artifacts and validation

- Generator: [`product_lift_enumerator.py`](../experiments/context_probe/product_lift_enumerator.py)
- All cases: [`product_lift_cases.csv`](../experiments/context_probe/product_lift_cases.csv)
- Summary: [`product_lift_summary.csv`](../experiments/context_probe/product_lift_summary.csv)
- Prior type contract: [`typed_seed_signature_audit.md`](typed_seed_signature_audit.md)

The generator was run as a finite analysis. CSV parsing confirmed 30 cases, 10 distinct X_Q involutions, consistent widths, and output counts no greater than four. The structural bound also follows directly from `|Q|=|U×U|=4` and `X_Q(Q)⊆Q`; enumeration provides the distribution by call and involution. No test suite was run.

## Decision and limits

Add this as conditional Stage B evidence and keep the gate open. Do not infer that relation acts are merely result pairs or select a cross lift. The result assumes two-value operands and an ordered Cartesian product; larger operand carriers, a distinct act sort, transition records, or non-product combine contracts change the state space and require separate contracts. No owner or canonical design decision is made.
