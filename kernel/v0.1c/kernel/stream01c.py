"""STREAM v0.1c reference kernel, first step: the v0.1b reference kernel reading decoded v0.1c entries.

What changes from v0.1b (spec/versions/v0.1c.md section 13):
- Entries arrive decoded from the v0.1c wire, not as text lines: no text header, so the
  14-bit delta limit (302) is gone (d-061) and the digest is the v0.1c entry digest.
- Quantities keep the unit's step fixed at birth (d-057): no scale widening (412).
- Time anchors are entries (proposal P1): an `is` fact on the log with k = kernel:time,
  written by a root or a holder of `anchor` over the log (d-038), never backwards (203),
  within the anchor grant's limit in seconds (715, proposal P3, d-068).

Step 2 adds: amending a grant in place, with children clipped to the parent's current rights
(d-067, section 6.1); deference warnings 950-952 (d-069, section 6.2); context entries, which
post nothing (d-064); binds and peer pins as entries (P1); batches in both modes (d-064).

Still v0.1b: guards and effects for ordinary entries, and names as identities (the bridge
restores them from the label pack).
"""
# implements: v01c-kernel-pipeline v01c-anchor-authority v01c-anchor-limits v01c-units-steps v01c-grant-amendment v01c-deference v01c-context-entry v01c-batches v01c-bookkeeping-entries
import hashlib
import sys
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "reader" / "python"))
from stream01b import header as hdr, names, writer  # noqa: E402
import copy  # noqa: E402
from stream01b.kernel import BODY_KEYS, Item, Reader, Refusal, Result, parse_qty  # noqa: E402

