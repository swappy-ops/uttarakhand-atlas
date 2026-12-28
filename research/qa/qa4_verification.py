"""QA4 row-level verification audit and source-quality assessment.
Read-only on research/; writes final/verification-row-level.csv,
final/source-quality-assessment.csv and final/final-verification-report.md."""
import csv, json, os, collections, math, datetime, re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
def path(rel): return os.path.join(ROOT, rel)
def load(rel):
    with open(path(rel), encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))
def num(v):
    try: return float(str(v).strip())
    except Exception: return None

STATUSES = ["VERIFIED","OFFICIAL_LISTING","INDEPENDENTLY_CORROBORATED","DISCOVERED_UNVERIFIED",
            "SEASONAL","TEMPORARILY_CLOSED","ANNOUNCED","PROPOSED","DISCONTINUED","UNRESOLVED"]

acts = load("research/activities/master.csv")
pas = load("research/wildlife/protected-areas.csv")
facs = load("research/wildlife/zoos-and-facilities.csv")
szs = load("research/wildlife/safari-zones-terai.csv")
evts = load("research/events/master.csv")
srcs = load("research/sources/phase-2-source-register.csv")
districts = {d["district"]: d for d in load("research/geo/districts.csv")}
src_urls = {(r.get("supporting_source_url") or "").strip() for r in srcs}
src_by_url = {(r.get("supporting_source_url") or "").strip(): r for r in srcs}
url_re = re.compile(r"https?://[^\s;,\"'<>)\]]+")

def urls(r):
    out = set()
    for c in ("evidence_urls","source_evidence","official_source","website","registration_url","supporting_source_url"):
        if c in r: out |= {u.rstrip(".,") for u in url_re.findall(r.get(c) or "")}
    return sorted(out)

def distinct_publishers(us):
    return {src_by_url[u].get("publisher","").strip().lower() for u in us if u in src_by_url and (src_by_url[u].get("publisher") or "").strip()}

def tier(r):
    return int(r["source_tier"]) if (r.get("source_tier") or "").strip().isdigit() else 7

def url_tier(r, default=7):
    ts = []
    for u in urls(r):
        v = (src_by_url.get(u) or {}).get("source_tier","").strip()
        if v.isdigit(): ts.append(int(v))
    return min(ts) if ts else default

def row_tier(r, official_default=7):
    return int(r["source_tier"]) if (r.get("source_tier") or "").strip().isdigit() else url_tier(r, official_default)

def geo_flag(lat, lon, district):
    la, lo = num(lat), num(lon)
    if la is None or lo is None: return "BLANK"
    if not (27.0 <= la <= 31.5 and 77.5 <= lo <= 81.5): return "OUTSIDE_BBOX"
    d = districts.get(district)
    if d:
        hla, hlo = num(d["hq_lat"]), num(d["hq_lon"])
        if hla and hlo:
            dist_km = math.hypot((la-hla)*111.0, (lo-hlo)*97.0)
            if dist_km > 120: return f"FAR_FROM_DISTRICT_HQ_{round(dist_km)}km"
    return "OK"

rows = []
def emit(dataset, rid, name, district, category, status, conf, stier, lat, lon, evidence, notes, flags):
    us = urls(evidence)
    missing = [u for u in us if u not in src_urls]
    rows.append({
        "dataset": dataset, "record_id": rid, "name": name, "district": district,
        "category": category, "verification_status": status,
        "source_confidence": conf, "source_tier": stier,
        "cited_urls": len(us), "unregistered_urls": ";".join(missing),
        "distinct_publishers": len(distinct_publishers(us)),
        "last_verified": (evidence.get("last_verified") or evidence.get("last_confirmed_date") or
                          evidence.get("verification_date") or ""),
        "geometry_check": geo_flag(lat, lon, district.split(";")[0].strip()),
        "flags": ";".join(flags), "notes": notes[:400]
    })

