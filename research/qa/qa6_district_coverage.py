"""Cross-district coverage audit (13 districts) and known-gaps report.
Read-only on research/; writes final/FINAL_DISTRICT_COVERAGE.md, final/district-coverage-matrix.csv,
final/FINAL_KNOWN_GAPS.md."""
import csv, os, collections, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
def path(rel): return os.path.join(ROOT, rel)
def load(rel):
    with open(path(rel), encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))
def has(v): return bool((v or "").strip())

acts = load("research/activities/master.csv")
pas = load("research/wildlife/protected-areas.csv")
facs = load("research/wildlife/zoos-and-facilities.csv")
szs = load("research/wildlife/safari-zones-terai.csv")
evts = load("research/events/master.csv")
vr = {r["record_id"]: r for r in load("final/verification-row-level.csv")}
dl = {r["record_id"]: r for r in load("final/curation-decision-log.csv")}
districts = [r["district"] for r in load("research/geo/districts.csv")]

def in_district(record, d):
    val = (record.get("district") or "").strip()
    return d in [p.strip() for p in val.split(";")]

def split_districts(records, d):
    return [r for r in records if in_district(r, d)]

def id_of(rec):
    for c in ("activity_id","pa_id","facility_id","safari_id","event_id"):
        if c in rec: return rec[c]
    return ""

def coords_of(rec):
    la = rec.get("latitude") or rec.get("lat") or ""
    lo = rec.get("longitude") or rec.get("lon") or ""
    return has(la) and has(lo)

matrix = []
for d in districts:
    a, p, f, s, e = (split_districts(x, d) for x in (acts, pas, facs, szs, evts))
    records = a + p + f + e
    ids = [id_of(r) for r in records]
    vstats = collections.Counter(vr[i]["verification_status"] for i in ids if i in vr)
    conf = collections.Counter(r.get("confidence","") for r in records)
    coords = sum(1 for r in records if coords_of(r))
    cited = sum(1 for r in records if any(c in r and has(r[c]) for c in
                ("evidence_urls","source_evidence","official_source","website","supporting_source_url")))
    curated = sum(1 for r in a if dl.get(r["activity_id"],{}).get("decision") == "SELECTED")
    matrix.append({
        "district": d, "activities": len(a), "activities_operational": sum(1 for r in a if r.get("operating_status")=="OPERATIONAL"),
        "activity_categories": len({r["activity_category"] for r in a}),
        "curated_activities": curated, "operators_implied": len({o.strip() for r in a for o in (r.get("operator_ids") or "").split(";") if o.strip()}),
        "protected_areas": len(p), "facilities": len(f), "safari_zones_mentioned": len(s),
        "events": len(e), "events_upcoming": sum(1 for r in e if r.get("event_status")=="UPCOMING"),
        "records_with_coords": coords, "coords_total": len(records),
        "records_with_cited_source": cited, "verified_or_official": vstats["VERIFIED"]+vstats["OFFICIAL_LISTING"]+vstats["INDEPENDENTLY_CORROBORATED"],
        "discovered_unverified": vstats["DISCOVERED_UNVERIFIED"], "unresolved": vstats["UNRESOLVED"],
        "confidence_high": conf["HIGH"], "confidence_medium": conf["MEDIUM"], "confidence_low": conf["LOW"],
    })

