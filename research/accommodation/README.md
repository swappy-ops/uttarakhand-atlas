# Accommodation dataset (added 2026-12-28)

Scope added after Phase 2 publication: accommodation on the Uttarakhand atlas. This directory holds the whole dataset. Nothing outside `research/accommodation/` and appended rows in `research/sources/phase-2-source-register.csv` was created or changed.

## Files and layout choice

I chose the **single-file layout** (one schema, one file, `accommodation_type` column), as instructed:

| File | Rows | What it is |
|---|---|---|
| `accommodation.csv` | 669 | Every accommodation point/record, all types, one shared header |
| `homestay-district-counts.csv` | 69 | District-level **registration/inventory counts** (homestay 62, hotel 7), `accommodation_type` column present |
| `README.md` | - | This file |

There is no `homestays.csv`: the file was never written before the scope widened, so there was nothing to fold in or delete. No existing file in the project was modified.

`accommodation.csv` header (exactly as specified):
`accommodation_id,name,accommodation_type,district_code,district,settlement,lat,lon,coordinates_precision,registration_status,registration_evidence,source_tier,confidence,last_verified,evidence_urls,notes`

IDs are `ACC-<district_code>-<seq>` sequential per district (codes from `research/geo/districts.csv`). Every row carries `last_verified = 2026-12-28` and at least one evidence URL.

## Rows per type

| accommodation_type | rows | with coordinates | named |
|---|---|---|---|
| hotel | 385 | 385 | 365 |
| guest_house | 152 | 152 | 138 |
| hostel | 108 | 108 | 95 |
| homestay | 8 | **0** | 8 |
| chalet | 9 | 9 | 9 |
| apartment | 4 | 4 | 4 |
| motel | 3 | 3 | 3 |
| bed_and_breakfast | 0 | - | - |
| **total** | **669** | **661** | 622 (47 rows are unnamed OSM elements) |

District spread: DD 140, TGH 112, NAI 102, PAU 75, CHM 44, HAR 43, UKT 38, ALM 32, RPR 28, USN 20, BGS 15, PID 11, CPW 9.

## How it was gathered

1. **OpenStreetMap, bbox query** (27.0-31.5 N / 77.5-81.5 E), run 2026-12-28 against `https://overpass.kumi.systems/api/interpreter` (mirror; the main `overpass-api.de` POST returns 406 from this network). Query: `tourism=hotel|guest_house|hostel|motel|bed_and_breakfast|chalet|apartment` plus `amenity=guest_house`, on nodes and ways, `out center tags`. 1,300 elements returned.
   - `tourism=alpine_hut` (11 in bbox) was queried but **excluded**: alpine hut is not in the agreed type vocabulary and is not a homestay/hotel/guest house.
   - **639 of the 1,300 fell outside the 13 Uttarakhand district polygons and were dropped** (the rectangular bbox also covers Uttar Pradesh, Nepal, Tibet and Himachal Pradesh). Nothing outside the state is in the file.
   - `bed_and_breakfast`: 0 elements. `tourism=homestay` / `homestay=*`: 0 elements anywhere in the bbox.
2. **District assignment**: point-in-polygon against OSM `admin_level=5` district relations (the 13 Uttarakhand districts, boundary ways stitched into closed rings, even-odd rule). Every row's `notes` says so. Rows whose point falls in no district were excluded, never guessed.
3. **Settlement**: OSM `addr:village` / `addr:city` / `addr:suburb` / `place`, blank when absent (blank stays blank).
4. **The 8 homestays** come from the state tourism department's own listing page, `https://www.uttarakhandtourism.gov.in/homestaylisting` (fetched 2026-12-28): name + place label only. The page publishes **no coordinates**, so these rows have blank `lat`/`lon`/`coordinates_precision`. A name search of the same 8 names against OSM returned **0 matches**, so no coordinate exists in any open source for them.
5. **Registration status**: OSM does not record registration under the Uttarakhand rules, so every OSM row is `registration_status = UNVERIFIED`, `source_tier 6`, `confidence LOW` (DECISIONS D6). The 8 official-listing rows are `LISTED_ON_OFFICIAL_PORTAL`, `source_tier 1`, `confidence MEDIUM`. **No row claims to be a registered unit unless a government source says so.**
6. **Counts** (`homestay-district-counts.csv`) come from four separate sources, each labelled in `year_of_figure` and `notes` (see below). They are never averaged or merged.

## How strong each type is (plainly)

