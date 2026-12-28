# BLOCKERS — Phase 2

## B1 (open, downgraded 2026-12-28) Phase 1 dataset absent from workspace
`C:\kumaon` was empty; no Phase 1 atlas data exists here and no other session references it. Mitigation applied: D1 (fresh bootstrap, portable schema on standard geography names + WGS84). If the user supplies Phase 1 files later, a name+coordinate join pass will map `*_id` keys. Not blocking current work; blocking final atlas integration claims.

## B2 (open) Web research quota
Tavily free tier: 1,000 credits/month (set 2026-12-26, see AGENTS.md). Phase 2 sweep across 13 districts x 30 activity types + events is many calls. Mitigation: tokenade web batch fetching, FMHY local cache, Overpass/OSM APIs for geometry (no search cost), and batching multiple queries per search call. Check remaining credits before large fan-outs.

## B3 (monitoring) Skydiving operational status unknown
No evidence yet of an operational civilian skydiving dropzone in Uttarakhand. All "skydiving Uttarakhand" listicle hits must be treated as marketing until a licensed dropzone is proven. Tracked as A6 in QUEUE.md.

## B4 (monitoring) Official boundary geometry availability
Protected-area polygons: WDPA/Protected Planet requires registration and has a non-commercial licence; Bhuvan access is tile-based with attribution rules; state gazette notification PDFs are authoritative but need georeferencing. Boundary completeness may cap at "centroid + declared area" for several PAs. Noted in DECISIONS D4; quality/missing-geometry tracked in QA passes.

## B5 (resolved 2026-12-28) Pasted attachments not on disk
`pasted-context-1.txt` was not found in the workspace or temp dirs; brief content arrived inline in the messages. Using inline text as the requirement source of truth. Recovered copy now archived at `C:\Users\swapn\.config\opencode\scripts\pasted-context-decoded.txt`.

## B6 (open) Several official sites unreachable from this network
Confirmed unreachable during Phase 2: `haridwarkumbh.uk.gov.in` (blocks Ardh Kumbh 2027 from reaching HIGH confidence), `dehradunzoo.org` and `cza.nic.in` (timeout), `nandhaurwildlife.uk.gov.in` (timeout), `valleyofflower.uk.gov.in` (HTTP 000), `ndnp.in` (HTTP 406), `ntca.gov.in` HTML (406 — the NTCA Corbett PDF is usable), `forest.uk.gov.in` gazette "View Notice" links (dead `javascript:void(0)` for every PA), ASI's Patal Bhuvaneshwar page (never checked). Nominatim returns "Access denied" from this network; the main Overpass endpoint returns 406 — working fallbacks are the `kumi`, `maps.mail.ru` and `private.coffee` Overpass mirrors, plus Wikidata/Wikipedia and the Ramsar RIS for geometry. Mitigation applied throughout: record the attribute as unverified rather than retrying, and cite the search-indexed copy of the official document where one exists.

## B7 (open) Official protected-area boundary geometry unavailable
Consequence of B4 now realised across all 21 PA rows: none has an official polygon. All are POINT centroids with `geometry_source` declared. Where OSM polygons exist they diverge badly from official area figures — Govind WLS 769 vs 486 km², Askot 703 vs 600 km², Nanda Devi NP 726.03 (OSM) vs 624.60/630.33 (published), Gangotri 1553 vs 2375.67 vs 2390.02. Nanda Devi Biosphere Reserve has no polygon in any open source and is stored as a coarse reference point, explicitly not a surveyed centroid. Resolving this needs WDPA registration with a non-commercial licence, or georeferencing the state gazette notification PDFs (which B6 says are dead links).

## B8 (open) Content filter can brick a session permanently on this provider
`opencode-go/qwen3.8-flash` returns 400 `provider.content-filter` / `[DataInspectionFailed] Input text data may contain inappropriate content.` on **input** text. Once the flagged text enters the conversation history every subsequent request re-sends it and fails identically, so the session cannot be resumed — retries and new user messages all die. The trigger in the earlier session was a large scraped link-list dump (piracy/NSFW/violence-adjacent link collections) read into context; a second session died after reading that session's dump file. Mitigation used for all Phase 2 agents: never read `failed-session-dump.txt` or any `fmhy*.txt`, and never retry a `DataInspectionFailed` request — trim and continue. No Phase 2 agent hit the filter.

## B9 (monitoring) Browser panel capture times out on the visual QA map
`browser.capture`, `browser.snapshot` and several `browser.inspect` selectors on `atlas-map.html` returned `The in-app browser did not respond within 20s`; `browser.inspect` on `#shown` succeeded and read `187 of 187 mapped points shown`. Static checks (`node --check`, JSON payload count) also passed. Visual verification of the rendered SVG in the chat/browser panel is therefore partial; the file itself is valid standalone HTML/JS. A full visual screenshot check remains an open verification step, not a data blocker.

## B10 (open, QA1) Geometry enrichment subagent hung on batched Overpass query
`ses_d43ce3303ffewFyafxWfHbGIWG` announced "Now let me run a batched Overpass query against the working mirrors" at 16:05:38 and produced no further assistant messages, no file writes and no `research/quality/geometry-fill-log.md` through 16:49 (44 minutes). A bounded-completion instruction was sent at 16:45; the session still reports `busy`. Exact blocker: the batched Overpass request against the mirrors does not return in this environment. No coordinates were fabricated or accepted without provenance; the original 65 blank-coordinate rows remain honestly blank and baseline geometry (187 mapped points, 0 outside bbox, 0 partial pairs) is intact. **Cheapest next action:** run a fresh, short-timeout, per-row geocoding pass (Wikidata/Wikipedia + cited source URLs first, Overpass mirrors with <=20s timeout last) over `research/quality/missing-coordinates.csv`, writing row-level provenance to `research/quality/geometry-fill-log.md`, then rerun `research/qa/qa3_curation.py --apply` and all validators to reconcile any master-file writes.
