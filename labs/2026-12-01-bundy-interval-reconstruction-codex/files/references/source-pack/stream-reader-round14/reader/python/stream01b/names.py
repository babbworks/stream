"""Names (spec §5.1, build-specs §2): [kind ":"] local, NFC, compared exactly."""
import re
import unicodedata

KIND_RE = re.compile(r"[a-z][a-z0-9-]{0,31}")


class NameError_(Exception):
    pass


def split(name: str):
    """Return (kind or None, local). Raises NameError_ if the name is not valid."""
    if not isinstance(name, str):
        raise NameError_("name must be a string")
    if unicodedata.normalize("NFC", name) != name:
        raise NameError_("name not in NFC")
    kind = None
    local = name
    if ":" in name:
        head, rest = name.split(":", 1)
        if KIND_RE.fullmatch(head):
            kind, local = head, rest
    raw = local.encode("utf-8")
    if not 1 <= len(raw) <= 256:
        raise NameError_("local part must be 1-256 bytes")
    if any(unicodedata.category(ch).startswith("C") or ch.isspace() for ch in local):
        raise NameError_("control or whitespace character")
    return kind, local


def canonical(name: str, default_kind: str) -> str:
    kind, local = split(name)
    return f"{kind or default_kind}:{local}"
