#!/usr/bin/env python3
"""Atlas batch 3: added tests proposed after batches 1-2.

Stdlib only. Sections:
 1. Targeted stateful refusal probes for 12 uncovered codes
 2. Authority amend / validity / uses-exhaustion probes
 3. Symmetry group and invariance audit of the 128
 4. Entity-layer contact graph (subjects / recorders / books)
 5. Replay independence probe over the 52 native vectors

Standing: lab/baseline enumeration, not spec; nothing adopted.
Refusal non-reach is never claimed from a sweep: each code below is
either reached by a crafted state or reported with a code-path reason.
"""
import argparse
import collections
import copy
import csv
import hashlib
import importlib.util
import itertools
import json
import random
import re
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DATA = Path(__file__).resolve().parent.parent / "data"
sys.path.insert(0, str(ROOT / "kernel/v0.1c/cli"))
sys.path.insert(0, str(ROOT / "kernel/v0.1c/wire"))
sys.path.insert(0, str(ROOT / "kernel/v0.1c/kernel"))
import stream  # noqa: E402
import stream_wire as w  # noqa: E402
import seed  # noqa: E402
from kernel01c import Kernel  # noqa: E402

summary = {}


def write_csv(name, rows, fields=None):
    fields = fields or list(rows[0])
    with open(DATA / name, "w", newline="") as f:
        wr = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        wr.writeheader()
        wr.writerows(rows)


def fact(c, roles, carry, rec, phase="instant", extras=None, links=None):
    e = {"rec": rec}
    e.update(extras or {})
    f = {"c": c, "phase": phase, "est": False, "roles": roles,
         "carry": carry, "extras": e}
    if links:
        f["links"] = links
    return f


class Log:
    """Append-by-full-replay harness (batch 2), with peek and outcomes."""

    def __init__(self, roots=("owner",), policy_document=None):
        args = argparse.Namespace(
            log="atlas", root=",".join(roots), clock="ntp",
            time_unit="1s", tz="UTC", time=None,
            policy_document=policy_document)
        p = stream.prepare_genesis(args)
        self.data, self.policy = p["data"], p["policy"]
        self.owner = self.reg("1.0.rec")
        self.log = self.reg("1.0.s")
        self.kernel = None

    def reg(self, path):
        return stream.w.read_log(self.data)[2].index(path)

    def cur(self):
        return stream.w.read_log(self.data)[1][-1]["pos"]

    def back(self, target):
        return self.cur() + 1 - target

    def add(self, f, advance=True):
        """Return (pos, outcome dict, kernel). Exceptions are outcomes."""
        try:
            items, _, _ = stream.w.read_log(self.data)
            upd = self.data + stream.w.encode(
                [{"control": "segment", "prev": items[-1]["chain"]},
                 {"entry": [f]}, {"control": "seal"}])
            status, kernel = stream.replay_kernel(upd, self.policy)
            if status["status"] != "complete":
                return None, {"outcome": "unavailable",
                              "code": "", "reason": str(status)}, None
            pos = stream.w.read_log(upd)[1][-1]["pos"]
            v = kernel.verdicts[pos]
            if advance:
                self.data = upd
            self.kernel = kernel
            return pos, {"outcome": "accepted" if v.accepted else "refused",
                         "code": v.code, "reason": v.reason}, kernel
        except Exception as e:  # WireError / KeyError are probe outcomes
            return None, {"outcome": f"exception:{type(e).__name__}",
                          "code": getattr(e, "code", ""),
                          "reason": str(e)}, None

    def peek(self, f):
        return self.add(f, advance=False)


def fund(L, amt=100000):
    pos, out, _ = L.add(fact(6, "sokm",
        {"s": {"new": True, "kind": 11}, "o": {"new": True, "kind": 4},
         "k": {"new": True, "kind": 6}, "m": {"steps": amt}},
        {"reg": L.owner}, extras={"step": 2}))
    assert out["outcome"] == "accepted", out
    return L.reg(f"{pos}.0.o"), L.reg(f"{pos}.0.k")


def grant(L, over, actions=("pull",), limit=None, unit=None, uses=None,
          valid=None, holder=None, rec=None, for_=None):
    carry = {"s": {"new": True, "kind": 0} if holder is None
             else {"reg": holder},
             "o": {"reg": over}, "k": list(actions)}
    roles, extras = "sok", {}
    if limit is not None:
        carry["m"] = {"steps": limit}
        roles = "sokm"
        if unit is not None:
            extras["unit"] = {"reg": unit}
    if uses is not None:
        extras["uses"] = uses
    if valid is not None:
        extras["valid"] = valid
    if for_ is not None:
        extras["for"] = {"reg": for_}
    pos, out, _ = L.add(fact(12, roles, carry,
                             {"reg": rec if rec is not None else L.owner},
                             extras=extras or None))
    h = L.reg(f"{pos}.0.s") if holder is None and pos else holder
    return pos, out, h


def record_right(L, holder, uses=None):
    extras = {"uses": uses} if uses is not None else None
    return L.add(fact(12, "sok",
                      {"s": {"reg": holder}, "o": {"reg": L.log},
                       "k": ["record"]}, {"reg": L.owner}, extras=extras))


def pull(L, book, unit, amt, rec, phase="instant", links=None, c=14,
         advance=True, extras=None):
    return L.add(fact(c, "sokm",
                      {"s": {"reg": book}, "o": {"new": True, "kind": 4},
                       "k": {"reg": unit}, "m": {"steps": amt}},
                      {"reg": rec}, phase=phase, links=links,
                      extras=extras), advance=advance)


def anchor(L, t, rec=None, for_=None, advance=True):
    extras = {"for": {"reg": for_}} if for_ is not None else None
    return L.add(fact(34, "skm",
                      {"s": {"reg": L.log}, "k": {"reg": 8},
                       "m": {"int": t}},
                      {"reg": rec if rec is not None else L.owner},
                      extras=extras), advance=advance)


