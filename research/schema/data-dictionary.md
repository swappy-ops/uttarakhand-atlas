# Phase 2 Data Dictionary & Atlas Integration Schema
Updated: 2026-12-28. Status: DRAFT v1 (portable schema, see DECISIONS D1).

## Geometry model
- CRS: WGS84 (EPSG:4326), decimal degrees.
- Activities & event venues: Point (lat, lon). Routes (rafting stretches, cycling routes, treks): LineString/MultiLineString stored as WKT in `geometry_wkt`, length_km optional.
- Protected areas: Polygon/MultiPolygon only when from an official or licensed-open source (`geometry_source`, `geometry_license`). Otherwise centroid + declared area; never hand-drawn polygons.
- `coordinates_precision`: FULL | COARSE (deliberately rounded, used for sensitive wildlife sites, >= ~0.01 deg).

## Controlled vocabularies

### activity_category (one of 30 Phase-2 types)
cycling, mountain_biking, road_cycling, skydiving, parasailing, paragliding, rappelling, water_sports, kayaking, canoeing, boating, jet_skiing, water_skiing, white_water_rafting, rock_climbing, bungee_jumping, ziplining, flying_fox, giant_swing, skiing, snowboarding, mountaineering, angling, camping, wildlife_safari, horse_riding, rope_course, hot_air_balloon, nature_walk, caving

### operating_status
OPERATIONAL, SEASONAL, TEMPORARILY_CLOSED, ANNOUNCED, PROPOSED, UNVERIFIED, DISCONTINUED
- OPERATIONAL: active at time of last verification with tier<=4 evidence.
- SEASONAL: confirmed recurring open window (state window in seasonal_availability).
- TEMPORARILY_CLOSED: proven operating but closed now (note reason/date).
- ANNOUNCED: organiser/govt statement of future start. PROPOSED: plan-stage.
- DISCONTINUED: previously operated, evidence of cessation.
- UNVERIFIED: claim exists, evidence insufficient (default for OTA/listicle hits).

### source_tier (spec F)
1 govt dept/authority · 2 PA management authority · 3 official organiser/venue · 4 recognised activity operator · 5 established tourism org · 6 independent mapping/documentary · 7 local reporting/field accounts

### confidence
HIGH (tier 1-2 confirms the attribute itself) · MEDIUM (>=1 tier<=4 source, no contradiction) · LOW (single weak/secondary or conflicting)

## File schemas

### research/activities/master.csv — geographic activity sites (1 row = location x activity)
activity_id, activity_name, activity_category, location_name, settlement, tehsil, district, division, latitude, longitude, coordinates_precision, geometry_type, geometry_wkt, length_km, operating_status, seasonal_availability, typical_duration, price_inr_min, price_inr_max, price_basis, safety_requirements, permissions_required, operator_ids, website, contact, last_verified, source_tier, confidence, curation_slot_rank, sensitive, notes
- `operator_ids` = ";"-joined keys into operator-register.csv (kept separate per DECISIONS D2).
- `curation_slot_rank` = editorial featured rank 1..2 (empty = not featured; max 2 per location+activity per spec B).
- `sensitive` = TRUE when geometry must be suppressed or coarsened.

### research/activities/operator-register.csv — commercial operators
operator_id, name, activity_ids, activity_types, locations, website, contact, registration_evidence, certification_evidence, insurance_evidence, verification_date, confidence, editorial_featured (YES/NO/PENDING), sponsorship_conflict_check, notes

### research/activities/missing-verification.csv — open gaps
record_id, dataset, field_missing, needed_evidence, source_to_try, priority (HIGH/MED/LOW), added_date

### research/wildlife/protected-areas.csv — 1 row = PA record
pa_id, official_name, alternate_names, legal_category (NationalPark | WildlifeSanctuary | ConservationReserve | BiosphereReserve | TigerReserve | ElephantReserve | RamsarSite | Wetland | BirdSanctuary), notified_year, area_km2, district, division, tehsil, lat, lon, coordinates_precision, geometry_type, geometry_wkt_or_ref, geometry_source, management_authority, official_website, entry_rules, visitor_facilities, safari_zones_ref, seasonal_closure, permit_requirements, ecological_significance, sensitivity_note, status (OPERATIONAL|SEASONAL|RESTRICTED|UNVERIFIED), last_verified, source_tier, confidence, evidence_urls, notes

### research/wildlife/zoos-and-facilities.csv — zoo vs deer park vs rescue centre etc. (spec C: do not classify all as zoos)
facility_id, official_name, facility_type (Zoo | MiniZoo | DeerPark | HighAltitudeZoo | RescueCentre | RehabilitationCentre | InterpretationCentre | Aquarium | ButterflyPark | Safaripark), recognised_under (CZA | state | none), managing_authority, district, settlement, lat, lon, website, entry_rules, opening_hours, seasonal_notes, established_year, last_verified, source_tier, confidence, evidence_urls, notes

### research/wildlife/safari-zones.csv
safari_id, pa_id, park_name, zone_name, entry_gate, season_open, season_close, safari_type (jeep|canter|elephant|walking|boat), booking_channel, max_visitors, closure_notes, tariff_note, last_verified, confidence, evidence_urls

### research/events/master.csv (spec D fields)
event_id, event_name, event_category, event_type (scheduled | recurring_ceremony | permanent_attraction), venue, settlement, district, latitude, longitude, organiser, official_source, registration_url, start_date, end_date, recurrence, last_confirmed_date, event_status (UPCOMING|CONFIRMED_RECURRING|RECURRING_TBC|ANNOUNCED|TENTATIVE|PAST|CANCELLED|DISCONTINUED), confidence, source_evidence, notes
- UPCOMING requires independently confirmed next date (spec D + DECISIONS D5).

### research/events/recurring-events.csv
event_id, event_name, recurrence_pattern, typical_window, editions_evidence, next_confirmed_date (may be empty), organiser_source

### research/events/unconfirmed-events.csv
event_id, event_name, reason_unconfirmed, stale_url_or_claim, needed_to_confirm, added_date

### research/sources/master-source-register.csv (Source Directive schema)
source_id, source_name, url, category, geo_coverage, info_type, nature (official|commercial|community|editorial), currency (current/stale/unknown), programmatic_access (yes/no/limited), api, licensing, attribution_requirements, relevant_fields, limitations, last_checked, check_method, reliability_note

### Conventions
- ID formats: ACT-<district>-<cat>-<seq>; PA-<type>-<seq>; FAC-<seq>; SF-<park>-<seq>; EVT-<district>-<seq>; OP-<seq>; SRC-<cat>-<seq>. Immutable (DECISIONS D7).
- Dates ISO 8601. Empty = unknown (never guessed). "N/A" = explicitly checked and not applicable.
- CSV is UTF-8, comma-delimited, fields containing commas quoted. JSON mirrors of each CSV live beside it (same stem).

## Atlas joins (Phase-1 compatibility, D1)
Join keys on geography: district (controlled list = research/geo/districts.csv), settlement, tehsil. Every activity/PA/event row carries settlement + district even when tehsil unknown (then blank + missing-verification row). Later atlas builds resolve by (name + coordinate proximity <= 2 km) against the Phase-1 entity store when recovered.
