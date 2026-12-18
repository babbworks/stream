"""Optional accounting-pairs layer beside kernel v2. Proposal/lab only.

Morgen tap 2026-12-17 19:07 EST: fold pairs crosswalk into signature
census lab. Nothing adopted; kernel.py is untouched. This module is an
adapter/profile-shaped check, NOT kernel law: crosswalk lab 2026-12-09
§6.1 says do not add pair/archetype code meanings to the kernel. What
it tests is the candidate encoding: a `to` act's endpoint kind-classes
compute the pair code (derived, never stored as verb), illegal claimed
codes refuse, normal/reversal mode derives from signed direction, and
BitLedger Direction/Status/Completeness map to D / hold-posted / phase.

Sources (read 2026-12-17):
- labs/2026-12-09-pairs-and-flow-archetypes-crosswalk-codex
  crosswalk-v0.1-2026-12-09.md §§2-5 (28 workbook rows, 14 Pairs codes
  with normal/reversal/edge, 16 archetypes, signed-posting candidate:
  credit book -> debit book, U phrase; D reverses endpoints).
- labs/2026-12-08 resource-class lab (axes separate; resource/record
  class orthogonal to account category).
- pairs/modules/pairs.py PAIRS (14, normal/reversal/edge text),
  pairs/lib/entry.py infer_pair (type pair -> code, compound escape).
- Q54 full 128 signature census before adoption; Q53 typed values;
  Q57 m explicit-open / typed zero (kernel v2 _validate_m_for_relation).
"""
from dataclasses import dataclass
from typing import Optional

from .kernel import Phase, Verdict, coord_of

# Seven workbook account categories. Kind-class of a book endpoint,
# declared by the accounting profile; never inferred from a name.
CATEGORIES = ("op_expense", "nonop_expense", "op_income", "nonop_income",
              "asset", "liability", "equity")

# Workbook 28 rows: id -> (cat1, cat2, group, source code or None,
# U signed-posting endpoints (credit/source -> debit/destination)).
# Transcribed from crosswalk §3 table. D phrase reverses endpoints.
WORKBOOK = {
    "X01": ("op_expense", "asset", "exchange", "0000", ("asset", "op_expense")),
    "X02": ("op_expense", "liability", "exchange", "0001", ("liability", "op_expense")),
    "X03": ("nonop_expense", "asset", "exchange", "0010", ("asset", "nonop_expense")),
    "X04": ("nonop_expense", "liability", "exchange", "0011", ("liability", "nonop_expense")),
    "X05": ("op_income", "asset", "exchange", "0100", ("op_income", "asset")),
    "X06": ("op_income", "liability", "exchange", "0101", ("liability", "op_income")),
    "X07": ("nonop_income", "asset", "exchange", "0110", ("nonop_income", "asset")),
    "X08": ("nonop_income", "liability", "exchange", "0111", ("liability", "nonop_income")),
    "X09": ("asset", "liability", "exchange", "1000", ("liability", "asset")),
    "X10": ("asset", "equity", "exchange", "1001", ("equity", "asset")),
    "X11": ("liability", "equity", "exchange", "1010", ("liability", "equity")),
    "X12": ("asset", "asset", "exchange", "1011", ("asset", "asset")),
    "X13": ("liability", "liability", "exchange", "1100", ("liability", "liability")),
    "X14": ("equity", "equity", "exchange", "1101", ("equity", "equity")),
    "C01": ("op_income", "equity", "closing", None, ("equity", "op_income")),
    "C02": ("nonop_income", "equity", "closing", None, ("equity", "nonop_income")),
    "C03": ("op_expense", "equity", "closing", None, ("equity", "op_expense")),
    "C04": ("nonop_expense", "equity", "closing", None, ("equity", "nonop_expense")),
    "B01": ("op_income", "op_expense", "barter-netting", "1110", ("op_income", "op_expense")),
    "B02": ("op_income", "nonop_expense", "barter-netting", "1110", ("op_income", "nonop_expense")),
    "B03": ("nonop_income", "op_expense", "barter-netting", "1110", ("nonop_income", "op_expense")),
    "B04": ("nonop_income", "nonop_expense", "barter-netting", "1110", ("nonop_income", "nonop_expense")),
    "R01": ("op_expense", "op_expense", "reclassification", "1110", ("op_expense", "op_expense")),
    "R02": ("nonop_expense", "nonop_expense", "reclassification", "1110", ("nonop_expense", "nonop_expense")),
    "R03": ("op_expense", "nonop_expense", "reclassification", "1110", ("nonop_expense", "op_expense")),
    "R04": ("op_income", "op_income", "reclassification", "1110", ("op_income", "op_income")),
    "R05": ("nonop_income", "nonop_income", "reclassification", "1110", ("nonop_income", "nonop_income")),
    "R06": ("op_income", "nonop_income", "reclassification", "1110", ("op_income", "nonop_income")),
}

