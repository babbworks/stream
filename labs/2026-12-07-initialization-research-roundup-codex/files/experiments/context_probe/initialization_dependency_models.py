#!/usr/bin/env python3
"""Check conditional dependency graphs for Stream first-log candidates.

The graphs are explicit research assumptions, not canonical initialization rules.
A cycle means the stated candidate prerequisites cannot be topologically ordered.
"""
from __future__ import annotations

import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT=Path(__file__).resolve().parent

MODELS=[
("KIND_REGISTER_SELF_BOOTSTRAP","First IS must already use a Register kind-sort, while that IS is the only source of the kind-sort","Conditional self-typing cycle; requires seed-native sort, special bootstrap typing, or another prior constructor","analytic conditional"),
("GENESIS_REQUIRES_FUTURE_UNIT","Genesis carries a balance whose Unit is defined only by the later first-IS sequence","Conditional Genesis/first-IS cycle; ordinary log order and typed Genesis balance cannot both hold under this dependency","analytic conditional"),
("SEED_UNIT_GENESIS_BALANCE","Seed activation supplies Unit identity and sort; Genesis installs the initial balance in a root book using that Unit","Acyclic candidate path; requires seed Unit, account/book, authority adapter, and Genesis balance contract","analytic alternative"),
("SEED_NATIVE_BALANCE_HANDOFF","Seed activation establishes typed Unit, book, and initial balance; Genesis commits a reference/continuity handoff","Acyclic candidate path; requires a seed-native state and canonical handoff into the log fold","analytic alternative"),
("POST_IS_BOUNDARY_ISSUANCE","Genesis is empty of quantity; IS definitions establish the Unit; an explicitly authorized source event initializes balance before ordinary TO","Acyclic candidate path if source/issuance operation and boundary law are added","analytic alternative"),
("INTERNAL_TO_MINTS_FROM_ZERO","First ordinary internal TO is expected to create nonzero total quantity from an all-zero Books state","Rejected by the proposed per-unit conservation equation; this is arithmetic inconsistency, not a graph cycle","contradicted under Plan12 TO rule"),
]

EDGE_ROWS=[]
def edge(model,src,dst,reason,status): EDGE_ROWS.append((model,src,dst,reason,status))

edge('KIND_REGISTER_SELF_BOOTSTRAP','is_kind_kind','active_kind_sort','The first IS is stipulated as the only event that establishes the active kind-sort','candidate assumption')
edge('KIND_REGISTER_SELF_BOOTSTRAP','active_kind_sort','is_kind_kind','The first IS kind operand is stipulated to require an already-active Register kind-sort','candidate assumption')

edge('GENESIS_REQUIRES_FUTURE_UNIT','genesis','is_kind_kind','Genesis must be the first working-log entry; first IS follows Genesis','Plan 12 proposed sequence')
edge('GENESIS_REQUIRES_FUTURE_UNIT','is_kind_kind','is_kind_cross','Owner direction 006 candidate sequence puts kind-kind before kind-cross','archived owner direction; not adoption')
edge('GENESIS_REQUIRES_FUTURE_UNIT','is_kind_cross','unit_ref','Candidate interpretation requires the later cross definition to establish the Unit used by Genesis','candidate assumption')
edge('GENESIS_REQUIRES_FUTURE_UNIT','unit_ref','genesis','Genesis balance is stipulated to require an already-active typed Unit','candidate assumption')