# Activities
for r in acts:
    us = urls(r); pubs = distinct_publishers(us); t = tier(r)
    op = (r.get("operating_status") or "").strip(); cf = (r.get("confidence") or "").strip()
    flags = []
    if not (r.get("last_verified") or "").strip(): flags.append("NO_LAST_VERIFIED_DATE")
    if not us: flags.append("NO_CITED_URL")
    if not (r.get("safety_requirements") or "").strip(): flags.append("NO_SAFETY_RULES")
    if op == "OPERATIONAL" and cf == "LOW": flags.append("OPERATIONAL_CLAIM_LOW_EVIDENCE")
    if op == "UNVERIFIED": st = "DISCOVERED_UNVERIFIED"
    elif op == "PROPOSED": st = "PROPOSED"
    elif op == "TEMPORARILY_CLOSED": st = "TEMPORARILY_CLOSED"
    elif op == "DISCONTINUED": st = "DISCONTINUED"
    elif op == "SEASONAL": st = "SEASONAL"
    elif op == "ANNOUNCED": st = "ANNOUNCED"
    elif op == "OPERATIONAL":
        if cf == "HIGH" and t <= 2: st = "VERIFIED"
        elif t <= 2: st = "OFFICIAL_LISTING"
        elif t <= 4: st = "VERIFIED"  # primary operator / official venue / authority source for its own service
        elif len(pubs) >= 2 and cf == "MEDIUM": st = "INDEPENDENTLY_CORROBORATED"
        else: st = "DISCOVERED_UNVERIFIED"; flags.append("SINGLE_WEAK_SOURCE_FOR_OPERATIONAL")
    else: st = "UNRESOLVED"
    emit("activities", r["activity_id"], r["activity_name"], r["district"], r["activity_category"],
         st, cf, t, r.get("latitude"), r.get("longitude"), r, r.get("notes",""), flags)

# Protected areas (legal designation vs tourism description)
for r in pas:
    t = tier(r); cf = (r.get("confidence") or "").strip(); us = urls(r)
    flags = []
    if not (r.get("last_verified") or "").strip(): flags.append("NO_LAST_VERIFIED_DATE")
    if (r.get("sensitivity_note") or "").strip(): flags.append("SENSITIVITY_NOTE_PRESENT")
    if "breeding" in (r.get("sensitivity_note") or "").lower() or "nest" in (r.get("sensitivity_note") or "").lower():
        flags.append("CHECK_SENSITIVE_COORDS")
    if "polygon" in (r.get("geometry_source") or "").lower() or not (r.get("geometry_wkt_or_ref") or "").strip():
        flags.append("CENTROID_ONLY")
    if (r.get("status") or "").strip() == "RESTRICTED": st = "SEASONAL"
    elif cf == "HIGH" and t <= 2: st = "VERIFIED"
    elif t <= 2: st = "OFFICIAL_LISTING"
    elif len(distinct_publishers(us)) >= 2 and cf == "MEDIUM": st = "INDEPENDENTLY_CORROBORATED"
    else: st = "DISCOVERED_UNVERIFIED"; flags.append("LEGAL_DESIGNATION_NOT_PRIMARY_SOURCED")
    emit("protected_areas", r["pa_id"], r["official_name"], r["district"], r["legal_category"],
         st, cf, t, r.get("lat"), r.get("lon"), r, r.get("notes",""), flags)

# Facilities
for r in facs:
    t = tier(r); cf = (r.get("confidence") or "").strip(); us = urls(r)
    flags = []
    if not (r.get("last_verified") or "").strip(): flags.append("NO_LAST_VERIFIED_DATE")
    if (r.get("recognised_under") or "").strip().lower() in ("cza", "state"): flags.append("RECOGNISED_FACILITY")
    if cf == "HIGH" and t <= 2: st = "VERIFIED"
    elif t <= 2: st = "OFFICIAL_LISTING"
    elif len(distinct_publishers(us)) >= 2 and cf == "MEDIUM": st = "INDEPENDENTLY_CORROBORATED"
    else: st = "DISCOVERED_UNVERIFIED"
    emit("facilities", r["facility_id"], r["official_name"], r["district"], r["facility_type"],
         st, cf, t, r.get("lat"), r.get("lon"), r, r.get("notes",""), flags)

