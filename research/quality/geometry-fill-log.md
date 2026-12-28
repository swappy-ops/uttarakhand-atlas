# QA1 geometry fill log — Phase 2

Date: 2026-12-28
Scope: 65 rows in `research/quality/missing-coordinates.csv`. 19 filled, 46 left blank.
Only `latitude`/`longitude` (or `lat`/`lon`), `coordinates_precision` and `geometry_type` were written.
No other column, no other file (except `missing-coordinates.csv` markers and the three JSON mirrors) was touched.

## Endpoints actually reachable from this network (B6 updated by this pass)

- Overpass: `https://maps.mail.ru/osm/tools/overpass/api/interpreter` (worked, but 504s on wide bbox+regex queries), `https://overpass.private.coffee/api/interpreter` (worked for cheap exact-name queries, 504 on heavy ones), `https://overpass.kumi.systems/api/interpreter` (intermittent). **`https://overpass.osm.ch/api/interpreter` is the Swiss instance and returns 0 hits for Uttarakhand — do not trust it as a fallback.** Main `overpass-api.de` still 406.
- Nominatim `https://nominatim.openstreetmap.org/{search,reverse}` **worked this pass** (B6 said "Access denied" before): 1 attempt per name, 1.2 s pacing, no retries needed.
- Photon `https://photon.komoot.io/api/` worked.
- Wikipedia/Wikidata API: worked but hard rate-limits (HTTP 429 after ~4 calls from this IP) — batch small, pace slowly.
- `r.jina.ai/<url>` for cited source pages: worked for corbettgov.org, almoraonline.com, indiatravelogue.com, citybit.in, nainital.nic.in, ataliganga.com, aninews.in, hireacamp.com. Blocked/empty: bhaskar.com, trip.com.

## Rows FILLED (19) — record_id | lat | lon | precision | source | date

All coordinates below were read from the named source on 2026-12-28. `FULL` = the file's own vocabulary for an exact OSM feature-node coordinate (activities file uses only FULL/COARSE; events and facilities files have no precision column).

### activities (8 of 22)

