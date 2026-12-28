# Event district coverage - Phase 2

Source: `research/events/master.csv` (evt-garhwal + evt-kumaon), merged 2026-12-28.

Districts are the 13 canonical districts from `research/geo/districts.csv`; rows whose `district` is blank in the source get their own line so the TOTAL reconciles with the master row count.

| district_code | district | master_rows | upcoming_confirmed | recurring | past | unconfirmed_only | rows_missing_coordinates |
|---|---|---|---|---|---|---|---|
| DD | Dehradun | 20 | 3 | 6 | 0 | 11 | 11 |
| HAR | Haridwar | 4 | 1 | 2 | 0 | 1 | 2 |
| TGH | Tehri Garhwal | 4 | 0 | 2 | 0 | 2 | 1 |
| UKT | Uttarkashi | 5 | 0 | 1 | 0 | 4 | 3 |
| CHM | Chamoli | 4 | 0 | 2 | 1 | 0 | 2 |
| PAU | Pauri Garhwal | 4 | 0 | 3 | 0 | 1 | 3 |
| RPR | Rudraprayag | 1 | 0 | 0 | 0 | 1 | 0 |
| NAI | Nainital | 12 | 3 | 5 | 3 | 1 | 2 |
| ALM | Almora | 13 | 0 | 9 | 1 | 3 | 5 |
| PID | Pithoragarh | 5 | 0 | 3 | 2 | 0 | 2 |
| BGS | Bageshwar | 4 | 0 | 3 | 1 | 0 | 0 |
| CPW | Champawat | 2 | 0 | 2 | 0 | 0 | 0 |
| USN | Udham Singh Nagar | 5 | 0 | 4 | 0 | 1 | 1 |
| (none) | (district blank in source) | 3 | 0 | 0 | 0 | 3 | 3 |
| TOTAL | All districts | 86 | 7 | 42 | 8 | 28 | 35 |


## Status composition of events/master.csv

| event_status | rows |
|---|---|
| ANNOUNCED | 1 |
| PAST | 8 |
| RECURRING | 42 |
| UNCONFIRMED | 28 |
| UPCOMING | 7 |
| TOTAL | 86 |


## Projections

- `recurring-garhwal.csv` + `recurring-kumaon.csv` are a PROJECTION of master rows: same `event_id`s, so they are counted as distinct `event_id`s, not file rows (49 distinct `event_id`s across 49 file rows).
- `unconfirmed-garhwal.csv` + `unconfirmed-kumaon.csv` are likewise a PROJECTION (63 distinct `event_id`s across 63 file rows).
- Every recurring `event_id` resolves to a master row. Unconfirmed `event_id`s that do not: none.
- `upcoming_confirmed` counts `event_status = UPCOMING` rows with a non-empty `start_date` (per spec D and DECISIONS D5).
- `recurring` counts RECURRING / CONFIRMED_RECURRING / RECURRING_TBC; `unconfirmed_only` counts `event_status = UNCONFIRMED`.
