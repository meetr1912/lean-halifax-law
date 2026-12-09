# H02 - Kernel-check the catalogue

Status: done
Depends on: H01

## Prompt

Define the catalogue record and audit in `HalifaxLaw/Catalogue/Basic.lean`:
per-category number uniqueness, every record has a URL, and a count for
each category. Generate `HalifaxLaw/Catalogue/Snapshot.lean` from the CSV
with `tools/generate_catalogue_lean.py` and prove
`audit records = expected` by `decide`. Raise `maxRecDepth` if needed.

## Acceptance

- `lake build` proves the snapshot theorem.
- Every number in the Lean file comes from the generator, not by hand.
- The theorem states the exact audit value (334 records, 78 HRM, ...).
