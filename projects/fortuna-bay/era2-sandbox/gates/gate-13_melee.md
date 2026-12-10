# Gate 13: Melee weapons (catalogue) (version 4)

Version 4 (10 Dec): fixes attempt 2's R-1 (the flail's one handling model) and cheap minors; see "Version 4 changes and parking" at the end. Version 3 is archived at `working/gate-13_melee_v3_archive.md`.

Version 3 (10 Dec): fixes attempt 1's R-1 (the same-price rule for melee, ED-316) and the cheap minors; see "Version 3 changes" at the end. Version 2 is archived at `working/gate-13_melee_v2_archive.md`.

Version 2 (10 Dec): adds rows 0068 to 0076 (swords of South Asia, Southeast Asia and sub-Saharan Africa; the cutlass, cavalry sabre and great sword; MI-181's two society sabres; the Blood-Seasoned Skillet), carries MI-181 with its Fix lines, and logs ED-310 to ED-313. Version 1 is archived at `working/gate-13_melee_v1_archive.md`. See "Version 2 changes" at the end.

**What this gate owns.** The `WPN.MEL` family of the item database (Gate 10 A2): every close-combat weapon of the game, written as item rows. It claims the serial block **WPN.MEL.0001 to 0999** (Gate 10 A1; ED-299). It owns the melee price ladder (ED-290, under Gate 10 E1 and ED-212), the `reach_class` values (Gate 10 B4; SB-008), each melee family's handling (the Phase 2 rule: how it feels, what skill it rewards, its place in the economy, its era), and this program's Troop 66 rule for melee (acceptance 6). It writes game data and game rules only.

**What it does not own.** Combat numbers and the melee grammar's timings (Gate 27: `combat_stats` keys); makers and the arms counters (Gate 23); grips, edges and weights (Gate 24's ATT rows, `applies_to` WPN.MEL; SB-008); skins and provenance chains (Gate 25); styles, masters and moves (Gate 70's MOV.FGT rows, never rated); bows, thrown weapons, slings, bolas and atlatls (Gate 14); batons, tools and improvised props (Gate 19, SB-008's "everyday props"); legends, including the legendary urumi (Gate 22); web markups (Gate 92).

