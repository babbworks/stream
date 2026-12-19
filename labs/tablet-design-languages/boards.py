#!/usr/bin/env python3
"""Board views: a board's nature and scope rendered in the design languages
and ancient material cultures explored for acts. A board is not an act —
it is purpose, horizon, authority boundary, members, kinds, grants, books,
address and lifecycle. Each style answers: what kind of place is this,
what may happen here, who belongs, and where does its scope end?

Ancient board-forms, each real:
  kudurru   Babylonian boundary stone: grant inscription, divine symbols,
            curse against whoever moves the boundary
  ding      Chinese bronze vessel inscription: royal grant recorded in metal
  stela     Maya stela: dedication, ruler portrait, period-ending date
  annals    Palermo Stone: year compartments, events and measures per reign
  terminus  Roman boundary stone: whose land, how far, under what law
  codex     Mexica place glyph: hill sign naming the town and its tribute
Plus our own: tablet card, Unicode clay, monoid path, Reader purpose-tree.
Run: python3 boards.py -> boards.html
"""
from __future__ import annotations

import hashlib
import html
import json
import pathlib
import random
from dataclasses import dataclass, field

W, H = 780, 460


@dataclass
class Board:
    name: str
    path: tuple
    purpose: str
    horizon: str
    pace: str
    profile: str
    owner: str
    members: list
    kinds: list
    grants: list
    books: list
    lifecycle: str
    opened: str
    scope_note: str


BOARDS = [
    Board(
        name="north-workshop", path=("north-workshop",),
        purpose="hold and issue steel stock for machining cells",
        horizon="open-ended, reviewed yearly", pace="daily postings",
        profile="manufacturing (adds refusals only)",
        owner="morgen", members=["ada-machining-cell", "ben-lathe-cell"],
        kinds=["steel-bar-4140 (kg)", "bracket-blank (piece)"],
        grants=["G-17 disburse ≤100 kg to ada", "G-18 receive returns"],
        books=["(north-workshop, steel-bar-4140) −54 kg"],
        lifecycle="live", opened="GENESIS by morgen",
        scope_note="scope ends at the workshop door: cells hold their own boards"),
    Board(
        name="steel-store", path=("north-workshop", "steel-store"),
        purpose="one rack, one kind, counted exactly",
        horizon="until stock exhausted", pace="per disburse",
        profile="manufacturing / stores",
        owner="north-workshop", members=["ada-machining-cell"],
        kinds=["steel-bar-4140 (kg)"],
        grants=["G-17 pinned to this board, no join"],
        books=["(steel-store, steel-bar-4140) −54 kg"],
        lifecycle="live, exhaustible", opened="child of north-workshop",
        scope_note="child board: narrower than parent, never wider"),
    Board(
        name="questions", path=("babb-work", "questions"),
        purpose="capture short questions as acts, route answers back",
        horizon="rolling, no close date", pace="as they arise",
        profile="none (base kernel only)",
        owner="morgen", members=["claude", "codex", "morgen"],
        kinds=["question (text)", "answer (text)"],
        grants=["agents may NOTE, only morgen may GRANT"],
        books=["no posting legs — record only"],
        lifecycle="live", opened="child of babb-work",
        scope_note="reported stratum welcome; nothing here posts quantity"),
]


def _rng(board: Board, salt: str) -> random.Random:
    seed = hashlib.sha256(f"{board.name}{salt}".encode()).hexdigest()
    return random.Random(int(seed[:12], 16))


def _frame(bg, border, rx=18):
    return (f'<rect x="6" y="6" width="{W-12}" height="{H-12}" rx="{rx}" '
            f'fill="{bg}" stroke="{border}" stroke-width="3"/>')


def _t(x, y, s, size=14, fill="#3a2a18", anchor="middle", family="serif", bold=False):
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" '
            f'font-family="{family}" font-weight="{"bold" if bold else "normal"}">'
            f'{html.escape(str(s))}</text>')


