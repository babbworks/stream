"""Generate kernel/v0.1c/vectors/wire-v0.1c.jsonl from the reference codec (spec v0.1c round 2).

    python3 -I kernel/v0.1c/wire/make_vectors.py

Every vector holds its logical items, the exact bytes (hex), the resolved entries and
the spec elements it covers; error vectors hold bytes and the expected refusal code.
Round 2 follows proposals P1-P10 of spec/versions/v0.1c.md section 11.2 (not yet decided).
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import stream_wire as w  # noqa: E402

K = "11" * 32
P = "00" * 32
LOG, OWNER = {"reg": 13}, {"reg": 14}          # GENESIS births the log at 1.0.s and the root recorder at 1.0.rec
TIME, PACK, PEER = {"reg": 8}, {"reg": 9}, {"reg": 10}
GEN = {"c": 0, "phase": "instant", "est": False, "roles": "s", "carry": {"s": {"new": True}},
       "extras": {"rec": {"new": True}, "genesis": {"clock": "utc", "log": "ops", "policy": "22" * 32,
                                                    "seed": "33" * 32, "roots": ["owner"], "time-unit": "s", "tz": "UTC"}}}


def book(prop, m, rec=OWNER, extra=None):
    """A bookkeeping entry (P1): an `is` fact on the log, k a kernel property."""
    x = {"rec": rec}
    x.update(extra or {})
    return {"entry": [{"c": 34, "phase": "instant", "est": False, "roles": "skm",
                       "carry": {"s": LOG, "k": prop, "m": m}, "extras": x}]}


def head(*rest):
    return [{"control": "preamble", "kernel": K}, {"control": "segment", "prev": P},
            {"entry": [GEN]}, book(TIME, {"int": 1796630400})] + list(rest)


OK = []
COMMON = ["v01c-control-records", "v01c-lead-byte", "v01c-seal-chain", "v01c-kernel-genesis", "v01c-bookkeeping-entries"]

OK.append(("W01", "GENESIS (births the log at 1.0.s) and a time anchor entry, sealed", COMMON, head({"control": "seal"})))

OK.append(("W02", "Grant, pending payment under it, settlement as a 4-byte move record (sigma)",
           COMMON + ["v01c-move-record", "v01c-units-steps", "d-070"], head(
    {"entry": [{"c": 44, "phase": "instant", "est": False, "roles": "sokm",
                "carry": {"s": {"new": True}, "o": {"new": True}, "k": ["pull"], "m": {"steps": 50000}},
                "extras": {"rec": OWNER, "uses": 3}}]},
    {"entry": [{"c": 62, "phase": "instant", "est": False, "roles": "sokm",
                "carry": {"s": {"reg": 16}, "o": {"new": True}, "k": {"new": True}, "m": {"steps": 12000}},
                "t": 60, "links": [{"kind": "under", "back": 1}], "extras": {"rec": {"reg": 15}, "step": 2}}]},
    {"entry": [{"move": ["sigma"], "cites": 1, "t": 30}]},
    {"control": "seal"})))

OK.append(("W03", "Meter readings under a context entry: each reading names context 0 and carries only its value; time from the context's cadence",
           COMMON + ["v01c-context-entry", "v01c-context-ref", "v01c-context-scope", "v01c-default-mask", "d-064", "d-065"], head(
    {"entry": [{"c": 2, "phase": "instant", "est": False, "roles": "sok",
                "carry": {"s": {"new": True}, "o": {"new": True}, "k": {"new": True}}, "extras": {"rec": OWNER}}]},
    {"entry": [{"c": 98, "phase": "sample", "est": False, "roles": "sokm",
                "carry": {"s": {"reg": 15}, "o": {"reg": 16}, "k": {"reg": 17}},
                "extras": {"rec": OWNER, "context": {"mask": "m", "cadence": 900}}}]},
    {"entry": [{"context": 0, "carry": {"m": {"dec": 1240, "scale": 2}}}]},
    {"entry": [{"context": 0, "carry": {"m": {"dec": 1251, "scale": 2}}}]},
    {"entry": [{"context": 0, "carry": {"m": {"dec": 1263, "scale": 2}}}]},
    {"control": "seal"})))

OK.append(("W04", "Compound entry: a reported claim of an amount owed carrying a possible transfer; the second fact inherits the values and carries its own header",
           COMMON + ["v01c-compound-groups", "v01c-inheritance"], head(
    {"entry": [{"c": 78, "phase": "instant", "est": False, "roles": "sokm",
                "carry": {"s": {"new": True}, "o": {"new": True}, "k": {"new": True}, "m": {"steps": 400}},
                "extras": {"rec": OWNER, "src": OWNER}},
               {"c": 62, "phase": "instant", "est": False, "roles": "sokm", "carry": {}}]},
    {"control": "seal"})))

OK.append(("W05", "Birth and label in one entry: fact 1 labels the subject born in fact 0 (reference back 0, fact 0, role s)",
           COMMON + ["v01c-refs", "v01c-register"], head(
    {"entry": [{"c": 2, "phase": "instant", "est": False, "roles": "sok",
                "carry": {"s": {"new": True}, "o": {"new": True}, "k": {"new": True}}, "extras": {"rec": OWNER}},
               {"c": 2, "phase": "instant", "est": False, "roles": "sokm",
                "carry": {"s": {"back": 0, "fact": 0, "role": "s"}, "o": {"new": True}, "k": {"new": True},
                          "m": {"str": "crate"}}}]},
    {"control": "seal"})))

OK.append(("W06", "All-or-nothing batch (mode 0) with a back-reference: line 2 uses the thing born on line 1",
           COMMON + ["v01c-batches", "v01c-refs", "d-048"], head(
    {"control": "batch", "mode": 0},
    {"entry": [{"c": 2, "phase": "instant", "est": False, "roles": "sok",
                "carry": {"s": {"new": True}, "o": {"new": True}, "k": {"new": True}}, "extras": {"rec": OWNER}}]},
    {"entry": [{"c": 0, "phase": "instant", "est": False, "roles": "so",
                "carry": {"s": {"back": 1, "fact": 0, "role": "s"}, "o": OWNER}, "extras": {"rec": OWNER}}]},
    {"control": "close"},
    {"control": "seal"})))

OK.append(("W07", "Reversal as a move record (mu) with a reason", COMMON + ["v01c-move-record"], head(
    {"entry": [{"c": 46, "phase": "instant", "est": False, "roles": "sokm",
                "carry": {"s": {"new": True}, "o": {"new": True}, "k": {"new": True}, "m": {"steps": 1000}},
                "extras": {"rec": OWNER}}]},
    {"entry": [{"move": ["mu"], "cites": 1, "extras": {"reason": "duplicate"}}]},
    {"control": "seal"})))

OK.append(("W08", "Peer pin entry and a peer evidence reference", COMMON, head(
    book(PEER, {"hash2": ["44" * 32, "55" * 32]}),
    {"entry": [{"c": 110, "phase": "instant", "est": False, "roles": "sokm",
                "carry": {"s": {"new": True}, "o": {"new": True}, "k": {"new": True}, "m": {"steps": 12000}},
                "links": [{"kind": "peer", "peer": 0, "pos": 4}], "extras": {"rec": OWNER, "src": OWNER}}]},
    {"control": "seal"})))

OK.append(("W09", "Bind entry, refusal journal, a second segment citing the chain", COMMON, head(
    book(PACK, {"hash": "66" * 32}),
    {"control": "refusal", "pos": 2, "digest": "77" * 32, "code": 705},
    {"control": "seal"})))

lines = [{"c": 62, "phase": "instant", "est": False, "roles": "sokm",
          "carry": {"s": {"new": True}, "o": {"new": True}, "k": {"new": True}, "m": {"steps": 100}}, "extras": {"rec": OWNER}}]
lines += [{"carry": {"m": {"steps": 100 + i}}} for i in range(1, 17)]
OK.append(("W10", "A 17-fact compound entry (no fixed limit) and a link to its fact 16 (escaped fact index)",
           COMMON + ["v01c-compound-groups", "v01c-link-byte", "d-066"], head(
    {"entry": lines},
    {"entry": [{"c": 2, "phase": "instant", "est": False, "roles": "so", "carry": {"s": OWNER, "o": LOG},
                "links": [{"kind": "cites", "back": 1, "fact": 16}], "extras": {"rec": OWNER}}]},
    {"control": "seal"})))

OK.append(("W11", "Each-on-its-own batch (mode 1); a delegated grant and its amendment (adjust, cites)",
           COMMON + ["v01c-batches", "v01c-grant-amendment", "v01c-deference", "v01c-extras-13-14", "d-067", "d-069"], head(
    {"control": "batch", "mode": 1},
    {"entry": [{"c": 44, "phase": "instant", "est": False, "roles": "sokm",
                "carry": {"s": {"new": True}, "o": {"new": True}, "k": ["record", "grant"], "m": {"steps": 900}},
                "extras": {"rec": OWNER, "uses": 10, "delegated": True}}]},
    {"entry": [{"c": 44, "phase": "instant", "est": False, "roles": "sokm",
                "carry": {"s": {"back": 1, "fact": 0, "role": "s"}, "o": {"back": 1, "fact": 0, "role": "o"},
                          "k": ["record"], "m": {"steps": 500}},
                "links": [{"kind": "cites", "back": 1}], "extras": {"rec": OWNER, "adjust": True}}]},
    {"control": "close"},
    {"control": "seal"})))

OK.append(("W12", "Births that name their kind (P11): a book of the seed kind outside, and a new kind born with its first member",
           COMMON + ["v01c-birth-kinds", "v01c-register"], head(
    {"entry": [{"c": 6, "phase": "instant", "est": False, "roles": "sokm",
                "carry": {"s": {"new": True, "kind": 11}, "o": {"new": True, "kind": 4}, "k": {"new": True, "kind": 6},
                          "m": {"steps": 50000}}, "extras": {"rec": OWNER, "step": 2}}]},
    {"entry": [{"c": 0, "phase": "instant", "est": False, "roles": "so",
                "carry": {"s": {"new": True, "kind": "new"}, "o": LOG}, "extras": {"rec": OWNER}}]},
    {"control": "seal"})))

OK.append(("W13", "GENESIS with two roots (the second born into the log, d-091), an issuer declaration (d-090) and a grant whose limit names its unit (d-089)",
           ["v01c-control-records", "v01c-kernel-genesis", "v01c-rv-g1", "v01c-rv-g2", "v01c-rv-g3"],
           [{"control": "preamble", "kernel": K}, {"control": "segment", "prev": P},
            {"entry": [GEN, {"c": 0, "phase": "instant", "est": False, "roles": "so",
                             "carry": {"s": {"new": True, "kind": 0}, "o": {"back": 0, "fact": 0, "role": "s"}}}]},
            {"entry": [{"c": 6, "phase": "instant", "est": False, "roles": "sokm",
                        "carry": {"s": {"new": True, "kind": 11}, "o": {"new": True, "kind": 4}, "k": {"new": True, "kind": 6},
                                  "m": {"steps": 100}}, "extras": {"rec": OWNER, "step": 2}}]},
            {"entry": [{"c": 34, "phase": "instant", "est": False, "roles": "skm",
                        "carry": {"s": {"reg": 17}, "k": {"reg": 12}, "m": {"int": 1}}, "extras": {"rec": OWNER}}]},
            {"entry": [{"c": 12, "phase": "instant", "est": False, "roles": "sokm",
                        "carry": {"s": {"new": True, "kind": 0}, "o": {"reg": 17}, "k": [14], "m": {"steps": 5000}},
                        "extras": {"rec": {"reg": 15}, "unit": {"reg": 18}}}]},
            {"control": "seal"}]))


def with_second_segment(items):
    data = w.encode(items)
    chain = w.read_log(data)[0][-1]["chain"]
    return items + [{"control": "segment", "prev": chain},
                    {"entry": [{"c": 0, "phase": "instant", "est": False, "roles": "so",
                                "carry": {"s": OWNER, "o": LOG}, "extras": {"rec": OWNER}}]},
                    {"control": "seal"}]


ERR = []


def err(i, note, data, code, covers):
    ERR.append({"id": i, "note": note, "hex": data.hex(), "expect": {"code": code}, "covers": covers})


def main():
    out = []
    for vid, note, covers, items in OK:
        if vid == "W09":
            items = with_second_segment(items)
        data = w.encode(items)
        its, entries, register = w.read_log(data)
        out.append({"id": vid, "note": note, "covers": covers, "items": items, "hex": data.hex(), "bytes": len(data),
                    "entries": entries, "register_size": len(register), "chain": its[-1]["chain"]})
    base = w.encode(head({"control": "seal"}))
    pre = w.encode(head())
    err("E01", "non-minimal varint (time 0 written as 0x80 0x00)",
        pre + bytes([0x80 | w.F_H | w.F_T, 2, 0b11000000, 0x80, 0x00]), 120, ["v01c-lead-byte"])
    err("E02", "reserved header bit set", pre + bytes([0x80 | w.F_H, 2, 0b11000001]), 122, ["v01c-lead-byte"])
    err("E03", "a move record with a header", pre + bytes([0x80 | w.F_H | w.F_M, 2, 0b11000000, 4, 1]), 124, ["v01c-move-record"])
    err("E04", "fact 0 without a header names a context not assigned in this segment", pre + bytes([0x80, 0x00]), 128,
        ["v01c-context-ref", "v01c-context-scope"])
    err("E05", "back-reference outside a batch",
        pre + bytes([0x80 | w.F_H | w.F_V, 0, 0b11011000, 0b1100]) + w.enc_ref({"back": 1, "fact": 0, "role": "s"}) + w.enc_ref({"reg": 14}), 125,
        ["v01c-refs"])
    bad = bytearray(base)
    bad[-40] ^= 1
    err("E06", "seal hash does not match the segment", bytes(bad), 202, ["v01c-seal-chain"])
    err("E07", "a batch is open at the seal", pre + bytes([w.CONTROL["batch"], 0]) + base[-65:], 127, ["v01c-batches"])
    err("E08", "settle (sigma) cites a committed entry", pre + bytes([0x80 | w.F_M, 4, 1]), 602, ["v01c-move-record"])
    err("E09", "unknown control code", pre + bytes([0x3F]), 121, ["v01c-control-records"])
    err("E10", "missing preamble", base[38:], 110, ["v01c-control-records"])
    err("E11", "zero quantity on a transfer", pre + bytes([0x80 | w.F_H, 62, 0b11000010]) + w.uvarint(0), 710, ["v01c-units-steps"])
    err("E12", "round 1's anchor control code 0x04 is no longer a control record", pre + bytes([0x04, 0]), 121,
        ["v01c-control-records", "d-059"])
    err("E13", "batch mode 2 is reserved", pre + bytes([w.CONTROL["batch"], 2]), 122, ["v01c-batches"])
    err("E14", "an escaped link fact index below 15",
        pre + bytes([0x80 | w.F_H | w.F_V | w.F_L, 2, 0b11011000, 0b1100]) + w.enc_ref({"reg": 14}) + w.enc_ref({"reg": 13})
        + bytes([1, 0x0F]) + w.uvarint(1) + w.uvarint(3), 122, ["v01c-link-byte"])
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
        print(v["id"], v["bytes"], "bytes; last entry", v["entries"][-1]["size"], "bytes")
    print(len(out), "ok vectors,", len(ERR), "error vectors ->", path.relative_to(HERE.parents[2]))


if __name__ == "__main__":
    main()
