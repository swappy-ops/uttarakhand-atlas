# Final Data Dictionary — Uttarakhand Atlas Research Dataset

Updated 2026-12-29T16:07:20. CRS: WGS84 (EPSG:4326), decimal degrees. Empty cell = unknown / deliberately unresolved; never interpolated.

## Authoritative files and schemas

### `research/activities/master.csv`
1 row = geographic activity site (location x activity). Joins to operator-register.csv via `operator_ids` (semicolon-separated).

Columns: `activity_id`, `activity_name`, `activity_category`, `location_name`, `settlement`, `tehsil`, `district`, `division`, `latitude`, `longitude`, `coordinates_precision`, `geometry_type`, `geometry_wkt`, `length_km`, `operating_status`, `seasonal_availability`, `typical_duration`, `price_inr_min`, `price_inr_max`, `price_basis`, `safety_requirements`, `permissions_required`, `operator_ids`, `website`, `contact`, `last_verified`, `source_tier`, `confidence`, `curation_slot_rank`, `sensitive`, `notes`

### `research/activities/operator-register.csv`
1 row = commercial or statutory operator; kept separate from geography per D2.

Columns: `operator_id`, `name`, `activity_ids`, `activity_types`, `locations`, `website`, `contact`, `registration_evidence`, `certification_evidence`, `insurance_evidence`, `verification_date`, `confidence`, `editorial_featured`, `sponsorship_conflict_check`, `notes`

### `research/wildlife/protected-areas.csv`
1 row = legally notified protected area; POINT centroid only, no unofficial polygon.

Columns: `pa_id`, `official_name`, `alternate_names`, `legal_category`, `notified_year`, `area_km2`, `district`, `division`, `tehsil`, `lat`, `lon`, `coordinates_precision`, `geometry_type`, `geometry_wkt_or_ref`, `geometry_source`, `management_authority`, `official_website`, `entry_rules`, `visitor_facilities`, `safari_zones_ref`, `seasonal_closure`, `permit_requirements`, `ecological_significance`, `sensitivity_note`, `status`, `last_verified`, `source_tier`, `confidence`, `evidence_urls`, `notes`

### `research/wildlife/zoos-and-facilities.csv`
1 row = zoological/rescue/interpretation/butterfly facility.

Columns: `facility_id`, `official_name`, `facility_type`, `recognised_under`, `managing_authority`, `district`, `settlement`, `lat`, `lon`, `website`, `entry_rules`, `opening_hours`, `seasonal_notes`, `established_year`, `last_verified`, `source_tier`, `confidence`, `evidence_urls`, `notes`

### `research/wildlife/safari-zones-terai.csv`
1 row = official safari or eco-tourism zone; joins to protected areas via `pa_id`.

Columns: `safari_id`, `pa_id`, `park_name`, `zone_name`, `entry_gate`, `season_open`, `season_close`, `safari_type`, `booking_channel`, `max_visitors`, `closure_notes`, `tariff_note`, `last_verified`, `confidence`, `evidence_urls`

### `research/events/master.csv`
1 row = event; full list including date-unconfirmed rows (D10).

Columns: `event_id`, `event_name`, `event_category`, `event_type`, `venue`, `settlement`, `district`, `latitude`, `longitude`, `organiser`, `official_source`, `registration_url`, `start_date`, `end_date`, `recurrence`, `last_confirmed_date`, `event_status`, `confidence`, `source_evidence`, `notes`

### `research/geo/districts.csv`
Controlled list of 13 districts + district-HQ reference points (UNVERIFIED HQ precision).

Columns: `district_code`, `district`, `division`, `hq_settlement`, `hq_lat`, `hq_lon`, `hq_coords_status`, `area_km2`, `notes`

### `research/sources/phase-2-source-register.csv`
URL register SRC-001..SRC-002; every cited URL in master files resolves here.

Columns: `record_id`, `dataset`, `claim`, `supporting_source_url`, `publisher`, `source_tier`, `accessed`, `claims_supported`

### `research/quality/duplicate-records.csv`
Append-only audit trail of ID collisions, merges and same-place two-layer entries.

