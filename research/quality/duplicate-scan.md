# QA2 Duplicate Scan — Phase 2 master files
Date: 2026-12-28. Scope: research-only data pass, no web research, no master-file edits.
Files scanned: activities/master.csv (133), activities/operator-register.csv (29), wildlife/protected-areas.csv (21), wildlife/safari-zones-terai.csv (21), wildlife/zoos-and-facilities.csv (12), events/master.csv (86). Total 302 rows.

## 1. Method (4 passes; all scripts in Appendix, run with Python 3.14.3)

**Pass 1 (superseded, kept for honesty).** Pairwise SequenceMatcher + Jaccard with a normaliser that attempted phrase-suffix stripping. Two flaws found on review: (a) multi-word phrases ("national park", "tiger reserve") were put in a token-strip set, so they never matched individual tokens and were not stripped; (b) the "strong" rule `coordinate distance <= 500 m AND ratio >= 0.6` flooded hits with same-location different-activity pairs, which are legitimate under the schema ("1 row = location x activity"). Pass 1 output (86 hits / 35 near-misses) is discarded; pass 2 replaced it.

**Pass 2 (primary).** Parameters:
- Normalisation: NFKD → ASCII fold → lowercase → strip non `[a-z0-9 ]` → regex-remove phrases (`national park, wildlife sanctuary, conservation reserve, biosphere reserve, tiger reserve, elephant reserve, eco tourism zone, sanctuary, national, mela, festival, utsav, mahotsav, zone, area, the, of`) → collapse whitespace → drop single tokens (`mela, festival, utsav, mahotsav, zone, area, park, reserve, sanctuary, the, of, shri, sri`).
- Signals: SequenceMatcher ratio; Jaccard on word sets; token-set containment (all tokens of the shorter name present in the longer, shorter >= 6 chars) with score = 1.0; haversine-style equirectangular distance in metres.
- Hit rules per class: identical normalised (activity_name, location_name) or (location_name, activity_category); same activity_category with ratio >= 0.85 AND Jaccard >= 0.6, or containment with ratio >= 0.6; same category + same settlement + <= 500 m; operator.name vs activity.location_name/activity_name by containment or ratio >= 0.85 & J >= 0.6 (or ratio >= 0.75 with district substring in operator `locations`); facility vs PA by containment/ratio >= 0.85 or <= 1000 m with J >= 0.4; facility/PA/safari internal by containment or ratio >= 0.85; identical normalised zone_name (alone and with park_name); events by identical name, identical (name, venue, settlement), same start_date + similar name, same venue + similar name, cross-district similar name.
- Near-miss band: 0.75 <= ratio < 0.85.

**Pass 3 (focused, closes pass-2 gaps).** All event pairs printed at ratio >= 0.60 regardless of other signals; duplicate-key checks on events (exact name, name+settlement, start_date groups); full 21-row safari inventory listing; all 29 operators' top activity match; operator-vs-operator pairs at ratio >= 0.5.

**Pass 4 (group inventory for eyeball judgement).** Activity groups by (settlement, category) and by location_name; full 86-event list; all Pauri + Rudraprayag rows (the A1/A2 vs A3 overlap zone); facility and PA lists. Plus a targeted facility-vs-safari-zone pair screen (ratio >= 0.5).

## 2. Logged — 1 new row appended to quality/duplicate-records.csv

| id_a | id_b | dataset | decision |
|---|---|---|---|
| FAC-011 | SF-SITABANI-001 | wildlife | **LOGGED** — same physical place, two wildlife layers |

Reasoning: FAC-011 "Sitabani Eco Tourism Zone (Sitabani buffer safari area)" (facility layer, facility_type=safari_zone) and SF-SITABANI-001 zone_name "Sitabani Eco-tourism Zone" (safari layer, park_name "Sitabani Conservation Reserve (Pawalgarh)", pa_id=PA-CR-003) are the same named entity — the Sitabani eco-tourism safari operation — recorded twice inside the wildlife dataset. It is the same class as the already-logged FAC-011/PA-CR-003 pair and completes the picture for the pending render decision: Sitabani now appears on four rows (FAC-011, PA-CR-003, SF-SITABANI-001, ACT-NAI-SAFARI-006). Action logged as "kept on two layers pending render decision", consistent with the existing entry. ACT-NAI-SAFARI-006 (activities layer) is NOT logged separately: every Corbett/Rajaji safari zone has exactly one activity row (Dhela, Jhirna, Bijrani, Dhikala, ...) plus one safari row, so the activities-layer row is structural per schema, not a duplicate. The anomaly is the facility-layer row, which is now flagged against both other wildlife-layer rows (PA and SF).

