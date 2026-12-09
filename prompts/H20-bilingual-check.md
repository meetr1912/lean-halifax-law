# H20 - Bilingual structural check

Status: done with limits - `tools/bilingual.py`, `HalifaxLaw/Bilingual.lean`;
no bilingual Halifax pair exists, so no instrument was compared
Depends on: H01, H04
Sources: https://laws-lois.justice.gc.ca/ (federal, both languages); https://nslegislature.ca/ (Nova Scotia, English only)

## Prompt

Compare English and French consolidations where both official versions
exist.

1. Extend the catalogue manifest with the French URL where there is one.
   Federal statutes have both; Nova Scotia publishes the HRM Charter in
   English only, so record it as `single-language`, not as a failure.
2. Fetch, hash and extract both texts as in H03.
3. Align section numbers and report per instrument: sections only in English,
   only in French, duplicate numbers, count mismatches. Structural divergence
   only - never compare wording.
4. Generate `HalifaxLaw/Bilingual.lean` with `def divergence (en fr : List
   Nat)`, `theorem divergence_symm`, `theorem divergence_nil_iff`, and
   `theorem divergence_exact : divergence en fr = expected := by decide`.

## Acceptance

- `python tools/bilingual.py --check` passes.
- `notes/bilingual.md` lists each instrument, both hashes, and which are
  single-language.
- `lake build` proves the three theorems; Std only, no `sorry`, no
  `native_decide`.
- The note states that a structural match does not establish equivalent
  legal meaning, that one version may prevail, and that translations are not audited.
