"""Canonical JSON, v1 rules: sorted keys, no whitespace, integers only."""
import json


class NotCanonical(Exception):
    pass


def dumps(obj) -> str:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def _no_floats(obj):
    if isinstance(obj, float):
        raise NotCanonical("float")
    if isinstance(obj, dict):
        for v in obj.values():
            _no_floats(v)
    elif isinstance(obj, list):
        for v in obj:
            _no_floats(v)


def loads_canonical(text: str):
    """Parse text and require that it is already in canonical form.

    Raises ValueError (not JSON) or NotCanonical."""
    obj = json.loads(text, object_pairs_hook=_no_duplicates)
    _no_floats(obj)
    if dumps(obj) != text:
        raise NotCanonical("not canonical")
    return obj


def _no_duplicates(pairs):
    d = {}
    for k, v in pairs:
        if k in d:
            raise NotCanonical("duplicate key")
        d[k] = v
    return d
