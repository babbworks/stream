"""Reader A/B discriminator: IN/IS/MAY/TO as typed guarded rewrites,
plus the recursive-delegation example.

Stage D prep, local only. Python stdlib only. No GitHub writes.
Does not modify reader_a.py / reader_b.py / transcript.py /
test_readers.py / run_readers.py: the discriminating machinery lives
entirely in this file (subclasses) plus rewrites.py (spec data).

Sources: note 19 §3-§4, note 12 §4 + BKL-03, note 18 §8-§9, note 15 §5,
note 16 §4-§5 (all at babbworks/stream main 5d18970).

Design
------
* The four rewrites are entered through module-level functions
  (do_rewrite_in / _is / _may / _to) that work on either reader
  through its public interface (holds / invoke / base). Each function
  does typed-operand validation first, then the spec's named guards in
  order, then commits through the reader's own invoke path.
* The new actions the rewrites need (detach, supersede, withdraw,
  revoke, delegate, move_via_delegation) are implemented as
  _act_* handlers on two subclasses, DiscReaderA and DiscReaderB,
  admitted through the normal propose/activate path via bundles RW
  and DL (rewrites.py). No reader core code is touched.
* `can` (recursive delegation) is the centrepiece:
    - A: admitted as the two positive rules can-base / can-deleg
      (rewrites.py), derived by least-fixed-point closure.
    - B: refused as rules, translated to the supplied `delegation-walk`
      derived definition; evaluated by walking the delegatee's single
      delegator slot toward a root grant. The walk re-checks scope
      nesting and strictly decreasing depth at query time; A's rules
      re-check scope but NOT depth (note 15 rules carry no arithmetic).
* Reader B keeps delegate edges in a derived index (delegate_slot),
  rebuilt from base after every accepted invoke — the same
  index-vs-view shape as its parent_slot (note 18 §6).

Run: python3 discriminator.py  (writes discriminator-log.txt)
Test: python3 test_discriminator.py
"""

from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent

from transcript import BUNDLES, TRANSCRIPT  # noqa: E402
from rewrites import (  # noqa: E402
    KIND_TYPES, MAX_DELEG_DEPTH, install_bundles,
)
from reader_a import ReaderA  # noqa: E402
from reader_a import EvaluationLimit as ALimit  # noqa: E402
from reader_a import Refusal as ARefusal  # noqa: E402
from reader_b import ReaderB  # noqa: E402
from reader_b import EvaluationLimit as BLimit  # noqa: E402
from reader_b import Refusal as BRefusal  # noqa: E402

install_bundles()

REFUSALS = (ARefusal, BRefusal)
LIMITS = (ALimit, BLimit)


# ---------------------------------------------------------------------------
# Shared guard helpers (base scans + holds; same code, both readers)
# ---------------------------------------------------------------------------

def live_grant_scopes(reader, holder, action):
    """Scopes of live root grants held by `holder` for `action`.
    A stores grant(g, holder, action, scope, remaining); B stores
    one_use_grant(holder, action, scope). Both shapes are read here."""
    scopes = []
    for _oid, (pred, tup) in reader.base.items():
        if pred == "grant" and len(tup) == 5:
            _g, h, a, scope, _r = tup
            if h == holder and a == action:
                scopes.append(scope)
        elif pred == "one_use_grant":
            h, a, scope = tup
            if h == holder and a == action:
                scopes.append(scope)
    return scopes


def authority_depth(reader, holder, action, scope):
    """Remaining delegation depth `holder` can confer for (action, scope).
    A live root grant covering the scope confers MAX_DELEG_DEPTH; a live
    delegate edge conferring a scope that contains the requested scope
    confers the edge's depth. 0 means no authority for this scope.
    This is a guard helper (a base scan), not the `can` derivation: the
    caller must also check can(holder, action, scope) itself."""
    best = 0
    for sc in live_grant_scopes(reader, holder, action):
        if reader.holds("within", (scope, sc)):
            best = max(best, MAX_DELEG_DEPTH)
    for _oid, (pred, tup) in reader.base.items():
        if pred == "delegate":
            _q, p, a, sc, d = tup
            if p == holder and a == action and \
                    reader.holds("within", (scope, sc)):
                best = max(best, d)
    return best


def _live_says(reader, subject, kind):
    """Live says occurrences for (subject, kind): [(occ, tuple)]."""
    return [(oid, tup) for oid, (pred, tup) in reader.base.items()
            if pred == "says" and tup[1] == subject and tup[2] == kind]


# ---------------------------------------------------------------------------
# Reader A with rewrites: `can` via closure; handlers as data-admitted rules
# ---------------------------------------------------------------------------