Columns: `id_a`, `id_b`, `dataset`, `similarity_basis`, `action`, `resolved_date`

### `final/verification-row-level.csv`
QA4 row-level verification status, evidence counts and quality flags (273 rows).

Columns: `dataset`, `record_id`, `name`, `district`, `category`, `verification_status`, `source_confidence`, `source_tier`, `cited_urls`, `unregistered_urls`, `distinct_publishers`, `last_verified`, `geometry_check`, `flags`, `notes`

### `final/curation-decision-log.csv`
QA3 per-record selection/exclusion decision and reason (162 rows).

Columns: `record_id`, `dataset`, `location`, `activity_category`, `district`, `decision`, `slot_rank`, `reason`

### `final/district-coverage-matrix.csv`
13-district coverage matrix (multi-district records counted once per district).

Columns: `district`, `activities`, `activities_operational`, `activity_categories`, `curated_activities`, `operators_implied`, `protected_areas`, `facilities`, `safari_zones_mentioned`, `events`, `events_upcoming`, `records_with_coords`, `coords_total`, `records_with_cited_source`, `verified_or_official`, `discovered_unverified`, `unresolved`, `confidence_high`, `confidence_medium`, `confidence_low`

## Controlled vocabularies

- `activity_category` (30): angling, boating, bungee_jumping, camping, canoeing, caving, cycling, flying_fox, giant_swing, horse_riding, hot_air_balloon, jet_skiing, kayaking, mountain_biking, mountaineering, nature_walk, paragliding, parasailing, rappelling, road_cycling, rock_climbing, rope_course, skiing, skydiving, snowboarding, water_skiing, water_sports, white_water_rafting, wildlife_safari, ziplining
- `operating_status`: OPERATIONAL, SEASONAL, TEMPORARILY_CLOSED, ANNOUNCED, PROPOSED, UNVERIFIED, DISCONTINUED.
- `event_status`: UPCOMING (confirmed next date only), CONFIRMED_RECURRING, RECURRING, RECURRING_TBC, ANNOUNCED, TENTATIVE, PAST, CANCELLED, DISCONTINUED, UNCONFIRMED (existence-only lead).
- `legal_category`: NationalPark, WildlifeSanctuary, ConservationReserve, BiosphereReserve, TigerReserve, ElephantReserve.
- `source_tier`: 1 govt dept/authority; 2 PA management authority; 3 official organiser/venue; 4 recognised operator; 5 established tourism org; 6 mapping/documentary; 7 local reporting/field.
- `confidence`: HIGH (tier 1-2 confirms the specific attribute); MEDIUM (>=1 tier<=4 primary source, no contradiction, or >=2 independent tier<=5); LOW (weak/secondary/conflicting).
- `coordinates_precision`: FULL | COARSE. Sensitive wildlife sites are coarsened (D4).
- `curation_slot_rank`: 0 = research inventory only (not featured); 1 = first featured slot; 2 = second featured slot. Max two per editorial location x activity_category, plus a 4-per-settlement saturation cap.
- QA4 `verification_status` (explicit 10-state vocabulary): VERIFIED, OFFICIAL_LISTING, INDEPENDENTLY_CORROBORATED, DISCOVERED_UNVERIFIED, SEASONAL, TEMPORARILY_CLOSED, ANNOUNCED, PROPOSED, DISCONTINUED, UNRESOLVED.

## Geometry rules

- Required bounding box: latitude 27.0-31.5, longitude 77.5-81.5.
- Activities/events: venue-level POINT; routes/valleys/district-wide events deliberately blank (no single point).
- Protected areas: POINT centroid with declared area and stated `geometry_source`; no hand-drawn polygons (B7).
- Precision metadata must be present on every filled activity/PA coordinate; 7-decimal OSM node values are retained as sourced (INFO in integrity audit, D13).

## Derived exports

- `research/activities/master.json`, `research/events/master.json`, `research/wildlife/protected-areas.json` are JSON mirrors of their CSVs (same key order and row count), regenerated from CSV, never hand-edited.
- `atlas-map.html` is regenerated from the master CSVs by `research/qa/extract_visual.py` and `research/qa/build_atlas_map.py`.
