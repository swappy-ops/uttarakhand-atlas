# Rishikesh / Tapovan event digest - Phase 2

Source: `research/events/master.csv` (evt-garhwal + evt-kumaon), merged 2026-12-28.

## Matched settlements

Events whose `settlement` field exactly equals one of: Rishikesh, Tapovan, Lakshman Jhula, Swarg Ashram, Shivpuri, Muni Ki Reti (case-insensitive): **7 record(s), all `Rishikesh`**.

| event_id | event_name | settlement | venue | event_status | confidence | start_date | evidence_urls |
|---|---|---|---|---|---|---|---|
| EVT-DD-001 | International Yoga Festival 2027 | Rishikesh | Parmarth Niketan Ashram, Swargashram | UPCOMING | MEDIUM | 2027-03-09 | https://internationalyogafestival.org/event/international-yoga-festival-2027; https://internationalyogafestival.org/register/ |
| EVT-DD-004 | Ganga Aarti (Maha Ganga Aarti) at Triveni Ghat Rishikesh | Rishikesh | Triveni Ghat | RECURRING | LOW | (blank) | (none recorded) |
| EVT-DD-005 | Ganga Aarti at Parmarth Niketan Swargashram Rishikesh | Rishikesh | Parmarth Niketan ghat, Swargashram | RECURRING | MEDIUM | (blank) | https://internationalyogafestival.org/ |
| EVT-DD-012 | Himalayan Adventure Challenge Rishikesh | Rishikesh | Atali Ganga Race track | UNCONFIRMED | LOW | (blank) | (none recorded) |
| EVT-DD-013 | Ganga Sustainability Run Rishikesh | Rishikesh | Rishikesh (trail and road routes) | UNCONFIRMED | LOW | (blank) | (none recorded) |
| EVT-DD-019 | Uttarakhand Government Yoga Festival (state phase Rishikesh) | Rishikesh | (blank) | UNCONFIRMED | LOW | (blank) | (none recorded) |
| EVT-DD-020 | Parmarth Niketan New Year Spiritual Retreat | Rishikesh | Parmarth Niketan, Swargashram | UNCONFIRMED | LOW | (blank) | (none recorded) |

## Grouped by event_status

### UPCOMING (1)

- **EVT-DD-001 - International Yoga Festival 2027** (venue: Parmarth Niketan Ashram, Swargashram; confidence MEDIUM; start_date 2027-03-09)
  - notes: Tier 3 organiser source (D6 HIGH needs tier 1-2). Coordinates from OSM/Nominatim way Parmarth Niketan. OSM admin boundary places Swargashram in Yamkeshwar (Pauri Garhwal) while the organiser addresses it Rishikesh/Dehradun district - flagged for QA. 2026 edition ran 9-15 Mar 2026 (ANI). Separate state phase (UTDB/GMVN) claimed for 16-22 Mar 2027 is unconfirmed - see EVT-DD-019.
  - evidence: https://internationalyogafestival.org/event/international-yoga-festival-2027
  - evidence: https://internationalyogafestival.org/register/

### RECURRING (2)

- **EVT-DD-004 - Ganga Aarti (Maha Ganga Aarti) at Triveni Ghat Rishikesh** (venue: Triveni Ghat; confidence LOW; start_date blank)
  - notes: Projected from recurring-garhwal.csv. D6 LOW: single tier-7 travel-guidance source, no tier<=4 capture. Coordinates from Nominatim/OSM way Triveni Ghat. Daily evening timing follows sunset (seasonal).
  - evidence: (no http URL recorded on this row)
- **EVT-DD-005 - Ganga Aarti at Parmarth Niketan Swargashram Rishikesh** (venue: Parmarth Niketan ghat, Swargashram; confidence MEDIUM; start_date blank)
  - notes: Projected from recurring-garhwal.csv. D6 MEDIUM: tier-3 organiser source documents the daily evening aarti. Coordinates from Nominatim/OSM way Parmarth Niketan; OSM admin boundary places Swargashram in Yamkeshwar (Pauri Garhwal) while the organiser addresses Rishikesh/Dehradun - flagged for QA.
  - evidence: https://internationalyogafestival.org/

### UNCONFIRMED (4)

