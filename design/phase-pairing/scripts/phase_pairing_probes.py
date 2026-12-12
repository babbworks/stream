#!/usr/bin/env python3
"""Phase pairing probes for STREAM v0.1c.

Owner launch 2026-12-12. This is analysis, not a spec amendment. It
replays constructed logs through the native kernel and records how
phase (sample/end/begin/instant), pending M, direction D, frame F,
class S and relation R interact when an entry cites an earlier entry.

The matrix deliberately separates four things the current kernel
sometimes conflates:

* the candidate verdict;
* the cited item's kind/state transition;
* the relation effect (membership/register/grant/books/reserve);
* a follow-up verdict showing whether the cited item is still usable.

Move-record rows are decoded-entry kernel submissions: the append
harness encodes one segment at a time and cannot encode a move citing
an entry in an earlier segment. The candidate fact is the exact
decoded equivalent (c transformed by mu/nu/sigma, phase and slots
inherited from the cited entry, as stream_wire._effective does).
All other rows are full wire-log replays.

Writes data/probes.csv, data/pairing-matrix.csv and data/summary.json.
"""
import copy
import csv
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
DATA = HERE.parent / "data"
sys.path.insert(0, str(ROOT / "design/verb-table"))
from signatures_batch1 import Log, fact, setup as setup_record, REL, stream  # noqa: E402
from signatures_batch2 import setup as setup_resource  # noqa: E402

PHASES = ["sample", "end", "begin", "instant"]
ROWS = []


def cell(F, S, M, R, D, O=0):
    return 64 * F + 32 * S + 16 * M + 8 * O + 2 * R + D


def bits(c):
    return {
        "F": c >> 6 & 1, "S": c >> 5 & 1, "M": c >> 4 & 1,
        "O": c >> 3 & 1, "R": c >> 1 & 3, "D": c & 1,
    }


def make(F, S, rel):
    """Fresh log plus O=0 carry/roles for rel at class S.

    Setup entries are enacted. For F=1 candidates the src extra makes
    the candidate reported; setup identities are reused.
    """
    L = Log()
    if S:
        carry, roles, _ = setup_resource(L, rel, 0)
    else:
        carry, roles, _ = setup_record(L, rel, 0)
    return L, carry, roles


def extras(F, L, src=None):
    if not F:
        return None
    return {"src": {"reg": L.alice if src is None else src}}


def reuse(L, carry, pos):
    return {
        r: ({"reg": L.reg(f"{pos}.0.{r}")}
            if isinstance(v, dict) and v.get("new") else copy.deepcopy(v))
        for r, v in carry.items()
    }


def kern(L):
    status, kernel = stream.replay_kernel(L.data, L.policy)
    assert status["status"] == "complete", status
    return kernel


def item_desc(kernel, pos):
    if pos is None:
        return "", ""
    item = kernel.items.get(pos)
    if item is None:
        return "", ""
    return item.kind, item.state


def snapshot(kernel, rel):
    """Relation effect state, compact and comparable before/after."""
    if rel == "in":
        value = {
            part: sorted((s, o) for s, where in kernel.members[part].items()
                         for o in where)
            for part in ("auth", "obs")
        }
    elif rel == "is":
        value = {
            part: sorted((s, o, repr(v)) for (s, o), v in kernel.reg[part].items())
            for part in ("auth", "obs")
        }
    elif rel == "may":
        value = sorted((g["pos"], g["live"], g["holder"], g["over"])
                       for g in kernel.grants)
    else:
        value = {
            "books": {part: sorted(kernel.books[part].items())
                      for part in ("auth", "obs")},
            "reserved": sorted(kernel.reserved.items()),
        }
    return json.dumps(value, sort_keys=True, default=str)


def add(L, c, phase, carry, roles, F, links=None, src=None, rec=None):
    return L.add(fact(
        c, roles, carry, {"reg": L.owner if rec is None else rec},
        phase=phase, extras=extras(F, L, src=src), links=links))


def record(family, F, S, rel, target_c, target_phase, candidate_c,
           candidate_phase, link, setup_desc, L, target_pos, candidate_fn,
           followup_fn=None, note=""):
    before_kernel = kern(L)
    before_kind, before_state = item_desc(before_kernel, target_pos)
    before_effect = snapshot(before_kernel, rel)
    try:
        candidate_pos, verdict = candidate_fn()
    except stream.w.WireError as exc:
        candidate_pos, verdict = None, f"refused {exc.code} (wire)"
    except Exception as exc:  # crash shapes are evidence, not script failure
        candidate_pos, verdict = None, f"CRASH {type(exc).__name__}: {exc}"
    after_kernel = kern(L)
    after_kind, after_state = item_desc(after_kernel, target_pos)
    after_effect = snapshot(after_kernel, rel)
    candidate_kind = candidate_link = ""
    if candidate_pos is not None:
        item = after_kernel.items.get(candidate_pos)
        if item is not None:
            candidate_kind, candidate_link = item.kind, item.link or ""
    followup = followup_state = followup_effect = ""
    if followup_fn is not None:
        try:
            _, followup = followup_fn()
        except Exception as exc:
            followup = f"CRASH {type(exc).__name__}: {exc}"
        follow_kernel = kern(L)
        _, followup_state = item_desc(follow_kernel, target_pos)
        followup_effect = snapshot(follow_kernel, rel)
    ROWS.append({
        "probe_id": f"PP-{len(ROWS) + 1:04d}",
        "family": family,
        "frame": "reported" if F else "enacted",
        "class": "resource" if S else "record",
        "relation": rel,
        "target_c": "" if target_c is None else target_c,
        "target_phase": target_phase or "",
        "candidate_c": candidate_c,
        "candidate_phase": candidate_phase,
        "link": link,
        "setup": setup_desc,
        "verdict": verdict,
        "target_kind_before": before_kind,
        "target_state_before": before_state,
        "target_kind_after": after_kind,
        "target_state_after": after_state,
        "candidate_kind": candidate_kind,
        "candidate_link": candidate_link,
        "effect_changed": str(before_effect != after_effect).lower(),
        "effect_before": before_effect,
        "effect_after": after_effect,
        "followup_verdict": followup,
        "followup_target_state": followup_state,
        "followup_effect_changed": (
            "" if not followup else str(after_effect != followup_effect).lower()),
        "note": note,
    })


