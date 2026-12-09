#!/usr/bin/env python3
"""Track language versions and compute structural divergence.

  python tools/bilingual.py --check
  python tools/bilingual.py --compare EN.csv FR.csv

`data/language-manifest.csv` records, per instrument, its English URL, its
French URL (if any) and its status: `bilingual` or `single-language`.
Nova Scotia publishes the HRM Charter in English only and the
Municipality's by-laws are English, so today every row is
single-language and no real comparison is possible. The divergence
function and the Lean theorems in `HalifaxLaw/Bilingual.lean` are ready
for federal bilingual sources.

Only section numbers are compared. Wording is never compared, and a
structural match does not establish equivalent legal meaning.
"""

from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "data" / "language-manifest.csv"
STATUSES = {"bilingual", "single-language"}


def load() -> list[dict[str, str]]:
    with MANIFEST.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def validate(rows: list[dict[str, str]]) -> list[str]:
    problems: list[str] = []
    for row in rows:
        name, status = row["instrument"], row["status"]
        if status not in STATUSES:
            problems.append(f"{name}: unknown status {status!r}")
        english, french = row["english_url"].strip(), row["french_url"].strip()
        if not english:
            problems.append(f"{name}: missing English URL")
        if status == "bilingual" and not french:
            problems.append(f"{name}: bilingual without a French URL")
        if status == "single-language" and french:
            problems.append(f"{name}: single-language with a French URL")
    return problems


def divergence(en: list[str], fr: list[str]) -> tuple[list[str], list[str]]:
    """English-only and French-only numbers; order kept, duplicates dropped."""
    distinct_fr = set(fr)
    distinct_en = set(en)
    english_only = [x for x in dict.fromkeys(en) if x not in distinct_fr]
    french_only = [x for x in dict.fromkeys(fr) if x not in distinct_en]
    return english_only, french_only


def read_numbers(path: Path) -> list[str]:
    with path.open(encoding="utf-8", newline="") as handle:
        return [row["number"] for row in csv.DictReader(handle)]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--check", action="store_true")
    group.add_argument("--compare", nargs=2, metavar=("EN_CSV", "FR_CSV"), type=Path)
    args = parser.parse_args()
    if args.check:
        rows = load()
        problems = validate(rows)
        if problems:
            print("\n".join(problems), file=sys.stderr)
            return 1
        bilingual = sum(1 for r in rows if r["status"] == "bilingual")
        print(f"{len(rows)} instruments: {bilingual} bilingual, "
              f"{len(rows) - bilingual} single-language")
        return 0
    english, french = read_numbers(args.compare[0]), read_numbers(args.compare[1])
    english_only, french_only = divergence(english, french)
    print(f"English-only: {english_only}")
    print(f"French-only: {french_only}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
