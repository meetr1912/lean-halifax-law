# Open-data and by-law text licence provenance

Checked 2026-12-08. This note records what the published terms actually say. It
is not legal advice, and it does not decide whether any particular reuse is
lawful.

## Method

- ArcGIS item metadata was read from
  `https://www.arcgis.com/sharing/rest/content/items/<id>?f=json` (the
  `licenseInfo` and `accessInformation` fields).
- The Hub's rendered pages are ArcGIS Hub Page items. Their content was read
  from the item data endpoint
  `https://www.arcgis.com/sharing/rest/content/items/<pageId>/data?f=json`,
  which is what `https://data-hrm.hub.arcgis.com/pages/<slug>` displays.
- Ordinary web pages were fetched with a browser User-Agent.

## Summary

| Source | URL | Licence found | Verdict |
| --- | --- | --- | --- |
| Hub site item `18260e839de742c3a0d991bf59b29597` | https://data-hrm.hub.arcgis.com/ | `licenseInfo` is `null`; the site footer's "Terms of Use" links to the Open Data Licence page | no licence in the item metadata; the site terms are OGL-Halifax |
| Open Data Licence page (item `f8c920e2ecf64ae49f525c89648a275d`) | https://data-hrm.hub.arcgis.com/pages/open-data-licence | Open Government Licence - Halifax, version 1.0 | attribution required (for HRM open data) |
| Traffic Collisions (item `e0293fd4721e41d7be4d7386c3c59c16`) | https://www.arcgis.com/home/item.html?id=e0293fd4721e41d7be4d7386c3c59c16 | `licenseInfo`: `<a href='https://data-hrm.hub.arcgis.com/pages/open-data-licence' ...>Open Data Licence</a>` | attribution required |
| Overnight Winter Parking Ban Zone 1 - Central (item `236a966107a24dd3a13f1f254a5afd74`) | https://www.arcgis.com/home/item.html?id=236a966107a24dd3a13f1f254a5afd74 | `licenseInfo`: disclaimer restricting use to "the user's own internal business and personal purposes" | restricted |
| Overnight Winter Parking Ban Zone 2 - Non-Central (item `ef3b5ed0b7db4517bcdbe3a1e5dd7814`) | https://www.arcgis.com/home/item.html?id=ef3b5ed0b7db4517bcdbe3a1e5dd7814 | same restrictive disclaimer | restricted |
| Halifax Regional Municipality Terms pages | https://www.halifax.ca/home/terms | no reuse licence; disclaimer, privacy and digital standards only | no licence found for by-law text |
| Halifax by-law PDFs | https://www.halifax.ca/city-hall/legislation-by-laws | no copyright or licence notice in the extracted text of the PDFs held locally | no licence found |
| Nova Scotia Legislature | https://nslegislature.ca/legal/copyright | non-commercial reproduction only; Province claims exclusive right to publish statutes | restricted (commercial use needs approval) |

## Halifax open data

### Hub site and Terms of Use

The Hub site item (`18260e839de742c3a0d991bf59b29597`) has:

- `"licenseInfo": null`
- `"accessInformation": null`

Its footer contains a link labelled "Terms of Use" pointing to
`https://data-hrm.hub.arcgis.com/pages/open-data-licence`.

The footer also links to `https://www.halifax.ca`, `https://www.thedatazone.ca`
(a Property Valuation Services Corporation portal with its own licence) and
`https://data.novascotia.ca` (the Province's open data portal, which links to
the Open Government Licence - Nova Scotia, version 1.1). Those are separate
portals and are not sources used by this repository.

### The Open Data Licence (OGL-Halifax)

Source: https://data-hrm.hub.arcgis.com/pages/open-data-licence

The page is headed "Open Data Licence" and contains a Disclaimer, a Licence
section and the text of the "Open Government Licence - Halifax". Exact wording
(the source uses an em dash in "Licence—Halifax"; the heading uses a hyphen):