def lone_probes():
    """Every F/S/R/M/D position at O=0, every phase, no citation."""
    for F in (0, 1):
        for S in (0, 1):
            for R, rel in enumerate(REL):
                for M in (0, 1):
                    for D in (0, 1):
                        c = cell(F, S, M, R, D)
                        for phase in PHASES:
                            L, carry, roles = make(F, S, rel)
                            record(
                                "lone", F, S, rel, None, "", c, phase, "none",
                                "fresh setup; candidate has no cites link",
                                L, None,
                                lambda L=L, c=c, phase=phase, carry=carry,
                                roles=roles, F=F: add(
                                    L, c, phase, carry, roles, F))


def begin_candidate_probes():
    """M0 D0 begin, then same-c candidate in each phase citing it."""
    for F in (0, 1):
        for S in (0, 1):
            for R, rel in enumerate(REL):
                c = cell(F, S, 0, R, 0)
                for phase in PHASES:
                    L, carry, roles = make(F, S, rel)
                    target, out = add(L, c, "begin", carry, roles, F)
                    assert out == "accepted", (c, out)
                    cand_carry = reuse(L, carry, target)
                    record(
                        "begin_candidate", F, S, rel, c, "begin", c, phase,
                        "cites", "begin accepted; candidate cites begin; "
                        "follow-up is end citing begin (second end if "
                        "candidate was end)",
                        L, target,
                        lambda L=L, c=c, phase=phase, cand_carry=cand_carry,
                        roles=roles, F=F, target=target: add(
                            L, c, phase, cand_carry, roles, F,
                            links=L.cites(target)),
                        followup_fn=lambda L=L, c=c, cand_carry=cand_carry,
                        roles=roles, F=F, target=target: add(
                            L, c, "end", cand_carry, roles, F,
                            links=L.cites(target)))


def establishment_candidate_probes():
    """M0 D0 instant establishment, then D0/D1 candidate in each phase."""
    for F in (0, 1):
        for S in (0, 1):
            for R, rel in enumerate(REL):
                target_c = cell(F, S, 0, R, 0)
                for D in (0, 1):
                    c = cell(F, S, 0, R, D)
                    for phase in PHASES:
                        L, carry, roles = make(F, S, rel)
                        target, out = add(L, target_c, "instant", carry,
                                          roles, F)
                        assert out == "accepted", (target_c, out)
                        cand_carry = reuse(L, carry, target)
                        undo_c = cell(F, S, 0, R, 1)
                        record(
                            "establishment_candidate", F, S, rel, target_c,
                            "instant", c, phase, "cites",
                            "instant establishment accepted; candidate "
                            "cites it; follow-up is D1 instant undo",
                            L, target,
                            lambda L=L, c=c, phase=phase,
                            cand_carry=cand_carry, roles=roles, F=F,
                            target=target: add(
                                L, c, phase, cand_carry, roles, F,
                                links=L.cites(target)),
                            followup_fn=lambda L=L, undo_c=undo_c,
                            cand_carry=cand_carry, roles=roles, F=F,
                            target=target: add(
                                L, undo_c, "instant", cand_carry, roles, F,
                                links=L.cites(target)))


def pending_settle_probes():
    """Pending target in instant/begin/sample; M0 D0 settlement phases."""
    for F in (0, 1):
        for S in (0, 1):
            for R, rel in enumerate(REL):
                target_c = cell(F, S, 1, R, 0)
                settle_c = cell(F, S, 0, R, 0)
                for target_phase in ("instant", "begin", "sample"):
                    for phase in PHASES:
                        L, carry, roles = make(F, S, rel)
                        target, out = add(L, target_c, target_phase, carry,
                                          roles, F)
                        assert out == "accepted", (target_c, target_phase, out)
                        cand_carry = reuse(L, carry, target)
                        record(
                            "pending_settle", F, S, rel, target_c,
                            target_phase, settle_c, phase, "cites",
                            "pending target accepted; M0 D0 candidate "
                            "cites it; follow-up is instant settlement",
                            L, target,
                            lambda L=L, settle_c=settle_c, phase=phase,
                            cand_carry=cand_carry, roles=roles, F=F,
                            target=target: add(
                                L, settle_c, phase, cand_carry, roles, F,
                                links=L.cites(target)),
                            followup_fn=lambda L=L, settle_c=settle_c,
                            cand_carry=cand_carry, roles=roles, F=F,
                            target=target: add(
                                L, settle_c, "instant", cand_carry, roles, F,
                                links=L.cites(target)))


