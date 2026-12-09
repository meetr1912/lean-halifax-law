# H09 - Council voting under the HRM Charter

Status: done
Depends on: H00
Source: https://nslegislature.ca/sites/default/files/legc/statutes%20HTML/halifax%20regional%20municipality%20charter.htm

## Prompt

Model a Council tally (yes, no, absent, present but not voting) and encode
ss. 17(1), 18(1), 18(3), 18(4) and 20(1A). Prove: quorum with 17 possible
members is 9; a tie fails; simple passage implies a majority of votes cast;
non-voters can flip a result; two-thirds of members implies two-thirds of
cast; and a tally that passes one two-thirds reading while failing the other.

## Acceptance

- `lake build` proves all of it.
- The module does not assert the current number of Council members as fact.
- The note explains that validity, conflicts of interest and court readings
  are outside the model.
