# H10 - Structural audit of the HRM Charter

Status: done - section inventory, cross-reference inventory and their Lean audit
Depends on: H00
Source: https://nslegislature.ca/sites/default/files/legc/statutes%20HTML/halifax%20regional%20municipality%20charter.htm

## Prompt

Write `tools/charter.py` to fetch and parse the consolidated Charter HTML
into sections, subsections, definitions and tagged cross-references,
preserving `repealed` markers. Emit `data/charter-sections.csv` and
`data/charter-links.csv`, with the source URL and SHA-256 of the text.
Generate `HalifaxLaw/Charter.lean` with exact fault lists for internal
references that name no printed section, proved by `decide`.

Watch for:

- section numbers that appear in more than one Part or Schedule context,
- a reference whose target is printed but marked repealed (report it as a
  separate class from absent),
- HTML entities and line-wrap hyphenation in section numbers.

## Acceptance

- `lake build` proves the exact fault lists.
- `notes/charter.md` gives section counts, reference counts, and each fault
  class with a source link.
- The parser is tested against a saved HTML fixture.
