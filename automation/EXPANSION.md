# Expansion queue

Running log for the "Halifax law expansion" automation. Each entry: target,
result, and the next target.

## 2026-12-09 - A-100 Appeals Committee

- Target: A-100 Appeals Committee By-law (3 pages).
- Result: added to the article inventory (`data/articles/by-lawa-100.csv`).
  6 headings, 1 internal reference. The reference is to s. 188(2) of the
  Charter, reproduced inside the by-law; the scope classifier reads only the
  text after the number, so `faults_exact` proves the list `["188"]`.
- Tool fix: the Lean generator now writes string literals for non-empty fault
  lists (it previously emitted a Python repr, which Lean read as a character
  literal).
- Commit: the commit that adds this file.

## Next

1. Fix the reference scope classifier to read text before the reference too
   (needed for A-100's "Section 188(2) of the Charter as follows" form), with
   a unit test, then regenerate.
2. Then F-100 / H-200: parse multi-level dotted reference targets and map
   them to `dotted_headings`, so both can join the inventory honestly.
3. Then keep taking the next unmodelled by-law from `data/catalogue.csv`.
