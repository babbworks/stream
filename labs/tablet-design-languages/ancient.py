#!/usr/bin/env python3
"""Alternate tablet views in ancient visual languages, each grounded in a
real historical record-keeping form. Same act, same compartment idea,
different material culture. These are inspired renderings, not replicas:
what each form historically carried, and what we map onto it, is stated.

Styles:
  unicode   STREAM in Clay glyphs set as type in compartments (our own)
  linearb   Linear B accounting tablet (Pylos/Knossos palace records)
  egyptian  Hieratic ostracon, red/black ink (Deir el-Medina workmen's records)
  maya      Maya codex glyph blocks + bar-and-dot numerals (Dresden Codex)
  oracle    Chinese oracle bone (Anyang, Shang dynasty)
  quipu     Inca quipu knotted cords (decimal knot positions)
  tally     Split tally stick (medieval exchequer stock and foil)
  wax       Roman wax tablet, stilus in dark wax (Pompeii / Vindolanda kin)
  mendoza   Mexica pictorial tribute list (Codex Mendoza)
Run: python3 ancient.py -> ancient.html (switchable demo)
"""
from __future__ import annotations

import hashlib
import html
import json
import pathlib
import random

from tablet import EXAMPLES, Act, render

W, H = 780, 460


def _rng(act: Act, salt: str) -> random.Random:
    seed = hashlib.sha256(f"{act.verb}{act.c}{act.m}{salt}".encode()).hexdigest()
    return random.Random(int(seed[:12], 16))


def _frame(bg, border, rx=26):
    return (f'<rect x="6" y="6" width="{W-12}" height="{H-12}" rx="{rx}" '
            f'fill="{bg}" stroke="{border}" stroke-width="3"/>')


def _text(x, y, s, size=15, fill="#3a2a18", anchor="middle", family="serif",
          weight="normal", spacing=None):
    sp = f' letter-spacing="{spacing}"' if spacing else ""
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" '
            f'text-anchor="{anchor}" font-family="{family}" font-weight="{weight}"{sp}>'
            f'{html.escape(s)}</text>')


def _caption(act, left, right, fill="#6b5636"):
    return (_text(26, H - 18, left, 12, fill, "start", "monospace")
            + _text(W - 26, H - 18, right, 12, fill, "end", "monospace"))


# ------------------------------------------------------------------ styles ---

def st_unicode(act: Act) -> str:
    import views
    uc = views.unicode_clay(act)
    parts = [_frame("#f3ead6", "#8a6d3b")]
    # compartments like the tablet, but set in type
    boxes = [(26, 26, 170, 330), (212, 26, 356, 120), (212, 162, 170, 194),
             (398, 162, 170, 194), (584, 26, 170, 170), (584, 212, 170, 144)]
    for x, y, w, h in boxes:
        parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" '
                     f'fill="none" stroke="#8a6d3b" stroke-width="2" stroke-dasharray="1 0" opacity="0.75"/>')
    parts.append(_text(111, 90, "s", 13, "#8a6d3b", family="monospace"))
    parts.append(_text(111, 190, "⬢", 54))
    parts.append(_text(111, 240, act.s_name, 14))
    parts.append(_text(390, 76, uc["enclosure"], 34))
    parts.append(_text(390, 116, uc["coordinate_line"], 16, family="monospace"))
    parts.append(_text(297, 220, "▶", 44))
    parts.append(_text(297, 270, act.k_name, 14))
    parts.append(_text(297, 300, f"unit {act.unit}", 12, "#8a6d3b", family="monospace"))
    parts.append(_text(483, 240, str(act.m), 56, weight="bold"))
    parts.append(_text(483, 285, act.unit, 15, family="monospace"))
    parts.append(_text(669, 90, "o", 13, "#8a6d3b", family="monospace"))
    parts.append(_text(669, 140, "⬡", 48))
    parts.append(_text(669, 180, act.o_name, 13))
    parts.append(_text(669, 262, "△", 36))
    parts.append(_text(669, 305, f"grant {act.grant_name or '—'}", 13, family="monospace"))
    parts.append(_caption(act, "STREAM IN CLAY · UNICODE PRIMITIVES", f"{act.verb} c{act.c} · {act.phase} · {act.stratum}"))
    return "".join(parts)


