"""Item 2: are the six axes, their roles and their order derivable, or a minimal stipulation?

Standard library only. Run from the repo root: python3 -I experiments/legal-sample-axes/axes_minimal.py [--json]

What can be shown, and what cannot.
ORDER is a label: gen2.axis_order_invariance rebuilds the construction under all 720 axis orders and finds identical label-free content.
ROLES are read off the laws that mention each axis (table in the README): LM1 fixes F, S, R and lets M, O, D move (so the six split into three
stem axes and three correction axes by law); the phase laws mention M and D; d-040 makes F `src present`; the subject-class rule makes S the
resource/record distinction; owner derivation makes O; the four relation effects make R. An axis no law mentioned would be a free parameter.
THE LIST ITSELF cannot be derived: that an act has these facts is the model. It can be shown MINIMAL, which is the proof offered here:
  * 128 positions of which 32 (M=1, D=1) are dead (earn_o64: no accepted entry); the other 96 are LIVE.
  * Each live position gets a behavioural SIGNATURE: what its act does on the unchanged v0.1c kernel under a non-root actor, in the canonical
    scenario for its O (O=0 own subject; O=1 no grant): the verdict, which sections and partitions of the effect state change
    (end_state_v2), and the kind and state of the item it creates.
  * C = the number of distinct signatures among the 96. If C > 2^k, no encoding with k binary distinctions separates the behaviours, so the
    axes cannot be fewer than k+1 bits. The six axes are 7 bits (F S M O R1 R0 D); C > 64 shows 7 are needed.
  * ABLATION: forget one axis (identify positions that differ only in it) and count the signature classes that merge. An axis whose
    ablation merges nothing is redundant at this resolution.
Resolution limit: signatures see what one act does and what its first consequences are, not deferred ones (settlement, Reader). Two positions
sharing a signature are indistinguishable HERE, not proved equivalent.
"""
import collections
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import in_matrix as im  # noqa: E402,F401
import earn_its_bit_kernel as eb  # noqa: E402
import earn_o64 as eo  # noqa: E402
import earn_slice2 as s2  # noqa: E402
import end_state_v2 as e2  # noqa: E402
import gen2  # noqa: E402

REL = eb.REL
stream = eb.stream
fact, cell = eb.fact, eb.cell


def parts_changed(before, after):
    """Which parts of the effect section changed, split by partition where the section has partitions."""
    out = []
    for key in after:
        if isinstance(after[key], dict):
            out += [f"{key}.{p}" for p in after[key] if after[key][p] != before[key][p]]
        elif after[key] != before[key]:
            out.append(key)
    return tuple(sorted(out))


def new_item(kb, ka):
    new = sorted(set(ka.items) - set(kb.items))
    if not new:
        return None
    it = ka.items[new[-1]]
    return (it.kind, it.state)


def kernel_of(w):
    return stream.replay_kernel(w.data, w.policy)[1]


def sig_from(kb, ka, verdict):
    eb_, ea_ = e2.split(kb)[2], e2.split(ka)[2]
    return (verdict, parts_changed(eb_, ea_), new_item(kb, ka))


def slice1_signature(rel, F, S, M, O):
    """in and is at D=0: the slice-1 scaffold (the canonical scenario for O: O=0 own; O=1 the actor's own boundary for `in`, no grant for `is`)."""
    L = eb.Log()
    actor = eb.make_actor(L)
    subj = eb.boss_subject(L, S) if O else None
    c = cell(F, S, M, REL.index(rel), 0, O)
    carry, roles = eb.act_carry(rel, S, O, subj, None)
    kb = L.kernel
    pos, out = L.add(fact(c, roles, carry, {"reg": actor}, extras=eb.src_extra(F, L)))
    return sig_from(kb, L.kernel, out)


def world_signature(rel, F, S, M, D, O):
    w = eo.world_items()
    if D == 1:
        f, tpos, target, c = eo.target_and_undo(w, rel, F, S, M, O)
        links = w.cites(tpos)
    else:
        f, target, c = eo.act_d0_any(w, rel, F, S, M, O)
        links = None
    kb = kernel_of(w)
    pos, out = w.add(f, links)
    return sig_from(kb, kernel_of(w), out)


def followup_signature(rel, F, S, M, O):
    """The follow-up to a D=0 act, on a fresh world: the actor UNDOES a committed act (M=0), or SETTLES a pending one (M=1)."""
    w = eo.world_items()
    f, tpos, _target, _c = eo.target_and_undo(w, rel, F, S, M, O)      # builds the D=0 target and the D=1 fact on its roles
    if M == 1:
        f = dict(f, c=cell(F, S, 0, REL.index(rel), 0, O))             # settle: instant, M=0, D=0, citing the pending item
    links = w.cites(tpos)
    kb = kernel_of(w)
    _pos, out = w.add(f, links)
    return sig_from(kb, kernel_of(w), out)


def repeat_signature(F, S):
    """The same subject placed a second time in another boundary (`in`, committed, actor owns the subject): a resource has one place (702),
    a record may have two. This is the only observation in which S differs; it needs two acts."""
    w = eo.world_items()
    subj = w.ids["IP"] if S else w.ids["MP"]
    extras = {"src": {"reg": w.boss}} if F else None
    f = fact(cell(F, S, 0, 0, 0, 0), "so", {"s": {"reg": subj}, "o": {"new": True, "kind": eo.KIND_BOUNDARY}}, {"reg": w.ids["P"]}, extras=extras)
    w.add(f)
    kb = kernel_of(w)
    _pos, out = w.add(f)
    return sig_from(kb, kernel_of(w), out)