## 3. Candidates examined (42 unique pairs read in full)

### 3a. Pass 2 candidates (23 unique pairs; score = ratio / Jaccard, "contains" = token containment score 1.0, d = metres)

| pair | score | decision | reasoning |
|---|---|---|---|
| ACT-NAI-SAFARI-001 / ACT-NAI-SAFARI-002 | r=0.86 j=0.60, d=0 m (2 rules) | REJECT | Corbett **Dhela zone** vs **Jhirna zone** jeeps — genuinely different zones; identical coords because Jhirna's entry is the Dhela gate (gate-level, not zone-level, coordinates). Data-quality note, not a duplicate. |
| ACT-BGS-LAND-001 / ACT-BGS-LAND-002 | d=0 m, r=0.41 | REJECT | Pindari vs Sunderdhunga treks — different routes; both carry the Bageshwar town centroid (29.809276,79.781266). Coordinate reuse, not duplication. |
| OP-G-005 / ACT-UKT-LAND-001 | r=0.86 j=0.80 | REJECT | NIM Uttarkashi: operator row (company, certs) vs activity row (geography) linked by operator_ids — DECISIONS D2 separation working as designed; operator register holds no coordinates. |
| OP-G-010 / ACT-DD-LAND-006 | r=0.54..0.73 | REJECT | Hikers Adventure Park — same D2 reasoning; operator named after its venue. |
| OP-G-010 / ACT-DD-LAND-007 | r=0.60..0.80 | REJECT | same. |
| OP-002 / ACT-NAI-LAND-007 | r=0.31 (flagged only by district substring) | REJECT | spurious: "Nainital Paragliding" vs "Nainital mountaineering club training". |
| OP-004 / ACT-NAI-LAND-001, -002, -003, -006 | r=1.00 j=1.00 (x4) | REJECT | Mountain Magic Adventure Village: the venue-named operator is the site of its 4 activity rows; linked via operator_ids; operator row has no geography. D2 by design. |
| OP-006 / ACT-ALM-AIR-001 | r=0.74 | REJECT | Wildrift Ranikhet camp vs Ranikhet paragliding activity — operator vs site, linked by operator_ids. |
| OP-012 / ACT-NAI-LAND-007 | r=0.59 | REJECT | Nainital Yacht Club vs mountaineering-club activity — no identity. |
| FAC-006 / PA-NP-001 | contains=1.00, d=19.2 km | REJECT | Dhela Rescue Centre vs Corbett NP: containment driven by shared landscape token "corbett"; facility is a sub-site inside the landscape, 19 km from the PA centroid. |
| FAC-006 / PA-TR-001 | contains=1.00, d=25.8 km | REJECT | same. |
| FAC-007 / PA-NP-001 | contains=1.00, d=n/a | REJECT | Corbett Interpretation Centre (Ramnagar, no coords) vs Corbett NP — facility inside the landscape, not the same site. |
| FAC-007 / PA-TR-001 | contains=1.00 | REJECT | same. |
| FAC-008 / PA-NP-001 | contains=1.00 | REJECT | Corbett Butterfly Park (Kyari) vs Corbett NP — sub-site, blank coords. |
| FAC-008 / PA-TR-001 | contains=1.00 | REJECT | same. |
| FAC-009 / PA-ER-001 | contains=1.00 | REJECT | Lachhiwala Nature Park vs Shivalik Elephant Reserve (5,405 km2 landscape) — containment on "shivalik" only. |
| FAC-011 / PA-CR-003 | contains=1.00 | ALREADY LOGGED | the known Sitabani facility+PA case, duplicate-records.csv row 17 — scan re-found it (recall check), deliberately not re-logged. |
| FAC-012 / PA-NP-001 | contains=1.00, d=53.0 km | REJECT | Corbett Falls Ecopark vs Corbett NP — 53 km apart; shared "corbett" token only. |
| FAC-012 / PA-TR-001 | contains=1.00, d=60.3 km | REJECT | same. |
| FAC-011 / SF-SITABANI-001 | contains=1.00 (facility vs safari screen) | **LOGGED** | see section 2. |