edge('SEED_UNIT_GENESIS_BALANCE','seed_activation','unit_ref','Seed/profile stipulates a primitive Unit identity and sort','analytic alternative')
edge('SEED_UNIT_GENESIS_BALANCE','seed_activation','root_book','Seed/profile supplies or defines the root-book constructor/type','analytic alternative')
edge('SEED_UNIT_GENESIS_BALANCE','seed_activation','genesis','Segment 0 activates the reader/profile before working-log Genesis','Plan 12 proposed sequence')
edge('SEED_UNIT_GENESIS_BALANCE','unit_ref','genesis','Genesis balance uses the seed-defined typed Unit','candidate assumption')
edge('SEED_UNIT_GENESIS_BALANCE','root_book','genesis','Genesis installs its initial balance in the pretyped root book','candidate assumption')
edge('SEED_UNIT_GENESIS_BALANCE','bootstrap_authority','genesis','Genesis acceptance requires authenticated first-recorder/root policy','Plan 12 proposed; policy open')
edge('SEED_UNIT_GENESIS_BALANCE','genesis','is_kind_kind','First IS occurs after the first Genesis entry','Plan 12 + owner direction candidate')
edge('SEED_UNIT_GENESIS_BALANCE','is_kind_kind','is_kind_cross','Candidate owner-direction sequence','archived owner direction; not adoption')
edge('SEED_UNIT_GENESIS_BALANCE','genesis','initial_balance','Genesis creates the typed opening balance under this candidate constructor','analytic alternative')
edge('SEED_UNIT_GENESIS_BALANCE','initial_balance','ordinary_to','A conserved transfer requires a prior balance at its source','Plan 12 proposed TO semantics')
edge('SEED_UNIT_GENESIS_BALANCE','unit_ref','ordinary_to','TO names an active Unit','Plan 12 proposed signature')
edge('SEED_UNIT_GENESIS_BALANCE','is_kind_cross','ordinary_to','Candidate first-TO order follows the kind definitions','owner/workshop candidate; not adopted')

edge('SEED_NATIVE_BALANCE_HANDOFF','seed_activation','unit_ref','Seed/profile stipulates a primitive Unit identity and sort','analytic alternative')
edge('SEED_NATIVE_BALANCE_HANDOFF','seed_activation','root_book','Seed/profile stipulates typed book/account identity','analytic alternative')
edge('SEED_NATIVE_BALANCE_HANDOFF','unit_ref','seed_balance','Seed-native balance is typed by the primitive Unit','analytic alternative')
edge('SEED_NATIVE_BALANCE_HANDOFF','root_book','seed_balance','Seed-native balance is assigned to a typed book/account','analytic alternative')
edge('SEED_NATIVE_BALANCE_HANDOFF','seed_activation','genesis','Genesis follows Segment 0 activation','Plan 12 proposed sequence')
edge('SEED_NATIVE_BALANCE_HANDOFF','seed_balance','genesis','Genesis commits/references the preexisting seed balance under this candidate handoff','analytic alternative')
edge('SEED_NATIVE_BALANCE_HANDOFF','bootstrap_authority','genesis','Genesis acceptance requires authenticated first-recorder/root policy','Plan 12 proposed; policy open')
edge('SEED_NATIVE_BALANCE_HANDOFF','genesis','is_kind_kind','First IS occurs after Genesis','owner direction candidate')
edge('SEED_NATIVE_BALANCE_HANDOFF','is_kind_kind','is_kind_cross','Candidate owner-direction sequence','archived owner direction; not adoption')
edge('SEED_NATIVE_BALANCE_HANDOFF','seed_balance','ordinary_to','Seed balance is available to the log projection before first ordinary TO','analytic alternative')
edge('SEED_NATIVE_BALANCE_HANDOFF','unit_ref','ordinary_to','TO names an active Unit','Plan 12 proposed signature')

