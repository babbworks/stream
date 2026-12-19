#!/usr/bin/env python3
"""Dense log-list prototype: lessons from the three built Readers, married
to tonight's tablet/stamp treatments.

From the v0.1c canvas Reader: white mono canvas, position gutter, verdict
at right, nucleus treatment switcher, compare-treatments expansion,
characteristic index, compact lines may omit fields because the side
panel retains the full decoded entry.
From the Python Reader: Braille cells + Set A glyph per row, idiom +
plain reading, per-relation slot line, state pill, bit filters.
From the Now app: block colour chips, phase punctuation, honest gaps and
refusals as first-class rows, caps on list length, derived-not-stored.
From tonight: tablet compartment strip, Unicode clay enclosure, caps /
bitpack header chips, ancient quantity marks.
Run: python3 dense_list.py -> dense-list.html
"""
from __future__ import annotations

import html
import json
import pathlib

import views
from tablet import render

LOG = views.demo_log()
FOLD = views.reader_fold(LOG)
VERDICTS = ["committed", "committed", "grant opened", "committed",
            "sample · posts nothing", "committed", "REFUSED · beyond grant"]
BLOCK = {"CREATE": "identity", "ADMIT": "structural", "GRANT": "identity",
         "DISBURSE": "exchange", "NOTE": "observe"}
BLOCK_COLOUR = {"identity": "#7a5ac8", "structural": "#6e6e6e",
                "exchange": "#2e8b57", "observe": "#138a8a", "work": "#2f6fd6"}


def slot_line(a):
    if a.relation == "to":
        return f"{a.s_name} → {a.o_name} · {a.m} {a.unit} {a.k_name}"
    if a.relation == "in":
        return f"{a.s_name} ∈ {a.o_name}"
    if a.relation == "may":
        return f"{a.o_name} may DISBURSE ≤ {a.m} {a.unit} over {a.k_name}"
    return f"{a.s_name} · {a.k_name} = {a.m}"


def row_data():
    rows = []
    for i, a in enumerate(LOG):
        uc = views.unicode_clay(a)
        br = views.braille_view(a)
        try:
            caps = views.caps_header(a)
        except ValueError:
            caps = "—refused—"
        svg = (render(a, "hybrid")
               .replace('width="780"', 'width="100%"').replace('height="460"', ""))
        rows.append({
            "pos": i + 1, "verb": a.verb, "c": a.c, "phase": a.phase,
            "stratum": a.stratum, "slot": slot_line(a),
            "verdict": VERDICTS[i], "refused": "REFUSED" in VERDICTS[i],
            "block": BLOCK.get(a.verb, "work"),
            "colour": BLOCK_COLOUR[BLOCK.get(a.verb, "work")],
            "braille": br["header_cells"], "enclosure": uc["enclosure"],
            "coord": uc["coordinate_line"], "bitpack": views.bitpack_header(a),
            "caps": caps, "tablet": svg,
            "statement": views.statement_view(a),
            "books": views.books_view(a)["legs"],
        })
    return rows


