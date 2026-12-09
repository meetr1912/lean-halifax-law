import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import articles  # noqa: E402

FIXTURE = """<<<PAGE 1>>>
1. Short title
This By-law may be cited as the Noise By-law.
<<<PAGE 2>>>
6A (1) Subject to section 6, the CAO may delegate under clause 6B(1)(a).
(2) A continuation line, not a heading.
6B. (1) The applicant shall give notice under section 4 of this By-law.
<<<PAGE 3>>>
7. A reference to section 195 of the Halifax Regional Municipality Charter.
8. A reference to section 12 of By-law N-300.
Schedule A
1. A schedule item that must be excluded.
"""


class ExtractTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = Path(self.tmp.name) / "fixture.txt"
        self.path.write_text(FIXTURE, encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def test_heading_forms(self):
        headings, _ = articles.extract_one("fixture", self.path)
        self.assertEqual([h["number"] for h in headings], ["1", "6A", "6B", "7", "8"])

    def test_schedule_excluded(self):
        headings, _ = articles.extract_one("fixture", self.path)
        self.assertEqual(len(headings), 5)

    def test_reference_targets(self):
        _, refs = articles.extract_one("fixture", self.path)
        self.assertEqual([r["target"] for r in refs], ["6", "6B", "4", "195", "12"])

    def test_scope_classification(self):
        _, refs = articles.extract_one("fixture", self.path)
        self.assertEqual([r["scope"] for r in refs],
                         ["internal", "internal", "internal", "charter", "other-bylaw"])

    def test_page_numbers(self):
        _, refs = articles.extract_one("fixture", self.path)
        self.assertEqual(refs[0]["page"], 2)
        self.assertEqual(refs[3]["page"], 3)


class DottedTests(unittest.TestCase):
    def test_levels(self):
        text = "0.0 This by-law\n0.1  Adoption\n3.5.2.1.(2)(a) Clause\n(2) continuation\n"
        self.assertEqual(articles.dotted_headings(text),
                         ["0.0", "0.1", "3.5.2.1.(2)(a)"])

    def test_plain_section_is_not_dotted(self):
        self.assertEqual(articles.dotted_headings("18. (1) Unless otherwise\n"), [])

    def test_bare_number_at_end_of_line(self):
        self.assertEqual(articles.dotted_headings("3.5.2"), ["3.5.2"])

    def test_single_level_is_not_dotted(self):
        self.assertEqual(articles.dotted_headings("14. (1) Text\n"), [])


class ClassifyTests(unittest.TestCase):
    def test_this_bylaw_is_internal(self):
        self.assertEqual(articles.classify(" of this By-law."), "internal")

    def test_charter(self):
        self.assertEqual(articles.classify(" of the Halifax Regional Municipality Charter"), "charter")

    def test_other_bylaw(self):
        self.assertEqual(articles.classify(" of By-law N-300"), "other-bylaw")

    def test_statute(self):
        self.assertEqual(articles.classify(" of the Traffic Safety Act"), "statute")

    def test_default_internal(self):
        self.assertEqual(articles.classify(" and the next section"), "internal")


if __name__ == "__main__":
    unittest.main()
