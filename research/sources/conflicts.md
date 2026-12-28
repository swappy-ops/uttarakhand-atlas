# Phase 2 source conflicts

Compiled 2026-12-28 by merging the Phase 2 regional source files. Every entry below is flagged in the source data itself; nothing here is inferred. Sources are named as they appear in the `notes`, `seasonal_closure`, `entry_rules`, `permit_requirements`, `closure_notes`, `source_evidence`, `reason_unconfirmed` and similar free-text fields.

## A. Detailed conflict entries

### A1. Govind Pashu Vihar National Park notified year

- **Record:** PA-NP-006 (pa-highlands.csv)
- **Conflicting values:** 1990 vs 1980
- **Who says what:** forest.uk.gov.in department table says 1990; several secondary sources say 1980. The gazette notification year was never read (gazette "View Notice" links on forest.uk.gov.in are dead javascript:void(0)).
- **Would be resolved by:** Read the actual gazette notification for Govind NP, or the Forest Survey of India / MoEFCC notification compilation. DECISIONS D6: tier-1 department table currently holds at MEDIUM.

### A2. Askot Wildlife Sanctuary notified year

- **Record:** PA-WLS-007 (pa-highlands.csv)
- **Conflicting values:** 1986 vs 1982
- **Who says what:** forest.uk.gov.in says 1986; some listicle sources quote 1982.
- **Would be resolved by:** Gazette notification text for Askot WLS (Pithoragarh division) or the MoEFCC notified-areas list.

### A3. Mussoorie Wildlife Sanctuary district

- **Record:** PA-WLS-006 (pa-highlands.csv)
- **Conflicting values:** Dehradun (official) vs Tehri Garhwal (OSM centroid)
- **Who says what:** Official district field and access route say Dehradun (Mussoorie / Clouds End); the OSM polygon centroid falls inside Dhanaulti, Tehri Garhwal.
- **Would be resolved by:** Official forest-division boundary or a gazette map; alternatively an OSM boundary review against the division map. Recorded as Dehradun with the divergence flagged.

### A4. Sitabani / Pawalgarh Conservation Reserve area

- **Record:** PA-CR-003 (pa-terai.csv)
- **Conflicting values:** 5.82 km2 vs 58.25 km2
- **Who says what:** forest.uk.gov.in department table lists Pawalgarh CR as 5.82 km2 (tier 1); multiple independent sources give 58.25 km2, about 5,800 ha or nearly 60 km2. Probable transcription error (decimal point) in the department table.
- **Would be resolved by:** The gazette notification area for Sitabani/Pawalgarh CR, or a Ramnagar Forest Division circular. Row currently records 58.25 with the conflict flagged.

### A5. Sonanadi season window

- **Record:** PA-WLS-001 (pa-terai.csv) + SF-CORBETT-006 (safari-zones-terai.csv)
- **Conflicting values:** 15 Nov - 15 Jun vs 15 Oct - 15 Jun
- **Who says what:** Corbett pricing page and the official zone table list Sonanadi as 15 Nov - 15 Jun; the official Sonanadi zone page states 15 Oct - 15 Jun.
- **Would be resolved by:** A single authoritative Corbett portal zone calendar (corbettgov.org) capturing both pages in one snapshot, or a forest-department notice.

### A6. Rajaji Tiger Reserve declaration date

- **Record:** PA-TR-002 (pa-terai.csv)
- **Conflicting values:** 15 April 2015 vs 20 April 2015
- **Who says what:** Secondary sources disagree on the exact declaration date; they also round the total to 1075 or 1076 km2. The Rajaji portal separately contains a contradictory line that the park was covered by the tiger reserve in 2017.
- **Would be resolved by:** The NTCA notification for Rajaji Tiger Reserve (gazette copy) and the 2015 buffer-addition order.

### A7. Jhilmil Jheel Conservation Reserve notification date

- **Record:** PA-CR-002 (pa-terai.csv)
- **Conflicting values:** 5 August 2005 vs 14 August 2005
- **Who says what:** One documentary source cites notification 5 August 2005 no. 2415 (1)/10-02-2005-21 (5)/2005; the Wildlife Institute of India page states declared 14 August 2005. Coordinate extent also conflicts between two sources and no official geometry exists.
- **Would be resolved by:** The gazette notification PDF itself (the forest.uk.gov.in "View Notice" link is dead) plus the WII/NTCA protected-area gazetteer entry.

### A8. Nanda Devi Biosphere Reserve published area

- **Record:** PA-BR-001 (pa-highlands.csv)
- **Conflicting values:** 6407.03 / 5860.69 / 2236.74 / 6740 / 640703 ha (5 values)
- **Who says what:** MoEFCC table in PIB Nov 2026 says 6407.03 km2; an earlier official figure says 5860.69 km2; the 1988 notification says 2236.74 km2 (core); ndnp.in says 6740 km2; the UNESCO MAB record says 640703 ha.
- **Would be resolved by:** The current MoEFCC/UNESCO MAB area for the core+buffer+transition zones, quoted from one dated official table; state which zone each figure measures.

### A9. OSM vs official area - Govind Pashu Vihar WLS

- **Record:** PA-WLS-003 (pa-highlands.csv)
- **Conflicting values:** OSM 769.22 km2 vs official 485.89 km2
- **Who says what:** Official (forest.uk.gov.in) WLS area is 485.89 km2 (1955), containing the 472.08 km2 NP (1990); the OSM polygon for the WLS is 769.22 km2. Some sources quote a combined 958 km2.
- **Would be resolved by:** An official division boundary or gazette map to compare against OSM relation geometry; until then the declared area is used and the polygon flagged.

