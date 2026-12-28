# Final Duplicate Resolution Report (QA2)

Updated 2026-12-28T16:51:03.

- Register: `research/quality/duplicate-records.csv` (append-only, **17** entries; 16 from Phase 2 merge + 1 from QA2).
- Full candidate report with reproducible scripts and scores: `research/quality/duplicate-scan.md`.

## Before / after record counts

| Dataset | Before | Merged / deleted | Re-keyed | After |
|---|---|---|---|---|
| Activities | 133 | 0 | 7 | 133 |
| Protected areas | 21 | 0 | 5 | 21 |
| Events | 88 (44 + 44 pre-reconciliation) | 1 (EVT-DD-014 tombstone, plus 5 orphan projections added) | 2 | 86 |
| Facilities | 12 | 0 | 0 | 12 |
| Safari zones | 21 | 0 | 0 | 21 |
| Operators | 29 | 0 | 0 | 29 |

## Confirmed duplicates (merged or deleted)

- `EVT-DD-014` / `EVT-NAI-010` (events): merged into EVT-NAI-010; EVT-DD-014 deleted from unconfirmed-garhwal.csv; survivor carries both regions' evidence

## ID namespace re-keys (same ID assigned by two parallel agents, distinct entities)

- `EVT-CHM-001` / `EVT-CHM-003` (events): cross-region id allocation collision: Gauchar Mela (garhwal) vs Nanda Devi Raj Jat (kumaon) both held EVT-CHM-001 -> re-keyed garhwal row to EVT-CHM-003
- `EVT-CHM-002` / `EVT-CHM-004` (events): cross-region id allocation collision: Ramman (garhwal) vs Nanda Devi Badi Jat (kumaon) both held EVT-CHM-002 -> re-keyed garhwal row to EVT-CHM-004
- `PA-NP-001` / `PA-NP-003` (wildlife): cross-region id allocation collision: Corbett NP (terai) vs Nanda Devi NP (highlands) both held PA-NP-001 -> re-keyed highlands row to PA-NP-003; terai kept IDs because safari-zones-terai.csv has 21 rows referencing them
- `PA-NP-002` / `PA-NP-004` (wildlife): collision: Rajaji NP (terai) vs Valley of Flowers NP (highlands) -> re-keyed highlands row to PA-NP-004
- `PA-WLS-001` / `PA-WLS-003` (wildlife): collision: Sonanadi WLS (terai) vs Govind Pashu Vihar WLS (highlands) -> re-keyed highlands row to PA-WLS-003
- `PA-WLS-002` / `PA-WLS-004` (wildlife): collision: Nandhaur WLS (terai) vs Kedarnath WLS (highlands) -> re-keyed highlands row to PA-WLS-004
- `PA-CR-001` / `PA-CR-004` (wildlife): collision: Asan CR (terai) vs Nainadevi Bird CR (highlands) -> re-keyed highlands row to PA-CR-004
- `ACT-PAU-CAMP-001` / `ACT-PAU-CAMP-002` (activities): cross-region id allocation collision: two agents both numbered Pauri/Rudraprayag from 001 -> re-keyed garhwal row to ACT-PAU-CAMP-002
- `ACT-PAU-LAND-001` / `ACT-PAU-LAND-003` (activities): cross-region id allocation collision: two agents both numbered Pauri/Rudraprayag from 001 -> re-keyed garhwal row to ACT-PAU-LAND-003
- `ACT-PAU-LAND-002` / `ACT-PAU-LAND-004` (activities): cross-region id allocation collision: two agents both numbered Pauri/Rudraprayag from 001 -> re-keyed garhwal row to ACT-PAU-LAND-004
- `ACT-PAU-WATER-001` / `ACT-PAU-WATER-002` (activities): cross-region id allocation collision: two agents both numbered Pauri/Rudraprayag from 001 -> re-keyed garhwal row to ACT-PAU-WATER-002
- `ACT-RPR-CAMP-001` / `ACT-RPR-CAMP-002` (activities): cross-region id allocation collision: two agents both numbered Pauri/Rudraprayag from 001 -> re-keyed garhwal row to ACT-RPR-CAMP-002
- `ACT-RPR-LAND-001` / `ACT-RPR-LAND-004` (activities): cross-region id allocation collision: two agents both numbered Pauri/Rudraprayag from 001 -> re-keyed garhwal row to ACT-RPR-LAND-004
- `ACT-RPR-WATER-001` / `ACT-RPR-WATER-003` (activities): cross-region id allocation collision: two agents both numbered Pauri/Rudraprayag from 001 -> re-keyed garhwal row to ACT-RPR-WATER-003

## Same physical place on multiple layers (probable duplicate / cross-layer view)

- `FAC-011` / `PA-CR-003` (wildlife): same physical place recorded on two layers: Sitabani Eco Tourism Zone (facility) and Sitabani Conservation Reserve (protected area). Decision D14: retain all three Sitabani layers with cross-references; render as one place with facility, safari-zone and legal-designation attributes.
- `FAC-011` / `SF-SITABANI-001` (wildlife): same physical place on two wildlife layers: facility record FAC-011 'Sitabani Eco Tourism Zone' and safari-zone record SF-SITABANI-001 'Sitabani Eco-tourism Zone' (zone of PA-CR-00. Decision D14: retain all three Sitabani layers with cross-references; render as one place with facility, safari-zone and legal-designation attributes.

## Similar names retained as distinct entities

- Nanda Devi Mela in Almora, Bageshwar, Nainital and Johar Valley: different events in different places.
- Jageshwar Shravani (Sawan) Mela vs Jageshwar Maha Shivratri Mela: same temple, different festivals.
- Corbett / Rajaji safari zones sharing park names: different zones, gates and seasons (21 distinct zone names).
- Govind NP / Govind WLS and Nanda Devi NP / Biosphere Reserve: separately notified, nested units in the official baseline.
- Operator-venue name identity (Mountain Magic, NIM, Hikers): D2 deliberate separation, linked via `operator_ids`.

## QA2 candidate statistics

- 42 programmatic candidates read in full: 40 rejected, 1 already-logged re-found, 1 newly logged.
- 27 near-misses (0.75-0.85 similarity band) + 13 event pairs read below band: all rejected as distinct entities.
- Class checks: 21 safari rows / 21 distinct zone names (no duplicate safari_id); all 29 operators carry `activity_ids` (none is a bare geography record); 0 exact-name/start-date/settlement duplicate keys across 86 events.
- No master data file was modified by QA2; all decisions are traceable in the append-only register and `duplicate-scan.md`.