class DiscReaderA(ReaderA):
    """Reader A + the RW/DL actions. `can` needs no new code: once the
    DL bundle is active, holds("can", ...) derives it by closure."""

    def can(self, principal, action, scope):
        return self.holds("can", (principal, action, scope))

    def explain_can(self, principal, action, scope):
        return self.explain("can", (principal, action, scope))

    # -- RW actions: IN out / IS out / MAY out ------------------------------
    def _act_detach(self, args, caller):
        tup = self._live_occ(args["parent_occ"], "parent")
        return [], [args["parent_occ"]]

    def _act_supersede(self, args, caller):
        tup = self._live_occ(args["target_occ"], "says")
        _old_caller, subj, kind, old_val = tup
        if args.get("subject", subj) != subj or args.get("kind", kind) != kind:
            raise ARefusal("supersede_mismatch", "guard:named-target",
                           f"target occurrence is says for ({subj},{kind}), "
                           f"not ({args.get('subject')},{args.get('kind')})")
        if args["value"] == old_val:
            raise ARefusal("supersede_no_change", "guard:value-differs",
                           "superseding value equals the target's value")
        return [("says", (caller, subj, kind, args["value"]))], [args["target_occ"]]

    def _act_withdraw(self, args, caller):
        self._live_occ(args["target_occ"], "says")
        return [], [args["target_occ"]]

    def _act_revoke(self, args, caller):
        _g, holder, _a, _s, _r = self._live_occ(args["grant_occ"], "grant")
        if caller != "C0" and not self.holds("binding_verified", (holder, caller)):
            raise ARefusal("caller_not_bound", "guard:binding_verified",
                           f"caller {caller} has no verified binding for "
                           f"holder {holder}")
        return [], [args["grant_occ"]]

    # -- DL actions: delegation ----------------------------------------------
    def _act_delegate(self, args, caller):
        q, p = args["delegator"], args["delegatee"]
        action, scope, depth = args["action"], args["scope"], args["depth"]
        if not self.holds("binding_verified", (q, caller)):
            raise ARefusal("caller_not_bound", "guard:binding_verified",
                           f"caller {caller} has no verified binding for "
                           f"delegator {q}")
        if not self.holds("principal", (q,)):
            raise ARefusal("delegator_not_principal", "guard:principal",
                           f"delegator {q} is not a principal")
        if not self.holds("entity", (p,)):
            raise ARefusal("unknown_delegatee", "guard:entity-exists",
                           f"delegatee {p} is not an entity")
        if not self.holds("boundary", (scope,)):
            raise ARefusal("unknown_scope", "guard:boundary-exists",
                           f"scope {scope} is not a boundary")
        if action not in self.actions:
            raise ARefusal("action_not_active", "guard:active-action",
                           f"action {action} is not active")
        if not self.holds("can", (q, action, scope)):
            raise ARefusal("delegator_not_authorized",
                           "guard:delegator-authorized",
                           f"delegator {q} holds no can({q},{action},{scope})")
        if not isinstance(depth, int) or not 1 <= depth < MAX_DELEG_DEPTH:
            raise ARefusal("bad_depth", "guard:depth-decreases",
                           f"depth {depth} is outside 1..{MAX_DELEG_DEPTH - 1}")
        if depth >= authority_depth(self, q, action, scope):
            raise ARefusal("bad_depth", "guard:depth-decreases",
                           f"depth {depth} does not strictly decrease the "
                           f"delegator's remaining depth "
                           f"{authority_depth(self, q, action, scope)}")
        return [("delegate", (q, p, action, scope, depth))], []

    def _act_move_via_delegation(self, args, caller):
        actor = args["actor"]
        if not self.holds("binding_verified", (actor, caller)):
            raise ARefusal("caller_not_bound", "guard:binding_verified",
                           f"caller {caller} has no verified binding for "
                           f"actor {actor}")
        if not self.holds("principal", (actor,)):
            raise ARefusal("actor_not_principal", "guard:principal",
                           f"actor {actor} is not a principal")
        q, p, action, scope, _d = self._live_occ(args["delegate_occ"], "delegate")
        if p != actor:
            raise ARefusal("delegatee_mismatch", "guard:delegate",
                           f"delegate occurrence names delegatee {p}, "
                           f"not {actor}")
        if action != "move":
            raise ARefusal("delegate_action_mismatch", "guard:delegate",
                           f"delegate occurrence names action {action}, "
                           f"not move")
        if not self.holds("can", (actor, "move", scope)):
            raise ARefusal("not_authorized_via_delegation", "guard:can",
                           f"can({actor},move,{scope}) does not hold")
        parent_tup = self._live_occ(args["parent_occ"], "parent")
        item, old, target = args["item"], args["old"], args["target"]
        if parent_tup != (item, old):
            raise ARefusal("parent_occ_mismatch", "guard:exact-parent",
                           f"occurrence #{args['parent_occ']} is "
                           f"{parent_tup}, not parent({item},{old})")
        for pred, tup, why in (
                ("entity", (item,), "item is not an entity"),
                ("boundary", (old,), "old is not a boundary"),
                ("boundary", (target,), "target is not a boundary"),
                ("boundary", (scope,), "scope is not a boundary")):
            if not self.holds(pred, tup):
                raise ARefusal("guard_operand", f"guard:{pred}-exists", why)
        if not self.holds("in", (item, scope)):
            raise ARefusal("item_outside_scope", "guard:scope",
                           f"item {item} is not inside scope {scope}")
        if not self.holds("within", (old, scope)):
            raise ARefusal("old_outside_scope", "guard:scope",
                           f"old parent {old} is not within scope {scope}")
        if not self.holds("within", (target, scope)):
            raise ARefusal("target_outside_scope", "guard:scope",
                           f"target {target} is not within scope {scope}")
        if item == target or old == target:
            raise ARefusal("distinct_operands", "guard:distinct",
                           "item/target and old/target must differ")
        if self.holds("in", (target, item)):
            raise ARefusal("cycle", "guard:no-cycle",
                           f"target {target} is inside item {item}")
        return [("parent", (item, target))], [args["parent_occ"],
                                              args["delegate_occ"]]


# ---------------------------------------------------------------------------
# Reader B with rewrites: `can` via delegation-walk; single-parent forest
# ---------------------------------------------------------------------------