# Pairs app 14 codes: normal/reversal/edge text (pairs.py PAIRS) and the
# signed direction (credit -> debit) of the app's *normal* case.
# normal_dir is U-direction for 11 codes; 1010 normal (equity converts
# to liability) is workbook D; 0101/0111 app-normal conflicts with the
# workbook phrase (crosswalk §4 flags 0101; 0111 app normal is income
# on credit, workbook U is liability release/forgiveness) -> None,
# mode unmapped until owner/profile settles, never guessed.
PAIRS14 = {
    "0000": ("Pay operating expense from bank", "Supplier refund received",
             "Prepaid expense reclassification", ("asset", "op_expense")),
    "0001": ("Expense incurred on credit", "Credit card charge reversed",
             "Accrued expense adjustment", ("liability", "op_expense")),
    "0010": ("Amortization or non-core expense", "Non-op expense reversal",
             "Asset impairment write-down", ("asset", "nonop_expense")),
    "0011": ("Interest expense on loan", "Interest adjustment/reversal",
             "Penalty accrued on debt", ("liability", "nonop_expense")),
    "0100": ("Revenue received as cash/deposit", "Client refund issued",
             "Barter or trade exchange", ("op_income", "asset")),
    "0101": ("Revenue earned, not yet received", "Accrued revenue reversed",
             "Deferred revenue recognition", None),
    "0110": ("One-time income received", "One-time income reversed",
             "Gain on sale of asset", ("nonop_income", "asset")),
    "0111": ("Non-op income on credit", "Credit income reversed",
             "Debt forgiveness as income", None),
    "1000": ("Asset acquired on credit (loan)", "Loan payment from bank",
             "Refinancing existing debt", ("liability", "asset")),
    "1001": ("Owner invests into business", "Owner draws from business",
             "Dividend or distribution", ("equity", "asset")),
    "1010": ("Equity converts to liability", "Liability converts to equity",
             "Shareholder loan reclassification", ("equity", "liability")),
    "1011": ("Internal transfer between assets", "Reverse internal transfer",
             "Deposit to savings or investment", ("asset", "asset")),
    "1100": ("Liability assumed/transferred in", "Liability transferred out",
             "Refinance one loan with another", ("liability", "liability")),
    "1101": ("Equity reallocated in", "Equity reallocated out",
             "Retained earnings closing entry", ("equity", "equity")),
}

CONTROLS = {"1110": "correction/netting (inference suspended)",
            "1111": "compound continuation"}

# Universal Domain 16 archetypes: separate layer, crosswalk §5 status.
ARCHETYPES = {
    "0000": ("Source to Sink", "candidate"), "0001": ("Parent to Child", "partial"),
    "0010": ("Debtor to Creditor", "partial"), "0011": ("Mutual Exchange", "candidate"),
    "0100": ("Loss / Dissipation", "partial"), "0101": ("Generation / Input", "candidate"),
    "0110": ("Reservation / Escrow", "partial"), "0111": ("Repayment / Return", "partial"),
    "1000": ("Transformation", "partial"), "1001": ("Distribution", "candidate"),
    "1010": ("Aggregation", "candidate"), "1011": ("Internal Transfer", "candidate"),
    "1100": ("Obligation Transfer", "partial"), "1101": ("State Commit", "partial"),
    "1110": ("Correction / Void", "partial"), "1111": ("Compound Continuation", "no-direct-equivalent"),
}

_BY_CATS = {frozenset((a, b)): rid for rid, (a, b, *_rest) in WORKBOOK.items()}


@dataclass(frozen=True)
class PairReading:
    workbook_row: str
    group: str
    code: Optional[str]        # 14 exchange code, 1110, or None (closing)
    phrase: str                # U or D (workbook directional phrase)
    mode: Optional[str]        # normal / reversal / None unmapped
    edge: Optional[str]        # named edge case text; never derived


