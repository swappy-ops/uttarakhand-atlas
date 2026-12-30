# Data license and reuse terms

Uttarakhand Atlas is published as a public, reusable research dataset. The [LICENSE](LICENSE) file contains the Creative Commons Attribution 4.0 International (CC BY 4.0) legal text. It applies to the original research, compiled tables, generated `data/` endpoints, documentation and code created for this project, subject to the carve-outs below.

## What you may do

Under CC BY 4.0 you may copy, redistribute, remix, and build commercial or non-commercial products from the dataset, provided you give attribution, indicate changes, and include a link to the license. No permission request or API key is needed. The endpoints on `https://swappy-ops.github.io/uttarakhand-atlas/data/` send `Access-Control-Allow-Origin: *`.

**Suggested attribution**

> Uttarakhand Atlas (swappy-ops/uttarakhand-atlas), CC BY 4.0; boundary geometry OpenStreetMap contributors, ODbL.

## Material not covered by CC BY 4.0

- **Boundary geometry** (`data/boundaries.json`, and any map rendering derived from it): © OpenStreetMap contributors, licensed under the [Open Database License (ODbL)](https://opendatacommons.org/licenses/odbl/). Share-alike and attribution obligations apply to any adaptation of the geometry. Source and attribution are recorded in `research/qa/boundaries.json` and in `research/qa/fetch_boundaries.py`.
- **Basemap tiles on `qa-map.html`**: © Esri, HERE, Garmin, FAO, NOAA, USGS, OpenStreetMap contributors; subject to the tile provider's terms, not this license.
- **Upstream third-party sources**: each row cites its evidence in the [source register](research/sources/phase-2-source-register.csv). Third-party text, photographs, logos and datasets remain under their own terms; CC BY 4.0 does not relicense material the project does not own. In particular, `research/accommodation/accommodation.csv` (also exposed at `data/accommodation.csv`) comes partly from the UTDB Uttarastays state registry and OpenStreetMap and includes owner contact fields; handle those fields under applicable privacy law and upstream terms.
- **Sensitive wildlife sites**: rows flagged `sensitive = TRUE` or `coordinates_precision = COARSE` carry deliberately blurred coordinates. Do not attempt to re-identify or publish exact locations for those records.

## Warranty and research status

Provided as-is, without warranty of any kind. This is a source-registered research compilation, not an official government listing or a live availability feed. Blank coordinates are intentional (no coordinate was invented, interpolated or substituted with a district HQ). Operating status, prices, permits and event dates change; verify with the cited primary source before relying on them for travel, safety or commercial decisions. See [FINAL-REPORT.md](FINAL-REPORT.md), [BLOCKERS.md](BLOCKERS.md) and [DECISIONS.md](DECISIONS.md) for known gaps and methodology.

## Reproducing the public endpoints

`python research/qa/build_public_data.py` rebuilds the `data/` directory and `DATA.md` from the verified CSVs, with derived counts and SHA-256 checksums in `data/index.json`.
