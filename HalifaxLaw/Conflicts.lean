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
conflict with each other; each conflicts with a prohibition, and a
requirement conflicts with a prohibition. -/
def modalityConflict : Modality → Modality → Bool
  | .prohibited, .permitted | .permitted, .prohibited => true
  | .prohibited, .exempt | .exempt, .prohibited => true
  | .required, .exempt | .exempt, .required => true
  | .required, .prohibited | .prohibited, .required => true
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

/-! ## Competing penalties

Two provisions that attach disjoint fine ranges to one conduct cannot both
be the applicable penalty. -/

structure FineRange where
  lower : Nat
  upper : Nat
  deriving DecidableEq, Repr

/-- No amount is inside both ranges. -/
def FineRange.disjoint (a b : FineRange) : Bool :=
  a.upper < b.lower || b.upper < a.lower

structure PenaltyRule where
  provision : String
  conduct : String
  fine : FineRange
  deriving DecidableEq, Repr

def penaltyConflict (a b : PenaltyRule) : Bool :=
  a.conduct == b.conduct && a.fine.disjoint b.fine

/-- General: two penalties for the same conduct with disjoint ranges
conflict, whatever the amounts are. -/
theorem disjoint_penalties_conflict (a b : PenaltyRule)
    (hc : a.conduct = b.conduct) (h : a.fine.disjoint b.fine = true) :
    penaltyConflict a b = true := by
  simp [penaltyConflict, hc, h]

/-- Illustrative rules only: these are not Halifax fine amounts. -/
def exampleA : PenaltyRule :=
  { provision := "example A", conduct := "same conduct",
    fine := { lower := 10000, upper := 20000 } }

def exampleB : PenaltyRule :=
  { provision := "example B", conduct := "same conduct",
    fine := { lower := 3000, upper := 5000 } }

/-- The two example ranges are disjoint, so the example pair conflicts. -/
theorem example_penalties_conflict : penaltyConflict exampleA exampleB = true := by decide

/-- A third illustrative rule whose range overlaps example A's. -/
def exampleC : PenaltyRule :=
  { provision := "example C", conduct := "same conduct",
    fine := { lower := 15000, upper := 25000 } }

/-- Overlap is not disjointness: the pair with overlapping ranges is NOT
flagged. The predicate proves conflicts, it does not prove their absence
from mere overlap. -/
theorem overlapping_ranges_not_flagged : penaltyConflict exampleA exampleC = false := by decide

/-! ## Real penalty ranges: N-200 s. 8

"s. 8 Any person who violates any of the provisions of this By-law shall be
guilty of an offence and shall, on summary conviction, be liable
1. for the first offence to a penalty of not less than Three Hundred Dollars
($300.00) and of not more than ten thousand dollars ($10,000.00) ...
2. for the second offence ... not less than Seven Hundred Dollars ($700.00)
and ... not more than ten thousand dollars ($10,000.00) ...
3. for the third offence or any subsequent offence ... not less than One
Thousand Dollars ($1,000.00) and ... not more than ten thousand dollars
($10,000.00)."

Amounts are cents. -/

def noiseFirst : PenaltyRule :=
  { provision := "N-200 s. 8(1)", conduct := "noise offence",
    fine := { lower := 30000, upper := 1000000 } }

def noiseSecond : PenaltyRule :=
  { provision := "N-200 s. 8(2)", conduct := "noise offence",
    fine := { lower := 70000, upper := 1000000 } }

def noiseThird : PenaltyRule :=
  { provision := "N-200 s. 8(3)", conduct := "noise offence",
    fine := { lower := 100000, upper := 1000000 } }

/-- Every pair of tiers overlaps (they share the $10,000 upper bound), so
the range alone does not determine the tier. -/
theorem noise_ranges_overlap :
    penaltyConflict noiseFirst noiseSecond = false ∧
    penaltyConflict noiseFirst noiseThird = false ∧
    penaltyConflict noiseSecond noiseThird = false := by decide

/-- The minimum fines strictly increase with the tier. -/
theorem noise_minima_increase :
    noiseFirst.fine.lower < noiseSecond.fine.lower ∧
    noiseSecond.fine.lower < noiseThird.fine.lower := by decide

/-- A $5,000 fine lies inside every tier's range: the amount alone cannot
distinguish a first offence from a third. -/
theorem five_thousand_fits_every_tier :
    noiseFirst.fine.lower ≤ 500000 ∧ 500000 ≤ noiseFirst.fine.upper ∧
    noiseSecond.fine.lower ≤ 500000 ∧ 500000 ≤ noiseSecond.fine.upper ∧
    noiseThird.fine.lower ≤ 500000 ∧ 500000 ≤ noiseThird.fine.upper := by decide

/-- A rule with a well-formed range (`lower ≤ upper`) never conflicts with
itself: disjointness of a range with itself is impossible. -/
theorem no_self_conflict (r : PenaltyRule) (h : r.fine.lower ≤ r.fine.upper) :
    penaltyConflict r r = false := by
  have notLt : ¬ r.fine.upper < r.fine.lower := by omega
  simp [penaltyConflict, FineRange.disjoint, notLt]

/-- The three real N-200 tiers have well-formed ranges. -/
theorem noise_tiers_well_formed :
    noiseFirst.fine.lower ≤ noiseFirst.fine.upper ∧
    noiseSecond.fine.lower ≤ noiseSecond.fine.upper ∧
    noiseThird.fine.lower ≤ noiseThird.fine.upper := by decide

