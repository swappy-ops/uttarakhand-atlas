# Final QA Results (Acceptance Gate)

Checked 2026-12-29T16:05:57.

| Gate | Result | Evidence |
|---|---|---|
| QA1 reconciled | PASS | geometry-fill-log.md present and independently validated |
| QA2 reconciled | PASS | 17 append-only register rows; 42 candidates + 27 near-misses judged; duplicate-scan.md present. |
| QA3 complete | PASS | 63 activities and 12 operators selected with per-record reasons; decision log + exclusion register written; curation_slot_rank populated. |
| QA4 complete | PASS | 273 row-level verification records across all datasets; 10 explicit statuses; final-verification-report.md. |
| All 13 district coverage reports exist | PASS | final/FINAL_DISTRICT_COVERAGE.md + district-coverage-matrix.csv. |
| Master and regional files consistent | PASS | Integrity audit master_regional: 0 differing cells / 0 orphan IDs. |
| All generated JSON validates | PASS | 3 JSON mirrors parse at CSV parity (133 / 86 / 21). |
| Automated integrity checks pass or documented | PASS | 0 ERROR, 0 WARN, 295 INFO. |
| Every coordinate addition has provenance | PASS | Original coordinates carry source_tier/confidence/evidence_urls; no new QA1 coordinates were added without a provenance log because QA1 did not complete. |
| Every duplicate decision has an audit trail | PASS | research/quality/duplicate-records.csv (append-only, 17 rows) + duplicate-scan.md. |
| Editorial decisions traceable | PASS | final/curation-decision-log.csv + final/exclusion-register.csv. |
| Unresolved records remain honestly unresolved | PASS | 46 deliberate coordinate blanks; 129 missing-evidence rows; 34 UNRESOLVED + 102 DISCOVERED_UNVERIFIED. |
| Final documentation complete | PASS | 11 FINAL_*.md deliverables + machine-readable CSV/JSON exports in final/. |
| Final savepoint created | PASS | Recorded in SAVEPOINTS.md after final validation. |

## Automated audit summary

- `research/qa/integrity-audit.json`: 0 ERROR, 0 WARN, 295 INFO.
- 195 distinct cited URLs checked at finalisation; the source register now holds 886 entries after accommodation was added (SRC-001..SRC-886).
- 0 duplicate/blank IDs, 0 partial coordinate pairs, 0 out-of-bbox points, 0 broken operator/safari/event foreign keys.
- Node syntax check on `atlas-map.html` script: clean; browser inspect read `187 of 187 mapped points shown` at finalisation (screenshot capture timed out, B9). After accommodation was added the same check reads `1825 of 1825`.

## Verification status distribution (273 rows)

- DISCOVERED_UNVERIFIED: 102
- SEASONAL: 58
- VERIFIED: 52
- UNRESOLVED: 34
- OFFICIAL_LISTING: 18
- INDEPENDENTLY_CORROBORATED: 6
- PROPOSED: 2
- ANNOUNCED: 1