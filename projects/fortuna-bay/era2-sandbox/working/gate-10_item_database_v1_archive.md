# Gate 10: IDs, data schema and the item database (version 1)

This is the deliverable of roadmap Gate 10 (`../01_roadmap.md` version 8). It needs Gates 3 and 6, which have both passed. It sets:
- the ID scheme for every catalogue;
- the item database's columns;
- the database file itself, `gate-10_item_database.xlsx` beside this file. The file is empty except for one sample row of each kind.

Every catalogue gate writes its rows in this format, and its K1 to K4 are read against it. Gate 95 fills the complete spreadsheet.

Every call made in Rachel's place is logged as ED-184 to ED-188 and stands until she vetoes it (XD-03). No question to another thread is needed.

**Sources read for this version (9 December 2026):**
- The roadmap's C0, its K1 to K4, and every catalogue gate's entry (Gates 13 to 26, 30, 33, 47 to 51, 55, 58, 61, 63, 65 to 67, 69 to 73, 78 to 80, 82, 83, 95).
- Gate 1:
  - B, including XG-080 and XG-082, and the store table under B2, which places every C.10 store's stock;
  - E, where no idea lands at Gate 10.
- Gate 2's template, field 1: "ID: fixed at Gate 10".
- Gate 3: A1 to A4, and the E list.
- Gate 4: B, E1, E2, F, I1, I8 and I14.
- Gate 5: T1, T8 and T10.
- Gate 6: A, B, C.1, D.1 to D.10, E and G.
- Gate 7 D2, with XF-519 and XF-520, which Gate 7 handed to Gate 10.
- Gate 8's era states for every XG row.
- ED-119 to ED-133 and ED-159 to ED-161, among them XD-10 (ED-132) and the delivery rule (ED-161).
- Roster v3, read for its own IDs, classes and columns.
- The ID prefixes used across the three programs, collected from:
  - this program's top files and gates;
  - the map program's top files, its gates and its idea ledger;
  - the story thread's working files and the DOC-04 revision 230 extracts.

Gate 9 is not passed (it is in escalation XE-03). This gate cites Gate 9 only as a field name for a later link, never as a rule.

---

## A. IDs

### A1. The shape (ED-184)

**`CCC.FFF.nnnn`** is the catalogue code, then the family code, then a four-digit serial. Each part is separated by a dot. For example, `WPN.HGN.0001` is the first handgun.
- **The catalogue code** is three capital letters (A2).
- **The family code** is two or three capitals or digits (A2 and A3).
- **The serial** runs from 0001 to 9999 within its family. Each owning gate takes serials in order. Gaps are allowed, so that a gate may group a line.

Five rules apply:
- **An ID is never reused or renumbered.** A withdrawn row keeps its ID, with the status Retired. A renamed item keeps its ID; only `name` changes.
- **Grades, sizes and Mk. stages of one thing are separate rows that share a `line`.** For example, a shoe sold at G1 to G5, or SB-006's Mk. 0 to Mk. III ladder. Each row has one grade (Gate 6 B), so each has its own ID.
- **One row is one thing a player can own, use, meet or learn:** an item, a service, a boss, a rival, a venue, a contract or a move.
- **The spec template's ID (Gate 2, field 1).** An activity spec takes the ID of its venue or contract family. For example, Gate 2's "The Seconds" is `VEN.DOJ.nnnn` once Gate 70 places it. A spec with neither takes `CON.{family}.nnnn` for its job kind.
- **IDs are data, never in-game text** (Gate 3 A1).


### A2. Catalogue codes

