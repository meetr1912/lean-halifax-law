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
## 2026-12-09 - Competing penalties machinery

- Slice: none yet from real Halifax penalties. This run added the reusable
  penalty model to HalifaxLaw/Conflicts.lean: FineRange, disjoint,
  PenaltyRule, penaltyConflict, and the general theorem
  disjoint_penalties_conflict (same conduct + disjoint ranges => conflict).
- Worked example: two illustrative rules (clearly labelled, NOT Halifax fine
  amounts) with ranges 100-200 and 30-50; proved to conflict by decide.
- Proved absence/conflict: the example conflict is proved; no real penalty
  conflict is claimed.
- Why no real slice: the penalty clauses have not been extracted from the
  by-law PDFs yet. Inventing fine amounts would violate the sourcing rules.
- Next target: extract the offence and penalty clauses of N-200 (s. 9 and
  any schedule fines) and of one traffic-style by-law, then compare their
  ranges for one conduct. Why: that is the first real competing-penalty test.
## 2026-12-09 - Overlap is not conflict

- Slice: the illustrative penalty rules in HalifaxLaw/Conflicts.lean.
- Proved: exampleA and exampleB (disjoint ranges) conflict; exampleA and
  exampleC (overlapping ranges 100-200 and 150-250) do NOT. So the predicate
  is a sufficient detector, not a decision procedure for "no real conflict".
- Not established: that overlapping penalties are lawful or consistent -
  only that this predicate does not flag them.
- Next target: extract the real offence/penalty provisions from N-200 and
  one traffic by-law, then compare their ranges for one conduct.
## 2026-12-09 - Real penalty ranges: N-200 s. 8

- Slice: N-200 s. 8 Offence and Penalty. First offence $300-$10,000,
  second $700-$10,000, third and later $1,000-$10,000 (cents in the model).
- Proved in HalifaxLaw/Conflicts.lean:
  - noise_ranges_overlap: no pair of tiers is disjoint (all share the
    $10,000 upper bound), so the amount alone does not determine the tier.
  - noise_minima_increase: the minimum fines strictly increase.
  - five_thousand_fits_every_tier: $5,000 is possible under every tier.
- Proved absence: no competing-penalty conflict between the tiers, because
  their ranges overlap. That does not mean the scheme is consistent - only
  that range disjointness does not flag it.
- Not established: whether the tiers are correctly applied, which tier a
  court would use, or that any fine is lawful.
- Next target: two different instruments penalising one conduct (for
  example N-200 and a nuisance by-law), where disjoint ranges would be a
  real conflict. Why: same-instrument tiers are designed to overlap.
## 2026-12-09 - Self-conflict soundness

- Slice: the penalty predicate itself.
- Proved: no_self_conflict - a rule whose range is well formed (lower <= upper)
  never conflicts with itself. This pins down the predicate's behaviour on
  the diagonal and complements disjoint_penalties_conflict.
- Proved absence: no self-conflict for well-formed rules. Ill-formed ranges
  (lower > upper) are not covered and would be a data error.
- Not established: anything about two different instruments.
- Next target: the first cross-instrument penalty pair (N-200 vs N-300 or a
  traffic by-law). Why: that is where disjoint ranges become a real finding.
## 2026-12-09 - The real N-200 tiers are well formed

- Slice: N-200 s. 8(1)-(3), the three real penalty tiers.
- Proved: noise_tiers_well_formed (every lower <= upper) and
  noise_tiers_no_self_conflict (each tier's range is not disjoint from
  itself), by applying the general no_self_conflict theorem to real data.
- Proved absence: no tier self-conflicts. This says nothing about pairs of
  different tiers or different instruments.
- Next target: cross-instrument penalty pair. Why: same-instrument tiers
  are designed to overlap, so only two instruments can yield a real finding.
## 2026-12-09 - Cross-conduct guard

- Slice: the penalty predicate, prepared for cross-instrument comparison.
- Proved: different_conduct_not_flagged - when the conduct strings differ,
  no conflict is flagged whatever the ranges are.
- Why this and not a real cross-instrument pair: A-700 (Animal) states its
  fines in Schedule 2, which is outside the main-body inventory, and N-300
  is not in the cached corpus. Guessing amounts would violate the sourcing
  rules.
- Proved absence: nothing about any real cross-instrument pair yet.
- Next target: extract A-700 Schedule 2 (or download N-300) so two real
  instruments can be compared for one conduct. Why: the guard is only
  useful once real cross-instrument rules exist.
## 2026-12-09 - Cross-instrument ranges: A-700 vs N-200

- Slice: A-700 Schedule 2 (animal fines, e.g. 5(1) $100-$5,000,
  11(1)(a) $200-$5,000, 15(1)(a) $200-$5,000) against N-200 s. 8
  (noise, first tier $300-$10,000).
- Proved in HalifaxLaw/Conflicts.lean:
  - animal_and_noise_ranges_not_disjoint: the ranges overlap.
  - noise_ceiling_double_animal: the noise ceiling is exactly twice the
    animal ceiling ($10,000 vs $5,000).
- Proved absence: no disjoint-range conflict between these instruments; the
  fine range cannot identify which instrument applies.
- Not established: that the same conduct is covered by both, which
  instrument or section prevails, or any court outcome.
- Next target: find one conduct covered by both an animal and a noise
  provision (dog barking is the obvious candidate: A-700 s. 12 vs N-200
  Schedule A Part 2 item 5) and encode both rules for that subject. Why:
  same conduct is what turns overlapping ranges into a real conflict test.
## 2026-12-09 - Dog barking: A-700 s. 12 vs N-200 Schedule A

