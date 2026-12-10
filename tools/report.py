#!/usr/bin/env python3
"""Build the GitHub Pages report from the frozen results.

  python tools/report.py            writes site/index.html
  python tools/report.py --check    fails if the committed page is stale

Everything is inlined (CSS and SVG), so the page is one self-contained file.
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
INDEX = SITE / "index.html"
RESULTS = ROOT / "results"
CHARTS = ROOT / "charts"
REPO = "https://github.com/meetr1912/lean-halifax-law"

CSS = """
:root { --ink:#14303b; --paper:#f6f4ef; --card:#ffffff; --line:#e8e2d6;
        --muted:#7a6f5d; --accent:#2f6f9f; --green:#3a7d44; --red:#c0504d; }
* { box-sizing: border-box; }
body { margin:0; background:var(--paper); color:#1d1d1b;
       font-family:"Segoe UI", system-ui, -apple-system, sans-serif;
       line-height:1.55; }
a { color:var(--accent); text-decoration:none; }
a:hover { text-decoration:underline; }
.hero { background:linear-gradient(160deg,#14303b 0%,#1d4653 70%,#2a5a62 100%);
        color:#f3efe6; padding:72px 24px 96px; }
.hero .wrap { max-width:1080px; margin:0 auto; }
.eyebrow { text-transform:uppercase; letter-spacing:.18em; font-size:12px;
           color:#c9b98f; margin:0 0 14px; }
h1 { font-size:clamp(30px,4.5vw,52px); line-height:1.08; margin:0 0 18px;
     letter-spacing:-.02em; font-weight:700; }
.lede { font-size:18px; max-width:720px; color:#dfe8e6; margin:0; }
.hero .links { margin-top:22px; font-size:14px; }
.hero .links a { color:#f0e6c8; border-bottom:1px solid rgba(240,230,200,.4);
                 margin-right:18px; }
.wrap { max-width:1080px; margin:0 auto; padding:0 24px; }
.tiles { display:grid; grid-template-columns:repeat(auto-fit,minmax(170px,1fr));
         gap:16px; margin:-52px auto 44px; position:relative; }
.tile { background:var(--card); border:1px solid var(--line); border-radius:16px;
        padding:20px 20px 18px; box-shadow:0 10px 28px rgba(20,48,59,.09); }
.value { font-size:30px; font-weight:700; color:var(--ink); letter-spacing:-.02em;
         font-variant-numeric:tabular-nums; }
.label { font-size:12px; text-transform:uppercase; letter-spacing:.09em;
         color:var(--muted); margin-top:6px; }
.card { background:var(--card); border:1px solid var(--line); border-radius:18px;
        padding:30px 30px 22px; margin:26px 0;
        box-shadow:0 2px 10px rgba(20,48,59,.05); }
h2 { font-size:21px; margin:0 0 14px; color:var(--ink); letter-spacing:-.01em; }
h3 { font-size:15px; margin:22px 0 8px; color:var(--ink); }
p { margin:0 0 12px; }
.facts { display:flex; flex-wrap:wrap; gap:8px; margin:14px 0 18px; padding:0; list-style:none; }
.facts li { background:#f2eee4; border:1px solid var(--line); border-radius:999px;
            padding:5px 12px; font-size:13px; color:#3c3a34;
            font-variant-numeric:tabular-nums; }
.chart { margin:18px 0 8px; border-top:1px solid var(--line); padding-top:18px; }
.chart svg { width:100%; height:auto; display:block; }
.source { font-size:13px; color:var(--muted); margin-top:14px; }
.source a { color:var(--muted); border-bottom:1px dotted var(--muted); }
.note { border-left:3px solid #c9b98f; padding:6px 0 6px 16px; color:#4a463c;
        font-size:14px; margin:16px 0; }
table { width:100%; border-collapse:collapse; font-size:14px; margin:12px 0; }
th, td { text-align:left; padding:8px 10px; border-bottom:1px solid var(--line); }
th { font-size:12px; text-transform:uppercase; letter-spacing:.06em; color:var(--muted); }
td.num { text-align:right; font-variant-numeric:tabular-nums; }
footer { padding:40px 24px 64px; color:var(--muted); font-size:13px; }
footer .wrap { max-width:1080px; margin:0 auto; border-top:1px solid var(--line); padding-top:20px; }
@media (max-width:640px){ .card{padding:22px 18px} .hero{padding:48px 18px 80px} }
.conflict { border:1px solid var(--line); border-radius:14px; padding:18px 20px;
            margin:14px 0; background:#fcfbf7; }
.conflict h3 { margin:0 0 10px; font-size:16px; }
.rule { margin:0 0 8px; font-size:14px; }
.quote { color:#4a463c; font-style:italic; }
.result { margin:10px 0 0; font-size:13px; color:var(--muted); }
.general { background:#f4f1e8; }
code { font-family:Consolas, monospace; font-size:12px; color:#3c3a34; }
"""


def load(name: str) -> dict:
    return json.loads((RESULTS / name).read_text(encoding="utf-8"))


def svg(name: str) -> str:
    return (CHARTS / name).read_text(encoding="utf-8")


def csv_rows(name: str) -> int:
    with (ROOT / "data" / name).open(encoding="utf-8", newline="") as handle:
        return sum(1 for _ in csv.DictReader(handle))


def num(value: int) -> str:
    return f"{value:,}"


def pct(value: float) -> str:
    return f"{value * 100:.1f}%"


def tile(value: str, label: str) -> str:
    return f'<div class="tile"><div class="value">{value}</div><div class="label">{label}</div></div>'


def facts(items: list[str]) -> str:
    return '<ul class="facts">' + "".join(f"<li>{item}</li>" for item in items) + "</ul>"


def chart(name: str) -> str:
    return f'<div class="chart">{svg(name)}</div>'


def source(text: str, href: str) -> str:
    return f'<p class="source">Source: <a href="{href}">{text}</a></p>'


def conflict_entry(entry: dict) -> str:
    if "left" not in entry:
        return (f'<div class="conflict general"><h3>{entry["title"]}</h3>'
                f'<p>{entry["result"]}</p></div>')
    return (
        f'<div class="conflict"><h3>{entry["title"]}</h3>'
        f'<p class="rule"><strong>{entry["left"]}</strong><br>'
        f'<span class="quote">“{entry["quoteLeft"]}”</span></p>'
        f'<p class="rule"><strong>{entry["right"]}</strong><br>'
        f'<span class="quote">“{entry["quoteRight"]}”</span></p>'
        f'<p class="result">{entry["result"]}<br><code>{entry["theorem"]}</code></p></div>'
    )


def build() -> str:
    traffic = load("traffic-collisions-summary.json")
    transit = load("transit-apc-summary.json")
    text_layer = load("text-layer.json")
    ocr = load("ocr-pages.json")
    conflicts = load("conflicts-summary.json")
    catalogue = csv_rows("catalogue.csv")
    charter = csv_rows("charter-sections.csv")
    links = csv_rows("charter-links.csv")
    inventories = csv_rows("pdf-manifest.csv")

    years = traffic["by_year"]
    peak = max(traffic["hour_table"], key=lambda h: h["collisions"])
    ped_peak = max(traffic["hour_table"], key=lambda h: h["pedestrian"])
    night = next(h for h in traffic["hour_table"] if h["hour"] == 3)

    return "\n".join(
        [
            "<!doctype html>",
            '<html lang="en"><head><meta charset="utf-8">',
            '<meta name="viewport" content="width=device-width, initial-scale=1">',
            "<title>Halifax law, checked by a proof assistant</title>",
            "<style>" + CSS + "</style></head><body>",
            '<header class="hero"><div class="wrap">',
            '<p class="eyebrow">Lean Halifax Law</p>',
            "<h1>Halifax law, checked<br>by a proof assistant</h1>",
            '<p class="lede">The Municipality\'s by-laws, charter and open data, frozen, '
            "parsed and audited - with the exact results proved in Lean 4 instead of "
            "estimated.</p>",
            f'<p class="links"><a href="{REPO}">Repository</a>'
            f'<a href="{REPO}/blob/main/README.md">README</a>'
            f'<a href="{REPO}/tree/main/notes">Source notes</a></p>',
            "</div></header>",
            '<div class="wrap"><section class="tiles">',
            tile(num(catalogue), "catalogue entries"),
            tile(num(charter), "Charter sections"),
            tile(num(traffic["rows"]), "collisions"),
            tile(num(transit["total_boardings"]), "transit boardings"),
            "</section>",
            '<section class="card"><h2>Traffic collisions</h2>',
            "<p>Police-reported collisions from Halifax open data, "
            f'{traffic["first"][:10]} to {traffic["last"][:10]}. The busiest hour is '
            f'<strong>{peak["hour"]:02d}:00</strong> ({num(peak["collisions"])}), and '
            f'pedestrian-involved collisions peak at <strong>{ped_peak["hour"]:02d}:00</strong> '
            f'({ped_peak["pedestrian"]}).</p>',
            facts(
                [
                    f'{num(traffic["injury"]["count"])} with an injury flag ({pct(traffic["injury"]["share"])})',
                    f'{num(traffic["fatal"]["count"])} fatal ({pct(traffic["fatal"]["share"])})',
                    f'{num(traffic["pedestrian"]["count"])} pedestrian ({pct(traffic["pedestrian"]["share"])})',
                    f'{num(traffic["impaired"]["count"])} impaired flag ({pct(traffic["impaired"]["share"])})',
                    f'{pct(traffic["darkness"]["share"])} in darkness',
                ]
            ),
            "<p>Impaired driving is a night phenomenon by share: "
            f'<strong>{pct(night["impaired"] / night["collisions"])}</strong> of 03:00 collisions '
            f'({night["impaired"]} of {night["collisions"]}) versus '
            f'<strong>{pct(peak["impaired"] / peak["collisions"])}</strong> at {peak["hour"]:02d}:00.</p>',
            chart("collisions-by-hour.svg"),
            chart("collisions-by-year.svg"),
            source("Halifax Traffic Collisions (Open Government Licence - Halifax)",
                   "https://www.arcgis.com/home/item.html?id=e0293fd4721e41d7be4d7386c3c59c16"),
            "</section>",
            '<section class="card"><h2>Transit boardings</h2>',
            "<p>Automated passenger counts for 2026, aggregated on the server: "
            f'{num(transit["total_boardings"])} boardings across {transit["routes"]} routes. '
            f'The busiest half-hour bucket is {transit["peak_hour"]["hour"]:04.1f} '
            f'({num(transit["peak_hour"]["boardings"])}).</p>',
            facts(
                [
                    f'top route {transit["top_route"]["route"]} ({num(transit["top_route"]["boardings"])})',
                    f'top 10 routes: {pct(transit["top10_route_share"])} of boardings',
                    f'{pct(transit["night_share"])} at night (22:00-05:59)',
                ]
            ),
            chart("transit-boardings-by-hour.svg"),
            source("Halifax Transit Automated Passenger Counts",
                   "https://www.arcgis.com/home/item.html?id=7ed59c91a92941adb38cc9c8bfd0af80"),
            "</section>",
            '<section class="card"><h2>Conflicts proved</h2>',
            "<p>Rule conflicts are encoded as a decidable predicate over instrument, "
            "section, modality, subject and time, and proved in Lean - not asserted. "
            "Every entry below is a kernel-checked theorem, with both provisions quoted.</p>",
            "".join(conflict_entry(c) for c in conflicts["proved"]),
            '<h3>Proved absences</h3>',
            '<ul class="facts">'
            + "".join(f"<li>{a}</li>" for a in conflicts["provedAbsence"])
            + "</ul>",
            f'<p class="source">What this does not establish: {conflicts["notEstablished"]} '
            f'Full log: <a href="{REPO}/blob/main/{conflicts["log"]}">{conflicts["log"]}</a>.</p>',
            "</section>",
            '<section class="card"><h2>The documents</h2>',
            "<p>The catalogue snapshot has "
            f"<strong>{catalogue}</strong> entries: Regional by-laws, administrative "
            "orders, street closures, pre-amalgamation ordinances and the Land Use "
            f"plan areas. The HRM Charter has <strong>{charter}</strong> main-body section "
            "starts and 452 distinct numbers - <code>79A</code> is printed twice, the "
            "second time struck out and renumbered <code>79D</code>. The Charter link "
            f"inventory has <strong>{links}</strong> references, none unresolved in the "
            "main body.</p>",
            f'<p>{inventories} by-law PDFs have been indexed into kernel-checked '
            "article inventories.</p>",
            '<div class="note">A proof establishes a fact about the text as printed: a '
            "boundary, an inclusion, a repeated number, a dangling reference. It does not "
            "establish that a by-law is valid, fair or enforceable, and this page is not "
            "legal advice.</div>",
            "</section>",
            "</div>",
            "<footer><div class=\"wrap\">Independent research, not an official "
            "consolidation. Code MIT; by-law and statute text belongs to its publishers. "
            "Data: Halifax Regional Municipality open data (OGL-Halifax) and the Nova "
            "Scotia Legislature.</div></footer>",
            "</body></html>",
        ]
    ) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    page = build()
    if args.check:
        if not INDEX.exists() or INDEX.read_text(encoding="utf-8") != page:
            print("site/index.html is stale; run python tools/report.py", file=sys.stderr)
            return 1
        print("site/index.html is up to date")
        return 0
    SITE.mkdir(exist_ok=True)
    INDEX.write_text(page, encoding="utf-8", newline="\n")
    print(f"wrote {INDEX.relative_to(ROOT)} ({len(page):,} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