> Disclaimer
>
> Halifax Regional Municipality may add, delete, or modify datasets without notice, and may cancel or restrict access to datasets for any reason.
>
> Halifax Regional Municipality is not liable for any direct, indirect, incidental, consequential, special, or other damages, including but not limited to damages for loss of revenue or anticipated profits resulting from your access (or lack of access) to datasets or your use of (or inability to use) datasets.
>
> Licence
>
> Halifax Regional Municipality open data is released in accordance with the Freedom of Information and Protection of Privacy provisions under Part XX of the Municipal Government Act (Nova Scotia), and may be used in accordance with this Open Government Licence—Halifax.
>
> This licence is based on Version 2.0 of the Open Government Licence—Canada, which was developed through public consultation and a collaborative effort by the federal government and some of the provincial governments. The only substantive changes in this licence are to replace direct references to the Government of Canada with Halifax Regional Municipality, and to reference the laws applicable in Nova Scotia.

The grant and its conditions:

> 2. The information provider grants you a worldwide, royalty-free, perpetual, non-exclusive licence to use the Information, including for commercial purposes, subject to the terms below.
>
> You are free to:
>
> 3. Copy, modify, publish, translate, adapt, distribute or otherwise use the Information in any medium, mode or format for any lawful purpose.
>
> You must, where you do any of the above:
>
> 4. Acknowledge the source of the Information by including any attribution statement specified by the i provider and, where possible, provide a link to this licence.
>
> If the information provider does not provide a specific attribution statement, or if you are using Information from several information providers and multiple attributions are not practical for your product or application, you must use the following attribution statement:
>
> Contains information licenced under the Open Government Licence—Halifax.

("i provider" is in the source; "licenced" is also the source spelling.)

Exemptions and limits:

> 5. The terms of this licence are important, and if you fail to comply with any of them, the rights granted to you under this licence, or any similar licence granted by the Information Provider, will end automatically.
>
> Exemptions
>
> 6. This licence does not grant you any right to use:
> a) personal information;
> b) information or records not accessible under the Freedom of Information and Protection of Privacy provisions of Part XX of the Municipal Government Act (NS);
> c) third-party rights the information provider is not authorized to licence;
> d) the names, crests, logos, or other official marks of the information provider;
> e) information subject to other intellectual property rights, including patents, trademarks, and official marks.
>
> Non-endorsement
>
> 7. This licence does not grant you any right to use the information in a way that suggests any official status or that the Information Provider endorses you or your use of the Information.
>
> No warranty
>
> 8. The information is licenced "as is", and the information provider excludes all representations, warranties, obligations, and liabilities, whether express or implied, to the maximum extent permitted by law.
>
> 9. The information provider is not liable for any errors or omissions in the Information, and will not under any circumstances be liable for any direct, indirect, special, incidental, consequential, or other loss, injury or damage caused by its use or otherwise arising in connection with this licence or the Information, even if specifically advised of the possibility of such loss, injury or damage.
>
> Governing law
>
> 10. This licence is governed by the laws of the province of Nova Scotia and the applicable laws of Canada.
>
> 11. Legal proceedings related to this licence may only be brought in the courts of Nova Scotia.
>
> Versioning
>
> 13. This is version 1.0 of the Open Government Licence—Halifax. The information provider may make changes to the terms of this licence from time to time and issue a new version of the licence. Your use of the information will be governed by the terms of the licence in force as of the date you accessed the information.

The "Open Data Common Questions" page adds, in its answer 1.4:

> The Halifax Open Data Catalogue has adopted the Common Open Government License (OGL).

Verdict: **attribution required**. The OGL-Halifax permits copying, modification
and redistribution, including commercially, provided the attribution condition
is met. It is a licence for "Halifax Regional Municipality open data"; it does
not by its terms extend to by-law text published on halifax.ca.

### Traffic Collisions item

Source: https://www.arcgis.com/home/item.html?id=e0293fd4721e41d7be4d7386c3c59c16

`licenseInfo` is, verbatim:

> `<a href='https://data-hrm.hub.arcgis.com/pages/open-data-licence' target='_blank' rel='nofollow ugc noopener noreferrer'>Open Data Licence</a>`

`accessInformation` is empty. The FeatureServer metadata has an empty
`copyrightText`.

Verdict: **attribution required**. The item points to OGL-Halifax. The
repository's `data/opendata/traffic-collisions.csv` is a download of this
service, so reuse should carry the OGL attribution statement and a link to the
licence.

### Winter parking Zone 1 and Zone 2 items