def pending_reverse_probes():
    """M1 D1 candidates against every plausible cited state, plus
    M0 D1 citing pending (settle+undo in one continuation)."""
    target_specs = [
        ("establishment", 0, 0, "instant"),
        ("pending_instant", 1, 0, "instant"),
        ("pending_begin", 1, 0, "begin"),
        ("pending_sample", 1, 0, "sample"),
        ("committed_reverse", 0, 1, "instant"),
    ]
    for F in (0, 1):
        for S in (0, 1):
            for R, rel in enumerate(REL):
                for spec_name, tM, tD, tphase in target_specs:
                    # committed_reverse needs an establishment first.
                    for phase in PHASES:
                        L, carry, roles = make(F, S, rel)
                        if spec_name == "committed_reverse":
                            base_c = cell(F, S, 0, R, 0)
                            base, out = add(L, base_c, "instant", carry,
                                            roles, F)
                            assert out == "accepted", out
                            target_c = cell(F, S, 0, R, 1)
                            target, out = add(
                                L, target_c, "instant",
                                reuse(L, carry, base), roles, F,
                                links=L.cites(base))
                            assert out == "accepted", out
                            cand_carry = reuse(L, carry, base)
                        else:
                            target_c = cell(F, S, tM, R, tD)
                            target, out = add(L, target_c, tphase, carry,
                                              roles, F)
                            assert out == "accepted", (target_c, out)
                            cand_carry = reuse(L, carry, target)
                        c = cell(F, S, 1, R, 1)
                        record(
                            "pending_reverse", F, S, rel, target_c, tphase,
                            c, phase, "cites",
                            f"M1 D1 candidate cites {spec_name}",
                            L, target,
                            lambda L=L, c=c, phase=phase,
                            cand_carry=cand_carry, roles=roles, F=F,
                            target=target: add(
                                L, c, phase, cand_carry, roles, F,
                                links=L.cites(target)))
                # M0 D1 citing pending instant: sigma+mu as one fact.
                for phase in PHASES:
                    L, carry, roles = make(F, S, rel)
                    target_c = cell(F, S, 1, R, 0)
                    target, out = add(L, target_c, "instant", carry, roles, F)
                    assert out == "accepted", out
                    cand_carry = reuse(L, carry, target)
                    c = cell(F, S, 0, R, 1)
                    record(
                        "settle_reverse", F, S, rel, target_c, "instant",
                        c, phase, "cites",
                        "M0 D1 candidate cites pending target "
                        "(settle and reverse in one continuation)",
                        L, target,
                        lambda L=L, c=c, phase=phase,
                        cand_carry=cand_carry, roles=roles, F=F,
                        target=target: add(
                            L, c, phase, cand_carry, roles, F,
                            links=L.cites(target)))


def retire_probes():
    """Retire link against in-progress and pending targets, all phases
    for the retiring fact itself."""
    specs = [
        ("inprogress", 0, "begin"),
        ("pending_instant", 1, "instant"),
        ("pending_begin", 1, "begin"),
        ("pending_sample", 1, "sample"),
        ("establishment", 0, "instant"),
        ("reading", 0, "sample"),
    ]
    for F in (0, 1):
        for S in (0, 1):
            for R, rel in enumerate(REL):
                for spec_name, M, tphase in specs:
                    c = cell(F, S, M, R, 0)
                    for phase in PHASES:
                        L, carry, roles = make(F, S, rel)
                        target, out = add(L, c, tphase, carry, roles, F)
                        assert out == "accepted", (c, tphase, out)
                        cand_carry = reuse(L, carry, target)
                        links = [{
                            "kind": "retire", "path": f"{target}.0",
                            "back": L.cur() + 1 - target,
                        }]
                        record(
                            "retire", F, S, rel, c, tphase, c, phase,
                            "retire",
                            f"retire link cites {spec_name}; retiring "
                            "fact phase varies",
                            L, target,
                            lambda L=L, c=c, phase=phase,
                            cand_carry=cand_carry, roles=roles, F=F,
                            links=links: add(
                                L, c, phase, cand_carry, roles, F,
                                links=links))


