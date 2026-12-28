"""Read-only extraction for the visual QA pass. Writes qa/visual-data.json only."""
import csv, json, os, collections

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
BBOX = dict(lat0=27.0, lat1=31.5, lon0=77.5, lon1=81.5)

def rows(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def num(v):
    try:
        return float(str(v).strip())
    except Exception:
        return None

datasets = [
    ("activities", "research/activities/master.csv", "activity_id", "activity_name", "latitude", "longitude", "district", "activity_category"),
    ("events", "research/events/master.csv", "event_id", "event_name", "latitude", "longitude", "district", "event_category"),
    ("protected_areas", "research/wildlife/protected-areas.csv", "pa_id", "official_name", "lat", "lon", "district", "legal_category"),
    ("facilities", "research/wildlife/zoos-and-facilities.csv", "facility_id", "official_name", "lat", "lon", "district", "facility_type"),
]

out = {"bbox": BBOX, "datasets": {}, "districts": []}

with open(os.path.join(ROOT, "research/geo/districts.csv"), encoding="utf-8-sig", newline="") as f:
    out["districts"] = [r for r in csv.DictReader(f)]

for key, rel, idc, namec, latc, lonc, distc, catc in datasets:
    rs = rows(rel)
    pts, blanks, outside, partial = [], [], [], []
    cats = collections.Counter()
    dists = collections.Counter()
    for r in rs:
        lat, lon = num(r.get(latc)), num(r.get(lonc))
        rid, name, dist, cat = r.get(idc), r.get(namec), r.get(distc), r.get(catc)
        cats[cat] += 1
        dists[dist] += 1
        if lat is None and lon is None:
            blanks.append({"id": rid, "name": name, "district": dist, "category": cat})
            continue
        if lat is None or lon is None:
            partial.append({"id": rid, "name": name, "lat": lat, "lon": lon})
            continue
        bad = not (BBOX["lat0"] <= lat <= BBOX["lat1"] and BBOX["lon0"] <= lon <= BBOX["lon1"])
        rec = {"id": rid, "name": name, "district": dist, "category": cat, "lat": lat, "lon": lon}
        if bad:
            outside.append(rec)
        else:
            pts.append(rec)
    out["datasets"][key] = {
        "file": rel, "total": len(rs), "points": pts, "blank": blanks,
        "partial": partial, "outside": outside,
        "with_coords": len(pts) + len(outside),
        "categories": dict(cats.most_common()), "by_district": dict(dists.most_common()),
    }

dst = os.path.join(os.path.dirname(__file__), "visual-data.json")
with open(dst, "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False)
print("wrote", dst)
for k, v in out["datasets"].items():
    print(k, "total", v["total"], "coords", v["with_coords"], "blank", len(v["blank"]),
          "partial", len(v["partial"]), "outside", len(v["outside"]))
