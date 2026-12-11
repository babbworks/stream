"""Compare relation-grounded one-owner and partnership traces, in memory only."""
import argparse
import csv
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "kernel/v0.1c/cli"))
import stream  # noqa: E402
import seed  # noqa: E402


def start(roots):
    args = argparse.Namespace(log="focus-study", root=",".join(roots), clock="ntp", time_unit="1s",
                              tz="UTC", time=None, policy_document=None)
    prepared = stream.prepare_genesis(args)
    return prepared["data"], prepared["policy"]


def append(data, policy, fact):
    items, _, _ = stream.w.read_log(data)
    suffix = stream.w.encode([{"control": "segment", "prev": items[-1]["chain"]},
                              {"entry": [fact]}, {"control": "seal"}])
    updated = data + suffix
    status, verdicts = stream.replay_log(updated, policy)
    if status["status"] != "complete":
        raise AssertionError(f"kernel replay unavailable: {status}")
    entry = stream.w.read_log(updated)[1][-1]
    verdict = verdicts[entry["pos"]]
    return updated, entry["pos"], verdict, stream.w.read_log(updated)[2]


def ordinary_is(rec, text):
    return {"c": 2, "phase": "instant", "est": False, "roles": "sokm",
            "carry": {"s": {"new": True, "kind": 5}, "o": {"new": True, "kind": 5},
                      "k": {"reg": 2}, "m": {"str": text}},
            "extras": {"rec": rec}}


def add(rows, setup, relation, case, operation, fact, data, policy, expected, scope):
    before = hashlib.sha256(data).hexdigest()
    data, pos, verdict, register = append(data, policy, fact)
    if verdict.accepted != expected[0] or verdict.code != expected[1]:
        raise AssertionError(f"{setup}/{relation}/{case}/{operation} expected {expected}, got "
                             f"({verdict.accepted}, {verdict.code}: {verdict.reason})")
    rows.append({"probe_id": f"RP-{'SO' if setup == 'sole-owner' else 'P2'}-{len(rows)+1:02}", "setup": setup, "relation": relation,
                 "case": case, "operation": operation, "position": pos, "cell": fact["c"],
                 "phase": fact["phase"], "recorder_ref": json.dumps(fact.get("extras", {}).get("rec"), sort_keys=True),
                 "accepted": str(verdict.accepted).lower(), "refusal_code": verdict.code,
                 "reason": verdict.reason, "expected": f"{expected[0]} / {expected[1]}",
                 "pre_entry_log_sha256": before, "result_scope": scope})
    return data, register


