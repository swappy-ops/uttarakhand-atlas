# QUEUE — Phase 2
Newest tasks on top. One item = one coherent research unit.

## P0 (blocked on user answers)
- Q1: Confirm Phase 1 data location or approve fresh bootstrap (BLOCKERS.md B1).
- Q2: Approve research execution stack (workflow fan-out vs inline) (BLOCKERS.md B2).

## P1 — ALL COMPLETE 2026-12-28 (see STATE.md for the full table)
- W1. Wildlife batch A (Terai/lows): DONE 2026-12-28 → research/wildlife/pa-terai.csv (10 rows) + safari-zones-terai.csv (21 rows). **forest.uk.gov.in baseline CONFIRMED: exactly 6 NP / 7 WLS / 4 CR / 1 Biosphere Reserve.** Combined with W2 the inventory now totals 21 records: 6 NP, 7 WLS, 4 CR, 1 BR, 2 TR, 1 Elephant Reserve. Safari zones: Corbett all 8 tourism zones (Jhirna, Dhela, Bijrani, Garjia, Durgadevi, Sonanadi, Pakhro, Dhikala) + 2 night-stay FRHs (Mailani, Sarpduli); Rajaji all 6 day-visit zones incl. official 30-vehicle-per-shift counter; Nandhaur 3 eco-tourism zones; Sitabani (Tedha + Pawalgarh gates); Jhilmil Jheel. Asan = birding only, no safari row. Sitabani reconciled: official_name=Sitabani, alternate=Pawalgarh (renamed Jan 2024). 7 websearch calls, no DataInspectionFailed.
- W2. Wildlife batch B (highlands): DONE 2026-12-28 → research/wildlife/pa-highlands.csv, 11 records. Gaps: gazette "View Notice" links dead (javascript:void(0)); no official polygons (WDPA gated, see B4); NDBR has 5 conflicting published areas and no open polygon; Govind NP year 1990 vs 1980; Askot year 1986 vs 1982; Mussoorie WLS official district vs OSM centroid in Tehri Garhwal. QA items: OSM area divergence Govind WLS 769 vs 486 km², Askot 703 vs 600 km². valleyofflower.uk.gov.in HTTP 000, ndnp.in HTTP 406 — both uncited.
- W3. Wildlife batch C (facilities): DONE 2026-12-28 → research/wildlife/zoos-and-facilities.csv, 12 records (FAC-001..012). Classification result: 4 zoological_park, 3 rescue_rehabilitation_centre, 2 nature_interpretation_centre, 2 butterfly_park, 1 safari_zone, **0 deer_park, 0 aquarium**. Brief corrections: Malsi Deer Park = former name of Dehradun Zoo (CZA mini-zoo upgrade 2012-03-09, sec 38H WPA 1972), not a separate site; Nainital Zoo is on Sher Ka Danda above Tallital, NOT Bhimtal/Bhowali; "Almora zoo = Govind Ballabh Pant High Altitude Zoo" is SEO slop (that is Nainital's name) — real facility is Almora Mini Zoo. Sitabani Eco Tourism Zone = safari_zone, not a PA (outside CTR, absent from corbettgov.org zone list) — notification status handed to W1. 9 websearch calls. LOW-confidence rows needing QA: FAC-012 Corbett Falls Ecopark (OSM-only), FAC-010 Jolly Grant NEC (tier-7), FAC-011 Sitabani (tier-5), FAC-003 Almora Mini Zoo (tier-7), FAC-004 Ranibagh (conflicting placement). 6 rows blank coordinates (never guessed). dehradunzoo.org + cza.nic.in unreachable from this network; nainitalzoo.org.in closure-day and fee conflicts.
- A1. Activity sweep: Dehradun + Haridwar. DONE → act-garhwal.csv.
- A2. Activity sweep: Tehri + Uttarkashi + Chamoli. DONE → act-garhwal.csv.
- A3. Activity sweep: Pauri + Rudraprayag + Nainital. DONE → act-kumaon.csv. NOTE: A1/A2 and A3 both claimed Pauri + Rudraprayag, causing 7 ID collisions; Garhwal rows re-keyed (see QA0).
- A4. Activity sweep: Almora + Bageshwar + Champawat + Pithoragarh. DONE → act-kumaon.csv.
- A5. Activity sweep: Udham Singh Nagar. DONE → act-kumaon.csv. Lead NOT confirmed: no safari gate inside USN (Dhela/Phato are Nainital; Jhilmil sources say Haridwar Forest Division).
- A6. Skydiving-specific scrutiny. DONE → skydiving-audit.md. **Verdict: NO operational civilian skydiving in Uttarakhand.** Overpass `aeroway=airstrip` over the state bbox = zero nodes; all aggregator sales route to Narnaul (Haryana) and Datana (Ujjain); MakeMyTrip's "Skydiving in Rishikesh" page sells bungee/SCAD/zip instead.
- E1. Events: Rishikesh/Tapovan/Lakshman Jhula/Sivpuri/Muniki Reti deep pass. DONE 2026-12-28 -> events/evt-garhwal.csv (4 UPCOMING w/ confirmed dates), recurring-garhwal.csv (7), unconfirmed-garhwal.csv (19). IDs re-keyed DEH->DD to match geo/districts.csv.
- E2. Events: Haridwar/Dehradun/Mussoorie pass. DONE 2026-12-28, same three files. Gap: haridwarkumbh.uk.gov.in unreachable from this network -> Ardh Kumbh 2027 capped at MEDIUM (D6) until tier-1 portal captured. Ganga Aarti timings rest on tier-7 only.
- E3. Events: Kumaon pass. DONE 2026-12-28 → events/evt-kumaon.csv (38 records: 3 UPCOMING w/ confirmed date, 1 ANNOUNCED, 26 RECURRING, 8 PAST), recurring-kumaon.csv (33), unconfirmed-kumaon.csv (40). 18 websearch calls. Known leads with NO source found → unconfirmed: Sadhar Mela (EVT-NAI-012), Ran Almora (EVT-ALM-012), Koshi Devi (EVT-ALM-013). Nanda Devi Raj Jat = ANNOUNCED, no start_date (dates deferred to Vasant Panchami 2027 dinpatta declaration).
- E4. Events: Garhwal pass. DONE → extended with Kedarnath Rath Yatra (EVT-RPR-001, unconfirmed until Maha Shivratri 6 Mar 2027), Bissu Mela (EVT-DD-021 — **brief said Chamoli, sources say Jaunsar-Bawar, Dehradun**), Gauchar, Ramman, 3 Pauri fairs, Maund, Chamba, Magh Mela. Ganga Salil / Martola / Shrungi / Kotdwar could not be sourced — logged in unconfirmed with provisional PAU prefix. Jageshwar Mela = Almora/Kumaon, owned by E3.
- E5. Running/cycling/film/food sweep. DONE both halves. 7 UPCOMING with confirmed next dates total (IYG 2027 Mar 9-15, Canoe Slalom Jan 7-9, Sarmang Dehradun Marathon Oct 3, Ardh Kumbh Jan 14-Apr 20, NM3 Monsoon Mountain Marathon Aug 29, Midnight Run Jan 9, Nainital Ultra Winter Jan 10). No Kumaon yoga/food/photography-workshop event found with an official source.

## MERGE + REPORT — DONE 2026-12-28
- activities/master.csv + .json (133), operator-register.csv (29), district-coverage.md
- wildlife/protected-areas.csv + .json (21)
- events/master.csv + .json (86), rishikesh-tapovan.md, district-event-coverage.md
- sources/phase-2-source-register.csv (214 distinct URLs), conflicts.md (21 entries A1-A21 + keyword inventory)
- quality/missing-coordinates.csv (65), missing-evidence.csv (129, 15 HIGH), duplicate-records.csv (16)
- C:\kumaon\FINAL-REPORT.md (section H)
- Validation: 43/43 agent-side, then 20/20 independently re-verified (row counts, JSON parity, operator_ids, safari pa_id, projections, blank IDs, register sequencing).

## FINAL STATE (2026-12-28 16:49) — STATUS: PARTIALLY COMPLETE (12/14 gate checks PASS)
- QA2, QA3, QA4, 13-district coverage, integrity audit, final documentation: **DONE**.
- QA1 geometry enrichment: **BLOCKED (B10)** — subagent hung on batched Overpass since 16:05; 65 deliberate blanks preserved, 0 coordinates accepted without provenance, 187 pre-existing points validated (0 outside bbox).
- Next action: bounded per-row geocoding pass over `research/quality/missing-coordinates.csv`, write `geometry-fill-log.md`, rerun `qa3_curation.py --apply` + all validators.

## P2 — FINALISATION (2026-12-28, lead session)
- QA0. **ID namespace collisions: RESOLVED for this run.** 15 re-keys logged in quality/duplicate-records.csv (5 PA, 7 activity, 2 event, 1 merge) plus 1 same-place two-layer note. Root cause: parallel agents each numbered from 001 in a shared ID space. **Rule for any future fan-out: assign disjoint ID ranges per agent up front (DECISIONS D8).** Resolution rule: the agent whose IDs are referenced by other files keeps its range.
- QA1. Geometry completeness pass: **RUNNING** (`ses_d43ce3303ffewFyafxWfHbGIWG`). 65 original blank-coordinate rows, never invented. Independent validation pending on report; no geometry-fill-log.md yet. No official PA polygon exists anywhere open (B7) — PA rows are POINT centroids with geometry_source stated.
- QA2. Duplicate detection: **COMPLETE** (`ses_d43ce3302ffe4GKCmYON9EEdSV`). 42 programmatic candidates + 27 near-misses read; 1 pair appended (`FAC-011`/`SF-SITABANI-001`), 40 rejected; `duplicate-records.csv` at 17 rows, all 16 original preserved; full method in `quality/duplicate-scan.md`. No master file touched. Sitabani render decision still pending QA3/final docs (facility, safari zone and CR are three views of one place).
- QA3. Editorial curation pass: **QUEUED** (blocked on QA1 releasing master files). Max 2 featured per location+activity; comprehensive inventory stays separate from selected records; every selection needs a documented reason.
- QA4. Verification report + final dossier: **QUEUED** (blocked on QA1/QA3).
- Baseline integrity audit: **DONE** 16:30 → `research/qa/integrity-audit.json` / `.md` (0 ERROR, 0 WARN, 295 INFO). Rerun after QA1/QA3/QA4.
- Visual QA map: **DONE** 16:34 → `C:\kumaon\atlas-map.html` (standalone offline interactive SVG; rerun after QA1).
- Pre-finalisation snapshot: **DONE** 16:13:22 → `C:\kumaon_snapshots\pre-final-20261228-161322`.
- Governance + final documentation: **IN PROGRESS** (`STATE.md`, `QUEUE.md`, `DECISIONS.md`, `BLOCKERS.md`, `SAVEPOINTS.md`, `final/`).
