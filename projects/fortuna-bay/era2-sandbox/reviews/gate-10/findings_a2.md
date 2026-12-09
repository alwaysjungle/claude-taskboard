Reviewed commit: 73bbaffee33fb75fe187e81b3562da7637a023a8
Deliverable: gates/gate-10_item_database.md
Critic: Claude Code general-purpose subagent, Opus 5.5, max effort, launched 2026-12-09T01:44Z
Started: 2026-12-09T01:43Z
Finished: 2026-12-09T02:19Z
Tool calls: 99 (about 59 before a context reset, from my own running tally, which may be off by a few; then 40 counted exactly, including this hand-off and one refused file write)
Verdict: REVISE

Four Required findings hold the gate (R-1 to R-4); sixteen are Minor (M-1 to M-16). The ID scheme is sound: my own search found no collision, and every sample number checks against Gates 4 and 6. What holds the gate is four rules that later gates would build on in different ways:
- who prices a row with no Gate 4 row (R-1);
- where boss keys are filed (R-2);
- how tier and grade stay equal inside a price band (R-3);
- who writes Concrete Jam's competition shoes (R-4).

### Criterion (1)
Met: no
> E: 01_roadmap.md L103: "(1) Every catalogue gate's fields are covered."
> E: gates/gate-10_item_database.md L494: "web markups and every price without a Gate 4 row: Gate 92 (ED-132);"
> E: gates/gate-10_item_database.md L497: "Until a field's owner passes, its value is `PENDING:Gnn`."
> E: 01_roadmap.md L47: "the catalogue shows a meaningful choice at each price band (no item strictly better than another at the same price)"
> E: gates/gate-06_stats_kit_rating.md L388: "Gate 4 had no rows for most of it, so it is set here and passed to Gate 92's spreadsheet."
> E: 04_decisions_log.md L234: "drinks, tips, barber services, a $2k radio scanner and a $20 paper map are set here; all to Gate 92"
> E: gates/gate-10_item_database.md L416: "PENDING:G92 (Gate 92 (no Gate 4 row for tackle; Gate 51 proposes))"
> E: gates/gate-10_item_database.md L76: "KEY boss keys (48 to 50; C.14: no points)"
> E: gates/gate-10_item_database.md L355: "keys as HNT.KEY rows linked by `key_kit`"
> E: gates/gate-10_item_database.md L499: "Anything that could sit in two families sits in the one A2 names first for it, and the other gate links it."
> E: sources/gdd/appendix_c_rough_concepts_v2_12.md L647: "each boss needs the right kit (silver buckshot for the Wolfman, liquid nitrogen for the Blob, elephant rifles, harpoons, shock nets)"
> E: 01_roadmap.md L189: "special loads (silver buckshot, venom, the GDD's depleted-uranium belts)"
> E: gates/gate-10_item_database.md L279: "An item's tier is the C.6 band its price sits in (F001 to F005: from $25k, $100k, $400k, $1.5M, $5M); below $25k it is 0"
> E: gates/gate-10_item_database.md L280: "For C.6 stat gear that fills a slot, grade equals tier (Gate 6 G)"
> E: gates/gate-10_item_database.md L506: "Where the Gate 4 row is a single price, that price is the grade's ceiling;"
> E: 01_roadmap.md L354: "compression sleeves, jerseys, crew training; the shoes are Gate 80's)."
> E: gates/gate-01_sandbox_baseline.md L163: "Hang Time | Streetball | 55 (shoes at 80)"
> E: gates/gate-10_item_database.md L80: "Competition shoes are KIT rows (ED-120)"
> E: gates/gate-10_item_database.md L357: "Hang Time's competition gear (sleeves, jerseys, crew training)"

The schema is broad and mostly right:
- the 26 catalogue codes reach every gate the roadmap marks *(catalogue)*;
- B2 to B4 hold every column the Gate 10 entry names (name, maker, family, tier, stats, price, source, era, store, rarity, wear, art brief);
- C maps each catalogue gate's named things onto fields.

Four field rules are not usable as written, and on each a later gate would build something different:
- **Price (R-1).** E1 gives every price with no Gate 4 row to Gate 92, and the price stays PENDING until Gate 92 passes. Gates 32, 51, 63, and any other gate whose rows have neither a Gate 4 row nor a Gate 6 G ladder, would ship unpriced rows. They then cannot meet K3's price-band test.
- **Boss keys (R-2).** Boss keys get a second home (HNT.KEY). Every key C.14 names already has a home in AMO, WPN or HNT.CAP.
- **Tier (R-3).** B3's tier-by-price rule cannot keep "grade equals tier" across E2's price band.
- **Concrete Jam shoes (R-4).** No gate is given these shoes: each of Gate 55 and Gate 80 is told the other has them.

Smaller coverage gaps are Minor: game codes (M-7), rival keys (M-8), the collectors' shelf (M-9), hunting dogs (M-13) and costume keys (M-15).

**Hand-offs and XD-10 (task 4): all met.**
> E: gates/gate-02_pillars_and_template.md L146: "**ID:** fixed at Gate 10."
> E: gates/gate-10_item_database.md L148: "Spec IDs (Gate 2, field 1; ED-188, amended)"
> E: gates/gate-10_item_database.md L122: "Vehicles: one trunk class per model, and seats (Gate 7's hand-off; XF-519, XF-520; ED-186)"
> E: gates/gate-10_item_database.md L125: "Roster v3 has no such model today, so the van row is empty until a van is added"
> E: gates/gate-10_item_database.md L261: "A web order always goes to a base: the web store needs one (ED-132)"
> E: gates/gate-08_era_line.md L356: "XG-082 | C.10 Hobby stores | Nothing | Nothing | D1 at Stranger; deeper stock by T5"

