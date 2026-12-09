# Council voting under the HRM Charter

## Source

Halifax Regional Municipality Charter, S.N.S. 2008, c. 39, consolidated to
November 17, 2026:
https://nslegislature.ca/sites/default/files/legc/statutes%20HTML/halifax%20regional%20municipality%20charter.htm

Quoted provisions:

- s. 17(1): "A majority of the maximum number of persons that may be elected
  to the Council is a quorum for every meeting of the Council."
- s. 18(1): "Unless otherwise prescribed by statute or policy, a question
  arising at a Council meeting shall be decided by a majority of votes."
- s. 18(3): a member who fails or refuses to vote "is deemed to have voted in
  the negative."
- s. 18(4): "In the event of a tie in a vote on a question, the question is
  determined in the negative."
- s. 20(1A): Council may by policy prescribe a greater majority and its size.

## Model (`HalifaxLaw/Governance.lean`)

A tally has `yes`, `no`, `absent` and `presentNotVoting`. Effective negatives
are `no + presentNotVoting` (s. 18(3)). Quorum is `maxMembers / 2 + 1`.
Simple passage is `effectiveNo < yes`.

Proved:

- with 17 possible members, quorum is 9;
- a tie fails;
- simple passage implies a majority of votes cast;
- 9 yes, 0 no, 9 present and silent fails, though it would pass if
  non-voters were ignored;
- two-thirds of members implies two-thirds of cast;
- 9-8 meets quorum and passes simply, but fails two-thirds of members;
  a 12-6 vote with 3 present non-voters passes two-thirds of cast while
  failing two-thirds of members.

## Limits

The model is arithmetic on a tally. It does not decide whether a meeting was
valid, whether a member had a conflict of interest, or how a court reads
s. 18 or any policy made under s. 20(1A). The current number of Council
members is a parameter, not a fact asserted by the model.
