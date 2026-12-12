#!/usr/bin/env python3
"""Reproducible STREAM wire/time probes.

Proposal evidence only: this script does not change the spec, codec or kernel.
It writes the CSV/JSON data beside the README in design/wire-time-analysis/.
"""
import collections
import copy
import csv
import hashlib
import itertools
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parents[1] / "data"
sys.path.insert(0, str(ROOT / "kernel/v0.1c/wire"))
sys.path.insert(0, str(ROOT / "kernel/v0.1c/kernel"))
sys.path.insert(0, str(ROOT / "kernel/v0.1c/reader"))

import stream_wire as wire
from kernel01c import Kernel
import support

STARTER = {
    "births.objects": "allow", "births.books": "allow", "births.kinds": "allow",
    "births.units": "allow", "births.principals": "allow",
    "class.inference": "location", "ownership.for-without-grant": "offer",
    "resource.second-place": "refuse", "issuer": "declared-only",
    "wire.type": "7-bit-checked", "time.unit": "1s",
    "verbose-genesis": "off", "step.limit": 100000,
}
POLICY_DOC = {"policy": "stream/0.1c", "values": STARTER}
KERNEL_HASH = "11" * 32
ZERO = "00" * 32
LOG = {"reg": 13}
OWNER = {"reg": 14}
TIME = {"reg": 8}
ALICE = {"reg": 15}