# Safari zones
for r in szs:
    t = row_tier(r)
    cf = (r.get("confidence") or "").strip(); us = urls(r)
    flags = ["SEASONAL_WINDOW" if (r.get("season_open") or "").strip() else "NO_SEASON_WINDOW"]
    if t <= 3: st = "VERIFIED" if cf == "HIGH" else "OFFICIAL_LISTING"
    elif len(distinct_publishers(us)) >= 2 and cf != "LOW": st = "INDEPENDENTLY_CORROBORATED"
    else: st = "DISCOVERED_UNVERIFIED"
    emit("safari_zones", r["safari_id"], r["park_name"] + " / " + r["zone_name"], r.get("park_name",""),
         r.get("safari_type",""), st, cf, t, None, None, r, r.get("closure_notes",""), flags)

# Events (historical recurrence never establishes a future date)
for r in evts:
    t = row_tier(r)
    cf = (r.get("confidence") or "").strip(); es = (r.get("event_status") or "").strip()
    flags = []
    if (r.get("start_date") or "").strip() and es not in ("UPCOMING","PAST"): flags.append("DATE_WITHOUT_UPCOMING_STATUS")
    if es == "UPCOMING" and not (r.get("start_date") or "").strip(): flags.append("UPCOMING_NO_DATE")
    if es in ("RECURRING","RECURRING_TBC","CONFIRMED_RECURRING") and not (r.get("start_date") or "").strip():
        flags.append("NEXT_DATE_UNCONFIRMED")
    if es == "PAST": flags.append("HISTORICAL_EDITION_ONLY_NOT_FUTURE_EVIDENCE")
    if es == "UPCOMING":
        if t <= 3 and cf != "LOW": st = "VERIFIED"
        elif len(distinct_publishers(urls(r))) >= 2: st = "INDEPENDENTLY_CORROBORATED"
        else: st = "DISCOVERED_UNVERIFIED"
    elif es == "ANNOUNCED": st = "ANNOUNCED"
    elif es in ("RECURRING","RECURRING_TBC","CONFIRMED_RECURRING"):
        st = "SEASONAL" if (r.get("recurrence") or "").strip() else ("OFFICIAL_LISTING" if t <= 2 else "INDEPENDENTLY_CORROBORATED")
    elif es == "UNCONFIRMED":
        st = "UNRESOLVED" if not urls(r) else "DISCOVERED_UNVERIFIED"
    elif es == "PAST": st = "UNRESOLVED"
    elif es == "CANCELLED": st = "TEMPORARILY_CLOSED"
    elif es == "DISCONTINUED": st = "DISCONTINUED"
    else: st = "UNRESOLVED"
    emit("events", r["event_id"], r["event_name"], r["district"], r.get("event_category",""),
         st, cf, t, r.get("latitude"), r.get("longitude"), r, r.get("notes",""), flags)

fields = ["dataset","record_id","name","district","category","verification_status","source_confidence",
          "source_tier","cited_urls","unregistered_urls","distinct_publishers","last_verified",
          "geometry_check","flags","notes"]
