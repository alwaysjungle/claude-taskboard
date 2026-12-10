# Gate 14: Bows, thrown and black-powder weapons *(catalogue)* (version 1)

**Owns.** Every row of family `WPN.BOW` (Gate 10 A2: "BOW bows, thrown and black-powder (14)"): slings and bolas, the atlatl, blowguns, thrown blades and spears, bows, crossbows, matchlocks and early guns, flintlocks (with the GDD's 1776 Flintlock and the Golden Flintlock), cap-and-ball, and the antique pneumatic curio. 51 rows, serials 0001 to 0102 with gaps by sub-family (Gate 10 A1 allows gaps to group a line). It also owns this family's reload and handling table (acceptance 5), its street price ladder below $25k (ED-302, under ED-212), and Gate 14's side of SB-076 (the Odd Shelf).

**Does not own.** Arrows, bolts, darts, balls, caps and shells (AMO.BOW, Gate 26); open-world harm values (`combat_stats` harm keys, Gate 27); makers and the arms counters' names (Gate 23); web markups (Gate 92); melee use of any blade or spear (Gate 13, written in parallel; nothing here depends on it); harpoon guns, elephant guns and other C.14 boss keys (Gates 17 and 18); sedative darts (HNT.CAP, Gate 19); the Curio contracts themselves (CON rows, Gates 43 and 46); Citizen Strike's rules and the oddball's counter (Gate 71).

**Read for this gate (10 December 2026, branch era2-program):** `01_roadmap.md` (C0, K1 to K4, entry 14); Gate 10 A1, A2, B1 to B5, D, E1 to E4; Gate 6 A, B, C.6, D.7, D.9, E, G; Gate 4 F001 to F005, F039, F062, F080, I14; Gate 12 C (XG-042, XG-065, XG-087, XG-092, XG-114) and G (GP-01, GP-02, GP-12, GP-14, GP-15); Gate 1 E; Gate 3 A1, A2, E2; Gate 5 T5; Gate 7 D1; Gate 8 A5, B3, C (XG-042, XG-065, XG-092); `working/session2_context.md`; `working/sandbox_idea_ledger.md` (SB-001, SB-063, SB-064, SB-076 with critics' lines); `working/ideas_session2.md`; Appendix D (SB-001); GDD v2.12 (pdftotext: Section 8, Citizen Strike, pp. 21 to 22; C.14 keys); DOC-04 19.4 row 123 (export of 9 Dec, marked pending under R-9).

---

## A. Coverage list by family (K2)

The roadmap's deliverable, and SB-001 families 1 to 4's missile and powder weapons, each with its rows. `family_class` (ext) carries the sub-family.

| Sub-family | Roadmap or source item | Rows |
| --- | --- | --- |
| Slings and bolas | Slings (roadmap); sling, bolas (SB-001 family 1); SB-076 curios | 0001 stone, 0002 sling, 0003 staff sling, 0004 bolas; curios 0005, 0006 |
| Atlatl | The atlatl (roadmap; SB-001 family 1) | 0011; curio 0012 |
| Blowgun | SB-076's list (GP-14) | 0021; curio 0022 |
| Thrown blades and spears | Thrown blades and spears (roadmap); javelin (SB-001 family 2); boomerang-style (SB-076) | 0031 knives, 0032 stars, 0033 hatchet, 0034 ring, 0035 javelin, 0036 throwing spear, 0037 hand harpoon, 0038 returning stick; curio 0039 |
| Bows | Bows (roadmap); recurve and composite (SB-001 family 2) | 0051 self bow, 0052 longbow, 0053 recurve G1, 0054 horse bow G1, 0055 to 0057 compound G2 to G4, 0058 war bow G5 |
| Crossbows | Crossbows (roadmap; SB-001 family 3) | 0061 pistol, 0062 repeating, 0063 windlass G2, 0064 hunting G3, 0066 arbalest G5 |
| Matchlock and early guns | Matchlock (roadmap); hand mortar (SB-001 family 4) | 0071 arquebus, 0072 hand cannon, 0073 hand mortar |
| Flintlocks | Flintlock, blunderbuss, the 1776 Flintlock (roadmap); long rifle (SB-001 family 4) | 0081 pistol, 0082 duelling pair, 0083 musket, 0084 blunderbuss, 0085 and 0086 long rifle G1 and G2, 0088 the 1776 Flintlock Musket, 0089 the Golden Flintlock |
| Cap-and-ball | Cap-and-ball (roadmap); pepperbox (SB-001 family 4) | 0091 revolver, 0092 heavy revolver, 0093 pepperbox, 0094 to 0096 percussion rifles G3 to G5 |
| Antique pneumatic | SB-076 critic A's Fix ("add air guns") | 0101; curio 0102 |

Every price band holds a choice (E). Every grade G1 to G5 of the safari rifle slot has at least two rows (G4 has eight). Serial 0065 and 0087 are left free inside their lines on purpose (A1 gaps).

---

## B. Reload and handling, per family (acceptance 5)

Times are game values in seconds at full condition, before the Codex bonus. **Reload** is a timed input of beats (one beat per 1.5 s of reload, rounded up); a missed beat adds 3 s; the player walks at half speed while reloading black powder and cannot sprint. **Ready** is the time from drawn to aimed. Every number is a placeholder for Gate 27 to tune; the keys are this gate's working keys (ED-303). **Codex** (SB-001): completing the family's pages cuts reload or ready by 5%. **Below 30% condition** each family shows one tell before a failure can roll (Gate 6 E's 2% per 10% below 30).

| Sub-family | Reload | Ready | Range (m) | Noise | Handling model: how it feels, what skill it rewards | Tell below 30% | Economy and era |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Slings and bolas | 0.8 to 1.6 | 1.2 to 1.8 (the spin) | 15 to 60 | Silent | A release window on the spin: release on the bright beat for a straight shot; early or late throws pull wide. Bolas lead a runner; a leg hit drops the runner 3 s. Rewards timing and leading a target | Frayed cord creaks | Free to $180; stones cost nothing. Grounded; Era 1 the story's |
| Atlatl | 2.2 to 2.5 | 0.9 to 1.0 | 60 to 90 | Silent | A high arc: hold to raise the arc, release to cast; no aim line past 20 m. Rewards reading distance | Hook wobbles | $350; darts 70% recoverable. Grounded |
| Blowgun | 1.8 to 2.0 | 0.5 to 0.6 | 15 to 25 | Silent | Breath meter: a long breath flattens the flight; a short one drops. The quietest weapon in the game. Rewards patience and approach | Tube whistles | $90; darts are Gate 26's. Grounded |
| Thrown blades and spears | 0.5 to 1.8 (draw the next); harpoon 4.0 (recover the line) | 0.3 to 1.0 | 10 to 45 | Silent | Spin distance: a blade lands point-first only inside its range band, shown by the body's stance, never a marker (P13). Pick-ups recover the throw. The ring bends round one corner; the stick returns; the harpoon holds a target on 20 m of line. Rewards range feel | Loose wrap, a wobble in flight | $85 to $1.4k; recover to save money. Grounded |
| Bows | 1.0 to 1.5 (nock) | 0.7 to 1.1 (draw) | 50 to 110 | Silent | Hold at full draw drains steadiness after 4 s (compound bows: 10 s, the let-off); arrows drop with distance and the player learns holdover. Silent and recoverable (60% of arrows). Rewards draw timing and judging drop | String fuzzes; limb creak | $600 street; $21k to $4.1M graded. Grounded |
| Crossbows | 1.0 (repeating) to 14.0 (windlass, arbalest) | 0.4 to 0.6 | 35 to 120 | Low | Spanned in advance and held without strain, so the first shot is free and the second costs. Flat flight. Rewards ambush and making the first shot count | Prod clicks when spanned | $450 street; $78k to $4.4M graded. Grounded |
| Matchlock and early guns | 20 to 30 | 2.0 to 2.5 | 25 to 60 | Very loud | The match must be lit to fire: a lit match glows at night and gives the shooter away for its 5 minutes. A smoke cloud hides the shooter 3 s after each shot. Rain: 30% misfire. Rewards choosing the moment | Match sputters | $1.6k to $9.5k. Grounded |
| Flintlocks | 15 (pistol) to 24 (long rifle) | 0.5 to 1.3 | 8 to 130 | Loud to very loud | Hang-fire: 0.3 s between trigger and shot, so a moving target needs a lead. 5% misfire, 25% in rain. One shot per gun (duelling pair: two). Smoke cloud 3 s. Rewards the one decisive shot and timing the hang-fire | Pan flash with no shot | $2.4k to $14k street; $19.5k and $88k graded. Grounded; the 1776 rows are Citizen Strike's |
| Cap-and-ball | 15 to 32 (full cylinder or barrel); spare cylinder swap 4 | 0.5 to 1.2 | 10 to 160 | Loud | Six shots, then the longest reload of any sidearm: the fight is planned in sixes. 2% misfire, none in rain. Rewards counting shots | Cylinder drags | $1.9k to $6.5k street; $385k to $4.8M graded. Grounded |
| Antique pneumatic | 1.8 to 2.0 per shot; reservoir swap 5 | 0.9 | 80 to 90 | Low | Twenty quick quiet shots from one reservoir (30 shots per reservoir), then a swap; two spares carried; refill at a base or store, no input. Rewards keeping count | Hiss from the butt | $16k; curio. Grounded (black-powder era) |

**Depth (C0 a), for the whole family.** *Minute one:* pick up a stone or a sling and hit a can; every weapon here works with no tuition. *Hour ten:* the player learns that a bow is silent and recoverable, a blunderbuss clears a doorway, a cap-and-ball revolver is six shots and then trouble, and a lit match gives them away. *Hour fifty:* a graded bow or percussion rifle in the safari rifle slot, a curio from the back shelf with its one trick, the Codex pages filled for +5%. *Customization:* black-powder rows take SB-003 Bench parts (Gate 24) and SB-004 finishes (Gate 25); bows and crossbows take sights and strings at Gate 24. *Stakes:* failures below 30% (Gate 6 E), a lost thrown weapon if not picked up, the glow and smoke that reveal you. *Money:* free to $5M (F080). *Links:* Gates 6, 10, 23 to 27, 47 to 49, 70, 71. *Era 1:* the story's only (G, ED-309).

---

## C. Row classes and the field map (K1)

Each row has one **class**, which sets most of its fields:
- **ST, street (G0):** fills no competition slot; tier 0 (below $25k, Gate 10 B3); priced on this gate's street ladder (ED-302).
- **SF, safari (G1 to G5):** fills Gate 6 D.7's safari rifle slot (ED-300); tier equals grade; priced on Gate 6 G's safari ladder.
- **CU, curio (G4):** SB-076's back shelf: safari rifle slot at G4 with one trick, priced above every trick-free G4 row.
- **OD, oddball:** Citizen Strike's 1776 Flintlock and the Golden Flintlock (Gate 6 C.6's named exception).

**Field map.** Every Gate 10 field, in Gate 10's order (B2, B3, then WPN's `ext`), and where each row's value comes from. "Row" means the row table (D); a row's `notes` cell may override a default as `field=value`. A script expanded all 51 rows through this map and found every field present on every row, no token sharing a cell, and no `PENDING` in a field Gate 14 owns (K1 in the Record).

| Field | ST | SF | CU | OD |
| --- | --- | --- | --- | --- |
| `id`, `name`, `price`, `price_ref`, `rarity`, `art_brief`, `notes`, `tier`, `grade`, `rating_points`, `spread`, `trick`, `combat_stats`, `wear_per_use`, `max_loss_per_repair` | Row | Row | Row | Row |
| `kind`; `catalogue`; `family` | Item; WPN; BOW | same | same | same |
| `line` | Own ID unless `line=` in notes | same (0056, 0057 share 0055's; 0086 shares 0085's) | Own ID | Own ID |
| `name_check` | Working: named by kind (Gate 3 A2) | same | same; "Odd Shelf" and Ottilie Varnes from adopted SB-076, working, to Gate 3's screen | GDD name (XS-01): "1776 Flintlock Musket", "Golden Flintlock" (a year, a colour and a kind; no real maker) |
| `maker` | PENDING:G23; NONE for 0001 to 0004, 0011 (handmade) and 0101 (antique of no house) | PENDING:G23 | NONE (antiques of no house; Gate 23 (1)'s reason) | NONE (issued kit; a trophy) |
| `owner_gate` | 14 | 14 | 14 | 14 |
| `xg_rows` | XG-092; XG-087 | XG-092; XG-087; XG-042 | XG-092; XG-042 | XG-065; XG-092 |
| `idea_refs` | SB-001; plus SB-004 for ML, FL, CB, PN; plus SB-076 for 0002 to 0004, 0011, 0021, 0038, 0101 | SB-001; SB-004 | SB-076; SB-001; SB-004 | SB-001; SB-004 (0089) |
| `era_1` | The story's (XG-092) | same | same | Nothing (XG-065) |
| `era_2` | D1 at Stranger (Gate 8 B3; XG-092); 0001 Found; 0101 Found: the Odd Shelf (SB-076) | G1 to G3: D1, the Poacher's Butcher Shop opens, at Stranger (Gate 8 XG-042); G4 and G5: Friend of the House there (Gate 5 T5; XF-572) | Found: the back shelf opens when every Curio contract of A's families is done (SB-076) | 0088 Found: with Citizen Strike's first door (Gate 8 XG-065); 0089 Win: beating Gill Bates (XG-065) |
| `use_door` | NONE | Each hunt Found (Gate 8 XG-042) for slot use | same | NONE |
| `doc04_row` | NONE | NONE | NONE | 123 |
| `source` | Store; Web; Find; Steal (0001: Find) | Store; Steal | Store | 0088 Reward (the Granny draft); 0089 Win |
| `store` | PENDING:G23 (the arms counters); 0001 NONE; 0101 The Odd Shelf | The Poacher's Butcher Shop | The Odd Shelf | NONE |
| `sold_where` | Both (0001 None; 0101 Counter) | Counter (tested at the counter, E3) | Counter | None |
| `web_markup` | PENDING:G92 where Both; else NONE | NONE | NONE | NONE |
| `delivery` | Hand (counter); Base (web) where Both; Hand for 0101; NONE for 0001 | Hand | Hand | NONE |
| `cash` | Any cash | Any cash | Any cash | 0088 Clean only (F039's buy-in); 0089 NONE |
| `resale` | Store-new 70%; Fence ladder (0001 Never sold) | Store-new 70%; Fence ladder | same | Never sold |
| `status` | Draft | Draft | Draft | Draft |
| `game` | NONE | SAF | SAF | CSK |
| `slot` | NONE | Safari rifle (Gate 6 D.7) | same | NONE (the oddball is a trick, Gate 6 D.9) |
| `applies_to` | NONE | NONE | NONE | NONE |
| `max_condition` | 100 (0001 NONE) | 100 | 100 | 100 |
| `repair` | Store; Bay (0001 Replace) | Store; Bay | Store; Bay | 0088 Replace (a fresh one each match); 0089 Store; Bay |
| `consumable` | No (0001 Yes) | No | No | No |
| `upkeep` | NONE | NONE | NONE | NONE |
| `carry` | By sub-family (below) unless `carry=` in notes | same | same | Medium; sling |
| `provenance` | Yes for ML, FL, CB, PN; No otherwise | Yes | Yes | 0088 No; 0089 Yes |
| ext `family_class`; `period`; `action`; `calibre_class` | By sub-family (below) | same | same | Flintlock; Black powder; Flintlock; AMO.BOW (ball) |
| ext `reach_class`; `mk_stage`; `obtained_how`; `certification`; `rumour_chain`; `curse`; `relocation` | NONE (reach classes are SB-008's melee classes; the rest are Gates 20 to 22's) | NONE | NONE | NONE |

**By sub-family** (`family_class` = the sub-family's name).

| Code | `period` | `action` | `calibre_class` | `carry` |
| --- | --- | --- | --- | --- |
| SL | Primitive | Spin and release | NONE (the stone or weights are the round) | Light; belt (one of four throwables, Gate 7 D1) |
| AT | Primitive | Lever cast | AMO.BOW (atlatl dart) | Medium; sling (one long gun) |
| BG | Primitive | Breath | AMO.BOW (blowgun dart) | Light; sling |
| TH | Ancient to modern | Throw | NONE (the weapon is the round) | Light; belt (one of four throwables) |
| BW | Ancient to modern | Draw | AMO.BOW (arrow) | Medium; sling (bow and quiver count as one long gun) |
| XB | Medieval to modern | Spanned | AMO.BOW (bolt) | Medium; sling |
| ML | Black powder, early | Matchlock | AMO.BOW (ball or shell) | Heavy; sling |
| FL | Black powder | Flintlock | AMO.BOW (ball or shot) | Medium; sling |
| CB | Black powder, percussion | Percussion cap | AMO.BOW (ball, cap) | Light; holster |
| PN | Black-powder era | Reservoir air | AMO.BOW (air-rifle ball) | Medium; sling |

---

## D. The rows

Columns follow Gate 10's order for the fields that vary by row. Grade and tier are shown "G / tier". In `combat_stats`, `hit_class` (Light, Medium, Heavy, Massive) orders hits for Gate 27, which sets the harm values (`more=PENDING:G27`, ED-303). Rating points use Gate 6 D.7's keys: the safari rifle slot feeds Stopping power 100 and Reach 50 at G5; G1 to G4 take 20%, 40%, 60%, 80%.

| id | name | class | price (price_ref) | rarity | art_brief | notes | G / tier | rating_points | spread | trick | combat_stats | wear_per_use | loss per repair |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| WPN.BOW.0001 | Thrown stone | ST | $0 (Gate 14 street ladder S0 (under F080)) | Common | A fist-sized harbour cobble | carry=Light; pocket or hand. Found anywhere; never sold; replaced, never repaired | G0 / 0 | NONE | NONE | NONE | reload_s=0.8;ready_s=0.3;range_m=15;noise=Silent;hit_class=Light;more=PENDING:G27 | NONE | NONE |
| WPN.BOW.0002 | Braided shepherd's sling | ST | $40 (Gate 14 street ladder S1 (under F080)) | Common | Two plaited cords and a leather pouch | Uses found stones: no ammunition cost (SB-076) | G0 / 0 | NONE | NONE | NONE | reload_s=1.2;ready_s=1.5;range_m=40;noise=Silent;hit_class=Light;more=PENDING:G27 | 1% per fight | 5 |
| WPN.BOW.0003 | Staff sling | ST | $180 (Gate 14 street ladder S1 (under F080)) | Common | Sling cord on a two-metre ash staff | carry=Medium; sling. Two-handed; longer cast than the hand sling | G0 / 0 | NONE | NONE | NONE | reload_s=1.6;ready_s=1.8;range_m=55;noise=Silent;hit_class=Medium;more=PENDING:G27 | 1% per fight | 4 |
| WPN.BOW.0004 | Three-weight bolas | ST | $120 (Gate 14 street ladder S1 (under F080)) | Common | Three leather-wrapped weights on cords | Family mechanic: tangles a runner (B); a hit to the legs drops a runner for 3 s | G0 / 0 | NONE | NONE | NONE | reload_s=1;ready_s=1.2;range_m=25;noise=Silent;hit_class=Light;more=PENDING:G27 | 1% per fight | 4 |
| WPN.BOW.0005 | Curio sling, back shelf, G4 | CU | $1.45M (Gate 6 G safari rifles G4; F004 (trick premium)) | Limited | Plaited silk cords, silver-capped pouch | One per world (Limited) | G4 / 4 | Stopping power 70; Reach 50 | 10 Stopping power to Reach | Ringing crack: a head hit staggers the quarry 2 s; worth 1 point (Stopping power) | reload_s=1.1;ready_s=1.4;range_m=60;noise=Silent;hit_class=Medium;more=PENDING:G27 | 0.5% per hunt | 2 |
| WPN.BOW.0006 | Curio bolas, back shelf, G4 | CU | $1.46M (Gate 6 G safari rifles G4; F004 (trick premium)) | Limited | Bronze weights on braided rawhide | One per world | G4 / 4 | Stopping power 60; Reach 60 | 20 Stopping power to Reach | Tangle: a hit on a fleeing quarry holds it 3 s; worth 2 points (Tracking) | reload_s=0.9;ready_s=1.1;range_m=35;noise=Silent;hit_class=Medium;more=PENDING:G27 | 0.5% per hunt | 2 |
| WPN.BOW.0011 | Atlatl and three darts | ST | $350 (Gate 14 street ladder S1 (under F080)) | Common | Carved throwing board and fletched darts | Darts recoverable 70% | G0 / 0 | NONE | NONE | NONE | reload_s=2.5;ready_s=1;range_m=60;noise=Silent;hit_class=Medium;more=PENDING:G27 | 1% per fight | 4 |
| WPN.BOW.0012 | Curio atlatl, back shelf, G4 | CU | $1.47M (Gate 6 G safari rifles G4; F004 (trick premium)) | Limited | Antler-hooked board with inlaid shell | One per world | G4 / 4 | Stopping power 90; Reach 30 | 10 Reach to Stopping power | Long cast: darts keep full hit to 90 m; worth 1 point (Reach) | reload_s=2.2;ready_s=0.9;range_m=90;noise=Silent;hit_class=Heavy;more=PENDING:G27 | 0.5% per hunt | 2 |
| WPN.BOW.0021 | Cane blowgun | ST | $90 (Gate 14 street ladder S1 (under F080)) | Common | A 1.5 m cane tube with a bone mouthpiece | Darts carry Gate 26 loads only; sedatives are HNT.CAP (Gate 19) | G0 / 0 | NONE | NONE | NONE | reload_s=2;ready_s=0.6;range_m=15;noise=Silent;hit_class=Light;more=PENDING:G27 | 1% per fight | 5 |
| WPN.BOW.0022 | Curio blowgun, back shelf, G4 | CU | $1.48M (Gate 6 G safari rifles G4; F004 (trick premium)) | Limited | Black-lacquered cane, bone sight | One per world | G4 / 4 | Stopping power 65; Reach 55 | 15 Stopping power to Reach | Whisper: a shot never startles the herd or the boss's pack; worth 1 point (Tracking) | reload_s=1.8;ready_s=0.5;range_m=25;noise=Silent;hit_class=Light;more=PENDING:G27 | 0.5% per hunt | 2 |
| WPN.BOW.0031 | Throwing knives, set of four | ST | $160 (Gate 14 street ladder S1 (under F080)) | Common | Four flat single-piece knives in a belt sheath | Fills all four throwable places (Gate 7 D1) | G0 / 0 | NONE | NONE | NONE | reload_s=0.6;ready_s=0.4;range_m=12;noise=Silent;hit_class=Light;shots=4;more=PENDING:G27 | 1% per fight | 4 |
| WPN.BOW.0032 | Throwing stars, set of six | ST | $85 (Gate 14 street ladder S1 (under F080)) | Common | Six stamped steel stars in a tin | Six count as one throwable place | G0 / 0 | NONE | NONE | NONE | reload_s=0.5;ready_s=0.3;range_m=10;noise=Silent;hit_class=Light;shots=6;more=PENDING:G27 | 1% per fight | 5 |
| WPN.BOW.0033 | Throwing hatchet | ST | $220 (Gate 14 street ladder S1 (under F080)) | Common | Short-handled hatchet, balanced head | NONE | G0 / 0 | NONE | NONE | NONE | reload_s=0.9;ready_s=0.6;range_m=15;noise=Silent;hit_class=Medium;more=PENDING:G27 | 1% per fight | 3 |
| WPN.BOW.0034 | Steel throwing ring | ST | $650 (Gate 14 street ladder S2 (under F080)) | Uncommon | Flat sharpened steel ring, wrapped grip | Curves around one corner (the throw sets the bend) | G0 / 0 | NONE | NONE | NONE | reload_s=1;ready_s=0.7;range_m=20;noise=Silent;hit_class=Medium;more=PENDING:G27 | 1% per fight | 3 |
| WPN.BOW.0035 | Javelin | ST | $480 (Gate 14 street ladder S1 (under F080)) | Common | Ash shaft, iron point, cord grip | carry=Medium; sling (two). Two javelins count as one long gun | G0 / 0 | NONE | NONE | NONE | reload_s=1.5;ready_s=0.8;range_m=35;noise=Silent;hit_class=Medium;more=PENDING:G27 | 1% per fight | 3 |
| WPN.BOW.0036 | Weighted throwing spear | ST | $900 (Gate 14 street ladder S2 (under F080)) | Common | Thick shaft, long leaf point | carry=Medium; sling (two). Shorter cast, harder hit than the javelin | G0 / 0 | NONE | NONE | NONE | reload_s=1.8;ready_s=1;range_m=20;noise=Silent;hit_class=Heavy;more=PENDING:G27 | 1% per fight | 3 |
| WPN.BOW.0037 | Hand harpoon with line | ST | $1.4k (Gate 14 street ladder S2 (under F080)) | Uncommon | Barbed iron head, 20 m tarred line | carry=Medium; sling. A hit holds the target on the line (20 m); not a boss key (ED-306) | G0 / 0 | NONE | NONE | NONE | reload_s=4;ready_s=1;range_m=15;noise=Silent;hit_class=Medium;more=PENDING:G27 | 1% per fight | 3 |
| WPN.BOW.0038 | Returning throwing stick | ST | $300 (Gate 14 street ladder S1 (under F080)) | Common | Painted bent hardwood stick | A miss comes back to the hand in 3 s (SB-076 family) | G0 / 0 | NONE | NONE | NONE | reload_s=3;ready_s=0.6;range_m=30;noise=Silent;hit_class=Light;more=PENDING:G27 | 1% per fight | 4 |
| WPN.BOW.0039 | Curio returning stick, back shelf, G4 | CU | $1.49M (Gate 6 G safari rifles G4; F004 (trick premium)) | Limited | Ironwood stick with ochre bands | One per world | G4 / 4 | Stopping power 75; Reach 45 | 5 Stopping power to Reach | Comes back: a miss returns to the hand in 1.5 s, never lost; worth 1 point (Steadiness) | reload_s=1.5;ready_s=0.5;range_m=45;noise=Silent;hit_class=Medium;more=PENDING:G27 | 0.5% per hunt | 2 |
| WPN.BOW.0051 | Self bow | ST | $600 (Gate 14 street ladder S2 (under F080)) | Common | One-piece wooden bow, plain grip | NONE | G0 / 0 | NONE | NONE | NONE | reload_s=1.2;ready_s=0.8;range_m=50;noise=Silent;hit_class=Light;more=PENDING:G27 | 1% per fight | 4 |
| WPN.BOW.0052 | Longbow | ST | $1.8k (Gate 14 street ladder S2 (under F080)) | Common | Tall bow, pale belly, dark back | NONE | G0 / 0 | NONE | NONE | NONE | reload_s=1.4;ready_s=1;range_m=70;noise=Silent;hit_class=Medium;more=PENDING:G27 | 1% per fight | 3 |
| WPN.BOW.0053 | Recurve hunting bow, G1 | SF | $21k (Gate 6 G safari rifles G1; F001) | Uncommon | Laminated recurve, leather grip, back quiver | NONE | G1 / 1 | Stopping power 15; Reach 15 | 5 Stopping power to Reach | NONE | reload_s=1.1;ready_s=0.8;range_m=60;noise=Silent;hit_class=Medium;more=PENDING:G27 | 0.5% per hunt | 3 |
| WPN.BOW.0054 | Composite horse bow, G1 | SF | $24k (Gate 6 G safari rifles G1; F001) | Uncommon | Short horn-and-sinew bow, painted limbs | Same points as 0053; dearer for durability and looks | G1 / 1 | Stopping power 15; Reach 15 | 5 Stopping power to Reach | NONE | reload_s=1;ready_s=0.7;range_m=55;noise=Silent;hit_class=Medium;more=PENDING:G27 | 0.5% per hunt | 2 |
| WPN.BOW.0055 | Compound hunting bow, G2 | SF | $96k (Gate 6 G safari rifles G2; F002) | Uncommon | Cammed bow, cable guard, sight pins | NONE | G2 / 2 | Stopping power 30; Reach 30 | 10 Stopping power to Reach | NONE | reload_s=1.3;ready_s=0.9;range_m=90;noise=Silent;hit_class=Medium;more=PENDING:G27 | 0.5% per hunt | 2 |
| WPN.BOW.0056 | Compound hunting bow, G3 | SF | $340k (Gate 6 G safari rifles G3; F003) | Uncommon | As 0055, machined riser | line=WPN.BOW.0055 | G3 / 3 | Stopping power 45; Reach 45 | 15 Stopping power to Reach | NONE | reload_s=1.3;ready_s=0.9;range_m=95;noise=Silent;hit_class=Heavy;more=PENDING:G27 | 0.5% per hunt | 4 |
| WPN.BOW.0057 | Compound hunting bow, G4 | SF | $1.3M (Gate 6 G safari rifles G4; F004) | Rare | As 0055, carbon limbs | line=WPN.BOW.0055 | G4 / 4 | Stopping power 60; Reach 60 | 20 Stopping power to Reach | NONE | reload_s=1.2;ready_s=0.9;range_m=100;noise=Silent;hit_class=Heavy;more=PENDING:G27 | 0.5% per hunt | 3 |
| WPN.BOW.0058 | Laminated war bow, G5 | SF | $4.1M (Gate 6 G safari rifles G5; F005) | Rare | Heavy layered bow, horn tips, tall as its archer | NONE | G5 / 5 | Stopping power 75; Reach 75 | 25 Stopping power to Reach | NONE | reload_s=1.5;ready_s=1.1;range_m=110;noise=Silent;hit_class=Massive;more=PENDING:G27 | 0.5% per hunt | 3 |
| WPN.BOW.0061 | Pistol crossbow | ST | $450 (Gate 14 street ladder S1 (under F080)) | Common | One-hand crossbow, folding stirrup | carry=Light; holster. Holstered; can be held spanned without strain | G0 / 0 | NONE | NONE | NONE | reload_s=3;ready_s=0.4;range_m=40;noise=Low;hit_class=Light;more=PENDING:G27 | 1% per fight | 4 |
| WPN.BOW.0062 | Repeating crossbow | ST | $3.5k (Gate 14 street ladder S3 (under F080)) | Uncommon | Box magazine on a lever stock | 8 bolts at 1.0 s, then a 10 s magazine refill | G0 / 0 | NONE | NONE | NONE | reload_s=1;ready_s=0.5;range_m=35;noise=Low;hit_class=Light;shots=8;more=PENDING:G27 | 1% per fight | 3 |
| WPN.BOW.0063 | Windlass crossbow, G2 | SF | $78k (Gate 6 G safari rifles G2; F002) | Uncommon | Steel bow, crank windlass at the butt | NONE | G2 / 2 | Stopping power 50; Reach 10 | 10 Reach to Stopping power | NONE | reload_s=12;ready_s=0.5;range_m=70;noise=Low;hit_class=Heavy;more=PENDING:G27 | 0.4% per hunt | 4 |
| WPN.BOW.0064 | Hunting crossbow, G3 | SF | $360k (Gate 6 G safari rifles G3; F003) | Uncommon | Lever-spanned crossbow, scope rail | NONE | G3 / 3 | Stopping power 70; Reach 20 | 10 Reach to Stopping power | NONE | reload_s=4;ready_s=0.5;range_m=80;noise=Low;hit_class=Heavy;more=PENDING:G27 | 0.4% per hunt | 3 |
| WPN.BOW.0066 | Heavy arbalest, G5 | SF | $4.4M (Gate 6 G safari rifles G5; F005) | Rare | Huge steel-bowed crossbow, rest spike | NONE | G5 / 5 | Stopping power 100; Reach 50 | NONE | NONE | reload_s=14;ready_s=0.6;range_m=120;noise=Low;hit_class=Massive;more=PENDING:G27 | 0.4% per hunt | 2 |
| WPN.BOW.0071 | Matchlock arquebus | ST | $3.8k (Gate 14 street ladder S3 (under F080)) | Uncommon | Long iron barrel, curved stock, smouldering cord | A lit match glows at night and shows you (5 min lit) | G0 / 0 | NONE | NONE | NONE | reload_s=25;ready_s=2;range_m=50;noise=Very loud;hit_class=Heavy;more=PENDING:G27 | 1% per fight | 4 |
| WPN.BOW.0072 | Hand cannon | ST | $1.6k (Gate 14 street ladder S2 (under F080)) | Common | Iron tube on a wooden pole | NONE | G0 / 0 | NONE | NONE | NONE | reload_s=30;ready_s=2.5;range_m=25;noise=Very loud;hit_class=Heavy;more=PENDING:G27 | 1% per fight | 5 |
| WPN.BOW.0073 | Hand mortar | ST | $9.5k (Gate 14 street ladder S4 (under F080)) | Uncommon | Short wide-mouthed tube on a musket stock | Lobs one shell (Gate 26 AMO row); arc, no direct fire | G0 / 0 | NONE | NONE | NONE | reload_s=20;ready_s=2.5;range_m=60;noise=Very loud;hit_class=Massive;more=PENDING:G27 | 1% per fight | 3 |
| WPN.BOW.0081 | Flintlock pistol | ST | $2.4k (Gate 14 street ladder S3 (under F080)) | Common | Walnut-stocked single-shot pistol, brass cap | carry=Light; holster | G0 / 0 | NONE | NONE | NONE | reload_s=15;ready_s=0.6;range_m=20;noise=Loud;hit_class=Heavy;more=PENDING:G27 | 1% per fight | 4 |
| WPN.BOW.0082 | Cased duelling pistols, pair | ST | $14k (Gate 14 street ladder S4 (under F080)) | Rare | Matched pair in a baize-lined case | carry=Light; holster (two). Two shots before reload; Gate 70's duelling society uses this row | G0 / 0 | NONE | NONE | NONE | reload_s=15;ready_s=0.5;range_m=25;noise=Loud;hit_class=Heavy;shots=2;more=PENDING:G27 | 1% per fight | 2 |
| WPN.BOW.0083 | Flintlock musket | ST | $4.5k (Gate 14 street ladder S3 (under F080)) | Common | Long smoothbore, bayonet lug, sling swivels | NONE | G0 / 0 | NONE | NONE | NONE | reload_s=18;ready_s=1.2;range_m=50;noise=Very loud;hit_class=Heavy;more=PENDING:G27 | 1% per fight | 4 |
| WPN.BOW.0084 | Blunderbuss | ST | $5.2k (Gate 14 street ladder S3 (under F080)) | Uncommon | Short gun with a flared brass muzzle | Hits everything in an 8 m cone | G0 / 0 | NONE | NONE | NONE | reload_s=18;ready_s=1;range_m=8;noise=Very loud;hit_class=Massive;more=PENDING:G27 | 1% per fight | 3 |
| WPN.BOW.0085 | Flintlock long rifle, G1 | SF | $19.5k (Gate 6 G safari rifles G1; F001) | Uncommon | Very long slim rifle, striped maple stock | NONE | G1 / 1 | Stopping power 25; Reach 5 | 5 Reach to Stopping power | NONE | reload_s=24;ready_s=1.3;range_m=120;noise=Loud;hit_class=Heavy;more=PENDING:G27 | 0.75% per hunt | 3 |
| WPN.BOW.0086 | Flintlock long rifle, G2 | SF | $88k (Gate 6 G safari rifles G2; F002) | Uncommon | As 0085, silver inlay | line=WPN.BOW.0085 | G2 / 2 | Stopping power 40; Reach 20 | NONE | NONE | reload_s=24;ready_s=1.3;range_m=130;noise=Loud;hit_class=Heavy;more=PENDING:G27 | 0.75% per hunt | 3 |
| WPN.BOW.0088 | 1776 Flintlock Musket | OD | $0 (F039 (the $100k Granny buy-in)) | Common | Battered musket with a parade-ground tassel | Issued with the Granny draft, returned at the cage desk; the draft's one trick (Gate 6 C.6) | G0 / 0 | NONE | NONE | The 1776 Upset (C.6 oddball): one point-blank ball defeats one named target's top-tier plate, once per match; may pass the 2-point bound; Gate 71 writes the counter | reload_s=18;ready_s=1.2;range_m=50;noise=Very loud;hit_class=Massive;more=PENDING:G27 | 2% per match | NONE |
| WPN.BOW.0089 | The Golden Flintlock | OD | Not cash (F062; Gate 4 I14 (no-cash prize)) | Unique | Gilded musket, Gill Bates's table baize wrapped on the stock | Won by beating Gill Bates (F062); provenance starts at his table (SB-004) | G0 / 0 | NONE | NONE | The 1776 Upset, kept: the same oddball trick, carried as the one trick in any Citizen Strike street bracket | reload_s=18;ready_s=1.2;range_m=50;noise=Very loud;hit_class=Massive;more=PENDING:G27 | 2% per match | 2 |
| WPN.BOW.0091 | Cap-and-ball revolver | ST | $3k (Gate 14 street ladder S3 (under F080)) | Common | Six-shot open-top revolver, brass frame | Six shots; a spare loaded cylinder (Gate 24 part) swaps in 4 s | G0 / 0 | NONE | NONE | NONE | reload_s=30;ready_s=0.6;range_m=25;noise=Loud;hit_class=Medium;shots=6;more=PENDING:G27 | 1% per fight | 4 |
| WPN.BOW.0092 | Heavy cap-and-ball revolver | ST | $6.5k (Gate 14 street ladder S3 (under F080)) | Uncommon | Long-barrelled heavy frame revolver | carry=Medium; holster. As 0091, heavier hit and slower to raise | G0 / 0 | NONE | NONE | NONE | reload_s=32;ready_s=0.8;range_m=30;noise=Loud;hit_class=Heavy;shots=6;more=PENDING:G27 | 1% per fight | 3 |
| WPN.BOW.0093 | Percussion pepperbox | ST | $1.9k (Gate 14 street ladder S2 (under F080)) | Common | Six-barrel rotating cluster, bag grip | Six fast shots, poor range | G0 / 0 | NONE | NONE | NONE | reload_s=28;ready_s=0.5;range_m=10;noise=Loud;hit_class=Light;shots=6;more=PENDING:G27 | 1% per fight | 4 |
| WPN.BOW.0094 | Percussion hunting rifle, G3 | SF | $385k (Gate 6 G safari rifles G3; F003) | Uncommon | Half-stock rifle, set triggers | carry=Medium; sling | G3 / 3 | Stopping power 60; Reach 30 | NONE | NONE | reload_s=15;ready_s=1;range_m=150;noise=Loud;hit_class=Heavy;more=PENDING:G27 | 0.6% per hunt | 2 |
| WPN.BOW.0095 | Percussion double rifle, G4 | SF | $1.4M (Gate 6 G safari rifles G4; F004) | Rare | Side-by-side big rifle, engraved locks | carry=Heavy; sling. Not an elephant gun (Gate 17's boss key) | G4 / 4 | Stopping power 100; Reach 20 | 20 Reach to Stopping power | NONE | reload_s=16;ready_s=1.1;range_m=110;noise=Loud;hit_class=Massive;more=PENDING:G27 | 0.6% per hunt | 2 |
| WPN.BOW.0096 | Percussion big-bore rifle, G5 | SF | $4.8M (Gate 6 G safari rifles G5; F005) | Rare | Massive single rifle, rested on sticks | carry=Heavy; sling | G5 / 5 | Stopping power 100; Reach 50 | NONE | NONE | reload_s=15;ready_s=1.2;range_m=160;noise=Loud;hit_class=Massive;more=PENDING:G27 | 0.6% per hunt | 1 |
| WPN.BOW.0101 | Antique air rifle | ST | $16k (Gate 14 street ladder S4 (under F080)) | Rare | Reservoir butt, tube magazine of 20 balls | carry=Medium; sling. 30 shots per reservoir; two spare reservoirs carried; swap 5 s; Odd Shelf front stock (SB-076 critic A) | G0 / 0 | NONE | NONE | NONE | reload_s=2;ready_s=0.9;range_m=80;noise=Low;hit_class=Medium;shots=20;more=PENDING:G27 | 1% per fight | 3 |
| WPN.BOW.0102 | Curio air rifle, back shelf, G4 | CU | $1.5M (Gate 6 G safari rifles G4; F004 (trick premium)) | Limited | Engraved reservoir, walnut stock | One per world | G4 / 4 | Stopping power 80; Reach 40 | NONE | Quiet volley: three shots in 2 s once per reservoir; worth 2 points (Stopping power) | reload_s=1.8;ready_s=0.9;range_m=90;noise=Low;hit_class=Heavy;shots=20;more=PENDING:G27 | 0.5% per hunt | 2 |

---

## E. Price-band choice check (K3)

**Graded rows (safari rifle slot, Gate 6 G).** Each grade's band is within 25% under the F00n price, which is the ceiling (G1 $18,750 to $25k; G2 $75k to $100k; G3 $300k to $400k; G4 $1.125M to $1.5M; G5 $3.75M to $5M). Checked by script:
- every row's price sits in its grade's band; no two rows share a price;
- rating points total the slot's points times the grade's share (G1 30, G2 60, G3 90, G4 120, G5 150), and no spread moves more than half of one rating's share (0085, 0063 and 0095 move exactly half). No row puts Stopping power above 100 (Gate 6 B's per-rating cap); a Reach-leaning bow with a G5 scope is clamped at 100 Reach, which is its trade;
- inside a grade, a dearer row never loses more maximum condition per repair than a cheaper one (G1 3, 3, 2; G2 4, 3, 2; G3 4, 3, 2; G4 3, 2, then the curios at 2; G5 3, 2, 1). So a dearer row buys durability, looks (family) or a trick, never points;
- trick rows (the six curios, $1.45M to $1.5M) are priced above every trick-free G4 row ($1.3M, $1.4M), inside the band.

The choice at each grade is family, not points: at G1 the $19.5k flintlock long rifle (leans Stopping power, 120 m, loud, 24 s reload) against the $21k recurve and $24k horse bow (lean Reach, silent, 1 s reload). At G2 the windlass crossbow hits hardest and reloads slowest; the long rifle reaches; the compound bow is silent. At G3 the compound bow (silent), the hunting crossbow (one held shot) and the percussion rifle (150 m, durable). At G5 the war bow (silent, Reach), the arbalest (cheapest G5, slow) and the big-bore (most durable).

**Street rows (G0; ED-302's ladder under F080).** Bands: S0 free; S1 $1 to $499; S2 $500 to $1,999; S3 $2,000 to $7,999; S4 $8,000 to $18,749 (just under the G1 safari band, so no street row shares a price with a graded one). A script compared every pair of street rows: no row is equal or better on every working key (reload, ready, range, noise, hit class, shots, loss per repair) at the same or a lower price, and rows with a family mechanic (bolas tangle, harpoon line, ring curve, stick return, blunderbuss cone, mortar arc, matchlock smoke, free stones) are never dominated, since no other row has the mechanic.

| Band | Rows, cheapest first | What each wins at |
| --- | --- | --- |
| S0 (free) | 0001 stone | Free, everywhere |
| S1 ($1 to $499) | 0002 sling $40; 0032 stars $85; 0021 blowgun $90; 0004 bolas $120; 0031 knives $160; 0003 staff sling $180; 0033 hatchet $220; 0038 returning stick $300; 0011 atlatl $350; 0061 pistol crossbow $450; 0035 javelin $480 | Sling: free stones, 40 m. Stars: fastest throw, six. Blowgun: silent at 15 m, carries Gate 26 darts. Bolas: tangles a runner. Knives: four fast throws. Staff sling: 55 m, medium hit. Hatchet: medium hit, durable. Stick: returns on a miss. Atlatl: 60 m silent. Pistol crossbow: holstered, held spanned. Javelin: 35 m, durable |
| S2 ($500 to $1,999) | 0051 self bow $600; 0034 ring $650; 0036 throwing spear $900; 0037 harpoon $1.4k; 0072 hand cannon $1.6k; 0052 longbow $1.8k; 0093 pepperbox $1.9k | Self bow: cheapest silent 50 m. Ring: bends round a corner. Spear: heavy silent hit. Harpoon: holds a target on the line. Hand cannon: heavy hit, cheapest gun. Longbow: 70 m silent. Pepperbox: six shots from a holster |
| S3 ($2,000 to $7,999) | 0081 flintlock pistol $2.4k; 0091 cap-and-ball revolver $3k; 0062 repeating crossbow $3.5k; 0071 arquebus $3.8k; 0083 musket $4.5k; 0084 blunderbuss $5.2k; 0092 heavy revolver $6.5k | Flintlock pistol: heavy hit from a holster. Revolver: six shots. Repeating crossbow: eight low-noise shots. Arquebus: 50 m heavy, the smoke screen. Musket: heavy at 50 m, faster than the arquebus. Blunderbuss: the 8 m cone. Heavy revolver: six heavy shots |
| S4 ($8,000 to $18,749) | 0073 hand mortar $9.5k; 0082 duelling pair $14k; 0101 air rifle $16k | Mortar: the arc over cover. Duelling pair: two heavy holstered shots, most durable. Air rifle: twenty low-noise shots at 80 m |

---

## F. Sources carried

| Source | What it asks of Gate 14 | Here | How |
| --- | --- | --- | --- |
| SB-001 The Armoury Codex (adopted; Appendix D) | Families 1 to 4's missile and powder weapons, each family its own handling; Codex +5% reload; prices free to $5M as C.6 tiers | Carried | A, B, D; F080 and C.6 tiers (ED-300, ED-302). The critics' one Fix ("tommy-pattern") is Gate 16's, not applicable here. "Kentucky long rifle" changed to "flintlock long rifle" (a real place as a model nickname; Gate 3 A2) |
| SB-076 The Odd Shelf (adopted; Gates 13, 14, 19, 28) | Curio contract per at-risk family; one family mechanic each; back shelf of G4 curios | Carried, changed | Gate 14 takes sling, bolas, atlatl, blowgun and the boomerang-style stick (whip, chain: Gate 13; tool weapons: Gate 19). Rows 0005, 0006, 0012, 0022, 0039, 0102 (ED-305) |
| SB-076 critic A's Fix: "add air guns, flare guns and disguised guns" | More at-risk families | Carried in part | Air guns: 0101 and 0102 (black-powder era pneumatic). Flare guns and disguised guns: Gates 19 and 15, which A2 names first for them (ED-305) |
| SB-076 critic B's Fix: G4 curios keep the half-share spread; unique spreads are G5 unique kit | Spread limit | Carried | Every curio spread is at most half a share (E); no curio is G5 |
| SB-076 critic C's Fix: a family mechanic is the curio's one trick, priced as one | Trick pricing | Carried | Each curio's mechanic is its trick, worth 1 or 2 points, priced above trick-free G4 rows. On store rows the mechanic is open-world handling only (B), never a competition trick |
| SB-063 The Street Card (declined) | A five-key open-world card on every row | Considered, not adopted | Its critics' Fixes are honoured where they touch this gate: no accuracy key (P5), durability bought only by price. The keys here are working keys for Gate 27 (ED-303), not the Street Card |
| SB-064 Band Edges (declined) | Non-point Edges; price Edged items higher | Considered, not adopted | The same need (a cheap item that wins a job) is met by family handling (noise, shots, carry, mechanics) in E's street check, with no Edge list |
| SB-003, SB-004, SB-007 (adopted) | Bench parts, Patina, ammunition | Linked | Provenance Yes on powder and graded rows (SB-004); parts at Gate 24; AMO.BOW at Gate 26 (ED-304) |
| XG-092 Every known weapon | Grounded catalogue at the stores by rank; Era 1 the story's | Carried | Every row; Gate 12 C's table: Gate 14's part done here (to mark at review) |
| XG-087 Section 9's weapons pass | Weapons and trunk inventory | Carried | Street and safari rows; carry per Gate 7 D1 |
| XG-042 The monster safari | Safari slot use from each hunt's door | Carried | SF and CU rows' `use_door` |
| XG-065 Citizen Strike; DOC-04 19.4 row 123 | The 1776 Flintlock, the Golden Flintlock | Carried | 0088, 0089 (ED-306) |
| XG-114 and GP-12 Troop 66 | No scout hurt; troop arms never offered | Carried | No row is a Troop 66 weapon. A 1776 Upset against a Troop 66 player in Citizen Strike scores as points only; no scout injury is scored or shown (Gate 6 A; ED-011) |
| GP-14 at-risk families | Every family covered | Carried | A |
| GP-02, GP-15 | Choice at every band; weapons in competitions | Carried | E; ED-300, ED-306 |
| Map ideas (Gate 1 E) | MI ideas landing in Gate 14 | None land | Gate 1 E lands no MI idea here. MI-063 (Floors) names "Gate 14 (street materials)": that is the map program's Gate 14, not this one; recorded, not carried |
| GDD named items | Bows, harpoons, thrown items | Carried or sent | The 1776 Flintlock and Golden Flintlock (0088, 0089). Harpoons as C.14 keys are Gate 18's harpoon guns (ED-307). 2 Fast 2 Familia's harpooning and the Manbun gang's thrown battery packs are faction gimmicks (Gate 21); the LARPers' prop broadswords and the Blood-Seasoned Skillet are Gate 13's |

---

## G. Decisions

| ID | Decision | Reason | Revisit |
| --- | --- | --- | --- |
| ED-300 | Bows, crossbows, long black-powder guns and the curios may fill Gate 6 D.7's safari rifle slot at G1 to G5 (SF, CU rows); every other row is G0 street stock | Gate 6 D.7 names the slot "rifle" but rates what it does (Stopping power, Reach); SB-001 makes weapons C.6 tiers; a graded bow gives the safari a silent choice at each grade | Gate 47 or 48 (XQ-69) |
| ED-301 | One family code (BOW); sub-families in `family_class`; serials grouped by sub-family in blocks of ten with gaps | Gate 10 A2 gives Gate 14 one family; A1 allows gaps to group lines | Gate 28 |
| ED-302 | Street ladder under F080: S0 free, S1 $1 to $499, S2 $500 to $1,999, S3 $2,000 to $7,999, S4 $8,000 to $18,749 | ED-212: a catalogue gate states the ladder where Gate 4 has no row; S4 stops below the G1 safari band so no street and graded row share a price | Gate 92 |
| ED-303 | `combat_stats` carries working keys `reload_s`, `ready_s`, `range_m`, `noise`, `hit_class` and `shots`, with harm as `more=PENDING:G27` | Acceptance 5 needs reload and handling per family now; Gate 27 owns the keys and may rename or retune them | Gate 27 |
| ED-304 | Arrows, bolts, darts, balls, caps, shells and spare reservoirs' contents are AMO.BOW rows (Gate 26); a thrown weapon is its own round, recovered by pick-up | Gate 10 A2: one AMO family per WPN family | Gate 26 |
| ED-305 | The Odd Shelf's Gate 14 families are sling, bolas, atlatl, blowgun, returning stick and antique air rifle; each has one back-shelf G4 curio with its family mechanic as its one trick; one per world (Limited) | SB-076 and all three critics' Fixes; GP-14 | Gate 28; Gate 43 (the contracts) |
| ED-306 | The 1776 Flintlock Musket is issued kit (G0, the Granny draft's one trick, returned after the match); the Golden Flintlock is filed here as a kept weapon with the same oddball trick and a provenance chain, never sold | Gate 6 C.6 and D.9; Gate 10 E1: a prize weapon is filed by what it is | Gate 71; Gate 22 (if it should be a legend) |
| ED-307 | The hand harpoon (0037) is a thrown weapon, not a C.14 key; the Megalodon's harpoons are Gate 18's harpoon guns | Gate 10 B4 and ED-213 file harpoon guns at WPN.EXP | Gate 18; Gate 49 |
| ED-308 | Store: PENDING:G23 for the arms counters; the Poacher's Butcher Shop (Gate 3 E2, cleared) for graded rows; the Odd Shelf for curios | Gate 23 names the arms trade's stores; Gate 10 E1 forbids older store names | Gate 23 |
| ED-309 | `era_1` is "The story's" for every grounded row and "Nothing" for Citizen Strike's; nothing in the family is above the Era 1 line | Gate 8 C: XG-092 (the story's grounded weapons are World), XG-065 (Nothing) | Gate 94 if the story uses a row |

---

## H. Questions

| ID | To | Question | Working assumption |
| --- | --- | --- | --- |
| XQ-69 | Rachel | May a bow, crossbow or black-powder rifle fill the safari "rifle" slot (Gate 6 D.7), so a hunter can take a world boss with a graded bow? | Yes (ED-300); keys stay required whatever the weapon (C.14) |
| XQ-70 | Rachel; story thread (19.4 row 123, parked) | Is the Golden Flintlock one per world, or one per player who beats Gill Bates in a shared world? | One per world, Unique (0089); a later winner gets F062's pot only |
| XQ-71 | Map thread | Where does Ottilie Varnes's Odd Shelf stand: a new site or a stall inside an existing one? | Found, site pending the map thread; no row depends on the site |

---

## I. Links

Gates 6 (slot, grades, tricks, wear), 10 (schema), 13 (melee: a blade thrown and swung is filed at MEL, A2's first), 17 and 18 (boss keys), 19 (sedatives, flare and tool weapons), 20 to 22 (ext keys), 23 (makers, stores), 24 (sights, strings, spare cylinders), 25 (finishes), 26 (AMO.BOW), 27 (harm keys), 28 (balance sheet), 43 and 46 (Curio contracts), 47 to 49 (safari), 70 (the duelling society uses 0082), 71 (the oddball counter), 92 (markups, ladder check).

---

## Record (author's self-check)

| Item | Result |
| --- | --- |
| **K1** | 51 rows; every Gate 10 field resolved for every row through C's field map and the row table (script expansion: 45 B2 and B3 fields and 11 ext keys per row, all present; no cell with a value and a token). PENDING only in fields other gates own: `maker` (G23), `store` (G23), `web_markup` (G92), `combat_stats` harm (G27) |
| **K2** | A's list covers every item of the roadmap's deliverable (slings, bows, crossbows, thrown blades and spears, atlatl, matchlock, flintlock, blunderbuss, the 1776 Flintlock, cap-and-ball) and SB-001 families 1 to 4's missile and powder weapons, plus SB-076's families |
| **K3** | E: graded rows inside Gate 6 G's bands, points at the grade's share, spreads within half a share, durability bought by price, tricks priced above trick-free rows; street rows checked pairwise, none dominated |
| **K4** | Every name is a kind or a historic generic term (longbow, flintlock, arbalest, pepperbox, blunderbuss). No maker or model name; "Kentucky" dropped. GDD names kept (XS-01). Odd Shelf and Ottilie Varnes: working, to Gate 3's screen |
| **(5)** | B gives reload, ready, range, noise, handling model, skill rewarded, failure tell, economy and era for each of the ten sub-families |
| Phase 2 rule | Each family's handling model, economy place and era: B |
| C0 a | Depth paragraph in B; numbers, not adjectives |
| C0 b | No contradiction found with Gates 1 to 12, story row 123 or the map; Golden Flintlock's count put to XQ-70 |
| C0 c | XG and 19.4 rows on every row; nothing above the Era 1 line (ED-309) |
| C0 d | F080, F001 to F005, F039, F062 and Gate 6 G's ladder used as written; the street ladder stated (ED-302) |
| C0 e | K4 |
| C0 f | R-8: no row describes harm to a minor; no Troop 66 row; Troop 66 in Citizen Strike scores points only |
| C0 g | F: SB-001 and SB-076 with every Fix; SB-063 and SB-064 considered; no MI idea lands here |
| C0 h | XQ-69 to XQ-71 marked as working assumptions, not decided |
| C0 i | Gates 6, 8 and 10 read at their current versions; DOC-04 row 123 from the export of 9 Dec (pending, R-9) |
| C0 j | No competition added. The 1776 Upset keeps the GDD's feel (a point-blank musket ball steals the table pot); Gate 71 writes its broadcast moment |
| C0 k | Troop 66: XQ-11's working assumption held (F, XG-114) |
| C0 l | No chore: no cleaning or upkeep loop; reload is a timed input in the fight, repair is a store or bay visit (Gate 6 E); a lit match and a reservoir refill need no input |


## Gate 14 passed (attempt 1, 10 December 2026)

Attempt 1 (`reviews/gate-14/findings_a1.md`, fresh critic, Opus 5.5 max, 02:10Z to 02:47Z): **PASS**, 0 required, 18 minor (XF-648) and 5 optional (XF-649). The minors wait for Gate 28's arms integration or the Gate 98 repair pass. M-17 (the grade rule read differently from Gate 13) is Gate 28's to settle (ED-314).
