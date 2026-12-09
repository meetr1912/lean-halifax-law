# HRM Charter section inventory

## Source

Halifax Regional Municipality Charter, S.N.S. 2008, c. 39, published by the
Office of the Legislative Counsel:
https://nslegislature.ca/sites/default/files/legc/statutes%20HTML/halifax%20regional%20municipality%20charter.htm

The Consolidated Public Statutes index was dated November 17, 2026 when it
was read; the Charter HTML itself does not carry a consolidation date.
Frozen 2026-12-09 in `data/raw/charter.html`; URL, byte count and SHA-256 are
in `data/charter-manifest.json`.

## Method

1. Take the main body only: everything before the first `SCHEDULE`.
2. Match bold numeric tokens `<b>18 (1)</b>` or `<b>7A</b>`.
3. Keep a token as a section start when it has no subsection marker or has
   `(1)`. Bold `(2)`, `(3)` continuations are not starts.
4. Keep document order and every occurrence. Do not de-duplicate.

`data/charter-sections.csv` has one row per start: order, number,
subsection, character offset. `python tools/charter.py --check` verifies the
hash and regenerates the CSV from the frozen HTML.

## Numbers

- 453 section starts
- 452 distinct numbers
- one repeated number: `79A`

The second occurrence is at offset 129,533 and reads
`<b>79A</b></s>[<b>79D</b>] <b>(1)</b>`: the old number is struck out and a
bracketed `79D` replaces it. It is a renumbering artifact in the consolidation,
not two operative sections. The parser records both tokens (the second `79A`
and the `79D`), which is why there are 453 starts but 452 distinct numbers:
`79A` is the only number printed twice. The first occurrence at offset 126,365
is the operative `79A (1)`.

## Proved in Lean (`HalifaxLaw/Charter.lean`)

- `section_count : sections.length = 453`
- `distinct_sections : sections.eraseDups.length = 452`
- `repeated_sections : duplicates sections = ["79A"]`

The cross-reference inventory in `data/charter-links.csv` (187 references)
is audited in `HalifaxLaw/CharterLinks.lean`: the exact resolved (76
distinct), external (20 distinct) and unresolved (0) target lists are proved,
every status is one of the three classes, and every resolved target is proved
to be a section printed in the inventory above.

These are kernel-checked by `decide` with raised `maxRecDepth` and
`maxHeartbeats`; the file takes about three minutes to check on first build.
The `sections` list is generated data: the proof checks facts about the
snapshot, while `tools/charter.py` is trusted for the extraction.

## Limits

- Schedules are excluded: their numbering restarts and they are a separate
  context.
- Definitions, subsection structure and repealed markers are not modelled.
- Statuses in the cross-reference inventory are assigned by the Python
  parser; Lean checks their exact aggregates, not the classification of each
  individual row.
