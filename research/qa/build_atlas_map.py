"""Generate a fully self-contained interactive atlas map HTML from qa/visual-data.json.
No external scripts, stylesheets or tiles: works offline and in sandboxed browsers."""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
with open(os.path.join(HERE, "visual-data.json"), encoding="utf-8") as f:
    D = json.load(f)

order = ["activities", "events", "protected_areas", "facilities"]
labels = {"activities": "Activities", "events": "Events",
          "protected_areas": "Protected areas", "facilities": "Facilities"}
colors = {"activities": "#2563eb", "events": "#d97706",
          "protected_areas": "#059669", "facilities": "#9333ea"}

P = [[p["id"], p["name"], p["district"], p["category"], p["lat"], p["lon"], di]
     for di, key in enumerate(order) for p in D["datasets"][key]["points"]]
BLANK = {k: [[b["id"], b["name"], b["district"], b["category"]] for b in D["datasets"][k]["blank"]]
         for k in order}
HQ = [[d["hq_settlement"], float(d["hq_lat"]), float(d["hq_lon"]), d["district"], d["district_code"]]
      for d in D["districts"]]

# Accommodation is not in visual-data.json (that pipeline predates it), so read it
# straight from the dataset and append it as a fifth layer.
order.append("accommodation")
labels["accommodation"] = "Accommodation"
colors["accommodation"] = "#0C7C90"
_ACC = os.path.join(ROOT, "research", "accommodation", "accommodation.csv")
if os.path.exists(_ACC):
    import csv as _csv
    with open(_ACC, encoding="utf-8", newline="") as f:
        _acc_rows = list(_csv.DictReader(f))
    _di = order.index("accommodation")
    BLANK["accommodation"] = []
    DET = {}
    # shape group: homestay / hotel / hostel are drawn distinctly, the rest
    # collapse to 'other' rather than being hidden
    ACC_GRP = {"homestay": "homestay", "hotel": "hotel", "hostel": "hostel"}
    for r in _acc_rows:
        _nm = (r.get("name") or "").strip() or "(unnamed OSM element)"
        _lat, _lon = (r.get("lat") or "").strip(), (r.get("lon") or "").strip()
        _d = r.get("district", "") or ""
        _t = r.get("accommodation_type", "") or ""
        # listing detail, keyed by id so the P tuple shape stays unchanged
        DET[r["accommodation_id"]] = {
            "type": _t,
            "grp": ACC_GRP.get(_t, "other"),
            "phone": (r.get("phone") or "").strip(),
            "price": (r.get("price_inr") or "").strip(),
            "rating": (r.get("rating") or "").strip(),
            "rc": (r.get("rating_count") or "").strip(),
            "am": (r.get("amenities") or "").strip(),
            "addr": (r.get("address") or "").strip(),
            "pin": (r.get("pincode") or "").strip(),
            "settle": (r.get("settlement") or "").strip(),
            "status": (r.get("registration_status") or "").strip(),
            "conf": (r.get("confidence") or "").strip(),
            "prec": (r.get("coordinates_precision") or "").strip(),
        }
        if _lat and _lon:
            P.append([r["accommodation_id"], _nm, _d, _t, float(_lat), float(_lon), _di])
        else:
            # no coordinate anywhere: listed as a deliberate blank, never faked
            BLANK["accommodation"].append([r["accommodation_id"], _nm, _d, _t])

payload = json.dumps({"P": P, "BLANK": BLANK, "HQ": HQ, "D": DET,
                      "labels": labels, "colors": colors, "order": order,
                      "bbox": D["bbox"]}, ensure_ascii=False, separators=(",", ":"))

# Real geography so the sheet reads as Uttarakhand rather than dots on a blank
# field: state outline + the 13 district boundaries, pre-simplified to viewBox
# pixels by buildbounds.py (offline, OSM/ODbL, no tiles - keeps the file self-contained).
with open(os.path.join(HERE, "boundaries.json"), encoding="utf-8") as f:
    GEO = json.load(f)
geo = json.dumps({"state": GEO["state"],
                  "districts": GEO["districts"],
                  "attribution": GEO["attribution"]},
                 ensure_ascii=False, separators=(",", ":"))
payload = payload[:-1] + ',"GEO":' + geo + '}'

