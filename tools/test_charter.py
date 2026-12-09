import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import charter  # noqa: E402

FIXTURE = """<P><b>1</b> Short title.</P>
<P><b>18 (1)</b> Unless otherwise prescribed.</P>
<P><b>(2)</b> Continuation.</P>
<P><b>(3)</b> Continuation.</P>
<P><b>7A</b> Purposes.</P>
<P><b>79A</b></s>[<b>79D</b>] <b>(1)</b> Renumbered.</P>
<P>SCHEDULE A</P>
<P><b>1</b> Schedule section.</P>
"""


class ParseTests(unittest.TestCase):
    def test_section_starts_only(self):
        numbers = [row["number"] for row in charter.parse_sections(FIXTURE)]
        self.assertEqual(numbers, ["1", "18", "7A", "79A", "79D"])

    def test_schedule_excluded(self):
        numbers = [row["number"] for row in charter.parse_sections(FIXTURE)]
        self.assertEqual(numbers.count("1"), 1)

    def test_subsection_recorded_only_for_one(self):
        rows = charter.parse_sections(FIXTURE)
        self.assertEqual(rows[1]["subsection"], "1")
        self.assertEqual(rows[0]["subsection"], "")

    def test_duplicates_kept(self):
        html = "<P><b>5</b> one</P><P><b>5</b> two</P>"
        self.assertEqual(len(charter.parse_sections(html)), 2)


if __name__ == "__main__":
    unittest.main()
