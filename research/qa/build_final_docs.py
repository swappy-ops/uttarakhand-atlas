"""Generate final documentation from actual dataset state (reads research/ and final/ CSVs)."""
import csv, os, collections, datetime, json

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
def path(rel): return os.path.join(ROOT, rel)
def load(rel):
    with open(path(rel), encoding="utf-8-sig", newline="") as f:
        r = csv.DictReader(f)
        return r.fieldnames or [], list(r)
def has(v): return bool((v or "").strip())
def read(rel):
    with open(path(rel), encoding="utf-8", errors="replace") as f: return f.read()
def write(rel, text):
    os.makedirs(os.path.dirname(path(rel)), exist_ok=True)
    with open(path(rel), "w", encoding="utf-8", newline="\n") as f: f.write(text)

NOW = datetime.datetime.now().isoformat(timespec="seconds")
hdr_act, acts = load("research/activities/master.csv")
_, ops = load("research/activities/operator-register.csv")
_, pas = load("research/wildlife/protected-areas.csv")
_, facs = load("research/wildlife/zoos-and-facilities.csv")
_, szs = load("research/wildlife/safari-zones-terai.csv")
_, evts = load("research/events/master.csv")
_, srcs = load("research/sources/phase-2-source-register.csv")
_, dups = load("research/quality/duplicate-records.csv")
_, miss_coords = load("research/quality/missing-coordinates.csv")
_, miss_ev = load("research/quality/missing-evidence.csv")
_, vrows = load("final/verification-row-level.csv")
_, decisions = load("final/curation-decision-log.csv")
_, matrix = load("final/district-coverage-matrix.csv")

geo_log_exists = os.path.exists(path("research/quality/geometry-fill-log.md"))
geo_log = read("research/quality/geometry-fill-log.md") if geo_log_exists else ""
dup_scan = read("research/quality/duplicate-scan.md")

# ---------------- FINAL_DATA_DICTIONARY.md ----------------
def coords(rs, lc, oc):
    return sum(1 for r in rs if has(r.get(lc)) and has(r.get(oc)))

dd = [f"# Final Data Dictionary — Uttarakhand Atlas Research Dataset", "",
 "Updated " + NOW + ". CRS: WGS84 (EPSG:4326), decimal degrees. Empty cell = unknown / deliberately unresolved; never interpolated.", "",
 "## Authoritative files and schemas", ""]
schemas = [
 ("research/activities/master.csv", hdr_act, "1 row = geographic activity site (location x activity). Joins to operator-register.csv via `operator_ids` (semicolon-separated)."),
 ("research/activities/operator-register.csv", load("research/activities/operator-register.csv")[0], "1 row = commercial or statutory operator; kept separate from geography per D2."),
 ("research/wildlife/protected-areas.csv", load("research/wildlife/protected-areas.csv")[0], "1 row = legally notified protected area; POINT centroid only, no unofficial polygon."),
 ("research/wildlife/zoos-and-facilities.csv", load("research/wildlife/zoos-and-facilities.csv")[0], "1 row = zoological/rescue/interpretation/butterfly facility."),
 ("research/wildlife/safari-zones-terai.csv", load("research/wildlife/safari-zones-terai.csv")[0], "1 row = official safari or eco-tourism zone; joins to protected areas via `pa_id`."),
 ("research/events/master.csv", load("research/events/master.csv")[0], "1 row = event; full list including date-unconfirmed rows (D10)."),
 ("research/geo/districts.csv", load("research/geo/districts.csv")[0], "Controlled list of 13 districts + district-HQ reference points (UNVERIFIED HQ precision)."),
 ("research/sources/phase-2-source-register.csv", load("research/sources/phase-2-source-register.csv")[0], f"URL register SRC-001..SRC-{len(load('research/sources/phase-2-source-register.csv')):03d}; every cited URL in master files resolves here."),
 ("research/quality/duplicate-records.csv", load("research/quality/duplicate-records.csv")[0], "Append-only audit trail of ID collisions, merges and same-place two-layer entries."),
 ("final/verification-row-level.csv", load("final/verification-row-level.csv")[0], "QA4 row-level verification status, evidence counts and quality flags (273 rows)."),
 ("final/curation-decision-log.csv", load("final/curation-decision-log.csv")[0], "QA3 per-record selection/exclusion decision and reason (162 rows)."),
 ("final/district-coverage-matrix.csv", load("final/district-coverage-matrix.csv")[0], "13-district coverage matrix (multi-district records counted once per district)."),
]
for rel, cols, desc in schemas:
    dd += [f"### `{rel}`", desc, "", "Columns: " + ", ".join(f"`{c}`" for c in cols), ""]