- **Gate 2, field 1.** Met. A7 gives every spec one ID, SPC.ggg.nnnn, and its table covers every gate marked *(spec)* (ED-188, amended).
- **Gate 7 D2, XF-519 and XF-520.** Met.
  - Each model has one trunk class, by its roster class.
  - XF-519's double row is closed: SVC-03 "Kurier 3500 Armored Van" is Armored in roster v3.
  - XF-520 is read correctly: the per-model 50% to 150% rule, with SEA-16 (Box Ship, Workboat) as its exception.
  - I checked roster v3's "All Vehicles Master" (205 models). Its Service and Commercial classes are only Armored, Box Truck and Bus / Coach, so the van set is truly empty. There are exactly eight oddities (AIR-22, 24, 25, 26; SEA-24, 25, 26, 38), and they take the nearest class above.
  - The values are left to Gates 62, 63, 65 and 75.
  - JDM-01's trunk figures match D2.
- **XD-10 (ED-132, ED-187).** Met.
  - `sold_where`, `web_markup` and `delivery` are on every Item and Service row.
  - Web orders go only to a base, and the web is never cheaper than the counter.
  - Web buys raise no store rep and no maker loyalty (E3).
  - One slip: firmware's `sold_where` (M-10).
- **Gate 1's XG-080 and XG-082, and the store table under B2.** Met, except for the Concrete Jam shoes (R-4).
  - Every C.10 store is named in a `store` field, under Gate 3's current names (one slip, M-6).
  - `use_door` carries XG-080's door: with each game's first door.
- **Gate 6 G, the K3 ranges, and B to E.** Met in every sample (Criterion (3)). The one rule conflict is R-3.

### Criterion (2)
Met: yes
> E: 01_roadmap.md L103: "(2) IDs do not collide with story, map or this program's other schemes."
> E: gates/gate-10_item_database.md L140: "No file in the three programs uses a dotted `CCC.FFF.nnnn` form; a search for that pattern found none."
> E: gates/gate-10_item_database.md L142: "None of the 26 catalogue codes, and none of the family and game codes in A2 and A3, is any of the 131 prefixes"
> E: gates/gate-10_item_database.md L51: "in the order the gates pass: the first 0001 to 0999, the next 1000 to 1999, and so on."
> E: gates/gate-10_item_database.md L53: "the ID of the line's first row (its lowest grade or earliest stage)"

I ran my own collision check: a script over all 385 text files under projects/fortuna-bay. That covers the three programs, the DOC-04 extracts and the sources.
- **Hyphen prefixes.** It found 147 distinct hyphen prefixes. That is a wider net than A6's 131, because it also catches ordinary words. The only case-insensitive match with any catalogue, family or game code is "Top", in Top-Gun 38. That is a boat name, not an ID scheme.
- **Dotted IDs.** The only dotted `CCC.FFF.nnnn` token outside Gate 10's own files is the map program's Gate 10 citing WPN.HGN.0001, which is this scheme.
- **Bare uppercase codes.** Where a code appears bare elsewhere, it is a citation or prose: WPN in Gate 11 and in the map's Gate 10, SPC in the decisions log, and RAM and AVN in the map's gate-04 prose.
- **Other schemes.** The map program's 18 schemes (FG, MA, MP, MW, MR, GEO, UL, MG, MS, VT, ES, MI, OQ, MC, MF, ESC, MD, SRC), the story's hyphen prefixes and this program's letter-and-number codes are all clear.

So the criterion is met.

Workability (task 2) is mostly good:
- one row per grade, sharing a line;
- Not used, per R-6;
- re-filing;
- codes set later are checked the same way;
- A7's SPC IDs.

Three faults remain:
- boss keys have two homes, which breaks "one home per thing" (R-2);
- serial blocks are assigned in the order gates pass, though gates write rows before they pass and now draft in parallel (M-11);
- `line` can re-point when a lower grade is added later (M-12).

### Criterion (3)
Met: no
> E: 01_roadmap.md L103: "(3) The sample rows pass K1 to K4."
> E: gates/gate-10_item_database.md L234: "every core field (B2) is present on every row except Vehicle-ref rows"
> E: gates/gate-10_item_database.md L433: "every core field is present;"
> E: gates/gate-06_stats_kit_rating.md L376: "Its slot's points × its grade's share (20%, 40%, 60%, 80% or 100%)"
> E: gates/gate-10_item_database.md L401: "Telephoto eye pair, tier 3 | 30 | G3 | Reach 30; Steadiness 60"
> E: gates/gate-10_item_database.md L470: "**The rival** is inside T5's base cap of 10 and its KR band of 80 to 100."

Not met, but only on Minor findings: no Required finding sits here, and the numbers are exact.

I opened the workbook with openpyxl and checked all 32 rows field by field: 31 rows on the item sheets and JDM-01 on Vehicles. There are no empty cells, no formulas and no malformed tokens. There are 101 PENDING tokens, in 79 cells.

