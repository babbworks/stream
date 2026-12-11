import itertools
import unittest

from build_operator_matrix import FIELDS, build_rows


class CandidateOperatorMatrixTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = build_rows()

    def test_matrix_covers_each_of_64_cells_exactly_once(self):
        expected = {
            f"{relation}.{direction}.{modality}.{phase}"
            for relation, direction, modality, phase in itertools.product(
                ("in", "is", "may", "to"),
                ("into", "out"),
                ("actual", "possible"),
                ("instant", "begin", "end", "sample"),
            )
        }
        actual = [row["cell_id"] for row in self.rows]
        self.assertEqual(len(actual), 64)
        self.assertEqual(len(set(actual)), 64)
        self.assertEqual(set(actual), expected)

    def test_instant_defaults_and_unresolved_phases_are_separate(self):
        counts = {}
        for row in self.rows:
            counts[row["status"]] = counts.get(row["status"], 0) + 1
        self.assertEqual(counts, {
            "candidate-instant-default": 16,
            "unsupported-open": 48,
        })
        self.assertTrue(all(row["phase"] == "instant" for row in self.rows
                            if row["status"] == "candidate-instant-default"))

    def test_every_row_has_a_complete_audit_shape(self):
        for row in self.rows:
            self.assertEqual(set(row), set(FIELDS))
            self.assertTrue(all(isinstance(value, str) and value for value in row.values()))
            self.assertIn("12-codeable-unfolding-kernel-plan.md", row["source_basis"])

    def test_possible_projection_never_claims_actual_mutation(self):
        possible = [row for row in self.rows if row["modality"] == "possible"]
        self.assertTrue(all("never actual state or authority" in row["projection"]
                            for row in possible if row["phase"] == "instant"))

    def test_direction_convention_is_explicit_for_transfer(self):
        by_id = {row["cell_id"]: row for row in self.rows}
        self.assertIn("object to subject", by_id["to.into.actual.instant"]["effect_candidate"])
        self.assertIn("subject to object", by_id["to.out.actual.instant"]["effect_candidate"])

    def test_begin_end_and_sample_require_followup_semantics(self):
        unresolved = [row for row in self.rows if row["phase"] != "instant"]
        self.assertTrue(all(row["status"] == "unsupported-open" for row in unresolved))
        self.assertTrue(all(row["unresolved_issue"] != "unresolved" for row in unresolved))


if __name__ == "__main__":
    unittest.main()
