# Gate 10: IDs, data schema and the item database (version 3)

This is the deliverable of roadmap Gate 10 (`../01_roadmap.md` version 8). It needs Gates 3 and 6, which have both passed. It sets:
- the ID scheme for every catalogue, and for every activity and system spec;
- the item database's columns;
- the database file itself, `gate-10_item_database.xlsx` beside this file. The file is empty except for one sample row of each kind.

Every catalogue gate writes its rows in this format, and its K1 to K4 are read against it. Gate 95 fills the complete spreadsheet.

Every call made in Rachel's place is logged as ED-184 to ED-190 (ED-188 and ED-189 amended) and ED-212 to ED-214, and stands until she vetoes it (XD-03). No question to another thread is needed.

**Version 3 (9 December 2026)** answers attempt 2's four required findings (`../reviews/gate-10/findings_a2.md`) and its sixteen minors: the catalogue gate owns every price that has no Gate 4 row (E1; ED-212); boss keys are filed once, by what they are (A2, B4, C; ED-213); a slot-filling item's tier is its grade (B3, E2; ED-189 amended); Concrete Jam's competition shoes are Gate 80's KIT.CJM rows (A2, C; ED-214). **Version 2** answered attempt 1's five. Section I lists each fix and where it is. Versions 1 and 2 are archived in `../working/` (the workbook too).

**Sources read for this version (9 December 2026):**
- The roadmap's C0, its K1 to K4, and every catalogue and spec gate's entry (Gates 13 to 89, and 95).
- Gate 1:
  - B, including XG-042, XG-063, XG-067, XG-080, XG-082, XG-095 and XG-107;
  - the store table under B2, read for which store stocks which catalogue. Its store names are older than Gate 3's and are not used (E1);
  - E, where no idea lands at Gate 10.
- Gate 2's template, field 1: "ID: fixed at Gate 10".
- Gate 3: A1 to A4, and the E list, including E2's current store names (Tachline Supply, Sounding & Co., Prop & Rudder Aviation, Overlook Outfitters, Atelier Fibra, the Salvage Cathedral).
- Gate 4: B, E1, E2, F, I1, I8 and I14.
- Gate 5: T1, T5 (store rank and its doors), T8 and T10.
- Gate 6: A, B, C.1, D.1 to D.10, E and G.
- Gate 7 D2, with XF-519 and XF-520, which Gate 7 handed to Gate 10.
- Gate 8's era states for every XG row, and B3 (the hobby stores open on Day 1).
- ED-119 to ED-133 and ED-159 to ED-161, among them XD-10 (ED-132) and the delivery rule (ED-161).
- The program's R-6 (a retired ID is marked Not used and never reused).
- Roster v3, read for its own IDs, classes, columns and names.
- The ID prefixes used across the three programs, collected from:
  - this program's top files and gates;
  - the map program's top files, its gates and its idea ledger;
  - the story thread's working files and the DOC-04 revision 230 extracts.

- **For version 3:** attempt 2's findings; Gate 4 J8 and Gate 6 G (who prices what); Appendix C C.14's key list; the roadmap's entries for Gates 17, 18, 19, 26, 31, 32, 47, 55, 58, 80 and 83; ED-133; Gate 8 XG-104 and XG-108.

Gate 9 (multiplayer) is not passed. No rule here rests on it. Two values wait for it as PENDING: TRP's `hq_bound`, and any extra rules for CON.PPC.

---

## A. IDs

### A1. The shape (ED-184)

**`CCC.FFF.nnnn`** is the catalogue code, then the family code, then a four-digit serial. Each part is separated by a dot. For example, `WPN.HGN.0001` is the first handgun.
- **The catalogue code** is three capital letters (A2).
- **The family code** is two or three capitals or digits (A2 and A3). For SPC it is the writing gate's number in three digits (A7).
- **The serial** runs from 0001 to 9999 within its family. Each owning gate takes serials in order. Gaps are allowed, so that a gate may group a line.