**K1.** Fails on three counts:
- The Bosses, Rivals, Venues, Contracts and Moves sheets have 22 columns. They lack seven core fields: `maker`, `store`, `sold_where`, `web_markup`, `delivery`, `resale` and `rarity`. B1's K1 says every core field is on every row except Vehicle-ref rows, holding NONE where "Applies to" excludes the kind. So D1's "every core field is present" is untrue for these 5 rows (M-1).
- Some tokens still carry comments (M-2).
- Two rows have field slips (M-16).

**K3.** Passes:
- **Points.** Every graded sample's points equal slot points × grade share exactly:
  - the sleeve: Three 48;
  - the bowling shoes: Slide 40;
  - the barrels: Grouping 80;
  - the dojo programme: 60 and 24;
  - the breaking shoes: 60 and 30;
  - the deck: 40 and 20;
  - the defib: Revives 40;
  - the tyres: 16, 20 and 12;
  - the ram: 60;
  - the motors: 60 and 60;
  - the bait: 40;
  - the chrome eyes: 30 and 60.
- **Prices.** Every price sits on its Gate 6 G ladder or inside its Gate 4 row:
  - F080 $4k; F084 $1.2k; F086 $12k; F089 $50 a box; F091 $400k;
  - J8 $400k; bots $100k; Concrete Jam $25k; bowling $1k; darts $10k; dojo $10k; dance $2k; skate $500;
  - F052 2 × $850k; bait at 2% of $100k;
  - F112 $25k; F119 $300; F125 $180; F135 $20k; F063 $100k to $900k;
  - JDM-01 $6,800 (F021).
- **Wear.** Every wear figure is inside Gate 6 D's figure ±50%.
- **The rival.** It sits inside T5's base cap and KR band.
- **Tier and grade (ED-189).** The samples pass only because the one graded C.6 row, CHR.EYE.0001, sits exactly at its $400k ceiling. The rule fault is R-3.

**K4 and K2.** Pass. K4: see C0 (e). K2: there is one row per kind.

**Eras.** Most match Gate 8 by E4's rule. I checked XG-092, 097, 102, 050, 116, 096, 081, 063, 107, 060, 080, 082, 104, 065, 042, 111, 099, 098, 052, 086, 090, 067, 044, 084 and 108. The slips are:
- the skate and dance rows (M-3);
- the store-stock rows without their T5 door (M-4);
- the ram's tier and idea reference (M-5).

**PENDING tokens.** They are a fair way to fix a schema before its owners exist; they do not make the samples hollow.
- Each token names a later owner: makers at Gate 23, stores at Gates 72 and 73, combat keys at Gate 27, map sites at Gates 48 and 58.
- Every value a passed gate already sets is filled: Gate 8's 19.4 rows; Gate 6's points, ladders and wear.
- The one exception is price. Four rows park their price with Gate 92, which hides work their catalogue gate should do (R-1).

### C0 (a)
Met: n/a
> E: 01_roadmap.md L24: "Every activity or system the gate specifies meets the depth standard (program R-4)"

Gate 10 specifies no activity or system. It is the schema the catalogue gates fill.

### C0 (b)
Met: no
> E: 01_roadmap.md L25: "Nothing contradicts story canon, Rachel's rulings (program section 7 and R-3), the map program's passed gates or adopted MI ideas, or a passed gate of this program, without an entry in the conflict register."
> E: gates/gate-01_sandbox_baseline.md L163: "Hang Time | Streetball | 55 (shoes at 80)"
> E: gates/gate-06_stats_kit_rating.md L388: "Gate 4 had no rows for most of it, so it is set here and passed to Gate 92's spreadsheet."
> E: 04_decisions_log.md L168: "Prices are Gate 92's (the F rows stay as Gate 4 set them)"

Two departures from passed gates have no entry in the conflict register, which ends at XC-09:
- R-4 departs from Gate 1's store table (and the roadmap's Gate 55).
- R-1 departs from the pricing practice of Gate 6 G and Gate 4's J8. It also stretches ED-132's "Prices are Gate 92's", which sits in the web store's paragraph, to every price with no Gate 4 row.

