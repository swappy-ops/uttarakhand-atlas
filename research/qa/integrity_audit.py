"""Automated read-only integrity audit for the Uttarakhand atlas research dataset.
Writes only research/qa/integrity-audit.json and research/qa/integrity-audit.md."""
import csv, json, os, re, collections, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
BBOX = (27.0, 31.5, 77.5, 81.5)
VALID_CATS = set("cycling mountain_biking road_cycling skydiving parasailing paragliding rappelling water_sports kayaking canoeing boating jet_skiing water_skiing white_water_rafting rock_climbing bungee_jumping ziplining flying_fox giant_swing skiing snowboarding mountaineering angling camping wildlife_safari horse_riding rope_course hot_air_balloon nature_walk caving".split())

def path(rel): return os.path.join(ROOT, rel)

def load(rel):
    with open(path(rel), encoding="utf-8-sig", newline="") as f:
        r = csv.DictReader(f)
        rows = list(r)
        return r.fieldnames, rows

def num(v):
    try: return float(str(v).strip())
    except Exception: return None

issues = []
def add(check, severity, detail, record=""):
    issues.append({"check": check, "severity": severity, "record": record, "detail": detail})

files = {
 "activities_master": "research/activities/master.csv",
 "activities_garhwal": "research/activities/act-garhwal.csv",
 "activities_kumaon": "research/activities/act-kumaon.csv",
 "operators": "research/activities/operator-register.csv",
 "pa_master": "research/wildlife/protected-areas.csv",
 "pa_terai": "research/wildlife/pa-terai.csv",
 "pa_highlands": "research/wildlife/pa-highlands.csv",
 "facilities": "research/wildlife/zoos-and-facilities.csv",
 "safari_master": "research/wildlife/safari-zones.csv",
 "safari_terai": "research/wildlife/safari-zones-terai.csv",
 "events_master": "research/events/master.csv",
 "events_garhwal": "research/events/evt-garhwal.csv",
 "events_kumaon": "research/events/evt-kumaon.csv",
 "events_recurring_g": "research/events/recurring-garhwal.csv",
 "events_recurring_k": "research/events/recurring-kumaon.csv",
 "events_unconf_g": "research/events/unconfirmed-garhwal.csv",
 "events_unconf_k": "research/events/unconfirmed-kumaon.csv",
 "districts": "research/geo/districts.csv",
 "src_register": "research/sources/phase-2-source-register.csv",
 "dup_records": "research/quality/duplicate-records.csv",
 "missing_coords": "research/quality/missing-coordinates.csv",
 "missing_evidence": "research/quality/missing-evidence.csv",
}
D = {}
headers = {}
for name, rel in files.items():
    try:
        headers[name], D[name] = load(rel)
    except Exception as e:
        add("file_load", "ERROR", f"{rel}: {e}")

# 1. duplicate / missing IDs and malformed rows
idcols = {"activities_master":"activity_id","activities_garhwal":"activity_id","activities_kumaon":"activity_id",
 "operators":"operator_id","pa_master":"pa_id","pa_terai":"pa_id","pa_highlands":"pa_id",
 "facilities":"facility_id","safari_master":"safari_id","safari_terai":"safari_id",
 "events_master":"event_id","events_garhwal":"event_id","events_kumaon":"event_id",
 "districts":"district_code","src_register":"record_id"}
for name, idc in idcols.items():
    if name not in D: continue
    seen = collections.Counter()
    for i, r in enumerate(D[name], 2):
        if None in r or any(k is None for k in r):
            add("malformed_csv", "ERROR", f"{files[name]} line {i}: extra fields", str(i))
        v = (r.get(idc) or "").strip()
        if not v: add("missing_id", "ERROR", f"{files[name]} line {i}: blank {idc}", str(i))
        seen[v] += 1
    for v, c in seen.items():
        if v and c > 1: add("duplicate_id", "ERROR", f"{files[name]}: {v} appears {c}x", v)

# 2. coordinates: bbox, partial, precision, precision metadata
coord_specs = [
 ("activities_master","latitude","longitude","coordinates_precision"),
 ("pa_master","lat","lon","coordinates_precision"),
 ("facilities","lat","lon",None),
 ("events_master","latitude","longitude",None),
 ("activities_garhwal","latitude","longitude","coordinates_precision"),
 ("activities_kumaon","latitude","longitude","coordinates_precision"),
 ("pa_terai","lat","lon","coordinates_precision"),
 ("pa_highlands","lat","lon","coordinates_precision"),
 ("events_garhwal","latitude","longitude",None),
 ("events_kumaon","latitude","longitude",None),
]
for name, lc, oc, pc in coord_specs:
    if name not in D: continue
    idc = idcols.get(name, "record_id")
    for r in D[name]:
        la, lo = num(r.get(lc)), num(r.get(oc))
        rid = r.get(idc, "")
        if (la is None) != (lo is None):
            add("partial_coords", "ERROR", f"{name}: only one of {lc}/{oc} filled", rid)
        elif la is not None:
            if not (BBOX[0] <= la <= BBOX[1] and BBOX[2] <= lo <= BBOX[3]):
                add("bbox", "ERROR", f"{name}: ({la},{lo}) outside Uttarakhand bbox", rid)
            for val, lbl in ((la, lc), (lo, oc)):
                s = str(r.get(lbl)).strip()
                dec = len(s.split(".")[1]) if "." in s else 0
                if dec > 6: add("coord_precision", "INFO", f"{name}: {lbl}={s} has {dec} decimals (OSM node precision; over-precise vs ~10 m source accuracy, not a validation failure)", rid)
            if pc and not (r.get(pc) or "").strip():
                add("missing_provenance", "WARN", f"{name}: coordinates filled but {pc} blank", rid)

