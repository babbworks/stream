"""Registry describe: files first, discovery grants nothing."""
import json
import pathlib
import sys
import tempfile
import unittest

APP = pathlib.Path(__file__).resolve().parent.parent / "app"
sys.path.insert(0, str(APP))

import registry_service as rs  # noqa: E402


class RegistryService(unittest.TestCase):
    def test_list_describe_verify(self):
        self.assertTrue(rs.verify()["ok"], rs.verify())
        listed = rs.list_declarations()
        self.assertEqual(listed["authority"], "none")
        self.assertEqual(listed["discovery_grants"], "nothing")
        ids = [d["id"] for d in listed["declarations"]]
        self.assertEqual(ids, ["service/questions", "service/logger",
                               "service/registry", "service/writer",
                               "service/reader", "service/dispatch",
                               "service/returns", "service/review"])
        for ident, status in (("service/dispatch", "available"),
                              ("service/returns", "partial"),
                              ("service/review", "partial")):
            decl = rs.describe(ident)
            self.assertEqual(decl["status"], status)
            self.assertTrue(decl["hash_verified"])
        q = rs.describe("service/questions")
        self.assertTrue(q["hash_verified"])
        ops = {op["name"]: op["status"] for op in q["operations"]}
        self.assertEqual(ops["capture"], "available")
        self.assertEqual(ops["relate"], "unmapped")
        with self.assertRaises(rs.RegistryError):
            rs.describe("service/nope")

    def test_tamper_and_staleness_detected(self):
        data = rs.load()
        data["declarations"][0]["operations"][0]["bridge"] = "bridge/x/9"
        path = pathlib.Path(tempfile.mkdtemp()) / "declarations.json"
        path.write_text(json.dumps(data))
        result = rs.verify(path)
        self.assertFalse(result["ok"])
        self.assertTrue(any("hash mismatch" in p
                            for p in result["problems"]))
        self.assertTrue(any("stale bridge" in p
                            for p in result["problems"]))

    def test_fourth_writer_tab_wired(self):
        html = (APP / "index.html").read_text()
        for marker in ('data-writer-tab="registry">Registry',
                       "renderRegistry", "/api/registry/list",
                       "/api/registry/describe", "/api/registry/verify",
                       "discovery grants nothing"):
            self.assertIn(marker, html)


if __name__ == "__main__":
    unittest.main()