The rules:
- **An ID is never reused or renumbered.** A withdrawn row keeps its ID, with the status Not used (the program's R-6). A renamed item keeps its ID; only `name` changes.
- **Re-filing.** A row filed in the wrong family or catalogue is not moved. It is marked Not used, a new row is written in the right place, and each row's `notes` names the other.
- **Shared families take serial blocks.** Where two gates write rows into one family, each owner gate **claims** its own block on the Codes sheet when it **starts writing** (gates draft in parallel, so the order of passing cannot set it): the first block is 0001 to 0999 (999 serials, as 0000 is never used), the next 1000 to 1999, and so on. A gate that fills its block claims the next free block. The Codes sheet records each claim and its gate. For example, Gate 67's bot heads take their own block in TRP.RLQ, and Gate 80's Concrete Jam shoes theirs in KIT.CJM.
- **Grades, sizes and Mk. stages of one thing are separate rows that share a `line`.** For example, a shoe sold at G1 to G5, or SB-006's Mk. 0 to Mk. III ladder. Each row has one grade (Gate 6 B), so each has its own ID.
- **`line` holds an ID:** the ID of the line's **first row written**. It is fixed when that row is written and never moves, even if a lower grade is added later. A row with no line holds its own ID.
- **One row is one thing a player can own, use, meet or learn:** an item, a service, a boss, a rival, a venue, a contract or a move.
- **Every activity and system spec has exactly one SPC ID** (Gate 2, field 1; A7).
- **IDs are data, never in-game text** (Gate 3 A1).

### A2. Catalogue codes

Twenty-six catalogue codes, each with its families. Family codes are unique within their catalogue; the Codes sheet also records each shared family's serial blocks (A1).

| Code | Catalogue | Gates | Families |
| --- | --- | --- | --- |
| WPN | Weapons | 13 to 22 | MEL melee (13); BOW bows, thrown and black-powder (14); HGN handguns (15); RFL SMGs, carbines and rifles (16); HVY shotguns, machine guns and sniper rifles (17); EXP launchers, explosives, flame and heavy (18); LSL less-lethal, tools and improvised (19); PRO experimental and prototype (20); FAC faction and science-fiction (21); LEG legendary (22) |
| ATT | Gun attachments | 24 | OPT optics; MUZ muzzle; BRL barrels; GRP grips; STK stocks; MAG magazines; UBR underbarrel; LGT lights and lasers (Gate 24 may add) |
| SKN | Skins, finishes and provenance | 25 | FIN finishes; MAT materials; ENG engraving; NTC tally drums and notches; RSK roaming skins (MI-046's Pylon Line) |
| AMO | Ammunition and handloading | 26 | One family per WPN family (HGN, RFL, HVY ...); SPL special loads; CMP handloading components |
| CHR | Chrome | 30 | One family per body-map slot; Gate 29 sets the slot codes (the sample uses EYE) |
| BOD | Body sculpting and transformations | 33 | SCL sculpt procedures (BS1 to BS5); CSP costumes that rewrite combat or traversal |
| CAR | Car parts | 63; 65 | Gate 6 D.1's slots: ENG engine; DRV drivetrain; SUS suspension; TYR tyres; BRK brakes; WGT weight; CHS chassis; AER aero; plus STK stickers (C.9) and Gate 65's cosmetics: PNL body panels; LIV livery; INT interior; SND sound |
| MAR | Boat and submarine parts | 63; 62 | Gate 63 sets the families (Sounding & Co., C.10, Gate 3 E2); the sample uses PRP propulsion |
| AVN | Aircraft parts | 63; 62 | Gate 63 sets the families (Prop & Rudder Aviation, C.10, Gate 3 E2); the sample uses AVI avionics |
| RIG | War-rig parts and weapons | 66 | Gate 6 D.2's slots: HPT weapon hardpoint; AMR ammo rack; ARF armour front; ARS armour sides; ARR armour rear; RAM the ram. Mounted weapons are Gate 18's and Gate 21's WPN rows, referenced in applies_to |
| RBT | Robot parts | 67 | Gate 6 D.5's slots: FRM frame; MTR motors; PLT armour plates; WEP weapon; CTL control chip |
| KIT | Competition kit (C.8) | 55; 69 to 73; 80 (Concrete Jam's shoes only, in its own KIT.CJM serial block; ED-214) | One family per C.8 game whose kit is not a vehicle part, a rig part, a bot part or hunting gear: CJM, BWL, DRT, DOJ, DNC, SKT, CSK (codes in the game table) |
| HNT | Hunting gear | 19; 47 to 50 | Gate 6 D.7's slots other than the rifle (a WPN row) and the scope (an ATT.OPT row): BAI bait and calls (47); CAP tranquillisers and nets (19, which owns live capture; 47 links); HAU haul rigs (47); BLD blinds (47); DOG hunting dogs (47, only if it adopts the reconsidered SB-012; otherwise the family stays empty). There is no key family: boss keys are filed by what they are (B4's BOS `key_kit`; ED-213) |
| FSH | Fishing tackle | 51 | ROD rods; REL reels; LIN line; LUR lures and bait (Gate 51 may add) |
| UNI | Crew uniforms | 79 | ARW armour-weave pieces; HLS holster rigs; CLR crew colours (Cut & Sew, C.10) |
| CLO | Clothing | 77 to 79 | TOP tops; BTM bottoms; OUT outerwear; HDW headwear; ACC accessories; FUL full looks. A house's own shoes are SHO rows with the house as maker (Gate 78 acceptance 5) |
| SHO | Shoes | 80; 81 | GEN general release; LTD limited; GRL grails; PWR power pairs (tricks, C.6); CST customs. Competition shoes are KIT rows (ED-120); Concrete Jam's are written by Gate 80 as KIT.CJM rows (ED-214) |
| COL | Collectibles | 82; 83 | WAT watches; JWL jewellery; CHN chains; CRD cards; SLD sealed product (packs, boxes, the Estate Box); FIG figures (SB-042's Grimlings); ART art; REC records; ODD oddities (83) |
| TRP | Trophies and taken prizes | 53; 67 (RLQ bot heads, in its own serial block) | MNT head mounts and taxidermy; TKN tokens (colours, belts, challenge trophies); RLQ reliquary pieces (bot heads, Gate 4 I14) |
| CNS | Consumables and drugs | 32; 31 (FIR) | JUC Bates Juice; DRG drugs; MED chrome meds (32); FIR firmware packs (Gate 31, whose entry has "firmware updates as an installed-software maintenance loop"; ED-133) |
| BOS | World bosses | 48 to 50 | HUN Tier I Hunter (48); CRW Tier II Crew (48); SYN Tier III Syndicate (49); OGD Tier IV Old God (50): C.14's tier names (Gate 6 D.7), never bracket or track codes |
| RIV | Rivals and champions | 58; 61; 66; 67; 69 to 73 | One family per game (game table) |
| VEN | Venues and courts | 51; 52; 58; 61; 62; 66; 67; 68; 69 to 73; 75 | One family per game (game table) |
| CON | Contracts | 43; 46 | HIT contract hits; HST heist jobs; DEL deliveries; TTO theft to order; ALB Alibi house contracts; PPC player-posted (Gate 46 under C.12; the multiplayer gate, still pending, may add rules) |
| SPC | Activity and system specs (Gate 2's field 1) | 24 to 89 (every spec gate) | The writing gate's number in three digits (024 to 089); one serial per activity or system that gate specifies (ED-188, amended) |
| MOV | Moves and tricks | 70; 72; 73 | BRK breaking; STR street styles (popping, locking, krumping, house); SKT skate tricks; FGT fighting-style moves (never rated, Gate 6 D.6) |

### A3. Game codes (the `game` field, and the family of KIT, RIV and VEN rows)

| Code | Game | Its kit is in |
| --- | --- | --- |
| RAC | Street racing (C.11; Gate 6 D.1) | CAR (parts) |
| DRC | The Death Race and Cradle Carnage (Gate 6 D.2) | RIG |
| CJM | Concrete Jam (D.3) | KIT |
| BWL | Starlight Bowling (D.4) | KIT |
| DRT | Darts (D.4) | KIT |
| BOT | The Bolt Club and the Smelter Pit (D.5) | RBT |
| DOJ | The dojos (D.6) | KIT |
| SAF | The monster safari and world bosses (D.7) | HNT, WPN, CHR |
| DNC | Dance: breaking and street styles (D.8; XD-07) | KIT |
| SKT | Skate (D.8) | KIT |
| CSK | Citizen Strike (D.9) | KIT |
| FSG | Fishing contests (D.10; Gate 51) | FSH |

**Codes still to set.** Gate 6 D.10's other games (the sky playground, the Circus and the mech league) and Gate 62's boat and air circuits have no code yet. Gates 52, 62, 68 and 75, which write those games, each set their game code under A6's collision check before writing a row, and add it here and on the Codes sheet; until then the MAR and AVN samples carry `game` NONE.

### A4. IDs owned elsewhere: linked, never copied

The database refers to these IDs as they stand:
- roster v3's vehicle IDs (JDM, EUR, DOM, MOT, AIR, SEA, SVC, IND; makers BRD);
- Gate 1's XG rows;
- SB and MI ideas;
- Gate 4's F rows and ladders (E1's plots, E2's BS1 to BS5);
- Gate 6's grades (G0 to G5) and brackets (T1 to T5);
- Gate 5's tracks (T1 to T17);
- the map's site codes, in `map_ref`;
- DOC-04 19.4's rows.

**Vehicles keep roster v3's IDs and columns** (XG-143: never renamed or re-bodied). The database's Vehicles sheet adds only the columns the roster lacks: seats, and the Gate 7 D2 trunk figures (A5 below). No `CAR.*` ID is ever given to a vehicle. `CAR` is for parts.

### A5. Vehicles: one trunk class per model, and seats (Gate 7's hand-off; XF-519, XF-520; ED-186)

- **Each model has exactly one trunk class:** the Gate 7 D2 row its roster `Class / Sub-Genre` names.
  - D2's "every van-bodied model in Service & Commercial" means the Service models whose roster class is not Armored, Bus / Coach or Box Truck. Roster v3 has no such model today, so the van row is empty until a van is added; a van added later takes it.
  - SVC-03 (Armored) is therefore in Service: Armored only. This closes XF-519's double row.
  - The eight oddities (models whose roster class matches no D2 row) take the nearest D2 class above them by size, and their owning gates may then set the per-model figure: Gate 62 for the air and sea circuits, and Gate 75 for the sky playground.
- **Per-model columns:** `trunk_cash`, `trunk_kg`, `gun_rack`, `adult_in_trunk` and `seats`.
  - The default is the class figure.
  - The owning gate (63 and 65 for road vehicles; 62 for boats and aircraft; 75 for the sky playground) may set a model's trunk from 50% to 150% of its class figure, by the model's size.
  - It sets seats for every model.
  - This is how XF-520's "one trunk number per class" is answered: the column exists per model. The 150% ceiling keeps every ship below its class's largest figure, so SEA-16, the one ship whose size calls for more, may take up to the Airliner / Cargo figure as a recorded exception that Gate 62 writes in its `note`. XF-520 stays open to Gates 62 and 63 for the values.
- **Names.** The Vehicles sheet carries `name_check` and `status`. A roster name is used as it stands until Rachel rules on it (Gate 3 C2). The names under XO-11 and XO-20 (AIR-03, 07, 08, 11, 12, 13, 15, 19; SEA-01; JDM-14) are marked † on the sheet. The sample's JDM-01 carries a real model code in its roster name; it is logged for the story thread as a roster note (XF-571), and the database does not change it.

### A6. No collision with other schemes (acceptance 2)

**Method.** I collected every `LETTERS-digits` ID prefix used in the three programs' files listed in the header: 131 prefixes in all. Among them are AIR, BRD, D, DOC, DOM, ED, ES, EUR, FG, IND, JDM, MA, MC, MD, MG, MI, MOT, MS, OQ, PG, SB, SEA, SVC, UL, XC, XD, XE, XF, XG, XO, XQ and XS.

**Result.** Two checks, both clean:
1. **Shape.** No file in the three programs uses a dotted `CCC.FFF.nnnn` form; a search for that pattern found none. Every existing scheme uses a hyphen (`MI-118`, `JDM-01`), a letter and number (`F001`, `T5`, `G3`, `X4`, `BS1`), or a section number (`C.14`, `19.4`). A dotted three-part ID cannot be read as any of them.
   The story's dotted sub-IDs keep their hyphen (a hyphen ID with `.n` after it), so they cannot be read as `CCC.FFF.nnnn` either.
2. **Letters.** None of the 26 catalogue codes, and none of the family and game codes in A2 and A3, is any of the 131 prefixes or any of this program's own letter-and-number codes (T, G, S, H, L, BS, SC, X, C, P, R, K, I, E, U, F). The build script runs this check on every build.

**Codes set later.** A family code that a later gate sets (Gate 29's chrome slots, Gate 63's MAR and AVN families, any family a gate adds) is checked by its owner gate against this list and the Codes sheet before it is used, and added to the Codes sheet. A clash is renamed before the gate passes.

New schemes in the story or map thread must keep to their hyphen form. Gate 93 (map sync) and Gate 94 (story sync) re-run this check.

### A7. Spec IDs (Gate 2, field 1; ED-188, amended)

**Every spec has exactly one ID, `SPC.ggg.nnnn`:** `ggg` is the number of the gate that writes it, in three digits, and `nnnn` counts the activities or systems that gate specifies, from 0001. A gate that writes one spec has `SPC.ggg.0001`. Gates 66, 69, 70 and 75 write two each. Where several gates write one activity in parts, each part has its own ID and `line` holds the first part's ID: Gates 55 to 58 share `SPC.055.0001`, 59 to 62 share `SPC.059.0001`, and 63 to 65 share `SPC.063.0001`. Venue, rival and contract rows link to the spec by `notes`; a spec's ID is never a VEN, RIV or CON ID.

| ID | Activity or system | Writing gate | line |
| --- | --- | --- | --- |
| SPC.024.0001 | Gunsmithing and attachments | 24 | SPC.024.0001 |
| SPC.025.0001 | Skins, wear and provenance | 25 | SPC.025.0001 |
| SPC.026.0001 | Ammunition and handloading | 26 | SPC.026.0001 |
| SPC.027.0001 | Combat model | 27 | SPC.027.0001 |
| SPC.029.0001 | The bionic body map | 29 | SPC.029.0001 |
| SPC.031.0001 | Installing, maintaining and taking chrome | 31 | SPC.031.0001 |
| SPC.032.0001 | Bates Juice, drugs and consumables | 32 | SPC.032.0001 |
| SPC.033.0001 | Changing who you are: Bates body sculpting and cosplay transformations | 33 | SPC.033.0001 |
| SPC.036.0001 | Robbery: stores, banks and armoured vehicles | 36 | SPC.036.0001 |
| SPC.037.0001 | Burglary, cat burglary and safecracking | 37 | SPC.037.0001 |
| SPC.038.0001 | Street crime: pickpocketing, mugging, chain snatching, car break-ins | 38 | SPC.038.0001 |
| SPC.039.0001 | Cons and forgery | 39 | SPC.039.0001 |
| SPC.040.0001 | Vehicle theft, chop shops and theft to order | 40 | SPC.040.0001 |
| SPC.041.0001 | Smuggling and trafficking | 41 | SPC.041.0001 |
| SPC.042.0001 | Rackets, the drug trade, extortion, gambling and the pimp empire | 42 | SPC.042.0001 |
| SPC.043.0001 | Kidnap for ransom, prison breaks and contract hits | 43 | SPC.043.0001 |
| SPC.044.0001 | Heists | 44 | SPC.044.0001 |
| SPC.045.0001 | Heat, police and escalation in Era 2 | 45 | SPC.045.0001 |
| SPC.046.0001 | The Alibi Hotels and crime integration | 46 | SPC.046.0001 |
| SPC.047.0001 | Hunting craft | 47 | SPC.047.0001 |
| SPC.048.0001 | Tier I and Tier II world bosses | 48 | SPC.048.0001 |
| SPC.049.0001 | Tier III world bosses, the Brood re-cut and the abyss | 49 | SPC.049.0001 |
| SPC.050.0001 | Tier IV: Kuthulu | 50 | SPC.050.0001 |
| SPC.051.0001 | Fishing | 51 | SPC.051.0001 |
| SPC.052.0001 | Live capture and the fighting pits | 52 | SPC.052.0001 |
| SPC.053.0001 | Trophies, taxidermy and the Hall of Exploits | 53 | SPC.053.0001 |
| SPC.055.0001 | Concrete Jam: controls and rules | 55 | SPC.055.0001 |
| SPC.056.0001 | Concrete Jam: heating up, on fire, the announcer and hot spots | 56 | SPC.055.0001 |
| SPC.057.0001 | Concrete Jam: secret codes, secret players, the crew builder and playbook | 57 | SPC.055.0001 |
| SPC.058.0001 | Concrete Jam: courts, the tour and the gang brackets | 58 | SPC.055.0001 |
| SPC.059.0001 | Street racing: the duel and Nerve | 59 | SPC.059.0001 |
| SPC.060.0001 | Street racing: the expressway, the pull-offs and the night | 60 | SPC.059.0001 |
| SPC.061.0001 | Street racing: the rival roster and the bosses | 61 | SPC.059.0001 |
| SPC.062.0001 | Street racing: formats, stakes, titles and the other circuits | 62 | SPC.059.0001 |
| SPC.063.0001 | The garage: installing parts and the parts catalogue | 63 | SPC.063.0001 |
| SPC.064.0001 | The garage: tuning, dyno and telemetry | 64 | SPC.063.0001 |
| SPC.065.0001 | The garage: body, livery, interior, sound and the tuner makers | 65 | SPC.063.0001 |
| SPC.066.0001 | The Cradle Death Race | 66 | SPC.066.0001 |
| SPC.066.0002 | Cradle Carnage | 66 | SPC.066.0002 |
| SPC.067.0001 | The Bolt Club and the Smelter Pit | 67 | SPC.067.0001 |
| SPC.068.0001 | Project TOMORROW: the mech | 68 | SPC.068.0001 |
| SPC.069.0001 | Starlight Bowling | 69 | SPC.069.0001 |
| SPC.069.0002 | The darts leagues | 69 | SPC.069.0002 |
| SPC.070.0001 | The dojo circuit | 70 | SPC.070.0001 |
| SPC.070.0002 | The duelling society (Gate 2's "The Seconds") | 70 | SPC.070.0002 |
| SPC.071.0001 | Citizen Strike | 71 | SPC.071.0001 |
| SPC.072.0001 | Dance-offs | 72 | SPC.072.0001 |
| SPC.073.0001 | Skateboarding | 73 | SPC.073.0001 |
| SPC.074.0001 | Broadcast presentation and sponsor challenges | 74 | SPC.074.0001 |
| SPC.075.0001 | The sky playground | 75 | SPC.075.0001 |
| SPC.075.0002 | The Traveling Circus | 75 | SPC.075.0002 |
| SPC.077.0001 | The wardrobe and the Read | 77 | SPC.077.0001 |
| SPC.081.0001 | Release day, resale and the cobbler | 81 | SPC.081.0001 |
| SPC.082.0001 | Watches, jewellery and chains | 82 | SPC.082.0001 |
| SPC.083.0001 | Cards and the shelf | 83 | SPC.083.0001 |
| SPC.084.0001 | Ink, hair, grooming and street painting | 84 | SPC.084.0001 |
| SPC.085.0001 | Your own label and the mirror trade | 85 | SPC.085.0001 |
| SPC.086.0001 | Fashion week, nightlife and street snaps | 86 | SPC.086.0001 |
| SPC.087.0001 | Showing off: walls, rooms and visitors | 87 | SPC.087.0001 |
| SPC.089.0001 | Empire systems deepened | 89 | SPC.089.0001 |

The list is generated from the roadmap and is on the Codes sheet. A gate the roadmap adds later takes the same form.

---

## B. The schema (acceptance 1)

### B1. Kinds, sheets and tokens (ED-185)

**Kinds and sheets.** Every row has a `kind`:
- **Item** and **Service** rows go on the Items sheet.
- **Boss**, **Rival**, **Venue**, **Contract** and **Move** rows each have their own sheet.
- **Vehicle-ref** rows go on the Vehicles sheet.

Every sheet has the core fields (B2). Item and Service rows also have the gear fields (B3). Every row has the extension fields of its catalogue (B4), held in the `ext` column as `key=value` pairs separated by semicolons.

**Two tokens, and nothing else, may stand in place of a value:**
- **`NONE`**: the field does not apply to this row, such as a weapon's rating points outside competition. Every field may be NONE unless B2 to B4 say it may not.
- **`PENDING:Gnn`**: gate nn owns the value and has not yet set it (a maker at Gate 23, a weapon's combat keys at Gate 27).

**K1 reads, by kind:** every core field (B2) whose "Applies to" includes the row's kind is present on its row (so the Bosses, Rivals, Venues, Contracts and Moves sheets have no `maker`, `store`, `sold_where`, `web_markup`, `delivery`, `resale` or `rarity` column, which apply to Item and Service rows only), except on Vehicle-ref rows; the gear fields (B3) are present on every Item and Service row; and the extension keys of the row's catalogue (B4) are present on every row. A field whose "Applies to" excludes the row's kind holds NONE. **Vehicle-ref rows** have their own fields, those of the Vehicles sheet: `id`, `kind`, `name`, `name_check`, `roster_class`, `trunk_class`, `trunk_cash`, `trunk_kg`, `gun_rack`, `adult_in_trunk`, `seats`, `price`, `price_ref`, `owner_gate`, `status` and `note`. A catalogue gate passes only when no row it owns has a PENDING token in a field it owns.

**A token stands alone.** A cell holds a value or one token, never both, and never a comment. A field that is partly set keeps the part that is set, and its owner's token goes on a key of its own: in a `key=value` field, an unset key is `key=PENDING:Gnn`, and keys the owner has not yet named are `more=PENDING:Gnn`. Anything said about the value goes in `notes`.

**Sample rows.** The samples in D are written before their owners. They hold PENDING tokens only for fields a later gate owns, and they show the format, not catalogue content. Each owner gate replaces its sample.

### B2. Core fields: every row

| Field | Meaning | Applies to | Rule |
| --- | --- | --- | --- |
| `id` | The ID (A1) | Every row | Never reused or renumbered; a withdrawn row keeps its ID with status Not used (program R-6) |
| `kind` | Item, Service, Boss, Rival, Venue, Contract, Move or Vehicle-ref | Every row |  |
| `catalogue` | The catalogue code (A2) | Every row |  |
| `family` | The family code (A2) | Every row |  |
| `line` | A product line: rows that are grades or Mk. stages of one thing share it (for example the Mk. 0 to Mk. III ladder, SB-006) | Every row | The ID of the line's first row written, fixed for good (A1); a row with no line holds its own ID |
| `name` | In-game name or a descriptive working name | Every row | K4: passes Gate 3 (A1, A2); never a real brand, model or trademark |
| `name_check` | Gate 3 status: cleared (its E list or XS row), working (descriptive, A2), story or map name (A3), or an XO row | Every row | Store and maker names are Gate 3's current names (its E list and adopted XO rows), never Gate 1's store table or the roadmap's older names (E1) |
| `maker` | The in-world maker or house | Item, Service | Gate 23 (arms houses), 30 (chrome makers), 65, 78 to 80, 82 own the makers; NONE for found or handmade items |
| `owner_gate` | The gate that writes and maintains the row | Every row |  |
| `xg_rows` | Gate 1 register rows the row serves | Every row | At least one |
| `idea_refs` | SB and MI ideas the row carries (C0 g) | Every row | NONE if none |
| `era_1` | Gate 8's Era 1 state for the row's XG row: World, Rumour, Sight, Nothing, Closed, Open (D-81 or a grounded find), or the story's | Every row | C0 (c) |
| `era_2` | When the row can be obtained in Era 2, by E4's rule: D1 with the store rank that sells it, Found, or a rule | Every row | For store stock, the store's door (E4) |
| `use_door` | When the row can be used in its activity, if later than era_2: the activity's Gate 8 door (for example XG-080's "with each game's first door") | Every row | NONE if it can be used as soon as it is obtained |
| `doc04_row` | The DOC-04 19.4 row, where the item is a GDD item that 19.4 lists | Every row | NONE if 19.4 has no row (C0 c) |
| `source` | How the player gets it: Store, Web, Drop, Craft, Steal, Win, Reward, Teach, Find, Contract, Hunt | Every row | Several allowed, separated by semicolons |
| `store` | The physical store or stores that sell it (C.10; the map's sites) | Item, Service | NONE if never sold at a counter |
| `sold_where` | Counter, Web, Both or None (XD-10; ED-132) | Item, Service | Web-only is for contraband the counters never sell |
| `web_markup` | Markup over the counter price on the shadow web store, in percent | Item, Service | NONE when sold_where is Counter or None; the markup is Gate 92's (ED-132) |
| `delivery` | Hand (counter), Base (web orders and other deliveries, to one of the player's bases), Desk (a delivery that is not a web order, for a player with no base: the Alibi front desk, ED-161) or NONE | Item, Service | A web order always goes to a base: the web store needs one (ED-132) |
| `price` | Price in dollars, or a band | Item, Service, Venue (buy-in), Contract (pay) | K3: inside its price_ref |
| `price_ref` | The Gate 4 F row, Gate 4 ladder (E1, E2) or Gate 6 G ladder it sits in, or, where none exists, the ladder the owner gate states (E1; ED-212) | Item, Service, Venue, Contract |  |
| `cash` | Any cash, Clean only, or Dirty (Gate 4 B and I8) | Item, Service, Venue, Contract | One value per row; where two stores sell one thing at different colours, each store is its own row on one line. Parts take Any cash except at the high-end tuners (F042, clean) |
| `resale` | Gate 4 I1's family rule: Fence ladder, Store-new 70%, Gavel, Resale floor, Sealed, Vehicles, Parts 40%, Harvested 30% to 60% (F094), Buy-back half (unspent charges, Gate 6 D.9), Never sold | Item | Several allowed, separated by semicolons; Never sold for no-cash prizes (I14), consumables and services |
| `rarity` | Common, Uncommon, Rare, Limited (fixed count), Unique (one in the world), Once-per-world (legends, Gate 22) | Every item row |  |
| `art_brief` | One or two lines for the artist (Gate 96 expands) | Every row | Never names a real product (Gate 3 A1) |
| `status` | Sample, Draft, Passed (with the owner gate's pass date), Not used | Every row | Not used keeps the ID for good (A1; program R-6); a re-filed row names its new ID in notes |
| `notes` | Anything else | Every row | NONE if none |

### B3. Gear fields: Item and Service rows

These are the fields Gate 6 needs for K3 (grade, points, spread, trick, wear and repair), plus combat use outside competition.

| Field | Meaning | Applies to | Rule |
| --- | --- | --- | --- |
| `game` | The C.8 game code whose kit card the item feeds (game table), or NONE | Item | Several codes if the item is admitted in several games (chrome, ED-124) |
| `slot` | The Gate 6 D slot it fills, or NONE | Item |  |
| `tier` | C.6 tier 1 to 5, or 0 (ED-189, amended): armour, chrome, weapons, weapon mods and parts, war-rig parts (Gate 4 J8 prices the rig build at C.6 tiers), power sneakers. **Where the item fills a competition slot, its tier is its grade** (G1 is tier 1 ... G5 tier 5; G0 is impossible there), whatever its price inside E2's band. **Where it fills no slot,** its tier is the C.6 band its price sits in (F001 to F005: from $25k, $100k, $400k, $1.5M, $5M); below $25k it is 0 | Item | NONE for items that are not C.6 stat gear |
| `grade` | G0 to G5 (Gate 6 B): the item's grade in the competition slot it fills | Item | G0 when it fills no competition slot. For C.6 stat gear that fills a slot, tier is set from grade, so the two are always equal (Gate 6 G: "Grade equals C.6 tier") |
| `rating_points` | Points per rating: slot points times the grade's share (20/40/60/80/100%), after any spread (Gate 6 G) | Item | NONE when grade is G0; K3: never more than the grade allows |
| `spread` | The spread moved between ratings the slot feeds (at most half of one rating's share), or NONE | Item |  |
| `trick` | NONE, or the trick's name, the one thing it does, and its worth in rating points (at most 2; C.6) | Item |  |
| `combat_stats` | Key=value pairs for use outside competition. Keys: Gate 27 for weapons, armour and ammo (combat model); Gate 29 for chrome; Gate 63 for vehicle parts' measured effect | Item | Owner gate sets keys and values; K3 against that gate's ranges once it passes |
| `applies_to` | IDs or families the item fits (attachments, skins, ammo, parts, mounted weapons, chrome that fills a competition slot) | Item | NONE if free-standing |
| `max_condition` | Starting maximum condition, normally 100 (Gate 6 E) | Item | NONE for items that do not wear |
| `wear_per_use` | Condition lost per use, with the unit (per race, game, hunt, battle, session, match) | Item | Inside Gate 6 D's figure for the slot, plus or minus 50% (K3); NONE if it does not wear |
| `repair` | Store, Bay (own base, 15%), Throne (sneakers), Pro shop, Clinic (chrome servicing), Session (lapsing training), Replace (consumable) or NONE | Item | Gate 6 E; ED-119 |
| `max_loss_per_repair` | Points of maximum condition lost per repair: 1 to 5, or 0 for the Shoe-Shine Throne's full restore (Gate 6 E: "no loss of maximum") | Item | NONE if never repaired |
| `consumable` | Yes or No | Item |  |
| `upkeep` | A running cost (chrome meds and servicing, hull cover, lapsing training) with its price ref | Item | NONE if none |
| `carry` | Weight class and where it is carried (worn, holstered, trunk, base) (SB-007; Gate 7) | Item |  |
| `provenance` | Yes if the item keeps a provenance chain (SB-004: makers, owners, kills); No otherwise | Item |  |

### B4. Extension fields: one set per catalogue

| Catalogue | Extension fields (in `ext`, as key=value) | What they carry |
| --- | --- | --- |
| WPN | `family_class`, `reach_class`, `period`, `action`, `calibre_class`, `mk_stage`, `obtained_how`, `certification`, `rumour_chain`, `curse`, `relocation` | family_class (Gate 15's pattern, never a real model), reach_class (SB-008's reach classes, Gate 13 acceptance 5), period, action, calibre class (AMO family), mk_stage (Gate 20), obtained_how and certification (Gate 21), rumour_chain and curse (Gate 22; Gate 11's engine), relocation (Gate 22) |
| ATT | `mount`, `trade_off`, `bench_level` | mount (rail, thread, slot), trade_off (what it costs), bench_level (SB-003's bench) |
| SKN | `material`, `finish_grade`, `wear_grade`, `notch_count`, `engraver`, `provenance_chain`, `migration_route`, `won_by` | material, finish_grade, wear_grade, notch_count, engraver (MI-075), provenance_chain, migration_route (MI-046's Pylon Line for roaming skins), won_by (MD-01). A skin carries no stats (Gate 25 acceptance 5) |
| AMO | `calibre_class`, `load_type`, `special_effect`, `box_size`, `components`, `weight` | calibre_class, load_type, special_effect, box_size, components (handloading), weight per box |
| CHR | `body_slot`, `rejection_risk`, `install_where`, `meds_per_day`, `harvestable`, `quirk` | body_slot (Gate 29), rejection_risk (clinic or back-alley, F091 and F092), install_where (Gate 31), meds_per_day, harvestable (SB-011; Gate 31), quirk |
| BOD | `rung`, `procedure`, `recovery_days`, `risks`, `reversible`, `moveset_change`, `earned_how` | rung (Gate 4 E2: BS1 to BS5), procedure, recovery_days, risks, reversible; for costumes (CSP): moveset_change and earned_how (MD-01); NONE on sculpt rows |
| CAR | `fits_class`, `effect`, `install_where`, `cosmetic` | fits_class (roster v3 car class), effect (Gate 63's measured effect on Speed), install_where (store, bay), cosmetic (Gate 65: Yes for panels, livery, interior, sound that give no points) |
| MAR | `fits`, `effect` | fits (roster SEA rows), effect on the boat or sub's own Speed scale (Gate 6 D.1) |
| AVN | `fits`, `effect` | fits (roster AIR rows), effect on the aircraft's own Speed scale (Gate 6 D.1) |
| RIG | `hardpoint_size`, `mounts`, `ammo_capacity` | hardpoint_size, mounts (the Gate 18 and Gate 21 WPN rows a hardpoint takes), ammo_capacity |
| RBT | `weight_class`, `bout_damage_model` | weight_class (Gate 67: the Bantam Circuit and the bands), bout_damage_model |
| KIT | `bracket_fit`, `lapse` | bracket_fit (the brackets it is sold for), lapse (lapsing training, ED-121) |
| HNT | `per_hunt` | per_hunt (consumables). A boss key is marked on the boss's row, not here (BOS `key_kit`) |
| FSH | `line_class`, `target_species`, `ground` | line_class, target_species, ground (MI-094, MI-095) |
| UNI | `armour_value`, `holster_slots`, `crew_colours` | armour_value (Gate 27), holster_slots, crew_colours |
| CLO | `house_or_label`, `season`, `read_value`, `tailoring` | house_or_label (SB-034, SB-035), season, read_value (Gate 77's Read), tailoring (F111) |
| SHO | `release`, `release_count`, `resale_band`, `shine` | release (Gate 81's calendar), release_count (limited), resale_band (F125 to F128, F067), shine (the Shoe-Shine Throne) |
| COL | `material`, `edition`, `set`, `pull_rate`, `appraisal`, `display_slot` | material, edition, set (cards), pull_rate (sealed: Gate 4 I1's 60%), appraisal (Frostline, I1a), display_slot (the shelf or case slot it takes in a base; Gate 87 sets the types) |
| TRP | `from`, `certified`, `taxidermy_fee`, `never_sold`, `hq_bound` | from (the BOS, RIV or event it came from), certified (T8, T10), taxidermy_fee (F046), never_sold (I14), hq_bound (Yes or No; the multiplayer gate's to rule, PENDING until it passes) |
| CNS | `effect`, `duration`, `side_effects`, `legality`, `dose` | effect, duration, side_effects, legality, dose |
| BOS | `tier`, `habitat`, `behaviour`, `phases`, `weak_point`, `key_kit`, `group_size`, `haul`, `trophy`, `crafted_gear`, `respawn`, `stat_block` | Gate 48's boss sheet: tier, habitat (map ref), behaviour, phases, weak_point, key_kit (the IDs of the gear C.14 requires for this boss, each filed once by what it is: silver buckshot an AMO.SPL row (Gate 26), elephant guns WPN.HVY (17), harpoon guns and the liquid-nitrogen cannon WPN.EXP (18), shock nets HNT.CAP (19); C.14: no rating points for a key in this boss's fight, Gate 6's "Keys (C.14) No points; required for one boss"), group_size, haul, trophy (TRP row), crafted_gear, respawn (real time, Gate 4 I2), stat_block (Gate 6 D.7: a champion of its bracket) |
| RIV | `game`, `bracket`, `base_ratings`, `kit_KR`, `ai_skill`, `playstyle`, `trick`, `home_venue`, `crew_or_gang`, `walkout_sheet` | game, bracket, base_ratings, kit_KR, ai_skill (on Gate 6 C.4's rating scale), playstyle (Gate 58's acceptance 5 and every rival game), trick, home_venue (VEN row), crew_or_gang, walkout_sheet (the readout, Gate 6 B) |
| VEN | `game`, `brackets_hosted`, `map_ref`, `owner`, `buy_in`, `sanctioned`, `broadcast`, `schedule` | game, brackets_hosted, map_ref (the map's site code), owner, buy_in (F016 to F020, F063), sanctioned (Yes or No), broadcast (Gate 74's template), schedule |
| CON | `giver`, `contract_kind`, `target`, `pay`, `pay_colour`, `heat`, `requirement`, `repeat_rule` | giver, contract_kind, target (an NPC; C.12, with the multiplayer gate pending), pay, pay_colour, heat, requirement (track and rank, Gate 5), repeat_rule (Gate 4 I2) |
| MOV | `discipline`, `learned_from`, `input`, `difficulty`, `chains_from`, `era` | discipline, learned_from (a teacher and post under ED-160's teacher rule, or found), input (MD-01's combo input), difficulty, chains_from (prerequisite MOV rows), era (D-81: any time) |

### B5. How the roadmap's named columns map onto the schema

The roadmap names twelve columns for the database: name, maker, family, tier, stats, price, source, era, store, rarity, wear and art brief. In the schema they are:
- `name`, `maker`, `family`, `price` and `price_ref`, `source`, `store` and `rarity` are fields of their own;
- **tier** is its own field, `tier` (ED-189, amended): for C.6 stat gear that fills a competition slot it is the grade; for C.6 stat gear that fills no slot it is the C.6 band its price sits in (F001 to F005), 0 below the first band; NONE for anything that is not C.6 stat gear. It applies to armour, chrome, weapons, weapon mods and parts, war-rig parts and the power sneakers. `grade` is the item's grade in the competition slot it fills, and G0 when it fills none. So grade equals tier wherever both exist, as Gate 6 G says, at every price E2's band allows: a G3 chrome eye priced $300k is tier 3, and a tier-1 armour-weave jacket that fills no slot is tier 1 and G0;
- **stats** is `rating_points`, `spread` and `trick` for competition, and `combat_stats` outside it;
- **era** is `era_1`, `era_2` and `doc04_row` (C0 c; Gate 8);
- **wear** is `max_condition`, `wear_per_use`, `repair` and `max_loss_per_repair`;
- **art brief** is `art_brief`.

XD-10 (ED-132) adds three fields, `sold_where`, `web_markup` and `delivery`, with ED-187's rules (E3).

---

## C. Every catalogue gate's fields are covered (acceptance 1)

Each catalogue gate's roadmap entry names what its rows must carry. This table puts each named thing in a field.

| Gate | Catalogue codes | What the roadmap names | Where it goes |
| --- | --- | --- | --- |
| 13 to 19 | WPN (MEL, BOW, HGN, RFL, HVY, EXP, LSL); HNT.CAP (19) | Families by tradition and pattern "never by real model name"; period (14, 15); reach (13); mounted and vehicle weapons (18); the cookie-table gun is not offered (17); props (19, SB-008); tranquillisers and nets (19); the boss keys among them (elephant guns 17, harpoon guns and the nitrogen cannon 18, shock nets 19) | `family`; ext `family_class`, `reach_class`, `period`, `action`; `tier` (ED-189); `applies_to` for mounted weapons; Troop 66's gun has no row in any catalogue (E4); K4 by `name_check`; Gate 19 owns HNT.CAP |
| 20 | WPN.PRO | The Mk. 0 to Mk. III ladder (SB-006); where each is stolen | `line` + ext `mk_stage`; `source` (Steal) and `store` (Bates, BlackStone, Sector 51 as places) |
| 21 | WPN.FAC | How each is obtained; what certifies or limits it | ext `obtained_how`, `certification`; `sold_where` Web for contraband (ED-132) |
| 22 | WPN.LEG | Once-per-world; rumour chains; curses; relocation | `rarity` Once-per-world; ext `rumour_chain` (Gate 11), `curse`, `relocation` |
| 24 | ATT | Slots, trade-offs, the bench, NPC smiths | `family` (slot), `applies_to`, ext `mount`, `trade_off`, `bench_level`; smiths in `maker` or `store` |
| 25 | SKN | Materials, finishes, wear grades, kill notches, engraving, provenance chains, roaming skins and their migration, won by play | ext `material`, `finish_grade`, `wear_grade`, `notch_count`, `engraver`, `provenance_chain`, `migration_route`, `won_by`; `provenance` Yes; no stats (`rating_points` NONE) |
| 26 | AMO | Types per family; special loads (silver buckshot, a boss key, among them); handloading; weight and carrying | `family` per WPN family; SPL; ext `load_type`, `special_effect`, `components`, `weight`; `carry` |
| 30 | CHR | Every part by slot and tier, makers | `family` (Gate 29's slot), `tier` (ED-189), `maker`, ext `body_slot`, `rejection_risk`, `meds_per_day`, `harvestable`, `quirk`; `game`, `slot` and `grade` where chrome fills a competition slot (ED-124), with tier set from grade |
| 31 | CNS.FIR | Firmware updates as an installed-software maintenance loop (XD-11) | CNS ext `effect`, `duration`; `sold_where` Both (ED-133: "sold by Bates and on the shadow web store"); `upkeep` on the chrome it serves |
| 33 | BOD | Sculpting rungs, procedure, recovery, risks, price; costumes that rewrite combat or traversal | ext `rung`, `procedure`, `recovery_days`, `risks`, `reversible`; CSP rows with `combat_stats` for the moveset change |
| 47 | HNT; WPN (hunting rifles); AMO (hunting loads) | Bait, blinds, rifles' loads, haul rigs; hunting dogs (declined SB-012 reconsidered with its fixes) | HNT families BAI, BLD, HAU, and DOG if Gate 47 adopts the dogs (priced at Gate 4 F096); `consumable` and ext `per_hunt`. Each thing has one home: hunting rifles are WPN.RFL or WPN.HVY rows and their loads AMO rows (Gate 47 writes them in its own serial block, A1); scopes are ATT.OPT rows for every weapon; tranquillisers and nets are Gate 19's HNT.CAP rows, which Gate 47 links |
| 48 to 50 | BOS (HUN, CRW, SYN, OGD); TRP | Boss sheet: habitat, behaviour, phases, weak point, gear needed, group size, haul, trophy, crafted gear, respawn | BOS ext (B4), each named field; the gear needed in `key_kit`, as the IDs of rows filed by what they are (Gates 17, 18, 19, 26 write them; ED-213). A key that is nothing else a catalogue holds is filed by the boss's gate in the nearest family of its kind (a lure in HNT.BAI, a tool in WPN.LSL), never in a family of keys; crafted gear is filed by kind (a crafted rifle is a WPN row) with `source` Craft and the boss in `notes` |
| 51 | FSH | The tackle catalogue; grounds | FSH families; ext `line_class`, `target_species`, `ground` |
| 55 | KIT.CJM | Hang Time's competition gear (sleeves, jerseys, crew training; "the shoes are Gate 80's") | KIT rows with Gate 6 D.3's slots other than the shoes; crew training as KIT rows with `repair` Session (ED-121) |
| 58 | VEN.CJM; RIV.CJM | Courts, the tour, the gang squads rated and played | VEN ext `brackets_hosted`, `map_ref`, `sanctioned`, `broadcast`; RIV ext `base_ratings`, `kit_KR`, `ai_skill`, `playstyle`, `home_venue` |
| 61 | RIV.RAC | SB-024's crews, racers and Strays as data; tiers; the Night Stalker | RIV rows (`bracket`, `trick`), with the racer's car as `applies_to` (a roster ID) |
| 63 | CAR; MAR; AVN | Every part category with tiers for every car class; store stock; boat, sub and aircraft parts; stickers (+1 hp, cap 15) | CAR families = Gate 6 D.1's slots and STK; `grade` (car parts carry no C.6 `tier`); ext `fits_class`, `effect`; `store` by Gate 3's current names (E1: Tachline Supply, Atelier Fibra, the Salvage Cathedral, Sounding & Co., Prop & Rudder Aviation); MAR, AVN, priced by Gate 63 on its own stated ladder (E1) |
| 65 | CAR (PNL, LIV, INT, SND) | Body, livery, interior, sound; tuner makers | ext `cosmetic` Yes (no points); `maker` |
| 66 | RIG; VEN.DRC; RIV.DRC | Rig building, weapons (Gate 21's, mounted), arenas, every faction rig | RIG families = Gate 6 D.2's slots; ext `mounts` (WPN IDs); VEN and RIV rows |
| 67 | RBT; VEN.BOT; RIV.BOT; TRP.RLQ | Every bot, Servo Saints' stock, weight classes, the heads | RBT families = D.5's slots; ext `weight_class`; bot heads as TRP.RLQ |
| 69 | KIT.BWL; KIT.DRT; VEN; RIV | Strike Lab's gear (coverstock balls, cores, shoes, barrels, flights) | KIT rows with D.4's slots |
| 70 | KIT.DOJ; MOV.FGT; VEN.DOJ; RIV.DOJ | Styles, masters, brackets; Shisa's gear and programmes | KIT (`repair` Session for programmes and tuition); MOV.FGT (never rated); RIV (masters) |
| 71 | KIT.CSK; VEN.CSK; RIV.CSK | Hosts, loadouts, maps, killstreaks; the outfitter's stock (Overlook Outfitters, Gate 3 E2: operator rigs, Overclocks, Defibs, drops) | KIT rows for D.9's slots; consumables as charges, bought at the cage desk per match and bought back at half (`resale` Buy-back half); `trick` for the oddballs |
| 72 | KIT.DNC; MOV.BRK; MOV.STR; VEN.DNC | Every move, master, venue and format (XD-07); shoes and outfits | MOV ext `learned_from` (ED-160's teacher rule), `input` (MD-01), `chains_from`; KIT rows with D.8's slots |
| 73 | KIT.SKT; MOV.SKT; VEN.SKT | Tricks learned from performers; decks, wheels, trucks, shoes, outfits | As 72, with D.8's skate slots |
| 78, 79 | CLO (a house's shoes are SHO rows); UNI | Houses' seasonal lines; street labels; Cut & Sew's crew gear with armour-weave and holsters | CLO ext `house_or_label`, `season`, `read_value`; UNI ext `armour_value`, `holster_slots` |
| 80 | SHO; KIT.CJM (shoes) | Shoe companies, grails, the power pairs (row 110); Hang Time's competition shoes (roadmap Gate 55: "the shoes are Gate 80's"; Gate 1's store table: "55 (shoes at 80)") | SHO families GEN, LTD, GRL, PWR (a PWR row's `trick`, C.6); ext `release`, `release_count`, `resale_band`, `shine`; Concrete Jam's shoes as KIT.CJM rows in Gate 80's own serial block, on Gate 6 D.3's shoe slot, Gate 80's companies as `maker` (ED-214) |
| 82 | COL (WAT, JWL, CHN) | Watches, jewellery, chains | COL ext `material`, `edition`, `appraisal` |
| 83 | COL (CRD, SLD, FIG, ART, REC, ODD) | Cards and the shelf (SB-042's figures, art, records and oddities); sealed buys | COL ext `set`, `pull_rate` (Gate 4 I1's 60% for sealed), `display_slot` (Gate 87 sets the slot types) |
| 24 to 89 | SPC | Each spec's ID (Gate 2, field 1) | A7 |
| 95 | All | The complete spreadsheet | This file, filled |

**Store stock (XG-082).** Every C.10 store appears, under Gate 3's current name, in the `store` field of its catalogue gate's rows. Gate 1's store table says which store stocks which catalogue; its names are older and are not used (E1). Gate 88's style integration and Gate 95 check that each store has stock.

---

## D. The database file and its sample rows (acceptance 3)

`gate-10_item_database.xlsx` has these sheets:
- **README**;
- **Codes**: A2's and A3's tables;
- **Schema**: B2 to B4, one line per field;
- **Items**, **Bosses**, **Rivals**, **Venues**, **Contracts**, **Moves** and **Vehicles**.

There is one sample row for each kind the roadmap lists: 31 catalogue rows, plus the vehicle reference on the Vehicles sheet, 32 rows in all:
- one per catalogue code;
- one per C.8 game whose kit is a KIT row (CJM, BWL, DRT, DOJ, DNC, SKT and CSK);
- one vehicle reference.

The racing, Death Race, bot and safari kits are the CAR, RIG, RBT and HNT and CHR samples.

| ID | Kind | Name | Owner gate | Grade | Rating points | Price (ref) | Sold where | Era 2 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| WPN.HGN.0001 | Item | Six-shot service revolver, 1890s pattern | 15 | G0 | NONE | $4k (F080 ($0 to $5M; Gate 15 sets the ladder)) | Counter | D1 at Stranger (Gate 5 T5; XG-092) |
| ATT.OPT.0001 | Item | Low-power fixed scope, pistol rail | 24 | G0 | NONE | $1.2k (F084 ($200 to $250k per part)) | Both | D1 at Stranger (Gate 5 T5; XG-097) |
| SKN.FIN.0001 | Item | Case-hardened colour finish | 25 | G0 | NONE | $12k (F086 ($1k to $500k)) | Counter | Found (skins) |
| AMO.HGN.0001 | Item | Revolver round, lead round-nose, box of 50 | 26 | G0 | NONE | $50 (F089 ($1 to $500 per round)) | Both | D1 at Stranger (Gate 5 T5; XG-092) |
| CHR.EYE.0001 | Item | Telephoto eye pair, tier 3 | 30 | G3 | Reach 30; Steadiness 60 | $400k (F091 (tier 3, per slot); Gate 6 G chrome ladder G3) | Counter | Found: the ripperdocs (Gate 8 B3: Chrome & Co. is Found) |
| BOD.SCL.0001 | Service | Touch-up: one feature | 33 | G0 | NONE | $1.5M (Gate 4 E2, BS1 ($1M to $2M)) | Counter | D1 at Bates's storefront, opens after the postgame (Gate 4 E2) |
| CAR.TYR.0001 | Item | Street-compound tyres, G2 | 63 | G2 | Launch 16; Grip 20; Braking 12 (headroom points, Gate 6 D.1) | $2k (Gate 6 G car parts G2 ($2k); F041) | Both | D1 at Stranger: the parts stores (Gate 8 B3) |
| MAR.PRP.0001 | Item | Stainless three-blade propeller | 63 | G0 | NONE | PENDING:G63 (Gate 63 states the boat-parts ladder, E1) | Both | D1 at Stranger: the parts stores (Gate 5 T5; XG-096) |
| AVN.AVI.0001 | Item | Glass-cockpit avionics pack | 63 | G0 | NONE | PENDING:G63 (Gate 63 states the aircraft-parts ladder, E1) | Counter | D1 at Stranger: the parts stores (Gate 5 T5; XG-096) |
| RIG.RAM.0001 | Item | Plough ram, G3 (tier 3) | 66 | G3 | Ram 60 | $400k (Gate 6 G Death Race rig G3; J8) | Counter | D1 at Stranger (Slag Bros Armoury, a C.10 hobby store; Gate 8 B3) |
| RBT.MTR.0001 | Item | Brushless drive motors, G3 | 67 | G3 | Drive 60; Push 60 | $100k (Gate 6 G bots G3; F008 ($500k for a full G3 bot)) | Both | D1 at Stranger (Servo Saints, a C.10 hobby store; Gate 8 B3) |
| KIT.CJM.0001 | Item | Compression shooting sleeve, G3 | 55 | G3 | Three 48 | $25k (Gate 6 G Concrete Jam kit G3) | Counter | D1 at Stranger (Gate 8 B3; XG-082) |
| KIT.BWL.0001 | Item | Bowling shoes, sliding sole, G2 | 69 | G2 | Slide 40 | $1k (Gate 6 G bowling G2) | Counter | D1 at Stranger (Gate 8 B3; XG-082) |
| KIT.DRT.0001 | Item | Tungsten barrels, G4 | 69 | G4 | Grouping 80 | $10k (Gate 6 G darts G4) | Counter | Friend of the House (Gate 5 T5: rare stock, including competition gear) |
| KIT.DOJ.0001 | Item | Conditioning programme, G3 (one in-game month) | 70 | G3 | Conditioning 60; Footwork 24 | $10k (Gate 6 G dojo programmes G3 (per in-game month)) | Counter | D1 at Stranger (Gate 8 B3; XG-082) |
| KIT.DNC.0001 | Item | Breaking shoes, G3 | 72 | G3 | Footwork 60; Power 30 | $2k (Gate 6 G dance and skate kit G3) | Counter | PENDING:G72 (the door of the store Gate 72 names) |
| KIT.SKT.0001 | Item | Maple deck, G2 | 73 | G2 | Pop 40; Flip 20 | $500 (Gate 6 G dance and skate kit G2) | Counter | PENDING:G73 (the door of the store Gate 73 names) |
| KIT.CSK.0001 | Item | Remote defib revive, G2 (two charges) | 71 | G2 | Revives 40 | $1.7M (2 × $850k) (F052 per charge; Gate 6 D.9 (G2 = 2 charges)) | Counter | Found: with Citizen Strike's first door (charges sold at the cage desk) |
| HNT.BAI.0001 | Item | Scent bait and call kit, G2 (one hunt) | 47 | G2 | Tracking 40 | $2k (Gate 6 G safari consumables (2% of the G2 rifle's $100k); F095) | Counter | D1: the Poacher's Butcher Shop opens (Gate 8 XG-042) |
| FSH.ROD.0001 | Item | Medium surf rod | 51 | PENDING:G51 | PENDING:G51 | PENDING:G51 (Gate 51 states the tackle ladder, E1) | Both | Found |
| UNI.ARW.0001 | Item | Armour-weave crew jacket lining, tier 1 | 79 | G0 | NONE | $25k (F112 ($25k to $400k, C.6 tiers 1 to 3); F001) | Counter | D1 at Stranger (Gate 5 T5; XG-099) |
| CLO.OUT.0001 | Item | Grandfather's wool overcoat | 79 | G0 | NONE | $300 (F119 ($300 per piece)) | Counter | D1 at Stranger (Gate 5 T5; XG-099) |
| SHO.GEN.0001 | Item | General-release court low | 80 | G0 | NONE | $180 (F125 ($120 to $400 a pair)) | Both | D1 at Stranger: the trade (Gate 5 T5; XG-098) |
| COL.WAT.0001 | Item | Steel diver's watch | 82 | G0 | NONE | $20k (F135 ($20k to $8M new)) | Counter | D1 at Stranger: the trade (Gate 5 T5; XG-098) |
| TRP.MNT.0001 | Item | The Krane's head | 53 (with Gate 8 B4) | G0 | NONE | Not cash (Gate 4 I14 (no-cash prize)) | None | D1: the first trophy, held until the first base (ED-159) |
| CNS.JUC.0001 | Item | Bates Juice, one dose | 32 | G0 | NONE | PENDING:G32 (Gate 32 states the Juice ladder, E1) | Counter | D1: over the counter at Bates (Gate 8 XG-067); the street supply Found |
| BOS.HUN.0001 | Boss | The Bengal tiger | 48 | — | — | NONE (NONE) | — | Found: a hunt (Gate 8 XG-044) |
| RIV.CJM.0001 | Rival | The Gold Cage house captain | 58 | — | — | NONE (NONE) | — | Found |
| VEN.CJM.0001 | Venue | The Gold Cage | 58 | — | — | $100k to $900k buy-in (finals) (F063 (Concrete Jam finals)) | — | Found |
| CON.ALB.0001 | Contract | Courier run, E rank | 46 | — | — | PENDING:G46 (Gate 46 (inside Gate 4 C's play-style rates)) | — | D1: E rank (ED-070) |
| MOV.BRK.0001 | Move | Six-step | 72 | — | — | NONE (NONE) | — | Open; competitions Found |
| JDM-01 | Vehicle-ref | Pocket-Rocket CR-Z88 (the roster's in-world name) | roster v3 | — | — | $6,800 (roster) (F021) | — | the roster's |

### D1. The samples against K1 to K4

**K1 (every field).** A script built the workbook from one data file and checked every row. It confirmed:
- every core field is present;
- every gear field is present on Item and Service rows;
- every extension key of the row's catalogue is present;
- the ID matches A1's shape, catalogue and family.

There were no errors. The 32 rows (31 catalogue rows and the vehicle reference) hold 109 PENDING tokens, each standing alone in its cell or key (B1), naming the gate that owns the value and nothing else; what was said about a value is in `notes`. That is what a sample written before its owners looks like (B1). Where a passed gate already sets a value (Gate 8's 19.4 rows 102, 108 and 131; Bates Juice's era under XG-067), the sample carries it, not a token.

**K2 (coverage).** One row stands for each kind the deliverable lists:
- weapons, attachments, skins, ammunition and chrome;
- car parts, and boat and aircraft parts;
- competition gear for every game of C.8, war-rig parts and robot parts;
- hunting and fishing tackle;
- crew uniforms, clothing, shoes and collectibles;
- bosses, rivals, courts and contracts.

Body services, trophies, consumables, moves and vehicles are added.

**K3 (ranges and choice).** Every graded sample sits on its Gate 6 G ladder price exactly, and its points are the slot's points times the grade's share (Gate 6 B):

| Sample | Slot points | Grade | Points |
| --- | --- | --- | --- |
| Sleeves | Three 80 | G3 | 48 |
| Bowling shoes | Slide 100 | G2 | 40 |
| Barrels | Grouping 100 | G4 | 80 |
| Programme | Conditioning 100, Footwork 40 | G3 | 60 and 24 |
| Breaking shoes | Footwork 100, Power 50 | G3 | 60 and 30 |
| Deck | Pop 100, Flip 50 | G2 | 40 and 20 |
| Defib | Revives 100 | G2 (2 charges at F052) | 40 |
| Tyres | Launch 40, Grip 50, Braking 30 | G2 | 16, 20 and 12 |
| Ram | Ram 100 | G3 | 60 |
| Motors | Drive 100, Push 100 | G3 | 60 and 60 |
| Bait | Tracking 100 | G2 | 40 |
| Chrome eyes | The scope's Reach 50 and Steadiness 100 (ED-124) | G3 | 30 and 60 |

The other figures also sit inside Gate 6:
- **Wear** figures are Gate 6 D's own.
- **Maximum condition lost per repair** is between 1 and 5.
- **The rival** is inside T5's base cap of 10 and its KR band of 80 to 100.

Ungraded items are G0 with no points. The C.6 stat gear among them carries its `tier` by price (ED-189, amended): the revolver and the scope are tier 0 and the armour-weave piece tier 1. The slot-filling C.6 gear carries its grade as its tier: the chrome eyes (G3) and the plough ram (G3, war-rig gear) are tier 3. Their prices sit inside their F rows: F080, F084, F086, F089, F112, F119, F125, F135, and E2's BS1. The three rows whose catalogue has no Gate 4 row or Gate 6 ladder (boat and aircraft parts, tackle, Bates Juice) carry their owner gate's token, which sets the price on a ladder it states (E1). A sample is one row of its line, so there is nothing to be strictly better than. "Meaningful choice at each price band" is the owner gate's test, over its full catalogue.

**K4 (names).** The names fall into three groups:
- **Descriptive working names** under Gate 3 A2, named by kind. No real model name or trademark is used; "six-step" is the dance's own word.
- **Names cleared in Gate 3's E list:** the Gold Cage, THRIFT KING, and the C.10 stores in `store` and `maker`, each under Gate 3's current name (Tachline Supply, Sounding & Co., Prop & Rudder Aviation).
- **The vehicle reference:** JDM-01's roster name, used as it stands (A5; XF-571).
- **Story names kept under A3 and A4:** Bates, Bates Juice and the Krane's head.

Makers not yet named are PENDING for Gates 23, 63, 66, 67, 72, 73, 80 and 82.

---

## E. Rules for the catalogue gates

### E1. Who fills what

- **The owner gate writes its rows, and only its rows.** A row another gate needs to touch (a mount, a key, a trophy) is linked by ID in `applies_to`, `key_kit`, `trophy`, `home_venue` or `mounts`, never copied.
- **Field owners for the shared columns:**
  - `combat_stats` keys and ranges: Gate 27 for weapons, armour and ammunition; Gate 29 for chrome; Gate 63 for vehicle parts;
  - makers: Gates 23, 30, 65, 78 to 80 and 82;
  - `read_value`: Gate 77;
  - release dates: Gate 81;
  - **every price without a Gate 4 row is its catalogue gate's** (ED-212). The owner gate states its ladder (in its gate file and in `price_ref`), anchored where it can be to the nearest Gate 4 row or Gate 6 G ladder; graded gear follows Gate 6 G's rules (E2: the 25% band, the edge, the ceiling and the trick premium). This is how passed Gate 6 G set its kit prices and Gate 11 set its own (ED-198), and how Gate 4 J8 hands costs on: "Each gate sets the figure inside the limit given here, and Gate 92 checks it". **Gate 92 checks and retunes** those prices in its rebuilt spreadsheet; it never has to invent one;
  - web markups: Gate 92 (ED-132, ED-187);
  - `map_ref`: the map thread, through Gate 93.

  Until a field's owner passes, its value is `PENDING:Gnn`.
- **Store and maker names are Gate 3's current names:** its E list and the XO rows it has adopted. Gate 1's store table and the roadmap's entries for Gates 63 and 71 carry older names (Redline Supply, Atelier Veloce, Pull-A-Part Cathedral, Overwatch, Fathom & Co., Wingman Aviation); they are on the ledger (XF-570) for those files' next revisions, and a catalogue gate never copies them.
- **Where a thing is filed.** Crafted gear is filed by what it is (a crafted blade is a WPN.MEL row) with `source` Craft. A house's shoes are SHO rows with the house as `maker`. Anything that could sit in two families sits in the one A2 names first for it, and the other gate links it. **A boss key is filed by what it is** (a load, a gun, a net) and linked from the boss's `key_kit`; there is no key family (ED-213).
- **Adding extension keys.** An owner gate may add keys to its own catalogue's `ext`, never remove one. It records each new key on the Schema sheet, and every row of that catalogue then carries it.
- **Changing a passed row** is done through the owner gate's next revision, with a findings-ledger row, as for any passed gate.

### E2. Grades, lines and the price band (Gate 6 G)

**Each graded item is one row per grade, sharing a `line`.** For C.6 stat gear, the row's `tier` is its grade (B3), so tier and grade agree at every price this band allows. For any slot and grade:
- `price` sits within 25% of the family's ladder price, clipped at the Gate 4 row the ladder is anchored to. Where two grades' bands touch, the edge belongs to the higher grade, so no two grades share a price. Where the Gate 4 row is a single price, that price is the grade's ceiling;
- `rating_points` never exceeds the slot's points times the grade's share;
- `spread` moves at most half of one rating's share;
- a dearer row of the same slot and grade differs only in durability, provenance, looks or a trick (Gate 6 G);
- a row with a trick is priced above every trick-free row of its grade and slot, inside the band;
- rows of one grade, slot and price differ only in spread.

Gate 95 runs these checks over the whole file, and Gate 28's arms balance sheet runs them over the arms.

### E3. The shadow web store's fields (XD-10; ED-132; ED-187)

- **`sold_where`.**
  - **Web**: contraband the counters never sell (Gate 20 and 21 weapons, chips, stolen-to-order goods). Firmware packs are **Both**: ED-133 has them "sold by Bates and on the shadow web store".
  - **Counter**: store exclusives, release-day drops, fitted and tailored goods, and anything needing a test drive or fitting.
  - **Both**: ordinary stock, at the owner gate's choice.
  - **None**: anything that is never sold.
- **`web_markup`** is a percentage over the counter price, set by Gate 92. ED-132 gives the web a markup and a wait, so the web is never cheaper than the counter for the same row.
- **`delivery`.** A web order always goes to one of the player's bases (ED-132: the web store needs a base). The Alibi desk (ED-161) is only for deliveries that are not web orders.

What follows from ED-132:
- Nothing bought on the web raises store rep or maker loyalty (T5, T17).
- Web cash is physical cash from a stash (XC-01).
- Deliveries can be intercepted, which is Gate 45's (police) and the multiplayer gate's to rule.

### E4. Era and canon on every row

**The rule (ED-190).** A row can serve several XG rows, so three fields carry its era:
- **`era_2` is the source's door:** when the player can first obtain the row. For store stock this is the store's door by Gate 5 T5's store rank (D1 at Stranger, D1 at Friend of the House, and so on). The hobby stores open on Day 1 (Gate 8 B3); Gate 5 T5's "rare stock" is read as the store's G4 and G5 rows, behind Friend of the House (XF-572). For a find, a hunt or a win it is that activity's door.
- **`use_door` is the activity's door,** when it is later than `era_2`: for example XG-080's "with each game's first door", or street racing's door under XG-095. NONE when the row can be used as soon as it is obtained.
- **`xg_rows` lists every XG row the row serves,** and `era_2` and `use_door` each cite the one they are read from.

Also:
- `era_1` copies Gate 8's Era 1 state. An item above the Era 1 line (DOC-04 19.1) is never World in Era 1 (C0 c).
- `doc04_row` names the 19.4 row wherever 19.4 lists the item, as Gate 8 gives it.
- Troop 66's arsenal has no row in any catalogue (XG-036; Gate 17's rule).
- No row describes harm to a minor (R-8).

---

## F. Decisions, questions and ideas

| ED | Call | Why |
| --- | --- | --- |
| ED-184 | IDs are `CCC.FFF.nnnn`, with the catalogue codes and their families (A1 to A3: 25 in version 1, 26 with SPC in version 2); never reused or renumbered; one row per grade, sharing a line | A dotted shape that no other scheme in the three programs uses (A6) |
| ED-185 | Two tokens only, NONE and PENDING:Gnn. K1 means every field is present, and a catalogue gate passes with no PENDING token in a field it owns. Samples may carry PENDING for later owners | Lets the schema be fixed before its owners exist, without blank cells |
| ED-186 | Vehicles keep roster v3's IDs and columns. Each model has exactly one Gate 7 D2 trunk class by its roster class (closes XF-519's double row). Trunk and seats are per-model columns: the class figure by default, 50% to 150% by size, set by Gates 62, 63, 65 and 75 (XF-520 to them) | Gate 7's hand-off; XG-143 |
| ED-187 | `sold_where`, `web_markup` (Gate 92) and `delivery` per row. Contraband is Web, store exclusives are Counter. The web is never cheaper than the counter for the same row, and its orders go to a base | XD-10 as ED-132 rules it |
| ED-188 (amended in version 2) | Every spec has exactly one ID, `SPC.ggg.nnnn`: the writing gate's number, then one serial per activity or system it specifies; a spec written in parts across gates shares the first part's ID as its `line` (A7) | Gate 2 field 1: "ID: fixed at Gate 10". Version 1 tied the spec to a venue or contract family, which left most spec gates without an ID (attempt 1, R-2) |
| ED-189 (amended in version 3) | `tier` is its own field. For C.6 stat gear that fills a competition slot, tier is the grade; for C.6 stat gear that fills no slot, the C.6 band by price (F001 to F005), 0 below it; NONE outside C.6 stat gear (war-rig parts are C.6 gear) | Gate 6 G's "grade equals C.6 tier" now holds at every price E2's band allows; version 2's tier-by-price broke it inside the band (attempt 2, R-3) |
| ED-212 | Every price with no Gate 4 row is set by its catalogue gate on a ladder it states, under Gate 6 G's rules for graded gear; Gate 92 checks and retunes; web markups stay Gate 92's | Gate 4 J8, Gate 6 G and ED-198 already work this way; Gate 92 rebuilds a spreadsheet, it does not invent prices (attempt 2, R-1) |
| ED-213 | No key family: each boss key is filed once, by what it is (AMO.SPL, WPN.HVY, WPN.EXP, HNT.CAP), and the boss's `key_kit` lists the IDs and carries Gate 6's no-points rule | One home for each thing (attempt 2, R-2) |
| ED-214 | Concrete Jam's competition shoes are KIT.CJM rows written by Gate 80 in its own serial block, with its companies as makers; Gate 55 writes the rest of Hang Time's gear | The roadmap's Gate 55 ("the shoes are Gate 80's") and Gate 1's store table ("55 (shoes at 80)"), kept; version 2 left them with no writer (attempt 2, R-4) |
| ED-190 | `era_2` is the source's door (for stores, the store's T5 rank door); the new `use_door` is the activity's door; `xg_rows` lists every row served. Gate 5 T5's "rare stock" is read as G4 and G5 | One row can serve a store row and an activity row with different doors (attempt 1, R-5) |

- **Questions:** none.
- **Ideas (C0 g):** Gate 1 E lands no idea at Gate 10, and none names it. The samples carry the ideas of the rows they stand for (`idea_refs`).
- **Rachel's veto list:** none of these calls narrows her words.

---

## G. Links

| Gate | Takes from this gate |
| --- | --- |
| 2 | Field 1's ID (ED-188; A7) |
| 19 | HNT.CAP (tranquillisers and nets, the shock nets C.14 names as a key among them) |
| 17, 18, 26 | The boss keys they write (elephant guns, harpoon guns and the nitrogen cannon, silver buckshot), linked from BOS `key_kit` (ED-213) |
| 31 | CNS.FIR, firmware (Both) |
| 52, 62, 68, 75 | Their game codes, set under A6 before their first row (A3) |
| 80 | KIT.CJM's competition shoes, in its own serial block (ED-214) |
| 87 | COL `display_slot` types |
| 11 | WPN.LEG `rumour_chain` and every rumour-grade row are read by the engine |
| 13 to 26, 30, 33, 47 to 51, 55, 58, 61, 63, 65 to 67, 69 to 73, 78 to 80, 82, 83 | Their rows, in this format, with K1 to K4 read against B and E |
| 23 | Makers (`maker`) for arms |
| 27 | `combat_stats` keys and ranges for weapons, armour and ammo |
| 28, 34, 54, 76, 88 | Each integration gate runs E2's checks over its phase |
| 29 | CHR family codes (body-map slots), checked against A6 before use |
| 62, 63, 65, 75 | Vehicles' seats and trunk per model (A5; XF-520) |
| 77, 81 | `read_value`; release dates |
| 92 | `web_markup`; checks and retunes every price, those its catalogue gates set without a Gate 4 row included (ED-212) |
| 24 to 89 | Their SPC IDs (A7) |
| 93, 94 | Re-run A6's collision check against the map's and the story's schemes |
| 95 | Fills the file |

---

## H. Record (author's self-check against the acceptance)

1. **Every catalogue gate's fields are covered.** C maps each gate's named fields to columns, and B5 maps the roadmap's twelve columns, tier included (ED-189). XD-10's three fields are in (E3). Gate 7's seats and trunk columns are in (A5). Every spec gate has one ID (A7).
2. **IDs do not collide.** A6: a shape no other scheme uses, and no catalogue, family or game code equal to any of the 131 prefixes or the program's own codes; codes set later are checked the same way. Each thing has one home, and shared families take serial blocks (A1).
3. **The sample rows pass K1 to K4** (D1). Every field is filled or carries a named token, the graded samples sit exactly on Gate 6's ladders and points, the eras follow E4, and every name is descriptive, cleared under Gate 3's current names, or story-owned.
4. **C0.**
   - (b) No canon is changed: vehicles and story names stand as they are.
   - (c) Era fields follow Gate 8 by E4's rule.
   - (d) Every price sits in its F row or Gate 6 ladder, or is PENDING to its catalogue gate, which states its own ladder (ED-212).
   - (e) K4.
   - (f) R-8: E4.
   - (g) No idea lands here.
   - (h) No proposal.
   - (i) Every cited gate has passed; no rule rests on Gate 9.
   - (k) Troop 66: no row in any catalogue for its arsenal.
   - (a), (j) and (l) do not apply to a schema gate.

---

## I. What version 3 changed (attempt 2's findings)

| Finding | Fix | Where |
| --- | --- | --- |
| R-1 Who prices a row with no Gate 4 row | The catalogue gate, on a ladder it states, under Gate 6 G's rules; Gate 92 checks and retunes; web markups stay Gate 92's (ED-212); the four samples carry their owner's token | E1, B2 `price_ref`, G, D, samples |
| R-2 Boss keys had two homes | HNT.KEY removed; each key filed by what it is; BOS `key_kit` lists the IDs and carries Gate 6's no-points rule (ED-213); HNT's `boss_key_for` removed | A2, B4, C, E1, G, Codes and Schema sheets |
| R-3 Tier and grade inside the band | Tier is the grade for slot-filling C.6 gear, by price only where no slot is filled (ED-189 amended) | B3, B5, E2, F, samples |
| R-4 Concrete Jam's shoes | Gate 80 writes them as KIT.CJM rows in its own block; Gate 55 the rest (ED-214); agrees with the roadmap and Gate 1's store table, so no conflict entry is needed | A2, C, G |
| M-1 | K1 by kind: fields that apply only to Item and Service rows are not on the other sheets | B1 |
| M-2 | Tokens stand alone; partly set fields and `more=` keys; comments moved to `notes` (18 cells) | B1, workbook |
| M-3 | Skate and dance era_1 cite XG-108 and XG-104 in one form; their era_2 waits for the store Gates 72 and 73 name | Samples |
| M-4 | Store stock names its rank (Stranger) and its XG row | Samples |
| M-5 | The ram: idea_refs NONE; tier 3 (war-rig parts are C.6 gear) | B3, samples |
| M-6 | CAR carries `grade` only; "Atelier Fibra" | C, header |
| M-7 | Gates 52, 62, 68 and 75 bound to set their game codes; VEN's gates completed | A2, A3, G |
| M-8 | RIV `ai_skill` and `playstyle` | B4, C, workbook |
| M-9 | COL families FIG, ART, REC, ODD; `display_slot` for Gate 87 | A2, B4, C, G |
| M-10 | Firmware: Gate 31 owns CNS.FIR; sold Both | A2, C, E3 |
| M-11 | Serial blocks claimed when a gate starts writing; the first block holds 999; a full block claims the next | A1 |
| M-12 | `line` is fixed at the first row written | A1, B2 |
| M-13 | HNT.DOG for Gate 47 if it adopts the dogs | A2, C |
| M-14 | Mounted weapons from Gates 18 and 21 | A2, B4 |
| M-15 | BOD `moveset_change`, `earned_how` | B4, workbook |
| M-16 | 0 allowed for the Throne; the watch does not wear, its servicing is upkeep | B3, samples |
| Optional | O-3 counts corrected (32 rows, 109 tokens); O-1, O-2, O-4, O-5 to Gate 95's checks with XF-582 | D, D1 |

## I2. What version 2 changed (attempt 1's findings)

| Finding | Fix | Where |
| --- | --- | --- |
| R-1 Store names Gate 3 changed | Gate 3's current names in the samples, Codes, A2 and C; a rule that store and maker take Gate 3's current names; the stale names in Gate 1's store table and the roadmap ledgered (XF-570) | A2, C, D1, E1, samples |
| R-2 Most spec gates had no ID | `SPC.ggg.nnnn`, one per activity or system, with the full table; ED-188 amended | A7, F |
| R-3 Codes and homes | BOS families HUN, CRW, SYN, OGD; one home each for scopes, nets and tranquillisers, hunting rifles and loads; HNT.CAP owned by Gate 19, HNT.SCP removed; serial blocks; re-filing; codes set later are checked | A1, A2, A6, C |
| R-4 Tier had no home | `tier` field (ED-189); grade equals tier only in a slot | B3, B5, D1, F |
| R-5 Eras for rows serving several XG rows | `era_2` is the source's door, `use_door` the activity's; store kit at its T5 door; Bates Juice's era from XG-067 (ED-190) | B2, E4, samples |
| M-1 | K1 by kind; Vehicle-ref fields listed | B1 |
| M-2 | 19.4 rows 102, 108 and 131 filled; price tokens owned by Gate 92; tokens carry no comments | Samples |
| M-3 | One vocabulary for source, resale, cash; "G2 class" removed; SB-012 marked as declined | B2, samples |
| M-4 | CSK charges bought at the cage desk, bought back at half | C, samples |
| M-5 | The ram's wear is Gate 6 D.2's 2% per event | Samples |
| M-6 | Parts take any cash except at the clean high-end tuners | B2 `cash` |
| M-7 | Gate 6 G's edge, ceiling, trick-price and spread rules | E2 |
| M-8 | XF-520 read correctly (SEA-16's exception); the van set is empty; oddities take the nearest class above | A5 |
| M-9 | "Not used" per R-6 | A1, B2 |
| M-10 | `reach_class`; crafted gear by kind; house shoes in SHO; adding ext keys | B4, C, E1 |
| M-11 | Vehicles sheet has `name_check` and `status`; † for XO-11 and XO-20; JDM-01 roster note (XF-571) | A5 |
| M-12 | "No row in any catalogue" for Troop 66 | E4 |
| M-13 | Nothing rests on Gate 9; CON.PPC and TRP `hq_bound` wait for it | Header, A2, B4 |
| M-14 | `line` holds the first row's ID | A1, B2 |
| M-15 | The story's dotted sub-IDs keep their hyphen | A6 |

The optional findings are left for later: O-1 (a Counter-only check per store) and O-3 (family codes reused across catalogues) go to Gate 95's checks; O-2 (size as an attribute) stays as rows per size; O-4 is done in part, as the Codes sheet now lists the spec IDs and serial blocks.

## J. Review record

Passed at attempt 3 (reviews/gate-10/findings_a3.md, fresh critic, 9 Dec 03:21Z to 03:55Z): 0 required, 11 minor (XF-584 to XF-594) and 5 optional (XF-595) to the ledger, for this gate's next touch and the gates named there.