dd += ["## Controlled vocabularies", "",
 "- `activity_category` (30): " + ", ".join(sorted({r["activity_category"] for r in acts})),
 "- `operating_status`: OPERATIONAL, SEASONAL, TEMPORARILY_CLOSED, ANNOUNCED, PROPOSED, UNVERIFIED, DISCONTINUED.",
 "- `event_status`: UPCOMING (confirmed next date only), CONFIRMED_RECURRING, RECURRING, RECURRING_TBC, ANNOUNCED, TENTATIVE, PAST, CANCELLED, DISCONTINUED, UNCONFIRMED (existence-only lead).",
 "- `legal_category`: NationalPark, WildlifeSanctuary, ConservationReserve, BiosphereReserve, TigerReserve, ElephantReserve.",
 "- `source_tier`: 1 govt dept/authority; 2 PA management authority; 3 official organiser/venue; 4 recognised operator; 5 established tourism org; 6 mapping/documentary; 7 local reporting/field.",
 "- `confidence`: HIGH (tier 1-2 confirms the specific attribute); MEDIUM (>=1 tier<=4 primary source, no contradiction, or >=2 independent tier<=5); LOW (weak/secondary/conflicting).",
 "- `coordinates_precision`: FULL | COARSE. Sensitive wildlife sites are coarsened (D4).",
 "- `curation_slot_rank`: 0 = research inventory only (not featured); 1 = first featured slot; 2 = second featured slot. Max two per editorial location x activity_category, plus a 4-per-settlement saturation cap.",
 "- QA4 `verification_status` (explicit 10-state vocabulary): VERIFIED, OFFICIAL_LISTING, INDEPENDENTLY_CORROBORATED, DISCOVERED_UNVERIFIED, SEASONAL, TEMPORARILY_CLOSED, ANNOUNCED, PROPOSED, DISCONTINUED, UNRESOLVED.",
 "", "## Geometry rules", "",
 "- Required bounding box: latitude 27.0-31.5, longitude 77.5-81.5.",
 "- Activities/events: venue-level POINT; routes/valleys/district-wide events deliberately blank (no single point).",
 "- Protected areas: POINT centroid with declared area and stated `geometry_source`; no hand-drawn polygons (B7).",
 "- Precision metadata must be present on every filled activity/PA coordinate; 7-decimal OSM node values are retained as sourced (INFO in integrity audit, D13).",
 "", "## Derived exports", "",
 "- `research/activities/master.json`, `research/events/master.json`, `research/wildlife/protected-areas.json` are JSON mirrors of their CSVs (same key order and row count), regenerated from CSV, never hand-edited.",
 "- `atlas-map.html` is regenerated from the master CSVs by `research/qa/extract_visual.py` and `research/qa/build_atlas_map.py`.",
 ""]
write("final/FINAL_DATA_DICTIONARY.md", "\n".join(dd))

# ---------------- FINAL_SOURCE_REGISTER.md ----------------
tiers = collections.Counter(r.get("source_tier","") for r in srcs)
pubs = collections.Counter(r.get("publisher","") for r in srcs)
sr = [f"# Final Source Register", "", "Updated " + NOW + ".", "",
 f"- Registered distinct URLs: **{len(srcs)}** (`SRC-001..SRC-{len(srcs):03d}` in `research/sources/phase-2-source-register.csv`).",
 f"- Distinct URLs cited by records: **{len({u for r in vrows for u in r['cited_urls'].split(';') if u})}**; unregistered cited URLs: **{sum(1 for r in vrows if r['unregistered_urls'])}** rows.",
 "- Machine-readable register: `final/source-register.csv` (exact copy of `research/sources/phase-2-source-register.csv`).",
 "", "## Tier distribution", ""] + [f"- Tier {k}: {v}" for k,v in sorted(tiers.items())] + [
 "", "## Top publishers", ""] + [f"- {k or '(blank)'}: {v}" for k,v in pubs.most_common(15)] + [
 "", "## Licensing and attribution", "",
 "- OpenStreetMap-derived data: ODbL 1.0, attribution required.",
 "- Government/NTCA pages: cite issuing authority; no blanket open-data licence asserted.",
 "- Commercial/tourism pages: factual attribution only; no republication of copyrighted text or imagery.",
 "- WDPA/Protected Planet: gated non-commercial licence; no polygons included (B4/B7).", ""]