def cross_frame_probes():
    """Candidate in opposite frame citing establishment/begin/pending."""
    specs = [
        ("establishment", 0, 0, "instant"),
        ("begin", 0, 0, "begin"),
        ("pending", 1, 0, "instant"),
    ]
    for F in (0, 1):
        for S in (0, 1):
            for R, rel in enumerate(REL):
                for spec_name, M, D, tphase in specs:
                    target_c = cell(F, S, M, R, D)
                    for cand_D in (0, 1):
                        cand_c = cell(1 - F, S, M, R, cand_D)
                        for phase in PHASES:
                            L, carry, roles = make(F, S, rel)
                            target, out = add(L, target_c, tphase, carry,
                                              roles, F)
                            assert out == "accepted", out
                            cand_carry = reuse(L, carry, target)
                            record(
                                "cross_frame", F, S, rel, target_c, tphase,
                                cand_c, phase, "cites",
                                f"candidate frame {1 - F} cites "
                                f"{spec_name} in frame {F}",
                                L, target,
                                lambda L=L, cand_c=cand_c, phase=phase,
                                cand_carry=cand_carry, roles=roles, F=F,
                                target=target: add(
                                    L, cand_c, phase, cand_carry, roles,
                                    1 - F, links=L.cites(target)))


def mismatch_carry(L, rel, S, base_carry, field):
    carry = copy.deepcopy(base_carry)
    roles = "".join(r for r in "sokm" if r in carry)
    if field == "s":
        if rel == "may":
            carry["s"] = {"reg": L.alice}
        elif rel == "to":
            carry["s"] = {"new": True, "kind": 7 if S else 4}
        else:
            carry["s"] = {"new": True, "kind": 7 if S else 5}
    elif field == "o":
        carry["o"] = {"new": True, "kind": 4 if rel == "to" else 1}
        if "o" not in roles:
            roles += "o"
    elif field == "k":
        if rel == "may":
            carry["k"] = ["grant"]
        elif rel == "to":
            carry["k"] = {"new": True, "kind": 6}
        else:
            carry["k"] = {"new": True, "kind": 5}
        if "k" not in roles:
            roles = "".join(r for r in "sokm" if r in carry)
    elif field == "m":
        if rel == "to":
            carry["m"] = {"steps": 9}
        elif rel == "is":
            carry["m"] = {"str": "other"}
        elif rel == "in":
            carry["m"] = {"new": True, "kind": 5}
        else:
            carry["m"] = {"steps": 1}
        roles = "".join(r for r in "sokm" if r in carry)
    return carry, roles


def mismatch_probes():
    """Identity mismatch on end/sample/settle/undo. S=0 and S=1,
    both frames, all relations; src mismatch for reported."""
    scenarios = [
        # family, target M, target phase, candidate M, candidate D, phase
        ("mismatch_end", 0, "begin", 0, 0, "end"),
        ("mismatch_sample_begin", 0, "begin", 0, 0, "sample"),
        ("mismatch_settle", 1, "instant", 0, 0, "instant"),
        ("mismatch_undo", 0, "instant", 0, 1, "instant"),
        ("mismatch_sample_undo", 0, "instant", 0, 1, "sample"),
    ]
    for F in (0, 1):
        for S in (0, 1):
            for R, rel in enumerate(REL):
                for family, tM, tphase, cM, cD, phase in scenarios:
                    target_c = cell(F, S, tM, R, 0)
                    cand_c = cell(F, S, cM, R, cD)
                    for field in ("s", "o", "k", "m", "src"):
                        if field == "src" and not F:
                            continue
                        L, carry, roles = make(F, S, rel)
                        target, out = add(L, target_c, tphase, carry,
                                          roles, F)
                        assert out == "accepted", out
                        base = reuse(L, carry, target)
                        if field == "src":
                            cand_carry, cand_roles = base, roles
                            src = L.owner
                        else:
                            cand_carry, cand_roles = mismatch_carry(
                                L, rel, S, base, field)
                            src = None
                        record(
                            family, F, S, rel, target_c, tphase, cand_c,
                            phase, "cites",
                            f"candidate {field} differs from cited entry",
                            L, target,
                            lambda L=L, cand_c=cand_c, phase=phase,
                            cand_carry=cand_carry, cand_roles=cand_roles,
                            F=F, target=target, src=src: add(
                                L, cand_c, phase, cand_carry, cand_roles, F,
                                links=L.cites(target), src=src))


def after_done_probes():
    """Begin/end completed, then candidate citing the begin; also
    undo of a separate establishment after an interval completed."""
    for F in (0, 1):
        for S in (0, 1):
            for R, rel in enumerate(REL):
                c = cell(F, S, 0, R, 0)
                for phase in PHASES:
                    L, carry, roles = make(F, S, rel)
                    begin, out = add(L, c, "begin", carry, roles, F)
                    assert out == "accepted", out
                    cand_carry = reuse(L, carry, begin)
                    end, out = add(L, c, "end", cand_carry, roles, F,
                                   links=L.cites(begin))
                    assert out == "accepted", out
                    record(
                        "after_done", F, S, rel, c, "begin", c, phase,
                        "cites",
                        "begin/end completed; candidate cites done begin",
                        L, begin,
                        lambda L=L, c=c, phase=phase,
                        cand_carry=cand_carry, roles=roles, F=F,
                        begin=begin: add(
                            L, c, phase, cand_carry, roles, F,
                            links=L.cites(begin)))