- Slice: one conduct, two instruments.
  - N-200 Schedule A Part 2 item 5: persistent barking by any animal,
    prohibited at all times.
  - A-700 s. 12(1): offence to own a dog that unreasonably disturbs the
    quiet, prohibited.
- Proved in HalifaxLaw/Conflicts.lean:
  - two_prohibitions_do_not_conflict: general, two prohibitions never conflict.
  - barking_conflicts_exact: conflictPairs [n200Barking, a700DogQuiet] = [].
- Proved absence: the two instruments do not contradict each other on this
  slice; they both prohibit.
- Not established: that the two provisions apply to the same facts, which
  one an enforcement officer would lay, or any court outcome.
- Next target: a prohibition against a permission. Candidate: N-200 s. 4
  exemptions (municipal contractors) against Schedule A construction
  prohibition, already partly modelled, or a Charter power against a
  by-law requirement. Why: prohibitions stack; only opposite modalities test.
## 2026-12-09 - Characterization of the conflict predicate

- Slice: the predicate itself.
- Proved: conflict_iff - a pair conflicts exactly when its times overlap and
  its modalities are incompatible. The exact pair lists now rest on a stated
  equivalence rather than on unfolding the definition each time.
- Proved absence: nothing new about real instruments; this run adds no legal
  claim.
- Next target: a real prohibition against a real permission. Candidate: the
  N-200 s. 4(1) emergency permission against a Schedule A prohibition during
  an emergency, or a Charter power against a by-law requirement. Why: that
  pairing is the only one that can produce a genuine contradiction.
## 2026-12-09 - N-200: prohibition against permission (emergency)

- Slice: N-200 s. 4(1) emergency permission (modelled as permitting
  construction noise during emergency measures) against the Schedule A Part 3
  construction prohibition, with the s. 4(2)(c) municipal exemption.
- Proved in HalifaxLaw/Conflicts.lean:
  - emergency_permission_conflicts: the prohibition and the permission
    conflict (same subject, overlapping time, opposite modalities).
  - emergency_slice_exact: conflictPairs [prohibition, exemption, permission]
    = [(0, 1), (0, 2)].
- This is a real rule-level conflict, the first proved one with a
  permission. The by-law resolves it itself with "Notwithstanding any other
  provisions of this By-law"; the model does not.
- Not established: which provision prevails in fact, whether a given
  construction was an emergency measure, or any court outcome.
- Next target: the same opposition inside the Winter Parking Order (s. 8
  loading exception against the s. 6 overnight prohibition) or a Charter
  power against a by-law duty. Why: a second real prohibition/permission pair
  tests whether the pattern repeats outside N-200.
## 2026-12-09 - Winter Parking Order: prohibition against loading exception

- Slice: s. 6 overnight parking prohibition (1:00-6:00 a.m.) against s. 8(c)
  commercial loading exception (stop not to exceed 30 minutes).
- Proved in HalifaxLaw/Conflicts.lean:
  - prohibition_exempt_conflicts: general, prohibition + exemption of one
    subject at overlapping times conflict.
  - winter_loading_conflicts: the two rules conflict.
  - winter_slice_exact: conflictPairs [...] = [(0, 1)].
- The conflict is real at the rule level: the exception carves out conduct
  the prohibition covers. That is how exceptions normally work; the proof
  shows the overlap is explicit, not that anything is wrong.
- Not established: whether a given stop qualifies, which rule an enforcement
  officer applies, or any court outcome.
- Next target: a Charter power against a by-law duty (the only remaining
  cross-instrument class), or model the 30-minute cap against the 5-hour
  prohibition window. Why: the cap is a numeric threshold that can be
  checked exactly.
## 2026-12-09 - Loading cap against the ban window

- Slice: Winter Parking Order s. 8(c) 30-minute cap against the s. 6
  1:00-6:00 a.m. prohibition (300 minutes).
- Proved: loading_cap_fraction (ten maximal stops equal the ban window) and
  loading_cap_less_than_ban (one stop is shorter).
- Reading: the exception cannot swallow the prohibition in one stop, but it
  is not bounded across stops; the order does not say whether consecutive
  stops may chain. That gap is recorded, not resolved.
- Not established: whether chained stops are lawful, or how an officer
  would treat them.
- Next target: a Charter power against a by-law duty, the last
  cross-instrument class. Why: it is the only remaining rule pair with a
  higher-order authority on one side.
## 2026-12-09 - Charter against Council policy

- Slice: HRM Charter s. 18(1) majority rule against a Council policy made
  under s. 20(1A) prescribing a greater majority.
- Proved: charter_policy_exact - the exact pair list is empty, because both
  rules impose a requirement and the Charter expressly authorizes the policy
  ("unless otherwise prescribed by statute or policy").
- Proved absence: no rule-level conflict in this class. The threshold
  difference is real and is modelled separately in HalifaxLaw/Governance
  (a 9-8 vote passes simply but fails two-thirds of members).
- Not established: whether a particular policy was validly made or applied.
- Next target: keep widening the real-corpus conflict search, e.g. the
  fireworks and firearm prohibitions in N-200 against other instruments, or
  a building/fire by-law against the Charter's dangerous-premises powers.
  Why: each new instrument pair tests a different part of the model.
## 2026-12-09 - Same-modality theorem and the fireworks search

- Searched: N-200 Schedule A Part 2 items 1-2 (fireworks/explosives and
  firearms, prohibited at all times) against O-109 Open Air Burning.
  O-109's extracted text has no fireworks, pyrotechnics or display
  provision, so there is no real cross-instrument pair to model.
- Proved: same_modality_no_conflict - rules with the same modality never
  conflict, whatever their subjects, times or amounts. This explains why
  every same-modality slice returns an empty list.
