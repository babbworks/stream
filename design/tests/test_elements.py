"""Checks for the element index. Run: python3 -m unittest design.tests.test_elements"""
import unittest

from design.tests.support import ALPHA, ROOT, Refused, Repo, RepoCase, elements, registers


class ElementTests(RepoCase):
    def test_marked_pieces_and_questions_get_section_prefixed_ids(self):
        self.assertEqual([(e["id"], e["kind"], e["name"]) for e in elements.collect(self.repo)],
                         [("alpha-log", "definition", "Log"), ("alpha-is-it-enough", "question", "Is it enough?")])

    def test_a_question_without_an_explicit_id_is_refused(self):
        self.write("design/stream/alpha.md", ALPHA.replace("#is-it-enough ", ""))
        with self.assertRaisesRegex(Refused, "Is it enough"):
            elements.collect(self.repo)

    def test_duplicate_ids_are_refused(self):
        self.write("design/stream/alpha.md",
                   ALPHA.replace("### Open", 'More.\n{: #log data-kind="logic" data-name="Again"}\n\n### Open'))
        with self.assertRaisesRegex(Refused, "alpha-log"):
            elements.collect(self.repo)

    def test_headings_inside_code_blocks_are_not_questions(self):
        self.write("design/stream/alpha.md", ALPHA + "\n```\n#### not a question\n```\n")
        self.assertEqual(len(elements.collect(self.repo)), 2)

    def test_check_reports_a_stale_index(self):
        self.assertEqual(self.run_tool("elements", "build")[0], 0)
        self.assertEqual(self.run_tool("elements", "check")[0], 0)
        self.write("design/stream/alpha.md", ALPHA.replace('"Log"', '"Journal"'))
        code, out = self.run_tool("elements", "check")
        self.assertEqual(code, 1)
        self.assertIn("elements.csv", out)


class RealIndexTests(unittest.TestCase):
    def test_the_stream_index_is_complete_and_current(self):
        found = elements.collect(Repo(ROOT))
        self.assertEqual(len(found), 150)
        self.assertEqual(sum(e["kind"] == "question" for e in found), 46)
        self.assertEqual(found, registers.read(ROOT / "design/register/elements.csv"))


if __name__ == "__main__":
    unittest.main()
