# Final Geometry Report (QA1)

Updated 2026-12-28T16:51:03.

## Coverage

| Dataset | Total | With coordinates | Blank (deliberate) | Outside bbox |
|---|---|---|---|---|
| activities | 133 | 111 | 22 | 0 |
| protected_areas | 21 | 19 | 2 | 0 |
| facilities | 12 | 6 | 6 | 0 |
| events | 86 | 51 | 35 | 0 |
| **TOTAL** | **252** | **187** | **65** | **0** |

## Resolution accounting (QA1)

- **Original missing-coordinate count:** 65 rows in `research/quality/missing-coordinates.csv`.
- **Successfully resolved by QA1:** **0** (QA1 hung on a batched Overpass request and wrote no coordinates or provenance log; B10).
- **Rejected or corrected coordinates:** **0** (none submitted; the pre-existing 187 coordinates passed bbox, partial-pair and precision-metadata checks with 0 rejections).
- **Still-unresolved count:** **65** original work-list rows; 65 total deliberate blanks across the four master datasets (65 original rows = 22 activities + 35 events + 2 PAs + 6 facilities).
- Provenance log (`research/quality/geometry-fill-log.md`): **NOT WRITTEN (QA1 hung, B10; no unverified coordinate accepted)**.
- **Source URLs / endpoints used for newly filled rows:** none accepted without row-level provenance; the method order below is the documented protocol for the Phase 2 follow-up.

## Validation rules enforced

- Bounding box: latitude 27.0-31.5, longitude 77.5-81.5; 0 violations measured.
- No partial coordinate pairs (one of lat/lon filled, other blank): 0.
- No district-HQ substitution, no interpolation, no fabricated coordinates for valleys, routes, regions or district-wide events.
- Row-level provenance required for every newly filled coordinate (exact endpoint/URL in `geometry-fill-log.md`).
- Sensitive wildlife coordinates coarsened (D4); breeding/nest sites are not published.
- Protected areas: POINT centroids only; no official polygon exists in any open source (B4/B7).

## Resolution methods (ordered preference)

1. Overpass API mirrors (`overpass.private.coffee`, `maps.mail.ru`, `kumi.systems`, `overpass.osm.ch`; main endpoint returns 406).
2. OSM Nominatim once (Access denied from this network).
3. Wikidata / Wikipedia APIs.
4. Ramsar RIS, CZA and NTCA documents.
5. The record's own cited source URL.

## Feature categories affected

Blank coordinates concentrate in route/valley/district-wide events (Niti Valley Ultra, Maund Mela Aglar valley, Ramman, Bissu Mela), unmapped activity sites (Mohan Chatti jump zone, Mountain Magic Nainital, Patal Bhuvaneshwar caving), and unmapped facilities (Almora Mini Zoo, Chidiyapur, Corbett Interpretation Centre, Jolly Grant NEC, Sitabani Eco Zone).

## Still-unresolved records and reasons

QA1's row-level provenance log is pending; the authoritative unresolved list is `research/quality/missing-coordinates.csv` plus the blanks listed in the coverage table above. Do not claim 100% coverage: deliberate blanks remain for route/region events, non-existent skydiving dropzone and unmapped sites.

## Known limitations

- Nominatim is blocked and main Overpass returns 406 from this network; mirror coverage is uneven.
- No official PA boundary polygon is available in any open source (B7); 21 PA rows are POINT centroids with declared `geometry_source`.
- 7-decimal OSM node coordinates exceed the ~10 m source accuracy; retained as sourced and flagged INFO in the integrity audit (D13).
- District HQ points in `research/geo/districts.csv` are marked UNVERIFIED and are used only for reference, never as substitutes for record coordinates.
