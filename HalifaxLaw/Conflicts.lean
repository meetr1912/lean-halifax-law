import Std

/-!
# Conflicts between rules

A rule is a modality (required, prohibited, permitted, exempt) about a
subject during a time interval. Two rules conflict when they speak about
the same subject at an overlapping time with incompatible modalities.

Slice: Noise By-law N-200.
* Schedule A, Part 3, item 11: construction is prohibited at the times of
  code E (here the evening window from 8:00 p.m.).
* s. 4(2)(c): the by-law does not apply to employees, contractors or agents
  of the Municipality, an exemption.
* s. 4(1): emergency measures may emit sound, a permission, about a
  different subject.

The conflict proved is a conflict between the rules as written, not a
finding that anyone acted unlawfully. It does not establish which rule
prevails, how a court would resolve it, or that an offence occurred.
-/

namespace HalifaxLaw.Conflicts

inductive Modality where
  | required | prohibited | permitted | exempt
  deriving DecidableEq, Repr

structure Rule where
  instrument : String
  provision : String
  modality : Modality
  subject : String
  start : Nat
  stop : Nat
  deriving DecidableEq, Repr

/-- Same subject and overlapping half-open time intervals. -/
def overlaps (r1 r2 : Rule) : Bool :=
  r1.subject == r2.subject && r1.start < r2.stop && r2.start < r1.stop

/-- Incompatible modalities. A permission and an exemption do not
conflict with each other; each conflicts with a prohibition. -/
def modalityConflict : Modality → Modality → Bool
  | .prohibited, .permitted | .permitted, .prohibited => true
  | .prohibited, .exempt | .exempt, .prohibited => true
  | .required, .exempt | .exempt, .required => true
  | _, _ => false

def conflict (r1 r2 : Rule) : Bool :=
  overlaps r1 r2 && modalityConflict r1.modality r2.modality

/-- Index pairs `(i, j)` with `i < j` whose rules conflict. -/
def conflictPairs (rules : List Rule) : List (Nat × Nat) :=
  rules.zipIdx.flatMap fun (r1, i) =>
    (rules.zipIdx.filter fun (r2, j) => i < j && conflict r1 r2).map fun (_, j) => (i, j)

/-- General: a prohibition and a permission of the same subject at
overlapping times conflict, whatever else the rules say. -/
theorem prohibition_permission_conflicts (r1 r2 : Rule)
    (h1 : r1.modality = .prohibited) (h2 : r2.modality = .permitted)
    (h : overlaps r1 r2 = true) : conflict r1 r2 = true := by
  simp [conflict, modalityConflict, h1, h2, h]

/-! ## The N-200 slice -/

def constructionProhibition : Rule :=
  { instrument := "N-200", provision := "Schedule A Part 3 item 11",
    modality := .prohibited, subject := "construction", start := 1200, stop := 1440 }

def constructionExemption : Rule :=
  { instrument := "N-200", provision := "s. 4(2)(c)",
    modality := .exempt, subject := "construction", start := 1200, stop := 1440 }

def emergencyPermission : Rule :=
  { instrument := "N-200", provision := "s. 4(1)",
    modality := .permitted, subject := "emergency measures", start := 0, stop := 1440 }

def rules : List Rule :=
  [constructionProhibition, constructionExemption, emergencyPermission]

/-- Exactly one conflicting pair: the construction prohibition and the
construction exemption (indices 0 and 1). The emergency permission does
not conflict because its subject differs. -/
theorem conflicts_exact : conflictPairs rules = [(0, 1)] := by decide

end HalifaxLaw.Conflicts