html = r"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Uttarakhand Atlas — Phase 1 Visual QA Map</title>
<style>
*{box-sizing:border-box}
body{margin:0;font:14px/1.45 system-ui,-apple-system,Segoe UI,Roboto,sans-serif;color:#1f2937;background:#f8fafc}
header{padding:11px 18px;background:#0f172a;color:#f8fafc;display:flex;gap:14px;align-items:baseline;flex-wrap:wrap}
header h1{margin:0;font-size:17px;font-weight:650}
header .sub{font-size:12px;color:#94a3b8}
.pill{display:inline-block;padding:1px 7px;border-radius:99px;background:#1e293b;color:#e2e8f0;font-size:11px}
#layout{display:flex;height:calc(100vh - 48px);min-height:520px}
#side{width:330px;flex:0 0 330px;overflow:auto;padding:14px;background:#fff;border-right:1px solid #e2e8f0}
#stage{flex:1 1 auto;min-width:0;position:relative;overflow:hidden;background:#f1f5f9}
svg{display:block;width:100%;height:100%;touch-action:none;cursor:grab}
svg.dragging{cursor:grabbing}
#tip{position:absolute;pointer-events:none;display:none;z-index:5;max-width:270px;padding:7px 9px;
 background:#0f172a;color:#f8fafc;border-radius:6px;font-size:12px;line-height:1.35;box-shadow:0 4px 14px #0003}
#zoom{position:absolute;top:12px;right:12px;display:flex;flex-direction:column;gap:4px;z-index:4}
#zoom button{width:32px;height:32px;border:1px solid #cbd5e1;background:#fff;border-radius:6px;
 font-size:17px;cursor:pointer;color:#0f172a}
#zoom button:hover{background:#e2e8f0}
#detail{position:absolute;left:12px;bottom:12px;max-width:340px;background:#fff;border:1px solid #cbd5e1;
 border-radius:8px;padding:10px 12px;font-size:12.5px;box-shadow:0 2px 10px #0001;display:none;z-index:4}
#detail h3{margin:0 0 5px;font-size:15px;color:#0f172a;font-weight:600}
#detail button{float:right;border:none;background:none;cursor:pointer;color:#64748b;font-size:15px}
#detail .pid{font:11px ui-monospace,Consolas,monospace;color:#94a3b8;margin-bottom:6px}
#detail .badge{display:inline-block;padding:2px 7px;border:1px solid #cbd5e1;background:#f1f5f9;
 font-size:11px;font-weight:600;color:#475569;border-radius:3px;margin-bottom:2px}
#detail .kv{display:flex;align-items:baseline;gap:12px;margin-top:8px;flex-wrap:wrap}
#detail .price{font-size:21px;font-weight:650;color:#0f172a;font-variant-numeric:tabular-nums}
#detail .price i{font-size:11.5px;font-weight:400;color:#94a3b8;font-style:normal;margin-left:3px}
#detail .rate{font-size:13px;font-weight:600;color:#0f172a}
#detail .rate em{font-style:normal;font-weight:400;color:#94a3b8;font-size:11.5px}
#detail .rate.none{font-weight:400;color:#94a3b8;font-size:12px}
#detail .call{display:inline-block;margin-top:9px;padding:7px 11px;background:#0f172a;color:#f8fafc;
 text-decoration:none;font-size:13px;font-weight:600;border-radius:3px}
#detail .call:hover{background:#000}
#detail .addr{margin-top:8px;font-size:12.5px;line-height:1.45;color:#475569}
#detail .addr.sub{margin-top:2px;color:#94a3b8;font-size:12px}
#detail .chips{display:flex;flex-wrap:wrap;gap:4px;margin-top:9px}
#detail .chips span{font-size:11px;padding:2px 7px;background:#f1f5f9;border:1px solid #e2e8f0;
 color:#475569;border-radius:3px}
#detail .meta{margin-top:10px;font-size:12.5px;line-height:1.5;color:#64748b}
.sec{margin-bottom:15px}
.sec h2{font-size:11px;text-transform:uppercase;letter-spacing:.07em;color:#64748b;margin:0 0 7px}
.stat{display:flex;justify-content:space-between;align-items:center;padding:5px 8px;border-radius:6px;background:#f1f5f9;margin-bottom:4px;font-size:13px}
.stat .n{font-variant-numeric:tabular-nums;font-weight:650}
.stat label{display:flex;align-items:center;cursor:pointer;font-size:13px}
.dot{display:inline-block;width:10px;height:10px;border-radius:50%;margin-right:7px}
/* accommodation sub-group swatches: shape carries the type, colour does not */
.sw-homestay,.sw-hotel,.sw-hostel,.sw-other{display:inline-block;width:11px;height:11px;
 margin-right:7px;vertical-align:-1px;background:#0C7C90}
.sw-homestay,.sw-other{border-radius:50%}
.sw-hostel{width:0;height:0;background:transparent;border-left:6px solid transparent;
 border-right:6px solid transparent;border-bottom:11px solid #0C7C90;vertical-align:-2px}
.sw-other{background:#8FA6AC}
input[type=text],select{width:100%;padding:6px 8px;border:1px solid #cbd5e1;border-radius:6px;font:inherit;font-size:13px;background:#fff}
label{font-size:12px;color:#475569;display:block;margin:6px 0 3px}
details{background:#f8fafc;border:1px solid #e2e8f0;border-radius:6px;padding:6px 9px;margin-bottom:5px}
summary{cursor:pointer;font-size:12.5px;font-weight:600}
ul{list-style:none;margin:5px 0 0;padding:0;font-size:11.5px;max-height:190px;overflow:auto}
li{padding:2px 0;border-bottom:1px solid #eef2f6;color:#475569}
li code{font:11px ui-monospace,Consolas,monospace;color:#0f172a;margin-right:4px}
.note{font-size:11.5px;color:#64748b}
.tag{display:inline-block;padding:1px 6px;border-radius:99px;background:#fef3c7;color:#92400e;font-size:11px;font-weight:600}
@media(max-width:760px){#layout{display:block;height:auto}#side{width:100%;flex:none;border-right:none;border-bottom:1px solid #e2e8f0;max-height:42vh}#stage{height:65vh;min-height:400px}}
</style></head><body>
<header><h1>Uttarakhand Atlas — Visual QA Map</h1>
<span class="sub">Phase 1 finalisation · WGS84 · bbox 27.0–31.5N / 77.5–81.5E <span class="pill" id="stamp"></span></span></header>
<div id="layout">
<aside id="side">
<div class="sec"><h2>Layers / coordinate coverage</h2><div id="stats"></div>
<label style="display:flex;align-items:center;gap:7px;margin-top:7px"><input type="checkbox" id="showHQ" checked style="width:auto"> District HQ markers</label></div>
<div class="sec"><h2>Accommodation</h2><div id="accgrp"></div>
<p class="note">Shape identifies the type: <b>&#9679;</b> homestay <b>&#9632;</b> hotel <b>&#9650;</b> hostel. One shared colour keeps accommodation visually apart from the other layers.</p></div>
<div class="sec"><h2>Filter</h2>
<label for="q">Search ID, name, district or category</label><input id="q" type="text" placeholder="e.g. Corbett, EVT-NAI, Champawat">
<label for="district">District</label><select id="district"><option value="">All districts</option></select>
<div class="note" id="shown" style="margin-top:6px"></div></div>
<div class="sec"><h2>Unresolved blanks</h2><div id="blanks"></div>
<p class="note">Blanks are deliberate. Never fill by interpolation or district-HQ substitution.</p></div>
</aside>
<div id="stage">
<svg id="map" viewBox="0 0 470 580" role="img" aria-label="Interactive Uttarakhand coordinate map">
 <defs><pattern id="grid" width="1" height="1" patternUnits="userSpaceOnUse"></pattern></defs>
 <rect x="0" y="0" width="470" height="580" fill="#f1f5f9"/>
 <g id="viewport"><g id="base"></g><g id="hqlayer"></g><g id="pts"></g></g>
</svg>
<div id="zoom"><button id="zin" title="Zoom in">+</button><button id="zout" title="Zoom out">&minus;</button><button id="zreset" title="Reset view">&#8634;</button></div>
<div id="tip"></div>
<div id="detail"></div>
</div></div>
<script>
const DATA=__PAYLOAD__;
const X0=77.5,X1=81.5,Y0=27.0,Y1=31.5,W=470,H=580,PAD=26;
const px=l=>PAD+(l-X0)/(X1-X0)*(W-2*PAD), py=t=>PAD+(Y1-t)/(Y1-Y0)*(H-2*PAD);
const esc=s=>String(s==null?'':s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const NS='http://www.w3.org/2000/svg';
const el=(tag,attrs)=>{const e=document.createElementNS(NS,tag);for(const k in attrs)e.setAttribute(k,attrs[k]);return e};

document.getElementById('stamp').textContent=DATA.P.length+' mapped points';
// Base graticule + required bbox
const base=document.getElementById('base');
base.appendChild(el('rect',{x:px(X0),y:py(Y1),width:px(X1)-px(X0),height:py(Y0)-py(Y1),fill:'none',stroke:'#cbd5e1','stroke-width':.8,'stroke-dasharray':'3 3'}));
for(let lo=78;lo<=81;lo++){
 base.appendChild(el('line',{x1:px(lo),y1:py(Y1),x2:px(lo),y2:py(Y0),stroke:'#e2e8f0','stroke-width':.6}));
 const t=el('text',{x:px(lo),y:py(Y0)+13,'font-size':8,fill:'#94a3b8','text-anchor':'middle'});t.textContent=lo+'E';base.appendChild(t);
}
for(let la=28;la<=31;la++){
 base.appendChild(el('line',{x1:px(X0),y1:py(la),x2:px(X1),y2:py(la),stroke:'#e2e8f0','stroke-width':.6}));
 const t=el('text',{x:px(X0)-3,y:py(la)+3,'font-size':8,fill:'#94a3b8','text-anchor':'end'});t.textContent=la+'N';base.appendChild(t);
}
// Real Uttarakhand outline + district boundaries (OSM/ODbL, inline - no tiles)
if(DATA.GEO){
 const st=el('path',{d:DATA.GEO.state.path,fill:'#ffffff','fill-rule':'evenodd',
   stroke:'#0f172a','stroke-width':1.5,'stroke-linejoin':'round'});
 const stt=el('title');stt.textContent=DATA.GEO.state.name+' — '+DATA.GEO.attribution;
 st.appendChild(stt);base.appendChild(st);
 DATA.GEO.districts.forEach(d=>{
   const p=el('path',{d:d.path,fill:'none',stroke:'#a8b0b8','stroke-width':.7,'stroke-linejoin':'round'});
   const t=el('title');t.textContent=d.name+(d.osm_name&&d.osm_name!==d.name?' (OSM: '+d.osm_name+')':'');
   p.appendChild(t);base.appendChild(p);
 });
}
// Coverage panel with layer toggles
const statBox=document.getElementById('stats'), shownLayers={};
DATA.order.forEach((k,di)=>{
 const n=DATA.P.filter(p=>p[6]===di).length, total=n+DATA.BLANK[k].length;
 shownLayers[k]=true;
 statBox.insertAdjacentHTML('beforeend','<div class="stat"><label><input type="checkbox" data-layer="'+k+'" checked style="width:auto">'+
  '<i class="dot" style="background:'+DATA.colors[k]+'"></i>'+DATA.labels[k]+'</label><span class="n">'+n+' / '+total+'</span></div>');
});
statBox.querySelectorAll('input[data-layer]').forEach(cb=>cb.addEventListener('change',()=>{
 shownLayers[cb.dataset.layer]=cb.checked; apply();
}));
/* Accommodation sub-groups: shape carries the type, colour does not */
const ACC_GRP={homestay:'Homestay',hotel:'Hotel',hostel:'Hostel',other:'Other accommodation'};
const accOn={homestay:true,hotel:true,hostel:true,other:true};
const accBox=document.getElementById('accgrp'), accCount={homestay:0,hotel:0,hostel:0,other:0};
DATA.P.forEach(p=>{ if(DATA.order[p[6]]==='accommodation'){
  const g=(DATA.D&&DATA.D[p[0]]&&DATA.D[p[0]].grp)||'other'; accCount[g]=(accCount[g]||0)+1; }});
['homestay','hotel','hostel','other'].forEach(g=>{
 accBox.insertAdjacentHTML('beforeend','<div class="stat"><label><input type="checkbox" data-acc="'+g+'" checked style="width:auto">'+
  '<i class="sw-'+g+'"></i>'+ACC_GRP[g]+'</label><span class="n">'+(accCount[g]||0)+'</span></div>');
});
accBox.querySelectorAll('input[data-acc]').forEach(cb=>cb.addEventListener('change',()=>{
 accOn[cb.dataset.acc]=cb.checked; apply();
}));
const districts=[...new Set(DATA.HQ.map(h=>h[3]))].sort();
districts.forEach(d=>document.getElementById('district').insertAdjacentHTML('beforeend','<option>'+esc(d)+'</option>'));
DATA.order.forEach(k=>{const rows=DATA.BLANK[k]; if(!rows.length)return;
 document.getElementById('blanks').insertAdjacentHTML('beforeend','<details><summary>'+DATA.labels[k]+' <span class="tag">'+rows.length+' blank</span></summary><ul>'+
  rows.map(r=>'<li><code>'+esc(r[0])+'</code>'+esc(r[1])+' · '+esc(r[2])+'</li>').join('')+'</ul></details>');
});
// HQ markers
const hqLayer=document.getElementById('hqlayer');
DATA.HQ.forEach(h=>{
 const c=el('circle',{cx:px(h[2]),cy:py(h[1]),r:2.6,fill:'#ffffff',stroke:'#475569','stroke-width':1});
 const t=el('title');t.textContent=h[3]+' HQ: '+h[0];c.appendChild(t);hqLayer.appendChild(c);
 const l=el('text',{x:px(h[2])+4,y:py(h[1])+2.5,'font-size':5.6,fill:'#64748b'});l.textContent=h[4];hqLayer.appendChild(l);
});
document.getElementById('showHQ').addEventListener('change',e=>hqLayer.style.display=e.target.checked?'':'none');
// Points
const ptsLayer=document.getElementById('pts'), nodes=[];
const grpOf=p=>(DATA.order[p[6]]==='accommodation')?((DATA.D&&DATA.D[p[0]]&&DATA.D[p[0]].grp)||'other'):null;
DATA.P.forEach((p,i)=>{
 const k=DATA.order[p[6]], cx=px(p[5]), cy=py(p[4]), g=grpOf(p);
 let c;
 if(g==='hotel'){
   /* circleMarker cannot square: SVG rect, same size and halo as the circle */
   c=el('rect',{x:cx-3.8,y:cy-3.8,width:7.6,height:7.6,fill:DATA.colors[k],'fill-opacity':.85,
     stroke:'#ffffff','stroke-width':.5,style:'cursor:pointer'});
 } else if(g==='hostel'){
   c=el('polygon',{points:cx+','+(cy-4.7)+' '+(cx-4.3)+','+(cy+3.4)+' '+(cx+4.3)+','+(cy+3.4),
     fill:DATA.colors[k],'fill-opacity':.85,stroke:'#ffffff','stroke-width':.5,
     'stroke-linejoin':'round',style:'cursor:pointer'});
 } else if(g==='other'){
   c=el('circle',{cx:cx,cy:cy,r:3.3,fill:'#8FA6AC','fill-opacity':.9,stroke:'#ffffff',
     'stroke-width':.5,style:'cursor:pointer'});
 } else {
   c=el('circle',{cx:cx,cy:cy,r:3.6,fill:DATA.colors[k],'fill-opacity':.82,stroke:'#ffffff','stroke-width':.5,
     style:'cursor:pointer'});
 }
 c.addEventListener('mousemove',e=>showTip(e,p));
 c.addEventListener('mouseleave',hideTip);
 c.addEventListener('click',e=>{e.stopPropagation();showDetail(p)});
 ptsLayer.appendChild(c);
 nodes.push({c,p,text:(p[0]+' '+p[1]+' '+p[2]+' '+p[3]).toLowerCase()});
});
const tip=document.getElementById('tip'),stage=document.getElementById('stage');
function showTip(e,p){
 tip.innerHTML='<b>'+esc(p[0])+'</b><br>'+esc(p[1])+'<br>'+esc(p[2])+' · '+esc(p[3])+'<br><span style="color:#94a3b8">'+p[4]+', '+p[5]+'</span>';
 tip.style.display='block';const r=stage.getBoundingClientRect();
 tip.style.left=Math.min(e.clientX-r.left+12,r.width-285)+'px';
 tip.style.top=Math.max(6,Math.min(e.clientY-r.top+12,r.height-90))+'px';
}
function hideTip(){tip.style.display='none'}
function showDetail(p){
 const k=DATA.order[p[6]];
 const det=(DATA.D||{})[p[0]];
 let h='<button id="closeD">&times;</button><h3>'+esc(p[1])+'</h3><div class="pid">'+esc(p[0])+'</div>';
 if(det){
  /* same listing card as the coverage sheet: price, rating, call, address, amenities */
  const price=parseInt(det.price||'0',10), rt=parseFloat(det.rating||'0');
  h+='<div class="badge">'+esc(det.type||'accommodation')+'</div>';
  h+='<div class="kv">';
  if(price) h+='<span class="price">&#8377;'+price.toLocaleString('en-IN')+'<i>/night</i></span>';
  if(rt>0) h+='<span class="rate">&#9733; '+rt.toFixed(1)+(det.rc&&det.rc!=='0'?' <em>'+det.rc+' reviews</em>':'')+'</span>';
  else if(det.rc==='0') h+='<span class="rate none">no reviews yet</span>';
  h+='</div>';
  if(det.phone){ const tel=String(det.phone).replace(/[^\d+]/g,''); h+='<a class="call" href="tel:'+tel+'">&#9742; '+esc(det.phone)+'</a>'; }
  const where=[det.settle, p[2]].filter(Boolean);
  /* literal · / — inside esc(), never HTML entities: esc() turns & into &amp;
     and the browser then prints "&middot;" as text */
  if(det.addr||det.pin||where.length)
    h+='<div class="addr">'+esc([det.addr,det.pin].filter(Boolean).join(' · ')||where.join(' · '))+'</div>';
  if(det.settle&&p[2]&&det.settle!==p[2]) h+='<div class="addr sub">'+esc(det.settle)+' · '+esc(p[2])+'</div>';
  if(det.am){ const chips=det.am.split(';').map(s=>s.trim()).filter(Boolean).slice(0,12);
    if(chips.length) h+='<div class="chips">'+chips.map(c=>'<span>'+esc(c)+'</span>').join('')+'</div>'; }
  h+='<div class="meta">Dataset: '+DATA.labels[k]+'<br>Registration: '+esc(det.status||'—')+
     '<br>Confidence: '+esc(det.conf||'—')+'<br>Coords: '+p[4]+', '+p[5]+'</div>';
 } else {
  h+='<div class="meta">Dataset: '+DATA.labels[k]+'<br>District: '+esc(p[2])+
     '<br>Category: '+esc(p[3])+'<br>Coords: '+p[4]+', '+p[5]+'</div>';
 }
 document.getElementById('detail').innerHTML=h;
 document.getElementById('detail').style.display='block';
 document.getElementById('closeD').onclick=()=>document.getElementById('detail').style.display='none';
}
function apply(){
 const q=document.getElementById('q').value.trim().toLowerCase(), d=document.getElementById('district').value;
 let n=0;
 nodes.forEach(o=>{
  const k=DATA.order[o.p[6]];
  let ok=shownLayers[k]&&(!d||o.p[2]===d)&&(!q||o.text.includes(q));
  if(ok&&k==='accommodation'){ const g=grpOf(o.p); ok=accOn[g]; }
  o.c.setAttribute('display',ok?'':'none'); if(ok)n++;});
 document.getElementById('shown').textContent=n+' of '+DATA.P.length+' mapped points shown';
}
document.getElementById('q').addEventListener('input',apply);
document.getElementById('district').addEventListener('change',apply);
apply();
// Pan & zoom on the viewport group
const vp=document.getElementById('viewport'), svg=document.getElementById('map');
let z=1,tx=0,ty=0,drag=null;
function xform(){vp.setAttribute('transform','translate('+tx+' '+ty+') scale('+z+')')}
function zoom(f,cx,cy){const nz=Math.max(1,Math.min(12,z*f));const k=nz/z;
 tx=cx-(cx-tx)*k; ty=cy-(cy-ty)*k; z=nz; xform()}
svg.addEventListener('wheel',e=>{e.preventDefault();const r=svg.getBoundingClientRect();
 zoom(e.deltaY<0?1.2:1/1.2,(e.clientX-r.left)*W/r.width,(e.clientY-r.top)*H/r.height)},{passive:false});
svg.addEventListener('pointerdown',e=>{if(e.button!==0)return;drag={x:e.clientX,y:e.clientY,tx,ty};svg.classList.add('dragging');svg.setPointerCapture(e.pointerId)});
svg.addEventListener('pointermove',e=>{if(!drag)return;const r=svg.getBoundingClientRect();
 tx=drag.tx+(e.clientX-drag.x)*W/r.width; ty=drag.ty+(e.clientY-drag.y)*H/r.height; xform()});
svg.addEventListener('pointerup',e=>{drag=null;svg.classList.remove('dragging')});
document.getElementById('zin').onclick=()=>zoom(1.35,W/2,H/2);
document.getElementById('zout').onclick=()=>zoom(1/1.35,W/2,H/2);
document.getElementById('zreset').onclick=()=>{z=1;tx=0;ty=0;xform()};
</script></body></html>"""

out = os.path.join(ROOT, "atlas-map.html")
with open(out, "w", encoding="utf-8") as f:
    f.write(html.replace("__PAYLOAD__", payload))
print(out, len(html) + len(payload))
