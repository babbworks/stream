"""Classify the remaining probe corpora with Legal(): authority, fence, amend, conservation (and more).

Standard library only. Run: python3 -I experiments/laws-first-generator/classify_corpora.py [--json] [CORPUS ...]

The 52 vectors and the phase-pairing probes were classified in earlier stages. This runs the other
probe scripts of the repository unchanged, except that (1) writes under the repository are discarded
(the scripts regenerate their own data files), and (2) every kernel replay is observed: the LAST entry
of each distinct log is the probe's candidate, judged by Legal() on the kernel's own pre-state, then
judged by v0.1c. A log replayed twice is counted once (keyed by the log's SHA-256).

Corpora:
  fence          design/frame-fence/probes.py                 reported grants, reserves, promotion, bookkeeping
  crash          design/crash-dead-site/probes.py             absent roles, dead sites
  refusal        atlas batch3 refusal_probes()                63 probes, every refusal code
  authority      atlas batch3 authority_probes()              amend, validity and uses (44 probes)
  authority-sweep atlas batch2 authority_sweep()              grant chains, depth 1 to 3 (45 probes)
  conservation   atlas batch2 quantity_sweep()                21 generated settlement steps
  derivation     atlas batch2 fso_census()                    F, S, O census (64 contexts)
  signatures     verb-table signatures batches 1 to 4         128 examples and the extra absent-role probes

Not corpus entries, never agreement: a candidate the harness could not observe, compound entries, and
shapes outside the modelled clauses are 'not modelled'. Only the candidate is classified; setup entries
that the probe builds with earlier replays are not.
"""
import builtins
import collections
import hashlib
import importlib.util
import io
import json
import runpy
import sys
from contextlib import contextmanager
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import legal_core as lc  # noqa: E402

k01c = lc.k01c


@contextmanager
def no_write():
    """Discard any write under the repository: the probe scripts regenerate their own data files."""
    real_open, real_io_open = builtins.open, io.open

    def guard(real):
        def opener(file, mode="r", *a, **k):
            if any(c in mode for c in "wax+") and str(file).startswith(str(ROOT)):
                return io.BytesIO() if "b" in mode else io.StringIO()
            return real(file, mode, *a, **k)
        return opener
    builtins.open = guard(real_open)
    io.open = guard(real_io_open)
    try:
        yield
    finally:
        builtins.open, io.open = real_open, real_io_open


class Observer:
    def __init__(self):
        self.rows, self.seen, self.label = [], set(), None
        self._run_obs = []

    def install(self):
        self.orig_submit, self.orig_run = k01c.Kernel.submit, k01c.Kernel.run
        obs = self

        def submit(kself, entry):
            try:
                lg = lc.legal(kself, entry["pos"], entry)
            except Exception as exc:
                lg = lc.res("unmodelled", None, f"observer error {type(exc).__name__}: {exc}")
            v = obs.orig_submit(kself, entry)
            obs._run_obs.append({"pos": entry["pos"], "legal": lg, "accepted": v.accepted, "code": v.code, "reason": v.reason})
            return v

        def run(kself, data):
            obs._run_obs = []
            out = obs.orig_run(kself, data)
            if obs._run_obs:
                key = hashlib.sha256(data).hexdigest()
                if key not in obs.seen:
                    obs.seen.add(key)
                    last = dict(obs._run_obs[-1])
                    last["corpus"] = obs.label
                    obs.rows.append(last)
            return out
        k01c.Kernel.submit, k01c.Kernel.run = submit, run

    def uninstall(self):
        k01c.Kernel.submit, k01c.Kernel.run = self.orig_submit, self.orig_run


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, ROOT / path)
    mod = importlib.util.module_from_spec(spec)
    sys.path.insert(0, str(ROOT / path).rsplit("/", 1)[0])
    spec.loader.exec_module(mod)
    return mod


def drivers():
    def fence():
        runpy.run_path(str(ROOT / "design/frame-fence/probes.py"), run_name="__probe__")

    def crash():
        runpy.run_path(str(ROOT / "design/crash-dead-site/probes.py"), run_name="__probe__")

    def batch3(fn):
        def go():
            mod = load("design/mathematical-atlas/scripts/batch3_computations.py", "batch3")
            getattr(mod, fn)()
        return go

    def batch2(fn):
        def go():
            mod = load("design/mathematical-atlas/scripts/batch2_computations.py", "batch2")
            getattr(mod, fn)()
        return go

    def signatures():
        for n in (1, 2, 3, 4):
            mod = load(f"design/verb-table/signatures_batch{n}.py", f"sig{n}")
            if hasattr(mod, "main"):
                mod.main()
    return {"fence": fence, "crash": crash, "refusal": batch3("refusal_probes"), "authority": batch3("authority_probes"),
            "authority-sweep": batch2("authority_sweep"), "conservation": batch2("quantity_sweep"),
            "derivation": batch2("fso_census"), "signatures": signatures}


def run(which=None):
    obs = Observer()
    obs.install()
    errors = {}
    try:
        for name, fn in drivers().items():
            if which and name not in which:
                continue
            obs.label = name
            try:
                with no_write():
                    sink = io.StringIO()
                    real = sys.stdout
                    sys.stdout = sink
                    try:
                        fn()
                    finally:
                        sys.stdout = real
            except SystemExit:
                pass
            except Exception as exc:                    # a driver failure is reported, never hidden in the totals
                errors[name] = f"{type(exc).__name__}: {exc}"
    finally:
        obs.uninstall()
    out = []
    for r in obs.rows:
        bucket, why = lc.bucket_for(r)
        out.append({"corpus": r["corpus"], "v0.1c": "accepted" if r["accepted"] else f"refused {r['code']}",
                    "legal": r["legal"][0], "clause": r["legal"][1], "rule": r["legal"][3], "bucket": bucket, "why": why,
                    "reason": r["reason"]})
    return out, errors


if __name__ == "__main__":
    which = [a for a in sys.argv[1:] if not a.startswith("--")]
    rows, errors = run(which or None)
    if "--json" in sys.argv:
        print(json.dumps({"rows": rows, "errors": errors}, indent=1, sort_keys=True, default=str))
    else:
        print(len(rows), "distinct probe logs observed;", "driver errors:", errors or "none")
        by = collections.Counter((r["corpus"], r["bucket"]) for r in rows)
        for (c, b_), n in sorted(by.items()):
            print(f"{n:5}  {c:16} {b_}")
        print("\n-- divergences by rule --")
        for (b_, rule), n in sorted(collections.Counter((r["bucket"], str(r["rule"])) for r in rows
                                                        if r["bucket"] in ("declared break", "declared relaxation", "undeclared divergence", "open (decision pending)")).items()):
            print(f"{n:5}  {b_}: rule {rule}")