# 3. controlled vocabularies & district consistency
districts = {r["district"].strip() for r in D.get("districts", []) if r.get("district")}
dcodes = {r["district_code"].strip() for r in D.get("districts", []) if r.get("district_code")}
for row in D.get("activities_master", []):
    if (row.get("activity_category") or "").strip() not in VALID_CATS:
        add("category_vocab", "ERROR", f"unknown activity_category {row.get('activity_category')}", row.get("activity_id"))
    d = (row.get("district") or "").strip()
    if d and d not in districts: add("district_vocab", "ERROR", f"unknown district {d}", row.get("activity_id"))
    for oid in [x.strip() for x in (row.get("operator_ids") or "").split(";") if x.strip()]:
        pass
for name, dc in [("activities_master","district"),("events_master","district"),("facilities","district"),
                 ("pa_master","district")]:
    for r in D.get(name, []):
        val = (r.get(dc) or "").strip()
        if not val: continue
        if name == "pa_master":  # free-text multi-district with notes; check containment instead
            for d in districts:
                if d in val: break
            else:
                add("district_vocab", "WARN", f"{name}: no controlled district name in '{val}'", r.get("pa_id",""))
            continue
        for part in [p.strip() for p in val.split(";")]:
            if part and part not in districts:
                add("district_vocab", "WARN", f"{name}: district token '{part}' not in districts.csv", r.get("activity_id") or r.get("event_id") or r.get("facility_id", ""))
for r in D.get("events_master", []):
    code = (r.get("event_id") or "").split("-")[1] if "-" in (r.get("event_id") or "") else ""
    if code and code not in dcodes: add("district_code", "ERROR", f"bad event_id district code {code}", r.get("event_id"))

# 4. foreign keys
op_ids = {r["operator_id"].strip() for r in D.get("operators", [])}
for r in D.get("activities_master", []):
    for oid in [x.strip() for x in (r.get("operator_ids") or "").split(";") if x.strip()]:
        if oid not in op_ids: add("fk_operator", "ERROR", f"operator_ids references missing {oid}", r.get("activity_id"))
pa_ids = {r["pa_id"].strip() for r in D.get("pa_master", [])}
for r in D.get("safari_terai", []):
    if r.get("pa_id","").strip() not in pa_ids:
        add("fk_safari_pa", "ERROR", f"pa_id {r.get('pa_id')} missing", r.get("safari_id"))
evt_ids = {r["event_id"].strip() for r in D.get("events_master", [])}
for name in ("events_recurring_g","events_recurring_k","events_unconf_g","events_unconf_k"):
    for r in D.get(name, []):
        if r.get("event_id","").strip() not in evt_ids:
            add("fk_event_projection", "ERROR", f"{name}: orphan event_id {r.get('event_id')}", r.get("event_id"))
for r in D.get("dup_records", []):
    ds = r.get("dataset","")
    for side in ("id_a","id_b"):
        v = (r.get(side) or "").strip()
        pool = {"wildlife": pa_ids | {x["facility_id"] for x in D.get("facilities",[])} | {x["safari_id"] for x in D.get("safari_terai",[])}, "events": evt_ids}.get(ds, set())
        if ds == "activities": pool = {x["activity_id"] for x in D.get("activities_master",[])} | op_ids
        if v and pool and v not in pool:
            sev = "INFO" if "deleted" in (r.get("action") or "").lower() else "WARN"
            add("fk_duplicate_register", sev, f"duplicate-records.csv {side}={v} not in {ds} master (historical tombstone if deleted)", v)

# 5. contradictory statuses
for r in D.get("events_master", []):
    st = (r.get("event_status") or "").strip()
    if st == "UPCOMING" and not (r.get("start_date") or "").strip():
        add("status_contradiction", "ERROR", "UPCOMING without start_date", r.get("event_id"))
    if st not in {"UPCOMING","CONFIRMED_RECURRING","RECURRING_TBC","ANNOUNCED","TENTATIVE","PAST","CANCELLED","DISCONTINUED","RECURRING","UNCONFIRMED"}:
        add("status_vocab", "WARN", f"unusual event_status {st}", r.get("event_id"))
for r in D.get("activities_master", []):
    op = (r.get("operating_status") or "").strip()
    conf = (r.get("confidence") or "").strip()
    if op == "OPERATIONAL" and conf == "HIGH":
        add("status_check", "INFO", "OPERATIONAL with HIGH confidence (verify tier 1-2)", r.get("activity_id"))

