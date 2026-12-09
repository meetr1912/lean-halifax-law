# H14 - Open data findings and charts

Status: done
Depends on: H00
Portal: https://data-hrm.hub.arcgis.com/

## Prompt

Find the open-data layers that connect to this repository, freeze them, and
compute findings that are not obvious from a glance.

1. Locate the Municipality's public items through the ArcGIS REST API (the
   Hub search is JavaScript-only). Public items need no token.
2. Freeze the Traffic Collisions layer and the two overnight winter parking
   zone polygons as CSV, with a URL + SHA-256 manifest.
3. Determine how the service encodes dates before using hour-of-day. Test
   whether applying the Atlantic offset keeps the peak hour stable across
   winter and summer. It does not: the epoch encodes wall-clock time.
4. Write a summary JSON and generate SVG charts (no chart dependency).
5. Tie one finding back into Lean: compare the two zone areas in hundredths
   of a square metre.

## Acceptance

- `python tools/opendata.py --check` passes.
- `results/traffic-collisions-summary.json` and three SVGs exist.
- `notes/opendata-traffic-collisions.md` links every dataset item and states
  the timestamp inference and the limits (police-reported, no exposure
  denominator, partial final year).
- `lake build` proves the zone-area comparison.
