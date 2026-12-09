# Land Use By-laws source inventory

## Source

Halifax Regional Municipality, Land Use By-laws:
https://www.halifax.ca/city-hall/legislation-by-laws/land-use-by-laws

Fetched 2026-12-08 with Python `urllib` (User-Agent `Mozilla/5.0`), HTTP 200,
`text/html; charset=utf-8`. The raw listing HTML is frozen as a new file:

- `data/raw/land-use-catalogue-p0.html`
- 185,031 bytes
- SHA-256 `4104568603d1cd8acb7588d860500beff99e47f621634722f303f838abe254c0`

This page is not part of the main by-law catalogue snapshot; `notes/catalogue.md`
already records that Land Use By-laws are on a separate page.

## What the page contains

- **No table.** The 22 entries are a plain `<ul>` of
  `<li><a href="...">Name</a> ...</li>` items inside the main article, under
  the heading “Plan areas in the Halifax Regional Municipality”. There are
  zero `<table>`, `<tr>` or `<td>` elements on the page.
- **22 planning areas**, each linking to a community-plan-area detail page.
- **No pagination and no category filter.** There is no pager markup.
  `?page=1` and `?category=124` return the same 22 entries as the bare URL,
  so the parameters are accepted but ignored.
- **Detail pages link PDFs.** All 22 detail links were fetched: 22/22 returned
  HTTP 200. Across their article bodies there are 53 direct `href="...pdf"`
  links and 175 `/media/<id>` links. `/media/<id>` resolves to a PDF: for
  example `/media/90809` ends at
  `https://www.halifax.ca/sites/default/files/documents/about-the-city/regional-community-planning/bedford_mps_gflum_28may2025to.pdf`
  with `Content-Type: application/pdf`.
- **Instrument links.** Classifying anchors by their text found at least one
  Municipal Planning Strategy link on 21 of 22 pages and at least one Land
  Use By-law link on 22 of 22 pages (24 MPS anchors and 27 LUB anchors in
  total; Downtown Halifax and Regional Centre link more than one). The
  remaining 188 anchors are maps, schedules and related documents.
- **Conditions of use.** The detail pages state that the documents are
  “electronic consolidations of the official copies” and “unofficial copies
  … provided for reference purposes only”. They are not an official
  consolidation, and this note does not treat them as one.

## Sample of entries (first 15 in listing order)

Document counts are from a live fetch of each detail page on 2026-12-08:
`pdf` = direct `.pdf` hrefs, `media` = `/media/<id>` hrefs.

| # | Plan area | Detail path | pdf | media |
| ---: | --- | --- | ---: | ---: |
| 1 | Beaver Bank, Hammonds Plains and Upper Sackville | `/about-halifax/regional-community-planning/community-plan-areas/beaver-bank-hammonds-plains-upper` | 5 | 9 |
| 2 | Bedford | `/about-halifax/regional-community-planning/community-plan-areas/bedford-plan-area` | 3 | 3 |
| 3 | Planning District 5 (Chebucto Peninsula) | `/about-halifax/regional-community-planning/community-plan-areas/planning-district-5-chebucto` | 5 | 3 |
| 4 | Cole Harbour/Westphal | `/about-halifax/regional-community-planning/community-plan-areas/cole-harbourwestphal-plan-area` | 1 | 6 |
| 5 | Dartmouth | `/about-halifax/regional-community-planning/community-plan-areas/dartmouth-plan-area` | 2 | 2 |
| 6 | Eastern Passage/Cow Bay | `/index.php/about-halifax/regional-community-planning/community-plan-areas/eastern-passagecow-bay-plan-area` | 3 | 3 |
| 7 | Eastern Shore (East) | `/index.php/about-halifax/regional-community-planning/community-plan-areas/eastern-shore-east-plan-area` | 2 | 3 |
| 8 | Eastern Shore (West) | `/index.php/about-halifax/regional-community-planning/community-plan-areas/eastern-shore-west-plan-area` | 3 | 2 |
| 9 | Halifax | `/index.php/about-halifax/regional-community-planning/community-plan-areas/halifax-plan-area` | 1 | 7 |
| 10 | Downtown Halifax | `/index.php/about-halifax/regional-community-planning/community-plan-areas/downtown-halifax-plan-area` | 2 | 7 |
| 11 | Planning Districts 8 & 9 (Lake Echo/Porters Lake) | `/index.php/about-halifax/regional-community-planning/community-plan-areas/planning-districts-8-9-lake` | 2 | 4 |
| 12 | Lawrencetown | `/index.php/about-halifax/regional-community-planning/community-plan-areas/lawrencetown-plan-area` | 4 | 2 |
| 13 | Musquodoboit Valley/Dutch Settlement | `/index.php/about-halifax/regional-community-planning/community-plan-areas/musquodoboit-valleydutch-settlement` | 2 | 2 |
| 14 | North Preston, Lake Major, Lake Loon, Cherry Brook and East Preston | `/index.php/about-halifax/regional-community-planning/community-plan-areas/north-preston-lake-major-lake-loon` | 4 | 1 |
| 15 | Planning District 4 (Prospect) | `/index.php/about-halifax/regional-community-planning/community-plan-areas/planning-district-4-prospect-plan` | 2 | 3 |

