#!/usr/bin/env python3
"""Enumerate all involutive cross lifts on a two-by-two product carrier.

Conditional model: U={0,1}, M=0, X_U swaps 0/1, C is any total
idempotent unary map on U, P is the ordered Cartesian pair into Q=U×U.
X_Q ranges over every involution of Q. This is not a STREAM oracle.
"""
from __future__ import annotations

import csv
from collections import Counter
from itertools import permutations, product
from pathlib import Path

ROOT=Path(__file__).resolve().parent
U=(0,1)
Q=tuple(product(U,U))
Q_INDEX={pair:i for i,pair in enumerate(Q)}
C_TABLES=tuple(t for t in product(U,repeat=2) if all(t[t[x]]==t[x] for x in U))
XQ_TABLES=tuple(p for p in permutations(range(4)) if all(p[p[i]]==i for i in range(4)))
assert len(C_TABLES)==3
assert len(XQ_TABLES)==10

# Four candidate assertion/direction products, in the workbook's order.
form_names=("M_M","M_XM","CM_M","CM_XM")

def main():
    case_rows=[]
    transition_rows=[]
    lift_summary=Counter()
    call_summary=Counter()
    transition_summary=Counter()
    for c in C_TABLES:
        cM=c[0]
        operands=((0,0),(0,1),(cM,0),(cM,1))
        base=tuple(Q_INDEX[pair] for pair in operands)
        for xq in XQ_TABLES:
            crossed=tuple(xq[v] for v in base)
            all_values=base+crossed
            positive_transitions=tuple((v,v) for v in base)
            crossed_transitions=tuple((v,xq[v]) for v in base)
            all_transitions=positive_transitions+crossed_transitions
            transition_count=len(set(all_transitions))
            fixed_points=sum(xq[i]==i for i in range(4))
            distinct_base=len(set(base))
            distinct_crossed=len(set(crossed))
            distinct_all=len(set(all_values))
            overlap=len(set(base)&set(crossed))
            lift_id=','.join(map(str,xq))
            base_ids='|'.join(map(str,base))
            crossed_ids='|'.join(map(str,crossed))
            case_rows.append((
                f"C{''.join(map(str,c))}_XQ{lift_id}", ''.join(map(str,c)), lift_id,
                base_ids, crossed_ids, distinct_base, distinct_crossed, overlap, distinct_all,
            ))
            transition_rows.append((
                f"C{''.join(map(str,c))}_XQ{lift_id}", fixed_points,
                '|'.join(f'{a}>{b}' for a,b in positive_transitions),
                '|'.join(f'{a}>{b}' for a,b in crossed_transitions),
                len(set(positive_transitions)), len(set(crossed_transitions)),
                transition_count, 'yes' if transition_count==8 else 'no',
            ))
            lift_summary[(distinct_base,distinct_all)] += 1
            call_summary[(cM,distinct_base,distinct_all)] += 1
            transition_summary[transition_count] += 1
    with (ROOT/'product_lift_cases.csv').open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(("model_id","C_table_0_1","XQ_output_index_for_00_01_10_11","base_product_state_indices","crossed_product_state_indices","distinct_base_products","distinct_crossed_products","base_cross_overlap","distinct_outputs_across_8_labeled_forms"))
        w.writerows(case_rows)
    with (ROOT/'product_lift_summary.csv').open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(("metric","call_value_at_M","distinct_base_products","distinct_outputs_across_8_labeled_forms","models"))
        for (cM,nbase,nall),count in sorted(call_summary.items()):
            w.writerow(("call_at_M_and_output_cardinality",cM,nbase,nall,count))
    with (ROOT/'product_lift_transition_cases.csv').open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(("model_id","XQ_fixed_points","positive_transitions_before_after_indices","crossed_transitions_before_after_indices","distinct_positive_transitions","distinct_crossed_transitions","distinct_transitions_over_8_labeled_forms","all_8_transition_results_distinct"))
        w.writerows(transition_rows)
    with (ROOT/'product_lift_transition_summary.csv').open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(("distinct_transition_pairs","models"))
        for count,n in sorted(transition_summary.items()):
            w.writerow((count,n))
    print(f"models={len(case_rows)}; idempotent C maps={len(C_TABLES)}; involutions on Q={len(XQ_TABLES)}")
    print("distinct base / total output distributions:", dict(sorted(lift_summary.items())))
    print("max outputs across eight labeled forms:", max(r[-1] for r in case_rows))
    print("models with eight distinct outputs:", sum(r[-1]==8 for r in case_rows))
    print("transition-pair distribution:", dict(sorted(transition_summary.items())))

if __name__=='__main__': main()
