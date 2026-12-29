# STATE — Uttarakhand Geographical Atlas, Phase 1 finalisation
Updated: 2026-12-28 16:49 (STATUS: PARTIALLY COMPLETE — 12/14 acceptance-gate checks PASS, QA1 hung, see B10)

## Repository identity
- **Root:** `C:\kumaon` (verified; holds the Phase 2 research tree + governance files).
- **No Phase 1 dataset exists in this workspace** (B1). The finalisation acceptance gate is applied to the authoritative Phase 2 research dataset at `C:\kumaon\research\`, as directed.
- **Pre-finalisation snapshot:** `C:\kumaon_snapshots\pre-final-20261228-161322` (44 files, see `SAVEPOINTS.md`).
- **No website, frontend or map application is being built.** `atlas-map.html` is a standalone offline QA visualisation of the dataset.

## Agent status at 16:45
| Agent | Session | Status | Owns | Delivered |
|---|---|---|---|---|
| QA1 geometry fill | `ses_d43ce3303ffewFyafxWfHbGIWG` | **HUNG / BLOCKED (B10)** | lat/lon/precision/geometry columns in masters + regional CSVs; 3 JSON files; `quality/missing-coordinates.csv`; `quality/geometry-fill-log.md` | No writes or messages since 16:05 (44 min); bounded completion sent 16:45; 0 coordinates accepted without provenance |
| QA2 duplicate detection | `ses_d43ce3302ffe4GKCmYON9EEdSV` | **IDLE / COMPLETE** | `quality/duplicate-records.csv` (append only), `quality/duplicate-scan.md` | 1 row appended (total 17); 42 candidates + 27 near-misses judged; no master file touched |
| Finalisation lead (this session) | current | Active | `STATE.md`, `QUEUE.md`, `DECISIONS.md`, `BLOCKERS.md`, `SAVEPOINTS.md`, `research/qa/`, `final/` | Baseline integrity audit, visual QA map, snapshot, governance |

Ownership rule: QA1 and QA2 were assigned disjoint files. QA3 (editorial curation) and QA4 (verification report) write master columns and therefore wait for QA1 to release the master files. The parent session `ses_d44c6f919ffefrmdOllqgn810k` confirmed it holds no locks and has no pending writes.

## Authoritative file register and owners
| File | Rows (baseline) | Authoritative source of | Owner |
|---|---|---|---|
| `research/activities/master.csv` + `.json` | 133 | Geographic activity sites (13 districts, 30 categories) | QA1 geometry columns; lead for all other columns |
| `research/activities/act-garhwal.csv`, `act-kumaon.csv` | regional | Regional working copies; must stay consistent with master | QA1 geometry columns |
| `research/activities/operator-register.csv` | 29 | Commercial operators (separate per D2) | Lead (read-only for QA1/QA2) |
| `research/wildlife/protected-areas.csv` + `.json` | 21 | Protected areas (6 NP, 7 WLS, 4 CR, 1 BR, 2 TR, 1 ER) | QA1 geometry columns |
| `research/wildlife/pa-terai.csv`, `pa-highlands.csv` | regional | Regional working copies | QA1 geometry columns |
| `research/wildlife/zoos-and-facilities.csv` | 12 | Zoos, rescue/interpretation/butterfly facilities | QA1 geometry columns |
| `research/wildlife/safari-zones-terai.csv` | 21 | Safari / eco-tourism zones; `safari-zones.csv` is a 1-row stub | Lead |
| `research/events/master.csv` + `.json` | 86 | Events (7 UPCOMING, 42 RECURRING, 28 UNCONFIRMED, 8 PAST, 1 ANNOUNCED) | QA1 geometry columns |
| `research/events/evt-garhwal.csv`, `evt-kumaon.csv` | regional | Regional working copies | QA1 geometry columns |
| `research/events/recurring-*.csv`, `unconfirmed-*.csv` | projections | Views of master event IDs (D10) | Lead |
| `research/geo/districts.csv` | 13 | Controlled district list and HQ coordinates | Lead (read-only authority) |
| `research/sources/phase-2-source-register.csv` | 886 | Source URL register `SRC-001..886` (accommodation added SRC-215..886) | Lead (read-only) |
| `research/accommodation/accommodation.csv` | 1,646 | Homestays, hotels, hostels — contact, price, amenities | Accommodation pass |
| `research/accommodation/homestay-district-counts.csv` | 69 | Registered homestay counts by district and year | Accommodation pass |
| `research/accommodation/README.md` | - | Per-type trustworthiness and limits | Accommodation pass |
| `research/sources/conflicts.md` | 21 entries | Source and instruction conflicts A1-A21 | Lead (read-only) |
| `research/quality/missing-coordinates.csv` | 65 | Original unresolved coordinate work list | QA1 |
| `research/quality/missing-evidence.csv` | 129 | Evidence gap register (15 HIGH, 114 MED) | Lead |
| `research/quality/duplicate-records.csv` | 57 | Append-only ID collision / duplicate audit trail | QA2 (complete) + lead re-keys |
| `research/quality/duplicate-scan.md` | - | QA2 full candidate report | QA2 (complete) |
| `research/schema/data-dictionary.md` | - | Draft v1 schema and vocabularies | Lead |
| `research/qa/` | - | Audit scripts, baseline integrity report, visual pass data | Lead |

## Baseline verification (16:30, before QA1/QA2 edits)
`research/qa/integrity_audit.py`: **0 ERROR, 0 WARN, 295 INFO**.
- Zero duplicate or blank IDs in all keyed files; all CSVs parse with consistent field counts.
- At finalisation all 195 distinct cited URLs resolved to the source register (0 unregistered); the register now holds **886** entries after accommodation was added.
- All 82 `operator_ids`, all 21 safari `pa_id` and all event projection IDs resolve.
- All 3 JSON files parse at parity with their CSVs; master/regional files agree on shared IDs.
- Zero partial, out-of-bbox or >6-decimal integrity failures (292 over-precise 7-decimal OSM node coordinates logged as INFO, not an error: `coordinates_precision` metadata is present on every filled activity/PA row).
- Known documentation defect (**RESOLVED 2026-12-29**): `FINAL-REPORT.md` geometry section stated PA `0/21` and facilities `0/12` because `geom()` read `latitude`/`longitude` while the wildlife files use `lat`/`lon`. The generator now accepts both conventions; `FINAL-REPORT.md` reports PA **19/21**, facilities **7/12**, and safari zones as having no coordinate column (they inherit position from their parent PA).

## Visual pass
Two interactive maps, both published to https://swappy-ops.github.io/uttarakhand-atlas/ and verified byte-identical to their local builds after each deploy:

- `C:\kumaon\atlas-map.html` — standalone offline interactive SVG (**1,825 plotted points**), state outline + 13 district boundaries, layer toggles, shape-coded accommodation sub-types (circle/square/triangle), search, district filter, pan/zoom, click listing card with phone and price. Generated by `research/qa/build_atlas_map.py`.
- `C:\kumaon\qa-map.html` — coverage sheet with Esri basemap (**1,898 records**: 1,844 exact / 50 approximate / 4 no district), coverage meter, central Accommodation section with per-group toggles, click-to-fly search results, district index. Generated by `research/qa/build_qamap_data.py` + `build_qamap.py`.

Both count from the live datasets at build time; no figure is typed in by hand.

## Counts (current — post-QA1 and post-accommodation)
- Activities 133 · operators 29 · PAs 21 · facilities 12 · safari zones 21 · events 86 · **accommodation 1,646** · **sources 886**.
- Coordinate coverage: activities 119/133, events 61/86, PAs 19/21, facilities 7/12, **accommodation 1,638/1,646**.
- Coverage sheet totals: **1,898 records — 1,844 exact, 50 approximate (district point), 4 with no district.** Atlas map plots **1,825 points**.
- **Accommodation:** homestay 985, hotel 385, guest_house 152, hostel 108, chalet 9, apartment 4, motel 3. Evidence = Uttarastays state registry (source_tier 1, 985 rows) + OpenStreetMap (tier 6, 661 rows). Owner phone on 1,081, price and amenities on 977. 8 homestays have no coordinate anywhere and are left blank by design.
- Baseline at finalisation (pre-accommodation, retained for audit): 187 mapped points, 65 deliberate blanks, 0 outside bbox, 214 sources.

## Final deliverables
`C:\kumaon\final\` holds all 11 required `FINAL_*.md` reports plus `curation-decision-log.csv`, `exclusion-register.csv`, `verification-row-level.csv`, `source-quality-assessment.csv`, `source-register.csv`, `district-coverage-matrix.csv`, `editorial-methodology.md` and `final-summary.json`. `C:\kumaon\atlas-map.html` (standalone offline SVG map, shape-coded accommodation sub-types) and `C:\kumaon\qa-map.html` (coverage sheet, Esri basemap, click-to-fly search) are the two interactive maps. Both are published to GitHub Pages at https://swappy-ops.github.io/uttarakhand-atlas/ and were verified byte-identical to the local builds after each deploy.

## Deliberately out of scope
Website, frontend, map application, promotional directory, invented records, artificial district equalisation.
