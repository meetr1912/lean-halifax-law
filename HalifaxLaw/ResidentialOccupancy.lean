import Std

/-!
# Residential occupancy standards, By-law M-200

Halifax Regional Municipality By-law M-200, Standards for Residential
Occupancies, as published at
https://www.halifax.ca/sites/default/files/documents/city-hall/legislation-by-laws/by-lawm-200.pdf

Encoded provisions:
* s. 16: every building shall have suitable heating facilities for
  maintaining an indoor ambient temperature of 21 degrees Celsius,
  obtainable throughout all occupied areas.
* s. 17(2)(b): hot water supplied at not less than 43 and not more than
  60 degrees Celsius.
* s. 17(7)(a): a temperature relief valve keeps water from exceeding
  99 degrees Celsius.

Temperatures are tenths of a degree Celsius, as signed integers, so the
boundary cases are exact. Nothing here decides whether a building is
fit for occupancy, whether an inspector's opinion is right, or what
remedies follow.
-/

namespace HalifaxLaw.ResidentialOccupancy

/-- Tenths of a degree Celsius. -/
abbrev DeciCelsius := Int

/-- 21.0 degrees Celsius, from s. 16. -/
def heatingTarget : DeciCelsius := 210

/-- A heating facility able to maintain the s. 16 target. -/
def adequateHeating (capacity : DeciCelsius) : Prop := heatingTarget ≤ capacity

/-- Every occupied area must reach the target; the weakest area decides. -/
def adequateEverywhere (capacities : List DeciCelsius) : Prop :=
  ∀ c ∈ capacities, heatingTarget ≤ c

/-- s. 17(2)(b): the supplied hot-water temperature band. -/
def hotWaterSafe (t : DeciCelsius) : Prop := 430 ≤ t ∧ t ≤ 600

/-- s. 17(7)(a): the relief valve's ceiling. -/
def reliefValveThreshold : DeciCelsius := 990

/-! ## Heating -/

/-- Exactly 21.0 degrees is enough; one tenth less is not. -/
theorem heating_boundary :
    adequateHeating 210 ∧ ¬ adequateHeating 209 := by
  simp [adequateHeating, heatingTarget]

/-- Two occupied areas: the colder one decides, whatever the other is. -/
theorem two_areas (a b : DeciCelsius) :
    adequateEverywhere [a, b] ↔ adequateHeating a ∧ adequateHeating b := by
  simp [adequateEverywhere, adequateHeating, heatingTarget]

/-- A 22-and-20 average is 21, but the 20-degree area still fails s. 16. -/
theorem average_is_insufficient :
    (220 + 200) / 2 = (210 : DeciCelsius) ∧ ¬ adequateEverywhere [220, 200] := by
  constructor
  · decide
  · simp [adequateEverywhere, heatingTarget]

/-! ## Hot water -/

/-- Both ends of the printed band pass; one tenth outside either end fails. -/
theorem hot_water_boundaries :
    hotWaterSafe 430 ∧ hotWaterSafe 600 ∧
      ¬ hotWaterSafe 429 ∧ ¬ hotWaterSafe 601 := by
  simp [hotWaterSafe]

/-- Water inside the s. 17(2)(b) band is far below the s. 17(7)(a)
  relief-valve threshold: the upper bound leaves 39 degrees of margin. -/
theorem hot_water_safe_below_relief (t : Int) :
    hotWaterSafe t → t < reliefValveThreshold := by
  intro h
  have upper : t ≤ 600 := h.2
  show t < 990
  omega

end HalifaxLaw.ResidentialOccupancy
