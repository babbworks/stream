"""Reader-side views of a line (spec §0 informative; glyph-sets.md). Not part of the kernel."""
from . import header as hdr

REL = ["in", "is", "may", "to"]
OP = {0: ("∈", "∉"), 1: ("≡", "≢"), 2: ("⊢", "⊬"), 3: ("→", "↛")}
ROOT = {(0, 0): "enter", (0, 1): "exit", (1, 0): "assert", (1, 1): "withdraw",
        (2, 0): "allow", (2, 1): "revoke", (3, 0): "transfer", (3, 1): "reverse"}
PHASE_LETTER = {"instant": "i", "begin": "b", "end": "e", "sample": "s"}


def compact(h: hdr.Header) -> str:
    t = REL[h.R] + ("!" if h.D else "")
    for flag, name in ((h.F, "rep"), (h.S, "res"), (h.M, "pend"), (h.O, "oth")):
        if flag:
            t += "+" + name
    roles = "".join(ch if bit else "-" for ch, bit in zip("sokm", h.roles))
    out = f"{t} {PHASE_LETTER[h.phase]} {roles}"
    if h.estimate:
        out += " ~"
    out += f" d{h.delta}"
    if h.change:
        out += " *"
    return out


def complete(h: hdr.Header) -> str:
    roles = ",".join(ch for ch, bit in zip("sokm", h.roles) if bit) or "-"
    return (f"v=0.1b c={h.c} F={h.F} S={h.S} M={h.M} O={h.O} R={REL[h.R]} D={h.D} "
            f"phase={h.phase} roles={roles} est={h.estimate} chg={h.change} ext={h.extended} delta={h.delta}")


def set_a(h: hdr.Header) -> str:
    g = ("▪" if h.S else "") + ("◇" if h.M else "") + OP[h.R][h.D] + ("†" if h.O else "")
    if h.F:
        g = "⟨" + g + "⟩"
    opens, closes = hdr.PHASES[h.phase]
    return ("⌜" if opens else "") + g + ("⌟" if closes else "") if (opens or closes) else "∶" + g


def set_b(h: hdr.Header) -> str:
    opens, closes = hdr.PHASES[h.phase]
    b1 = h.change << 7 | h.c
    b2 = h.extended << 7 | opens << 6 | closes << 5 | h.roles[0] << 4 | h.roles[1] << 3 | h.roles[2] << 2 | h.roles[3] << 1 | h.estimate
    return chr(0x2800 + b1) + chr(0x2800 + b2)


def reading(h: hdr.Header) -> str:
    words = [w for flag, w in ((h.F, "reported"), (h.S, "physical"), (h.M, "pending")) if flag]
    words.append(ROOT[(h.R, h.D)])
    out = " ".join(words) + (" · another's" if h.O else "")
    if h.phase != "instant":
        out += {"begin": " (started)", "end": " (completed)", "sample": " (reading)"}[h.phase]
    return out
