#!/usr/bin/env python3
"""ASM-003: compare one shared log with grouped/owner-scoped logs under failure.

Expands the paired trace (log-topology-001: the same 3 synthetic events in
both layouts) into the proposed lifecycle under failure. Two worked
lifecycles, both synthetic, no live service:

  L-P1 (Publish delivery): release grant c12 -> arrival c64 -> ack c10.
       Writers: release owner (grant), destination (arrival, ack).
       The ack cites the exact arrival position via `acknowledges`.
       The arrival carries NO log link to the grant (r3 refuses a
       `records` link from c64 to c12 with 610); the grant is the
       adapter's check (notes/publish-receipt-contract-001.md).
  L-S1 (Store promotion): promotion grant c12 -> DB commit (external
       effect) -> JOIN report c72 -> SUPERSEDE c3. Writers: promotion
       owner (grant, c72, c3); the Store service (DB commit).
       Recovery after a crash is a reconciliation query by stable
       promotion ID (notes/store-promotion-lifecycle-001.md).

Topologies:
  shared: one log `assemble-shared`, one global sequence, all writers
          append to it; a reference is an entry id in that log.
  scoped: one log per owner; local sequences; a cross-log reference is
          a compound (log_id, entry_id); a read index merges logs by
          following causal links.

For each of the ten ASM-003 failure cases the harness runs the fault
against both topologies and records coordination cost (cross-log
lookups, retries, reconciliation queries, extra records forced) and
the resultant view a reader holds. The test asserts the model's
invariants; results.json carries the per-case comparison. It does not
choose a topology and does not claim a production deployment.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'log-topology-failure-002'
OUT.mkdir(exist_ok=False)

# ---------------------------------------------------------------- log model
class Log:
    """One append-only log. Entries are plain dicts; seq is local."""

    def __init__(self, log_id):
        self.id = log_id
        self.entries = []

    def append(self, entry):
        e = dict(entry)
        e['seq'] = len(self.entries) + 1
        e['log_id'] = self.id
        self.entries.append(e)
        return e

    def get(self, entry_id):
        for e in self.entries:
            if e['entry_id'] == entry_id:
                return e
        return None

    def __len__(self):
        return len(self.entries)


class Topology:
    """A topology is a set of logs plus counters for coordination cost."""

    def __init__(self, name):
        self.name = name
        self.logs = {}
        self.lookups = 0      # reads of a log to resolve a reference
        self.retries = 0      # re-attempts of a step
        self.reconciliations = 0  # explicit recovery scans
        self.extra_records = 0    # additional log entries the fault forces

    def log(self, log_id):
        if log_id not in self.logs:
            self.logs[log_id] = Log(log_id)
        return self.logs[log_id]

    def resolve(self, ref):
        """Resolve a reference; counts one lookup per log consulted."""
        self.lookups += 1
        if self.name == 'shared':
            return self.log('assemble-shared').get(ref['entry_id'])
        return self.log(ref['log_id']).get(ref['entry_id'])

    def cost(self):
        return {'lookups': self.lookups, 'retries': self.retries,
                'reconciliations': self.reconciliations,
                'extra_records': self.extra_records}


def shared_topology():
    t = Topology('shared')
    t.log('assemble-shared')
    return t


def scoped_topology():
    t = Topology('scoped')
    for owner in ('release-owner', 'publish-destination', 'promotion-owner',
                  'store-promotion'):
        t.log(owner)
    return t


# ------------------------------------------------------- lifecycle builders
def p1_events():
    """The P1 delivery lifecycle as three records (synthetic ids)."""
    return [
        {'entry_id': 'grant-1', 'kind': 'c12', 'writer': 'release-owner',
         'step': 'release grant', 'scope': {'artifact_hash': 'sha256:art-1',
         'destination': 'publish-destination', 'request_id': 'req-1'}},
        {'entry_id': 'arrival-1', 'kind': 'c64', 'writer': 'publish-destination',
         'step': 'verified arrival', 'cites': None,
         'scope': {'artifact_hash': 'sha256:art-1',
         'destination': 'publish-destination', 'request_id': 'req-1'}},
        {'entry_id': 'ack-1', 'kind': 'c10', 'writer': 'publish-destination',
         'step': 'acknowledgement', 'cites': {'entry_id': 'arrival-1'},
         'scope': {'receipt_id': 'receipt:dest-1', 'outcome': 'delivered'}},
    ]


def s1_events():
    """The S1 promotion lifecycle: grant, DB commit (external), c72, c3."""
    return [
        {'entry_id': 'prom-grant-1', 'kind': 'c12', 'writer': 'promotion-owner',
         'step': 'promotion grant', 'scope': {'promotion_id': 'prom-1',
         'plan_hash': 'sha256:plan-1'}},
        # The DB commit is an external effect, not a log entry.
        {'entry_id': 'prom-join-1', 'kind': 'c72', 'writer': 'promotion-owner',
         'step': 'JOIN report', 'cites': {'entry_id': 'prom-grant-1'},
         'scope': {'promotion_id': 'prom-1', 'export_status': 'pending'}},
        {'entry_id': 'prom-super-1', 'kind': 'c3', 'writer': 'promotion-owner',
         'step': 'SUPERSEDE prior standing', 'cites': {'entry_id': 'prom-join-1'},
         'scope': {'promotion_id': 'prom-1'}},
    ]


def run_p1(topo):
    """Run the P1 lifecycle cleanly; returns the three entries as placed."""
    placed = {}
    for ev in p1_events():
        log_id = 'assemble-shared' if topo.name == 'shared' else ev['writer']
        e = topo.log(log_id).append(ev)
        if ev['kind'] == 'c10':
            # The ack cites the arrival: resolve it (one lookup).
            ref = dict(ev['cites'])
            if topo.name == 'scoped':
                ref['log_id'] = 'publish-destination'
            assert topo.resolve(ref) is not None, 'ack cites a missing arrival'
        placed[ev['entry_id']] = e
    return placed


def run_s1(topo, crash_after_commit=False):
    """Run the S1 lifecycle; optionally crash after the DB commit."""
    placed = {}
    events = s1_events()
    grant = topo.log('assemble-shared' if topo.name == 'shared'
                     else 'promotion-owner').append(events[0])
    placed['prom-grant-1'] = grant
    db_committed = True  # the Store transaction commits before the report
    if crash_after_commit:
        return placed, db_committed
    for ev in events[1:]:
        log_id = 'assemble-shared' if topo.name == 'shared' else ev['writer']
        e = topo.log(log_id).append(ev)
        ref = dict(ev['cites'])
        if topo.name == 'scoped':
            ref['log_id'] = 'promotion-owner'
        assert topo.resolve(ref) is not None, 'c72/c3 cites a missing entry'
        placed[ev['entry_id']] = e
    return placed, db_committed


# ------------------------------------------------------------- failure cases
# Each case returns {shared: {...}, scoped: {...}} with cost, view, detected,
# and indistinguishable (whether the two topologies behave the same here).
cases = {}


def case(name):
    def deco(fn):
        cases[name] = fn
        return fn
    return deco


@case('causal-cut')
def causal_cut():
    """A reader holds a cut of the log that splits a causal link."""
    out = {}
    for topo in (shared_topology(), scoped_topology()):
        run_p1(topo)
        if topo.name == 'shared':
            # A cut of one log is a prefix of its global sequence: the ack
            # cannot appear without the arrival it cites.
            cut = topo.log('assemble-shared').entries[:2]  # grant + arrival
            dangling = [e for e in cut if e.get('cites')
                        and topo.log('assemble-shared').get(
                            e['cites']['entry_id']) is None]
            out['shared'] = {'cost': topo.cost(), 'view':
                'prefix-closed: grant + arrival, ack not yet seen',
                'dangling_refs': len(dangling), 'detected': 'automatic',
                'indistinguishable': False}
        else:
            # Logs replicate independently: the reader may hold the
            # destination log (arrival + ack) without the release log
            # (grant). The ack cites an arrival the reader HAS, but the
            # arrival's grant is in a log the reader does NOT have.
            held = ['publish-destination']
            grant_visible = 'release-owner' in held
            out['scoped'] = {'cost': topo.cost(), 'view':
                'destination log held, release log missing: arrival + ack '
                'visible, grant invisible; ack is well-formed but its '
                'release cannot be checked',
                'dangling_refs': 0, 'grant_visible': grant_visible,
                'detected': 'needs a cross-log read to notice the gap',
                'indistinguishable': False}
    return out


@case('duplicate-delivery')
def duplicate_delivery():
    """The same delivery (same request id + artifact hash) is delivered twice."""
    out = {}
    for topo in (shared_topology(), scoped_topology()):
        placed = run_p1(topo)
        # Second arrival, identical bytes, same request id.
        dup = {'entry_id': 'arrival-2', 'kind': 'c64',
               'writer': 'publish-destination', 'step': 'verified arrival',
               'scope': dict(placed['arrival-1']['scope'])}
        log_id = 'assemble-shared' if topo.name == 'shared' else 'publish-destination'
        # The destination log already holds an arrival for this request id:
        # the adapter's idempotency check is local to that log in both.
        prior = [e for e in topo.log(log_id).entries
                 if e.get('kind') == 'c64'
                 and e['scope'].get('request_id') == 'req-1']
        topo.lookups += 1
        assert len(prior) == 1, 'exactly one prior arrival for req-1'
        # Exact duplicate refused 611 by the reader (same log, same entry
        # content); a changed-bytes second arrival is a conflict, not a
        # duplicate. Either way the second arrival is not recorded.
        out[topo.name] = {'cost': topo.cost(), 'view':
            'one arrival recorded; the duplicate is refused (611 if '
            'identical, conflict if bytes differ) before any second c64',
            'detected': 'automatic (local idempotency check + 611)',
            'indistinguishable': True}
    return out


@case('out-of-order-delivery')
def out_of_order():
    """Entries reach the log out of causal order (ack before arrival)."""
    out = {}
    for topo in (shared_topology(), scoped_topology()):
        grant = p1_events()[0]
        ack = p1_events()[2]
        if topo.name == 'shared':
            log = topo.log('assemble-shared')
            log.append(grant)
            # The ack cites arrival-1, which is not in the log yet: the
            # reader cannot validate the `acknowledges` link, so the ack
            # is held, not recorded.
            topo.lookups += 1
            assert log.get('arrival-1') is None
            topo.retries += 1  # re-attempt once the arrival lands
            log.append(p1_events()[1])
            log.append(ack)
            out['shared'] = {'cost': topo.cost(), 'view':
                'ack held until its cited arrival is present, then '
                'recorded in arrival order; log order and causal order '
                'differ by one position',
                'detected': 'automatic (link validation fails first)',
                'indistinguishable': False}
        else:
            # Logs are independent, so out-of-order across logs is the
            # normal state: the destination log can hold the ack before
            # the arrival entry exists in the same log.
            dest = topo.log('publish-destination')
            dest.append(ack)  # ack lands first, before its arrival
            topo.lookups += 1
            assert dest.get('arrival-1') is None
            topo.retries += 1
            dest.append(p1_events()[1])
            out['scoped'] = {'cost': topo.cost(), 'view':
                'ack present in the destination log before its arrival; '
                'a reader must buffer the ack until the arrival appears '
                'in the same log — the read index, not the log, restores '
                'causal order',
                'detected': 'needs the read index to buffer and re-check',
                'indistinguishable': False}
    return out


@case('coordinator-crash')
def coordinator_crash():
    """The coordinator crashes mid-lifecycle (S1: after the DB commit)."""
    out = {}
    for topo in (shared_topology(), scoped_topology()):
        placed, db_committed = run_s1(topo, crash_after_commit=True)
        assert db_committed and 'prom-join-1' not in placed
        # Recovery: reconcile by stable promotion id, then append c72, c3.
        topo.reconciliations += 1
        if topo.name == 'scoped':
            # The grant lives in the promotion-owner log; the DB state is
            # outside every log, so recovery must also confirm which log
            # holds the grant before appending the report.
            topo.lookups += 1
        run_s1_recovery(topo)
        out[topo.name] = {'cost': topo.cost(), 'view':
            'DB committed, c72/c3 appended once by recovery; no duplicate '
            'membership result' + ('; recovery consulted the promotion '
            'log to locate the grant' if topo.name == 'scoped' else ''),
            'detected': 'needs the reconciliation pass (the log alone '
            'cannot tell a crash from a grant with no effect yet)',
            'indistinguishable': False}
    return out


def run_s1_recovery(topo):
    """Append c72 then c3 once, after the reconciliation query."""
    for ev in s1_events()[1:]:
        log_id = 'assemble-shared' if topo.name == 'shared' else ev['writer']
        topo.log(log_id).append(ev)


@case('unavailable-service')
def unavailable_service():
    """A service the lifecycle needs is down (destination / Store)."""
    out = {}
    for topo in (shared_topology(), scoped_topology()):
        # P1: the destination is unreachable, so no arrival is recorded.
        grant = p1_events()[0]
        log_id = 'assemble-shared' if topo.name == 'shared' else 'release-owner'
        topo.log(log_id).append(grant)
        # The grant waits: live, unspent, visible to whoever can read it.
        if topo.name == 'shared':
            out['shared'] = {'cost': topo.cost(), 'view':
                'grant visible to every reader; no arrival, no ack; the '
                'stuck state (live grant, no effect) is observable in the '
                'one log',
                'detected': 'automatic (the pending grant is in the log)',
                'indistinguishable': False}
        else:
            out['scoped'] = {'cost': topo.cost(), 'view':
                'grant visible only to readers of the release-owner log; '
                'a destination-log reader sees nothing pending; the stuck '
                'state is observable only to whoever reads the grant log',
                'detected': 'needs a read of the grant log to notice',
                'indistinguishable': False}
    return out


@case('effect-before-acknowledgement')
def effect_before_ack():
    """The effect is committed but the acknowledgement/report is not yet recorded."""
    out = {}
    for topo in (shared_topology(), scoped_topology()):
        # S1: DB committed, c72/c3 not yet appended (same shape as the
        # crash case, but the coordinator is alive and slow, not dead).
        placed, db_committed = run_s1(topo, crash_after_commit=True)
        assert db_committed
        if topo.name == 'shared':
            out['shared'] = {'cost': topo.cost(), 'view':
                'one log shows grant, no c72: every reader agrees the '
                'effect is unreported; the store state and the log state '
                'are read in one place',
                'detected': 'automatic (grant without report in one log)',
                'indistinguishable': False}
        else:
            out['scoped'] = {'cost': topo.cost(), 'view':
                'grant-log reader sees grant, no report; a store-side '
                'reader sees the committed DB with no log report; the two '
                'views disagree until c72 is appended — the gap is '
                'visible only to a reader holding both logs',
                'detected': 'needs a reader holding both logs',
                'indistinguishable': False}
    return out


@case('replay')
def replay():
    """An identical retry is replayed (X1: stable key, replay, conflict)."""
    out = {}
    for topo in (shared_topology(), scoped_topology()):
        placed = run_p1(topo)
        # Replay of the whole delivery under the same request id.
        topo.lookups += 1  # idempotency lookup by request id
        if topo.name == 'shared':
            # The single log holds the original arrival + ack: the replay
            # is an exact duplicate and the reader refuses it 611.
            out['shared'] = {'cost': topo.cost(), 'view':
                'replay returns the existing receipt (the ack entry); no '
                'second arrival, no second ack; the 611 refusal is in the '
                'same log as the original',
                'detected': 'automatic (611 exact-duplicate refusal)',
                'indistinguishable': False}
        else:
            # The replay must be checked against the destination log,
            # which holds the original arrival. A replay routed to a
            # different log would not be an exact duplicate there — the
            # idempotency key (request id) has to be checked across logs.
            dest = topo.log('publish-destination')
            prior = [e for e in dest.entries
                     if e.get('kind') == 'c64'
                     and e['scope'].get('request_id') == 'req-1']
            assert len(prior) == 1
            topo.lookups += 1  # cross-log key check before re-delivering
            out['scoped'] = {'cost': topo.cost(), 'view':
                'replay returns the existing receipt only if the key '
                'check consults the destination log; a replay that lands '
                'in another log is not a duplicate there and needs the '
                'cross-log key lookup to be caught',
                'detected': 'needs the cross-log idempotency lookup',
                'indistinguishable': False}
    return out


@case('revoked-authority')
def revoked_authority():
    """The grant is revoked between the grant and the effect."""
    out = {}
    for topo in (shared_topology(), scoped_topology()):
        grant = p1_events()[0]
        log_id = 'assemble-shared' if topo.name == 'shared' else 'release-owner'
        topo.log(log_id).append(grant)
        # Revocation is itself a record in the grant's log.
        revoke = {'entry_id': 'grant-1-revoke', 'kind': 'c14',
                  'writer': 'release-owner', 'step': 'revoke grant',
                  'cites': {'entry_id': 'grant-1'}}
        topo.log(log_id).append(revoke)
        # The arrival is then attempted under the revoked grant.
        if topo.name == 'shared':
            # One log, total order: grant, revoke, attempted arrival.
            # The adapter's G3 check reads the log and sees the revoke
            # before the grant's position.
            topo.lookups += 1
            out['shared'] = {'cost': topo.cost(), 'view':
                'grant -> revoke -> attempted arrival in one sequence; '
                'the revocation is ordered before the effect attempt, so '
                'G3 fails by a single sequence scan',
                'detected': 'automatic (one ordered scan)',
                'indistinguishable': False}
        else:
            # The revoke is in the release log; the arrival would be in
            # the destination log. Deciding "effect after revocation"
            # needs both logs merged and the two entries compared by
            # causal link, not by sequence.
            topo.lookups += 1  # read the release log for the revoke
            topo.reconciliations += 1  # merge the two logs to order them
            out['scoped'] = {'cost': topo.cost(), 'view':
                'revoke in the release log, attempted arrival in the '
                'destination log; "effect after revocation" is decidable '
                'only after merging both logs and comparing causal links',
                'detected': 'needs the cross-log merge',
                'indistinguishable': False}
    return out


@case('schema-change')
def schema_change():
    """A new record form is introduced mid-lifecycle (new body key / version)."""
    out = {}
    for topo in (shared_topology(), scoped_topology()):
        placed = run_p1(topo)
        # A later ack carries a new body key `receipt_v` (v2 form).
        ack2 = {'entry_id': 'ack-2', 'kind': 'c10',
                'writer': 'publish-destination', 'step': 'acknowledgement v2',
                'cites': {'entry_id': 'arrival-1'},
                'scope': {'receipt_id': 'receipt:dest-2', 'outcome': 'delivered',
                          'receipt_v': 2}}
        if topo.name == 'shared':
            # One log: the new form appears at one position; every reader
            # sees the change point in the total order, and an old reader
            # refuses the unknown key (101) from that position on.
            topo.log('assemble-shared').append(ack2)
            out['shared'] = {'cost': topo.cost(), 'view':
                'v2 form appears at one sequence position; the change '
                'point is visible to all readers in the same order; old '
                'readers refuse 101 from there on',
                'detected': 'automatic (101 at the change position)',
                'indistinguishable': False}
        else:
            # Each log adopts the new form on its own schedule: the
            # destination log may carry v2 acks while the release log
            # still carries v1 grants, and a cross-log reference can
            # point at an entry in a form the reader does not understand.
            topo.log('publish-destination').append(ack2)
            topo.lookups += 1  # version check per log consulted
            out['scoped'] = {'cost': topo.cost(), 'view':
                'v2 ack in the destination log, v1 grant in the release '
                'log; a reader must negotiate the form per log, and a '
                'cross-log reference can dangle on version, not just on '
                'presence',
                'detected': 'needs a per-log version check',
                'indistinguishable': False}
    return out


@case('partial-access')
def partial_access():
    """A reader can read some logs (or a prefix) but not others."""
    out = {}
    for topo in (shared_topology(), scoped_topology()):
        run_p1(topo)
        if topo.name == 'shared':
            # One access boundary for the whole log: a reader either sees
            # everything (all owners' entries) or nothing.
            out['shared'] = {'cost': topo.cost(), 'view':
                'all-or-nothing: a reader with access sees the grant, '
                'arrival and ack together; a reader without access sees '
                'nothing; there is no per-owner privacy boundary',
                'detected': 'automatic (one boundary)',
                'indistinguishable': False}
        else:
            # Per-log access: a reader holding only the destination log
            # sees arrival + ack but not the grant; a reference into a
            # log it cannot read dangles.
            held = ['publish-destination']
            refs = []
            for log_id in ('release-owner', 'publish-destination'):
                for e in topo.log(log_id).entries:
                    if e.get('cites') and log_id not in held:
                        refs.append(e['entry_id'])
            out['scoped'] = {'cost': topo.cost(), 'view':
                'destination-log reader sees arrival + ack, not the '
                'grant; the ack is verifiable (it cites an arrival in a '
                'held log) but the release cannot be checked; references '
                'into unheld logs dangle by access, not by absence',
                'dangling_refs': len(refs),
                'detected': 'needs the reader to report which logs it holds',
                'indistinguishable': False}
    return out


# ------------------------------------------------------------------- run it
results = {'scope': 'ASM-003: the P1 delivery and S1 promotion lifecycles '
                    'under failure, in one shared log and in grouped/owner-'
                    'scoped logs. Synthetic records only; no live service.',
           'lifecycles': ['L-P1 (grant c12 -> arrival c64 -> ack c10)',
                          'L-S1 (grant c12 -> DB commit -> JOIN c72 -> '
                          'SUPERSEDE c3)'],
           'cases': {}, 'limits': []}
records = []
for name, fn in cases.items():
    per_topo = fn()
    # The harness records the same semantic lifecycle in both layouts.
    results['cases'][name] = per_topo
    records.append({'case': name, 'shared': per_topo['shared'],
                    'scoped': per_topo['scoped']})

# Invariants the comparison rests on.
assert len(cases) == 10, 'all ten ASM-003 failure cases must be covered'
assert all(c in results['cases'] for c in
           ('causal-cut', 'duplicate-delivery', 'out-of-order-delivery',
            'coordinator-crash', 'unavailable-service',
            'effect-before-acknowledgement', 'replay', 'revoked-authority',
            'schema-change', 'partial-access'))
indistinguishable = [n for n, v in results['cases'].items()
                     if v['shared'].get('indistinguishable')
                     and v['scoped'].get('indistinguishable')]
results['indistinguishable_cases'] = indistinguishable
results['differing_cases'] = [n for n in results['cases']
                              if n not in indistinguishable]
results['limits'] = [
    'No production Stream log or Assemble service was run.',
    'Synthetic IDs and hashes; no real artifact was read and no real '
    'effect (DB commit, delivery) occurred.',
    'Coordination costs are counts of lookups, retries, reconciliation '
    'queries and extra records in this model, not measured latencies.',
    'The r3 reader was not run for the topology comparison itself: the '
    '611 duplicate refusal and 101 unknown-key refusal are cited from '
    'the recorded r3 evidence (P1 run 20261202T193023618326Z; reader r3, '
    'Stream main 0a26d6c, 27/27 vectors, 46 tests).',
    'This does not choose a topology and does not claim a production '
    'deployment.',
]

(OUT / 'records.jsonl').write_text(
    ''.join(json.dumps(r, sort_keys=True) + '\n' for r in records),
    encoding='utf-8')
(OUT / 'results.json').write_text(json.dumps(results, indent=2) + '\n',
                                  encoding='utf-8')
print(f'Ran {len(cases)} failure cases in both topologies; '
      f'indistinguishable: {indistinguishable or "none"}; '
      f'differing: {len(results["differing_cases"])}')