The rest holds:
- Rachel's XD-10 and XD-11 are carried, with one firmware slip (M-10).
- The first trophy (the Krane's head) is named as Gate 8 B4 and ED-159 name it.
- The roster is linked, never copied.
- The map program's Gate 10 cites this scheme rather than clashing with it.

### C0 (c)
Met: yes
> E: 01_roadmap.md L26: "Every GDD item it touches carries its DOC-04 19.4 row and era"
> E: gates/gate-10_item_database.md L538: "`era_1` copies Gate 8's Era 1 state. An item above the Era 1 line (DOC-04 19.1) is never World in Era 1 (C0 c)."
> E: gates/gate-08_era_line.md L399: "**Open (D-81)**: learning tricks (B5); the parks are World (MI-067); the events Nothing"

- Every row carries `era_1`, `era_2`, `use_door` and `doc04_row`.
- The 19.4 rows Gate 8 gives (102, 108 and 131) are filled.
- Nothing above the Era 1 line is World in Era 1. The revolver is World as the story's grounded gun, and the chrome is Nothing, being above the tech line.
- ED-190's split of `era_2` and `use_door` answers attempt 1's R-5.

The slips are Minor: the skate row's `era_1` cites D-67 against XG-108 (M-3), and some store-stock rows lack their T5 door (M-4).

### C0 (d)
Met: no
> E: 01_roadmap.md L27: "Its numbers add up and match the economy model (Gate 4, then Gate 92) and every earlier gate that prices or rates the same thing (R-10)."
> E: gates/gate-06_stats_kit_rating.md L389: "Grade equals C.6 tier."
> E: gates/gate-06_stats_kit_rating.md L378: "Within 25% of its family's ladder price (below; where two grades' bands touch, the edge belongs to the higher grade only, so no two grades share a price, K3)"
> E: gates/gate-10_item_database.md L279: "An item's tier is the C.6 band its price sits in (F001 to F005: from $25k, $100k, $400k, $1.5M, $5M); below $25k it is 0"

Every sample number adds up (Criterion (3)). The rules do not:
- B3's price-based tier cannot equal grade across Gate 6 G's band (R-3).
- E1 moves to Gate 92 the prices that Gate 6 G and Gate 4's J8 leave to the gate that writes the rows, with Gate 92 checking them (R-1).

### C0 (e)
Met: yes
> E: 01_roadmap.md L28: "Every new name passes the naming bible (Gate 3)"
> E: gates/gate-10_item_database.md L428: "Pocket-Rocket CR-Z88 (the roster's in-world name)"

- The names are descriptive working names (named by kind, Gate 3 A2) or cleared Gate 3 names (the Gold Cage, Chrome & Co.).
- "Six-step" is the dance's own term.
- No art brief names a real product.
- JDM-01's roster name contains a real model code. Gate 10 uses it as the roster stands until Rachel rules (Gate 3 C2) and sends it on (XF-571). That is the right handling for a name this gate does not own.

One name slip: "Fibra" for Atelier Fibra (M-6).

### C0 (f)
Met: yes
> E: 01_roadmap.md L29: "(f) **Limits.** R-8 holds."
> E: 00_program.md L40: "No harm to minors anywhere, and nothing on Stein Island shows or implies it."
> E: gates/gate-10_item_database.md L541: "No row describes harm to a minor (R-8)."

- E4 bars any row that describes harm to a minor.
- Troop 66's arsenal has no row.
- No sample breaks R-8.
- The Vehicles sheet's `adult_in_trunk` field follows Gate 7.

### C0 (g)
Met: yes
> E: 01_roadmap.md L30: "Every adopted sandbox idea (SB-nnn) whose"
> E: gates/gate-01_sandbox_baseline.md L371: "The 43 adopted ideas of session 1 land in the gates listed in the idea ledger's index"

No idea lands at this gate:
- No SB idea's "Where it lands" names Gate 10.
- Gate 1 section E lands no MI idea here. I searched the SB ledger, Gate 1 E and the map idea ledger; the map ledger's "Gate 10" mentions are the map program's own Gate 10.

The samples carry, in `idea_refs`, the ideas of the gates they stand for. One reference is wrong (M-5).

### C0 (h)
Met: yes
> E: 01_roadmap.md L31: "Everything waiting on Rachel, the story thread or the map thread is marked so and is not presented as decided."
> E: 04_decisions_log.md L225: "grade is the competition grade, and equals tier only where C.6 gear fills a slot"
> E: gates/gate-10_item_database.md L622: "JDM-01 roster note (XF-571)"

- ED-184 to ED-190 are logged as "Rachel may veto".
- The roster name question is sent on (XF-571).
- The stale store names are ledgered (XF-570).
- Map sites are PENDING for the map thread.

Nothing waiting on someone else is presented as decided.

### C0 (i)
Met: yes
> E: 01_roadmap.md L35: "Every passed gate it touches still stands, and every source it cites is at its current version, or is marked pending (R-9)."
> E: gates/gate-10_item_database.md L624: "Nothing rests on Gate 9; CON.PPC and TRP `hq_bound` wait for it"

- Gates 1 to 8 still stand (see below).
- The sources are at their current versions: Appendix C v2.12, roster v3 and Gate 3's current names.
- ED-190 reads Gate 5 T5's "rare stock" as G4 and G5, and logs that reading (XF-572).
- Nothing rests on Gate 9. TRP.MNT.0001's `hq_bound` comes from Gate 8 B4, which has passed.

### C0 (j)
Met: n/a
> E: 01_roadmap.md L32: "Every activity that has a reference Rachel named (program R-5) states how it delivers that feel."

Gate 10 specifies no activity or competition, so it owes no feel and no broadcast moments. RIV's `walkout_sheet` key and VEN's `broadcast` key leave room for the spec gates.

### C0 (k)
Met: yes
> E: 01_roadmap.md L34: "Every game or system in which Troop 66 appears follows XQ-11's answer, or its working assumption until Rachel rules."
> E: gates/gate-10_item_database.md L540: "Troop 66's arsenal has no row in any catalogue (XG-036; Gate 17's rule)."

Troop 66 appears only in that E4 rule. No catalogue row offers its arms, and no sample is a Troop 66 row.

### C0 (l)
Met: yes
> E: 01_roadmap.md L33: "Nothing is domestic busywork"
> E: gates/gate-10_item_database.md L291: "A running cost (chrome meds and servicing, hull cover, lapsing training) with its price ref"

The only recurring-duty fields (`upkeep`, `repair`, `wear_per_use`) are costs from Gate 6 E, not tasks. Nothing in the schema asks the player to do chores.

### Required corrections

Attempt 1's Required findings, checked against version 2:
- **R-1 (store names): fixed.** Gate 3's current names are in the samples, the Codes sheet, A2 and C, and Gate 1's stale names are ledgered (XF-570). One slip remains (M-6).
- **R-2 (spec IDs): fixed.** A7 gives SPC.ggg.nnnn for every spec gate, and ED-188 is amended.
- **R-3 (codes and homes): partly fixed.** BOS families, scopes, nets and tranquillisers, and hunting rifles and their loads now have one home each. Boss keys still have two (R-2 below).
- **R-4 (tier had no home): partly fixed.** `tier` is now a field (ED-189), but its price rule clashes with grade inside the band (R-3 below).
- **R-5 (eras): fixed** by ED-190 (`era_2`, `use_door`, `xg_rows`), with slips (M-3, M-4).

Attempt 1's M-2 (tokens without comments) is not fully done (M-2 below).

**R-1. Who prices a row with no Gate 4 row.**

The problem:
- E1 gives "web markups and every price without a Gate 4 row" to Gate 92 (Gate 10 L494; G repeats it at L577).
- A field holds `PENDING:Gnn` until its owner passes (L497).
- So every catalogue gate whose rows have neither a Gate 4 row nor a Gate 6 G ladder leaves `price` as PENDING:G92. Under ED-185 it can still pass, because the field is not its own. The samples show four such rows:
  - Bates Juice (Gate 32);
  - the propeller and the avionics (Gate 63);
  - the surf rod (Gate 51).

Why it matters:
- Those gates cannot meet the second half of K3: "a meaningful choice at each price band (no item strictly better than another at the same price)" (roadmap L47).
- Gate 92's deliverable is "the spreadsheet rebuilt from every catalogue and payout" (roadmap L547). It would have to invent those prices instead of rebuilding them.

What it departs from:
- Passed Gate 4's J8 hands costs without a figure to their gates: "Each gate sets the figure inside the limit given here, and Gate 92 checks it" (Gate 4 L526).
- Passed Gate 6 G set the kit prices that had no Gate 4 row and "passed [them] to Gate 92's spreadsheet" (Gate 6 L388; the operator rig at L315).
- Gate 11's ED-198 already sets its own prices, "all to Gate 92".
- ED-132's "Prices are Gate 92's (the F rows stay as Gate 4 set them)" sits in the web store's paragraph. It does not cover every catalogue price.

The samples contradict E1 twice:
- The kit rows carry Gate 6 G prices that have no Gate 4 row.
- The four PENDING:G92 rows say "Gate 63 proposes", "Gate 51 proposes" and "Gate 32 proposes", but there is no field where a proposal can go.

A later gate would build something different: those gates would ship unpriced rows.

A fix must show:
- (a) E1 and G name the catalogue gate as the owner of every price that has no Gate 4 row. That gate sets the price on a ladder it states, under Gate 6 G's rules (the 25% band, the edge, the ceiling and the trick premium), and `price_ref` names that ladder.
- (b) Gate 92 checks and retunes those prices, as Gate 4 J8, Gate 6 G and ED-198 already work.
- (c) Web markups stay Gate 92's (ED-132, ED-187).
- (d) The four PENDING:G92 samples carry the owner gate's token or a price.
- (e) The decision is logged.

**R-2. Boss keys have two homes (attempt 1's R-3, not fully fixed).**

The problem. Gate 10 files keys as HNT.KEY rows in three places:
- A2 gives HNT a KEY family: "boss keys (48 to 50; C.14: no points)" (L76).
- B4's BOS row reads "key_kit (HNT KEY rows)" (L319).
- C's 48-to-50 row files "keys as HNT.KEY rows linked by `key_kit`" (L355).

But every key C.14 names already has a home in another catalogue. Appendix C L647 lists "silver buckshot for the Wolfman, liquid nitrogen for the Blob, elephant rifles, harpoons, shock nets":
- silver buckshot is one of Gate 26's special loads (roadmap L189: AMO.SPL);
- elephant guns are Gate 17's (L143: WPN.HVY);
- harpoon guns are Gate 18's (L148: WPN.EXP);
- the live-capture shock nets are Gate 19's (L153: HNT.CAP);
- the Blob's liquid-nitrogen cannon is a weapon.

This breaks E1's own tie-break (a thing "sits in the one A2 names first for it, and the other gate links it", L499) and H's "Each thing has one home". Gates 48 to 50 would write HNT.KEY rows for things that Gates 17, 18, 19 and 26 also write.

A fix must show:
- Each key is filed once, by what it is, with its owner gate.
- BOS `key_kit` holds those IDs.
- Gate 6's rule "Keys (C.14) | No points; required for one boss" (Gate 6 L385) is carried as a mark on the row or on the boss sheet, not as a second row.
- HNT.KEY is removed, or kept only for keys that are nothing else, under a written rule.
- A2, B4 and C agree.

**R-3. Tier and grade disagree inside the price band (attempt 1's R-4, not fully fixed).**

The two rules:
- **Tier by price.** B3 makes tier "the C.6 band its price sits in (F001 to F005: from $25k, $100k, $400k, $1.5M, $5M)" (L279). It also says "For C.6 stat gear that fills a slot, grade equals tier" (L280). This is ED-189's own aim and Gate 6 G's "Grade equals C.6 tier" (Gate 6 L389).
- **The price band.** E2 follows Gate 6 G (Gate 6 L378). A grade's price sits within 25% below its ladder price, and a single-price Gate 4 row is the ceiling (L506). A row with a trick is priced above every trick-free row of its grade (L510).

Why they clash:
- For C.6 gear, the ladder prices are the band floors themselves: $25k, $100k, $400k, $1.5M and $5M a slot.
- So a G3 chrome eye may cost $300k to $400k, and every price below $400k is tier 2 by B3's rule. Such a row has grade G3 and tier 2.
- Any grade that has a trick row has trick-free rows below the ceiling, and those rows always break the rule.
- The sample avoids the clash only by sitting at exactly $400k (CHR.EYE.0001, L401).

Every gate that writes C.6 gear that fills a slot would settle this its own way: chrome at Gate 30, rifles and scopes at Gates 13 to 22, 24 and 47, power sneakers at Gate 80.

A fix must show:
- One mechanism that gives the same tier and grade at every price E2 allows. For example, each tier's price band could start 25% below its F row, or tier could be the grade for C.6 gear that fills a slot.
- B3, B5, E2 and ED-189 state it alike, logged as an amendment the way ED-188 was.
- The samples are consistent with it.

**R-4. Concrete Jam's competition shoes have no writer.**

What the roadmap and Gate 1 say:
- The roadmap gives Gate 55 "Hang Time's competition gear (C.8, C.10: compression sleeves, jerseys, crew training; the shoes are Gate 80's)" (L354).
- Gate 1's store table reads "Hang Time | Streetball | 55 (shoes at 80)" (L163).

What Gate 10 says:
- "Competition shoes are KIT rows (ED-120)" (L80).
- KIT belongs only to Gates "55; 69 to 73" (L75).
- C lists Gate 55's rows as "sleeves, jerseys, crew training" (L357).
- C gives Gate 80 only SHO families.

So the shoes fall between Gates 55 and 80, though they are Concrete Jam's biggest slot (Speed 80, Dunk 80, Block 50; Gate 6 L239). Nothing records the change from the roadmap and Gate 1: there is no XC entry and no ledger row.

A fix must show:
- One named writer for the KIT.CJM shoe rows. For example, Gate 55 writes them with Gate 80's companies as makers, or Gate 80 writes them in its own KIT.CJM serial block and is added to KIT's gates.
- A2, C's rows 55 and 80, and a record against the roadmap's Gate 55 and Gate 1's store table (in the ledger or the conflict register) all agree.

### Minor findings

**M-1. Non-Item sheets lack seven core fields.** The Bosses, Rivals, Venues, Contracts and Moves sheets have 22 columns. They have no `maker`, `store`, `sold_where`, `web_markup`, `delivery`, `resale` or `rarity`.
- B1's K1 (L234) puts every core field on every row except Vehicle-ref rows, as NONE where "Applies to" excludes the kind.
- D1 (L433) says every core field is present.

Add the columns as NONE, or restate K1 by sheet.

**M-2. Tokens still carry comments.** Section I says "tokens carry no comments" (L613), but some cells still mix a token with text:
- JDM-01 `seats`: "2 (PENDING:G63 confirms)";
- CHR.EYE.0001 `upkeep`: "Daily meds and servicing (PENDING:G31)";
- BOS.HUN.0001 `habitat`: "PENDING:G48 (map site)";
- VEN.CJM.0001 `map_ref`: "PENDING:G58 (the map thread sites it)";
- MOV.BRK.0001 `input`: "PENDING:G72 (MD-01's combo input)";
- CAR.TYR.0001 `applies_to`: "Roster street cars (PENDING:G63 sets which classes)";
- the WPN and ATT `combat_stats`: "other keys PENDING:G27".

Clean them, or say in B1 how a partly set field is written.

**M-3. Era slips in the skate and dance rows.**
- KIT.SKT.0001's `era_1` reads "Nothing (D-67)". But the row it cites in `xg_rows`, XG-108, gives skateboarding as "Open (D-81)" with the events Nothing (Gate 8 L399). The dance sample, under the same rule, reads "Open (D-81): moves only; competitions Nothing". Use one form, and cite XG-108, not D-67.
- KIT.DNC.0001 and KIT.SKT.0001 give `era_2` as "D1 at Stranger (Gate 8 B3; XG-082)". But Gate 1's store table has no dance or skate hobby store, and both rows' `store` is PENDING:G72 or PENDING:G73. Their door should follow the store that Gates 72 and 73 name.

**M-4. Store stock without its T5 door.** E4 asks store stock to give the store's door by T5 rank and to cite the XG row it is read from (L533, L535). These samples give neither:
- ATT.OPT.0001, AMO.HGN.0001 and CLO.OUT.0001: "D1 at the stores";
- WPN.HGN.0001: "D1 at the stores by rank";
- UNI.ARW.0001: "D1 at the houses' stores";
- SHO.GEN.0001 and COL.WAT.0001: "D1: the trade";
- MAR.PRP.0001 and AVN.AVI.0001: "D1: the parts stores".

Name the rank (Stranger) and the XG row.

**M-5. RIG.RAM.0001.**
- Its `idea_refs` is SB-026, "Names on the Wall", which lands at Gate 62 (racing titles) and has nothing to do with the ram.
- Its `tier` is NONE. But the row calls the ram "a contact weapon", and Gate 4's J8 prices the war-rig build as "Tier 3 to tier 5 gear prices ($400k to $5M a part)".

Set tier 3, or say why rig parts carry no tier.

**M-6. Two slips in C and the header.**
- C's row 63 gives CAR "`tier` and `grade`" (L360). But ED-189's tier covers armour, chrome, weapons, weapon mods and power sneakers only, and the CAR sample's tier is NONE. Say `grade` only.
- "Fibra" (L21, L360) should be "Atelier Fibra" (Gate 3 L269, L400).

**M-7. Game codes are missing.**
- A3's twelve game codes include none for the competitions that Gate 6 D.10 says use the model (Gate 6 L325): the sky playground, the Circus and the mech league.
- There are none for Gate 62's boat and air circuits either, though MAR's `effect` is "on the boat or sub's own Speed scale (Gate 6 D.1)" (L306). The MAR sample is G0 with `game` NONE.
- VEN's gates (L86) omit Gates 51, 52, 68 and 75.

A6 lets codes be added later, so this is Minor. List them now, or bind Gates 51, 52, 62, 68 and 75 to add them.

**M-8. Rivals have no AI skill or playstyle key.** B4's RIV row (L320) has no key for AI skill, which Gate 6 C.4 puts on the rating scale (Gate 6 L132). It has no key for playstyle either, which Gate 58's acceptance (5) needs: "Every Section 8 squad has ratings and a playstyle" (roadmap L370). Add `ai_skill` and `playstyle`.

**M-9. The collectors' shelf.** C's row 83 covers "Cards and the shelf" with COL.CRD and COL.SLD only (L372). SB-042's figures (the Grimlings), art, records and oddities have no family, and Gate 87 has no display-slot type.

**M-10. Firmware.**
- **Owner.** A2 gives CNS.FIR "firmware packs (ED-133)" to Gate 32 (L83). But Gate 32's roadmap scope is Bates Juice, combat consumables and the crash and dependence model (roadmap L225). XD-11 landed firmware at Gates 7, 29 to 31, 42, 89, 92 and 94 (00_program L162), and Gate 31's entry has "firmware updates as an installed-software maintenance loop" (roadmap L221). Name Gate 31 as the owner, or log the move to Gate 32.
- **Where it is sold.** E3 files firmware as Web-only contraband (L518, copying ED-132). But ED-133 says "Firmware is sold by Bates and on the shadow web store" (04_decisions_log L169), so `sold_where` should be Both.

**M-11. Serial blocks.** Blocks go "in the order the gates pass" (L51), which does not work as written:
- Rows are written before a gate passes.
- Under XD-12a, gates draft in parallel; Gates 77 to 79 share CLO, for example.
- There is no rule for a gate that fills its block.
- The first block, 0001 to 0999, holds 999 serials, not 1,000.

Claim the block on the Codes sheet when a gate starts writing.

**M-12. `line` can re-point.** `line` holds "the ID of the line's first row (its lowest grade or earliest stage)" (L53, L246). If a lower grade is added after the first row is written, that wording moves every row's `line`. Fix the line at the first row written, and drop the words in parentheses.

**M-13. Hunting dogs have no home.** Gate 47's deliverable includes "hunting dogs (declined SB-012 reconsidered with its fixes" (roadmap L311). Gate 4 prices them at F096: $20k to $500k, "reconsidered at Gate 47". But HNT has no family for them, and section I marks SB-012 as declined (L614). Give them a family, or bind Gate 47 to add one if it adopts them.

**M-14. Mounted weapons come from Gates 18 and 21, not only 21.**
- A2's RIG row (L73) and B4's `mounts` key (L308) say mounted weapons are Gate 21's rows only.
- But Gate 18 owns "mounted and vehicle weapons (... cross-referenced)" (roadmap L148).
- Gate 1's store table has Slag Bros Armoury stocking "mounted weapons from 18 and 21" (L166).

Name both gates.

**M-15. BOD's costume keys are described but not listed.** B4's BOD row describes "moveset_change and how it is earned (MD-01)" for costumes (L304). Neither key is in the key list or on the Schema sheet.

**M-16. Two samples do not fit B3's repair fields.**
- SHO.GEN.0001 is repaired at the Throne ("F059, full restore") with `max_loss_per_repair` NONE. But B3 allows NONE only "if never repaired" (L289). The Throne's true loss is 0, "with no loss of maximum" (Gate 6 L338), which is outside B3's 1 to 5. Allow 0 for the Throne.
- COL.WAT.0001 has `max_condition` NONE, which B3 keeps for items that do not wear, yet its `repair` is "Store (service)".

### Optional

- **O-1.** G could restate ED-132 (1) as a per-store Counter-only check that binds Gate 95. Attempt 1's O-1 is deferred only in section I (L628) and XF-573.
- **O-2.** The roster's real model codes (XF-571, JDM-01) could become one XO row, so every vehicle gate finds the rule.
- **O-3.** Two counts cover the item sheets only: "31 rows in all" in D (L388), and "The 31 rows hold 100 PENDING tokens" in D1 (L438). With JDM-01, the workbook has 32 rows and 101 tokens. Say so.
- **O-4.** The web store's delivery wait (ED-132 (2)) could be its own field for Gate 92, next to `web_markup`.
- **O-5.** A6's list of this program's own codes (L142) omits Gate 4's A and J rows (for example A09 and J8). No collision is possible with three-letter codes, but the list should be complete for later checks.

### Earlier passed gates still stand

Gates 1 to 8 are passed: 00_program section 6 gives "8 of 100", and Gate 8 passed at attempt 5. Gate 10 reopens none of them. Where it reads one, it records the reading:
- Gate 1's stale store names (XF-570);
- Gate 5 T5's "rare stock", read as G4 and G5 (ED-190, XF-572);
- Gate 7 D2's van set and oddities (A5, ED-186);
- Gate 8 B4's HQ-bound first trophy, taken from the passed gate, not from Gate 9.

The conflicts with passed gates are Gate 10's to fix, not reasons to reopen those gates:
- R-4 departs from Gate 1's store table.
- R-1 departs from the pricing practice of Gate 6 G and Gate 4's J8.

Gate 9 is unpassed. Nothing in Gate 10 relies on it: CON.PPC and TRP `hq_bound` wait for it (L624).

### What I read

**Read:**
- **Program files:**
  - the brief (brief_a2.md) and PATHS_IN_THIS_REPO.md;
  - 00_program.md: section 2 (R-1 to R-10), section 3, section 6, and section 7 (XD-06, XD-10, XD-11, XD-12a);
  - 01_roadmap.md: C0, K1 to K4, the Gate 10 entry, every catalogue entry, and the entries of Gates 17 to 19, 26, 31, 32, 47, 55, 58, 66, 80 and 92;
  - the attempt-1 findings (findings_a1.md); the v1 archive, by search only.
- **Gate 10:**
  - gate-10_item_database.md, all 628 lines;
  - gate-10_item_database.xlsx, every sheet and cell, opened with openpyxl. My scripts ran in /tmp: a dump, a row-by-row listing, token and empty-cell checks, a roster check and a collision census.
- **Gates 1 to 8:**
  - Gate 1: B2 and its store table, and E.
  - Gate 2: the template and its example (L146).
  - Gate 3: A1 to A4, C2, E1 and E2.
  - Gate 4: the F register (F001 to F164), and the A rows and J8.
  - Gate 5: T5 and the cross-table.
  - Gate 6: A to I.
  - Gate 7: D1 and D2.
  - Gate 8: B3, B4, B5 and the C register.
- **Records:**
  - 04_decisions_log.md: ED-018, 070, 118 to 126, 130 to 133, 159 to 161, 184 to 190, 198, 200 and 201;
  - 02_findings_ledger.md: XF-519, 520, 546, 547, 555 and 563 to 573;
  - working/conflict_register.md (XC-01 to XC-09);
  - the sandbox idea ledger (SB-026; Where it lands), Appendix D (SB-026, SB-042), and the map idea ledger by search.
- **Sources:**
  - Appendix C v2.12: C.6, C.8, C.9, C.10, C.14, C.15 and C.16;
  - roster v3, "All Vehicles Master", all 205 models.
- **Map program:** its gate-10_grid_ids_naming.md (sections 1, 2.3 to 2.5, and 3.1 to 3.4).
- **Collision census:** all 385 text files under projects/fortuna-bay, searched by script.
- **Checker:** tools/check_gates.py, in full. I checked all 65 evidence lines above against the reviewed commit with git show, using the checker's own rule (within 5 lines, whitespace normalized), and every one was found.

**Not read:**
- Gate 9: it is unpassed, and I did not rely on it.
- Gates 11 and later, beyond searched lines (ED-198 is Gate 11's).
- The story-plan Claude Doc and its exports: not needed for this gate.
- The story working files, the DOC-04 extracts and the map program's other gates, beyond the census and searches.
- /mnt/project-files: not used, as the brief says.

No stored memory was read or used for this review.

Verdict: REVISE
R-1 Name the catalogue gate as owner of every price with no Gate 4 row, on a stated ladder under Gate 6 G's rules; Gate 92 checks and retunes; web markups stay Gate 92's.
R-2 File each boss key once, by what it is; key_kit links those IDs; HNT.KEY removed or limited by a written rule; A2, B4 and C agree.
R-3 One mechanism that keeps tier equal to grade for slot-filling C.6 gear at every price E2 allows, logged as an ED-189 amendment.
R-4 Name the writer of Concrete Jam's competition shoes and record the change from roadmap Gate 55 and Gate 1's store table.
M-1 Non-Item sheets lack seven core fields; D1's K1 claim is untrue for five rows.
M-2 Some PENDING tokens still carry comments, though section I says they do not.
M-3 The skate row's era_1 cites D-67 against XG-108; the dance and skate rows' era_2 cite a hobby store that does not exist yet.
M-4 Store-stock samples give era_2 without the T5 rank or XG citation that E4 asks for.
M-5 RIG.RAM.0001: wrong idea_ref (SB-026), and tier NONE against J8's tier 3 to 5 war-rig gear.
M-6 C gives CAR a tier against ED-189; "Fibra" should be Atelier Fibra.
M-7 No game codes for D.10's competitions or Gate 62's boat and air circuits; VEN's gate list is incomplete.
M-8 RIV has no AI skill or playstyle key.
M-9 Gate 83's shelf has no families for figures, art, records or oddities, and Gate 87 has no display slot.
M-10 Firmware: owner given as Gate 32, not Gate 31; sold Web-only against ED-133's Bates and web.
M-11 Serial blocks by pass order do not work for gates that write in parallel.
M-12 `line` can re-point when a lower grade is added later.
M-13 No home for hunting dogs (F096, Gate 47).
M-14 Mounted weapons are Gates 18 and 21, not Gate 21 only.
M-15 BOD's costume keys are described but not listed.
M-16 SHO.GEN.0001's Throne repair and COL.WAT.0001's service do not fit B3's repair fields.