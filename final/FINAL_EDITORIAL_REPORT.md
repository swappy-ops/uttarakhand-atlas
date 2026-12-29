# Final Editorial Curation Report (QA3)

Updated 2026-12-29T16:07:20.

## Methodology

The comprehensive research inventory is preserved in full in the master CSVs; editorial selection is a separate, traceable layer (`curation_slot_rank` on activities, `editorial_featured` on operators, per-record reasons in `final/curation-decision-log.csv`).

Rules applied:
1. **Eligibility gate:** only OPERATIONAL or SEASONAL activities with MEDIUM/HIGH confidence and source tier <= 5. UNVERIFIED, PROPOSED, DISCONTINUED and LOW-confidence rows are never featured, so a tourism listing never implies current availability.
2. **Cap:** maximum two featured experiences per activity_category per editorial location (settlement, falling back to district). Original `location_name` is nearly unique (116 distinct over 133 rows), which would make that cap structurally toothless; settlement-level grouping makes it enforceable (D15).
3. **Saturation cap:** maximum four featured experiences per settlement overall, preventing one lake or park from dominating (7 rows removed by this rule).
4. **Ranking:** confidence, source tier, operational status, published safety rules, permit requirements, verification date and operator linkage; no sponsorship or payment consideration anywhere.
5. **Operators:** max two per location x activity type, confidence != LOW, score >= 20, and at least one substantive registration/certification/insurance evidence field or statutory authority status. Gap text ('not published', 'gap') is not counted as evidence.
6. **Exclusion register:** every non-selected record carries an explicit reason in `final/exclusion-register.csv`.

## Counts

- Activities: **63 selected / 133 total** (70 excluded).
- Operators: **12 selected / 29 total** (17 excluded).
- Slot ranks after curation: rank 0: 70, rank 1: 62, rank 2: 1.
- Zero featured skydiving claim; zero featured UNVERIFIED or PROPOSED activity.

## Representation

- Districts represented by featured activities: 10 of 13.
- Top districts by featured activities: Nainital (16), Dehradun (15), Pauri Garhwal (6), Rudraprayag (6), Tehri Garhwal (5), Uttarkashi (4).
- Top activity categories: wildlife_safari (12), white_water_rafting (5), rock_climbing (4), angling (4), camping (4), nature_walk (4), kayaking (3), rappelling (3).
- Locations with the most featured experiences: Rishikesh (4), Buranskhanda (4), Naukuchiatal (4), Bageshwar (4), Mohanchatti (3), Koti Colony (3), Khirsu (3), Charkhet (3).
- No district count was inflated to equalise representation; thin districts (Champawat, Udham Singh Nagar) remain thin.

## Exclusion breakdown

- operational status unverified; cannot imply availability: 52
- LOW confidence; insufficient independent evidence: 9
- not selected: 7
- status PROPOSED; not a current visitor experience: 2

## Traceability

- `final/curation-decision-log.csv` — every activity and operator, decision, slot and reason.
- `final/exclusion-register.csv` — all excluded records with explicit reasons.
- `final/editorial-methodology.md` — this document.