def signature(rel, F, S, M, D, O):
    """(the act, its follow-up, and for a committed `in` of an owned subject the repeat). A D=1 position is itself the undo."""
    act = slice1_signature(rel, F, S, M, O) if (D == 0 and rel in ("in", "is")) else world_signature(rel, F, S, M, D, O)
    if D == 1:
        return (act, None)
    try:
        follow = followup_signature(rel, F, S, M, O)
    except Exception as exc:
        follow = ("no scaffold", str(exc)[:50], None)
    if rel == "in" and M == 0 and O == 0:
        try:
            return (act, follow, repeat_signature(F, S))
        except Exception as exc:
            return (act, follow, ("no scaffold", str(exc)[:50], None))
    return (act, follow)


def all_signatures():
    sigs = {}
    for rel in REL:
        for F in (0, 1):
            for S in (0, 1):
                for M in (0, 1):
                    for D in (0, 1):
                        for O in (0, 1):
                            key = (rel, F, S, M, D, O)
                            try:
                                sigs[key] = signature(*key)
                            except Exception as exc:
                                sigs[key] = (("no scaffold", str(exc)[:60], None), None)
    return sigs


def analyse(sigs, resolution):
    """resolution: 'single act' sees only the act; 'act and follow-up' sees the act and the undo or settlement that follows it."""
    pick = (lambda v: v[0]) if resolution == "single act" else (lambda v: v)
    dead = {k for k in sigs if k[3] == 1 and k[4] == 1}
    live = {k: pick(v) for k, v in sigs.items() if k not in dead}
    classes = collections.defaultdict(list)
    for k, v in live.items():
        classes[v].append(k)
    out = {"positions": len(sigs), "dead (M=1, D=1)": len(dead), "live": len(live), "no scaffold": sum(1 for v in sigs.values() if "no scaffold" in repr(v)), "resolution": resolution,
           "distinct signatures among the live positions (C)": len(classes),
           "bits needed to separate C classes": (len(classes) - 1).bit_length(),
           "bits in the six axes (F S M O R1 R0 D)": 7}
    sizes = collections.Counter(len(v) for v in classes.values())
    out["signature classes by size"] = dict(sorted(sizes.items()))
    out["positions sharing a signature"] = sum(n * c for n, c in sizes.items() if n > 1)
    # ablation: identify positions that differ only in one bit-axis; count classes lost
    axes = {"F": lambda k: (k[0], k[2], k[3], k[4], k[5]), "S": lambda k: (k[0], k[1], k[3], k[4], k[5]),
            "M": lambda k: (k[0], k[1], k[2], k[4], k[5]), "D": lambda k: (k[0], k[1], k[2], k[3], k[5]),
            "O": lambda k: (k[0], k[1], k[2], k[3], k[4])}
    abl = {}
    for name, drop in axes.items():
        groups = collections.defaultdict(set)
        for k, v in live.items():
            groups[drop(k)].add(v)
        merged = sum(len(vs) - 1 for vs in groups.values())          # classes that would collapse into another when this axis is forgotten
        differ = sum(1 for vs in groups.values() if len(vs) > 1)
        abl[name] = {"position groups (axis forgotten)": len(groups), "groups whose members behave differently": differ,
                     "behaviours that merge if the axis is forgotten": merged}
    for name, bit in (("R1", 1), ("R0", 0)):
        groups = collections.defaultdict(set)
        for k, v in live.items():
            r = REL.index(k[0]) & ~(2 if name == "R1" else 1)
            groups[(r, k[1], k[2], k[3], k[4], k[5])].add(v)
        abl[name] = {"position groups (axis forgotten)": len(groups), "groups whose members behave differently": sum(1 for vs in groups.values() if len(vs) > 1),
                     "behaviours that merge if the axis is forgotten": sum(len(vs) - 1 for vs in groups.values())}
    out["ablation"] = abl
    return out


def laws_table():
    """Each axis and the laws that mention it (stated here; the README quotes the sources)."""
    return {
        "F": ["d-040: F = src present (derived, stored and checked, d-111)", "LM1: not moved by a correction (a stem axis)", "frame fence: reported and enacted partitions"],
        "S": ["subject class (resource or record) is derived; one-place rule 702 applies only to a resource", "LM1: not moved (a stem axis)"],
        "M": ["PL2 PL3 PL4 PL5: pending takes a reserve; settlement releases it", "LM3: a correction only clears M (never makes pending)", "LM5: moved"],
        "O": ["owner derivation: O = the actor does not own the subject", "LM4: moved by a bijection", "in-rule C: both boundary and member standing"],
        "R": ["four relation positions are (direction, comparison) pairs", "LM1: not moved (a stem axis)", "each relation has its own effect (members, registry, grants, books)"],
        "D": ["PL7: undo withdraws an applied effect once", "LM4: moved by a bijection (do and undo)", "LM5: moved"],
    }


def run():
    sigs = all_signatures()
    out = {"single act": analyse(sigs, "single act"), "act and follow-up": analyse(sigs, "act and follow-up")}
    out["axis order is a label"] = gen2.axis_order_invariance(gen2.chosen_generators())
    out["laws that mention each axis"] = laws_table()
    out["signatures"] = {"|".join(map(str, k)): repr(v) for k, v in sigs.items()}
    return out


if __name__ == "__main__":
    res = run()
    if "--json" in sys.argv:
        print(json.dumps(res, indent=1))
    else:
        for k, v in res.items():
            if k not in ("signatures",):
                print(f"{k}: {json.dumps(v) if isinstance(v, (dict, list)) else v}")