def st_linearb(act: Act) -> str:
    rng = _rng(act, "linearb")
    parts = [_frame("#e8d9b8", "#9a7b4a", 18)]
    ink = "#5a4126"
    # ruled rows, ideogram + numeral strokes, like palace inventory tablets
    rows = [(act.s_name, "𐂀", act.s_id % 90 + 10),
            (act.k_name, "𐂖", act.m),
            (act.o_name, "𐂀", act.o_id % 90 + 10),
            (f"grant {act.grant_name or '—'}", "𐂪", act.grant_id)]
    for i, (label, ideo, num) in enumerate(rows):
        y = 92 + i * 78
        parts.append(f'<line x1="40" y1="{y+34}" x2="{W-40}" y2="{y+34}" stroke="{ink}" stroke-width="1.6" opacity="0.55"/>')
        parts.append(_text(70, y, ideo, 40, ink, "start"))
        # syllabic-looking sign cluster (drawn strokes, not real words)
        x = 150
        for _ in range(4):
            for _ in range(3):
                x1, y1 = x + rng.uniform(0, 22), y - rng.uniform(0, 26)
                parts.append(f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x1+rng.uniform(-12,16):.0f}" '
                             f'y2="{y1+rng.uniform(-4,14):.0f}" stroke="{ink}" stroke-width="2.4" stroke-linecap="round"/>')
            x += 44
        parts.append(_text(360, y, label, 15, ink, "start"))
        # numeral strokes: tens as horizontal bars, units vertical
        nx = 600
        for t in range(num // 10):
            parts.append(f'<line x1="{nx}" y1="{y-24+t*9}" x2="{nx+34}" y2="{y-24+t*9}" stroke="{ink}" stroke-width="3"/>')
        for u in range(num % 10):
            parts.append(f'<line x1="{nx+48+u*11}" y1="{y-26}" x2="{nx+48+u*11}" y2="{y}" stroke="{ink}" stroke-width="3"/>')
    parts.append(_caption(act, "LINEAR B · PALACE INVENTORY TABLET (PYLOS)", f"{act.verb} c{act.c} · ideogram + numeral strokes"))
    return "".join(parts)


def st_egyptian(act: Act) -> str:
    rng = _rng(act, "egypt")
    parts = [_frame("#efe0bd", "#b08d4f", 60)]
    black, red = "#2e2118", "#a33327"
    # cartouche for the destination identity
    parts.append(f'<rect x="520" y="60" width="200" height="86" rx="43" fill="none" stroke="{black}" stroke-width="3"/>')
    parts.append(f'<line x1="520" y1="146" x2="720" y2="146" stroke="{black}" stroke-width="5"/>')
    parts.append(_text(620, 118, "𓂀 𓆣 𓇋", 40, black))
    parts.append(_text(620, 178, act.o_name, 14, black))
    # hieratic-style cursive rows: flowing strokes, red for headings/numbers
    for r in range(5):
        y = 96 + r * 58
        x = 60
        colour = red if r in (0, 3) else black
        while x < 470:
            wlen = rng.uniform(18, 46)
            parts.append(f'<path d="M{x:.0f} {y} q {wlen/2:.0f} {rng.uniform(-16,10):.0f} {wlen:.0f} 0" '
                         f'fill="none" stroke="{colour}" stroke-width="2.6" stroke-linecap="round"/>')
            x += wlen + rng.uniform(6, 18)
    parts.append(_text(60, 66, f"{act.verb} · {act.s_name}", 17, red, "start", weight="bold"))
    parts.append(_text(60, 372, f"{act.m} {act.unit} {act.k_name}", 19, red, "start", weight="bold"))
    # tally strokes for quantity
    for i in range(min(act.m, 40)):
        x = 330 + (i % 20) * 13
        y = 352 + (i // 20) * 26
        parts.append(f'<line x1="{x}" y1="{y-16}" x2="{x-4}" y2="{y}" stroke="{black}" stroke-width="2.6"/>')
    parts.append(_caption(act, "HIERATIC OSTRACON · RED/BLACK INK (DEIR EL-MEDINA)", "cartouche = identity · red = heading & quantity"))
    return "".join(parts)


def _maya_number(x, y, n, ink, scale=1.0):
    """Bar-and-dot vigesimal: dot=1, bar=5, stacked places of 20."""
    parts, places = [], []
    if n == 0:
        places = [0]
    while n:
        places.append(n % 20)
        n //= 20
    for i, p in enumerate(reversed(places)):
        py = y + i * 64 * scale
        if p == 0:  # shell zero
            parts.append(f'<ellipse cx="{x}" cy="{py}" rx="{26*scale}" ry="{15*scale}" fill="none" stroke="{ink}" stroke-width="3"/>')
            continue
        dots, bars = p % 5, p // 5
        for d in range(dots):
            parts.append(f'<circle cx="{x+(d-(dots-1)/2)*22*scale}" cy="{py-16*scale}" r="{7*scale}" fill="{ink}"/>')
        for b in range(bars):
            parts.append(f'<rect x="{x-34*scale}" y="{py-2*scale+b*13*scale}" width="{68*scale}" height="{8*scale}" rx="4" fill="{ink}"/>')
    return "".join(parts)


def st_maya(act: Act) -> str:
    rng = _rng(act, "maya")
    parts = [_frame("#f2e7cf", "#7a5a34", 12)]
    ink = "#4a2f1a"
    # paired glyph-block columns, codex style
    labels = [act.verb, act.s_name, act.o_name, act.k_name,
              f"grant {act.grant_name or '—'}", act.phase]
    for i, label in enumerate(labels):
        col, row = i % 2, i // 2
        x, y = 70 + col * 200, 56 + row * 122
        parts.append(f'<rect x="{x}" y="{y}" width="168" height="104" rx="26" fill="#e9d9b4" stroke="{ink}" stroke-width="3"/>')
        # glyph-block interior: head-like oval + affixes
        parts.append(f'<ellipse cx="{x+84}" cy="{y+46}" rx="40" ry="32" fill="none" stroke="{ink}" stroke-width="3"/>')
        parts.append(f'<circle cx="{x+70}" cy="{y+40}" r="6" fill="{ink}"/>')
        parts.append(f'<path d="M{x+58} {y+62} q 26 12 52 0" fill="none" stroke="{ink}" stroke-width="3"/>')
        for a in range(3):
            parts.append(f'<circle cx="{x+24+a*18}" cy="{y+20}" r="6" fill="none" stroke="{ink}" stroke-width="2.4"/>')
        parts.append(_text(x + 84, y + 96, label, 13, ink))
    # quantity in bar-and-dot, right column
    parts.append(_text(620, 84, "quantity", 13, ink, family="monospace"))
    parts.append(_maya_number(620, 150, act.m, ink, 1.15))
    parts.append(_text(620, 300, f"{act.m} {act.unit}", 17, ink, weight="bold"))
    parts.append(_text(620, 336, "bar = 5 · dot = 1 · base 20", 12, ink, family="monospace"))
    parts.append(_caption(act, "MAYA CODEX · GLYPH BLOCKS + BAR-AND-DOT (DRESDEN)", f"{act.verb} c{act.c} · shell = typed zero"))
    return "".join(parts)


def st_oracle(act: Act) -> str:
    rng = _rng(act, "oracle")
    parts = []
    # scapula-like bone silhouette
    parts.append(f'<path d="M120 30 Q60 200 110 420 Q300 450 470 430 Q700 440 690 300 '
                 f'Q700 120 560 50 Q330 10 120 30 Z" fill="#e9dfc9" stroke="#8a7648" stroke-width="3"/>')
    ink = "#4c3a20"
    # heat cracks: T and Y shapes where the bone was burned
    for cx, cy in [(240, 150), (430, 210), (300, 330), (540, 120)]:
        parts.append(f'<path d="M{cx-34} {cy} H{cx+34} M{cx} {cy} V{cy+44}" stroke="#7a5a30" '
                     f'stroke-width="2.4" fill="none" opacity="0.8"/>')
        parts.append(f'<circle cx="{cx}" cy="{cy}" r="26" fill="none" stroke="#a98a52" stroke-width="1.6" opacity="0.6"/>')
    # carved character columns (stroke clusters, vertical)
    labels = [act.verb, act.s_name, act.o_name, act.k_name, str(act.m)]
    for i, label in enumerate(labels):
        x = 640 - i * 108
        for r in range(4):
            y = 84 + r * 66
            for _ in range(4):
                x1, y1 = x + rng.uniform(-16, 16), y + rng.uniform(-20, 20)
                parts.append(f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x1+rng.uniform(-22,22):.0f}" '
                             f'y2="{y1+rng.uniform(-18,18):.0f}" stroke="{ink}" stroke-width="2.6" stroke-linecap="round"/>')
        parts.append(_text(x, 396, label, 12, ink))
    parts.append(_caption(act, "ORACLE BONE · CARVED CHARACTERS + HEAT CRACKS (ANYANG)", "question, crack, and verdict on one bone"))
    return "".join(parts)


def st_quipu(act: Act) -> str:
    rng = _rng(act, "quipu")
    parts = [_frame("#f4ecd9", "#9a7b4a", 16)]
    # main cord
    parts.append(f'<path d="M50 84 Q {W//2} 60 {W-50} 84" fill="none" stroke="#6e4f28" stroke-width="7" stroke-linecap="round"/>')
    cords = [(act.s_name, act.s_id, "#8a4b2a"), (act.k_name, act.m, "#31556e"),
             (act.o_name, act.o_id, "#5e6e31"), (f"grant {act.grant_name or '—'}", act.grant_id, "#7a3a4a")]
    for i, (label, value, colour) in enumerate(cords):
        x = 140 + i * 170
        parts.append(f'<path d="M{x} 78 Q {x+rng.uniform(-8,8):.0f} 240 {x} 372" fill="none" stroke="{colour}" stroke-width="5"/>')
        # decimal knot positions: hundreds, tens, units down the cord
        digits = [value // 100 % 10, value // 10 % 10, value % 10]
        for pos, d in enumerate(digits):
            y = 150 + pos * 84
            if d == 0:
                parts.append(_text(x + 26, y, "·", 20, colour))
                continue
            for k in range(d):
                ky = y - 26 + k * (52 / max(d, 1))
                parts.append(f'<ellipse cx="{x}" cy="{ky:.0f}" rx="15" ry="8" fill="{colour}"/>')
        parts.append(_text(x, 404, label, 13, "#4c3a20"))
        parts.append(_text(x, 58, str(value), 15, colour, weight="bold", family="monospace"))
    parts.append(_caption(act, "QUIPU · KNOTTED CORDS, DECIMAL POSITIONS (INCA)", "colour = kind · knots = quantity · absence = zero"))
    return "".join(parts)


def st_tally(act: Act) -> str:
    parts = [_frame("#e6d3ac", "#8a6d3b", 10)]
    wood, ink = "#d9bd8a", "#4c3a20"
    # split stick: stock (kept) above, foil (given) below, notches cross both
    for y, h, label in [(110, 96, "STOCK — kept by the workshop"),
                        (240, 96, "FOIL — given to the cell")]:
        parts.append(f'<rect x="60" y="{y}" width="{W-120}" height="{h}" rx="8" fill="{wood}" stroke="#8a6d3b" stroke-width="2.5"/>')
        for g in range(4):
            gy = y + 16 + g * 22
            parts.append(f'<path d="M70 {gy} Q {W//2} {gy+6} {W-70} {gy}" fill="none" stroke="#b08d4f" stroke-width="1.4" opacity="0.7"/>')
        parts.append(_text(76, y + 30, label, 12, ink, "start", "monospace"))
    # notches cut across the split: widths by denomination, count = measure
    x = 120
    remaining = act.m
    denoms = [(20, 16), (10, 12), (5, 9), (1, 5)]
    for value, width in denoms:
        while remaining >= value:
            parts.append(f'<path d="M{x} 104 L{x+width} 104 L{x+width//2} 342 Z" fill="#5a4126" opacity="0.88"/>')
            x += width + 26
            remaining -= value
    parts.append(_text(W // 2, 392, f"{act.m} {act.unit} {act.k_name} · {act.s_name} → {act.o_name} · grant {act.grant_name or '—'}", 15, ink))
    parts.append(_caption(act, "SPLIT TALLY · STOCK & FOIL (MEDIEVAL EXCHEQUER)", "the two halves must match — receipt by fit"))
    return "".join(parts)


def _roman(n: int) -> str:
    table = [(1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"),
             (90, "XC"), (50, "L"), (40, "XL"), (10, "X"), (9, "IX"),
             (5, "V"), (4, "IV"), (1, "I")]
    out = ""
    for v, s in table:
        while n >= v:
            out += s
            n -= v
    return out or "—"


def st_wax(act: Act) -> str:
    rng = _rng(act, "wax")
    parts = [_frame("#7a5a34", "#4c3a20", 14)]
    parts.append(f'<rect x="44" y="44" width="{W-88}" height="{H-128}" rx="10" fill="#2e2118"/>')
    scratch = "#d9c9a8"
    lines = [f"{act.verb}  c{act.c}  ·  {act.phase}  ·  {act.stratum}",
             f"s  {act.s_name}",
             f"o  {act.o_name}",
             f"k  {act.k_name}  ({act.unit})",
             f"m  {_roman(act.m)}   =   {act.m}",
             f"grant  {act.grant_name or '—'}"]
    for i, line in enumerate(lines):
        parts.append(_text(84, 116 + i * 46, line, 21, scratch, "start", "monospace"))
        # stilus guide scratches
        parts.append(f'<line x1="76" y1="{126+i*46}" x2="{W-76}" y2="{124+i*46}" stroke="#4a3826" stroke-width="1.4"/>')
    # seal pressed in the corner
    parts.append(f'<circle cx="{W-120}" cy="{H-120}" r="42" fill="#6e2f26" stroke="#4c1f18" stroke-width="3"/>')
    parts.append(_text(W - 120, H - 112, "△", 34, "#e8d9b8"))
    parts.append(_caption(act, "WAX TABLET · STILUS IN DARK WAX (POMPEII / VINDOLANDA)", "erasable surface, sealed corner", "#d9c9a8"))
    return "".join(parts)


def st_mendoza(act: Act) -> str:
    parts = [_frame("#f6efdb", "#8a6d3b", 12)]
    ink = "#3a2a18"
    # place glyphs: hill with name, tribute goods pictured, dots for count
    for x, name in [(150, act.s_name), (620, act.o_name)]:
        parts.append(f'<path d="M{x-70} 150 Q {x-40} 84 {x} 92 Q {x+40} 84 {x+70} 150 Z" '
                     f'fill="#cfe0b8" stroke="{ink}" stroke-width="3"/>')
        parts.append(f'<circle cx="{x}" cy="118" r="16" fill="#e8d9b8" stroke="{ink}" stroke-width="2.6"/>')
        parts.append(_text(x, 182, name, 14, ink))
    parts.append(f'<path d="M240 128 Q 390 92 530 128" fill="none" stroke="{ink}" stroke-width="2.6" stroke-dasharray="2 7" stroke-linecap="round"/>')
    parts.append(_text(390, 96, act.verb, 16, ink, weight="bold"))
    # goods pictured: steel bars in a bundle
    for i in range(6):
        x = 250 + i * 46
        parts.append(f'<rect x="{x}" y="230" width="30" height="104" rx="5" fill="#9fb4c0" stroke="{ink}" stroke-width="2.6"/>')
        parts.append(f'<line x1="{x+8}" y1="238" x2="{x+8}" y2="326" stroke="#5e7482" stroke-width="3"/>')
    parts.append(f'<rect x="238" y="272" width="300" height="16" fill="#a33327"/>')
    parts.append(_text(390, 366, act.k_name, 15, ink))
    # dot count for quantity, vigesimal grouping by 20s flagged
    for i in range(min(act.m, 60)):
        x = 120 + (i % 20) * 28
        y = 392 + (i // 20) * 0  # single row of dots under goods
        parts.append(f'<circle cx="{x}" cy="{y}" r="7" fill="{ink}"/>')
    parts.append(_text(390, 428, f"{act.m} {act.unit} · dots count the goods · grant {act.grant_name or '—'}", 13, ink, family="monospace"))
    return "".join(parts)


def _figure(x, y, ink, flip=1, raise_arm=True):
    """Stylised standing figure in seal-impression style."""
    arm = f'M{x} {y+34} L{x+26*flip} {y+18}' if raise_arm else f'M{x} {y+34} L{x+22*flip} {y+52}'
    return (f'<circle cx="{x}" cy="{y}" r="11" fill="none" stroke="{ink}" stroke-width="3"/>'
            f'<path d="M{x} {y+11} V{y+58} M{x} {y+58} L{x-14} {y+96} M{x} {y+58} L{x+16} {y+96} '
            f'{arm} M{x} {y+34} L{x-20*flip} {y+50}" fill="none" stroke="{ink}" '
            f'stroke-width="3.4" stroke-linecap="round"/>'
            f'<path d="M{x-13} {y+44} H{x+13} M{x-13} {y+54} H{x+13}" stroke="{ink}" stroke-width="2.2"/>')


def st_cylinder(act: Act) -> str:
    rng = _rng(act, "cylinder")
    parts = [_frame("#e9dcc0", "#8a6d3b", 14)]
    ink = "#5a4126"
    # the seal itself, left: drilled stone cylinder
    parts.append(f'<rect x="52" y="120" width="74" height="190" rx="34" fill="#7a8a99" stroke="#46545f" stroke-width="3"/>')
    parts.append(f'<ellipse cx="89" cy="122" rx="34" ry="12" fill="#93a5b3" stroke="#46545f" stroke-width="2.6"/>')
    parts.append(f'<circle cx="89" cy="122" r="7" fill="#2e2118"/>')
    for i in range(5):
        parts.append(f'<path d="M58 {160+i*32} q 31 {10 if i%2 else -8} 62 0" fill="none" stroke="#46545f" stroke-width="2.4"/>')
    parts.append(_text(89, 344, "the seal", 12, ink, family="monospace"))
    parts.append(_text(89, 364, "drilled stone", 11, ink, family="monospace"))
    # rolled impression band, repeating scene = the roll never ends
    parts.append(f'<rect x="168" y="96" width="{W-204}" height="238" fill="#f0e4c8" stroke="{ink}" stroke-width="2.4"/>')
    parts.append(f'<line x1="168" y1="118" x2="{W-36}" y2="118" stroke="{ink}" stroke-width="2"/>')
    parts.append(f'<line x1="168" y1="312" x2="{W-36}" y2="312" stroke="{ink}" stroke-width="2"/>')
    for rep in range(2):
        x0 = 196 + rep * 300
        if x0 > W - 180:
            break
        parts.append(_figure(x0 + 30, 168, ink, flip=1))          # giver
        parts.append(_figure(x0 + 196, 168, ink, flip=-1))        # receiver
        # steel bars carried between them
        for b in range(3):
            parts.append(f'<rect x="{x0+86+b*16}" y="196" width="11" height="66" rx="3" '
                         f'fill="#9fb4c0" stroke="{ink}" stroke-width="2"/>')
        # standard / tree of life between figures
        parts.append(f'<path d="M{x0+140} 268 V176 M{x0+140} 200 l-20-16 M{x0+140} 200 l20-16 '
                     f'M{x0+140} 226 l-22-14 M{x0+140} 226 l22-14" stroke="{ink}" stroke-width="2.8" fill="none"/>')
        parts.append(f'<circle cx="{x0+140}" cy="160" r="10" fill="none" stroke="{ink}" stroke-width="2.6"/>')
        # inscription column: wedge clusters
        for r in range(6):
            for c in range(2):
                wx, wy = x0 + 238 + c * 26, 150 + r * 26
                parts.append(f'<path d="M{wx} {wy} l14 5 l-14 5 Z" fill="{ink}"/>')
        parts.append(_text(x0 + 30, 296, act.s_name, 11, ink))
        parts.append(_text(x0 + 196, 296, act.o_name, 11, ink))
    parts.append(_text(456, 74, f"rolled impression — {act.verb} c{act.c} · {act.m} {act.unit} {act.k_name}", 15, ink, weight="bold"))
    parts.append(_text(456, 368, f"seal of the grant-holder · grant {act.grant_name or '—'} · scene repeats as the cylinder rolls", 13, ink, family="monospace"))
    parts.append(_caption(act, "CYLINDER SEAL · ROLLED FRIEZE (MESOPOTAMIA, c. 3300 BC–)", "identity + authority in one rolling signature"))
    return "".join(parts)


def _indus_sign(x, y, kind, ink):
    """Geometric sign in Indus style. Invented in-style; the script is
    undeciphered and no reading is claimed."""
    s = 13
    shapes = [
        f'<rect x="{x-s}" y="{y-s}" width="{2*s}" height="{2*s}" fill="none" stroke="{ink}" stroke-width="2.6"/>'
        f'<line x1="{x-s}" y1="{y}" x2="{x+s}" y2="{y}" stroke="{ink}" stroke-width="2.4"/>',
        f'<circle cx="{x}" cy="{y}" r="{s}" fill="none" stroke="{ink}" stroke-width="2.6"/>'
        f'<circle cx="{x}" cy="{y}" r="3.4" fill="{ink}"/>',
        f'<path d="M{x-s} {y+s} V{y-s} M{x} {y+s} V{y-s} M{x+s} {y+s} V{y-s}" stroke="{ink}" stroke-width="2.6" fill="none"/>',
        f'<path d="M{x-s} {y+s} L{x} {y-s} L{x+s} {y+s} Z" fill="none" stroke="{ink}" stroke-width="2.6"/>',
        f'<path d="M{x-s} {y} h{2*s} M{x} {y-s} v{2*s}" stroke="{ink}" stroke-width="2.6"/>',
        f'<path d="M{x-s} {y+s} q {s} {-2*s} {2*s} 0" fill="none" stroke="{ink}" stroke-width="2.6"/>'
        f'<line x1="{x-s}" y1="{y+s}" x2="{x+s}" y2="{y+s}" stroke="{ink}" stroke-width="2.4"/>',
    ]
    return shapes[kind % len(shapes)]


def st_indus(act: Act) -> str:
    rng = _rng(act, "indus")
    parts = [_frame("#efe6d2", "#9a8a68", 14)]
    ink = "#4c4436"
    # square steatite seal, left, with boss hint at edge
    sx, sy, size = 92, 66, 320
    parts.append(f'<rect x="{sx+14}" y="{sy+14}" width="{size}" height="{size}" rx="18" fill="#cbbfa4"/>')
    parts.append(f'<rect x="{sx}" y="{sy}" width="{size}" height="{size}" rx="18" fill="#e7dcc2" stroke="{ink}" stroke-width="3"/>')
    # sign row across the top — count echoes the measure's tens/units, proposed mapping
    signs = 7
    for i in range(signs):
        parts.append(_indus_sign(sx + 44 + i * 40, sy + 42, rng.randrange(6), ink))
    parts.append(f'<line x1="{sx+18}" y1="{sy+74}" x2="{sx+size-18}" y2="{sy+74}" stroke="{ink}" stroke-width="2"/>')
    # unicorn-like animal in profile, single horn, facing the standard
    ax, ay = sx + 150, sy + 210
    parts.append(
        f'<path d="M{ax-96} {ay-52} Q {ax-40} {ay-84} {ax+34} {ay-76} L{ax+92} {ay-96} '
        f'L{ax+118} {ay-64} L{ax+88} {ay-44} Q {ax+96} {ay+6} {ax+78} {ay+34} '
        f'L{ax+70} {ay+96} L{ax+50} {ay+96} L{ax+44} {ay+40} L{ax-58} {ay+40} '
        f'L{ax-64} {ay+96} L{ax-84} {ay+96} L{ax-88} {ay+28} Q {ax-104} {ay-16} {ax-96} {ay-52} Z" '
        f'fill="none" stroke="{ink}" stroke-width="3.2"/>')
    # single horn + ear + eye
    parts.append(f'<path d="M{ax+104} {ay-92} Q {ax+128} {ay-140} {ax+112} {ay-168}" fill="none" stroke="{ink}" stroke-width="3.4"/>')
    parts.append(f'<circle cx="{ax+92}" cy="{ay-72}" r="5" fill="{ink}"/>')
    # collar bands + tail
    for i in range(3):
        parts.append(f'<path d="M{ax+52+i*14} {ay-66} Q {ax+62+i*14} {ay-20} {ax+56+i*14} {ay+30}" fill="none" stroke="{ink}" stroke-width="2.4"/>')
    parts.append(f'<path d="M{ax-98} {ay-44} Q {ax-126} {ay+20} {ax-112} {ay+84}" fill="none" stroke="{ink}" stroke-width="3"/>')
    # manger / standard before the animal
    mx = sx + size - 52
    parts.append(f'<path d="M{mx-22} {ay+96} V{ay-30} M{mx+22} {ay+96} V{ay-30} '
                 f'M{mx-30} {ay-30} H{mx+30} M{mx-30} {ay-52} H{mx+30}" stroke="{ink}" stroke-width="3" fill="none"/>')
    parts.append(f'<circle cx="{mx}" cy="{ay-74}" r="15" fill="none" stroke="{ink}" stroke-width="2.8"/>')
    # right column: what we can and cannot say
    tx = 486
    lines = [(f"{act.verb} c{act.c}", 19, True),
             (f"{act.s_name} →", 15, False),
             (f"{act.o_name}", 15, False),
             (f"{act.m} {act.unit} {act.k_name}", 15, False),
             (f"grant {act.grant_name or '—'}", 14, False),
             ("", 12, False),
             ("sign row: 7 signs,", 12, False),
             ("invented in-style.", 12, False),
             ("the script is", 12, False),
             ("undeciphered —", 12, False),
             ("no reading claimed.", 12, False)]
    for i, (line, size_f, bold) in enumerate(lines):
        parts.append(_text(tx, 116 + i * 27, line, size_f, ink, "start",
                           weight="bold" if bold else "normal",
                           family="monospace" if size_f <= 12 else "serif"))
    parts.append(_caption(act, "INDUS SEAL · STEATITE, UNICORN + SIGN ROW (MOHENJO-DARO, c. 2500 BC)", "identity token; script undeciphered"))
    return "".join(parts)


STYLES = [
    ("tablet", "Clay tablet (ours)", "proto-cuneiform compartments, 2026-12-19",
     lambda act: render(act, "clay").replace('width="780"', 'width="100%"').replace('height="460"', "")),
    ("unicode", "Unicode clay", "STREAM in Clay glyphs set as type",
     lambda act: f'<svg viewBox="0 0 {W} {H}" width="100%">{st_unicode(act)}</svg>'),
    ("linearb", "Linear B tablet", "palace inventory, Pylos c. 1200 BC",
     lambda act: f'<svg viewBox="0 0 {W} {H}" width="100%">{st_linearb(act)}</svg>'),
    ("egyptian", "Egyptian ostracon", "hieratic red/black ink, Deir el-Medina",
     lambda act: f'<svg viewBox="0 0 {W} {H}" width="100%">{st_egyptian(act)}</svg>'),
    ("maya", "Maya codex", "glyph blocks + bar-and-dot, Dresden Codex",
     lambda act: f'<svg viewBox="0 0 {W} {H}" width="100%">{st_maya(act)}</svg>'),
    ("oracle", "Oracle bone", "carved characters + heat cracks, Anyang",
     lambda act: f'<svg viewBox="0 0 {W} {H}" width="100%">{st_oracle(act)}</svg>'),
    ("quipu", "Quipu", "knotted cords, Inca decimal positions",
     lambda act: f'<svg viewBox="0 0 {W} {H}" width="100%">{st_quipu(act)}</svg>'),
    ("tally", "Split tally", "stock & foil, medieval exchequer",
     lambda act: f'<svg viewBox="0 0 {W} {H}" width="100%">{st_tally(act)}</svg>'),
    ("wax", "Roman wax tablet", "stilus in dark wax, Pompeii",
     lambda act: f'<svg viewBox="0 0 {W} {H}" width="100%">{st_wax(act)}</svg>'),
    ("mendoza", "Codex Mendoza tribute", "pictorial goods + dot count, Mexica",
     lambda act: f'<svg viewBox="0 0 {W} {H}" width="100%">{st_mendoza(act)}</svg>'),
    ("cylinder", "Cylinder seal", "rolled frieze, Mesopotamia c. 3300 BC",
     lambda act: f'<svg viewBox="0 0 {W} {H}" width="100%">{st_cylinder(act)}</svg>'),
    ("indus", "Indus seal", "steatite unicorn seal, Mohenjo-daro c. 2500 BC",
     lambda act: f'<svg viewBox="0 0 {W} {H}" width="100%">{st_indus(act)}</svg>'),
]

NOTES = {
    "tablet": "Our hybrid's clay face: compartments carry fields, tokens count quantity, leaf signs carry identity.",
    "unicode": "STREAM in Clay set as type inside the same compartments — the text-native tablet. Font coverage is the known risk.",
    "linearb": "Real palace accounting: ideogram for the commodity, numeral strokes for quantity, ruled rows, totals. The closest ancient cousin to a log line. Sign clusters here are drawn strokes, not real Linear B words.",
    "egyptian": "Workmen's ostraca at Deir el-Medina recorded rations and absences in red and black ink — red for headings and quantities. Cartouche frames identity the way our leaf sign does.",
    "maya": "Glyph blocks in paired columns; quantity in bar-and-dot vigesimal with a shell for zero — a typed zero, three thousand years early. 24 = one dot in the twenties place over four dots in the units place.",
    "oracle": "Shang diviners carved the question, burned the bone, and carved the verdict beside the crack — question, evidence and outcome on one object, like our NOTE → act → receipt chain.",
    "quipu": "No surface at all: colour carries kind, knot clusters at decimal positions carry quantity, an empty position is zero. The tablet dissolved into cords — and it still folds.",
    "tally": "Notches cut across a split stick; stock and foil must fit notch-for-notch. A receipt whose verification is physical fit — the ancestor of the hash-chained pair.",
    "wax": "Erasable wax in a wooden frame, stilus writing, seal in the corner. The draft surface: sample stratum made material, sealed only when enacted.",
    "mendoza": "Tribute lists picture the goods themselves and count with dots; place glyphs name the towns. Identity as picture, quantity as dots — density without abstraction.",
    "cylinder": "A drilled stone cylinder rolled across wet clay leaves an endless frieze: giver, goods, receiver, inscription column. Identity and authority in one rolling signature — the sealstamp on our tablet, grown to a whole scene. Seals were personal, worn on a cord, and rolling one was the act of signing.",
    "indus": "Square steatite seal: a unicorn-like animal before a manger-standard, a row of signs above. Thousands survive, used to stamp goods and doors — identity tokens for a trade network. The script remains undeciphered, so this view is honest about its limit: it carries who, not what. Signs here are invented in-style; no reading is claimed.",
}


def build_ancient_page() -> str:
    acts = EXAMPLES
    data = {
        "styles": [[sid, name, sub] for sid, name, sub, _ in STYLES],
        "notes": NOTES,
        "acts": [{
            "label": f"{a.verb} c{a.c} · {a.m} {a.unit}",
            "sub": f"{a.s_name} → {a.o_name} · {a.phase} · {a.stratum}",
            "views": {sid: fn(a) for sid, _, _, fn in STYLES},
        } for a in acts],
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
<div class="eyebrow">Stream tablet · ancient material cultures</div>
<h2>One act, twelve record-keeping worlds</h2>
<div class="sub">The same act rendered as the record-keepers of other civilisations would have kept it. Inspired renderings, not replicas — what each form historically carried is stated under the tablet.</div>
<div class="lbl">Act</div><div class="row" id="acts"></div>
<div class="lbl">Material culture</div><div class="row" id="styles"></div>
<div class="panel"><div class="status" id="status"></div>
<div class="frame" id="body"></div><div class="note" id="note"></div></div>
</div>
<script>
const DATA = {blob};
let state = {{act: 0, style: "tablet"}};
try {{ const s = window.hatchWidget && window.hatchWidget.getState(state); if (s) state = s; }} catch(e) {{}}
function save() {{ try {{ window.hatchWidget.setState(state); }} catch(e) {{}} }}
function render() {{
  const acts = document.getElementById("acts"), styles = document.getElementById("styles");
  acts.innerHTML = ""; styles.innerHTML = "";
  DATA.acts.forEach((a, i) => {{
    const b = document.createElement("button");
    b.textContent = a.label; b.className = i === state.act ? "on" : ""; b.title = a.sub;
    b.onclick = () => {{ state.act = i; save(); render(); }};
    acts.appendChild(b);
  }});
  DATA.styles.forEach(([id, name]) => {{
    const b = document.createElement("button");
    b.textContent = name; b.className = id === state.style ? "on" : "";
    b.onclick = () => {{ state.style = id; save(); render(); }};
    styles.appendChild(b);
  }});
  const act = DATA.acts[state.act];
  const style = DATA.styles.find(s => s[0] === state.style);
  document.getElementById("status").textContent =
    act.label + " — " + act.sub + "  ·  " + style[1] + " (" + style[2] + ")";
  document.getElementById("body").innerHTML = act.views[state.style];
  document.getElementById("note").textContent = DATA.notes[state.style];
}}
document.addEventListener("hatch-widget-state", e => {{
  if (e.detail && e.detail.state) {{ state = e.detail.state; render(); }}
}});
render();
</script>'''


if __name__ == "__main__":
    out = pathlib.Path(__file__).with_name("ancient.html")
    out.write_text(build_ancient_page())
    print(out, out.stat().st_size, "bytes")
