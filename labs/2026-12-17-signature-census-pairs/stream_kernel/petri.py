"""Manufacturing/Petri nuance checker. Proposal/lab only, 2026-12-17.

Registration is not adoption. Sources: Grobelna & Karatkevich 2021
comparison (places/transitions/marking/enabled/live/deadlock/bounded;
places are not positions, tokens are not quantities in books) and
BitLedger Universal Domain §§3-4,9 (16 archetypes, 64 quantity types,
session/custom redefinition). This module tests what accounting pairs
cannot say: multi-kind consumption/production (transformation), WIP,
scrap/yield balance, capacity (bounded places), join/split, place
invariants, deadlock/liveness over a bounded reachable set. It is a
profile/Reader-shaped checker over book balances read as markings;
kernel.py untouched, no kernel law claimed.
"""
from dataclasses import dataclass, field
from typing import Optional

from .kernel import Verdict


@dataclass(frozen=True)
class Transition:
    name: str
    consumes: tuple          # ((place, kind, qty), ...) join = many inputs
    produces: tuple          # ((place, kind, qty), ...) split = many outputs
    duration: Optional[int] = None   # timing: declared, not kernel-checked


@dataclass
class Net:
    places: dict             # place -> capacity or None (unbounded)
    transitions: tuple
    marking: dict = field(default_factory=dict)  # (place, kind) -> qty

    def qty(self, place, kind):
        return self.marking.get((place, kind), 0)

    def enabled(self, t: Transition) -> bool:
        return all(self.qty(p, k) >= q for p, k, q in t.consumes)

    def fire(self, t: Transition) -> Optional[Verdict]:
        """None = fired. Refuses unenabled (join missing input) and
        capacity overflow (bounded place) without mutating marking."""
        if not self.enabled(t):
            missing = [(p, k, q - self.qty(p, k)) for p, k, q in t.consumes
                       if self.qty(p, k) < q]
            return Verdict.refuse(703, "transition not enabled: input short",
                                  f"{t.name} missing {missing}")
        new = dict(self.marking)
        for p, k, q in t.consumes:
            new[(p, k)] = new.get((p, k), 0) - q
        for p, k, q in t.produces:
            new[(p, k)] = new.get((p, k), 0) + q
        for place, cap in self.places.items():
            if cap is not None:
                total = sum(v for (p, _k), v in new.items() if p == place)
                if total > cap:
                    return Verdict.refuse(703, "place capacity exceeded",
                                          f"{place} {total} > {cap}")
        self.marking = {k: v for k, v in new.items() if v}
        return None

    def deadlocked(self) -> bool:
        return not any(self.enabled(t) for t in self.transitions)

    def reachable_deadlocks(self, bound: int = 200):
        """BFS over markings up to bound states. Returns (deadlock
        markings, states_seen, complete?) -- bounded, stated, never a
        liveness proof beyond the bound."""
        start = frozenset(self.marking.items())
        seen, frontier, dead = {start}, [dict(self.marking)], []
        while frontier and len(seen) <= bound:
            m = frontier.pop()
            probe = Net(self.places, self.transitions, dict(m))
            if probe.deadlocked():
                dead.append(m)
                continue
            for t in self.transitions:
                nxt = Net(self.places, self.transitions, dict(m))
                if nxt.fire(t) is None:
                    key = frozenset(nxt.marking.items())
                    if key not in seen:
                        seen.add(key)
                        frontier.append(nxt.marking)
        return dead, len(seen), len(seen) <= bound


def check_yield(qty_in: int, good: int, scrap: int, wip_delta: int,
                declared_loss: int = 0) -> Optional[Verdict]:
    """Scrap/yield accounting: in = good + scrap + WIP delta + declared
    loss. Undeclared disappearance refuses -- the manufacturing form
    of conservation pairs alone cannot express (kind changes)."""
    if min(qty_in, good, scrap, declared_loss) < 0:
        return Verdict.refuse(710, "yield quantities >= 0")
    if qty_in != good + scrap + wip_delta + declared_loss:
        return Verdict.refuse(703, "yield imbalance: in != good+scrap+wip+loss",
                              f"{qty_in} != {good}+{scrap}+{wip_delta}+{declared_loss}")
    return None


def check_place_invariant(net: Net, weights: dict, expected: int) -> Optional[Verdict]:
    """Place invariant: weighted token sum over (place,kind) is constant.
    Reader/profile check; kernel conservation is per-kind only."""
    total = sum(w * net.qty(p, k) for (p, k), w in weights.items())
    if total != expected:
        return Verdict.refuse(703, "place invariant broken",
                              f"weighted sum {total} != {expected}")
    return None
