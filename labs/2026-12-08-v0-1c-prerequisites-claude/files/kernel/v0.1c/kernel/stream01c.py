"""STREAM v0.1c reference kernel, first step: the v0.1b reference kernel reading decoded v0.1c entries.

What changes from v0.1b (spec/versions/v0.1c.md section 13):
- Entries arrive decoded from the v0.1c wire, not as text lines: no text header, so the
  14-bit delta limit (302) is gone (d-061) and the digest is the v0.1c entry digest.
- Quantities keep the unit's step fixed at birth (d-057): no scale widening (412).
- Time anchors are entries (proposal P1): an `is` fact on the log with k = kernel:time,
  written by a root or a holder of `anchor` over the log (d-038), never backwards (203),
  within the anchor grant's limit in seconds (715, proposal P3, d-068).

Still v0.1b in this step: guards and effects for ordinary entries, names as identities
(the bridge restores them from the label pack), batches. Amendments (d-067), deference
(d-069), contexts and binds/peer pins as entries come next.
"""
# implements: v01c-kernel-pipeline v01c-anchor-authority v01c-anchor-limits v01c-units-steps
import hashlib
import sys
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "reader" / "python"))
from stream01b import header as hdr, names, writer  # noqa: E402
from stream01b.kernel import BODY_KEYS, Item, Reader, Refusal, Result  # noqa: E402

KERNEL_PROPS = {"kernel:time", "kernel:pack", "kernel:peer"}


class Reader01c(Reader):
    def submit_fact(self, fields, digest=None):
        """Read one decoded entry, given as structured fields (the v0.1b vector form)."""
        self.n += 1
        births = {}
        digest = digest or hashlib.sha256(repr(sorted(fields.items())).encode()).hexdigest()
        try:
            entry = self._structured(fields)
            if "genesis" in entry["body"]:
                res = self._genesis(entry, births)
            else:
                if not self.roots:
                    raise Refusal(210, "the first entry must be GENESIS")
                if isinstance(entry["body"].get("k"), str) and entry["body"]["k"] in KERNEL_PROPS:
                    res = self._bookkeeping(entry)
                else:
                    res = self._entry(entry, births)
            self._ev("commit", c=res.c)
            return res
        except Refusal as r:
            self.refusals[self.n] = {"code": r.code, "reason": r.reason, "digest": digest, "line": None}
            self._ev("refuse", code=r.code, reason=r.reason)
            return Result(self.n, False, r.code, r.reason)

    def _structured(self, f):
        if "genesis" in f:
            return {"h": hdr.Header(c=0, phase="instant"), "body": dict(f)}
        st = f.get("stored") or {"F": 1 if "src" in f else 0, "S": 0, "O": 0}
        body = writer.body_of(f)
        unknown = set(body) - BODY_KEYS
        if unknown:
            raise Refusal(122, f"unknown field {sorted(unknown)[0]!r}")
        c = 64 * st["F"] + 32 * st["S"] + 16 * f["M"] + 8 * st["O"] + 2 * writer.REL_INDEX[f["R"]] + f["D"]
        roles = tuple(1 if k in body else 0 for k in "sokm")
        h = hdr.Header(c=c, phase=f.get("phase", "instant"), roles=roles, delta=f.get("delta", 0),
                       estimate=1 if f.get("estimate") else 0)
        if "m" in body and f["R"] == "to" and "k" in body:
            unit = names.canonical(body["k"], "unit")
            places = len(body["m"].split(".")[1]) if isinstance(body["m"], str) and "." in body["m"] else 0
            if unit in self.scales and places > self.scales[unit]:
                raise Refusal(412, f"{body['m']} is finer than the step of {unit}")
        return {"h": h, "body": body}

    def _bookkeeping(self, entry):
        h, b = entry["h"], entry["body"]
        if b["k"] != "kernel:time":
            raise Refusal(122, f"{b['k']} entries are not read by this kernel step yet")
        rec = names.canonical(b["rec"], "principal")
        actor = names.canonical(b["for"], "principal") if "for" in b else rec
        try:
            t = Decimal(b["m"])
        except Exception:
            raise Refusal(102, "time anchor not readable")
        if self.time is not None and t < self.time:
            raise Refusal(203, "time anchor goes backwards")
        if not self._is_root(actor):
            advance = t - self.time if self.time is not None else Decimal(0)
            may, _ = self._holds(actor, self.log, ["anchor"], Decimal(0), {})
            if may != "ok":
                raise Refusal(705, f"{actor} may not anchor time in {self.log}")
            verdict, grant = self._holds(actor, self.log, ["anchor"], advance, {})
            if verdict != "ok":
                raise Refusal(715, f"the anchor advances the clock by {advance}s, more than {actor}'s grant allows")
            if grant is not None and grant["uses"] is not None:
                grant["uses"] -= 1
        self.time = t
        self.items[self.n] = Item(self.n, h.c, h.phase, actor, rec, b, {}, self.time, kind="anchor",
                                  effects=[f"authority clock set to {t}"])
        self._ev("time.anchor", t=str(t))
        return Result(self.n, True, c=h.c)
