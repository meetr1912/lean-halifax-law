# H04 - Article inventory for audited by-laws

Status: done for the four extracted PDFs; schedules and parenthesised-only
references remain out of scope
Depends on: H03
Sources: `data/text/*.txt` listed in `data/pdf-manifest.csv`

## Prompt

Write `tools/articles.py`. For each extracted by-law:

1. Parse numbered headings at line starts (`14.`, `14A.`, `14. (1)`) with the
   PDF page marker that precedes them.
2. Parse internal references in the forms `section 14`, `s. 14`,
   `subsection 14(1)`, `clause 14(1)(a)`.
3. Emit `data/articles/<slug>.csv` (number, parent, page) and
   `data/references/<slug>.csv` (source heading, target, kind, page).
4. Generate `HalifaxLaw/Articles.lean`: per by-law `def headings`,
   `def refs`, `def faults := refs.filter (fun r => !headings.contains r.target)`,
   and `theorem faults_exact : faults = expected := by decide`, plus
   `theorem no_duplicate_headings`.

Keep the schedule context: schedule numbering may restart at 1, so a
heading is identified by (context, number), not number alone. That trap is
the reason the inventory is a list of structured records.

## Acceptance

- `lake build` proves the exact fault lists.
- `notes/articles.md` gives heading counts, reference counts and fault
  counts per by-law.
- A reference marked repealed in the text is reported separately from one
  that points nowhere.
- Scanned PDFs with no text layer are listed as not audited, not as zero
  faults.
