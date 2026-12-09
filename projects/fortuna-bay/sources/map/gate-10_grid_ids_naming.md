# Gate 10: Grid, IDs and naming conventions (version 2)

This is the deliverable for roadmap Gate 10 (`../01_roadmap.md`, version 6): the final master grid (origin, cell size, labels), the ID schemes (program R-6), the street-naming style per area, and the conversion of every provisional grid reference so far. It needs Gate 7, which has passed (version 3). It also builds on Gate 1 (version 7), Gate 2 (version 1), Gate 3 (version 3), Gate 4 (version 3), Gate 5 (version 4), Gate 6 (version 3), Gate 8 (version 2) and Gate 9 (version 2), all passed. It re-labels; it does not re-site. No place moves, and every point keeps the value that an earlier gate published. Two files go with this document: `gate-10_conversion.csv`, the full conversion table, and `mc_rows.md`, the conflict-register rows (the new MC-17, and MC-07 as Gate 4 proposed it). The coordinator has entered both, so version 2 does not reissue `mc_rows.md`.

**Version 2 (9 December 2026): what changed against the first review.** The first blind review (`reviews/gate-10/findings_a1.md`) returned REVISE with one Required correction, R-1, and eight Minor findings, M-1 to M-8, which the findings ledger holds as MF-292 to MF-299. Version 2 fixes R-1 and all eight Minor findings, and takes four of the five Optional notes. Everything else stands as in version 1.

- **R-1, canon's numbered streets.** Section 6.4 now carries Fifth (FG-122; MS-143; story I-146 and I-137), in Old or New Downtown (MA-01 or MA-03) for Gate 14; Sixth (MS-143; story I-137), a separate street beside it; and Ninth Street (DOS-51), in the Hood (MA-02). The new section 6.4.1 rules how numbered streets are signed, under N1, N2 and N13 (proposal): Fifth and Sixth stay avenues, as FG-122 has it, and their signs read the ordinal alone, because Fifth Avenue, Sixth Avenue and Sixth Street are famous real streets and fail N2. Ninth Street keeps canon's own form. The web screen of section 6.6 records the forms searched and their near-hits, and `names10.py` bans the three famous forms and checks the signed ones. The style rows for MA-01, MA-02 and MA-03 (section 6.2) make room for the numbered streets. OQ-155 is closed with the story thread's answer of 9 December 2026, 00:06Z (section 7.3). Section 6.4 lists the GDD-only names and the story's proposed names (pending under R-9), `names10.py` adds 21 owned names to its clash list, and the story-thread note in section 7.6 is updated. The ruling keeps FG-122, so no register row is needed (section 6.4.1).
- **M-1 (MF-292).** The four north-edge points that Gate 7 wrote rounded (CSV rows 1694, 1695, 2061 and 2062) now write YN, as the points written H do. There are 22 edge points and 2,181 points with digits (sections 2.4, 4.2, 4.4 and 7.1 (d)). The CSV changes in those four rows only.
- **M-2 (MF-293).** Section 4.3 now says that the scan skips headings, and it names the 11 square-shaped tokens found in them, by script.
- **M-3 (MF-294).** Section 4.1 now says that the GEO check covers the 96 points in the GEO rows' Extent column. It reports the other 20 points written in the rows as well, including GEO-48's note point in L20.
- **M-4 (MF-295).** Rule 3.2.1 now allows a part to take an ID when it is a place in its own right, as MP-037 to MP-041 are. GEO-61, GEO-62 and GEO-64 are ruled "holds", not "group" (appendix B).
- **M-5 (MF-296).** Sections 3.1 and 7.6 now say that the touge (GEO-41), the redwood switchbacks (GEO-52) and the mountain road (GEO-59) keep their GEO IDs and take no MW row.
- **M-6 (MF-297).** The MP scheme now names a runway's centre line as its geometry (MP-066 and MP-067), in table 3.1 and check 5 of section 5.1.
- **M-7 (MF-298).** `names10.py` now fails a sample whose distinctive part, or meaning, is contained in another sample's, and `test_names10.py` plants that fault. Seven samples are renamed: Tōrō Steps to **Eisā Steps**, Spark Alley to **Fuse Alley**, Vicolo del Sale to **Vicolo delle Vele**, Apron Road to **Hardstand Road**, Canal de las Palmas to **Canal de los Pelícanos**, Bottle Field to **Ballast Field** and Upper Reach to **Oxbow Reach**. One pair is kept, with its reason (section 6.6).
- **M-8 (MF-299).** Section 6.4 adds Pier 7, Pier 04, Cardinal Block and Cobalt Court, and Old/New Bridge Canyon.
- **Optional notes.** O-1: Avenida Cuarto de Milla becomes **Avenida del Arranque**, and Via Lampara becomes **Via della Lampara**, with its article. O-2: section 2.7 lists the grid values written in the drawings' own labels, with their master references. O-3: section 7.6 tells later gates to compare references by their decoded values. O-4: section 2.5 and `datum10.py` add Nereid Station's moon pool (UL-37) for Gate 44. O-5 is a note for the area gates in section 7.6.

**What this gate does.**

- It keeps Gate 6's provisional grid as the master grid, unchanged (section 2). The origin is the south-west corner of the playable surface, x runs east and y north in kilometres, and 1 km squares are lettered A to L and numbered 1 to 34: 408 squares over exactly 404.6 km². Because the frame does not change, every earlier reference converts without loss. A point reference adds digits inside the square: MP-001 at (4.1, 29.75) is **E30 10 75**. The gate also fixes engine units and the vertical datums, and it makes MI-123's Point Zero the origin of the 1891 survey's own grid rather than of the master grid.
- It lists all 18 map ID schemes with their format, register, owner and next free number, and sets the rules for keeping one ID per place (section 3). A script checks every scheme against the story program's and the sandbox program's IDs: none of the map's prefixes is a scheme of either program, and the 512 map IDs written in the sandbox's files all cite the map's own rows.
- It converts every grid reference in Gates 1 to 9 by script: 2,973 references (Gate 6 289, Gate 7 1,542, Gate 8 1,092, Gate 9 50; Gates 1 to 5 have none). The round trip is exact for every one, and an independent script confirms it (section 4). The table is `gate-10_conversion.csv` (3,656 rows).
- It checks one place, one ID across every register by script (section 5). It gives IDs to the 33 places and 9 ways that earlier gates drew and named without one (MP-035 to MP-067, MW-001 to MW-009). It splits three places that one ID held twice (MP-068 to MP-070). It records every merge, entrance and recorded difference, and leaves nothing unresolved.
- It sets a street-naming style for each of the 33 areas, with 197 sample names, rules N1 to N13 and a checklist for later gates (section 6). It rules how canon's numbered streets, Fifth, Sixth and Ninth Street, are signed (section 6.4.1). Its sweep finds every real-world name in the earlier gates and rules on each one. Hollister Peak becomes **Highwatch Peak** (GEO-66 and GEO-67 keep their IDs), Gotham Street becomes **Stand-In Avenue**, and the Cement Garden is **the Standing Room** in the game.
- It raises one conflict, MC-17 (chart datum), and three open questions, OQ-153 to OQ-155 (section 7). The story thread has answered OQ-155, which is closed.

**Status.** Version 2, draft for review, 9 December 2026. The grid, the ID rules, the naming styles and every new ID are this gate's decisions where canon is silent, and each is a proposal, not canon. Later gates use them unless Rachel, the story thread or a later review changes them. The two questions owned by Rachel (OQ-153 and OQ-154) were decided under MD-12 by their working assumptions, and are marked so; she may overturn either. OQ-155 is closed by the story thread's answer (section 7.3), and the signing of canon's numbered streets is a proposal (section 6.4.1). The conflict MC-17 is decided here on the passed gates' own figures (proposal), and it names the later gates that apply it. Nothing here is presented as canon that is not.

## 1. Header, sources and method

### 1.1 Sources read

