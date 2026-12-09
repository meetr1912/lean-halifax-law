# Open data: Halifax traffic collisions

## Sources

- Portal: Halifax Data Mapping and Analytics Hub,
  https://data-hrm.hub.arcgis.com/
- Dataset: Traffic Collisions,
  https://www.arcgis.com/home/item.html?id=e0293fd4721e41d7be4d7386c3c59c16
- Service: https://services2.arcgis.com/11XBiaBYA9Ep0yNJ/arcgis/rest/services/Traffic_Collisions/FeatureServer/0

Captured 2026-12-08 Halifax time (2026-12-09 UTC) by
`python tools/opendata.py --fetch`:
**48,638 records**, frozen as `data/opendata/traffic-collisions.csv` with its
SHA-256 in `data/opendata/manifest.json`.

## The timestamp trap

The service stores dates as epoch milliseconds but does not say in which
clock. A constant shift preserves the shape of the day, so no purely
internal test can settle it - the peak under each candidate offset is the
same modulo the shift:

| Reading | Modal peak | Pedestrian peak | Impaired peak |
| --- | ---: | ---: | ---: |
| Encoded clock, no shift | 16:00 | 17:00 | 20:00 |
| Atlantic local time (-3/-4) | 12:00-13:00 | 13:00-14:00 | 16:00-17:00 |

The analysis reads the encoded clock. That is an inference from
plausibility, not a documented format: a 16:00 collision peak with a 17:00
pedestrian peak matches ordinary traffic patterns, whereas the shifted
reading would put them at lunchtime and put flagged impaired driving at
16:00-17:00. Every hour result below inherits this choice.

## What the 48,638 records show

Coverage: 2018-01-01 to 2026-10-31 (2026 is partial).

- **Collisions by year**: 6,085 (2018), 6,266 (2019), **4,569 (2020)**,
  5,061, 5,114, 5,343, 6,105 (2024), 5,759 (2025), 4,297 (2026 to Oct 31).
  2020 is **27.1 percent below 2019**, and the level had recovered to the
  2019 range by 2024.
- **Injury and death**: 7,853 records with an injury flag, non-fatal or fatal
  (16.15 percent). The non-fatal flag alone covers 7,739 (15.91 percent);
  114 records are fatal (0.23 percent).
- **Vulnerable road users**: 1,450 pedestrian-involved (2.98 percent), 640
  bicycle-involved (1.32 percent).
- **Flags**: 1,562 impaired driving (3.21 percent), 10,052 in darkness
  (20.67 percent).
- **Hour of day**: collisions peak at **16:00 (4,465)** and bottom at 03:00
  (269). Pedestrian collisions peak at **17:00 (126)**.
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

## Not included: winter parking zone polygons

The two overnight parking ban zone layers are published as [Zone 1](https://www.arcgis.com/home/item.html?id=236a966107a24dd3a13f1f254a5afd74) and [Zone 2](https://www.arcgis.com/home/item.html?id=ef3b5ed0b7db4517bcdbe3a1e5dd7814). Their item terms restrict use to the user's own internal business and personal purposes, so no geometry or derived area figures are committed here. See `notes/opendata-licence.md`.

## Limits

- Police-reported collisions only; unreported collisions are absent.
- Flags are categorical fields, not legal findings. "Impaired" means the
  record is flagged, not a conviction.
- There is no exposure denominator (traffic volume, population), so counts
  are not risk rates.
- 2026 is incomplete, so year comparisons must use full years.
- The wall-clock reading is inferred, as shown above.