### A10. OSM vs official area - Askot WLS

- **Record:** PA-WLS-007 (pa-highlands.csv)
- **Conflicting values:** OSM 703.41 km2 vs official 599.93 km2
- **Who says what:** Official area 599.93 km2 (rounded to "600 approx" by other sources); OSM polygon 703.41 km2.
- **Would be resolved by:** Official Pithoragarh Forest Division boundary map or gazette schedule compared with the OSM relation.

### A11. Binsar WLS entry fee

- **Record:** PA-WLS-005 (pa-highlands.csv)
- **Conflicting values:** INR 150-200 (Indian) / INR 600-800 (foreign) + vehicle INR 250, vs "fees vary by source and season"
- **Who says what:** permit_requirements records a reported fee band of INR 150-200 for Indians and INR 600-800 for foreigners plus a vehicle charge of about INR 250 with no online booking advertised; the notes field records that fees vary by source and season. No official tariff board was captured.
- **Would be resolved by:** The Binsar Wildlife Sanctuary Division (Almora) fee notification or the Ayarpani gate tariff board, photographed or published.

### A12. Nainital Zoo weekly closure day

- **Record:** FAC-002 (zoos-and-facilities.csv)
- **Conflicting values:** Monday vs Thursday
- **Who says what:** District Nainital listings say Monday; some 2026 listings say Thursday.
- **Would be resolved by:** The official visitor page of www.nainitalzoo.org.in (reachable at verification time only via cached copy) or a direct call to the zoo management society.

### A13. Nainital Zoo entry fee

- **Record:** FAC-002 (zoos-and-facilities.csv)
- **Conflicting values:** adult INR 100-150 vs the briefs "50-150"; foreigner INR 200-300; child 5-12 INR 20-50
- **Who says what:** entry_rules records adult INR 100-150 and foreigner INR 200-300 across sources with an explicit conflict note; the child band is INR 20-50. The site brief quoted a 50-150 range, which is not the band the research actually found.
- **Would be resolved by:** The official fee board on www.nainitalzoo.org.in or the management society rate card.

### A14. Tumaria Dam district

- **Record:** ACT-NAI-WATER-012 (act-kumaon.csv)
- **Conflicting values:** Udham Singh Nagar vs Nainital (Ramnagar tehsil)
- **Who says what:** The cited tier-7 source (thekoru.in) titles it Udham Singh Nagar; OSM places the dam beside Phato gate and the 2011 village list puts Maldhan in Ramnagar tehsil, i.e. Nainital district. Row is recorded as Nainital.
- **Would be resolved by:** An irrigation department project page or the district administration gazetteer naming the dam tehsil/district.

### A15. Binsar WLS district

- **Record:** ACT-ALM-LAND-001 (act-kumaon.csv) vs PA-WLS-005 (pa-highlands.csv)
- **Conflicting values:** Almora vs Bageshwar
- **Who says what:** Travel guides and the PA row say Almora (division Binsar WLS Division, Almora); some official PA records are quoted as placing Binsar WLS in Bageshwar district.
- **Would be resolved by:** The forest division notification or the district schedule of the 1988 gazette notification for Binsar WLS.

### A16. Corbett National Park districts

- **Record:** PA-NP-001 (pa-terai.csv)
- **Conflicting values:** Nainital + Pauri Garhwal (state department and most sources) vs Pauri, Nainital and Almora (NTCA)
- **Who says what:** The NTCA briefnote (ntca.gov.in .../corbett.pdf) lists districts as Pauri, Nainital and Almora; forest.uk.gov.in and most sources say Nainital + Pauri Garhwal. The row carries "Nainital; Pauri Garhwal".
- **Would be resolved by:** The Corbett Tiger Reserve boundary notification schedule, or a joint NTCA/state district list, with dates.

### A17. Chopta district

- **Record:** ACT-RPR-CAMP-002 (act-garhwal.csv)
- **Conflicting values:** Rudraprayag (Wikipedia/OSM is_in) vs Chamoli (OSM health facility)
- **Who says what:** Wikipedia ("Villages in Rudraprayag district") and the OSM is_in relation put Chopta in Rudraprayag; an OSM health-facility record for PHC Chopta gives district Chamoli, subdistrict Tharali, block Narayanbagar. Tehsil left blank pending resolution.
- **Would be resolved by:** The Gram Panchayat / tehsil notification for Chopta village, or a single authoritative OSM admin-boundary review.

### A18. OSM admin vs source district - Shivpuri, Nim Beach, Marine Drive

- **Record:** ACT-DD-WATER-001, ACT-DD-WATER-002, ACT-DD-WATER-003 (act-garhwal.csv)
- **Conflicting values:** Tehri Garhwal / Narendra Nagar tehsil (OSM) vs Dehradun (operator + Rishikesh convention)
- **Who says what:** All three rafting put-ins carry coordinates whose OSM nodes sit inside the Tehri Garhwal / Narendra Nagar admin boundary, while the operator pages and the widely used Rishikesh stretch names record them as Dehradun district. Also flagged on ACT-DD-CAMP-002 (Rishikesh riverside camping, OSM admin Tehri/Narendra Nagar).
- **Would be resolved by:** An official tehsil boundary notification (Uttarakhand Revenue) or an OSM boundary fix; the district field needs one authoritative answer before publication.