def _cap(left, right, fill="#6b5636"):
    return (_t(26, H - 18, left, 11.5, fill, "start", "monospace")
            + _t(W - 26, H - 18, right, 11.5, fill, "end", "monospace"))


def _address(board: Board) -> str:
    letters, addr = [], "ε"
    for name in board.path:
        digest = hashlib.sha256(f"{addr}/{name}".encode()).hexdigest()[:6]
        letters.append(f"g[{name}·{digest}]")
        addr = "·".join(letters)
    return addr


# ------------------------------------------------------------------ styles ---

def st_tablet(b: Board) -> str:
    p = [_frame("#f3ead6", "#8a6d3b", 22)]
    boxes = [(26, 26, 210, 150), (252, 26, 276, 150), (544, 26, 210, 150),
             (26, 192, 210, 164), (252, 192, 276, 164), (544, 192, 210, 164)]
    titles = ["board", "purpose · horizon", "owner · lifecycle",
              "members (in)", "kinds · grants (may)", "books (derived)"]
    bodies = [[b.name, "⬢"], [b.purpose, f"horizon: {b.horizon}", f"pace: {b.pace}"],
              [b.owner, b.lifecycle, b.opened],
              b.members, b.kinds + b.grants, b.books]
    for (x, y, w, h), title, body in zip(boxes, titles, bodies):
        p.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="none" stroke="#8a6d3b" stroke-width="2"/>')
        p.append(_t(x + 14, y + 26, title, 11, "#8a6d3b", "start", "monospace"))
        for i, line in enumerate(body):
            size = 34 if line == "⬢" else (16 if i == 0 and title == "board" else 12.5)
            p.append(_t(x + w / 2, y + 62 + i * 26, line, size, bold=(title == "board" and i == 0)))
    p.append(_t(W / 2, 392, b.scope_note, 13, "#6b5636", family="monospace"))
    p.append(_cap("BOARD AS TABLET · COMPARTMENTS OF NATURE & SCOPE", f"profile: {b.profile}"))
    return "".join(p)


def st_kudurru(b: Board) -> str:
    rng = _rng(b, "kudurru")
    p = [_frame("#ded3bd", "#7a6a4a", 90)]
    ink = "#4c3f28"
    # divine symbols row across the rounded top
    symbols = ["☀", "☾", "★", "♆", "⚡"]
    for i, s in enumerate(symbols):
        p.append(_t(190 + i * 100, 92, s, 40, ink))
    p.append(f'<line x1="90" y1="116" x2="{W-90}" y2="116" stroke="{ink}" stroke-width="2.4"/>')
    # inscription columns of wedge clusters
    for col in range(3):
        x = 150 + col * 200
        for r in range(7):
            for c in range(3):
                wx, wy = x + c * 34, 150 + r * 30
                p.append(f'<path d="M{wx} {wy} l16 6 l-16 6 Z" fill="{ink}" opacity="0.85"/>')
    lines = [f"This stone marks the board {b.name}.",
             f"Purpose: {b.purpose}.",
             f"Granted by {b.owner}; horizon {b.horizon}.",
             f"Members admitted: {', '.join(b.members)}.",
             f"Whoever moves this boundary,",
             f"widens its scope without grant,",
             f"or posts beyond its law — refused."]
    for i, line in enumerate(lines):
        p.append(_t(W / 2, 392 + i * 0, "", 1))  # spacer no-op keeps layout honest
    p.append(_t(W / 2, 404, " · ".join(lines[:3]), 12.5, ink))
    p.append(_t(W / 2, 428, " ".join(lines[3:]), 12.5, ink))
    p.append(_cap("KUDURRU · BOUNDARY STONE WITH GRANT & CURSE (BABYLON)", b.scope_note))
    return "".join(p)


