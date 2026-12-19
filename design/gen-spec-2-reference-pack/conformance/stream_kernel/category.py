"""Category algebra lab. Proposal/lab only, nothing adopted.

Kind axes (opt-in): persistence stock/flow, normal sign debit/credit,
claim held/owed/residual (stock) or in/out (flow). Five categories
derived; contra triples named; other triples illegal.
Operating/non-operating is profile refinement, not kernel axis.
"""
import copy
import re
from dataclasses import dataclass, field
from enum import Enum

# Case-folding law (2026-12-19): kind/boundary names fold A-Z and
# must match the closed core grammar; unit strings stay exact.
_CORE_RE=re.compile(r"^[a-z][a-z0-9]*([-_][a-z0-9]+)*$")
def _fold_name(value,form="core"):
    if not isinstance(value,str):
        raise Refusal("category/name-form",repr(value))
    folded=value.translate(str.maketrans(
        "ABCDEFGHIJKLMNOPQRSTUVWXYZ","abcdefghijklmnopqrstuvwxyz"))
    if folded=="open":
        raise Refusal("category/name-form",repr(value))
    if form=="boundary" and folded.startswith("outside:"):
        rest=folded[len("outside:"):]
        if len(rest)<=32 and _CORE_RE.match(rest): return folded
        raise Refusal("category/name-form",repr(value))
    if len(folded)>32 or not _CORE_RE.match(folded):
        raise Refusal("category/name-form",repr(value))
    return folded

class Refusal(Exception):
    def __init__(self, clause, msg=""):
        self.clause=clause; super().__init__(f"{clause}: {msg}")

class Persistence(Enum): STOCK="stock"; FLOW="flow"
class Sign(Enum): DEBIT=1; CREDIT=-1
class Claim(Enum):
    HELD="held"; OWED="owed"; RESIDUAL="residual"; IN="in"; OUT="out"

@dataclass(frozen=True)
class Axes:
    persistence: Persistence; sign: Sign; claim: Claim
    operating: bool|None=None  # profile refinement only

# Derived, not stipulated list: valid triple -> category
_DERIVED={
 (Persistence.STOCK,Sign.DEBIT,Claim.HELD):"asset",
 (Persistence.STOCK,Sign.CREDIT,Claim.OWED):"liability",
 (Persistence.STOCK,Sign.CREDIT,Claim.RESIDUAL):"equity",
 (Persistence.FLOW,Sign.CREDIT,Claim.IN):"income",
 (Persistence.FLOW,Sign.DEBIT,Claim.OUT):"expense",
}
# Contra: same claim, flipped sign (contra-asset etc.) legal but anomalous
_CONTRA={
 (Persistence.STOCK,Sign.CREDIT,Claim.HELD):"contra_asset",
 (Persistence.STOCK,Sign.DEBIT,Claim.OWED):"contra_liability",
 (Persistence.STOCK,Sign.DEBIT,Claim.RESIDUAL):"contra_equity",
 (Persistence.FLOW,Sign.DEBIT,Claim.IN):"contra_income",
 (Persistence.FLOW,Sign.CREDIT,Claim.OUT):"contra_expense",
}
def category_of(axes):
    key=(axes.persistence,axes.sign,axes.claim)
    if key in _DERIVED: return _DERIVED[key]
    if key in _CONTRA: return _CONTRA[key]
    raise Refusal("category/illegal-axes",str(key))

def workbook_category(axes):
    c=category_of(axes)
    if c in ("income","expense"):
        if axes.operating is None: raise Refusal("category/operating-undeclared",c)
        return ("op_" if axes.operating else "nonop_")+c
    return c

# Pair classification derived from axes of both endpoints.
def pair_class(a,b):
    ca,cb=category_of(a),category_of(b)
    base={c.replace("contra_","") for c in (ca,cb)}
    fa,fb=a.persistence==Persistence.FLOW,b.persistence==Persistence.FLOW
    if fa and fb:
        return "barter-netting" if a.sign!=b.sign else "reclassification"
    if fa!=fb:
        stock = cb if fa else ca
        return "closing" if stock.replace("contra_","")=="equity" else "exchange"
    return "exchange"

# 14 BitLedger exchange codes: bit order stipulated (table), pair set
# derived. Bits: [flow?0:1][income?1:0 / stock-pair hi][... ] -- we encode
# canonically from workbook categories and verify against crosswalk table.
_CODE_TABLE={
 frozenset(("op_expense","asset")):"0000", frozenset(("op_expense","liability")):"0001",
 frozenset(("nonop_expense","asset")):"0010", frozenset(("nonop_expense","liability")):"0011",
 frozenset(("op_income","asset")):"0100", frozenset(("op_income","liability")):"0101",
 frozenset(("nonop_income","asset")):"0110", frozenset(("nonop_income","liability")):"0111",
 frozenset(("asset","liability")):"1000", frozenset(("asset","equity")):"1001",
 frozenset(("liability","equity")):"1010",
}
def pair_code(a,b):
    cls=pair_class(a,b)
    if cls=="closing": return None  # codeless, as crosswalk
    if cls in ("barter-netting","reclassification"): return "1110"
    wa,wb=workbook_category(a),workbook_category(b)
    if wa==wb:  # same stock category: 1011/1100/1101
        return {"asset":"1011","liability":"1100","equity":"1101"}[wa]
    try: return _CODE_TABLE[frozenset((wa,wb))]
    except KeyError: raise Refusal("category/no-pair-code",f"{wa}/{wb}")