**Needs.** Gates 6, 10, 12 (all passed). Sources read: roadmap version 8 (C0, K1 to K4, entry 13); Gate 10 v3 (A1, A2, B1 to B4, E1 to E4, the Items sheet's column order); Gate 6 v7 (A, C.6, D, E, G); Gate 4 (F001, F002, F080); Gate 7 D (carrying); Gate 8 (A2, B3, C); Gate 3 (A1 to A5, E1, G3); Gate 12 (C, G); Gate 1 (E); session 2 context, idea ledger and `ideas_session2.md`; Appendix D (SB-001, SB-008, SB-014); GDD v2.12 p9, p10, p16, p17, p23; DOC-04 19.4 rows 77, 87, 97, 123, 143 (export of 9 Dec 2026, R-9: marked pending against the live doc).

---

## A. The melee model

### A1. Grade, card and price (ED-290, ED-291)

No C.8 competition has a melee slot (Gate 6 D: the dojos rate gloves, wraps, programmes and tuition; the duelling society ranks by its own ladder; Citizen Strike's slots are host, rig and charges). So under Gate 10 B3 every row's `grade` is **G0**, `rating_points` and `spread` are NONE, and `tier` is the C.6 band its price sits in.

A melee weapon's power in a street fight is its **card grade**, G1 to G5, held in `combat_stats` as `card=Gn` (the open-world scale GP-01 asks for). It follows Gate 6 G's share rule: the card's total is 20%, 40%, 60%, 80% or 100% of Gate 27's melee card. A row's `lean` moves at most half of one key's share: **Power** (harder hit, slower recovery), **Pace** (faster recovery, lighter hit) or **Even**. Gate 27 names the keys and sets the totals.

**The melee ladder** (Gate 13's, ED-212; inside F080, $0 to $5M "each (C.6 gear tiers)"):

| Card grade | Ladder price | Band (±25%; the edge goes to the higher grade) | `tier` (Gate 10 B3) | Rarity |
| --- | --- | --- | --- | --- |
| G1 | $100 | $75 to $124 | 0 | Common |
| G2 | $800 | $600 to $999 | 0 | Common |
| G3 | $5,000 | $3,750 to $6,249 | 0 | Uncommon |
| G4 | $40,000 | $30,000 to $49,999 | 1 (F001, from $25k) | Rare |
| G5 | $160,000 | $120,000 to $199,999 | 2 (F002, from $100k) | Rare |

No band touches another, and no band crosses a C.6 tier edge, so a row's tier is fixed by its grade. At a store, G4 and G5 are rare stock, sold only at Friend of the House (Gate 10 E4; XF-572); the Odd Shelf's G4 curios have their own door (C6).

### A2. The slot rule for melee (ED-293, ED-316)

Gate 6 G's "same slot and grade" reads, for melee, as **the same reach class and action** (cut, thrust, hack, crush, wrap or guard). The reason is that reach and action are what Gate 27's grammar reads: reach decides who strikes first, and action decides how a hit meets armour and guard.

**How Gate 6 G's two rules apply (ED-316).** A family's parry window and tempo (A3) and a row's carry place are **fixed facts of the family and the form**, like a gun's calibre class: they are set once in A3, never leaned, bought or upgraded (ED-292), and they are not among the things a price buys. So Gate 6 G's two rules are applied **inside one family** within a slot:
- rows of one family, slot, grade and price differ only in lean (Gate 6 G: "differ only in spread");
- a dearer row of one family and slot differs from the cheaper row of the same lean only in durability (`max_loss_per_repair`, wear), provenance, looks or one trick, and a trick row is priced above every trick-free row of its slot and grade, inside the band (Gate 6 G: "better durability only at a higher price").

Where **two families share a slot**, the rows are compared by a second check instead: **no family's fixed facts dominate another's.** For every pair of families that share a slot, each must win on at least one of parry window, tempo, carry or concealment and lose on another (A3's table). D lists every mixed group and what each side gives up. Gate 28's arms balance sheet runs both checks (Gate 10 E2).

**Carry as a cost.** A two-handed medium or long weapon goes on the **back sling** and takes the sling's one long-gun place (Gate 7 D: "Sling | One long gun"); a one-handed weapon goes on the belt and takes the one melee place. A large shield (0064) goes on the back sling too; the buckler 0063 rides on the belt. So a back-sling weapon costs the player a long gun; that is a cost, never a gain.

### A3. Reach classes and family handling (SB-008; GP-13; the Phase 2 rule)

**Reach is fixed by the family, with the per-type exceptions listed under the family table. It is never leaned, bought or upgraded** (ED-292). Moves are skill: the four inputs (light, heavy, guard, feint) are the player's, styles are Gate 70's MOV rows, and nothing in this catalogue rates a move (Gate 6 D.6). A G5 sword hits harder than a G1 sword. It never parries for you.

| Reach class | Who wins the exchange | Carry (Gate 7 D) |
| --- | --- | --- |
| **Hand** | Inside every other reach; loses the approach | Pocket (Gate 7 D1: one small item); passes a casual look |
| **Short** | Inside medium and longer | Belt (one melee weapon) |
| **Medium** | Inside long and whip; loses to short at grappling range | Belt (one-handed) or back sling (two-handed) |
| **Long** | Keeps everyone out; loses badly once passed | Back sling: takes the sling's one long-gun place |
| **Whip** | Strikes from furthest away; cannot guard | Belt, coiled |

| Family (`family_class`) | Reach | Parry window | Tempo (×, Gate 27 sets base) | Feel and the skill it rewards | Place in the economy | Era |
| --- | --- | --- | --- | --- | --- | --- |
| Primitive (stone and wood) | Medium (the flint knife 0001 is filed with knives) | Tight | ×1.0 | Crude and silent; rewards timing over weight | Free to make (SB-001); breaks fast (mlpr 5) | Era 1 World; D1 |
| Knives and daggers | Short | Tight | ×0.7 | Fast and close; rewards closing the gap and reading feints | The cheapest kill; carried by everyone | Era 1 World; D1 |
| Hand weapons | Hand | Guard only | ×0.6 | Fists that cut or crush; rewards ducking inside reach | Cheap and pocketable | Era 1 World; D1 |
| Short swords | Short | Mid | ×0.85 | Stab-and-shield rhythm; rewards a tight guard | Mid-price | Era 1 World; D1 |
| Swords | Medium (the nodachi 0048 and great sword 0075 long) | Mid | ×1.0 | The all-rounder; rewards parry timing and stance change | The broadest ladder, G1 to G5 | Era 1 World; D1; G4 and G5 at Friend of the House |
| Axes | Medium (the long axe-headed polearms, halberd and poleaxe, are polearms) | Tight | ×1.1 | Each heavy chips guard; rewards committing at the right time | Mid-price; cheap repairs | Era 1 World; D1 |
| Clubs and bats | Medium (the two skillets 0067 and 0076 short) | Tight | ×1.0 | Swing and it works (SB-008 minute one); rewards spacing | The street's weapon, G1 and G2 | Era 1 World; D1 |
| Maces and hammers (with the flail 0040) | Medium | Tight | ×1.2 | Slow and armour-breaking; rewards patience | G3 and G4 | Era 1 World; D1 |
| Polearms and staves | Long | Wide | ×1.8 (×2.0 halberd; SB-008's "twice as slow" is read against the sword's ×1.0, and Gate 27 sets the timings) | Three times the reach (SB-008); rewards holding a doorway | G1 staff to G5 poleaxe; takes the sling | Era 1 World; D1 |
| Chain and flexible | Whip | None | ×1.4 | Strikes from range, wraps limbs and weapons; rewards distance control | Cheap entry, curio top end (SB-076) | Era 1 World; D1; curios Found |
| Martial-arts weapons | Short, medium | Mid (tonfa wide) | ×0.8 | Paired and quick; rewards combos and stance change | Shisa Martial Supply | Era 1 World; D1 |
| Shields | Short (action guard) | Wide | ×1.2 bash | Turns blows (never bullets: SB-008 keeps that to legendary or plated kit); rewards counters | G1 and G2 | Era 1 World; D1 |

---

## B. Coverage (K2; acceptance 5)

**SB-001 families 1 to 3** (melee items; the bows, javelin, crossbow, sling, atlatl and bolas are Gate 14's, the GDD's projectile half of those families):

| SB-001 family | Items in this catalogue |
| --- | --- |
| 1. Primitive | Flint knife 0001, stone axe 0002, club 0003 |
| 2. Ancient and classical | Gladius 0014, kopis 0030, khopesh 0021, spear 0042 and shield 0064, war hammer 0039, urumi 0052 to 0053 |
| 3. Medieval and martial | Longsword 0026, arming sword 0016 line, katana 0022 line, nodachi 0048, dao 0017, jian 0028, kris 0009, scimitar 0018, halberd 0044, glaive 0045, naginata 0046, guandao 0047, flail 0040, morning star 0038, kusarigama 0054, tonfa 0059. No nunchaku (SB-001's "nunchaku-free sets"; ED-295) |

**SB-008 reach classes:** hand 0011 to 0013; short 0001, 0004 to 0010, 0014, 0058 to 0061, 0063 to 0065, 0067, 0076; medium 0002, 0003, 0015 to 0040, 0062, 0066, 0068 to 0074; long 0041 to 0049, 0075; whip 0050 to 0057. Every class has items.

**The roadmap's list:** knives (0004 to 0010), swords of every tradition (swords-family rows only: European 0016, 0019, 0020, 0026, 0027, 0029; Japanese 0022 to 0025, 0048; Chinese 0017, 0028, 0062; South Asian 0068 (talwar); Southeast Asian 0069 (kampilan); sub-Saharan African 0070 (takouba); Middle Eastern and North African 0018, 0021; the sabre and cutlass 0071 to 0074 (0072 and 0073 are MI-181's); the great sword 0075; the Americas 0015. Other families give the same traditions their short swords, knives and polearms: the gladius 0014 (short swords), the kopis 0030 (axes), the guandao 0047 (polearms), the butterfly swords 0061 (martial arts), the kukri 0008, kris 0009, tanto 0010, katar 0013 and urumi 0052), axes (0002, 0030 to 0032; the halberd 0044 and poleaxe 0049 are axe-headed polearms), clubs and bats (0003, 0033 to 0036), hammers and maces (0037 to 0040, the flail 0040 among them), polearms (0041 to 0049), chain and flexible weapons with the urumi (0050 to 0057), martial-arts weapons (0010, 0013, 0017, 0022, 0028, 0041, 0046 to 0048, 0054, 0058 to 0062; 0062 is filed as a sword for K3), and the GDD's named melee: the Crow-arangs 0065, the prop broadswords 0066, the Cast-Iron Skillet 0067 and the Blood-Seasoned Skillet 0076 (GDD s8). **Swords, counted:** only rows whose `family_class` is swords are listed as swords above (0010, 0008, 0009, 0013 and 0052 are knives, hand weapons or whip-swords and are named for their region only). **GP-14:** whips and chains, the families at risk, are carried with SB-076's Curio rows (0055 to 0057).

---

## C. The rows (K1)

### C1. Values every row carries unless its table says otherwise

The row tables give, in Gate 10's column order, the fields that vary. Every other field holds the value below, so each row has every field of the Items sheet (B2, B3, B4). The workbook rows are these values written out.

| Field | Value |
| --- | --- |
| `kind`, `catalogue`, `family` | Item; WPN; MEL |
| `line` | The row's own ID, unless the Line column names another |
| `name_check` | **K** = working (Gate 3 A2: named by kind); **P** = cleared: a generic or public-domain historic weapon term (Gate 3 A2, A5); **S** = story name (Gate 3 A3); **R** = kept, put to Rachel (Gate 3 A4, G3; XQ-66) |
| `maker` | PENDING:G23 where `source` includes Store; NONE otherwise |
| `owner_gate` | 13 |
| `xg_rows` | XG-092; XG-087, plus any the row adds |
| `idea_refs` | SB-001; SB-004; SB-008, plus any the row adds |
| `era_1` | World (the story's grounded weapons; XG-092. No sandbox system runs, Gate 8 A2) |
| `era_2` | **S** = D1 at Stranger (Gate 5 T5; XG-092); **F** = D1 at Friend of the House (Gate 5 T5 rare stock; Gate 10 E4, XF-572); **O** = Found: the Odd Shelf's back shelf, after all eight Curio contracts (SB-076) |
| `use_door`, `doc04_row` | NONE |
| `source` | Store; Drop (gang NPCs carry and drop melee) |
| `store` | **AC** = PENDING:G23 (an arms counter: Gate 23 names the counters); **SH** = Shisa Martial Supply (C.10; Gate 3 E2, cleared); **OS** = the Odd Shelf (SB-076's curio dealer; site and name screen at Gate 23) |
| `sold_where`, `web_markup`, `delivery` | Both; PENDING:G92; Hand (counter), Base (web orders, ED-132). Odd Shelf rows: Counter; NONE; Hand |
| `price_ref` | Gate 13 melee ladder at the card grade (A1; ED-290), inside F080 |
| `cash`; `resale` | Any cash; Fence ladder (used); Store-new 70% (Gate 4 I1) |
| `rarity` | By card grade (A1's Rarity column), unless the row says otherwise |
| `status`, `notes` | Draft; NONE |
| `game`, `slot`, `grade`, `rating_points`, `spread`, `trick` | NONE; NONE; G0; NONE; NONE; NONE |
| `combat_stats` | card=Gn; lean=(Power, Pace or Even); parry and tempo = the family's (A3); more=PENDING:G27 |
| `applies_to`, `max_condition` | NONE; 100 |
| `wear_per_use`, `repair`, `max_loss_per_repair` | 1% per fight (Gate 13's figure; no Gate 6 D slot holds melee, ED-299); Store; Bay; 3 |
| `consumable`, `upkeep`, `provenance` | No; NONE; Yes (SB-004) |
| `ext` | family_class; reach_class; period; action (in the table); calibre_class=NONE; mk_stage=NONE; obtained_how=NONE; certification=NONE; rumour_chain=NONE; curse=NONE; relocation=NONE |

Columns below: **ID**; **Line**; **Name**; **NC** (name_check); **Era 2**; **Store**; **Price** (card grade); **Tier**; **Lean**; **mlpr** (max_loss_per_repair); **Carry**; **ext** (family_class / reach / period / action); **Art brief**.

### C2. Primitive, knives, hand weapons and short swords

| ID | Line | Name | NC | Era 2 | Store | Price | Tier | Lean | mlpr | Carry | ext | Art brief |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| WPN.MEL.0001 | — | Knapped flint knife | K | S | AC | $75 (G1) | 0 | Pace | 5 | Light; pocket | knives and daggers / short / Stone Age / cut | Grey flint blade lashed to an antler grip |
| WPN.MEL.0002 | — | Hafted stone axe | K | S | AC | $90 (G1) | 0 | Power | 5 | Medium; belt | primitive / medium / Stone Age / hack | Ground stone head bound in rawhide |
| WPN.MEL.0003 | — | Fire-hardened wooden club | K | S | AC | $80 (G1) | 0 | Even | 4 | Medium; belt | primitive / medium / Stone Age / crush | Knotted root club, blackened tip |
| WPN.MEL.0004 | — | Folding lock-knife | K | S | AC | $80 (G1) | 0 | Pace | 3 | Light; pocket | knives and daggers / short / modern / cut | Plain steel folder, worn wood scales |
| WPN.MEL.0005 | — | Heavy butcher's cleaver | K | S | AC | $90 (G1) | 0 | Power | 3 | Light; belt | knives and daggers / short / modern / hack | Square cleaver, nicked edge, tape grip |
| WPN.MEL.0006 | — | Fixed-blade utility knife | K | S | AC | $100 (G1) | 0 | Even | 3 | Light; belt | knives and daggers / short / modern / thrust | Drop-point blade in a canvas sheath |
| WPN.MEL.0007 | — | Clip-point fighting knife | K | S | AC | $800 (G2) | 0 | Even | 3 | Light; belt | knives and daggers / short / 19th century / cut | Long clip-point blade, brass guard |
| WPN.MEL.0008 | — | Kukri | P | S | AC | $800 (G2) | 0 | Power | 3 | Light; belt | knives and daggers / short / traditional / cut | Forward-bent blade, horn handle |
| WPN.MEL.0009 | — | Kris | P | S | AC | $5,000 (G3) | 0 | Even | 3 | Light; belt | knives and daggers / short / traditional / thrust | Wavy pattern-welded blade, carved hilt |
| WPN.MEL.0010 | — | Tanto | P | S | SH | $5,000 (G3) | 0 | Pace | 3 | Light; belt | knives and daggers / short / traditional / thrust | Short straight blade, lacquered scabbard |
| WPN.MEL.0011 | — | Brass knuckle-duster | K | S | AC | $80 (G1) | 0 | Even | 3 | Light; pocket | hand weapons / hand / modern / crush | Four-ring brass knuckles |
| WPN.MEL.0012 | — | Spiked knuckle-duster | K | S | AC | $800 (G2) | 0 | Power | 3 | Light; pocket | hand weapons / hand / modern / crush | Blackened steel knuckles with short studs |
| WPN.MEL.0013 | — | Katar | P | S | SH | $5,000 (G3) | 0 | Power | 3 | Light; belt | hand weapons / hand / traditional / thrust | H-grip punch-blade, chased steel |
| WPN.MEL.0014 | — | Gladius-pattern short sword | P | S | AC | $800 (G2) | 0 | Even | 3 | Medium; belt | short swords / short / Classical / thrust | Broad leaf point, bone grip, ball pommel |

Row extras (version 3): **0001 to 0003** `source` Store; Drop; Craft (SB-001: free to make from stone and wood; the crafted copy is this row, made at any bench, Gate 24's, SB-003). **0005** `xg_rows` XG-092; XG-087; XG-115; `doc04_row` 97 (GDD p7's cleaver brawls, a grounded gimmick).

### C3. Swords

| ID | Line | Name | NC | Era 2 | Store | Price | Tier | Lean | mlpr | Carry | ext | Art brief |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| WPN.MEL.0015 | — | Eighteen-inch machete | K | S | AC | $100 (G1) | 0 | Even | 3 | Medium; belt | swords / medium / modern / cut | Black field machete, rubber grip |
| WPN.MEL.0016 | — | Arming sword | P | S | AC | $800 (G2) | 0 | Even | 3 | Medium; belt | swords / medium / Medieval / cut | Straight double edge, cross guard |
| WPN.MEL.0017 | — | Dao | P | S | SH | $800 (G2) | 0 | Power | 3 | Medium; belt | swords / medium / traditional / cut | Broad single-edged sabre, red tassel |
| WPN.MEL.0018 | — | Scimitar | P | S | AC | $800 (G2) | 0 | Pace | 3 | Medium; belt | swords / medium / traditional / cut | Deep-curved blade, brass hilt |
| WPN.MEL.0019 | 0016 | Arming sword | P | S | AC | $5,000 (G3) | 0 | Even | 3 | Medium; belt | swords / medium / Medieval / cut | As 0016, better steel, leather-wrapped grip |
| WPN.MEL.0020 | 0016 | Arming sword, tempered | K | S | AC | $5,750 (G3) | 0 | Even | 1 | Medium; belt | swords / medium / Medieval / cut | As 0019, a smith's temper line on the blade |
| WPN.MEL.0021 | — | Khopesh | P | S | AC | $5,000 (G3) | 0 | Power | 3 | Medium; belt | swords / medium / Ancient / cut | Bronze sickle-sword, hooked blade |
| WPN.MEL.0022 | — | Katana | P | S | SH | $5,000 (G3) | 0 | Pace | 3 | Medium; back sling | swords / medium / traditional / cut | Curved blade, black cord-wrapped grip |
| WPN.MEL.0023 | 0022 | Katana | P | F | SH | $40,000 (G4) | 1 | Pace | 3 | Medium; back sling | swords / medium / traditional / cut | Folded steel, visible temper line |
| WPN.MEL.0024 | 0022 | Katana | P | F | SH | $160,000 (G5) | 2 | Even | 2 | Medium; back sling | swords / medium / traditional / cut | Master-polished, ray-skin under silk wrap |
| WPN.MEL.0025 | 0022 | Katana, sheath-draw | K | F | SH | $195,000 (G5) | 2 | Even | 2 | Medium; back sling | swords / medium / traditional / cut | As 0024, a lacquered quick-draw scabbard |
| WPN.MEL.0026 | — | Longsword | P | F | AC | $40,000 (G4) | 1 | Power | 3 | Heavy; back sling | swords / medium / Medieval / cut | Hand-and-a-half grip, long cross guard |
| WPN.MEL.0027 | 0016 | Arming sword, master-forged | K | F | AC | $160,000 (G5) | 2 | Power | 2 | Medium; belt | swords / medium / Medieval / cut | Pattern-welded blade, gilt pommel |
| WPN.MEL.0028 | — | Jian | P | S | SH | $5,000 (G3) | 0 | Even | 3 | Medium; belt | swords / medium / traditional / thrust | Slim straight double edge, jade pommel |
| WPN.MEL.0029 | — | Rapier | P | S | AC | $5,000 (G3) | 0 | Pace | 3 | Medium; belt | swords / medium / Renaissance / thrust | Swept-hilt thrusting blade |
| WPN.MEL.0068 | — | Talwar | P | S | AC | $900 (G2) | 0 | Even | 2 | Medium; belt | swords / medium / traditional / cut | Curved blade, disc-pommel hilt, knuckle bow |
| WPN.MEL.0069 | — | Kampilan | P | S | AC | $5,600 (G3) | 0 | Power | 2 | Medium; belt | swords / medium / traditional / cut | Long single edge flaring to a forked tip, carved hilt |
| WPN.MEL.0070 | — | Takouba | P | S | AC | $900 (G2) | 0 | Pace | 2 | Medium; belt | swords / medium / traditional / cut | Straight broad blade, leather-bound cross hilt, tooled scabbard |
| WPN.MEL.0071 | — | Cutlass | P | S | AC | $100 (G1) | 0 | Power | 3 | Medium; belt | swords / medium / 18th century / cut | Short broad sabre, iron cup guard |
| WPN.MEL.0074 | — | Cavalry sabre | P | S | AC | $5,400 (G3) | 0 | Even | 2 | Medium; belt | swords / medium / 19th century / cut | Curved trooper's sabre, steel three-bar guard |
| WPN.MEL.0075 | — | Two-handed great sword | P | S | AC | $5,000 (G3) | 0 | Power | 3 | Heavy; back sling | swords / long / Renaissance / cut | Six-foot blade, side rings, leather-wrapped ricasso |

Row extras: **0025** `trick` = Sheath draw: the first light attack drawn from the sheath in a fight cannot be parried; once per fight. Worth at most 1 point where a game admits it (C.6); no C.8 game does (no slot). Priced above every trick-free G5 medium cut row ($160k).

### C4. Axes, clubs, maces and hammers

| ID | Line | Name | NC | Era 2 | Store | Price | Tier | Lean | mlpr | Carry | ext | Art brief |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| WPN.MEL.0030 | — | Kopis | P | S | AC | $800 (G2) | 0 | Pace | 3 | Medium; belt | axes / medium / Classical / hack | Forward-curved chopping blade |
| WPN.MEL.0031 | — | Bearded axe | K | S | AC | $800 (G2) | 0 | Power | 3 | Medium; belt | axes / medium / early Medieval / hack | Long-hooked axe head on an ash haft |
| WPN.MEL.0032 | — | Double-bit battle axe | K | S | AC | $5,000 (G3) | 0 | Even | 2 | Heavy; back sling | axes / medium / Medieval / hack | Twin crescent heads, iron langets |
| WPN.MEL.0033 | — | Ash baseball bat | K | S | AC | $100 (G1) | 0 | Even | 3 | Medium; belt | clubs and bats / medium / modern / crush | Pale ash bat, taped handle |
| WPN.MEL.0034 | — | Aluminium baseball bat | K | S | AC | $100 (G1) | 0 | Pace | 3 | Medium; belt | clubs and bats / medium / modern / crush | Dented alloy bat, chipped paint |
| WPN.MEL.0035 | — | Blackthorn cudgel | K | S | AC | $800 (G2) | 0 | Pace | 3 | Medium; belt | clubs and bats / medium / traditional / crush | Knobbed walking-stick club |
| WPN.MEL.0036 | — | Tetsubo | P | S | SH | $5,000 (G3) | 0 | Power | 3 | Heavy; back sling | clubs and bats / medium / traditional / crush | Iron-studded oak club |
| WPN.MEL.0037 | — | Flanged mace | K | S | AC | $5,000 (G3) | 0 | Even | 3 | Medium; belt | maces and hammers / medium / Medieval / crush | Six-flanged steel head |
| WPN.MEL.0038 | — | Morning star | P | F | AC | $40,000 (G4) | 1 | Power | 3 | Heavy; belt | maces and hammers / medium / Medieval / crush | Spiked ball on a stout shaft |
| WPN.MEL.0039 | — | Horseman's war hammer | K | F | AC | $40,000 (G4) | 1 | Even | 3 | Medium; belt | maces and hammers / medium / Medieval / crush | Hammer face with a back spike |
| WPN.MEL.0040 | — | Ball-and-chain flail | K | F | AC | $40,000 (G4) | 1 | Pace | 3 | Heavy; belt | maces and hammers / medium / Medieval / crush | Spiked ball on a short chain |

### C5. Polearms and staves

| ID | Line | Name | NC | Era 2 | Store | Price | Tier | Lean | mlpr | Carry | ext | Art brief |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| WPN.MEL.0041 | — | Bo staff | P | S | SH | $100 (G1) | 0 | Even | 3 | Heavy; back sling | polearms and staves / long / traditional / crush | Six-foot hardwood staff |
| WPN.MEL.0042 | — | Leaf-blade spear | K | S | AC | $800 (G2) | 0 | Even | 3 | Heavy; back sling | polearms and staves / long / Classical / thrust | Bronze leaf head, butt spike |
| WPN.MEL.0043 | — | Steel boar spear | K | S | AC | $5,000 (G3) | 0 | Even | 3 | Heavy; back sling | polearms and staves / long / Renaissance / thrust | Broad head with a cross bar |
| WPN.MEL.0044 | — | Halberd | P | S | AC | $5,000 (G3) | 0 | Even | 3 | Heavy; back sling | polearms and staves / long / late Medieval / hack | Axe, spike and hook on a long haft |
| WPN.MEL.0045 | — | Glaive | P | S | AC | $5,000 (G3) | 0 | Pace | 3 | Heavy; back sling | polearms and staves / long / Medieval / cut | Single-edged blade on a pole |
| WPN.MEL.0046 | — | Naginata | P | S | SH | $5,000 (G3) | 0 | Even | 3 | Heavy; back sling | polearms and staves / long / traditional / cut | Curved blade, lacquered haft |
| WPN.MEL.0047 | — | Guandao | P | F | SH | $40,000 (G4) | 1 | Even | 3 | Heavy; back sling | polearms and staves / long / traditional / cut | Heavy crescent blade, dragon-head socket |
| WPN.MEL.0048 | — | Nodachi | P | F | SH | $40,000 (G4) | 1 | Power | 3 | Heavy; back sling | swords / long / traditional / cut | Very long curved field sword |
| WPN.MEL.0049 | — | Poleaxe | P | F | AC | $160,000 (G5) | 2 | Even | 2 | Heavy; back sling | polearms and staves / long / late Medieval / crush | Hammer, spike and top spear, steel langets |

### C6. Chain and flexible (the whip reach), with SB-076's curios

| ID | Line | Name | NC | Era 2 | Store | Price | Tier | Lean | mlpr | Carry | ext | Art brief |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| WPN.MEL.0050 | — | Braided bullwhip | K | S | AC | $100 (G1) | 0 | Even | 3 | Light; belt, coiled | chain and flexible / whip / 19th century / wrap | Ten-foot braided leather whip |
| WPN.MEL.0051 | — | Steel chain whip | K | S | SH | $800 (G2) | 0 | Power | 3 | Light; belt, coiled | chain and flexible / whip / traditional / wrap | Jointed steel rods, dart tip |
| WPN.MEL.0052 | — | Urumi | P | S | SH | $5,000 (G3) | 0 | Even | 3 | Light; belt, coiled | chain and flexible / whip / traditional / cut | Flexible ribbon blade, coiled at the belt |
| WPN.MEL.0053 | 0052 | Urumi | P | F | SH | $40,000 (G4) | 1 | Pace | 3 | Light; belt, coiled | chain and flexible / whip / traditional / cut | Twin-ribbon urumi, silver-chased hilt |
| WPN.MEL.0054 | — | Kusarigama | P | S | SH | $5,000 (G3) | 0 | Pace | 3 | Light; belt, coiled | chain and flexible / whip / traditional / cut | Sickle on a weighted chain |
| WPN.MEL.0055 | 0050 | Bullwhip, curio | K | O | OS | $40,000 (G4) | 1 | Power | 2 | Light; belt, coiled | chain and flexible / whip / 19th century / wrap | Old drover's whip, shot-loaded handle |
| WPN.MEL.0056 | 0050 | Bullwhip, curio, disarming | K | O | OS | $46,000 (G4) | 1 | Power | 2 | Light; belt, coiled | chain and flexible / whip / 19th century / wrap | As 0055, a brass-knotted cracker |
| WPN.MEL.0057 | 0054 | Kusarigama, curio, snaring | K | O | OS | $46,500 (G4) | 1 | Power | 3 | Light; belt, coiled | chain and flexible / whip / traditional / cut | Blackened sickle, old chain |

Row extras: **0055 to 0057** add SB-076 to `idea_refs`, `source` Store (Odd Shelf only), `rarity` Rare and `notes` "Back-shelf curio (SB-076): a lean no store row of its group carries (store whip-wrap rows are Even and Power below G4, and no store G4 whip-wrap row exists; the store G4 whip-cut row 0053 is Pace), inside Gate 6 G's half-share (critic B's Fix)". **0056** `trick` = Disarm: one heavy at whip reach per fight takes a one-handed weapon from an adult opponent's hand; worth at most 2 points where a game admits it. Priced above the trick-free 0055 inside G4's band (critic C's Fix). **0057** `trick` = Snare (SB-076's one mechanic for the chain family, critic C's Fix): the chain wraps an adult opponent's weapon arm for one exchange, once per fight; worth at most 1 point where a game admits it. Priced above every trick-free G4 whip cut row (the urumi 0053, $40k), inside the band; against 0053 it differs in lean and the trick, with the same durability (version 3; a1 R-1 and M-9).

### C7. Martial-arts weapons and shields

| ID | Line | Name | NC | Era 2 | Store | Price | Tier | Lean | mlpr | Carry | ext | Art brief |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| WPN.MEL.0058 | — | Rattan escrima sticks, pair | P | S | SH | $100 (G1) | 0 | Pace | 3 | Light; belt | martial-arts weapons / short / traditional / crush | Two scorched rattan sticks |
| WPN.MEL.0059 | — | Tonfa, pair | P | S | SH | $800 (G2) | 0 | Even | 3 | Light; belt | martial-arts weapons / short / traditional / crush | Side-handled oak batons |
| WPN.MEL.0060 | — | Kama | P | S | SH | $800 (G2) | 0 | Pace | 3 | Light; belt | martial-arts weapons / short / traditional / cut | Short sickle, wrapped grip |
| WPN.MEL.0061 | — | Butterfly swords, pair | K | S | SH | $5,000 (G3) | 0 | Even | 3 | Medium; belt | martial-arts weapons / short / traditional / cut | Twin broad short blades in one scabbard |
| WPN.MEL.0062 | — | Hook swords, pair | K | F | SH | $47,000 (G4) | 1 | Pace | 3 | Medium; back sling | swords / medium / traditional / cut | Twin hooked blades with crescent guards |
| WPN.MEL.0063 | — | Steel buckler | K | S | AC | $100 (G1) | 0 | Pace | 3 | Light; belt | shields / short / Medieval / guard | Fist-sized round steel shield |
| WPN.MEL.0064 | — | Bronze-faced round shield | K | S | AC | $800 (G2) | 0 | Even | 3 | Medium; back sling | shields / short / Classical / guard | Wide bronze-faced wooden shield |

Row extras: **0062** `trick` = Link: hook the two blades together to catch an adult opponent's guard and pull it open, once per fight (it changes no reach, ED-292); worth at most 1 point where a game admits it. Priced above every trick-free G4 medium cut row ($40k); against the katana 0023 (Pace, $40k) it differs only in the trick and its looks.

### C8. The GDD's named melee

| ID | Name | NC | Field values that differ from C1 |
| --- | --- | --- | --- |
| WPN.MEL.0065 | Crow-arang | R | `maker` NONE; `xg_rows` XG-069; XG-092; `era_1` Nothing (XG-069); `era_2` Found: with Tier 6 (XG-069; Gate 8 C, B3); `doc04_row` 143; `source` Find (a spent blade left in a wall after a Dark Stalker pursuit, Gate 45); `store` NONE; `sold_where` None; `web_markup`, `delivery` NONE; `price` Not sold (resale only); `price_ref` NONE (Gate 4 I1 fence ladder on resale); `resale` Fence ladder; `rarity` Rare; `art_brief` A razor crow-wing blade, matte black; `notes` The Dark Stalker's kit is Gates 45 and 21's (XG-069); this row files the one piece the player can hold (ED-297). Working name if Rachel rules against the name: "razor crow-blade"; `tier` 0; `combat_stats` card=G3; lean=Pace; more=PENDING:G27; `mlpr` 2; `carry` Light; belt; `ext` family_class=knives and daggers; reach_class=short; period=Era 2; action=cut. It can be thrown; Gate 14 links the thrown handling (Gate 10 E1: filed in MEL, the family A2 names first) |
| WPN.MEL.0066 | Sharpened prop broadsword | K | `maker` NONE; `xg_rows` XG-115; XG-092; `era_2` D1: taken from LARPers (XG-115: grounded gimmicks Day 1); `doc04_row` 97 (the LARPers are row 87); `source` Drop; Find; `store` NONE; `sold_where` None; `web_markup`, `delivery` NONE; `price` Not sold; `price_ref` NONE (fence value $110, inside G1's band); `rarity` Uncommon; `art_brief` A costume broadsword ground to a real edge, foam peeling off the grip; `notes` GDD p9 ("park cosplayers with sharpened prop broadswords"); whether the LARPers trade them is XQ-67; `tier` 0; `combat_stats` card=G1; lean=Power; `wear_per_use` 1.5% per fight; `mlpr` 5; `carry` Medium; belt; `ext` swords / medium / modern / cut |
| WPN.MEL.0067 | Cast-Iron Skillet | S | `maker` NONE; `xg_rows` XG-065; `idea_refs` SB-008; `era_1` Nothing (XG-065); `era_2` Found: Citizen Strike's first door (XG-065); `doc04_row` 123; `source` Reward (the Granny tier's free kit, F039's $100k buy-in); `store` NONE; `sold_where` None; `web_markup`, `delivery` NONE; `price` Not cash (inside the $100k Granny tier); `price_ref` F039; `cash` NONE (the buy-in is F039's, clean only); `resale` Never sold; `rarity` Common; `art_brief` A heavy black skillet, a granny's oven-mitt on the handle; `notes` Issued per match and handed back. Ordinary skillets are Gate 19's props (SB-008); `game` CSK; `trick` Part of the Granny draft's one trick (Gate 6 C.6, the draft's; Gate 71 sets its worth); `tier` 0; `combat_stats` card=G1; lean=Power; `max_condition`, `wear_per_use`, `repair`, `mlpr` NONE (cast iron does not wear); `provenance` No; `carry` Light; belt; `ext` clubs and bats / short / modern / crush |
| WPN.MEL.0076 | Blood-Seasoned Skillet | S | `maker` NONE; `xg_rows` XG-065; `idea_refs` SB-004; SB-008; `era_1` Nothing (XG-065); `era_2` Found: Citizen Strike, by beating Gill Bates (XG-065); `doc04_row` 123; `source` Win (F062: the shot that takes Gill Bates's table pot unlocks it, with the Golden Flintlock, Gate 14 WPN.BOW.0089); `store` NONE; `sold_where` None; `web_markup`, `delivery` NONE; `price` Not cash (F062; Gate 4 I14, a no-cash prize); `price_ref` F062; `cash` NONE; `resale` Never sold; `rarity` Unique; `art_brief` The granny's black skillet, its cooking side stained dark, Gill Bates's table baize tied round the handle; `notes` GDD s8 ("unlocks the Golden Flintlock & Blood-Seasoned Skillet"). Kept for good, unlike 0067, which is issued per match. Carried like any weapon (Gate 9 A2), not bound to a base under Gate 4 I14; one per world (Unique), as Gate 14's Golden Flintlock (XQ-72, XQ-70); `game` CSK; `trick` The skillet parry, kept: the same Granny-draft trick as 0067, carried as the one trick in any Citizen Strike street bracket. This extends Gate 6 C.6's draft-only scope, as ED-306 does for Gate 14's Golden Flintlock, and keeps C.6's bounds (one trick per competitor, once per match, one named target, a counter); logged for Gate 71 (ED-317). Outside Citizen Strike it is worth at most Gate 6's 2 points; `tier` 0; `combat_stats` card=G1; lean=Power; more=PENDING:G27; `max_condition` 100; `wear_per_use` 1% per fight outside Citizen Strike (0% inside it, as 0067); `repair` Store; Bay; `mlpr` 3; `provenance` Yes, starting at his table (SB-004); `carry` Light; belt; `ext` clubs and bats / short / modern / crush |

### C9. The duelling society's sabres (MI-181)

MI-181 (The Seconds, adopted, Yes, Yes, Yes) names "a sabre (stats are the sandbox's)" among the society's rewards; Gate 2 D field 15 puts "the pistols and sabres" in Gates 15 and 13 and names two kits: "the society's plain loaned pair and sabre" and "the best a holder of that rank may bring (balanced sabre ...)". Gate 8 B rules that fighting a duel is Era 2 (A6; ED-156). So two rows, both never sold:

| ID | Name | NC | Field values that differ from C1 |
| --- | --- | --- | --- |
| WPN.MEL.0072 | The society's loaned duelling sabre | K | `xg_rows` XG-092; `idea_refs` SB-004; SB-008; MI-181; `era_1` Nothing (fighting is Era 2: Gate 8 B, MI-181 row; watching, betting and acting as a second carry no weapon); `era_2` Found: the duelling society (Gate 70) lends it for each duel; `source` Reward; `store` NONE; `sold_where` None; `web_markup`, `delivery` NONE; `price` Not sold; `price_ref` NONE; `resale` Never sold; `rarity` Common; `art_brief` A plain steel duelling sabre, a white-edged tag on the guard; `notes` Lent for each duel and handed back to the society's second after the bout, so the player never keeps it. Gate 2 D field 15's "plain loaned ... sabre": the baseline of the society's in-rank kit gap. The era split rests on Gate 8's MI-181 ruling, which XQ-43 still puts to the story thread; in Era 1 the society lends no sabre to the player; `tier` 0; `combat_stats` card=G2; lean=Even; more=PENDING:G27; `provenance` No (loan); `carry` Medium; belt; `ext` swords / medium / 19th century / cut |
| WPN.MEL.0073 | The society's honour sabre | K | `xg_rows` XG-092; `idea_refs` SB-004; SB-008; MI-181; `era_1` Nothing (as 0072; XQ-43); `era_2` Found: won from the duelling society at its Champion rank (Gate 2 D field 11; Gate 70 sets the rank); `source` Win; carried like any weapon (Gate 9 A2), not bound to a base under Gate 4 I14; `store` NONE; `sold_where` None; `web_markup`, `delivery` NONE; `price` Not cash (a no-cash prize, Gate 4 I14); `price_ref` NONE; `resale` Never sold; `rarity` Unique; `art_brief` A balanced sabre, its blade etched with the society's roll of honour, your name added last; `notes` Gate 2 D field 15's "balanced sabre". In a society duel, kit counts by the society's own rank (Gate 2 D field 15: the whole in-rank kit gap is 8% less sway and 5% more parry, about +8 points of win chance, below the skills' +17; Gate 70 tunes it), so the honour sabre's card grade applies in street fights only; `tier` 0; `combat_stats` card=G3; lean=Even; more=PENDING:G27; `provenance` Yes, starting at the society's roll (SB-004); `carry` Medium; belt; `ext` swords / medium / 19th century / cut |

**MI-181's Fix lines, carried.** Critic A (rename the black-bordered calling cards, a term C.4 uses): no row names a calling card; Gate 2 D's "white-edged card" is used on 0072's tag. Critic B (weapon stats are the sandbox's; not MI-041's katana duels or SB-025): the stats are this gate's card grades; the society's sabres are not MI-041's katanas, and no row links to SB-025's racing duels. Critic C (duel rules and weapon stats are the sandbox's; keep the grounds apart from MI-041's katana courtyard, row 71): the rows set stats only; duel rules and grounds stay Gate 70's, and no row is found at MI-041's courtyard. The canon check (adults only; grounds never seal sites; not C.4's feuds): the society lends and awards to adult duellists only (R-8; section E), and no row's `source` touches a seal site.

**Row count:** 76 (0001 to 0076). Serials 0077 to 0999 stay free in this gate's block.

---

## D. Price-band choice check (K3)

Groups are reach class and action (A2). Under ED-316, Gate 6 G's two rules run **inside one family** of a group (D1), and where two families share a group, D2 shows that neither family's fixed facts dominate the other's. "Better" names what the cheaper or same-price row does that the other does not.

### D1. One family, one group

| Band | Rows of one family, group and price: differ only in lean | Dearer rows of one family and group: what they buy | What the cheaper or same-price alternatives do better |
| --- | --- | --- | --- |
| **G1 ($75 to $124)** | Medium crush $100 (clubs): bat 0033 Even, bat 0034 Pace. Medium cut $100 (swords): machete 0015 Even, cutlass 0071 Power. Every other G1 family group has one row at each price | Short cut (knives): flint 0001 $75 → lock-knife 0004 $80 (both Pace, both pocket) buys durability only (mlpr 5 → 3). Medium crush: club 0003 (primitive, $80) → bat 0033 (clubs, $100), two families with the same facts (Tight, ×1.0, belt): the dearer row buys durability only (mlpr 4 → 3) | Flint knife and club are cheapest and free to craft. The cleaver 0005 (short hack) chips guard for $90. The knuckle-duster 0011 wins inside every reach. The bo staff 0041 keeps a G1 knife out at long reach. The bullwhip 0050 strikes first from furthest. The buckler 0063 has the wide parry no G1 blade has |
| **G2 ($600 to $999)** | Medium cut $800 (swords): arming 0016 Even, dao 0017 Power, scimitar 0018 Pace. Short cut $800 (knives): clip-point 0007 Even, kukri 0008 Power. Medium hack $800 (axes): kopis 0030 Pace, axe 0031 Power | Medium cut $900 (swords): talwar 0068 (Even) over arming sword 0016, takouba 0070 (Pace) over scimitar 0018: durability only (mlpr 3 → 2); the two $900 rows differ in lean | The spiked knuckles 0012 pocket and pass a casual look. The gladius 0014 and tonfa 0059 win inside a sword's reach. The spear 0042 outreaches every G2 sword. The chain whip 0051 strikes first. The round shield 0064 turns blows. The cudgel 0035 crushes guards where swords cut |
| **G3 ($3,750 to $6,249)** | Medium cut $5,000 (swords): arming 0019 Even, khopesh 0021 Power, katana 0022 Pace. Short thrust $5,000 (knives): kris 0009 Even, tanto 0010 Pace. Medium thrust (swords): jian 0028 Even, rapier 0029 Pace. Long cut (polearms): naginata 0046 Even, glaive 0045 Pace. Whip cut (chain): urumi 0052 Even, kusarigama 0054 Pace | Medium cut, Even (swords): arming 0019 $5,000 (mlpr 3) → cavalry sabre 0074 $5,400 (mlpr 2) → tempered arming sword 0020 $5,750 (mlpr 1): durability only, a step each. Medium cut, Power (swords): kampilan 0069 $5,600 over khopesh 0021: durability only (mlpr 3 → 2). The great sword 0075 (long cut) is the only swords row of its group at G3 | The katar 0013 wins inside a sword. Butterfly swords 0061 are paired and quick. The battle axe 0032 chips guard. The halberd 0044 and boar spear 0043 hold a doorway. The urumi strikes from whip reach. The cheaper G2 rows carry on the belt and cost a sixth |
| **G4 ($30,000 to $49,999)** | Medium cut $40,000 (swords): katana 0023 Pace, longsword 0026 Power. Medium crush $40,000 (maces and hammers): war hammer 0039 Even, morning star 0038 Power, flail 0040 Pace. Whip-wrap curio 0055 Power and whip-cut urumi 0053 Pace each stand alone at $40k | Hook swords 0062 $47,000: a trick (Link), against katana 0023's same Pace lean. Disarming whip 0056 $46,000: a trick (Disarm), against 0055. Snaring kusarigama curio 0057 $46,500: a trick (Snare), above the urumi 0053 ($40k), the only trick-free G4 whip cut row; same durability (mlpr 3) | G3 rows cost an eighth and lose only card share. The hammer and the flail break armour (one family: Tight parry, ×1.2); the long cuts keep a swordsman out; the curio whips strike first |
| **G5 ($120,000 to $199,999)** | Medium cut $160,000 (swords): katana 0024 Even, arming sword 0027 Power. Long crush: poleaxe 0049 alone | Sheath-draw katana 0025 $195,000: a trick | The poleaxe outreaches both swords and breaks armour. G4 rows cost a quarter. The dearest row buys one bounded trick, never more points |

### D2. Two families in one group (ED-316)

Every group in which two families meet, at one price or across prices, with the family facts from A3 (parry window, tempo, carry, trait). Each side wins on one fact and gives up another, so neither family dominates.

| Group (rows) | Family X wins | Family Y wins | Each gives up |
| --- | --- | --- | --- |
| Short cut: knives (0001, 0004, 0007, 0008) and martial-arts (kama 0060, butterfly swords 0061) | Knives: tempo ×0.7; the folders pocket | Martial arts: Mid parry against Tight; paired combos | Knives a tight parry; martial arts tempo (×0.8) and the pocket |
| Short thrust: knives (0006, 0009, 0010) and short swords (gladius 0014) | Knives: tempo ×0.7; light belt carry | Short swords: Mid parry | Knives the parry; the gladius tempo (×0.85) and a medium carry |
| Medium hack: primitive (stone axe 0002) and axes (0030 to 0032) | Primitive: tempo ×1.0; free to craft | Axes: each heavy chips guard; better durability | Primitive the guard chip and durability (mlpr 5); axes tempo (×1.1) |
| Medium crush: primitive (club 0003) and clubs (0033 to 0035) | Same facts (Tight, ×1.0, belt) | Same facts | The club is free and fragile (mlpr 4); the bats buy durability only (D1) |
| Medium crush: clubs (0033 to 0036) and maces and hammers (0037 to 0040) | Clubs: tempo ×1.0 | Maces: armour-breaking; the belt for 0037 to 0040 where the tetsubo 0036 takes the back sling | Clubs the armour break; maces tempo (×1.2). At G3 $5,000, the tetsubo 0036 (Power) and mace 0037 (Even): the tetsubo is faster but costs the long-gun place |
| Long cut: swords (nodachi 0048, great sword 0075) and polearms (glaive 0045, naginata 0046, guandao 0047) | Swords: tempo ×1.0 | Polearms: Wide parry; they hold a doorway | Swords the wide parry; polearms tempo (×1.8). At G3 $5,000 the great sword (Power) meets the naginata (Even) and glaive (Pace); at G4 $40,000 the nodachi (Power) meets the guandao (Even) |
| Short crush: martial-arts (escrima 0058, tonfa 0059) and clubs (skillets 0067, 0076) | Martial arts: Mid parry, ×0.8 | The skillets carry their draft trick | The skillets are never sold, so they are no counter choice; their worth is the trick, bounded by Gate 6 C.6 (ED-298, ED-317) |

**Checks run on the tables above:** every price sits in its grade's band; tier matches the band; inside each family of a group (D1), no two rows at one price differ in anything but lean or looks, and every dearer row differs only in durability or one trick, each trick row above every trick-free row of its group and grade; where families share a group (D2), each wins on one fixed fact and gives up another; mlpr is 1 to 5; wear is 0.5% to 1.5% per fight (1% ±50%); no row has rating points. Version 2's rows were checked the same way. The never-sold rows (0065 to 0067, 0072, 0073, 0076) have no price and so no band: none is a choice at a counter, and each is held to its card grade's power, never above G3.

---

## E. The Troop 66 rule (acceptance 6)

Acceptance 6 reads: "Troop 66's arms are never offered to the player (this program's rule, from D-61's 'you cannot … partner with them'; how armed the troop is stays open under story D-59 and 19.4 row 77)." In melee terms:

1. **No row.** No row of WPN.MEL is a Troop 66 weapon, a copy of one or a "troop pattern" (Gate 10 E4; XG-036). Nothing in this catalogue says what the troop carries; that stays the story's (D-59; row 77; ruling 8). D-59's reading already gives the scouts bats: no scout's bat is ever offered, dropped, taken or sold, and no bat row here is a troop pattern (XQ-68 keeps the rest open).
2. **No source.** No row's `source` can be met through a scout: no Drop, Steal, Win or Reward from the troop. A melee weapon a scout holds (if the story gives one) never drops, is never taken, and never enters a store, a fence, the shadow web store, the Codex or the Odd Shelf.
3. **No use against a scout.** Under ED-011 a scout may be knocked down and always gets up unhurt. No melee hit on a scout scores harm, and the disarm trick (0056), the Link trick (0062) and the Snare trick (0057) work on adult opponents only. A foul on a scout puts the player on the troop's radar (D-60).
4. **No partnership.** No row is a gift, loan or reward from the troop (D-61; SB-075's "arms never change hands", taken here as this gate's rule, ED-294).
5. **R-8.** No row describes harm to a minor.

---

## F. Sources carried

| Source | Carried, changed or declined | How and why |
| --- | --- | --- |
| SB-001 The Armoury Codex (adopted; Fix: "tommy-pattern") | Carried, changed | Families 1 to 3's melee items are here (B); their projectiles go to Gate 14. Each `line` is one Codex page; a family's pages are its `family_class` rows, for the +5% recovery bonus (Codex rules Gate 28). The Fix touches Gate 16 only |
| SB-008 Steel Language (adopted) | Carried | Reach classes (A3; `reach_class`), parry windows and tempo per family. The grammar's timings to Gate 27; masters and moves to Gate 70; props to Gate 19; edges and weights to Gate 24. Dojos stay human; the troop's judo bracket untouched |
| SB-004 Patina (adopted) | Carried | `provenance` Yes on every weapon row but the issued skillet 0067 and the loaned sabre 0072 |
| SB-014 The Brood (adopted) | Carried as a limit | No nunchaku, no sai, no four-weapon set (ED-295). The Brood's own kusarigama and tetsubo are Gate 48's; this gate's 0036 and 0054 are generic store rows |
| SB-076 The Odd Shelf (adopted) | Carried, changed | Gate 13 holds the whip and chain families: store rows 0050 to 0054 and back-shelf G4 curios 0055 to 0057. Critic A's Fix (add air guns, flare guns, disguised guns) is not melee: passed to Gates 14, 15 and 19. Critic B's Fix (half-share spread; unique spreads only G5 unique kit) and critic C's Fix (a disarm is one trick, priced as one) are carried (C6). The Curio contracts are CON rows for Gate 46; the shelf's site is the map thread's, through Gate 23 |
| SB-063 The Street Card (declined) | Considered; declined | Not carried as a card of five keys. Its critics' Fixes taken as rules where they fit passed gates: reach fixed by class, never leaned (ED-292); durability bought only with price (Gate 6 G) |
| SB-064 Band Edges (declined) | Considered; declined | No Edge column. A cheap row's advantages are its reach, carry and concealment (A3; D), which are family facts, not purchasable qualities |
| SB-075 The House Rack (declined) | Considered; declined | No House Rack. Its Troop clause is restated as this gate's own rule (E, item 4) |
| XG-092 Every known weapon | Melee part done here, pending pass | Owners 13 to 19, 28. Gate 12 C to be marked under ED-226 by the logging step |
| XG-087 Section 9's weapons pass | Melee part done here, pending pass | Weapons 13 to 22 |
| XG-036 Troop 66's arsenal; XG-122 D-61 | Gate 13 part done (section E) | Gate 17 writes the gun's side; Gate 45 the troop's heat |
| XG-069 The Dark Stalker's kit | Changed | One row (0065) filed here because the roadmap names the Crow-arangs for Gate 13; the kit stays Gates 45 and 21's |
| XG-115 Factions' combat gimmicks | Partly carried | The LARPers' prop broadsword (0066) and the cleaver (0005; GDD p7's cleaver brawls) as grounded gimmicks; the rest is Gates 21, 66, 76's |
| XG-065 Citizen Strike | Partly carried | The issued skillet row (0067) and the won Blood-Seasoned Skillet (0076, F062); Gate 71 owns the draft |
| MI-181 The Seconds (adopted, map session 6) | Carried, with every Fix line | Gate 2's addendum lands it in 13 (with 70, 15, 27). The society's loaned sabre 0072 and honour sabre 0073 (C9), with the three critics' Fix lines and the canon check. Fighting is Era 2 (Gate 8 B; ED-156) |
| Other MI ideas | None land here | Gate 1 E lands no other MI idea in Gate 13 (version 1 missed MI-181, which Gate 2's addendum, line 416, lands here). MI-041 (duelling ground: 89, 27) and MI-075 (champions' kit: 25, 76) touch melee and are left to their gates |

---

## G. Decisions

| ID | Decision | Reason | Revisit |
| --- | --- | --- | --- |
| ED-290 | Melee ladder G1 to G5 at $100, $800, $5k, $40k, $160k, ±25%, the edge to the higher grade; G4 and G5 sit in F001's and F002's tier bands | ED-212: the catalogue gate states its ladder inside F080; no band crosses a tier edge | Gate 92 |
| ED-291 | `grade` G0 on every melee row; the open-world card grade G1 to G5 is `combat_stats` card=Gn with Gate 6 G's shares and half-share lean | Gate 10 B3: grade is a competition slot's; no slot holds melee (GP-01) | Gate 27 |
| ED-292 | Reach class and family handling are fixed per family; never leaned, bought or upgraded. Moves are never rated | GP-13; Gate 6 D.6; SB-063 critic B's Fix | Gate 27 |
| ED-293 | Gate 6 G's "slot" for melee is the pair of reach class and action | What Gate 27's grammar reads; keeps K3 checkable | Gate 28 |
| ED-294 | Section E's five-part Troop 66 rule | Acceptance 6; D-59 to D-61; ED-011 | Story thread (XQ-68) |
| ED-295 | No nunchaku, no sai, no bundled staff-and-twin-sword set in any catalogue row | SB-001's own text; XO-03; SB-014 | Rachel |
| ED-296 | The Odd Shelf's whip and chain curios are G4, Counter only, Found after all eight Curio contracts, with half-share leans no store row carries; one trick row priced as a trick | SB-076 with its three Fix lines | Gates 14, 19, 28 |
| ED-297 | The Crow-arang is a WPN.MEL row, Found only, never sold, with the name put to Rachel | Roadmap entry 13; Gate 10 E1 (the first family A2 names); Gate 3 G3 | Rachel (XQ-66) |
| ED-298 | The Cast-Iron Skillet row is the Granny draft's issued kit (G0, `game` CSK, part of the draft's one trick); everyday skillets are Gate 19's | Gate 6 C.6; GDD p23 | Gate 71 |
| ED-299 | Serial block WPN.MEL.0001 to 0999 claimed; melee wear is 1% per fight (±50% for a family), 1 to 5 mlpr | Gate 10 A1; no Gate 6 D figure for melee | Gate 27 |
| ED-310 | MI-181's sabres are two never-sold rows: the loaned duelling sabre (G2, per duel) and the honour sabre (G3, a Champion-rank Win); in society duels kit counts by Gate 2 D field 15's in-rank gap, not card grade | MI-181; Gate 2 D fields 11 and 15; Gate 8 B (fighting is Era 2) | Gate 70 |
| ED-311 | Swords of every tradition adds the talwar, kampilan, takouba, cutlass, cavalry sabre and great sword; B counts as swords only rows of the swords family | Roadmap entry 13 ("swords of every tradition"); a1 critic's R-2 | Gate 28 |
| ED-312 | The Blood-Seasoned Skillet is a kept prize row (Win, F062, never sold, unique), carrying the Granny-draft trick like Gate 14's Golden Flintlock | GDD s8; F062; Gate 14 0089 | Gate 71 |
| ED-316 | Melee reading of Gate 6 G: a family's parry window, tempo and trait, and a row's carry place, are fixed facts of the family and form, not bought by price. Gate 6 G's same-price and dearer-row rules run inside one family of a slot; where two families share a slot, no family's fixed facts may dominate another's (each wins one and gives up one; D2). A two-handed weapon or shield on the back sling takes the sling's one long-gun place (Gate 7 D) | a1 R-1; Gate 6 G; Gate 10 E2; ED-292, ED-293 | Gate 28 |
| ED-317 | The Blood-Seasoned Skillet's kept trick reaches every Citizen Strike street bracket, as ED-306 does for the Golden Flintlock, inside Gate 6 C.6's bounds; outside Citizen Strike it is worth at most 2 points, and it wears 1% per fight there | a1 M-16; Gate 6 C.6; ED-306 | Gate 71 |

## H. Questions

| ID | To | Question | Working assumption |
| --- | --- | --- | --- |
| XQ-66 | Rachel (through Gate 3 G3) | Keep the name "Crow-arang" in in-game text, or rename it? | Kept on Gate 1's reading of D-65 and D-66; "razor crow-blade" is ready |
| XQ-67 | Story thread | After L-02, do the LARPers survive as a group that carries or trades sharpened prop broadswords in Era 2? | Yes, as carried kit: the row is Drop and Find only, never sold |
| XQ-68 | Story thread | Beyond D-59's bats, does any Troop 66 scout carry another melee weapon in canon (row 77)? | Open. Section E holds either way: nothing a scout carries is ever offered |
| XQ-72 | Story thread; Gate 9 | Is the Blood-Seasoned Skillet one per world, as XQ-70 assumes for the Golden Flintlock that the same shot unlocks? The honour sabre 0073 is Unique per duelling society champion in the same way | One per world (Unique), with XQ-70: a later winner gets F062's pot only |

---

## Record (author's self-check)

| Criterion | Met? | Where |
| --- | --- | --- |
| **K1** every field | Yes | C1 fills every Items-sheet field (B2, B3, B4); C2 to C8 give each row's own values. PENDING tokens stand only in fields others own: `maker` and `store` AC (G23), `web_markup` (G92), `combat_stats` more= (G27). The workbook rows are C1's values written out, for the logging step |
| **K2** coverage | Yes | Section B: the roadmap's list, SB-001 families 1 to 3, every reach class |
| **K3** ranges and choice | Yes | A1 (ladder, tiers), A2 (slot rule and ED-316's family reading), D1 (every band, inside each family), D2 (every mixed-family group), the checks under D |
| **K4** names | Yes, one pending | Names are by kind or generic historic terms; no maker or model name; "aramid" rule unused. The Crow-arang is put to Rachel (XQ-66) |
| **(5)** families and reach classes | Yes | B |
| **(6)** Troop 66 | Yes | E; ED-294 |
| C0 (a) depth | Yes | Minute one: a bat or a machete from a counter swings right (A3). Hour ten: reach and parry decide fights; the card lean fits the job. Hour fifty: the G4 and G5 lines at Friend of the House, the curio shelf, a full Codex wall. Customization: Gate 24's edges and weights, Gate 25's finishes. Stakes: wear, failure below 30% (Gate 6 E), provenance. Money: A1. Links: F. Era 1: below |
| C0 (b) canon | Yes | Gate 6, 8, 10 rules kept; D-59 to D-61; no conflict register entry needed |
| C0 (c) era | Yes | All rows grounded and Era 1 World under XG-092, except 0065, 0067, 0072, 0073 and 0076 (Nothing: their XG rows, or Gate 8 B for MI-181's duels); doc04 rows given for 0005, 0065 to 0067 and 0076 |
| C0 (d) numbers | Yes | F080, F001, F002, F039; Gate 6 E repair rules; Gate 7 D carry |
| C0 (e) originality | Yes | Gate 3 A2 and A5; ED-295 |
| C0 (f) limits | Yes | R-8; section E |
| C0 (g) ideas | Yes | F: SB-001, 004, 008, 014, 076 with Fix lines; SB-063, 064, 075 considered; MI-181 carried with its Fix lines (C9) |
| C0 (h) proposals | Yes | XQ-66 to XQ-68 marked open; Crow-arang name and LARPer trade not presented as decided |
| C0 (j) feel | Yes | No competition here; SB-008's "swing a bat, it works" and the family feel in A3 |
| C0 (l) no chores | Yes | No sharpening loop: repair is Gate 6 E's store or bay job, paid once |
| C0 (k) Troop 66 | Yes | E follows ED-011 |
| C0 (i) stands | Yes, one pending | Passed gates cited at their current versions; DOC-04 read from the 9 Dec export (R-9 pending) |

**For the logging step (this gate edits no other file):** mark XG-092, XG-087, XG-036, XG-122, and the Gate 13 parts of XG-065 (the skillets), XG-069 (the Crow-arang) and XG-115 (the prop broadsword and cleaver) in Gate 12 C under ED-226; add ED-290 to ED-299 and XQ-66 to XQ-68 to their logs; record the WPN.MEL block on the Codes sheet; write the 76 rows to the workbook.

---

## Version 2 changes (10 Dec 2026)

Written after the attempt 1 critic's required corrections (its report was lost before it was saved; see the audit log and ED-313). What changed:

1. **MI-181 carried** (a1 R-1): section C9 adds the society's loaned duelling sabre (0072) and honour sabre (0073), with all three critics' Fix lines and the canon check; F's MI row corrected (version 1 said no MI idea lands here; Gate 2's addendum lands MI-181 in 13). ED-310.
2. **Swords of every tradition** (a1 R-2): the talwar (South Asia, 0068), kampilan (Southeast Asia, 0069), takouba (sub-Saharan Africa, 0070), cutlass (0071), cavalry sabre (0074) and two-handed great sword (0075, long reach). B now lists as swords only rows of the swords family. ED-311.
3. **The Blood-Seasoned Skillet** (a1 R-3): a kept prize row (0076): Win, F062, never sold, unique, doc04 row 123, XG-065, mirroring Gate 14's Golden Flintlock. ED-312.
4. **D** re-checked for the new rows; B's reach-class list, the row count (76) and the logging note updated.

---

## Version 3 changes (10 Dec 2026)

After attempt 1 (`reviews/gate-13/findings_a1.md`, REVISE, 1 required, 17 minor):

1. **R-1, the same-price rule for melee.** ED-316 logs the reading: family facts and carry are fixed, Gate 6 G's two rules run inside one family of a slot, and mixed-family groups pass a no-domination check. A2 is rewritten; D is split into D1 (inside a family) and D2 (every mixed group, with what each side gives up). The curio kusarigama 0057 now carries SB-076's chain mechanic as its one trick (Snare) at $46,500 with mlpr 3, so it no longer has better durability than the urumi 0053 at one price (also M-9). The flint knife 0001 is filed with knives (its period stays Stone Age), so the step to the lock-knife 0004 is one family buying durability only. The flail 0040 is filed with maces and hammers (A3 had no flails family). A2 states that a back-sling weapon takes the sling's one long-gun place (Gate 7 D).
2. **Minors fixed here:** M-1 (Craft on 0001 to 0003), M-2 (0072 source Reward; 0067 and 0076 cash and resale cells), M-4 (cleaver tags; the logging note's XG rows), M-5 (A3's per-type reach exceptions; Link no longer buys reach), M-6 (the tempo ratio read against the sword), M-10 (B's sword list), M-11 (shield carry), M-12 (D-59's bats in E), M-13 (XQ-43 marked on the sabres), M-15 (carried prizes and XQ-72), M-16 (ED-317; 0076 wears outside Citizen Strike), M-17 (next free IDs bumped).
3. **Left to the ledger (XF-646):** M-3 (value basis of never-sold rows), M-7 (more notable types), M-8 (ED-295's reach for Rachel), M-14 (Shisa's stock in Gate 1's table), for Gate 28 or the Gate 98 repair pass.

---

## Version 4 changes and parking (10 Dec 2026)

After attempt 2 (`reviews/gate-13/findings_a2.md`, REVISE, 1 required, 12 minor):

1. **R-1, the flail.** Version 3's note was wrong: A3 did have a Flails row. Version 4 takes the first route the critic named: A3's Flails row is deleted, the flail 0040 is one of the maces and hammers (Tight parry, ×1.2, armour-breaking), D1's G4 note no longer gives it a separate trait, and B lists it with the maces. Version 3's note (item 1, "A3 had no flails family") is corrected here.
2. **Minors fixed:** M-1 (XQ-72 now one per world, with XQ-70), M-2 (adult opponents in Link and Snare; Snare in E), M-3 (no Era 1 sighting of the loaned sabre), M-5 (buckler on the belt), M-9 (GDD p7, Gate 24's bench, Gate 7 D1's pocket), M-11 (XQ-68 narrowed).
3. **Left to the ledger (XF-651):** M-4, M-6, M-7, M-8, M-10, M-12.
4. **Parked.** This was Gate 13's second counted critic pass, so under michael's cost rules the gate is parked (ED-318, XF-652): version 4 waits for one critic pass when the backlog is worked, like Gate 29.

## Gate 13 passed (attempt 3, 10 December 2026)

Attempt 3 (`reviews/gate-13/findings_a3.md`, fresh critic, Opus 5.5 max, 11:47Z to 12:23Z), the one post-park pass: **PASS**, 0 required, 12 minor and 4 optional (XF-674). a2's R-1 is confirmed fixed. M-2 (Drop on G4 and G5 rows) goes to Gate 23's next version; the rest wait for Gate 28 or the Gate 98 repair pass (ED-447).
