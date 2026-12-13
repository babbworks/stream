"""Stage 2 (slice 1): does the kernel give the O bit a consequence, per coordinate pair?

Standard library only. Run: python3 -I experiments/laws-first-generator/earn_its_bit_kernel.py [--json]

What this is. Research guidance, never normative. The 2026-12-03 64-pair test passed 64 of 64
act cells but covered 16 of 64 coordinate pairs, with a root actor throughout and consequences
computed by a separate model written by the test author. This measures the REAL v0.1c native
kernel with a NON-ROOT actor, for coordinate pairs (F, S, M, R, D) with O varied only by who
owns the subject. A root actor bypasses authority, so it cannot show a kernel consequence.

Slice 1 covers R in {in, is}, D = 0, every F, S, M (16 pairs). Not run: may, to, and D = 1 (undo).
Observed per position (a grant's use count cannot show the authority path: kernel line 745 reads
`_holds(...)[0]` for an is-fact and discards the grant it used, the shape of FND-024): the verdict of the O=0 act (actor owns the subject), of the O=1 act with
no grant, and of the O=1 act under a grant that names that exact cell. "Earned at creation"
means the verdict or the authority path differs between the O twins.

Assumptions (named): the actor is non-root and writes under a `record` grant; the subject for O=1
is owned by a root; for `in` the boundary is varied (actor-owned, root-owned without and with grant)
because kernel authority for `in` is over the boundary; settlement (where a pending item's O is
checked by the flip rule) is NOT measured here and is reported as deferred.
"""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
for _p in ("kernel/v0.1c/cli", "kernel/v0.1c/wire", "kernel/v0.1c/kernel"):
    sys.path.insert(0, str(ROOT / _p))
import stream  # noqa: E402

REL = ["in", "is", "may", "to"]
KIND_PRINCIPAL, KIND_BOUNDARY, KIND_THING, KIND_ITEM = 0, 1, 5, 7   # seed kinds in birth order (v0.1c section 3.2)


def cell(F, S, M, R, D, O):
    return 64 * F + 32 * S + 16 * M + 8 * O + 2 * R + D


def fact(c, roles, carry, rec, phase="instant", extras=None):
    e = {"rec": rec}
    e.update(extras or {})
    return {"c": c, "phase": phase, "est": False, "roles": roles, "carry": carry, "extras": e}


class Log:
    def __init__(self):
        a = argparse.Namespace(log="eib", root="boss", clock="ntp", time_unit="1s", tz="UTC", time=None,
                               policy_document=None)
        p = stream.prepare_genesis(a)
        self.data, self.policy = p["data"], p["policy"]
        self.boss, self.log = self.reg("1.0.rec"), self.reg("1.0.s")
        self.kernel = None

    def reg(self, path):
        return stream.w.read_log(self.data)[2].index(path)

    def add(self, f):
        items, _, _ = stream.w.read_log(self.data)
        upd = self.data + stream.w.encode([{"control": "segment", "prev": items[-1]["chain"]},
                                           {"entry": [f]}, {"control": "seal"}])
        status, kernel = stream.replay_kernel(upd, self.policy)
        assert status["status"] == "complete", status
        pos = stream.w.read_log(upd)[1][-1]["pos"]
        v = kernel.verdicts[pos]
        self.data, self.kernel = upd, kernel
        return pos, ("accepted" if v.accepted else f"refused {v.code}")


def src_extra(F, L):
    return {"src": {"reg": L.boss}} if F else None


def make_actor(L):
    pos, out = L.add(fact(cell(0, 0, 0, 2, 0, 1), "sok",
                          {"s": {"new": True, "kind": KIND_PRINCIPAL}, "o": {"reg": L.log}, "k": ["record"]},
                          {"reg": L.boss}))
    assert out == "accepted", out
    return L.reg(f"{pos}.0.s")


def boss_subject(L, S):
    """A subject owned by the root, of the class S, created by an enacted is-fact (c 2 or c 34)."""
    c = cell(0, S, 0, 1, 0, 0)
    pos, out = L.add(fact(c, "som", {"s": {"new": True, "kind": KIND_ITEM if S else KIND_THING},
                                      "o": {"new": True, "kind": KIND_THING}, "m": {"str": "v"}}, {"reg": L.boss}))
    assert out == "accepted", out
    return L.reg(f"{pos}.0.s")


def boss_boundary(L):
    pos, out = L.add(fact(cell(0, 0, 0, 0, 0, 0), "so",
                          {"s": {"new": True, "kind": KIND_THING}, "o": {"new": True, "kind": KIND_BOUNDARY}},
                          {"reg": L.boss}))
    assert out == "accepted", out
    return L.reg(f"{pos}.0.o")