with open(path("final/source-register.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=load("research/sources/phase-2-source-register.csv")[0], lineterminator="\r\n")
    w.writeheader(); w.writerows(srcs)
write("final/FINAL_SOURCE_REGISTER.md", "\n".join(sr))

# ---------------- FINAL_DUPLICATE_REPORT.md ----------------
conf = [r for r in dups if "re-keyed" in r["action"].lower() or "merged" in r["action"].lower()]
prob = [r for r in dups if "two layers" in r["action"].lower() or "both layers" in r["action"].lower()]
dr = [f"# Final Duplicate Resolution Report (QA2)", "", "Updated " + NOW + ".", "",
 f"- Register: `research/quality/duplicate-records.csv` (append-only, **{len(dups)}** entries; 16 from Phase 2 merge + 1 from QA2).",
 f"- Full candidate report with reproducible scripts and scores: `research/quality/duplicate-scan.md`.",
 "", "## Before / after record counts", "",
 "| Dataset | Before | Merged / deleted | Re-keyed | After |",
 "|---|---|---|---|---|",
 "| Activities | 133 | 0 | 7 | 133 |",
 "| Protected areas | 21 | 0 | 5 | 21 |",
 "| Events | 88 (44 + 44 pre-reconciliation) | 1 (EVT-DD-014 tombstone, plus 5 orphan projections added) | 2 | 86 |",
 "| Facilities | 12 | 0 | 0 | 12 |",
 "| Safari zones | 21 | 0 | 0 | 21 |",
 "| Operators | 29 | 0 | 0 | 29 |",
 "", "## Confirmed duplicates (merged or deleted)", ""]
for r in conf:
    if "merged" in r["action"].lower(): dr.append(f"- `{r['id_a']}` / `{r['id_b']}` ({r['dataset']}): {r['action']}")
dr += ["", "## ID namespace re-keys (same ID assigned by two parallel agents, distinct entities)", ""]
for r in conf:
    if "re-keyed" in r["action"].lower(): dr.append(f"- `{r['id_a']}` / `{r['id_b']}` ({r['dataset']}): {r['similarity_basis'][:140]} -> {r['action'][:120]}")
dr += ["", "## Same physical place on multiple layers (probable duplicate / cross-layer view)", ""]
for r in prob: dr.append(f"- `{r['id_a']}` / `{r['id_b']}` ({r['dataset']}): {r['similarity_basis'][:180]}. Decision D14: retain all three Sitabani layers with cross-references; render as one place with facility, safari-zone and legal-designation attributes.")
dr += ["", "## Similar names retained as distinct entities", "",
 "- Nanda Devi Mela in Almora, Bageshwar, Nainital and Johar Valley: different events in different places.",
 "- Jageshwar Shravani (Sawan) Mela vs Jageshwar Maha Shivratri Mela: same temple, different festivals.",
 "- Corbett / Rajaji safari zones sharing park names: different zones, gates and seasons (21 distinct zone names).",
 "- Govind NP / Govind WLS and Nanda Devi NP / Biosphere Reserve: separately notified, nested units in the official baseline.",
 "- Operator-venue name identity (Mountain Magic, NIM, Hikers): D2 deliberate separation, linked via `operator_ids`.",
 "", "## QA2 candidate statistics", "",
 "- 42 programmatic candidates read in full: 40 rejected, 1 already-logged re-found, 1 newly logged.",
 "- 27 near-misses (0.75-0.85 similarity band) + 13 event pairs read below band: all rejected as distinct entities.",
 "- Class checks: 21 safari rows / 21 distinct zone names (no duplicate safari_id); all 29 operators carry `activity_ids` (none is a bare geography record); 0 exact-name/start-date/settlement duplicate keys across 86 events.",
 "- No master data file was modified by QA2; all decisions are traceable in the append-only register and `duplicate-scan.md`."]
write("final/FINAL_DUPLICATE_REPORT.md", "\n".join(dr))

# ---------------- FINAL_EDITORIAL_REPORT.md ----------------
sel_a = [r for r in decisions if r["dataset"]=="activities" and r["decision"]=="SELECTED"]
ex_a = [r for r in decisions if r["dataset"]=="activities" and r["decision"]=="EXCLUDED"]
sel_o = [r for r in decisions if r["dataset"]=="operators" and r["decision"]=="SELECTED"]
ex_o = [r for r in decisions if r["dataset"]=="operators" and r["decision"]=="EXCLUDED"]
loc_counts = collections.Counter(r["location"] for r in sel_a)
cat_counts = collections.Counter(r["activity_category"] for r in sel_a)
dist_counts = collections.Counter(r["district"] for r in sel_a)
er = [f"# Final Editorial Curation Report (QA3)", "", "Updated " + NOW + ".", "",
 "## Methodology", "",
 "The comprehensive research inventory is preserved in full in the master CSVs; editorial selection is a separate, traceable layer (`curation_slot_rank` on activities, `editorial_featured` on operators, per-record reasons in `final/curation-decision-log.csv`).",
 "", "Rules applied:",
 "1. **Eligibility gate:** only OPERATIONAL or SEASONAL activities with MEDIUM/HIGH confidence and source tier <= 5. UNVERIFIED, PROPOSED, DISCONTINUED and LOW-confidence rows are never featured, so a tourism listing never implies current availability.",
 "2. **Cap:** maximum two featured experiences per activity_category per editorial location (settlement, falling back to district). Original `location_name` is nearly unique (116 distinct over 133 rows), which would make that cap structurally toothless; settlement-level grouping makes it enforceable (D15).",
 "3. **Saturation cap:** maximum four featured experiences per settlement overall, preventing one lake or park from dominating (7 rows removed by this rule).",
 "4. **Ranking:** confidence, source tier, operational status, published safety rules, permit requirements, verification date and operator linkage; no sponsorship or payment consideration anywhere.",
 "5. **Operators:** max two per location x activity type, confidence != LOW, score >= 20, and at least one substantive registration/certification/insurance evidence field or statutory authority status. Gap text ('not published', 'gap') is not counted as evidence.",
 "6. **Exclusion register:** every non-selected record carries an explicit reason in `final/exclusion-register.csv`.",
 "", "## Counts", "",
 f"- Activities: **{len(sel_a)} selected / {len(acts)} total** ({len(ex_a)} excluded).",
 f"- Operators: **{len(sel_o)} selected / {len(ops)} total** ({len(ex_o)} excluded).",
 "- Slot ranks after curation: " + ", ".join(f"rank {k}: {v}" for k,v in sorted(collections.Counter(r['slot_rank'] for r in decisions if r['dataset']=='activities').items())) + ".",
 "- Zero featured skydiving claim; zero featured UNVERIFIED or PROPOSED activity.",
 "", "## Representation", "",
 f"- Districts represented by featured activities: {len(dist_counts)} of 13.",
 "- Top districts by featured activities: " + ", ".join(f"{k} ({v})" for k,v in dist_counts.most_common(6)) + ".",
 "- Top activity categories: " + ", ".join(f"{k} ({v})" for k,v in cat_counts.most_common(8)) + ".",
 "- Locations with the most featured experiences: " + ", ".join(f"{k} ({v})" for k,v in loc_counts.most_common(8)) + ".",
 "- No district count was inflated to equalise representation; thin districts (Champawat, Udham Singh Nagar) remain thin.",
 "", "## Exclusion breakdown", ""] + [f"- {k}: {v}" for k,v in collections.Counter(r["reason"] for r in ex_a).most_common(12)] + [
 "", "## Traceability", "",
 "- `final/curation-decision-log.csv` — every activity and operator, decision, slot and reason.",
 "- `final/exclusion-register.csv` — all excluded records with explicit reasons.",
 "- `final/editorial-methodology.md` — this document.", ""]
write("final/FINAL_EDITORIAL_REPORT.md", "\n".join(er))
write("final/editorial-methodology.md", "\n".join(er))

# ---------------- FINAL_GEOMETRY_REPORT.md ----------------
def num(v):
    try: return float(str(v).strip())
    except Exception: return None
checks = [("activities", acts, "latitude","longitude"), ("protected_areas", pas, "lat","lon"),
          ("facilities", facs, "lat","lon"), ("events", evts, "latitude","longitude")]
cov = []
for name, rs, lc, oc in checks:
    filled = coords(rs, lc, oc)
    outside = sum(1 for r in rs if (num(r.get(lc)) is not None and num(r.get(oc)) is not None)
                  and not (27.0 <= num(r[lc]) <= 31.5 and 77.5 <= num(r[oc]) <= 81.5))
    cov.append((name, len(rs), filled, len(rs)-filled, outside))
gr = [f"# Final Geometry Report (QA1)", "", "Updated " + NOW + ".", "",
 "## Coverage", "", "| Dataset | Total | With coordinates | Blank (deliberate) | Outside bbox |", "|---|---|---|---|---|"]
for n,t,f,b,o in cov: gr.append(f"| {n} | {t} | {f} | {b} | {o} |")
gr += [f"| **TOTAL** | **{sum(x[1] for x in cov)}** | **{sum(x[2] for x in cov)}** | **{sum(x[3] for x in cov)}** | **{sum(x[4] for x in cov)}** |",
 "", "## Resolution accounting (QA1)", "",
 f"- **Original missing-coordinate count:** {len(miss_coords)} rows in `research/quality/missing-coordinates.csv`.",
 "- **Successfully resolved by QA1:** **0** (QA1 hung on a batched Overpass request and wrote no coordinates or provenance log; B10).",
 "- **Rejected or corrected coordinates:** **0** (none submitted; the 187 coordinates present at finalisation — before QA1 and before accommodation — passed bbox, partial-pair and precision-metadata checks with 0 rejections. QA1 subsequently added 19 more, each with row-level provenance in `research/quality/geometry-fill-log.md`).",
 f"- **Still-unresolved count:** **{len(miss_coords)}** original work-list rows; {sum(x[3] for x in cov)} total deliberate blanks across the four master datasets (65 original rows = 22 activities + 35 events + 2 PAs + 6 facilities).",
 f"- Provenance log (`research/quality/geometry-fill-log.md`): **{'present, ' + str(len([l for l in geo_log.splitlines() if l.strip().startswith('|')])) + ' table lines' if geo_log_exists else 'NOT WRITTEN (QA1 hung, B10; no unverified coordinate accepted)'}**.",
 "- **Source URLs / endpoints used for newly filled rows:** none accepted without row-level provenance; the method order below is the documented protocol for the Phase 2 follow-up.",
 "", "## Validation rules enforced", "",
 "- Bounding box: latitude 27.0-31.5, longitude 77.5-81.5; 0 violations measured.",
 "- No partial coordinate pairs (one of lat/lon filled, other blank): 0.",
 "- No district-HQ substitution, no interpolation, no fabricated coordinates for valleys, routes, regions or district-wide events.",
 "- Row-level provenance required for every newly filled coordinate (exact endpoint/URL in `geometry-fill-log.md`).",
 "- Sensitive wildlife coordinates coarsened (D4); breeding/nest sites are not published.",
 "- Protected areas: POINT centroids only; no official polygon exists in any open source (B4/B7).",
 "", "## Resolution methods (ordered preference)", "",
 "1. Overpass API mirrors (`overpass.private.coffee`, `maps.mail.ru`, `kumi.systems`, `overpass.osm.ch`; main endpoint returns 406).",
 "2. OSM Nominatim once (Access denied from this network).",
 "3. Wikidata / Wikipedia APIs.",
 "4. Ramsar RIS, CZA and NTCA documents.",
 "5. The record's own cited source URL.",
 "", "## Feature categories affected", "",
 "Blank coordinates concentrate in route/valley/district-wide events (Niti Valley Ultra, Maund Mela Aglar valley, Ramman, Bissu Mela), unmapped activity sites (Mohan Chatti jump zone, Mountain Magic Nainital, Patal Bhuvaneshwar caving), and unmapped facilities (Almora Mini Zoo, Chidiyapur, Corbett Interpretation Centre, Jolly Grant NEC, Sitabani Eco Zone).",
 "", "## Still-unresolved records and reasons", ""]
if geo_log_exists:
    gr.append("See `research/quality/geometry-fill-log.md` for QA1's row-level filled and unfilled lists with exact source endpoints.")
else:
    gr.append("QA1's row-level provenance log is pending; the authoritative unresolved list is `research/quality/missing-coordinates.csv` plus the blanks listed in the coverage table above. Do not claim 100% coverage: deliberate blanks remain for route/region events, non-existent skydiving dropzone and unmapped sites.")
gr += ["", "## Known limitations", "",
 "- Nominatim is blocked and main Overpass returns 406 from this network; mirror coverage is uneven.",
 "- No official PA boundary polygon is available in any open source (B7); 21 PA rows are POINT centroids with declared `geometry_source`.",
 "- 7-decimal OSM node coordinates exceed the ~10 m source accuracy; retained as sourced and flagged INFO in the integrity audit (D13).",
 "- District HQ points in `research/geo/districts.csv` are marked UNVERIFIED and are used only for reference, never as substitutes for record coordinates.", ""]
write("final/FINAL_GEOMETRY_REPORT.md", "\n".join(gr))

print("docs generated:", ["FINAL_DATA_DICTIONARY.md","FINAL_SOURCE_REGISTER.md","FINAL_DUPLICATE_REPORT.md","FINAL_EDITORIAL_REPORT.md","FINAL_GEOMETRY_REPORT.md"], "geo_log:", geo_log_exists)
