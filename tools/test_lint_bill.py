import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import lint_bill  # noqa: E402


class BillParseTests(unittest.TestCase):
    def parse(self, text):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "bill.txt"
            path.write_text(text, encoding="utf-8")
            return lint_bill.read_bill(path)

    def test_skips_comments_and_blank_lines(self):
        self.assertEqual(self.parse("# note\namend 4\n\nrepeal 8\n"),
                         [("amend", "4"), ("repeal", "8")])

    def test_rejects_unknown_op(self):
        with self.assertRaises(SystemExit):
            self.parse("frobnicate 4")


class FindingTests(unittest.TestCase):
    def test_insert_collision_and_missing_target(self):
        found = lint_bill.findings([("amend", "4"), ("insert", "8"), ("repeal", "99")],
                                   ["4", "8"])
        self.assertEqual(found, [("insertCollides", "8"), ("targetMissing", "99")])

    def test_duplicate_edit(self):
        self.assertEqual(lint_bill.findings([("amend", "4"), ("repeal", "4")], ["4"]),
                         [("duplicateEdit", "4")])

    def test_clean_bill(self):
        self.assertEqual(lint_bill.findings([("amend", "4"), ("insert", "9")], ["4"]), [])


if __name__ == "__main__":
    unittest.main()
