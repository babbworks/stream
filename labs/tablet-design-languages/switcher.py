#!/usr/bin/env python3
"""Switchable demo: one 7-act log, every design language as a tab.
Data is precomputed by views.py/tablet.py so the demo cannot drift from
the encodings. Run: python3 switcher.py  -> switcher.html"""
from __future__ import annotations

import html
import json
import pathlib

import views
from tablet import render

LANGS = [
    ("tablet", "Tablet", "exploration 2026-12-19"),
    ("unicode", "Unicode clay", "proposal 2026-11-30"),
    ("braille", "Braille", "direction-lab proposal"),
    ("bitpack", "Bitpack", "adopted working draft"),
    ("caps", "Caps", "lab 2026-11-27"),
    ("grammar", "Grammar", "lab, unconfirmed"),
    ("coordinate", "Coordinate", "space 2026-11-29"),
    ("verb", "Verb row", "Verb Table v1"),
    ("statement", "Statement", "tracker 2026-12-17"),
    ("pulse", "Pulse", "meditation 2026-12-05"),
    ("shape", "Shape glyph", "meditation 2026-12-04"),
    ("books", "Books", "adopted direction"),
    ("monoid", "Monoid", "gen-spec-2 §2.6"),
    ("reader", "Reader fold", "card 12 core set"),
    ("meditation", "Meditation", "sensibility layer"),
]


def esc(s):
    return html.escape(str(s))


def act_views(act, fold):
    uc, br = views.unicode_clay(act), views.braille_view(act)
    bp = views.bitpack_header(act)
    try:
        caps = views.caps_header(act)
        caps_body = (f'<div class="big mono">{esc(caps)}</div>'
                     f'<div class="mono">{esc(views.caps_decode(caps))}</div>')
    except ValueError as e:
        caps_body = f'<div class="mono">REFUSED — {esc(e)}</div>'
    gram = views.grammar_header(act, delta=86400)
    co, vr = views.coordinate_view(act), views.verb_row(act)
    pu, sg, bk = views.pulse_view(act), views.shape_glyph(act), views.books_view(act)
    mono, med = views.monoid_view(act), views.meditation_view(act)
    svg = render(act, "hybrid").replace('width="780"', 'width="100%"').replace('height="460"', "")
    verdicts = "<br>".join(esc(v) for v in fold["verdicts"])
    books_str = " · ".join(f"{b}/{k} {v:+d}" for (b, k), v in sorted(fold["books"].items()))
    return {
        "tablet": f'<div class="frame">{svg}</div><div class="note">Hybrid: clay surface, skeleton showing, pit-field payload. Same compartments in clay and scan modes.</div>',
        "unicode": f'<div class="big">{esc(uc["enclosure"])}</div><div class="mono">{esc(uc["coordinate_line"])}</div><div class="note">{esc(uc["note"])}</div>',
        "braille": f'<div class="big">{br["header_cells"]}</div><div class="mono">header9 = {br["header_value"]} · payload {br["payload_cells"]}</div><div class="note">{esc(br["note"])}</div>',
        "bitpack": f'<div class="big mono">{bp}</div><div class="mono">{esc(views.bitpack_decode(bp))}</div><div class="note">5 chars / 30 bits, filterable without decoding payload. Layout-faithful, not claimed canonical.</div>',
        "caps": caps_body + '<div class="note">Case bits are named flags: extended/estimate/change/modality/direction. 31 pairs, base-31 capacity.</div>',
        "grammar": f'<div class="mono">one-day delta: {gram["decimal"]} · {gram["base36"]} · {gram["factored"]}</div><div class="note">{esc(gram["note"])}</div>',
        "coordinate": f'<div class="mono">{esc(co["ladder"])}</div><div class="mono">128-grid row {co["grid"]["row"]} col {co["grid"]["col"]} · neighbours {esc(co["neighbours"])}</div><div class="note">{esc(co["note"])}</div>',
        "verb": f'<div class="mono">c{vr["c"]} {vr["verb"]} · {vr["axes"]} · {vr["reach"]}</div><div class="mono">{vr["signature"]}</div>',
        "statement": f'<div class="stmt">{esc(views.statement_view(act))}</div>',
        "pulse": f'<div class="big mono">{pu["wire"]}</div><div class="mono">bits {pu["bits"]}</div><div class="note">{esc(pu["note"])}</div>',
        "shape": f'<div class="big">{sg["glyph"]}</div><div class="mono">{esc(sg["variables"])}</div><div class="note">{esc(sg["note"])}</div>',
        "books": f'<div class="mono">{esc(bk["legs"])}</div><div class="note">{esc(bk["note"])}</div>',
        "monoid": f'<div class="mono">{esc(mono["address"])}</div><div class="mono">ancestors: {esc(" ⊂ ".join(mono["ancestors"]))}</div><div class="note">{esc(mono["note"])}</div>',
        "reader": f'<div class="mono">{verdicts}</div><div class="mono">books: {esc(books_str)} · grant remaining {fold["grant"]["remaining"]}</div><div class="note">{esc(fold["note"])}</div>',
        "meditation": '<div class="stmt">' + "<br>".join(
            f"<b>{esc(k)}</b> — {esc(v)}" for k, v in med["mapping"].items())
            + f'</div><div class="note">{esc(med["note"])}</div>',
    }