/-- None of the real N-200 tiers conflicts with itself. -/
theorem noise_tiers_no_self_conflict :
    penaltyConflict noiseFirst noiseFirst = false ∧
    penaltyConflict noiseSecond noiseSecond = false ∧
    penaltyConflict noiseThird noiseThird = false := by
  refine ⟨?_, ?_, ?_⟩
  · exact no_self_conflict noiseFirst (by decide)
  · exact no_self_conflict noiseSecond (by decide)
  · exact no_self_conflict noiseThird (by decide)

/-- Two penalty rules about different conduct never conflict, whatever
their ranges are. This is the guard that keeps cross-instrument comparisons
from reporting a conflict for unrelated offences. -/
theorem different_conduct_not_flagged (a b : PenaltyRule)
    (h : (a.conduct == b.conduct) = false) :
    penaltyConflict a b = false := by
  simp [penaltyConflict, h]

/-! ## Cross-instrument ranges: A-700 against N-200

A-700 Schedule 2 prints fines per offence, for example
"5(1) Owning unlicensed dog. $100 $5000", "11(1)(a) Owning dog that is
running at large. $200 $5000" and "15(1)(a) Owning prohibited animal.
$200 $5000". Every printed maximum is $5,000, while N-200 s. 8 caps at
$10,000. Amounts are cents. -/

def animalUnlicensedDog : PenaltyRule :=
  { provision := "A-700 Sch. 2, 5(1)", conduct := "animal licence offence",
    fine := { lower := 10000, upper := 500000 } }

def animalDogAtLarge : PenaltyRule :=
  { provision := "A-700 Sch. 2, 11(1)(a)", conduct := "dog at large",
    fine := { lower := 20000, upper := 500000 } }

/-- The animal ranges and the first noise tier overlap; the range alone
never separates the instruments. -/
theorem animal_and_noise_ranges_not_disjoint :
    FineRange.disjoint animalDogAtLarge.fine noiseFirst.fine = false := by decide

/-- The noise ceiling is exactly twice the animal ceiling ($10,000 against
$5,000). -/
theorem noise_ceiling_double_animal :
    2 * animalUnlicensedDog.fine.upper = noiseFirst.fine.upper := by decide

/-! ## Same conduct, two instruments: persistent barking

* N-200, Schedule A, Part 2, item 5: "Persistent barking, calling,
  whining or the making of any similar persistent noise-making by any
  animal" - prohibited, at all times.
* A-700, s. 12(1): "It is an offence to own a dog that unreasonably
  disturbs the quiet ..." - prohibited. -/

def n200Barking : Rule :=
  { instrument := "N-200", provision := "Schedule A Part 2 item 5",
    modality := .prohibited, subject := "persistent barking", start := 0, stop := 1440 }

def a700DogQuiet : Rule :=
  { instrument := "A-700", provision := "s. 12(1)",
    modality := .prohibited, subject := "persistent barking", start := 0, stop := 1440 }

/-- General: two prohibitions never conflict, however they overlap. -/
theorem two_prohibitions_do_not_conflict (r1 r2 : Rule)
    (h1 : r1.modality = .prohibited) (h2 : r2.modality = .prohibited) :
    conflict r1 r2 = false := by
  simp [conflict, modalityConflict, h1, h2]

/-- The exact pair list for the barking slice is empty. -/
theorem barking_conflicts_exact :
    conflictPairs [n200Barking, a700DogQuiet] = [] := by decide

/-- A pair conflicts exactly when its times overlap and its modalities are
incompatible. This is the characterization the exact pair lists rely on. -/
theorem conflict_iff (r1 r2 : Rule) :
    conflict r1 r2 = true ↔
      overlaps r1 r2 = true ∧ modalityConflict r1.modality r2.modality = true := by
  simp [conflict]

/-! ## Prohibition against permission

s. 4(1): "Notwithstanding any other provisions of this By-law, it shall be
lawful to emit or cause or permit the emission of sound in connection with
emergency measures taken (a) for the immediate health, safety or welfare of
the inhabitants or any of them; (b) for the preservation or restoration of
property".

Modelled as a permission for construction noise where the construction is
an emergency measure. That instantiation is this model's reading, not the
by-law's words. The "notwithstanding" words are the by-law's own resolution
mechanism; the model proves the opposition, not which rule prevails. -/

def emergencyConstructionPermission : Rule :=
  { instrument := "N-200", provision := "s. 4(1)", modality := .permitted,
    subject := "construction", start := 0, stop := 1440 }

/-- The evening construction prohibition and the emergency permission do
conflict: same subject, overlapping time, opposite modalities. -/
theorem emergency_permission_conflicts :
    conflict constructionProhibition emergencyConstructionPermission = true := by decide

/-- The exact list for the three-rule slice: prohibition against exemption,
and prohibition against permission; the exemption and the permission do not
conflict with each other. -/
theorem emergency_slice_exact :
    conflictPairs
        [constructionProhibition, constructionExemption, emergencyConstructionPermission] =
      [(0, 1), (0, 2)] := by decide

/-! ## Winter Parking Order: prohibition against its loading exception

s. 6 bans unattended parking on a highway between 1:00 a.m. and 6:00 a.m.
during a Special Condition Day. s. 8(c) excepts "a commercial vehicle
parked by an operator for a period of time no longer than is necessary for
the expeditious loading or unloading of passengers or materials, and in no
case shall the stop ... exceed thirty minutes". -/