def pending_same_candidate_probes():
    """Pending target, candidate at same M1 D0 position citing it.
    Generic same-act citation may apply an instant effect while the
    pending item remains live and settleable."""
    for F in (0, 1):
        for S in (0, 1):
            for R, rel in enumerate(REL):
                c = cell(F, S, 1, R, 0)
                settle_c = cell(F, S, 0, R, 0)
                for target_phase in ("instant", "begin", "sample"):
                    for phase in PHASES:
                        L, carry, roles = make(F, S, rel)
                        target, out = add(L, c, target_phase, carry, roles, F)
                        assert out == "accepted", out
                        cand_carry = reuse(L, carry, target)
                        record(
                            "pending_same_candidate", F, S, rel, c,
                            target_phase, c, phase, "cites",
                            "candidate same pending position cites pending "
                            "target; follow-up instant settlement",
                            L, target,
                            lambda L=L, c=c, phase=phase,
                            cand_carry=cand_carry, roles=roles, F=F,
                            target=target: add(
                                L, c, phase, cand_carry, roles, F,
                                links=L.cites(target)),
                            followup_fn=lambda L=L, settle_c=settle_c,
                            cand_carry=cand_carry, roles=roles, F=F,
                            target=target: add(
                                L, settle_c, "instant", cand_carry, roles, F,
                                links=L.cites(target)))


def terminal_candidate_probes():
    """Candidate citing done/settled/retired/undone items."""
    for F in (0, 1):
        for S in (0, 1):
            for R, rel in enumerate(REL):
                base_c = cell(F, S, 0, R, 0)
                pending_c = cell(F, S, 1, R, 0)
                undo_c = cell(F, S, 0, R, 1)
                for terminal in ("done", "settled", "retired", "undone"):
                    for cand_D, phase in [(0, "sample"), (0, "end"),
                                          (0, "begin"), (0, "instant"),
                                          (1, "sample"), (1, "instant")]:
                        L, carry, roles = make(F, S, rel)
                        if terminal == "done":
                            target, out = add(L, base_c, "begin", carry,
                                              roles, F)
                            assert out == "accepted", out
                            cand_carry = reuse(L, carry, target)
                            _, out = add(L, base_c, "end", cand_carry, roles,
                                         F, links=L.cites(target))
                            assert out == "accepted", out
                            target_c, target_phase = base_c, "begin"
                        elif terminal in ("settled", "retired"):
                            target, out = add(L, pending_c, "instant", carry,
                                              roles, F)
                            assert out == "accepted", out
                            cand_carry = reuse(L, carry, target)
                            if terminal == "settled":
                                _, out = add(L, base_c, "instant",
                                             cand_carry, roles, F,
                                             links=L.cites(target))
                            else:
                                links = [{"kind": "retire",
                                          "path": f"{target}.0",
                                          "back": L.cur() + 1 - target}]
                                _, out = add(L, pending_c, "instant",
                                             cand_carry, roles, F,
                                             links=links)
                            assert out == "accepted", out
                            target_c, target_phase = pending_c, "instant"
                        else:
                            target, out = add(L, base_c, "instant", carry,
                                              roles, F)
                            assert out == "accepted", out
                            cand_carry = reuse(L, carry, target)
                            _, out = add(L, undo_c, "instant", cand_carry,
                                         roles, F, links=L.cites(target))
                            assert out == "accepted", out
                            target_c, target_phase = base_c, "instant"
                        cand_c = cell(F, S, 0, R, cand_D)
                        record(
                            "terminal_candidate", F, S, rel, target_c,
                            target_phase, cand_c, phase, "cites",
                            f"candidate cites {terminal} item",
                            L, target,
                            lambda L=L, cand_c=cand_c, phase=phase,
                            cand_carry=cand_carry, roles=roles, F=F,
                            target=target: add(
                                L, cand_c, phase, cand_carry, roles, F,
                                links=L.cites(target)))


def other_side_and_settlement_actor_probes():
    """O flip is lawful exactly when the other party records a
    settlement; other-side citation of an establishment is measured
    separately. Instant phase only; phase pattern is in other families."""
    for F in (0, 1):
        for S in (0, 1):
            for R, rel in enumerate(REL):
                # Settlement: pending O0 by owner.
                pending_c = cell(F, S, 1, R, 0)
                for cand_O, other_actor in [(0, False), (1, True),
                                            (0, True), (1, False)]:
                    L, carry, roles = make(F, S, rel)
                    target, out = add(L, pending_c, "instant", carry,
                                      roles, F)
                    assert out == "accepted", out
                    cand_carry = reuse(L, carry, target)
                    cand_c = cell(F, S, 0, R, 0, O=cand_O)
                    rec = L.alice if other_actor else L.owner
                    record(
                        "settlement_actor", F, S, rel, pending_c, "instant",
                        cand_c, "instant", "cites",
                        f"settlement O={cand_O} recorded by "
                        f"{'other party' if other_actor else 'same party'}",
                        L, target,
                        lambda L=L, cand_c=cand_c, cand_carry=cand_carry,
                        roles=roles, F=F, target=target, rec=rec: add(
                            L, cand_c, "instant", cand_carry, roles, F,
                            links=L.cites(target), rec=rec))
                # Other-side establishment citation.
                base_c = cell(F, S, 0, R, 0)
                for cand_O, other_actor in [(0, False), (1, True),
                                            (0, True), (1, False)]:
                    L, carry, roles = make(F, S, rel)
                    target, out = add(L, base_c, "instant", carry, roles, F)
                    assert out == "accepted", out
                    cand_carry = reuse(L, carry, target)
                    cand_c = cell(F, S, 0, R, 0, O=cand_O)
                    rec = L.alice if other_actor else L.owner
                    record(
                        "other_side_candidate", F, S, rel, base_c, "instant",
                        cand_c, "instant", "cites",
                        f"establishment citation O={cand_O} recorded by "
                        f"{'other party' if other_actor else 'same party'}",
                        L, target,
                        lambda L=L, cand_c=cand_c, cand_carry=cand_carry,
                        roles=roles, F=F, target=target, rec=rec: add(
                            L, cand_c, "instant", cand_carry, roles, F,
                            links=L.cites(target), rec=rec))


