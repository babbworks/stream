"""Generate kernel/v0.1c/vectors/wire-v0.1c.jsonl from the reference codec.

    python3 -I kernel/v0.1c/wire/make_vectors.py

Every vector holds its logical items, the exact bytes (hex) and the resolved
entries; error vectors hold bytes and the expected refusal code.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import stream_wire as w  # noqa: E402

K = "11" * 32
P = "00" * 32
GEN = {"c": 0, "phase": "instant", "est": False, "roles": "",
       "extras": {"rec": {"new": True}, "genesis": {"clock": "utc", "log": "ops", "policy": "22" * 32,
                                                    "seed": "33" * 32, "roots": ["owner"], "time-unit": "s", "tz": "UTC"}}}
OWNER = {"reg": 8}          # the first birth after the 8 seed kinds: GENESIS 1.0.rec


def head(*rest):
    return [{"control": "preamble", "kernel": K}, {"control": "segment", "prev": P},
            {"entry": [GEN]}, {"control": "anchor", "t": 1796630400, "rec": OWNER}] + list(rest)


OK = []

OK.append(("W01", "GENESIS alone, sealed", head({"control": "seal"})))

# alice is born as a grant holder; book ops and book acme born by first mention
OK.append(("W02", "Grant, pending payment under it, settlement as a 3-byte move record (sigma)", head(
    {"entry": [{"c": 44, "phase": "instant", "est": False, "roles": "sokm",
                "carry": {"s": {"new": True}, "o": {"new": True}, "k": ["pull"], "m": {"steps": 50000}},
                "extras": {"rec": OWNER, "uses": 3}}]},
    {"entry": [{"c": 62, "phase": "instant", "est": False, "roles": "sokm",
                "carry": {"s": {"reg": 10}, "o": {"new": True}, "k": {"new": True}, "m": {"steps": 12000}},
                "t": 60, "links": [{"kind": "under", "back": 1}], "extras": {"rec": {"reg": 9}, "step": 2}}]},
    {"entry": [{"move": ["sigma"], "cites": 1, "t": 30}]},
    {"control": "seal"})))

OK.append(("W03", "Meter readings in a batch: context states cell, phase, subject, object, kind, recorder and cadence; each reading is a lead byte and its value", head(
    {"entry": [{"c": 2, "phase": "instant", "est": False, "roles": "sok",
                "carry": {"s": {"new": True}, "o": {"new": True}, "k": {"new": True}}, "extras": {"rec": OWNER}}]},
    {"control": "batch", "context": {"c": 98, "phase": "sample", "est": False, "roles": "sokm",
                                      "s": {"reg": 9}, "o": {"reg": 10}, "k": {"reg": 11}, "rec": OWNER, "cadence": 900}},
    {"entry": [{"carry": {"m": {"dec": 1240, "scale": 2}}}]},
    {"entry": [{"carry": {"m": {"dec": 1251, "scale": 2}}}]},
    {"entry": [{"carry": {"m": {"dec": 1263, "scale": 2}}}]},
    {"control": "close"},
    {"control": "seal"})))

OK.append(("W04", "Compound entry: a reported claim of an amount owed (world-sign-to, fact) carrying a possible transfer; the second fact inherits the slots and carries its own header", head(
    {"entry": [{"c": 94 - 16, "phase": "instant", "est": False, "roles": "sokm",
                "carry": {"s": {"new": True}, "o": {"new": True}, "k": {"new": True}, "m": {"steps": 400}},
                "extras": {"rec": OWNER, "src": OWNER}},
               {"c": 62, "phase": "instant", "est": False, "roles": "sokm", "carry": {}}]},
    {"control": "seal"})))

OK.append(("W05", "Birth and label in one entry: fact 1 labels the subject born in fact 0 (reference back 0, fact 0, role s)", head(
    {"entry": [{"c": 2, "phase": "instant", "est": False, "roles": "sok",
                "carry": {"s": {"new": True}, "o": {"new": True}, "k": {"new": True}}, "extras": {"rec": OWNER}},
               {"c": 2, "phase": "instant", "est": False, "roles": "sokm",
                "carry": {"s": {"back": 0, "fact": 0, "role": "s"}, "o": {"new": True}, "k": {"new": True},
                          "m": {"str": "crate"}}}]},
    {"control": "seal"})))

OK.append(("W06", "Batch back-reference: line 2 uses the thing born on line 1 (reference back 1)", head(
    {"control": "batch", "context": {"rec": OWNER}},
    {"entry": [{"c": 2, "phase": "instant", "est": False, "roles": "sok",
                "carry": {"s": {"new": True}, "o": {"new": True}, "k": {"new": True}}}]},
    {"entry": [{"c": 0, "phase": "instant", "est": False, "roles": "so",
                "carry": {"s": {"back": 1, "fact": 0, "role": "s"}, "o": {"reg": 8}}}]},
    {"control": "close"},
    {"control": "seal"})))

OK.append(("W07", "Reversal as a move record (mu) with a reason", head(
    {"entry": [{"c": 46, "phase": "instant", "est": False, "roles": "sokm",
                "carry": {"s": {"new": True}, "o": {"new": True}, "k": {"new": True}, "m": {"steps": 1000}},
                "extras": {"rec": OWNER}}]},
    {"entry": [{"move": ["mu"], "cites": 1, "extras": {"reason": "duplicate"}}]},
    {"control": "seal"})))

OK.append(("W08", "Peer pin and a peer evidence reference", head(
    {"control": "peer", "log": "44" * 32, "chain": "55" * 32},
    {"entry": [{"c": 110, "phase": "instant", "est": False, "roles": "sokm",
                "carry": {"s": {"new": True}, "o": {"new": True}, "k": {"new": True}, "m": {"steps": 12000}},
                "links": [{"kind": "peer", "peer": 0, "pos": 4}], "extras": {"rec": OWNER, "src": OWNER}}]},
    {"control": "seal"})))

OK.append(("W09", "Bind, refusal journal, a second segment citing the chain", head(
    {"control": "bind", "pack": "66" * 32, "rec": OWNER},
    {"control": "refusal", "pos": 2, "digest": "77" * 32, "code": 705},
    {"control": "seal"})))


def hexs(b):
    return b.hex()


def with_second_segment(items):
    data = w.encode(items)
    _, _, _ = w.read_log(data)
    its, _, _ = w.read_log(data)
    chain = its[-1]["chain"]
    more = items + [{"control": "segment", "prev": chain},
                    {"entry": [{"c": 0, "phase": "instant", "est": False, "roles": "so",
                                "carry": {"s": {"reg": 8}, "o": {"reg": 8}}, "extras": {"rec": OWNER}}]},
                    {"control": "seal"}]
    return more


ERR = []


def err(i, note, data, code):
    ERR.append({"id": i, "note": note, "hex": data.hex(), "expect": {"code": code}})


def main():
    out = []
    for vid, note, items in OK:
        if vid == "W09":
            items = with_second_segment(items)
        data = w.encode(items)
        its, entries, register = w.read_log(data)
        out.append({"id": vid, "note": note, "items": items, "hex": hexs(data), "bytes": len(data),
                    "entries": entries, "register_size": len(register), "chain": its[-1]["chain"]})
    base = w.encode(head({"control": "seal"}))
    pre = w.encode(head())
    err("E01", "non-minimal varint (time 0 written as 0x80 0x00)",
        pre + bytes([0x80 | w.F_H | w.F_T, 2, 0b11000000, 0x80, 0x00]), 120)
    err("E02", "reserved header bit set", pre + bytes([0x80 | w.F_H, 2, 0b11000001]), 122)
    err("E03", "a move record with a header", pre + bytes([0x80 | w.F_H | w.F_M, 2, 0b11000000, 4, 1]), 124)
    err("E04", "no header outside a batch", pre + bytes([0x80]), 123)
    err("E05", "back-reference outside a batch",
        pre + bytes([0x80 | w.F_H | w.F_V, 0, 0b11011000, 0b1100]) + w.enc_ref({"back": 1, "fact": 0, "role": "s"}) + w.enc_ref({"reg": 8}), 125)
    bad = bytearray(base)
    bad[-40] ^= 1
    err("E06", "seal hash does not match the segment", bytes(bad), 202)
    err("E07", "a batch is open at the seal", pre + bytes([w.CONTROL["batch"], 0]) + base[-65:], 127)
    err("E08", "settle (sigma) cites a committed entry",
        pre + bytes([0x80 | w.F_M, 4, 1]), 602)
    err("E09", "unknown control code", pre + bytes([0x3F]), 121)
    err("E10", "missing preamble", base[38:], 110)
    err("E11", "zero quantity on a transfer",
        pre + bytes([0x80 | w.F_H, 62, 0b11000010]) + w.uvarint(0), 710)
    for e in ERR:
        try:
            w.read_log(bytes.fromhex(e["hex"]))
            raise SystemExit(f"{e['id']} did not fail")
        except w.WireError as x:
            if x.code != e["expect"]["code"]:
                raise SystemExit(f"{e['id']}: expected {e['expect']['code']}, got {x.code} ({x})")
    path = HERE.parent / "vectors" / "wire-v0.1c.jsonl"
    with path.open("w", encoding="utf-8") as f:
        for v in out + ERR:
            f.write(json.dumps(v, sort_keys=True, ensure_ascii=False) + "\n")
    for v in out:
        print(v["id"], v["bytes"], "bytes;", [len(bytes.fromhex(v["hex"]))])
    print(len(out), "ok vectors,", len(ERR), "error vectors ->", path.relative_to(HERE.parents[2]))


if __name__ == "__main__":
    main()
