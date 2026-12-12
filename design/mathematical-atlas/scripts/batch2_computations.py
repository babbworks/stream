#!/usr/bin/env python3
"""Atlas batch 2: staged computations from batch 1, run honestly.

Stdlib only. Sections:
 1. F/S/O derivation census, both O readings (kernel-verified templates)
 2. Quantity conservation sweep (generated settlements, native kernel)
 3. Refusal reachability: naive 512-cell template sweep + targeted probes
    + native-vector code coverage
 4. Authority reachability: grant chains vs independent model
 5. Contact graph proper: reduced workshop tiers, typed entity concentration
 6. Verb occupancy reconciliation: DIGEST 51/35/42 vs seed labels

Standing: lab/baseline enumeration, not spec. Non-reach in a sweep is
"not reached under this template set", never "unreachable", except where
a code-path argument is stated.
"""
import argparse
import collections
import csv
import importlib.util
import json
import re
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DATA = Path(__file__).resolve().parent.parent / "data"
sys.path.insert(0, str(ROOT / "kernel/v0.1c/cli"))
import stream  # noqa: E402

REL = ["in", "is", "may", "to"]
PHASES = ["instant", "begin", "end", "sample"]


def write_csv(name, rows, fields):
    with open(DATA / name, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def start(roots):
    args = argparse.Namespace(log="atlas", root=",".join(roots), clock="ntp",
                              time_unit="1s", tz="UTC", time=None,
                              policy_document=None)
    p = stream.prepare_genesis(args)
    return p["data"], p["policy"]


def append(data, policy, fact):
    items, _, _ = stream.w.read_log(data)
    upd = data + stream.w.encode(
        [{"control": "segment", "prev": items[-1]["chain"]},
         {"entry": [fact]}, {"control": "seal"}])
    status, kernel = stream.replay_kernel(upd, policy)
    if status["status"] != "complete":
        raise AssertionError(status)
    entry = stream.w.read_log(upd)[1][-1]
    return upd, entry["pos"], kernel.verdicts[entry["pos"]], kernel


def fact(c, roles, carry, rec, phase="instant", extras=None, links=None):
    e = {"rec": rec}
    e.update(extras or {})
    f = {"c": c, "phase": phase, "est": False, "roles": roles,
         "carry": carry, "extras": e}
    if links:
        f["links"] = links
    return f


def reg_index(data, path):
    return stream.w.read_log(data)[2].index(path)


summary = {}

# ---------------------------------------------------------------- 1. F/S/O
# 64 contexts R x F x S x owner(s) x owner(o), actor/rec = owner root.
# Stored O = native spec reading owner(s) != actor. O-flipped twin must
# refuse 500. Alternative effect-location reading counted per relation,
# with `to` reported under three variants (destination / spanning-XOR /
# not-wholly-actor's) because the legs rule is not destination-only.
def fso_census():
    data, policy = start(["owner", "other"])
    owner = reg_index(data, "1.0.rec")
    other = reg_index(data, "1.1.s")
    log = reg_index(data, "1.0.s")
    ident = {}  # (category, owner_is_actor) -> reg
    # birth thing/item/book/boundary/unit owned by owner and by other
    kinds = {"thing": 5, "item": 7, "book": 4, "boundary": 1, "unit": 6}
    for who, rec in ((True, owner), (False, other)):
        for cat, kind in kinds.items():
            c = 34 if cat == "item" else 2  # S=1 for resource-class item
            data, pos, v, _ = append(data, policy, fact(
                c, "sokm",
                {"s": {"new": True, "kind": kind},
                 "o": {"new": True, "kind": 5},
                 "k": {"reg": 2}, "m": {"str": cat}},
                {"reg": rec}))
            assert v.accepted, (cat, who, v)
            ident[(cat, who)] = reg_index(data, f"{pos}.0.s")
    unit = ident[("unit", True)]
    # pre-fund both books from outside so balance does not mask derivation
    for who in (True, False):
     for cat in ("thing", "item", "book"):
        data, pos, v, _ = append(data, policy, fact(
            6, "sokm",
            {"s": {"new": True, "kind": 11}, "o": {"reg": ident[(cat, who)]},
             "k": {"reg": unit}, "m": {"steps": 10000}},
            {"reg": owner}, extras={"step": 2}))
        assert v.accepted, v
    rows = []
    for ri, rel in enumerate(REL):
        for F in (0, 1):
            for S in (0, 1):
                for owns_s in (True, False):
                    for owns_o in (True, False):
                        o_spec = 0 if owns_s else 1
                        c = (F << 6) | (S << 5) | (o_spec << 3) | (ri << 1)
                        scat = "item" if S else "thing"
                        if rel == "in":
                            roles = "so"
                            carry = {"s": {"reg": ident[(scat, owns_s)]},
                                     "o": {"reg": ident[("boundary", owns_o)]}}
                        elif rel == "is":
                            roles = "sokm"
                            carry = {"s": {"reg": ident[(scat, owns_s)]},
                                     "o": {"reg": ident[("thing", owns_o)]},
                                     "k": {"reg": 2}, "m": {"str": "x"}}
                        elif rel == "may":
                            roles = "sok"
                            sreg = (owner if owns_s else other) if S == 0 \
                                else ident[("item", owns_s)]
                            carry = {"s": {"reg": sreg},
                                     "o": {"reg": ident[("boundary", owns_o)]},
                                     "k": ["record"]}
                        else:
                            roles = "sokm"
                            carry = {"s": {"reg": ident[(scat, owns_s)]},
                                     "o": {"reg": ident[("book", owns_o)]},
                                     "k": {"reg": unit}, "m": {"steps": 5}}
                        extras = {"src": {"reg": other}} if F else None
                        _, pos, v, _ = append(data, policy, fact(
                            c, roles, carry, {"reg": owner}, extras=extras))
                        _, _, vt, _ = append(data, policy, fact(
                            c ^ 8, roles, carry, {"reg": owner}, extras=extras))
                        # alternative readings
                        if rel == "in":
                            o_alt = o_spec
                        elif rel == "is":
                            o_alt = 0 if owns_o else 1
                        elif rel == "may":
                            # holder-identity: O=1 iff holder is not actor.
                            # S=1 holder is an item, never the actor.
                            holder_is_actor = (S == 0 and owns_s)
                            o_alt = 0 if holder_is_actor else 1
                        else:
                            o_alt = 0 if owns_o else 1  # destination variant
                        o_span = 1 if owns_s ^ owns_o else 0
                        o_notwholly = 0 if (owns_s and owns_o) else 1
                        rows.append({
                            "relation": rel, "F": F, "S": S,
                            "owner_s_is_actor": int(owns_s),
                            "owner_o_is_actor": int(owns_o),
                            "c_stored": c, "o_spec": o_spec, "o_alt": o_alt,
                            "o_alt_diverges": int(o_alt != o_spec),
                            "o_to_spanning": o_span if rel == "to" else "",
                            "o_to_not_wholly_actors": o_notwholly if rel == "to" else "",
                            "accepted": int(v.accepted), "code": v.code,
                            "o_flip_code": vt.code})
    write_csv("fso-census.csv", rows, list(rows[0]))
    div = {}
    for rel in REL:
        rr = [r for r in rows if r["relation"] == rel]
        div[rel] = sum(r["o_alt_diverges"] for r in rr)
    summary["fso_census"] = {
        "contexts": len(rows),
        "accepted": sum(r["accepted"] for r in rows),
        "o_flip_refused_500": sum(1 for r in rows if r["o_flip_code"] == 500),
        "alt_divergence_of_16_per_relation": div,
        "alt_definition": "in: owner(s); is: owner(o); may: holder identity "
                          "!= actor; to: destination owner(o). To-legs "
                          "variants in CSV columns.",
        "note": "Derivation census only; M/D/phase do not enter derivation. "
                "Root actor bypasses most guards; acceptance is not "
                "authority evidence. may S=1 holder is an item "
                "(derivation-reachable, authority-dead).",
    }


# ------------------------------------------------------- 2. quantity sweep
def quantity_sweep():
    data, policy = start(["owner", "partner"])
    owner = reg_index(data, "1.0.rec")
    partner = reg_index(data, "1.1.s")
    rows = []
    state = {"data": data}

    def invariants(kernel):
        out = {}
        for part in ("auth", "obs"):
            by_unit = collections.Counter()
            for (book, unit), bal in kernel.books[part].items():
                by_unit[unit] += bal
            out[f"sum_{part}"] = dict(by_unit)
        out["reserved_min"] = min(kernel.reserved.values(), default=0)
        out["reserved_total"] = sum(kernel.reserved.values())
        return out

    def step(name, f, expect_accept=True):
        upd, pos, v, kernel = append(state["data"], policy, f)
        inv = invariants(kernel)
        ok = (v.accepted == expect_accept
              and all(x == 0 for x in inv["sum_auth"].values())
              and all(x == 0 for x in inv["sum_obs"].values())
              and inv["reserved_min"] >= 0)
        rows.append({"step": name, "pos": pos, "accepted": int(v.accepted),
                     "code": v.code, "invariant_ok": int(ok),
                     "reserved_total": inv["reserved_total"],
                     "sum_auth": json.dumps(inv["sum_auth"], sort_keys=True),
                     "sum_obs": json.dumps(inv["sum_obs"], sort_keys=True)})
        if v.accepted:
            state["data"] = upd
        return pos, v, kernel

    pos, v, _ = step("fund ops 1000", fact(
        6, "sokm", {"s": {"new": True, "kind": 11},
                    "o": {"new": True, "kind": 4},
                    "k": {"new": True, "kind": 6}, "m": {"steps": 1000}},
        {"reg": owner}, extras={"step": 2}))
    ops = reg_index(state["data"], f"{pos}.0.o")
    unit = reg_index(state["data"], f"{pos}.0.k")
    pos, v, _ = step("fund partner book 500", fact(
        6, "sokm", {"s": {"new": True, "kind": 11},
                    "o": {"new": True, "kind": 4},
                    "k": {"reg": unit}, "m": {"steps": 500}},
        {"reg": owner}))
    pbook = reg_index(state["data"], f"{pos}.0.o")
    # deterministic split transfers ops -> partner book and back
    for i, amt in enumerate([1, 7, 100, 333, 59]):
        step(f"transfer ops->partner {amt}", fact(
            6, "sokm", {"s": {"reg": ops}, "o": {"reg": pbook},
                        "k": {"reg": unit}, "m": {"steps": amt}},
            {"reg": owner}))
    for i, amt in enumerate([50, 50]):
        step(f"transfer partner->ops {amt} (O=1, partner rec)", fact(
            14, "sokm", {"s": {"reg": pbook}, "o": {"reg": ops},
                         "k": {"reg": unit}, "m": {"steps": amt}},
            {"reg": partner}))
    # pending + partial settle with adjust + retire second pending
    ppos, v, _ = step("pending 300", fact(
        22, "sokm", {"s": {"reg": ops}, "o": {"reg": pbook},
                     "k": {"reg": unit}, "m": {"steps": 300}},
        {"reg": owner}))
    ppos2, v, _ = step("pending 200", fact(
        22, "sokm", {"s": {"reg": ops}, "o": {"reg": pbook},
                     "k": {"reg": unit}, "m": {"steps": 200}},
        {"reg": owner}))
    cur = stream.w.read_log(state["data"])[1][-1]["pos"]
    step("partial settle 120 adjust", fact(
        6, "sokm", {"s": {"reg": ops}, "o": {"reg": pbook},
                    "k": {"reg": unit}, "m": {"steps": 120}},
        {"reg": owner}, extras={"adjust": True, "reason": "short delivery"},
        links=[{"kind": "cites", "back": cur + 1 - ppos}]))
    cur = stream.w.read_log(state["data"])[1][-1]["pos"]
    step("retire pending 200", fact(
        22, "sokm", {"s": {"reg": ops}, "o": {"reg": pbook},
                     "k": {"reg": unit}, "m": {"steps": 200}},
        {"reg": owner}, links=[{"kind": "retire", "back": cur + 1 - ppos2}]))
    # reversal of a transfer, overdraw, exact balance, sample, begin/end
    tpos, v, _ = step("transfer 40 to reverse", fact(
        6, "sokm", {"s": {"reg": ops}, "o": {"reg": pbook},
                    "k": {"reg": unit}, "m": {"steps": 40}},
        {"reg": owner}))
    cur = stream.w.read_log(state["data"])[1][-1]["pos"]
    step("reverse 40", fact(
        7, "sokm", {"s": {"reg": ops}, "o": {"reg": pbook},
                    "k": {"reg": unit}, "m": {"steps": 40}},
        {"reg": owner}, links=[{"kind": "cites", "back": cur + 1 - tpos}]))
    step("overdraw ops by huge", fact(
        6, "sokm", {"s": {"reg": ops}, "o": {"reg": pbook},
                    "k": {"reg": unit}, "m": {"steps": 10 ** 9}},
        {"reg": owner}), expect_accept=False)
    step("sample reading no posting", fact(
        6, "sokm", {"s": {"reg": ops}, "o": {"reg": pbook},
                    "k": {"reg": unit}, "m": {"steps": 99999}},
        {"reg": owner}, phase="sample"))
    bpos, v, _ = step("begin transfer", fact(
        6, "sokm", {"s": {"reg": ops}, "o": {"reg": pbook},
                    "k": {"reg": unit}, "m": {"steps": 25}},
        {"reg": owner}, phase="begin"))
    cur = stream.w.read_log(state["data"])[1][-1]["pos"]
    step("end transfer posts", fact(
        6, "sokm", {"s": {"reg": ops}, "o": {"reg": pbook},
                    "k": {"reg": unit}, "m": {"steps": 25}},
        {"reg": owner}, phase="end",
        links=[{"kind": "cites", "back": cur + 1 - bpos}]))
    # reported (F=1) transfer posts to obs, no balance guard
    step("reported obs transfer 99999", fact(
        70, "sokm", {"s": {"reg": ops}, "o": {"reg": pbook},
                     "k": {"reg": unit}, "m": {"steps": 99999}},
        {"reg": owner}, extras={"src": {"reg": partner}}))
    # second unit conservation separate
    pos, v, _ = step("fund second unit 77", fact(
        6, "sokm", {"s": {"new": True, "kind": 11},
                    "o": {"reg": ops},
                    "k": {"new": True, "kind": 6}, "m": {"steps": 77}},
        {"reg": owner}, extras={"step": 0}))
    write_csv("quantity-sweep.csv", rows, list(rows[0]))
    summary["quantity_sweep"] = {
        "steps": len(rows),
        "accepted": sum(r["accepted"] for r in rows),
        "refused": [r["step"] for r in rows if not r["accepted"]],
        "invariant_violations": sum(1 for r in rows if not r["invariant_ok"]),
        "invariants": "per partition/unit sum incl. outside books = 0; "
                      "reserved >= 0. Obs partition has no balance guard.",
    }


# ---------------------------------------------------- 3. refusal reachability
SEMANTIC = {
    102: "form", 200: "form", 203: "state", 210: "state", 211: "state",
    212: "form", 213: "policy", 400: "form", 401: "policy", 403: "form",
    412: "form", 500: "derivation", 501: "form", 600: "state/link",
    601: "state/link", 602: "state/link", 603: "state", 610: "state/link",
    611: "state/link", 701: "form", 702: "state", 703: "state",
    704: "form/state", 705: "authority", 706: "authority",
    707: "authority", 708: "authority", 709: "authority",
    710: "form", 715: "authority",
}


def refusal_sweep():
    data, policy = start(["owner"])
    owner = reg_index(data, "1.0.rec")
    rows = []
    for c in range(128):
        rel = REL[(c >> 1) & 3]
        for phase in PHASES:
            if rel == "in":
                roles, carry = "so", {"s": {"new": True, "kind": 5},
                                      "o": {"new": True, "kind": 1}}
            elif rel == "is":
                roles, carry = "sokm", {"s": {"new": True, "kind": 5},
                                        "o": {"new": True, "kind": 5},
                                        "k": {"reg": 2}, "m": {"str": "x"}}
            elif rel == "may":
                roles, carry = "sokm", {"s": {"new": True, "kind": 0},
                                        "o": {"new": True, "kind": 1},
                                        "k": ["record"], "m": {"steps": 5}}
            else:
                roles, carry = "sokm", {"s": {"new": True, "kind": 4},
                                        "o": {"new": True, "kind": 4},
                                        "k": {"new": True, "kind": 6},
                                        "m": {"steps": 5}}
            _, pos, v, _ = append(data, policy, fact(
                c, roles, carry, {"reg": owner}, phase=phase))
            rows.append({"c": c, "relation": rel, "phase": phase,
                         "accepted": int(v.accepted), "first_code": v.code,
                         "semantic_family": SEMANTIC.get(v.code, "accepted")})
    write_csv("refusal-sweep.csv", rows, list(rows[0]))
    dist = collections.Counter(r["first_code"] for r in rows)
    # native vector coverage
    vec_codes = collections.Counter()
    vec_refused = 0
    for path in sorted((ROOT / "kernel/v0.1c/vectors").glob("*.jsonl")):
        for line in path.read_text().splitlines():
            if not line.strip():
                continue
            vec = json.loads(line)
            exps = vec.get("expect") or []
            if isinstance(exps, dict):
                exps = [exps]
            exps += list((vec.get("verdicts") or {}).values())
            for exp in exps:
                if isinstance(exp, dict) and not exp.get("accept", True):
                    vec_refused += 1
                    vec_codes[exp.get("code")] += 1
    kernel_codes = set(SEMANTIC)
    summary["refusal_sweep"] = {
        "cells": len(rows),
        "naive_template_first_code_distribution": dict(sorted(dist.items())),
        "note": "One fixed template per cell charts pipeline masking, not "
                "reachability: F=1 without src refuses 701 before derivation.",
        "native_vector_refused_verdicts": vec_refused,
        "native_vector_codes_covered": sorted(c for c in vec_codes
                                              if c in kernel_codes),
        "kernel_codes_not_in_vectors": sorted(kernel_codes - set(vec_codes)),
        "semantic_families": dict(collections.Counter(SEMANTIC.values())),
        "wire_shadowed": "710 zero-quantity is a wire refusal before kernel; "
                         "kernel site unreachable through Kernel.run(bytes).",
    }


# --------------------------------------------------- 4. authority reachability
def authority_sweep():
    rows = []

    def scenario(depth, limits, revoke_at, amount):
        """Chain root->h1->...->h_depth over a funded book; probe pull."""
        data, policy = start(["owner"])
        owner = reg_index(data, "1.0.rec")
        log = reg_index(data, "1.0.s")
        data, pos, v, _ = append(data, policy, fact(
            6, "sokm", {"s": {"new": True, "kind": 11},
                        "o": {"new": True, "kind": 4},
                        "k": {"new": True, "kind": 6},
                        "m": {"steps": 100000}},
            {"reg": owner}, extras={"step": 2}))
        book = reg_index(data, f"{pos}.0.o")
        unit = reg_index(data, f"{pos}.0.k")
        holders, grant_pos = [], []
        granter = owner
        for i in range(depth):
            data, pos, v, _ = append(data, policy, fact(
                12, "sokm", {"s": {"new": True, "kind": 0},
                             "o": {"reg": book},
                             "k": ["grant", "pull"],
                             "m": {"steps": limits[i]}},
                {"reg": granter}, extras={"unit": {"reg": unit},
                                          "uses": 10 ** (3 - i)}))
            if not v.accepted:
                return {"depth": depth, "limits": str(limits),
                        "revoke_at": revoke_at, "amount": amount,
                        "stage": f"grant{i+1}", "accepted": 0,
                        "code": v.code, "model_accept": ""}
            holder = reg_index(data, f"{pos}.0.s")
            holders.append(holder)
            grant_pos.append(pos)
            # holder needs record right over log to record at all
            data, pos2, v2, _ = append(data, policy, fact(
                12, "sok", {"s": {"reg": holder}, "o": {"reg": log},
                            "k": ["record"]}, {"reg": owner}))
            assert v2.accepted, v2
            granter = holder
        if revoke_at is not None:
            i = revoke_at
            cur = stream.w.read_log(data)[1][-1]["pos"]
            data, pos, v, _ = append(data, policy, fact(
                13, "sokm", {"s": {"reg": holders[i]}, "o": {"reg": book},
                             "k": ["grant", "pull"],
                             "m": {"steps": limits[i]}},
                {"reg": owner}, extras={"unit": {"reg": unit}},
                links=[{"kind": "cites", "back": cur + 1 - grant_pos[i]}]))
            if not v.accepted:
                return {"depth": depth, "limits": str(limits),
                        "revoke_at": revoke_at, "amount": amount,
                        "stage": "revoke", "accepted": 0, "code": v.code,
                        "model_accept": ""}
        # model: live iff no ancestor revoked; effective limit = min chain
        model = int(revoke_at is None and amount <= min(limits))
        data, pos, v, _ = append(data, policy, fact(
            14, "sokm", {"s": {"reg": book}, "o": {"new": True, "kind": 4},
                         "k": {"reg": unit}, "m": {"steps": amount}},
            {"reg": holders[-1]}))
        return {"depth": depth, "limits": str(limits),
                "revoke_at": revoke_at, "amount": amount, "stage": "pull",
                "accepted": int(v.accepted), "code": v.code,
                "model_accept": model}

    for depth, limits in [(1, [100]), (2, [100, 50]), (3, [100, 50, 25]),
                          (2, [50, 100]), (3, [25, 100, 100])]:
        for revoke_at in [None] + list(range(depth)):
            for amount in [10, 25, 50, 100, 101]:
                rows.append(scenario(depth, limits, revoke_at, amount))
    write_csv("authority-sweep.csv", rows, list(rows[0]))
    pulls = [r for r in rows if r["stage"] == "pull"]
    summary["authority_sweep"] = {
        "scenarios": len(rows),
        "pull_probes": len(pulls),
        "model_agreement": sum(1 for r in pulls
                               if r["accepted"] == r["model_accept"]),
        "grant_stage_refusals": [r for r in rows if r["stage"] != "pull"],
        "model": "live iff no revoked ancestor; effective limit = min "
                 "along chain; over-limit pull reads 705 (exceeds rewritten).",
        "note": "Owner/root-granted child is a new tree root (parent only "
                "when granter neither root nor owner); amend path separate.",
    }


# ---------------------------------------------------------- 5. contact graph
def parse_workshop(path):
    objs = []
    for line in Path(path).read_text(errors="replace").splitlines():
        parts = line.split(" ", 1)
        if len(parts) == 2 and parts[1].startswith("{"):
            try:
                objs.append(json.loads(parts[1]))
            except json.JSONDecodeError:
                pass
    return objs


def contact_metrics(objs):
    cites = [(i + 1, o["cites"]) for i, o in enumerate(objs) if "cites" in o]
    indeg = collections.Counter(t for _, t in cites)
    gaps = sorted(s - t for s, t in cites)
    subjects = collections.Counter(o["s"] for o in objs if "s" in o)
    recorders = collections.Counter(o["rec"] for o in objs if "rec" in o)

    def hhi(counter):
        total = sum(counter.values())
        return sum((n / total) ** 2 for n in counter.values()) if total else 0

    return {
        "entries": len(objs), "cites_edges": len(cites),
        "cite_targets": len(indeg),
        "max_cite_indegree": max(indeg.values(), default=0),
        "cite_gap_median": gaps[len(gaps) // 2] if gaps else None,
        "cite_gap_max": gaps[-1] if gaps else None,
        "distinct_subjects": len(subjects),
        "top_subject": subjects.most_common(1),
        "subject_hhi": round(hhi(subjects), 6),
        "distinct_recorders": len(recorders),
        "recorder_hhi": round(hhi(recorders), 6),
        "top_recorder_share": round(
            recorders.most_common(1)[0][1] / sum(recorders.values()), 4)
        if recorders else None,
    }


def contact_graph():
    tiers = {}
    gen_path = (ROOT / "labs/2026-12-01-mixed-synthetic-stream-workload-codex"
                "/files/experiments/mixed-workload/generate.py")
    sys.path.insert(0, str(ROOT / "reader/python"))
    spec = importlib.util.spec_from_file_location("workshop_gen", gen_path)
    gen = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(gen)
    gen.ROOT = ROOT  # lab copy's parents[2] no longer resolves to repo root
    with tempfile.TemporaryDirectory() as td:
        for jobs in (100, 300):
            out = Path(td) / f"tier{jobs}"
            gen.generate(out, 20261201, jobs)
            tiers[str(jobs)] = contact_metrics(
                parse_workshop(out / "workshop.stream"))
    full = (ROOT / "labs/2026-12-01-mixed-synthetic-stream-workload-codex"
            "/files/experiments/mixed-workload/data/workshop.stream")
    tiers["1200"] = contact_metrics(parse_workshop(full))
    rows = [{"jobs": int(k), **{kk: json.dumps(vv) if isinstance(vv, list)
                                else vv for kk, vv in v.items()}}
            for k, v in tiers.items()]
    write_csv("contact-tiers.csv", rows, list(rows[0]))
    summary["contact_graph"] = {
        "tiers": tiers,
        "finding": "Cites graph is a matching: every target indegree 1 at "
                   "every tier (end cites own begin, queue-out cites own "
                   "queue-in). Hub concentration lives in entity layer: "
                   "outside:credit subject share ~6.15%, recorders "
                   "near-uniform. Tier is regenerated, not filtered.",
    }


# ------------------------------------------------------ 6. verb occupancy
def occupancy():
    digest = {}
    for line in (ROOT / "docs/kernel-model/DIGEST.md").read_text().splitlines():
        m = re.match(r"\| (0x[0-9A-F]{2}) \|", line)
        if not m:
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        base = int(cells[0], 16)
        for i, name in enumerate(cells[2:10]):
            cls = ("open" if name == "·" else
                   "proposed" if name.startswith("*") else "named")
            digest[base + i] = (cls, name.strip("*").split()[0]
                                if name != "·" else "")
    seed = json.loads((ROOT / "kernel/v0.1c2/seed/a1/label_sources.json")
                      .read_text())["verbs"]
    rows = []
    for c in range(128):
        cls, dname = digest[c]
        sname = seed[str(c)]
        rows.append({"position": c, "digest_class": cls,
                     "digest_name": dname, "seed_label": sname or "",
                     "name_agrees": int(bool(sname) and sname == dname)})
    write_csv("verb-occupancy.csv", rows, list(rows[0]))
    cross = collections.Counter(
        (r["digest_class"], bool(r["seed_label"])) for r in rows)
    summary["verb_occupancy"] = {
        "digest_counts": dict(collections.Counter(
            r["digest_class"] for r in rows)),
        "seed_labels_present": sum(1 for r in rows if r["seed_label"]),
        "seed_unlabeled_positions": [r["position"] for r in rows
                                     if not r["seed_label"]],
        "name_agreement_of_named_proposed": sum(
            r["name_agrees"] for r in rows),
        "cross_tab": {f"{k[0]}|seed={k[1]}": v for k, v in cross.items()},
        "correction_to_batch1": "positions.csv position 117 label is the "
                                "placeholder '(unlabeled position)'; batch1 "
                                "verb_labels_present 128 should be 127, "
                                "twin axes 63 both / 1 one labelled.",
        "note": "DIGEST class is name provenance (ZAKO/proposed/open); seed "
                "label presence is not semantic occupancy; per-verb "
                "argument signatures undefined for all 128.",
    }


def main():
    DATA.mkdir(parents=True, exist_ok=True)
    fso_census()
    quantity_sweep()
    refusal_sweep()
    authority_sweep()
    contact_graph()
    occupancy()
    summary["staged_remaining"] = [
        "Refusal targeted stateful probes per code (611/702/706/707/708/715 "
        "forms) beyond naive sweep + vector coverage.",
        "Authority amend path, validity windows with anchors, uses exhaustion "
        "lattice beyond chain-limit-revoke model.",
        "View composition/hiding: parked, undefined.",
        "Trait space Q3: undefined until freeze.",
    ]
    with open(DATA / "summary-batch2.json", "w") as f:
        json.dump(summary, f, indent=2, sort_keys=True)
    print(json.dumps(summary, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
