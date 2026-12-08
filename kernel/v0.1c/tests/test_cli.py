"""stream init writes a sealed v0.1c log that the kernel accepts; every theme writes the same bytes.

    python3 -I kernel/v0.1c/tests/test_cli.py
"""
import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE / "cli"))
import stream  # noqa: E402


def run(*args):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        code = stream.main(list(args))
    return code, buf.getvalue()


class Cli(unittest.TestCase):
    def test_init_view_verify(self):
        with tempfile.TemporaryDirectory() as t:
            logs = []
            for theme in ("nasa", "murray", "leibniz", "sumer"):
                d = f"{t}/{theme}"
                code, text = run("init", d, "--log", "log:ops", "--root", "actor:owner", "--theme", theme,
                                 "--pace", "off", "--time", "1796630400")
                self.assertEqual(code, 0, text)
                self.assertIn("0698d3dbb07386f4149b9fc7cf2198180d0a8caf4a756b9301e2f8924650e268", text)
                logs.append((Path(d) / "log.stream").read_bytes())
            self.assertEqual(len(set(logs)), 1)
            code, text = run("verify", f"{t}/nasa")
            self.assertEqual(code, 0)
            self.assertIn("all accepted", text)
            code, text = run("view", f"{t}/nasa", "--verdicts")
            self.assertIn("log:ops", text)
            code, text = run("init", f"{t}/two", "--log", "log:ops", "--root", "actor:owner,actor:auditor",
                             "--pace", "off", "--time", "1796630400")
            self.assertEqual(code, 0, text)
            self.assertIn("root actor:auditor", text)
            with self.assertRaises(SystemExit):
                run("init", f"{t}/nasa", "--log", "log:ops", "--root", "actor:owner", "--pace", "off")


if __name__ == "__main__":
    unittest.main(verbosity=1)
