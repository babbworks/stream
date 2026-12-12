"""Explicitly scoped research keys must not weaken global short-ID checks."""
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

from openpyxl import Workbook

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("stream_concordance", ROOT / "design/tools/concordance.py")
concordance = importlib.util.module_from_spec(spec)
spec.loader.exec_module(concordance)


def workbook(path, sheets):
    wb = Workbook()
    wb.remove(wb.active)
    for title, ids in sheets.items():
        ws = wb.create_sheet(title)
        ws.append(["ID", "Question"])
        for ident in ids:
            ws.append([ident, "example"])
    wb.save(path)


class ScopedResearchKeys(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(dir=ROOT)
        self.directory = Path(self.tmp.name)
        self.old_registers = concordance.REGISTERS
        self.old_scopes = concordance.REGISTER_SCOPES
        concordance.REGISTERS = self.directory
        concordance.REGISTER_SCOPES = self.directory / "concordance-scopes.json"
        concordance.REGISTER_SCOPES.write_text(json.dumps({"qualified_only_workbooks": ["org.xlsx"]}))
        workbook(self.directory / "core.xlsx", {"Questions": ["Q01"]})
        workbook(self.directory / "org.xlsx", {"Questions": ["Q01"], "Scenarios": ["SC-S01"]})

    def tearDown(self):
        concordance.REGISTERS = self.old_registers
        concordance.REGISTER_SCOPES = self.old_scopes
        self.tmp.cleanup()

    def scan(self):
        index = concordance.Index()
        concordance.scan_registers(index)
        return index

    def test_local_key_is_qualified_and_does_not_shadow_global_id(self):
        index = self.scan()
        self.assertIn("Q01", index.defs)
        self.assertIn("core.xlsx", index.defs["Q01"]["home"])
        self.assertIn("org:questions:Q01", index.defs)
        self.assertIn("org:scenarios:SC-S01", index.defs)
        self.assertNotIn("SC-S01", index.defs)
        self.assertNotIn("org:questions:Q01", index.qualified["Q01"])
        self.assertFalse(index.ambiguous)
        self.assertFalse(index.dups)

    def test_unscoped_duplicate_still_fails(self):
        workbook(self.directory / "other.xlsx", {"Questions": ["Q01"]})
        index = self.scan()
        self.assertIn("Q01", index.ambiguous)
        self.assertNotIn("org:questions:Q01", index.qualified["Q01"])
        self.assertTrue(any(p[0] == "error" and p[1] == "Q01" for p in concordance.problems(index)))

    def test_duplicate_inside_a_scoped_sheet_fails(self):
        workbook(self.directory / "org.xlsx", {"Questions": ["Q01", "Q01"]})
        index = self.scan()
        self.assertIn("org:questions:Q01", index.dups)
        self.assertTrue(any(p[0] == "error" and p[1] == "org:questions:Q01" for p in concordance.problems(index)))

    def test_missing_scoped_workbook_fails(self):
        (self.directory / "org.xlsx").unlink()
        with self.assertRaisesRegex(ValueError, "qualified-only workbook missing"):
            self.scan()

    def test_sheet_scope_preserves_other_sheets_global_ids(self):
        workbook(self.directory / "results.xlsx", {"Criteria tree": ["CR-A", "CR-A2"], "Test runs": ["TR07"]})
        concordance.REGISTER_SCOPES.write_text(json.dumps({
            "qualified_only_workbooks": ["org.xlsx"],
            "qualified_only_sheets": {"results.xlsx": ["Criteria tree"]},
        }))
        index = self.scan()
        self.assertIn("results:criteria-tree:CR-A", index.defs)
        self.assertIn("results:criteria-tree:CR-A2", index.defs)
        self.assertNotIn("CR-A2", index.defs)
        self.assertIn("TR07", index.defs)

    def test_missing_scoped_sheet_fails(self):
        concordance.REGISTER_SCOPES.write_text(json.dumps({
            "qualified_only_workbooks": ["org.xlsx"],
            "qualified_only_sheets": {"org.xlsx": ["Missing"]},
        }))
        with self.assertRaisesRegex(ValueError, "qualified-only sheets missing"):
            self.scan()

    def test_trace_groups_distinct_steps_under_one_stable_id(self):
        wb = Workbook()
        ws = wb.active
        ws.title = "Traces"
        ws.append(["Trace ID", "Seed ID", "Step", "Event"])
        ws.append(["TR-01", "SEED-01", 1, "first"])
        ws.append(["TR-01", "SEED-01", 2, "second"])
        wb.save(self.directory / "org.xlsx")
        index = self.scan()
        key = "org:traces:TR-01"
        self.assertIn(key, index.defs)
        self.assertNotIn(key, index.dups)
        self.assertTrue(any(how == "trace-step" for _, how in index.refs[key]))

    def test_duplicate_trace_step_is_an_error(self):
        wb = Workbook()
        ws = wb.active
        ws.title = "Traces"
        ws.append(["Trace ID", "Seed ID", "Step"])
        ws.append(["TR-01", "SEED-01", 1])
        ws.append(["TR-01", "SEED-01", 1])
        wb.save(self.directory / "org.xlsx")
        index = self.scan()
        self.assertIn("org:traces:TR-01", index.dups)


if __name__ == "__main__":
    unittest.main()
