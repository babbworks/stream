#!/usr/bin/env python3
"""Narrow two-owner consent exercise for adopted in-rule C.

Scoped, revocable auto-acceptance is owner-decided in d-112; its concrete
grant representation and implementation remain open. This small executable
model stipulates scope matching and a [start,end) validity interval. No external
delivery, signature, live-clock reevaluation, concurrent revoke/admit or
complete authority delegation is implemented.
"""
import json
from pricing import AUTO_SCOPE, OP, decode, encode, lifecycle, price


class AutoGrant:
    REQUIRED = {'action', 'counterparty', 'kind', 'boundary', 'limit',
                'uses', 'valid_from', 'valid_until'}

    def __init__(self, grantor, grant_id, **scope):
        if set(scope) != self.REQUIRED or any(value is None for value in scope.values()):
            raise ValueError('typed absence: auto-grant scope incomplete')
        if scope['uses'] <= 0 or scope['limit'] <= 0 or scope['valid_until'] <= scope['valid_from']:
            raise ValueError('invalid scope bound')
        self.grantor, self.grant_id = grantor, grant_id
        self.scope = dict(scope)
        self.remaining = scope['uses']
        self.live = True

    def allows(self, request):
        s = self.scope
        return (self.live and self.remaining > 0
                and request['action'] == s['action']
                and request['counterparty'] == s['counterparty']
                and request['kind'] == s['kind']
                and request['boundary'] == s['boundary']
                and 0 < request['amount'] <= s['limit']
                and s['valid_from'] <= request['at'] < s['valid_until'])


