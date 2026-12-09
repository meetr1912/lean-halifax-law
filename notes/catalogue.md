# Catalogue audit

## Source

Halifax Regional Municipality, Legislation & By-laws:
https://www.halifax.ca/city-hall/legislation-by-laws

Frozen 2026-12-08 by `tools/catalogue.py --refresh`. The raw HTML of every
page is stored under `data/raw/`; `data/source-manifest.json` records each
URL, byte count and SHA-256. `data/catalogue.csv` is the parsed projection.

## Method

1. Crawl the unfiltered listing and each of the seven category views
   (124, 121, 122, 123, 120, 901, 911), page by page, until a page has no
   table rows.
2. Parse each table row: the number link, the title link, the trailing
   category cell.
3. Crawl the separate Land Use By-laws listing. It is a plain list, not a
   table: each entry is a plan area whose slug is used as its number.
   `/index.php` and plain hrefs are normalized to one URL.
4. De-duplicate by detail URL. 334 records remain.
5. `python tools/catalogue.py --check` reparses the stored HTML, verifies
   every hash, and diffs the result against the committed CSV.

## Numbers

| Category | Records |
| --- | ---: |
| Halifax Regional Municipality By-laws | 78 |
| Administrative Orders | 105 |
| Administrative Order Street Closures | 95 |
| City of Halifax Ordinances | 16 |
| City of Dartmouth By-laws | 8 |
| Halifax County Municipality By-laws | 8 |
| Town of Bedford By-laws | 2 |
| Land Use By-laws (plan areas) | 22 |
| **Total** | **334** |

## What the kernel checks

`HalifaxLaw/Catalogue/Snapshot.lean` contains the 334 records as Lean data
and one theorem, `snapshot_checked`, proved by `decide`:

- by-law numbers are unique within each category,
- every record has a non-empty source URL,
- the category counts are exactly the table above.

`set_option maxRecDepth 100000` is needed because `decide` walks the full
record list.

## Findings and limits

- Numbers are **not** globally unique: 12 numbers occur in two categories
  (e.g. `M-200` for both Dartmouth and the Regional Municipality). The CSV
  keeps both, since they are different instruments.
- The catalogue is the Municipality's web publication, not a legal
  consolidation. It has no in-force field and no article text.
- The Land Use By-laws entry is a plan-area listing keyed by slug, not an
  instrument number. Each plan area's MPS and LUB documents live one hop
  deeper and are not part of this snapshot.
- The pre-amalgamation categories are much smaller than historical reality;
  repealed instruments are not listed.