- **01_roadmap.md (version 6):** C0 (a) to (g); Gate 10's entry (deliverable; acceptance 1 to 3); and the later gates that use the grid, the IDs and the names: Gate 11 (landmarks), Gates 13 to 20 (the networks; Gate 14 names the arterials, and Gate 15's acceptance (3) gives every crossing "an ID and a grid reference"), the area gates 21 to 65 (each sheet gives "every named place with ID, grid reference and footprint", and repeats the zero-suburbs test on its own 500 m grid), the system and layer gates 66 to 82 (each feature "with ID, grid reference, area, era and source"), Gate 91 (the master drawing, labelled and gridded), Gate 94 (the Era 2 overlay), Gate 96 (the gazetteer: "no duplicate IDs") and Gate 98 (the repair pass).
- **00_program.md (version 3):** R-1 to R-9, with R-5 (coordinates), R-6 (IDs), R-8 (hard limits) and R-9 (revisions); section 3 with its step 8 (escalations, logged as `ESC-nn` rows) and section 3.6 (one agent at a time); section 5 (the sources, SRC-01 to SRC-20); and section 7, MD-01 to MD-16, with MD-12 (decide by working assumption and log it).
- **The nine passed gates,** at the versions above. Every provisional grid reference lives in Gate 6 (section 2's grid; the GEO rows; the route and profile sections), Gate 7 (the area polygons of section 3.1 and appendix A, MP-001 to MP-034, MR-01 to MR-05, the named points of section 8.3, the 500 m cells of section 7 and appendix B), Gate 8 (the layer footprints, the entrance tables, the depth stack and appendix C) and Gate 9 (the sites its ES rows cite). Gates 1 to 5 give no grid reference; the script confirms it (section 4.2). Gate 4's rules and Gate 5's surface and budgets are used for the datum and the extent.
- **02_findings_ledger.md:** a word-bounded search finds no row that names Gate 10 by number. Three rows bear on this gate: MF-169 (Gate 4's MC-07 was never entered in the register), MF-182 (Gate 4's rules 18.1 and 18.2 have no datum) and MF-250 (Gate 6's polygons and unit boundaries are not published). MF-011 (Gate 1's early ID schemes collided with story IDs) was fixed at Gate 1 version 2 and is the reason for R-6's rule. Section 7.4 says what this gate does with each.
- **reviews/gate-06/findings_a1.md:** O-7, where Gate 6's first critic noted that "Hollister Peak" is a real peak's name. Gate 6 (section 8) passed it on: "Gate 10 may rename it (a1 O-7)".
- **working/conflict_register.md:** MC-01 to MC-16 (MC-07 was proposed by Gate 4 and never entered).
- **working/map_idea_ledger.md:** all 200 ideas, with the 179 adopted ones and their critics' Fix lines. MI-123 (the Benchmarks) is the one adopted idea whose landing line names this gate; section 7.1 (g) lists every mention of Gate 10 in the ledger.
- **The story program's files,** for the ID collision check and the clash check only (no story fact is taken from them): `road-to-triple-a/working/idea_ledger.md`, `doc04_revision4_2_rev197.md` and `pending_directions_b11.md`, and story Gate 10's working notes `gate-10/BRIEF_COMMON.md`, `PHASE_B_LIST.md` and `RESUME.md`. Story canon reaches this gate through the passed gates' FG and MS rows, and through the next item.
- **The story thread's answer to OQ-155** (version 2), received 9 December 2026 at 00:06Z and relayed by the coordinator. It is the authoritative source for the streets that story canon names, and section 6.4 uses it. A copy is kept beside the scripts (`answers/oq155_story_answer.md`), so that the self-check can find every quotation from it.
- **The sandbox program's files** (`era2-sandbox/`), for the same two checks and for its naming rules: `00_program.md`, `01_roadmap.md`, `02_findings_ledger.md`, `04_decisions_log.md`, `conflict_register.md`, `gates/gate-08_era_line.md`, and its originality and naming bible, `gates/gate-03_originality_bible.md` (version 13), whose checklist C1 (the six searches: C1.1 brand and model with the shared-word rule, C1.5 real organisations and people, C1.6 the clash check) this gate adopts for street names (rule N13), and whose sections D to F rule on names that the map also uses. The copies were made on 8 December 2026 between 20:48Z and 20:56Z. That program has published later gates since; only the ID check of section 3.3 reads them (next item).
- **Late copies, for the ID check only.** Both programs changed or published files after those copies. The ID check reads again every changed or new file of the kinds listed above (programs, ledgers and logs, gates, and story Gate 10's notes): story Gate 10's `PHASE_B_LIST.md` (21:45Z) and `era2_xq38_answer.txt` (21:43Z, its answers to the sandbox's questions), and the sandbox's `00_program.md`, `02_findings_ledger.md`, `03_audit_log.md`, `04_decisions_log.md`, `gates/gate-01_sandbox_baseline.md`, `gates/gate-09_multiplayer.md`, `gates/gate-10_item_database.md` with its spreadsheet (its Gate 10, which sets the sandbox's item IDs), and its copy of the story's answers (`working/story_answers_2026-12-08b.md`). The backups and archived versions of these files, and the critics' reports, were not read. These 11 files were copied again at 00:00Z on 9 December 2026, and section 3.3 re-runs the collision check on them (`late10.py`). The naming checks of section 6 use the earlier copies.

### 1.2 Method

- **Copies.** Every source was copied to a work folder and only read. The project's network mount was never searched recursively.
- **Scripts.** Every count and table in this document comes from a script, and the document itself is written by a script from a template, so the numbers in the text are the scripts' numbers (section 9 lists them and their order). Each is run with `python3 -I` and works on exact decimal or rational numbers, never on floating point, where a coordinate is concerned.
- **Grid (section 2).** The provisional grid was tested against everything published on it. It covers the surface exactly, it gives every published point a square, and every published point has a finite reference in it. So it is kept. The alternatives were weighed and are recorded with the reasons they lose.
- **Conversion (section 4).** `convert10.py` finds every form of grid reference in the nine gate files (points, boxes, spans, single axis values, squares, square ranges and quarter cells), converts each to the master grid and decodes it back. `verify10.py` re-checks the table with its own decoder and its own count of references, and runs a mutation test.
- **IDs (section 3).** `ids10.py` reads every register, finds each scheme's defined IDs, gaps and duplicates, and compares every map prefix with every prefix the story and sandbox files use.
- **One place, one ID (section 5).** `places10.py` reads every site register and every named point or line that has no ID. `dupes10.py` resolves each named record to one ID, tests every pair of records within 60 m and every pair of names that share an item, and fails on anything unruled. The rulings are data, in `rulings10.py`. `test_dupes10.py` removes each ruling in turn and plants two faults, to show that the check would catch them.
- **Names (section 6).** `names10.py` checks every sample name against rules N1 to N12 and against 8,294 names already in the game (the sandbox bible's C1.6). It also sweeps the earlier gates for real-world names and finds a ruling for every hit. `test_names10.py` plants fourteen faults. The samples' exact names were also searched on the web (C1.1 and C1.5); section 6.6 gives the results.
- **Datum (section 2.5).** `datum10.py` reads the tide and depth figures that Gates 4, 6 and 8 publish and works out what each reading of chart datum means for them.
- **Where canon is silent** this gate decides and marks the decision a proposal, as the brief directs. It contradicts no passed gate without a register row: the one such case is MC-17.

## 2. The master grid

### 2.1 What Gates 6 to 9 set

Gate 6 section 2 set the provisional grid, and Gates 7, 8 and 9 used it without change:

- **Origin and frame (Gate 6).** The origin is "The south-west corner of the playable surface, in open sea over the Trench". Coordinates are (x, y) in kilometres, x east and y north.
- **Extent (Gate 6).** 12 km west to east by 33.7167 km south to north, which is Gate 5's surface of 404.6 km².
- **Squares (Gate 6).** 1 km squares, lettered A to L west to east and numbered 1 to 34 south to north. "A square is named by letter then number: E17 is x 4 to 5, y 16 to 17." "Row 34 is a part row, 0.717 km deep." A range such as D17 to E18 means every square in that rectangle.
- **The square of a point (Gate 7).** "The square of a point is the letter of floor(x) followed by floor(y) + 1."
- **The north edge (Gate 7).** "H, the north edge, is 404.6 / 12 = 33.7167 km", and Gate 7's polygons write the edge as H.
- **500 m cells (Gate 7 section 7.1).** The grid is cut into 500 m squares from its origin. Each is named by its square and quarter (SW, SE, NW, NE), so C20 NW is the north-west quarter of C20.
- **Precision (Gate 8).** "a point set to the metre is given to three decimals and a point measured along a line to four".
- **What Gate 6 left to this gate.** "Gate 10 may move the origin, for example to MI-123's Point Zero before City Hall (proposal)."

### 2.2 The decision: the provisional grid becomes the master grid (proposal)

The master grid is Gate 6's provisional grid, with no change to its origin, axes, units, squares or labels. The reasons:

1. **The conversion is lossless by construction.** With the same frame, every published coordinate keeps its value, and conversion only adds a finer label. Section 4 proves it for all 2,973 references.
2. **It covers the playable surface exactly.** 12 × (404.6 / 12) = 404.6 km², Gate 5's target, which Rachel's MD-12 rule decided as OQ-113. The squares cover nothing outside the surface: row 34 is cut at the north edge.
3. **No coordinate is ever negative.** The origin is in open sea at the south-west corner, so every point on the surface has x ≥ 0 and y ≥ 0, and a reference never needs a sign.
4. **It is already in use.** Four passed gates wrote 2,973 references on it, Gate 7's zero-suburbs test used its 500 m cells, and the area gates are told to repeat that test on it.
5. **1 km squares suit the scale.** Twelve columns by 34 rows give a short label (letter and number) for any square of the city, and the digits that follow give any precision needed.

**Alternatives weighed and not taken.**

- **The origin at MI-123's Point Zero** (Gate 6's offer; MI-123's proposal). Point Zero has no site yet: it stands before City Hall, which is unsited (MS-118, OQ-61). Every published reference would change by an offset that is not yet known, and every point west or south of City Hall, more than half the city and all of the sea, would have negative coordinates. The idea's purpose, a game whose coordinates start at the city's oldest monument, is kept by making Point Zero the origin of the 1891 survey's own grid (section 2.6). This answers MI-123's proposal and its critic C's "Point Zero is Gate 10's call" (C0 (g)).
- **Rows numbered from the north,** as in many printed atlases. Every published square label would change (E17 would become E18). That is a re-label with no gain, and a source of error.
- **500 m or 2 km squares.** 500 m squares would need 24 columns and 68 rows and would break every published label; they stay as quarters (section 2.4). 2 km squares are too coarse for an area sheet.
- **A whole-number extent** (12 by 34 km). It would add 3.4 km² beyond the surface or change Gate 5's 404.6 km² (OQ-113).

### 2.3 Definition

| Item | Master grid |
| --- | --- |
| Frame | Plane, with x east and y north, in kilometres. Origin (0, 0) at the south-west corner of the playable surface, in open sea over the Trench (Gate 6). North is up |
| Extent | x from 0 to 12. y from 0 to YN = 404.6 / 12 = 33.7166667… km exactly. Area 12 × YN = 404.6 km² (Gate 5) |
| North edge | Written **YN**. Gate 7 wrote it H; the new symbol avoids any confusion with column H and with the last hairpin H (MP-039). The rounded forms 33.7167 and 33.717 in earlier gates (at most 0.34 m beyond YN) mean YN |
| Squares | 1 km squares. Columns A to L, west to east; rows 1 to 34, south to north. 408 squares. Row 34 is a part row, 0.7167 km deep |
| Square of a point | Column letter of floor(x), then floor(y) + 1 (Gate 7). A point on a square's west or south line belongs to that square, and a point on its east or north line to the next one. On the surface's own edges, x = 12 is in column L and y = YN in row 34 |
| Quarter cells | 500 m cells named by square and quarter: C20 NW (Gate 7 section 7.1) |
| Point reference | The square, then the easting and the northing inside it, as two digit groups of equal length (section 2.4): **E30 10 75** |
| Boxes and areas | A box is given by its south-west and north-east corners as point references ("E17 0 0 to F18 0 0"), or as a square range ("D17 to E18": every square in the rectangle, Gate 6's rule) |
| One axis | A single x or y value is given as a column or row with an offset in metres: "column F + 70 m", "row 18 + 300 m" |
| Engine units | 1 unit = 1 m. Engine X = 1000 x and Y = 1000 y, from the grid's origin. Z is height in metres above mean sea level (section 2.5; proposal) |
| Heights and depths | Heights in metres above mean sea level. Depths in metres below chart datum, which lies 2.25 m below mean sea level (section 2.5; MC-17) |

### 2.4 Point references

A point reference is the square, then the easting and the northing inside it, as two groups of digits of the same length *n*. **E30 10 75** is 0.10 km east and 0.75 km north of E30's south-west corner (4, 29), that is (4.10, 29.75), MP-001. The length of the groups sets the resolution:

| Digits in each group | Resolution | Points written so | Example as written | Master reference |
| --- | --- | --- | --- | --- |
| 1 | 100 m | 282 | (1.0, 20.6) in Gate 6 (GEO-15) | **B21 0 6** |
| 2 | 10 m | 853 | (2.9, 26.44) in Gate 6 (GEO-52) | **C27 90 44** |
| 3 | 1 m | 497 | (2.855, 25.00) in Gate 7 (MA-27) | **C26 855 000** |
| 4 | 0.1 m | 549 | (2.0206, 25.011) in Gate 7 (MA-15) | **C26 0206 0110** |

- **Writing a reference.** Take *n* as the larger number of decimals written in x and y, and at least 1, so that no written digit is dropped. The easting is (x − the column's west edge) × 10^*n* and the northing is (y − the row's south edge) × 10^*n*, each written with *n* digits and leading zeros.
- **Reading a reference.** x = the column's west edge + easting / 10^*n*; y = the row's south edge + northing / 10^*n*. A reference reads back to exactly the point it was made from.
- **Precision is kept, not added.** (4.1, 29.75) and (4.10, 29.75) are the same point and have the same reference, because 29.75 has two decimals. A one-digit reference such as **E17 5 5** names a point to 100 m, not a 100 m cell.
- **Points on the east or north edge** have no digits inside one square: x = 12 would need an easting of 10^*n*, and YN has no finite decimal form. They keep their coordinates as written, with YN for the north edge. There are 22 such points (section 4.2).
- **Which form later gates write.** Every placed point is given as a master reference. The coordinates in km may stand beside it, since both are exact. Gates 6 to 9 need not be rewritten: the conversion table gives the master reference of each of their points.

### 2.5 Engine units and the vertical datums

**Engine units (proposal).** One engine unit is one metre, with X = 1000 x and Y = 1000 y from the grid's origin, and Z in metres above mean sea level. Every point set to the metre is then a whole number of units, and nothing on the surface is negative. At the far corner (12,000, 33,717) a single-precision float still resolves about 4 mm (its step between 32,768 and 65,536 is 2⁻⁸ m), which is ample for placing a map. Gate 91 and the engine work may shift the origin locally for rendering; the map's numbers stay on this frame.

**Heights** are metres above mean sea level (MSL), as Gate 6 and Gate 8 give them.

**Depths and chart datum (MC-17, proposal).** Gate 6 gives depths in metres "below chart datum (about the lowest spring low water)", with a spring range of about 4.5 m, so that "every depth Gate 4 asks for holds at low water". Gate 8 read the same depths "below chart datum, which is taken as mean sea level". The two readings differ by half the spring range, and they cannot both stand. This gate fixes chart datum at **2.25 m below mean sea level**, half of Gate 6's spring range. It does so on the passed gates' own figures, which `datum10.py` reads from their text:

```
1. Gate 6 tide
  spring range (m): 4.5   [Gate 6 line 49: "spring tidal range is about 4.5 m"]
  sandbar: dries, covered (m): 1, 3.5; range 4.5   [Gate 6 GEO-08 line 67: "Dries about 1 m at low water; covered about 3.5 m at high water springs"]
  chart datum: about the lowest spring low water   [Gate 6 section 2 line 49: "Depths are metres below chart datum (about the lowest spring low water)"]
  so chart datum lies about half the spring range below mean sea level: k = 2.25 m (proposal)
2. Gate 6 depths at Gate 4 minimums (they hold at spring low water only if depths are below it)
  GEO-05 depth over the bar (m): 17.5   [Gate 6 line 64: "| 17.5 over the bar, 17.5 or more inside"]
  rule 17.1 minimum over the bar (m): 17.5   [Gate 4 line 360: "at least 17.5 m over the bar"]
  GEO-12 Latin Town's canals, least depth (m): 4   [Gate 6 line 71: "| GEO-12 | Latin Town's canals | Canals | G19 to H20 | Four canals, 1.9 km in all, 14 m wide, off the basin | "]
  rule 17.8 minimum, the narco-sub's route to its berth (m): 4   [Gate 4 line 367: "narco-sub's route from the bay to its berth (SEA-22, "Trench approaches & Latin Town canals"; the Eclipse's pe"]
  bar: margin over the rule 0.0 m; at spring low water with k = 0 the water is 15.25 m (short by 2.25 m); with k = 2.25 it is 17.5 m
  canals: margin over the rule 0 m; at spring low water with k = 0 the water is 1.75 m (short by 2.25 m); with k = 2.25 it is 4 m
3. Gate 8 figures that rest on k = 0
  GEO-33 river depth above the slip, deepest (m below chart datum): 3   [Gate 6 line 92: "then 1.5 to 3 above the slip"]
  river tunnel roof under the river (m MSL): -6.0   [Gate 8 section 4.5 line 2049: "roof -6.0 m; grades"]
  river bed taken by Gate 8 (m MSL): -3.0   [Gate 8 section 4.5 line 2050: "surface is taken at 0 m MSL and its bed at -3.0 m, GEO-33's deepest figure"]
  least cover stated (m): 3.0   [Gate 8 section 4.5 line 2050: "**3.0 m** of ground over the roof"]
  with k = 2.25: bed at -5.25 m MSL, least cover 0.75 m (k = 0: 3.0 m); the roof stays below the bed: True
  UL-35 Sub-Pen 09 basin floor (m MSL): -12.0   [Gate 8 line 1486: "| pen | rectangle x 3.835 to 3.865, y 17.000 to 17.150 | 4,500 m² | -12.0 to"]
  rule 17.3 water over the blocks (m): 11   [Gate 4 line 362: "with at least 11 m of water over the blocks when flooded"]
  UL-35 water over the floor: 12.0 m at mean sea level; 9.75 m at spring low water; 14.25 m at spring high water (the blocks stand on the floor, so over them it is less)
  UL-36 the Eclipse's pen floor (m MSL): -6.0   [Gate 8 line 1503: "| pen | (6.890, 19.360) to (6.940, 19.388); 14 m wide | 57 m | -6.0 to"]
  UL-36 note: 6 m of water, 3 m draught   [Gate 8 line 1509: "6 m of water for a 3 m draught"]
  UL-36 water: 6.0 m at mean sea level; 3.75 m at spring low water against rule 17.8's 4 m (short by 0.25 m); the canal it opens off has 4 m below chart datum, so its bed is at -6.25 m MSL, below the pen floor
4. Gate 8's sea cave
  UL-43 cave floor (m MSL): -2   [Gate 8 line 1660: "its floor at -2 m MSL, so it is dry only at spring low water"]
  dry only at spring low water needs spring low water below -2 m MSL: with the range of 4.5 m it is at -2.25 m MSL (agrees); Gate 8 itself uses the tide, not k = 0, here
5. Nereid Station's moon pool (version 2, a1 O-4)
  GEO-09 Nereid Station, depth under its moon pool (m below chart datum): 25   [Gate 6 line 68: "Nereid Station 25 m under its moon pool"]
  UL-37 the moon pool's foot (m MSL): -25.0   [Gate 8 line 1520: "| moon pool | shaft at (3.470, 18.200), 8 m across | 50 m² | -25.0 to"]
  with k = 2.25: the station floor is at -27.25 m MSL, so the shaft runs 2.25 m deeper than Gate 8's -25.0 m (k = 0: -25.0 m)
FAILURES: 0
```

So Gate 6's datum holds, and three of Gate 8's figures lose margin. No layer moves and no depth figure is rewritten here. The river tunnel's least cover under the river bed falls from 3.0 m to 0.75 m, and its roof stays below the bed (Gate 15 builds the tunnel and checks it). UL-35, Sub-Pen 09, has 9.75 m of water at spring low water against rule 17.3's 11 m over the blocks (Gate 45 sets its floor). UL-36, the Eclipse's pen, has 3.75 m against rule 17.8's 4 m, and its floor lies above the bed of the canal it opens off (Gates 40 and 41 set it). Gate 8's sea cave (UL-43) already used the tide this way. One shaft gets longer (version 2, a1 O-4): Gate 6 puts Nereid Station 25 m down, a depth below chart datum, so its floor lies at −27.25 m MSL, and the moon pool (UL-37), which Gate 8 takes to −25.0 m, runs 2.25 m deeper (Gate 44 builds it; `datum10.py` step 5). MC-17 records the difference (section 7.2), and Gate 98 rewords Gate 8's sentence. Gate 17 applies the tide to every channel and berth (its acceptance (1)), and Gate 61 applies it to the seabed. This also answers the datum half of MF-182: every height on the map, the terrain's and an obstacle's, is in metres above mean sea level, and rule 18.1's 45 m is measured above an elevation datum for the airfield, which this gate takes to be the airfield's elevation, given by Gate 18 in those metres (proposal, section 7.4).

### 2.6 Point Zero and the 1891 survey (MI-123)

Point Zero stays where MI-123 lands it: "a brass disc in the pavement before City Hall (MA-01)". It is the origin of the 1891 survey's grid, which is an object in the game world. It is not the origin of the master grid (section 2.2). The survey's coordinates are the master coordinates less Point Zero's: survey east = x − x₀ and survey north = y − y₀, in kilometres, where (x₀, y₀) is Point Zero's master point. That point is fixed when City Hall is sited (MS-118 and OQ-61, then Gate 21 for Old Downtown and Gate 65 for the civic places). Gate 7 named Gates 10 and 21 for it. The 64 sheets at 1:2,500, their numbering and the grid printed on them are the 1891 survey's, drawn by the gates that MI-123 lists (11, 65, 77, 81 and 92). The master grid stays the game's own frame.

MI-123's critics' lines are carried. Critic A: "Era 1 sheet collecting and the Gate 10 origin stay proposals". Both are proposals: this section is one, and Gate 9 (ES-156) opened the sheets in Era 1 as grounded finds, framed only from Day 1. Critic B: the pillars "avoid FG-98 and FG-35". Two of the twelve pillars have IDs so far: MP-034 on the bluff (Gate 7) and MP-060 on the Reserve knoll (section 5.4). The closest either comes to FG-98's summit (MP-041), or to FG-35's payphone and last hairpin (MP-035 and MP-039), is 2.3 km. The other ten are sited by the gates that MI-123 lists, which keep them clear in the same way. Critic C: "Point Zero is Gate 10's call", and the call is made above.

### 2.7 What stays provisional

- **The drawings.** The SVG drawings of Gates 6, 7 and 8 keep their own pixel frames. Their numbers are pixels, not kilometres, so they were blanked before the conversion scan (`strip_svg.py`). Gate 91 draws the master map on this grid, labelled and gridded.
- **Gate 6's polygons (MF-250).** Gate 6 did not publish its coast and unit polygons. Whatever Gate 98 publishes for MF-250 is already on this grid, so it converts unchanged, by the identity.
- **Grid values in the drawings' own labels** (version 2, a1 O-2). The drawings' numbers were blanked before the scan, but a few of their text labels write grid values in kilometres. Only `gate-08_sections.svg` does so: 13 values on 10 labels (section lines, their ends and the cuts). They are on the same frame, so they stand as written. Their master references, by `md10.py`:

| Drawing | Label | Grid value | Master reference |
| --- | --- | --- | --- |
| gate-08_sections.svg | Section A-A: Old Downtown and the Hood along y 23.30 (vertical scale x11; m MSL) | y 23.30 | row 24 + 300 m |
| gate-08_sections.svg | x 3.40 (west) to 5.70 (east) | x 3.40 | column D + 400 m |
| gate-08_sections.svg | x 3.40 (west) to 5.70 (east) | x 5.70 | column F + 700 m |
| gate-08_sections.svg | brownstone cellar stair (4.30, 24.30), catacombs, flood tube to (5.70, 25.22) | (4.30, 24.30) | E25 30 30 |
| gate-08_sections.svg | brownstone cellar stair (4.30, 24.30), catacombs, flood tube to (5.70, 25.22) | (5.70, 25.22) | F26 70 22 |
| gate-08_sections.svg | Section C-C: the pneumatic tube, pavilion (6.82, 23.38) to the Velvet Bunker (10.45, 30.80) (vertical scale x2; m MSL) | (6.82, 23.38) | G24 82 38 |
| gate-08_sections.svg | Section C-C: the pneumatic tube, pavilion (6.82, 23.38) to the Velvet Bunker (10.45, 30.80) (vertical scale x2; m MSL) | (10.45, 30.80) | K31 45 80 |
| gate-08_sections.svg | Section E-E: the salt mine along x 0.50 (south to north) (vertical scale x4; m MSL) | x 0.50 | column A + 500 m |
| gate-08_sections.svg | x 3.690 (west) | x 3.690 | column D + 690 m |
| gate-08_sections.svg | x 3.870 (east) | x 3.870 | column D + 870 m |
| gate-08_sections.svg | Section F-F: Sunken Station Zero, cut at y 25.4435, looking north (vertical x2; m MSL) | y 25.4435 | row 26 + 443.5 m |
| gate-08_sections.svg | South of the plan (y 0 to 16.6) | y 0 to 16.6 | row 1 + 0 m; row 17 + 600 m |
| gate-08_sections.svg | UL-53 other seabed finds (south of y 16.6) | y 16.6 | row 17 + 600 m |

- **The proposals here:** the grid itself, the engine units and the chart datum (MC-17).

## 3. ID schemes (program R-6)

### 3.1 The schemes

The map uses 18 ID schemes. R-6 lists ten of them by name and adds GEO, UL and ES; the program and Gate 4 use four more (MD, SRC, ESC and VT); and this gate adds one, `MW-nnn` for ways. The counts below are `ids10.py`'s: the IDs defined in each register, the numbers never defined, and the next free number after this gate's new IDs.

| Prefix | Format | What it names | Register (owner) | Defined | Range | New here | Not used or reserved | Next free | Who adds new ones |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **FG** | FG-nn | Fixed-geography facts from canon and the GDD | Gate 1, section B | 124 | FG-01 to FG-125 |  | FG-09 is not used (Gate 1 version 3, answering attempt 2's R-3) | FG-126 | A revision of Gate 1 |
| **MA** | MA-nn | Areas | Gate 1, section C | 33 | MA-01 to MA-33 |  | None | MA-34 | A revision of Gate 1 (the area list) |
| **MP** | MP-nnn | Places, each with a point, or, for a runway, its centre line (MP-066, MP-067); footprints come with the area gates | Gate 7 section 8.1; this gate section 5.4 | 34 | MP-001 to MP-034 | MP-035 to MP-070 | None | MP-071 | The area gates (21 to 65) and the system gates (67 to 82) |
| **MW** | MW-nnn | Ways: roads, streets, tracks, trails, rail, monorail and cable lines, and water lanes | This gate, section 5.5 (new) | 0 | none yet | MW-001 to MW-009 | None | MW-010 | Gates 13 to 19 and the area gates |
| **MR** | MR-nn | Route checks: a run between places that a gate times or tests | Gate 7 section 8.2 | 5 | MR-01 to MR-05 |  | None | MR-06 | Gates 13 to 20 |
| **GEO** | GEO-nn | Terrain and water features | Gate 6 section 3.1 | 80 | GEO-01 to GEO-80 |  | None | GEO-81 | Gates 17, 19 and 53 to 61 |
| **UL** | UL-nn | Underground and underwater layers | Gate 8 section 3 | 58 | UL-01 to UL-58 |  | None | UL-59 | Gates 15, 16, 62 and 63, and the area gates |
| **MG** | MG-nnn | GDD map items | Gate 2 section 2 | 258 | MG-001 to MG-258 |  | None | MG-259 | A revision of Gate 2 |
| **MS** | MS-nnn | Story locations | Gate 3 section 2 | 153 | MS-001 to MS-153 |  | None | MS-154 | A revision of Gate 3; Gates 83 to 90 |
| **VT** | VT-nn | Vehicle classes and the terrain they need | Gate 4 section 2 | 31 | VT-01 to VT-31 |  | None | VT-32 | A revision of Gate 4 |
| **ES** | ES-nnn | Era states | Gate 9 section 3 | 158 | ES-001 to ES-158 |  | None | ES-159 | The area gates; Gate 94 |
| **MI** | MI-nnn | Map ideas | working/map_idea_ledger.md | 200 | MI-001 to MI-200 |  | None | MI-201 | The idea sessions |
| **OQ** | OQ-nn | Open questions | Each gate's open-question section | 148 | OQ-01 to OQ-152 | OQ-153 to OQ-155 | OQ-02, OQ-06, OQ-07 and OQ-09 were retired by Gate 1 version 2 (section D) | OQ-156 | Every gate |
| **MC** | MC-nn | Conflicts with canon, the GDD or a passed gate | working/conflict_register.md | 15 | MC-01 to MC-16 | MC-17 | MC-07 is reserved: Gate 4 proposed it for SEA-10's era and it was never entered (MF-169) | MC-18 | Every gate, through the register |
| **MF** | MF-nnn | Critics' small findings | 02_findings_ledger.md | 291 | MF-001 to MF-291 |  | None | MF-292 | Every review |
| **ESC** | ESC-nn | Escalations to a research team | 02_findings_ledger.md (program section 3, step 8) | 0 | none yet |  | None | ESC-01 | The coordinator, when a gate fails three reviews in a row |
| **MD** | MD-nn | Rachel's map directions, verbatim, and the decisions made under them | 00_program.md section 7 | 16 | MD-01 to MD-16 |  | None | MD-17 | The coordinator |
| **SRC** | SRC-nn | Sources | 00_program.md section 5 | 20 | SRC-01 to SRC-20 |  | None | SRC-21 | Any gate, with a record |

- **Formats.** "nn" is a number of at least two digits and "nnn" of at least three, with leading zeros. A scheme that passes 99 or 999 simply grows a digit; nothing is renumbered.
- **Defined in all:** 1,624 IDs before this gate. No ID is defined twice in its register, and every ID cited but never defined is one of the numbers marked "not used" or "reserved" in the table.
- **Where an ID is defined.** In its register only, by its row (or by a heading, for UL layers and MI ideas). Every other mention is a citation.
- **MW, ways (new, proposal).** A way is a built line that traffic uses: a road, street, track, trail, rail line, monorail or cable line, a bridge as a line, or a water lane. A way takes an MW ID, and its row gives its line as master references from end to end. An underground or underwater way keeps its UL layer (the river tunnel is UL-20). A route check, a run that a gate times or tests along ways, keeps its MR ID (Gate 7: "They are route checks, not streets"). A place along a way (a toll booth, a bridge's operator's booth, a station) is an MP place. Three roads that Gate 6 registered as terrain features keep their GEO IDs and take no MW row: the touge (GEO-41), the redwood switchbacks (GEO-52) and the mountain road (GEO-59). Under rule 1 each has one ID already, and the network gates draw them as ways under it (version 2, a1 M-5).

### 3.2 Rules

1. **One place, one ID.** A place, way, feature or layer has exactly one ID in one register. A record that names a part of something (an entrance, an end, a corner, a numbered member) is cited as a part of that ID, for example `UL-20, its east portal`, and gets no ID of its own. The exception is a part that is a place in its own right, one that a gate builds, times or tests: it takes an MP ID, and the row that holds it is ruled "holds". The mountain road's meet, finish, last hairpin, start line and summit are such places (MP-037 to MP-041, held by GEO-61 and GEO-62; version 2, a1 M-4). Section 5 checks this by script.
2. **Registers and requirements.** The site registers are MA (areas), GEO (terrain and water), UL (layers), MP (places), MW (ways) and MR (route checks). FG rows are facts. MG and MS rows are what the GDD and the story need, and ES rows are era states. These four kinds of row are not places: the place that serves one cites it, as MP-001, the debtor racer's garage, cites MS-148. The gazetteer (Gate 96) lists MG, MS and MP rows and keeps that link.
3. **Each register has one owner.** A later gate adds rows to a register only through its own deliverable, with the next free number (table 3.1). The area gates add MP and MW rows; the network gates add MW rows; the layer gates add UL rows.
4. **Never reused, never renumbered (R-6).** A withdrawn ID is marked "not used" and stays in its register, as FG-09 and OQ-02, OQ-06, OQ-07 and OQ-09 do. A reserved number stays reserved: MC-07 is kept for the conflict Gate 4 proposed (MF-169).
5. **A changed row keeps its ID (R-6).** A version that corrects a row's name, point or text changes the row, not the ID.
6. **A moved place keeps its ID.** Its row records the move: the gate and version, the old and the new point, and why. One place that a passed gate published has moved since, and it kept its ID: Gate 6 GEO-60 proposed the debtor racer's garage at about (0.90, 28.95); the story thread's ruling of 7 December put it beyond E; Gate 7 version 3 moved it to (4.10, 29.75) (MC-10, OQ-143). One place, one ID: MP-001.
7. **A renamed place keeps its ID.** GEO-66 is Highwatch Peak from this gate on (section 6.5), still GEO-66.
8. **Merges.** When two IDs prove to be one place, the lower number is kept. The other row stays in its register, marked `not used: merged into XX-nn (Gate N)`, so every earlier citation still resolves. A record that an earlier gate drew and named without an ID is merged into the ID of the place it belongs to; Appendix A lists every such merge. No two IDs needed merging here (section 5.3).
9. **Splits.** When one ID proves to hold two places, the ID stays with the place that keeps its published point, or with the place its name leads with. The other place takes the next free number, and its row says `split from XX-nn`. This gate makes three splits (section 5.6).
10. **Numbering.** A gate takes the next free number in each scheme. Section 3.6 of the program allows one agent at a time, so no two gates draw from a scheme at once. If that ever changes, the coordinator gives each gate a block of numbers.
11. **Other programs' IDs.** A story or sandbox ID is always cited with its scheme or program, so that it cannot be mistaken for a map ID: "story I-131", "baseline L-05", "DOS-02 L4", "sandbox XO-16". The early idea texts write areas as A-nn (A-20); these are MA-nn, as R-6 records for Gate 1 version 2. Inside a quotation from the story program, A-nn is the story's own.
12. **Local labels are not IDs.** Review findings (R-n, M-n and O-n inside a findings file), the program's rules (R-1 to R-9), Gate 4's rule numbers (rule 17.1), this gate's naming rules (N1 to N13), sweep rows (S01 to S32) and recorded differences (D1 to D4), and labels that a gate uses inside one drawing or table (the tube's ends T0 and T1; the mountain road's marks W, M, L, H, S and E) are local. Each is read only with its gate or table, and none goes on a map label.

### 3.3 Collision check (R-6)

`ids10.py` collects every token of the form PREFIX-number in the story files and the sandbox files of section 1.1, and compares the prefixes with the map's. Its first line of output:

```
map IDs in story and sandbox files that the map defines: 512 | not defined by the map: 0 [] | rows or headings defining a new map-prefixed ID: 0
```

| Map prefix | Written in the story files | Written in the sandbox files | Of these, IDs the map defines (citations) |
| --- | --- | --- | --- |
| FG | 0 | 3 | all |
| MA | 0 | 0 | - |
| MP | 0 | 1 | all |
| MW | 0 | 0 | - |
| MR | 0 | 0 | - |
| GEO | 0 | 2 | all |
| UL | 0 | 6 | all |
| MG | 0 | 0 | - |
| MS | 0 | 0 | - |
| VT | 0 | 3 | all |
| ES | 0 | 0 | - |
| MI | 0 | 436 | all |
| OQ | 0 | 2 | all |
| MC | 0 | 19 | all |
| MF | 0 | 0 | - |
| ESC | 0 | 0 | - |
| MD | 0 | 40 | all |
| SRC | 0 | 0 | - |

- **The story program** uses 41 prefixes: A, ACT, AIR, BRD, C, CH, D, DOC, DOM, DOS, ED, EUR, F, FOUNDER, FS, I, IND, IR, JDM, KF, L, M-C1D, M-C1N, M-C1R, M-C2, M-C3, MOT, O, OD, P, PG, R, SA, SEA, SF, SL, SVC, SYS, TX, W, WF. None is a map prefix. The story's mission IDs (M-C1R-05, M-C3-13) start with "M-" and a letter, which no map scheme does, so they cannot be read as MC-, MA- or MP- IDs.
- **The sandbox program** writes these prefixes of its own: A, ACT, AIR, An, BRD, BTR, Build, C, CH, D, DB, DOC, DOM, DOS, E2, ED, EG, EUR, F, FS, Flux, G, GT, Hind, I, JDM, JZ, L, Lear, M, M-C2, M-C3, MOT, Mi, NJ, O, OD, P, PG, PI, R, S, SB, SEA, SVC, SYS, Scarab, TX, Tofu, Tourbillon, Twin, W, XC, XD, XE, XF, XG, XO, XQ, XS. The list includes model names written with numbers (Mi-8, Lear-35), which are not schemes. Its schemes are XG, XC, XQ, XF, XO, XD, XS, XE, ED and SB, and none is a map prefix. It also writes these map prefixes: FG, GEO, MC, MD, MI, MP, OQ, UL, VT. Every one of those 512 IDs is an ID that the map defines, and no sandbox row or heading defines one: they are its citations of the map's ideas, directions, conflicts and rows.
- **The new schemes** MW and ESC appear in neither program's files.
- **The late copies** (section 1.1). `late10.py` re-runs the check on the 11 files that the two programs changed or published after the copies, with `ids10.py`'s own census and patterns:

```
late files: 11 (story/PHASE_B_LIST.md, story/era2_xq38_answer.txt, sandbox/00_program.md, sandbox/02_findings_ledger.md, sandbox/03_audit_log.md, sandbox/04_decisions_log.md, sandbox/gate-01_sandbox_baseline.md, sandbox/gate-09_multiplayer.md, sandbox/gate-10_item_database.md, sandbox/gate-10_item_database.xlsx, sandbox/story_answers_2026-12-08b.md); prefixes written: 64, of which new since the copies: 3 ['ES', 'Mac', 'Notoriety'] (map prefixes among them, as citations: ['ES']); map IDs written: 465 (ES 1, FG 3, GEO 2, MC 10, MD 68, MI 377, OQ 2, UL 1, VT 1), every one an ID the map defines; dotted catalogue and family codes: 53, none a map prefix: True
FAILURES: 0
```

  The three new prefixes are a citation of the map's own ES-143 ("map Gate 9's ES-143", in the sandbox's Gate 9), a gun model (Mac-10) and a rank band (Notoriety-5); none is a scheme. The sandbox's Gate 10 gives its items dotted IDs (`WPN.HGN.0001`: a catalogue code, a family code and a serial), which cannot be read as map IDs, and none of their codes is a map prefix. That gate asks the other programs to keep their schemes in the hyphen form, and MW-nnn is in it.

### 3.4 Proposed wording for R-6 (for the coordinator)

R-6 now says that the two schemes not starting with "M" are FG and OQ, and it lists thirteen schemes. With GEO, UL, ES, VT, SRC, ESC and the new MW, that is out of date. This gate proposes this wording, which keeps every rule R-6 already has:

> **R-6. IDs.** Every map ID belongs to a scheme that neither the story program nor the sandbox program uses (Gate 10 section 3.3 checks this by script). Most map schemes start with "M"; the others (`FG-nn`, `OQ-nn`, `GEO-nn`, `UL-nn`, `ES-nnn`, `VT-nn`, `SRC-nn`, `ESC-nn`) are schemes the other programs never use. Fixed-geography facts `FG-nn`, areas `MA-nn`, places `MP-nnn`, ways `MW-nnn` (Gate 10), route checks `MR-nn`, terrain features `GEO-nn` (Gate 6), layers `UL-nn` (Gate 8), GDD map items `MG-nnn`, story locations `MS-nnn`, vehicle classes `VT-nn` (Gate 4), era states `ES-nnn` (Gate 9), map ideas `MI-nnn`, open questions `OQ-nn`, conflicts `MC-nn`, findings `MF-nnn`, escalations `ESC-nn` (section 3, step 8), Rachel's map directions `MD-nn` and sources `SRC-nn`. Gate 10 section 3 is the register of schemes, with each one's owner and next free number. An ID is never reused or renumbered: a withdrawn ID is marked "not used", a version that changes a row keeps its ID, a moved or renamed place keeps its ID, and merges and splits follow Gate 10 section 3.2. A story or sandbox ID is always cited with its scheme or program, so that it cannot be mistaken for a map ID: "baseline L-05", "story ledger L-141", "Inventory P-05", "DOS-02 L4", "PG-03.L1", "story I-131", "sandbox XO-16". Versions of Gate 1 before version 2 used `A-nn`, `C-nn` and `L-nnn`; version 2 renamed them (`A-` to `MA-`, `C-01` to `MC-01`, map `L-nnn` to `MF-nnn`).

## 4. Conversion of every provisional grid reference (acceptance 1)

### 4.1 Method

`convert10.py` reads the nine gate files. Any SVG drawing embedded in a file is blanked first, line for line, because its numbers are pixels, not kilometres. It then finds every form that a grid reference takes in the text:

- **a point,** `(x, y)` in kilometres, including the north edge written H (Gate 7) or rounded to 33.7167, which is read as YN (version 2, a1 M-1);
- **a box,** `(x0 to x1, y0 to y1)`, and **x and y spans,** "x 6.0 to 8.1, y 24.2 to 24.9" (Gate 7), each converted corner by corner;
- **a single axis value or span,** "x 2.73 to 2.98" or "y 28.85" (Gate 7), with lists such as "x 7.00 and 10.90" (Gate 6);
- **a square** (E17), **a square range** (D17 to E18) and **a quarter cell** (C20 NW).

A token that has the shape of a square (a letter A to L and a number 1 to 34) counts as a grid square only where its context says so: in a table column headed "Square" or "Squares", after the word "square" or "squares", written beside a point, or on a short list of hand-read lines in the script (seven tokens on five lines). Every other such token is a label of another kind, and the script names the kind (section 4.3). Excluded tokens stay in the table too, each with its reason and its context, so that a critic can see every one. A pair in brackets that lies off the surface is not a point: the only ones are Gate 4's rule numbers, quoted in Gate 6.

For every reference the script works out the square (or squares), the quarter cell of a point, and the master reference (section 2.4). It then decodes the master reference and compares it with what was written, in exact decimal arithmetic: a point must come back to the same value with no written digit lost; a square, range or quarter cell to the same label; an axis value, as a column or row plus an offset, to the same value. Three cross-checks come free:

- every square label written beside a point (Gate 7's "Square" column, or "in square E30") is the point's own square: 438 labels agree, and none differs;
- every quarter cell written with its south-west corner (Gate 7 section 7.3) agrees with that corner: 25 of 25;
- every point in a Gate 6 GEO row's Extent column lies inside the squares the row gives: 96 points, all inside. The rows write 116 points in all. The other 20 stand in the Notes and other columns, where a point may be another place's, so they are not tied to the row's squares: 19 of them lie inside anyway, and 1 does not: GEO-48's (11.10, 19.50), in L20 (the row gives G18 to K20), the beach road's access, which the row names as a neighbour, not a part (version 2, a1 M-3).

### 4.2 Counts per gate

| Gate | Points | Edge points | Boxes | Boxes (x and y spans) | Squares | Square ranges | Quarter cells | Axis x | Axis y | Grid references | Not grid references |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Gate 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** | 158 |
| Gate 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** | 21 |
| Gate 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** | 115 |
| Gate 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** | 34 |
| Gate 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** | 12 |
| Gate 6 | 148 | 1 | 7 | 10 | 13 | 73 | 0 | 16 | 21 | **289** | 73 |
| Gate 7 | 1,345 | 21 | 0 | 15 | 95 | 0 | 28 | 19 | 19 | **1,542** | 116 |
| Gate 8 | 660 | 0 | 0 | 53 | 332 | 0 | 0 | 23 | 24 | **1,092** | 55 |
| Gate 9 | 28 | 0 | 0 | 0 | 22 | 0 | 0 | 0 | 0 | **50** | 99 |
| **All** | **2,181** | **22** | **7** | **78** | **462** | **73** | **28** | **58** | **64** | **2,973** | **683** |

Gates 1 to 5 place nothing on the grid. Gate 3 says so in its C0 (a) row, and Gates 4 and 5 give sizes, not positions. Of the 2,203 points, 2,181 have a digit reference and 22 lie on the east or north edge and keep their coordinates (section 2.4). Four of the edge points are Gate 7's north-edge points written rounded (rows 1694, 1695, 2061 and 2062), which version 2 writes as YN, as the points written H are. Each box is counted once, though both of its corners are converted.

### 4.3 Tokens that are not grid references

| Why the token is not a grid reference | Tokens | Where |
| --- | --- | --- |
| DOS-02 seal (L1 to L8) | 324 | Gate 1 108, Gate 2 16, Gate 3 48, Gate 4 5, Gate 6 9, Gate 7 49, Gate 8 55, Gate 9 34 |
| Gate 1 section (B1 to B6) | 214 | Gate 1 47, Gate 2 2, Gate 3 1, Gate 4 22, Gate 5 12, Gate 6 62, Gate 7 67, Gate 9 1 |
| story mission part (C1 to C3) | 64 | Gate 3 64 |
| sandbox Gate 8 section (A1 to A6, B1 to B5, C1) | 64 | Gate 9 64 |
| Gate 4 flight class or hall (F1 to F5) | 8 | Gate 2 3, Gate 4 5 |
| story baseline B10 or pending directions B11 | 4 | Gate 1 2, Gate 3 2 |
| vehicle model (dozer class) | 2 | Gate 4 2 |
| rule numbers in brackets | 2 | Gate 6 2 |
| story mission part (C1) | 1 | Gate 1 1 |
| **All** | **683** |  |

**Headings are skipped** (version 2, a1 M-2). The scan reads a heading only for the section name it gives the rows below it, so a square-shaped token in a heading is neither converted nor listed in the table. There are 11 such tokens, each the label of a section or a seal (Gate 1's B1 to B6, Gate 7's headings that cite them, and Gate 8's L1 seal): Gate 1: B1 (line 32), B2 (line 48), B3 (line 76), B4 (line 118), B5 (line 143), B6 (line 181); Gate 7: B6 (line 404), B2 (line 536), B3 (line 564), B5 (line 564); Gate 8: L1 (line 760).

### 4.4 Proof of no loss

`verify10.py` re-checks the published table as a critic would. It uses its own decoder, which shares no code with `grid10.py`, and its own count of references in the gate files:

```
1. points with a digit reference: 2181 decode exactly: 2181 failures: 0
   edge points kept in coordinates: 22 all unchanged: True
2. mutation: 1 m moves caught 2181 of 2181 ; one-digit changes caught 2181 of 2181
3. Gate 1: pairs 0 (table 0), boxes 0+0 (table 0), axis words 0 (table 0 + 0 in boxes) -> same
3. Gate 2: pairs 0 (table 0), boxes 0+0 (table 0), axis words 0 (table 0 + 0 in boxes) -> same
3. Gate 3: pairs 0 (table 0), boxes 0+0 (table 0), axis words 0 (table 0 + 0 in boxes) -> same
3. Gate 4: pairs 0 (table 0), boxes 0+0 (table 0), axis words 0 (table 0 + 0 in boxes) -> same
3. Gate 5: pairs 0 (table 0), boxes 0+0 (table 0), axis words 0 (table 0 + 0 in boxes) -> same
3. Gate 6: pairs 151 (table 151), boxes 7+10 (table 17), axis words 57 (table 37 + 20 in boxes) -> same
3. Gate 7: pairs 1366 (table 1366), boxes 0+15 (table 15), axis words 68 (table 38 + 30 in boxes) -> same
3. Gate 8: pairs 660 (table 660), boxes 0+53 (table 53), axis words 153 (table 47 + 106 in boxes) -> same
3. Gate 9: pairs 28 (table 28), boxes 0+0 (table 0), axis words 0 (table 0 + 0 in boxes) -> same
   coverage complete: True
4. square labels beside points: {'agrees': 438}
   quarter cells with a south-west corner written: {'south-west corner agrees': 25}
   round trips not exact: 0
```

1. Every point with a digit reference decodes back to the written point exactly, in its own square. The edge points are unchanged.
2. **Mutation test.** Each point is moved 1 m east, and separately one digit of its reference is changed. Every change is caught, so the check is not passing by accident.
3. **Coverage.** An independent count of "(x, y)" pairs, boxes and axis words in each gate file equals the table's rows, gate by gate.
4. The labels and quarter cells agree (section 4.1).

So acceptance (1) holds: every earlier placement converts without loss.

### 4.5 The conversion table

`gate-10_conversion.csv`: 3,656 rows (2,973 grid references and 683 tokens that are not grid references), 497,550 bytes, UTF-8, comma-separated with a header row. SHA-256: `197af0b21eead407447978923d5696a16ff7c25d8ff268a61f947784ae8a0c3d`.

| Column | What it holds |
| --- | --- |
| row | Running number |
| gate, line | The gate and the line of its file (as copied, with embedded SVG lines counted) |
| section, context | The section heading, and the first map ID on the line (or the layer or bold label it sits under) |
| kind | point, point (edge), box, box (x and y spans), square, square range, quarter cell, axis x, axis y, or not a grid reference |
| written | The reference exactly as the gate wrote it |
| x, y, x_to, y_to | The numbers written (YN for the north edge) |
| square, quarter | The square or squares covered, and a point's 500 m quarter cell |
| master_reference | The master reference: digits for a point, corner references for a box, the label for a square, range or quarter cell, and column or row with an offset for an axis value |
| round_trip | "exact" for every reference |
| given_square, square_check | A square label written beside the point, and whether it agrees |
| note | Why a token is excluded, the edge rule applied, or the values of a list |

**To regenerate it:** `python3 -I convert10.py SRC_DIR OUT_CSV`, where SRC_DIR holds copies of the nine gate files at the versions of section 1.1. `md10.py` regenerates the table into a scratch folder before writing this document and compares it with the published file: the two are byte for byte the same. To check it: `python3 -I verify10.py OUT_CSV SRC_DIR`.

### 4.6 Examples

| Row | Where | Context | Kind | Written | Square(s) | Master reference | Round trip |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1127 | Gate 7, line 644 | MP-001 | point | (4.10, 29.75) | E30 | E30 10 75 | exact |
| 395 | Gate 6, line 73 | GEO-14 | point (edge) | (12.00, 21.70) | L22 | (12.00, 21.70) | exact |
| 721 | Gate 7, line 275 | MA-19 | point (edge) | (12, H) | L34 | (12, YN) | exact |
| 356 | Gate 6, line 62 | GEO-03 | box | (4.05 to 4.45, 16.80 to 16.97) | E17 | E17 05 80 to E17 45 97 | exact |
| 478 | Gate 6, line 99 | GEO-40 | box (x and y spans) | x 0 to 3.95, y 19.3 to 22.5 | A20 to D23 | A20 0 3 to D23 95 50 | exact |
| 407 | Gate 6, line 75 | GEO-16 | square | B20 | B20 | B20 | exact |
| 351 | Gate 6, line 60 | GEO-01 | square range | A17 to L23 | A17 to L23 | A17 to L23 | exact |
| 1339 | Gate 7, line 860 | MF-212 | quarter cell | D18 SW | D18 | D18 SW | exact |
| 369 | Gate 6, line 64 | GEO-05 | axis x | x 5.07 to 5.43 | column F | column F + 70 m; column F + 430 m | exact |
| 362 | Gate 6, line 62 | GEO-03 | axis y | y 17.3 |  | row 18 + 300 m | exact |

## 5. One place, one ID (acceptance 3)

### 5.1 What is checked

The check covers every register that holds a site: MA (33 areas, Gate 1 section C), GEO (80 features, Gate 6 section 3.1, with every point written in their Extent and Notes cells), MP (34 places, Gate 7 section 8.1), MR (5 route checks, Gate 7 section 8.2) and UL (58 layers, Gate 8 section 3, with their entrance tables), and the new MP and MW rows of this gate. It also covers every named point or line that an earlier gate drew without an ID: Gate 7 section 8.3 (43 named points), appendix B.1 (14 points) and B.2 (19 lines), and Gate 8 appendix C (34 points). FG, MG, MS and ES rows are facts, requirements and states, not sites (section 3.2, rule 2).

`dupes10.py` runs seven checks, and each must end with nothing unresolved:

1. **Records outside the ID rows.** Each named point or line resolves to exactly one ID. It is the place of that ID ("own"), a part of it ("part"), a DOS-02 seal object at it ("seal"), a local label of it ("label"), or a place in its own right with no ID yet, which takes a new one ("mint").
2. **Entrances.** Each Gate 8 entrance is a part of its own layer, unless a ruling says it stands at, in or on another ID's place.
3. **GEO points.** A point in a GEO row that equals a resolved record's point takes that record's resolution; any other point is the row's own geometry.
4. **The same place under two IDs.** Any two records within 60 m that resolve to different IDs need a ruled relation, or one of the automatic rules (an entrance inside its place; a split sharing its point). Any two IDs whose names share an item need the same.
5. **One ID for two places.** Every row whose name holds two or more items (an "and", a comma, a slash or a plural) needs a ruling: one place under a long name, one complex, a place that holds others with their own IDs, a group, a layer, or a split. Every MP place has one point, unless a recorded difference says why two are published; a runway has its centre line instead (MP-066 and MP-067; version 2, a1 M-6).
6. **New IDs.** None is already defined. The numbers run on with no gap (MP from MP-035, MW from MW-001). Each new ID's point or line equals the published one it comes from, so nothing moves, and each area given equals Gate 7's.
7. **No ID is defined twice** in its register.

The rulings are data, in `rulings10.py`: 110 record rulings (Appendix A), 80 rulings on rows whose names hold several items and 6 declared single-item rows (Appendix B), 31 relations between IDs (Appendix C), 6 entrances at other places (section 5.6), 2 GEO points ruled at another ID, and 4 recorded differences (section 5.6). Every ruling is this gate's proposal unless it only restates a passed gate.

### 5.2 Result

```
Registers: MA 33, GEO 80, MP 34, MR 5, UL 58; new MP 36, new MW 9
1. Named points and lines outside the ID rows: 110 (8.3 43, B.1 14, B.2 19, C 34); resolved 110
   by kind: {'own': 38, 'mint': 43, 'part': 17, 'seal': 8, 'label': 4}
2. Gate 8 entrances: 75; parts of their own layer 69; at, in or on another ID 6
3. Points in GEO rows: 113; equal to a resolved record 56; the row's own geometry 57
4. Pairs of points within 60 m: 257. Same ID: at the same point 182; an entrance inside the place 0; two entrances of one layer 5; recorded differences ['D1', 'D2', 'D3', 'D4'] (8 pairs). Different IDs: entrances ruled at another place 17; splits sharing a point 3; ruled relations 42
   Pairs of names sharing an item: 103; automatic 78; splits 4; ruled 21
5. Rows whose names hold two or more items: 79; ruled 79; rulings by kind: {'complex': 25, 'group': 4, 'holds': 20, 'layer': 2, 'one': 25, 'split': 4}; declared single-item rows 6
6. New IDs checked: 36 MP, 9 MW
UNRESOLVED: 0
```

- **Records.** 110 = 43 + 14 + 19 + 34, all resolved: 38 are the place of an existing ID, 17 a part of one, 8 a seal object at one, 4 a local label, and 43 take a new ID.
- **Entrances.** 75 = 69 parts of their own layer + 6 at, in or on another ID's place.
- **GEO points.** 113 = 56 equal to a resolved record + 57 the row's own geometry.
- **Pairs within 60 m.** 257 = 182 with the same ID at the same point + 0 entrances inside their place + 5 pairs of entrances of one layer + 8 pairs in the recorded differences (same ID) + 17 entrances ruled at another place + 3 splits sharing a point + 42 ruled relations (different IDs).
- **Names sharing an item.** 103 = 78 resolved by the automatic rules + 4 splits + 21 ruled relations.
- **Rows whose names hold several items.** 79, every one ruled. The rulings, by kind: one 25, complex 25, holds 20, group 4, split 4, layer 2. There are 80 rulings for 79 flagged rows because MP-031's name ("portals") is ruled two places, though the name-splitter finds one item; and 6 more rows are declared single places (group 5, holds 1).

### 5.3 Merges

**No two IDs needed merging:** no pair of records within 60 m, and no pair of names sharing an item, turned out to be one place under two IDs. The merges this gate records are the 67 named records that earlier gates published without an ID and that belong to an existing ID: 38 are that ID's place, 17 a part of it, 8 a seal object at it and 4 a local label. Each is listed in Appendix A, with its point, its master reference and the ID it merges into. From now on a later gate cites the ID, not the record's old name.

### 5.4 New place IDs: MP-035 to MP-070

The 43 records with no ID of their own take 40 new IDs (3 new places, MP-043, MP-053, MP-059, were published twice, once by Gate 7 and once by Gate 8's appendix C). With the payphone and Bernie's motel at the west foot (MP-035 and MP-036), which Gate 7's section 8.3 named inside GEO-60's record, and the three splits of section 5.6, that gives 36 new MP IDs and 9 new MW IDs. Each point is copied from the gate that published it and is not moved; a critic can compare each with the "Published as" record. Each place is sited in full by the gate named, which may add its footprint but keeps the point unless that gate records a move (section 3.2, rule 6).

| ID | Place | Point (km), as published | Master reference | Area | Sources | Published as | Sited in full by |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **MP-035** | The payphone at the west foot (W) | (0.6, 29.05) | A30 60 05 | MA-19 | FG-35; MS-099; GEO-60 | Gate 7 section 8.3, "West foot W (payphone, Bernie's motel)" | Gate 56 |
| **MP-036** | Bernie's motel (its office beside the payphone) | (0.6, 29.05) | A30 60 05 | MA-19 | FG-35; MS-099; GEO-60 | Gate 7 section 8.3, "West foot W (payphone, Bernie's motel)" | Gate 56 |
| **MP-037** | The meet (M) | (3.95, 29.55) | D30 95 55 | MA-19 | FG-36; GEO-61 | Gate 7 section 8.3, "The meet M" | Gate 56 |
| **MP-038** | The finish line (L) | (4.15, 29.65) | E30 15 65 | MA-19 | FG-98; GEO-61 | Gate 7 section 8.3, "Finish line L" | Gate 56 |
| **MP-039** | The last hairpin (H) and its rail | (4.4, 29.65) | E30 40 65 | MA-19 | FG-35; FG-98; MS-099; GEO-61 | Gate 7 section 8.3, "Last hairpin H and its rail" | Gate 56 |
| **MP-040** | The start line | (7.25, 30.5) | H31 25 50 | MA-19 | FG-98; GEO-62 | Gate 7 section 8.3, "Start line" | Gate 56 |
| **MP-041** | The summit (S) | (7.6, 30.9) | H31 6 9 | MA-19 | FG-98 (story I-004); GEO-62 | Gate 7 section 8.3, "Summit S" | Gate 56 |
| **MP-042** | The L6 tea godown | (5.33, 22.3) | F23 33 30 | MA-05 | FG-47; GEO-36 | Gate 7 section 8.3, "L6 godown"; Gate 8 appendix C, "Seal L6" | Gate 31 |
| **MP-043** | The breakers' slip | (5.8, 25.8) | F26 8 8 | MA-15 | MI-146; GEO-37 | Gate 7 section 8.3, "Breakers' slip (west bank)"; Gate 8 appendix C, "GEO-37" | Gate 49 |
| **MP-044** | The Kuro-Kai's glass garage (a trophy lot) | (2.25, 20.85) | C21 25 85 | MA-07 | MI-037; GEO-41 | Gate 7 section 8.3, "Kuro-Kai glass garage (touge top)" | Gate 36 |
| **MP-045** | The spray courtyard | (1.39, 20.42) | B21 39 42 | MA-07 | MI-041; GEO-15 | Gate 7 section 8.3, "Spray courtyard" | Gate 35 |
| **MP-046** | The sea-sprayed shrines | (1.31, 20.51) | B21 31 51 | MA-07 | FG-89; GEO-15 | Gate 7 section 8.3, "Sea-sprayed shrines" | Gate 35 |
| **MP-047** | The White Hoods' swamp sawmill | (3.86, 21.22) | D22 86 22 | MA-12 | MI-026; GEO-38 | Gate 7 section 8.3, "White Hoods' sawmill" | Gate 46 |
| **MP-048** | The old customs shed with the Bratva's harbour office | (3.55, 20.78) | D21 55 78 | MA-13 | FG-55; GEO-80 | Gate 7 section 8.3, "Russia's end: customs shed and harbour office" | Gate 46 |
| **MP-049** | The Kuro-Kai towers | (7.6, 23.8) | H24 6 8 | MA-03 | FG-110; GEO-45 | Gate 7 section 8.3, "Kuro-Kai towers (high side)" | Gate 27 |
| **MP-050** | The Peninsula Club on its headland | (6.55, 21.2) | G22 55 20 | MA-03 | FG-113; GEO-45 | Gate 7 section 8.3, "Peninsula Club headland" | Gate 27 |
| **MP-051** | The Reserve's park gates | (2.9, 26.46) | C27 90 46 | MA-17 | FG-20; FG-118; GEO-51 | Gate 7 section 8.3, "Park gates" | Gate 53 |
| **MP-052** | The mud pits | (2.55, 27.93) | C28 55 93 | MA-18 | FG-118; GEO-53 | Gate 7 section 8.3, "Mud pits" | Gate 54 |
| **MP-053** | The LARPers' sheet-metal castle | (2.8, 28.15) | C29 80 15 | MA-17 | FG-118; GEO-53 | Gate 7 section 8.3, "LARPers' sheet-metal castle"; Gate 8 appendix C, "GEO-53" | Gate 55 |
| **MP-054** | The creek landing | (2.03, 28.02) | C29 03 02 | MA-18 | FG-125; GEO-54 | Gate 7 section 8.3, "Creek landing" | Gate 54 |
| **MP-055** | The pilots' station | (4.95, 16.62) | E17 95 62 | Water | FG-79; GEO-06 | Gate 7 section 8.3, "Pilots' station, breakwater end" | Gate 44 |
| **MP-056** | The Second Chance's quay | (5.6, 18.6) | F19 6 6 | Water | FG-53; GEO-11 | Gate 7 section 8.3, "Second Chance's quay, arm end" | Gate 40 |
| **MP-057** | The radar domes | (9.6, 26.5) | J27 6 5 | MA-19 | FG-29; FG-114; GEO-72 | Gate 7 section 8.3, "Radar domes" | Gate 58 |
| **MP-058** | The Sector 51 hangar (L8) | (10.5, 32) | K33 5 0 | MA-20 | FG-61; GEO-76 | Gate 7 section 8.3, "Sector 51 hangar"; Gate 8 appendix C, "Seal L8" | Gate 58 |
| **MP-059** | Nereid Station | (3.47, 18.2) | D19 47 20 | MA-12 | MI-108; GEO-09; GEO-42 | Gate 7 section 8.3, "Nereid Station"; Gate 8 appendix C, "MI-108" | Gate 44 |
| **MP-060** | The trig pillar on the Reserve knoll | (2.3, 27.45) | C28 30 45 | MA-17 | MI-123; GEO-51 | Gate 7 section 8.3, "Knoll and MI-123 pillar" | Gate 53 |
| **MP-061** | The container crane yard | (3.95, 17.55) | D18 95 55 | MA-12 | FG-56; GEO-03 | Gate 7 section 8.3, "Container crane yard" | Gate 44 |
| **MP-062** | The dam | (6.92, 32.05) | G33 92 05 | MA-19 | MI-169; GEO-70 | Gate 7 B.1, "Dam" | Gate 56 |
| **MP-063** | The Bell Crater (Test Crater 7) | (10.6, 29.5) | K30 6 5 | MA-20 | MI-051; GEO-78 | Gate 7 B.1, "Bell Crater" | Gate 58 |
| **MP-064** | The ghost mining town | (11, 32.9) | L33 0 9 | MA-19 | MI-166; GEO-79 | Gate 7 B.1, "Ghost town" | Gate 58 |
| **MP-065** | The Trailer Park's mud strip (the ultralight strip) | (2.25, 27.85) | C28 25 85 | MA-18 | Gate 4 rule 18.6 (AIR-23); GEO-53 | Gate 7 B.1, "Ultralight strip on the Trailer Park's bench" | Gate 18 |
| **MP-066** | The Air Force Base runway | (6.05, 17.4), (9.05, 17.4) | G18 05 40 to J18 05 40 | MA-09 | GEO-48; Gate 4 rule 18.1; row 29 | Gate 7 B.2, "The base runway" | Gate 43 |
| **MP-067** | The coastal airfield's civil runway (its strip, with the end safety areas) | (7, 19.6), (10.9, 19.6) | H20 0 6 to K20 9 6 | MA-32 (ends: MA-10, MA-32) | GEO-48; Gate 4 rule 18.2 | Gate 7 B.2, "The civil runway" | Gate 43 |
| **MP-068** | The barber's next door to the tailor's shop | (9, 21.85) | J22 00 85 | MA-06 | FG-38 (split from MP-020) | split from MP-020 | Gate 33 |
| **MP-069** | Chandlery Mile | (6.66, 20.8) | G21 66 80 | MA-08 | MI-107 (split from MP-023) | split from MP-023 | Gate 37 |
| **MP-070** | The harbour steps (the tender's landing) | (3.2, 18.85) | D19 20 85 | MA-12 | FG-112 (split from MP-028) | split from MP-028 | Gate 17 |

**The area of MP-055 and MP-056.** Gate 7 section 8.3 gives both points the area "Water": the pilots' station at the breakwater's end and the Second Chance's quay at the arm's end stand on structures in the water. For the gazetteer's area column (Gate 96), this gate proposes MA-30 for MP-055: the station stands on the breakwater in the bay, and Gate 1's MA-30 row names the pilots among the bay's presences, while the ground stays Little Italy's (FG-79, FG-100). It proposes MA-10 for MP-056, since Gate 1's MA-10 row includes "the Second Chance's quay at the end of the Marina, which is no house's (FG-53)". Gate 98 may write the two areas into Gate 7's section 8.3.

### 5.5 New way IDs: MW-001 to MW-009

Gate 7's appendix B.2 drew nine ways as lines and named them, without IDs. Each takes an MW ID here, with its line exactly as published. The network and area gates draw them in full.

| ID | Way | Line, as published | Ends, master reference | Sources | Published as | Drawn in full by |
| --- | --- | --- | --- | --- | --- | --- |
| **MW-001** | The docks road | 7 vertices, from (3.55, 20.78) to (4.2, 17.35) | D21 55 78 to E18 20 35 | B6 item 6; FG-117 | Gate 7 B.2, "The docks road" | Gate 46 |
| **MW-002** | The freight line | 4 vertices, from (3.55, 20.78) to (4.1, 22.35) | D21 55 78 to E23 10 35 | B6 item 6 | Gate 7 B.2, "The freight line" | Gate 16 |
| **MW-003** | The bench road | 5 vertices, from (8.35, 28.2) to (9.1, 24.6) | I29 35 20 to J25 1 6 | GEO-64 | Gate 7 B.2, "The bench road" | Gate 14 |
| **MW-004** | The bench track | 4 vertices, from (8.35, 28.2) to (9.1, 29.05) | I29 35 20 to J30 10 05 | GEO-64 | Gate 7 B.2, "The bench track" | Gate 19 |
| **MW-005** | The scrub road | 12 vertices, from (9.1, 24.6) to (10.5, 32) | J25 1 6 to K33 5 0 | GEO-73; FG-29 | Gate 7 B.2, "The scrub road" | Gate 58 |
| **MW-006** | The drag avenue | 6 vertices, from (7.4, 20.85) to (9.1, 24.6) | H21 40 85 to J25 1 6 | GEO-46; FG-119 | Gate 7 B.2, "The drag avenue" | Gate 42 |
| **MW-007** | The bluff's direct road | 4 vertices, from (3.1, 19.95) to (2.25, 20.85) | D20 10 95 to C21 25 85 | Gate 6 section 6.5 | Gate 7 B.2, "The bluff's direct road" | Gate 14 |
| **MW-008** | The bluff's back road | 5 vertices, from (2.25, 20.85) to (1, 22.45) | C21 25 85 to B23 00 45 | Gate 6 section 6.5; MR-01 | Gate 7 B.2, "The bluff's back road" | Gate 14 |
| **MW-009** | The Incline Road | 2 vertices, from (5.95, 23.7) to (5.66, 22.7) | F24 95 70 to F23 66 70 | MI-069; MP-012, MP-013 | Gate 7 B.2, "The Incline Road" | Gate 15 |

### 5.6 Splits, entrances, recorded differences and the moved place

**Splits.** Four of Gate 7's MP rows each named two things that stand apart, so the name held two places under one ID. Three are split here: the ID stays with the place that keeps the published point, and the other place takes a new number. The fourth, MP-031, keeps its ID for the river tunnel's west portal; its east portal is ruled a part of UL-20, the tunnel's layer.

| ID | Gate 7's name | Point | New or other ID | Ruling |
| --- | --- | --- | --- | --- |
| MP-020 | Tailor's shop and barber (FG-38) | (9, 21.85) | MP-068 | MP-020 keeps the tailor's shop; the barber's next door is MP-068 |
| MP-023 | Charter Row and Chandlery Mile (MI-088, MI-107) | (6.66, 20.8) | MP-069 | MP-023 keeps Charter Row; Chandlery Mile is MP-069 |
| MP-028 | Corrections pier and harbour steps (FG-90, FG-112) | (3.2, 18.85) | MP-070 | MP-028 keeps the corrections pier; the harbour steps are MP-070 |
| MP-031 | River tunnel portals (MS-104) | (5.75, 26.1) | UL-20 | MP-031 keeps the west portal, where its point stands (MS-104's ribbon); the east portal is a part of UL-20 |

**Entrances ruled at another ID's place.** Gate 8 lists every entrance under its layer. These 6 entrances stand at, in or on a place that has its own ID, and are cited there:

| Layer | Entrance, as Gate 8 names it | Point | Master reference | Stands | Note |
| --- | --- | --- | --- | --- | --- |
| UL-02 | Steel street door, sealed (L1) | (5.250, 23.300) | F24 250 300 | is MP-011 | the street door is MP-011's place |
| UL-05 | The kiosk stair's foot, in the first car (the doorman) | (3.808, 25.447) | D26 808 447 | is UL-04 | UL-04's kiosk stair: one stair serves both |
| UL-09 | Cellar stair from the brownstone's back room (FG-116) | (4.300, 24.300) | E25 300 300 | in MP-010 | in the brownstone's back room |
| UL-15 | The tube's arrival station | (10.450, 30.800) | K31 450 800 | is UL-14 | T1, the tube's end, is UL-15's arrival station |
| UL-20 | West portal (MP-031 is 57 m away) | (5.7980, 26.1306) | F27 7980 1306 | is MP-031 | the west portal is MP-031 (recorded difference D1) |
| UL-48 | From the quarry lake | (1.400, 32.000) | B33 400 000 | in GEO-68 | from the water of the quarry lake |

**Recorded differences.** In these cases two passed gates publish two points for one ID, a few metres apart. Neither point moves here. The table says which governs and who aligns the other:

| Difference | ID | The two published points | Apart | Which governs, and who fixes it |
| --- | --- | --- | --- | --- |
| D1 | MP-031 | MP-031 (5.75, 26.1) and UL-20 west portal (5.7980, 26.1306) | 57 m | Both stand as published. Gate 15 fixes the portal and its tunnel alignment together; the ID stays MP-031. |
| D2 | UL-27 | Gate 6 and Gate 7's outfall (3.75, 20.95) and Gate 8's (3.750, 20.960) | 10 m | Gate 6 gave the point as 'near'; Gate 8's point, on the shore, governs, and Gate 8 hands it to Gate 17. |
| D3 | MP-051 | Gate 6's gates (2.9, 26.44) on the park edge and Gate 7's (2.9, 26.46) | 20 m | Gate 7's point, inside MA-17, is the one checked; Gate 53 fixes the gates on the edge. |
| D4 | GEO-11 | the Marina arm's root: Gate 6's (6.10, 18.00) and Gate 7's (6.14, 18) | 40 m | Gate 7's point is the one checked against MA-10; Gate 40 fixes the root. |

**The moved place.** Gate 6 GEO-60 proposed the debtor racer's garage at about (0.90, 28.95); the story thread's ruling of 7 December put it beyond E; Gate 7 version 3 moved it to (4.10, 29.75) (MC-10, OQ-143). One place, one ID: MP-001.

### 5.7 The check is sensitive

`test_dupes10.py` removes each ruling in turn, runs the check, and expects it to fail. It then plants two faults: a new place moved by 1 m, and a new ID that repeats MP-034's place.

```
baseline unresolved: 0
rulings removed one at a time: 233; each made the check fail: 233
planted faults caught: new MP moved 1 m: True; new ID repeats MP-034: True
```

Every ruling is needed, and both faults are caught. So acceptance (3) holds: one place, one ID.

## 6. Street-naming style per area (acceptance 2)

### 6.1 The rules (proposal)

These rules bind every street, road, square, bridge, trail, water lane and station name that a later gate gives, and every other place name the map itself coins. Names that the GDD, the story or the sandbox already own are ruled in sections 6.4 and 6.5.

- **N1. Nothing real.** No real trademark, brand, product, model, title (film, book, game, song, show), organisation or agency is used as a name or as the distinctive part of one.
- **N2. No famous real street or place.** No street, district or venue that the public knows by name is copied, in any language (no Wall Street, no Kokusai-dōri, no Calle Ocho). A plain name that many towns share (Concord Avenue, Calle del Sol) is allowed when no famous one owns it; the web screen of N13 decides, and records near-hits.
- **N3. No people.** No street or place is named after a person, real or fictional. A later gate that wants a fictional founder's name records the person and screens the name under N13 first. Parodies stay fictional, and no parody's name goes on a street.
- **N4. Owned names stay with their owners.** A name that the GDD, the story or the sandbox owns (Hype Row, the Rigged Palazzo, the Peninsula Club) is used only for the thing it names, where that thing stands.
- **N5. Nothing above the line on the Era 1 map.** No street, sign or label names an Era 2 thing (Gate 9's rule 8). Street names are the same in both eras; an Era 2 venue's own name appears only on the Era 2 map.
- **N6. No house, faction or crew.** No street is named after a house, faction, crew or company, since holdings change (FG-04; Gate 67). The houses' grounds speak through their area's style instead.
- **N7. Stein Island takes functional designations only** (Runway 07/25, Battery Road, Main Gate), which name or imply nothing else. No name anywhere uses Bates, Thayer, Epstein or Stein, or names Troop 66 or any scout.
- **N8. Foreign names** are written in the community's own language as its people would sign them, with correct diacritics (Callejón, Ishigantō, Sango-dōri) and a transliteration for Russian, and each carries its meaning in the gazetteer (section 6.3).
- **N9. American spelling on signs** (Armory, Harbor, Colorway), as the GDD's own names are spelled (OQ-154). The documents keep British spelling.
- **N10. Each name fits its area** (section 6.2). A street that crosses an area border changes its name at the border, so that every crossing is a sharp contrast, as FG-02 asks of the city (proposal).
- **N11. Unique across the city.** No two streets share a name or a distinctive part; a different suffix (Bollard Street, Bollard Row) or a translation (Calle del Sol, Sun Street) does not make a name different, and neither name's distinctive part, nor its meaning, may sit inside the other's (Stone Lantern Steps beside Lantern Alley; version 2). Each number names one street in the city (section 6.4.1). The exceptions are designations inside one site (Taxiway Alpha, Berth 12) and a station named after the street above it (Survey Street Station).
- **N12. Short.** At most 24 characters on the sign, spaces included.
- **N13. Screened before use.** Every later gate runs `names10.py`'s clash check (the sandbox bible's C1.6) on its new names, searches each exact name on the web with its trade or kind (C1.1 and C1.5), and records every near-hit, as section 6.6 does.

### 6.2 Styles and sample names, area by area

Each area's style follows its culture as canon and the GDD give it (the Source column). Every sample passes rules N1 to N12 by script (section 6.6). The samples are examples for the area gates to start from, not a full list of streets: the area gates (21 to 65) and Gate 14 give the real names, in the same style, through the checklist of section 6.7. Numbered streets fit their area where canon puts them (N10): the downtowns (MA-01 and MA-03) may carry numbered avenues, signed by the ordinal alone, and the Hood (MA-02) numbered streets that take Street, as section 6.4.1 rules (version 2).

| Area | Its culture | Source | Naming style | Sample names (meaning) |
| --- | --- | --- | --- | --- |
| **MA-01** Old Downtown | The old city: Gothic belfries and gargoyles, the cathedral, the National Guard Armory, and brownstone enclaves wrapped by skyscrapers | FG-50, FG-66; roadmap Gate 22 | English names from the church, the armory, the old trades and the 1891 survey (MI-123); Row, Lane, Court and Steps for the old grain. Numbered avenues, signed by the ordinal alone, where canon puts them: Fifth and Sixth, if Gate 14 puts them here (FG-122; section 6.4.1) | Steeple Row; Lamplighter Lane; Chantry Street; Gargoyle Court; Armory Street; Survey Street; Cathedral Steps |
| **MA-02** The Hood ("Rich Ghetto") | Crumbling brick projects beside 26-inch gold-rim shops and velvet lounges; the Crown's ground | FG-104, FG-58 | The block's own pride and flash, in plain English: cloth, chrome rims, Sunday clothes; never a house's or a person's name. Numbered streets take Street, as canon's Ninth Street does (DOS-51; section 6.4.1) | Velour Row; Satin Lane; Spinner Avenue; Mink Lane; Bassline Boulevard; Whitewall Corner; Sunday Best Street |
| **MA-03** New Downtown | The neutral money district: the Central Reserve vaults, supertowers, the Bates tower, the Peninsula Club | FG-05, FG-42, FG-43, FG-45 | Money and glass: banking, market and modern-tower words; Avenue and Street for the grid. Numbered avenues, signed by the ordinal alone, where canon puts them: Fifth and Sixth, if Gate 14 puts them here (FG-122; section 6.4.1) | Bullion Street; Escrow Street; Glass Avenue; Atrium Row; Skyway Avenue; Dividend Avenue; Ticker Tape Row |
| **MA-04** Hype Row | The sneaker trade's strip on three borders | FG-13; Gate 1 section C (presence: sneaker trade) | Sneaker-trade words that are no brand (restock, lace, queue, resale, colorway), for the side streets; the strip itself is Hype Row | Restock Row; Lace Lane; Queue Street; Resale Court; Tongue & Heel Alley; Colorway Court |
| **MA-05** Chinatown | The canyon between the downtowns: wet markets, firework warehouses, mahjong rooms, the bonded tea godown | FG-11, FG-47, FG-101; roadmap Gate 30 | The market's trades in English, and a Cantonese name where the street would carry one, glossed; Alley and Steps for the canyon | Lantern Alley; Paper Kite Alley; Godown Steps; Mahjong Row; Firecracker Row; Hoi Fung Street (Sea Breeze Street); Tea Clipper Lane |
| **MA-06** The Billionaire Cliffs | "The hill": walled coastal compounds, private drives, helipads and radar domes, neutral by the Banker's wish | FG-05, FG-06, FG-40 | Plain private-estate names that say nothing of who lives there (Drive, Road, Lane), with dry satire allowed | Gatehouse Drive; Seawatch Lane; High Wall Road; Offshore Drive; Private Road; Upper Ridge Road |
| **MA-07** Little Okinawa | On the coastal bluff: sea-sprayed shrines, Shisa clay roofs, lantern izakayas and karate dojos | FG-17, FG-89 | Okinawan and Japanese words of the shrine, the street and the sea, with macrons and a gloss; "-dōri" for a main street | Shisa Gate Street (Guardian Lion Gate Street); Ishigantō Corner (Spirit Stone Corner); Sango-dōri (Coral Street); Sanshin Lane (Three-String Lane); Eisā Steps (Drum Dance Steps); Habu Lane (Viper Lane) |
| **MA-08** Paradise Strip | Turquoise water, palm-lined neon boulevards, white-sand beaches, tiki lounges, midnight bonfires; the Rigged Palazzo | FG-94, FG-52 | Neon, beach and luck words; Boulevard and Mile for the strip | Neon Palm Boulevard; Jackpot Row; Tiki Lane; Bonfire Beach Road; Seashell Mile; Lucky Seven Boulevard; Cabana Row |
| **MA-09** The Coastal Air Force Base | A military base on Paradise Strip, with its runway | FG-21; Gate 4 rule 18.1 | Plain base words and designations (Hardstand Road, Taxiway Alpha); designations repeat only inside the base | Hardstand Road; Taxiway Alpha; Ordnance Road; Fuel Farm Road; North Gate Road; Motor Pool Road |
| **MA-10** Latin Town and the Marina | Villas, roofs and canals, salsa alleys, Hacienda Blanca and the customs shed on the Marina | FG-14, FG-54; roadmap Gate 40 | Spanish names of the water, the music and the sun (Calle, Paseo, Puente, Callejón, Plaza), glossed | Canal de los Pelícanos (Pelicans' Canal); Paseo del Muelle (Pier Promenade); Puente de los Remos (Oars Bridge); Callejón Clave (Clave Alley); Calle del Sol (Sun Street); Plaza de la Marea (Tide Square) |
| **MA-11** El Barrio | The neighbourhood beside Latin Town, where the street racers are | FG-15, FG-119; Gate 1 section C (presence: street racers) | Spanish names from the garage and the quarter-mile, glossed | Avenida Velocidad (Speed Avenue); Calle Pistón (Piston Street); Callejón del Taller (Workshop Alley); Plaza de las Llantas (Tyre Square); Calle Bujía (Spark Plug Street); Avenida del Arranque (Launch Avenue) |
| **MA-12** The Docks | Rusted container cranes, fish markets, naval destroyer piers, the breakwater and the union crews | FG-56, FG-27, FG-122 | Working harbour words in English: bollards, hawsers, manifests, stevedores | Bollard Street; Hawser Lane; Manifest Row; Stevedore Street; Dry Dock Street; Capstan Way |
| **MA-13** Russia, the Bratva's end of the docks | The Bratva's end of the docks, with its harbour office up iron stairs in an old customs shed | FG-26, FG-55, FG-57 | Russian words of the harbour and the north, transliterated, with English street words, glossed | Yakornaya Street (Anchor Street); Berezovy Lane (Birch Lane); Polyarnaya Quay (Polar Quay); Rybny Row (Fish Row); Kranovaya Street (Crane Street); Samovar Lane |
| **MA-14** Little Italy | On the docks and harbour: tugs, pilots, cranes and union crews; the espresso court and the market street | FG-16, FG-100; roadmap Gate 47 | Italian harbour words of the old fleets (Via, Vicolo, Salita, Calata), glossed | Via della Lampara (Lamp-Net Street); Vicolo delle Vele (Sails Alley); Salita dei Pescatori (Fishermen's Climb); Piazzetta del Faro (Lighthouse Square); Calata dei Rimorchiatori (Tugboat Quay); Bocce Lane |
| **MA-15** The Iron Cradle | Tenements, cast-iron rail trestles, sunken viaducts, 80-foot car canyons and the oldest foundry | FG-65, FG-28, FG-96 | Foundry and rail words: clinker, crucible, ingot, trestle, cupola | Clinker Street; Crucible Row; Trestle Road; Ingot Alley; Viaduct Road; Foundry Lane; Cupola Street |
| **MA-16** The Powderkeg Quarter | An avenue between the garment and diamond districts, the Chosen Ones on one side and the Cave Emirate on the other | FG-18 | Gunpowder and fuse words, with a straight face (Concord Avenue); neither side's faith or faction is named | Concord Avenue; Powder Street; Matchlock Lane; Tinderbox Row; Fuse Alley; Flint Court |
| **MA-17** The Overgrown Reserve | A manicured city park whose gates give way, 200 yards in, to fog-choked redwood switchbacks | FG-20, FG-93 | Park and woods words: gates, ferns, moss, deadfall, the fog line; Trail, Path and Loop | Park Gate Drive; Fern Hollow Trail; Mossbank Path; Deadfall Ridge Trail; Bandstand Loop; Fogline Trail |
| **MA-18** The Makeshift Trailer Park | Squatted double-wides, blue tarps and mud pits deep in the woods | FG-19, FG-93 | The park's own make-do words, as the residents would paint them | Blue Tarp Lane; Propane Row; Satellite Dish Way; Extension Cord Alley; Cinder Block Court; Bottle Cap Loop |
| **MA-19** The mountains, the mountain district and the mountain road | The racing crews' mountain road, and the high country of elk, bighorn and cougar, with its lodge and old mine | FG-07, FG-35, FG-98; MI-087; MI-174 | Plain mountain words and fire-road numbers: lookouts, notches, passes, meadows | Lookout Road; Notch Road; Bighorn Pass; Elk Meadow Road; Fire Road 9; Lost Lode Road |
| **MA-20** Sector 51 Outskirts | Arid scrubland mesas behind the mountains: craters, radar domes and the old test range | FG-07, FG-61, FG-114 | Test-range designations and desert words; no word above the Era 1 line | Range Road 7; Mesa Loop; Blockhouse Road; Dunefield Track; Saltpan Road; Telemetry Road |
| **MA-21** The industrial corridor (Bates) | Bates Chemicals and Pharmaceuticals ringing the industrial corridor: transfer yards, tank farms, the salt works | FG-44; roadmap Gate 64 | Plant and rail-yard words; no Bates name on any street | Transfer Yard Road; Reagent Street; Tank Farm Road; Siding Road; Salt Works Lane; Landfill Road |
| **MA-22** Supermax Island and the Annex | The offshore prison: its ferry dock, the rocks below it, the sea gate and the federal Annex | FG-22, FG-63, FG-80 | Prison-service designations | Ferry Dock Road; Perimeter Road; Sally Port Road; Annex Road; Watchtower Road |
| **MA-23** Stein Island | An island built to be held: an airstrip, a missile battery, a contractor garrison, guest villas, and a main gate above the beach | FG-23, FG-108 | Functional designations only (N7), which name or imply nothing else | Runway 07/25; Battery Road; Garrison Road; Landing Road; Main Gate; Villa Road; Airstrip Road |
| **MA-24** Offshore waters: the shelf, the bar, wrecks and shoals, the outer anchorage, the drowned canyon, the Trench, the Maelstrom, the ship's station | The shelf, the bar, the wrecks and shoals, the outer anchorage and the Trench | FG-24, FG-79, FG-109 | Seamen's names for banks, reefs, ledges and buoys | Gull Shoal; Hard Luck Reef; Drowned Man's Bank; Fiddler's Ledge; Outer Bar Buoy 3 |
| **MA-25** Underground: the old subway line, Sunken Station Zero, sewers, flood tubes, catacombs, storm drains, smuggling and quarry tunnels | The old subway, Sunken Station Zero, sewers, flood tubes, catacombs and storm drains | FG-67, FG-68, FG-116 | Engineering designations; a station takes the name of the street above it | Survey Street Station; Line 1; Trunk Sewer 3; Storm Drain 12; Adit 4 |
| **MA-26** Seabed | The seabed, part of the game world in Era 1, with its wrecks, shoals and real sea life | FG-95, FG-109; MI-082 | Divers' names for the seabed's places; the Standing Room keeps its dark joke (D-58) | The Standing Room; Urchin Flats; Chain Gully; Ballast Field; Kelp Cathedral |
| **MA-27** The garment district | The garment trade on the Powderkeg's west side | FG-18; Gate 1 section C (presence: garment trade) | Tailoring and mill words | Selvage Street; Bobbin Lane; Buttonhole Row; Hemline Alley; Thimble Court; Dye Works Road |
| **MA-28** The Diamond District | The diamond trade on the Powderkeg's east side | FG-18; Gate 1 section C (MA-28 row) | The stone trade's words | Carat Street; Loupe Lane; Facet Court; Bourse Street; Setters' Row; Bezel Alley |
| **MA-29** The river district | The Mayor's "river district", with a road tunnel finished six years ago and never opened | FG-30; MS-104 | River-bank and ribbon-cutting words | Ribbon Street; Tunnel Approach Road; Weir Street; Towpath Lane; Barge Row; Ferryman's Steps |
| **MA-30** The bay and harbour (water) | The harbour water: ferries and pilots | FG-79, FG-100; Gate 1 section C (presence: ferries, pilots) | Names of water lanes, reaches and berths | The Fairway; Breakwater Reach; Pilots' Reach; Turning Basin; Berth 12 |
| **MA-31** The river (water) | River traffic and the drawbridge that rises on a timetable | FG-31 | The river's reaches | Heron Reach; Oxbow Reach; Willow Reach; Mudbank Reach; Drawbridge Reach |
| **MA-32** The coastal airfield | Civil aviation: the civil ramp, the VIP hangar and the cargo apron | Gate 1 section C (MA-32 row, from roster v3) | Plain airport words | Terminal Drive; Cargo Apron Road; Hangar Row; Ramp Road; Windsock Lane |
| **MA-33** The junkyard | The Scrappers' junkyard in the Iron Cradle | MD-01 ("the junk yard"); GDD p6; MI-079 | Car-part and crusher words | Crusher Lane; Hubcap Alley; Axle Row; Fender Court; Tailpipe Road |

### 6.3 Gazetteer of foreign words

The samples use 52 foreign words (Spanish 23, Italian 14, Russian 5, Okinawan 5, Japanese 2, Cantonese 2, Spanish and Italian 1) and 231 English words, all declared in `names10.py`; a sample with an undeclared word fails. The foreign words and their meanings:

| Word | Language | Meaning |
| --- | --- | --- |
| arranque | Spanish | launch, the start of a drag race (also a starter motor) |
| avenida | Spanish | avenue |
| berezovy | Russian | birch (adjective) |
| bocce | Italian | lawn bowls |
| bujía | Spanish | spark plug |
| calata | Italian | quay (the harbour word of Genoa) |
| calle | Spanish | street |
| callejón | Spanish | alley |
| canal | Spanish | canal |
| clave | Spanish | the clave, the two sticks and rhythm of Caribbean music |
| de | Spanish | of |
| dei | Italian | of the |
| del | Spanish and Italian | of the |
| della | Italian | of the (feminine) |
| delle | Italian | of the (feminine plural) |
| dōri | Japanese | street, avenue |
| eisā | Okinawan | the drum dance of Okinawa's Obon, danced through the streets |
| faro | Italian | lighthouse |
| fung | Cantonese | wind (hoi fung, sea breeze) |
| habu | Okinawan | the Okinawan pit viper |
| hoi | Cantonese | sea (hoi fung, sea breeze) |
| ishigantō | Okinawan | the stone tablet set at a T-junction to stop wandering spirits |
| kranovaya | Russian | crane (adjective) |
| la | Spanish | the |
| lampara | Italian | lamp-net, the lamp-lit night fishing of the old fleets |
| las | Spanish | the |
| llantas | Spanish | tyres |
| los | Spanish | the |
| marea | Spanish | tide |
| muelle | Spanish | pier |
| paseo | Spanish | promenade |
| pelícanos | Spanish | pelicans |
| pescatori | Italian | fishermen |
| piazzetta | Italian | small square |
| pistón | Spanish | piston |
| plaza | Spanish | square |
| polyarnaya | Russian | polar (adjective) |
| puente | Spanish | bridge |
| remos | Spanish | oars |
| rimorchiatori | Italian | tugboats |
| rybny | Russian | fish (adjective) |
| salita | Italian | a street that climbs |
| sango | Japanese | coral |
| sanshin | Okinawan | the three-stringed lute of Okinawa |
| shisa | Okinawan | the guardian lion-dog set on Okinawan gates and roofs |
| sol | Spanish | sun |
| taller | Spanish | workshop |
| vele | Italian | sails |
| velocidad | Spanish | speed |
| via | Italian | street |
| vicolo | Italian | alley |
| yakornaya | Russian | anchor (adjective) |

### 6.4 Names already in the game

The map's own documents and the story thread already name these streets, routes, squares and piers, and the crews' grounds that are not streets. Each keeps its name. Its source fixes its area, and the area gate draws it. Section 6.5 rules on the ones that are real-world names.

| Name | Source | Area | Note |
| --- | --- | --- | --- |
| Hype Row | FG-13 (GDD p9) | MA-04 | The strip itself |
| Charter Row | MP-023; MI-088 | MA-08 | The charter pier's row (MP-023 keeps it) |
| Chandlery Mile | MP-069; MI-107 | MA-08 | Split from MP-023 (section 5.6) |
| The Long Walk | MI-004 | MA-15 to MA-12 | The heavy-haul boulevard from the foundry to the harbour |
| Cold Row | MI-006 | MA-12 to MA-14 | The covered alley that joins the three cold rooms |
| The Cloud Line | MI-008 | Citywide | A route, not a street; no sign |
| The Gorge Line | MI-010 | MA-06 to MA-05 | A wingsuit line (Gate 73), not a street; no sign |
| The Pneumatic Line | MI-015 | Underground | The tube (UL-14) |
| The Burning Plaza | MI-027 | MA-03 | A public square |
| The Tiger Line | MI-038 | MA-10 | The tiger's run over the clay roofs, not a street |
| The Hop Strip | MI-039 | MA-02 | The Crown's boulevard of hop pits |
| The Espresso Court | MI-040 | MA-14 | A public square |
| The Pylon Line | MI-046 | MA-21 to MA-12 | A power line and its cleared easement, not a street |
| The Broken Lane | MI-058 | MA-24 and MA-26 | Where the shipping lane crosses the Trench lip: a water lane (GEO-26) |
| Pier 13 | MI-059; GDD p20 | MA-12 | A pier (the story thread, OQ-155); Gate 45 |
| Pier 7 | FG-56, FG-122 (story I-104); MS-019 | MA-12 | A pier, not a street (baseline L-05; the story thread, OQ-155); Gate 45 |
| Pier 04 | MG-092, MG-166 (GDD p24); MF-114 | MA-12 (or MA-13; OQ-01) | A pier, the Bratva freighter's berth (SEA-15); Gate 45 |
| Cardinal Block and Cobalt Court | MS-054 (Inventory M-C1N-23) | MA-02 (OQ-58) | Two rival crews' blocks, not streets (the story thread, OQ-155); Gate 25 |
| Old/New Bridge Canyon | FG-11 (GDD p7) | MA-05 | GDD only, not adopted as a place: Chinatown's ground, which the baseline reads as the canyon between Old and New Downtown (L-14); it names no bridge and no street |
| Fifth | FG-122 (story I-146); MS-143 (story I-137) | MA-01 or MA-03 (FG-122) | Canon. An avenue, signed "Fifth" (section 6.4.1); Gate 14 draws it |
| Sixth | MS-143 (story I-137); the story thread, OQ-155 | Beside Fifth, in the same area | Canon. A separate avenue, side by side with Fifth, signed "Sixth" (section 6.4.1); Gate 14 draws it |
| Ninth Street | DOS-51 (the story thread, OQ-155) | MA-02 (the Hood, baseline L-11) | Canon. A street, signed "Ninth Street" (section 6.4.1); Gate 25 draws it |
| The Rivet Line | MI-068 | MA-15 | A skate line over roofs and a trestle, not a street |
| The Incline Road | MI-069 (Gate 7); MW-009 | MA-05 | Section 5.5 |
| The Two-Bay Row | MI-099 | MA-11, MA-02, MA-14 and MA-04 | Rows of two-bay shopfront plots on four strips; the strips keep their own names |
| The Clean Money Road | MI-111 | MA-03, MA-01, MA-08 and the roads to MA-32 | A convoy route from the fronts to a counting bank and the dealer, not a street |
| The Pleasure Pier | MI-145 | MA-08 | The Penny Arcade's pier; the idea is held for later (Rachel's steer, 06:48Z) |
| The Idols' Road | MI-159 | Seven areas, to the harbour pier (FG-74) | A trail of seven idols, not a street; the idea is held for later (Rachel's steer, 06:48Z) |
| The Brass Steps | MI-160 | MA-01, MA-02, MA-03, MA-08, MA-10 and MA-14 | Five trails of brass dance-step plates in the pavement, not streets |
| The Ore Line | MI-191 | MA-19 to MA-12 | The ropeway, from the mountains to the docks; no street |
| Frontier Street, Main Street and Stand-In Avenue | MI-076 | The backlot (MA-01 and MA-15 fringe) | Film-set streets inside the dead studio; Gotham Street is renamed (S02) |
| The Beltway | FG-32 (spine section 3) | Citywide | Gate 13 |
| The mountain road | FG-07; GEO-59 | MA-19 | A description in canon, and the road's working name |
| Condemned Plaza | MG-154 (GDD) | Open (OQ-25) | GDD only, not adopted as a place in the baseline (the story thread, OQ-155): Cradle Carnage's map name, Era 2 (Gate 9 rule 8) |

**The story thread's answer to OQ-155** (9 December 2026, 00:06Z) is the authoritative list of the streets that story canon names, and version 2 takes it whole. It makes three streets canon: Ninth Street in the Hood, from DOS-51 ("a five a.m. warrant on the Hood's Ninth Street"), and Fifth and Sixth, "two streets side by side" (story I-137, M-C3-08.S1), where "The survivor's people hide in a laundromat on Fifth, and the tip line sends the patrol to Sixth." It adds that "Canon does not fix their district". FG-122 already makes Fifth "a New Downtown or Old Downtown avenue for Gate 14". The answer also names the GDD's names that the baseline has not adopted as places, and the street names the story's Gate 10 proposes (version 1, under review). Those are not canon yet. The map lists them so that no map name takes them, and they stay pending under R-9 until the story's gate passes:

| Name | Source | Status |
| --- | --- | --- |
| Condemned Plaza | GDD p20; MG-154 | GDD only, not adopted as a place |
| Old/New Bridge Canyon | GDD p7; FG-11 (baseline L-14) | GDD only, not adopted as a place |
| Apex Street Council | the Sovereign Crown's GDD subtitle; no street adopted | GDD only, not adopted as a place |
| Larkspur Avenue | DOS-77; Old Downtown | Proposed by the story's Gate 10 version 1, under review: pending (R-9) |
| Larkspur Elementary | DOS-77 | Proposed by the story's Gate 10 version 1, under review: pending (R-9) |
| Osgood Street | DOS-66; Old Downtown | Proposed by the story's Gate 10 version 1, under review: pending (R-9) |
| Upshaw Street | DOS-61, DOS-82 | Proposed by the story's Gate 10 version 1, under review: pending (R-9) |
| Larch Street | DOS-80 | Proposed by the story's Gate 10 version 1, under review: pending (R-9) |

The answer also says which names are not streets: Hype Row, Paradise Strip, Diamond District, Cobalt Court, Cardinal Block, Midnight Highway Runners, Midnight Street Stunters, Thunder Alley (districts, crews and a boat maker), and Pier 7 and Pier 13, which are piers. All 21 names are in `names10.py`'s clash list, so no sample or later name may repeat them (N4, N11).

#### 6.4.1 Canon's numbered streets: how they are signed (proposal)

Canon names three numbered streets and gives the full form of only one. The map rules how all three are signed, under rules N1, N2 and N13. Canon is silent on the signs, so this is the gate's decision, marked a proposal under MD-12's rule that the program does not wait (Rachel may veto it):

1. **A number names one street.** The numbers are canon's (N4). Each names one street in the whole city (N11): there is one Fifth, one Sixth and one Ninth, and no later gate uses those numbers again with another suffix. There will be no Fifth Street in the Hood and no Ninth Avenue downtown.
2. **Fifth and Sixth are avenues, side by side.** FG-122 makes Fifth an avenue in Old or New Downtown for Gate 14, and the story's answer puts Sixth beside it. Gate 14 draws them as two separate, parallel avenues a block apart, in the same downtown (MA-01 or MA-03, its choice under FG-122), with the heavy traffic on Fifth (story I-146). The laundromat on Fifth and the patrol sent to Sixth are then one street apart, which is the false tip's whole trick (I-137; MS-143).
3. **Their signs read the ordinal alone.** The street sign, the minimap and the HUD read **Fifth** and **Sixth**, as canon's own lines say them ("Heavy traffic on Fifth"), and the gazetteer gives the kind, avenue. The full forms fail N2. Fifth Avenue and Sixth Avenue are famous avenues of Manhattan, and Sixth Street is Austin's entertainment district, each with its own encyclopaedia entry (section 6.6). `names10.py` bans all three forms and checks the signed ones.
4. **Ninth Street keeps canon's form.** It is a street in the Hood (MA-02), signed **Ninth Street**, as DOS-51 writes it. The web screen finds no famous owner for it, and it is canon's own name in any case (N4).
5. **Later numbered streets.** Any further numbered avenue in the downtowns is signed by its ordinal alone, and any further numbered street in the Hood takes Street. Each uses a number not yet used (N11) and is screened under N13.
6. **FG-122 stands.** Fifth stays an avenue in Old or New Downtown, for Gate 14, which is all FG-122 fixes. Only the sign's wording is new, and FG-122 does not fix it, so this contradicts no passed gate and needs no register row. Gate 98 may add to FG-122's note that Fifth is signed by its ordinal alone (Gate 10 section 6.4.1).

### 6.5 Hollister Peak and the other real-world names (the sweep)

**Hollister Peak is renamed Highwatch Peak.** Gate 6 took the name from MI-087 for the summit (GEO-66) and the lodge (GEO-67). Gate 6's first critic noted that it is a real peak's name (O-7), and Gate 6 passed the question on: "Gate 10 may rename it (a1 O-7)". It is worse than a near-hit, because Hollister is also a famous clothing brand, so the name fails N1 and N2. **Highwatch Peak** keeps the idea's meaning, since MI-087's fire lookout on the summit "sees the whole city and the sea". The lodge becomes **Highwatch Peak Lodge**. GEO-66 and GEO-67 keep their IDs (section 3.2, rule 7), and Gate 98 changes the two labels in Gates 6, 7 and 8 and in the idea ledger.

**The sweep.** `names10.py` searches every map file for 32 kinds of real-world name, each with its own pattern, and finds 1,062 hits. A broad scan of the same files for 212 real brands, makers, models, titles, places, organisations and people then finds 1,048 hits, and every one of them falls inside a ruled row (unruled: 0). Where the sandbox bible has already ruled on a name, the ruling follows it. Its rows are named in the last column, and its open rows stay open with their owner.

| Row | Name, as earlier gates write it | What it is | Owner | Hits | Files (hits) | Ruling | Sandbox row |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S01 | Hollister Peak, Hollister Peak Lodge | A real peak in California and a famous clothing brand | Map (MI-087's name; Gate 6 section 8) | 7 | gate-06 5, gate-07 1, map 1 | Renamed **Highwatch Peak** and **Highwatch Peak Lodge**; GEO-66 and GEO-67 keep their IDs | - |
| S02 | Gotham Street (MI-076) | A comic publisher's famous fictional city | Map | 1 | map 1 | Renamed **Stand-In Avenue** | - |
| S03 | The Cement Garden (MI-082; GEO-09) | A 1978 novel's title | Map | 6 | gate-06 3, gate-09 1, map 2 | Design label only; in game it is **the Standing Room**; the joke and the dead stay (D-58) | - |
| S04 | Kessel Lock & Safe (MI-124; MP-007) | A surname; a planet's name in a film series | Map | 12 | gate-05 1, gate-07 3, gate-08 4, gate-09 2, map 2 | Stands: a founder's surname on a lock shop, with nothing of the film; near-hit recorded; Gate 52 runs C1.1 in the lock and safe trade; no street takes the name | - |
| S05 | Fata Morgana (MI-166) | A real kind of mirage; also titles | Map | 10 | gate-06 3, gate-09 1, map 6 | Stands in its ordinary meaning (the mirage); no place is named for it | - |
| S06 | Broken Arrow (MI-171, MI-200; UL-47) | A military code phrase for a lost nuclear weapon; film titles | Map | 11 | gate-06 1, gate-08 4, gate-09 1, map 5 | Design label only; in game the find is "the casing" (MD-13) | - |
| S07 | Hangar 18-B (MG-035; MI-017, MI-056) | A 1980 film's title and a UFO legend | GDD (Rachel) | 25 | gate-01 1, gate-02 2, gate-04 5, gate-05 1, gate-09 7, map 9 | Design label only (sandbox A1; Gate 9 rule 8). The base numbers its hangars plainly and Gate 43 does not use 18 (OQ-153, decided under MD-12) | - |
| S08 | Central Park (FG-93, a GDD quote) | A real park | GDD (quote) | 8 | gate-01 5, gate-02 1, gate-07 1, gate-08 1 | Quote only; the area is the Overgrown Reserve, and no label says Central Park | - |
| S09 | Owl Grove (MG-043; MI-020, MI-066, MI-149) | A parody of a real private club's camp | GDD (Rachel) | 26 | gate-02 5, gate-04 5, gate-05 1, gate-09 4, map 10, 01 1 | Stands: the parody has its own name and names no person or club; its rites stay (D-58) | - |
| S10 | Starlight Lanes (MG-151; MI-031) | A common name of real bowling alleys | GDD | 23 | gate-02 6, gate-03 2, gate-05 1, gate-09 8, map 5, 01 1 | Stands; near-hit (single local venues); Gate 47 re-screens | - |
| S11 | Hacienda Blanca (MG-164; MI-030, MI-038) | Spanish common words | GDD | 16 | gate-02 3, gate-05 1, gate-07 1, gate-09 4, map 6, 01 1 | Stands (kept by the sandbox bible; its homage question is with Rachel) | section E |
| S12 | The Rigged Palazzo (FG-52; MI-011, MI-065) | An Italian common word | GDD | 34 | gate-01 9, gate-02 5, gate-03 13, gate-05 1, gate-06 1, gate-09 1, map 2, 01 2 | Stands (cleared by the sandbox bible) | section F |
| S13 | The Night Stalker (MG-148; MI-008, MI-030, MI-057) | A real killer's press nickname | Rachel, through the story thread | 30 | gate-02 7, gate-03 3, gate-04 1, gate-09 10, map 6, 01 3 | Open (sandbox section F). The map names no place or route for him: MI-008 is the Cloud Line and its 3 AM route | section F |
| S14 | The Castellano Commission (FG-27 and others; nine MI ideas) | A real crime family's surname and a real body's name | Story thread | 35 | gate-01 4, gate-02 4, gate-03 7, gate-04 4, gate-08 1, gate-09 1, map 14 | Open (sandbox section F). No street or place takes the name; Little Italy's names are harbour words | section F |
| S15 | BlackStone (FG-32 and others) | Close to a real investment firm's name | Story thread and Rachel | 90 | gate-01 9, gate-02 3, gate-03 26, gate-04 16, gate-05 3, gate-06 1, gate-07 2, gate-08 6, gate-09 3, map 17, 01 4 | Stands until Rachel rules (sandbox XO-24 proposes Slatehouse Asset Group); no street takes it | XO-24 |
| S16 | The Peninsula Club (FG-45, FG-113; MP-050) | A famous hotel brand's name | Story thread and Rachel | 52 | gate-01 8, gate-02 6, gate-03 4, gate-05 1, gate-06 3, gate-07 8, gate-08 5, map 16, 01 1 | Stands until Rachel rules (sandbox XO-16 proposes the Cornerstone Club); MP-050 keeps the canon name; no street takes it | XO-16 |
| S17 | Rookwood Manor (GDD p4; MI-007, MI-008, MI-052, MI-070, MI-125) | An English place-name word; a pottery maker's name | GDD and story canon | 54 | gate-01 5, gate-02 5, gate-03 1, gate-05 2, gate-06 1, gate-07 1, gate-08 6, gate-09 17, map 14, 01 2 | Stands (common words; the sandbox cleared Rookwood Court) | section E |
| S18 | The Crater Graboids (MG-054; UL-16; MI-029, MI-051) | A film series' creature | GDD | 52 | gate-01 3, gate-02 8, gate-07 1, gate-08 12, gate-09 19, map 8, 01 1 | Design label only; the Era 2 name is the sandbox's "Crater Sappers" (XO-15, open); nothing shows on the Era 1 map (Gate 9 rule 8) | XO-15 |
| S19 | Winnebagos (MG-055; MI-029, MI-050, MI-060) | A trademark | GDD | 17 | gate-02 4, gate-03 2, gate-05 1, gate-09 1, map 8, 01 1 | In game: motorhomes (sandbox XO-26); map labels say "motorhome circles" | XO-26 |
| S20 | Polaroids (MG-143, GDD p13; MI-046, MI-077) | A trademark | GDD | 6 | gate-02 1, map 5 | In game: instant photos (sandbox section F) | section F |
| S21 | Crown Vics (MG-113; ES-045; MI-018) | A car model | GDD | 4 | gate-02 1, gate-09 1, map 2 | In game: ex-police sedans (sandbox section E; XO-36 for the Men In Suits' cars) | XO-36 |
| S22 | Boeing 747 skybridges (FG rows; Gate 2; eight MI ideas) | A maker and a model | GDD | 36 | gate-01 2, gate-02 4, gate-04 10, gate-08 2, gate-09 2, map 15, 01 1 | In game: jumbo-jet skybridges (sandbox XO-14) | XO-14 |
| S23 | Segway (MI-012) | A trademark | Map (MI-012's text) | 1 | map 1 | In game: a balance scooter | - |
| S24 | DARPA (Gate 1 OQ-12; Gates 8, 9; MI-002) | A real agency | GDD | 23 | gate-01 2, gate-02 2, gate-08 11, gate-09 6, map 1, 01 1 | Design label only; in game "a black-budget defence lab" (sandbox section F) | section F |
| S25 | Girl Scouts (a GDD quote in Gate 2) | A real organisation | GDD (quote) | 1 | gate-02 1 | In game: Troop 66, or "the scouts" (sandbox section E) | section E |
| S26 | Arkham, Scarface, Tremors, Tony Hawk, X-Games (design notes) | Titles, and a real person, used as design notes | Map ideas' notes; Rachel's MD-01 | 28 | gate-02 1, gate-09 2, map 23, 00 1, 01 1 | Design labels only (sandbox A1); no place takes them; MI-038's "Scarface throne" is the narco throne in game | section B |
| S27 | Wangan (Gate 2: "Chinatown Wangan rotaries") | A common Japanese word; a famous expressway's nickname | GDD | 1 | gate-02 1 | Stands (cleared by the sandbox bible); never a street name (N2) | section F |
| S28 | Real aircraft, boats, cars and machines in Gate 4's data and the roster's names | Real makers, models and events | Gate 4's sizing references; the roster (story thread) | 117 | gate-02 2, gate-03 6, gate-04 80, gate-06 1, gate-08 3, gate-09 1, map 23, 00 1 | Design references only; no place takes a model's name; roster names with model codes are the roster's (sandbox A2 and XO-14 put them to the story thread) | XO-14 |
| S29 | Die Glocke and the Chrononauts (MG-098, MG-216) | A real wartime legend | GDD | 19 | gate-02 3, gate-04 1, gate-08 3, gate-09 7, map 5 | Design labels only; Era 2. The Era 1 label at the site is the sign "Test Site 7, Keep Out" (Gate 9 rule 8 and ES-105); GEO-78 calls the crater Test Crater 7 | - |
| S30 | GDD creatures and things: Atlantis, the Kraken, the Megalodon, Kuthulu, the Wolfman, the Blob, Ruby, Chopper; "dual Berettas" (a GDD quote in MI-042) | Myth, folklore, an extinct animal, film echoes, a gun maker | GDD, roster and sandbox | 261 | gate-01 9, gate-02 39, gate-04 5, gate-05 1, gate-06 3, gate-08 12, gate-09 80, map 109, 01 3 | Not map names; Era 2 names stay off the Era 1 map (Gate 9 rule 8); the sandbox renames where needed (XO-31, the Slurry) | XO-31 |
| S31 | GDD Appendix C.10 store names (MG-224 to MG-240; ES-151): Overwatch Outfitters, the Pull-A-Part Cathedral, Redline Supply, Atelier Veloce, Fathom & Co., Wingman Aviation | A game title, a salvage-yard chain, a parts brand, a car model's name, a dive-watch line, flight schools | GDD (Rachel); in-game names are the sandbox's | 45 | gate-01 3, gate-02 7, gate-04 5, gate-08 4, gate-09 13, map 13 | The map's rows cite the GDD's names; signs use the sandbox bible's: Overlook Outfitters (XO-20), the Salvage Cathedral (XO-25), Tachline Supply, Atelier Fibra, Sounding & Co., Prop & Rudder Aviation. No street takes them | section E |
| S32 | Common-word names that real venues also use: the Moonglow Pavilion (MI-065), the Alcazar Theatre (MI-090), the Valentine Academy (MI-160); and the dune sea (GEO-75, a lower-case description) | A 1930s song's title; a Spanish word for a palace that many old theatres took; a common name; capitalised, a desert in a film series | Map (adopted ideas; Gate 6) | 11 | gate-05 1, gate-06 2, map 8 | Stand: common words in their ordinary meaning, near-hits only. The area gates re-screen each under C1.1 when they site it. The dune sea stays a description, never a label or sign (MA-20's sample is Dunefield Track) | - |

Three renames come out of the sweep: Hollister Peak to **Highwatch Peak** (S01), Gotham Street to **Stand-In Avenue** (S02), and, in the game only, the Cement Garden to **the Standing Room** (S03), with its dark joke and its dead kept (D-58). The other rows keep the owner's name as a design label, use the sandbox's in-game name, or stand as near-hits, as each row says. Four rows stay open with their owners, and the map uses the canon name until they rule: the Night Stalker (S13), the Castellano Commission (S14), BlackStone (S15) and the Peninsula Club (S16).

### 6.6 Script checks and the web screen

`names10.py` checks every sample against rules N1 to N12 (the banned lists, the vocabulary, the Stein Island designations, uniqueness, the 24-character limit). It then runs the clash check against every name already in the game: the map's registers (areas, places, ways, features, layers, GDD items, story locations, era states and idea titles) and every capitalised name in the map, story and sandbox files. A sample fails if its distinctive part repeats another name's, or if the whole name is within two letters of one, unless the repeat is ruled deliberate. Version 2 adds three checks. The clash list now holds the 21 names of the story thread's answer to OQ-155 (section 6.4). The signed forms of canon's numbered streets must pass the banned lists (N2). And no sample's distinctive part, or its meaning, may sit word for word inside another sample's (N11, a1 M-7). Titles of ideas the critics declined are not names in the game and are left out.

```
Areas with samples: 33 of 33; samples: 197 (per area 5 to 7)
Longest sign: 24 characters (limit 24)
Foreign words declared and used: 52; English words: 231
Clash check: compared with 8294 names (1024 register names, 7567 capitalised names in 31 files); repeats ruled deliberate 5; names sharing a common word 254; unruled clashes 0
Owned names in the clash list (story thread's answer to OQ-155): 21; numbered-street signs passing N2: 3 (Fifth, Sixth, Ninth Street)
N11 translations and contained parts: pairs ruled 1; unruled 0
Real-name sweep: 32 rulings; hits 1062; broad scan hits 1048; not ruled on 0
ERRORS: 0
```

The 5 deliberate repeats (4 samples) name the place they serve:

| Sample | Area | Repeats | Ruling |
| --- | --- | --- | --- |
| Lost Lode Road | MA-19 | The Lost Lode (MI-174); Lost Lode (gate-07_district_layout.md) | deliberate: the road up to MI-174's Lost Lode mine (UL-45) |
| Annex Road | MA-22 | The Annex (gate-01_map_baseline.md) | deliberate: the road to the Annex (MA-22) |
| Pilots' Reach | MA-30 | The pilots' station (MP-055) | deliberate: the reach the pilot boats run from MP-055, the pilots' station |
| Cargo Apron Road | MA-32 | Cargo Apron (gate-04_vehicle_terrain.md) | deliberate: the road to the coastal airfield's cargo apron (Gate 4) |

The containment check keeps 1 pair, with its reason. Seven samples that it caught were renamed instead (the header note lists them):

| Samples | Ruling |
| --- | --- |
| Cathedral Steps and Kelp Cathedral | kept: the steps name the cathedral they serve (FG-50); the Kelp Cathedral is a dive site on the seabed, not a street, and says so in its first word |

The 254 names that share a common word with a sample (a "Road" or a "Lane" beside other words) are near-hits, not clashes, as C1.1 has it.

`test_names10.py` plants fourteen faults, one at a time: a real name, a famous street, a house's name, an Era 2 name, a Stein Island name that is not a designation, a repeat with a new suffix, a 25-character sign, an undeclared word, an existing name, a name two letters from an existing one, and a sweep row that finds nothing. Version 2 adds three: a meaning contained in another sample's name (version 1's Tōrō Steps), a repeat of a name the story owns, and a numbered street signed Fifth Avenue. Each is caught:

```
baseline errors: 0
  real name: caught
  famous street: caught
  house name: caught
  Era 2 name: caught
  Stein Island name: caught
  suffix repeat: caught
  25 characters: caught
  undeclared word: caught
  existing name: caught
  two letters from an existing name: caught
  translation contained in another sample: caught
  repeat of a name the story owns (pending): caught
  sweep row found nowhere: caught
  numbered street signed Fifth Avenue: caught
planted faults caught: 14 of 14
```

**The web screen (C1.1 and C1.5).** The samples most likely to meet a real name were searched on the web by their exact name, 41 searches covering about 65 names, on 8 December 2026 and, for the rows marked version 2, on 9 December 2026. Four samples were replaced before the scripts ran their final checks, two because they failed N2 and two as a precaution, and the replacements were searched in turn; the rest stand, with their near-hits recorded. The four replaced names are now on `names10.py`'s banned list, so that no later gate brings them back. Version 2 screened the forms of canon's numbered streets, of which three fail N2 and are banned too, and the nine new samples. One candidate, Vicolo dei Gozzi, was dropped because Gozzi is a famous surname (N3):

| Searched (exact name) | Found | Ruling |
| --- | --- | --- |
| Barracks Row (MA-09) | A named historic street in Washington, D.C. (8th Street SE), with its own encyclopaedia entry | Fails N2. Replaced by **Motor Pool Road** (no real road of note found; "motor pool" is the ordinary military word) |
| Radiator Road (MA-33) | No road of that name; the word is the first half of the town's name in a famous animated film about cars | Replaced by **Tailpipe Road** as a precaution, because MA-33 is a car-junk area (a Colorado off-road trail is called Tailpipe: near-hit) |
| The Narrows (MA-31) | A famous real strait: New York Harbor's Narrows, crossed by the Verrazzano-Narrows Bridge, with its own encyclopaedia entry | Fails N2. Replaced by **Mudbank Reach** (no place of that name found), the reach where MI-168's bore leaves its salvage on the mudbanks |
| Severnaya Quay (MA-13) | The word is ordinary Russian ("northern"), but Severnaya is the satellite control centre of a 1995 spy film and a famous level of its 1997 video game | Replaced by **Polyarnaya Quay** (Polar Quay) as a precaution, as Gotham Street is renamed (S02). Polyarnaya Street is an ordinary street name in Moscow and other Russian cities, with no famous owner: near-hit |
| Hoi Fung Street (MA-05) | No street of that name; a housing estate (Hoi Fung Centre) and a path in Hong Kong use the words | Stands; near-hit (common Cantonese words) |
| Sango-dōri (MA-07) | No street of that name found; Naha's famous street is Kokusai-dōri, which N2 bans | Stands |
| Bighorn Pass (MA-19) | A pass and trail in Yellowstone National Park | Stands; near-hit (plain words, little known) |
| Fern Hollow Trail (MA-17) | Several park trails in the United States carry the name | Stands; near-hit (common name, none famous) |
| Deadfall Ridge Trail (MA-17) | Trails named Deadfall; a 2012 film and an area in a survival game use the word | Stands; near-hit (the word in its ordinary meaning, fallen timber) |
| Sunday Best Street (MA-02) | No street; a television singing contest is called Sunday Best | Stands; near-hit (the phrase in its ordinary meaning) |
| Neon Palm Boulevard (MA-08) | No street; neon palm-tree signs are sold as decor | Stands; near-hit |
| Calle del Sol (MA-10) | Common in Spanish towns; Madrid's famous square is the Puerta del Sol, a different name | Stands; near-hit |
| Concord Avenue and Skyway Avenue (MA-16, MA-03) | Ordinary streets in Massachusetts and Ontario | Stand; near-hits |
| Kelp Cathedral (MA-26) | A common description of a kelp forest; no place of that name found | Stands; ordinary meaning |
| The Standing Room (MA-26) | A bar in New York has the name; "standing room only" is a common phrase | Stands; near-hit |
| Highwatch Peak (GEO-66) | No peak or brand of that name found | Stands |
| Paper Kite Alley, Lantern Alley, Mahjong Row, Firecracker Row, Tea Clipper Lane, Godown Steps (MA-05) | No street of these names found | Stand |
| Shisa Gate Street, Habu Lane, Sanshin Lane (MA-07) | No street of these names found | Stand |
| Velour Row, Bassline Boulevard (MA-02); Ticker Tape Row, Escrow Street, Bullion Street, Dividend Avenue (MA-03); Restock Row, Tongue & Heel Alley (MA-04) | No street or brand of these names found | Stand |
| Jackpot Row, Lucky Seven Boulevard, Seashell Mile, Tiki Lane, Cabana Row, Bonfire Beach Road (MA-08) | No street of these names found; bars called Lucky 7 are common | Stand |
| Gatehouse Drive, Seawatch Lane, Offshore Drive (MA-06) | No street of note found | Stand |
| Plaza de la Marea, Callejón Clave, Avenida Velocidad (MA-10, MA-11); Piazzetta del Faro, Calata dei Rimorchiatori (MA-14) | Ordinary words; no famous street found | Stand |
| Tinderbox Row, Matchlock Lane (MA-16); Mossbank Path (MA-17) | No street of note found (Mossbank is a small Canadian town) | Stand |
| Gull Shoal, Hard Luck Reef, Drowned Man's Bank, Fiddler's Ledge (MA-24); Urchin Flats, Chain Gully (MA-26) | No feature of note found | Stand |
| Steeple Row, Chantry Street, Gargoyle Court, Lamplighter Lane (MA-01) | Ordinary English street names; none of note | Stand |
| Stand-In Avenue (MI-076) | No street of note found | Stands |
| Fifth Avenue; Sixth Avenue (version 2) | Famous avenues of Manhattan, each with its own encyclopaedia entry; Sixth Avenue is also the Avenue of the Americas | Fail N2. Not used: Fifth and Sixth are signed by their ordinals alone (section 6.4.1); both forms are on the banned list |
| Sixth Street (version 2) | The entertainment district of Austin, Texas, with its own encyclopaedia entry, and a historic district on its east end | Fails N2. Not used; on the banned list |
| Fifth Street (version 2) | Many towns; Dayton's Fifth Street is one of the American Planning Association's Great Streets (2015) | Not used (Fifth is signed alone); near-hit |
| Ninth Street (MA-02, version 2) | Many streets and small historic districts (Cincinnati, Minneapolis, Lafayette), gathered on a disambiguation page; no famous owner. Philadelphia's market on 9th Street goes by the Italian Market | Stands: canon's own name (DOS-51, N4); near-hit |
| Fifth, Sixth (the ordinal alone, version 2) | Ordinary words; no street signed so found | Stand |
| Eisā Steps (MA-07, version 2) | No street of that name found | Stands (replaces Tōrō Steps, whose meaning repeats Lantern Alley) |
| Fuse Alley (MA-16, version 2) | No street of that name; "Fuse" names club nights and a festival | Stands; near-hit (replaces Spark Alley, which Calle Bujía translates) |
| Vicolo delle Vele (MA-14, version 2) | No vicolo of that name found; Venice has a Calle delle Vele, a different street in a different city | Stands; near-hit (replaces Vicolo del Sale, which repeats Salt Works Lane) |
| Vicolo dei Gozzi (version 2) | Gozzi is the surname of two famous Venetian writers | Not used (N3): it would read as a family's alley |
| Via della Lampara (MA-14, version 2) | No street of that name found; La Lampara is a common restaurant name | Stands; near-hit (Via Lampara, with its article) |
| Avenida del Arranque (MA-11, version 2) | No street of that name found | Stands (replaces Avenida Cuarto de Milla, whose correct form, Avenida del Cuarto de Milla, has 27 characters) |
| Hardstand Road (MA-09, version 2) | No road of note found; hardstand is the ordinary word for a paved standing for aircraft or vehicles | Stands (replaces Apron Road, contained in Cargo Apron Road) |
| Canal de los Pelícanos (MA-10, version 2) | No canal of that name found | Stands (replaces Canal de las Palmas, whose meaning repeats Neon Palm Boulevard) |
| Oxbow Reach (MA-31, version 2) | No reach of that name found; oxbow is the ordinary river word, and many lakes, parks and refuges use it | Stands; near-hit (replaces Upper Reach, contained in Upper Ridge Road) |
| Ballast Field (MA-26, version 2) | Ballast-stone piles are an ordinary sight at old wreck sites; no named site found | Stands; ordinary meaning (replaces Bottle Field, contained in Bottle Cap Loop) |

### 6.7 Checklist for later gates

A gate that names a street, road, square, bridge, trail, water lane, station or other place works through this list and records the result in its own record:

1. The name fits the area's style (section 6.2). A street that crosses an area border changes its name there (N10).
2. It names no real brand, product, title, organisation or famous place (N1, N2), and no person, real or fictional, unless the person is recorded first (N3).
3. It names no house, faction, crew or company (N6), and nothing owned by the GDD, the story or the sandbox except the thing itself (N4).
4. It names nothing above the Era 1 line (N5). An Era 2 venue's name appears only on the Era 2 map.
5. On Stein Island it is a functional designation, and nowhere does it use Bates, Thayer, Epstein, Stein, Troop 66 or a scout's name (N7).
6. A foreign name is in the community's language, with diacritics or a standard transliteration, and its meaning goes into the gazetteer (N8). The sign is in American spelling (N9).
7. The name is unique in the city, suffixes and translations included (N11), and at most 24 characters long (N12).
8. Run `names10.py` with the new names added as samples. The clash check must report no unruled clash; record every deliberate repeat with its reason (N13, C1.6).
9. Search the exact name on the web with its kind ("… Street", "… Trail") and with "brand", and search any surname-like word with "real" and "killer" (C1.1, C1.5). Record near-hits; a famous match fails.
10. Give the name to its MW or MP row, with its master reference, its area and its source or decision.

## 7. C0, conflicts and open questions

### 7.1 C0 (a) to (g)

| Criterion | How this gate meets it |
| --- | --- |
| (a) Every place has an ID, a grid reference and a source or decision | This gate puts no new place on the map: it re-labels. It gives IDs to the 33 places and 9 ways that passed gates drew and named without one, and to the 3 places split from MP rows (sections 5.4 to 5.6). Each has its published point or line, now with its master reference, its sources and the gate that sites it in full. Every earlier grid reference converts to the master grid (section 4), so R-5's provisional references are now final |
| (b) No contradiction without a register entry | One entry: MC-17, chart datum, where Gate 6's definition and Gate 8's reading differ (section 7.2). The renames change names, not places, and contradict no canon. Gate 6 itself passed Hollister Peak's name to this gate. Gotham Street (MI-076) and the Cement Garden (MI-082) are adopted map ideas' names, not canon, and the Cement Garden stays as a design label. Every name owned by the GDD, the story or the sandbox stands as its owner's, with in-game names where the owner has set them (section 6.5). The areas proposed for MP-055 and MP-056 fill the gazetteer's column, and Gate 7's "Water" stands. Canon's numbered streets keep their canon: Fifth stays FG-122's avenue in Old or New Downtown, Sixth stands beside it, and Ninth Street stands in the Hood. Only the signs' wording is ruled here, which no source fixes (section 6.4.1) |
| (c) Every GDD item carries its 19.4 row and era; nothing above the line on the Era 1 map | This gate adds no GDD item. The GDD names it rules on keep the eras that Gate 2 carries: MG-035, row 30 (Era 2, the saucer; the hangar stands, Closed, in Era 1, ES-051); MG-054, rows 48 and 105 (Era 2); MG-098, row 79 (Era 2); MG-148, row 117 (Era 2, parked); MG-151, row 120 (Era 2, parked; the alley stands in Era 1); MG-164, row 123 (Era 2, the arena; the estate stands in Era 1); MG-216, rows 44, 30 and 63 (Era 2). MP-063 is the fenced crater of row 43, Era 1, with the Bell (rows 44 and 79) Era 2 (ES-105). Rule N5 keeps every Era 2 name off the Era 1 map: the Era 1 sign at the crater reads "Test Site 7, Keep Out" (Gate 9, ES-105) |
| (d) Numbers add up | References: 2,973 = 289 + 1,542 + 1,092 + 50, and the table's 3,656 rows = 2,973 references + 683 other tokens. Points with digits: 2,181 = 282 + 853 + 497 + 549 by number of digits. Records: 110 = 43 + 14 + 19 + 34 = 38 + 43 + 17 + 8 + 4. Entrances: 75 = 69 + 6. GEO points: 113 = 56 + 57. Pairs within 60 m: 257 = 182 + 0 + 5 + 8 + 17 + 3 + 42. Name pairs: 103 = 78 + 4 + 21. New MP: 36 = 33 + 3. Samples: 197 over 33 areas. The self-check (section 9) re-adds these by script |
| (e) Passed gates stand; story sources at standing revisions or marked pending | No place moves: the conversion is the identity, and check 6 of section 5.1 shows that every new ID's point or line equals the published one. Gates 1 to 9 stand. MC-17 changes no figure in Gate 8. It reads Gate 6's depths as Gate 6 defined them, and three margins fall to the gates that build those places. Gate 8's acceptance (2), "Depths do not collide", still holds, because the river tunnel's roof stays below the river bed. The renames are labels, which Gate 98 rewrites. Story facts reach this gate through the passed gates' FG and MS rows and, in version 2, through the story thread's answer to OQ-155 (9 December 2026, 00:06Z), the authoritative source for canon's street names. The names that the story's Gate 10 only proposes are listed as pending (section 6.4), not used. The story files listed in section 1.1 were read only for their ID prefixes and capitalised names. Its DOC-04 copy is revision 197, older than the standing one, so a later revision may add names, and each later gate's clash check (N13) reads the current files. The sandbox's files are its drafts at the copy time; its bible's rulings are cited by row, so they can be checked against later versions. OQ-155 is closed by the story thread's answer |
| (f) Proposals marked, not presented as canon | These are this gate's proposals: the master grid; the engine units; chart datum (MC-17); the ID rules and the MW scheme; every new ID, every ruling in `rulings10.py`, and the areas for MP-055 and MP-056; Point Zero as the survey's origin; rules N1 to N13, the styles and every sample; and the renames. Rachel's OQ-153 and OQ-154 were decided under MD-12 and are marked so. The signing of canon's numbered streets (section 6.4.1) is a proposal under MD-12's rule that the program does not wait. The story's proposed street names are marked pending (section 6.4). The sandbox's open rows stay open with their owners (S13 to S16) |
| (g) Adopted ideas that name this gate are carried with their Fix lines | A word-bounded search of the idea ledger finds 13 mentions of Gate 10 on 12 lines, each read by hand (table below). Of these, 7 name the story program's Gate 10, whose ruling 8 decides Troop 66's presence, and are not this gate. The rest name this gate. MI-123's landing line, proposal and critics' lines are carried in section 2.6: the proposal to make Point Zero the master origin is declined with its reason recorded, and critic A's, B's and C's lines are met there. Session 3's rule that "Grid references wait for Gates 7 and 10" is met by section 4, and session 5's note 5 for Rachel is decided in section 2.6. No other adopted idea names this gate |

| Line | Entry | Text | Which Gate 10 | This gate |
| --- | --- | --- | --- | --- |
| 696 | MI-057 (index row) | / MI-057 / Cookie Season / Citywide (Gate 80) / 2 (Era 1 per Gate 10) / Fixed cookie-table pads at the city's hottest | Story Gate 10 (its ruling 8 on Troop 66's presence): the index row of MI-057 | Not this gate |
| 710 | MI-031 The Picture Window | ague team (p15) is an Era 2 sub-game matter, and its presence follows Gate 10's ruling 8. The idea is kept clear of MI-006 and | Story Gate 10's ruling 8 (MI-031's canon check) | Not this gate |
| 712 | MI-031 The Picture Window | s a grounded alley. Fix: the Troop 66 league team stays unsited until Gate 10's ruling 8. Critic B, Yes: The window delivers p1 | Story Gate 10's ruling 8 (MI-031's critic A Fix) | Not this gate |
| 776 | MI-037 The Trophy Lots | of FG-33. No Troop 66 lot is sited, and the troop's racing is left to Gate 10 and Rachel. | Story Gate 10 and Rachel (the troop's racing, MI-037's canon check) | Not this gate |
| 991 | MI-057 Cookie Season | front of corner shops. Whether tables stand on them in Era 1 follows Gate 10's ruling 8 (row 76). Era 2: cookie season, six we | Story Gate 10's ruling 8 (MI-057's Era line) | Not this gate |
| 996 | MI-057 Cookie Season | r supplied by the player. Rows 76 and 77 (Era 1 presence and arms are Gate 10's). The troop's warehouse belongs to TX-22's stag | Story Gate 10 (rows 76 and 77, MI-057's canon check) | Not this gate |
| 998 | MI-057 Cookie Season | d 20.3 says the truce holds throughout. Table sites belong to SYS-19 (Gate 10) first. Fix: drop the season, defer counts. | Story Gate 10 (SYS-19, MI-057's critic C Fix) | Not this gate |
| 1039 | Session 3 (7 December 2026, about 01:05Z to 01:19Z), on Rach | e scene. Troop 66 is in none of these ideas. Grid references wait for Gates 7 and 10, and every distance is provisional until Gate 5 f | This gate: session 3's rule "Grid references wait for Gates 7 and 10" | Carried: section 4 converts every grid reference |
| 2096 | MI-123 The Benchmarks | a Cliffs garden wall, the bluff, and an Iron Cradle foundry chimney. Gates 10, 11, 65, 77, 81 and 92. | This gate: MI-123's Where it lands | Carried: section 2.6 |
| 2107 | MI-123 The Benchmarks | ), and the paper map gains that district's 1891 overlay. Proposal for Gate 10: Point Zero becomes the master grid's origin, so | This gate: MI-123's proposal that Point Zero be the master grid's origin | Declined with its reason: section 2.6 |
| 2112 | MI-123 The Benchmarks | e 81; no seal, old line or ring shown. Era 1 sheet collecting and the Gate 10 origin stay proposals. Critic B, Yes: Brass surve | This gate: MI-123's critics A and C | Carried: both Fix lines (section 2.6) |
| 2112 | MI-123 The Benchmarks | words; no sheet shows a seal interior or the old line. Point Zero is Gate 10's call. | This gate: MI-123's critics A and C | Carried: both Fix lines (section 2.6) |
| 2653 | Session 5 notes for Rachel | 5. **MI-123** proposes that the master grid's origin (Gate 10) be the 1891 survey's Point Zero at City Hall. Th | This gate: session 5's note 5 for Rachel on MI-123 | Decided: section 2.6 |

### 7.2 Conflict MC-17: chart datum

| ID | Conflict | Map source | Story source | Raised with | Status |
| --- | --- | --- | --- | --- | --- |
| MC-17 | Chart datum. Gate 6 (passed) gives depths "below chart datum (about the lowest spring low water)", with a spring range of about 4.5 m, "so every depth Gate 4 asks for holds at low water". Gate 8 (passed) reads the same depths "below chart datum, which is taken as mean sea level". On Gate 6's own figures (GEO-08 dries about 1 m and is covered about 3.5 m; GEO-05's bar is 17.5 m and GEO-12's canals 4 m, exactly Gate 4's minimums in rules 17.1 and 17.8), the depths hold at spring low water only if chart datum lies about half the spring range, 2.25 m, below mean sea level. Gate 8's reading would leave each 2.25 m short at spring low water | Gate 6 section 2 (Datums), GEO-05, GEO-08, GEO-12, GEO-33; Gate 8 section 1.2 and section 4.5, UL-35, UL-36, UL-43; Gate 4 rules 17.1, 17.3 and 17.8 | None (map only) | Gates 15, 17, 40, 41, 45, 61 and 98 | Decided by Gate 10 on the passed gates' own figures (proposal): chart datum = mean sea level − 2.25 m; heights stay metres above mean sea level. No layer moves and no figure is rewritten here. Consequences for the gates that build the places: Gate 15 checks the river tunnel's least cover under the bed, now 0.75 m (bed −5.25 m, roof −6.0 m MSL); Gate 45 deepens Sub-Pen 09 (UL-35) to give rule 17.3's 11 m over the blocks at spring low water (9.75 m at the published floor); Gates 40 and 41 deepen the Eclipse's pen (UL-36) to give rule 17.8's 4 m (3.75 m at the published floor, which lies above the canal's bed). Gate 17 applies the tide to every channel and berth, and Gate 61 to the seabed. Gate 98 rewords Gate 8 section 1.2's datum sentence. Gate 10 section 2.5 and `datum10.py` give the figures |

### 7.3 New open questions: OQ-153 to OQ-155

| ID | Question | Owner | Working assumption | Rows |
| --- | --- | --- | --- | --- |
| OQ-153 | The GDD names "Hangar 18-B" (MG-035, p5). The name is also a 1980 film's title and a famous UFO legend's. Does the base's hangar carry that name on its sign? | Rachel (the GDD's owner). **Decided under MD-12 by working assumption, 8 December 2026; it stands until she vetoes it** | No. "Hangar 18-B" stays in the map's registers as a design label, as the sandbox's A1 label rule does with design notes, and Gate 9's rule 8 already keeps the saucer's name off the Era 1 map. On the base the hangars carry plain numbers, and Gate 43 does not use 18. The hangar stands in Era 1 as a closed military hangar like its neighbours (ES-051) | S07; MG-035; ES-051 |
| OQ-154 | Which spelling do the game's own names use: signs, labels, minimap names and the gazetteer's names? | Rachel (the GDD's owner). **Decided under MD-12 by working assumption, 8 December 2026; it stands until she vetoes it** | American spelling, as the GDD's own names are spelled ("Harbor Bayou", "Harbor Patrol"; Armory, Colorway). The program's documents keep British spelling in their prose | N9; every sample in section 6.2 |
| OQ-155 | Does story canon name any street, road, square or bridge that the map does not yet carry? | Story thread. **Closed 9 December 2026 by the story thread's answer (00:06Z)** | Version 1 assumed none beyond the FG and MS rows, and the answer corrects it. Canon names Ninth Street in the Hood (DOS-51), and Fifth and Sixth side by side (I-137), district not fixed. Condemned Plaza, Old/New Bridge Canyon and the Apex Street Council are the GDD's only, not adopted as places. Larkspur Avenue, Osgood Street, Upshaw Street and Larch Street are proposed by the story's Gate 10, not yet canon. Section 6.4 carries them all, and section 6.4.1 rules the numbered streets' signs. Each canon name is an owned name (N4): it keeps its name, and the area gate gives it an MW or MP row | Section 6.4; 6.4.1; N4; FG-122; MS-143 |

Two older questions are touched. OQ-61 (where City Hall stands) also fixes Point Zero's master point (section 2.6). OQ-113 (the 404.6 km² surface, decided under MD-12) fixes the grid's extent (section 2.2).

### 7.4 Findings ledger rows

| Row | Finding | What this gate does |
| --- | --- | --- |
| MF-169 | MC-07 was not entered in the conflict register | The scheme table reserves MC-07 (section 3.1), and `mc_rows.md` carries Gate 4's proposed text for it, so that it can be entered under its own number. The row can then close at Gate 98 |
| MF-182 | Rules 18.1 and 18.2's obstacle surfaces differ, and no datum is given | Section 2.5 answers the datum half. Heights on the map are metres above mean sea level. Rule 18.1's 45 m is the height of the inner horizontal surface of ICAO Annex 14, which Gate 4 cites, and Annex 14 measures that surface above an elevation datum set for the aerodrome. This gate takes that datum to be the airfield's elevation, which Gate 18 gives in metres above mean sea level, and the limit follows (proposal). The difference between the two rules stays with Gate 18 and Gate 98 |
| MF-250 | Gate 6's polygons and unit boundaries are not published | Not answered here. Whatever Gate 98 publishes is already on the master grid, so it needs no conversion (section 2.7) |
| MF-011 | Gate 1's early ID schemes collided with story IDs (fixed at Gate 1 version 2) | The rule it produced is now checked by script, against both the story program and the sandbox program (section 3.3) |

### 7.5 Decisions and proposals

- **Decided here (proposal):** the master grid and its references (section 2); the engine units and the chart datum (section 2.5; MC-17); Point Zero as the 1891 survey's origin (section 2.6); the ID rules and the MW scheme (section 3); every new ID and every ruling (section 5 and the appendices); the naming rules, styles and samples (section 6); and the renames Highwatch Peak, Stand-In Avenue and the Standing Room.
- **Decided under MD-12 (Rachel may veto):** OQ-153 (Hangar 18-B is a design label) and OQ-154 (American spelling on signs). They should be added to MD-12's list of questions it was applied to.
- **Closed with the story thread's answer:** OQ-155 (sections 6.4 and 7.3).
- **Decided here (proposal, version 2):** how canon's numbered streets are signed: Fifth and Sixth by the ordinal alone, Ninth Street as canon writes it (section 6.4.1).
- **Pending (R-9):** the street names proposed by the story's Gate 10 version 1 (Larkspur Avenue, Osgood Street, Upshaw Street, Larch Street), until that gate passes.
- **Left open with their owners:** the sandbox's rows on the Night Stalker, the Castellano Commission, BlackStone and the Peninsula Club (S13 to S16). The map uses the canon names until they are ruled.

### 7.6 Notes for other threads and later gates

- **The coordinator.** Version 1's MC-17 and MC-07 are in the conflict register, and OQ-153 and OQ-154 are in MD-12's list. Version 2 adds no register row and reissues no `mc_rows.md`. MF-292 to MF-299 (the first review's Minor findings) are fixed here and can be closed. MC-17's consequences may add Gate 44 and UL-37 (section 2.5). Consider the R-6 wording of section 3.4.
- **The story thread.** OQ-155 is answered and closed. The map carries Fifth, Sixth and Ninth Street as canon (section 6.4), keeps the GDD-only names as the GDD's, and lists Larkspur Avenue, Osgood Street, Upshaw Street and Larch Street as pending. The map signs Fifth and Sixth by their ordinals alone, because the full forms are famous real streets (section 6.4.1); the story's lines are unchanged. When the story's Gate 10 passes, its names become owned names (N4), and the map would like to know whether Osgood and Upshaw are people's names (N3; a1 O-5).
- **The sandbox thread.** The map follows its bible's rulings and in-game names where section 6.5 cites them (XO-14, XO-15, XO-20, XO-25, XO-26, XO-31, XO-36, and sections E and F), and keeps the canon names where its rows are open (XO-16, XO-24, and the Night Stalker and the Castellano rows of section F). It may want to note Highwatch Peak, Stand-In Avenue and the Standing Room.
- **Rachel.** OQ-153 and OQ-154 were decided under MD-12, and she may veto either. No hesitation under D-58 arose (section 8).
- **Gate 11** uses Highwatch Peak's lookout (GEO-66) as a landmark under its new name.
- **Gates 13 to 19** give each way an MW row, starting from MW-010, and keep MW-001 to MW-009's lines. The touge (GEO-41), the redwood switchbacks (GEO-52) and the mountain road (GEO-59) keep their GEO IDs and take no MW row. Gate 14 draws Fifth and Sixth side by side as avenues in MA-01 or MA-03 (FG-122), signed by their ordinals (section 6.4.1). Gate 15 checks the river tunnel's cover (MC-17). Gate 17 applies the tide, and Gate 18 states rule 18.1's reference elevation (MF-182).
- **The area gates (21 to 65)** name their streets by section 6.2 and the checklist of section 6.7, add MP rows from MP-071, and site in full the new places of section 5.4 whose gate is named there. Gate 21 or Gate 65, with OQ-61, fixes Point Zero's master point. Gates 40, 41 and 45 apply MC-17 to UL-36 and UL-35, and Gate 44 to Nereid Station's moon pool (UL-37), whose shaft runs to the station floor at −27.25 m MSL (section 2.5). Gate 25 draws Ninth Street in the Hood. Once the story's Gate 10 passes, the gates for Old Downtown and the others take its street names as owned names, and record under N3 whether Osgood and Upshaw name people (a1 O-5).
- **Every later gate** compares two grid references by their decoded values, not as strings: **E30 1 7** and **E30 10 70** are the same point, written to 100 m and to 10 m (section 2.4; a1 O-3).
- **Gate 43** numbers the base's hangars without 18 (OQ-153).
- **Gate 61** applies chart datum to the seabed.
- **Gate 91** draws the master map on this grid, with its labels in the master scheme.
- **Gate 96** gives every gazetteer entry its master reference and takes the areas for MP-055 and MP-056 from section 5.4.
- **Gate 98.** Rewords Gate 8's datum sentence (MC-17); changes Hollister Peak to Highwatch Peak in Gates 6, 7 and 8 and the idea ledger, and Gotham Street to Stand-In Avenue in MI-076; writes MP-055's and MP-056's areas; may align GEO-78's "Test Crater 7" with Gate 9's sign "Test Site 7"; closes MF-169 now that MC-07 is entered; and may add to FG-122's note that Fifth is signed by its ordinal alone (section 6.4.1).

## 8. Hard limits (program R-8)

- **No harm to minors, anywhere.** This gate places nothing; it re-labels, gives IDs and sets names. A script reads all 271 names given here (the samples, their meanings and the new IDs' names) for any word for a child, a young person, a scout or a school, and finds 0. The only mention of scouts in this document is the sweep's S25, where a GDD quotation's real organisation is replaced in game by Troop 66 or "the scouts". No street or place is named after the troop or any scout (N7).
- **Nothing on Stein Island shows or implies harm to a minor.** No new ID lies on Stein Island (MA-23): 0 of the new places. Its sample names are functional designations only: Runway 07/25; Battery Road; Garrison Road; Landing Road; Main Gate; Villa Road; Airstrip Road. They name the places that Gate 3 and Gate 1 give the island, the beach and main gate, the airstrip, the battery, the garrison and the guest villas (MS-014 to MS-016; FG-23, FG-108), and they imply nothing else. Rule N7 binds every later name there, and `names10.py` fails any Stein Island name that is not such a designation.
- **Gill Bates is never placed on Stein Island.** This gate places no person. No name given here uses Bates, Gill, Thayer, Epstein or Stein (0 found by the same script). N7 bans those names from every street in the city, and N6 keeps every company's name, Bates's included, off the street signs.
- **No Troop 66 scout is hurt, recruited or partnered.** Nothing here touches the troop. Its rows and their limits are Gate 2's, Gate 3's and Gate 9's, unchanged.
- **Parodies stay fictional.** N3 puts no person's name, real or fictional, on a street, and the script's banned lists hold the real people that earlier gates' parodies echo and the famous crime families' names. The sweep keeps each parody's own name to its own place (Owl Grove, the Rigged Palazzo), and replaces three real-world names (section 6.5).
- **Equal-opportunity satire (D-55 to D-58).** Every area's style comes from its own culture, in its own language, under the same rules, and no community is drawn as favoured or protected. The dry joke on the Cliffs (Private Road, High Wall Road) and in the money district (Escrow Street) is the same joke as in the Hood (Velour Row), the Trailer Park (Blue Tarp Lane) and the junkyard (Tailpipe Road).
- **Never sanitise (D-58).** The Standing Room keeps the dark joke of the mob's snitches standing in cement shoes on the harbour floor (MI-082; the dead are adults); only its in-game name changes, because the old one is a novel's title. Owl Grove's rites stay. The designations on Stein Island are the hard limit itself (R-8), not a softening. No hesitation arose, so none is logged for Rachel.

## 9. Record

- **Version.** Version 2, a draft for review, 9 December 2026. Version 1 (the same date) was reviewed once (attempt 1, REVISE); the header note lists what changed.
- **Outputs.** `gate-10_grid_ids_naming.md` (this document); `gate-10_conversion.csv` (the conversion table, section 4.5); version 1's `mc_rows.md` (MC-17 and MC-07, now entered; version 2 adds no register row, so `md10.py` writes the file only to its scratch folder for the self-check); and the scripts below, in `/tmp/g10work/scripts2/` (version 1's are kept unchanged in `/tmp/g10work/scripts/`).
- **Brief items.** (1) Header, sources and method: section 1. (2) The master grid: section 2. (3) ID schemes: section 3. (4) Conversion: section 4 and the CSV. (5) One place, one ID: section 5 and appendices A to C. (6) Street-naming styles, the checklist, Hollister Peak and the other real-world names: section 6. (7) C0, the open questions and the conflict row: section 7 and `mc_rows.md`. (8) Hard limits: section 8.
- **Acceptance.** (1) Every earlier placement converts without loss: section 4.4. (2) The naming style fits each area's culture and avoids real trademarks and real people: sections 6.2, 6.5 and 6.6. (3) One place, one ID: section 5.
- **Scripts** (in `/tmp/g10work/scripts2/`, each run with `python3 -I`; the sources are copied to `src/`, `ext/story/`, `ext/sandbox/`, `ext/late/` and `ext/reviews/` in `/tmp/g10work/`, beside the scripts folder, and only read; version 2's work folder `/tmp/g10work/v2/` links to them and adds `answers/`, the story thread's answer to OQ-155). In order:
  1. `strip_svg.py` blanks embedded SVG; `grid10.py` defines the grid and its references (section 2).
  2. `convert10.py SRC_DIR OUT_CSV` writes the conversion table; `verify10.py OUT_CSV SRC_DIR` re-checks it (section 4).
  3. `ids10.py` checks the schemes and the collisions (section 3); `late10.py` re-runs the collision check on the late copies (section 3.3).
  4. `places10.py` reads the registers and named records; `rulings10.py` holds the rulings; `dupes10.py SRC_DIR --mints` runs the one-place-one-ID check; `test_dupes10.py` is its sensitivity test (section 5).
  5. `names10.py` checks the names and runs the sweep; `test_names10.py` is its sensitivity test, after which `names10.py` is run again to restore its output file (section 6).
  6. `datum10.py SRC_DIR` reads the datum figures (section 2.5).
  7. `md10.py` re-runs 2 to 6 (reading the two tests' saved output), regenerates the table and compares it byte for byte, fills `gate10_template.md` (the parts in `tpl/`, joined in order) to write this document and `mc_rows.md`, and runs the self-check below on both.
- **Self-check, by script** (`md10.py`):
  - IDs cited in this document and `mc_rows.md`: 1531 citations of 467 distinct IDs; not found: []
  - Sums checked: 16; failing: []
  - Brief items with a section: 9 of 9; missing []
  - Quotations of 20 or more characters in this document and `mc_rows.md`: 52, each searched for word for word in the copied sources (the map files, the story and sandbox files of section 1.1 with the late copies, the Gate 6 review and, in version 2, the story thread's answer to OQ-155); found: 52.
- **Limits of this draft (MD-07).** The drawings of Gates 6, 7 and 8 stay on their own pixel frames until Gate 91. Point Zero's master point waits for City Hall's site (OQ-61). The samples are examples, and the area gates give the real names. The web screen covered the samples most likely to meet a real name, not all 197; the rest passed the script's banned lists and the clash check, and the area gates screen every name they use (N13). The story's DOC-04 copy is revision 197, read for names only. The sandbox's files are its drafts of 8 December, 20:48Z to 20:56Z; only the ID check was re-run on the files changed since (section 3.3).
- **New IDs.** MP-035 to MP-070, MW-001 to MW-009, OQ-153 to OQ-155 and MC-17. Version 2 adds none. No ID is reused. The self-check also accepts MF-292 to MF-299, the ledger's rows for the first review, which were entered after the copies of section 1.1.
- **R-9.** As C0 (e) in section 7.1. Story facts are taken through the passed gates' FG and MS rows and the story thread's answer to OQ-155. The rows that cite a story source under review are the 5 pending names of section 6.4 (DOS-61, DOS-66, DOS-77, DOS-80 and DOS-82, through story Gate 10 version 1): status pending, re-check when the story's Gate 10 passes.

## Appendix A. Every named record outside the ID rows, and the ID it resolves to

Each row is a point or line that Gate 7 (section 8.3, appendix B.1 and B.2) or Gate 8 (appendix C) drew and named without an ID of its own. "own" means that the record is the place of that ID (a merge); "part", a part of it; "seal", a DOS-02 seal object at it; "label", a local label of it; and "mint", a place in its own right, which takes the new ID shown (section 5.4).

| Published in | Label | Point | Master reference | Ruling | ID | Note |
| --- | --- | --- | --- | --- | --- | --- |
| Gate 7, 8.3 | West foot W (payphone, Bernie's motel) | (0.6, 29.05) | A30 60 05 | own | GEO-60 | W is GEO-60; the payphone is MP-035 and the motel MP-036, at the same point |
| Gate 7, 8.3 | The meet M | (3.95, 29.55) | D30 95 55 | mint | MP-037 |  |
| Gate 7, 8.3 | Finish line L | (4.15, 29.65) | E30 15 65 | mint | MP-038 |  |
| Gate 7, 8.3 | Last hairpin H and its rail | (4.4, 29.65) | E30 40 65 | mint | MP-039 |  |
| Gate 7, 8.3 | Start line | (7.25, 30.5) | H31 25 50 | mint | MP-040 |  |
| Gate 7, 8.3 | Summit S | (7.6, 30.9) | H31 6 9 | mint | MP-041 |  |
| Gate 7, 8.3 | East end E | (8.35, 28.2) | I29 35 20 | own | GEO-63 |  |
| Gate 7, 8.3 | L6 godown | (5.33, 22.3) | F23 33 30 | mint | MP-042 |  |
| Gate 7, 8.3 | Drawbridge | (5.47, 22.05) | F23 47 05 | own | GEO-35 | the drawbridge site |
| Gate 7, 8.3 | Gorge head | (5.75, 25) | F26 75 00 | own | GEO-37 | the gorge head is GEO-37's own feature |
| Gate 7, 8.3 | Breakers' slip (west bank) | (5.8, 25.8) | F26 8 8 | mint | MP-043 |  |
| Gate 7, 8.3 | Kuro-Kai glass garage (touge top) | (2.25, 20.85) | C21 25 85 | mint | MP-044 |  |
| Gate 7, 8.3 | Cove shore point | (1.37, 20.4) | B21 37 40 | part | GEO-15 | the cove |
| Gate 7, 8.3 | Spray courtyard | (1.39, 20.42) | B21 39 42 | mint | MP-045 |  |
| Gate 7, 8.3 | Sea-sprayed shrines | (1.31, 20.51) | B21 31 51 | mint | MP-046 |  |
| Gate 7, 8.3 | Sea cave mouth | (1.55, 20.02) | B21 55 02 | part | UL-43 | the cave mouth (UL-43 is the sea cave) |
| Gate 7, 8.3 | White Hoods' sawmill | (3.86, 21.22) | D22 86 22 | mint | MP-047 |  |
| Gate 7, 8.3 | Russia's end: customs shed and harbour office | (3.55, 20.78) | D21 55 78 | mint | MP-048 | one building (FG-55) |
| Gate 7, 8.3 | Kuro-Kai towers (high side) | (7.6, 23.8) | H24 6 8 | mint | MP-049 |  |
| Gate 7, 8.3 | Peninsula Club headland | (6.55, 21.2) | G22 55 20 | mint | MP-050 |  |
| Gate 7, 8.3 | El Barrio's north end | (9.1, 24.6) | J25 1 6 | part | GEO-46 | the valley's north end |
| Gate 7, 8.3 | Latin Town's north-east corner | (7.25, 20.6) | H21 25 60 | part | GEO-46 | a corner point |
| Gate 7, 8.3 | Cliffs' strip site (centre) | (10.28, 22.95) | K23 28 95 | own | GEO-50 |  |
| Gate 7, 8.3 | Park gates | (2.9, 26.46) | C27 90 46 | mint | MP-051 |  |
| Gate 7, 8.3 | Fog line, foot of the switchbacks | (2.9, 26.62) | C27 90 62 | part | GEO-52 | the foot |
| Gate 7, 8.3 | Trailer Park clearing | (2.4, 27.8) | C28 4 8 | own | GEO-53 |  |
| Gate 7, 8.3 | Mud pits | (2.55, 27.93) | C28 55 93 | mint | MP-052 |  |
| Gate 7, 8.3 | LARPers' sheet-metal castle | (2.8, 28.15) | C29 80 15 | mint | MP-053 |  |
| Gate 7, 8.3 | Creek landing | (2.03, 28.02) | C29 03 02 | mint | MP-054 |  |
| Gate 7, 8.3 | Ravine beside the Trailer Park | (1.75, 27.5) | B28 75 50 | own | GEO-56 |  |
| Gate 7, 8.3 | Arroyo debris dam | (2.05, 26.6) | C27 05 60 | part | GEO-39 | the debris dam at its head |
| Gate 7, 8.3 | Sub-Pen 09 | (3.85, 17) | D18 85 00 | own | UL-35 | Sub-Pen 09 is UL-35; its sea door |
| Gate 7, 8.3 | Pilots' station, breakwater end | (4.95, 16.62) | E17 95 62 | mint | MP-055 |  |
| Gate 7, 8.3 | Marina arm root | (6.14, 18) | G19 14 00 | part | GEO-11 | the arm's root |
| Gate 7, 8.3 | Second Chance's quay, arm end | (5.6, 18.6) | F19 6 6 | mint | MP-056 |  |
| Gate 7, 8.3 | Beach, north end | (11.1, 19.5) | L20 1 5 | part | GEO-13 | the north end |
| Gate 7, 8.3 | Beach, crescent bight | (8.85, 17.15) | I18 85 15 | part | GEO-13 | the bight |
| Gate 7, 8.3 | Radar domes | (9.6, 26.5) | J27 6 5 | mint | MP-057 |  |
| Gate 7, 8.3 | Sector 51 hangar | (10.5, 32) | K33 5 0 | mint | MP-058 |  |
| Gate 7, 8.3 | Nereid Station | (3.47, 18.2) | D19 47 20 | mint | MP-059 |  |
| Gate 7, 8.3 | Lost river outfall | (3.75, 20.95) | D21 75 95 | part | UL-27 | the outfall (UL-27 is the Lost River) |
| Gate 7, 8.3 | Knoll and MI-123 pillar | (2.3, 27.45) | C28 30 45 | mint | MP-060 | the pillar; the knoll is a part of GEO-51 |
| Gate 7, 8.3 | Container crane yard | (3.95, 17.55) | D18 95 55 | mint | MP-061 |  |
| Gate 7, B.1 | Lodge | (1.6, 33.05) | B34 60 05 | own | GEO-67 | the lodge is GEO-67's own feature |
| Gate 7, B.1 | Quarry lake (Granite Notch) | (1.4, 32) | B33 4 0 | own | GEO-68 |  |
| Gate 7, B.1 | Tarn | (2.85, 32.9) | C33 85 90 | own | GEO-69 |  |
| Gate 7, B.1 | Dam | (6.92, 32.05) | G33 92 05 | mint | MP-062 |  |
| Gate 7, B.1 | Lost Lode mine | (4.6, 32.7) | E33 6 7 | own | UL-45 | the mine is UL-45; GEO-71 is its creek |
| Gate 7, B.1 | Hollister Peak | (3.8, 33.6) | D34 8 6 | own | GEO-66 | renamed Highwatch Peak (section 6.5) |
| Gate 7, B.1 | Mesa 1 | (9.3, 31.2) | J32 3 2 | part | GEO-76 | mesa 1 |
| Gate 7, B.1 | Mesa 2 | (10.25, 31.6) | K32 25 60 | part | GEO-76 | mesa 2 |
| Gate 7, B.1 | Mesa 3 | (11.2, 31.35) | L32 20 35 | part | GEO-76 | mesa 3 |
| Gate 7, B.1 | Salt flat | (11.35, 29.25) | L30 35 25 | own | GEO-77 |  |
| Gate 7, B.1 | Bell Crater | (10.6, 29.5) | K30 6 5 | mint | MP-063 |  |
| Gate 7, B.1 | Ghost town | (11, 32.9) | L33 0 9 | mint | MP-064 |  |
| Gate 7, B.1 | The Cliffs' plateau rim: Rookwood and the walled compounds | (10, 21.6) | K22 0 6 | part | GEO-49 | a rim point; Rookwood Manor and the compounds are sited by Gates 32 and 33 |
| Gate 7, B.1 | Ultralight strip on the Trailer Park's bench | (2.25, 27.85) | C28 25 85 | mint | MP-065 |  |
| Gate 7, B.2 | The mountain road | line, 22 vertices | A30 60 05 to I29 35 20 | own | GEO-59 |  |
| Gate 7, B.2 | The touge | line, 33 vertices | C21 25 85 to F23 33 30 | own | GEO-41 |  |
| Gate 7, B.2 | The arroyo | line, 6 vertices | C27 05 60 to E23 22 25 | own | GEO-39 |  |
| Gate 7, B.2 | The creek | line, 10 vertices | C29 03 02 to G29 08 30 | own | GEO-54 |  |
| Gate 7, B.2 | The base runway | line, 2 vertices | G18 05 40 to J18 05 40 | mint | MP-066 |  |
| Gate 7, B.2 | The civil runway | line, 2 vertices | H20 0 6 to K20 9 6 | mint | MP-067 |  |
| Gate 7, B.2 | The beach | line, 5 vertices | I18 85 15 to L20 1 5 | own | GEO-13 |  |
| Gate 7, B.2 | The docks road | line, 7 vertices | D21 55 78 to E18 20 35 | mint | MW-001 |  |
| Gate 7, B.2 | The freight line | line, 4 vertices | D21 55 78 to E23 10 35 | mint | MW-002 |  |
| Gate 7, B.2 | The bench road | line, 5 vertices | I29 35 20 to J25 1 6 | mint | MW-003 |  |
| Gate 7, B.2 | The bench track | line, 4 vertices | I29 35 20 to J30 10 05 | mint | MW-004 |  |
| Gate 7, B.2 | The scrub road | line, 12 vertices | J25 1 6 to K33 5 0 | mint | MW-005 |  |
| Gate 7, B.2 | The redwood switchbacks | line, 5 vertices | C27 90 62 to D28 08 26 | own | GEO-52 |  |
| Gate 7, B.2 | The drag avenue | line, 6 vertices | H21 40 85 to J25 1 6 | mint | MW-006 |  |
| Gate 7, B.2 | The bluff's direct road | line, 4 vertices | D20 10 95 to C21 25 85 | mint | MW-007 |  |
| Gate 7, B.2 | The bluff's back road | line, 5 vertices | C21 25 85 to B23 00 45 | mint | MW-008 |  |
| Gate 7, B.2 | The reservoir meadows | line, 2 vertices | F33 2 1 to G33 9 1 | part | GEO-70 | the reservoir's long axis |
| Gate 7, B.2 | The outlet canyon | line, 2 vertices | G33 92 05 to I32 6 6 | part | GEO-70 | the outlet canyon |
| Gate 7, B.2 | The Incline Road | line, 2 vertices | F24 95 70 to F23 66 70 | mint | MW-009 |  |
| Gate 8, appendix C | MP-001 | (4.100, 29.750) | E30 100 750 | own | MP-001 |  |
| Gate 8, appendix C | MP-006 | (5.860, 25.120) | F26 860 120 | own | MP-006 |  |
| Gate 8, appendix C | MP-007 | (2.855, 25.000) | C26 855 000 | own | MP-007 |  |
| Gate 8, appendix C | MP-010 | (4.300, 24.300) | E25 300 300 | own | MP-010 |  |
| Gate 8, appendix C | MP-011 | (5.250, 23.300) | F24 250 300 | own | MP-011 |  |
| Gate 8, appendix C | MP-014 | (6.800, 23.400) | G24 800 400 | own | MP-014 |  |
| Gate 8, appendix C | MP-016 | (8.450, 24.400) | I25 450 400 | own | MP-016 |  |
| Gate 8, appendix C | MP-021 | (10.600, 21.200) | K22 600 200 | own | MP-021 |  |
| Gate 8, appendix C | MP-024 | (6.420, 18.880) | G19 420 880 | own | MP-024 |  |
| Gate 8, appendix C | MP-026 | (3.080, 19.450) | D20 080 450 | own | MP-026 |  |
| Gate 8, appendix C | MP-030 | (0.500, 24.500) | A25 500 500 | own | MP-030 |  |
| Gate 8, appendix C | MP-031 | (5.750, 26.100) | F27 750 100 | own | MP-031 |  |
| Gate 8, appendix C | MP-032 | (4.075, 25.980) | E26 075 980 | own | MP-032 |  |
| Gate 8, appendix C | MP-034 | (3.050, 21.300) | D22 050 300 | own | MP-034 |  |
| Gate 8, appendix C | Seal L1 | (5.250, 23.300) | F24 250 300 | seal | MP-011 |  |
| Gate 8, appendix C | Seal L2 | (6.800, 23.400) | G24 800 400 | seal | MP-014 |  |
| Gate 8, appendix C | Seal L3 | (10.600, 21.200) | K22 600 200 | seal | MP-021 |  |
| Gate 8, appendix C | Seal L4 | (6.420, 18.880) | G19 420 880 | seal | MP-024 |  |
| Gate 8, appendix C | Seal L5 | (3.080, 19.450) | D20 080 450 | seal | MP-026 |  |
| Gate 8, appendix C | Seal L6 | (5.330, 22.300) | F23 330 300 | seal | MP-042 |  |
| Gate 8, appendix C | Seal L7 | (8.450, 24.400) | I25 450 400 | seal | MP-016 |  |
| Gate 8, appendix C | Seal L8 | (10.500, 32.000) | K33 500 000 | seal | MP-058 |  |
| Gate 8, appendix C | T0 | (6.820, 23.380) | G24 820 380 | label | UL-14 | the tube's start, under MP-014's plaza |
| Gate 8, appendix C | T1 | (10.450, 30.800) | K31 450 800 | label | UL-14 | the tube's end, in UL-15's arrival station |
| Gate 8, appendix C | W | (0.600, 29.050) | A30 600 050 | label | GEO-60 | W, the west foot |
| Gate 8, appendix C | GEO-30 | (3.000, 1.000) | D2 000 000 | own | GEO-30 |  |
| Gate 8, appendix C | GEO-31 | (11.200, 3.800) | L4 200 800 | own | GEO-31 |  |
| Gate 8, appendix C | GEO-32 | (7.500, 3.680) | H4 500 680 | own | GEO-32 |  |
| Gate 8, appendix C | GEO-37 | (5.800, 25.800) | F26 800 800 | mint | MP-043 | appendix C labels the breakers' slip with the GEO row that first published it |
| Gate 8, appendix C | GEO-71 | (4.600, 32.700) | E33 600 700 | own | UL-45 | the Lost Lode mine mouth |
| Gate 8, appendix C | MI-108 | (3.470, 18.200) | D19 470 200 | mint | MP-059 |  |
| Gate 8, appendix C | GEO-15 | (1.550, 20.020) | B21 550 020 | part | UL-43 | the sea cave mouth |
| Gate 8, appendix C | GEO-53 | (2.800, 28.150) | C29 800 150 | mint | MP-053 |  |
| Gate 8, appendix C | Boulder | (2.900, 28.433) | C29 900 433 | label | UL-56 | the fake boulder over UL-56's hatch (MI-019) |

## Appendix B. Rows whose names hold several items

Each row of a site register whose name holds two or more items, with its ruling. "one": one place under a long name. "complex": one place with parts. "holds": a place that holds others, which have their own IDs. "group": a group of like things under one ID, each sited later as its parts. "layer": a depth record, not a place. "split": two places, the second given the ID shown (section 5.6). Rows marked "(declared)" are declared single places although their names could be read as several.

| ID | Name in its register | Ruling | IDs named | Note |
| --- | --- | --- | --- | --- |
| GEO-01 | Outer coast of the mainland | one |  |  |
| GEO-03 | West headland, Little Italy's end | holds | UL-35, MP-061 | the headland; Sub-Pen 09 is UL-35, the crane yard MP-061; the naval piers, container quay and turning basin are its parts (Gates 44, 45) |
| GEO-05 | Harbour mouth and dredged channel | complex |  | the mouth and the channel dredged through it |
| GEO-06 | Breakwater and pilots' station | holds | MP-055 | the breakwater; the pilots' station is MP-055 |
| GEO-09 | Bay floor: old river trough and throat hole | complex | MP-059 | the bay floor with its trough and hole; Nereid Station is MP-059, the Bell Barge is in UL-53 |
| GEO-10 | Wrecks and shoals of the harbour bottom | group |  | wrecks and shoals; Gates 17 and 61 site the members |
| GEO-11 | The Marina: inner basin, long arm and the Second Chance's quay | holds | MP-056 | the Marina's water (basin and arm); the Second Chance's quay is MP-056 |
| GEO-14 | The Cliffs' sea face and the sea stacks | complex |  | the sea face and its stacks |
| GEO-15 | Little Okinawa's sea face: cliffs, the cove, the sea cave, kelp | holds | UL-43, MP-045, MP-046 | the sea face; the sea cave is UL-43, the courtyard MP-045, the shrines MP-046; cliffs, cove and kelp are parts |
| GEO-16 | The light rock and its causeway | complex |  | the rock and its causeway |
| GEO-18 | Widow Rock and its light | complex |  | the skerry and the light on it (a part until Gate 61 or 17 gives it an ID) |
| GEO-22 | Outer anchorage and yacht anchorage | group |  | two anchorages; Gate 17 sites and names each |
| GEO-26 | Inbound shipping lane, its lip crossing and the wreck field | holds | UL-52 | the lane and its lip crossing; the wreck field is UL-52 |
| GEO-29 | The Trench and its lip | one |  | the lip is the trench's edge |
| GEO-34 | Estuary funnel and flats | complex |  | the funnel and its flats |
| GEO-37 | Gorge head, Iron Cradle pier, breakers' slip | holds | MP-006, MP-043 | the gorge-head reach; the pier is MP-006, the breakers' slip MP-043 |
| GEO-38 | The bayou and marsh | complex |  | one wetland |
| GEO-44 | Iron Cradle plain, the corridor and the river district | one |  | one plain under three areas |
| GEO-45 | New Downtown's slope and the Peninsula Club headland | holds | MP-049, MP-050 | the slope and its headland; the towers are MP-049, the club MP-050 |
| GEO-48 | Runways of the Air Force Base and the civil airfield | holds | MP-066, MP-067 | the airfield ground (its kind); the runways are MP-066 and MP-067 |
| GEO-51 | The Overgrown Reserve, its ridge and park gates | holds | MP-051, MP-060 | the park ground and ridge; the gates are MP-051, the knoll's pillar MP-060 |
| GEO-53 | Trailer Park clearing, mud pits and the castle | holds | MP-052, MP-053, MP-065 | the clearing; the mud pits are MP-052, the castle MP-053, the mud strip MP-065 |
| GEO-54 | The creek and its landing | holds | MP-054 | the creek; the landing is MP-054 |
| GEO-55 | Reserve lake and swamps | complex |  | the lake and its swamps |
| GEO-56 | The ravine beside the Trailer Park | one |  |  |
| GEO-58 | The mountain front and the West Hollow | complex |  | the front and the hollow at its foot |
| GEO-61 | The meet, the finish line, the last hairpin and the drop | holds | MP-037, MP-038, MP-039 | the stretch of road; M, L and H are MP-037 to MP-039; the drop below H is a part |
| GEO-62 | The start line and the summit | holds | MP-040, MP-041 | the top of the road; the start line is MP-040, the summit MP-041 |
| GEO-63 | The east end on the foothill bench | one |  |  |
| GEO-64 | The bench road and the bench track | holds | MW-003, MW-004 | the bench road is MW-003, the bench track MW-004 |
| GEO-66 | Hollister Peak and its lookout | complex |  | the peak and the lookout on its summit (a part until Gate 56 gives it an ID) |
| GEO-67 | Hollister Peak Lodge and its fire road | complex |  | the lodge; its fire road is a part until Gate 19 draws it |
| GEO-69 | The tarn and the bomber's slope | complex |  | the tarn and the slope east of it; the casing under the tarn is UL-47 |
| GEO-70 | Reservoir, dam and outlet canyon | holds | MP-062 | the reservoir; the dam is MP-062; the outlet canyon is a part; the drowned town under it is UL-46 |
| GEO-72 | The East Spur and the radar domes | holds | MP-057 | the spur; the domes are MP-057 |
| GEO-73 | The East Gap and the scrub road | holds | MW-005 | the gap; the scrub road is MW-005 |
| GEO-75 | Sector 51's plateau and the dune sea (MA-20) | complex |  | the plateau and its dune sea |
| GEO-76 | The mesas and the hangar behind them | holds | MP-058 | the three mesas (mesa 1 to 3 are parts); the hangar is MP-058 |
| GEO-77 | Salt flat, old riverbed and the steamer | complex |  | the flat, the old riverbed and the stranded steamer (parts; Gate 58 sites the steamer) |
| GEO-78 | The crater field and the Bell Crater | holds | MP-063 | the crater field; the Bell Crater is MP-063 |
| GEO-80 | The bluff's north-east scarp, ravines A and B, and the Bayou Wall | complex | MP-048 | the scarp, its ravines and the wall at its foot; the customs shed at Russia's end is MP-048 |
| MP-002 | Drift enforcers' garage (MS-089), the drop of M-C1R-10 | one |  | the garage is the drop |
| MP-010 | Brownstone of the M-C3-02 exit (FG-116) | one |  |  |
| MP-012 | Incline Road foot, wet-market gate (MI-069) | one |  | the wet-market gate at the foot of MW-009 |
| MP-013 | Incline Road top, cable house (MI-069) | one |  | the cable house at the top of MW-009 |
| MP-014 | L2: Bates pavilion plaza and HQ tower (FG-43) | complex |  | one headquarters site: the pavilion, its plaza and the tower behind (FG-43) |
| MP-015 | Label offices, river-view room (FG-81) | one |  | the room is in the offices |
| MP-018 | Body shop on the drag avenue (FG-119) | one |  | the avenue is MW-006 |
| MP-019 | Lay-by under the Beltway (FG-59) | one |  | the Beltway is Gate 13's |
| MP-020 | Tailor's shop and barber (FG-38) | split | MP-068 | MP-020 keeps the tailor's shop; the barber's next door is MP-068 |
| MP-022 | Dulce's mansion, now a hotel (FG-37) | one |  |  |
| MP-023 | Charter Row and Chandlery Mile (MI-088, MI-107) | split | MP-069 | MP-023 keeps Charter Row; Chandlery Mile is MP-069 |
| MP-026 | L5: fish market and cold store (FG-27) | complex |  | the fish market and its bonded cold store (DOS-02 L5) |
| MP-027 | Head of the docks: old customs house (FG-107) | one |  |  |
| MP-028 | Corrections pier and harbour steps (FG-90, FG-112) | split | MP-070 | MP-028 keeps the corrections pier; the harbour steps are MP-070 |
| MP-031 | River tunnel portals (MS-104) | split | UL-20 | MP-031 keeps the west portal, where its point stands (MS-104's ribbon); the east portal is a part of UL-20 |
| MP-034 | Trig pillar on the bluff (MI-123) | one |  |  |
| MR-01 | FG-92: the collected car, from the debtor's garage down the mountain road past the rail to the drift enforcers' garage | one |  | a route check |
| MR-02 | FG-110: the oyabun's ride, towers down to Chinatown's canyon floor | one |  | a route check |
| MR-03 | FG-59 and FG-119: the Cliffs' strip run to the Hood | one |  | a route check |
| MR-04 | FG-115: the posting, through New Downtown and the plaza to the Hood | one |  | a route check |
| UL-02 | The bricked-up station and its steel street door (L1 seal) | holds | MP-011 | the station; its street door is MP-011 |
| UL-06 | The trunk sewers and the Sewer Sanctum | complex |  | the trunk sewers and their overflow chamber |
| UL-07 | The bank flood tubes of New Downtown | one |  |  |
| UL-10 | Old Downtown storm drains and the cistern | complex |  | the drains and their cistern |
| UL-19 | The precursor and catalyst vaults | complex |  | one vault complex |
| UL-22 | The seabed (MA-26) and the harbour floor | layer | MA-26, GEO-09 | the depth record of MA-26's seabed and the bay floor (GEO-09); not a place of its own |
| UL-23 | Atlantis and Barnacle Davey's galleon (reserved seabed site) | group |  | one reserved site for Gate 61 |
| UL-24 | The Trench and the Maelstrom | layer | GEO-29, GEO-31 | the depth record of the Trench (GEO-29) and the Maelstrom (GEO-31); not a place of its own |
| UL-25 | The Prism Lights: the buried street of the nine blocks | one |  |  |
| UL-26 | The Hum: the steam pumping engine | one |  |  |
| UL-31 | The sinkhole void and the federal listening post | complex |  | the void and the post under it |
| UL-32 | Corridor storm drains, the compound's drain and the bluff outfall | complex |  | one drain system and its outfall |
| UL-33 | Cellars and drains under the head of the docks | complex |  | one cellar layer |
| UL-34 | Little Italy's cellar layer and Prohibition passages | complex |  | one cellar layer |
| UL-38 | The tunnel under the Supermax wall | one |  |  |
| UL-42 | The coastal batteries' magazines and hoists | group |  | the batteries; batteries 1 to 3 and the bluff and headland batteries are parts |
| UL-47 | The Broken Arrow's casing under the tarn | one |  | the casing; the tarn (GEO-69) says where |
| UL-52 | The wreck field and the sunken strongroom | complex |  | the wreck field, with the strongroom among its wrecks |
| UL-56 | The genetics lab under the fake boulder | one |  | the lab; the fake boulder over its hatch is a part (appendix C's Boulder) |
| GEO-19 | Private islands for sale | group (declared) |  | private islands for sale; Gate 61 names each |
| GEO-79 | The ghost town's valley | holds (declared) | MP-064 | the valley; the ghost town is MP-064 |
| UL-44 | The forty sealed fallout shelters | group (declared) |  | forty shelters; Gate 65 and the area gates site them |
| UL-49 | The follies' underground pieces (tunnel to nowhere, shell grotto, tycoon's tomb) | group (declared) |  | the follies; the area gates site them |
| UL-50 | The getaway cars (walled up, buried or sunk) | group (declared) |  | the getaway cars; the area gates site them |
| UL-53 | Other seabed finds | group (declared) |  | other seabed finds; Gate 61 sites them |

## Appendix C. Relations between IDs

Each pair of IDs whose points lie within 60 m of each other, or whose names share an item, with the relation that makes them two IDs for two things.

| IDs | Relation | Note |
| --- | --- | --- |
| GEO-15 and GEO-49 | distinct | GEO-15's cliffs are Little Okinawa's sea cliffs, not the Cliffs (MA-06) |
| GEO-15 and UL-43 | is | GEO-15's sea cave is UL-43 |
| GEO-26 and UL-52 | is | GEO-26's wreck field is UL-52 |
| GEO-29 and UL-24 | layer | UL-24 records the Trench's depth; the place is GEO-29 |
| GEO-31 and UL-24 | layer | UL-24 records the Maelstrom's depth; the place is GEO-31 |
| GEO-37 and MP-006 | is | GEO-37's Iron Cradle pier is MP-006 |
| GEO-53 and GEO-56 | distinct | both named for the Trailer Park, beside which they lie |
| GEO-56 and MP-029 | distinct | both named for the Trailer Park |
| GEO-59 and MR-01 | distinct | MR-01 is a route check that runs down the road GEO-59 |
| GEO-61 and MP-002 | distinct | GEO-61's drop is the fall below H; MP-002 is the drop (delivery) of M-C1R-10, 9 km away |
| GEO-66 and GEO-67 | distinct | the peak, and the lodge named after it |
| GEO-69 and UL-47 | under | the casing lies under the tarn |
| GEO-71 and UL-45 | is | GEO-71's mine is UL-45; GEO-71 is the creek |
| MP-002 and MR-01 | distinct | MR-01 ends at MP-002 |
| MP-027 and UL-33 | under | UL-33 is the cellar layer under the head of the docks, where MP-027 stands |
| MP-030 and UL-21 | entrance | MP-030's headframe is UL-21's entrance |
| MP-014 and UL-14 | entrance | UL-14's trapdoors are in the booths at MP-014's pavilion (T0) |
| MP-014 and UL-29 | distinct | UL-29's plaza station hall is 60 m from MP-014's point |
| MP-007 and UL-31 | distinct | UL-31's federal shaft is 40 m from the shop |
| MP-059 and UL-37 | under | the moon pool shaft is under Nereid Station's floor |
| MP-035 and MP-036 | distinct | the payphone stands beside the motel office; Gate 56 sites both |
| GEO-60 and MP-035 | at | the payphone stands at W, the west foot |
| GEO-60 and MP-036 | at | Bernie's motel stands at W, the west foot |
| GEO-15 and MP-045 | on | the courtyard stands on the cove's seaward edge |
| GEO-15 and UL-32 | entrance | UL-32's outfall opens in the sea cliff 8 m from where GEO-15's coast meets the west edge |
| GEO-03 and GEO-06 | adjoins | the breakwater starts 30 m from the headland's tip |
| GEO-72 and MP-041 | adjoins | the spur starts at the summit's shoulder, 50 m from S |
| MP-018 and MW-006 | on | the body shop stands on the drag avenue |
| GEO-56 and MP-065 | distinct | both named for the Trailer Park (MA-18) |
| MP-034 and MP-060 | distinct | two of MI-123's twelve trig pillars |
| MR-05 and MW-009 | distinct | MR-05 is a route check that runs down the Incline Road |
