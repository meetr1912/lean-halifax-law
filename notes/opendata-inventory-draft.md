# Open data inventory (draft)

Status: draft shortlist for choosing the next dataset to model or chart. No
data snapshot was added and `data/opendata/manifest.json` is untouched.

## Method

- Portal: Halifax Data Mapping and Analytics Hub,
  https://data-hrm.hub.arcgis.com/
- Public items of the HRM org id `11XBiaBYA9Ep0yNJ`, searched through
  `https://www.arcgis.com/sharing/rest/search?q=orgid:11XBiaBYA9Ep0yNJ`
  (1,529 items).
- For every dataset the FeatureServer root (`?f=json`) was read first and the
  layer ids it lists were used. **A layer id is not assumed to be 0**: for
  example the winter parking zones are layers 22 and 23 of their services,
  and `PPL&C Permits Geolocated` has spatial layers 0-5 plus table 6.
- Fields come from the layer metadata; row counts come from
  `query?where=1=1&returnCountOnly=true`.
- Counts and date ranges were read on **2026-12-08**. These are live services
  that update daily, so row counts and date ranges will have moved by the
  time this is read. Nothing below is a frozen snapshot.

## The six requested layers

| Dataset (requested) | Layer id and name | Rows | Time coverage suggested by fields |
| --- | --- | ---: | --- |
| Transit Automated Passenger Counts | 0 - Transit Automated Passenger Counts (table) | 978,740 | `Route_Date` 2026-01-01 .. 2026-12-07 |
| Crime | 0 - Crime | 79 | `evt_date` 2026-12-01 .. 2026-12-07 |
| HRFE Incident Initial Response | 0 - HRFE Incident Initial Response (table) | 114,150 | `INCIDENT_DATETIME` 2019-01-01 .. 2026-12-08 |
| PPL&C Permits Geolocated | 0-5 (six permit layers) + 6 - PPL&C Permits Info (table) | 58,652 spatial, 23,654 table | submission/issuance dates 2020-12-15 .. 2026-12-07 |
| Residential Rental Registry | 0 - Residential Rental Registry | 12,459 | `DATE_REGISTRATION_ISSUED` 2023-07-17 .. 2026-10-29 |
| Traffic Calming Infrastructure | 0 - Traffic Calming Infrastructure | 1,589 | `INSTYR` 2017 .. 2026 |

### Transit Automated Passenger Counts

- Item: https://www.arcgis.com/home/item.html?id=7ed59c91a92941adb38cc9c8bfd0af80
- Service: https://services2.arcgis.com/11XBiaBYA9Ep0yNJ/arcgis/rest/services/Transit_Automated_Passenger_Counts/FeatureServer
- Layer 0, "Transit Automated Passenger Counts", table (no geometry),
  **978,740 rows**. Half-hourly summarized boardings by bus route.
- Fields: `OBJECTID`, `Route_Number`, `Route_Name`, `Route_Direction`,
  `Ridership_Total`, `Route_Hour`, `Route_Hour_Description`, `Route_Date`.
- Time coverage: `Route_Date` runs 2026-01-01 to 2026-12-07, i.e. the
  current year only. Older years are offered as a separate "Archived"
  download item (`3fa41a3bdfb544ba826e61b8a53c5950`), not in this service.

### Crime

- Item: https://www.arcgis.com/home/item.html?id=f6921c5b12e64d17b5cd173cafb23677
- Service: https://services2.arcgis.com/11XBiaBYA9Ep0yNJ/arcgis/rest/services/Crime/FeatureServer
- Layer 0, "Crime", point, **79 rows**.
- Fields: `ObjectID`, `evt_rt`, `evt_rin`, `evt_date`, `location`, `rucr`,
  `rucr_ext_d`.
- Time coverage: `evt_date` 2026-12-01 to 2026-12-07. The item description
  says "crimes ... within the last 7 days": this is a rolling 7-day
  snapshot, not a history. Locations are deliberately generalized to the
  midpoint of the nearest street segment.

### HRFE Incident Initial Response

- Item: https://www.arcgis.com/home/item.html?id=60335557a750440db720c2b791a4b2a4
- Service: https://services2.arcgis.com/11XBiaBYA9Ep0yNJ/arcgis/rest/services/HRFE_Incident_Initial_Response/FeatureServer
- Layer 0, "HRFE Incident Initial Response", table, **114,150 rows**.
- Fields: `OBJECT_ID`, `INCIDENT_NUMBER`, `INCIDENT_DATETIME`,
  `INCIDENT_LOCATION`, `INITIAL_INCIDENT_TYPE`, `FINAL_INCIDENT_TYPE`,
  `INITIAL_RESPONSE`.
