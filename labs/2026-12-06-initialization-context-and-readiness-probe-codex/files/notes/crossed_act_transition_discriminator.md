# When crossed product forms earn a transition difference

## Question and status

A-080 showed that eight product/cross labels cannot be represented as eight result values in the four-element carrier `Q=U×U`. Can an explicit transition interpretation preserve eight act distinctions, and which involutions make direction observably change every base product? This is a candidate discriminator under A-080's finite model, not a selected reading of the seed terms.

## Added transition interpretation

Use the same 30 cases from `product_lift_enumerator.py`: `U={0,1}`, `M=0`, `X_U` swaps the two values, `C` is any idempotent map, `P(a,d)=(a,d)`, and `X_Q` is any of the ten involutions on `Q`. For each base product `q`, compare:

```text
positive transition: (before=q, after=q)
crossed transition:  (before=q, after=X_Q(q))
```

This interprets the un-crossed form as a zero-change transition and the crossed form as applying X_Q. That interpretation is an explicit added premise; source texts do not state this as the meaning of the eight act forms. The transition identity is the `(before, after)` pair, with no extra operator or occurrence tag.

## Exact conditions and result

The four base products are pairwise distinct only when `C(M) != M`; for the fixed `M=0` and the three idempotent maps, this means `C` is constant 1. `M` and `X_U(M)` are distinct by the chosen operand swap, so all four pairs then fill Q.

For each q, the positive and crossed transition pairs differ exactly when `X_Q(q) != q`. Therefore the direction distinction earns an observable transition consequence for all four base forms iff X_Q is fixed-point-free. Among ten involutions on a four-element set, exactly three are fixed-point-free (the three double transpositions). In the exhaustive 30-case product/call/lift search:

| Distinct transition pairs among the eight labeled forms | Model count |
|---:|---:|
| 2 | 4 |
| 3 | 8 |
| 4 | 9 |
| 6 | 6 |
| 8 | 3 |

Exactly three cases produce eight unique transition pairs: C(M)=1 and X_Q is one of the three fixed-point-free involutions. The identity lift yields no cross effect. A single transposition fixes two Q states, so positive and crossed transitions coincide for those inputs. A swap lift `(a,d)↦(d,a)` also fixes `00` and `11`; it fails to earn the direction difference on those products. Component-wise complement and either one-coordinate complement are fixed-point-free examples, though their meanings are different and remain unselected.

## Interpretation boundary

This result makes two tests distinct:

1. **Act identity:** adding an operator tag or occurrence identity can retain labels even when the before/after state is unchanged.
2. **Direction consequence:** without relying on such a tag, each paired case must produce a different state transition. Under this candidate interpretation that requires fixed-point-free X_Q and four distinct base products.

The result is conditional on treating positive as identity and crossed as X_Q. If the source intends acts as claims, permissions, exchanges, or other transition operators, the `before/after` mapping and its consequence oracle must be replaced. No owner decision follows from selecting the small model or lift class.

## Reproducible evidence

- Generator: [`product_lift_enumerator.py`](../experiments/context_probe/product_lift_enumerator.py)
- Per-case transition rows: [`product_lift_transition_cases.csv`](../experiments/context_probe/product_lift_transition_cases.csv)
- Count summary: [`product_lift_transition_summary.csv`](../experiments/context_probe/product_lift_transition_summary.csv)
- Result-capacity analysis: [`product_cross_lift_capacity.md`](product_cross_lift_capacity.md)

The script enumerated all 30 cases directly. CSV parsing checked complete row widths, unique cases, output count ≤ 8, and the distribution total of 30. No tests were run.

## Decision and limits

Preserve this as a bit-earning discriminator for one explicit transition interpretation. Keep the Stage B gate partial; the carrier, product typing, lift, positive/crossed semantics, and relation labels remain unselected. No runtime or canonical design was changed.
