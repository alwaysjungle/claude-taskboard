# Gate 2: GDD place and activity inventory (version 1)

This is the deliverable of roadmap Gate 2 (`../01_roadmap.md`, version 6). It lists every place, activity, venue, sub-game, enclave loop, monster habitat, faction stronghold, boss arena, vehicle venue and Appendix C system in the current GDD that needs physical space, as `MG-nnn` rows. Anything the GDD names that needs no space also gets a row, with the reason. This gate places nothing on a grid: sites, grid references and exact footprints belong to the area gates (21 to 65) and the system gates (67 to 82). Every area named below is a Gate 1 area (`MA-nn`, Gate 1 section C). Where the GDD does not fix the area, the column says so and gives either the map's proposal, marked as such, or the open question that holds it.

## 1. Scope and method

### 1.1 Sources and versions

| Source | Version read | Use here |
| --- | --- | --- |
| Master GDD (SRC-20) | `Fortuna_Bay_Master_GDD_v2_12.pdf`, 66 pages, read with `pdftotext -layout` (poppler 24.02). Pages 1 to 43 hold sections 1 to 12 and Appendices A and B; pages 44 to 66 hold Appendix C | The inventory itself |
| GDD v2.4 text (SRC-01) | `/root/w/gdd.txt` is the v2.4 file (cover "VERSION 2.4 · CHANGELOG IN APPENDIX A", 43 pages) | Compared page by page with v2.12 |
| GDD Appendix C (SRC-18) | `gdd-notes/appendix_c_rough_concepts_v2_12.md` (C.1 to C.16), the same text as PDF pages 44 to 66 | Appendix C rows |
| DOC-04 section 19.4 (SRC-07) | Row extract `/root/w/canon/d404_rows.tsv` (rows 1 to 151), taken from the local copy `road-to-triple-a/working/doc04_revision4_2_rev197.md`. Gate 1 found 19.4 word for word the same at live rev 211. Rev 212 (Rachel's D-80, SRC-12) rewrote rows 52, 96, 119 and 126 and the parked list to "robot fights only". SRC-12's D-80 entry says the club "stays parked for Era 2 under D-67 with its pools and counts unchanged", so no era changed. The file `/root/w/canon/doc04_212.md` was checked too. Despite its name, its row 52 still has the pre-212 wording ("The Fist Club under Sunken Station Zero ... Parked as ACT-04"). So rev 212's own text was not read here, and its effect is taken from SRC-12 | The era column |
| Rachel's rulings | D-80 (the Bolt Club is robots only; its name is open, MC-05) and D-81 (dance and skate competitions are Era 2; moves can be learned from street dancers at any time, in either era), both in SRC-12 and in GDD Appendix C.5 and C.8. Also MD-01 to MD-09 (program section 7), including MD-09, "no one time events" | Era and recurrence |
| Gate 1 (passed, version 7) | FG rows, area list MA-01 to MA-33, OQ-01 to OQ-23, MC-01 to MC-06, section H | Areas, fixed facts and IDs |
| Map idea ledger (SRC-19) | Named only where Appendix C itself cites an MI idea (MI-006, MI-039, MI-040, MI-060, MI-075) or where Gate 78 will need one. No MI idea is made a GDD item here | Cross-reference only |

**Page numbers.** Program SRC-20 says page numbers are cited from v2.4. A page-by-page comparison of the v2.12 PDF with the v2.4 text shows that pages 1 to 43 fall on the same pages in both. 35 pages are identical. Eight pages (1, 5, 6, 10, 14, 15, 25 and 29) differ only by the v2.12 cover addendum and the change from "Fist Club" to "Bolt Club" (D-80), and no text moves between pages. So every page number for sections 1 to 12 below is the same in v2.4 and v2.12; the v2.12 PDF's own footers still read "v2.4 · Page n of 43". Appendix C exists only in v2.12. It is cited by section and by v2.12 PDF page: C.1 p44 to 47, C.2 p47 to 49, C.3 p49 to 51, C.4 p51 to 52, C.5 p52, C.6 p52 to 53, C.7 p53 to 55, C.8 p55 to 56, C.9 p56, C.10 p57 to 58, C.11 p59, C.12 p59 to 61, C.13 p61 to 63, C.14 p63 to 65, C.15 and C.16 p65 to 66.

Appendix D (`gdd-notes/appendix_d_era2_sandbox_content_v1.md`) is not part of GDD v2.12. It calls itself "RAW INPUT, NOT THE PRODUCT": idea session 1 of the Era 2 sandbox program, which does not enter the GDD before Gate 97. It is out of this gate's scope and is not inventoried.

### 1.2 What counts as needing space

A row is written for every named place, and for every activity, venue, sub-game, enclave loop, faction stronghold, monster habitat, boss arena and vehicle venue. Every Appendix C system that asks for a site also gets a row. Some things the GDD names need no space of their own: a rule, a character's kit, a menu system, a scene set abroad, or something that lives inside another row's space. These get a row too, with the reason in the last column, so that the sweep shows nothing was skipped. Where several small sites of one kind are spread across the city (chop shops, shoe-shine thrones, cookie tables), they share one row marked "S each".

### 1.3 Footprint classes

S under 1 ha; M 1 to 10 ha; L 10 to 100 ha; XL over 100 ha. Routes get a length instead of a class.
- A tower's class is its ground footprint, so a 40-floor tower is S.
- Underground and underwater spaces are classed by their plan area.
- A district's own fabric is XL. Gate 5's budget sizes it, not this gate.
- Route lengths and some classes are first estimates for Gate 5's budget and Gate 69's route classes. Each is marked "provisional" and may change at those gates.
- "n/a" means the row needs no space.

### 1.4 Era

Each row gives the era from DOC-04 19.4, with the 19.4 row number.
- "Era 1" means the thing stands on the Era 1 map.
- "Era 2" means it appears only above the Era 1 line (R-2).
- "Era 1 and 2" means a place that stands in Era 1 while its use, inhabitants or activity are Era 2, as the row says.
- "Not used" means 19.4 keeps the GDD item out of the story. Such a place may still stand as world where 19.4 says so. Where only the map reads it that way, the row says "map's reading", for Gate 9 to confirm.

19.4 predates Appendix C and Rachel's MD-01 activities. Those rows say "no 19.4 row" and take their era from Appendix C's header ("All of these systems are Era 2"), D-67, D-80 or D-81, naming the nearest 19.4 row where one exists. Every activity, find or appearance below is read as recurring on the world clock, never once per save (MD-09). Where the GDD words something as a single event, OQ-48 records it.

### 1.5 GDD p4's two district-3 rows (Gate 1 MF-025; section E)

GDD p4 prints the district 3 row ("3. Billionaire Cliffs (Mega-Estates)") twice. The two printings are word for word the same, except that the first lists "Gill Bates's "The Terrarium" carbon-neutral biodome" and the second does not. **This inventory follows the first printing, with the Terrarium.** The reasons:
1. GDD p22 places the Terrarium on the Cliffs ("Gill Bates (who lives completely un-chipped inside Billionaire Cliffs' The Terrarium").
2. DOC-04 19.4 row 24 keeps "Gill Bates's Terrarium" as Era 1, with pages "p4, 22", and story canon uses it (M-C3-05: "Bates seals himself inside").
3. The second printing has nothing the first lacks, so following the first drops no item and contradicts no source.

The second printing is read as a duplicate left in the layout. The Terrarium's row is MG-028.

### 1.6 Hard limits and rulings applied

- **No harm to minors.** No row puts a minor at risk. Troop 66's scouts and Section 12's "Rabbit, about 17" appear only where the GDD names them. Where GDD text could put a minor in harm, the map sites nothing that would carry it out, and the question goes to Rachel (OQ-39, OQ-40). Appendix C.1's rule "No minor anywhere near the system, as NPC, client, or worker" binds MG-198 to MG-200.
- **Stein Island.** No GDD item in sections 1 to 12 or Appendix C is on Stein Island. The GDD does not name the island; Appendix C.1 cites I-028 only for tone. No row places anything there, and nothing here shows or implies harm to a minor there.
- **Gill Bates** appears only where the GDD puts him: the Terrarium on the Cliffs (MG-028), his skybox in the Velvet Bunker (MG-053), and his company's sites (MG-022, MG-171 to MG-174). He is never on Stein Island.
- **Troop 66.** No row hurts, recruits or partners a scout. Cookie tables (MG-097) are neutral ground. Appendix C.2: "Troop 66 cannot be joined, because nobody recruits the Girl Scouts."
- **Parodies stay fictional.** Rows use the GDD's fictional names only (Gill Bates, Corbin Rook, the Peninsula Club, Uncle Slag and the rest).
- **D-80.** The robot fight club is robots only (MG-058). Its name is open (MC-05); the GDD's working name, "the Bolt Club", is used because it is the GDD's.
- **D-81.** Dance and skate competitions are Era 2; street dancers teach moves in both eras (MG-218 to MG-221).
- **D-58.** Nothing is sanitised. Rows keep the GDD's own content and names (Midget Darts, the escort corners, the prostitution rackets, organ trafficking, the Flesh Auction, the meth-cooking Winnebagos).

## 2. Inventory

Rows run in GDD order: sections 1 to 3, section 4 page by page, then sections 5 to 12, then Appendix C. "FG-nn" points to Gate 1's fixed-geography register. "OQ-nn" points either to the open questions in section 5 of this file (OQ-24 onward) or to Gate 1's (OQ-01 to OQ-23).

### 2.1 Sections 1 to 3 (pages 1 to 4)

| ID | Name | GDD page(s) | What space it needs | Footprint class | Era (19.4 row) | Area (MA-nn) or reason none |
| --- | --- | --- | --- | --- | --- | --- |
| MG-001 | The crew's back-room safe ("No Funny Money": every dollar "physically hauled back and stacked inside the crew's back-room safe") | p1, p3 | A safe room inside a base or HQ | n/a (inside a base) | Row 3: not a rule of the world but a custom of the Bond | None of its own: it sits inside the bases (MG-205 to MG-208) and the Abandoned Garage (MG-002) |
| MG-002 | The Abandoned Garage HQ, with a physical safe and a vehicle chop-shop bay | p2, p3, p4 | A disused garage with a vehicle bay, at the corner where three districts meet | S | Row 8: not used (the GDD crew's base). "The building may stand, unused", so it stands in Era 1 as an empty building | MA-01, MA-03 and MA-15 meet at it (FG-10) |
| MG-003 | The Day 10 Collision target building | p2 | A building three men infiltrate from three sides | n/a | Row 6: not used (GDD storyline) | None: the GDD has not chosen the target (Appendix B: "The shared Day-10 target is not yet locked") |
| MG-004 | Act 1 robbery targets: boutiques, trucks, trap houses; the Kingpin's "indie pill mills and meth kitchens" | p2 | Shops, truck routes, trap houses and small drug labs across the city | S each | Row 6: storyline not used; row 5: the protagonists' Act 1 loops not used. Trap houses stand in Era 1 (FG-58, row 65). Robbery as a sandbox system is Appendix C.13, Era 2 | Citywide. The robbable-store sites are MG-253; the trap houses are MG-184 |
| MG-005 | The mass-text street chaos: hot-dog vendors dealing grenades, bus drivers welding plow-blades, nurses auctioning kidneys in alleys, crossing guards running armed toll checkpoints, armed commuters | p2 | No space of its own: behaviour on existing streets | n/a | Row 78: not used (GDD storyline) | None: ambient behaviour, no site |
| MG-006 | The Mission Designed to Fail's "multi-level boss arena" | p3 | A multi-level interior fight | n/a | Row 6: not used | None: storyline not used. If it is ever built, it is the Garage (MG-002) |
| MG-007 | Supermax Island, Cellblock Zero, and its National Guard and prison defences | p3, p5; p33, p36 (the "federal Supermax" of C-Note's beats 13 and 14) | An offshore island prison with walls, cell blocks, a yard, a ferry dock, the rocks below it and a sea gate (FG-80) | L | Row 34: Era 1 | MA-22 |
| MG-008 | The CEO's private-military war and the endings (a private medical jet to Europe, strike teams on the traitor's cartel fortress) | p3, p4 | None in the city | n/a | Row 6: not used | None: abroad, or storyline not used |

### 2.2 Section 4: world topology (pages 4 to 7)

| ID | Name | GDD page(s) | What space it needs | Footprint class | Era (19.4 row) | Area (MA-nn) or reason none |
| --- | --- | --- | --- | --- | --- | --- |
| MG-009 | Old Downtown: soot-stained Gothic skyscrapers, gargoyles and steam vents "wrapping directly around gated old-money brownstone enclaves" | p4 | District fabric: tower canyons around gated brownstone blocks | XL (district; Gate 5) | Row 7: Era 1 | MA-01 |
| MG-010 | The National Guard Armory | p4 | An armory building with a drill yard and a vehicle park | M | Row 9: Era 1 | MA-01 |
| MG-011 | The Haunted Victorian Mansions | p4, p13 | A cluster of Victorian mansions | M | Row 10: Era 1 and 2 (the houses are world; the hauntings are Era 2) | MA-01 |
| MG-012 | The bricked-up subway DARPA Portal Ring | p4 | A reserved volume on the old line beyond the L1 seal | Not sized (not placed) | Row 11: Era 2, rumour (PG-03.L1) | MA-25 under MA-01. Not placed until story Gate 94 (Gate 1 OQ-12; FG-51) |
| MG-013 | New Downtown: blinding white marble, glass supertowers, private checkpoints | p4 | District fabric: supertowers, marble plazas, gated entries | XL (district; Gate 5) | Row 12: Era 1 | MA-03 |
| MG-014 | New Downtown's elevated monorails | p4 | An elevated line with stations | Route, about 6 to 10 km (provisional; Gate 16) | Row 12: Era 1 | MA-03. Whether it runs beyond New Downtown is Gate 16's to decide |
| MG-015 | Luxury blimp masts | p4, p13 | Mooring masts on tower roofs or a plaza | S each | Row 12: Era 1 (the masts). Blimp play is MG-130 (row 106, Era 2) | MA-03 |
| MG-016 | Private checkpoints | p4 | Gated road and plaza entries | S each | Row 12: Era 1 | MA-03 (Gate 26) |
| MG-017 | The Central Reserve mega-vaults | p4; p19 ("Central Bank Vault Doors" as mech hull parts) | An underground vault complex under New Downtown | M (underground) | Row 13: Era 1 | MA-03 above, MA-25 below (FG-42) |
| MG-018 | The Kuro-Kai corporate towers | p4, p7 | A cluster of corporate towers on New Downtown's high side | M | Row 14: Era 1 | MA-03 (FG-110) |
| MG-019 | The Peninsula Club assassin hotel | p4, p9 | A tower of at least forty floors with a car elevator and a harbour view (FG-45, FG-113) | S (tower) | Rows 15 and 92: Era 1 | MA-03 |
| MG-020 | The Bates Foundation & Cash-Prize Pavilion and its plaza, with the 24/7 Brain-Link volunteer line, the calibration booths and the trapdoors | p4, p22, p24 | A pavilion on a plaza that every New Downtown job crosses (FG-43). In Era 2 it adds a queue line, booths and trapdoors to the tube (MG-162) | M | Row 16: Era 1 and 2 (the pavilion is world; the Brain-Link line, and so the booths and trapdoors, are Era 2) | MA-03 |
| MG-021 | Purchasable supertower penthouses and the High-Rise "Hall of Exploits" (wingsuit glass drop-hatches, blimp moorings, human cannons, trophy mounts, the floor-to-ceiling sneaker wall) | p4, p12, p13 | The top floors of New Downtown supertowers, with roof hatches and blimp moorings | S (per tower) | Row 17 (penthouses), row 114 (Hall of Exploits), row 110 (sneaker wall): Era 2. The towers stand in Era 1 | MA-03. See also the skyscraper plots (MG-208) |
| MG-022 | The unlisted Floor 13 robotics vault | p4 | A floor of the Bates headquarters tower, reached by a street-level door marked "13" (FG-43, FG-123) | S (inside a tower) | Row 18: Era 2, rumour (PG-03.L2) | MA-03 |
| MG-023 | Billionaire Cliffs: walled coastal compounds with private forests, helipads and radar domes | p4 (first district-3 row) | District fabric: walled estates on the hill's coast | XL (district; Gate 5) | Row 19: Era 1 | MA-06 |
| MG-024 | Lethal laser perimeters | p4 | Lines along the compound walls | Length: the compound perimeters (Gate 32) | Row 20: Era 2 (in Era 1 the Cliffs are guarded by men, dogs, and Bates's robots and drones) | MA-06 |
| MG-025 | Masked Illuminati ritual lodges | p4 | Lodge buildings in their grounds | M | Row 21: Era 1 (the lodges stand; the rites are rumour and have no effect) | MA-06 |
| MG-026 | The Tony Stark-parody cliffside tech lab (stealable prototype gear) | p4 | A lab compound on the cliff, its gate carrying the L3 seal (FG-41) | M | Row 22: Era 1 and 2 (the lab stands, closed; its prototypes are Era 2) | MA-06 |
| MG-027 | The Continuity Doomsday Bunker | p4 | A bunker, mostly underground | M | Row 23: Era 1 | MA-06 |
| MG-028 | Gill Bates's "The Terrarium" carbon-neutral biodome | p4 (first district-3 row only; section 1.5), p22 | A biodome on a walled estate | M | Row 24: Era 1 | MA-06 |
| MG-029 | Rookwood Manor, Corbin Rook's estate "blanketed in 10,000 screaming crows", with his walk-in closet (p12) | p4, p12, p13 | A large estate with grounds and outbuildings | L | Row 25: Era 1 | MA-06 |
| MG-030 | Rookwood Manor's permanent localized raincloud "right beside sunny mansions" | p4 | No ground of its own: a weather volume over MG-029 | n/a | Row 26: Era 2 (ordinary weather in Era 1) | MA-06, over MG-029 |
| MG-031 | Paradise Strip: palm-lined neon boulevards, topless white-sand beaches, tiki lounges, midnight bonfires | p5 | District fabric and a long beach | XL (district); the beach about 3 to 5 km long (provisional) | Row 27: Era 1 | MA-08 |
| MG-032 | VIP nightclubs and strip lounges | p5 | Club buildings on the Strip | S each | Row 27: Era 1 | MA-08 |
| MG-033 | The Rigged Palazzo mob casino, its count room and the whale table above it | p5, p9 | A casino resort | M | Rows 28 and 94: Era 1 | MA-08 (FG-52, FG-99) |
| MG-034 | The Coastal Air Force Base | p5; p19 ("Paradise VTOL Jet Boosters") | Runways, hangars, aprons and a fenced perimeter | XL | Row 29: Era 1 | MA-09 (inside MA-08) |
| MG-035 | Hangar 18-B and its reverse-engineered saucer | p5 | A hangar on the base | S | Row 30: Era 2 (the saucer; rumour, PG-03.L4). That the hangar building stands in Era 1 is the map's reading | MA-09 |
| MG-036 | Docks & Trench: rusted container cranes, fish markets, "Naval destroyer piers dropping straight into black pelagic ocean water"; Pier 7 | p5, p27 | District fabric: quays, crane yards, markets, deep-water naval piers | XL (district; Gate 5) | Row 31: Era 1 | MA-12. The crane yard and naval piers are at Little Italy's end, MA-14 (Gate 1 B6 item 6) |
| MG-037 | The Kingpin's Ocean Crate spawn ("washed ashore at Fortuna Bay's docks") | p2, p5 | A spot on the shore | n/a | Row 32: not used | None: a GDD beat the story does not use |
| MG-038 | Sub-Pen 09 drydock and its naval fission core | p5, p18 | A covered submarine drydock | M | Row 33: Era 1 and 2 (the drydock is world; its core belongs to Project TOMORROW, Era 2) | MA-12 |
| MG-039 | Vanishing billionaire Ghost Yachts | p5 | No ground: sightings on open water | n/a | Row 35: Era 2, rumour (PG-03.L5) | MA-24 (water; recurring sightings, MD-09) |
| MG-040 | The Megalodon's and the Movie Kraken's grounds: the Deep Trench and the Maelstrom | p5, p11 | Open ocean over the Trench (over 3,000 m deep, FG-24) and a whirlpool ground | XL (water) | Row 36: Era 2 (the monsters; rumour, PG-03.L5). The Trench and the Maelstrom stand as places in Era 1 (FG-87) | MA-24, with MA-26 below |
| MG-041 | Overgrown Reserve: manicured park gates "giving way 200 yards in to dense, fog-choked redwood switchbacks that kill GPS/minimap HUDs" | p5 | District fabric: a formal park front and deep redwood switchbacks | XL (district; Gate 5) | Row 37: Era 1 | MA-17 (FG-20) |
| MG-042 | The LARPers' sheet-metal castle | p5 | A castle compound in the woods, reached past the Trailer Park's mud pits (FG-118) | M | Row 38: Era 1 | MA-17 |
| MG-043 | Owl Grove and its 2 AM billionaire effigy rituals | p5; p19 ("Owl Grove Lead-Gold Plates") | A grove clearing with an effigy | M | Row 39: Era 1 (as row 21: rumour, no effect) | MA-17 |
| MG-044 | The midnight Mafia grave-diggers' burial ground | p5 | A burial spot in the woods | S | Row 40: Era 1 | MA-17 |
| MG-045 | The cursed woods shrine | p5, p13 | A shrine in the woods | S | Row 41: Era 2, rumour (PG-03.L8). What, if anything, stands here in Era 1 is Gate 9's to decide | MA-17 |
| MG-046 | The fake-boulder genetics hatch | p5 | A disguised hatch over a lab below | S | Row 42: Era 2, rumour (PG-03.L8) | MA-17 |
| MG-047 | The escaped government Velociraptor's hunting ground (tall grass, redwoods) | p5, p10 | Open grass and woods for it to flank in | L | Row 42 (the raptor) and row 100 (its hunt): Era 2 | MA-17 |
| MG-048 | Sector 51 Outskirts: scorched blast craters, radar domes, limestone quarry tunnels, arid scrubland mesas behind the mountains | p5 | District fabric: test range, mesas, desert | XL (district; Gate 5) | Row 43: Era 1 ("a test range is grounded") | MA-20 |
| MG-049 | The limestone quarry tunnels (the Cave Emirate's) | p5, p8 | A quarry with a tunnel network | Route, about 2 to 4 km of tunnel (provisional), plus a quarry pit (M) | Row 43: Era 1; the Cave Emirate is row 83, Era 1 | MA-20, with MA-25 below |
| MG-050 | The 4th Reich Bell-UFO crater (and its Wunderwaffe Bell isotope core site) | p5, p8, p18 | An impact crater with the bronze Bell | L | Row 44: Era 2 (PG-03.L8) | MA-20 |
| MG-051 | The Men In Suits' containment hangar | p5, p9 | A hangar compound | M | Row 45: Era 2 (PG-03.L8) | MA-20 (FG-61) |
| MG-052 | The Lab Coat Cabal's condemned observatory | p5, p8 | An observatory on high ground | M | Rows 46 and 84: Era 2 (PG-03.L8); not on the Era 1 map (FG-73) | MA-20 |
| MG-053 | The Velvet Bunker: Citizen Strike's underground stadium, with its mainstage, VIP skyboxes (Gill Bates's among them), contender booths, poverty pods and the Flesh Auction | p5, p14, p22 to p24 | An underground stadium complex | L (underground) | Rows 47 and 123: Era 2 | MA-20 above, MA-25 below (FG-70) |
| MG-054 | The Crater Graboids' ground | p5, p11, p20 | Soft-floored craters and desert flats where the worms hunt by vibration | L | Rows 48 and 105: Era 2 (rumour; PG-03.L8) | MA-20 |
| MG-055 | Smoking circles of 1980s meth-cooking Winnebagos | p5 | Camper circles on the mesas | M | Row 49: Era 1 | MA-20 |
| MG-056 | The Iron Cradle: 1880s brick tenements, active blast foundries, 80-foot car canyons, cantilevered Boeing 747 skybridges, sunken cobblestone viaducts, cast-iron rail trestles, airliner-fuselage and tugboat-wheelhouse apartments and weld-bazaars; a zero-cop sanctuary | p5 | District fabric with stacked layers, and canyons that "lock out standard police cruisers" | XL (district; Gate 5) | Row 50: Era 1 | MA-15 (FG-28, FG-65) |
| MG-057 | The Cradle Death Race street circuits: pneumatic sirens, viaduct blast doors, cobblestone "Kill-Plates" (Sword, Shield, Skull: girder spikes, molten foundry slag pours, swinging wrecking balls) | p5, p6, p14, p20 | Closed live-street circuits through the Cradle, with blast-door closures and trap points | Routes, about 3 to 6 km per circuit (provisional; Gate 69) | Rows 51 and 121: Era 2. "Its streets stand in Era 1 with no race" | MA-15 |
| MG-058 | The Bolt Club (robot fights only, D-80; name open, MC-05): a buried 1892 commuter train under Sunken Station Zero, entered by punching the doorman robot; one bot per side, with the pilot's booth in the next car | p1 (v2.12 addendum), p5, p6, p10, p14, p15, p25; Appendix C.5 | At least two buried subway cars and their access from the station | S | Rows 52, 96, 119 and 126: Era 2 (rev 212 makes them robot fights only; era unchanged, SRC-12 D-80) | MA-25 under MA-15 (FG-68) |
| MG-059 | Sunken Station Zero itself | p6, p10, p15 | A sunken station and its platforms | M (part underground) | No row of its own: row 52 parks the club, not the station. That the station stands in Era 1 is the map's reading (FG-68) | MA-15 and MA-25 |
| MG-060 | The Smelter Pit Robot Arena inside Boiler #4: mech builds, on-foot cybernetic cage fights, "fistfight 10-foot robots on foot" | p5, p6, p11, p14, p15 | An arena inside a foundry boiler hall, with room for a crowd and a broadcast | M | Rows 53, 108 and 119: Era 2. That Boiler 4 stands as a foundry building in Era 1 is the map's reading | MA-15 (FG-69) |
| MG-061 | "Constitutional Joe's" Frankenstein Chop Shops and the Iron Cradle weld bays | p5, p6, p19, p20 | Garages with weld bays | S each | Row 54: Era 1 and 2 (the chop shops are world; welding war-rigs is Era 2) | MA-15 |
| MG-062 | The Goldfinger Car Crusher (calling-card cubes; the Welchers' cars are dragged to it) | p5, p6, p18 | A crusher in a scrapyard | S | Row 55: Era 1 as scrapyard machinery; its playable uses are Era 2 | MA-33 (inside MA-15) |
| MG-063 | The playable 100-ft Electromagnet Freeway Crane | p5, p6 | A magnet crane on the Cradle's freeway edge | S | Row 55: Era 1 as machinery; playable in Era 2 | MA-15, on its freeway edge (FG-69; Gate 13) |
| MG-064 | Brick-Top's Starved Hog Pen | p5, p6 | A hog pen | S | Row 56: Era 1 | MA-15 |
| MG-065 | The self-healing possessed 1958 coupe "Ruby" | p5, p6 | None: a car | n/a | Row 57: Era 2 (PG-03.L7) | None: a vehicle that roams the Cradle |
| MG-066 | The hydraulic-jawed cyber-Rottweiler "Chopper" | p5, p6; p23 (a killstreak drop) | None: an animal | n/a | Row 58: Era 2 (PG-03.L7) | None: it roams the Cradle |
| MG-067 | The brain-damaged 45-ft Cold-War Giant Robot | p5, p6 | A spot where it lies and lurches | S | Row 59: Era 2 (PG-03.L7) | MA-15 |
| MG-068 | The Pinto Car-Trebuchet | p6 | A launch pad with a throw lane | S | Row 59: Era 2 (parked with the sandbox) | MA-15 (MA-33 proposed) |
| MG-069 | The Integrated Scrapyard Hubs: the junkyard | p6 | A scrapyard with stacks, a crane and the crusher | L | Row 50 (the Cradle) and row 55 (machinery): Era 1 | MA-33 |
| MG-070 | Subterranean brick catacombs and bank flood-tubes beneath the streets | p5 | Tunnel networks under the old districts, including the M-C3-02 exit (FG-116) | Routes, about 5 to 10 km in all (provisional; Gate 8) | Row 60: Era 1 (the tunnels are world; what lives in them is Era 2) | MA-25 under MA-01 and MA-03 |
| MG-071 | The high-pressure abyssal seabed, reached by diving suits and mini-subs | p5 | Deep seabed with real depth (MD-01) | XL (seabed) | Row 60: Era 1 and 2 (the seabed is world; what lives there is Era 2) | MA-26 (FG-95) |
| MG-072 | The Main Sewer Sanctum of the Teenage Mutant Toads and the Plague Sensei (with the city air vents he hunts through) | p5, p10 | A large sewer chamber with vent runs to the surface | M (underground) | Rows 61 and 100: Era 2 (rumour, PG-03.L1) | MA-25 (L1, under MA-01) |
| MG-073 | The Flooded Drain Canals of the 35-ft Albino Sewer Croc | p5, p11 | Flooded drainage tunnels wide enough for it to death-roll a car | Route, about 2 to 3 km (provisional) | Rows 62 and 100: Era 2 (rumour, PG-03.L1). The canals stand as places in Era 1 (FG-87) | MA-25 (L1) |
| MG-074 | "100% Unenterable" crystal-domed Atlantis | p5, p11 | A dome on the seabed | L | Row 63: Era 2 (PG-03.L5) | MA-26 (whether it has an entry hatch: OQ-33) |
| MG-075 | Barnacle Davey's sunken pirate galleon "right next door", and the seabed dice-and-cutlass duel ground outside Atlantis | p5, p11 | A wreck beside the dome and an open seabed duel ground | S | Rows 63 and 109: Era 2 | MA-26 (FG-75) |
| MG-076 | Latin Town: pastel Art Deco villas, salsa alleys, clay roofs and canals | p6, p10 | Enclave fabric on the Marina, with canals | L | Row 64: Era 1 | MA-10 |
| MG-077 | Latin Town's crime-lord loop: the mahogany-desk villa with its grand staircase, the courtyard with the leashed Bengal tiger, cigarette-boat drop points, the Act 4 throne room | p6 | A villa with a courtyard; drop points on the water | M (villa); drop points S each | Row 71: Era 2 (parked; the tiger goes with the safari) | MA-10 |
| MG-078 | The Hood ("Rich Ghetto"): crumbling brick projects beside 26-inch gold-rim shops and velvet lounges | p6, p12, p16 | Enclave fabric inside Old Downtown | L | Row 65: Era 1 | MA-02 (FG-104) |
| MG-079 | The Hood's loop: hydraulic pimpmobile bouncing, colour-coding a street gang, high-end escort corners, alley dice games, the throne room | p6 | Corners, alleys, a cruising strip, a throne room | S each; the strip is a route (see MG-198) | Row 71: Era 2 (the escort corners also fall under row 151) | MA-02 |
| MG-080 | Little Italy: cobblestone rowhouses, espresso patios, meat-hook butcher backrooms | p6 | Enclave fabric on the docks and harbour | L | Row 66: Era 1 | MA-14 |
| MG-081 | Little Italy's loop: the reserved sidewalk espresso table, dock-union skim collections, hijacked suit-and-liquor truck routes, barber chairs, "harbor cement shoes", the throne room | p6 | A sidewalk court, a barbershop, a truck road, a harbour edge | S each | Row 71: Era 2 | MA-14 (MI-040's Espresso Court is the map's proposal) |
| MG-082 | Little Okinawa: sea-sprayed shrines, Shisa clay roofs, lantern izakayas, karate dojos | p7 | Enclave fabric on the coastal bluff | L | Row 67: Era 1 | MA-07 (FG-17, FG-89) |
| MG-083 | Little Okinawa's loop: pachinko parlors, shamisen hostess bars, rain-soaked courtyard duel grounds (katana, bare-knuckle karate), irezumi tattooing, the throne room | p7 | Parlours, bars, a courtyard, a tattoo studio | S each | Row 71: Era 2. That the parlours and bars stand as buildings in Era 1 is the map's reading | MA-07 |
| MG-084 | Chinatown: vertical neon signs, wet markets, firework warehouses, smoky mahjong cages | p7 | Enclave fabric in the canyon between Old and New Downtown | L | Row 68: Era 1 | MA-05 (FG-11; the Red Lotus warehouse, FG-101) |
| MG-085 | Chinatown's loop: night markets to extort, teahouses, 40-man meat-cleaver alley brawls, the herbalist (combat tonics; the tiger-pelt payout, p10), the throne room | p7, p10 | Market streets, teahouses, alleys, a herbal shop | S each | Row 71: Era 2 | MA-05 |
| MG-086 | The Powderkeg Quarter: a "Bullet-chewed avenue splitting The Chosenites directly across from The Cave Emirate" | p7 | One avenue, with a garment-district side and a Diamond District side | Route, about 1 to 2 km (provisional) | Row 69: Era 1 | MA-16, between MA-27 and MA-28 (FG-18) |
| MG-087 | The Powderkeg's loop: cross-street smuggling tunnels under rival neighbours, RC car trap streets, federal raids, the throne room | p7 | Tunnels under the avenue | Routes, under 1 km each (provisional) | Row 71: Era 2. The tunnels stand as places in Era 1 (FG-67; row 60) | MA-16, with MA-25 below |
| MG-088 | The Makeshift Trailer Park: squatted double-wides, blue tarps, mud pits, "deep in the Central Park woods" | p7, p27 to p30 | A trailer settlement in the woods, with one lane out (FG-124) and a creek landing (FG-125) | M | Row 70: Era 1 | MA-18 (inside MA-17) |
| MG-089 | The Trailer Park's loop: the roof-mounted lawn-chair throne, mud-bogging ATV park trails, the feral-hog lasso ground, 190-proof radiator moonshine stills (p24), the armour-plated Pet Grizzly | p7, p24 | Trails and open woods for the hogs; stills | Trails about 3 to 5 km (provisional); the hog ground L | Row 71: Era 2 | MA-18, with trails into MA-17 |
| MG-090 | Genre-switching dress codes and seamless cross-enclave travel ("zero enclaves are walled off by loading screens") | p7 | None: a rule | n/a | Row 72: Era 2 (dress codes). The no-loading-screen rule binds both eras (FG-103) | None: a map-wide rule (Gate 97) |

### 2.3 Section 5: factions and crews (pages 7 to 10)

| ID | Name | GDD page(s) | What space it needs | Footprint class | Era (19.4 row) | Area (MA-nn) or reason none |
| --- | --- | --- | --- | --- | --- | --- |
| MG-091 | The Castellano Commission: Little Italy and port union bosses, construction rackets | p7 | A union hall by the cranes, and the house's ground | S (hall); the ground is MG-080 | Row 75: Era 1 | MA-14 (FG-100, FG-122) |
| MG-092 | The Volkov Bratva: "Ex-KGB meatpacking butchers running heavy arms and freighters" | p7; p24 (a Russian cargo ship at Pier 04) | The Volkov meatpacking plant, an arms store, a freighter berth | M | Row 75: Era 1 | MA-13. Where Russia sits is Gate 1 OQ-01 (FG-55, FG-57) |
| MG-093 | The Kuro-Kai Syndicate: corporate skyscraper and Little Okinawa patriarchs | p7 | No new space: its towers and its enclave | n/a | Row 75: Era 1 | None of its own: MG-018 and MG-082 |
| MG-094 | The Red Lotus Triads: wet-market rackets, firework smuggling, hit squads | p8 | A firework warehouse separate from the L6 godown (FG-101), and a barge waterfront (FG-122) | S | Row 75: Era 1 | MA-05 |
| MG-095 | Cártel del Eclipse: Latin Town narco-emperors, armoured convoys, submarines, diplomatic immunity | p8 | A hidden berth for narco-subs (SEA-22) and a convoy yard | S each | Row 75: Era 1 | MA-10 |
| MG-096 | The Sovereign Crown: the Rich Ghetto and housing-project coalition "taxing every block, pimpmobile strip, and corner crew" | p8 | Its council seat and corners in the Hood | S (council); the ground is MG-078 | Row 75: Era 1 | MA-02 (Gate 25) |
| MG-097 | Troop 66 cookie tables and the Sacred Cookie Truce ("a four-block alliance of every rival gang") | p8; Appendix C.2, C.4, C.13 | A folding table on a sidewalk, with clear ground around it; neutral ground that never escalates | S each | Row 76: Era 1. Row 77 (the troop's arsenal): Era 1 and 2. Whether the troop appears before the turn is story Gate 10's ruling 8 | Citywide (Gate 80). No site puts a scout at risk (program R-8) |
| MG-098 | The 4th Reich Chrononauts, who drop out of portals in the bronze Die Glocke Bell UFO | p8 | The GDD gives no fixed portal site; their Bell is at MG-050 | n/a | Row 79: Era 2 (PG-03.L8) | MA-20 (MG-050) |
| MG-099 | BlackStone Asset Group: foreclosing on neighbourhoods mid-gunfight with armoured BearCats | p8 | A depot and repossession lots | M each | Row 80: Era 1 | The lots are on the Iron Cradle's edge (FG-88); the depot is unplaced (Gate 1 OQ-03) |
| MG-100 | The Chosen Ones: Diamond District heavies, armoured Matzah vans, uncut diamonds and vault bullion | p7, p8 | Their side of the Powderkeg avenue and the Diamond District's vaults | S (vaults); the district is MA-28 | Row 81: Era 1 | MA-28 and MA-16 |
| MG-101 | The Black Cats: "locking down avenues from tenement rooftops"; neighbourhood cash vaults; raided police armories | p8 | A rooftop network over a tenement avenue | Route, about 1 km of rooftops (provisional) | Row 82: Era 1 | Open: the GDD names no area (OQ-27) |
| MG-102 | The White Hoods: the swamp sawmill | p8 | A sawmill on a swamp | M | Row 83: Era 1 | Open (OQ-28). Roadmap Gate 55 proposes MA-17 |
| MG-103 | The Cave Emirate: quarry-tunnel insurgents with camcorder studios | p7, p8 | The quarry tunnels (MG-049) and their side of the Powderkeg | n/a (inside MG-049 and MG-086) | Row 83: Era 1 | MA-20 and MA-16 |
| MG-104 | The Lab Coat Cabal: freeze-rays and armoured chimps "from a condemned observatory" | p8 | The observatory (MG-052) | n/a (inside MG-052) | Row 84: Era 2 | MA-20 |
| MG-105 | Purse-Head Moms ("luxury mall drops") and Las Tóxicas ("VIP-club sirens running motel honey-traps") | p9 | A luxury mall; VIP clubs; motels | M (mall); S each (clubs, motels) | Row 85: Era 1 | The mall is open (OQ-31); the clubs are in MA-08 (MG-032); motels are citywide |
| MG-106 | The Copper Tweakers: chasing cars with stolen AC units, "sawing live grid transformers" | p9 | Electrical substations and transformer yards | S each | Row 86: Era 1 | Citywide (Gate 14); their Winnebagos are MG-055 |
| MG-107 | Boomers (armoured golf carts, M1 Garands, the HOA watch captain, p12), LARPers (park cosplayers), AntiFun (oat-milk smoke bombs "at parades") | p9, p12 | The Boomers' home ground; a parade route | Parade route about 2 km (provisional) | Row 87: Era 1 | The Boomers' ground is open (OQ-29); the LARPers are MG-042; the parade route is citywide (Gate 14; recurring, MD-09) |
| MG-108 | Rugpull Boyz (robbing "physical gold shops on scooters") and Alpha Swole ("hurling 90-lb dumbbells through jewelry glass on livestream") | p9 | Gold shops and jewellers | S each | Row 88: Era 1 | Citywide; these shops are among the robbable stores (MG-253) |
| MG-109 | Hype Row, and the Deadstock Cartel "fortified along Hype Row (Rich Ghetto/Chinatown/New Downtown border)" | p9, p12 | A sneaker-trade strip on three borders, with boutiques | Route, about 1 km (provisional) | Rows 74 and 89: Era 1 | MA-04 (FG-13) |
| MG-110 | The two-wheel gangs: Iron Hogs MC, Redline Crotch-Rockets, the Manbun E-Bike Gang | p9 | A clubhouse for the Iron Hogs | S | Row 90: Era 1 (the other two "ride with the racing crews") | The Iron Hogs' clubhouse is story canon's, on the Beltway run (FG-32; Gate 13). The other two have no site of their own |
| MG-111 | The highway battle crews: 2 Fast 2 Familia (harpooning moving 18-wheelers), Blown-V8 Wreckers, Touge Drift Kings ("cliffside switchback trappers"), Baja Trophy Raiders ("median-vaulting desert trucks") | p9, p18 | Highways with truck traffic, a cliffside touge, desert tracks | Routes (Gates 13, 19, 69) | Row 91: Era 1 | Highways (Gate 13); the touge in MA-07 (FG-86); the desert in MA-20 |
| MG-112 | The Peninsula Club as a faction ("chocolate-foil gold coins for dry cleaning", contract killers, body-disposal crews) | p9 | Its hotel (MG-019) | n/a | Row 92: as row 15, Era 1 | MA-03 (MG-019) |
| MG-113 | The Men In Suits and the Disguised Aliens: aliens on sidewalks in "Fellow Human" outfits, agents in unmarked Crown Vics | p9 | None of their own beyond the containment hangar | n/a | Row 93: Era 2 (PG-03.L8) | None: they roam; their site is MG-051 |
| MG-114 | The Rigged Palazzo and the Velvet Syndicate: laundering and "luxury port smuggling" | p9 | The casino (MG-033) and a port berth | n/a | Row 94: Era 1 | MA-08; the berth at the Docks or the Marina (Gate 17) |
| MG-115 | The Loose Cannon Precinct | p9 | A precinct house | S | Row 95: Era 1 | Open: the GDD names no area (Gate 74) |
| MG-116 | The F.B.P.D.'s precincts and the city's jails ("every jail across Fortuna Bay is opened", p36) | p25, p30, p31, p33, p36 | Precinct houses and jails | S each | Row 148: Era 1 | Citywide (Gates 65 and 74); none in the zero-cop Iron Cradle (FG-28) |

### 2.4 Section 6: Big Game Monster Safari (pages 10 and 11)

The habitat rows for the Velociraptor (MG-047), the Mutant Toads (MG-072), the Albino Sewer Croc (MG-073), the Megalodon and the Kraken (MG-040) and the Crater Graboids (MG-054) are in section 2.2.

| ID | Name | GDD page(s) | What space it needs | Footprint class | Era (19.4 row) | Area (MA-nn) or reason none |
| --- | --- | --- | --- | --- | --- | --- |
| MG-117 | The Poacher's Butcher Shop "behind a Little Italy meat locker" (elephant rifles, explosive harpoons, silver buckshot, sonar buoys, shock nets), with the taxidermist in its back room (C.14) and its hobby-store stock (C.10) | p10; Appendix C.10 (p58), C.14 (p64) | A shop behind a meat locker, a taxidermy room, and a loading bay big enough for hauled carcasses | S | Row 100: Era 2 (parked) | MA-14 (FG-72). C.10 gives "Cold Row, Docks (MI-006, MA-12)": see OQ-34 |
| MG-118 | Harbor Bayou & Ravines: the Giant Movie Anaconda's ground (it is fast enough to outrun speedboats) | p10; Appendix C.14 | A wetland bayou with channels a speedboat can run, and ravines | L | Row 101: Era 2 (PG-03.L5). The bayou and ravines stand in Era 1 (FG-86) | Open: no Gate 1 area holds a bayou (OQ-24) |
| MG-119 | Latin Town Roofs & Canals: the Man-Eating Bengal Tiger "pouncing silently off clay villas into convertibles" | p10 | Roofs and canals inside Latin Town | n/a (inside MG-076) | Row 102: Era 2 (PG-03.L4) | MA-10 |
| MG-120 | Old Downtown Drains: the Evil Killer Clown "Penny-Dreadful" (storm-grate ambushes, a cistern) | p10 | Storm drains with grates to the street, and a cistern chamber | Route, about 2 km, with a cistern (S) (provisional) | Row 103: Era 2 (PG-03.L1). The drains stand in Era 1 (FG-114) | MA-25 under MA-01 |
| MG-121 | Gothic Belfries: the Giant Vampire Bat "The Nosferatu" (it snatches gunmen off roofs) | p10 | Several belfries, with roofs between them | S each | Row 104: Era 2 (PG-03.L1). The belfries stand in Era 1 | MA-01 |
| MG-122 | The Concrete Trophy-Hunter (an alien hunter with optical camo, in a New Downtown heatwave) | p11 | Tower rooftops and plazas in a heatwave | n/a (inside MG-013) | Row 105: Era 2 (PG-03.L2) | MA-03 |
| MG-123 | The Trillionaire Wolfman (silver buckshot; a full moon, C.14) | p11; Appendix C.14 | A hunting ground, which the GDD does not name | Not sized | Row 105: Era 2 (PG-03.L3) | MA-06, from row 105's pool L3; the ground is open (OQ-42) |
| MG-124 | The Scrapyard Blob (killed with a liquid-nitrogen cannon) | p11; Appendix C.14 | Room in the scrapyard | n/a (inside MG-069) | Row 105: Era 2 (PG-03.L7) | MA-33 |
| MG-125 | The Billionaire Cliffs fighting pits (live capture "yields triple cash") | p10; Appendix C.14 | Pits with spectator galleries and cages | M | Row 100: Era 2 | MA-06 (FG-114) |
| MG-126 | Physical corpse hauling: carcasses strapped on car hoods, flatbed semis with chains, the Megalodon "towed into harbor cranes behind a boat" while pirates and the Men In Suits try to hijack the catch | p10; Appendix C.14 | Haul routes from every ground to the shop, and a harbour crane berth | Routes (Gate 71) | Row 100: Era 2 | Citywide, to MG-117 and to the cranes at Little Italy's end (MA-14) |
| MG-127 | Live monsters chained "inside their own Garage/Penthouse compound to maul safe-raiders" | p10; Appendix C.14 | Room in a player base | n/a (inside a base) | Row 100: Era 2 | None of its own: the bases (MG-205 to MG-208) |

### 2.5 Section 7: sandbox systems, traversal and escalation (pages 11 to 13)

| ID | Name | GDD page(s) | What space it needs | Footprint class | Era (19.4 row) | Area (MA-nn) or reason none |
| --- | --- | --- | --- | --- | --- | --- |
| MG-128 | "Hijack military jetpacks" | p11 | A place where jetpacks are kept, to be stolen | S | Row 106: Era 2 | Open: the GDD names none (OQ-49). The Air Force Base (MG-034) and the Armory (MG-010) are the obvious candidates |
| MG-129 | Squirrel wingsuits threading skyscrapers, and the penthouse glass drop-hatches they start from | p11, p13 | Launch points on towers, and lines from them to landing zones | Routes, about 1 to 3 km each (provisional; Gate 73) | Row 106: Era 2 | MA-03 and MA-01 |
| MG-130 | Floating poker blimps (AIR-22 in C.7) | p11; Appendix C.7 | Flight routes and moorings (MG-015) | Routes (Gate 73) | Row 106: Era 2 | Over MA-03 and the city |
| MG-131 | The Traveling Circus and its Human Cannon ("launch yourself three districts away through a penthouse skylight"); the circus wagons also carry roaming skins (p13) | p11, p13 | A circus lot where the tents pitch, and a firing line to a landing on a tower | M (lot); a launch line three districts long | Row 106: Era 2 | Open: the GDD gives no lot. A travelling circus implies lots that change on the world clock (OQ-32; MD-09) |
| MG-132 | Cosplay transformations ("Wear the Moveset": Cat Ears & Paws, Full Knight Plate, the Dark Stalker knockoff suit) | p11 | None: costumes | n/a | Row 107: Era 2 | None: worn gear, and no source site is named |
| MG-133 | Ripperdoc chrome at "underground clinics"; back-alley clinics that treat sub-game injuries (p14); clinic dumpsters that yield pink-soap demolition putty (p10) | p10, p11, p14; Appendix C.6, C.10 (Chrome & Co.) | Small hidden clinics | S each | Row 108: Era 2 (Ripperdoc); row 119 (the injuries); row 96 (the putty, parked with the club) | Several, unplaced (OQ-50); one is Chrome & Co. in MA-05 (MG-234) |
| MG-134 | Kuthulu: "unite eldritch idols off the harbor pier to summon skyscraper-sized Kuthulu", fought in "the storm waves amidst a waterfront war against the Navy and Time-Nazis"; its carcass is hauled onto the pier | p11, p19, p20; Appendix C.14 | The harbour pier, open bay water for a kaiju fight, and a waterfront battle line | L (water), plus the pier (S) | Rows 109 and 122: Era 2. The pier stands in Era 1 (FG-74) | MA-30, off the pier on MA-12 (Gate 61 sites the storm arena) |
| MG-135 | Big-game marlin fishing (and the migrating marlin jaws, p13) | p11, p13 | Offshore fishing grounds | L (water) | Row 151: Era 2 (parked as a sandbox system) | MA-24 (Gate 61) |
| MG-136 | Section 7's sandbox list: "street vice, prostitution rackets, pink-slip racing, human/organ trafficking ... paramilitary terrorism and cosmic rituals" | p11 | No space of its own: these run in existing places (the rituals at MG-025 and MG-043; the rackets at MG-198 to MG-200; racing at MG-145) | n/a | Row 151: Era 2 (the rituals are row 21; racing is row 116) | None of its own |
| MG-137 | The illuminated floor-to-ceiling Sneaker Wall inside player penthouses | p12 | Wall space in a base | n/a (inside a base) | Row 110: Era 2 | None of its own: MG-021 and the bases |
| MG-138 | Street-corner Shoe-Shine Thrones "in The Rich Ghetto or Little Italy" ($500 restores creased kicks) | p12 | Corner stands | S each | Row 110: Era 2 (the shoe-shine thrones are parked) | MA-02 and MA-14 |
| MG-139 | Sneaker sources: Concrete Jam finals or a Sector 51 heist (Space Force Ones); stripping a Rich Ghetto boss (Felon 1s); Corbin Rook's walk-in closet or his secret streetball squad (Crow-Dan XIs); a midnight boutique raffle campout riot in Chinatown or Hype Row (Pumps); a Little Italy Don's tribute or a whacked capo dredged off the harbour floor (Harbor Cement IVs); the Boomer HOA watch captain or Starlight Bowling (Monarchs) | p12 | A sneaker boutique with room for a campout line, and a spot on the harbour floor; the other sources are in other rows | S each | Row 110: Era 2 (the shoes' powers). Rare shoes as contraband and goods are Era 1 | Boutiques in MA-05 and MA-04; the harbour floor in MA-30 and MA-26; Rookwood is MG-029; the Gold Cage MG-149; Starlight Lanes MG-151. The streetball squad's court is OQ-41 |
| MG-140 | Tier 6 "Super Villain" wanted status: police evacuate, "hundreds of crows line overhead wires", the Dark Stalker hunts | p13 | None: a responder | n/a | Row 111: Era 2 | None of its own |
| MG-141 | Rookwood Manor's guano cave (trespassing triggers "instant Tier-6 indoors") | p13 | A cave under the estate | M (underground) | Row 146: Era 2 | MA-06, under MG-029 |
| MG-142 | Unsealing Ancient Spirits: "cursed museum sarcophagi, Victorian mansions, or forest shrines" plunge blocks into haunted fog; the Ghost Crushers arrive in a rusted 1959 ambulance | p13 | A museum with sarcophagi (the mansions are MG-011, the shrine MG-045) | M (museum) | Row 112: Era 2 (rumour, PG-03.L1) | The museum is open (OQ-30); the Ghost Crushers have no base in the GDD |
| MG-143 | Tutorial-proof roaming weapon skins, moving "across gang car trunks, migrating marlin/Megalodon jaws, sprinting Copper Tweakers, Traveling Circus wagons, and MIS-captured Alien vans", tracked through chop-shop radio, dockside rumours and Polaroids | p13 | No fixed site: the carriers move on a live migration clock | n/a | Row 113: Era 2 | None: the carriers move (the GDD's "live migration clock" already meets MD-09) |

### 2.6 Section 8: sub-games and Project TOMORROW (pages 13 to 24); section 9 (page 24)

| ID | Name | GDD page(s) | What space it needs | Footprint class | Era (19.4 row) | Area (MA-nn) or reason none |
| --- | --- | --- | --- | --- | --- | --- |
| MG-144 | Universal Gang Representation: "every gang in Fortuna Bay fields an official team, crew, or champion inside every sub-game" | p13 | No space of its own; every venue must hold every gang's team and its crowd | n/a | Row 115: Era 2 | None of its own |
| MG-145 | Midnight High-Beam Street Racing and real pink slips: night cruising "through El Barrio (beside Latin Town), Chinatown, or Little Okinawa", flash-to-challenge point-to-point sprints, and the Tier 1 to 3 racers (Little Okinawa touge emperors, Chinatown Wangan rotaries, Dock monsters) | p14, p17, p18, p25 | Cruising streets and sprint routes in three areas, a touge, a docks run | Routes (Gate 69 sets each class's length) | Row 116: Era 2 (parked as ACT-03). The story's own races stay Era 1 | MA-11, MA-05 and MA-07; the touge in MA-07; the Dock monsters in MA-12 |
| MG-146 | El Barrio (beside Latin Town), with its drag avenue (the Barrio Primer Kings' drag hatches) | p17, p25 | A neighbourhood with a straight drag avenue | L (neighbourhood); the avenue about 1.5 to 2 km (provisional) | Row 73: Era 1 (street racing there is parked, Era 2) | MA-11 (FG-15, FG-119) |
| MG-147 | Tuner garages (a Welcher is locked out of "every tuner garage") and the Iron Cradle's "$2,500 ... 4-cylinder shitboxes" | p17, p18 | Tuning garages; a cheap-car lot | S each | Row 116: Era 2 (the racing system). That tuning garages stand as businesses in Era 1 is the map's reading | Citywide; the shitbox lot in MA-15 |
| MG-148 | The 3:00 AM Secret Final Racer, the Night Stalker: crows gather over the idling Beak; "an 8-district race" with police spike strips and rooftop jump-rams; afterwards he waits "on the rainy curb" for his butler | p18 | A start spot and a long route through canon's eight districts | Route, about 20 to 30 km (provisional; Gate 69) | Row 117: Era 2 (parked as PG-09) | All eight canon districts (FG-97) |
| MG-149 | "Concrete Jam" 3v3 streetball at The Gold Cage in The Rich Ghetto, "ringed by bouncing hydraulic lowriders, fur-coated pimps on velvet sofas", under "rooftop-sniper truce rules"; also the Old Downtown 3v3 Pickup (p25) | p12, p14, p16, p17, p25 | A caged court with bleachers, a lowrider ring and overlooking rooftops, with room for a crowd, an announcer and cameras (MD-06) | S | Row 118: Era 2 (parked as ACT-02); row 126 (the pickup taste-test, Era 2). Whether the court stands as world in Era 1 is Gate 9's to decide (roadmap Gate 24 lists it) | MA-02 |
| MG-150 | The Martial Dojo Circuit: "enclave dojos" (Little Okinawa karate, Chinatown iron-palm masters, Bratva Sambo, Castellano dockside boxing, Eclipse sicario brawlers, the Crown) | p7, p14, p15, p16 | A dojo in each house's enclave | S each | Row 119: Era 2. Little Okinawa's karate dojos stand in Era 1 (row 67) | MA-07, MA-05, MA-13, MA-14, MA-10, MA-02. Whether the dojos stay human is an open item in Appendix C.16 (OQ-43) |
| MG-151 | 100% Normal Bowling at Starlight Lanes in Little Italy | p12, p14, p15, p25 | A bowling alley with league lanes and a pro shop (MG-231) | S | Row 120: Era 2 (parked as ACT-01); row 126 (the taste-test, Era 2). That the alley stands in Era 1 is the map's reading (roadmap Gate 47) | MA-14 |
| MG-152 | Midget Darts: "Hosted in New Downtown penthouses and gritty Iron Cradle dive bars" (a 12-foot foam bullseye, ceiling fans, union stuntmen "The Flying Napoleons") | p14, p15 | Penthouse rooms and dive bars with high ceilings | S each | Row 120: Era 2 (darts are parked with the sub-games) | MA-03 and MA-15 |
| MG-153 | Cradle Carnage (the "Twisted Metal-style vehicular free-for-all broadcast live to dark-web oligarchs" by promoter "Uncle Slag"), arena 1: the Iron Cradle Slaughterbowl ("toppling 80-ft car towers and spilling molten foundry ladles"); the brackets' gimmicks (crane-dropped ammo crates, the Aliens beaming "back to the ticket booth") | p14, p20 to p22 | A walled destructible arena with car towers and foundry ladles, and room for a crowd, commentators, cameras and replay screens (MD-06) | M | Row 121: Era 2 | MA-15 |
| MG-154 | Cradle Carnage arena 2: Dead Mall & Condemned Plaza ("collapsing parking decks and a 150-ft gothic clocktower") | p20 | A dead mall with parking decks, and a plaza with a 150-ft clocktower | M | Row 121: Era 2. That the dead mall stands in Era 1 as a ruin is the map's reading | Open: the GDD names no area (OQ-25) |
| MG-155 | Cradle Carnage arena 3: Pier 13 Container Graveyard ("breaching seawalls into Megalodon harbor water") | p20 | A container pier with breachable seawalls over deep harbour water | M | Row 121: Era 2 | MA-12 |
| MG-156 | Cradle Carnage arena 4: Bunker Zero Crater ("chain-reaction fuel silos and live Graboid tremors") | p20 | A crater with fuel silos, on Graboid ground | L | Row 121: Era 2 | MA-20 (the map's reading, from the Graboids; OQ-25) |
| MG-157 | Project TOMORROW: the Tomorrow-Man Mk. 0 in "The Iron Cradle's oldest foundry pit", and the Iron Cradle weld bay where it is re-engineered | p14, p18, p19 | A foundry pit deep enough for a 42-ft mech, and a weld bay | M | Row 122: Era 2. The pit stands in Era 1 (FG-96, the map's reading) | MA-15 |
| MG-158 | Reactor core site: the Sector 51 Breeder Lab (DARPA core) | p18 | A lab compound | M | Row 122: Era 2. What stands here in Era 1 is open (OQ-38) | MA-20. The other core sites are Sub-Pen 09 (MG-038) and the 4th Reich Crater (MG-050) |
| MG-159 | Project TOMORROW part sites "across all eight districts": Naval Destroyer Bow Steel, Central Bank Vault Doors, Owl Grove Lead-Gold Plates, 1890s Foundry Piston Legs, Paradise VTOL Jet Boosters, Deep-Trench Ballast Treads, Shipyard Tungsten Pile-Bunker, 30-Ft Freighter Anchor & Chain, Electromagnet Claw, Bore Drill, Twin A-10 30mm Rotaries, Stolen Naval Railgun, Time-Nazi Plasma Projector, Depth-Charge Mortar | p19 | A salvage or theft point for each part | S each | Row 122: Era 2 | Naval piers MA-14; vault doors MA-03 (MG-017); Owl Grove MA-17; foundry MA-15; VTOL boosters and A-10s MA-09; ballast MA-24; shipyard and anchor MA-12; claw MA-15 (MG-063); plasma projector MA-20 (MG-050). The bore drill and the railgun are unplaced. No example falls in L1 or L6 (OQ-37) |
| MG-160 | The harbour pier; the slipway the mech wades down; "chest-deep bay waves"; the "harbor mud" a crippled mech sinks into; the salvage barges' dredging ground; the ejection pod's landing at the Docks | p11, p19, p20 | A pier and slipway into shallow bay water over a mud floor, deepening to storm water | Pier and slipway S; the shallows L (water) | Row 122: Era 2. The pier, the slipway and the mud-floored bay stand in Era 1 (FG-74) | MA-12 and MA-30 (Gate 72) |
| MG-161 | The rival gangs' heavy armour (magnet-crane walkers, monster excavators, diesel-walkers, alien tripods, Floor-13 prototype strikers, Soviet cargo-mechs, narco-submersibles, port gantry-walkers, Troop 66's "heavily armed cookie-factory warehouse loader") | p19 | None of their own: they come to the mech's fights | n/a | Row 122: Era 2 | None. For Troop 66's loader see OQ-39 and OQ-46 |
| MG-162 | Citizen Strike's 90-mph pneumatic tube, from trapdoors at the Pavilion, "rocketing under Sector 51" | p22 | A tube under the city from New Downtown to the Velvet Bunker | Route, about 15 to 25 km (provisional; Gates 8 and 16) | Rows 16 and 123: Era 2 | From MA-03 to MA-20, through MA-25 (FG-70; that it ends at the Bunker is the map's reading) |
| MG-163 | Citizen Strike arena: the MY Sovereign, a 600-ft mega-yacht ("Three-lane offshore superyacht", helipad sniper decks, "ragdolls flying overboard into Megalodon waters") | p23 | A berth or station on open water for a 183 m yacht | S (the yacht), plus its water | Row 123: Era 2 | MA-24. Its station is Gate 61's to set (FG-77; OQ-26) |
| MG-164 | Citizen Strike arena: Hacienda Blanca, the "Confiscated Latin Town cocaine palace" (marble stairs, poolside cabanas, a supercar roundabout) | p24 | An estate with a pool and a roundabout | M | Row 123: Era 2 (the arena). That the estate stands in Era 1 is the map's reading (OQ-47) | MA-10 (roadmap Gate 40) |
| MG-165 | Citizen Strike arena: Boneyard 141, "Sawed-off Boeing 747 tubes laid across oil-soaked dirt beside a towering central steel foundry derrick" | p24 | A fuselage yard with a central tower | M | Row 123: Era 2. That the yard stands in Era 1 is the map's reading | MA-15 |
| MG-166 | Citizen Strike arena: Pier 04: Storm Deck, a "Listing Russian cargo ship under artificial storm machines" | p24 | A freighter berth with containers | M | Row 123: Era 2 (the arena). Pier 04 and the Bratva freighter are Era 1 in roster v3 (SEA-15; Gate 1 MF-114) | MA-12 (the Russian ship suggests MA-13; OQ-01) |
| MG-167 | Citizen Strike arena: Atom-Ville '58, "Two pastel 1950s test houses facing across a yellow school bus", in a Sector 51 crater | p24 | Two test houses in a blast crater | S | Row 123: Era 2 (the arena). That the test houses stand in Era 1 with the test range (row 43) is the map's reading | MA-20 |
| MG-168 | The Root Key's "Mandatory Lifetime Internships": Latin Town coke labs, Trailer Park stills, Iron Cradle mech-repair and laundering mills, penthouse meat-shield patrols; tagging chipped pedestrians outside the Pavilion; Flash-Mob Riots | p24 | Labs, stills and mills (the riots need no site) | S each | Row 123: Era 2 | MA-10, MA-18, MA-15, MA-03 |
| MG-169 | Section 9, the Living GDD Note | p24 | None | n/a | Row 124: no item | None: a note on work in progress |

### 2.7 Section 10: two-era architecture, Bates and the Regulator (pages 25 and 26)

| ID | Name | GDD page(s) | What space it needs | Footprint class | Era (19.4 row) | Area (MA-nn) or reason none |
| --- | --- | --- | --- | --- | --- | --- |
| MG-170 | The Era 1 "taste-test" side pillars: Starlight Bowling, the Old Downtown 3v3 Pickup, El Barrio Street Racing, The Iron Cradle Bolt Club | p25 | Their venues (MG-151, MG-149, MG-145, MG-058) | n/a | Row 126: Era 2 (D-67 parks all four; rev 212 and D-80 make the club robot fights) | None of its own |
| MG-171 | Bates Chemicals & Pharmaceuticals, "ringing Fortuna Bay's industrial corridor" | p25 | An industrial belt of plants, tank farms and yards | L | Row 128: Era 1 ("World") | MA-21 (FG-44) |
| MG-172 | Bates transfer yards, guarded by robot attack dogs and by drones "launched straight from warehouse rafters" | p25, p29 | Fenced yards with warehouses and a highway exit | M | Rows 128 and 130: Era 1 (the dogs and drones are the Era 1 technology ceiling) | MA-21 |
| MG-173 | Pharma-grade precursor and catalyst vaults | p25, p29 | Secure vaults in the corridor | S | Row 129: Era 1 ("World. No item uses them") | MA-21 (FG-123) |
| MG-174 | Bates's locked R&D cleanrooms, where Bates Juice is engineered | p25 | Cleanroom floors | S (inside a building) | Rows 131 and 132: Era 2 (in Era 1 the serum exists only in the locked cleanrooms, unseen) | MA-03, behind the L2 seal on Floor 13, not in the corridor (FG-123) |
| MG-175 | Bootleg Bates Juice flooding the streets | p25 | None | n/a | Row 132: Era 2 | None: an item, with no site |
| MG-176 | Viktor "The Regulator" Krane: dead-drop audits, his cleaners, Mateo "Cuchillo" Cruz in El Barrio | p25, p26 | None: dead-drops can be anywhere | n/a | Rows 133 and 135: Era 1 | None of its own |
| MG-177 | The R-800 reveal in the endgame siege, and the Dead-Man's Switch "unsealing every black-site vault" | p26 | None in the GDD's own staging | n/a | Row 134: not used (the reveal is to be written new, D-53). The story's machine boss and its trophy (D-82) are Gate 3's; the room for the trophy is MG-257 | None |

### 2.8 Section 11: the Kingpin's Chapter 1 (pages 26 to 31)

19.4 row 136 says: "Not used (D-50 to D-52; R-12)". These places are listed so that nothing is missed. Where a place is ordinary city fabric, it may stand as Era 1 world (the map's reading). Gate 3 decides whether story canon uses any of them.

| ID | Name | GDD page(s) | What space it needs | Footprint class | Era (19.4 row) | Area (MA-nn) or reason none |
| --- | --- | --- | --- | --- | --- | --- |
| MG-178 | The Kingpin's flashbacks: the estate horse race across "mountain vistas, pine ridges, and sunlit orchards", the jungle trails, the processing compound, the command tent; Gus's "southern fortress" | p26 to p28 | None in the city | n/a | Row 136: not used | None: abroad |
| MG-179 | Tomy's rusted double-wide and the trailer cook lab | p27 to p30 | Trailers in the Trailer Park | S | Row 136: not used. The Trailer Park is Era 1 (row 70) | MA-18 |
| MG-180 | "An empty gravel lot behind the salvage yard" (the Midnight Lineup) | p29 | A gravel lot behind a salvage yard | S | Row 136: not used | Open; MA-33 or the edge of MA-18 would fit (map proposal only) |
| MG-181 | The Bates Depot Rip, Part I: the transfer yard at night and the highway getaway chase | p29, p31 | The yard (MG-172) and a highway | n/a | Row 136: not used | MA-21 and the highways (Gate 13) |
| MG-182 | The Bates Depot Rip, Part II: the "locked R&D chemical compound", entered "through underground storm drains" | p29, p31 | A compound with a drain approach | M; the drains about 1 km (provisional) | Row 136: not used. The compound may stand as World (Gate 1 section E; Gate 64) | MA-21 (FG-71) |
| MG-183 | Open-World Arsenal Prep: "armored trucks, stickups, early street races, or bot fights", and buying or stealing heavy military hardware | p29, p31 | No space of its own: the places in other rows | n/a | Row 136: not used | None of its own |
| MG-184 | Clearing the Competition: rival trap houses "in El Barrio and Old Downtown", crooked club bouncers, motel managers, pawnshop fronts, and ramming rivals off the Beltway | p30, p31 | Trap houses, clubs, motels, pawnshops | S each | Row 136: not used. Trap houses stand in Era 1 (FG-58) | MA-11 and MA-01; the Beltway (Gate 13) |
| MG-185 | Training Day: the 5:00 AM burn pile in the Iron Cradle, the Old Downtown dead-drop drills, the 3:00 AM fake-bust basement | p30 | A yard with a burn barrel; dead-drop streets; a basement | S each | Row 136: not used | MA-15 and MA-01 |
| MG-186 | The southbound seaplane run and Don Ernesto's ranch ("a narrow river water landing") | p30, p31 | Nothing in the city beyond a seaplane departure point | n/a | Row 136: not used | None: abroad. Seaplane ramps are roster v3's (AIR-01; Gate 4) |
| MG-187 | The greasy roadside diner where the broadcast lands | p30, p31 | A roadside diner | S | Row 136: not used | Open |
| MG-188 | The Fate Matrix's places: Novak's Beltway motel, Morales's "wet concrete pilings on Paradise Strip", Pier 7's port inspector, Vance's New Downtown laundering practice | p27 | A motel, a construction site, an office | S each | Row 136: not used. Pier 7 is Era 1 (row 31) | The Beltway (Gate 13), MA-08, MA-12, MA-03 |

### 2.9 Section 12: C-Note's Chapter 1 (pages 32 to 40); pages 41 to 43

19.4 row 137 says C-Note's beats, their detail and the gags are "Not used". Row 138 says the cast matrix's characters "are kept (C-14 to C-31)", in Era 1.

| ID | Name | GDD page(s) | What space it needs | Footprint class | Era (19.4 row) | Area (MA-nn) or reason none |
| --- | --- | --- | --- | --- | --- | --- |
| MG-189 | Beats 1 to 3: an empty club, a kid's birthday party, selling merch from his trunk, the big downtown club with a line around the block (Club Exit), the pawnshop | p32, p33, p36, p37 | Clubs, a street, a pawnshop | S each | Row 137: not used | Open (nightlife in MA-01 or MA-03 would fit) |
| MG-190 | Beat 4: the public industry event where he punches his agent | p32, p37 | An event venue | S | Row 137: not used | Open |
| MG-191 | His old block: lowriders, block hangouts "Friday-style", his first corner | p32, p34 | The block and its corners | n/a (inside MG-078) | Row 137: not used. The block is canon (FG-58, row 65), Era 1 | MA-02 |
| MG-192 | Beats 6 and 7: Collection Day on the stretch of street the women work; the Industry Tour's clubs, promoters and fronts | p32, p34 | A stretch of street; clubs | S each | Row 137: not used. The women are kept (row 138), Era 1 | MA-02, and open |
| MG-193 | Beat 9, Learner's Permit: a police pursuit with a wrong-way turn and a median jump, ending in a crash against a barrier and an escape through a back alley | p32, p34, p35 | A pursuit route | Route | Row 137: not used | None fixed. The map draws no route for it (OQ-40) |
| MG-194 | Beat 10: the dealer's party (darts in the den, 3-on-3 outside, the porch, the pool table) | p33, p35 | A house with a yard court | S | Row 137: not used | Open |
| MG-195 | Beats 11 and 12: the daughter's hospital, with its pediatric floor, service corridor, pharmacy and dispensary | p32, p33, p35, p36 | A hospital | M | Row 137: not used. Hospitals are civic places, Era 1 (Gate 65) | Open (Gate 65) |
| MG-196 | Beats 13 and 14: the prison yard and cell block, the wall blast at the "federal Supermax", and "every jail across Fortuna Bay is opened" | p33, p36 | The prison (MG-007) and the jails (MG-116) | n/a | Row 137: not used | MA-22, and citywide |
| MG-197 | Cast places (row 138): Miss Odessa's corner "church-supper table"; Cardinal Block's and Cobalt Court's ground, and the park Cardinal built; the church Cardinal taxes; Bernie Walsh's motel with its back-office safe; Lo Pike's vice unit | p39, p40 | A corner table, a park, a church, a motel, a precinct desk | S each | Rows 138 and 149: Era 1 | MA-02 (FG-111; Gate 25). The motel is Gate 3's to place; the vice unit goes with MG-116 |

Pages 41 to 43 (the crime-movie canon, Appendix A's changelog, and Appendix B's open items) name no place: row 139, no world item.

### 2.10 Appendix C: Era 2 systems (v2.12 PDF pages 44 to 66)

Appendix C is headed "ROUGH CONCEPT NOTES. NOT CANON. NOT LOCKED." and says "All of these systems are **Era 2**". DOC-04 19.4 predates it, so its systems have no 19.4 rows of their own; the era column names the nearest 19.4 row where one exists. Every site Appendix C names is a placeholder, and it stays a map proposal until its gate passes (Gate 1 section H).

| ID | Name | GDD page(s) | What space it needs | Footprint class | Era (19.4 row) | Area (MA-nn) or reason none |
| --- | --- | --- | --- | --- | --- | --- |
| MG-198 | C.1 Pimp Empire home: the Hood's Hop Strip (MI-039), with its corners and "the 16th-floor throne room (MI-039) with balcony view of the strip, a chinchilla elevator", clear of C-Note's block and trap house | C.1, p44 to p47 | A cruising strip with corners, and a crumbling tower | Route, about 1 km (provisional), plus a tower (S) | No 19.4 row of its own: Era 2 (Appendix C; prostitution rackets are row 151; enclave throne rooms are row 71) | MA-02, clear of FG-58 |
| MG-199 | C.1 workers' venues: "a Paradise Strip hotel bar, a Velvet Lounge, Billionaire Cliffs 'plus-one' bookings, or the Velvet Ranch whale lodge (MI-060)"; motels ("The camera never goes through the motel door") | C.1, p45 | A hotel bar, a lounge, and a whale lodge on the scrub road | S each; the Velvet Ranch M | Era 2 (as MG-198). Adults only (C.1) | MA-08; MA-02 (the Hood's velvet lounges, p6; OQ-45); MA-06 (bookings at the compounds, with no site of their own); MA-20 (MI-060) |
| MG-200 | C.1 collection runs: "You drive the pimpmobile route and physically pick up the cash"; invadable from rank 3 (C.15) | C.1, p45; C.15, p65 | Routes between the venues and the safe | Routes | Era 2 (as MG-198) | From MA-02 outward |
| MG-201 | C.2 Rival Gang Invasions: each joinable gang's corners; the invader "spawns on their gang's nearest corner" | C.2, p47, p48 | A network of street corners for each gang, in every district it holds | S each | No 19.4 row: Era 2 (Appendix C; D-67) | Every gang's turf (Gate 67). Troop 66 cannot be joined |
| MG-202 | C.2 gang drop points ("Getting it back to their gang's drop point wins") | C.2, p48 | A drop point for each gang, with two approaches (MI-118) | S each | Era 2 (as MG-201) | Every gang's turf (Gate 67) |
| MG-203 | C.2 gang HQs: "the top player per gang is its Street Boss, with a throne and a crown in that gang's HQ" | C.2, p48 | An HQ with a throne room for each joinable gang | S each | Era 2 (as MG-201) | Every gang's turf (Gate 67). How many gangs are joinable is an open item in C.16 (OQ-44) |
| MG-204 | C.2 invasion-free ground: the first 60 seconds, safehouses, the Iron Cradle ("which stays neutral ground") and cookie tables (both sides frozen). Also the gangs' route tricks: Bratva cranes dropping containers on roads, Castellano dock workers blocking a route, Kuro-Kai rooftop routes | C.2, p47, p48 | No space of its own: rules over existing places | n/a | Era 2 (as MG-201) | MA-15 (no invasions); safehouses (Gate 76); MG-097 |
| MG-205 | C.3 Small plots: "A house, row house, trailer or corner unit", with a stash under the floor and a driveway for one car | C.3, p49 | Small lots across the city, finite per district | S | No 19.4 row: Era 2 (Appendix C; D-67) | Citywide (Gate 76) |
| MG-206 | C.3 Medium plots: "A shop or flex space: body shop, laundromat, barbershop, gold-rim shop", with a front and a bay for one or two cars | C.3, p49 | Shopfronts with a rear bay | S | Era 2 (as MG-205) | Citywide (Gate 76) |
| MG-207 | C.3 Large plots: "A warehouse, compound or small camp: dockside warehouse, scrapyard camp, ranch, marina boathouse", with a vehicle bay for 8, a lab floor, a bot workshop for the Bolt Club (C.5) and a walled yard | C.3, p49; C.5, p52 | Warehouse or compound lots with yards | M | Era 2 (as MG-205) | Citywide, including MA-12, MA-33, MA-20 and MA-10 by C.3's own examples (Gate 76) |
| MG-208 | C.3 Skyscraper plots: a whole tower of 20 to 40 floors, with the top floor yours, "a roof helipad and the glass drop-hatch", and module floors (barracks, armory, server, lab, vault, garage levels, casino or club, trap floor, panic room; C.14 adds the Trophy Hall) | C.3, p49, p50; C.14, p64 | Claimable towers with lobby, roof and garage-ramp entries | S (per tower) | Row 17 (supertower penthouses): Era 2. The towers stand in Era 1 | MA-03 (MG-021) and other tall districts; at least four towers (Gate 76) |
| MG-209 | C.3 base rules: raid entries ("The lobby, the roof ..., the garage ramp, or a window-washer rig"), district perks (the Hood, the Docks, New Downtown, the Iron Cradle), the 25% loss cap, ownership caps | C.3, p50, p51 | No space beyond the plots | n/a | Era 2 (as MG-205) | None of its own |
| MG-210 | C.4 Blood Feuds' sit-down ground: "Little Italy's espresso court, MI-040, or a Troop 66 cookie table under the Sacred Cookie Truce" | C.4, p51, p52 | A neutral sit-down spot | S | No 19.4 row: Era 2 | MA-14 (MI-040); MG-097 |
| MG-211 | C.4 feud mechanics: Calling Cards, the Return Address, the Grudge Book, radio reports and graffiti on both sides' bases | C.4, p51, p52 | None (the graffiti goes on existing bases) | n/a | Era 2 | None |
| MG-212 | C.5 Bolt Club additions: the pilot's booth in the next car; bots built "at a Large base's bot workshop (C.3) or at the Smelter Pit"; the brackets | C.5, p52 | Covered by MG-058, MG-060 and MG-207 | n/a | Rows 52 and 119: Era 2 (D-80) | MA-25 under MA-15; MA-15 |
| MG-213 | C.6 dealers that want clean money: "Showrooms, flight schools and marinas only take laundered cash for vehicles that come with a certification" | C.6, p53 | Vehicle showrooms, flight schools, marinas | S to M each | No 19.4 row: Era 2 | Citywide (Gate 75); see MG-215 |
| MG-214 | C.6 money sinks, and big purchases as hauls ("a $68M jet means moving most of a tonne of cash in a truck across the city") | C.6, p52, p53 | None beyond the roads | n/a | Era 2 | None |
| MG-215 | C.7 Vehicle Certifications: a dealer and a collection point for every ladder. Flight F1 to F5 (light prop to military jet, with the poker blimp in F4); Rotor R1 to R3; Sailing S1 to S5; Submarine U1 to U3 (U2 is "only sold by the Eclipse"; U3 is "Not for sale"); Military ground M1 to M3 ("New roster entries needed") | C.7, p53 to p55 | An airfield ramp and hangars, helipads, marina berths, a sub dock, a military-vehicle yard | M each (the airfield and marina parts); S each (showrooms) | No 19.4 row: Era 2 | MA-32 or MA-09 for aircraft (OQ-35); MA-10 for boats and subs (MG-238); the Eclipse's sub sale in MA-10; military ground unplaced (no roster entries) |
| MG-216 | C.7 "Never certifiable": Die Glocke (AIR-25), the Sector 51 saucer (AIR-26), the Ghost Galleon (SEA-26), enemy drones (AIR-24) | C.7, p55 | Where they are won: MG-050, MG-035, MG-075 | n/a | Rows 44, 30 and 63: Era 2 | MA-20, MA-09, MA-26 |
| MG-217 | C.8 Gear-Gated Competition: Kit Rating; gear you win, buy, find or steal; "Every game inside the game" | C.8, p55, p56 | None of its own. Every competition venue needs room for a crowd, commentators, cameras and replays (MD-06; Gates 68, 70, 78) | n/a | No 19.4 row: Era 2 | None of its own |
| MG-218 | C.8 dance competitions ("Shoes ... and outfits for the competitions") | C.8, p56 | Competition floors with a crowd, judges, commentators, cameras and replay screens (MD-06) | S to M each | No 19.4 row: Era 2 (D-81: "the competitions are Era 2 only") | Citywide, unplaced (Gate 78; MI-064 and MI-065 are the map's proposals) |
| MG-219 | C.8 street dancers who teach moves: "moves can be learned from street dancers at any time, in either era, with no competition needed" | C.8, p56 | Street pitches (MD-01: performers found around town) | S each | No 19.4 row: Era 1 and 2 (D-81) | Citywide, unplaced (Gate 78; MI-061) |
| MG-220 | C.8 skate competitions ("decks, wheels ... for the competitions"), up to the X-Games-style event of MD-01 | C.8, p56 | A competition skate venue with space for a crowd and a broadcast | M | No 19.4 row: Era 2 (D-81) | Unplaced (Gate 78; MI-073 proposes a dry dock in MA-12) |
| MG-221 | Skate parks, and the street performers who teach tricks (MD-01: "skate parks wil be a thing throughout the map"); C.8's skate competitions depend on the parks | C.8, p56 (competitions only; the parks are MD-01's) | Skate parks citywide, at least one per canon district (roadmap Gate 78 (2)) | S to M each | No 19.4 row: the parks stand as world, teachers are in both eras, and competitions are Era 2 (roadmap era rule; D-81) | Citywide (Gate 78; MI-067 and MI-072 are proposals) |
| MG-222 | C.8 ways to get gear: hidden caches, junkyard pulls, rumour-tracked roaming loot, robbing a store after hours, hijacking a delivery truck, stealing a whale's loadout shipment "on its way to the Velvet Ranch (MI-060)" | C.8, p55, p56 | Cache spots; delivery routes | S each; routes | No 19.4 row: Era 2 | Citywide; MA-33; the Velvet Ranch road in MA-20. Caches reseed on the world clock (MD-09) |
| MG-223 | C.9 Car Parts & Tuning: have parts fitted at a store, or "install it yourself in a Medium or Large base bay (C.3)"; stolen and junkyard parts | C.9, p56 | Fitting shops and bays (covered by MG-206, MG-207 and the stores) | n/a | Row 116 (tuning as part of racing): Era 2 | None of its own |
| MG-224 | C.10 Redline Supply (JDM tuning; "cars on lifts, a wall of turbos lit like a sneaker wall") | C.10, p57 | A tuning shop with lifts | S | No 19.4 row: Era 2 | MA-07 |
| MG-225 | C.10 Gold Rim Kings (lowriders and muscle; "a hydraulics test pit in the floor") | C.10, p57 | A shop with a test pit | S | Era 2 | MA-02 |
| MG-226 | C.10 Atelier Veloce (euro exotics; "parts on plinths ... appointment only") | C.10, p57 | A gallery showroom | S | Era 2 | MA-03 |
| MG-227 | C.10 The Pull-A-Part Cathedral (cheap used parts; "stained glass made of tail-lights, cars stacked as pews"; fences stolen parts) | C.10, p57; C.15 | A scrap cathedral in the yard | S | Era 2 | MA-33 |
| MG-228 | C.10 Neon Two-Stroke (motorbikes; "A narrow neon alley shop") | C.10, p57 | An alley shop | S | Era 2 | MA-05 |
| MG-229 | C.10 Mud Pope Outfitters (off-road, rally and trucks; "A barn with a mud-pit showroom") | C.10, p57 | A barn with a mud pit | S | Era 2 | MA-17 or MA-18 |
| MG-230 | C.10 Hang Time (streetball; "A half court inside the shop") | C.10, p57 | A shop with an indoor half court | S | Era 2 | MA-04 |
| MG-231 | C.10 Strike Lab (bowling and darts; a pro shop with "a lane to test on") | C.10, p57 | A pro shop inside Starlight Lanes | n/a (inside MG-151) | Era 2 | MA-14 |
| MG-232 | C.10 Servo Saints (robot fights; "A workshop church of servos") | C.10, p57 | A workshop by Sunken Station Zero | S | Era 2 | MA-15 and MA-25 (by MG-059) |
| MG-233 | C.10 Slag Bros Armoury (Death Race; "A foundry floor with weapons bolted to a showroom car") | C.10, p57 | A foundry showroom | S | Era 2 | MA-15 |
| MG-234 | C.10 Chrome & Co. (Ripperdoc chrome; "A clean, white boutique clinic behind a herbal shop") | C.10, p58 | A clinic behind a shop | S | Row 108 (Ripperdoc chrome): Era 2 | MA-05 (the back alleys) |
| MG-235 | C.10 Shisa Martial Supply (dojos; "Tatami floor, a wall of gloves and belts") | C.10, p58 | A shop | S | Era 2 | MA-07 |
| MG-236 | C.10 Cut & Sew (crew gear and fashion; "A sweatshop turned luxury studio") | C.10, p58 | A studio | S | Era 2 | MA-27 |
| MG-237 | C.10 Overwatch Outfitters (Citizen Strike; "A members-only luxury boutique") | C.10, p58 | A boutique | S | Era 2 | MA-06 |
| MG-238 | C.10 Fathom & Co. (boats and subs; "A yacht chandlery with a glass sub in the middle of the floor"; S and U certifications) | C.10, p58 | A chandlery with berths and a sub dock | S, plus berths | Era 2 | MA-10 |
| MG-239 | C.10 Wingman Aviation (planes and helicopters; "A flight school and showroom"; F and R certifications) | C.10, p58 | A flight school beside an airfield | S, plus a ramp | Era 2 | MA-08, "by the airfield"; which airfield is OQ-35 |
| MG-240 | C.11 Gang Street Racing: "street gangs cruise the city's highways and districts at night"; each gang's racers "cruise their own turf and routes at night"; the leaders and the Night Stalker | C.11, p59 | A night cruising route for each racing gang, on its turf and on the highways | Routes (Gate 69) | Row 116: Era 2 (ACT-03) | Every racing gang's turf; the highways (Gate 13) |
| MG-241 | C.11 Wanderers: "Lone named racers who only appear under conditions (rain, a full moon, a certain car class, a certain highway at a certain hour)" | C.11, p59 | Hidden spots on highways and roads | S each | Row 116: Era 2 | Highways (Gate 69); recurring on the world clock (MD-09) |
| MG-242 | C.11 the racing gangs' garages ("stealing it back from their garage brands you a Welcher") | C.11, p59 | A garage for each racing gang | S each | Row 116: Era 2 | Every racing gang's turf |
| MG-243 | C.12 The Alibi Gothic: "The original 1920s flagship: soot-black stone, gargoyles, a speakeasy bar behind a bookcase"; also the rank floors every Alibi has | C.12, p59 to p61 | A hotel with a lobby and bar, rooms, laundry, garage, basement range and gym, restaurant, tailor, house doctor, vault, rooftop lounge, and a floor "that isn't on the lift buttons" | S | No 19.4 row. The building is Era 1 world and the guild is Era 2 (C.12: "The hotel buildings, lobbies and bars can stand in Era 1 as world") | MA-01 |
| MG-244 | C.12 The Alibi Tower ("White marble and glass") | C.12, p61 | As MG-243 | S | As MG-243 | MA-03 |
| MG-245 | C.12 The Alibi Cliffside ("infinity pools and helicopter check-in") | C.12, p61 | As MG-243, with pools and a helipad | M | As MG-243 | MA-06 |
| MG-246 | C.12 The Alibi Paradise ("a pool bar and a casino floor") | C.12, p61 | As MG-243, with a pool | S | As MG-243 | MA-08 |
| MG-247 | C.12 The Alibi Pier ("A converted 1890s seamen's hotel on a pier, with a boat dock below the lobby") | C.12, p61 | As MG-243, on a pier | S | As MG-243 | MA-12 |
| MG-248 | C.12 The Alibi Foundry ("built inside an old foundry, with a garage that takes stolen cars in through the back") | C.12, p61 | As MG-243 | S | As MG-243 | MA-15 |
| MG-249 | C.12 The Alibi Lodge ("A timber hunting lodge") | C.12, p61 | As MG-243 | S | As MG-243 | MA-17 |
| MG-250 | C.12 The Alibi Motor Inn ("A 1950s roadside motel with a neon UFO sign") | C.12, p61 | As MG-243 | S | As MG-243 | MA-20 |
| MG-251 | C.12 The Alibi Below ("A grand hotel in an abandoned subway station, lit by chandeliers, reached through the sewers") | C.12, p61 | As MG-243, in a disused station | M (underground) | As MG-243 | MA-25; which station is OQ-36 |
| MG-252 | C.13 Area Crime Levels 0 to 4: extra patrols, cameras, random checkpoints, a night helicopter, SWAT vans on corners, concrete barriers, drones, the National Guard, APCs, sandbag posts, "armoured checkpoints on every main road, snipers on rooftops" | C.13, p62 | Set positions in each area: checkpoint sites on main roads, barrier and sandbag sites, SWAT corners, rooftop posts | S each | No 19.4 row: Era 2 | Every area except MA-15 (see MG-254) and neutral ground, since Alibi Hotels and cookie tables never escalate (Gate 74) |
| MG-253 | C.13 Store relocation: a robbed store closes with "MOVED DUE TO HIGH CRIME" and reopens at one of several unmarked candidate sites, with a higher security tier. "The empty shells stay as scars". This applies to hobby stores, corner shops, banks, pawnshops, gas stations and other businesses | C.13, p62 | Several candidate buildings per robbable business, in different areas, each able to take the next security tier | S each | No 19.4 row: Era 2 | Citywide (Gate 75) |
| MG-254 | C.13 the Iron Cradle's answer: "the Scrappers fortify instead: barricades, armed lookouts and car-crusher traps" | C.13, p62 | Barricade and lookout positions | S each | No 19.4 row: Era 2 | MA-15 (Gate 74) |
| MG-255 | C.14 World Bosses: two or more candidate lairs per boss, with no map markers; bosses are tracked "through rumours, tracks, sightings on the radio, bait and sonar buoys"; "a killed boss comes back only after a long time, somewhere new" | C.14, p63, p64 | Candidate lairs in each boss's ground (the habitat rows) | Varies by boss | Rows 100 and 109: Era 2 | Each habitat row: MG-040, MG-047, MG-054, MG-072, MG-073, MG-075, MG-118 to MG-124, MG-134 (Gate 71) |
| MG-256 | C.14 the Megalodon "breaching in the harbour beside the container cranes and the naval piers" (the concept sheet megalodon_harbour_breach.png shows "the fight coming into the harbour, not just staying in the Trench") | C.14, p63, p64 | Deep harbour water by the cranes and naval piers, with room for a 75-ft shark to breach | L (water) | Row 36: Era 2 | MA-30 at Little Italy's end (MA-14; Gate 1 B6 item 6) |
| MG-257 | C.14 trophies: head mounts in any base; full-body mounts by base size; the Trophy Hall floor; the Kuthulu altar "and a severed tentacle running down the outside of the tower"; "Your first trophy is the R-800", either its skull or its burnt endoskeleton, at the player's first base | C.14, p64, p65 | Wall and floor space in bases | n/a (inside bases) | Row 114 (Hall of Exploits): Era 2. The R-800's 19.4 row 134 is "Not used" (Gate 1 MC-06); Rachel's D-82 makes the story's last boss the first trophy (SRC-12) | None of its own: MG-205 to MG-208 and MG-021 |
| MG-258 | C.15 How the systems meet; C.16 Open items | C.15, C.16, p65, p66 | None | n/a | Era 2 | None. The C.16 items that bear on space are in section 5 |

## 3. Coverage check

### 3.1 Section by section

| GDD section | What it holds | MG rows |
| --- | --- | --- |
| 4, district 1, Old Downtown (p4) | Gothic towers and brownstones, the Abandoned Garage, the Armory, the haunted mansions, the portal ring | MG-002, MG-009 to MG-012 |
| 4, district 2, New Downtown (p4) | Marble and supertowers, monorails, blimp masts, checkpoints, the vaults, the Kuro-Kai towers, the Peninsula Club, the Pavilion, the penthouses, Floor 13 | MG-013 to MG-022 |
| 4, district 3, the Cliffs (p4, first printing) | Compounds, lasers, lodges, the tech lab, the Doomsday Bunker, the Terrarium, Rookwood Manor and its raincloud | MG-023 to MG-030 |
| 4, district 4, Paradise Strip (p5) | Beaches and boulevards, clubs and strip lounges, the Rigged Palazzo, the Air Force Base, Hangar 18-B | MG-031 to MG-035 |
| 4, district 5, Docks & Trench (p5) | Cranes, fish markets, naval piers, the Ocean Crate spawn, Sub-Pen 09, Supermax Island, the Ghost Yachts, the Megalodon and the Kraken | MG-007, MG-036 to MG-040 |
| 4, district 6, Overgrown Reserve (p5) | Park gates and redwoods, the castle, Owl Grove, the grave-diggers, the shrine, the hatch, the raptor | MG-041 to MG-047 |
| 4, district 7, Sector 51 (p5) | Craters, domes, quarry tunnels, mesas, the Bell crater, the MIS hangar, the observatory, the Velvet Bunker, the Graboids, the Winnebagos | MG-048 to MG-055 |
| 4, district 8, the Iron Cradle (p5, p6) | The fabric, the Death Race, the Bolt Club, Sunken Station Zero, the Smelter Pit, the chop shops, the crusher, the crane, the hog pen, Ruby, Chopper, the Giant Robot, the trebuchet, the junkyard | MG-056 to MG-069 |
| 4, layer 9, non-surface (p5) | Catacombs and flood-tubes, the seabed, the Toads' sanctum, the croc's canals, Atlantis, the galleon | MG-070 to MG-075 |
| 4, the seven enclaves (p6, p7) | Each enclave's fabric and its loop (toys, throne, retinue) | Latin Town MG-076, MG-077; the Hood MG-078, MG-079; Little Italy MG-080, MG-081; Little Okinawa MG-082, MG-083; Chinatown MG-084, MG-085; the Powderkeg MG-086, MG-087; the Trailer Park MG-088, MG-089; genre-switching MG-090 |
| 5, high-tier syndicates (p7, p8) | The six houses and Troop 66 | MG-091 to MG-097 |
| 5, mid-tier extremists, PMCs and sci-fi (p8) | 4th Reich, BlackStone, Chosen Ones, Black Cats, White Hoods, Cave Emirate, Lab Coat Cabal | MG-098 to MG-104 (with MG-049, MG-050, MG-052) |
| 5, low-tier street circus and racing (p9) | Purse-Head Moms, Las Tóxicas, Copper Tweakers, Boomers, LARPers, AntiFun, Rugpull Boyz, Alpha Swole, the Deadstock Cartel, the two-wheel gangs, the highway battle crews | MG-105 to MG-111 |
| 5, Act 4 fronts (p9, p10) | The Peninsula Club, MIS and Aliens, the Rigged Palazzo and Velvet Syndicate, the Loose Cannon Precinct, the Bolt Club | MG-112 to MG-115, MG-058; the F.B.P.D. MG-116 |
| 6, Big Game Monster Safari (p10, p11) | The Poacher's shop, every hunting ground, hauling, live capture, the fighting pits | MG-117 to MG-127, with MG-040, MG-047, MG-054, MG-072, MG-073 |
| 7, sandbox systems (p11 to p13) | Sky playground and circus, cosplay, Ripperdoc and Smelter mech fights, the abyssal bosses, marlin fishing, the sandbox list, sneakers and their sources, Tier 6, the guano cave, unsealing spirits, roaming skins, the Hall of Exploits | MG-128 to MG-143, with MG-021, MG-060, MG-075 |
| 8, sub-games and Project TOMORROW (p13 to p24) | Gang seeding, pink-slip racing, El Barrio, tuner garages, the Night Stalker, Concrete Jam, the dojos, bowling, darts, Cradle Carnage's four arenas, the Death Race, Project TOMORROW's pit, core sites, part sites, harbour and slipway, Citizen Strike's tube, bunker and five arenas, the Root Key | MG-144 to MG-168, with MG-038, MG-050, MG-053, MG-057, MG-058, MG-060, MG-134 |
| 9 (p24) | The living GDD note | MG-169 |
| 10 (p25, p26) | The taste-tests; Bates and its corridor, yards, vaults and cleanrooms; Bates Juice; the Regulator; the R-800 | MG-170 to MG-177 |
| 11 (p26 to p31) | The Kingpin's Chapter 1 places | MG-178 to MG-188 |
| 12 (p32 to p40) | C-Note's Chapter 1 places and the cast's places | MG-189 to MG-197 |
| Appendix C.1 Pimp Empire | The Hop Strip, the venues, the collection runs | MG-198 to MG-200 |
| Appendix C.2 Rival Gang Invasions | Corners, drop points, HQs, invasion-free ground | MG-201 to MG-204 |
| Appendix C.3 Land Plots | Four plot sizes, tower modules, raid entries | MG-205 to MG-209 |
| Appendix C.4 Blood Feuds | Sit-down ground; mechanics | MG-210, MG-211 |
| Appendix C.5 Bolt Club | The club, the booth, the workshops | MG-212, with MG-058, MG-060, MG-207 |
| Appendix C.6 Money sinks | Clean-money dealers; hauls; the deep sea | MG-213, MG-214, with MG-040, MG-074 |
| Appendix C.7 Certifications | Dealers and collection points for each ladder; never-certifiable vehicles | MG-215, MG-216 |
| Appendix C.8 Gear-gated competition | Kit Rating; dance and skate competitions; street dancers; skate parks; gear sources | MG-217 to MG-222 |
| Appendix C.9 Car parts | Fitting shops and bays | MG-223 |
| Appendix C.10 Hobby stores | All seventeen stores | MG-224 to MG-239, and MG-117 (the Poacher's shop) |
| Appendix C.11 Gang street racing | Cruising routes, wanderers, garages | MG-240 to MG-242 |
| Appendix C.12 Alibi Hotels | All nine hotels | MG-243 to MG-251 |
| Appendix C.13 Crime Footprint | Crime Level positions, relocation sites, the Scrappers' fortifications | MG-252 to MG-254 |
| Appendix C.14 World bosses and trophies | Lairs, the harbour breach, the taxidermist, the fighting pits, hauling, mounts | MG-255 to MG-257, with MG-117, MG-125 to MG-127, MG-134 |
| Appendix C.15 and C.16 | How the systems meet; open items | MG-258; section 5 |

### 3.2 The acceptance lists (roadmap Gate 2, criterion 3)

- **Sub-games (section 8 and p25).** Pink-slip racing MG-145 (with MG-146, MG-147, MG-240 to MG-242); the Night Stalker's race MG-148; Concrete Jam MG-149; the Bolt Club MG-058; the dojo circuit MG-150; the Smelter Pit MG-060; Starlight Bowling MG-151; Midget Darts MG-152; the Cradle Death Race MG-057; Cradle Carnage MG-153 to MG-156; Project TOMORROW MG-157 to MG-161 (with MG-038, MG-050, MG-134); Citizen Strike MG-053 and MG-162 to MG-168. The dance and skate competitions of Appendix C.8 are MG-218 and MG-220.
- **Enclave loops (p6, p7).** All seven: MG-077, MG-079, MG-081, MG-083, MG-085, MG-087, MG-089.
- **Monsters and bosses (sections 4, 6 and 7; C.14).** Velociraptor MG-047; Giant Movie Anaconda MG-118; Bengal Tiger MG-119; Evil Killer Clown MG-120; Giant Vampire Bat MG-121; Mutant Toads and Plague Sensei MG-072; Albino Sewer Croc MG-073; Megalodon MG-040 and MG-256; Movie Kraken MG-040; Concrete Trophy-Hunter MG-122; Crater Graboids MG-054; Trillionaire Wolfman MG-123; Scrapyard Blob MG-124; Barnacle Davey MG-075; Kuthulu MG-134. The Iron Cradle's oddities: Ruby MG-065, Chopper MG-066, the Giant Robot MG-067. Lairs: MG-255.
- **Faction strongholds (section 5).** Castellano MG-091 and MG-080; Bratva MG-092; Kuro-Kai MG-018 and MG-082 (MG-093); Red Lotus MG-094 and MG-084; Eclipse MG-095 and MG-076; Sovereign Crown MG-096 and MG-078; Troop 66's tables MG-097; 4th Reich MG-050 (MG-098); BlackStone MG-099; Chosen Ones MG-100; Black Cats MG-101; White Hoods MG-102; Cave Emirate MG-049 (MG-103); Lab Coat Cabal MG-052 (MG-104); Men In Suits MG-051; Peninsula Club MG-019; the Rigged Palazzo MG-033; the Deadstock Cartel MG-109; the Iron Hogs MG-110; the Scrappers MG-056 and MG-254; the Loose Cannon Precinct MG-115. The joinable gangs' HQs are MG-203.
- **Sandbox systems (sections 7 and 10; Appendix C).** Every section 7 system has a row (MG-128 to MG-143). Section 10's Bates systems are MG-171 to MG-175. Every Appendix C system, C.1 to C.14, has rows (section 3.1 above).
- **Boss arenas.** The Mission Designed to Fail's arena MG-006 (not used); Cradle Carnage's four arenas MG-153 to MG-156; the Smelter Pit MG-060; Davey's duel ground MG-075; Kuthulu's storm arena MG-134; the Citizen Strike arenas MG-163 to MG-167.
- **Vehicle-related venues.** Chop shops and weld bays MG-061; the crusher MG-062; the freeway crane MG-063; tuner garages MG-147; racing gangs' garages MG-242; the Abandoned Garage's bay MG-002; showrooms, flight schools and marinas MG-213, MG-215, MG-238, MG-239; the vehicle hobby stores MG-224 to MG-229 and MG-233; base bays MG-206 to MG-208; the monorail MG-014; blimp masts MG-015; the Air Force Base MG-034; Sub-Pen 09 MG-038; the Eclipse's sub berth MG-095; the pneumatic tube MG-162.

Every row has a footprint class, a length, or "n/a" with its reason (criterion 4). Every row's era names its 19.4 row, or says there is none and why (criterion 2).

## 4. Page-by-page sweep

The sweep read every page of the v2.12 PDF. Pages 1 to 43 carry the same numbers in v2.4 and v2.12 (section 1.1).

| Page | What is on it | MG rows, or "nothing spatial" |
| --- | --- | --- |
| 1 | v2.12 addendum; high concept; "No Funny Money"; naming pin; protagonist table (C-Note) | MG-001, MG-058 (the addendum's Bolt Club line); the rest is nothing spatial (rows 1 to 5) |
| 2 | Protagonists 2 and 3; Act 1; the Day 10 Collision; the Abandoned Garage; the mass text | MG-002 to MG-005, MG-037 |
| 3 | Act 2 (the Garage HQ, the Mission Designed to Fail), Act 3 (Supermax Island), Act 4 | MG-001, MG-002, MG-006 to MG-008 |
| 4 | Act 4 endings; section 4 intro; districts 1, 2 and 3 (district 3 printed twice) | MG-002, MG-008 to MG-030 |
| 5 | Districts 4 to 9; the Iron Cradle spotlight | MG-007, MG-031 to MG-058, MG-060 to MG-067, MG-070 to MG-075 |
| 6 | The Death Race; the Scrapyard Hubs; the enclaves (Latin Town, the Hood, Little Italy) | MG-057 to MG-069, MG-076 to MG-081 |
| 7 | The enclaves (Little Okinawa, Chinatown, the Powderkeg, the Trailer Park); genre-switching; section 5 intro; the first three houses | MG-018, MG-082 to MG-093, MG-100, MG-103, MG-150 |
| 8 | Red Lotus, Eclipse, Crown, Troop 66; the mid-tier table | MG-049, MG-050, MG-052, MG-094 to MG-104 |
| 9 | The low-tier table; the Act 4 fronts | MG-019, MG-033, MG-051, MG-105 to MG-115 |
| 10 | The Bolt Club; section 6 and the first six hunts | MG-047, MG-058, MG-059, MG-072, MG-076, MG-085, MG-117 to MG-121, MG-125 to MG-127, MG-133 |
| 11 | The croc, the Megalodon and Kraken, the bonus horrors; section 7's opening, sky playground, cosplay, chrome, the abyssal bosses | MG-040, MG-054, MG-060, MG-073 to MG-075, MG-122 to MG-124, MG-128 to MG-136, MG-160 |
| 12 | Sneakers: the wall, the shoe-shine thrones, the six sources | MG-021, MG-029, MG-078, MG-107, MG-109, MG-137 to MG-139, MG-149, MG-151 |
| 13 | The escalation matrix (Tier 6, unsealing spirits, roaming skins, the Hall of Exploits); section 8's intro and gang seeding | MG-011, MG-015, MG-021, MG-029, MG-045, MG-129, MG-131, MG-135, MG-140 to MG-144 |
| 14 | The sub-game table | MG-053, MG-057, MG-058, MG-060, MG-133, MG-145, MG-149 to MG-153, MG-157 |
| 15 | Darts and bowling; the parlour leagues; the Bolt Club, dojo and Smelter Pit league | MG-058 to MG-060, MG-150 to MG-152 |
| 16 | Fighting brackets; Concrete Jam at the Gold Cage | MG-078, MG-149, MG-150 |
| 17 | Concrete Jam squads; street racing intro; Tier 1 | MG-145 to MG-147, MG-149 |
| 18 | Tiers 2 and 3; pink slips and the Welcher; the Night Stalker; Project TOMORROW, the foundry pit and the reactor heist | MG-038, MG-050, MG-062, MG-111, MG-145, MG-147, MG-148, MG-157, MG-158 |
| 19 | Mech hardpoints and part sites; the heavy-armour gauntlet; Kuthulu; ejection and dredging | MG-017, MG-034, MG-043, MG-061, MG-134, MG-157, MG-159 to MG-161 |
| 20 | Kuthulu's return; Cradle Carnage and its four arenas | MG-054, MG-057, MG-061, MG-134, MG-153 to MG-156, MG-160 |
| 21 | Cradle Carnage's bracket table | MG-153 (the brackets' gimmicks, the ticket booth); otherwise nothing spatial |
| 22 | Troop 66's and the Night Stalker's rigs; Citizen Strike, Gill Bates, the Pavilion, the tube | MG-020, MG-028, MG-053, MG-153, MG-162 |
| 23 | Citizen Strike brackets, Gill Bates's skybox, killstreaks; the MY Sovereign | MG-053, MG-066, MG-163 |
| 24 | Hacienda Blanca, Boneyard 141, Pier 04, Atom-Ville '58; the Root Key; section 9 | MG-020, MG-053, MG-089, MG-092, MG-164 to MG-169 |
| 25 | Section 10: the two eras and the taste-tests; Bates, its vaults, its robots, Bates Juice | MG-058, MG-116, MG-145, MG-146, MG-149, MG-151, MG-170 to MG-176 |
| 26 | The Regulator and the R-800; section 11 opens | MG-176 to MG-178 |
| 27 | The Kingpin's fate matrix | MG-036, MG-088, MG-178, MG-179, MG-188 |
| 28 | Beats 1 to 2C (the flashbacks) | MG-088, MG-178, MG-179 |
| 29 | Beats 3 to 10 (the lineup, the Bates rips, the arsenal) | MG-088, MG-172, MG-173, MG-179 to MG-183 |
| 30 | Beats 10 to 14 (turf, training, the seaplane, the diner) | MG-088, MG-116, MG-179, MG-184 to MG-187 |
| 31 | The end of beat 14; Chapter 1 systems summary | MG-116, MG-181 to MG-184, MG-186, MG-187 |
| 32 | Section 12: C-Note's beat table, beats 1 to 9 | MG-189 to MG-193, MG-195 |
| 33 | Beat table, beats 10 to 16; Club Exit | MG-007, MG-116, MG-189, MG-194 to MG-196 |
| 34 | Beat 6 and 7 exchanges; beat 8; beat 9 begins | MG-191 to MG-193 |
| 35 | Beat 9 (Rabbit, the pursuit); beats 10 and 11 | MG-193 to MG-195 |
| 36 | Beats 11 to 14; the gags begin | MG-007, MG-116, MG-189, MG-195, MG-196 |
| 37 | Gags 4 to 10 | MG-189, MG-190 |
| 38 | Cast matrix 1 to 6 | Nothing spatial (the characters are kept by row 138; no place is named) |
| 39 | Cast matrix 7 to 14 (Romeo, Miss Odessa, Cardinal, Cobalt, Brandi, Rourke, Teague, Fenwick) | MG-197 |
| 40 | Cast matrix 15 to 19 (Josie, Roz, Yesi, Bernie, Lo Pike); who clashes with whom; Dre's arc | MG-197 |
| 41 | Crime-movie canon (first half) | Nothing spatial (row 139) |
| 42 | Crime-movie canon (second half) | Nothing spatial (row 139) |
| 43 | Appendix A changelog; Appendix B open items | Nothing spatial (row 139) |
| 44 | Appendix C header and version notes; C.1 pitch, tone rules, core loop | MG-198 |
| 45 | C.1 recruitment methods; the venues; collection | MG-198 to MG-200 |
| 46 | C.1 the Little Black Book, ranks, perks | MG-198 |
| 47 | C.1 events, canon fit; C.2 pitch, joining, when a mission can be invaded | MG-198, MG-201, MG-204 |
| 48 | C.2 the invader's match, gang kits, ranks, the Street Boss | MG-201 to MG-204 |
| 49 | C.3 pitch, the four sizes | MG-205 to MG-208 |
| 50 | C.3 getting a plot, skyscraper floors | MG-208, MG-209 |
| 51 | C.3 bigger base, raids; C.4 how a feud starts and ends | MG-209 to MG-211 |
| 52 | C.4 fairness; C.5 the Bolt Club; C.6 design goal and rule | MG-207, MG-210 to MG-212, MG-214 |
| 53 | C.6 where the money goes, upkeep, hauls; C.7 rule | MG-213 to MG-215 |
| 54 | C.7 what needs a cert; the ladders | MG-215 |
| 55 | C.7 ladders, never certifiable, how it plays; C.8 rule and the ways to get gear | MG-215 to MG-217, MG-222 |
| 56 | C.8 gear per game (dance and skate), Citizen Strike; C.9 part categories | MG-217 to MG-223 |
| 57 | C.10 rule and stores 1 to 10 | MG-224 to MG-233 |
| 58 | C.10 stores 11 to 17 (the Poacher's shop among them) and store rules | MG-117, MG-234 to MG-239 |
| 59 | C.11 gang street racing; C.12 pitch | MG-240 to MG-243 |
| 60 | C.12 identity, ranks, the contract board | MG-243 |
| 61 | C.12 special contacts, the nine hotels, canon fit | MG-243 to MG-251 |
| 62 | C.13 store relocation, Crime Level, special areas | MG-252 to MG-254 |
| 63 | C.13 persistence; C.14 rule, concept sheets | MG-255, MG-256 |
| 64 | C.14 boss tiers, how a hunt plays, trophies | MG-208, MG-255 to MG-257 |
| 65 | C.14 trophy table; C.15 | MG-200, MG-257, MG-258 |
| 66 | C.16 open items | MG-258; section 5 |

## 5. Open questions (flagged, not decided)

Numbers continue from Gate 1's (OQ-01 to OQ-23). Each is a gap or a clash in the GDD that a later gate would otherwise have to guess at. None is decided here. Where a later map gate may propose an answer, the owner column says so.

| ID | Question | Why the GDD leaves it open | Owner | Rows |
| --- | --- | --- | --- | --- |
| OQ-24 | Where is "Harbor Bayou & Ravines"? | p10 names it only as the anaconda's ground, and no Gate 1 area holds a bayou. 19.4 row 101 pools the anaconda in PG-03.L5 (Docks and Trench), while roster v3's spawn turf "Harbor Bayou & Reserve swamps" also ties it to the Reserve's swamps | GDD thread; Gate 6 proposes the ground | MG-118 |
| OQ-25 | Where do Cradle Carnage's arenas stand? | p20 says "The Iron Cradle hosts Cradle Carnage", yet "Pier 13 Container Graveyard" reads as the Docks and "Bunker Zero Crater" (with Graboid tremors) as Sector 51. "Dead Mall & Condemned Plaza" has no area at all | GDD thread; Gate 70 proposes | MG-154, MG-155, MG-156 |
| OQ-26 | Are Citizen Strike's five live-fire arenas real sites across the city, or stages inside the Velvet Bunker? Where does the MY Sovereign hold its station? | p22 places the championship "beneath Restricted Sector 51 inside The Velvet Bunker", while p23 and p24 describe a yacht offshore, a Latin Town estate, an Iron Cradle yard, a Docks freighter and a Sector 51 crater. The roadmap (Gates 40, 49, 58, 61) already treats them as real sites | GDD thread | MG-053, MG-163 to MG-167 |
| OQ-27 | Where are the Black Cats' tenement rooftops? | p8 names no area. The tenements are in the Iron Cradle (p5), but the Cradle is zero-cop and the Cats raid police armories | GDD thread and story thread (FS-08) | MG-101 |
| OQ-28 | Where is the White Hoods' swamp sawmill, and which swamp? | p8 names only a swamp sawmill, and no Gate 1 area is a swamp. Roadmap Gate 55 says "the swamp sawmill if placed here" (the Reserve) | GDD thread and story thread | MG-102 |
| OQ-29 | Where do the Boomers and the "Boomer HOA" live, in a city with "zero suburbs"? | p9 and p12 give them golf carts and an HOA, and p15 and p16 put them in "Suburban" brackets, but section 4 bans suburbs (FG-01) | GDD thread | MG-107 |
| OQ-30 | Where is the museum with the cursed sarcophagi? | p13 names a museum, but no section 4 district lists one | GDD thread; the area gates propose | MG-142 |
| OQ-31 | Where is the luxury mall of the Purse-Head Moms' drops, and is it a different building from Cradle Carnage's Dead Mall? | p9 and p20 name two malls, neither with an area | GDD thread | MG-105, MG-154 |
| OQ-32 | Where does the Traveling Circus pitch, and how often does it move? | p11 and p13 name the circus and its wagons but no lot. Under MD-09 its moves recur on the world clock | GDD thread; Gate 73 proposes lots | MG-131 |
| OQ-33 | Does Atlantis have a way in? | p5 calls it "100% Unenterable", but C.6 sells a sub "to reach the trench, Atlantis's service hatch and the Abyssal bosses" | GDD thread | MG-074 |
| OQ-34 | Is the Poacher's Butcher Shop in Little Italy, as p10 says, or on Cold Row in the wider Docks, as C.10 says? | p10 says "behind a Little Italy meat locker"; C.10 says "Cold Row, Docks (MI-006, MA-12)". MI-006 runs through MA-14, MA-13 and MA-12, so both can hold if the shop stands at Cold Row's Little Italy end. This reading needs confirming | GDD thread | MG-117 |
| OQ-35 | Which airfield is Wingman Aviation "by", and where are the dealers and collection points for each certification ladder? | C.10 puts it in Paradise Strip "by the airfield". The Coastal Air Force Base is in Paradise Strip (MA-09); the civil coastal airfield is MA-32, whose district is open (Gate 1 OQ-20). C.7's military-ground ladder has no roster entries (C.16, "Roster gap") and no dealer | GDD thread; Gate 75 proposes | MG-215, MG-239 |
| OQ-36 | Which abandoned subway station holds the Alibi Below, and should canon district L6 have a hotel? | C.12 gives "an abandoned subway station ... reached through the sewers". The bricked-up L1 station is sealed (FG-51), and Sunken Station Zero holds the Bolt Club. C.12's "one per GDD district" leaves L6 (Chinatown and Little Okinawa) without a hotel and puts two in L8 (Gate 1 section H) | GDD thread | MG-243 to MG-251 |
| OQ-37 | Do Project TOMORROW's parts come from all eight of canon's districts? | p19 says "across all eight districts", but its examples name none in L1 (Old Downtown and the Hood) or L6 (Chinatown and Little Okinawa), and the bore drill and the naval railgun have no source | GDD thread; Gate 72 proposes sites | MG-159 |
| OQ-38 | What stands of the Sector 51 Breeder Lab in Era 1? | p18 names it only as a core site. 19.4 row 122 parks Project TOMORROW, while row 43 keeps the test range as Era 1 world | Story thread (19.4) and Gate 9 | MG-158 |
| OQ-39 | **Hard limit (R-8).** How do Troop 66's scouts take part in the fighting sub-games without any scout being hurt? | The GDD seeds the troop as bosses in hand-to-hand and vehicle combat: "pint-sized judo prodigies and their buzzsaw bot" (p16; C.5), the "Thin Mint Mincer" in Cradle Carnage (p22), the [TP66] clan in Citizen Strike (p23), the "cookie-factory warehouse loader" in the mech gauntlet (p19), plus the sports leagues. The map builds the venues only, and gives no scout a fixed place inside a fight arena. Whether a scout only pilots from a booth, or only plays the non-contact games, is not the map's to decide | Rachel, with the GDD thread | MG-058, MG-150, MG-153, MG-161, MG-053 |
| OQ-40 | **Hard limit (R-8).** Does section 12's beat 9 stand as written? | "Rabbit, about 17" drives a police pursuit that "ends in a crash against a barrier", and "The kid is arrested" (p35). 19.4 row 137 keeps the beat out of the story, but it is still GDD text. The map draws no route for it | Rachel, with the GDD thread | MG-193 |
| OQ-41 | Where does Corbin Rook's "secret streetball squad" play, and is the "Old Downtown 3v3 Pickup" (p25) the Gold Cage? | p12 and p17 name the squad ("Thin Mint Mafia & Gable", the secret finals) but no court. The Gold Cage is in the Hood, which is inside Old Downtown, so the pickup is read as the same court | GDD thread | MG-139, MG-149 |
| OQ-42 | Where does the Trillionaire Wolfman hunt? | p11 lists him under "Multi-District Spawns" with no ground; C.14 adds only "full moon"; 19.4 row 105 pools him in L3 (the Cliffs) | GDD thread | MG-123 |
| OQ-43 | Do the martial-arts dojos stay human? | C.16 assumes so, "since only the Fist Club was named". The answer changes the dojos' fit-out, not their sites | Rachel | MG-150 |
| OQ-44 | Which gangs can players join? | C.2 names the street crews and the six houses; C.16 leaves the sci-fi factions open. Each joinable gang needs corners, a drop point and an HQ | Rachel, with the GDD thread | MG-201 to MG-203 |
| OQ-45 | Are the "velvet lounges" one chain or many places, and where are they? | p6 puts velvet lounges in the Hood; C.1 assigns workers to "a Velvet Lounge" as one venue among others | GDD thread | MG-078, MG-199 |
| OQ-46 | Does Troop 66 have a cookie-factory warehouse, and is it the warehouse of story canon's cookie-wall encounter (D-85, SF-21)? | p19 names only the troop's "cookie-factory warehouse loader" | Story thread and GDD thread | MG-161 |
| OQ-47 | Hacienda Blanca is "Confiscated": by whom and when, and does it stand in Era 1? | p24 gives no date or owner | GDD thread and story thread | MG-164 |
| OQ-48 | How do the GDD's single events recur (MD-09, "no one time events")? | Some GDD events are worded as happening once: the Night Stalker handing over the Prototype Beak Mk. I (p18); hauling Kuthulu's carcass "onto the pier" (p19, p20); Uncle Slag's Winner's Contract (p20); the Root Key grand prize (p24); the reactor heist "from one of three sites" (p18); the midnight boutique raffle (p12). The map keeps every site permanent and reads every appearance as recurring on the world clock, as C.14 already does for bosses. How each system recurs is the GDD thread's to decide | GDD thread | MG-139, MG-148, MG-134, MG-153, MG-168, MG-157 |
| OQ-49 | Where are military jetpacks kept to be hijacked? | p11 says only "Hijack military jetpacks" | GDD thread | MG-128 |
| OQ-50 | How many Ripperdoc "underground clinics" and back-alley clinics are there, and where? | p11 and p14 give no sites; C.10 places one (Chrome & Co., in Chinatown) | GDD thread; Gate 75 proposes | MG-133 |

## 6. Record (self-check)

- **Written** 7 December 2026: version 1, against roadmap version 6, Gate 2.
- **Criterion 1 (sweep).** Every page of the v2.12 PDF, 1 to 66, was read and appears in section 4; pages with nothing spatial say so. v2.4 was compared page by page (section 1.1).
- **Criterion 2 (eras).** Every row's era is taken from DOC-04 19.4 by row number. Rows with no 19.4 row (Appendix C, D-81's activities, Sunken Station Zero) say so and give their source. Places that stand in Era 1 only on the map's reading are marked "map's reading", for Gate 9. The rev 212 wording of rows 52, 96, 119 and 126 was taken from SRC-12, because the local file named for rev 212 still has the older wording. A critic with access to the live DOC-04 tab should confirm those four rows (program R-9).
- **Criterion 3 (lists).** Section 3.2.
- **Criterion 4 (footprints).** Every row has S, M, L, XL, a route length, or "n/a" with a reason. Route lengths and some classes are first estimates marked "provisional"; Gates 5, 8, 16 and 69 fix them.
- **MF-025.** Section 1.5: this inventory follows the first district-3 printing, with the Terrarium.
- **Decided here.** Only how the inventory is drawn up: the row list, the footprint estimates, and which printing of p4 to follow. No site is placed.
- **Proposals, not canon.** Areas marked "map proposal" or "map's reading", and all Appendix C sites (placeholders, in the GDD's own words).
- **Waiting on others.** OQ-24 to OQ-50: Rachel (OQ-39, OQ-40, OQ-43, OQ-44), the story thread (OQ-27, OQ-28, OQ-38, OQ-46, OQ-47) and the GDD thread (the rest).
- **Gate 1 ledger.** Section 2.2 meets MF-099 (a6 M-4, "GDD landmarks by district beyond the Cliffs (Gate 2's job or add)").
- **Out of scope.** Some of Rachel's MD-01 to MD-06 asks are not in the GDD: private islands for sale, big-game hunting country, and the collecting families beyond sneakers and skins. Their own gates (61, 71, 76, 77, 78) carry them through the map idea ledger, so they are not inventoried here. MG-221 is the one exception, because Appendix C.8's skate competitions depend on the parks.
- **Hard limits.** No row places harm to a minor, anything on Stein Island, Gill Bates on Stein Island, or a scout who is hurt, recruited or partnered. The two places where GDD text comes close to a limit are put to Rachel (OQ-39, OQ-40). Nothing is sanitised (D-58).

## 7. Gate record

- **Attempt 1:** fresh critic (Opus 5.5, max), **PASS**, 0 Required, 11 Minor (MF-118 to MF-128, for Gate 98). Findings: `../reviews/gate-02/findings_a1.md`.
- **Passed, 7 December 2026, about 08:35Z.** Progress 2 of 100.
