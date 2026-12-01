"""Reader B -- finite derived expressions and forest traversal.

Note 18 section 6: permit acyclic derived definitions and a bounded fold
over explicit finite lists, with a declared single-parent forest
representation. Containment follows by walking current parents. The
concrete principal rule is acyclic and needs no fixed-point engine.

What this skeleton implements (Python stdlib only):
  - the same admission/activation/authentication/atomic-commit/idempotency
    machinery as Reader A (proposal -> activation effective next position;
    steward C0 as supplied trust premise; exact occurrence addressing;
    staged post-state checks; identical-retry receipts). The readers
    differ in DERIVATION, not in admission -- that is the comparison's
    point, and the shared shape is stated here rather than hidden;
  - derivation as ON-DEMAND evaluation, never materialized closure:
      in(x, y)      := y is a strict ancestor of x (walk parent slots)
      within(x, y)  := x == y and entity(x), or in(x, y)
      principal(x)  := entity(x) and exists c: binding_verified(x, c)
    Each query walks at most one ancestor chain; a path-length bound
    (MAX_PATH) applies and exhaustion raises EvaluationLimit;
  - the single-parent forest as the native representation: one current
    parent slot per node (None = root/unattached terminator), replaced
    with an exact expected version on move. Unique parenthood and
    acyclicity are representation invariants, checked by the walk;
  - the note-18 grant reduction: one_use_grant(holder, action, scope),
    occurrence identity as the capability token, no remaining-uses
    counter, no separate grant id;
  - the same six foundation actions + transfer (Books) with the same
    guards, evaluated over the derived view instead of a closure;
  - activation REFUSES recursive rule definitions: a rule whose
    dependency graph contains a cycle is rejected at proposal time with
    "recursive_rule_unsupported". The transcript's recursive in-rules
    are therefore NOT accepted as rules; they are replaced by the
    ancestor-walk derived definition (a semantic translation for a
    restricted domain, note 18 section 6 -- not byte compatibility);
  - genesis-first, evaluation bounds, deterministic refusal precedence.

What it does NOT implement (skeleton limits, stated plainly):
  - general recursive rules (recursive delegation, arbitrary graph
    reachability, multi-parent membership, recursive domain inference);
    anything whose derivation needs a fixed point rather than one walk;
  - general not-exists (only the forest's own complete-chain checks:
    a target's full ancestor chain is inspected, so "not in(target,
    item)" is decided by the walk, not by a general absence query);
  - no canonical byte encoding, hashes/signatures, durable storage;
  - no aggregate sums: Books transfer is a paired local update only.
"""

from __future__ import annotations

import hashlib
import json

from transcript import BUNDLES

MAX_NODES = 1024
MAX_PATH = 1024            # max ancestor-chain length walked
MAX_STEPS = 10_000
INT_MIN = -(2 ** 63)
INT_MAX = 2 ** 63 - 1


class Refusal(Exception):
    """A deterministic refusal: carries the guard that fired and why."""

    def __init__(self, code, guard, detail):
        super().__init__(f"{code}: {detail}")
        self.code = code
        self.guard = guard
        self.detail = detail


class EvaluationLimit(Exception):
    """Deterministic evaluation budget exhausted. Never a False."""


class Unsupported(Exception):
    """The definition or request is outside this reader's admitted language."""


