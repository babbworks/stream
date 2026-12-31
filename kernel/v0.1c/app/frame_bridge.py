"""Reader Writer <-> Assemble frame bridge.

One act, two framings, same canonical bytes:

Reader Writer record (stream repo, kernel/v0.1c/app/writer_boundary.py):
  position 1-based, prev = previous act_digest (sha256:-tagged,
  zero digest at genesis), act_digest tagged, canonical = canonical
  act bytes as UTF-8 text, envelope = submission context.

Assemble frame (assemble repo, assemble/journal.py + writer.py,
format assemble-lab-framed-log-v1):
  sequence 0-based, previous_frame = bare sha256 of previous frame
  body (zero at genesis), act_base64 = canonical act bytes base64,
  act_digest bare hex, history_digest, COMMIT marker per line.

The canonical bytes and act digest are identical in both; only the
framing differs. Conversion is lossless for act identity. Envelope
submission context (request_key, board, principal, recorder,
operator_stance, scope_pin, bridge, facets, material, identity)
travels in
the frame as "envelope" without duplicating the act, bound to act
identity by envelope_digest over context+act_digest. Assemble
history_digest has no Reader home and is recomputed by replay.

Case folding (§2.4): canonical act bytes are already folded by
whoever canonicalised them and are NEVER refolded here — refolding
would change act identity. Envelope context travels exact and its
digest binds the exact context; name identity folds on the Writer
side (board directory, receipt index) when the record is read.
An exporting side that canonicalised mixed-case names produced a
different act; that is the declared-break boundary, not something
import can repair.
"""
from __future__ import annotations

import base64
import hashlib
import json

FORMAT = "assemble-lab-framed-log-v1"
ZERO_BARE = "0" * 64
ZERO_TAGGED = "sha256:" + ZERO_BARE


def _encode(value) -> bytes:
    return json.dumps(value, ensure_ascii=False, sort_keys=True,
                      separators=(",", ":"), allow_nan=False).encode()


def reader_record_to_assemble_frame(record: dict, prior_frames: list[dict],
                                    history_digest: str | None = None) -> dict:
    """One Reader Writer record -> one Assemble frame (without COMMIT
    marker; use assemble_frame_line for the journal line)."""
    canonical = record["canonical"].encode()
    digest = "sha256:" + hashlib.sha256(canonical).hexdigest()
    if digest != record["act_digest"]:
        raise ValueError("record act_digest does not match canonical bytes")
    previous = (hashlib.sha256(_encode(prior_frames[-1])).hexdigest()
                if prior_frames else ZERO_BARE)
    frame = {
        "format": FORMAT,
        "sequence": record["position"] - 1,
        "previous_frame": previous,
        "type": "genesis" if record["position"] == 1 else "act",
        "act_base64": base64.b64encode(canonical).decode("ascii"),
        "act_digest": digest.removeprefix("sha256:"),
    }
    if history_digest is not None:
        frame["history_digest"] = history_digest
    envelope = record.get("envelope")
    if envelope is not None:
        # Submission context travels in the frame; the act itself is
        # not duplicated (act_base64 already carries canonical bytes).
        context = {k: v for k, v in envelope.items() if k != "act"}
        frame["envelope"] = context
        # Binds submission context to this act identity.
        frame["envelope_digest"] = "sha256:" + hashlib.sha256(
            _encode({"context": context, "act_digest": digest})).hexdigest()
    return frame


def assemble_frame_line(frame: dict) -> bytes:
    """Assemble journal line: canonical frame body, COMMIT marker,
    sha256 of body."""
    body = _encode(frame)
    return body + b"\tCOMMIT\t" + hashlib.sha256(body).hexdigest().encode() + b"\n"


def reader_log_to_assemble_journal(records: list[dict],
                                   from_sequence: int = 0) -> bytes:
    """The journal, or its tail from a sequence. Earlier frames are still
    built, because each frame names the hash of the one before it."""
    frames: list[dict] = []
    lines = []
    # one board of a shared log has gaps in its positions; its journal
    # is numbered in its own order
    for position, record in enumerate(records, 1):
        frame = reader_record_to_assemble_frame(
            {**record, "position": position}, frames)
        frames.append(frame)
        lines.append(assemble_frame_line(frame))
    return b"".join(lines[from_sequence:])


def assemble_frame_to_reader_record(frame: dict, prior_records: list[dict],
                                   envelope: dict | None = None) -> dict:
    """One Assemble frame -> Reader Writer record. Envelope is not in
    the frame; supply it from the Reader side or it stays None."""
    canonical = base64.b64decode(frame["act_base64"], validate=True)
    digest = "sha256:" + hashlib.sha256(canonical).hexdigest()
    if digest.removeprefix("sha256:") != frame["act_digest"]:
        raise ValueError("frame act_digest does not match canonical bytes")
    if envelope is None and "envelope" in frame:
        context = frame["envelope"]
        expected = frame.get("envelope_digest")
        actual = "sha256:" + hashlib.sha256(
            _encode({"context": context, "act_digest": digest})).hexdigest()
        if expected is not None and actual != expected:
            raise ValueError("envelope digest does not bind context to act")
        envelope = {**context, "act_canonical_digest": digest}
    return {
        "position": frame["sequence"] + 1,
        "prev": prior_records[-1]["act_digest"] if prior_records else ZERO_TAGGED,
        "act_digest": digest,
        "canonical": canonical.decode(),
        "envelope": envelope,
    }


def assemble_journal_to_reader_records(data: bytes) -> list[dict]:
    """Parse and verify an Assemble acts.log (COMMIT markers, frame
    chain, sequence) into Reader Writer records."""
    if data and not data.endswith(b"\n"):
        raise ValueError("journal has an uncommitted or damaged tail")
    records: list[dict] = []
    prev_frame = ZERO_BARE
    for number, line in enumerate(data.splitlines(), 1):
        body, marker, commit = line.rsplit(b"\t", 2)
        if marker != b"COMMIT" or hashlib.sha256(body).hexdigest().encode() != commit:
            raise ValueError(f"commit marker mismatch at sequence {number - 1}")
        frame = json.loads(body.decode())
        if _encode(frame) != body:
            raise ValueError(f"noncanonical frame at sequence {number - 1}")
        if frame.get("format") != FORMAT or frame.get("sequence") != number - 1:
            raise ValueError(f"frame format or sequence mismatch at {number - 1}")
        if frame.get("previous_frame") != prev_frame:
            raise ValueError(f"frame predecessor mismatch at sequence {number - 1}")
        prev_frame = hashlib.sha256(body).hexdigest()
        records.append(assemble_frame_to_reader_record(frame, records))
    return records
