#!/usr/bin/env python3
"""Extract headings and numeric references from extracted by-law text.

Input: `data/text/*.txt` produced by `tools/pdfs.py` (page markers included).
Output: `data/articles/<stem>.csv` and `data/references/<stem>.csv`.

  python tools/articles.py --extract
  python tools/articles.py --check
  python tools/articles.py --generate-lean

Scope is the main body: everything before the first line that starts a
Schedule. Schedules restart numbering, so mixing them in would make a
reference to "section 4" ambiguous.

A reference is recorded only when it carries an explicit number
(`section 6`, `subsection 6B(1)`, `clause 8(1)(c)`). A bare "subsection (2)"
means the current section and is not recorded. References to the Charter,
another by-law or an Act are classified as external and kept out of the
main-body fault list.
"""

from __future__ import annotations

import argparse
import csv
import io
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEXT = ROOT / "data" / "text"
ARTICLES = ROOT / "data" / "articles"
REFERENCES = ROOT / "data" / "references"
MANIFEST = ROOT / "data" / "pdf-manifest.csv"
LEAN_PATH = ROOT / "HalifaxLaw" / "Articles.lean"

PAGE_RE = re.compile(r"<<<PAGE (\d+)>>>")
SCHEDULE_RE = re.compile(r"(?im)^\s*Schedule\s+[\"“]?[A-Z]")
HEADING_RE = re.compile(r"(?m)^(\d+[A-Z]?)(?:\.\s|\s+\(\d+\))")
# Multi-level dotted numbering, as used by F-100 ("3.5.2.1.(2)(a)").
DOTTED_HEADING_RE = re.compile(
    r"^(\d+(?:\.\d+)+)((?:\.?\([0-9A-Za-z]+\))*)\.?(?=\s|$)"
)
REF_RE = re.compile(
    r"(?i)\b(section|subsection|clause|article)\s+(\d+[A-Z]?)"
    r"(?=\s*\(|\s+of\b|\s+shall\b|\s+and\b|\s+or\b|[,;.)]|\s*$)"
)

HEADING_FIELDS = ["order", "number", "page"]
REFERENCE_FIELDS = ["order", "kind", "target", "page", "scope", "context"]


def load_text(path: Path) -> tuple[str, list[tuple[int, int]]]:
    """Return the text and (offset, page) markers."""
    raw = path.read_text(encoding="utf-8")
    pages: list[tuple[int, int]] = []
    parts: list[str] = []
    cursor = 0
    for match in PAGE_RE.finditer(raw):
        parts.append(raw[cursor:match.start()])
        pages.append((sum(len(p) for p in parts), int(match.group(1))))
        parts.append("\n")
        cursor = match.end()
    parts.append(raw[cursor:])
    return "".join(parts), pages


def page_at(pages: list[tuple[int, int]], offset: int) -> int:
    page = 0
    for start, number in pages:
        if start <= offset:
            page = number
        else:
            break
    return page


def main_body(text: str) -> str:
    match = SCHEDULE_RE.search(text)
    return text[: match.start()] if match else text


def dotted_heading(line: str) -> str | None:
    """The leading dotted number of a line, if any (F-100 style)."""
    match = DOTTED_HEADING_RE.match(line)
    if not match:
        return None
    return match.group(1) + match.group(2)


def dotted_headings(text: str) -> list[str]:
    return [h for h in (dotted_heading(line) for line in text.splitlines()) if h]


def classify(tail: str) -> str:
    low = tail.lower()
    if "this by-law" in low:
        return "internal"
    if re.search(r"\bcharter\b", low):
        return "charter"
    if re.search(r"by-?\s*law\s+[a-z]-\d+", low):
        return "other-bylaw"
    if re.search(r"\bact\b", low):
        return "statute"
    return "internal"


def extract_one(stem: str, path: Path) -> tuple[list[dict], list[dict]]:
    text, pages = load_text(path)
    text = main_body(text)
    headings: list[dict] = []
    for match in HEADING_RE.finditer(text):
        headings.append(
            {
                "order": len(headings) + 1,
                "number": match.group(1),
                "page": page_at(pages, match.start()),
            }
        )
    references: list[dict] = []
    for match in REF_RE.finditer(text):
        tail = text[match.end(): match.end() + 60]
        references.append(
            {
                "order": len(references) + 1,
                "kind": match.group(1).lower(),
                "target": match.group(2),
                "page": page_at(pages, match.start()),
                "scope": classify(tail),
                "context": re.sub(r"\s+", " ", tail).strip()[:50],
            }
        )
    return headings, references


def write_csv(path: Path, fields: list[str], rows: list[dict]) -> None:
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=fields, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    path.write_text(buffer.getvalue(), encoding="utf-8", newline="")


def stems() -> list[tuple[str, Path]]:
    with MANIFEST.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    return [(Path(r["text_file"]).stem, ROOT / r["text_file"]) for r in rows]


