# H18 - Mechanical chart QA in CI

Status: done - `tools/chart_qa.py`, `tools/test_chart_qa.py`
Depends on: H14
Sources: `charts/*.svg`, `tools/opendata.py`

## Prompt

Write `tools/chart_qa.py` and run it on every committed SVG:

1. Parse with `xml.etree.ElementTree` and reject malformed XML.
2. Reject `NaN`, `inf` or empty numeric attributes in points, coordinates,
   widths and heights.
3. Check that every label and bar lies inside the `viewBox` (estimate label
   width from font size and character count, and keep a margin).
4. Check that legend entries match the plotted series (ids, colours, count)
   and that no bar has zero or negative width.

Exit non-zero naming the file and element. Add the check to
`.github/workflows/check.yml`. Generate `HalifaxLaw/Charts.lean` with
`def inBox`, `theorem ticks_in_box : ∀ t ∈ ticks lo hi n, lo ≤ t ∧ t ≤ hi`
for `lo ≤ hi` (induction), and `theorem nan_never_plots` that a `NaN`
coordinate fails `inBox`.

## Acceptance

- `python tools/chart_qa.py --check` passes on `charts/` and fails on a
  deliberately broken fixture.
- CI runs it on every push.
- `lake build` proves both theorems; Std only, no `sorry`, no `native_decide`.
- The note states that this is mechanical only: it does not establish that a
  chart is readable, correctly scaled or legally significant.
