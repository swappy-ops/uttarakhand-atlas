# DECISIONS — Phase 2

## D1 (2026-12-28) Fresh bootstrap with portable schema
No Phase 1 data exists in this workspace. Rather than stall, the research tree is created exactly per Phase 2 spec at `research/`. All records use WGS84 coordinates and standard geography names (district, tehsil, settlement) so they can later be joined to any atlas data model or a recovered Phase 1 dataset by name+coordinate proximity. If Phase 1 surfaces, a mapping pass replaces the join keys.

## D2 (2026-12-28) Commercial operator data kept separate from geographical activity data
`activities/master.csv` describes WHERE an activity exists (geography, status, season). `activities/operator-register.csv` describes WHO runs it (company, contact, certifications, insurance). `master.csv` links via `operator_ids`. This satisfies the anti-advertising rule: the atlas can render activity sites without operators, and the editorial layer caps featured operators at 2 per location+activity.

## D3 (2026-12-28) Skydiving is isolated for scrutiny
Skydiving records require evidence of an operational dropzone with licensing (DGCA/aeroclub). Pages mentioning "skydiving" alongside paragliding/parasailing in generic adventure-tourism listicles are logged as DISCONTINUED/UNVERIFIED with a conflict note, never as destinations.

## D4 (2026-12-28) Sensitive wildlife data suppression
Coordinates for breeding sites, nest locations and vulnerable-species sites are not recorded at publishable precision; records carry a `sensitivity_note` and coarse (<= ~1 arcmin) coordinates. Protected-area boundaries use official geometry only when downloadable; otherwise centroid + declared area with status ANNOUNCED-GEOMETRY (no fake polygons).

## D5 (2026-12-28) Event evidence rules
- Permanent attraction / recurring ceremony (e.g., Ganga Aarti) => event_category ceremony or permanent, recurrence=daily, NO start_date invented.
- Scheduled festival => UPCOMING only when organiser's official page or a government notice confirms the next edition's date. Old edition pages are evidence of existence, not of the next date (confidence LOW at best).
- `last_confirmed_date` = date we saw the confirming source, recorded in sources register with URL.

## D6 (2026-12-28) Source tiering per spec F
Tiers 1-7 as in the brief (1 govt dept, 2 PA authority, 3 official organiser/venue, 4 recognised operator, 5 established tourism org, 6 mapping/documentary, 7 local reporting/field). CSV column `source_tier`. A claim needs >= 1 tier<=4 source, or 2 independent tier<=5, for confidence MEDIUM; HIGH requires tier 1-2 official confirmation of the specific attribute.

## D7 (2026-12-28) ID scheme
- activities: ACT-<district>-<category>-<seq> (e.g. ACT-NAI-WATER-001)
- wildlife: PA-<type>-<seq> (PA-NP-001), facilities FAC-<seq>
- events: EVT-<district>-<seq>
IDs are immutable; merges/deletes recorded in quality/duplicate-records.csv, not silently reused.

## D8 (2026-12-28) Parallel agents must be given disjoint ID ranges
Four ID collisions occurred in this run (5 PA, 2 event, 7 activity, 1 event double-recorded) because each agent numbered from 001 within the same ID space. All were found by a global uniqueness scan at merge time and logged per D7 — none was silently reused. Resolution rule adopted: **the agent whose IDs are referenced by other files keeps its range; the other agent re-keys.** This is why Terai kept `PA-NP-001/002`, `PA-WLS-001/002`, `PA-CR-001` (21 safari rows reference them) and highlands moved to `PA-NP-003..006`, `PA-WLS-003..007`, `PA-CR-004`. For events the Kumaon side held the Chamoli IDs, so Garhwal's Gauchar/Ramman rows moved to `EVT-CHM-003/004`. Any future fan-out assigns disjoint ranges up front; this is recorded in QUEUE as QA0.