# ------------------------------------------ 1. targeted refusal probes
def refusal_probes():
    rows = []

    def rec(code, probe, out, note=""):
        rows.append({"code": code, "probe": probe,
                     "outcome": out["outcome"], "verdict_code": out["code"],
                     "reason": out["reason"], "note": note})

    # 102 anchor measure not readable; 403 no rec; 501 subject absent
    L = Log()
    rec(102, "anchor m=str", L.peek(fact(34, "skm",
        {"s": {"reg": L.log}, "k": {"reg": 8}, "m": {"str": "x"}},
        {"reg": L.owner}))[1])
    rec(102, "anchor roles=sk (no m)", L.peek(fact(34, "sk",
        {"s": {"reg": L.log}, "k": {"reg": 8}}, {"reg": L.owner}))[1])
    rec(102, "anchor m=int control", L.peek(fact(34, "skm",
        {"s": {"reg": L.log}, "k": {"reg": 8}, "m": {"int": 100}},
        {"reg": L.owner}))[1], "control")
    f = fact(0, "so", {"s": {"new": True, "kind": 5},
                       "o": {"new": True, "kind": 1}}, {"reg": L.owner})
    del f["extras"]["rec"]
    rec(403, "ordinary fact, rec extra deleted", L.peek(f)[1],
        "site _fact; second site _actor is dead (birth precedes lookup)")
    rec(501, "roles=o only", L.peek(fact(0, "o",
        {"o": {"new": True, "kind": 1}}, {"reg": L.owner}))[1])
    rec(501, "roles=km is", L.peek(fact(2, "km",
        {"k": {"reg": 2}, "m": {"str": "x"}}, {"reg": L.owner}))[1])
    rec(501, "F=1 no src masks (701 first)", L.peek(fact(64, "o",
        {"o": {"new": True, "kind": 1}}, {"reg": L.owner}))[1], "masking")

    # 200 / 212 handcrafted genesis (prepare_genesis cannot produce)
    def genesis_data(seed_hex=None, roots=("owner",), preamble=None,
                     second=None):
        policy = {"policy": "stream/0.1c", "values": dict(stream.STARTER)}
        ph = hashlib.sha256(stream.canonical(policy)).hexdigest()
        g = {"c": 0, "phase": "instant", "est": False, "roles": "s",
             "carry": {"s": {"new": True, "kind": 1}},
             "extras": {"rec": {"new": True, "kind": 0},
                        "genesis": {"clock": "ntp", "log": "atlas",
                                    "policy": ph,
                                    "seed": seed_hex or seed.SEED,
                                    "roots": list(roots),
                                    "time-unit": "1s", "tz": "UTC"}}}
        facts = [g] + ([second] if second else [])
        items = [{"control": "preamble", "kernel": preamble or seed.SEED},
                 {"control": "segment", "prev": "00" * 32},
                 {"entry": facts}, {"control": "seal"}]
        return stream.w.encode(items), policy

    def direct(code, probe, data, policy, note=""):
        try:
            vs = Kernel(lambda h: policy["values"]).run(data)
            v = vs[1]
            out = {"outcome": "accepted" if v.accepted else "refused",
                   "code": v.code, "reason": v.reason}
        except Exception as e:
            out = {"outcome": f"exception:{type(e).__name__}",
                   "code": getattr(e, "code", ""), "reason": str(e)}
        st, _ = stream.replay_kernel(data, policy)
        rec(code, probe, out, note + f" replay_kernel={st['status']}")

    d, pol = genesis_data(seed_hex="00" * 32)
    direct(200, "genesis seed wrong, preamble right", d, pol,
           "mismatch code, not wrong-seed code;")
    d, pol = genesis_data(seed_hex="00" * 32, preamble="00" * 32)
    direct(200, "preamble=genesis=wrong (equal)", d, pol,
           "direct Kernel accepts; replay seed gate refuses;")
    d, pol = genesis_data(roots=())
    direct(212, "roots empty", d, pol)
    d, pol = genesis_data(seed_hex="00" * 32, roots=())
    direct(212, "roots empty masks 200", d, pol, "roots check first;")
    bad2 = {"c": 0, "phase": "instant", "est": False, "roles": "so",
            "carry": {"s": {"new": True, "kind": 0}, "o": {"reg": 5}}}
    d, pol = genesis_data(second=bad2)
    direct(212, "second genesis fact o != log", d, pol)

    # 400 pack ref (kernel verdict) vs unknown reg (wire exception)
    L = Log()
    rec(400, "s=pack ref", L.peek(fact(0, "so",
        {"s": {"pack": 0, "item": 0}, "o": {"new": True, "kind": 1}},
        {"reg": L.owner}))[1], "pack ref resolves without reg")
    rec(400, "s=reg 9999", L.peek(fact(0, "so",
        {"s": {"reg": 9999}, "o": {"new": True, "kind": 1}},
        {"reg": L.owner}))[1], "wire exception, no verdict")
    rec(400, "issuer s=pack ref", L.peek(fact(34, "skm",
        {"s": {"pack": 0, "item": 0}, "k": {"reg": 12}, "m": {"int": 1}},
        {"reg": L.owner}))[1], "book-not-known site")

    # 600 / 603 stateful forms
    L = Log()
    rec(600, "undo no cites c=1", L.peek(fact(1, "so",
        {"s": {"new": True, "kind": 5}, "o": {"new": True, "kind": 1}},
        {"reg": L.owner}))[1])
    pos, out, _ = L.add(fact(0, "so",
        {"s": {"new": True, "kind": 5}, "o": {"new": True, "kind": 1}},
        {"reg": L.owner}))
    thing, bound = L.reg(f"{pos}.0.s"), L.reg(f"{pos}.0.o")
    rec(600, "cites genesis", L.peek(fact(0, "so",
        {"s": {"reg": thing}, "o": {"reg": bound}}, {"reg": L.owner},
        links=[{"kind": "cites", "back": L.back(1)}]))[1])
    rpos, out, _ = L.add(fact(0, "so",
        {"s": {"reg": thing}, "o": {"reg": bound}}, {"reg": L.owner},
        phase="end"))
    rec(600, "cites refused entry", L.peek(fact(0, "so",
        {"s": {"reg": thing}, "o": {"reg": bound}}, {"reg": L.owner},
        links=[{"kind": "cites", "back": L.back(rpos)}]))[1],
        "refused entries are not in items")
    rec(600, "retire cites refused", L.peek(fact(0, "so",
        {"s": {"reg": thing}, "o": {"reg": bound}}, {"reg": L.owner},
        links=[{"kind": "retire", "back": L.back(rpos)}]))[1])
    bpos, out, _ = L.add(fact(0, "so",
        {"s": {"reg": thing}, "o": {"reg": bound}}, {"reg": L.owner},
        phase="begin"))
    rec(603, "end cites begin, M flipped c=16", L.peek(fact(16, "so",
        {"s": {"reg": thing}, "o": {"reg": bound}}, {"reg": L.owner},
        phase="end", links=[{"kind": "cites", "back": L.back(bpos)}]))[1])
    epos, out, _ = L.add(fact(0, "so",
        {"s": {"reg": thing}, "o": {"reg": bound}}, {"reg": L.owner},
        phase="end", links=[{"kind": "cites", "back": L.back(bpos)}]))
    rec(603, "second end cites done begin", L.peek(fact(0, "so",
        {"s": {"reg": thing}, "o": {"reg": bound}}, {"reg": L.owner},
        phase="end", links=[{"kind": "cites", "back": L.back(bpos)}]))[1])
    rec(603, "end cites instant establishment", L.peek(fact(0, "so",
        {"s": {"reg": thing}, "o": {"reg": bound}}, {"reg": L.owner},
        phase="end", links=[{"kind": "cites", "back": L.back(pos)}]))[1])

    # 610 evidence-link contracts (representative sub-forms + controls)
    L = Log(roots=("owner", "other"))
    other = L.reg("1.1.s")
    book, unit = fund(L)
    rpos, out, _ = L.add(fact(70, "sokm",
        {"s": {"reg": book}, "o": {"new": True, "kind": 4},
         "k": {"reg": unit}, "m": {"steps": 100}}, {"reg": L.owner},
        extras={"src": {"reg": other}}))
    rbook = L.reg(f"{rpos}.0.o")

    def transfer(amt, links, extras=None, c=6):
        return L.peek(fact(c, "sokm",
            {"s": {"reg": book}, "o": {"reg": rbook},
             "k": {"reg": unit}, "m": {"steps": amt}}, {"reg": L.owner},
            extras=extras, links=links))[1]

    rec(610, "records amount differs, no adjust",
        transfer(90, [{"kind": "records", "back": L.back(rpos)}]))
    rec(610, "records adjust, no reason",
        transfer(90, [{"kind": "records", "back": L.back(rpos)}],
                 extras={"adjust": True}))
    rec(610, "records adjust+reason control",
        transfer(90, [{"kind": "records", "back": L.back(rpos)}],
                 extras={"adjust": True, "reason": "short"}), "control")
    rec(610, "records target F=0",
        transfer(90, [{"kind": "records", "back": L.back(2)}]))
    ipos, out, _ = L.add(fact(22, "sokm",
        {"s": {"reg": book}, "o": {"reg": rbook}, "k": {"reg": unit},
         "m": {"steps": 50}}, {"reg": L.owner}))
    rec(610, "actuates no outcome",
        transfer(50, [{"kind": "actuates", "back": L.back(ipos)}],
                 extras={"src": {"reg": other}}, c=70))
    rec(610, "actuates outcome control",
        transfer(50, [{"kind": "actuates", "back": L.back(ipos)}],
                 extras={"src": {"reg": other}, "outcome": "completed"},
                 c=70), "control")
    rec(610, "anticipates no model/horizon",
        transfer(50, [{"kind": "anticipates", "back": L.back(2)}], c=22))
    rec(610, "anticipates target pending",
        transfer(50, [{"kind": "anticipates", "back": L.back(ipos)}],
                 extras={"model": "m1", "horizon": "30d"}, c=22))
    rec(610, "realises without settle link",
        transfer(50, [{"kind": "realises", "back": L.back(rpos)}]))
    rec(610, "under cites non-may entry",
        transfer(10, [{"kind": "under", "back": L.back(2)}]))
    gpos, out, holder = grant(L, book, limit=100, unit=unit)
    record_right(L, holder)
    tpos, out, _ = L.add(fact(0, "so",
        {"s": {"new": True, "kind": 5}, "o": {"new": True, "kind": 1}},
        {"reg": L.owner}))
    rec(610, "acknowledges not a party", L.peek(fact(0, "so",
        {"s": {"new": True, "kind": 5}, "o": {"new": True, "kind": 1}},
        {"reg": holder},
        links=[{"kind": "acknowledges", "back": L.back(tpos)}]))[1])
    rec(610, "records cites genesis",
        transfer(10, [{"kind": "records", "back": L.back(1)}]))

    # 704 relation precondition sites + dead site + crash shapes
    L = Log()
    book, unit = fund(L)
    rec(704, "posting transfer roles=s only", L.peek(fact(6, "s",
        {"s": {"reg": book}}, {"reg": L.owner}))[1])
    rec(704, "posting roles=so, no k/m", L.peek(fact(6, "so",
        {"s": {"reg": book}, "o": {"new": True, "kind": 4}},
        {"reg": L.owner}))[1])
    rec(704, "sample phase bypass roles=s", L.peek(fact(6, "s",
        {"s": {"reg": book}}, {"reg": L.owner}, phase="sample"))[1],
        "bypass")
    p1, out, _ = L.add(fact(0, "so",
        {"s": {"new": True, "kind": 5}, "o": {"new": True, "kind": 1}},
        {"reg": L.owner}))
    thing, bound = L.reg(f"{p1}.0.s"), L.reg(f"{p1}.0.o")
    p2, out, _ = L.add(fact(0, "so",
        {"s": {"reg": thing}, "o": {"reg": bound}}, {"reg": L.owner}))
    L.add(fact(1, "so", {"s": {"reg": thing}, "o": {"reg": bound}},
               {"reg": L.owner},
               links=[{"kind": "cites", "back": L.back(p2)}]))
    rec(704, "undo establishment not in boundary", L.peek(fact(1, "so",
        {"s": {"reg": thing}, "o": {"reg": bound}}, {"reg": L.owner},
        links=[{"kind": "cites", "back": L.back(p1)}]))[1])
    q1, out, _ = L.add(fact(2, "sokm",
        {"s": {"new": True, "kind": 5}, "o": {"new": True, "kind": 5},
         "k": {"reg": 2}, "m": {"str": "x"}}, {"reg": L.owner}))
    s_, o_ = L.reg(f"{q1}.0.s"), L.reg(f"{q1}.0.o")
    q2, out, _ = L.add(fact(2, "sokm",
        {"s": {"reg": s_}, "o": {"reg": o_}, "k": {"reg": 2},
         "m": {"str": "y"}}, {"reg": L.owner}))
    L.add(fact(3, "sokm",
               {"s": {"reg": s_}, "o": {"reg": o_}, "k": {"reg": 2},
                "m": {"str": "y"}}, {"reg": L.owner},
               links=[{"kind": "cites", "back": L.back(q2)}]))
    rec(704, "undo is after withdraw (dead site)", L.peek(fact(3, "sokm",
        {"s": {"reg": s_}, "o": {"reg": o_}, "k": {"reg": 2},
         "m": {"str": "x"}}, {"reg": L.owner},
        links=[{"kind": "cites", "back": L.back(q1)}]))[1],
        "accepted: registry key set to None, never deleted")
    pp, out, _ = L.add(fact(22, "so",
        {"s": {"reg": book}, "o": {"new": True, "kind": 4}},
        {"reg": L.owner}))
    pbook = L.reg(f"{pp}.0.o")
    rec(704, "auth settle, pending target no k/m (crash shape)",
        L.peek(fact(6, "sokm",
            {"s": {"reg": book}, "o": {"reg": pbook},
             "k": {"reg": unit}, "m": {"steps": 10}}, {"reg": L.owner},
            links=[{"kind": "cites", "back": L.back(pp)}]))[1],
        "balance guard reads target m before 704 site")
    rec(704, "sample settle, pending target no k",
        L.peek(fact(6, "sokm",
            {"s": {"reg": book}, "o": {"reg": pbook},
             "k": {"reg": unit}, "m": {"steps": 10}}, {"reg": L.owner},
            phase="sample",
            links=[{"kind": "cites", "back": L.back(pp)}]))[1])

    # 706 record grant for actor
    L = Log()
    book, unit = fund(L)
    gpos, out, holder = grant(L, book, limit=100, unit=unit)
    record_right(L, holder)
    rec(706, "rec=holder for=owner, no record-over-actor",
        L.peek(fact(0, "so",
            {"s": {"new": True, "kind": 5},
             "o": {"new": True, "kind": 1}}, {"reg": holder},
            extras={"for": {"reg": L.owner}}))[1])
    g2, out, holder2 = grant(L, book, limit=100, unit=unit)
    rec(706, "no record-over-log masks (709)", L.peek(fact(0, "so",
        {"s": {"new": True, "kind": 5}, "o": {"new": True, "kind": 1}},
        {"reg": holder2}, extras={"for": {"reg": L.owner}}))[1], "masking")
    grant(L, L.owner, actions=("record",), holder=holder)
    rec(706, "record-over-actor grant control", L.peek(fact(0, "so",
        {"s": {"new": True, "kind": 5}, "o": {"new": True, "kind": 1}},
        {"reg": holder}, extras={"for": {"reg": L.owner}}))[1], "control")
    rec(706, "anchor rec=stranger for=owner bypass",
        anchor(L, 500, rec=holder2, for_=L.owner, advance=False)[1],
        "bookkeeping path skips guard_rights")

    # 708 step limit under small custom policy; threshold depth = limit+3
    for limit in (1, 2, 3):
        pol = {"policy": "stream/0.1c",
               "values": dict(stream.STARTER, **{"step.limit": limit})}
        L = Log(policy_document=pol)
        book, unit = fund(L)
        holders, first_708 = [], None
        for i in range(limit + 5):
            if i == 0:
                gpos, out, h = grant(L, book, actions=("grant", "pull"),
                                     limit=1000, unit=unit, uses=None)
            else:
                gpos, out, h = grant(L, book, actions=("grant", "pull"),
                                     limit=1000, unit=unit, uses=None,
                                     rec=holders[-1], for_=holders[-1])
            if out["outcome"] != "accepted":
                rec(708, f"step.limit={limit} chain grant depth {i+1}",
                    out, "re-grant refusal propagates, not converted to 705")
                first_708 = first_708 or ("grant", i + 1)
                break
            holders.append(h)
            record_right(L, h)
            out = pull(L, book, unit, 10, h, advance=False)[1]
            rec(708, f"step.limit={limit} pull at chain depth {i+1}", out)
            if out["code"] == 708:
                first_708 = ("pull", i + 1)
                break
        rows.append({"code": 708, "probe": f"step.limit={limit} threshold",
                     "outcome": "measured", "verdict_code": "",
                     "reason": f"first 708 at {first_708}",
                     "note": "expected pull depth limit+3"})

    write_csv("refusal-probes.csv", rows)
    reached = sorted({r["code"] for r in rows
                      if r["outcome"] == "refused"
                      and r["verdict_code"] == r["code"]})
    summary["refusal_probes"] = {
        "probes": len(rows),
        "codes_targeted": [102, 200, 212, 400, 403, 501, 600, 603, 610,
                           704, 706, 708],
        "codes_reached_as_kernel_verdict": reached,
        "dead_or_shadowed_sites": [
            "403 second site (_actor unknown rec/actor): birth precedes "
            "lookup, lookup cannot return None",
            "704 undo-is nothing-to-withdraw: registry key set to None, "
            "never deleted; guard cannot fire for live establishment",
            "_effective depth truncation: _grant_live raises 708 first",
            "710 wire-shadowed (batch 2, FND-019)"],
        "crash_shapes": [
            "auth settle of pending target with no k/m: KeyError in "
            "balance guard before 704 unit-differs site",
            "pending with m but no k: KeyError at reserved-key effect "
            "(exploratory; sample/obs settle reaches 704)"],
        "note": "200 is preamble/genesis seed mismatch; equal wrong "
                "seeds pass direct Kernel and fail replay seed gate. "
                "400 kernel verdict needs pack ref; unknown reg is "
                "WireError exception. 708 needs non-starter step.limit; "
                "starter 100000 needs depth 100003, beyond reference "
                "recursion in practice.",
    }


