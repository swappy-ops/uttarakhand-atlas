import json, os, sys, io, urllib.request, urllib.parse, time
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

MIRRORS = [
    'https://overpass.kumi.systems/api/interpreter',
    'https://overpass-api.de/api/interpreter',
    'https://overpass.private.coffee/api/interpreter',
    'https://maps.mail.ru/osm/tools/overpass/api/interpreter',
]

# bbox query, not area(): area() forces a costly area lookup that 504s on every mirror.
QUERY = """
[out:json][timeout:90];
(
  relation(27.0,77.5,31.5,81.5)["admin_level"="4"]["boundary"="administrative"];
  relation(27.0,77.5,31.5,81.5)["admin_level"="6"]["boundary"="administrative"];
);
out geom;
"""

def fetch(url, data):
    req = urllib.request.Request(url, data=data.encode('utf-8'),
                                 headers={'User-Agent': 'Mozilla/5.0',
                                          'Content-Type': 'application/x-www-form-urlencoded',
                                          'Accept': '*/*'})
    return urllib.request.urlopen(req, timeout=120).read()

# Mirrors rate-limit aggressively: a run of quick failures was transient 504s,
# not bad queries (kumi returned valid JSON on retry). Space the attempts out.
raw = None
used = None
for attempt in range(4):
    for m in MIRRORS:
        t = time.time()
        try:
            b = fetch(m, 'data=' + urllib.parse.quote(QUERY))
            json.loads(b.decode('utf-8'))          # must be valid JSON, not an XML error page
            raw, used = b, m
            print('OK  %s  %dB  %.1fs (attempt %d)' % (m, len(b), time.time() - t, attempt + 1))
            break
        except Exception as e:
            print('FAIL %s  %.1fs %s: %s' % (m, time.time() - t, type(e).__name__, str(e)[:60]))
            time.sleep(3 + attempt * 4)
    if raw:
        break

if not raw:
    sys.exit('no mirror reachable after retries')

d = json.loads(raw.decode('utf-8'))
els = d.get('elements', [])
print('elements:', len(els))
# keep the raw response so name mismatches can be diagnosed without re-fetching
open(r'C:\kumaon\research\qa\_overpass_raw.json', 'w', encoding='utf-8').write(raw.decode('utf-8'))
print('saved raw -> research/qa/_overpass_raw.json')

def rings_of(el):
    """Return list of rings (each a list of [lon,lat]) for a relation with geom."""
    out = []
    for mem in el.get('members', []):
        g = mem.get('geometry')
        if not g:
            continue
        pts = [[p['lon'], p['lat']] for p in g if p and 'lon' in p]
        if len(pts) >= 4:
            out.append(pts)
    return out

state, districts = [], []
# canonical 13 districts from research/geo/districts.csv - bbox query returns
# every admin_level=6 relation in frame (HP, UP, Nepal), so filter to ours.
WANT = {'Dehradun', 'Haridwar', 'Tehri Garhwal', 'Uttarkashi', 'Chamoli',
        'Pauri Garhwal', 'Rudraprayag', 'Nainital', 'Almora', 'Pithoragarh',
        'Bageshwar', 'Champawat', 'Udham Singh Nagar'}
seen = set()
for el in els:
    if el.get('type') != 'relation':
        continue
    tags = el.get('tags', {})
    lvl = tags.get('admin_level')
    name = tags.get('name', '')
    rings = rings_of(el)
    if not rings:
        continue
    rec = {'name': name, 'rings': rings, 'osm_id': el.get('id'),
           'level': lvl, 'code': tags.get('ref', '')}
    if lvl == '4' and name == 'Uttarakhand':
        state.append(rec)
    elif lvl == '6':
        # keep everything at first; prune to the canonical 13 after name reconciliation
        districts.append(rec)

missing = WANT - {x['name'] for x in districts}
print('state relations:', len(state), [s['name'] for s in state])
print('admin_level=6 relations in frame:', len(districts))
print('exact-name matches:', len(WANT & {x['name'] for x in districts}), '/ 13')
print('MISSING (exact):', sorted(missing))

# Uttarakhand has 13 districts; also accept known sub-district oddities
out = {'state': state, 'districts': districts,
       'source': used, 'fetched': time.strftime('%Y-%m-%d'), 'osm_attribution': 'OpenStreetMap contributors (ODbL)'}
path = r'C:\kumaon\research\qa\boundaries.json'
json.dump(out, open(path, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('\nwrote', path, os.path.getsize(path), 'bytes')