### A19. OSM admin vs source district - Mussoorie Adventure Park

- **Record:** ACT-DD-LAND-008 (act-garhwal.csv)
- **Conflicting values:** Tehri Garhwal / Dhanaulti tehsil (OSM) vs Dehradun (operator address, Mussoorie)
- **Who says what:** Coordinates are an OSM SubCentre Buranskhanda proxy on the Mussoorie-Dhanaulti road; OSM admin puts it in Tehri Garhwal / Dhanaulti, while the operator address is Mussoorie, Dehradun.
- **Would be resolved by:** The park address on a revenue record or an OSM boundary review of the Mussoorie-Dhanaulti road tehsil line.

### A20. Mohand / Chillawali zone district and state

- **Record:** ACT-DD-SAFARI-002 (act-garhwal.csv) + SF-RAJAJI-005 (safari-zones-terai.csv)
- **Conflicting values:** Dehradun, Uttarakhand vs Uttar Pradesh / Saharanpur (OSM) with a Rajaji NP overlay
- **Who says what:** Booking sites and park guides name the Chillawali (Mohand) tourism zone on the Delhi-Dehradun NH 72A as the Dehradun-side entry; an OSM is_in check for the village node resolves to Uttar Pradesh / Saharanpur with a Rajaji NP overlay. Tehsil left blank for the same reason.
- **Would be resolved by:** The Rajaji Tiger Reserve notification schedule and the district boundary along NH 72A; then a single OSM admin fix.

### A21. Dangling event ID cross-reference (found at merge, not flagged in source prose) — RESOLVED 2026-12-28

- **Record:** EVT-DD-001 (evt-garhwal.csv) `notes`
- **Conflicting values:** the note said the separate state yoga phase was "unconfirmed - see EVT-DEH-019", but no `EVT-DEH-*` ID existed in any of the six event files.
- **Who says what:** the Garhwal event pass originally used the `DEH` district prefix; QUEUE E1 records that IDs were re-keyed `DEH -> DD` to match `research/geo/districts.csv`, and the forward reference was left pointing at the old ID.
- **Resolution:** the intended target exists as `EVT-DD-019` (Uttarakhand Government Yoga Festival, state phase Rishikesh), confirmed before editing. The cross-reference was rewritten to `EVT-DD-019` in evt-garhwal.csv, events/master.csv, events/master.json, rishikesh-tapovan.md and this file. Verified: zero `EVT-DEH-*` tokens remain under `research/`, and events/master.json still parses to 86 records.

## B. Complete inventory of flagged notes (keyword scan)

Every sentence in the source files containing `conflict`, `contradict`, `unverified`, `differ`, `flag`, `dispute`, `inconsistent`, `divergence`, `discrepancy`, `mismatch` or `vs`. Entries covered in section A are repeated here so this inventory is complete. Rows whose only flag is `operating_status = UNVERIFIED` or `confidence = LOW` with no free-text note are not listed individually; they are counted in section C.

### activities

