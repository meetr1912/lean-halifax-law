# Residential occupancy standards, M-200

## Source

By-law M-200, Standards for Residential Occupancies, 20 pages:
https://www.halifax.ca/sites/default/files/documents/city-hall/legislation-by-laws/by-lawm-200.pdf

(There is a separate, 5-page Dartmouth M-200. This note uses the Regional
Municipality's.)

Quoted provisions:

- s. 16: "Every building shall be equipped with suitable heating facilities
  for maintaining an indoor ambient temperature of 21 degrees Celsius, which
  shall be obtainable throughout all occupied areas."
- s. 17(2)(b): hot water "capable of being supplied at a temperature of not
  less than 43 degrees Celsius and a temperature of not more than 60 degrees
  Celsius."
- s. 17(7)(a): a temperature relief valve designed to keep water "from
  exceeding 99 degrees Celsius."

## Model (`HalifaxLaw/ResidentialOccupancy.lean`)

Temperatures are tenths of a degree Celsius as `Int`, so boundaries are
exact: 210 = 21.0 °C, 430 = 43 °C, 600 = 60 °C, 990 = 99 °C.

Proved:

- `heating_boundary`: 21.0 °C passes, 20.9 °C fails.
- `two_areas`: two occupied areas pass exactly when each passes.
- `average_is_insufficient`: 22 °C and 20 °C average 21 °C, but s. 16 fails
  because one area is below target.
- `hot_water_boundaries`: 43 and 60 pass; 42.9 and 60.1 fail.
- `hot_water_safe_below_relief`: any water inside the 43-60 band is below
  the 99 °C relief-valve threshold, with 39 degrees of margin.

## Limits

The model encodes numerical predicates only. It does not decide what counts
as an occupied area, whether a facility is "suitable", what an inspector may
order, or what remedies follow. The 21 °C target is not checked against
outdoor temperature; the by-law states no such cutoff in s. 16.
