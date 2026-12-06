#!/usr/bin/env python3
"""Check S1 candidate role shapes against the current v0.1b reference reader.

This derives F/S/O from roles and owner state; it does not claim to execute a
valid promotion or accept the proposed Genero Pack/service hash contract.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "reader" / "python"))
from stream01b import canon, header  # noqa: E402
from stream01b.kernel import Reader, Symbol  # noqa: E402

OUT = Path(__file__).resolve().parent / "join-promotion-header-001"
EXPECTED = {
    12: {"F": 0, "S": 0, "M": 0, "O": 1, "R": 2, "D": 0},
    72: {"F": 1, "S": 0, "M": 0, "O": 1, "R": 0, "D": 0},
    3: {"F": 0, "S": 0, "M": 0, "O": 0, "R": 1, "D": 1},
}


def make_reader():
    reader = Reader(policy_resolver=lambda _hash: None)
    reader.roots = ("principal:root",)
    reader.log = "boundary:genero-test"
    symbols = {
        "principal:root": Symbol("principal", "principal:root", principal=True),
        "principal:enrolled-local-reviewer": Symbol(
            "principal", "principal:enrolled-local-reviewer", principal=True),
        "service:genero-stream-adapter": Symbol(
            "principal", "service:genero-stream-adapter", principal=True),
        "service:store-promoter": Symbol(
            "principal", "service:store-promoter", principal=True),
        "service:store": Symbol("principal", "service:store", principal=True),
        "service:join": Symbol("principal", "service:join", principal=True),
        "store:production": Symbol("boundary", "service:store"),
        "join:JN-0401": Symbol("join", "service:join"),
        "standing:store": Symbol("standing", "service:store"),
        "property:current-promotion": Symbol("property", "kernel"),
        "kind:join": Symbol("kind", "kernel", cls="record"),
        "kind:sha256": Symbol("kind", "kernel", cls="record"),
    }
    reader.sym.update(symbols)
    return reader


def stream_line(c, roles, actor, source=None):
    body = {"rec": "service:genero-stream-adapter", "for": actor, **roles}
    if source is not None:
        body["src"] = source
    role_bits = tuple(int(key in body) for key in "sokm")
    head = header.encode(header.Header(c=c, phase="instant", roles=role_bits))
    return head + " " + canon.dumps(body), body


reader = make_reader()
plan_hash = "sha256:" + "1" * 64
prior_hash = "sha256:" + "2" * 64
shapes = [
    (12, {"s": "service:store", "o": "store:production", "k": [3, 72]},
     "principal:enrolled-local-reviewer", None,
     {"subject_owner": "service:store", "subject_class": "record",
      "pack_plan_hash": plan_hash}),
    (72, {"s": "join:JN-0401", "o": "store:production", "k": "kind:join"},
     "service:store", "service:store",
     {"subject_owner": "service:join", "subject_class": "record",
      "store_result_hash": "sha256:" + "3" * 64}),
    (3, {"s": "standing:store", "o": "property:current-promotion",
         "k": "kind:sha256", "m": prior_hash},
     "service:store", None,
     {"subject_owner": "service:store", "subject_class": "record",
      "replacement_result_hash": "sha256:" + "3" * 64}),
]
records = []
for c, roles, actor, source, contract_data in shapes:
    line, body = stream_line(c, roles, actor, source)
    derived, slots, births = reader.derive(line)
    decoded = header.decode(line.split(" ", 1)[0])
    expected = EXPECTED[c]
    assert derived == {axis: expected[axis] for axis in ("F", "S", "O")}, (
        c, derived, expected)
    actual_bits = {"F": decoded.F, "S": decoded.S, "M": decoded.M,
                   "O": decoded.O, "R": decoded.R, "D": decoded.D}
    assert actual_bits == expected, (c, actual_bits, expected)
    assert decoded.phase == "instant"
    assert bool(decoded.F) == ("src" in body)
    records.append({"c": c, "body": body, "derived": derived,
                    "header_bits": actual_bits, "phase": decoded.phase,
                    "resolved_slots": slots, "proposed_contract_metadata": contract_data,
                    "births_from_probe": births})

# Change only O in c72 while preserving all slot roles. The reader must reject
# the mismatch because the Join subject belongs to another principal than the
# Store actor. This tests the bit relation, not authority or promotion effect.
wrong_line, _ = stream_line(64, shapes[1][1], shapes[1][2], shapes[1][3])
wrong = reader.submit(wrong_line)
assert not wrong.accepted and wrong.code == 500, (wrong.accepted, wrong.code, wrong.reason)

report = {
    "experiment": "join-promotion-header-001",
    "status": "v0.1b reference-reader role derivation passed",
    "source": "this Stream checkout's reader/python/stream01b",
    "checked_positions": [12, 72, 3],
    "checks": {
        "F_S_O_derived_from_roles_and_owner_state": True,
        "M_R_D_and_phase_match_header": True,
        "world_position_has_src_and_frame_positions_omit_it": True,
        "role_presence_matches_relation": True,
        "changing_only_O_is_refused_500": True,
    },
    "records": records,
    "limitations": [
        "minimal synthetic Reader state; no Genesis, Pack bind, grant path, Store, or Join ran",
        "the proposed recorder adapter's GRANT to record for actors was not installed",
        "subject ownership assignments are explicit fixture assumptions",
        "the plan hash is Pack/service metadata, not a c12 body field or generic reader binding",
        "no production c12/c72/c3 effect was accepted; one deliberately wrong O header was refused",
    ],
}
OUT.mkdir(parents=True, exist_ok=True)
(OUT / "records.jsonl").write_text(
    "".join(json.dumps(row, sort_keys=True) + "\n" for row in records), encoding="utf-8")
(OUT / "results.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"experiment": report["experiment"], "positions": [12, 72, 3],
                  "checks": report["checks"], "wrong_O_refused": wrong.code}, indent=2))