def winterProhibition : Rule :=
  { instrument := "Winter Parking Order", provision := "s. 6", modality := .prohibited,
    subject := "commercial loading", start := 60, stop := 360 }

def winterLoadingExemption : Rule :=
  { instrument := "Winter Parking Order", provision := "s. 8(c)", modality := .exempt,
    subject := "commercial loading", start := 60, stop := 360 }

/-- General: a prohibition and an exemption of the same subject at
overlapping times conflict. -/
theorem prohibition_exempt_conflicts (r1 r2 : Rule)
    (h1 : r1.modality = .prohibited) (h2 : r2.modality = .exempt)
    (h : overlaps r1 r2 = true) : conflict r1 r2 = true := by
  simp [conflict, modalityConflict, h1, h2, h]

/-- The overnight parking ban and the loading exception conflict. -/
theorem winter_loading_conflicts :
    conflict winterProhibition winterLoadingExemption = true := by decide

/-- The exact pair list for the slice. -/
theorem winter_slice_exact :
    conflictPairs [winterProhibition, winterLoadingExemption] = [(0, 1)] := by decide

/-- The 30-minute loading cap is exactly one tenth of the five-hour ban:
ten maximal stops would fill the whole prohibition window. -/
theorem loading_cap_fraction :
    10 * 30 = winterProhibition.stop - winterProhibition.start := by decide

/-- A single maximal loading stop covers less than the ban window. -/
theorem loading_cap_less_than_ban :
    30 < winterProhibition.stop - winterProhibition.start := by decide

/-! ## Charter against Council policy

s. 18(1): a question is decided by a majority "unless otherwise prescribed
by statute or policy". s. 20(1A) lets Council prescribe a greater majority.
The two rules therefore share a subject but both impose a requirement; the
Charter authorizes the policy rather than opposing it. Threshold strength
is modelled in `HalifaxLaw.Governance`. -/

def charterMajority : Rule :=
  { instrument := "HRM Charter", provision := "s. 18(1)", modality := .required,
    subject := "council decision", start := 0, stop := 1440 }

def policyGreaterMajority : Rule :=
  { instrument := "Council policy", provision := "s. 20(1A)", modality := .required,
    subject := "council decision", start := 0, stop := 1440 }

/-- The exact pair list for the Charter/policy slice is empty. -/
theorem charter_policy_exact :
    conflictPairs [charterMajority, policyGreaterMajority] = [] := by decide

/-- General: rules with the same modality never conflict, whatever their
subjects, times or amounts. This is why same-modality slices return an empty
pair list. -/
theorem same_modality_no_conflict (r1 r2 : Rule) (h : r1.modality = r2.modality) :
    conflict r1 r2 = false := by
  have hm : modalityConflict r1.modality r2.modality = false := by
    rw [h]
    cases r2.modality <;> rfl
  simp [conflict, hm]

/-! ## N-300 against N-200

N-300 s. 11: "Every person who violates the provisions of this Part shall be
liable to a penalty of not less than One Hundred Dollars ($100.00) dollars
and not exceeding One Thousand Dollars ($1,000.00)". Amounts are cents. -/

def nuisance11 : PenaltyRule :=
  { provision := "N-300 s. 11", conduct := "nuisance offence",
    fine := { lower := 10000, upper := 100000 } }

/-- The N-300 range and the N-200 first tier overlap. -/
theorem nuisance_and_noise_overlap :
    FineRange.disjoint nuisance11.fine noiseFirst.fine = false := by decide

/-- A $500 fine lies inside both instruments' ranges. -/
theorem five_hundred_in_both :
    nuisance11.fine.lower ≤ 50000 ∧ 50000 ≤ nuisance11.fine.upper ∧
    noiseFirst.fine.lower ≤ 50000 ∧ 50000 ≤ noiseFirst.fine.upper := by decide

/-- The N-300 and N-200 rules name different conduct, so no conflict is
flagged even though their ranges overlap. -/
theorem nuisance_noise_no_conflict :
    penaltyConflict nuisance11 noiseFirst = false :=
  different_conduct_not_flagged nuisance11 noiseFirst (by decide)

/-! ## Street nuisance against neighbourhood noise

* N-300 s. 3(1): "No person shall create, continue or suffer any nuisance to
  exist on or near a street", with s. 3(2)(a)(ii) including activity that
  "creates a disturbance".
* N-200 s. 3(1): no activity that "unreasonably disturbs or tends to disturb
  the peace and tranquillity of a neighbourhood".

Both are modelled with the subject "disturbance". That is a reading: N-200
adds unreasonableness, which this model does not encode. -/

def n200GeneralNoise : Rule :=
  { instrument := "N-200", provision := "s. 3(1)", modality := .prohibited,
    subject := "disturbance", start := 0, stop := 1440 }

def n300StreetNuisance : Rule :=
  { instrument := "N-300", provision := "s. 3(1), (2)(a)(ii)", modality := .prohibited,
    subject := "disturbance", start := 0, stop := 1440 }

/-- Two prohibitions of one subject: the exact pair list is empty. -/
theorem street_noise_slice :
    conflictPairs [n200GeneralNoise, n300StreetNuisance] = [] := by decide

def nuisance4 : PenaltyRule :=
  { provision := "N-300 s. 4", conduct := "disturbance",
    fine := { lower := 5000, upper := 100000 } }