def extract() -> None:
    ARTICLES.mkdir(parents=True, exist_ok=True)
    REFERENCES.mkdir(parents=True, exist_ok=True)
    for stem, path in stems():
        headings, references = extract_one(stem, path)
        write_csv(ARTICLES / f"{stem}.csv", HEADING_FIELDS, headings)
        write_csv(REFERENCES / f"{stem}.csv", REFERENCE_FIELDS, references)
        internal = [r for r in references if r["scope"] == "internal"]
        targets = {r["target"] for r in internal}
        known = {h["number"] for h in headings}
        missing = sorted(targets - known)
        print(f"{stem}: {len(headings)} headings, {len(references)} refs "
              f"({len(internal)} internal), unresolved {missing}", file=sys.stderr)


def check() -> int:
    for stem, path in stems():
        headings, references = extract_one(stem, path)
        stored_h = (ARTICLES / f"{stem}.csv").read_text(encoding="utf-8")
        stored_r = (REFERENCES / f"{stem}.csv").read_text(encoding="utf-8")
        buffer = io.StringIO()
        writer = csv.DictWriter(buffer, fieldnames=HEADING_FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(headings)
        if buffer.getvalue() != stored_h:
            print(f"headings disagree: {stem}", file=sys.stderr)
            return 1
        buffer = io.StringIO()
        writer = csv.DictWriter(buffer, fieldnames=REFERENCE_FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(references)
        if buffer.getvalue() != stored_r:
            print(f"references disagree: {stem}", file=sys.stderr)
            return 1
    print(f"{len(stems())} by-law text inventories reproduce")
    return 0


def lean_list(items: list[str], indent: str = "    ") -> str:
    return "\n".join(
        f"{indent}{', '.join('\"' + i + '\"' for i in items[k:k + 10])},"
        for k in range(0, len(items), 10)
    )


def lean_name(stem: str) -> str:
    return "".join(part.capitalize() for part in re.split(r"[^A-Za-z0-9]+", stem) if part)


def generate_lean() -> None:
    blocks: list[str] = [
        "import Std",
        "",
        "/-!",
        "# Article inventories and reference faults (GENERATED - do not edit)",
        "",
        "Generated by `tools/articles.py --generate-lean` from",
        "`data/articles/*.csv` and `data/references/*.csv`.",
        "",
        "For each by-law, `faults` lists the distinct internal reference",
        "targets that name no main-body heading. The theorem states the exact",
        "list, so a regression cannot pass silently. `repeated_heading_numbers`",
        "makes repeats visible: a number can occur twice because of an amendment",
        "insert or a numbered list item, so headings are an upper bound and the",
        "fault lists a lower bound.",
        "-/",
        "",
        "namespace HalifaxLaw.Articles",
        "",
    ]
    summary: list[str] = []
    for stem, path in stems():
        headings, references = extract_one(stem, path)
        known = {h["number"] for h in headings}
        numbers = [h["number"] for h in headings]
        repeated = [n for n in dict.fromkeys(numbers) if numbers.count(n) > 1]
        repeated_literal = "[" + ", ".join(f'"{n}"' for n in repeated) + "]"
        internal = [r["target"] for r in references if r["scope"] == "internal"]
        faults = list(dict.fromkeys(t for t in internal if t not in known))
        faults_literal = "[" + ", ".join(f'"{f}"' for f in faults) + "]"
        name = lean_name(stem)
        blocks += [
            f"namespace {name}",
            "",
            "def headings : List String :=",
            "  [",
            lean_list([h["number"] for h in headings]),
            "  ]",
            "",
            "def internalTargets : List String :=",
            "  [",
            lean_list(internal),
            "  ]",
            "",
            "def faults (xs headings : List String) : List String :=",
            "  xs.eraseDups.filter (fun x => !headings.contains x)",
            "",
            f"theorem faults_exact : faults internalTargets headings = {faults_literal} := by decide",
            "",
            f"theorem distinct_heading_count : headings.eraseDups.length = {len(known)} := by decide",
            "",
            f"theorem repeated_heading_numbers : headings.eraseDups.filter (fun x => 1 < (headings.filter (fun y => y == x)).length) = {repeated_literal} := by decide",
            "",
            f"end {name}",
            "",
        ]
        summary.append(f"-- {stem}: {len(headings)} headings, {len(internal)} internal refs, {len(faults)} fault(s)")
    blocks = blocks[:14] + summary + [""] + blocks[14:]
    blocks += ["end HalifaxLaw.Articles", ""]
    LEAN_PATH.write_text("\n".join(blocks), encoding="utf-8", newline="\n")
    print(f"wrote {LEAN_PATH.relative_to(ROOT)}", file=sys.stderr)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--extract", action="store_true")
    group.add_argument("--check", action="store_true")
    group.add_argument("--generate-lean", action="store_true")
    args = parser.parse_args()
    if args.extract:
        extract()
        return 0
    if args.check:
        return check()
    generate_lean()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