- Time coverage: `INCIDENT_DATETIME` 2019-01-01 to 2026-12-08. Location is
  generalized to street or intersection for privacy.

### PPL&C Permits Geolocated

- Item: https://www.arcgis.com/home/item.html?id=6ac34a5bc6554d25b137ef432d506f08
- Service: https://services2.arcgis.com/11XBiaBYA9Ep0yNJ/arcgis/rest/services/PPLC_Permits_Geolocated/FeatureServer
- Layers and counts:

  | Id | Name | Rows |
  | ---: | --- | ---: |
  | 0 | PPL&C Building Permits Geolocated | 17,070 |
  | 1 | PPL&C Construction Permits Geolocated | 14,089 |
  | 2 | PPL&C Engineering Permits Geolocated | 9,181 |
  | 3 | PPL&C Halifax Water Permits Geolocated | 6,241 |
  | 4 | PPL&C Land Use Approvals Permits Geolocated | 4,164 |
  | 5 | PPL&C Issued Public Works ROW Permits Geolocated | 7,907 |
  | 6 | PPL&C Permits Info (table) | 23,654 |

- Fields, layer 0 (the other permit layers are similar):
  `OBJECTID`, `PERMIT_NUMBER`, `DATE_OF_SUBMISSION`,
  `DATE_OF_PERMIT_ISSUANCE`, `COMPLETED_DATE`, `EXPIRATION_DATE`,
  `PERMIT_NAME`, `WORK_TYPE`, `PRIMARY_WORK_SCOPE`, `PERMIT_STATUS`,
  `CIVIC_ID`, `CIVIC_NUMBER`, `STREET_NAME`, `COMMUNITY`,
  `ESTIMATED_PROJECT_VALUE`, and more.
- Time coverage: submission dates from 2020-12-15, issuance up to
  2026-12-07 (layer 0: 2020-12-22 .. 2026-12-04). Expiration dates run into
  the future (to 2029 on layer 0, 2037 on engineering, and one 2926 typo on
  the ROW layer), so they are not observation dates.
- The table (layer 6) links permits to parcels: `PERMIT_CATEGORY`,
  `PERMIT_NUMBER`, `OCCUPANCY_TYPE`, `ACTIVE_PARCEL`, `PID`, `GLOBALID`.

### Residential Rental Registry

- Item: https://www.arcgis.com/home/item.html?id=671559b2449746fe805afecabd7d7915
- Service: https://services2.arcgis.com/11XBiaBYA9Ep0yNJ/arcgis/rest/services/Residential_Rental_Registry/FeatureServer
- Layer 0, "Residential Rental Registry", point, **12,459 rows**.
- Fields: `OBJECTID`, `REGISTRATION_NUMBER`, `PID`, `ADDRESS`,
  `RENTAL_UNIT_TYPE`, `BUILDING_TYPE`, `REGISTERED_UNITS`,
  `NUMBER_OF_FLOORS`, `SHARED_FACILITIES`, `REGISTERED`,
  `DATE_REGISTRATION_ISSUED`, `GlobalID`.
- Time coverage: `DATE_REGISTRATION_ISSUED` 2023-07-17 to 2026-10-29.
  Related to By-Law R-400. `REGISTERED = N` can mean "still under review",
  not "unregistered" (per the item description).

### Traffic Calming Infrastructure

- Item: https://www.arcgis.com/home/item.html?id=e883f163febb43df9097c7ff2a5ce51f
- Service: https://services2.arcgis.com/11XBiaBYA9Ep0yNJ/arcgis/rest/services/Traffic_Calming_Infrastructure/FeatureServer
- Layer 0, "Traffic Calming Infrastructure", point, **1,589 rows**.
- Fields: `OBJECTID`, `TRCMID`, `ASSETID`, `TRCM_CAT`, `ASSETCODE`,
  `SPD_CSH_NUM`, `OWNER`, `LOCGEN`, `INSTYR`, `MAT`, `ASSETDESC`,
  `ASSETSTAT`, `LOCATION`, `MAINTBY`, `ADDDATE` (and `MODDATE`, `SDATE`).
- Time coverage: `INSTYR` 2017 to 2026 is the installation year;
  `ADDDATE` 2021-10-07 to 2026-10-14 is when the record was added. The
  record dates are not the installation dates.

## Other layers checked

