# Uttarakhand Atlas — Public Data

Version 1.0 · generated 2026-12-30T03:06:05+00:00 · source commit `29fa09f`.

Machine-readable, CORS-enabled (`Access-Control-Allow-Origin: *`) endpoints on GitHub Pages.
Every count and checksum below is derived from the dataset at build time by `research/qa/build_public_data.py`.

## Canonical endpoints

| Endpoint | Format | Rows | SHA-256 |
| --- | --- | ---: | --- |
| [`data/uttarakhand-atlas.json`](data/uttarakhand-atlas.json) | JSON bundle (core layers) | 315 | `96adf0e709b9f8283cec08aac685f211585a8f9e02c2cc3667464cf00402a81d` |
| [`data/index.json`](data/index.json) | JSON manifest | 1 | see below |
| [`data/activities.csv`](data/activities.csv) / [`data/activities.json`](data/activities.json) | CSV + JSON | 133 | CSV `f1901a7a2c0cbc0a…` · JSON `c03ac70d3f538ce8…` |
| [`data/operators.csv`](data/operators.csv) / [`data/operators.json`](data/operators.json) | CSV + JSON | 29 | CSV `e611e65211b0e709…` · JSON `394801a13467f85f…` |
| [`data/protected-areas.csv`](data/protected-areas.csv) / [`data/protected-areas.json`](data/protected-areas.json) | CSV + JSON | 21 | CSV `28fe023e6eba7cc1…` · JSON `4500f0705222119e…` |
| [`data/facilities.csv`](data/facilities.csv) / [`data/facilities.json`](data/facilities.json) | CSV + JSON | 12 | CSV `c4b738ff3bc67390…` · JSON `2785d11463473ba2…` |
| [`data/safari-zones.csv`](data/safari-zones.csv) / [`data/safari-zones.json`](data/safari-zones.json) | CSV + JSON | 21 | CSV `cc78fdb8ad21d8dd…` · JSON `77c2ef725f778b3e…` |
| [`data/events.csv`](data/events.csv) / [`data/events.json`](data/events.json) | CSV + JSON | 86 | CSV `3583a3620234f59c…` · JSON `918ceb369e73576c…` |
| [`data/districts.csv`](data/districts.csv) / [`data/districts.json`](data/districts.json) | CSV + JSON | 13 | CSV `24e8eb4d5796cc6d…` · JSON `cf1004f1059f5238…` |
| [`data/accommodation.csv`](data/accommodation.csv) / [`data/accommodation.json`](data/accommodation.json) | CSV + JSON | 1646 | CSV `a1b6e02bba09f2f9…` · JSON `b336d9543df0eef9…` |
| [`data/boundaries.json`](data/boundaries.json) | State + district outline (ODbL) | 13 districts | `85024a571d84e3ed…` |

Full SHA-256 digests are in `data/index.json`.

## Quick start

```bash
curl -s https://swappy-ops.github.io/uttarakhand-atlas/data/uttarakhand-atlas.json | python -m json.tool | head -40
curl -s https://swappy-ops.github.io/uttarakhand-atlas/data/activities.csv -o activities.csv
```

```js
const r = await fetch('https://swappy-ops.github.io/uttarakhand-atlas/data/uttarakhand-atlas.json');
const atlas = await r.json();
console.log(atlas.layers.activities.length, atlas.counts);
```

```python
import pandas as pd
activities = pd.read_csv('https://swappy-ops.github.io/uttarakhand-atlas/data/activities.csv')
```

The bundle's `layers` object holds arrays of flat CSV-equivalent rows (all values strings; empty string means unknown). Use `data/index.json` to discover endpoints and verify checksums.

## Schema, provenance and quality

- [Data dictionary](research/schema/data-dictionary.md): fields, controlled vocabularies, ID formats, join keys.
- [Source register](research/sources/phase-2-source-register.csv): 886 registered URLs with tiers.
- [Verification report](final/FINAL_VERIFICATION_REPORT.md) and [final QA gate](final/FINAL_QA_RESULTS.md).
- Blank coordinates: 46 across the core layers activities 14, protected-areas 2, facilities 5, events 25, accommodation 8. Blank means no verified source coordinate; none was invented or substituted with a district HQ.
- CRS: WGS84 (EPSG:4326), decimal degrees. Protected areas are POINT centroids, not polygons.

## License and attribution

Original research, compiled tables and documentation: [CC BY 4.0](LICENSE). See [DATA-LICENSE.md](DATA-LICENSE.md) for the split between the compilation, OpenStreetMap-derived boundary geometry (ODbL) and upstream third-party sources. Attribution: `Uttarakhand Atlas (swappy-ops/uttarakhand-atlas), CC BY 4.0; boundary geometry OpenStreetMap contributors, ODbL`.

## Caveats

- Research-only dataset, provided as-is with no warranty. Operating status, prices, safari zones and event dates change; verify against the cited source before use.
- `data/accommodation.csv` / `.json` reproduce owner contact fields from the upstream sources; handle personal data in line with applicable privacy law.
- Sensitive wildlife sites use deliberately coarsened coordinates (`COARSE`); do not publish finer locations for those records.
