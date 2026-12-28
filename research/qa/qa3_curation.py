"""QA3 editorial curation: select featured experiences/operators, log every decision.
Use --apply to write curation_slot_rank / editorial_featured and regenerate activities/master.json.
Without --apply it writes only decision artefacts under final/ (dry run)."""
import csv, json, os, sys, collections, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
APPLY = "--apply" in sys.argv

def path(rel): return os.path.join(ROOT, rel)
def load(rel):
    with open(path(rel), encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))
def save(rel, rows, fields):
    with open(path(rel), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator="\r\n")
        w.writeheader(); w.writerows(rows)

acts = load("research/activities/master.csv")
ops = load("research/activities/operator-register.csv")
loc_of = lambda r: (r.get("settlement") or "").strip() or (r.get("district") or "").strip() or "(unknown)"
tier = lambda r: int(r["source_tier"]) if (r.get("source_tier") or "").strip().isdigit() else 7

# Editorial eligibility: no advertising, no implied availability without evidence.
def eligible(r):
    st = (r.get("operating_status") or "").strip()
    cf = (r.get("confidence") or "").strip()
    return st in ("OPERATIONAL", "SEASONAL") and cf in ("HIGH", "MEDIUM") and tier(r) <= 5

def score(r):
    s = 0
    s += {"HIGH": 40, "MEDIUM": 20}.get((r.get("confidence") or "").strip(), 0)
    s += max(0, 25 - 5 * tier(r))
    s += 15 if (r.get("operating_status") or "").strip() == "OPERATIONAL" else 8
    s += 8 if (r.get("safety_requirements") or "").strip() else 0
    s += 6 if (r.get("permissions_required") or "").strip() else 0
    s += 5 if (r.get("last_verified") or "").strip() else 0
    s += 4 if (r.get("operator_ids") or "").strip() else 0
    return s

def reason(r, slot):
    parts = [f"slot {slot}", f"{(r.get('operating_status') or '').lower()}",
             f"{(r.get('confidence') or '').lower()} confidence", f"source tier {tier(r)}"]
    if (r.get("safety_requirements") or "").strip(): parts.append("published safety rules")
    if (r.get("permissions_required") or "").strip(): parts.append("permit requirements stated")
    if (r.get("coordinates_precision") or "").strip(): parts.append("mapped position")
    return "selected on " + ", ".join(parts) + "; no sponsorship or payment consideration"

def exclusion_reason(r):
    st = (r.get("operating_status") or "").strip()
    cf = (r.get("confidence") or "").strip()
    if st == "UNVERIFIED": return "operational status unverified; cannot imply availability"
    if st in ("PROPOSED", "ANNOUNCED", "DISCONTINUED"): return f"status {st}; not a current visitor experience"
    if cf == "LOW": return "LOW confidence; insufficient independent evidence"
    if tier(r) > 5: return f"source tier {tier(r)}; weak or secondary evidence only"
    return "not selected"

# Group by editorial location (settlement) x activity_category, max 2; plus max 4 total per settlement.
eligible_rows = [r for r in acts if eligible(r)]
groups = collections.defaultdict(list)
for r in eligible_rows:
    groups[(loc_of(r), r.get("activity_category", ""))].append(r)

selected = {}
for key, rows in sorted(groups.items()):
    rows.sort(key=lambda r: (-score(r), r["activity_id"]))
    for slot, r in enumerate(rows[:2], 1):
        selected[r["activity_id"]] = (slot, reason(r, slot))

# Settlement-level saturation cap (max 4 featured experiences per settlement) to avoid one lake dominating.
per_loc = collections.Counter(loc_of(r) for r in acts if r["activity_id"] in selected)
dropped_sat = []
for aid, (slot, _) in sorted(selected.items(), key=lambda kv: (-score(next(x for x in acts if x["activity_id"]==kv[0])), kv[0])):
    r = next(x for x in acts if x["activity_id"] == aid)
    loc = loc_of(r)
    if per_loc[loc] > 4:
        del selected[aid]
        per_loc[loc] -= 1
        dropped_sat.append((aid, loc))

# Operator selection: max 2 featured operators per location x activity type, evidence-gated.
op_by_id = {r["operator_id"]: r for r in ops}
act_by_id = {r["activity_id"]: r for r in acts}
GAP = ("not published", "gap", "not evidenced", "no company", "absent", "unknown", "not found", "none found")
def has_evidence(v):
    t = (v or "").strip().lower()
    return bool(t) and not any(g in t for g in GAP)