## D9 (2026-12-28) Confidence downgrades are decided per row, not by rule alone
Nine rows claimed `MEDIUM` at `source_tier >= 5`, which D6 permits only with a tier<=4 source or two independent tier<=5 sources. Rather than blanket-downgrade, each row was read: **5 downgraded to LOW** (Robber's Cave, Tehri boating, Tehri parasailing, NIM mountaineering, Patal Bhuvaneshwar — no source cited, only tier 6/7 cited, or the row itself flags "official site not captured"), **4 kept at MEDIUM** with the satisfying evidence written into the row (three or four independent tier-5 sources named). The reasoning is recorded in each `notes` field so the choice is auditable rather than implicit.

## D10 (2026-12-28) Master files are the full list; projections are views
`events/master.csv` must contain every event, including ones whose next date is unconfirmable — the brief defines it as THE master list. `recurring-*.csv` and `unconfirmed-*.csv` are projections of master rows (same `event_id`s), so coverage is counted on distinct `event_id`, never on file row totals. Two consequences: (a) an event may be `RECURRING` in master while also sitting in `unconfirmed-*.csv`, because "unconfirmed" there means *next date unknown*, not *existence unknown*; (b) existence-only leads with no source at all get `event_status = UNCONFIRMED` in master, which is the only case where that status appears. Five Kumaon leads (Sadhar Mela, Kumaon Mahotsav, Ran Almora, Koshi Devi Mela, Chaiti Mela Kashipur) were found parked in the projection with no master row and were added under this rule.

## D11 (2026-12-28) Finalisation scope: apply the Phase 1 acceptance gate to the authoritative Phase 2 dataset
No Phase 1 dataset exists in the workspace (B1). The completion directive names a "Phase 1 research dataset" and a P2 QA state; the authoritative research dataset present is `C:\kumaon\research\` (Phase 2). Rather than stall on B1 or invent Phase 1 files, QA1-QA4, the 13-district coverage audit, integrity checks and final documentation are executed against `C:\kumaon\research\`. The final report states this explicitly; atlas integration against an absent Phase 1 entity store remains unresolved.

## D12 (2026-12-28) Visual QA map is an audit artefact, not a frontend
`C:\kumaon\atlas-map.html` is a standalone, offline-capable SVG visualisation for spotting coordinate errors, bbox violations and coverage gaps. It has no build step, no dependencies, no promotional content and is not the atlas website prohibited by the directive. It is regenerated from the authoritative master data via `research/qa/build_atlas_map.py`.

## D13 (2026-12-28) Over-precise coordinates are reported, not rejected
292 coordinate cells carry 7 decimal places (~1 cm) inherited from OSM node exports, against a real source accuracy of roughly 10 m. Every filled activity and PA row declares `coordinates_precision` (`FULL`/`COARSE`). This is recorded as INFO in the integrity audit rather than an error; rounding is not performed because it would silently alter QA1 provenance.

## D14 (2026-12-28) Sitabani three-layer representation is retained with cross-references
`FAC-011` (eco-tourism visitor facility), `SF-SITABANI-001` (safari-zone record) and `PA-CR-003` (legal Conservation Reserve designation) describe one physical place across three layers. Per QA2 and D7, no layer is silently deleted; all three remain with explicit cross-references in the duplicate register and editorial decision log, and the final report tells consumers to render them as one place with three attributes.

## D15 (2026-12-28) Editorial "location" is settlement, with a per-settlement saturation cap
`location_name` is nearly unique (116 distinct values in 133 activity rows), so a literal "max two per location+activity" cap would bind on almost no rows. Curation therefore groups by (settlement, activity_category) with a max of two featured slots, and adds a max of four featured experiences per settlement overall. Both rules, the eligibility gate and every per-record reason are documented in `final/FINAL_EDITORIAL_REPORT.md` and `final/curation-decision-log.csv`.

## D16 (2026-12-28) No coordinate is accepted without row-level provenance; QA1 hang is preserved as a blocker
With QA1 hung (B10), its 65 blank-coordinate rows stay blank rather than being filled by approximation or accepted without an endpoint/URL provenance log. Baseline coordinates already in the master files remain untouched. QA3 was applied with a re-apply guard: all downstream scripts are deterministic, so if QA1 later writes, rerunning `research/qa/qa3_curation.py --apply` and the validators reconciles cleanly.