# ------------------------------------------ 2. authority remainder
def authority_probes():
    rows = []

    def rec(area, probe, out, note=""):
        rows.append({"area": area, "probe": probe,
                     "outcome": out["outcome"], "verdict_code": out["code"],
                     "reason": out["reason"], "note": note})

    def amend(L, gpos, holder, actions=None, limit=None, unit=None,
              uses=None, valid=None, rec_=None, c=12, over=None,
              advance=True):
        carry = {"s": {"reg": holder}}
        roles, extras = "s", {"adjust": True}
        if over is not None:
            carry["o"] = {"reg": over}; roles += "o"
        if actions is not None:
            carry["k"] = list(actions); roles += "k"
        if limit is not None:
            carry["m"] = {"steps": limit}; roles += "m"
        if unit is not None:
            extras["unit"] = {"reg": unit}
        if uses is not None:
            extras["uses"] = uses
        if valid is not None:
            extras["valid"] = valid
        roles = "".join(r for r in "sokm" if r in roles)
        return L.add(fact(c, roles, carry,
                          {"reg": rec_ if rec_ is not None else L.owner},
                          extras=extras,
                          links=[{"kind": "cites",
                                  "back": L.back(gpos)}]),
                     advance=advance)

    # Amend: narrowing standing, widening authority, ignored fields
    L = Log(); book, unit = fund(L)
    gpos, out, holder = grant(L, book, actions=("grant", "pull"),
                              limit=100, unit=unit, uses=5)
    record_right(L, holder)
    rec("amend", "narrow limit 100->50 by owner",
        amend(L, gpos, holder, actions=("grant", "pull"), limit=50)[1])
    rec("amend", "pull 60 after narrow",
        pull(L, book, unit, 60, holder, advance=False)[1])
    rec("amend", "widen 50->80 by owner/root",
        amend(L, gpos, holder, actions=("grant", "pull"), limit=80)[1])
    rec("amend", "widen by holder self",
        amend(L, gpos, holder, actions=("grant", "pull"), limit=90,
              rec_=holder, advance=False)[1], "holder self-widen refused")
    rec("amend", "narrow actions by holder self",
        amend(L, gpos, holder, actions=("pull",), limit=80,
              rec_=holder)[1])
    g2, out, stranger = grant(L, book, limit=10, unit=unit)
    record_right(L, stranger)
    rec("amend", "narrow by stranger, no standing",
        amend(L, gpos, holder, actions=("pull",), limit=10,
              rec_=stranger, advance=False)[1])
    grant(L, book, limit=1000, unit=unit, holder=stranger)
    rec("amend", "widen holder 80->500 by stranger with big grant",
        amend(L, gpos, holder, actions=("pull",), limit=500,
              rec_=stranger)[1],
        "third party holding grant over same over can widen")
    rec("amend", "holder mismatch",
        amend(L, gpos, stranger, actions=("pull",), limit=10,
              advance=False)[1])
    rec("amend", "uses narrow 5->2 owner",
        amend(L, gpos, holder, uses=2)[1])
    rec("amend", "uses widen 2->9 owner/root",
        amend(L, gpos, holder, uses=9)[1])
    rec("amend", "valid extra on amend (ignored)",
        amend(L, gpos, holder, valid={"from": 99999, "until": 999999})[1],
        "validity cannot be amended")
    rec("amend", "pull after valid-amend still live",
        pull(L, book, unit, 10, holder, advance=False)[1])
    rec("amend", "c=13 D=1 amend is not revoke",
        amend(L, gpos, holder, limit=400, c=13)[1],
        "c bits/phase ignored on amend dispatch")
    rec("amend", "over slot ignored",
        amend(L, gpos, holder, limit=300, over=unit)[1])
    L.add(fact(13, "sokm",
               {"s": {"reg": holder}, "o": {"reg": book}, "k": ["pull"],
                "m": {"steps": 300}}, {"reg": L.owner},
               extras={"unit": {"reg": unit}},
               links=[{"kind": "cites", "back": L.back(gpos)}]))
    rec("amend", "amend revoked grant",
        amend(L, gpos, holder, limit=10, advance=False)[1])

    # Amend resurrects exhausted; limit-unit shapes
    L = Log(); book, unit = fund(L)
    gpos, out, holder = grant(L, book, limit=100, unit=unit, uses=1)
    record_right(L, holder)
    pull(L, book, unit, 10, holder)
    rec("amend", "pull exhausted before amend",
        pull(L, book, unit, 10, holder, advance=False)[1])
    rec("amend", "uses 0->3 resurrect exhausted grant",
        amend(L, gpos, holder, uses=3)[1],
        "amend checks live flag only, not grant-live")
    rec("amend", "pull after resurrect",
        pull(L, book, unit, 10, holder, advance=False)[1])
    g2, out, h2 = grant(L, book, actions=("pull",))
    rec("amend", "add limit, no unit, grant limit None",
        amend(L, g2, h2, actions=("pull",), limit=50, advance=False)[1])
    rec("amend", "uses None->2 narrowing",
        amend(L, g2, h2, uses=2)[1])

    # Ancestor clip: stated vs effective
    L = Log(); book, unit = fund(L)
    g1, out, h1 = grant(L, book, actions=("grant", "pull"), limit=100,
                        unit=unit)
    record_right(L, h1)
    g2, out, h2 = grant(L, book, actions=("grant", "pull"), limit=50,
                        unit=unit, rec=h1, for_=h1)
    record_right(L, h2)
    rec("amend", "h1 widens h2 50->90 (stated 100)",
        amend(L, g2, h2, actions=("grant", "pull"), limit=90, rec_=h1)[1])
    rec("amend", "narrow ancestor g1 100->30",
        amend(L, g1, h1, actions=("grant", "pull"), limit=30)[1])
    rec("amend", "h2 pull 40, effective min(90,30)",
        pull(L, book, unit, 40, h2, advance=False)[1])
    rec("amend", "h2 pull 30 control",
        pull(L, book, unit, 30, h2, advance=False)[1], "control")

    # Validity windows, anchors, re-grant inheritance
    L = Log(); book, unit = fund(L)
    gpos, out, holder = grant(L, book, limit=100, unit=unit,
                              valid={"from": 100, "until": 200})
    record_right(L, holder)
    rec("validity", "pull before any anchor, valid non-empty",
        pull(L, book, unit, 10, holder, advance=False)[1],
        "no anchor time = dead")
    anchor(L, 100)
    rec("validity", "pull at t=from (inclusive)",
        pull(L, book, unit, 10, holder, advance=False)[1])
    anchor(L, 200)
    rec("validity", "pull at t=until (inclusive)",
        pull(L, book, unit, 10, holder, advance=False)[1])
    apos, out, _ = anchor(L, 201)
    rec("validity", "pull after until",
        pull(L, book, unit, 10, holder, advance=False)[1])
    L.add(fact(35, "skm",
               {"s": {"reg": L.log}, "k": {"reg": 8}, "m": {"int": 201}},
               {"reg": L.owner},
               links=[{"kind": "cites", "back": L.back(apos)}]))
    rec("validity", "pull after anchor reversal to 200",
        pull(L, book, unit, 10, holder, advance=False)[1],
        "anchor reversal reactivates")
    rec("validity", "amend valid on expired-shape grant ignored",
        amend(L, gpos, holder, valid={"until": 9999}, advance=False)[1])
    g2, out, h2 = grant(L, book, limit=100, unit=unit, valid={})
    record_right(L, h2)
    rec("validity", "valid={} falsy, live",
        pull(L, book, unit, 10, h2, advance=False)[1])
    # re-grant inheritance: parent valid 100..200, child until 300 refused
    L = Log(); book, unit = fund(L)
    anchor(L, 150)
    g1, out, h1 = grant(L, book, actions=("grant", "pull"), limit=100,
                        unit=unit, valid={"from": 100, "until": 200})
    record_right(L, h1)
    pos, out, h2 = grant(L, book, actions=("pull",), limit=50, unit=unit,
                         valid={"from": 100, "until": 300},
                         rec=h1, for_=h1)
    rec("validity", "re-grant child until beyond granter", out)
    pos, out, h2 = grant(L, book, actions=("pull",), limit=50, unit=unit,
                         valid={"from": 50, "until": 200},
                         rec=h1, for_=h1)
    rec("validity", "re-grant child from before granter", out)
    pos, out, h2 = grant(L, book, actions=("pull",), limit=50, unit=unit,
                         valid={"from": 100, "until": 200},
                         rec=h1, for_=h1)
    rec("validity", "re-grant child window within granter control", out,
        "control")

    # Uses exhaustion lattice
    L = Log(); book, unit = fund(L)
    gpos, out, holder = grant(L, book, limit=100, unit=unit, uses=2)
    record_right(L, holder)

    def uses_of(pos):
        return [g["uses"] for g in L.kernel.grants if g["pos"] == pos]

    pull(L, book, unit, 10, holder, phase="sample")
    rec("uses", "sample pull consumes", {"outcome": "measured",
        "code": "", "reason": f"uses after sample={uses_of(gpos)}"},
        "sample consumes a use")
    pull(L, book, unit, 10, holder, phase="begin")
    rec("uses", "begin pull consumes", {"outcome": "measured",
        "code": "", "reason": f"uses after begin={uses_of(gpos)}"},
        "begin consumes; end would double-charge")
    rec("uses", "end after exhaustion",
        pull(L, book, unit, 10, holder, phase="end", advance=False)[1])
    L = Log(); book, unit = fund(L)
    gpos, out, holder = grant(L, book, limit=100, unit=unit, uses=1)
    record_right(L, holder)
    ppos, out, _ = pull(L, book, unit, 10, holder, c=30)  # pending M=1
    rec("uses", "pending pull consumes nothing",
        {"outcome": "measured", "code": "",
         "reason": f"uses after pending={uses_of(gpos)}"})
    L.add(fact(14, "sokm",
               {"s": {"reg": book}, "o": {"new": True, "kind": 4},
                "k": {"reg": unit}, "m": {"steps": 10}},
               {"reg": holder},
               links=[{"kind": "cites", "back": L.back(ppos)}]))
    rec("uses", "settle consumes one",
        {"outcome": "measured", "code": "",
         "reason": f"uses after settle={uses_of(gpos)}"})
    # re-grant subtracts child uses from parent at grant time
    L = Log(); book, unit = fund(L)
    g1, out, h1 = grant(L, book, actions=("grant", "pull"), limit=100,
                        unit=unit, uses=10)
    record_right(L, h1)
    g2, out, h2 = grant(L, book, actions=("pull",), limit=50, unit=unit,
                        uses=3, rec=h1, for_=h1)
    record_right(L, h2)
    rec("uses", "re-grant child uses=3 subtracts parent",
        {"outcome": "measured", "code": "",
         "reason": f"parent uses={uses_of(g1)} child uses={uses_of(g2)}"})
    pull(L, book, unit, 10, h2)
    rec("uses", "child pull does not decrement parent",
        {"outcome": "measured", "code": "",
         "reason": f"parent uses={uses_of(g1)} child uses={uses_of(g2)}"})
    # record grant uses never consumed by recording
    L = Log(); book, unit = fund(L)
    gpos, out, holder = grant(L, book, limit=100, unit=unit, uses=5)
    rpos, out, _ = record_right(L, holder, uses=1)
    for _ in range(3):
        pull(L, book, unit, 10, holder)
    rec("uses", "record-over-log uses=1 survives 3 recordings",
        {"outcome": "measured", "code": "",
         "reason": f"record grant uses={uses_of(rpos)}"},
        "guard discards the record grant")
    # multiple grants fallback
    L = Log(); book, unit = fund(L)
    ga, out, holder = grant(L, book, limit=100, unit=unit, uses=1)
    gb, out, _ = grant(L, book, limit=100, unit=unit, uses=1,
                       holder=holder)
    record_right(L, holder)
    pull(L, book, unit, 10, holder)
    out = pull(L, book, unit, 10, holder, advance=False)[1]
    rec("uses", "second grant fallback after first exhausted", out)
    # uses=0 creation
    L = Log(); book, unit = fund(L)
    gpos, out, holder = grant(L, book, limit=100, unit=unit, uses=0)
    record_right(L, holder)
    rec("uses", "grant created uses=0, pull",
        pull(L, book, unit, 10, holder, advance=False)[1],
        "creation allowed, immediately dead")

    write_csv("authority-probes.csv", rows)
    summary["authority_probes"] = {
        "probes": len(rows),
        "by_area": dict(collections.Counter(r["area"] for r in rows)),
        "findings": [
            "amend: narrowing needs standing (granter/holder/root/"
            "owner-of-over) else 705; widening needs holder-of-over "
            "authority and actor!=holder unless root, else 707; "
            "third party with big grant over same over can widen",
            "amend ignores valid extra and c bits/phase and o slot; "
            "validity cannot be amended",
            "amend resurrects uses-exhausted grant (live flag only); "
            "revoked grant amend refused 601",
            "ancestor narrowing clips effective limit min-along-chain; "
            "stated values untouched",
            "validity: non-empty valid with no anchor is dead; bounds "
            "inclusive; valid={} live; anchor reversal reactivates; "
            "re-grant child window must sit within granter window",
            "uses: sample and begin each consume (begin/end double-"
            "charges); pending consumes nothing, settle one; re-grant "
            "subtracts child uses from parent at grant time; record-"
            "over-log uses never consumed by recording; multiple "
            "grants fall through in creation order; uses=0 creation "
            "allowed and immediately dead",
            "exhausted/expired surfaces as 705, except pinned under "
            "with root actor reads late 610"],
    }