### 3b. Event pairs read (19, all event pairs at ratio >= 0.60 from pass 3)

| pair | r | decision | reasoning |
|---|---|---|---|
| EVT-ALM-011 / EVT-ALM-012 | 0.783 | REJECT (near-miss) | Kumaon Mahotsav Almora (organiser-led, IG evidence) vs Ran Almora (brief lead, no source found) — different events; only shared token "almora". |
| EVT-DD-018 / EVT-ALM-007 | 0.722 | REJECT | Dehradun vs Almora Literature Festivals — different towns. |
| EVT-NAI-007 / EVT-ALM-007 | 0.722 | REJECT | Nainital vs Almora Literature Festivals. |
| EVT-ALM-001 / EVT-BGS-002 | 0.703 | REJECT (instructed) | Nanda Devi Mela Almora vs Bageshwar — different towns, different temples. |
| EVT-DD-009 / EVT-NAI-006 | 0.700 | REJECT | Dehradun International Film Festival vs Kautik student film festival (Nainital). |
| EVT-ALM-005 / EVT-ALM-013 | 0.700 | REJECT | Kasar Devi Mela vs Koshi Devi Mela — different villages, both Almora district. |
| EVT-NAI-001 / EVT-NAI-007 | 0.698 | REJECT | Nainital Winter Carnival vs Nainital Literature Festival. |
| EVT-DD-018 / EVT-NAI-007 | 0.684 | REJECT | literature festivals, different towns. |
| EVT-DD-003 / EVT-DD-015 | 0.667 | REJECT (near-miss) | 6th Sarmang Dehradun Marathon (full, organiser Sarmang Society, AIMS certified, UPCOMING) vs Dehradun Half Marathon (aggregator lead, Raipur start, organiser unknown, UNCONFIRMED) — different distances/organisers evidence; half may be a different race. Not enough signal to merge. |
| EVT-ALM-001 / EVT-ALM-012 | 0.667 | REJECT | Nanda Devi Mela vs Ran Almora. |
| EVT-DD-009 / EVT-DD-018 | 0.652 | REJECT | film vs literature festival, same city. |
| EVT-BGS-001 / EVT-BGS-002 | 0.650 | REJECT | Uttarayani vs Nanda Devi Mela, both Bageshwar — different fairs. |
| EVT-DD-007 / EVT-DD-011 | 0.647 | REJECT | Jhanda Mela vs SARAS Food Festival. |
| EVT-DD-006 / EVT-NAI-001 | 0.642 | REJECT | Mussoorie vs Nainital winter carnivals. |
| EVT-DD-015 / EVT-DD-018 | 0.634 | REJECT | half marathon vs literature festival. |
| EVT-UKT-001 / EVT-NAI-001 | 0.632 | REJECT | Dayara vs Nainital winter carnivals. |
| EVT-ALM-007 / EVT-ALM-008 | 0.625 | REJECT | literature festival vs Dussehra. |
| EVT-CHM-003 / EVT-NAI-012 | 0.615 | REJECT | Gauchar Mela vs Sadhar Mela (jaccard 0). |
| EVT-CHM-004 / EVT-ALM-012 | 0.600 | REJECT | Ramman vs Ran Almora (jaccard 0). |

Event duplicate-key checks (pass 3): 0 exact-name duplicates, 0 duplicate (name+settlement) keys, 0 shared non-empty start_date groups across 86 rows. The already-merged EVT-DD-014/EVT-NAI-010 MTB case stays the only event merge.

### 3c. Operator-vs-operator screen (25 pairs at r >= 0.5, pass 3)

