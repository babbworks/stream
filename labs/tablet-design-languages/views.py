#!/usr/bin/env python3
"""Alternate views of one Stream act, drawn from design languages already
pioneered for Stream. Each view is a rendering of the same act; none is the
record. The bits are the record; every view is a view.

Views implemented:
  unicode_clay  STREAM in Clay v1/v2: relation glyph + axis modifiers,
                bulla enclosure, coordinate line. (proposal, 2026-11-30)
  braille       Braille Set B: U+2800 + byte, one cell per byte, laws as
                dot toggles. (direction-lab proposal, round 9)
  bitpack       Compact header v0.1 layout: 5 chars / 30 bits over a
                64-symbol alphabet. (adopted working draft, 2026-11-27;
                phase-code assignment here is stated, not canonical)
  coordinate    The coordinate explainer / matrix-of-each-bit: c decomposed,
                position in the 128 grid, axis-flip neighbours.
  verb_row      Verb Table v1 row: reach and s/o/k/m signature.
  statement     Pure-statement tracker style: axiomatic English.
  pulse         Pulse Loop: header bits as pulses on a wire.
  shape_glyph   Shape-variables meditation: one glyph, independent visual
                variables per field. (meditation only, with its limits)
  books         Accounting view: derived legs, conservation.
"""
from __future__ import annotations

import html

from tablet import Act, EXAMPLES, PHASES, STRATA, payload_bits, render

# ---------------------------------------------------------- unicode clay ---

_REL_GLYPH = {  # (relation, D) -> glyph; hollow = into (D0), filled = out (D1)
    ("in", 0): "◯", ("in", 1): "⬡",
    ("is", 0): "⊕", ("is", 1): "⨁",
    ("may", 0): "△", ("may", 1): "▲",
    ("to", 0): "▷", ("to", 1): "▶",
}
# Axis modifiers from the STREAM in Clay proposal; safer-glyph subset chosen
# where the originals risk tofu (noted in the view, not hidden).
_AXIS_GLYPH = {
    "F": ("⟦⟧", "⦾"),   # frame / world
    "S": ("▱", "⬢"),    # sign / substance
    "M": ("●", "○"),    # fact / possible
    "O": ("⊙", "⇄"),    # self / other
}


def unicode_clay(act: Act) -> dict:
    ax = act.axes()
    rel = _REL_GLYPH[(act.relation, act.direction)]
    mods = " ".join(_AXIS_GLYPH[k][ax[k]] for k in "FSMO")
    enclosure = f"⟦ {rel} · {mods} ⟧"
    coord_line = f"[ {ax['F']} {ax['S']} | {ax['M']} {ax['O']} | {act.relation} {ax['D']} ]"
    return {"enclosure": enclosure, "coordinate_line": coord_line,
            "relation_glyph": rel,
            "note": "Relation glyph hollow/filled by direction; axis modifiers "
                    "F S M O; bulla enclosure ⟦ ⟧. Font coverage is the known "
                    "risk — rarer glyphs can render as tofu."}


# ---------------------------------------------------------------- braille ---

def braille_cell(byte: int) -> str:
    """U+2800 + byte: the code-point offset IS the dot bitmask."""
    if not 0 <= byte <= 255:
        raise ValueError(byte)
    return chr(0x2800 + byte)


def header9(act: Act) -> int:
    """9-bit header: coordinate 7 bits + phase 2 bits."""
    return act.c | (PHASES[act.phase] << 7)


def braille_view(act: Act) -> dict:
    h = header9(act)
    cells = braille_cell(h & 0xFF) + braille_cell(h >> 8)
    # whole payload as braille bytes, for density comparison
    bits = payload_bits(act)
    bits = bits + [0] * ((8 - len(bits) % 8) % 8)
    payload_cells = "".join(
        braille_cell(int("".join(str(b) for b in bits[i:i + 8]), 2))
        for i in range(0, len(bits), 8))
    return {"header_cells": cells, "header_value": h,
            "payload_cells": payload_cells,
            "note": "One cell per byte; offset is the dot mask, no lookup table. "
                    "Laws are dot toggles: flipping D toggles dot 1, flipping O "
                    "toggles dot 4. Data tokens, not code identifiers."}


