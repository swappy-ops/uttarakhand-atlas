# Final Changelog

Generated 2026-12-28T16:51:14.

## Pre-finalisation baseline (snapshot 2026-12-28 16:13:22)

- `C:\kumaon_snapshots\pre-final-20261228-161322`: 44 files; 133 activities, 29 operators, 21 PAs, 12 facilities, 21 safari zones, 86 events, 214 sources, 16 duplicate-register rows.
- Removed runaway in-repo `_snapshots` recursion (17,278 duplicate files / 459 MB; no original data lost).

## QA2 duplicate detection (completed 16:13)

- Appended 1 row to `research/quality/duplicate-records.csv` (`FAC-011` / `SF-SITABANI-001`), total 16 -> 17; all original rows preserved.
- Added `research/quality/duplicate-scan.md` with reproducible script, 42 candidates and 27 near-misses.

## Finalisation scripts and artefacts (16:07-16:55)

- `research/qa/extract_visual.py`, `build_visual.py`, `build_atlas_map.py` -> standalone offline interactive `atlas-map.html`.
- `research/qa/integrity_audit.py` -> `integrity-audit.json` / `.md` (0 ERROR, 0 WARN).
- `research/qa/qa3_curation.py` -> `final/curation-decision-log.csv`, `final/exclusion-register.csv`; `--apply` populates `curation_slot_rank` / `editorial_featured` and regenerates `activities/master.json`.
- `research/qa/qa4_verification.py` -> `final/verification-row-level.csv`, `final/source-quality-assessment.csv`, `final/FINAL_VERIFICATION_REPORT.md`.
- `research/qa/qa6_district_coverage.py` -> `final/FINAL_DISTRICT_COVERAGE.md`, `final/district-coverage-matrix.csv`, `final/FINAL_KNOWN_GAPS.md`.
- `research/qa/build_final_docs.py` -> data dictionary, source register, duplicate, editorial and geometry reports.
- Governance updated: `STATE.md`, `QUEUE.md`, `DECISIONS.md` (D11-D15), `BLOCKERS.md` (B9), `SAVEPOINTS.md`.

## Corrections to earlier deliverables

- `FINAL-REPORT.md` claimed PA 0/21 and facilities 0/12 with coordinates; actual pre-QA1 values were PA 19/21 and facilities 6/12. Corrected in `FINAL_GEOMETRY_REPORT.md` and `FINAL_PHASE1_REPORT.md`.
- `FINAL-REPORT.md` contained two unformatted `%d` placeholders in its geometry section; replaced by measured figures.
- Editorial location key clarified to settlement-level grouping (D15) so the max-two cap is enforceable.
- 7-decimal OSM coordinates recorded as INFO (D13), not integrity errors.

## QA1 geometry status

- QA1 agent (`ses_d43ce3303ffewFyafxWfHbGIWG`) issued a batched Overpass query at 16:05 and produced no messages or file writes in the following 50 minutes; bounded-completion instruction sent at 16:45. No new coordinates were accepted without a provenance log; baseline geometry remains intact. See `BLOCKERS.md` B10 and `FINAL_QA_RESULTS.md`.