"""Mutate pairs.py in a temp copy; each mutant must fail the test suite."""
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
MUTANTS = [
    ("claimed-code check removed",
     "if claimed_code is not None and claimed_code != reading.code:",
     "if False:"),
    ("mode/edge claim unchecked",
     'if claimed_mode is not None and claimed_mode != reading.mode:',
     "if False:"),
    ("unknown category accepted",
     "if src_cat not in CATEGORIES or dst_cat not in CATEGORIES:\n        return None",
     "if src_cat not in CATEGORIES or dst_cat not in CATEGORIES:\n"
     "        return PairReading('X01','exchange','0000','U','normal',None)"),
    ("mode always normal",
     'mode = "normal" if (src_cat, dst_cat) == normal_dir else "reversal"',
     'mode = "normal"'),
    ("direction bit unchecked",
     "if direction_bit not in (0, 1) or direction_bit != d_bit:",
     "if False:"),
    ("accrued-hold unchecked",
     'if status == "accrued" and not held:', "if False:"),
    ("compound 1111 unchecked",
     'if claimed_code != "1111":', "if False:"),
    ("closing given exchange code",
     '"C01": ("op_income", "equity", "closing", None,',
     '"C01": ("op_income", "equity", "closing", "0100",'),
]


def main():
    killed = 0
    for name, old, new in MUTANTS:
        with tempfile.TemporaryDirectory() as td:
            shutil.copytree(HERE, td, dirs_exist_ok=True,
                            ignore=shutil.ignore_patterns("__pycache__"))
            p = os.path.join(td, "stream_kernel/pairs.py")
            src = open(p).read()
            assert old in src, name
            open(p, "w").write(src.replace(old, new, 1))
            r = subprocess.run([sys.executable, "-m", "unittest", "discover",
                                "tests"], cwd=td, capture_output=True, text=True)
            dead = r.returncode != 0
            killed += dead
            print(("KILLED " if dead else "SURVIVED ") + name)
    print(f"{killed}/{len(MUTANTS)} mutants killed")
    return 0 if killed == len(MUTANTS) else 1


if __name__ == "__main__":
    raise SystemExit(main())
