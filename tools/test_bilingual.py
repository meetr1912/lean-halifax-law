import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import bilingual  # noqa: E402


class DivergenceTests(unittest.TestCase):
    def test_fixture(self):
        self.assertEqual(bilingual.divergence(["1", "2", "3", "4"], ["1", "3", "5"]),
                         (["2", "4"], ["5"]))

    def test_identical(self):
        self.assertEqual(bilingual.divergence(["1", "2"], ["1", "2"]), ([], []))

    def test_empty(self):
        self.assertEqual(bilingual.divergence([], []), ([], []))

    def test_duplicates_dropped(self):
        self.assertEqual(bilingual.divergence(["1", "1", "2"], ["2"]), (["1"], []))

    def test_swaps(self):
        en, fr = ["1", "2"], ["2", "3"]
        left, right = bilingual.divergence(en, fr)
        self.assertEqual((left, right), tuple(reversed(bilingual.divergence(fr, en))))


class ManifestTests(unittest.TestCase):
    def test_repository_manifest_is_valid(self):
        self.assertEqual(bilingual.validate(bilingual.load()), [])

    def test_bilingual_without_french_is_rejected(self):
        rows = [{"instrument": "X", "english_url": "e", "french_url": "",
                 "status": "bilingual"}]
        self.assertTrue(bilingual.validate(rows))

    def test_single_language_with_french_is_rejected(self):
        rows = [{"instrument": "X", "english_url": "e", "french_url": "f",
                 "status": "single-language"}]
        self.assertTrue(bilingual.validate(rows))

    def test_unknown_status_is_rejected(self):
        rows = [{"instrument": "X", "english_url": "e", "french_url": "",
                 "status": "maybe"}]
        self.assertTrue(bilingual.validate(rows))


if __name__ == "__main__":
    unittest.main()