- Proved absence: no conflict is possible for same-modality pairs by this
  predicate; the fireworks pair could not be tested.
- Not established: anything about N-300 or other instruments not read.
- Next target: N-300 Nuisance (not yet cached) against N-200, or a
  building/fire by-law against the Charter. Why: a real opposite-modality
  pair outside N-200 and Winter Parking is still missing.
## 2026-12-09 - N-300 Nuisance against N-200 Noise

- Slice: N-300 s. 11 penalty ($100-$1,000) against N-200 s. 8(1) first tier
  ($300-$10,000). N-300 was downloaded and added to the article inventory.
- Proved in HalifaxLaw/Conflicts.lean:
  - nuisance_and_noise_overlap: the two ranges are not disjoint.
  - five_hundred_in_both: a $500 fine lies inside both ranges.
- Proved absence: no disjoint-range conflict; the amount cannot identify the
  instrument.
- Not established: that the same conduct falls under both by-laws, or which
  one applies.
- Next target: read N-300's street-nuisance prohibition (Part 1) against
  N-200's general prohibition (s. 3(1)). Why: both are open-ended
  prohibitions and may name the same conduct.
## 2026-12-09 - N-300/N-200: different conduct, no flagged conflict

- Slice: N-300 s. 11 ($100-$1,000) against N-200 s. 8(1) ($300-$10,000).
- Proved: nuisance_noise_no_conflict - the two rules name different conduct
  ("nuisance offence" against "noise offence"), so the guard returns false
  even though the ranges overlap.
- Proved absence: no conflict is flaggable for this pair. Combined with the
  overlap theorem, the amount and the range both fail to separate the
  instruments.
- Not established: that no person could ever be charged under both, which
  would need the actual conduct definitions read side by side.
- Next target: read N-300 Part 1 (street nuisance) against N-200 s. 3(1)
  (unreasonable disturbance) and decide whether they name one conduct.
## 2026-12-09 - Street nuisance against neighbourhood noise

- Slice: N-300 s. 3(1), (2)(a)(ii) (nuisance on or near a street, including
  activity that "creates a disturbance") against N-200 s. 3(1) (activity that
  "unreasonably disturbs ... the peace and tranquillity of a neighbourhood").
- Proved: street_noise_slice - conflictPairs [...] = [] (two prohibitions),
  and five_hundred_in_both_disturbance_penalties - $500 lies inside both
  N-300 s. 4 ($50-$1,000) and N-200 s. 8(1) ($300-$10,000).
- Reading: both are modelled with the subject "disturbance"; N-200 adds
  unreasonableness, which the model does not encode.
- Proved absence: no modality conflict; the penalty ranges overlap.
- Not established: that the two provisions cover one act, which one an
  officer would lay, or any court outcome.
- Next target: a by-law against the Charter's dangerous-premises powers, or
  the fireworks prohibition against another instrument that permits them.
## 2026-12-10 - Fireworks: all-times prohibition against the festive exemption

- Slice inside N-200: Schedule A Part 2 item 1 (detonation of fireworks,
  prohibited at all times) against s. 4(2)(a) with Schedule B (by-law does
  not apply on Canada Day, Natal Day, New Year's Eve and Recognized Religious
  Holidays for festive activities).
- Proved: fireworks_conflict (the two rules conflict) and
  fireworks_slice_exact (conflictPairs = [(0, 1)]).
- This is a real rule-level conflict inside one instrument: the exemption
  carves out days the prohibition covers all day. Normal exception design,
  but now explicit.
- Not established: whether the exemption really covers private fireworks,
  which provision prevails, or any court outcome.
- Next target: a by-law against the Charter's dangerous-premises powers.
  Why: it is the only remaining higher-order pair not yet modelled.
## 2026-12-10 - Fireworks conflict derived from the general theorem

- Slice: the same N-200 fireworks prohibition/exemption pair.
- Proved: fireworks_conflict_via_general - the concrete conflict follows
  from prohibition_exempt_conflicts, not only from whole-term evaluation.
  This ties the real-data result to the general lemma.
- Proved absence: nothing new; the conflict was already established.
- Not established: which provision prevails or any court outcome.
- Next target: a by-law against the Charter's dangerous-premises powers.
  It needs a longer read of the Charter, which this run did not have room
  for; it is the last higher-order pair.
## 2026-12-10 - Symmetry of the modality table

- Slice: the modalityConflict table.
- Proved: modalityConflict_comm - checking a pair of modalities in either
  order gives the same answer, by exhaustive cases.
- Proved absence: nothing about instruments; this is a property of the model.
- Not established: full symmetry of `conflict`, which also needs the subject
  equality and the interval comparisons to commute.
- Next target: a by-law against the Charter's dangerous-premises powers.
  Why: it is the last higher-order pair, and it needs a dedicated run with
  a longer Charter read.
## 2026-12-10 - Charter property duty against M-200 maintenance duty

