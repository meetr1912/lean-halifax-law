# H03 - PDF text layer

Status: done for N-200, M-200 (two editions) and A-700
Depends on: H01

## Prompt

Write `tools/pdfs.py`. For selected catalogue numbers, fetch the instrument's
detail page, find its PDF links, download to `data/pdfs/` (git-ignored),
extract text with `pypdf` into `data/text/` with page markers, and record
URL, SHA-256, byte count and page count in `data/pdf-manifest.csv`. `--check`
verifies hashes and re-extracts the text.

## Acceptance

- `python tools/pdfs.py --check` passes for the cached files.
- The manifest is committed; the PDFs are not.
- Scanned PDFs without a text layer are reported, not silently empty.