# ------------------------------------------ 3. symmetry / invariance
# Coordinate bits F S M O R(2) D. Continuation: F,S,R fixed, D,O free,
# M only 1->0. The audit asks which transformations preserve which
# structure; continuation alone is degenerate, semantics kill symmetry.
def _bits(c):
    return {"F": (c >> 6) & 1, "S": (c >> 5) & 1, "M": (c >> 4) & 1,
            "O": (c >> 3) & 1, "R": (c >> 1) & 3, "D": c & 1}


def _legal(a, b):
    A, B = _bits(a), _bits(b)
    return (A["F"] == B["F"] and A["S"] == B["S"] and A["R"] == B["R"]
            and not (A["M"] == 0 and B["M"] == 1))


EDGES = [(a, b) for a in range(128) for b in range(128) if _legal(a, b)]


def _preserves(phi):
    return all(_legal(phi[a], phi[b]) for a, b in EDGES)


def symmetry_audit():
    rows = []

    def rec(structure, size, criterion):
        rows.append({"structure_preserved": structure,
                     "group_size": size, "criterion": criterion})

    # XOR flips over 7 bits: brute force
    flips = [m for m in range(128)
             if _preserves([c ^ m for c in range(128)])]
    assert len(flips) == 64 and all(not (m & 16) for m in flips)
    rec("XOR flips preserving continuation", 64,
        "exactly masks with M-bit 0; M-flip is anti-automorphism")
    # Binary axis permutations (R fixed): brute force
    axes = ["F", "S", "M", "O", "D"]
    weight = {"F": 64, "S": 32, "M": 16, "O": 8, "D": 1}
    axis_perms = []
    for perm in itertools.permutations(axes):
        phi = []
        for c in range(128):
            b = _bits(c)
            nc = (b["R"] << 1) + sum(b[axes[i]] * weight[perm[i]]
                                     for i in range(5))
            phi.append(nc)
        if _preserves(phi):
            axis_perms.append(perm)
    assert len(axis_perms) == 4, axis_perms
    rec("binary axis permutations preserving continuation", 4,
        "identity, F<->S, D<->O, both; M unique monotone axis")
    # Relation permutations: brute force
    rel_perms = 0
    for perm in itertools.permutations(range(4)):
        phi = [(c & ~6) | (perm[(c >> 1) & 3] << 1) for c in range(128)]
        rel_perms += _preserves(phi)
    assert rel_perms == 24
    rec("relation permutations S4 preserving continuation", 24,
        "all 24; only identity fixes relation value / occupancy")
    # Axis-respecting signed perms x relation perms: classification by
    # role sets {F,S} invariant, {O,D} free, M fixed, flips M-bit 0.
    # Count = 8 (F,S flips+swap) * 8 (O,D flips+swap) * 24 = 1536.
    # Verify generators and random members mechanically.
    def axis_map(flip_mask, swap_fs, swap_od, rel_perm):
        phi = []
        for c in range(128):
            b = _bits(c)
            F, S, O, D = b["F"], b["S"], b["O"], b["D"]
            if swap_fs:
                F, S = S, F
            if swap_od:
                O, D = D, O
            nc = (F << 6) | (S << 5) | (b["M"] << 4) | (O << 3) \
                | (rel_perm[b["R"]] << 1) | D
            phi.append(nc ^ flip_mask)
        return phi

    gens = [axis_map(64, False, False, [0, 1, 2, 3]),
            axis_map(32, False, False, [0, 1, 2, 3]),
            axis_map(8, False, False, [0, 1, 2, 3]),
            axis_map(1, False, False, [0, 1, 2, 3]),
            axis_map(0, True, False, [0, 1, 2, 3]),
            axis_map(0, False, True, [0, 1, 2, 3]),
            axis_map(0, False, False, [1, 0, 2, 3]),
            axis_map(0, False, False, [1, 2, 3, 0])]
    assert all(_preserves(g) for g in gens)
    # closure of generators = group
    seen = {tuple(range(128))}
    frontier = [tuple(range(128))]
    while frontier:
        cur = frontier.pop()
        for g in gens:
            nxt = tuple(g[cur[c]] for c in range(128))
            if nxt not in seen:
                seen.add(nxt)
                frontier.append(nxt)
    assert len(seen) == 1536, len(seen)
    rec("axis-respecting signed perms x relation perms", 1536,
        "D8(F,S) x D8(O,D) x S4(R); generator closure verified; "
        "768 centralize monoid, all normalize it")
    rec("axis-respecting + each orbit/stem fixed", 8,
        "O/D flips and swap only")
    # Affine maps GF(2)^7: parametrized family, derivation in README.
    # phi(I,m,U) = (A_II I + t_I, m, A_UI I + A_Um m + A_UU U + t_U)
    # I=(F,S,R1,R0), U=(O,D). |GL(4,2)|=20160, |GL(2,2)|=6.
    gl4 = 20160
    affine = gl4 * 16 * 6 * 256 * 4 * 4
    assert affine == 7927234560
    rng = random.Random(20261212)

    def rand_gl(n):
        while True:
            rows_ = [rng.randrange(1 << n) for _ in range(n)]
            # rank check
            basis = []
            for r in rows_:
                x = r
                for b in basis:
                    x = min(x, x ^ b)
                if x:
                    basis.append(x)
            if len(basis) == n:
                return rows_

    def apply_mat(rows_, vec_bits):
        out = 0
        for i, r in enumerate(rows_):
            bit = bin(r & vec_bits).count("1") % 2
            out |= bit << i
        return out

    sampled = 0
    for _ in range(300):
        A_II, A_UU = rand_gl(4), rand_gl(2)
        t_I, t_U = rng.randrange(16), rng.randrange(4)
        A_UI = [rng.randrange(16) for _ in range(2)]
        A_Um = [rng.randrange(2) for _ in range(2)]
        phi = []
        for c in range(128):
            b = _bits(c)
            I = b["F"] | (b["S"] << 1) | ((b["R"] & 1) << 2) \
                | ((b["R"] >> 1) << 3)
            U = b["O"] | (b["D"] << 1)
            Ip = apply_mat(A_II, I) ^ t_I
            Up = apply_mat(A_UU, U) ^ t_U
            for i in range(2):
                Up ^= (bin(A_UI[i] & I).count("1") % 2) << i
                Up ^= (A_Um[i] & b["M"]) << i
            F, S = Ip & 1, (Ip >> 1) & 1
            R = ((Ip >> 2) & 1) | (((Ip >> 3) & 1) << 1)
            O, D = Up & 1, (Up >> 1) & 1
            phi.append((F << 6) | (S << 5) | (b["M"] << 4) | (O << 3)
                       | (R << 1) | D)
        assert _preserves(phi)
        sampled += 1
    rec("affine maps GF(2)^7 preserving continuation", affine,
        f"parametrized family; {sampled} random members verified "
        "against all 768 edges")
    rec("affine + normalizes monoid (= M-twin partition)",
        affine // 4, "criterion A_Um = 0")
    rec("affine + centralizes mu,nu,sigma", affine // 24,
        "criterion A_Um = 0 and A_UU = I")
    rec("affine + each stem/orbit fixed setwise", 24576,
        "A_II = I, t_I = 0; shears still allowed")
    rec("affine + all 7 bit-twin partitions", 64,
        "A = I: exactly the XOR flips")
    # Full digraph automorphism: 16 stems x 4! pending x 4! committed
    import math
    full = math.factorial(16) * (math.factorial(4) ** 2) ** 16
    rec("full continuation digraph automorphism", full,
        "16! * (4!*4!)^16; continuation sees only stem + pending/"
        "committed")
    # Occupancy / label exactness kills symmetry
    digest = {}
    for line in (ROOT / "docs/kernel-model/DIGEST.md").read_text() \
            .splitlines():
        m = re.match(r"\| (0x[0-9A-F]{2}) \|", line)
        if not m:
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        base = int(cells[0], 16)
        for i, name in enumerate(cells[2:10]):
            digest[base + i] = ("open" if name == "·" else
                                "proposed" if name.startswith("*")
                                else "named")
    occ_exact = [phi for phi in seen
                 if all(digest[phi[c]] == digest[c] for c in range(128))]
    assert len(occ_exact) == 1, len(occ_exact)
    rec("axis-respecting + DIGEST occupancy class exact", 1,
        "identity only; naming pattern fully asymmetric")
    seed_labels = json.loads(
        (ROOT / "kernel/v0.1c2/seed/a1/label_sources.json")
        .read_text())["verbs"]
    labels = [seed_labels[str(c)] for c in range(128)]
    rec("any class + seed verb label exact", 1,
        f"{len(set(labels))} distinct labels incl. placeholder; "
        "identity only")
    write_csv("symmetry-hierarchy.csv", rows)
    summary["symmetry_audit"] = {
        "edges": len(EDGES),
        "hierarchy": rows,
        "finding": "Continuation alone is schema-degenerate: full "
                   "automorphism 16!*(4!^2)^16, affine 7,927,234,560, "
                   "axis-respecting 1,536. Each added structure cuts "
                   "the group; DIGEST occupancy or seed labels leave "
                   "identity only. No non-identity map here is a spec "
                   "symmetry: F/S/O derivation, authority, quantity "
                   "and refusal behaviour break under almost all.",
        "caveat": "Phase excluded; phase semantics need their own "
                  "relation before extending to 512 fact-forms.",
    }


# ------------------------------------------ 4. entity contact graph
def entity_contact():
    gen_path = (ROOT / "labs/2026-12-01-mixed-synthetic-stream-workload-"
                "codex/files/experiments/mixed-workload/generate.py")
    sys.path.insert(0, str(ROOT / "reader/python"))
    spec = importlib.util.spec_from_file_location("workshop_gen", gen_path)
    gen = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(gen)
    gen.ROOT = ROOT

    def parse(path):
        objs = []
        for line in Path(path).read_text(errors="replace").splitlines():
            parts = line.split(" ", 1)
            if len(parts) == 2 and parts[1].startswith("{"):
                try:
                    objs.append(json.loads(parts[1]))
                except json.JSONDecodeError:
                    pass
        return objs

    def metrics(jobs, objs):
        objs = objs[1:]  # genesis excluded
        subjects = collections.Counter(o["s"] for o in objs if "s" in o)
        recorders = collections.Counter(o["rec"] for o in objs
                                        if "rec" in o)
        objects = collections.Counter(o["o"] for o in objs if "o" in o)
        books = {x for x in set(subjects) | set(objects)
                 if x.startswith("book:")}
        s_rec = {(o["s"], o["rec"]) for o in objs
                 if "s" in o and "rec" in o}
        s_book = {(o["s"], o["o"]) for o in objs
                  if "s" in o and o.get("o") in books}
        rec_book = {(o["rec"], o["o"]) for o in objs
                    if "rec" in o and o.get("o") in books}
        # s/rec/book projection graph (undirected co-occurrence)
        adj = collections.defaultdict(set)
        for o in objs:
            nodes = [o[k] for k in ("s", "rec", "o")
                     if k in o and (k != "o" or o[k] in books)]
            for a, b in itertools.combinations(sorted(set(nodes)), 2):
                adj[a].add(b)
                adj[b].add(a)
            for n in nodes:
                adj.setdefault(n, set())
        seen, comps = set(), 0
        for n in adj:
            if n not in seen:
                comps += 1
                stack = [n]
                while stack:
                    x = stack.pop()
                    if x not in seen:
                        seen.add(x)
                        stack.extend(adj[x])
        deg = {n: len(adj[n]) for n in adj}
        job_subjects = [s for s in subjects if s.startswith("thing:")]
        return {
            "jobs": jobs, "entries": len(objs) + 1,
            "subjects": len(subjects), "recorders": len(recorders),
            "books": len(books), "objects": len(objects),
            "s_rec_pairs": len(s_rec), "s_book_pairs": len(s_book),
            "rec_book_pairs": len(rec_book),
            "proj_nodes": len(adj),
            "proj_edges": sum(deg.values()) // 2,
            "proj_components": comps,
            "outside_credit_degree": deg.get("outside:credit", 0),
            "outside_credit_mentions": subjects.get("outside:credit", 0),
            "job_subjects": len(job_subjects),
            "max_job_subject_degree": max(
                (deg.get(s, 0) for s in job_subjects), default=0),
            "max_recorder_degree": max(
                (deg.get(r, 0) for r in recorders), default=0),
            "book_object_once": int(all(
                objects[b] == 1 for b in books if b in objects)),
        }

    rows = []
    with tempfile.TemporaryDirectory() as td:
        for jobs in (100, 300):
            out = Path(td) / f"tier{jobs}"
            gen.generate(out, 20261201, jobs)
            rows.append(metrics(jobs, parse(out / "workshop.stream")))
    full = (ROOT / "labs/2026-12-01-mixed-synthetic-stream-workload-"
            "codex/files/experiments/mixed-workload/data/workshop.stream")
    rows.append(metrics(1200, parse(full)))
    write_csv("entity-contact-tiers.csv", rows)
    summary["entity_contact"] = {
        "tiers": rows,
        "finding": "Books are leaves not hubs (each book object once, "
                   "one subject, one recorder); subjects single-"
                   "recorder except outside:credit, whose degree "
                   "586 at full tier = 560 books + 26 recorders; "
                   "tier-100 projection has 6 components, connectivity "
                   "arrives via outside:credit reaching all recorders "
                   "(generator artifact). Entity layer is schema-shaped "
                   "star/leaf structure, confirming cites-matching "
                   "from the entity side.",
        "caveat": "Projection degrees are schema constants; synthetic "
                  "v0.1b log, no refusals; tiers regenerated seed "
                  "20261201, genesis excluded.",
    }


# ------------------------------------------ 5. replay independence
# 52 native vectors. Adjacent swap = re-encode/re-seal with pair
# exchanged, remapping Register identities, link/move back-offsets and
# context inheritance. Question: is the end state reached by original
# order also reachable, same verdicts, by swapped order? Not byte
# identity; nothing licenses reordering a sealed log in place.
def _birth_pos(idstr):
    m = re.match(r"^(\d+)\.", idstr or "")
    return int(m.group(1)) if m else None


def _ident_of(v):
    if isinstance(v, dict) and "id" in v and "reg" in v:
        return v
    if isinstance(v, dict) and "ref" in v:
        return _ident_of(v["ref"])
    return None


def replay_independence():
    lines = (ROOT / "kernel/v0.1c/vectors/native-v0.1c.jsonl") \
        .read_text().splitlines()
    packs = json.loads(lines[0])["packs"]
    vecs = [json.loads(l) for l in lines[1:] if l.strip()]

    def resolver(h):
        p = packs.get(h.removeprefix("sha256:"))
        if p is None:
            return None
        out = {}
        for k, v in p.items():
            try:
                out[k] = int(v)
            except (ValueError, TypeError):
                out[k] = v
        return out

    def run_kernel(data):
        k = Kernel(resolver)
        k.run(data)
        return k

    def verdict_map(k):
        return {p: [v.accepted, v.code, list(v.warnings)]
                for p, v in sorted(k.verdicts.items())}

    def state(k):
        act = lambda a: f"w:{a}" if isinstance(a, str) else f"c:{a}"
        return {
            "roots": list(k.roots), "log": k.log, "time": k.time,
            "books": sorted([p, bk, u, n] for p in ("auth", "obs")
                            for (bk, u), n in k.books[p].items() if n),
            "reserved": sorted([bk, u, n]
                               for (bk, u), n in k.reserved.items() if n),
            "members": sorted([p, t, bd, at] for p in ("auth", "obs")
                              for t, where in k.members[p].items()
                              for bd, at in where.items()),
            "registry": sorted([p, s, o, v is not None]
                               for p in ("auth", "obs")
                               for (s, o), v in k.reg[p].items()),
            "items": sorted([pos, it.kind, it.state]
                            for pos, it in k.items.items()),
            "grants": [[g["pos"], g["holder"], g["over"],
                        [act(a) for a in g["actions"]],
                        None if g["limit"] is None
                        else [g["limit"][0], g["limit"][1]],
                        g["uses"], g["live"], g["parent"], g["granter"],
                        bool(g.get("delegated"))] for g in k.grants],
            "used": sorted([list(u) for u in k.used], key=json.dumps),
            "steps": sorted([u, p] for u, p in k.steps.items()),
            "issuers": sorted(k.issuers),
            "sym": sorted([r, s.kind,
                           list(s.owner) if isinstance(s.owner, tuple)
                           else s.owner, s.principal, s.cls]
                          for r, s in k.sym.items()),
            "packs": len(k.packs), "peers": len(k.peers)}

    def canon(k, reg_paths, pos_to_orig):
        s = state(k)
        R = lambda r: reg_paths[r] if isinstance(r, int) else r
        P = lambda p: pos_to_orig.get(p, p) if isinstance(p, int) else p
        owner = lambda o: sorted(R(x) for x in o) \
            if isinstance(o, list) else R(o)
        limit = lambda l: None if l is None else [
            R(l[0]) if isinstance(l[0], int) else l[0], l[1]]
        return {
            "roots": sorted(R(r) for r in s["roots"]), "log": R(s["log"]),
            "time": s["time"],
            "books": sorted([p, R(b), R(u), n]
                            for p, b, u, n in s["books"]),
            "reserved": sorted([R(b), R(u), n]
                               for b, u, n in s["reserved"]),
            "members": sorted([p, R(t), R(bd), P(at)]
                              for p, t, bd, at in s["members"]),
            "registry": sorted([p, R(a), R(b), v]
                               for p, a, b, v in s["registry"]),
            "items": sorted([P(pos), kind, st]
                            for pos, kind, st in s["items"]),
            "grants": sorted([[P(pos), R(h), R(o), acts, limit(lim),
                               uses, live, P(par) if par is not None
                               else None, R(gr), deleg]
                              for pos, h, o, acts, lim, uses, live, par,
                              gr, deleg in s["grants"]], key=json.dumps),
            "used": sorted([[u[0], P(u[1])]
                            + ([R(u[2])] if len(u) > 2 else [])
                            for u in s["used"]], key=json.dumps),
            "steps": sorted([R(u), p] for u, p in s["steps"]),
            "issuers": sorted(R(r) for r in s["issuers"]),
            "sym": sorted([R(r), R(kind), owner(o), prin, cls]
                          for r, kind, o, prin, cls in s["sym"]),
            "packs": s["packs"], "peers": s["peers"]}

    def load(vec):
        data = bytes.fromhex(vec["hex"])
        items, entries, reg = w.read_log(data)
        return data, items, entries, reg

    def build(vec, order):
        data, items, entries, reg = load(vec)
        by_pos = {e["pos"]: e for e in entries}
        newpos = {old: i + 1 for i, old in enumerate(order)}
        kind_id = {}

        def note(iv):
            if iv and "id" in iv:
                kind_id[iv["id"]] = reg[iv["kind"]] \
                    if iv.get("kind") is not None else None

        for e in entries:
            for fact_ in e["facts"]:
                for v in fact_["slots"].values():
                    note(_ident_of(v))
                x = fact_.get("extras", {})
                for kk in ("rec", "for", "src", "unit"):
                    note(_ident_of(x.get(kk)))
                note(_ident_of(fact_.get("rec_from_context")))
        for path in reg:
            kind_id.setdefault(path, None)
        new_reg = {reg[i]: i for i in range(13)}
        nxt = [13]

        def alloc(idstr):
            if idstr not in new_reg:
                new_reg[idstr] = nxt[0]
                nxt[0] += 1
            return new_reg[idstr]

        def encounter(iv, cur_old):
            if not iv:
                return
            idstr = iv["id"]
            if _birth_pos(idstr) == cur_old and idstr not in new_reg:
                if kind_id.get(idstr) == idstr + "~kind":
                    alloc(idstr + "~kind")
                alloc(idstr)

        for old in order:
            e = by_pos[old]
            for fact_ in e["facts"]:
                if "move" in fact_:
                    cited = int(fact_["cites"].split(".")[0])
                    cited_slots = by_pos[cited]["facts"][0]["slots"]
                    carry_roles = [r for r in w.ROLES
                                   if r in fact_["slots"]
                                   and fact_["slots"][r]
                                   != cited_slots.get(r)]
                else:
                    carry_roles = [r for r in w.ROLES
                                   if r in fact_["slots"]]
                for r in carry_roles:
                    encounter(_ident_of(fact_["slots"][r]), old)
                x = dict(fact_.get("extras", {}))
                if "rec" not in x and fact_.get("rec_from_context"):
                    x["rec"] = fact_["rec_from_context"]
                for kk in w.EXTRAS:
                    if kk in x:
                        encounter(_ident_of(x[kk]), old)
            for path in reg:
                if _birth_pos(path) == old and path not in new_reg:
                    alloc(path)

        def ref_enc(iv, cur_old, seen):
            idstr = iv["id"]
            if idstr.startswith("pack"):
                m = re.match(r"pack(\d+)#(\d+)", idstr)
                return {"pack": int(m.group(1)),
                        "item": int(m.group(2))}
            if _birth_pos(idstr) == cur_old and idstr not in seen:
                seen.add(idstr)
                kid = kind_id.get(idstr)
                kspec = None if kid is None else \
                    "new" if kid == idstr + "~kind" else new_reg[kid]
                return {"new": True, "kind": kspec}
            return {"reg": new_reg[idstr]}

        def value_enc(v, cur_old, seen):
            iv = _ident_of(v)
            if isinstance(v, dict) and "ref" in v:
                return {"ref": ref_enc(iv, cur_old, seen)}
            if iv:
                return ref_enc(iv, cur_old, seen)
            return copy.deepcopy(v)

        enc_entries = {}
        for old in order:
            e = by_pos[old]
            seen, facts = set(), []
            for fact_ in e["facts"]:
                if "move" in fact_:
                    cited = int(fact_["cites"].split(".")[0])
                    back = newpos[old] - newpos[cited]
                    if back <= 0:
                        raise ValueError(
                            f"125 move cites future entry {cited}")
                    cited_slots = by_pos[cited]["facts"][0]["slots"]
                    carry = {r: value_enc(fact_["slots"][r], old, seen)
                             for r in w.ROLES if r in fact_["slots"]
                             and fact_["slots"][r] != cited_slots.get(r)}
                    f = {"move": list(fact_["move"]), "cites": back,
                         "carry": carry}
                else:
                    carry = {r: value_enc(fact_["slots"][r], old, seen)
                             for r in w.ROLES if r in fact_["slots"]}
                    f = {"c": fact_["c"], "phase": fact_["phase"],
                         "est": fact_["est"], "roles": fact_["roles"],
                         "carry": carry}
                if fact_.get("t"):
                    f["t"] = fact_["t"]
                if fact_.get("links"):
                    links = []
                    for ln in fact_["links"]:
                        if ln["kind"] == "peer":
                            links.append(dict(ln))
                            continue
                        tpos, tf = ln["path"].split(".")
                        back = newpos[old] - newpos[int(tpos)]
                        if back <= 0:
                            raise ValueError(
                                f"125 link to future entry {tpos}")
                        links.append({"kind": ln["kind"], "back": back,
                                      "fact": int(tf)})
                    f["links"] = links
                x = dict(fact_.get("extras", {}))
                if "rec" not in x and fact_.get("rec_from_context"):
                    x["rec"] = fact_["rec_from_context"]
                extras = {}
                for kk in w.EXTRAS:
                    if kk not in x:
                        continue
                    if kk in ("rec", "for", "src", "unit"):
                        extras[kk] = ref_enc(_ident_of(x[kk]), old, seen)
                    else:
                        extras[kk] = copy.deepcopy(x[kk])
                if extras:
                    f["extras"] = extras
                facts.append(f)
            enc_entries[old] = facts
        out, oi = [], iter(order)
        for it in items:
            if "entry" in it:
                out.append({"entry": enc_entries[next(oi)]})
            elif it.get("control") == "segment":
                out.append({"control": "segment", "prev": it["prev"]})
            elif it.get("control") == "preamble":
                out.append({"control": "preamble",
                            "kernel": it["kernel"]})
            elif it.get("control") == "batch":
                out.append({"control": "batch", "mode": it["mode"]})
            else:
                out.append(dict(it))
        return w.encode(out), new_reg, newpos

    def features(vec):
        data, items, entries, reg = load(vec)
        cdef, batch_of, cur, nb = {}, {}, None, 0
        for e in entries:
            for fact_ in e["facts"]:
                if "context" in fact_.get("extras", {}):
                    cdef[len(cdef)] = e["pos"]
        for it in items:
            if it.get("control") == "batch":
                cur = nb; nb += 1
            elif it.get("control") == "close":
                cur = None
            elif "entry" in it:
                batch_of[it["entry"]] = cur
        feats = {}
        for e in entries:
            pos = e["pos"]
            f = {"pos": pos, "batch": batch_of.get(pos), "regs": set(),
                 "slot_regs": set(), "links": [], "move_target": None,
                 "ctx_use_pos": None, "bookkeeping": None,
                 "births": set(), "rel": []}
            for fact_ in e["facts"]:
                rel = w.rel_of(fact_["c"])
                f["rel"].append(rel)
                x = fact_.get("extras", {})
                if "context" in fact_:
                    f["ctx_use_pos"] = cdef.get(fact_["context"])
                if "move" in fact_:
                    f["move_target"] = int(fact_["cites"].split(".")[0])
                for ln in fact_.get("links", []) or []:
                    if "path" in ln:
                        f["links"].append(
                            (ln["kind"], int(ln["path"].split(".")[0])))
                rec = _ident_of(x.get("rec")) or \
                    _ident_of(fact_.get("rec_from_context"))
                if rec:
                    f["regs"].add(rec["reg"])
                for kk in ("for", "src", "unit"):
                    iv = _ident_of(x.get(kk))
                    if iv:
                        f["regs"].add(iv["reg"])
                for role, v in fact_["slots"].items():
                    iv = _ident_of(v)
                    if iv:
                        f["regs"].add(iv["reg"])
                        f["slot_regs"].add(iv["reg"])
                        if iv.get("kind") is not None:
                            f["regs"].add(iv["kind"])
                        if _birth_pos(iv["id"]) == pos:
                            f["births"].add(iv["reg"])
                        if rel == "is" and role == "k" \
                                and iv["reg"] in w.KERNEL_PROPS:
                            f["bookkeeping"] = w.KERNEL_PROPS[iv["reg"]]
            feats[pos] = f
        return feats

    # reconstruction validation: identity order
    byte_identical, recon_bad = 0, []
    for vec in vecs:
        data, items, entries, reg = load(vec)
        order0 = [e["pos"] for e in entries]
        rebuilt, new_reg, newpos = build(vec, order0)
        byte_identical += rebuilt == data
        k0 = run_kernel(data)
        k1 = run_kernel(rebuilt)
        inv = [None] * (max(new_reg.values()) + 1)
        for idstr, idx in new_reg.items():
            inv[idx] = idstr
        if canon(k1, inv, {}) != canon(k0, list(reg), {}) \
                or verdict_map(k1) != verdict_map(k0):
            recon_bad.append(vec["id"])

    rows = []
    for vec in vecs:
        data, items, entries, reg = load(vec)
        order0 = [e["pos"] for e in entries]
        k0 = run_kernel(data)
        oc, ov = canon(k0, list(reg), {}), verdict_map(k0)
        feats = features(vec)
        for p, q in zip(order0, order0[1:]):
            if p < 2:
                continue  # GENESIS must stay first
            a, b = feats[p], feats[q]
            birth_ref = bool((a["births"] & b["regs"])
                             or (b["births"] & a["regs"]))
            link_between = any(t in (p, q) for _, t in a["links"]
                               + b["links"]) \
                or a["move_target"] == q or b["move_target"] == p
            ctx_between = a["ctx_use_pos"] == q or b["ctx_use_pos"] == p
            shared_slot = bool(a["slot_regs"] & b["slot_regs"])
            bookkeeping = bool(a["bookkeeping"] or b["bookkeeping"])
            batch_boundary = a["batch"] != b["batch"]
            # Tier B contact-disconnected: no birth/link/context
            # dependency, no shared slot identity, neither anchor/
            # bookkeeping, no batch boundary. Rec/actor sharing allowed.
            tier_b = not (birth_ref or link_between or ctx_between
                          or shared_slot or bookkeeping or batch_boundary)
            tier_a = not (birth_ref or link_between or ctx_between)
            strict = tier_b and not (a["regs"] & b["regs"])
            order = list(order0)
            i = order.index(p)
            order[i], order[i + 1] = q, p
            row = {"vector": vec["id"], "pair": f"{p}-{q}",
                   "rel": "/".join(a["rel"] + b["rel"]),
                   "tier_a": int(tier_a), "tier_b": int(tier_b),
                   "strict": int(strict),
                   "birth_ref": int(birth_ref),
                   "link_between": int(link_between),
                   "shared_slot": int(shared_slot),
                   "bookkeeping": int(bookkeeping),
                   "batch_boundary": int(batch_boundary),
                   "outcome": "", "code": "", "verdicts_same": "",
                   "state_same": "", "detail": ""}
            try:
                rebuilt, new_reg, newpos = build(vec, order)
            except Exception as e:
                row.update(outcome="wire_unreachable_build",
                           detail=str(e))
                rows.append(row)
                continue
            try:
                k = run_kernel(rebuilt)
            except Exception as e:
                row.update(outcome="wire_refused",
                           code=getattr(e, "code", ""),
                           detail=str(e))
                rows.append(row)
                continue
            inv = [None] * (max(new_reg.values()) + 1)
            for idstr, idx in new_reg.items():
                inv[idx] = idstr
            pos_to_orig = {newpos[old]: old for old in order0}
            nc = canon(k, inv, pos_to_orig)
            nv = {pos_to_orig[np]: v
                  for np, v in verdict_map(k).items()}
            row["verdicts_same"] = int(nv == ov)
            row["state_same"] = int(nc == oc)
            row["outcome"] = "pass" if nv == ov and nc == oc else "fail"
            if row["outcome"] == "fail":
                row["detail"] = "verdict_diffs=" + json.dumps(
                    {str(pos): [ov[pos], nv.get(pos)]
                     for pos in ov if ov[pos] != nv.get(pos)}) \
                    + " state_diff_keys=" + ",".join(
                        kk for kk in oc if oc[kk] != nc[kk])
            rows.append(row)
    write_csv("replay-independence.csv", rows)

    def tier_stats(key):
        sub = [r for r in rows if r[key]]
        return {"n": len(sub),
                "outcomes": dict(collections.Counter(
                    r["outcome"] for r in sub))}

    summary["replay_independence"] = {
        "vectors": len(vecs),
        "entries": sum(len(load(v)[2]) for v in vecs),
        "adjacent_pairs_p_ge_2": len(rows),
        "all_outcomes": dict(collections.Counter(
            r["outcome"] for r in rows)),
        "tier_a_no_birth_link_context": tier_stats("tier_a"),
        "tier_b_contact_disconnected": tier_stats("tier_b"),
        "strict_actor_disconnected": tier_stats("strict"),
        "reconstruction_byte_identical": byte_identical,
        "reconstruction_bad": recon_bad,
        "finding": "20/20 tier-B contact-disconnected adjacent swaps "
                   "preserve every verdict (incl. warnings) and full "
                   "canonical end state; reached state is reachable "
                   "by swapped order on this corpus. Evidence narrow: "
                   "all 20 share root rec/actor, all involve a may "
                   "grant, all original verdicts accepted, 14 vectors; "
                   "strict tier empty (every pair shares some reg).",
        "criterion_clauses_load_bearing": [
            "rec/actor birth dependency (T06: rec born in other entry "
            "is wire 400, slot-only criterion misses it)",
            "unit is slot identity; birth-reference or link-between "
            "accounts for all 61 wire failures",
            "anchor/bookkeeping: anchor monotonicity and issuer "
            "declaration order flip verdicts in connected pairs; "
            "synthetic anchor+validity pull is contact invisible to "
            "slot sharing (exploratory, staged as generated probe)",
            "batch boundary conditional contact (refusal coupling)"],
        "limits": "Re-sealed reachability, not log equivalence; "
                  "adjacent swaps only, no commutation-closure claim; "
                  "context inheritance expanded in reconstruction; "
                  "corpus grant/root-heavy, median 4 entries.",
    }


def main():
    DATA.mkdir(parents=True, exist_ok=True)
    refusal_probes()
    authority_probes()
    symmetry_audit()
    entity_contact()
    replay_independence()
    summary["staged_remaining"] = [
        "Generated replay probes for corpus gaps: actor-disconnected, "
        "anchor+validity, batch refusal coupling, pending/reserve "
        "disjoint books, obs/auth partition pair.",
        "View composition/hiding: parked, undefined (FND-016).",
        "Trait space Q3: undefined until freeze (FND-016).",
        "Verb Table v1 naming/argument signatures (FND-007).",
    ]
    with open(DATA / "summary-batch3.json", "w") as f:
        json.dump(summary, f, indent=2, sort_keys=True)
    print(json.dumps(summary, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