def run_setup(setup, roots):
    rows=[]
    data,policy=start(roots)
    reg=stream.w.read_log(data)[2]
    root_a=reg.index("1.0.rec")
    root_b=reg.index("1.1.s") if len(roots)>1 else root_a
    log=reg.index("1.0.s")
    setup_rows=[]
    def step(rel,case,op,fact,expected,scope):
        nonlocal data,reg
        data,reg=add(rows,setup,rel,case,op,fact,data,policy,expected,scope)

    # IS: a simple typed text assertion; near-neighbour is an actor without log-write authority.
    step("is","owned-assertion","owner records one assertion",ordinary_is({"reg":root_b},f"{setup} assertion"),(True,0),"owned subject and root recorder; one is shape")
    no_write=ordinary_is({"new":True,"kind":0},"unpermitted assertion")
    step("is","writer-without-log-right","new non-root recorder attempts same assertion",no_write,(False,709),"same is shape; only recorder authority changes")

    # IN: roots as members of one created boundary; then resource single-place rule.
    member={"c":0,"phase":"instant","est":False,"roles":"so",
            "carry":{"s":{"reg":root_a},"o":{"new":True,"kind":1}},"extras":{"rec":{"reg":root_a}}}
    step("in","first-member","root creates a boundary and is its first member",member,(True,0),"membership; actor owns subject and creates boundary")
    if len(roots)>1:
        current=stream.w.read_log(data)[2]
        boundary=current.index("2.0.o")
        member2={"c":0,"phase":"instant","est":False,"roles":"so",
                 "carry":{"s":{"reg":root_b},"o":{"reg":boundary}},"extras":{"rec":{"reg":root_b}}}
        step("in","partner-member","second root joins that boundary",member2,(True,0),"partnership membership; no grant needed for a root")
    resource1={"c":32,"phase":"instant","est":False,"roles":"so",
               "carry":{"s":{"new":True,"kind":7},"o":{"new":True,"kind":1}},"extras":{"rec":{"reg":root_a}}}
    step("in","resource-first-place","resource enters its first boundary",resource1,(True,0),"resource-class subject in one boundary")
    current=stream.w.read_log(data)[2]
    resource=current.index(f"{rows[-1]['position']}.0.s")
    resource2={"c":32,"phase":"instant","est":False,"roles":"so",
               "carry":{"s":{"reg":resource},"o":{"new":True,"kind":1}},"extras":{"rec":{"reg":root_a}}}
    step("in","resource-second-place","same resource enters a different boundary",resource2,(False,702),"only destination changes; resource already has another place")

    # MAY: root grants record authority over the log; delegate uses it; delegate cannot re-grant without grant action.
    grant={"c":12,"phase":"instant","est":False,"roles":"sok",
           "carry":{"s":{"new":True,"kind":0},"o":{"reg":log},"k":["record"]},"extras":{"rec":{"reg":root_a}}}
    step("may","grant-log-writer","root grants record on log to a new principal",grant,(True,0),"root-authorized grant; target is the log")
    current=stream.w.read_log(data)[2]
    delegate=current.index(f"{rows[-1]['position']}.0.s")
    step("is","delegated-record","delegate uses granted log-write permission",ordinary_is({"reg":delegate},"delegate assertion"),(True,0),"directly tests the may grant's effect on recording")
    subgrant={"c":12,"phase":"instant","est":False,"roles":"sok",
              "carry":{"s":{"new":True,"kind":0},"o":{"reg":log},"k":["record"]},"extras":{"rec":{"reg":delegate}}}
    step("may","regrant-without-grant-action","delegate tries to grant record onward",subgrant,(False,707),"same target and action; parent grant lacks grant action")

    # TO: seed an outside issuer, establish a funded book, spend it, then overdraw by one step.
    intake={"c":6,"phase":"instant","est":False,"roles":"sokm",
            "carry":{"s":{"new":True,"kind":11},"o":{"new":True,"kind":4},"k":{"new":True,"kind":6},"m":{"steps":50000}},
            "extras":{"rec":{"reg":root_a},"step":2}}
    step("to","seed-funds","root posts 500.00 from outside into a new book",intake,(True,0),"positive quantity; outside book is issuer; step=0.01")
    current=stream.w.read_log(data)[2]
    ops=current.index(f"{rows[-1]['position']}.0.o")
    unit=current.index(f"{rows[-1]['position']}.0.k")
    other_root=root_b
    target_cell=14 if other_root!=root_a else 6
    pay={"c":target_cell,"phase":"instant","est":False,"roles":"sokm",
         "carry":{"s":{"reg":ops},"o":{"new":True,"kind":4},"k":{"reg":unit},"m":{"steps":50000}},
         "extras":{"rec":{"reg":other_root}}}
    pay_operation = "second root posts the first root's funded balance" if len(roots)>1 else "sole root posts the funded balance"
    step("to","partner-posts-funded-balance",pay_operation,pay,(True,0),"partnership second root acts over first root's book; solo uses sole root")
    overdraw={"c":target_cell,"phase":"instant","est":False,"roles":"sokm",
              "carry":{"s":{"reg":ops},"o":{"new":True,"kind":4},"k":{"reg":unit},"m":{"steps":1}},
              "extras":{"rec":{"reg":other_root}}}
    overdraw_operation = "second root attempts one more 0.01" if len(roots)>1 else "sole root attempts one more 0.01"
    step("to","one-step-overdraw",overdraw_operation,overdraw,(False,703),"only amount exceeds available balance after full posting")
    return rows


def main():
    rows=[]
    rows.extend(run_setup("sole-owner",["owner"]))
    rows.extend(run_setup("partnership-two-roots",["owner","partner"]))
    path=OUT/"relation_scenario_probes.csv"
    with path.open("w",newline="",encoding="utf-8") as file:
        writer=csv.DictWriter(file,fieldnames=list(rows[0]),lineterminator="\n")
        writer.writeheader();writer.writerows(rows)
    for row in rows:
        print(f"{row['probe_id']} {row['setup']} {row['relation']}/{row['operation']}: {row['accepted']} code={row['refusal_code']}")


if __name__=="__main__":
    main()
