# H16 - Lint a bill against the consolidation

Status: done - `tools/lint_bill.py`, `HalifaxLaw/BillLint.lean`
Depends on: H04, H11
Sources: current by-law text in `data/text/`; the proposed bill supplied with the task

## Prompt

Write `tools/lint_bill.py`. Given a proposed amendment (numbered sections)
and the current extracted by-law, report:

1. references that point to a heading absent from the current text,
2. amendments or repeals whose target is already repealed or absent,
3. duplicate numbering: two headings with the same (context, number),
4. insertions that collide with an existing number (`14A` when `14A` exists).

Model the bill as a list of edits (`insert`, `amend`, `repeal`) applied to a
heading list. Generate `HalifaxLaw/BillLint.lean` with `def edits`,
`def lint (edits) : List Finding`, `theorem lint_exact : lint edits = expected
:= by decide`, and a general theorem that repealing an absent target is
always reported.

## Acceptance

- `lake build` proves the exact finding list and the general theorem; Std
  only, no `sorry`, no `native_decide`.
- `notes/bill-linting.md` shows a worked example and separates "target
  repealed" from "target missing".
- The note states that this is structural only: it does not establish that
  the bill is lawful, validly enacted, or that the consolidation is official.
