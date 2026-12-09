import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import lookup  # noqa: E402

ROWS = [
    {"category": "Halifax Regional Municipality By-laws", "number": "N-200",
     "name": "Respecting Noise", "url": "/city-hall/legislation-by-laws/by-law-n-200"},
    {"category": "City of Dartmouth By-laws", "number": "M-200",
     "name": "Residential Occupancies", "url": "/city-hall/legislation-by-laws/by-law-m-200-city-dartmouth"},
    {"category": "Halifax Regional Municipality By-laws", "number": "M-200",
     "name": "Standards for Residential Occupancies", "url": "/city-hall/legislation-by-laws/by-law-m-200"},
]


class FindTests(unittest.TestCase):
    def test_number_is_exact_and_case_insensitive(self):
        self.assertEqual(len(lookup.find(ROWS, number="m-200")), 2)
        self.assertEqual(len(lookup.find(ROWS, number="M-20")), 0)

    def test_category_filter(self):
        hits = lookup.find(ROWS, category="dartmouth")
        self.assertEqual([r["number"] for r in hits], ["M-200"])

    def test_search_matches_name(self):
        self.assertEqual(len(lookup.find(ROWS, search="noise")), 1)

    def test_filters_combine(self):
        hits = lookup.find(ROWS, number="M-200", category="Halifax Regional")
        self.assertEqual(len(hits), 1)
        self.assertEqual(hits[0]["name"], "Standards for Residential Occupancies")

    def test_no_filter_returns_all(self):
        self.assertEqual(len(lookup.find(ROWS)), 3)


if __name__ == "__main__":
    unittest.main()
