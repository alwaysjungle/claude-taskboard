# Gate 8: Vertical layer stack (version 2)

**Version 2 answers attempt 1 (reviews/gate-08/findings_a1.md: 2 Required, 9 Minor).** One line per finding:

- **R-1, coverage.** Three new layers hold the places below the ground that version 1 missed: UL-56, MG-046's genetics lab under MI-019's fake boulder in the Overgrown Reserve (MA-17; row 42, Era 2 rumour, PG-03.L8; nothing on the Era 1 map); UL-57, the Iron Cradle's oldest foundry pit (FG-96, MG-157; MA-15); and UL-58, MS-069's garage down to P3 under the glass tower (MA-03). Each has a footprint, a depth band, an entrance, the 5 m check and a condition in section 9.8. The scan now runs version 1's words and a wider list over all 535 FG, MG and MS rows; every hit was read by hand, and section 9.2 publishes all 203 hits with the words each matched (93 of them found by the wider list alone). Sections 9.1 and 9.2 are rewritten.
- **R-2, Sunken Station Zero (MI-036, MG-058).** Option (a): the four 1892 cars now stand in the station's own sunken trackway beside the tilted platform, their floors 1.0 m or more below it and their low end in 1.0 m of black water. The kiosk stair lands on the platform beside the first car, 1.0 m from its end (the doorman); the ring is the second car, and the platform outside its open doors stands 5.4 m or more above the water, room for the crowd. Critic B's Fix ("below platform level") holds. The lower tunnel, and the four join rows it needed, are gone. The 5 m check was re-run (section 4: 49 pairs, 28 joins, 21 clear, none collides), and section 4.7 and the Fix line are updated.
- **M-1 (MF-265).** Section 3.1 prints every era cell whole; version 1 cut nine of them at the first full stop.
- **M-2 (MF-266).** Section 5.2 prints the counted figures of the cellar layers under MA-01, MA-12 and MA-14 (UL-25, UL-33 and UL-34), and says that MA-20's figure includes UL-16's fuel silos (MG-156).
- **M-3 (MF-267).** Sections 5.1 and 5.2 now count plan area: each layer's built parts are joined in plan before they are measured, so the mine counts 6.00 km² (its floor area, with both levels, is 6.16 km², given beside it), and the built total is 6.71 km² in plan.
- **M-4 (MF-268).** The drawing adds an overview of the south of the map (y 0 to 16.6) with the six layers that lie there (UL-23, UL-24, UL-38, UL-52, UL-53 and UL-54), and section 2 says so.
- **M-5 (MF-269, with MF-264).** Section 11 gives the drawing's size as `svg8.py` writes it, 72,434 bytes, and says plainly that a stored copy may differ from it only by a metadata block that the upload adds (version 1's stored 69,991 bytes were the script's 62,217 plus a 38-byte attribute and a 7,736-byte `<metadata>` element).
- **M-6 (MF-270).** The station is larger: the tilted hall is 100 by 30 m, and with its booking hall and bricked stubs it covers 0.63 ha in plan. MG-059's class M is "part underground"; the scrap dealer's yard over it is the rest, which Gate 49 draws (section 9.8).
- **M-7 (MF-271).** UL-41 now cites MG-125 and FG-114 (the Cliffs' fighting pits), UL-22 cites MG-139 (the harbour floor) and UL-24 cites MG-159 (the Deep-Trench Ballast Treads).
- **M-8 (MF-272).** Section 9.4 names MI-070's storm culvert and MI-191's mountain mine with the gates that place them, and section 9.8 gives each a condition.
- **M-9 (MF-273).** UL-29's notes credit "the subway lines" to the roadmap's Gate 8 entry, not to FG-70.
- **Also changed.** Polygons are now sampled at their corners and along their edges as well as inside, so the depth, cover or ground figures of 23 parts of unchanged layers move a little (UL-17's least cover, for one, is 8.7 m, not 10.0 m); no layer outside Sunken Station Zero moves, and section 9.5 lists the findings ledger rows.

This is the deliverable for roadmap Gate 8 (`../01_roadmap.md`, version 6): every layer of Fortuna Bay that lies below the ground or under water, with its footprint, its depth, its entrances and its connections to the surface; the depth stack and a scripted check that no two layers collide; the footprints against Gate 7; the volume reserved for the DARPA portal ring; the M-C3-02 exit; and the era of each layer's contents. It needs Gates 2, 3 and 6, which have passed (Gate 2 version 1, Gate 3 version 3, Gate 6 version 3). It also builds on Gate 5 (version 4) and Gate 7 (version 3), both passed. The drawing is also in `gate-08_sections.svg`; the block in section 2 is the same drawing, as `svg8.py` wrote it.

**What this gate does.**

- It registers 58 layers, UL-01 to UL-58 (section 3): every layer the roadmap names, every underground or underwater row of Gates 1 to 3, and every adopted map idea with a site below the ground or under water. 54 layers are drawn as 186 parts (172 of them in solid ground and 14 in the sea or a lake). The other 4 (UL-22, UL-49, UL-50, UL-51) are bands or rules that later gates place. Every part has published vertices or a centre and radius, and a depth band in metres above mean sea level (m MSL), so that it can be measured again from this document.
- It checks every pair of parts of different layers that come within 5 m of each other in plan: 49 pairs. 28 are joined by design (a stair, a branch, a shared wall), 21 are clear by 5 m or more of solid ground vertically, and none collides (section 4).
- The pneumatic tube runs dead straight for 8.26 km from the trapdoors at the Bates pavilion (MP-014's plaza, (6.820, 23.380)) to the Velvet Bunker under Sector 51 ((10.450, 30.800)). It passes 28.8 m or more under Line 1's plaza station, 252 m in plan from the Central Reserve vaults, 1.82 km from the river tunnel, 1.79 km from the old line, and 179 m or more under the Graboids' ground. It never turns toward Stein Island (section 4.4).
- The river tunnel crosses under the river with 3.0 m or more of ground over its roof, under a river bed taken at -3.0 m MSL (section 4.5). The salt mine's 1911 level has its floor 190 m below sea level, and its 340 m level lies 313 to 320 m below. Every layer that lies over the mine is 194.8 m or more above its roof, and none comes within 46 m of its shafts (section 4.6, MF-220).
- It places 6.71 km² of built underground, in plan, under Gate 5's 15.00 km² of MA-25, within every area's U figure, and leaves Gate 5's budget unchanged. Every entrance lies in the area it belongs to (section 5). Sunken Station Zero stands under the junkyard (MA-33), as adopted ideas MI-036 and MI-079 put it, and not in the box Gate 7 drew for it: that is conflict MC-13 (section 5.4).
- Sunken Station Zero is drawn as adopted MI-036 has it: the hall sunk and tilted 8 degrees, the four 1892 cars in its own sunken trackway beside the platform with their floors 1.0 m below it and their low end in 1.0 m of black water, the kiosk stair landing at the first car (the doorman), the ring in the second car with standing room on the platform outside its open doors, and the vent shaft 40 m from the kiosk (sections 3.2 and 4.7).
- It reserves the volume for the DARPA portal ring and places nothing in it (section 6), draws the M-C3-02 exit with grid points (section 7), and gives each layer's era by its DOC-04 19.4 row (section 8).
- It raises conflict MC-13 (its row rewritten in version 2 for the redrawn station) and open questions OQ-144 to OQ-147 (section 9).

**Status.** Version 2, draft for review, 8 December 2026. Every footprint, depth, route and entrance here is a map proposal, unless a row cites canon (FG, MS) or the GDD (MG), and each layer's status line says which. Questions owned by Rachel were decided under MD-12 and are marked so. Questions for the story thread are marked as waiting on it. Nothing here is presented as canon that is not.

## 1. Header, sources and method

### 1.1 Sources read

- **01_roadmap.md (version 6):** C0 (a) to (g); Gate 8's entry (deliverable; acceptance 1 to 5); and the later gates that use the layers: 9 (eras), 15 (the river tunnel and road tunnels), 16 (rail, subway and the tube), 17 (waterways), 23, 28, 34, 45, 49, 52, 58, 59, 61, 62, 63 and 64 (the area gates that hold layers), 70 and 71 (arenas and hunting grounds), 88 (the portal ring once story Gate 94 places it) and 93 (layer maps).
- **00_program.md (version 3):** rules R-1 to R-9, section 3 (including step 8, the research-team escalation, which does not apply to a first attempt), and MD-01 to MD-15. The ones used most here are MD-01 (depth to get lost in), MD-07 (a complete draft), MD-09 (no one-time events: the sinkhole's collapse is an Era 2 state, not an event), MD-12 (no blockers) and MD-13 (MI-171's casing).
- **Gate 1 (version 7):** the FG rows, above all FG-03 (surface and non-surface layers), FG-51 (the L1 seal on the station's street door), FG-116 (the M-C3-02 exit), FG-30, FG-42, FG-67, FG-68, FG-70, FG-71, FG-114 and FG-121; the area list (MA-25 underground, MA-26 seabed); and OQ-12, whose working assumption quotes DOS-02 L1 for the reserved volume.
- **Gate 2 (version 1) and Gate 3 (version 3):** every MG and MS row that lies underground or under water, with its DOC-04 19.4 row and era as Gate 2 carries them, and Gate 2's footprint classes (S under 1 ha, M 1 to 10 ha, L 10 to 100 ha, XL over 100 ha). Section 9.2 lists every row that matches the brief's search words or the wider list that version 2 adds, with the words it matched and the layer that holds it or the reason none does.
- **Gate 4 (version 3):** rules 17.3, 17.6 and 17.8 (submarines, the Cliffs' boathouse caves at water level, the narco-sub route) and VT-31 (submersibles).
- **Gate 5 (version 4):** section 1.2 (the counting rule: underground routes at length times width), section 4 (U, the underground plan area per area, 15.00 km² in all), MI-084's mine (3.0 km² under MA-21 and 3.0 km² under MA-12) and section 4.1.
- **Gate 6 (version 3, passed):** the terrain and water-depth fields, the river (GEO-33), the gorge (GEO-36), the gorge head and the breakers' slip (GEO-37), the bay floor (GEO-09), the depth bands (GEO-23 to GEO-29), the Maelstrom (GEO-31), the lakes (GEO-68 to GEO-70), the islands (GEO-20), the cave mouth (GEO-15), section 7.4 (the flooded drain canals left to this gate) and every GEO row a layer cites.
- **Gate 7 (version 3, passed) and `gates/gate-07_layout.svg`:** the area vertices (section 3.1), MA-25's seven footprints (section 3.3), the places MP-001 to MP-034 and the seal sites, and its conditions for this gate (section 12: the footprints, the mine's two footprints meeting, the drains above the mine, the river tunnel at MP-031 and FG-116's brownstone, MP-010, over MA-01's footprint).
- **02_findings_ledger.md:** MF-084 (OQ-12's wording), MF-118 (the sunken vault access), MF-140 (a Hype Row vault), MF-190 (underground shares), MF-220 (the drains above the mine), MF-230 (the flooded drain canals' outfalls), MF-264 (the drawing's bytes) and MF-265 to MF-273 (attempt 1's Minor findings), answered in section 9.5.
- **reviews/gate-08/findings_a1.md:** attempt 1's findings on version 1 (verdict REVISE: R-1 and R-2 Required, M-1 to M-9 Minor, O-1 to O-4 Optional), answered in the header note above and in section 9.5.
- **working/conflict_register.md** (MC-01 to MC-12; MC-05 names the robot club) and **working/map_idea_ledger.md** (every adopted idea with an underground or underwater site, with its critics' Fix lines; section 9.4).
- **Earlier gates' working files:** Gate 6's fields (`fields.npz`) and polygons (the same files Gate 7 used), and Gate 7's area scripts (`/tmp/g7work/scripts3/`), copied into the working folder and only read. The data files are byte for byte the originals; in five of Gate 7's scripts the one line that names a folder was pointed at the copies, and nothing else changed. Neither gate's out folders were touched.
- **Story facts** are used only through Gate 1's FG rows and Gate 3's MS rows. The story Claude Doc was not opened. No story source is cited directly.

### 1.2 Method

- **Grid.** Gate 6's provisional grid, as Gate 7 uses it: x runs 0 to 12 km west to east and y 0 to 33.7167 km south to north. 1 km squares are lettered A to L and numbered 1 to 34; the square of a point is the letter of floor(x) followed by floor(y) + 1. Gate 10 fixes the grid. Coordinates are in km; a point set to the metre is given to three decimals and a point measured along a line to four.
- **Ground and water.** Ground heights are Gate 6's terrain field (50 m cells, read by bilinear interpolation over land cells; the field has no value over water or on the islands). Sea depths are Gate 6's depth field, in metres below chart datum, which is taken as mean sea level. The river's bed is taken from GEO-33 (section 4.5), the lakes' surfaces from GEO-68 to GEO-70, and the islands' rock from GEO-20.
- **Layers and parts.** Each layer is one or more parts. A part is a line with a width (a tunnel), a polygon (a chamber, a zone or a site), a circle, or a vertical shaft. Each part has a depth band: fixed heights in m MSL; a depth below the ground at each point; for a line, heights at its vertices interpolated along it (its invert, with the crown at the invert plus the part's height); or, for the one tilted chamber (Sunken Station Zero's hall, new in version 2), a floor that falls at a fixed slope from a given edge. Section 3 gives, for each part, its footprint, its size, its band in m MSL, the depth of its floor below the ground, its cover (the least ground over its crown) and the ground height over it, each from samples across the part (every 10 m along a line). Version 2 also samples each polygon's corners and edges, which version 1 left out; that moves a few figures by a metre or so (section 9.5).
- **Clearance rule.** Two parts of different layers collide if they come within 5 m of each other in plan and, anywhere in the region where their 5 m buffers overlap, the vertical gap between their bands is under 5 m. The region is sampled on a grid no coarser than 4 m (and at least 25 by 25 points), so that long, thin overlaps are sampled along their whole length. A pair that meets by design (a stair, a branch, a shared wall) is a declared join; it is listed, but not counted as a collision. Parts of one layer are not checked against each other, except the twelve smuggling tunnels (section 4.2). Layers in the sea or a lake lie in open water and are not checked.
- **Zones,** used in rules for later gates: Zone 0 is 0 to 6 m below the ground (cellars, shelters, small drains); Zone 1 is 6 to 25 m (sewers, catacombs, flood tubes, stations); Zone 2 is deeper under the city (the deep subway, the tube's low run, the vaults' lowest levels, the Velvet Bunker); Zone 3 is the mine, 190 m and more below sea level.
- **Counting.** Gate 5 counts the underground at its plan area: routes at length times width, chambers at their floor area, and the mine at its worked plan. From version 2, each layer's built parts are joined in plan before they are measured, so ground that two parts of one layer share (the mine's two levels, a stair over a hall) counts once; the floor area, which counts each level, is given beside it in section 5.2 (MF-267). Cellar zones are counted at their cellars and passages (the layer's own figure), not their whole footprint. Natural ground, fill, voids and the reserved volume are not built and not counted. A part that runs under the sea beside a coast is counted under the area its entrance serves. Shares are given against each area's U, which answers MF-190.
- **Scripts** (in the working folder, each run with `python3 -I`): `common8.py` reads Gate 6's fields and Gate 7's areas; `geom8.py` builds the parts; `layers8.py` and `layers8b.py` hold every layer; `checks8.py` runs the collision check and the checks of sections 4 to 6 and writes `results.json`; `svg8.py` draws section 2; `cover8.py` makes section 9.2's coverage list, and `nolayer_v2.py` holds the reasons for the rows that version 2's wider search found; `build_mi2.py` rebuilds the idea file from the current idea ledger; and `doc8_data.py`, `doc8.py` and `doc8_w1.py` to `doc8_w4.py` write this document from those outputs, so that the numbers in the text are the scripts' numbers.

## 2. Plan and sections (SVG)

The drawing shows, on Gate 7's area outlines and Gate 6's coast and water:

- a plan of every layer's footprint, coloured by zone, with Gate 7's seven MA-25 footprints as dashed outlines, the eight seal sites as squares, and an inset at a larger scale for Old Downtown, the Hood and the gorge, where the layers are thickest;
- the M-C3-02 exit (FG-116) as a green line from the brownstone (MP-010) through the catacombs to the flood tube's outfall;
- six vertical sections with their lines marked on the plan: A-A along y 23.30 through Old Downtown and the Hood (the reserved volume, the old line, the station and the L1 door); B-B along the M-C3-02 exit, unfolded; C-C along the pneumatic tube from the pavilion to the Velvet Bunker; D-D along the river tunnel, unfolded; E-E along x 0.50 through the salt mine; and, new in version 2, F-F through Sunken Station Zero, cut along its cars at y 25.4435 and looking north (the tilted hall, the platform, the four cars and their floors, the black water, the kiosk stair and the vent shaft);
- an overview of the south of the map, y 0 to 16.6, below the main plan's edge, with the six layers that lie there: UL-23, UL-24, UL-38, UL-52, UL-53 and UL-54. Version 1's plan stopped at about y 17 without saying so (MF-268).

Sections are drawn with the ground line from Gate 6's field and each layer's band where the section passes through or within a few metres of it. Their vertical scales are exaggerated and stated on each. Section F-F draws the parts that lie north of its cut (the booking hall, the west stub, the kiosk stair, the vent shaft and the platform's surface) with dashed lines. Both eras are drawn; section 8 says what shows on the Era 1 map.

```svg
<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="1800" viewBox="0 0 1000 1800" font-family="Helvetica, Arial, sans-serif">
<style>.h{font-size:11px;font-weight:bold}.l{font-size:8px;fill:#222}.t{font-size:8px;fill:#333}.s{font-size:8px;font-weight:bold}.sb{font-size:10px;font-weight:bold}.g{font-size:9px;fill:#2ca02c;font-weight:bold}</style>
<text x="30" y="22" style="font-size:14px;font-weight:bold">Fortuna Bay, Gate 8: vertical layer stack (plan and sections)</text>
<g><rect x="30" y="40" width="432" height="597.6" fill="#fbfaf6" stroke="#444" stroke-width=".8"/>
<path d="M154.2 577.1L148.4 562.7L145.2 547.6L144.1 533.2L145.6 518.8L149.2 504.4L154.9 492.2L164.3 481.4L178.1 473.3L172.1 463.1L172.5 449.7L177.5 438.8L186.2 430.2L197.8 425.8L209.3 428L217.3 435.9L218.7 446.8L212.4 457.4L224.4 438.9L225.1 421.6L233.8 335.2L237.4 317.2L241.3 283.4L244.6 266.8L246.7 230.8L255 185.4L258.7 186.9L251.7 230.8L249.5 266.8L245.6 283.4L245.9 301L239.5 335.2L229.8 438.9L234.5 447.5L247.8 467L260.8 470.6L267.2 479.2L269.6 490L264.4 529.6L255 571L242.8 608.8L233.4 623.2L242.4 621.8L267.6 623.2L296.4 622.5L337.8 619.2L348.6 617.8L354.7 615.3L357.6 611.3L361.2 602.3L377.4 589.7L402.6 566.7L424.2 541.8L429.6 533.2L427.1 523.1L432.8 498.6L437.5 486.4L442.6 475.6L449 465.5L462 454L462 637.6L30 637.6L30 441.4L42.6 446.8L51.6 456.9L58.8 468.4L67.1 474.9L72.1 485.7L75.7 497.2L82.9 504.4L86.5 517L93.7 525.3L97.3 537.5L106.7 546.9L112.8 559.1L121.8 568.5L126.1 580.7L135.5 590.1L141.6 602.3L151.3 611.7L161.4 618.9L172.2 623.2L183 625.4L192 623.2L190.2 623.2L171.5 601.6L162.1 590.1L154.2 577.1ZM202.8 466.7L192 468.1L181.9 472.1L193.8 468.4L202.8 467L209.3 460.5L202.8 466.7ZM173.3 256L179.4 261.8L175.8 267.9L163.2 271.1L148.8 269.7L144.5 264.6L147 258.9L157.8 255.3L173.3 256ZM241.7 238L230.9 243.4L220.8 241.6L219.7 232.6L225.1 224.3L235.2 222.9L242.4 227.9L241.7 238ZM73.2 78.5L87.6 78.5L87.6 87.5L73.2 87.5L73.2 78.5ZM141.6 54.4L133.3 58L123.6 55.8L123.6 49L131.5 45L140.9 47.2L141.6 54.4ZM283.5 575L254.6 573.5L256.4 564.9L260 556.9L284.6 558.4L287.1 569.2L283.5 575ZM279.6 82.5L267.9 86.2L249.6 86.9L231.4 84.7L216.7 78.9L222.2 73L238.7 71.6L256.9 72.3L275.9 74.5L279.6 82.5Z" fill="#d6e8f5" stroke="none"/>
<path d="M323.4 421.6L331.7 382L367.3 364L367.3 351L359.4 347.4L354.1 347.4L355.1 320.8L353.3 282.3L283.8 283.4L289.2 248.8L282 209.2L258.1 190.2L258.7 186.9L255 185.4L254.6 187.4L253.2 186.3L210 184.5L94.8 189.9L64.2 196.6L30 196.6L30 40L462 40L462 78.5L339.6 78.5L339.6 205.6L462 205.6L462 383.6L411.6 376.4L368.4 375.3L332.4 385.1L323.4 421.6Z" fill="none" stroke="#999" stroke-width=".5"/>
<path d="M66 283.4L66 427L30 428.1L30 283.4L66 283.4Z" fill="none" stroke="#999" stroke-width=".5"/>
<path d="M263.3 283.4L353.3 282.3L355.1 320.8L354.1 347.4L328.8 350.7L323.6 363.2L282 356.8L255 346L245.3 335.2L239.5 335.2L242.6 320.8L263.3 320.8L263.3 283.4ZM219 302.8L238.8 302.8L235 329.1L210 329.1L210 334.8L150.1 334.8L150.1 310L112.8 310L112.8 334.8L102.7 334.8L102 349.6L66 349.6L66 283.4L219 283.4L219 302.8ZM157.8 324.4L195.6 324.4L195.6 291.9L157.8 291.9L157.8 324.4Z" fill="none" stroke="#999" stroke-width=".5"/>
<path d="M245.9 301L245.6 283.4L263.3 283.4L263.3 320.8L242.6 320.8L245.9 301ZM219 283.4L241.3 283.4L239 304.7L238.8 302.8L219 302.8L219 283.4Z" fill="none" stroke="#999" stroke-width=".5"/>
<path d="M195.6 324.4L157.8 324.4L157.8 291.9L195.6 291.9L195.6 324.4Z" fill="none" stroke="#999" stroke-width=".5"/>
<path d="M245.6 283.4L249.5 266.8L251.7 230.8L258.1 190.2L282 209.2L289.2 248.8L283.8 283.4L245.6 283.4ZM210 184.5L253.2 186.3L254.6 187.4L246.7 230.8L244.6 266.8L241.3 283.4L30 283.4L30 196.6L64.2 196.6L94.8 189.9L210 184.5ZM118.2 244.5L128.6 235.8L128 226.1L134.4 227.4L152.4 223.1L170.4 225.6L188.4 220.9L206.4 223.8L220.9 216.6L233.4 213.7L248.9 216.2L233.4 213.3L220.7 216.2L206.4 223.4L188.4 220.5L170.4 225.2L152.4 222.7L134.4 227L127.9 225.7L121.8 214.2L96.6 210.8L77.4 221.8L80 240.9L118.2 244.5Z" fill="none" stroke="#999" stroke-width=".5"/>
<path d="M127.9 225.4L116.4 223.4L134.4 227L152.4 222.7L170.4 225.2L188.4 220.5L206.4 223.4L220.7 216.2L233.4 213.3L248.9 216.2L233.4 213.7L220.9 216.6L206.4 223.8L188.4 220.9L170.4 225.6L152.4 223.1L134.4 227.4L116.4 223.8L128 226.1L128.6 235.8L118.2 244.5L80 240.9L77.4 221.8L96.6 210.8L121.8 214.2L127.9 225.4Z" fill="none" stroke="#999" stroke-width=".5"/>
<path d="M462 205.6L339.6 205.6L339.6 78.5L462 78.5L462 205.6Z" fill="none" stroke="#999" stroke-width=".5"/>
<path d="M411.6 376.4L462 383.6L462 454L449 465.5L442.6 475.6L436.6 488.9L436.8 485.9L426 479.4L397.2 467.2L361.2 455.3L324.1 453.2L323.4 421.6L332.4 385.1L368.4 375.3L411.6 376.4Z" fill="none" stroke="#999" stroke-width=".5"/>
<path d="M426 479.4L436.8 485.9L427.1 523.1L429.6 533.2L414.5 554.1L402.6 566.7L377.4 589.7L361.2 602.3L357.6 611.3L354.7 615.3L345.7 618.2L346.1 616.4L354 613.8L355.8 612L357.2 607L356.5 564.9L289.2 564.9L289.2 537.9L282 537.9L282 536.1L292.8 536.1L292.8 549.4L397.2 549.4L424.2 535L424.2 510.2L292.8 510.2L292.8 515.2L282 515.2L282 497.6L298.2 497.6L298.2 493.2L297.3 493.2L303.6 492.9L324.1 453.2L361.2 455.3L397.2 467.2L426 479.4ZM274.8 493.2L274.8 537.9L262.7 537.9L268.5 502.6L269.6 490L267.2 479.2L264 474.9L267.6 479.2L282 462.6L304.3 459L296.4 472L291.1 493.2L274.8 493.2Z" fill="none" stroke="#999" stroke-width=".5"/>
<path d="M424.2 510.2L424.2 535L397.2 549.4L292.8 549.4L292.8 536.1L282 536.1L282 515.2L292.8 515.2L292.8 510.2L424.2 510.2Z" fill="none" stroke="#999" stroke-width=".5"/>
<path d="M355.8 612L351.5 615.3L346.1 616.4L345.7 618.2L337.8 619.2L282 623.2L242.4 621.8L233.4 623.2L242.8 608.8L249.1 590.8L253.2 590.8L255.7 583.6L256.8 573.6L283.5 575L287 569.1L289.2 569.1L289.2 564.9L356.5 564.9L357.2 607L355.8 612Z" fill="none" stroke="#999" stroke-width=".5"/>
<path d="M283.5 575L254.6 573.5L256.8 573.6L255.7 583.6L253.2 590.8L249.1 590.8L255 571L262.7 537.9L274.8 537.9L274.8 493.2L298.2 493.2L298.2 497.6L282 497.6L282 537.9L289.2 537.9L289.2 569.1L287 569.1L284.6 558.4L287.1 569.2L283.5 575Z" fill="none" stroke="#999" stroke-width=".5"/>
<path d="M359.4 347.4L367.3 351L367.3 364L331.7 382L323.4 421.6L324.1 454.4L303.6 492.9L291 493.6L296.4 472L304.3 459L314.4 385.6L328.8 350.7L352.2 347.4L359.4 347.4Z" fill="none" stroke="#999" stroke-width=".5"/>
<path d="M235.2 421.6L245.3 335.2L255 346L282 356.8L324.1 363.3L314.4 385.6L304.3 459L282 462.6L267.6 479.2L260.8 470.6L247.8 467L234.5 447.5L229.8 438.9L232.3 438.9L235.2 421.6ZM233.8 335.2L210 334.8L210 329.1L235 329.1L233.8 335.2Z" fill="none" stroke="#999" stroke-width=".5"/>
<path d="M102 349.6L102.7 334.8L112.8 334.8L112.8 360.4L150.1 360.4L150.1 334.8L215.5 334.8L212.2 371.2L210.8 412.6L222.1 412.6L219.7 434.2L217.2 435.9L218.5 434L209.3 426.3L197.8 424.1L177.6 430.6L138 428.1L102 428.8L66 427L66 349.6L102 349.6Z" fill="none" stroke="#999" stroke-width=".5"/>
<path d="M128.3 310L128.3 360.4L112.8 360.4L112.8 310L128.3 310Z" fill="none" stroke="#999" stroke-width=".5"/>
<path d="M137.3 310L137.3 360.4L128.3 360.4L128.3 310L137.3 310Z" fill="none" stroke="#999" stroke-width=".5"/>
<path d="M150.1 360.4L137.3 360.4L137.3 310L150.1 310L150.1 360.4Z" fill="none" stroke="#999" stroke-width=".5"/>
<path d="M215.5 334.8L222.2 334.8L219.3 371.2L226.2 371.2L222.1 412.6L210.8 412.6L212.2 371.2L215.5 334.8Z" fill="none" stroke="#999" stroke-width=".5"/>
<path d="M231.6 334.8L229.1 335.2L226.2 371.2L219.3 371.2L222.2 334.8L231.6 334.8Z" fill="none" stroke="#999" stroke-width=".5"/>
<path d="M245.3 335.2L232.3 438.9L229.8 438.9L239.5 335.2L245.3 335.2ZM219.7 434.2L229.1 335.2L233.8 335.2L225.1 421.6L224.4 438.6L217.3 435.9L219.7 434.2Z" fill="none" stroke="#999" stroke-width=".5"/>
<path d="M138 428.1L177.6 430.6L197.8 424.1L209.3 426.3L218.5 434L217.2 435.9L209.3 428L217.2 435.9L224.4 438.6L212.9 456.9L218.7 446.8L212.2 457.6L202.8 467L193.8 468.4L174.8 475.1L168.6 474.5L156.7 476.7L145.2 482.1L134.6 494.3L131.6 510.2L146.7 514.2L144.1 533.2L145.2 547.6L148.4 562.7L154.2 577.1L162.1 590.1L190.2 623.2L192 623.2L183 625.4L172.2 623.2L161.4 618.9L146.7 607.2L154.6 603L155.3 592.6L141.6 572.8L139.1 564.9L122.9 564.9L123.3 572.6L121.8 568.5L112.8 559.1L106.7 546.9L97.3 537.5L93.7 525.3L86.5 517L90.1 515.7L98 509.6L112.3 493.7L113.5 482.8L103.8 481.4L74.3 492.7L67.1 474.9L58.8 468.4L51.6 456.9L42.6 446.8L30 441.4L30 428.1L66 427L102 428.8L138 428.1Z" fill="none" stroke="#999" stroke-width=".5"/>
<path d="M156.7 476.7L168.6 474.5L174.8 475.1L164.3 481.4L154.9 492.2L149.2 504.4L146.7 514.2L131.6 510.2L134.6 494.3L145.2 482.1L156.7 476.7Z" fill="none" stroke="#999" stroke-width=".5"/>
<path d="M141.6 572.8L155.3 592.6L154.6 603L146.7 607.2L141.6 602.3L135.5 590.1L126.1 580.7L123.3 572.6L122.9 564.9L139.1 564.9L141.6 572.8Z" fill="none" stroke="#999" stroke-width=".5"/>
<path d="M103.8 481.4L113.5 482.8L112.3 493.7L98 509.6L90.1 515.7L86.4 516.6L82.9 504.4L75.7 497.2L74.3 492.7L103.8 481.4Z" fill="none" stroke="#999" stroke-width=".5"/>
<path d="M66 283.4L66 427L30 428.1L30 283.4L66 283.4Z" fill="none" stroke="#17becf" stroke-width="1" stroke-dasharray="4 3"/>
<path d="M58.8 468.4L51.6 456.9L42.6 446.8L30 441.4L30 428.1L66 427L102 428.8L123.6 428.4L123.6 478.5L68.8 478.5L67.1 474.9L58.8 468.4Z" fill="none" stroke="#17becf" stroke-width="1" stroke-dasharray="4 3"/>
<path d="M144.1 533.2L145.2 547.6L147.2 557.1L129 557.1L129 517L146 517L144.1 533.2Z" fill="none" stroke="#17becf" stroke-width="1" stroke-dasharray="4 3"/>
<path d="M152.4 358.6L210 358.6L210 403.6L152.4 403.6L152.4 358.6Z" fill="none" stroke="#17becf" stroke-width="1" stroke-dasharray="4 3"/>
<path d="M249.6 378.4L303.6 378.4L303.6 414.4L249.6 414.4L249.6 378.4Z" fill="none" stroke="#17becf" stroke-width="1" stroke-dasharray="4 3"/>
<path d="M375.6 94L418.8 94L418.8 130L375.6 130L375.6 94Z" fill="none" stroke="#17becf" stroke-width="1" stroke-dasharray="4 3"/>
<path d="M263.3 311.8L296.4 311.8L296.4 341.3L260.4 341.3L260.4 320.8L263.3 320.8L263.3 311.8Z" fill="none" stroke="#17becf" stroke-width="1" stroke-dasharray="4 3"/>
<path d="M211.1 396.4L202.8 396.4" fill="none" stroke="#a0522d" stroke-width="1"/>
<path d="M206.4 396L210.7 396L210.7 396.8L206.4 396.8L206.4 396Z" fill="#a0522d" fill-opacity=".55" stroke="#a0522d" stroke-width=".7"/>
<path d="M210.7 396.4L218.6 396.4" fill="none" stroke="#a0522d" stroke-width="1"/>
<path d="M219.1 396.4L218.9 396.5L218.8 396.4L218.9 396.3L219.1 396.4Z" fill="#e0b84a" fill-opacity=".55" stroke="#e0b84a" stroke-width=".7"/>
<path d="M195.6 395.3L202.8 395.3L202.8 397.5L195.6 397.5L195.6 395.3Z" fill="#d62728" fill-opacity=".55" stroke="#d62728" stroke-width=".7" stroke-dasharray="2 2"/>
<path d="M163.7 318.3L167.3 318.3L167.3 319.4L163.7 319.4L163.7 318.3Z" fill="#a0522d" fill-opacity=".55" stroke="#a0522d" stroke-width=".7"/>
<path d="M167.3 318.4L168.8 318.4L168.8 319.1L167.3 319.1L167.3 318.4Z" fill="#a0522d" fill-opacity=".55" stroke="#a0522d" stroke-width=".7"/>
<path d="M167.1 319L167.1 319.2L167 319.1L167.1 319Z" fill="#a0522d" fill-opacity=".55" stroke="#a0522d" stroke-width=".7"/>
<path d="M165.7 318.6L165.7 318.7L165.7 318.7L165.7 318.6Z" fill="#a0522d" fill-opacity=".55" stroke="#a0522d" stroke-width=".7"/>
<path d="M163.7 319L158.3 319" fill="none" stroke="#d2691e" stroke-width="1"/>
<path d="M167.3 319.2L172.7 319.2" fill="none" stroke="#a0522d" stroke-width="1"/>
<path d="M167.1 319.2L165 319.2" fill="none" stroke="#a0522d" stroke-width="1"/>
<path d="M211.6 409.8L211.4 410.3L210.9 410.4L210.4 410.2L210.2 409.7L210.4 409.2L210.9 409L211.4 409.2L211.6 409.8Z" fill="#d2691e" fill-opacity=".55" stroke="#d2691e" stroke-width=".7"/>
<path d="M210.2 409.7L159.6 409.7" fill="none" stroke="#a0522d" stroke-width="1"/>
<path d="M210.4 409.2L201 403.6" fill="none" stroke="#a0522d" stroke-width="1"/>
<path d="M211.4 409.2L217.2 402.9" fill="none" stroke="#a0522d" stroke-width="1"/>
<path d="M211.6 409.7L218.6 409.7" fill="none" stroke="#a0522d" stroke-width="1"/>
<path d="M210.3 410.2L197.4 415.1" fill="none" stroke="#a0522d" stroke-width="1"/>
<path d="M210.9 410.4L210.9 423L208.7 428.1" fill="none" stroke="#d2691e" stroke-width="1"/>
<path d="M267.6 404.3L255.7 402.9L247.8 380.2L242.7 362.2L241 356.1" fill="none" stroke="#d2691e" stroke-width="1"/>
<path d="M264 395.7L253.2 374.8L242.7 362.2" fill="none" stroke="#d2691e" stroke-width="1"/>
<path d="M195.6 360.4L202.8 348.9L208.2 337L215.4 332.7L226.2 331.6L235.2 327.3" fill="none" stroke="#d2691e" stroke-width="1"/>
<path d="M176.9 370.5L196.3 370.5" fill="none" stroke="#a0522d" stroke-width="1"/>
<path d="M176.9 366.9L196.3 366.9" fill="none" stroke="#a0522d" stroke-width="1"/>
<path d="M176.9 363.3L196.3 363.3" fill="none" stroke="#a0522d" stroke-width="1"/>
<path d="M176.9 359.7L196.3 359.7" fill="none" stroke="#a0522d" stroke-width="1"/>
<path d="M177.6 371.2L177.6 359" fill="none" stroke="#a0522d" stroke-width="1"/>
<path d="M181.2 371.2L181.2 359" fill="none" stroke="#a0522d" stroke-width="1"/>
<path d="M184.8 371.2L184.8 359" fill="none" stroke="#a0522d" stroke-width="1"/>
<path d="M188.4 371.2L188.4 359" fill="none" stroke="#a0522d" stroke-width="1"/>
<path d="M192 371.2L192 359" fill="none" stroke="#a0522d" stroke-width="1"/>
<path d="M195.6 371.2L195.6 359" fill="none" stroke="#a0522d" stroke-width="1"/>
<path d="M168.4 378.4L157.8 378.4" fill="none" stroke="#e0b84a" stroke-width="1"/>
<path d="M169.7 377.5L169.7 364" fill="none" stroke="#e0b84a" stroke-width="1"/>
<path d="M170.9 378.4L181.9 378.4" fill="none" stroke="#e0b84a" stroke-width="1"/>
<path d="M169.7 379.3L169.7 396.4" fill="none" stroke="#e0b84a" stroke-width="1"/>
<path d="M169.7 393.9L179.4 393.9" fill="none" stroke="#e0b84a" stroke-width="1"/>
<path d="M169.7 364L175.8 353.2L188.4 346L189.8 343.5" fill="none" stroke="#e0b84a" stroke-width="1"/>
<path d="M168.4 377.5L170.9 377.5L170.9 379.3L168.4 379.3L168.4 377.5Z" fill="#a0522d" fill-opacity=".55" stroke="#a0522d" stroke-width=".7"/>
<path d="M161.8 384.2L200.3 384.2" fill="none" stroke="#d2691e" stroke-width="1"/>
<path d="M193.8 384.2L193.8 427.7" fill="none" stroke="#d2691e" stroke-width="1"/>
<path d="M181.2 384.2L181.2 374.1" fill="none" stroke="#d2691e" stroke-width="1"/>
<path d="M379.2 123.5L370.2 126.4L364.8 134.7" fill="none" stroke="#d2691e" stroke-width="1"/>
<path d="M379.2 121L366.6 117.4" fill="none" stroke="#d2691e" stroke-width="1"/>
<path d="M379.2 118.5L370.2 108.4" fill="none" stroke="#d2691e" stroke-width="1"/>
<path d="M370.2 126.4L366.6 117.4L370.2 108.4" fill="none" stroke="#d2691e" stroke-width="1"/>
<path d="M373.8 113.8L363 110.2" fill="none" stroke="#d2691e" stroke-width="1"/>
<path d="M124.3 334.8L141.6 334.8" fill="none" stroke="#e0b84a" stroke-width="1"/>
<path d="M124.3 334.6L141.6 334.6" fill="none" stroke="#a0522d" stroke-width="1"/>
<path d="M124.3 334.4L141.6 334.4" fill="none" stroke="#e0b84a" stroke-width="1"/>
<path d="M124.3 334.2L141.6 334.2" fill="none" stroke="#a0522d" stroke-width="1"/>
<path d="M124.3 334L141.6 334" fill="none" stroke="#e0b84a" stroke-width="1"/>
<path d="M124.3 333.9L141.6 333.9" fill="none" stroke="#a0522d" stroke-width="1"/>
<path d="M124.3 333.7L141.6 333.7" fill="none" stroke="#e0b84a" stroke-width="1"/>
<path d="M124.3 333.5L141.6 333.5" fill="none" stroke="#a0522d" stroke-width="1"/>
<path d="M124.3 333.3L141.6 333.3" fill="none" stroke="#e0b84a" stroke-width="1"/>
<path d="M124.3 333.1L141.6 333.1" fill="none" stroke="#a0522d" stroke-width="1"/>
<path d="M124.3 333L141.6 333" fill="none" stroke="#e0b84a" stroke-width="1"/>
<path d="M124.3 332.8L141.6 332.8" fill="none" stroke="#a0522d" stroke-width="1"/>
<path d="M275.5 393.5L406.2 126.4" fill="none" stroke="#d2691e" stroke-width="1.6" stroke-dasharray="4 2"/>
<path d="M276.4 392.3L275.8 393.6L275.3 393.4L275.9 392.1L276.4 392.3Z" fill="#d2691e" fill-opacity=".55" stroke="#d2691e" stroke-width=".7"/>
<path d="M275.5 393.4L275.5 393.6L275.4 393.5L275.5 393.4Z" fill="#d2691e" fill-opacity=".55" stroke="#d2691e" stroke-width=".7"/>
<path d="M287.4 369.2L287.4 369.3L287.3 369.3L287.4 369.2Z" fill="#d2691e" fill-opacity=".55" stroke="#d2691e" stroke-width=".7"/>
<path d="M313.5 315.8L313.5 316L313.4 315.9L313.5 315.8Z" fill="#d2691e" fill-opacity=".55" stroke="#d2691e" stroke-width=".7"/>
<path d="M330.4 281.2L330.4 281.4L330.3 281.3L330.4 281.2Z" fill="#d2691e" fill-opacity=".55" stroke="#d2691e" stroke-width=".7"/>
<path d="M365.7 209.1L365.7 209.3L365.6 209.2L365.7 209.1Z" fill="#d2691e" fill-opacity=".55" stroke="#d2691e" stroke-width=".7"/>
<path d="M395.8 147.7L395.7 147.8L395.7 147.7L395.8 147.7Z" fill="#d2691e" fill-opacity=".55" stroke="#d2691e" stroke-width=".7"/>
<path d="M397.2 113.8L418.8 113.8L418.8 128.2L397.2 128.2L397.2 113.8Z" fill="#d2691e" fill-opacity=".55" stroke="#d2691e" stroke-width=".7"/>
<path d="M418.1 126.3L418.1 126.5L418 126.4L418.1 126.3Z" fill="#d2691e" fill-opacity=".55" stroke="#d2691e" stroke-width=".7"/>
<path d="M366.6 160.6L409.8 160.6L409.8 189.4L366.6 189.4L366.6 160.6Z" fill="#7f7f7f" fill-opacity=".25" stroke="#7f7f7f" stroke-width=".7"/>
<path d="M374.7 180.4L374.4 181.1L373.8 181.3L373.1 181L372.9 180.4L373.2 179.7L373.8 179.5L374.5 179.8L374.7 180.4Z" fill="#a0522d" fill-opacity=".55" stroke="#a0522d" stroke-width=".7"/>
<path d="M255 396.4L266.9 396.4L266.9 407.2L255 407.2L255 396.4Z" fill="#d2691e" fill-opacity=".55" stroke="#d2691e" stroke-width=".7"/>
<path d="M144.1 343.8L147.7 343.8L147.7 346L144.1 346L144.1 343.8Z" fill="#a0522d" fill-opacity=".55" stroke="#a0522d" stroke-width=".7"/>
<path d="M40.8 336.6L44.4 336.6L44.4 338.8L40.8 338.8L40.8 336.6Z" fill="#e0b84a" fill-opacity=".55" stroke="#e0b84a" stroke-width=".7"/>
<path d="M238.7 294.5L240.1 285.2L246.7 285.2L247.5 294.7" fill="none" stroke="#a0522d" stroke-width="1.6"/>
<path d="M238 299.6L238.7 294.5" fill="none" stroke="#e0b84a" stroke-width="1.6"/>
<path d="M247.5 294.7L248 300.3" fill="none" stroke="#e0b84a" stroke-width="1.6"/>
<path d="M31.8 307.6L64.2 307.6L64.2 427.1L31.8 428L31.8 307.6Z" fill="#6a3d9a" fill-opacity=".18" stroke="#6a3d9a" stroke-width=".6"/>
<path d="M58.8 468.4L51.6 456.9L42.6 446.8L30 441.4L30 428.1L66 427L102 428.8L123.6 428.4L123.6 478.5L68.8 478.5L67.1 474.9L58.8 468.4Z" fill="#6a3d9a" fill-opacity=".18" stroke="#6a3d9a" stroke-width=".6"/>
<path d="M40.8 346L55.2 346L55.2 360.4L40.8 360.4L40.8 346Z" fill="#6a3d9a" fill-opacity=".18" stroke="#6a3d9a" stroke-width=".6"/>
<path d="M46.9 351L49.1 351L49.1 351.9L46.9 351.9L46.9 351Z" fill="#6a3d9a" fill-opacity=".18" stroke="#6a3d9a" stroke-width=".6"/>
<path d="M48 353.1L48 353.3L47.9 353.2L48 353.1Z" fill="#6a3d9a" fill-opacity=".18" stroke="#6a3d9a" stroke-width=".6"/>
<path d="M48 414.3L48 414.5L47.9 414.4L48 414.3Z" fill="#6a3d9a" fill-opacity=".18" stroke="#6a3d9a" stroke-width=".6"/>
<path d="M179.4 387.8L191.6 387.8L191.6 400L179.4 400L179.4 387.8Z" fill="#e0b84a" fill-opacity=".55" stroke="#e0b84a" stroke-width=".7"/>
<path d="M194.5 417.7L195.6 417.7L195.6 418.3L194.5 418.3L194.5 417.7Z" fill="#d2691e" fill-opacity=".55" stroke="#d2691e" stroke-width=".7"/>
<path d="M123.6 277.6L107.4 288.4L107.4 415.1L163.2 415.1L171.5 427L171.5 457.6L166.8 475.6L165 480.6" fill="none" stroke="#d2691e" stroke-width="1.6"/>
<path d="M159.1 395.1L161.6 395.1L161.6 396.2L159.1 396.2L159.1 395.1Z" fill="#e0b84a" fill-opacity=".55" stroke="#e0b84a" stroke-width=".7"/>
<path d="M172.2 344.2L178 344.2L215.4 340.6L223.9 340.6" fill="none" stroke="#a0522d" stroke-width="1.6" stroke-dasharray="4 2"/>
<path d="M172.2 343.8L178 343.8L178 344.6L172.2 344.6L172.2 343.8Z" fill="#a0522d" fill-opacity=".55" stroke="#a0522d" stroke-width=".7"/>
<path d="M174.4 343.9L175.8 343.9L175.8 344.5L174.4 344.5L174.4 343.9Z" fill="#e0b84a" fill-opacity=".55" stroke="#e0b84a" stroke-width=".7"/>
<path d="M248.3 340.6L271.9 390.6L285.6 390.8" fill="none" stroke="#d2691e" stroke-width="1.6" stroke-dasharray="4 2"/>
<path d="M271.9 390.2L277.7 390.2L277.7 391.1L271.9 391.1L271.9 390.2Z" fill="#a0522d" fill-opacity=".55" stroke="#a0522d" stroke-width=".7"/>
<path d="M275.7 390.7L275.4 391.3L274.8 391.5L274.1 391.2L273.9 390.6L274.2 390L274.8 389.7L275.5 390L275.7 390.7Z" fill="#a0522d" fill-opacity=".55" stroke="#a0522d" stroke-width=".7"/>
<path d="M187.7 341.9L194.9 341.9L194.9 343.7L187.7 343.7L187.7 341.9Z" fill="#a0522d" fill-opacity=".55" stroke="#a0522d" stroke-width=".7"/>
<path d="M133.9 333.8L133.5 334.6L132.7 334.8L132 334.5L131.7 333.7L132.1 333L132.8 332.7L133.6 333L133.9 333.8Z" fill="#7f7f7f" fill-opacity=".25" stroke="#7f7f7f" stroke-width=".7"/>
<path d="M132.6 333.6L133 333.6L133 333.9L132.6 333.9L132.6 333.6Z" fill="#a0522d" fill-opacity=".55" stroke="#a0522d" stroke-width=".7"/>
<path d="M46.2 313.6L46.2 420.9" fill="none" stroke="#a0522d" stroke-width="1"/>
<path d="M46.2 396.4L49.8 396.4" fill="none" stroke="#a0522d" stroke-width="1"/>
<path d="M46.2 420.9L30.3 441.5" fill="none" stroke="#d2691e" stroke-width="1"/>
<path d="M145.2 547.6L147.2 557.1L129 557.1L129 517L146 517L145.6 518.8L144.1 533.2L145.2 547.6ZM142.3 534.9L141.8 533.9L140.7 533.6L139.8 534.1L139.4 535.1L140 536.1L141 536.4L142 535.9L142.3 534.9Z" fill="#e0b84a" fill-opacity=".55" stroke="#e0b84a" stroke-width=".7"/>
<path d="M141.6 572.8L148.8 582.9L155.3 592.6L154.6 603L146.7 607.2L141.6 602.3L135.5 590.1L126.1 580.7L123.3 572.6L122.9 564.9L139.1 564.9L141.6 572.8Z" fill="#e0b84a" fill-opacity=".55" stroke="#e0b84a" stroke-width=".7"/>
<path d="M168.1 617.8L169.1 617.8L169.1 623.2L168.1 623.2L168.1 617.8Z" fill="#a0522d" fill-opacity=".55" stroke="#a0522d" stroke-width=".7"/>
<path d="M278 538.2L279.8 537.2" fill="none" stroke="#a0522d" stroke-width="1"/>
<path d="M154.9 579.9L154.9 580.1L154.8 580L154.9 579.9Z" fill="#d2691e" fill-opacity=".55" stroke="#d2691e" stroke-width=".7"/>
<path d="M361.2 394.6L368.4 394.6L368.4 398.2L361.2 398.2L361.2 394.6Z" fill="#d2691e" fill-opacity=".55" stroke="#d2691e" stroke-width=".7"/>
<path d="M425.1 419.4L434.1 419.4L434.1 427.4L425.1 427.4L425.1 419.4Z" fill="#d2691e" fill-opacity=".55" stroke="#d2691e" stroke-width=".7"/>
<path d="M429.7 418L429.6 418.1L429.5 418L429.6 417.9L429.7 418Z" fill="#d2691e" fill-opacity=".55" stroke="#d2691e" stroke-width=".7"/>
<path d="M446 470.2L444.2 469.1" fill="none" stroke="#d2691e" stroke-width="1"/>
<path d="M445.3 471.4L443.4 470.3" fill="none" stroke="#d2691e" stroke-width="1"/>
<path d="M444.5 472.6L442.6 471.5" fill="none" stroke="#d2691e" stroke-width="1"/>
<path d="M444.6 469.4L443.1 471.8" fill="none" stroke="#d2691e" stroke-width="1"/>
<path d="M443.3 470.2L443.3 470.4L443.2 470.3L443.3 470.2Z" fill="#d2691e" fill-opacity=".55" stroke="#d2691e" stroke-width=".7"/>
<path d="M443 470.7L442 470.2L442.6 469.2L443.5 469.8L443 470.7Z" fill="#d2691e" fill-opacity=".55" stroke="#d2691e" stroke-width=".7"/>
<path d="M443 470.7L442 470.2L442.6 469.2L443.5 469.8L443 470.7Z" fill="#d2691e" fill-opacity=".55" stroke="#d2691e" stroke-width=".7"/>
<path d="M442.2 469.6L442.2 469.7L442.2 469.7L442.2 469.6Z" fill="#d2691e" fill-opacity=".55" stroke="#d2691e" stroke-width=".7"/>
<path d="M457.9 455.8L457 454.7" fill="none" stroke="#a0522d" stroke-width="1"/>
<path d="M458.3 456.3L458.3 456.4L458.3 456.3L458.3 456.3Z" fill="#d2691e" fill-opacity=".55" stroke="#d2691e" stroke-width=".7"/>
<path d="M450.2 462.8L449.1 461.9" fill="none" stroke="#a0522d" stroke-width="1"/>
<path d="M450.8 463.2L450.7 463.4L450.7 463.3L450.8 463.2Z" fill="#d2691e" fill-opacity=".55" stroke="#d2691e" stroke-width=".7"/>
<path d="M437.5 483.9L436.3 483.2" fill="none" stroke="#a0522d" stroke-width="1"/>
<path d="M438.1 484.2L438.1 484.3L438.1 484.2L438.1 484.2Z" fill="#d2691e" fill-opacity=".55" stroke="#d2691e" stroke-width=".7"/>
<path d="M62.8 470.2L63.7 469.1" fill="none" stroke="#a0522d" stroke-width="1"/>
<path d="M46.2 449.2L47.3 448.3" fill="none" stroke="#a0522d" stroke-width="1"/>
<path d="M173.1 614.2L173.1 612.8" fill="none" stroke="#e0b84a" stroke-width="1"/>
<path d="M85.8 514.5L87.9 512.4" fill="none" stroke="#d2691e" stroke-width="1"/>
<path d="M72.8 357.9L72.7 358.2L72.6 358L72.8 357.9Z" fill="#e0b84a" fill-opacity=".55" stroke="#e0b84a" stroke-width=".7"/>
<path d="M203.5 368.9L203.2 369.1L203 368.8L203.3 368.7L203.5 368.9Z" fill="#e0b84a" fill-opacity=".55" stroke="#e0b84a" stroke-width=".7"/>
<path d="M155.8 354.5L155.5 354.7L155.3 354.4L155.6 354.2L155.8 354.5Z" fill="#e0b84a" fill-opacity=".55" stroke="#e0b84a" stroke-width=".7"/>
<path d="M190.9 377.9L190.6 378.1L190.4 377.8L190.7 377.6L190.9 377.9Z" fill="#e0b84a" fill-opacity=".55" stroke="#e0b84a" stroke-width=".7"/>
<path d="M118.1 403.1L117.7 403.4L117.4 403L117.8 402.7L118.1 403.1Z" fill="#e0b84a" fill-opacity=".55" stroke="#e0b84a" stroke-width=".7"/>
<path d="M154.1 395L153.7 395.3L153.4 394.9L153.8 394.6L154.1 395Z" fill="#e0b84a" fill-opacity=".55" stroke="#e0b84a" stroke-width=".7"/>
<path d="M293.6 403.2L293.2 403.5L292.9 403.1L293.3 402.8L293.6 403.2Z" fill="#e0b84a" fill-opacity=".55" stroke="#e0b84a" stroke-width=".7"/>
<path d="M289.2 457.2L288.7 457.6L288.3 457.1L288.8 456.7L289.2 457.2Z" fill="#e0b84a" fill-opacity=".55" stroke="#e0b84a" stroke-width=".7"/>
<path d="M251.9 391.3L251.8 391.6L251.7 391.4L251.9 391.3Z" fill="#e0b84a" fill-opacity=".55" stroke="#e0b84a" stroke-width=".7"/>
<path d="M242.2 378.9L241.9 379.1L241.7 378.8L242 378.6L242.2 378.9Z" fill="#e0b84a" fill-opacity=".55" stroke="#e0b84a" stroke-width=".7"/>
<path d="M267.4 393.3L267.1 393.5L266.9 393.2L267.2 393L267.4 393.3Z" fill="#e0b84a" fill-opacity=".55" stroke="#e0b84a" stroke-width=".7"/>
<path d="M305.2 411.3L304.9 411.5L304.7 411.2L305 411L305.2 411.3Z" fill="#e0b84a" fill-opacity=".55" stroke="#e0b84a" stroke-width=".7"/>
<path d="M175.7 621.3L175.3 621.6L175 621.3L175.4 621L175.7 621.3Z" fill="#e0b84a" fill-opacity=".55" stroke="#e0b84a" stroke-width=".7"/>
<path d="M154.1 452.1L153.7 452.5L153.4 452.1L153.8 451.8L154.1 452.1Z" fill="#e0b84a" fill-opacity=".55" stroke="#e0b84a" stroke-width=".7"/>
<path d="M105.5 433.2L105.1 433.6L104.8 433.2L105.2 432.8L105.5 433.2Z" fill="#e0b84a" fill-opacity=".55" stroke="#e0b84a" stroke-width=".7"/>
<path d="M158.7 435.9L158.2 436.3L157.8 435.9L158.3 435.5L158.7 435.9Z" fill="#e0b84a" fill-opacity=".55" stroke="#e0b84a" stroke-width=".7"/>
<path d="M80.9 444.8L80.8 445.1L80.7 444.9L80.9 444.8Z" fill="#e0b84a" fill-opacity=".55" stroke="#e0b84a" stroke-width=".7"/>
<path d="M100.9 461.1L100.6 461.3L100.4 461.1L100.7 460.9L100.9 461.1Z" fill="#e0b84a" fill-opacity=".55" stroke="#e0b84a" stroke-width=".7"/>
<path d="M98.2 290.8L97.9 291L97.7 290.7L98 290.5L98.2 290.8Z" fill="#e0b84a" fill-opacity=".55" stroke="#e0b84a" stroke-width=".7"/>
<path d="M330.4 334.9L330.1 335.1L329.9 334.8L330.2 334.6L330.4 334.9Z" fill="#e0b84a" fill-opacity=".55" stroke="#e0b84a" stroke-width=".7"/>
<path d="M300.8 336.7L300.4 337L300.1 336.6L300.5 336.3L300.8 336.7Z" fill="#e0b84a" fill-opacity=".55" stroke="#e0b84a" stroke-width=".7"/>
<path d="M86.6 307.9L86.2 308.2L85.9 307.8L86.3 307.5L86.6 307.9Z" fill="#e0b84a" fill-opacity=".55" stroke="#e0b84a" stroke-width=".7"/>
<path d="M280.1 343L279.7 343.3L279.4 342.9L279.8 342.6L280.1 343Z" fill="#e0b84a" fill-opacity=".55" stroke="#e0b84a" stroke-width=".7"/>
<path d="M154.2 316L153.7 316.4L153.3 315.9L153.8 315.5L154.2 316Z" fill="#e0b84a" fill-opacity=".55" stroke="#e0b84a" stroke-width=".7"/>
<path d="M215.7 358.9L215.7 359.2L215.6 359L215.7 358.9Z" fill="#e0b84a" fill-opacity=".55" stroke="#e0b84a" stroke-width=".7"/>
<path d="M213.2 385.2L213 385.4L212.8 385.1L213.1 384.9L213.2 385.2Z" fill="#e0b84a" fill-opacity=".55" stroke="#e0b84a" stroke-width=".7"/>
<path d="M311.5 459.9L311.2 460.1L311 459.8L311.3 459.6L311.5 459.9Z" fill="#e0b84a" fill-opacity=".55" stroke="#e0b84a" stroke-width=".7"/>
<path d="M363.7 351.9L363.4 352.1L363.2 351.8L363.5 351.6L363.7 351.9Z" fill="#e0b84a" fill-opacity=".55" stroke="#e0b84a" stroke-width=".7"/>
<path d="M239.7 361L239.4 361.4L239.1 361L239.4 360.7L239.7 361Z" fill="#e0b84a" fill-opacity=".55" stroke="#e0b84a" stroke-width=".7"/>
<path d="M400.7 380.4L400.3 380.8L400 380.4L400.4 380.1L400.7 380.4Z" fill="#e0b84a" fill-opacity=".55" stroke="#e0b84a" stroke-width=".7"/>
<path d="M94 506.2L93.6 506.6L93.3 506.2L93.7 505.8L94 506.2Z" fill="#e0b84a" fill-opacity=".55" stroke="#e0b84a" stroke-width=".7"/>
<path d="M276.2 472.9L275.7 473.2L275.3 472.8L275.8 472.4L276.2 472.9Z" fill="#e0b84a" fill-opacity=".55" stroke="#e0b84a" stroke-width=".7"/>
<path d="M324.8 566.8L324.7 567.1L324.6 566.9L324.8 566.8Z" fill="#e0b84a" fill-opacity=".55" stroke="#e0b84a" stroke-width=".7"/>
<path d="M279.5 545.4L279.3 545.6L279.1 545.3L279.3 545.1L279.5 545.4Z" fill="#e0b84a" fill-opacity=".55" stroke="#e0b84a" stroke-width=".7"/>
<path d="M145.8 502L145.6 502.3L145.3 502L145.6 501.8L145.8 502Z" fill="#e0b84a" fill-opacity=".55" stroke="#e0b84a" stroke-width=".7"/>
<path d="M131.7 582.5L131.4 582.8L131.1 582.5L131.4 582.2L131.7 582.5Z" fill="#e0b84a" fill-opacity=".55" stroke="#e0b84a" stroke-width=".7"/>
<path d="M134.5 338.4L134.1 338.7L133.8 338.3L134.1 338L134.5 338.4Z" fill="#e0b84a" fill-opacity=".55" stroke="#e0b84a" stroke-width=".7"/>
<path d="M117.2 348.3L116.8 348.6L116.5 348.2L116.9 347.9L117.2 348.3Z" fill="#e0b84a" fill-opacity=".55" stroke="#e0b84a" stroke-width=".7"/>
<path d="M139.9 313.2L139.5 313.5L139.2 313.1L139.5 312.8L139.9 313.2Z" fill="#e0b84a" fill-opacity=".55" stroke="#e0b84a" stroke-width=".7"/>
<path d="M249.6 301.5L249.1 301.9L248.7 301.4L249.2 301L249.6 301.5Z" fill="#e0b84a" fill-opacity=".55" stroke="#e0b84a" stroke-width=".7"/>
<path d="M195.6 58L195.6 50.8" fill="none" stroke="#d2691e" stroke-width="1"/>
<path d="M256.8 75.3L274.8 75.3L274.8 83.9L256.8 83.9L256.8 75.3Z" fill="#1f77b4" fill-opacity=".25" stroke="#1f77b4" stroke-width=".7"/>
<path d="M132.8 51.5L132.6 51.7L132.4 51.5L132.6 51.3L132.8 51.5Z" fill="#1f77b4" fill-opacity=".25" stroke="#1f77b4" stroke-width=".7"/>
<path d="M73.2 78.5L87.6 78.5L87.6 87.5L73.2 87.5L73.2 78.5Z" fill="#1f77b4" fill-opacity=".25" stroke="#1f77b4" stroke-width=".7"/>
<path d="M203.5 614.2L203.3 614.7L202.8 614.9L202.3 614.7L202.1 614.2L202.3 613.7L202.8 613.5L203.3 613.7L203.5 614.2Z" fill="#1f77b4" fill-opacity=".25" stroke="#1f77b4" stroke-width=".7"/>
<path d="M35.4 308.2L42.6 308.2L42.6 319L35.4 319L35.4 308.2Z" fill="#7f7f7f" fill-opacity=".25" stroke="#7f7f7f" stroke-width=".7"/>
<path d="M133.9 211.2L134.9 211.2L134.9 211.9L133.9 211.9L133.9 211.2Z" fill="#a0522d" fill-opacity=".55" stroke="#a0522d" stroke-width=".7"/>
<path d="M134.4 211.6L134.4 211.6L134.4 211.6L134.4 211.6Z" fill="#a0522d" fill-opacity=".55" stroke="#a0522d" stroke-width=".7"/>
<path d="M274.3 325.7L275.3 325.7L275.3 326.7L274.3 326.7L274.3 325.7Z" fill="#a0522d" fill-opacity=".55" stroke="#a0522d" stroke-width=".7"/>
<path d="M286.3 406.3L288.5 406.3L288.5 408.1L286.3 408.1L286.3 406.3Z" fill="#e0b84a" fill-opacity=".55" stroke="#e0b84a" stroke-width=".7"/>
<rect x="216.5" y="393.9" width="5" height="5" fill="#000"/><text x="223" y="393.4" class="s">L1</text>
<rect x="272.3" y="390.3" width="5" height="5" fill="#000"/><text x="278.8" y="389.8" class="s">L2</text>
<rect x="409.1" y="469.5" width="5" height="5" fill="#000"/><text x="415.6" y="469" class="s">L3</text>
<rect x="258.6" y="553" width="5" height="5" fill="#000"/><text x="265.1" y="552.5" class="s">L4</text>
<rect x="138.4" y="532.5" width="5" height="5" fill="#000"/><text x="144.9" y="532" class="s">L5</text>
<rect x="219.4" y="429.9" width="5" height="5" fill="#000"/><text x="225.9" y="429.4" class="s">L6</text>
<rect x="331.7" y="354.3" width="5" height="5" fill="#000"/><text x="338.2" y="353.8" class="s">L7</text>
<rect x="405.5" y="80.7" width="5" height="5" fill="#000"/><text x="412" y="80.2" class="s">L8</text>
<text x="318" y="277.6" class="l">UL-14 tube</text>
<text x="31.8" y="374.8" class="l">UL-21</text>
<text x="390" y="110.2" class="l">UL-15</text>
<text x="364.8" y="157" class="l">UL-16</text>
<text x="352.2" y="108.4" class="l">UL-12</text>
<text x="80.4" y="328" class="l">UL-27</text>
<text x="411.6" y="432.4" class="l">UL-40</text>
<text x="354" y="387.4" class="l">UL-39</text>
<text x="433.2" y="457.6" class="l">UL-41/42</text>
<text x="231.6" y="67" class="l">UL-46</text>
<text x="181.2" y="47.2" class="l">UL-45</text>
<text x="66" y="68.8" class="l">UL-48</text>
<text x="120" y="61.6" class="l">UL-47</text>
<text x="109.2" y="540.4" class="l">UL-33</text>
<text x="109.2" y="587.2" class="l">UL-34</text>
<text x="148.8" y="630.4" class="l">UL-35</text>
<text x="141.6" y="302.8" class="l">UL-04/05</text>
<text x="102" y="337" class="l">UL-13</text>
<text x="253.2" y="277.6" class="l">UL-20</text>
<text x="282" y="533.2" class="l">UL-36</text>
<text x="137.3" y="209.2" class="l">UL-56</text>
<text x="277.7" y="327.3" class="l">UL-57</text>
<text x="290.6" y="407.9" class="l">UL-58</text>
<text x="34" y="35" class="h">Plan: MA-25 layers over Gate 7's areas (km grid)</text></g>
<text x="26" y="647.6" class="t">0</text>
<text x="98" y="647.6" class="t">2</text>
<text x="170" y="647.6" class="t">4</text>
<text x="242" y="647.6" class="t">6</text>
<text x="314" y="647.6" class="t">8</text>
<text x="386" y="647.6" class="t">10</text>
<text x="458" y="647.6" class="t">12</text>
<text x="28" y="590.2" class="t" text-anchor="end">18</text>
<text x="28" y="518.2" class="t" text-anchor="end">20</text>
<text x="28" y="446.2" class="t" text-anchor="end">22</text>
<text x="28" y="374.2" class="t" text-anchor="end">24</text>
<text x="28" y="302.2" class="t" text-anchor="end">26</text>
<text x="28" y="230.2" class="t" text-anchor="end">28</text>
<text x="28" y="158.2" class="t" text-anchor="end">30</text>
<text x="28" y="86.2" class="t" text-anchor="end">32</text>
<rect x="152.4" y="322.6" width="91.8" height="108" fill="none" stroke="#000" stroke-width="1"/>
<text x="152.4" y="320.6" class="l">inset</text>
<g><rect x="480" y="40" width="497.3" height="585" fill="#fbfaf6" stroke="#444" stroke-width=".8"/>
<path d="M663.1 622.6L725.8 599.1L788.4 610.9L802.6 625L660.7 625L663.1 622.6ZM873.9 576.2L885.6 459.3L901.2 342.3L912.9 225.3L920.7 108.3L934.4 40L966.6 40L951.9 108.3L944.1 225.3L932.4 342.3L916.8 459.3L905.1 576.2L902.1 625L871.9 625L873.9 576.2Z" fill="#d6e8f5" stroke="none"/>
<path d="M951.9 108.3L966.6 40L977.2 40L977.2 108.3L951.9 108.3ZM927.3 75.1L792 75.1L792 106.1L480 106.1L480 40L509.2 40L509.2 49.8L714 49.8L714 40L934.4 40L927.3 75.1Z" fill="none" stroke="#999" stroke-width=".5"/>
<path d="M714 49.8L509.2 49.8L509.2 40L714 40L714 49.8Z" fill="none" stroke="#999" stroke-width=".5"/>
<path d="M967.5 225.3L977.2 152.1L977.2 625L920.4 625L928.5 576.2L940.2 459.3L955.8 342.3L967.5 225.3ZM909 106.1L792 106.1L792 75.1L927.3 75.1L920.7 108.3L909 108.3L909 106.1Z" fill="none" stroke="#999" stroke-width=".5"/>
<path d="M821.6 106.1L804.1 303.3L796.3 527.5L857.3 527.5L846.9 625L815.9 625L788.1 601.6L725.7 589.9L663.3 613.3L616.5 625L538.5 619.2L480 615.8L480 106.1L821.6 106.1Z" fill="none" stroke="#999" stroke-width=".5"/>
<path d="M821.6 106.1L857.8 106.1L842.2 303.3L879.8 303.3L857.3 527.5L796.3 527.5L804.1 303.3L821.6 106.1Z" fill="none" stroke="#999" stroke-width=".5"/>
<path d="M909 106.1L909 108.3L895.4 108.3L887.6 225.3L879.8 303.3L842.2 303.3L857.8 106.1L909 106.1Z" fill="none" stroke="#999" stroke-width=".5"/>
<path d="M955.8 342.3L940.2 459.3L928.5 576.2L920.4 625L902.1 625L905.1 576.2L916.8 459.3L932.4 342.3L944.1 225.3L951.9 108.3L977.2 108.3L977.2 152.1L967.5 225.3L955.8 342.3ZM852.4 576.2L887.6 225.3L895.4 108.3L920.7 108.3L912.9 225.3L901.2 342.3L885.6 459.3L873.9 576.2L871.9 625L846.9 625L852.4 576.2Z" fill="none" stroke="#999" stroke-width=".5"/>
<path d="M538.5 619.2L616.5 625L480 625L480 615.8L538.5 619.2ZM663.3 613.3L725.7 589.9L788.1 601.6L815.9 625L802.6 625L788.4 610.9L802.6 625L616.5 625L663.3 613.3Z" fill="none" stroke="#999" stroke-width=".5"/>
<path d="M480 235L792 235L792 478.8L480 478.8L480 235Z" fill="none" stroke="#17becf" stroke-width="1" stroke-dasharray="4 3"/>
<path d="M797.9 439.8L753 439.8" fill="none" stroke="#a0522d" stroke-width="1.8"/>
<path d="M772.5 437.4L795.9 437.4L795.9 442.1L772.5 442.1L772.5 437.4Z" fill="#a0522d" fill-opacity=".55" stroke="#a0522d" stroke-width=".7"/>
<path d="M795.9 439.8L838.8 439.8" fill="none" stroke="#a0522d" stroke-width="1.2"/>
<path d="M841.1 439.8L840.9 440.4L840.3 440.5L839.8 440.2L839.6 439.7L839.9 439.1L840.4 439L841 439.3L841.1 439.8Z" fill="#e0b84a" fill-opacity=".55" stroke="#e0b84a" stroke-width=".7"/>
<path d="M714 433.9L753 433.9L753 445.6L714 445.6L714 433.9Z" fill="#d62728" fill-opacity=".55" stroke="#d62728" stroke-width=".7" stroke-dasharray="2 2"/>
<path d="M800.8 512.1L800.4 513.6L799.5 514.8L798.2 515.6L796.7 515.8L795.2 515.4L794 514.5L793.2 513.2L793 511.7L793.3 510.2L794.3 509L795.6 508.2L797.1 508L798.5 508.4L799.8 509.3L800.5 510.6L800.8 512.1Z" fill="#d2691e" fill-opacity=".55" stroke="#d2691e" stroke-width=".7"/>
<path d="M793 511.9L519 511.9" fill="none" stroke="#a0522d" stroke-width="1.2"/>
<path d="M794 509L743.2 478.8" fill="none" stroke="#a0522d" stroke-width="1.2"/>
<path d="M799.4 509L831 474.9" fill="none" stroke="#a0522d" stroke-width="1.2"/>
<path d="M800.8 511.9L838.8 511.9" fill="none" stroke="#a0522d" stroke-width="1.2"/>
<path d="M793.6 514.2L723.8 541.2" fill="none" stroke="#a0522d" stroke-width="1.2"/>
<path d="M796.9 515.8L796.9 584.1L785.2 611.3" fill="none" stroke="#d2691e" stroke-width="1.2"/>
<path d="M977.2 283.3L969.1 254.5L959.7 221.3" fill="none" stroke="#d2691e" stroke-width="1.2"/>
<path d="M977.2 264.3L969.1 254.5" fill="none" stroke="#d2691e" stroke-width="1.2"/>
<path d="M714 244.8L753 182.4L782.2 118L821.3 94.6L879.8 88.8L928.5 65.4" fill="none" stroke="#d2691e" stroke-width="1.2"/>
<path d="M612.6 299.4L717.9 299.4" fill="none" stroke="#a0522d" stroke-width="1.2"/>
<path d="M612.6 279.9L717.9 279.9" fill="none" stroke="#a0522d" stroke-width="1.2"/>
<path d="M612.6 260.4L717.9 260.4" fill="none" stroke="#a0522d" stroke-width="1.2"/>
<path d="M612.6 240.9L717.9 240.9" fill="none" stroke="#a0522d" stroke-width="1.2"/>
<path d="M616.5 303.3L616.5 237" fill="none" stroke="#a0522d" stroke-width="1.2"/>
<path d="M636 303.3L636 237" fill="none" stroke="#a0522d" stroke-width="1.2"/>
<path d="M655.5 303.3L655.5 237" fill="none" stroke="#a0522d" stroke-width="1.2"/>
<path d="M675 303.3L675 237" fill="none" stroke="#a0522d" stroke-width="1.2"/>
<path d="M694.5 303.3L694.5 237" fill="none" stroke="#a0522d" stroke-width="1.2"/>
<path d="M714 303.3L714 237" fill="none" stroke="#a0522d" stroke-width="1.2"/>
<path d="M566.8 342.3L509.2 342.3" fill="none" stroke="#e0b84a" stroke-width="1.2"/>
<path d="M573.6 337.4L573.6 264.3" fill="none" stroke="#e0b84a" stroke-width="1.2"/>
<path d="M580.4 342.3L639.9 342.3" fill="none" stroke="#e0b84a" stroke-width="1.2"/>
<path d="M573.6 347.1L573.6 439.8" fill="none" stroke="#e0b84a" stroke-width="1.2"/>
<path d="M573.6 426.1L626.3 426.1" fill="none" stroke="#e0b84a" stroke-width="1.2"/>
<path d="M573.6 264.3L606.8 205.8L675 166.8L682.8 153.1" fill="none" stroke="#e0b84a" stroke-width="1.2"/>
<path d="M566.8 337.4L580.4 337.4L580.4 347.1L566.8 347.1L566.8 337.4Z" fill="#a0522d" fill-opacity=".55" stroke="#a0522d" stroke-width=".7"/>
<path d="M530.7 373.5L739.4 373.5" fill="none" stroke="#d2691e" stroke-width="1.6"/>
<path d="M704.2 373.5L704.2 609.4" fill="none" stroke="#d2691e" stroke-width="1.6"/>
<path d="M636 373.5L636 318.8" fill="none" stroke="#d2691e" stroke-width="1.2"/>
<path d="M626.3 393L692.6 393L692.6 459.3L626.3 459.3L626.3 393Z" fill="#e0b84a" fill-opacity=".55" stroke="#e0b84a" stroke-width=".7"/>
<path d="M708.2 555.3L714 555.3L714 558.2L708.2 558.2L708.2 555.3Z" fill="#d2691e" fill-opacity=".55" stroke="#d2691e" stroke-width=".7"/>
<path d="M480 541.2L538.5 541.2L583.4 605.5L583.4 625" fill="none" stroke="#d2691e" stroke-width="1.2"/>
<path d="M516.1 432.9L529.7 432.9L529.7 438.8L516.1 438.8L516.1 432.9Z" fill="#e0b84a" fill-opacity=".55" stroke="#e0b84a" stroke-width=".7"/>
<path d="M587.2 157L618.5 157L821.3 137.5L867.1 137.5" fill="none" stroke="#a0522d" stroke-width="1.8"/>
<path d="M587.2 154.7L618.5 154.7L618.5 159.3L587.2 159.3L587.2 154.7Z" fill="#a0522d" fill-opacity=".55" stroke="#a0522d" stroke-width=".7"/>
<path d="M598.9 155.2L606.8 155.2L606.8 158.8L598.9 158.8L598.9 155.2Z" fill="#e0b84a" fill-opacity=".55" stroke="#e0b84a" stroke-width=".7"/>
<path d="M671.1 144.3L710.1 144.3L710.1 154.1L671.1 154.1L671.1 144.3Z" fill="#a0522d" fill-opacity=".55" stroke="#a0522d" stroke-width=".7"/>
<path d="M756.5 290.6L756.2 291.4L755.4 291.7L754.6 291.3L754.3 290.5L754.7 289.7L755.5 289.5L756.3 289.8L756.5 290.6Z" fill="#e0b84a" fill-opacity=".55" stroke="#e0b84a" stroke-width=".7"/>
<path d="M498.4 212.6L498.3 213.1L498 213.6L497.5 213.8L497 213.9L496.5 213.8L496.1 213.5L495.8 213L495.7 212.5L495.8 212L496.2 211.6L496.6 211.3L497.1 211.2L497.6 211.3L498.1 211.7L498.3 212.1L498.4 212.6Z" fill="#e0b84a" fill-opacity=".55" stroke="#e0b84a" stroke-width=".7"/>
<path d="M688.7 339.4L688.6 340L688.2 340.5L687.7 340.8L687.1 340.9L686.5 340.7L686 340.4L685.7 339.8L685.6 339.2L685.8 338.6L686.1 338.2L686.7 337.8L687.3 337.8L687.9 337.9L688.3 338.3L688.7 338.8L688.7 339.4Z" fill="#e0b84a" fill-opacity=".55" stroke="#e0b84a" stroke-width=".7"/>
<path d="M489.2 432L489 432.7L488.6 433.3L488 433.7L487.2 433.8L486.5 433.7L485.9 433.2L485.5 432.6L485.4 431.8L485.6 431.1L486 430.5L486.7 430.1L487.4 430L488.1 430.2L488.7 430.7L489.1 431.3L489.2 432Z" fill="#e0b84a" fill-opacity=".55" stroke="#e0b84a" stroke-width=".7"/>
<path d="M966.2 344.7L965.8 345.5L965 345.8L964.2 345.4L964 344.6L964.3 343.9L965.1 343.6L965.9 343.9L966.2 344.7Z" fill="#e0b84a" fill-opacity=".55" stroke="#e0b84a" stroke-width=".7"/>
<path d="M823.9 237.5L823.6 238L823.1 238.2L822.5 238L822.3 237.4L822.6 236.9L823.1 236.7L823.7 236.9L823.9 237.5Z" fill="#e0b84a" fill-opacity=".55" stroke="#e0b84a" stroke-width=".7"/>
<path d="M809.6 378.9L809.2 379.6L808.4 379.9L807.7 379.6L807.4 378.8L807.7 378L808.5 377.7L809.3 378.1L809.6 378.9Z" fill="#e0b84a" fill-opacity=".55" stroke="#e0b84a" stroke-width=".7"/>
<path d="M952.9 248.2L952.7 248.9L952.3 249.5L951.7 249.8L951.1 249.9L950.4 249.7L949.9 249.3L949.5 248.7L949.4 248.1L949.6 247.4L950 246.9L950.6 246.5L951.2 246.4L951.9 246.6L952.4 247L952.8 247.6L952.9 248.2Z" fill="#e0b84a" fill-opacity=".55" stroke="#e0b84a" stroke-width=".7"/>
<rect x="838.2" y="437.3" width="5" height="5" fill="#000"/><text x="844.8" y="436.8" class="s">L1</text>
<text x="782.2" y="433.9" class="l">UL-01/02</text>
<text x="719.9" y="455.4" class="l">UL-03 reserve</text>
<text x="620.4" y="293.5" class="l">UL-09</text>
<text x="776.4" y="166.8" class="l">UL-08</text>
<text x="522.9" y="330.6" class="l">UL-10</text>
<text x="538.5" y="385.2" class="l">UL-11</text>
<text x="717.9" y="564.6" class="l">UL-26</text>
<text x="801.8" y="533.4" class="l">UL-06</text>
<text x="632.1" y="408.6" class="l">UL-25</text>
<text x="489.8" y="443.7" class="l">UL-28</text>
<text x="636" y="135.6" class="l">UL-29</text>
<text x="667.2" y="141.4" class="l">UL-30</text>
<text x="977.2" y="293.5" class="l">UL-07</text>
<text x="489.8" y="550.9" class="l">UL-27</text>
<text x="657.4" y="242.8" class="l">MP-010</text>
<text x="484" y="35" class="h">Inset: Old Downtown, the Hood and the gorge</text></g>
<text x="495.5" y="635" class="t">3.5</text>
<text x="593" y="635" class="t">4</text>
<text x="690.5" y="635" class="t">4.5</text>
<text x="788" y="635" class="t">5</text>
<text x="885.5" y="635" class="t">5.5</text>
<text x="478" y="598.8" class="t" text-anchor="end">22.5</text>
<text x="478" y="501.3" class="t" text-anchor="end">23</text>
<text x="478" y="403.8" class="t" text-anchor="end">23.5</text>
<text x="478" y="306.3" class="t" text-anchor="end">24</text>
<text x="478" y="208.8" class="t" text-anchor="end">24.5</text>
<text x="478" y="111.3" class="t" text-anchor="end">25</text>
<path d="M655.5 244.8L655.5 240.9L714 240.9L714 244.8L753 182.4L782.2 118L821.3 94.6L879.8 88.8L928.5 65.4" fill="none" stroke="#2ca02c" stroke-width="2.2" stroke-dasharray="6 3"/>
<text x="795.9" y="65.4" class="g">M-C3-02 exit (FG-116)</text>
<path d="M152.4 396.4L235.2 396.4" fill="none" stroke="#000" stroke-width=".8" stroke-dasharray="1 2"/>
<text x="143.4" y="399.4" class="sb">A</text>
<path d="M480 439.8L928.5 439.8" fill="none" stroke="#000" stroke-width=".8" stroke-dasharray="1 2"/>
<text x="471" y="442.8" class="sb">A</text>
<path d="M275.5 393.5L406.2 126.4" fill="none" stroke="#000" stroke-width=".8" stroke-dasharray="1 2"/>
<text x="266.5" y="396.5" class="sb">C</text>
<path d="M238 299.6L240.1 285.2L246.7 285.2L248.2 301.7" fill="none" stroke="#000" stroke-width=".8" stroke-dasharray="1 2"/>
<text x="229" y="302.6" class="sb">D</text>
<path d="M48 479.2L48 306.4" fill="none" stroke="#000" stroke-width=".8" stroke-dasharray="1 2"/>
<text x="39" y="482.2" class="sb">E</text>
<path d="M162.8 319.2L169.3 319.2" fill="none" stroke="#000" stroke-width=".8" stroke-dasharray="1 2"/>
<text x="153.8" y="322.2" class="sb">F</text>
<g><rect x="50" y="690" width="430" height="170" fill="#fff" stroke="#444" stroke-width=".8"/>
<path d="M50 729.6L138.8 729.6L166.8 729L372.5 716.8L381.8 713.8L391.2 715.5L400.5 722L409.9 756.9L419.2 749.9L428.6 829.9L446.3 829.9L447.3 840L466 840L466.9 829.9L480 829.9 L480 860 L50 860 Z" fill="#efe6d6" stroke="#6b5a3a" stroke-width="1"/>
<path d="M50 840H480" stroke="#1f77b4" stroke-width=".6" stroke-dasharray="3 3"/>
<path d="M311.7 743.9 L354.7 743 L354.7 758 L311.7 758.9 L311.7 743.9 Z" fill="#a0522d" fill-opacity=".75" stroke="#a0522d" stroke-width=".7"/>
<path d="M330.4 742 L352.9 742 L352.9 758 L330.4 758 L330.4 742 Z" fill="#a0522d" fill-opacity=".75" stroke="#a0522d" stroke-width=".7"/>
<path d="M352.9 742 L394 731 L394 738 L352.9 749 L352.9 742 Z" fill="#a0522d" fill-opacity=".75" stroke="#a0522d" stroke-width=".7"/>
<path d="M394.9 718.5 L395.9 718.5 L395.9 738 L394.9 738 L394.9 718.5 Z" fill="#e0b84a" fill-opacity=".75" stroke="#e0b84a" stroke-width=".7"/>
<path d="M274.3 740 L311.7 740 L311.7 790 L274.3 790 L274.3 740 Z" fill="#d62728" fill-opacity=".3" stroke="#d62728" stroke-width=".7" stroke-dasharray="3 2"/>
<path d="M139 736.5 L140.5 736.5 L140.5 739.5 L139 739.5 L139 736.5 Z" fill="#e0b84a" fill-opacity=".75" stroke="#e0b84a" stroke-width=".7"/>
<path d="M264.1 830 L265.9 830 L265.9 842 L264.1 842 L264.1 830 Z" fill="#d2691e" fill-opacity=".75" stroke="#d2691e" stroke-width=".7"/>
<path d="M190.2 727.9 L253.8 724 L253.8 732 L190.2 735.9 L190.2 727.9 Z" fill="#e0b84a" fill-opacity=".75" stroke="#e0b84a" stroke-width=".7"/>
<text x="87.4" y="764" class="l">UL-28</text>
<text x="190.2" y="714" class="l">UL-25</text>
<text x="278.1" y="778" class="l">UL-03</text>
<text x="265" y="828" class="l">UL-11</text>
<text x="349.1" y="734" class="l">UL-01/02</text>
<text x="401.5" y="708" class="l">L1 door</text>
<text x="48" y="863" class="t" text-anchor="end">-10</text><path d="M50 860h4" stroke="#444" stroke-width=".5"/>
<text x="48" y="843" class="t" text-anchor="end">0</text><path d="M50 840h4" stroke="#444" stroke-width=".5"/>
<text x="48" y="823" class="t" text-anchor="end">10</text><path d="M50 820h4" stroke="#444" stroke-width=".5"/>
<text x="48" y="803" class="t" text-anchor="end">20</text><path d="M50 800h4" stroke="#444" stroke-width=".5"/>
<text x="48" y="783" class="t" text-anchor="end">30</text><path d="M50 780h4" stroke="#444" stroke-width=".5"/>
<text x="48" y="763" class="t" text-anchor="end">40</text><path d="M50 760h4" stroke="#444" stroke-width=".5"/>
<text x="48" y="743" class="t" text-anchor="end">50</text><path d="M50 740h4" stroke="#444" stroke-width=".5"/>
<text x="48" y="723" class="t" text-anchor="end">60</text><path d="M50 720h4" stroke="#444" stroke-width=".5"/>
<text x="48" y="703" class="t" text-anchor="end">70</text><path d="M50 700h4" stroke="#444" stroke-width=".5"/>
<text x="50" y="870" class="t">0 km</text><text x="480" y="870" class="t" text-anchor="end">2.30 km</text>
<text x="50" y="685" class="h">Section A-A: Old Downtown and the Hood along y 23.30 (vertical scale x11; m MSL)</text></g>
<text x="54" y="700" class="t">x 3.40 (west) to 5.70 (east)</text>
<g><rect x="530" y="690" width="430" height="170" fill="#fff" stroke="#444" stroke-width=".8"/>
<path d="M530 719.3L601.7 715.6L607.4 715.8L731.3 704.7L743.9 707.7L756.4 714.9L768.9 726.3L775.7 734.7L787.1 742.6L808.7 761.9L828 775.5L856.5 779.6L869 783.3L880.4 788.4L891.7 795.2L911.1 811L928.1 821.8L940.7 827.7L953.2 832.2L960 832.2 L960 860 L530 860 Z" fill="#efe6d6" stroke="#6b5a3a" stroke-width="1"/>
<path d="M530 850H960" stroke="#1f77b4" stroke-width=".6" stroke-dasharray="3 3"/>
<path d="M606.2 734.1 L692.7 744 L774.6 763.8 L828 793.8 L896.3 827.7 L960 838 L960 844 L896.3 833.7 L828 799.8 L774.6 769.8 L692.7 750 L606.2 740.1 L606.2 734.1 Z" fill="#d2691e" fill-opacity=".75" stroke="#d2691e" stroke-width=".7"/>
<path d="M534.6 736.9 L602.8 733.5 L602.8 739.5 L534.6 742.9 L534.6 736.9 Z" fill="#a0522d" fill-opacity=".75" stroke="#a0522d" stroke-width=".7"/>
<path d="M611.9 733.4 L613 733.3 L613 739.3 L611.9 739.4 L611.9 733.4 Z" fill="#a0522d" fill-opacity=".75" stroke="#a0522d" stroke-width=".7"/>
<path d="M530 737.3 L534.6 736.9 L534.6 742.9 L530 743.3 L530 737.3 Z" fill="#a0522d" fill-opacity=".75" stroke="#a0522d" stroke-width=".7"/>
<path d="M556.4 735.8 L558.2 735.8 L558.2 741.8 L556.4 741.8 L556.4 735.8 Z" fill="#a0522d" fill-opacity=".75" stroke="#a0522d" stroke-width=".7"/>
<path d="M579.1 734.6 L581 734.6 L581 740.6 L579.1 740.6 L579.1 734.6 Z" fill="#a0522d" fill-opacity=".75" stroke="#a0522d" stroke-width=".7"/>
<path d="M602.8 733.5 L608.5 733.7 L608.5 739.7 L602.8 739.5 L602.8 733.5 Z" fill="#a0522d" fill-opacity=".75" stroke="#a0522d" stroke-width=".7"/>
<path d="M742.7 721.3 L746.1 721.2 L746.1 736.2 L742.7 736.3 L742.7 721.3 Z" fill="#a0522d" fill-opacity=".75" stroke="#a0522d" stroke-width=".7"/>
<text x="534.5" y="710" class="l">MP-010</text>
<text x="575.5" y="750" class="l">UL-09</text>
<text x="757.3" y="750" class="l">UL-08</text>
<text x="716.4" y="718" class="l">UL-29</text>
<text x="939.1" y="822" class="l">outfall</text>
<text x="528" y="853" class="t" text-anchor="end">0</text><path d="M530 850h4" stroke="#444" stroke-width=".5"/>
<text x="528" y="833" class="t" text-anchor="end">10</text><path d="M530 830h4" stroke="#444" stroke-width=".5"/>
<text x="528" y="813" class="t" text-anchor="end">20</text><path d="M530 810h4" stroke="#444" stroke-width=".5"/>
<text x="528" y="793" class="t" text-anchor="end">30</text><path d="M530 790h4" stroke="#444" stroke-width=".5"/>
<text x="528" y="773" class="t" text-anchor="end">40</text><path d="M530 770h4" stroke="#444" stroke-width=".5"/>
<text x="528" y="753" class="t" text-anchor="end">50</text><path d="M530 750h4" stroke="#444" stroke-width=".5"/>
<text x="528" y="733" class="t" text-anchor="end">60</text><path d="M530 730h4" stroke="#444" stroke-width=".5"/>
<text x="528" y="713" class="t" text-anchor="end">70</text><path d="M530 710h4" stroke="#444" stroke-width=".5"/>
<text x="528" y="693" class="t" text-anchor="end">80</text><path d="M530 690h4" stroke="#444" stroke-width=".5"/>
<text x="530" y="870" class="t">0 km</text><text x="960" y="870" class="t" text-anchor="end">1.89 km</text>
<text x="530" y="685" class="h">Section B-B: the M-C3-02 exit (FG-116), unfolded (vertical scale x9; m MSL)</text></g>
<text x="534" y="700" class="t">brownstone cellar stair (4.30, 24.30), catacombs, flood tube to (5.70, 25.22)</text>
<g><rect x="50" y="925" width="910" height="190" fill="#fff" stroke="#444" stroke-width=".8"/>
<path d="M50 1076.1L120.5 1070.4L171.2 1069.7L177.8 1070.2L184.4 1072L191 1075L195.4 1077.6L208.6 1087.9L215.3 1091.5L221.9 1093.8L228.5 1094.9L398.1 1089L400.3 1088.5L404.7 1087L411.4 1082.4L418 1074.9L422.4 1068L435.6 1042.5L442.2 1031.6L448.8 1022.4L453.2 1017.5L539.2 950.9L552.4 942.7L561.2 940.4L565.6 940.2L570 941L578.8 944.1L655.9 988.1L662.5 991.3L669.2 993L675.8 992.7L682.4 990.2L686.8 987.3L697.8 976.8L704.4 971.7L711 967.9L717.6 965.9L960 972.2 L960 1115 L50 1115 Z" fill="#efe6d6" stroke="#6b5a3a" stroke-width="1"/>
<path d="M50 1100H960" stroke="#1f77b4" stroke-width=".6" stroke-dasharray="3 3"/>
<path d="M50 1088.2 L215.3 1103.2 L413.6 1103.2 L960 999.5 L960 1000 L413.6 1103.7 L215.3 1103.8 L50 1088.8 L50 1088.2 Z" fill="#d2691e" fill-opacity=".75" stroke="#d2691e" stroke-width=".7"/>
<path d="M50 1087 L54.4 1087 L54.4 1089.2 L50 1089.2 L50 1087 Z" fill="#d2691e" fill-opacity=".75" stroke="#d2691e" stroke-width=".7"/>
<path d="M49.6 1076.1 L50.4 1076.1 L50.4 1087 L49.6 1087 L49.6 1076.1 Z" fill="#d2691e" fill-opacity=".75" stroke="#d2691e" stroke-width=".7"/>
<path d="M131.5 1070.1 L133.7 1070.1 L133.7 1095.8 L131.5 1095.8 L131.5 1070.1 Z" fill="#d2691e" fill-opacity=".75" stroke="#d2691e" stroke-width=".7"/>
<path d="M314 1092.1 L314.8 1092.1 L314.8 1103.2 L314 1103.2 L314 1092.1 Z" fill="#d2691e" fill-opacity=".75" stroke="#d2691e" stroke-width=".7"/>
<path d="M431.2 1048.8 L433.4 1048.8 L433.4 1099.7 L431.2 1099.7 L431.2 1048.8 Z" fill="#d2691e" fill-opacity=".75" stroke="#d2691e" stroke-width=".7"/>
<path d="M677.5 992 L678.4 992 L678.4 1053.1 L677.5 1053.1 L677.5 992 Z" fill="#d2691e" fill-opacity=".75" stroke="#d2691e" stroke-width=".7"/>
<path d="M886.8 970.3 L887.7 970.3 L887.7 1013.3 L886.8 1013.3 L886.8 970.3 Z" fill="#d2691e" fill-opacity=".75" stroke="#d2691e" stroke-width=".7"/>
<path d="M953.4 990 L960 990 L960 1003.8 L953.4 1003.8 L953.4 990 Z" fill="#d2691e" fill-opacity=".75" stroke="#d2691e" stroke-width=".7"/>
<path d="M746.3 966.6 L843.2 969.2 L843.2 976.7 L746.3 974.1 L746.3 966.6 Z" fill="#7f7f7f" fill-opacity=".3" stroke="#7f7f7f" stroke-width=".7"/>
<path d="M58.8 1079.9 L61 1079.9 L61 1081.8 L58.8 1081.8 L58.8 1079.9 Z" fill="#d2691e" fill-opacity=".75" stroke="#d2691e" stroke-width=".7"/>
<path d="M58.8 1079.6 L61 1079.6 L61 1081.8 L58.8 1081.8 L58.8 1079.6 Z" fill="#a0522d" fill-opacity=".75" stroke="#a0522d" stroke-width=".7"/>
<text x="55.5" y="1072.5" class="l">pavilion</text>
<text x="127.1" y="1062.5" class="l">hut 1</text>
<text x="308.9" y="1082.5" class="l">hut 2</text>
<text x="430.1" y="1040" class="l">hut 3</text>
<text x="672.4" y="982.5" class="l">hut 4</text>
<text x="881.7" y="961.2" class="l">hut 5</text>
<text x="925.8" y="1005" class="l">UL-15</text>
<text x="777.1" y="960" class="l">UL-16 (0 to 30 m)</text>
<text x="48" y="1118" class="t" text-anchor="end">-60</text><path d="M50 1115h4" stroke="#444" stroke-width=".5"/>
<text x="48" y="1085.5" class="t" text-anchor="end">70</text><path d="M50 1082.5h4" stroke="#444" stroke-width=".5"/>
<text x="48" y="1053" class="t" text-anchor="end">200</text><path d="M50 1050h4" stroke="#444" stroke-width=".5"/>
<text x="48" y="1020.5" class="t" text-anchor="end">330</text><path d="M50 1017.5h4" stroke="#444" stroke-width=".5"/>
<text x="48" y="988" class="t" text-anchor="end">460</text><path d="M50 985h4" stroke="#444" stroke-width=".5"/>
<text x="48" y="955.5" class="t" text-anchor="end">590</text><path d="M50 952.5h4" stroke="#444" stroke-width=".5"/>
<text x="50" y="1125" class="t">0 km</text><text x="960" y="1125" class="t" text-anchor="end">8.26 km</text>
<text x="50" y="920" class="h">Section C-C: the pneumatic tube, pavilion (6.82, 23.38) to the Velvet Bunker (10.45, 30.80) (vertical scale x2; m MSL)</text></g>
<text x="54" y="935" class="t">tube 2 m across, 33 m or more of cover between its ends; Line 1's plaza station 28.8 m or more above it</text>
<g><rect x="50" y="1170" width="430" height="170" fill="#fff" stroke="#444" stroke-width=".8"/>
<path d="M50 1238.1L146.2 1240.3L166.7 1239L189.2 1235.1L215.9 1225.5L230.2 1225.5L232.2 1272L271.1 1272L273.2 1228.6L291.6 1228.8L318.2 1236.2L338.7 1239.1L359.2 1240.2L441.1 1236.6L480 1234.1 L480 1340 L50 1340 Z" fill="#efe6d6" stroke="#6b5a3a" stroke-width="1"/>
<path d="M50 1272H480" stroke="#1f77b4" stroke-width=".6" stroke-dasharray="3 3"/>
<path d="M107.3 1239 L215.9 1292.4 L289.6 1292.4 L291.6 1292.1 L400.1 1238.3 L400.1 1272.3 L291.6 1326.1 L289.6 1326.4 L215.9 1326.4 L107.3 1273 L107.3 1239 Z" fill="#a0522d" fill-opacity=".75" stroke="#a0522d" stroke-width=".7"/>
<path d="M50 1210 L107.3 1238.6 L107.3 1272.6 L50 1244 L50 1210 Z" fill="#e0b84a" fill-opacity=".75" stroke="#e0b84a" stroke-width=".7"/>
<path d="M400.1 1238 L463.6 1206.4 L463.6 1240.4 L400.1 1272 L400.1 1238 Z" fill="#e0b84a" fill-opacity=".75" stroke="#e0b84a" stroke-width=".7"/>
<text x="70.5" y="1224.4" class="l">west ramp</text>
<text x="254.6" y="1312.8" class="l">under the river</text>
<text x="438.8" y="1217.6" class="l">east ramp</text>
<text x="48" y="1343" class="t" text-anchor="end">-20</text><path d="M50 1340h4" stroke="#444" stroke-width=".5"/>
<text x="48" y="1309" class="t" text-anchor="end">-10</text><path d="M50 1306h4" stroke="#444" stroke-width=".5"/>
<text x="48" y="1275" class="t" text-anchor="end">0</text><path d="M50 1272h4" stroke="#444" stroke-width=".5"/>
<text x="48" y="1241" class="t" text-anchor="end">10</text><path d="M50 1238h4" stroke="#444" stroke-width=".5"/>
<text x="48" y="1207" class="t" text-anchor="end">20</text><path d="M50 1204h4" stroke="#444" stroke-width=".5"/>
<text x="48" y="1173" class="t" text-anchor="end">30</text><path d="M50 1170h4" stroke="#444" stroke-width=".5"/>
<text x="50" y="1350" class="t">0 km</text><text x="480" y="1350" class="t" text-anchor="end">1.05 km</text>
<text x="50" y="1165" class="h">Section D-D: the river tunnel, unfolded along the hairpin (vertical scale x8; m MSL)</text></g>
<text x="54" y="1180" class="t">river bed taken flat at -3.0 m (GEO-33: 1.5 to 3 m deep)</text>
<g><rect x="530" y="1170" width="430" height="170" fill="#fff" stroke="#444" stroke-width=".8"/>
<path d="M530 1228.8L589.1 1228.8L590.9 1213.9L594.5 1213.9L599.9 1211.5L608.8 1199L612.4 1195L617.8 1190.2L621.4 1189.2L626.8 1190.1L630.3 1192L639.3 1193.3L644.7 1195.7L653.6 1202.7L666.2 1216L671.5 1219.6L675.1 1221.2L680.5 1222.3L874 1222.2L960 1217 L960 1340 L530 1340 Z" fill="#efe6d6" stroke="#6b5a3a" stroke-width="1"/>
<path d="M530 1228.8H960" stroke="#1f77b4" stroke-width=".6" stroke-dasharray="3 3"/>
<path d="M659 1331.2 L956.4 1331.2 L956.4 1333.5 L659 1333.5 L659 1331.2 Z" fill="#6a3d9a" fill-opacity=".75" stroke="#6a3d9a" stroke-width=".7"/>
<path d="M594.5 1331.2 L659 1331.2 L659 1333.5 L594.5 1333.5 L594.5 1331.2 Z" fill="#6a3d9a" fill-opacity=".75" stroke="#6a3d9a" stroke-width=".7"/>
<path d="M825.6 1288.7 L861.5 1288.7 L861.5 1291 L825.6 1291 L825.6 1288.7 Z" fill="#6a3d9a" fill-opacity=".75" stroke="#6a3d9a" stroke-width=".7"/>
<path d="M847.1 1287 L848.9 1287 L848.9 1291 L847.1 1291 L847.1 1287 Z" fill="#6a3d9a" fill-opacity=".75" stroke="#6a3d9a" stroke-width=".7"/>
<path d="M843.2 1222.3 L843.9 1222.3 L843.9 1335.1 L843.2 1335.1 L843.2 1222.3 Z" fill="#6a3d9a" fill-opacity=".75" stroke="#6a3d9a" stroke-width=".7"/>
<path d="M690.9 1222.3 L691.6 1222.3 L691.6 1333.5 L690.9 1333.5 L690.9 1222.3 Z" fill="#6a3d9a" fill-opacity=".75" stroke="#6a3d9a" stroke-width=".7"/>
<path d="M735.7 1224.7 L736.4 1224.7 L736.4 1225.2 L735.7 1225.2 L735.7 1224.7 Z" fill="#a0522d" fill-opacity=".75" stroke="#a0522d" stroke-width=".7"/>
<text x="630.3" y="1197.8" class="l">bluff</text>
<text x="700.2" y="1326.9" class="l">340 m level</text>
<text x="830.1" y="1284.4" class="l">1911 level</text>
<text x="762.9" y="1215.8" class="l">UL-32 drains</text>
<text x="839.1" y="1209.2" class="l">MP-030</text>
<text x="528" y="1343" class="t" text-anchor="end">-340</text><path d="M530 1340h4" stroke="#444" stroke-width=".5"/>
<text x="528" y="1313.6" class="t" text-anchor="end">-250</text><path d="M530 1310.6h4" stroke="#444" stroke-width=".5"/>
<text x="528" y="1284.2" class="t" text-anchor="end">-160</text><path d="M530 1281.2h4" stroke="#444" stroke-width=".5"/>
<text x="528" y="1254.7" class="t" text-anchor="end">-70</text><path d="M530 1251.7h4" stroke="#444" stroke-width=".5"/>
<text x="528" y="1225.3" class="t" text-anchor="end">20</text><path d="M530 1222.3h4" stroke="#444" stroke-width=".5"/>
<text x="528" y="1195.9" class="t" text-anchor="end">110</text><path d="M530 1192.9h4" stroke="#444" stroke-width=".5"/>
<text x="530" y="1350" class="t">0 km</text><text x="960" y="1350" class="t" text-anchor="end">4.80 km</text>
<text x="530" y="1165" class="h">Section E-E: the salt mine along x 0.50 (south to north) (vertical scale x4; m MSL)</text></g>
<text x="534" y="1180" class="t">levels counted from the shaft collar at 20.0 m MSL</text>
<rect x="227.6" y="1272" width="51.5" height="10.2" fill="#9ecae1" fill-opacity=".8"/>
<g><rect x="50" y="1400" width="430" height="170" fill="#fff" stroke="#444" stroke-width=".8"/>
<path d="M50 1419.7 L57.2 1419.7 L64.3 1419.7 L71.5 1419.7 L78.7 1419.7 L85.8 1419.7 L93 1419.7 L100.2 1419.7 L107.3 1419.7 L114.5 1419.7 L121.7 1419.7 L128.8 1419.7 L136 1419.7 L143.2 1419.7 L150.3 1419.7 L157.5 1419.7 L164.7 1419.7 L171.8 1419.7 L179 1419.7 L186.2 1419.7 L193.3 1419.7 L200.5 1419.7 L207.7 1419.7 L214.8 1419.7 L222 1419.7 L229.2 1419.7 L236.3 1419.7 L243.5 1419.7 L250.7 1419.7 L257.8 1419.7 L265 1419.7 L272.2 1419.7 L279.3 1419.7 L286.5 1419.7 L293.7 1419.7 L300.8 1419.7 L308 1419.7 L315.2 1419.7 L322.3 1419.7 L329.5 1419.7 L336.7 1419.7 L343.8 1419.7 L351 1419.7 L358.2 1419.7 L365.3 1419.7 L372.5 1419.7 L379.7 1419.7 L386.8 1419.7 L394 1419.7 L401.2 1419.7 L408.3 1419.7 L415.5 1419.7 L422.7 1419.7 L429.8 1419.7 L437 1419.7 L444.2 1419.7 L451.3 1419.7 L458.5 1419.7 L465.7 1419.7 L472.8 1419.7 L480 1419.7 L480 1570 L50 1570 Z" fill="#efe6d6" stroke="#6b5a3a" stroke-width="1"/>
<path d="M50 1552.3 L109.7 1552.3 L109.7 1524 L50 1524 Z" fill="#a0522d" fill-opacity=".2" stroke="#a0522d" stroke-width=".7" stroke-dasharray="3 2"/>
<path d="M348.6 1485.9 L480 1485.9 L480 1457.6 L348.6 1457.6 Z" fill="#a0522d" fill-opacity=".45" stroke="#a0522d" stroke-width=".7"/>
<path d="M348.6 1475.6 L444.2 1475.6 L444.2 1447.2 L348.6 1447.2 Z" fill="#a0522d" fill-opacity=".2" stroke="#a0522d" stroke-width=".7" stroke-dasharray="3 2"/>
<path d="M348.6 1442.5 L109.7 1508.9 L109.7 1552.3 L348.6 1485.9 Z" fill="#a0522d" fill-opacity=".45" stroke="#a0522d" stroke-width=".7"/>
<path d="M210.2 1524.4 L50 1524.4 L50 1552.3 L109.7 1552.3 Z" fill="#1f3b57" fill-opacity=".8" stroke="none" stroke-width=".7"/>
<path d="M348.6 1475.6L109.7 1541.9" stroke="#222" stroke-width="1.4" stroke-dasharray="5 2"/>
<path d="M334.3 1471 L300.8 1480.3 L300.8 1496.9 L334.3 1487.6 Z" fill="#8c564b" fill-opacity=".9" stroke="#3b1f1a" stroke-width=".7"/>
<path d="M334.3 1484.3L300.8 1493.6" stroke="#fff" stroke-width=".8"/>
<text x="317.6" y="1472.7" class="s" text-anchor="middle">1</text>
<path d="M298.4 1481 L265 1490.3 L265 1506.8 L298.4 1497.5 Z" fill="#8c564b" fill-opacity=".9" stroke="#3b1f1a" stroke-width=".7"/>
<path d="M298.4 1494.2L265 1503.5" stroke="#fff" stroke-width=".8"/>
<text x="281.7" y="1482.6" class="s" text-anchor="middle">2</text>
<path d="M262.6 1490.9 L229.2 1500.2 L229.2 1516.8 L262.6 1507.5 Z" fill="#8c564b" fill-opacity=".9" stroke="#3b1f1a" stroke-width=".7"/>
<path d="M262.6 1504.2L229.2 1513.5" stroke="#fff" stroke-width=".8"/>
<text x="245.9" y="1492.6" class="s" text-anchor="middle">3</text>
<path d="M226.8 1500.9 L193.3 1510.2 L193.3 1526.7 L226.8 1517.4 Z" fill="#8c564b" fill-opacity=".9" stroke="#3b1f1a" stroke-width=".7"/>
<path d="M226.8 1514.1L193.3 1523.4" stroke="#fff" stroke-width=".8"/>
<text x="210.1" y="1502.5" class="s" text-anchor="middle">4</text>
<rect x="327.1" y="1419.4" width="9.6" height="60.8" fill="#a0522d" fill-opacity=".75" stroke="#3b1f1a" stroke-width=".6" stroke-dasharray="3 2"/>
<rect x="237.5" y="1418.4" width="7.2" height="97.4" fill="none" stroke="#d62728" stroke-width=".9" stroke-dasharray="2 2"/>
<text x="341.4" y="1413.2" class="l">kiosk stair</text>
<text x="152.7" y="1413.2" class="l">vent shaft, tyre fire at its foot</text>
<text x="52.4" y="1508.6" class="l">stub W</text>
<text x="427.4" y="1482.2" class="l">stub E</text>
<text x="353.4" y="1442.5" class="l">booking hall</text>
<text x="126.4" y="1516.2" class="l">UL-04 hall</text>
<text x="54.8" y="1538.8" class="l" style="fill:#fff">black water at 7.66 m</text>
<text x="54" y="1566" class="t">Cars (UL-05): 1 the doorman, 2 the ring, 3 the pilot's booth, 4 the boss</text>
<text x="50" y="1591" class="t">White line: car floor. Black dashed line: the platform. Dashed outlines lie north of the cut.</text>
<text x="48" y="1563.6" class="t" text-anchor="end">0</text><path d="M50 1560.6h4" stroke="#444" stroke-width=".5"/>
<text x="48" y="1516.3" class="t" text-anchor="end">10</text><path d="M50 1513.3h4" stroke="#444" stroke-width=".5"/>
<text x="48" y="1469.1" class="t" text-anchor="end">20</text><path d="M50 1466.1h4" stroke="#444" stroke-width=".5"/>
<text x="48" y="1421.9" class="t" text-anchor="end">30</text><path d="M50 1418.9h4" stroke="#444" stroke-width=".5"/>
<text x="50" y="1580" class="t">x 3.690 (west)</text><text x="480" y="1580" class="t" text-anchor="end">x 3.870 (east)</text>
<text x="50" y="1395" class="h">Section F-F: Sunken Station Zero, cut at y 25.4435, looking north (vertical x2; m MSL)</text></g>
<g><rect x="530" y="1400" width="122.4" height="169.3" fill="#fbfaf6" stroke="#444" stroke-width=".8"/>
<path d="M652.4 1569.3L530 1569.3L530 1400L652.4 1400L652.4 1569.3Z" fill="#d6e8f5" stroke="none"/>
<path d="M618.8 1433.9L616.4 1438.2L612.3 1440.1L608 1439.9L605.6 1437.6L605.5 1435.4L606.8 1433.1L612 1430.3L616.2 1430.5L618.1 1431.9L618.8 1433.9Z" fill="none" stroke="#999" stroke-width=".5"/>
<path d="M569.7 1477.7L565 1482.1L555.5 1486.4L545.3 1488.5L540.4 1488.3L538.2 1486.7L539.1 1484.1L542.9 1481.1L552.4 1476.8L565.3 1474.6L569 1475.5L569.7 1477.7Z" fill="none" stroke="#999" stroke-width=".5"/>
<path d="M617.2 1518.4L616.5 1519.8L615.1 1520.4L613.7 1519.7L613.1 1518.2L613.8 1516.8L615.3 1516.3L616.7 1517L617.2 1518.4Z" fill="#1f77b4" fill-opacity=".25" stroke="#1f77b4" stroke-width=".7"/>
<path d="M618.1 1518.3L617.7 1518.7L617.3 1518.3L617.7 1517.9L618.1 1518.3Z" fill="#1f77b4" fill-opacity=".25" stroke="#1f77b4" stroke-width=".7"/>
<path d="M649.3 1530.8L648.9 1532.7L647.7 1534.3L646 1535.4L644 1535.7L642.1 1535.2L640.5 1534L639.4 1532.3L639.1 1530.3L639.6 1528.4L640.8 1526.8L642.5 1525.8L644.5 1525.5L646.4 1525.9L648 1527.1L649 1528.8L649.3 1530.8Z" fill="#1f77b4" fill-opacity=".25" stroke="#1f77b4" stroke-width=".7"/>
<path d="M611.1 1434.2L607.7 1432.4" fill="none" stroke="#a0522d" stroke-width="1"/>
<path d="M622.3 1452L623.3 1452L623.3 1472.4L622.3 1472.4L622.3 1452Z" fill="#1f77b4" fill-opacity=".25" stroke="#1f77b4" stroke-width=".7"/>
<path d="M622.8 1463.1L622.8 1463.4L622.7 1463.2L622.8 1463.1Z" fill="#1f77b4" fill-opacity=".25" stroke="#1f77b4" stroke-width=".7"/>
<path d="M575.3 1400.8L575.1 1401L574.9 1400.8L575.1 1400.6L575.3 1400.8Z" fill="#1f77b4" fill-opacity=".25" stroke="#1f77b4" stroke-width=".7"/>
<path d="M586.8 1402.1L586.6 1402.2L586.4 1402L586.6 1401.8L586.8 1402.1Z" fill="#1f77b4" fill-opacity=".25" stroke="#1f77b4" stroke-width=".7"/>
<path d="M634.1 1419.7L634 1420.1L633.8 1419.9L634.1 1419.7Z" fill="#1f77b4" fill-opacity=".25" stroke="#1f77b4" stroke-width=".7"/>
<path d="M606.7 1531.8L606.5 1532L606.3 1531.8L606.5 1531.6L606.7 1531.8Z" fill="#1f77b4" fill-opacity=".25" stroke="#1f77b4" stroke-width=".7"/>
<path d="M562.1 1559.2L561.6 1560.3L560.5 1560.6L559.5 1560.1L559.1 1559L559.6 1558L560.7 1557.6L561.7 1558.1L562.1 1559.2Z" fill="#1f77b4" fill-opacity=".25" stroke="#1f77b4" stroke-width=".7"/>
<text x="534" y="1395" class="h">South of the plan (y 0 to 16.6)</text></g>
<circle cx="615.2" cy="1518.3" r="2.2" fill="#1f77b4" stroke="#000" stroke-width=".4"/>
<circle cx="617.7" cy="1518.3" r="2.2" fill="#1f77b4" stroke="#000" stroke-width=".4"/>
<text x="618.2" y="1516.3" class="t">23</text>
<text x="664.4" y="1420" class="t">UL-23 Atlantis and the galleon (reserved site)</text>
<circle cx="644.2" cy="1530.6" r="2.2" fill="#1f77b4" stroke="#000" stroke-width=".4"/>
<text x="647.2" y="1528.6" class="t">24</text>
<text x="664.4" y="1433" class="t">UL-24 the Trench and the Maelstrom</text>
<circle cx="609.4" cy="1433.3" r="2.2" fill="#a0522d" stroke="#000" stroke-width=".4"/>
<text x="612.4" y="1431.3" class="t">38</text>
<text x="664.4" y="1446" class="t">UL-38 the tunnel under the Supermax wall</text>
<circle cx="622.8" cy="1462.2" r="2.2" fill="#1f77b4" stroke="#000" stroke-width=".4"/>
<circle cx="622.8" cy="1463.2" r="2.2" fill="#1f77b4" stroke="#000" stroke-width=".4"/>
<text x="625.8" y="1460.2" class="t">52</text>
<text x="664.4" y="1459" class="t">UL-52 the wreck field and the sunken strongroom</text>
<circle cx="575.1" cy="1400.8" r="2.2" fill="#1f77b4" stroke="#000" stroke-width=".4"/>
<circle cx="586.6" cy="1402" r="2.2" fill="#1f77b4" stroke="#000" stroke-width=".4"/>
<circle cx="634" cy="1419.9" r="2.2" fill="#1f77b4" stroke="#000" stroke-width=".4"/>
<circle cx="606.5" cy="1531.8" r="2.2" fill="#1f77b4" stroke="#000" stroke-width=".4"/>
<text x="578.1" y="1409.8" class="t">53</text>
<text x="589.6" y="1411" class="t">53</text>
<text x="637" y="1417.9" class="t">53</text>
<text x="609.5" y="1529.8" class="t">53</text>
<text x="664.4" y="1472" class="t">UL-53 other seabed finds (south of y 16.6)</text>
<circle cx="560.6" cy="1559.1" r="2.2" fill="#1f77b4" stroke="#000" stroke-width=".4"/>
<text x="563.6" y="1557.1" class="t">54</text>
<text x="664.4" y="1485" class="t">UL-54 where the Good Standing sank</text>
<text x="664.4" y="1504" class="t">Six layers lie south of the main plan's edge;</text>
<text x="664.4" y="1517" class="t">section 3 gives their parts. Labels are UL numbers.</text>
<rect x="50" y="1610" width="14" height="10" fill="#e0b84a" fill-opacity=".6" stroke="#e0b84a"/><text x="70" y="1619" class="t">Zone 0: 0 to 6 m (cellars, buried street, drains, shelters)</text>
<rect x="50" y="1626" width="14" height="10" fill="#a0522d" fill-opacity=".6" stroke="#a0522d"/><text x="70" y="1635" class="t">Zone 1: to about 25 m (catacombs, tubes, stations, vaults)</text>
<rect x="50" y="1642" width="14" height="10" fill="#d2691e" fill-opacity=".6" stroke="#d2691e"/><text x="70" y="1651" class="t">Zone 2: deeper than 25 m (tube, Hum, canals, bunker)</text>
<rect x="50" y="1658" width="14" height="10" fill="#6a3d9a" fill-opacity=".6" stroke="#6a3d9a"/><text x="70" y="1667" class="t">Zone 3: the salt mine (-190 and -320 m MSL)</text>
<rect x="50" y="1674" width="14" height="10" fill="#d62728" fill-opacity=".6" stroke="#d62728"/><text x="70" y="1683" class="t">Reserved volume for the DARPA ring (UL-03), empty</text>
<rect x="50" y="1690" width="14" height="10" fill="#7f7f7f" fill-opacity=".6" stroke="#7f7f7f"/><text x="70" y="1699" class="t">Natural ground or fill (Graboids, sinkhole, landfill)</text>
<rect x="50" y="1706" width="14" height="10" fill="#1f77b4" fill-opacity=".6" stroke="#1f77b4"/><text x="70" y="1715" class="t">Water</text>
<path d="M530 1615h30" stroke="#17becf" stroke-width="1" stroke-dasharray="4 3"/><text x="566" y="1619" class="t">Gate 7's MA-25 footprints (section 3.3)</text>
<path d="M530 1631h30" stroke="#2ca02c" stroke-width="2.2" stroke-dasharray="6 3"/><text x="566" y="1635" class="t">The M-C3-02 exit path (FG-116)</text>
<path d="M530 1647h30" stroke="#d2691e" stroke-width="1.6" stroke-dasharray="4 2"/><text x="566" y="1651" class="t">The pneumatic tube (UL-14) and Line 1 (UL-29)</text>
<rect x="533" y="1660" width="5" height="5" fill="#000"/><text x="566" y="1667" class="t">Sealed sites L1 to L8 (DOS-02 via FG rows)</text>
<text x="530" y="1686" class="t">Grid in km, Gate 6 provisional (x east, y north). Heights m above mean sea level.</text>
<text x="530" y="1702" class="t">Both eras are drawn. Not on the Era 1 map: UL-03, UL-05, UL-15, UL-16, UL-39 and</text>
<text x="530" y="1714" class="t">UL-56, and the Era 2 parts of UL-14 and UL-41 (section 8). South of the plan,</text>
<text x="530" y="1726" class="t">UL-23 and UL-54 show nothing in Era 1 either. Nothing is drawn on or under</text>
<text x="530" y="1738" class="t">Stein Island (MA-23).</text>
</svg>
```

## 3. Layer register

### 3.1 Summary

Each layer has an ID (UL-nn, a working ID in this gate's scheme; Gate 10 fixes the scheme), its kind, the areas it lies under, its depth band in m MSL (for the sea and lakes, below the surface), its era by DOC-04 19.4 row, and its status. "Proposal" means the map decided it where canon and the GDD are silent.

| UL | Name | Kind | Under | Band (m MSL) | Era (DOC-04 19.4) | Status |
| --- | --- | --- | --- | --- | --- | --- |
| **UL-01** | The old subway line (bricked-up, closed) | Railway tunnel, twin track | MA-01 | 40.5 to 48.5 | Row 11 (the DARPA rumour), Era 2, not placed. The line is Era 1 world: closed, dark, bricked at the station (FG-51) | Canon place (FG-51); line, depth and length proposal |
| **UL-02** | The bricked-up station and its steel street door (L1 seal) | Station, stair and passage | MA-01, MA-02 | 41.0 to 60.8 | Era 1: the closed station stands, its street door sealed (FG-51; row 11 for the rumour beyond, Era 2) | Canon place (FG-51); door at MP-011 (Gate 7); station plan proposal |
| **UL-03** | Reserved volume for the DARPA portal ring | Reserved volume (empty until story Gate 94) | MA-01 | 25.0 to 50.0 | Row 11: Era 2, rumour (PG-03.L1). Nothing is shown in either era until story Gate 94 places the ring | Reservation only; position is story Gate 94's |
| **UL-04** | Sunken Station Zero | Station (tilted hall, platforms and sunken trackways; booking hall) | MA-33 | 1.7 to 30.1 | No row of its own: the station stands in Era 1 (FG-68, the map's reading); Servo Saints' parts chapel in the booking hall is Era 2 (MG-232, C.10) | GDD place; site and depths proposal (MC-13) |
| **UL-05** | The buried 1892 cars (the Bolt Club, robot fights only) | Four buried cars in the station's sunken trackway | MA-33 | 6.7 to 19.0 | Rows 52, 96, 119 and 126: Era 2 (robot fights only, D-80; name MC-05) | GDD place; cars and depths proposal |
| **UL-06** | The trunk sewers and the Sewer Sanctum | Trunk sewers and storm-overflow chamber | MA-01, MA-02, MA-12 | 3.0 to 48.1 | Rows 61 and 100 (the Toads, the Sensei and their hunt): Era 2, rumour (PG-03.L1). The sewers and the sanctum stand in Era 1 (FG-114) | GDD place; site and depths proposal |
| **UL-07** | The bank flood tubes of New Downtown | Flood tubes (oval brick) | MA-03, MA-05 | 3.0 to 63.0 | Row 60: Era 1 world (gated and dry). The croc is row 62, Era 2; row 62 pools it in PG-03.L1, so its nest is UL-11 (notes) | GDD place; routes proposal |
| **UL-08** | The Old Downtown flood tube (FG-116's way out) | Flood tube (oval brick) | MA-01, MA-03, MA-15 | 3.0 to 58.0 | Row 60: Era 1 world | GDD place; route proposal |
| **UL-09** | The brick catacombs | Gallery grid (brick) | MA-01 | 49.7 to 58.4 | Row 60: Era 1 (the tunnels are world; what lives in them is Era 2) | GDD place; grid and depth proposal |
| **UL-10** | Old Downtown storm drains and the cistern | Storm drains and a vaulted cistern | MA-01 | 39.2 to 65.6 | Row 103 (the clown): Era 2, PG-03.L1. The drains and cistern stand in Era 1 (FG-114; row 60) | GDD place; positions proposal |
| **UL-11** | The flooded drain canals | Low-level interceptor canals (flooded) | MA-01, MA-12 | -1.0 to 5.5 | Rows 62 and 100 (the croc and its hunt): Era 2, rumour (PG-03.L1). The canals stand in Era 1 (FG-87) | GDD place; route, depth and outfall proposal |
| **UL-12** | The quarry tunnels (the Cave Emirate's) | Limestone quarry adits and galleries | MA-20 | 562.0 to 575.0 | Row 43: Era 1; the Cave Emirate row 83, Era 1 | Canon (FG-62); network proposal |
| **UL-13** | The cross-street smuggling tunnels | Hand-dug tunnels (twelve) | MA-16, MA-28, MA-27 | 22.3 to 41.9 | Row 71 (the loop): Era 2. The tunnels stand in Era 1 (FG-67; row 60) | GDD place; positions and depths proposal |
| **UL-14** | The pneumatic tube (Bates pavilion to the Velvet Bunker) | Pneumatic capsule tube | MA-20, MA-19, MA-15, MA-03 | -15.0 to 518.7 | Rows 16 and 123: Era 2 (capsules, booths, trapdoors). Era 1: a utility right-of-way with "Bates Fibre" manholes, vent stacks and huts (MI-015) | GDD place; line, depth and huts proposal |
| **UL-15** | The Velvet Bunker | Underground stadium complex | MA-20 | 385.0 to 502.4 | Rows 47 and 123: Era 2. Nothing of it shows on the Era 1 map | GDD place; site and depth proposal |
| **UL-16** | The Crater Graboids' ground | Natural burrowing ground | MA-20 | 478.4 to 540.1 | Rows 48 and 105: Era 2, rumour (PG-03.L8); Bunker Zero Crater row 121, Era 2. The craters stand in Era 1 (row 43) | GDD place; band proposal; MG-156's site waits on Gate 70 (OQ-25) |
| **UL-17** | The Central Reserve vaults | Vault levels | MA-03 | 31.0 to 60.0 | Row 13: Era 1. Project TOMORROW's vault-door part (MG-159, row 122) is Era 2 | Canon place (FG-42); box and levels proposal |
| **UL-18** | The Diamond District vaults | Vault levels | MA-28 | 53.0 to 61.5 | Row 81: Era 1 | GDD gang; vault site proposal |
| **UL-19** | The precursor and catalyst vaults | Vaults | MA-21 | 8.8 to 17.4 | Row 129: Era 1 ("World. No item uses them") | GDD place; site proposal |
| **UL-20** | The river tunnel (finished six years, never opened) | Road tunnel, hairpin under the river | MA-29, MA-31 | -16.0 to 19.4 | Era 1: the finished, unopened tunnel stands closed, lit and signed (FG-30); M-C1R-04 drives through it (MS-104) | Canon place (FG-30); alignment and depth proposal |
| **UL-21** | The salt mine | Salt mine: two levels, two shafts | MA-21, MA-12 | -325.0 to 20.0 | Both eras (MI-084): Era 1 world (mothballed); Era 2 the invitational and dark race. Row 60 for the depth | Adopted idea; footprints from Gate 7, levels proposal |
| **UL-22** | The seabed (MA-26) and the harbour floor | Seabed bands | see 3.2 | not drawn | Row 60: Era 1 and 2 (the seabed is world; what lives there is Era 2). The harbour mud and pier stand in Era 1 (FG-74) | Gate 6 bands; no change |
| **UL-23** | Atlantis and Barnacle Davey's galleon (reserved seabed site) | Seabed site (Era 2) | MA-24 | 542 to 602 m below datum | Rows 63 and 109: Era 2. Nothing shows in Era 1 | Proposal for Gate 61 |
| **UL-24** | The Trench and the Maelstrom | Seabed feature | MA-24 | 1,371 m below datum | Row 36: Era 2 (the monsters; rumour, PG-03.L5); the Trench and the Maelstrom stand in Era 1 (FG-87) | Gate 6 sites; no change |
| **UL-25** | The Prism Lights: the buried street of the nine blocks | Vault-light street (raised blocks) | MA-01 | 51.2 to 60.0 | Both eras (MI-147): world; Era 2 finds count to collections | Adopted idea; blocks proposal |
| **UL-26** | The Hum: the steam pumping engine | Engine chamber | MA-01 | 8.0 to 18.0 | Both eras (MI-195): world | Adopted idea; site proposal |
| **UL-27** | The Lost River | Brick culvert (buried creek) | MA-01, MA-15, MA-12, MA-17, MA-13 | -0.5 to 79.1 | Both eras (MI-190): world | Adopted idea; route and profile proposal |
| **UL-28** | The Mechanics' Institute's flooded sub-basement | Sub-basement (flooded) | MA-01 | 46.2 to 51.5 | Both eras (MI-132): world; Era 2 schematics | Adopted idea; site proposal (civic blocks, Gates 21 and 22) |
| **UL-29** | Live subway Line 1 (reserved corridor for Gate 16) | Subway tunnels and stations (reservation) | MA-03, MA-01, MA-02, MA-04 | 55.0 to 93.5 | No 19.4 row for the live subway; stations Era 1 world (Gate 16 rules) | Reservation for Gate 16; proposal |
| **UL-30** | The Alibi Below (closed station on Line 1) | Closed station | MA-01 | 55.0 to 64.0 | As MG-243: the building is Era 1 world (a closed station), the guild Era 2 | Proposal (OQ-36 is the GDD thread's) |
| **UL-31** | The sinkhole void and the federal listening post | Collapse zone and wiretap room | MA-16 | 17.0 to 42.7 | Era 1: grounded subsidence only ("Road Settling"); Era 2: the avenue collapses (MI-023). The listening post is grounded and hidden in Era 1 | Adopted idea; depths proposal |
| **UL-32** | Corridor storm drains, the compound's drain and the bluff outfall | Storm drains and outfall tunnel | MA-21, MA-12 | 4.0 to 16.0 | Era 1 world; row 136 (the Depot Rip) not used by the story | GDD place; routes proposal |
| **UL-33** | Cellars and drains under the head of the docks | Cellar layer and drains | MA-12 | -5.0 to 74.9 | Era 1 world | Gate 7 footprint; contents proposal |
| **UL-34** | Little Italy's cellar layer and Prohibition passages | Cellar layer and passages | MA-14 | 0.4 to 82.5 | Era 1 world | Adopted ideas; contents proposal |
| **UL-35** | Sub-Pen 09 | Covered submarine pen cut into the headland | MA-12, MA-24 | -12.0 to 14.0 | Row 33: Era 1 and 2 (the drydock is world; its core is Project TOMORROW's, Era 2) | GDD place; pen plan proposal |
| **UL-36** | The Eclipse's submarine pen (working assumption, OQ-63) | Covered pen off a canal | MA-10 | -6.0 to 8.0 | Row 75: Era 1 (the Cártel del Eclipse and its submarines) | Working assumption; OQ-63 is the story and GDD threads' |
| **UL-37** | Nereid Station's moon pool | Moon pool shaft | MA-12 | -25.0 to 3.6 | Both eras (MI-108) | Adopted idea; Gate 6 site |
| **UL-38** | The tunnel under the Supermax wall | Old drain tunnel | MA-22 | 3.0 to 13.8 | Era 1 (story place) | Story place; route proposal |
| **UL-39** | Rookwood's guano cave | Natural cave | MA-06 | 195.9 to 230.0 | Row 146: Era 2 (not on the Era 1 map; Gate 9 rules what stands) | GDD place; site proposal |
| **UL-40** | The Continuity Doomsday Bunker | Bunker | MA-06 | 195.0 to 240.0 | Row 23: Era 1 | GDD place; site proposal |
| **UL-41** | The sea pens | Sea caves at water level | MA-06 | -4.0 to 131.3 | Row 100 (the fighting pits): Era 2, parked. In Era 1 only the three caves show, gated and private, a smugglers' cove rumour (MI-007); the cage dock, lift, arena and ballroom are Era 2 | Adopted idea; caves proposal |
| **UL-42** | The coastal batteries' magazines and hoists | Magazines tunnelled into the cliffs | MA-06, MA-12 | 2.0 to 90.9 | Both eras (MI-133): Era 1 concrete ruins; Era 2 schematics | Adopted idea; positions proposal |
| **UL-43** | The Tide Dojo's sea cave | Sea cave | MA-07, MA-24 | -2.0 to 10.0 | Both eras (MI-151) | Adopted idea; Gate 6 site |
| **UL-44** | The forty sealed fallout shelters | Shelters (basements) | MA-15, MA-12, MA-03, MA-01, MA-08, MA-29, MA-11, MA-28, MA-07, MA-06, MA-27, MA-05, MA-16, MA-14, MA-02, MA-13, MA-10, MA-09 | 0.2 to 215.6 | Both eras (MI-126): Era 1 world | Adopted idea; sites proposal |
| **UL-45** | The Lost Lode | Prospector's adit | MA-19 | 1276.7 to 1280.9 | Both eras (MI-174): the ore Era 1, a staked claim Era 2 | Adopted idea; Gate 6 site |
| **UL-46** | The drowned town | Underwater town | MA-19 | 3 to 28 m below the surface | Both eras (MI-169) | Adopted idea; Gate 6 site |
| **UL-47** | The Broken Arrow's casing under the tarn | Underwater find | MA-19 | 23 to 25 m below the surface | Both eras (MI-171); the casing as a trophy Era 2; MD-13 | Adopted idea; Rachel's MD-13 |
| **UL-48** | The insurance lake's cars | Underwater benches | MA-19 | 12 to 70 m below the surface | Both eras (MI-143) | Adopted idea; Gate 6 site |
| **UL-49** | The follies' underground pieces (tunnel to nowhere, shell grotto, tycoon's tomb) | Follies (not placed here) | see 3.2 | not drawn | Both eras (MI-185) | Adopted idea; sites left to the area gates |
| **UL-50** | The getaway cars (walled up, buried or sunk) | Finds (not placed here) | see 3.2 | not drawn | Both eras (MI-175) | Adopted idea; sites left to the area gates |
| **UL-51** | Disco Coral's flooded studio basement | Flooded basement (not placed here) | see 3.2 | not drawn | Both eras (MI-152) | Adopted idea; site left to Gate 40 |
| **UL-52** | The wreck field and the sunken strongroom | Wrecks | MA-24 | 62 to 85 m below datum | Era 1: grounded wrecks only (MI-082 Fix); Era 2 contents | Adopted idea; Gate 6 site |
| **UL-53** | Other seabed finds | Seabed finds | MA-24, MA-30 | 8 to 1,799 m below datum | Both eras unless the idea says Era 2 | Adopted ideas; Gate 6 sites |
| **UL-54** | Where the Good Standing sank | Wreck site | MA-24 | 3,203 to 3,233 m below datum | Only after the ship sinks in the story (MS-008), so the wreck is never on the Era 1 map | Gate 6 site |
| **UL-55** | Landfill cell 9 (fill, not a void) | Landfill cell | MA-21 | 4.9 to 35.4 | Both eras (MI-138) | Adopted idea; site proposal |
| **UL-56** | The genetics lab under the fake boulder | Laboratory (two levels) with a hatch shaft | MA-17 | 70.0 to 86.0 | Row 42: Era 2, rumour (PG-03.L8). Nothing shows in Era 1 | GDD place; site from adopted MI-019; size and depth proposal |
| **UL-57** | The Iron Cradle's oldest foundry pit | Casting pit in a foundry floor | MA-15 | 10.1 to 26.6 | Row 122: Era 2 (the Tomorrow-Man Mk. 0). The pit stands in Era 1 (FG-96, the map's reading) | GDD place; site, size and depth proposal (Gate 49 sites the foundry) |
| **UL-58** | MS-069's garage, P1 to P3 | Three-level garage under a tower | MA-03 | 81.6 to 95.7 | No row: a story place (MS-069; M-C1D-19, M-C1D-21), Era 1 world | Story place (MS-069); site, size and depth proposal for Gate 28 |

### 3.2 The layers one by one

For each part: its footprint (vertices in km; a line's vertices with its width), its size (a line's length, or a plan area), its band in m MSL, the depth of its floor below the ground and its cover (the least ground over its crown, 0 where it opens to the air), and the ground height over it. Entrances give the grid point, the square and the area the point lies in. The forty shelters of UL-44 are in appendix B.

#### UL-01 The old subway line (bricked-up, closed)

- **Kind:** Railway tunnel, twin track. **Status:** Canon place (FG-51); line, depth and length proposal.
- **Source:** FG-51; MS-048; MG-012 (row 11); DOS-02 L1 (via FG-51).
- **Era:** Row 11 (the DARPA rumour), Era 2, not placed. The line is Era 1 world: closed, dark, bricked at the station (FG-51).
- **Under:** MA-01 Old Downtown (100%).

| Part | Footprint (km) | Size | Band (m MSL) | Floor below ground (m); cover | Ground (m MSL) |
| --- | --- | --- | --- | --- | --- |
| running tunnel | (5.030, 23.300) to (4.800, 23.300); 9 m wide | 230 m | 40.5 to 48.5 | 19.2 to 20.1; cover 11.7 | 59.8 to 61.1 |

No entrance of its own: the line is reached only through its station (UL-02), behind the L1 seal.

**Connections:** UL-02: The line runs through its station. UL-03: Beyond the second wall the line is inside the reserved volume.

**Notes.** Twin track, 9 m wide and 7.5 m high, invert 41.0 m MSL at the east headwall (5.030, 23.300) falling 0.2% west. The line runs on 100 m beyond the platform's west end to the second wall at (4.800, 23.300), which DOS-02 says is not the Regulator's; there it ends for this gate. This gate does not say whose the station's own bricks are.

#### UL-02 The bricked-up station and its steel street door (L1 seal)

- **Kind:** Station, stair and passage. **Status:** Canon place (FG-51); door at MP-011 (Gate 7); station plan proposal.
- **Source:** FG-51; FG-58; MS-048; MP-011 (Gate 7); FG-121.
- **Era:** Era 1: the closed station stands, its street door sealed (FG-51; row 11 for the rumour beyond, Era 2).
- **Under:** MA-01 Old Downtown (77%); MA-02 The Hood ("Rich Ghetto") (23%).

| Part | Footprint (km) | Size | Band (m MSL) | Floor below ground (m); cover | Ground (m MSL) |
| --- | --- | --- | --- | --- | --- |
| platform tunnel | rectangle x 4.900 to 5.020, y 23.288 to 23.312 | 2,880 m² | 41.0 to 49.0 | 19.2 to 20.1; cover 11.2 | 60.2 to 61.1 |
| passage | (5.020, 23.300) to (5.240, 23.300); 4 m wide | 220 m | 45.5 to 54.5 | 10.3 to 15.5; cover 6.8 | 61.0 to 63.0 |
| street stair | shaft at (5.248, 23.300), 8 m across | 50 m² | 51.0 to 60.8 | shaft, 9.8 deep | 60.8 |

| Entrance | Grid point | Square | Area | Era and state |
| --- | --- | --- | --- | --- |
| Steel street door, sealed (L1) | (5.250, 23.300) | F24 | MA-02 The Hood ("Rich Ghetto") | Era 1: sealed, the L1 seal on it (FG-51); the only way in |

**Notes.** Platform tunnel 120 m by 24 m, rails at 42.0 m MSL, with 11.2 to 12.1 m of ground over its crown. FG-12 puts the Hood inside Old Downtown; the MA-01/MA-02 line crosses y 23.300 at x 5.038, and the platform lies wholly west of it, under Old Downtown proper (FG-51). The 220 m passage rises 5.5 m east to the stair; all of it but its first 18 m, and the stair, lie under the Hood, so the door is on the Crown's ground (FG-58). As the L1 seal site, the station holds the war stock of the house whose ground lies in its district (FG-121). Its district is Old Downtown, which holds the Hood (FG-12), the Crown's ground (FG-58), so the map reads the stock as the Crown's.

#### UL-03 Reserved volume for the DARPA portal ring

- **Kind:** Reserved volume (empty until story Gate 94). **Status:** Reservation only; position is story Gate 94's.
- **Source:** MG-012 (row 11); FG-51; DOS-02 L1 via FG-51; OQ-12; PG-03.L1.
- **Era:** Row 11: Era 2, rumour (PG-03.L1). Nothing is shown in either era until story Gate 94 places the ring.
- **Under:** MA-01 Old Downtown (100%).

| Part | Footprint (km) | Size | Band (m MSL) | Floor below ground (m); cover | Ground (m MSL) |
| --- | --- | --- | --- | --- | --- |
| reserved volume | rectangle x 4.600 to 4.800, y 23.270 to 23.330 | 12,000 m² | 25.0 to 50.0 | 33.4 to 35.0; cover 8.4 | 58.4 to 60.0 |

No entrance. Nothing opens into the volume, and nothing is placed in it, until story Gate 94 rules (section 6).

**Notes.** "Further down the bricked-up line, behind a wall that is not the Regulator's": the volume starts at the second wall (x 4.800), 100 m beyond the platform's west end, and runs 200 m west, 60 m wide, from 25 to 50 m MSL (8.4 to 35.0 m below the street). The old line runs into it and stops there. No other layer may enter it or come within 40 m of it in plan; the nearest is UL-11's outfall canal, 46 m to the west.

#### UL-04 Sunken Station Zero

- **Kind:** Station (tilted hall, platforms and sunken trackways; booking hall). **Status:** GDD place; site and depths proposal (MC-13).
- **Source:** MG-059; FG-68; MI-036; MI-079; MG-232; MS-135.
- **Era:** No row of its own: the station stands in Era 1 (FG-68, the map's reading); Servo Saints' parts chapel in the booking hall is Era 2 (MG-232, C.10).
- **Under:** MA-33 The junkyard (100%).

| Part | Footprint (km) | Size | Band (m MSL) | Floor below ground (m); cover | Ground (m MSL) |
| --- | --- | --- | --- | --- | --- |
| station hall | rectangle x 3.715 to 3.815, y 25.440 to 25.470 | 3,000 m² | 1.7 to 25.0 | 14.0 to 28.6; cover 4.8 | 29.8 to 30.3 |
| booking hall | rectangle x 3.8150 to 3.8550, y 25.4475 to 25.4675 | 800 m² | 18.0 to 24.0 | 11.9 to 12.3; cover 5.9 | 29.9 to 30.3 |
| kiosk stair | shaft at (3.808, 25.447), 4 m across | 13 m² | 17.0 to 29.9 | shaft, 12.9 deep | 29.9 |
| vent shaft | shaft at (3.7700, 25.4595), 3 m across | 7 m² | 9.5 to 30.1 | shaft, 20.6 deep | 30.1 |
| bricked stub west | (3.715, 25.450) to (3.565, 25.450); 10 m wide | 150 m | 1.8 to 7.8 | 28.2; cover 22.2 | 29.9 |
| bricked stub east | (3.8150, 25.4435) to (3.9650, 25.4435); 7 m wide | 150 m | 15.8 to 21.8 | 14.0; cover 8.0 | 29.8 |

| Entrance | Grid point | Square | Area | Era and state |
| --- | --- | --- | --- | --- |
| Kiosk stair, its foot at the first car (the doorman) | (3.808, 25.447) | D26 | MA-33 The junkyard | Era 1: a locked kiosk with a floor grate; Era 2: the Bolt Club's door |
| Vent shaft in the yard (MI-036) | (3.7700, 25.4595) | D26 | MA-33 The junkyard | Era 1 world: the tyre fire at its foot |

**Connections:** UL-05: The four cars stand in the hall's south trackway, beside the island platform.

**Notes.** The hall is 100 by 30 m, and everything in it tilts 8 degrees (0.1405 m in every metre), falling west from its high east end, as MI-036's 1894 subsidence left it. Across it, from south to north: the south trackway (y 25.440 to 25.445), where the four cars stand (UL-05); the island platform (y 25.445 to 25.455), the tilted platform; the north trackway (y 25.455 to 25.460); and a side platform (y 25.460 to 25.470). At a point s metres west of the east wall (x 3.815), the platforms' surface is at 18.0 - 0.1405 s m MSL, the trackways' bed (rail level) 2.2 m below it and the hall's crown 7.0 m above it, so the platform falls from 18.0 m MSL at the east wall to 3.9 m at the west wall. Black water stands in the hall's low end with its surface at 7.66 m MSL: a metre deep over the trackway bed at the cars' low end, 65 m from the east wall; it covers the platform from 73.6 m west of the east wall, is 3.7 m deep over it at the west wall, and fills the bricked west stub almost to its roof. The kiosk stands in the yard at (3.808, 25.447), over the island platform's south edge 7 m from the east wall. Its stair drops 12.9 m through the hall's roof to the platform, and its foot is at the first car's east door, 1 m from the car's end, where the doorman stands. The floor grate in the kiosk looks straight down the stairwell onto the tilted platform, which runs down into the black water. The vent shaft rises 40 m away at (3.7700, 25.4595), from the north trackway's bed at 9.5 m MSL, 45 m west of the east wall: the tyre fire burns at its foot, across the island platform from the third car, and its smoke goes up the shaft. The booking hall (x 3.815 to 3.855, y 25.4475 to 25.4675, level from 18.0 to 24.0 m MSL) opens off the platform's high end; in Era 2 Servo Saints' parts chapel is in it (MG-232), next door to the club (MI-114). Both tunnel mouths are bricked at the hall's ends: the west stub, 10 m wide, runs 150 m west at the low end's bed level (1.7 m MSL) and is flooded; the east stub, 7 m wide, runs 150 m east along the south trackway at the high end's bed level (15.8 m MSL). What lies past them is Gates 62 and 94's. The station is 0.63 ha in plan underground (the hall 0.30 ha, the booking hall 0.08 ha, the stubs 0.25 ha), with the kiosk, its grate and the vent in the yard above: toward MG-059's class M (1 to 10 ha, part underground). Gate 49 sizes the yard. The crown has 4.8 m or more of ground over it.

#### UL-05 The buried 1892 cars (the Bolt Club, robot fights only)

- **Kind:** Four buried cars in the station's sunken trackway. **Status:** GDD place; cars and depths proposal.
- **Source:** MG-058; FG-68; MI-036; MI-114; MS-135; MG-212.
- **Era:** Rows 52, 96, 119 and 126: Era 2 (robot fights only, D-80; name MC-05).
- **Under:** MA-33 The junkyard (100%).

| Part | Footprint (km) | Size | Band (m MSL) | Floor below ground (m); cover | Ground (m MSL) |
| --- | --- | --- | --- | --- | --- |
| the four cars | (3.8090, 25.4435) to (3.7500, 25.4435); 3 m wide | 59 m | 6.7 to 19.0 | 14.9 to 23.2; cover 10.9 | 29.8 |

| Entrance | Grid point | Square | Area | Era and state |
| --- | --- | --- | --- | --- |
| The kiosk stair's foot, in the first car (the doorman) | (3.808, 25.447) | D26 | MA-33 The junkyard | Era 2 |

**Connections:** UL-04: In the station's south trackway, their floors below the platform.

**Fix lines and conditions carried (map idea ledger):**

- MI-036: "keep it below platform level." Held: the cars stand in the station's own sunken trackway beside the tilted platform, and their floors are 1.0 m below the platform beside them all along the train; their low end stands in 1.0 m of black water (section 4.7; attempt 1 R-2, option (a)).
- MI-114: "shelve heads in the boss's end car, not the 3 m ring car; Servo Saints sells parts." Held: the ring is the second car, its doors open onto the island platform; the head shelves are in the fourth, the boss's end car, by the empty charging dock; Servo Saints' parts chapel is in the booking hall off the platform's high end (UL-04), next door.

**Notes.** The four 1892 wooden cars stand in the station's south trackway, wedged against the island platform's edge, on the 8-degree tilt: each 14 by 3 m, 1 m apart, 59 m in all, from 6 to 65 m west of the east wall. The part is the cars' body from the rails to the roofs (4.0 m). Their floors are 1.2 m above the rails, so 1.0 m below the platform beside them all along the train: the train is below platform level (MI-036's Fix). Their low end, the fourth car's west end, stands in a metre of black water. The ring car's doors open onto the island platform, 5.4 m or more above the water, where the crowd stands. The table below gives each car. The cars lie inside the hall (UL-04), so their plan is counted there, not here.

| Car | x, east to west (km) | From the east wall (m) | Platform beside it (m MSL) | Floor (m MSL) | Rails (m MSL) | What |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 3.809 to 3.795 | 6 to 20 | 17.2 to 15.2 | 16.2 to 14.2 | 15.0 to 13.0 | The doorman, at the kiosk stair's foot (MI-036) |
| 2 | 3.794 to 3.780 | 21 to 35 | 15.0 to 13.1 | 14.0 to 12.1 | 12.8 to 10.9 | The ring: seats ripped out, a 14 by 3 m fight space; its doors open onto the island platform, where the crowd stands (MI-036) |
| 3 | 3.779 to 3.765 | 36 to 50 | 12.9 to 11.0 | 11.9 to 10.0 | 10.7 to 8.8 | The pilot's booth, in the next car (MG-058, MG-212) |
| 4 | 3.764 to 3.750 | 51 to 65 | 10.8 to 8.9 | 9.8 to 7.9 | 8.6 to 6.7 | The boss's end car: his empty chair, the head shelves and the empty charging dock (MI-036, MI-114); its west end in the black water |

The black water's surface is at 7.66 m MSL, so the fourth car's west end, whose rails are at 6.66 m, stands in 1.0 m of it, and its floor there is 0.2 m above the water. On the y line of the cars, y 25.4435.

#### UL-06 The trunk sewers and the Sewer Sanctum

- **Kind:** Trunk sewers and storm-overflow chamber. **Status:** GDD place; site and depths proposal.
- **Source:** MG-072 (rows 61, 100); FG-114; MI-055; FG-03.
- **Era:** Rows 61 and 100 (the Toads, the Sensei and their hunt): Era 2, rumour (PG-03.L1). The sewers and the sanctum stand in Era 1 (FG-114).
- **Under:** MA-01 Old Downtown (78%); MA-02 The Hood ("Rich Ghetto") (20%); MA-12 The Docks (1%).

| Part | Footprint (km) | Size | Band (m MSL) | Floor below ground (m); cover | Ground (m MSL) |
| --- | --- | --- | --- | --- | --- |
| sanctum dome | circle centred (5.025, 22.930), radius 20 m | 1,256 m² | 27.8 to 48.1 | 30.0; cover 10.0 | 57.8 to 58.1 |
| trunk 1 west | (5.005, 22.930) to (3.600, 22.930); 3 m wide | 1,405 m | 36.1 to 44.8 | 16.0; cover 13.0 | 52.1 to 57.8 |
| trunk 2 north-west | (5.010, 22.945) to (4.750, 23.100); 3 m wide | 303 m | 41.8 to 45.0 | 16.0; cover 13.0 | 57.8 to 58.0 |
| trunk 3 north-east | (5.038, 22.945) to (5.200, 23.120); 3 m wide | 238 m | 41.3 to 46.5 | 16.0; cover 13.0 | 57.3 to 59.5 |
| trunk 4 east | (5.045, 22.930) to (5.240, 22.930); 3 m wide | 195 m | 37.6 to 46.4 | 16.0; cover 13.0 | 53.6 to 59.4 |
| trunk 5 south-west | (5.008, 22.918) to (4.650, 22.780); 3 m wide | 384 m | 38.5 to 44.7 | 16.0; cover 13.0 | 54.5 to 57.7 |
| storm overflow | (5.025, 22.910) to (5.025, 22.560) to (4.965, 22.420); 3 m wide | 502 m | 3.0 to 31.0 | 1.5 to 48.1; cover 0.0 | 4.5 to 57.7 |

| Entrance | Grid point | Square | Area | Era and state |
| --- | --- | --- | --- | --- |
| Storm-overflow outfall in the Bayou Wall | (4.965, 22.420) | E23 | MA-12 The Docks | Era 1 world |
| Manhole at the base of a vent column, e.g. over trunk 1 | (4.700, 22.930) | E23 | MA-01 Old Downtown | Era 1 world; about 200 columns, each with a hatch (MI-055 Fix) |

**Fix lines and conditions carried (map idea ledger):**

- MI-055: "a 30 cm pipe cannot pass a 7-ft rat; he should exit by a hatch or manhole at each column's base." Held: every vent column stands over a branch sewer with a manhole at its base (the second entrance), so the Sensei leaves by the manholes, not the pipes.

**Notes.** The 40 m brick dome straddles the MA-01/MA-02 line, as MI-055 asks ("under A-01 and A-02"). Five trunk sewers, 3 m egg-shaped brick with their inverts 16 m below the street, meet in it over a weir and a 4 m waterfall (MI-055), and the storm overflow leaves its south side, falling from 28 to 3 m MSL to the Bayou Wall. The about 200 vent columns stand on street corners over branch sewers 3 to 8 m down, which Gates 23 and 25 draw. The dome, the trunks and the overflow cover about 1.0 ha, class M as MG-072 asks.

#### UL-07 The bank flood tubes of New Downtown

- **Kind:** Flood tubes (oval brick). **Status:** GDD place; routes proposal.
- **Source:** MG-070 (row 60); MI-014; FG-42.
- **Era:** Row 60: Era 1 world (gated and dry). The croc is row 62, Era 2; row 62 pools it in PG-03.L1, so its nest is UL-11 (notes).
- **Under:** MA-03 New Downtown (96%); MA-05 Chinatown (4%).

| Part | Footprint (km) | Size | Band (m MSL) | Floor below ground (m); cover | Ground (m MSL) |
| --- | --- | --- | --- | --- | --- |
| tube A (under the vault floors) | (6.600, 23.080) to (6.270, 23.120) to (6.050, 23.750) to (5.908, 24.250) to (5.860, 24.420); 2.4 m wide | 1,696 m | 3.0 to 25.0 | 2.5 to 70.4; cover 0.0 | 6.9 to 83.4 |
| tube B | (6.500, 23.320) to (6.200, 23.900) to (5.908, 24.250); 2.4 m wide | 1,109 m | 8.0 to 63.0 | 15.3 to 72.2; cover 12.3 | 23.3 to 93.2 |

| Entrance | Grid point | Square | Area | Era and state |
| --- | --- | --- | --- | --- |
| Joint outfall at the foot of the gorge's east wall | (5.860, 24.420) | F25 | MA-05 Chinatown | Era 1 world; hand-cranked flood gates |

**Fix lines and conditions carried (map idea ledger):**

- "Keep the vault tubes clear of the Reserve once M-C2-09 moves it to sea." Held: tube A passes 6.1 m under the vault floors and has no door into them, so nothing in the tubes reaches the vaults, before or after M-C2-09.

**Notes.** Tube A passes 6 m under the vault floors with no door into them (MI-014's "old bank foundations still show"); tube B drains the plaza side and joins A at (5.908, 24.250). MI-014 puts the croc in these tubes in Era 2. DOC-04 19.4 row 62 pools it in PG-03.L1 (Old Downtown), as MI-014's critic B noted, so this gate gives it its nest in the flooded drain canals under Old Downtown (UL-11), and Gate 71 decides whether it also hunts these tubes.

#### UL-08 The Old Downtown flood tube (FG-116's way out)

- **Kind:** Flood tube (oval brick). **Status:** GDD place; route proposal.
- **Source:** MG-070 (row 60); FG-116; MS-046; MI-014 (the tube type).
- **Era:** Row 60: Era 1 world.
- **Under:** MA-01 Old Downtown (55%); MA-03 New Downtown (37%); MA-15 The Iron Cradle (7%).

| Part | Footprint (km) | Size | Band (m MSL) | Floor below ground (m); cover | Ground (m MSL) |
| --- | --- | --- | --- | --- | --- |
| flood tube | (4.600, 24.300) to (4.800, 24.620) to (4.950, 24.950) to (5.150, 25.070) to (5.450, 25.100) to (5.700, 25.220); 2.4 m wide | 1,552 m | 3.0 to 58.0 | 5.4 to 27.3; cover 2.4 | 8.8 to 72.6 |

| Entrance | Grid point | Square | Area | Era and state |
| --- | --- | --- | --- | --- |
| Outfall on the river's west bank | (5.700, 25.220) | F26 | MA-15 The Iron Cradle | Era 1 world; a hinged iron flap |

**Connections:** UL-09: Starts from the catacombs' east gallery (x 4.60) at (4.600, 24.300).

**Notes.** Oval brick, 3 m high and 2.4 m wide, falling 52 m in 1.55 km to an outfall 3 m above mean sea level on the river's west bank, 190 m west-north-west of the Iron Cradle pier (MP-006). It never meets the old line (UL-01): at the nearest they are 1.01 km apart.

#### UL-09 The brick catacombs

- **Kind:** Gallery grid (brick). **Status:** GDD place; grid and depth proposal.
- **Source:** MG-070 (row 60); FG-67; FG-116; MS-046; MP-010.
- **Era:** Row 60: Era 1 (the tunnels are world; what lives in them is Era 2).
- **Under:** MA-01 Old Downtown (100%).

| Part | Footprint (km) | Size | Band (m MSL) | Floor below ground (m); cover | Ground (m MSL) |
| --- | --- | --- | --- | --- | --- |
| gallery y 24.02 | (4.080, 24.020) to (4.620, 24.020); 2.5 m wide | 540 m | 49.8 to 55.8 | 12.0; cover 9.0 | 61.8 to 64.8 |
| gallery y 24.12 | (4.080, 24.120) to (4.620, 24.120); 2.5 m wide | 540 m | 50.7 to 56.7 | 12.0; cover 9.0 | 62.7 to 65.7 |
| gallery y 24.22 | (4.080, 24.220) to (4.620, 24.220); 2.5 m wide | 540 m | 51.5 to 57.5 | 12.0; cover 9.0 | 63.5 to 66.5 |
| gallery y 24.32 | (4.080, 24.320) to (4.620, 24.320); 2.5 m wide | 540 m | 52.4 to 58.4 | 12.0; cover 9.0 | 64.4 to 67.4 |
| gallery x 4.10 | (4.100, 24.000) to (4.100, 24.340); 2.5 m wide | 340 m | 49.7 to 55.6 | 12.0; cover 9.0 | 61.7 to 64.6 |
| gallery x 4.20 | (4.200, 24.000) to (4.200, 24.340); 2.5 m wide | 340 m | 50.3 to 56.1 | 12.0; cover 9.0 | 62.3 to 65.1 |
| gallery x 4.30 | (4.300, 24.000) to (4.300, 24.340); 2.5 m wide | 340 m | 50.8 to 56.7 | 12.0; cover 9.0 | 62.8 to 65.7 |
| gallery x 4.40 | (4.400, 24.000) to (4.400, 24.340); 2.5 m wide | 340 m | 51.4 to 57.3 | 12.0; cover 9.0 | 63.4 to 66.3 |
| gallery x 4.50 | (4.500, 24.000) to (4.500, 24.340); 2.5 m wide | 340 m | 52.0 to 57.8 | 12.0; cover 9.0 | 64.0 to 66.8 |
| gallery x 4.60 | (4.600, 24.000) to (4.600, 24.340); 2.5 m wide | 340 m | 52.5 to 58.4 | 12.0; cover 9.0 | 64.5 to 67.4 |

| Entrance | Grid point | Square | Area | Era and state |
| --- | --- | --- | --- | --- |
| Cellar stair from the brownstone's back room (FG-116) | (4.300, 24.300) | E25 | MA-01 Old Downtown | Era 1 world |
| Padlocked lane grating | (4.100, 24.020) | E25 | MA-01 Old Downtown | Era 1 world |

**Connections:** UL-08: The flood tube leaves the east gallery (x 4.60) at (4.600, 24.300), 20 m south of the grid's north-east corner.

**Notes.** Four east-west galleries of 540 m and six north-south galleries of 340 m, 2.5 m wide, floor 12 m and crown 9 m below the street: 4.20 km of brick gallery in all.

#### UL-10 Old Downtown storm drains and the cistern

- **Kind:** Storm drains and a vaulted cistern. **Status:** GDD place; positions proposal.
- **Source:** MG-120 (row 103); FG-114; MI-054; MI-189 (the listening drain).
- **Era:** Row 103 (the clown): Era 2, PG-03.L1. The drains and cistern stand in Era 1 (FG-114; row 60).
- **Under:** MA-01 Old Downtown (100%).

| Part | Footprint (km) | Size | Band (m MSL) | Floor below ground (m); cover | Ground (m MSL) |
| --- | --- | --- | --- | --- | --- |
| trunk west | (3.845, 23.800) to (3.550, 23.800); 1.5 m wide | 295 m | 54.4 to 55.9 | 5.0; cover 3.5 | 59.4 |
| trunk north | (3.880, 23.825) to (3.880, 24.200); 1.5 m wide | 375 m | 54.7 to 59.3 | 5.0; cover 3.5 | 59.7 to 62.8 |
| trunk east | (3.915, 23.800) to (4.220, 23.800); 1.5 m wide | 305 m | 54.5 to 57.2 | 5.0; cover 3.5 | 59.5 to 60.7 |
| trunk south | (3.880, 23.775) to (3.880, 23.300); 1.5 m wide | 475 m | 50.2 to 55.7 | 5.0; cover 3.5 | 55.2 to 59.2 |
| branch to MI-147 | (3.880, 23.370) to (4.150, 23.370); 1.5 m wide | 270 m | 50.8 to 53.2 | 5.0; cover 3.5 | 55.8 to 56.7 |
| branch to the Alibi Below | (3.880, 24.200) to (4.050, 24.500) to (4.400, 24.700) to (4.440, 24.770); 1.5 m wide | 829 m | 56.8 to 65.6 | 6.0; cover 4.5 | 62.8 to 70.1 |
| cistern | rectangle x 3.845 to 3.915, y 23.775 to 23.825 | 3,500 m² | 39.2 to 51.7 | 20.0; cover 8.0 | 59.2 to 59.7 |

| Entrance | Grid point | Square | Area | Era and state |
| --- | --- | --- | --- | --- |
| Padlocked kiosk "Victorian Cistern: Tours Suspended" | (3.880, 23.790) | D24 | MA-01 Old Downtown | Era 1 world |
| Street grates (about 40 within 600 m), e.g. on the bar street | (3.950, 23.800) | D24 | MA-01 Old Downtown | Era 1 world |

**Connections:** UL-25: Branch to MI-147's buried street at (4.150, 23.370). UL-30: Branch to the Alibi Below's sewer door at (4.440, 24.770).

**Notes.** Cistern 70 by 50 m, floor 20 m and crown 8 m below the bar street (y 23.80, x 3.73 to 4.03). Drains 1.5 m high, invert 5 m below the street; MI-189's listening drain is the east trunk under the bar street.

#### UL-11 The flooded drain canals

- **Kind:** Low-level interceptor canals (flooded). **Status:** GDD place; route, depth and outfall proposal.
- **Source:** MG-073 (rows 62, 100); FG-87; Gate 6 section 7.4; MF-230.
- **Era:** Rows 62 and 100 (the croc and its hunt): Era 2, rumour (PG-03.L1). The canals stand in Era 1 (FG-87).
- **Under:** MA-01 Old Downtown (98%); MA-12 The Docks (2%).

| Part | Footprint (km) | Size | Band (m MSL) | Floor below ground (m); cover | Ground (m MSL) |
| --- | --- | --- | --- | --- | --- |
| main canal | (3.660, 23.640) to (4.730, 23.640); 8 m wide | 1,070 m | -1.0 to 5.5 | 58.6 to 63.2; cover 52.6 | 58.1 to 62.2 |
| outfall canal | (4.550, 23.640) to (4.550, 22.430); 8 m wide | 1,210 m | -1.0 to 5.0 | 44.5 to 62.2; cover 38.5 | 43.5 to 61.2 |
| north branch | (4.200, 23.640) to (4.200, 23.920); 6 m wide | 280 m | -0.5 to 4.8 | 59.4 to 62.1; cover 54.4 | 59.2 to 61.6 |

| Entrance | Grid point | Square | Area | Era and state |
| --- | --- | --- | --- | --- |
| Tidal flap outfall in the Bayou Wall | (4.550, 22.430) | E23 | MA-12 The Docks | Era 1 world; passable at low water |

**Connections:** UL-26: The Hum's pumps draw from the outfall canal at (4.550, 22.700).

**Notes.** An 1890s low-level interceptor at sea level: invert -1 m, 6 m high, 8 m wide, flooded at every tide. It discharges by a tidal flap into the bayou at the foot of the Bayou Wall (answers MF-230).

#### UL-12 The quarry tunnels (the Cave Emirate's)

- **Kind:** Limestone quarry adits and galleries. **Status:** Canon (FG-62); network proposal.
- **Source:** MG-049 (row 43); MG-103 (row 83); FG-62; MS-113; FG-73; MG-048.
- **Era:** Row 43: Era 1; the Cave Emirate row 83, Era 1.
- **Under:** MA-20 Sector 51 Outskirts (100%).

| Part | Footprint (km) | Size | Band (m MSL) | Floor below ground (m); cover | Ground (m MSL) |
| --- | --- | --- | --- | --- | --- |
| south-west drive | (9.700, 30.880) to (9.450, 30.800) to (9.300, 30.570); 6 m wide | 537 m | 562.0 to 575.0 | 3.7 to 121.8; cover 0.0 | 573.7 to 687.6 |
| west adit | (9.700, 30.950) to (9.350, 31.050); 5 m wide | 364 m | 562.0 to 573.0 | 100.4 to 163.2; cover 95.4 | 662.4 to 730.0 |
| north-west adit | (9.700, 31.020) to (9.450, 31.300); 5 m wide | 375 m | 562.0 to 573.0 | 119.9 to 163.7; cover 114.9 | 681.9 to 730.0 |
| cross gallery | (9.450, 30.800) to (9.350, 31.050) to (9.450, 31.300); 5 m wide | 539 m | 566.0 to 573.0 | 121.8 to 162.2; cover 116.8 | 687.8 to 730.0 |
| studio gallery | (9.550, 31.150) to (9.250, 31.250); 5 m wide | 316 m | 565.0 to 574.0 | 160.0 to 164.3; cover 156.0 | 728.7 to 730.0 |

| Entrance | Grid point | Square | Area | Era and state |
| --- | --- | --- | --- | --- |
| Adits in the quarry face (open pit) | (9.700, 30.950) | J31 | MA-20 Sector 51 Outskirts | Era 1 |
| South-west portal (the drive toward the Diamond District road) | (9.300, 30.570) | J31 | MA-20 Sector 51 Outskirts | Era 1 |

**Notes.** Adits from the quarry face run west under the first mesa (730 m) at 562 to 570 m MSL, up to 164 m under the mesa top; the open pit itself is surface. 2.13 km of tunnel.

#### UL-13 The cross-street smuggling tunnels

- **Kind:** Hand-dug tunnels (twelve). **Status:** GDD place; positions and depths proposal.
- **Source:** MG-087 (row 71); FG-67; FG-18; MI-023; MI-124; MI-140.
- **Era:** Row 71 (the loop): Era 2. The tunnels stand in Era 1 (FG-67; row 60).
- **Under:** MA-16 The Powderkeg Quarter (52%); MA-28 The Diamond District (25%); MA-27 The garment district (23%).

| Part | Footprint (km) | Size | Band (m MSL) | Floor below ground (m); cover | Ground (m MSL) |
| --- | --- | --- | --- | --- | --- |
| tunnel 1 | (2.6200, 25.0125) to (3.1000, 25.0125); 1.5 m wide | 480 m | 39.9 to 41.9 | 4.0; cover 2.0 | 43.9 |
| tunnel 2 | (2.6200, 25.0175) to (3.1000, 25.0175); 1.5 m wide | 480 m | 32.0 to 34.0 | 11.0; cover 9.0 | 43.0 |
| tunnel 3 | (2.6200, 25.0225) to (3.1000, 25.0225); 1.5 m wide | 480 m | 37.6 to 39.6 | 4.5; cover 2.5 | 42.1 |
| tunnel 4 | (2.6200, 25.0275) to (3.1000, 25.0275); 1.5 m wide | 480 m | 29.8 to 31.8 | 11.5; cover 9.5 | 41.3 |
| tunnel 5 | (2.6200, 25.0325) to (3.1000, 25.0325); 1.5 m wide | 480 m | 35.6 to 37.6 | 5.0; cover 3.0 | 40.6 |
| tunnel 6 | (2.6200, 25.0375) to (3.1000, 25.0375); 1.5 m wide | 480 m | 27.9 to 29.9 | 12.0; cover 10.0 | 39.9 |
| tunnel 7 | (2.6200, 25.0425) to (3.1000, 25.0425); 1.5 m wide | 480 m | 33.7 to 35.7 | 5.5; cover 3.5 | 39.2 |
| tunnel 8 | (2.6200, 25.0475) to (3.1000, 25.0475); 1.5 m wide | 480 m | 26.1 to 28.1 | 12.5; cover 10.5 | 38.6 |
| tunnel 9 | (2.6200, 25.0525) to (3.1000, 25.0525); 1.5 m wide | 480 m | 31.9 to 33.9 | 6.0; cover 4.0 | 37.9 |
| tunnel 10 | (2.6200, 25.0575) to (3.1000, 25.0575); 1.5 m wide | 480 m | 24.2 to 26.2 | 13.0; cover 11.0 | 37.2 |
| tunnel 11 | (2.6200, 25.0625) to (3.1000, 25.0625); 1.5 m wide | 480 m | 30.0 to 32.0 | 6.5; cover 4.5 | 36.5 |
| tunnel 12 | (2.6200, 25.0675) to (3.1000, 25.0675); 1.5 m wide | 480 m | 22.3 to 24.3 | 13.5; cover 11.5 | 35.8 |

| Entrance | Grid point | Square | Area | Era and state |
| --- | --- | --- | --- | --- |
| Cellar door, garment side (Cave Emirate) | (2.620, 25.040) | C26 | MA-27 The garment district | Era 1 world |
| Cellar door, diamond side (Chosen Ones) | (3.100, 25.040) | D26 | MA-28 The Diamond District | Era 1 world |

**Connections:** UL-31: All twelve meet the sinkhole void (Era 2) and the listening post's wires.

**Fix lines and conditions carried (map idea ledger):**

- MI-124: "no key opens the Alibi Hotels' rooms (C.12's 1920s flagship) or the Central Reserve (FG-42)." Held: the tunnels open only into the two cellars at their ends; the Alibi Below (UL-30) is 1.30 km away and the Central Reserve vaults (UL-17) 3.59 km away.

**Notes.** Twelve tunnels 1.5 m wide and 2 m high cross under the avenue at 5 m spacing, each at its own depth (floors 4.0 to 13.5 m), so all twelve show in the sinkhole's walls (MI-023). They stop at x 2.620, 40 m short of MI-140's lofts.

#### UL-14 The pneumatic tube (Bates pavilion to the Velvet Bunker)

- **Kind:** Pneumatic capsule tube. **Status:** GDD place; line, depth and huts proposal.
- **Source:** MG-162 (rows 16, 123); FG-70; FG-43; MI-015; MG-020.
- **Era:** Rows 16 and 123: Era 2 (capsules, booths, trapdoors). Era 1: a utility right-of-way with "Bates Fibre" manholes, vent stacks and huts (MI-015).
- **Under:** MA-20 Sector 51 Outskirts (29%); MA-19 The mountains, the mountain district and the mountain road (28%); MA-15 The Iron Cradle (27%); MA-03 New Downtown (16%).

| Part | Footprint (km) | Size | Band (m MSL) | Floor below ground (m); cover | Ground (m MSL) |
| --- | --- | --- | --- | --- | --- |
| tube | (6.820, 23.380) to (10.450, 30.800); 2 m wide | 8,260 m | -15.0 to 402.0 | 35.3 to 541.8; cover 33.3 | 20.3 to 639.5 |
| launch station | the tube's first 40 m from (6.820, 23.380), 15 m wide | 600 m² | 43.0 to 52.0 | 52.5 to 54.2; cover 43.5 | 95.5 to 97.2 |
| trapdoor shafts | shaft at (6.820, 23.380), 6 m across | 28 m² | 52.0 to 95.6 | shaft, 43.6 deep | 95.6 |
| Hut 1, New Downtown | shaft at (7.1496, 24.0537), 4 m across | 13 m² | 17.0 to 119.6 | shaft, 102.6 deep | 119.6 |
| Hut 2, Iron Cradle (replaces the Reserve hut) | shaft at (7.8747, 25.5358), 4 m across | 13 m² | -13.0 to 31.5 | shaft, 44.5 deep | 31.5 |
| Hut 3, East Spur foot (replaces Bernie's motel hut) | shaft at (8.3449, 26.4970), 4 m across | 13 m² | 1.2 to 204.7 | shaft, 203.5 deep | 204.7 |
| Hut 4, the pass | shaft at (9.3249, 28.5001), 4 m across | 13 m² | 187.8 to 431.9 | shaft, 244.1 deep | 431.9 |
| Hut 5, the scrub before the Bunker | shaft at (10.1598, 30.2068), 4 m across | 13 m² | 346.8 to 518.7 | shaft, 172.0 deep | 518.7 |

| Entrance | Grid point | Square | Area | Era and state |
| --- | --- | --- | --- | --- |
| Trapdoors in the calibration booths at the pavilion | (6.820, 23.380) | G24 | MA-03 New Downtown | Era 2 (FG-70); the Era 1 plaza has none |
| Hut 1, New Downtown | (7.1496, 24.0537) | H25 | MA-03 New Downtown | Era 1: a squat "Bates Fibre" utility hut; Era 2: a maintenance station |
| Hut 2, Iron Cradle (replaces the Reserve hut) | (7.8747, 25.5358) | H26 | MA-15 The Iron Cradle | Era 1: a squat "Bates Fibre" utility hut; Era 2: a maintenance station |
| Hut 3, East Spur foot (replaces Bernie's motel hut) | (8.3449, 26.4970) | I27 | MA-19 The mountains, the mountain district and the mountain road | Era 1: a squat "Bates Fibre" utility hut; Era 2: a maintenance station |
| Hut 4, the pass | (9.3249, 28.5001) | J29 | MA-19 The mountains, the mountain district and the mountain road | Era 1: a squat "Bates Fibre" utility hut; Era 2: a maintenance station |
| Hut 5, the scrub before the Bunker | (10.1598, 30.2068) | K31 | MA-20 Sector 51 Outskirts | Era 1: a squat "Bates Fibre" utility hut; Era 2: a maintenance station |

**Connections:** UL-15: Arrives in the Velvet Bunker at (10.450, 30.800).

**Fix lines and conditions carried (map idea ledger):**

- "Move the hut off the back lot of Bernie's motel (FG-35), a canon story site, unless the story thread agrees." Held: no hut stands at Bernie's motel. The nearest hut is 8.08 km from it (W, (0.60, 29.05)), because the dead-straight line never passes near it (OQ-145).
- "Bernie's motel is a story place (FG-35, SF-10), so clear its hut with the story thread or move it." Held, as the line above: the hut is not at the motel, so there is nothing to clear with the story thread.

**Notes.** Dead straight in plan, 8.26 km, bearing 26 degrees east of north, from the pavilion (MP-014's plaza) to the Velvet Bunker. It never turns toward Stein Island, whose centre lies 15.4 km south-south-west of its start, and it ends 22.58 km from the island's nearest shore.

#### UL-15 The Velvet Bunker

- **Kind:** Underground stadium complex. **Status:** GDD place; site and depth proposal.
- **Source:** MG-053 (rows 47, 123); FG-70; MI-060.
- **Era:** Rows 47 and 123: Era 2. Nothing of it shows on the Era 1 map.
- **Under:** MA-20 Sector 51 Outskirts (100%).

| Part | Footprint (km) | Size | Band (m MSL) | Floor below ground (m); cover | Ground (m MSL) |
| --- | --- | --- | --- | --- | --- |
| bunker | rectangle x 10.200 to 10.800, y 30.750 to 31.150 | 0.240 km² | 385.0 to 440.0 | 116.8 to 173.3; cover 61.8 | 501.8 to 558.3 |
| ranch water-tower lift | shaft at (10.780, 30.800), 6 m across | 28 m² | 422.0 to 502.4 | shaft, 80.4 deep | 502.4 |

| Entrance | Grid point | Square | Area | Era and state |
| --- | --- | --- | --- | --- |
| Ranch water-tower lift (MI-060) | (10.780, 30.800) | K31 | MA-20 Sector 51 Outskirts | Era 2 |
| The tube's arrival station | (10.450, 30.800) | K31 | MA-20 Sector 51 Outskirts | Era 2 |

**Connections:** UL-14: The tube arrives at the bunker's south side.

**Notes.** 600 by 400 m, 385 to 440 m MSL, so 62 m or more under the plateau; the skyboxes are 80 m below the ranch lift's head. It is 0.85 km from the L8 hangar, with no way between them.

#### UL-16 The Crater Graboids' ground

- **Kind:** Natural burrowing ground. **Status:** GDD place; band proposal; MG-156's site waits on Gate 70 (OQ-25).
- **Source:** MG-054 (rows 48, 105); MG-156 (row 121); FG-70; FG-114; GEO-78; MI-029; MI-051.
- **Era:** Rows 48 and 105: Era 2, rumour (PG-03.L8); Bunker Zero Crater row 121, Era 2. The craters stand in Era 1 (row 43).
- **Under:** MA-20 Sector 51 Outskirts (100%).

| Part | Footprint (km) | Size | Band (m MSL) | Floor below ground (m); cover | Ground (m MSL) |
| --- | --- | --- | --- | --- | --- |
| burrow ground | rectangle x 9.350 to 10.550, y 29.050 to 29.850 | 0.960 km² | 478.4 to 540.1 | 30.0; cover 0.0 | 508.4 to 540.1 |
| Bunker Zero Crater fuel silos (MG-156) | circle centred (9.550, 29.300), radius 25 m | 1,963 m² | 514.4 to 535.3 | 20.0; cover 0.0 | 534.4 to 535.3 |

| Entrance | Grid point | Square | Area | Era and state |
| --- | --- | --- | --- | --- |
| The crater field's open ground | (9.950, 29.450) | J30 | MA-20 Sector 51 Outskirts | Era 2 rumour |

**Notes.** Burrows from the surface to 30 m down, 1.20 by 0.80 km (96 ha, class L as MG-054 asks) inside GEO-78's crater field (x 9.3 to 10.6, y 29.0 to 29.9), 50 m in from its edges. Natural ground, so it is not built area; every other layer keeps 5 m clear of it.

#### UL-17 The Central Reserve vaults

- **Kind:** Vault levels. **Status:** Canon place (FG-42); box and levels proposal.
- **Source:** MG-017 (row 13); FG-42; MS-064; MG-159.
- **Era:** Row 13: Era 1. Project TOMORROW's vault-door part (MG-159, row 122) is Era 2.
- **Under:** MA-03 New Downtown (100%).

| Part | Footprint (km) | Size | Band (m MSL) | Floor below ground (m); cover | Ground (m MSL) |
| --- | --- | --- | --- | --- | --- |
| vault levels | rectangle x 6.250 to 6.580, y 23.000 to 23.300 | 99,000 m² | 31.0 to 60.0 | 37.7 to 55.5; cover 8.7 | 68.7 to 86.5 |

| Entrance | Grid point | Square | Area | Era and state |
| --- | --- | --- | --- | --- |
| The Reserve's lifts and ramp (no public entrance) | (6.440, 23.150) | G24 | MA-03 New Downtown | Era 1 |

**Notes.** Four levels from 31 to 60 m MSL, 330 by 300 m (9.9 ha, class M as MG-017 asks), 8.7 m or more under the street (the lowest ground over them is 68.7 m).

#### UL-18 The Diamond District vaults

- **Kind:** Vault levels. **Status:** GDD gang; vault site proposal.
- **Source:** MG-100 (row 81).
- **Era:** Row 81: Era 1.
- **Under:** MA-28 The Diamond District (100%).

| Part | Footprint (km) | Size | Band (m MSL) | Floor below ground (m); cover | Ground (m MSL) |
| --- | --- | --- | --- | --- | --- |
| vaults | rectangle x 3.170 to 3.270, y 24.700 to 24.760 | 6,000 m² | 53.0 to 61.5 | 14.0; cover 6.0 | 67.0 to 67.5 |

| Entrance | Grid point | Square | Area | Era and state |
| --- | --- | --- | --- | --- |
| Through the exchange building above | (3.220, 24.730) | D25 | MA-28 The Diamond District | Era 1 |

#### UL-19 The precursor and catalyst vaults

- **Kind:** Vaults. **Status:** GDD place; site proposal.
- **Source:** MG-173 (row 129); FG-123.
- **Era:** Row 129: Era 1 ("World. No item uses them").
- **Under:** MA-21 The industrial corridor (Bates) (100%).

| Part | Footprint (km) | Size | Band (m MSL) | Floor below ground (m); cover | Ground (m MSL) |
| --- | --- | --- | --- | --- | --- |
| vaults | rectangle x 0.300 to 0.400, y 24.900 to 24.960 | 6,000 m² | 8.8 to 17.4 | 12.0; cover 4.0 | 20.8 to 21.4 |

| Entrance | Grid point | Square | Area | Era and state |
| --- | --- | --- | --- | --- |
| Bonded loading ramp | (0.350, 24.930) | A25 | MA-21 The industrial corridor (Bates) | Era 1 |

**Notes.** No Bates Juice is made, stored or shown here (FG-123).

#### UL-20 The river tunnel (finished six years, never opened)

- **Kind:** Road tunnel, hairpin under the river. **Status:** Canon place (FG-30); alignment and depth proposal.
- **Source:** FG-30; MS-104; MP-031; GEO-33, GEO-37.
- **Era:** Era 1: the finished, unopened tunnel stands closed, lit and signed (FG-30); M-C1R-04 drives through it (MS-104).
- **Under:** MA-29 The river district (88%); MA-31 The river (water) (12%).

| Part | Footprint (km) | Size | Band (m MSL) | Floor below ground (m); cover | Ground (m MSL) |
| --- | --- | --- | --- | --- | --- |
| covered tunnel | (5.7980, 26.1306) to (5.8350, 26.3900) to (6.0200, 26.3900) to (6.0430, 26.1260); 13 m wide | 712 m | -16.0 to 9.9 | 9.9 to 29.7; cover 0.0; under the river where it crosses | 9.3 to 13.7 |
| west open ramp | (5.7780, 25.9900) to (5.7980, 26.1306); 13 m wide | 142 m | -0.3 to 18.2 | 1.7 to 9.9; cover 0.0 | 9.7 to 10.0 |
| east open ramp | (6.0430, 26.1260) to (6.0566, 25.9686); 13 m wide | 158 m | -0.1 to 19.4 | 1.4 to 10.0; cover 0.0 | 9.9 to 10.8 |

| Entrance | Grid point | Square | Area | Era and state |
| --- | --- | --- | --- | --- |
| West portal (MP-031 is 57 m away) | (5.7980, 26.1306) | F27 | MA-29 The river district | Era 1: finished, gated and never opened (FG-30) |
| East portal | (6.043, 26.126) | G27 | MA-29 The river district | Era 1: finished, gated and never opened (FG-30) |

**Notes.** A hairpin under the river district: the road runs north along the west bank, turns east under the river at y 26.390 with its road at -14.5 m MSL, and turns south along the east bank. Grades 6%; the covered box is 13 m wide and 10 m tall; both corners take 60 m curves in Gate 15.

#### UL-21 The salt mine

- **Kind:** Salt mine: two levels, two shafts. **Status:** Adopted idea; footprints from Gate 7, levels proposal.
- **Source:** MI-084; MI-065; MI-066; MI-159; MI-199; MP-030.
- **Era:** Both eras (MI-084): Era 1 world (mothballed); Era 2 the invitational and dark race. Row 60 for the depth.
- **Under:** MA-21 The industrial corridor (Bates) (51%); MA-12 The Docks (49%).

| Part | Footprint (km) | Size | Band (m MSL) | Floor below ground (m); cover | Ground (m MSL) |
| --- | --- | --- | --- | --- | --- |
| 340 m level under the corridor | Gate 7's MA-21 land inside the box x 0.05 to 0.95, y 22.0 to 25.768 (Gate 7 section 3.1 vertices) | 3.000 km² | -320.0 to -313.0 | 340.0 to 385.3; cover 333.0 | 20.0 to 65.3 |
| 340 m level under the bluff | Gate 7's MA-12 land inside its salt box x 0 to 2.6, y 21.019 to 22.45 (Gate 7 section 3.3) | 3.000 km² | -320.0 to -313.0 | 354.5 to 494.0; cover 347.5 | 34.5 to 174.0 |
| 1911 level at 210 m | rectangle x 0.300 to 0.700, y 24.300 to 24.700 | 0.160 km² | -190.0 to -183.0 | 210.0; cover 203.0 | 20.0 |
| Salt Hall | rectangle x 0.4700 to 0.5300, y 24.5375 to 24.5625 | 1,500 m² | -190.0 to -178.0 | 210.0; cover 198.0 | 20.0 |
| main shaft under the headframe | shaft at (0.500, 24.500), 6 m across | 28 m² | -325.0 to 20.0 | shaft, 345.0 deep | 20.0 |
| ventilation and escape shaft | shaft at (0.500, 22.800), 5 m across | 20 m² | -320.0 to 20.0 | shaft, 340.0 deep | 20.0 |

| Entrance | Grid point | Square | Area | Era and state |
| --- | --- | --- | --- | --- |
| Headframe and cage (MP-030) | (0.500, 24.500) | A25 | MA-21 The industrial corridor (Bates) | Era 1: mothballed mine; Era 2: invitational and dark race |
| Ventilation shaft house | (0.500, 22.800) | A23 | MA-21 The industrial corridor (Bates) | Era 1 |

**Notes.** Room-and-pillar 340 m level (15 m rooms, 15 m pillars, 7 m high) under all of Gate 7's two footprints; the 1911 level at 210 m holds the Salt Hall (60 by 25 by 12 m). Levels are counted below the shaft collar at 20.0 m MSL.

#### UL-22 The seabed (MA-26) and the harbour floor

- **Kind:** Seabed bands. **Status:** Gate 6 bands; no change.
- **Source:** MG-071 (row 60); FG-95; FG-74; FG-109; MS-011; MG-160 (row 122); MI-082; GEO-07, GEO-09, GEO-10, GEO-23 to GEO-29; FG-03; MG-139.
- **Era:** Row 60: Era 1 and 2 (the seabed is world; what lives there is Era 2). The harbour mud and pier stand in Era 1 (FG-74).

**Notes.** The floor under MA-24 and MA-30 in Gate 6's five bands: shallows 0 to 30 m, shelf 30 to 120, break and slope 120 to 600, twilight 600 to 1,500, the Trench 1,500 and deeper. The bay's trough is 18 to 30 m, the throat hole 38 to 42 m. Reached by diving suits and mini-subs (FG-95). The wrecks and shoals of the harbour bottom that the pilot knows by heart (FG-109, MS-011) are Gate 6's GEO-10, and Gate 61 places the rest; the bar (GEO-07) moves each winter. MG-139's capo, "dredged off the harbour floor" with his Harbor Cement IVs, lies on the harbour floor in MA-30 or MA-26; Gate 61 places the spot.

#### UL-23 Atlantis and Barnacle Davey's galleon (reserved seabed site)

- **Kind:** Seabed site (Era 2). **Status:** Proposal for Gate 61.
- **Source:** MG-074, MG-075 (rows 63, 109); FG-75; MI-003; OQ-33.
- **Era:** Rows 63 and 109: Era 2. Nothing shows in Era 1.
- **Under:** MA-24 Offshore waters: the shelf, the bar, wrecks and shoals, the outer anchorage, the drowned canyon, the Trench, the Maelstrom, the ship's station (100%).

| Part | Footprint (km) | Size | Band (m MSL) | Floor below ground (m); cover | Ground (m MSL) |
| --- | --- | --- | --- | --- | --- |
| Atlantis (reserved site) | circle centred (8.350, 5.000), radius 200 m | 0.126 km² | 542 to 602 m below datum | under water | water |
| the galleon | circle centred (8.600, 5.000), radius 40 m | 5,025 m² | 590 to 602 m below datum | under water | water |

| Entrance | Grid point | Square | Area | Era and state |
| --- | --- | --- | --- | --- |
| No way in (OQ-33); MI-003's tradesmen's entrance is Gate 61's | (8.350, 5.000) | I6 | MA-24 Offshore waters: the shelf, the bar, wrecks and shoals, the outer anchorage, the drowned canyon, the Trench, the Maelstrom, the ship's station | Era 2 |

**Notes.** A reserved site on the slope east of the canyon at about 602 m, side by side ("right next door", 250 m apart), inside the city's waters and 0.3 km or more from the shipping lane.

#### UL-24 The Trench and the Maelstrom

- **Kind:** Seabed feature. **Status:** Gate 6 sites; no change.
- **Source:** MG-040 (row 36); MG-256; MS-010; GEO-29, GEO-31; FG-24; MG-159.
- **Era:** Row 36: Era 2 (the monsters; rumour, PG-03.L5); the Trench and the Maelstrom stand in Era 1 (FG-87).
- **Under:** MA-24 Offshore waters: the shelf, the bar, wrecks and shoals, the outer anchorage, the drowned canyon, the Trench, the Maelstrom, the ship's station (100%).

| Part | Footprint (km) | Size | Band (m MSL) | Floor below ground (m); cover | Ground (m MSL) |
| --- | --- | --- | --- | --- | --- |
| Maelstrom | circle centred (11.200, 3.800), radius 500 m | 0.785 km² | 1,371 m below datum | under water | water |

No entrance: reached by diving suit or submarine from the surface above it (FG-95; Gate 4 VT-31).

**Notes.** The lip at y 3.6 (1,500 m) falls to 3,350 m at the south edge (GEO-29). The Maelstrom is about 1 km across over 1,390 m (GEO-31; Gate 6's depth field reads 1,371 m at the centre point). MG-159's "Deep-Trench Ballast Treads" are a salvage point for Project TOMORROW on the Trench's floor (its ballast in MA-24); Gate 61 places it.

#### UL-25 The Prism Lights: the buried street of the nine blocks

- **Kind:** Vault-light street (raised blocks). **Status:** Adopted idea; blocks proposal.
- **Source:** MI-147.
- **Era:** Both eras (MI-147): world; Era 2 finds count to collections.
- **Under:** MA-01 Old Downtown (100%).

| Part | Footprint (km) | Size | Band (m MSL) | Floor below ground (m); cover | Ground (m MSL) |
| --- | --- | --- | --- | --- | --- |
| nine blocks | rectangle x 4.150 to 4.490, y 23.200 to 23.540 | 0.116 km² | 51.2 to 60.0 | 4.0; cover 0.0 | 55.2 to 60.0 |

| Entrance | Grid point | Square | Area | Era and state |
| --- | --- | --- | --- | --- |
| Brownstone coal chute (MI-098) | (4.200, 23.250) | E24 | MA-01 Old Downtown | Era 1 world |
| Hotel cellar | (4.450, 23.500) | E24 | MA-01 Old Downtown | Era 1 world |
| Cracked prism grid | (4.320, 23.370) | E24 | MA-01 Old Downtown | Era 1 world |

**Connections:** UL-10: Storm drain branch at (4.150, 23.370).

**Fix lines and conditions carried (map idea ledger):**

- MI-147's landing line: "clear of FG-116's route and the old line (FG-51)"; its canon check: "the buried street is not under C-Note's block". Held: the street is 460 m from FG-116's route and 110 m from the old line, its station and the reserved volume, and it lies wholly in MA-01, so not under C-Note's block in the Hood (FG-58).

**Notes.** The buried street lies 3.5 m under today's pavement (MI-147); the layer is drawn from 4 m down to the pavement, whose prism grids are its roof. Nearest other layers: UL-11's main canal 56 m north (50 m below it), UL-03 110 m east, and UL-10's branch, which joins it.

#### UL-26 The Hum: the steam pumping engine

- **Kind:** Engine chamber. **Status:** Adopted idea; site proposal.
- **Source:** MI-195.
- **Era:** Both eras (MI-195): world.
- **Under:** MA-01 Old Downtown (100%).

| Part | Footprint (km) | Size | Band (m MSL) | Floor below ground (m); cover | Ground (m MSL) |
| --- | --- | --- | --- | --- | --- |
| engine house | rectangle x 4.5700 to 4.6000, y 22.6925 to 22.7075 | 450 m² | 8.0 to 18.0 | 45.2 to 45.6; cover 35.2 | 53.2 to 53.6 |

| Entrance | Grid point | Square | Area | Era and state |
| --- | --- | --- | --- | --- |
| Steam vents on the street above (the surface tell) | (4.585, 22.700) | E23 | MA-01 Old Downtown | Era 1 world; row 7 vents |

**Connections:** UL-11: Pumps draw from the outfall canal.

**Fix lines and conditions carried (map idea ledger):**

- MI-195: "give it a surface tell, such as Old Downtown's steam vents (row 7), and keep it clear of MI-147's street and FG-116." Held: the tell is a line of steam vents in the street over the engine house (the entrance), as row 7's vents. The engine house is 499 m from MI-147's street and 1.29 km from FG-116's route.

**Notes.** Chamber 30 by 15 m, 8 to 18 m MSL (35 to 46 m below the street), beside the drain canals it pumps. 499 m from MI-147's street, 1.29 km from FG-116's route and 562 m from UL-03.

#### UL-27 The Lost River

- **Kind:** Brick culvert (buried creek). **Status:** Adopted idea; route and profile proposal.
- **Source:** MI-190; Gate 6 (spring and outfall).
- **Era:** Both eras (MI-190): world.
- **Under:** MA-01 Old Downtown (57%); MA-15 The Iron Cradle (20%); MA-12 The Docks (17%); MA-17 The Overgrown Reserve (4%); MA-13 Russia, the Bratva's end of the docks (2%).

| Part | Footprint (km) | Size | Band (m MSL) | Floor below ground (m); cover | Ground (m MSL) |
| --- | --- | --- | --- | --- | --- |
| culvert | (2.600, 26.600) to (2.150, 26.300) to (2.150, 22.780) to (3.700, 22.780) to (3.930, 22.450) to (3.930, 21.600) to (3.800, 21.100) to (3.750, 20.960); 3 m wide | 7,528 m | -0.5 to 79.1 | 4.9 to 64.1; cover 2.4 | 4.4 to 82.1 |

| Entrance | Grid point | Square | Area | Era and state |
| --- | --- | --- | --- | --- |
| Spring grate in a Reserve ravine | (2.600, 26.600) | C27 | MA-17 The Overgrown Reserve | Era 1 world |
| Outfall at Russia's end | (3.750, 20.960) | D21 | MA-13 Russia, the Bratva's end of the docks | Era 1 world |

**Fix lines and conditions carried (map idea ledger):**

- "Gate 8 threads it past the flood tubes, MI-054's cistern and FG-116's exit, clear of FG-51." Held: the culvert is 1.76 km from the flood tubes (UL-07, UL-08), 1.00 km from MI-054's cistern, 1.28 km from the catacombs (UL-09) and 1.02 km from the old line, its station and the reserve (FG-51); FG-116's exit is the catacombs and UL-08.
- "Keep it clear of FG-67's catacombs and flood tubes and FG-116's story exit, as well as FG-51." Held, by the same figures.
- "Under the old quarter it must also miss MI-147's buried street, FG-67's catacombs and FG-116's exit." Held: it is also 614 m from MI-147's buried street (UL-25).

**Notes.** Brick culvert 3 m wide and 2.5 m high. Its invert falls from the spring to sea level, with 4.9 m or more of ground over its crown between its ends (3 m at the spring grate). Its last 1,540 m, under the docks' low ground, is a level tidal reach: the invert stays at -0.5 m MSL and the crown 2 m above mean sea level, with 2.4 m or more of ground over it, so there is headroom to paddle out to the outfall (MI-190: "paddle or swim it"). Appendix A gives the profile.

#### UL-28 The Mechanics' Institute's flooded sub-basement

- **Kind:** Sub-basement (flooded). **Status:** Adopted idea; site proposal (civic blocks, Gates 21 and 22).
- **Source:** MI-132.
- **Era:** Both eras (MI-132): world; Era 2 schematics.
- **Under:** MA-01 Old Downtown (100%).

| Part | Footprint (km) | Size | Band (m MSL) | Floor below ground (m); cover | Ground (m MSL) |
| --- | --- | --- | --- | --- | --- |
| sub-basement | rectangle x 3.585 to 3.655, y 23.305 to 23.335 | 2,100 m² | 46.2 to 51.5 | 9.0; cover 4.0 | 55.2 to 55.5 |

| Entrance | Grid point | Square | Area | Era and state |
| --- | --- | --- | --- | --- |
| Stair from the Institute's basement | (3.620, 23.320) | D24 | MA-01 Old Downtown | Era 1 world |

**Fix lines and conditions carried (map idea ledger):**

- "Keep the flooded sub-basement clear of FG-51's old line and FG-116." Held: the sub-basement is 945 m from the old line, its station and the reserve, and 800 m from FG-116's route.

**Notes.** 70 by 30 m under the hall, 4 to 9 m below the street, flooded to the stair foot.

#### UL-29 Live subway Line 1 (reserved corridor for Gate 16)

- **Kind:** Subway tunnels and stations (reservation). **Status:** Reservation for Gate 16; proposal.
- **Source:** Roadmap Gate 16; MI-061; MI-189; FG-70 (the tube must clear "the subway lines").
- **Era:** No 19.4 row for the live subway; stations Era 1 world (Gate 16 rules).
- **Under:** MA-03 New Downtown (57%); MA-01 Old Downtown (38%); MA-02 The Hood ("Rich Ghetto") (4%); MA-04 Hype Row (1%).

| Part | Footprint (km) | Size | Band (m MSL) | Floor below ground (m); cover | Ground (m MSL) |
| --- | --- | --- | --- | --- | --- |
| Old Downtown tunnel | (3.950, 24.750) to (4.110, 24.750) to (5.150, 24.850) to (5.385, 24.850); 9 m wide | 1,440 m | 55.0 to 65.5 | 4.4 to 14.2; cover 0.0 | 62.4 to 71.2 |
| Old Downtown station | rectangle x 3.950 to 4.110, y 24.738 to 24.762 | 3,840 m² | 55.0 to 63.5 | 12.5 to 13.2; cover 4.0 | 67.5 to 68.2 |
| MI-061 mezzanine | rectangle x 4.010 to 4.050, y 24.741 to 24.759 | 720 m² | 63.5 to 67.0 | 4.2 to 4.4; cover 0.7 | 67.7 to 67.9 |
| New Downtown tunnel | (6.065, 24.850) to (6.720, 23.460) to (7.100, 23.455); 9 m wide | 1,917 m | 60.0 to 80.5 | 7.7 to 48.3; cover 0.2 | 67.7 to 110.9 |
| Plaza station | rectangle x 6.720 to 6.880, y 23.448 to 23.472 | 3,840 m² | 73.0 to 81.5 | 21.7 to 26.9; cover 13.2 | 94.7 to 99.9 |
| domed hall (MI-189) | circle centred (6.800, 23.460), radius 25 m | 1,963 m² | 81.5 to 93.5 | 15.1 to 16.5; cover 3.1 | 96.6 to 98.0 |

| Entrance | Grid point | Square | Area | Era and state |
| --- | --- | --- | --- | --- |
| Old Downtown station stairs | (4.030, 24.750) | E25 | MA-01 Old Downtown | Era 1 world |
| Plaza station, domed hall | (6.800, 23.460) | G24 | MA-03 New Downtown | Era 1 world |

**Connections:** UL-30: The Alibi Below is a closed station on the Old Downtown tunnel.

**Fix lines and conditions carried (map idea ledger):**

- MI-189: "keep the domed hall clear of FG-51's old line." Held: the domed hall is 1.53 km from the old line, its station and the reserve.

**Notes.** Gate 16 draws the lines. This gate reserves Line 1's corridor so that the tube, the flood tubes and the old line can be checked against "the subway lines" (the roadmap's Gate 8 entry): cut-and-cover under Old Downtown (rails 56 to 59 m MSL, 4 to 14 m below the street) to a portal in the gorge's west wall at (5.385, 24.850), a Gate 15 bridge over the gorge to the east wall at (6.065, 24.850), and a deep tunnel to the plaza (rails 74 m MSL, 22 to 27 m below the plaza).

#### UL-30 The Alibi Below (closed station on Line 1)

- **Kind:** Closed station. **Status:** Proposal (OQ-36 is the GDD thread's).
- **Source:** MG-251; MG-243; OQ-36.
- **Era:** As MG-243: the building is Era 1 world (a closed station), the guild Era 2.
- **Under:** MA-01 Old Downtown (100%).

| Part | Footprint (km) | Size | Band (m MSL) | Floor below ground (m); cover | Ground (m MSL) |
| --- | --- | --- | --- | --- | --- |
| closed station | rectangle x 4.380 to 4.580, y 24.765 to 24.815 | 10,000 m² | 55.0 to 64.0 | 13.6 to 15.9; cover 4.6 | 68.6 to 70.9 |

| Entrance | Grid point | Square | Area | Era and state |
| --- | --- | --- | --- | --- |
| Sewer door from the storm drains | (4.440, 24.770) | E25 | MA-01 Old Downtown | Era 2: the guild's way in "through the sewers" |

**Connections:** UL-29: A closed station on the Line 1 tunnel. UL-10: Reached through the sewers.

**Notes.** 200 by 50 m (1.0 ha, class M as MG-251 asks): a closed station on Line 1 with its platforms, concourse and side halls, 0.26 km from FG-116's tube and 0.43 km from the catacombs.

#### UL-31 The sinkhole void and the federal listening post

- **Kind:** Collapse zone and wiretap room. **Status:** Adopted idea; depths proposal.
- **Source:** MI-023; MI-124.
- **Era:** Era 1: grounded subsidence only ("Road Settling"); Era 2: the avenue collapses (MI-023). The listening post is grounded and hidden in Era 1.
- **Under:** MA-16 The Powderkeg Quarter (100%).

| Part | Footprint (km) | Size | Band (m MSL) | Floor below ground (m); cover | Ground (m MSL) |
| --- | --- | --- | --- | --- | --- |
| sinkhole (Era 2 collapse) | circle centred (2.855, 25.040), radius 30 m | 2,826 m² | 18.7 to 42.7 | 18.0; cover 0.0 | 36.7 to 42.7 |
| listening post | rectangle x 2.849 to 2.861, y 25.036 to 25.044 | 96 m² | 17.0 to 21.1 | 22.0; cover 19.0 | 39.0 to 40.1 |

| Entrance | Grid point | Square | Area | Era and state |
| --- | --- | --- | --- | --- |
| Federal access by a service shaft (not public) | (2.855, 25.040) | C26 | MA-16 The Powderkeg Quarter | Era 1 hidden world |

**Connections:** UL-13: Its walls show all twelve tunnels; the post is wired to each.

**Notes.** Kessel Lock (MP-007) stands 10 m outside the rim and is spared.

#### UL-32 Corridor storm drains, the compound's drain and the bluff outfall

- **Kind:** Storm drains and outfall tunnel. **Status:** GDD place; routes proposal.
- **Source:** FG-71; MG-182 (row 136); MF-220.
- **Era:** Era 1 world; row 136 (the Depot Rip) not used by the story.
- **Under:** MA-21 The industrial corridor (Bates) (85%); MA-12 The Docks (15%).

| Part | Footprint (km) | Size | Band (m MSL) | Floor below ground (m); cover | Ground (m MSL) |
| --- | --- | --- | --- | --- | --- |
| corridor trunk | (0.450, 25.600) to (0.450, 22.620); 2 m wide | 2,980 m | 9.0 to 16.0 | 7.5 to 18.6; cover 5.5 | 20.0 to 32.6 |
| compound branch | (0.450, 23.300) to (0.550, 23.300); 1.5 m wide | 100 m | 11.0 to 13.0 | 8.5 to 9.0; cover 7.0 | 20.0 |
| outfall tunnel under the bluff | (0.450, 22.620) to (0.008, 22.048); 2.5 m wide | 723 m | 4.0 to 11.5 | 14.5 to 104.0; cover 12.0 | 23.5 to 109.5 |

| Entrance | Grid point | Square | Area | Era and state |
| --- | --- | --- | --- | --- |
| Outfall in the sea-cliff face, 4 m above mean sea level | (0.008, 22.048) | A23 | MA-12 The Docks | Era 1 world |
| Grated sump inside the compound (FG-71) | (0.550, 23.300) | A24 | MA-21 The industrial corridor (Bates) | Row 136, not used; the compound may stand as world |

**Notes.** The corridor trunk's invert is 7.5 to 18.6 m below the ground. The outfall tunnel runs up to 104 m under the bluff top and leaves the sea cliff 4 m above mean sea level. Every part is 190 m or more above the mine's 1911 level and 300 m or more above its 340 m level (MF-220).

#### UL-33 Cellars and drains under the head of the docks

- **Kind:** Cellar layer and drains. **Status:** Gate 7 footprint; contents proposal.
- **Source:** Gate 5 (MA-12); Gate 7 section 3.3; MF-220.
- **Era:** Era 1 world.
- **Under:** MA-12 The Docks (100%).

| Part | Footprint (km) | Size | Band (m MSL) | Floor below ground (m); cover | Ground (m MSL) |
| --- | --- | --- | --- | --- | --- |
| cellar and drain zone | Gate 7's MA-12 land inside its cellars box x 2.75 to 3.30, y 18.835 to 19.95 (section 3.3), less a 40 m circle round MP-026 (3.08, 19.45) | 0.495 km² | -5.0 to 74.9 | 8.0; cover 0.0 | 3.0 to 74.9 |

| Entrance | Grid point | Square | Area | Era and state |
| --- | --- | --- | --- | --- |
| Cellar doors along the quay (none at the L5 cold store) | (3.000, 19.300) | D20 | MA-12 The Docks | Era 1 world |

**Notes.** 0 to 8 m below the quay, 1.1 km from the mine's footprint in plan, so it lies over no part of the mine. Nothing within 40 m of the L5 cold store (MP-026) belongs to it.

#### UL-34 Little Italy's cellar layer and Prohibition passages

- **Kind:** Cellar layer and passages. **Status:** Adopted ideas; contents proposal.
- **Source:** MI-078; MI-075; MI-098; Gate 5 (MA-14).
- **Era:** Era 1 world.
- **Under:** MA-14 Little Italy (100%).

| Part | Footprint (km) | Size | Band (m MSL) | Floor below ground (m); cover | Ground (m MSL) |
| --- | --- | --- | --- | --- | --- |
| cellar zone | all of Gate 7's MA-14 land (section 3.1) | 0.549 km² | 0.4 to 82.5 | 6.0; cover 0.0 | 6.4 to 82.5 |

| Entrance | Grid point | Square | Area | Era and state |
| --- | --- | --- | --- | --- |
| Cellar doors (MI-078's worked example) | (3.000, 18.000) | D19 | MA-14 Little Italy | Era 1 world |

**Notes.** Not joined to the L5 cold store, Russia's end or MI-006's alley.

#### UL-35 Sub-Pen 09

- **Kind:** Covered submarine pen cut into the headland. **Status:** GDD place; pen plan proposal.
- **Source:** MG-038 (row 33); FG-56; GEO-03.
- **Era:** Row 33: Era 1 and 2 (the drydock is world; its core is Project TOMORROW's, Era 2).
- **Under:** MA-12 The Docks (73%); MA-24 Offshore waters: the shelf, the bar, wrecks and shoals, the outer anchorage, the drowned canyon, the Trench, the Maelstrom, the ship's station (27%).

| Part | Footprint (km) | Size | Band (m MSL) | Floor below ground (m); cover | Ground (m MSL) |
| --- | --- | --- | --- | --- | --- |
| pen | rectangle x 3.835 to 3.865, y 17.000 to 17.150 | 4,500 m² | -12.0 to 14.0 | 17.8 to 19.9; cover 0.0; partly under water | 5.8 to 7.9 |

| Entrance | Grid point | Square | Area | Era and state |
| --- | --- | --- | --- | --- |
| Sea door on the headland's sea face | (3.850, 17.000) | D18 | MA-24 Offshore waters: the shelf, the bar, wrecks and shoals, the outer anchorage, the drowned canyon, the Trench, the Maelstrom, the ship's station | Era 1 world (the drydock) |

**Notes.** 150 by 30 m basin 12 m deep under a concrete roof, opening onto the 26 to 28 m apron (GEO-03).

#### UL-36 The Eclipse's submarine pen (working assumption, OQ-63)

- **Kind:** Covered pen off a canal. **Status:** Working assumption; OQ-63 is the story and GDD threads'.
- **Source:** MS-033; MG-095 (row 75); OQ-63; Gate 4 rule 17.8.
- **Era:** Row 75: Era 1 (the Cártel del Eclipse and its submarines).
- **Under:** MA-10 Latin Town and the Marina (100%).

| Part | Footprint (km) | Size | Band (m MSL) | Floor below ground (m); cover | Ground (m MSL) |
| --- | --- | --- | --- | --- | --- |
| pen | (6.890, 19.360) to (6.940, 19.388); 14 m wide | 57 m | -6.0 to 8.0 | 16.8 to 16.9; cover 2.8 | 10.8 to 10.9 |

| Entrance | Grid point | Square | Area | Era and state |
| --- | --- | --- | --- | --- |
| From the canal (the narco-sub route, rule 17.8) | (6.890, 19.360) | G20 | MA-10 Latin Town and the Marina | Era 1 |

**Notes.** A boathouse pen under a canal-front villa at the end of the north-east canal: 6 m of water for a 3 m draught, 0.67 km from the L4 shed. Not Sub-Pen 09.

#### UL-37 Nereid Station's moon pool

- **Kind:** Moon pool shaft. **Status:** Adopted idea; Gate 6 site.
- **Source:** MI-108; GEO-09; MG-238.
- **Era:** Both eras (MI-108).
- **Under:** MA-12 The Docks (100%).

| Part | Footprint (km) | Size | Band (m MSL) | Floor below ground (m); cover | Ground (m MSL) |
| --- | --- | --- | --- | --- | --- |
| moon pool | shaft at (3.470, 18.200), 8 m across | 50 m² | -25.0 to 3.6 | shaft, 28.6 deep | 3.6 |

| Entrance | Grid point | Square | Area | Era and state |
| --- | --- | --- | --- | --- |
| Station floor | (3.470, 18.200) | D19 | MA-12 The Docks | Both eras (MI-108) |

**Fix lines and conditions carried (map idea ledger):**

- MI-108: "make it Fathom & Co.'s sub yard (C.10), sited once OQ-01 is answered." Carried as a condition: this gate fixes only the moon pool's shaft at Gate 6's site (GEO-09). Whether the station is Fathom & Co.'s sub yard (MG-238), and where Russia lies, are Gates 17, 44 and 61's, with OQ-01.

**Notes.** Gate 6 put Nereid Station on the bay floor's old river trough, 25 m under its moon pool (GEO-09); this gate gives the moon pool its shaft from the station floor to -25 m.

#### UL-38 The tunnel under the Supermax wall

- **Kind:** Old drain tunnel. **Status:** Story place; route proposal.
- **Source:** MS-006; FG-122; GEO-20; FG-80; MG-007.
- **Era:** Era 1 (story place).
- **Under:** MA-22 Supermax Island and the Annex (100%).

| Part | Footprint (km) | Size | Band (m MSL) | Floor below ground (m); cover | Ground (m MSL) |
| --- | --- | --- | --- | --- | --- |
| tunnel | (7.950, 13.250) to (7.620, 13.420); 1.2 m wide | 371 m | 3.0 to 13.8 | see notes (island rock, GEO-20) | island, not in the field |

| Entrance | Grid point | Square | Area | Era and state |
| --- | --- | --- | --- | --- |
| Mouth on the rocks below the ferry dock | (7.620, 13.420) | H14 | MA-22 Supermax Island and the Annex | Era 1 (story) |

**Notes.** The island is not in Gate 6's land field, so depths are from GEO-20: rock 10 to 35 m, the rocks below the ferry dock 6 to 12 m. The tunnel falls 9 m in 0.37 km from inside the wall (invert 12 m MSL) to a mouth at 3 m MSL in the rocks below the ferry dock. The rocks below the ferry dock and the sea gate in the wall are FG-80's (MG-007's island prison); the car that goes "off the ramp and through the sea gate in the wall" (FG-80) goes over the water, not through this tunnel.

#### UL-39 Rookwood's guano cave

- **Kind:** Natural cave. **Status:** GDD place; site proposal.
- **Source:** MG-141 (row 146); MG-029.
- **Era:** Row 146: Era 2 (not on the Era 1 map; Gate 9 rules what stands).
- **Under:** MA-06 The Billionaire Cliffs (100%).

| Part | Footprint (km) | Size | Band (m MSL) | Floor below ground (m); cover | Ground (m MSL) |
| --- | --- | --- | --- | --- | --- |
| cave | rectangle x 9.200 to 9.400, y 23.250 to 23.350 | 20,000 m² | 195.9 to 230.0 | 40.0; cover 10.0 | 235.9 to 240.0 |

| Entrance | Grid point | Square | Area | Era and state |
| --- | --- | --- | --- | --- |
| Sinkhole in the estate's grounds | (9.300, 23.300) | J24 | MA-06 The Billionaire Cliffs | Era 2 (row 146) |

#### UL-40 The Continuity Doomsday Bunker

- **Kind:** Bunker. **Status:** GDD place; site proposal.
- **Source:** MG-027 (row 23); FG-40.
- **Era:** Row 23: Era 1.
- **Under:** MA-06 The Billionaire Cliffs (100%).

| Part | Footprint (km) | Size | Band (m MSL) | Floor below ground (m); cover | Ground (m MSL) |
| --- | --- | --- | --- | --- | --- |
| bunker | rectangle x 10.975 to 11.225, y 22.440 to 22.660 | 55,000 m² | 195.0 to 225.0 | 45.0; cover 15.0 | 240.0 |
| blast-door ramp head | shaft at (11.100, 22.700), 8 m across | 50 m² | 200.0 to 240.0 | shaft, 40.0 deep | 240.0 |

| Entrance | Grid point | Square | Area | Era and state |
| --- | --- | --- | --- | --- |
| Blast-door ramp | (11.100, 22.700) | L23 | MA-06 The Billionaire Cliffs | Era 1 |

**Notes.** 5.5 ha, 15 to 45 m under the plateau, 0.28 km south of the strip (GEO-50) and 1.3 km from the L3 lab.

#### UL-41 The sea pens

- **Kind:** Sea caves at water level. **Status:** Adopted idea; caves proposal.
- **Source:** MI-007; GEO-14; MG-125; FG-114.
- **Era:** Row 100 (the fighting pits): Era 2, parked. In Era 1 only the three caves show, gated and private, a smugglers' cove rumour (MI-007); the cage dock, lift, arena and ballroom are Era 2.
- **Under:** MA-06 The Billionaire Cliffs (100%).

| Part | Footprint (km) | Size | Band (m MSL) | Floor below ground (m); cover | Ground (m MSL) |
| --- | --- | --- | --- | --- | --- |
| pen cave 1 | (11.5565, 21.2502) to (11.5046, 21.2802); 15 m wide | 60 m | -4.0 to 6.0 | 50.9 to 90.9; cover 40.9 | 46.9 to 86.9 |
| pen cave 2 | (11.5349, 21.2165) to (11.4829, 21.2465); 15 m wide | 60 m | -4.0 to 6.0 | 34.5 to 90.9; cover 24.5 | 30.5 to 86.9 |
| pen cave 3 | (11.5133, 21.1829) to (11.4613, 21.2129); 15 m wide | 60 m | -4.0 to 6.0 | 49.8 to 90.9; cover 39.8 | 45.8 to 86.9 |
| link gallery | (11.5176, 21.2727) to (11.4743, 21.2054); 6 m wide | 80 m | -2.0 to 4.0 | 70.9 to 72.5; cover 64.9 | 68.9 to 70.5 |
| cage dock freight lift | circle centred (11.4803, 21.2480), radius 3 m | 28 m² | -4.0 to 20.0 | 92.1 to 97.0; cover 68.1 | 88.1 to 93.0 |
| rock-cut arena | polygon (11.4861, 21.2620), (11.4601, 21.2770), (11.4451, 21.2510), (11.4711, 21.2360) | 901 m² | 20.0 to 32.0 | 72.0 to 109.8; cover 60.0 | 92.0 to 129.8 |
| ballroom over the arena (glass floor) | polygon (11.4861, 21.2620), (11.4601, 21.2770), (11.4451, 21.2510), (11.4711, 21.2360) | 901 m² | 32.0 to 40.0 | 60.0 to 97.8; cover 52.0 | 92.0 to 129.8 |
| staff stair | shaft at (11.4509, 21.2650), 4 m across | 13 m² | 32.0 to 131.3 | shaft, 99.3 deep | 131.3 |

| Entrance | Grid point | Square | Area | Era and state |
| --- | --- | --- | --- | --- |
| Boat channel to the cage dock: three linked cave mouths at water level | (11.5349, 21.2165) | L22 | MA-24 Offshore waters: the shelf, the bar, wrecks and shoals, the outer anchorage, the drowned canyon, the Trench, the Maelstrom, the ship's station | Era 1: the caves only, gated and private (a smugglers' cove rumour); Era 2: the pens |
| Staff stair down from a compound (the heist route) | (11.4509, 21.2650) | L22 | MA-06 The Billionaire Cliffs | Era 2 (row 100, parked) |

**Fix lines and conditions carried (map idea ledger):**

- MI-007: "check the caves against Little Okinawa's place at the Cliffs' sea foot." Held: the caves are on the Cliffs' sea face, 9.13 km from Little Okinawa (MA-07) at the nearest.
- MI-007: "keep the cave mouths and the staff stair on Cliffs ground, not Little Okinawa's (A-07) at the headland's foot." Held: both entrances (the cave mouths and the staff stair) lie within 1 m of Cliffs ground (MA-06), checked by script.

**Notes.** Three linked sea caves cut into the Cliffs' sea face (GEO-14) at 0.55 of its 1.24 km from the north-east end: each 60 m deep, 15 m wide, -4 to +6 m MSL, 40 m apart and joined by a link gallery 45 m in. A freight lift at the middle cave's head rises from the cage dock to a rock-cut arena 30 by 30 m (+20 to +32 m MSL) with the ballroom over it (+32 to +40), 52 m or more under the cliff top; a staff stair climbs from the ballroom to a compound. The nearest battery part is 222 m away. These are the GDD's "Billionaire Cliffs fighting pits" (MG-125; FG-114), which MI-007 puts under the Cliffs, not on them.

#### UL-42 The coastal batteries' magazines and hoists

- **Kind:** Magazines tunnelled into the cliffs. **Status:** Adopted idea; positions proposal.
- **Source:** MI-133; GEO-14, GEO-15, GEO-03; OQ-141.
- **Era:** Both eras (MI-133): Era 1 concrete ruins; Era 2 schematics.
- **Under:** MA-06 The Billionaire Cliffs (51%); MA-12 The Docks (49%).

| Part | Footprint (km) | Size | Band (m MSL) | Floor below ground (m); cover | Ground (m MSL) |
| --- | --- | --- | --- | --- | --- |
| Cliffs battery 1 magazine | (11.8855, 21.6502) to (11.8598, 21.6808); 6 m wide | 40 m | 45.1 to 90.9 | 12.0; cover 8.0 | 57.1 to 98.9 |
| Cliffs battery 1 ammunition hoist | shaft at (11.8984, 21.6349), 4 m across | 13 m² | 2.0 to 44.3 | shaft, 42.3 deep | 44.3 |
| Cliffs battery 2 magazine | (11.6722, 21.4545) to (11.6416, 21.4802); 6 m wide | 40 m | 38.9 to 90.7 | 12.0; cover 8.0 | 50.9 to 98.7 |
| Cliffs battery 2 ammunition hoist | shaft at (11.6875, 21.4416), 4 m across | 13 m² | 2.0 to 36.2 | shaft, 34.2 deep | 36.2 |
| Cliffs battery 3 magazine | (11.3198, 20.8702) to (11.2851, 20.8902); 6 m wide | 40 m | 33.0 to 45.1 | 12.0; cover 8.0 | 45.0 to 53.1 |
| Cliffs battery 3 ammunition hoist | shaft at (11.3371, 20.8602), 4 m across | 13 m² | 2.0 to 40.1 | shaft, 38.1 deep | 40.1 |
| Bluff battery 1 magazine | (0.9112, 21.2510) to (0.9369, 21.2817); 6 m wide | 40 m | 50.5 to 72.9 | 12.0; cover 8.0 | 62.5 to 80.9 |
| Bluff battery 2 magazine | (0.4509, 21.8321) to (0.4815, 21.8578); 6 m wide | 40 m | 39.8 to 66.3 | 12.0; cover 8.0 | 51.8 to 74.3 |
| West headland battery magazine | (3.975, 17.250) to (3.975, 17.290); 6 m wide | 40 m | 3.3 to 6.7 | 4.0; cover 1.0 | 7.3 to 7.7 |

| Entrance | Grid point | Square | Area | Era and state |
| --- | --- | --- | --- | --- |
| Cliffs battery 1 gun pits | (11.8855, 21.6502) | L22 | MA-06 The Billionaire Cliffs | Era 1: concrete ruins |
| Cliffs battery 1 hoist foot in a cove | (11.9048, 21.6272) | L22 | MA-06 The Billionaire Cliffs, MA-24 Offshore waters: the shelf, the bar, wrecks and shoals, the outer anchorage, the drowned canyon, the Trench, the Maelstrom, the ship's station | Era 1 world |
| Cliffs battery 2 gun pits | (11.6722, 21.4545) | L22 | MA-06 The Billionaire Cliffs | Era 1: concrete ruins |
| Cliffs battery 2 hoist foot in a cove | (11.6952, 21.4352) | L22 | MA-06 The Billionaire Cliffs, MA-24 Offshore waters: the shelf, the bar, wrecks and shoals, the outer anchorage, the drowned canyon, the Trench, the Maelstrom, the ship's station | Era 1 world |
| Cliffs battery 3 gun pits | (11.3198, 20.8702) | L21 | MA-06 The Billionaire Cliffs | Era 1: concrete ruins |
| Cliffs battery 3 hoist foot in a cove | (11.3458, 20.8552) | L21 | MA-24 Offshore waters: the shelf, the bar, wrecks and shoals, the outer anchorage, the drowned canyon, the Trench, the Maelstrom, the ship's station | Era 1 world |
| Bluff battery 1 gun pits | (0.9112, 21.2510) | A22 | MA-12 The Docks | Era 1: concrete ruins |
| Bluff battery 2 gun pits | (0.4509, 21.8321) | A22 | MA-12 The Docks | Era 1: concrete ruins |
| West headland battery | (3.975, 17.250) | D18 | MA-12 The Docks | Era 1: concrete ruins |

**Notes.** Three batteries on the Cliffs' sea face, at 0.10, 0.33 and 0.88 of its length (MI-007's pens are at 0.55), each with a magazine 40 m into the rock, 8 to 12 m under the gun pits, and a hoist from a cove. Two stand on the bluff's sea face in MA-12 under OQ-141's working assumption (Little Okinawa's 0.77 km holds the cove, the shrines and the dojo cave), open to the wind with no hoist. One stands on the west headland (Gate 6's GEO-03), the coast between them.

#### UL-43 The Tide Dojo's sea cave

- **Kind:** Sea cave. **Status:** Adopted idea; Gate 6 site.
- **Source:** MI-151; GEO-15.
- **Era:** Both eras (MI-151).
- **Under:** MA-07 Little Okinawa (99%); MA-24 Offshore waters: the shelf, the bar, wrecks and shoals, the outer anchorage, the drowned canyon, the Trench, the Maelstrom, the ship's station (1%).

| Part | Footprint (km) | Size | Band (m MSL) | Floor below ground (m); cover | Ground (m MSL) |
| --- | --- | --- | --- | --- | --- |
| cave | (1.550, 20.020) to (1.607, 20.077); 12 m wide | 81 m | -2.0 to 10.0 | 56.7 to 78.3; cover 44.7 | 54.7 to 76.3 |

| Entrance | Grid point | Square | Area | Era and state |
| --- | --- | --- | --- | --- |
| Cave mouth | (1.550, 20.020) | B21 | MA-07 Little Okinawa, MA-24 Offshore waters: the shelf, the bar, wrecks and shoals, the outer anchorage, the drowned canyon, the Trench, the Maelstrom, the ship's station | Both eras (MI-151) |

**Notes.** The cave is 80 m deep and 12 m high (MI-151), its floor at -2 m MSL, so it is dry only at spring low water (MI-041's tide clock). Its mouth is Gate 6's cave mouth (GEO-15), 1.36 km from the nearest battery.

#### UL-44 The forty sealed fallout shelters

- **Kind:** Shelters (basements). **Status:** Adopted idea; sites proposal.
- **Source:** MI-126.
- **Era:** Both eras (MI-126): Era 1 world.
- **Under:** MA-15 The Iron Cradle (18%); MA-12 The Docks (16%); MA-03 New Downtown (14%); MA-01 Old Downtown (12%); MA-08 Paradise Strip (4%); MA-29 The river district (4%); MA-11 El Barrio (4%); MA-28 The Diamond District (4%); MA-07 Little Okinawa (4%); MA-06 The Billionaire Cliffs (3%); MA-27 The garment district (3%); MA-05 Chinatown (3%); MA-16 The Powderkeg Quarter (3%); MA-14 Little Italy (2%); MA-02 The Hood ("Rich Ghetto") (2%); MA-13 Russia, the Bratva's end of the docks (2%); MA-10 Latin Town and the Marina (1%); MA-09 The Coastal Air Force Base (1%).

Forty parts, each a circle of 50 to 400 m² under one building; appendix B gives every centre, size, band and area.

**Fix lines and conditions carried (map idea ledger):**

- "Fix the 40 shelters on the map, seed only contents (MI-121); match GDD p23's Atom-Ville '58." Held: the forty shelters are fixed here (appendix B); the seed fills only their contents (MI-121).
- "GDD p24's Atom-Ville '58 is a parked Citizen Strike arena (row 123): move the depot elsewhere." Not this gate's: the depot is a surface building for Gates 58 and 77. No shelter stands in MA-20.
- "GDD p23's Atom-Ville '58 is two pastel test houses across a school bus, not a 12-house 1955 town." Not this gate's, as the line above (Gates 58 and 77).

**Notes.** Forty sealed shelters of 50 to 400 m², 2.5 to 6 m under a building, each behind one of the 300 yellow signs. The sites are fixed here (MI-126's Fix); the seed fills only their contents. The nearest shelter to a seal site is 206 m from it, and the nearest to the old line, its station or the reserved volume is 302 m from them. None meets another layer, except where a shelter is one of the cellars of UL-33's or UL-34's cellar zones. Sites and sizes are in appendix B.

#### UL-45 The Lost Lode

- **Kind:** Prospector's adit. **Status:** Adopted idea; Gate 6 site.
- **Source:** MI-174; GEO-71.
- **Era:** Both eras (MI-174): the ore Era 1, a staked claim Era 2.
- **Under:** MA-19 The mountains, the mountain district and the mountain road (100%).

| Part | Footprint (km) | Size | Band (m MSL) | Floor below ground (m); cover | Ground (m MSL) |
| --- | --- | --- | --- | --- | --- |
| adit | (4.600, 32.700) to (4.600, 32.900); 2 m wide | 200 m | 1276.7 to 1280.9 | -0.0 to 163.7; cover 0.0 | 1276.7 to 1442.4 |

| Entrance | Grid point | Square | Area | Era and state |
| --- | --- | --- | --- | --- |
| Mine mouth on the side creek | (4.600, 32.700) | E33 | MA-19 The mountains, the mountain district and the mountain road | Era 1 world; claims Era 2 |

**Fix lines and conditions carried (map idea ledger):**

- MI-174: "gold shows below the lode and stops above it, so climb till it stops"; and "the digger income is Era 2's (C.3, C.6)". Carried as a condition for Gates 19 and 56: the adit runs into the lode, so the creek below the mouth carries gold and the creek above it none (GEO-71); a worked claim is Era 2 (the era line).

**Notes.** The mouth is at the ground, 1,276.7 m on Gate 6's field (GEO-71 gives about 1,300 m), and the adit rises 2 m in 200 m into the hill, ending 164 m under the slope.

#### UL-46 The drowned town

- **Kind:** Underwater town. **Status:** Adopted idea; Gate 6 site.
- **Source:** MI-169; GEO-70.
- **Era:** Both eras (MI-169).
- **Under:** MA-19 The mountains, the mountain district and the mountain road (100%).

| Part | Footprint (km) | Size | Band (m MSL) | Floor below ground (m); cover | Ground (m MSL) |
| --- | --- | --- | --- | --- | --- |
| town | rectangle x 6.300 to 6.800, y 31.980 to 32.220 | 0.120 km² | 3 to 28 m below the surface (1,000 m) | under water | water |

| Entrance | Grid point | Square | Area | Era and state |
| --- | --- | --- | --- | --- |
| From the reservoir | (6.550, 32.100) | G33 | MA-19 The mountains, the mountain district and the mountain road | Both eras |

**Fix lines and conditions carried (map idea ledger):**

- MI-169: "the flood stays in its valley, never reaching the gorge, Chinatown's floor or FG-47's godown." Held: the town lies in the reservoir (GEO-70), 6.99 km from the gorge; Gate 6 sends any flood east into MA-20.

**Notes.** Streets 20 to 28 m under the 1,000 m surface near the dam; the steeple's top at 997 m breaks the surface in drought years.

#### UL-47 The Broken Arrow's casing under the tarn

- **Kind:** Underwater find. **Status:** Adopted idea; Rachel's MD-13.
- **Source:** MI-171; GEO-69; MD-13.
- **Era:** Both eras (MI-171); the casing as a trophy Era 2; MD-13.
- **Under:** MA-19 The mountains, the mountain district and the mountain road (100%).

| Part | Footprint (km) | Size | Band (m MSL) | Floor below ground (m); cover | Ground (m MSL) |
| --- | --- | --- | --- | --- | --- |
| casing | circle centred (2.850, 32.880), radius 5 m | 79 m² | 23 to 25 m below the surface (1,850 m) | under water | water |

| Entrance | Grid point | Square | Area | Era and state |
| --- | --- | --- | --- | --- |
| From the tarn | (2.850, 32.880) | C33 | MA-19 The mountains, the mountain district and the mountain road | Both eras |

**Fix lines and conditions carried (map idea ledger):**

- MI-171: "the casing as a base trophy is Era 2 (C.14), and Rachel rules on the bomb itself." Held: the casing appears (MD-13, decided under MD-12; Rachel may veto); as a base trophy it is Era 2 (the era line).

#### UL-48 The insurance lake's cars

- **Kind:** Underwater benches. **Status:** Adopted idea; Gate 6 site.
- **Source:** MI-143; GEO-68.
- **Era:** Both eras (MI-143).
- **Under:** MA-19 The mountains, the mountain district and the mountain road (100%).

| Part | Footprint (km) | Size | Band (m MSL) | Floor below ground (m); cover | Ground (m MSL) |
| --- | --- | --- | --- | --- | --- |
| benches and floor | rectangle x 1.200 to 1.600, y 31.880 to 32.130 | 0.100 km² | 12 to 70 m below the surface (1,080 m) | under water | water |

| Entrance | Grid point | Square | Area | Era and state |
| --- | --- | --- | --- | --- |
| From the quarry lake | (1.400, 32.000) | B33 | MA-19 The mountains, the mountain district and the mountain road | Both eras |

**Notes.** Cars on benches 12, 30 and 55 m down (1,068, 1,050 and 1,025 m) and on the floor at 1,010 m.

#### UL-49 The follies' underground pieces (tunnel to nowhere, shell grotto, tycoon's tomb)

- **Kind:** Follies (not placed here). **Status:** Adopted idea; sites left to the area gates.
- **Source:** MI-185; GEO-55 (the lake islet, Gate 6).
- **Era:** Both eras (MI-185).

**Notes.** Gate 6 left all but the lake islet to later gates. Rule for them: Zone 0 or 1 (no deeper than 15 m), 50 m or more from any layer here, none at a seal; the tomb holds the tycoon's carriage, so it needs a chamber of about 30 by 8 m.

#### UL-50 The getaway cars (walled up, buried or sunk)

- **Kind:** Finds (not placed here). **Status:** Adopted idea; sites left to the area gates.
- **Source:** MI-175.
- **Era:** Both eras (MI-175).

**Notes.** Rule: walled-up cars in Zone 0 cellars or garages, buried cars no deeper than 3 m, sunk cars in lakes or the sea but not MI-143's quarry lake; each 30 m or more from any layer here.

#### UL-51 Disco Coral's flooded studio basement

- **Kind:** Flooded basement (not placed here). **Status:** Adopted idea; site left to Gate 40.
- **Source:** MI-152.
- **Era:** Both eras (MI-152).

**Fix lines and conditions carried (map idea ledger):**

- MI-152: "call it Disco Coral's own studio, clear of OQ-05's label." Held: the layer is Disco Coral's own dead studio, not the story's label, whose offices are MP-015 in New Downtown (OQ-05).

**Notes.** Rule for Gate 40: a Zone 0 basement under Disco Coral's own canal-side studio in MA-10, flooded to 4 m, 30 m or more from the Eclipse's pen (UL-36) and from every other layer here.

#### UL-52 The wreck field and the sunken strongroom

- **Kind:** Wrecks. **Status:** Adopted idea; Gate 6 site.
- **Source:** MI-058; MI-082; GEO-26; MF-118.
- **Era:** Era 1: grounded wrecks only (MI-082 Fix); Era 2 contents.
- **Under:** MA-24 Offshore waters: the shelf, the bar, wrecks and shoals, the outer anchorage, the drowned canyon, the Trench, the Maelstrom, the ship's station (100%).

| Part | Footprint (km) | Size | Band (m MSL) | Floor below ground (m); cover | Ground (m MSL) |
| --- | --- | --- | --- | --- | --- |
| wreck field (GEO-26) | rectangle x 9.050 to 9.150, y 9.500 to 11.500 | 0.200 km² | 62 to 85 m below datum | under water | water |
| liner's strongroom (sunken vault access) | circle centred (9.100, 10.400), radius 15 m | 707 m² | 68 to 74 m below datum | under water | water |

No entrance: reached by diving suit or submarine from the surface above it (FG-95; Gate 4 VT-31).

**Fix lines and conditions carried (map idea ledger):**

- MI-082: "in Era 1, MI-058's field holds only grounded wrecks with no sign of Kraken breakage (row 36 rumour)." Held: in Era 1 the field holds grounded wrecks only, with no sign of Kraken breakage (the era line).
- MI-058: "Gate 61 must site the lane crossing apart from MI-024's Maelstrom and FG-24's station"; and "keep the lip site clear of the Good Standing". Held by Gate 6 (GEO-26): the lane crosses the lip 2.0 km from the Maelstrom and 6.7 km from the station. The field itself is 5.6 km from the Maelstrom and 10.3 km from the Good Standing's wreck site, edge to edge.

**Notes.** The field is GEO-26's strip, x 9.05 to 9.15, y 9.50 to 11.50, at 62 to 85 m. The strongroom in one liner is the GDD's "sunken vault access" (MF-118).

#### UL-53 Other seabed finds

- **Kind:** Seabed finds. **Status:** Adopted ideas; Gate 6 sites.
- **Source:** MI-083, MI-158, MI-159, MI-130, MI-199; MI-139, MI-154, MI-157, MI-121 (sites for Gate 61).
- **Era:** Both eras unless the idea says Era 2.
- **Under:** MA-24 Offshore waters: the shelf, the bar, wrecks and shoals, the outer anchorage, the drowned canyon, the Trench, the Maelstrom, the ship's station (80%); MA-30 The bay and harbour (water) (20%).

| Part | Footprint (km) | Size | Band (m MSL) | Floor below ground (m); cover | Ground (m MSL) |
| --- | --- | --- | --- | --- | --- |
| MI-083 canyon head | circle centred (4.420, 16.520), radius 20 m | 1,256 m² | 57 to 61 m below datum | under water | water |
| MI-158 Bell Barge (throat hole) | circle centred (4.800, 17.250), radius 20 m | 1,256 m² | 36 to 40 m below datum | under water | water |
| MI-159 the 1891 wreck at the bar's edge | circle centred (5.550, 16.400), radius 20 m | 1,256 m² | 8 to 12 m below datum | under water | water |
| MI-130 drowned show home | circle centred (10.200, 14.650), radius 20 m | 1,256 m² | 38 to 42 m below datum | under water | water |
| MI-199 deepest register | circle centred (7.500, 3.680), radius 20 m | 1,256 m² | 1,795 to 1,799 m below datum | under water | water |

No entrance: reached by diving suit or submarine from the surface above it (FG-95; Gate 4 VT-31).

**Fix lines and conditions carried (map idea ledger):**

- MI-130: "keep clear of MI-058's 40 to 90 m wreck field." Held: the show home is 3.3 km from the wreck field.
- MI-199: "the Trench register needs an Era 2 sub (C.7) and must stay clear of the Good Standing's wreck"; and "the deepest register sits in city waters, clear of FG-24's Trench". Held by Gate 6 (GEO-32): the register lies in the canyon inside the city's waters, not in the Trench, 5.1 km from the edge of the Good Standing's wreck site (5.24 km from the ship's station, centre to centre), and reaching it needs an Era 2 sub.

**Notes.** Depths from Gate 6's field at each point. MI-139's container (64 m), MI-154's whaler (about 40 m), MI-157's lens panel and MI-121's hiding vessels (two per km² of shelf) are Gate 61's to place on the shelf.

#### UL-54 Where the Good Standing sank

- **Kind:** Wreck site. **Status:** Gate 6 site.
- **Source:** MS-008; MS-010; GEO-30; MI-024 Fix (via Gate 6 GEO-31); FG-24; MS-009.
- **Era:** Only after the ship sinks in the story (MS-008), so the wreck is never on the Era 1 map.
- **Under:** MA-24 Offshore waters: the shelf, the bar, wrecks and shoals, the outer anchorage, the drowned canyon, the Trench, the Maelstrom, the ship's station (100%).

| Part | Footprint (km) | Size | Band (m MSL) | Floor below ground (m); cover | Ground (m MSL) |
| --- | --- | --- | --- | --- | --- |
| wreck of the Good Standing | circle centred (3.000, 1.000), radius 150 m | 70,657 m² | 3,203 to 3,233 m below datum | under water | water |

No entrance: reached by diving suit or submarine from the surface above it (FG-95; Gate 4 VT-31).

**Fix lines and conditions carried (map idea ledger):**

- MI-024: "keep the Maelstrom away from where the Good Standing sank." Held by Gate 6 (GEO-30, GEO-31): the wreck site, a circle of 150 m round the ship's station (3.00, 1.00), is 8.0 km from the edge of the Maelstrom, a circle of 500 m round (11.20, 3.80); centre to centre they are 8.66 km apart.

**Notes.** At the ship's station (GEO-30), over 3,225 m of water, outside the city's waters. Gate 6's GEO-31 and GEO-32 already keep the Maelstrom and the deepest register away from it (MI-024's and MI-199's Fix lines): the station is 8.66 km from the Maelstrom's centre and 5.24 km from the register, centre to centre. The vault deck (MS-009) goes down with the ship (M-C3-13.S3), so it lies in this wreck.

#### UL-55 Landfill cell 9 (fill, not a void)

- **Kind:** Landfill cell. **Status:** Adopted idea; site proposal.
- **Source:** MI-138.
- **Era:** Both eras (MI-138).
- **Under:** MA-21 The industrial corridor (Bates) (100%).

| Part | Footprint (km) | Size | Band (m MSL) | Floor below ground (m); cover | Ground (m MSL) |
| --- | --- | --- | --- | --- | --- |
| cell 9 | rectangle x 0.150 to 0.350, y 25.450 to 25.750 | 60,000 m² | 4.9 to 35.4 | 25.0; cover 0.0 | 29.9 to 35.4 |

| Entrance | Grid point | Square | Area | Era and state |
| --- | --- | --- | --- | --- |
| Tipping face | (0.250, 25.600) | A26 | MA-21 The industrial corridor (Bates) | Era 1 |

**Notes.** Listed so that the mine check covers it: 25 m of fill, 318 m above the 340 m level.

#### UL-56 The genetics lab under the fake boulder

- **Kind:** Laboratory (two levels) with a hatch shaft. **Status:** GDD place; site from adopted MI-019; size and depth proposal.
- **Source:** MG-046 (row 42); MI-019; GEO-53 (the castle, Gate 6; Gate 7 section 8.3).
- **Era:** Row 42: Era 2, rumour (PG-03.L8). Nothing shows in Era 1.
- **Under:** MA-17 The Overgrown Reserve (100%).

| Part | Footprint (km) | Size | Band (m MSL) | Floor below ground (m); cover | Ground (m MSL) |
| --- | --- | --- | --- | --- | --- |
| lab | rectangle x 2.885 to 2.915, y 28.425 to 28.445 | 600 m² | 70.0 to 78.0 | 14.4 to 18.3; cover 6.4 | 84.4 to 88.3 |
| hatch shaft | shaft at (2.900, 28.433), 2 m across | 3 m² | 70.0 to 86.0 | shaft, 16.0 deep | 86.0 |

| Entrance | Grid point | Square | Area | Era and state |
| --- | --- | --- | --- | --- |
| Hatch under the fake boulder (MI-019) | (2.900, 28.433) | C29 | MA-17 The Overgrown Reserve | Era 2 only (row 42, a rumour, PG-03.L8); nothing in Era 1 |

**Notes.** A lab of two levels, 30 by 20 m (600 m², class S as MG-046 asks), from 70 to 78 m MSL, so 6.4 m or more under the woods; its lower floor is 14.4 to 18.3 m below the ground over it. The hatch under the fake boulder at (2.900, 28.433) drops 16 m down a shaft 2 m across into the lab. The boulder is 300 m from the LARPers' castle ((2.80, 28.15), GEO-53), as MI-019 puts it ("The hatch's boulder sits 300 metres away"), in MA-17, 325 m from the Trailer Park (MA-18). Nothing of it shows in Era 1: the boulder, the hatch and the lab are row 42's, an Era 2 rumour behind PG-03.L8, and in Era 2 the raptor comes out of the hatch (MI-019). The nearest other layer is UL-27, 1.85 km away.

#### UL-57 The Iron Cradle's oldest foundry pit

- **Kind:** Casting pit in a foundry floor. **Status:** GDD place; site, size and depth proposal (Gate 49 sites the foundry).
- **Source:** FG-96; MG-157 (row 122).
- **Era:** Row 122: Era 2 (the Tomorrow-Man Mk. 0). The pit stands in Era 1 (FG-96, the map's reading).
- **Under:** MA-15 The Iron Cradle (100%).

| Part | Footprint (km) | Size | Band (m MSL) | Floor below ground (m); cover | Ground (m MSL) |
| --- | --- | --- | --- | --- | --- |
| foundry pit | rectangle x 6.785 to 6.815, y 25.235 to 25.265 | 900 m² | 10.1 to 26.6 | 16.0; cover 0.0 | 26.1 to 26.6 |

| Entrance | Grid point | Square | Area | Era and state |
| --- | --- | --- | --- | --- |
| The foundry floor, open over the pit (the oldest foundry, Gate 49) | (6.800, 25.250) | G26 | MA-15 The Iron Cradle | Era 1 world; the mech in it is Era 2 (row 122) |

**Notes.** A casting pit 30 by 30 m and 16 m deep in the oldest foundry's floor, open to the foundry hall above: "A foundry pit deep enough for a 42-ft mech" (MG-157), so the 12.8 m Tomorrow-Man Mk. 0 stands in it with 3 m to spare. It is sited in Gate 7's MA-15 footprint, centred at (6.800, 25.250), ground 26.1 to 26.6 m; the nearest other layer is UL-44, 0.46 km away. Gate 49 sites the foundry over it and may move the pit with it, running `checks8.py` again. The weld bay where the mech is re-engineered is a surface building (Gate 49).

#### UL-58 MS-069's garage, P1 to P3

- **Kind:** Three-level garage under a tower. **Status:** Story place (MS-069); site, size and depth proposal for Gate 28.
- **Source:** MS-069.
- **Era:** No row: a story place (MS-069; M-C1D-19, M-C1D-21), Era 1 world.
- **Under:** MA-03 New Downtown (100%).

| Part | Footprint (km) | Size | Band (m MSL) | Floor below ground (m); cover | Ground (m MSL) |
| --- | --- | --- | --- | --- | --- |
| garage P1 to P3 | rectangle x 7.120 to 7.180, y 22.975 to 23.025 | 3,000 m² | 81.6 to 95.7 | 11.0; cover 0.0 | 92.6 to 95.7 |

| Entrance | Grid point | Square | Area | Era and state |
| --- | --- | --- | --- | --- |
| Garage ramp from the street | (7.180, 23.000) | H24 | MA-03 New Downtown | Era 1 world (a story place, MS-069) |

**Notes.** Three garage levels under MS-069's glass tower in New Downtown, P1 to P3, 60 by 50 m (0.30 ha), from the street down to 11 m below it: P3, the third level down, has its floor 11 m below the street. Gate 3 gives "a stairwell running six floors to P3, where a founder's car is parked"; this gate places only the garage and leaves the tower's floors to Gate 28. It is sited as a proposal at x 7.120 to 7.180, y 22.975 to 23.025, inside Gate 7's MA-03 footprint, ground 92.6 to 95.7 m; the nearest other layer is UL-44, 148 m away. Gate 28 sites the tower and may move the garage with it, running `checks8.py` again.

## 4. Depth stack and collision check

### 4.1 The rule

Two parts of different layers collide if they come within 5 m of each other in plan and, anywhere in the region where their 5 m buffers overlap, the vertical gap between their bands is under 5 m of solid ground. The check (`checks8.py`) samples each such region on a grid no coarser than 4 m. It covers the 172 parts of the 46 layers in solid ground. The sea and lake layers lie in open water and have nothing to collide with. A pair that meets by design is a declared join: the old line, its station and the reserved volume (UL-01 to UL-03), Sunken Station Zero and its cars (UL-04, UL-05), the catacombs and the flood tube (UL-09, UL-08), the drains and the places they serve (UL-10 with UL-25 and UL-30), the subway and the closed station (UL-29, UL-30), the smuggling tunnels and the sinkhole (UL-13, UL-31), the tube and the Velvet Bunker (UL-14, UL-15), and the cellar zones and the shelters that are among their cellars (UL-33 and UL-34 with UL-44).

### 4.2 Result

49 pairs of parts of different layers come within 5 m of each other in plan. 28 are declared joins. The other 21 are clear by 6.1 m or more vertically, so **no two layers collide**. The table gives each pair's plan distance, its least vertical gap (negative where the bands overlap, which only joins do), the point where the least gap was found and the two bands there.

| Part A | Part B | Plan (m) | Least vertical gap (m) | At | Bands A; B (m MSL) | Result |
| --- | --- | --- | --- | --- | --- | --- |
| UL-06 trunk 1 west | UL-11 outfall canal | 0.0 | 34.1 | (4.5418, 22.9240) | 39.1 to 42.1; -1.0 to 5.0 | clear |
| UL-07 tube A (under the vault floors) | UL-17 vault levels | 0.0 | 6.1 | (6.5810, 23.0795) | 21.9 to 24.9; 31.0 to 60.0 | clear |
| UL-07 tube A (under the vault floors) | UL-44 shelter S09 | 0.0 | 51.9 | (6.1590, 23.4293) | 17.6 to 20.6; 72.5 to 76.0 | clear |
| UL-08 flood tube | UL-29 Old Downtown tunnel | 0.0 | 9.7 | (4.8826, 24.8155) | 44.1 to 47.1; 56.9 to 64.4 | clear |
| UL-10 trunk east | UL-11 north branch | 0.0 | 50.9 | (4.1927, 23.7947) | 55.5 to 57.0; -0.4 to 4.6 | clear |
| UL-10 trunk south | UL-11 main canal | 0.0 | 47.6 | (3.8747, 23.6318) | 53.0 to 54.5; -0.6 to 5.4 | clear |
| UL-14 tube | UL-16 burrow ground | 0.0 | 179.4 | (9.9904, 29.8510) | 311.8 to 313.8; 493.2 to 523.2 | clear |
| UL-14 tube | UL-29 New Downtown tunnel | 0.0 | 29.0 | (6.8479, 23.4494) | 42.0 to 44.0; 73.0 to 80.5 | clear |
| UL-14 tube | UL-29 Plaza station | 0.0 | 28.8 | (6.8454, 23.4444) | 42.2 to 44.2; 73.0 to 81.5 | clear |
| UL-19 vaults | UL-21 340 m level under the corridor | 0.0 | 321.8 | (0.2989, 24.8979) | 8.8 to 16.8; -320.0 to -313.0 | clear |
| UL-21 340 m level under the corridor | UL-32 corridor trunk | 0.0 | 322.0 | (0.4445, 22.6190) | -320.0 to -313.0; 9.0 to 11.0 | clear |
| UL-21 340 m level under the corridor | UL-32 compound branch | 0.0 | 324.0 | (0.4489, 23.2947) | -320.0 to -313.0; 11.0 to 12.5 | clear |
| UL-21 340 m level under the corridor | UL-32 outfall tunnel under the bluff | 0.0 | 320.3 | (0.2944, 22.4277) | -320.0 to -313.0; 7.3 to 9.8 | clear |
| UL-21 340 m level under the bluff | UL-32 outfall tunnel under the bluff | 0.0 | 317.0 | (0.0060, 22.0462) | -320.0 to -313.0; 4.0 to 6.5 | clear |
| UL-21 1911 level at 210 m | UL-32 corridor trunk | 0.0 | 194.8 | (0.4445, 24.2990) | -190.0 to -183.0; 11.8 to 13.8 | clear |
| UL-21 340 m level under the bluff | UL-42 Bluff battery 1 magazine | 0.0 | 363.3 | (0.9123, 21.2459) | -320.0 to -313.0; 50.3 to 54.3 | clear |
| UL-21 340 m level under the bluff | UL-42 Bluff battery 2 magazine | 0.0 | 352.6 | (0.4495, 21.8265) | -320.0 to -313.0; 39.6 to 43.6 | clear |
| UL-21 340 m level under the bluff | UL-44 shelter S15 | 0.0 | 395.8 | (2.0888, 22.2905) | -320.0 to -313.0; 82.8 to 86.3 | clear |
| UL-21 340 m level under the bluff | UL-44 shelter S17 | 0.0 | 435.7 | (1.4058, 21.9555) | -320.0 to -313.0; 122.7 to 126.2 | clear |
| UL-21 340 m level under the bluff | UL-44 shelter S18 | 0.0 | 473.6 | (1.9598, 21.5114) | -320.0 to -313.0; 160.6 to 164.1 | clear |
| UL-21 340 m level under the corridor | UL-55 cell 9 | 0.0 | 317.9 | (0.2242, 25.4490) | -320.0 to -313.0; 4.9 to 29.9 | clear |
| UL-01 running tunnel | UL-02 platform tunnel | 0.0 | -7.5 | (5.0211, 23.2913) | 41.0 to 48.5; 41.0 to 49.0 | join |
| UL-01 running tunnel | UL-02 passage | 0.0 | -3.0 | (5.0200, 23.2936) | 41.0 to 48.5; 45.5 to 49.0 | join |
| UL-01 running tunnel | UL-03 reserved volume | 0.0 | -9.5 | (4.7975, 23.2913) | 40.5 to 48.0; 25.0 to 50.0 | join |
| UL-04 station hall | UL-05 the four cars | 0.0 | -4.3 | (3.7479, 25.4375) | 6.4 to 15.6; 6.7 to 10.7 | join |
| UL-04 kiosk stair | UL-05 the four cars | 0.0 | -2.0 | (3.8091, 25.4404) | 17.0 to 29.9; 15.0 to 19.0 | join |
| UL-08 flood tube | UL-09 gallery y 24.32 | 0.0 | -2.6 | (4.6022, 24.3143) | 54.8 to 57.8; 55.3 to 58.3 | join |
| UL-08 flood tube | UL-09 gallery x 4.60 | 0.0 | -3.0 | (4.5981, 24.2955) | 55.0 to 58.0; 55.0 to 58.0 | join |
| UL-10 branch to MI-147 | UL-25 nine blocks | 0.0 | -0.5 | (4.1500, 23.3647) | 51.7 to 53.2; 52.6 to 56.6 | join |
| UL-10 branch to the Alibi Below | UL-30 closed station | 0.0 | 0.0 | (4.4284, 24.7606) | 64.0 to 65.5; 55.0 to 64.0 | join |
| UL-13 tunnel 1 | UL-31 sinkhole (Era 2 collapse) | 0.0 | -4.3 | (2.8550, 25.0072) | 40.0 to 42.0; 26.3 to 44.3 | join |
| UL-13 tunnel 2 | UL-31 sinkhole (Era 2 collapse) | 0.0 | -10.0 | (2.8832, 25.0218) | 31.9 to 33.9; 23.9 to 41.9 | join |
| UL-13 tunnel 3 | UL-31 sinkhole (Era 2 collapse) | 0.0 | -5.3 | (2.8440, 25.0172) | 37.7 to 39.7; 25.0 to 43.0 | join |
| UL-13 tunnel 4 | UL-31 sinkhole (Era 2 collapse) | 0.0 | -9.2 | (2.8865, 25.0328) | 29.7 to 31.7; 22.5 to 40.5 | join |
| UL-13 tunnel 5 | UL-31 sinkhole (Era 2 collapse) | 0.0 | -5.6 | (2.8754, 25.0272) | 35.7 to 37.7; 23.3 to 41.3 | join |
| UL-13 tunnel 5 | UL-31 listening post | 2.8 | 14.4 | (2.8449, 25.0334) | 35.5 to 37.5; 18.1 to 21.1 | join |
| UL-13 tunnel 6 | UL-31 sinkhole (Era 2 collapse) | 0.0 | -8.6 | (2.8725, 25.0428) | 27.8 to 29.8; 21.2 to 39.2 | join |
| UL-13 tunnel 6 | UL-31 listening post | 0.0 | 6.9 | (2.8449, 25.0332) | 28.0 to 30.0; 18.1 to 21.1 | join |
| UL-13 tunnel 7 | UL-31 sinkhole (Era 2 collapse) | 0.0 | -6.1 | (2.8725, 25.0372) | 33.8 to 35.8; 22.0 to 40.0 | join |
| UL-13 tunnel 7 | UL-31 listening post | 0.0 | 12.9 | (2.8449, 25.0372) | 33.8 to 35.8; 18.0 to 21.0 | join |
| UL-13 tunnel 8 | UL-31 sinkhole (Era 2 collapse) | 0.0 | -8.1 | (2.8754, 25.0528) | 25.9 to 27.9; 19.8 to 37.8 | join |
| UL-13 tunnel 8 | UL-31 listening post | 2.7 | 5.9 | (2.8449, 25.0421) | 26.2 to 28.2; 17.3 to 20.3 | join |
| UL-13 tunnel 9 | UL-31 sinkhole (Era 2 collapse) | 0.0 | -6.7 | (2.8865, 25.0472) | 32.0 to 34.0; 20.7 to 38.7 | join |
| UL-13 tunnel 10 | UL-31 sinkhole (Era 2 collapse) | 0.0 | -7.6 | (2.8742, 25.0628) | 24.1 to 26.1; 18.4 to 36.4 | join |
| UL-13 tunnel 11 | UL-31 sinkhole (Era 2 collapse) | 0.0 | -7.3 | (2.8832, 25.0572) | 30.1 to 32.1; 19.4 to 37.4 | join |
| UL-13 tunnel 12 | UL-31 sinkhole (Era 2 collapse) | 0.0 | -6.7 | (2.8550, 25.0704) | 22.2 to 24.2; 17.5 to 35.5 | join |
| UL-14 tube | UL-15 bunker | 0.0 | -17.0 | (10.4493, 30.8004) | 400.0 to 402.0; 385.0 to 440.0 | join |
| UL-29 Old Downtown tunnel | UL-30 closed station | 0.0 | -8.2 | (4.4225, 24.7741) | 55.7 to 63.2; 55.0 to 64.0 | join |
| UL-34 cellar zone | UL-44 shelter S36 | 0.0 | -4.2 | (2.8056, 18.1264) | 18.3 to 24.3; 19.0 to 22.5 | join |

Within one layer the rule does not apply, but the twelve smuggling tunnels of UL-13 were checked against each other: their centre lines run 5 m apart in plan, each tunnel at its own depth, so that the sinkhole's walls show "a dozen tunnels at different depths" (MI-023). The least rock between two of them is 3.7 m (tunnel 2 and tunnel 3: 3.5 m sideways, 3.7 m vertically). That is the honeycomb that drops the avenue in Era 2, by design.

### 4.3 Stacks where layers overlap in plan

At each of these points, every part within 5 m, top to bottom, with its band at the point (m MSL). The ground is Gate 6's height at the point; under water it is the river bed or the sea floor.

- **The L1 door (MP-011), (5.250, 23.300), F24 (ground 60.6 m):** UL-02 street stair 51.0 to 60.8.
- **The station platform, (4.960, 23.300), E24 (ground 60.7 m):** UL-02 platform tunnel 41.0 to 49.0; UL-01 running tunnel 40.9 to 48.4.
- **The reserved volume, (4.700, 23.300), E24 (ground 59.2 m):** UL-03 reserved volume 25.0 to 50.0.
- **The Sewer Sanctum, (5.025, 22.930), F23 (ground 57.9 m):** UL-06 sanctum dome 27.9 to 47.9.
- **The brownstone (MP-010), (4.300, 24.300), E25 (ground 65.4 m):** UL-09 gallery x 4.30 53.4 to 56.4.
- **Catacombs meet the flood tube, (4.600, 24.300), E25 (ground 67.1 m):** UL-09 gallery x 4.60 55.1 to 58.1; UL-08 flood tube 55.0 to 58.0.
- **The flood tube under Line 1, (4.8826, 24.8155), E25 (ground 71.4 m):** UL-29 Old Downtown tunnel 56.9 to 64.4; UL-08 flood tube 44.1 to 47.1.
- **The tube under the plaza station, (6.8454, 23.4444), G24 (ground 98.1 m):** UL-29 Plaza station 73.0 to 81.5; UL-14 tube 42.2 to 44.2.
- **Tube A under the vault floors, (6.5708, 23.0812), G24 (ground 80.1 m):** UL-17 vault levels 31.0 to 60.0; UL-07 tube A (under the vault floors) 21.9 to 24.9.
- **Sunken Station Zero: the ring car, (3.7870, 25.4435), D26 (ground 29.8 m):** UL-04 station hall 11.9 to 21.1; UL-05 the four cars 11.9 to 15.9.
- **Sunken Station Zero: the kiosk stair's foot, (3.808, 25.445), D26 (ground 29.8 m):** UL-04 kiosk stair 17.0 to 29.9; UL-04 station hall 14.8 to 24.0; UL-05 the four cars 14.8 to 18.8.
- **The river tunnel under the river, (5.865, 26.390), F27 (in the river; bed taken at -3.0 m):** UL-20 covered tunnel -16.0 to -6.0.
- **The sinkhole, (2.855, 25.040), C26 (ground 39.6 m):** UL-31 sinkhole (Era 2 collapse) 21.6 to 39.6; UL-13 tunnel 7 33.8 to 35.8; UL-13 tunnel 6 27.8 to 29.8; UL-31 listening post 17.6 to 20.6.
- **The mine headframe (MP-030), (0.500, 24.500), A25 (ground 20.0 m):** UL-21 main shaft under the headframe -325.0 to 20.0; UL-21 1911 level at 210 m -190.0 to -183.0; UL-21 340 m level under the corridor -320.0 to -313.0.
- **The corridor drain over the 1911 level, (0.4445, 24.3121), A25 (ground 20.0 m):** UL-32 corridor trunk 11.8 to 13.8; UL-21 1911 level at 210 m -190.0 to -183.0; UL-21 340 m level under the corridor -320.0 to -313.0.
- **The tube under the crater field, (9.9773, 29.8212), J30 (ground 523.5 m):** UL-16 burrow ground 493.5 to 523.5; UL-14 tube 309.1 to 311.1.
- **The tube's end in the Velvet Bunker, (10.450, 30.800), K31 (ground 511.0 m):** UL-15 bunker 385.0 to 440.0; UL-14 tube 400.0 to 402.0.
- **The genetics lab under the fake boulder, (2.900, 28.433), C29 (ground 86.0 m):** UL-56 hatch shaft 70.0 to 86.0; UL-56 lab 70.0 to 78.0.
- **The oldest foundry pit, (6.800, 25.250), G26 (ground 26.3 m):** UL-57 foundry pit 10.3 to 26.3.
- **MS-069's garage, (7.150, 23.000), H24 (ground 94.2 m):** UL-58 garage P1 to P3 83.2 to 94.2.

### 4.4 The pneumatic tube: both ends, depth and clearances

- **Start.** The trapdoors in the calibration booths at the Bates pavilion (FG-70; MG-020) drop through shafts 6 m across from the plaza, at 95.6 m, to a launch station 40 m long and 15 m wide at 43 to 52 m MSL, under MP-014's plaza at (6.820, 23.380), square G24, in New Downtown (MA-03). The station is 19 m from the L2 seal site; the seal is on Floor 13 of the tower above (FG-123), and nothing joins them.
- **Line.** Dead straight in plan for 8.26 km (8,260 m), bearing 26 degrees east of north, under New Downtown (1,085 m), the Iron Cradle (2,344 m), the mountains (2,383 m) and Sector 51's outskirts (2,449 m). It is a 2 m tube (MI-015).
- **Profile.** The invert falls from 45 m MSL at the start to -15 m at 1.50 km, runs level to 3.30 km, and climbs at 8.4% to 400 m MSL at the end (appendix A gives it every 0.25 km). The least cover between the ends is 33.3 m, at 1.61 km ((7.5275, 24.8262), under the Iron Cradle).
- **End.** The tube arrives in the Velvet Bunker at (10.450, 30.800), square K31, in Sector 51's outskirts (MA-20), at 400 m MSL, inside the Bunker's 385 to 440 m band and 111 m below the ground (511 m). It runs to Sector 51, not to Stein Island, which lies 22.58 km from its end.
- **Huts.** Five maintenance stations surface as squat concrete huts (MI-015), each with a shaft from the tube to the surface:

| Hut | Along the tube | Grid point | Square | Area | Ground (m MSL) | Shaft foot (m MSL) |
| --- | --- | --- | --- | --- | --- | --- |
| Hut 1, New Downtown | 0.75 km | (7.1496, 24.0537) | H25 | MA-03 New Downtown | 119.6 | 17.0 |
| Hut 2, Iron Cradle (replaces the Reserve hut) | 2.40 km | (7.8747, 25.5358) | H26 | MA-15 The Iron Cradle | 31.5 | -13.0 |
| Hut 3, East Spur foot (replaces Bernie's motel hut) | 3.47 km | (8.3449, 26.4970) | I27 | MA-19 The mountains, the mountain district and the mountain road | 204.7 | 1.2 |
| Hut 4, the pass | 5.70 km | (9.3249, 28.5001) | J29 | MA-19 The mountains, the mountain district and the mountain road | 431.9 | 187.8 |
| Hut 5, the scrub before the Bunker | 7.60 km | (10.1598, 30.2068) | K31 | MA-20 Sector 51 Outskirts | 518.7 | 346.8 |

MI-015 puts the second hut "in the Reserve's redwoods" and the third "at Bernie's motel's back lot". The straight line passes 1.14 km from the Overgrown Reserve (MA-17) and 8.08 km from the motel, so those two huts stand on the line in the Iron Cradle and at the foot of the East Spur. OQ-145 records the change (Rachel, decided under MD-12); the critics' Fix lines already asked for the motel hut to move.

**Clearances the roadmap names** (the tube against the vaults, the river tunnel and the subway lines), with the other layers near its line:

| Layer | Clearance |
| --- | --- |
| the Central Reserve vaults (UL-17) | 252 m in plan |
| the river tunnel (UL-20) | 1.82 km in plan |
| Line 1, the subway (UL-29) | passes under: 28.8 m or more below the plaza station and 29.0 m below the New Downtown tunnel |
| the old line (UL-01) | 1.79 km in plan |
| the old line's station (UL-02) | 1.57 km in plan |
| the Alibi Below, on Line 1 (UL-30) | 2.62 km in plan |
| Sunken Station Zero (UL-04) | 3.47 km in plan |
| the buried 1892 cars (UL-05) | 3.61 km in plan |
| the bank flood tubes (UL-07) | 324 m in plan |
| the Graboids' ground (UL-16) | passes under: 179.4 m or more of rock between the tube and the ground's 30 m floor |
| the quarry tunnels (UL-12) | 706 m in plan |
| the Velvet Bunker (UL-15) | arrives inside it (a declared join) |

The tube never meets the vaults, the river tunnel or any subway line: it stays 252 m from the vaults in plan, 1.82 km from the river tunnel, and passes under Line 1 with 28.8 m or more of rock between them. It does not pass under the river: its nearest point is 1.15 km from the river's water.

### 4.5 The river tunnel under the river

FG-30 gives "a road tunnel" under the river, "finished six years ago and never opened", and MS-104 drives through it (M-C1R-04, S2), with a ribbon cut at its mouth the next morning. Gate 7 put its portals at MP-031 (5.75, 26.10), in the river district (MA-29). The river there, above the breakers' slip (5.80, 25.80), is 1.5 to 3 m deep (GEO-33) and about 126 m wide where the tunnel crosses.

- **Alignment.** Each bank's strip of the river district is narrow, so the approaches run along the banks: an open ramp of 142 m north along the west bank from (5.778, 25.990) to the west portal (5.7980, 26.1306) (57 m from MP-031), a covered tunnel of 712 m that turns east under the river at y 26.390 and back south along the east bank, and an open ramp of 158 m to (6.0566, 25.9686). The east portal is at (6.0430, 26.1260). Both portals are in MA-29.
- **Section.** A box 13 m wide and 10 m tall (two lanes and walkways), road at -14.5 m MSL under the river, invert -16.0 m and roof -6.0 m; grades 6%.
- **Cover.** The river's surface is taken at 0 m MSL and its bed at -3.0 m, GEO-33's deepest figure, so the cover found is the least it can be: **3.0 m** of ground over the roof, at (5.865, 26.390). Along the banks the cover runs from 0 at the portals to 19.7 m.
- **Clear of the others.** The nearest other part is UL-44 shelter S40, 29 m away in plan (a shelter 2.5 to 6 m under a building); the next is UL-08's flood tube, 0.77 km away, and the tube is 1.82 km away (section 4.4).

### 4.6 The salt mine below the cellars and drains (MF-220)

MI-084 puts the 1911 level at 210 m and the modern level at 340 m. This gate counts both from the shaft collar at the headframe (MP-030, (0.50, 24.50), ground 20.0 m), set at 20.0 m MSL, so the 1911 level's floor is at -190 m MSL and the 340 m level's rooms are 7 m high, from -320 to -313 m MSL. The 340 m level takes 3.0 km² in each of Gate 7's two mine footprints (6.0 km² in all, MI-084's "6 km² mined"): MA-21's land inside x 0.05 to 0.95, y 22.0 to 25.768 (Gate 7 drew all 4.005 km² of MA-21 as its footprint), and MA-12's salt box under the bluff. They meet along 0.45 km of the MA-12/MA-21 line, so the mine is one mine (Gate 7 section 12). The 1911 level is a 400 m square round the shaft, with the Salt Hall (60 by 25 by 12 m) 50 m north of the shaft.

Every other layer whose footprint comes within 5 m of the mine's in plan, and its least height above the mine's roof there:

| Layer | Part | Least gap above the mine (m) |
| --- | --- | --- |
| UL-32 | corridor trunk | 194.8 |
| UL-32 | outfall tunnel under the bluff | 317.0 |
| UL-55 | cell 9 | 317.9 |
| UL-19 | vaults | 321.8 |
| UL-32 | compound branch | 324.0 |
| UL-42 | Bluff battery 2 magazine | 352.6 |
| UL-42 | Bluff battery 1 magazine | 363.3 |
| UL-44 | shelter S15 | 395.8 |
| UL-44 | shelter S17 | 435.7 |
| UL-44 | shelter S18 | 473.6 |

The drains of the corridor and the bluff (UL-32) lie 194.8 m or more above the 1911 level and 317.0 m or more above the 340 m level. Gate 5's MA-12 row had the levels upside down (MF-220); here every drain and cellar that lies over the mine is above it, and no other layer comes within 46 m of its two shafts in plan. MA-12's cellars and drains under the head of the docks (UL-33) lie 1.1 km from the mine's footprint, so they lie over no part of it.

### 4.7 Separations the idea Fix lines ask for

| Check (distances in m unless stated) | Result |
| --- | --- |
| MI-147 buried street to FG-116's route (UL-08, UL-09) | 460 |
| MI-147 buried street to the old line, station and reserve (UL-01 to UL-03) | 110 |
| MI-195 the Hum to MI-147 (UL-25) | 499 |
| MI-195 the Hum to FG-116's route | 1,292 |
| MI-190 Lost River to FG-51 (UL-01 to UL-03) | 1,017 |
| MI-190 Lost River to the catacombs (UL-09) | 1,282 |
| MI-190 Lost River to the flood tubes (UL-07, UL-08) | 1,765 |
| MI-190 Lost River to MI-054's cistern | 1,004 |
| MI-190 Lost River to MI-147 (UL-25) | 614 |
| MI-132 sub-basement to FG-51 (UL-01 to UL-03) | 945 |
| MI-132 sub-basement to FG-116's route | 800 |
| MI-189 domed hall to FG-51 (UL-01 to UL-03) | 1,531 |
| FG-116 exit (UL-08, UL-09) to the old line, station and reserve | 670 |
| MI-151 dojo cave to the nearest MI-133 battery | 1,356 |
| MI-014 tube A under the vault floors: vertical gap (m) | 6.1 |
| MI-015 nearest hut to Bernie's motel at W (0.60, 29.05) | 8,079 |
| MI-015 tube line to MA-17's nearest point | 1,138 |
| MI-036 car floors below the platform beside them, least (m) | 1.0 |
| MI-036 black water at the cars' low end, depth over the trackway bed (m) | 1.0 |
| MI-036 kiosk stair's foot to the first car's east end, along the platform (m) | 1.0 |
| MI-036 kiosk to the vent shaft (m) | 40.0 |
| MI-036 ring car (the second): platform outside its doors above the water, least (m) | 5.4 |
| MI-036 the cars inside the station hall in plan | yes |
| MI-019 the boulder (UL-56's hatch) to the castle (GEO-53) (m) | 300 |
| MI-126 nearest shelter to a seal site | 206 |
| MI-126 nearest shelter to the old line, station or reserve | 302 |
| MI-007 pens: cave mouths and staff stair within 1 m of Cliffs ground (MA-06) | yes |
| MI-007 pens: nearest part to Little Okinawa (MA-07), km | 9.13 |
| Stein Island (MA-23): nearest layer part | 5,168 |
| Tube end to Stein Island (km) | 22.58 |

## 5. Footprints against Gate 7

### 5.1 Gate 7's seven footprints

Gate 7 drew MA-25 as seven dashed footprints (its section 3.3). Each footprint is the land of the area above inside the box given. The layers inside each, by plan area:

| Area above | Box (km) | Footprint (km²) | Layers inside (plan area) |
| --- | --- | --- | --- |
| MA-21 The industrial corridor (Bates) | all of the area's land | 4.005 | UL-19 0.0060 km²; UL-21 2.9997 km²; UL-32 0.0067 km²; UL-55 0.0600 km² |
| MA-12 The Docks | x 0.0 to 2.6, y 21.019 to 22.45 | 3.000 | UL-21 2.9998 km²; UL-32 0.0012 km²; UL-42 0.0005 km²; UL-44 0.0005 km² |
| MA-12 The Docks | x 2.75 to 3.3, y 18.835 to 19.95 | 0.500 | UL-33 0.4951 km² |
| MA-01 Old Downtown | x 3.4 to 5.0, y 23.1 to 24.35 | 2.000 | UL-01 0.0018 km²; UL-02 0.0024 km²; UL-03 0.0120 km²; UL-06 under 0.0001 km²; UL-08 0.0001 km²; UL-09 0.0103 km²; UL-10 0.0063 km²; UL-11 0.0145 km²; UL-25 0.1156 km²; UL-28 0.0021 km²; UL-44 0.0006 km² |
| MA-03 New Downtown | x 6.1 to 7.6, y 22.8 to 23.8 | 1.500 | UL-07 0.0033 km²; UL-14 0.0015 km²; UL-17 0.0990 km²; UL-29 0.0100 km²; UL-44 0.0005 km²; UL-58 0.0030 km² |
| MA-20 Sector 51 Outskirts | x 9.6 to 10.8, y 30.7 to 31.7 | 1.200 | UL-12 0.0019 km²; UL-14 0.0002 km²; UL-15 0.2400 km² |
| MA-15 The Iron Cradle | x 6.4 to 7.4, y 24.83 to 25.65 | 0.800 | UL-57 0.0009 km² |

Every layer Gate 7 lists in its footprints is inside them, except one. Gate 7's MA-15 box holds "Sunken Station Zero and the Bolt Club's train", but adopted MI-036 and MI-079 put the station's kiosk, its vent shaft and tyre fire in the scrapyard, which Gate 7 drew as the junkyard (MA-33, x 3.55 to 4.60, y 25.30 to 26.204), whose east edge is 1.8 km west of the box. This gate follows the ideas and puts the station under the junkyard, still inside the Iron Cradle as FG-68 asks. MC-13 records the difference (section 5.4). The MA-15 box now holds the oldest foundry pit (UL-57) and is otherwise left as the Iron Cradle's underground allowance for Gates 48 to 51; MS-069's garage (UL-58) lies in the MA-03 box.

### 5.2 MA-25's 15.00 km² against the sum

Gate 5's U gives each area the plan area of built underground it may hold (15.00 km² in all). The layers here use, per area, in plan (shares against U, MF-190):

| Area | U (Gate 5, km²) | Built here, in plan (km²) | Share of U | Layers |
| --- | --- | --- | --- | --- |
| MA-01 Old Downtown | 2.00 | 0.1016 | 5% | UL-11, UL-29, UL-27, UL-09, UL-30, UL-25, UL-06, UL-10 and others |
| MA-02 The Hood ("Rich Ghetto") | 0.30 | 0.0048 | 2% | UL-06, UL-29, UL-02, UL-44 |
| MA-03 New Downtown | 1.50 | 0.1343 | 9% | UL-17, UL-29, UL-07, UL-58, UL-14, UL-08, UL-44 |
| MA-04 Hype Row | 0.02 | 0.0005 | 3% | UL-29 |
| MA-05 Chinatown | 0.20 | 0.0005 | 0% | UL-07, UL-44 |
| MA-06 The Billionaire Cliffs | 0.30 | 0.0800 | 27% | UL-40, UL-39, UL-41, UL-42, UL-44 |
| MA-07 Little Okinawa | 0.05 | 0.0013 | 3% | UL-43, UL-44 |
| MA-08 Paradise Strip | 0.20 | 0.0004 | 0% | UL-44 |
| MA-09 The Coastal Air Force Base | 0.05 | 0.0001 | 0% | UL-44 |
| MA-10 Latin Town and the Marina | 0.05 | 0.0009 | 2% | UL-36, UL-44 |
| MA-11 El Barrio | 0.10 | 0.0003 | 0% | UL-44 |
| MA-12 The Docks | 3.50 | 3.0339 | 87% | UL-21, UL-33, UL-35, UL-27, UL-44, UL-32, UL-42, UL-11 and others |
| MA-13 Russia, the Bratva's end of the docks | 0.05 | 0.0007 | 1% | UL-27, UL-44 |
| MA-14 Little Italy | 0.10 | 0.0242 | 24% | UL-34, UL-44 |
| MA-15 The Iron Cradle | 0.80 | 0.0121 | 2% | UL-14, UL-27, UL-44, UL-57, UL-08 |
| MA-16 The Powderkeg Quarter | 0.10 | 0.0049 | 5% | UL-13, UL-44, UL-31 |
| MA-17 The Overgrown Reserve | 0.10 | 0.0015 | 1% | UL-27, UL-56 |
| MA-18 The Makeshift Trailer Park | 0.00 | 0.0000 | - |  |
| MA-19 The mountains, the mountain district and the mountain road | 0.10 | 0.0052 | 5% | UL-14, UL-45 |
| MA-20 Sector 51 Outskirts | 1.20 | 0.2580 | 21% | UL-15, UL-12, UL-14, UL-16 |
| MA-21 The industrial corridor (Bates) | 4.00 | 3.0124 | 75% | UL-21, UL-32, UL-19 |
| MA-22 Supermax Island and the Annex | 0.05 | 0.0004 | 1% | UL-38 |
| MA-23 Stein Island | 0.00 | 0.0000 | - |  |
| MA-24 Offshore waters: the shelf, the bar, wrecks and shoals, the outer anchorage, the drowned canyon, the Trench, the Maelstrom, the ship's station | 0.00 | 0.0000 | - |  |
| MA-27 The garment district | 0.02 | 0.0023 | 11% | UL-13, UL-44 |
| MA-28 The Diamond District | 0.05 | 0.0085 | 17% | UL-18, UL-13, UL-44 |
| MA-29 The river district | 0.05 | 0.0119 | 24% | UL-20, UL-44 |
| MA-30 The bay and harbour (water) | 0.00 | 0.0000 | - |  |
| MA-31 The river (water) | 0.06 | 0.0016 | 3% | UL-20 |
| MA-32 The coastal airfield | 0.00 | 0.0000 | - |  |
| MA-33 The junkyard | 0.05 | 0.0063 | 13% | UL-04 |
| **Total** | **15.00** | **6.7087** | **45%** |  |

The rows are rounded to 0.0001 km² and add to 6.7086; the total is added before rounding (6.70865 km²).

No area goes over its U (checked by script). The layers built here come to 6.71 km² of the 15.00 km²; the salt mine is 6.00 km² of that. The remaining 8.29 km² is unspent allowance that the area gates (21 to 65) may use, area by area, within each U. Gate 5's budget is kept: no U figure changes. Natural ground (the Graboids' 0.96 km²), voids, fill and the reserved volume are not counted, and the sea and lake layers lie in MA-24, MA-26, MA-30 and the lakes, outside U.

**Plan area, not floor area.** Each layer is counted at its plan: the union of its built parts, so parts of one layer that lie over one another count once. The salt mine counts 6.00 km² in plan, MI-084's "6 km² mined": its 1911 level and the Salt Hall lie over its 340 m level, and added floor by floor its levels come to 6.16 km², which is what version 1 counted (attempt 1 M-3). Parts of different layers that lie over one another (the tube under Line 1, a shelter among a cellar zone's cellars) each count in their own layer. Section 5.1 gives plan areas the same way.

**Counted figures (attempt 1 M-2).** Three cellar layers count their own cellars and passages, not their whole footprints: UL-25 in MA-01 counts 1.4 km of buried sidewalk 4 m wide (0.0056 km²) and 70 shopfront vaults of 60 m² (0.0042 km²), 0.0098 km² in all; UL-33 in MA-12 counts 120 cellars of 150 m² (0.0180 km²) and 2.5 km of drains 1.5 m wide (0.0038 km²), 0.0217 km²; and UL-34 in MA-14 counts MI-078's cellars, taken at 0.0182 km², and 3.2 km of Prohibition passages 1.8 m wide (0.0058 km²), 0.0240 km². MA-20's 0.2580 km² includes UL-16's 0.0020 km², which is MG-156's fuel silos, a circle of 25 m radius at (9.550, 29.300); the Graboids' burrow ground round them is natural ground and is not counted.

### 5.3 Entrances in the right areas

Every entrance was tested by script: the area its grid point lies in must be one of the areas the layer's entrance belongs to. All 115 pass (75 here and the 40 shelter doors of appendix B). Points on a shore or a cliff face are tested against the land area within 1 m.

| UL | Entrance | Grid point | Square | Area found | Area expected | Holds |
| --- | --- | --- | --- | --- | --- | --- |
| UL-02 | Steel street door, sealed (L1) | (5.250, 23.300) | F24 | MA-02 | MA-02 | yes |
| UL-04 | Kiosk stair, its foot at the first car (the doorman) | (3.808, 25.447) | D26 | MA-33 | MA-33 | yes |
| UL-04 | Vent shaft in the yard (MI-036) | (3.7700, 25.4595) | D26 | MA-33 | MA-33 | yes |
| UL-05 | The kiosk stair's foot, in the first car (the doorman) | (3.808, 25.447) | D26 | MA-33 | MA-33 | yes |
| UL-06 | Storm-overflow outfall in the Bayou Wall | (4.965, 22.420) | E23 | MA-12 | MA-12 | yes |
| UL-06 | Manhole at the base of a vent column, e.g. over trunk 1 | (4.700, 22.930) | E23 | MA-01 | MA-01 | yes |
| UL-07 | Joint outfall at the foot of the gorge's east wall | (5.860, 24.420) | F25 | MA-05 | MA-05 | yes |
| UL-08 | Outfall on the river's west bank | (5.700, 25.220) | F26 | MA-15 | MA-15 | yes |
| UL-09 | Cellar stair from the brownstone's back room (FG-116) | (4.300, 24.300) | E25 | MA-01 | MA-01 | yes |
| UL-09 | Padlocked lane grating | (4.100, 24.020) | E25 | MA-01 | MA-01 | yes |
| UL-10 | Padlocked kiosk "Victorian Cistern: Tours Suspended" | (3.880, 23.790) | D24 | MA-01 | MA-01 | yes |
| UL-10 | Street grates (about 40 within 600 m), e.g. on the bar street | (3.950, 23.800) | D24 | MA-01 | MA-01 | yes |
| UL-11 | Tidal flap outfall in the Bayou Wall | (4.550, 22.430) | E23 | MA-12 | MA-12 | yes |
| UL-12 | Adits in the quarry face (open pit) | (9.700, 30.950) | J31 | MA-20 | MA-20 | yes |
| UL-12 | South-west portal (the drive toward the Diamond District road) | (9.300, 30.570) | J31 | MA-20 | MA-20 | yes |
| UL-13 | Cellar door, garment side (Cave Emirate) | (2.620, 25.040) | C26 | MA-27 | MA-27 | yes |
| UL-13 | Cellar door, diamond side (Chosen Ones) | (3.100, 25.040) | D26 | MA-28 | MA-28 | yes |
| UL-14 | Trapdoors in the calibration booths at the pavilion | (6.820, 23.380) | G24 | MA-03 | MA-03 | yes |
| UL-14 | Hut 1, New Downtown | (7.1496, 24.0537) | H25 | MA-03 | MA-03 | yes |
| UL-14 | Hut 2, Iron Cradle (replaces the Reserve hut) | (7.8747, 25.5358) | H26 | MA-15 | MA-15 | yes |
| UL-14 | Hut 3, East Spur foot (replaces Bernie's motel hut) | (8.3449, 26.4970) | I27 | MA-19 | MA-19 | yes |
| UL-14 | Hut 4, the pass | (9.3249, 28.5001) | J29 | MA-19 | MA-19 | yes |
| UL-14 | Hut 5, the scrub before the Bunker | (10.1598, 30.2068) | K31 | MA-20 | MA-20 | yes |
| UL-15 | Ranch water-tower lift (MI-060) | (10.780, 30.800) | K31 | MA-20 | MA-20 | yes |
| UL-15 | The tube's arrival station | (10.450, 30.800) | K31 | MA-20 | MA-20 | yes |
| UL-16 | The crater field's open ground | (9.950, 29.450) | J30 | MA-20 | MA-20 | yes |
| UL-17 | The Reserve's lifts and ramp (no public entrance) | (6.440, 23.150) | G24 | MA-03 | MA-03 | yes |
| UL-18 | Through the exchange building above | (3.220, 24.730) | D25 | MA-28 | MA-28 | yes |
| UL-19 | Bonded loading ramp | (0.350, 24.930) | A25 | MA-21 | MA-21 | yes |
| UL-20 | West portal (MP-031 is 57 m away) | (5.7980, 26.1306) | F27 | MA-29 | MA-29 | yes |
| UL-20 | East portal | (6.043, 26.126) | G27 | MA-29 | MA-29 | yes |
| UL-21 | Headframe and cage (MP-030) | (0.500, 24.500) | A25 | MA-21 | MA-21 | yes |
| UL-21 | Ventilation shaft house | (0.500, 22.800) | A23 | MA-21 | MA-21 | yes |
| UL-23 | No way in (OQ-33); MI-003's tradesmen's entrance is Gate 61's | (8.350, 5.000) | I6 | MA-24 | MA-24 | yes |
| UL-25 | Brownstone coal chute (MI-098) | (4.200, 23.250) | E24 | MA-01 | MA-01 | yes |
| UL-25 | Hotel cellar | (4.450, 23.500) | E24 | MA-01 | MA-01 | yes |
| UL-25 | Cracked prism grid | (4.320, 23.370) | E24 | MA-01 | MA-01 | yes |
| UL-26 | Steam vents on the street above (the surface tell) | (4.585, 22.700) | E23 | MA-01 | MA-01 | yes |
| UL-27 | Spring grate in a Reserve ravine | (2.600, 26.600) | C27 | MA-17 | MA-17 | yes |
| UL-27 | Outfall at Russia's end | (3.750, 20.960) | D21 | MA-13 | MA-30, MA-13, MA-12 | yes |
| UL-28 | Stair from the Institute's basement | (3.620, 23.320) | D24 | MA-01 | MA-01 | yes |
| UL-29 | Old Downtown station stairs | (4.030, 24.750) | E25 | MA-01 | MA-01 | yes |
| UL-29 | Plaza station, domed hall | (6.800, 23.460) | G24 | MA-03 | MA-03 | yes |
| UL-30 | Sewer door from the storm drains | (4.440, 24.770) | E25 | MA-01 | MA-01 | yes |
| UL-31 | Federal access by a service shaft (not public) | (2.855, 25.040) | C26 | MA-16 | MA-16 | yes |
| UL-32 | Outfall in the sea-cliff face, 4 m above mean sea level | (0.008, 22.048) | A23 | MA-12 | MA-12 | yes |
| UL-32 | Grated sump inside the compound (FG-71) | (0.550, 23.300) | A24 | MA-21 | MA-21 | yes |
| UL-33 | Cellar doors along the quay (none at the L5 cold store) | (3.000, 19.300) | D20 | MA-12 | MA-12 | yes |
| UL-34 | Cellar doors (MI-078's worked example) | (3.000, 18.000) | D19 | MA-14 | MA-14 | yes |
| UL-35 | Sea door on the headland's sea face | (3.850, 17.000) | D18 | MA-24 | MA-12, MA-24 | yes |
| UL-36 | From the canal (the narco-sub route, rule 17.8) | (6.890, 19.360) | G20 | MA-10 | MA-10 | yes |
| UL-37 | Station floor | (3.470, 18.200) | D19 | MA-12 | MA-12 | yes |
| UL-38 | Mouth on the rocks below the ferry dock | (7.620, 13.420) | H14 | MA-22 | MA-22 | yes |
| UL-39 | Sinkhole in the estate's grounds | (9.300, 23.300) | J24 | MA-06 | MA-06 | yes |
| UL-40 | Blast-door ramp | (11.100, 22.700) | L23 | MA-06 | MA-06 | yes |
| UL-41 | Boat channel to the cage dock: three linked cave mouths at water level | (11.5349, 21.2165) | L22 | MA-24 | MA-06, MA-24 | yes |
| UL-41 | Staff stair down from a compound (the heist route) | (11.4509, 21.2650) | L22 | MA-06 | MA-06 | yes |
| UL-42 | Cliffs battery 1 gun pits | (11.8855, 21.6502) | L22 | MA-06 | MA-06 | yes |
| UL-42 | Cliffs battery 1 hoist foot in a cove | (11.9048, 21.6272) | L22 | MA-06, MA-24 | MA-06, MA-24 | yes |
| UL-42 | Cliffs battery 2 gun pits | (11.6722, 21.4545) | L22 | MA-06 | MA-06 | yes |
| UL-42 | Cliffs battery 2 hoist foot in a cove | (11.6952, 21.4352) | L22 | MA-06, MA-24 | MA-06, MA-24 | yes |
| UL-42 | Cliffs battery 3 gun pits | (11.3198, 20.8702) | L21 | MA-06 | MA-06 | yes |
| UL-42 | Cliffs battery 3 hoist foot in a cove | (11.3458, 20.8552) | L21 | MA-24 | MA-06, MA-24 | yes |
| UL-42 | Bluff battery 1 gun pits | (0.9112, 21.2510) | A22 | MA-12 | MA-12 | yes |
| UL-42 | Bluff battery 2 gun pits | (0.4509, 21.8321) | A22 | MA-12 | MA-12 | yes |
| UL-42 | West headland battery | (3.975, 17.250) | D18 | MA-12 | MA-12 | yes |
| UL-43 | Cave mouth | (1.550, 20.020) | B21 | MA-07, MA-24 | MA-07, MA-24 | yes |
| UL-45 | Mine mouth on the side creek | (4.600, 32.700) | E33 | MA-19 | MA-19 | yes |
| UL-46 | From the reservoir | (6.550, 32.100) | G33 | MA-19 | MA-19 | yes |
| UL-47 | From the tarn | (2.850, 32.880) | C33 | MA-19 | MA-19 | yes |
| UL-48 | From the quarry lake | (1.400, 32.000) | B33 | MA-19 | MA-19 | yes |
| UL-55 | Tipping face | (0.250, 25.600) | A26 | MA-21 | MA-21 | yes |
| UL-56 | Hatch under the fake boulder (MI-019) | (2.900, 28.433) | C29 | MA-17 | MA-17 | yes |
| UL-57 | The foundry floor, open over the pit (the oldest foundry, Gate 49) | (6.800, 25.250) | G26 | MA-15 | MA-15 | yes |
| UL-58 | Garage ramp from the street | (7.180, 23.000) | H24 | MA-03 | MA-03 | yes |

### 5.4 Sunken Station Zero and MC-13

MC-13: Gate 7 (passed) drew MA-15's footprint at x 6.4 to 7.4, y 24.83 to 25.65 for "Sunken Station Zero and the Bolt Club's train", and Gate 5's MA-15 row says "U holds Sunken Station Zero and the Bolt Club". Adopted MI-036 puts the station's kiosk "in a scrap dealer's yard" with its ventilation shaft "40 metres away in the same scrapyard", and MI-079 puts the stack field in "the north half of the scrapyard that holds MI-036's vent and tyre fire"; Gate 7 itself drew that scrapyard as MA-33, the junkyard, with its stacks at MP-032 (4.075, 25.980). This gate puts the station under MA-33's south half: the station hall at x 3.715 to 3.815, y 25.440 to 25.470, with its booking hall and its two bricked stubs (x 3.565 to 3.965 in all), the kiosk at (3.808, 25.447) and the vent shaft at (3.7700, 25.4595), 40 m apart, both in square D26. The station is still under the Iron Cradle (MA-33 is nested in MA-15, Gate 1), so FG-68 holds. MA-33's U of 0.05 km² holds it (0.0063 km² built). Raised with Rachel as OQ-144 and decided under MD-12 by its working assumption, which stands until she vetoes it. Gate 7's boundaries do not move. The full row is in `mc_rows.md`.

## 6. The DARPA portal ring: a reserved volume only

Gate 1's OQ-12 quotes DOS-02 L1: whether the ring is there, and where, "is PG-03.L1's (Gate 94)", and its working assumption is "a reserved volume 'further down the bricked-up line, behind a wall that is not the Regulator's' (DOS-02 L1); the seal is on the station's street door (FG-51)". DOC-04 19.4 row 11 makes the ring an Era 2 rumour (PG-03.L1; MG-012). So this gate places no ring. It reserves a volume and keeps everything else out of it:

- **The L1 seal** is on the steel street door of the station's street entrance at MP-011, (5.25, 23.30), square F24, in the Hood (MA-02, the Crown's ground; FG-51, FG-58). A stair shaft 8 m across drops 10 m from the door to a passage that runs 220 m west, rising 5.5 m, to the platform.
- **The bricked-up station** (UL-02) is a platform tunnel at x 4.900 to 5.020, y 23.288 to 23.312, 41 to 49 m MSL, wholly under Old Downtown, on the old line (UL-01).
- **Further down the line:** the old line runs on west in the dark, 100 m beyond the platform's end, to a **second wall** across the tunnel at (4.800, 23.300). That wall is the one DOS-02 says is not the Regulator's; this gate does not say whose it is.
- **The reserved volume** (UL-03) lies behind it: x 4.600 to 4.800, y 23.270 to 23.330 (200 by 60 m), from 25 to 50 m MSL (8.4 to 35.0 m below the street), square E24, under Old Downtown (MA-01). The old line runs into it and stops. Nothing is placed in it. No other layer may enter it or come within 40 m of it in plan; the nearest are UL-11's outfall canal (46 m) and UL-25's buried street (110 m). Nothing in it shows on either era's map until story Gate 94 rules; Gate 62 places the ring after that (roadmap).

Layers within 400 m of the volume in plan (check by script):

| Layer | Part | Plan distance (m) |
| --- | --- | --- |
| UL-01 | running tunnel | 0 |
| UL-11 | outfall canal | 46 |
| UL-02 | platform tunnel | 100 |
| UL-25 | nine blocks | 110 |
| UL-06 | trunk 2 north-west | 169 |
| UL-02 | passage | 220 |
| UL-11 | main canal | 306 |
| UL-06 | trunk 1 west | 338 |
| UL-06 | sanctum dome | 388 |
| UL-06 | trunk 3 north-east | 394 |
| UL-44 | shelter S26 | 395 |

If story Gate 94 needs more room, or puts the ring elsewhere along the line, the line can run on west beyond the volume under Old Downtown; that is Gate 62's to draw. Section 9.9 tells the story thread what the map holds.

## 7. The M-C3-02 exit (FG-116)

FG-116 (canon, passed): the room "is the back room of a brownstone in Old Downtown, under the Gothic towers. The door he is let out by opens on a cellar stair into the brick catacombs under the street, and he comes out along a flood tube, not the old subway line". Gate 7 put the brownstone at MP-010, (4.30, 24.30), square E25, in Old Downtown over MA-01's footprint. The exit, as drawn (section 2, the green line; section B-B):

| Step | Grid point | Square | Area | Ground (m MSL) | Floor (m MSL) | Distance (m) | What |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | (4.300, 24.300) | E25 | MA-01 | 65.4 | street 65.4; gallery 53.4 | 0 | The brownstone's back room (MP-010). The door opens on the cellar stair, which goes straight down 12 m into the catacombs' gallery x 4.30 below the house |
| 2 | (4.300, 24.320) | E25 | MA-01 | 65.5 | gallery 53.5 | 20 | North along gallery x 4.30 to the north gallery (y 24.32) |
| 3 | (4.600, 24.320) | E25 | MA-01 | 67.3 | gallery 55.3 | 320 | East along the north gallery to its east end |
| 4 | (4.600, 24.300) | E25 | MA-01 | 67.1 | tube 55.0 | 340 | South along gallery x 4.60 for 20 m, to where the flood tube (UL-08) leaves the catacombs |
| 5 | (4.800, 24.620) | E25 | MA-01 | 70.9 | tube 50.0 | 717 | On along the flood tube |
| 6 | (4.950, 24.950) | E25 | MA-01 | 57.8 | tube 40.0 | 1,080 | On along the flood tube |
| 7 | (5.150, 25.070) | F26 | MA-03 | 37.1 | tube 25.0 | 1,313 | On along the flood tube |
| 8 | (5.450, 25.100) | F26 | MA-03 | 25.5 | tube 8.0 | 1,615 | Under the slope down to the gorge head, falling to the river |
| 9 | (5.700, 25.220) | F26 | MA-15 | 8.9 | tube 3.0 | 1,892 | The outfall: an iron flap on the river's west bank at the gorge head |

- **The way out is the flood tube, not the old subway line.** The exit's parts (the catacombs and the flood tube) come no nearer than 670 m to the old line, its station or the reserved volume, and they never join them. The flood tube passes 9.7 m under Line 1's Old Downtown tunnel (UL-29) at (4.8826, 24.8155) and has no door into it.
- **He sees nothing of what lives down there (D-79).** The catacombs' and tubes' contents are Era 2 (row 60: "The tunnels are world. What lives in them is Era 2"), and M-C3-02 is Era 1, so the route is empty.
- **Length.** 1.89 km from the back room to the outfall: 340 m in the catacombs and 1.55 km in the flood tube, falling from the street at 65.4 m to the outfall at 3 m MSL (invert). The outfall at (5.700, 25.220), square F26, is in the Iron Cradle (MA-15) on the river's west bank, 190 m west-north-west of the Iron Cradle pier (MP-006). Where he comes out is a map proposal (OQ-146, for the story thread).

## 8. Eras

Each layer's contents with its DOC-04 19.4 row and era as Gate 2 carries them (or the idea's era for adopted ideas), and what the Era 1 map shows. Row 60 is the rule for the underground: "The tunnels are world. What lives in them is Era 2". Gate 9 draws the two map states; this table is its input for the layers.

| UL | Layer | DOC-04 19.4 row and era | On the Era 1 map |
| --- | --- | --- | --- |
| UL-01 | The old subway line (bricked-up, closed) | Row 11 (the DARPA rumour), Era 2, not placed. The line is Era 1 world: closed, dark, bricked at the station (FG-51) | The line is world, closed and dark, but it has no entrance of its own, so nothing of it shows at the surface. |
| UL-02 | The bricked-up station and its steel street door (L1 seal) | Era 1: the closed station stands, its street door sealed (FG-51; row 11 for the rumour beyond, Era 2) | The steel street door with the L1 seal on it (FG-51); the station behind it is closed. |
| UL-03 | Reserved volume for the DARPA portal ring | Row 11: Era 2, rumour (PG-03.L1). Nothing is shown in either era until story Gate 94 places the ring | Nothing. |
| UL-04 | Sunken Station Zero | No row of its own: the station stands in Era 1 (FG-68, the map's reading); Servo Saints' parts chapel in the booking hall is Era 2 (MG-232, C.10) | The locked 1892 kiosk in the scrapyard, the floor grate onto the tilted, flooded platform, and the vent shaft's tyre fire (MI-036). The booking hall is dark and empty. |
| UL-05 | The buried 1892 cars (the Bolt Club, robot fights only) | Rows 52, 96, 119 and 126: Era 2 (robot fights only, D-80; name MC-05) | Nothing. The club is Era 2 (row 52 parks it); the cars stand dark in the trackway below the platform, and the kiosk's grate shows only the tilted, flooded platform. |
| UL-06 | The trunk sewers and the Sewer Sanctum | Rows 61 and 100 (the Toads, the Sensei and their hunt): Era 2, rumour (PG-03.L1). The sewers and the sanctum stand in Era 1 (FG-114) | The sewers as world and some 200 vent columns on street corners; no Toads and no Sensei. |
| UL-07 | The bank flood tubes of New Downtown | Row 60: Era 1 world (gated and dry). The croc is row 62, Era 2; row 62 pools it in PG-03.L1, so its nest is UL-11 (notes) | Gated, dry tubes and their hand-cranked flood gates; no croc. |
| UL-08 | The Old Downtown flood tube (FG-116's way out) | Row 60: Era 1 world | The tube and its iron flap outfall, as world. |
| UL-09 | The brick catacombs | Row 60: Era 1 (the tunnels are world; what lives in them is Era 2) | The galleries as world, the lane grating and the brownstone's cellar stair. |
| UL-10 | Old Downtown storm drains and the cistern | Row 103 (the clown): Era 2, PG-03.L1. The drains and cistern stand in Era 1 (FG-114; row 60) | The drains, the street grates and the padlocked cistern kiosk; no clown. |
| UL-11 | The flooded drain canals | Rows 62 and 100 (the croc and its hunt): Era 2, rumour (PG-03.L1). The canals stand in Era 1 (FG-87) | The flooded canals and the tidal flap outfall; no croc. |
| UL-12 | The quarry tunnels (the Cave Emirate's) | Row 43: Era 1; the Cave Emirate row 83, Era 1 | The quarry, its adits and galleries, held by the Cave Emirate (row 83, Era 1). |
| UL-13 | The cross-street smuggling tunnels | Row 71 (the loop): Era 2. The tunnels stand in Era 1 (FG-67; row 60) | The tunnels as world (row 60); the loop (row 71) is not on the Era 1 map. |
| UL-14 | The pneumatic tube (Bates pavilion to the Velvet Bunker) | Rows 16 and 123: Era 2 (capsules, booths, trapdoors). Era 1: a utility right-of-way with "Bates Fibre" manholes, vent stacks and huts (MI-015) | A straight line of "Bates Fibre" manhole covers, vent stacks and five squat utility huts; no capsules, booths or trapdoors. |
| UL-15 | The Velvet Bunker | Rows 47 and 123: Era 2. Nothing of it shows on the Era 1 map | Nothing. |
| UL-16 | The Crater Graboids' ground | Rows 48 and 105: Era 2, rumour (PG-03.L8); Bunker Zero Crater row 121, Era 2. The craters stand in Era 1 (row 43) | Nothing below ground; the crater field shows as surface (row 43). |
| UL-17 | The Central Reserve vaults | Row 13: Era 1. Project TOMORROW's vault-door part (MG-159, row 122) is Era 2 | The vaults, with the Reserve's lifts and ramp (row 13). |
| UL-18 | The Diamond District vaults | Row 81: Era 1 | The vaults under the exchange (row 81). |
| UL-19 | The precursor and catalyst vaults | Row 129: Era 1 ("World. No item uses them") | The vaults and their bonded ramp (row 129, world). |
| UL-20 | The river tunnel (finished six years, never opened) | Era 1: the finished, unopened tunnel stands closed, lit and signed (FG-30); M-C1R-04 drives through it (MS-104) | The finished tunnel, gated and closed at both portals (FG-30). |
| UL-21 | The salt mine | Both eras (MI-084): Era 1 world (mothballed); Era 2 the invitational and dark race. Row 60 for the depth | The mothballed mine: headframe, cage and shaft house. |
| UL-22 | The seabed (MA-26) and the harbour floor | Row 60: Era 1 and 2 (the seabed is world; what lives there is Era 2). The harbour mud and pier stand in Era 1 (FG-74) | The seabed as world. |
| UL-23 | Atlantis and Barnacle Davey's galleon (reserved seabed site) | Rows 63 and 109: Era 2. Nothing shows in Era 1 | Nothing. |
| UL-24 | The Trench and the Maelstrom | Row 36: Era 2 (the monsters; rumour, PG-03.L5); the Trench and the Maelstrom stand in Era 1 (FG-87) | The Trench and the Maelstrom as places; no monsters. |
| UL-25 | The Prism Lights: the buried street of the nine blocks | Both eras (MI-147): world; Era 2 finds count to collections | The prism grids in the pavement and the buried street. |
| UL-26 | The Hum: the steam pumping engine | Both eras (MI-195): world | The steam vents and the hum. |
| UL-27 | The Lost River | Both eras (MI-190): world | The spring grate, the culvert and the outfall. |
| UL-28 | The Mechanics' Institute's flooded sub-basement | Both eras (MI-132): world; Era 2 schematics | The flooded sub-basement. |
| UL-29 | Live subway Line 1 (reserved corridor for Gate 16) | No 19.4 row for the live subway; stations Era 1 world (Gate 16 rules) | Line 1 and its stations, as Gate 16 rules. |
| UL-30 | The Alibi Below (closed station on Line 1) | As MG-243: the building is Era 1 world (a closed station), the guild Era 2 | A closed station on Line 1; the guild's hotel is Era 2. |
| UL-31 | The sinkhole void and the federal listening post | Era 1: grounded subsidence only ("Road Settling"); Era 2: the avenue collapses (MI-023). The listening post is grounded and hidden in Era 1 | Only subsidence: the crack and the "Road Settling" sign (MI-023). The listening post is hidden world. |
| UL-32 | Corridor storm drains, the compound's drain and the bluff outfall | Era 1 world; row 136 (the Depot Rip) not used by the story | The drains, the sump and the cliff outfall. |
| UL-33 | Cellars and drains under the head of the docks | Era 1 world | Cellars and drains. |
| UL-34 | Little Italy's cellar layer and Prohibition passages | Era 1 world | Cellars and passages. |
| UL-35 | Sub-Pen 09 | Row 33: Era 1 and 2 (the drydock is world; its core is Project TOMORROW's, Era 2) | Sub-Pen 09's drydock (row 33); its core is Era 2. |
| UL-36 | The Eclipse's submarine pen (working assumption, OQ-63) | Row 75: Era 1 (the Cártel del Eclipse and its submarines) | The covered pen (row 75). |
| UL-37 | Nereid Station's moon pool | Both eras (MI-108) | The moon pool. |
| UL-38 | The tunnel under the Supermax wall | Era 1 (story place) | The tunnel (a story place). |
| UL-39 | Rookwood's guano cave | Row 146: Era 2 (not on the Era 1 map; Gate 9 rules what stands) | Nothing (row 146). |
| UL-40 | The Continuity Doomsday Bunker | Row 23: Era 1 | The bunker's blast-door ramp (row 23). |
| UL-41 | The sea pens | Row 100 (the fighting pits): Era 2, parked. In Era 1 only the three caves show, gated and private, a smugglers' cove rumour (MI-007); the cage dock, lift, arena and ballroom are Era 2 | The three caves only, gated and private. |
| UL-42 | The coastal batteries' magazines and hoists | Both eras (MI-133): Era 1 concrete ruins; Era 2 schematics | The batteries as concrete ruins. |
| UL-43 | The Tide Dojo's sea cave | Both eras (MI-151) | The cave. |
| UL-44 | The forty sealed fallout shelters | Both eras (MI-126): Era 1 world | The yellow signs and the sealed shelters. |
| UL-45 | The Lost Lode | Both eras (MI-174): the ore Era 1, a staked claim Era 2 | The adit, and gold in the creek below it. |
| UL-46 | The drowned town | Both eras (MI-169) | The drowned town; its steeple breaks the surface in drought years. |
| UL-47 | The Broken Arrow's casing under the tarn | Both eras (MI-171); the casing as a trophy Era 2; MD-13 | The casing under the tarn (MD-13). |
| UL-48 | The insurance lake's cars | Both eras (MI-143) | The cars on the benches. |
| UL-49 | The follies' underground pieces (tunnel to nowhere, shell grotto, tycoon's tomb) | Both eras (MI-185) | As MI-185 (both eras), when the area gates site them. |
| UL-50 | The getaway cars (walled up, buried or sunk) | Both eras (MI-175) | As MI-175 (both eras), when the area gates site them. |
| UL-51 | Disco Coral's flooded studio basement | Both eras (MI-152) | As MI-152 (both eras), when Gate 40 sites it. |
| UL-52 | The wreck field and the sunken strongroom | Era 1: grounded wrecks only (MI-082 Fix); Era 2 contents | Grounded wrecks only. |
| UL-53 | Other seabed finds | Both eras unless the idea says Era 2 | The finds, as each idea says; MI-199's register is there but needs an Era 2 sub to reach. |
| UL-54 | Where the Good Standing sank | Only after the ship sinks in the story (MS-008), so the wreck is never on the Era 1 map | Nothing: the ship has not sunk. |
| UL-55 | Landfill cell 9 (fill, not a void) | Both eras (MI-138) | The landfill cell. |
| UL-56 | The genetics lab under the fake boulder | Row 42: Era 2, rumour (PG-03.L8). Nothing shows in Era 1 | Nothing. The boulder, its hatch and the lab are row 42's, an Era 2 rumour (PG-03.L8). |
| UL-57 | The Iron Cradle's oldest foundry pit | Row 122: Era 2 (the Tomorrow-Man Mk. 0). The pit stands in Era 1 (FG-96, the map's reading) | The pit in the oldest foundry, as world (FG-96); no mech (row 122 is Era 2). |
| UL-58 | MS-069's garage, P1 to P3 | No row: a story place (MS-069; M-C1D-19, M-C1D-21), Era 1 world | The garage, P1 to P3, as world (a story place, MS-069). |

**Nothing above the Era 1 line shows on the Era 1 map.** These layers show nothing at all in Era 1: UL-03, UL-05, UL-15, UL-16, UL-23, UL-39, UL-54, UL-56. In the others, the Era 1 map shows only the world items in the last column; their Era 2 contents (the Toads and the Sensei, the croc, the clown, the robot fights, the capsules, the guild's hotel, the pens, the sinkhole's collapse) are not on it. The drawing in section 2 shows both eras, because it is a layer drawing, not the Era 1 map; its legend says which layers do not show in Era 1.

## 9. Checks

### 9.1 Acceptance (1) to (5)

| Criterion | Result | Sections |
| --- | --- | --- |
| (1) Every underground or underwater GDD and story item has a layer. | Holds. Version 2 widened the scan (attempt 1 R-1): section 9.2 runs every one of the 535 FG, MG and MS rows of Gates 1 to 3 against version 1's words and the wider list the critic asked for (below, pit, hatch, garage, lab, deep, floor, basement, cellar, underground, beneath, buried, sunken, shaft, well, crypt, vault, dive, wreck), and every hit was read by hand. 203 rows match a word or are cited by a layer; 86 of them are held by one or more layers, and the other 117 match a word but name nothing below the ground or under water, each with its reason. The read found three places below the ground with no layer in version 1, and each has one now: MG-046's genetics lab under MI-019's boulder (UL-56), the Iron Cradle's oldest foundry pit of FG-96 and MG-157 (UL-57) and MS-069's garage P3 (UL-58). Every adopted idea with a site below the ground or under water has a layer, or is listed with the gate that places it (section 9.4). | 3, 9.2, 9.4 |
| (2) Depths do not collide. | Holds. 49 pairs of parts of different layers come within 5 m in plan; 28 are declared joins and the other 21 are clear by 6.1 m or more of ground, so none collides. The tube passes 28.8 m or more under Line 1, 252 m in plan from the Central Reserve vaults and 1.82 km from the river tunnel; the river tunnel has 3.0 m of ground over its roof under the river; every layer that lies over the mine is 194.8 m or more above its roof, and none comes within 46 m of its shafts. | 4.2 to 4.6 |
| (3) Entrances sit in the right areas. | Holds. All 115 entrances (75 in section 3 and the 40 shelter doors of appendix B) lie in the area they belong to, tested by script. The L1 door is in the Hood on the Crown's ground (MA-02, FG-58), the exit's brownstone in Old Downtown (MA-01), the tube's trapdoors in New Downtown (MA-03) and the Velvet Bunker in Sector 51 (MA-20). | 5.3 |
| (4) Era of each layer's contents per DOC-04 19.4. | Holds. Section 8 gives every one of the 58 layers its DOC-04 19.4 row and era as Gate 2 carries them, or the era of its adopted idea, and what the Era 1 map shows. Eight layers show nothing in Era 1 (UL-03, UL-05, UL-15, UL-16, UL-23, UL-39, UL-54, UL-56), and no Era 2 content shows on the Era 1 map. | 8 |
| (5) The M-C3-02 exit holds (FG-116). | Holds. From the brownstone's back room (MP-010, in Old Downtown) a cellar stair drops 12 m into the brick catacombs (UL-09); the way runs 340 m along the galleries and out along a flood tube (UL-08) for 1,552 m to its outfall on the river bank. It never joins the old line, its station or the reserved volume, and comes no nearer to them than 670 m. | 7 |

### 9.2 Coverage of Gates 1 to 3

The scan (`doc8_w4.py`, which `cover8.py` first ran) reads every FG row of Gate 1, MG row of Gate 2 and MS row of Gate 3, 535 rows in all, and lists each row whose text has one of the search words, and every row a layer cites. The words are version 1's (the brief's tunnel, sewer, subway, station, vault, bunker, catacomb, drain, mine, cave, cellar, pipe, tube, seabed, wreck, sub, Graboid, crater, portal, with underground, underwater, buried, beneath, sunken, basement, submarine, Sub-Pen, trench and abyss) and, from version 2, the wider list of attempt 1 (below, pit, hatch, garage, lab, deep, floor, basement, cellar, underground, beneath, buried, sunken, shaft, well, crypt, vault, dive, wreck, each with its plural; laboratory). The wider list adds 93 rows that version 1's words did not catch. Every hit was read by hand. A row is held when a layer's block in section 3.2 cites it. The words each row matched are given, so the list can be run again.

**86 rows are held:**

| Row | What | Words matched | Held by |
| --- | --- | --- | --- |
| FG-03 | Surface and non-surface layers both exist | abyss, sewer, tunnel | UL-06, UL-22 |
| FG-12 | The Hood lies inside Old Downtown | none (cited) | UL-02 |
| FG-18 | The Powderkeg Quarter is an avenue between the garment and diamond districts, the Chosen Ones (...) | cave | UL-13 |
| FG-24 | The Trench lies offshore, over three thousand metres deep, outside the city's waters; the ship (...) | deep, station, trench | UL-24, UL-52, UL-53, UL-54 |
| FG-30 | A river with a road tunnel under it, finished six years ago and never opened; the Mayor calls (...) | tunnel | UL-20 |
| FG-35 | The mountain road has a last hairpin with a rail; a payphone and Bernie's motel stand at its (...) | below | UL-14 |
| FG-40 | The Cliffs hold walled coastal compounds with private forests, helipads, radar domes and (...) | bunker, lab | UL-40 |
| FG-42 | The Central Reserve vaults are under New Downtown | vault | UL-07, UL-13, UL-17 |
| FG-43 | Bates's headquarters tower stands behind the Foundation's pavilion in New Downtown; its lifts (...) | floor, vault | UL-14 |
| FG-47 | A bonded tea godown on Chinatown's canyon floor, where the road climbs to Little Okinawa's (...) | floor | UL-46 |
| FG-51 | The bricked-up subway station on the old line under Old Downtown, its steel street door on the (...) | portal, station, subway | UL-01, UL-02, UL-03, UL-25, UL-27, UL-28, UL-29 |
| FG-56 | Pier 7, the naval piers, fish markets, cranes and Sub-Pen 09 are on the docks | sub | UL-35 |
| FG-58 | The Hood holds the Crown's corners, C-Note's old block and its trap house | none (cited) | UL-02, UL-25 |
| FG-62 | Sector 51's quarry tunnels are the Cave Emirate's | cave, tunnel | UL-12 |
| FG-67 | Underground layers under the streets | beneath, catacomb, tube, tunnel, underground | UL-09, UL-13, UL-27 |
| FG-68 | The Bolt Club (robot fights only; formerly the Fist Club) is in a buried 1892 commuter train (...) | beneath, buried, station, subway, sunken | UL-04, UL-05 |
| FG-70 | Under Sector 51: the Velvet Bunker, the Graboids; a pneumatic tube runs from trapdoors at the (...) | beneath, bunker, crater, graboid, tube | UL-14, UL-15, UL-16, UL-29 |
| FG-71 | Bates's R&D compound is reached through storm drains | drain, underground | UL-32 |
| FG-73 | Faction strongholds the GDD places | cave, lab, tunnel | UL-12 |
| FG-74 | The harbour pier, the slipway and the bay's depth and floor | deep, floor | UL-22 |
| FG-75 | The seabed: Atlantis and the galleon side by side | seabed, sunken | UL-23 |
| FG-80 | Supermax Island has rocks below its ferry dock and a sea gate in its wall | below | UL-38 |
| FG-87 | Water and terrain the GDD names | deep, drain, lab, trench | UL-11, UL-24 |
| FG-95 | The seabed is abyssal, high-pressure, reached by diving suits and mini-subs | abyss, diving, seabed | UL-22, UL-24, UL-52, UL-53, UL-54 |
| FG-96 | The Iron Cradle has an oldest foundry pit | deep, pit | UL-57 |
| FG-109 | The harbour bottom has wrecks and shoals as well as the bar | well, wreck | UL-22 |
| FG-114 | More GDD places: Sector 51's craters and radar domes; the hunt grounds of the drains, belfries (...) | crater, drain, pits, sewer | UL-06, UL-10, UL-16, UL-41 |
| FG-116 | The M-C3-02 exit: from a brownstone's back room in Old Downtown, down a cellar stair into the (...) | catacomb, cellar, subway, tube, tunnel | UL-08, UL-09, UL-25, UL-26, UL-27, UL-28, UL-30 |
| FG-121 | The war stock in the seal sites lies in the district where each house's ground lies | none (cited) | UL-02 |
| FG-122 | Small harbour and street facts the story fixes | deep, station | UL-38 |
| FG-123 | Behind the L2 seal on Floor 13 lie Gill Bates's robotics vault, everything he built above the (...) | floor, vault | UL-19 |
| MG-007 | Supermax Island, Cellblock Zero, and its National Guard and prison defences | below | UL-38 |
| MG-012 | The bricked-up subway DARPA Portal Ring | portal, subway | UL-01, UL-03 |
| MG-017 | The Central Reserve mega-vaults | below, underground, vault | UL-17 |
| MG-020 | The Bates Foundation & Cash-Prize Pavilion and its plaza, with the 24/7 Brain-Link volunteer (...) | tube | UL-14 |
| MG-027 | The Continuity Doomsday Bunker | bunker, underground | UL-40 |
| MG-029 | Rookwood Manor, Corbin Rook's estate "blanketed in 10,000 screaming crows", with his walk-in (...) | none (cited) | UL-39 |
| MG-038 | Sub-Pen 09 drydock and its naval fission core | sub, submarine | UL-35 |
| MG-040 | The Megalodon's and the Movie Kraken's grounds: the Deep Trench and the Maelstrom | below, deep, trench | UL-24 |
| MG-046 | The fake-boulder genetics hatch | below, hatch, lab | UL-56 |
| MG-048 | Sector 51 Outskirts: scorched blast craters, radar domes, limestone quarry tunnels, arid (...) | crater, tunnel | UL-12 |
| MG-049 | The limestone quarry tunnels (the Cave Emirate's) | below, cave, pit, tunnel | UL-12 |
| MG-053 | The Velvet Bunker: Citizen Strike's underground stadium, with its mainstage, VIP skyboxes (...) | below, bunker, underground | UL-15 |
| MG-054 | The Crater Graboids' ground | crater, graboid | UL-16 |
| MG-058 | The Bolt Club (robot fights only, D-80; name open, MC-05): a buried 1892 commuter train under (...) | buried, station, subway, sunken | UL-05 |
| MG-059 | Sunken Station Zero itself | station, sunken, underground | UL-04 |
| MG-070 | Subterranean brick catacombs and bank flood-tubes beneath the streets | beneath, catacomb, tube, tunnel | UL-07, UL-08, UL-09 |
| MG-071 | The high-pressure abyssal seabed, reached by diving suits and mini-subs | abyss, deep, diving, seabed | UL-22 |
| MG-072 | The Main Sewer Sanctum of the Teenage Mutant Toads and the Plague Sensei (...) | sewer, underground | UL-06 |
| MG-073 | The Flooded Drain Canals of the 35-ft Albino Sewer Croc | drain, sewer, tunnel | UL-11 |
| MG-074 | "100% Unenterable" crystal-domed Atlantis | hatch, seabed | UL-23 |
| MG-075 | Barnacle Davey's sunken pirate galleon "right next door", and the seabed dice-and-cutlass duel (...) | seabed, sunken, wreck | UL-23 |
| MG-087 | The Powderkeg's loop: cross-street smuggling tunnels under rival neighbours, RC car trap (...) | below, tunnel | UL-13 |
| MG-095 | Cártel del Eclipse: Latin Town narco-emperors, armoured convoys, submarines, diplomatic (...) | submarine | UL-36 |
| MG-100 | The Chosen Ones: Diamond District heavies, armoured Matzah vans, uncut diamonds and vault (...) | vault | UL-18 |
| MG-103 | The Cave Emirate: quarry-tunnel insurgents with camcorder studios | cave, tunnel | UL-12 |
| MG-120 | Old Downtown Drains: the Evil Killer Clown "Penny-Dreadful" (storm-grate ambushes, a cistern) | drain | UL-10 |
| MG-125 | The Billionaire Cliffs fighting pits (live capture "yields triple cash") | pits | UL-41 |
| MG-139 | Sneaker sources: Concrete Jam finals or a Sector 51 heist (Space Force Ones); stripping a Rich (...) | floor | UL-22 |
| MG-141 | Rookwood Manor's guano cave (trespassing triggers "instant Tier-6 indoors") | cave, underground | UL-39 |
| MG-156 | Cradle Carnage arena 4: Bunker Zero Crater (...) | bunker, crater, graboid | UL-16 |
| MG-157 | Project TOMORROW: the Tomorrow-Man Mk. 0 in "The Iron Cradle's oldest foundry pit", and the (...) | deep, pit | UL-57 |
| MG-159 | Project TOMORROW part sites "across all eight districts": Naval Destroyer Bow Steel, Central (...) | bunker, deep, trench, vault | UL-17, UL-24 |
| MG-160 | The harbour pier; the slipway the mech wades down; "chest-deep bay waves"; the "harbor mud" a (...) | deep, floor | UL-22 |
| MG-162 | Citizen Strike's 90-mph pneumatic tube, from trapdoors at the Pavilion, "rocketing under (...)" | bunker, tube | UL-14 |
| MG-173 | Pharma-grade precursor and catalyst vaults | vault | UL-19 |
| MG-182 | The Bates Depot Rip, Part II: the "locked R&D chemical compound", entered "through underground (...)" | drain, underground | UL-32 |
| MG-212 | C.5 Bolt Club additions: the pilot's booth in the next car; bots built "at a Large base's bot (...)" | pit | UL-05 |
| MG-232 | C.10 Servo Saints (robot fights; "A workshop church of servos") | station, sunken | UL-04 |
| MG-238 | C.10 Fathom & Co. (...) | floor, sub | UL-37 |
| MG-243 | C.12 The Alibi Gothic: "The original 1920s flagship: soot-black stone, gargoyles, a speakeasy (...)" | basement, floor, floors, garage, vault | UL-30 |
| MG-251 | C.12 The Alibi Below (...) | below, sewer, station, subway, underground | UL-30 |
| MG-256 | C.14 the Megalodon "breaching in the harbour beside the container cranes and the naval piers" (...) | deep, trench | UL-24 |
| MS-006 | The tunnel under the wall, out to the rocks below the ferry dock | below, drain, tunnel | UL-38 |
| MS-008 | The ship (the MY Good Standing): Thayer's aircraft-carrier-size yacht holding station over the (...) | station, trench, vault | UL-54 |
| MS-009 | The ship's vault deck and every door | vault | UL-54 |
| MS-010 | The Trench and the open sea of the battle | submarine, trench | UL-24, UL-54 |
| MS-011 | The harbour mouth: the bar, the breakwater, the pilots' station at the breakwater's end, and (...) | station, wreck | UL-22 |
| MS-033 | The Eclipse's submarine pen | sub, submarine | UL-36 |
| MS-046 | The street under the Gothic towers; a brownstone's back room; the cellar stair to the brick (...) | below, catacomb, cellar, subway, tube | UL-08, UL-09 |
| MS-048 | The bricked-up subway station on the old line under Old Downtown (the L1 seal), with its steel (...) | below, portal, station, subway | UL-01, UL-02 |
| MS-064 | The Central Reserve vaults under New Downtown | below, vault | UL-17 |
| MS-069 | The concierge-medicine company's glass tower: its floor, the glass conference room, the window (...) | floor, floors, garage | UL-58 |
| MS-104 | The closed river tunnel (and the ribbon cut the next morning) | garage, tunnel | UL-20 |
| MS-113 | The quarry tunnels (the Cave Emirate's), and the quarry contract against the Diamond District | cave, tunnel | UL-12 |
| MS-135 | The robot fight club (the Fist Club, robot fights only) under Sunken Station Zero | buried, station, sunken | UL-04, UL-05 |

**117 rows match a search word but hold nothing below the ground or under water:**

| Row | What | Words matched | Why it has no layer |
| --- | --- | --- | --- |
| FG-02 | Every crossing between areas is a sharp contrast | tunnel | A rule for crossings between areas ("every bridge and tunnel crossing"), Gate 15's. The one tunnel crossing drawn here, the river tunnel (UL-20), keeps it. |
| FG-06 | The Cliffs are "the hill"; the city below it is "the flats" | below | A figure of speech: the Cliffs are "the hill" and the city below it is "the flats". Nothing below the ground. |
| FG-10 | The Abandoned Garage stands where Old Downtown, New Downtown and the Iron (...) | garage | The Abandoned Garage is a building at street level where three districts meet (Gate 22). |
| FG-19 | The Trailer Park lies deep in the Overgrown Reserve | deep | "Deep" means far into the Reserve; the Trailer Park is at the surface (Gate 54). |
| FG-22 | Supermax Island is offshore, reached by the prison ferry; the GDD puts it in (...) | trench | Supermax Island and its ferry; "Trench" is the district's name (Docks & Trench). The island's tunnel is UL-38 (MS-006). |
| FG-36 | The racing crews meet on the mountain; a garage stands "on the edge of the (...)" | garage | The racers' garage is a building at street level on the mountain district's edge (MS-148; Gate 56). |
| FG-41 | The closed cliffside tech lab carries the L3 seal on its gate, passed on the (...) | lab | The closed cliffside tech lab is a compound at the surface; the L3 seal is on its gate (Gate 33). |
| FG-45 | The Peninsula Club is a tower of at least forty floors with a car elevator, in (...) | floors | The Peninsula Club's forty floors and its car elevator are above the street (Gate 27). |
| FG-49 | Pops's garage is on Kuro-Kai ground | garage | Pops's garage is a building at street level on Kuro-Kai ground (MS-088; Gate 36). |
| FG-55 | The Bratva's harbour office is up iron stairs on the first floor of an old (...) | floor | The Bratva's harbour office is on the first floor of a shed, over the quay (Gates 44 to 46). |
| FG-65 | The Iron Cradle's vertical fabric | sunken | The Iron Cradle's "sunken cobblestone viaducts" are cuts below the street but open to the sky: surface fabric for Gate 48. |
| FG-69 | The Smelter Pit is inside Boiler 4; a playable 100-ft freeway crane is in the (...) | pit | The Smelter Pit is a robot arena inside Boiler 4, a building at the surface (Gates 49 and 70); "pit" is its name. |
| FG-78 | The ship is the size of an aircraft carrier; Thayer leaves it by helicopter | station, trench | The ship on the surface and its helicopter. The wreck after it sinks is UL-54. |
| FG-79 | The harbour pilots' station is at the end of the breakwater; the bar at the (...) | station | The pilots' station on the breakwater: a surface building (Gate 17). |
| FG-90 | The prison ferry lands in the city at the Docks, where Thayer waits on the dock (...) | trench | The prison ferry's landing at the Docks: surface (Gate 17). "Trench" is the district's name. |
| FG-93 | The Trailer Park lies deep in the "Central Park woods" | deep, pits | The Trailer Park's mud pits are at the surface, "deep" in the woods (Gate 54). |
| FG-97 | Canon has eight districts, each with one seal, and names their members | trench | "Trench" is the district's name (Docks & Trench): a list of districts and seals, not a place below ground. |
| FG-98 | The final race: Lev waits at a start line up the mountain road; it is the same (...) | below | "Below the road" is the slope under the mountain road where Lev's car lies: surface (Gate 56). |
| FG-100 | Little Italy holds the harbour: tugs, pilots, cranes and union crews; the (...) | station | Little Italy's pilots' station: surface. |
| FG-107 | The harbour master's office is in the old customs house at the head of the (...) | below | The harbour master's office looks over the yard below his window: surface (Gates 44 to 46). |
| FG-118 | The LARPers' way in: through the Reserve's park gates into the redwoods' fog (...) | pits | The LARPers' way in runs down through the Trailer Park's mud pits, at the surface (Gates 54 and 55). |
| MG-001 | The crew's back-room safe (...) | garage | The crew's safe stands in the bases and the Abandoned Garage, at street level. |
| MG-002 | The Abandoned Garage HQ, with a physical safe and a vehicle chop-shop bay | garage | The Abandoned Garage HQ is a building at street level (FG-10). |
| MG-004 | Act 1 robbery targets: boutiques, trucks, trap houses; the Kingpin's "indie (...)" | labs | Small drug labs in buildings at street level (row 6, not used). |
| MG-006 | The Mission Designed to Fail's "multi-level boss arena" | garage | Not used; if it is ever built, it is the Garage (MG-002), a building at street level. |
| MG-014 | New Downtown's elevated monorails | station | The elevated monorail and its stations: above the street (Gate 16). |
| MG-019 | The Peninsula Club assassin hotel | floors | The Peninsula Club tower's floors are above the street (FG-45). |
| MG-021 | Purchasable supertower penthouses and the High-Rise "Hall of Exploits" (...) | floor, floors, hatches | The penthouses, their floors and their glass drop-hatches are at the tops of towers. |
| MG-022 | The unlisted Floor 13 robotics vault | floor, vault | The Floor 13 robotics vault is a floor of the Bates tower, above the street (FG-43, FG-123). |
| MG-026 | The Tony Stark-parody cliffside tech lab (stealable prototype gear) | lab | The cliffside tech lab is a compound on the cliff, at the surface (FG-41; Gate 33). |
| MG-036 | Docks & Trench: rusted container cranes, fish markets, "Naval destroyer piers (...)" | deep, trench | Docks district fabric; the naval piers drop into deep water at the surface (the drowned canyon is Gate 6's, MI-083). |
| MG-041 | Overgrown Reserve: manicured park gates "giving way 200 yards in to dense (...)" | deep | The Reserve's "deep redwood switchbacks" are roads at the surface (Gate 53). |
| MG-042 | The LARPers' sheet-metal castle | pits | The castle and the mud pits on the way to it are at the surface (Gate 55). |
| MG-050 | The 4th Reich Bell-UFO crater (and its Wunderwaffe Bell isotope core site) | crater | An open impact crater on the test range (MI-051: 250 m across and 30 m deep, open to the sky), Gate 58's. Nothing of it lies below the ground. |
| MG-052 | The Lab Coat Cabal's condemned observatory | lab | The Lab Coat Cabal's condemned observatory is a building at the surface (Gate 58). |
| MG-056 | The Iron Cradle: 1880s brick tenements, active blast foundries, 80-foot car (...) | sunken | Iron Cradle district fabric: its sunken viaducts are open cuts (as FG-65). |
| MG-057 | The Cradle Death Race street circuits: pneumatic sirens, viaduct blast doors (...) | wreck | The Death Race street circuits are on the surface (Gate 69); the word matched is "wrecking balls". |
| MG-060 | The Smelter Pit Robot Arena inside Boiler #4: mech builds, on-foot cybernetic (...) | pit | The Smelter Pit Robot Arena is inside Boiler 4, a building at the surface (Gates 49 and 70); "pit" is its name. |
| MG-061 | "Constitutional Joe's" Frankenstein Chop Shops and the Iron Cradle weld bays | garages | The chop shops and weld bays are garages at street level (Gate 49). |
| MG-086 | The Powderkeg Quarter: a "Bullet-chewed avenue splitting The Chosenites (...)" | cave | The Powderkeg avenue is on the surface; the tunnels under it are UL-13 (MG-087, FG-67). "Cave" is the Cave Emirate's name. |
| MG-088 | The Makeshift Trailer Park: squatted double-wides, blue tarps, mud pits, "deep (...)" | deep, pits | The Trailer Park's mud pits are at the surface (Gate 54). |
| MG-098 | The 4th Reich Chrononauts, who drop out of portals in the bronze Die Glocke (...) | portal | The Chrononauts' "portals" are in the Bell UFO at the open crater (MG-050), not under the ground. |
| MG-101 | The Black Cats: "locking down avenues from tenement rooftops"; neighbourhood (...) | vault | The Black Cats' neighbourhood cash vaults are rooms in buildings at street level (Gate 75), not a layer, as MF-140's shop vault. |
| MG-104 | The Lab Coat Cabal: freeze-rays and armoured chimps "from a condemned (...)" | lab | The Lab Coat Cabal works from a condemned observatory at the surface (MG-052). |
| MG-106 | The Copper Tweakers: chasing cars with stolen AC units, "sawing live grid (...)" | station | Substations and transformer yards at the surface (Gate 14). |
| MG-111 | The highway battle crews: 2 Fast 2 Familia (harpooning moving 18-wheelers) (...) | vault, wreck | Highway crews; the words matched are "Wreckers" and "median-vaulting". Surface routes. |
| MG-127 | Live monsters chained "inside their own Garage/Penthouse compound to maul (...)" | garage | The monsters are chained in a base's Garage or Penthouse compound, at street level or above. |
| MG-129 | Squirrel wingsuits threading skyscrapers, and the penthouse glass drop-hatches (...) | hatches | The penthouse glass drop-hatches are at the tops of towers. |
| MG-133 | Ripperdoc chrome at "underground clinics"; back-alley clinics that treat (...) | sub, underground | "Underground clinics" means unlicensed back-alley clinics at street level (Gate 75), not clinics below the ground. |
| MG-137 | The illuminated floor-to-ceiling Sneaker Wall inside player penthouses | floor | The Sneaker Wall is inside penthouses, above the street. |
| MG-144 | Universal Gang Representation: "every gang in Fortuna Bay fields an official (...)" | sub | A rule for sub-games; no place. |
| MG-146 | El Barrio (beside Latin Town), with its drag avenue (...) | hatches | The Barrio Primer Kings' drag hatches are cars on a drag avenue at the surface (Gate 42). |
| MG-147 | Tuner garages (a Welcher is locked out of "every tuner garage") and the Iron (...) | garage, garages | Tuner garages and a cheap-car lot at street level. |
| MG-152 | Midget Darts: "Hosted in New Downtown penthouses and gritty Iron Cradle dive (...)" | dive, sub | Penthouses and dive bars, above the street; "sub" is "sub-games". |
| MG-155 | Cradle Carnage arena 3: Pier 13 Container Graveyard (...) | deep | An arena on a container pier over deep harbour water, at the surface (Gate 70). The harbour floor under it is UL-22. |
| MG-158 | Reactor core site: the Sector 51 Breeder Lab (DARPA core) | crater, lab, sub | The Breeder Lab is a compound at the surface (Gate 58). The other core sites it names are Sub-Pen 09 (UL-35) and the open crater (MG-050). |
| MG-161 | The rival gangs' heavy armour (...) | floor | Vehicles. "Floor-13" names the Bates tower's Floor 13, above the street (FG-123). |
| MG-163 | Citizen Strike arena: the MY Sovereign, a 600-ft mega-yacht (...) | station | The MY Sovereign's station on open water (Gate 61): surface. |
| MG-165 | Citizen Strike arena: Boneyard 141, "Sawed-off Boeing 747 tubes laid across (...)" | tube | Boneyard 141's airliner fuselage "tubes" lie on the ground: surface. |
| MG-167 | Citizen Strike arena: Atom-Ville '58, "Two pastel 1950s test houses facing (...)" | crater | Atom-Ville '58's test houses stand in an open blast crater at the surface (Gate 58). |
| MG-168 | The Root Key's "Mandatory Lifetime Internships": Latin Town coke labs, Trailer (...) | labs | Labs, stills and mills in buildings at street level. |
| MG-174 | Bates's locked R&D cleanrooms, where Bates Juice is engineered | floor, floors | The cleanrooms are behind the L2 seal on Floor 13 of the Bates tower, above the street (FG-123). |
| MG-177 | The R-800 reveal in the endgame siege, and the Dead-Man's Switch "unsealing (...)" | vault | No place: the R-800 reveal and the Dead-Man's Switch that unseals "every black-site vault" are endgame staging from row 134, which is not used (the reveal is to be written new, D-53). |
| MG-179 | Tomy's rusted double-wide and the trailer cook lab | lab | The cook lab is a trailer in the Trailer Park, at the surface. |
| MG-185 | Training Day: the 5:00 AM burn pile in the Iron Cradle, the Old Downtown (...) | basement | The fake-bust basement is the cellar of a building (Zone 0), placed with its building in MA-15 or MA-01 (Gates 23, 51); row 136 is not used by the story. |
| MG-195 | Beats 11 and 12: the daughter's hospital, with its pediatric floor, service (...) | floor | The hospital's floors are above the street. |
| MG-198 | C.1 Pimp Empire home: the Hood's Hop Strip (MI-039), with its corners and "the (...)" | floor | The throne room is on the 16th floor, above the street. |
| MG-205 | C.3 Small plots: "A house, row house, trailer or corner unit", with a stash (...) | floor | The stash under the floor is inside a house on a small plot: part of its building (Zone 0, section 9.8). |
| MG-207 | C.3 Large plots: "A warehouse, compound or small camp: dockside warehouse (...)" | floor, lab | The large plots' lab floors and bot workshops are inside base buildings at the surface. |
| MG-208 | C.3 Skyscraper plots: a whole tower of 20 to 40 floors, with the top floor (...) | floor, floors, garage, hatch, lab, vault | Skyscraper plots: their vault floors are floors of towers above the street (Gate 76). |
| MG-209 | C.3 base rules: raid entries (...) | garage | A base's garage ramp is part of its building; a base garage deeper than 6 m would be a layer under section 9.8's rule. |
| MG-215 | C.7 Vehicle Certifications: a dealer and a collection point for every ladder. (...) | sub, submarine | The sub dock is a marina berth at the surface (MA-10; Gates 17 and 41). Submarines are Gate 4's vehicles (VT-31). |
| MG-218 | C.8 dance competitions ("Shoes ... and outfits for the competitions") | floors | Competition floors in venues at street level. |
| MG-225 | C.10 Gold Rim Kings (lowriders and muscle; "a hydraulics test pit in the floor") | floor, pit | The hydraulics test pit is a pit in a shop's floor, part of its building (Zone 0, section 9.8; Gate 25). |
| MG-229 | C.10 Mud Pope Outfitters (...) | pit | The mud-pit showroom is in a barn, at the surface. |
| MG-231 | C.10 Strike Lab (bowling and darts; a pro shop with "a lane to test on") | lab | Strike Lab is a bowling pro shop at street level; "lab" is its name. |
| MG-233 | C.10 Slag Bros Armoury (...) | floor | The Slag Bros' foundry-floor showroom is at street level (Gate 49). |
| MG-235 | C.10 Shisa Martial Supply (dojos; "Tatami floor, a wall of gloves and belts") | floor | The tatami floor is inside a shop at street level. |
| MG-242 | C.11 the racing gangs' garages (...) | garage, garages | The racing gangs' garages are at street level. |
| MG-246 | C.12 The Alibi Paradise ("a pool bar and a casino floor") | floor | The casino floor is at street level. |
| MG-247 | C.12 The Alibi Pier (...) | below | The boat dock below the lobby is at the water under a pier hotel: surface water, not a layer. |
| MG-248 | C.12 The Alibi Foundry (...) | garage | The Alibi Foundry's garage is at street level, inside an old foundry. |
| MG-253 | C.13 Store relocation: a robbed store closes with "MOVED DUE TO HIGH CRIME" and (...) | station | A rule for robbed stores; the word matched is "gas stations". |
| MG-257 | C.14 trophies: head mounts in any base; full-body mounts by base size; the (...) | floor | Trophy wall and floor space inside bases. |
| MS-004 | The Annex, the Supermax's federal wing: its block, its cells, the corridor, the (...) | pipe | The Annex's cells, with the pipes men tap on, are rooms of the prison above the ground. The tunnel under the wall is UL-38 (MS-006). |
| MS-022 | The old customs house at the head of the docks: the harbour master's office (...) | below | The fight runs in the crane yard below the office window: surface. |
| MS-024 | The end of the pier, where the old man's car goes along the harbour | station | The end of the pier past the pilots' station: surface. |
| MS-026 | The Bratva's harbour office, up iron stairs on the first floor of an old (...) | below, floor | The office is up iron stairs over the quay below it: surface. |
| MS-027 | The Volkov plant (meatpacking): the hook, the killing floor, the rails and (...) | floor | The killing floor is inside the meatpacking plant, at street level. |
| MS-030 | Little Italy's streets on Castellano ground: the wedding, the blessing, the (...) | floor | The reception's dance floor is at street level. |
| MS-044 | BlackStone's depot, where the case sits one night between the count and the (...) | vault | BlackStone's depot and its vault are a building at street level; its site is open (OQ-03). Not a layer. |
| MS-049 | Old Downtown's roofs and wires: the Rookwood Foundation gala's cash box left (...) | below | The street below the roofs: surface. |
| MS-057 | The developer's show flat and the condos on the corners; the condo towers (...) | floor | The show flat and the units are on the condo towers' upper floors. |
| MS-063 | An occupied lowrider garage, and the boulevard where the cruise comes back | floor, garage | The lowrider garage and its shop floor are at street level. |
| MS-065 | Bates's tower and the Foundation's pavilion: the plaza every New Downtown job (...) | floor | Floor 13 is a floor of the Bates tower, above the street (FG-123). The tube's trapdoors under the pavilion are UL-14. |
| MS-066 | The Peninsula Club tower: the arbitration hall with its gallery, the holdings (...) | floor, floors | The tower's floors and its car elevator are above the street (FG-45). |
| MS-067 | The Kuro-Kai tower(s): the oath room, the tower office, the boardroom, the top (...) | below, floor, floors | The tower's floors are above the street. Its car park, "very large" (a DOC-05 sample fact, pending under R-9), is not said to be below the street: Gate 28 places it, and if it lies deeper than 6 m it is a layer under section 9.8's rule. |
| MS-072 | The label's offices: the lobby and its coffee table, the conference room high (...) | floor | The label's offices are on upper floors of a tower. |
| MS-074 | The bank: First Fortuna Trust, where Paloma works: her desk and desk phone, the (...) | vault | The bank hall at street level. The "vault deck" it mentions is the ship's (MS-009), which lies in UL-54 after the ship sinks. |
| MS-076 | Hype Row: the sneaker boutique with the release-day line on the pavement, and (...) | floor | The block of shoe shops is run "like a trading floor", at street level. |
| MS-079 | The canyon-floor road where the road climbs to Little Okinawa's bluff, and the (...) | floor, well | A canyon-floor road and the tea godown on it, at the surface. |
| MS-084 | The festival: the Chinatown street, the harbour sky, the old Dragon Head's (...) | floor | The house's building is climbed floor by floor, above the street. |
| MS-087 | The pachinko parlours and the pachinko floor, with the reserved machine at the (...) | deep, floor | The pachinko floor is at street level; "ankle-deep" is the balls on it. |
| MS-088 | Pops's garage, on Kuro-Kai ground: the shop floor and bench, the bay, the lift (...) | floor, garage | Pops's garage and its shop floor are at street level. |
| MS-089 | The drift enforcers' garage | garage | The drift enforcers' garage is at street level; the captain talks from under a car. |
| MS-091 | Dulce's mansion on the edge of the Cliffs, now a boutique hotel: the front door (...) | floor | Dulce's first-floor study is above the street. |
| MS-096 | The closed cliffside tech lab, its gate carrying the L3 seal, on the Cliffs road | below, lab | The closed tech lab and the lawns below it are at the surface (Gate 33). |
| MS-098 | The Cliffs' walled compounds (...) | garages | The compounds' garages are at street level. |
| MS-109 | The LARPers' way in: the Reserve's park gates, the redwood fog, across the (...) | pits | The way in down through the mud pits is at the surface (Gates 54 and 55). |
| MS-111 | The substation (Stripped) | station | An electrical substation at the surface; its site is open (OQ-67). |
| MS-117 | The radio station (BlackStone comes there at four) | station | The radio station's studio and stairs, above the street; its site is open (OQ-60). |
| MS-120 | BlackStone's foreclosure office: floor eleven of a BlackStone tower | floor | Floor eleven of a BlackStone tower, above the street. |
| MS-122 | The hospital: the public ward, the private room on a floor the Bratva owns, and (...) | floor | The hospital's floors are above the street. |
| MS-123 | The gym floor and the room of mirrors (Alpha Swole) | floor | The gym floor is at street level. |
| MS-126 | Vance's office above a laundromat, with a brass plate (Era 2) | floor | The first-floor office is over a laundromat. |
| MS-140 | 2 Fast 2 Familia's garage, their family table, and the closed roads after six | garage | The family's racing garage is at street level. |
| MS-148 | The racer's garage "on the edge of the mountain district" | garage | The racer's garage is at street level (site open, OQ-94). |

The wider list found 93 rows that version 1's words did not: FG-06, FG-10, FG-19, FG-35, FG-36, FG-41, FG-45, FG-47, FG-49, FG-55, FG-69, FG-74, FG-80, FG-93, FG-96, FG-98, FG-107, FG-118, MG-001, MG-002, MG-004, MG-006, MG-007, MG-019, MG-021, MG-026, MG-041, MG-042, MG-046, MG-052, MG-060, MG-061, MG-088, MG-104, MG-125, MG-127, MG-129, MG-137, MG-139, MG-146, MG-147, MG-155, MG-157, MG-160, MG-161, MG-168, MG-174, MG-179, MG-195, MG-198, MG-205, MG-207, MG-209, MG-212, MG-218, MG-225, MG-229, MG-231, MG-233, MG-235, MG-242, MG-246, MG-247, MG-248, MG-257, MS-022, MS-026, MS-027, MS-030, MS-049, MS-057, MS-063, MS-065, MS-066, MS-067, MS-069, MS-072, MS-076, MS-079, MS-084, MS-087, MS-088, MS-089, MS-091, MS-096, MS-098, MS-109, MS-120, MS-122, MS-123, MS-126, MS-140, MS-148. Four of them name three places below the ground that had no layer in version 1, and each has one now: MG-046 (UL-56), FG-96 with MG-157 (UL-57) and MS-069 (UL-58). Five were held in substance by version 1's layers without being cited, and are now cited: FG-80 and MG-007 by UL-38; MG-125 by UL-41; MG-139 by UL-22; MG-212 by UL-05. Four were cited by a layer in version 1 already (FG-35, FG-47, FG-74, MG-160). The other 80 name nothing below the ground or under water, each with its reason in the table above.

### 9.3 C0 (a) to (g)

| Criterion | Result |
| --- | --- |
| (a) Every place has an ID, a grid reference and a source or a recorded decision. | Holds. 58 layers, UL-01 to UL-58, each with a source line and a status line that says what is canon, GDD, an adopted idea or a proposal. 186 parts with published vertices or a centre and radius, and 115 entrances with grid points and squares. The four layers with no drawn part (UL-22, UL-49, UL-50, UL-51) are bands or rules; section 3.2 gives their rules and the gates that place them (Gate 61 the seabed's finds, the area gates the follies and the getaway cars, Gate 40 the studio basement). The points this gate measures from are in appendix C. |
| (b) Nothing contradicts story canon, the GDD or a passed gate without a register entry. | Holds, with MC-13 (its row replaced in version 2, because the station's plan changed). The one difference from a passed gate is where Sunken Station Zero lies (Gate 7's MA-15 box and Gate 5's MA-15 row against adopted MI-036 and MI-079): MC-13, raised with Rachel as OQ-144 and decided under MD-12 (section 5.4, `mc_rows.md`). No boundary of Gate 7 and no terrain of Gate 6 moves, and no U figure of Gate 5 changes. Gate 5's MA-12 row had the mine's levels upside down; the ledger already holds that as MF-220 and this gate follows it. The canon rows hold: FG-51 (the door on the Crown's ground), FG-116 (section 7), FG-68 (the station in the Iron Cradle), FG-70 (the tube from the pavilion to under Sector 51), FG-30 (the river tunnel), FG-42, FG-62 and FG-114. |
| (c) Every GDD item carries its DOC-04 19.4 era; nothing above the Era 1 line on the Era 1 map. | Holds (section 8). The drawing in section 2 shows both eras because it is a layer drawing, and its legend marks the layers that do not show in Era 1. |
| (d) Its numbers add up. | Holds, by script: the built areas of section 5.2 add to 6.7087 km² by area and by layer (section 5.2's rows, each rounded to 0.0001 km², add to 6.7086); Gate 5's U adds to 15.00 km²; 49 pairs = 28 joins + 21 clear; 115 entrances = 75 + 40 shelter doors; 58 layers = 54 drawn + 4 not drawn, and 186 parts = 172 in ground + 14 in water; the tube's four lengths by area add to its 8,260 m; the exit's 340 m in the catacombs and 1,552 m in the flood tube add to 1,892 m; the mine's two 3.000 km² footprints add to MI-084's 6 km², which is its plan in section 5.2; and the station's cars add to 59 m (four of 14 m and three gaps of 1 m). |
| (e) Every passed gate it touches still stands; story sources at their standing revision or marked pending (R-9). | Holds. Gates 1 to 7 stand as passed: nothing here moves a boundary, a terrain feature, a place or a budget, and MC-13 records the one difference. Story facts come only through Gate 1's FG rows and Gate 3's MS rows, at the revisions those rows carry (DOS-02 r35, Inventory r321, spine r57, DOC-04 r211 and r212, DOS-01 r12). The story Claude Doc, which holds the Audit log (SRC-17), was not opened, so the standing of each source is as Gates 1 and 3 record it. Three rows used here carry a pending part, marked so: MS-135 (the robot club) is parked and its Inventory wording (2.13) is pending (R-9), to be checked again when story Gate 7 passes; UL-05 uses only its substance, Rachel's D-80 (robot fights only), which FG-68 and MC-05 carry. MS-048 stands, with the ring pending story Gate 94, so UL-03 reserves a volume only. MS-008 stands, with its row 50a pending; UL-54 does not use row 50a. |
| (f) Every proposal waiting on Rachel or the story thread is marked and not presented as canon. | Holds. Each layer's status line says what is proposal. Rachel's questions (OQ-144, OQ-145, and MC-13 through OQ-144) are decided under MD-12 and marked so; the story thread's (OQ-146, OQ-147, and OQ-12, OQ-15, OQ-63 and OQ-121 as this gate uses them) and the GDD thread's (OQ-25, OQ-33, OQ-36, OQ-63) are marked as waiting (section 9.7). |
| (g) Every adopted idea whose "Where it lands" names this gate is carried, with its Fix lines. | Holds (section 9.4). The seven adopted ideas whose "Where it lands" names Gate 8 (MI-014, MI-015, MI-023, MI-084, MI-126, MI-133, MI-147) and the two session 6 ideas whose Fix lines name it (MI-190, MI-195) are carried, each Fix line answered. MI-002, which also names Gate 8, was declined and is not carried. |

### 9.4 Adopted map ideas (C0 (g))

**Ideas that land at Gate 8.** Each with the layer that carries it, its critics' Fix lines (or, where the critics wrote none, the conditions in their votes) and how this gate holds them.

| Idea | Layer | Fix lines and conditions | How this gate holds them |
| --- | --- | --- | --- |
| MI-014 The Flood Tubes | UL-07 (with UL-08 and UL-11) | Fix: "keep the vault tubes clear of the Reserve once M-C2-09 moves it to sea." Critic B: row 62 pools the croc in PG-03.L1. | Tube A passes 6.1 m under the vault floors and has no door into them (section 4.7). The croc's nest is the drain canals under Old Downtown (UL-11); Gate 71 decides whether it also hunts the bank tubes. |
| MI-015 The Pneumatic Line | UL-14 | Fix (A and B): move the hut off the back lot of Bernie's motel (FG-35), a story place, unless the story thread agrees. | No hut stands at the motel: the line is dead straight and the nearest hut is 8.08 km from the motel. The idea's Reserve and motel huts stand on the line instead (OQ-145, decided under MD-12). |
| MI-023 The Sinkhole | UL-31, UL-13 | The votes' conditions: Era 1 shows only the crack; the tunnel loop stays parked (row 71); both sides are satirised equally (D-55). | Era 1 shows subsidence and the "Road Settling" sign only; the collapse is Era 2 (section 8). The twelve tunnels run at different depths with 3.7 m of rock at the least between two of them, the honeycomb that drops the avenue (section 4.2). Kessel Lock (MP-007) stands 10 m outside the rim. |
| MI-084 The Salt Mine | UL-21 | The votes' conditions: below every other layer; clear of FG-42 and the Bond vaults, row 43's quarries and the portal ring; off the Bates lots (OQ-09, retired at Gate 1 version 2). | The mine lies below every other layer: each layer over it is 194.8 m or more above its roof, and none comes within 46 m of its shafts in plan (section 4.6). The mine is 3.70 km from the Central Reserve vaults (UL-17, the Bond vaults of FG-42), 9.63 km from the quarry tunnels (UL-12) and 2.18 km from the reserved volume (UL-03). Its headframe (MP-030) and ventilation shaft house (0.500, 22.800) are its only surface works, and Gate 64 keeps the Bates plants off them (section 9.8). |
| MI-126 The Yellow Signs | UL-44 | Fix (A, B, C): fix the 40 shelters on the map and seed only their contents (MI-121); the depot is not Atom-Ville '58, a parked arena of two test houses. | The forty shelters are fixed (appendix B). The depot is a surface building for Gates 58 and 77; no shelter stands in MA-20. |
| MI-133 The Disappearing Guns | UL-42 | The votes' conditions: FG-05 neutral; far from FG-41 (the L3 lab); clear of FG-48 and FG-89 (the shrines), MI-007 (the pens) and MI-041 (the spray courtyard). | The batteries are concrete ruins that belong to no house. The nearest is 752 m from the L3 gate (MP-021) and 700 m from Little Okinawa (MA-07), where the shrines, the courtyard and the dojo cave stand; the nearest battery part is 222 m from the pens (UL-41). The two bluff batteries stand in MA-12 under Gate 7's OQ-141. |
| MI-147 The Prism Lights | UL-25 | Landing: "clear of FG-116's route and the old line (FG-51)"; critics: apart from FG-67's catacombs, MI-014's tubes and MI-054's cistern, and not under C-Note's block. | The buried street is 460 m from FG-116's route, 110 m from the old line, its station and the volume, 332 m from the cistern and 1.56 km from the bank flood tubes, and lies wholly in Old Downtown, 544 m from the Hood (FG-58). |
| MI-190 The Lost River | UL-27 | Fix (A, B, C): thread it past the flood tubes, MI-054's cistern, FG-67's catacombs, MI-147's street and FG-116's exit, clear of FG-51. | The culvert is 1.76 km from the flood tubes, 1.00 km from the cistern, 1.28 km from the catacombs, 614 m from MI-147's street and 1.02 km from the old line, its station and the volume, and 1.40 km from the nearest seal site. |
| MI-195 The Hum | UL-26 | Fix (C): a surface tell such as Old Downtown's steam vents (row 7), clear of MI-147's street and FG-116. Critics A and B: clear of FG-51, the flood tubes and the seals. | The tell is a line of steam vents over the engine house. It is 499 m from MI-147's street, 1.29 km from FG-116's route, 562 m from the reserved volume, 1.59 km from the nearest flood tube and 829 m from the nearest seal site. |

MI-002 (The Misfire Line) also names Gate 8, but the critics declined it, so it is not carried: nothing of it is placed, and the volume beyond the L1 station is reserved only (section 6). MI-020 and MI-109, which land on MA-26, were declined too.

**Other adopted ideas with a site below the ground or under water,** each carried by the layers whose source line names it (their Fix lines are in each layer's block in section 3.2):

| Idea | Name | Layers |
| --- | --- | --- |
| MI-003 | The Tradesmen's Entrance | UL-23 |
| MI-007 | The Sea Pens | UL-41 |
| MI-019 | Castle Siege | UL-56 |
| MI-024 | The Fog Bank | UL-54 |
| MI-029 | The Generator Rodeo | UL-16 |
| MI-036 | The Tilted Platform | UL-04, UL-05 |
| MI-051 | The Bell Crater | UL-16 |
| MI-054 | The Cistern | UL-10 |
| MI-055 | The Stink Pipes | UL-06 |
| MI-058 | The Broken Lane | UL-52 |
| MI-060 | The Velvet Ranch | UL-15 |
| MI-061 | The Pitches | UL-29 |
| MI-065 | The Ladder | UL-21 |
| MI-066 | The Six Masters | UL-21 |
| MI-075 | The Champions' Kit | UL-34 |
| MI-078 | The Folded Block | UL-34 |
| MI-079 | The Shifting Stacks | UL-04 |
| MI-082 | The Five Depths | UL-22, UL-52 |
| MI-083 | The Drowned Canyon | UL-53 |
| MI-098 | The Hidey Holes | UL-34 |
| MI-108 | Nereid Station | UL-37 |
| MI-114 | The Scrap Reliquary | UL-05 |
| MI-121 | The Hiding Grammar | UL-53 |
| MI-124 | The Key Board | UL-13, UL-31 |
| MI-130 | The Drowned Show Home | UL-53 |
| MI-132 | The Model Room | UL-28 |
| MI-138 | The Recall Pit | UL-55 |
| MI-139 | The Left Feet | UL-53 |
| MI-140 | The Pattern Lofts | UL-13 |
| MI-143 | The Insurance Lake | UL-48 |
| MI-151 | The Tide Dojo | UL-43 |
| MI-152 | The Master Tapes | UL-51 |
| MI-154 | The Scrimshaw | UL-53 |
| MI-157 | The Widow Light | UL-53 |
| MI-158 | The Bell Barge | UL-53 |
| MI-159 | The Idols' Road | UL-21, UL-53 |
| MI-169 | The Drowned Town | UL-46 |
| MI-171 | The Broken Arrow | UL-47 |
| MI-174 | The Lost Lode | UL-45 |
| MI-175 | The Getaway Cars | UL-50 |
| MI-185 | The Follies | UL-49 |
| MI-189 | The Listening Places | UL-10, UL-29 |
| MI-199 | The Summit Registers | UL-21, UL-53 |

Two more adopted ideas are named in a layer's notes but have no site below the ground, so no layer carries them:

- MI-006 (Cold Row), named in UL-34's notes: a refrigerated alley at street level that joins the Poacher's shop, the Bratva's meat plant and the fish market's cold store. Little Italy's cellars (UL-34) do not join it.
- MI-041 (The Spray Courtyard), named in UL-43's notes: a courtyard at the surface on the bluff in Little Okinawa. The Tide Dojo's sea cave (UL-43), in the bluff's sea face, keeps the same tide clock.

Fix lines of these ideas that do not bear on a layer (for example MI-029's RV circles, MI-060's dirt strip, MI-075's pavilion name or MI-157's naming) are for the gates their landing lines name.

**Adopted ideas that touch the layers without a layer of their own:**

- MI-080 (The GPS Shadows) lands on MA-25 and MA-26: there is no GPS in any layer of this gate, underground or under water. Gate 81 sets the minimap rules.
- MI-062 (The Favour Web): the third favour of every performer "lies underground or on the water". An underground favour site uses a room of a layer here or a building's cellar (Zone 0) and passes section 4's rule (Gate 78).
- MI-053 (The Sump) is a lagoon 4 m deep in the junkyard: surface water. It must stay 5 m clear in plan of every part of Sunken Station Zero (the hall, the booking hall and the stubs), whose crown is 4.8 m or more under the yard (Gate 49).
- MI-070 (Pool Season) sends skaters "up a storm culvert from New Downtown that climbs 60 m through the hill" to the Cliffs' drained pools. The culvert is not drawn here: Gates 32 to 34, where MI-070 lands, draw it, with Gate 28 at its New Downtown end. It is a layer when drawn, under section 9.8's condition (attempt 1 M-8).
- MI-191 (The Ore Line) starts at "a mountain mine" above the drowned town (Gate 6's GEO-70), whose ore went by ropeway to the dock bins. The mine is not drawn here: Gate 56 places it and Gate 16 the ropeway (Gate 6's table of ideas). Its workings are a layer when drawn, under section 9.8's condition, 5 m or more from the drowned town (UL-46) and the Lost Lode (UL-45) (attempt 1 M-8).
- MI-150 (The Thousand Drawers) takes salt from the Salt Hall (UL-21) and swiftlet nests from the bluff's caves; it adds no layer.
- MI-035 (The Firebox: an ash cellar under a sunk brick bowl), MI-085 (a drained Victorian pool), MI-090 and MI-128 (brick and coal cellars) are rooms of buildings (Zone 0), placed with their buildings by the area gates.
- MI-068 (The Rivet Line) runs into a sunken viaduct 6 m below the street but open to the sky: surface (Gate 48).
- MI-134 (The Dud Field) is surface ground in MA-20 and does not use FG-62's tunnels.

### 9.5 Findings ledger items

| Row | Finding | What this gate does | Status |
| --- | --- | --- | --- |
| MF-084 | OQ-12 and Gate 8 wording | Section 6 reserves exactly the volume OQ-12's working assumption words, quoting DOS-02 L1, with the seal on the station's street door (FG-51). | Fixed in Gate 1 version 6; this gate follows it. |
| MF-118 | The GDD's sunken vault access has no row (MI-058 sites it) | UL-52: the strongroom in one liner of the wreck field is the sunken vault access. | Answered here; Gate 98 adds the row. |
| MF-140 | The Hype Row trade and vault (I-167) missing | The vault is a room in a shop at street level, not a layer: it is Gate 29's. | For Gate 29 and Gate 98. |
| MF-190 | Underground share denominators | Section 5.2 gives each area's built underground as a share of its own U. | Answered here. |
| MF-220 | MA-12's row has MI-084's levels upside down | Section 4.6: every drain and cellar over the mine is 194.8 m or more above its roof, and the docks' cellars and drains (UL-33) lie over no part of it. | Answered here; Gate 98 corrects Gate 5's row. |
| MF-230 | The flooded drain canals deferred to Gate 8 without reason or outfalls | UL-11: an 1890s low-level interceptor at sea level under Old Downtown, discharging by a tidal flap into the bayou at (4.550, 22.430). | Answered here. |
| MF-264 | The SVG "same bytes" claim | Section 11 gives the bytes as `svg8.py` writes them and says what the upload adds: a metadata block, which is not part of the drawing (attempt 1 M-5). | Answered here. |
| MF-265 | Era cells cut short in section 3.1 (attempt 1 M-1) | Section 3.1 gives each layer's era in full. | Fixed in version 2. |
| MF-266 | Counted cellar figures not printed in 5.2 (attempt 1 M-2) | Section 5.2 prints the counted figures of UL-25, UL-33 and UL-34 and says that MA-20's figure includes MG-156's silos. | Fixed in version 2. |
| MF-267 | Floor area added as plan area (attempt 1 M-3) | Sections 5.1 and 5.2 count each layer's plan once; the mine counts 6.00 km². | Fixed in version 2. |
| MF-268 | Plan omits six southern layers without saying so (attempt 1 M-4) | Section 2 and the drawing's legend name the six layers south of the plan's edge, and an overview of the south shows where they lie. | Fixed in version 2. |
| MF-269 | SVG byte count and C2PA (attempt 1 M-5) | Section 11 gives the bytes as written and as stored. | Fixed in version 2. |
| MF-270 | UL-04 smaller than MG-059's class M (attempt 1 M-6) | The station is now 0.63 ha in plan underground, with its yard above (UL-04's notes). | Fixed in version 2 (toward class M). |
| MF-271 | MG-125/FG-114, MG-139 and MG-159 not cited (attempt 1 M-7) | UL-41 cites MG-125 and FG-114, UL-22 MG-139, and UL-24 MG-159. | Fixed in version 2. |
| MF-272 | MI-070's culvert and MI-191's mountain mine not mentioned (attempt 1 M-8) | Section 9.4 lists both with the gates that place them, and section 9.8 gives the condition. | Fixed in version 2. |
| MF-273 | "the subway lines" credited to FG-70 (attempt 1 M-9) | UL-29's notes credit the roadmap's Gate 8 entry. | Fixed in version 2. |

### 9.6 Conflict register

One row, MC-13: where Sunken Station Zero lies (section 5.4). Version 2 replaces the row version 1 gave, because the station's plan, its kiosk and vent points and its built figure changed (attempt 1 R-2); the replacement row, in the register's format, is in `mc_rows.md`. It is map only (no story source), was raised with Rachel as OQ-144 and is decided under MD-12 by its working assumption. No other conflict arose: the three new layers (UL-56 to UL-58) sit where their sources put them, or on sites no passed gate has used.

### 9.7 Open questions

**New.** Questions owned by Rachel are decided under MD-12 by their working assumption, which stands until she vetoes it. Questions for the story thread wait on it; until it answers, the map's proposal stands, marked as a proposal.

| ID | Question | Owner | Working assumption | Status |
| --- | --- | --- | --- | --- |
| OQ-144 | May Sunken Station Zero and the buried 1892 train lie under the junkyard (MA-33), where adopted MI-036 and MI-079 put the kiosk, the vent and the tyre fire, instead of in Gate 7's MA-15 box (MC-13)? | Rachel | Yes. The station hall is at x 3.715 to 3.815, y 25.440 to 25.470, with its booking hall and bricked stubs within x 3.565 to 3.965; the kiosk is at (3.808, 25.447) and the vent shaft at (3.7700, 25.4595), all in square D26 under MA-33's south half. The station is still in the Iron Cradle (MA-33 is nested in MA-15), so FG-68 holds. MA-33's U of 0.05 km² holds it (0.0063 km² in plan); Gate 7's MA-15 box and Gate 5's MA-15 U stay as the Iron Cradle's allowance for Gates 48 to 51, the box now holding the oldest foundry pit too (UL-57). | Decided under MD-12 (8 December 2026) by its working assumption, which stands until Rachel vetoes it. |
| OQ-145 | May MI-015's second and third huts leave the sites the idea gives them (in the Reserve's redwoods, and at Bernie's motel's back lot) and stand on the tube's line? | Rachel | Yes. The tube runs dead straight from the pavilion to the Velvet Bunker (section 4.4). Its line passes 1.14 km from the Reserve and 8.08 km from the motel at the nearest, so the five huts stand on the line, at 0.75, 2.40, 3.47, 5.70 and 7.60 km from the start; the second stands in the Iron Cradle and the third at the foot of the East Spur. The critics' Fix lines already asked for the motel hut to move. | Decided under MD-12 (8 December 2026) by its working assumption, which stands until Rachel vetoes it. |
| OQ-146 | Where does the man let out in M-C3-02 come out of the flood tube? FG-116 says only that "he comes out along a flood tube, not the old subway line". | Story thread | At the flood tube's outfall, an iron flap on the river's west bank at the gorge head, (5.700, 25.220), square F26, in the Iron Cradle (MA-15), 1.89 km from the brownstone and 190 m from the Iron Cradle pier (MP-006). | Open, waiting on the story thread. The map's proposal stands meanwhile. |
| OQ-147 | Does a hairpin river tunnel fit M-C1R-04, which drives through it (S2), and the ribbon cut "at its mouth" (MS-104)? To keep both portals in the river district (MA-29), the map draws the tunnel north along the west bank, under the river at y 26.390 and south along the east bank, so the two portals face south across the river, 245 m apart. | Story thread | Yes. The drive enters at the west portal, (5.7980, 26.1306), and leaves at the east portal, (6.043, 26.126); the ribbon is cut at the west portal, 57 m from MP-031. If the story needs a straight crossing, Gate 15 may redraw the approaches without changing the crossing under the river or its cover. | Open, waiting on the story thread. The map's proposal stands meanwhile. |

**Existing questions this gate touches.** None is answered here; the owners stay as the earlier gates set them.

| ID | Owner | What this gate does with it |
| --- | --- | --- |
| OQ-01 | Rachel, through the story thread | Russia's end stays at the Docks' north end. UL-37 fixes only Nereid Station's moon pool at Gate 6's site; the Lost River's outfall (UL-27) lies at Russia's end, in the bay either way. |
| OQ-12 | Story thread (story Gate 94) | Its working assumption is drawn: the volume at x 4.600 to 4.800, y 23.270 to 23.330, 25 to 50 m MSL, behind a second wall at (4.800, 23.300) (section 6). Nothing is placed in it. |
| OQ-15 | Story thread | The river tunnel's portals are in MA-29. If MA-29 becomes only a name, they lie in MA-15, which wraps both banks, and nothing in the tunnel changes. |
| OQ-25 | GDD thread; Gate 70 proposes | MG-156's fuel silos are drawn in the crater field as part of UL-16; Gate 70 may move them. |
| OQ-33 | GDD thread | UL-23 reserves Atlantis's seabed site; whether it has a way in (MI-003's tradesmen's entrance, C.6's service hatch) is the GDD thread's. |
| OQ-36 | GDD thread | This gate's working assumption: the Alibi Below is a closed station on Line 1 (UL-30), reached through the storm drains (UL-10), not the L1 station or Sunken Station Zero. Waiting on the GDD thread. |
| OQ-63 | Story thread and GDD thread | Gate 3 had no working assumption. This gate's: the Eclipse's pen is a covered boathouse pen off Latin Town's north-east canal (UL-36, MA-10), not Sub-Pen 09 (UL-35). Waiting on both threads. |
| OQ-121 | Story thread (the limit); Rachel (the edge) | The deepest register (UL-53) lies inside the city's waters as the working assumption draws them; the Good Standing's wreck (UL-54) lies outside, at the ship's station. |
| OQ-141 | Gates 35 and 36 | Followed: the two bluff batteries of MI-133 stand on MA-12's sea face (UL-42). |

### 9.8 Conditions for later gates

Any later gate that adds, moves or deepens a layer runs `checks8.py` again (the 5 m rule of section 4.1) and the budget of section 5.2, and records the change. **The basement rule (version 2):** a building's own basement, pit or garage no deeper than 6 m below the street (Zone 0) is part of the building and needs no layer; one deeper than 6 m is a layer, which the gate that places it records with its footprint and band, checks with `checks8.py` and counts against its area's U.

| Gate | Condition |
| --- | --- |
| 9 (era states) | Takes section 8 as its input for the layers: the eight layers that show nothing in Era 1, and the world items each other layer shows. |
| 10 (grid and IDs) | Fixes the UL-nn scheme. If the grid moves, the scripts are run again from the published points. |
| 15 (bridges and tunnels) | Draws the river tunnel from UL-20 (alignment, 13 m box, road at -14.5 m MSL, 6% grades, 3.0 m of cover under a bed at -3.0 m) and Line 1's bridge over the gorge between (5.385, 24.850) and (6.065, 24.850). OQ-147 may change the approaches, not the crossing. |
| 16 (rail, subway, tube) | Keeps Line 1 in UL-29's corridor or checks its own lines against every layer here; no line enters UL-03 or comes within 40 m of it; the old line ends at the second wall; the tube keeps appendix A's profile and the five huts of section 4.4, 28.8 m or more under the plaza station. |
| 17 (waterways) | Keeps the outfalls: the drain canals' tidal flap (4.550, 22.430), the flood tube's flap (5.700, 25.220), the bank tubes' joint outfall (5.860, 24.420), the Lost River's outfall (3.750, 20.960) and the bluff outfall; and the canal pen's water (UL-36). |
| 16 and 56 (the ropeway; the mountains) | MI-191's mountain mine above the drowned town (GEO-70) and its ropeway to the dock bins: the mine's workings are a layer when Gate 56 draws them, 5 m or more from UL-45 and UL-46, checked with `checks8.py` (attempt 1 M-8). |
| 19 and 56 (off-road; the mountains) | Tracks to huts 3 and 4 (the East Spur's foot and the pass). The Lost Lode's creek carries gold below the adit's mouth only (UL-45). |
| 23 and 25 (Old Downtown and the Hood sites) | The L1 door at MP-011 on the Crown's ground, with the passage under the Hood and the station under Old Downtown; the cistern kiosk; the catacombs' grating and the brownstone's stair; MI-147's grids and entrances; the Hum's steam vents; about 200 sewer vent columns, each over a manhole. |
| 28 (New Downtown sites) | The pavilion's booths and trapdoors over the launch station; the Reserve's lifts and ramp; the bank tubes' gates. MS-069's glass tower over its garage (UL-58, P1 to P3, P3's floor 11 m below the street): Gate 28 may move the tower and the garage together, running `checks8.py` again. The foot of MI-070's storm culvert, with Gates 32 to 34. |
| 32 to 34 (the Cliffs) | The pens (UL-41), the guano cave (UL-39), the Doomsday Bunker's ramp (UL-40) and the three Cliffs batteries (UL-42). MI-070's storm culvert, which climbs 60 m through the hill from New Downtown (with Gate 28), is a layer when drawn: record its line and band and run `checks8.py`, clear of UL-17, UL-40 and the Cliffs' compounds' basements (attempt 1 M-8). |
| 44 to 46 (the Docks) | Sub-Pen 09 (UL-35); nothing of UL-33 within 40 m of the L5 cold store (MP-026); the moon pool (UL-37) with OQ-01; the two bluff batteries and the west headland battery. |
| 48 to 51 (the Iron Cradle) | Sunken Station Zero under the junkyard (MC-13): the kiosk at (3.808, 25.447) with its floor grate, and the vent shaft at (3.7700, 25.4595) with the tyre fire at its foot; MI-079's stacks in the yard's north half; MI-053's sump 5 m clear in plan of every part of the station; Servo Saints next door, in the booking hall (MG-232). Gate 49 sites the oldest foundry over its pit (UL-57) and may move the two together, running `checks8.py` again; the weld bay is a surface building. The flood tube's outfall and tube hut 2. The rest of the MA-15 box is the Iron Cradle's allowance. |
| 52 (the Powderkeg) | The twelve tunnels open only into the cellars at their ends; Kessel Lock (MP-007) stays outside the sinkhole's rim. |
| 55 (the Reserve's GDD sites) | The fake boulder at (2.900, 28.433), 300 m from the castle (MI-019), with the hatch and the lab under it (UL-56); none of them on the Era 1 map (row 42). Gate 55 may move the boulder and the lab together, 300 m from the castle, running `checks8.py` again. |
| 57 and 58 (Sector 51) | The Velvet Bunker and the tube's end; the ranch lift; the quarry adits; no foundation enters the Graboids' ground (UL-16), which every other layer keeps 5 m clear of; the Civil Defence depot is not Atom-Ville '58 (MI-126). |
| 59 (Supermax Island) | The tunnel under the wall to the rocks below the ferry dock (UL-38). |
| 61 (offshore waters) | The seabed layers UL-22 to UL-24 and UL-52 to UL-54, with OQ-121. |
| 62 (underground: subway, Sunken Station Zero, the old line) | Details UL-01 to UL-05, UL-29 and UL-30 from this gate, keeping the cars in the station's own trackway with their floors below the platform (MI-036). It places the portal ring only after story Gate 94, inside UL-03 or further west along the line. |
| 63 (underground: sewers, flood tubes, catacombs, drains) | Details UL-06 to UL-11 and UL-25 to UL-28 from this gate. |
| 64 (the industrial corridor) | Keeps the Bates plants off the mine's headframe (MP-030) and ventilation shaft house (0.500, 22.800) (MI-084's "off the Bates lots"); the precursor and catalyst vaults (UL-19); the compound's drain (UL-32, row 136). |
| 70 and 71 (arenas; hunting grounds) | MG-156's silos (OQ-25) and the pens' arena; the croc's nest in UL-11 and whether it hunts UL-07; the Toads in UL-06; the clown in UL-10; the Graboids in UL-16. |
| 77 and 78 (collecting; favours) | Finds in UL-25, UL-53 and the shelters' contents (MI-121's seed); MI-062's underground favours in a room of a layer here. |
| 81 (navigation) | No GPS in any layer (MI-080). |
| 88 and 93 (Era 2 reveals; layer maps) | The ring once story Gate 94 places it; every layer drawn from section 3 and appendices A to C. |

### 9.9 What the map tells the story thread

None of this is new canon. These are the map's places for canon the story thread owns, so that it can check them.

- The L1 door is the steel street door at MP-011, (5.25, 23.30), square F24, on the Crown's ground in the Hood. Behind it a stair drops 10 m to a passage that runs 220 m west to the bricked-up station, which lies under Old Downtown proper, its floor 19 to 20 m under the street. As the L1 seal site it holds the war stock of the house whose ground lies in its district (FG-121); the Hood lies inside Old Downtown (FG-12), so the map reads the stock as the Crown's.
- Further down the line, 100 m beyond the platform, a second wall crosses the tunnel at (4.800, 23.300). The reserved volume lies behind it (OQ-12). The map does not say whose the wall is, and places nothing in the volume.
- M-C3-02's way out runs from the brownstone (MP-010) down the cellar stair, through the catacombs and along a flood tube to an outfall on the river bank in the Iron Cradle (section 7; OQ-146).
- The river tunnel is a hairpin under the river with both portals in the river district (OQ-147).
- The pneumatic tube runs from the pavilion's booths in New Downtown to the Velvet Bunker under Sector 51, 8.26 km in a straight line. It never turns toward Stein Island.
- Sunken Station Zero lies under the junkyard, inside the Iron Cradle (FG-68 holds). The Bolt Club's four 1892 cars stand in the station's own sunken trackway beside the tilted platform, their floors below it: the doorman at the kiosk stair's foot in the first car, the ring in the second with the crowd on the platform outside its doors, the pilot's booth in the third and the boss's car last, its low end in a metre of black water (MI-036; UL-05).
- MS-069's garage P3 is the lowest of three garage levels under the glass tower, its floor 11 m below the street (UL-58). The map sites the garage as a proposal for Gate 28; the tower's floors are Gate 28's.
- The Good Standing's wreck lies at the ship's station after M-C3-13, with the vault deck in it (UL-54); it is never on the Era 1 map.
- The tunnel under the Supermax wall comes out on the rocks below the ferry dock (UL-38, MS-006).
- The Eclipse's pen is a covered pen off Latin Town's north-east canal, as a working assumption (OQ-63).

## 10. Hard limits

- **No harm to minors, anywhere.** No layer holds or implies harm to a minor. The shelters' mannequins are adults (MI-126), and the bomber's crew were adult airmen (MI-171). No child is placed in any layer.
- **Nothing on Stein Island, above or below the ground, shows or implies harm to a minor.** This gate puts nothing on, under or around Stein Island (MA-23): the nearest part of any layer is 5.17 km from it, and no layer leads toward it.
- **Gill Bates is never placed on Stein Island.** This gate does not place Gill Bates anywhere. The Bates places it touches are the pavilion and the tower in New Downtown (MP-014), the precursor and catalyst vaults and the corridor (MA-21), none of them near Stein Island.
- **No Troop 66 scout is hurt, recruited or partnered.** No layer involves Troop 66.
- **Parodies stay fictional.** The names are the GDD's and the ideas' own (the Bates pavilion, the Velvet Bunker, the Bolt Club, Fathom & Co.); no real company or person is placed.
- **Never sanitise (D-58).** The layers carry what was adopted as it was adopted: the croc, the clown, the Toads and the Sensei, the robot fights, the tyre fire that anyone flashing money is thrown on, the sea pens' fighting pits, the genetics lab the raptor comes out of, the sinkhole's collapse and the coreless bomb casing under the tarn (MD-13). No hesitation arose, so none is logged for Rachel.
- **The pneumatic tube runs to Sector 51, not Stein Island.** It ends in the Velvet Bunker at (10.450, 30.800) in Sector 51's outskirts (MA-20), 22.58 km from Stein Island, on a straight line that never turns toward it.

## 11. Record

- **Version.** Version 2, a draft for review, 8 December 2026. It answers attempt 1 (`reviews/gate-08/findings_a1.md`); the note at the top lists each fix. Version 1, of the same date, was the draft attempt 1 reviewed.
- **Outputs.** `gate-08_layer_stack.md` (this document), `gate-08_sections.svg` and `mc_rows.md` (the replacement MC-13 row, for the conflict register).
- **The drawing's bytes (MF-264; attempt 1 M-5).** `svg8.py` writes `gate-08_sections.svg` as 72,434 bytes of valid XML. The block in section 2 is the same text without the file's final line break, 72,433 bytes. If the stored copy in project files is larger, it differs only by a metadata block that the upload adds: an `xmlns:c2pa` attribute on the `svg` element and a `<metadata>` element just before `</svg>`. Neither is part of the drawing. Version 1's stored file was 69,991 bytes: the 62,217 bytes `svg8.py` wrote, plus a 38-byte attribute and a 7,736-byte `<metadata>` element; with those two removed it was the script's file byte for byte.
- **Revisions (R-9).** As C0 (e) in section 9.3: story sources only through FG and MS rows, at the revisions they carry; the story's Audit log (SRC-17) was not opened; MS-135's wording, MS-048's ring and MS-008's row 50a are marked pending.
- **Scripts** (version 2's working folder, `/tmp/g8work/s8v2/`, a copy of version 1's; each run with `python3 -I`, in this order): `build_mi2.py` (reads `working/map_idea_ledger.md` into `mi.json`, the idea entries the writer and the quotation check use), `checks8.py` (which imports `common8.py`, `geom8.py`, `layers8.py` and `layers8b.py`), `svg8.py`, then `doc8_main.py`, which runs `doc8.py` and `doc8_w1.py` to `doc8_w4.py` (with `nolayer_v2.py`, the reasons for the rows the wider scan adds) and writes this document and `mc_rows.md`, then runs the self-check below. `cover8.py` is the first form of section 9.2's scan, which `doc8_w4.py` repeats on this document. Scratch files in the folder are not part of the gate.
- **Self-check, by script.** The SVG parses as XML and is under 80 KB; the block in section 2 is byte for byte the file without its final line break; no collision; every entrance in its area; no area over its U; every row of section 9.2 held or given a reason, and no reason left for a row that is now held; every idea cited is adopted; the sums of 9.3 (d); the station's MI-036 checks (the cars inside the hall, their floors below the platform, a metre of water at their low end); and every quotation is found word for word in the gates, ledgers or idea entries it comes from (nested quotation marks are single here).

## Appendix A. Profiles

**A.1 The pneumatic tube (UL-14),** every 0.25 km from (6.820, 23.380). Crown = invert + 2 m; cover = ground - crown.

| Along (km) | Point | Square | Area | Ground (m MSL) | Invert | Crown | Cover (m) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0.00 | (6.8200, 23.3800) | G24 | MA-03 | 95.6 | 45.0 | 47.0 | 48.6 |
| 0.25 | (6.9299, 23.6046) | G24 | MA-03 | 105.0 | 35.0 | 37.0 | 68.0 |
| 0.50 | (7.0397, 23.8291) | H24 | MA-03 | 114.3 | 25.0 | 27.0 | 87.3 |
| 0.75 | (7.1496, 24.0537) | H25 | MA-03 | 119.6 | 15.0 | 17.0 | 102.6 |
| 1.00 | (7.2594, 24.2783) | H25 | MA-03 | 120.0 | 5.0 | 7.0 | 113.0 |
| 1.25 | (7.3693, 24.5028) | H25 | MA-15 | 106.4 | -5.0 | -3.0 | 109.4 |
| 1.50 | (7.4792, 24.7274) | H25 | MA-15 | 34.1 | -15.0 | -13.0 | 47.1 |
| 1.75 | (7.5890, 24.9520) | H25 | MA-15 | 21.3 | -15.0 | -13.0 | 34.3 |
| 2.00 | (7.6989, 25.1765) | H26 | MA-15 | 25.0 | -15.0 | -13.0 | 38.0 |
| 2.25 | (7.8088, 25.4011) | H26 | MA-15 | 29.1 | -15.0 | -13.0 | 42.1 |
| 2.50 | (7.9186, 25.6257) | H26 | MA-15 | 33.1 | -15.0 | -13.0 | 46.1 |
| 2.75 | (8.0285, 25.8502) | I26 | MA-15 | 37.2 | -15.0 | -13.0 | 50.2 |
| 3.00 | (8.1383, 26.0748) | I27 | MA-15 | 41.2 | -15.0 | -13.0 | 54.2 |
| 3.25 | (8.2482, 26.2994) | I27 | MA-15 | 60.7 | -15.0 | -13.0 | 73.7 |
| 3.50 | (8.3581, 26.5239) | I27 | MA-19 | 229.7 | 1.7 | 3.7 | 226.0 |
| 3.75 | (8.4679, 26.7485) | I27 | MA-19 | 361.8 | 22.6 | 24.6 | 337.2 |
| 4.00 | (8.5778, 26.9731) | I27 | MA-19 | 446.9 | 43.6 | 45.6 | 401.3 |
| 4.25 | (8.6877, 27.1976) | I28 | MA-19 | 532.3 | 64.5 | 66.5 | 465.8 |
| 4.50 | (8.7975, 27.4222) | I28 | MA-19 | 614.4 | 85.4 | 87.4 | 527.0 |
| 4.75 | (8.9074, 27.6468) | I28 | MA-19 | 632.3 | 106.3 | 108.3 | 524.0 |
| 5.00 | (9.0172, 27.8713) | J28 | MA-19 | 574.8 | 127.2 | 129.2 | 445.6 |
| 5.25 | (9.1271, 28.0959) | J29 | MA-19 | 510.9 | 148.1 | 150.1 | 360.8 |
| 5.50 | (9.2370, 28.3205) | J29 | MA-19 | 447.8 | 169.1 | 171.1 | 276.7 |
| 5.75 | (9.3468, 28.5450) | J29 | MA-19 | 442.0 | 190.0 | 192.0 | 250.0 |
| 6.00 | (9.4567, 28.7696) | J29 | MA-20 | 528.4 | 210.9 | 212.9 | 315.5 |
| 6.25 | (9.5666, 28.9942) | J29 | MA-20 | 534.4 | 231.8 | 233.8 | 300.6 |
| 6.50 | (9.6764, 29.2187) | J30 | MA-20 | 531.5 | 252.7 | 254.7 | 276.8 |
| 6.75 | (9.7863, 29.4433) | J30 | MA-20 | 528.6 | 273.6 | 275.6 | 253.0 |
| 7.00 | (9.8961, 29.6679) | J30 | MA-20 | 525.7 | 294.6 | 296.6 | 229.1 |
| 7.25 | (10.0060, 29.8924) | K30 | MA-20 | 522.8 | 315.5 | 317.5 | 205.3 |
| 7.50 | (10.1159, 30.1170) | K31 | MA-20 | 519.9 | 336.4 | 338.4 | 181.5 |
| 7.75 | (10.2257, 30.3416) | K31 | MA-20 | 517.0 | 357.3 | 359.3 | 157.7 |
| 8.00 | (10.3356, 30.5661) | K31 | MA-20 | 514.1 | 378.2 | 380.2 | 133.9 |
| 8.25 | (10.4455, 30.7907) | K31 | MA-20 | 511.1 | 399.1 | 401.1 | 110.0 |
| 8.26 | (10.4500, 30.8000) | K31 | MA-20 | 511.0 | 400.0 | 402.0 | 109.0 |

**A.2 The Lost River (UL-27),** the culvert's control points: the invert is linear between them along the line. Crown = invert + 2.5 m.

| Along (m) | Point | Square | Ground (m MSL) | Invert (m MSL) | Cover (m) |
| --- | --- | --- | --- | --- | --- |
| 0 | (2.6000, 26.6000) | C27 | 82.1 | 76.6 | 3.0 |
| 70 | (2.5418, 26.5612) | C27 | 73.1 | 65.6 | 5.0 |
| 130 | (2.4918, 26.5279) | C27 | 66.5 | 59.0 | 5.0 |
| 140 | (2.4835, 26.5223) | C27 | 65.6 | 58.1 | 5.0 |
| 220 | (2.4169, 26.4780) | C27 | 59.0 | 51.5 | 5.0 |
| 230 | (2.4086, 26.4724) | C27 | 58.3 | 50.8 | 5.0 |
| 310 | (2.3421, 26.4280) | C27 | 53.4 | 45.9 | 5.0 |
| 320 | (2.3337, 26.4225) | C27 | 52.9 | 45.4 | 5.0 |
| 400 | (2.2672, 26.3781) | C27 | 49.6 | 42.1 | 5.0 |
| 410 | (2.2589, 26.3726) | C27 | 49.3 | 41.8 | 5.0 |
| 490 | (2.1923, 26.3282) | C27 | 47.1 | 39.6 | 5.0 |
| 541 | (2.1500, 26.3000) | C27 | 46.0 | 38.6 | 4.9 |
| 570 | (2.1500, 26.2708) | C27 | 45.1 | 37.6 | 5.0 |
| 620 | (2.1500, 26.2208) | C27 | 43.9 | 36.4 | 5.0 |
| 1,610 | (2.1500, 25.2308) | C26 | 26.0 | 18.5 | 5.0 |
| 4,061 | (2.1500, 22.7800) | C23 | 24.6 | 17.1 | 5.0 |
| 5,611 | (3.7000, 22.7800) | D23 | 50.8 | 16.3 | 32.0 |
| 5,990 | (3.9168, 22.4689) | D23 | 6.8 | -0.5 | 4.8 |
| 6,013 | (3.9300, 22.4500) | D23 | 7.4 | -0.5 | 5.4 |
| 6,640 | (3.9300, 21.8231) | D22 | 4.7 | -0.5 | 2.7 |
| 6,863 | (3.9300, 21.6000) | D22 | 4.5 | -0.5 | 2.5 |
| 7,380 | (3.8000, 21.1000) | D22 | 6.0 | -0.5 | 4.0 |
| 7,528 | (3.7500, 20.9600) | D21 | 4.4 | -0.5 | 2.4 |

**A.3 The river tunnel (UL-20),** its road level at the alignment's points. The box runs from 1.5 m under the road to 8.5 m over it.

| Point | Grid point | Along (m) | Ground (m MSL) | Road (m MSL) |
| --- | --- | --- | --- | --- |
| West end of the west ramp | (5.7780, 25.9900) | 0 | 10.0 | 9.7 |
| West portal | (5.7980, 26.1306) | 142 | 9.7 | 1.2 |
| West corner | (5.8350, 26.3900) | 404 | 13.7 | -14.5 |
| East corner | (6.0200, 26.3900) | 589 | 12.8 | -14.5 |
| East portal | (6.0430, 26.1260) | 854 | 9.9 | 1.4 |
| East end of the east ramp | (6.0566, 25.9686) | 1,012 | 10.8 | 10.9 |

**A.4 The Old Downtown flood tube (UL-08),** its vertices and inverts (oval, 3 m high).

| Vertex | Along (m) | Square | Area | Ground (m MSL) | Invert (m MSL) |
| --- | --- | --- | --- | --- | --- |
| (4.600, 24.300) | 0 | E25 | MA-01 | 67.1 | 55.0 |
| (4.800, 24.620) | 377 | E25 | MA-01 | 70.9 | 50.0 |
| (4.950, 24.950) | 740 | E25 | MA-01 | 57.8 | 40.0 |
| (5.150, 25.070) | 973 | F26 | MA-03 | 37.1 | 25.0 |
| (5.450, 25.100) | 1,275 | F26 | MA-03 | 25.5 | 8.0 |
| (5.700, 25.220) | 1,552 | F26 | MA-15 | 8.9 | 3.0 |

## Appendix B. The forty sealed fallout shelters (UL-44)

Each is a circle of the size given, 2.5 to 6 m below the ground at its centre, behind a door under one of the yellow signs (MI-126). The band is in m MSL at the centre.

| Shelter | Centre | Square | Area | Size | Band (m MSL) | Ground (m MSL) |
| --- | --- | --- | --- | --- | --- | --- |
| S01 | (1.1875, 24.3651) | B25 | MA-01 Old Downtown | 50 m² (radius 4.0 m) | 56.9 to 60.4 | 62.9 |
| S02 | (4.8125, 24.0651) | E25 | MA-01 Old Downtown | 100 m² (radius 5.6 m) | 60.3 to 63.8 | 66.3 |
| S03 | (3.4875, 24.4651) | D25 | MA-01 Old Downtown | 150 m² (radius 6.9 m) | 59.1 to 62.6 | 65.1 |
| S04 | (4.4625, 23.8151) | E24 | MA-01 Old Downtown | 200 m² (radius 8.0 m) | 56.2 to 59.7 | 62.2 |
| S05 | (2.4375, 23.1151) | C24 | MA-01 Old Downtown | 250 m² (radius 8.9 m) | 47.6 to 51.1 | 53.6 |
| S06 | (3.4375, 23.3401) | D24 | MA-01 Old Downtown | 300 m² (radius 9.8 m) | 49.5 to 53.0 | 55.5 |
| S07 | (7.3125, 23.1125) | H24 | MA-03 New Downtown | 350 m² (radius 10.6 m) | 95.9 to 99.4 | 101.9 |
| S08 | (7.1875, 21.6125) | H22 | MA-03 New Downtown | 400 m² (radius 11.3 m) | 45.9 to 49.4 | 51.9 |
| S09 | (6.1625, 23.4375) | G24 | MA-03 New Downtown | 50 m² (radius 4.0 m) | 72.6 to 76.1 | 78.6 |
| S10 | (5.8875, 23.7875) | F24 | MA-03 New Downtown | 100 m² (radius 5.6 m) | 31.8 to 35.3 | 37.8 |
| S11 | (6.5875, 23.3875) | G24 | MA-03 New Downtown | 150 m² (radius 6.9 m) | 83.2 to 86.7 | 89.2 |
| S12 | (7.6375, 22.8875) | H23 | MA-03 New Downtown | 200 m² (radius 8.0 m) | 94.2 to 97.7 | 100.2 |
| S13 | (4.0375, 17.0525) | E18 | MA-12 The Docks | 250 m² (radius 8.9 m) | 0.3 to 3.8 | 6.3 |
| S14 | (3.4375, 21.7525) | D22 | MA-12 The Docks | 300 m² (radius 9.8 m) | 156.7 to 160.2 | 162.7 |
| S15 | (2.0875, 22.2775) | C23 | MA-12 The Docks | 350 m² (radius 10.6 m) | 85.2 to 88.7 | 91.2 |
| S16 | (3.5625, 22.2025) | D23 | MA-12 The Docks | 400 m² (radius 11.3 m) | 137.5 to 141.0 | 143.5 |
| S17 | (1.4125, 21.9525) | B22 | MA-12 The Docks | 50 m² (radius 4.0 m) | 123.2 to 126.7 | 129.2 |
| S18 | (1.9625, 21.5025) | B22 | MA-12 The Docks | 100 m² (radius 5.6 m) | 160.7 to 164.2 | 166.7 |
| S19 | (1.8875, 26.2346) | B27 | MA-15 The Iron Cradle | 150 m² (radius 6.9 m) | 38.2 to 41.7 | 44.2 |
| S20 | (8.3375, 25.0096) | I26 | MA-15 The Iron Cradle | 200 m² (radius 8.0 m) | 16.1 to 19.6 | 22.1 |
| S21 | (7.5125, 24.9596) | H25 | MA-15 The Iron Cradle | 250 m² (radius 8.9 m) | 15.4 to 18.9 | 21.4 |
| S22 | (1.5625, 25.7596) | B26 | MA-15 The Iron Cradle | 300 m² (radius 9.8 m) | 29.5 to 33.0 | 35.5 |
| S23 | (6.9375, 24.7846) | G25 | MA-15 The Iron Cradle | 350 m² (radius 10.6 m) | 19.3 to 22.8 | 25.3 |
| S24 | (3.4375, 25.5346) | D26 | MA-15 The Iron Cradle | 400 m² (radius 11.3 m) | 25.5 to 29.0 | 31.5 |
| S25 | (5.1595, 24.3375) | F25 | MA-02 The Hood ("Rich Ghetto") | 50 m² (radius 4.0 m) | 64.6 to 68.1 | 70.6 |
| S26 | (5.0845, 23.6125) | F24 | MA-02 The Hood ("Rich Ghetto") | 100 m² (radius 5.6 m) | 58.0 to 61.5 | 64.0 |
| S27 | (7.8125, 21.5375) | H22 | MA-11 El Barrio | 150 m² (radius 6.9 m) | 17.4 to 20.9 | 23.4 |
| S28 | (9.2625, 24.5375) | J25 | MA-11 El Barrio | 200 m² (radius 8.0 m) | 63.6 to 67.1 | 69.6 |
| S29 | (5.8162, 24.2825) | F25 | MA-05 Chinatown | 250 m² (radius 8.9 m) | 0.8 to 4.3 | 6.8 |
| S30 | (10.2875, 23.7437) | K24 | MA-06 The Billionaire Cliffs | 300 m² (radius 9.8 m) | 209.7 to 213.2 | 215.7 |
| S31 | (1.7683, 20.2492) | B21 | MA-07 Little Okinawa | 350 m² (radius 10.6 m) | 79.0 to 82.5 | 85.0 |
| S32 | (6.8265, 21.1768) | G22 | MA-08 Paradise Strip | 400 m² (radius 11.3 m) | 15.4 to 18.9 | 21.4 |
| S33 | (8.1875, 18.5625) | I19 | MA-09 The Coastal Air Force Base | 50 m² (radius 4.0 m) | 1.1 to 4.6 | 7.1 |
| S34 | (6.9246, 19.1625) | G20 | MA-10 Latin Town and the Marina | 100 m² (radius 5.6 m) | 3.8 to 7.3 | 9.8 |
| S35 | (3.2105, 20.3661) | D21 | MA-13 Russia, the Bratva's end of the docks | 150 m² (radius 6.9 m) | 0.4 to 3.9 | 6.4 |
| S36 | (2.8175, 18.1307) | C19 | MA-14 Little Italy | 200 m² (radius 8.0 m) | 20.2 to 23.7 | 26.2 |
| S37 | (2.8925, 24.9125) | C25 | MA-16 The Powderkeg Quarter | 250 m² (radius 8.9 m) | 52.9 to 56.4 | 58.9 |
| S38 | (2.4125, 24.6375) | C25 | MA-27 The garment district | 300 m² (radius 9.8 m) | 60.5 to 64.0 | 66.5 |
| S39 | (3.0425, 25.6125) | D26 | MA-28 The Diamond District | 350 m² (radius 10.6 m) | 26.9 to 30.4 | 32.9 |
| S40 | (6.0875, 25.9375) | G26 | MA-29 The river district | 400 m² (radius 11.3 m) | 6.6 to 10.1 | 12.6 |

## Appendix C. Points and lines measured from

Every distance in this document is measured from the layer vertices of section 3 and from these points, taken from the passed gates as published there.

| Point | What | Grid point | Square | Source |
| --- | --- | --- | --- | --- |
| MP-001 | Debtor racer's garage (MS-148) | (4.100, 29.750) | E30 | Gate 7 section 8.1 |
| MP-006 | Iron Cradle pier (FG-106) | (5.860, 25.120) | F26 | Gate 7 section 8.1 |
| MP-007 | Kessel Lock & Safe (MI-124) | (2.855, 25.000) | C26 | Gate 7 section 8.1 |
| MP-010 | Brownstone of the M-C3-02 exit (FG-116) | (4.300, 24.300) | E25 | Gate 7 section 8.1 |
| MP-011 | L1: subway station street door (FG-51) | (5.250, 23.300) | F24 | Gate 7 section 8.1 |
| MP-014 | L2: Bates pavilion plaza and HQ tower (FG-43) | (6.800, 23.400) | G24 | Gate 7 section 8.1 |
| MP-016 | L7: old impound shed (FG-34) | (8.450, 24.400) | I25 | Gate 7 section 8.1 |
| MP-021 | L3: closed cliffside tech lab (FG-41) | (10.600, 21.200) | K22 | Gate 7 section 8.1 |
| MP-024 | L4: bonded customs shed (FG-54) | (6.420, 18.880) | G19 | Gate 7 section 8.1 |
| MP-026 | L5: fish market and cold store (FG-27) | (3.080, 19.450) | D20 | Gate 7 section 8.1 |
| MP-030 | Salt mine headframe (MI-084) | (0.500, 24.500) | A25 | Gate 7 section 8.1 |
| MP-031 | River tunnel portals (MS-104) | (5.750, 26.100) | F27 | Gate 7 section 8.1 |
| MP-032 | Junkyard stacks (MI-079) | (4.075, 25.980) | E26 | Gate 7 section 8.1 |
| MP-034 | Trig pillar on the bluff (MI-123) | (3.050, 21.300) | D22 | Gate 7 section 8.1 |
| Seal L1 | Seal site | (5.250, 23.300) | F24 | MP-011 |
| Seal L2 | Seal site | (6.800, 23.400) | G24 | MP-014 |
| Seal L3 | Seal site | (10.600, 21.200) | K22 | MP-021 |
| Seal L4 | Seal site | (6.420, 18.880) | G19 | MP-024 |
| Seal L5 | Seal site | (3.080, 19.450) | D20 | MP-026 |
| Seal L6 | Seal site | (5.330, 22.300) | F23 | Gate 7 section 8.3 (GEO-36, the godown) |
| Seal L7 | Seal site | (8.450, 24.400) | I25 | MP-016 |
| Seal L8 | Seal site | (10.500, 32.000) | K33 | Gate 7 section 8.3 (GEO-76, the hangar) |
| T0 | The tube's start under MP-014's plaza | (6.820, 23.380) | G24 | This gate (section 4.4) |
| T1 | The tube's end in the Velvet Bunker | (10.450, 30.800) | K31 | This gate (section 4.4) |
| W | West foot of the mountain road: the payphone and Bernie's motel | (0.600, 29.050) | A30 | Gate 6 GEO-60; Gate 7 section 8.3 |
| GEO-30 | The ship's station | (3.000, 1.000) | D2 | Gate 6 |
| GEO-31 | The Maelstrom's centre | (11.200, 3.800) | L4 | Gate 6 |
| GEO-32 | The deepest register in the canyon | (7.500, 3.680) | H4 | Gate 6 |
| GEO-37 | The breakers' slip (west bank) | (5.800, 25.800) | F26 | Gate 6; Gate 7 section 8.3 |
| GEO-71 | The Lost Lode | (4.600, 32.700) | E33 | Gate 6 |
| MI-108 | Nereid Station | (3.470, 18.200) | D19 | Gate 6 GEO-09; Gate 7 section 8.3 |
| GEO-15 | Sea cave mouth (MI-151) | (1.550, 20.020) | B21 | Gate 6; Gate 7 section 8.3 |
| GEO-53 | The LARPers' sheet-metal castle (MI-019's boulder is 300 m from it) | (2.800, 28.150) | C29 | Gate 6; Gate 7 section 8.3 |
| Boulder | The fake boulder over UL-56's hatch | (2.900, 28.433) | C29 | This gate (UL-56) |

Lines and areas measured from: every area polygon of Gate 7 (its section 3.1 vertices and `gate-07_layout.svg`), including Stein Island (MA-23), the Overgrown Reserve (MA-17), Little Okinawa (MA-07), the Hood (MA-02) and the river (MA-31); Gate 7's seven underground footprints (section 5.1 here); GEO-78's crater field (x 9.3 to 10.6, y 29.0 to 29.9); GEO-26's wreck field (x 9.05 to 9.15, y 9.50 to 11.50); and Gate 6's terrain and depth fields for every ground and sea-floor height. The MA-01/MA-02 line crosses y 23.300 at x 5.038 (UL-02's notes, section 3.2).

## Gate record

- **Attempt 1:** REVISE, 2 Required, 9 Minor (MF-265 to MF-273).
- **Attempt 2:** fresh critic (Opus 5.5, max), **PASS**, 0 Required, 3 Minor (MF-274 to MF-276).
- **Passed, 8 December 2026, about 18:30Z.** Progress 8 of 100.
- **After the pass (8 December 2026, 18:05Z), story thread answers:** OQ-146 accepted (the outfall at (5.700, 25.220); Gate 57 places M-C3-02.S3 there; if Dre goes out with him he leaves by the same flap). OQ-147 accepted with one condition: the ribbon at the west portal needs a straight road in camera behind the Mayor ("two long black tyre marks run straight down the middle of the new road", DOS-03; I-184). Gate 15 may redraw the approaches but must keep the covered run of about 260 m inside the west portal straight.
