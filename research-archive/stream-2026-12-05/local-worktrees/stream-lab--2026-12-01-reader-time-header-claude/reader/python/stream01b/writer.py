"""Write an entry line from structured fields (the form used in the vectors)."""
from . import canon, header as hdr

STRUCT_KEYS = {"R", "D", "M", "phase", "stored", "delta", "absent", "estimate"}
REL_INDEX = {"in": 0, "is": 1, "may": 2, "to": 3}


def body_of(fields: dict) -> dict:
    body = {k: v for k, v in fields.items() if k not in STRUCT_KEYS}
    if body.get("m", 0) is None:
        body.pop("m")
    return body


def line_of(fields: dict) -> str:
    """Raises header.HeaderError (for example 302) if the header can't be encoded."""
    if "genesis" in fields:
        body = {k: v for k, v in fields.items()}
        h = hdr.Header(c=0, phase="instant", roles=(0, 0, 0, 0))
        return hdr.encode(h) + " " + canon.dumps(body)
    st = fields.get("stored") or {"F": 1 if "src" in fields else 0, "S": 0, "O": 0}
    body = body_of(fields)
    c = hdr.position(st["F"], st["S"], fields["M"], st["O"], REL_INDEX[fields["R"]], fields["D"])
    roles = tuple(1 if key in body else 0 for key in "sokm")
    absent = fields.get("absent") or {}
    absence = tuple(hdr.ABSENCE_CODE[absent.get(key, "present")] for key in "sokm")
    delta = fields.get("delta", 0)
    extended = 1 if any(absence) or delta > hdr.SHORT_MAX else 0
    h = hdr.Header(c=c, phase=fields.get("phase", "instant"), roles=roles, delta=fields.get("delta", 0),
                   estimate=1 if fields.get("estimate") else 0, extended=extended, absence=absence)
    return hdr.encode(h) + " " + canon.dumps(body)
