# Bilingual structural check

## Sources and status

| Instrument | English source | French | Status |
| --- | --- | --- | --- |
| HRM Charter | nslegislature.ca | none published | single-language |
| Noise N-200 | halifax.ca | none published | single-language |
| Standards M-200 | halifax.ca | none published | single-language |
| Animal A-700 | halifax.ca | none published | single-language |
| Winter Parking Order | halifax.ca | none published | single-language |

`data/language-manifest.csv` records each row with its URL and status.
Nova Scotia publishes the Charter in English only, and the Municipality's
by-laws are English, so **no bilingual pair exists in this snapshot and no
instrument was compared**. That is recorded as `single-language`, not as a
failure. Federal statutes, which do have both versions, are not part of this
repository.

## What is implemented

`tools/bilingual.py`:

- validates the manifest (a `bilingual` row needs a French URL; a
  `single-language` row must not have one),
- `divergence(en, fr)` returns the English-only and French-only numbers,
  keeping order and dropping duplicates,
- `--compare EN.csv FR.csv` runs it on two heading inventories.

Proved in `HalifaxLaw/Bilingual.lean`:

- `divergence_symm`: swapping the languages swaps the two sides,
- `divergence_self`: a version compared with itself diverges nowhere,
- `divergence_exact`: a fixture `[1,2,3,4]` against `[1,3,5]` gives
  `([2,4],[5])`,
- `divergence_nil_iff`: no divergence exactly when each side's distinct
  numbers all occur on the other side.

## Reproduce

```sh
python tools/bilingual.py --check
python -m unittest tools.test_bilingual
lake build HalifaxLaw.Bilingual
```

## Limits

- Structural only: a match of section numbers does not establish equivalent
  legal meaning, and one language version may prevail in law.
- Translations are not audited, and wording is never compared.
- The Lean theorems run on a fixture because there is no real bilingual
  Halifax pair; they are not evidence about any actual translation.
