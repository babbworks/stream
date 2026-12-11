"""Prepare and append a single v0.1c time anchor as a sealed segment."""
import fcntl
import hashlib
import json
import os
import tempfile
from pathlib import Path

import stream


def proposal(data, policy, timestamp, recorder=None):
    if type(timestamp) is not int:
        raise ValueError("time must be an integer")
    items, entries, _ = stream.w.read_log(data)
    if not items or items[-1].get("control") != "seal":
        raise ValueError("log must end with a verified seal")
    replay, kernel = stream.replay_kernel(data, policy)
    if kernel is None or not kernel.verdicts.get(1) or not kernel.verdicts[1].accepted:
        raise ValueError("kernel replay must be available with accepted GENESIS")
    if recorder is None:
        recorder = kernel.roots[0]
    if type(recorder) is not int or recorder < 0:
        raise ValueError("recorder must be a Register index")
    fact = {"c": 34, "phase": "instant", "est": False, "roles": "skm",
            "carry": {"s": {"reg": kernel.log}, "k": {"reg": 8}, "m": {"int": timestamp}},
            "extras": {"rec": {"reg": recorder}}}
    suffix = stream.w.encode([{"control": "segment", "prev": items[-1]["chain"]},
                              {"entry": [fact]}, {"control": "seal"}])
    combined = data + suffix
    _, entries, _ = stream.w.read_log(combined)
    status, verdicts = stream.replay_log(combined, policy)
    position = entries[-1]["pos"]
    verdict = verdicts.get(position)
    if status["status"] != "complete" or verdict is None:
        raise ValueError("could not replay the proposed anchor")
    digest = hashlib.sha256(combined).hexdigest()
    return {"schema": "stream/reader-anchor-proposal/1", "base_sha256": hashlib.sha256(data).hexdigest(),
            "review_id": digest, "position": position, "time": str(timestamp), "recorder": recorder,
            "log_register": kernel.log, "verdict": stream.verdict_data(verdict)}, suffix


PENDING = ".stream-anchor-pending.json"


def sync_directory(directory):
    descriptor = os.open(directory, os.O_RDONLY | getattr(os, "O_DIRECTORY", 0))
    try:
        os.fsync(descriptor)
    finally:
        os.close(descriptor)


def write_pending(directory, result, suffix, base_size):
    """Durably publish a recovery record before touching log bytes."""
    directory = Path(directory)
    record = {"schema": "stream/anchor-pending/1", "base_size": base_size,
              "base_sha256": result["base_sha256"], "review_id": result["review_id"],
              "time": result["time"], "recorder": result["recorder"], "suffix": suffix.hex()}
    fd, temp = tempfile.mkstemp(prefix=".stream-anchor-stage-", dir=directory)
    try:
        with os.fdopen(fd, "wb") as file:
            file.write(stream.canonical(record))
            file.flush()
            os.fsync(file.fileno())
        os.link(temp, directory / PENDING)
        sync_directory(directory)
    finally:
        os.unlink(temp)
    return record


def checked_recovery(directory, data, policy):
    directory = Path(directory)
    record = json.loads((directory / PENDING).read_text(encoding="utf-8"))
    if not isinstance(record, dict) or record.get("schema") != "stream/anchor-pending/1":
        raise ValueError("pending record is not recognized")
    base_size = record.get("base_size")
    if type(base_size) is not int or base_size < 0 or base_size > len(data):
        raise ValueError("pending base length does not match the log")
    base, tail = data[:base_size], data[base_size:]
    if hashlib.sha256(base).hexdigest() != record.get("base_sha256"):
        raise ValueError("log prefix differs from the pending base")
    try:
        timestamp = int(record["time"])
        recorder = record["recorder"]
        suffix = bytes.fromhex(record["suffix"])
    except (ValueError, TypeError, KeyError) as exc:
        raise ValueError("pending record is malformed") from exc
    result, expected = proposal(base, policy, timestamp, recorder)
    if (suffix != expected or record.get("review_id") != result["review_id"] or
            not result["verdict"]["accepted"]):
        raise ValueError("pending proposal does not match an accepted anchor")
    if len(tail) > len(suffix) or not suffix.startswith(tail):
        raise ValueError("log tail does not match the pending append")
    return {"schema": "stream/reader-anchor-recovery/1", "review_id": result["review_id"],
            "position": result["position"], "written_bytes": len(tail),
            "remaining_bytes": len(suffix) - len(tail), "status": "recoverable"}, suffix[len(tail):]


def recovery_preview(directory):
    directory = Path(directory)
    path = directory / "log.stream"
    with path.open("rb") as file:
        fcntl.flock(file.fileno(), fcntl.LOCK_SH)
        data = file.read()
        policy_path = directory / "policy.json"
        policy = json.loads(policy_path.read_text(encoding="utf-8")) if policy_path.exists() else None
        return checked_recovery(directory, data, policy)[0]


def recover(directory, review_id):
    directory = Path(directory)
    with (directory / "log.stream").open("r+b") as file:
        fcntl.flock(file.fileno(), fcntl.LOCK_EX)
        data = file.read()
        policy_path = directory / "policy.json"
        policy = json.loads(policy_path.read_text(encoding="utf-8")) if policy_path.exists() else None
        result, remainder = checked_recovery(directory, data, policy)
        if not isinstance(review_id, str) or review_id != result["review_id"]:
            raise ValueError("recovery review changed; inspect it again")
        file.seek(0, os.SEEK_END)
        file.write(remainder)
        file.flush()
        os.fsync(file.fileno())
        (directory / PENDING).unlink()
        sync_directory(directory)
        return {**result, "status": "recovered"}


def preview(directory, timestamp, recorder=None):
    if (Path(directory) / PENDING).exists():
        raise ValueError("pending anchor append requires recovery")
    data, _, policy = stream.load(directory)
    return proposal(data, policy, timestamp, recorder)[0]


def commit(directory, timestamp, recorder, review_id):
    if not isinstance(review_id, str):
        raise ValueError("a review ID is required")
    directory = Path(directory)
    path = directory / "log.stream"
    with path.open("r+b") as file:
        fcntl.flock(file.fileno(), fcntl.LOCK_EX)
        if (directory / PENDING).exists():
            raise ValueError("pending anchor append requires recovery")
        data = file.read()
        policy_path = directory / "policy.json"
        policy = json.loads(policy_path.read_text(encoding="utf-8")) if policy_path.exists() else None
        result, suffix = proposal(data, policy, timestamp, recorder)
        if result["review_id"] != review_id:
            raise ValueError("log or proposal changed; review again")
        if not result["verdict"]["accepted"]:
            raise ValueError("the kernel refused this anchor; nothing was appended")
        write_pending(directory, result, suffix, len(data))
        file.seek(0, os.SEEK_END)
        file.write(suffix)
        file.flush()
        os.fsync(file.fileno())
        (directory / PENDING).unlink()
        sync_directory(directory)
        return result
