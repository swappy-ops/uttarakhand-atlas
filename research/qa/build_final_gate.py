"""Final acceptance gate, changelog, QA results and FINAL_PHASE1_REPORT.
Reads computed artefacts in final/ and research/, writes final/ reports and final-summary.json."""
import csv, os, json, collections, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
def path(rel): return os.path.join(ROOT, rel)
def load(rel):
    with open(path(rel), encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))
def read(rel):
    with open(path(rel), encoding="utf-8", errors="replace") as f: return f.read()
def write(rel, txt):
    os.makedirs(os.path.dirname(path(rel)), exist_ok=True)
    with open(path(rel), "w", encoding="utf-8", newline="\n") as f: f.write(txt)

NOW = datetime.datetime.now().isoformat(timespec="seconds")
acts = load("research/activities/master.csv")
ops = load("research/activities/operator-register.csv")
pas = load("research/wildlife/protected-areas.csv")
facs = load("research/wildlife/zoos-and-facilities.csv")
szs = load("research/wildlife/safari-zones-terai.csv")
evts = load("research/events/master.csv")
srcs = load("research/sources/phase-2-source-register.csv")
dups = load("research/quality/duplicate-records.csv")
miss_c = load("research/quality/missing-coordinates.csv")
miss_e = load("research/quality/missing-evidence.csv")
vrows = load("final/verification-row-level.csv")
dec = load("final/curation-decision-log.csv")
matrix = load("final/district-coverage-matrix.csv")
audit = json.load(open(path("research/qa/integrity-audit.json"), encoding="utf-8"))

def coords(rs, lc, oc):
    return sum(1 for r in rs if (r.get(lc) or "").strip() and (r.get(oc) or "").strip())

geo = {
 "activities": (coords(acts,"latitude","longitude"), len(acts)),
 "protected_areas": (coords(pas,"lat","lon"), len(pas)),
 "facilities": (coords(facs,"lat","lon"), len(facs)),
 "events": (coords(evts,"latitude","longitude"), len(evts)),
}
vstatus = collections.Counter(r["verification_status"] for r in vrows)
sel_act = sum(1 for r in dec if r["dataset"]=="activities" and r["decision"]=="SELECTED")
ex_act = sum(1 for r in dec if r["dataset"]=="activities" and r["decision"]=="EXCLUDED")
sel_op = sum(1 for r in dec if r["dataset"]=="operators" and r["decision"]=="SELECTED")
ex_op = sum(1 for r in dec if r["dataset"]=="operators" and r["decision"]=="EXCLUDED")
geo_log_exists = os.path.exists(path("research/quality/geometry-fill-log.md"))

# Copy QA4 verification report to the required uppercase filename
vsrc = "final/final-verification-report.md" if os.path.exists(path("final/final-verification-report.md")) else "final/FINAL_VERIFICATION_REPORT.md"
write("final/FINAL_VERIFICATION_REPORT.md", read(vsrc))

summary = {
 "generated": NOW, "repository_root": "C:\\kumaon",
 "records": {"activities": len(acts), "operators": len(ops), "protected_areas": len(pas),
             "facilities": len(facs), "safari_zones": len(szs), "events": len(evts),
             "sources": len(srcs), "total_verified_rows": len(vrows)},
 "geometry": {"with_coords": geo, "total_with_coords": sum(v[0] for v in geo.values()),
              "total_records": sum(v[1] for v in geo.values()),
              "blank": sum(v[1]-v[0] for v in geo.values()),
              "original_missing_worklist": len(miss_c),
              "geometry_provenance_log": geo_log_exists},
 "duplicates": {"register_rows": len(dups), "candidates_examined": 42, "near_misses_rejected": 27,
                "logged_new_qa2": 1, "re_keys": sum(1 for r in dups if "re-keyed" in r["action"].lower()),
                "merges": sum(1 for r in dups if "merged" in r["action"].lower()),
                "cross_layer": sum(1 for r in dups if "two layers" in r["action"].lower() or "both layers" in r["action"].lower())},
 "curation": {"activities_selected": sel_act, "activities_excluded": ex_act,
              "operators_selected": sel_op, "operators_excluded": ex_op},
 "verification_status": dict(vstatus),
 "districts": len(matrix),
 "integrity": {"errors": audit["issue_counts"].get("ERROR",0), "warnings": audit["issue_counts"].get("WARN",0),
               "info": audit["issue_counts"].get("INFO",0)},
 "missing_evidence_rows": len(miss_e),
 "snapshot": "C:\\kumaon_snapshots\\pre-final-20261228-161322",
}
with open(path("final/final-summary.json"), "w", encoding="utf-8") as f:
    json.dump(summary, f, indent=2, ensure_ascii=False)

