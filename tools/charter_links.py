#!/usr/bin/env python3
"""Cross-reference inventory of the HRM Charter main body.

Source: Office of the Legislative Counsel, Halifax Regional Municipality
Charter, S.N.S. 2008, c. 39, consolidated HTML:

  https://nslegislature.ca/sites/default/files/legc/statutes%20HTML/halifax%20regional%20municipality%20charter.htm

The frozen snapshot is ``data/raw/charter.html``; ``data/charter-sections.csv``
lists the main-body section starts (the text before the first SCHEDULE).

  python tools/charter_links.py --refresh   rewrite the CSV and the draft note
  python tools/charter_links.py --check     regenerate and compare, exit 1 on drift
  python tools/charter_links.py --generate-lean
                                            rewrite HalifaxLaw/CharterLinks.lean

Reference forms recognized: ``Section 18``, ``section 79A``,
``subsection 17(1)``, ``clause 20(1A)(a)``, ``paragraphs 79A(2)(a)`` and
``s. 18(3)``.  Bare ``s. N`` / ``ss. N`` occurrences are amendment citations
("2008, c. 39, s. 2"), not cross-references, and are skipped.  Parenthesized
references without a section number (``subsection (4)``) point inside the
enclosing section and are not cross-references either.

This is a reading aid, not an official consolidation and not legal advice.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import html as html_module
import io
import re
import sys
from collections import Counter, OrderedDict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw" / "charter.html"
SECTIONS_CSV = ROOT / "data" / "charter-sections.csv"
LINKS_CSV = ROOT / "data" / "charter-links.csv"
NOTE = ROOT / "notes" / "charter-links-draft.md"
LEAN_PATH = ROOT / "HalifaxLaw" / "CharterLinks.lean"

URL = ("https://nslegislature.ca/sites/default/files/legc/statutes%20HTML/"
       "halifax%20regional%20municipality%20charter.htm")

FIELDS = ["order", "offset", "kind", "target_section", "target_chain",
          "context", "status"]

# Keyword -> kind.  Longest surface form wins in the regex.
KEYWORD_KINDS = {
    "section": "section", "sections": "section",
    "subsection": "subsection", "subsections": "subsection",
    "clause": "clause", "clauses": "clause",
    "subclause": "clause", "subclauses": "clause",
    "paragraph": "paragraph", "paragraphs": "paragraph",
    "subparagraph": "paragraph", "subparagraphs": "paragraph",
    "s.": "section", "ss.": "section",
}

KEYWORD_RE = re.compile(
    r"(?<![\w.])(?P<kw>"
    + "|".join(re.escape(k) for k in sorted(KEYWORD_KINDS, key=len, reverse=True))
    + r")(?=\s)",
    re.IGNORECASE,
)

TOKEN_RE = re.compile(
    r"\s*(?:(?P<num>\d+[A-Z]?)|(?P<paren>\([0-9A-Za-z]+\))"
    r"|(?P<sep>,|;|and\b|or\b|to\b|through\b|-)|(?P<other>\S))",
    re.IGNORECASE,
)
ATTACHED_PAREN_RE = re.compile(r"\s*(\([0-9A-Za-z]+\))")

TAG_RE = re.compile(r"<[^>]*>")
ENTITY_RE = re.compile(r"&[#A-Za-z0-9]+;")

EXTERNAL_TAIL_RE = re.compile(
    r"\s*,?\s*(?:of|under|in)\s+(?:"
    r"(?:the\s+)?[A-Z][\w'\-]*(?:\s+[\w'\-]+){0,10}\s+"
    r"(?:Act|Code|Regulations?)"
    r"|Schedule"
    r")\b"
)


# --------------------------------------------------------------------------
# reading the frozen sources


def main_body(html: str) -> str:
    """Everything before the first SCHEDULE, as in tools/charter.py."""
    end = html.find("SCHEDULE")
    return html if end < 0 else html[:end]


def mask(html: str) -> str:
    """Blank out tags and entities, keeping one character per original byte.

    Offsets into the result are therefore offsets into charter.html, the same
    coordinate system used by data/charter-sections.csv.
    """
    text = TAG_RE.sub(lambda m: " " * len(m.group(0)), html)
    return ENTITY_RE.sub(lambda m: " " * len(m.group(0)), text)


def read_sections() -> list[str]:
    with SECTIONS_CSV.open(encoding="utf-8", newline="") as handle:
        return [row["number"] for row in csv.DictReader(handle)]


def section_key(number: str) -> tuple[int, str]:
    match = re.match(r"(\d+)([A-Z]*)", number)
    return (int(match.group(1)), match.group(2)) if match else (10**9, number)


def ordered_sections(numbers: list[str]) -> list[str]:
    """Distinct section numbers in document order."""
    return list(OrderedDict.fromkeys(numbers))


# --------------------------------------------------------------------------
# parsing references


def add_chain(chain: str, part: str) -> str:
    return part if not chain else f"{chain}({part})"


def parse_targets(text: str, pos: int, sections: list[str]) -> tuple[list[list[str]], int]:
    """Parse the target list after a reference keyword.

    Returns [section, chain] pairs and the end offset of the consumed text.
    A section is None only in the internal bookkeeping of a chain range.
    """
    targets: list[list[str]] = []
    last_sep: str | None = None
    pending_range = False
    i = pos
    while True:
        match = TOKEN_RE.match(text, i)
        if not match:
            break
        token = match.lastgroup
        if token == "num":
            section = match.group("num")
            chain = ""
            j = match.end()
            while True:
                paren = ATTACHED_PAREN_RE.match(text, j)
                if not paren:
                    break
                chain = add_chain(chain, paren.group(1)[1:-1])
                j = paren.end()
            if pending_range and targets:
                expand_section_range(targets, targets[-1], section, sections)
                pending_range = False
            else:
                targets.append([section, chain])
            last_sep = None
            i = j
        elif token == "paren":
            chain = match.group("paren")[1:-1]
            j = match.end()
            while True:
                paren = ATTACHED_PAREN_RE.match(text, j)
                if not paren:
                    break
                chain = add_chain(chain, paren.group(1)[1:-1])
                j = paren.end()
            if pending_range and targets:
                expand_chain_range(targets, targets[-1], chain)
                pending_range = False
            elif last_sep in ("and", "or") and targets:
                targets.append([targets[-1][0], chain])
            else:
                # No section number yet, or a new list item after a comma:
                # this is a reference inside the enclosing section.
                break
            last_sep = None
            i = j
        elif token == "sep":
            sep = match.group(0).strip().lower()
            if sep == ";":
                break
            if sep in ("to", "through", "-"):
                pending_range = True
            last_sep = sep
            i = match.end()
        else:
            break
    return targets, i


def expand_section_range(targets: list[list[str]], start: list[str],
                         end: str, sections: list[str]) -> None:
    lo, hi = section_key(start[0])[0], section_key(end)[0]
    found = [n for n in sections if lo <= section_key(n)[0] <= hi]
    if not found:
        found = [end]
    for number in found:
        targets.append([number, ""])
    if end not in found:
        targets.append([end, ""])


def expand_chain_range(targets: list[list[str]], start: list[str], end: str) -> None:
    section, chain = start
    if chain.isdigit() and end.isdigit():
        for value in range(int(chain) + 1, int(end) + 1):
            targets.append([section, str(value)])
    else:
        targets.append([section, end])


def clean_quote(raw: str) -> str:
    text = TAG_RE.sub(" ", raw)
    text = html_module.unescape(text)
    return re.sub(r"\s+", " ", text).strip()


def quote(html: str, start: int, end: int, before: int = 70, after: int = 90) -> str:
    lo = max(0, start - before)
    hi = min(len(html), end + after)
    # Prefer whole tags, but only move the edges a little so the reference
    # itself is never pushed out of the quote.
    if lo > 0:
        tag_end = html.rfind(">", max(0, lo - 40), lo)
        if tag_end >= 0:
            lo = tag_end + 1
    if hi < len(html):
        tag_start = html.find("<", hi, min(len(html), hi + 40))
        if tag_start >= 0:
            hi = tag_start
    text = clean_quote(html[lo:hi])
    if lo > 0:
        cut = text.find(" ")
        if cut >= 0:
            text = text[cut + 1:]
        text = "..." + text
    if hi < len(html):
        cut = text.rfind(" ")
        if cut >= 0:
            text = text[:cut]
        text = text + "..."
    if len(text) > 200:
        cut = text.rfind(" ", 0, 200)
        text = text[:cut if cut > 0 else 200] + "..."
    return text


def is_external(text: str, end: int) -> bool:
    tail = text[end:end + 160]
    tail = re.sub(r"\s+", " ", tail).replace("[", "").replace("]", "")
    return EXTERNAL_TAIL_RE.match(tail) is not None


def in_citation_history(text: str, start: int) -> bool:
    """True when an ``s.``/``ss.`` token sits in an amendment citation.

    In this consolidation every such token follows a chapter citation
    ("2008, c. 39, s. 2; 2019, c. 19, s. 12").
    """
    before = text[max(0, start - 120):start]
    return re.search(r"\bc{1,2}\.\s*\d", before) is not None


def find_references(html: str, sections: list[str]) -> tuple[list[dict[str, object]], dict[str, int]]:
    body = main_body(html)
    text = mask(body)
    ordered = ordered_sections(sections)
    rows: list[dict[str, object]] = []
    stats = {"citations": 0, "unnumbered": 0}
    for match in KEYWORD_RE.finditer(text):
        keyword = match.group("kw").lower()
        kind = KEYWORD_KINDS[keyword]
        if keyword in ("s.", "ss.") and in_citation_history(text, match.start()):
            # Amendment citation ("2008, c. 39, s. 2"), not a cross-reference.
            stats["citations"] += 1
            continue
        targets, end = parse_targets(text, match.end(), ordered)
        if not targets:
            stats["unnumbered"] += 1
            continue
        external = is_external(text, end)
        context = quote(html, match.start(), end)
        for section, chain in targets:
            rows.append({
                "offset": match.start(),
                "kind": kind,
                "target_section": section,
                "target_chain": chain,
                "context": context,
                "status": "external" if external else "pending",
            })
    return rows, stats


# --------------------------------------------------------------------------
# resolution and rendering


def resolve(rows: list[dict[str, object]], sections: list[str]) -> None:
    known = set(sections)
    for row in rows:
        if row["status"] == "external":
            continue
        row["status"] = "resolved" if row["target_section"] in known else "unresolved"


def csv_text(rows: list[dict[str, object]]) -> str:
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=FIELDS, lineterminator="\n")
    writer.writeheader()
    for order, row in enumerate(rows, start=1):
        writer.writerow({
            "order": order,
            "offset": row["offset"],
            "kind": row["kind"],
            "target_section": row["target_section"],
            "target_chain": row["target_chain"],
            "context": row["context"],
            "status": row["status"],
        })
    return buffer.getvalue()


def section_table(counter: Counter, limit: int | None = None) -> list[str]:
    items = sorted(counter.items(), key=lambda kv: (-kv[1], section_key(kv[0])))
    if limit is not None:
        items = items[:limit]
    lines = ["| section | references |", "| --- | --- |"]
    lines += [f"| {number} | {count} |" for number, count in items]
    return lines


def unresolved_block(rows: list[dict[str, object]], status: str) -> list[str]:
    groups: dict[str, list[dict[str, object]]] = OrderedDict()
    for row in rows:
        if row["status"] == status:
            groups.setdefault(str(row["target_section"]), []).append(row)
    if not groups:
        return ["None.", ""]
    lines = []
    for number, group in sorted(groups.items(), key=lambda kv: (-len(kv[1]), section_key(kv[0]))):
        example = group[0]["context"]
        lines.append(f"- `{number}` ({len(group)} reference{'s' if len(group) != 1 else ''}) "
                     f"- e.g. \"{example}\"")
    lines.append("")
    return lines


def note_text(rows: list[dict[str, object]], sections: list[str], sha: str,
              stats: dict[str, int]) -> str:
    kinds = Counter(str(r["kind"]) for r in rows)
    kind_targets = {kind: {r["target_section"] for r in rows if r["kind"] == kind} for kind in kinds}
    resolved = [r for r in rows if r["status"] == "resolved"]
    unresolved = [r for r in rows if r["status"] == "unresolved"]
    external = [r for r in rows if r["status"] == "external"]
    distinct = {r["target_section"] for r in rows}
    target_counts = Counter(str(r["target_section"]) for r in resolved)

    lines = [
        "<!-- GENERATED - do not edit. Produced by tools/charter_links.py --refresh. -->",
        "",
        "# Charter cross-reference inventory (draft)",
        "",
        f"Source: [Halifax Regional Municipality Charter]({URL}),",
        "S.N.S. 2008, c. 39, consolidated HTML. Frozen snapshot:",
        f"`data/raw/charter.html` (SHA-256 `{sha}`).",
        "",
        "Main body only: the text before the first `SCHEDULE`. Targets are",
        "resolved against the main-body section numbers in",
        f"`data/charter-sections.csv` ({len(ordered_sections(sections))} distinct printed numbers).",
        "",
        "This note is a reading aid, not an official consolidation and not legal",
        "advice.",
        "",
        "## Totals",
        "",
        f"- references: {len(rows)}",
        f"- distinct target sections: {len(distinct)}",
        f"- resolved to a main-body section: {len(resolved)}",
        f"- unresolved: {len(unresolved)}",
        f"- references to another statute: {len(external)}",
        "",
        "Each reference record has `order` (1-based, document order), `offset`",
        "(start of the reference keyword in `data/raw/charter.html`), `kind`,",
        "`target_section`, `target_chain`, a cleaned `context` quote, and",
        "`status` (`resolved`, `unresolved` or `external`).",
        "",
        "## Reference kinds",
        "",
        "| kind | references | distinct target sections |",
        "| --- | --- | --- |",
    ]
    for kind in ("section", "subsection", "clause", "paragraph"):
        lines.append(f"| {kind} | {kinds.get(kind, 0)} | {len(kind_targets.get(kind, ()))} |")
    lines += [
        "",
        "## Ten most-referenced sections",
        "",
        "Resolved references only; ranges are expanded.",
        "",
        *section_table(target_counts, limit=10),
        "",
        "## Unresolved targets",
        "",
        "These target numbers are not among the main-body section starts. A",
        "target may legitimately be in a Schedule: schedules were excluded from",
        "this inventory. Some may be repealed, renumbered or misprinted.",
        "",
        *unresolved_block(rows, "unresolved"),
        "The references to other statutes below are also not resolved to this",
        "Charter; they are listed separately because their target is known to",
        "be another instrument rather than a missing section.",
        "",
        "## References to other statutes",
        "",
        "Detected by an Act, Code, Regulation or Schedule name directly after",
        "the reference. They are outside this Charter and are not counted as",
        "resolved even when the number happens to exist here.",
        "",
        *unresolved_block(rows, "external"),
        "## Method and limits",
        "",
        "- Forms parsed: `Section N`, `subsection N(c)`, `clause N(c)(c)`,",
        "  `paragraph N(c)(c)`, the plural variants, and lists and ranges",
        "  (`Sections 49 to 53`, `subsections 80(1) and (3)`).",
        "- `subclause` is recorded with kind `clause`; `subparagraph` with kind",
        "  `paragraph`. No `paragraph` reference occurs in this snapshot.",
        f"- {stats['citations']} `s.` / `ss.` tokens are amendment citations",
        "  (\"2008, c. 39, s. 2\") and are skipped; a prose form such as",
        "  `s. 18(3)` would be parsed.",
        f"- {stats['unnumbered']} keyword occurrences had no section number",
        "  (`subsection (4)`, `this Section`) and are skipped: they point",
        "  inside the enclosing section, not to another one.",
        "- Resolution is at section level only. The subsection chain is recorded",
        "  as printed but is not checked against the text.",
        "- Section ranges are expanded over the printed numbers between the",
        "  endpoints, so `Sections 247 to 251` includes `250A` and `251A`.",
        "- Schedule-letter references (`Schedule D`) carry no section number",
        "  and are not inventoried.",
        "- Offsets are into `data/raw/charter.html`, the same coordinate system",
        "  as `data/charter-sections.csv`.",
        "",
    ]
    return "\n".join(lines)


# --------------------------------------------------------------------------
# commands


def build() -> tuple[str, str, list[dict[str, object]]]:
    html = RAW.read_bytes().decode("utf-8")
    sections = read_sections()
    rows, stats = find_references(html, sections)
    resolve(rows, sections)
    sha = hashlib.sha256(html.encode("utf-8")).hexdigest()
    return csv_text(rows), note_text(rows, sections, sha, stats), rows


def summary(rows: list[dict[str, object]]) -> str:
    kinds = Counter(str(r["kind"]) for r in rows)
    status = Counter(str(r["status"]) for r in rows)
    parts = [f"{len(rows)} references"]
    parts += [f"{kind} {kinds[kind]}" for kind in ("section", "subsection", "clause", "paragraph") if kinds.get(kind)]
    parts.append(f"resolved {status['resolved']}")
    parts.append(f"unresolved {status['unresolved']}")
    parts.append(f"external {status['external']}")
    return ", ".join(parts)


def refresh() -> int:
    csv_out, note_out, rows = build()
    LINKS_CSV.write_text(csv_out, encoding="utf-8", newline="")
    NOTE.write_text(note_out, encoding="utf-8", newline="\n")
    print(f"wrote {LINKS_CSV.relative_to(ROOT)} and {NOTE.relative_to(ROOT)}: {summary(rows)}")
    return 0


def check() -> int:
    csv_out, note_out, rows = build()
    ok = True
    for path, expected in ((LINKS_CSV, csv_out), (NOTE, note_out)):
        if not path.exists():
            print(f"{path.relative_to(ROOT)} is missing", file=sys.stderr)
            ok = False
        elif path.read_text(encoding="utf-8") != expected:
            print(f"{path.relative_to(ROOT)} does not match the generated output", file=sys.stderr)
            ok = False
    if ok:
        print(f"up to date: {summary(rows)}")
        return 0
    return 1


def generate_lean() -> int:
    with LINKS_CSV.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    statuses = [row["status"] for row in rows]
    resolved = list(dict.fromkeys(r["target_section"] for r in rows if r["status"] == "resolved"))
    external = list(dict.fromkeys(r["target_section"] for r in rows if r["status"] == "external"))
    unresolved = list(dict.fromkeys(r["target_section"] for r in rows if r["status"] == "unresolved"))

    def literal(name: str, values: list[str]) -> list[str]:
        out = [f"def {name} : List String :=", "  ["]
        for index in range(0, len(values), 10):
            out.append("    " + ", ".join(f'"{v}"' for v in values[index:index + 10]) + ",")
        out.append("  ]")
        return out

    lines = [
        "import HalifaxLaw.Charter",
        "",
        "/-!",
        "# Charter cross-reference audit (GENERATED - do not edit)",
        "",
        "Generated by `tools/charter_links.py --generate-lean` from",
        "`data/charter-links.csv`. Statuses are assigned by the Python parser;",
        "these theorems check the exact aggregate they produce, and that every",
        "resolved target is a section printed in the Charter inventory.",
        "-/",
        "",
        "namespace HalifaxLaw.CharterLinks",
        "",
        "set_option maxRecDepth 100000",
        "",
        "/-- (target section, status) for every reference row. -/",
        "def rows : List (String × String) :=",
        "  [",
    ]
    for index in range(0, len(rows), 6):
        chunk = ", ".join(
            f'("{r["target_section"]}", "{r["status"]}")' for r in rows[index:index + 6]
        )
        lines.append(f"    {chunk},")
    lines += [
        "  ]",
        "",
        "def targets (status : String) (rows : List (String × String)) : List String :=",
        "  ((rows.filter (fun r => r.2 == status)).map (·.1)).eraseDups",
        "",
    ]
    lines += literal("expectedResolved", resolved) + [""]
    lines += literal("expectedExternal", external) + [""]
    lines += literal("expectedUnresolved", unresolved) + [""]
    lines += [
        f"theorem row_count : rows.length = {len(rows)} := by decide",
        "",
        f"theorem resolved_count : (targets \"resolved\" rows).length = {len(resolved)} := by decide",
        "",
        f"theorem external_count : (targets \"external\" rows).length = {len(external)} := by decide",
        "",
        "theorem resolved_exact : targets \"resolved\" rows = expectedResolved := by decide",
        "",
        "theorem external_exact : targets \"external\" rows = expectedExternal := by decide",
        "",
        "theorem unresolved_exact : targets \"unresolved\" rows = expectedUnresolved := by decide",
        "",
        "theorem statuses_exhaustive :",
        "    rows.all (fun r => r.2 == \"resolved\" || r.2 == \"external\" || r.2 == \"unresolved\") = true :=",
        "  by decide",
        "",
        "/-- Every resolved target is a section printed in the main-body inventory. -/",
        "theorem every_resolved_target_is_printed :",
        "    expectedResolved.all (fun x => HalifaxLaw.Charter.sections.contains x) = true := by",
        "  decide",
        "",
        "end HalifaxLaw.CharterLinks",
        "",
    ]
    LEAN_PATH.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    print(f"wrote {LEAN_PATH.relative_to(ROOT)}: {len(rows)} rows, "
          f"{len(resolved)} resolved targets, {len(external)} external targets")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--refresh", action="store_true")
    group.add_argument("--check", action="store_true")
    group.add_argument("--generate-lean", action="store_true")
    args = parser.parse_args()
    if args.refresh:
        return refresh()
    if args.generate_lean:
        return generate_lean()
    return check()


if __name__ == "__main__":
    raise SystemExit(main())