class DiscReaderB(ReaderB):
    """Reader B + the RW/DL actions. `can` is evaluated by _can: a walk
    over the delegatee's single delegator slot toward a root grant.
    delegate_slot is a derived index of the delegate facts in base,
    rebuilt after every accepted invoke (same shape as parent_slot)."""

    def __init__(self):
        super().__init__()
        self.delegate_slot = {}   # (delegatee, action) -> (delegator, scope, depth, occ)
        self.delegate_conflicts = []  # duplicate-slot sightings (should stay empty)
        self.can_walk_steps = 0

    # -- derived index --------------------------------------------------------
    def _rebuild_delegate_slot(self):
        slot = {}
        for oid, (pred, tup) in sorted(self.base.items()):
            if pred != "delegate":
                continue
            q, p, a, scope, depth = tup
            key = (p, a)
            if key in slot:
                self.delegate_conflicts.append(
                    (key, slot[key][3], oid,
                     "second live delegate edge for one (delegatee, action)"))
                continue  # keep the earliest; the guard below must prevent this
            slot[key] = (q, scope, depth, oid)
        self.delegate_slot = slot

    def invoke(self, action_name, args, caller, key):
        res = super().invoke(action_name, args, caller, key)
        self._rebuild_delegate_slot()
        return res

    # -- `can` as a delegation-walk -------------------------------------------
    def holds(self, pred, tup):
        if pred == "can":
            return self._can(*tup)
        return super().holds(pred, tup)

    def _can(self, principal, action, scope):
        """Walk principal's delegator chain for `action` toward a root
        grant. At every visited node the root grant is checked BEFORE
        following the delegator slot (cycle-safe order: a 2-cycle
        Q<->P with Q holding a root grant terminates at Q's grant).
        At every edge: requested scope within edge scope; depth strictly
        increasing toward the root (edges confer strictly decreasing
        remaining depth outward, so walking inward depths must rise);
        the root grant's scope must contain the requested scope and the
        last edge depth must be < MAX_DELEG_DEPTH."""
        self.query_count += 1
        cur, prev_depth, visited = principal, None, set()
        steps = 0
        while True:
            steps += 1
            self.can_walk_steps += 1
            if steps > 64:
                raise BLimit("delegation chain bound exceeded")
            if cur in visited:
                raise BRefusal("cycle", "representation-invariant",
                               f"delegation chain of {principal} cycles "
                               f"at {cur}")
            visited.add(cur)
            for sc in live_grant_scopes(self, cur, action):
                if self.holds("within", (scope, sc)):
                    if prev_depth is not None and prev_depth >= MAX_DELEG_DEPTH:
                        return False
                    return True
            edge = self.delegate_slot.get((cur, action))
            if edge is None:
                return False
            q, edge_scope, depth, _occ = edge
            if not self.holds("within", (scope, edge_scope)):
                return False
            if prev_depth is not None and not depth > prev_depth:
                return False
            prev_depth = depth
            cur = q

    def can(self, principal, action, scope):
        return self._can(principal, action, scope)

    def explain_can(self, principal, action, scope):
        """Witness chain for can: the delegator chain walked, or a refusal."""
        if not self._can(principal, action, scope):
            return {"tuple": ("can", (principal, action, scope)),
                    "status": "not-derived"}
        chain, cur = [principal], principal
        while True:
            if live_grant_scopes(self, cur, action) and any(
                    self.holds("within", (scope, sc))
                    for sc in live_grant_scopes(self, cur, action)):
                break
            edge = self.delegate_slot.get((cur, action))
            if edge is None:
                break
            cur = edge[0]
            chain.append(cur)
        return {"tuple": ("can", (principal, action, scope)),
                "witness_chain": chain}

    # -- RW actions ------------------------------------------------------------
    def _act_detach(self, args, caller):
        self._live_occ(args["parent_occ"], "parent")
        return [], [args["parent_occ"]]

    def _act_supersede(self, args, caller):
        tup = self._live_occ(args["target_occ"], "says")
        _old_caller, subj, kind, old_val = tup
        if args.get("subject", subj) != subj or args.get("kind", kind) != kind:
            raise BRefusal("supersede_mismatch", "guard:named-target",
                           f"target occurrence is says for ({subj},{kind}), "
                           f"not ({args.get('subject')},{args.get('kind')})")
        if args["value"] == old_val:
            raise BRefusal("supersede_no_change", "guard:value-differs",
                           "superseding value equals the target's value")
        return [("says", (caller, subj, kind, args["value"]))], [args["target_occ"]]

    def _act_withdraw(self, args, caller):
        self._live_occ(args["target_occ"], "says")
        return [], [args["target_occ"]]

    def _act_revoke(self, args, caller):
        holder, _a, _s = self._live_occ(args["grant_occ"], "one_use_grant")
        if caller != "C0" and not self.holds("binding_verified", (holder, caller)):
            raise BRefusal("caller_not_bound", "guard:binding_verified",
                           f"caller {caller} has no verified binding for "
                           f"holder {holder}")
        return [], [args["grant_occ"]]

    # -- DL actions --------------------------------------------------------------
    def _act_delegate(self, args, caller):
        q, p = args["delegator"], args["delegatee"]
        action, scope, depth = args["action"], args["scope"], args["depth"]
        if not self.holds("binding_verified", (q, caller)):
            raise BRefusal("caller_not_bound", "guard:binding_verified",
                           f"caller {caller} has no verified binding for "
                           f"delegator {q}")
        if not self._principal(q):
            raise BRefusal("delegator_not_principal", "guard:principal",
                           f"delegator {q} is not a principal")
        if not self.holds("entity", (p,)):
            raise BRefusal("unknown_delegatee", "guard:entity-exists",
                           f"delegatee {p} is not an entity")
        if not self.holds("boundary", (scope,)):
            raise BRefusal("unknown_scope", "guard:boundary-exists",
                           f"scope {scope} is not a boundary")
        if action not in self.actions:
            raise BRefusal("action_not_active", "guard:active-action",
                           f"action {action} is not active")
        if not self._can(q, action, scope):
            raise BRefusal("delegator_not_authorized",
                           "guard:delegator-authorized",
                           f"delegator {q} holds no can({q},{action},{scope})")
        if not isinstance(depth, int) or not 1 <= depth < MAX_DELEG_DEPTH:
            raise BRefusal("bad_depth", "guard:depth-decreases",
                           f"depth {depth} is outside 1..{MAX_DELEG_DEPTH - 1}")
        if depth >= authority_depth(self, q, action, scope):
            raise BRefusal("bad_depth", "guard:depth-decreases",
                           f"depth {depth} does not strictly decrease the "
                           f"delegator's remaining depth "
                           f"{authority_depth(self, q, action, scope)}")
        # Single-parent delegation forest: one delegator per
        # (delegatee, action). A second delegator is a representation
        # refusal, not a domain-law refusal — B cannot represent it.
        if (p, action) in self.delegate_slot:
            raise BRefusal("multi_parent_delegation",
                           "representation:single-parent-delegation",
                           f"delegatee {p} already has a delegator for "
                           f"action {action} "
                           f"({self.delegate_slot[(p, action)][0]}); a "
                           f"second delegator has no covering derived "
                           f"definition")
        return [("delegate", (q, p, action, scope, depth))], []

    def _act_move_via_delegation(self, args, caller):
        actor = args["actor"]
        if not self.holds("binding_verified", (actor, caller)):
            raise BRefusal("caller_not_bound", "guard:binding_verified",
                           f"caller {caller} has no verified binding for "
                           f"actor {actor}")
        if not self._principal(actor):
            raise BRefusal("actor_not_principal", "guard:principal",
                           f"actor {actor} is not a principal")
        q, p, action, scope, _d = self._live_occ(args["delegate_occ"], "delegate")
        if p != actor:
            raise BRefusal("delegatee_mismatch", "guard:delegate",
                           f"delegate occurrence names delegatee {p}, "
                           f"not {actor}")
        if action != "move":
            raise BRefusal("delegate_action_mismatch", "guard:delegate",
                           f"delegate occurrence names action {action}, "
                           f"not move")
        if not self._can(actor, "move", scope):
            raise BRefusal("not_authorized_via_delegation", "guard:can",
                           f"can({actor},move,{scope}) does not hold")
        parent_tup = self._live_occ(args["parent_occ"], "parent")
        item, old, target = args["item"], args["old"], args["target"]
        if parent_tup != (item, old):
            raise BRefusal("parent_occ_mismatch", "guard:exact-parent",
                           f"occurrence #{args['parent_occ']} is "
                           f"{parent_tup}, not parent({item},{old})")
        for pred, tup, why in (
                ("entity", (item,), "item is not an entity"),
                ("boundary", (old,), "old is not a boundary"),
                ("boundary", (target,), "target is not a boundary"),
                ("boundary", (scope,), "scope is not a boundary")):
            if not self.holds(pred, tup):
                raise BRefusal("guard_operand", f"guard:{pred}-exists", why)
        if not self._in(item, scope):
            raise BRefusal("item_outside_scope", "guard:scope",
                           f"item {item} is not inside scope {scope}")
        if not self._within(old, scope):
            raise BRefusal("old_outside_scope", "guard:scope",
                           f"old parent {old} is not within scope {scope}")
        if not self._within(target, scope):
            raise BRefusal("target_outside_scope", "guard:scope",
                           f"target {target} is not within scope {scope}")
        if item == target or old == target:
            raise BRefusal("distinct_operands", "guard:distinct",
                           "item/target and old/target must differ")
        if self._in(target, item):
            raise BRefusal("cycle", "guard:no-cycle",
                           f"target {target} is inside item {item}")
        return [("parent", (item, target))], [args["parent_occ"],
                                              args["delegate_occ"]]


