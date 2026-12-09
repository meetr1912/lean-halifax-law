# Article inventories and internal references

## Sources

Text extracted by `tools/pdfs.py` from the PDFs listed in
`data/pdf-manifest.csv`: Noise N-200, the Regional and Dartmouth editions of
M-200, and Animal A-700. The main body only, before the first Schedule.

## Method

`tools/articles.py --extract`:

1. Cut at the first `Schedule A`-style line. Schedules restart numbering, so
   a reference to "section 4" would be ambiguous across them.
2. A heading is a line starting `14. ` or `14 (1)`. The second form was added
   after the first run missed N-200's `6A (1)`, which has no period.
3. A reference is recorded only when it carries an explicit number:
   `section 6`, `subsection 6B(1)`, `clause 8(1)(c)`. A bare
   `subsection (2)` means the current section and is not recorded.
4. The following 60 characters classify the target: `this By-law` is
   internal; the Charter, another by-law, or an Act is external.

## Counts

| By-law | Headings | References | Internal | Main-body faults |
| --- | ---: | ---: | ---: | --- |
| N-200 Noise | 19 | 10 | 10 | 0 |
| M-200 Residential (HRM) | 53 | 2 | 1 | 0 |
| M-200 Residential (Dartmouth) | 32 | 0 | 0 | 0 |
| A-700 Animal | 40 | 16 | 13 | 0 |
| C-501 Vending on Municipal Lands | 43 | 10 | 8 | 0 |
| O-109 Open Air Burning | 13 | 4 | 4 | 0 |
| P-1200 On-Street Parking Permits | 80 | 10 | 7 | 0 |
| B-400 Alarm By-law | 14 | 0 | 0 | 0 |
| A-100 Appeals Committee | 6 | 1 | 1 | 1 |

Every internal reference in these main bodies names a printed heading except
A-100's single reference to s. 188(2), which reproduces a Charter provision:
the scope classifier reads only the text after the number, so it files the
target as internal-unresolved. That is a classifier limitation, not a legal
finding.

## Excluded: numbering the parser does not model

Two sampled by-laws are deliberately **not** in the inventory yet:

- **F-100 Fire Prevention**: its text uses a hierarchical dotted scheme
  (`0.0`, `3.5.2.1.(2)(a)`) explained by its own s. 0.2 "Numbering System".
  The current parser found **0 headings** while the text contains 34 numbered
  references, so including it would report every reference as unresolved - a
  parser artifact, not a legal finding.
- **H-200 Heritage Property**: 31 pages but only 6 line-initial headings were
  found, leaving 1 apparently unresolved reference to section 12. That count
  is not trustworthy until the heading extraction is verified against the
  text.

Supporting multi-level dotted numbering (with the schedule/context trap)
is the next parser task. `data/pdf-manifest.csv` keeps only the eight modelled
by-laws; the F-100 and H-200 PDFs stay in the local cache.

## Proved in Lean (`HalifaxLaw/Articles.lean`)

For each by-law, `faults_exact` states the exact list of internal reference
targets that name no heading, `distinct_heading_count` states the distinct
heading count, and `repeated_heading_numbers` names every number that occurs
more than once. Every fault list is empty except A-100's documented s. 188
reference. N-200 repeats 2, 3, 6 and 7 (amendment inserts and numbered list
items), so its heading list is an upper bound and its fault list a lower
bound; the other eight editions have no repeats.

## Limits

- Schedules are excluded.
- Parenthesised-only references (`subsection (2)`) are not modelled.
- External targets are classified but not resolved against the Charter or
  other by-laws (open task H11).
- Scanned PDFs without a text layer would need OCR; the four here all have
  one.