def grant(L, actor, over, c):
    pos, out = L.add(fact(cell(0, 0, 0, 2, 0, 1), "sok", {"s": {"reg": actor}, "o": {"reg": over}, "k": [c]},
                          {"reg": L.boss}, extras={"uses": 5}))     # counted uses make the authority path observable
    assert out == "accepted", out
    return pos


def act_carry(rel, S, O, subj, boundary):
    """Carry and roles for the act under test. O=0: the actor births the subject; O=1: it is the root's."""
    s = {"reg": subj} if O else {"new": True, "kind": KIND_ITEM if S else KIND_THING}
    if rel == "is":
        return {"s": s, "o": {"new": True, "kind": KIND_THING}, "m": {"str": "w"}}, "som"
    o = {"reg": boundary} if boundary is not None else {"new": True, "kind": KIND_BOUNDARY}
    carry = {"s": s, "o": o}
    roles = "so"
    if S and not O:
        carry["m"] = {"new": True, "kind": KIND_THING}      # located: the new member is a resource item
        roles = "som"
    return carry, roles


def uses_total(kernel):
    return sum((g.get("uses") or 0) for g in kernel.grants)


def run_one(rel, F, S, M, O, mode):
    """mode: 'own' (no grant needed), 'none' (O=1, no grant), 'grant' (O=1, grant on the authority target)."""
    L = Log()
    actor = make_actor(L)
    R = REL.index(rel)
    subj = boss_subject(L, S) if O else None
    boundary = None
    target = subj
    if rel == "in":
        boundary = None
        if mode in ("boundary-root", "boundary-root-grant"):
            boundary = boss_boundary(L)
            target = boundary
    c = cell(F, S, M, R, 0, O)
    if mode in ("grant", "boundary-root-grant"):
        grant(L, actor, target, c)
    carry, roles = act_carry(rel, S, O, subj, boundary)
    before = uses_total(L.kernel)
    pos, out = L.add(fact(c, roles, carry, {"reg": actor}, extras=src_extra(F, L)))
    return {"verdict": out, "grant_uses_before": before, "grant_uses_after": uses_total(L.kernel),
            "grants_live": sum(1 for g in L.kernel.grants if g["live"])}


def measure():
    rows = []
    for rel in ("in", "is"):
        for F in (0, 1):
            for S in (0, 1):
                for M in (0, 1):
                    row = {"F": F, "S": S, "M": M, "R": rel, "D": 0, "position_O0": cell(F, S, M, REL.index(rel), 0, 0),
                           "position_O1": cell(F, S, M, REL.index(rel), 0, 1)}
                    if rel == "is":
                        row["O0_own"] = run_one(rel, F, S, M, 0, "own")["verdict"]
                        row["O1_no_grant"] = run_one(rel, F, S, M, 1, "none")["verdict"]
                        g = run_one(rel, F, S, M, 1, "grant")
                        row["O1_grant"] = g["verdict"]
                    else:   # in: authority is over the boundary; vary the boundary, hold O
                        for key, O, mode in (("O0_actor_boundary", 0, "own"), ("O1_actor_boundary", 1, "own"),
                                             ("O0_root_boundary", 0, "boundary-root"),
                                             ("O1_root_boundary", 1, "boundary-root"),
                                             ("O0_root_boundary_grant", 0, "boundary-root-grant"),
                                             ("O1_root_boundary_grant", 1, "boundary-root-grant")):
                            row[key] = run_one(rel, F, S, M, O, mode)["verdict"]
                    rows.append(row)
    return rows


def classify(row):
    if row["R"] == "is":
        if row["O0_own"] != row["O1_no_grant"]:
            return "earned at creation (verdict differs without a grant)"
        return "no kernel consequence at creation"
    pairs = [("O0_actor_boundary", "O1_actor_boundary"), ("O0_root_boundary", "O1_root_boundary"),
             ("O0_root_boundary_grant", "O1_root_boundary_grant")]
    if all(row[a] == row[b] for a, b in pairs):
        return "no kernel consequence at creation (authority is over the boundary)"
    return "earned at creation (verdict differs)"


if __name__ == "__main__":
    rows = measure()
    for r in rows:
        r["classification"] = classify(r)
    if "--json" in sys.argv:
        print(json.dumps(rows, indent=1, sort_keys=True))
    else:
        order = {"no kernel": 0, "earned at": 1}
        for r in sorted(rows, key=lambda r: (0 if r["classification"].startswith("no kernel") else 1, r["R"], r["F"], r["S"], r["M"])):
            print(f"F{r['F']} S{r['S']} M{r['M']} {r['R']:2} D0  c{r['position_O0']}/c{r['position_O1']}  {r['classification']}")
        print(len(rows), "positions;",
              sum(1 for r in rows if r["classification"].startswith("no kernel")), "with no kernel consequence at creation")
