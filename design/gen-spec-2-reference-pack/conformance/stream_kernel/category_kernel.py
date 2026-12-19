"""Kernel v3 category layer + bridge kinds. Proposal/lab, nothing adopted.

Wires category algebra into the kernel fold: opt-in kind axes declared
per board, pair computed from endpoints on two-leg postings, equation
invariant at seal, profile mode enforced/reported/absent.
Kernel books move one kind between boundaries; category pair joins two
kinds at one boundary -- post_pair writes debit-positive legs into the
same board.books fold, authority checked via kernel grants.

Bridge closure (this copy): post_pair and define_kind are bridge
purpose kinds in apply() (Q46 compilation in kernel.BRIDGE:
post_pair -> CREDIT/INSTANT/roles/grant-action "post";
define_kind -> DECLARE/INSTANT/roles/grant-action "define_kind"),
or they refuse named. The derived pair record is entered in the log
(act.data["pair"] on the accepted act in history) before the history
digest is chained, so history_digest, act_digest and effect_digest
all bind pair class/code; replaying the log reproduces books, pairs
and both digests. A claimed pair (data.claimed_pair, or a supplied
data.pair) that mismatches the derived record refuses named; the
record in the log is always the derived one, never the claim.

Debit-positive sign convention is ASSUMED throughout and named in
every pair record; it remains an owner decision, not settled here.
Profile mode is kernel configuration, not in the log: replay must
supply the same mode, and the mode bound in each pair record makes a
wrong-mode replay refuse rather than silently diverge.
"""
import copy

from .kernel import Kernel, Act, Verdict, OPEN, fold_name, _fold_ascii, _NameRefusal
from .category import (Axes, Kind, Ledger, Persistence, Sign, Claim,
                       Refusal, category_of, pair_class, pair_code)

CONVENTION = "debit-positive (assumed; owner decision pending)"


def axes_to_dict(axes):
    if axes is None:
        return None
    return {"persistence": axes.persistence.value,
            "sign": "debit" if axes.sign is Sign.DEBIT else "credit",
            "claim": axes.claim.value,
            "operating": axes.operating}


def axes_from_dict(d):
    """Parse the logged axes form. Raises Refusal on bad enum values;
    illegal triples are category_of's refusal, checked by caller."""
    if d is None:
        return None
    if not isinstance(d, dict):
        raise Refusal("category/axes-form", f"{d!r} is not an object")
    try:
        return Axes(Persistence(_fold_ascii(d["persistence"])),
                    {"debit": Sign.DEBIT, "credit": Sign.CREDIT}[_fold_ascii(d["sign"])],
                    Claim(_fold_ascii(d["claim"])), d["operating"])
    except (KeyError, ValueError) as e:
        raise Refusal("category/axes-form", f"{d!r}: {e}")