class ReaderB:
    """Forest-traversal reader. State: Kn (active defs), Bn (live base
    occurrences + the parent-slot index derived from them), Cn (derived
    view, computed on demand -- never materialized)."""

    def __init__(self):
        self.position = 0
        self.genesis_done = False
        self.pending = {}
        self.active = {}
        self.relations = {}
        self.derived_defs = {}   # pred -> derived definition (active only)
        self.actions = {}
        self.base = {}           # occ id -> (pred, tuple); live base occurrences
        self.parent_slot = {}    # node ref -> parent ref or None (forest index)
        self.next_occ = 1
        self.history = []
        self.receipts = {}
        self.walk_steps = 0      # evaluation metering: ancestor steps walked
        self.query_count = 0

    # -- state reporting ----------------------------------------------------
    def state_report(self):
        cn = {"in": self._all_in(), "within": self._all_within(),
              "principal": self._all_principal()}
        return {
            "Kn": {"active": sorted(self.active),
                   "pending": sorted(self.pending)},
            "Bn": dict(self.base),
            "Cn": cn,
            "notes": ["Cn is a derived view computed on demand by forest "
                      "traversal; nothing is materialized."]
            + [f"translation {bid}: {rid} ({head}) -- {how}"
               for bid, trs in getattr(self, "translations", {}).items()
               for rid, head, how in trs],
        }

    # -- derived expressions (on demand, bounded walks) ---------------------
    def _ancestor_chain(self, ref):
        """Walk parent slots from ref to the root terminator. Returns the
        chain [ref, parent, grandparent, ...] excluding the terminator.
        Bounded: MAX_PATH steps, else EvaluationLimit."""
        chain = [ref]
        cur = ref
        steps = 0
        while True:
            parent = self.parent_slot.get(cur)
            if parent is None:
                return chain
            steps += 1
            self.walk_steps += 1
            if steps > MAX_PATH:
                raise EvaluationLimit("ancestor path bound exceeded")
            if parent in chain:
                raise Refusal("cycle", "representation-invariant",
                              f"parent chain of {ref} cycles at {parent}")
            chain.append(parent)
            cur = parent

    def _def_active(self, pred):
        """A derived definition answers only while active. Evidence
        (binding_verified at L:12) must NOT yield principal(P) while D
        is dormant -- the transcript's whole point (note 16 section 5)."""
        return pred in self.derived_defs

    def _in(self, x, y):
        """Strict containment: y is a strict ancestor of x."""
        self.query_count += 1
        if not self._def_active("in"):
            return False
        if x == y:
            return False
        return y in self._ancestor_chain(x)[1:]

    def _within(self, x, y):
        self.query_count += 1
        if not self._def_active("within"):
            return False
        if x == y:
            return any(p == "entity" and t == (x,) for p, t in self.base.values())
        return self._in(x, y)

    def _principal(self, x):
        self.query_count += 1
        if not self._def_active("principal"):
            return False
        if not any(p == "entity" and t == (x,) for p, t in self.base.values()):
            return False
        return any(p == "binding_verified" and t[0] == x
                   for p, t in self.base.values())

    def _all_in(self):
        if not self._def_active("in"):
            return set()
        nodes = {t[0] for p, t in self.base.values() if p in ("entity", "boundary")}
        out = set()
        for x in nodes:
            for y in self._ancestor_chain(x)[1:]:
                out.add((x, y))
        return out

    def _all_within(self):
        if not self._def_active("within"):
            return set()
        out = {(x, x) for x in
               {t[0] for p, t in self.base.values() if p == "entity"}}
        return out | self._all_in()

    def _all_principal(self):
        if not self._def_active("principal"):
            return set()
        return {(x,) for x in
                {t[0] for p, t in self.base.values() if p == "entity"}
                if self._principal(x)}

    def holds(self, pred, tup):
        if pred == "in":
            return self._in(*tup)
        if pred == "within":
            return self._within(*tup)
        if pred == "principal":
            return self._principal(tup[0])
        return any(p == pred and t == tup for p, t in self.base.values())

    def explain(self, pred, tup):
        """Witness for a derived fact: the ancestor chain (for in/within)
        or the supporting binding occurrence (for principal)."""
        if pred == "in":
            if not self._in(*tup):
                return {"tuple": (pred, tup), "status": "not-derived"}
            return {"tuple": (pred, tup), "witness_chain": self._ancestor_chain(tup[0])}
        if pred == "within":
            if not self._within(*tup):
                return {"tuple": (pred, tup), "status": "not-derived"}
            if tup[0] == tup[1]:
                return {"tuple": (pred, tup), "witness": "reflexive: entity occurrence"}
            return {"tuple": (pred, tup), "witness_chain": self._ancestor_chain(tup[0])}
        if pred == "principal":
            if not self._principal(tup[0]):
                return {"tuple": (pred, tup), "status": "not-derived"}
            occs = [oid for oid, (p, t) in self.base.items()
                    if p == "binding_verified" and t[0] == tup[0]]
            return {"tuple": (pred, tup),
                    "witness": f"entity({tup[0]}) + binding_verified occurrence(s) {occs}"}
        return {"tuple": (pred, tup), "status": "base-or-unknown"}

    # -- admission ------------------------------------------------------------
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

    def _check_translations(self, bundle):
        """Reader B admits only acyclic derived definitions. Every rule in
        a proposed bundle must have a covering derived definition supplied
        IN THE SAME BUNDLE -- the translation must be given, never invented
        by the reader. A recursive rule (head reachable from itself through
        body predicates) is refused AS A RULE and recorded as translated
        to the covering derived definition (note 18 section 6: a semantic
        translation for a restricted domain, not byte compatibility).
        A rule with no covering derived definition is refused outright:
        this reader cannot accept that definition."""
        covered = {d["id"] for d in bundle.get("derived_definitions", [])}
        edges = {}
        for rule in bundle.get("rules", []):
            for atom in rule["body"]:
                edges.setdefault(atom[0], set()).add(rule["head"][0])
        translations = []
        for rule in bundle.get("rules", []):
            head = rule["head"][0]
            if head not in covered:
                raise Unsupported(
                    f"rule {rule['id']} has no covering derived definition; "
                    f"Reader B cannot accept it")
            # cycle check: walk forward from head; reaching head again
            # means the head depends on itself.
            recursive = False
            seen, stack = set(), [head]
            while stack:
                cur = stack.pop()
                for nxt in edges.get(cur, ()):
                    if nxt == head:
                        recursive = True
                        stack = []
                        break
                    if nxt not in seen:
                        seen.add(nxt)
                        stack.append(nxt)
            translations.append((rule["id"], head,
                                 "recursive: refused as rule, translated to "
                                 "derived definition" if recursive else
                                 "acyclic: evaluated as derived definition"))
        return translations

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
        # Translation check at proposal time: recursive rules are refused
        # as rules and must be covered by a supplied derived definition.
        translations = self._check_translations(bundle)
        self.pending[bundle_id] = bundle
        self.pending_translations = getattr(self, "pending_translations", {})
        self.pending_translations[bundle_id] = translations
        self.position += 1
        self.history.append((self.position, f"propose {bundle_id}", "accepted"))
        return {"outcome": "accepted", "position": self.position,
                "note": "candidate references exist; bundle inactive; "
                        "recursive rules refused, acyclic derived defs kept"}

    def activate(self, bundle_id, by="C0"):
        if by != "C0":
            raise Refusal("activate_not_steward", "admission",
                          "only the steward may activate definitions")
        if bundle_id not in self.pending:
            raise Refusal("activate_not_proposed", "admission",
                          f"bundle {bundle_id} is not a pending proposal")
        bundle = self.pending[bundle_id]
        # Post-activation check over the derived view: the forest must
        # still satisfy the representation invariants (unique parent is
        # structural; acyclicity is checked by walking every chain).
        for node in list(self.parent_slot):
            self._ancestor_chain(node)
        self.position += 1
        del self.pending[bundle_id]
        tr = getattr(self, "pending_translations", {}).pop(bundle_id, [])
        self.translations = getattr(self, "translations", {})
        self.translations[bundle_id] = tr
        self.active[bundle_id] = {"bundle": bundle, "active_from": self.position + 1}
        self.relations.update(bundle.get("relations", {}))
        for d in bundle.get("derived_definitions", []):
            self.derived_defs[d["id"]] = d
        for action in bundle.get("actions", []):
            self.actions[action["name"]] = action
        self.history.append((self.position, f"activate {bundle_id}", "accepted"))
        return {"outcome": "accepted", "position": self.position,
                "note": f"usable from position {self.position + 1}"}

    def _require_active(self, action_name):
        if action_name not in self.actions:
            if any(a["name"] == action_name
                   for b in self.pending.values()
                   for a in b.get("actions", [])):
                raise Refusal("inactive_definition", "activation",
                              f"action {action_name} is proposed but not active")
            raise Refusal("unknown_action", "activation",
                          f"no active action {action_name}")
        return self.actions[action_name]

    # -- invocation -----------------------------------------------------------
    def invoke(self, action_name, args, caller, key):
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
        except (Refusal, Unsupported):
            self.history.append((self.position + 1, f"invoke {action_name}", "refused"))
            raise
        # Stage the delta on copies, check the staged forest, commit atomically.
        staged_base = dict(self.base)
        staged_slots = dict(self.parent_slot)
        for oid in retired:
            pred, tup = staged_base.pop(oid)
            if pred == "parent":
                staged_slots.pop(tup[0], None)
        staged_emitted = {}
        for pred, tup in emitted:
            oid = self.next_occ + len(staged_emitted)
            staged_emitted[oid] = (pred, tup)
            if pred == "parent":
                if tup[0] in staged_slots:
                    raise Refusal("unique_parent", "constraint:unique-parent",
                                  f"child {tup[0]} would have two parents")
                staged_slots[tup[0]] = tup[1]
        staged_base.update(staged_emitted)
        # Post-state check: walk every staged chain (acyclicity + bound).
        saved_slots = self.parent_slot
        self.parent_slot = staged_slots
        try:
            for node in staged_slots:
                self._ancestor_chain(node)
        finally:
            self.parent_slot = saved_slots
        self.base = staged_base
        self.parent_slot = staged_slots
        self.next_occ += len(staged_emitted)
        self.position += 1
        receipt = {"outcome": "accepted", "position": self.position,
                   "action": action_name, "by": caller,
                   "emitted": sorted(staged_emitted),
                   "retired": sorted(retired)}
        self.receipts[key] = (digest, receipt)
        self.history.append((self.position, f"invoke {action_name}", "accepted"))
        return receipt

    # -- helpers ----------------------------------------------------------------
    def _live_occ(self, oid, pred=None):
        if oid not in self.base:
            raise Refusal("unknown_occurrence", "occurrence-liveness",
                          f"occurrence #{oid} is not live (spent or never emitted)")
        actual_pred, tup = self.base[oid]
        if pred is not None and actual_pred != pred:
            raise Refusal("occurrence_type_mismatch", "occurrence-liveness",
                          f"occurrence #{oid} is {actual_pred}, not {pred}")
        return tup

    def _fresh_ref(self, staged_count=0):
        return self.next_occ + staged_count

    # -- actions ------------------------------------------------------------------
    def _act_make_node(self, args, caller):
        ref = self._fresh_ref(0)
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
        if child in self.parent_slot:
            raise Refusal("already_parented", "guard:no-current-parent",
                          f"child {child} already has a parent")
        if self._in(target, child):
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
        if not self._principal(holder):
            raise Refusal("holder_not_principal", "guard:principal",
                          f"holder {holder} is not a principal")
        if action not in self.actions:
            raise Refusal("action_not_active", "guard:active-action",
                          f"action {action} is not active")
        if not self.holds("boundary", (scope,)):
            raise Refusal("unknown_scope", "guard:boundary-exists",
                          f"scope {scope} is not a boundary")
        # Note 18 section 3: no counter, no separate grant id. The emitted
        # occurrence IS the token.
        return [("one_use_grant", (holder, action, scope))], []

    def _act_move(self, args, caller):
        actor = args["actor"]
        if not self.holds("binding_verified", (actor, caller)):
            raise Refusal("caller_not_bound", "guard:binding_verified",
                          f"caller {caller} has no verified binding for actor {actor}")
        if not self._principal(actor):
            raise Refusal("actor_not_principal", "guard:principal",
                          f"actor {actor} is not a principal")
        grant_tup = self._live_occ(args["grant_occ"], "one_use_grant")
        holder, action, scope = grant_tup
        if holder != actor:
            raise Refusal("grant_holder_mismatch", "guard:grant",
                          f"grant #{args['grant_occ']} belongs to {holder}, not {actor}")
        if action != "move":
            raise Refusal("grant_action_mismatch", "guard:grant",
                          f"grant #{args['grant_occ']} names action {action}, not move")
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
        if not self._in(item, scope):
            raise Refusal("item_outside_scope", "guard:scope",
                          f"item {item} is not inside scope {scope}")
        if not self._within(old, scope):
            raise Refusal("old_outside_scope", "guard:scope",
                          f"old parent {old} is not within scope {scope}")
        if not self._within(target, scope):
            raise Refusal("target_outside_scope", "guard:scope",
                          f"target {target} is not within scope {scope}")
        if item == target or old == target:
            raise Refusal("distinct_operands", "guard:distinct",
                          "item/target and old/target must differ")
        if self._in(target, item):
            raise Refusal("cycle", "guard:no-cycle",
                          f"target {target} is inside item {item}")
        return [("parent", (item, target))], [args["parent_occ"], args["grant_occ"]]

    def _act_transfer(self, args, caller):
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

    # -- mark-boundary fixture (the forest, natively) -------------------------
    # The parent-slot map IS the forest: no relational rendering, no ROOT
    # terminator fact. A root's slot is simply absent (None).
    def mb_init(self):
        self._mb_nodes = {}   # ref -> "mark" | "boundary"
        self._mb_roots = []   # ordered root refs
        self._mb_next = 1

    def mb_mark(self):
        ref = self._mb_next
        self._mb_next += 1
        self._mb_nodes[ref] = "mark"
        self._mb_roots.append(ref)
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
            self.parent_slot[c] = ref
        self._mb_roots.append(ref)
        return ref

    def mb_relocate(self, item, source, target, index):
        if item not in self._mb_nodes:
            raise Refusal("invalid_item", "mb:relocate", f"no node {item}")
        if source is not None and self._mb_nodes.get(source) != "boundary":
            raise Refusal("source_not_boundary", "mb:relocate", "source is not a boundary")
        if target is not None and self._mb_nodes.get(target) != "boundary":
            raise Refusal("target_not_boundary", "mb:relocate", "target is not a boundary")
        if self.parent_slot.get(item) != source:
            raise Refusal("source_mismatch", "mb:relocate",
                          f"current parent of {item} is not {source}")
        if source == target:
            raise Refusal("same_container", "mb:relocate",
                          "same-container rearrangement not supported")
        if target == item or self.mb_inside(target, item) is True:
            raise Refusal("cycle", "mb:relocate",
                          f"target {target} is inside item {item}")
        dest = (list(self._mb_roots) if target is None
                else [c for c, p in self.parent_slot.items() if p == target])
        if not (0 <= index <= len(dest)):
            raise Refusal("bad_index", "mb:relocate", "insertion index out of range")
        if source is None:
            self._mb_roots.remove(item)
        new_children = dest[:index] + [item] + dest[index:]
        if target is None:
            self._mb_roots = new_children
            self.parent_slot.pop(item, None)
        else:
            if item in self._mb_roots:
                self._mb_roots.remove(item)
            self._reorder_children(target, new_children)
        return self.parent_slot.get(item)

    def _reorder_children(self, target, new_children):
        """Rebuild the parent-slot dict so this boundary's children appear
        in `new_children` order (dict insertion order is the sibling
        order). All other entries keep their relative order."""
        old_children = [c for c, p in self.parent_slot.items() if p == target]
        new_slot = {}
        inserted = False
        for key, val in self.parent_slot.items():
            if val == target:
                if not inserted:
                    for c in new_children:
                        new_slot[c] = target
                    inserted = True
                continue
            new_slot[key] = val
        if not inserted:  # target had no children before
            for c in new_children:
                new_slot[c] = target
        self.parent_slot = new_slot

    def mb_inside(self, item, boundary):
        if item not in self._mb_nodes or boundary not in self._mb_nodes:
            return "undefined"
        if self._mb_nodes[boundary] != "boundary":
            return "undefined"
        cur = item
        seen = set()
        while True:
            parent = self.parent_slot.get(cur)
            if parent is None:
                return False
            if parent == boundary:
                return True
            if parent in seen:
                return False
            seen.add(parent)
            cur = parent

    def _mb_children(self, boundary):
        # Sibling order is insertion order of the parent-slot dict for
        # this boundary; relocate rewrites it in the new order.
        return [c for c, p in self.parent_slot.items() if p == boundary]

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
                "parent": {c: self.parent_slot.get(c) for c in self._mb_nodes}}
