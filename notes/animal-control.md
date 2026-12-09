# Animal By-law A-700 length limits

## Source

By-law A-700, 21 pages:
https://www.halifax.ca/sites/default/files/documents/city-hall/legislation-by-laws/By-lawA-700.pdf

Quoted provisions:

- s. 2(h): a "leash" is a device ... "that does not exceed 3 meters in
  length."
- s. 2(s)(iii): "prohibited animal" includes "snakes exceeding 3.3 meters in
  length, and lizards exceeding 2 meters in length, with length being
  measured from the animal's snout to the tip of its tail."

## Model (`HalifaxLaw/AnimalControl.lean`)

Lengths are centimetres. "Exceeding" is strict, so exactly 3.3 m is not caught
by the length rule; exactly 3 m is still a compliant leash.

Proved:

- the three limits convert exactly (300, 330, 200 cm);
- leash boundary: 300 compliant, 301 not;
- snake boundary: 330 not prohibited, 331 prohibited;
- lizard boundary: 200 not prohibited, 201 prohibited;
- snake monotonicity: a longer snake cannot escape the rule.

## Limits

The model covers lengths only. It does not decide whether an animal is
venomous, whether the s. 2(s) grandfathering exception applies, whether a
particular device is "adequate for the purpose of restricting the animal",
or what enforcement follows.
