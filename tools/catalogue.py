#!/usr/bin/env python3
"""Freeze and re-check the Halifax Regional Municipality by-law catalogue.

The Municipality publishes its legislation as Drupal table pages at
https://www.halifax.ca/city-hall/legislation-by-laws . This tool records
exactly what the pages said, so later Lean checks work from a frozen
snapshot instead of a moving web page.

  python tools/catalogue.py --refresh   fetch live pages, store raw HTML,
                                        rewrite data/catalogue.csv
  python tools/catalogue.py --check     reparse the stored raw HTML and
                                        compare with the committed CSV

No third-party packages. The parser is deliberately narrow: it reads the
three table cells (number, name, category) and the detail link of each row.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import html
import io
import json
import re
import sys
import time
import urllib.request
from pathlib import Path

BASE = "https://www.halifax.ca/city-hall/legislation-by-laws"
LAND_USE_URL = f"{BASE}/land-use-by-laws"
LAND_USE_CATEGORY = "Land Use By-laws"
ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"
CSV_PATH = ROOT / "data" / "catalogue.csv"
MANIFEST = ROOT / "data" / "source-manifest.json"

# The catalogue's own category filters. The unfiltered listing is crawled
# as well; records are de-duplicated by detail URL across all sources.
CATEGORIES = {
    "": "All legislation",
    "124": "Halifax Regional Municipality By-laws",
    "121": "City of Dartmouth By-laws",
    "122": "City of Halifax Ordinances",
    "120": "Town of Bedford By-laws",
    "123": "Halifax County Municipality By-laws",
    "901": "Administrative Orders",
    "911": "Administrative Order Street Closures",
}

MAX_PAGES = 40
ROW_RE = re.compile(r"(?s)<tr[^>]*>(.*?)</tr>")
LINK_RE = re.compile(
    r'(?s)<a href="(/city-hall/legislation-by-laws/[^"#?]+)"[^>]*>(.*?)</a>'
)
TD_RE = re.compile(r"(?s)<td[^>]*>(.*?)</td>")
PLAN_AREA_RE = re.compile(
    r'(?s)<a href="((?:/index\.php)?/about-halifax/[^"]*community-plan-areas/[^"]+)"[^>]*>(.*?)</a>'
)
TAG_RE = re.compile(r"<[^>]+>")


def clean(text: str) -> str:
    text = TAG_RE.sub("", text)
    text = html.unescape(text)
    return re.sub(r"\s+", " ", text).strip()


def parse_rows(html: str) -> list[dict[str, str]]:
    """Extract (number, name, category, url) from one catalogue page."""
    out: list[dict[str, str]] = []
    for row in ROW_RE.findall(html):
        links = LINK_RE.findall(row)
        if len(links) < 2:
            continue
        url, number = links[0][0], clean(links[0][1])
        _, name = links[1][0], clean(links[1][1])
        cells = TD_RE.findall(row)
        category = clean(cells[-1]) if cells else ""
        out.append({"number": number, "name": name, "category": category, "url": url})
    return out


def canonical_plan_area_url(href: str) -> str:
    """Drop the /index.php prefix so both published forms are one record."""
    return href.replace("/index.php/about-halifax/", "/about-halifax/", 1)


def parse_plan_areas(html: str) -> list[dict[str, str]]:
    """Extract the Land Use By-laws plan-area entries.

    The listing is a plain list, not a table. Each record is keyed by the
    plan-area slug, which is stable when entries are reordered.
    """
    seen: dict[str, dict[str, str]] = {}
    for href, text in PLAN_AREA_RE.findall(html):
        url = canonical_plan_area_url(href)
        if url.rstrip("/").endswith("community-plan-areas"):
            continue
        number = url.rstrip("/").rsplit("/", 1)[-1]
        seen.setdefault(
            url,
            {"number": number, "name": clean(text), "category": LAND_USE_CATEGORY, "url": url},
        )
    return list(seen.values())


def fetch(url: str) -> str:
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(request, timeout=60) as response:
        return response.read().decode("utf-8", errors="replace")


def slug(category: str, page: int) -> str:
    return f"catalogue-{category or 'all'}-p{page}.html"


def crawl() -> None:
    RAW.mkdir(parents=True, exist_ok=True)
    manifest: list[dict[str, object]] = []
    records: dict[str, dict[str, str]] = {}
    for category, label in CATEGORIES.items():
        for page in range(MAX_PAGES):
            url = f"{BASE}?page={page}" + (f"&category={category}" if category else "")
            html = fetch(url)
            rows = parse_rows(html)
            if not rows:
                break
            path = RAW / slug(category, page)
            path.write_text(html, encoding="utf-8", newline="\n")
            manifest.append(
                {
                    "url": url,
                    "file": str(path.relative_to(ROOT)).replace("\\", "/"),
                    "sha256": hashlib.sha256(html.encode("utf-8")).hexdigest(),
                    "bytes": len(html.encode("utf-8")),
                    "category": label,
                    "page": page,
                }
            )
            for row in rows:
                records.setdefault(row["url"], row)
            print(f"{label} page {page}: {len(rows)} rows", file=sys.stderr)
            time.sleep(0.25)
    # Land Use By-laws: a separate listing, a plain list rather than a table.
    html = fetch(LAND_USE_URL)
    path = RAW / "land-use-catalogue-p0.html"
    path.write_text(html, encoding="utf-8", newline="\n")
    manifest.append(
        {
            "url": LAND_USE_URL,
            "file": str(path.relative_to(ROOT)).replace("\\", "/"),
            "sha256": hashlib.sha256(html.encode("utf-8")).hexdigest(),
            "bytes": len(html.encode("utf-8")),
            "category": LAND_USE_CATEGORY,
            "page": 0,
        }
    )
    plan_areas = parse_plan_areas(html)
    for row in plan_areas:
        records.setdefault(row["url"], row)
    print(f"{LAND_USE_CATEGORY}: {len(plan_areas)} plan areas", file=sys.stderr)
    write_csv(sorted(records.values(), key=lambda r: (r["category"], r["number"], r["url"])))
    MANIFEST.write_text(
        json.dumps({"fetched_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                    "sources": manifest}, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"wrote {len(records)} records", file=sys.stderr)


def write_csv(rows: list[dict[str, str]]) -> None:
    CSV_PATH.parent.mkdir(parents=True, exist_ok=True)
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=["category", "number", "name", "url"],
                           lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    CSV_PATH.write_text(buffer.getvalue(), encoding="utf-8", newline="")


def check() -> int:
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    records: dict[str, dict[str, str]] = {}
    for entry in manifest["sources"]:
        path = ROOT / entry["file"]
        html = path.read_bytes().decode("utf-8")
        digest = hashlib.sha256(html.encode("utf-8")).hexdigest()
        if digest != entry["sha256"]:
            print(f"hash mismatch: {entry['file']}", file=sys.stderr)
            return 1
        rows = parse_plan_areas(html) if "land-use-catalogue" in entry["file"] else parse_rows(html)
        for row in rows:
            records.setdefault(row["url"], row)
    expected = CSV_PATH.read_text(encoding="utf-8")
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=["category", "number", "name", "url"],
                            lineterminator="\n")
    writer.writeheader()
    writer.writerows(sorted(records.values(), key=lambda r: (r["category"], r["number"], r["url"])))
    if buffer.getvalue() != expected:
        print("catalogue.csv does not match the stored snapshot", file=sys.stderr)
        return 1
    print(f"catalogue.csv matches {len(records)} records from "
          f"{len(manifest['sources'])} stored pages")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--refresh", action="store_true", help="fetch live pages")
    group.add_argument("--check", action="store_true", help="verify the frozen snapshot")
    args = parser.parse_args()
    if args.refresh:
        crawl()
        return 0
    return check()


if __name__ == "__main__":
    raise SystemExit(main())