def add_entry(L, facts):
    items, _, _ = stream.w.read_log(L.data)
    upd = L.data + stream.w.encode([
        {"control": "segment", "prev": items[-1]["chain"]},
        {"entry": facts}, {"control": "seal"}])
    status, kernel = stream.replay_kernel(upd, L.policy)
    assert status["status"] == "complete", status
    pos = stream.w.read_log(upd)[1][-1]["pos"]
    verdict = kernel.verdicts[pos]
    L.data = upd
    return pos, ("accepted" if verdict.accepted
                 else f"refused {verdict.code}")


def compound_probes():
    """Target and candidate as facts 0 and 1 of one compound entry.
    Kernel items are keyed by entry position, so this tests whether
    intra-entry pairing sees the first fact as an item."""
    specs = [
        ("begin_end", 0, "begin", 0, 0, "end"),
        ("begin_sample", 0, "begin", 0, 0, "sample"),
        ("begin_instant", 0, "begin", 0, 0, "instant"),
        ("instant_undo", 0, "instant", 0, 1, "instant"),
        ("instant_sample_undo", 0, "instant", 0, 1, "sample"),
        ("pending_settle", 1, "instant", 0, 0, "instant"),
        ("pending_begin_settle", 1, "begin", 0, 0, "instant"),
        ("pending_begin_end", 1, "begin", 1, 0, "end"),
        ("pending_sample_settle", 1, "sample", 0, 0, "instant"),
    ]
    for F in (0, 1):
        for S in (0, 1):
            for R, rel in enumerate(REL):
                for name, tM, tphase, cM, cD, phase in specs:
                    target_c = cell(F, S, tM, R, 0)
                    cand_c = cell(F, S, cM, R, cD)
                    L, carry, roles = make(F, S, rel)
                    cand_carry = {
                        r: ({"back": 0, "fact": 0, "role": r}
                            if isinstance(v, dict) and v.get("new")
                            else copy.deepcopy(v))
                        for r, v in carry.items()
                    }
                    target_fact = fact(
                        target_c, roles, carry, {"reg": L.owner},
                        phase=tphase, extras=extras(F, L))
                    cand_fact = fact(
                        cand_c, roles, cand_carry, {"reg": L.owner},
                        phase=phase, extras=extras(F, L),
                        links=[{"kind": "cites", "back": 0, "fact": 0}])
                    target_pos = L.cur() + 1
                    record(
                        "compound_pairing", F, S, rel, target_c, tphase,
                        cand_c, phase, "cites",
                        f"compound entry {name}: fact1 cites fact0",
                        L, target_pos,
                        lambda L=L, facts=[target_fact, cand_fact]:
                        add_entry(L, facts))



def compound_target_fact_probes():
    """Candidate cites fact 0 or fact 1 of a compound entry. Kernel
    items are keyed by entry position only, so the fact index in the
    link path may not select the item the writer named."""
    specs = [
        ("begin_then_instant_end", 0, "begin", 0, "instant", 0, "end"),
        ("instant_then_begin_end", 0, "instant", 0, "begin", 0, "end"),
        ("pending_then_instant_settle", 1, "instant", 0, "instant", 0,
         "instant"),
        ("instant_then_undo_sample_undo", 0, "instant", 0, "instant", 1,
         "sample"),
    ]
    for F in (0, 1):
        for S in (0, 1):
            for R, rel in enumerate(REL):
                for name, m0, phase0, m1, phase1, cand_D, cand_phase in specs:
                    # Fact 1 c: same as fact 0 except undo scenario,
                    # where fact 1 is the D1 undo of fact 0 and cannot
                    # cite it intra-entry, so it is a second instant
                    # establishment instead.
                    c0 = cell(F, S, m0, R, 0)
                    c1 = cell(F, S, m1, R, 0)
                    cand_c = cell(F, S, 0, R, cand_D)
                    for fact_index in (0, 1):
                        L, carry, roles = make(F, S, rel)
                        carry1 = {
                            r: ({"back": 0, "fact": 0, "role": r}
                                if isinstance(v, dict) and v.get("new")
                                else copy.deepcopy(v))
                            for r, v in carry.items()
                        }
                        facts = [
                            fact(c0, roles, carry, {"reg": L.owner},
                                 phase=phase0, extras=extras(F, L)),
                            fact(c1, roles, carry1, {"reg": L.owner},
                                 phase=phase1, extras=extras(F, L)),
                        ]
                        pos, out = add_entry(L, facts)
                        assert out == "accepted", (name, out)
                        cand_carry = reuse(L, carry, pos)
                        links = [{
                            "kind": "cites",
                            "path": f"{pos}.{fact_index}",
                            "back": L.cur() + 1 - pos,
                            "fact": fact_index,
                        }]
                        record(
                            "compound_target_fact", F, S, rel, c0, phase0,
                            cand_c, cand_phase, "cites",
                            f"{name}; candidate cites compound fact "
                            f"{fact_index}",
                            L, pos,
                            lambda L=L, cand_c=cand_c,
                            cand_phase=cand_phase,
                            cand_carry=cand_carry, roles=roles, F=F,
                            links=links: add(
                                L, cand_c, cand_phase, cand_carry, roles, F,
                                links=links))