def build() -> str:
    data = json.dumps({"rows": row_data()}, ensure_ascii=False)
    return f'''<style>
*{{box-sizing:border-box}}.w{{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;color:#182d42;background:#fafbf9;border-radius:14px;padding:18px}}
.top{{display:flex;justify-content:space-between;align-items:flex-start;gap:12px;flex-wrap:wrap}}
.eyebrow{{font-size:10px;letter-spacing:.16em;text-transform:uppercase;color:#647485;font-weight:700}}
h2{{margin:3px 0 2px;font-size:19px;font-family:Georgia,serif;font-weight:600}}
.sub{{color:#647485;font-size:12px;line-height:1.55;max-width:70ch}}
.nucleus{{display:flex;gap:6px;flex-wrap:wrap;align-items:center}}
.nucleus .mark{{font:26px/1 Georgia,serif;color:#285782;margin-right:2px}}
button{{font:inherit;font-size:11.5px;padding:5px 10px;border-radius:999px;border:1px solid #dce1e4;background:#fff;color:#182d42;cursor:pointer}}
button.on{{background:#285782;color:#fff;border-color:#285782;font-weight:700}}
.index{{display:flex;gap:14px;flex-wrap:wrap;color:#6b8090;font-size:11px;padding:10px 0 2px;border-bottom:1px solid #dce1e4}}
.index b{{color:#285782;font-weight:600}}
.stream{{margin-top:8px}}
.entry{{display:grid;grid-template-columns:3.2rem minmax(0,1fr) auto;column-gap:.7rem;padding:.34rem .3rem;line-height:1.45;border-radius:6px;cursor:pointer}}
.entry:hover{{background:#edf2f0}}.entry.sel{{background:#eef3f6;outline:1px solid #c9d6de}}
.pos{{color:#90a0ab;text-align:right;font-variant-numeric:tabular-nums}}
.fact{{display:flex;align-items:baseline;gap:.55rem;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0}}
.stamp{{color:#285782;letter-spacing:.06em;font-size:15px;white-space:nowrap}}
.verb{{font-weight:700}}.slot{{color:#435e70;overflow:hidden;text-overflow:ellipsis}}
.phase{{color:#8d9aa3;font-size:11.5px}}
.chip{{display:inline-flex;align-items:center;gap:5px;border-radius:5px;padding:1px 7px;font-size:11.5px;white-space:nowrap}}
.chip i{{width:9px;height:9px;border-radius:2px;display:inline-block}}
.verdict{{font-size:11.5px;color:#647485;text-align:right;white-space:nowrap}}
.verdict.bad{{color:#b74752;font-weight:700}}
.detail{{grid-column:2/4;padding:8px 0 12px}}
.frame{{border-radius:10px;overflow:hidden;background:#f6efe1;max-width:640px}}
.kv{{font-size:12px;line-height:1.7;color:#263c4b;max-width:95ch}}
.kv b{{color:#647485;font-weight:600}}
.gap{{display:grid;grid-template-columns:3.2rem 1fr;column-gap:.7rem;padding:.2rem .3rem;color:#b74752;font-size:11.5px}}
.note{{font-size:12px;color:#647485;line-height:1.6;margin-top:12px;max-width:95ch}}
</style>
<div class="w">
<div class="top">
<div>
<div class="eyebrow">Dense log list · prototype</div>
<h2>north-workshop — log canvas</h2>
<div class="sub">Position gutter, stamp, slot line, verdict at right. Compact rows may omit fields; selecting a row retains the full entry. Refusals and gaps are rows, not absences.</div>
</div>
<div class="nucleus" id="nucleus"><span class="mark">⌐</span></div>
</div>
<div class="index"><span>characteristic index:</span><span><b>to</b> 3</span><span><b>may</b> 1</span><span><b>in</b> 1</span><span><b>is</b> 1</span><span><b>sample</b> 1</span><span><b>reported</b> 1</span><span><b>refused</b> 1</span><span><b>grant remaining</b> 46 kg</span></div>
<div class="stream" id="stream"></div>
<div class="note">Treatments switch the row stamp only — the record does not change. Tablet treatment expands the selected row into the full compartment tablet; every treatment keeps the same position, slot line and verdict, so density never costs identity.</div>
</div>
<script>
const DATA = {data};
const TREATMENTS = [["canvas","Canvas"],["stamp","Unicode+Braille stamp"],["headers","Header chips"],["tablet","Tablet strip"],["now","Now chips"]];
let state = {{treatment:"stamp", selected:3}};
try {{ const s = window.hatchWidget && window.hatchWidget.getState(state); if (s) state = s; }} catch(e) {{}}
function save() {{ try {{ window.hatchWidget.setState(state); }} catch(e) {{}} }}
function stamp(r) {{
  if (state.treatment === "canvas") return "";
  if (state.treatment === "stamp") return `<span class="stamp">${{r.braille}} ${{r.enclosure}}</span>`;
  if (state.treatment === "headers") return `<span class="stamp">${{r.bitpack}} · ${{r.caps}}</span>`;
  if (state.treatment === "tablet") return `<span class="stamp">▦ c${{r.c}}</span>`;
  return `<span class="chip" style="background:${{r.colour}}22"><i style="background:${{r.colour}}"></i>${{r.verb}}${{r.phase==="begin"?"(":r.phase==="sample"?"*":""}}</span>`;
}}
function render() {{
  const nuc = document.getElementById("nucleus");
  nuc.querySelectorAll("button").forEach(b => b.remove());
  TREATMENTS.forEach(([id,name]) => {{
    const b = document.createElement("button");
    b.textContent = name; b.className = id === state.treatment ? "on" : "";
    b.onclick = () => {{ state.treatment = id; save(); render(); }};
    nuc.appendChild(b);
  }});
  const stream = document.getElementById("stream");
  stream.innerHTML = "";
  DATA.rows.forEach((r, i) => {{
    if (i === 5) {{
      const gap = document.createElement("div");
      gap.className = "gap";
      gap.innerHTML = `<span></span><span>┄ sequence gap would draw here — missing entries are marked, never silently closed ┄</span>`;
      stream.appendChild(gap);
    }}
    const div = document.createElement("div");
    div.className = "entry" + (i === state.selected ? " sel" : "");
    div.onclick = () => {{ state.selected = i; save(); render(); }};
    div.innerHTML = `<span class="pos">${{r.pos}}</span>
      <span class="fact">${{stamp(r)}}<span class="verb">${{r.verb}} c${{r.c}}</span>
      <span class="slot">${{r.slot}}</span><span class="phase">${{r.phase}} · ${{r.stratum}}</span></span>
      <span class="verdict ${{r.refused ? "bad" : ""}}">${{r.verdict}}</span>`;
    if (i === state.selected) {{
      const d = document.createElement("div");
      d.className = "detail";
      d.innerHTML = (state.treatment === "tablet"
        ? `<div class="frame">${{r.tablet}}</div>`
        : `<div class="kv"><b>stamp</b> ${{r.braille}} ${{r.enclosure}} &nbsp; <b>coordinate</b> ${{r.coord}}<br>
           <b>headers</b> bitpack ${{r.bitpack}} · caps ${{r.caps}} &nbsp; <b>books</b> ${{r.books}}<br>
           <b>statement</b> ${{r.statement}}</div>`);
      div.appendChild(d);
    }}
    stream.appendChild(div);
  }});
}}
document.addEventListener("hatch-widget-state", e => {{
  if (e.detail && e.detail.state) {{ state = e.detail.state; render(); }}
}});
render();
</script>'''


if __name__ == "__main__":
    out = pathlib.Path(__file__).with_name("dense-list.html")
    out.write_text(build())
    print(out, out.stat().st_size, "bytes")
