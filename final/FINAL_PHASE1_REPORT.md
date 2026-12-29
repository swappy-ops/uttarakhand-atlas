# Final Phase 1 Report — Uttarakhand Geographical Atlas

Generated 2026-12-29T16:05:57. Repository root: `C:\kumaon`. Research-only phase; no website or frontend built.

## 1. Scope note (important)

No Phase 1 atlas dataset exists in this workspace (B1, D1, D11). This finalisation applied the Phase 1 acceptance gate to the authoritative Phase 2 research dataset at `C:\kumaon\research\`, which covers all 13 Uttarakhand districts. No Phase 1 data was invented. Atlas integration against an absent Phase 1 entity store remains unresolved.

## 2. What was completed

- QA2 duplicate detection reconciled (17 append-only register rows, 42 candidates + 27 near-misses judged).
- QA3 editorial curation: 63 activities and 12 operators selected from 133 activity records and 29 operators; every decision logged with a reason; inventory preserved.
- QA4 verification: 273 row-level records classified into the 10 explicit statuses; source-quality assessment over 886 URLs.
- Cross-district coverage audit across all 13 districts; automated integrity audit (0 ERROR, 0 WARN, 295 INFO).
- Standalone offline interactive visual QA map (`atlas-map.html`) and complete final documentation directory (`final/`).
- Pre-finalisation snapshot and final savepoint recorded in `SAVEPOINTS.md`.

## 3. Actual counts

- Activity locations **133** (13/13 districts, 30 categories; OPERATIONAL 65, SEASONAL 14, UNVERIFIED 52, PROPOSED 2).
- Operators **29** · Protected areas **21** (6 NP, 7 WLS, 4 CR, 1 BR, 2 TR, 1 ER) · Facilities **12** · Safari zones **21** · Events **86** · Sources **886**.
- Coordinates: activities 119/133, PAs 19/21, facilities 7/12, events 61/86 (**206/252**, 46 deliberate blanks, 0 outside bbox).
- Duplicates: 57 register entries (14 re-keys, 1 merge, 2 two-layer); 42 candidates + 27 near-misses examined.
- Curation: 63 selected / 70 excluded activities; 12 selected / 17 excluded operators.
- Verification status distribution: DISCOVERED_UNVERIFIED 102, SEASONAL 58, VERIFIED 52, UNRESOLVED 34, OFFICIAL_LISTING 18, INDEPENDENTLY_CORROBORATED 6, PROPOSED 2, ANNOUNCED 1.

## 4. What changed

- 1 new duplicate pair logged (`FAC-011`/`SF-SITABANI-001`), Sitabani three-layer decision D14.
- `curation_slot_rank` and `editorial_featured` recomputed conservatively; 7 rows dropped by the 4-per-settlement saturation cap.
- `FINAL-REPORT.md` geometry errors corrected (PA 19/21, facilities 6/12, not 0/21 and 0/12).
- 14 governance decisions (D1-D14) and 10 blockers (B1-B10); full changelog in `final/FINAL_CHANGELOG.md`.

## 5. What was validated

- **14 of 14 acceptance-gate checks PASS**; 1 PARTIAL (QA1 coordinate enrichment). See `final/FINAL_QA_RESULTS.md`.
- 0 duplicate/blank IDs, 0 broken foreign keys, 0 broken JSON, 0 out-of-bbox coordinates, 0 unregistered cited URLs, master/regional consistency.

## 6. What remains unresolved

- **QA1 geometry enrichment (PARTIAL):** the QA1 subagent hung on a batched Overpass query at 16:05 with no writes or provenance log through 16:55 (B10). The original 65 blank-coordinate rows remain honestly blank; no coordinates were fabricated. `geometry-fill-log.md` is not present.
- Phase 1 dataset absent (B1), official PA polygons unavailable (B4/B7), unreachable official sites (B6), 129 missing-evidence rows, 41 date-unconfirmed recurring events, and district content gaps in `FINAL_KNOWN_GAPS.md`.

## 7. Verified versus merely discovered

- **VERIFIED / OFFICIAL_LISTING / INDEPENDENTLY_CORROBORATED:** 76 of 273 rows.
- **SEASONAL:** 58; **PROPOSED:** 2; **ANNOUNCED:** 1.
- **DISCOVERED_UNVERIFIED / UNRESOLVED:** 136 of 273 rows. These are discovery leads, not verified services or confirmed future events.

## 8. Datasets ready for future mapping

- **Ready with quality caveats:** 1,825 mapped points (activities, events, protected-area centroids, facilities and accommodation), 13-district controlled geography, 886-source register, 21 safari zones with official season/gate/tariff notes, 21 protected-area legal designations from the official forest.uk.gov.in baseline.
- **Not ready as polygons:** protected-area boundaries (POINT centroids only, B7); routes and valleys (no line geometry).

## 9. Datasets needing field verification

- All 52 UNVERIFIED activities, 10 OPERATIONAL claims on weak sources, 6 OPERATIONAL/LOW rows, 2 PROPOSED rows, 41 recurring events without a confirmed next date, 8 PAST-only events, existence-only event leads, and all commercial operators lacking registration/certification/insurance evidence.

## 10. Legal and licensing restrictions

- OSM-derived geometry/names: ODbL 1.0 with attribution. Government/NTCA pages: cite issuing authority; no blanket open licence. Commercial pages: factual attribution only, no text/image republication. WDPA polygons: non-commercial gated licence, excluded. Sensitive wildlife coordinates coarsened; no breeding or nest locations published (D4).

## 11. Known technical limitations

- Nominatim blocked and main Overpass returns 406 from this network; mirror-dependent enrichment (B6).
- In-app browser screenshot capture times out on `atlas-map.html`; static JS check and DOM inspect passed (B9).
- 7-decimal OSM node coordinates over-state ~10 m source accuracy (D13).
- Duplicate-name caveats resolved per D7/D14; Sitabani remains three cross-referenced layers.
