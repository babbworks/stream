"""Disposable local Writer board discovery, derived from immutable snapshots.

This is not a cross-provider directory or an authority store. The index reads
one byte snapshot per board and never creates board directories or a cache.
"""
from __future__ import annotations

import copy
import hashlib
import json
from pathlib import Path

import gen2_adapter
import namefold
import viewer_auth

ZERO = 'sha256:' + '0' * 64


def _digest(data):
    return 'sha256:' + hashlib.sha256(data).hexdigest()



def _visible_records(records):
    """Use the landed viewer boundary and additionally fail closed on missing sensitivity."""
    owner = viewer_auth.board_owner(records)
    levels = viewer_auth.sensitivity_by_digest(records, owner)
    safe = set()
    for rec in records:
        env = rec.get('envelope') or {}
        act = env.get('act') or {}
        bridge = (act.get('data') or {}).get('bridge') or {}
        held = bridge.get('question') or bridge.get('note')
        explicit = held.get('sensitivity') if isinstance(held, dict) else (env.get('facets') or {}).get('sensitivity')
        if explicit in ('public', 'internal') and levels.get(rec.get('act_digest')) != 'private':
            safe.add(rec.get('act_digest'))
    visible = []
    for rec in records:
        act = rec['envelope']['act']
        facet = ((act.get('data') or {}).get('kernel') or {}).get('facet_assertion')
        if rec.get('act_digest') in safe and (not facet or facet.get('target_digest') in safe):
            visible.append(rec)
    return visible


def _capture_facets(records, visible):
    """Claimed capture facets and their evidence; no private topic/service values."""
    allowed = {r.get('act_digest') for r in visible}
    assertions = {}
    for rec in records:
        act = rec['envelope']['act']
        fa = ((act.get('data') or {}).get('kernel') or {}).get('facet_assertion')
        if isinstance(fa, dict):
            assertions.setdefault((fa.get('target_digest'), fa.get('facet')), []).append((rec, fa))
    groups = {'topic': {}, 'service': {}, 'sensitivity': {}}
    withheld = 0
    owner = viewer_auth.board_owner(records)
    for rec in records:
        env = rec['envelope']
        bridge = (env['act'].get('data') or {}).get('bridge') or {}
        held = bridge.get('question') or bridge.get('note')
        if not isinstance(held, dict):
            continue
        digest = rec.get('act_digest')
        if digest not in allowed:
            withheld += 1
            continue
        for facet in groups:
            history = assertions.get((digest, facet), [])
            # An assertion with hidden visibility makes the current value unknown.
            if any(r.get('act_digest') not in allowed for r, _ in history):
                continue
            positions = [rec.get('position')] + [r.get('position') for r, _ in history]
            if facet == 'sensitivity':
                value = viewer_auth.record_sensitivity(records, rec, owner)
            else:
                value = history[-1][1].get('value') if history else held.get(facet)
                value = namefold.try_fold(lambda v: namefold.fold_name(v, facet), value)
            if not isinstance(value, str) or not value:
                continue
            group = groups[facet].setdefault(value, {'value': value, 'count': 0, 'positions': []})
            group['count'] += 1
            group['positions'].extend(p for p in positions if isinstance(p, int))
    for facets in groups.values():
        for entry in facets.values():
            entry['positions'] = sorted(set(entry['positions']))
    return {key: sorted(values.values(), key=lambda e: e['value']) for key, values in groups.items()} | {'withheld_captures': withheld}


