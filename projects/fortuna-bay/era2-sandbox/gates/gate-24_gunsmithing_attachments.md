# Gate 24: Gunsmithing and attachments: the Bench *(catalogue and spec)* (version 2)

> **Placeholders (program R-10).** Every price, fee, time, step, percentage, distance, wear figure and count in this gate is a tuning placeholder, marked once here. Each figure is still consistent: one price per item everywhere (no part shares a price with any priced row of Gates 13 to 22, and no row of Gates 13 to 23 moves), every band, tier, spread, lean and dearer-row step in F is checked by script against the rows in E, and every handling step stays inside Gate 6's ranges (B's per-rating cap of 100; E's condition curve; G's wear ±50%).

**What this gate is.** A catalogue and a spec. The catalogue is every attachment row (family `ATT`): game objects with a stat card (slot, what they move and by how much, what they cost in another stat, price, door, carry, durability). The spec is the Bench (adopted SB-003) as a game system: bench slots per weapon group, fitting time and cost, the test range, build sheets, and the NPC smiths. Every part changes handling as numbers on the weapon's card (controls and timings), never as real-world construction detail. Patterns are named by kind and era only.

**Owns.** One serial block (Gate 10 A1; ED-457):
- **ATT.\*.0001 to ATT.\*.1499**, every row of catalogue `ATT` (Gate 10 A2: "ATT attachments (24)": OPT, MUZ, BRL, GRP, STK, MAG, UBR, LGT, "Gate 24 may add"). This gate adds seven families: **HGD** handguards, **TRG** triggers, **BWS** bow and crossbow strings, **EDG** melee edges and heads, **BAL** melee balance weights, **PRX** prototype parts, **FLD** field repair kits (ED-457). Serials are grouped by family in blocks of a hundred (OPT 0001 to 0099, MUZ 0101 to 0199, and so on), with gaps inside a block by sub-family (A1 allows gaps).

