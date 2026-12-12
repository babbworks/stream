#!/usr/bin/env python3
"""Enumerate all two-element algebras for the seed-workbook candidate terms.

This is an analysis of model sensitivity, not a STREAM conformance oracle.
Assumptions: carrier {0,1}; M is either element; X is a total involution;
C is a total idempotent unary operation; P is any total binary operation.
"""
from __future__ import annotations

import csv
from collections import Counter
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parent
VALUES = (0, 1)
UNARY = tuple(product(VALUES, repeat=2))
BINARY = tuple(product(VALUES, repeat=4))


def apply_unary(table: tuple[int, int], value: int) -> int:
    return table[value]


def apply_binary(table: tuple[int, int, int, int], left: int, right: int) -> int:
    return table[2 * left + right]


def evaluate(term, mark_value, cross_table, call_table, combine_table):
    op = term[0]
    if op == "M":
        return mark_value
    if op == "X":
        return apply_unary(cross_table, evaluate(term[1], mark_value, cross_table, call_table, combine_table))
    if op == "C":
        return apply_unary(call_table, evaluate(term[1], mark_value, cross_table, call_table, combine_table))
    if op == "P":
        left = evaluate(term[1], mark_value, cross_table, call_table, combine_table)
        right = evaluate(term[2], mark_value, cross_table, call_table, combine_table)
        return apply_binary(combine_table, left, right)
    raise ValueError(op)


def show(term):
    op = term[0]
    if op == "M":
        return "M"
    if op in ("X", "C"):
        return f"{op}({show(term[1])})"
    return f"P({show(term[1])},{show(term[2])})"


M = ("M",)
def X(t): return ("X", t)
def C(t): return ("C", t)
def P(a, b): return ("P", a, b)

# Same four ordered products and their crossed forms as finite_seed_enumerator.py.
forms = (
    ("r0_into", P(M, M)),
    ("r0_crossed", X(P(M, M))),
    ("r1_out", P(M, X(M))),
    ("r1_crossed", X(P(M, X(M)))),
    ("r2_into", P(C(M), M)),
    ("r2_crossed", X(P(C(M), M))),
    ("r3_out", P(C(M), X(M))),
    ("r3_crossed", X(P(C(M), X(M)))),
)
order_pairs = (
    ("call_after_cross", C(X(M)), "cross_after_call", X(C(M))),
    ("cross_whole_product", X(P(M, M)), "cross_left_operand", P(X(M), M)),
    ("combine_M_XM", P(M, X(M)), "combine_XM_M", P(X(M), M)),
)

crosses = tuple(t for t in UNARY if all(t[t[x]] == x for x in VALUES))
calls = tuple(t for t in UNARY if all(t[t[x]] == t[x] for x in VALUES))
assert len(crosses) == 2
assert len(calls) == 3

model_rows = []
unique_counts = Counter()
separation_counts = Counter()
order_counts = Counter()
model_n = 0
for mark in VALUES:
    for cross in crosses:
        for call in calls:
            for combine in BINARY:
                model_n += 1
                vals = tuple(evaluate(term, mark, cross, call, combine) for _, term in forms)
                unique_counts[len(set(vals))] += 1
                for i in range(len(forms)):
                    for j in range(i + 1, len(forms)):
                        separation_counts[(forms[i][0], forms[j][0])] += vals[i] != vals[j]
                order_results = []
                for left_name, left_term, right_name, right_term in order_pairs:
                    left = evaluate(left_term, mark, cross, call, combine)
                    right = evaluate(right_term, mark, cross, call, combine)
                    order_counts[(left_name, right_name)] += left != right
                    order_results.append("different" if left != right else "equal")
                model_rows.append((
                    f"M{model_n:03d}", mark, "".join(map(str, cross)),
                    "".join(map(str, call)), "".join(map(str, combine)),
                    "|".join(map(str, vals)), len(set(vals)), ";".join(order_results),
                ))
assert model_n == 192

with (ROOT / "finite_model_cases.csv").open("w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(("model_id", "M_value", "X_table_0_1", "C_table_0_1", "P_table_00_01_10_11", "eight_form_outputs_in_declared_order", "distinct_form_outputs", "order_comparisons_in_declared_order"))
    w.writerows(model_rows)

with (ROOT / "finite_model_summary.csv").open("w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(("metric", "left_form_or_operation", "right_form_or_operation", "models_equal", "models_different", "total_models", "interpretation"))
    for count, n in sorted(unique_counts.items()):
        w.writerow(("distinct_output_count", count, "", "", n, model_n, "number of distinct semantic outputs among eight candidate syntax forms"))
    for (left, right), different in separation_counts.items():
        w.writerow(("form_pair_separation", left, right, model_n-different, different, model_n, "whether all allowed two-element models distinguish this pair"))
    for (left, right), different in order_counts.items():
        w.writerow(("operation_order", left, right, model_n-different, different, model_n, "equality/difference varies over allowed models unless one count is zero"))

print(f"models={model_n}; X involutions={len(crosses)}; C idempotents={len(calls)}; P operations={len(BINARY)}")
print("distinct outputs among eight syntax forms:", dict(sorted(unique_counts.items())))
print("form pairs separated in all models:", sum(n == model_n for n in separation_counts.values()), "/", len(separation_counts))
for (left, right), different in order_counts.items():
    print(f"{left} vs {right}: equal in {model_n-different}, different in {different}")
print("full eight-way output separation models:", unique_counts.get(8, 0))