1. `ACT-DD-LAND-001` | 30.0640866 | 78.4020059 | FULL | Overpass `https://maps.mail.ru/osm/tools/overpass/api/interpreter` → OSM node `6911423686` name="Jumping Heights" name:en="Jumpin Heights" tourism=attraction (https://www.openstreetmap.org/node/6911423686); 1.5 km from OSM hamlet "Mohanchatti" 30.0630214,78.3871293 | 2026-12-28
2. `ACT-DD-LAND-002` | 30.0640866 | 78.4020059 | FULL | same node as #1 (same site) | 2026-12-28
3. `ACT-DD-LAND-003` | 30.0640866 | 78.4020059 | FULL | same node as #1 (same site) | 2026-12-28
4. `ACT-NAI-SAFARI-005` | 29.5735441 | 79.0907488 | FULL | Overpass (mail.ru) → OSM node `342108414` barrier=gate name="Durgadevi Gate" (https://www.openstreetmap.org/node/342108414) | 2026-12-28
5. `ACT-CPW-CAMP-001` | 29.42825 | 80.10681 | FULL | Overpass (mail.ru) → OSM node `342102629` place=village name="Abbot Mount"; second OSM object, node `6414395016` natural=peak "Abbot Mount" 29.4282259,80.1089358, 200 m away; Photon `https://photon.komoot.io/api/?q=Abbott+Mount+Lohaghat` returns the same two | 2026-12-28
6. `ACT-CPW-LAND-001` | 29.42825 | 80.10681 | FULL | same node as #5 | 2026-12-28
7. `ACT-PID-LAND-003` | 29.687762 | 80.0940634 | FULL | Overpass (mail.ru) → OSM node `11486963969` amenity=place_of_worship name="Patal Bhupaneshwar Cave Temple" addr:postcode=262522 (https://www.openstreetmap.org/node/11486963969); sits 6 km NE of Gangolihat town (Wikidata Q2080817 = 29.6572222,80.0402778), consistent with the record's Gangolihat tehsil, Pithoragarh | 2026-12-28
8. `ACT-RPR-LAND-003` | 30.3020107 | 79.0051581 | FULL | Overpass (mail.ru) → OSM way `233234807` amenity=place_of_worship name="Koteshwar Mahadev Mandir" in Rudraprayag; Photon `https://photon.komoot.io/api/?q=Koteshwar+cave+Rudraprayag` returns the same way. Name+tehsil match only — the "cave" attribute of the temple is not verified by the source used | 2026-12-28

### wildlife — facilities (1 of 6); protected areas (0 of 2)

9. `FAC-011` (Sitabani Eco Tourism Zone) | 29.4079998 | 79.2226044 | (no precision column in this file) | Overpass (mail.ru) → OSM node `8424495506` amenity=place_of_worship name="Sitavani"; 40 m from OSM node `12750131001` "Prachin Valmiki Luv Kush Sitabani Ashram" (29.4082371,79.2223093), both on OSM way `1242200261` "Bhandarpani Sitavani Road", 9.4 km NE of Ramnagar — matches the record's settlement text "Sitabani (Bhandarpani-Sitavani road area, north-east of Ramnagar)". Nominatim `https://nominatim.openstreetmap.org/search?q=Sitabani,+Ramnagar,+Uttarakhand` returns the ashram node | 2026-12-28

### events (10 of 35)

10. `EVT-DD-008` (Vasantotsav, Lok Bhavan) | 30.352921 | 78.044659 | Wikipedia infobox coordinate of https://en.wikipedia.org/wiki/Lok_Bhavan,_Dehradun (retrieved through `https://en.wikipedia.org/w/api.php?action=query&prop=coordinates&titles=Lok%20Bhavan,%20Dehradun&format=json`); article text confirms it is the Governor's House, Dehradun — the building named in the record's tier-1 governoruk.gov.in notice. Corroborated 85 m away by OSM node `12119787001` "Raj Bhavan Uttarakhand" 30.3536734,78.0442706 | 2026-12-28
11. `EVT-DD-012` (Himalayan Adventure Challenge, Atali Ganga) | 30.0690778 | 78.4576724 | Overpass (mail.ru) → OSM node `14082473389` tourism=hotel name="Atali Ganga" addr="Milestone 30, Badrinath Road, Singthali, Rishikesh, 249192"; the venue's own site https://ataliganga.com/ publishes the identical address line ("Milestone 30, Badrinath Marg, Singtali, Rishikesh, Uttarakhand 249192") and describes the property as Aquaterra Adventures' Rishikesh base — the organiser named in the record | 2026-12-28
12. `EVT-DD-017` (Landour Literature Festival) | 30.47 | 78.10 | Wikipedia infobox coordinate of https://en.wikipedia.org/wiki/Landour (settlement-level, 2 dp). Corroborated within ~1.2 km by OSM Landour POIs: `3160886809` "Char Dukan" 30.4608016,78.0952379, `583884416` "Landour Community hospital" 30.4589803,78.0951087, `4211929745` "Landour Bakehouse" 30.4568405,78.1022389 | 2026-12-28
13. `EVT-CHM-004` (Ramman, Saloor-Dungra) | 30.5069688 | 79.5269168 | Overpass (mail.ru) → OSM node `7833130307` place=hamlet name="Dungra" (one of the two festival villages). **Saloor itself is not an OSM/Nominatim object** (Nominatim `Saloor, Chamoli` → NONE); corroboration for the pair: OSM node `8227397922` "SubCentre, Saluddungra" addr:district=Chamoli at 30.5110697,79.5208392, 700 m away. Point is village-level for a two-village venue | 2026-12-28
14. `EVT-PAU-002` (Binsor Mela, Bindeswer Mahadev temple) | 30.016764 | 79.1619605 | Overpass (mail.ru) → OSM node `7863886211` place=hamlet + amenity=place_of_worship name="Bindeshwar Mahadev"; **district verified**: Nominatim reverse `https://nominatim.openstreetmap.org/reverse?lat=30.016764&lon=79.1619605&format=json&zoom=10` → "Thailisain, Pauri Garhwal, Uttarakhand" — matches the record's district and "remote district border" description | 2026-12-28
15. `EVT-UKT-001` (Dayara Winter Carnival) | 30.8376992 | 78.5649174 | Overpass (mail.ru) → OSM way `750616379` place name="Dayara" (settlement). Alternative feature 1.7 km SW: OSM way `957453100` natural=fell "Dayara Bugyal" 30.8299381,78.5496417 — the record calls Dayara "a high meadow", so either point is inside the same 2 km venue area; the settlement node was chosen | 2026-12-28
16. `EVT-NAI-009` (Uttaraini Mela, Chitrashila Ranibag) | 29.2871054 | 79.5484132 | Overpass (mail.ru) → OSM node `6330925947` place=village name="Ranibagh" (same node already used for FAC-004 Ranibagh Rescue Centre). Venue confirmed by the record's own source https://www.citybit.in/india/uttarakhand/nainital-uttarakhand-history-culture-and-attractions-of-nainital: "Uttaraini Mela … at Chitrashila near Ranibag". Chitrashila itself is not mapped (Nominatim `Chitrashila, Nainital` → NONE), so the point is village-level | 2026-12-28
17. `EVT-ALM-006` (Gananath Mela) | 29.7656067 | 79.6787953 | Nominatim `https://nominatim.openstreetmap.org/search?q=Gananath,+Uttarakhand` → "Gananath, Almora, Uttarakhand, 263637" = OSM node `7908577863` place=hamlet. Distance conflict resolved: sources say "47 km from Almora" (almora.nic.in tier 1, indiatravelogue, almoraonline) which is a ROAD distance — almora.nic.in also gives Pantnagar airport 174 km from Takula and 127 km from Almora, i.e. Takula is 47 km by road; the OSM hamlet is 4.2 km from Takula (Nominatim `Takula, Uttarakhand` → 29.7320546,79.6994483), matching the sources' "5 km track from Takula to Gana Nath" | 2026-12-28
18. `EVT-ALM-010` (Doonagiri Mela) | 29.7967219 | 79.4512245 | Overpass (mail.ru) → OSM node `6192376992` amenity=place_of_worship name="Maa Dunagiri Temple" (religion=hindu), inside OSM village "Dunagiri" node `342105038` 29.80316,79.45038 — the record's "Doonagiri Durga temple". Source's "52 km away from Ranikhet" (almoraonline.com/almora-festivals) is a road distance via Dwarahat, which that same page puts at 38 km from Ranikhet; straight-line Ranikhet→Dunagiri is 16.5 km | 2026-12-28
19. `EVT-PID-002` (Mosta Devata Temple Mela) | 29.6259974 | 80.1956248 | Overpass (mail.ru) → OSM node `6602315185` historic=monument name="Mostamanu Temple". Identity confirmed against the record's own cited source: `https://citypithoragarh.com/?s=Mosta` returns "Mostamanu Temple, Pithoragarh – Sacred Abode of Rain God **Mosta Devta**" and a "Mostamanu Mela" item, so Mosta Devata = Mosta Devta = Mostamanu | 2026-12-28

## Rows NOT filled (46) — record_id and why

### activities (14)

- `ACT-DD-AIR-003` — no licensed civilian dropzone exists anywhere in Uttarakhand (D3, B3); there is no venue to geocode.
- `ACT-HAR-SAFARI-002` — district/feature conflict unresolved: Chilla (Rajaji range office, OSM node `9835342945` 29.973475,78.209560) and the dataset's own Jhilmil Jheel CR centroid (PA-CR-002, 29.683333,78.208333) are ~33 km apart; no OSM, Nominatim or Wikipedia object named "Jhilmil" exists (Nominatim/OVERpass both empty), and PA-CR-002's own extent is disputed (E 78°00′–78°15′ vs E 78°10′–78°15′). Filling would pick one side of the conflict.
- `ACT-PAU-AIR-001` — no launch site named in any source (pauri.nic.in lists "Aero-sports" without detail).
- `ACT-NAI-AIR-001` — "Pandeygoan"/"Jangligaon" not in OSM (Overpass bbox + name queries), not in Photon, not in Nominatim (NONE).
- `ACT-NAI-LAND-001`, `ACT-NAI-LAND-002`, `ACT-NAI-LAND-003`, `ACT-NAI-LAND-006` — Charkhet and the Mountain Magic Adventure Village are not in OSM or Nominatim (Nominatim NONE; Overpass bbox 29.30–29.55/79.35–79.65 returns no "Charkh*" place node).
- `ACT-NAI-LAND-004` — "BaraPathhar" and "Camels Back" not found in OSM (Overpass name queries over Nainital bbox) or Nominatim (NONE); Photon only returns unrelated matches.
- `ACT-NAI-LAND-005` — venue is an OTA label ("Nainital adventure arena"); no site is named in any source.
- `ACT-NAI-LAND-007` — no site named beyond the town of Nainital; a town-centre point would be a proxy, which the brief forbids.
- `ACT-USN-WATER-002` — Giri Sarovar / Giri Tal not in OSM, Photon or Nominatim (Photon returned only a West Bengal lake and Kashipur in Madhya Pradesh).
- `ACT-USN-WATER-003` — river stretch (Kosi and Pilakhar); no beat or access point is identified by any source.
- `ACT-PAU-SAFARI-002` — "Vatanvasa" not in OSM or Nominatim (NONE); the Sonanadi WLS polygon centre (29.638297,78.648190, already stored on PA-WLS-001) is not the gate, so it would misplace the entry point by an unknown distance.

### wildlife — protected areas (2)

- `PA-CR-003` Sitabani Conservation Reserve — the row's own `sensitivity_note` (tiger/elephant corridor: "leave geometry empty until an official boundary or gazette coordinate is obtained") and the work-list plan both require official geometry (B4/B7). Only non-official place nodes exist in the Sitabani area (OSM "Sitavani" 29.4080,79.2226); none of them is the reserve. Deliberately left blank per D4. Note: FAC-011 in the same landscape was filled because it is a publicly advertised jeep-safari zone whose location operators publish; the conservation reserve row was not, because its row forbids approximation.
- `PA-ER-001` Shivalik Elephant Reserve — landscape unit of 5,406 km²; no official geometry in any open source (B4/B7) and its `sensitivity_note` forbids publishing internal corridor coordinates. Any point would be an invented centroid of a landscape, not a sourced location.

### wildlife — facilities (5)

- `FAC-003` Almora Mini Zoo — no OSM object (Overpass tourism=zoo and name queries over Almora bbox, 0 hits), Nominatim NONE, Photon only false matches (Mumbai/Argentina). hireacamp.com gives only "4.9 km from Almora on the Almora-Barechhina Road"; a point cannot be derived from a distance without interpolation.
- `FAC-005` Chidiyapur (Chiriyapur) Rescue Centre — not in OSM (bbox queries), Photon NONE, Nominatim NONE.
- `FAC-007` Corbett Interpretation Centre — official page https://corbettgov.org/interpretation.html gives no location (fetched this pass); no OSM/Nominatim object.
- `FAC-008` Corbett Butterfly Park (Kyari) — official page https://corbettgov.org/butterfly.html confirms Kyari village but gives no coordinates; every OSM/Nominatim "Kyari" is in Garhwal (Tehri/Chamoli/Uttarkashi/Uttarkashi), none near Ramnagar (29.3–29.6/78.9–79.4).
- `FAC-010` Nature Education Centre, Jolly Grant — ANI confirms "Nature Education Centre in Jolly Grant, Dehradun" but no source gives a point; OSM/Nominatim have only `way/142216652` "Dehradun Jolly Grant Airport" (30.1921426,78.1815117). Using the airport as the centre would be a wrong-feature proxy.

### events (25)

- `EVT-DD-003` — 2027 start/finish venue not published by the organiser.
- `EVT-HAR-003` — route/region event (yatra routes and ghats across Haridwar), no single point.
- `EVT-DD-021` — region-wide festival across the 39 khatos of Jaunsar-Bawar, no single point.
- `EVT-PAU-001` — fair spread over several villages (Dadamandi, Thalnadi and others), no single point.
- `EVT-TGH-003` — valley-wide fair (Aglar valley), no single point.
- `EVT-DD-009` — 2026 venues not named in any source.
- `EVT-DD-011` — venue not stated in the cited DD News report (bhaskar/DD News fetches blocked).
- `EVT-DD-013` — route/region event; start point not published.
- `EVT-DD-016` — venue not stated in the secondary calendar.
- `EVT-DD-018` — no venue in any source.
- `EVT-DD-019` — state-phase venue unconfirmed.
- `EVT-HAR-004` — the event name covers Haridwar and Rishikesh (two cities) and no ghat is named in the sources; single-point fill impossible.
- `EVT-UKT-002` — region event (Niti Valley), no start point sourced.
- `EVT-UKT-003` — route event Mana Pass → Auli via Badrinath and Joshimath, no single point.
- `EVT-PAU-004`, `EVT-PAU-005`, `EVT-PAU-006` — existence-only leads with no source at all; district itself is unestablished.
- `EVT-PAU-007` — event identity unresolved (which Kotdwar mela); a Kotdwar town point would be a district-HQ-style proxy.
- `EVT-PID-004` — route/region pilgrimage (Chhiplakote → Brahmkund via Barmano and Bunga), no single point.
- `EVT-CHM-002` — route/region pilgrimage (Siddhpeeth Kurud → Homkund), no single point.
- `EVT-NAI-012`, `EVT-ALM-011`, `EVT-ALM-012`, `EVT-ALM-013` — existence-only leads, no venue sourced (ALM-011 has organiser Instagram only).
- `EVT-USN-004` — "Chaiti temple" not in OSM or Nominatim (NONE); the only related node, OSM `13251226901` "Maa Bala Sundari Mandir" 29.2031535,78.9827378, is the procession's *start*, not the Chaiti temple named as the venue (bhaskar.com article blocked, 244-byte stub).

## Coordinates considered and REJECTED as suspicious

- `Kurud` from the Wikipedia API → 20.8300, 81.7200. That is Chhattisgarh, outside the Uttarakhand bbox; rejected (EVT-CHM-002 is a route event anyway and was left blank).
- Photon "Almora Zoo" → 19.0375,72.9255 (a house in Mumbai), -46.7979,-67.9502 (Argentina) and other false matches; rejected.
- Photon "Giri Tal Kashipur" → Kashipur in Madhya Pradesh (26.2994,77.8085 etc.); rejected — wrong state.
- Photon "Jhilmil Jheel" → "Jhelmiya", Rajasthan (26.2905,75.4723); rejected.
- OSM "Gananath" hamlet initially read as contradicting the sources (12 km straight-line vs "47 km from Almora") and OSM "Dunagiri" likewise (16.5 km vs "52 km from Ranikhet"). Both were kept only after the distances were shown to be ROAD distances that the sources themselves pin to Takula (47 km) and Dwarahat (38 km from Ranikhet). If either road-distance reading is wrong, these two rows are the first to re-check.
- Using the Sonanadi WLS centroid for `ACT-PAU-SAFARI-002`, the Chilla/Jhilmil CR points for `ACT-HAR-SAFARI-002`, the Jolly Grant airport way for `FAC-010`, the Nainital town point for `ACT-NAI-LAND-007`, and the Maa Bala Sundari temple for `EVT-USN-004` — all rejected as feature proxies rather than sourced venue points.

## Validation run after the writes

- All 11 owned CSVs parse; headers unchanged; row counts unchanged (activities 133 = 57 + 76, protected areas 21 = 10 + 11, facilities 12, events 86 = 43 + 43, work list 65).
- JSON parity: `activities/master.json` 133, `wildlife/protected-areas.json` 21, `events/master.json` 86 — keys equal the CSV header order and values equal the CSV cells for every row (regeneration is byte-identical to the previous file when the CSV is unchanged, verified before writing).
- Half-pairs (one of lat/lon present, the other blank): 0.
- Bbox check (lat 27.0–31.5, lon 77.5–81.5): 0 violations across every filled row in every file.