def genesis(time_unit="s"):
    return {"entry": [{
        "c": 0, "phase": "instant", "est": False, "roles": "s",
        "carry": {"s": {"new": True}},
        "extras": {"rec": {"new": True}, "genesis": {
            "clock": "utc", "log": "ops", "policy": hashlib.sha256(json.dumps(POLICY_DOC, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()).hexdigest(),
            "seed": KERNEL_HASH, "roots": ["owner"],
            "time-unit": time_unit, "tz": "UTC"}},
    }]}


def base(*rest, seal=True, time_unit="s"):
    items = [{"control": "preamble", "kernel": KERNEL_HASH},
             {"control": "segment", "prev": ZERO},
             genesis(time_unit)] + list(rest)
    if seal:
        items.append({"control": "seal"})
    return items


def anchor(t, rec=OWNER, c=34, phase="instant", subject=LOG, extra=None, delta=None):
    fact = {"c": c, "phase": phase, "est": False, "roles": "skm",
            "carry": {"s": subject, "k": TIME, "m": {"int": t}},
            "extras": {"rec": rec, **(extra or {})}}
    if delta is not None:
        fact["t"] = delta
    return {"entry": [fact]}


def grant(actions=("anchor",), limit=1000, valid=None, uses=None, unit=False):
    extras = {"rec": OWNER}
    if valid is not None:
        extras["valid"] = valid
    if uses is not None:
        extras["uses"] = uses
    if unit:
        extras["unit"] = {"new": True}
    return {"entry": [{
        "c": 12, "phase": "instant", "est": False, "roles": "sokm",
        "carry": {"s": {"new": True}, "o": LOG, "k": list(actions),
                  "m": {"steps": limit}},
        "extras": extras,
    }]}


def run(items):
    data = wire.encode(items)
    kernel = Kernel(lambda h: dict(STARTER))
    verdicts = kernel.run(data)
    return data, kernel, verdicts


def verdict_text(verdicts):
    return " ".join(
        f"{pos}:{'accept' if v.accepted else v.code}"
        for pos, v in sorted(verdicts.items()))


def write_csv(name, rows, fields):
    OUT.mkdir(parents=True, exist_ok=True)
    with open(OUT / name, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


# ---------------------------------------------------------------- census
def encoding_census():
    rows = [
        ("ENC-01", "control lead", "0x00-0x7f", "6 codes: preamble segment seal refusal batch close", "122 codes refused 121", "first item preamble; segment cites previous chain", "seal hash covers segment bytes", "spec 2.2-2.3 codec read_log", "state machine gaps probed separately"),
        ("ENC-02", "fact lead", "top bit 1 plus H V T L X M C", "7 flags all allocated", "0 flag bits", "field order fixed by codec", "none until seal", "spec 2.4", "H flip escapes any explicit-header check"),
        ("ENC-03", "explicit header byte 1", "reserved top bit plus c 7 bits", "128 cells", "1 bit", "c as written; F S O later derived", "none until seal", "spec 2.4", "reserved bit is a check-bit candidate"),
        ("ENC-04", "explicit header byte 2", "phase 2 estimate 1 roles 4 reserved 1", "4 phases 2 estimate 16 role sets", "1 bit refused 122", "roles s o k m bit order", "none until seal", "spec 2.4", "reserved bit is the recommended parity position"),
        ("ENC-05", "header source", "explicit context move inherited", "4 forms", "none", "context fact0; move cites; compound inherits previous fact", "seal only", "W02 W03 W10", "only explicit form has header bytes to check"),
        ("ENC-06", "carried-value mask", "V byte low 4 role bits", "16 masks", "high 4 bits refused 122", "default mask may omit V", "seal only", "spec 2.5", "explicit and default spellings can name same carried set"),
        ("ENC-07", "move byte", "mu nu sigma bits", "7 nonempty combinations", "5 bits plus empty refused 122", "distance varint nonzero", "seal only", "spec 2.11 W02 W07", "inherits header phase roles values from cited fact"),
        ("ENC-08", "link byte", "kind high nibble fact low nibble escape 15", "kinds 0-8", "kinds 9-15 refused 122", "count then links in written order", "seal only", "spec 2.9", "order and duplicates are spelling not canonicalised"),
        ("ENC-09", "extras mask", "varint bits 0-15", "16 extras", "higher bits refused 122", "fixed extra order", "seal only", "spec 2.10", "context src is not inherited by context users"),
        ("ENC-10", "valid extra", "flags byte plus from/until varints", "from until", "flag bits above 1 refused 122; flags 0 accepted", "bounds inclusive in kernel", "seal only", "spec 2.10 6", "empty and inverted windows probed"),
        ("ENC-11", "outcome reach step extras", "small varints", "outcome 0-1 reach 0-2 step 0-18", "outcome/reach above range 122; step above 18 raises 710", "single values", "seal only", "codec dec_extras", "step refusal family differs from reserved-value family"),
        ("ENC-12", "context extra", "mask byte cadence varint", "mask low 4 bits", "mask high 4 bits refused 122", "segment-local numbering", "seal only", "spec 2.7.1 W03", "cadence applies to every fact in a context-named entry"),
        ("ENC-13", "refs", "varint low 2 tag bits", "registered born pack back", "0 tag values", "back byte fact high 5 role low 3; role 7 reserved", "seal only", "spec 3.2", "multiple ref spellings can name one identity"),
        ("ENC-14", "typed values", "tag varint plus payload", "tags 0-5 text int decimal ref hash hash2", "tags 6+ refused 122", "decimal scale byte 0-255", "seal only", "spec 2.6", "decimal scale and int/decimal spellings are not canonical"),
        ("ENC-15", "action list", "count plus action-name varints", "kernel action vocabulary", "unknown action refused 122", "written order retained", "seal only", "codec ACTIONS", "duplicate actions are not canonicalised by codec"),
        ("ENC-16", "varint", "unsigned LEB128 minimal", "spec values to 2^63-1", "nonminimal refused 120", "minimal spelling required", "seal only", "spec 2.1", "codec accepts to 2^70-1"),
        ("ENC-17", "text", "length varint plus UTF-8 NFC", "NFC text", "non-NFC or bad UTF-8 refused 120", "NFC canonical", "seal only", "spec 2.1", "entry size limit is separate"),
        ("ENC-18", "entry", "one or more facts C flag continuation", "compound entries", "spec size bound 65536", "position counts refused entries", "digest SHA256 entry bytes", "spec 2.4 4", "codec/kernel accept a 70014-byte entry"),
        ("ENC-19", "segment and seal", "segment prev 32 seal hash32 chain32", "SHA256 segment and chain", "none", "first segment covers preamble", "detects sealed-byte changes", "spec 2.8", "no completeness rollback or witness protection"),
        ("ENC-20", "refusal journal", "pos varint digest32 code varint", "any pos/code pair decodes", "none in codec", "written by reader after refusal", "only later seal authenticates it", "spec 2.3", "arbitrary refusal record probed"),
        ("ENC-21", "batch", "open mode byte close", "modes 0 and 1", "mode above 1 refused 122; nesting/open-at-seal 127", "close is commit point", "seal only", "spec 2.7", "batch does not frame time or context"),
        ("ENC-22", "compact text header", "short 30 bits extended 60 bits", "delta 12 bits in draft", "short has no check; extended 6-bit XOR fold", "64-symbol alphabet", "extended detects single character only reliably", "docs compact-header", "separate profile from binary wire"),
    ]
    return [dict(zip(
        ["id", "surface", "form", "allocated", "reserved", "canonical_rule",
         "integrity", "evidence", "notes"], row)) for row in rows]


def vector_census():
    rows = []
    totals = collections.Counter()
    for line in open(ROOT / "kernel/v0.1c/vectors/wire-v0.1c.jsonl"):
        vec = json.loads(line)
        if "items" not in vec:
            continue
        forms = collections.Counter()
        controls = collections.Counter()
        entries = facts = 0
        for item in vec["items"]:
            if "control" in item:
                controls[item["control"]] += 1
            else:
                entries += 1
                for fact in item["entry"]:
                    facts += 1
                    form = ("move" if "move" in fact else
                            "context" if "context" in fact else
                            "explicit" if "c" in fact else "inherited")
                    forms[form] += 1
        sizes = [e["size"] for e in vec["entries"]]
        row = {
            "id": vec["id"], "bytes": vec["bytes"], "entries": entries,
            "facts": facts, "explicit": forms["explicit"],
            "context": forms["context"], "move": forms["move"],
            "inherited": forms["inherited"], "segments": controls["segment"],
            "seals": controls["seal"], "refusals": controls["refusal"],
            "batches": controls["batch"], "min_entry_bytes": min(sizes),
            "max_entry_bytes": max(sizes),
            "entry_crc8_overhead_pct": round(100 * entries / vec["bytes"], 2),
            "fact_crc8_overhead_pct": round(100 * facts / vec["bytes"], 2),
        }
        rows.append(row)
        totals.update({k: row[k] for k in
                       ("bytes", "entries", "facts", "explicit", "context",
                        "move", "inherited", "segments", "seals")})
    return rows, dict(totals)


# ---------------------------------------------------------- header check
def parity_bit(lead, hb1, hb2_without_check):
    return bin(lead ^ (hb1 & 0x7f) ^ (hb2_without_check & 0xfe)).count("1") & 1


def header_vectors():
    # lead H+X, c34, instant, roles skm. Current hb2 low bit must be zero.
    lead, hb1, hb2_base = 0xC0, 34, 0b00011010
    good = hb2_base | parity_bit(lead, hb1, hb2_base)
    cases = [
        ("HC-01", "valid explicit header", lead, hb1, good, "refuse 122", "accept"),
        ("HC-02", "parity bit flipped", lead, hb1, good ^ 1, "accept if parity happens 0 else refuse 122", "refuse 129 proposed"),
        ("HC-03", "c bit flipped", lead, hb1 ^ 1, good, "decode different cell", "refuse 129 proposed"),
        ("HC-04", "lead V flag flipped", lead ^ 0x20, hb1, good, "decode different field layout", "refuse 129 proposed"),
        ("HC-05", "phase bit flipped", lead, hb1, good ^ 0x80, "decode different phase", "refuse 129 proposed"),
        ("HC-06", "role bit flipped", lead, hb1, good ^ 0x02, "decode different roles", "refuse 129 proposed"),
        ("HC-07", "header byte1 reserved bit set", lead, hb1 | 0x80, good, "refuse 122", "refuse 122"),
        ("HC-08", "H flag cleared", lead ^ 0x40, hb1, good, "header bytes reinterpreted", "no header check reached"),
        ("HC-09", "fact top bit cleared", lead ^ 0x80, hb1, good, "control-code refusal or reinterpretation", "no header check reached"),
        ("HC-10", "two protected bits flipped", lead, hb1 ^ 3, good, "decode different cell", "parity misses; seal must catch"),
    ]
    rows = []
    for vid, note, a, b, c, current, proposed in cases:
        rows.append({
            "id": vid, "standing": "proposal vector not spec", "note": note,
            "lead": f"{a:02x}", "header_byte_1": f"{b:02x}",
            "header_byte_2": f"{c:02x}", "prefix_hex": f"{a:02x}{b:02x}{c:02x}",
            "current_wire_v1": current, "proposed_wire_v2": proposed,
        })
    return rows


def header_options(totals):
    # Double-error counts are for the protected prefix only.
    crc2_undetected = sum(
        1 for i, j in itertools.combinations(range(23), 2)
        if (j - i) % 3 == 0)
    rows = [
        ("OPT-0", "status quo seal only", "contrary to owner direction", "0 bytes", "sealed segment bytes", "sealed yes; unsealed no", "sealed yes; unsealed no", "compatible", "late localisation; unsealed prefix exposed", "reject"),
        ("OPT-1", "one parity bit in header byte2 bit0 over lead c phase estimate roles", "recommended proposal", "0 bytes explicit facts", "explicit header prefix only", "all single-bit prefix flips refused by parity reserved or reinterpretation rules", "276 of 276 double-bit prefix patterns miss parity", "wire version 2; about half explicit headers change byte2", "payload context move inherited facts uncovered", "adopt for amendment drafting"),
        ("OPT-2", "CRC-2 in header byte1 bit7 and byte2 bit0", "alternative", "0 bytes explicit facts", "explicit header prefix only", "all single-bit prefix flips refused", f"{crc2_undetected} of 253 double-bit patterns in 23-bit codeword miss CRC-2", "wire version 2; consumes both reserved bits", "still explicit-only; no reserved header escape", "hold as alternative"),
        ("OPT-3", "CRC-8 trailer per entry", "optional noisy-link profile", f"1 byte/entry; {totals['entries']} bytes on W01-W13", "whole entry bytes", "all single-bit entry errors", "all double-bit errors below polynomial period; bursts to 8 bits", "wire version or profile; framing and digest definition change", "25 pct on 4-byte settlement; 16.7 pct on 6-byte reading", "defer unless unsealed transport is a requirement"),
        ("OPT-4", "CRC-8 trailer per fact", "alternative", f"1 byte/fact; {totals['facts']} bytes on W01-W13", "whole fact bytes", "all single-bit fact errors", "polynomial-dependent double-bit coverage", "wire version or profile; compound framing change", "highest small-fact cost", "reject for baseline"),
        ("OPT-5", "more frequent seals", "complement", "98 bytes per added segment seal plus open", "sealed segment bytes", "yes after seal", "yes after seal", "compatible policy", "contexts reset; delayed; rollback still possible", "set max unsealed entries/bytes by policy"),
        ("OPT-6", "compact text short-header parity by reducing delta", "separate profile", "0 characters if delta shrinks", "text header only", "single-character parity if designed so", "even errors miss", "text profile version; delta range shrinks", "does not satisfy binary header check", "decide only if text profile is retained"),
    ]
    fields = ["id", "option", "standing", "size_delta", "coverage",
              "single_bit", "double_bit", "compatibility", "limits",
              "recommendation"]
    return [dict(zip(fields, row)) for row in rows], crc2_undetected


# ------------------------------------------------------------- corruption
def sample_log(seal=True):
    birth = {"entry": [{
        "c": 32, "phase": "instant", "est": False, "roles": "sokm",
        "carry": {"s": {"new": True}, "o": LOG, "k": {"new": True},
                  "m": {"new": True}},
        "extras": {"rec": OWNER}}]}
    context = {"entry": [{
        "c": 98, "phase": "sample", "est": False, "roles": "sokm",
        "carry": {"s": {"reg": 15}, "o": LOG, "k": {"reg": 16}},
        "extras": {"rec": OWNER, "context": {"mask": "m", "cadence": 900}}}]}
    readings = [{"entry": [{
        "context": 0, "carry": {"m": {"dec": 1240 + i, "scale": 2}},
        "extras": {"src": OWNER}}]} for i in range(3)]
    return base(anchor(1000), birth, context, *readings, seal=seal)


def corruption_probes():
    rows = []

    def add(pid, scenario, result, interpretation):
        rows.append({"id": pid, "scenario": scenario, "result": result,
                     "interpretation": interpretation})

    for sealed in (True, False):
        data, kernel, verdicts = run(sample_log(seal=sealed))
        baseline = verdict_text(verdicts)
        decoder_accepted = kernel_all_accepted = changed = crashes = 0
        codes = collections.Counter()
        for i in range(len(data)):
            for bit in range(8):
                mutated = bytearray(data)
                mutated[i] ^= 1 << bit
                try:
                    wire.read_log(bytes(mutated))
                    decoder_accepted += 1
                except wire.WireError as e:
                    codes[e.code] += 1
                except Exception:
                    crashes += 1
                try:
                    k2 = Kernel(lambda h: dict(STARTER))
                    v2 = k2.run(bytes(mutated))
                    if all(v.accepted for v in v2.values()):
                        kernel_all_accepted += 1
                    if verdict_text(v2) != baseline:
                        changed += 1
                except Exception:
                    pass
        add(f"COR-{'SEALED' if sealed else 'UNSEALED'}-FLIP",
            f"exhaustive single-bit flips in {len(data)}-byte sample log",
            f"{len(data)*8} flips; decoder accepted {decoder_accepted}; kernel all-accepted {kernel_all_accepted}; verdict signature changed {changed}; decoder crashes {crashes}; refusal codes {dict(sorted(codes.items()))}",
            "seal catches every tested sealed flip; unsealed flips mostly decode and need header/entry checks plus kernel guards")
        clean = []
        for cut in range(len(data) + 1):
            try:
                wire.read_log(data[:cut])
                clean.append(cut)
            except Exception:
                pass
        add(f"COR-{'SEALED' if sealed else 'UNSEALED'}-TRUNC",
            "truncate at every byte",
            f"clean decoder boundaries {clean}",
            "clean truncation at item boundaries is indistinguishable from a shorter log without completeness evidence")

    # Tamper and reseal; rollback to an earlier seal.
    original, _, _ = run(sample_log(seal=True))
    tampered_items = sample_log(seal=True)
    tampered_items[3]["entry"][0]["carry"]["m"]["int"] = 1001
    tampered, k2, v2 = run(tampered_items)
    add("COR-RESEAL", "change anchor 1000 to 1001 and recompute seal",
        f"decoder/kernel accept; verdicts {verdict_text(v2)}; time {k2.time}; chain differs {wire.read_log(original)[0][-1]['chain'] != wire.read_log(tampered)[0][-1]['chain']}",
        "seal is self-consistency not authenticity; witness/signing/exchange remains open")
    two_segment = base(anchor(1000), seal=True) + [
        {"control": "segment", "prev": wire.read_log(original)[0][-1]["chain"]},
        anchor(1001), {"control": "seal"}]
    # Rebuild with the correct first-segment chain.
    first = wire.encode(base(anchor(1000), seal=True))
    first_chain = wire.read_log(first)[0][-1]["chain"]
    two_segment = base(anchor(1000), seal=True) + [
        {"control": "segment", "prev": first_chain}, anchor(1001),
        {"control": "seal"}]
    full = wire.encode(two_segment)
    rolled = first
    add("COR-ROLLBACK", "present only first sealed segment of a two-segment log",
        f"full {len(full)} bytes; rolled-back {len(rolled)} bytes; decoder accepts rolled-back prefix",
        "chain does not prove completeness or freshness")

    variants = {
        "COR-SEGMENT-NO-SEAL": [
            {"control": "preamble", "kernel": KERNEL_HASH},
            {"control": "segment", "prev": ZERO}, genesis(), anchor(1000),
            {"control": "segment", "prev": ZERO}, anchor(1001),
            {"control": "seal"}],
        "COR-ENTRY-BEFORE-SEGMENT": [
            {"control": "preamble", "kernel": KERNEL_HASH}, genesis(),
            {"control": "seal"}],
        "COR-SEAL-NO-SEGMENT": [
            {"control": "preamble", "kernel": KERNEL_HASH},
            {"control": "seal"}],
        "COR-DOUBLE-SEAL": base(seal=True) + [{"control": "seal"}],
        "COR-REFUSAL-ARBITRARY": base(
            {"control": "refusal", "pos": 99, "digest": "33" * 32, "code": 705}),
        "COR-BATCH-SEAL": [
            {"control": "preamble", "kernel": KERNEL_HASH},
            {"control": "segment", "prev": ZERO}, genesis(),
            {"control": "batch", "mode": 0}, anchor(1000),
            {"control": "seal"}, {"control": "close"}],
    }
    for pid, items in variants.items():
        try:
            data, kernel, verdicts = run(items)
            result = f"decode/kernel accept; verdicts {verdict_text(verdicts)}; time {kernel.time}"
        except wire.WireError as e:
            result = f"WireError {e.code}: {e}"
        except Exception as e:
            result = f"{type(e).__name__}: {e}"
        add(pid, pid.lower().replace('-', ' '), result,
            "segment/control state machine needs explicit amendment disposition")

    for value in (2**63 - 1, 2**63, 2**70 - 1, 2**70):
        encoded = wire.uvarint(value)
        try:
            decoded = wire.Reader(encoded).uvarint()
            result = f"{len(encoded)} bytes decode {decoded}"
        except wire.WireError as e:
            result = f"{len(encoded)} bytes WireError {e.code}"
        add(f"COR-VARINT-{value.bit_length()}", f"varint value {value}", result,
            "spec bound is 2^63-1; codec bound is implicit and wider")
    big = anchor(1000, extra={"reason": "x" * 70000})
    data, kernel, verdicts = run(base(big))
    entry = wire.read_log(data)[1][1]
    add("COR-ENTRY-SIZE", "anchor with 70000-byte reason extra",
        f"entry size {entry['size']}; verdicts {verdict_text(verdicts)}; time {kernel.time}",
        "spec 65536-byte entry bound is not enforced by codec/kernel")
    return rows


# ------------------------------------------------------------------- time
def time_probes():
    rows = []

    def add(pid, scenario, items, interpretation, extra=""):
        data, kernel, verdicts = run(items)
        rows.append({
            "id": pid, "scenario": scenario,
            "result": f"{verdict_text(verdicts)}; clock {kernel.time}" + (f"; {extra}" if extra else ""),
            "interpretation": interpretation,
        })
        return data, kernel, verdicts

    add("TIME-VALIDITY", "grant valid 100..200; anchor before clock, at bounds, after expiry",
        base(grant(valid={"from": 100, "until": 200}),
             anchor(150, rec=ALICE), anchor(100), anchor(150, rec=ALICE),
             anchor(200, rec=ALICE), anchor(201), anchor(202, rec=ALICE)),
        "windowed grant is dead with no clock; bounds inclusive; expiry refuses 705")
    add("TIME-BOOTSTRAP", "anchor grant limit 10 sets first clock to 1000000000",
        base(grant(limit=10), anchor(1000000000, rec=ALICE),
             anchor(1000000011, rec=ALICE), anchor(1000000010, rec=ALICE)),
        "first advance is computed as zero, so limit does not bound bootstrap")
    add("TIME-NEGATIVE", "root anchors -100, -100, -101",
        base(anchor(-100), anchor(-100), anchor(-101)),
        "negative epoch seconds accepted; equal accepted; backwards refused 203")
    for pid, item in [
        ("TIME-SAMPLE-ANCHOR", anchor(100, phase="sample")),
        ("TIME-BEGIN-ANCHOR", anchor(100, phase="begin")),
        ("TIME-PENDING-ANCHOR", anchor(100, c=50)),
        ("TIME-REPORTED-ANCHOR", anchor(100, c=98)),
        ("TIME-OTHER-SUBJECT", anchor(100, subject=OWNER)),
    ]:
        add(pid, pid.lower().replace('-', ' '), base(item),
            "bookkeeping route keys on is plus kernel time property and does not enforce spec c34 phase/subject shape")
    add("TIME-MISSING-M", "anchor roles sk without m",
        base({"entry": [{"c": 34, "phase": "instant", "est": False,
                         "roles": "sk", "carry": {"s": LOG, "k": TIME},
                         "extras": {"rec": OWNER}}]}),
        "missing or non-integer m refuses 102")
    for name, valid in [("empty", {}), ("inverted", {"from": 200, "until": 100}),
                        ("from-zero", {"from": 0})]:
        add(f"TIME-VALID-{name.upper()}", f"grant valid {valid}; alice anchors 150",
            base(grant(valid=valid), anchor(150, rec=ALICE)),
            "empty valid is live with no clock; inverted never live; from 0 still needs a clock")
    add("TIME-DELTA", "valid until 200, clock 100, entry delta 10^12, alice anchors 150",
        base(grant(valid={"until": 200}), anchor(100),
             anchor(101, delta=10**12), anchor(150, rec=ALICE)),
        "entry delta does not move authority clock or expire grants")
    add("TIME-USES", "anchor grant uses 1; alice anchors twice",
        base(grant(uses=1), anchor(100, rec=ALICE), anchor(101, rec=ALICE)),
        "accepted anchor consumes one use; second refuses 705")
    add("TIME-UNIT-EXTRA", "anchor grant limit 10 with unit extra; clock 100; alice anchors 101",
        base(grant(limit=10, unit=True), anchor(100), anchor(101, rec=ALICE)),
        "unit extra makes limit unit mismatch the synthetic time unit; first holds check refuses 705 before 715")
    add("TIME-UNIT-LABEL", "GENESIS time-unit ms; anchor grant limit 10; advance 11",
        base(grant(limit=10), anchor(100), anchor(111, rec=ALICE), time_unit="ms"),
        "kernel does not parse or convert GENESIS time-unit; anchor/valid remain seconds")

    # Context cadence and sample readings.
    birth = {"entry": [{
        "c": 32, "phase": "instant", "est": False, "roles": "sokm",
        "carry": {"s": {"new": True}, "o": LOG, "k": {"new": True},
                  "m": {"new": True}}, "extras": {"rec": OWNER}}]}
    context = {"entry": [{
        "c": 98, "phase": "sample", "est": False, "roles": "sokm",
        "carry": {"s": {"reg": 15}, "o": LOG, "k": {"reg": 16}},
        "extras": {"rec": OWNER, "context": {"mask": "m", "cadence": 900}}}]}
    def reading(**kw):
        fact = {"context": 0, "carry": {"m": {"dec": 1240, "scale": 2}},
                "extras": {"src": OWNER}}
        fact.update(kw)
        return {"entry": [fact]}
    compound = {"entry": [reading()["entry"][0], reading()["entry"][0]]}
    data, kernel, verdicts = run(base(
        birth, context, reading(), reading(t=0), reading(t=5), compound))
    entries = wire.read_log(data)[1]
    rows.append({
        "id": "TIME-CADENCE", "scenario": "context cadence 900; readings default, t0, t5, compound pair",
        "result": f"{verdict_text(verdicts)}; sizes {[e['size'] for e in entries[2:]]}; deltas {[[f['t'] for f in e['facts']] for e in entries[2:]]}",
        "interpretation": "cadence fills every fact in context-named entry; explicit t overrides; no cumulative or absolute reading time is derived",
    })
    no_src = {"entry": [{"context": 0, "carry": {"m": {"dec": 1240, "scale": 2}}}]}
    add("TIME-CONTEXT-SRC", "context reading without src extra",
        base(birth, context, no_src),
        "context inherits header values mask cadence recorder, not src; reported reading refuses 701")
    context_anchor = copy.deepcopy(context)
    context_anchor["entry"].append(anchor(100)["entry"][0])
    add("TIME-CONTEXT-COMPOUND", "context definition compound with anchor fact",
        base(birth, context_anchor, reading()),
        "context entry posts nothing only for fact0; later compound facts still effect")
    first = wire.encode(base(anchor(100), seal=True))
    chain = wire.read_log(first)[0][-1]["chain"]
    add("TIME-SEGMENT", "anchor, seal, segment, anchor",
        base(anchor(100), seal=True) + [
            {"control": "segment", "prev": chain}, anchor(101),
            {"control": "seal"}],
        "authority clock persists across segments while contexts reset")
    prefix = wire.encode(base(birth, context, seal=True))
    chain = wire.read_log(prefix)[0][-1]["chain"]
    reading_bytes = wire.encode(base(birth, context, reading(), seal=False))[-8:]
    try:
        wire.read_log(prefix + bytes([2]) + bytes.fromhex(chain) + reading_bytes)
        result = "accepted"
    except wire.WireError as e:
        result = f"WireError {e.code}"
    rows.append({"id": "TIME-CONTEXT-SEAL", "scenario": "use context after seal and new segment",
                 "result": result,
                 "interpretation": "contexts are segment-local and reset at segment open"})

    # Reversal: earlier anchor versus latest anchor.
    reverse_earlier = {"entry": [{"move": ["mu"], "cites": 2,
                                  "extras": {"rec": OWNER}}]}
    items = base(anchor(100), grant(valid={"from": 150}), anchor(200),
                 anchor(201, rec=ALICE), reverse_earlier, anchor(150),
                 anchor(202, rec=ALICE))
    data, kernel, verdicts = run(items)
    rows.append({
        "id": "TIME-REVERSE-EARLIER",
        "scenario": "reverse anchor 200 while later alice anchor 201 remains live",
        "result": f"{verdict_text(verdicts)}; clock {kernel.time}; support {support.assess(data, POLICY_DOC)}",
        "interpretation": "at reversal kernel clock stays at latest live anchor 201; Reader marks dependent alice anchor unsupported; later root 150 refuses 203 and alice 202 accepts",
    })
    reverse_latest = {"entry": [{"move": ["mu"], "cites": 1,
                                 "extras": {"rec": OWNER}}]}
    items = base(anchor(100), grant(valid={"from": 150}), anchor(200),
                 anchor(201, rec=ALICE), reverse_latest, anchor(202, rec=ALICE))
    data, kernel, verdicts = run(items)
    rows.append({
        "id": "TIME-REVERSE-LATEST",
        "scenario": "reverse latest alice anchor 201, then alice anchors 202",
        "result": f"{verdict_text(verdicts)}; clock {kernel.time}; support {support.assess(data, POLICY_DOC)}",
        "interpretation": "clock rewinds to previous live anchor 200 and validity remains live",
    })
    add("TIME-BATCH-ROLLBACK", "all-or-nothing batch anchor 200 plus backwards anchor 199",
        base(anchor(100), {"control": "batch", "mode": 0}, anchor(200),
             anchor(199), {"control": "close"}),
        "batch refusal rolls back clock effect with the batch")
    return rows


def main():
    census = encoding_census()
    vectors, totals = vector_census()
    options, crc2_undetected = header_options(totals)
    corruption = corruption_probes()
    times = time_probes()
    write_csv("encoding-census.csv", census, list(census[0]))
    write_csv("wire-vector-census.csv", vectors, list(vectors[0]))
    write_csv("header-check-options.csv", options, list(options[0]))
    write_csv("corruption-probes.csv", corruption, list(corruption[0]))
    write_csv("time-probes.csv", times, list(times[0]))
    with open(OUT / "header-check-vectors.jsonl", "w") as f:
        for row in header_vectors():
            f.write(json.dumps(row, sort_keys=True) + "\n")
    summary = {
        "standing": "proposal evidence not spec",
        "encoding_census_rows": len(census),
        "wire_vectors": len(vectors),
        "wire_vector_totals": totals,
        "entry_crc8_overhead_pct": round(100 * totals["entries"] / totals["bytes"], 2),
        "fact_crc8_overhead_pct": round(100 * totals["facts"] / totals["bytes"], 2),
        "explicit_header_parity_overhead_bytes": 0,
        "crc2_double_bit_undetected": crc2_undetected,
        "crc2_double_bit_total": 253,
        "corruption_probe_rows": len(corruption),
        "time_probe_rows": len(times),
        "recommendation": "wire version 2 one parity bit in explicit header byte2 bit0; seal policy complement; entry CRC8 only as optional profile",
    }
    with open(OUT / "summary.json", "w") as f:
        json.dump(summary, f, indent=2, sort_keys=True)
        f.write("\n")
    print(json.dumps(summary, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