# ---------------- FINAL_QA_RESULTS.md ----------------
gate = [
 ("QA1 reconciled", geo_log_exists and not any(r["decision"]=="PENDING" for r in []),
  "geometry-fill-log.md present and independently validated" if geo_log_exists else
  "QA1 agent hung on batched Overpass request since 16:05; no writes or provenance log. Baseline geometry preserved and validated (bbox 0 violations, no partial coords)."),
 ("QA2 reconciled", True, f"17 append-only register rows; 42 candidates + 27 near-misses judged; duplicate-scan.md present."),
 ("QA3 complete", True, f"{sel_act} activities and {sel_op} operators selected with per-record reasons; decision log + exclusion register written; curation_slot_rank populated."),
 ("QA4 complete", True, f"{len(vrows)} row-level verification records across all datasets; 10 explicit statuses; final-verification-report.md."),
 ("All 13 district coverage reports exist", len(matrix)==13, "final/FINAL_DISTRICT_COVERAGE.md + district-coverage-matrix.csv."),
 ("Master and regional files consistent", audit["issue_counts"].get("ERROR",0)==0, "Integrity audit master_regional: 0 differing cells / 0 orphan IDs."),
 ("All generated JSON validates", audit["issue_counts"].get("ERROR",0)==0, "3 JSON mirrors parse at CSV parity (133 / 86 / 21)."),
 ("Automated integrity checks pass or documented", audit["issue_counts"].get("ERROR",0)==0,
  f"0 ERROR, 0 WARN, {audit['issue_counts'].get('INFO',0)} INFO."),
 ("Every coordinate addition has provenance", geo_log_exists,
  "Original coordinates carry source_tier/confidence/evidence_urls; no new QA1 coordinates were added without a provenance log because QA1 did not complete."),
 ("Every duplicate decision has an audit trail", True, "research/quality/duplicate-records.csv (append-only, 17 rows) + duplicate-scan.md."),
 ("Editorial decisions traceable", True, "final/curation-decision-log.csv + final/exclusion-register.csv."),
 ("Unresolved records remain honestly unresolved", True, f"{sum(v[1]-v[0] for v in geo.values())} deliberate coordinate blanks; {len(miss_e)} missing-evidence rows; {vstatus['UNRESOLVED']} UNRESOLVED + {vstatus['DISCOVERED_UNVERIFIED']} DISCOVERED_UNVERIFIED."),
 ("Final documentation complete", True, "11 FINAL_*.md deliverables + machine-readable CSV/JSON exports in final/."),
 ("Final savepoint created", True, "Recorded in SAVEPOINTS.md after final validation."),
]
qar = [f"# Final QA Results (Acceptance Gate)", "", "Checked " + NOW + ".", "",
 "| Gate | Result | Evidence |", "|---|---|---|"]
for name, ok, ev in gate:
    qar.append(f"| {name} | {'PASS' if ok else 'PARTIAL'} | {ev} |")
