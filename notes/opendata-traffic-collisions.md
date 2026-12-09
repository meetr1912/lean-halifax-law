# Open data: Halifax traffic collisions

## Sources

- Portal: Halifax Data Mapping and Analytics Hub,
  https://data-hrm.hub.arcgis.com/
- Dataset: Traffic Collisions,
  https://www.arcgis.com/home/item.html?id=e0293fd4721e41d7be4d7386c3c59c16
- Service: https://services2.arcgis.com/11XBiaBYA9Ep0yNJ/arcgis/rest/services/Traffic_Collisions/FeatureServer/0

Captured 2026-12-09 by `python tools/opendata.py --fetch`:
**48,638 records**, frozen as `data/opendata/traffic-collisions.csv` with its
SHA-256 in `data/opendata/manifest.json`.

## The timestamp trap

The service stores dates as epoch milliseconds. Applying the Atlantic
offset would be wrong: it moves the peak hour with daylight saving.

| Reading | Winter peak | Summer peak |
| --- | ---: | ---: |
| Encoded clock, no shift | 16:00 | 16:00 |
| Atlantic local time | 12:00 | 13:00 |

A true UTC encoding would keep the *shifted* peak stable, not the raw one.
The epoch therefore encodes wall-clock local time, and the analysis reads
it directly. This is an inference from the data, not a documented format.

## What the 48,638 records show

Coverage: 2018-01-01 to 2026-10-31 (2026 is partial).

- **Collisions by year**: 6,085 (2018), 6,266 (2019), **4,569 (2020)**,
  5,061, 5,114, 5,343, 6,105 (2024), 5,759 (2025), 4,297 (2026 to Oct 31).
  2020 is **27.1 percent below 2019**, and the level had recovered to the
  2019 range by 2024.
- **Injury and death**: 7,853 records with a non-fatal injury flag (16.15
  percent), 114 fatal (0.23 percent).
- **Vulnerable road users**: 1,450 pedestrian-involved (2.98 percent), 640
  bicycle-involved (1.32 percent).
- **Flags**: 1,562 impaired driving (3.21 percent), 10,052 in darkness
  (20.67 percent).
- **Hour of day**: collisions peak at **16:00 (4,465)** and bottom at 04:00
  (271). Pedestrian collisions peak at **17:00 (126)**.
- **Impaired driving is a night phenomenon by share**: 21.6 percent of
  collisions at 03:00 (58 of 269), 18.2 percent at 00:00, 6.9 percent at
  20:00, 1.7 percent at 16:00, 1.2 percent at 08:00. The absolute impaired
  count peaks at 20:00 (114), when total collisions are already falling.
- **Season**: January has the most collisions (4,756) and April the fewest
  (3,220).
- **Conditions**: 72.7 percent on dry road (35,378), 15.0 percent wet
  (7,288), 3.5 percent snow (1,720), 3.1 percent ice (1,516). Weather is
  clear for 67.4 percent of records.

Charts (generated SVG): [by year](../charts/collisions-by-year.svg),
[by hour](../charts/collisions-by-hour.svg),
[by month](../charts/collisions-by-month.svg).

## Overnight winter parking zones

Same portal, two more services:

- Zone 1 (Central): https://www.arcgis.com/home/item.html?id=236a966107a24dd3a13f1f254a5afd74
- Zone 2 (Non-Central): https://www.arcgis.com/home/item.html?id=ef3b5ed0b7db4517bcdbe3a1e5dd7814

Both are in NAD83(CSRS) MTM zone 5 (metres), so the shape areas compare
directly: Zone 1 is **44,680,337.25 m²** (44.7 km²) and Zone 2 is
**1,090,467,348.61 m²** (1,090.5 km²), a ratio of **24.4**. The non-central
zone is more than 24 times the central zone, which is checked in Lean in
`HalifaxLaw/WinterParking.lean`. This is a ratio of the two zones only, not
of the Municipality's total area.

## Limits

- Police-reported collisions only; unreported collisions are absent.
- Flags are categorical fields, not legal findings. "Impaired" means the
  record is flagged, not a conviction.
- There is no exposure denominator (traffic volume, population), so counts
  are not risk rates.
- 2026 is incomplete, so year comparisons must use full years.
- The wall-clock reading is inferred, as shown above.