with open(path("final/district-coverage-matrix.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(matrix[0].keys()), lineterminator="\r\n")
    w.writeheader(); w.writerows(matrix)

lines = ["# Final Cross-District Coverage — All 13 Uttarakhand Districts", "",
 "Generated " + datetime.datetime.now().isoformat(timespec="seconds") + ".",
 "Counts are deliberately **not equalised**: a district with fewer verified attractions retains fewer records.",
 "Machine-readable matrix: `final/district-coverage-matrix.csv`.", ""]
for m in matrix:
    d = m["district"]
    a = [r for r in acts if in_district(r,d)]
    p = [r for r in pas if in_district(r,d)]
    f = [r for r in facs if in_district(r,d)]
    e = [r for r in evts if in_district(r,d)]
    lines += [f"## {d}", "",
 f"- **Accommodation coverage:** not a dataset in this research phase (no accommodation inventory was commissioned); no accommodation rows are fabricated.",
 f"- **Settlements and attractions:** {m['activities']} activity-location rows across {m['activity_categories']} categories; {m['activities_operational']} OPERATIONAL; {m['curated_activities']} editorially featured.",
 f"- **Trekking and pilgrimage routes:** " + (", ".join(r["activity_name"] for r in a if any(k in (r["activity_name"]+" "+r.get("notes","")).lower() for k in ("trek","pilgrim","yatra","parikrama","pony"))) or "no named route/trekking row in this dataset"),
 f"- **Adventure activities:** " + (", ".join(f"{k} ({v})" for k,v in collections.Counter(r["activity_category"] for r in a).most_common(8)) or "none"),
 f"- **Protected areas and wildlife facilities:** {m['protected_areas']} protected areas; {m['facilities']} zoological/rescue/interpretation facilities; safari-zone rows mentioning this district: {m['safari_zones_mentioned']}.",
 f"- **Events and cultural information:** {m['events']} event records ({m['events_upcoming']} with confirmed upcoming date).",
 f"- **Geographic data coverage:** {m['records_with_coords']}/{m['coords_total']} records with coordinates (activities + PAs + facilities + events).",
 f"- **Source coverage:** {m['records_with_cited_source']}/{m['coords_total']} records with at least one cited URL/official source.",
 f"- **Verification quality:** VERIFIED/OFFICIAL/CORROBORATED {m['verified_or_official']}, DISCOVERED_UNVERIFIED {m['discovered_unverified']}, UNRESOLVED {m['unresolved']}; confidence HIGH {m['confidence_high']}, MEDIUM {m['confidence_medium']}, LOW {m['confidence_low']}.",
 f"- **Missing information / research gaps:** " + ("; ".join(sorted({r.get("notes","")[:120] for r in a+p+f+e if any(k in (r.get("notes","") or "").lower() for k in ("gap","unverified","no source","not confirmed","not found","unsourced","could not"))})) or "no explicit per-row gap note; see FINAL_KNOWN_GAPS.md for cross-district gaps"),
 ""]

with open(path("final/FINAL_DISTRICT_COVERAGE.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(lines))

# Known gaps
gaps = ["# Final Known Gaps and Recommended Fieldwork", "",
 "Generated " + datetime.datetime.now().isoformat(timespec="seconds") + ".",
 "These are honest research gaps, not targets to fill with invented records.", "",
 "## Structural / dataset gaps",
 "- No Phase 1 atlas entity store exists in this workspace (B1); name+coordinate join against a recovered Phase 1 dataset is pending.",
 "- No official protected-area boundary polygon is available in any open source (B4/B7); all PA rows are POINT centroids, not surveyed polygons.",
 "- No accommodation inventory was part of this research phase; district coverage reports state this explicitly.",
 "- Several official sites are unreachable from this network (B6), capping specific claims at MEDIUM/LOW.",
 "- Event dates: almost no 2027 mela dates are announced; recurring events carry no invented next date (D5).",
 "- Commercial operator evidence is uneven: no registered operator found for Champawat; registration/certification/insurance gaps on several operators.",
 "", "## District-level gaps and field recommendations", ""]
for m in matrix:
    d = m["district"]
    recs = [r for r in acts+pas+facs+evts if in_district(r,d)]
    unver = [id_of(r) for r in recs if id_of(r) in vr and vr[id_of(r)]["verification_status"] in ("DISCOVERED_UNVERIFIED","UNRESOLVED")]
    blank = [id_of(r) for r in recs if not coords_of(r)]
    gaps.append(f"- **{d}:** {len(unver)} unverified/unresolved records, {len(blank)} without coordinates. " +
                "Field priority: confirm operating status and safety/permit rules with district tourism office and on-site operators; " +
                "verify event dates from the organiser before publishing.")
gaps += ["", "## Named content gaps inherited from Phase 2 research", "",
 "- Champawat: thinnest district (5 activity records, all UNVERIFIED, no operator found).",
 "- Udham Singh Nagar: no confirmed safari gate inside the district (Dhela/Phato are Nainital; Jhilmil sources say Haridwar Forest Division).",
 "- Pauri Garhwal / Rudraprayag: Ganga Salil, Martola, Shrungi remain unsourced leads with provisional PAU prefix and district unestablished.",
 "- Existence-only event leads with no source: Sadhar Mela, Ran Almora, Koshi Devi Mela; Chaiti Mela Kashipur window unclear.",
 "- Kotdwar/Kotdwal mela unresolved as to which mela is meant; only Rojgar melas documented.",
 "- No Kumaon yoga/food festival or photography workshop with an official source; no standalone Garhwal music/art/photography event or market events recorded.",
 "- Alaknanda rafting (Chamoli) and Khatling Cave caving (Tehri): district-portal claims with no operator, put-in or permit scheme.",
 "- No hot-air balloon operator anywhere; no ice/snow records for Rudraprayag beyond claim level; no caving operator in Garhwal.",
 "- Skydiving: no operational civilian dropzone anywhere in Uttarakhand (8-claim audit in `research/activities/skydiving-audit.md`).",
 "- Protected-area area conflicts remain unresolved (Govind WLS 769 vs 486 km2; Askot 703 vs 600 km2; Sitabani 5.82 vs 58.25 km2; Nanda Devi NP conflicting published areas).",
 "- Recheck dates: early January 2027 (Uttarayani programme), after Vasant Panchami 2027 (Nanda Devi Raj Jat dinpatta), after 6 March 2027 (Kedarnath Rath Yatra declaration).", ""]
with open(path("final/FINAL_KNOWN_GAPS.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(gaps))
print("districts:", len(matrix), "totals:", {k: sum(m[k] for m in matrix) for k in ("activities","protected_areas","facilities","events","records_with_coords","coords_total")})
