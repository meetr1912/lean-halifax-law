#!/usr/bin/env python3
"""Download Halifax by-law PDFs and extract their text.

The catalogue pages link each instrument's own page, and that page links
the authoritative PDF. PDFs and extracted text are cached under
`data/pdfs/` and `data/text/` (git-ignored); `data/pdf-manifest.csv`
records the URL and SHA-256 of every file so a later run can verify it.

  python tools/pdfs.py --only N-200 M-200 A-700
  python tools/pdfs.py --all
  python tools/pdfs.py --check
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

import pypdf

BASE = "https://www.halifax.ca"
ROOT = Path(__file__).resolve().parent.parent
CATALOGUE = ROOT / "data" / "catalogue.csv"
PDF_DIR = ROOT / "data" / "pdfs"
TEXT_DIR = ROOT / "data" / "text"
MANIFEST = ROOT / "data" / "pdf-manifest.csv"
FIELDS = ["number", "category", "detail_url", "pdf_url", "pdf_file", "text_file",
          "sha256", "bytes", "pages"]
PDF_LINK_RE = re.compile(r'href="([^"]+?\.pdf[^"]*)"', re.IGNORECASE)
PAGE_MARK = "\n<<<PAGE {page}>>>\n"


def fetch(url: str) -> bytes:
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(request, timeout=90) as response:
        return response.read()


def slug(pdf_url: str) -> str:
    name = Path(urllib.parse.urlparse(pdf_url).path).stem
    return re.sub(r"[^A-Za-z0-9._-]+", "-", name).strip("-").lower()


def catalogue_rows() -> list[dict[str, str]]:
    with CATALOGUE.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def pdf_links(html: str) -> list[str]:
    links: list[str] = []
    for href in PDF_LINK_RE.findall(html):
        url = urllib.parse.urljoin(BASE, href)
        if url not in links:
            links.append(url)
    return links


def extract(pdf_path: Path, text_path: Path) -> int:
    reader = pypdf.PdfReader(pdf_path)
    chunks: list[str] = []
    for index, page in enumerate(reader.pages, start=1):
        chunks.append(PAGE_MARK.format(page=index))
        chunks.append(page.extract_text() or "")
    text_path.write_text("".join(chunks), encoding="utf-8", newline="\n")
    return len(reader.pages)


def refresh(numbers: list[str], everything: bool, sleep: float = 0.25) -> None:
    PDF_DIR.mkdir(parents=True, exist_ok=True)
    TEXT_DIR.mkdir(parents=True, exist_ok=True)
    rows = catalogue_rows()
    selected = [r for r in rows if everything or r["number"] in numbers]
    if not selected:
        print("no catalogue rows matched", file=sys.stderr)
        raise SystemExit(1)
    manifest: list[dict[str, object]] = []
    for row in selected:
        detail = urllib.parse.urljoin(BASE, row["url"])
        html = fetch(detail).decode("utf-8", errors="replace")
        links = pdf_links(html)
        if not links:
            print(f"{row['number']}: no PDF link at {detail}", file=sys.stderr)
            continue
        for index, pdf_url in enumerate(links, start=1):
            stem = slug(pdf_url) + ("" if index == 1 else f"-{index}")
            pdf_path = PDF_DIR / f"{stem}.pdf"
            text_path = TEXT_DIR / f"{stem}.txt"
            content = fetch(pdf_url)
            pdf_path.write_bytes(content)
            pages = extract(pdf_path, text_path)
            manifest.append(
                {
                    "number": row["number"],
                    "category": row["category"],
                    "detail_url": detail,
                    "pdf_url": pdf_url,
                    "pdf_file": str(pdf_path.relative_to(ROOT)).replace("\\", "/"),
                    "text_file": str(text_path.relative_to(ROOT)).replace("\\", "/"),
                    "sha256": hashlib.sha256(content).hexdigest(),
                    "bytes": len(content),
                    "pages": pages,
                }
            )
            print(f"{row['number']}: {pdf_url} -> {pdf_path.name} ({pages} pages)",
                  file=sys.stderr)
            time.sleep(sleep)
    old: list[dict[str, object]] = []
    fresh = {str(row["pdf_file"]) for row in manifest}
    if MANIFEST.exists():
        with MANIFEST.open(encoding="utf-8", newline="") as handle:
            old = [row for row in csv.DictReader(handle) if row["pdf_file"] not in fresh]
    combined = sorted(old + manifest, key=lambda row: str(row["pdf_file"]))
    with MANIFEST.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(combined)
    print(f"wrote {MANIFEST.relative_to(ROOT)}: {len(combined)} files", file=sys.stderr)


def check() -> int:
    if not MANIFEST.exists():
        print("no manifest; run with --only or --all first", file=sys.stderr)
        return 1
    with MANIFEST.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    for row in rows:
        pdf_path = ROOT / str(row["pdf_file"])
        text_path = ROOT / str(row["text_file"])
        digest = hashlib.sha256(pdf_path.read_bytes()).hexdigest()
        if digest != row["sha256"]:
            print(f"hash mismatch: {row['pdf_file']}", file=sys.stderr)
            return 1
        before = text_path.read_text(encoding="utf-8")
        pages = extract(pdf_path, text_path)
        after = text_path.read_text(encoding="utf-8")
        if before != after or pages != int(str(row["pages"])):
            print(f"text mismatch: {row['text_file']}", file=sys.stderr)
            return 1
    print(f"{len(rows)} PDFs verified against the manifest")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--only", nargs="+", metavar="NUMBER", help="catalogue numbers")
    group.add_argument("--all", action="store_true", help="every catalogue row")
    group.add_argument("--check", action="store_true", help="verify cached PDFs")
    args = parser.parse_args()
    if args.check:
        return check()
    refresh(args.only or [], args.all)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