There are **103 rows** in 15 families: 74 street parts (ST), 10 graded safari scopes (SF), 6 contraband parts (CX), 10 prototype parts (PX), 2 field kits (FK) and 1 found part (FD). The gate also owns:
- the **bench card** (SB-003's six stats as steps on the weapon's card) and its working keys (ED-458);
- the **parts ladder** P1 to P6 under F084 (ED-459);
- **bench slots** per weapon group, fitting time, labour and bench levels (ED-461);
- **Legality** of a build, as Gate 23 D7's frisk table reads it (ED-462);
- the **test range** and **build sheets** (ED-463);
- the **NPC smiths** and their jobs (ED-464);
- part **wear and repair** routes, and SB-074's split part (ED-465);
- the reading of SB-002's **cross-house adapter** (ED-466);
- the Bench side of **MI-132** (patent builds) and **MI-133** (the spotter's scope), and prototype parts on Gate 20's Mk. slots, line by line (ED-467, ED-494);
- the **bayonet** and parts in competitions (ED-468).

**Does not own.** The weapons the parts fit (Gates 13 to 22) and every fixed fact on their cards (ED-316, ED-336, ED-368); makers, counters, frisk odds, fences and heat (Gate 23); finishes, skins, engraving and Patina (SB-004, Gate 25; MI-075's Little Italy engraver is Gate 25's, not a smith here); ammunition, prototype cells and loads (AMO, Gate 26; ED-401); open-world harm values (`combat_stats` harm, Gate 27); the alert model that reads the noise radii (Gate 45); web markups (Gate 92); the cross-catalogue balance sheet and unowned types (Gate 28); the Citizen Strike operator rigs (DOC-04 19.4 row 123, Gate 71's KIT.CSK); the base bay's build cost (Gate 5's base tiers and Gate 4 E1).

**Needs (roadmap entry 24: Gates 13 to 23).** Gate 13 passed (version 4, ED-447); Gates 14, 15, 16, 17, 19 and 20 passed; Gate 18 passed at its post-park attempt 3 (version 3, ED-456); Gates 21 and 22 passed; **Gate 23 passed at version 3 (attempt 3, ED-487).** Version 3 added D6's selling fences and the hijacked-crate photo lead; the fences' buying shares this gate cites (A4) are unchanged. Every Gate 23 fact used here (houses, counters, D7's frisk table, D6's fences, ED-455) is cited by section; if Gate 23 changes at review, the places to recheck are A5, A8, A12 and the `maker` and `store` columns (L).

**Read for this gate (10 December 2026, branch era2-program):** `01_roadmap.md` (C0, K1 to K4, the Phase 2 preamble, the Spec gates paragraph, entry 24); `00_program.md` R-4, R-8, R-9, R-10; this gate's brief (`working/author_brief_g24.md`); Gates 13 to 23, every row table and field map, with their critic reports in `reviews/gate-13` to `reviews/gate-23` (Gate 13 a1 and a2 R-1; Gate 14 a1 M-1 to M-18; Gate 18 a2 R-1; Gate 19 and Gate 20 a1 minors); Gate 2's template (fields 1 to 29) and addendum; Gate 3 A2, A5, E1, E2, XO-12, XS rows; Gate 4 B, E1, F001 to F005, F043, F080, F084, F088, I1, I6, I8; Gate 5 T5 and G; Gate 6 B, C.6, D.7, D.9, E, G; Gate 7 D1; Gate 8 B3, C (XG-097, XG-137); Gate 9 (trading between players); Gate 10 A1 to A3, B1 to B4, C, D, E1 to E4; Gate 12 C (XG-097, XG-137) and G (GP-11); `04_decisions_log.md` (ED-060, ED-124, ED-292, ED-299, ED-316, ED-323, ED-336, ED-341, ED-359, ED-360, ED-367, ED-368, ED-370, ED-372, ED-374, ED-385, ED-395, ED-398, ED-401, ED-407, ED-417, ED-452, ED-455, ED-456); `CROSS_THREAD_QUESTIONS.md`; `working/conflict_register.md` (XC-01 to XC-14); `working/sandbox_idea_ledger.md` (SB-002, SB-003, SB-006, SB-007, SB-063, SB-064, SB-066, SB-068, SB-074 with every critic line); Appendix D (SB-003 full text); Gate 1 E and Gate 2's addendum (map ideas); the map idea ledger (MI-075, MI-132, MI-133 with their Fix lines); GDD v2.12 (pdftotext: C.6, C.8, C.9, C.14, p22) and Appendix C; DOC-04 19.4 (rows 100 and 123; export of 9 Dec, pending under R-9). **Version 2 also read:** `working/fix_brief_g24_v2.md`; `reviews/gate-24/findings_a1.md` in full; Gate 20's per-line table (B), Mk. table, L28, L109, L160, L216 and rows WPN.PRO.0001 to 0094; Gate 26's AMO.PRO rows (in revision; read, not edited); Gate 13 L23; Gate 16 A (LV, BL); Gate 17 B (LM, MM, HM), L67, L68 and the EL rows; Gate 18 A (MO, FL, NC, RW), L196, L220; Gate 19 A (LSL sub-families and their gun rows); `04_decisions_log.md` ED-222, ED-395, ED-407; `working/conflict_register.md` to its last entry.

---

## A. The Bench (the spec)

### A1. The bench card

SB-003 puts six stats on a build: **Weight, Balance, Heat, Noise, Reliability, Legality**. Here they are steps on the weapon's own card, written in each part's `combat_stats` as `wgt`, `bal`, `heat`, `nse`, `rel` (signed steps, + is better for the player) and `legal` (Yes or No). A build sums its parts' steps; each stat is clamped at −3 to +3 per build, so stacking parts cannot run a stat off Gate 6's ranges. What one step does, as a control or a timing (working values for Gate 27):

| Stat | One step means | Clamp's reach | Rating effect |
| --- | --- | --- | --- |
| Weight (`wgt`) | ±0.04 s on ready (drawn to aimed, SB-003's aim-down-sights time); −1 step is a heavier gun. SB-003's sprint effect is not used: sprint is set by the carry place (Gate 7 D1), a fixed fact (ED-316) | ±0.12 s | None |
| Balance (`bal`) | ±8% on the recoil climb and the aimed sway pattern | ±24% | None |
| Heat (`heat`) | ±10% heat build. Acts only on a row that heats: Gate 17's machine guns (LM, MM, HM; their barrels heat, Gate 17 B and L68) and every row with `heat_s` (Gate 18's RW rows; Gate 20's CL, DE burning-laser, AD and EX rows), where each + step lengthens `heat_s` 10% (sustained fire or a held beam before an overheat or a cook-off). No part carries a Heat step for a row that cannot heat (ED-495) | ±30% | None |
| Noise (`nse`) | ±15% on the weapon's alert radius, which is also how far a shot raises C.13's Crime Level (SB-003). Working radii by Gate 15 to 18 noise class, for Gate 45: Silent 0 m, Low 20 m, Loud 120 m, Very loud 300 m | ±45% | None |
| Reliability (`rel`) | Scales Gate 6 E's failure chance below 30% condition: −15% per + step, +25% per − step; and the harsh-place wear (rain, sand, sewer) at most ±50% (Gate 6 G) | Never below 0, never above twice Gate 6 E's figure | None |
| Legality (`legal`) | No on any one part makes the whole build illegal (A5) | — | None |

**Claims of other gates.** A "fastest", "loudest" or "only" claim in Gates 13 to 22 is about the bare row as sold, and stays true there; a build is the player's own copy, and its numbers show on its build sheet, not on the row. **What a part never changes (ED-460).** The weapon's fixed facts stay its gate's: a family's action, follow-up time, range class, noise class, hit class (Gate 18 ED-359 and Gate 19 ED-385 damage classes), `modes` (ED-341), carry place, and, for melee, reach class, parry window and tempo (ED-292, ED-316, ED-336, ED-368). A part moves numbers *inside* a class: `noise_step=-1` lowers the weapon's alert radius one class's worth for Gate 45's alert model but leaves its noise class on the card; `range_pct` moves effective range inside its range class; a magazine part changes the load carried, not the family's magazine fact on the row. The three parts that come closest to a fixed fact are logged with XC-16: suppressors (noise), the 20-round box for RFL.0001 and the drum (load), and the smiths' fire-mode and calibre jobs (A8).

**Competition ratings.** Gate 6's ratings are never moved by a street part. Only the graded safari scopes (SF rows, A13) carry `rating_points`, in Gate 6 D.7's scope slot.

**Melee lean notch (ED-496).** Gate 13 L23 lets a row's `lean` move at most half of one key's share, toward Power or Pace (or none, Even). One notch (`lean=Power +1 notch` or `Pace +1 notch`) moves a quarter of one key's share from one key to the other, so the card's total never changes. A build's lean is the row's lean plus its parts' notches, clamped at Gate 13's half share either way, as the six steps are clamped above: on an Even row one notch gives a quarter-share lean and two give the full half share; on a row that already leans the full half share the same way, a notch adds nothing (the lane card shows its arrow flat), and an opposite notch takes the lean a quarter share back toward Even. A notch never moves reach class, parry window or tempo (fixed facts, ED-292).

### A2. Working keys (ED-458)

Function keys in `combat_stats` after the six stats, read by Gates 27 and 45 (all working):

| Key | Meaning | Key | Meaning |
| --- | --- | --- | --- |
| `zoom` | Optic magnification (1x is a dot sight) | `ready_d` | Change to ready time, s |
| `reload_d`, `reload2_d` | Change to reload time; `reload2_d` the second reload only (a coupled pair) | `reload_s`, `reload_pct` | Reload time set to s; or changed by % |
| `first_d` | Change to the first shot's trigger time, s | `range_pct`, `range_m` | Effective range, % or m, inside the range class |
| `group_pct` | Aimed spread, % (− is tighter) | `noise_step` | −1 lowers the alert radius by one noise class's step for Gate 45; noise class unchanged |
| `cone_pct` | Shotgun cone width, % | `shots`, `shots_pct`, `shots_d` | Load carried: set, %, or added rounds |
| `light_m`, `laser`, `hip_pct`, `seen_m` | Light reach; laser dot; hip-fire spread; distance at which others see the light or dot | `brace`, `deploy_s` | Bipod or tripod brace; time to set it |
| `ugl` | Takes the WPN.EXP.0012 launcher | `melee`, `card`, `lean` | Melee move a part adds; its Gate 13 card; a melee lean notch (Power or Pace; A1, ED-496) |
| `disarm_pct` | Chance to be disarmed, % | `wear` | Change to wear per fight |
| `night`, `day` | Works at night; works in daylight | `flare`, `heatsee`, `range_vis_m` | Whites out at a flash; shows heat; how far it shows |
| `hold` | A holdover ladder (drop marks) | `pins` | Bow sight pin distances |
| `flash` | Muzzle flash: Hidden, Bigger | `rail` | Opens a second under slot (A3) |
| `harsh` | Harsh-place wear sealed out | `cell_pct`, `cool_pct`, `paint_pct`, `charge_pct` | Prototype: shots per Gate 26 cell, cool-down, target-paint time, charge time, % |
| `restore`, `input_s`, `max_cost` | Field kit: restores to; the timed input; maximum condition it costs | `needs`, `wet`, `draw` | Needs another part; holds when wet; draw speed |
| `modes` | Only on a smith job's result (A8), in ED-341's values | `clear_d` | Prototype: change to Gate 20's `clear_s` (time to clear a failure), s; never below 0.5 s (ED-494) |

No part carries a `damage_class` or harm key (those are Gates 18, 19 and 27's).

### A3. Bench slots by weapon group (ED-461)

SB-003 gives a firearm "up to ten slots: barrel, muzzle, handguard, underbarrel, stock, grip, trigger group, magazine, optic, ammo". Ammo is SB-007's slot: the load fitted is a Gate 26 AMO row, so this gate writes no ammo part and the column is left out below; every other SB-003 slot is a column. Light shares Under (SB-003 has no light slot), and string, head, pommel and cell are the same idea on bows, melee weapons and prototypes. A long gun with a rail handguard is the one group past SB-003's ten: ten bench slots (optic, muzzle, barrel, handguard, two Under, stock, grip, trigger, magazine) plus ammo, eleven in all; the second Under is this gate's change to SB-003 (ED-495; H). A bench slot holds one part. The slot list is the weapon group's, read from the row's family and sub-family codes (Gates 13 to 20). Loose kit (speed loader, spare cylinder, field kit) and two parts that ride on another part (the sling on its swivels, the cheek riser on the stock) take no slot.

| Weapon group (rows) | Optic | Muzzle | Barrel | Handguard | Under | Light | Stock | Grip | Trigger | Magazine | String | Head | Pommel | Cell |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Handguns (HGN) | Yes | Yes (not RV) | Yes | — | Machine pistols (MP) | Yes | MP, and pistols with a stock lug | Yes | Yes | Yes (RV: loose loaders) | — | — | — | — |
| Long guns (RFL; HVY except HM; Gate 17's EL key rows included) | Yes | Yes (not RFL.0006 or HVY.0105, whose gates say no muzzle part) | Yes | Yes | Yes (two with a rail handguard) | Shares Under | Yes | Yes (wrap) | Yes | Yes | — | — | — | — |
| Heavy machine guns (HVY HM) | Yes | — | — | Yes (heat shield) | Yes (tripod) | — | — | — | — | — | — | — | — | — |
| Black powder (BOW ML, FL, CB, PN) | Period, or a rail scope | — | Period | — | Bayonet only (FL) | — | Period | — | Period | Spare cylinder (loose) | — | — | — | — |
| Bows and crossbows (BOW BW, XB) | Bow sights, or a rail scope | — | — | — | — | — | Crossbows (period stock) | Bow grip | Crossbow release | — | Yes | — | — | — |
| Launchers (EXP RL, GL, RC, HG, VW, FL and NC; Gate 18's key-class rows included) | Dot sights | — | — | Shroud (not GL) | — | — | — | — | — | — | — | — | — | — |
| Less-lethal guns (LSL KI, NL and FG; IR 0023, 0024; DG 0051 to 0053; SG 0002, 0003) | Yes | KI only (chokes, shotgun suppressor) | — | — | — | Yes | — | — | — | — | — | — | — | — |
| Melee (MEL; LSL BT, TL; SG 0001, 0005) | — | — | — | — | — | — | — | Yes (wrap) | — | — | — | Yes | Yes | — |
| Prototypes (PRO) | — | — | — | — | — | — | — | — | — | — | — | — | — | One per Mk. step: Mk. 0 none, Mk. I one, Mk. II two, Mk. III three (ED-395); A11 lists the parts per line (ED-494) |

**No slots:** Thrown weapons and every BOW SL, AT, BG, TH row; explosives and throwables (EXP grenades, charges); faction arms (FAC, ED-407: "no Bench slot at any Mk."); legends (LEG, ED-417); Gate 18's mortars (MO, WPN.EXP.0031 to 0033: indirect fire from a bubble or a range drum, so no sight, shroud or other part reads a real stat; this narrows Gate 18 L196 for MO only, ED-497, XC-23); C.14 boss keys of other gates, except Gate 17's EL rows (Gate 17 L67: every row takes Bench parts) and Gate 18's key-class rows, the NC included (L196), which take their group's parts (a part never changes a key's finishing hit, its kind or its Sign); the LSL sprays and pole syringe (IR 0021, 0022; DG 0054) and every LSL EP and PR row (props and improvised arms); Troop 66 arms do not exist as rows (R-8).

Each part's `applies_to` names the families (and sub-families in brackets) it fits; a part fits only a row that its `applies_to` names and whose group has that slot, so the slot table is the ceiling and `applies_to` narrows it. **Shared slots.** On a long gun without a rail handguard, Under holds one fore-grip, bipod, clamp *or* light (UBR and LGT share it; F2); a rail handguard (HGD.0301) opens a second Under slot. On a melee weapon, Head holds one EDG part *or* the BAL head weight (F2).

### A4. Fitting (ED-461)

- **Who can fit what (`bench_level`).** *Hand*: the player fits it anywhere, at no cost, with a 2 s hold (a sling, a light, a grip wrap, a magazine). *Bench*: the player fits it at any bench they can reach: free at their own Medium or Large base bench (Gate 4 F043), or for 15% of the part's price as labour at any of the nine arms counters (F043's store fitting). *Smith*: one of the smiths in A8 fits it (barrels, match triggers, the heavy prod).
- **Any counter fits any house's part.** Labour is the same 15% at every counter. No part is house-bound (A12).
- **Time.** A Hand or Bench fit is a 2 s hold per part at the bench (no menu chore; the build sheet in A7 fits a sheet's Hand and Bench parts in one hold of 2 s per part). A Smith-level part is always fitted by a smith, from a sheet or not, at A8's time and labour (ED-498).
- **What the player sees.** Fitting a part shows an arrow on each stat it moves at once; the numbers read "??" until the build is tried on a test range (A6). Fitted parts show on the weapon in the world (SB-003).
- **Removing a part** is a 2 s hold; the part goes to the backpack (Gate 7 D1) or the base locker. Gate 4 I1's "car and gun parts you remove: 40% of the part's price; its colour" is the resale at any arms counter; a fence pays the pawnshop's 30%, or 40% at the others (Gate 23 D6's shares, capped at I1's 40% for a loose part).
- **Parts are physical** (SB-003): bought parts come boxed from the counter or by web crate; a weapon dropped by a rival (Gate 23 D3's drops) or stolen comes with its fitted parts and its build sheet, as C.9's pink-slip rule has a car's.
- **Stolen and found parts** (C.9): a part taken from a dropped or stolen weapon keeps Gate 6 E's hidden condition roll (30% to 100%) until it is tested on a range.

### A5. Legality and frisks (ED-462)

Legality reads a build against the weapon's papers. A counter row as built (Gates 13 to 22) is what its papers describe, so a papered row passes whatever its noise or `modes`: Gate 16's integrally suppressed SMG (RFL.0006) and Gate 16's short-barrel carbine (RFL.0074) are legal as sold. A change the papers do not list is what SB-003's Legality catches (SB-003 names select-fire work, suppressors and short-barrel conversions). So a build is **legal** when every fitted part has `legal=Yes` and no Illegal smith job (A8) has been done on it. One part with `legal=No` (the five suppressors, MUZ.0101 to 0105; the short barrel conversion, BRL.0201) makes the build illegal, and so do the smiths' Illegal jobs (A8). Gate 23 D7's frisk table reads this: a papered, legal build passes; papers never clear an illegal build; an unpapered weapon or an illegal build is confiscated with a 10% fine of the row price, and 20% where the part's `sold_where` is Web (contraband, Gate 10 E2). The six CX parts are **contraband**: sold on the web only, never at a counter, delivered to a base (E3), so the arms counters never sell or fit them. The five suppressors are Bench level: the player fits them at their own base bench, or Old Man Kessock does. The short barrel conversion (BRL.0201) is Smith level, and Kessock is the only smith who takes CX parts, so only he fits it (A4, A8; ED-498). A fitted part never changes the weapon's frisk look (Gate 23's Plain or Marked house look); only Legality counts at a frisk. XQ-100 asks Rachel whether suppressors and short barrels stay web-only.

### A6. The test range (ED-463)

A menu-free place to try a build. **Where:** a lane at each of the nine arms counters, one at the Poacher's Butcher Shop (scopes only), and a lane the player may build at their own Medium or Large base (Gate 5's base tiers; free, no row). **How:** fire one full magazine or 10 shots at the lane's steel plates at 10, 25, 50 and 100 m (bows: 20, 40, 60 m; melee: a hanging bag). The "??" on every stat in A4 fills in with numbers, and the lane's printer hands over a card (a physical printout, not a menu) with what SB-003 lists: a muzzle-speed figure (shown for flavour; it sets nothing), the group size at 25, 50 and 100 m, the recoil trace and the heat curve, plus the build's ready time and noise radius. The base lane is SB-003's "every base workshop"; SB-003's "every SB-002 showroom" is read as Gate 23's nine counters (SB-002 was declined and Gate 23's counters stand in its place). **What it does not do:** it reveals and ticks nothing on a prototype's Mk. Trial Card (Gate 20 ED-395: "SB-003's test range reveals and ticks nothing"; SB-066 critic B's Fix is already met there), and it never tests a weapon's hidden failure figure. The XQ-101 sites are the map thread's.

### A7. Build sheets (ED-463)

A build sheet is the saved list of parts for one weapon row. The player saves a sheet at any bench once the build has been tested; a sheet travels with its weapon, and a weapon on a pink slip carries its sheet with it (C.9: "builds are saved and travel with a pink slip"). A sheet can be copied to the crew Locker for crewmates, or sold player to player under Gate 9's trade rules; the sheet carries no parts, only the list (the buyer must own or buy each part). Fitting from a sheet is one 2 s hold per Hand or Bench part; the sheet's Smith-level parts still go to a smith, at A8's time and labour, and the sheet marks them "smith" until they are fitted (ED-498). **Famous sheets** are found as loot, already tested: the Eclipse sicario's carbine sheet, the Docks cold-weather rifle sheet, the sewer gun sheet and the Alibi quiet pistol sheet (SB-003's four). Each is a list of rows in E; a quiet sheet lists a CX part, so it is illegal to fit (A5).

### A8. The smiths (ED-464)

Five smiths fit Smith-level parts and run the jobs below. Four stand at the made-to-order counters of Gate 23 (Tallis & Bramwell, Calavera Armas, Tsurugi Kōsaku, Liberty Hollow); the fifth is SB-003's old man, renamed. All names are working, to Gate 3's screen.

| Smith | Where | Takes | Note |
| --- | --- | --- | --- |
| Edmund Sallow | Tallis & Bramwell counter, Billionaire Cliffs | Precision: match barrels, match triggers, long-range scopes | Fits BRL.0232 (the only one who does; a two-day fit) |
| Rosario Quintal | Calavera Armas counter, Latin Town | Handguns, machine pistols, carbines | |
| Kenji Moribe | Tsurugi Kōsaku counter, Little Okinawa | Blades, melee parts, carbines | |
| Dale Pardee | Liberty Hollow counter, beside the Trailer Park | Long guns, shotguns, bows and crossbows | |
| Old Man Kessock (Abel Kessock) | The Iron Cradle lockup: a separate room across the yard behind Copperbend's machine shop, not Gate 23 D10's calibration lab, which stands behind the same shop (this gate's own place, a note for Gate 23's owner, ED-499; the site is the map thread's, XQ-101) | Anything, papered or not; fits CX parts; cash only (any colour), no questions; every job takes 2 in-game days | SB-003's "Old Man Pryce", renamed: the name matches an old-man gym leader of a real game series (Gate 3 A5) |

**Jobs** (prices are a share of the weapon row's price, any cash; the weapon is left with the smith for the job's time):

| Job | Who | Cost | Time | Result on the card | Legality |
| --- | --- | --- | --- | --- | --- |
| Fit a Smith-level part | Any smith whose list takes it | 15% of the part's price (F043) | 1 day (Kessock 2; BRL.0232 2, Sallow only) | The part's steps | The part's |
| Calibre change, inside the weapon's own Gate 26 round family | Sallow, Quintal, Pardee, Kessock | 25% | 2 days | The weapon takes a sibling load of its AMO family; no fixed fact moves | Legal |
| Built-in quiet barrel | Kessock only | 40% | 2 days | `noise_step=-1`, `range_pct=-15`; closes the Muzzle slot | Illegal |
| Fire-mode job | Kessock only | 25% | 2 days | `modes` moves one value along ED-341's list (Semi to Semi/Burst, or Semi/Burst to Semi/Auto), on Gate 16 and 17 modern long guns and Gate 15 SA rows only | Illegal (XC-16) |
| Smith repair | Any smith | 45% of the weapon's or part's price, scaled by condition restored | 1 day (Kessock 2) | Restores condition; maximum loss is the row's mlpr − 1, at least 1 (A9) | — |

**Queue.** Each smith works one job at a time for the player; a second job waits for the first to finish (SB-003's "a specialty and a queue"). Rows of Gates 20 to 22 take no smith job (Gate 20's Mk. ladder, ED-407, ED-417). The smiths' jobs never change a row of Gates 13 to 23: they change one copy the player owns, recorded on its build sheet.

### A9. Wear and repair of parts (ED-465)

- **Wear.** A fitted part wears with its weapon at the part's `wear_per_use`: street parts 1% per fight (ED-299, ED-323; inside 1% ±50% for Gate 6 G), suppressors 1.5% per fight, graded scopes 0.5% per hunt (Gate 6 D.7's rifle wear).
- **Condition.** A part's steps follow Gate 6 E's curve: full at 70% condition and up, half at 30% and below. A part never rolls its own failure; its `rel` step scales the weapon's (A1). Every part shows one tell below 30% (a fogged lens, a rattling muzzle part, a slipping wrap).
- **Repair routes**, each costing maximum condition as Gate 6 E says:

| Route | Where | Cost | Maximum condition lost |
| --- | --- | --- | --- |
| Base bay | Own Medium or Large base bench | 15% of new price, scaled (Gate 6 E) | The row's `max_loss_per_repair` |
| Store | Any arms counter | 30%, scaled (Gate 6 E) | The row's mlpr |
| Smith | A8 | 45%, scaled | mlpr − 1, at least 1 |
| Field kit | Anywhere, a 6 s or 8 s timed input | The kit (FLD.1401, $1,190; FLD.1402, $2,360) | 1 (SB-074's No-critic Fix) |

A field kit restores a G0 weapon or part to 30% only, never above, so it gets a broken gun working, not a good one. Graded rows (G1 to G5) and Gates 20 to 22's rows take no field kit. "Smith" is not a Gate 10 `repair` value, so a smith repair files as `Store` (the smith stands at a counter or at the lockup). The smith and kit routes are SB-074's Last Thirty, which is split (XQ-65); if Rachel declines it, the two FLD rows and the Smith route go, and no other row changes (XC-17).

### A10. Patent builds and the spotter's scope (ED-467)

- **MI-132 (the Model Room's patent schematics).** Gate 20 ED-398 says the schematics are built at SB-003's Bench for money and file in their kind's family. Here: a schematic is built at the player's own Medium or Large base bench for 50% of the built row's price (1 in-game day), or by Edmund Sallow at Tallis & Bramwell for 65% (2 days). The build is the row of that kind in its own gate; kinds with no row (volley gun, harmonica gun, turret pistol, knuckle-duster pistol) are Gate 28's to add (ED-398), and this gate builds nothing until a row exists.
- **MI-133 (the disappearing guns).** The range tables painted on the plotting-room walls "make a spotter's scope finish". Reading: an instant photo of one battery's painted table, taken at the battery, plus any scope bought anywhere, makes **ATT.OPT.0051, the coast-battery spotter's scope**, at any bench (Craft). Six batteries, six tables, six copies (Limited 6). It adds a holdover ladder matched to one gun (`card=one gun`); XQ-102 asks the map thread and Gate 25 whether "finish" meant a part (this reading) or a cosmetic finish (Gate 25's).

### A11. Prototype parts and Mk. slots (ED-467, ED-494)

The PRX family fills a prototype's Cell slots: one per Mk. step (Mk. I one, Mk. II two, Mk. III three; ED-395) on every one of Gate 20's ten lines. Every Mk. I to III row can fill all its slots, so ED-395 is not narrowed for any line. A slot holds one part; a weapon takes at most one housing and one jacket, and never the same row twice. Cells and loads stay AMO.PRO (Gate 26, ED-401): PRX.1301 and 1302 are **housings** that hold the line's Gate 26 cell or power pack, so they fit only the four lines whose load is one (EM, DE, SN, AD; Gate 20 L216 and Gate 26's AMO.PRO rows). **Jackets** fit only rows with `heat_s` (A1's Heat): the caseless carbine's cook-off (`heat_s` 6, no `cool_s`, so its jacket PRX.1313 moves Heat only), and the burning laser, the heat-beam projector and the exoskeleton cannon (each with `heat_s` and `cool_s`). **Firmware** reads only keys that every row of its `applies_to` has. Every cost and gain on a PRX row is a real stat on every line its `applies_to` names (checked by script against Gate 20's rows; Record).

| Line (Mk. I to III rows) | Load (Gate 20 L216) | Parts that fit, and the stat each reads on this line | Mk. III's three slots, for example |
| --- | --- | --- | --- |
| RB rocket-bullet pistol (0002 to 0004) | Rocket-bullet round | 1323 (`clear_s`; reload), 1324 (sway and climb; first shot), 1325 (reload; wear failure) | 1323, 1324, 1325 |
| CL caseless carbine (0012 to 0014) | Caseless block | 1313 (`heat_s` 6 to 7.2 before a cook-off; ready), 1323, 1324 | 1313, 1323, 1324 |
| FL flechette rifle (0022 to 0024) | Flechette round | 1323, 1324, 1325 | 1323, 1324, 1325 |
| SR stacked-round block gun (0032 to 0034) | Stacked barrel block | 1323, 1324, 1325 | 1323, 1324, 1325 |
| EM hand coilgun (0042 to 0044) and shoulder railgun (0046 to 0048) | Coil slug and cell; rail slug and cell box | 1301 or 1302 (shots per cell; swap or ready), 1322 (`charge_s`; cell), 1323, 1324 | A housing, 1322, 1323 |
| DE laser dazzler (0052 to 0054) | Dazzler cell | 1301 or 1302, 1323, 1324 | A housing, 1323, 1324 |
| DE burning laser (0056 to 0058) | Beam power pack | 1301 or 1302, 1311 or 1312 (`heat_s` 4, `cool_s` 6; ready), 1323, 1324 | A housing, a jacket, 1323 |
| SN acoustic cannon (0062 to 0064) | Acoustic cell | 1301 or 1302, 1323, 1324 | A housing, 1323, 1324 |
| AD heat-beam projector (0072 to 0074) | Heat-beam power pack | 1301 or 1302, 1311 or 1312 (`heat_s` 10, `cool_s` 8), 1323, 1324 | A housing, a jacket, 1324 |
| GD guided-round carbine (0082 to 0084) | Guided round | 1321 (`paint_s`; sway; reload), 1323, 1324, 1325 | 1321, 1323, 1325 |
| GD airburst launcher (0086 to 0088) | Airburst grenade | 1323, 1324, 1325 | 1323, 1324, 1325 |
| EX exoskeleton autocannon (0092 to 0094) | Cannon belt | 1311 or 1312 (`heat_s` 8, `cool_s` 5), 1323, 1324 | A jacket, 1323, 1324 |

A part's `rel` step scales only the wear failure below 30% condition (Gate 6 E), never a Mk. step's `fail_pct`, which is Gate 20's. All ten PRX rows are sold by Bates Defense on the web only (Gate 23: no counter), delivered to a base, Legal (a prototype is unlicensed already; the part adds nothing at a frisk). The test range still reveals and ticks nothing on a Trial Card (A6). Gate 20 L28 and L160's "power cells, cooling jackets and firmware" are read line by line: a line with no cell takes no housing, and a line with no `heat_s` takes no jacket (XC-24). Faction arms and legends take none (ED-407, ED-417).

### A12. Houses and the adapter (ED-466)

Gate 23 ED-455 carried SB-002's cross-house adapter here, "which writes it only if it makes parts house-bound". **This gate makes no part house-bound:** any house's part fits any house's weapon whose group has the slot, at the same labour, so **no adapter row is written**. House handling traits stay declined (ED-455): a part's steps are its own, whatever the weapon's house. Each part has a maker from Gate 23's houses, assigned here by the house's character (the `maker` column). Gate 23 has passed, so the assignment is this gate's own, sent to Gate 23's owner as a note in ED-222's pattern, not an edit (L; ED-499); no Gate 23 row moves.

### A13. Competitions (ED-468)

Only the graded safari scopes (OPT.0061 to 0065 and 0071 to 0075) carry rating points, in Gate 6 D.7's scope slot (Reach 50, Steadiness 100), at Gate 6 G's grades and bands; chrome eyes replace the scope (ED-124). Every other part is G0 and moves no rating. Citizen Strike takes no parts (Gate 71's issued kit). The Codex bonus (SB-001) is unchanged: "+5% reload or recovery", and no part stacks with it beyond A1's clamp.

---

## B. Coverage list by family (K2)

The roadmap's deliverable ("every attachment type with stats and trade-offs") and every part a passed gate sent here, each with its rows.

| Family (Gate 10 A2) | Roadmap or source item | Rows |
| --- | --- | --- |
| OPT optics | Sights, optics (Gates 15, 16, 17); bow and crossbow sights (14); C.8 "scopes"; the Gate 10 D sample; MI-133 | Iron and night sights 0011 to 0014; reflex and prism 0021 to 0024; magnified 0001, 0031 to 0035; bow 0041, 0042; period and spotting 0051, 0052; graded safari scopes 0061 to 0065, 0071 to 0075 |
| MUZ muzzle | Muzzle parts, suppressors (16, 17); chokes (17) | Suppressors 0101 to 0105; brakes 0111, 0112; compensator 0121; flash hider 0131; chokes 0141, 0142 |
| BRL barrels | SB-003's barrels and match barrel; black powder (14) | Short 0201; long 0211; heavy 0221; match 0231, 0232; sealed 0241; period 0251 |
| HGD handguards (new) | Rails (17); shrouds for ST, KY and VW rows (18) | Rail 0301, free-floating 0302; heat shield 0303; launcher shroud 0304 |
| UBR underbarrel | Bipods, tripods (17); underbarrel clamp for EXP.0012 (18); fore-grips | Fore-grips 0401, 0402; bipod 0403; tripod 0404; clamp 0405; bayonet 0406 |
| LGT lights and lasers | Lights (15) | Light 0501; laser 0502; light and laser 0503 |
| STK stocks and slings | Stocks (15, 16); SB-003's "$200 sling" | Sling 0601; folding 0602, 0604; adjustable 0603, 0605; pistol stock 0606; period 0607; cheek riser 0608 |
| GRP grips | Grips (13, 15); melee grips (13) | Pistol grips 0701 to 0703; melee wraps 0711, 0712; bow riser grip 0721 |
| TRG triggers (new) | SB-003's trigger work | Match 0801; duty 0802; double-set period 0803; crossbow release 0804 |
| MAG magazines | Magazines (15, 16); RFL.0001's 20-round box (16); spare cylinders (14, 15) | Extended 0901; drum 0902; 20-round box 0903; coupler 0904; speed loader 0905; spare cylinder 0906; tube extension 0907 |
| BWS strings (new) | Strings for bows and crossbows (14) | Low-stretch string 1001; dampers 1002; heavy prod 1003 |
| EDG edges (new) | Edges (13) | Honed edge 1101; studded head 1102 |
| BAL weights (new) | Weights (13) | Pommel 1201; head weight 1202 |
| PRX prototype parts (new) | Power cells (as housings, on the four cell lines), cooling jackets, firmware (20) | Housings 1301, 1302; jackets 1311 to 1313; firmware 1321 to 1325 (A11 maps them to Gate 20's ten lines) |
| FLD field kits (new) | SB-074's field kit; GP-11's repairs | Light arms 1401; long arms 1402 |

**Gate 13's ask (MEL.0001 to 0003 "can be crafted at any bench").** Read as: those three Gate 13 rows are built at any bench (own base, or any counter for 15% labour) from their Gate 13 price; no ATT row is needed. **Sent elsewhere.** Engraving, skins and finishes (Gate 25); range tables as a cosmetic (Gate 25, if XQ-102 says so); an **underbarrel shotgun** (a notable type no gate owns: a weapon, not a part; named for Gate 28); MI-132's four kinds with no row (Gate 28, ED-398).

---
## C. Handling, skill, economy and era, per family (the Phase 2 rule)

Every figure is a placeholder for Gate 27. "Skill rewarded" is what the part asks of the player, never a stat that plays for them.

| Family | Handling model: how it changes the feel | Skill rewarded | Tell below 30% | Economy | Era |
| --- | --- | --- | --- | --- | --- |
| OPT optics | Trades ready time for reach: a 1x dot is faster to the eye (−0.08 to −0.12 s) than irons; magnified optics are slower (+0.06 to +0.25 s) but read farther, and some add a holdover ladder. Night, heat and low-light optics each lose something (daylight, a flash white-out, 150 m) | Choosing the right glass for the place; holdover at range | Lens fogs, the dot flickers | $240 to $17,950 street; $19,300 to $4.37M graded (Gate 6 G) | Era 2 (D1 at the counters, Gate 8 XG-097); graded at the Poacher's |
| MUZ muzzle | A brake buys Balance and costs Noise; a compensator the same, smaller, with a bigger flash; a flash hider hides the flash; a choke tightens or opens a shotgun cone; a suppressor lowers the alert radius one step and costs range | Recoil timing; choosing to be heard or not | Muzzle part rattles | $245 to $4,880 | Era 2; suppressors web-only contraband (A5) |
| BRL barrels | Longer reaches, shorter readies; heavy barrels hold heat and cost Weight; match barrels tighten the group and cost Reliability; the sealed kit shrugs off rain and sewers | Shot placement at range; fighting in harsh places | Groups open | $1,470 to $250,000 (SB-003's match barrel) | Era 2; Smith level |
| HGD handguards | A rail handguard opens a second Under slot; a free-floating one adds range and Balance; a heat shield cuts heat build on a machine gun; the launcher shroud speeds a launcher's reload | Building around a role (a light *and* a grip) | Loose shroud | $890 to $2,040 | Era 2 |
| UBR underbarrel | Fore-grips trade a hair of ready time for Balance (vertical) or the reverse (angled); a bipod or tripod braces a prone or set gun; the clamp carries the Gate 18 launcher; the bayonet adds Gate 13's thrust | Bracing, the deploy moment; the close-in thrust | Clamp slips | $315 to $2,710 | Era 2 |
| LGT lights and lasers | A light shows the room to 40 m and shows you to others at 100 m; a laser tightens hip fire 25% and shows a dot at 60 m | When to switch it on | Flickers | $290 to $2,180 | Era 2 |
| STK stocks and slings | A sling readies a long gun 0.10 s faster from carry; folding stocks lighten a gun and cost Balance; adjustable and recoil-pad stocks the reverse; a pistol stock makes a holster gun a small carbine | Fitting the gun to the fight's distance | Wobbling stock | $200 to $3,830 | Era 2 |
| GRP grips | Pistol grips trade draw for Balance; melee wraps cut the chance to be disarmed and wear faster; the bow grip steadies the draw | Holding on: recoil, a parry, a long draw | Slipping wrap | $205 to $1,420 | Era 2 |
| TRG triggers | A match trigger shortens the first shot and costs Reliability; a duty trigger buys Reliability and costs Balance; a double-set trigger steadies a period rifle's shot at the cost of time; the crossbow release steadies and quiets the loose | The first, decisive shot | Creep in the pull | $645 to $2,560 | Era 2; match and set triggers Smith level |
| MAG magazines | More rounds cost Weight and reload time; the coupler cuts the second reload by 0.6 s; loose loaders cut a revolver's reload 40%; a spare cylinder makes a cap-and-ball reload 4 s | Counting rounds; planning reloads | Feed stutter | $225 to $3,060 | Era 2 |
| BWS strings | A low-stretch string reaches farther and wears the bow's Reliability; dampers quiet a crossbow one step; a heavy prod reaches 15% farther and spans 2 s slower | Draw timing; ambush | String fuzz | $295 to $1,690 | Era 2 |
| EDG edges and heads | One Power notch (Gate 13 A3 lean), paid with faster wear (honed) or Weight (studded) | Choosing hit over tempo | Dull edge, loose stud | $250 to $635 | Era 2 |
| BAL weights | A pommel weight moves one notch to Pace; a head weight to Power, at two Weight steps | The swing's rhythm | Rattling weight | $420 to $505 | Era 2 |
| PRX prototype parts | Housings (the four cell lines only) set shots per Gate 26 cell or pack (+50%, at a Weight step) or swap time (−40%, at 20% fewer shots); jackets lengthen the time to an overheat or cook-off and cut cool-down, at one or two Weight steps; firmware clears a failure faster, settles the aim, cycles loads faster, or shortens target painting or charging, each paid in reload time, first-shot time, Reliability or cell | Managing a prototype's heat, cell and failures | An amber warning lamp | $27,350 to $168,900 (inside F084's $250k top) | Era 2; web only (Bates Defense) |
| FLD field kits | Restores a G0 weapon or part to 30% in a 6 s or 8 s timed input, for 1 maximum condition | Keeping a broken gun working mid-run | — (consumed) | $1,190 and $2,360 | Era 2 |

**Depth (C0 a).**
- *Minute one:* a $200 sling or a $240 fibre sight on the counter. The clerk fits it in a 2 s hold, an arrow shows Ready faster, and the counter's lane fills in the number after ten shots. No menu needed to see what changed.
- *Hour ten:* at Known with a counter, the player has a dot sight, a brake and a fore-grip on a carbine. They know the brake costs Noise and the dot is faster than irons, and they have saved their first build sheet.
- *Hour fifty:* Friend of the House at Tallis & Bramwell gets them a long-range scope and Edmund Sallow's match barrel ($250,000, the only P6 part outside the prototype family). They own a graded scope for the safari. They know which famous sheet to copy. They have an illegal quiet build that Kessock fits, and they leave it at the base before a frisk.
- *Customization:* 103 parts in 15 families, A3's slot table, the smiths' four jobs.
- *Stakes:* part wear and jams below 30% (GP-11); confiscation with the fine for an illegal build (A5); parts lost with a confiscated weapon.
- *Money:* $200 to $250,000 for street parts; $19,300 to $4.37M for graded scopes.
- *Links:* G.
- *Era 1:* nothing (XG-097: Era 1 Nothing).

---

## D. Row classes and the field map (K1)

Each row has one **class**, which sets most of its fields:
- **ST, street part (G0):** at its maker's counter at the door shown; also on the web (Both).
- **SF, safari scope (G1 to G5):** fills Gate 6 D.7's scope slot; priced on Gate 6 G's safari ladder; sold at the Poacher's Butcher Shop (Counter).
- **CX, contraband part (G0):** `legal=No`; sold on the web only, to a base (A5).
- **PX, prototype part (G0):** Bates Defense, web only (A11).
- **FK, field kit (G0):** a consumable (A9).
- **FD, found part:** the spotter's scope, made by Craft from a found table (A10).

**Field map.** Every Gate 10 field, in Gate 10's order (B2, then B3, then ATT's `ext`), and where each row's value comes from. "Row" means the row table (E); a row's `notes` cell may override a default as `field=value` (`line=`, `carry=`, `provenance=`). A script expanded all 103 rows through this map (rerun for version 2). Every field was present on every row, no token shared a cell, and the only `PENDING` is `web_markup` PENDING:G92 (K1 in the Record).

| Field | ST | SF | CX | PX | FK | FD |
| --- | --- | --- | --- | --- | --- | --- |
| `id`, `name`, `price`, `rarity`, `art_brief`, `notes`, `tier`, `grade`, `rating_points`, `spread`, `combat_stats`, `applies_to`, `wear_per_use`, `max_loss_per_repair` | Row | Row | Row | Row | Row | Row |
| `kind`; `catalogue`; `family` | Item; ATT; the id's family code | same | same | same | same | same |
| `line` | Own ID | 0062 to 0065 share 0061's; 0072 to 0075 share 0071's | Own ID | Own ID | Own ID | Own ID |
| `name_check` | Working: named by kind (Gate 3 A2) | same | same | same | same | same |
| `maker` | Row (a Gate 23 house, assigned here; a note for Gate 23's owner, A12) | Row | Row | Bates Defense Solutions | Copperbend Tool & Powder Co. | NONE (a battery's table and any scope: no house) |
| `owner_gate` | 24 | 24 | 24 | 24 | 24 | 24 |
| `xg_rows` | XG-097 | XG-097; XG-042 | XG-097 | XG-097; XG-093 | XG-097 | XG-097 |
| `idea_refs` | SB-003 | SB-003 | SB-003; SB-068 | SB-003; SB-006; SB-066 | SB-003; SB-074 | SB-003; MI-133 |
| `era_1` | Nothing (XG-097) | Nothing | Nothing | Nothing | Nothing | Nothing |
| `era_2` | D1 at the row's door (Gate 8 XG-097: "D1 at the stores") | D1 at Stranger (G1 to G3) or Friend of the House (G4, G5) at the Poacher's | D1 with a base (web) | D1 with a base (web) | D1 at Stranger | Found (MI-133) |
| `use_door` | NONE | Each hunt Found (XG-042) | NONE | NONE | NONE | NONE |
| `doc04_row` | NONE (no 19.4 row is a part; I) | NONE | NONE | NONE | NONE | NONE |
| `source` | Store; Web; Steal; Drop | Store; Steal | Web; Steal; Drop | Web; Steal | Store; Web | Find; Craft |
| `store` | The maker's counter (for example "Ostvald Werke counter", Gate 23 D10) | The Poacher's Butcher Shop | NONE | NONE | Copperbend counter | NONE |
| `sold_where` | Both | Counter | Web | Web | Both | None |
| `web_markup` | PENDING:G92 | NONE | PENDING:G92 | PENDING:G92 | PENDING:G92 | NONE |
| `delivery` | Hand; Base | Hand | Base | Base | Hand; Base | NONE |
| `price_ref` | This gate's parts ladder (ED-459, under F084) | Gate 6 G's safari band for the grade; F001 to F005 | Parts ladder | Parts ladder | Parts ladder | Parts ladder (its Craft cost is a scope bought anywhere) |
| `cash` | Any cash | Any cash | Any cash | Any cash | Any cash | Any cash |
| `resale` | Parts 40% (Gate 4 I1) | Parts 40% | Parts 40% | Parts 40% | Never sold | Parts 40% |
| `status` | Draft | Draft | Draft | Draft | Draft | Draft |
| `game` | NONE | SAF | NONE | NONE | NONE | NONE |
| `slot` | NONE | Scope (Gate 6 D.7) | NONE | NONE | NONE | NONE |
| `trick` | NONE | NONE | NONE | NONE | NONE | NONE |
| `max_condition` | 100 | 100 | 100 | 100 | NONE (consumed) | 100 |
| `repair` | Store; Bay | Store; Bay | Store; Bay | Store; Bay | Replace | Store; Bay |
| `consumable` | No | No | No | No | Yes | No |
| `upkeep` | NONE | NONE | NONE | NONE | NONE | NONE |
| `carry` | Fitted: on its weapon; loose: Light; backpack (Gate 7 D1: 5 kg of goods, no on-foot cost) unless `carry=` in notes | same | same | same | `carry=` in notes | same as ST |
| `provenance` | No (BRL.0232: Yes) | Yes | No | No | No | No |
| ext `mount` | Row: Rail, Thread, Slot, Period, Bow, Melee, Cell or NONE | Rail | Row | Cell | NONE | Rail |
| ext `trade_off` | Row | Row | Row | Row | Row | Row |
| ext `bench_level` | Row: Hand, Bench or Smith (A4) | Bench | Row | Bench | Hand | Bench |
| ext `part_class` (added, ED-457) | Row: the sub-family code (table below) | FX or VR | SP or SB | CE, CJ or FW | FK | PS |

**Carry overrides (Gate 7 D1 places, with their on-foot costs).** UBR.0404 tripod, carried apart from its gun: a duffel (10 kg; sprint −10%, one-handed weapons only). MAG.0905 speed loader, MAG.0906 spare cylinder and FLD.1401: pockets (one small item; no cost). FLD.1402: backpack (5 kg of goods; no cost). Fitted parts ride on the weapon and add no carry place.

**Filing reasons (Gate 10 A2's order: the first family that fits).** A sight, muzzle part, barrel, grip, stock, magazine, underbarrel part or light files in Gate 10's own ATT family of that name. A part that fits none of them files in a family this gate adds (HGD, TRG, BWS, EDG, BAL, PRX, FLD). The **bayonet** files at ATT.UBR, not WPN.MEL: it is used only when fitted under a long gun, and no row lets it be swung alone. A loose blade is a Gate 13 row. **Field kits** file at ATT.FLD, not CNS: they repair a weapon or part and nothing else. **Firmware** files at ATT.PRX, not CNS.FIR: it is a fitted part in a Cell slot. **Prototype cells** are AMO.PRO (ED-401), so PRX holds only their housings.

**Sub-families (`part_class`).**

| Family | Codes |
| --- | --- |
| OPT | SI iron and night sights; RD reflex and prism; MG magnified; BS bow and crossbow sights; PS period and spotting scopes; FX fixed hunting scope (graded); VR variable hunting scope (graded) |
| MUZ | SP suppressor; BR brake; CP compensator; FH flash hider; CH choke |
| BRL | SB short; LB long; HB heavy; MB match; SL sealed; PB period |
| HGD | RH rail and free-floating; HS heat shield |
| UBR | FG fore-grip; BP bipod and tripod; CL launcher clamp; BY bayonet |
| LGT | LT light; LS laser, and light-and-laser |
| STK | SG sling; FS folding; AS adjustable and recoil-pad; PS pistol stock; PD period; CR cheek riser |
| GRP | PG pistol grip; MW melee wrap; BG bow grip |
| TRG | MT match; DT duty; ST double-set; XR crossbow release |
| MAG | EX extended; DR drum; BX box; QC coupler; SL speed loader; CY cylinder; TE tube extension |
| BWS | FS low-stretch (fast) string; DP dampers; PR prod |
| EDG | HE honed edge; SH striking head |
| BAL | PW pommel weight; HW head weight |
| PRX | CE cell housing; CJ cooling jacket; FW firmware |
| FLD | FK field kit |

**Art briefs** describe a kind and an era, never one real product's signature look. Five briefs that drew a known product's look were varied before writing: the window sight (a round window in a low open hood, one dial on top); the anti-materiel brake (square-section, three rows of side ports); the flash hider (a short slotted cone); the pistol stock (a folding wire stock); the adjustable stock (sliding, with a cheek rest). Version 2 varied a sixth: the shotgun suppressor (MUZ.0104), now a long round can with a ribbed sleeve and a flared front ring (a1 O-1).

---

## E. The rows

`combat_stats` gives the six bench stats as signed steps (A1), then A2's keys. `G / tier` is grade and Gate 10 B3 tier. `wear_per_use` and `mlpr` (`max_loss_per_repair`) are Gate 6 E's figures. Prices are game placeholders (R-10).

| id | name | class | part_class | price (price_ref) | maker | door | rarity | G / tier | rating_points | spread | combat_stats | applies_to | mount; bench_level | trade_off | wear_per_use | mlpr | art_brief | notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ATT.OPT.0001 | Low-power fixed scope, pistol rail | ST | MG | $1,230 (Gate 24 parts ladder P2 (ED-459, under F084)) | Ostvald Werke | Stranger | Common | G0 / 0 | NONE | NONE | wgt=-1;bal=+1;heat=0;nse=0;rel=0;legal=Yes;zoom=2x;ready_d=+0.06 | WPN.HGN; WPN.LSL | Rail; Bench | Slower to the eye; a heavier gun | 1% per fight | 4 | Short matte tube on a slide rail, rubber eye-cup | Gate 10 D sample, re-priced here (ED-457) |
| ATT.OPT.0011 | High-visibility fibre sights | ST | SI | $240 (Gate 24 parts ladder P1 (ED-459, under F084)) | Liberty Hollow Firearms Co. | Stranger | Common | G0 / 0 | NONE | NONE | wgt=0;bal=0;heat=0;nse=0;rel=0;legal=Yes;ready_d=-0.05;night=No | WPN.HGN; WPN.RFL; WPN.HVY; WPN.LSL | Slot; Bench | The bright pips wash out after dark: no gain at night | 1% per fight | 5 | Green and red light-pipe pips in a plain blade sight | NONE |
| ATT.OPT.0012 | Glow-dot night sights | ST | SI | $570 (Gate 24 parts ladder P2 (ED-459, under F084)) | Ostvald Werke | Stranger | Common | G0 / 0 | NONE | NONE | wgt=0;bal=0;heat=0;nse=0;rel=0;legal=Yes;ready_d=-0.05;night=Yes;day=No | WPN.HGN; WPN.RFL; WPN.HVY; WPN.LSL | Slot; Bench | The dots gain nothing in daylight; dearer than the fibre pips | 1% per fight | 4 | Three faint green dots in a squared notch | NONE |
| ATT.OPT.0013 | Aperture ring sight | ST | SI | $335 (Gate 24 parts ladder P1 (ED-459, under F084)) | Liberty Hollow Firearms Co. | Known | Uncommon | G0 / 0 | NONE | NONE | wgt=0;bal=0;heat=0;nse=0;rel=0;legal=Yes;range_pct=+5;ready_d=+0.04 | WPN.RFL; WPN.HVY; WPN.BOW | Slot; Bench | A narrow ring: slower to find the target | 1% per fight | 4 | Thick steel ring on a low rear post | NONE |
| ATT.OPT.0014 | Period tang sight | ST | SI | $735 (Gate 24 parts ladder P2 (ED-459, under F084)) | Pell & Quarrel, Period Arms | Known | Uncommon | G0 / 0 | NONE | NONE | wgt=0;bal=0;heat=0;nse=0;rel=0;legal=Yes;range_pct=+10;ready_d=+0.10 | WPN.BOW | Period; Bench | Folded up it is slow to the eye; it fits only period arms | 1% per fight | 3 | Tall folding brass ladder behind the hammer | NONE |
| ATT.OPT.0021 | Open reflex sight, pistol | ST | RD | $615 (Gate 24 parts ladder P2 (ED-459, under F084)) | Ostvald Werke | Known | Uncommon | G0 / 0 | NONE | NONE | wgt=0;bal=0;heat=0;nse=0;rel=-1;legal=Yes;zoom=1x;ready_d=-0.08 | WPN.HGN; WPN.LSL | Rail; Bench | The open window fogs in rain and steam (Reliability) | 1% per fight | 4 | Small open glass window on a low plate | NONE |
| ATT.OPT.0022 | Tube red-dot sight | ST | RD | $1,340 (Gate 24 parts ladder P2 (ED-459, under F084)) | Ostvald Werke | Known | Uncommon | G0 / 0 | NONE | NONE | wgt=-1;bal=0;heat=0;nse=0;rel=0;legal=Yes;zoom=1x;ready_d=-0.10 | WPN.RFL; WPN.HVY; WPN.EXP; WPN.LSL | Rail; Bench | A tube on top: a heavier gun | 1% per fight | 4 | Short black tube with flip caps | NONE |
| ATT.OPT.0023 | Window combat sight | ST | RD | $2,960 (Gate 24 parts ladder P3 (ED-459, under F084)) | Ostvald Werke | Regular | Uncommon | G0 / 0 | NONE | NONE | wgt=-1;bal=0;heat=0;nse=0;rel=-1;legal=Yes;zoom=1x;ready_d=-0.12 | WPN.RFL; WPN.HVY; WPN.EXP | Rail; Bench | Heavier, and the big window fogs (Reliability) | 1% per fight | 3 | Round window in a low open hood, one dial on top | NONE |
| ATT.OPT.0024 | Prism sight, 3x | ST | RD | $4,420 (Gate 24 parts ladder P3 (ED-459, under F084)) | Ostvald Werke | Regular | Uncommon | G0 / 0 | NONE | NONE | wgt=-1;bal=0;heat=0;nse=0;rel=0;legal=Yes;zoom=3x;ready_d=-0.04 | WPN.RFL; WPN.HVY | Rail; Bench | Heavier; 3x is slow inside a room | 1% per fight | 3 | Stubby fixed tube with an etched ring | NONE |
| ATT.OPT.0031 | Fixed 4x rifle scope | ST | MG | $2,270 (Gate 24 parts ladder P3 (ED-459, under F084)) | Ostvald Werke | Known | Uncommon | G0 / 0 | NONE | NONE | wgt=-1;bal=0;heat=0;nse=0;rel=0;legal=Yes;zoom=4x;ready_d=+0.10 | WPN.RFL; WPN.HVY; WPN.BOW | Rail; Bench | Slower to the eye; heavier | 1% per fight | 4 | Plain matte scope in two rings | NONE |
| ATT.OPT.0032 | Variable 3-9x scope | ST | MG | $5,580 (Gate 24 parts ladder P3 (ED-459, under F084)) | Tallis & Bramwell | Regular | Uncommon | G0 / 0 | NONE | NONE | wgt=-1;bal=-1;heat=0;nse=0;rel=0;legal=Yes;zoom=3-9x;ready_d=+0.15 | WPN.RFL; WPN.HVY; WPN.BOW | Rail; Bench | Slower; heavy at the front (Balance) | 1% per fight | 3 | Blued scope, turned power ring | NONE |
| ATT.OPT.0033 | Long-range scope, 5-25x, drop reticle | ST | MG | $13,650 (Gate 24 parts ladder P4 (ED-459, under F084)) | Tallis & Bramwell | Friend of the House | Rare | G0 / 0 | NONE | NONE | wgt=-2;bal=-1;heat=0;nse=0;rel=0;legal=Yes;zoom=5-25x;ready_d=+0.25;hold=Yes | WPN.RFL; WPN.HVY | Rail; Bench | The slowest to the eye and the heaviest | 1% per fight | 2 | Long fat-tube scope, tall turrets, etched holdover ladder | NONE |
| ATT.OPT.0034 | Low-light scope, 4x | ST | MG | $16,850 (Gate 24 parts ladder P4 (ED-459, under F084)) | Ostvald Werke | Friend of the House | Rare | G0 / 0 | NONE | NONE | wgt=-2;bal=0;heat=0;nse=0;rel=-1;legal=Yes;zoom=4x;ready_d=+0.15;night=Yes;flare=Yes | WPN.RFL; WPN.HVY | Rail; Bench | Heavy; whites out for 2 s at a muzzle flash or a flare (Reliability) | 1% per fight | 2 | Squat green-lensed tube with a battery cap | NONE |
| ATT.OPT.0035 | Heat-sight, 2x | ST | MG | $17,950 (Gate 24 parts ladder P4 (ED-459, under F084)) | Ostvald Werke | Friend of the House | Rare | G0 / 0 | NONE | NONE | wgt=-2;bal=0;heat=0;nse=0;rel=-2;legal=Yes;zoom=2x;ready_d=+0.12;heatsee=Yes;range_vis_m=150 | WPN.RFL; WPN.HVY | Rail; Bench | Heavy and fragile (Reliability); shows heat to 150 m only | 1% per fight | 2 | Boxy grey housing, screen behind a rubber cup | NONE |
| ATT.OPT.0041 | Three-pin bow sight | ST | BS | $415 (Gate 24 parts ladder P1 (ED-459, under F084)) | Liberty Hollow Firearms Co. | Stranger | Common | G0 / 0 | NONE | NONE | wgt=0;bal=0;heat=0;nse=0;rel=0;legal=Yes;ready_d=+0.05;hold=Yes;pins=20/40/60 m | WPN.BOW (BW) | Bow; Bench | Bows only; slower to settle | 1% per fight | 4 | Three bright pins in a round guard on the riser | NONE |
| ATT.OPT.0042 | Crossbow scope, 1.5-5x | ST | BS | $1,560 (Gate 24 parts ladder P2 (ED-459, under F084)) | Liberty Hollow Firearms Co. | Known | Uncommon | G0 / 0 | NONE | NONE | wgt=-1;bal=0;heat=0;nse=0;rel=0;legal=Yes;zoom=1.5-5x;ready_d=+0.08;hold=Yes | WPN.BOW (XB) | Rail; Bench | Crossbows only; heavier | 1% per fight | 3 | Short scope with ranging dots | NONE |
| ATT.OPT.0051 | Coast-battery spotter's scope | FD | PS | $7,350 (Gate 24 parts ladder P3 (ED-459, under F084)) | NONE | Found | Limited | G0 / 0 | NONE | NONE | wgt=-2;bal=-1;heat=0;nse=0;rel=0;legal=Yes;zoom=6x;ready_d=+0.20;hold=Yes;card=one gun | WPN.RFL; WPN.HVY; WPN.EXP | Rail; Bench | Heavy and slow; its range card is cut for one gun | 1% per fight | 2 | Army-green spotting tube, brass range card in a clip | MI-133's range tables plus a scope bought anywhere make it at any bench (Craft); price is its book value (repair); resale=Never sold (a found one-gun scope is no resale lap); Limited: six, one per battery |
| ATT.OPT.0052 | Brass tube scope, 1900s pattern | ST | PS | $3,180 (Gate 24 parts ladder P3 (ED-459, under F084)) | Pell & Quarrel, Period Arms | Regular | Uncommon | G0 / 0 | NONE | NONE | wgt=-2;bal=0;heat=0;nse=0;rel=0;legal=Yes;zoom=3x;ready_d=+0.20 | WPN.BOW (ML, FL, CB, PN); WPN.RFL (LV, BL) | Period; Bench | Heavy and slow; period arms and classic rifles only | 1% per fight | 3 | Long thin brass tube on side clamps | NONE |
| ATT.OPT.0061 | Fixed hunting scope, G1 | SF | FX | $19,300 (Gate 6 G safari scopes G1; F001) | Ostvald Werke | Stranger | Uncommon | G1 / 1 | Reach 5; Steadiness 25 | 5 Reach to Steadiness | wgt=-1;bal=0;heat=0;nse=0;rel=0;legal=Yes;zoom=4x;ready_d=+0.05 | WPN.BOW; WPN.HGN; WPN.RFL; WPN.HVY (safari rifle slot rows, and any long gun with a rail) | Rail; Bench | Short power range; leans Steadiness | 0.5% per hunt | 3 | Matte 4x hunting scope, flip caps | NONE |
| ATT.OPT.0062 | Fixed hunting scope, G2 | SF | FX | $81,500 (Gate 6 G safari scopes G2; F002) | Ostvald Werke | Stranger | Uncommon | G2 / 2 | Reach 10; Steadiness 50 | 10 Reach to Steadiness | wgt=-1;bal=0;heat=0;nse=0;rel=0;legal=Yes;zoom=4x;ready_d=+0.05 | WPN.BOW; WPN.HGN; WPN.RFL; WPN.HVY (safari rifle slot rows, and any long gun with a rail) | Rail; Bench | Short power range; leans Steadiness | 0.5% per hunt | 3 | As 0061, wider objective | line=ATT.OPT.0061 |
| ATT.OPT.0063 | Fixed hunting scope, G3 | SF | FX | $326,000 (Gate 6 G safari scopes G3; F003) | Ostvald Werke | Stranger | Uncommon | G3 / 3 | Reach 15; Steadiness 75 | 15 Reach to Steadiness | wgt=-1;bal=0;heat=0;nse=0;rel=0;legal=Yes;zoom=4x;ready_d=+0.05 | WPN.BOW; WPN.HGN; WPN.RFL; WPN.HVY (safari rifle slot rows, and any long gun with a rail) | Rail; Bench | Short power range; leans Steadiness | 0.5% per hunt | 3 | As 0061, armoured rubber body | line=ATT.OPT.0061 |
| ATT.OPT.0064 | Fixed hunting scope, G4 | SF | FX | $1.185M (Gate 6 G safari scopes G4; F004) | Ostvald Werke | Friend of the House | Rare | G4 / 4 | Reach 20; Steadiness 100 | 20 Reach to Steadiness | wgt=-1;bal=0;heat=0;nse=0;rel=0;legal=Yes;zoom=4x;ready_d=+0.05 | WPN.BOW; WPN.HGN; WPN.RFL; WPN.HVY (safari rifle slot rows, and any long gun with a rail) | Rail; Bench | Short power range; leans Steadiness | 0.5% per hunt | 2 | As 0061, sealed grey body | line=ATT.OPT.0061 |
| ATT.OPT.0065 | Fixed hunting scope, G5 | SF | FX | $3.82M (Gate 6 G safari scopes G5; F005) | Ostvald Werke | Friend of the House | Rare | G5 / 5 | Reach 50; Steadiness 100 | NONE | wgt=-1;bal=0;heat=0;nse=0;rel=0;legal=Yes;zoom=4x;ready_d=+0.05 | WPN.BOW; WPN.HGN; WPN.RFL; WPN.HVY (safari rifle slot rows, and any long gun with a rail) | Rail; Bench | Short power range; no lean at G5 (Steadiness at the cap of 100) | 0.5% per hunt | 2 | As 0061, machined one-piece tube | line=ATT.OPT.0061 |
| ATT.OPT.0071 | Variable hunting scope, G1 | SF | VR | $22,700 (Gate 6 G safari scopes G1; F001) | Tallis & Bramwell | Stranger | Uncommon | G1 / 1 | Reach 15; Steadiness 15 | 5 Steadiness to Reach | wgt=-1;bal=0;heat=0;nse=0;rel=0;legal=Yes;zoom=3-12x;ready_d=+0.15 | WPN.BOW; WPN.HGN; WPN.RFL; WPN.HVY (safari rifle slot rows, and any long gun with a rail) | Rail; Bench | Slower to the eye; leans Reach | 0.5% per hunt | 2 | Blued variable scope, walnut-toned turret caps | NONE |
| ATT.OPT.0072 | Variable hunting scope, G2 | SF | VR | $93,700 (Gate 6 G safari scopes G2; F002) | Tallis & Bramwell | Stranger | Uncommon | G2 / 2 | Reach 30; Steadiness 30 | 10 Steadiness to Reach | wgt=-1;bal=0;heat=0;nse=0;rel=0;legal=Yes;zoom=3-12x;ready_d=+0.15 | WPN.BOW; WPN.HGN; WPN.RFL; WPN.HVY (safari rifle slot rows, and any long gun with a rail) | Rail; Bench | Slower to the eye; leans Reach | 0.5% per hunt | 2 | As 0071, engraved ring mounts | line=ATT.OPT.0071 |
| ATT.OPT.0073 | Variable hunting scope, G3 | SF | VR | $371,500 (Gate 6 G safari scopes G3; F003) | Tallis & Bramwell | Stranger | Uncommon | G3 / 3 | Reach 45; Steadiness 45 | 15 Steadiness to Reach | wgt=-1;bal=0;heat=0;nse=0;rel=0;legal=Yes;zoom=3-12x;ready_d=+0.15 | WPN.BOW; WPN.HGN; WPN.RFL; WPN.HVY (safari rifle slot rows, and any long gun with a rail) | Rail; Bench | Slower to the eye; leans Reach | 0.5% per hunt | 2 | As 0071, long objective bell | line=ATT.OPT.0071 |
| ATT.OPT.0074 | Variable hunting scope, G4 | SF | VR | $1.342M (Gate 6 G safari scopes G4; F004) | Tallis & Bramwell | Friend of the House | Rare | G4 / 4 | Reach 60; Steadiness 60 | 20 Steadiness to Reach | wgt=-1;bal=0;heat=0;nse=0;rel=0;legal=Yes;zoom=3-12x;ready_d=+0.15 | WPN.BOW; WPN.HGN; WPN.RFL; WPN.HVY (safari rifle slot rows, and any long gun with a rail) | Rail; Bench | Slower to the eye; leans Reach | 0.5% per hunt | 1 | As 0071, gold-lined turrets | line=ATT.OPT.0071 |
| ATT.OPT.0075 | Variable hunting scope, G5 | SF | VR | $4.37M (Gate 6 G safari scopes G5; F005) | Tallis & Bramwell | Friend of the House | Rare | G5 / 5 | Reach 50; Steadiness 100 | NONE | wgt=-1;bal=0;heat=0;nse=0;rel=0;legal=Yes;zoom=3-12x;ready_d=+0.15 | WPN.BOW; WPN.HGN; WPN.RFL; WPN.HVY (safari rifle slot rows, and any long gun with a rail) | Rail; Bench | Slower to the eye; no lean at G5 (Steadiness at the cap of 100) | 0.5% per hunt | 1 | As 0071, cased in oak with its rings | line=ATT.OPT.0071 |
| ATT.MUZ.0101 | Pistol suppressor | CX | SP | $1,060 (Gate 24 parts ladder P2 (ED-459, under F084)) | Calavera Armas | Web | Uncommon | G0 / 0 | NONE | NONE | wgt=-1;bal=-1;heat=0;nse=0;rel=0;legal=No;noise_step=-1;range_pct=-10 | WPN.HGN (SA, SX, MP) | Thread; Bench | Shorter reach (range), heavier, front-heavy; Illegal | 1.5% per fight | 4 | Fat black can on a threaded barrel | NONE |
| ATT.MUZ.0102 | Rifle suppressor | CX | SP | $2,330 (Gate 24 parts ladder P3 (ED-459, under F084)) | Krasny Kuznets | Web | Uncommon | G0 / 0 | NONE | NONE | wgt=-2;bal=-1;heat=0;nse=0;rel=0;legal=No;noise_step=-1;range_pct=-10 | WPN.RFL; WPN.HVY (SN, LM) | Thread; Bench | Heavier and front-heavy; Illegal | 1.5% per fight | 3 | Long welded steel can, stencilled number | NONE |
| ATT.MUZ.0103 | Compact rifle suppressor | CX | SP | $3,560 (Gate 24 parts ladder P3 (ED-459, under F084)) | Krasny Kuznets | Web | Uncommon | G0 / 0 | NONE | NONE | wgt=-1;bal=0;heat=0;nse=0;rel=0;legal=No;noise_step=-1;range_pct=-15 | WPN.RFL; WPN.HVY (SN, LM) | Thread; Bench | Costs more range than the long can; Illegal | 1.5% per fight | 3 | Short thick can with cooling rings | NONE |
| ATT.MUZ.0104 | Shotgun suppressor | CX | SP | $4,880 (Gate 24 parts ladder P3 (ED-459, under F084)) | Krasny Kuznets | Web | Uncommon | G0 / 0 | NONE | NONE | wgt=-2;bal=-2;heat=0;nse=0;rel=0;legal=No;noise_step=-1;cone_pct=+10 | WPN.HVY (PU, SE, DR); WPN.LSL (KI) | Thread; Bench | Very front-heavy; the cone opens; Illegal | 1.5% per fight | 2 | Long round can with a ribbed sleeve and a flared front ring, on a shotgun barrel | NONE |
| ATT.MUZ.0105 | Cheap wrapped suppressor | CX | SP | $435 (Gate 24 parts ladder P1 (ED-459, under F084)) | Golden Carp Arsenal | Web | Uncommon | G0 / 0 | NONE | NONE | wgt=-1;bal=0;heat=0;nse=0;rel=-1;legal=No;noise_step=-1;range_pct=-20 | WPN.HGN (SA, MP); WPN.RFL (SM) | Thread; Bench | Big range loss, jams more (Reliability), wears fast; Illegal | 1.5% per fight | 5 | Taped tube with a red paper band | NONE |
| ATT.MUZ.0111 | Rifle muzzle brake | ST | BR | $830 (Gate 24 parts ladder P2 (ED-459, under F084)) | Krasny Kuznets | Known | Uncommon | G0 / 0 | NONE | NONE | wgt=0;bal=+2;heat=0;nse=-2;rel=0;legal=Yes | WPN.RFL; WPN.HVY | Thread; Bench | Louder: the alert radius grows 30% (Noise) | 1% per fight | 4 | Slotted steel block at the muzzle | NONE |
| ATT.MUZ.0112 | Heavy brake, anti-materiel | ST | BR | $3,770 (Gate 24 parts ladder P3 (ED-459, under F084)) | Krasny Kuznets | Regular | Uncommon | G0 / 0 | NONE | NONE | wgt=-1;bal=+3;heat=0;nse=-3;rel=0;legal=Yes | WPN.HVY (AM, SN) | Thread; Bench | Much louder (Noise) and heavier | 1% per fight | 3 | Square-section brake with three rows of side ports | NONE |
| ATT.MUZ.0121 | Compensator | ST | CP | $535 (Gate 24 parts ladder P2 (ED-459, under F084)) | Calavera Armas | Stranger | Common | G0 / 0 | NONE | NONE | wgt=0;bal=+1;heat=0;nse=-1;rel=0;legal=Yes;flash=Bigger | WPN.HGN (SA, SX, MP); WPN.RFL (SM, CB) | Thread; Bench | Louder, and a bigger flash at night | 1% per fight | 4 | Short ported nose, chrome on black | NONE |
| ATT.MUZ.0131 | Flash hider | ST | FH | $265 (Gate 24 parts ladder P1 (ED-459, under F084)) | Tsurugi Kōsaku | Stranger | Common | G0 / 0 | NONE | NONE | wgt=0;bal=0;heat=0;nse=0;rel=0;legal=Yes;flash=Hidden | WPN.RFL; WPN.HVY (LM, MM) | Thread; Bench | No grip on recoil; at night only | 1% per fight | 5 | Short slotted steel cone | NONE |
| ATT.MUZ.0141 | Full choke | ST | CH | $245 (Gate 24 parts ladder P1 (ED-459, under F084)) | Liberty Hollow Firearms Co. | Stranger | Common | G0 / 0 | NONE | NONE | wgt=0;bal=0;heat=0;nse=0;rel=0;legal=Yes;cone_pct=-30;range_m=+5 | WPN.HVY (PU, BK, SE, DR); WPN.LSL (KI) | Thread; Hand | A tight cone misses up close | 1% per fight | 5 | Knurled choke tube, gold band | NONE |
| ATT.MUZ.0142 | Spreader choke | ST | CH | $255 (Gate 24 parts ladder P1 (ED-459, under F084)) | Liberty Hollow Firearms Co. | Stranger | Common | G0 / 0 | NONE | NONE | wgt=0;bal=0;heat=0;nse=0;rel=0;legal=Yes;cone_pct=+30;range_m=-5 | WPN.HVY (PU, BK, SE, DR); WPN.LSL (KI) | Thread; Hand | A wide cone falls off sooner | 1% per fight | 4 | Knurled choke tube, red band, flared lip | NONE |
| ATT.BRL.0201 | Short barrel conversion | CX | SB | $1,470 (Gate 24 parts ladder P2 (ED-459, under F084)) | Krasny Kuznets | Web | Uncommon | G0 / 0 | NONE | NONE | wgt=+1;bal=0;heat=0;nse=0;rel=0;legal=No;ready_d=-0.08;range_pct=-20 | WPN.RFL (AR, CB); WPN.HVY (PU, SE) | Slot; Smith | Less range; Illegal | 1% per fight | 4 | Stubby barrel ending at the fore-end | NONE |
| ATT.BRL.0211 | Long barrel | ST | LB | $1,880 (Gate 24 parts ladder P2 (ED-459, under F084)) | Liberty Hollow Firearms Co. | Known | Uncommon | G0 / 0 | NONE | NONE | wgt=-1;bal=-1;heat=0;nse=0;rel=0;legal=Yes;range_pct=+15;ready_d=+0.05 | WPN.HGN (RV); WPN.RFL; WPN.HVY | Slot; Smith | Heavy and front-heavy; slower to the eye | 1% per fight | 4 | Extra-long blued barrel | NONE |
| ATT.BRL.0221 | Heavy barrel | ST | HB | $2,520 (Gate 24 parts ladder P3 (ED-459, under F084)) | Krasny Kuznets | Regular | Uncommon | G0 / 0 | NONE | NONE | wgt=-2;bal=+1;heat=+2;nse=0;rel=0;legal=Yes | WPN.HVY (LM, MM) | Slot; Smith | Much heavier; machine guns only (the rows whose barrels heat) | 1% per fight | 3 | Thick fluted barrel | NONE |
| ATT.BRL.0231 | Match barrel | ST | MB | $11,700 (Gate 24 parts ladder P4 (ED-459, under F084)) | Tallis & Bramwell | Regular | Uncommon | G0 / 0 | NONE | NONE | wgt=0;bal=0;heat=0;nse=0;rel=-1;legal=Yes;range_pct=+10;group_pct=-20 | WPN.HGN (SA); WPN.RFL (BL, BR, DM); WPN.HVY (SN) | Slot; Smith | Fussy: jams more below 30% (Reliability) | 1% per fight | 3 | Polished barrel, recessed crown | NONE |
| ATT.BRL.0232 | Hand-lapped match barrel, Tallis & Bramwell | ST | MB | $250,000 (Gate 24 parts ladder P6 (ED-459, under F084)) | Tallis & Bramwell | Friend of the House | Rare | G0 / 2 | NONE | NONE | wgt=0;bal=+1;heat=0;nse=0;rel=-1;legal=Yes;range_pct=+20;group_pct=-35 | WPN.HGN (SA); WPN.RFL (BL, BR, DM); WPN.HVY (SN) | Slot; Smith | Fussy (Reliability); a two-day fit at the Tallis & Bramwell smith | 1% per fight | 1 | Mirror bore, the maker's card in an oak box | SB-003: the $250k barrel (F084 top); provenance=Yes |
| ATT.BRL.0241 | Sealed barrel and action kit | ST | SL | $6,320 (Gate 24 parts ladder P3 (ED-459, under F084)) | Tallis & Bramwell | Regular | Uncommon | G0 / 0 | NONE | NONE | wgt=-1;bal=0;heat=0;nse=0;rel=+2;legal=Yes;harsh=Sealed | WPN.HGN; WPN.RFL; WPN.HVY | Slot; Smith | Heavier | 1% per fight | 3 | Barrel and action in a grey sealed finish, rubber boots | NONE |
| ATT.BRL.0251 | Long-range period barrel | ST | PB | $2,860 (Gate 24 parts ladder P3 (ED-459, under F084)) | Pell & Quarrel, Period Arms | Regular | Uncommon | G0 / 0 | NONE | NONE | wgt=-1;bal=0;heat=0;nse=0;rel=0;legal=Yes;range_pct=+20;reload_d=+3 | WPN.BOW (ML, FL, CB) | Period; Smith | Three seconds slower to load; heavier | 1% per fight | 3 | Octagonal browned barrel | NONE |
| ATT.HGD.0301 | Rail handguard | ST | RH | $890 (Gate 24 parts ladder P2 (ED-459, under F084)) | Ostvald Werke | Known | Uncommon | G0 / 0 | NONE | NONE | wgt=-1;bal=0;heat=0;nse=0;rel=0;legal=Yes;rail=Yes | WPN.RFL; WPN.HVY (PU, SE, DR, SN) | Slot; Bench | Heavier | 1% per fight | 4 | Long four-sided railed tube | rail=Yes: a light and a fore-grip may both be fitted (A3) |
| ATT.HGD.0302 | Free-floating handguard | ST | RH | $1,620 (Gate 24 parts ladder P2 (ED-459, under F084)) | Ostvald Werke | Regular | Uncommon | G0 / 0 | NONE | NONE | wgt=0;bal=+1;heat=0;nse=0;rel=0;legal=Yes;range_pct=+5;rail=No | WPN.RFL (AR, CB, DM); WPN.HVY (SN) | Slot; Bench | No rail: a light and a fore-grip cannot both fit | 1% per fight | 3 | Slim round handguard with vent slots | NONE |
| ATT.HGD.0303 | Heat shield | ST | HS | $1,080 (Gate 24 parts ladder P2 (ED-459, under F084)) | Krasny Kuznets | Known | Uncommon | G0 / 0 | NONE | NONE | wgt=-1;bal=0;heat=+2;nse=0;rel=0;legal=Yes | WPN.HVY (LM, MM, HM) | Slot; Bench | Heavier; machine guns only | 1% per fight | 4 | Perforated steel jacket over the barrel | NONE |
| ATT.HGD.0304 | Launcher shroud | ST | HS | $2,040 (Gate 24 parts ladder P3 (ED-459, under F084)) | Krasny Kuznets | Regular | Uncommon | G0 / 0 | NONE | NONE | wgt=-1;bal=0;heat=0;nse=0;rel=0;legal=Yes;reload_d=-0.5 | WPN.EXP (RL, RC, HG, VW, FL, NC; key-class rows included, Gate 18) | Slot; Bench | Heavier; launchers only | 1% per fight | 3 | Quilted shroud over the tube, leather straps | NONE |
| ATT.UBR.0401 | Vertical fore-grip | ST | FG | $315 (Gate 24 parts ladder P1 (ED-459, under F084)) | Ostvald Werke | Stranger | Common | G0 / 0 | NONE | NONE | wgt=0;bal=+1;heat=0;nse=0;rel=0;legal=Yes;ready_d=+0.03 | WPN.RFL; WPN.HVY (PU, SE, DR, LM); WPN.HGN (MP) | Rail; Hand | A little slower to the eye | 1% per fight | 5 | Plain polymer stub grip | NONE |
| ATT.UBR.0402 | Angled fore-grip | ST | FG | $345 (Gate 24 parts ladder P1 (ED-459, under F084)) | Ostvald Werke | Stranger | Common | G0 / 0 | NONE | NONE | wgt=+1;bal=-1;heat=0;nse=0;rel=0;legal=Yes;ready_d=-0.04 | WPN.RFL; WPN.HVY (PU, SE, DR, LM) | Rail; Hand | Less grip on recoil (Balance) | 1% per fight | 4 | Low angled polymer wedge | NONE |
| ATT.UBR.0403 | Folding bipod | ST | BP | $770 (Gate 24 parts ladder P2 (ED-459, under F084)) | Krasny Kuznets | Known | Uncommon | G0 / 0 | NONE | NONE | wgt=-1;bal=0;heat=0;nse=0;rel=0;legal=Yes;brace=Bipod;ready_d=+0.10 | WPN.RFL (BL, BR, AR, DM); WPN.HVY (LM, MM, SN, AM) | Rail; Hand | Heavier and slower to the eye unbraced | 1% per fight | 4 | Two spring legs folded under the fore-end | NONE |
| ATT.UBR.0404 | Heavy tripod | ST | BP | $2,710 (Gate 24 parts ladder P3 (ED-459, under F084)) | Krasny Kuznets | Regular | Uncommon | G0 / 0 | NONE | NONE | wgt=-3;bal=0;heat=0;nse=0;rel=0;legal=Yes;brace=Tripod;deploy_s=3;range_pct=+10 | WPN.HVY (LM, MM, HM) | Rail; Hand | Must be set down (3 s) to fire; carried apart it fills a duffel | 1% per fight | 3 | Three steel legs, traverse head, canvas cover | carry=Heavy; a duffel (one hand: sprint -10%, one-handed weapons only) when carried apart |
| ATT.UBR.0405 | Underbarrel launcher clamp | ST | CL | $695 (Gate 24 parts ladder P2 (ED-459, under F084)) | Krasny Kuznets | Known | Uncommon | G0 / 0 | NONE | NONE | wgt=-2;bal=-1;heat=0;nse=0;rel=0;legal=Yes;ugl=Yes | WPN.RFL (BR, AR, CB); WPN.EXP.0012 | Rail; Bench | Heavy and front-heavy | 1% per fight | 4 | Steel clamp bracket under the fore-end | Fits WPN.EXP.0012 under a Gate 16 rifle (Gate 18) |
| ATT.UBR.0406 | Bayonet | ST | BY | $385 (Gate 24 parts ladder P1 (ED-459, under F084)) | Krasny Kuznets | Known | Uncommon | G0 / 0 | NONE | NONE | wgt=-1;bal=-1;heat=0;nse=0;rel=0;legal=Yes;melee=Thrust;card=G1 | WPN.RFL (BL, BR, AR); WPN.HVY (PU); WPN.BOW (FL) | Slot; Hand | Front-heavy; slower to the eye | 1% per fight | 4 | Blade on a ring and lug, steel scabbard | The rifle thrusts as a Gate 13 card G1, lean Even, reach Long (Gate 13 A1, A3); harm Gate 27 |
| ATT.LGT.0501 | Weapon light | ST | LT | $290 (Gate 24 parts ladder P1 (ED-459, under F084)) | Ostvald Werke | Stranger | Common | G0 / 0 | NONE | NONE | wgt=0;bal=0;heat=0;nse=0;rel=0;legal=Yes;light_m=40;seen_m=100 | WPN.HGN; WPN.RFL; WPN.HVY; WPN.LSL | Rail; Hand | A lit light shows you to anyone within 100 m | 1% per fight | 5 | Short knurled torch in a rail clamp | NONE |
| ATT.LGT.0502 | Laser aiming module | ST | LS | $1,170 (Gate 24 parts ladder P2 (ED-459, under F084)) | Ostvald Werke | Known | Uncommon | G0 / 0 | NONE | NONE | wgt=0;bal=0;heat=0;nse=0;rel=-1;legal=Yes;laser=Yes;hip_pct=-25;seen_m=60 | WPN.HGN; WPN.RFL; WPN.HVY; WPN.LSL | Rail; Hand | The beam shows you within 60 m; fogs in rain (Reliability) | 1% per fight | 4 | Small box with a red lens | NONE |
| ATT.LGT.0503 | Light and laser unit | ST | LS | $2,180 (Gate 24 parts ladder P3 (ED-459, under F084)) | Ostvald Werke | Regular | Uncommon | G0 / 0 | NONE | NONE | wgt=-1;bal=0;heat=0;nse=0;rel=-1;legal=Yes;light_m=40;laser=Yes;hip_pct=-25;seen_m=100 | WPN.HGN; WPN.RFL; WPN.HVY | Rail; Hand | Heavier; shows you within 100 m when lit | 1% per fight | 3 | Boxy unit with a torch lens and a laser lens | NONE |
| ATT.STK.0601 | Two-point quick sling | ST | SG | $200 (Gate 24 parts ladder P1 (ED-459, under F084)) | Liberty Hollow Firearms Co. | Stranger | Common | G0 / 0 | NONE | NONE | wgt=0;bal=0;heat=0;nse=0;rel=0;legal=Yes;ready_d=-0.10 | WPN.RFL; WPN.HVY; WPN.BOW | Slot; Hand | Faster only from the sling; no gain in hand | 1% per fight | 5 | Wide nylon sling with a pull tab | Takes no bench slot (rides on the swivels; SB-003 "$200 (a sling)") |
| ATT.STK.0602 | Folding stock | ST | FS | $565 (Gate 24 parts ladder P2 (ED-459, under F084)) | Ostvald Werke | Known | Uncommon | G0 / 0 | NONE | NONE | wgt=+1;bal=-1;heat=0;nse=0;rel=0;legal=Yes | WPN.RFL (SM, AR, CB); WPN.HGN (MP) | Slot; Bench | Less steady (Balance) | 1% per fight | 4 | Tubular stock folded flat to the side | NONE |
| ATT.STK.0603 | Adjustable stock | ST | AS | $745 (Gate 24 parts ladder P2 (ED-459, under F084)) | Ostvald Werke | Known | Uncommon | G0 / 0 | NONE | NONE | wgt=-1;bal=+1;heat=0;nse=0;rel=0;legal=Yes | WPN.RFL (SM, AR, CB, DM); WPN.HVY (PU, SE, LM) | Slot; Bench | Heavier | 1% per fight | 4 | Sliding polymer stock with a cheek rest | NONE |
| ATT.STK.0604 | Skeleton stock | ST | FS | $1,310 (Gate 24 parts ladder P2 (ED-459, under F084)) | Ostvald Werke | Regular | Uncommon | G0 / 0 | NONE | NONE | wgt=+2;bal=-1;heat=0;nse=0;rel=0;legal=Yes | WPN.RFL (SM, AR, CB); WPN.HVY (PU) | Slot; Bench | Less steady (Balance) | 1% per fight | 3 | Bare wire-frame stock | NONE |
| ATT.STK.0605 | Recoil-pad stock | ST | AS | $1,960 (Gate 24 parts ladder P2 (ED-459, under F084)) | Liberty Hollow Firearms Co. | Known | Uncommon | G0 / 0 | NONE | NONE | wgt=-1;bal=+2;heat=0;nse=0;rel=0;legal=Yes | WPN.RFL (LV, BL, BR); WPN.HVY (PU, BK, SN, AM) | Slot; Bench | Heavier | 1% per fight | 3 | Walnut stock with a thick red rubber pad | NONE |
| ATT.STK.0606 | Pistol shoulder stock | ST | PS | $2,090 (Gate 24 parts ladder P3 (ED-459, under F084)) | Liberty Hollow Firearms Co. | Regular | Uncommon | G0 / 0 | NONE | NONE | wgt=0;bal=+2;heat=0;nse=0;rel=0;legal=Yes;range_pct=+15;ready_d=+0.20 | WPN.HGN (SA, SX, MP) | Slot; Bench | Slow to bring up; only on pistols with a stock lug | 1% per fight | 3 | Folding wire stock with a steel lug | NONE |
| ATT.STK.0607 | Carved period stock | ST | PD | $3,830 (Gate 24 parts ladder P3 (ED-459, under F084)) | Pell & Quarrel, Period Arms | Regular | Uncommon | G0 / 0 | NONE | NONE | wgt=-1;bal=+1;heat=0;nse=0;rel=0;legal=Yes | WPN.BOW (ML, FL, CB, XB) | Period; Bench | Heavier | 1% per fight | 2 | Carved walnut stock, brass patch box | NONE |
| ATT.STK.0608 | Cheek riser | ST | CR | $490 (Gate 24 parts ladder P1 (ED-459, under F084)) | Tallis & Bramwell | Known | Uncommon | G0 / 0 | NONE | NONE | wgt=0;bal=+1;heat=0;nse=0;rel=0;legal=Yes;ready_d=+0.03;needs=a scope | WPN.RFL (BL, BR, DM); WPN.HVY (SN, AM) | Slot; Hand | Helps only behind a scope; slower without one | 1% per fight | 4 | Leather lace-on cheek pad | No bench slot: laces onto the fitted stock |
| ATT.GRP.0701 | Rubber wrap grip | ST | PG | $205 (Gate 24 parts ladder P1 (ED-459, under F084)) | Ostvald Werke | Stranger | Common | G0 / 0 | NONE | NONE | wgt=0;bal=+1;heat=0;nse=0;rel=-1;legal=Yes;wet=Holds | WPN.HGN; WPN.RFL; WPN.HVY | Slot; Hand | The rubber tears: wears out faster (Reliability) | 1% per fight | 5 | Black rubber sleeve with finger grooves | NONE |
| ATT.GRP.0702 | Target grip with palm shelf | ST | PG | $1,030 (Gate 24 parts ladder P2 (ED-459, under F084)) | Calavera Armas | Known | Uncommon | G0 / 0 | NONE | NONE | wgt=0;bal=+2;heat=0;nse=0;rel=0;legal=Yes;ready_d=+0.05;draw=Slower | WPN.HGN (RV, SA) | Slot; Bench | Bulky: slower out of the holster | 1% per fight | 3 | Carved wood grip with a palm shelf | NONE |
| ATT.GRP.0703 | Slim carry grip | ST | PG | $455 (Gate 24 parts ladder P1 (ED-459, under F084)) | Ostvald Werke | Stranger | Common | G0 / 0 | NONE | NONE | wgt=0;bal=-1;heat=0;nse=0;rel=0;legal=Yes;ready_d=-0.05 | WPN.HGN | Slot; Bench | Less grip on recoil (Balance) | 1% per fight | 4 | Thin flat panels | NONE |
| ATT.GRP.0711 | Leather grip wrap, melee | ST | MW | $285 (Gate 24 parts ladder P1 (ED-459, under F084)) | Tsurugi Kōsaku | Stranger | Common | G0 / 0 | NONE | NONE | wgt=0;bal=0;heat=0;nse=0;rel=0;legal=Yes;disarm_pct=-50;wear=+0.25% | WPN.MEL; WPN.LSL (BT, SG, TL) | Melee; Hand | Wears faster than the bare handle | 1% per fight | 5 | Oiled leather wound over the handle | NONE |
| ATT.GRP.0712 | Ray-skin and cord wrap, melee | ST | MW | $1,420 (Gate 24 parts ladder P2 (ED-459, under F084)) | Tsurugi Kōsaku | Regular | Uncommon | G0 / 0 | NONE | NONE | wgt=0;bal=0;heat=0;nse=0;rel=0;legal=Yes;disarm_pct=-75;wear=+0.25% | WPN.MEL (cut, thrust, hack actions) | Melee; Bench | Wears faster than the bare handle; edged weapons only | 1% per fight | 3 | Pale pebbled skin under a black diamond cord wrap | NONE |
| ATT.GRP.0721 | Bow riser grip | ST | BG | $365 (Gate 24 parts ladder P1 (ED-459, under F084)) | Liberty Hollow Firearms Co. | Stranger | Common | G0 / 0 | NONE | NONE | wgt=-1;bal=+1;heat=0;nse=0;rel=0;legal=Yes | WPN.BOW (BW, XB) | Bow; Hand | Heavier | 1% per fight | 4 | Moulded wooden grip shell | NONE |
| ATT.TRG.0801 | Light match trigger | ST | MT | $1,740 (Gate 24 parts ladder P2 (ED-459, under F084)) | Tsurugi Kōsaku | Regular | Uncommon | G0 / 0 | NONE | NONE | wgt=0;bal=+1;heat=0;nse=0;rel=-1;legal=Yes;first_d=-0.05 | WPN.HGN (SA); WPN.RFL (BL, BR, AR, DM); WPN.HVY (SN) | Slot; Smith | Custom trigger: jams more below 30% (Reliability) | 1% per fight | 3 | Skeletonised flat trigger blade | NONE |
| ATT.TRG.0802 | Duty trigger | ST | DT | $645 (Gate 24 parts ladder P2 (ED-459, under F084)) | Ostvald Werke | Known | Uncommon | G0 / 0 | NONE | NONE | wgt=0;bal=-1;heat=0;nse=0;rel=+1;legal=Yes | WPN.HGN; WPN.RFL; WPN.HVY | Slot; Bench | A heavy pull: less steady (Balance) | 1% per fight | 4 | Plain curved trigger in a polymer housing | NONE |
| ATT.TRG.0803 | Double-set trigger, period | ST | ST | $2,560 (Gate 24 parts ladder P3 (ED-459, under F084)) | Pell & Quarrel, Period Arms | Regular | Uncommon | G0 / 0 | NONE | NONE | wgt=0;bal=+2;heat=0;nse=0;rel=0;legal=Yes;first_d=+0.30 | WPN.BOW (FL, CB, PN); WPN.RFL (LV, BL) | Period; Smith | Setting it costs 0.3 s before the first shot | 1% per fight | 3 | Two brass triggers, front and back | NONE |
| ATT.TRG.0804 | Smooth crossbow release | ST | XR | $1,265 (Gate 24 parts ladder P2 (ED-459, under F084)) | Pell & Quarrel, Period Arms | Known | Uncommon | G0 / 0 | NONE | NONE | wgt=-1;bal=+1;heat=0;nse=+1;rel=0;legal=Yes | WPN.BOW (XB) | Bow; Bench | Heavier | 1% per fight | 3 | Steel release with a soft rubber stop | NONE |
| ATT.MAG.0901 | Extended pistol magazine | ST | EX | $425 (Gate 24 parts ladder P1 (ED-459, under F084)) | Calavera Armas | Stranger | Common | G0 / 0 | NONE | NONE | wgt=-1;bal=0;heat=0;nse=0;rel=-1;legal=Yes;shots_pct=+50;reload_d=+0.2 | WPN.HGN (SA, SX, MP) | Slot; Hand | Heavier, jams more (Reliability), slower to swap | 1% per fight | 4 | Long magazine jutting from the grip | NONE |
| ATT.MAG.0902 | Rifle drum | ST | DR | $3,060 (Gate 24 parts ladder P3 (ED-459, under F084)) | Krasny Kuznets | Regular | Uncommon | G0 / 0 | NONE | NONE | wgt=-2;bal=0;heat=0;nse=0;rel=-1;legal=Yes;shots_pct=+100;reload_d=+2.0 | WPN.RFL (SM, AR); WPN.HVY (LM, DR) | Slot; Hand | Heavy, jams more, two seconds slower to change | 1% per fight | 3 | Fat round drum under the receiver | NONE |
| ATT.MAG.0903 | Twenty-round box for the drum-fed SMG | ST | BX | $225 (Gate 24 parts ladder P1 (ED-459, under F084)) | Liberty Hollow Firearms Co. | Stranger | Common | G0 / 0 | NONE | NONE | wgt=+1;bal=0;heat=0;nse=0;rel=0;legal=Yes;shots=20;reload_s=2.5 | WPN.RFL.0001 | Slot; Hand | Twenty shots, not fifty | 1% per fight | 4 | Straight stick magazine | Gate 16 RFL.0001: swaps the 50-round drum for a 2.5 s reload |
| ATT.MAG.0904 | Magazine coupler | ST | QC | $405 (Gate 24 parts ladder P1 (ED-459, under F084)) | Ostvald Werke | Stranger | Common | G0 / 0 | NONE | NONE | wgt=-1;bal=0;heat=0;nse=0;rel=0;legal=Yes;reload2_d=-0.6 | WPN.RFL (SM, AR, CB) | Slot; Hand | Heavier; only the second magazine is quicker | 1% per fight | 5 | Two magazines clamped side by side | NONE |
| ATT.MAG.0905 | Revolver speed loader | ST | SL | $355 (Gate 24 parts ladder P1 (ED-459, under F084)) | Liberty Hollow Firearms Co. | Stranger | Common | G0 / 0 | NONE | NONE | wgt=0;bal=0;heat=0;nse=0;rel=0;legal=Yes;reload_pct=-40 | WPN.HGN (RV) | Slot; Hand | Only the next full load is quicker; one per pocket | 1% per fight | 5 | Round loader with a twist knob | carry=Light; pockets (one small item) |
| ATT.MAG.0906 | Spare cylinder | ST | CY | $1,520 (Gate 24 parts ladder P2 (ED-459, under F084)) | Pell & Quarrel, Period Arms | Known | Uncommon | G0 / 0 | NONE | NONE | wgt=-1;bal=0;heat=0;nse=0;rel=0;legal=Yes;reload_s=4 | WPN.BOW (CB); WPN.HGN (RV: single-action only) | Period; Hand | Heavier; single-action and cap-and-ball revolvers only | 1% per fight | 3 | A spare loaded cylinder in a leather pouch | carry=Light; pockets (one small item) |
| ATT.MAG.0907 | Shotgun tube extension | ST | TE | $585 (Gate 24 parts ladder P2 (ED-459, under F084)) | Liberty Hollow Firearms Co. | Known | Uncommon | G0 / 0 | NONE | NONE | wgt=-1;bal=-1;heat=0;nse=0;rel=0;legal=Yes;shots_d=+3 | WPN.HVY (PU, SE) | Slot; Bench | Heavier and front-heavy | 1% per fight | 4 | Tube extension clamped to the barrel | NONE |
| ATT.BWS.1001 | Low-stretch bowstring | ST | FS | $295 (Gate 24 parts ladder P1 (ED-459, under F084)) | Pell & Quarrel, Period Arms | Stranger | Common | G0 / 0 | NONE | NONE | wgt=0;bal=0;heat=0;nse=0;rel=-1;legal=Yes;range_pct=+10 | WPN.BOW (BW) | Bow; Hand | Frays sooner (Reliability) | 1.5% per fight | 5 | Thin waxed string, bright serving | NONE |
| ATT.BWS.1002 | String dampers | ST | DP | $375 (Gate 24 parts ladder P1 (ED-459, under F084)) | Liberty Hollow Firearms Co. | Stranger | Common | G0 / 0 | NONE | NONE | wgt=0;bal=0;heat=0;nse=0;rel=0;legal=Yes;noise_step=-1;range_pct=-5 | WPN.BOW (XB) | Bow; Hand | A little less reach; crossbows only | 1% per fight | 4 | Rubber whiskers on the string | NONE |
| ATT.BWS.1003 | Heavy steel prod | ST | PR | $1,690 (Gate 24 parts ladder P2 (ED-459, under F084)) | Pell & Quarrel, Period Arms | Regular | Uncommon | G0 / 0 | NONE | NONE | wgt=-1;bal=0;heat=0;nse=0;rel=0;legal=Yes;range_pct=+15;reload_d=+2 | WPN.BOW (XB) | Bow; Smith | Two seconds slower to span; heavier | 1% per fight | 3 | Thick blued steel bow limb | NONE |
| ATT.EDG.1101 | Honed edge | ST | HE | $250 (Gate 24 parts ladder P1 (ED-459, under F084)) | Tsurugi Kōsaku | Stranger | Common | G0 / 0 | NONE | NONE | wgt=0;bal=0;heat=0;nse=0;rel=0;legal=Yes;lean=Power +1 notch;wear=+0.25% | WPN.MEL (cut, thrust, hack actions) | Melee; Bench | Wears faster: the edge needs the repair sooner | 1% per fight | 4 | Mirror-bright bevel along the edge | NONE |
| ATT.EDG.1102 | Studded striking head | ST | SH | $635 (Gate 24 parts ladder P2 (ED-459, under F084)) | Golden Carp Arsenal | Known | Uncommon | G0 / 0 | NONE | NONE | wgt=-1;bal=0;heat=0;nse=0;rel=0;legal=Yes;lean=Power +1 notch | WPN.MEL (crush actions); WPN.LSL (BT) | Melee; Bench | Heavier: slower to ready | 1% per fight | 4 | Iron studs set in a band round the head | NONE |
| ATT.BAL.1201 | Pommel counterweight | ST | PW | $420 (Gate 24 parts ladder P1 (ED-459, under F084)) | Pell & Quarrel, Period Arms | Stranger | Common | G0 / 0 | NONE | NONE | wgt=-1;bal=0;heat=0;nse=0;rel=0;legal=Yes;lean=Pace +1 notch | WPN.MEL | Melee; Bench | Heavier at the hand; lighter hits | 1% per fight | 4 | Brass nut weight on the pommel | NONE |
| ATT.BAL.1202 | Head weight | ST | HW | $505 (Gate 24 parts ladder P2 (ED-459, under F084)) | Golden Carp Arsenal | Known | Uncommon | G0 / 0 | NONE | NONE | wgt=-2;bal=0;heat=0;nse=0;rel=0;legal=Yes;lean=Power +1 notch | WPN.MEL (crush, hack actions); WPN.LSL (TL) | Melee; Bench | Much heavier: slowest to ready of the head parts | 1% per fight | 4 | Weighted steel collar below the head | NONE |
| ATT.PRX.1301 | High-capacity cell housing | PX | CE | $38,600 (Gate 24 parts ladder P5 (ED-459, under F084)) | Bates Defense Solutions | Web | Rare | G0 / 1 | NONE | NONE | wgt=-1;bal=0;heat=0;nse=0;rel=0;legal=Yes;cell_pct=+50 | WPN.PRO (EM, DE, SN, AD) | Cell; Bench | Heavier | 1% per fight | 3 | White housing twice the usual length, serial screen; takes the line's Gate 26 cell or power pack | NONE |
| ATT.PRX.1302 | Quick-swap cell housing | PX | CE | $46,200 (Gate 24 parts ladder P5 (ED-459, under F084)) | Bates Defense Solutions | Web | Rare | G0 / 1 | NONE | NONE | wgt=0;bal=0;heat=0;nse=0;rel=0;legal=Yes;cell_pct=-20;reload_pct=-40 | WPN.PRO (EM, DE, SN, AD) | Cell; Bench | Fewer shots per cell | 1% per fight | 2 | Slim white housing with a pull loop; takes the line's Gate 26 cell or power pack | NONE |
| ATT.PRX.1311 | Cooling jacket | PX | CJ | $57,700 (Gate 24 parts ladder P5 (ED-459, under F084)) | Bates Defense Solutions | Web | Rare | G0 / 1 | NONE | NONE | wgt=-1;bal=0;heat=+2;nse=0;rel=0;legal=Yes;cool_pct=-30 | WPN.PRO (AD, EX); WPN.PRO.0055 to 0058 (DE burning-laser rows) | Cell; Bench | Heavier | 1% per fight | 3 | Finned white sleeve with a blue fan port | NONE |
| ATT.PRX.1312 | Liquid cooling jacket | PX | CJ | $112,400 (Gate 24 parts ladder P6 (ED-459, under F084)) | Bates Defense Solutions | Web | Rare | G0 / 2 | NONE | NONE | wgt=-2;bal=0;heat=+3;nse=0;rel=0;legal=Yes;cool_pct=-50 | WPN.PRO (AD, EX); WPN.PRO.0055 to 0058 (DE burning-laser rows) | Cell; Bench | Much heavier | 1% per fight | 2 | Clear tubes of blue coolant round the barrel | NONE |
| ATT.PRX.1313 | Chamber cooling jacket | PX | CJ | $31,850 (Gate 24 parts ladder P5 (ED-459, under F084)) | Bates Defense Solutions | Web | Rare | G0 / 1 | NONE | NONE | wgt=-1;bal=0;heat=+2;nse=0;rel=0;legal=Yes | WPN.PRO (CL) | Cell; Bench | Heavier | 1% per fight | 3 | Ribbed white collar round the chamber, small vent grille | Heat +2 lengthens the caseless line's `heat_s` 6 s before a cook-off to 7.2 s (A1) |
| ATT.PRX.1321 | Target-painting firmware | PX | FW | $134,500 (Gate 24 parts ladder P6 (ED-459, under F084)) | Bates Defense Solutions | Web | Rare | G0 / 2 | NONE | NONE | wgt=0;bal=+1;heat=0;nse=0;rel=0;legal=Yes;paint_pct=-25;reload_pct=+20 | WPN.PRO.0081 to 0084 (GD guided-round carbine rows) | Cell; Bench | Slower to reload (+20%) | 1% per fight | 2 | Firmware card in a white sleeve, update screen on the stock | NONE |
| ATT.PRX.1322 | Fast-charge firmware | PX | FW | $168,900 (Gate 24 parts ladder P6 (ED-459, under F084)) | Bates Defense Solutions | Web | Rare | G0 / 2 | NONE | NONE | wgt=0;bal=0;heat=0;nse=0;rel=0;legal=Yes;charge_pct=-20;cell_pct=-25 | WPN.PRO (EM) | Cell; Bench | Drains the cell: 25% fewer shots per cell | 1% per fight | 1 | Firmware card with a green charge stripe | NONE |
| ATT.PRX.1323 | Fault-clearing firmware | PX | FW | $27,350 (Gate 24 parts ladder P5 (ED-459, under F084)) | Bates Defense Solutions | Web | Rare | G0 / 1 | NONE | NONE | wgt=0;bal=0;heat=0;nse=0;rel=0;legal=Yes;clear_d=-0.5;reload_pct=+10 | WPN.PRO (RB, CL, FL, SR, EM, DE, SN, AD, GD, EX) | Cell; Bench | Slower to reload (+10%): a self-test runs at each load | 1% per fight | 3 | Firmware card in a grey sleeve, amber status lamp | `clear_s` never below 0.5 s |
| ATT.PRX.1324 | Aim-settling firmware | PX | FW | $44,750 (Gate 24 parts ladder P5 (ED-459, under F084)) | Bates Defense Solutions | Web | Rare | G0 / 1 | NONE | NONE | wgt=0;bal=+2;heat=0;nse=0;rel=0;legal=Yes;first_d=+0.05 | WPN.PRO (RB, CL, FL, SR, EM, DE, SN, AD, GD, EX) | Cell; Bench | The first shot waits 0.05 s for the aim to settle | 1% per fight | 3 | Firmware card with a blue level-bubble icon | NONE |
| ATT.PRX.1325 | Fast-cycle firmware | PX | FW | $52,450 (Gate 24 parts ladder P5 (ED-459, under F084)) | Bates Defense Solutions | Web | Rare | G0 / 1 | NONE | NONE | wgt=0;bal=0;heat=0;nse=0;rel=-1;legal=Yes;reload_pct=-20 | WPN.PRO (RB, FL, SR, GD) | Cell; Bench | Jams more below 30% condition (Reliability) | 1% per fight | 3 | Firmware card with a red feed-arrow stripe | NONE |
| ATT.FLD.1401 | Field kit, light arms | FK | FK | $1,190 (Gate 24 parts ladder P2 (ED-459, under F084)) | Copperbend Tool & Powder Co. | Stranger | Common | G0 / 0 | NONE | NONE | wgt=0;bal=0;heat=0;nse=0;rel=0;legal=Yes;restore=to 30%;input_s=6;max_cost=1 | WPN.HGN; WPN.MEL; WPN.LSL; WPN.BOW (G0 rows of Light carry) | NONE; Hand | One use; back to 30% only; costs 1 maximum condition | NONE | NONE | Canvas roll: brushes, pins, oil, a small vice | carry=Light; pockets (one small item) |
| ATT.FLD.1402 | Field kit, long arms | FK | FK | $2,360 (Gate 24 parts ladder P3 (ED-459, under F084)) | Copperbend Tool & Powder Co. | Stranger | Common | G0 / 0 | NONE | NONE | wgt=0;bal=0;heat=0;nse=0;rel=0;legal=Yes;restore=to 30%;input_s=8;max_cost=1 | WPN.RFL; WPN.HVY; WPN.BOW; WPN.EXP (G0 rows of Medium or Heavy carry) | NONE; Hand | One use; back to 30% only; costs 1 maximum condition | NONE | NONE | Tin box with rods, springs and a parts tray | carry=Light; backpack (5 kg of goods) |

---

## F. Price-band choice check (K3)

### F1. The ladder (ED-459)

Street parts run on this gate's **parts ladder** under Gate 4 F084 (gun parts, "a sling to a match barrel", $200 to $250k per part). The graded scopes run on Gate 6 G's safari ladder (F001 to F005). No band's floor equals another band's ceiling (ED-360, ED-372), and the street bands sit between the graded ones, so no part shares a price with a graded row:

| Band | Range | Tier (Gate 10 B3, by price) | Rows |
| --- | --- | --- | --- |
| P1 | $200 to $499 | 0 | 25 |
| P2 | $500 to $1,999 | 0 | 32 |
| P3 | $2,000 to $7,999 | 0 | 21 |
| P4 | $8,000 to $18,749 | 0 | 4 |
| G1 | $18,750 to $25,000 (F001) | 1 | 2 |
| P5 | $25,001 to $74,999 | 1 | 7 |
| G2 | $75,000 to $100,000 (F002) | 2 | 2 |
| P6 | $100,001 to $250,000 (F084's top) | 2 | 4 |
| G3 | $300,000 to $400,000 (F003) | 3 | 2 |
| G4 | $1,125,000 to $1,500,000 (F004) | 4 | 2 |
| G5 | $3,750,000 to $5,000,000 (F005) | 5 | 2 |

P1's floor is F084's $200 (SB-003's sling); P6's ceiling is F084's $250k (SB-003's match barrel). The graded scopes are priced above F084's top because Gate 6 G prices the scope slot on the safari ladder; that reading is logged as XC-15.

### F2. Shared slots: each family wins one fixed fact and gives up another (ED-460; Gate 13 a1 and a2 R-1)

Under ED-316, Gate 6 G's same-price and dearer-row rules run inside one family of a slot. Where two families or lines share a slot, each wins one fact the other cannot have and gives one up:

| Slot | Family or line | Wins (no row of the other has it) | Gives up |
| --- | --- | --- | --- |
| Under (long guns) | UBR | A brace, Balance, the launcher clamp or the bayonet's thrust | Light and laser: no UBR row lights the room or tightens hip fire |
| Under (long guns) | LGT | Light (40 m) and laser (hip fire −25%) | Balance: no LGT row has a + Balance step, and every one shows you to others (60 to 100 m) |
| Head (melee) | EDG | A Power notch at no more than one Weight step | EDG.1101 wears faster (+0.25% per fight); EDG.1102 fits crush actions only |
| Head (melee) | BAL head weight (1202) | A Power notch with no extra wear, on both crush and hack actions | Two Weight steps: the slowest to ready of the head parts |
| Scope (Gate 6 D.7) | FX line (OW, 4x) | Ready time (+0.05 s against +0.15 s) and the lower price at every grade | Zoom (4x against 3-12x), and durability (mlpr 3 or 2 against 2 or 1) |
| Scope (Gate 6 D.7) | VR line (TB, 3-12x) | Zoom and durability | Ready time and price |

A script checked every pair across each shared slot, ignoring `applies_to`: no part is equal or better on every key at the same or a lower price.

### F3. Graded scopes (Gate 6 G; ED-459)

Gate 6 D.7's scope slot gives Reach 50 and Steadiness 100. A grade's points are the slot's times the grade's share (20%, 40%, 60%, 80%, 100%), and a spread moves at most half of the smaller rating's share:

| Grade | Share: Reach / Steadiness | FX row: points (lean Steadiness) | VR row: points (lean Reach) | mlpr FX, VR |
| --- | --- | --- | --- | --- |
| G1 | 10 / 20 | 0061 $19,300: 5 / 25 | 0071 $22,700: 15 / 15 | 3, 2 |
| G2 | 20 / 40 | 0062 $81,500: 10 / 50 | 0072 $93,700: 30 / 30 | 3, 2 |
| G3 | 30 / 60 | 0063 $326,000: 15 / 75 | 0073 $371,500: 45 / 45 | 3, 2 |
| G4 | 40 / 80 | 0064 $1,185,000: 20 / 100 | 0074 $1,342,000: 60 / 60 | 2, 1 |
| G5 | 50 / 100 | 0065 $3,820,000: 50 / 100 (no spread: Steadiness is at the cap of 100) | 0075 $4,370,000: 50 / 100 (no spread, as FX G5: on a G4 or G5 rifle that already brings Reach 40 or 50, Gate 6 B's cap of 100 would eat a Reach lean; VR buys zoom and durability, never points) | 2, 1 |

Checked by script: every price inside its grade's band; points total the share; no spread above half the smaller share; no rating above 100 (Gate 6 B); one lean per line, so no duplicate lean in a grade; the dearer row of a grade never loses more maximum condition per repair. Chrome eyes replace the scope (ED-124), so a chromed hunter buys none of these.

### F4. Street parts: what each wins at its band

A script compared every pair of street parts inside each family (with and without the `applies_to` escape) and across each shared slot. No part is equal or better on every key (the six steps, every A2 key, Legality and mlpr) at the same or a lower price. Every part pays for its gain in a step, a key, Legality, or its slot; the flash hider (0131) and the chokes have no stat cost, and pay by holding the Muzzle slot a brake or suppressor would use.

| Band | Rows, cheapest first | What each wins at |
| --- | --- | --- |
| P1 ($200 to $499) | STK.0601 $200; GRP.0701 $205; MAG.0903 $225; OPT.0011 $240; MUZ.0141 $245; EDG.1101 $250; MUZ.0142 $255; MUZ.0131 $265; GRP.0711 $285; LGT.0501 $290; BWS.1001 $295; UBR.0401 $315; OPT.0013 $335; UBR.0402 $345; MAG.0905 $355; GRP.0721 $365; BWS.1002 $375; UBR.0406 $385; MAG.0904 $405; OPT.0041 $415; BAL.1201 $420; MAG.0901 $425; MUZ.0105 $435; GRP.0703 $455; STK.0608 $490 | Sling: the cheapest part, −0.10 s ready from carry, no slot. Rubber wrap: Balance +1, holds wet. 20-round box: RFL.0001's 2.5 s reload. Fibre sights: −0.05 s by day. Full choke: cone −30%. Honed edge: a Power notch with no Weight step. Spreader choke: cone +30%. Flash hider: hides the flash. Leather wrap: disarm −50%. Light: 40 m. Low-stretch string: bow range +10%. Vertical fore-grip: Balance +1. Aperture: range +5%. Angled fore-grip: −0.04 s ready. Speed loader: revolver reload −40%. Bow grip: Balance +1 on a bow. Dampers: a crossbow one noise step quieter. Bayonet: Gate 13's thrust. Coupler: second reload −0.6 s. Bow sight: pins at 20, 40 and 60 m. Pommel: a Pace notch. Extended magazine: +50% rounds. Wrapped suppressor: the cheapest quiet part. Slim grip: −0.05 s handgun ready. Cheek riser: Balance +1 with a scope, no slot |
| P2 ($500 to $1,999) | BAL.1202 $505; MUZ.0121 $535; STK.0602 $565; OPT.0012 $570; MAG.0907 $585; OPT.0021 $615; EDG.1102 $635; TRG.0802 $645; UBR.0405 $695; OPT.0014 $735; STK.0603 $745; UBR.0403 $770; MUZ.0111 $830; HGD.0301 $890; GRP.0702 $1,030; MUZ.0101 $1,060; HGD.0303 $1,080; LGT.0502 $1,170; FLD.1401 $1,190; OPT.0001 $1,230; TRG.0804 $1,265; STK.0604 $1,310; OPT.0022 $1,340; GRP.0712 $1,420; BRL.0201 $1,470; MAG.0906 $1,520; OPT.0042 $1,560; HGD.0302 $1,620; BWS.1003 $1,690; TRG.0801 $1,740; BRL.0211 $1,880; STK.0605 $1,960 | Head weight: Power on crush and hack, no wear. Compensator: Balance +1 on handguns and carbines. Folding stock: Weight +1. Glow dots: works at night. Tube extension: +3 shells. Open reflex: a handgun dot, −0.08 s. Studded head: Power on crush, one Weight step. Duty trigger: Reliability +1. Clamp: carries the Gate 18 launcher. Tang sight: +10% range on period arms. Adjustable stock: Balance +1. Bipod: the bipod brace. Brake: Balance +2. Rail handguard: a second Under slot. Target grip: Balance +2 on a handgun. Pistol suppressor: a quiet handgun. Heat shield: Heat +2 on machine guns. Laser: hip fire −25%. Light-arms kit: a field repair. Pistol scope: 2x on a handgun. Crossbow release: a quieter, steadier crossbow. Skeleton stock: Weight +2. Tube dot: a dot on long guns and launchers. Ray-skin wrap: disarm −75%. Short barrel: Weight +1, −0.08 s. Spare cylinder: a 4 s cap-and-ball reload. Crossbow scope: 1.5-5x. Free-float handguard: range +5%, Balance +1. Heavy prod: crossbow range +15%. Match trigger: first shot −0.05 s. Long barrel: range +15%. Recoil-pad stock: Balance +2 on long guns |
| P3 ($2,000 to $7,999) | HGD.0304 $2,040; STK.0606 $2,090; LGT.0503 $2,180; OPT.0031 $2,270; MUZ.0102 $2,330; FLD.1402 $2,360; BRL.0221 $2,520; TRG.0803 $2,560; UBR.0404 $2,710; BRL.0251 $2,860; OPT.0023 $2,960; MAG.0902 $3,060; OPT.0052 $3,180; MUZ.0103 $3,560; MUZ.0112 $3,770; STK.0607 $3,830; OPT.0024 $4,420; MUZ.0104 $4,880; OPT.0032 $5,580; BRL.0241 $6,320; OPT.0051 $7,350 | Launcher shroud: launcher reload −0.5 s. Pistol stock: a holster gun that reaches +15%. Light and laser: both in one slot. 4x scope: the cheapest 4x. Rifle suppressor: a quiet rifle. Long-arms kit: a field repair. Heavy barrel: Heat +2 on machine guns. Double-set trigger: Balance +2 on period arms. Tripod: range +10% on a set gun. Period barrel: +20% range on black powder. Window sight: the fastest optic (−0.12 s). Drum: twice the rounds. Brass scope: 3x on period arms. Compact suppressor: quiet with less Weight than the rifle suppressor. Heavy brake: Balance +3. Carved stock: the most durable stock (mlpr 2). Prism: 3x with a faster ready than irons (−0.04 s), the only magnified optic that is. Shotgun suppressor: a quiet shotgun. 3-9x scope: variable zoom. Sealed kit: Reliability +2, harsh places sealed out. Spotter's scope: a holdover ladder matched to one gun, 6x |
| P4 ($8,000 to $18,749) | BRL.0231 $11,700; OPT.0033 $13,650; OPT.0034 $16,850; OPT.0035 $17,950 | Match barrel: group −20%. Long-range scope: 5-25x with holdover. Low-light scope: 4x at night. Heat-sight: shows heat to 150 m |
| P5 ($25,001 to $74,999) | PRX.1323 $27,350; PRX.1313 $31,850; PRX.1301 $38,600; PRX.1324 $44,750; PRX.1302 $46,200; PRX.1325 $52,450; PRX.1311 $57,700 | Fault-clearing firmware: a failure cleared 0.5 s sooner, on all ten lines. Chamber jacket: the caseless carbine's cook-off 20% later. Long housing: +50% shots per cell. Aim-settling firmware: Balance +2 on any line. Quick-swap housing: swap −40%. Fast-cycle firmware: reload −20% on the round- and block-fed lines. Cooling jacket: Heat +2, cool-down −30% |
| P6 ($100,001 to $250,000) | PRX.1312 $112,400; PRX.1321 $134,500; PRX.1322 $168,900; BRL.0232 $250,000 | Liquid jacket: Heat +3, cool-down −50%. Painting firmware: target painting −25%. Fast-charge firmware: charge −20% on the coil and the rail. Hand-lapped match barrel: group −35%, range +20%, the most durable barrel (mlpr 1), provenance |

**Claims checked by the numbers.** "Cheapest part": STK.0601 at $200 is the lowest price in E. "Cheapest quiet part": MUZ.0105 at $435 is the lowest of the five suppressors. "Fastest optic": OPT.0023's −0.12 s is the lowest `ready_d` of any OPT row. "The only magnified optic faster than irons": OPT.0024 is the only row with zoom above 1x and a negative `ready_d`. "Cheapest 4x": OPT.0031 at $2,270 is below OPT.0034 and the graded 4x rows. "Most durable stock" and "most durable barrel": the lowest mlpr in STK (0607, 2) and BRL (0232, 1). "Slowest to ready of the head parts": BAL.1202's −2 Weight against −1 and 0.

**No price shared** with any priced row of Gates 13 to 22 (a script read 463 row prices across WPN, HNT, AMO and ATT rows in those gates: 393 distinct values, none in E), and no two parts share a price. Version 2 rerun: 598 priced rows of Gates 13 to 23 and 26 at the time of the run (525 distinct values; Gate 26 is in revision), none in E, and E's 103 prices all distinct. The Gate 10 D sample's $1.2k collided with WPN.HGN.0006's price, so the sample is re-priced at $1,230 (ED-457).

**Wear inside Gate 6 G.** Street parts 1% per fight, suppressors 1.5% (inside 1% ±50%); graded scopes 0.5% per hunt (D.7's figure); wraps and the honed edge add 0.25% to their weapon's wear, still inside ±50% for every melee family (ED-299). Inside every street sub-family a dearer part never loses more maximum condition per repair (ED-369, ED-376).

---

## G. The Gate 2 template (S1)

**1. Name and ID.** The Bench (SB-003), Gate 24; spec ID SPC.024.0001 (Gate 10 E4). All new names (the smiths, Old Man Kessock, the Iron Cradle lockup) are working, to Gate 3's screen.

**2. One line.** You know what would be cool if building a gun felt like a racing garage, part by part, with a range you can shoot to prove it?

**3. Sources.** H carries each: XG-097 (carried), XG-137 (carried, field 25), GP-11 (carried, A9), SB-003 (carried, changed: H), SB-074 (carried as a working split, XC-17), MI-132 and MI-133 (carried), and the declined ideas considered.

**4. Era.** Era 1: nothing (XG-097: "Era 1 Nothing"; the story's guns are as the story has them). Era 2: D1, the parts on sale at the counters at each row's T5 door, and the test lanes and smiths open with them (Gate 8 B3, XG-097: "D1 at the stores"). The graded scopes open D1 at the Poacher's (XG-042). No GDD item here has a DOC-04 19.4 row of its own (I).

**5. Feel reference.** Rachel's "racing garage" (SB-003's pitch and all three critics). Echoed: part-by-part builds, arrows that show the direction at once, "??" until the build is proved on a range, a printed sheet. Not echoed: any real game's menus, names or part brands.

**6. The core verb and controls.** Verb: **fit, test, save.** At a bench: look at a slot and hold Use 2 s to fit the part in hand (A4); hold Use 2 s on a fitted part to remove it. On a lane: fire as normal; the card prints after one magazine or 10 shots. At any bench: hold Use 2 s on the weapon to save its build sheet. Timings (placeholders): fit or remove hold 2,000 ms; field kit input 6,000 ms (light arms) or 8,000 ms (long arms), a hold with two release beats 400 ms wide, a missed beat restarting the last 2,000 ms.

**7. Rules.** A1 to A13 are the rules: slots (A3), fitting and cost (A4), legality (A5), the range (A6), sheets (A7), smiths and jobs (A8), wear and repair (A9), builds (A10), prototypes (A11), houses (A12), competitions (A13). There is no win or lose: the Bench is a system, not a contest.

**8. Minute one (C1).** The player walks up to any arms counter at Stranger. *Seen:* the parts wall behind the clerk, boxed, with prices on tags; the lane through the side door, its steel plates ringing as a customer shoots. *Heard:* the plates' ring and the printer's chatter. *A line:* the clerk, "Sling's two hundred. Want it on?" The player buys the $200 sling, the clerk fits it (a 2 s hold), and an up-arrow shows on Ready. The lane is the obvious next door. Ten shots, and the "??" fills in.

**9. Hour ten.** At Known with one or two counters (Gate 5 G: about 10 hours), the player has a carbine with a tube dot, a brake and a fore-grip. They have learned that the brake costs Noise (heard farther), the dot is faster than irons, and a drum makes the reload slow. They have one saved sheet and are chasing Regular for the 3-9x scope and the free-float handguard.

**10. Hour fifty (C2).** **Outcome measure: seconds per plate run** (four plates at 10, 25 and 50 m and one at 100 m, two hits each, from carry; working figure 12.0 s for a bare carbine at a skilled average). Mastery skills, each edge in seconds:
- *Transitions* (snapping between plates without over-swing): 1.4 s.
- *Recoil timing* (firing the second shot as the sights settle, not after): 1.2 s.
- *Reload placement* (reloading while moving between plates, never at a plate): 0.9 s.
- *Holdover* (holding over at 100 m instead of re-sighting): 0.5 s.
Summed skill edge: **4.0 s.** The best players also choose the build for the job: a sewer gun, a quiet pistol, a cold-weather rifle.

**11. Progression.** The ladders are Gate 5's T5 counter ranks: Stranger, Known, Regular, Friend of the House, Family. A part's door (`era_2`) sets when it can be bought. Gate 5 G: Known at about 10 hours; Family at one counter at about 35 hours, the same hours of play for every style. Real weeks to Known: casual (about 5 hours a week) 2 weeks, steady (10) 1 week, grinder (20) half a week. To Family at one counter: 7 weeks, 3.5 weeks and under 2 weeks. No per-day limit applies; a smith's 1 or 2 day job and the queue are in-game days.

**12. Customization.** Every part changes play, on the card, inside Gate 6's ranges (A1's clamp of ±3 steps; graded points within Gate 6 G). Status is shown by the parts seen on the weapon, the printed sheet's name (the player names their build) and provenance on BRL.0232. Finishes and engraving are Gate 25's (SB-004).

**13. Stakes and failure.** Below 30% condition a part's steps halve and the weapon's failure chance rises (Gate 6 E; GP-11). An illegal build at a frisk is confiscated with its parts, and fined 10%, or 20% for a web part (A5). Each repair costs maximum condition for good (A9). Recovering: buy back from the property room (Gate 23 D5) or replace the part.

**14. Money.** Start: $200 (a sling) to $1,000 for a first useful build. To keep up: repairs at 15%, 30% or 45% scaled, and fitting at 15% away from a base. The big purchases are Edmund Sallow's $250,000 hand-lapped match barrel and a G5 safari scope ($3.82M or $4.37M), shown off at the Poacher's and on the safari. Resale: any arms counter buys a loose part at 40% of its price, in its colour (Gate 4 I1, I8); a fence pays the pawnshop's 30% or 40% elsewhere (Gate 23 D6's shares, capped at I1's 40% for parts, ED-461). Discounts cap at 25% (I6), T5's at 15%.

**15. Gear (C.8; C2.3).** The kit is E's rows (K1 to K4 in the Record). C.8 sets no bracket for builds outside the safari, so the bracket is one band of this gate's own ladder, **P2** (each part at most $1,999). The best P2 build on a carbine against the bare carbine: the tube dot (0022) saves 0.25 s of sight acquisition on each of four plates and 0.10 s of ready = 1.10 s; the brake (0111, Balance +2, recoil −16%) saves 0.55 s of second-shot settle; the adjustable stock (0603) adds the third Balance step allowed by the clamp (−8%), 0.25 s; the coupler (0904, P1) saves 0.25 s of the run's one reload. Gains 2.15 s, less 0.12 s of ready for the build's three Weight steps (dot, stock, coupler). Whole in-bracket kit gap: **2.03 s**, under 2.15 s even before the Weight cost. That is below the skills' **4.0 s**, so the C2.3 test passes: skill decides once the gear is comparable. Graded scopes: Gate 6 D.7 and E's check (F3).

**16. Anti-farming.** Parts are bought, not farmed: no part drops from a repeatable lane or job. Lanes pay nothing. Dropped parts come only with a rival's weapon (Gate 23 D3's drop rules), never from the same body twice. Sheets sold to players are Gate 9 trades, not new money. A part bought at the best discount, 25% off (T5's rank discount with Gate 5 T7's store rep, capped by Gate 4 I6), and sold back at 40% loses 35% of its list price every lap (45% at T5's 15% alone): always a loss.

**17. People.** Each smith has a personality, a back story and a voice sample of three lines (D-70, D-71: dry, specific, never a catchphrase).
- **Edmund Sallow** (Tallis & Bramwell): sixty, ex-competition shooter who lost his eye for it and kept his hands; measures everything twice and charges for both. *"You don't want it lighter. You want it to come back to the same place." / "Two days. The barrel decides, not me." / "If you're going to miss with it, miss somewhere else."*
- **Rosario Quintal** (Calavera Armas): forties, came to the counter as her uncle's bookkeeper, learned the bench from him and runs it now; fast, funny, unsentimental about guns. *"Small gun, big hands. Let's fix the grip first." / "Everyone wants it quiet. Nobody wants it legal." / "Back Wednesday. Bring cash, not stories."*
- **Kenji Moribe** (Tsurugi Kōsaku): quiet, thirties, a blade polisher's apprentice who moved to carbines because the money was better, and still treats an edge as the real work. *"The wrap is for your hand. The edge is for the other man." / "Heavier is not stronger." / "Come back when it has been used."*
- **Dale Pardee** (Liberty Hollow): fifties, runs the range day; a talker who calls every gun "she". *"She shoots left because you pull left." / "Choke's a choice, not a fix." / "Ten plates. Clock's running."*
- **Old Man Kessock** (the Iron Cradle lockup): seventies, ex-foundry machinist, asks no questions and answers none. *"Two days." / "Cash." / "I never saw it, and you never brought it."*

**18. Places (requests to the map program, R-2, Gate 93).** (1) A test lane beside or behind each of the nine arms counters and the Poacher's Butcher Shop: an indoor or yard lane of at least 100 m (25 m where the site has no room, with the 50 and 100 m plates shown as reduced targets), Era 2. (2) One lockup for Old Man Kessock behind Copperbend's machine shop in the Iron Cradle: a small machine room with a back door, Era 2 (XQ-101). (3) The six coast batteries' plotting rooms with their painted range tables (MI-133, already placed by the map program; XQ-102). No placement is made here.

**19. Found, not marked (P7).** The counters' lanes are seen from the counter. The four counter smiths are met at their counters at Known. Old Man Kessock is found by a rumour (Gate 11): Copperbend's clerk mentions him once the player is Regular there, or a Docks fence does after the player sells an unpapered weapon; no marker. Famous sheets are found as loot: the Eclipse sicario's sheet on that crew's people, and SB-003's three hour-fifty sheets (the Docks cold-weather rifle, the sewer gun, the quiet Alibi pistol) on rivals who carry those builds. The batteries' tables are found by MI-133's own paths.

**20. Broadcast moments.** None: the Bench is not a competition (C0 j).

**21. Multiplayer (Gate 9).** Solo or co-op. Crewmates share sheets in the crew Locker; a sheet can be sold to another player under Gate 9's trade rules; a guest at your base may use your bench and lane. Not competitive or invadable: invaders take what Gate 9 says they take, and a weapon taken keeps its parts.

**22. Links.**

| System | This side | Other side |
| --- | --- | --- |
| Weapons (Gates 13 to 22) | Parts fit rows by `applies_to` and A3's slots; no fixed fact moves | Each gate's rows and fixed facts |
| Houses, counters, frisks, fences (Gate 23) | Makers, counters for fitting, Legality for frisks, the lockup | Gate 23 D7, D6, D10; XQ-101 |
| Finishes, engraving, Patina (Gate 25) | No finish here | Gate 25; XQ-102 |
| Ammunition and cells (Gate 26) | The ammo slot and prototype cells are AMO | Gate 26 |
| Combat model (Gate 27) | The six steps and A2's keys are working keys | Gate 27 retunes |
| Balance sheet (Gate 28) | Underbarrel shotgun and MI-132's four kinds named for Gate 28 | Gate 28 |
| Alert and heat (Gate 45; C.13) | Noise radius per step | Gate 45 |
| Safari (Gates 47 to 52) | Graded scopes in the scope slot | Gate 6 D.7; Gates 47 to 49 |
| Citizen Strike (Gate 71) | No parts | Gate 71 |
| Base bay (Gate 5; Gate 4 E1, F043) | Free fitting and 15% repairs at a Medium or Large base | Gate 5 |
| Trades (Gate 9) | Sheets sold between players | Gate 9 |
| Web store (Gate 89; Gate 92) | CX and PX rows web-only; markups PENDING:G92 | Gates 89, 92 |

**23. Era 1.** Nothing of the Bench stands in Era 1 (XG-097). Nothing above the 19.1 line is shown.

**24. Limits (R-8).** Minors: no minor is shown, harmed or employed in any rule, row or line here. Stein Island: not touched. Troop 66: no row is a Troop 66 arm, and no part is offered for one (XQ-11 working assumption held). Real-person parodies: none (Bates Defense is Gate 23's, unchanged). Nothing science-fictional in Era 1 (PRX rows are Era 2, web, Gate 20's prototypes only). Equal-opportunity satire: none added. Adult floor: met. No real-world construction, modification or acquisition detail: every part is a stat card; every job is a price, a time and a card change.

**25. No chores (C0 l; XG-137).** No cleaning, oiling or upkeep loop: wear is paid at a repair visit or with a field kit (Gate 6 E). Fitting is a 2 s hold, not a menu session; a saved sheet fits a whole build's Hand and Bench parts in one go (Smith-level parts go to a smith). The range is earned by its payoff (it turns "??" into numbers the player uses to choose). Smith waits are in-game days the player spends doing other things.

**26. Telemetry hooks.** (1) Step values (Weight 0.04 s, Balance 8%, Heat 10%, Noise 15%): share of builds hitting the ±3 clamp; aim under 20%. (2) Fitting labour 15%: share of fits done at a base; aim about 50% by hour 20. (3) Parts per weapon at hour 10 and 50: aim 2 and 5. (4) Suppressor share of builds: aim under 30%, so Noise matters. (5) Frisk confiscations per hour with an illegal build: aim one per 3 to 5 hours carried. (6) Field kit use per run: aim under one. (7) Smith repair share against store and bay: aim 10% to 20%. (8) Sheets copied or sold per crew per week: tune share of famous sheets.

**27. Open questions.** XQ-100 to XQ-102 (K).

**28. A new player's first fifteen minutes.**
1. (0:00) Era 2 open; the player passes Liberty Hollow beside the Trailer Park and hears steel plates ringing.
2. (0:30) Inside: the parts wall. Dale Pardee: "Ten plates. Clock's running." The lane is through the yard door.
3. (1:00) The player shoots their own revolver on the lane: ten shots, the printer chatters, a card prints. Their gun's numbers are now known.
4. (3:00) Back at the counter: the $355 speed loader and $240 fibre sights. Pardee fits the sights (15% labour, $36); arrows show Ready faster. The loader goes in a pocket (Gate 7 D1).
5. (5:00) The lane again: the card shows ready −0.05 s and a reload 40% faster. The player saves the sheet.
6. (8:00) The player asks for a suppressor; Pardee: "Not at a counter. Not legal on that gun, either." Decision: the player learns there is a web route, and a cost at a frisk (A5).
7. (12:00) Out on the street, a fight: the faster reload wins it.
8. (15:00) A rival drops a carbine with a dot sight on it (Gate 23 D3); the part shows "??" (its hidden condition). The player now has a reason to come back to the lane.

**29. An expert's session.**
1. Friend of the House at Tallis & Bramwell. Edmund Sallow fits the $250,000 hand-lapped match barrel (two in-game days: BRL.0232 is A8's one exception). Customization choice (field 12): for the handguard the player takes the free-float handguard (range +5%, Balance +1) over the rail handguard's second Under slot, giving up a light for steadiness.
2. The lane: the card prints a 100 m group a third smaller. Mastery skill, **holdover** (field 10): the player holds over at 100 m on the long-range scope's ladder instead of re-sighting, and cuts 0.5 s off the plate run.
3. A job in the sewers. The day before, Dale Pardee fitted the sealed kit (BRL.0241, Smith level) to a second rifle (1 day, 15% labour, $948); now the player loads the rest of the sealed-kit sheet (Reliability +2, harsh places sealed out) with one 2 s hold per Hand or Bench part.
4. Mid-job, recoil timing (field 10) wins the exchange at the junction; the rifle drops to 25% condition and a FLD.1402 kit gets it to 30% in an 8 s input, at 1 maximum condition.
5. Back at the base bench, a 15% bay repair and the sheet re-saved. Before a frisk-heavy run through New Downtown, the illegal quiet pistol stays in the base locker.

---

## H. Sources carried

| Source | What it asks of Gate 24 | Here | How |
| --- | --- | --- | --- |
| SB-003 The Bench (adopted; Appendix D; critics A, B, C all Yes, no Fix lines) | Up to ten slots; six stats where every gain costs; a range where builds read "??" until shot; NPC smiths with a specialty and a queue; build sheets to save, share, sell and find; physical parts; $200 sling to $250k match barrel; base install saves labour; Noise feeds C.13 | Carried, changed | A1 to A8, E. Changes: "Kestrel & Bramwell" is Tallis & Bramwell (Gate 3 XO-12); "Old Man Pryce" renamed Old Man Kessock (Gate 3 A5: an old-man gym leader of a real game series); the Eclipse's "Novia" product name dropped (Gate 23 F: SB-002's product names are not used); "every SB-002 showroom" read as Gate 23's nine counters (SB-002 declined); Weight's sprint effect not used (carry place is a fixed fact, ED-316); "re-barrels to exotic calibres" kept inside the weapon's own Gate 26 round family (ED-460); "Kit Rating for Citizen Strike and contract tiers draws on your build" not carried, because passed Gate 6 D.9 rates Citizen Strike from the host and operator rig slots only and C.8 gives builds no other KR slot (A13). Version 2: Heat acts only on rows that heat (Gate 17's machine guns and rows with `heat_s`), where SB-003 gave every gun heat with accuracy loss and cook-off on sustained fire, so no part carries a Heat step for a row that cannot heat (ED-495); a rail handguard's second Under takes a long gun to ten bench slots plus ammo, one over SB-003's "up to ten" (ED-495) |
| SB-074 Last Thirty (split, to Rachel, XQ-65) | Tells before failure; three repair routes; smith's dearer, gentler repair. All three critics' Fix: a Field Kit costs at least 1 maximum condition | Carried as a working assumption | A9 (FLD rows, the Smith route, a tell per part). The Fix is applied: a kit costs 1. Skill-cleared jams are Gate 27's combat model. Pending Rachel: if declined, FLD.1401, FLD.1402 and the Smith route are removed and nothing else changes (XC-17). SB-074's smith repair of "1 to 2 maximum lost" became mlpr − 1, at least 1, to stay inside Gate 6 E's per-row figure |
| SB-066 critic B's Fix: "say whether SB-003's test range reveals a Mk 0's ?? card" | The range and the Trial Card | Carried (already answered) | Gate 20 ED-395: the range reveals and ticks nothing; A6 repeats it |
| SB-068 critic B's Fix: "frisks also read SB-003's Legality, so papers cannot clear an illegal build" | Legality at frisks | Carried | A5 and Gate 23 D7 |
| SB-006 Prototype Row (adopted) | Prototype slots | Linked | A11, PRX rows on ED-395's Mk. slots, line by line (ED-494) |
| SB-007 The Reloading Room (adopted) | The ammo slot | Linked | A3: ammo is Gate 26's |
| SB-004 Patina (adopted; critic C's Fix routes engraving through MI-075's engravers) | Finishes | Linked | Gate 25. MI-075's Little Italy gunsmith is an engraver and is not reused as a smith here |
| SB-002 The Eight Houses (declined; Gate 23 ED-455 carried its adapter here) | A cross-house parts adapter; house traits | Considered, not adopted | No part is house-bound, so no adapter (A12, ED-466). Traits stay declined (ED-455) |
| SB-063 The Street Card (declined) | A five-key open-world card | Considered, not adopted | The bench card is six steps on the weapon's own card (A1), working keys for Gate 27, not the Street Card; its critics' Fixes (no accuracy key; durability only by price) are honoured: no part has an accuracy key, and dearer parts are never less durable |
| SB-064 Band Edges (declined) | Unpriced Edges | Considered, not adopted | No part is an Edge: every part's gain is priced in E and paid in another stat (F4) |
| MI-132 The Model Room (adopted; critics A to C Yes; Fix: keep the flooded sub-basement clear of FG-51's old line and FG-116, a map matter) | Patent schematics built at SB-003's Bench for money | Carried | A10 (ED-467), with Gate 20 ED-398. The Fix is the map program's; nothing here places anything |
| MI-133 The Disappearing Guns (adopted; critics A to C Yes, no Fix touching Gate 24) | "Range tables, which make a spotter's scope finish" | Carried | OPT.0051 and A10 (ED-467); the reading of "finish" is XQ-102 |
| XG-097 Weapon add-ons and skins (Gates 24, 25) | Era 1 Nothing; Era 2 D1 at the stores | Carried | Every row; Gate 12 C: Gate 24's part done here (to mark at review) |
| XG-137 No domestic chores | C0 l | Carried | Field 25 |
| GP-11 Wear that matters | Jams and failures below 30%, the bench's repairs | Carried | A9; Gate 6 E |
| XG-042 The monster safari | The scope slot | Carried | SF rows' `use_door` |
| XG-093 Experimental weapons | Prototype parts | Carried | PRX rows |
| Gates 13 to 20 (what they sent here) | Gate 13: grips, edges, weights (reach, parry, tempo fixed, ED-292), MEL.0001 to 0003 crafted at any bench; Gate 14: black-powder parts, sights and strings, spare cylinders; Gate 15: sights, lights, grips, stocks, spare cylinders, magazines; Gate 16: optics, muzzle parts, magazines, stocks, RFL.0001's 20-round box with a 2.5 s reload, RFL.0006 takes no muzzle part; Gate 17: chokes, rails, bipods, tripods, optics, suppressors, HVY.0105 takes no muzzle part; Gate 18: sights, the EXP.0012 clamp, shrouds for ST, KY and VW rows, MI-133's tables; Gate 20: cells, cooling jackets, firmware | Carried | B lists each with its rows. Gate 20's "power cells" are cell housings here, since cells are AMO.PRO (ED-401), and fit only the lines whose load is a cell or power pack (EM, DE, SN, AD); RB, CL, FL, SR, GD and EX fill their Mk. slots with jackets and firmware (A11, ED-494, XC-24). Gate 18's "ST, KY and VW rows" are its row classes (street, key, vehicle weapon): the heat shroud HGD.0304 fits its RL, RC, HG and VW rows, key-class rows included; launchers take dot sights; a part never changes a key's finishing hit; FL and NC rows are launchers here; mortars take none (ED-497, XC-23). Gate 17's "every row" holds: its EL key rows take long-gun parts |
| Map ideas through Gate 1 E | MI ideas landing in Gate 24 | Carried | MI-132 and MI-133 (their own "Where it lands" names "Sandbox Gate 24"); no other MI idea names this gate |

## I. GDD lines that touch this gate, and how each is read

| GDD line | Reading |
| --- | --- |
| C.6: weapon mods are priced by tier | The graded scopes use F001 to F005 (C.6's tiers, Gate 6 G). Street parts sit at tier 0 to 2 by price on F084's ladder (F1) |
| C.8: the safari kit lists "scopes" | Gate 6 D.7's scope slot; SF rows |
| C.9: install where you like; a store or a base bay saves or costs labour | A4: free at an own Medium or Large base bench, 15% at a counter (F043) |
| C.9: stolen and junkyard parts have a hidden condition roll | A4: stolen and dropped parts roll 30% to 100% until tested. Gate 23 D3 has the junkyard yield tool rows only, so no gun part comes from a junkyard |
| C.9: builds are saved and travel with a pink slip | A7 |
| C.14: kit "won from smaller hunts" | Signs, leads or cash, never keys (ED-370). No part is a C.14 key, and no part is won from a hunt; boss keys stay per boss kind, sold only against that kind's Sign (ED-367, ED-374) |
| GDD p22: vomiting on scopes (Citizen Strike colour) | Flavour only; no row, no rule |
| DOC-04 19.4 row 100 (the monster safari, Era 2, parked D-67) | The SF rows sit beside it; none *is* that item, so `doc04_row` is NONE on every row (Gate 19 a1's lesson) |
| DOC-04 19.4 row 123 (Citizen Strike's $600k operator rigs) | Gate 71's KIT.CSK; no part here |

No GDD line names an attachment by name, so no row carries a `doc04_row`.

---

## J. Decisions

| ID | Decision | Reason | Revisit |
| --- | --- | --- | --- |
| ED-457 | **Families, serials and the sample.** ATT serial blocks by family (OPT 0001 to 0099, MUZ 0101 to 0199, BRL 0201, HGD 0301, UBR 0401, LGT 0501, STK 0601, GRP 0701, TRG 0801, MAG 0901, BWS 1001, EDG 1101, BAL 1201, PRX 1301, FLD 1401). Seven families added under Gate 10 A2's "Gate 24 may add": HGD, TRG, BWS, EDG, BAL, PRX, FLD (codes free in the repo). One ext key added: `part_class` (the sub-family). The Gate 10 D sample ATT.OPT.0001 is kept and re-priced from $1.2k to $1,230, since $1,200 is WPN.HGN.0006's price | Gate 10 A1, A2, C; the no-shared-price rule | Gate 28; Gate 10's codes sheet |
| ED-458 | **The bench card and keys.** SB-003's six stats are signed steps on the weapon's card (`wgt`, `bal`, `heat`, `nse`, `rel`, `legal`), each clamped at ±3 per build, with A1's step values; A2's function keys are working keys | SB-003; Gate 6 B's cap and G's ranges; Gate 27 owns the combat model | Gate 27 |
| ED-459 | **The parts ladder.** P1 $200 to $499; P2 $500 to $1,999; P3 $2,000 to $7,999; P4 $8,000 to $18,749; P5 $25,001 to $74,999; P6 $100,001 to $250,000, under F084. Graded scopes on Gate 6 G's safari ladder (F001 to F005), above F084's top (XC-15) | ED-212 (a catalogue gate states its ladder); ED-360 and ED-372 (no floor equals a ceiling); Gate 6 D.7 | Gate 92 |
| ED-460 | **Fixed facts.** A part moves numbers inside a weapon's classes and never changes a fixed fact of ED-316, ED-336 or ED-368's lists. Noise class, range class and hit class stay on the row; `noise_step` and `range_pct` act inside them; a magazine part changes the load carried on the player's copy only; the calibre job stays inside one Gate 26 round family. Shared slots get F2's win and give-up table. The suppressors, the 20-round box, the drum and the smiths' fire-mode job are logged as the nearest cases (XC-16) | Gate 13 a1 and a2 R-1; ED-316, ED-336, ED-368; Gate 18 a2 R-1's lesson | Gate 28 |
| ED-461 | **Fitting.** Slots per weapon group (A3); bench levels Hand, Bench, Smith; free at an own Medium or Large base bench, 15% labour at any counter (F043); a 2 s hold per part; arrows at once and "??" until tested. Loose parts resell at 40% at a counter (I1), 30% at the pawnshop, 40% at other fences | SB-003; C.9; Gate 4 F043, I1; Gate 23 D6 | Gate 92 |
| ED-462 | **Legality and contraband.** A build is legal when every part is `legal=Yes` and no Illegal smith job is on it; legality reads the build against the weapon's papers, so counter rows as built stay legal. Suppressors and the short barrel conversion are contraband: Web only, base delivery, never fitted at a counter | SB-003; SB-068 critic B; Gate 23 D7; Gate 10 E2 | XQ-100 |
| ED-463 | **The range and sheets.** Lanes at the nine counters, the Poacher's and own Medium or Large bases; numbers after one magazine or 10 shots; a printed card; the range reveals nothing on a Trial Card. Sheets saved after a test, travel with the weapon and its pink slip, copy to the crew Locker, sell under Gate 9; four famous sheets as loot | SB-003; C.9; ED-395 | Gate 93 (sites) |
| ED-464 | **Smiths.** Edmund Sallow (TB), Rosario Quintal (CA), Kenji Moribe (TK), Dale Pardee (LH) at Gate 23's made-to-order counters; Old Man Kessock at the Iron Cradle lockup (a new place for Gate 23 D10), renaming SB-003's "Old Man Pryce". Jobs and prices in A8; one job at a time each | SB-003; Gate 3 A5; Gate 23 A and D10 | Gate 3 (names); Gate 23; XQ-101 |
| ED-465 | **Wear and repair of parts.** Wear 1% per fight (suppressors 1.5%; graded scopes 0.5% per hunt); steps follow Gate 6 E's curve; a part never rolls its own failure. Routes: bay 15%, store 30%, smith 45% at mlpr − 1 (at least 1), field kit to 30% for 1. "Smith" files as `Store`. SB-074's part pending Rachel (XC-17) | Gate 6 E, G; ED-299, ED-323; SB-074's Fix; GP-11 | Rachel (XQ-65) |
| ED-466 | **Houses and the adapter.** No part is house-bound, so no adapter is written; house traits stay declined; a fitted part never changes a weapon's frisk look. Each part has a Gate 23 house as maker, for Gate 23 to confirm | Gate 23 ED-455; ED-316 | Gate 23; Gate 27 |
| ED-467 | **MI-132, MI-133 and prototype parts.** Patent builds: 50% of the row's price at an own base bench (1 day) or 65% with Sallow (2 days); kinds with no row wait for Gate 28. MI-133: a photo of a battery's table plus any scope makes OPT.0051 (Limited 6). PRX rows fill ED-395's Mk. slots; cells stay AMO.PRO, so PRX.1301 and 1302 are housings. FAC and LEG rows take no part | MI-132, MI-133 and their critics; ED-398; ED-401; ED-407; ED-417 | Gates 26, 28; XQ-102 |
| ED-468 | **Competitions and the bayonet.** Only the graded scopes carry rating points (Gate 6 D.7's scope slot); every other part is G0. Citizen Strike takes no parts. The bayonet is ATT.UBR (used only when fitted; no row lets it be swung alone), with Gate 13's card G1, lean Even, reach Long | Gate 6 D.7, D.9; Gate 10 A2's order; Gate 13 A1, A3 | Gate 28; Gate 71 |
| ED-494 | **Prototype parts by line (amends ED-467; a1 R-1).** Gate 20's ten lines keep ED-395's Bench slots (Mk. I one, II two, III three); no line is narrowed. A slot holds one PRX part; a weapon takes at most one housing and one jacket, and never the same row twice. Housings PRX.1301 and 1302 fit only EM, DE, SN and AD, whose loads are cells or power packs (Gate 20 L216; AMO.PRO.0041 to 0071). Jackets fit only rows with `heat_s`: PRX.1311 and 1312 on AD, EX and the DE burning laser (0055 to 0058); new PRX.1313 chamber cooling jacket ($31,850) on CL. Firmware: PRX.1321 on the GD carbine rows only, its cost now reload +20%; PRX.1322 becomes fast-charge firmware on EM (charge −20%, cell −25%); new PRX.1323 fault-clearing ($27,350; all ten lines; `clear_s` −0.5 s, never below 0.5 s, at reload +10%), PRX.1324 aim-settling ($44,750; all ten; Balance +2 at first shot +0.05 s), PRX.1325 fast-cycle ($52,450; RB, FL, SR, GD; reload −20% at Reliability −1). Every Mk. I to III row can fill all its slots with different parts, and every cost and gain is a real stat on every line its `applies_to` names. New key `clear_d`. A part's `rel` scales only the wear failure below 30%, never a Mk. step's `fail_pct` | Gate 20 ED-395, L28, L109, L160, L216; Gate 26 AMO.PRO; ED-401; a1 R-1 | Gates 20, 26, 27; XC-24 |
| ED-495 | **SB-003's Heat and slot count, narrowed (a1 M-2, M-6).** Heat acts only on rows that heat: Gate 17's machine guns (LM, MM, HM; Gate 17 B and L68) and rows with `heat_s` (Gate 18's RW rows; Gate 20's CL, DE burning laser, AD and EX), where each + step lengthens `heat_s` 10%. SB-003 gave every gun heat with accuracy loss and cook-off on sustained fire; here no part carries a Heat step for a row that cannot heat, so MUZ.0102, MUZ.0103, BRL.0201, BRL.0241 and HGD.0304 lose their Heat steps, BRL.0221 narrows to HVY (LM, MM) and HGD.0303 drops EXP GL. A rail handguard's second Under takes a long gun to ten bench slots plus ammo, eleven, one over SB-003's "up to ten" | SB-003; Gates 17, 18 and 20 rows; a1 M-2, M-6 | Gate 27 |
| ED-496 | **The melee lean notch (a1 M-1).** One notch moves a quarter of one key's share between Power and Pace; the card's total is unchanged. A build's lean (the row's lean plus its parts' notches) is clamped at Gate 13 L23's half share either way: a notch toward a row already at the cap adds nothing, and an opposite notch moves it a quarter back toward Even. Reach class, parry window and tempo never move | Gate 13 L23 and A3; ED-292; A1's clamp | Gate 27 |
| ED-497 | **Slot groups against Gates 17, 18 and 19 (a1 M-3, M-4).** Gate 17's EL key rows take long-gun parts (Gate 17 L67: every row takes Bench parts). Gate 18's FL rows and the NC key join the launcher group (dot sights; the shroud), with Gate 18's other key-class rows (L196); a part never changes a key's finishing hit, kind or Sign. Gate 18's mortars (MO, WPN.EXP.0031 to 0033) take no Bench part: they fire indirectly from a bubble or range drum, so no sight or shroud reads a real stat (narrows L196 for MO only; XC-23). Less-lethal guns are LSL KI, NL, FG, IR 0023 and 0024, DG 0051 to 0053, and SG 0002 and 0003; the melee group takes LSL BT, TL and SG 0001 and 0005 | Gate 17 L67; Gate 18 L196, L220; Gate 19 A; a1 M-3, M-4 | Gate 18's owner; Gate 28; XC-23 |
| ED-498 | **Smith-level parts (a1 M-5, M-11, M-12).** A Smith-level part is fitted only by a smith whose list takes it, from a build sheet or not; a sheet fits its Hand and Bench parts with 2 s holds and sends the rest to a smith at A8's time and labour. BRL.0201 (contraband, Smith level) is fitted only by Old Man Kessock, the one smith who takes CX parts. BRL.0232 is A8's one exception to the one-day fit: two days, Sallow only | SB-003; A4; A8; a1 M-5, M-11, M-12 | — |
| ED-499 | **Gate 23 notes and the lockup (amends ED-464 and ED-466; a1 M-10).** Gate 23 has passed: the parts makers, the four counter smiths and the Iron Cradle lockup are this gate's own, sent to Gate 23's owner as notes in ED-222's pattern, never edits. The lockup is a separate room across the yard behind Copperbend's machine shop, not Gate 23 D10's calibration lab, which stands behind the same shop; the site question is added to XQ-101's text for the lead | ED-222; Gate 23 D10; ED-464; ED-466; a1 M-10 | Gate 23's owner; XQ-101 (map thread) |

## K. Questions

| ID | To | Question | Working assumption |
| --- | --- | --- | --- |
| XQ-100 | Rachel | Should suppressors and short barrel conversions be web-only contraband (illegal on any build, never sold at a counter), or sold at a counter's back room? | Web-only and illegal (ED-462); a weapon sold suppressed at a counter (RFL.0006) stays legal as papered |
| XQ-101 | Map thread | Where are Old Man Kessock's lockup (behind Copperbend's machine shop in the Iron Cradle) and the nine counters' test lanes, and how big can each lane be? Gate 23 D10 already puts the calibration lab behind the same machine shop: is the lockup a separate room? | Lockup: a separate small machine room across the yard from the calibration lab, with its own back door (ED-499); lanes 100 m, or 25 m with reduced plates. No row depends on the sites |
| XQ-102 | Map thread; Gate 25 | MI-133: do the painted range tables "make a spotter's scope finish" mean a working scope part (this gate's reading, OPT.0051) or a cosmetic finish (Gate 25)? | A working part, OPT.0051, made by Craft at any bench; six copies, one per battery |

## L. Conflicts and asks to other gates

**Conflict-register entries appended** (`working/conflict_register.md`): **XC-15** (F084's $250k top against Gate 6 G's scope ladder), **XC-16** (the fixed-fact lists against parts and jobs that come close to magazine, noise and `modes`), **XC-17** (SB-074's Smith and Field Kit routes against Gate 6 E's "the catalogue sets it"). No row of Gates 13 to 23 is changed. Version 2 appends **XC-23** (Gate 18 L196's Bench parts against this gate's mortars, which take none; ED-497) and **XC-24** (Gate 20 L28 and L160's "power cells, cooling jackets and firmware" read line by line: housings only where the load is a cell or power pack; ED-494).

**Asks** (for the lead author's logging step; none changes a passed gate's text):
- **Gate 10:** add HGD, TRG, BWS, EDG, BAL, PRX and FLD to A2's ATT codes and `part_class` to C's ATT ext keys; replace the D sample's $1.2k with $1,230 (ED-457).
- **Gate 23 (passed; notes for its owner in ED-222's pattern, not edits; ED-499):** this gate assigns Gate 23's houses as parts makers (E's `maker`), stands its four smiths at the made-to-order counters, and owns the Iron Cradle lockup, a room separate from D10's calibration lab behind the same machine shop. Gate 23's text is unchanged; its owner may add a D10 cross-reference at its next revision.
- **For the lead (XQ-101):** add to XQ-101's text in `CROSS_THREAD_QUESTIONS.md`: "Gate 23 D10 already puts the calibration lab behind Copperbend's Iron Cradle machine shop: is Kessock's lockup a separate room? Working assumption: yes, across the yard, with its own back door."
- **Gate 18 (passed; a note for its owner):** its mortars take no Bench part (ED-497, XC-23); its FL rows and the NC take the launcher group's dot sights and shroud. **Gate 17 (passed):** no change; its EL key rows take long-gun parts, as L67 says.
- **Gates 66 and 70:** whether fitted parts are allowed on Death Race rig weapons and in the duelling society is theirs to say (a1 O-4, left open).
- **Gate 3:** screen Edmund Sallow, Rosario Quintal, Kenji Moribe, Dale Pardee, Old Man (Abel) Kessock and "the Iron Cradle lockup"; record the Pryce rename; record the rename of ATT.BWS.1001 from "Fast-flight bowstring" (believed a trademark used as a common archery word, Gate 3 A2) to the generic **Low-stretch bowstring** (a1 R-2); screen the version 2 PRX names (chamber cooling jacket; fault-clearing, aim-settling, fast-cycle and fast-charge firmware).
- **Gate 28:** the underbarrel shotgun (a notable type no gate owns); MI-132's four unrowed kinds (ED-398).
- **Gate 26:** the ammo slot and calibre job read Gate 26's round families; the PRX housings take Gate 26's cells and power packs on the EM, DE, SN and AD lines only (AMO.PRO.0041, 0045, 0051, 0055, 0061, 0071). RB, CL, FL, SR, GD and EX load rounds, blocks, grenades or a belt (AMO.PRO.0001, 0011, 0021, 0031, 0081, 0085, 0091), and no PRX part holds them (ED-494).
- **Gate 45:** the working noise radii (A1).

## M. Links

Gates 3 (names), 4 (F043, F084, I1, I6, I8), 5 (T5, bases), 6 (B, D.7, D.9, E, G), 7 (D1), 8 (XG-097), 9 (trades), 10 (schema), 11 (rumours), 12 (C, G), 13 to 22 (the weapons), 23 (houses, counters, frisks), 25 (finishes), 26 (ammunition, cells), 27 (combat model), 28 (balance sheet), 45 (alert), 47 to 52 (safari), 71 (Citizen Strike), 89 and 92 (web store, markups), 93 (map requests).

---

## Version 2 changes

Version 1 is archived at `working/gate-24_gunsmithing_attachments_v1_archive.md`. Each finding of `reviews/gate-24/findings_a1.md` and its fix:

| Finding | Fix | Where |
| --- | --- | --- |
| R-1 (a) | Every Gate 20 line's Mk. I to III slots are served: A11's table names the parts per line, and every one of the 39 Mk. I to III rows can fill all its slots with different parts. Four PRX rows added: PRX.1313 chamber cooling jacket (CL's `heat_s` 6 cook-off), PRX.1323 fault-clearing firmware (all ten lines), PRX.1324 aim-settling firmware (all ten), PRX.1325 fast-cycle firmware (RB, FL, SR, GD). ED-395 is not narrowed for any line | A11; E; F1, F4; ED-494; XC-24 |
| R-1 (b) | Cell housings PRX.1301 and 1302 fit only EM, DE, SN and AD, whose loads are cells or power packs (Gate 20 L216; Gate 26 AMO.PRO.0041 to 0071); GD and EX removed | E; A11 |
| R-1 (c) | Every PRX cost and gain is real on every line its `applies_to` names: jackets 1311 and 1312 only on AD, EX and the DE burning laser (`heat_s` and `cool_s`); 1321 only on the GD carbine rows, its cell cost replaced by reload +20%; 1322 rebuilt as fast-charge firmware on EM (charge −20%, cell −25%). Checked by script against Gate 20's rows: 0 void keys | E; A11; Record |
| R-1 (d) | L's Gate 26 ask now names the cell and pack loads of EM, DE, SN and AD only, and says no PRX part holds the other lines' loads | L |
| R-2 | ATT.BWS.1001 renamed **Low-stretch bowstring** (generic); B, C, D, F4's P1 line and L's Gate 3 list follow | E; B; C; D; F4; L |
| M-1 | The lean notch defined (a quarter of one key's share), clamped at Gate 13 L23's half share, with the same-way and opposite-way cases | A1; A2; ED-496 |
| M-2 | Heat acts only on rows that heat; Heat steps removed from MUZ.0102, 0103, BRL.0201, 0241 and HGD.0304; BRL.0221 narrowed to HVY (LM, MM); HGD.0303 drops EXP GL; trade-off texts trimmed; recorded in H's SB-003 row | A1; E; C; F4; H; ED-495 |
| M-3 | Gate 17's EL key rows take long-gun parts (L67 holds); Gate 18's FL and NC rows join the launcher group (L196 holds); only Gate 18's mortars take none, logged | A3; H; L; ED-497; XC-23 |
| M-4 | A3 lists the less-lethal gun codes and rows, and the melee group's LSL rows | A3; ED-497 |
| M-5 | A5: the player fits the suppressors; BRL.0201 is Smith level, so only Kessock fits it | A5; ED-498 |
| M-6 | A3's count corrected to ten bench slots plus ammo; the second Under recorded as a change to SB-003 | A3; H; ED-495 |
| M-7 | `applies_to` narrowed: OPT.0041 to WPN.BOW (BW); OPT.0042 to WPN.BOW (XB); OPT.0052 to WPN.BOW (ML, FL, CB, PN) and WPN.RFL (LV, BL); GRP.0712 to WPN.MEL (cut, thrust, hack actions) | E |
| M-8 | Field 16: the worst lap at I6's 25% cap loses 35% (45% at T5's 15%) | G field 16 |
| M-9 | VR G5 (OPT.0075) drops its lean: 50 / 100, as FX G5, so it buys zoom and durability, never points; FX G5's text no longer claims a lean | E; F3 |
| M-10 | Gate 23 asks rewritten as notes for its owner (ED-222's pattern), with the makers, smiths and lockup owned here; the lockup is a separate room from D10's calibration lab; the question added to XQ-101 in K and, for the lead, in L | A8; A12; K; L; ED-499 |
| M-11 | BRL.0232 is A8's one exception: a two-day fit, Sallow only; field 29 says two days | A8; G field 29; ED-498 |
| M-12 | A7 and A4: a sheet's Smith-level parts go to a smith; field 29 step 3 has Dale Pardee fit the sealed kit the day before | A4; A7; G fields 25, 29; ED-498 |
| O-1 | MUZ.0104's art brief given a look of its own | E; D |
| O-2 | OPT.0051 resells Never sold | E |
| O-3 | H's SB-074 row records the smith repair's change to mlpr − 1, at least 1 | H |
| O-4 | Not taken: left to Gates 66 and 70 | L |

**Scripts rerun for version 2** (in `/tmp`, run with `python3 -I`, read-only on the repo):
- **Rows:** 103 rows, 19 cells each; 15 families (OPT 28, MUZ 11, PRX 10, STK 8, BRL 7, MAG 7, UBR 6, GRP 6, HGD 4, TRG 4, LGT 3, BWS 3, EDG 2, BAL 2, FLD 2); classes ST 74, SF 10, PX 10, CX 6, FK 2, FD 1.
- **Prices:** every row inside its band, with tier by price (P1 25, P2 32, P3 21, P4 4, P5 7, P6 4, G1 to G5 2 each); 103 distinct prices; none shared with the 598 priced rows of Gates 13 to 23 and 26 at the time of the run (525 distinct values; Gate 26 is in revision). Inside each sub-family a dearer row never has a higher mlpr; wear only 1%, 1.5% or 0.5% per hunt, or NONE on the kits.
- **Choice:** no part is equal or better on every key at the same or a lower price, within a family or across a shared slot, ignoring `applies_to`, except the two field kits, which fit disjoint weapons (light arms, long arms) and never meet in a slot.
- **applies_to:** every family, sub-family, action and row code resolves against Gates 13 to 22. For the PRX rows, every cost and gain checked against every Mk. I to III row of Gate 20 its `applies_to` names: 0 void keys; all 39 Mk. I to III rows can fill their slots with different parts under A11's one-housing, one-jacket rule. No non-PRX part carries a Heat step on a row that cannot heat.

## Record (author's self-check)

### Criterion (1): K1, every row has every field

103 rows (version 2). Every Gate 10 field is resolved for every row through D's field map and E's table. A script expanded each row to 49 fields (28 B2, 17 B3, and the 4 ATT ext keys `mount`, `trade_off`, `bench_level`, `part_class`). Every field was present and non-empty, no cell holds both a value and a token, and the only `PENDING` is `web_markup` PENDING:G92 (Gate 92's) on Both and Web rows. Codes: `game` SAF on SF rows (Gate 10 A3), NONE elsewhere; `repair` values from Gate 10's list only (Store; Bay; Replace); `resale` Parts 40% or Never sold; `carry` and `delivery` from Gate 7 D1's places (pockets, backpack, a duffel) with their on-foot costs (D).

### Criterion (2): K2, coverage

B lists every family of Gate 10 A2's ATT list and the seven added, and every part a passed gate sent here, each with rows. Every family named in B, C and D has rows in E, and every row's family is in those tables (checked by script: 15 families, 15 with rows). Notable types no gate owns are named for Gate 28 (the underbarrel shotgun; MI-132's four kinds).

### Criterion (3): K3, ranges and a choice at each band

F, checked by script over E:
- every price in its band;
- tier set by price;
- no price shared with Gates 13 to 22 or within E;
- graded points at the share, spreads within half a share, no rating above 100, no duplicate lean in a grade;
- inside each street sub-family, a dearer row is never less durable;
- no part dominated within its family (with and without the `applies_to` escape) or across a shared slot (F2);
- every superlative claim checked (F4).

Every step stays inside A1's clamp and Gate 6's ranges; wear stays inside Gate 6 G's ±50%.

### Criterion (4): K4, names

Every part is named by kind and era (fibre sights, tang sight, match barrel, double-set trigger, cell housing). No real maker, model or part brand is used. Five art briefs that drew one real product's look were varied (D). "Kestrel" is Tallis & Bramwell (XO-12) and "Novia" is dropped. Pryce is renamed Kessock (Gate 3 A5). Version 2 renames ATT.BWS.1001 from "Fast-flight bowstring", a name believed to be a trademark used as a common archery word (Gate 3 A2), to the generic "Low-stretch bowstring" (a1 R-2). The smiths and the lockup are working names, to Gate 3's screen. House names are Gate 23's.

### Criterion (5): S1, the Gate 2 template in full

G fills fields 1 to 29; field 20 says "none" with its reason (not a competition).

### Criterion (6): S2, precise enough to build and tune

Every rule in A has its number: step values, clamps, slot table, fit time and labour, frisk fines, range shot counts, smith prices and days, repair shares and maximum losses, patent build shares, field kit input times. Field 26 names the first eight numbers to tune. Version 2: every PRX cost and gain is a stat the named Gate 20 rows carry (A11; script in Version 2 changes).

### Criterion (7): S3, owned XG rows covered

XG-097 (Gate 24's part: add-ons; skins are Gate 25's), XG-137 (field 25) and GP-11 (A9) are covered. Each is to be marked done for Gate 24 in Gate 12 C and G at review (logging list).

### Criterion (8): S4, the paper walkthrough

Field 28 (a new player's first fifteen minutes) and field 29 (an expert's session, with holdover and recoil timing from field 10 and the handguard choice from field 12).

### The Phase 2 rule

C gives each family's handling model, skill rewarded, economy place and era.

### C0

| Item | Result |
| --- | --- |
| a | Depth paragraph in C; template fields 8 to 15; numbers, not adjectives |
| b | No contradiction with a passed gate, Rachel's rulings or an adopted MI idea without a register entry: XC-15 to XC-17 are logged, and version 2's XC-23 (Gate 18's mortars) and XC-24 (Gate 20's parts by line); no row of Gates 13 to 23 changes; Gate 23 facts cited by section (passed at version 3, ED-487) |
| c | XG-097 on every row (Era 1 Nothing); no GDD item here has its own 19.4 row (I); nothing above the 19.1 line |
| d | F084, F043, F001 to F005, I1, I6, I8 used as written; ladder stated (ED-459); one price per item; no collision (F4) |
| e | K4 |
| f | R-8: field 24; no minor shown or harmed; no Troop 66 arm or part; no real-world construction, modification or acquisition detail, only stat cards, prices, times and doors |
| g | H: SB-003 (no Fix lines), SB-074 (all three Fixes), SB-066 and SB-068's Fixes, MI-132 and MI-133 with their critics' lines; SB-002, SB-063, SB-064 considered; MI-075 not reused |
| h | XQ-100 to XQ-102 and SB-074's split are marked as working assumptions, not decided |
| i | Gates 13 to 22 at their passed versions (Gate 18 v3, ED-456); Gate 23 passed at version 3 (ED-487); DOC-04 rows from the 9 Dec export (pending, R-9) |
| j | Not a competition; no broadcast moments. Rachel's "racing garage" feel: field 5 |
| k | Troop 66: XQ-11's working assumption held; no part for a troop arm |
| l | Field 25 |

### Lessons from earlier gates, applied

| Lesson | Where |
| --- | --- |
| Boss keys per boss kind, sold only against that kind's Sign (ED-367, ED-374) | No part is a key (I) |
| MI ideas are canon; clashes go to the register (ED-060) | MI-132, MI-133 carried as written; XQ-102 for the one reading |
| Inside a street sub-family a dearer row is never less durable (ED-369, ED-376) | F4; script |
| R-10 placeholder mark at the top | Top of file |
| Gate 7 D1 carry and `delivery` values with on-foot costs | D |
| Filing reason in Gate 10 A2's order | D (bayonet, field kits, firmware, cells) |
| No band floor equals another's ceiling (ED-360, ED-372) | F1 |
| Every "fastest", "only", "cheapest" claim true | F4 |
| Vary art briefs that draw one real product's look | D (five varied) |
| A reading of every GDD line that touches the gate; C.14 "won from smaller hunts" is Signs, leads or cash (ED-370) | I |
| No price shared with Gates 13 to 22 | F4; script |
| No change to any row of Gates 13 to 23 | L; ED-460; XC-16 |
| Conditions and unlocks reachable; cite passed lines; name unowned types for Gate 28 | Every door is a T5 rank, the web, a Find or a Craft with a reachable source (MI-133's batteries; the Poacher's); the lockup opens at Regular with Copperbend; underbarrel shotgun and MI-132's kinds to Gate 28 |
| Gate 10 A3 game codes (SAF); `doc04_row` only on the GDD item's row | D; I |
| Codex bonus "+5% reload or recovery" | A13 |
| Damage classes only from ED-359 and ED-385; new stores named for Gate 23 | A1 (no part has a damage class); the Iron Cradle lockup named for Gate 23 (L) |
| Never widen or narrow a passed gate's rule without a decision and a register entry | ED-460 and XC-16; ED-459 and XC-15; ED-465 and XC-17; version 2: ED-497 and XC-23; ED-494 and XC-24 |
| `modes` as ED-341 | A2; A8's fire-mode job |

## Gate 24 passed (attempt 2, 10 December 2026)

Attempt 2 (`reviews/gate-24/findings_a2.md`, fresh critic, Opus 5.5 max, 16:10Z to 16:38Z): **PASS**, 0 required, 8 minor and 3 optional (XF-687). a1's R-1 and R-2 are confirmed fixed (XF-684, XF-685 closed). The minors go to Gate 28's gap check, M-4's harsh-place wear rule to Gate 27 (ED-500). XG-097 and XG-137 are marked in Gate 12 C.