Highest: OP-G-007 Team 4 Adventure / OP-G-009 Sea Hawk Adventures r=0.74; OP-009 Travel Again / OP-010 Travel Uttarakhand r=0.67; OP-G-014 GR Paragliding / OP-002 Nainital Paragliding r=0.69; OP-G-007 / OP-007 Danu r=0.73. **0 escalated to candidates**: no pair shares identity tokens (generic suffixes "adventures/travel/paragliding" only), and every one of the 29 operator rows carries activity_ids (0 rows without links) plus evidence fields — no operator row is a bare geography record (class 4 check passed). OP-011 "Gaurikund prepaid pony and palki counters" was read in full: explicitly "Not a company" but it is the regulated service provider linked to ACT-RPR-LAND-001/002 — operator, not geography; kept. OP-G-013 "Uttarakhand Forest Department - Rajaji Tiger Reserve" is the managing authority running the safaris (4 activity links) — kept.

### 3d. Group checks (pass 4)

- Same (settlement, category) activity groups >1: 3 groups — Bageshwar nature_walk (Pindari/Sunderdhunga, rejected), Dhela wildlife_safari (Dhela/Jhirna zones, rejected), Munsiyari nature_walk (Milam/Khaliya Top, rejected).
- Same location_name groups >1: 10 groups (Bageshwar x3 categories, Bhimtal x2, Gaurikund footpath x2, Gularbhoj x2, Jumpin Heights x2, Mountain Magic x4, Naini Lake x2, Naukuchiatal x6, Sattal x3) — all different activity_category rows at one site, which is the schema's unit of record ("1 row = location x activity"). 0 duplicates.
- Pauri + Rudraprayag rows (the A1/A2 vs A3 overlap that caused the 7 re-keyed ID collisions): all 23 rows are distinct locations (Lansdowne, Khirsu, Ghurdauri, Chopta, Gaurikund, Pauri town, Pakhro, Vatanvasa) — the re-keyed pairs were ID collisions of different records, not double recordings. 0 duplicates.
- Event keyword eyeball (all 86 names): Nanda Devi Mela appears 3x (Almora/Bageshwar/Nainital — instructed different), Ganga Aarti 3x (Triveni Ghat / Parmarth / Har Ki Pauri — different venues), literature festivals 3x (3 towns), winter carnivals 3x (3 towns), Uttarayani/Uttaraini 2x (Bageshwar vs Ranibag — different towns), Raj Jat vs Badi Jat (rows state "distinct from the full Nauti Raj Jat"). 0 duplicates.
- Facility-vs-facility, PA-vs-PA, safari-vs-safari exact/containment screens: 0 duplicates. Notable PA pairs judged as nesting, not duplication: Govind NP (472.08 km2, 1990) inside Govind WLS (485.89 km2, 1955) — row notes say "Dual NP/WLS status confirmed"; Nanda Devi NP inside Nanda Devi Biosphere Reserve; Corbett NP inside Corbett TR; Rajaji NP composite inside Rajaji TR. All are separate official notifications counted separately in the forest.uk.gov.in / NTCA baseline (6 NP / 7 WLS / 2 TR), so both rows must stay.
- Safari file: 21 rows, 21 distinct zone_names, no zone under two safari_ids (class 5 clean). Note: ACT-NAI-SAFARI-007 (Phato) has no SF row and SF-SITABANI-001's zone is the Sitabani case — coverage questions for QA, not duplicates.

## 4. Near-misses — reviewed, NOT logged (ratio 0.75-0.85 band)

27 pairs. Every one was read; all rejected as genuinely different things:

- **Corbett/Rajaji safari zone pairs, 16 pairs, r 0.75-0.83** (e.g. Dhela/Dhikala 0.877 in pass 1, Jhirna/Bijrani 0.84, Mailani/Sarpduli 0.81): same park name dominates the string, but each pair is a different zone of the same reserve — distinct gates, seasons, tariffs. Rejected.
- **White-water rafting stretches, 3 pairs, r 0.76-0.80** (Shivpuri/Brahmapuri/Marine Drive/Kaudiyala): different put-ins and distances on the same river; same operators by design. Rejected.
- **Rajaji safari activities, 2 pairs, r 0.81-0.82** (Motichur vs Chilla, Chillawali vs Chilla): different zones, different districts. Rejected.
- **Water activities at different lakes, 2 pairs** (Sattal vs Bhulla Tal boating 0.75; Naukuchiatal vs Bhimtal kayaking 0.76): different lakes. Rejected.
- **Almora/Bageshwar mountain biking 0.77; Pindari/Milam treks 0.79**: different districts/places. Rejected.
- **SF-CORBETT-009 Mailani / SF-CORBETT-010 Sarpduli 0.81**: two different night-stay FRHs. Rejected.
- **EVT-ALM-011 Kumaon Mahotsav / EVT-ALM-012 Ran Almora 0.783**: different events (see 3b). Rejected.
- **EVT-ALM-002 / EVT-ALM-003 Jageshwar pair 0.755 (name+venue, pass 1)**: same temple complex, but Shravani (Sawan monsoon) Mela and Maha Shivratri Mela are different annual festivals. Rejected.
- **EVT-ALM-001 / EVT-BGS-002 Nanda Devi Mela 0.703**: explicitly instructed as a non-duplicate; also below band. Rejected.
- Sub-band event pairs (0.60-0.75, 13 pairs listed in 3b): all rejected with reasons in that table.

