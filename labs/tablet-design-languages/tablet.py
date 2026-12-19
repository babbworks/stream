#!/usr/bin/env python3
"""Stream tablet generator — hybrid clay/scan rendering of one act.

Experiment / proposal only (2026-12-19). Nothing here is adopted Stream law.

One compartment topology, three renderings:
  clay    dense proto-cuneiform-style surface for interfaces (seeded jitter;
          the same act always renders identically — the tablet is a fingerprint)
  hybrid  the clay surface with its skeleton showing: lattice, fiducials,
          field labels, identity pits and the machine pit-field
  scan    snapped, high-contrast, quiet-zoned form for print/camera capture

Machine payload v1 (the pit-field in the seal compartment):
  version 4 | coordinate c 7 | phase 2 | stratum 2 |
  s_id 16 | o_id 16 | k_id 16 | m 16 | grant_id 12      = 91 bits
  + CRC-16/CCITT                                          = 107 bits
  + 1 pad bit = 108 bits = 27 nibbles
  each nibble Hamming(7,4) encoded, bits interleaved      = 189 pits
  + 7 sync pits (1010101)                                 = 196 = 14x14 grid

Identity is by 16-bit registry ID (s_id/o_id/k_id). Names are display only;
a scanner recovers IDs and resolves them against a register. Hash-prefix IDs
would also fit the field but collide; registry IDs are the honest design.

Error handling: Hamming(7,4) corrects any single flipped pit per block;
interleaving spreads a burst of damaged neighbouring pits across blocks.
CRC-16 then verifies the whole payload; a mismatch refuses, never guesses.
Camera capture (fiducial detection, perspective correction, pit sampling)
is a separate layer and is NOT implemented here — decode_pits() takes the
sampled 14x14 grid.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import random
import sys
from dataclasses import dataclass, asdict

VERSION = 1
INK = "#26221c"
CLAY_BG = "#f6efe1"
ACCENT = "#8a4b2a"

PHASES = {"sample": 0, "end": 1, "begin": 2, "instant": 3}   # gen-spec-2 §2.2
STRATA = {"enacted": 0, "reported": 1, "projected": 2}
RELATIONS = ["in", "is", "may", "to"]                        # R = 0..3

# A few Verb Table v1 entries for the CLI/demo; --c always wins.
VERBS = {"OPEN": 0, "CREATE": 2, "AUTHORISE": 4, "ACCEPT": 6, "SPEND": 7,
         "ADMIT": 8, "ATTEST": 10, "GRANT": 12, "CREDIT": 14, "DISBURSE": 15,
         "DECLARE": 18, "REQUEST": 20, "RESERVE": 22, "PLEDGE": 30,
         "JOURNAL": 66, "NOTE": 74, "SEND": 79, "QUESTION": 83,
         "INSPECT": 106, "DELIVER": 110, "PAY": 111}


@dataclass
class Act:
    verb: str
    c: int
    phase: str = "instant"
    stratum: str = "enacted"
    s_name: str = ""
    s_id: int = 0
    o_name: str = ""
    o_id: int = 0
    k_name: str = ""
    k_id: int = 0
    unit: str = ""
    m: int = 0
    grant_name: str = ""
    grant_id: int = 0

    def validate(self) -> "Act":
        if not 0 <= self.c <= 127:
            raise ValueError(f"coordinate c out of range: {self.c}")
        if self.phase not in PHASES:
            raise ValueError(f"unknown phase: {self.phase}")
        if self.stratum not in STRATA:
            raise ValueError(f"unknown stratum: {self.stratum}")
        for f in ("s_id", "o_id", "k_id", "m"):
            if not 0 <= getattr(self, f) <= 0xFFFF:
                raise ValueError(f"{f} out of 16-bit range: {getattr(self, f)}")
        if not 0 <= self.grant_id <= 0xFFF:
            raise ValueError(f"grant_id out of 12-bit range: {self.grant_id}")
        return self

    @property
    def relation(self) -> str:
        return RELATIONS[(self.c // 2) % 4]

    @property
    def direction(self) -> int:
        return self.c % 2

    def axes(self) -> dict:
        c = self.c
        return {"F": c // 64, "S": (c // 32) % 2, "M": (c // 16) % 2,
                "O": (c // 8) % 2, "R": self.relation, "D": self.direction}

    def canonical(self) -> str:
        return json.dumps(asdict(self), sort_keys=True, separators=(",", ":"))

    def seed(self) -> int:
        return int.from_bytes(hashlib.sha256(self.canonical().encode()).digest()[:8], "big")


# ---------------------------------------------------------------- payload ---

def _bits(value: int, width: int) -> list[int]:
    return [(value >> (width - 1 - i)) & 1 for i in range(width)]


def _unbits(bits: list[int]) -> int:
    v = 0
    for b in bits:
        v = (v << 1) | b
    return v


def crc16(bits: list[int]) -> int:
    """CRC-16/CCITT (poly 0x1021, init 0xFFFF) over the bit string, MSB first."""
    crc = 0xFFFF
    for b in bits:
        top = (crc >> 15) & 1
        crc = ((crc << 1) & 0xFFFF) | b
        if top:
            crc ^= 0x1021
    for _ in range(16):
        top = (crc >> 15) & 1
        crc = (crc << 1) & 0xFFFF
        if top:
            crc ^= 0x1021
    return crc


def payload_bits(act: Act) -> list[int]:
    act.validate()
    bits = (_bits(VERSION, 4) + _bits(act.c, 7) + _bits(PHASES[act.phase], 2)
            + _bits(STRATA[act.stratum], 2) + _bits(act.s_id, 16)
            + _bits(act.o_id, 16) + _bits(act.k_id, 16) + _bits(act.m, 16)
            + _bits(act.grant_id, 12))
    assert len(bits) == 91
    return bits


def hamming_encode(nibble: list[int]) -> list[int]:
    """Hamming(7,4): parity at positions 1,2,4; data at 3,5,6,7."""
    d1, d2, d3, d4 = nibble
    p1 = d1 ^ d2 ^ d4
    p2 = d1 ^ d3 ^ d4
    p3 = d2 ^ d3 ^ d4
    return [p1, p2, d1, p3, d2, d3, d4]


def hamming_decode(block: list[int]) -> tuple[list[int], bool]:
    """Returns (nibble, corrected?). Single-bit errors are corrected."""
    b = list(block)
    s1 = b[0] ^ b[2] ^ b[4] ^ b[6]
    s2 = b[1] ^ b[2] ^ b[5] ^ b[6]
    s3 = b[3] ^ b[4] ^ b[5] ^ b[6]
    syndrome = s1 + 2 * s2 + 4 * s3
    corrected = syndrome != 0
    if corrected:
        b[syndrome - 1] ^= 1
    return [b[2], b[4], b[5], b[6]], corrected


SYNC = [1, 0, 1, 0, 1, 0, 1]


def encode_pits(act: Act) -> list[int]:
    """Act -> 196 pits (14x14, row-major)."""
    bits = payload_bits(act)
    bits = bits + _bits(crc16(bits), 16) + [0]          # 108 bits
    blocks = [hamming_encode(bits[i:i + 4]) for i in range(0, 108, 4)]
    interleaved = [blocks[blk][pos] for pos in range(7) for blk in range(27)]
    pits = interleaved + SYNC
    assert len(pits) == 196
    return pits


def decode_pits(pits: list[int]) -> dict:
    """196 sampled pits -> payload fields. Raises ValueError on refusal:
    bad sync, unknown version, or CRC mismatch (never guesses)."""
    if len(pits) != 196 or any(p not in (0, 1) for p in pits):
        raise ValueError("pit field must be 196 bits")
    if pits[189:] != SYNC:
        raise ValueError(f"sync pits mismatch: {pits[189:]} (orientation or sampling wrong)")
    blocks = [[pits[pos * 27 + blk] for pos in range(7)] for blk in range(27)]
    bits, corrections = [], 0
    for blk in blocks:
        nibble, corrected = hamming_decode(blk)
        bits += nibble
        corrections += corrected
    payload, crc_seen = bits[:91], _unbits(bits[91:107])
    if crc16(payload) != crc_seen:
        raise ValueError("CRC mismatch — payload damaged beyond correction; refusing")
    version = _unbits(payload[0:4])
    if version != VERSION:
        raise ValueError(f"unknown tablet payload version: {version}")
    phase = [k for k, v in PHASES.items() if v == _unbits(payload[11:13])][0]
    stratum = [k for k, v in STRATA.items() if v == _unbits(payload[13:15])][0]
    return {"version": version, "c": _unbits(payload[4:11]), "phase": phase,
            "stratum": stratum, "s_id": _unbits(payload[15:31]),
            "o_id": _unbits(payload[31:47]), "k_id": _unbits(payload[47:63]),
            "m": _unbits(payload[63:79]), "grant_id": _unbits(payload[79:91]),
            "pit_corrections": corrections}


# ----------------------------------------------------------------- glyphs ---
# Vocabulary v2 (2026-12-19 refinement). Principles:
#   1. One glyph, one meaning, everywhere on the tablet. (v1 overloaded disk,
#      bowl, ring and cup across quantity/phase/seal/fiducial — removed.)
#   2. Shape family = category: relations are enclosed signs, quantities are
#      tokens, phases are temporal marks, identity is the leaf, machine marks
#      are square/pit forms. Category is readable before the exact glyph is.
#   3. Silhouettes must survive small size, slight rotation and one-colour
#      print. No meaning rests on hatch count, size alone, or colour.
#   4. Decoration is texture (faint hatch), never a glyph. Every glyph on the
#      surface means something; density must not invent false signs.
# GLYPHS is the single registry: kind -> (family, meaning, status, confusable).

GLYPHS = {
    # relations — enclosed signs (STREAM in Clay lineage)
    "ring":      ("relation", "in", "used", "crossdisk at small size; ring has a centre dot, crossdisk has cross lines"),
    "crossdisk": ("relation", "is", "used", "ring; see above"),
    "tetra":     ("relation", "may", "used", "leaf tip; tetra is hollow, leaf is hatched and larger"),
    "wedge":     ("relation", "to", "used", "chevron; wedge is a closed outline, chevron is an open stroke"),
    # phases — temporal marks
    "eye":       ("phase", "sample (a reading; posts nothing)", "used", "ring; eye is a horizontal lens, ring is round"),
    "gate-open": ("phase", "begin (opens an interval)", "used", "gate-close; opening faces right, into the act"),
    "gate-close": ("phase", "end (closes an interval)", "used", "gate-open; opening faces left, back to its begin"),
    "diamond":   ("phase", "instant (opens and closes at once)", "used", "sealstamp; diamond is solid and small"),
    # quantities — tokens, counted
    "cup":       ("quantity", "1", "used", "zero-cup; zero-cup carries a bar"),
    "crescent":  ("quantity", "10", "used", "cup rotated; crescent is solid, cup is hollow"),
    "disk":      ("quantity", "100", "used", "pit; disk is glyph-sized, pits are machine-small and gridded"),
    "bowl":      ("quantity", "1000", "used", "cup; bowl is wide with stacked arcs, cup is narrow"),
    "zero-cup":  ("quantity", "typed zero (shown, never absence)", "used", "cup; see above"),
    # identity / kind / authority
    "leaf":      ("identity", "a named thing; orientation = role (s upright, o inverted, k sideways)", "used", "tetra; leaf is hatched, elongated, compartment-filling"),
    "tag":       ("identity", "canonical unit of the kind", "used", "axis square; tag is a wide label with a hole"),
    "sealstamp": ("authority", "seal: authority cited for this act", "used", "diamond; sealstamp is a large hollow stamp"),
    # header / machine marks
    "chevron":   ("header", "direction D (points out if D=1, in if D=0)", "used", "wedge; see above"),
    "axis-square": ("header", "one axis bit F/S/M/O (filled = 1, empty = 0)", "used", "pit; squares are header-sized and in a row of four"),
    "fiducial":  ("machine", "orientation corner (fourth corner absent)", "used", "axis-square; fiducial is larger, corner-placed, with centre block"),
    "pit":       ("machine", "one bit of identity or payload", "used", "disk; see above"),
    # reserved — drawn in the specimen, not yet rendered on tablets
    "broken-ring": ("reserved", "typed absence (proposed)", "reserved", "ring; broken-ring has a gap and slash"),
    "pending":   ("reserved", "pending situation awaiting its secondary act (proposed)", "reserved", "crescent; pending is hollow"),
    "open-mark": ("reserved", "explicit-open bound (proposed)", "reserved", "ring; open-mark is dashed with no centre dot"),
}

RELATION_GLYPH = {"in": "ring", "is": "crossdisk", "may": "tetra", "to": "wedge"}
PHASE_GLYPH = {"sample": "eye", "begin": "gate-open", "end": "gate-close",
               "instant": "diamond"}


def glyph(kind: str, x: float, y: float, s: float = 1.0, rot: float = 0,
          hatch: int = 3, ink: str = INK) -> str:
    t = f'transform="translate({x:.1f},{y:.1f}) rotate({rot:.1f}) scale({s:.2f})"'
    sw = 2.2
    if kind == "cup":        # 1
        body = (f'<path d="M-15,-12 L-11,10 Q0,20 11,10 L15,-12 L9,-12 L7,6 '
                f'Q0,12 -7,6 L-9,-12 Z" fill="none" stroke="{ink}" stroke-width="{sw}"/>')
    elif kind == "crescent":  # 10
        body = f'<path d="M-6,-17 Q16,0 -6,17 Q4,0 -6,-17 Z" fill="{ink}"/>'
    elif kind == "disk":      # 100 only (v2: no longer instant/mark)
        body = f'<circle r="11" fill="{ink}"/>'
    elif kind == "ring":      # in only (v2: no longer sample/fiducial/zero)
        body = (f'<circle r="12" fill="none" stroke="{ink}" stroke-width="{sw}"/>'
                f'<circle r="3.5" fill="{ink}"/>')
    elif kind == "eye":       # sample: a reading
        body = (f'<path d="M-20,0 Q0,-16 20,0 Q0,16 -20,0 Z" fill="none" '
                f'stroke="{ink}" stroke-width="{sw}"/><circle r="4" fill="{ink}"/>')
    elif kind == "gate-open":  # begin: bracket opening right
        body = f'<path d="M14,-16 L-12,-16 L-12,16 L14,16" fill="none" stroke="{ink}" stroke-width="{sw}"/>'
    elif kind == "gate-close":  # end: bracket opening left
        body = f'<path d="M-14,-16 L12,-16 L12,16 L-14,16" fill="none" stroke="{ink}" stroke-width="{sw}"/>'
    elif kind == "diamond":   # instant: solid point
        body = f'<path d="M0,-16 L12,0 L0,16 L-12,0 Z" fill="{ink}"/>'
    elif kind == "zero-cup":  # typed zero: vessel, barred
        body = (f'<path d="M-15,-12 L-11,10 Q0,20 11,10 L15,-12 L9,-12 L7,6 '
                f'Q0,12 -7,6 L-9,-12 Z" fill="none" stroke="{ink}" stroke-width="{sw}"/>'
                f'<line x1="-17" y1="0" x2="17" y2="0" stroke="{ink}" stroke-width="{sw}"/>')
    elif kind == "tag":       # canonical unit label
        body = (f'<rect x="-19" y="-11" width="38" height="22" rx="4" fill="none" '
                f'stroke="{ink}" stroke-width="{sw}"/><circle cx="-11" cy="0" r="3" fill="{ink}"/>'
                f'<line x1="-3" y1="0" x2="13" y2="0" stroke="{ink}" stroke-width="1.8"/>')
    elif kind == "sealstamp":  # authority seal
        body = (f'<path d="M0,-30 L24,0 L0,30 L-24,0 Z" fill="none" stroke="{ink}" stroke-width="{sw}"/>'
                f'<path d="M0,-17 L13,0 L0,17 L-13,0 Z" fill="none" stroke="{ink}" stroke-width="1.8"/>'
                f'<circle r="3.5" fill="{ink}"/>')
    elif kind == "chevron":   # direction D
        body = f'<path d="M-12,-13 L10,0 L-12,13" fill="none" stroke="{ink}" stroke-width="3"/>'
    elif kind == "broken-ring":  # reserved: typed absence
        body = (f'<path d="M9,-9 A13,13 0 1,0 13,4" fill="none" stroke="{ink}" stroke-width="{sw}"/>'
                f'<line x1="-10" y1="12" x2="12" y2="-12" stroke="{ink}" stroke-width="1.8"/>')
    elif kind == "pending":   # reserved: hollow crescent
        body = f'<path d="M-6,-17 Q16,0 -6,17 Q4,0 -6,-17 Z" fill="none" stroke="{ink}" stroke-width="{sw}"/>'
    elif kind == "open-mark":  # reserved: explicit-open
        body = (f'<circle r="13" fill="none" stroke="{ink}" stroke-width="{sw}" '
                f'stroke-dasharray="5 4"/>')
    elif kind == "crossdisk":  # is
        body = (f'<circle r="14" fill="none" stroke="{ink}" stroke-width="{sw}"/>'
                f'<path d="M-14,0 L14,0 M0,-14 L0,14" stroke="{ink}" stroke-width="1.8"/>')
    elif kind == "tetra":     # may
        body = f'<path d="M0,-18 L17,13 L-17,13 Z" fill="none" stroke="{ink}" stroke-width="{sw}"/>'
    elif kind == "wedge":     # to only (v2: direction is the chevron)
        body = (f'<path d="M-16,-11 L18,0 L-16,11 L-8,0 Z" fill="none" '
                f'stroke="{ink}" stroke-width="{sw}"/>')
    elif kind == "leaf":      # named thing; hatch count is a visual cue only
        lines = "".join(
            f'<line x1="{-13 + i * 2}" y1="{-16 + i * 11}" x2="{13 - i * 2}" '
            f'y2="{-16 + i * 11}" stroke="{ink}" stroke-width="1.8"/>'
            for i in range(hatch))
        body = (f'<path d="M0,-46 L27,-8 L12,34 L0,48 L-12,34 L-27,-8 Z" fill="none" '
                f'stroke="{ink}" stroke-width="{sw}"/>{lines}'
                f'<path d="M-27,-8 L27,-8" stroke="{ink}" stroke-width="1.8"/>')
    elif kind == "bowl":      # 1000 only (v2: no longer seal/total/end)
        body = (f'<path d="M-34,-8 Q0,34 34,-8" fill="none" stroke="{ink}" stroke-width="{sw}"/>'
                f'<path d="M-24,-16 Q0,14 24,-16" fill="none" stroke="{ink}" stroke-width="1.8"/>'
                f'<path d="M-14,-22 Q0,0 14,-22" fill="none" stroke="{ink}" stroke-width="1.8"/>')
    else:
        raise ValueError(kind)
    return f'<g data-glyph="{kind}" {t}>{body}</g>'


def id_pits(id_value: int, x: float, y: float, ink: str = INK) -> str:
    """16 identity pits, 2 rows of 8, under a leaf sign (hybrid/scan only)."""
    out = []
    for i, b in enumerate(_bits(id_value, 16)):
        cx, cy = x + (i % 8) * 11, y + (i // 8) * 11
        out.append(f'<circle cx="{cx}" cy="{cy}" r="3.4" fill="{ink}"/>' if b
                   else f'<circle cx="{cx}" cy="{cy}" r="3.4" fill="none" stroke="{ink}" stroke-width="1.2"/>')
    return "".join(out)


def m_glyphs(m: int, cx: float, top: float, rng, jitter: bool) -> str:
    """Decimal denomination rows: bowl=1000 disk=100 crescent=10 cup=1."""
    j = (lambda a=4: rng.uniform(-a, a)) if jitter else (lambda a=4: 0)
    r = (lambda a=8: rng.uniform(-a, a)) if jitter else (lambda a=8: 0)
    out, y = [], top
    for denom, kind in [(1000, "bowl"), (100, "disk"), (10, "crescent"), (1, "cup")]:
        count, m = divmod(m, denom)
        if count == 0:
            continue
        scale = 0.62 if kind == "bowl" else 0.85
        step = 26 if kind != "bowl" else 30
        x0 = cx - (count - 1) * step / 2
        for i in range(count):
            out.append(glyph(kind, x0 + i * step + j(), y + j(), scale, r()))
        y += 46
    if not out:  # m = 0 is a typed zero: barred cup, never absence
        out.append(glyph("zero-cup", cx, top + 10, 1.0))
    return "".join(out)


# ----------------------------------------------------------------- render ---

BOXES = {  # field -> (x, y, w, h); one topology for all three modes
    "s": (30, 30, 170, 400), "header": (220, 30, 200, 185),
    "k": (220, 235, 200, 195), "m": (440, 235, 125, 195),
    "o": (585, 30, 165, 185), "seal": (585, 235, 165, 195),
}
W, H = 780, 460


def render(act: Act, mode: str = "hybrid") -> str:
    if mode not in ("clay", "hybrid", "scan"):
        raise ValueError(mode)
    act.validate()
    rng = random.Random(act.seed())
    jitter = mode != "scan"
    j = (lambda a=5: rng.uniform(-a, a)) if jitter else (lambda a=5: 0)
    r = (lambda a=8: rng.uniform(-a, a)) if jitter else (lambda a=8: 0)
    ink = "#111111" if mode == "scan" else INK
    parts: list[str] = []

    if mode == "scan":
        parts.append(f'<rect width="{W}" height="{H}" fill="#ffffff"/>')
        parts.append(f'<rect x="40" y="40" width="700" height="380" rx="24" fill="#fff" stroke="{ink}" stroke-width="4"/>')
    else:
        parts.append(f'<rect x="18" y="18" width="744" height="424" rx="96" fill="{CLAY_BG}" stroke="{ink}" stroke-width="3"/>')

    # rulings
    if jitter:
        for x in (210, 430, 575):
            parts.append(f'<path d="M{x + j()},{26} Q{x + j(10)},230 {x + j()},{434}" fill="none" stroke="{ink}" stroke-width="2"/>')
        parts.append(f'<path d="M212,{228 + j()} Q390,{220 + j()} 573,{232 + j()}" fill="none" stroke="{ink}" stroke-width="2"/>')
        parts.append(f'<path d="M577,{228 + j()} Q665,{222 + j()} 752,{230 + j()}" fill="none" stroke="{ink}" stroke-width="2"/>')
    else:
        for x in (210, 430, 575):
            parts.append(f'<line x1="{x}" y1="40" x2="{x}" y2="420" stroke="{ink}" stroke-width="3"/>')
        parts.append(f'<line x1="210" y1="230" x2="740" y2="230" stroke="{ink}" stroke-width="3"/>')

    def field(name: str, inner: str) -> str:
        return f'<g data-field="{name}">{inner}</g>'

    # clay texture: faint hatch, decoration only — never a glyph (v2 rule 4)
    if mode != "scan":
        tex = []
        trng = random.Random(act.seed() ^ 0x7E57)
        for _ in range(90):
            x, y = trng.uniform(40, 740), trng.uniform(40, 420)
            tex.append(f'<line x1="{x:.0f}" y1="{y:.0f}" x2="{x + trng.uniform(6, 16):.0f}" '
                       f'y2="{y + trng.uniform(-2, 2):.0f}" stroke="{ink}" stroke-width="1" opacity="0.10"/>')
        parts.append(f'<g data-texture="clay">{"".join(tex)}</g>')

    # s — upright leaf (role orientation) + identity pits
    inner = glyph("leaf", 115 + j(), 170 + j(), 1.25, r(5), hatch=act.s_id % 5 + 1, ink=ink)
    if mode != "clay":
        inner += id_pits(act.s_id, 76, 300, ink)
    parts.append(field("s", inner))

    # header — relation, phase, stratum bar, axis squares, direction chevron
    ax = act.axes()
    inner = (glyph(RELATION_GLYPH[act.relation], 272 + j(), 92 + j(), 1.25, r(5), ink=ink)
             + glyph(PHASE_GLYPH[act.phase], 272 + j(), 168 + j(), 1.0, r(5), ink=ink)
             + glyph("chevron", 392 + j(), 168 + j(), 1, (0 if act.direction else 180) + r(5), ink=ink))
    # stratum bar under the relation glyph: enacted solid, reported half,
    # projected outline — the stratum is visible before any label is read
    if act.stratum == "enacted":
        inner += f'<rect x="244" y="124" width="56" height="7" fill="{ink}"/>'
    elif act.stratum == "reported":
        inner += (f'<rect x="244" y="124" width="28" height="7" fill="{ink}"/>'
                  f'<rect x="272" y="124" width="28" height="7" fill="none" stroke="{ink}" stroke-width="1.5"/>')
    else:
        inner += f'<rect x="244" y="124" width="56" height="7" fill="none" stroke="{ink}" stroke-width="1.5" stroke-dasharray="5 4"/>'
    # axis bits F S M O as filled/empty squares (v2: squares, not disks)
    for i, key in enumerate("FSMO"):
        cx = 330 + i * 30
        inner += (f'<rect data-glyph="axis-square" x="{cx - 8 + j(2):.0f}" y="{66 + j(2):.0f}" width="16" height="16" fill="{ink}"/>' if ax[key]
                  else f'<rect data-glyph="axis-square" x="{cx - 8 + j(2):.0f}" y="{66 + j(2):.0f}" width="16" height="16" fill="none" stroke="{ink}" stroke-width="2"/>')
    # coordinate value as tens crescents + unit cups, middle row
    tens, units = divmod(act.c, 10)
    for i in range(tens):
        inner += glyph("crescent", 322 + i * 26 + j(), 122 + j(), 0.8, r(), ink=ink)
    for i in range(units):
        inner += glyph("cup", 322 + i * 24 + j(), 196 + j(), 0.62, r(), ink=ink)
    parts.append(field("header", inner))

    # k — sideways leaf (role orientation) + unit tag
    inner = (glyph("leaf", 300 + j(), 330 + j(), 0.98, 90 + r(5), hatch=act.k_id % 5 + 1, ink=ink)
             + glyph("tag", 388 + j(), 330 + j(), 1, r(5), ink=ink))
    if mode != "clay":
        inner += id_pits(act.k_id, 254, 402, ink)
    parts.append(field("k", inner))

    # m — denomination glyphs
    parts.append(field("m", m_glyphs(act.m, 502, 292, rng, jitter)))

    # o — inverted leaf (role orientation) + identity pits
    inner = glyph("leaf", 667 + j(), 105 + j(), 1.0, 180 + r(5), hatch=act.o_id % 5 + 1, ink=ink)
    if mode != "clay":
        inner += id_pits(act.o_id, 628, 182, ink)
    parts.append(field("o", inner))

    # seal — pit field (hybrid/scan) or seal stamp + grant pits (clay)
    if mode == "clay":
        inner = glyph("sealstamp", 667 + j(), 315 + j(), 1.15, r(5), ink=ink)
        inner += id_pits(act.grant_id, 634, 372, ink) if act.grant_id else glyph("zero-cup", 667, 380, 0.8, 0, ink=ink)
    else:
        pits = encode_pits(act)
        cells = []
        for idx, b in enumerate(pits):
            cx, cy = 604 + (idx % 14) * 10.6, 268 + (idx // 14) * 10.6
            cells.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="3.6" fill="{ink}"/>' if b
                         else f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="3.6" fill="none" stroke="{ink}" stroke-width="1.1"/>')
        inner = "".join(cells)
    parts.append(field("seal", inner))

    # skeleton: lattice + fiducials + labels (hybrid), fiducials + labels (scan)
    if mode == "hybrid":
        for x in range(62, 760, 44):
            parts.append(f'<line x1="{x}" y1="26" x2="{x}" y2="434" stroke="{ACCENT}" stroke-width="1" stroke-dasharray="3 6" opacity="0.5"/>')
        for y in range(62, 450, 44):
            parts.append(f'<line x1="26" y1="{y}" x2="754" y2="{y}" stroke="{ACCENT}" stroke-width="1" stroke-dasharray="3 6" opacity="0.5"/>')
    if mode != "clay":
        for (x, y) in [(62, 62), (718, 62), (62, 398)]:   # 4th corner absent = orientation
            col = ACCENT if mode == "hybrid" else ink
            parts.append(f'<g data-glyph="fiducial"><rect x="{x - 16}" y="{y - 16}" width="32" height="32" fill="none" stroke="{col}" stroke-width="2.5"/>'
                         f'<rect x="{x - 6}" y="{y - 6}" width="12" height="12" fill="{col}"/></g>')
        labels = {"s": f"s · {act.s_name} #{act.s_id}",
                  "header": f"c{act.c} {act.verb} · {act.phase} · {act.stratum}",
                  "k": f"k · {act.k_name} {act.unit} #{act.k_id}",
                  "m": f"m · {act.m} {act.unit}",
                  "o": f"o · {act.o_name} #{act.o_id}",
                  "seal": f"seal · grant {act.grant_name or '—'} #{act.grant_id} · pits v{VERSION}"}
        for name, (x, y, w, h) in BOXES.items():
            parts.append(f'<text x="{x + 8}" y="{y + 18}" font-family="monospace" font-size="11.5" '
                         f'font-weight="bold" fill="{ACCENT if mode == "hybrid" else ink}">{labels[name]}</text>')

    title = f"{act.verb} c{act.c} {act.phase} {act.stratum} — {act.s_name} to {act.o_name}, {act.m} {act.unit} {act.k_name}"
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
            f'role="img" data-mode="{mode}" data-c="{act.c}">'
            f'<title>{title}</title><desc>Stream tablet experiment, {mode} rendering. '
            f'Proposal only, not adopted law.</desc>{"".join(parts)}</svg>')


# ------------------------------------------------------------------- demo ---

EXAMPLES = [
    Act("DISBURSE", 15, "instant", "enacted", "north-workshop", 101,
        "ada-machining-cell", 202, "steel-bar-4140", 301, "kg", 24, "G-17", 17),
    Act("GRANT", 12, "instant", "enacted", "morgen", 1,
        "ada-machining-cell", 202, "steel-bar-4140", 301, "kg", 100, "", 0),
    Act("NOTE", 74, "instant", "reported", "ada-machining-cell", 202,
        "north-workshop", 101, "question", 401, "text", 0, "", 0),
]


def build_demo() -> str:
    """Self-contained HTML fragment: act selector x mode selector."""
    panels, buttons = [], []
    for ai, act in enumerate(EXAMPLES):
        decoded = decode_pits(encode_pits(act))
        buttons.append(f'<button data-act="{ai}">{act.verb} c{act.c}</button>')
        for mode in ("clay", "hybrid", "scan"):
            svg = render(act, mode).replace(f'width="{W}"', 'width="100%"').replace(f'height="{H}"', "")
            panels.append(
                f'<div class="panel" id="p-{ai}-{mode}"><div class="frame">{svg}</div>'
                f'<div class="cap"><b>{act.verb} c{act.c}</b> · {act.phase} · {act.stratum} · '
                f's {act.s_name} #{act.s_id} → o {act.o_name} #{act.o_id} · '
                f'k {act.k_name} ({act.unit}) #{act.k_id} · m {act.m} · '
                f'grant {act.grant_name or "none"} #{act.grant_id}<br>'
                f'Pit-field decodes to: c{decoded["c"]} {decoded["phase"]} {decoded["stratum"]} '
                f's#{decoded["s_id"]} o#{decoded["o_id"]} k#{decoded["k_id"]} '
                f'm {decoded["m"]} grant#{decoded["grant_id"]} '
                f'(CRC ok, {decoded["pit_corrections"]} corrections)</div></div>')
    return f'''<style>
*{{box-sizing:border-box}}.w{{font-family:inherit;color:var(--hatch-widget-text);padding:6px}}
.eyebrow{{font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:var(--hatch-widget-muted);font-weight:700}}
h2{{margin:4px 0 2px;font-size:21px}}.sub{{color:var(--hatch-widget-muted);font-size:13px;line-height:1.45;margin-bottom:10px}}
.row{{display:flex;gap:6px;flex-wrap:wrap;margin-bottom:8px}}
button{{border:1px solid var(--hatch-widget-border);background:var(--hatch-widget-surface);color:var(--hatch-widget-text);border-radius:999px;padding:7px 12px;font:inherit;font-size:13px;font-weight:700;cursor:pointer}}
button.on{{background:var(--hatch-widget-accent);color:var(--hatch-widget-on-accent);border-color:var(--hatch-widget-accent)}}
.panel{{display:none}}.panel.on{{display:block}}
.frame{{border:1px solid var(--hatch-widget-border);border-radius:16px;overflow:hidden;background:{CLAY_BG}}}
.cap{{font-size:12.5px;line-height:1.55;margin-top:9px;color:var(--hatch-widget-muted)}}.cap b{{color:var(--hatch-widget-text)}}
.key{{display:flex;gap:6px;flex-wrap:wrap;margin-top:10px}}
.key span{{border:1px solid var(--hatch-widget-border);border-radius:999px;padding:4px 9px;font-size:11px;color:var(--hatch-widget-muted)}}
</style>
<div class="w">
<div class="eyebrow">Stream tablet generator · hybrid, built properly</div>
<h2>One topology, clay to scan</h2>
<div class="sub">Three made-up acts. Clay is the interface face; hybrid shows the skeleton — lattice, fiducials, labels, identity pits, machine pit-field; scan is the print/camera form. The pit-field really encodes the act: 91-bit payload, CRC-16, Hamming(7,4) with interleaving, 14×14 pits.</div>
<div class="row" id="acts">{''.join(buttons)}</div>
<div class="row" id="modes"><button data-mode="clay">Clay</button><button data-mode="hybrid">Hybrid</button><button data-mode="scan">Scan</button></div>
{''.join(panels)}
<div class="key"><span>leaf = named thing (orientation = role)</span><span>cup 1 · crescent 10 · disk 100 · bowl 1000</span><span>ring in · cross-disk is · tetra may · wedge to</span><span>eye sample · gate-open begin · gate-close end · diamond instant</span><span>chevron = direction</span><span>sealstamp = authority</span><span>compartment = field</span></div>
</div>
<script>
(function(){{
  var defaults={{act:0,mode:'hybrid'}};
  function render(st){{
    document.querySelectorAll('#acts button').forEach(function(b){{b.classList.toggle('on',+b.dataset.act===st.act);}});
    document.querySelectorAll('#modes button').forEach(function(b){{b.classList.toggle('on',b.dataset.mode===st.mode);}});
    document.querySelectorAll('.panel').forEach(function(p){{p.classList.toggle('on',p.id==='p-'+st.act+'-'+st.mode);}});
  }}
  var state=window.hatchWidget.getState(defaults); render(state);
  document.querySelectorAll('#acts button').forEach(function(b){{b.addEventListener('click',function(){{state={{act:+b.dataset.act,mode:state.mode}};window.hatchWidget.setState(state);render(state);}});}});
  document.querySelectorAll('#modes button').forEach(function(b){{b.addEventListener('click',function(){{state={{act:state.act,mode:b.dataset.mode}};window.hatchWidget.setState(state);render(state);}});}});
  window.addEventListener('hatch-widget-state',function(e){{state=e.detail.state;render(state);}});
}})();
</script>'''


def build_specimen() -> str:
    """Glyph vocabulary v2 specimen sheet, generated from the GLYPHS registry
    so the sheet can never drift from the code."""
    families: dict[str, list[str]] = {}
    for kind, (family, meaning, status, confusable) in GLYPHS.items():
        if kind in ("axis-square", "fiducial", "pit"):
            if kind == "axis-square":
                svg = ('<svg viewBox="0 0 90 90" width="90" height="90">'
                       f'<rect x="22" y="37" width="16" height="16" fill="{INK}"/>'
                       f'<rect x="52" y="37" width="16" height="16" fill="none" stroke="{INK}" stroke-width="2"/></svg>')
            elif kind == "fiducial":
                svg = ('<svg viewBox="0 0 90 90" width="90" height="90">'
                       f'<rect x="27" y="27" width="36" height="36" fill="none" stroke="{INK}" stroke-width="2.5"/>'
                       f'<rect x="39" y="39" width="12" height="12" fill="{INK}"/></svg>')
            else:
                svg = ('<svg viewBox="0 0 90 90" width="90" height="90">'
                       + "".join(f'<circle cx="{30 + (i % 3) * 15}" cy="{35 + (i // 3) * 15}" r="4" '
                                 + (f'fill="{INK}"/>' if i % 2 else f'fill="none" stroke="{INK}"/>')
                                 for i in range(6)) + "</svg>")
        else:
            scale = 0.85 if kind == "leaf" else 1.35
            svg = (f'<svg viewBox="0 0 90 90" width="90" height="90">'
                   f'{glyph(kind, 45, 45, scale)}</svg>')
        badge = ' <span class="badge">reserved</span>' if status == "reserved" else ""
        families.setdefault(family, []).append(
            f'<div class="card"><div class="g">{svg}</div>'
            f'<div class="name">{kind}{badge}</div>'
            f'<div class="mean">{meaning}</div>'
            f'<div class="conf">nearest confusion: {confusable}</div></div>')
    sections = "".join(
        f'<h3>{family}</h3><div class="grid">{"".join(cards)}</div>'
        for family, cards in families.items())
    return f'''<style>
*{{box-sizing:border-box}}.w{{font-family:inherit;color:var(--hatch-widget-text);padding:6px}}
.eyebrow{{font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:var(--hatch-widget-muted);font-weight:700}}
h2{{margin:4px 0 2px;font-size:21px}}h3{{margin:16px 0 8px;font-size:13px;letter-spacing:.14em;text-transform:uppercase;color:var(--hatch-widget-muted)}}
.sub{{color:var(--hatch-widget-muted);font-size:13px;line-height:1.5}}
.rules{{font-size:13px;line-height:1.6;margin:10px 0;padding-left:18px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:8px}}
.card{{border:1px solid var(--hatch-widget-border);border-radius:14px;padding:10px;background:{CLAY_BG};color:{INK}}}
.g{{display:flex;justify-content:center}}
.name{{font-weight:800;font-size:14px;margin-top:4px}}
.badge{{font-size:10px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;border:1px solid {ACCENT};color:{ACCENT};border-radius:999px;padding:1px 6px}}
.mean{{font-size:12.5px;line-height:1.45;margin-top:2px}}
.conf{{font-size:11px;line-height:1.4;color:#6b5a48;margin-top:5px}}
</style>
<div class="w">
<div class="eyebrow">Stream tablet · glyph vocabulary v2</div>
<h2>One glyph, one meaning</h2>
<div class="sub">Refined 2026-12-19. v1 overloaded four glyphs — disk meant 100 <i>and</i> instant, bowl meant 1000 <i>and</i> end <i>and</i> seal, ring meant in <i>and</i> sample <i>and</i> fiducial <i>and</i> zero, cup meant 1 <i>and</i> begin. Context disambiguated, but a reader (or scanner) should never need context to know what family a sign belongs to.</div>
<ul class="rules">
<li><b>One glyph, one meaning</b>, everywhere on the tablet.</li>
<li><b>Shape family = category:</b> relations are enclosed signs, quantities are tokens, phases are temporal marks, identity is the leaf, machine marks are square/pit forms.</li>
<li><b>Silhouettes survive</b> small size, slight rotation, one-colour print. No meaning rests on hatch count, size alone, or colour.</li>
<li><b>Decoration is texture, never a glyph.</b> Every sign on the surface means something; density must not invent false signs.</li>
</ul>
{sections}
<div class="sub" style="margin-top:14px">Also new in v2: leaf orientation carries role (s upright, o inverted, k sideways) as redundant coding; the stratum bar under the relation glyph (enacted solid, reported half, projected dashed outline); axis bits as squares; square fiducials. Reserved glyphs are drawn but not yet rendered on tablets — absence, pending and explicit-open need owner decisions before they enter the surface.</div>
</div>'''


# -------------------------------------------------------------------- CLI ---

def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)

    rp = sub.add_parser("render", help="render one act as SVG")
    rp.add_argument("--verb", default="DISBURSE")
    rp.add_argument("--c", type=int, default=None)
    rp.add_argument("--phase", default="instant", choices=list(PHASES))
    rp.add_argument("--stratum", default="enacted", choices=list(STRATA))
    rp.add_argument("--s", default="north-workshop"); rp.add_argument("--s-id", type=int, default=101)
    rp.add_argument("--o", default="ada-machining-cell"); rp.add_argument("--o-id", type=int, default=202)
    rp.add_argument("--k", default="steel-bar-4140"); rp.add_argument("--k-id", type=int, default=301)
    rp.add_argument("--unit", default="kg"); rp.add_argument("--m", type=int, default=24)
    rp.add_argument("--grant", default="G-17"); rp.add_argument("--grant-id", type=int, default=17)
    rp.add_argument("--mode", default="hybrid", choices=["clay", "hybrid", "scan"])
    rp.add_argument("-o", "--out", default="-")

    dp = sub.add_parser("demo", help="write demo + specimen HTML fragments + example SVGs")
    dp.add_argument("--dir", default=".")

    ep = sub.add_parser("encode", help="print the 196-pit field for the default act")
    ep.add_argument("--example", type=int, default=0)

    xp = sub.add_parser("decode", help="decode a 196-character 0/1 pit string")
    xp.add_argument("pits")

    args = ap.parse_args(argv)
    if args.cmd == "render":
        c = args.c if args.c is not None else VERBS.get(args.verb.upper())
        if c is None:
            ap.error(f"unknown verb {args.verb}; pass --c")
        act = Act(args.verb.upper(), c, args.phase, args.stratum, args.s, args.s_id,
                  args.o, args.o_id, args.k, args.k_id, args.unit, args.m,
                  args.grant, args.grant_id)
        svg = render(act, args.mode)
        if args.out == "-":
            print(svg)
        else:
            pathlib.Path(args.out).write_text(svg)
            print(f"wrote {args.out} ({len(svg)} bytes, {args.mode})")
    elif args.cmd == "demo":
        d = pathlib.Path(args.dir)
        (d / "examples").mkdir(parents=True, exist_ok=True)
        (d / "demo.html").write_text(build_demo())
        (d / "specimen.html").write_text(build_specimen())
        for act in EXAMPLES:
            for mode in ("clay", "hybrid", "scan"):
                (d / "examples" / f"{act.verb.lower()}-c{act.c}-{mode}.svg").write_text(render(act, mode))
        print(f"wrote {d/'demo.html'} and {len(EXAMPLES)*3} example SVGs")
    elif args.cmd == "encode":
        print("".join(str(b) for b in encode_pits(EXAMPLES[args.example])))
    elif args.cmd == "decode":
        pits = [int(ch) for ch in args.pits.strip() if ch in "01"]
        print(json.dumps(decode_pits(pits), indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