# ---------------------------------------------------------------------------
# Rewrite entry points (same code, both readers, via public interface)
# ---------------------------------------------------------------------------

def _refusal_for(reader):
    return ARefusal if isinstance(reader, DiscReaderA) else BRefusal


def do_rewrite_in(reader, op, subject, boundary, caller, key, parent_occ=None):
    """IN as a typed guarded rewrite. into -> attach; out -> detach."""
    Refusal = _refusal_for(reader)
    if not isinstance(subject, int) or not isinstance(boundary, int):
        raise Refusal("bad_operands", "guard:typed-operands",
                      "IN operands must be Refs (ints in this skeleton)")
    if not reader.holds("entity", (subject,)):
        raise Refusal("unknown_subject", "guard:subject-exists",
                      f"subject {subject} is not an entity")
    if not reader.holds("boundary", (boundary,)):
        raise Refusal("unknown_boundary", "guard:boundary-exists",
                      f"boundary {boundary} is not a boundary")
    if subject == boundary:
        raise Refusal("self_attach", "guard:distinct",
                      "subject and boundary must differ")
    if op == "into":
        if reader.holds("in", (subject, boundary)):
            raise Refusal("already_member", "guard:no-current-membership",
                          f"subject {subject} is already in {boundary}")
        if reader.holds("in", (boundary, subject)):
            raise Refusal("cycle", "guard:no-cycle",
                          f"boundary {boundary} is inside subject {subject}")
        return reader.invoke("attach", {"child": subject, "target": boundary},
                             caller, key)
    if op == "out":
        if parent_occ is None:
            found = [oid for oid, (pred, tup) in reader.base.items()
                     if pred == "parent" and tup == (subject, boundary)]
            if not found:
                raise Refusal("unmatched_close", "guard:matched-membership",
                              f"no live parent({subject},{boundary}) to close")
            parent_occ = found[0]
        return reader.invoke("detach", {"parent_occ": parent_occ}, caller, key)
    raise Refusal("bad_direction", "guard:typed-operands",
                  f"IN direction {op!r} is not into/out")


