"""v0.1b time header, option C: 12-bit delta + 2 parity bits in the short header;
the extended header gains one symbol that carries 6 more delta bits (18 in all).

Standard library only. Checks round trips, how well the two parity bits detect damage,
and what each option costs in bytes under an exponential-gap model.
Parity follows the reader's header._check: bit A = XOR of even-indexed data bits,
bit B = XOR of odd-indexed data bits, over the 28 data bits, index 0 = most significant.
"""
import itertools, json, math, random

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_"
INDEX = {c: i for i, c in enumerate(ALPHABET)}
ANCHOR_BYTES = len("STREAM/1 time t=") + 10 + 1      # a time-anchor line, 10-digit seconds, LF


def bits_of(value, width):
    return [(value >> (width - 1 - i)) & 1 for i in range(width)]


def parity(data28):
    a = b = 0
    for i, bit in enumerate(data28):
        if i % 2 == 0: a ^= bit
        else: b ^= bit
    return [a, b]


def encode_short(change, c, ext, opens, closes, roles, estimate, delta12):
    assert 0 <= delta12 < 4096
    data = bits_of(change, 1) + bits_of(c, 7) + [ext, opens, closes] + list(roles) + [estimate] + bits_of(delta12, 12)
    assert len(data) == 28
    return data + parity(data)


def to_symbols(bits):
    return "".join(ALPHABET[int("".join(map(str, bits[i:i + 6])), 2)] for i in range(0, len(bits), 6))


def from_symbols(text):
    out = []
    for ch in text:
        out += bits_of(INDEX[ch], 6)
    return out


def short_ok(bits30):
    return parity(bits30[:28]) == bits30[28:]


def ext_encode(short_text, ext_data24, delta_hi6):
    groups = [INDEX[c] for c in short_text] + [int("".join(map(str, ext_data24[i:i + 6])), 2) for i in range(0, 24, 6)] + [delta_hi6]
    fold = 0
    for g in groups: fold ^= g
    return "".join(ALPHABET[g] for g in groups + [fold])


def ext_ok(text):
    g = [INDEX[c] for c in text]
    fold = 0
    for x in g[:-1]: fold ^= x
    return fold == g[-1]


def main():
    rng = random.Random(1)
    out = {}
    # 1. round trip and parity on random short headers
    n = 20000
    for _ in range(n):
        h = encode_short(rng.getrandbits(1), rng.getrandbits(7), rng.getrandbits(1), rng.getrandbits(1), rng.getrandbits(1),
                         [rng.getrandbits(1) for _ in range(4)], rng.getrandbits(1), rng.getrandbits(12))
        t = to_symbols(h)
        assert len(t) == 5 and from_symbols(t) == h and short_ok(h)
    out["short_round_trips"] = n
    # 2. detection, exhaustive over one sample header (parity detection does not depend on the data)
    base = encode_short(1, 77, 0, 1, 1, [1, 0, 1, 0], 0, 3000)
    def flip(bits, idx):
        b = list(bits)
        for i in idx: b[i] ^= 1
        return b
    single = sum(not short_ok(flip(base, [i])) for i in range(30))
    pairs = list(itertools.combinations(range(30), 2))
    double = sum(not short_ok(flip(base, p)) for p in pairs)
    sym_total = sym_det = 0
    for s in range(5):
        for v in range(64):
            if v == int("".join(map(str, base[6 * s:6 * s + 6])), 2): continue
            b = list(base); b[6 * s:6 * s + 6] = bits_of(v, 6)
            sym_total += 1; sym_det += not short_ok(b)
    out["detect"] = {"single_bit": f"{single}/30", "two_bits": f"{double}/{len(pairs)} = {double/len(pairs):.4f}",
                     "random_symbol": f"{sym_det}/{sym_total} = {sym_det/sym_total:.4f}"}
    # 3. extended header (11 symbols): the XOR fold detects every single-symbol change
    short_text = to_symbols(base)
    e = ext_encode(short_text, [rng.getrandbits(1) for _ in range(24)], 5)
    assert len(e) == 11 and ext_ok(e)
    miss = 0
    for pos in range(11):
        for ch in ALPHABET:
            if ch == e[pos]: continue
            miss += ext_ok(e[:pos] + ch + e[pos + 1:])
    out["extended_single_symbol_misses"] = miss
    # 4. delta ranges and cost per entry (exponential gaps, 1 s unit)
    r12, r14, r18 = 2 ** 12 - 1, 2 ** 14 - 1, 2 ** 18 - 1
    out["ranges_units"] = {"12": r12, "14": r14, "18": r18}
    rows = []
    for name, mu in [("5 min", 300), ("15 min", 900), ("30 min", 1800), ("1 h", 3600), ("6 h", 21600), ("1 day", 86400)]:
        p12, p14, p18 = (math.exp(-r / mu) for r in (r12, r14, r18))
        a = p14 * ANCHOR_BYTES                              # 14 bits, no check
        b = p12 * ANCHOR_BYTES                              # 12 bits + parity, anchors only
        c = (p12 - p18) * 6 + p18 * ANCHOR_BYTES            # 12 + parity, long gaps use the extended header (6 extra symbols)
        rows.append({"mean_gap": name, "A_14bit_no_check": round(a, 3), "B_12bit_parity_anchor": round(b, 3), "C_12bit_parity_ext18": round(c, 3)})
    out["bytes_per_entry"] = rows
    out["anchor_bytes"] = ANCHOR_BYTES
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