def build_switcher() -> str:
    log = views.demo_log()
    fold = views.reader_fold(log)
    acts = [{
        "label": f"{i+1}. {a.verb} c{a.c} · {a.m} {a.unit}",
        "sub": f"{a.s_name} → {a.o_name} · {a.phase} · {a.stratum}",
        "views": act_views(a, fold),
    } for i, a in enumerate(log)]
    data = json.dumps({"langs": LANGS, "acts": acts}, ensure_ascii=False)
    return f'''<style>
*{{box-sizing:border-box}}.w{{font-family:inherit;color:var(--hatch-widget-text);padding:6px}}
.eyebrow{{font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:var(--hatch-widget-muted);font-weight:700}}
h2{{margin:4px 0 2px;font-size:20px}}.sub{{color:var(--hatch-widget-muted);font-size:13px;line-height:1.5;margin-bottom:10px}}
.row{{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:8px}}
button{{font:inherit;font-size:12px;padding:6px 10px;border-radius:999px;border:1px solid var(--hatch-widget-border);
background:var(--hatch-widget-surface);color:var(--hatch-widget-text);cursor:pointer}}
button.on{{background:var(--hatch-widget-accent);color:var(--hatch-widget-on-accent);border-color:var(--hatch-widget-accent);font-weight:700}}
.lbl{{font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:var(--hatch-widget-muted);font-weight:700;margin:10px 0 5px}}
.panel{{border:1px solid var(--hatch-widget-border);border-radius:16px;padding:14px;background:var(--hatch-widget-surface);min-height:180px}}
.frame{{border-radius:12px;overflow:hidden;background:#f6efe1}}
.big{{font-size:36px;line-height:1.3}}.mono{{font-family:monospace;font-size:13px;line-height:1.65;word-break:break-all}}
.stmt{{font-size:14px;line-height:1.65}}.note{{font-size:12px;line-height:1.55;color:var(--hatch-widget-muted);margin-top:8px}}
.status{{font-size:11px;letter-spacing:.1em;text-transform:uppercase;color:var(--hatch-widget-muted);margin-bottom:8px}}
</style>
<div class="w">
<div class="eyebrow">Stream · one log · every design language</div>
<h2>Switch the language, keep the act</h2>
<div class="sub">Seven acts: define, admit, grant, disburse, sample, disburse, and one that refuses. Pick an act, then switch languages — the bits are the record, every tab is a view. Status of each language is shown, never blurred.</div>
<div class="lbl">Act</div><div class="row" id="acts"></div>
<div class="lbl">Design language</div><div class="row" id="langs"></div>
<div class="panel"><div class="status" id="status"></div><div id="body"></div></div>
</div>
<script>
const DATA = {data};
let state = {{act: 3, lang: "tablet"}};
try {{ const s = window.hatchWidget && window.hatchWidget.getState(state); if (s) state = s; }} catch(e) {{}}
function save() {{ try {{ window.hatchWidget.setState(state); }} catch(e) {{}} }}
function render() {{
  const acts = document.getElementById("acts"), langs = document.getElementById("langs");
  acts.innerHTML = ""; langs.innerHTML = "";
  DATA.acts.forEach((a, i) => {{
    const b = document.createElement("button");
    b.textContent = a.label; b.className = i === state.act ? "on" : "";
    b.title = a.sub;
    b.onclick = () => {{ state.act = i; save(); render(); }};
    acts.appendChild(b);
  }});
  DATA.langs.forEach(([id, name, status]) => {{
    const b = document.createElement("button");
    b.textContent = name; b.className = id === state.lang ? "on" : "";
    b.onclick = () => {{ state.lang = id; save(); render(); }};
    langs.appendChild(b);
  }});
  const act = DATA.acts[state.act];
  const lang = DATA.langs.find(l => l[0] === state.lang);
  document.getElementById("status").textContent =
    act.label + " — " + act.sub + "  ·  " + lang[1] + " (" + lang[2] + ")";
  document.getElementById("body").innerHTML = act.views[state.lang];
}}
document.addEventListener("hatch-widget-state", e => {{
  if (e.detail && e.detail.state) {{ state = e.detail.state; render(); }}
}});
render();
</script>'''


if __name__ == "__main__":
    out = pathlib.Path(__file__).with_name("switcher.html")
    out.write_text(build_switcher())
    print(out, out.stat().st_size, "bytes")
