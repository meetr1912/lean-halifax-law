# Open data: Halifax Transit Automated Passenger Counts

## Sources

- Portal: https://data-hrm.hub.arcgis.com/
- Dataset: Transit Automated Passenger Counts,
  https://www.arcgis.com/home/item.html?id=7ed59c91a92941adb38cc9c8bfd0af80
- Service (a table, not a layer):
  https://services2.arcgis.com/11XBiaBYA9Ep0yNJ/arcgis/rest/services/Transit_Automated_Passenger_Counts/FeatureServer/0

The table holds **978,740 rows** for 2026 with `Route_Number`, `Route_Name`,
`Route_Direction`, `Ridership_Total`, `Route_Hour`, `Route_Hour_Description`
and `Route_Date`. Rather than download the whole table, `tools/opendata.py
--fetch-transit` runs two server-side aggregations:

- `sum(Ridership_Total)` grouped by `Route_Hour` -> 44 rows
- `sum(Ridership_Total)` grouped by `Route_Number` -> 80 rows

The small aggregates are frozen in `data/opendata/transit-apc-by-hour.csv`
and `transit-apc-by-route.csv`, with their query text and SHA-256 in
`data/opendata/manifest.json`. `--check` verifies both.

## Findings

- **26,330,612 total boardings** across **80 routes** in 2026.
- The busiest half-hour bucket is **15:00** with **1,364,547** boardings;
  the quietest is **25:30** with 57.
- **4.41 percent** of boardings fall at night (22:00-05:59), so service is
  heavily daytime.
- Boardings are concentrated: route **1** alone has 2,302,084, and the
  **top 10 routes carry 51.15 percent** of all boardings.

## Encoding quirk

`Route_Hour` is a half-hour double that does **not** wrap at midnight: the
44 buckets run from 4.0 to 25.5, meaning 04:00 to 01:30 the following day.
`clock_label` keeps the published bucket ("25:30") instead of silently
wrapping it. This is the same class of trap as the collision timestamps:
the data's clock convention has to be read before it is used.

## Charts

- [Boardings by hour](../charts/transit-boardings-by-hour.svg)
- [Busiest routes](../charts/transit-boardings-by-route.svg)

## Reproduce

```sh
python tools/opendata.py --fetch-transit
python tools/opendata.py --check
python tools/opendata.py --analyse-transit
```

## Limits

- The aggregate loses the date dimension: there is no per-day or seasonal split.
- Automated passenger counts are sensor estimates, not fare validations.
- Boardings are not unique riders, and no route-length or service-hour
  denominator is applied, so the route ranking is raw volume, not crowding.
- Route numbers are strings ("1", "21").
