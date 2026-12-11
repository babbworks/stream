"""Probe reported is, boundary authority, bounded delegation, and transfer lifecycle."""
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
sys.path.insert(0, str(OUT))
from run_relation_probes import start, append  # noqa: E402
import stream  # noqa: E402


def fresh(roots):
    data, policy = start(roots)
    reg = stream.w.read_log(data)[2]
    return data, policy, reg.index("1.0.rec"), reg.index("1.0.s"), (reg.index("1.1.s") if len(roots)>1 else reg.index("1.0.rec"))


def append_probe(rows, setup, family, probe, operation, fact, data, policy, expected, hypothesis):
    status_before = stream.w.read_log(data)
    data, pos, verdict, register = append(data, policy, fact)
    if (verdict.accepted, verdict.code) != expected:
        raise AssertionError(f"{setup}/{family}/{probe}/{operation}: expected {expected}, got "
                             f"({verdict.accepted},{verdict.code}: {verdict.reason})")
    rows.append({"probe_id":f"DP-{'SO' if setup=='sole-owner' else 'P2'}-{family}-{probe:02}",
                 "setup":setup,"family":family,"operation":operation,"position":pos,
                 "cell":fact.get("c","inherited from citation"),"phase":fact.get("phase","inherited from citation"),
                 "verdict":"accepted" if verdict.accepted else "refused",
                 "refusal_code":verdict.code,"reason":verdict.reason,
                 "expected":"accepted" if expected[0] else f"refused {expected[1]}",
                 "trace_contract":hypothesis,"log_item_count_before":len(status_before[0])})
    return data, register, pos


def reported_is(rows, setup, roots):
    data,policy,owner,log,_=fresh(roots)
    good={"c":98,"phase":"instant","est":False,"roles":"sokm",
          "carry":{"s":{"new":True,"kind":7},"o":{"new":True,"kind":5},
                   "k":{"reg":2},"m":{"str":"sensor reading: 41"}},
          "extras":{"rec":{"reg":owner},"src":{"new":True,"kind":0}}}
    data,_,_=append_probe(rows,setup,"IS",1,"reported resource assertion with explicit principal source",good,data,policy,(True,0),"F=1, S=1: src is present; resource class supplies S; owner is the actor")
    missing={**good,"extras":{"rec":{"reg":owner}}}
    append_probe(rows,setup,"IS",2,"same reported assertion with src omitted",missing,data,policy,(False,701),"single change: reported F=1 without required src")


def membership_authority(rows, setup, roots):
    data,policy,owner,log,partner=fresh(roots)
    boundary={"c":0,"phase":"instant","est":False,"roles":"so",
              "carry":{"s":{"reg":owner},"o":{"new":True,"kind":1}},"extras":{"rec":{"reg":owner}}}
    data,reg,_=append_probe(rows,setup,"IN",1,"root creates boundary and joins it",boundary,data,policy,(True,0),"in relation; root owns the member and creates the boundary")
    boundary_reg=reg.index("2.0.o")
    delegate_grant={"c":12,"phase":"instant","est":False,"roles":"sok",
                    "carry":{"s":{"new":True,"kind":0},"o":{"reg":log},"k":["record"]},
                    "extras":{"rec":{"reg":owner}}}
    data,reg,_=append_probe(rows,setup,"IN",2,"root gives delegate log-write permission",delegate_grant,data,policy,(True,0),"separate grant permits delegate to write but not join boundary")
    delegate=reg.index("3.0.s")
    join={"c":0,"phase":"instant","est":False,"roles":"so",
          "carry":{"s":{"reg":delegate},"o":{"reg":boundary_reg}},"extras":{"rec":{"reg":delegate}}}
    data,_,_=append_probe(rows,setup,"IN",3,"delegate joins without authority over boundary",join,data,policy,(False,705),"record permission covers the log only; authority on target boundary is required")
    membership_grant={"c":12,"phase":"instant","est":False,"roles":"sok",
                      "carry":{"s":{"reg":delegate},"o":{"reg":boundary_reg},"k":[0]},
                      "extras":{"rec":{"reg":owner}}}
    data,_,_=append_probe(rows,setup,"IN",4,"root grants the exact membership position over boundary",membership_grant,data,policy,(True,0),"grant action list names the in-cell c=0")
    append_probe(rows,setup,"IN",5,"delegate joins after targeted membership grant",join,data,policy,(True,0),"same join succeeds after granting authority over this boundary")


