# Conflict log

## 2026-12-09 - N-200: construction prohibition vs construction exemption

- Slice: Noise By-law N-200.
  - Schedule A, Part 3, item 11: construction prohibited in the evening
    window (code E, 20:00-24:00 modelled).
  - s. 4(2)(c): the by-law does not apply to employees, contractors or
    agents of the Municipality - an exemption.
  - s. 4(1): emergency measures may emit sound - a permission, different
    subject.
- Proved in HalifaxLaw/Conflicts.lean:
  - prohibition_permission_conflicts: a prohibition and a permission of the
    same subject at overlapping times always conflict.
  - conflicts_exact: conflictPairs rules = [(0, 1)] - exactly the
    construction pair; the emergency permission does not conflict.
- What this does NOT establish: which provision prevails, how a court would
  resolve it, or that anyone acted unlawfully.
- Next target: competing penalty ranges for one conduct (the Montreal
  traffic style), or a by-law requirement against a Charter limit. Why:
  penalty conflicts are the strongest real conflict class and the Charter
  gives a higher-order rule to test against.