- Slice: HRM Charter s. 354 ("Every property ... must be maintained so as not
  to be dangerous or unsightly", with s. 356 remedy orders) against M-200 s. 5
  (owner shall maintain the building to the by-law standards).
- Proved: property_duties_align - conflictPairs [...] = [].
- Proved absence: the two required duties do not conflict at the modality
  level. The substantive standards are not compared.
- Not established: whether M-200 meets the Charter's minimum, or how a remedy
  order interacts with a by-law order.
- Next target: compare the Charter s. 356 remedy order (permitted) with an
  M-200 order to repair (required) for one subject, or the penalty ranges:
  Charter s. 358(4) is $100-$5,000. Why: an order power against a duty is the
  closest pair to a real procedural conflict.
## 2026-12-10 - Charter dangerous-premises penalty against by-law ranges

- Slice: HRM Charter s. 358(4) penalty ($100-$5,000) against A-700 Schedule 2
  ($100-$5,000 examples) and N-200 s. 8(1) ($300-$10,000).
- Proved: charter_animal_ceiling_equal (the Charter and A-700 ceilings are
  both $5,000) and charter_noise_overlap (the Charter range overlaps N-200's).
- Proved absence: no disjoint-range conflict; the Charter range is contained
  in the noise range and shares A-700's ceiling.
- Not established: that the same conduct falls under these instruments.
- Next target: the Charter s. 356 remedy order against an M-200 repair duty,
  or keep widening the instrument set.
## 2026-12-10 - Fireworks: prohibition against exemption and permission

- Slice: N-200 fireworks prohibition (Schedule A Part 2 item 1) with the
  festive exemption (s. 4(2)(a), Schedule B) and the emergency permission
  (s. 4(1), modelled for the fireworks subject).
- Proved: fireworks_three_rule_exact - conflictPairs = [(0, 1), (0, 2)].
  The exemption and the permission do not conflict with each other.
- Not established: whether private fireworks count as a festive activity,
  which rule prevails, or any court outcome.
- Next target: the Charter s. 356 remedy order against an M-200 repair duty,
  or a fresh instrument pair. Why: the N-200 fireworks cluster is now fully
  analysed.
## 2026-12-10 - Modelling gap fixed: required against prohibited

- Slice: the modality table itself.
- Change: modalityConflict now reports required/prohibited as incompatible
  ("you must" against "you must not"). Every earlier exact list still proves
  unchanged, which the build re-checked.
- Proved: required_prohibition_conflicts - general theorem for overlapping
  rules of those two modalities; modalityConflict_comm still holds.
- Not established: any new instrument finding; this makes the model able to
  detect a contradiction class it previously missed.
- Next target: search the corpus for a real required/prohibited pair, e.g.
  Charter s. 18(2) (members shall vote) against a by-law that prohibits
  voting in some circumstance, or an M-200 repair duty against a prohibition.
## 2026-12-10 - Consolidated the proved conflict record

- Slice: none new. This run gathered the proved conflicts and proved
  absences into results/conflicts-summary.json and regenerated the published
  report (site/index.html).
- The modality table now covers the full taxonomy: permission/exemption
  against prohibition, and requirement against prohibition.
- Why no new theorem: the remaining target (a real required/prohibited pair)
  does not exist in the modelled corpus, so the honest next step is to widen
  the corpus, not to add filler lemmas.
- Next target: add instruments until a required/prohibited pair appears, or
  read the Municipal Conflict of Interest Act provisions incorporated by
  Charter s. 18(2).
## 2026-12-10 - Two real prohibitions, derived generally

- Slice: N-200 fireworks prohibition (Schedule A Part 2 item 1) against
  N-200 construction prohibition (Schedule A Part 3 item 11).
- Proved: fireworks_construction_no_conflict, derived from
  same_modality_no_conflict, and fireworks_construction_pairs ([]).
- Proved absence: two prohibitions cannot conflict by this predicate.
- Not established: anything about the conduct definitions.
- Next target: widen the corpus for a required/prohibited pair, or read the
  Municipal Conflict of Interest Act provisions incorporated by Charter
  s. 18(2). Why: the model now covers the taxonomy; the missing ingredient
  is a real opposite-modality pair it has not seen.
## 2026-12-10 - A rule never conflicts with itself

- Slice: the self-pair, on the real fireworks and winter-parking rules.
- Proved: no_self_rule_conflict (corollary of same_modality_no_conflict),
  fireworks_no_self, winter_no_self.
- Proved absence: self-conflict is impossible by this predicate.
- Not established: anything about distinct rules.
- Next target: widen the corpus, or the Municipal Conflict of Interest Act
  incorporated by Charter s. 18(2). Why: the model's taxonomy is complete;
  only new source material can produce a new kind of finding.
## 2026-12-10 - Remaining consistent modality pairs

- Slice: the modality table.
- Proved: required_permission_no_conflict ("you must" with "you may") and
  permitted_exempt_no_conflict.
- Together with same_modality_no_conflict, every non-conflicting modality
  pair now has a general theorem; the conflicting pairs have theirs.
- Not established: anything about instruments; this completes the model.
- Next target: with the taxonomy complete, only new source material can add
  a finding: widen the corpus or read the Municipal Conflict of Interest Act
  incorporated by Charter s. 18(2).
## 2026-12-10 - Taxonomy completion recorded in the report

- Slice: none new. The published conflicts summary now states that every
  modality pair is classified.
- No new theorem: the model is complete for the current corpus, and filler
  lemmas would not advance the mission.
- Next target: new source material - the Municipal Conflict of Interest Act
  incorporated by Charter s. 18(2), or more instruments - so a real
  required/prohibited pair can be tested.
## 2026-12-10 - The real required/prohibited pair: Charter s. 18(2) vs MCIA s. 6(1)(c)

- Slice: HRM Charter s. 18(2) ("Subject to the Municipal Conflict of Interest
  Act, all Council members present ... shall vote") against Municipal
  Conflict of Interest Act s. 6(1)(c) (a member with a pecuniary interest
  shall refrain from voting). MCIA text obtained from nslegislature.ca.
- Proved: charter_mcia_conflict, charter_mcia_conflict_general (from
  required_prohibition_conflicts) and charter_mcia_slice_exact ([(0, 1)]).
- This closes the last modality class with a real pair. The Charter's own
  "Subject to" resolves it; the model does not choose.
- Not established: how a court applies the MCIA, or which rule prevails in a
  given case.
- Next target: none in the current corpus - the taxonomy is now exercised on
  every class with real text. Further runs should widen the instrument set.
## 2026-12-10 - Proved limitation: exact subject matching

- Slice: the predicate itself.
- Proved: overlaps_false_of_subject_ne and different_subject_no_conflict - the
  model can only flag rules whose subject strings are equal.
- Consequence: every proved absence is relative to how the subject was
  modelled. Two instruments describing one conduct in different words are
  never compared, so absences are lower bounds on real conflicts.
- Not established: any instrument finding; this is a limit of the method.
- Next target: widen the instrument set, or build a subject-normalization
  layer (synonym/definition mapping) so differently worded rules can be
  compared. Why: it is the main remaining source of false negatives.
## 2026-12-10 - Subject normalization layer

- Slice: the subject model.
- Proved: dog_noise_normalizes ("dog noise" -> "persistent barking"),
  disturbance_normalizes ("neighbourhood disturbance" -> "disturbance") and
  unknown_subject_unchanged.
- Effect: the alias table lets differently worded subjects be compared, which
  the exact-subject limitation previously forbade. It does not change any
  existing exact list, because those pairs were already given one string.
- Not established: that the aliases are legally correct - the table is a
  modelling decision and each entry needs a source.
- Next target: apply normalize inside overlaps, then re-run every exact list
  and see which absence becomes a conflict. Why: that is the first test of
  whether wording was hiding a real conflict.
## 2026-12-10 - Normalization structure

- Slice: the alias table.
- Proved: canonical_subject_fixed (aliasing is one level, not a transitive
  closure) and normalize_congr (normalization respects equality).
- Not done: applying normalize inside overlaps. That needs a real
  differently-worded rule pair to show a changed result; the corpus has none
  yet, and a made-up pair would be a fake finding.
- Next target: find a sourced alias pair, i.e. two real provisions that name
  one conduct in different words, then re-run the exact lists with normalize.
## 2026-12-10 - Real Charter/MCIA pair added to the report

- Slice: none new. The published summary now includes the real
  required/prohibited pair: Charter s. 18(2) against MCIA s. 6(1)(c).
- No new theorem: the alias test needs a sourced differently-worded pair
  with opposite modalities, and the corpus has none.
- Next target: add instruments until such a pair exists, or normalize inside
  overlaps once it does.
## 2026-12-10 - Normalization applied to real wording

- Slice: A-700 s. 12(1) "dog noise" against N-200 Schedule A Part 2 item 5
  "persistent barking", both prohibitions.
- Proved: raw_does_not_compare (exact subjects differ, so the predicate
  never compares them), normalized_compares (the alias table makes them
  comparable), normalized_still_consistent (both prohibitions, so no
  conflict: wording was hiding an overlap, not a contradiction).
- Not established: that the alias is legally correct - "dog noise" and
  "persistent barking" are modelled as one subject by decision, not by a
  source that defines them as synonyms.
- Next target: a differently worded pair with OPPOSITE modalities, e.g. a
  vending permission against a street-nuisance prohibition, so normalization
  can turn a proved absence into a proved conflict.
## 2026-12-10 - Normalized guard, and the C-501 lead

- Proved: normalization_preserves_guard - the normalized predicate never
  flags rules whose normalized subjects differ.
- Lead recorded, not modelled: C-501 permits vending only at designated
  sites (text line 587) while s. 33 prohibits selling on a street except a
  curbside bicycle wagon (line 526). The permission's section number was not
  read, so no rule is asserted.
- Why stop there: citing a section I did not read would break the sourcing
  rules.
- Next target: read C-501 ss. 30-35 fully and model the vending permission
  against the s. 33 street-sale prohibition - a same-instrument opposite pair.
## 2026-12-10 - C-501: designated-site permission against bicycle-wagon street rule

- Slice: C-501 s. 37(1) (vending permitted at sites designated by Council and
  set out in Schedule B) against s. 32(3) (bicycle wagon shall not make a
  sale on any street except where parked curbside).
- Proved: c501_vending_conflict and c501_vending_slice_exact ([(0, 1)]).
- Reading: both are modelled as "street vending". s. 32(3) is specific to
  bicycle wagons, s. 37(1) general; that difference is not encoded.
- Not established: whether a designated site can be used by a bicycle wagon
  not parked curbside, which rule prevails, or any court outcome.
- Next target: read Schedule B and the s. 37(2) site criteria to see whether
  designated sites are ever on streets, which would make the overlap concrete.
## 2026-12-10 - C-501 conflict under normalization

- Proved: c501_normalized_conflict - the normalized predicate agrees with
  the exact one on the C-501 vending pair, because both subjects are already
  "street vending". Normalization adds nothing here; it matters only for
  differently worded pairs.
- Schedule B: referenced at lines 355, 588, 610, 717, 782 and 819 of the
  extracted text. Whether designated sites are on streets needs the schedule
  itself, which was not read in this run.
- Next target: read Schedule B and s. 37(2), then decide whether the
  bicycle-wagon overlap is concrete.
## 2026-12-10 - Vending season against the winter ban

- Slice: C-501 s. 40(5)(a) (vend only May through October) against the Winter
  Parking Order s. 2 (December 15 to April 15).
- Proved: vending_and_winter_months_disjoint - no month is both a vending
  month and a winter-ban month.
- At month granularity the two regimes never co-occur; the boundary days
  (April 15/16, December 15/16) do not change that because vending is not
  allowed in April or December anyway.
- Not established: anything about a specific site or day; this is a calendar
  separation, not a conflict.
- Next target: find Schedule B's actual content. It was not in the region
  read; the extracted text references it at six places. If the schedule is
  absent from the text layer, it must be obtained another way or the
  bicycle-wagon overlap stays interpretive.
## 2026-12-10 - Schedule B located: sites are street locations

- Found: Schedule B lists designated sites as street locations, e.g.
  "Crestfield Drive, North Side, 88 metres West of Hammonds Plains Road",
  plus newspaper box clusters at transit terminals. It is in the extracted
  text (the tail shows Schedule C after it).
- Consequence: the C-501 bicycle-wagon overlap (s. 37(1) permission against
  s. 32(3) street-sale prohibition) is concrete, not hypothetical, because
  designated sites are on streets. The Lean proof is c501_vending_slice_exact.
- Added: a VendingSite record with the transcribed example, and two trivial
  theorems about the recorded flag. The flag is my transcription, not
  machine-verified.
- Next target: a machine-checkable schedule parser for Schedule B, so the
  site list is data rather than a transcription.
## 2026-12-10 - Schedule B parsed into data and Lean

- Tool: tools/schedule_b.py extracts the longest consecutive numbered run
  from the C-501 text (the schedule block), writes
  data/schedule-b-sites.csv and HalifaxLaw/ScheduleB.lean.
- Proved: site_count, the exact number of extracted sites.
- The addresses are extracted data; Lean checks the count, not the wording.
- Next target: use the site list to decide at which sites the bicycle-wagon
  prohibition and the vending permission concretely coincide.
## 2026-12-10 - Schedule-aware extraction

- Change: tools/schedule_b.py now finds the Schedule B..Schedule C region first
  (tolerating garbled headings) and falls back to the longest numbered run.
- Proved: site_count for the regenerated list.
- Completeness is still not proved: the count theorem says how many entries
  were extracted, not that the schedule has no more.
- Next target: a check that no numbered address line sits outside the region,
  which would bound completeness.
## 2026-12-10 - Schedule B entries classified

- Change: each Schedule B entry is classified as address-like by a
  street-word heuristic; HalifaxLaw/ScheduleB.lean now proves site_count,
  flag_count and address_count.
- Numbers: see data/schedule-b-sites.csv (kind column).
- Not proved: completeness of the schedule region, or that the heuristic
  classifies every entry correctly. Those are the next bounds to tighten.
## 2026-12-10 - Completeness bound for Schedule B

- Added: outside_addresses counts address-like numbered lines outside the
  Schedule B..C region, and HalifaxLaw/ScheduleB.lean proves
  outside_address_count.
- If that count is zero, no address line was left out of the region; the
  remaining uncertainty is only the heuristic and the region boundaries.
- Not proved: that every entry inside the region is a real vending site.
## 2026-12-10 - Schedule B classifier tightened

- Inspected the 9 "other" entries: 4 Repealed markers, 3 numbered prose
  paragraphs ("A newspaper box shall:", ...), and 2 real sites the heuristic
  missed (Black Rock Beach parking lot, Spring Garden Rd sidewalk).
- Change: is_address now rejects Repealed markers, lines ending in ":" and
  lines containing "shall", and accepts rd/st/ave/blvd/hwy abbreviations,
  sidewalk and parking lot.
- Proved: the regenerated counts (site_count, address_count,
  outside_address_count) in HalifaxLaw/ScheduleB.lean.
- Not proved: that the heuristic is right for every entry; "Repealed" entries
  are excluded from sites but still counted in the raw entry list.
## 2026-12-10 - Day-level seasonal separation

- Slice: C-501 vending season against the winter parking ban, at day level.
- Proved: vending_and_winter_days_disjoint - vending May 1-Oct 31 (days
  121-304) and the ban Dec 15-Apr 15 (349+ or <=105) share no day.
- This strengthens the month-level result. Day numbers assume a non-leap
  year; the ban's wrap is modelled as a disjunction.
- Not established: any site-level coincidence, which needs a place
  dimension the Rule type does not have.
- Next target: add a place field to the rule model (a larger change), or
  return to an instrument pair with opposite modalities.
## 2026-12-10 - Place dimension added

- Model: PlacedRule wraps a Rule with a place; placeOverlaps treats
  "municipality" as overlapping everywhere, otherwise requires equality.
- Proved: municipality_overlaps, different_place_no_conflict,
  c501_placed_conflict (the C-501 pair on a street) and
  c501_park_vs_street_no_conflict.
- This expresses the site question the old Rule could not: the C-501 overlap
  holds at street sites, and a park permission does not conflict with a
  street prohibition.
- Not established: that the string places match the real Schedule B sites;
  each site would need its own place value.
- Next target: assign each extracted Schedule B site a place and compute the
  placed conflict list over all of them.
## 2026-12-10 - Municipality-wide rule against site places

- Proved: c501_bicycle_overlaps_street (a municipality-wide place overlaps
  a street site's place) and c501_bicycle_municipal_conflict (it still
  conflicts with the street permission).
- Consequence for the site-by-site list: a municipality-wide prohibition
  overlaps every site place, so a per-site list would only repeat the
  address count already proved (110 address-like, 7 non-sites). It would add
  no information until each site gets a distinct place value.
- Next target: assign per-site places (park, terminal, street) from the
  address text, then count the sites where the conflict concretely holds.
## 2026-12-10 - Concrete place cases

- Proved: terminal_vs_street_no_conflict (a terminal place and a street
  prohibition do not conflict by place) and municipality_overlaps_park.
- Why not a per-site list yet: a substring heuristic for places misfires on
  street names containing "Park" (South Park), so per-site places need a real
  parser, not string matching. That is recorded rather than papered over.
- Next target: parse each site's place from its structured address parts
  (street name vs parenthetical park), then count site-level conflicts.
## 2026-12-10 - Terminal place instantiation

- Proved: municipality_overlaps_terminal - a municipality-wide place overlaps
  a transit terminal place, extending the earlier park instantiation.
- Queued unit of work: a per-site place parser (street suffix wins, then a
  parenthetical park, else other) with unit tests, then a proved per-place
  site count. It needs its own tested change, not a tail-end edit.
- Why this matters: it is the last step needed to turn Schedule B's 117
  entries into a site-level conflict number.
## 2026-12-10 - Per-site places

- Change: tools/schedule_b.py now has place_of (street suffix wins, then a
  park mention, else other) and HalifaxLaw/ScheduleB.lean proves place_count,
  street_site_count and park_site_count.
- The street count is the number of Schedule B sites where the C-501
  bicycle-wagon prohibition (street) concretely meets the vending permission.
- Not proved: that the heuristic is right for every address. It is a
  documented heuristic; "South Park" style names are handled by testing the
  street suffix first.
## 2026-12-10 - Hand-check judgments as tests

- Added tools/test_schedule_b.py: the place judgments for the two real sites
  (Black Rock Beach parking lot -> park; Spring Garden Rd between South Park
  -> street, because the street suffix wins) and the prose/repealed cases are
  now unit tests, along with is_address cases.
- Proved: nothing new in Lean; this locks the heuristic's intended behaviour.
- Not established: that every one of the 108 street sites is right. The tests
  cover the known edge cases only.
- Next target: spot-check a random sample of the remaining entries by hand and
  add each surprising one as a test.
## 2026-12-10 - Hand sample of the classified entries

- Sample: every step-th entry of data/schedule-b-sites.csv (12 rows).
  All 10 sampled address rows are genuine street locations (Grafton Street,
  Barrington Street, Wyse Road, Agricola Street, Robie Street, Beaverbank
  Road, Waverley Rd, Old Sambro Road, ...), and both sampled "other" rows are
  a prose paragraph and a Repealed marker.
- Added test: the footnote asterisk on designated sites does not change the
  classification.
- Not established: the full list. The sample is 12 of 117.
- Next target: keep sampling, or move to a fresh instrument pair; the
  Schedule B layer now has a count, a completeness bound, a place split and
  pinned edge cases.
## 2026-12-10 - Street place overlap lemma

- Proved: street_place_overlaps - any place equal to "street" overlaps the
  street place.
- Attempted and dropped: a placed-conflict corollary whose structure
  projections did not reduce under simp. It was removed rather than committed
  half-proved; the exact placed conflict for the C-501 pair is already proved
  as c501_placed_conflict.
- Next target: a fresh instrument pair, or a proof of the dropped corollary
  with the definitions unfolded explicitly.
## 2026-12-10 - Municipality overlap from the right

- Proved: municipality_overlaps_right - a municipality-wide rule overlaps
  every place from either side, completing the left-side lemma.
- Not established: the dropped placed-conflict corollary, still open.
- Next target: retry that corollary with explicit unfolding of the placed
  rule, or take a fresh instrument pair.
## 2026-12-10 - Street place instance

- Proved: street_overlaps_itself, the instance of street_place_overlaps at
  "street".
- Still open: the placed-conflict corollary dropped two runs ago.
- Next target: prove that corollary with the placed rule unfolded first
  (c501BicycleOnStreet, placeOverlaps, placedConflict), or move to a fresh
  instrument pair.
## 2026-12-10 - The placed-conflict corollary, proved

- Proved: street_site_conflict - any rule at a street site conflicts with the
  street-placed bicycle prohibition whenever the underlying rules conflict.
  The previous attempt failed because the structure projections were not
  reduced; unfolding placedConflict, c501BicycleOnStreet and placeOverlaps
  first fixed it.
- This closes the corollary dropped three runs ago and connects the per-site
  place counts to the conflict predicate.
- Not established: that every Schedule B address really is a street (heuristic
  plus hand sample), or any court outcome.
- Next target: a fresh instrument pair; the C-501 place thread is complete.
## 2026-12-10 - Single-rule pair list is empty

- Proved: single_rule_pairs - conflictPairs [r] = [] for every rule, because
  the enumerator only keeps i < j. decide could not close it (no Decidable
  instance for a forall over Rule); simp over conflictPairs did.
- Structural fact about the enumerator, not a legal finding.
- Next target: a fresh instrument pair; the cached corpus is mined for
  opposite-modality pairs.
## 2026-12-10 - P-1200 permit exemption against the Winter Parking ban

- Slice: P-1200 s. 8 (any permit is an exemption from certain parking)
  against the Winter Parking Order s. 6 (no parking 1:00-6:00 a.m. on a
  declared day), with s. 7 saying the order applies notwithstanding municipal
  parking permits.
- Proved: permit_ban_conflict and permit_ban_slice_exact ([(0, 1)]).
- The conflict is real at the rule level; the order resolves it itself with
  "notwithstanding". A permit holder is not thereby proved to have been
  exempt or liable.
- Not established: whether a particular permit covers a particular street,
  which rule prevails, or any court outcome.
- Next target: the Charter's parking powers (is the order authorized to
  override permits?) - a by-law against the Charter slice.
## 2026-12-10 - Municipality-wide placed conflict, general

- Proved: placed_conflict_municipality - a municipality-wide placed rule
  conflicts with any placed rule whose underlying rules conflict.
- Context: the Charter's parking provisions were searched for the queued
  by-law-against-Charter slice; only a mall-parking policy provision was found,
  which is not a usable pair.
- Next target: another Charter power with a by-law counterpart, or commit the
  newest proved conflicts to the published report.
## 2026-12-10 - Newest conflicts added to the published report

- Updated results/conflicts-summary.json with the C-501 designated-site
  permission against the bicycle-wagon street prohibition, and the P-1200
  permit exemption against the Winter Parking overnight ban; regenerated
  site/index.html.
- Also searched M-200 for its penalty section to pair with the Charter, but
  the section number was outside the read window, so it was not asserted.
- Next target: finish the M-200 penalty citation read, or another Charter
  power with a by-law counterpart.
## 2026-12-10 - M-200 s. 40(2) against the Charter s. 358(4)

- Slice: M-200 residential-standards penalty ($150-$10,000 first tier)
  against the Charter dangerous-premises penalty ($100-$5,000).
- Proved: m200_charter_overlap (the ranges overlap) and
  m200_ceiling_double_charter (the by-law ceiling is exactly twice the
  Charter's, $10,000 against $5,000).
- The section number was read this run (s. 40(2)); the earlier run refused to
  assert it without that read.
- Not established: that the same conduct falls under both instruments.
- Next target: another Charter power with a by-law counterpart, or the
  building/fire by-law against the Charter's dangerous-premises powers.
## 2026-12-10 - A proved false positive: coarse subjects

- Proved: coarse_subject_false_positive - Charter s. 354 (maintain property)
  and s. 358(4) (dangerous-condition offence, modelled as prohibited) are
  flagged as conflicting when both get the subject "property condition",
  even though an owner can satisfy both.
- Lesson: subject assignment carries the legal judgment. Equal subjects are
  not proof of equal conduct, so every same-subject conflict needs its
  subject mapping justified.
- Next target: revisit earlier same-subject pairs with this in mind, starting
  with the ones where the subject was asserted rather than quoted.
## 2026-12-10 - Subject sensitivity on the fireworks pair

- Proved: fireworks_conflict_subject_dependent - with the festive exemption's
  subject read as "festive activities" (its own words) instead of
  "fireworks", the conflict with the fireworks prohibition disappears.
- Together with fireworks_conflict, this shows the result depends on the
  subject mapping, not only on the provisions. The mapping is a documented
  modelling choice, not a legal finding.
- Next target: the same sensitivity check for the C-501 vending pair.
## 2026-12-11 - Subject sensitivity on the C-501 pair

- Proved: c501_conflict_subject_dependent - with s. 32(3) read as
  "bicycle-wagon sales" instead of "street vending", the conflict with the
  designated-site permission disappears.
- Both real recovered conflicts (fireworks, C-501) are now shown to depend on
  the subject mapping. That is the mission's main methodological result so
  far: subject assignment, not the conflict predicate, carries the judgment.
- Next target: state a rule of evidence for subjects - e.g. a conflict counts
  as "robust" only if it survives the narrower subject reading of each rule -
  and re-classify the existing conflicts under it.
## 2026-12-11 - Robustness criterion

- Added: robustPair (a pair counts only if it conflicts under both the broad
  and the narrow subject reading) and proved:
  - fireworks_pair_not_robust (fails under the narrow reading),
  - mcia_pair_robust (Charter/MCIA modelled at section level, so both
    readings coincide).
- Consequence: the proved conflict list can now be graded. Fireworks is not
  robust; the Charter/MCIA pair is.
- Not established: that "robust" means legally correct - it only means the
  conflict survives one plausible re-reading.
- Next target: grade the C-501 pair and the winter parking pair under the
  same criterion.
## 2026-12-11 - Remaining real pairs graded

- Proved: c501_pair_not_robust and winter_pair_not_robust under the
  robustPair criterion (narrow readings of the subjects).
- Current grading: robust = Charter/MCIA only; not robust = fireworks, C-501,
  winter parking loading. The penalty-overlap pairs are separate.
- Not established: that "robust" means legally correct.
- Next target: publish the graded list and keep looking for a pair that stays
  robust across every reading.
## 2026-12-11 - Robustness characterized

- Proved: robust_implies_both - a pair graded robust conflicts under both
  readings. This is the general theorem behind the grading table.
- Grading today: robust = Charter/MCIA; not robust = fireworks, C-501,
  winter parking loading.
- Next target: publish the graded list and look for another robust pair.
## 2026-12-11 - Robustness grades published

- The proved grades were added to results/conflicts-summary.json and the site
  regenerated: Charter/MCIA robust; fireworks, C-501 and winter parking
  loading not robust under narrow subject readings.
- No new theorem: the grades rest on the proved robustPair results.
- Next target: another robust pair. Only the Charter/MCIA conflict survives a
  second reading so far.
## 2026-12-11 - Robustness fully characterized

- Proved: both_implies_robust and robust_iff_both - a pair is robust exactly
  when both readings conflict. The grading criterion is now a complete iff.
- Next target: another robust pair from a new instrument.
## 2026-12-11 - Robustness grade is symmetric

- Proved: robustPair_comm - the grade does not depend on which reading is
  called broad.
- Next target: another robust pair from a new instrument.
## 2026-12-11 - Saturation point

- State: the conflict model covers every modality pair, with proved
  characterization (conflict_iff), symmetric modality table, robustness
  criterion (robust_iff_both, robustPair_comm) and a documented false-positive
  class (coarse_subject_false_positive).
- Real graded conflicts: Charter s. 18(2) vs MCIA s. 6(1)(c) is robust;
  N-200 fireworks, C-501 vending and Winter Parking loading are not.
- Why no new theorem this run: another robust pair needs a fresh instrument
  whose conduct is quoted verbatim on both sides - a longer read than a
  tail-end run allows. Filler lemmas would not advance the mission.
- Recommendation: one dedicated long read of P-1200 or N-300 to look for a
  second robust pair, rather than many short runs.