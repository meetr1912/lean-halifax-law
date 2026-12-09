# H07 - Residential occupancies M-200

Status: done
Depends on: H03
Source: https://www.halifax.ca/sites/default/files/documents/city-hall/legislation-by-laws/by-lawm-200.pdf

## Prompt

Encode s. 16 (21 °C maintainable in all occupied areas), s. 17(2)(b)
(hot water 43-60 °C) and s. 17(7)(a) (relief valve at 99 °C) in tenths of a
degree. Prove the exact boundaries, that two areas pass iff each passes,
that an average of 21 °C does not imply compliance, and that the safe
hot-water band is below the relief-valve threshold.

## Acceptance

- `lake build` proves all of it.
- The note quotes the sections and lists what is not decided.
