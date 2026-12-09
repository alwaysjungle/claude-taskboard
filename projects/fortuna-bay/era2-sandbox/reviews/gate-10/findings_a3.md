Reviewed commit: 4ea5a5cc89f4346dff240280e7e6e96e18e7b0e6
Deliverable: gates/gate-10_item_database.md
Critic: Claude Code general-purpose subagent, Opus 5.5, max effort, launched 2026-12-09T03:21Z
Started: 2026-12-09T03:21Z
Finished: 2026-12-09T03:55Z
Tool calls: 90 (my own count, including the closing date call and this hand-back)
Verdict: PASS

**Verdict.** PASS. Version 3 meets:
- the roadmap's three acceptance criteria for Gate 10;
- XD-10, as ED-132 rules it;
- the hand-offs from Gates 1, 2, 6 and 7;
- every C0 item that applies.

All four of attempt 2's Required findings are fixed. I checked each one below. The fixes open no new hole that would make a later gate build something different. Everything left sorts as Minor under XD-06: eleven small findings and five optional points. The findings cover sample slips, two mappings in section C that clash with section B's own field definitions, and wording and counts.

**Attempt 2's Required findings, checked again against the files.**
- **R-1, who prices a row with no Gate 4 row: fixed.**
  - E1 (L501) gives each such price to its catalogue gate, on a ladder that gate states, under Gate 6 G's band rules.
  - Gate 92 checks and retunes those prices and never invents one.
  - These all say the same:
    - B2's `price_ref` (L269);
    - G's Gate 92 row (L593);
    - ED-212 (decisions log L248);
    - the four samples: MAR and AVN carry PENDING:G63, FSH carries PENDING:G51 and CNS carries PENDING:G32.
  - Only D1's count of those rows is wrong (M-10).
- **R-2, boss keys with two homes: fixed.**
  - HNT.KEY and `boss_key_for` appear nowhere in either file. I searched both files, including the Codes and Schema sheets.
  - Each key that C.14 names is filed once, by what it is (AMO.SPL, WPN.HVY, WPN.EXP or HNT.CAP).
  - BOS `key_kit` lists each key by its ID. See A2 L78, B4 L317 and L325, C L362, E1 L507, G L579 to L580, and ED-213.
  - The new wording about key points is M-3.
- **R-3, tier against grade inside the band: fixed.**
  - B3 (L285 to L286), B5 (L335), E2 (L513) and ED-189 as amended (L225) all make tier equal the grade for C.6 gear that fills a slot, at any price its band allows.
  - Tier by price applies only where no slot is filled.
  - The samples agree:
    - the chrome eyes and the plough ram are G3 and tier 3;
    - the armour-weave lining is tier 1 at G0;
    - the revolver and the pistol scope are tier 0 at G0.
  - The wording that is left is M-2.
- **R-4, Concrete Jam's competition shoes had no writer: fixed.**
  - Gate 80 writes them as KIT.CJM rows in its own serial block, with its shoe companies as makers.
  - Gate 55 writes the rest of Hang Time's gear.
  - See A2 L77 and L82, C L364 and L377, G L583, the Codes sheet, and ED-214.
  - Roadmap Gate 55 (L354) and Gate 1's store table (L163) already say this, so no conflict entry is needed.

### Criterion (1)
Met: yes
> E: 01_roadmap.md L103: "(1) Every catalogue gate's fields are covered."
> E: gates/gate-10_item_database.md L333: "The roadmap names twelve columns for the database: name, maker, family, tier, stats, price, source, era, store, rarity, wear and art brief."
> E: gates/gate-02_pillars_and_template.md L146: "**ID:** fixed at Gate 10."
> E: gates/gate-07_player_in_era2.md L344: "Gate 10's item database carries seats per model, with Gates 63 and 65 for cars."
> E: 04_decisions_log.md L168: "web prices carry a markup and a delivery wait, and nothing bought online raises store rep"
> E: 02_findings_ledger.md L525: "SVC-03 double row closed by Gate 10 A5 (ED-186, pending its pass); oddities open: Gates 62 and 75"
> E: 02_findings_ledger.md L526: "Gate 10 A5 gives per-model columns and the 50% to 150% rule (ED-186); values open: Gates 62, 63, 65, 75"
> E: gates/gate-01_sandbox_baseline.md L152: "each store's stock in the catalogue gate named in the store table below"
> E: gates/gate-06_stats_kit_rating.md L385: "No points; required for one boss"

