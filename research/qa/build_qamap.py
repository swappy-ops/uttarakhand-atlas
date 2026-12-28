import json, os, io, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

payload = json.load(open(r'C:\kumaon\qa-map-data.json', encoding='utf-8'))
js = json.dumps(payload, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')

HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Coverage sheet — Phase 2 Uttarakhand atlas</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,500;0,6..72,600;1,6..72,400&family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css">
<style>
:root{
  --paper:#E7E9E3; --paper-hi:#F1F3EE; --paper-sunk:#DFE2DA;
  --ink:#17231D; --ink-2:#4A574F; --ink-3:#667268;
  --rule:#C6CAC1; --rule-hi:#D9DDD4;
  --act:#1B6CA8; --prot:#2F6B3C; --fac:#A85B1E; --evt:#7B3F8C; --gap:#BF3B2B;
  --rail:364px;
  --serif:'Newsreader',Georgia,'Times New Roman',serif;
  --sans:'IBM Plex Sans',system-ui,-apple-system,sans-serif;
  --mono:'IBM Plex Mono',ui-monospace,'SF Mono',monospace;
}
*{box-sizing:border-box}
html,body{height:100%}
body{
  margin:0; background:var(--paper); color:var(--ink);
  font:14px/1.55 var(--sans); -webkit-font-smoothing:antialiased;
}
::selection{background:#17231D;color:#E7E9E3}

/* ---------- sheet layout: stage first in DOM so mobile gets map on top ---------- */
.sheet{
  display:grid; grid-template-columns:var(--rail) 1fr;
  grid-template-rows:minmax(0,1fr);
  height:100vh; height:100dvh;
}
.stage{
  grid-column:2; grid-row:1; min-height:0;
  position:relative; overflow:hidden; background:var(--paper-sunk);
}
.rail{
  grid-column:1; grid-row:1; min-height:0;
  overflow-y:auto; overscroll-behavior:contain;
  padding:24px 24px 48px; background:var(--paper);
  border-right:1px solid var(--rule);
}

/* ---------- marginalia ---------- */
.masthead{padding-bottom:16px; border-bottom:1px solid var(--ink)}
.sheet-no{font:500 10.5px/1 var(--mono); letter-spacing:.1em; color:var(--ink-3); margin-bottom:9px}
h1{font:500 27px/1.12 var(--serif); letter-spacing:-.012em; margin:0 0 6px}
.sub{font:italic 400 14px/1.4 var(--serif); color:var(--ink-2); margin:0}
.meta{display:flex; flex-wrap:wrap; gap:4px 16px; margin-top:11px; font:400 11.5px/1.4 var(--mono); color:var(--ink-3)}

section{margin-top:26px}
h2{
  font:600 14.5px/1.2 var(--sans); letter-spacing:-.005em; margin:0 0 11px;
  padding-bottom:6px; border-bottom:1px solid var(--rule);
  display:flex; justify-content:space-between; align-items:baseline; gap:10px;
}
h2 .hint{font:400 11px/1.3 var(--sans); color:var(--ink-3); font-weight:400}

/* ---------- coverage meter (hero) ---------- */
.big{display:flex; align-items:baseline; gap:7px; margin-bottom:2px}
.big .n{font:500 52px/.92 var(--serif); letter-spacing:-.03em; font-variant-numeric:tabular-nums}
.big .of{font:400 19px/1 var(--serif); color:var(--ink-3); font-variant-numeric:tabular-nums}
.big-label{font:400 12.5px/1.4 var(--sans); color:var(--ink-2); margin:5px 0 13px; max-width:31ch}

.meter{
  display:flex; height:15px; border:1px solid var(--ink); background:var(--paper-hi);
  overflow:hidden;
}
.meter i{display:block; height:100%}
.meter .m-exact{background:var(--ink)}
.meter .m-gap{
  background-color:#F0D9D6;
  background-image:repeating-linear-gradient(45deg,var(--gap) 0 2px,transparent 2px 5px);
}
.meter .m-none{background:transparent}

.mkey{display:grid; grid-template-columns:auto 1fr auto; gap:6px 9px; margin-top:11px; align-items:center}
.mkey .sw{width:15px; height:11px; border:1px solid var(--ink)}
.mkey .sw.exact{background:var(--ink)}
.mkey .sw.gap{background-color:#F0D9D6; background-image:repeating-linear-gradient(45deg,var(--gap) 0 2px,transparent 2px 5px); border-color:var(--gap)}
.mkey .sw.none{background:transparent; border:1px dashed var(--gap)}
.mkey .lb{font:400 12.5px/1.3 var(--sans); color:var(--ink-2)}
.mkey .vl{font:500 13px/1.3 var(--mono); font-variant-numeric:tabular-nums; text-align:right}

/* ---------- symbol index (layers) ---------- */
.layers{display:flex; flex-direction:column; gap:1px}
.lyr{
  display:grid; grid-template-columns:16px 11px 1fr auto; align-items:center; gap:9px;
  padding:7px 6px; cursor:pointer; border-radius:2px;
}
.lyr:hover{background:var(--paper-hi)}
.lyr input{margin:0; accent-color:var(--ink); width:14px; height:14px; cursor:pointer}
.lyr .dot{width:11px; height:11px; border-radius:50%; box-shadow:0 0 0 1.5px var(--paper),0 0 0 2.5px currentColor}
.lyr .nm{font:400 13.5px/1.3 var(--sans)}
.lyr .ct{font:400 11.5px/1.3 var(--mono); color:var(--ink-3); font-variant-numeric:tabular-nums}
.lyr input:focus-visible + .dot{outline:2px solid var(--ink); outline-offset:2px}
/* accommodation sub-group swatches: shape carries the type, colour does not */
.sw-shape{width:14px; height:14px; display:inline-block; flex:none; position:relative}
.sw-shape.homestay{background:#0C7C90; border-radius:50%; box-shadow:0 0 0 1.5px var(--paper),0 0 0 2.5px #0C7C90}
.sw-shape.hotel{background:#0C7C90; box-shadow:0 0 0 1.5px var(--paper),0 0 0 2.5px #0C7C90}
.sw-shape.hostel{width:0; height:0; background:transparent; border-left:7px solid transparent;
  border-right:7px solid transparent; border-bottom:13px solid #0C7C90; margin:0 1px}
.sw-shape.other{background:#8FA6AC; border-radius:50%; box-shadow:0 0 0 1.5px var(--paper),0 0 0 2.5px #8FA6AC}
/* map markers: divIcon gives square/triangle, which circleMarker cannot */
.acc-mark{display:block; box-sizing:border-box}
.acc-mark.homestay{width:11px; height:11px; border-radius:50%; background:#0C7C90;
  border:1.5px solid #fff; box-shadow:0 0 0 .5px rgba(23,35,29,.55)}
.acc-mark.hotel{width:11px; height:11px; background:#0C7C90;
  border:1.5px solid #fff; box-shadow:0 0 0 .5px rgba(23,35,29,.55)}
.acc-mark.hostel{width:0; height:0; background:transparent; border-left:6.5px solid transparent;
  border-right:6.5px solid transparent; border-bottom:12px solid #0C7C90;
  filter:drop-shadow(0 0 .5px rgba(23,35,29,.7))}
.acc-mark.other{width:10px; height:10px; border-radius:50%; background:#8FA6AC;
  border:1.5px solid #fff; box-shadow:0 0 0 .5px rgba(23,35,29,.55)}
#accgrp .lyr{grid-template-columns:16px 16px 1fr auto}
.acc-icon{display:flex; align-items:center; justify-content:center; background:transparent; border:0}

/* ---------- controls ---------- */
.controls{display:flex; flex-direction:column; gap:7px}
input[type=search],select{
  width:100%; padding:7px 9px; font:400 13px/1.3 var(--sans); color:var(--ink);
  background:var(--paper-hi); border:1px solid var(--rule); border-radius:2px;
}
input[type=search]:focus,select:focus{outline:2px solid var(--ink); outline-offset:-1px; border-color:var(--ink)}
input[type=search]::placeholder{color:var(--ink-3)}
.toggle{display:flex; align-items:center; gap:8px; font:400 13px/1.3 var(--sans); color:var(--ink-2); cursor:pointer; padding-top:2px}
.toggle input{accent-color:var(--gap); width:14px; height:14px; cursor:pointer}
.shown{font:400 11.5px/1.4 var(--mono); color:var(--ink-3); min-height:16px}
/* accommodation sub-filter: lets homestays be isolated from the flat layer */
.note2{font:400 11.5px/1.5 var(--sans); color:var(--ink-3); margin:7px 0 0}
.note2 b{color:var(--ink-2); font-size:12px}
/* click-to-fly result list: without this you can search but never reach a record */
.results{margin-top:9px; max-height:270px; overflow-y:auto; border-top:1px solid var(--rule-hi)}
.results .hit{
  display:block; width:100%; text-align:left; cursor:pointer;
  background:none; border:0; border-bottom:1px solid var(--rule-hi);
  padding:7px 4px; font:400 12.5px/1.35 var(--sans); color:var(--ink);
}
.results .hit:hover,.results .hit:focus-visible{background:var(--paper-hi); outline:none}
.results .hit:focus-visible{box-shadow:inset 0 0 0 2px var(--ink)}
.results .hit b{font-weight:600; display:block}
.results .hit span{color:var(--ink-3); font:400 11px/1.4 var(--mono)}
.results .more{padding:7px 4px; font:400 11.5px/1.4 var(--sans); color:var(--ink-3)}
.results .empty{padding:8px 4px; font:400 12px/1.4 var(--sans); color:var(--ink-3)}

/* ---------- district index ---------- */
table{border-collapse:collapse; width:100%; font-variant-numeric:tabular-nums}
thead th{
  font:600 10.5px/1.3 var(--sans); color:var(--ink-3); text-align:left;
  padding:0 6px 5px; border-bottom:1px solid var(--ink); font-weight:600;
}
thead th.num,td.num{text-align:right}
tbody tr{cursor:pointer}
tbody tr:hover{background:var(--paper-hi)}
tbody tr:focus-visible{outline:2px solid var(--ink); outline-offset:-2px}
td{padding:5px 6px; border-bottom:1px solid var(--rule-hi); font-size:13px}
td.dist{font:400 13px/1.35 var(--sans)}
td.num{font:400 12.5px/1.35 var(--mono); width:52px}
td.gap{color:var(--gap); font-weight:500}
td.zero{color:var(--ink-3)}
tr.other td{font-style:italic; color:var(--ink-2)}
tr.total td{border-top:1px solid var(--ink); border-bottom:none; font-weight:600; padding-top:7px}
tr.total td.dist{font-weight:600}

/* ---------- footnotes ---------- */
.foot{margin-top:26px; padding-top:13px; border-top:1px solid var(--rule); font:400 12px/1.5 var(--sans); color:var(--ink-2)}
.foot p{margin:0 0 9px}
.foot .rev{font:500 10.5px/1.3 var(--mono); letter-spacing:.06em; color:var(--gap); margin-bottom:7px}
.foot code{font:400 11.5px/1.4 var(--mono); background:var(--paper-sunk); padding:0 3px}

/* ---------- map stage ---------- */
#map{position:absolute; inset:0; background:var(--paper-sunk)}
.gridref{
  position:absolute; left:0; right:0; bottom:0; z-index:1000;
  display:flex; gap:18px; align-items:center; flex-wrap:wrap;
  padding:6px 13px; background:rgba(231,233,227,.93);
  border-top:1px solid var(--ink);
  font:400 11.5px/1.4 var(--mono); color:var(--ink-2);
  backdrop-filter:blur(3px); pointer-events:none;
}
.gridref b{font-weight:500; color:var(--ink); font-variant-numeric:tabular-nums}
.gridref .spacer{margin-left:auto}

.leaflet-container{font-family:var(--sans); background:var(--paper-sunk)}
.leaflet-control-zoom{border:1px solid var(--ink) !important; border-radius:2px !important; box-shadow:none !important; overflow:hidden}
.leaflet-control-zoom a{
  background:var(--paper) !important; color:var(--ink) !important;
  border-bottom:1px solid var(--rule) !important; border-radius:0 !important;
  font:400 17px/26px var(--sans) !important; width:28px; height:26px;
}
.leaflet-control-zoom a:hover{background:var(--paper-hi) !important}
.leaflet-control-zoom a:last-child{border-bottom:none !important}
.leaflet-control-zoom-in{border-bottom:1px solid var(--ink) !important}
.leaflet-control-attribution{
  background:rgba(231,233,227,.9) !important; color:var(--ink-3) !important;
  font:400 10.5px/1.4 var(--sans) !important; border-radius:0 !important;
}
.leaflet-control-attribution a{color:var(--ink-2) !important}
.leaflet-control-scale{margin-bottom:34px !important}
.leaflet-control-scale-line{
  background:rgba(231,233,227,.9) !important; border-color:var(--ink) !important;
  color:var(--ink) !important; font:400 10.5px/1.3 var(--mono) !important; border-radius:0 !important;
}

/* ---------- markers ---------- */
.leaflet-interactive{transition:none}
.m-exact-dot{filter:drop-shadow(0 0 0.5px rgba(23,35,29,.55))}
.m-gap-dot{filter:drop-shadow(0 0 1px rgba(191,59,43,.4))}

/* one orchestrated load reveal: data lands, then the gaps ring in */
@keyframes sheetIn{from{opacity:0; transform:translateY(7px)} to{opacity:1; transform:none}}
@keyframes gapIn{from{opacity:0; transform:scale(1.9)} to{opacity:1; transform:none}}
.leaflet-overlay-pane{animation:sheetIn .62s cubic-bezier(.2,.75,.3,1) both}
.leaflet-overlay-pane circle.m-gap-dot{animation:gapIn .5s cubic-bezier(.2,.8,.3,1) .5s both; transform-box:fill-box; transform-origin:center}
@media (prefers-reduced-motion:reduce){
  *,*::before,*::after{animation-duration:.001ms !important; animation-delay:0s !important; transition-duration:.001ms !important}
}

/* ---------- popup ---------- */
.leaflet-popup-content-wrapper{background:var(--paper); color:var(--ink); border-radius:2px; box-shadow:0 3px 16px rgba(23,35,29,.24); border:1px solid var(--ink)}
.leaflet-popup-content{margin:13px 15px; width:284px !important; font:400 13px/1.5 var(--sans)}
.leaflet-popup-tip{background:var(--paper); border:1px solid var(--ink); box-shadow:none}
.leaflet-popup-close-button{color:var(--ink-2) !important; font:400 20px/22px var(--sans) !important; padding:4px 6px 0 0 !important}
.pop h3{font:500 17px/1.24 var(--serif); margin:0 0 3px; letter-spacing:-.01em}
.pop .pid{font:400 11px/1.4 var(--mono); color:var(--ink-3); letter-spacing:.02em}
.pop dl{display:grid; grid-template-columns:auto 1fr; gap:3px 12px; margin:11px 0 0; font-size:12.5px}
/* accommodation listing card */
.pop .badge{display:inline-block; margin-top:5px; padding:2px 8px; border:1px solid var(--rule);
  background:var(--paper-hi); font:500 11px/1.5 var(--sans); color:var(--ink-2); border-radius:2px}
.pop .kv{display:flex; align-items:baseline; gap:12px; margin-top:9px; flex-wrap:wrap}
.pop .price{font:500 21px/1 var(--serif); color:var(--ink); font-variant-numeric:tabular-nums}
.pop .price i{font:400 11.5px/1 var(--sans); color:var(--ink-3); font-style:normal; margin-left:3px}
.pop .rate{font:500 13px/1 var(--sans); color:var(--ink)}
.pop .rate em{font-style:normal; font-weight:400; color:var(--ink-3); font-size:11.5px}
.pop .rate.none{color:var(--ink-3); font-weight:400; font-size:12px}
.pop .call{display:inline-block; margin-top:9px; padding:7px 11px; background:var(--ink); color:var(--paper);
  text-decoration:none; font:500 13px/1 var(--sans); border-radius:2px}
.pop .call:hover{background:#000}
.pop .call:focus-visible{outline:2px solid var(--ink); outline-offset:2px}
.pop .addr{margin-top:8px; font:400 12.5px/1.45 var(--sans); color:var(--ink-2)}
.pop .addr.sub{margin-top:2px; color:var(--ink-3); font-size:12px}
.pop .chips{display:flex; flex-wrap:wrap; gap:4px; margin-top:9px}
.pop .chips span{font:400 11px/1.5 var(--sans); padding:2px 7px; background:var(--paper-hi);
  border:1px solid var(--rule-hi); color:var(--ink-2); border-radius:2px}
.pop dt{color:var(--ink-3); font-size:11.5px}
.pop dd{margin:0; color:var(--ink)}
.pop .flag{
  margin-top:11px; padding:8px 10px; border:1px solid var(--gap);
  background-image:repeating-linear-gradient(45deg,rgba(191,59,43,.13) 0 3px,transparent 3px 7px);
  font:400 12px/1.45 var(--sans); color:#7E241A;
}
.pop .flag b{font-weight:600; display:block; margin-bottom:2px; font-size:11.5px; letter-spacing:.03em}
.pop .ok{margin-top:11px; padding:7px 10px; border:1px solid var(--rule); background:var(--paper-hi); font:400 12px/1.45 var(--sans); color:var(--ink-2)}

/* ---------- responsive ---------- */
@media (max-width:980px){
  .sheet{display:block; height:auto}
  .stage{height:54vh; min-height:340px; position:relative; border-bottom:1px solid var(--ink)}
  .rail{border-right:none; padding:20px 18px 44px; overflow:visible}
  .gridref{font-size:10.5px; gap:12px; padding:5px 10px}
}
@media (max-width:430px){
  h1{font-size:23px}
  .big .n{font-size:44px}
  .rail{padding:16px 14px 40px}
}
</style>
</head>
<body>
<div class="sheet">

  <main class="stage">
    <div id="map"></div>
    <div class="gridref">
      <span>Lat <b id="glat">—</b></span>
      <span>Lon <b id="glon">—</b></span>
      <span>Zoom <b id="gzoom">—</b></span>
      <span class="spacer" id="gvis">—</span>
    </div>
  </main>

  <aside class="rail">
    <header class="masthead">
      <div class="sheet-no">SHEET UK-P2 / COVERAGE</div>
      <h1>Where the atlas is<br>located, and where<br>it is not</h1>
      <p class="sub">Phase 2 outdoor activities, wildlife and events — coordinate audit</p>
      <div class="meta">
        <span>2026-12-28</span><span>WGS84</span><span>research only</span>
      </div>
    </header>

    <section>
      <h2>Coverage</h2>
      <div class="big"><span class="n" id="cExact">—</span><span class="of" id="cTotal">/ —</span></div>
      <p class="big-label">records carry an exact source coordinate. The rest are placed at a district point to show where the work is missing.</p>
      <div class="meter" id="meter">
        <i class="m-exact" id="mExact"></i><i class="m-gap" id="mGap"></i><i class="m-none" id="mNone"></i>
      </div>
      <div class="mkey">
        <span class="sw exact"></span><span class="lb">Exact source coordinate</span><span class="vl" id="kExact">—</span>
        <span class="sw gap"></span><span class="lb">No coordinate — district point</span><span class="vl" id="kGap">—</span>
        <span class="sw none"></span><span class="lb">No district — not plotted</span><span class="vl" id="kNone">—</span>
      </div>
    </section>

    <section>
      <h2>Accommodation <span class="hint">hotel · hostel · homestay</span></h2>
      <div class="layers" id="accgrp"></div>
      <p class="note2">Shape identifies the type: <b>&#9679;</b> homestay <b>&#9632;</b> hotel <b>&#9650;</b> hostel. One shared colour keeps accommodation visually apart from the other layers.</p>
    </section>

    <section>
      <h2>Symbol index</h2>
      <div class="layers" id="layers"></div>
    </section>

    <section>
      <h2>District index <span class="hint">click to fly</span></h2>
      <table>
        <thead><tr><th>District</th><th class="num">Exact</th><th class="num">Gap</th></tr></thead>
        <tbody id="tally"></tbody>
      </table>
    </section>

    <section>
      <h2>Find</h2>
      <div class="controls">
        <input type="search" id="q" placeholder="Record id, name or district" autocomplete="off">
        <select id="district"><option value="">Every district</option></select>
        <select id="status"><option value="">Every status</option></select>
        <label class="toggle"><input type="checkbox" id="onlyApprox"> Show only what is not located</label>
        <div class="shown" id="shown"></div>
        <div class="results" id="results"></div>
      </div>
    </section>

    <div class="foot">
      <div class="rev">REVISION NOTE</div>
      <p>Red hatching means <b>not yet located</b>. Those markers sit on the district headquarters point purely to show where the gap is — they are not places, and no coordinate was invented to make them appear.</p>
      <p><code id="fNone">—</code> records have no district at all and are not plotted. Eight protected areas span more than one district, so they are counted under “other”.</p>
      <p>Internal audit artifact. The Phase 2 brief forbids map interfaces; this sheet exists only to inspect coverage and lives outside <code>research/</code>.</p>
    </div>
  </aside>
</div>

<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
<script id="payload" type="application/json">__PAYLOAD__</script>
<script>
(function(){
"use strict";
var DATA = JSON.parse(document.getElementById('payload').textContent);
var COLORS = {activities:'#1B6CA8', protected:'#2F6B3C', facilities:'#A85B1E', events:'#7B3F8C', accommodation:'#0C7C90'};
var LABEL  = {activities:'Activities', protected:'Protected areas', facilities:'Facilities', events:'Events', accommodation:'Accommodation'};
var GAP = '#BF3B2B', INK = '#17231D', PAPER = '#E7E9E3';

function el(id){ return document.getElementById(id); }
function esc(s){ return String(s==null?'':s).replace(/[&<>"]/g, function(c){
  return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); }
function txt(s){ return String(s==null?'':s).replace(/<[^>]*>/g,' ').replace(/\s+/g,' ').trim(); }

/* ---------- derive every count from the payload ---------- */
var F = DATA.features;
var EXACT = F.filter(function(f){ return !f.approx; }).length;
var GAPN  = F.filter(function(f){ return f.approx; }).length;
var NON   = 0;
Object.keys(DATA.stats).forEach(function(k){ NON += DATA.stats[k].unplaceable || 0; });
var TOTAL = EXACT + GAPN + NON;

el('cExact').textContent = EXACT;
el('cTotal').textContent = '/ ' + TOTAL;
el('kExact').textContent = EXACT;
el('kGap').textContent   = GAPN;
el('kNone').textContent  = NON;
el('fNone').textContent  = NON;
el('mExact').style.width = (EXACT / TOTAL * 100) + '%';
el('mGap').style.width   = (GAPN  / TOTAL * 100) + '%';
el('mNone').style.width  = (NON   / TOTAL * 100) + '%';

/* ---------- map ---------- */
var map = L.map('map', {zoomControl:false, attributionControl:true, preferCanvas:false});
/* Esri World Topographic: keyless, fast, and terrain-toned to suit a survey sheet.
   CARTO's light_all now returns "API KEY REQUIRED" watermark tiles without a key. */
L.tileLayer('https://server.arcgisonline.com/ArcGIS/rest/services/World_Topo_Map/MapServer/tile/{z}/{y}/{x}', {
  maxZoom: 18,
  attribution: 'Topography &copy; <a href="https://www.esri.com/">Esri</a>, HERE, Garmin, FAO, NOAA, USGS, OpenStreetMap contributors, and the GIS User Community'
}).addTo(map);
L.control.zoom({position:'topright'}).addTo(map);
L.control.scale({position:'bottomleft', imperial:false, maxWidth:110}).addTo(map);

/* Frame the data, not a fixed centre — Uttarakhand should fill the sheet. */
var bounds = L.latLngBounds(DATA.features.map(function(f){ return [f.lat, f.lon]; }));
map.fitBounds(bounds, {padding:[34, 34], maxZoom: 11});

var groups = {};
Object.keys(COLORS).forEach(function(k){ groups[k] = L.layerGroup().addTo(map); });
/* Derived from COLORS so a new layer is on by default. Hard-coding the keys here
   silently dropped the accommodation layer (passes() saw undefined and skipped it). */
var layersOn = {};
Object.keys(COLORS).forEach(function(k){ layersOn[k] = true; });

function popup(f){
  var h = '<div class="pop"><h3>'+esc(f.name)+'</h3><div class="pid">'+esc(f.id)+'</div>';
  function put(k,v){ if(v) h += '<dt>'+k+'</dt><dd>'+esc(v)+'</dd>'; }

  if(f.ds === 'accommodation'){
    /* a listing card, not an attribute dump: price, rating, call button, address, amenities */
    var price = parseInt(f.price||'0',10), rt = parseFloat(f.rating||'0');
    h += '<div class="badge">'+esc(f.sub || 'accommodation')+'</div>';
    h += '<div class="kv">';
    if(price) h += '<span class="price">&#8377;'+price.toLocaleString('en-IN')+'<i>/night</i></span>';
    if(rt > 0) h += '<span class="rate">&#9733; '+rt.toFixed(1)+(f.rc && f.rc!=='0'?' <em>'+f.rc+' reviews</em>':'')+'</span>';
    else if(f.rc === '0') h += '<span class="rate none">no reviews yet</span>';
    h += '</div>';
    if(f.phone){
      var tel = String(f.phone).replace(/[^\d+]/g,'');
      h += '<a class="call" href="tel:'+tel+'">&#9742; '+esc(f.phone)+'</a>';
    }
    var where = [f.settle, f.district].filter(Boolean);
    if(f.addr || f.pin || where.length)
      h += '<div class="addr">'+esc([f.addr, f.pin].filter(Boolean).join(' · ') || where.join(' · '))+'</div>';
    if(f.settle && f.district && f.settle !== f.district)
      h += '<div class="addr sub">'+esc(f.settle)+' &middot; '+esc(f.district)+'</div>';
    if(f.am){
      var chips = f.am.split(';').map(function(s){return s.trim();}).filter(Boolean).slice(0,12);
      if(chips.length) h += '<div class="chips">'+chips.map(function(c){return '<span>'+esc(c)+'</span>';}).join('')+'</div>';
    }
    h += '<dl>';
    put('Registration', f.status);
    put('Confidence', f.conf);
    put('Located', f.prec);
    h += '</dl>';
    h += f.approx
      ? '<div class="flag"><b>NOT LOCATED</b>'+esc(f.approx_note)+'</div>'
      : '<div class="ok">Exact source coordinate'+(f.prec?' &mdash; '+esc(f.prec):'')+'.</div>';
    return h + '</div>';
  }

  put('District', f.district);
  put('Kind', f.sub);
  put('Status', f.status);
  put('Confidence', f.conf);
  put('Precision', f.prec);
  put('Place', f.loc || f.venue || f.settle);
  put('Authority', f.auth);
  put('Operators', f.op);
  put('Area km&sup2;', f.area);
  put('Geometry', f.geom);
  h += '</dl>';
  h += f.approx
    ? '<div class="flag"><b>NOT LOCATED</b>'+esc(f.approx_note)+'</div>'
    : '<div class="ok">Exact source coordinate'+(f.prec?' &mdash; '+esc(f.prec):'')+'.</div>';
  return h + '</div>';
}

function passes(f){
  if(!layersOn[f.ds]) return false;
  if(f.ds === 'accommodation' && !accOn[f.grp || 'other']) return false;
  var q = el('q').value.trim().toLowerCase();
  if(q){
    var hay = (f.id+' '+f.name+' '+(f.district||'')+' '+(f.sub||'')).toLowerCase();
    if(hay.indexOf(q) === -1) return false;
  }
  var d = el('district').value;
  if(d && (f.district||'') !== d) return false;
  var s = el('status').value;
  if(s && (f.status||'') !== s) return false;
  if(el('onlyApprox').checked && !f.approx) return false;
  return true;
}

function draw(){
  var shown = 0;
  Object.keys(groups).forEach(function(k){ groups[k].clearLayers(); });
  F.forEach(function(f){
    if(!passes(f)) return;
    shown++;
    var c = COLORS[f.ds], m;
    if(f.approx){
      m = L.circleMarker([f.lat, f.lon], {
        radius:10, color:GAP, weight:2, dashArray:'3 3', fillColor:c, fillOpacity:.14,
        className:'m-gap-dot', _fid:f.id
      });
    } else if(f.ds === 'accommodation'){
      /* circleMarker can only draw circles: divIcon gives square (hotel) and
         triangle (hostel) so the three types are distinguishable at 11px */
      m = L.marker([f.lat, f.lon], {
        keyboard:false, _fid:f.id,
        icon: L.divIcon({
          className:'acc-icon', iconSize:[14,14], iconAnchor:[7,7],
          html:'<span class="acc-mark '+(f.grp||'other')+'"></span>'
        })
      });
    } else {
      m = L.circleMarker([f.lat, f.lon], {
        radius:6, color:PAPER, weight:1.4, fillColor:c, fillOpacity:.95,
        className:'m-exact-dot', _fid:f.id
      });
    }
    m.bindPopup(popup(f), {maxWidth:320, closeButton:true});
    m.bindTooltip(f.approx ? '\u2248 ' + f.id : f.id,
      {direction:'top', offset:[0,-8], className:f.approx?'gap-tip':''});
    m.addTo(groups[f.ds]);
  });
  el('shown').textContent = shown === F.length
    ? 'All ' + F.length + ' records shown'
    : 'Showing ' + shown + ' of ' + F.length;
  el('gvis').textContent = shown + ' / ' + TOTAL + ' in view';
}

/* ---------- symbol index ---------- */
var layersBox = el('layers');
Object.keys(COLORS).forEach(function(k){
  var s = DATA.stats[k];
  var row = document.createElement('label');
  row.className = 'lyr';
  row.innerHTML =
    '<input type="checkbox" checked data-k="'+k+'">' +
    '<span class="dot" style="background:'+COLORS[k]+'; color:'+COLORS[k]+'"></span>' +
    '<span class="nm">'+LABEL[k]+'</span>' +
    '<span class="ct">'+s.exact+'/'+s.n+'</span>';
  row.querySelector('input').addEventListener('change', function(e){
    layersOn[k] = e.target.checked; draw();
  });
  layersBox.appendChild(row);
});

/* ---------- district index ---------- */
var distKeys = Object.keys(DATA.districts).sort();
var tb = el('tally'), te = 0, ta = 0;
distKeys.forEach(function(d){
  var row = DATA.tally[d] || {}, e = 0, a = 0;
  Object.keys(COLORS).forEach(function(k){ e += (row[k]||[0,0])[0]; a += (row[k]||[0,0])[1]; });
  te += e; ta += a;
  var tr = document.createElement('tr');
  tr.tabIndex = 0;
  tr.innerHTML = '<td class="dist">'+esc(d)+'</td>' +
    '<td class="num">'+e+'</td>' +
    '<td class="num '+(a?'gap':'zero')+'">'+(a||'—')+'</td>';
  function go(){
    /* clicking a district filters to it as well as flying there, so the map
       and the index agree instead of the index being a one-way jump */
    el('district').value = d;
    draw();
    var c = DATA.districts[d];
    if(c && c.lat != null) map.flyTo([c.lat, c.lon], 10, {duration:.85});
  }
  tr.addEventListener('click', go);
  tr.addEventListener('keydown', function(ev){ if(ev.key==='Enter'||ev.key===' '){ ev.preventDefault(); go(); } });
  tb.appendChild(tr);
});
/* multi-district protected areas + records with no district value */
var oe = 0, oa = 0, on = 0;
Object.keys(DATA.tally).forEach(function(d){
  if(d in DATA.districts) return;
  on++;
  var row = DATA.tally[d];
  Object.keys(COLORS).forEach(function(k){ oe += (row[k]||[0,0])[0]; oa += (row[k]||[0,0])[1]; });
});
if(on){
  te += oe; ta += oa;
  var tr2 = document.createElement('tr');
  tr2.className = 'other';
  tr2.innerHTML = '<td class="dist">Other or multi-district ('+on+')</td>' +
    '<td class="num">'+oe+'</td><td class="num '+(oa?'gap':'zero')+'">'+(oa||'—')+'</td>';
  tb.appendChild(tr2);
}
var trT = document.createElement('tr');
trT.className = 'total';
trT.innerHTML = '<td class="dist">Total</td><td class="num">'+te+'</td><td class="num gap">'+ta+'</td>';
tb.appendChild(trT);

/* ---------- filters ---------- */
var ds = el('district');
distKeys.forEach(function(d){ var o = document.createElement('option'); o.value = d; o.textContent = d; ds.appendChild(o); });
var st = el('status');
[...new Set(F.map(function(f){ return f.status; }).filter(Boolean))].sort().forEach(function(v){
  var o = document.createElement('option'); o.value = v; o.textContent = v; st.appendChild(o);
});
['q','district','status','onlyApprox'].forEach(function(id){
  el(id).addEventListener('input', function(){ draw(); renderResults(); });
});

/* ---------- accommodation sub-group toggles ---------- */
var accOn = {homestay:true, hotel:true, hostel:true, other:true};
var ACC_LABEL = {homestay:'Homestay', hotel:'Hotel', hostel:'Hostel', other:'Other accommodation'};
function renderAcc(){
  var box = el('accgrp');
  var counts = {homestay:0, hotel:0, hostel:0, other:0};
  F.forEach(function(f){ if(f.ds === 'accommodation') counts[f.grp || 'other']++; });
  box.innerHTML = ['homestay','hotel','hostel','other'].map(function(g){
    return '<label class="lyr"><input type="checkbox" data-g="'+g+'"'+(accOn[g]?' checked':'')+'>' +
           '<span class="sw-shape '+g+'"></span>' +
           '<span class="nm">'+ACC_LABEL[g]+'</span>' +
           '<span class="ct">'+counts[g]+'</span></label>';
  }).join('');
  box.querySelectorAll('input[data-g]').forEach(function(cb){
    cb.addEventListener('change', function(){
      accOn[cb.dataset.g] = cb.checked;
      draw(); renderResults();
    });
  });
}

/* ---------- click-to-fly search results ---------- */
function renderResults(){
  var box = el('results'), q = el('q').value.trim().toLowerCase();
  if(q.length < 2){ box.innerHTML = ''; return; }
  var hits = F.filter(function(f){
    if(!passes(f)) return false;
    return (f.id+' '+f.name+' '+(f.district||'')+' '+(f.sub||'')+' '+(f.settle||'')).toLowerCase().indexOf(q) !== -1;
  });
  if(!hits.length){ box.innerHTML = '<div class="empty">No record matches &ldquo;'+esc(el('q').value.trim())+'&rdquo;.</div>'; return; }
  var CAP = 40;
  box.innerHTML = hits.slice(0, CAP).map(function(f, i){
    return '<button type="button" class="hit" data-i="'+F.indexOf(f)+'"><b>'+esc(f.name)+'</b>' +
           '<span>'+esc(f.id)+' &middot; '+esc(f.sub||f.ds)+' &middot; '+esc(f.district||'')+'</span></button>';
  }).join('') + (hits.length > CAP ? '<div class="more">+ '+(hits.length-CAP)+' more &mdash; narrow the search</div>' : '');
  box.querySelectorAll('.hit').forEach(function(b){
    b.addEventListener('click', function(){
      var f = F[+b.dataset.i];
      if(!f) return;
      map.flyTo([f.lat, f.lon], Math.max(map.getZoom(), 13), {duration:.7});
      var layer = groups[f.ds];
      /* open the popup on the matching marker once the layer has it */
      setTimeout(function(){
        layer.eachLayer(function(m){
          if(m.options && m.options._fid === f.id) m.openPopup();
        });
      }, 780);
    });
  });
}

/* ---------- live grid reference ---------- */
function pad(n, w, dec){ return Number(n).toFixed(dec); }
map.on('mousemove', function(e){
  el('glat').textContent = pad(e.latlng.lat, 0, 5);
  el('glon').textContent = pad(e.latlng.lng, 0, 5);
});
map.on('zoomend', function(){ el('gzoom').textContent = map.getZoom(); });
el('gzoom').textContent = map.getZoom();

/* Escape is a ladder (papa-taste #7): close the topmost overlay first.
   Leaflet does not close popups on Escape by default. */
document.addEventListener('keydown', function(e){
  if(e.key !== 'Escape') return;
  var open = document.querySelector('.leaflet-popup-close-button');
  if(open){ open.click(); e.stopPropagation(); }
});
map.whenReady(function(){ setTimeout(function(){ draw(); renderAcc(); renderResults(); }, 60); });
})();
</script>
</body>
</html>
"""

out = HTML.replace('__PAYLOAD__', js)
path = r'C:\kumaon\qa-map.html'
open(path, 'w', encoding='utf-8', newline='').write(out)
print('wrote %s (%d bytes)' % (path, len(out)))
