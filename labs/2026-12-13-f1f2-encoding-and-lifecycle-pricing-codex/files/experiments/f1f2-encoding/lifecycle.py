#!/usr/bin/env python3
"""Explicit candidate horizon/stratum/closure state checks; not a kernel."""
import json
from pricing import lifecycle, price


class Board:
    def __init__(self, horizon, mode, *, enforce_horizon=True):
        assert mode in ('consuming', 'holding') and horizon > 0
        self.horizon = horizon
        self.mode = mode
        self.enforce_horizon = enforce_horizon
        self.t = 0
        self.spent = 0
        self.suspended = False
        self.closed = False
        self.offers = []
        self.promotions = set()

    def advance(self, to):
        assert to >= self.t
        if not self.suspended or self.mode == 'consuming':
            self.spent += to - self.t
        self.t = to

    def eligible(self):
        return not self.closed and (not self.enforce_horizon or self.spent < self.horizon)

    def suspend(self):
        if not self.eligible() or self.suspended:
            return 'refused'
        self.suspended = True
        return 'accepted'

    def resume(self):
        if not self.suspended or not self.eligible():
            return 'refused'
        self.suspended = False
        return 'accepted'

    def act(self):
        return 'accepted' if self.eligible() and not self.suspended else 'refused'

    def promote(self, source, identity):
        if source != 'reported' or identity in self.promotions or not self.eligible():
            return 'refused'
        self.promotions.add(identity)
        return 'accepted'

    def offer_close(self, child):
        if not self.eligible():
            return 'refused'
        self.offers.append(child)
        return 'accepted'


def run_case(mode, enforce=True):
    b = Board(10, mode, enforce_horizon=enforce)
    b.advance(3)
    assert b.suspend() == 'accepted'
    b.advance(12)
    result = b.resume()
    return {'mode': mode, 'enforce_horizon': enforce, 'resume_at': 12,
            'elapsed_charged': b.spent, 'resume': result,
            'next_act': b.act()}


def main():
    consuming = run_case('consuming')
    holding = run_case('holding')
    no_horizon = run_case('consuming', enforce=False)
    assert consuming['resume'] == 'refused' and consuming['next_act'] == 'refused'
    assert holding['resume'] == 'accepted' and holding['next_act'] == 'accepted'
    assert no_horizon['resume'] == 'accepted' and no_horizon['next_act'] == 'accepted'
    b = Board(10, 'consuming')
    assert b.promote('reported', (1, 2, 3)) == 'accepted'
    assert b.promote('reported', (1, 2, 3)) == 'refused'
    assert b.promote('enacted', (1, 2, 4)) == 'refused'
    child = Board(10, 'holding')
    assert b.offer_close('child') == 'accepted' and not child.closed
    out = {'horizon': [consuming, holding, no_horizon],
           'promotion': 'reported identity promoted once; enacted source refused by model',
           'close_offer': 'offer recorded; child remains open',
           'prices': {k: price(v) for k, v in lifecycle('centre').items()
                      if k in ('initiate', 'suspend_resume_consuming',
                               'suspend_resume_holding', 'promote', 'close_offer')},
           'qualification': 'deterministic candidate model, not a STREAM legality proof'}
    print(json.dumps(out, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
