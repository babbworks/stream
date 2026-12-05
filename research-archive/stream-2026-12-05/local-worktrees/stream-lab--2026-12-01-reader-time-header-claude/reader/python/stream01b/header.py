"""The v0.1b header: 30 bits written as 5 symbols (T1), time-header layout (lab experiment).

Short header, most significant first: change 1 · c 7 · extended 1 · opens 1 · closes 1 ·
roles 4 (s o k m) · estimate 1 · delta 12 · parity 2 (A = XOR of even-indexed data bits,
B = XOR of odd-indexed, over the 28 data bits). A delta above 4095 needs the extended header.

Extended header, 11 symbols: the 5 above, 4 symbols of absence codes and index, 1 symbol of
delta bits 12-17, and an XOR fold of the first 10. Delta range 0-262,143 units.
"""
from dataclasses import dataclass

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_"
INDEX = {ch: i for i, ch in enumerate(ALPHABET)}
SHORT_DELTA_BITS = 12
DELTA_BITS = 18                      # with the extended header
SHORT_MAX = (1 << SHORT_DELTA_BITS) - 1
PHASES = {"sample": (0, 0), "begin": (1, 0), "end": (0, 1), "instant": (1, 1)}
PHASE_NAMES = {v: k for k, v in PHASES.items()}


class HeaderError(Exception):
    def __init__(self, code: int, reason: str):
        super().__init__(reason)
        self.code = code


ABSENCE = {0: "present", 1: "not-yet", 2: "unknown", 3: "withheld", 4: "not-applicable",
           5: "refused", 6: "ambiguous", 7: "reserved"}
ABSENCE_CODE = {v: k for k, v in ABSENCE.items()}


@dataclass(frozen=True)
class Header:
    c: int
    phase: str = "instant"
    roles: tuple = (0, 0, 0, 0)       # subject, object, kind, measure present?
    estimate: int = 0
    delta: int = 0
    change: int = 0
    extended: int = 0
    absence: tuple = (0, 0, 0, 0)     # extended header: absence code per role
    index: int = 0                    # extended header: object/kind index (12 bits)

    # bit views of c
    @property
    def F(self): return self.c >> 6 & 1
    @property
    def S(self): return self.c >> 5 & 1
    @property
    def M(self): return self.c >> 4 & 1
    @property
    def O(self): return self.c >> 3 & 1
    @property
    def R(self): return self.c >> 1 & 3
    @property
    def D(self): return self.c & 1


def _bits(h: Header) -> list:
    if not 0 <= h.c < 128:
        raise HeaderError(300, "position out of range")
    if not 0 <= h.delta < (1 << DELTA_BITS):
        raise HeaderError(302, "time delta overflow")
    if h.delta > SHORT_MAX and not h.extended:
        raise HeaderError(302, "time delta needs the extended header")
    opens, closes = PHASES[h.phase]
    fields = [(h.change, 1), (h.c, 7), (h.extended, 1), (opens, 1), (closes, 1)]
    fields += [(r, 1) for r in h.roles]
    fields += [(h.estimate, 1), (h.delta & SHORT_MAX, SHORT_DELTA_BITS)]
    out = []
    for value, width in fields:
        out += [(value >> (width - 1 - i)) & 1 for i in range(width)]
    assert len(out) == 28
    return out + _check(out)


def _check(bits28: list) -> list:
    even = 0
    odd = 0
    for i, b in enumerate(bits28):
        if i % 2 == 0:
            even ^= b
        else:
            odd ^= b
    return [even, odd]


def _symbols(bits):
    return [int("".join(map(str, bits[i:i + 6])), 2) for i in range(0, len(bits), 6)]


def encode(h: Header) -> str:
    bits = _bits(h)
    groups = _symbols(bits)
    if h.extended:
        ext = []
        for code in h.absence:
            if not 0 <= code <= 7:
                raise HeaderError(301, "absence code out of range")
            ext += [(code >> (2 - i)) & 1 for i in range(3)]
        if not 0 <= h.index < 4096:
            raise HeaderError(300, "index out of range")
        ext += [(h.index >> (11 - i)) & 1 for i in range(12)]
        groups += _symbols(ext)                     # 4 more symbols (24 bits)
        groups.append(h.delta >> SHORT_DELTA_BITS)  # 1 symbol: delta bits 12-17
        check = 0
        for g in groups:
            check ^= g
        groups.append(check)                        # 11th symbol: XOR fold of the first 10
    return "".join(ALPHABET[g] for g in groups)


def header_length(text: str) -> int:
    """5 or 10, read from the extended-follows bit of the first two symbols."""
    if len(text) < 2 or text[1] not in INDEX:
        return 5
    return 11 if (INDEX[text[1]] >> 3) & 1 else 5


def decode(text: str) -> Header:
    if len(text) not in (5, 11) or any(ch not in INDEX for ch in text):
        raise HeaderError(300, "header must be 5 or 11 symbols of the T1 alphabet")
    bits = []
    for ch in text[:5]:
        v = INDEX[ch]
        bits += [(v >> (5 - i)) & 1 for i in range(6)]
    body = bits
    if _check(bits[:28]) != bits[28:30]:
        raise HeaderError(300, "header parity check failed")

    def take(start, width):
        v = 0
        for b in body[start:start + width]:
            v = v << 1 | b
        return v

    extended = take(8, 1)
    absence = (0, 0, 0, 0)
    index = 0
    if extended:
        if len(text) != 11:
            raise HeaderError(300, "extended header needs 11 symbols")
        groups = [INDEX[ch] for ch in text]
        check = 0
        for g in groups[:10]:
            check ^= g
        if check != groups[10]:
            raise HeaderError(300, "extended header check failed")
        ext = []
        for g in groups[5:9]:
            ext += [(g >> (5 - i)) & 1 for i in range(6)]
        absence = tuple(ext[i * 3] << 2 | ext[i * 3 + 1] << 1 | ext[i * 3 + 2] for i in range(4))
        if 7 in absence:
            raise HeaderError(301, "reserved absence code 7")
        for a in range(12, 24):
            index = index << 1 | ext[a]
    elif len(text) != 5:
        raise HeaderError(300, "short header is 5 symbols")
    return Header(
        change=take(0, 1), c=take(1, 7), extended=extended,
        phase=PHASE_NAMES[(take(9, 1), take(10, 1))],
        roles=tuple(body[11:15]), estimate=take(15, 1), delta=take(16, SHORT_DELTA_BITS) | (INDEX[text[9]] << SHORT_DELTA_BITS if extended else 0),
        absence=absence, index=index,
    )


def position(F, S, M, O, R, D) -> int:
    return 64 * F + 32 * S + 16 * M + 8 * O + 2 * R + D
