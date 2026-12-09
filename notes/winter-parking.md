# Winter Parking Order 2026-2027

## Source

Halifax Regional Municipality Winter Parking Order, 3 pages, made under the
Traffic Safety Act and NS Reg. 225/26:
https://www.halifax.ca/sites/default/files/documents/city-hall/legislation-by-laws/2026-dec-15-2027-apr-15-winter-parking-ban-regulations.pdf

SHA-256 of the copy read:
`1743143f485de4594dde3c296c11ba58c5844dfa5b39611633c456851df0af0b`

Quoted provisions:

- s. 2: "in effect during the period commencing on December 15, 2026, and
  terminating on April 15, 2027, inclusive of both days."
- s. 3: "This Winter Parking Order only prohibits parking of vehicles during
  a Special Condition Day."
- s. 4: the Traffic Authority may declare a Special Condition Day for the
  whole Municipality, the Schedule A area, or any other area.

## Model (`HalifaxLaw/WinterParking.lean`)

A date is a year/month/day. The window is a pattern match on the date; parking
is prohibited exactly when a declaration is in force and the date is inside
the window.

Proved:

- December 15, 2026 and April 15, 2027 are inside;
- December 14, 2026 and April 16, 2027 are outside;
- no declaration can prohibit parking outside the window;
- a declared day inside the window does prohibit;
- the season alone prohibits nothing (`parkingProhibited d false` is false);
- the window is 122 days: 17 + 31 + 28 + 31 + 15, February 2027 having 28
  days because 2027 is not a leap year.

## Pages 2-3, recovered by OCR

Page 2 has no text layer. Tesseract 5.4.0 on a 300 dpi render recovered the
operative provisions, which are now in the model:

- s. 5: a Special Condition Day must be declared and publicized at least
  **12 hours** before the prohibition takes effect.
- s. 6: during a Special Condition Day, no unattended vehicle may park on a
  highway **between 1:00 a.m. and 6:00 a.m.** in the declared area.
- s. 8: exceptions (emergency workers, commercial loading up to 30 minutes).
- s. 9: contravening the order is an offence.
- Page 3 is Schedule A, a map labelled "Winter Parking Ban - Halifax
  Peninsula, Downtown Dartmouth and Surrounding Area".

`HalifaxLaw/WinterParking.lean` now also encodes `inOvernightBan`
(1:00 inclusive to 6:00 exclusive) with boundary theorems, and
`noticeSatisfied` (12 hours) with `notice_means_twelve_hours` and two
worked declarations.

## Limits

The order is declaration-based. The model does not cover which area is
declared, how a declaration is publicized, signage, enforcement, or
exemptions. Day-of-month validity is assumed, not proved. The 122-day count
takes month lengths as calendar facts.
