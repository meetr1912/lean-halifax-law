import Std

/-!
# Animal By-law A-700: length limits

Halifax Regional Municipality By-law A-700, as published at
https://www.halifax.ca/sites/default/files/documents/city-hall/legislation-by-laws/By-lawA-700.pdf

Encoded provisions:
* s. 2(h)(iii): a "leash" does not exceed 3 metres in length.
* s. 2(s)(iii): "prohibited animal" includes snakes exceeding 3.3 metres and
  lizards exceeding 2 metres, measured snout to tail tip.

Lengths are centimetres, so each boundary is exact. "Exceeding" is strict:
a snake of exactly 3.3 metres is not caught by the length rule. Nothing
here decides whether a particular animal is venomous, whether the
grandfathering exception in s. 2(s) applies, or what enforcement follows.
-/

namespace HalifaxLaw.AnimalControl

/-- A length exceeds a limit only when it is strictly longer. -/
def Exceeds (limit actual : Nat) : Prop := limit < actual

/-- s. 2(h)(iii): 3 metres, in centimetres. -/
def leashLimit : Nat := 300

/-- s. 2(s)(iii): 3.3 metres for snakes. -/
def snakeLimit : Nat := 330

/-- s. 2(s)(iii): 2 metres for lizards. -/
def lizardLimit : Nat := 200

def leashCompliant (cm : Nat) : Prop := cm ≤ leashLimit

def snakeProhibitedByLength (cm : Nat) : Prop := Exceeds snakeLimit cm

def lizardProhibitedByLength (cm : Nat) : Prop := Exceeds lizardLimit cm

/-- The metre values converted exactly. -/
theorem limits_are_metres : leashLimit = 3 * 100 ∧ snakeLimit = 33 * 10 ∧ lizardLimit = 2 * 100 := by
  decide

/-- Exactly 3 metres is a leash; one centimetre more is not. -/
theorem leash_boundary : leashCompliant 300 ∧ ¬ leashCompliant 301 := by
  simp [leashCompliant, leashLimit]

/-- Exactly 3.3 metres is not a prohibited snake by length; one
  centimetre more is. -/
theorem snake_boundary :
    ¬ snakeProhibitedByLength 330 ∧ snakeProhibitedByLength 331 := by
  simp [snakeProhibitedByLength, Exceeds, snakeLimit]

/-- Exactly 2 metres is not a prohibited lizard by length; one
  centimetre more is. -/
theorem lizard_boundary :
    ¬ lizardProhibitedByLength 200 ∧ lizardProhibitedByLength 201 := by
  simp [lizardProhibitedByLength, Exceeds, lizardLimit]

/-- The rule is monotone: a longer animal cannot escape it. -/
theorem snake_monotone {a b : Nat} (h : a ≤ b) :
    snakeProhibitedByLength a → snakeProhibitedByLength b := by
  intro ha
  simp only [snakeProhibitedByLength, Exceeds, snakeLimit] at ha ⊢
  omega

end HalifaxLaw.AnimalControl
