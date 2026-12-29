# Final Verification Report (QA4)

Generated 2026-12-29T16:03:37.
Row-level evidence: `final/verification-row-level.csv` (273 rows).
Source quality: `final/source-quality-assessment.csv` (886 sources).

## Explicit verification status distribution

- VERIFIED: 52
- OFFICIAL_LISTING: 18
- INDEPENDENTLY_CORROBORATED: 6
- DISCOVERED_UNVERIFIED: 102
- SEASONAL: 58
- TEMPORARILY_CLOSED: 0
- ANNOUNCED: 1
- PROPOSED: 2
- DISCONTINUED: 0
- UNRESOLVED: 34

## Status by dataset

- **activities** (133): VERIFIED 50, OFFICIAL_LISTING 5, DISCOVERED_UNVERIFIED 62, SEASONAL 14, PROPOSED 2
- **protected_areas** (21): VERIFIED 2, OFFICIAL_LISTING 9, INDEPENDENTLY_CORROBORATED 3, DISCOVERED_UNVERIFIED 5, SEASONAL 2
- **facilities** (12): OFFICIAL_LISTING 4, INDEPENDENTLY_CORROBORATED 2, DISCOVERED_UNVERIFIED 6
- **safari_zones** (21): INDEPENDENTLY_CORROBORATED 1, DISCOVERED_UNVERIFIED 20
- **events** (86): DISCOVERED_UNVERIFIED 9, SEASONAL 42, ANNOUNCED 1, UNRESOLVED 34

## Source quality assessment

Source register holds 886 distinct URLs, tier distribution: tier : 85, tier 1: 29, tier 1,2: 16, tier 1,2;2: 3, tier 1,2;2;1;2,5: 1, tier 2: 3, tier 2,5: 4, tier 2;5: 1, tier 3: 4, tier 4: 25, tier 4;7: 1, tier 5: 16, tier 5;7: 1, tier 6: 663, tier 7: 32, tier 7;2: 2.
- Status is never upgraded solely because multiple websites repeat one original claim; `distinct_publishers` is recorded per row.
- Recurring/historical events do not establish a future date: PAST and date-unconfirmed RECURRING rows carry `NEXT_DATE_UNCONFIRMED` or `HISTORICAL_EDITION_ONLY_NOT_FUTURE_EVIDENCE`.
- Adventure operators with a live website are not assumed to be currently operating; `OPERATIONAL_CLAIM_LOW_EVIDENCE` flags weak operational claims.
- Protected areas distinguish legal designation (OFFICIAL_LISTING / VERIFIED from tier 1-2 government/NTCA sources) from tourism descriptions.
- Sensitive wildlife information: `sensitivity_note` and `CHECK_SENSITIVE_COORDS` are retained; no breeding-site or vulnerable-species nest coordinates are published (D4).

## Data quality flags

- NEXT_DATE_UNCONFIRMED: 41
- NO_CITED_URL: 30
- SENSITIVITY_NOTE_PRESENT: 21
- SEASONAL_WINDOW: 11
- SINGLE_WEAK_SOURCE_FOR_OPERATIONAL: 10
- NO_SEASON_WINDOW: 10
- HISTORICAL_EDITION_ONLY_NOT_FUTURE_EVIDENCE: 8
- CHECK_SENSITIVE_COORDS: 7
- OPERATIONAL_CLAIM_LOW_EVIDENCE: 6
- LEGAL_DESIGNATION_NOT_PRIMARY_SOURCED: 5
- CENTROID_ONLY: 4
- RECOGNISED_FACILITY: 4
- NO_SAFETY_RULES: 1
- DATE_WITHOUT_UPCOMING_STATUS: 1

- Records with no last-verified date: 28
- Records with deliberately blank coordinates: 67
- Records flagged FAR_FROM_DISTRICT_HQ (>120 km): 0
- Records outside Uttarakhand bbox: 0

## Licensing and attribution

- OpenStreetMap-derived coordinates and names: ODbL 1.0, attribution 'OpenStreetMap contributors' required by any downstream map.
- Government department and PA authority pages: cite the issuing authority (forest.uk.gov.in, NTCA, district administrations); terms are generally public-sector reuse with attribution, not a blanket open licence.
- Commercial operator and tourism-organisation pages: no data reuse licence is asserted; use factual attribution and do not scrape or republish copyrighted text or imagery.
- WDPA / Protected Planet boundary polygons are gated under a non-commercial licence (B4/B7); none is included.

## Known limitations

- Several official sites are unreachable from this network (B6); claims are left at their honest evidence level rather than retrying.
- Curated verification is desk research only; field verification of operational status, seasonal windows and safety rules is required before publishing any visitor-facing availability claim.
