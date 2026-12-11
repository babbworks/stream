"""Narrow, kernel-replayed Reader entry composer for a single annotated focus."""
import fcntl
import hashlib
import json
import os

import stream


def proposal(data, policy, focus, category, commentary, recorder=None, mode="note", source=None,
             member=None, boundary=None):
    for value, label, limit in ((category, "category", 48), (commentary, "commentary", 4000)):
        if (not isinstance(value, str) or len(value) > limit or
                (not value.strip() and not (mode == "membership" and label == "commentary"))):
            raise ValueError(f"{label} must be non-empty text of at most {limit} characters")
    if mode != "membership" and (not isinstance(focus, str) or not focus.strip() or len(focus) > 160):
        raise ValueError("focus must be non-empty text of at most 160 characters")
    items, entries, register = stream.w.read_log(data)
    if not items or items[-1].get("control") != "seal":
        raise ValueError("log must end with a verified seal")
    status, kernel = stream.replay_kernel(data, policy)
    if status["status"] != "complete" or kernel is None:
        raise ValueError("kernel replay must be available")
    if recorder is None:
        recorder = kernel.roots[0]
    if type(recorder) is not int or recorder not in kernel.roots:
        raise ValueError("recorder must be one of this log's roots")
    if mode not in ("note", "reported", "membership"):
        raise ValueError("mode must be note, reported or membership")
    if mode == "reported":
        if category not in ("Machines / systems", "Things / resources"):
            raise ValueError("reported observations currently require a machine or resource focus")
        if source is None:
            source = kernel.roots[0]
        if type(source) is not int or source not in kernel.roots:
            raise ValueError("reported source must be a principal in this log's GENESIS roots")
        text = f"{category.strip()}: {focus.strip()} — {commentary.strip()}"
        # F=1,S=1 reported `is`: explicit principal source is required.
        fact = {"c": 98, "phase": "instant", "est": False, "roles": "sokm",
                "carry": {"s": {"new": True, "kind": 7}, "o": {"new": True, "kind": 5},
                          "k": {"reg": 2}, "m": {"str": text}},
                "extras": {"rec": {"reg": recorder}, "src": {"reg": source}}}
    elif mode == "membership":
        if type(member) is not int or member not in kernel.sym:
            raise ValueError("choose a member identity that exists in this log")
        if type(boundary) is not int or boundary not in kernel.sym:
            raise ValueError("choose a boundary identity that exists in this log")
        if kernel.sym[boundary].kind != 1:
            raise ValueError("the selected target is not a boundary")
        if member == boundary:
            raise ValueError("an identity cannot be placed inside itself")
        resource = kernel._class(member, {}) == "resource"
        other_owned = not kernel._owns(recorder, member, {})
        cell = (32 if resource else 0) + (8 if other_owned else 0)
        fact = {"c": cell, "phase": "instant", "est": False, "roles": "so",
                "carry": {"s": {"reg": member}, "o": {"reg": boundary}},
                "extras": {"rec": {"reg": recorder}}}
        if commentary.strip():
            fact["extras"]["reason"] = commentary.strip()
        member_label = register[member]
        boundary_label = register[boundary]
        text = f"{member_label} in {boundary_label}"
        if commentary.strip():
            text += f" — {commentary.strip()}"
    else:
        # The descriptive path remains a generic record-class `is` assertion.
        # Category and focus are labels in its text, not kernel types.
        text = f"{category.strip()}: {focus.strip()} — {commentary.strip()}"
        fact = {"c": 2, "phase": "instant", "est": False, "roles": "sokm",
                "carry": {"s": {"new": True, "kind": 5}, "o": {"reg": kernel.log},
                          "k": {"new": True, "kind": 2}, "m": {"str": text}},
                "extras": {"rec": {"reg": recorder}}}
    suffix = stream.w.encode([{"control": "segment", "prev": items[-1]["chain"]},
                              {"entry": [fact]}, {"control": "seal"}])
    combined = data + suffix
    replay_status, verdicts = stream.replay_log(combined, policy)
    position = stream.w.read_log(combined)[1][-1]["pos"]
    verdict = verdicts.get(position)
    if replay_status["status"] != "complete" or verdict is None:
        raise ValueError("could not replay the proposed entry")
    return {"schema": "stream/reader-focus-entry/1",
            "base_sha256": hashlib.sha256(data).hexdigest(),
            "review_id": hashlib.sha256(combined).hexdigest(), "position": position,
            "category": category.strip(), "focus": focus.strip() if isinstance(focus, str) else "", "text": text,
            "mode": mode, "source": source if mode == "reported" else None,
            "member": member if mode == "membership" else None,
            "boundary": boundary if mode == "membership" else None,
            "verdict": stream.verdict_data(verdict)}, suffix


def preview(directory, focus, category, commentary, recorder=None, mode="note", source=None,
            member=None, boundary=None):
    directory = os.fspath(directory)
    if os.path.exists(os.path.join(directory, ".stream-anchor-pending.json")):
        raise ValueError("pending anchor append requires recovery")
    data, _, policy = stream.load(directory)
    return proposal(data, policy, focus, category, commentary, recorder, mode, source,
                    member, boundary)[0]


def commit(directory, focus, category, commentary, review_id, recorder=None, mode="note", source=None,
           member=None, boundary=None):
    if not isinstance(review_id, str):
        raise ValueError("review the proposed entry before recording it")
    directory = os.fspath(directory)
    path = os.path.join(directory, "log.stream")
    if os.path.exists(os.path.join(directory, ".stream-anchor-pending.json")):
        raise ValueError("pending anchor append requires recovery")
    with open(path, "r+b") as file:
        fcntl.flock(file.fileno(), fcntl.LOCK_EX)
        if os.path.exists(os.path.join(directory, ".stream-anchor-pending.json")):
            raise ValueError("pending anchor append requires recovery")
        data = file.read()
        policy_path = os.path.join(directory, "policy.json")
        if os.path.exists(policy_path):
            with open(policy_path, encoding="utf-8") as policy_file:
                policy = json.load(policy_file)
        else:
            policy = None
        result, suffix = proposal(data, policy, focus, category, commentary, recorder, mode, source,
                                  member, boundary)
        if result["review_id"] != review_id:
            raise ValueError("log or entry changed; review again")
        if not result["verdict"]["accepted"]:
            raise ValueError(f"kernel refused this entry ({result['verdict']['code']}); nothing was appended")
        base_size = len(data)
        try:
            file.seek(0, os.SEEK_END)
            file.write(suffix)
            file.flush()
            os.fsync(file.fileno())
        except OSError:
            file.truncate(base_size)
            file.flush()
            os.fsync(file.fileno())
            raise
        return result


def identity_options(directory):
    """Return live existing identities suitable for the membership pickers."""
    data, labels, policy = stream.load(directory)
    status, kernel = stream.replay_kernel(data, policy)
    if status["status"] != "complete" or kernel is None:
        raise ValueError("kernel replay must be available")
    _, _, register = stream.w.read_log(data)
    names = {0: "principal", 1: "boundary", 4: "book", 5: "thing", 7: "resource", 11: "outside book"}
    result = []
    for index, identity in sorted(kernel.sym.items()):
        if index < 13 or identity.kind not in names:
            continue
        path = register[index]
        label = labels.get(path, path) if isinstance(labels, dict) else path
        item = {"register": index, "path": path, "label": label, "kind": names[identity.kind]}
        result.append(item)
    return {"members": result, "boundaries": [item for item in result if item["kind"] == "boundary"]}