- **Hotels — strongest on points, weak on facts.** 385 OSM nodes with real coordinates, concentrated in Dehradun, Nainital, Tehri Garhwal and Pauri Garhwal. But it is OSM-only: no registration status, no star classification, no room counts, and coverage is patchy (Pithoragarh has 11 accommodation points in total across all types, which is clearly an under-map, not a reality). **No official district-wise hotel registration count exists** that I could find; the only state-run inventory is GMVN (7 Garhwal districts, counted in the counts file).
- **Guest houses — same shape as hotels, thinner.** 152 OSM nodes, same single-source limitation, and no published registration counts. In hill towns a guest house is often the same premises as a homestay or hotel; where a record was genuinely one entity listed once, it is recorded once under the type its own source uses, with the ambiguity in `notes`. No duplicate name+coordinate pairs exist in the file (checked: 0 exact coordinate duplicates).
- **Homestays — the weakest part of this dataset, by a wide margin.** 8 rows, **all without coordinates**, all from one page of the state tourism portal. There is no open coordinate source for registered homestays anywhere: OSM has zero homestay-tagged elements in the state, the state portal lists names without positions, and the national NIDHI portal is not scrapeable here. **No homestay can currently be plotted on the map.** The real homestay information in this dataset is in the counts file, not in `accommodation.csv`.
- `hostel` (108), `chalet` (9), `apartment` (4), `motel` (3) are carried as their own types for completeness; they are OSM-only and were not researched individually.

## The counts file and what each number counts

`homestay-district-counts.csv` keeps four **separate** blocks (do not add them together):

1. **`2023-24` / `2024-25` (5 districts: PID, ALM, TGH, PAU, HAR), tier 1, HIGH (PID MEDIUM).** District Tourism Development Officer letters to UTDB, July 2025, published on `uttarakhandtourism.gov.in/page/market-research-and-statistics`. These are **registered units per financial year (urban + rural, Gold/Silver/Bronze)**, i.e. a flow for that year. Caution recorded in the file: the portal's PDF **file names do not match the letters inside** for three of them (the file `almora_(2).pdf` contains the Pithoragarh letter, `paudi-gehhwal.pdf` contains the Almora letter, `pithoragarh.pdf` contains the Pauri Garhwal letter); each row cites the URL where that district's letter was actually retrieved. The Pithoragarh letter also prints a 2024-25 Gold row that contradicts its own total row; the total was used and the conflict is in `notes`.
2. **`March 2019` (all 13 districts), tier 1, HIGH.** Official state table `HomeStayListMarch2019.pdf`, text-extracted: 1,022 registered units state-wide (267 urban + 755 rural). This is the most recent **complete all-district official snapshot** I could find.
3. **`2018-19` / `2019-20` / `2020-21` (all 13 districts), tier 7, LOW.** Table 1 of Joshi & Bahuguna, *Journal of Tourism Insights* (2023), sourced there to Uttarakhand Tourism - this is the "965 / 1,262 / 437" table. Recorded as printed, with two source defects flagged: the published 2019-20 column total (1,262) does not equal its own district rows (1,264), and the 2020-21 total (437) does not equal its rows (537).
4. **`2026 (site count)` hotel (7 Garhwal districts), tier 1, MEDIUM.** GMVN (state enterprise) bookable stays per district from `gmvnonline.com`: Chamoli 22, Uttarkashi 19, Rudraprayag 22, Pauri 8, Dehradun 7, Tehri 6, Haridwar 4 (site total 88 across the seven Garhwal districts; "90+" elsewhere is marketing). This is an **inventory of state-run properties, not a registration figure**. GMVN does not operate in Kumaon, so there are no Kumaon rows.

**No `guest_house` count rows exist**: no district-wise guest-house registration figure is published anywhere I could reach.

## Reconciling the competing statewide homestay figures (do not average them)

| Figure | What it actually counts | Source |
|---|---|---|
| **148** | Homestays **approved under the central Ministry of Tourism's voluntary "Incredible India Homestay" classification**, listed in the national NIDHI database for Uttarakhand (all-India total 4,880). The MoT runs this scheme only for states that do not run their own approval scheme, so Uttarakhand's own registered units largely never appear here. It is not a state inventory. | Lok Sabha unstarred question +144 answered 21.07.2025, `tourism.gov.in/sites/default/files/2025-12/usq.73%20for%2001.12.2025.pdf` (same 148 in the 01.12.2025 answer) |
| **93** (related) | A different, narrower national number: **registered *rural* homestays at NIDHI+** for Uttarakhand (all-India 2,163, of which UP 955). Rural-only subset, voluntary portal. | Lok Sabha / PIB 21.08.2025, `tourism.gov.in/sites/default/files/2025-08/usq.3344%20for%2021.08.pdf` |
| **"more than 5,000"** | **Stock registered under the state scheme** (Atithi Uttarakhand Grah Awas / Deen Dayal Upadhyay Griha Awas, run by UTDB). Quoted by Tourism Secretary Dheeraj Garbyal in May 2026 alongside "subsidies to ~1,500 individuals since 2015"; also used by the Tourism Minister and in 2025-26 reporting. | `etvbharat.com` 20.05.2026; `financialexpress.com` minister interview; `propnewstime.com` |
| **"over 6,000" / "around 6,000"** | **The same state scheme, a later or broader count** (UTDB Additional Director Poonam Chand), reported Jan 2026 when the 2026 rules were notified, with Nainital > Dehradun > Pithoragarh as the top districts. | `pioneeredge.in` (quotes Chand directly), `indianmasterminds.com`, `travelandtourworld.com` (23.01.2026) |