BODY_KEYS_01C = BODY_KEYS | {"delegated", "context"}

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
                body = entry["body"]
                if isinstance(body.get("k"), str) and body["k"] in KERNEL_PROPS:
                    res = self._bookkeeping(entry)
                elif "context" in body:
                    res = self._context(entry)
                elif body.get("adjust") and fields.get("R") == "may" and "cites" in body:
                    res = self._amend(entry)
                else:
                    res = self._entry(entry, births)
                    if res.accepted and body.get("delegated") and self.grants and self.grants[-1]["pos"] == self.n:
                        self.grants[-1]["delegated"] = True
                res.warnings = self._deference(body)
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
        unknown = set(body) - BODY_KEYS_01C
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
        if b["k"] in ("kernel:pack", "kernel:peer"):
            rec, actor = self._actor(b)
            action = "bind" if b["k"] == "kernel:pack" else "record"
            if not self._is_root(actor) and self._holds(actor, self.log, [action], None, {})[0] != "ok":
                raise Refusal(705, f"{actor} may not {action} in {self.log}")
            store = self.__dict__.setdefault("packs_bound" if action == "bind" else "peers", [])
            store.append(b["m"])
            self.items[self.n] = Item(self.n, h.c, h.phase, actor, rec, b, {}, self.time, kind=action,
                                      effects=[f"{'pack bound' if action == 'bind' else 'peer pinned'}: {b['m']}"])
            return Result(self.n, True, c=h.c)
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

    # ------------------------------------------------------------ step 2
    def submit_batch_01c(self, fields_list, mode=0, digests=None):
        """Mode 0: all or nothing (v0.1b's batch). Mode 1: each entry stands alone (d-064)."""
        digests = digests or [None] * len(fields_list)
        if mode == 1:
            return [self.submit_fact(f, d) for f, d in zip(fields_list, digests)]
        work = copy.deepcopy(self)
        results = [work.submit_fact(f, d) for f, d in zip(fields_list, digests)]
        bad = next((r for r in results if not r.accepted), None)
        if bad is None:
            self.__dict__.update(work.__dict__)
            return results
        out = []
        for d in digests:
            self.n += 1
            reason = f"batch refused: entry {bad.pos} ({bad.code}: {bad.reason})"
            self.refusals[self.n] = {"code": bad.code, "reason": reason, "digest": d, "line": None}
            out.append(Result(self.n, False, bad.code, reason))
        return out

    def _actor(self, b):
        rec = names.canonical(b["rec"], "principal")
        actor = names.canonical(b["for"], "principal") if "for" in b else rec
        for who in {rec, actor}:
            if not self._lookup(who, {}):
                raise Refusal(403, f"{who} is not known to this log")
        return rec, actor

    def _context(self, entry):
        """A context entry holds defaults for later lines; it posts nothing (d-064)."""
        h, b = entry["h"], entry["body"]
        if "rec" not in b:
            raise Refusal(403, "every entry names its recorder (rec)")
        rec, actor = self._actor(b)
        self.items[self.n] = Item(self.n, h.c, h.phase, actor, rec, b, {}, self.time, kind="context",
                                  effects=["context defined; no effect"])
        return Result(self.n, True, c=h.c)

    def _effective(self, g, depth=0):
        """A grant's rights now: its own, clipped by every grant above it (d-067)."""
        acts, lim = set(g["actions"]), g["limit"]
        if g["parent"] is None or depth > int(self.policy.get("step.limit", 100000)):
            return acts, lim
        p = next((x for x in self.grants if x["pos"] == g["parent"]), None)
        if p is None:
            return set(), lim
        pa, pl = self._effective(p, depth + 1)
        acts &= pa
        if pl is not None:
            lim = pl if lim is None else min(lim, pl)
        return acts, lim

    def _holds(self, actor, over, actions, limit, births):
        if self._is_root(actor) or self._owns(actor, over, births):
            return "ok", None
        found = False
        for g in self.grants:
            if g["holder"] != actor or g["over"] != over or not self._grant_live(g):
                continue
            if self._under_pos is not None and g["pos"] != self._under_pos:
                continue
            found = True
            acts, lim = self._effective(g)
            if set(actions) <= acts and (lim is None or (limit is not None and limit <= lim)):
                return "ok", g
        return ("exceeds" if found else "none"), None

    def _amend(self, entry):
        """Amend a grant in place (d-067, section 6.1)."""
        h, b = entry["h"], entry["body"]
        rec, actor = self._actor(b)
        g = next((x for x in self.grants if x["pos"] == b["cites"]), None)
        if g is None or not g["live"]:
            raise Refusal(601, "adjust must cite a live grant")
        if names.canonical(b["s"], "principal") != g["holder"]:
            raise Refusal(601, "an amendment names the same holder as its grant")
        acts = list(b["k"]) if "k" in b else list(g["actions"])
        lim = parse_qty(b["m"]) if b.get("m") is not None else g["limit"]
        uses = b.get("uses", g["uses"])

        def le(a, c):
            return c is None or (a is not None and a <= c)
        narrowing = set(acts) <= set(g["actions"]) and le(lim, g["limit"]) and le(uses, g["uses"])
        if narrowing:
            if not (actor in (g["granter"], g["holder"]) or self._is_root(actor) or self._owns(actor, g["over"], {})):
                raise Refusal(705, f"{actor} may not amend grant #{g['pos']}")
        else:
            verdict, _ = Reader._holds(self, actor, g["over"], acts, lim, {})
            if verdict != "ok" or actor == g["holder"] and not self._is_root(actor):
                raise Refusal(707, "a widened grant exceeds what the amender holds")
        old = (list(g["actions"]), g["limit"], g["uses"])
        g["actions"], g["limit"], g["uses"] = acts, lim, uses
        if "valid" in b:
            g["valid"] = b["valid"]
        self.items[self.n] = Item(self.n, h.c, h.phase, actor, rec, b, {}, self.time, kind="amend",
                                  effects=[f"grant #{g['pos']} amended: {old} -> {(acts, lim, uses)}"])
        self._amended_over = g["over"]
        return Result(self.n, True, c=h.c)

    def _deference(self, body):
        """Warnings 950-952 when someone above a delegate acts in the delegated area (d-069)."""
        it = self.items.get(self.n)
        if it is None or it.kind in ("genesis", "context", "anchor"):
            return []
        over = set(v for v in (it.slots or {}).values() if isinstance(v, str))
        over |= {getattr(self, "_amended_over", None)} if it.kind == "amend" else set()
        self._amended_over = None
        out = []
        for g in self.grants:
            if not (g.get("delegated") and g["live"] and g["over"] in over and it.actor != g["holder"]):
                continue
            above, p = {g["granter"]}, g
            while p and p["parent"] is not None:
                p = next((x for x in self.grants if x["pos"] == p["parent"]), None)
                if p:
                    above.add(p["granter"])
            if not (self._is_root(it.actor) or it.actor in above):
                continue
            out.append({"code": 950, "reason": f"{it.actor} acted in an area delegated to {g['holder']} (grant #{g['pos']})"})
            level = self.policy.get("deference", "warn")
            if level == "reason" and not body.get("reason"):
                out.append({"code": 951, "reason": "acting over a delegate needs a reason under this policy"})
            if level == "acknowledge":
                out.append({"code": 952, "reason": f"pending until {g['holder']} acknowledges #{self.n}"})
        if out:
            self.warnings = getattr(self, "warnings", {})
            self.warnings[self.n] = out
        return out
