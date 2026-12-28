"""Build the visual pass HTML from qa/visual-data.json (read-only)."""
import json, os, io

HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HERE, "visual-data.json"), encoding="utf-8") as f:
    D = json.load(f)

LAT0, LAT1, LON0, LON1 = 27.0, 31.5, 77.5, 81.5
W, H = 470, 580
PAD = 26
k = 0.87  # cos(mean latitude) for equirectangular correction

def x(lon): return PAD + (lon - LON0) / (LON1 - LON0) * (W - 2 * PAD)
def y(lat): return PAD + (LAT1 - lat) / (LAT1 - LAT0) * (H - 2 * PAD)

order = ["activities", "events", "protected_areas", "facilities"]
colors = {"activities": "var(--chart-1)", "events": "var(--chart-2)",
          "protected_areas": "var(--chart-3)", "facilities": "var(--chart-4)"}
labels = {"activities": "Activities", "events": "Events",
          "protected_areas": "Protected areas", "facilities": "Facilities"}

hq = [(d["hq_settlement"], float(d["hq_lat"]), float(d["hq_lon"]), d["district_code"]) for d in D["districts"]]

pts = []
for i, key in enumerate(order):
    for p in D["datasets"][key]["points"]:
        pts.append([p["id"], p["lat"], p["lon"], i, p["district"], p["name"]])

blanks = {}
for key in order:
    blanks[key] = [[b["id"], b["name"], b["district"], b["category"]] for b in D["datasets"][key]["blank"]]

svg = []
svg.append(f'<rect x="{x(LON0):.1f}" y="{y(LAT1):.1f}" width="{x(LON1)-x(LON0):.1f}" height="{y(LAT0)-y(LAT1):.1f}" fill="none" stroke="var(--border)" stroke-width="1.5" stroke-dasharray="4 4"/>')
# graticule
for lon in range(78, 82):
    svg.append(f'<line x1="{x(lon):.1f}" y1="{y(LAT1):.1f}" x2="{x(lon):.1f}" y2="{y(LAT0):.1f}" stroke="var(--border)" stroke-width="0.5" opacity="0.6"/>')
    svg.append(f'<text x="{x(lon):.1f}" y="{y(LAT0)+13:.1f}" font-size="8" fill="var(--muted-foreground)" text-anchor="middle">{lon}E</text>')
for lat in range(28, 32):
    svg.append(f'<line x1="{x(LON0):.1f}" y1="{y(lat):.1f}" x2="{x(LON1):.1f}" y2="{y(lat):.1f}" stroke="var(--border)" stroke-width="0.5" opacity="0.6"/>')
    svg.append(f'<text x="{x(LON0)-3:.1f}" y="{y(lat)+3:.1f}" font-size="8" fill="var(--muted-foreground)" text-anchor="end">{lat}N</text>')

for name, lat, lon, code in hq:
    svg.append(f'<g><circle cx="{x(lon):.1f}" cy="{y(lat):.1f}" r="2.4" fill="none" stroke="var(--muted-foreground)" stroke-width="1"/>'
               f'<title>{code} HQ: {name}</title></g>')

pts_js = json.dumps([[p[0], round(p[1], 5), round(p[2], 5), p[3], p[4], p[5]] for p in pts],
                    ensure_ascii=False, separators=(",", ":"))
hq_js = json.dumps([[n, round(la, 5), round(lo, 5), c] for n, la, lo, c in hq],
                   ensure_ascii=False, separators=(",", ":"))
colors_js = json.dumps([colors[k2] for k2 in order])
PX0, PY0, PX1, PY1 = x(LON0), y(LAT1), x(LON1), y(LAT0)

stats = []
for key in order:
    v = D["datasets"][key]
    pct = round(100 * v["with_coords"] / v["total"]) if v["total"] else 0
    stats.append(f'<div class="oc-box" style="padding:8px 10px"><div class="oc-muted" style="font-size:.72rem">{labels[key]}</div>'
                 f'<div style="font-size:1.1rem"><span class="oc-num">{v["with_coords"]}</span>'
                 f'<span class="oc-muted"> / {v["total"]}</span> <span class="oc-muted" style="font-size:.78rem">({pct}%)</span></div></div>')

