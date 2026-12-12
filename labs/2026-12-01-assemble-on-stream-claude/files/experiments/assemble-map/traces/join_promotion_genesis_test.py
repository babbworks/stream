#!/usr/bin/env python3
"""Run the proposed S1 records through a complete synthetic v0.1b log.

This is an admission experiment, not a Store integration. It preserves every
coordinate's six-bit nature and uses the reference Reader's real Genesis,
grant, recorder, continuation, and state checks.
"""
import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "reader" / "python"))
from stream01b import header  # noqa: E402
from stream01b.logfile import LogFile  # noqa: E402


def add(log, label, **fields):
    results = log.append([fields])
    result = results[-1]
    row = {"label": label, "accepted": result.accepted, "code": result.code,
           "reason": result.reason, "position": result.pos, "c": result.c}
    if result.accepted:
        assert result.c is not None
        decoded = header.decode(log.lines()[-1].split(" ", 1)[0])
        row["nature"] = {"F": "world" if decoded.F else "frame",
                         "S": "substance" if decoded.S else "sign",
                         "M": "possible" if decoded.M else "fact",
                         "O": "other" if decoded.O else "self",
                         "R": decoded.R, "D": decoded.D}
    return row


with tempfile.TemporaryDirectory() as tmp:
    log = LogFile(Path(tmp) / "s1.log")
    log.init("principal:reviewer", log_name="boundary:genero-test")
    rows = []
    # The adapter is explicitly authorized to record for the reviewer and
    # Store service, and to write to this log. These are separate permissions.
    for subject, boundary in (("service:genero-adapter", "boundary:genero-test"),
                              ("service:genero-adapter", "principal:reviewer")):
        rows.append(add(log, "delegate-recorder", R="may", D=0, M=0,
                        phase="instant", rec="principal:reviewer", s=subject,
                        o=boundary, k=["record"]))

    # Establish Join and Store principals with separate log-recording grants.
    # Join writes its own immutable proposal record, establishing its owner;
    # Store later reports that record entering the production boundary.
    rows.append(add(log, "join-recorder", R="may", D=0, M=0,
                    phase="instant", rec="principal:reviewer", s="service:join",
                    o="boundary:genero-test", k=["record"]))
    rows.append(add(log, "join-record", R="is", D=0, M=0,
                    phase="instant", rec="service:join", s="join:JN-0401",
                    o="thing:proposal-hash", k="kind:sha256",
                    m="sha256:" + "1" * 64))
    rows.append(add(log, "store-recorder", R="may", D=0, M=0,
                    phase="instant", rec="service:genero-adapter",
                    **{"for": "principal:reviewer"}, s="service:store",
                    o="boundary:genero-test", k=["record"]))
    rows.append(add(log, "adapter-records-for-store", R="may", D=0, M=0,
                    phase="instant", rec="service:store",
                    **{"for": "service:store"}, s="service:genero-adapter",
                    o="service:store", k=["record"]))
    rows.append(add(log, "scoped-promotion-grant", R="may", D=0, M=0,
                    phase="instant", rec="service:genero-adapter",
                    **{"for": "principal:reviewer"}, s="service:store",
                    o="boundary:store-production", k=[3, 72]))

    # Establish the old standing value, then report its withdrawal at c3.
    rows.append(add(log, "prior-standing", R="is", D=0, M=0,
                    phase="instant", rec="service:genero-adapter",
                    **{"for": "service:store"}, s="thing:store-standing",
                    o="thing:current-promotion", k="kind:sha256", m="sha256:" + "2" * 64))
    rows.append(add(log, "join-membership", R="in", D=0, M=0,
                    phase="instant", rec="service:genero-adapter",
                    **{"for": "service:store"}, s="join:JN-0401",
                    o="boundary:store-production", k="kind:join",
                    src="service:store"))
    rows.append(add(log, "supersede-standing", R="is", D=1, M=0,
                    phase="instant", rec="service:genero-adapter",
                    **{"for": "service:store"}, s="thing:store-standing",
                    o="thing:current-promotion", k="kind:sha256", m="sha256:" + "2" * 64,
                    cites=9))

    reader, _ = log.reader()
    probe_authority = reader._holds("service:store", "boundary:store-production", [72], None, {})
    summary = {"experiment": "join-promotion-genesis-001", "rows": rows,
               "probe_authority": str(probe_authority),
               "live_grants": reader.live_grants(),
               "all_records_accepted": all(r["accepted"] for r in rows),
               "header_natures": {str(r["c"]): r.get("nature") for r in rows if r["accepted"]}}
    out = Path(__file__).resolve().parent / "join-promotion-genesis-001"
    out.mkdir(parents=True, exist_ok=True)
    (out / "results.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    if not summary["all_records_accepted"]:
        raise SystemExit(1)