- **EVT-DD-012 - Himalayan Adventure Challenge Rishikesh** (venue: Atali Ganga Race track; confidence LOW; start_date blank)
  - notes: Projected from unconfirmed-garhwal.csv. D6 LOW: next edition unconfirmed, so last_confirmed_date and start/end dates are left empty. Venue from the cited organiser history; race track not geocoded (coordinates left empty). To confirm: Aqua Terra organiser announcement or registration page for the next edition
  - evidence: (no http URL recorded on this row)
- **EVT-DD-013 - Ganga Sustainability Run Rishikesh** (venue: Rishikesh (trail and road routes); confidence LOW; start_date blank)
  - notes: Projected from unconfirmed-garhwal.csv. D6 LOW: next edition unconfirmed, so last_confirmed_date and start/end dates are left empty. Exact routes and start point not published; coordinates left empty. To confirm: Organiser registration page or announcement for the 2027 edition
  - evidence: (no http URL recorded on this row)
- **EVT-DD-019 - Uttarakhand Government Yoga Festival (state phase Rishikesh)** (venue: blank; confidence LOW; start_date blank)
  - notes: Projected from unconfirmed-garhwal.csv. D6 LOW: next edition unconfirmed, so last_confirmed_date and start/end dates are left empty. Venue for the state phase not confirmed (claim only says it follows the IYF); coordinates left empty. To confirm: UTDB or GMVN official announcement of the 2027 state yoga festival dates
  - evidence: (no http URL recorded on this row)
- **EVT-DD-020 - Parmarth Niketan New Year Spiritual Retreat** (venue: Parmarth Niketan, Swargashram; confidence LOW; start_date blank)
  - notes: Projected from unconfirmed-garhwal.csv. D6 LOW: next edition unconfirmed, so last_confirmed_date and start/end dates are left empty. Coordinates from Nominatim/OSM Parmarth Niketan; dates only from an aggregated social listing. To confirm: Parmarth Niketan / internationalyogafestival.org event page for the retreat
  - evidence: (no http URL recorded on this row)

## Settlements in scope with no matching event record

No event record in `events/master.csv` carries the settlement `Tapovan`, `Lakshman Jhula`, `Swarg Ashram`, `Shivpuri`, `Muni Ki Reti`.

Nearest equivalents actually present in the source data (recorded, not inferred):

- **Swargashram** - not a `settlement` value, but it is the `venue` for EVT-DD-001 (International Yoga Festival 2027, venue "Parmarth Niketan Ashram, Swargashram"), EVT-DD-005 (Ganga Aarti at Parmarth Niketan Swargashram) and EVT-DD-020 (Parmarth Niketan New Year Spiritual Retreat); all three carry `settlement = Rishikesh`. The same spelling appears in `recurring-garhwal.csv` organiser_source for the Ganga Aarti row.
- **Phoolchatti (Rishikesh area)** - EVT-DD-002, 14th National Canoe Slalom Championship, settlement recorded as `Phoolchatti (Rishikesh area)` rather than `Rishikesh`.
- **Tapovan** - no event record. Tapovan appears only on the activities layer: `ACT-DD-WATER-004` (kayaking, settlement `Tapovan`) and `ACT-DD-LAND-001` notes (Jumpin Heights booking office at Tapovan, Rishikesh).
- **Shivpuri** - no event record. Shivpuri appears only on the activities layer as the put-in for `ACT-DD-WATER-001` (Shivpuri to Rishikesh rafting, 16 km).
- **Lakshman Jhula** and **Muni Ki Reti** - no record of either name anywhere in the Phase 2 source files (activities, wildlife or events). Not invented.

## Notes

- 14 event rows in master have a blank `settlement`; none of them name any of the in-scope settlements in `venue` either (they are Pauri/Tehri/Uttarkashi/Almora/Nainital fairs).
- Data-quality note: RESOLVED 2026-12-28. The notes field of EVT-DD-001 originally cross-referenced `EVT-DEH-019`, a stale prefix left over from the DEH -> DD re-key. The target row exists as `EVT-DD-019` (Uttarakhand Government Yoga Festival, state phase Rishikesh) and the reference was rewritten to it in evt-garhwal.csv, events/master.csv, events/master.json, this file and sources/conflicts.md. Verified: no `EVT-DEH-*` token remains anywhere under research/, and events/master.json still parses to 86 records.
- Coordinates are not duplicated here; see `events/master.csv` and `research/quality/missing-coordinates.csv` for blank-geometry rows.