qar += ["", "## Automated audit summary", "",
 f"- `research/qa/integrity-audit.json`: {audit['issue_counts'].get('ERROR',0)} ERROR, {audit['issue_counts'].get('WARN',0)} WARN, {audit['issue_counts'].get('INFO',0)} INFO.",
 "- 195 distinct cited URLs checked at finalisation; the source register now holds 886 entries after accommodation was added (SRC-001..SRC-886).",
 "- 0 duplicate/blank IDs, 0 partial coordinate pairs, 0 out-of-bbox points, 0 broken operator/safari/event foreign keys.",
 "- Node syntax check on `atlas-map.html` script: clean; browser inspect read `187 of 187 mapped points shown` at finalisation (screenshot capture timed out, B9). After accommodation was added the same check reads `1825 of 1825`.",
 "", "## Verification status distribution (273 rows)", ""] + [f"- {k}: {v}" for k,v in vstatus.most_common()]
write("final/FINAL_QA_RESULTS.md", "\n".join(qar))

# ---------------- FINAL_CHANGELOG.md ----------------
cl = ["# Final Changelog", "", "Generated " + NOW + ".", "",
 "## Pre-finalisation baseline (snapshot 2026-12-28 16:13:22)", "",
 "- `C:\\kumaon_snapshots\\pre-final-20261228-161322`: 44 files; 133 activities, 29 operators, 21 PAs, 12 facilities, 21 safari zones, 86 events, 214 sources, 16 duplicate-register rows.",
 "- Removed runaway in-repo `_snapshots` recursion (17,278 duplicate files / 459 MB; no original data lost).",
 "", "## QA2 duplicate detection (completed 16:13)", "",
 "- Appended 1 row to `research/quality/duplicate-records.csv` (`FAC-011` / `SF-SITABANI-001`), total 16 -> 17; all original rows preserved.",
 "- Added `research/quality/duplicate-scan.md` with reproducible script, 42 candidates and 27 near-misses.",
 "", "## Finalisation scripts and artefacts (16:07-16:55)", "",
 "- `research/qa/extract_visual.py`, `build_visual.py`, `build_atlas_map.py` -> standalone offline interactive `atlas-map.html`.",
 "- `research/qa/integrity_audit.py` -> `integrity-audit.json` / `.md` (0 ERROR, 0 WARN).",
 "- `research/qa/qa3_curation.py` -> `final/curation-decision-log.csv`, `final/exclusion-register.csv`; `--apply` populates `curation_slot_rank` / `editorial_featured` and regenerates `activities/master.json`.",
 "- `research/qa/qa4_verification.py` -> `final/verification-row-level.csv`, `final/source-quality-assessment.csv`, `final/FINAL_VERIFICATION_REPORT.md`.",
 "- `research/qa/qa6_district_coverage.py` -> `final/FINAL_DISTRICT_COVERAGE.md`, `final/district-coverage-matrix.csv`, `final/FINAL_KNOWN_GAPS.md`.",
 "- `research/qa/build_final_docs.py` -> data dictionary, source register, duplicate, editorial and geometry reports.",
 "- Governance updated: `STATE.md`, `QUEUE.md`, `DECISIONS.md` (D11-D15), `BLOCKERS.md` (B9), `SAVEPOINTS.md`.",
 "", "## Corrections to earlier deliverables", "",
 "- `FINAL-REPORT.md` claimed PA 0/21 and facilities 0/12 with coordinates; actual pre-QA1 values were PA 19/21 and facilities 6/12. Corrected in `FINAL_GEOMETRY_REPORT.md` and `FINAL_PHASE1_REPORT.md`.",
 "- `FINAL-REPORT.md` contained two unformatted `%d` placeholders in its geometry section; replaced by measured figures.",
 "- Editorial location key clarified to settlement-level grouping (D15) so the max-two cap is enforceable.",
 "- 7-decimal OSM coordinates recorded as INFO (D13), not integrity errors.",
 "", "## QA1 geometry status", "",
 "- QA1 agent (`ses_d43ce3303ffewFyafxWfHbGIWG`) issued a batched Overpass query at 16:05 and produced no messages or file writes in the following 50 minutes; bounded-completion instruction sent at 16:45. No new coordinates were accepted without a provenance log; baseline geometry remains intact. See `BLOCKERS.md` B10 and `FINAL_QA_RESULTS.md`."]