def do_rewrite_is(reader, op, subject, kind, value, caller, key, target_occ=None):
    """IS as a typed guarded rewrite. assert -> assert_claim (with the
    single-valued conflict guard); supersede/withdraw name their target."""
    Refusal = _refusal_for(reader)
    if not isinstance(subject, int) or not isinstance(kind, str):
        raise Refusal("bad_operands", "guard:typed-operands",
                      "IS operands must be (Ref, Kind, Value)")
    if kind not in KIND_TYPES:
        raise Refusal("unknown_kind", "guard:known-kind",
                      f"kind {kind!r} is not in the kind registry")
    if not reader.holds("entity", (subject,)):
        raise Refusal("unknown_subject", "guard:subject-exists",
                      f"subject {subject} is not an entity")
    if op == "assert":
        if KIND_TYPES[kind] == "single":
            for oid, tup in _live_says(reader, subject, kind):
                if tup[3] != value:
                    raise Refusal(
                        "conflicting_claim", "guard:single-value",
                        f"live claim #{oid} says ({subject},{kind}) = "
                        f"{tup[3]!r}, conflicting with {value!r}")
        return reader.invoke(
            "assert_claim",
            {"subject": subject, "kind": kind, "value": value}, caller, key)
    if op in ("supersede", "withdraw"):
        if target_occ is None:
            raise Refusal("unnamed_target", "guard:named-target",
                          f"{op} must name its target occurrence")
        tup = reader._live_occ(target_occ, "says")
        if tup[1] != subject or tup[2] != kind:
            raise Refusal("supersede_mismatch", "guard:named-target",
                          f"target #{target_occ} is ({tup[1]},{tup[2]}), "
                          f"not ({subject},{kind})")
        if op == "supersede":
            return reader.invoke(
                "supersede",
                {"target_occ": target_occ, "subject": subject, "kind": kind,
                 "value": value}, caller, key)
        return reader.invoke("withdraw", {"target_occ": target_occ}, caller, key)
    raise Refusal("bad_direction", "guard:typed-operands",
                  f"IS direction {op!r} is not assert/supersede/withdraw")


def do_rewrite_may(reader, op, caller, key, **kw):
    """MAY as a typed guarded rewrite. grant -> issue; revoke -> revoke
    (named grant occurrence); delegate -> delegate (delegated MAY)."""
    Refusal = _refusal_for(reader)
    if op == "grant":
        holder, action, scope = kw["holder"], kw["action"], kw["scope"]
        if not isinstance(holder, int) or not isinstance(scope, int) \
                or not isinstance(action, str):
            raise Refusal("bad_operands", "guard:typed-operands",
                          "MAY grant operands must be (Ref, Action, Ref)")
        return reader.invoke(
            "issue", {"holder": holder, "action": action, "scope": scope,
                      "uses": 1}, caller, key)
    if op == "revoke":
        return reader.invoke("revoke", {"grant_occ": kw["grant_occ"]},
                             caller, key)
    if op == "delegate":
        delegator, delegatee = kw["delegator"], kw["delegatee"]
        action, scope, depth = kw["action"], kw["scope"], kw["depth"]
        if not isinstance(delegator, int) or not isinstance(delegatee, int) \
                or not isinstance(scope, int) or not isinstance(action, str):
            raise Refusal("bad_operands", "guard:typed-operands",
                          "MAY delegate operands must be typed Refs/Action")
        return reader.invoke(
            "delegate",
            {"delegator": delegator, "delegatee": delegatee, "action": action,
             "scope": scope, "depth": depth}, caller, key)
    raise Refusal("bad_direction", "guard:typed-operands",
                  f"MAY direction {op!r} is not grant/revoke/delegate")


def do_rewrite_to(reader, from_occ, to_occ, qty, caller, key):
    """TO as a typed guarded rewrite (paired conserved transfer).
    The guard list of the spec is enforced by the transfer action; the
    typed-operand check happens here, before any guard."""
    Refusal = _refusal_for(reader)
    if not isinstance(from_occ, int) or not isinstance(to_occ, int) \
            or not isinstance(qty, int):
        raise Refusal("bad_operands", "guard:typed-operands",
                      "TO operands must be (Occ, Occ, Int)")
    if qty <= 0:
        raise Refusal("bad_quantity", "guard:typed-operands",
                      "TO measure q must be a positive exact Int")
    return reader.invoke("transfer", {"from_occ": from_occ, "to_occ": to_occ,
                                      "qty": qty}, caller, key)


# ---------------------------------------------------------------------------
# Driver: shared setup + the delegation scenarios + rewrite probes
# ---------------------------------------------------------------------------

def _run_prefix(reader):
    """GENESIS + TRANSCRIPT through L:13 (D activated), then RW + DL."""
    reader.genesis()
    names, receipts = {}, {}
    for rec in TRANSCRIPT[:13]:  # L:1..L:13
        if rec["kind"] == "propose":
            reader.propose(rec["bundle"], by=rec["by"])
        elif rec["kind"] == "activate":
            reader.activate(rec["bundle"], by=rec["by"])
        else:
            args = {}
            for k, v in rec["args"].items():
                if isinstance(v, str) and v in names:
                    args[k] = names[v]
                elif isinstance(v, list):
                    args[k] = receipts[v[0]][v[1]]
                else:
                    args[k] = v
            res = reader.invoke(rec["action"], args, rec["by"], rec["key"])
            if rec["action"] == "make_node":
                names[rec["args"]["name"]] = res["emitted"][0]
            receipts[rec["addr"]] = res.get("emitted", [])
    reader.propose("RW", by="C0")
    reader.activate("RW", by="C0")
    reader.propose("DL", by="C0")
    reader.activate("DL", by="C0")
    return names, receipts