Why none were logged: in every case the shared tokens are generic context (park name, river, festival type, town) while the distinguishing token (zone, put-in, village, edition) differs — i.e. genuinely different entities, per the judgement rule.

## 5. Totals

| metric | count |
|---|---|
| Rows scanned | 302 (133+29+21+21+12+86) |
| Pairs scored programmatically | ~19,000 (C(133,2)+C(29,2)+C(21+21+12,2)+C(86,2)+133x29+12x21+12x21+12x21) |
| Candidates examined (passed signal thresholds, read in full) | 42 |
| **Rows appended to duplicate-records.csv** | **1** (FAC-011 / SF-SITABANI-001) |
| Rejected after reading | 40 |
| Re-found already-logged (not re-logged) | 1 (FAC-011 / PA-CR-003, row 17) |
| Near-misses reported, not logged (0.75-0.85) | 27 |
| Event pairs read below band (0.60-0.75) | 13 (all rejected) |
| Operator-operator pairs screened (r >= 0.5) | 25, 0 escalated |
| Group/keyword checks (pass 4) | 6 checks, 0 duplicates found |
| Data-quality observations handed over (not duplicates) | 3: gate-level coords shared by Dhela/Jhirna safari rows; Bageshwar town centroid reused by 5 activity rows; ACT-NAI-SAFARI-007 Phato has no safari-file row |
| Master data files modified | 0 (read-only pass) |

duplicate-records.csv total after append: **17 rows** (16 pre-existing + 1 new).

## Appendix — exact scripts

Run from any directory with Python 3.14+; paths are absolute to C:\kumaon\research. Scripts were executed from the session temp dir (C:\Users\swapn\AppData\Local\Temp\opencode\dupscan{,2,3,4}.py).

