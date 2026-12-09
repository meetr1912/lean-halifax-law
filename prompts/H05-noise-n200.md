# H05 - Noise By-law N-200

Status: done
Depends on: H03
Source: https://www.halifax.ca/sites/default/files/documents/city-hall/legislation-by-laws/by-lawn-200.pdf

## Prompt

Encode Schedule A's prohibited-time codes A-G as clock predicates in
minutes, for weekday, Saturday and Sunday/holiday. Read "until" and "after"
strictly. Prove the relations between the codes rather than only testing
examples: A = G, C ⊆ A, A ⊆ B, A ⊆ E, A ⊆ F, D ⊆ B. Add boundary theorems
for 7:00 a.m. and 9:30 p.m. and witnesses where two codes disagree.

## Acceptance

- `lake build` proves all of it with no `sorry`.
- `notes/noise.md` reproduces the table and states the readings.
- The module says what it does not decide (nuisance, exemptions, offences).