Why they differ, in one line each: **148** = central voluntary classification; **5,000/6,000** = the state's own registration stock at two moments/offices; aggregator and OTA listings (not counted here) are a fourth, larger and unaudited number. They are different registries with different dates and no reconciliation published by any of them, so this dataset records them side by side and picks none.

Two further cautions: (a) the district tables in the counts file are mostly **annual registration flows**, not stock, and the only official **stock** snapshot at state level is March 2019 (1,022 units) - which sits far below the 5,000-6,000 claims for 2025-26, a gap no published source explains (growth after 2019 and/or counting differences are both plausible, neither is documented); (b) registrations now expire every 5 years, so any single count is a snapshot, not a permanent inventory.

## Regulatory position (verified, with dates)

- **Uttarakhand Tourism and Travel Business Registration Rules, 2026** replaced the **2014** registration rules and the **2015 Guest House (Homestay) Registration Rules**. Cabinet approval: **15 January 2026** (`gktoday.in`). Notification: **No. 531, 5 June 2026**, with immediate effect (`acladvocates.in`, citing the notification; `rudraleela.in` and `selzix.com` give the same date).
- **5-year validity and renewal** for all tourism units, including homestays and hotels; older 2-year certificates must re-apply 3 months before expiry (Pioneer Edge / Selzix).
- **Residents only**: homestays must be owned by a permanent resident of Uttarakhand who lives on the premises with family, in Nagar Panchayat or rural areas; 1-8 rooms, max 24 beds; fee Rs 1,000 (homestay) / Rs 5,000 (B&B); Gold/Silver/Bronze grading; QR-coded certificates; penalties from Rs 10,000 (Pioneer Edge quoting UTDB).
- **Hotels, resorts, guest houses, B&Bs, travel agencies and adventure operators all fall under the same single framework** and must register with UTDB (UTDB Additional Director Poonam Chand, Pioneer Edge).
- **Subsidy**: about **1,500 individuals** have received homestay-scheme subsidies since 2015 (Tourism Secretary, ETV Bharat 20.05.2026).

## What I could not find (honest gaps)

- **No coordinates for any registered homestay**, from any source. This is the single biggest gap.
- `https://uttarakhandtourism.gov.in/homestay` (the URL named in the brief): fetched twice, returns only the site's JavaScript shell with no data. The working listing is `/homestaylisting`, which served 8 names and no coordinates.
- **No district-wise hotel or guest-house registration counts** in any reachable official source; `market-research-and-statistics` publishes only homestay statistics plus tourist-footfall tables (checked: `Yearly_Report_Statistics_2024.pdf` and `Statistic21-23.pdf` are footfall, not accommodation).
- **No all-district homestay table after March 2019**; only 5 of 13 districts have FY2023-25 letters. indiastatdistrictdemographics.com lists newer district series (2023-24, 2024-25, 2025-26) but is paywalled.
- **NIDHI portal data is not scrapeable** here; the 148/93 figures come from parliamentary answers quoting it.
- Three of the five district letter PDFs on the state portal are **mis-named** (see above) - anyone downloading by file name will get the wrong district.
- OSM coverage is uneven and never checked against any register; 47 rows have no name; `bed_and_breakfast` has zero OSM elements.
- PWD rest houses: no published inventory found; several appear as individual OSM nodes (e.g. `PWD Rest House`) with `registration_status` implied `UNVERIFIED` like all other OSM rows.

## Provenance and conventions

- All coordinates are WGS84, taken verbatim from OSM (`coordinates_precision = FULL`); none was invented, rounded or approximated.
- `source_tier` / `confidence` follow DECISIONS D6: tier 1 government, tier 6 independent mapping; MEDIUM requires a tier<=4 source, which only the official-listing and count rows have.
- Every distinct URL cited in these files is appended to `research/sources/phase-2-source-register.csv` as `SRC-215` to `SRC-886` (672 rows) with `dataset = accommodation`; the original header and `SRC-001..SRC-214` rows are unchanged.
- Verification date for every row: **2026-12-28**.