def setup(reader_cls):
    """Fresh reader at the delegation starting line: transcript through
    L:13, RW + DL active, Q1/Q2 made + bound + root-granted move in R.
    Returns (reader, names, receipts, grant_occs)."""
    r = reader_cls()
    names, receipts = _run_prefix(r)
    for nm, key in (("Q1", "sq1"), ("Q2", "sq2")):
        res = r.invoke("make_node", {"name": nm}, "C0", key)
        names[nm] = res["emitted"][0]
    for nm, cred, key in (("Q1", "CQ1", "sq1b"), ("Q2", "CQ2", "sq2b")):
        r.invoke("attest_binding",
                 {"entity": names[nm], "credential": cred}, "C0", key)
    grants = {}
    for nm, key in (("Q1", "sg1"), ("Q2", "sg2")):
        res = do_rewrite_may(r, "grant", "C0", key, holder=names[nm],
                             action="move", scope=names["R"])
        grants[nm] = res["emitted"][0]
    return r, names, receipts, grants


def _parents(reader):
    return {tp for pr, tp in reader.base.values() if pr == "parent"}


def _delegates(reader):
    return {oid: tup for oid, (pr, tup) in reader.base.items()
            if pr == "delegate"}


def scenario_d1(reader_cls, log):
    """Linear delegation: Q1 -> P (scope R, depth 2); P moves A B->C.
    Both readers must accept. Returns a result dict."""
    label = "A" if reader_cls is DiscReaderA else "B"
    r, names, receipts, grants = setup(reader_cls)
    out = {"reader": label}
    try:
        res = do_rewrite_may(r, "delegate", "CQ1", "d1-del",
                             delegator=names["Q1"], delegatee=names["P"],
                             action="move", scope=names["R"], depth=2)
        out["delegate"] = ("accepted", res["emitted"])
        deleg_occ = res["emitted"][0]
    except REFUSALS as exc:
        out["delegate"] = ("refused", exc.code)
        log.append(f"D1 {label}: delegate -> REFUSED [{exc.code}]")
        return out
    out["can_before"] = r.can(names["P"], "move", names["R"])
    out["explain_can"] = r.explain_can(names["P"], "move", names["R"])
    try:
        res = r.invoke("move_via_delegation",
                       {"actor": names["P"], "item": names["A"],
                        "old": names["B"], "target": names["C"],
                        "delegate_occ": deleg_occ,
                        "parent_occ": receipts["L:9"][0]}, "CP", "d1-move")
        out["move"] = ("accepted", res["emitted"], res["retired"])
    except REFUSALS as exc:
        out["move"] = ("refused", exc.code)
    out["parents_after"] = sorted(_parents(r))
    out["delegate_live_after"] = _delegates(r)
    out["q1_grant_live_after"] = grants["Q1"] in r.base
    out["can_after"] = r.can(names["P"], "move", names["R"])
    log.append(f"D1 {label}: delegate={out['delegate'][0]} "
               f"can_before={out['can_before']} move={out['move'][0]} "
               f"can_after={out['can_after']} "
               f"q1_grant_live={out['q1_grant_live_after']}")
    return out


def scenario_d2(reader_cls, log):
    """Branching delegation: Q1 -> P (scope B), then Q2 -> P (scope R).
    The move is C B->R, which needs scope R. A admits both delegations
    and the move (via Q2); B refuses the second delegation
    [multi_parent_delegation] and then the move."""
    label = "A" if reader_cls is DiscReaderA else "B"
    r, names, receipts, grants = setup(reader_cls)
    out = {"reader": label}
    res1 = do_rewrite_may(r, "delegate", "CQ1", "d2-del1",
                          delegator=names["Q1"], delegatee=names["P"],
                          action="move", scope=names["B"], depth=2)
    out["delegate_q1"] = ("accepted", res1["emitted"])
    try:
        res2 = do_rewrite_may(r, "delegate", "CQ2", "d2-del2",
                              delegator=names["Q2"], delegatee=names["P"],
                              action="move", scope=names["R"], depth=2)
        out["delegate_q2"] = ("accepted", res2["emitted"])
        move_deleg_occ = res2["emitted"][0]
    except REFUSALS as exc:
        out["delegate_q2"] = ("refused", exc.code)
        move_deleg_occ = res1["emitted"][0]
    out["delegates_live"] = _delegates(r)
    out["can_R"] = r.can(names["P"], "move", names["R"])
    out["can_B"] = r.can(names["P"], "move", names["B"])
    try:
        res = r.invoke("move_via_delegation",
                       {"actor": names["P"], "item": names["C"],
                        "old": names["B"], "target": names["R"],
                        "delegate_occ": move_deleg_occ,
                        "parent_occ": receipts["L:10"][0]}, "CP", "d2-move")
        out["move"] = ("accepted", res["emitted"], res["retired"])
    except REFUSALS as exc:
        out["move"] = ("refused", exc.code)
    out["parents_after"] = sorted(_parents(r))
    log.append(f"D2 {label}: del_q1={out['delegate_q1'][0]} "
               f"del_q2={out['delegate_q2']} can_R={out['can_R']} "
               f"can_B={out['can_B']} move={out['move']} "
               f"parents={out['parents_after']}")
    return out