def _derived_board(records, board, visible):
    """Replay once and track which acts changed each displayed field."""
    k = gen2_adapter.CategoryKernel(mode='enforced')
    safe = {r.get('act_digest') for r in visible}
    evidence = {key: [] for key in ('state', 'members', 'grants', 'parent')}
    hidden_effect = set()
    def fields():
        b = k.boards.get(board)
        if not b:
            return {key: None for key in evidence}
        grants = sum(1 for g in k.grants.values() if g.board == board and g.live
                     and not g.scope.expired_at(b.clock))
        return {'state': b.state, 'members': sorted(b.members),
                'grants': grants, 'parent': b.parent}
    for rec in records:
        before = fields()
        env = rec['envelope']
        raw = {**env['act'], 'actor': env.get('principal'), 'board': env.get('board')}
        verdict = k.apply(copy.deepcopy(gen2_adapter.act_from_dict(raw)))
        if not verdict.accepted or verdict.noop:
            raise ValueError('replay does not accept every recorded act')
        after = fields()
        for key in evidence:
            if before[key] != after[key]:
                if rec.get('act_digest') in safe:
                    evidence[key].append(rec.get('position'))
                else:
                    hidden_effect.add(key)
    values = fields()
    for key in hidden_effect:
        values[key] = None
        evidence[key] = []
    return values, evidence, hidden_effect


def _snapshot(path: Path):
    before = path.stat()
    data = path.read_bytes()
    after = path.stat()
    stale = (before.st_ino, before.st_size, before.st_mtime_ns) != (after.st_ino, after.st_size, after.st_mtime_ns)
    records = [json.loads(line) for line in data.splitlines() if line.strip()]
    prev = ZERO
    for pos, rec in enumerate(records, 1):
        canonical = rec.get('canonical')
        if not isinstance(canonical, str):
            return records, {'status': 'partial', 'reason': 'canonical bytes missing', 'position': pos}, stale
        if rec.get('position') != pos or rec.get('prev') != prev or _digest(canonical.encode()) != rec.get('act_digest'):
            return records, {'status': 'error', 'reason': 'chain verification failed', 'position': pos}, stale
        env = rec.get('envelope') or {}
        act = {**(env.get('act') or {}), 'actor': env.get('principal'), 'board': env.get('board')}
        try:
            encoded, digest = gen2_adapter.canonical_act(act)
        except Exception:
            return records, {'status': 'error', 'reason': 'act cannot be canonicalised', 'position': pos}, stale
        if encoded.decode() != canonical or digest != rec.get('act_digest'):
            return records, {'status': 'error', 'reason': 'envelope act differs from canonical bytes', 'position': pos}, stale
        prev = rec['act_digest']
    return records, {'status': 'verified', 'head': prev}, stale


def discover(workspace: Path):
    root = Path(workspace) / '.writer'
    result = {'derived': True, 'scope': 'local-writer-directory', 'boards': [],
              'partial': False, 'note': 'Snapshot only; directory discovery grants no authority. Private and unknown board rows are withheld.'}
    if not root.is_dir():
        return result
    for directory in sorted(root.iterdir(), key=lambda p: p.name):
        if directory.is_symlink() or not directory.is_dir():
            continue
        path = directory / 'log.jsonl'
        if path.is_symlink() or not path.is_file():
            continue
        try:
            records, chain, stale = _snapshot(path)
            genesis = next((r for r in records if (r.get('envelope', {}).get('act') or {}).get('kind') == 'genesis'), None)
            visible = _visible_records(records)
            if chain['status'] != 'verified' or stale or not genesis or genesis not in visible:
                result['partial'] = True
                continue
            env = genesis['envelope']
            k = ((env['act'].get('data') or {}).get('kernel') or {})
            item = {'name': directory.name, 'genesis_digest': genesis.get('act_digest'),
                    'genesis_position': genesis.get('position'), 'owner': k.get('owner'),
                    'purpose': k.get('purpose'), 'horizon': k.get('horizon'),
                    'pace': k.get('pace'), 'suspension_mode': k.get('suspension_mode'),
                    'chain': chain, 'stale': stale, 'acts': len(records),
                    'visible_positions': [r.get('position') for r in visible],
                    'withheld_acts': len(records) - len(visible), 'state': None,
                    'members': None, 'grants': None, 'replay': 'unavailable',
                    'capture_facets': _capture_facets(records, visible)}
            if chain['status'] == 'verified' and not stale:
                try:
                    values, evidence, hidden = _derived_board(records, directory.name, visible)
                    if values['state'] is None and 'state' not in hidden:
                        item['replay'] = 'partial: board missing from replay'
                    else:
                        item.update(values, field_positions=evidence,
                                    replay='partial: private effects withheld' if hidden else 'complete')
                except Exception as exc:
                    item['replay'] = 'error: ' + type(exc).__name__
            if stale or chain['status'] != 'verified' or item['replay'] != 'complete':
                result['partial'] = True
            result['boards'].append(item)
        except (OSError, ValueError, KeyError, TypeError, AttributeError):
            # Unknown visibility must not turn a damaged private board into a row.
            result['partial'] = True
    names = {b['name'] for b in result['boards']}
    local_dirs = {p.name for p in root.iterdir() if p.is_dir() and not p.is_symlink()}
    labels = {}
    for item in result['boards']:
        labels.setdefault(item['name'].casefold(), []).append(item['genesis_digest'])
    for item in result['boards']:
        item['duplicate_name'] = len(set(labels[item['name'].casefold()])) > 1
        parent = item.get('parent')
        item['orphan'] = bool(parent and parent not in local_dirs)
        if parent and parent not in names and parent in local_dirs:
            item['parent'] = None
            item['parent_status'] = 'withheld or unavailable'
        else:
            item['parent_status'] = 'orphan' if item['orphan'] else ('local' if parent else 'none or unknown')
    for item in result['boards']:
        item['children'] = [b['name'] for b in result['boards'] if b.get('parent') == item['name']]
    return result


