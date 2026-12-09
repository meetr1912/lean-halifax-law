# H17 - Transit boardings from APC data

Status: done - `tools/opendata.py --fetch-transit --analyse-transit`
Depends on: H14
Source: https://data-hrm.hub.arcgis.com/ (Halifax Transit automated passenger counts)

## Prompt

Find and freeze the Halifax Transit Automated Passenger Count (APC) layer
through the ArcGIS REST API, as in H14.

1. Save it as CSV with a URL + SHA-256 manifest under `data/opendata/`.
2. Aggregate boardings by route, stop and hour, and chart the busiest
   corridors as SVG with `tools/opendata.py` (no chart dependency).
3. Write `results/transit-apc-summary.json` with totals and the top routes
   and stop-hours.
4. Tie one finding into Lean: for a nonempty list of per-route counts with a
   positive total, prove some route carries at least the average
   (`exists_route_ge_average`).

## Acceptance

- `python tools/opendata.py --check` passes.
- Three SVGs and the summary JSON exist.
- `notes/opendata-transit-apc.md` links the dataset and states the exposure
  limits: APC sensors miss and double-count passengers, boardings are not
  unique riders, the year may be partial, and stop ids change over time.
- `lake build` proves the average theorem; Std only, no `sorry`, no
  `native_decide`.
