import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import chart_qa  # noqa: E402

GOOD = """<svg xmlns="http://www.w3.org/2000/svg" width="100" height="50" viewBox="0 0 100 50">
<rect x="10" y="10" width="20" height="5" fill="#000"/>
<line x1="0" y1="25" x2="100" y2="25" stroke="#ccc"/>
<text x="5" y="45">title</text>
</svg>"""

NAN = GOOD.replace('x2="100"', 'x2="NaN"')
OUTSIDE = GOOD.replace('x="10"', 'x="500"')
NO_TEXT = GOOD.replace('<text x="5" y="45">title</text>', "")
MALFORMED = "<svg><rect></svg>"


class ChartTests(unittest.TestCase):
    def check(self, content):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "chart.svg"
            path.write_text(content, encoding="utf-8")
            return chart_qa.check_file(path)

    def test_good_chart(self):
        self.assertEqual(self.check(GOOD), [])

    def test_nan_coordinate(self):
        self.assertTrue(any("not numeric" in p or "not finite" in p for p in self.check(NAN)))

    def test_outside_viewbox(self):
        self.assertTrue(any("outside" in p for p in self.check(OUTSIDE)))

    def test_missing_text(self):
        self.assertTrue(any("no <text>" in p for p in self.check(NO_TEXT)))

    def test_malformed_xml(self):
        self.assertTrue(any("well-formed" in p for p in self.check(MALFORMED)))

    def test_repository_charts(self):
        problems = []
        for path in chart_qa.DEFAULT:
            problems.extend(chart_qa.check_file(path))
        self.assertEqual(problems, [])


if __name__ == "__main__":
    unittest.main()