@dataclass
class Kind:
    name:str; unit:str; axes:Axes|None=None  # None = uncategorized opt-out

class Ledger:
    """Books fold: (boundary,kind)->signed balance debit-positive.
    Profile mode enforced/reported/absent for category law."""
    def __init__(self, mode="enforced"):
        assert mode in ("enforced","reported","absent")
        self.mode=mode; self.kinds={}; self.books={}; self.warnings=[]
    def define(self,kind):
        if kind.axes is not None: category_of(kind.axes)  # illegal refuses always
        kind=copy.deepcopy(kind); kind.name=_fold_name(kind.name)
        self.kinds[kind.name]=kind
    def post(self,boundary,legs):
        """legs: list (kind, signed_qty debit+) must sum zero per unit."""
        boundary=_fold_name(boundary,"boundary")
        legs=[(_fold_name(name),q) for name,q in legs]
        by_unit={}
        for name,q in legs:
            if name not in self.kinds: raise Refusal("book/unknown-kind",name)
            if q==0: raise Refusal("book/zero-leg",name)
            by_unit.setdefault(self.kinds[name].unit,0); by_unit[self.kinds[name].unit]+=q
        if any(v!=0 for v in by_unit.values()):
            raise Refusal("book/unbalanced",str(by_unit))
        # category pair check for 2-leg categorized postings
        if len(legs)==2 and self.mode!="absent":
            ka,kb=(self.kinds[n] for n,_ in legs)
            if ka.axes and kb.axes:
                code=pair_code(ka.axes,kb.axes)  # may refuse illegal
                cls=pair_class(ka.axes,kb.axes)
                if cls=="closing" and self.mode=="enforced":
                    pass # closing legal, codeless
        for name,q in legs:  # book birth: first leg creates key
            self.books[(boundary,name)]=self.books.get((boundary,name),0)+q
        self._sign_anomalies(boundary)
    def _sign_anomalies(self,boundary):
        for (b,name),bal in self.books.items():
            if b!=boundary: continue
            k=self.kinds[name]
            if k.axes is None or bal==0: continue
            normal=k.axes.sign.value
            if (bal>0)!=(normal>0):
                msg=f"sign-anomaly {boundary}/{name} bal={bal} normal={k.axes.sign.name}"
                if self.mode=="enforced": self.warnings.append(msg)  # named, not refused: overdraft real
                elif self.mode=="reported": self.warnings.append(msg)
    def equation(self,boundary):
        boundary=_fold_name(boundary,"boundary")
        """A = L+E+I-X over categorized kinds; returns (lhs,rhs,uncategorized)."""
        tot={"asset":0,"liability":0,"equity":0,"income":0,"expense":0}
        uncat=0
        for (b,name),bal in self.books.items():
            if b!=boundary: continue
            k=self.kinds[name]
            if k.axes is None: uncat+=bal; continue
            c=category_of(k.axes).replace("contra_","")
            # convert debit-positive balance to category-normal magnitude
            tot[c]+= bal*k.axes.sign.value if not category_of(k.axes).startswith("contra_") else -bal*k.axes.sign.value
        lhs=tot["asset"]; rhs=tot["liability"]+tot["equity"]+tot["income"]-tot["expense"]
        return lhs,rhs,uncat
    def seal(self,boundary):
        boundary=_fold_name(boundary,"boundary")
        lhs,rhs,uncat=self.equation(boundary)
        ok=(lhs==rhs)
        if not ok and self.mode=="enforced":
            raise Refusal("category/equation",f"A={lhs} L+E+I-X={rhs}")
        if not ok and self.mode=="reported":
            self.warnings.append(f"equation A={lhs} rhs={rhs}")
        return ok,uncat
    def close_flows(self,boundary,equity_kind):
        boundary=_fold_name(boundary,"boundary")
        equity_kind=_fold_name(equity_kind)
        """Flow balances disposition into equity; returns closing legs posted."""
        legs=[]
        for (b,name),bal in list(self.books.items()):
            if b!=boundary or bal==0: continue
            k=self.kinds[name]
            if k.axes and k.axes.persistence==Persistence.FLOW:
                legs.append((name,-bal)); legs.append((equity_kind,bal))
        # post per flow to keep pair_class closing semantics checkable
        pairs=[legs[i:i+2] for i in range(0,len(legs),2)]
        for p in pairs: self.post(boundary,p)
        return pairs