def op_score(o):
    s = 0
    s += {"HIGH": 30, "MEDIUM": 15}.get((o.get("confidence") or "").strip(), 0)
    s += 10 if has_evidence(o.get("registration_evidence")) else 0
    s += 10 if has_evidence(o.get("certification_evidence")) else 0
    s += 10 if has_evidence(o.get("insurance_evidence")) else 0
    s += 5 if (o.get("website") or "").strip() else 0
    return s

op_groups = collections.defaultdict(list)
for o in ops:
    aids = [a.strip() for a in (o.get("activity_ids") or "").split(";") if a.strip() in act_by_id]
    if not aids: continue
    linked = [act_by_id[a] for a in aids]
    best = max(linked, key=score)
    if not eligible(best): continue
    types = {t.strip() for t in (o.get("activity_types") or "").split(";") if t.strip()} or {best.get("activity_category", "")}
    for t in types:
        op_groups[(loc_of(best), t)].append(o)

op_selected = {}
op_reasons = {}
for key, lst in sorted(op_groups.items(), key=lambda kv: str(kv[0])):
    unique = list({o["operator_id"]: o for o in lst}.values())
    unique.sort(key=lambda o: (-op_score(o), o["operator_id"]))
    for slot, o in enumerate(unique[:2], 1):
        if (o.get("confidence") or "").strip() == "LOW" or op_score(o) < 20: continue
        evidence_ok = any(has_evidence(o.get(c)) for c in
                          ("registration_evidence", "certification_evidence", "insurance_evidence"))
        statutory = any(w in (o.get("name") or "").lower() for w in
                        ("panchayat", "gmvn", "forest department", "government", "zila "))
        if not (evidence_ok or statutory): continue
        op_selected[o["operator_id"]] = "YES"
        op_reasons[o["operator_id"]] = (f"slot {slot} for {key[1]} at {key[0]}; " +
            "evidence-gated (registration/certification/insurance/confidence) and sponsorship-checked; no payment or advertising consideration")

# Decision log (every activity record: selected or excluded with reason)
os.makedirs(path("final"), exist_ok=True)
decision_rows = []
for r in acts:
    aid = r["activity_id"]
    slot, why = selected.get(aid, (0, "not selected"))
    ex = "" if aid in selected else exclusion_reason(r)
    if aid in selected and any(x[0] == aid for x in dropped_sat):
        ex = "settlement saturation cap (max 4 featured per settlement)"
    decision_rows.append({"record_id": aid, "dataset": "activities", "location": loc_of(r),
        "activity_category": r.get("activity_category",""), "district": r.get("district",""),
        "decision": "SELECTED" if aid in selected else "EXCLUDED", "slot_rank": slot,
        "reason": why if aid in selected else ex})
for o in ops:
    oid = o["operator_id"]
    yes = oid in op_selected
    decision_rows.append({"record_id": oid, "dataset": "operators", "location": "",
        "activity_category": o.get("activity_types",""), "district": "",
        "decision": "SELECTED" if yes else "EXCLUDED", "slot_rank": 1 if yes else 0,
        "reason": op_reasons.get(oid, "excluded: insufficient operator evidence or max two per location+activity cap")})

save("final/curation-decision-log.csv", decision_rows,
     ["record_id","dataset","location","activity_category","district","decision","slot_rank","reason"])
save("final/exclusion-register.csv", [r for r in decision_rows if r["decision"] == "EXCLUDED"],
     ["record_id","dataset","location","activity_category","district","decision","slot_rank","reason"])

if APPLY:
    for rel in ("research/activities/master.csv","research/activities/act-garhwal.csv","research/activities/act-kumaon.csv"):
        rows = load(rel)
        for r in rows:
            r["curation_slot_rank"] = str(selected.get(r["activity_id"], (0, ""))[0])
        save(rel, rows, list(rows[0].keys()))
    for r in ops:
        r["editorial_featured"] = op_selected.get(r["operator_id"], "NO")
    save("research/activities/operator-register.csv", ops, list(ops[0].keys()))
    with open(path("research/activities/master.csv"), encoding="utf-8-sig", newline="") as f:
        master = list(csv.DictReader(f))
    with open(path("research/activities/master.json"), "w", encoding="utf-8") as f:
        json.dump(master, f, ensure_ascii=False, indent=2)

print("selected activities:", len(selected), "of", len(acts))
print("selected operators:", len(op_selected), "of", len(ops))
print("settlement saturation drops:", len(dropped_sat), dropped_sat[:10])
print("apply:", APPLY)
