import json, os, sys, io, math
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

QA = r'C:\kumaon\research\qa'
CANON = ['Dehradun', 'Haridwar', 'Tehri Garhwal', 'Uttarkashi', 'Chamoli',
         'Pauri Garhwal', 'Rudraprayag', 'Nainital', 'Almora', 'Pithoragarh',
         'Bageshwar', 'Champawat', 'Udham Singh Nagar']
ALIAS = {'Pithoragarh district': 'Pithoragarh'}

lvl = json.load(open(os.path.join(QA, '_lvl56.json'), encoding='utf-8'))
raw4 = json.load(open(os.path.join(QA, '_overpass_raw.json'), encoding='utf-8'))

# --- state outline (admin_level=4, name=Uttarakhand) from the first fetch ---
state = None
for el in raw4['elements']:
    if el.get('type') != 'relation':
        continue
    t = el.get('tags', {})
    if t.get('admin_level') == '4' and t.get('name') == 'Uttarakhand':
        rings = []
        for mem in el.get('members', []):
            g = mem.get('geometry')
            if g:
                pts = [[p['lon'], p['lat']] for p in g if p and 'lon' in p]
                if len(pts) >= 4:
                    rings.append(pts)
        if rings:
            state = {'name': 'Uttarakhand', 'osm_id': el['id'], 'rings': rings}
        break
if not state:
    sys.exit('state outline not found')

# --- districts from admin_level=5, aliased to canonical names ---
found = {}
for r in lvl:
    if str(r.get('lvl')) != '5':
        continue
    name = ALIAS.get(r['name'], r['name'])
    if name in CANON and name not in found:
        found[name] = {'name': name, 'osm_id': r['id'], 'rings': r['rings'],
                       'osm_name': r['name']}

missing = [c for c in CANON if c not in found]
if missing:
    sys.exit('missing districts: %s' % missing)

# --- Douglas-Peucker simplification (projected to viewBox units) ---
# The map is equirectangular over bbox 77.5-81.5E / 27.0-31.5N into 470x580
# with PAD=26. Simplify in that projected space so tolerance is in pixels.
X0, X1, Y0, Y1 = 77.5, 81.5, 27.0, 31.5
W, H, PAD = 470.0, 580.0, 26.0
def px(lon): return PAD + (lon - X0) / (X1 - X0) * (W - 2 * PAD)
def py(lat): return PAD + (Y1 - lat) / (Y1 - Y0) * (H - 2 * PAD)

def perp(p, a, b):
    (x, y), (x1, y1), (x2, y2) = p, a, b
    dx, dy = x2 - x1, y2 - y1
    if dx == 0 and dy == 0:
        return math.hypot(x - x1, y - y1)
    t = max(0, min(1, ((x - x1) * dx + (y - y1) * dy) / (dx * dx + dy * dy)))
    return math.hypot(x - (x1 + t * dx), y - (y1 + t * dy))

def dp(pts, eps):
    if len(pts) < 3:
        return pts
    dmax, idx = 0, 0
    for i in range(1, len(pts) - 1):
        d = perp(pts[i], pts[0], pts[-1])
        if d > dmax:
            dmax, idx = d, i
    if dmax > eps:
        left = dp(pts[:idx + 1], eps)
        right = dp(pts[idx:], eps)
        return left[:-1] + right
    return [pts[0], pts[-1]]

def simplify_ring(ring, eps):
    """ring: [[lon,lat],...] -> [[x,y],...] in viewBox units, simplified.

    Must never fall back to full resolution: a coarse tolerance can collapse a
    ring below 4 points, and returning the raw ring there made looser settings
    produce LARGER output. Instead relax the tolerance until a valid ring remains.
    """
    proj = [[px(lo), py(la)] for lo, la in ring]
    if len(proj) < 4:
        return proj
    e = eps
    for _ in range(10):
        s = dp(proj, e)
        out = []
        for p in s:
            if not out or abs(p[0] - out[-1][0]) > 0.15 or abs(p[1] - out[-1][1]) > 0.15:
                out.append([round(p[0], 2), round(p[1], 2)])
        if len(out) >= 4:
            return out
        e *= 0.4          # too aggressive: relax and retry
    return proj           # genuinely degenerate ring - keep original

EPS = 1.0    # district tolerance in viewBox pixels
STATE_EPS = 1.6  # the state outline is long and smooth; it does not need sub-pixel detail

def rings_path(rings, eps):
    parts = []
    for r in rings:
        s = simplify_ring(r, eps)
        if len(s) < 4:
            continue
        parts.append('M' + ' L'.join('%g,%g' % (x, y) for x, y in s) + ' Z')
    return ' '.join(parts)

out = {
    'attribution': 'OpenStreetMap contributors (ODbL)',
    'source': 'Overpass API admin_level=4 (state) and admin_level=5 (districts)',
    'fetched': '2026-12-28',
    'bbox': {'lat0': Y0, 'lat1': Y1, 'lon0': X0, 'lon1': X1},
    'viewBox': {'w': int(W), 'h': int(H), 'pad': int(PAD)},
    'state': {'name': 'Uttarakhand', 'osm_id': state['osm_id'],
              'path': rings_path(state['rings'], STATE_EPS)},
    'districts': [],
}

print('district geometry (after simplification):')
for c in CANON:
    d = found[c]
    p = rings_path(d['rings'], EPS)
    out['districts'].append({'name': c, 'osm_name': d['osm_name'],
                             'osm_id': d['osm_id'], 'path': p})
    print('   %-20s osm=%-24s path=%5d chars' % (c, d['osm_name'], len(p)))

print('\nstate path: %d chars' % len(out['state']['path']))
path = os.path.join(QA, 'boundaries.json')
json.dump(out, open(path, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('wrote', path, os.path.getsize(path), 'bytes')
