import Std

/-!
# Noise by-law N-200, Schedule A prohibited times

Halifax Regional Municipality By-law N-200, Respecting Noise, as
published at
https://www.halifax.ca/sites/default/files/documents/city-hall/legislation-by-laws/by-lawn-200.pdf

Schedule A assigns each listed activity a prohibited-time code (A-G).
The codes are defined on pages 15-16 of the PDF. This file encodes only
the clock windows, in minutes since midnight, and proves relations
between them.

Readings and limits:
* "until 7:00 a.m." is read as prohibiting times strictly before 7:00.
* "after 9:30 p.m." is read as prohibiting times strictly after 9:30.
* The by-law's NOTE says the times are Standard or Daylight Saving Time
  as in force; that is a clock convention, not modelled here.
* Nothing here decides whether an activity is noisy, whether an
  exemption applies, or whether an offence was committed.
-/

namespace HalifaxLaw.Noise

/-- The three day classes Schedule A distinguishes. Statutory holidays,
Civic Holidays and Remembrance Day follow the Sunday column. -/
inductive DayKind where
  | weekday
  | saturday
  | sundayHoliday
  deriving DecidableEq, Repr

/-- Prohibited-time codes used in Schedule A. -/
inductive Code where
  | A | B | C | D | E | F | G
  deriving DecidableEq, Repr

/-- Code A: power tools, yelling, snow equipment, Sea-doos, motorized
conveyances off-street, snow/ice making, hang gliders, stationary rail cars. -/
def A : DayKind → Nat → Prop
  | .weekday, t => t < 420 ∨ 1290 < t
  | .saturday, t => t < 480 ∨ 1140 < t
  | .sundayHoliday, t => t < 540 ∨ 1140 < t

/-- Code B: refrigeration units, garbage equipment, amplification, venting. -/
def B : DayKind → Nat → Prop
  | .weekday, t => t < 420 ∨ 1290 < t
  | .saturday, t => t < 480 ∨ 1140 < t
  | .sundayHoliday, _ => True

/-- Code C: commercial car wash, outdoor commercial vehicle repair. -/
def C (_ : DayKind) (t : Nat) : Prop := 1380 ≤ t ∨ t < 420

/-- Code D: all day Sunday, statutory and civic holidays, Remembrance Day. -/
def D : DayKind → Nat → Prop
  | .sundayHoliday, _ => True
  | _, _ => False

/-- Code E: construction equipment and construction. -/
def E : DayKind → Nat → Prop
  | .weekday, t => t < 420 ∨ 1200 < t
  | .saturday, t => t < 480 ∨ 1140 < t
  | .sundayHoliday, t => t < 540 ∨ 1140 < t

/-- Code F: rock breaking. -/
def F : DayKind → Nat → Prop
  | .weekday, t => t < 480 ∨ 1080 < t
  | .saturday, _ => True
  | .sundayHoliday, _ => True

/-- Code G: concrete finishing and pouring. Printed separately from A. -/
def G : DayKind → Nat → Prop
  | .weekday, t => t < 420 ∨ 1290 < t
  | .saturday, t => t < 480 ∨ 1140 < t
  | .sundayHoliday, t => t < 540 ∨ 1140 < t

/-- The seven codes as a table, for whole-table checks. -/
def table : Code → DayKind → Nat → Prop
  | .A => A | .B => B | .C => C | .D => D | .E => E | .F => F | .G => G

/-! ## The printed tables compared -/

/-- A and G print identical windows: power tools and concrete work are
prohibited at the same times, so the separate G row adds no time rule. -/
theorem A_eq_G (day : DayKind) (t : Nat) : A day t ↔ G day t := by
  cases day <;> rfl

/-- Code C's overnight window (23:00-07:00) lies inside every A window. -/
theorem C_subset_A (day : DayKind) (t : Nat) : C day t → A day t := by
  cases day <;> simp [C, A] <;> omega

/-- Every A-prohibited time is also prohibited for construction:
E's windows are wider (they end at 8:00 p.m. on weekdays, not 9:30). -/
theorem A_subset_E (day : DayKind) (t : Nat) : A day t → E day t := by
  cases day <;> simp [E, A] <;> omega

/-- B extends A only on Sundays and holidays. -/
theorem A_subset_B (day : DayKind) (t : Nat) : A day t → B day t := by
  cases day <;> simp [A, B] <;> omega

/-- Rock-breaking windows F contain every A window. -/
theorem A_subset_F (day : DayKind) (t : Nat) : A day t → F day t := by
  cases day <;> simp [A, F] <;> omega

/-- The Sunday-only code D lies inside B. -/
theorem D_subset_B (day : DayKind) (t : Nat) : D day t → B day t := by
  cases day <;> simp [D, B]

/-! ## Boundaries and witnesses -/

/-- 7:00 a.m. exactly is not prohibited by A: the by-law says "until". -/
theorem A_allows_0700 : ¬ A .weekday 420 := by simp [A]

/-- One minute earlier is prohibited. -/
theorem A_prohibits_0659 : A .weekday 419 := by simp [A]

/-- 9:30 p.m. exactly is not prohibited by A: the by-law says "after". -/
theorem A_allows_2130 : ¬ A .weekday 1290 := by simp [A]

/-- One minute later is prohibited. -/
theorem A_prohibits_2131 : A .weekday 1291 := by simp [A]

/-- Sunday noon is allowed by A ... -/
theorem A_allows_sunday_noon : ¬ A .sundayHoliday 720 := by simp [A]

/-- ... but prohibited all day by B. -/
theorem B_prohibits_sunday_noon : B .sundayHoliday 720 := by simp [B]

/-- A weekday 9:00 p.m. is allowed for construction ... -/
theorem A_allows_weekday_2100 : ¬ A .weekday 1260 := by simp [A]

/-- ... and prohibited by E, which starts at 8:00 p.m. -/
theorem E_prohibits_weekday_2100 : E .weekday 1260 := by simp [E]

/-- A weekday 7:30 a.m. is allowed by A ... -/
theorem A_allows_weekday_0730 : ¬ A .weekday 450 := by simp [A]

/-- ... and prohibited for rock breaking by F, which runs to 8:00 a.m. -/
theorem F_prohibits_weekday_0730 : F .weekday 450 := by simp [F]

end HalifaxLaw.Noise
