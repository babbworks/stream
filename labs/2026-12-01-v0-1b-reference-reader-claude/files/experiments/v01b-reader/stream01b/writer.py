"""Write an entry line from structured fields (the form used in the vectors)."""
from . import canon, header as hdr

STRUCT_KEYS = {"R", "D", "M", "phase", "stored", "delta"}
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
    st = fields["stored"]
    body = body_of(fields)
    c = hdr.position(st["F"], st["S"], fields["M"], st["O"], REL_INDEX[fields["R"]], fields["D"])
    roles = tuple(1 if key in body else 0 for key in "sokm")
    h = hdr.Header(c=c, phase=fields["phase"], roles=roles, delta=fields.get("delta", 0))
    return hdr.encode(h) + " " + canon.dumps(body)