/-- A $500 fine lies inside both N-300 s. 4 ($50-$1,000) and N-200 s. 8(1)
($300-$10,000). -/
theorem five_hundred_in_both_disturbance_penalties :
    nuisance4.fine.lower ≤ 50000 ∧ 50000 ≤ nuisance4.fine.upper ∧
    noiseFirst.fine.lower ≤ 50000 ∧ 50000 ≤ noiseFirst.fine.upper := by decide

/-! ## Fireworks: all-times prohibition against the festive exemption

Schedule A Part 2 item 1 prohibits "the detonation of fireworks or explosive
devices not used in construction or quarrying" at all times. s. 4(2)(a)
says the by-law does not apply on the days listed in Schedule "B" to sound
in connection with traditional, festive or religious activities. Schedule B
lists Canada Day, Natal Day, New Year's Eve and Recognized Religious
Holidays. The exemption is modelled as day-long. -/

def fireworksProhibition : Rule :=
  { instrument := "N-200", provision := "Schedule A Part 2 item 1",
    modality := .prohibited, subject := "fireworks", start := 0, stop := 1440 }

def festiveFireworksExemption : Rule :=
  { instrument := "N-200", provision := "s. 4(2)(a) with Schedule B",
    modality := .exempt, subject := "fireworks", start := 0, stop := 1440 }

/-- The all-times prohibition and the festive exemption conflict. -/
theorem fireworks_conflict :
    conflict fireworksProhibition festiveFireworksExemption = true := by decide

/-- The exact pair list for the fireworks slice. -/
theorem fireworks_slice_exact :
    conflictPairs [fireworksProhibition, festiveFireworksExemption] = [(0, 1)] := by decide

/-- The same fireworks conflict, derived from the general theorem rather
than by evaluating the whole term. -/
theorem fireworks_conflict_via_general :
    conflict fireworksProhibition festiveFireworksExemption = true :=
  prohibition_exempt_conflicts _ _ rfl rfl (by decide)

/-- The modality table is symmetric: checking a pair in either order gives
the same answer. -/
theorem modalityConflict_comm (m1 m2 : Modality) :
    modalityConflict m1 m2 = modalityConflict m2 m1 := by
  cases m1 <;> cases m2 <;> rfl

/-! ## Charter property duty against the M-200 maintenance duty

* HRM Charter s. 354: "Every property in the Municipality must be maintained
  so as not to be dangerous or unsightly." s. 356(1) adds that Council may
  order the owner to remedy the condition.
* M-200 s. 5 (partial quote): "the owner of a building shall maintain the
  building to at least the ..." standards of the by-law.

Both impose a requirement about property maintenance, so the model expects
no conflict. It does not compare the substantive standards. -/

def charter354 : Rule :=
  { instrument := "HRM Charter", provision := "s. 354", modality := .required,
    subject := "property maintenance", start := 0, stop := 1440 }

def m200Maintenance : Rule :=
  { instrument := "M-200", provision := "s. 5", modality := .required,
    subject := "property maintenance", start := 0, stop := 1440 }

/-- The exact pair list for the Charter/M-200 property slice is empty. -/
theorem property_duties_align :
    conflictPairs [charter354, m200Maintenance] = [] := by decide

/-! ## The Charter penalty against the by-law ranges

Charter s. 358(4): a person who permits or causes a dangerous or unsightly
condition, or fails to comply with an order, "is liable, on summary
conviction, to a penalty of not less than one hundred dollars and not more
than five thousand dollars". Amounts are cents. -/

def charterPenalty358 : PenaltyRule :=
  { provision := "HRM Charter s. 358(4)", conduct := "dangerous property offence",
    fine := { lower := 10000, upper := 500000 } }

/-- The Charter ceiling equals A-700's ceiling ($5,000). -/
theorem charter_animal_ceiling_equal :
    charterPenalty358.fine.upper = animalUnlicensedDog.fine.upper := by decide

/-- The Charter range and the N-200 first tier overlap. -/
theorem charter_noise_overlap :
    FineRange.disjoint charterPenalty358.fine noiseFirst.fine = false := by decide

/-- s. 4(1): sound in connection with emergency measures is lawful,
modelled for the fireworks subject. -/
def emergencyFireworksPermission : Rule :=
  { instrument := "N-200", provision := "s. 4(1)", modality := .permitted,
    subject := "fireworks", start := 0, stop := 1440 }

/-- Two real prohibitions from different parts of N-200 do not conflict,
derived from the general same-modality theorem. -/
theorem fireworks_construction_no_conflict :
    conflict fireworksProhibition constructionProhibition = false :=
  same_modality_no_conflict _ _ rfl

/-- The exact pair list for that two-prohibition slice. -/
theorem fireworks_construction_pairs :
    conflictPairs [fireworksProhibition, constructionProhibition] = [] := by decide

/-- The prohibition opposes both the festive exemption and the emergency
permission; the exemption and the permission do not conflict together. -/
theorem fireworks_three_rule_exact :
    conflictPairs [fireworksProhibition, festiveFireworksExemption,
        emergencyFireworksPermission] = [(0, 1), (0, 2)] := by decide

/-- General: a requirement and a prohibition of the same subject at
overlapping times conflict ("you must" against "you must not"). -/
theorem required_prohibition_conflicts (r1 r2 : Rule)
    (h1 : r1.modality = .required) (h2 : r2.modality = .prohibited)
    (h : overlaps r1 r2 = true) : conflict r1 r2 = true := by
  simp [conflict, modalityConflict, h1, h2, h]

