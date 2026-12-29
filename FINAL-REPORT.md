# Phase 2 Final Report — Uttarakhand Outdoor Activities, Wildlife and Events
Generated 2026-12-28. Research-only phase; no website, map UI or directory was built.

## Activity locations and types
- Activity location records: **133** (activities/master.csv)
- Distinct activity categories represented: **30** — angling, boating, bungee_jumping, camping, canoeing, caving, cycling, flying_fox, giant_swing, horse_riding, hot_air_balloon, jet_skiing, kayaking, mountain_biking, mountaineering, nature_walk, paragliding, parasailing, rappelling, road_cycling, rock_climbing, rope_course, skiing, skydiving, snowboarding, water_skiing, water_sports, white_water_rafting, wildlife_safari, ziplining
- Districts with activity records: **13 of 13** — Almora, Bageshwar, Chamoli, Champawat, Dehradun, Haridwar, Nainital, Pauri Garhwal, Pithoragarh, Rudraprayag, Tehri Garhwal, Udham Singh Nagar, Uttarkashi
- Operating status split: OPERATIONAL 65, PROPOSED 2, SEASONAL 14, UNVERIFIED 52

## Operational verification
- Activities verified OPERATIONAL: **65** (confidence: LOW 6, MEDIUM 59)
- Activities with uncertain operating status: **68** (UNVERIFIED 52, SEASONAL 14, PROPOSED 2)
- Operators registered: **29** (activities/operator-register.csv; commercial data kept separate per D2)
- Editorial slots used: rank 0 = 70, rank 1 = 62, rank 2 = 1 (cap is 2 per location+activity; 0 violations)

## Protected areas and wildlife
- Protected area records: **21** (wildlife/protected-areas.csv)
-   - BiosphereReserve: 1
-   - ConservationReserve: 4
-   - ElephantReserve: 1
-   - NationalPark: 6
-   - TigerReserve: 2
-   - WildlifeSanctuary: 7
- Zoological and related facilities: **12** (wildlife/zoos-and-facilities.csv)
-   - butterfly_park 2, nature_interpretation_centre 2, rescue_rehabilitation_centre 3, safari_zone 1, zoological_park 4
-   - **0 deer parks and 0 public aquariums exist in the state** (Malsi Deer Park is the former name of Dehradun Zoo, not a separate site)
- Safari / eco-tourism zones: **21** (wildlife/safari-zones-terai.csv)
- Official baseline from forest.uk.gov.in confirmed exactly: 6 NP / 7 WLS / 4 CR / 1 Biosphere Reserve

## Events
- Event records: **86** (events/master.csv)
-   - ANNOUNCED: 1
-   - PAST: 8
-   - RECURRING: 42
-   - UNCONFIRMED: 28
-   - UPCOMING: 7
- Upcoming events with a confirmed next date: **7** — International Yoga Festival 2027 (2027-03-09); 14th National Canoe Slalom Championship (2027-01-07); 6th Sarmang Dehradun Marathon (2027-10-03); Haridwar Ardh Kumbh Mela 2027 (2027-01-14); Nainital Monsoon Mountain Marathon (NM3) (2027-08-29); Midnight Run Nainital (Team Relay) (2027-01-09); Nainital Ultra Winter Edition 2027 (2027-01-10)
- Events with no recurrence pattern recorded: **30**
- Recurring-event projection rows: **49** (recurring-garhwal 16 + recurring-kumaon 33)
- Unconfirmed projection rows: **63** (unconfirmed-garhwal 23 + unconfirmed-kumaon 40)
- Recurring events without a confirmed upcoming date: all **%d** RECURRING rows — D5 forbids inventing a next date, and none carries an organiser-confirmed next edition
- Announced but dateless: Nanda Devi Raj Jat Yatra (full 12-year cycle from Nauti) (MEDIUM)

## Accommodation
- Accommodation records: **1646** (research/accommodation/accommodation.csv)
- By type: homestay 985, hotel 385, guest_house 152, hostel 108, chalet 9, apartment 4, motel 3
- With coordinates: **1638 / 1646** (100%)
- Evidence tiers: tier 1 = 985, tier 6 = 661
- Owner phone on 1081, price on 977, amenities on 977
- Homestays: **985** (8 with no coordinate anywhere - left blank, never invented)
- State-registry rows come from the Uttarastays catalogue (UTDB, source_tier 1); the rest are OpenStreetMap (tier 6).

## Geometry completeness
- activities with coordinates: **119 / 133** (89%)
- protected areas with coordinates: **19 / 21** (90%)
- events with coordinates: **61 / 86** (71%)
- facilities with coordinates: **7 / 12** (58%)
- safari zones: **no coordinate column** in this dataset (21 rows inherit position from their parent record)
- accommodation with coordinates: **1638 / 1646** (100%)
- No official protected-area polygon exists in any open source (WDPA gated, BLOCKERS B4) — all 21 PA rows are POINT centroids with `geometry_source` stated
- Rows with deliberately blank coordinates: **%d** (quality/missing-coordinates.csv) — never invented

## Evidence and quality
- Distinct sources registered: **886** (sources/phase-2-source-register.csv, SRC-001..SRC-886)
- Records flagged as missing evidence: **129** (quality/missing-evidence.csv)
-   - by priority: HIGH 15, MED 114
- Conflicts documented: **21 numbered entries (A1-A21) plus a full keyword inventory** (sources/conflicts.md)
- ID collisions detected and logged: **57** (quality/duplicate-records.csv) — 5 PA re-keys, 7 activity re-keys, 2 event re-keys, 1 merge, 1 same-place two-layer note

## Remaining district-level research gaps
- Champawat: thinnest district — 5 activity records, all UNVERIFIED, no operator found
- Udham Singh Nagar: no safari gate inside the district (Dhela/Phato are Nainital; Jhilmil sources say Haridwar Forest Division) — Corbett-edge safari lead NOT confirmed
- Pauri Garhwal / Rudraprayag: Ganga Salil, Martola and Shrungi remain unsourced leads with a provisional PAU prefix and district unestablished
- Events with no source at all (existence-only leads): Sadhar Mela, Ran Almora, Koshi Devi Mela
- Chaiti Mela Kashipur: press report exists but the annual window is unclear (report Nov, name implies Chaitra)
- Kotdwar/Kotdwal mela: unresolved as to which mela is meant — only employment (Rojgar) melas documented
- No Kumaon yoga festival, food festival or photography workshop found with an official source (E5)
- No standalone scheduled music festival, art exhibition or photography workshop found in Garhwal; no market events recorded
- Alaknanda rafting (Chamoli) and Khatling Cave caving (Tehri): district portal claims with no operator, put-in or permit scheme
- No ice/snow records for Rudraprayag beyond claim level; no hot-air balloon operator anywhere; no horse-riding operator in Pauri/Rudraprayag; no caving operator anywhere in Garhwal
- Almost no 2027 mela dates announced yet — recheck early January 2027 (Uttarayani programme) and after Vasant Panchami 2027 (Raj Jat)
- Kedarnath Rath Yatra: 2027 date declared only on Maha Shivratri (6 Mar 2027) at Ukhimath — recheck after that date for a UPCOMING row

## Verification status legend
- **Implemented** — all section-G deliverables written and validated (20/20 independent checks passed)
- **Verified** — referential integrity: 82 operator_ids resolve, 21 safari pa_id resolve, 112 event projections resolve, 3 JSON files parse at parity with their CSVs, zero blank IDs, zero duplicate IDs
- **Not tested** — no rendering, no map, no frontend exists; this is research-only per the brief
- **Not deployed** — nothing published; brief section H says STOP after the dossier
