# H12 - Land Use By-laws

Status: done - 22 plan areas merged into the catalogue snapshot
Depends on: H01

## Prompt

The Land Use By-laws live on a separate page:
https://www.halifax.ca/city-hall/legislation-by-laws/land-use-by-laws

Extend `tools/catalogue.py` with a second source view for them (planning
area, by-law name, detail URL), keeping the same raw-HTML + manifest method.
Regenerate the Lean catalogue snapshot with the new records and re-prove it.
Many LUB documents are large PDFs; do not download them all by default.

## Acceptance

- The catalogue audit distinguishes the legislation catalogue from the land
  use catalogue.
- `python tools/catalogue.py --check` passes.
- `lake build` proves the regenerated snapshot.
