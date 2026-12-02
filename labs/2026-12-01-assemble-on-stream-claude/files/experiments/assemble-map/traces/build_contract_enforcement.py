#!/usr/bin/env python3
"""Build a source/evidence coverage view for the seven confirmed Assemble seams."""
import csv
import html
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'contract-enforcement-001.csv'
rows = [
    {
        'seam': 'Q2 · exact question approval',
        'composition': 'c10 claim + c12 revision-scoped grant',
        'reader_evidence': 'Direct r3 tests accept c10+c12 with matching and deliberately mismatched revision/grant-boundary labels. Reader does not correlate or interpret those labels. Putting a hash in c12 m is refused with 710 because sign-class m is a quantity slot.',
        'assemble_contract': 'Question review is bound to revision/content hash; bundle selection authorization must name the same revision and action.',
        'domain_evidence': 'preparation-matrix-001: independent question/bundle reviews, stale content and stale review cases pass in a synthetic model.',
        'open': 'Prove the Pack/service binds the claim to the exact revision-scoped grant, including refusal when R is paired with a grant for R+1; exercise actual review/finalize.',
        'evidence_level': 'Synthetic domain test + direct r3 c10/c12 pair and scope-mismatch probe',
    },
    {
        'seam': 'B1 · bind Preparation Bundle members',
        'composition': 'c2 bundle identity + c8 per-member admission + c3 cited supersession',
        'reader_evidence': 'B1 generic c2/c8/c3 accepted on r3; c8 requires a c12 boundary grant. c3 leaves an undefined property value, with history retained.',
        'assemble_contract': 'Canonical full-document hash; ordered exact question snapshots; duplicate-member refusal; separate bundle review freshness.',
        'domain_evidence': 'bundle-promotion-001 and preparation-matrix-001 cover hash reproducibility, mutation/reorder staleness, duplicate refusal and independent review freshness.',
        'open': 'Run service-level composition/review/finalize against the real implementation, including retries and simultaneous revisions.',
        'evidence_level': 'Synthetic domain tests + generic r3 positions',
    },
    {
        'seam': 'D1 · receive frozen Dispatch artifact',
        'composition': 'c64 arrival + records evidence link to frozen Dispatch',
        'reader_evidence': 'Direct r3 test: c64 + records(Dispatch) is refused with 610 because records links reported→enacted entries of the same relation/class; the c64 arrival is F=world. c64 + acknowledges(Dispatch) is accepted under a party grant, but acknowledges does not establish provenance and is not a semantic substitute.',
        'assemble_contract': 'Worker verifies Dispatch identity and artifact hash before capture; mismatch is refused; record carries source and provenance.',
        'domain_evidence': 'dispatch-transfer-001 tests synthetic copy-once, recipient, tamper and same-key conflict guards; no live provider/Mach path.',
        'open': 'Owner review required: preserve or revise the confirmed link composition in light of the r3 polarity mismatch. Then test the agreed rule and real inbox/adopt/arrival lifecycle, including lost or duplicate transport.',
        'evidence_level': 'Synthetic transport guards + direct r3 link-polarity test',
    },
    {
        'seam': 'J1 · approve proposal against baseline',
        'composition': 'c10 proposal claim + c12 proposal/baseline grant + commit-time baseline check; c80 is later stage',
        'reader_evidence': 'Direct r3 tests accept c10+c12 with matching and mismatched proposal/stage-boundary labels. A c80 possible entry is also accepted under an `under` grant with a different boundary and no action 80; it stays pending and changes no membership. Reader does not bind claim, proposal, baseline, action and boundary.',
        'assemble_contract': 'Grant names exact proposal and baseline hashes; Join rechecks baseline atomically at commit; stage remains distinct from production.',
        'domain_evidence': 'join-commit-001 passes stale-baseline, changed proposal, missing claim/grant and isolated-stage guards in a synthetic model.',
        'open': 'Prove the Pack/Join service validates proposal claim, exact proposal and baseline against the grant before accepting c80; exercise the real stage command under a concurrent baseline change and verify refusal creates no stage.',
        'evidence_level': 'Synthetic domain test + direct r3 c10/c12/c80 mismatch probe',
    },
    {
        'seam': 'S1 · promote stage to owning store',
        'composition': 'c12 promotion grant + c72 resultant membership report + c3 prior-standing supersession',
        'reader_evidence': 'r3 c72 changes observed membership only; c12 and c3 generic forms pass in B1. No reader coordinate performs Store writes.',
        'assemble_contract': 'Store owns DB transaction, ID mapping, export/git recovery, promotion receipt and latest-only rollback; cross-store atomicity is a service protocol.',
        'domain_evidence': 'bundle-promotion-001 models Store failures; store-promotion-lifecycle-001 models a lost c72/c3 append, promotion-ID reconciliation and pending exports. Both are synthetic, not Store command runs.',
        'open': 'Owner decision: should c72 report the authoritative DB commit before CSV/Git converge? Then validate reconciliation against Store history on disposable state.',
        'evidence_level': 'Synthetic domain harness + r3 c72 state split',
    },
    {
        'seam': 'P1 · release, deliver and acknowledge',
        'composition': 'c12 artifact-scoped release grant + c64 destination arrival + acknowledges evidence on c10',
        'reader_evidence': 'r3 accepts c64 then c10 acknowledges and refuses a duplicate with 611. A non-party with log and receipt-property grants is refused with 610. Conversely, it accepts sourced c64 naming an unapproved destination and wrong-bytes artifact; source/hash/release verification is service-owned.',
        'assemble_contract': 'Publish defines the effect, destination identity, request ID and what evidence counts as a receipt; destination owner acknowledges once.',
        'domain_evidence': 'publish-delivery-001 rejects wrong destination, artifact hash and request ID synthetically; no effect was executed.',
        'open': 'Validate artifact hash, recipient and release grant in the adapter before c64; test one real effect plus lost-ack reconciliation; decide receipt contents and provider lookup.',
        'evidence_level': 'Synthetic domain guards + direct r3 positive, duplicate, wrong-party and unverified-arrival probes',
    },
    {
        'seam': 'X1 · retry identical request after uncertain result',
        'composition': 'No position resolves the protocol; records may carry a stable key and receipt.',
        'reader_evidence': 'r3 refuses duplicate acknowledgement with 611; this only prevents recording one acknowledgement twice.',
        'assemble_contract': 'Gateway compares stable request key and payload, returns prior result for an exact replay, and records changed payload as conflict.',
        'domain_evidence': 'gateway-001 returns applied/replay/key-conflict in a sequential prototype.',
        'open': 'Make effect and append atomic under concurrent retries; recover lost provider receipts and establish authenticated actor identity.',
        'evidence_level': 'Sequential protocol prototype; no full reader/service integration',
    },
]

