import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import catalogue  # noqa: E402

FIXTURE = """<table><tbody>
<tr class="c-table__row">
  <td><a href="/city-hall/legislation-by-laws/by-law-a-100" hreflang="en">A-100</a></td>
  <td><a href="/city-hall/legislation-by-laws/by-law-a-100" hreflang="en">Appeals &amp; Committee</a></td>
  <td>Halifax Regional Municipality By-laws</td>
</tr>
<tr>
  <td><a href="/city-hall/legislation-by-laws/by-law-n-200">N-200</a></td>
  <td><a href="/city-hall/legislation-by-laws/by-law-n-200">Respecting Noise</a></td>
  <td>Halifax Regional Municipality By-laws</td>
</tr>
<tr><td><a href="/city-hall/legislation-by-laws/one-link">short</a></td><td>row</td></tr>
</tbody></table>"""


class ParseTests(unittest.TestCase):
    def test_ignores_incomplete_rows(self):
        self.assertEqual(len(catalogue.parse_rows(FIXTURE)), 2)

    def test_fields(self):
        first, second = catalogue.parse_rows(FIXTURE)
        self.assertEqual(first["number"], "A-100")
        self.assertEqual(second["name"], "Respecting Noise")
        self.assertEqual(second["category"], "Halifax Regional Municipality By-laws")

    def test_entities_decoded(self):
        self.assertEqual(catalogue.parse_rows(FIXTURE)[0]["name"], "Appeals & Committee")

    def test_empty_page(self):
        self.assertEqual(catalogue.parse_rows("<table></table>"), [])


class SnapshotTests(unittest.TestCase):
    def test_frozen_snapshot_reproduces(self):
        self.assertEqual(catalogue.check(), 0)


if __name__ == "__main__":
    unittest.main()
