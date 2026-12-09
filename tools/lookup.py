#!/usr/bin/env python3
"""Search the frozen Halifax by-law catalogue.

  python tools/lookup.py --search noise
  python tools/lookup.py --number N-200
  python tools/lookup.py --category Dartmouth
"""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATALOGUE = ROOT / "data" / "catalogue.csv"


def load() -> list[dict[str, str]]:
    with CATALOGUE.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def find(
    rows: list[dict[str, str]],
    search: str | None = None,
    number: str | None = None,
    category: str | None = None,
) -> list[dict[str, str]]:
    result = rows
    if number:
        result = [r for r in result if r["number"].upper() == number.upper()]
    if category:
        needle = category.lower()
        result = [r for r in result if needle in r["category"].lower()]
    if search:
        needle = search.lower()
        result = [
            r
            for r in result
            if needle in r["number"].lower()
            or needle in r["name"].lower()
            or needle in r["category"].lower()
        ]
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--search", help="substring in number, name or category")
    parser.add_argument("--number", help="exact instrument number")
    parser.add_argument("--category", help="category substring")
    args = parser.parse_args()
    rows = find(load(), args.search, args.number, args.category)
    for row in rows:
        print(f"{row['category']:<42} {row['number']:<10} {row['name']}")
        print(f"  https://www.halifax.ca{row['url']}")
    print(f"\n{len(rows)} match(es)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
