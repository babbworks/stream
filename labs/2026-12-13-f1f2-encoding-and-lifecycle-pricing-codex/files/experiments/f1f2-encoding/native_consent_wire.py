#!/usr/bin/env python3
"""Price a native v0.1c ordinary-grant analogue under the in-memory C patch.

Uses the upstream in-rule world and classifier. It is not a d-112 grant:
the root grants authority over a member and named cells, with no counterparty
or kind matching, request transport, Reader provenance, or gen-spec boards.
The helper intentionally appends a new sealed segment per entry; those control
bytes are included and reported, rather than hidden as per-fact sizes.
"""
import importlib
import json
import shutil
import sys
import tempfile
from pathlib import Path


def main():
    root = Path(__file__).resolve().parents[2]
    saved = next((root/'labs').glob('2026-12-13-in-act-authority-variants-*/files/experiments/in-rule-variants'))
    temp = tempfile.TemporaryDirectory(prefix='stream-f1-native-wire-')
    tmp = Path(temp.name)
    lab = tmp/'experiments/in-rule-variants'
    shutil.copytree(saved, lab, ignore=shutil.ignore_patterns('__pycache__', '*.pyc'))
    (tmp/'kernel').symlink_to(root/'kernel', target_is_directory=True)
    for path in (lab, root/'kernel/v0.1c/bridge', root/'kernel/v0.1c/kernel',
                 root/'kernel/v0.1c/wire', root/'kernel/v0.1c/cli'):
        sys.path.insert(0, str(path))
    variant = importlib.import_module('variant_kernel')
    variant.SRC = root/'kernel/v0.1c/kernel/kernel01c.py'
    im = importlib.import_module('in_matrix')
    eb = im.eb
    base = im.build_world()
    start = len(base.data)
    pending_cell = im.cell(0, 1, M=1)
    settled_cell = im.cell(0, 1, M=0)

    def fact(c, roles, carry, recorder, **extra):
        return eb.fact(c, roles, carry, {'reg':recorder}, extras=extra or None)

    def grant(w, cells):
        f = fact(eb.cell(0, 0, 0, 2, 0, 1), 'sok',
                 {'s':{'reg':w.ids['P']}, 'o':{'reg':w.ids['MQ']}, 'k':list(cells)},
                 w.boss, uses=5)
        before = len(w.data)
        pos, verdict = w.add(f)
        assert verdict == 'accepted'
        return pos, component(w.data[before:])

    def component(suffix):
        assert suffix[0] == 2 and suffix[-65] == 3 and len(suffix) > 98
        return {'sealed_segment_bytes':len(suffix), 'segment_and_seal_bytes':98,
                'entry_bytes':len(suffix)-98}

    def pending(w):
        return fact(pending_cell, 'so', {'s':{'reg':w.ids['MQ']},
                    'o':{'reg':w.ids['BP']}}, w.ids['P'])

    def settlement(w):
        return fact(settled_cell, 'so', {'s':{'reg':w.ids['MQ']},
                    'o':{'reg':w.ids['BP']}}, w.ids['P'])

    w = base.copy()
    gpos, grant_cost = grant(w, (pending_cell, settled_cell))
    fp = pending(w)
    assert im.judge(w, fp, 'C')['verdict'] == 'accepted'
    before = len(w.data)
    ppos, pv = w.add(fp)
    assert pv == 'accepted'
    pending_cost = component(w.data[before:])
    fs, links = settlement(w), w.cites(ppos)
    good = im.judge(w, fs, 'C', links)
    assert good['verdict'] == 'accepted' and good['legal'][0] == 'legal'
    settled_data = w._extend(fs, links)
    settle_cost = component(settled_data[len(w.data):])

    # Replay the very same facts together in one sealed segment. The links and
    # register references stay the same because entry positions do not change.
    grant_fact = fact(eb.cell(0, 0, 0, 2, 0, 1), 'sok',
        {'s':{'reg':base.ids['P']}, 'o':{'reg':base.ids['MQ']},
         'k':[pending_cell, settled_cell]}, base.boss, uses=5)
    items, _, _ = eb.stream.w.read_log(base.data)
    grouped = base.data + eb.stream.w.encode([
        {'control':'segment', 'prev':items[-1]['chain']},
        {'entry':[grant_fact]}, {'entry':[fp]},
        {'entry':[dict(fs, links=links)]}, {'control':'seal'}])
    previous_kernel = im.REAL.Kernel
    im.REAL.Kernel = im.KERNELS['C'].Kernel
    try:
        status, grouped_kernel = eb.stream.replay_kernel(grouped, base.policy)
    finally:
        im.REAL.Kernel = previous_kernel
    assert status['status'] == 'complete'
    assert all(grouped_kernel.verdicts[p].accepted for p in (gpos, ppos, ppos + 1))
    grouped_cost = component(grouped[len(base.data):])

    single = base.copy()
    grant(single, (pending_cell,))
    ppos_single, result = single.add(pending(single))
    assert result == 'accepted'
    missing_cell = im.judge(single, settlement(single), 'C', single.cites(ppos_single))
    assert missing_cell['verdict'].startswith('refused')

    revoked = w.copy()
    revoke_fact = fact(eb.cell(0, 0, 0, 2, 1, 1), 'sok',
        {'s':{'reg':revoked.ids['P']}, 'o':{'reg':revoked.ids['MQ']},
         'k':[pending_cell, settled_cell]}, revoked.boss)
    before = len(revoked.data)
    _, rev_verdict = revoked.add(revoke_fact, revoked.cites(gpos))
    assert rev_verdict == 'accepted'
    revoke_cost = component(revoked.data[before:])
    after_revoke = im.judge(revoked, settlement(revoked), 'C', revoked.cites(ppos))
    assert after_revoke['verdict'].startswith('refused')
    rejected_data = revoked._extend(settlement(revoked), revoked.cites(ppos))
    rejected_cost = component(rejected_data[len(revoked.data):])
    out = {'baseline_full_log_bytes':start,
           'grant_two_cells':grant_cost, 'pending_admission':pending_cost,
           'settlement_attempt':settle_cost, 'revocation':revoke_cost,
           'rejected_settlement_attempt':rejected_cost,
           'accepted_sequence':{'verdict':good['verdict'],
               'full_log_bytes':len(settled_data), 'added_sealed_bytes':len(settled_data)-start},
           'accepted_one_segment':{'verdict':'accepted',
               'full_log_bytes':len(grouped), 'added_sealed_bytes':len(grouped)-start,
               'segment_and_seal_bytes':grouped_cost['segment_and_seal_bytes'],
               'entries_bytes':grouped_cost['entry_bytes']},
           'missing_settlement_cell':missing_cell['verdict'],
           'revoked_sequence':{'verdict':after_revoke['verdict'],
               'full_log_bytes':len(rejected_data), 'added_sealed_bytes':len(rejected_data)-start},
           'qualification':'root-issued ordinary grant on a single-board v0.1c log; '
               'not a d-112 grant, full consent or cross-board gen-spec encoding'}
    assert out['accepted_sequence']['added_sealed_bytes'] == sum(x['sealed_segment_bytes'] for x in (grant_cost,pending_cost,settle_cost))
    assert out['accepted_one_segment']['entries_bytes'] == sum(x['entry_bytes'] for x in (grant_cost,pending_cost,settle_cost))
    assert out['revoked_sequence']['added_sealed_bytes'] == sum(x['sealed_segment_bytes'] for x in (grant_cost,pending_cost,revoke_cost,rejected_cost))
    print(json.dumps(out, indent=2, sort_keys=True))
    temp.cleanup()


if __name__ == '__main__':
    main()
