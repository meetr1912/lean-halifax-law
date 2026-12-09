import Std

/-!
# Structural divergence between two language versions

Used by `tools/bilingual.py`. Section numbers are compared as numbers;
wording is never compared. A structural match does not establish that the
two versions have the same legal meaning, and one version may prevail.

No Halifax instrument in this repository has an official French
consolidation: the HRM Charter is published by Nova Scotia in English
only, and the Municipality's by-laws are English. The definitions and
theorems are therefore exercised on the fixture below and are ready for
federal bilingual sources, which are not part of this snapshot.
-/

namespace HalifaxLaw.Bilingual

/-- Numbers in `en` whose distinct elements do not occur in `fr`. -/
def leftOnly (en fr : List Nat) : List Nat :=
  en.eraseDups.filter (fun x => !fr.contains x)

/-- Numbers in `fr` whose distinct elements do not occur in `en`. -/
def rightOnly (en fr : List Nat) : List Nat :=
  fr.eraseDups.filter (fun x => !en.contains x)

/-- English-only and French-only section numbers. -/
def divergence (en fr : List Nat) : List Nat × List Nat :=
  (leftOnly en fr, rightOnly en fr)

/-- A missing element gives `contains = false`. -/
theorem contains_false_of_not_mem {x : Nat} {l : List Nat} (h : x ∉ l) :
    l.contains x = false := by
  cases hh : l.contains x with
  | false => rfl
  | true => exact absurd (List.contains_iff_mem.mp hh) h

/-- A present element is not filtered out. -/
theorem not_contains_true_of_mem {x : Nat} {l : List Nat} (h : x ∈ l) :
    ¬(!l.contains x) = true := by
  simpa [List.contains_iff_mem] using h

/-- Swapping the languages swaps the two sides, definitionally. -/
theorem divergence_symm (en fr : List Nat) :
    divergence en fr = (divergence fr en).swap := rfl

/-- A version compared with itself diverges nowhere. -/
theorem divergence_self (xs : List Nat) : divergence xs xs = ([], []) := by
  simp only [divergence, leftOnly, rightOnly, Prod.mk.injEq, List.filter_eq_nil_iff]
  constructor <;> intro x hx <;> exact not_contains_true_of_mem (List.mem_eraseDups.mp hx)

/-- A worked fixture: 2 and 4 are English-only, 5 is French-only. -/
theorem divergence_exact :
    divergence [1, 2, 3, 4] [1, 3, 5] = ([2, 4], [5]) := by decide

/-- There is no structural divergence exactly when each side's distinct
numbers all occur on the other side. -/
theorem divergence_nil_iff (en fr : List Nat) :
    divergence en fr = ([], []) ↔ List.Subset en.eraseDups fr ∧ List.Subset fr.eraseDups en := by
  simp only [divergence, leftOnly, rightOnly, Prod.mk.injEq, List.filter_eq_nil_iff]
  constructor
  · intro h
    constructor
    · intro x hx
      by_cases hmem : x ∈ fr
      · exact hmem
      · have hc := contains_false_of_not_mem hmem
        have hx' := h.1 x hx
        rw [hc] at hx'
        simp at hx'
    · intro x hx
      by_cases hmem : x ∈ en
      · exact hmem
      · have hc := contains_false_of_not_mem hmem
        have hx' := h.2 x hx
        rw [hc] at hx'
        simp at hx'
  · intro h
    constructor
    · intro x hx
      exact not_contains_true_of_mem (h.1 hx)
    · intro x hx
      exact not_contains_true_of_mem (h.2 hx)

end HalifaxLaw.Bilingual
