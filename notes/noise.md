# Noise By-law N-200, Schedule A

## Source

By-law N-200, Respecting Noise, 22 pages:
https://www.halifax.ca/sites/default/files/documents/city-hall/legislation-by-laws/by-lawn-200.pdf

Schedule A assigns prohibited-time codes. The code definitions are printed
on pages 15-16. Times below are minutes since midnight.

| Code | Weekday | Saturday | Sunday / holiday |
| --- | --- | --- | --- |
| A | < 420 or > 1290 | < 480 or > 1140 | < 540 or > 1140 |
| B | same as A | same as A | all day |
| C | 23:00-07:00, every day | | |
| D | Sunday / holiday only, all day | | |
| E | < 420 or > 1200 | < 480 or > 1140 | < 540 or > 1140 |
| F | < 480 or > 1080 | all day | all day |
| G | identical to A | | |

## Readings

- "until 7:00 a.m." is read as prohibiting times strictly before 7:00, so
  7:00 exactly is allowed.
- "after 9:30 p.m." is read as prohibiting times strictly after 9:30, so
  9:30 exactly is allowed.
- Statutory holidays, Civic Holidays and Remembrance Day follow the Sunday
  column, as the text says.
- The NOTE on Standard/Daylight time is a clock convention and is not
  modelled.

## Proved in Lean (`HalifaxLaw/Noise.lean`)

- `A_eq_G`: codes A and G have identical prohibited times, so the separate
  concrete-work row adds no clock rule.
- `C_subset_A`, `A_subset_B`, `A_subset_E`, `A_subset_F`, `D_subset_B`:
  the inclusion lattice.
- Boundary and witness theorems: 7:00 and 9:30 exactly are allowed by A;
  6:59 and 9:31 are prohibited; Sunday noon is allowed by A but prohibited
  by B; weekday 9:00 p.m. is allowed by A but prohibited by E; weekday
  7:30 a.m. is allowed by A but prohibited by F.

An initial attempt stated `E ⊆ A`; `omega` produced the counterexample
20:01-21:30, and the theorem was corrected to `A ⊆ E`.

## Limits

Nothing here decides whether a sound is unreasonable, whether an activity is
exempt under s. 4 or Schedules B/C, or whether an offence was committed.
