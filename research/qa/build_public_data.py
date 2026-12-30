"""Build the public, documented data endpoints for Uttarakhand Atlas.

Reads the verified CSVs in research/ and writes stable, CORS-ready files to data/
plus DATA.md. Every count and checksum is derived at build time from the dataset.
"""
import csv
import hashlib
import json
import shutil
import subprocess
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data"
BASE_URL = "https://swappy-ops.github.io/uttarakhand-atlas/"
VERSION = "1.0"

CORE_LAYERS = [
    ("activities", "research/activities/master.csv", "Point / LineString (WKT)", "CC BY 4.0"),
    ("operators", "research/activities/operator-register.csv", "None (join via activity_ids)", "CC BY 4.0"),
    ("protected-areas", "research/wildlife/protected-areas.csv", "Point centroid", "CC BY 4.0; geometry provenance per row"),
    ("facilities", "research/wildlife/zoos-and-facilities.csv", "Point", "CC BY 4.0"),
    ("safari-zones", "research/wildlife/safari-zones-terai.csv", "None (inherits parent PA)", "CC BY 4.0"),
    ("events", "research/events/master.csv", "Point", "CC BY 4.0"),
    ("districts", "research/geo/districts.csv", "Point (district HQ)", "CC BY 4.0"),
]

EXTRA_LAYERS = [
    ("accommodation", "research/accommodation/accommodation.csv", "Point",
     "CC BY 4.0 compilation; owner contact fields included upstream"),
]

GEOMETRY = ("boundaries", "research/qa/boundaries.json", "Polygon / MultiPolygon (GeoJSON-style paths)",
            "ODbL (OpenStreetMap contributors)")

LICENSE_BLOCK = {
    "identifier": "CC BY 4.0",
    "url": "https://creativecommons.org/licenses/by/4.0/",
    "file": "LICENSE",
    "details": "DATA-LICENSE.md",
    "attribution": "Uttarakhand Atlas (swappy-ops/uttarakhand-atlas), CC BY 4.0",
    "geometry_attribution": "Boundary geometry OpenStreetMap contributors, ODbL (https://www.openstreetmap.org/copyright)",
}


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_csv(rel):
    with (ROOT / rel).open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        return reader.fieldnames, list(reader)


def dump_json(obj, path):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def commit_sha():
    try:
        return subprocess.check_output(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT,
                                       stderr=subprocess.DEVNULL, text=True).strip()
    except Exception:
        return None


