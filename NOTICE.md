# Provenance and reuse

This repository is independent research. It is not an official version of
any by-law, order or statute, and it is not legal advice.

## Original work

Code, Lean models, tools and notes: MIT, see `LICENSE`.

## Halifax Regional Municipality texts

By-laws, administrative orders and street-closure orders are published by
Halifax Regional Municipality at https://www.halifax.ca/city-hall/legislation-by-laws .

The Municipality's Terms pages (https://www.halifax.ca/home/terms ) state
no reuse licence. Accordingly this repository does **not** redistribute the
PDFs. It stores:

- the public URL of each instrument,
- a SHA-256 hash and byte count of each file it read,
- short quoted passages needed to identify a section, with attribution.

`data/catalogue.csv` is a factual index (numbers, titles, categories, URLs)
derived from the Municipality's public catalogue. Rights in the underlying
text remain with the Municipality.

## Halifax open data

Traffic Collisions data from the Halifax Data Mapping and Analytics Hub
(https://data-hrm.hub.arcgis.com/) is used under the Open Government
Licence - Halifax, version 1.0
(https://data-hrm.hub.arcgis.com/pages/open-data-licence):

> Contains information licenced under the Open Government Licence—Halifax.

The analysis and Lean models built on it are this repository's own work.
The overnight winter parking ban zone layers are not redistributed: their
item terms limit use to the user's own internal business and personal
purposes (see `notes/opendata-licence.md`).

## Nova Scotia statute text

The Halifax Regional Municipality Charter, S.N.S. 2008, c. 39, is published
by the Office of the Legislative Counsel at https://nslegislature.ca . Its
notice says the electronic version is for personal use and may not be copied
for resale. This repository quotes only the short sections it models, with a
citation and a link. Rights remain with the Province of Nova Scotia.

## Third-party method

The approach adapts public work by Lexifina
(https://github.com/lexifina/lean-us-law), Richardson
(https://github.com/richardsondx/lean-canadian-law) and the author of
lean-montreal-law (https://github.com/hristovassilev/lean-montreal-law).
No code was copied from those repositories; the Lean modules here were
written for Halifax sources.
