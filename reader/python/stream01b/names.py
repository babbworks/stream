"""Names (spec §5.1, build-specs §2; folded per gen-spec-2 §2.4
CASE-01): [kind ":"] local, ASCII A-Z folded before comparison, so
book:Ops, Book:ops and book:ops are one name. Local is colon-joined
core segments ([a-z][a-z0-9]*([-_][a-z0-9]+)*, 1-32 chars each);
non-ASCII / outside-grammar locals refuse. The one exact tier:
unit locals (unit:EUR, unit:€) keep case and charset — units are
exact by position, not names. `open` is reserved as a local name.
"""
import re

KIND_RE = re.compile(r"[a-z][a-z0-9-]{0,31}")
_CORE_RE = re.compile(r"[a-z][a-z0-9]*(?:[-_][a-z0-9]+)*")
_FOLD_TABLE = str.maketrans(
    "ABCDEFGHIJKLMNOPQRSTUVWXYZ", "abcdefghijklmnopqrstuvwxyz")


class NameError_(Exception):
    pass


def _fold_ascii(value: str) -> str:
    if any(ord(c) > 127 for c in value):
        raise NameError_(f"name {value!r} is non-ASCII")
    return value.translate(_FOLD_TABLE)


def split(name: str):
    """Return (kind or None, local), folded. Raises NameError_ if
    the name is not valid. A capitalised kind prefix is a kind
    prefix (Book:ops -> ("book", "ops")), never part of the local."""
    if not isinstance(name, str):
        raise NameError_("name must be a string")
    kind = None
    local = name
    if ":" in name:
        head, rest = name.split(":", 1)
        folded_head = _fold_ascii(head) if head.isascii() else None
        if folded_head is not None and KIND_RE.fullmatch(folded_head):
            kind, local = folded_head, rest
    if kind == "unit":
        # Unit value: exact case/charset, legacy bounds only.
        raw = local.encode("utf-8")
        if not 1 <= len(raw) <= 256:
            raise NameError_("local part must be 1-256 bytes")
        if any(c.isspace() or ord(c) < 32 or ord(c) == 127
               for c in local):
            raise NameError_("control or whitespace character")
        return kind, local
    folded = _fold_ascii(local)
    segments = folded.split(":")
    for segment in segments:
        if segment == "open":
            raise NameError_("'open' is reserved; explicit-open is typed")
        if len(segment) > 32 or not _CORE_RE.fullmatch(segment):
            raise NameError_(
                f"local segment {segment!r} outside name grammar "
                "[a-z][a-z0-9]*([-_][a-z0-9]+)* (1-32 chars)")
    return kind, folded


def canonical(name: str, default_kind: str) -> str:
    # A bare unit value under a unit default stays exact, even
    # non-ASCII (unit:€); it is a unit value, not a name.
    if default_kind == "unit" and isinstance(name, str):
        head = name.split(":", 1)[0]
        if ":" not in name or not (
                head.isascii()
                and KIND_RE.fullmatch(_fold_ascii(head))):
            kind, local = split(f"unit:{name}")
            return f"{kind}:{local}"
    kind, local = split(name)
    if kind is None:
        kind = _fold_ascii(default_kind)
        if not KIND_RE.fullmatch(kind):
            raise NameError_(f"default kind {default_kind!r} invalid")
    return f"{kind}:{local}"
