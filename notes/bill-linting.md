# Bill linting

## What it does

`tools/lint_bill.py` reads a proposed amendment as a list of edits against a
current heading inventory (`data/articles/<stem>.csv`):

```
# comments and blank lines are ignored
insert 14A
amend 16
repeal 8
```

It reports three structural findings:

| Finding | Meaning |
| --- | --- |
| `targetMissing` | `amend` or `repeal` of a number with no current heading |
| `insertCollides` | `insert` of a number that already exists |
| `duplicateEdit` | two edits on the same number |

## Worked example

`data/bills/example-n200-amendment.txt` (not a real bill) applied to N-200:

```
amend 4      -> no finding (4 exists)
repeal 8     -> no finding (8 exists)
insert 8     -> insertCollides "8"
insert 6F    -> no finding (6F is genuinely new)
repeal 99    -> targetMissing "99"
             -> duplicateEdit "8" (repealed and inserted)
```

Proved in `HalifaxLaw/BillLint.lean`:

```lean
theorem lint_exact : lint edits headings = expected := by decide
theorem repeal_absent_reported (headings : List String) (number : String)
    (absent : number ∉ headings) :
    Finding.targetMissing number ∈ lint [⟨.repeal, number⟩] headings
```

`repeal_absent_reported` is general: it holds for every heading list and every
absent number, not just this example.

## Reproduce

```sh
python tools/lint_bill.py --bylaw by-lawn-200 --bill data/bills/example-n200-amendment.txt --check
lake build HalifaxLaw.BillLint
```

## Limits

- The current inventories carry no repeal markers, so "target already
  repealed" and "target absent" are the same finding today. The Lean type has
  a separate constructor ready for when they differ.
- Only main-body headings are in scope; schedules are excluded.
- Structural only: this does not establish that a bill is lawful, validly
  enacted, or that the consolidation is official.