def braille_decode(cells: str) -> int:
    value = 0
    for i, ch in enumerate(cells):
        value |= (ord(ch) - 0x2800) << (8 * i)
    return value


# ---------------------------------------------------------------- bitpack ---

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_"


def bitpack_header(act: Act, delta: int = 0, estimate: bool = False,
                   change: bool = False) -> str:
    """Compact header v0.1 short layout (30 bits / 5 chars):
    position 7, phase 2, modality 1, direction 1, role-presence 4,
    estimate 1, change 1, time-delta 12, extended-follows 1.
    Phase codes use gen-spec-2 §2.2 order; the v0.1 draft does not publish
    its phase-code assignment in the text we hold, so treat the exact string
    as layout-faithful, not canonical."""
    ax = act.axes()
    presence = 0b1111  # s o k m all present in our act shape
    fields = [(act.c, 7), (PHASES[act.phase], 2), (ax["M"], 1),
              (act.direction, 1), (presence, 4), (int(estimate), 1),
              (int(change), 1), (delta, 12), (0, 1)]
    value = 0
    for v, w in fields:
        value = (value << w) | v
    return "".join(ALPHABET[(value >> (24 - 6 * i)) & 0x3F] for i in range(5))


def bitpack_decode(header: str) -> dict:
    value = 0
    for ch in header:
        value = (value << 6) | ALPHABET.index(ch)
    fields = [("extended_follows", 1), ("delta", 12), ("change", 1),
              ("estimate", 1), ("presence", 4), ("direction", 1),
              ("modality", 1), ("phase", 2), ("position", 7)]
    out = {}
    for name, w in fields:
        out[name] = value & ((1 << w) - 1)
        value >>= w
    return out


# ------------------------------------------------------------- coordinate ---

