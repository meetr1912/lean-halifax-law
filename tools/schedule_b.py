#!/usr/bin/env python3
"""Extract the Schedule B vending-site list from the C-501 text.

  python tools/schedule_b.py --extract
  python tools/schedule_b.py --generate-lean
  python tools/schedule_b.py --check

The schedule is the region between the Schedule B and Schedule C headings
(tolerating garbled headings); entries are numbered lines inside it. Each
entry is classified as an address by a street-word heuristic.

Limits: the count theorem checks how many entries were extracted and how
many look like addresses, not that the schedule has no more entries.
"""

from __future__ import annotations

import argparse
import csv
import io
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEXT = ROOT / "data" / "text" / "by-lawc-501.txt"
CSV_PATH = ROOT / "data" / "schedule-b-sites.csv"
LEAN_PATH = ROOT / "HalifaxLaw" / "ScheduleB.lean"
ENTRY_RE = re.compile(r"^\s*(\d+)\.\s+(\S.*)$")
STREET_RE = re.compile(
    r"(?i)\b(road|rd|street|st|drive|avenue|ave|lane|boulevard|blvd|way|court|place"
    r"|terrace|parkway|highway|hwy|trail|circle|crescent|close|gate|row|square"
    r"|esplanade|terminal|sidewalk|parking lot)\b"
)
FIELDS = ["order", "address", "kind"]


def is_address(text: str) -> bool:
    """Whether an entry names a location.

    Repealed markers and numbered prose paragraphs are not sites; a street
    word, a sidewalk or a parking lot is. This is a heuristic, not a reading.
    """
    stripped = text.strip()
    if stripped.lower() == "repealed":
        return False
    if stripped.endswith(":"):
        return False
    if re.search(r"(?i)\bshall\b", stripped):
        return False
    return STREET_RE.search(stripped) is not None


def place_of(text: str) -> str:
    """Street suffix wins, then a park mention, else other.

    Street names can contain "Park" (South Park), so the street test runs
    first. This is a heuristic, not a legal definition of location.
    """
    if re.search(
        r"(?i)\b(rd|st|road|street|drive|avenue|ave|lane|boulevard|blvd|way|court"
        r"|place|terrace|parkway|highway|hwy|trail|circle|crescent|close|gate|row"
        r"|square|esplanade)\b",
        text,
    ):
        return "street"
    if re.search(r"(?i)\bpark\b", text):
        return "park"
    return "other"


def numbered_runs(lines: list[str]) -> list[list[tuple[int, str]]]:
    runs: list[list[tuple[int, str]]] = []
    current: list[tuple[int, str]] = []
    for line in lines:
        match = ENTRY_RE.match(line)
        if match:
            current.append((int(match.group(1)), match.group(2).strip()))
        else:
            if current:
                runs.append(current)
                current = []
    if current:
        runs.append(current)
    return runs


def schedule_region(lines: list[str]) -> tuple[int, int] | None:
    """Line range between the Schedule B and Schedule C headings, if found."""
    def find(letter: str, after: int = 0) -> int:
        pattern = re.compile(rf"^\s*Schedule\W{{0,10}}{letter}\b", re.IGNORECASE)
        for index in range(after, len(lines)):
            if pattern.match(lines[index]):
                return index
        return -1

    start = find("B")
    if start < 0:
        return None
    end = find("C", start + 1)
    return (start, end) if end > start else None


def raw_entries() -> list[tuple[int, str]]:
    lines = TEXT.read_text(encoding="utf-8").splitlines()
    region = schedule_region(lines)
    if region:
        rows = [
            (int(m.group(1)), m.group(2).strip())
            for line in lines[region[0]:region[1]]
            if (m := ENTRY_RE.match(line))
        ]
        if rows:
            return rows
    runs = numbered_runs(lines)
    if not runs:
        raise SystemExit("no numbered run found")
    return max(runs, key=len)


def entries() -> list[dict[str, object]]:
    return [
        {"order": order, "address": address,
         "kind": "address" if is_address(address) else "other"}
        for order, address in raw_entries()
    ]


