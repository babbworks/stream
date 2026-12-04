#!/usr/bin/env python3
"""Build a readable page for the Digest → Join composition probe."""
import json
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "traces" / "digest-join-composition-001"
result = json.loads((DATA / "results.json").read_text(encoding="utf-8"))
records = [json.loads(line) for line in (DATA / "records.jsonl").read_text(encoding="utf-8").splitlines()]
rows = "\n".join(
    "<tr><td>c{}</td><td>{}</td><td>{}</td><td>{}</td><td><code>{}</code></td><td>{}</td><td><code>{}</code></td></tr>".format(
        row["coordinate"], escape(row["candidate_name"]), escape(" · ".join(row["nature"])),
        escape(row["phase"] + " (" + row.get("phase_status", "unassigned") + ")"), escape(row["subject"]),
        escape(json.dumps(row["operands"], sort_keys=True)),
        escape(json.dumps(row["evidence"], sort_keys=True))) for row in records)
refusals = "\n".join(
    "<li><strong>{}</strong><span>{}</span></li>".format(
        escape(item["case"]), escape(item["reason"])) for item in result["refusals"])

page = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Genero | Digest to Join composition</title>
<style>
:root{{--ink:#172533;--muted:#536577;--line:#d6e0e8;--blue:#dcecff;--teal:#d8f2ec;--gold:#fff0c9;--red:#9c3a38;--paper:#f4f7fa;--white:#fff}}
*{{box-sizing:border-box}} body{{margin:0;background:var(--paper);color:var(--ink);font:16px/1.5 system-ui,-apple-system,Segoe UI,sans-serif}}
main{{max-width:1180px;margin:auto;padding:34px 24px 60px}} h1{{font-size:clamp(1.8rem,4vw,3rem);line-height:1.08;margin:8px 0 12px;letter-spacing:-.035em}}
h2{{font-size:1.2rem;margin:0 0 12px}} p{{margin:8px 0;color:var(--muted)}} .eyebrow{{font-size:.75rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:#45627d}}
.lede{{font-size:1.08rem;max-width:800px}} .badge{{display:inline-block;border:1px solid var(--line);border-radius:99px;padding:4px 10px;font-size:.78rem;font-weight:700;background:#fff}}
.legend{{display:flex;gap:8px;flex-wrap:wrap;margin:20px 0 28px}} .key{{border-left:5px solid;padding:7px 12px;background:#fff;border-radius:5px;font-size:.82rem}}
.candidate{{border-color:#b78321}} .confirmed{{border-color:#278b76}} .service{{border-color:#637b90}}
.flow{{display:grid;grid-template-columns:repeat(7,minmax(135px,1fr));gap:24px;align-items:stretch;overflow-x:auto;padding:8px 2px 18px}}
.step{{position:relative;min-width:135px;border:1px solid var(--line);border-top:5px solid #637b90;background:#fff;border-radius:9px;padding:14px;box-shadow:0 3px 10px #20384b0a}}
.step.cand{{border-top-color:#b78321}} .step.confirm{{border-top-color:#278b76}} .step h3{{font-size:1rem;margin:7px 0}} .step small{{font-weight:800;text-transform:uppercase;letter-spacing:.05em;color:var(--muted)}}
.step:not(:last-child)::after{{content:'→';position:absolute;right:-21px;top:43%;font-size:1.2rem;color:#8193a2;font-weight:800}}
.position{{font:700 .78rem ui-monospace,monospace;color:#254b6b;background:#edf4fa;border-radius:4px;padding:3px 6px;display:inline-block}}
.panel{{background:#fff;border:1px solid var(--line);border-radius:10px;padding:20px;margin-top:18px}} .notice{{border-left:5px solid #b78321;background:#fff8e8;padding:14px 16px;border-radius:5px;margin-top:18px}}
.good{{color:#176451;font-weight:700}} .deny{{color:var(--red);font-weight:700}} table{{width:100%;border-collapse:collapse;font-size:.88rem}} th,td{{text-align:left;vertical-align:top;padding:10px;border-bottom:1px solid var(--line)}} th{{background:#f0f4f7;color:#344b60}}
code{{font-size:.82em;overflow-wrap:anywhere}} .scroll{{overflow:auto}} ul.failures{{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:9px}}
ul.failures li{{padding:11px;background:#fff5f4;border:1px solid #efd1cf;border-radius:6px}} ul.failures strong,ul.failures span{{display:block}} ul.failures span{{font-size:.85rem;color:var(--muted);margin-top:4px}}
.foot{{font-size:.85rem;border-top:1px solid var(--line);margin-top:28px;padding-top:16px}} @media(max-width:700px){{main{{padding:24px 14px}}.flow{{grid-template-columns:repeat(7,145px)}}}}
</style></head><body><main>
<div class="eyebrow">Genero · Stream record calculus</div><h1>Digest acceptance leads to a proposal, not a production write</h1>
<p class="lede">This source-grounded synthetic example carries an accepted Digest into a proposal-only Join request, then separates Join review and scoped bay staging from production Store promotion. Phase is displayed independently from the six position bits; the discrete grants and attestations carry a proposed instant phase.</p>
<div class="legend"><span class="key candidate">Candidate placement from the proposed 128 table</span><span class="key confirmed">Owner-confirmed composition</span><span class="key service">Service handoff or effect boundary</span></div>
<section class="flow" aria-label="Digest to production workflow">
<article class="step cand"><small>Intake report</small><span class="position">c66 · JOURNAL</span><h3>Digest report</h3><p>Candidate: service actor owns its own report subject.</p></article>
<article class="step cand"><small>Human review</small><span class="position">c10 · ATTEST</span><h3>Digest review</h3><p>Candidate: authenticated reviewer acts about the service owned Digest.</p></article>
<article class="step"><small>Control handoff</small><span class="badge">unpositioned</span><h3>Join request</h3><p>Exact Digest hash; <code>propose-only</code>. Existing record decisions remain required.</p></article>
<article class="step"><small>Join service</small><span class="badge">in review</span><h3>Change proposal</h3><p>Typed proposal binds its Digest and baseline. Planned writes are still proposed.</p></article>
<article class="step confirm"><small>J1 · proposal claim</small><span class="position">c10 · ATTEST</span><h3>Review exact proposal</h3><p>Claim carries proposal hash and baseline hash as evidence.</p></article>
<article class="step confirm"><small>J1 · stage permission</small><span class="position">c12 · GRANT</span><h3>Scoped authorization</h3><p>Grant names exact proposal, baseline and stage action.</p></article>
<article class="step"><small>Later S1 gate</small><span class="badge">separate grant</span><h3>Production Store</h3><p>Needs separate promotion authority bound to stage receipt and plan.</p></article>
</section>
<div class="notice"><strong>Key distinction:</strong> accepting a Digest enables proposal generation. The c10+c12 J1 composition can authorize staging into an isolated bay. It does not provide S1 production Store authority.</div>
<section class="panel"><h2>Two grants the recorder needs before an attributed claim</h2><p>When the native writer records a human review with <code>for</code> set to the authenticated reviewer, Stream's v0.1b authority rules require both:</p><ul><li><strong>709 · write right to this log</strong> — the service recorder may append here.</li><li><strong>706 · record for this actor</strong> — the service recorder may write on behalf of this reviewer.</li></ul><p>In the fixture each is a c12 GRANT with its own subject and scope. They are setup authority, separate from J1's later c12 permission to stage the exact proposal.</p></section>
<section class="panel"><h2>Pack bootstrap and the current runtime gap</h2><p><strong>Genero setup sequence:</strong> bind the hash-pinned declarations that identify the writer, reviewer and subject owners; issue log-write and record-for authority as separate records; only then allow the attributed c10 claim. These are setup authorities, distinct from the J1 stage grant and S1 promotion grant.</p><div class="scroll"><table><thead><tr><th>Boundary</th><th>Current Stream evidence</th><th>Genero consequence</th></tr></thead><tbody><tr><td>Pack + BIND</td><td>The parser accepts CREATE rows only; BIND imports declarations under root/admin authority.</td><td>Declare identities and contracts in Packs. Pack membership cannot grant write authority or activate a system.</td></tr><tr><td>706 · record for</td><td>The Rust path checks a record grant when an entry names a different actor.</td><td>Bind the authenticated reviewer as <code>for</code>; the native writer remains <code>rec</code>.</td></tr><tr><td>709 · write to log</td><td>The v0.1b spec requires this guard, but current <code>check_entry</code> lacks it. The existing scenario accepts <code>MEASURE</code> from an ungranted <code>scale:s1</code>.</td><td>Add a log-scoped writer grant and enforce it before append; test missing, wrong-scope and revoked grants.</td></tr></tbody></table></div><p>This is a source-grounded target contract, not a claim the current 24 November Rust build can enforce the full setup.</p></section>
<section class="panel"><h2>Phase is a separate field</h2><p>The four positioned rows are proposed as <strong>instant</strong>: c10 ATTEST records one factual claim, and c12 GRANT records one grant. This follows the current v0.1b reference semantics (§3.1, §5.7), where <code>is</code> sets a property and <code>may</code> opens a grant. It does not derive phase from any F/S/M/O/R/D bit or from the proposed verb name.</p><p>A grant's validity window describes when authority is live; it does not make the grant record a begin/end interval. Begin/end should describe an operation that itself spans time, and sample a reading in a series. The isolated-bay stage is a service effect without a positioned Stream record here, so it remains unphased. This is a proposed classification for the Genero model, not a claim that the current 64-verb kernel implements the 128-position table.</p></section>
<section class="panel"><h2>What the positioned rows carry</h2><div class="scroll"><table><thead><tr><th>Position</th><th>Name</th><th>Bit-defined nature</th><th>Phase</th><th>Subject</th><th>Operands</th><th>Evidence</th></tr></thead><tbody>{rows}</tbody></table></div></section>
<section class="panel"><h2>Refusal cases</h2><p>The fixture refuses stale or unaccepted inputs, missing or mismatched stage scope, and reuse of staging permission for production.</p><ul class="failures">{refusals}</ul></section>
<section class="panel"><h2>Evidence and limits</h2><p class="good">{escape(result['status'])} · {len(refusals)} refusal cases</p><p>{escape(result['scope'])}.</p><p>Both c66/c10 Digest placements remain candidates. The J1 c10+c12 pair is the owner-confirmed composition; this fixture checks its operand contract and bit nature, not a live Reader or Pack.</p></section>
<p class="foot">Next: map the authenticated Returns Console principal to Stream <code>for</code>, the MAKE writer to <code>rec</code>, and the Digest subject owner in the Register. Reader and View architecture stays deferred.</p>
</main></body></html>'''
target = HERE / "digest-join-composition.html"
target.write_text(page, encoding="utf-8")
print(f"wrote {target.name}: {len(records)} positioned rows, {len(result['refusals'])} refusal cases")
