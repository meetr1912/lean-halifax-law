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

/-! ## The two ban zones

Shape areas published by the Municipality's open-data services
(https://data-hrm.hub.arcgis.com/), both in NAD83(CSRS) MTM zone 5
(metres), stored here in hundredths of a square metre:

* Zone 1 (Central): 44,680,337.25 m²
* Zone 2 (Non-Central): 1,090,467,348.61 m²
-/

def zone1AreaHundredths : Nat := 4468033725
def zone2AreaHundredths : Nat := 109046734861

/-- The non-central zone is larger than the central one. -/
theorem zone2_larger : zone1AreaHundredths < zone2AreaHundredths := by decide

/-- The non-central zone is more than 24 times the central zone. -/
theorem zone2_more_than_24_times_zone1 :
    24 * zone1AreaHundredths < zone2AreaHundredths := by decide

end HalifaxLaw.WinterParking
