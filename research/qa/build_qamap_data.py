import csv, os, sys, io, json, collections
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

R = r'C:\kumaon\research'

def load(rel):
    with open(os.path.join(R, rel), encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))

def num(v):
    v = (v or '').strip()
    if not v:
        return None
    try:
        f = float(v)
    except ValueError:
        return None
    return f

# --- district centroids (from geo/districts.csv) ---
dist = {}
for d in load('geo/districts.csv'):
    dist[d['district'].strip()] = {
        'code': d['district_code'].strip(),
        'lat': num(d['hq_lat']), 'lon': num(d['hq_lon']),
        'status': d.get('hq_coords_status', '').strip(),
        'division': d.get('division', '').strip(),
    }

features = []
stats = collections.defaultdict(lambda: {'n': 0, 'exact': 0, 'approx': 0, 'unplaceable': 0})

def add(dataset, key, name, lat, lon, district, extra, layer):
    st = stats[dataset]
    st['n'] += 1
    rec = {'ds': dataset, 'id': key, 'name': name, 'district': district, 'layer': layer}
    rec.update(extra)
    if lat is not None and lon is not None:
        rec['lat'], rec['lon'], rec['approx'] = lat, lon, False
        st['exact'] += 1
        features.append(rec)
        return
    # no exact coords -> district centroid, clearly marked approximate
    d = dist.get((district or '').strip())
    if d and d['lat'] is not None and d['lon'] is not None:
        rec['lat'], rec['lon'], rec['approx'] = d['lat'], d['lon'], True
        rec['approx_note'] = 'No source coordinate. Plotted at %s district centroid (HQ %s) for gap inspection only - NOT a real location.' % (district, d['status'] or 'unverified')
        st['approx'] += 1
        features.append(rec)
    else:
        st['unplaceable'] += 1

# --- activities ---
for r in load('activities/master.csv'):
    name = r.get('activity_name') or ''
    add('activities', r.get('activity_id',''), name,
        num(r.get('latitude')), num(r.get('longitude')), r.get('district'),
        {'label': name, 'sub': r.get('activity_category',''), 'status': r.get('operating_status',''),
         'conf': r.get('confidence',''), 'prec': r.get('coordinates_precision',''),
         'loc': r.get('location_name',''), 'op': r.get('operator_ids',''),
         'curation': r.get('curation_slot_rank','')}, 'activities')

# --- protected areas (columns are lat/lon, not latitude/longitude) ---
for r in load('wildlife/protected-areas.csv'):
    add('protected', r.get('pa_id',''), r.get('official_name',''),
        num(r.get('lat')), num(r.get('lon')), r.get('district'),
        {'label': r.get('official_name',''), 'sub': r.get('legal_category',''),
         'status': r.get('status',''), 'conf': r.get('confidence',''),
         'prec': r.get('coordinates_precision',''), 'geom': r.get('geometry_type',''),
         'auth': r.get('management_authority',''), 'area': r.get('area_km2','')}, 'protected')

# --- facilities ---
for r in load('wildlife/zoos-and-facilities.csv'):
    add('facilities', r.get('facility_id',''), r.get('official_name',''),
        num(r.get('lat')), num(r.get('lon')), r.get('district'),
        {'label': r.get('official_name',''), 'sub': r.get('facility_type',''),
         'status': r.get('recognised_under',''), 'conf': r.get('confidence',''),
         'prec': '', 'auth': r.get('managing_authority','')}, 'facilities')

# --- events ---
for r in load('events/master.csv'):
    add('events', r.get('event_id',''), r.get('event_name',''),
        num(r.get('latitude')), num(r.get('longitude')), r.get('district'),
        {'label': r.get('event_name',''), 'sub': r.get('event_category',''),
         'status': r.get('event_status',''), 'conf': r.get('confidence',''),
         'prec': '', 'venue': r.get('venue',''), 'settle': r.get('settlement','')}, 'events')

# --- accommodation (homestays / hotels / hostels ...) ---
# Grouped for the map: homestay / hotel / hostel are shown as distinct shapes in
# one shared teal so accommodation reads as a single group apart from the other
# layers; the remaining types (guest_house, chalet, apartment, motel) collapse
# into 'other' rather than being hidden.
ACC_GRP = {'homestay': 'homestay', 'hotel': 'hotel', 'hostel': 'hostel'}
for r in load('accommodation/accommodation.csv'):
    nm = (r.get('name') or '').strip() or '(unnamed OSM element)'
    _t = (r.get('accommodation_type') or '').strip()
    add('accommodation', r.get('accommodation_id', ''), nm,
        num(r.get('lat')), num(r.get('lon')), r.get('district'),
        {'label': nm, 'sub': _t,
         'status': r.get('registration_status', '') or 'not verified',
         'conf': r.get('confidence', ''), 'prec': r.get('coordinates_precision', ''),
         'auth': r.get('registration_evidence', ''),
         'type': _t,
         'grp': ACC_GRP.get(_t, 'other'),
         # structured detail so the popup can render a real listing card
         'phone': (r.get('phone') or '').strip(),
         'price': (r.get('price_inr') or '').strip(),
         'rating': (r.get('rating') or '').strip(),
         'rc': (r.get('rating_count') or '').strip(),
         'am': (r.get('amenities') or '').strip(),
         'addr': (r.get('address') or '').strip(),
         'pin': (r.get('pincode') or '').strip(),
         'settle': (r.get('settlement') or '').strip()}, 'accommodation')

# --- per-district QA tally ---
tally = collections.defaultdict(lambda: collections.defaultdict(lambda: [0, 0]))
for f in features:
    d = f.get('district') or '(no district)'
    tally[d][f['ds']][1 if f.get('approx') else 0] += 1
for ds, st in stats.items():
    for d in dist:
        tally[d]  # ensure all districts present

payload = {
    'features': features,
    'stats': {k: dict(v) for k, v in stats.items()},
    'tally': {d: {k: v for k, v in row.items()} for d, row in tally.items()},
    'districts': {k: {'code': v['code'], 'lat': v['lat'], 'lon': v['lon'], 'division': v['division']} for k, v in dist.items()},
}

total = sum(s['n'] for s in stats.values())
tex = sum(s['exact'] for s in stats.values())
tap = sum(s['approx'] for s in stats.values())
tun = sum(s['unplaceable'] for s in stats.values())
print('records=%d exact=%d approx=%d unplaceable=%d' % (total, tex, tap, tun))
for k, v in stats.items():
    print('  %-12s n=%-4d exact=%-4d approx=%-3d unplaceable=%d' % (k, v['n'], v['exact'], v['approx'], v['unplaceable']))

js = json.dumps(payload, ensure_ascii=False, separators=(',', ':'))
open(os.path.join(R, '..', 'qa-map-data.json'), 'w', encoding='utf-8').write(
    json.dumps(payload, ensure_ascii=False, indent=1))
print('wrote qa-map-data.json, %d bytes' % len(js))
