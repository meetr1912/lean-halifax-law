import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import schedule_b  # noqa: E402


class PlaceTests(unittest.TestCase):
    def test_street_address(self):
        self.assertEqual(
            schedule_b.place_of(
                "Crestfield Drive, North Side, 88 metres West of Hammonds Plains Road"
            ),
            "street",
        )

    def test_park_site(self):
        self.assertEqual(
            schedule_b.place_of("Point Pleasant Park - Parking Lot at Black Rock Beach"),
            "park",
        )

    def test_street_wins_over_park_in_name(self):
        # South Park is a street name; the street suffix must win.
        self.assertEqual(
            schedule_b.place_of(
                "On the sidewalk, North side of Spring Garden Rd (Public Gardens) between South Park"
            ),
            "street",
        )

    def test_prose_line_is_other(self):
        self.assertEqual(schedule_b.place_of("A newspaper box shall:"), "other")

    def test_footnote_marker_still_street(self):
        # "*" marks sites where the box must sit behind the sidewalk.
        self.assertEqual(
            schedule_b.place_of("Dresden Row, East Side, 34 metres North of Spring Garden Road *"),
            "street",
        )


class AddressTests(unittest.TestCase):
    def test_repealed_is_not_address(self):
        self.assertFalse(schedule_b.is_address("Repealed"))

    def test_prose_is_not_address(self):
        self.assertFalse(schedule_b.is_address("A newspaper box shall:"))

    def test_parking_lot_is_address(self):
        self.assertTrue(
            schedule_b.is_address("Point Pleasant Park - Parking Lot at Black Rock Beach")
        )


if __name__ == "__main__":
    unittest.main()
