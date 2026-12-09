# Numeric claims check

Checked 2026-12-08 against the repository as it stood then. Some counts below
have since changed: the catalogue grew from 312 to 334 entries when the Land
Use By-laws listing was added (H12). This file is kept as the audit record of
that date; later corrections are in the commit history.

Independent recomputation of the numeric claims in `README.md`, `notes/*.md` and the
module docstrings of `HalifaxLaw/*.lean` against the frozen data. Python 3.14
(`$HOME\AppData\Local\Python\bin\python.exe`) was used to recount `data/catalogue.csv`,
`data/charter-sections.csv`, `data/opendata/traffic-collisions.csv`, the article and
reference CSVs, the zone areas and the winter-parking PDF. Lean-only claims were checked by
reading the named theorem's statement, not by rebuilding.

No existing file was modified. Note: `data/opendata/winter-parking-zone1.csv` and
`winter-parking-zone2.csv` were present when this audit started but were removed (with their
manifest entries) by another process while it ran; their area values were read before removal.
`data/raw/charter.html` is CRLF, so its section offsets are offsets into the raw text.

| # | Claim | Where stated | Recomputed value | Verdict | Evidence |
|---:|---|---|---|---|---|
| 1 | 312 instruments / records | README:11, 25; notes/catalogue.md:19; Snapshot.lean:333 | 312 records | match | 312 data rows in `data/catalogue.csv`; `expected.rows := 312` |
| 2 | 7 categories | README:11 | 7 distinct category strings | match | HRM, Administrative Orders, Street Closures, Halifax ordinances, Dartmouth, Halifax County, Bedford |
| 3 | 78 / 105 / 95 / 16 / 8 / 8 / 2 | README:11; notes/catalogue.md:25-34; Snapshot.lean:334-340 | 78 / 105 / 95 / 16 / 8 / 8 / 2 | match | Counter over the CSV; sums to 312 |
| 4 | 12 numbers occur twice | README:12; notes/catalogue.md:50 | 12 numbers, each exactly twice, each in two categories | match | 10, 17, 29, 48, 51, 54, 55, L-100, M-200, M-300, S-400, T-700; none occurs more than twice |
| 5 | 18 stored pages | README:25 | 18 catalogue HTML pages | match | `data/raw/catalogue-*.html` = 18; `source-manifest.json` has 18 entries |
| 6 | 8 category views (124, 121, 122, 123, 120, 901, 911) | README:25; notes/catalogue.md:14-16 | 8 crawl sources = unfiltered listing + 7 category filters | mismatch (minor) | `CATEGORIES` has 8 entries including "All legislation"; the parenthetical lists only the 7 filters |
| 7 | Catalogue frozen 2026-12-08; collisions captured 2026-12-09 | README:25, 31; notes/catalogue.md:8; notes/opendata-traffic-collisions.md:11 | Both manifests: 2026-12-09T00:26:55Z and 2026-12-09T01:08:36Z = both 2026-12-08 in Halifax; file mtimes 2026-12-08 | mismatch (convention) | The two snapshots are 42 minutes apart yet dated one day apart in the prose; only the catalogue date matches local time |
| 8 | 453 section starts | README:17, 27; notes/charter.md:26; Charter.lean:81 | 453 rows | match | `data/charter-sections.csv`; theorem `section_count` |
| 9 | 452 distinct numbers | README:17, 27; notes/charter.md:27; Charter.lean:83 | 452 | match | `len(set(numbers))`; theorem `distinct_sections` |
| 10 | `79A` is the only repeated number | README:17; notes/charter.md:28; Charter.lean:85 | `79A` occurs twice, nothing else repeats | match | Counter on the CSV; theorem `repeated_sections` |
| 11 | Second `79A` at offset 129,535; first at 126,367 | notes/charter.md:30, 35 | CSV records 129,533 and 126,365 | mismatch | Off by +2; the raw match starts at `<b>` (126,365 / 129,533) |
| 12 | Parser records the second `79A` and the `79D` | notes/charter.md:31-34 | Orders 100 (`79A`) and 101 (`79D`) present | match | Quote differs slightly: HTML has `<s><b>79A</b></s>[<b>79D</b>]` followed by a tab |
| 13 | Charter consolidated to November 17, 2026 | notes/charter.md:6; notes/governance.md:5 | No such date in the frozen HTML; latest header amendment note is October 16, 2026 | unverifiable | Not contradicted, but not present in `data/raw/charter.html` |
| 14 | Charter file takes about three minutes to check | notes/charter.md:45 | Not measured | unverifiable | No build was run |
| 15 | Quorum is 9 of 17 | README:15, 27; notes/governance.md:29; Governance.lean:67 | 17 / 2 + 1 = 9 | match | Theorem `quorum_17` |
| 16 | A tie fails | notes/governance.md:30; Governance.lean:71 | effectiveNo = yes implies not passesSimple | match | Theorem `tie_fails` |
| 17 | 9-8 passes a simple majority | README:15; notes/governance.md:35 | 8 < 9 | match | Theorem `quorum_simple_but_not_twoThirds` |
| 18 | 9-8 fails two-thirds of members | README:15; notes/governance.md:35 | 3x9 = 27 < 2x17 = 34 | match | Same theorem |
| 19 | 9-8 passes two-thirds of votes cast | README:15; notes/governance.md:35-36 | 27 < 34: it fails | mismatch | The 12-6 vote with 3 non-voters is the example that passes cast (36 >= 36) |
| 20 | 12-6 with 3 non-voters passes cast, fails members | notes/governance.md:36-37 | 36 >= 36 passes cast; 36 < 42 fails members | match | `same_vote_twoThirds_of_cast`, `same_vote_fails_twoThirds_of_members` |
| 21 | 9 yes, 0 no, 9 silent fails but passes if non-voters ignored | notes/governance.md:32-33 | Fails (9 < 9 false); passes (0 < 9) | match | Theorem `non_voters_flip_result` |
| 22 | Simple passage implies a majority of votes cast | notes/governance.md:31 | no <= effectiveNo < yes implies no < yes | match | Theorem `passes_implies_majority_of_cast` |
| 23 | Noise code table A-G | notes/noise.md:11-19; Noise.lean:41-76 | Matches the by-law text on pp. 15-16 | match | 420/1290, 480/1140, 540/1140, C 1380-420, E 1200, F 1080 |
| 24 | A = G | README:13, 26; notes/noise.md:34; Noise.lean:86 | Holds for every day kind and minute | match | Brute force 3 x 1440; theorem `A_eq_G` |
| 25 | C subset A, A subset B, A subset E, A subset F, D subset B | README:13, 26; notes/noise.md:36-37 | All five hold | match | Brute force; theorems `C_subset_A`, `A_subset_B`, `A_subset_E`, `A_subset_F`, `D_subset_B` |
| 26 | 7:00 and 9:30 allowed by A; 6:59 and 9:31 prohibited | README:13; notes/noise.md:23-26, 38-40 | A(420)=false, A(419)=true, A(1290)=false, A(1291)=true | match | Theorems `A_allows_0700`, `A_prohibits_0659`, `A_allows_2130`, `A_prohibits_2131` |
| 27 | Sunday noon A-allowed/B-prohibited; 21:00 A-allowed/E-prohibited; 7:30 A-allowed/F-prohibited | notes/noise.md:39-41 | All six verified | match | Witness theorems in `Noise.lean` |
| 28 | E subset A counterexample 20:01-21:30 | notes/noise.md:43-44 | E-and-not-A exactly at minutes 1201-1290 | match | i.e. 20:01 through 21:30 |
| 29 | Code definitions on PDF pages 15-16 | notes/noise.md:8-9; Noise.lean:11 | Codes A-G appear on pp. 15-16 of 22 | match | pypdf extraction of `by-lawn-200.pdf` |
| 30 | M-200 is 20 pages; Dartmouth M-200 is 5 | notes/residential-occupancy.md:5, 8 | 20 and 5 | match | `data/pdf-manifest.csv` |
| 31 | 21.0 C passes, 20.9 C fails | notes/residential-occupancy.md:29; ResidentialOccupancy.lean:49 | 210 <= 210; not 210 <= 209 | match | `heating_boundary` |
| 32 | 22 C and 20 C average 21 C but fail | README:16; notes/residential-occupancy.md:31 | (220+200)/2 = 210; 200 < 210 | match | `average_is_insufficient` |
| 33 | 43 and 60 pass; 42.9 and 60.1 fail | notes/residential-occupancy.md:33; ResidentialOccupancy.lean:68 | Verified | match | `hot_water_boundaries` |
| 34 | 43-60 band is 39 degrees below 99 | README:16; notes/residential-occupancy.md:34-35; ResidentialOccupancy.lean:75 | 990 - 600 = 390 tenths = 39.0 | match | `hot_water_safe_below_relief` |
| 35 | A-700 is 21 pages | notes/animal-control.md:5 | 21 | match | `data/pdf-manifest.csv` |
| 36 | 3 m / 3.3 m / 2 m = 300 / 330 / 200 cm | notes/animal-control.md:18-26; AnimalControl.lean:41 | 300 / 330 / 200 | match | `limits_are_metres` |
| 37 | Boundaries 300/301, 330/331, 200/201; monotone | notes/animal-control.md:24-27 | Verified | match | `leash_boundary`, `snake_boundary`, `lizard_boundary`, `snake_monotone` |
| 38 | Winter order is 3 pages | notes/winter-parking.md:5 | 3 | match | pypdf on `winter-parking-order.pdf` |
| 39 | Winter order SHA-256 `1743143f...0af0b` | notes/winter-parking.md:9-10 | `1743143f485de4594dde3c296c11ba58c5844dfa5b39611633c456851df0af0b` | match | Computed over the local PDF |
| 40 | Window is 122 days = 17+31+28+31+15 | README:14; notes/winter-parking.md:34; WinterParking.lean:50-55 | 122; sum 122; 2027 not leap | match | Date difference + 1; `window_length`, `not_leap_2027` |
| 41 | Both endpoints inside, one day either side outside, no declaration outside, season alone prohibits nothing | README:14; notes/winter-parking.md:29-35 | Theorem statements say exactly this | match | `first_day`, `last_day`, `day_before`, `day_after`, `outside_never_prohibited`, `season_alone_prohibits_nothing` |
| 42 | Main-body headings 19 / 53 / 32 / 40 | README:33; notes/articles.md:25-30; Articles.lean:15-18 | 19 / 53 / 32 / 40 rows | match | N-200, M-200 HRM, M-200 Dartmouth, A-700 |
| 43 | References 10 / 2 / 0 / 16, internal 10 / 1 / 0 / 13 | notes/articles.md:25-30 | 10/2/0/16 total, 10/1/0/13 internal | match | Counted from `data/references/*.csv` |
| 44 | Every internal reference resolves; all fault lists empty | README:33; notes/articles.md:32, 38 | Faults = [] for all four | match | `faults_exact` in `Articles.lean` |
| 45 | `no_duplicate_headings` (N-200) | Articles.lean:114 | 19 heading rows, 15 distinct | mismatch (name only) | 6, 7, 2 and 3 repeat; the theorem proves `eraseDups.length = 15`, so its name overclaims uniqueness |
| 46 | 48,638 records | README:18, 31; notes/opendata-traffic-collisions.md:12 | 48,638 rows | match | Manifest hash and byte count also match |
| 47 | Coverage 2018-01-01 to 2026-10-31, 2026 partial | notes/opendata-traffic-collisions.md:31, 80 | First 2018-01-01 00:01, last 2026-10-31 23:17; 2026 has 4,297 | match | 39 rows have no datetime and are outside the year/month/hour buckets |
| 48 | Year counts 6,085 / 6,266 / 4,569 / 5,061 / 5,114 / 5,343 / 6,105 / 5,759 / 4,297 | notes/opendata-traffic-collisions.md:33-34 | Same nine values | match | 2018-2026; sums to 48,599 because of the 39 undated rows |
| 49 | 2020 is 27.1 percent below 2019 | README:18; notes/opendata-traffic-collisions.md:35 | 27.08 percent | match | (6266 - 4569) / 6266 |
| 50 | Level recovered to the 2019 range by 2024 | notes/opendata-traffic-collisions.md:36 | 6,105 in 2024 vs 6,266 in 2019 (97.4 percent) | match (interpretive) | The number is right; "range" is a loose description |
| 51 | 7,853 records with a non-fatal injury flag (16.15 percent) | notes/opendata-traffic-collisions.md:37-38 | Non-fatal alone: 7,739 (15.91 percent). 7,853 is non-fatal OR fatal | mismatch | The 16.15 percent share belongs to the union, not the non-fatal flag |
| 52 | 114 fatal (0.23 percent) | notes/opendata-traffic-collisions.md:38 | 114 (0.234 percent) | match | FATAL_INJURY flag |
| 53 | Pedestrian 1,450 (2.98 percent), bicycle 640 (1.32 percent) | notes/opendata-traffic-collisions.md:39-40 | 1,450 (2.981), 640 (1.316) | match | PEDESTRIAN/BICYCLE flags |
| 54 | Impaired 1,562 (3.21 percent), darkness 10,052 (20.67 percent) | notes/opendata-traffic-collisions.md:41-42 | 1,562 (3.212), 10,052 (20.667) | match | IMPAIRED flag; LIGHT_CONDITION starts with "Dark" |
| 55 | Busiest hour 16:00 (4,465) | README:18; notes/opendata-traffic-collisions.md:43 | 16:00 = 4,465 | match | Hour counts from encoded wall clock |
| 56 | Quietest hour 04:00 (271) | notes/opendata-traffic-collisions.md:43-44 | 03:00 = 269 is the minimum; 04:00 = 271 | mismatch | 269 < 271 |
| 57 | Pedestrian collisions peak 17:00 (126) | README:18; notes/opendata-traffic-collisions.md:44 | 17:00 = 126 | match | Pedestrian flag by hour |
| 58 | Impaired shares: 21.6 at 03:00 (58/269), 18.2 at 00:00, 6.9 at 20:00, 1.7 at 16:00, 1.2 at 08:00 | README:18; notes/opendata-traffic-collisions.md:45-47 | 21.56, 18.20, 6.86, 1.68, 1.16 percent | match | 58/269, 95/522, 114/1663, 75/4465, 35/3031 |
| 59 | Absolute impaired count peaks at 20:00 (114) | notes/opendata-traffic-collisions.md:48 | 20:00 = 114; next 22:00 = 109 | match | Impaired counts by hour |
| 60 | January most (4,756), April fewest (3,220) | notes/opendata-traffic-collisions.md:49-50 | max 4,756 (Jan), min 3,220 (Apr) | match | Month counts |
| 61 | Road: dry 72.7 (35,378), wet 15.0 (7,288), snow 3.5 (1,720), ice 3.1 (1,516) | notes/opendata-traffic-collisions.md:51-52 | 72.74, 14.98, 3.54, 3.12 percent | match | Exact counts match |
| 62 | Weather clear 67.4 percent | notes/opendata-traffic-collisions.md:53 | 32,792 / 48,638 = 67.42 | match | WEATHER_CONDITION = Clear |
| 63 | Timestamp table: winter peak 16:00 raw and 12:00 Atlantic; summer 16:00 and 13:00 | notes/opendata-traffic-collisions.md:20-23 | Winter 16:00 / 12:00 for astronomical winter (Dec 21-Mar 20) or Dec-Apr; 17:00 / 13:00 for Dec-Feb; summer 16:00 / 13:00 | unverifiable (season undefined) | The note does not say which months are "winter". The conclusion flips with the choice: under Dec-Feb the shifted peak is stable at 13:00 in both seasons, which by the note's own test would indicate a true UTC encoding |
| 64 | Zone 1 is 44,680,337.25 m2 (44.7 km2) | README:19; notes/opendata-traffic-collisions.md:67; WinterParking.lean:94 | 44.680 km2 | match | Value read from the CSV before it was removed; rounds to 44.7 |
| 65 | Zone 2 is 1,090,467,348.61 m2 (1,090.5 km2) | README:19; notes/opendata-traffic-collisions.md:68; WinterParking.lean:95 | 1,090.467 km2 | match | 1,090,467,348.609375 rounds to 1,090,467,348.61 |
| 66 | Ratio is 24.4 | README:19; notes/opendata-traffic-collisions.md:68 | 24.406 | match | 1,090,467,348.609375 / 44,680,337.25 |
| 67 | Lean proves more than 24 times | README:19; notes/opendata-traffic-collisions.md:69 | 24 x 44,680,337.25 = 1,072,328,094 < 1,090,467,348.6 | match | Theorem `zone2_more_than_24_times_zone1` exists with this statement |
| 68 | Both polygons use MTM zone 5 | README:32; notes/opendata-traffic-collisions.md:66-67; WinterParking.lean:91-92 | No CRS or geometry in the frozen CSVs | unverifiable | Only `Shape__Area` was stored |
| 69 | Three SVG charts | README:31 | 3 | match | `charts/collisions-by-{hour,year,month}.svg` |
| 70 | Only four PDFs have been extracted | README:68 | 4 entries | match (scope) | `data/pdf-manifest.csv` has N-200, both M-200 editions and A-700; a fifth winter-order text also exists locally |

