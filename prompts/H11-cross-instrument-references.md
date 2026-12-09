# H11 - Cross-instrument references

Status: done for the four extracted by-laws - `HalifaxLaw/CrossReferences.lean`
Depends on: H04, H10

## Prompt

Extend the reference extraction to external targets:

- a by-law number cited inside another by-law (`By-law N-200`, `By-law A-700`),
- a Charter section cited by a by-law,
- an Administrative Order cited by a by-law.

Lean must check, for the frozen snapshot, that every cited instrument number
exists in `data/catalogue.csv` and that every cited Charter section exists in
`data/charter-sections.csv`. The theorem states the exact unresolved list.

## Acceptance

- `lake build` proves the exact unresolved list.
- Each unresolved citation is either explained in a note or left as a
  proved finding with its source page.
- The model distinguishes "instrument not in the catalogue" from "section not
  in the Charter".