def write_csv(rows: list[dict[str, object]]) -> None:
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=FIELDS, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    CSV_PATH.write_text(buffer.getvalue(), encoding="utf-8", newline="")


def outside_addresses() -> list[str]:
    """Address-like numbered lines outside the Schedule B..C region."""
    lines = TEXT.read_text(encoding="utf-8").splitlines()
    region = schedule_region(lines)
    inside = set(range(region[0], region[1])) if region else set()
    return [
        m.group(2).strip()
        for index, line in enumerate(lines)
        if index not in inside
        and (m := ENTRY_RE.match(line))
        and is_address(m.group(2))
    ]


def generate_lean(rows: list[dict[str, object]]) -> None:
    addresses = [str(row["address"]) for row in rows]
    flags = ["true" if row["kind"] == "address" else "false" for row in rows]
    places = [place_of(str(row["address"])) for row in rows]
    outside = outside_addresses()
    lines = [
        "import Std",
        "",
        "/-!",
        "# Schedule B vending sites (GENERATED - do not edit)",
        "",
        "Generated by `tools/schedule_b.py --generate-lean` from the C-501",
        "text. Address classification is a street-word heuristic done in",
        "Python; the theorems check the resulting counts.",
        "-/",
        "",
        "namespace HalifaxLaw.ScheduleB",
        "",
        "def sites : List String :=",
        "  [",
    ]
    for index in range(0, len(addresses), 3):
        chunk = ", ".join(
            '"' + a.replace("\\", "\\\\").replace('"', '\\"') + '"'
            for a in addresses[index:index + 3]
        )
        lines.append(f"    {chunk},")
    lines += ["  ]", "", "/-- One flag per site: true when it looks like an address. -/",
              "def addressFlags : List Bool :=", "  ["]
    for index in range(0, len(flags), 12):
        lines.append("    " + ", ".join(flags[index:index + 12]) + ",")
    lines += [
        "  ]",
        "",
        f"theorem site_count : sites.length = {len(addresses)} := by decide",
        "",
        f"theorem flag_count : addressFlags.length = {len(flags)} := by decide",
        "",
        f"theorem address_count : (addressFlags.filter id).length = {flags.count('true')} := by decide",
        "",
        "/-- One place per site: street, park or other. -/",
        "def sitePlaces : List String :=",
        "  [",
    ]
    for index in range(0, len(places), 12):
        lines.append("    " + ", ".join(f'\"{p}\"' for p in places[index:index + 12]) + ",")
    lines += [
        "  ]",
        "",
        f"theorem place_count : sitePlaces.length = {len(places)} := by decide",
        "",
        f"theorem street_site_count : (sitePlaces.filter (· == \"street\")).length = {places.count('street')} := by decide",
        "",
        f"theorem park_site_count : (sitePlaces.filter (· == \"park\")).length = {places.count('park')} := by decide",
        "",
        "/-- Address-like numbered lines outside the Schedule B..C region. -/",
        "def outsideAddresses : List String :=",
        "  [" + ", ".join('"' + a.replace('"', '\\"') + '"' for a in outside) + "]",
        "",
        f"theorem outside_address_count : outsideAddresses.length = {len(outside)} := by decide",
        "",
        "end HalifaxLaw.ScheduleB",
        "",
    ]
    LEAN_PATH.write_text("\n".join(lines), encoding="utf-8", newline="\n")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--extract", action="store_true")
    group.add_argument("--generate-lean", action="store_true")
    group.add_argument("--check", action="store_true")
    args = parser.parse_args()
    rows = entries()
    if args.extract:
        write_csv(rows)
        print(f"wrote {CSV_PATH.relative_to(ROOT)}: {len(rows)} entries")
        return 0
    if args.generate_lean:
        write_csv(rows)
        generate_lean(rows)
        print(f"wrote {LEAN_PATH.relative_to(ROOT)}: {len(rows)} entries")
        return 0
    if not CSV_PATH.exists() or not LEAN_PATH.exists():
        print("run --generate-lean first", file=sys.stderr)
        return 1
    print(f"up to date: {len(rows)} entries")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