/-- A rule never conflicts with itself. -/
theorem no_self_rule_conflict (r : Rule) : conflict r r = false :=
  same_modality_no_conflict r r rfl

/-- The corollary on the real N-200 fireworks rule. -/
theorem fireworks_no_self :
    conflict fireworksProhibition fireworksProhibition = false :=
  no_self_rule_conflict _

/-- The corollary on the real Winter Parking prohibition. -/
theorem winter_no_self :
    conflict winterProhibition winterProhibition = false :=
  no_self_rule_conflict _

/-- A requirement and a permission are consistent ("you must" and "you may"). -/
theorem required_permission_no_conflict (r1 r2 : Rule)
    (h1 : r1.modality = .required) (h2 : r2.modality = .permitted) :
    conflict r1 r2 = false := by
  simp [conflict, modalityConflict, h1, h2]

/-- A permission and an exemption are consistent. -/
theorem permitted_exempt_no_conflict (r1 r2 : Rule)
    (h1 : r1.modality = .permitted) (h2 : r2.modality = .exempt) :
    conflict r1 r2 = false := by
  simp [conflict, modalityConflict, h1, h2]

/-! ## Charter voting duty against the Conflict of Interest Act

* HRM Charter s. 18(2): "Subject to the Municipal Conflict of Interest Act,
  all Council members present, including the person presiding, shall vote on
  a question."
* Municipal Conflict of Interest Act s. 6(1)(c): a member with a pecuniary
  interest shall "refrain from taking any part in the consideration or
  discussion of the matter and from voting on any question relating to the
  matter".

The Charter's own "Subject to" is the resolution; the model proves the
opposition and does not choose between them. -/

def charterVotingDuty : Rule :=
  { instrument := "HRM Charter", provision := "s. 18(2)", modality := .required,
    subject := "council voting", start := 0, stop := 1440 }

def mciaAbstention : Rule :=
  { instrument := "Municipal Conflict of Interest Act", provision := "s. 6(1)(c)",
    modality := .prohibited, subject := "council voting", start := 0, stop := 1440 }

/-- A real required/prohibited conflict: the Charter requires the vote, the
Act forbids it for a conflicted member. -/
theorem charter_mcia_conflict :
    conflict charterVotingDuty mciaAbstention = true := by decide

/-- The same conflict, derived from the general theorem. -/
theorem charter_mcia_conflict_general :
    conflict charterVotingDuty mciaAbstention = true :=
  required_prohibition_conflicts _ _ rfl rfl (by decide)

/-- The exact pair list for the slice. -/
theorem charter_mcia_slice_exact :
    conflictPairs [charterVotingDuty, mciaAbstention] = [(0, 1)] := by decide

/-- Different subject strings never overlap in this model. -/
theorem overlaps_false_of_subject_ne (r1 r2 : Rule)
    (h : (r1.subject == r2.subject) = false) : overlaps r1 r2 = false := by
  simp [overlaps, h]

/-- A structural limitation: the predicate can only flag rules whose subject
strings are equal. Two instruments that describe one conduct in different
words are never compared, so a proved absence is always relative to the
modelling of the subject. -/
theorem different_subject_no_conflict (r1 r2 : Rule)
    (h : (r1.subject == r2.subject) = false) : conflict r1 r2 = false := by
  simp [conflict, overlaps, h]

/-! ## Subject normalization

The exact-subject limitation is addressed by an explicit alias table.
Normalization is only as good as the table, which is a modelling decision. -/

def subjectAliases : List (String × String) :=
  [("dog noise", "persistent barking"), ("neighbourhood disturbance", "disturbance")]

def normalize (s : String) : String :=
  match subjectAliases.find? (fun p => p.1 == s) with
  | some p => p.2
  | none => s

/-- A differently worded dog-noise subject normalizes to the barking subject. -/
theorem dog_noise_normalizes : normalize "dog noise" = "persistent barking" := by decide

/-- A differently worded disturbance subject normalizes to N-300's term. -/
theorem disturbance_normalizes :
    normalize "neighbourhood disturbance" = "disturbance" := by decide

/-- An unknown subject is left alone. -/
theorem unknown_subject_unchanged : normalize "fireworks" = "fireworks" := by decide

/-- The canonical term is a fixed point: aliasing is one level, not a
transitive closure. -/
theorem canonical_subject_fixed :
    normalize "persistent barking" = "persistent barking" ∧
    normalize "disturbance" = "disturbance" := by decide

/-- Normalization respects equality of subjects. -/
theorem normalize_congr {a b : String} (h : a = b) : normalize a = normalize b := by
  rw [h]

/-! ## Applying normalization: A-700's "dog noise" against N-200's
"persistent barking" -/

def a700QuietWording : Rule :=
  { instrument := "A-700", provision := "s. 12(1)", modality := .prohibited,
    subject := "dog noise", start := 0, stop := 1440 }

def normalizedOverlaps (r1 r2 : Rule) : Bool :=
  (normalize r1.subject == normalize r2.subject) && r1.start < r2.stop && r2.start < r1.stop

def normalizedConflict (r1 r2 : Rule) : Bool :=
  normalizedOverlaps r1 r2 && modalityConflict r1.modality r2.modality

/-- With exact subjects the two provisions are never compared. -/
theorem raw_does_not_compare :
    overlaps a700QuietWording n200Barking = false := by decide

/-- Normalization makes them comparable. -/
theorem normalized_compares :
    normalizedOverlaps a700QuietWording n200Barking = true := by decide