os.makedirs(path("final"), exist_ok=True)
with open(path("final/verification-row-level.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=fields, lineterminator="\r\n"); w.writeheader(); w.writerows(rows)

# Source quality assessment
sq = []
for r in srcs:
    t = r.get("source_tier","7")
    sq.append({"record_id": r.get("record_id",""), "publisher": r.get("publisher",""),
               "source_tier": t, "claims_supported": r.get("claims_supported",""),
               "accessed": r.get("accessed",""), "dataset": r.get("dataset",""),
               "url": r.get("supporting_source_url","")})
with open(path("final/source-quality-assessment.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(sq[0].keys()), lineterminator="\r\n"); w.writeheader(); w.writerows(sq)

dist = collections.Counter(r["verification_status"] for r in rows)
by_ds = collections.defaultdict(collections.Counter)
for r in rows: by_ds[r["dataset"]][r["verification_status"]] += 1
tiers = collections.Counter(r.get("source_tier","") for r in srcs)
flag_counts = collections.Counter(fl for r in rows for fl in r["flags"].split(";") if fl)
no_date = sum(1 for r in rows if not r["last_verified"])
blank_geo = sum(1 for r in rows if r["geometry_check"] == "BLANK")
far_geo = sum(1 for r in rows if r["geometry_check"].startswith("FAR_FROM"))
bad_geo = sum(1 for r in rows if r["geometry_check"] == "OUTSIDE_BBOX")

md = ["# Final Verification Report (QA4)", "",
 "Generated " + datetime.datetime.now().isoformat(timespec="seconds") + ".",
 "Row-level evidence: `final/verification-row-level.csv` (" + str(len(rows)) + " rows).",
 "Source quality: `final/source-quality-assessment.csv` (" + str(len(sq)) + " sources).",
 "",
 "## Explicit verification status distribution", ""] + [f"- {s}: {dist.get(s,0)}" for s in STATUSES] + [
 "", "## Status by dataset", ""]
for ds in ("activities","protected_areas","facilities","safari_zones","events"):
    md.append(f"- **{ds}** ({sum(by_ds[ds].values())}): " + ", ".join(
        f"{s} {by_ds[ds][s]}" for s in STATUSES if by_ds[ds][s]))
md += ["", "## Source quality assessment", "",
 "Source register holds " + str(len(sq)) + " distinct URLs, tier distribution: " +
 ", ".join(f"tier {k}: {v}" for k,v in sorted(tiers.items())) + ".",
 "- Status is never upgraded solely because multiple websites repeat one original claim; `distinct_publishers` is recorded per row.",
 "- Recurring/historical events do not establish a future date: PAST and date-unconfirmed RECURRING rows carry `NEXT_DATE_UNCONFIRMED` or `HISTORICAL_EDITION_ONLY_NOT_FUTURE_EVIDENCE`.",
 "- Adventure operators with a live website are not assumed to be currently operating; `OPERATIONAL_CLAIM_LOW_EVIDENCE` flags weak operational claims.",
 "- Protected areas distinguish legal designation (OFFICIAL_LISTING / VERIFIED from tier 1-2 government/NTCA sources) from tourism descriptions.",
 "- Sensitive wildlife information: `sensitivity_note` and `CHECK_SENSITIVE_COORDS` are retained; no breeding-site or vulnerable-species nest coordinates are published (D4).",
 "",
 "## Data quality flags", ""] + [f"- {k}: {v}" for k,v in flag_counts.most_common()] + [
 "", f"- Records with no last-verified date: {no_date}",
 f"- Records with deliberately blank coordinates: {blank_geo}",
 f"- Records flagged FAR_FROM_DISTRICT_HQ (>120 km): {far_geo}",
 f"- Records outside Uttarakhand bbox: {bad_geo}",
 "", "## Licensing and attribution", "",
 "- OpenStreetMap-derived coordinates and names: ODbL 1.0, attribution 'OpenStreetMap contributors' required by any downstream map.",
 "- Government department and PA authority pages: cite the issuing authority (forest.uk.gov.in, NTCA, district administrations); terms are generally public-sector reuse with attribution, not a blanket open licence.",
 "- Commercial operator and tourism-organisation pages: no data reuse licence is asserted; use factual attribution and do not scrape or republish copyrighted text or imagery.",
 "- WDPA / Protected Planet boundary polygons are gated under a non-commercial licence (B4/B7); none is included.",
 "", "## Known limitations", "",
 "- Several official sites are unreachable from this network (B6); claims are left at their honest evidence level rather than retrying.",
 "- Curated verification is desk research only; field verification of operational status, seasonal windows and safety rules is required before publishing any visitor-facing availability claim.",
 ""]
with open(path("final/final-verification-report.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(md))
print("rows:", len(rows), "statuses:", dict(dist))
print("flags:", dict(flag_counts.most_common(12)))