def st_ding(b: Board) -> str:
    rng = _rng(b, "ding")
    p = [_frame("#e8e2cf", "#6e6250", 16)]
    bronze, ink = "#7a6a4a", "#3f382a"
    # vessel silhouette: body, rim, handles, three legs
    p.append(f'<path d="M170 130 H610 Q620 300 520 340 H260 Q160 300 170 130 Z" fill="#b3a37e" stroke="{bronze}" stroke-width="4"/>')
    p.append(f'<rect x="150" y="104" width="480" height="30" rx="10" fill="#9a8a64" stroke="{bronze}" stroke-width="3"/>')
    for x in (210, 570):
        p.append(f'<path d="M{x} 104 q {0} -44 {36 if x<400 else -36} -40" fill="none" stroke="{bronze}" stroke-width="9"/>')
    for x in (260, 390, 520):
        p.append(f'<path d="M{x-18} 340 h36 l-8 62 h-20 Z" fill="#9a8a64" stroke="{bronze}" stroke-width="3"/>')
    # inscription inside the vessel: character columns
    for col in range(6):
        x = 560 - col * 62
        for r in range(4):
            y = 176 + r * 40
            for _ in range(3):
                x1, y1 = x + rng.uniform(-13, 13), y + rng.uniform(-14, 14)
                p.append(f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x1+rng.uniform(-18,18):.0f}" '
                         f'y2="{y1+rng.uniform(-14,14):.0f}" stroke="{ink}" stroke-width="2.4" stroke-linecap="round"/>')
    p.append(_t(W / 2, 76, f"bronze inscription — the grant of {b.name}", 16, ink, bold=True))
    p.append(_t(W / 2, 428, f"{b.owner} grants: {b.purpose} · members {', '.join(b.members)} · cast to outlast memory", 12.5, ink))
    p.append(_cap("BRONZE DING · GRANT CAST IN METAL (ZHOU CHINA)", f"horizon: {b.horizon}"))
    return "".join(p)


