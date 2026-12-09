# H15 - OCR pipeline for scanned by-laws

Status: partial - text-layer detection done (`tools/text_layer.py`,
`HalifaxLaw/TextLayer.lean`); OCR itself is blocked on an OCR engine and on
scanned sources (only 3 of 71 sampled pages lack text)
Depends on: H03, H04
Sources: `data/catalogue.csv`, `data/pdf-manifest.csv`, cached PDFs in `data/pdfs/`

## Prompt

Write `tools/ocr.py` for the scans that `tools/pdfs.py` extracts nothing from.

1. For every cached PDF, list pages with no extractable characters; an entry
   with none at all is `no text layer`, never an empty by-law or zero faults.
2. OCR those pages into `data/text-ocr/<slug>.txt` with the page markers of
   `data/text/`, recording per page the PDF SHA-256, page number and OCR
   engine. `--check` re-verifies the PDF and text hashes.
3. Generate `HalifaxLaw/Ocr.lean` with `def noText := [...]` and
   `theorem no_text_exact : noText = expected := by decide`.

OCR text is a reading aid, not the instrument: never overwrite extracted text.

## Acceptance

- `python tools/ocr.py --check` passes for the cached files.
- `lake build` proves the exact no-text list; Std only, no `sorry`, no `native_decide`.
- `notes/ocr.md` lists the no-text entries with page counts and states the
  limits: OCR misreads characters and numbers, so no legal conclusion rests
  on it alone; a scanned page is "not audited", not "clean".
