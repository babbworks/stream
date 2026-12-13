#!/usr/bin/env python3
"""Narrow two-owner consent exercise for adopted in-rule C.

The grant data model, request IDs, scope and automatic handling are model
choices. Auto-acceptance is an unadopted proposal. No external delivery,
signature, timing, expiry, concurrent revoke/admit or complete authority
delegation is implemented.
"""
import json
from pricing import lifecycle, price


class Consent:
    def __init__(self, actor, boundary_owner, member_owner):
        self.actor = actor
        self.boundary_owner = boundary_owner
        self.member_owner = member_owner
        self.grants = set()
        self.pending = False
        self.admitted = False

    def missing(self):
        return sorted({owner for owner in (self.boundary_owner, self.member_owner)
                       if owner != self.actor and owner not in self.grants})

    def request(self):
        assert self.missing()
        self.pending = True

    def grant(self, owner):
        assert owner in (self.boundary_owner, self.member_owner)
        self.grants.add(owner)

    def revoke(self, owner):
        self.grants.discard(owner)

    def admit(self):
        missing = self.missing()
        if missing:
            return {'verdict': 'refused', 'missing_owners': missing}
        self.admitted = True
        self.pending = False
        return {'verdict': 'accepted', 'missing_owners': []}


def main():
    checks = {}
    # Foreign member and own boundary, then own member and foreign boundary.
    for name, boundary, member in [('foreign_member', 1, 2),
                                   ('foreign_boundary', 2, 1)]:
        c = Consent(1, boundary, member)
        before = c.admit()
        assert before == {'verdict': 'refused', 'missing_owners': [2]}
        c.request()
        c.grant(2)
        after = c.admit()
        assert after['verdict'] == 'accepted'
        c.revoke(2)
        assert c.admitted  # a later revoke does not undo a completed act
        checks[name] = {'before_grant': before, 'after_grant': after,
                        'completed_survives_revoke': c.admitted}
    c = Consent(1, 2, 3)
    c.request()
    c.grant(2)
    partial = c.admit()
    assert partial == {'verdict': 'refused', 'missing_owners': [3]} and c.pending
    c.grant(3)
    c.revoke(3)
    assert c.admit() == partial
    c.grant(3)
    assert c.admit()['verdict'] == 'accepted'
    checks['partial_then_revoked'] = partial
    same = Consent(1, 1, 1)
    assert same.admit()['verdict'] == 'accepted'
    checks['same_owner'] = 'accepted without grant'
    checks['priced_sequences'] = {k: price(v) for k, v in lifecycle('centre').items()
                                 if k.startswith('cross_owner')}
    print(json.dumps(checks, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