/-- They are both prohibitions, so the normalized comparison still finds no
conflict: wording was hiding an overlap, not a contradiction. -/
theorem normalized_still_consistent :
    normalizedConflict a700QuietWording n200Barking = false := by decide

/-- The normalized predicate keeps the subject guard: different normalized
subjects are never flagged. -/
theorem normalization_preserves_guard (r1 r2 : Rule)
    (h : (normalize r1.subject == normalize r2.subject) = false) :
    normalizedConflict r1 r2 = false := by
  simp [normalizedConflict, normalizedOverlaps, h]

/-! ## C-501: designated-site permission against the bicycle-wagon street rule

* s. 37(1): "The sites at which vending is permitted are those designated
  from time to time by Council and set out in Schedule B to this By-law."
* s. 32(3): a person vending from a bicycle wagon "shall not ... make a sale
  on any street except where the bicycle wagon is parked curbside."

Both are modelled with the subject "street vending". s. 32(3) is specific to
bicycle wagons while s. 37(1) is general; that difference is a reading this
model does not encode. -/

def c501StreetVendingPermission : Rule :=
  { instrument := "C-501", provision := "s. 37(1)", modality := .permitted,
    subject := "street vending", start := 0, stop := 1440 }

def c501BicycleWagonSaleProhibition : Rule :=
  { instrument := "C-501", provision := "s. 32(3)", modality := .prohibited,
    subject := "street vending", start := 0, stop := 1440 }

/-- The designated-site permission and the bicycle-wagon street prohibition
conflict at the rule level. -/
theorem c501_vending_conflict :
    conflict c501StreetVendingPermission c501BicycleWagonSaleProhibition = true := by decide

/-- The exact pair list for the slice. -/
theorem c501_vending_slice_exact :
    conflictPairs [c501StreetVendingPermission, c501BicycleWagonSaleProhibition] =
      [(0, 1)] := by decide

/-- The normalized predicate agrees on the real pair: the subjects are
already the same string, so normalization changes nothing here. -/
theorem c501_normalized_conflict :
    normalizedConflict c501StreetVendingPermission c501BicycleWagonSaleProhibition =
      true := by decide

/-! ## Seasonal separation: C-501 vending months against the winter ban

C-501 s. 40(5)(a): a person who vends "shall ... only vend during the months
of May through October in any year". The Winter Parking Order runs from
December 15 to April 15, i.e. December, January, February, March and April
at month granularity. The two seasons cannot share a month. -/

def vendingMonth (m : Nat) : Prop := 5 ≤ m ∧ m ≤ 10

def winterMonth (m : Nat) : Prop :=
  m = 12 ∨ m = 1 ∨ m = 2 ∨ m = 3 ∨ m = 4

/-- No month is both a vending month and a winter-ban month. -/
theorem vending_and_winter_months_disjoint (m : Nat) :
    vendingMonth m → winterMonth m → False := by
  intro hv hw
  simp only [vendingMonth] at hv
  rcases hw with h | h | h | h | h <;> omega

/-! ## Schedule B site evidence

Schedule B lists designated sites as street locations, for example
"Crestfield Drive, North Side, 88 metres West of Hammonds Plains Road", and
newspaper box clusters at transit terminals. The entry below is transcribed
from the schedule; `designated` is a recorded flag, not something Lean
derives from the text. -/

structure VendingSite where
  address : String
  designated : Bool
  deriving DecidableEq, Repr

def scheduleBExample : VendingSite :=
  { address := "Crestfield Drive, North Side, 88 metres West of Hammonds Plains Road",
    designated := true }

/-- The transcribed example is a designated site. -/
theorem scheduleB_example_designated : scheduleBExample.designated = true := rfl

/-- The transcribed example is a street address. -/
theorem scheduleB_example_nonempty : scheduleBExample.address ≠ "" := by decide

/-- Non-leap day-of-year interval for the vending season: May 1 (121) to
October 31 (304). -/
def vendingDay (d : Nat) : Prop := 121 ≤ d ∧ d ≤ 304

/-- The winter order wraps the year end: December 15 (349) onward, or up to
April 15 (105) of the following year. -/
def winterDay (d : Nat) : Prop := 349 ≤ d ∨ d ≤ 105

/-- No day of the year is both a vending day and a winter-ban day. -/
theorem vending_and_winter_days_disjoint (d : Nat) :
    vendingDay d → winterDay d → False := by
  intro hv hw
  simp only [vendingDay] at hv
  rcases hw with h | h <;> omega

/-! ## A place dimension

`Rule` has no place, so the C-501 site overlap could not be expressed.
`PlacedRule` wraps a rule with a place. A place named "municipality" is
municipality-wide and overlaps every place; otherwise places must match.
This is a model choice, not a legal definition of location. -/

structure PlacedRule where
  rule : Rule
  place : String
  deriving DecidableEq, Repr

def placeOverlaps (p1 p2 : String) : Bool :=
  p1 == p2 || p1 == "municipality" || p2 == "municipality"

def placedConflict (r1 r2 : PlacedRule) : Bool :=
  placeOverlaps r1.place r2.place && conflict r1.rule r2.rule

/-- A municipality-wide rule overlaps every place. -/
theorem municipality_overlaps (p : String) : placeOverlaps "municipality" p = true := by
  simp [placeOverlaps]

/-- Different, non-municipality places never conflict. -/
theorem different_place_no_conflict (r1 r2 : PlacedRule)
    (h : placeOverlaps r1.place r2.place = false) : placedConflict r1 r2 = false := by
  simp [placedConflict, h]

