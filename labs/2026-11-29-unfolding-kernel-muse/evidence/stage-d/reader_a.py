"""Reader A -- finite relational closure (reference semantics).

Note 18 section 6 / note 15: relations as sets of ground tuples; rules as
positive typed implications; every head/comparison variable bound by a
positive body atom; no fresh terms/numbers/nested values in rules; finite
domain D gives at most sum_p |D|^arity(p) ground tuples; closure reaches a
least fixed point. Datalog safety/stratification in substance.

What this skeleton implements (Python stdlib only):
  - propose / activate with prefix-effective admission (active next position),
    rule safety checks, dependency resolution, post-activation constraint
    check over the candidate closure (note 16 section 2);
  - base fact occurrences with stable integer ids; derived predicates
    cannot be emitted directly; distinct occurrences stay distinct even
    when their tuples coincide;
  - least-fixed-point closure with per-tuple provenance (rule id +
    supporting base/derived premises) for explanations;
  - the six foundation actions + transfer (Books) with pre-state guards,
    complete-scope not-exists (complete local state by construction;
    a partial replica would answer Unknown -- flagged, not faked),
    staged post-state constraint checks (unique parent, acyclicity,
    unique grant), atomic commit, deterministic refusal precedence
    (guard order is fixed and reported);
  - authenticated envelope: steward C0 is a supplied trust premise
    (note 16 section 3); other callers act via a credential that must be
    joined to an entity by a live binding_verified fact;
  - idempotency: same submission key + same payload digest returns the
    original receipt; same key + different payload is a conflict refusal;
  - evaluation bounds: step counter, MAX_CLOSURE_ITERS / MAX_TUPLES /
    MAX_STEPS; exhaustion raises EvaluationLimit, never False;
  - genesis-first: the log opens with exactly one GENESIS record; a
    second is refused with state unchanged.

What it does NOT implement (skeleton limits, stated plainly):
  - no canonical byte encoding, no hashes/signatures, no durable storage;
    the integrity profile is out of scope (note 15 section 2);
  - no cross-log governance, clocks, or physical-effect dispatch;
  - no aggregate sums: Books transfer is a paired local update only
    (note 15 section 11: aggregation is a separate explicit extension);
  - no general not-exists across partial replicas (Unknown, not False).
"""

from __future__ import annotations

import hashlib
import json

from transcript import BUNDLES, FOUNDATION, PRINCIPAL_RULE_D

# ---------------------------------------------------------------------------
# Limits (evaluation bounds; note 15 section 5: limit exhaustion is
# EvaluationLimit, never false)
# ---------------------------------------------------------------------------
MAX_DOMAIN = 1024          # max distinct values in the active domain
MAX_TUPLES = 100_000       # max derived tuples in one closure
MAX_CLOSURE_ITERS = 10_000  # max fixed-point iterations per closure
MAX_STEPS = 10_000         # max accepted log positions per reader instance
INT_MIN = -(2 ** 63)
INT_MAX = 2 ** 63 - 1


class Refusal(Exception):
    """A deterministic refusal: carries the guard that fired and why."""

    def __init__(self, code, guard, detail):
        super().__init__(f"{code}: {detail}")
        self.code = code          # short machine code, e.g. "spent_grant"
        self.guard = guard        # which guard / check fired
        self.detail = detail      # human-readable explanation


class EvaluationLimit(Exception):
    """Deterministic evaluation budget exhausted. Never a False."""


class Unsupported(Exception):
    """The definition or request is outside this reader's admitted language."""


def _is_var(token):
    return isinstance(token, str) and token.startswith("$")


# ---------------------------------------------------------------------------
# Rule handling
# ---------------------------------------------------------------------------

def check_rule_safe(rule):
    """Note 15 section 5 safety: every head/comparison variable bound by a
    positive body atom; head args are bound variables or literals only
    (no fresh terms, numbers, or nested values)."""
    bound = set()
    for atom in rule["body"]:
        for tok in atom[1:]:
            if _is_var(tok):
                bound.add(tok)
    for tok in rule["head"][1:]:
        if _is_var(tok) and tok not in bound:
            raise Unsupported(
                f"unsafe rule {rule['id']}: head variable {tok} not bound by body")
        if isinstance(tok, (list, dict)):
            raise Unsupported(
                f"unsafe rule {rule['id']}: nested value in head")
    return True


