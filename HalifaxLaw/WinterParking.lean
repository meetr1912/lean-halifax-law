import Std

/-!
# Winter Parking Order, 2026-2027

Halifax Regional Municipality Winter Parking Order made under the Traffic
Safety Act and NS Reg. 225/26:
https://www.halifax.ca/sites/default/files/documents/city-hall/legislation-by-laws/2026-dec-15-2027-apr-15-winter-parking-ban-regulations.pdf

Encoded provisions:
* s. 2: in effect from December 15, 2026 to April 15, 2027, inclusive of
  both days.
* s. 3: parking is prohibited only during a Special Condition Day.
* s. 4: the Traffic Authority declares a Special Condition Day for a
  whole or part of the Municipality.

The model covers the date window and the declaration gate. It does not
model which area is declared, notices, signage, enforcement, or whether a
particular parking event falls under an exemption.

A date is a calendar date; day-of-month validity is assumed, not proved.
-/

namespace HalifaxLaw.WinterParking

inductive Month where
  | jan | feb | mar | apr | may | jun | jul | aug | sep | oct | nov | dec
  deriving DecidableEq, Repr

structure Date where
  year : Nat
  month : Month
  day : Nat
  deriving DecidableEq, Repr

/-- s. 2: December 15, 2026 through April 15, 2027, both days included. -/
def inWindow : Date → Prop
  | ⟨2026, .dec, d⟩ => 15 ≤ d
  | ⟨2027, .jan, _⟩ => True
  | ⟨2027, .feb, _⟩ => True
  | ⟨2027, .mar, _⟩ => True
  | ⟨2027, .apr, d⟩ => d ≤ 15
  | _ => False

/-- s. 3: parking is prohibited exactly when a Special Condition Day is
in force and the date is inside the s. 2 window. -/
def parkingProhibited (d : Date) (specialConditionDay : Bool) : Prop :=
  specialConditionDay = true ∧ inWindow d

/-- Days covered: Dec 15-31 (17), January (31), February (28, 2027 is not
a leap year), March (31), April 1-15 (15). -/
def windowDays : Nat := 17 + 31 + 28 + 31 + 15

/-- The window is 122 days long. -/
theorem window_length : windowDays = 122 := by decide

/-- 2027 is not a leap year under the Gregorian rule. -/
theorem not_leap_2027 : 2027 % 4 ≠ 0 := by decide

/-- The first day is inside. -/
theorem first_day : inWindow ⟨2026, .dec, 15⟩ := by simp [inWindow]

/-- The last day is inside. -/
theorem last_day : inWindow ⟨2027, .apr, 15⟩ := by simp [inWindow]

/-- One day before the window is outside. -/
theorem day_before : ¬ inWindow ⟨2026, .dec, 14⟩ := by simp [inWindow]

/-- One day after the window is outside. -/
theorem day_after : ¬ inWindow ⟨2027, .apr, 16⟩ := by simp [inWindow]

/-- No declaration can prohibit parking outside the window. -/
theorem outside_never_prohibited (d : Date) (declared : Bool)
    (h : ¬ inWindow d) : ¬ parkingProhibited d declared := by
  simp [parkingProhibited, h]

/-- A declared Special Condition Day inside the window does prohibit. -/
theorem inside_declared_prohibited (d : Date) (h : inWindow d) :
    parkingProhibited d true := by
  simp [parkingProhibited, h]

/-- The season alone prohibits nothing: without a declaration, parking
inside the window is not prohibited. -/
theorem season_alone_prohibits_nothing (d : Date) :
    ¬ parkingProhibited d false := by
  simp [parkingProhibited]

/-! ## The overnight hours and the notice requirement

Read from the OCR of page 2, which has no text layer:

* s. 5: "A Special Condition Day shall be declared and Publicized at
  least 12 hours before the parking prohibition takes effect."
* s. 6: "During a Special Condition Day, no person shall park an
  unattended vehicle upon any highway between the hours of 1:00 am and
  6:00 am in an area for which a Special Condition Day has been declared."
-/

/-- 1:00 a.m., in minutes since midnight. -/
def banStart : Nat := 60

/-- 6:00 a.m., in minutes since midnight. -/
def banEnd : Nat := 360

/-- The s. 6 interval, read as 1:00 inclusive to 6:00 exclusive. -/
def inOvernightBan (t : Nat) : Prop := banStart ≤ t ∧ t < banEnd

/-- The endpoints and their neighbours. -/
theorem ban_boundaries :
    inOvernightBan banStart ∧ inOvernightBan (banEnd - 1) ∧
      ¬ inOvernightBan (banStart - 1) ∧ ¬ inOvernightBan banEnd := by
  simp [inOvernightBan, banStart, banEnd]

/-- s. 5: the declaration must precede the effective time by 12 hours.
Both are minutes on one timeline; a second day may exceed 1440. -/
def noticeSatisfied (declaredAt effectiveAt : Nat) : Prop :=
  declaredAt + 720 ≤ effectiveAt

/-- Satisfying the notice requirement implies at least 720 minutes of
lead time. -/
theorem notice_means_twelve_hours (declared effective : Nat) :
    noticeSatisfied declared effective → 720 ≤ effective - declared := by
  intro h
  simp only [noticeSatisfied] at h
  omega

/-- Declared at 6:00 p.m., effective at 6:00 a.m.: exactly 12 hours, allowed. -/
theorem declaration_1800_effective_0600 : noticeSatisfied 1080 1800 := by
  simp [noticeSatisfied]

/-- Declared at 10:00 p.m., effective at 6:00 a.m.: 8 hours, too late. -/
theorem declaration_2200_effective_0600 : ¬ noticeSatisfied 1320 1800 := by
  simp [noticeSatisfied]

end HalifaxLaw.WinterParking
