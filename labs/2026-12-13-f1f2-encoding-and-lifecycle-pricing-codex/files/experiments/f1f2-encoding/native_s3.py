#!/usr/bin/env python3
"""Replay a real v0.1c accounting analogue of the synthetic S3 fixture.

This is a single-board, root-recorder ledger analogue. It does not encode or
validate gen-spec boards, grant conditions, timestamps, identity dictionaries,
the proxy format, or full sector equivalence. Two one-unit bootstraps make the
counterparty books exist; the reported comparison subtracts those balances.
"""
import hashlib
import importlib
import json
import copy
import sys
from pathlib import Path


def main():
    root = Path(__file__).resolve().parents[2]
    lab = next((root / 'labs').glob('2026-12-12-legal-corpora-*/files/experiments/laws-first-generator'))
    for path in (lab, root/'kernel/v0.1c/bridge', root/'kernel/v0.1c/kernel',
                 root/'kernel/v0.1c/wire', root/'kernel/v0.1c/cli'):
        sys.path.insert(0, str(path))
    w = importlib.import_module('workload')
    from corpus import settlement
    from replay import replay_settlement

    items, policy, ph, first_free, root_reg = w.genesis_items(w.stream.STARTER)
    outside, escrow, unit = first_free, first_free + 1, first_free + 2
    left, right = first_free + 3, first_free + 4
    rec = {'reg': root_reg}
    labels = []

    def add(name, fact):
        items.append({'entry': [fact]})
        labels.append(name)

    def pay(source, destination, amount, *, first=False):
        carry = {'s': source, 'o': destination,
                 'k': {'new':True, 'kind':w.UNIT} if first else {'reg':unit},
                 'm': {'steps':amount}}
        extra = {'rec':rec}
        if first:
            extra['step'] = 2
        return {'c':w.C_PAY, 'phase':'instant', 'est':False, 'roles':'sokm',
                'carry':carry, 't':1, 'extras':extra}

    add('invoice 1: place escrow', pay({'new':True,'kind':w.OUTSIDE},
        {'new':True,'kind':w.BOOK}, 2, first=True))
    add('bootstrap left book', pay({'reg':outside}, {'new':True,'kind':w.BOOK}, 1))
    add('bootstrap right book', pay({'reg':outside}, {'new':True,'kind':w.BOOK}, 1))
    for invoice in range(1, 9):
        if invoice > 1:
            add(f'invoice {invoice}: place escrow', pay({'reg':outside}, {'reg':escrow}, 2))
        reading = pay({'reg':escrow}, {'reg':left}, 1)
        reading['phase'] = 'sample'
        add(f'invoice {invoice}: sample transfer shape', reading)
        add(f'invoice {invoice}: partial settlement', pay({'reg':escrow}, {'reg':left}, 1))
        add(f'invoice {invoice}: settle remainder', pay({'reg':escrow}, {'reg':right}, 1))
    add('reverse last leg', {'move':['mu'], 'cites':1, 't':1, 'extras':{'rec':rec}})
    add('repay reversed leg', pay({'reg':escrow}, {'reg':left}, 1))
    legal_items = items + [{'control':'seal'}]
    wire = w.w.encode(legal_items)
    sample_positions = {index + 2 for index, name in enumerate(labels) if ': sample ' in name}
    assert len(sample_positions) == 8
    checks = {}
    original_submit = w.kernel01c.Kernel.submit

    def observable(kernel):
        # Exclude the new reading item and the log position itself. Include
        # states of existing items, grants, ledger, reserves and other effects.
        return copy.deepcopy({'symbols':kernel.sym, 'roots':kernel.roots,
            'log':kernel.log, 'policy':kernel.policy,
            'books':kernel.books, 'reserved':kernel.reserved,
            'members':kernel.members, 'properties':kernel.reg, 'grants':kernel.grants,
            'used':kernel.used, 'time':kernel.time, 'steps':kernel.steps,
            'packs':kernel.packs, 'peers':kernel.peers, 'issuers':kernel.issuers,
            'existing_items':kernel.items})

    def observed_submit(kernel, entry):
        pos = entry['pos']
        before = observable(kernel) if pos in sample_positions else None
        verdict = original_submit(kernel, entry)
        if before is not None:
            after = observable(kernel)
            after['existing_items'].pop(pos, None)
            checks[pos] = {'accepted':verdict.accepted, 'effects_unchanged':before == after}
        return verdict

    w.kernel01c.Kernel.submit = observed_submit
    try:
        kernel = w.replay(wire, policy, ph)
    finally:
        w.kernel01c.Kernel.submit = original_submit
    assert set(checks) == sample_positions
    assert all(c['accepted'] and c['effects_unchanged'] for c in checks.values()), checks
    verdicts = {pos: v for pos, v in kernel.verdicts.items()}
    assert all(v.accepted for v in verdicts.values()), [
        (pos, v.code, v.reason) for pos, v in verdicts.items() if not v.accepted]
    auth = kernel.books['auth']
    actual = {'escrow':auth.get((escrow, unit), 0),
              'left':auth.get((left, unit), 0) - 1,
              'right':auth.get((right, unit), 0) - 1}
    proxy = replay_settlement(settlement())
    assert actual == {k:proxy[k] for k in actual}, (actual, proxy)

    # The rejected posting is appended to an otherwise identical valid log.
    # Use the native kernel's result, rather than the proxy's assertion.
    attack_items = items + [{'entry':[pay({'reg':escrow}, {'reg':left}, 1)]},
                            {'control':'seal'}]
    attack = w.replay(w.w.encode(attack_items), policy, ph)
    last = attack.verdicts[max(attack.verdicts)]
    assert not last.accepted and last.code == 703, (last.code, last.reason)
    assert attack.books['auth'] == kernel.books['auth']
    # The original right-hand transfer is three positions behind the appended
    # probe: reversal and repayment have intervened. This is a repeat reversal,
    # not a general retry-ID or duplicate-payment test.
    assert labels[-2:] == ['reverse last leg', 'repay reversed leg']
    repeat_items = items + [{'entry':[{'move':['mu'], 'cites':3, 't':1,
                                       'extras':{'rec':rec}}]}, {'control':'seal'}]
    repeat = w.replay(w.w.encode(repeat_items), policy, ph)
    repeated = repeat.verdicts[max(repeat.verdicts)]
    assert not repeated.accepted, (repeated.code, repeated.reason)
    assert repeat.books['auth'] == kernel.books['auth']
    print(json.dumps({'native_v01c':{'log_bytes':len(wire),
        'sha256':hashlib.sha256(wire).hexdigest(), 'entries_including_genesis':len(verdicts),
        'all_accepted':True, 'accounting_entries':len(labels), 'events':labels,
        'sample_transfer_shape_checks':checks,
        'net_balances_after_bootstrap_subtraction':actual,
        'overdraft':{'accepted':last.accepted,'code':last.code,'reason':last.reason,
                     'books_unchanged':True},
        'repeat_reversal':{'accepted':repeated.accepted,'code':repeated.code,
                           'reason':repeated.reason,'books_unchanged':True}},
        'proxy_s3_business_balance_subset':{k:proxy[k] for k in actual},
        'qualification':'single-board root-recorder accounting analogue; '
          'not equivalent gen-spec sequence or proxy-wire decoding'}, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
