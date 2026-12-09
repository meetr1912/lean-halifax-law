#!/usr/bin/env python3
"""Mechanically validate the generated SVG charts.

  python tools/chart_qa.py [path ...]   default: charts/*.svg

Checks per file:
1. well-formed XML,
2. a numeric viewBox,
3. every rect/line/text coordinate finite and inside the viewBox,
4. a <text> title element.

This is a structural check only: it does not judge whether a chart is
readable or whether its numbers are right.
"""

from __future__ import annotations

import argparse
import math
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT = sorted((ROOT / "charts").glob("*.svg"))
COORDINATES = {
    "rect": ("x", "y", "width", "height"),
    "line": ("x1", "y1", "x2", "y2"),
    "text": ("x", "y"),
    "circle": ("cx", "cy", "r"),
}


def number(value: str) -> float:
    return float(value)


def check_file(path: Path) -> list[str]:
    problems: list[str] = []
    try:
        root = ET.parse(path).getroot()
    except ET.ParseError as error:
        return [f"{path.name}: not well-formed XML: {error}"]
    view_box = root.get("viewBox")
    if not view_box:
        return [f"{path.name}: missing viewBox"]
    try:
        min_x, min_y, width, height = (number(part) for part in view_box.replace(",", " ").split())
    except ValueError:
        return [f"{path.name}: unparsable viewBox {view_box!r}"]
    texts = 0
    for element in root.iter():
        tag = element.tag.rsplit("}", 1)[-1]
        if tag == "text":
            texts += 1
        for attribute in COORDINATES.get(tag, ()):
            raw = element.get(attribute)
            if raw is None:
                continue
            try:
                value = number(raw)
            except ValueError:
                problems.append(f"{path.name}: <{tag} {attribute}={raw!r}> is not numeric")
                continue
            if not math.isfinite(value):
                problems.append(f"{path.name}: <{tag} {attribute}={raw!r}> is not finite")
            if attribute in ("x", "x1", "x2", "cx"):
                if not (min_x <= value <= min_x + width):
                    problems.append(f"{path.name}: <{tag} {attribute}={value}> outside horizontal viewBox")
            elif attribute in ("y", "y1", "y2", "cy"):
                if not (min_y <= value <= min_y + height):
                    problems.append(f"{path.name}: <{tag} {attribute}={value}> outside vertical viewBox")
            elif attribute in ("width", "height", "r"):
                if value < 0 or value > max(width, height):
                    problems.append(f"{path.name}: <{tag} {attribute}={value}> implausible size")
    if texts == 0:
        problems.append(f"{path.name}: no <text> elements")
    return problems


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="*", type=Path, help="SVG files (default charts/*.svg)")
    args = parser.parse_args()
    paths = args.paths or DEFAULT
    if not paths:
        print("no SVG files found", file=sys.stderr)
        return 1
    problems: list[str] = []
    for path in paths:
        problems.extend(check_file(path))
    if problems:
        print("\n".join(problems), file=sys.stderr)
        return 1
    print(f"{len(paths)} chart(s) pass the structural checks")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
