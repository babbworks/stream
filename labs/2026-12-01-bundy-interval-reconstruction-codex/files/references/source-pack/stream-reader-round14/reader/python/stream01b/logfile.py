"""A log on disk: the text file plus its policy pack and bound packs.

    shop.log               the log (one line per entry or framing line)
    shop.log.policy.json   the policy pack named by GENESIS
    shop.log.packs/        packs adopted by bind lines, one file per hash
"""
import hashlib
import json
from pathlib import Path

from . import canon, header as hdr, writer
from .kernel import Reader, Refusal, LogError, Result


def pack_hash(pack: dict) -> str:
    return "sha256:" + hashlib.sha256(canon.dumps(pack).encode("utf-8")).hexdigest()


STARTER = {"births.objects": "allow", "births.books": "allow", "births.kinds": "allow",
           "births.units": "allow", "births.principals": "allow", "class.inference": "location",
           "ownership.for-without-grant": "offer", "resource.second-place": "refuse",
           "issuer": "declared-only", "wire.type": "7-bit-checked", "time.unit": "1s",
           "verbose-genesis": "off", "step.limit": 100000}


class LogFile:
    def __init__(self, path):
        self.path = Path(path)
        self.policy_path = self.path.with_name(self.path.name + ".policy.json")
        self.packs_dir = self.path.with_name(self.path.name + ".packs")

    # -- packs -----------------------------------------------------------
    def _policy(self, h):
        if not self.policy_path.exists():
            return None
        pack = json.loads(self.policy_path.read_text())
        return pack["values"] if pack_hash(pack) == h else None

    def _pack(self, h):
        f = self.packs_dir / (h.split(":", 1)[-1] + ".json")
        if not f.exists():
            return None
        pack = json.loads(f.read_text())
        return pack if pack_hash(pack) == h else None

    def store_pack(self, pack: dict) -> str:
        h = pack_hash(pack)
        self.packs_dir.mkdir(exist_ok=True)
        (self.packs_dir / (h.split(":", 1)[-1] + ".json")).write_text(canon.dumps(pack))
        return h

    # -- reading ---------------------------------------------------------
    def lines(self):
        return self.path.read_text(encoding="utf-8").splitlines() if self.path.exists() else []

    def reader(self):
        r = Reader(policy_resolver=self._policy, pack_resolver=self._pack)
        results = r.open(self.lines())
        return r, results

    # -- writing ---------------------------------------------------------
    def _append(self, text_lines):
        with self.path.open("a", encoding="utf-8") as f:
            for l in text_lines:
                f.write(l + "\n")

    def init(self, root: str, log_name="log:main", time_unit="1s", tz="UTC", t0=None, policy=None):
        if self.path.exists():
            raise FileExistsError(self.path)
        values = dict(STARTER, **(policy or {}))
        values["time.unit"] = time_unit
        pack = {"policy": "stream/0.1b", "values": values}
        self.policy_path.write_text(canon.dumps(pack))
        r = Reader(policy_resolver=self._policy, pack_resolver=self._pack)
        g = {"genesis": {"clock": "system", "log": log_name, "policy": pack_hash(pack), "roots": [root],
                         "seed": f"sha256:{r.K}", "time-unit": time_unit, "tz": tz}, "rec": root}
        lines = [f"STREAM/1 kernel=sha256:{r.K}", writer.line_of(g)]
        res = r.open(lines)
        if not res[-1].accepted:
            self.policy_path.unlink()
            raise Refusal(res[-1].code, res[-1].reason)
        if t0 is not None:
            lines.append(f"STREAM/1 time t={int(t0)}")
        self.path.write_text("\n".join(lines) + "\n", encoding="utf-8")
        return r

    def complete(self, r: Reader, fields: dict) -> dict:
        """Fill in the stored F, S, O bits by asking the kernel (a person never picks them)."""
        f = json.loads(json.dumps(fields))
        if "genesis" in f:
            return f
        f.setdefault("stored", {"F": 1 if "src" in f else 0, "S": 0, "O": 0})
        try:
            derived, _, _ = r.derive(writer.line_of(f))
        except (Refusal, hdr.HeaderError):
            return f
        if derived:
            f["stored"] = derived
        return f

    def preview(self, fields_list):
        """Dry run: what would happen if these entries were appended (a list = one batch)."""
        r, _ = self.reader()
        if len(fields_list) > 1:
            fields_list = [dict(f, batch=f.get("batch") or "preview") for f in fields_list]
        lines, out = [], []
        for fields in fields_list:
            f = self.complete(r, fields)
            try:
                lines.append(writer.line_of(f))
            except hdr.HeaderError as e:
                return [{"accepted": False, "code": e.code, "reason": str(e), "line": None, "fields": f}]
        if len(lines) == 1:
            results = [r.submit(lines[0], dry_run=True)]
        else:
            results = r.submit_batch(lines, dry_run=True)
        for line, res, fields in zip(lines, results, fields_list):
            c, derived, births = res.c, res.derived, res.births
            if not res.accepted:
                try:
                    d, _, b = r.derive(line)
                    if d:
                        n = hdr.header_length(line)
                        h = hdr.decode(line[:n])
                        c = hdr.position(d["F"], d["S"], h.M, d["O"], h.R, h.D)
                        derived, births = d, b
                except (Refusal, hdr.HeaderError):
                    pass
            out.append({"line": line, "accepted": res.accepted, "code": res.code, "reason": res.reason,
                        "c": c, "births": births, "derived": derived, "link": res.link})
        return out

    def append(self, fields_list, delta_auto=True):
        """Append one entry, or a batch (a list of more than one). Refusals are journaled."""
        r, _ = self.reader()
        if len(fields_list) > 1:
            bid = "b" + hashlib.sha256(canon.dumps(fields_list).encode()).hexdigest()[:10]
            fields_list = [dict(f, batch=f.get("batch") or bid) for f in fields_list]
        lines = []
        for fields in fields_list:
            f = self.complete(r, fields)
            try:
                lines.append(writer.line_of(f))
            except hdr.HeaderError as e:
                res = r.refuse_unencodable(canon.dumps(writer.body_of(f)), e.code, str(e))
                self._append([f"STREAM/1 refused pos={res.pos} digest={r.refusals[res.pos]['digest']} code={res.code}"])
                return [res]
        results = [r.submit(lines[0])] if len(lines) == 1 else r.submit_batch(lines)
        out = []
        for line, res in zip(lines, results):
            if res.accepted:
                out.append(line)
            else:
                out.append(f"STREAM/1 refused pos={res.pos} digest={r.refusals[res.pos]['digest']} code={res.code}")
        self._append(out)
        return results

    def anchor(self, t: int):
        self._append([f"STREAM/1 time t={int(t)}"])

    def seal(self):
        r, _ = self.reader()
        h = hashlib.sha256(b"".join(r.segment_bytes)).hexdigest()
        chain = hashlib.sha256((r.chain + h).encode()).hexdigest()
        self._append([f"STREAM/1 seal hash={h} chain={chain}", f"STREAM/1 segment prev={chain}"])
        return chain

    def bind(self, pack: dict, rec: str):
        h = self.store_pack(pack)
        r, _ = self.reader()
        r.bind(h, rec, dry_run=True)
        self._append([f"STREAM/1 bind pack={h} rec={rec}"])
        return h