| Dataset | Layer | Rows | Time coverage | Item |
| --- | --- | ---: | --- | --- |
| Transit Ferry Passenger Counts | 0 | 538,522 | `ROUTE_DATETIME` 2017-01-02 .. 2026-12-01 | [bb19d635](https://www.arcgis.com/home/item.html?id=bb19d635f8854b269bac9ec985fdc861) |
| Transit Passenger Overload Incidents | 0 | 9,478 | `DATETIME_OCURRED` 2020-01-06 .. 2026-12-07 | [acf6d64e](https://www.arcgis.com/home/item.html?id=acf6d64e3ce34fa9b1853ff3fa43b132) |
| Bicycle Counts | 0 | 929,810 | `COUNT_DATETIME` 2019-09-01 .. 2026-12-07 | [45d4ecb0](https://www.arcgis.com/home/item.html?id=45d4ecb0cb48469186e683ebc54eb188) |
| Mobility Counters | 0 | 10 | `ADDDATE` 2021 .. 2024 | [6c16b850](https://www.arcgis.com/home/item.html?id=6c16b85054f74d27b6eb8c15ba36fc26) |
| 311 Call Details | 0 | 5,058,110 | `ARRIVAL_DATETIME` 2017-01-01 .. 2026-12-05 | [969a81da](https://www.arcgis.com/home/item.html?id=969a81da3e5f4d35ae92b369c61f0b67) |
| Road Safety Countermeasure Tracking | 0 | 54 | `YEAR`, `YEAR_TARGET`, `YEAR_COMPLETED` | [516defeb](https://www.arcgis.com/home/item.html?id=516defebca99470dbf8a819ac1782bd8) |
| PPL&C Residential Standards Violations | 0 | 228 | `ENFORCEMENT_START_DATE` 2022-04-06 .. 2026-11-03 | [37f51611](https://www.arcgis.com/home/item.html?id=37f516111f4d4ebd81f5dbcbe6270dc6) |
| HRFE Fire Cause and Origin | 0 | 4,679 | `INCIDENT_DATETIME` 2019-01-01 .. 2026-11-30 | [a8d1d68e](https://www.arcgis.com/home/item.html?id=a8d1d68e59f542c5a6c6a52e8d902a92) |

## Ranking for future analysis

Strong: long history, real variation, and a question whose answer is not
obvious from the field names.

| Rank | Dataset | Rows | Verdict | Possible question |
| ---: | --- | ---: | --- | --- |
| 1 | PPL&C Permits Geolocated | 58,652 + 23,654 | Strong | How long is submission-to-issuance for each permit type, and does it differ by community? A second question: what share of estimated project value is in which permit category? |
| 2 | HRFE Incident Initial Response | 114,150 | Strong | Does `INITIAL_RESPONSE` (and the initial-to-final incident type gap) vary by incident type or over 2019-2026? |
| 3 | Bicycle Counts | 929,810 | Strong | Cyclist counts give the exposure denominator the traffic-collision note lacks: is the collision rate per counted cyclist rising or falling? |
| 4 | 311 Call Details | 5,058,110 | Strong but heavy | Which call queues grew fastest 2017-2026, and do the growth points line up with by-law changes? Five million rows is a storage/processing decision first. |
| 5 | Transit Automated Passenger Counts | 978,740 | Medium | Which routes and hours carry the ridership, and is the hour-of-day shape the same on every route? Only 2026, so no year-over-year comparison in this service. |
| 6 | Residential Rental Registry | 12,459 | Medium | What does the registered rental stock look like (unit type, size, concentration), and how much is flagged `REGISTERED = N`? |
| 7 | Traffic Calming Infrastructure | 1,589 | Medium | Were calming assets installed on streets that had collisions before installation? Needs a spatial join to the collision data. |
| 8 | Transit Ferry Passenger Counts | 538,522 | Medium | The only transit series reaching back to 2017: how did ferry ridership fall and recover around 2020? |
| 9 | Transit Passenger Overload Incidents | 9,478 | Medium | Which routes and hours produce overload reports, and do they match the ridership peaks? |
| 10 | HRFE Fire Cause and Origin | 4,679 | Medium | Which causes and igniting objects dominate, and do they join to the larger response table by `INCIDENT_NUMBER`? |
| 11 | PPL&C Residential Standards Violations | 228 | Thin | Legally pointed (by-law section and status), but 228 rows over four years limits any trend claim. |
| 12 | Crime | 79 | Too thin | A rolling 7-day window with no history: fine as a live map, not as a series. |
| 13 | Mobility Counters | 10 | Too thin | Counter inventory only, not counts. |
| 14 | Road Safety Countermeasure Tracking | 54 | Too thin | A scorecard of countermeasures, not observations. |

## Limits of this inventory

- Row counts are live totals on 2026-12-08, not frozen snapshots, and the
  rolling-window services (Crime, Transit APC) will change daily.
- Only layer metadata and counts were read; no fields were validated, no
  values tabulated, and no geometry was analysed.
- The time coverage is inferred from date fields, not from documentation. A
  field may be populated only for part of the range (for example future
  expiry dates).
- Item descriptions were read for context, but the PDF metadata documents
  (the ODMT items) were not.