The remaining seven plan areas are Regional Centre, Sackville, Sackville
Drive, Suburban Housing Accelerator, Planning Districts 14 & 17, Planning
Districts 1 & 3, and Timberlea/Lakeside/Beechville.

## URL patterns

| Kind | Pattern |
| --- | --- |
| Listing | `https://www.halifax.ca/city-hall/legislation-by-laws/land-use-by-laws` |
| Listing (ignored query) | `…/land-use-by-laws?page=<n>` or `…?category=<id>` — same 22 entries |
| Detail | `https://www.halifax.ca/about-halifax/regional-community-planning/community-plan-areas/<slug>` |
| Detail (alternate) | `https://www.halifax.ca/index.php/about-halifax/...` — same page, `/index.php` prefix only |
| Plan-area index | `https://www.halifax.ca/about-halifax/regional-community-planning/community-plan-areas` |
| PDF (direct) | `https://www.halifax.ca/sites/default/files/documents/about-the-city/regional-community-planning/<file>.pdf` |
| PDF (indirect) | `https://www.halifax.ca/media/<numeric-id>` → redirects to a `/sites/default/files/...pdf` URL |

Relative hrefs on the listing are of two shapes: `/about-halifax/...` (7
entries) and `/index.php/about-halifax/...` (15 entries).

## Spec for extending `tools/catalogue.py` (implemented)

The plan-area listing is now merged into `data/catalogue.csv` by
`tools/catalogue.py` (`parse_plan_areas`, `canonical_plan_area_url`). The
document-level pass described below (MPS/LUB/PDF rows) is still not
implemented; `prompts/H12-land-use-bylaws.md` records the remaining scope.

`tools/catalogue.py` currently parses Drupal table rows. The land-use source
needs a second parser because the listing is a plain `<ul>` and the documents
live one hop deeper. Proposed additions, keeping the existing style:

### Constants

```python
LAND_USE_BASE = f"{BASE}/land-use-by-laws"
LAND_USE_CSV = ROOT / "data" / "land-use-catalogue.csv"
LAND_USE_MANIFEST = ROOT / "data" / "land-use-source-manifest.json"
PLAN_AREA_UL_RE = re.compile(
    r'(?s)<ul><li><a href="(/[^"]*community-plan-areas/[^"]+)"[^>]*>(.*?)</a>'
)
ARTICLE_RE = re.compile(r"(?s)<article[^>]*>(.*?)</article>")
ANCHOR_RE = re.compile(r'(?s)<a href="([^"]+)"[^>]*>(.*?)</a>')
MEDIA_RE = re.compile(r"^/media/(\d+)$")
```