# --- D1 awaiting-me (derived, owner-verified) and snapshot freshness -----------

def _cited_list(act):
    return ['sha256:' + str(c).removeprefix('sha256:') for c in act.get('cites') or []]


def _cited(act):
    return {'sha256:' + str(c).removeprefix('sha256:') for c in act.get('cites') or []}


def _dispatch_info(rec):
    """bridge.dispatch of a dispatch act; {} unless every level is a dict."""
    node = rec['envelope']['act']
    for key in ('data', 'bridge', 'dispatch'):
        node = node.get(key) if isinstance(node, dict) else None
    return node if isinstance(node, dict) else {}


def _fold(value, what):
    return namefold.try_fold(lambda v: namefold.fold_name(v, what), value)


def _kind(rec):
    return _fold(rec['envelope']['act'].get('k'), 'kind')


def awaiting_review(records, visible_digests):
    """Returns recorded on a board that no authorised review/join cites yet.

    Fold over the declared dispatch -> return -> review/join seam; nothing is
    stored. A review or join decides a return only when the folded board owner
    made it and the return's author did not (self-review never decides). Identity
    verification of that review is not required here: demo logs are label-only,
    so a label-only owner review still decides. A dispatch's latest return
    predominates (service/returns). Slug and assignee are shown only when both
    acts are visible without reveal.
    """
    by_digest = {r.get('act_digest'): r for r in records}
    owner = _fold(viewer_auth.board_owner(records), 'principal')
    principal = lambda rec: _fold(rec['envelope'].get('principal'), 'principal')
    def dispatch_of(rec):
        """The one dispatch a return cites; none when it cites zero or several (ambiguous)."""
        found = [by_digest[c] for c in dict.fromkeys(_cited_list(rec['envelope']['act']))
                 if c in by_digest and _kind(by_digest[c]) == 'dispatch']
        return found[0] if len(found) == 1 else None
    latest = {}
    for rec in records:
        if _kind(rec) != 'return':
            continue
        d = dispatch_of(rec)
        key = rec['act_digest']
        if d is not None:
            assignee = _fold(_dispatch_info(d).get('assignee'), 'principal')
            earlier = latest.get(d['act_digest'])
            if assignee:
                bound = principal(rec) == assignee
            else:
                bound = earlier is None or principal(rec) == principal(earlier)
            if bound:
                key = d['act_digest']
        latest[key] = rec
    authors = {r['act_digest']: principal(r) for r in latest.values()}
    decided = set()
    for rec in records:
        if _kind(rec) in ('review', 'join') and owner and principal(rec) == owner:
            decided |= {d for d in _cited(rec['envelope']['act']) if authors.get(d) != owner}
    items = []
    for rec in sorted(latest.values(), key=lambda r: r['position']):
        if rec['act_digest'] in decided:
            continue
        dispatch = dispatch_of(rec)
        shown = rec['act_digest'] in visible_digests
        both = shown and dispatch is not None and dispatch['act_digest'] in visible_digests
        info = _dispatch_info(dispatch) if both else {}
        items.append({'return_position': rec['position'], 'return_visible': shown,
                      'dispatch_position': dispatch['position'] if dispatch else None,
                      'slug': info.get('slug'), 'assignee': info.get('assignee'),
                      'returned_by': principal(rec) if shown else None})
    return items


