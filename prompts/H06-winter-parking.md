# H06 - Winter Parking Order

Status: done
Depends on: H03 (manual download)

## Prompt

Model the 2026-2027 Winter Parking Order as a date predicate. The season runs
December 15, 2026 to April 15, 2027, both inclusive, and parking is
prohibited only on a declared Special Condition Day. Prove both endpoints
inside, one day outside on each side, that no declaration reaches outside
the window, that a declared day inside prohibits, and that the season alone
prohibits nothing. Count the 122 days.

## Acceptance

- `lake build` proves all of it.
- The source URL and SHA-256 are recorded.
- The note lists what is not modelled (area, notice, signage, enforcement).
