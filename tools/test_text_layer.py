import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import text_layer  # noqa: E402


class HasTextTests(unittest.TestCase):
    def test_threshold(self):
        self.assertTrue(text_layer.has_text(text_layer.MIN_CHARS))
        self.assertFalse(text_layer.has_text(text_layer.MIN_CHARS - 1))

    def test_empty_page_is_no_text(self):
        self.assertFalse(text_layer.has_text(0))


if __name__ == "__main__":
    unittest.main()
