# Activity district coverage - Phase 2

Source: `research/activities/master.csv` (act-garhwal + act-kumaon). District list = the 13 canonical districts in `research/geo/districts.csv`.

`distinct_activity_types` counts distinct `activity_category` values. The four operating-status columns are exhaustive for this dataset (no other status values occur). The TOTAL row is the arithmetic sum of the district rows, so `distinct_activity_types` there sums per-district counts and is not the statewide distinct count (30 activity types exist in the controlled vocabulary).

| district_code | district | division | activity_rows | distinct_activity_types | operational | seasonal | unverified | proposed | rows_missing_coordinates |
|---|---|---|---|---|---|---|---|---|---|
| DD | Dehradun | Garhwal | 26 | 18 | 17 | 5 | 3 | 1 | 4 |
| HAR | Haridwar | Garhwal | 3 | 2 | 1 | 1 | 1 | 0 | 1 |
| TGH | Tehri Garhwal | Garhwal | 9 | 9 | 6 | 1 | 2 | 0 | 0 |
| UKT | Uttarkashi | Garhwal | 5 | 5 | 3 | 2 | 0 | 0 | 0 |
| CHM | Chamoli | Garhwal | 4 | 4 | 0 | 3 | 1 | 0 | 0 |
| PAU | Pauri Garhwal | Garhwal | 12 | 8 | 5 | 1 | 6 | 0 | 2 |
| RPR | Rudraprayag | Garhwal | 10 | 8 | 5 | 1 | 4 | 0 | 1 |
| NAI | Nainital | Kumaon | 33 | 18 | 18 | 0 | 14 | 1 | 9 |
| ALM | Almora | Kumaon | 4 | 3 | 0 | 0 | 4 | 0 | 0 |
| PID | Pithoragarh | Kumaon | 7 | 6 | 4 | 0 | 3 | 0 | 1 |
| BGS | Bageshwar | Kumaon | 9 | 7 | 6 | 0 | 3 | 0 | 0 |
| CPW | Champawat | Kumaon | 5 | 3 | 0 | 0 | 5 | 0 | 2 |
| USN | Udham Singh Nagar | Kumaon | 6 | 5 | 0 | 0 | 6 | 0 | 2 |
| TOTAL | All 13 districts | - | 133 | 96 | 65 | 14 | 52 | 2 | 22 |


Rows with blank latitude or longitude are listed in `research/quality/missing-coordinates.csv`.