class CategoryKernel(Kernel):
    def __init__(self, mode="enforced"):
        super().__init__()
        mode = _fold_ascii(mode)
        assert mode in ("enforced", "reported", "absent")
        self.mode = mode
        self.kinds = {}      # (board, kind) -> Kind
        self.warnings = []
        self.pairs = []      # (board, boundary, class, code), categorized only

    # -- digests / snapshot / replay: category state is bound in -------
    def effect_state(self):
        out = super().effect_state()
        out["$category"] = {
            "mode": self.mode,
            "kinds": {f"{b}|{n}": {"unit": k.unit,
                                   "axes": axes_to_dict(k.axes),
                                   "category": (category_of(k.axes)
                                                if k.axes else None)}
                      for (b, n), k in sorted(self.kinds.items())},
            "pairs": [list(p) for p in self.pairs],
            "warnings": list(self.warnings),
        }
        return out

    def snapshot(self):
        snap = super().snapshot()
        snap["category"] = {"mode": self.mode,
                            "kinds": copy.deepcopy(self.kinds),
                            "pairs": list(self.pairs),
                            "warnings": list(self.warnings)}
        return snap

    @classmethod
    def restore(cls, snap):
        k = super().restore(snap)
        cat = snap.get("category")
        if cat is not None:
            k.mode = cat["mode"]
            k.kinds = copy.deepcopy(cat["kinds"])
            k.pairs = list(cat["pairs"])
            k.warnings = list(cat["warnings"])
            k._effect_digest = None
        return k

    @classmethod
    def replay(cls, acts, mode="enforced"):
        """Fold the log from genesis. Kind definitions and pair
        records are in the log; mode is configuration and must be
        supplied as it was (a mismatch refuses on the pair record)."""
        k = cls(mode=mode)
        for a in acts:
            k.apply(copy.deepcopy(a))
        return k

    # -- derived records, inserted before the digest (see Kernel) -----
    def _derive_record(self, act):
        try:
            if act.kind == "post_pair":
                legs = act.data.get("legs")
                if isinstance(legs, (list, tuple)) and all(
                        isinstance(l, (list, tuple)) and len(l) == 2
                        for l in legs):
                    # Normalise leg form so tuple/list submissions of
                    # the same posting have the same canonical digest.
                    act.data["legs"] = [[l[0], l[1]] for l in legs]
                record, bad = self._pair_record(
                    act.board, act.data.get("boundary"),
                    act.data.get("legs") or [])
                if bad is None and record is not None:
                    supplied = act.data.get("pair")
                    if supplied is None or _pair_matches(
                            supplied, record, require=tuple(record)):
                        act.data["pair"] = record
                    # Mismatched/partial supplied pair: leave it; the
                    # handler refuses it named at its precedence stage.
            elif act.kind == "define_kind" and "axes" in act.data:
                axes = axes_from_dict(act.data["axes"])
                derived = category_of(axes) if axes else None
                if act.data.get("category", derived) == derived:
                    act.data["category"] = derived
                # Forged category claim: leave it for the handler.
        except Exception:
            pass  # malformed claimed move: form/handler refuse named;
            # the hook itself never refuses and never raises

    def _pair_record(self, board, boundary, legs):
        """Derived pair record, or (None, Verdict) named refusal.
        Class/code are derived from endpoint axes, never claimed.
        No class/code is itself recorded, with its reason: compound
        (>2 legs), uncategorized endpoint, or absent mode."""
        norm = []
        for leg in legs:
            if not isinstance(leg, (list, tuple)) or len(leg) != 2:
                return None, Verdict.refuse(704, "post_pair leg form")
            norm.append([leg[0], leg[1]])
        kinds = []
        for name, _q in norm:
            k = self.kinds.get((board, name))
            if k is None:
                return None, Verdict.refuse(712, "book/unknown-kind", name)
            kinds.append(k)
        try:
            categories = [category_of(k.axes) if k.axes else None
                          for k in kinds]
        except Refusal as e:
            return None, Verdict.refuse(712, e.clause, str(e))
        cls = code = reason = None
        if self.mode == "absent":
            reason = "absent-mode"
        elif len(norm) != 2:
            reason = "compound-no-pair-class"
        elif not (kinds[0].axes and kinds[1].axes):
            reason = "uncategorized"
        else:
            try:
                cls = pair_class(kinds[0].axes, kinds[1].axes)
                code = pair_code(kinds[0].axes, kinds[1].axes)
            except Refusal as e:
                return None, Verdict.refuse(712, e.clause, str(e))
        return {"board": board, "boundary": boundary, "legs": norm,
                "class": cls, "code": code, "categories": categories,
                "mode": self.mode, "convention": CONVENTION,
                "reason": reason}, None

    # -- define_kind bridge kind ---------------------------------------
    def _do_define_kind(self, act, b):
        d = act.data
        bad, grant = self._authority(act, b, "define_kind",
                                     None, d["name"])
        if bad:
            return bad
        try:
            axes = axes_from_dict(d["axes"])
            category = category_of(axes) if axes else None
        except Refusal as e:
            return Verdict.refuse(712, e.clause, str(e))
        if d.get("category", category) != category:
            return Verdict.refuse(
                712, "category/claimed-category-mismatch: category is "
                     "derived from axes", f"claimed {d.get('category')!r} "
                     f"derived {category!r}")
        existing = self.kinds.get((act.board, d["name"]))
        if existing is not None or d["name"] in (b.units or {}):
            # opening-table declarations count (KIND-01 audit fix)
            return Verdict.refuse(
                712, "category/kind-redefinition refuses: chart is "
                     "log-bound, redefine would orphan pair records",
                d["name"])
        self.kinds[(act.board, d["name"])] = Kind(d["name"], d["unit"], axes)
        b.units[d["name"]] = d["unit"]
        act.data["category"] = category
        self._consume_grant(grant)
        return Verdict.ok("kind defined "
                          + (category or "uncategorized"))

    def define_kind(self, board, name, unit, axes=None, actor=None,
                    grant_id=None):
        """Convenience over apply(Act("define_kind", ...)): logged and
        grant-checked like any act. Actor defaults to the board owner
        (named here, not hidden); pass actor= for anyone else. A board
        that does not exist yet refuses -- kinds are declared on a
        board, after its opening act is in the log."""
        try:
            board = fold_name(board)
        except _NameRefusal as e:
            return Verdict.refuse(711, "canonical form: name grammar", str(e))
        if board not in self.boards:
            return Verdict.refuse(706, "unknown board", board)
        act = Act("define_kind", actor or self.boards[board].owner, board,
                  grant_id=grant_id,
                  data={"name": name, "unit": unit,
                        "axes": axes_to_dict(axes)})
        return self.apply(act)

    # -- post_pair bridge kind ------------------------------------------
    def _ledger_view(self, board):
        led = Ledger(mode=self.mode)
        for (b, n), k in self.kinds.items():
            if b == board:
                led.kinds[n] = k
        led.books = dict(self.boards[board].books)
        led.warnings = self.warnings
        return led

    def _do_post_pair(self, act, b):
        d = act.data
        boundary, legs = d["boundary"], [tuple(l) for l in d["legs"]]
        # Authority: one grant covering "post" for EVERY leg kind at
        # this boundary (order-independent; owner grant counts, Q47).
        bad, grant = self._authority(
            act, b, ("post",), boundary,
            kinds=[name for name, _q in legs])
        if bad:
            return bad
        # F4: pair posting touches one boundary; it must be admitted
        # (authority clause, before category law).
        bad = self._posting_admission_refusal(b, (boundary,))
        if bad:
            return bad
        for name, _q in legs:
            level = b.placement.get(name, "board")
            if level in ("main", "ancestor") and not (
                    grant.placement == OPEN
                    or (isinstance(grant.placement,
                                   (list, tuple, set, frozenset))
                        and level in grant.placement)):
                return Verdict.refuse(702, "posting above authority "
                                           "refuses", f"{name}:{level}")
        record, bad = self._pair_record(act.board, boundary, d["legs"])
        if bad:
            return bad
        # Claimed pair is checked against the derived record, never
        # trusted: a mismatch refuses named, nothing commits.
        for claim, require in ((d.get("claimed_pair"), ("class", "code")),
                               (d.get("pair"), tuple(record))):
            if claim is not None and not _pair_matches(
                    claim, record, require=require):
                return Verdict.refuse(
                    712, "category/claimed-pair-mismatch: pair class/"
                         "code are derived from endpoint axes",
                    f"claimed {claim!r} derived class={record['class']} "
                    f"code={record['code']} mode={record['mode']}")
        led = self._ledger_view(act.board)
        try:
            led.post(boundary, legs)  # conservation, per unit, debit+
        except Refusal as e:
            return Verdict.refuse(712, e.clause, str(e))
        b.books = led.books
        self._consume_grant(grant)
        act.data["pair"] = record
        if record["class"]:
            self.pairs.append((act.board, boundary,
                               record["class"], record["code"]))
        return Verdict.ok(f"pair posting "
                          f"{record['class'] or record['reason']} "
                          f"code={record['code']}")

    def post_pair(self, actor, board, boundary, legs, grant_id=None,
                  claimed_pair=None):
        """Convenience over apply(Act("post_pair", ...)): the posting,
        its pair record and its digest entry all go through apply().
        Legs [(kind, signed_qty)] debit-positive, sum zero per unit."""
        data = {"boundary": boundary,
                "legs": [[name, q] for name, q in legs]}
        if claimed_pair is not None:
            data["claimed_pair"] = claimed_pair
        return self.apply(Act("post_pair", actor, board,
                              grant_id=grant_id, data=data))

    def seal_equation(self, board, boundary):
        board, boundary = _fold_ascii(board), _fold_ascii(boundary)
        led = self._ledger_view(board)
        try:
            ok, uncat = led.seal(boundary)
        except Refusal as e:
            return Verdict.refuse(712, e.clause, str(e))
        return Verdict.ok(f"equation ok={ok} uncategorized={uncat}")


def _pair_matches(claim, record, require=()):
    """A claim matches iff it states every required field, states no
    unknown field, and every stated field equals the derived record.
    claimed_pair must state class+code; a supplied data.pair (replay)
    must be the full record. An empty claim is omission, not a match."""
    if not isinstance(claim, dict):
        return False
    if not set(require) <= set(claim) or not set(claim) <= set(record):
        return False
    return all(claim[k] == record[k] for k in claim)