def move_probes():
    """Decoded move-record equivalents: sigma/mu/mu+sigma/nu against
    pending and establishment targets in each phase. Phase inherited."""
    specs = [
        ("pending_instant", 1, "instant", ["sigma"]),
        ("pending_begin", 1, "begin", ["sigma"]),
        ("pending_sample", 1, "sample", ["sigma"]),
        ("pending_instant", 1, "instant", ["mu"]),
        ("pending_begin", 1, "begin", ["mu"]),
        ("pending_instant", 1, "instant", ["mu", "sigma"]),
        ("pending_begin", 1, "begin", ["mu", "sigma"]),
        ("pending_sample", 1, "sample", ["mu", "sigma"]),
        ("establishment", 0, "instant", ["mu"]),
        ("begin", 0, "begin", ["mu"]),
        ("reading", 0, "sample", ["mu"]),
        ("pending_instant", 1, "instant", ["nu", "sigma"]),
    ]
    for F in (0, 1):
        for S in (0, 1):
            for R, rel in enumerate(REL):
                for spec_name, M, tphase, moves in specs:
                    target_c = cell(F, S, M, R, 0)
                    cand_c = target_c
                    if "mu" in moves:
                        cand_c ^= 1
                    if "nu" in moves:
                        cand_c ^= 8
                    if "sigma" in moves:
                        cand_c &= ~16
                    L, carry, roles = make(F, S, rel)
                    target, out = add(L, target_c, tphase, carry, roles, F)
                    assert out == "accepted", out
                    kernel = kern(L)
                    target_item = kernel.items[target]
                    decoded = copy.deepcopy(target_item.fact)
                    decoded["c"] = cand_c
                    decoded["phase"] = tphase
                    decoded["move"] = list(moves)
                    decoded["cites"] = f"{target}.0"
                    decoded["links"] = [{
                        "kind": "cites", "path": f"{target}.0"}]
                    decoded.setdefault("extras", {})
                    decoded["extras"]["rec"] = {"reg": L.owner}
                    if F:
                        decoded["extras"]["src"] = {"reg": L.alice}
                    next_pos = L.cur() + 1

                    def candidate_fn(kernel=kernel, decoded=decoded,
                                     next_pos=next_pos):
                        verdict = kernel.submit(
                            {"pos": next_pos, "facts": [decoded]})
                        return next_pos, (
                            "accepted" if verdict.accepted
                            else f"refused {verdict.code}")

                    # record() replays L.data for snapshots; for move
                    # rows the mutated kernel is the evidence, so patch
                    # snapshots by recording manually through record()
                    # with a kernel-backed shim: temporarily replace
                    # kern() result via closure is complex, so instead
                    # capture before/after here and append directly.
                    before_kind, before_state = item_desc(kernel, target)
                    before_effect = snapshot(kernel, rel)
                    try:
                        candidate_pos, verdict = candidate_fn()
                    except Exception as exc:
                        candidate_pos = None
                        verdict = f"CRASH {type(exc).__name__}: {exc}"
                    after_kind, after_state = item_desc(kernel, target)
                    after_effect = snapshot(kernel, rel)
                    cand_item = kernel.items.get(candidate_pos) \
                        if candidate_pos else None
                    ROWS.append({
                        "probe_id": f"PP-{len(ROWS) + 1:04d}",
                        "family": "move_record",
                        "frame": "reported" if F else "enacted",
                        "class": "resource" if S else "record",
                        "relation": rel,
                        "target_c": target_c,
                        "target_phase": tphase,
                        "candidate_c": cand_c,
                        "candidate_phase": tphase,
                        "link": "move:" + "+".join(moves),
                        "setup": f"decoded move equivalent cites "
                                 f"{spec_name}; phase inherited",
                        "verdict": verdict,
                        "target_kind_before": before_kind,
                        "target_state_before": before_state,
                        "target_kind_after": after_kind,
                        "target_state_after": after_state,
                        "candidate_kind": cand_item.kind if cand_item else "",
                        "candidate_link": (cand_item.link or "")
                        if cand_item else "",
                        "effect_changed": str(
                            before_effect != after_effect).lower(),
                        "effect_before": before_effect,
                        "effect_after": after_effect,
                        "followup_verdict": "",
                        "followup_target_state": "",
                        "followup_effect_changed": "",
                        "note": "direct decoded-entry kernel submission; "
                                "wire phase inheritance per "
                                "stream_wire._effective",
                    })


