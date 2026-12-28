# Skydiving audit - Garhwal districts (A6)

Last verified: 2026-12-28. Scope: Dehradun, Haridwar, Tehri Garhwal, Uttarkashi, Chamoli, Pauri Garhwal, Rudraprayag.
Rule applied: DECISIONS D3. A skydiving claim is recorded only as UNVERIFIED (or DISCONTINUED) with a conflict note, never as a destination.

## Verdict

**No operational civilian skydiving exists anywhere in Uttarakhand as of 2026-12-28.**

Evidence for the negative finding:

1. No dropzone, jump airstrip, tandem instructor base or skydiving aircraft was found in any of the seven Garhwal districts after 29 search queries plus direct fetches of operator and OTA pages.
2. The two Indian booking aggregators that sell "skydiving" route Uttarakhand buyers out of state: Ghumo Phiro Travel lists skydiving only at **Bachhod Airstrip, Narnaul (Haryana)** and **Manpur Air Strip, Abu Road (Rajasthan)**; Thrill Destiny books tandem jumps only with **Skyhigh India (Narnaul)**.
3. Skyhigh India, the only operator claiming USPA affiliation and DGCA-certified aircraft, lists its dropzones as **Narnaul, Haryana** and **Datana Airstrip, Ujjain (Madhya Pradesh)** - both outside Uttarakhand.
4. An Overpass query for `aeroway=airstrip` across the Uttarakhand bounding box (28.5-31.5 N, 77.0-81.5 E) returned **zero** nodes in this pass. (Airports such as Jolly Grant and Sahastradhara are `aerodrome`, and none is licensed for skydiving.)
5. Uttarakhand's known aerial sports are paragliding and boat-towed parasailing. Neither is skydiving, and neither provides a dropzone.

**Nearest licensed option:** Skyhigh India, Bachhod airstrip, Narnaul, Haryana 123021 (USPA foreign affiliate, DGCA-certified aircraft and SOPs, tandem from 10,000 ft, Rs 31,999 + GST / Rs 37,759 incl. GST with hand camera; contact info@skyhighindia.com, +91 8048794551). Secondary Skyhigh site: Datana Airstrip, Ujjain. Other Indian dropzones reported in roundups: Dhana (Madhya Pradesh), Mysuru (Karnataka), Deesa (Gujarat).

## Claim-by-claim findings

| # | Claim | Source (tier) | What the source actually shows | Status |
|---|---|---|---|---|
| 1 | "Skydiving in Rishikesh" tickets | MakeMyTrip activities page, `makemytrip.com/activities/skydiving-in-rishikesh-india.html` (7, OTA) | Products on the page are 165-ft bungee jump, 150-ft SCAD jump, zip lining and a Kunjapuri trek. The FAQ text nevertheless asserts freefall "less than a minute" and year-round jumps. No airstrip, aircraft or instructor named. | UNVERIFIED - marketing mislabel. Conflict: page title promises skydiving, page inventory sells ground-based jumps. |
| 2 | "Skydiving in Rishikesh" package | Sea Water Sports, `seawatersports.com/activities/sky-diving-in-rishikesh` (7, OTA) | Refers to a company "Skydive Rishikesh" that appears in no other source; no address, airstrip, aircraft, licence or dropzone coordinates anywhere on the page. | UNVERIFIED - reseller claim with no operating entity. Conflict: named entity untraceable. |
| 3 | Skydiving listed among Rishikesh adventures | Ghumo Phiro Travel, `ghumophirotravel.com` (7) | The site's own skydiving products are "10,000 ft Tandem Skydiving in Narnaul" (Bachhod Airstrip) and "10,000 ft Tandem Skydiving in Mount Abu" (Manpur Air Strip). Its Rishikesh product is an 117 m bungee. | Corroborating evidence for the negative finding: even this seller sends Uttarakhand buyers to Haryana and Rajasthan. |
| 4 | "Is there skydiving in Dehradun?" FAQ | Dream Adventures, `dreamadventures.in/post/paragliding-in-dehradun-maldevta` (7) | Paragliding page with an SEO FAQ about skydiving and a price question; no dropzone, aircraft or operator given. | UNVERIFIED - question exists, answer does not. |
| 5 | Skydiving price and location roundups | skydives.in, skydiveinasia.com, thrilldestiny.com, guavatrips.com (5-7) | All price guides describe Narnaul, Ujjain, Dhana, Mysuru, Deesa and Mount Abu dropzones. None names a Uttarakhand site. | Corroborating negative evidence. |
| 6 | Social roundups of Indian dropzones | Instagram summaries of "skydiving fees in India" (7) | Top spots listed as Mysuru, Pondicherry, Dhana, Deesa, Narnaul. Uttarakhand absent. | Corroborating negative evidence. |
| 7 | "India's highest bungee jump at 83 metres" at Tehri Lake | townpillar.com Tehri guide and copied listicles (7) | The 83 m platform belongs to Jumpin Heights at Mohan Chatti, Rishikesh (Dehradun). The figure has been copied onto Tehri pages. | DISATTRIBUTED - recorded as a conflict note on the Tehri water sports rows, not as a Tehri aerial activity. |
| 8 | Hot air balloon / paragliding adjacency | Mussoorie Adventure Park site, UTDB statements (4-5) | Balloon safaris described as "contemplating" (PROPOSED in master); paragliding claims lack licences. | Not skydiving. Kept separate in master as PROPOSED and UNVERIFIED records. |

No claim was found that meets the minimum evidence bar for even an UNVERIFIED operational record, so **no skydiving row in `act-garhwal.csv` carries coordinates, price, duration or operator other than the claim source**. The single master record is `ACT-DD-AIR-003` (status UNVERIFIED, curation_slot_rank 0).

## Adjacent but distinct activities (do not conflate)

- Parasailing at Tehri Lake is boat-towed over the reservoir (`ACT-TGH-WATER-005`, OPERATIONAL). It involves no freefall and no aircraft.
- Paragliding at Tehri Lake (`ACT-TGH-AIR-001`) and the Dehradun foothills claim (`ACT-DD-AIR-001`) are free-flight or claim-based records, not skydiving.
- SCAD jump and reverse bungee products sold in Rishikesh are ground/structure launches.

## What would change this verdict

A record could move from UNVERIFIED to OPERATIONAL only with: (a) a named dropzone with a mapped airstrip or landing area in Uttarakhand, (b) evidence of DGCA-approved aircraft and operator SOPs or USPA (or equivalent) affiliation, and (c) a published contact and booking channel from the operator's own site.

## Open gaps

- DGCA list of approved skydiving operators/aircraft was not directly accessible in this pass; the negative finding rests on operator self-descriptions, aggregator inventories and OSM mapping.
- MakeMyTrip and Sea Water Sports pages were reviewed as search-engine extracts; a full page fetch was not completed. If either page now names a Uttarakhand airstrip, the claim must be re-audited.
- Uttarakhand civil aerodromes (Jolly Grant, Sahastradhara, Naini Saini, Chinyalisaur, Gauchar) were not individually checked for a skydiving approval; none is advertised for skydiving by any source found.