- **Coverage.** The roadmap marks 36 gates as catalogue gates: 13 to 22, 24 to 26, 30, 33, 47 to 49, 51, 55, 58, 61, 63, 65 to 67, 69 to 73, 78 to 80, 82 and 83. Gate 50 is a spec gate.
  - I read each of the 36 entries' deliverable and acceptance lines. I looked for every thing they name in C, B2, B3 and B4.
  - All 36 have a row in C. Every thing they name has a field or an ext key:
    - **Weapons:** period, reach, Mk. stage, how a weapon is obtained and what certifies it, rumour chains, curses and relocation.
    - **Gunsmithing:** slots, trade-offs and the bench.
    - **Skins:** their fields, with no stats.
    - **Ammunition:** ammo types, special loads, components and weight.
    - **Chrome and the body:** chrome by slot and tier, and sculpt rungs with procedure, recovery and risks.
    - **Hunting and fishing:** the boss sheet, tackle and grounds.
    - **Competitions:** courts, squads with ratings and playstyle, and rival tiers.
    - **Vehicles, rigs and bots:** parts by grade, cosmetics, rig mounts and bot weight classes.
    - **Moves:** teacher, input and chains.
    - **Fashion and collectibles:** house, season and the Read; shoes' release, count and shine; collectibles' set, pull rate and display slot.
  - All twelve of the roadmap's named columns are present (B5), with tier as its own field.
  - Gate 18's "physical safe cash" fits the `cash` field, because all of the player's Era 2 money is physical (Gate 4 A, XQ-01).
  - Some mappings have problems:
    - M-4: C puts Gate 20's theft places in `store`, which clashes with B's definition of that field.
    - M-5: C puts Gate 61's racer's car in `applies_to`, which the Rivals sheet does not have.
    - M-9: Gate 19's beanbag and pepper rounds have no named home.
  - Each of these things still has a place a gate can use, so coverage holds.
- **Gate 2's field 1, "ID: fixed at Gate 10": handled.**
  - A7 gives every spec gate from 24 to 89 its `SPC.ggg.nnnn` ID (ED-188 as amended).
  - A spec written in parts shares its first part's ID as `line`.
  - The table matches the roadmap's spec gates.
- **Gate 7 D2, XF-519 and XF-520: handled.**
  - A5 gives each model exactly one trunk class, by its roster class.
  - SVC-03 sits only in Service: Armored. That closes XF-519's double row.
  - Roster v3 really has no van-bodied Service model. I listed its Service classes: Armored ×3, Box Truck and Bus / Coach.
  - The eight oddities take the nearest class above them.
  - The per-model trunk and seat columns, with the 50% to 150% rule, answer XF-520. The values go to Gates 62, 63, 65 and 75, and ledger rows L525 and L526 are updated.
  - JDM-01's trunk figures match D2's 90s/00s Tuner row: $10M, 100 kg, rack 2, One.
  - The seat default is not defined anywhere (M-6).
- **Gate 1's XG-080, XG-082 and store table: handled.**
  - Every store in the table maps to a catalogue gate. That gate's C row and the `store` rule carry the store under Gate 3's current name (E1). The old names are ledgered as XF-570.
  - XG-080's door goes in `use_door` (E4).
- **Gate 6 G, the K3 ranges and Gate 6 B to E: handled.**
  - Grades run G0 to G5, and points are slot points × the grade's share.
  - The schema carries spread, a trick worth at most 2, and wear within ±50% of D's figure.
  - Each repair takes 1 to 5 points off the maximum, or 0 at the Throne.
  - E2 carries the band, edge, ceiling and trick-price rules.
  - B3's `repair` field includes Session for lapsing training.
  - Keys go in BOS `key_kit`.
