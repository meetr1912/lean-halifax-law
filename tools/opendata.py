#!/usr/bin/env python3
"""Fetch and analyse Halifax open data relevant to this repository.

Datasets come from the Halifax Data Mapping and Analytics Hub, served by
ArcGIS Online under org 11XBiaBYA9Ep0yNJ:

  Traffic Collisions ............ 48,638 records at first capture
  Overnight Winter Parking Ban ... Zone 1 (Central) and Zone 2 (Non-Central)

  python tools/opendata.py --fetch     download and freeze CSV snapshots
  python tools/opendata.py --check     verify frozen files against manifest
  python tools/opendata.py --analyse   write results and SVG charts

No third-party packages. Dates are stored as epoch milliseconds by the
service and read here as wall-clock local time - an explicit inference, not
a documented format (see notes/opendata-traffic-collisions.md) - so hour
analysis reads the encoded clock directly.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import re
import time
import urllib.parse
import urllib.request
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = "https://services2.arcgis.com/11XBiaBYA9Ep0yNJ/arcgis/rest/services"
DATA = ROOT / "data" / "opendata"
MANIFEST = DATA / "manifest.json"
RESULTS = ROOT / "results"
CHARTS = ROOT / "charts"

LAYERS = {
    "traffic-collisions": {
        "item": "https://www.arcgis.com/home/item.html?id=e0293fd4721e41d7be4d7386c3c59c16",
        "url": f"{BASE}/Traffic_Collisions/FeatureServer/0",
        "fields": [
            "ACCIDENT_DATETIME", "NON_FATAL_INJURY", "FATAL_INJURY",
            "PEDESTRIAN_COLLISIONS", "BICYCLE_COLLISIONS", "IMPAIRED_DRIVING",
            "DISTRACTED_DRIVING", "LIGHT_CONDITION", "ROAD_SURFACE",
            "WEATHER_CONDITION",
        ],
    },
}

TRANSIT = {
    "url": f"{BASE}/Transit_Automated_Passenger_Counts/FeatureServer/0",
    "item": "https://www.arcgis.com/home/item.html?id=7ed59c91a92941adb38cc9c8bfd0af80",
    "aggregates": [
        {"name": "transit-apc-by-hour", "group": "Route_Hour", "label": "hour",
         "stat": "Ridership_Total", "out": "boardings"},
        {"name": "transit-apc-by-route", "group": "Route_Number", "label": "route",
         "stat": "Ridership_Total", "out": "boardings"},
    ],
}


def get_json(url: str, params: dict[str, str] | None = None) -> dict:
    if params:
        url = url + "?" + urllib.parse.urlencode(params)
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(request, timeout=120) as response:
        return json.loads(response.read().decode("utf-8"))


def fetch_layer(name: str, spec: dict) -> list[dict]:
    info = get_json(spec["url"], {"f": "json"})
    page = int(info.get("maxRecordCount", 1000))
    fields = spec["fields"]
    rows: list[dict] = []
    offset = 0
    while True:
        payload = get_json(
            spec["url"] + "/query",
            {
                "where": "1=1",
                "outFields": ",".join(fields),
                "returnGeometry": "false",
                "orderByFields": "OBJECTID",
                "resultOffset": str(offset),
                "resultRecordCount": str(page),
                "f": "json",
            },
        )
        features = payload.get("features", [])
        for feature in features:
            attributes = feature["attributes"]
            rows.append({field: attributes.get(field) for field in fields})
        if len(features) < page:
            break
        offset += len(features)
        time.sleep(0.2)
    return rows


def write_csv(path: Path, fields: list[str], rows: list[dict]) -> None:
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=fields, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    path.write_text(buffer.getvalue(), encoding="utf-8", newline="")


def fetch() -> None:
    DATA.mkdir(parents=True, exist_ok=True)
    manifest: list[dict] = []
    for name, spec in LAYERS.items():
        rows = fetch_layer(name, spec)
        path = DATA / f"{name}.csv"
        write_csv(path, spec["fields"], rows)
        content = path.read_bytes()
        manifest.append(
            {
                "name": name,
                "url": spec["url"],
                "item": spec["item"],
                "file": f"{name}.csv",
                "rows": len(rows),
                "sha256": hashlib.sha256(content).hexdigest(),
                "bytes": len(content),
            }
        )
        print(f"{name}: {len(rows)} rows -> {path.name}")
    MANIFEST.write_text(
        json.dumps(
            {
                "fetched_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                "sources": manifest,
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )


def fetch_transit() -> None:
    """Aggregate the 978,740-row APC table server-side into small CSVs."""
    DATA.mkdir(parents=True, exist_ok=True)
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8")) if MANIFEST.exists() else {
        "fetched_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "sources": [],
    }
    kept = [s for s in manifest["sources"]
            if s["name"] not in {a["name"] for a in TRANSIT["aggregates"]}]
    for aggregate in TRANSIT["aggregates"]:
        statistics = json.dumps(
            [
                {
                    "statisticType": "sum",
                    "onStatisticField": aggregate["stat"],
                    "outStatisticFieldName": aggregate["out"],
                }
            ]
        )
        payload = get_json(
            TRANSIT["url"] + "/query",
            {
                "where": "1=1",
                "groupByFieldsForStatistics": aggregate["group"],
                "outStatistics": statistics,
                "orderByFields": aggregate["group"],
                "f": "json",
            },
        )
        rows = [
            {
                aggregate["label"]: feature["attributes"].get(aggregate["group"]),
                aggregate["out"]: feature["attributes"].get(aggregate["out"]),
            }
            for feature in payload.get("features", [])
        ]
        path = DATA / f"{aggregate['name']}.csv"
        write_csv(path, [aggregate["label"], aggregate["out"]], rows)
        kept.append(
            {
                "name": aggregate["name"],
                "url": TRANSIT["url"],
                "item": TRANSIT["item"],
                "file": path.name,
                "rows": len(rows),
                "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
                "bytes": len(path.read_bytes()),
                "query": f"sum({aggregate['stat']}) group by {aggregate['group']}",
            }
        )
        print(f"{aggregate['name']}: {len(rows)} aggregate rows")
    manifest["sources"] = kept
    MANIFEST.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")


def check() -> int:
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    for entry in manifest["sources"]:
        content = (DATA / entry["file"]).read_bytes()
        if hashlib.sha256(content).hexdigest() != entry["sha256"]:
            print(f"hash mismatch: {entry['file']}")
            return 1
    print(f"{len(manifest['sources'])} open-data snapshots verified")
    return 0


# --- analysis -------------------------------------------------------------

def local(epoch_ms: int) -> datetime:
    """The wall-clock time the service is read as having encoded.

    We read the epoch's UTC fields as the reported local clock. This is an
    inference from plausibility, not a documented format: shifting by the
    Atlantic offset preserves the shape of the day and only relabels it, so
    no purely internal test can settle the question. Both readings are in
    notes/opendata-traffic-collisions.md.
    """
    return datetime.fromtimestamp(epoch_ms / 1000, tz=timezone.utc).replace(tzinfo=None)


def flag(value: str | None) -> bool:
    return (value or "").strip().upper() in {"Y", "YES", "TRUE", "1"}


def clock_label(hour: float) -> str:
    """APC buckets are half hours and do not wrap at midnight: 25.5 is 01:30."""
    minutes = int(hour * 60)
    return f"{minutes // 60:02d}:{minutes % 60:02d}"


def read(name: str) -> list[dict]:
    with (DATA / f"{name}.csv").open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def svg_chart(title: str, labels: list[str], series: list[tuple[str, list[int], str]],
              path: Path, width: int = 960, height: int = 380) -> None:
    pad_l, pad_r, pad_t, pad_b = 70, 20, 60, 70
    plot_w, plot_h = width - pad_l - pad_r, height - pad_t - pad_b
    peak = max([1] + [max(values) for _, values, _ in series])
    step = plot_w / max(1, len(labels))
    bar_w = step / (len(series) + 0.5)
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" font-family="Segoe UI, Arial, sans-serif">',
        f'<rect width="{width}" height="{height}" fill="#ffffff"/>',
        f'<text x="{pad_l}" y="30" font-size="18" font-weight="600" fill="#1b1b1b">{title}</text>',
    ]
    for tick in range(0, 5):
        value = peak * tick / 4
        y = pad_t + plot_h - plot_h * tick / 4
        parts.append(f'<line x1="{pad_l}" y1="{y:.1f}" x2="{width - pad_r}" y2="{y:.1f}" stroke="#e4e4e4"/>')
        parts.append(f'<text x="{pad_l - 8}" y="{y + 4:.1f}" font-size="11" fill="#666" text-anchor="end">{value:,.0f}</text>')
    for index, label in enumerate(labels):
        x0 = pad_l + index * step
        for series_index, (_, values, colour) in enumerate(series):
            value = values[index]
            bar_h = plot_h * value / peak
            x = x0 + bar_w * series_index + bar_w * 0.25
            y = pad_t + plot_h - bar_h
            parts.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{bar_w * 0.8:.1f}" height="{bar_h:.1f}" fill="{colour}"/>')
        if index % max(1, len(labels) // 16) == 0:
            parts.append(f'<text x="{x0 + step / 2:.1f}" y="{height - pad_b + 22}" font-size="11" fill="#444" text-anchor="middle">{label}</text>')
    legend_x = pad_l
    for name, _, colour in series:
        parts.append(f'<rect x="{legend_x}" y="{height - 28}" width="12" height="12" fill="{colour}"/>')
        parts.append(f'<text x="{legend_x + 18}" y="{height - 18}" font-size="12" fill="#333">{name}</text>')
        legend_x += 30 + 7 * len(name)
    parts.append("</svg>")
    path.write_text("\n".join(parts), encoding="utf-8", newline="\n")


def analyse() -> None:
    RESULTS.mkdir(exist_ok=True)
    CHARTS.mkdir(exist_ok=True)
    rows = read("traffic-collisions")
    times = [local(int(r["ACCIDENT_DATETIME"])) for r in rows if r["ACCIDENT_DATETIME"]]
    by_year = Counter(t.year for t in times)
    by_hour = Counter(t.hour for t in times)
    by_month = Counter(t.month for t in times)

    def share(predicate: bool) -> dict[str, float]:
        total = len(rows)
        hit = sum(1 for r in rows if predicate(r))
        return {"count": hit, "share": round(hit / total, 4) if total else 0}

    injuries = share(lambda r: flag(r["NON_FATAL_INJURY"]) or flag(r["FATAL_INJURY"]))
    fatal = share(lambda r: flag(r["FATAL_INJURY"]))
    pedestrians = share(lambda r: flag(r["PEDESTRIAN_COLLISIONS"]))
    bicycles = share(lambda r: flag(r["BICYCLE_COLLISIONS"]))
    impaired = share(lambda r: flag(r["IMPAIRED_DRIVING"]))
    distracted = share(lambda r: flag(r["DISTRACTED_DRIVING"]))

    hour_rows = []
    for hour in range(24):
        subset = [r for r in rows if r["ACCIDENT_DATETIME"] and local(int(r["ACCIDENT_DATETIME"])).hour == hour]
        hour_rows.append(
            {
                "hour": hour,
                "collisions": len(subset),
                "pedestrian": sum(1 for r in subset if flag(r["PEDESTRIAN_COLLISIONS"])),
                "impaired": sum(1 for r in subset if flag(r["IMPAIRED_DRIVING"])),
            }
        )

    darkest = share(lambda r: (r["LIGHT_CONDITION"] or "").lower().startswith("dark"))
    surfaces = Counter((r["ROAD_SURFACE"] or "(blank)") for r in rows).most_common(8)
    weather = Counter((r["WEATHER_CONDITION"] or "(blank)") for r in rows).most_common(8)

    summary = {
        "dataset": "Traffic Collisions",
        "item": LAYERS["traffic-collisions"]["item"],
        "rows": len(rows),
        "first": min(times).isoformat() if times else None,
        "last": max(times).isoformat() if times else None,
        "by_year": dict(sorted(by_year.items())),
        "by_month": {str(k): v for k, v in sorted(by_month.items())},
        "by_hour": {str(k): v for k, v in sorted(by_hour.items())},
        "hour_table": hour_rows,
        "injury": injuries,
        "fatal": fatal,
        "pedestrian": pedestrians,
        "bicycle": bicycles,
        "impaired": impaired,
        "distracted": distracted,
        "darkness": darkest,
        "top_road_surfaces": surfaces,
        "top_weather": weather,
    }
    (RESULTS / "traffic-collisions-summary.json").write_text(
        json.dumps(summary, indent=2) + "\n", encoding="utf-8"
    )

    years = sorted(by_year)
    svg_chart(
        "Halifax traffic collisions by year",
        [str(y) for y in years],
        [("collisions", [by_year[y] for y in years], "#2f6f9f")],
        CHARTS / "collisions-by-year.svg",
    )
    svg_chart(
        "Collisions by hour of day (Halifax clock)",
        [f"{h:02d}" for h in range(24)],
        [
            ("all collisions", [h["collisions"] for h in hour_rows], "#2f6f9f"),
            ("pedestrian-involved", [h["pedestrian"] for h in hour_rows], "#c0504d"),
            ("impaired-driving", [h["impaired"] for h in hour_rows], "#e6a23c"),
        ],
        CHARTS / "collisions-by-hour.svg",
    )
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    svg_chart(
        "Collisions by month",
        months,
        [("collisions", [by_month[m] for m in range(1, 13)], "#2f6f9f")],
        CHARTS / "collisions-by-month.svg",
    )
    print(json.dumps({k: summary[k] for k in
                      ["rows", "first", "last", "injury", "fatal", "pedestrian",
                       "impaired", "darkness"]}, indent=2))
    peak = max(hour_rows, key=lambda h: h["collisions"])
    ped_peak = max(hour_rows, key=lambda h: h["pedestrian"])
    imp_peak = max(hour_rows, key=lambda h: h["impaired"])
    print(f"busiest hour: {peak['hour']:02d}:00 with {peak['collisions']} collisions")
    print(f"pedestrian peak: {ped_peak['hour']:02d}:00 with {ped_peak['pedestrian']}")
    print(f"impaired peak: {imp_peak['hour']:02d}:00 with {imp_peak['impaired']}")


def analyse_transit() -> None:
    """Findings from the two APC aggregates."""
    RESULTS.mkdir(exist_ok=True)
    CHARTS.mkdir(exist_ok=True)
    hourly = [
        {"hour": float(r["hour"]), "boardings": int(r["boardings"] or 0)}
        for r in read("transit-apc-by-hour")
        if r["hour"] not in ("", None)
    ]
    hourly.sort(key=lambda r: r["hour"])
    labels = [clock_label(r["hour"]) for r in hourly]
    routes = [
        {"route": r["route"], "boardings": int(r["boardings"] or 0)}
        for r in read("transit-apc-by-route")
    ]
    routes.sort(key=lambda r: r["boardings"], reverse=True)
    total = sum(r["boardings"] for r in hourly)
    peak = max(hourly, key=lambda r: r["boardings"])
    quietest = min(hourly, key=lambda r: r["boardings"])
    night = sum(r["boardings"] for r in hourly if r["hour"] >= 22 or r["hour"] < 6)
    top10 = sum(r["boardings"] for r in routes[:10])
    route_total = sum(r["boardings"] for r in routes)
    summary = {
        "dataset": "Transit Automated Passenger Counts",
        "item": TRANSIT["item"],
        "total_boardings": total,
        "routes": len(routes),
        "peak_hour": peak,
        "quietest_hour": quietest,
        "night_share": round(night / total, 4) if total else 0,
        "top_route": routes[0] if routes else None,
        "top10_route_share": round(top10 / route_total, 4) if route_total else 0,
        "hourly": hourly,
        "top_routes": routes[:15],
    }
    (RESULTS / "transit-apc-summary.json").write_text(
        json.dumps(summary, indent=2) + "\n", encoding="utf-8"
    )
    svg_chart(
        "Halifax Transit boardings by hour of day (APC, 2026)",
        labels,
        [("boardings", [r["boardings"] for r in hourly], "#3a7d44")],
        CHARTS / "transit-boardings-by-hour.svg",
    )
    top = routes[:15]
    svg_chart(
        "Busiest Halifax Transit routes by boardings (APC, 2026)",
        [r["route"] for r in top],
        [("boardings", [r["boardings"] for r in top], "#3a7d44")],
        CHARTS / "transit-boardings-by-route.svg",
    )
    print(json.dumps({k: summary[k] for k in
                      ["total_boardings", "routes", "peak_hour", "quietest_hour",
                       "night_share", "top_route", "top10_route_share"]}, indent=2))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--fetch", action="store_true")
    group.add_argument("--fetch-transit", action="store_true")
    group.add_argument("--check", action="store_true")
    group.add_argument("--analyse", action="store_true")
    group.add_argument("--analyse-transit", action="store_true")
    args = parser.parse_args()
    if args.fetch:
        fetch()
        return 0
    if args.fetch_transit:
        fetch_transit()
        return 0
    if args.check:
        return check()
    if args.analyse_transit:
        analyse_transit()
        return 0
    analyse()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