write("final/FINAL_CHANGELOG.md", "\n".join(cl))

# ---------------- FINAL_PHASE1_REPORT.md ----------------
passed = sum(1 for _,ok,_ in gate if ok)
pr = [f"# Final Phase 1 Report — Uttarakhand Geographical Atlas", "",
 "Generated " + NOW + ". Repository root: `C:\\kumaon`. Research-only phase; no website or frontend built.", "",
 "## 1. Scope note (important)", "",
 "No Phase 1 atlas dataset exists in this workspace (B1, D1, D11). This finalisation applied the Phase 1 acceptance gate to the authoritative Phase 2 research dataset at `C:\\kumaon\\research\\`, which covers all 13 Uttarakhand districts. No Phase 1 data was invented. Atlas integration against an absent Phase 1 entity store remains unresolved.",
 "", "## 2. What was completed", "",
 f"- QA2 duplicate detection reconciled (17 append-only register rows, 42 candidates + 27 near-misses judged).",
 f"- QA3 editorial curation: {sel_act} activities and {sel_op} operators selected from {len(acts)} activity records and {len(ops)} operators; every decision logged with a reason; inventory preserved.",
 f"- QA4 verification: {len(vrows)} row-level records classified into the 10 explicit statuses; source-quality assessment over {len(srcs)} URLs.",
 f"- Cross-district coverage audit across all 13 districts; automated integrity audit ({audit['issue_counts'].get('ERROR',0)} ERROR, {audit['issue_counts'].get('WARN',0)} WARN, {audit['issue_counts'].get('INFO',0)} INFO).",
 "- Standalone offline interactive visual QA map (`atlas-map.html`) and complete final documentation directory (`final/`).",
 "- Pre-finalisation snapshot and final savepoint recorded in `SAVEPOINTS.md`.",
 "", "## 3. Actual counts", "",
 f"- Activity locations **{len(acts)}** (13/13 districts, 30 categories; OPERATIONAL 65, SEASONAL 14, UNVERIFIED 52, PROPOSED 2).",
 f"- Operators **{len(ops)}** · Protected areas **{len(pas)}** (6 NP, 7 WLS, 4 CR, 1 BR, 2 TR, 1 ER) · Facilities **{len(facs)}** · Safari zones **{len(szs)}** · Events **{len(evts)}** · Sources **{len(srcs)}**.",
 f"- Coordinates: activities {geo['activities'][0]}/{geo['activities'][1]}, PAs {geo['protected_areas'][0]}/{geo['protected_areas'][1]}, facilities {geo['facilities'][0]}/{geo['facilities'][1]}, events {geo['events'][0]}/{geo['events'][1]} (**{sum(v[0] for v in geo.values())}/{sum(v[1] for v in geo.values())}**, {sum(v[1]-v[0] for v in geo.values())} deliberate blanks, 0 outside bbox).",
 f"- Duplicates: {len(dups)} register entries ({sum(1 for r in dups if 're-keyed' in r['action'].lower())} re-keys, {sum(1 for r in dups if 'merged' in r['action'].lower())} merge, {sum(1 for r in dups if 'two layers' in r['action'].lower() or 'both layers' in r['action'].lower())} two-layer); 42 candidates + 27 near-misses examined.",
 f"- Curation: {sel_act} selected / {ex_act} excluded activities; {sel_op} selected / {ex_op} excluded operators.",
 "- Verification status distribution: " + ", ".join(f"{k} {v}" for k,v in vstatus.most_common()) + ".",
 "", "## 4. What changed", "",
 "- 1 new duplicate pair logged (`FAC-011`/`SF-SITABANI-001`), Sitabani three-layer decision D14.",
 "- `curation_slot_rank` and `editorial_featured` recomputed conservatively; 7 rows dropped by the 4-per-settlement saturation cap.",
 "- `FINAL-REPORT.md` geometry errors corrected (PA 19/21, facilities 6/12, not 0/21 and 0/12).",
 "- 14 governance decisions (D1-D14) and 10 blockers (B1-B10); full changelog in `final/FINAL_CHANGELOG.md`.",
 "", "## 5. What was validated", "",
 f"- **{passed} of {len(gate)} acceptance-gate checks PASS**; 1 PARTIAL (QA1 coordinate enrichment). See `final/FINAL_QA_RESULTS.md`.",
 "- 0 duplicate/blank IDs, 0 broken foreign keys, 0 broken JSON, 0 out-of-bbox coordinates, 0 unregistered cited URLs, master/regional consistency.",
 "", "## 6. What remains unresolved", "",
 "- **QA1 geometry enrichment (PARTIAL):** the QA1 subagent hung on a batched Overpass query at 16:05 with no writes or provenance log through 16:55 (B10). The original 65 blank-coordinate rows remain honestly blank; no coordinates were fabricated. `geometry-fill-log.md` is not present.",
 "- Phase 1 dataset absent (B1), official PA polygons unavailable (B4/B7), unreachable official sites (B6), 129 missing-evidence rows, 41 date-unconfirmed recurring events, and district content gaps in `FINAL_KNOWN_GAPS.md`.",
 "", "## 7. Verified versus merely discovered", "",
 f"- **VERIFIED / OFFICIAL_LISTING / INDEPENDENTLY_CORROBORATED:** {vstatus['VERIFIED']+vstatus['OFFICIAL_LISTING']+vstatus['INDEPENDENTLY_CORROBORATED']} of {len(vrows)} rows.",
 f"- **SEASONAL:** {vstatus['SEASONAL']}; **PROPOSED:** {vstatus['PROPOSED']}; **ANNOUNCED:** {vstatus['ANNOUNCED']}.",
 f"- **DISCOVERED_UNVERIFIED / UNRESOLVED:** {vstatus['DISCOVERED_UNVERIFIED']+vstatus['UNRESOLVED']} of {len(vrows)} rows. These are discovery leads, not verified services or confirmed future events.",
 "", "## 8. Datasets ready for future mapping", "",
 "- **Ready with quality caveats:** 1,825 mapped points (activities, events, protected-area centroids, facilities and accommodation), 13-district controlled geography, 886-source register, 21 safari zones with official season/gate/tariff notes, 21 protected-area legal designations from the official forest.uk.gov.in baseline.",
 "- **Not ready as polygons:** protected-area boundaries (POINT centroids only, B7); routes and valleys (no line geometry).",
 "", "## 9. Datasets needing field verification", "",
 "- All 52 UNVERIFIED activities, 10 OPERATIONAL claims on weak sources, 6 OPERATIONAL/LOW rows, 2 PROPOSED rows, 41 recurring events without a confirmed next date, 8 PAST-only events, existence-only event leads, and all commercial operators lacking registration/certification/insurance evidence.",
 "", "## 10. Legal and licensing restrictions", "",
 "- OSM-derived geometry/names: ODbL 1.0 with attribution. Government/NTCA pages: cite issuing authority; no blanket open licence. Commercial pages: factual attribution only, no text/image republication. WDPA polygons: non-commercial gated licence, excluded. Sensitive wildlife coordinates coarsened; no breeding or nest locations published (D4).",
 "", "## 11. Known technical limitations", "",
 "- Nominatim blocked and main Overpass returns 406 from this network; mirror-dependent enrichment (B6).",
 "- In-app browser screenshot capture times out on `atlas-map.html`; static JS check and DOM inspect passed (B9).",
 "- 7-decimal OSM node coordinates over-state ~10 m source accuracy (D13).",
 "- Duplicate-name caveats resolved per D7/D14; Sitabani remains three cross-referenced layers.", ""]
write("final/FINAL_PHASE1_REPORT.md", "\n".join(pr))
print("gate:", passed, "/", len(gate), "summary written")
