import sys
import unittest
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import opendata  # noqa: E402


class FlagTests(unittest.TestCase):
    def test_yes_values(self):
        for value in ("Y", "Yes", "YES", "true", "1"):
            self.assertTrue(opendata.flag(value), value)

    def test_no_values(self):
        for value in ("", "N", "No", None):
            self.assertFalse(opendata.flag(value), value)


class WallClockTests(unittest.TestCase):
    def test_encoded_clock_is_read_directly(self):
        epoch_ms = 1793487900000
        expected = datetime.fromtimestamp(epoch_ms / 1000, tz=timezone.utc)
        self.assertEqual(opendata.local(epoch_ms), expected.replace(tzinfo=None))

    def test_no_shift_applied(self):
        epoch_ms = 1560000000000
        utc_hour = datetime.fromtimestamp(epoch_ms / 1000, tz=timezone.utc).hour
        self.assertEqual(opendata.local(epoch_ms).hour, utc_hour)


class SnapshotTests(unittest.TestCase):
    def test_frozen_snapshots_verify(self):
        self.assertEqual(opendata.check(), 0)


if __name__ == "__main__":
    unittest.main()
