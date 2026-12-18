"""Kernel v3 category layer. Proposal/lab, nothing adopted.

Wires category algebra into kernel v2 fold: opt-in kind axes declared
per board, pair computed from endpoints on two-leg postings, equation
invariant at seal, profile mode enforced/reported/absent.
Kernel books move one kind between boundaries; category pair joins two
kinds at one boundary -- post_pair writes debit-positive legs into the
same board.books fold, authority checked via kernel grants.
"""
from .kernel import Kernel, Act, Verdict
from .category import Axes, Kind, Ledger, Refusal, category_of, pair_class, pair_code

class CategoryKernel(Kernel):
    def __init__(self, mode="enforced"):
        super().__init__()
        assert mode in ("enforced", "reported", "absent")
        self.mode = mode
        self.kinds = {}      # (board, kind) -> Kind
        self.warnings = []
        self.pairs = []      # (board, boundary, class, code) computed, not stored in log

    def define_kind(self, board, name, unit, axes=None):
        """Opt-in axes; illegal triple refuses. Uncategorized legal."""
        if axes is not None:
            try: category_of(axes)
            except Refusal as e: return Verdict.refuse(712, e.clause, str(e))
        self.kinds[(board, name)] = Kind(name, unit, axes)
        if board in self.boards:
            self.boards[board].units[name] = unit
        return Verdict.ok("kind defined" + (" categorized" if axes else " uncategorized"))

    def _ledger_view(self, board):
        led = Ledger(mode=self.mode)
        for (b, n), k in self.kinds.items():
            if b == board: led.kinds[n] = k
        led.books = dict(self.boards[board].books)
        led.warnings = self.warnings
        return led

    def post_pair(self, actor, board, boundary, legs, grant_id=None):
        """Two-or-more leg posting at one boundary, debit-positive,
        legs [(kind, signed_qty)] sum zero per unit. Authority: post
        grant on board (owner grant counts, Q47). Pair computed for
        2-leg categorized postings; claimed code mismatch refuses."""
        if board not in self.boards:
            return Verdict.refuse(704, "unknown board", board)
        b = self.boards[board]
        act = Act("post", actor, board, grant_id=grant_id)
        bad, grant = self._authority(act, b, ("post",), boundary, legs[0][0] if legs else None)
        if bad: return bad
        led = self._ledger_view(board)
        try:
            # pair computation before commit
            code = cls = None
            if len(legs) == 2 and self.mode != "absent":
                ka = led.kinds.get(legs[0][0]); kb = led.kinds.get(legs[1][0])
                if ka and kb and ka.axes and kb.axes:
                    cls = pair_class(ka.axes, kb.axes)
                    code = pair_code(ka.axes, kb.axes)
            led.post(boundary, legs)
        except Refusal as e:
            return Verdict.refuse(712, e.clause, str(e))
        b.books = led.books
        self._consume_grant(grant)
        if cls: self.pairs.append((board, boundary, cls, code))
        return Verdict.ok(f"pair posting {cls or 'uncategorized'} code={code}")

    def seal_equation(self, board, boundary):
        led = self._ledger_view(board)
        try:
            ok, uncat = led.seal(boundary)
        except Refusal as e:
            return Verdict.refuse(712, e.clause, str(e))
        return Verdict.ok(f"equation ok={ok} uncategorized={uncat}")
