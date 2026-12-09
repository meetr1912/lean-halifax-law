# Text-layer detection (OCR pipeline, first half)

## Sources

The five PDFs cached by `tools/pdfs.py` plus the Winter Parking Order:
N-200 (22 pages), M-200 Regional (20), M-200 Dartmouth (5), A-700 (21),
Winter Parking Order (3) - **71 pages**. The PDFs are git-ignored; the
manifest records their URLs and SHA-256.

## Method

`tools/text_layer.py` extracts each page with `pypdf` and records the
stripped character count. A page counts as having text at **20 characters**
or more; that threshold is a convention, not a legal standard.

## Result

- **68 of 71 pages** have extractable text.
- **3 pages do not**: M-200 (Regional) page 19 with 13 characters, and
  Winter Parking Order pages 2 and 3 with 0 characters.

Those pages carry no machine-readable text. OCR would be needed if their
content matters, but **OCR is not implemented**: no OCR engine is installed,
and the sample contains only these three pages rather than a fully scanned
instrument. The detection half is complete and would list every page of a
scanned document if one were added.

## OCR

The three pages were OCR'd with tesseract 5.4.0 on 300 dpi renders
(PyMuPDF), recorded in `results/ocr-pages.json`:

| File | Page | Characters | Content |
| --- | ---: | ---: | --- |
| M-200 (Regional) | 19 | 13 | "Page 19 of 20" |
| Winter Parking Order | 2 | 1,979 | operative ss. 5-9 |
| Winter Parking Order | 3 | 173 | Schedule A map labels |

The OCR text is cached under `data/text/` (git-ignored); only the engine,
page, character count and a short excerpt are committed.

## Proved in Lean (`HalifaxLaw/TextLayer.lean`)

Generated from the scan:

- `page_count : pageChars.length = 71`
- `no_text_count : (pageChars.filter (fun n => n < 20)).length = 3`

Both are kernel-checked by `decide` over the per-page character counts.

## Reproduce

```sh
python tools/pdfs.py --only N-200 M-200 A-700
python tools/text_layer.py --check
lake build HalifaxLaw.TextLayer
```

## Limits

- `pypdf` extraction can fail on unusual encodings; a zero here means it
  extracted nothing, not necessarily that the page is blank.
- Only the cached PDFs are scanned, not all 334 catalogue entries.
- A text layer does not mean the text is correct or complete.