def st_stela(b: Board) -> str:
    p = [_frame("#e9dfc9", "#7a5a34", 40)]
    ink = "#4a2f1a"
    # standing figure with headdress, glyph column beside
    cx = 300
    p.append(f'<path d="M{cx-70} 96 Q {cx} 30 {cx+70} 96 L{cx+46} 96 Q {cx} 58 {cx-46} 96 Z" fill="#c9b184" stroke="{ink}" stroke-width="3"/>')
    p.append(f'<circle cx="{cx}" cy="128" r="30" fill="#e9d9b4" stroke="{ink}" stroke-width="3"/>')
    p.append(f'<path d="M{cx-44} 168 H{cx+44} L{cx+58} 330 H{cx-58} Z" fill="#dcc79c" stroke="{ink}" stroke-width="3"/>')
    for i in range(4):
        p.append(f'<line x1="{cx-50}" y1="{210+i*30}" x2="{cx+50}" y2="{210+i*30}" stroke="{ink}" stroke-width="2"/>')
    p.append(_t(cx, 372, b.owner, 14, ink, bold=True))
    p.append(_t(cx, 396, "board owner, standing", 11, ink, family="monospace"))
    # glyph blocks column: dedication facts
    facts = [b.name, b.purpose.split(",")[0], b.horizon, b.lifecycle,
             f"{len(b.members)} members", f"{len(b.kinds)} kinds"]
    for i, fact in enumerate(facts):
        x, y = 500 + (i % 2) * 128, 64 + (i // 2) * 118
        p.append(f'<rect x="{x}" y="{y}" width="116" height="104" rx="22" fill="#e9d9b4" stroke="{ink}" stroke-width="3"/>')
        p.append(f'<ellipse cx="{x+58}" cy="{y+40}" rx="30" ry="24" fill="none" stroke="{ink}" stroke-width="2.6"/>')
        p.append(f'<circle cx="{x+48}" cy="{y+36}" r="5" fill="{ink}"/>')
        words = fact.split()
        line, ly = "", y + 82
        for word in words + [""]:
            if len(line) + len(word) > 16:
                p.append(_t(x + 58, ly, line.strip(), 10.5, ink)); ly += 13; line = ""
            line += word + " "
    p.append(_cap("MAYA STELA · DEDICATION IN STONE", f"{b.name} · period: {b.horizon}"))
    return "".join(p)


def st_annals(b: Board) -> str:
    p = [_frame("#efe0bd", "#b08d4f", 14)]
    ink, red = "#2e2118", "#a33327"
    p.append(_t(50, 58, f"annals of {b.name}", 18, red, "start", bold=True))
    # year compartments: each a register cell with event + measure
    cells = [("opened", b.opened), ("purpose", b.purpose), ("members", ", ".join(b.members)),
             ("kinds", ", ".join(b.kinds)), ("grants", "; ".join(b.grants)),
             ("books", "; ".join(b.books)), ("profile", b.profile), ("scope", b.scope_note)]
    for i, (title, body) in enumerate(cells):
        col, row = i % 4, i // 4
        x, y = 36 + col * 182, 84 + row * 150
        p.append(f'<rect x="{x}" y="{y}" width="170" height="136" fill="none" stroke="{ink}" stroke-width="2.2"/>')
        p.append(_t(x + 12, y + 28, title, 12, red, "start", "monospace", bold=True))
        words, line, ly = body.split(), "", y + 56
        for word in words + [""]:
            if len(line) + len(word) > 20:
                p.append(_t(x + 12, ly, line.strip(), 11.5, ink, "start")); ly += 17; line = ""
            line += word + " "
    p.append(_cap("PALERMO STONE · YEAR COMPARTMENTS (OLD KINGDOM EGYPT)", f"horizon: {b.horizon} · pace: {b.pace}"))
    return "".join(p)


def st_terminus(b: Board) -> str:
    p = [_frame("#e6e0d2", "#8a7a5e", 14)]
    ink = "#443a2a"
    # boundary stone centre
    p.append(f'<path d="M310 70 Q390 40 470 70 V360 H310 Z" fill="#cfc4a8" stroke="{ink}" stroke-width="3.4"/>')
    lines = ["TERMINUS", b.name.upper(), "", f"owner {b.owner}",
             f"horizon", b.horizon, "", b.lifecycle]
    for i, line in enumerate(lines):
        p.append(_t(390, 128 + i * 30, line, 17 if i < 2 else 13.5, ink,
                    family="serif", bold=(i < 2)))
    # neighbouring scopes left/right
    parent = b.path[-2] if len(b.path) > 1 else "ε (root)"
    p.append(_t(150, 180, "beyond:", 12, ink, family="monospace"))
    p.append(_t(150, 208, parent, 15, ink, bold=True))
    p.append(_t(150, 234, "parent scope", 11.5, ink, family="monospace"))
    p.append(_t(630, 180, "within:", 12, ink, family="monospace"))
    for i, m in enumerate(b.members):
        p.append(_t(630, 208 + i * 26, m, 13.5, ink))
    p.append(_t(W / 2, 404, b.scope_note, 13, ink, family="monospace"))
    p.append(_cap("ROMAN TERMINUS · BOUNDARY STONE", f"profile: {b.profile}"))
    return "".join(p)


def st_codex(b: Board) -> str:
    p = [_frame("#f6efdb", "#8a6d3b", 12)]
    ink = "#3a2a18"
    # place glyph hill centre
    cx = 390
    p.append(f'<path d="M{cx-150} 250 Q {cx-90} 110 {cx} 124 Q {cx+90} 110 {cx+150} 250 Z" '
             f'fill="#cfe0b8" stroke="{ink}" stroke-width="3.4"/>')
    p.append(f'<circle cx="{cx}" cy="186" r="34" fill="#e8d9b8" stroke="{ink}" stroke-width="3"/>')
    p.append(_t(cx, 196, "⬢", 30, ink))
    p.append(_t(cx, 292, b.name, 18, ink, bold=True))
    p.append(_t(cx, 318, b.purpose, 13, ink))
    # tribute/member towns around, dotted paths in
    spots = [(130, 130), (650, 130), (130, 330), (650, 330)]
    labels = b.members + b.kinds
    for (x, y), label in zip(spots, labels):
        p.append(f'<path d="M{x} {y} Q {cx} {y} {cx} 220" fill="none" stroke="{ink}" stroke-width="2.2" stroke-dasharray="2 7" stroke-linecap="round"/>')
        p.append(f'<circle cx="{x}" cy="{y}" r="26" fill="#e8d9b8" stroke="{ink}" stroke-width="2.6"/>')
        p.append(_t(x, y + 52, label, 11.5, ink))
    p.append(_t(W / 2, 404, f"grants: {'; '.join(b.grants)}", 12.5, ink, family="monospace"))
    p.append(_cap("CODEX PLACE GLYPH · THE TOWN AND ITS TRIBUTE (MEXICA)", b.scope_note))
    return "".join(p)


def st_unicode(b: Board) -> str:
    p = [_frame("#f3ead6", "#8a6d3b", 22)]
    rows = [("⟦ board ⟧", b.name), ("purpose", b.purpose), ("horizon", b.horizon),
            ("◯ in · members", ", ".join(b.members)), ("△ may · grants", "; ".join(b.grants)),
            ("▶ to · kinds", ", ".join(b.kinds)), ("books", "; ".join(b.books)),
            ("profile", b.profile), ("scope", b.scope_note)]
    for i, (k, v) in enumerate(rows):
        y = 66 + i * 40
        p.append(_t(60, y, k, 14, "#8a6d3b", "start", "monospace"))
        p.append(_t(300, y, v, 14.5, "#3a2a18", "start"))
    p.append(_cap("BOARD IN UNICODE CLAY · RELATION GLYPHS AS SECTION MARKS", f"owner {b.owner} · {b.lifecycle}"))
    return "".join(p)


def st_monoid(b: Board) -> str:
    p = [_frame("#f4ecd9", "#9a7b4a", 16)]
    ink = "#4c3a20"
    chain = ["ε"] + list(b.path)
    for i, name in enumerate(chain):
        x = 130 + i * 240
        last = i == len(chain) - 1
        p.append(f'<rect x="{x-92}" y="150" width="184" height="110" rx="16" '
                 f'fill="{"#e9d9b4" if last else "none"}" stroke="{ink}" stroke-width="{"3.4" if last else "2.2"}"/>')
        p.append(_t(x, 196, name, 17, ink, bold=last))
        p.append(_t(x, 224, "this board" if last else ("root" if i == 0 else "ancestor"),
                    11.5, ink, family="monospace"))
        if i:
            p.append(_t(x - 120, 212, "· g →", 16, ink, family="monospace"))
    p.append(_t(W / 2, 92, "board address as monoid word", 17, ink, bold=True))
    p.append(_t(W / 2, 316, _address(b), 13.5, ink, family="monospace"))
    p.append(_t(W / 2, 352, "prefix = ancestor · child narrower than parent · address confers no authority", 12.5, ink, family="monospace"))
    p.append(_t(W / 2, 392, b.scope_note, 13, ink))
    p.append(_cap("MONOID PATH · COMPUTED ADDRESS (GEN-SPEC-2 §2.6)", f"owner {b.owner} · {b.lifecycle}"))
    return "".join(p)


def st_reader(b: Board) -> str:
    p = [_frame("#f6f2e8", "#9a8a68", 16)]
    ink = "#3f382a"
    p.append(_t(50, 58, f"Reader purpose-tree — {b.name}", 17, ink, "start", bold=True))
    rows = [("purpose", b.purpose), ("horizon / pace", f"{b.horizon} · {b.pace}"),
            ("owner boundary", b.owner), ("members (in)", ", ".join(b.members)),
            ("kinds", ", ".join(b.kinds)), ("grants (may)", "; ".join(b.grants)),
            ("books (fold)", "; ".join(b.books)), ("sector profile", b.profile),
            ("lifecycle", b.lifecycle), ("scope edge", b.scope_note)]
    for i, (k, v) in enumerate(rows):
        y = 100 + i * 32
        p.append(f'<line x1="70" y1="{y-6}" x2="70" y2="{y+14}" stroke="{ink}" stroke-width="1.6" opacity="0.5"/>')
        p.append(f'<line x1="70" y1="{y+4}" x2="92" y2="{y+4}" stroke="{ink}" stroke-width="1.6" opacity="0.5"/>')
        p.append(_t(104, y + 9, k, 12.5, "#8a6d3b", "start", "monospace"))
        p.append(_t(300, y + 9, v, 13.5, ink, "start"))
    p.append(_cap("READER LENS · DERIVED, DISPOSABLE, LABELLED (CARD 12)", "kernel never depends on this view"))
    return "".join(p)


STYLES = [
    ("tablet", "Tablet card", "compartments of nature & scope", st_tablet),
    ("kudurru", "Kudurru boundary stone", "grant + curse, Babylon", st_kudurru),
    ("ding", "Bronze ding", "grant cast in metal, Zhou", st_ding),
    ("stela", "Maya stela", "dedication in stone", st_stela),
    ("annals", "Palermo annals", "year compartments, Egypt", st_annals),
    ("terminus", "Roman terminus", "boundary stone", st_terminus),
    ("codex", "Codex place glyph", "town & tribute, Mexica", st_codex),
    ("unicode", "Unicode clay", "relation glyphs as sections", st_unicode),
    ("monoid", "Monoid path", "computed address", st_monoid),
    ("reader", "Reader purpose-tree", "derived lens, card 12", st_reader),
]

NOTES = {
    "tablet": "The board as compartments: identity, purpose/horizon, owner/lifecycle, members, kinds/grants, derived books. The interface card.",
    "kudurru": "Babylonian boundary stones recorded a land grant under divine symbols and cursed whoever moved the boundary. A board's scope edge, with teeth: widen scope without grant and the act refuses.",
    "ding": "Zhou bronze vessels cast royal grants into metal meant to outlast memory — purpose, parties and terms in an object built for permanence. The board charter as heirloom.",
    "stela": "Maya stelae dedicate a place and a reign in stone: portrait, glyph blocks, period date. A board's founding moment and horizon, made monumental.",
    "annals": "The Palermo Stone divides reigns into year compartments, each with events and measures. A board's history as register cells — nature told through what happened in it.",
    "terminus": "Roman boundary stones say whose, how far, under what law — and nothing else. The minimal board view: scope edge only, neighbours named on either side.",
    "codex": "Mexica place glyphs name a town by its hill sign, with tribute paths running in. A board as place, members and kinds as what flows to it.",
    "unicode": "STREAM in Clay relation glyphs as section marks: in for members, may for grants, to for kinds. The text-native board charter.",
    "monoid": "The board's computed address: prefix is ancestor, child narrower than parent, and the address itself confers no authority — placement is not permission.",
    "reader": "The Reader purpose-tree lens: every fact derived and labelled, disposable without loss. The kernel never depends on this view; it exists so a human can see the board whole.",
}


def build_boards_page() -> str:
    data = {
        "styles": [[sid, name, sub] for sid, name, sub, _ in STYLES],
        "notes": NOTES,
        "boards": [{
            "label": b.name,
            "sub": f"{b.purpose} · {b.lifecycle}",
            "views": {sid: f'<svg viewBox="0 0 {W} {H}" width="100%">{fn(b)}</svg>'
                      for sid, _, _, fn in STYLES},
        } for b in BOARDS],
    }
    blob = json.dumps(data, ensure_ascii=False)
    return f'''<style>
*{{box-sizing:border-box}}.w{{font-family:inherit;color:var(--hatch-widget-text);padding:6px}}
.eyebrow{{font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:var(--hatch-widget-muted);font-weight:700}}
h2{{margin:4px 0 2px;font-size:20px}}.sub{{color:var(--hatch-widget-muted);font-size:13px;line-height:1.5;margin-bottom:10px}}
.row{{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:8px}}
button{{font:inherit;font-size:12px;padding:6px 10px;border-radius:999px;border:1px solid var(--hatch-widget-border);
background:var(--hatch-widget-surface);color:var(--hatch-widget-text);cursor:pointer}}
button.on{{background:var(--hatch-widget-accent);color:var(--hatch-widget-on-accent);border-color:var(--hatch-widget-accent);font-weight:700}}
.lbl{{font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:var(--hatch-widget-muted);font-weight:700;margin:10px 0 5px}}
.panel{{border:1px solid var(--hatch-widget-border);border-radius:16px;padding:12px;background:var(--hatch-widget-surface)}}
.frame{{border-radius:12px;overflow:hidden}}
.status{{font-size:11px;letter-spacing:.1em;text-transform:uppercase;color:var(--hatch-widget-muted);margin-bottom:8px}}
.note{{font-size:13px;line-height:1.6;margin-top:10px}}
</style>
<div class="w">
<div class="eyebrow">Stream boards · nature and scope</div>
<h2>What kind of place is this board?</h2>
<div class="sub">A board is not an act — it is purpose, horizon, authority boundary, members, kinds, grants, books and a scope edge. Three example boards, ten ways of detailing what each one is and where it ends.</div>
<div class="lbl">Board</div><div class="row" id="boards"></div>
<div class="lbl">View</div><div class="row" id="styles"></div>
<div class="panel"><div class="status" id="status"></div>
<div class="frame" id="body"></div><div class="note" id="note"></div></div>
</div>
<script>
const DATA = {blob};
let state = {{board: 0, style: "tablet"}};
try {{ const s = window.hatchWidget && window.hatchWidget.getState(state); if (s) state = s; }} catch(e) {{}}
function save() {{ try {{ window.hatchWidget.setState(state); }} catch(e) {{}} }}
function render() {{
  const boards = document.getElementById("boards"), styles = document.getElementById("styles");
  boards.innerHTML = ""; styles.innerHTML = "";
  DATA.boards.forEach((b, i) => {{
    const btn = document.createElement("button");
    btn.textContent = b.label; btn.className = i === state.board ? "on" : ""; btn.title = b.sub;
    btn.onclick = () => {{ state.board = i; save(); render(); }};
    boards.appendChild(btn);
  }});
  DATA.styles.forEach(([id, name]) => {{
    const btn = document.createElement("button");
    btn.textContent = name; btn.className = id === state.style ? "on" : "";
    btn.onclick = () => {{ state.style = id; save(); render(); }};
    styles.appendChild(btn);
  }});
  const board = DATA.boards[state.board];
  const style = DATA.styles.find(s => s[0] === state.style);
  document.getElementById("status").textContent =
    board.label + " — " + board.sub + "  ·  " + style[1] + " (" + style[2] + ")";
  document.getElementById("body").innerHTML = board.views[state.style];
  document.getElementById("note").textContent = DATA.notes[state.style];
}}
document.addEventListener("hatch-widget-state", e => {{
  if (e.detail && e.detail.state) {{ state = e.detail.state; render(); }}
}});
render();
</script>'''


if __name__ == "__main__":
    out = pathlib.Path(__file__).with_name("boards.html")
    out.write_text(build_boards_page())
    print(out, out.stat().st_size, "bytes")