def c501PermissionOnStreet : PlacedRule :=
  { rule := c501StreetVendingPermission, place := "street" }

def c501BicycleOnStreet : PlacedRule :=
  { rule := c501BicycleWagonSaleProhibition, place := "street" }

def c501PermissionInPark : PlacedRule :=
  { rule := c501StreetVendingPermission, place := "park" }

/-- On a street the two C-501 rules conflict, place included. -/
theorem c501_placed_conflict :
    placedConflict c501PermissionOnStreet c501BicycleOnStreet = true := by decide

/-- A park permission does not conflict with a street prohibition. -/
theorem c501_park_vs_street_no_conflict :
    placedConflict c501PermissionInPark c501BicycleOnStreet = false := by decide

/-- The bicycle-wagon prohibition, read as municipality-wide, overlaps the
street place of every designated site. -/
def c501BicycleMunicipal : PlacedRule :=
  { rule := c501BicycleWagonSaleProhibition, place := "municipality" }

theorem c501_bicycle_overlaps_street :
    placeOverlaps c501BicycleMunicipal.place c501PermissionOnStreet.place = true := by decide

/-- And it still conflicts with the street permission, since the rules conflict. -/
theorem c501_bicycle_municipal_conflict :
    placedConflict c501PermissionOnStreet c501BicycleMunicipal = true := by decide

/-- A designated-site permission at a transit terminal. -/
def c501PermissionTerminal : PlacedRule :=
  { rule := c501StreetVendingPermission, place := "terminal" }

/-- A terminal place and a street prohibition do not conflict by place. -/
theorem terminal_vs_street_no_conflict :
    placedConflict c501PermissionTerminal c501BicycleOnStreet = false := by decide

/-- The municipality-wide instantiation at a park place. -/
theorem municipality_overlaps_park :
    placeOverlaps "municipality" "park" = true :=
  municipality_overlaps "park"

/-- And at a transit terminal place. -/
theorem municipality_overlaps_terminal :
    placeOverlaps "municipality" "terminal" = true :=
  municipality_overlaps "terminal"

/-- Any place equal to "street" overlaps the street place. -/
theorem street_place_overlaps (p : String) (h : p = "street") :
    placeOverlaps p "street" = true := by
  subst h
  simp [placeOverlaps]

/-- A municipality-wide rule overlaps every place from either side. -/
theorem municipality_overlaps_right (p : String) : placeOverlaps p "municipality" = true := by
  simp [placeOverlaps]

/-- The street place overlaps itself, as the general lemma says. -/
theorem street_overlaps_itself : placeOverlaps "street" "street" = true :=
  street_place_overlaps "street" rfl

/-- Any rule at a street site conflicts with the street-placed bicycle
prohibition whenever the underlying rules conflict. -/
theorem street_site_conflict (r : Rule)
    (h : conflict r c501BicycleWagonSaleProhibition = true) :
    placedConflict ⟨r, "street"⟩ c501BicycleOnStreet = true := by
  unfold placedConflict c501BicycleOnStreet placeOverlaps
  simp [h]

/-- A single rule can never form a conflict pair: the enumerator requires
`i < j`, and there is no second index. -/
theorem single_rule_pairs (r : Rule) : conflictPairs [r] = [] := by simp [conflictPairs]

/-! ## P-1200 permit exemption against the Winter Parking prohibition

* P-1200 s. 8: "Any permit issued pursuant to this By-law is an exemption
  from certain parking ...".
* Winter Parking Order s. 6 (OCR): "no person shall park an unattended
  vehicle ... between the hours of 1:00 am and 6:00 am"; s. 7 says the order
  applies "notwithstanding ... any parking permits issued by the
  Municipality".

The order's "notwithstanding" is its own resolution; the model proves the
opposition, not the resolution. -/

def p1200PermitExemption : Rule :=
  { instrument := "P-1200", provision := "s. 8", modality := .exempt,
    subject := "on-street parking", start := 0, stop := 1440 }

def winterOvernightProhibition : Rule :=
  { instrument := "Winter Parking Order", provision := "s. 6", modality := .prohibited,
    subject := "on-street parking", start := 60, stop := 360 }

/-- The overnight prohibition and the permit exemption conflict. -/
theorem permit_ban_conflict :
    conflict winterOvernightProhibition p1200PermitExemption = true := by decide

/-- The exact pair list for the slice. -/
theorem permit_ban_slice_exact :
    conflictPairs [winterOvernightProhibition, p1200PermitExemption] = [(0, 1)] := by decide

/-- A municipality-wide placed rule conflicts with any placed rule whose
underlying rules conflict. -/
theorem placed_conflict_municipality (r1 r2 : PlacedRule)
    (h : conflict r1.rule r2.rule = true) :
    placedConflict ⟨r1.rule, "municipality"⟩ r2 = true := by
  unfold placedConflict placeOverlaps
  simp [h]

/-! ## M-200 penalty against the Charter

M-200 s. 40(2): first offence "not less than one hundred and fifty dollars
($150.00) and not more than ten thousand dollars ($10,000.00)" (second $250,
third $450). The Charter's dangerous-premises penalty is $100-$5,000
(s. 358(4)). Amounts are cents. -/

def m200First : PenaltyRule :=
  { provision := "M-200 s. 40(2)(a)", conduct := "residential standards offence",
    fine := { lower := 15000, upper := 1000000 } }