def bounded_delegation(rows, setup, roots):
    data,policy,owner,log,_=fresh(roots)
    parent={"c":12,"phase":"instant","est":False,"roles":"sok",
            "carry":{"s":{"new":True,"kind":0},"o":{"reg":log},"k":["record",98,"grant"]},
            "extras":{"rec":{"reg":owner},"uses":3}}
    data,reg,_=append_probe(rows,setup,"MAY",1,"root grants record, reported-is and grant with three uses",parent,data,policy,(True,0),"bounded parent grant over log; holder can write and delegate")
    a=reg.index("2.0.s")
    child={"c":12,"phase":"instant","est":False,"roles":"sok",
           "carry":{"s":{"new":True,"kind":0},"o":{"reg":log},"k":["record",98]},
           "extras":{"rec":{"reg":a},"uses":1}}
    data,reg,grant_pos=append_probe(rows,setup,"MAY",2,"delegate A grants B one record use",child,data,policy,(True,0),"child use is carved from A's remaining parent uses")
    b=reg.index("3.0.s")
    observation={"c":98,"phase":"instant","est":False,"roles":"sokm",
                 "carry":{"s":{"new":True,"kind":7},"o":{"new":True,"kind":5},"k":{"reg":2},
                          "m":{"str":"bounded delegate report"}},
                 "extras":{"rec":{"reg":b},"src":{"new":True,"kind":0}},
                 "links":[{"kind":"under","back":1}]}
    data,_,_=append_probe(rows,setup,"MAY",3,"delegate B records a reported is under its one-use grant",observation,data,policy,(True,0),"the cited child grant includes record and reported-is; under selects it and spends one use")
    next_pos=stream.w.read_log(data)[1][-1]["pos"]+1
    observation2={**observation,"carry":{**observation["carry"],"m":{"str":"second delegate report"}},
                  "links":[{"kind":"under","back":next_pos-grant_pos}]}
    data,_,_=append_probe(rows,setup,"MAY",4,"delegate B attempts a second reported is under the exhausted grant",observation2,data,policy,(False,610),"the under link itself requires a live grant; the exhausted child grant is refused before log-write authority is checked")
    too_wide={**child,"extras":{"rec":{"reg":a},"uses":3}}
    append_probe(rows,setup,"MAY",5,"delegate A attempts to allocate three child uses",too_wide,data,policy,(False,707),"requested child uses exceed A's two remaining parent uses")


