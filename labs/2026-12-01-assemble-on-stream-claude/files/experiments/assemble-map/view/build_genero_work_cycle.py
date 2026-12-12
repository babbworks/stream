#!/usr/bin/env python3
"""Render the synthetic Genero workflow as a portable HTML review page."""
import collections
import html
import json
from pathlib import Path

VIEW = Path(__file__).resolve().parent
TRACE = VIEW.parent / "traces" / "genero-work-cycle-001" / "records.jsonl"
OUTPUT = VIEW / "genero-work-cycle.html"

rows = [json.loads(line) for line in TRACE.read_text(encoding="utf-8").splitlines() if line.strip()]
groups = [
    ("Intent & preparation", lambda s: s.startswith(("question", "bundle"))),
    ("Dispatch & run", lambda s: s.startswith(("Dispatch", "Run", "Native Mach",
                                                   "provider process", "verified worker"))),
    ("Return & review", lambda s: s.startswith("Digest")),
    ("Join & stage", lambda s: s.startswith(("Join", "isolated Join"))),
    ("Promote & reconcile", lambda s: s.startswith(("promotion", "Store", "replace prior"))),
    ("Release & delivery", lambda s: s.startswith(("release", "Publish", "Provider", "destination", "acknowledgement"))),
]


def group_for(stage):
    for label, matches in groups:
        if matches(stage):
            return label
    return "Other"


counts = collections.Counter(group_for(row["stage"]) for row in rows)
positioned = sum(row.get("coordinate") is not None for row in rows)
unpositioned = len(rows) - positioned


def esc(value):
    return html.escape(str(value), quote=True)


def pretty(value):
    return esc(json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2))


flow_nodes = []
for label, _ in groups:
    flow_nodes.append(
        f'<div class="node"><small>{counts[label]} steps</small><strong>{esc(label)}</strong>'
        f'<span>{", ".join(esc(r.get("candidate_name", "service/domain")) for r in rows if group_for(r["stage"]) == label)}</span></div>'
    )
flow_html = '<div class="flow" role="list" aria-label="Generowork cycle">' + '<b class="arrow" aria-hidden="true">→</b>'.join(flow_nodes) + '</div>'

table_rows = []
for index, row in enumerate(rows, 1):
    coordinate = row.get("coordinate")
    if coordinate is None:
        position = '<span class="unpositioned">Unpositioned</span>'
        header = "—"
        verdict = "domain/service protocol"
    else:
        position = f'<strong>c{coordinate} · {esc(row["candidate_name"])}</strong>'
        header = " · ".join(esc(row["header"][axis]) for axis in ("F", "S", "M", "O", "R", "D"))
        verdict = esc(row["candidate_verdict"])
    phase_value = row.get("phase")
    if phase_value is None:
        phase_value = "instant (default)" if coordinate is not None else "unassigned (no position)"
    phase = esc(phase_value)
    detail = {
        "subject": row.get("subject"), "operands": row.get("operands"),
        "evidence": row.get("evidence"), "status": row.get("status"),
    }
    detail = {key: value for key, value in detail.items() if value is not None}
    table_rows.append(
        f'<tr data-search="{esc(json.dumps(row, ensure_ascii=False, sort_keys=True))}">'
        f'<td>{index:02d}</td><td>{esc(group_for(row["stage"]))}</td>'
        f'<td>{esc(row["stage"])}</td><td>{position}<small class="verdict">{verdict}</small></td>'
        f'<td class="header-bits">{header}</td><td>{phase}</td>'
        f'<td><details><summary>Inspect operands & evidence</summary><pre>{pretty(detail)}</pre></details></td></tr>'
    )

page = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Genero · composed work-cycle trace</title><style>
:root{{--ink:#192b34;--muted:#566b70;--bg:#f4f3ed;--line:#d8e0db;--teal:#155e57;--pale:#e7f1ea;--gold:#f2dfb8;--red:#f6e6de}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font:15px/1.5 system-ui,-apple-system,sans-serif}}
header{{background:#163b3a;color:#f6f7f0;padding:32px max(22px,calc((100vw - 1350px)/2))}}header a{{color:#b7e1c9}}h1,h2{{font-family:Georgia,serif}}h1{{font-size:clamp(32px,4vw,52px);line-height:1.05;margin:8px 0}}header p{{color:#d1e2d8;max-width:900px;margin:10px 0 0}}
main{{max-width:1450px;margin:auto;padding:26px 22px 54px}}section{{margin:26px 0}}.note{{background:#fff7e6;border-left:4px solid #c38a3d;padding:14px 17px;border-radius:5px}}
.stats{{display:flex;gap:10px;flex-wrap:wrap;margin:18px 0}}.stat{{background:white;border:1px solid var(--line);padding:10px 14px;border-radius:8px;min-width:145px}}.stat b{{display:block;font-size:20px;color:var(--teal)}}
.flow-wrap{{overflow:auto;padding:4px 0 12px}}.flow{{display:flex;align-items:stretch;gap:7px;min-width:1120px}}.node{{flex:1;background:white;border:1px solid var(--line);border-top:4px solid var(--teal);border-radius:8px;padding:12px;min-width:150px}}.node small,.node span{{display:block;color:var(--muted);font-size:12px}}.node strong{{display:block;margin:5px 0;color:var(--teal)}}.node span{{line-height:1.4}}.arrow{{align-self:center;color:#77968d;font-size:19px}}
.table-tools{{display:flex;gap:12px;align-items:center;flex-wrap:wrap;margin:12px 0}}input{{font:inherit;padding:10px 12px;border:1px solid #bfcfc6;border-radius:7px;min-width:260px}}#count{{color:var(--muted);font-size:13px}}.scroll{{overflow:auto;max-height:75vh;background:white;border:1px solid var(--line);border-radius:9px}}
table{{border-collapse:collapse;width:100%;min-width:1080px;font-size:13px}}th{{position:sticky;top:0;z-index:1;background:#eaf1ec;color:#31564d;text-align:left;text-transform:uppercase;letter-spacing:.05em;font-size:11px}}td,th{{padding:10px 12px;border-bottom:1px solid #e5ece7;vertical-align:top}}td:first-child{{color:var(--muted);font-variant-numeric:tabular-nums}}.header-bits{{font-family:ui-monospace,monospace;font-size:12px;white-space:nowrap}}.verdict{{display:block;color:var(--muted);font-size:11px;margin-top:3px}}.unpositioned{{display:inline-block;background:var(--gold);padding:2px 7px;border-radius:12px;font-weight:650}}small{{font-size:11px}}details summary{{cursor:pointer;color:var(--teal);font-weight:600}}pre{{white-space:pre-wrap;overflow-wrap:anywhere;background:#f5f7f5;padding:10px;border-radius:5px;font-size:12px;max-width:580px}}footer{{border-top:1px solid var(--line);margin-top:32px;padding-top:16px;color:var(--muted);font-size:13px}}a{{color:var(--teal)}}
@media(max-width:700px){{main{{padding:18px 12px 38px}}header{{padding:25px 16px}}}}
</style></head><body>
<header><a href="index.html">← Architecture map</a> · <a href="crosswalk.html">128-position Assemble crosswalk</a> · <a href="compositions.html">Confirmed compositions</a>
<h1>Genero · composed work-cycle trace</h1><p>One source-grounded workflow explored through Stream's proposed 128-position table. Candidate names are shown with the six header facets that define their coordinates; service effects and unassigned lifecycle steps stay visible outside the positioned records.</p></header>
<main><p class="note"><b>Study status:</b> synthetic composition model, not a running Genero system, adopted Pack, or end-to-end Assemble execution. The 128 candidate table is published but still open. The F/S/M/O/R/D facets define each position; phase is independent. Positioned records without an explicit marker are instant; unpositioned service and domain steps have no phase assignment. Reader/interface architecture stays deferred.</p>
<div class="stats"><div class="stat"><b>{len(rows)}</b> trace steps</div><div class="stat"><b>{positioned}</b> positioned candidate records</div><div class="stat"><b>{unpositioned}</b> unpositioned lifecycle/effect steps</div><div class="stat"><b>0</b> phases inferred from coordinates</div></div>
<section><h2>Workflow overview</h2><p>Arrows show causal progression, not one transaction or one log. The Store and provider effects happen outside Stream; later records report or acknowledge their outcomes.</p><div class="flow-wrap">{flow_html}</div></section>
<section><h2>Trace records</h2><p>For positioned records, the header column is always ordered F · S · M · O · R · D. Candidate names and verdicts are reference metadata from the fresh table, not adopted semantics.</p><div class="table-tools"><input id="filter" type="search" placeholder="Filter stage, candidate, IDs, evidence…" aria-label="Filter trace records"><span id="count" aria-live="polite"></span></div><div class="scroll"><table><thead><tr><th>#</th><th>Workflow section</th><th>Event</th><th>Coordinate and candidate</th><th>F · S · M · O · R · D</th><th>Phase</th><th>Operands and evidence</th></tr></thead><tbody id="rows">{''.join(table_rows)}</tbody></table></div></section>
<footer>Source package: <code>experiments/assemble-map/traces/genero-work-cycle-001/</code>. Validation details and recorded run evidence are in the lab's trace results and evidence register. Domain hashes and effects are synthetic.</footer></main>
<script>const input=document.getElementById('filter'),rows=[...document.querySelectorAll('#rows tr')],count=document.getElementById('count');function update(){{const q=input.value.trim().toLowerCase();let shown=0;for(const row of rows){{const match=row.dataset.search.toLowerCase().includes(q);row.hidden=!match;if(match)shown++}}count.textContent=shown+' of '+rows.length+' records'}}input.addEventListener('input',update);update();</script>
</body></html>'''
OUTPUT.write_text(page, encoding="utf-8")
print(f"Wrote {OUTPUT} ({len(rows)} rows; {positioned} positioned, {unpositioned} unpositioned)")