def scenario_d3(reader_cls, log):
    """2-cycle delegation: Q1 -> P, then P -> Q1 (depth 1). Both readers
    must still derive can(P) and accept the move: A's fixed point
    terminates; B's walk checks the root grant before following the
    delegator slot, so it never follows the cycle."""
    label = "A" if reader_cls is DiscReaderA else "B"
    r, names, receipts, grants = setup(reader_cls)
    out = {"reader": label}
    res1 = do_rewrite_may(r, "delegate", "CQ1", "d3-del1",
                          delegator=names["Q1"], delegatee=names["P"],
                          action="move", scope=names["R"], depth=2)
    try:
        res2 = do_rewrite_may(r, "delegate", "CP", "d3-del2",
                              delegator=names["P"], delegatee=names["Q1"],
                              action="move", scope=names["R"], depth=1)
        out["delegate_back"] = ("accepted", res2["emitted"])
    except REFUSALS as exc:
        out["delegate_back"] = ("refused", exc.code)
    out["can_P"] = r.can(names["P"], "move", names["R"])
    out["can_Q1"] = r.can(names["Q1"], "move", names["R"])
    try:
        res = r.invoke("move_via_delegation",
                       {"actor": names["P"], "item": names["A"],
                        "old": names["B"], "target": names["C"],
                        "delegate_occ": res1["emitted"][0],
                        "parent_occ": receipts["L:9"][0]}, "CP", "d3-move")
        out["move"] = ("accepted", res["emitted"], res["retired"])
    except REFUSALS as exc:
        out["move"] = ("refused", exc.code)
    log.append(f"D3 {label}: del_back={out['delegate_back'][0]} "
               f"can_P={out['can_P']} can_Q1={out['can_Q1']} "
               f"move={out['move'][0]}")
    return out


def scenario_d4_depth(reader_cls, log):
    """Depth enforcement at issuance: P (depth 2) delegating at depth 2
    is refused in both (not strictly smaller); at depth 1 accepted."""
    label = "A" if reader_cls is DiscReaderA else "B"
    r, names, receipts, grants = setup(reader_cls)
    out = {"reader": label}
    do_rewrite_may(r, "delegate", "CQ1", "d4-del1",
                   delegator=names["Q1"], delegatee=names["P"],
                   action="move", scope=names["R"], depth=2)
    try:
        do_rewrite_may(r, "delegate", "CP", "d4-del2",
                       delegator=names["P"], delegatee=names["Q2"],
                       action="move", scope=names["R"], depth=2)
        out["depth_equal"] = "accepted (UNEXPECTED)"
    except REFUSALS as exc:
        out["depth_equal"] = ("refused", exc.code)
    try:
        res = do_rewrite_may(r, "delegate", "CP", "d4-del3",
                             delegator=names["P"], delegatee=names["Q2"],
                             action="move", scope=names["R"], depth=1)
        out["depth_smaller"] = ("accepted", res["emitted"])
    except REFUSALS as exc:
        out["depth_smaller"] = ("refused", exc.code)
    log.append(f"D4 {label}: depth_equal={out['depth_equal']} "
               f"depth_smaller={out['depth_smaller'][0]}")
    return out


def scenario_d5_overdepth_seed(reader_cls, log):
    """HARNESS-SEEDED (bypasses the delegate guard): a delegate edge
    with depth 99, Q1 holding a root grant. A honours it (its rules do
    not re-check depth at query time); B's walk re-checks depth and
    refuses can(P). This separates query-time re-validation, not the
    guarded actions — through the actions both readers agree."""
    label = "A" if reader_cls is DiscReaderA else "B"
    r, names, receipts, grants = setup(reader_cls)
    out = {"reader": label}
    r.base[r.next_occ] = ("delegate",
                          (names["Q1"], names["P"], "move", names["R"], 99))
    out["seeded_occ"] = r.next_occ
    r.next_occ += 1
    if isinstance(r, DiscReaderB):
        r._rebuild_delegate_slot()
    out["can"] = r.can(names["P"], "move", names["R"])
    log.append(f"D5 {label}: HARNESS-SEEDED depth-99 edge "
               f"can(P,move,R)={out['can']}")
    return out