/-- The two ranges overlap. -/
theorem m200_charter_overlap :
    FineRange.disjoint m200First.fine charterPenalty358.fine = false := by decide

/-- The by-law ceiling is exactly twice the Charter's dangerous-premises
ceiling ($10,000 against $5,000). -/
theorem m200_ceiling_double_charter :
    2 * charterPenalty358.fine.upper = m200First.fine.upper := by decide

/-! ## A documented false positive

Charter s. 354 requires property to be maintained; s. 358(4) makes permitting
or causing a dangerous condition an offence (modelled here as prohibited).
An owner can satisfy both, so they are not genuinely contradictory. But if
both are given the subject "property condition", the model flags a conflict.
This theorem records that coarseness: subject assignment carries the legal
judgment, and equal subjects are not proof of equal conduct. -/

def charterMaintenanceDuty : Rule :=
  { instrument := "HRM Charter", provision := "s. 354", modality := .required,
    subject := "property condition", start := 0, stop := 1440 }

def charterDangerousConditionOffence : Rule :=
  { instrument := "HRM Charter", provision := "s. 358(4)", modality := .prohibited,
    subject := "property condition", start := 0, stop := 1440 }

/-- The coarse model reports a conflict for two compatible duties. -/
theorem coarse_subject_false_positive :
    conflict charterMaintenanceDuty charterDangerousConditionOffence = true := by decide

/-- The festive exemption read with its own subject ("festive activities")
rather than "fireworks" does NOT conflict with the fireworks prohibition.
Together with `fireworks_conflict`, this shows the proved conflict depends
on the subject mapping, not only on the provisions. -/
theorem fireworks_conflict_subject_dependent :
    conflict fireworksProhibition
      { instrument := "N-200", provision := "s. 4(2)(a)", modality := .exempt,
        subject := "festive activities", start := 0, stop := 1440 } = false := by decide

/-- With s. 32(3)'s subject read as its narrower own words ("bicycle-wagon
sales") instead of "street vending", the conflict with the designated-site
permission disappears. As with the fireworks pair, the result depends on
the subject mapping. -/
theorem c501_conflict_subject_dependent :
    conflict c501StreetVendingPermission
      { instrument := "C-501", provision := "s. 32(3)", modality := .prohibited,
        subject := "bicycle-wagon sales", start := 0, stop := 1440 } = false := by decide

/-- A pair is robust when it conflicts under both the broad and the narrow
subject reading of its rules. -/
def robustPair (r1 r2 r1' r2' : Rule) : Bool :=
  conflict r1 r2 && conflict r1' r2'

/-- The fireworks pair is NOT robust: it fails under the narrow reading. -/
theorem fireworks_pair_not_robust :
    robustPair fireworksProhibition festiveFireworksExemption
      fireworksProhibition
      { instrument := "N-200", provision := "s. 4(2)(a)", modality := .exempt,
        subject := "festive activities", start := 0, stop := 1440 } = false := by decide

/-- The Charter/MCIA pair IS robust: both provisions are modelled at their own
section level, so the broad and narrow readings coincide. -/
theorem mcia_pair_robust :
    robustPair charterVotingDuty mciaAbstention charterVotingDuty mciaAbstention = true := by decide

/-- The C-501 pair is not robust under the narrower reading of s. 32(3). -/
theorem c501_pair_not_robust :
    robustPair c501StreetVendingPermission c501BicycleWagonSaleProhibition
      c501StreetVendingPermission
      { instrument := "C-501", provision := "s. 32(3)", modality := .prohibited,
        subject := "bicycle-wagon sales", start := 0, stop := 1440 } = false := by decide

/-- The winter parking pair is not robust: the prohibition read as
"unattended parking" and the exception as "commercial loading" no longer share
a subject. -/
theorem winter_pair_not_robust :
    robustPair winterProhibition winterLoadingExemption
      { instrument := "Winter Parking Order", provision := "s. 6", modality := .prohibited,
        subject := "unattended parking", start := 60, stop := 360 }
      { instrument := "Winter Parking Order", provision := "s. 8(c)", modality := .exempt,
        subject := "commercial loading", start := 60, stop := 360 } = false := by decide

/-- Robustness entails that both readings conflict. -/
theorem robust_implies_both (r1 r2 r1' r2' : Rule)
    (h : robustPair r1 r2 r1' r2' = true) :
    conflict r1 r2 = true ∧ conflict r1' r2' = true := by
  simpa [robustPair] using h

/-- Conversely, if both readings conflict, the pair is robust. -/
theorem both_implies_robust (r1 r2 r1' r2' : Rule)
    (h : conflict r1 r2 = true ∧ conflict r1' r2' = true) :
    robustPair r1 r2 r1' r2' = true := by
  simpa [robustPair] using h

/-- Full characterization of the robustness grade. -/
theorem robust_iff_both (r1 r2 r1' r2' : Rule) :
    robustPair r1 r2 r1' r2' = true ↔
      conflict r1 r2 = true ∧ conflict r1' r2' = true := by
  constructor
  · exact robust_implies_both _ _ _ _
  · exact both_implies_robust _ _ _ _

/-- The grade does not depend on which reading is called broad. -/
theorem robustPair_comm (r1 r2 r1' r2' : Rule) :
    robustPair r1 r2 r1' r2' = robustPair r1' r2' r1 r2 := by
  simp [robustPair, Bool.and_comm]

end HalifaxLaw.Conflicts