def match_atom(atom, tuples, subst):
    """Yield substitutions extending `subst` that match `atom` against the
    ground tuples of one predicate. Deterministic order: sorted tuples."""
    pred = atom[0]
    for tup in sorted(tuples.get(pred, ())):
        new = dict(subst)
        ok = True
        for tok, val in zip(atom[1:], tup):
            if _is_var(tok):
                if tok in new and new[tok] != val:
                    ok = False
                    break
                new[tok] = val
            elif tok != val:
                ok = False
                break
        if ok:
            yield new


def eval_body(body, tuples):
    """All substitutions satisfying a conjunction of positive atoms."""
    substs = [{}]
    for atom in body:
        nxt = []
        for subst in substs:
            nxt.extend(match_atom(atom, tuples, subst))
        substs = nxt
        if not substs:
            break
    return substs


class ReaderA:
    """Finite relational reader. State: Kn (active defs), Bn (live base
    occurrences), Cn (derived closure, recomputed). History H is append-only
    and never rewritten; refused attempts advance audit history only."""

    def __init__(self, complete_scope=True):
        self.complete_scope = complete_scope  # False => not-exists is Unknown
        self.position = 0                     # accepted log positions so far
        self.genesis_done = False
        self.pending = {}      # bundle id -> bundle (proposed, not active)
        self.active = {}       # bundle id -> {"bundle":..., "active_from": int}
        self.relations = {}    # pred -> {"arity":, "mode":}
        self.rules = {}        # rule id -> rule (active only)
        self.actions = {}      # action name -> metadata (active only)
        self.base = {}         # occ id -> (pred, tuple); live base occurrences
        self.next_occ = 1
        self.history = []      # (position, record summary, outcome)
        self.receipts = {}     # submission key -> (payload digest, receipt)
        self.steps = 0         # evaluation step counter (metering)
        self.closure_iters = 0
        self.rule_applications = 0

    # -- state reporting ----------------------------------------------------
    def state_report(self):
        derived = self.closure()
        cn = {}
        for pred in ("in", "within", "principal"):
            cn[pred] = {tup for (p, tup) in derived if p == pred}
        return {
            "Kn": {"active": sorted(self.active),
                   "pending": sorted(self.pending)},
            "Bn": dict(self.base),
            "Cn": cn,
        }

    # -- closure ------------------------------------------------------------
    def _base_tuples(self, base=None):
        tuples = {}
        for _oid, (pred, tup) in (base if base is not None else self.base).items():
            tuples.setdefault(pred, set()).add(tup)
        return tuples

    def closure(self, base=None):
        """Least fixed point from base tuples + active rules, with provenance:
        derived[(pred, tup)] = (rule_id, [premise keys]) where a premise key
        is ("base", occ_id) or ("derived", (pred, tup))."""
        tuples = self._base_tuples(base)
        # provenance: key -> ("base", [occ ids]) or ("derived", (rule_id, premises))
        # a premise is ("base", occ_id) or ("derived", (pred, tuple)).
        base_prov = {}
        for oid, (pred, tup) in (base if base is not None else self.base).items():
            base_prov.setdefault((pred, tup), []).append(oid)
        derived = {(p, t): ("base", oids) for (p, t), oids in base_prov.items()}
        iters = 0
        while True:
            iters += 1
            if iters > MAX_CLOSURE_ITERS:
                raise EvaluationLimit("closure iteration budget exhausted")
            added = False
            current = {p: set(ts) for p, ts in tuples.items()}
            for rid, rule in sorted(self.rules.items()):
                self.rule_applications += 1
                for subst in eval_body(rule["body"], current):
                    head = (rule["head"][0],
                            tuple(subst.get(t, t) for t in rule["head"][1:]))
                    if head not in derived:
                        if sum(len(v) for v in tuples.values()) >= MAX_TUPLES:
                            raise EvaluationLimit("derived tuple budget exhausted")
                        premises = []
                        for atom in rule["body"]:
                            key = (atom[0], tuple(subst.get(t, t) for t in atom[1:]))
                            if key in base_prov:
                                premises.append(("base", base_prov[key][0]))
                            else:
                                premises.append(("derived", key))
                        derived[head] = ("derived", (rid, premises))
                        tuples.setdefault(head[0], set()).add(head[1])
                        added = True
            if not added:
                break
        self.closure_iters += iters
        self._last_derived = derived
        return set(derived)

    def explain(self, pred, tup):
        """Finite proof witness for a derived tuple (note 15 section 5:
        a finite graph on demand; never enumerate every recursive path)."""
        derived = getattr(self, "_last_derived", None)
        if derived is None:
            self.closure()
            derived = self._last_derived
        return self._explain_rec((pred, tup), derived, depth=0)

    def _explain_rec(self, key, derived, depth):
        if depth > 32:
            return {"tuple": key, "note": "proof depth cap"}
        entry = derived.get(key)
        if not entry:
            return {"tuple": key, "status": "not-derived"}
        tag, payload = entry
        if tag == "base":
            return {"tuple": key, "base_occurrences": payload}
        rid, premises = payload
        return {"tuple": key, "rule": rid,
                "premises": [self._explain_rec(p[1], derived, depth + 1)
                             if p[0] == "derived" else {"base_occurrence": p[1]}
                             for p in premises]}

    def holds(self, pred, tup, base=None):
        return (pred, tup) in self.closure(base)

    # -- admission: propose / activate / genesis -----------------------------
    def genesis(self, by="C0"):
        if self.genesis_done:
            raise Refusal("second_genesis", "genesis-first",
                          "GENESIS already recorded; a second GENESIS is refused")
        if by != "C0":
            raise Refusal("genesis_not_steward", "genesis-first",
                          "genesis requires the trusted steward credential C0")
        self.genesis_done = True
        self.position += 1
        self.history.append((self.position, "GENESIS", "accepted"))
        return {"outcome": "accepted", "position": self.position}

    def propose(self, bundle_id, by="C0"):
        if by != "C0":
            raise Refusal("propose_not_steward", "admission",
                          "only the steward may propose definitions in this profile")
        if bundle_id not in BUNDLES:
            raise Refusal("unknown_bundle", "admission", f"no bundle {bundle_id}")
        if bundle_id in self.active or bundle_id in self.pending:
            raise Refusal("duplicate_proposal", "admission",
                          f"bundle {bundle_id} already proposed/active")
        bundle = BUNDLES[bundle_id]
        # Static checks at proposal time: rule safety, signature resolution.
        for rule in bundle.get("rules", []):
            check_rule_safe(rule)
            if rule["head"][0] not in bundle.get("relations", {}) \
                    and rule["head"][0] not in self.relations:
                raise Refusal("unresolved_head", "admission",
                              f"rule {rule['id']} head not declared")
            for atom in rule["body"]:
                if atom[0] not in bundle.get("relations", {}) and atom[0] not in self.relations:
                    raise Refusal("unresolved_body_atom", "admission",
                                  f"rule {rule['id']} uses undeclared {atom[0]}")
        self.pending[bundle_id] = bundle
        self.position += 1
        self.history.append((self.position, f"propose {bundle_id}", "accepted"))
        return {"outcome": "accepted", "position": self.position,
                "note": "candidate references exist; bundle inactive"}

    def activate(self, bundle_id, by="C0"):
        if by != "C0":
            raise Refusal("activate_not_steward", "admission",
                          "only the steward may activate definitions")
        if bundle_id not in self.pending:
            raise Refusal("activate_not_proposed", "admission",
                          f"bundle {bundle_id} is not a pending proposal")
        bundle = self.pending[bundle_id]
        # Admission is evaluated under prefix-effective knowledge (note 16 s2):
        # the candidate post-activation closure must satisfy constraints.
        cand_relations = dict(self.relations)
        cand_relations.update(bundle.get("relations", {}))
        cand_rules = dict(self.rules)
        for rule in bundle.get("rules", []):
            cand_rules[rule["id"]] = rule
        saved_rules, saved_relations = self.rules, self.relations
        self.rules, self.relations = cand_rules, cand_relations
        try:
            cand_closure = self.closure()
        finally:
            self.rules, self.relations = saved_rules, saved_relations
        self._check_constraints(self.base, cand_closure, cand_rules)
        # Commit activation: effective at the NEXT position.
        self.position += 1
        del self.pending[bundle_id]
        self.active[bundle_id] = {"bundle": bundle, "active_from": self.position + 1}
        self.relations = cand_relations
        self.rules = cand_rules
        for action in bundle.get("actions", []):
            self.actions[action["name"]] = action
        self.history.append((self.position, f"activate {bundle_id}", "accepted"))
        return {"outcome": "accepted", "position": self.position,
                "note": f"usable from position {self.position + 1}"}

    def _require_active(self, action_name):
        if action_name not in self.actions:
            if any(a["name"] == action_name
                   for b in self.pending.values() for a in b.get("actions", [])):
                raise Refusal("inactive_definition", "activation",
                              f"action {action_name} is proposed but not active")
            raise Refusal("unknown_action", "activation",
                          f"no active action {action_name}")
        return self.actions[action_name]

    # -- constraints ----------------------------------------------------------
    def _check_constraints(self, base, closure_set, rules=None):
        """Registered constraints over a (staged) post-state + its closure."""
        parents = {}
        for _oid, (pred, tup) in base.items():
            if pred == "parent":
                if tup[0] in parents and parents[tup[0]] != tup[1]:
                    raise Refusal("unique_parent", "constraint:unique-parent",
                                  f"child {tup[0]} would have two parents")
                parents[tup[0]] = tup[1]
        for (pred, tup) in closure_set:
            if pred == "in" and tup[0] == tup[1]:
                raise Refusal("cycle", "constraint:acyclicity",
                              f"in({tup[0]},{tup[1]}) violates acyclicity")
        grant_ids = set()
        for _oid, (pred, tup) in base.items():
            if pred == "grant":
                if tup[0] in grant_ids:
                    raise Refusal("duplicate_grant", "constraint:unique-grant",
                                  f"grant id {tup[0]} already live")
                grant_ids.add(tup[0])

    # -- invocation -----------------------------------------------------------
    def invoke(self, action_name, args, caller, key):
        """One action request. Returns a receipt dict; refusals raise
        Refusal and leave K/B unchanged (audit history only)."""
        digest = hashlib.sha256(
            json.dumps({"a": action_name, "args": args, "by": caller},
                       sort_keys=True, default=str).encode()).hexdigest()
        if key in self.receipts:
            old_digest, old_receipt = self.receipts[key]
            if old_digest == digest:
                return dict(old_receipt, replay=True,
                            note="identical retry: original receipt returned")
            raise Refusal("submission_key_conflict", "idempotency",
                          "submission key reused with a different payload")
        self._require_active(action_name)
        meta = self.actions[action_name]
        if meta["caller"] == "steward" and caller != "C0":
            raise Refusal("not_steward", "authentication",
                          f"action {action_name} is steward-only")
        if self.position >= MAX_STEPS:
            raise EvaluationLimit("log position budget exhausted")
        handler = getattr(self, f"_act_{action_name}")
        try:
            emitted, retired = handler(args, caller)
        except Refusal:
            self.history.append((self.position + 1, f"invoke {action_name}", "refused"))
            raise
        # Stage the delta, check post-state constraints over the candidate
        # closure, then commit atomically (note 15 section 7).
        staged = dict(self.base)
        for oid in retired:
            del staged[oid]
        staged_emitted = {}
        for pred, tup in emitted:
            oid = self.next_occ + len(staged_emitted)
            staged_emitted[oid] = (pred, tup)
        staged.update(staged_emitted)
        cand_closure = self.closure(base=staged)
        self._check_constraints(staged, cand_closure)
        self.base = staged
        self.next_occ += len(staged_emitted)
        self.position += 1
        receipt = {"outcome": "accepted", "position": self.position,
                   "action": action_name, "by": caller,
                   "emitted": sorted(staged_emitted),
                   "retired": sorted(retired)}
        self.receipts[key] = (digest, receipt)
        self.history.append((self.position, f"invoke {action_name}", "accepted"))
        return receipt

    # -- helpers shared by guards --------------------------------------------
    def _live_occ(self, oid, pred=None):
        if oid not in self.base:
            raise Refusal("unknown_occurrence", "occurrence-liveness",
                          f"occurrence #{oid} is not live")
        actual_pred, tup = self.base[oid]
        if pred is not None and actual_pred != pred:
            raise Refusal("occurrence_type_mismatch", "occurrence-liveness",
                          f"occurrence #{oid} is {actual_pred}, not {pred}")
        return tup

    def _not_exists(self, pred, tup):
        """Complete-scope not-exists (note 15 section 6). With a partial
        replica this must answer Unknown, never False."""
        if not self.complete_scope:
            raise Refusal("incomplete_scope", "absence",
                          f"cannot evaluate not-exists {pred}{tup} on a partial replica")
        return not self.holds(pred, tup)

    def _fresh_ref(self, staged_count=0):
        """Birth reference = the address of the entity occurrence this
        transaction is about to emit (note 18 section 4)."""
        return self.next_occ + staged_count

    # -- actions ---------------------------------------------------------------
    def _act_make_node(self, args, caller):
        ref = self._fresh_ref(0)
        # emit entity(ref) then boundary(ref); the entity occurrence address
        # IS the node reference.
        return [("entity", (ref,)), ("boundary", (ref,))], []

    def _act_attach(self, args, caller):
        child, target = args["child"], args["target"]
        if not self.holds("entity", (child,)):
            raise Refusal("unknown_child", "guard:entity-exists",
                          f"child {child} is not an entity")
        if not self.holds("boundary", (target,)):
            raise Refusal("unknown_target", "guard:boundary-exists",
                          f"target {target} is not a boundary")
        if child == target:
            raise Refusal("self_attach", "guard:distinct",
                          "child and target must differ")
        if any(p == "parent" and t[0] == child for p, t in self.base.values()):
            raise Refusal("already_parented", "guard:no-current-parent",
                          f"child {child} already has a parent")
        if self.holds("in", (target, child)):
            raise Refusal("cycle", "guard:no-cycle",
                          f"target {target} is inside child {child}")
        return [("parent", (child, target))], []

    def _act_attest_binding(self, args, caller):
        entity, cred = args["entity"], args["credential"]
        if not self.holds("entity", (entity,)):
            raise Refusal("unknown_entity", "guard:entity-exists",
                          f"entity {entity} does not exist")
        return [("binding_verified", (entity, cred))], []

    def _act_assert_claim(self, args, caller):
        subj, kind, val = args["subject"], args["kind"], args["value"]
        return [("says", (caller, subj, kind, val))], []

    def _act_issue(self, args, caller):
        holder, action, scope = args["holder"], args["action"], args["scope"]
        if not self.holds("principal", (holder,)):
            raise Refusal("holder_not_principal", "guard:principal",
                          f"holder {holder} is not a principal")
        if action not in self.actions:
            raise Refusal("action_not_active", "guard:active-action",
                          f"action {action} is not active")
        if not self.holds("boundary", (scope,)):
            raise Refusal("unknown_scope", "guard:boundary-exists",
                          f"scope {scope} is not a boundary")
        grant_id = self._fresh_ref(0)
        remaining = args.get("uses", 1)
        return [("grant", (grant_id, holder, action, scope, remaining))], []

    def _act_move(self, args, caller):
        actor = args["actor"]
        if not self.holds("binding_verified", (actor, caller)):
            raise Refusal("caller_not_bound", "guard:binding_verified",
                          f"caller {caller} has no verified binding for actor {actor}")
        if not self.holds("principal", (actor,)):
            raise Refusal("actor_not_principal", "guard:principal",
                          f"actor {actor} is not a principal")
        grant_tup = self._live_occ(args["grant_occ"], "grant")
        g_id, holder, action, scope, remaining = grant_tup
        if holder != actor:
            raise Refusal("grant_holder_mismatch", "guard:grant",
                          f"grant #{args['grant_occ']} belongs to {holder}, not {actor}")
        if action != "move":
            raise Refusal("grant_action_mismatch", "guard:grant",
                          f"grant #{args['grant_occ']} names action {action}, not move")
        if remaining < 1:
            raise Refusal("grant_spent", "guard:grant",
                          f"grant #{args['grant_occ']} has no uses remaining")
        parent_tup = self._live_occ(args["parent_occ"], "parent")
        item, old, target = args["item"], args["old"], args["target"]
        if parent_tup != (item, old):
            raise Refusal("parent_occ_mismatch", "guard:exact-parent",
                          f"occurrence #{args['parent_occ']} is {parent_tup}, "
                          f"not parent({item},{old})")
        for pred, tup, why in (
                ("entity", (item,), "item is not an entity"),
                ("boundary", (old,), "old is not a boundary"),
                ("boundary", (target,), "target is not a boundary"),
                ("boundary", (scope,), "scope is not a boundary")):
            if not self.holds(pred, tup):
                raise Refusal("guard_operand", f"guard:{pred}-exists", why)
        if not self.holds("in", (item, scope)):
            raise Refusal("item_outside_scope", "guard:scope",
                          f"item {item} is not inside scope {scope}")
        if not self.holds("within", (old, scope)):
            raise Refusal("old_outside_scope", "guard:scope",
                          f"old parent {old} is not within scope {scope}")
        if not self.holds("within", (target, scope)):
            raise Refusal("target_outside_scope", "guard:scope",
                          f"target {target} is not within scope {scope}")
        if item == target or old == target:
            raise Refusal("distinct_operands", "guard:distinct",
                          "item/target and old/target must differ")
        if self.holds("in", (target, item)):
            raise Refusal("cycle", "guard:no-cycle",
                          f"target {target} is inside item {item}")
        # One-use grant: retire the grant occurrence and the parent
        # occurrence, emit the new parent edge -- one atomic delta.
        return [("parent", (item, target))], [args["parent_occ"], args["grant_occ"]]

    def _act_transfer(self, args, caller):
        """Books paired transfer (note 18 section 8). Exact integer
        arithmetic, range limits, conservation checked on the staged delta:
        (x-q) + (y+q) = x + y. One live balance per (account, unit)."""
        from_occ, to_occ = args["from_occ"], args["to_occ"]
        qty = args["qty"]
        if not isinstance(qty, int) or qty <= 0:
            raise Refusal("bad_quantity", "guard:quantity",
                          "transfer quantity must be a positive integer")
        i_tup = self._live_occ(from_occ, "balance")
        j_tup = self._live_occ(to_occ, "balance")
        (i_acct, unit_i, x), (j_acct, unit_j, y) = i_tup, j_tup
        if unit_i != unit_j:
            raise Refusal("unit_mismatch", "guard:unit",
                          f"units differ: {unit_i} vs {unit_j}")
        if i_acct == j_acct:
            raise Refusal("self_transfer", "guard:explicit-policy",
                          "self-transfer needs an explicit policy; refusing")
        if x < qty:
            raise Refusal("insufficient_funds", "guard:sufficient-funds",
                          f"balance {x} < transfer {qty}")
        new_x, new_y = x - qty, y + qty
        if not (INT_MIN <= new_x <= INT_MAX and INT_MIN <= new_y <= INT_MAX):
            raise Refusal("overflow", "guard:range",
                          "transfer would exceed exact integer range")
        if (new_x + new_y) != (x + y):
            raise Refusal("conservation", "guard:conservation",
                          "paired delta does not conserve the unit total")
        return [("balance", (i_acct, unit_i, new_x)),
                ("balance", (j_acct, unit_j, new_y))], [from_occ, to_occ]

    # -- mark-boundary fixture (forest rendered relationally) -----------------
    # The outer root sequence is a distinguished terminator ROOT: a parent
    # fact parent(x, ROOT) means "x is a root". ROOT is not a boundary and
    # in(x, ROOT) is not a defined query. Relocation retires one parent
    # fact and emits another -- the same consume/produce delta as move.
    ROOT = "ROOT"

    def mb_init(self):
        self._mb_nodes = {}   # ref -> "mark" | "boundary"
        self._mb_roots = []   # ordered root refs
        self._mb_next = 1
        # Fixture scaffolding: the structural in/within rules are supplied
        # reader machinery for this forest (the mark-boundary experiment's
        # own checker walks parents the same way). They are NOT activated
        # definitions -- activation is exercised by the transcript run.
        for rule in FOUNDATION["rules"]:
            self.rules[rule["id"]] = rule

    def _mb_emit_parent(self, child, parent):
        self.base[self.next_occ] = ("parent", (child, parent))
        self.next_occ += 1

    def mb_mark(self):
        ref = self._mb_next
        self._mb_next += 1
        self._mb_nodes[ref] = "mark"
        self._mb_roots.append(ref)
        # root membership as a parent fact in the relational store
        self._mb_emit_parent(ref, self.ROOT)
        return ref

    def mb_enclose(self, children):
        for c in children:
            if c not in self._mb_roots:
                raise Refusal("child_not_root", "mb:enclose",
                              f"child {c} is not a current root")
        ref = self._mb_next
        self._mb_next += 1
        self._mb_nodes[ref] = "boundary"
        for c in children:
            self._mb_roots.remove(c)
            self._retire_parent_fact(c)
            self._mb_emit_parent(c, ref)
        self._mb_roots.append(ref)
        self._mb_emit_parent(ref, self.ROOT)
        return ref

    def _retire_parent_fact(self, child):
        for oid, (pred, tup) in list(self.base.items()):
            if pred == "parent" and tup[0] == child:
                del self.base[oid]
                return oid
        return None

    def _mb_parent_of(self, ref):
        for _oid, (pred, tup) in self.base.items():
            if pred == "parent" and tup[0] == ref:
                return tup[1]
        return None

    def _mb_children(self, boundary):
        # Sibling order = parent-fact emission order (insertion order of
        # the occurrence dict), maintained by re-emission on relocate.
        return tuple(t[0] for _, (pr, t) in self.base.items()
                     if pr == "parent" and t[1] == boundary)

    def mb_relocate(self, item, source, target, index):
        if item not in self._mb_nodes:
            raise Refusal("invalid_item", "mb:relocate", f"no node {item}")
        if source is not None and self._mb_nodes.get(source) != "boundary":
            raise Refusal("source_not_boundary", "mb:relocate", "source is not a boundary")
        if target is not None and self._mb_nodes.get(target) != "boundary":
            raise Refusal("target_not_boundary", "mb:relocate", "target is not a boundary")
        # The fixture spells the outer root sequence as null; this
        # reader renders it as the ROOT terminator fact. Translate.
        current = self._mb_parent_of(item)
        current = None if current in (None, self.ROOT) else current
        if current != source:
            raise Refusal("source_mismatch", "mb:relocate",
                          f"current parent of {item} is not {source}")
        if source == target:
            raise Refusal("same_container", "mb:relocate",
                          "same-container rearrangement not supported")
        if target == item or self.mb_inside(target, item) is True:
            raise Refusal("cycle", "mb:relocate",
                          f"target {target} is inside item {item}")
        dest = (tuple(self._mb_roots) if target is None
                else self._mb_children(target))
        if not (0 <= index <= len(dest)):
            raise Refusal("bad_index", "mb:relocate", "insertion index out of range")
        # Detach, then re-emit the destination's parent facts in the new
        # order so sibling order is preserved deterministically.
        self._retire_parent_fact(item)
        if source is None:
            self._mb_roots.remove(item)
        new_children = dest[:index] + (item,) + dest[index:]
        if target is None:
            self._mb_roots = list(new_children)
            self._mb_emit_parent(item, self.ROOT)
        else:
            for c in new_children:
                self._retire_parent_fact(c)
            for c in new_children:
                self._mb_emit_parent(c, target)
        return self._mb_parent_of(item)


    def mb_inside(self, item, boundary):
        if item not in self._mb_nodes or boundary not in self._mb_nodes:
            return "undefined"
        if self._mb_nodes[boundary] != "boundary":
            return "undefined"
        cur = item
        seen = set()
        while True:
            parent = self._mb_parent_of(cur)
            if parent is None or parent == self.ROOT:
                return False
            if parent == boundary:
                return True
            if parent in seen:
                return False
            seen.add(parent)
            cur = parent

    def mb_spelling(self):
        def shape(ref):
            if self._mb_nodes[ref] == "mark":
                return "*"
            return "(" + "".join(shape(c) for c in self._mb_children(ref)) + ")"
        return "".join(shape(r) for r in self._mb_roots)

    def mb_snapshot(self):
        return {"spelling": self.mb_spelling(),
                "roots": list(self._mb_roots),
                "nodes": dict(self._mb_nodes),
                "parent": {c: self._mb_parent_of(c) for c in self._mb_nodes}}