| Code | Catalogue | Gates | Families |
| --- | --- | --- | --- |
| WPN | Weapons | 13 to 22 | MEL melee (13); BOW bows, thrown and black-powder (14); HGN handguns (15); RFL SMGs, carbines and rifles (16); HVY shotguns, machine guns and sniper rifles (17); EXP launchers, explosives, flame and heavy (18); LSL less-lethal, tools and improvised (19); PRO experimental and prototype (20); FAC faction and science-fiction (21); LEG legendary (22) |
| ATT | Gun attachments | 24 | OPT optics; MUZ muzzle; BRL barrels; GRP grips; STK stocks; MAG magazines; UBR underbarrel; LGT lights and lasers (Gate 24 may add) |
| SKN | Skins, finishes and provenance | 25 | FIN finishes; MAT materials; ENG engraving; NTC tally drums and notches; RSK roaming skins (MI-046's Pylon Line) |
| AMO | Ammunition and handloading | 26 | One family per WPN family (HGN, RFL, HVY ...); SPL special loads; CMP handloading components |
| CHR | Chrome | 30 | One family per body-map slot; Gate 29 sets the slot codes (the sample uses EYE) |
| BOD | Body sculpting and transformations | 33 | SCL sculpt procedures (BS1 to BS5); CSP costumes that rewrite combat or traversal |
| CAR | Car parts | 63; 65 | Gate 6 D.1's slots: ENG engine; DRV drivetrain; SUS suspension; TYR tyres; BRK brakes; WGT weight; CHS chassis; AER aero; plus STK stickers (C.9) and Gate 65's cosmetics: PNL body panels; LIV livery; INT interior; SND sound |
| MAR | Boat and submarine parts | 63; 62 | Gate 63 sets the families (Fathom & Co., C.10); the sample uses PRP propulsion |
| AVN | Aircraft parts | 63; 62 | Gate 63 sets the families (Wingman Aviation, C.10); the sample uses AVI avionics |
| RIG | War-rig parts and weapons | 66 | Gate 6 D.2's slots: HPT weapon hardpoint; AMR ammo rack; ARF armour front; ARS armour sides; ARR armour rear; RAM the ram. Mounted weapons are Gate 21's WPN rows, referenced in applies_to |
| RBT | Robot parts | 67 | Gate 6 D.5's slots: FRM frame; MTR motors; PLT armour plates; WEP weapon; CTL control chip |
| KIT | Competition kit (C.8) | 55; 69 to 73 | One family per C.8 game whose kit is not a vehicle part, a rig part, a bot part or hunting gear: CJM, BWL, DRT, DOJ, DNC, SKT, CSK (codes in the game table) |
| HNT | Hunting gear | 47 to 49 | Gate 6 D.7's slots other than the rifle (a WPN row): SCP scopes; BAI bait and calls; CAP tranquillisers and nets; HAU haul rigs; plus BLD blinds and KEY boss keys (C.14: no points) |
| FSH | Fishing tackle | 51 | ROD rods; REL reels; LIN line; LUR lures and bait (Gate 51 may add) |
| UNI | Crew uniforms | 79 | ARW armour-weave pieces; HLS holster rigs; CLR crew colours (Cut & Sew, C.10) |
| CLO | Clothing | 77 to 79 | TOP tops; BTM bottoms; OUT outerwear; HDW headwear; ACC accessories; FUL full looks |
| SHO | Shoes | 80; 81 | GEN general release; LTD limited; GRL grails; PWR power pairs (tricks, C.6); CST customs. Competition shoes are KIT rows (ED-120) |
| COL | Collectibles | 82; 83 | WAT watches; JWL jewellery; CHN chains; CRD cards; SLD sealed product (packs, boxes, the Estate Box) |
| TRP | Trophies and taken prizes | 53 | MNT head mounts and taxidermy; TKN tokens (colours, belts, challenge trophies); RLQ reliquary pieces (bot heads, Gate 4 I14) |
| CNS | Consumables and drugs | 32 | JUC Bates Juice; DRG drugs; MED chrome meds; FIR firmware packs (ED-133) |
| BOS | World bosses | 48 to 50 | T1, T2, T3, T4 (C.14's tiers) |
| RIV | Rivals and champions | 58; 61; 66; 67; 69 to 73 | One family per game (game table) |
| VEN | Venues and courts | 58; 61; 62; 66; 67; 69 to 73 | One family per game (game table) |
| CON | Contracts | 43; 46 | HIT contract hits; HST heist jobs; DEL deliveries; TTO theft to order; ALB Alibi house contracts; PPC player-posted (Gate 46, under Gate 9's rules) |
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
  - D2's "every van-bodied model in Service & Commercial" means the Service models whose roster class is not Armored, Bus / Coach or Box Truck.
  - SVC-03 (Armored) is therefore in Service: Armored only. This closes XF-519's double row.
  - The eight oddities stay with their owning gates: Gate 62 for the air and sea circuits, and Gate 75 for the sky playground.
- **Per-model columns:** `trunk_cash`, `trunk_kg`, `gun_rack`, `adult_in_trunk` and `seats`.
  - The default is the class figure.
  - The owning gate (63 and 65 for road vehicles; 62 for boats and aircraft; 75 for the sky playground) may set a model's trunk from 50% to 150% of its class figure, by the model's size.
  - It sets seats for every model.
  - This is how XF-520's "one trunk number per class" is answered: the column exists per model, and Gate 62 sets the ships, so that no ship carries more than its size allows. XF-520 stays open to Gates 62 and 63 for the values.

### A6. No collision with other schemes (acceptance 2)

**Method.** I collected every `LETTERS-digits` ID prefix used in the three programs' files listed in the header: 131 prefixes in all. Among them are AIR, BRD, D, DOC, DOM, ED, ES, EUR, FG, IND, JDM, MA, MC, MD, MG, MI, MOT, MS, OQ, PG, SB, SEA, SVC, UL, XC, XD, XE, XF, XG, XO, XQ and XS.

**Result.** Two checks, both clean:
1. **Shape.** No file in the three programs uses a dotted `CCC.FFF.nnnn` form; a search for that pattern found none. Every existing scheme uses a hyphen (`MI-118`, `JDM-01`), a letter and number (`F001`, `T5`, `G3`, `X4`, `BS1`), or a section number (`C.14`, `19.4`). A dotted three-part ID cannot be read as any of them.
2. **Letters.** None of the 25 catalogue codes is any of the 131 prefixes.

New schemes in the story or map thread must keep to their hyphen form. Gate 93 (map sync) and Gate 94 (story sync) re-run this check.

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

**K1 reads:** every field of B2 to B4 is present on every row, and a catalogue gate passes only when no row it owns has a PENDING token in a field it owns.

**Sample rows.** The samples in D are written before their owners. They hold PENDING tokens only for fields a later gate owns, and they show the format, not catalogue content. Each owner gate replaces its sample.

### B2. Core fields: every row

| Field | Meaning | Applies to | Rule |
| --- | --- | --- | --- |
| `id` | The ID (A1) | Every row | Never reused or renumbered; a retired row keeps its ID with status Retired |
| `kind` | Item, Service, Boss, Rival, Venue, Contract, Move or Vehicle-ref | Every row |  |
| `catalogue` | The catalogue code (A2) | Every row |  |
| `family` | The family code (A2) | Every row |  |
| `line` | A product line: rows that are grades, sizes or Mk. stages of one thing share it (for example the Mk. 0 to Mk. III ladder, SB-006) | Every row | The row's own ID if it has no line |
| `name` | In-game name or a descriptive working name | Every row | K4: passes Gate 3 (A1, A2); never a real brand, model or trademark |
| `name_check` | Gate 3 status: cleared (its E list or XS row), working (descriptive, A2), story or map name (A3), or an XO row | Every row |  |
| `maker` | The in-world maker or house | Item, Service | Gate 23 (arms houses), 30 (chrome makers), 65, 78 to 80, 82 own the makers; NONE for found or handmade items |
| `owner_gate` | The gate that writes and maintains the row | Every row |  |
| `xg_rows` | Gate 1 register rows the row serves | Every row | At least one |
| `idea_refs` | SB and MI ideas the row carries (C0 g) | Every row | NONE if none |
| `era_1` | Gate 8's Era 1 state for the row's XG row: World, Rumour, Sight, Nothing, Closed, Open (D-81 or a grounded find), or the story's | Every row | C0 (c) |
| `era_2` | Gate 8's Era 2 state: D1 (Day 1, with the rank or store it needs), Found, or a rule | Every row |  |
| `doc04_row` | The DOC-04 19.4 row, where the item is a GDD item that 19.4 lists | Every row | NONE if 19.4 has no row (C0 c) |
| `source` | How the player gets it: Store, Web, Drop, Craft, Steal, Win, Reward, Teach, Find, Contract | Every row | Several allowed, separated by semicolons |
| `store` | The physical store or stores that sell it (C.10; the map's sites) | Item, Service | NONE if never sold at a counter |
| `sold_where` | Counter, Web, Both or None (XD-10; ED-132) | Item, Service | Web-only is for contraband the counters never sell |
| `web_markup` | Markup over the counter price on the shadow web store, in percent | Item, Service | NONE when sold_where is Counter or None; prices are Gate 92's (ED-132) |
| `delivery` | Hand (counter), Base (web orders and other deliveries, to one of the player's bases), Desk (a delivery that is not a web order, for a player with no base: the Alibi front desk, ED-161) or NONE | Item, Service | A web order always goes to a base: the web store needs one (ED-132) |
| `price` | Price in dollars, or a band | Item, Service, Venue (buy-in), Contract (pay) | K3: inside its price_ref |
| `price_ref` | The Gate 4 F row, Gate 4 ladder (E1, E2) or Gate 6 G ladder it sits in | Item, Service, Venue, Contract |  |
| `cash` | Any cash, Clean only, or Dirty (Gate 4 B and I8) | Item, Service, Venue, Contract |  |
| `resale` | Gate 4 I1's family rule: Fence ladder, Store-new 70%, Gavel, Resale floor, Sealed, Vehicles, Parts 40%, Never sold | Item | Never sold for no-cash prizes (I14) |
| `rarity` | Common, Uncommon, Rare, Limited (fixed count), Unique (one in the world), Once-per-world (legends, Gate 22) | Every item row |  |
| `art_brief` | One or two lines for the artist (Gate 96 expands) | Every row | Never names a real product (Gate 3 A1) |
| `status` | Sample, Draft, Passed (with the owner gate's pass date), Retired | Every row |  |
| `notes` | Anything else | Every row | NONE if none |

### B3. Gear fields: Item and Service rows

These are the fields Gate 6 needs for K3 (grade, points, spread, trick, wear and repair), plus combat use outside competition.

| Field | Meaning | Applies to | Rule |
| --- | --- | --- | --- |
| `game` | The C.8 game code whose kit card the item feeds (game table), or NONE | Item | Several codes if the item is admitted in several games (chrome, ED-124) |
| `slot` | The Gate 6 D slot it fills, or NONE | Item |  |
| `grade` | G0 to G5 (Gate 6 B). Stock or non-competition items are G0 | Item | For C.6 stat gear, grade equals C.6 tier |
| `rating_points` | Points per rating: slot points times the grade's share (20/40/60/80/100%), after any spread (Gate 6 G) | Item | NONE when grade is G0; K3: never more than the grade allows |
| `spread` | The spread moved between ratings the slot feeds (at most half of one rating's share), or NONE | Item |  |
| `trick` | NONE, or the trick's name, the one thing it does, and its worth in rating points (at most 2; C.6) | Item |  |
| `combat_stats` | Key=value pairs for use outside competition. Keys: Gate 27 for weapons, armour and ammo (combat model); Gate 29 for chrome; Gate 63 for vehicle parts' measured effect | Item | Owner gate sets keys and values; K3 against that gate's ranges once it passes |
| `applies_to` | IDs or families the item fits (attachments, skins, ammo, parts, mounted weapons, chrome that fills a competition slot) | Item | NONE if free-standing |
| `max_condition` | Starting maximum condition, normally 100 (Gate 6 E) | Item | NONE for items that do not wear |
| `wear_per_use` | Condition lost per use, with the unit (per race, game, hunt, battle, session, match) | Item | Inside Gate 6 D's figure for the slot, plus or minus 50% (K3); NONE if it does not wear |
| `repair` | Store, Bay (own base, 15%), Throne (sneakers), Pro shop, Session (lapsing training), Replace (consumable) or NONE | Item | Gate 6 E; ED-119 |
| `max_loss_per_repair` | Points of maximum condition lost per repair: 1 to 5 | Item | NONE if never repaired |
| `consumable` | Yes or No | Item |  |
| `upkeep` | A running cost (chrome meds and servicing, hull cover, lapsing training) with its price ref | Item | NONE if none |
| `carry` | Weight class and where it is carried (worn, holstered, trunk, base) (SB-007; Gate 7) | Item |  |
| `provenance` | Yes if the item keeps a provenance chain (SB-004: makers, owners, kills); No otherwise | Item |  |

### B4. Extension fields: one set per catalogue

| Catalogue | Extension fields (in `ext`, as key=value) | What they carry |
| --- | --- | --- |
| WPN | `family_class`, `period`, `action`, `calibre_class`, `mk_stage`, `obtained_how`, `certification`, `rumour_chain`, `curse`, `relocation` | family_class (Gate 15's pattern, never a real model), period, action, calibre class (AMO family), mk_stage (Gate 20), obtained_how and certification (Gate 21), rumour_chain and curse (Gate 22; Gate 11's engine), relocation (Gate 22) |
| ATT | `mount`, `trade_off`, `bench_level` | mount (rail, thread, slot), trade_off (what it costs), bench_level (SB-003's bench) |
| SKN | `material`, `finish_grade`, `wear_grade`, `notch_count`, `engraver`, `provenance_chain`, `migration_route`, `won_by` | material, finish_grade, wear_grade, notch_count, engraver (MI-075), provenance_chain, migration_route (MI-046's Pylon Line for roaming skins), won_by (MD-01). A skin carries no stats (Gate 25 acceptance 5) |
| AMO | `calibre_class`, `load_type`, `special_effect`, `box_size`, `components`, `weight` | calibre_class, load_type, special_effect, box_size, components (handloading), weight per box |
| CHR | `body_slot`, `tier`, `rejection_risk`, `install_where`, `meds_per_day`, `harvestable`, `quirk` | body_slot (Gate 29), tier (C.6), rejection_risk (clinic or back-alley, F091 and F092), install_where (Gate 31), meds_per_day, harvestable (SB-011; Gate 31), quirk |
| BOD | `rung`, `procedure`, `recovery_days`, `risks`, `reversible` | rung (Gate 4 E2: BS1 to BS5), procedure, recovery_days, risks, reversible; for costumes: moveset_change and how it is earned (MD-01) |
| CAR | `fits_class`, `effect`, `install_where`, `cosmetic` | fits_class (roster v3 car class), effect (Gate 63's measured effect on Speed), install_where (store, bay), cosmetic (Gate 65: Yes for panels, livery, interior, sound that give no points) |
| MAR | `fits`, `effect` | fits (roster SEA rows), effect on the boat or sub's own Speed scale (Gate 6 D.1) |
| AVN | `fits`, `effect` | fits (roster AIR rows), effect on the aircraft's own Speed scale (Gate 6 D.1) |
| RIG | `hardpoint_size`, `mounts`, `ammo_capacity` | hardpoint_size, mounts (the Gate 21 WPN rows a hardpoint takes), ammo_capacity |
| RBT | `weight_class`, `bout_damage_model` | weight_class (Gate 67: the Bantam Circuit and the bands), bout_damage_model |
| KIT | `bracket_fit`, `lapse` | bracket_fit (the brackets it is sold for), lapse (lapsing training, ED-121) |
| HNT | `boss_key_for`, `per_hunt` | boss_key_for (C.14: the BOS row it is required for), per_hunt (consumables) |
| FSH | `line_class`, `target_species`, `ground` | line_class, target_species, ground (MI-094, MI-095) |
| UNI | `armour_value`, `holster_slots`, `crew_colours` | armour_value (Gate 27), holster_slots, crew_colours |
| CLO | `house_or_label`, `season`, `read_value`, `tailoring` | house_or_label (SB-034, SB-035), season, read_value (Gate 77's Read), tailoring (F111) |
| SHO | `release`, `release_count`, `resale_band`, `shine` | release (Gate 81's calendar), release_count (limited), resale_band (F125 to F128, F067), shine (the Shoe-Shine Throne) |
| COL | `material`, `edition`, `set`, `pull_rate`, `appraisal` | material, edition, set (cards), pull_rate (sealed: Gate 4 I1's 60%), appraisal (Frostline, I1a) |
| TRP | `from`, `certified`, `taxidermy_fee`, `never_sold`, `hq_bound` | from (the BOS, RIV or event it came from), certified (T8, T10), taxidermy_fee (F046), never_sold (I14), hq_bound (Gate 9 A2) |
| CNS | `effect`, `duration`, `side_effects`, `legality`, `dose` | effect, duration, side_effects, legality, dose |
| BOS | `tier`, `habitat`, `behaviour`, `phases`, `weak_point`, `key_kit`, `group_size`, `haul`, `trophy`, `crafted_gear`, `respawn`, `stat_block` | Gate 48's boss sheet: tier, habitat (map ref), behaviour, phases, weak_point, key_kit (HNT KEY rows), group_size, haul, trophy (TRP row), crafted_gear, respawn (real time, Gate 4 I2), stat_block (Gate 6 D.7: a champion of its bracket) |
| RIV | `game`, `bracket`, `base_ratings`, `kit_KR`, `trick`, `home_venue`, `crew_or_gang`, `walkout_sheet` | game, bracket, base_ratings, kit_KR, trick, home_venue (VEN row), crew_or_gang, walkout_sheet (the readout, Gate 6 B) |
| VEN | `game`, `brackets_hosted`, `map_ref`, `owner`, `buy_in`, `sanctioned`, `broadcast`, `schedule` | game, brackets_hosted, map_ref (the map's site code), owner, buy_in (F016 to F020, F063), sanctioned (Yes or No), broadcast (Gate 74's template), schedule |
| CON | `giver`, `contract_kind`, `target`, `pay`, `pay_colour`, `heat`, `requirement`, `repeat_rule` | giver, contract_kind, target (an NPC only, never a player, Gate 9), pay, pay_colour, heat, requirement (track and rank, Gate 5), repeat_rule (Gate 4 I2) |
| MOV | `discipline`, `learned_from`, `input`, `difficulty`, `chains_from`, `era` | discipline, learned_from (a teacher and post under ED-160's teacher rule, or found), input (MD-01's combo input), difficulty, chains_from (prerequisite MOV rows), era (D-81: any time) |

### B5. How the roadmap's named columns map onto the schema

The roadmap names twelve columns for the database: name, maker, family, tier, stats, price, source, era, store, rarity, wear and art brief. In the schema they are:
- `name`, `maker`, `family`, `price` and `price_ref`, `source`, `store` and `rarity` are fields of their own;
- **tier** is `grade` (Gate 6 B: for C.6 stat gear, grade equals C.6 tier);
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
| 13 to 19 | WPN (MEL, BOW, HGN, RFL, HVY, EXP, LSL) | Families by tradition and pattern "never by real model name"; period (14, 15); mounted and vehicle weapons (18); the cookie-table gun is not offered (17); props (19, SB-008) | `family`; ext `family_class`, `period`, `action`; `applies_to` for mounted weapons; Troop 66's gun gets no row (`notes` on Gate 17's list); K4 by `name_check` |
| 20 | WPN.PRO | The Mk. 0 to Mk. III ladder (SB-006); where each is stolen | `line` + ext `mk_stage`; `source` (Steal) and `store` (Bates, BlackStone, Sector 51 as places) |
| 21 | WPN.FAC | How each is obtained; what certifies or limits it | ext `obtained_how`, `certification`; `sold_where` Web for contraband (ED-132) |
| 22 | WPN.LEG | Once-per-world; rumour chains; curses; relocation | `rarity` Once-per-world; ext `rumour_chain` (Gate 11), `curse`, `relocation` |
| 24 | ATT | Slots, trade-offs, the bench, NPC smiths | `family` (slot), `applies_to`, ext `mount`, `trade_off`, `bench_level`; smiths in `maker` or `store` |
| 25 | SKN | Materials, finishes, wear grades, kill notches, engraving, provenance chains, roaming skins and their migration, won by play | ext `material`, `finish_grade`, `wear_grade`, `notch_count`, `engraver`, `provenance_chain`, `migration_route`, `won_by`; `provenance` Yes; no stats (`rating_points` NONE) |
| 26 | AMO | Types per family; special loads; handloading; weight and carrying | `family` per WPN family; SPL; ext `load_type`, `special_effect`, `components`, `weight`; `carry` |
| 30 | CHR | Every part by slot and tier, makers | `family` (Gate 29's slot), `grade` = tier, `maker`, ext `body_slot`, `tier`, `rejection_risk`, `meds_per_day`, `harvestable`, `quirk`; `game` and `slot` where chrome fills a competition slot (ED-124) |
| 33 | BOD | Sculpting rungs, procedure, recovery, risks, price; costumes that rewrite combat or traversal | ext `rung`, `procedure`, `recovery_days`, `risks`, `reversible`; CSP rows with `combat_stats` for the moveset change |
| 47 | HNT; WPN (hunting rifles); AMO (hunting loads) | Bait, blinds, rifles' loads, haul rigs | HNT families BAI, BLD, HAU; `consumable` and ext `per_hunt` |
| 48 to 50 | BOS; HNT.KEY; TRP | Boss sheet: habitat, behaviour, phases, weak point, gear needed, group size, haul, trophy, crafted gear, respawn | BOS ext (B4), each named field; keys as HNT.KEY rows linked by `key_kit` |
| 51 | FSH | The tackle catalogue; grounds | FSH families; ext `line_class`, `target_species`, `ground` |
| 55 | KIT.CJM | Hang Time's competition gear (sleeves, jerseys, crew training) | KIT rows with Gate 6 D.3's slots; crew training as KIT rows with `repair` Session (ED-121) |
| 58 | VEN.CJM; RIV.CJM | Courts, the tour, the gang squads rated and played | VEN ext `brackets_hosted`, `map_ref`, `sanctioned`, `broadcast`; RIV ext `base_ratings`, `kit_KR`, `home_venue` |
| 61 | RIV.RAC | SB-024's crews, racers and Strays as data; tiers; the Night Stalker | RIV rows (`bracket`, `trick`), with the racer's car as `applies_to` (a roster ID) |
| 63 | CAR; MAR; AVN | Every part category with tiers for every car class; store stock; boat, sub and aircraft parts; stickers (+1 hp, cap 15) | CAR families = Gate 6 D.1's slots and STK; `grade`; ext `fits_class`, `effect`; `store` from the store table; MAR, AVN |
| 65 | CAR (PNL, LIV, INT, SND) | Body, livery, interior, sound; tuner makers | ext `cosmetic` Yes (no points); `maker` |
| 66 | RIG; VEN.DRC; RIV.DRC | Rig building, weapons (Gate 21's, mounted), arenas, every faction rig | RIG families = Gate 6 D.2's slots; ext `mounts` (WPN IDs); VEN and RIV rows |
| 67 | RBT; VEN.BOT; RIV.BOT; TRP.RLQ | Every bot, Servo Saints' stock, weight classes, the heads | RBT families = D.5's slots; ext `weight_class`; bot heads as TRP.RLQ |
| 69 | KIT.BWL; KIT.DRT; VEN; RIV | Strike Lab's gear (coverstock balls, cores, shoes, barrels, flights) | KIT rows with D.4's slots |
| 70 | KIT.DOJ; MOV.FGT; VEN.DOJ; RIV.DOJ | Styles, masters, brackets; Shisa's gear and programmes | KIT (`repair` Session for programmes and tuition); MOV.FGT (never rated); RIV (masters) |
| 71 | KIT.CSK; VEN.CSK; RIV.CSK | Hosts, loadouts, maps, killstreaks; Overwatch's stock (operator rigs, Overclocks, Defibs, drops) | KIT rows for D.9's slots, consumables as charges; `trick` for the oddballs |
| 72 | KIT.DNC; MOV.BRK; MOV.STR; VEN.DNC | Every move, master, venue and format (XD-07); shoes and outfits | MOV ext `learned_from` (ED-160's teacher rule), `input` (MD-01), `chains_from`; KIT rows with D.8's slots |
| 73 | KIT.SKT; MOV.SKT; VEN.SKT | Tricks learned from performers; decks, wheels, trucks, shoes, outfits | As 72, with D.8's skate slots |
| 78, 79 | CLO; UNI | Houses' seasonal lines; street labels; Cut & Sew's crew gear with armour-weave and holsters | CLO ext `house_or_label`, `season`, `read_value`; UNI ext `armour_value`, `holster_slots` |
| 80 | SHO | Shoe companies, grails, the power pairs (row 110) | SHO families GEN, LTD, GRL, PWR (a PWR row's `trick`, C.6); ext `release`, `release_count`, `resale_band`, `shine` |
| 82 | COL (WAT, JWL, CHN) | Watches, jewellery, chains | COL ext `material`, `edition`, `appraisal` |
| 83 | COL (CRD, SLD) | Cards and the shelf; sealed buys | COL ext `set`, `pull_rate` (Gate 4 I1's 60% for sealed) |
| 95 | All | The complete spreadsheet | This file, filled |

**Store stock (XG-082).** Every C.10 store in Gate 1's store table appears in the `store` field of its catalogue gate's rows. Gate 88's style integration and Gate 95 check that each store has stock.

---

## D. The database file and its sample rows (acceptance 3)

`gate-10_item_database.xlsx` has these sheets:
- **README**;
- **Codes**: A2's and A3's tables;
- **Schema**: B2 to B4, one line per field;
- **Items**, **Bosses**, **Rivals**, **Venues**, **Contracts**, **Moves** and **Vehicles**.

There is one sample row for each kind the roadmap lists: 31 catalogue samples and one vehicle reference, 32 rows in all:
- one per catalogue code;
- one per C.8 game whose kit is a KIT row (CJM, BWL, DRT, DOJ, DNC, SKT and CSK);
- one vehicle reference.

The racing, Death Race, bot and safari kits are the CAR, RIG, RBT and HNT and CHR samples.

| ID | Kind | Name | Owner gate | Grade | Rating points | Price (ref) | Sold where | Era 2 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| WPN.HGN.0001 | Item | Six-shot service revolver, 1890s pattern | 15 | G0 | NONE | $4k (F080 ($0 to $5M; Gate 15 sets the ladder)) | Counter | D1 at the stores by rank |
| ATT.OPT.0001 | Item | Low-power fixed scope, pistol rail | 24 | G0 | NONE | $1.2k (F084 ($200 to $250k per part)) | Both | D1 at the stores |
| SKN.FIN.0001 | Item | Case-hardened colour finish | 25 | G0 | NONE | $12k (F086 ($1k to $500k)) | Counter | Found (skins) |
| AMO.HGN.0001 | Item | Revolver round, lead round-nose, box of 50 | 26 | G0 | NONE | $50 (F089 ($1 to $500 per round)) | Both | D1 at the stores |
| CHR.EYE.0001 | Item | Telephoto eye pair, tier 3 | 30 | G3 | Reach 30; Steadiness 60 | $400k (F091 (tier 3, per slot); Gate 6 G chrome ladder G3) | Counter | Found: the ripperdocs |
| BOD.SCL.0001 | Service | Touch-up: one feature | 33 | G0 | NONE | $1.5M (Gate 4 E2, BS1 ($1M to $2M)) | Counter | D1 at Bates's storefront, opens after the postgame (Gate 4 E2) |
| CAR.TYR.0001 | Item | Street-compound tyres, G2 | 63 | G2 | Launch 16; Grip 20; Braking 12 (headroom points, Gate 6 D.1) | $2k (Gate 6 G car parts G2 ($2k); F041) | Both | D1: the parts stores |
| MAR.PRP.0001 | Item | Stainless three-blade propeller | 63 | G0 | NONE | PENDING:G63 (Gate 63 (no Gate 4 row for boat parts yet; to Gate 92)) | Both | D1: the parts stores |
| AVN.AVI.0001 | Item | Glass-cockpit avionics pack | 63 | G0 | NONE | PENDING:G63 (Gate 63 (no Gate 4 row for aircraft parts yet; to Gate 92)) | Counter | D1: the parts stores |
| RIG.RAM.0001 | Item | Plough ram, G3 | 66 | G3 | Ram 60 | $400k (Gate 6 G Death Race rig G3; J8) | Counter | Found |
| RBT.MTR.0001 | Item | Brushless drive motors, G3 | 67 | G3 | Drive 60; Push 60 | $100k (Gate 6 G bots G3; F008 ($500k for a full G3 bot)) | Both | Found |
| KIT.CJM.0001 | Item | Compression shooting sleeve, G3 | 55 | G3 | Three 48 | $25k (Gate 6 G Concrete Jam kit G3) | Counter | Found (with the game's first door, XG-080) |
| KIT.BWL.0001 | Item | Bowling shoes, sliding sole, G2 | 69 | G2 | Slide 40 | $1k (Gate 6 G bowling G2) | Counter | Found (with the game's first door, XG-080) |
| KIT.DRT.0001 | Item | Tungsten barrels, G4 | 69 | G4 | Grouping 80 | $10k (Gate 6 G darts G4) | Counter | Found (with the game's first door, XG-080) |
| KIT.DOJ.0001 | Item | Conditioning programme, G3 (one in-game month) | 70 | G3 | Conditioning 60; Footwork 24 | $10k (Gate 6 G dojo programmes G3 (per in-game month)) | Counter | Found (with the game's first door, XG-080) |
| KIT.DNC.0001 | Item | Breaking shoes, G3 | 72 | G3 | Footwork 60; Power 30 | $2k (Gate 6 G dance and skate kit G3) | Counter | Found (with the game's first door, XG-080) |
| KIT.SKT.0001 | Item | Maple deck, G2 | 73 | G2 | Pop 40; Flip 20 | $500 (Gate 6 G dance and skate kit G2) | Counter | Found (with the game's first door, XG-080) |
| KIT.CSK.0001 | Item | Remote defib revive, G2 (two charges) | 71 | G2 | Revives 40 | $1.7M (2 × $850k) (F052 per charge; Gate 6 D.9 (G2 = 2 charges)) | Counter | Found (with the game's first door, XG-080) |
| HNT.BAI.0001 | Item | Scent bait and call kit, G2 (one hunt) | 47 | G2 | Tracking 40 | $2k (Gate 6 G safari consumables (2% of the G2 rifle's $100k); F095) | Counter | Found |
| FSH.ROD.0001 | Item | Medium surf rod | 51 | PENDING:G51 | PENDING:G51 | PENDING:G51 (Gate 51 (fishing is outside C.8's table; Gate 6 D.10)) | Both | Found |
| UNI.ARW.0001 | Item | Armour-weave crew jacket lining, tier 1 | 79 | G0 | NONE | $25k (F112 ($25k to $400k, C.6 tiers 1 to 3); F001) | Counter | D1 at the houses' stores |
| CLO.OUT.0001 | Item | Grandfather's wool overcoat | 79 | G0 | NONE | $300 (F119 ($300 per piece)) | Counter | D1 at the stores |
| SHO.GEN.0001 | Item | General-release court low | 80 | G0 | NONE | $180 (F125 ($120 to $400 a pair)) | Both | D1: the trade |
| COL.WAT.0001 | Item | Steel diver's watch | 82 | G0 | NONE | $20k (F135 ($20k to $8M new)) | Counter | D1: the trade |
| TRP.MNT.0001 | Item | The Krane's head | 53 (with Gate 8 B4) | G0 | NONE | Not cash (Gate 4 I14 (no-cash prize)) | None | D1: the first trophy, held until the first base (ED-159) |
| CNS.JUC.0001 | Item | Bates Juice, one dose | 32 | G0 | NONE | PENDING:G32 (Gate 32 (no Gate 4 row yet; to Gate 92)) | PENDING:G32 | PENDING:G32 |
| BOS.T1.0001 | Boss | The Bengal tiger | 48 | — | — | NONE (NONE) | — | Found |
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

There were no errors. The 31 rows hold 107 PENDING tokens, each naming the gate that owns the value. That is what a sample written before its owners looks like (B1).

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

Ungraded items are G0 with no points, and their prices sit inside their F rows: F080, F084, F086, F089, F112, F119, F125, F135, and E2's BS1. A sample is one row of its line, so there is nothing to be strictly better than. "Meaningful choice at each price band" is the owner gate's test, over its full catalogue.

**K4 (names).** The names fall into three groups:
- **Descriptive working names** under Gate 3 A2, named by kind. No real model name or trademark is used; "six-step" is the dance's own word.
- **Names cleared in Gate 3's E list:** the Gold Cage, THRIFT KING, and the C.10 stores in `store` and `maker`.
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
  - web markups and every price without a Gate 4 row: Gate 92 (ED-132);
  - `map_ref`: the map thread, through Gate 93.

  Until a field's owner passes, its value is `PENDING:Gnn`.
- **Changing a passed row** is done through the owner gate's next revision, with a findings-ledger row, as for any passed gate.

### E2. Grades, lines and the price band (Gate 6 G)

**Each graded item is one row per grade, sharing a `line`.** For any slot and grade:
- `price` sits within 25% of the family's ladder price, clipped at the Gate 4 row the ladder is anchored to;
- `rating_points` never exceeds the slot's points times the grade's share;
- `spread` moves at most half of one rating's share;
- a dearer row of the same slot and grade differs only in durability, provenance, looks or a trick (Gate 6 G).

Gate 95 runs these checks over the whole file, and Gate 28's arms balance sheet runs them over the arms.

### E3. The shadow web store's fields (XD-10; ED-132; ED-187)

- **`sold_where`.**
  - **Web**: contraband the counters never sell (Gate 20 and 21 weapons, chips and firmware, stolen-to-order goods).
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

- `era_1` and `era_2` copy Gate 8's state for the row's XG row.
- An item above the Era 1 line (DOC-04 19.1) is never World in Era 1 (C0 c).
- `doc04_row` names the 19.4 row wherever 19.4 lists the item.
- Troop 66's arsenal never has a sold row (XG-036; Gate 17's rule).
- No row describes harm to a minor (R-8).

---

## F. Decisions, questions and ideas

| ED | Call | Why |
| --- | --- | --- |
| ED-184 | IDs are `CCC.FFF.nnnn`, with the 25 catalogue codes and their families (A1 to A3); never reused or renumbered; one row per grade, sharing a line | A dotted shape that no other scheme in the three programs uses (A6) |
| ED-185 | Two tokens only, NONE and PENDING:Gnn. K1 means every field is present, and a catalogue gate passes with no PENDING token in a field it owns. Samples may carry PENDING for later owners | Lets the schema be fixed before its owners exist, without blank cells |
| ED-186 | Vehicles keep roster v3's IDs and columns. Each model has exactly one Gate 7 D2 trunk class by its roster class (closes XF-519's double row). Trunk and seats are per-model columns: the class figure by default, 50% to 150% by size, set by Gates 62, 63, 65 and 75 (XF-520 to them) | Gate 7's hand-off; XG-143 |
| ED-187 | `sold_where`, `web_markup` (Gate 92) and `delivery` per row. Contraband is Web, store exclusives are Counter. The web is never cheaper than the counter for the same row, and its orders go to a base | XD-10 as ED-132 rules it |
| ED-188 | Gate 2's spec ID is the ID of the spec's venue or contract family | Gate 2 field 1: "ID: fixed at Gate 10" |

- **Questions:** none.
- **Ideas (C0 g):** Gate 1 E lands no idea at Gate 10, and none names it. The samples carry the ideas of the rows they stand for (`idea_refs`).
- **Rachel's veto list:** none of these calls narrows her words.

---

## G. Links

| Gate | Takes from this gate |
| --- | --- |
| 2 | Field 1's ID (ED-188) |
| 11 | WPN.LEG `rumour_chain` and every rumour-grade row are read by the engine |
| 13 to 26, 30, 33, 47 to 51, 55, 58, 61, 63, 65 to 67, 69 to 73, 78 to 80, 82, 83 | Their rows, in this format, with K1 to K4 read against B and E |
| 23 | Makers (`maker`) for arms |
| 27 | `combat_stats` keys and ranges for weapons, armour and ammo |
| 28, 34, 54, 76, 88 | Each integration gate runs E2's checks over its phase |
| 29 | CHR family codes (body-map slots) |
| 62, 63, 65, 75 | Vehicles' seats and trunk per model (A5; XF-520) |
| 77, 81 | `read_value`; release dates |
| 92 | `web_markup` and the prices without a Gate 4 row |
| 93, 94 | Re-run A6's collision check against the map's and the story's schemes |
| 95 | Fills the file |

---

## H. Record (author's self-check against the acceptance)

1. **Every catalogue gate's fields are covered.** C maps each gate's named fields to columns, and B5 maps the roadmap's twelve columns. XD-10's three fields are in (E3). Gate 7's seats and trunk columns are in (A5).
2. **IDs do not collide.** A6: a shape no other scheme uses, and no catalogue code equal to any of the 131 prefixes found.
3. **The sample rows pass K1 to K4** (D1). Every field is filled or carries a named token, the graded samples sit exactly on Gate 6's ladders and points, and every name is descriptive, cleared or story-owned.
4. **C0.**
   - (b) No canon is changed: vehicles and story names stand as they are.
   - (c) Era fields copy Gate 8.
   - (d) Every price sits in its F row or Gate 6 ladder, or is PENDING to Gate 92.
   - (e) K4.
   - (f) R-8: E4.
   - (g) No idea lands here.
   - (h) No proposal.
   - (i) Every cited gate has passed; Gate 9 is cited as pending only.
   - (k) Troop 66: no sold row for its arsenal.
   - (a), (j) and (l) do not apply to a schema gate.