def run_rewrite_probes(reader_cls, log):
    """IN/IS/MAY/TO probes on a fresh setup reader. Same expectations in
    both readers; returns a list of (probe, A/B outcome) rows."""
    label = "A" if reader_cls is DiscReaderA else "B"
    r, names, receipts, grants = setup(reader_cls)
    rows = []

    def attempt(probe, fn):
        try:
            res = fn()
            rows.append((probe, "accepted", ""))
            log.append(f"probe {label} {probe}: accepted {res}")
            return res
        except REFUSALS as exc:
            rows.append((probe, "refused", exc.code))
            log.append(f"probe {label} {probe}: REFUSED [{exc.code}]")
            return None
        except Exception as exc:  # noqa: BLE001
            rows.append((probe, "ERROR", type(exc).__name__))
            log.append(f"probe {label} {probe}: ERROR {exc!r}")
            return None

    # IN: open X under C, then close it again.
    res = r.invoke("make_node", {"name": "X"}, "C0", "px1")
    names["X"] = res["emitted"][0]
    attempt("IN into X->C", lambda: do_rewrite_in(
        r, "into", names["X"], names["C"], "C0", "px2"))
    attempt("IN out X->C", lambda: do_rewrite_in(
        r, "out", names["X"], names["C"], "C0", "px3"))
    # IN: second parent for A (already under B) — both refuse.
    attempt("IN into A->C (second parent)", lambda: do_rewrite_in(
        r, "into", names["A"], names["C"], "C0", "px4"))
    # IN: unmatched close — A already has no parent edge to R.
    attempt("IN out A->R (unmatched)", lambda: do_rewrite_in(
        r, "out", names["A"], names["R"], "C0", "px5"))
    # IS: single-valued conflict, multi-valued ok, supersede, withdraw.
    h1 = attempt("IS assert height(P)=180", lambda: do_rewrite_is(
        r, "assert", names["P"], "height", 180, "C0", "pi1"))
    attempt("IS assert height(P)=190 (conflict)", lambda: do_rewrite_is(
        r, "assert", names["P"], "height", 190, "C0", "pi2"))
    attempt("IS assert note(P) x2 (multi)", lambda: (
        do_rewrite_is(r, "assert", names["P"], "note", "n1", "C0", "pi3"),
        do_rewrite_is(r, "assert", names["P"], "note", "n2", "C0", "pi4")))
    if h1 is not None:
        attempt("IS supersede height 180->181", lambda: do_rewrite_is(
            r, "supersede", names["P"], "height", 181, "C0", "pi5",
            target_occ=h1["emitted"][0]))
        n_occs = [oid for oid, (pr, t) in r.base.items()
                  if pr == "says" and t[1] == names["P"] and t[2] == "note"]
        if n_occs:
            attempt("IS withdraw note", lambda: do_rewrite_is(
                r, "withdraw", names["P"], "note", None, "C0", "pi6",
                target_occ=n_occs[0]))
    attempt("IS assert unknown kind", lambda: do_rewrite_is(
        r, "assert", names["P"], "colour", "red", "C0", "pi7"))
    # MAY: grant then revoke; revoke again; revoke by a stranger.
    g = attempt("MAY grant P move scope C", lambda: do_rewrite_may(
        r, "grant", "C0", "pm1", holder=names["P"], action="move",
        scope=names["C"]))
    if g is not None:
        attempt("MAY revoke by stranger CQ1", lambda: do_rewrite_may(
            r, "revoke", "CQ1", "pm2", grant_occ=g["emitted"][0]))
        attempt("MAY revoke by holder CP", lambda: do_rewrite_may(
            r, "revoke", "CP", "pm3", grant_occ=g["emitted"][0]))
        attempt("MAY revoke again (spent)", lambda: do_rewrite_may(
            r, "revoke", "CP", "pm4", grant_occ=g["emitted"][0]))
    # TO: paired transfer + failure modes (harness-seeded balances).
    def seed(acct, unit, amt):
        r.base[r.next_occ] = ("balance", (acct, unit, amt))
        occ = r.next_occ
        r.next_occ += 1
        return occ

    oi, oj = seed("i", "USD", 1000), seed("j", "USD", 250)
    attempt("TO transfer 400 (conserves)", lambda: do_rewrite_to(
        r, oi, oj, 400, "C0", "pt1"))
    oi2, oj2 = seed("i2", "USD", 1000), seed("j2", "USD", 250)
    attempt("TO transfer 2000 (insufficient)", lambda: do_rewrite_to(
        r, oi2, oj2, 2000, "C0", "pt2"))
    oi3, oj3 = seed("i3", "USD", 2 ** 62), seed("j3", "USD", 2 ** 62)
    attempt("TO transfer 2^62 (overflow)", lambda: do_rewrite_to(
        r, oi3, oj3, 2 ** 62, "C0", "pt3"))
    oi4, oj4 = seed("i4", "USD", 1000), seed("j4", "EUR", 250)
    attempt("TO transfer cross-unit", lambda: do_rewrite_to(
        r, oi4, oj4, 10, "C0", "pt4"))
    attempt("TO transfer qty 0 (bad operand)", lambda: do_rewrite_to(
        r, oi4, oj4, 0, "C0", "pt5"))
    return rows


def run_discriminator():
    """Run every scenario + probe in both readers; write the log file;
    return the results dict."""
    log = ["READER A/B DISCRIMINATOR RUN",
           "IN/IS/MAY/TO as typed guarded rewrites + recursive delegation",
           "sources: notes 19 §3-4, 12 §4 + BKL-03, 18 §8-9, 15 §5, 16 §4-5",
           "at babbworks/stream main 5d18970; local only, stdlib only",
           ""]
    results = {}
    for label, cls in (("A", DiscReaderA), ("B", DiscReaderB)):
        log.append(f"--- admission: RW + DL bundles ({label}) ---")
        r = cls()
        r.genesis()
        try:
            r.propose("RW", by="C0")
            r.activate("RW", by="C0")
            r.propose("DL", by="C0")
            r.activate("DL", by="C0")
            log.append(f"admission {label}: RW + DL proposed and activated")
        except Exception as exc:  # noqa: BLE001
            log.append(f"admission {label}: FAILED {exc!r}")
        notes = r.state_report().get("notes", [])
        for note in notes:
            log.append(f"admission {label} note: {note}")
        results[f"admission_{label}"] = notes
    results["D1"] = {c: scenario_d1(cls, log)
                     for c, cls in (("A", DiscReaderA), ("B", DiscReaderB))}
    results["D2"] = {c: scenario_d2(cls, log)
                     for c, cls in (("A", DiscReaderA), ("B", DiscReaderB))}
    results["D3"] = {c: scenario_d3(cls, log)
                     for c, cls in (("A", DiscReaderA), ("B", DiscReaderB))}
    results["D4"] = {c: scenario_d4_depth(cls, log)
                     for c, cls in (("A", DiscReaderA), ("B", DiscReaderB))}
    results["D5"] = {c: scenario_d5_overdepth_seed(cls, log)
                     for c, cls in (("A", DiscReaderA), ("B", DiscReaderB))}
    results["probes"] = {c: run_rewrite_probes(cls, log)
                         for c, cls in (("A", DiscReaderA), ("B", DiscReaderB))}
    (HERE / "discriminator-log.txt").write_text("\n".join(log) + "\n")
    print("\n".join(log))
    print(f"\nwrote discriminator-log.txt ({len(log)} lines)")
    return results


if __name__ == "__main__":
    run_discriminator()
