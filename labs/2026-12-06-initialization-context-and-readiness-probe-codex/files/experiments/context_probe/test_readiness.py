import unittest
import csv
from pathlib import Path

from readiness import assess, load_assessment


class ReadinessAssessmentTests(unittest.TestCase):
    def setUp(self):
        self.rows = load_assessment()

    def test_current_evidence_does_not_establish_first_entry_readiness(self):
        self.assertEqual(assess(self.rows), "not-demonstrated")
        self.assertEqual(len(self.rows), 11)
        self.assertEqual(sum(row["current_status"] == "verified" for row in self.rows), 0)

    def test_only_all_required_verified_gates_demonstrate_candidate_readiness(self):
        completed = [row | {"current_status": "verified"} for row in self.rows]
        self.assertEqual(assess(completed), "candidate-ready-demonstrated")

    def test_missing_gate_is_not_silently_ignored(self):
        with self.assertRaisesRegex(ValueError, "exactly gates R01 through R11"):
            assess(self.rows[:-1])

    def test_duplicate_gate_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "must be unique"):
            assess(self.rows + [self.rows[0]])

    def test_unknown_status_is_rejected(self):
        changed = [row | {"current_status": "assumed"} if row["gate_id"] == "R01" else row
                   for row in self.rows]
        with self.assertRaisesRegex(ValueError, "unknown evidence status"):
            assess(changed)

    def test_missing_current_evidence_is_rejected(self):
        changed = [row | {"current_evidence": ""} if row["gate_id"] == "R01" else row
                   for row in self.rows]
        with self.assertRaisesRegex(ValueError, "current_evidence must be recorded"):
            assess(changed)

    def test_missing_gap_is_rejected_even_for_verified_evidence(self):
        changed = [row | {"current_status": "verified", "current_gap": ""}
                   if row["gate_id"] == "R01" else row for row in self.rows]
        with self.assertRaisesRegex(ValueError, "current_gap must be recorded"):
            assess(changed)

    def test_genesis_case_matrix_covers_each_named_first_entry_failure(self):
        path = Path(__file__).with_name("genesis_readiness_cases.csv")
        with path.open(newline="", encoding="utf-8") as handle:
            cases = list(csv.DictReader(handle))
        self.assertEqual({row["case_id"] for row in cases},
                         {f"G{number:02}" for number in range(1, 12)})
        self.assertTrue(all(row["expected_candidate_behavior"] for row in cases))
        self.assertTrue(all(row["current_v1_behavior_or_evidence"] for row in cases))

    def test_genesis_audit_separates_current_gaps_from_open_policy(self):
        path = Path(__file__).with_name("genesis_readiness_cases.csv")
        with path.open(newline="", encoding="utf-8") as handle:
            cases = {row["case_id"]: row for row in csv.DictReader(handle)}
        self.assertEqual(cases["G01"]["classification"], "positive-path-aligned")
        self.assertEqual(cases["G04"]["classification"], "known-gap")
        self.assertEqual(cases["G09"]["classification"], "policy-gap")
        self.assertTrue(cases["G09"]["open_question"])

    def test_runtime_demonstrated_genesis_cases_link_exact_recorded_evidence(self):
        path = Path(__file__).with_name("genesis_readiness_cases.csv")
        with path.open(newline="", encoding="utf-8") as handle:
            cases = {row["case_id"]: row for row in csv.DictReader(handle)}
        for case_id in ("G02", "G04", "G06"):
            row = cases[case_id]
            self.assertIn("20261206T110321177728Z", row["current_v1_behavior_or_evidence"])
            self.assertIn("labs/2026-12-06-initialization-context-and-readiness-probe-codex/evidence/20261206T110321177728Z", row["source_basis"])

    def test_required_readiness_cannot_be_waived_by_marking_optional(self):
        changed = [row | {"required": "no"} if row["gate_id"] == "R01" else row
                   for row in self.rows]
        with self.assertRaisesRegex(ValueError, "all candidate readiness gates are required"):
            assess(changed)


if __name__ == "__main__":
    unittest.main()
