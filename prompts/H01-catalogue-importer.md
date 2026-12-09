# H01 - Freeze the by-law catalogue

Status: done
Depends on: H00
Source: https://www.halifax.ca/city-hall/legislation-by-laws

## Prompt

Write `tools/catalogue.py`. Crawl the unfiltered listing and the eight
category views page by page until a page has no rows. Parse each row's
number link, title link and trailing category cell. De-duplicate by detail
URL. Store the raw HTML under `data/raw/`, a URL + SHA-256 manifest under
`data/source-manifest.json`, and the projection as `data/catalogue.csv`.
`--check` must reparse the stored HTML, verify hashes and diff the CSV.

## Acceptance

- `python tools/catalogue.py --check` passes.
- No PDFs are committed.
- Re-running `--refresh` is the only way the snapshot changes.