blank_html = []
for key in order:
    items = blanks[key]
    if not items:
        continue
    li = "".join(f'<li><code>{i}</code> <span class="oc-muted">{n} · {d}</span></li>' for i, n, d, c in items)
    blank_html.append(f'<div class="oc-box" style="padding:8px 10px"><div style="font-size:.8rem">{labels[key]} '
                      f'<span class="oc-badge" data-tone="warning">{len(items)} blank</span></div>'
                      f'<ul class="oc-muted" style="margin:6px 0 0;padding-left:1.1em;font-size:.72rem;columns:2">{li}</ul></div>')

legend = "".join(
    f'<span style="display:inline-flex;align-items:center;gap:5px;font-size:.75rem">'
    f'<span class="oc-dot" style="background:{colors[k2]}"></span>{labels[k2]}</span>' for k2 in order)

html = f"""<!doctype html><html><head><meta charset="utf-8"><style>
body{{font-family:var(--font-sans)}}
.wrap{{display:flex;gap:14px;flex-wrap:wrap;align-items:flex-start}}
.map{{flex:0 0 auto}}
ul{{list-style:none}}
li{{margin:1px 0}}
</style></head><body>
<div style="display:flex;gap:6px;flex-wrap:wrap;margin-bottom:10px">{''.join(stats)}</div>
<div class="wrap">
<div class="map">
<svg id="map" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Uttarakhand atlas coordinate plot">
{''.join(svg)}
</svg>
<script>
const P={pts_js}, HQ={hq_js}, COL={colors_js};
const X0={LON0},X1={LON1},Y0={LAT0},Y1={LAT1},X={PX0},Y={PY0},XW={PX1-PX0},YH={PY1-PY0};
const px=l=>X+(l-X0)/(X1-X0)*XW, py=t=>Y+(Y1-t)/(Y1-Y0)*YH;
const s=document.getElementById('map');
const frag=document.createDocumentFragment();
HQ.forEach(h=>{{const c=document.createElementNS('http://www.w3.org/2000/svg','circle');
 c.setAttribute('cx',px(h[2]));c.setAttribute('cy',py(h[1]));c.setAttribute('r',2.4);
 c.setAttribute('fill','none');c.setAttribute('stroke','var(--muted-foreground)');c.setAttribute('stroke-width',1);
 const t=document.createElementNS('http://www.w3.org/2000/svg','title');t.textContent=h[3]+' HQ: '+h[0];c.appendChild(t);frag.appendChild(c);}});
P.forEach(p=>{{const c=document.createElementNS('http://www.w3.org/2000/svg','circle');
 c.setAttribute('cx',px(p[2]).toFixed(1));c.setAttribute('cy',py(p[1]).toFixed(1));c.setAttribute('r',4);
 c.setAttribute('fill',COL[p[3]]);c.setAttribute('fill-opacity',0.75);
 c.setAttribute('stroke','var(--background)');c.setAttribute('stroke-width',0.6);
 const t=document.createElementNS('http://www.w3.org/2000/svg','title');t.textContent=p[0]+' | '+p[5]+' | '+p[4];c.appendChild(t);frag.appendChild(c);}});
s.appendChild(frag);
</script>
<div style="display:flex;gap:14px;flex-wrap:wrap;margin-top:4px">{legend}
<span style="display:inline-flex;align-items:center;gap:5px;font-size:.75rem"><span style="width:9px;height:9px;border:1px solid var(--muted-foreground);border-radius:50%;display:inline-block"></span>district HQ</span>
<span class="oc-muted" style="font-size:.75rem">dashed = required bbox 27.0–31.5N / 77.5–81.5E</span></div>
</div>
<div style="flex:1 1 250px;min-width:240px;max-height:600px;overflow:auto;display:flex;flex-direction:column;gap:8px">
{''.join(blank_html)}
</div>
</div>
</body></html>"""

out = os.path.join(os.environ.get("TEMP", "."), "opencode", "visual-pass.html")
os.makedirs(os.path.dirname(out), exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    f.write(html)
print(out, len(html))