# 6. JSON parity
for jsonrel, csvkey in [("research/activities/master.json","activities_master"),
                        ("research/events/master.json","events_master"),
                        ("research/wildlife/protected-areas.json","pa_master")]:
    jp = path(jsonrel)
    try:
        with open(jp, encoding="utf-8-sig") as f: j = json.load(f)
        n_csv = len(D.get(csvkey, []))
        if isinstance(j, list) and len(j) != n_csv:
            add("json_parity", "ERROR", f"{jsonrel} has {len(j)} rows, CSV has {n_csv}")
        elif isinstance(j, list) and j:
            jkeys = set(j[0].keys()); ckeys = set(headers[csvkey])
            if jkeys != ckeys:
                add("json_parity", "WARN", f"{jsonrel} keys differ from CSV header: {sorted(jkeys ^ ckeys)}")
    except Exception as e:
        add("json_valid", "ERROR", f"{jsonrel}: {e}")

# 7. master / regional parity (by ID set and key columns)
pairs = [("activities_master","activities_garhwal","activity_id"),("activities_master","activities_kumaon","activity_id"),
         ("pa_master","pa_terai","pa_id"),("pa_master","pa_highlands","pa_id"),
         ("events_master","events_garhwal","event_id"),("events_master","events_kumaon","event_id")]
for m, reg, idc in pairs:
    if m not in D or reg not in D: continue
    mid = {r[idc] for r in D[m] if r.get(idc)}
    rid = {r[idc] for r in D[reg] if r.get(idc)}
    extra = rid - mid
    if extra: add("master_regional", "ERROR", f"{reg} has {len(extra)} IDs absent from {m}: {sorted(extra)[:8]}")
    mrow = {r[idc]: r for r in D[m] if r.get(idc)}
    cols = set(headers[m]) & set(headers[reg])
    diff = 0
    for k in rid & set(mrow):
        for c in cols:
            if c in ("last_verified","added_date"): continue
            if (mrow[k].get(c) or "").strip() != (next(x for x in D[reg] if x.get(idc)==k).get(c) or "").strip():
                diff += 1
    if diff: add("master_regional", "WARN", f"{m} vs {reg}: {diff} differing cell values on shared IDs")

# 8. source references: URLs cited in evidence columns vs register
reg_urls = {(r.get("supporting_source_url") or r.get("url") or "").strip() for r in D.get("src_register", [])}
cited = set()
url_re = re.compile(r"https?://[^\s;,\"'<>)\]]+")
url_cols = ("evidence_urls","source_evidence","official_source","website","registration_url","supporting_source_url")
for name in ("activities_master","pa_master","facilities","events_master","safari_terai","operators"):
    for r in D.get(name, []):
        for c in url_cols:
            if c in r: cited |= set(url_re.findall(r.get(c) or ""))
missing_urls = sorted(u.rstrip(".,") for u in cited if u.rstrip(".,") not in reg_urls)
add("source_register", "INFO", f"{len(cited)} distinct cited URLs; {len(missing_urls)} not in phase-2-source-register.csv")

# 9. duplicate records across exports (same ID twice in projections)
for grp in ("events_recurring_g","events_recurring_k"):
    pass
proj = [r.get("event_id") for n in ("events_recurring_g","events_recurring_k","events_unconf_g","events_unconf_k") for r in D.get(n, [])]
dups = [k for k,v in collections.Counter(proj).items() if v > 1]
add("projection_overlap", "INFO", f"{len(dups)} event_ids appear in more than one projection file (allowed where 'unconfirmed' means next date unknown)")

report = {
 "generated": datetime.datetime.now().isoformat(timespec="seconds"),
 "row_counts": {k: len(v) for k,v in D.items()},
 "issue_counts": dict(collections.Counter(i["severity"] for i in issues)),
 "checks_failed": dict(collections.Counter(i["check"] for i in issues)),
 "issues": issues,
 "cited_urls": len(cited), "registered_urls": len(reg_urls), "unregistered_urls": missing_urls[:50],
}
with open(path("research/qa/integrity-audit.json"), "w", encoding="utf-8") as f:
    json.dump(report, f, indent=2, ensure_ascii=False)

lines = ["# Automated Integrity Audit", "", "Generated " + report["generated"],
 "", "## Row counts", ""] + [f"- {k}: {v}" for k,v in report["row_counts"].items()] + [
 "", "## Issue counts", ""] + [f"- {k}: {v}" for k,v in report["issue_counts"].items()] + [
 "", "## Issues", ""]
for i in issues:
    lines.append(f"- **{i['severity']}** `{i['check']}` {i['record']}: {i['detail']}")
lines += ["", f"URLs cited in records: {len(cited)}; registered: {len(reg_urls)}; unregistered sample: {len(missing_urls)}"]
with open(path("research/qa/integrity-audit.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(lines) + "\n")
print("issues:", report["issue_counts"])
print("checks:", report["checks_failed"])