### Pass 2 (primary) — dupscan2.py
```python
# QA2 duplicate scan pass 2 - refined rules
import csv, re, unicodedata, itertools, math
from difflib import SequenceMatcher

BASE = r"C:\kumaon\research"
PHRASES = ["national park", "wildlife sanctuary", "conservation reserve",
           "biosphere reserve", "tiger reserve", "elephant reserve",
           "eco tourism zone", "eco-tourism zone", "sanctuary", "national",
           "mela", "festival", "utsav", "mahotsav", "zone", "area",
           "shri", "sri", "the", "of"]
SINGLE = {"mela", "festival", "utsav", "mahotsav", "zone", "area", "the", "of",
          "shri", "sri", "park", "reserve", "sanctuary"}

def norm(s):
    if not s: return ""
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"[^a-z0-9 ]+", " ", s)
    for p in PHRASES:
        s = re.sub(r"\b" + re.escape(p) + r"\b", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return " ".join(w for w in s.split() if w not in SINGLE)

def jac(a, b):
    sa, sb = set(a.split()), set(b.split())
    return len(sa & sb) / len(sa | sb) if sa and sb else 0.0

def rat(a, b):
    return SequenceMatcher(None, a, b).ratio() if a and b else 0.0

def contains(a, b):
    ta, tb = a.split(), b.split()
    if not ta or not tb: return False
    short, long_ = (ta, tb) if len(ta) <= len(tb) else (tb, ta)
    if len(" ".join(short)) < 5: return False
    return all(w in long_ for w in short)

def load(p):
    with open(p, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))

acts = load(BASE + r"\activities\master.csv")
ops  = load(BASE + r"\activities\operator-register.csv")
pas  = load(BASE + r"\wildlife\protected-areas.csv")
safs = load(BASE + r"\wildlife\safari-zones-terai.csv")
zoo  = load(BASE + r"\wildlife\zoos-and-facilities.csv")
evts = load(BASE + r"\events\master.csv")

def fl(x):
    try: return float(x)
    except: return None

def dist(a1, o1, a2, o2):
    dy = (a1-a2)*111320
    dx = (o1-o2)*111320*math.cos(math.radians((a1+a2)/2))
    return math.hypot(dx, dy)

CAND = []
def add(sc, ds, a, b, why, ra, rb):
    CAND.append((sc, ds, a, b, why, ra, rb))

# A1 exact same activity_name + location_name
g = {}
for x in acts:
    g.setdefault((norm(x["activity_name"]), norm(x["location_name"])), []).append(x)
for k, v in g.items():
    if len(v) > 1:
        add("EXACT", "activities", v[0]["activity_id"], v[1]["activity_id"],
            "identical normalised activity_name+location_name", v[0], v[1])

# A2 same location_name + same category
g = {}
for x in acts:
    g.setdefault((norm(x["location_name"]), x["activity_category"]), []).append(x)
for k, v in g.items():
    if len(v) > 1 and k[0]:
        add("EXACT", "activities", v[0]["activity_id"], v[1]["activity_id"],
            f"identical location_name + category {k[1]}", v[0], v[1])

# A3 same category, names highly similar (cross-location duplicates)
for x, y in itertools.combinations(acts, 2):
    if x["activity_category"] != y["activity_category"]: continue
    nx, ny = norm(x["activity_name"]), norm(y["activity_name"])
    r, j = rat(nx, ny), jac(nx, ny)
    if (r >= 0.85 and j >= 0.6) or contains(nx, ny) and r >= 0.6:
        add(f"r={r:.2f} j={j:.2f}", "activities", x["activity_id"], y["activity_id"],
            "same category, near-identical activity_name", x, y)
    elif r >= 0.75:
        add(f"NEAR r={r:.2f} j={j:.2f}", "activities", x["activity_id"], y["activity_id"],
            "same category, similar activity_name", x, y)

# A4 same category + same settlement + coordinate within 500 m
for x, y in itertools.combinations(acts, 2):
    if x["activity_category"] != y["activity_category"]: continue
    if norm(x["settlement"]) != norm(y["settlement"]): continue
    ax, ay = fl(x["latitude"]), fl(y["latitude"])
    bx, by = fl(x["longitude"]), fl(y["longitude"])
    if None in (ax, ay, bx, by): continue
    d = dist(ax, bx, ay, by)
    if d <= 500:
        r = rat(norm(x["activity_name"]), norm(y["activity_name"]))
        add(f"coord {d:.0f}m r={r:.2f}", "activities", x["activity_id"], y["activity_id"],
            "same category, same settlement, <=500 m", x, y)

# B. operators vs activities (class 4)
for o in ops:
    no = norm(o["name"])
    for x in acts:
        for field in ("location_name", "activity_name"):
            n = norm(x[field])
            if not n or not no: continue
            r, j = rat(no, n), jac(no, n)
            if contains(no, n) or contains(n, no) or (r >= 0.85 and j >= 0.6):
                add(f"r={r:.2f} j={j:.2f}", "activities", o["operator_id"], x["activity_id"],
                    f"operator.name vs activity.{field}", o, x)

# C. facilities vs PAs (class 1)
for z in zoo:
    nz = norm(z["official_name"])
    for p in pas:
        cands = {"official_name": norm(p["official_name"]),
                 "alternate_names": norm(p.get("alternate_names") or "")}
        best = (0, "")
        for lbl, np_ in cands.items():
            if not np_: continue
            r = rat(nz, np_)
            score = max(r, 1.0 if contains(nz, np_) or contains(np_, nz) else 0)
            if score > best[0]: best = (score, lbl)
        d = None
        if None not in (fl(z["lat"]), fl(z["lon"]), fl(p["lat"]), fl(p["lon"])):
            d = dist(fl(z["lat"]), fl(z["lon"]), fl(p["lat"]), fl(p["lon"]))
        j = max(jac(nz, v) for v in cands.values() if v)
        if best[0] >= 0.85 or (d is not None and d <= 1000 and j >= 0.4):
            add(f"name={best[0]:.2f}({best[1]}) d={d and round(d)} j={j:.2f}", "wildlife",
                z["facility_id"], p["pa_id"], "facility vs protected area, same place", z, p)
        elif best[0] >= 0.7:
            add(f"NEAR name={best[0]:.2f} d={d and round(d)}", "wildlife",
                z["facility_id"], p["pa_id"], "facility vs protected area", z, p)

# D. within wildlife files (facility-facility, PA-PA, safari zone keys)
for x, y in itertools.combinations(zoo, 2):
    nx, ny = norm(x["official_name"]), norm(y["official_name"])
    r = rat(nx, ny)
    if contains(nx, ny) or contains(ny, nx) or r >= 0.85:
        d = None
        if None not in (fl(x["lat"]), fl(x["lon"]), fl(y["lat"]), fl(y["lon"])):
            d = dist(fl(x["lat"]), fl(x["lon"]), fl(y["lat"]), fl(y["lon"]))
        add(f"r={r:.2f} d={d and round(d)}", "wildlife", x["facility_id"], y["facility_id"],
            "facility vs facility", x, y)
    elif r >= 0.75:
        add(f"NEAR r={r:.2f}", "wildlife", x["facility_id"], y["facility_id"],
            "facility vs facility", x, y)

for x, y in itertools.combinations(pas, 2):
    nx = norm(x["official_name"] + " " + (x.get("alternate_names") or ""))
    ny = norm(y["official_name"] + " " + (y.get("alternate_names") or ""))
    r = rat(nx, ny)
    if contains(nx, ny) or contains(ny, nx) or (r >= 0.85 and jac(nx, ny) >= 0.6):
        add(f"r={r:.2f}", "wildlife", x["pa_id"], y["pa_id"], "PA vs PA", x, y)
    elif r >= 0.75:
        add(f"NEAR r={r:.2f}", "wildlife", x["pa_id"], y["pa_id"], "PA vs PA", x, y)

g = {}
for s in safs:
    g.setdefault(norm(s["zone_name"]), []).append(s)
for k, v in g.items():
    if len(v) > 1 and k:
        add("EXACT zone", "wildlife", v[0]["safari_id"],
            ";".join(s["safari_id"] for s in v[1:]), f"identical zone_name '{k}'", v[0], v[1])
g = {}
for s in safs:
    g.setdefault((norm(s["zone_name"]), norm(s["park_name"])), []).append(s)
for k, v in g.items():
    if len(v) > 1 and k[0]:
        add("EXACT park+zone", "wildlife", v[0]["safari_id"],
            ";".join(s["safari_id"] for s in v[1:]), f"identical zone+parks '{k}'", v[0], v[1])
for x, y in itertools.combinations(safs, 2):
    nx = norm(x["zone_name"]); ny = norm(y["zone_name"])
    r = rat(nx, ny)
    if (nx and ny and contains(nx, ny) and min(len(nx), len(ny)) >= 6) or r >= 0.85:
        add(f"r={r:.2f}", "wildlife", x["safari_id"], y["safari_id"],
            "safari zone name contained/near-identical", x, y)
    elif r >= 0.75:
        add(f"NEAR r={r:.2f}", "wildlife", x["safari_id"], y["safari_id"],
            "safari zone name similar", x, y)

# E. events (exact name / name+venue+settlement / same date / same venue / cross-district)
g = {}
for e in evts:
    g.setdefault(norm(e["event_name"]), []).append(e)
for k, v in g.items():
    if len(v) > 1 and k:
        add("EXACT name", "events", v[0]["event_id"],
            ";".join(e["event_id"] for e in v[1:]), f"identical event_name '{k}'", v[0], v[1])
g = {}
for e in evts:
    k = (norm(e["event_name"]), norm(e["venue"]), norm(e["settlement"]))
    g.setdefault(k, []).append(e)
for k, v in g.items():
    if len(v) > 1 and k[0]:
        add("EXACT name+venue+settlement", "events", v[0]["event_id"],
            ";".join(e["event_id"] for e in v[1:]), f"identical {k}", v[0], v[1])
for x, y in itertools.combinations(evts, 2):
    if not x["start_date"] or x["start_date"] != y["start_date"]: continue
    nx, ny = norm(x["event_name"]), norm(y["event_name"])
    r = rat(nx, ny); j = jac(nx, ny)
    if (r >= 0.85 and j >= 0.6) or contains(nx, ny):
        add(f"r={r:.2f} j={j:.2f} date={x['start_date']}", "events",
            x["event_id"], y["event_id"], "same start_date + similar name", x, y)
    elif r >= 0.75:
        add(f"NEAR r={r:.2f} date={x['start_date']}", "events",
            x["event_id"], y["event_id"], "same start_date + similar name", x, y)
for x, y in itertools.combinations(evts, 2):
    if norm(x["venue"]) != norm(y["venue"]) or not norm(x["venue"]): continue
    nx, ny = norm(x["event_name"]), norm(y["event_name"])
    r = rat(nx, ny); j = jac(nx, ny)
    if (r >= 0.85 and j >= 0.6) or contains(nx, ny):
        add(f"r={r:.2f} j={j:.2f}", "events", x["event_id"], y["event_id"],
            "same venue + similar name", x, y)
    elif r >= 0.75:
        add(f"NEAR r={r:.2f}", "events", x["event_id"], y["event_id"],
            "same venue + similar name", x, y)
for x, y in itertools.combinations(evts, 2):
    if x["district"] == y["district"]: continue
    nx, ny = norm(x["event_name"]), norm(y["event_name"])
    r = rat(nx, ny); j = jac(nx, ny)
    if r >= 0.85 and j >= 0.6:
        add(f"r={r:.2f} j={j:.2f}", "events", x["event_id"], y["event_id"],
            "cross-district similar event_name", x, y)
    elif r >= 0.8:
        add(f"NEAR r={r:.2f} j={j:.2f}", "events", x["event_id"], y["event_id"],
            "cross-district similar event_name", x, y)

def dump(label, rows):
    print("=" * 10, label, len(rows))
    for sc, ds, a, b, why, ra, rb in rows:
        print(f'[{sc}] {ds} {a} <-> {b} :: {why}')
        # plus selected fields of both rows for manual reading

real = [c for c in CAND if not c[0].startswith("NEAR")]
near = [c for c in CAND if c[0].startswith("NEAR")]
dump("CANDIDATES (would log)", real)
dump("NEAR-MISSES (review only)", near)
print("TOTALS hits=%d nearmisses=%d" % (len(real), len(near)))
```