def coordinate_view(act: Act) -> dict:
    ax = act.axes()
    terms = [(64, "F", ax["F"]), (32, "S", ax["S"]), (16, "M", ax["M"]),
             (8, "O", ax["O"]), (2, "R", (act.c // 2) % 4), (1, "D", ax["D"])]
    ladder = " + ".join(f"{w}·{v}" for w, _, v in terms)
    neighbours = {}
    for w, name, _ in terms:
        if name == "R":
            continue
        neighbours[f"flip {name}"] = act.c ^ w
    return {"ladder": f"c = {ladder} = {act.c}",
            "grid": {"row": act.c // 16, "col": act.c % 16},
            "neighbours": neighbours,
            "note": "128 = 2^7 once the seven axes are chosen; axes are "
                    "stipulated, count is forced. Neighbours are one axis-flip away."}


def verb_row(act: Act) -> dict:
    ax = act.axes()
    secondary = ax["M"] == 1 and act.direction == 1
    sig = {"in": "s req · o req · k opt · m opt/open",
           "is": "s req · o req · k opt · m req-typed",
           "may": "s req · o req · k req · m lim/open",
           "to": "s req · o req · k req · m req-qty"}[act.relation]
    return {"c": act.c, "verb": act.verb,
            "axes": f"F{ax['F']} S{ax['S']} M{ax['M']} O{ax['O']} {act.relation} D{act.direction}",
            "reach": "secondary-reachable (cites live antecedent at c−1)" if secondary else "live / initiable",
            "signature": sig}


def statement_view(act: Act) -> str:
    return (f"STMT (example): In the {act.stratum} stratum, {act.s_name} "
            f"{act.verb.lower()}s {act.m} {act.unit} of {act.k_name} "
            f"{'to' if act.relation == 'to' else 'in relation to'} {act.o_name}, "
            f"{act.phase} phase, under grant {act.grant_name or 'none stated'}; "
            f"the act commits atomically or refuses and changes nothing.")


def pulse_view(act: Act) -> dict:
    h = header9(act)
    bits = [(h >> i) & 1 for i in range(9)]
    wire = "".join("▅" if b else "▁" for b in bits)
    return {"wire": wire, "bits": "".join(str(b) for b in bits),
            "note": "Header as pulses on a ring: the log lives in the pulses, "
                    "not in a stored state. Bit order here is LSB-first."}


def shape_glyph(act: Act) -> dict:
    """Shape-variables meditation: direction=relation, fill=D, size=phase."""
    arrows = {"in": "◯", "is": "⬡", "may": "△", "to": "▷"}
    filled = {"in": "⬤", "is": "⬢", "may": "▲", "to": "▶"}
    glyph = (filled if act.direction else arrows)[act.relation]
    return {"glyph": glyph,
            "variables": f"shape={act.relation} · fill={'filled' if act.direction else 'hollow'} (D) · "
                         f"phase={act.phase} would ride on size in a real font",
            "note": "Meditation only: one glyph carries ~7–8 bits with four "
                    "variables; the 9-bit header does not fit one existing "
                    "Unicode shape. Bits are the record; shape is the view."}


def books_view(act: Act) -> dict:
    if act.relation != "to":
        return {"legs": "no posting legs — only `to` acts move quantity",
                "note": "Books are a derived fold, never stored truth."}
    return {"legs": f"({act.s_name}, {act.k_name}) −{act.m} {act.unit} · "
                    f"({act.o_name}, {act.k_name}) +{act.m} {act.unit} · sum 0",
            "note": "Conservation is kernel; balance is folded from legs, "
                    "book keyed (boundary, kind), born at first committed leg."}


# ------------------------------------------------------- caps / grammar ---

# 31 pairs differing only by ASCII bit 5 (0x20). Pair identity = 5 bits,
# case = 1 designed bit. Digits excluded: no uppercase form.
CAPS_PAIRS = ([(chr(ord("A") + i), chr(ord("a") + i)) for i in range(26)]
              + [("@", "`"), ("[", "{"), ("\\", "|"), ("]", "}"), ("^", "~")])
CAPS_FLAGS = ["extended_follows", "estimate", "change", "modality", "direction"]


def caps_header(act: Act, delta: int = 0, estimate: bool = False,
                change: bool = False) -> str:
    """Caps paired-alphabet header: 5 chars, 30 bits. Each character's case
    bit is one named flag (CAPS_FLAGS order); the 25 pair-identity bits carry
    position 7 + phase 2 + presence 4 + delta 12. Field order here follows
    the lab description; exact string is layout-faithful, not canonical."""
    ax = act.axes()
    flags = [0, int(estimate), int(change), ax["M"], act.direction]
    value = (act.c << 18) | (PHASES[act.phase] << 16) | (0b1111 << 12) | delta
    # Capacity honesty: 31 pairs, not 32, so pair identities are base-31
    # digits. 31^5 = 28,629,151 < 2^25 — the caps header cannot carry every
    # 25-bit field combination; out-of-capacity values refuse, never clamp.
    if value >= 31 ** 5:
        raise ValueError("caps header capacity exceeded (31 pairs, not 32)")
    digits = []
    for _ in range(5):
        digits.append(value % 31)
        value //= 31
    out = []
    for i, pair_id in enumerate(reversed(digits)):
        upper, lower = CAPS_PAIRS[pair_id]
        out.append(upper if flags[i] else lower)
    return "".join(out)


def caps_decode(header: str) -> dict:
    flags, value = {}, 0
    for i, ch in enumerate(header):
        for pair_id, (upper, lower) in enumerate(CAPS_PAIRS):
            if ch in (upper, lower):
                flags[CAPS_FLAGS[i]] = int(ch == upper)
                value = value * 31 + pair_id
                break
        else:
            raise ValueError(f"not a caps-pair character: {ch!r}")
    return {**flags, "delta": value & 0xFFF, "presence": (value >> 12) & 0xF,
            "phase": (value >> 16) & 0x3, "position": (value >> 18) & 0x7F}


def grammar_header(act: Act, delta: int = 0) -> dict:
    """Grammar header lab: '#' + 3 packed chars (v0.1 fields minus delta)
    + a delta run whose first character chooses the reading:
    digit = decimal run, z = base-36 run, t = factored 1d1h1m1s run."""
    ax = act.axes()
    fields = [(act.c, 7), (PHASES[act.phase], 2), (ax["M"], 1),
              (act.direction, 1), (0b1111, 4), (0, 1), (0, 1), (0, 1)]
    value = 0
    for v, w in fields:
        value = (value << w) | v
    packed = "".join(ALPHABET[(value >> (12 - 6 * i)) & 0x3F] for i in range(3))
    def b36(n):
        digits = "0123456789abcdefghijklmnopqrstuvwxyz"
        s = digits[n % 36]
        n //= 36
        while n:
            s = digits[n % 36] + s
            n //= 36
        return s
    d, rem = divmod(delta, 86400)
    h, rem = divmod(rem, 3600)
    mnt, sec = divmod(rem, 60)
    factored = "".join(f"{v}{u}" for v, u in [(d, "d"), (h, "h"), (mnt, "m"), (sec, "s")] if v) or "0s"
    return {"decimal": f"#{packed}{delta}", "base36": f"#{packed}z{b36(delta)}",
            "factored": f"#{packed}t{factored}",
            "note": "Variable length buys unbounded delta; it costs fixed-width "
                    "filtering. Lab only — direction not confirmed."}


# ---------------------------------------------------------------- monoid ---

def monoid_view(act: Act, board_path: tuple = ("north-workshop", "steel-store")) -> dict:
    """Board address as a monoid word (gen-spec-2 §2.6): each letter is a
    board-opening step identified by parent address + opening digest.
    Addresses are computed, never assigned; composition is concatenation;
    there are no inverses; an address confers no authority."""
    import hashlib
    letters, address = [], "ε"
    for name in board_path:
        digest = hashlib.sha256(f"{address}/{name}".encode()).hexdigest()[:6]
        letters.append(f"g[{name}·{digest}]")
        address = address + "·" + letters[-1] if address != "ε" else letters[-1]
    return {"address": address, "letters": letters,
            "ancestors": ["ε"] + ["·".join(letters[:i + 1]) for i in range(len(letters))],
            "note": "Prefix = ancestor board. ε·w = w·ε = w. Closure does not "
                    "un-compose a path; a successor is a new word citing its "
                    "parent. Computable address ≠ grant."}


# ---------------------------------------------------------------- Reader ---

def demo_log() -> list[Act]:
    """A small log the Reader can fold: define, admit, grant, disburse,
    sample, disburse again, and one act that must refuse."""
    return [
        Act("CREATE", 2, "instant", "enacted", "morgen", 1,
            "steel-bar-4140", 301, "steel-bar-4140", 301, "kg", 0, "", 0),
        Act("ADMIT", 8, "instant", "enacted", "north-workshop", 101,
            "ada-machining-cell", 202, "membership", 501, "cell", 0, "", 0),
        EXAMPLES[1],   # GRANT c12, limit 100 kg
        EXAMPLES[0],   # DISBURSE 24 kg under G-17
        Act("NOTE", 74, "sample", "reported", "ada-machining-cell", 202,
            "north-workshop", 101, "question", 401, "text", 0, "", 0),
        Act("DISBURSE", 15, "instant", "enacted", "north-workshop", 101,
            "ada-machining-cell", 202, "steel-bar-4140", 301, "kg", 30, "G-17", 17),
        Act("DISBURSE", 15, "instant", "enacted", "north-workshop", 101,
            "ada-machining-cell", 202, "steel-bar-4140", 301, "kg", 60, "G-17", 17),
    ]


def reader_fold(log: list[Act]) -> dict:
    """A miniature Reader: fold the log, derive views, refuse what the law
    refuses. Views are derived, disposable and labelled (card 12); the
    kernel never depends on them. Sample posts nothing; a posting beyond
    its grant limit refuses and changes nothing."""
    books: dict[tuple, int] = {}
    grant_limit, grant_used = None, 0
    verdicts, strata = [], {"enacted": 0, "reported": 0, "projected": 0}
    for act in log:
        strata[act.stratum] += 1
        if act.verb == "GRANT":
            grant_limit = act.m
            verdicts.append(f"{act.verb} c{act.c} — grant G-17 opened, limit {act.m} {act.unit}")
        elif act.phase == "sample":
            verdicts.append(f"{act.verb} c{act.c} — sample, record only, posts nothing")
        elif act.relation == "to" and act.stratum == "enacted":
            if grant_limit is None or grant_used + act.m > grant_limit:
                verdicts.append(f"{act.verb} c{act.c} {act.m} {act.unit} — REFUSED "
                                f"(beyond grant limit; no state changed)")
                continue
            grant_used += act.m
            books[(act.s_name, act.k_name)] = books.get((act.s_name, act.k_name), 0) - act.m
            books[(act.o_name, act.k_name)] = books.get((act.o_name, act.k_name), 0) + act.m
            verdicts.append(f"{act.verb} c{act.c} {act.m} {act.unit} — committed "
                            f"(grant used {grant_used}/{grant_limit})")
        else:
            verdicts.append(f"{act.verb} c{act.c} — committed")
    return {"verdicts": verdicts, "books": books, "strata": strata,
            "grant": {"limit": grant_limit, "used": grant_used,
                      "remaining": (grant_limit or 0) - grant_used},
            "lenses": ["purpose-tree", "partial-order", "contact-history",
                       "marking", "horizon", "gap/no-supremum", "unsupported"],
            "note": "Core Reader view set (card 12): derived, disposable, "
                    "labelled; reported/projected never shown as enacted."}


def meditation_view(act: Act) -> dict:
    return {"mapping": {
        "Mark": f"the compartment rulings — a distinction drawn ({act.relation} relation)",
        "Thing": f"leaf signs — {act.s_name}, {act.o_name}, {act.k_name}",
        "Container/Seal": "the tablet itself; sealstamp + pit-field",
        "Cycle": f"phase {act.phase} — where this act sits in its interval",
        "Place": "board address (monoid path), placement of the books",
        "Picture": "the glyph surface as a whole — density that can be scanned by eye",
        "Body": "the workshop and the cell — who the act moves between",
    }, "note": "Meditation Board primitives (2026-12-04): a sensibility "
               "layer for checking a design feels whole, not an encoding."}


# ------------------------------------------------------------------- page ---

INVENTORY = [
    ("Tablet (this generator)", "dense compartments, token glyphs, pit-field",
     "exploration, 2026-12-19", "the surface we just built; hybrid clay/scan"),
    ("STREAM in Clay — Unicode primitives", "relation glyphs, axis modifiers, bulla enclosure ⟦ ⟧, coordinate line",
     "proposal, 2026-11-30 / v2 2026-12-01", "terminal/log-line view; zero-dependency text"),
    ("Braille Set B", "U+2800+byte cells, laws as dot toggles",
     "direction-lab proposal", "densest honest text encoding; bitwise, no lookup"),
    ("Compact bitpack header v0.1", "5/10 chars, 30/60 bits, filterable without decoding payload",
     "adopted working draft, 2026-11-27", "log-line header; typed absence in extended form"),
    ("Caps / grammar header labs", "case as designed bit; parser-read numbers",
     "labs, 2026-11-27/28", "alternate header encodings; not confirmed direction"),
    ("Coordinate explainer + matrix of each bit", "c decomposition, 128 grid, axis flips",
     "spaces, 2026-11-29/30", "teaching/inspection view of position"),
    ("Verb Table (128, editable)", "position, verb, verdict, signature",
     "space; Verb Table v1 affirmed in gen-spec-2", "reference row for any act"),
    ("Pure statements / premier notes", "axiomatic English statements of laws",
     "ongoing tracker, 2026-12-17", "human-legible law view of an act"),
    ("Pulse Loop", "zero-memory log: pulses on a copper ring",
     "space / meditation, 2026-12-05", "wire/time view; bits in flight"),
    ("Shape variables", "one glyph, independent visual variables per field",
     "meditation, 2026-12-04", "glanceable icon; ~7–8 bits ceiling"),
    ("Meditation Board primitives", "Mark, Cycle, Thing, Container/Seal, Place, Picture, Body",
     "meditation, 2026-12-04", "sensibility layer, not encoding"),
    ("Tabloid splashsheets (NASA style)", "clean dense one-sheet explainers",
     "2026-12-18, gen-spec-2 sheets", "presentation language for whole systems"),
    ("Accounting pairs / books fold", "legs, categories, A = L + E + I − X",
     "adopted direction, 2026-12-17", "derived-books view of `to` acts"),
    ("Monoid board addresses", "computed path words, ε identity, prefix = ancestor",
     "gen-spec-2 §2.6", "placement/authority view"),
    ("Reader lenses / topology", "coordinate neighbours, phase graph, derived views",
     "gen-spec-2 §13, labs", "inspection over a whole log, not one act"),
]


def build_views_page(act: Act = EXAMPLES[0]) -> str:
    uc, br, bp = unicode_clay(act), braille_view(act), bitpack_header(act)
    co, vr, pu, sg, bk = (coordinate_view(act), verb_row(act), pulse_view(act),
                          shape_glyph(act), books_view(act))
    tablet_svg = render(act, "hybrid").replace('width="780"', 'width="100%"').replace('height="460"', "")
    cards = [
        ("Tablet — hybrid (the new surface)", f'<div class="frame">{tablet_svg}</div>',
         "Compartments carry fields; pit-field carries the machine payload."),
        ("Unicode clay — STREAM in Clay",
         f'<div class="big">{html.escape(uc["enclosure"])}</div>'
         f'<div class="mono">{html.escape(uc["coordinate_line"])}</div>', uc["note"]),
        ("Braille — Set B",
         f'<div class="big">{br["header_cells"]}</div>'
         f'<div class="mono">header9 = {br["header_value"]} · payload {br["payload_cells"]}</div>',
         br["note"]),
        ("Bitpack header v0.1",
         f'<div class="big mono">{bp}</div>'
         f'<div class="mono">{html.escape(str(bitpack_decode(bp)))}</div>',
         "5 chars / 30 bits, filterable without decoding the payload. "
         "Layout-faithful; phase-code assignment stated, not canonical."),
        ("Coordinate — matrix of each bit",
         f'<div class="mono">{html.escape(co["ladder"])}</div>'
         f'<div class="mono">128-grid row {co["grid"]["row"]} col {co["grid"]["col"]} · '
         f'neighbours {html.escape(str(co["neighbours"]))}</div>', co["note"]),
        ("Verb Table row",
         f'<div class="mono">c{vr["c"]} {vr["verb"]} · {vr["axes"]} · {vr["reach"]}</div>'
         f'<div class="mono">{vr["signature"]}</div>',
         "The reference row this act sits in."),
        ("Pure statement", f'<div class="stmt">{html.escape(statement_view(act))}</div>',
         "Axiomatic English, premier-note style."),
        ("Pulse Loop — wire view",
         f'<div class="big mono">{pu["wire"]}</div><div class="mono">bits {pu["bits"]}</div>',
         pu["note"]),
        ("Shape variables — one glyph",
         f'<div class="big">{sg["glyph"]}</div><div class="mono">{html.escape(sg["variables"])}</div>',
         sg["note"]),
        ("Books — derived fold", f'<div class="mono">{html.escape(bk["legs"])}</div>', bk["note"]),
    ]
    # remaining languages, brought in 2026-12-19
    caps = caps_header(act)
    gram = grammar_header(act, delta=86400)
    mono = monoid_view(act)
    fold = reader_fold(demo_log())
    med = meditation_view(act)
    verdicts = "<br>".join(html.escape(v) for v in fold["verdicts"])
    books_str = " · ".join(f"{b}/{k} {v:+d}" for (b, k), v in sorted(fold["books"].items()))
    med_str = "<br>".join(f"<b>{html.escape(k)}</b> — {html.escape(v)}"
                          for k, v in med["mapping"].items())
    cards += [
        ("Caps header — paired alphabet",
         f'<div class="big mono">{html.escape(caps)}</div>'
         f'<div class="mono">{html.escape(str(caps_decode(caps)))}</div>',
         "31 pairs differing only by ASCII bit 5; each character 5 bits of "
         "pair identity + 1 case bit assigned to a named flag "
         "(extended/estimate/change/modality/direction). In v0.1 case is "
         "alphabet position and cannot mean a separate thing — this is the "
         "redesign that makes caps mean something. Lab only."),
        ("Grammar header — parser-read numbers",
         f'<div class="mono">delta 86400 as decimal {gram["decimal"]} · '
         f'base-36 {gram["base36"]} · factored {gram["factored"]}</div>', gram["note"]),
        ("Monoid — board address",
         f'<div class="mono">{html.escape(mono["address"])}</div>'
         f'<div class="mono">ancestors: {html.escape(" ⊂ ".join(mono["ancestors"]))}</div>',
         mono["note"]),
        ("Reader — fold over a small log, with lenses",
         f'<div class="mono">{verdicts}</div>'
         f'<div class="mono">books: {html.escape(books_str)} · grant remaining '
         f'{fold["grant"]["remaining"]} · strata {html.escape(str(fold["strata"]))}</div>'
         f'<div class="mono">core lenses: {", ".join(fold["lenses"])}</div>',
         fold["note"] + " The third DISBURSE refuses: 24+30 committed, "
         "60 more would exceed the 100 limit, so nothing changes."),
        ("Meditation Board — primitives",
         f'<div class="stmt">{med_str}</div>', med["note"]),
    ]
    card_html = "".join(
        f'<div class="card"><h3>{t}</h3>{body}<div class="note">{html.escape(note)}</div></div>'
        for t, body, note in cards)
    inv = "".join(
        f'<tr><td><b>{html.escape(n)}</b></td><td>{html.escape(w)}</td>'
        f'<td>{html.escape(s)}</td><td>{html.escape(u)}</td></tr>'
        for n, w, s, u in INVENTORY)
    return f'''<style>
*{{box-sizing:border-box}}.w{{font-family:inherit;color:var(--hatch-widget-text);padding:6px}}
.eyebrow{{font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:var(--hatch-widget-muted);font-weight:700}}
h2{{margin:4px 0 2px;font-size:21px}}.sub{{color:var(--hatch-widget-muted);font-size:13px;line-height:1.5;margin-bottom:12px}}
.card{{border:1px solid var(--hatch-widget-border);border-radius:16px;padding:12px;margin-bottom:10px;background:var(--hatch-widget-surface)}}
.card h3{{margin:0 0 8px;font-size:13px;letter-spacing:.1em;text-transform:uppercase;color:var(--hatch-widget-muted)}}
.frame{{border-radius:12px;overflow:hidden;background:#f6efe1}}
.big{{font-size:34px;line-height:1.3}}.mono{{font-family:monospace;font-size:13px;line-height:1.6;word-break:break-all}}
.stmt{{font-size:14px;line-height:1.6}}.note{{font-size:12px;line-height:1.5;color:var(--hatch-widget-muted);margin-top:7px}}
table{{border-collapse:collapse;width:100%;font-size:12px;line-height:1.45}}
td{{border-top:1px solid var(--hatch-widget-border);padding:7px 6px;vertical-align:top}}
</style>
<div class="w">
<div class="eyebrow">One act · every design language we already have</div>
<h2>{act.verb} c{act.c} — {act.m} {act.unit} {act.k_name}</h2>
<div class="sub">{act.s_name} → {act.o_name}, {act.phase}, {act.stratum}, grant {act.grant_name}. The bits are the record; each card is a view of the same act, in a language Stream already pioneered. Status of each language is stated — adopted draft, proposal, lab, or meditation — never blurred.</div>
{card_html}
<h2 style="margin-top:18px">Inventory: what we already have</h2>
<div class="sub">Design languages pioneered for Stream before the tablet, and what each is good for as an alternate view.</div>
<table>{inv}</table>
</div>'''
