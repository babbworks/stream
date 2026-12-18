"""Mutation checks: each mutant disables one v2 defect guard and
must kill >=1 test. Run: python3 mutation_check.py"""
import shutil, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).parent
MUTANTS = [
    ("projected-stratum-leak",
     "if act.stratum != Stratum.ENACTED and act.kind in ENACTED_ONLY:",
     "if False:  # mutant: strata leak"),
    ("owner-superuser-bypass",
     "        if expired_only:",
     "        if act.actor == board.owner:  # mutant: owner bypass\n"
     "            return None, next(iter(self.grants.values()))\n"
     "        if expired_only:"),
    ("stranger-close-refuse",
     "    def _do_close_refuse(self, act, b):\n"
     "        bad, grant = self._authority(act, b, \"close_refuse\")\n"
     "        if bad:\n            return bad",
     "    def _do_close_refuse(self, act, b):\n"
     "        bad, grant = self._authority(act, b, \"close_refuse\")\n"
     "        if False:  # mutant\n            return bad"),
    ("stranger-end",
     "    def _do_end(self, act, b):\n"
     "        bad, grant = self._authority(act, b, act.data.get(\"action\", \"end\"))\n"
     "        if bad:\n            return bad",
     "    def _do_end(self, act, b):\n"
     "        bad, grant = self._authority(act, b, act.data.get(\"action\", \"end\"))\n"
     "        if False:  # mutant\n            return bad"),
    ("self-severance",
     "if successor.bid == b.bid:",
     "if False:  # mutant: self-severance destroys books"),
    ("no-profile-child-escape",
     "            if profile is None:\n"
     "                return Verdict.refuse(707, \"Q37 child of profiled parent must \"",
     "            if False:  # mutant: omission escape\n"
     "                return Verdict.refuse(707, \"Q37 child of profiled parent must \""),
    ("marker-only-promotion",
     "        if act.kind in UNMAPPABLE:",
     "        if act.kind in UNMAPPABLE and act.kind != \"promote_stratum\":  # mutant"),
    ("expiry-unenforced",
     "    def expired_at(self, clock: int) -> bool:\n"
     "        return _is_int(self.expiry) and clock > self.expiry",
     "    def expired_at(self, clock: int) -> bool:\n"
     "        return False  # mutant: expiry decorative"),
    ("bridge-verb-mismatch",
     "        if bridge.verb is not None and supplied is not None and \\",
     "        if False and bridge.verb is not None and supplied is not None and \\  # mutant"),
    ("precedence-derivation-skipped",
     "        bad = self._derivation_checks(act, co, board)",
     "        bad = None  # mutant: derivation after/never"),
    ("incremental-digest-not-updated",
     "            self._history_digest = _sha(\n"
     "                bytes.fromhex(self._history_digest)\n"
     "                + canonical_bytes(act.canonical()))",
     "            pass  # mutant: digest frozen"),
    ("typed-values-unchecked",
     "    if not isinstance(m, dict) or m.get(\"type\") not in TYPED_KINDS:",
     "    return None  # mutant: any m passes\n"
     "    if not isinstance(m, dict) or m.get(\"type\") not in TYPED_KINDS:"),
    ("outside-issuance-unscoped",
     "        actions = (\"reserve\" if reserve else \"post\",) + \\\n"
     "            ((\"issue\",) if issuing else ())",
     "        actions = (\"reserve\" if reserve else \"post\",)  # mutant: no issue scope"),
    ("closure-disposition-label",
     "        if not b.books:",
     "        if True:  # mutant: label suffices with books present"),
    ("scope-omission-wildcard",
     "                return Verdict.refuse(704, \"Q23 absence-never-wildcard\",\n"
     "                                      f\"scope.{name} omitted; explicit or OPEN required\")",
     "                pass  # mutant: omission treated as wildcard"),
    ("in-rule-c-boundary-only",
     "        if not member_ok:\n"
     "            return Verdict.refuse(702, \"d-110 in-rule C: member authority \"",
     "        if False:  # mutant: boundary only\n"
     "            return Verdict.refuse(702, \"d-110 in-rule C: member authority \""),
    ("profile-not-frozen",
     "        frozen = copy.deepcopy(profile) if profile is not None else None",
     "        frozen = profile  # mutant: author mutation rewrites board"),
    ("canonical-unit-undeclared",
     "        if unit is None:\n"
     "            return Verdict.refuse(710, \"Q55 canonical unit undeclared for kind\",",
     "        if False:  # mutant: unknown kind mints\n"
     "            return Verdict.refuse(710, \"Q55 canonical unit undeclared for kind\","),
]

for name, old, new in MUTANTS:
    with tempfile.TemporaryDirectory() as td:
        dst = Path(td) / "pkg"
        shutil.copytree(ROOT, dst, ignore=shutil.ignore_patterns(
            "repo-bundle", "__pycache__"))
        f = dst / "stream_kernel" / "kernel.py"
        text = f.read_text()
        assert old in text, name
        assert text.count(old) == 1, (name, text.count(old))
        f.write_text(text.replace(old, new, 1))
        r = subprocess.run([sys.executable, "-m", "unittest", "discover",
                            "-s", "tests"], cwd=dst,
                           capture_output=True, text=True)
        killed = r.returncode != 0
        print(f"{name}: {'KILLED' if killed else 'SURVIVED'}")
        if not killed:
            print(r.stdout[-500:], r.stderr[-500:])
            sys.exit(1)
print(f"{len(MUTANTS)}/{len(MUTANTS)} mutants killed")