edge('POST_IS_BOUNDARY_ISSUANCE','seed_activation','genesis','Segment 0 precedes first working-log Genesis','Plan 12 proposed sequence')
edge('POST_IS_BOUNDARY_ISSUANCE','bootstrap_authority','genesis','Genesis/root profile establishes the bootstrap authority context','Plan 12 proposed; mapping open')
edge('POST_IS_BOUNDARY_ISSUANCE','genesis','is_kind_kind','First IS follows Genesis','candidate source sequence')
edge('POST_IS_BOUNDARY_ISSUANCE','is_kind_kind','is_kind_cross','Candidate owner-direction sequence','archived owner direction; not adoption')
edge('POST_IS_BOUNDARY_ISSUANCE','is_kind_cross','unit_ref','Selected later definition makes the Unit available','analytic alternative')
edge('POST_IS_BOUNDARY_ISSUANCE','unit_ref','boundary_issue','Issuance/source event names an active Unit','analytic alternative')
edge('POST_IS_BOUNDARY_ISSUANCE','root_book','boundary_issue','Issuance event names an initialized destination account/book','analytic alternative')
edge('POST_IS_BOUNDARY_ISSUANCE','bootstrap_authority','boundary_issue','Issuance/source creation requires explicit authority','analytic alternative')
edge('POST_IS_BOUNDARY_ISSUANCE','genesis','root_book','Root book identity is established by or referenced from Genesis','owner direction candidate; mapping open')
edge('POST_IS_BOUNDARY_ISSUANCE','boundary_issue','initial_balance','Authorized boundary issue creates the first nonzero typed balance','analytic alternative')
edge('POST_IS_BOUNDARY_ISSUANCE','initial_balance','ordinary_to','A conserved transfer requires a prior balance','Plan 12 proposed TO semantics')
edge('POST_IS_BOUNDARY_ISSUANCE','unit_ref','ordinary_to','TO names an active Unit','Plan 12 proposed signature')
edge('POST_IS_BOUNDARY_ISSUANCE','is_kind_cross','ordinary_to','First ordinary TO follows candidate definitions','owner/workshop candidate; not adopted')


def find_cycle(nodes, adjacency):
    color={n:0 for n in nodes}; parent={}
    def visit(v):
        color[v]=1
        for w in adjacency.get(v,()):
            if color.get(w,0)==0:
                parent[w]=v
                cyc=visit(w)
                if cyc: return cyc
            elif color.get(w)==1:
                path=[w]; cur=v
                while cur!=w:
                    path.append(cur); cur=parent[cur]
                path.append(w); path.reverse()
                return path
        color[v]=2
        return None
    for n in nodes:
        if color[n]==0:
            cyc=visit(n)
            if cyc: return cyc
    return None

result_rows=[]
for model,assumption,interpretation,grade in MODELS:
    edges=[r for r in EDGE_ROWS if r[0]==model]
    nodes=sorted({x for row in edges for x in row[1:3]})
    adj=defaultdict(list); indeg={n:0 for n in nodes}
    for _,src,dst,_,_ in edges:
        adj[src].append(dst); indeg[dst]+=1
    q=deque(n for n in nodes if indeg[n]==0); order=[]
    while q:
        n=q.popleft(); order.append(n)
        for nxt in adj[n]:
            indeg[nxt]-=1
            if indeg[nxt]==0:q.append(nxt)
    cycle=find_cycle(nodes,adj)
    if model=='INTERNAL_TO_MINTS_FROM_ZERO':
        status='arithmetic contradiction under conserved internal TO'
        order_text='not applicable'
        cycle_text='none; rejected by zero-sum invariant'
    elif cycle:
        status='cycle under stated assumptions'
        order_text='none'
        cycle_text=' -> '.join(cycle)
    else:
        status='acyclic conditional path'
        order_text=' -> '.join(order)
        cycle_text='none'
    result_rows.append((model,grade,status,order_text,cycle_text,assumption,interpretation))

with (ROOT/'initialization_dependency_models.csv').open('w',newline='') as f:
    w=csv.writer(f,lineterminator='\n'); w.writerow(('model_id','evidence_grade','graph_result','topological_order_if_acyclic','cycle_or_rejection_basis','assumed_dependency','interpretation_and_missing_contract')); w.writerows(result_rows)
with (ROOT/'initialization_dependency_edges.csv').open('w',newline='') as f:
    w=csv.writer(f,lineterminator='\n'); w.writerow(('model_id','predecessor','dependent','edge_rationale','evidence_status')); w.writerows(EDGE_ROWS)
for r in result_rows: print(r[0],'=>',r[2],r[4])