### Pass 3 (events/safari/operators focus) — dupscan3.py
Key logic (full script executed as-is): prints ALL event pairs with `rat(norm(name_a), norm(name_b)) >= 0.60` regardless of other signals; groups events by non-empty start_date, by (name, settlement) and by exact name; prints all 21 safari rows (safari_id, pa_id, park_name, zone_name, entry_gate, safari_type); and for each of 29 operators prints its top-matching activity field ratio. Same norm() as pass 2 with PHRASES = [national park, wildlife sanctuary, eco tourism zone, mela, festival, utsav, mahotsav, zone, the, of].

### Pass 4 (group inventory) — dupscan4.py
Key logic: groups activities by (settlement, activity_category) and by norm(location_name), prints every pair group >1; prints all 86 events sorted by event_id; prints all activity rows with district in (Pauri Garhwal, Rudraprayag); prints facility and PA lists. Same norm() (token-level only).

### Supplementary screens (inline commands)
- operator-vs-operator: all C(29,2) pairs, `SequenceMatcher(norm(name_a), norm(name_b)) >= 0.5` printed.
- facility-vs-safari: all 12x21 pairs, same ratio >= 0.5 printed (one hit: FAC-011/SF-SITABANI-001).
- PA debug: norm values printed for PA-NP-001/002/003/006, PA-TR-001/002, PA-WLS-003, PA-BR-001 to judge nesting pairs.
- operator rows without activity_ids: count = 0.

### Pass 1 (superseded) — dupscan.py
Not reproduced in full: its output was discarded after the two flaws listed in section 1 were found. Re-running it is not needed; pass 2 supersedes every rule it implemented with corrected parameters.