- **ACT-DD-LAND-001** (`act-garhwal.csv`) `price_basis` - GST (operator site pages differ: 3700 on activity pages, 4500 in the Oct-2026 rate table); [Bungee Jumping - Mohan Chatti Jump Zone]
- **ACT-DD-LAND-002** (`act-garhwal.csv`) `price_basis` - GST (operator pages differ 3700-4500); [Giant Swing (Valley Rope Jump) - Mohan Chatti]
- **ACT-DD-LAND-002** (`act-garhwal.csv`) `notes` - Age rule differs between operator pages (12-45 vs 12-55) - conflict noted. [Giant Swing (Valley Rope Jump) - Mohan Chatti]
- **ACT-DD-LAND-003** (`act-garhwal.csv`) `notes` - speed claim conflicts between own pages (140 km/h vs 160 km/h). [Flying Fox (zip-line ride) - Mohan Chatti]
- **ACT-DD-WATER-001** (`act-garhwal.csv`) `notes` - district recorded as Dehradun per operator and Rishikesh convention - conflict flagged for QA. [White-water rafting - Shivpuri to Rishikesh (16 km)]
- **ACT-DD-LAND-006** (`act-garhwal.csv`) `notes` - both are the two genuinely different rope-course experiences for this location. [Rope course - Hikers Adventure Park]
- **ACT-DD-LAND-008** (`act-garhwal.csv`) `notes` - recorded as Dehradun per operator address (Mussoorie) - conflict flagged for QA. [Zipline / Sky Ride - Mussoorie Adventure Park]
- **ACT-DD-LAND-011** (`act-garhwal.csv`) `notes` - Separate record from Rishikesh rappelling (different location). [Rappelling - Mussoorie Adventure Park]
- **ACT-DD-CAMP-002** (`act-garhwal.csv`) `notes` - OSM admin boundary check: Tehri Garhwal / Narendra Nagar - conflict flagged. [Riverside beach camping - Rishikesh]
- **ACT-DD-AIR-001** (`act-garhwal.csv`) `notes` - Two conflicting launch-site claims: Maldevta (dreamadventures.in) and Thano (gloriousresort.com claims flights from Thano up to 5,250 ft). [Paragliding - Maldevta / Thano foothills claim]
- **ACT-DD-AIR-002** (`act-garhwal.csv`) `notes` - Separate unverified claims for Rishikesh and Dehradun (indianexpress.com, travelsetu.com) name no operator or site. [Hot air balloon rides - George Everest Estate, Hathipaon]
- **ACT-DD-AIR-003** (`act-garhwal.csv`) `notes` - Conflict: the MakeMyTrip page titled 'Skydiving in Rishikesh' actually sells 165-ft bungee, SCAD jump and zip products; [Skydiving (OTA claim, no dropzone)]
- **ACT-DD-AIR-003** (`act-garhwal.csv`) `notes` - Logged as UNVERIFIED and never as a destination. [Skydiving (OTA claim, no dropzone)]
- **ACT-DD-LAND-013** (`act-garhwal.csv`) `permissions_required` - entry fee applies (amount unverified) [Caving - Robber's Cave (Guchhupani)]
- **ACT-HAR-SAFARI-001** (`act-garhwal.csv`) `notes` - OSM's Chilla Forest Range Office node resolves to Pauri Garhwal / Yamkeshwar in OSM admin - boundary conflict flagged for QA. [Jeep safari - Rajaji Tiger Reserve, Chilla zone]
- **ACT-HAR-SAFARI-002** (`act-garhwal.csv`) `seasonal_availability` - Reported 15 Oct - 30 Jun by booking sites (differs from other zones) [Safari - Rajaji Jhilmil range / Jhilmil Jheel]
- **ACT-HAR-SAFARI-002** (`act-garhwal.csv`) `price_basis` - reported Indian entry Rs 150 pp + jeep Rs 2,500 per vehicle - unverified [Safari - Rajaji Jhilmil range / Jhilmil Jheel]
- **ACT-HAR-SAFARI-002** (`act-garhwal.csv`) `notes` - District conflict: booking sites place the Jhilmil range in Pauri Garhwal (about 15 km from Chilla gate) while others treat Jhilmil Jheel as a Haridwar-district conservation reserve; [Safari - Rajaji Jhilmil range / Jhilmil Jheel]
- **ACT-UKT-LAND-001** (`act-garhwal.csv`) `notes` - Official NIM site not directly captured in this pass - verification gap flagged. [Mountaineering training and expeditions - NIM Uttarkashi]
- **ACT-UKT-LAND-001** (`act-garhwal.csv`) `notes` - [D6: row itself flags "official NIM site not directly captured"; [Mountaineering training and expeditions - NIM Uttarkashi]
- **ACT-RPR-CAMP-002** (`act-garhwal.csv`) `notes` - CONFLICT: an OSM health-facility record for PHC Chopta gives district Chamoli, subdistrict Tharali, block Narayanbagar - tehsil left blank pending resolution. [Trek-base camping - Chopta (Tungnath / Chandrashila)]
- **ACT-NAI-WATER-010** (`act-kumaon.csv`) `notes` - Treat as unverified. [Naukuchiatal jet skiing]
- **ACT-NAI-WATER-012** (`act-kumaon.csv`) `notes` - CONFLICT: source titles it Udham Singh Nagar; [Tumaria Dam proposed water sports]
- **ACT-PAU-SAFARI-002** (`act-kumaon.csv`) `notes` - District attribution (Pauri vs Nainital for Sonanadi range) not independently confirmed this pass - geometry gap. [Corbett Sonanadi zone safari]
- **OP-G-001** (`operator-register-garhwal.csv`) `notes` - Price tables differ between own pages (3700 vs 4500 for bungee) - both recorded in master. [Jumpin Adventures Pvt Ltd (Jumpin Heights)]
- **OP-G-006** (`operator-register-garhwal.csv`) `notes` - Season, duration and price are absent from the operator page - flagged as a verification gap. [Great Adventure Gangotri (Harsil Valley Rafting)]
- **OP-G-009** (`operator-register-garhwal.csv`) `sponsorship_conflict_check` - not featured - the advertised 7-day price (Rs 2,999) is inconsistent with the market and could not be reconciled. [Sea Hawk Adventures]
- **OP-G-011** (`operator-register-garhwal.csv`) `sponsorship_conflict_check` - featured as the second, genuinely different Rishikesh rope-course experience alongside Hikers Adventure Park (max two per location and activity). [Ganga Valley Adventure (Rishikesh adventure park)]
- **OP-G-013** (`operator-register-garhwal.csv`) `notes` - Fees, zone lists and season dates in master rows come from booking websites (tier 4/5) and conflict between sources (jeep Rs 2,500 vs 3,000 vs 4,800; [Uttarakhand Forest Department - Rajaji Tiger Reserve]
- **OP-G-015** (`operator-register-garhwal.csv`) `sponsorship_conflict_check` - deliberately NOT featured - the skydiving claim has no dropzone evidence and the paragliding claim has conflicting launch sites. [Dream Adventures (Dehradun paragliding claim)]
- **OP-G-015** (`operator-register-garhwal.csv`) `notes` - Registered here so the UNVERIFIED claims in master have a traceable source. [Dream Adventures (Dehradun paragliding claim)]
- **OP-006** (`operator-register-kumaon.csv`) `notes` - Underlying paragliding record is UNVERIFIED, so not featured. [Wildrift Ranikhet Paragliding Camp]
- **OP-008** (`operator-register-kumaon.csv`) `notes` - Tier 1 district-administration confirmation of the Milam route independently supports the flagship record. [Munsiyari Treks and Tours]
- **OP-012** (`operator-register-kumaon.csv`) `notes` - Linked records are UNVERIFIED for daily commercial operation, so not featured. [Nainital Yacht Club]
### wildlife

- **PA-NP-001** (`pa-terai.csv`) `seasonal_closure` - CONFLICT: portal home zone table lists Garjia as Throughout year while pricing page lists 15 Oct - 30 Jun - unresolved. [Corbett National Park]
- **PA-NP-001** (`pa-terai.csv`) `sensitivity_note` - PA centroid only - do not publish finer points for tiger core, breeding/roost sites or the hog-deer habitat patches flagged by NTCA [Corbett National Park]
- **PA-NP-001** (`pa-terai.csv`) `notes` - Gazette View Notice links on forest.uk.gov.in are dead (javascript:void(0)) - gazette notification text unverified. [Corbett National Park]
- **PA-NP-001** (`pa-terai.csv`) `notes` - NTCA briefnote lists districts as Pauri, Nainital and Almora while the state department and most sources say Nainital + Pauri Garhwal - conflict unverified. [Corbett National Park]
- **PA-NP-002** (`pa-terai.csv`) `seasonal_closure` - Season dates for the other five day-visit zones are not published on the official portal - unverified. [Rajaji National Park]
- **PA-NP-002** (`pa-terai.csv`) `notes` - Portal also contains a contradictory line that the park was covered by the tiger reserve in 2017 - conflict with the April 2015 declaration, noted not resolved. [Rajaji National Park]
- **PA-TR-001** (`pa-terai.csv`) `notes` - forest.uk.gov.in states Corbett NP + Sonanadi WLS + buffer together cover 1,28,832 ha (=1288.32 km2) - rounding-level difference. [Corbett Tiger Reserve]
- **PA-TR-002** (`pa-terai.csv`) `notes` - Secondary sources disagree on the exact declaration date (15 April vs 20 April 2015) and round the total to 1075 or 1076 km2 - noted, not resolved. [Rajaji Tiger Reserve]
- **PA-TR-002** (`pa-terai.csv`) `notes` - Official portal claim that the park entered the tiger reserve in 2017 contradicts the 2015 declaration. [Rajaji Tiger Reserve]
- **PA-WLS-001** (`pa-terai.csv`) `seasonal_closure` - CONFLICT: Corbett pricing page and official zone table list Sonanadi as 15 Nov - 15 Jun, while the official Sonanadi zone page states 15 Oct - 15 Jun; [Sonanadi Wildlife Sanctuary]
- **PA-WLS-002** (`pa-terai.csv`) `seasonal_closure` - a monsoon closure is not stated in any source read - unverified [Nandhaur Wildlife Sanctuary]
- **PA-WLS-002** (`pa-terai.csv`) `notes` - the official nandhaurwildlife.uk.gov.in domain did not respond (HTTP timeout) on 2026-12-28 so its content was read from the search index of that same official domain - flag for re-verification. [Nandhaur Wildlife Sanctuary]
- **PA-CR-001** (`pa-terai.csv`) `entry_rules` - Treat visitor entry rules as unverified until the Chakrata division publishes them. [Asan Conservation Reserve]
- **PA-CR-001** (`pa-terai.csv`) `permit_requirements` - no permit regime found for day visits - unverified [Asan Conservation Reserve]
- **PA-CR-001** (`pa-terai.csv`) `notes` - A secondary source gives notification dated 5 August 2005 - the gazette notification itself was not reachable (View Notice link dead), so the exact notification date is unverified. [Asan Conservation Reserve]
- **PA-CR-002** (`pa-terai.csv`) `geometry_source` - a second source quotes E 78 degrees 00' - 78 degrees 15' - extent conflict [Jhilmil Jheel Conservation Reserve]
- **PA-CR-002** (`pa-terai.csv`) `entry_rules` - Full official rule text not located - partially unverified. [Jhilmil Jheel Conservation Reserve]
- **PA-CR-002** (`pa-terai.csv`) `notes` - Notification conflicts: one documentary source cites 5 August 2005 notification no. [Jhilmil Jheel Conservation Reserve]
- **PA-CR-002** (`pa-terai.csv`) `notes` - Coordinate extent conflicts between two sources and no official geometry exists - position confidence LOW. [Jhilmil Jheel Conservation Reserve]
- **PA-CR-003** (`pa-terai.csv`) `notes` - AREA CONFLICT: forest.uk.gov.in lists Pawalgarh Conservation Reserve as 5.82 km2 (tier1) while multiple independent sources give 58.25 km2 or about 5,800 ha / nearly 60 km2 - probable transcription error in the department table, recorded as 58.25 with this conflict flagged for QA. [Sitabani Conservation Reserve]
- **PA-ER-001** (`pa-terai.csv`) `district` - Rajaji-Corbett-Shivalik landscape - component protected areas lie in Dehradun, Haridwar, Pauri Garhwal and Nainital districts (full extent unverified) [Shivalik Elephant Reserve]
- **PA-ER-001** (`pa-terai.csv`) `notes` - Notification year differs across sources (2002 vs 2003) and area 5405 vs 5406 km2 - confidence MEDIUM from two or more independent tier5 sources per DECISIONS D6. [Shivalik Elephant Reserve]
- **PA-NP-003** (`pa-highlands.csv`) `notes` - Area conflict: forest.uk.gov.in 624.60 vs UNESCO/WCMC 630.33 vs OSM polygon 726.03 km2; [Nanda Devi National Park]
- **PA-NP-004** (`pa-highlands.csv`) `permit_requirements` - fees reported INR 150-200 (Indian) and INR 600-800 (foreign) with conflicting 1-day vs 3-day validity; [Valley of Flowers National Park]
- **PA-NP-004** (`pa-highlands.csv`) `notes` - OSM polygon area 81.78 vs official 87.50 km2; [Valley of Flowers National Park]
- **PA-NP-005** (`pa-highlands.csv`) `notes` - Area conflict: forest.uk.gov.in 2390.02 vs WII table 1553 vs OSM polygon 2375.67 km2; [Gangotri National Park]
- **PA-NP-006** (`pa-highlands.csv`) `permit_requirements` - fees reported about INR 150 (Indian) / INR 600 (foreign) valid 3 days - unverified [Govind Pashu Vihar National Park]
- **PA-NP-006** (`pa-highlands.csv`) `notes` - notified_year conflict: forest.uk.gov.in says 1990 while several secondary sources say 1980 (gazette year not read); [Govind Pashu Vihar National Park]
- **PA-NP-006** (`pa-highlands.csv`) `notes` - OSM polygon area 396.49 vs official 472.08 km2; [Govind Pashu Vihar National Park]
- **PA-WLS-003** (`pa-highlands.csv`) `permit_requirements` - fees reported INR 150 / INR 600 for 3 days (unverified) [Govind Pashu Vihar Wildlife Sanctuary]
- **PA-WLS-003** (`pa-highlands.csv`) `notes` - OSM polygon for WLS is 769.22 km2 - boundary discrepancy flagged for QA; [Govind Pashu Vihar Wildlife Sanctuary]
- **PA-WLS-004** (`pa-highlands.csv`) `notes` - area conflict 975.20 (official) vs 957-975 (other sources) vs OSM 999.61 km2; [Kedarnath Wildlife Sanctuary]
- **PA-WLS-005** (`pa-highlands.csv`) `notes` - Area conflict: forest.uk.gov.in 47.07 vs 45.59-47.24 in other sources vs OSM 51.79 km2; [Binsar Wildlife Sanctuary]
- **PA-WLS-006** (`pa-highlands.csv`) `permit_requirements` - fees conflict across sources (reported free vs INR 200 Indian / INR 600 foreign for the adjacent Rajaji entry); [Mussoorie Wildlife Sanctuary]
- **PA-WLS-006** (`pa-highlands.csv`) `notes` - Area conflict: official 10.82 vs OSM polygon 8.55 km2; [Mussoorie Wildlife Sanctuary]
- **PA-WLS-006** (`pa-highlands.csv`) `notes` - OSM polygon centroid falls in Dhanaulti (Tehri Garhwal) while official district is Dehradun and access is from Mussoorie - boundary discrepancy flagged for QA; [Mussoorie Wildlife Sanctuary]
- **PA-WLS-006** (`pa-highlands.csv`) `notes` - entry fee unverified; [Mussoorie Wildlife Sanctuary]
- **PA-WLS-007** (`pa-highlands.csv`) `notes` - notified_year conflict: forest.uk.gov.in 1986 vs 1982 quoted by some lists; [Askot Wildlife Sanctuary]
- **PA-WLS-007** (`pa-highlands.csv`) `notes` - area conflict: official 599.93 vs 600 approx vs OSM 703.41 km2; [Askot Wildlife Sanctuary]
- **PA-BR-001** (`pa-highlands.csv`) `notes` - Area conflict: 6407.03 km2 (MoEFCC table in PIB Nov 2026) vs 5860.69 (earlier official) vs 2236.74 (1988 notification) vs 6740 (ndnp.in) vs 640703 ha UNESCO MAB record; [Nanda Devi Biosphere Reserve]
- **PA-CR-004** (`pa-highlands.csv`) `permit_requirements` - entry fee reported INR 50 per person by one tourism site and free by another - unverified [Nainadevi Himalayan Bird Conservation Reserve]
- **SF-CORBETT-004** (`safari-zones-terai.csv`) `closure_notes` - CONFLICT: home zone table shows Throughout year while pricing page shows 15 Oct - 30 Jun; [Garjia]
- **SF-CORBETT-004** (`safari-zones-terai.csv`) `closure_notes` - entry gate also differs between pages (Garjiya vs Ringora) - both unresolved. [Garjia]
- **SF-CORBETT-006** (`safari-zones-terai.csv`) `closure_notes` - CONFLICT: pricing page and zone table say 15 Nov - 15 Jun; [Sonanadi]
- **SF-RAJAJI-002** (`safari-zones-terai.csv`) `closure_notes` - Official portal lists Motichur as a bookable day-visit zone with up to 30 vehicles per shift but publishes open/close dates only for the Chilla range - season window unverified. [Motichur]
- **SF-RAJAJI-003** (`safari-zones-terai.csv`) `closure_notes` - open/close dates not published - unverified. [Chaurasi Kutiya]
- **SF-RAJAJI-004** (`safari-zones-terai.csv`) `closure_notes` - open/close dates not published - unverified. [Haridwar]
- **SF-RAJAJI-005** (`safari-zones-terai.csv`) `closure_notes` - open/close dates not published - unverified. [Chillawali (Mohand tourism zone)]
- **SF-RAJAJI-006** (`safari-zones-terai.csv`) `closure_notes` - open/close dates not published - unverified. [Ramgarh]
- **SF-NANDHAUR-001** (`safari-zones-terai.csv`) `closure_notes` - season window and tariffs not published in the sources retrieved - unverified. [Surya Devi Zone]
- **SF-NANDHAUR-001** (`safari-zones-terai.csv`) `tariff_note` - Tariff not published in retrieved sources - unverified [Surya Devi Zone]
- **SF-NANDHAUR-002** (`safari-zones-terai.csv`) `closure_notes` - season window and tariffs unverified. [Nandhaur Zone]
- **SF-NANDHAUR-003** (`safari-zones-terai.csv`) `closure_notes` - season window and tariffs unverified. [Kakrali-Senanpani Zone]
- **SF-NANDHAUR-003** (`safari-zones-terai.csv`) `tariff_note` - Tariff not published in retrieved sources - unverified [Kakrali-Senanpani Zone]
- **FAC-002** (`zoos-and-facilities.csv`) `entry_rules` - adult INR 100-150 and foreigner INR 200-300 across sources (conflict); [Bharat Ratna Pt. Govind Ballabh Pant High Altitude Zoo (Nainital Zoo)]
- **FAC-002** (`zoos-and-facilities.csv`) `opening_hours` - weekly closure day CONFLICTING: Monday per District Nainital listings vs Thursday per some 2026 listings [Bharat Ratna Pt. Govind Ballabh Pant High Altitude Zoo (Nainital Zoo)]
- **FAC-003** (`zoos-and-facilities.csv`) `opening_hours` - Trip.com lists 09:00-17:00 (conflict) [Almora Mini Zoo (Almora Zoo; locally also Mrig Vihar / Van Chetna Kendra)]
- **FAC-003** (`zoos-and-facilities.csv`) `seasonal_notes` - Weekly closure CONFLICTING: Tuesday per field video, Monday per aggregator FAQ [Almora Mini Zoo (Almora Zoo; locally also Mrig Vihar / Van Chetna Kendra)]
- **FAC-003** (`zoos-and-facilities.csv`) `evidence_urls` - https://www.etvbharat.com/en/offbeat/hosting-big-cats-at-rescue-centres-in-uttarakhand-is-no-easy-task-but-a-drain-on-coffers-enn26050502423;https://www.newindianexpress.com/india/2026/Aug/07/uttarakhand-rescue-centres-overflow-as-human-wildlife-conflict-intensifies;https://uk.trip.com/travel-guide/attraction/almora/almora-zoo-141258365;https://www.hireacamp.com/places/almora-zoo [Almora Mini Zoo (Almora Zoo; locally also Mrig Vihar / Van Chetna Kendra)]
- **FAC-004** (`zoos-and-facilities.csv`) `evidence_urls` - https://www.etvbharat.com/en/offbeat/hosting-big-cats-at-rescue-centres-in-uttarakhand-is-no-easy-task-but-a-drain-on-coffers-enn26050502423;https://www.newindianexpress.com/india/2026/Aug/07/uttarakhand-rescue-centres-overflow-as-human-wildlife-conflict-intensifies;https://timesofindia.indiatimes.com/city/dehradun/uttarakhands-wildlife-rescue-centres-strained-beyond-capacity/articleshow/127723850.cms [Ranibagh Rescue Centre]
- **FAC-004** (`zoos-and-facilities.csv`) `notes` - CONFLICT: a 2023 report describes the rescue centre as being at Nainital Zoo - attribution of Ranibagh vs zoo location unresolved; [Ranibagh Rescue Centre]
- **FAC-005** (`zoos-and-facilities.csv`) `evidence_urls` - https://www.etvbharat.com/en/offbeat/hosting-big-cats-at-rescue-centres-in-uttarakhand-is-no-easy-task-but-a-drain-on-coffers-enn26050502423;https://www.newindianexpress.com/india/2026/Aug/07/uttarakhand-rescue-centres-overflow-as-human-wildlife-conflict-intensifies;https://timesofindia.indiatimes.com/city/dehradun/uttarakhands-wildlife-rescue-centres-strained-beyond-capacity/articleshow/127723850.cms [Chidiyapur (Chiriyapur) Rescue Centre]
- **FAC-006** (`zoos-and-facilities.csv`) `evidence_urls` - https://corbettgov.org/rescue.html;https://www.newindianexpress.com/india/2026/Aug/07/uttarakhand-rescue-centres-overflow-as-human-wildlife-conflict-intensifies;https://timesofindia.indiatimes.com/city/dehradun/uttarakhands-wildlife-rescue-centres-strained-beyond-capacity/articleshow/127723850.cms [Dhela Rescue and Rehabilitation Centre (Corbett Tiger Reserve)]
- **FAC-009** (`zoos-and-facilities.csv`) `entry_rules` - INR 10 adult / INR 5 child at 2016 launch vs INR 60 adult / INR 30 child in 2023 listings (conflict); [Lachhiwala Nature Park (Butterfly Park and Shivalik Herbal Garden)]
- **FAC-011** (`zoos-and-facilities.csv`) `recognised_under` - any conservation-reserve notification unverified - see W1) [Sitabani Eco Tourism Zone (Sitabani buffer safari area)]
- **FAC-011** (`zoos-and-facilities.csv`) `notes` - CONFLICT: some listicles call it Sitabani Conservation Reserve - notification status NOT verified here (belongs to W1 PA sweep). [Sitabani Eco Tourism Zone (Sitabani buffer safari area)]
- **FAC-012** (`zoos-and-facilities.csv`) `notes` - UNVERIFIED - NOT CONFIDENTLY CLASSIFIED: sole evidence is OSM tagging (tourism=zoo, zoo=wildlife_park) at Corbett Falls; [Corbett Falls Ecopark]
- **FAC-012** (`zoos-and-facilities.csv`) `notes` - Flagged for QA before publication - downgrade or delete if corroboration fails [Corbett Falls Ecopark]
### events

- **EVT-DD-001** (`evt-garhwal.csv`) `notes` - OSM admin boundary places Swargashram in Yamkeshwar (Pauri Garhwal) while the organiser addresses it Rishikesh/Dehradun district - flagged for QA. [International Yoga Festival 2027]
- **EVT-DD-002** (`evt-garhwal.csv`) `notes` - OSM places that village in Yamkeshwar block Pauri Garhwal while UTDB/press call the venue Rishikesh - district flagged for QA. [14th National Canoe Slalom Championship]
- **EVT-DD-005** (`evt-garhwal.csv`) `notes` - OSM admin boundary places Swargashram in Yamkeshwar (Pauri Garhwal) while the organiser addresses Rishikesh/Dehradun - flagged for QA. [Ganga Aarti at Parmarth Niketan Swargashram Rishikesh]
- **EVT-DD-021** (`evt-garhwal.csv`) `notes` - CONFLICT: the brief said Chamoli; [Bissu Mela Jaunsar-Bawar]
- **EVT-CHM-004** (`evt-garhwal.csv`) `source_evidence` - UNESCO element listing page not yet captured - flag for QA before raising confidence. [Ramman festival Saloor-Dungra]
- **EVT-CHM-004** (`evt-garhwal.csv`) `notes` - D6 LOW: single secondary source and the UNESCO element page was not captured - flag before raising confidence. [Ramman festival Saloor-Dungra]
- **EVT-HAR-004** (`evt-garhwal.csv`) `source_evidence` - Annual river festival but panchang sources conflict for 2027 and no official notice was found || claim: yatratotemples.in and ganeshaspeaks.com table give 13 June 2027 while ganeshaspeaks prose states 25 June 2027; [Ganga Dussehra Haridwar and Rishikesh]
- **EVT-HAR-004** (`evt-garhwal.csv`) `notes` - panchang conflict 13 vs 25 June 2027 unresolved. [Ganga Dussehra Haridwar and Rishikesh]
- **EVT-RPR-001** (`evt-garhwal.csv`) `source_evidence` - 2026 doli was flagged off from Ukhimath on 19 April 2026 (IANS via thehawk.in) [Kedarnath Rath Yatra (Panchmukhi Doli Yatra)]
- **EVT-PAU-004** (`evt-garhwal.csv`) `notes` - CONFLICT: ID prefix PAU is provisional - district not established; [Ganga Salil (fair)]
- **EVT-PAU-005** (`evt-garhwal.csv`) `notes` - CONFLICT: ID prefix PAU is provisional - district not established; [Martola (fair)]
- **EVT-PAU-006** (`evt-garhwal.csv`) `notes` - CONFLICT: ID prefix PAU is provisional - district not established; [Shrungi (fair)]
- **EVT-PAU-007** (`evt-garhwal.csv`) `notes` - which mela the brief means is unresolved (cultural fair vs the documented Rojgar employment mela), so venue and coordinates are left empty. [Kotdwar Kotdwal mela]
- **EVT-NAI-003** (`evt-kumaon.csv`) `notes` - organiser page lists 21K/10K/5K/community run for 2027 while a press report says the headline race becomes 42K from 2027 (conflict - organiser page used); [Nainital Monsoon Mountain Marathon (NM3)]
- **EVT-CHM-002** (`evt-kumaon.csv`) `notes` - end date conflicting across reports (returned to Kurud 23 Sep; [Nanda Devi Badi Jat 2026 (Kurud committee)]
- **EVT-CHM-004** (`recurring-garhwal.csv`) `editions_evidence` - UNESCO element listing page not yet captured - flag for QA before raising confidence. [Ramman festival Saloor-Dungra]
- **EVT-HAR-004** (`unconfirmed-garhwal.csv`) `reason_unconfirmed` - Annual river festival but panchang sources conflict for 2027 and no official notice was found [Ganga Dussehra Haridwar and Rishikesh]
- **EVT-RPR-001** (`unconfirmed-garhwal.csv`) `stale_url_or_claim` - 2026 doli was flagged off from Ukhimath on 19 April 2026 (IANS via thehawk.in) [Kedarnath Rath Yatra (Panchmukhi Doli Yatra)]
- **EVT-CPW-002** (`unconfirmed-kumaon.csv`) `reason_unconfirmed` - 2026 window reported inconsistently [Purnagiri Mela Tanakpur]
- **EVT-CHM-002** (`unconfirmed-kumaon.csv`) `reason_unconfirmed` - end date conflicting across reports (23 / 25 / 30 September 2026) and no future Badi Jat announced [Nanda Devi Badi Jat 2026 (Kurud committee)]

## C. Counts

| dataset | flagged sentences | records carrying at least one flag |
|---|---|---|
| activities | 34 | 28 |
| wildlife | 68 | 39 |
| events | 20 | 14 |

- `operating_status = UNVERIFIED` rows in activities/master.csv: 52 of 133.
- `confidence = LOW` rows: activities 59, protected areas 0, facilities 6, safari zones 1, events 50.