fields = list(rows[0])
with OUT.open('w', encoding='utf-8', newline='') as f:
    w = csv.DictWriter(f, fieldnames=fields, lineterminator='\n')
    w.writeheader()
    w.writerows(rows)

headers = {
    'seam': 'Assemble seam', 'composition': 'Confirmed position relationship',
    'reader_evidence': 'What r3 has demonstrated', 'assemble_contract': 'What the service contract must enforce',
    'domain_evidence': 'Existing domain probe', 'open': 'Remaining evidence needed',
    'evidence_level': 'Evidence class',
}
thead = ''.join(f'<th>{html.escape(headers[k])}</th>' for k in fields)
tbody = ''.join('<tr>' + ''.join(f'<td>{html.escape(row[k])}</td>' for k in fields) + '</tr>' for row in rows)
page = '''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Assemble contract and enforcement coverage</title><style>
body{margin:0;background:#f4f3ed;color:#192b34;font:15px/1.5 system-ui,sans-serif}header{background:#163b3a;color:white;padding:20px max(20px,calc((100vw - 1550px)/2))}header a{color:#a7dec4}main{max-width:1600px;margin:auto;padding:24px}h1,h2{font-family:Georgia,serif}.intro{max-width:1000px;color:#425951}.scroll{overflow:auto;background:white;border:1px solid #d8e0db;border-radius:8px}table{border-collapse:collapse;min-width:1500px;width:100%;font-size:13px}th,td{border:1px solid #d8e0db;padding:10px;text-align:left;vertical-align:top}th{background:#eaf1ec;position:sticky;top:0}td:first-child{font-weight:700;color:#12675f;min-width:170px}td:nth-child(2){min-width:190px}td:nth-child(3),td:nth-child(4),td:nth-child(5),td:nth-child(6){min-width:220px}.note{margin:16px 0;padding:14px;background:#fff3dc;border-left:4px solid #c47f35}.legend{background:#e7efe9;border-left-color:#34866a}</style>
<header><a href="./">← Architecture map</a> · <a href="compositions.html">Confirmed compositions</a> · <a href="position-enforcement.html">Position enforcement</a> · <a href="store-promotion-lifecycle.html">S1 failure order</a> · <a href="log-topology.html">Log topology</a></header><main><h1>Contract and enforcement coverage</h1>
<p class="intro">This view keeps the owner-confirmed compositions intact and asks what each layer actually enforces. An r3 reader pass proves generic record acceptance and reader state changes. Synthetic service probes test domain rules separately. Neither is evidence that a live Assemble effect ran.</p>
<p class="note legend"><b>Reading the matrix:</b> confirmed positions are relationships in Assemble’s seam composition. Reader evidence is limited to Stream r3. Domain evidence is source-backed synthetic logic unless the row says otherwise. “Remaining evidence needed” is the next experiment, not a claim that the feature is absent.</p>
<div class="scroll"><table><thead><tr>'''+thead+'''</tr></thead><tbody>'''+tbody+'''</tbody></table></div>
<h2>Cross-cutting result</h2><p class="intro">The 128-position matrix provides record shapes and generic reader rules. Assemble still owns content hashes, revision/baseline scope, transport verification, provider effects, database writes, export recovery, retry identity and cross-store coordination. The next ASM-002 closeout should test the lifecycle transitions and failure ordering at those service boundaries before any topology or authority recommendation.</p></main></html>'''
(ROOT.parent / 'view' / 'contract-enforcement.html').write_text(page, encoding='utf-8')
print(f'Wrote {OUT} and view/contract-enforcement.html ({len(rows)} seams)')