- **XD-10 (ED-132): handled.**
  - The fields are `sold_where` (Counter, Web, Both, None), `web_markup` (Gate 92's) and `delivery` (Hand, Base, Desk), with ED-187's rules:
    - a web order goes to a base, and the player needs a base to order;
    - the web is never cheaper than the counter;
    - contraband is Web, and store exclusives are Counter;
    - the web raises no store rep or maker loyalty;
    - web cash is physical.
  - ED-132's delivery wait has no field of its own. Gate 92 can set it as one rule, and XF-582 already holds it (Optional O-1).

### Criterion (2)
Met: yes
> E: gates/gate-10_item_database.md L45: "is the catalogue code, then the family code, then a four-digit serial."
> E: sources/map/gate-10_grid_ids_naming.md L283: "which cannot be read as map IDs, and none of their codes is a map prefix."
> E: sources/map/gate-10_grid_ids_naming.md L273: "uses 41 prefixes: A, ACT, AIR, BRD, C, CH, D, DOC, DOM, DOS, ED, EUR"
> E: gates/gate-10_item_database.md L53: "the first block is 0001 to 0999 (999 serials, as 0000 is never used), the next 1000 to 1999, and so on."

- **My own check.** I ran Python from stdin and saved nothing.
  - I scanned all 395 text files in the checkout for the dotted shape and for every LETTERS-digits prefix. That covers this program, the map files, the story files, the DOC-04 extracts and the other sources.
  - Outside Gate 10's own files, the only dotted `CCC.FFF.nnnn` ID is map Gate 10 citing `WPN.HGN.0001` as the sandbox's scheme (above). A6's line "no file uses the dotted form" is therefore out of date, but its result stands.
  - I found 216 distinct hyphen prefixes. That is more than A6's 131, because I also scanned reviews, working files and sources.
  - None of them equals any of the 26 catalogue codes, any family code or any game code. The only matches when case is ignored were prose or a roster model name (Top, DRG450), not ID schemes.
  - No family code equals one of the program's letter-and-number codes.
  - The story's dotted sub-IDs, such as L-06.S1, keep a hyphen and a letter, so they cannot be read as this shape.
- **Workability.** The rules work for 100 gates:
  - one row per grade, size or Mk. stage, on a fixed `line` that holds the first row written;
  - Not used for a withdrawn row (R-6);
  - re-filing with notes on both rows;
  - serial blocks claimed when a gate starts writing;
  - one home per thing, through E1's tie-break and ED-213;
  - codes set later, checked by their owner gate and again at Gates 93 and 94;
  - A7's spec IDs.
- **Slips in the ID rules:**
  - The Codes sheet already lists Gate 47's blocks, described as coming after the base gate's and as blocks of 1,000. That contradicts A1, which has a gate claim its block when it starts writing, with a first block of 999 (M-9).
  - A2's Gates column leaves out Gate 47 for WPN and AMO (M-9).
  - A7 gives one ID to gates that name several activities (38, 42, 43) and two IDs each to Gates 66, 69, 70 and 75, without saying how it decides (M-10).

### Criterion (3)
Met: yes
> E: 01_roadmap.md L47: "(K1) every row has every field of the Gate 10 schema"
> E: gates/gate-10_item_database.md L445: "The 32 rows (31 catalogue rows and the vehicle reference) hold 109 PENDING tokens"
> E: gates/gate-06_stats_kit_rating.md L376: "No item gives more points than its grade allows"
> E: gates/gate-04_economy_model.md L315: "Remote Defib Revive | $850k | each | Clean only"
> E: gates/gate-10_item_database.md L238: "A catalogue gate passes only when no row it owns has a PENDING token in a field it owns."

- **K1 (my own openpyxl run).**
  - There are 32 rows on seven sheets, with no empty cell.
  - Each row has every core field for its kind. Each Item and Service row has every gear field. Each row has every ext key of its catalogue.
  - Every ID fits A1, and each sample's `line` is its own ID.
  - The Vehicles row has B1's 16 fields.
  - I counted 109 PENDING tokens in 86 cells, as D1 says.
  - Two NONE tokens carry comments, and the trophy's price "Not cash" is outside B2's vocabulary (M-1).
- **K3.** I recomputed all twelve graded samples. Each points figure is Gate 6 D's slot points × the grade's share:
  - sleeves: Three 80 → 48;
  - bowling shoes: Slide 100 → 40;
  - barrels: Grouping 100 → 80;
  - programme: 100 and 40 → 60 and 24;
  - breaking shoes: 100 and 50 → 60 and 30;
  - deck: 100 and 50 → 40 and 20;
  - defib: Revives 100 → 40;
  - tyres: 40, 50 and 30 → 16, 20 and 12;
  - ram: 100 → 60;
  - motors: 100 and 100 → 60 and 60;
  - bait: Tracking 100 → 40;
  - chrome eyes, on the scope's 50 and 100 → 30 and 60.

  The other K3 figures also hold:
  - Each price sits exactly on its Gate 6 G ladder.
  - The wear figures are Gate 6 D's own.
  - The maximum lost per repair runs from 0 (the Throne) to 3.
  - The rival's base ratings are 8 and 9, inside T5's cap of 10, and its KR of 90 is inside 80 to 100.
- **Prices against Gate 4's F rows.**
  - Every dollar price sits inside its row or ladder: F080, F084, F086, F089, F091, F112, F119, F125, F135, F052 × 2, F063, E2's BS1, and F021 at the roster's $6,800.
  - The `cash` colours match their rows: Clean only for F052, F091, F135 and BS1, and Any cash elsewhere.
- **K4.** Every name is one of:
  - a descriptive working name;
  - a Gate 3 E-list name, in its current form;
  - a story name;
  - JDM-01's roster name (see C0 e).
- **Eras, tier and grade.**
  - Each sample's eras match Gate 8 under E4's rule. The citation slips are M-7.
  - Tier and grade follow ED-189 (amended) on every sample.
- **PENDING tokens: a fair way to fix the schema before its owners exist, not hollow samples.**
  - Every token names the later gate that the roadmap gives that field:
    - makers: Gate 23;
    - combat keys: Gate 27;
    - web markup: Gate 92;
    - prices: Gates 63, 51, 32 and 46;
    - stores: Gates 72, 73, 80 and 82;
    - squad fields: Gate 58.
  - Every graded sample carries real numbers that pass K3.
  - B1 does not let a catalogue gate pass while a field it owns still holds a token, so no token can survive into the finished content.

### C0 (a)
Met: n/a
> E: 01_roadmap.md L24: "Every activity or system the gate specifies meets the depth standard (program R-4)"
> E: gates/gate-10_item_database.md L615: "(a), (j) and (l) do not apply to a schema gate."

Gate 10 is a foundation gate: the roadmap gives it no type mark. It specifies no activity or system, only IDs and a schema. The SPC IDs it fixes belong to specs that later gates write.

### C0 (b)
Met: yes
> E: gates/gate-10_item_database.md L124: "(XG-143: never renamed or re-bodied)"
> E: sources/gdd/appendix_c_rough_concepts_v2_12.md L647: "each boss needs the right kit (silver buckshot for the Wolfman, liquid nitrogen for the Blob, elephant rifles, harpoons, shock nets)"
> E: gates/gate-03_originality_bible.md L145: "many of its names carry real codes or marques, so they are used as they stand until Rachel rules"
> E: 04_decisions_log.md L250: "Keeps the roadmap's Gate 55"

Nothing in Gate 10 contradicts:
- **Story canon.**
  - Roster IDs and names stand.
  - The Krane's head is held until the player's first base (ED-159, Gate 8 B4).
- **Rachel's rulings:**
  - C.6: everything that makes you stronger costs money;
  - C.8: competitions are gated by gear;
  - C.10: stores are distinct;
  - C.14: the keys and the first trophy;
  - XD-10, applied as ED-132, with physical stores protected.
- **The map program.** Gate 10 only links `map_ref` and places nothing. The map's own Gate 10 records the dotted scheme.
- **Gates 1 to 8.**

The decisions keep what came before:
- ED-214 matches the roadmap and Gate 1's store table.
- ED-212 follows the way Gate 4 J8 hands costs on.
- ED-190's reading of Gate 5 T5 is ledgered (XF-572).

I searched the conflict register for Gate 10 and found no entry, and none is needed. The new wording about key points (M-3) is wording only, because K3 reads Gate 6 G directly.

### C0 (c)
Met: yes
> E: gates/gate-10_item_database.md L541: "when the player can first obtain the row. For store stock this is the store's door by Gate 5 T5's store rank"
> E: gates/gate-08_era_line.md L163: "its stock is chrome, above the line, so it is Found with the ripperdocs (XG-102), not Day 1"
> E: gates/gate-08_era_line.md L402: "Fishing trophies; trophies from exploits | Nothing | Found"

- **E4's three fields.** E4 turns Gate 8's era states into three fields:
  - `era_2`: the door to where the row comes from;
  - `use_door`: the activity's door;
  - `xg_rows`: every XG row the row serves.
- **The samples match Gate 8.** I checked each sample's `era_1`, `era_2` and `use_door` against Gate 8's register and its B3. Each one matches:
  - hobby and parts stores at Stranger;
  - Chrome & Co. as Found;
  - G4 rare stock behind Friend of the House (ED-190, XF-572);
  - the Poacher's Butcher Shop at XG-042;
  - Bates Juice at XG-067, at most Rumour in Era 1;
  - hunts at XG-044;
  - E rank at the Alibi;
  - the trophy under ED-159.
- **DOC-04 rows.** `doc04_row` carries the 19.4 rows that Gate 8 gives: 102, 108 and 131.
- **The Era 1 line.** Nothing above the Era 1 line is World in Era 1: chrome, rigs and the other sci-fi gear show Nothing, and the bots show Closed.
- **Slips (M-7):**
  - The rod's `era_2` is the fishing row's Found, though the rod is store stock.
  - Three store rows cite "Gate 8 B3" where E4 asks for the XG row.

### C0 (d)
Met: yes
> E: gates/gate-06_stats_kit_rating.md L378: "Where the row is a single price, that price is the grade's ceiling."
> E: gates/gate-04_economy_model.md L264: "Gear and stats, tier 1 (armour, chrome, weapon mods, sneakers) | $25k | per slot"
> E: gates/gate-10_item_database.md L285: "its tier is the C.6 band its price sits in (F001 to F005: from $25k, $100k, $400k, $1.5M, $5M); below $25k it is 0"
> E: gates/gate-10_item_database.md L479: "The three rows whose catalogue has no Gate 4 row or Gate 6 ladder (boat and aircraft parts, tackle, Bates Juice)"
> E: 00_program.md L44: "Every price, stat and rate is a tuning placeholder, marked so once at the top of each deliverable."

- **Numbers checked.** The prices, points, wear, maximum loss and cash colours add up and match Gates 4 and 6 (see Criterion 3).
- **Who sets each price.** This is now clear (ED-212). The four rows with no ladder carry their owner gate's token.
- **Minor problems:**
  - M-2: B3 treats F001 to F005 as the floors of each tier's band for gear that fills no slot. Gate 6 G treats a single-price row as the ceiling. B3's list of C.6 gear also leaves out haul rigs.
  - M-10: D1 counts three rows where there are four.
  - M-11: the file lacks the placeholder line that R-10 asks for.

### C0 (e)
Met: yes
> E: gates/gate-10_item_database.md L482: "No real model name or trademark is used"
> E: gates/gate-10_item_database.md L137: "it is logged for the story thread as a roster note (XF-571), and the database does not change it."
> E: 02_findings_ledger.md L577: "Roster v3's JDM-01 name carries a real model code; the database uses roster names as they stand (Gate 3 C2)"

- **New names.** Every new name is a descriptive working name under Gate 3 A2. Every store and maker name is Gate 3 E2's current one, and story names are kept under A3.
- **What I checked.** I read every sample name, every art brief and the code descriptions. I found no real trademark, model name, catchphrase or franchise look.
- **JDM-01.**
  - I do believe its roster name, Pocket-Rocket CR-Z88, carries a real maker's model code.
  - The name is roster canon (D-74), and passed Gate 3 C2 says such names are used as they stand until Rachel rules.
  - Gate 10 flags the name rather than adopting it, and sends it to the story thread (XF-571).
  - It is therefore not a Gate 10 name that R-5 makes Required.
  - O-2 suggests a better option.

### C0 (f)
Met: yes
> E: 00_program.md L40: "No harm to minors anywhere, and nothing on Stein Island shows or implies it."
> E: gates/gate-10_item_database.md L549: "No row describes harm to a minor (R-8)."
> E: gates/gate-07_player_in_era2.md L380: "Never a minor and never a Troop 66 scout (R-8)."

- **Sample content.** I read every sample row's name and art brief. Nothing involves minors, scouts, Stein Island or Gill Bates.
- **Other limits:**
  - The `adult_in_trunk` column keeps D2's rule that only an adult goes in a trunk.
  - Troop 66's arsenal has no row.
  - Nothing science-fictional is World in Era 1.

### C0 (g)
Met: yes
> E: 01_roadmap.md L30: "Every adopted sandbox idea (SB-nnn) whose"
> E: gates/gate-10_item_database.md L569: "Gate 1 E lands no idea at Gate 10, and none names it."

- **No idea lands at Gate 10.**
  - I searched Gate 1 section E and working/sandbox_idea_ledger.md for any idea landing at Gate 10, and found none.
  - The map idea ledger mentions a Gate 10 twice (MI-057's era note and a canon note). Both mean the map's own Gate 10, not this one.
  - No declined idea is named for Gate 10.
- **The samples carry their rows' ideas in `idea_refs`:**
  - SB-001 on the revolver;
  - SB-004 and MI-075 on the finish;
  - MI-094 and MI-095 on the rod;
  - SB-021 on the Gold Cage and its captain;
  - SB-012 on the bait, marked as declined and reconsidered at Gate 47.

### C0 (h)
Met: yes
> E: gates/gate-10_item_database.md L10: "Every call made in Rachel's place is logged as ED-184 to ED-190"
> E: gates/gate-10_item_database.md L37: "Gate 9 (multiplayer) is not passed. No rule here rests on it."
> E: 02_findings_ledger.md L578: "Gate 5's next revision may confirm the reading in its own words"

- **Calls in Rachel's place.** Every call Gate 10 made in Rachel's place is logged, as ED-184 to ED-190 and ED-212 to ED-214. I counted all seven of ED-184 to ED-190 marked "Rachel may veto", and ED-212 to ED-214 are marked the same way.
- **Open matters are marked open, not decided:**
  - the roster note for the story thread (XF-571);
  - the reading of Gate 5 T5 (XF-572);
  - XF-520's values;
  - Gate 9's two values (`hq_bound` and CON.PPC);
  - every owner gate's PENDING token.

### C0 (i)
Met: yes
> E: gates/gate-10_item_database.md L3: "It needs Gates 3 and 6, which have both passed."
> E: gates/gate-10_item_database.md L613: "Every cited gate has passed; no rule rests on Gate 9."
> E: 02_findings_ledger.md L576: "Update the names at each file's next revision; Gate 10 E1 already rules that catalogue gates use Gate 3's names"
> E: 01_roadmap.md L19: "Fortuna Bay Era 2 sandbox program: the 100-gate roadmap (version 8)"

- **Passed gates.** Gates 1 to 8 still stand (see the section below).
- **Sources are current.** Gate 10 cites the roadmap v8, roster v3, Appendix C v2.12 and the decisions log as amended.
- **Changes to passed gates are ledgered.** Where Gate 10 touches a passed gate's text, the change is on the findings ledger:
  - Gate 1's store names: XF-570;
  - Gate 5's rare stock: XF-572;
  - Gate 7's D2: XF-519 and XF-520.
- **Gate 9.** Gate 10 does not rely on it.

### C0 (j)
Met: n/a
> E: 01_roadmap.md L32: "Every activity that has a reference Rachel named (program R-5) states how it delivers that feel."
> E: gates/gate-10_item_database.md L327: "sanctioned (Yes or No), broadcast (Gate 74's template), schedule"

Gate 10 specifies no activity and no competition. It only gives venue (VEN) rows a `broadcast` key, which the venue gates fill from Gate 74's template.

### C0 (k)
Met: yes
> E: 01_roadmap.md L34: "Every game or system in which Troop 66 appears follows XQ-11's answer"
> E: gates/gate-10_item_database.md L548: "Troop 66's arsenal has no row in any catalogue (XG-036; Gate 17's rule)."

Troop 66 appears in Gate 10 only in the rule that its arsenal has no row. Its squads, rig, bot, gauntlet and clan will be rival (RIV) and venue (VEN) rows, written by Gates 58, 66, 67, 70 and 71 under XQ-11. The schema decides nothing for them.

### C0 (l)
Met: yes
> E: 01_roadmap.md L33: "Any preparation loop (garage work, restoration, base fit-outs, handloading) states the strategy or payoff that earns it."
> E: gates/gate-10_item_database.md L297: "A running cost (chrome meds and servicing, hull cover, lapsing training) with its price ref"
> E: gates/gate-06_stats_kit_rating.md L343: "That is a cost, not a chore loop (P9): nothing is lost for good."

The schema adds no preparation loop. The `repair` and `upkeep` fields, and the Session value, only record costs that passed Gates 4 and 6 set. Gate 6 E argues that lapsing training is a cost, not a chore. The overcoat's dry-cleaning upkeep is F110's price, not something the player has to do.

### Required corrections
None. No finding passes XD-06's test. For each finding below, the later gate would build the same thing, because the rule it needs is already stated elsewhere in Gate 10 or in a passed gate.

### Minor findings
- **M-1. Tokens with comments, and a price outside the vocabulary.** B1 (L240) says a cell holds a value or one token, never both, and never a comment. Four cells break this:
  - WPN.HGN.0001's ext holds `reach_class=NONE (a firearm, not melee)`.
  - RIV.CJM.0001's ext holds `trick=NONE (sanctioned final, C.6)`.
  - TRP.MNT.0001's `price` is "Not cash". That is not a dollar figure, a band or a token (B2 L268). It should be NONE, with I14 in `price_ref`.
  - JDM-01's `name` cell adds the comment "(the roster's in-world name)".

  So D1's claim (L445) that every token stands alone is slightly overstated. The comments belong in `notes`.
- **M-2. Two conventions for tier by price, one contradictory sentence, and haul rigs.**
  - **The conventions.**
    - For gear that fills no slot, B3 (L285) and ED-189 treat F001 to F005 as the floors of the tier bands.
    - Gate 6 G (L378) treats a single-price row as a grade's ceiling, with the band below it.
    - So an armour piece at $90k is tier 1 under B3, although it is within 25% of F002's $100k.
  - **The sentence.** B5 (L335) says grade equals tier wherever both exist, then gives a tier-1 piece at G0 as its example.
  - **Haul rigs.** B3's list of C.6 gear leaves them out, but Gate 6 G prices them on the C.6 tiers alongside rifles and scopes (L402).
  - **The fix.** ED-189 stands, so the fix is wording:
    - say which convention sets the tier of gear that fills no slot;
    - limit B5's sentence to gear that fills a slot;
    - say whether haul rigs carry a tier.
- **M-3. The new wording about key points.**
  - B4's `key_kit` (L325) adds "no rating points for a key in this boss's fight".
  - Gate 6 says only "No points; required for one boss" (G L385) and "It has no rating points and is not a trick" (D.7 L291).
  - Shock nets are also Capture-slot gear, and that slot has points (D.7 L288).
  - Fix: quote Gate 6 without the added words, and say that any points a key's row has come from its own slot.
- **M-4. Gate 20's theft places are put in `store`.**
  - C (L352) puts "Bates, BlackStone, Sector 51 as places" in `store`.
  - But B2 (L264) defines `store` as the stores that sell the item, with NONE if it is never sold at a counter.
  - E3 (L526) makes Gate 20's weapons Web-only contraband.
  - If Gate 20 follows C, the database will show BlackStone and Sector 51 as stores holding stock. Gate 23's arms trade and the store checks at Gates 88 and 95 read that field.
  - Fix: record where each weapon is stolen in WPN's existing `obtained_how` key, or in `notes`.
- **M-5. A rival's machine has no column.**
  - C (L366) puts Gate 61's racer's car in `applies_to`.
  - That is a gear field for Item rows only (B3 L291).
  - I checked the Rivals sheet: it has 22 columns and no `applies_to`, and RIV's ext has no key for a car, rig, bot or host.
  - Fix: add a RIV ext key, or point Gate 61 to E1's rule for adding ext keys (L508).
- **M-6. Seats have no class figure.**
  - A5 (L133) says a model's figures default to "the class figure".
  - Gate 7 D2 gives no seat figure for any class (L344).
  - Yet the JDM-01 sample has 2 seats, with the note "seats: the class figure".
  - The owner gates set seats for every model (L135), so nothing is lost.
  - Fix: either say that seats wait for the owner gate as PENDING, or give a seat figure per class.
- **M-7. Era slips in the samples.**
  - FSH.ROD.0001 is store stock: its source is Store and its store is PENDING:G51. But its `era_2` is the fishing row's Found (XG-111, Gate 8 L402), which is the activity's door. Like the dance and skate samples, its `era_2` should be PENDING:G51, with Found in `use_door`.
  - CAR.TYR, RIG.RAM and RBT.MTR cite "Gate 8 B3" in `era_2`, where E4 (L543) asks for the XG row.
  - KIT.DRT leaves out E4's "D1 at" form.
- **M-8. Repair fields.**
  - B3 gives chrome servicing two homes: `repair` lists "Clinic (chrome servicing)" (L294), and `upkeep` holds "chrome meds and servicing" (L297).
  - Gate 6 G says chrome does not wear (L410). Yet CHR.EYE.0001 has `repair` set to Clinic, while its `max_condition` and `max_loss_per_repair` are NONE, which B3 defines as "does not wear" and "never repaired".
  - A session restores lapsing training in full (Gate 6 E L341). But KIT.DOJ.0001 carries NONE for the maximum lost per repair, where B3 allows 0 only for the Throne (L295).
  - Fix: keep servicing in `upkeep`, and allow 0 for sessions.
- **M-9. Homes and serial blocks.**
  - A2's Gates column leaves out Gate 47 for WPN and AMO, though C (L361) and the Codes sheet give Gate 47 blocks there.
  - Gate 19's beanbag and pepper rounds (roadmap L153) have no named home: they could go in WPN.LSL (Gate 19) or AMO (Gate 26). Name one home, as ED-213 did for keys.
  - The Codes sheet already lists "Gate 47's own block of 1,000 serials, after the base gate's". That contradicts A1, which has a gate claim its block when it starts writing, with a first block of 999 (L53).
- **M-10. Counts and wording.**
  - D1 says "The three rows" for the rows with no ladder. There are four: MAR, AVN, FSH and CNS. Section I (L623) says four.
  - D1's K4 says "three groups" but lists four.
  - D promises one sample "per catalogue code", but SPC has none.
  - H (L602) says each spec gate has one ID, while A7 gives Gates 66, 69, 70 and 75 two each.
  - A7 gives one ID to gates that name several activities (38, 42, 43) without saying how it decides.
  - The D table gives JDM-01's owner gate as "roster v3", but the sheet says 63.
  - A6's line that no file uses a dotted form is out of date (map Gate 10 L283), though this does no harm.
- **M-11. R-10's placeholder line is missing.** Gates 1 to 9 and Gate 11 each open by marking every number as a tuning placeholder. R-10 requires this: "marked so once at the top of each deliverable" (program L44). Gate 10 does not, though it carries numbers: the sample prices and points, the 50% to 150% trunk rule and the serial blocks.

### Optional
- **O-1. The web delivery wait.**
  - ED-132 gives web prices "a markup and a delivery wait", and roadmap Gate 92 prices "markup and delivery".
  - The `delivery` field holds only the method.
  - Either add a `web_wait` field owned by Gate 92, or state that the wait is one rule Gate 92 sets from `carry` and the base's size.
  - This is already open as XF-582 (O-4).
- **O-2. The sample vehicle.** Use a sample vehicle whose roster name carries no real code, or put JDM-01's code on Gate 3's register so the sheet marks it † (XF-582, O-2).
- **O-3. Serial capacity.**
  - If clothing and shoe sizes stay as separate rows (A1), check the 9,999-serial ceiling for big families such as CLO.TOP and SHO.GEN.
  - Say what happens when a family is full. A1 covers blocks, not a full family.
- **O-4. Gate 95's store check.** Gate 95's Counter-only check per store (XF-582, O-1) would also catch M-4's places in `store`.
- **O-5. Rig hardpoints.**
  - Gate 6 D.2 gives each rig hardpoint Firepower 50, and the weapons mounted on hardpoints are WPN rows (A2 L75).
  - Say plainly that in the Death Race the RIG.HPT row carries the slot's grade and points and the mounted WPN row carries none.
  - That way Gates 18, 21 and 66 do not each grade the same slot.

### Earlier passed gates still stand
Gates 1 to 8 still stand. Gate 10 edits none of them and reads each one faithfully:
- **Gate 1:** the store table, read through Gate 3's names, with XF-570.
- **Gate 2:** field 1.
- **Gate 3:** its names and its C2 rule on roster names.
- **Gate 4:** the F rows, E2's BS1 to BS5, I1, I14 and J8.
- **Gate 5:** the T5 doors, with XF-572 for the reading of "rare stock".
- **Gate 6:** B to E and G. "Grade equals C.6 tier" is kept for gear that fills a slot.
- **Gate 7:** D2, with XF-519 and XF-520 updated.
- **Gate 8:** the era states and B3.

Gate 9 has not passed, and nothing rests on it. Its two values wait as PENDING tokens.

### What I read
**Read in full:**
- the brief;
- PATHS_IN_THIS_REPO.md;
- the Gate 10 v3 deliverable, line by line;
- the workbook, all ten sheets, through openpyxl. I checked K1, the tokens, the IDs, the points and the prices myself.
- attempt 1's and attempt 2's findings;
- tools/check_gates.py, to match the report's shape.

**Read in part. Program files:**
- 00_program.md: sections 2, 3 and 7.
- 01_roadmap.md: C0, K1 to K4, the Gate 10 entry, every catalogue entry, and the entries for Gates 23, 27, 29, 31, 32 and 92.
- 04_decisions_log.md: ED-118 to ED-133, ED-159 to ED-161, ED-184 to ED-190, ED-198 and ED-212 to ED-214.
- 02_findings_ledger.md: XF-519, XF-520, XF-555 and XF-570 to XF-582.

**Read in part. Passed gates:**
- Gate 1: section B, including XG-080, XG-082 and XG-143, plus the store table and section E.
- Gate 2: field 1 of the template.
- Gate 3: C2, the XO rows and the E2 names.
- Gate 4: A, B, E2, the F rows, I1, I14 and J8.
- Gate 5: T5.
- Gate 6: B to E, D.1 to D.9 and G.
- Gate 7: D2.
- Gate 8: B3 and the register rows the samples cite.

**Read in part. Sources:**
- Roster v3, sheet "All Vehicles Master": all 205 rows, for IDs, classes, JDM-01 and the oddities.
- Appendix C v2.12: C.6, C.8 to C.10, C.14 and C.16.
- Map Gate 10's section 3, on prefixes.

**Searched or scanned, not read in full:**
- All 395 text files in the checkout, with my own stdin script, for the ID census. This covers the map program's top files, gates and idea ledger, the story's working files and the DOC-04 extracts, which I saw only through this scan.
- The conflict register, searched for Gate 10: no entry.
- The sandbox idea ledger, searched for ideas landing at Gate 10: none.

**Not read:**
- Gate 9, apart from its mentions in other files. Gate 10 does not rely on it.
- Gate 11.
- Versions 1 and 2 in working/.
- The story plan's Claude Doc, which I did not open, and its exports.
- The GDD PDF.

I used no memory and did not use the real /mnt/project-files/ folder. I edited nothing, wrote no file and committed nothing.

Verdict: PASS
R-n: none.
M-1: four cells break B1's one-token rule: two NONE tokens with comments (WPN reach_class, RIV trick), TRP's price "Not cash", and a comment in JDM-01's name.
M-2: two conventions for tier by price (floors against Gate 6 G's ceilings); B5's "grade equals tier wherever both exist"; haul rigs' tier undefined.
M-3: BOS key_kit's wording on key points differs from Gate 6's.
M-4: Gate 20's theft places mapped to `store`, against B2's definition and E3's Web rule.
M-5: Gate 61's racer's car mapped to `applies_to`, which Rival rows do not have.
M-6: the seat default is "the class figure", but Gate 7 D2 gives none.
M-7: era slips: FSH store stock given the activity's Found; CAR, RIG and RBT cite Gate 8 B3 instead of the XG row; DRT drops the "D1 at" form.
M-8: chrome servicing sits in both `repair` and `upkeep`; Session rows carry max loss NONE where 0 fits.
M-9: A2's Gates column leaves out 47; beanbag and pepper rounds have no named home; the Codes sheet's block entries contradict A1.
M-10: counts and wording: D1's "three rows" and "three groups", the missing SPC sample, H's one ID per spec gate, A7's unstated test, JDM-01's owner gate, A6's out-of-date line.
M-11: no R-10 placeholder line at the top.
