#!/usr/bin/env python3
"""Draw KM03 as a crease-pattern-style trace diagram (lab sketch).

Entries are fold lines through labelled nodes on a square sheet.
Solid contact lines are explicit in the vector (cites, shared subject);
dotted lines are authority relations inferred from the vector title and
spec reading, labelled as inferred. Refused entries are dashed red.
This is a drawing aid, not a kernel view and not a specification.
"""
import math
from pathlib import Path

# pos, short label, detail, accepted, fold angle degrees
ENTRIES = [
    (1, "GENESIS", "root owner · log:test", True, -35),
    (2, "anchor", "owner · t=…400", True, 20),
    (3, "may anchor", "owner → alice", True, 65),
    (4, "anchor", "alice · t=…800", True, -70),
    (5, "mu cites 4", "alice · refused 705", False, 40),
    (6, "mu cites 4", "owner · reversal", True, -15),
    (7, "anchor", "owner · t=…200", True, 80),
    (8, "mu cites 4", "owner · refused 602", False, -50),
    (9, "nu cites 2", "owner · refused 601", False, 10),
]
# node positions on the sheet (x, y) in a 1000x760 canvas, sheet inset
NODES = {
    1: (170, 150), 2: (360, 120), 3: (560, 160), 4: (740, 130),
    5: (800, 320), 6: (610, 360), 7: (410, 330), 8: (720, 520),
    9: (300, 540),
}
# (a, b, kind, label) kind: explicit | inferred | sequence
CONTACTS = [
    (1, 2, "sequence", "log order"),
    (2, 3, "sequence", ""),
    (3, 4, "inferred", "grant authority (inferred)"),
    (4, 5, "explicit", "cites 4"),
    (4, 6, "explicit", "cites 4 · reverses"),
    (6, 7, "inferred", "clock returns, then re-anchor"),
    (4, 8, "explicit", "cites 4 again"),
    (2, 9, "explicit", "cites 2"),
    (1, 6, "inferred", "root authority (inferred)"),
    (2, 7, "inferred", "same subject log:test"),
]

def fold_line(x, y, deg, length=210):
    r = math.radians(deg)
    dx, dy = math.cos(r) * length / 2, math.sin(r) * length / 2
    return x - dx, y - dy, x + dx, y + dy

def main():
    out = []
    out.append('<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="760" viewBox="0 0 1000 760">')
    out.append('<rect width="1000" height="760" fill="#f7f3ea"/>')
    out.append('<rect x="70" y="60" width="860" height="600" fill="#fffdf6" stroke="#8a7f63" stroke-width="2"/>')
    out.append('<text x="70" y="40" font-family="sans-serif" font-size="24" fill="#222">KM03 trace as crease pattern — lab sketch, not kernel or spec</text>')
    # contact lines under folds
    style = {
        "explicit": 'stroke="#2456a6" stroke-width="2.5"',
        "inferred": 'stroke="#7a5aa6" stroke-width="2" stroke-dasharray="2 6" stroke-linecap="round"',
        "sequence": 'stroke="#b9ac8d" stroke-width="1.5" stroke-dasharray="8 6"',
    }
    for a, b, kind, label in CONTACTS:
        x1, y1 = NODES[a]; x2, y2 = NODES[b]
        out.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" {style[kind]}/>')
        if label:
            mx, my = (x1 + x2) / 2, (y1 + y2) / 2 - 6
            out.append(f'<text x="{mx}" y="{my}" text-anchor="middle" font-family="sans-serif" font-size="12" fill="#444">{label}</text>')
    # fold lines + nodes
    for pos, label, detail, accepted, angle in ENTRIES:
        x, y = NODES[pos]
        x1, y1, x2, y2 = fold_line(x, y, angle)
        colour = "#0f766e" if accepted else "#b42318"
        dash = "" if accepted else ' stroke-dasharray="10 7"'
        out.append(f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="{colour}" stroke-width="3"{dash}/>')
        fill = "#fef3c7" if pos == 1 else ("#ecfdf5" if accepted else "#fef2f2")
        out.append(f'<circle cx="{x}" cy="{y}" r="34" fill="{fill}" stroke="{colour}" stroke-width="2.5"/>')
        out.append(f'<text x="{x}" y="{y-4}" text-anchor="middle" font-family="sans-serif" font-size="15" font-weight="bold" fill="#222">{pos} {label}</text>')
        out.append(f'<text x="{x}" y="{y+15}" text-anchor="middle" font-family="sans-serif" font-size="11" fill="#444">{detail}</text>')
    out.append('<text x="70" y="700" font-family="sans-serif" font-size="14" fill="#333">Teal fold = accepted · red dashed fold = refused · blue contact = explicit cites · purple dotted = inferred authority · tan dashed = log order</text>')
    out.append('<text x="70" y="726" font-family="sans-serif" font-size="14" fill="#333">Layout is hand-placed for legibility; distances and crossings carry no meaning. See README for what this does not prove.</text>')
    out.append('</svg>')
    target = Path(__file__).resolve().parent.parent / "artifacts" / "km03-trace-diagram.svg"
    target.write_text("\n".join(out) + "\n")
    print(target)

if __name__ == "__main__":
    main()