Sources:
https://www.arcgis.com/home/item.html?id=236a966107a24dd3a13f1f254a5afd74 and
https://www.arcgis.com/home/item.html?id=ef3b5ed0b7db4517bcdbe3a1e5dd7814

Both items are owned by `halifax_agol`, not `opendata_HRM`. Their
`licenseInfo` is the same disclaimer, verbatim (HTML omitted):

> Disclaimer:
>
> The Halifax Regional Municipality makes no representations, express or implied as to the accuracy, completeness, and timeliness of the information and data contained on this plot. This plot is for informational purposes only and should not be used for legal, engineering, or surveying purposes. This data is for the user's own internal business and personal purposes. Halifax assumes no responsibility for its use.

There is no open-data licence in these items. The FeatureServer
`copyrightText` is also empty.

Verdict: **restricted**. The item-level terms say the data is for internal
business and personal purposes. The Hub-wide OGL page does not override an
item-level restriction, so these two datasets should not be treated as OGL
open data. The repository's `data/opendata/winter-parking-zone1.csv` and
`winter-parking-zone2.csv` are derived from these services.

## Halifax by-law text

Sources: https://www.halifax.ca/home/terms (with
`/home/terms/disclaimer`, `/home/terms/privacy`,
`/home/terms/digital-standards`) and
https://www.halifax.ca/city-hall/legislation-by-laws

The Terms landing page links only to "Digital standards", "Privacy" and
"Disclaimer". The Disclaimer page says, among other things:

> While every effort has been made to ensure the accuracy and veracity of the information on this website, the Halifax Regional Municipality (the "Municipality") does not accept responsibility for damages or expenses incurred as a result of the use of this website, or reliance thereon.

It contains no permission to copy or redistribute. The page footer reads
"© 2026 Halifax Regional Municipality."

The by-law catalogue page is an index of instruments. It has no reuse
statement. The extracted text of the by-law PDFs held locally (A-700, M-200,
N-200, Dartmouth M-200, Winter Parking Order) contains no copyright line or
licence notice.

Verdict: **no licence found**. No reuse licence is published for by-law text.
Copyright remains with the Municipality. The absence of a licence is not a
grant of permission.

## Nova Scotia statute text

Source: https://nslegislature.ca/legal/copyright

Exact text:

> The information contained on the Nova Scotia Legislature website is presented under the authority of the Office of the Speaker of the Nova Scotia House of Assembly. The copyright for material on this site is claimed by the Nova Scotia House of Assembly on behalf of, and rests with, the Crown in right of the Province of Nova Scotia, except for the text of the statutes, which the Province claims the exclusive right to publish.
>
> Users of this site may download, display, print, and reproduce material on this site for non-commercial use only. Any publication for commercial purposes or financial gain must receive the approval of the Speaker or, in the case of the statutes, the Chief Legislative Counsel.
>
> Some material on this site may be from a third party. In such cases, the site identifies the owner of the material. Requests to reproduce this material must be sought from that third party.

Verdict: **restricted**. Non-commercial reproduction is permitted; commercial
publication needs approval. The Province claims the exclusive right to publish
statutes.

## What this repository may commit

1. **May commit:** this note; URLs; SHA-256 hashes and byte counts; the factual
   catalogue index (`data/catalogue.csv`); Lean models and notes that are
   original work.
2. **May commit with attribution:** the Traffic Collisions CSV, under
   OGL-Halifax, if the repository includes the attribution statement
   "Contains information licenced under the Open Government Licence—Halifax."
   and a link to https://data-hrm.hub.arcgis.com/pages/open-data-licence
   (for example in the open-data manifest, README or a licence section).
3. **Should not commit:** the Zone 1 and Zone 2 CSVs and any geometry derived
   from them. Their item-level terms are restricted to internal business and
   personal use. Replace them with a citation to the item URLs and, if needed,
   the factual zone names.
4. **Should not commit:** by-law or statute PDFs and extracted full text. Keep
   them git-ignored (current `.gitignore` already excludes `data/pdfs/` and
   `data/text/`). Commit only short quoted passages needed to identify a
   section, with attribution, as the repository already does.
5. **Should not commit:** the HRM crest, logo or other official marks. The OGL
   does not grant rights to them.
6. Keep the licence version on record: OGL-Halifax is version 1.0 and may
   change; the terms in force at the date of access govern.
