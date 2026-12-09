import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import verify_all  # noqa: E402


class StepTests(unittest.TestCase):
    def test_names_unique(self):
        names = [name for name, _ in verify_all.steps()]
        self.assertEqual(len(names), len(set(names)))

    def test_expected_steps_present(self):
        names = {name for name, _ in verify_all.steps()}
        for expected in ("build", "catalogue", "charter", "opendata", "articles",
                         "axioms", "charts", "tests"):
            self.assertIn(expected, names)

    def test_commands_non_empty(self):
        for name, command in verify_all.steps():
            self.assertTrue(command, name)
            self.assertTrue(all(isinstance(part, str) for part in command), name)


if __name__ == "__main__":
    unittest.main()