def transfer_lifecycle(rows, setup, roots):
    data,policy,owner,log,partner=fresh(roots)
    actor=owner if len(roots)==1 else partner
    # Moves cite backward distances within a segment. Keep this complete trace in
    # one segment so each continuation can cite its pending/committed entry.
    fund={"c":6,"phase":"instant","est":False,"roles":"sokm",
          "carry":{"s":{"new":True,"kind":11},"o":{"new":True,"kind":4},"k":{"new":True,"kind":6},"m":{"steps":50000}},
          "extras":{"rec":{"reg":owner},"step":2}}
    ops={"back":1,"fact":0,"role":"o"}; unit={"back":1,"fact":0,"role":"k"}
    same_owner=actor==owner
    # Both GENESIS roots derive O=0 for this root-owned book; the move
    # continuation flips O for a cross-root settlement.
    base=6
    # c uses the O bit implied by the acting root's ownership; M=1 adds 16.
    pending={"c":base+16,"phase":"instant","est":False,"roles":"sokm",
             "carry":{"s":ops,"o":{"new":True,"kind":4},"k":unit,"m":{"steps":20000}},
             "extras":{"rec":{"reg":owner}}}
    sigma=( ["sigma"] if same_owner else ["nu","sigma"] )
    full={"move":sigma,"cites":1,"extras":{"rec":{"reg":actor}}}
    pending2={"c":base+16,"phase":"instant","est":False,"roles":"sokm",
              "carry":{"s":{"back":3,"fact":0,"role":"o"},"o":{"new":True,"kind":4},"k":{"back":3,"fact":0,"role":"k"},"m":{"steps":10000}},
              "extras":{"rec":{"reg":owner}}}
    partial={"move":sigma,"cites":1,"carry":{"m":{"steps":8000}},"extras":{"rec":{"reg":actor}}}
    partial_ok={**partial,"cites":2,"extras":{"rec":{"reg":actor},"adjust":True,"reason":"short delivery"}}
    undo={"move":["mu"],"cites":1,"extras":{"rec":{"reg":actor}}}
    undo_again={**undo,"cites":2}
    cases=[
      ("root funds Ops with 500.00 from outside",fund,(True,0),"outside book is issuer; unit step is 0.01"),
      ("open 200.00 pending transfer",pending,(True,0),"M=1 reserves the amount and does not post it"),
      ("settle pending transfer in full",full,(True,0),"sigma clears pending; partnership settlement also flips O for the other root"),
      ("open 100.00 second pending transfer",pending2,(True,0),"second reservation leaves source funds available for settlement"),
      ("partial settlement without adjust and reason",partial,(False,601),"amount differs from pending amount without both adjust and reason"),
      ("partial settlement with adjust and reason",partial_ok,(True,0),"posts 80.00 and releases whole 100.00 reservation"),
      ("reverse the partial settlement",undo,(True,0),"mu reverses the committed 80.00 posting"),
      ("attempt to reverse the same settlement again",undo_again,(False,602),"cited settlement is already undone"),
    ]
    items=stream.w.read_log(data)[0]
    trace=stream.w.encode([{"control":"segment","prev":items[-1]["chain"]},
                           {"control":"batch","mode":1},
                           *[{"entry":[fact]} for _,fact,_,_ in cases],
                           {"control":"close"},{"control":"seal"}])
    data+=trace
    status,verdicts=stream.replay_log(data,policy)
    if status["status"]!="complete":
        raise AssertionError(f"{setup}/TO trace replay unavailable: {status}")
    entries=stream.w.read_log(data)[1]
    trace_entries=entries[-len(cases):]
    for idx,((operation,fact,expected,hypothesis),entry) in enumerate(zip(cases,trace_entries),1):
        verdict=verdicts[entry["pos"]]
        if (verdict.accepted,verdict.code)!=expected:
            raise AssertionError(f"{setup}/TO/{operation}: expected {expected}, got ({verdict.accepted},{verdict.code}: {verdict.reason})")
        rows.append({"probe_id":f"DP-{'SO' if setup=='sole-owner' else 'P2'}-TO-{idx:02}",
                     "setup":setup,"family":"TO","operation":operation,"position":entry["pos"],
                     "cell":fact.get("c","inherited from citation"),"phase":fact.get("phase","inherited from citation"),
                     "verdict":"accepted" if verdict.accepted else "refused","refusal_code":verdict.code,
                     "reason":verdict.reason,"expected":"accepted" if expected[0] else f"refused {expected[1]}",
                     "trace_contract":hypothesis,"log_item_count_before":len(items)+idx-1})


def main():
    rows=[]
    for setup,roots in (("sole-owner",["owner"]),("partnership-two-roots",["owner","partner"])):
        reported_is(rows,setup,roots)
        membership_authority(rows,setup,roots)
        bounded_delegation(rows,setup,roots)
        transfer_lifecycle(rows,setup,roots)
    with (OUT/"deep_relation_probes.csv").open("w",newline="",encoding="utf-8") as file:
        writer=csv.DictWriter(file,fieldnames=list(rows[0]),lineterminator="\n");writer.writeheader();writer.writerows(rows)
    for row in rows:
        print(f"{row['probe_id']} {row['setup']} {row['family']}/{row['operation']}: {row['verdict']} {row['refusal_code']} {row['reason']}")

if __name__=="__main__":
    main()
