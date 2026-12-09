import Std

/-!
# Council voting under the Halifax Regional Municipality Charter

Nova Scotia, Halifax Regional Municipality Charter, S.N.S. 2008, c. 39,
consolidated to November 17, 2026:
https://nslegislature.ca/sites/default/files/legc/statutes%20HTML/halifax%20regional%20municipality%20charter.htm

Encoded provisions:
* s. 17(1): quorum is a majority of the maximum number of persons that
  may be elected to the Council.
* s. 18(1): unless otherwise prescribed, a question is decided by a
  majority of votes.
* s. 18(3): a member who fails or refuses to vote is deemed to have
  voted in the negative.
* s. 18(4): a tie is determined in the negative.
* s. 20(1A): Council may by policy prescribe a greater majority.

The model is arithmetic over a tally. It does not decide whether a
particular meeting was valid, whether a member had a conflict of
interest, or how a court would read any of these sections.
-/

namespace HalifaxLaw.Governance

/-- A tally on one question. `absent` members are not present;
`presentNotVoting` members are present but do not vote. -/
structure Tally where
  yes : Nat
  no : Nat
  absent : Nat
  presentNotVoting : Nat
  deriving DecidableEq, Repr

def Tally.members (t : Tally) : Nat :=
  t.yes + t.no + t.absent + t.presentNotVoting

/-- Votes actually cast for or against. -/
def Tally.cast (t : Tally) : Nat := t.yes + t.no

/-- s. 18(3): present members who do not vote count as negative.
Absent members cast no vote and are not counted here. -/
def Tally.effectiveNo (t : Tally) : Nat := t.no + t.presentNotVoting

/-- s. 17(1): a majority of `maxMembers`, the maximum number that may be
elected. `maxMembers / 2 + 1` is the smallest strict majority. -/
def quorum (t : Tally) (maxMembers : Nat) : Prop :=
  maxMembers / 2 + 1 ≤ t.members

/-- s. 18(1), (3), (4): the yes side must exceed the negatives, with
non-voters counted negative and a tie failing. -/
def passesSimple (t : Tally) : Prop := t.effectiveNo < t.yes

/-- The same tally if non-voters were ignored instead of deemed negative. -/
def passesIgnoringNonVoters (t : Tally) : Prop := t.no < t.yes

/-- A greater majority under s. 20(1A), measured against all members. -/
def passesTwoThirdsOfMembers (t : Tally) : Prop := 3 * t.yes ≥ 2 * t.members

/-- The same threshold measured against votes cast instead. -/
def passesTwoThirdsOfCast (t : Tally) : Prop := 3 * t.yes ≥ 2 * t.cast

/-! ## Consequences -/

/-- With 17 possible members, quorum is 9. -/
theorem quorum_17 (t : Tally) : quorum t 17 ↔ 9 ≤ t.members := by
  simp [quorum]

/-- A tie fails, as s. 18(4) says. -/
theorem tie_fails (t : Tally) (h : t.effectiveNo = t.yes) : ¬ passesSimple t := by
  simp [passesSimple, h]

/-- Passing under s. 18 implies a majority of votes cast. -/
theorem passes_implies_majority_of_cast (t : Tally) :
    passesSimple t → t.no < t.yes := by
  intro h
  simp only [passesSimple, Tally.effectiveNo] at h
  omega

/-- Counting present non-voters as negative can flip a result: 9 yes,
  0 no, 9 present and silent fails, though it would pass if the
  non-voters were ignored. -/
theorem non_voters_flip_result :
    ¬ passesSimple ⟨9, 0, 0, 9⟩ ∧ passesIgnoringNonVoters ⟨9, 0, 0, 9⟩ := by
  simp [passesSimple, passesIgnoringNonVoters, Tally.effectiveNo]

/-- The members-based two-thirds test is the stronger of the two
  readings of s. 20(1A). -/
theorem twoThirds_members_implies_cast (t : Tally) :
    passesTwoThirdsOfMembers t → passesTwoThirdsOfCast t := by
  intro h
  simp only [passesTwoThirdsOfMembers, passesTwoThirdsOfCast, Tally.members,
    Tally.cast] at h ⊢
  omega

/-- 17 members, 9 yes and 8 no: quorum is met and a simple majority
  passes, but the same vote fails a two-thirds-of-members policy. -/
theorem quorum_simple_but_not_twoThirds :
    quorum ⟨9, 8, 0, 0⟩ 17 ∧ passesSimple ⟨9, 8, 0, 0⟩ ∧
      ¬ passesTwoThirdsOfMembers ⟨9, 8, 0, 0⟩ := by
  simp [quorum, passesSimple, passesTwoThirdsOfMembers, Tally.members,
    Tally.effectiveNo]

/-- A 12-6 vote with 3 present non-voters clears two-thirds of votes
  cast ... -/
theorem same_vote_twoThirds_of_cast :
    passesTwoThirdsOfCast ⟨12, 6, 0, 3⟩ := by
  simp [passesTwoThirdsOfCast, Tally.cast]

/-- ... and fails two-thirds of members, because the three non-voters
  are in the members denominator but not the cast one. A policy under
  s. 20(1A) therefore has to say which denominator it means. -/
theorem same_vote_fails_twoThirds_of_members :
    ¬ passesTwoThirdsOfMembers ⟨12, 6, 0, 3⟩ := by
  simp [passesTwoThirdsOfMembers, Tally.members]

end HalifaxLaw.Governance