## Could not check

- Charter "consolidated to November 17, 2026": the frozen HTML does not contain that date (its newest amendment note is October 16, 2026). Not contradicted, just absent.
- "About three minutes to check on first build": no build was run.
- MTM zone 5 for the parking-zone polygons: the frozen data holds only areas, no projection or geometry.

## Mismatches and overclaims, ranked

1. **Injury figure** (notes/opendata-traffic-collisions.md:37-38): 7,853 is non-fatal *or* fatal. Non-fatal alone is 7,739 (15.91 percent); 114 are fatal (0.23 percent). The 16.15 percent share belongs to the union.
2. **9-8 and two-thirds of votes cast** (README:15; notes/governance.md:35-36): 9 yes out of 17 cast is 52.9 percent and fails two-thirds of cast (27 < 34). The 12-6 vote with 3 non-voters is the one that passes cast while failing members.
3. **Quietest hour** (notes/opendata-traffic-collisions.md:43-44): 03:00 has 269 collisions, 04:00 has 271, so the bottom is 03:00, not 04:00.
4. **Timestamp table, under-specified** (notes/opendata-traffic-collisions.md:20-23): the note never defines "winter" or "summer". The winter row reproduces for astronomical winter or Dec-Apr (16:00 raw, 12:00 shifted) but not for Dec-Feb (17:00, 13:00). The conclusion flips with the choice: under Dec-Feb the shifted peak is stable at 13:00 in both seasons, which by the note's own test would indicate a true UTC encoding. The conclusion is stated more strongly than the test supports.
5. **Snapshot dates** (README:25, 31; notes/catalogue.md:8; notes/opendata-traffic-collisions.md:11): the two fetches are 42 minutes apart, both on 2026-12-08 in Halifax, but the prose dates them 2026-12-08 and 2026-12-09 (one local date, one UTC date).
6. **Charter offsets** (notes/charter.md:30, 35): the CSV records 126,365 and 129,533, not 126,367 and 129,535 (off by two). The quoted HTML also omits the `<s>` tag and shows a space where the source has a tab.
7. **"Eight category views"** (README:25; notes/catalogue.md:14-16): there are eight crawl sources, but they are the unfiltered listing plus seven category filters; the note lists only the seven filters and calls all eight "category views".
8. **`no_duplicate_headings`** (HalifaxLaw/Articles.lean:114): N-200 has 19 heading rows but 15 distinct (6, 7, 2 and 3 repeat). The theorem's statement is true, but its name overclaims that headings are unique.