### Parser functions

```python
def parse_plan_area_links(html: str) -> list[dict[str, str]]:
    """Return [{"name": ..., "url": ...}] from the listing's main <ul>."""

def parse_plan_area_documents(html: str, page_url: str) -> list[dict[str, str]]:
    """Return document links from one detail page's <article>.

    Fields: plan_area, instrument, title, url, resolved_url, kind,
    source_page. instrument is "MPS", "LUB", "MAP" or "OTHER",
    classified from the anchor text (and section heading for maps);
    kind is "pdf" for a .pdf href, "media" for /media/<id>, else "html".
    """

def resolve_media_url(url: str) -> str:
    """Follow /media/<id> and return the final URL (GET, not HEAD)."""
```

Reuse `fetch()`, `clean()` and `slug()`; extend `clean()` with
`html.unescape` so `&nbsp;`, `&amp;` and numeric entities are handled.

### Pagination loop

```python
def crawl_land_use() -> None:
    entries: dict[str, str] = {}      # detail URL -> plan area name
    previous: set[str] = set()
    for page in range(MAX_PAGES):
        url = LAND_USE_BASE if page == 0 else f"{LAND_USE_BASE}?page={page}"
        html = fetch(url)
        links = parse_plan_area_links(html)
        current = {link["url"] for link in links}
        if not links or current == previous:
            break                    # p1 repeats p0 today, so only p0 is stored
        path = RAW / f"land-use-catalogue-p{page}.html"
        path.write_text(html, encoding="utf-8", newline="\n")
        # manifest entry: url, file, sha256, bytes
        for link in links:
            entries.setdefault(link["url"], link["name"])
        previous = current
        time.sleep(0.25)
    for detail_url, name in entries.items():
        html = fetch(detail_url)
        path = RAW / f"land-use-detail-{slug(name, 0)}.html"
        path.write_text(html, encoding="utf-8", newline="\n")
        for row in parse_plan_area_documents(html, detail_url):
            rows.append(row)
    write_land_use_csv(sorted(rows, key=lambda r: (r["plan_area"], r["instrument"], r["url"])))
```

### CSV fields

`plan_area, instrument, title, url, resolved_url, kind, source_page, sha256`

- `plan_area`: listing anchor text, entity-decoded.
- `instrument`: `MPS`, `LUB`, `MAP` or `OTHER`.
- `title`: cleaned anchor text.
- `url`: absolute URL as written (`urllib.parse.urljoin(page_url, href)`).
- `resolved_url`: final URL for `/media/<id>`; empty otherwise.
- `kind`: `pdf`, `media` or `html`.
- `source_page`: the detail page URL.
- `sha256`: empty by default. An optional `--hash-documents` pass streams each
  PDF and records its digest **without saving it**, following the repository
  rule that by-law PDFs are not committed.

### Manifest fields

Same shape as `data/source-manifest.json`: `fetched_at`, then per source
`url`, `file`, `sha256`, `bytes`, `plan_area`, `page`.

### Edge cases observed

- `.pdf` may be uppercase (`Bedford_MPS_EnvironmentallySensitiveAreas.PDF`),
  so match case-insensitively.
- 15 of 22 listing hrefs carry an `/index.php` prefix; normalize both forms to
  one key before de-duplicating.
- `/media/<id>` URLs hide the filename; resolve them before classifying.
- The Regional Centre page alone has 90 `/media` links (schedules and maps),
  so classify by anchor text and section, not by count.
- Detail pages contain the same “Conditions of Use” paragraph; it should not
  be parsed as a document link.

## Limits

- This is an inventory of the Municipality's web publication, not a legal
  consolidation and not a statement of which instruments are in force.
- Counts describe the pages as served on 2026-12-08; links and document
  filenames can change without notice.
- Only the listing page is frozen here; detail pages were read live and not
  saved.