def main():
    DATA.mkdir(exist_ok=True)
    generated = datetime.now(timezone.utc).replace(microsecond=0).isoformat()
    commit = commit_sha()
    layers = []
    bundle_layers = {}

    for name, src, geom, lic in CORE_LAYERS + EXTRA_LAYERS:
        fields, rows = read_csv(src)
        csv_out = DATA / f"{name}.csv"
        json_out = DATA / f"{name}.json"
        shutil.copyfile(ROOT / src, csv_out)
        dump_json(rows, json_out)
        layers.append({
            "name": name,
            "csv": f"data/{name}.csv",
            "json": f"data/{name}.json",
            "rows": len(rows),
            "fields": fields,
            "geometry": geom,
            "license": lic,
            "sha256_csv": sha256(csv_out),
            "sha256_json": sha256(json_out),
            "in_bundle": name in {c[0] for c in CORE_LAYERS},
            "note": ("Includes owner contact fields published in the upstream source; "
                     "handle personal data under applicable privacy law."
                     if name == "accommodation" else ""),
        })
        if name in {c[0] for c in CORE_LAYERS}:
            bundle_layers[name] = rows

    # OSM boundary geometry (ODbL) stays a separate, clearly attributed endpoint.
    boundary_out = DATA / f"{GEOMETRY[0]}.json"
    shutil.copyfile(ROOT / GEOMETRY[1], boundary_out)

    blank_counts = {}
    for layer in layers:
        rows = json.loads((ROOT / layer["json"]).read_text(encoding="utf-8"))
        lat_key = next((k for k in ("latitude", "lat") if k in rows[0]), None) if rows else None
        lon_key = next((k for k in ("longitude", "lon") if k in rows[0]), None) if rows else None
        if lat_key and lon_key:
            blank_counts[layer["name"]] = sum(
                1 for r in rows if not (r[lat_key].strip() and r[lon_key].strip()))
    core_blank = sum(v for k, v in blank_counts.items()
                     if k in {c[0] for c in CORE_LAYERS})
    source_rows = read_csv("research/sources/phase-2-source-register.csv")[1]

    counts = {l["name"]: l["rows"] for l in layers}

    bundle = {
        "dataset": "Uttarakhand Atlas",
        "version": VERSION,
        "generated": generated,
        "source_commit": commit,
        "base_url": BASE_URL,
        "crs": "EPSG:4326 (WGS84), decimal degrees",
        "license": LICENSE_BLOCK,
        "notice": ("Research dataset, not an official guide. Blank coordinates are deliberate; "
                   "no coordinate was invented, interpolated or substituted with a district HQ. "
                   "Verify operational status and dates with the cited source before relying on them."),
        "counts": {k.replace("-", "_"): counts[k] for k in bundle_layers},
        "layers": {k.replace("-", "_"): v for k, v in bundle_layers.items()},
    }
    bundle_out = DATA / "uttarakhand-atlas.json"
    dump_json(bundle, bundle_out)

    manifest = {
        "dataset": "Uttarakhand Atlas",
        "version": VERSION,
        "generated": generated,
        "source_commit": commit,
        "base_url": BASE_URL,
        "crs": "EPSG:4326 (WGS84), decimal degrees",
        "license": LICENSE_BLOCK,
        "notice": bundle["notice"],
        "bundle": {
            "url": "data/uttarakhand-atlas.json",
            "sha256": sha256(bundle_out),
            "bytes": bundle_out.stat().st_size,
            "layers": list(bundle["layers"].keys()),
        },
        "counts": counts,
        "blank_coordinates": {
            "by_layer": blank_counts,
            "core_total": core_blank,
            "policy": "Blank means no verified coordinate in the source register. Never guessed.",
        },
        "sources": {
            "register": "research/sources/phase-2-source-register.csv",
            "rows": len(source_rows),
            "data_dictionary": "research/schema/data-dictionary.md",
        },
        "layers": layers,
        "geometry": {
            "name": GEOMETRY[0],
            "url": f"data/{GEOMETRY[0]}.json",
            "source": json.loads(boundary_out.read_text(encoding="utf-8")).get("source"),
            "license": GEOMETRY[3],
            "sha256": sha256(boundary_out),
            "bytes": boundary_out.stat().st_size,
        },
    }
    dump_json(manifest, DATA / "index.json")

    # DATA.md: generated endpoint guide; relative links work on GitHub and GitHub Pages.
    md = [
        "# Uttarakhand Atlas — Public Data",
        "",
        f"Version {VERSION} · generated {generated}"
        + (f" · source commit `{commit}`" if commit else "") + ".",
        "",
        "Machine-readable, CORS-enabled (`Access-Control-Allow-Origin: *`) endpoints on GitHub Pages.",
        "Every count and checksum below is derived from the dataset at build time by "
        "`research/qa/build_public_data.py`.",
        "",
        "## Canonical endpoints",
        "",
        "| Endpoint | Format | Rows | SHA-256 |",
        "| --- | --- | ---: | --- |",
        f"| [`data/uttarakhand-atlas.json`](data/uttarakhand-atlas.json) | JSON bundle (core layers) | "
        f"{sum(v for k, v in counts.items() if k != 'accommodation')} | "
        f"`{manifest['bundle']['sha256']}` |",
        f"| [`data/index.json`](data/index.json) | JSON manifest | 1 | see below |",
    ]
    for l in layers:
        md.append(f"| [`{l['csv']}`]({l['csv']}) / [`{l['json']}`]({l['json']}) | CSV + JSON | "
                  f"{l['rows']} | CSV `{l['sha256_csv'][:16]}…` · JSON `{l['sha256_json'][:16]}…` |")
    md += [
        f"| [`{manifest['geometry']['url']}`]({manifest['geometry']['url']}) | "
        f"State + district outline (ODbL) | 13 districts | `{manifest['geometry']['sha256'][:16]}…` |",
        "",
        "Full SHA-256 digests are in `data/index.json`.",
        "",
        "## Quick start",
        "",
        "```bash",
        f"curl -s {BASE_URL}data/uttarakhand-atlas.json | python -m json.tool | head -40",
        f"curl -s {BASE_URL}data/activities.csv -o activities.csv",
        "```",
        "",
        "```js",
        "const r = await fetch('https://swappy-ops.github.io/uttarakhand-atlas/data/uttarakhand-atlas.json');",
        "const atlas = await r.json();",
        "console.log(atlas.layers.activities.length, atlas.counts);",
        "```",
        "",
        "```python",
        "import pandas as pd",
        f"activities = pd.read_csv('{BASE_URL}data/activities.csv')",
        "```",
        "",
        "The bundle's `layers` object holds arrays of flat CSV-equivalent rows (all values strings; "
        "empty string means unknown). Use `data/index.json` to discover endpoints and verify checksums.",
        "",
        "## Schema, provenance and quality",
        "",
        f"- [Data dictionary](research/schema/data-dictionary.md): fields, controlled vocabularies, ID formats, join keys.",
        f"- [Source register](research/sources/phase-2-source-register.csv): {len(source_rows)} registered URLs with tiers.",
        "- [Verification report](final/FINAL_VERIFICATION_REPORT.md) and [final QA gate](final/FINAL_QA_RESULTS.md).",
        f"- Blank coordinates: {core_blank} across the core layers "
        + ", ".join(f"{k} {v}" for k, v in blank_counts.items() if v) + ". "
        "Blank means no verified source coordinate; none was invented or substituted with a district HQ.",
        "- CRS: WGS84 (EPSG:4326), decimal degrees. Protected areas are POINT centroids, not polygons.",
        "",
        "## License and attribution",
        "",
        "Original research, compiled tables and documentation: [CC BY 4.0](LICENSE). "
        "See [DATA-LICENSE.md](DATA-LICENSE.md) for the split between the compilation, "
        "OpenStreetMap-derived boundary geometry (ODbL) and upstream third-party sources. "
        "Attribution: `Uttarakhand Atlas (swappy-ops/uttarakhand-atlas), CC BY 4.0; "
        "boundary geometry OpenStreetMap contributors, ODbL`.",
        "",
        "## Caveats",
        "",
        "- Research-only dataset, provided as-is with no warranty. Operating status, prices, "
        "safari zones and event dates change; verify against the cited source before use.",
        "- `data/accommodation.csv` / `.json` reproduce owner contact fields from the upstream "
        "sources; handle personal data in line with applicable privacy law.",
        "- Sensitive wildlife sites use deliberately coarsened coordinates (`COARSE`); "
        "do not publish finer locations for those records.",
        "",
    ]
    (ROOT / "DATA.md").write_text("\n".join(md), encoding="utf-8")
    print(f"wrote data/ ({len(layers)} layers + bundle + manifest), DATA.md; "
          f"core rows={sum(v for k, v in counts.items() if k != 'accommodation')}, "
          f"blank={core_blank}")


if __name__ == "__main__":
    main()