def awaiting(writer, workspace, claims):
    """Awaiting-me per listed board. Only a verified board-read owner claim evaluates a board.

    The Writer's viewer boundary verifies board owners only, so the viewer's
    identity here is always the verified owner; work owed by other principals
    (assignee side) is not evaluated, and that is stated in the result.
    """
    claims = claims if isinstance(claims, dict) else {}
    out = {'derived': True, 'seam': 'dispatch/return/review/join',
           'evaluates': 'returns awaiting review by the verified board owner', 'boards': []}
    for board in discover(workspace)['boards']:
        name = board['name']
        row = {'name': name, 'genesis_digest': board['genesis_digest'], 'status': 'unverified',
               'reason': 'viewer-unauthenticated', 'items': []}
        out['boards'].append(row)
        if not isinstance(claims.get(name), dict):
            continue
        try:
            records = writer.board(name).acts()
            verified = viewer_auth.authorize_private(
                writer, {'viewer_envelope': claims[name]}, {viewer_auth.board_owner(records)},
                'board-read', {'board': namefold.fold_name(name, 'board')})
        except viewer_auth.ViewerRefusal as exc:
            row.update(status='refused', reason=exc.reason)
            continue
        except (OSError, ValueError, KeyError, TypeError):
            row.update(status='error', reason='board unreadable')
            continue
        try:
            visible = {r.get('act_digest') for r in _visible_records(records)}
            items = awaiting_review(records, visible)
        except (ValueError, KeyError, TypeError, AttributeError):
            row.update(status='error', reason='board unreadable')
            continue
        row.update(status='verified', reason=None, operator=verified.get('operator'),
                   items=items, withheld_acts=len(records) - len(visible))
    return out


def freshness(workspace, heads):
    """Compare each snapshot head digest with the log's head now (chain re-verified, no replay)."""
    root = Path(workspace) / '.writer'
    dirs = {p.name: p for p in root.iterdir() if p.is_dir() and not p.is_symlink()} if root.is_dir() else {}
    out = {}
    for name, head in list((heads or {}).items())[:500]:
        if not isinstance(name, str) or not isinstance(head, str):
            continue
        path = dirs[name] / 'log.jsonl' if name in dirs else None
        if path is None or path.is_symlink() or not path.is_file():
            out[name] = {'status': 'missing', 'snapshot_head': head}
            continue
        try:
            _, chain, raced = _snapshot(path)
        except (OSError, ValueError, KeyError, TypeError, AttributeError):
            out[name] = {'status': 'unknown', 'reason': 'log unreadable', 'snapshot_head': head}
            continue
        if raced or chain['status'] != 'verified':
            out[name] = {'status': 'unknown', 'snapshot_head': head,
                         'reason': 'log changed while reading' if raced else chain['reason']}
        elif chain['head'] == head:
            out[name] = {'status': 'current', 'head': head}
        else:
            out[name] = {'status': 'stale', 'snapshot_head': head, 'head': chain['head']}
    return {'derived': True, 'checked': 'chain head digest only', 'boards': out}