def seal_probe():
    """Begin in one sealed segment, end in a later segment. The Log
    harness seals every append, so every begin/end row already crosses
    seals; record one explicit row per relation/frame."""
    for F in (0, 1):
        for R, rel in enumerate(REL):
            c = cell(F, 0, 0, R, 0)
            L, carry, roles = make(F, 0, rel)
            begin, out = add(L, c, "begin", carry, roles, F)
            assert out == "accepted", out
            cand_carry = reuse(L, carry, begin)
            record(
                "across_seals", F, 0, rel, c, "begin", c, "end", "cites",
                "begin and end in separate sealed segments",
                L, begin,
                lambda L=L, c=c, cand_carry=cand_carry, roles=roles,
                F=F, begin=begin: add(
                    L, c, "end", cand_carry, roles, F,
                    links=L.cites(begin)))


def summarise():
    by_family = {}
    for row in ROWS:
        by_family.setdefault(row["family"], Counter())[row["verdict"]] += 1
    anomalies = {
        "pending_begin_end_603": sum(
            1 for r in ROWS if r["family"] == "pending_settle"
            and r["target_phase"] == "begin"
            and r["candidate_phase"] == "end"
            and r["verdict"] == "refused 603"),
        "pending_begin_end_total": sum(
            1 for r in ROWS if r["family"] == "pending_settle"
            and r["target_phase"] == "begin"
            and r["candidate_phase"] == "end"),
        "settle_begin_sample_accepted_no_effect": sum(
            1 for r in ROWS if r["family"] == "pending_settle"
            and r["candidate_phase"] in ("begin", "sample")
            and r["verdict"] == "accepted"
            and r["target_state_after"] == "settled"
            and r["effect_changed"] == "false"),
        "sample_undo_accepted_no_effect": sum(
            1 for r in ROWS
            if r["family"] == "establishment_candidate"
            and r["candidate_phase"] == "sample"
            and int(r["candidate_c"]) & 1
            and r["verdict"] == "accepted"
            and r["target_state_after"] == "undone"
            and r["effect_changed"] == "false"),
        "begin_undo_accepted_no_effect": sum(
            1 for r in ROWS
            if r["family"] == "establishment_candidate"
            and r["candidate_phase"] == "begin"
            and int(r["candidate_c"]) & 1
            and r["verdict"] == "accepted"
            and r["target_state_after"] == "undone"
            and r["effect_changed"] == "false"),
        "m1d1_accepted": sum(
            1 for r in ROWS if r["family"] == "pending_reverse"
            and r["verdict"] == "accepted"),
        "m1d1_total": sum(
            1 for r in ROWS if r["family"] == "pending_reverse"),
        "cross_frame_accepted": sum(
            1 for r in ROWS if r["family"] == "cross_frame"
            and r["verdict"] == "accepted"),
        "cross_frame_total": sum(
            1 for r in ROWS if r["family"] == "cross_frame"),
        "end_mismatch_accepted": sum(
            1 for r in ROWS if r["family"] == "mismatch_end"
            and r["verdict"] == "accepted"),
        "end_mismatch_total": sum(
            1 for r in ROWS if r["family"] == "mismatch_end"),
        "instant_cites_begin_then_end_both_accepted": sum(
            1 for r in ROWS if r["family"] == "begin_candidate"
            and r["candidate_phase"] == "instant"
            and r["verdict"] == "accepted"
            and r["followup_verdict"] == "accepted"),
        "crashes": sum(
            1 for r in ROWS if r["verdict"].startswith("CRASH")),
    }
    return {
        "probes": len(ROWS),
        "by_family_verdict": {
            fam: dict(sorted(counter.items()))
            for fam, counter in sorted(by_family.items())
        },
        "anomalies": anomalies,
    }


def write_outputs(summary):
    DATA.mkdir(parents=True, exist_ok=True)
    fields = list(ROWS[0])
    with open(DATA / "probes.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(ROWS)
    # Pairing matrix: target phase x candidate phase for the three
    # citation families, verdict counts.
    matrix = {}
    for row in ROWS:
        if row["family"] not in ("begin_candidate",
                                 "establishment_candidate",
                                 "pending_settle"):
            continue
        key = (row["family"], row["target_phase"],
               row["candidate_phase"], row["verdict"])
        matrix[key] = matrix.get(key, 0) + 1
    with open(DATA / "pairing-matrix.csv", "w", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["family", "target_phase", "candidate_phase",
                         "verdict", "count"])
        for key in sorted(matrix):
            writer.writerow([*key, matrix[key]])
    with open(DATA / "summary.json", "w") as f:
        json.dump(summary, f, indent=2, sort_keys=True)
        f.write("\n")


def main():
    lone_probes()
    begin_candidate_probes()
    establishment_candidate_probes()
    pending_settle_probes()
    pending_reverse_probes()
    retire_probes()
    cross_frame_probes()
    mismatch_probes()
    after_done_probes()
    pending_same_candidate_probes()
    terminal_candidate_probes()
    other_side_and_settlement_actor_probes()
    compound_probes()
    compound_target_fact_probes()
    move_probes()
    seal_probe()
    summary = summarise()
    write_outputs(summary)
    print(json.dumps(summary, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