def compute_pair(src_cat: str, dst_cat: str) -> Optional[PairReading]:
    """Pair code computed from endpoint kind-classes + signed direction.

    src = credit-posted book category, dst = debit-posted (crosswalk §3
    candidate). Returns None for unknown category (illegal pair).
    Same-category rows: direction is identity-level, phrase U by
    convention, mode normal by convention -- both flagged in report.
    """
    if src_cat not in CATEGORIES or dst_cat not in CATEGORIES:
        return None
    rid = _BY_CATS[frozenset((src_cat, dst_cat))]
    _a, _b, group, code, u_dir = WORKBOOK[rid]
    phrase = "U" if (src_cat, dst_cat) == u_dir else "D"
    mode = edge = None
    if code in PAIRS14:
        _n, _r, edge, normal_dir = PAIRS14[code]
        if normal_dir is not None:
            mode = "normal" if (src_cat, dst_cat) == normal_dir else "reversal"
    return PairReading(rid, group, code, phrase, mode, edge)


def check_to_pair(c: int, src_cat, dst_cat, claimed_code=None,
                  claimed_mode=None, legs: int = 2) -> Optional[Verdict]:
    """Legality check for a `to` act under the accounting profile.

    None = legal. Refusals reuse kernel codes: 600 unmappable/illegal
    pair, 704 absent endpoint class, 710 form (compound/code claim).
    """
    coord = coord_of(c)
    if coord.r != 3:
        return Verdict.refuse(600, "pairs layer applies to to-relation only",
                              f"c={c} relation index {coord.r}")
    if legs != 2:
        if claimed_code != "1111":
            return Verdict.refuse(710, "compound entry requires 1111 continuation",
                                  f"legs={legs} claimed={claimed_code}")
        return None
    if src_cat is None or dst_cat is None:
        return Verdict.refuse(704, "endpoint kind-class required for to under "
                              "accounting profile (explicit, never inferred)")
    reading = compute_pair(src_cat, dst_cat)
    if reading is None:
        return Verdict.refuse(600, "illegal pair: unknown endpoint kind-class",
                              f"{src_cat} -> {dst_cat}")
    if claimed_code is not None and claimed_code != reading.code:
        return Verdict.refuse(600, "claimed pair code != computed pair code",
                              f"claimed {claimed_code} computed {reading.code} "
                              f"({reading.workbook_row} {reading.group})")
    if claimed_mode == "edge":
        return Verdict.refuse(600, "edge mode is never derived from endpoints; "
                              "name the edge event in profile data",
                              reading.edge or "no edge case named")
    if claimed_mode is not None and claimed_mode != reading.mode:
        return Verdict.refuse(600, "claimed mode != derived mode",
                              f"claimed {claimed_mode} derived {reading.mode} "
                              f"({reading.workbook_row})")
    return None


def map_direction_status_completeness(direction_bit, status, completeness,
                                      phase: Phase, d_bit: int,
                                      held: bool) -> Optional[Verdict]:
    """BitLedger bits 37-40 candidate mapping (Dec 3 drafted, undecided):
    Direction <-> D, Status paid/accrued <-> posted/held (reserve),
    Completeness full/partial <-> instant/begin phase. Inconsistent
    combinations refuse; sample phase posts nothing, so paid/sample
    and held/sample refuse."""
    if direction_bit not in (0, 1) or direction_bit != d_bit:
        return Verdict.refuse(710, "Direction bit must match coordinate D",
                              f"direction={direction_bit} D={d_bit}")
    if status not in ("paid", "accrued"):
        return Verdict.refuse(710, "Status paid|accrued", str(status))
    if completeness not in ("full", "partial"):
        return Verdict.refuse(710, "Completeness full|partial", str(completeness))
    if phase is Phase.SAMPLE:
        return Verdict.refuse(710, "sample posts nothing: no paid/accrued status")
    if status == "accrued" and not held:
        return Verdict.refuse(710, "accrued status requires hold/reserve, not posted")
    if status == "paid" and held:
        return Verdict.refuse(710, "paid status cannot still be held")
    if completeness == "partial" and phase is Phase.INSTANT:
        return Verdict.refuse(710, "partial completeness is begin, not instant")
    if completeness == "full" and phase is Phase.BEGIN:
        return Verdict.refuse(710, "full completeness cannot be open begin")
    return None