class Consent:
    def __init__(self, actor, boundary_owner, member_owner):
        self.actor = actor
        self.boundary_owner = boundary_owner
        self.member_owner = member_owner
        self.grants = set()
        self.auto = {}
        self.provenance = {}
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
        self.provenance[owner] = {'mode':'manual', 'grantor':owner}

    def auto_grant(self, owner, grant_id, **scope):
        assert owner in (self.boundary_owner, self.member_owner)
        self.auto[owner] = AutoGrant(owner, grant_id, **scope)

    def auto_accept(self, owner, request):
        assert self.pending and owner in self.auto
        grant = self.auto[owner]
        if owner in self.grants or not grant.allows(request):
            return False
        grant.remaining -= 1
        self.grants.add(owner)
        self.provenance[owner] = {'mode':'auto', 'grantor':owner,
                                  'grant_id':grant.grant_id,
                                  'uses_remaining':grant.remaining}
        return True

    def revoke(self, owner):
        self.grants.discard(owner)
        self.provenance.pop(owner, None)
        if owner in self.auto:
            self.auto[owner].live = False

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
    scope = {'action':OP['admit'], 'counterparty':1, 'kind':1, 'boundary':2,
             'limit':1, 'uses':2, 'valid_from':0, 'valid_until':168}
    request = {'action':OP['admit'], 'counterparty':1, 'kind':1, 'boundary':2,
               'amount':1, 'at':12}
    # Verify that the priced candidate includes each declared scope component;
    # the priced example has five uses while the exhaustion test uses two.
    encoded_scope = dict(AUTO_SCOPE)
    assert encoded_scope == {40:OP['admit'], 41:1, 42:1, 43:2, 44:1,
                             45:5, 46:0, 47:168}
    # Decode the priced request and receipt: no omitted request facts are
    # supplied to the scope matcher from an unrelated Python-only fixture.
    grant_record, request_record, receipt_record, admission_record = [
        decode(encode(e)) for e in lifecycle('centre')['cross_owner_auto_once_explicit_receipt']]
    gf, rf, xf, af = (dict(e.fields) for e in
                      (grant_record, request_record, receipt_record, admission_record))
    assert all(gf[k] == v for k, v in AUTO_SCOPE)
    wire_request = {'action':rf[40], 'counterparty':rf[41], 'kind':rf[42],
                    'boundary':rf[43], 'amount':rf[44], 'at':12}
    assert wire_request == request and request_record.actor == request['counterparty']
    assert gf[18] == xf[19] == af[19] == 1 and xf[21] == af[21] == rf[21]
    assert af[42] == rf[42] and af[44] == rf[44] and af[16] == rf[43]
    manual_request, manual_grant, manual_admission = [decode(encode(e)) for e
        in lifecycle('centre')['cross_owner_manual']]
    mr, mg, ma = (dict(e.fields) for e in (manual_request, manual_grant, manual_admission))
    assert all(mg[k] == v for k, v in AUTO_SCOPE)
    assert mg[18] == ma[19] == 1 and mr[21] == ma[21]
    assert (mr[42], mr[43], mr[44]) == (ma[42], ma[16], ma[44])
    revoked = [decode(encode(e)) for e in lifecycle('centre')['cross_owner_auto_then_revoke_then_manual']]
    assert dict(revoked[3].fields)[19] == 1
    assert dict(revoked[5].fields)[18] == dict(revoked[6].fields)[19] == 2
    for absent in scope:
        try:
            AutoGrant(2, 7, **{k:v for k,v in scope.items() if k != absent})
        except ValueError:
            pass
        else:
            raise AssertionError('missing scope accepted: ' + absent)
    member = Consent(1, 1, 2)
    member.request()
    member.auto_grant(2, 7, **scope)
    for key, bad in (('action', 99), ('counterparty', 9), ('kind', 9),
                     ('boundary', 9), ('amount', 2), ('amount', 0),
                     ('at', -1), ('at', 168)):
        assert not member.auto_accept(2, dict(request, **{key:bad}))
    assert member.auto[2].remaining == 2 and member.missing() == [2]
    assert member.auto_accept(2, request)
    provenance = dict(member.provenance[2])
    assert provenance == {'mode':'auto', 'grantor':2, 'grant_id':7, 'uses_remaining':1}
    assert not member.auto_accept(2, request) and member.auto[2].remaining == 1
    member.revoke(2)
    assert member.pending and member.missing() == [2]
    assert not member.auto_accept(2, request)
    member.grant(2)
    assert member.admit()['verdict'] == 'accepted'
    member.revoke(2)
    assert member.admitted
    boundary = Consent(1, 2, 1)
    boundary.request()
    boundary.auto_grant(2, 8, **scope)
    assert boundary.auto_accept(2, request) and boundary.admit()['verdict'] == 'accepted'
    mixed = Consent(3, 1, 2)
    mixed.request()
    mixed_scope = dict(scope, counterparty=3)
    mixed.auto_grant(1, 9, **mixed_scope)
    assert mixed.auto_accept(1, dict(request, counterparty=3)) and mixed.missing() == [2]
    mixed.grant(2)
    assert mixed.admit()['verdict'] == 'accepted'
    exhausted = Consent(1, 1, 2)
    exhausted.request()
    exhausted.auto_grant(2, 10, **dict(scope, uses=1))
    assert exhausted.auto_accept(2, request)
    # A second pending use after the first completed/cleared tests exhaustion,
    # separately from rejecting duplicate acceptance of the same request.
    exhausted.grants.discard(2)
    exhausted.provenance.pop(2)
    assert not exhausted.auto_accept(2, request) and exhausted.auto[2].remaining == 0
    checks['scoped_auto'] = {'missing_scope_fields_refused':len(scope),
        'scope_mismatches_refused':8, 'provenance':provenance,
        'revoked_pending_loses_consent':True, 'completed_survives_revoke':True,
        'either_side_and_asymmetric_mix':True, 'duplicate_and_exhausted_reuse_refused':True,
        'priced_scope_and_decoded_request_match':True}
    checks['priced_sequences'] = {k: price(v) for k, v in lifecycle('centre').items()
                                 if k.startswith('cross_owner')}
    print(json.dumps(checks, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
