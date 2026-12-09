# Halifax law in Lean 4

[![Verify](https://github.com/meetr1912/lean-halifax-law/actions/workflows/check.yml/badge.svg)](https://github.com/meetr1912/lean-halifax-law/actions/workflows/check.yml) [![Report](https://img.shields.io/badge/report-meetr1912.github.io-14303b)](https://meetr1912.github.io/lean-halifax-law/)

**Read the findings with charts: https://meetr1912.github.io/lean-halifax-law/**

Halifax Regional Municipality's published by-laws and its provincial Charter, turned into data a proof checker can check - with the exact failures proved, not estimated.

This is an independent research repository. It is not an official consolidation and it is not legal advice. It adapts the method of [Lean Canadian Law](https://github.com/richardsondx/lean-canadian-law) and [lean-montreal-law](https://github.com/hristovassilev/lean-montreal-law) to the sources Halifax actually publishes.

## What we found

1. **The catalogue has 334 entries in 8 categories**: 78 Regional Municipality by-laws, 105 Administrative Orders, 95 street-closure orders, 16 old Halifax ordinances, 8 Dartmouth by-laws, 8 Halifax County by-laws, 2 Bedford by-laws, and 22 Land Use By-law plan areas. The lean catalogue snapshot is checked by Lean's kernel.
2. **By-law numbers are unique inside each category but collide across them**: 12 numbers occur twice (for example Dartmouth and the Regional Municipality both publish an `M-200`, and several Administrative Orders share numbers with old Halifax ordinances). The catalogue is a set of separate legal orders, so a number alone never identifies an instrument.
3. **Noise By-law N-200, Schedule A: codes A and G print identical prohibited times.** Power tools (A) and concrete finishing/pouring (G) are therefore subject to the same clock windows, proved in Lean. The windows form a chain: C ⊆ A = G ⊆ B, and A ⊆ E and A ⊆ F. Boundary readings are strict: 7:00 a.m. and 9:30 p.m. exactly are allowed by code A.
4. **The Winter Parking Order 2026-27 is declaration-based.** The season alone prohibits nothing; parking is banned only on a declared Special Condition Day inside December 15, 2026 - April 15, 2027 (both days inclusive, 122 days). During a declared day, s. 6 bans unattended parking **1:00-6:00 a.m.**, and s. 5 requires the declaration to be publicized **12 hours** before it takes effect - both recovered by OCR from a page with no text layer.
5. **Council voting has two defensible denominators.** Under the HRM Charter, a 9-8 vote passes a simple majority but fails a two-thirds threshold on either denominator; a 12-6 vote with three present non-voters passes two-thirds of votes cast yet fails two-thirds of members. Present members who do not vote count as negative under s. 18(3), which can flip a result.
6. **Residential standards M-200 are weakest-link rules.** A 22 °C and 20 °C pair averages 21 °C yet fails s. 16 because one occupied area is below 21 °C. The hot-water band of 43-60 °C sits 39 degrees below the s. 17(7) relief-valve threshold of 99 °C.
7. **The HRM Charter prints section 79A twice.** The main body has 453 section starts and 452 distinct numbers; the second `79A` is struck out and replaced by a bracketed `79D`. Lean proves the exact repeated list. The Charter's voting rules are modelled separately: quorum, tie-goes-negative and the two two-thirds denominators.
8. **Traffic collisions peak at 16:00, but impaired driving peaks after dark.** Across 48,638 police-reported collisions (2018 to October 2026), 16:00 is the busiest hour (4,465) and pedestrian-involved collisions peak at 17:00 (126). The impaired-driving flag is 21.6 percent of collisions at 03:00 but 1.7 percent at 16:00. Collisions in 2020 fell 27.1 percent below 2019, then recovered.
9. **Transit is concentrated and daytime.** Halifax Transit recorded 26,330,612 automated boardings across 80 routes in 2026, peaking at 15:00. The top 10 routes carry 51.15 percent of all boardings; only 4.41 percent occur at night (22:00-05:59). The source encodes after-midnight service as hours past 24 (up to 25:30).

## What is covered?

| Source | Coverage and result |
| --- | --- |
| [Halifax legislation catalogue](https://www.halifax.ca/city-hall/legislation-by-laws), frozen 2026-12-08 | **334 records** from **19 stored pages** across 9 crawl sources (the unfiltered listing, 7 category filters, and the [Land Use By-laws](https://www.halifax.ca/city-hall/legislation-by-laws/land-use-by-laws) listing). Kernel-checked: per-category number uniqueness, every record has a URL, and all category totals. |
| [Noise By-law N-200](https://www.halifax.ca/sites/default/files/documents/city-hall/legislation-by-laws/by-lawn-200.pdf) | Schedule A codes A-G encoded as clock windows. Proved: A = G, C ⊆ A, A ⊆ B, A ⊆ E, A ⊆ F, D ⊆ B, plus exact boundary and witness theorems. |
| [HRM Charter](https://nslegislature.ca/sites/default/files/legc/statutes%20HTML/halifax%20regional%20municipality%20charter.htm) | Main body: **453 section starts, 452 distinct**, `79A` printed twice (second struck out and renumbered `79D`) - kernel-checked. ss. 17(1), 18(1)-(4), 20(1A) modelled as a tally: quorum 9 of 17, tie fails, majority-of-cast, and the two two-thirds denominators diverge. |
| [Residential Occupancies M-200](https://www.halifax.ca/sites/default/files/documents/city-hall/legislation-by-laws/by-lawm-200.pdf) | ss. 16, 17(2)(b), 17(7)(a) at tenths of a degree. Proved: 21.0 °C boundary, average insufficiency, hot-water band endpoints, and the relief-valve margin. |
| [Animal By-law A-700](https://www.halifax.ca/sites/default/files/documents/city-hall/legislation-by-laws/By-lawA-700.pdf) | s. 2(h)(iii) leash limit and s. 2(s)(iii) snake/lizard length limits. Proved: exact boundaries for "does not exceed" and "exceeding", and monotonicity. |
| [Winter Parking Order 2026-27](https://www.halifax.ca/sites/default/files/documents/city-hall/legislation-by-laws/2026-dec-15-2027-apr-15-winter-parking-ban-regulations.pdf) | Date window and declaration gate. Proved: both endpoints inclusive, one day outside on either side, 122-day length, and that no declaration can prohibit parking outside the window. |
| [Open data: Traffic Collisions](https://www.arcgis.com/home/item.html?id=e0293fd4721e41d7be4d7386c3c59c16) | **48,638 records** frozen 2026-12-08 (Halifax time). Hour, year, month, injury, pedestrian, bicycle and impaired summaries in `results/traffic-collisions-summary.json`, with three SVG charts. |
| [Open data: Transit APC](https://www.arcgis.com/home/item.html?id=7ed59c91a92941adb38cc9c8bfd0af80) | **978,740 source rows** aggregated server-side into 44 half-hour buckets and 80 routes. Totals, peak hour and concentration in `results/transit-apc-summary.json`, with two SVG charts. |
| Article inventories (N-200, M-200 both editions, A-700) | 19 / 53 / 32 / 40 main-body headings. Every internal reference resolves; Lean proves the exact (empty) fault lists in `HalifaxLaw/Articles.lean`. |

## Open data

Halifax publishes its data at the [Data Mapping and Analytics Hub](https://data-hrm.hub.arcgis.com/). The collision snapshot is taken from the [Traffic Collisions](https://www.arcgis.com/home/item.html?id=e0293fd4721e41d7be4d7386c3c59c16) service. It is used under the [Open Government Licence - Halifax](https://data-hrm.hub.arcgis.com/pages/open-data-licence): *Contains information licenced under the Open Government Licence—Halifax.*

The overnight winter parking ban zone layers are **not** redistributed here: their item terms limit use to the user's own internal business and personal purposes. Their item pages are [Zone 1](https://www.arcgis.com/home/item.html?id=236a966107a24dd3a13f1f254a5afd74) and [Zone 2](https://www.arcgis.com/home/item.html?id=ef3b5ed0b7db4517bcdbe3a1e5dd7814).

[![Collisions by hour](charts/collisions-by-hour.svg)](charts/collisions-by-hour.svg)

Transit boardings come from the [Automated Passenger Counts](https://www.arcgis.com/home/item.html?id=7ed59c91a92941adb38cc9c8bfd0af80) table, aggregated server-side:

[![Transit boardings by hour](charts/transit-boardings-by-hour.svg)](charts/transit-boardings-by-hour.svg)

[Collisions by year](charts/collisions-by-year.svg) · [Collisions by hour](charts/collisions-by-hour.svg) · [Collisions by month](charts/collisions-by-month.svg) · [Transit by hour](charts/transit-boardings-by-hour.svg) · [Transit by route](charts/transit-boardings-by-route.svg) · [Collision write-up](notes/opendata-traffic-collisions.md) · [Transit write-up](notes/opendata-transit.md) · [Licence provenance](notes/opendata-licence.md)

## Reproduce the checks

Install [elan](https://github.com/leanprover/elan), then from the repository root:

```sh
lake build                              # every Lean theorem, kernel-checked
python tools/catalogue.py --check        # reparse frozen HTML, compare with the CSV
python tools/opendata.py --check         # verify the frozen open-data snapshots
python -m unittest discover -s tools -p 'test_*.py'
```

The PDF text layer is cached locally and not committed. Rebuild it with:

```sh
python -m pip install pypdf
python tools/pdfs.py --only N-200 M-200 A-700
python tools/pdfs.py --check
```

## What a proof establishes

Lean can establish that a by-law number is unique within its category, that a reference in a frozen snapshot resolves, that two printed prohibited-time tables are identical, or that a 9-8 vote fails a two-thirds threshold of members. A person still has to check the source edition, interpret the words, and decide what applies to a real case. Every rule model states its readings and its limits in the file's docstring and in `notes/`.

## Limits, stated plainly

- Only four PDFs have been extracted so far (N-200, both M-200 editions, A-700). The catalogue covers all 334 records; the article-level audit does not.
- Several pre-amalgamation instruments are likely scanned images. OCR is not part of this build yet.
- Rule models are bounded slices, not whole by-laws. They do not decide liability, enforcement discretion, exemptions, or court outcomes.
- English/French equivalence is not checked; Nova Scotia publishes the Charter in English only.
- The catalogue snapshot is a point in time. `python tools/catalogue.py --refresh` re-freezes it, and the Lean theorem must then be regenerated and re-proved.

## License and provenance

Original code is MIT (`LICENSE`). By-law and statute text belongs to its publishers and is not redistributed here; see `NOTICE.md`.
