# Gate 16: Submachine guns, carbines and rifles *(catalogue)* (version 1)

**Owns.** Every row of family `WPN.RFL` that this gate writes (Gate 10 A2: "RFL SMGs, carbines and rifles (16)"), in the serial block it claims, **WPN.RFL.0001 to 0999** (Gate 10 A1; ED-329). That covers submachine guns from the 1920s drum-fed gun to the modern PDW and micro SMG, lever rifles and carbines, bolt rifles, service and battle rifles, assault rifles, carbines and marksman rifles (DMRs). It also covers the two GDD named items the roadmap gives this gate: Las Tóxicas' gold-plated micro machine pistols and the 4th Reich Chrononauts' plasma-rigged wartime SMG. There are 47 rows, serials 0001 to 0085, with gaps by sub-family (A1 allows gaps to group a line). The gate also owns each family's handling table (the Phase 2 rule), the store-rank doors for these families (ED-333), and the graded safari rows it adds to Gate 6 D.7's rifle slot (ED-330).

**Does not own.** Machine pistols, revolvers and pistols (Gate 15; the gold pair is the one exception, ED-334). Sniper and anti-materiel rifles, the elephant double rifle (a C.14 boss key), shotguns and machine guns, including the cookie-table gun, which is never offered (Gate 17). Grenade launchers under a rifle (Gate 24's ATT.UBR, linked by Gate 18). Experimental rifles and the Bates SmartShot (Gates 20 and 23; F082). Faction weapons other than the Chrononauts' SMG (Gate 21). The Black Bell bolt rifle and every other legend (Gate 22). Makers and the arms counters' names (Gate 23). Scopes, suppressors, magazines and other parts (Gate 24). Finishes and provenance chains (Gate 25). Rounds and plasma cells (AMO.RFL and AMO.SPL, Gate 26). Harm values, recoil numbers and the combat grammar (`combat_stats` harm keys, Gate 27). Hunting rifles that Gate 47 writes in its own WPN.RFL block (Gate 10 C). Citizen Strike's operator rig (KIT.CSK, Gate 71; XQ-76). Web markups (Gate 92).

**Read for this gate (10 December 2026, branch era2-program):** `01_roadmap.md` (C0, K1 to K4, the Phase 2 preamble, entry 16); Gate 14 (the template) and `reviews/gate-14/findings_a1.md` (M-1 to M-18); `reviews/gate-13/findings_a1.md` R-1 and `findings_a2.md` R-1, and ED-316; Gate 10 A1, A2, B1 to B5, C, E1 to E4; Gate 6 A, B, C.6, D.7, D.9, E, G; Gate 4 F001 to F005, F050, F080, F082; Gate 5 T5; Gate 7 D1; Gate 8 B3, C (XG-016, XG-037, XG-087, XG-092, XG-115), D (rows 79, 85, 87); Gate 12 C (XG-087, XG-092, XG-115) and G (GP-01, GP-02, GP-05, GP-12, GP-14, GP-15); Gate 1 E and XO-06; Gate 2 addendum (MI-161 to MI-190); Gate 3 A2, A5, D (XO-06, XO-12); `working/sandbox_idea_ledger.md` (SB-001, SB-002, SB-005, SB-063, SB-064, SB-074 with every critic line); Appendix D (SB-001 families 7 and 8; SB-002's house table, declined); Appendix C (the Poacher's Butcher Shop); GDD v2.12 (pdftotext: p8 and p9 faction tables, p20 to p23 Citizen Strike and the war-rig table, Section 7's arsenal prep); DOC-04 19.4 rows 77, 79, 85, 87 and ED-042 (export of 9 Dec, marked pending under R-9); the map idea ledger (search for "Gate 16").

---

## A. Coverage list by family (K2)

The roadmap's deliverable, SB-001 families 7 (submachine guns) and 8 (rifles), and the GDD's named items, each with its rows. `family_class` (ext) carries the sub-family. Every family named here has rows, and every row's family is named here (script check, Record).

| Code | Sub-family | Roadmap or source item | Rows |
| --- | --- | --- | --- |
| SM | Submachine guns | "SMGs (1920s drum-fed to modern PDWs)" (roadmap); "1920s drum-fed SMGs, stamped grease guns, modern compact SMGs, PDWs" (SB-001 family 7); the gold Micro-SMGs of Las Tóxicas and the 4th Reich MP-pattern guns (roadmap (5)) | 0001 1920s drum-fed; 0002 1940s stamped; 0003 1940s wartime; 0004 1950s compact; 0005 1960s roller-delayed; 0006 integrally suppressed; 0007 modern polymer; 0008 top-magazine PDW; 0009 micro SMG; 0010 the gold pair (XO-06); 0011 the plasma-rigged wartime SMG (XO-06) |
| LV | Lever rifles and carbines | "Lever rifles" (roadmap); "lever" (SB-001 family 8) | 0021 pistol-calibre lever carbine; 0022 lever rifle; 0023 to 0025 big-bore lever rifle G1, G2 and take-down G1 |
| BL | Bolt rifles | "Bolt rifles" (roadmap); "bolt" (SB-001 family 8) | 0031 surplus service bolt rifle; 0032 straight-pull; 0033 light sporting rifle; 0034 to 0042 sporting bolt rifle G1 to G5 |
| BR | Service and battle rifles | "Battle rifles" (roadmap); "battle" (SB-001 family 8); the Boomers' 1940s semi-auto service rifles (XO-06) | 0051 1940s semi-auto service rifle (XO-06); 0052 1950s battle rifle; 0053 to 0055 hunting battle rifle G2 to G4 |
| AR | Assault rifles | "Assault rifles" (roadmap); "assault" (SB-001 family 8) | 0061 1940s first-generation; 0062 stamped long-stroke; 0063 light-alloy; 0064 bullpup; 0065 modern modular |
| CB | Carbines | "Carbines" (roadmap); the GDD's duffel-bag carbines (Section 7) | 0071 1940s light carbine; 0072 pistol-calibre carbine; 0073 modern service carbine; 0074 short-barrel carbine |
| DM | Marksman rifles (DMRs) | "DMRs" (roadmap); "marksman" (SB-001 family 8) | 0081 1960s marksman rifle; 0082 lightweight marksman rifle; 0083 to 0085 hunting marksman rifle G3 to G5 |

**Sent elsewhere (ED-338).** SB-001 family 8 also lists "anti-materiel" and "the elephant double rifle (Section 6)". Both are Gate 17's ("bolt and anti-materiel rifles; elephant guns"). Machine pistols (SB-001 family 6) are Gate 15's. Every safari grade G1 to G5 has at least two Gate 16 rows (G1 four, G2 four, G3 three, G4 four, G5 three). The serials 0012 to 0020, 0026 to 0030, 0043 to 0050, 0056 to 0060, 0066 to 0070, 0075 to 0080 and 0086 onward are left free inside each sub-family's block on purpose (A1 gaps).

---

## B. Handling, per family (the Phase 2 rule)

Times are game values in seconds at full condition, before the Codex bonus. **Reload** is a full magazine, drum, clip or tube. A dropped magazine is lost unless the player picks it up, and a reload in cover is a held input that the player can let go to cancel. **Ready** is the time from drawn to aimed. **Range** is the distance in metres at which the round still lands where the sights sit. Every number is a working value for Gate 27 to tune, on Gate 14's keys (ED-303) plus one new key, `mode` (ED-332). **Codex** (SB-001): completing a family's pages cuts its reload by 5%. **Recoil and sway** are each row's fixed pattern. The same gun always climbs the same way, so the pattern is learned by the hands and never drawn on screen (P5, P13). **Below 30% condition** each family has one tell before a failure can roll (Gate 6 E's 2% per 10% below 30). The tells are SB-074's mechanic, which is split and waiting on Rachel (XQ-65). They are written here as this gate's working design, pending that ruling (ED-337).

| Code | Reload | Ready | Range (m) | Noise | Handling model: how it feels, what skill it rewards | Tell below 30% (pending XQ-65) | Economy and era |
| --- | --- | --- | --- | --- | --- | --- | --- |
| SM | 1.8 to 6.0 (drum 6.0) | 0.4 to 0.9 | 20 to 70 | Loud; Low for 0006 and 0011 | Automatic fire from pistol rounds. Recoil climbs with every round of a burst and settles 0.3 s after the trigger is let go, so short taps hold a tight group and a held trigger walks off the target. The player moves at full speed while firing. Open-bolt guns (0001 to 0004, 0009, 0010) fire 0.1 s after the trigger; closed-bolt guns fire at once. The drum holds 50 rounds and takes 6 s to swap. Rewards burst discipline, and closing the distance through doors and stairwells | The bolt sounds dry and the rate slows | $1.2k to $11k street; $12k and $18k for the two named drops (fence base). Grounded (0011 is above the Era 1 line) |
| LV | 4.2 to 6.0 (whole tube) | 0.6 to 0.9 | 80 to 200 | Loud | A press of the lever between shots (0.6 s). The tube is loaded one round at a time (0.6 to 0.7 s each), and the player can fire between rounds, so the gun is never empty when it matters. Rewards rhythm and topping up in every lull | The lever sticks half-open | $1.35k and $2.2k street; $20k to $80k graded (G1, G2). Grounded |
| BL | 3.0 to 3.5 (clip or box) | 0.9 to 1.1 | 300 to 500 | Loud; Very loud for 0031 | Working the bolt takes 1.2 s (straight-pull 0.6 s), so every shot is a decision. A held breath steadies the sway for 4 s, and then the sway returns doubled for 2 s. Rounds drop with distance, and the player learns holdover. Rewards one well-placed shot and timing the breath | The bolt grinds on the way back | $850 to $6.8k street; $19k to $4.25M graded (G1 to G5). Grounded |
| BR | 2.0 to 2.6 | 1.0 to 1.2 | 300 to 400 | Very loud | Semi-automatic full-power rounds. Each shot kicks the muzzle up, and the player must wait out a 0.35 s recovery or the next round goes high. Full-power rounds carry through light cover (Gate 27's cover rule). The 1940s service rifle's eight-round clip ejects with a ping that everyone nearby hears. Rewards a paced rhythm and reading cover | The rifle feeds one round short and stops early | $3.4k and $9.8k street; $76k to $1.15M graded (G2 to G4). Grounded |
| AR | 2.0 to 2.8 | 0.5 to 1.0 | 250 to 400 | Loud | Select fire: single shots for range, automatic for a room. The switch is one press and takes 0.2 s. Intermediate rounds give each row a short, learnable climb. Rewards learning a rifle's recoil pattern and picking the right mode for the distance | The selector slips to single | $2.5k to $12.5k street. Grounded |
| CB | 1.6 to 2.0 | 0.4 to 0.6 | 100 to 300 | Loud; Very loud for 0074 | The shortest long guns. They are raised fastest and can be fired from a car seat or a doorway without the barrel catching (Gate 7 D2's seats). The trade is range against the full rifles. Rewards movement and fighting in and out of vehicles | The stock rattles and the gun is slower to raise | $1.1k to $8.8k street. Grounded |
| DM | 2.2 to 2.4 | 1.0 to 1.2 | 550 to 700 | Loud; Very loud for 0081 | Semi-automatic precision. The gun sways while the player moves and settles 0.8 s after the player stops. Quick, accurate follow-up shots at distance. Takes Gate 24's optics (the scope is an ATT.OPT row, not the rifle). Rewards settling fast and fast second shots at range | The point of aim wanders after each shot | $14.5k and $17.5k street; $370k to $4.6M graded (G3 to G5). Grounded |

**Depth (C0 a), for the whole family.**
- *Minute one.* Pick up a $1.2k stamped SMG or an $850 surplus bolt rifle, and it fires with no tuition. Every row works from the first trigger pull.
- *Hour ten.* The player has learned several things:
  - short SMG taps hold a group, and a lever gun can be topped up between shots;
  - a battle rifle shoots through a car door, a service rifle's ping tells the room it is empty, and a carbine can be fired from a car seat;
  - the counter's Known rank opens the assault rifles and modern carbines (ED-333).
- *Hour fifty.* A graded sporting bolt rifle or hunting marksman rifle fills the safari rifle slot at G4 or G5, with its door at Friend of the House at the Poacher's Butcher Shop. The player also carries a street loadout tuned to the job: a suppressed SMG for a quiet entry, a marksman rifle for a rooftop. Completing each of Gate 16's seven family pages in the Codex gives that family +5%.
- *Customization.* Every row takes SB-003 Bench parts (Gate 24): optics, muzzle parts, magazines, stocks. Every row also takes SB-004 finishes (Gate 25). 0006 takes no muzzle part, because its suppressor is built in.
- *Stakes.* Failures below 30% (Gate 6 E). A dropped magazine is lost unless picked up. Noise draws attention: a Very loud shot carries further than a Loud one (Gate 27 and Gate 45 read the key). The named drops are taken from rivals who want them back.
- *Money.* From $850 to $18k street, and $19k to $4.6M graded, all under F080.
- *Links.* Gates 6, 10, 15, 17, 21, 23 to 27, 47 to 50, 71.
- *Era 1.* The story's grounded guns only (XG-092). Nothing above the Era 1 line is shown there (ED-335).

---

## C. Row classes and the field map (K1)

Each row has one **class**, which sets most of its fields:
- **ST, street (G0):** fills no competition slot. Tier 0 (priced below $25k, Gate 10 B3), on Gate 14's street ladder (ED-302, taken up by ED-331).
- **SF, safari (G1 to G5):** fills Gate 6 D.7's safari rifle slot (ED-330). Tier equals grade, priced on Gate 6 G's safari ladder.
- **XS, named street stock:** a GDD item named by kind (0051, 0073). Sold like ST, with the GDD's register rows.
- **XD, named drop:** a faction's GDD item, never sold at a counter (0010, 0011). It is taken from the faction or bought from a fence.

**Field map.** Every Gate 10 field, in Gate 10's order (B2, B3, then WPN's `ext`), and where each row's value comes from. "Row" means the row table (D). A row's `notes` cell may override a default as `field=value`. The map gives every one of Gate 10's 45 B2 and B3 fields and 11 ext keys a value or a token for each of the four classes. A script checked the row table: 47 rows of 16 cells, no empty cell, every class one of the four, no cell holding both a value and a token, and no `PENDING` in a field Gate 16 owns (K1, Record).

| Field | ST | SF | XS | XD |
| --- | --- | --- | --- | --- |
| `id`, `name`, `price`, `price_ref`, `rarity`, `art_brief`, `notes`, `tier`, `grade`, `rating_points`, `spread`, `combat_stats`, `wear_per_use`, `max_loss_per_repair`; ext `period`, `action` | Row | Row | Row | Row |
| `kind`; `catalogue`; `family` | Item; WPN; RFL | same | same | same |
| `line` | Own ID | Own ID unless `line=` in notes (0024, 0025 share 0023's; 0035 to 0042 share 0034's; 0054, 0055 share 0053's; 0084, 0085 share 0083's) | Own ID | Own ID |
| `name_check` | Working: named by kind (Gate 3 A2) | same | 0051: XO-06 ("1940s semi-auto service rifles"; adopted in DOC-04 as ED-042, open at Gate 3 D as Rachel's proposal). 0073: working, named by kind (Gate 3 A2). XO-06 does not yet list the GDD's carbines, so the logging step adds them (to Gate 3) | XO-06: 0010 "gold-plated micro machine pistols"; 0011 "plasma-rigged wartime SMGs" (ED-042 in DOC-04; open at Gate 3 D) |
| `maker` | PENDING:G23 | PENDING:G23 | PENDING:G23 | PENDING:G23 (XO-06: "Gate 23's arms houses may give them in-world maker names") |
| `owner_gate` | 16 | 16 | 16 | 16 |
| `xg_rows` | XG-092; XG-087 | XG-092; XG-087; XG-042 | XG-092; XG-087; plus XG-115 for 0051 | 0010: XG-115; XG-092; XG-087. 0011: XG-037; XG-115; XG-087 |
| `idea_refs` | SB-001; SB-003; SB-004 | same | same | same |
| `era_1` | The story's (XG-092) | same | The story's (XG-092; 0051 also XG-115: "Era 1 where grounded") | 0010: The story's (XG-115; DOC-04 row 85, Era 1). 0011: Nothing (XG-037; DOC-04 row 79, Era 2) |
| `era_2` | D1 at the arms counter's rank (Gate 8 B3; Gate 5 T5; ED-333): **Stranger** for 0001 to 0004, 0007, 0009, 0021, 0022, 0031 to 0033, 0071, 0072; **Known** for 0005, 0006, 0008, 0061 to 0065, 0074; **Regular** for 0052, 0081, 0082 | G1 to G3: D1, the Poacher's Butcher Shop at Stranger (Gate 8 XG-042); G4 and G5: Friend of the House there (Gate 5 T5; XF-572) | 0051 D1 at Known; 0073 D1 at Known | 0010: D1, taken from Las Tóxicas (XG-115: "Day 1 for grounded ones"). 0011: Found, Chrononaut contracts (XG-037; Gate 8 L8) |
| `use_door` | NONE | Each hunt Found (Gate 8 XG-042) for slot use | NONE | NONE |
| `doc04_row` | NONE | NONE | 0051: 87 (Boomers); 0073: NONE (Section 7's arsenal prep has no 19.4 row) | 0010: 85; 0011: 79 |
| `source` | Store; Web; Steal | Store; Steal | Store; Web; Steal; plus Drop for 0051 (from Boomers) | Drop; Steal (from the faction's members and cars) |
| `store` | PENDING:G23 (the arms counters) | The Poacher's Butcher Shop | PENDING:G23 | NONE |
| `sold_where` | Both | Counter (tested at the counter, Gate 10 E3) | Both | None |
| `web_markup` | PENDING:G92 | NONE | PENDING:G92 | NONE |
| `delivery` | Hand (counter); Base (web) | Hand | Hand (counter); Base (web) | NONE |
| `cash` | Any cash | Any cash | Any cash | Any cash |
| `resale` | Store-new 70%; Fence ladder | Store-new 70%; Fence ladder | Store-new 70%; Fence ladder | Fence ladder |
| `status` | Draft | Draft | Draft | Draft |
| `game` | NONE | SAF | NONE | NONE |
| `slot` | NONE | Safari rifle (Gate 6 D.7) | NONE | NONE |
| `trick` | NONE | NONE | NONE | NONE (open-world only; no competition admits them) |
| `applies_to` | NONE | NONE | NONE | NONE |
| `max_condition` | 100 | 100 | 100 | 100 |
| `repair` | Store; Bay | Store; Bay | Store; Bay | Store; Bay |
| `consumable` | No | No | No | No |
| `upkeep` | NONE | NONE | NONE | NONE |
| `carry` | By sub-family (below) unless `carry=` in notes | same | same | same |
| `provenance` | Yes | Yes | Yes | Yes (0010's chain starts with the Las Tóxicas member it came from) |
| ext `family_class`; `calibre_class` | By sub-family (below) | same | same | same; 0011 `calibre_class` AMO.SPL (plasma cell) |
| ext `reach_class`; `mk_stage`; `certification`; `rumour_chain`; `curse`; `relocation` | NONE (reach classes are SB-008's melee classes; the rest are Gates 20 to 22's) | NONE | NONE | NONE |
| ext `obtained_how` | NONE | NONE | NONE | 0010 NONE; 0011 PENDING:G21 (Gate 21's key for faction weapons; ED-335) |

**By sub-family** (`family_class` = the sub-family's name).

| Code | `calibre_class` | `carry` |
| --- | --- | --- |
| SM | AMO.RFL (pistol) | Medium; sling (one long gun, Gate 7 D1). 0009 and 0010: Light; holster (one sidearm; the gold pair counts as one) |
| LV | AMO.RFL (rimmed rifle); 0021 AMO.RFL (pistol); 0023 to 0025 AMO.RFL (big-bore) | Medium; sling |
| BL | AMO.RFL (full-power) | Medium; sling |
| BR | AMO.RFL (full-power) | Heavy; sling. 0051: Medium; sling |
| AR | AMO.RFL (intermediate) | Medium; sling |
| CB | AMO.RFL (intermediate); 0071 AMO.RFL (light carbine); 0072 AMO.RFL (pistol) | Light; sling |
| DM | AMO.RFL (full-power) | Medium; sling. 0081: Heavy; sling |

---

## D. The rows

Columns follow Gate 10's order for the fields that vary by row. Grade and tier are shown "G / tier". `combat_stats` holds the working keys (ED-303, ED-332). `hit_class` (Light, Medium, Heavy, Massive) orders hits for Gate 27, which sets the harm values (`more=PENDING:G27`). Rating points use Gate 6 D.7's keys: the safari rifle slot gives Stopping power 100 and Reach 50 at G5, and G1 to G4 take 20%, 40%, 60% and 80% of that. The last column is `max_loss_per_repair` (mlpr).

| id | name | class | family_class | price (price_ref) | rarity | period | action | art_brief | notes | G / tier | rating_points | spread | combat_stats | wear_per_use | mlpr |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| WPN.RFL.0001 | 1920s drum-fed SMG | ST | SM | $11k (Gate 14 street ladder S4 (ED-302, under F080)) | Uncommon | 1920s | Automatic, open bolt | Finned barrel, front pistol grip, a fat round drum | 50-round drum; a 20-round box (Gate 24 part) swaps the drum for a 2.5 s reload | G0 / 0 | NONE | NONE | reload_s=6;ready_s=0.9;range_m=40;noise=Loud;hit_class=Medium;shots=50;mode=Auto;more=PENDING:G27 | 1.5% per fight | 3 |
| WPN.RFL.0002 | 1940s stamped SMG | ST | SM | $1.2k (Gate 14 street ladder S2 (ED-302, under F080)) | Common | 1940s | Automatic, open bolt | Stamped-tube body, wire stock, crank-handle look | Cheapest automatic; slow rate, easy to hold on target | G0 / 0 | NONE | NONE | reload_s=3;ready_s=0.8;range_m=35;noise=Loud;hit_class=Medium;shots=30;mode=Auto;more=PENDING:G27 | 1.5% per fight | 4 |
| WPN.RFL.0003 | 1940s wartime SMG | ST | SM | $2.6k (Gate 14 street ladder S3 (ED-302, under F080)) | Common | 1940s | Automatic, open bolt | Folding steel stock, ribbed receiver, long straight magazine | The plain grounded pattern of the Chrononauts' guns (0011 is their rigged one) | G0 / 0 | NONE | NONE | reload_s=2.8;ready_s=0.7;range_m=45;noise=Loud;hit_class=Medium;shots=32;mode=Auto;more=PENDING:G27 | 1.5% per fight | 3 |
| WPN.RFL.0004 | 1950s compact SMG | ST | SM | $1.95k (Gate 14 street ladder S2 (ED-302, under F080)) | Common | 1950s | Automatic, open bolt | Boxy short receiver, magazine through the pistol grip | carry=Medium; sling. Magazine in the grip: the fastest reload of the older SMGs | G0 / 0 | NONE | NONE | reload_s=2.2;ready_s=0.6;range_m=35;noise=Loud;hit_class=Light;shots=32;mode=Auto;more=PENDING:G27 | 1.5% per fight | 4 |
| WPN.RFL.0005 | 1960s roller-delayed SMG | ST | SM | $5.5k (Gate 14 street ladder S3 (ED-302, under F080)) | Uncommon | 1960s | Automatic and burst, closed bolt | Slim receiver, curved magazine, drum-style rear sight | Closed bolt: the steadiest SMG at range | G0 / 0 | NONE | NONE | reload_s=2.5;ready_s=0.6;range_m=60;noise=Loud;hit_class=Medium;shots=30;mode=Auto; Burst;more=PENDING:G27 | 1.5% per fight | 3 |
| WPN.RFL.0006 | Integrally suppressed SMG | ST | SM | $8.5k (Gate 14 street ladder S4 (ED-302, under F080)) | Rare | 1960s to today | Automatic, closed bolt | Fat full-length suppressor tube, skeleton stock | Low noise built in; takes no muzzle part (Gate 24) | G0 / 0 | NONE | NONE | reload_s=2.6;ready_s=0.7;range_m=45;noise=Low;hit_class=Light;shots=30;mode=Auto;more=PENDING:G27 | 1.5% per fight | 3 |
| WPN.RFL.0007 | Modern polymer SMG | ST | SM | $4.2k (Gate 14 street ladder S3 (ED-302, under F080)) | Common | 1990s to today | Automatic and semi, closed bolt | Black polymer body, side-folding stock, top rail | NONE | G0 / 0 | NONE | NONE | reload_s=2;ready_s=0.5;range_m=50;noise=Loud;hit_class=Light;shots=30;mode=Auto; Semi;more=PENDING:G27 | 1.5% per fight | 3 |
| WPN.RFL.0008 | Top-magazine PDW | ST | SM | $7.2k (Gate 14 street ladder S3 (ED-302, under F080)) | Uncommon | 1990s to today | Automatic, closed bolt | Rounded bullpup shell, translucent magazine along the top | 50 rounds; the longest reach of the SMGs | G0 / 0 | NONE | NONE | reload_s=3.2;ready_s=0.5;range_m=70;noise=Loud;hit_class=Light;shots=50;mode=Auto;more=PENDING:G27 | 1.5% per fight | 3 |
| WPN.RFL.0009 | Micro SMG | ST | SM | $3.1k (Gate 14 street ladder S3 (ED-302, under F080)) | Common | 1980s to today | Automatic, open bolt | Pistol-sized boxy gun with a wire stub stock | carry=Light; holster (one sidearm, Gate 7 D1) | G0 / 0 | NONE | NONE | reload_s=1.8;ready_s=0.4;range_m=25;noise=Loud;hit_class=Light;shots=32;mode=Auto;more=PENDING:G27 | 1.5% per fight | 4 |
| WPN.RFL.0010 | Gold-plated micro machine pistols, pair | XD | SM | $12k (Gate 14 street ladder S4 (ED-302, under F080)) | Rare | 1980s to today | Automatic, open bolt | Two mirror-gold micro SMGs, pink grip tape | Las Tóxicas' gimmick (GDD p9; XO-06). Plain pattern: WPN.HGN.0094 (Gate 15 draft, ED-327). carry=Light; holster: the pair counts as the one sidearm (Gate 7 D1). Fired two-handed only; a duffel drops them to one gun (Gate 7 D1). Never sold at a counter: price is the fence's base | G0 / 0 | NONE | NONE | reload_s=3.6;ready_s=0.5;range_m=20;noise=Loud;hit_class=Light;shots=64;mode=Auto;more=PENDING:G27 | 1.5% per fight | 2 |
| WPN.RFL.0011 | Plasma-rigged wartime SMG | XD | SM | $18k (Gate 14 street ladder S4 (ED-302, under F080)) | Rare | 1940s, rigged | Automatic, cell-fed | 1940s wartime SMG with a bronze coil sleeve and a glass cell in the magazine well | The Chrononauts' gun (GDD p8; XO-06). A cell is 24 shots; after a full cell the coil glows and the gun will not fire for 6 s. Cells only from Chrononauts (Gate 26 AMO.SPL; ED-335). Never sold at a counter: price is the fence's base | G0 / 0 | NONE | NONE | reload_s=4;ready_s=0.7;range_m=55;noise=Low;hit_class=Heavy;shots=24;mode=Auto;more=PENDING:G27 | 1.5% per fight | 2 |
| WPN.RFL.0021 | Lever-action pistol-calibre carbine | ST | LV | $1.35k (Gate 14 street ladder S2 (ED-302, under F080)) | Common | 1890s | Lever | Short carbine, saddle ring, tube under the barrel | Takes AMO.RFL (pistol): the same rounds as the SMGs | G0 / 0 | NONE | NONE | reload_s=6;ready_s=0.6;range_m=80;noise=Loud;hit_class=Medium;shots=10;mode=Lever;more=PENDING:G27 | 1% per fight | 4 |
| WPN.RFL.0022 | Lever-action rifle | ST | LV | $2.2k (Gate 14 street ladder S3 (ED-302, under F080)) | Common | 1890s | Lever | Long octagon barrel, straight walnut stock | NONE | G0 / 0 | NONE | NONE | reload_s=4.2;ready_s=0.8;range_m=150;noise=Loud;hit_class=Heavy;shots=7;mode=Lever;more=PENDING:G27 | 1% per fight | 3 |
| WPN.RFL.0023 | Big-bore lever rifle, G1 | SF | LV | $20k (Gate 6 G safari rifles G1; F001) | Uncommon | 1890s to today | Lever | Heavy lever rifle, large loop, ghost-ring sights | NONE | G1 / 1 | Stopping power 20; Reach 10 | NONE | reload_s=5.6;ready_s=0.9;range_m=180;noise=Loud;hit_class=Heavy;shots=8;mode=Lever;more=PENDING:G27 | 0.5% per hunt | 3 |
| WPN.RFL.0024 | Big-bore lever rifle, G2 | SF | LV | $80k (Gate 6 G safari rifles G2; F002) | Uncommon | 1890s to today | Lever | As 0023, case-coloured receiver | line=WPN.RFL.0023 | G2 / 2 | Stopping power 40; Reach 20 | NONE | reload_s=5.6;ready_s=0.9;range_m=200;noise=Loud;hit_class=Heavy;shots=8;mode=Lever;more=PENDING:G27 | 0.5% per hunt | 3 |
| WPN.RFL.0025 | Big-bore lever rifle, take-down, G1 | SF | LV | $22.5k (Gate 6 G safari rifles G1; F001) | Uncommon | 1890s to today | Lever | As 0023, splits in two for a case | line=WPN.RFL.0023. Dearer than 0023 for durability and the take-down looks | G1 / 1 | Stopping power 25; Reach 5 | 5 Reach to Stopping power | reload_s=5.6;ready_s=0.9;range_m=180;noise=Loud;hit_class=Heavy;shots=8;mode=Lever;more=PENDING:G27 | 0.5% per hunt | 2 |
| WPN.RFL.0031 | Surplus service bolt rifle | ST | BL | $850 (Gate 14 street ladder S2 (ED-302, under F080)) | Common | 1910s to 1940s | Bolt | Long military rifle, full wood, five-round clip | Cheapest rifle that reaches 300 m | G0 / 0 | NONE | NONE | reload_s=3.5;ready_s=1;range_m=300;noise=Very loud;hit_class=Heavy;shots=5;mode=Bolt;more=PENDING:G27 | 1% per fight | 4 |
| WPN.RFL.0032 | Straight-pull bolt rifle | ST | BL | $6.8k (Gate 14 street ladder S3 (ED-302, under F080)) | Uncommon | 1890s to today | Straight-pull bolt | Slim rifle, straight-back bolt knob, thumbhole stock | Cycles in 0.6 s, half a turn-bolt's time | G0 / 0 | NONE | NONE | reload_s=3;ready_s=0.9;range_m=350;noise=Loud;hit_class=Heavy;shots=5;mode=Bolt;more=PENDING:G27 | 1% per fight | 3 |
| WPN.RFL.0033 | Light sporting bolt rifle | ST | BL | $3.9k (Gate 14 street ladder S3 (ED-302, under F080)) | Common | 1950s to today | Bolt | Plain hunting rifle, synthetic stock, sling | The ungraded store version of the sporting line; fills no slot | G0 / 0 | NONE | NONE | reload_s=3.2;ready_s=0.9;range_m=320;noise=Loud;hit_class=Heavy;shots=4;mode=Bolt;more=PENDING:G27 | 1% per fight | 3 |
| WPN.RFL.0034 | Sporting bolt rifle, G1 | SF | BL | $19k (Gate 6 G safari rifles G1; F001) | Uncommon | 1950s to today | Bolt | Walnut stock, blued barrel, iron sights | NONE | G1 / 1 | Stopping power 15; Reach 15 | 5 Stopping power to Reach | reload_s=3.5;ready_s=1.1;range_m=400;noise=Loud;hit_class=Heavy;shots=5;mode=Bolt;more=PENDING:G27 | 0.4% per hunt | 4 |
| WPN.RFL.0035 | Sporting bolt rifle, laminated, G1 | SF | BL | $23.5k (Gate 6 G safari rifles G1; F001) | Uncommon | 1950s to today | Bolt | As 0034, grey laminated stock | line=WPN.RFL.0034. Dearer than 0034 for durability | G1 / 1 | Stopping power 10; Reach 20 | 10 Stopping power to Reach | reload_s=3.5;ready_s=1.1;range_m=400;noise=Loud;hit_class=Heavy;shots=5;mode=Bolt;more=PENDING:G27 | 0.4% per hunt | 2 |
| WPN.RFL.0036 | Sporting bolt rifle, G2 | SF | BL | $84k (Gate 6 G safari rifles G2; F002) | Uncommon | 1950s to today | Bolt | As 0034, checkered grip | line=WPN.RFL.0034 | G2 / 2 | Stopping power 30; Reach 30 | 10 Stopping power to Reach | reload_s=3.5;ready_s=1.1;range_m=420;noise=Loud;hit_class=Heavy;shots=5;mode=Bolt;more=PENDING:G27 | 0.4% per hunt | 3 |
| WPN.RFL.0037 | Sporting bolt rifle, stainless, G2 | SF | BL | $92k (Gate 6 G safari rifles G2; F002) | Uncommon | 1950s to today | Bolt | As 0034, brushed steel | line=WPN.RFL.0034. Dearer than 0036 for durability | G2 / 2 | Stopping power 35; Reach 25 | 5 Stopping power to Reach | reload_s=3.5;ready_s=1.1;range_m=420;noise=Loud;hit_class=Heavy;shots=5;mode=Bolt;more=PENDING:G27 | 0.4% per hunt | 2 |
| WPN.RFL.0038 | Sporting bolt rifle, G3 | SF | BL | $330k (Gate 6 G safari rifles G3; F003) | Uncommon | 1950s to today | Bolt | As 0034, hand-fitted action | line=WPN.RFL.0034 | G3 / 3 | Stopping power 60; Reach 30 | NONE | reload_s=3.5;ready_s=1.1;range_m=450;noise=Loud;hit_class=Heavy;shots=5;mode=Bolt;more=PENDING:G27 | 0.4% per hunt | 4 |
| WPN.RFL.0039 | Sporting bolt rifle, G4 | SF | BL | $1.25M (Gate 6 G safari rifles G4; F004) | Rare | 1950s to today | Bolt | As 0034, engraved floorplate | line=WPN.RFL.0034 | G4 / 4 | Stopping power 80; Reach 40 | NONE | reload_s=3.5;ready_s=1.1;range_m=480;noise=Loud;hit_class=Heavy;shots=5;mode=Bolt;more=PENDING:G27 | 0.4% per hunt | 3 |
| WPN.RFL.0040 | Sporting bolt rifle, heavy barrel, G4 | SF | BL | $1.42M (Gate 6 G safari rifles G4; F004) | Rare | 1950s to today | Bolt | As 0034, fluted heavy barrel | line=WPN.RFL.0034. Dearer than 0039 for durability | G4 / 4 | Stopping power 70; Reach 50 | 10 Stopping power to Reach | reload_s=3.5;ready_s=1.1;range_m=480;noise=Loud;hit_class=Heavy;shots=5;mode=Bolt;more=PENDING:G27 | 0.4% per hunt | 2 |
| WPN.RFL.0041 | Sporting bolt rifle, G5 | SF | BL | $3.9M (Gate 6 G safari rifles G5; F005) | Rare | 1950s to today | Bolt | As 0034, gold-line inlay | line=WPN.RFL.0034 | G5 / 5 | Stopping power 90; Reach 60 | 10 Stopping power to Reach | reload_s=3.5;ready_s=1.1;range_m=500;noise=Loud;hit_class=Massive;shots=5;mode=Bolt;more=PENDING:G27 | 0.4% per hunt | 3 |
| WPN.RFL.0042 | Sporting bolt rifle, master grade, G5 | SF | BL | $4.25M (Gate 6 G safari rifles G5; F005) | Rare | 1950s to today | Bolt | As 0034, exhibition walnut | line=WPN.RFL.0034. Dearer than 0041 for durability | G5 / 5 | Stopping power 100; Reach 50 | NONE | reload_s=3.5;ready_s=1.1;range_m=500;noise=Loud;hit_class=Massive;shots=5;mode=Bolt;more=PENDING:G27 | 0.4% per hunt | 2 |
| WPN.RFL.0051 | 1940s semi-auto service rifle | XS | BR | $3.4k (Gate 14 street ladder S3 (ED-302, under F080)) | Uncommon | 1940s | Semi-automatic | Long wooden service rifle, eight-round clip that springs out with a ping | Named by kind (XO-06); the Boomers' rifle (GDD p9, p21, p23). The clip ejects with a ping when empty: an in-world tell everyone hears (P13) | G0 / 0 | NONE | NONE | reload_s=2;ready_s=1;range_m=300;noise=Very loud;hit_class=Heavy;shots=8;mode=Semi;more=PENDING:G27 | 1% per fight | 3 |
| WPN.RFL.0052 | 1950s battle rifle | ST | BR | $9.8k (Gate 14 street ladder S4 (ED-302, under F080)) | Uncommon | 1950s to 1970s | Semi-automatic | Long steel-and-wood rifle, 20-round box, carry handle | carry=Heavy; sling. Full-power rounds through light cover | G0 / 0 | NONE | NONE | reload_s=2.6;ready_s=1.1;range_m=400;noise=Very loud;hit_class=Heavy;shots=20;mode=Semi;more=PENDING:G27 | 1% per fight | 3 |
| WPN.RFL.0053 | Hunting battle rifle, G2 | SF | BR | $76k (Gate 6 G safari rifles G2; F002) | Uncommon | 1950s to today | Semi-automatic | Battle rifle with a sporter stock and five-round box | NONE | G2 / 2 | Stopping power 50; Reach 10 | 10 Reach to Stopping power | reload_s=2.6;ready_s=1.2;range_m=350;noise=Very loud;hit_class=Heavy;shots=5;mode=Semi;more=PENDING:G27 | 0.75% per hunt | 4 |
| WPN.RFL.0054 | Hunting battle rifle, G3 | SF | BR | $310k (Gate 6 G safari rifles G3; F003) | Uncommon | 1950s to today | Semi-automatic | As 0053, match trigger | line=WPN.RFL.0053 | G3 / 3 | Stopping power 75; Reach 15 | 15 Reach to Stopping power | reload_s=2.6;ready_s=1.2;range_m=380;noise=Very loud;hit_class=Heavy;shots=5;mode=Semi;more=PENDING:G27 | 0.75% per hunt | 4 |
| WPN.RFL.0055 | Hunting battle rifle, G4 | SF | BR | $1.15M (Gate 6 G safari rifles G4; F004) | Rare | 1950s to today | Semi-automatic | As 0053, hand-bedded action | line=WPN.RFL.0053 | G4 / 4 | Stopping power 100; Reach 20 | 20 Reach to Stopping power | reload_s=2.6;ready_s=1.2;range_m=400;noise=Very loud;hit_class=Massive;shots=5;mode=Semi;more=PENDING:G27 | 0.75% per hunt | 3 |
| WPN.RFL.0061 | 1940s first-generation assault rifle | ST | AR | $5.8k (Gate 14 street ladder S3 (ED-302, under F080)) | Rare | 1940s | Select fire | Stamped receiver, curved 30-round magazine, wooden stock | The first intermediate-round rifle; a collector's piece | G0 / 0 | NONE | NONE | reload_s=2.8;ready_s=1;range_m=300;noise=Loud;hit_class=Medium;shots=30;mode=Auto; Semi;more=PENDING:G27 | 1% per fight | 3 |
| WPN.RFL.0062 | Stamped long-stroke assault rifle | ST | AR | $2.5k (Gate 14 street ladder S3 (ED-302, under F080)) | Common | 1950s to today | Select fire | Stamped receiver, slab-sided curved magazine, wood furniture | The most durable rifle on the street | G0 / 0 | NONE | NONE | reload_s=2.4;ready_s=0.9;range_m=250;noise=Loud;hit_class=Medium;shots=30;mode=Auto; Semi;more=PENDING:G27 | 1% per fight | 2 |
| WPN.RFL.0063 | Light-alloy assault rifle | ST | AR | $4.8k (Gate 14 street ladder S3 (ED-302, under F080)) | Common | 1960s to today | Select fire | Black alloy receiver, carry handle, straight 30-round magazine | Flat, light recoil; fussier: more lost per repair | G0 / 0 | NONE | NONE | reload_s=2.2;ready_s=0.8;range_m=350;noise=Loud;hit_class=Medium;shots=30;mode=Auto; Semi;more=PENDING:G27 | 1% per fight | 4 |
| WPN.RFL.0064 | Bullpup assault rifle | ST | AR | $7.5k (Gate 14 street ladder S3 (ED-302, under F080)) | Uncommon | 1970s to today | Select fire | Short one-piece shell, magazine behind the grip, carry-handle optic | Long-gun reach in a short body: fastest-raised assault rifle | G0 / 0 | NONE | NONE | reload_s=2.8;ready_s=0.5;range_m=300;noise=Loud;hit_class=Medium;shots=30;mode=Auto; Semi;more=PENDING:G27 | 1% per fight | 3 |
| WPN.RFL.0065 | Modern modular assault rifle | ST | AR | $12.5k (Gate 14 street ladder S4 (ED-302, under F080)) | Uncommon | 2000s to today | Select fire | Flat-top receiver, long rail, adjustable stock | Takes the most Gate 24 parts of any rifle | G0 / 0 | NONE | NONE | reload_s=2;ready_s=0.7;range_m=400;noise=Loud;hit_class=Medium;shots=30;mode=Auto; Semi;more=PENDING:G27 | 1% per fight | 2 |
| WPN.RFL.0071 | 1940s light carbine | ST | CB | $1.7k (Gate 14 street ladder S2 (ED-302, under F080)) | Common | 1940s | Semi-automatic | Short slim wooden carbine, 15-round box | Light; one hand can hold it from a car seat | G0 / 0 | NONE | NONE | reload_s=1.8;ready_s=0.6;range_m=180;noise=Loud;hit_class=Light;shots=15;mode=Semi;more=PENDING:G27 | 1% per fight | 3 |
| WPN.RFL.0072 | Pistol-calibre carbine | ST | CB | $1.1k (Gate 14 street ladder S2 (ED-302, under F080)) | Common | 1990s to today | Semi-automatic | Plain black carbine, straight pistol magazine | Takes AMO.RFL (pistol), the SMGs' rounds | G0 / 0 | NONE | NONE | reload_s=1.6;ready_s=0.5;range_m=100;noise=Loud;hit_class=Light;shots=30;mode=Semi;more=PENDING:G27 | 1% per fight | 4 |
| WPN.RFL.0073 | Modern service carbine | XS | CB | $6.2k (Gate 14 street ladder S3 (ED-302, under F080)) | Common | 1990s to today | Select fire | Flat-top short carbine, collapsible stock, rail | Named by kind (Gate 3 A2): the GDD's duffel-bag carbines of the arsenal prep (GDD s7) | G0 / 0 | NONE | NONE | reload_s=2;ready_s=0.6;range_m=300;noise=Loud;hit_class=Medium;shots=30;mode=Auto; Semi;more=PENDING:G27 | 1% per fight | 3 |
| WPN.RFL.0074 | Short-barrel carbine | ST | CB | $8.8k (Gate 14 street ladder S4 (ED-302, under F080)) | Uncommon | 1990s to today | Select fire | Stubby carbine, big flash cone, folding stock | Fastest-raised rifle-calibre gun; the loudest carbine | G0 / 0 | NONE | NONE | reload_s=2;ready_s=0.4;range_m=200;noise=Very loud;hit_class=Medium;shots=30;mode=Auto; Semi;more=PENDING:G27 | 1% per fight | 3 |
| WPN.RFL.0081 | 1960s marksman rifle | ST | DM | $14.5k (Gate 14 street ladder S4 (ED-302, under F080)) | Uncommon | 1960s to 1990s | Semi-automatic | Accurised battle rifle, glass-bedded stock, cheek rest | carry=Heavy; sling | G0 / 0 | NONE | NONE | reload_s=2.4;ready_s=1.2;range_m=600;noise=Very loud;hit_class=Heavy;shots=20;mode=Semi;more=PENDING:G27 | 1% per fight | 3 |
| WPN.RFL.0082 | Lightweight marksman rifle | ST | DM | $17.5k (Gate 14 street ladder S4 (ED-302, under F080)) | Uncommon | 2000s to today | Semi-automatic | Slim rifle, long free-floated rail, folding bipod | NONE | G0 / 0 | NONE | NONE | reload_s=2.2;ready_s=1;range_m=550;noise=Loud;hit_class=Medium;shots=20;mode=Semi;more=PENDING:G27 | 1% per fight | 2 |
| WPN.RFL.0083 | Hunting marksman rifle, G3 | SF | DM | $370k (Gate 6 G safari rifles G3; F003) | Uncommon | 1990s to today | Semi-automatic | Precise semi-auto, thumbhole stock, ten-round box | NONE | G3 / 3 | Stopping power 45; Reach 45 | 15 Stopping power to Reach | reload_s=2.4;ready_s=1.2;range_m=600;noise=Loud;hit_class=Medium;shots=10;mode=Semi;more=PENDING:G27 | 0.5% per hunt | 2 |
| WPN.RFL.0084 | Hunting marksman rifle, G4 | SF | DM | $1.35M (Gate 6 G safari rifles G4; F004) | Rare | 1990s to today | Semi-automatic | As 0083, carbon barrel | line=WPN.RFL.0083 | G4 / 4 | Stopping power 65; Reach 55 | 15 Stopping power to Reach | reload_s=2.4;ready_s=1.2;range_m=650;noise=Loud;hit_class=Heavy;shots=10;mode=Semi;more=PENDING:G27 | 0.5% per hunt | 2 |
| WPN.RFL.0085 | Hunting marksman rifle, G5 | SF | DM | $4.6M (Gate 6 G safari rifles G5; F005) | Rare | 1990s to today | Semi-automatic | As 0083, titanium action, adjustable comb | line=WPN.RFL.0083 | G5 / 5 | Stopping power 80; Reach 70 | 20 Stopping power to Reach | reload_s=2.4;ready_s=1.2;range_m=700;noise=Loud;hit_class=Heavy;shots=10;mode=Semi;more=PENDING:G27 | 0.5% per hunt | 1 |

---

## E. Price-band choice check (K3)

### E1. Graded rows (safari rifle slot, Gate 6 G)

Each grade's band starts 25% under the F00n price, and the F00n price is the ceiling: G1 $18,750 to $25k; G2 $75k to $100k; G3 $300k to $400k; G4 $1.125M to $1.5M; G5 $3.75M to $5M. A script checked every graded row:
- Every row's price sits in its grade's band. No two rows share a price, within this gate or with Gate 14's safari rows.
- Rating points total the slot's points times the grade's share (G1 30, G2 60, G3 90, G4 120, G5 150).
- No spread moves more than half of one rating's share. 0025 (5 Reach to Stopping power at G1), 0035 (10 Stopping power to Reach at G1), 0053 (10 Reach to Stopping power at G2), 0054 (15 at G3) and 0055 (20 at G4) move exactly half.
- No row passes 100 on a rating: 0042 and 0055 reach exactly 100 Stopping power.
- No two rows of one grade share a lean.
- **Trick-free G4 rows sit below $1.45M** ($1.15M to $1.42M), under Gate 14's six curios ($1.45M to $1.5M). So Gate 6 G's "a trick item is priced above every trick-free item of its grade and slot" holds across both gates (Gate 14 a1 M-2). No Gate 16 row carries a trick.
- **Durability is bought by price.** Within a grade, a dearer row never loses more maximum condition per repair than a cheaper one. This holds in Gate 16's own rows and also when Gate 14's safari rows are merged into the order: G1 4, 3, 3, 3, 2, 2, 2; G2 4, 4, 3, 3, 3, 2, 2; G3 4, 4, 4, 3, 2, 2; G4 3, 3, 3, 2, 2, 2; G5 3, 3, 2, 2, 1, 1.
- **Inside one family** (ED-316, ED-336), the dearer row of a grade buys durability or looks and never points:
  - 0025 over 0023: take-down, mlpr 2 against 3;
  - 0035 over 0034;
  - 0037 over 0036;
  - 0040 over 0039;
  - 0042 over 0041.

  Each pair differs otherwise only in spread.

**Two or more families in one slot (ED-316 applied to guns, ED-336).** A family's action, follow-up time, magazine, range class, noise and carry are **fixed facts**, set by its form and never bought. Gate 6 G's same-price and dearer-row rules run inside one family. Where families share the safari rifle slot, the table shows that each family wins one fixed fact and gives up another, so no family's fixed facts dominate another's.

| Family (grades) | Fixed facts | Wins | Gives up |
| --- | --- | --- | --- |
| LV big-bore lever (G1, G2) | 0.6 s lever; 8-round tube topped up a round at a time; 180 to 200 m; Loud; Medium carry | The only safari gun that can fire while it is being reloaded | The shortest range of the four (200 m), and no grade above G2 |
| BL sporting bolt (G1 to G5) | 1.2 s bolt; 5 rounds; 400 to 500 m; Loud; Medium carry | The only line at all five grades. It has the most rows per band, so it offers the widest choice of leans | The slowest follow-up shot (1.2 s) |
| BR hunting battle (G2 to G4) | 0.35 s semi-auto recovery; 5-round box; 350 to 400 m; Very loud; Heavy carry | The fastest follow-up shot, and shots that go through light cover | Very loud and Heavy, and the most condition lost per repair at its price (4, 4, 3) |
| DM hunting marksman (G3 to G5) | 0.8 s settle after moving, then 0.5 s follow-up; 10 rounds; 600 to 700 m; Loud; Medium carry | The longest range | No entry below G3, a lighter hit at G3 (Medium), and the top price of each band it is in |

Gate 14's families in the same slot (bows, crossbows, flintlock and percussion rifles, curios) win silence or the held first shot, and give up range and reload. Gate 14 E sets this out. Nothing here changes those rows. Gate 28 runs the combined check over both gates.

**The choice at each grade.**
- G1: the $19k bolt rifle (leans Reach, 400 m) against the $20k lever rifle (no lean, fires while reloading, 180 m). The dearer variant of either ($22.5k take-down leaning Stopping power; $23.5k laminated leaning Reach) buys durability.
- G2: the $76k battle rifle (leans Stopping power, fastest follow-up, Very loud), the $80k lever rifle (no lean, fires while reloading, 200 m) and the bolt rifles at $84k and $92k (420 m).
- G3: the $310k battle rifle (Stopping power, cover), the $330k bolt rifle (no lean, 450 m) and the $370k marksman rifle (Reach, 600 m, most durable).
- G4: the battle rifle at the 100 Stopping power cap ($1.15M), the bolt rifles at $1.25M and $1.42M, and the marksman rifle at $1.35M.
- G5: two bolt rifles ($3.9M leaning Reach; $4.25M at 100 and 50) against the $4.6M marksman rifle (700 m, the most durable).

### E2. Street rows (G0; ED-302's ladder under F080, ED-331)

The bands are Gate 14's: S2 $500 to $1,999; S3 $2,000 to $7,999; S4 $8,000 to $18,749, which is just under the G1 safari band. So no street row shares a price with a graded one, and no Gate 16 street price equals a Gate 14 street price. A script compared every pair of street rows (ST, XS, XD) on the working keys: reload, ready, range, noise, hit class, shots and mlpr. No row is equal or better on every key at the same or a lower price. Every street row has a number in every compared key, so no NONE has to be ranked (Gate 14 a1 M-14). `mode` is a fixed fact of the family and is not ranked.

| Band | Rows, cheapest first | What each wins at |
| --- | --- | --- |
| S2 ($500 to $1,999) | 0031 surplus bolt $850; 0072 pistol-calibre carbine $1.1k; 0002 stamped SMG $1.2k; 0021 lever carbine $1.35k; 0071 light carbine $1.7k; 0004 compact SMG $1.95k | Surplus bolt: cheapest gun to reach 300 m, with a heavy hit. Pistol-calibre carbine: 30 rounds, 1.6 s reload. Stamped SMG: cheapest automatic, with a medium hit. Lever carbine: medium hit at 80 m, firing while it reloads. Light carbine: 180 m from a gun light enough for a car seat. Compact SMG: 32 rounds in automatic, with the fastest older-SMG reload |
| S3 ($2,000 to $7,999) | 0022 lever rifle $2.2k; 0062 stamped assault rifle $2.5k; 0003 wartime SMG $2.6k; 0009 micro SMG $3.1k; 0051 service rifle $3.4k; 0033 light sporting rifle $3.9k; 0007 polymer SMG $4.2k; 0063 light-alloy assault rifle $4.8k; 0005 roller-delayed SMG $5.5k; 0061 first-generation assault rifle $5.8k; 0073 service carbine $6.2k; 0032 straight-pull $6.8k; 0008 PDW $7.2k; 0064 bullpup $7.5k | Lever rifle: heavy hit at 150 m. Stamped assault rifle: cheapest 30-round rifle, and the most durable (mlpr 2). Wartime SMG: medium hit at 45 m. Micro SMG: automatic from the holster, raised in 0.4 s. Service rifle: eight heavy semi-auto shots to 300 m, 2.0 s reload. Light sporting rifle: 320 m at Loud, not Very loud. Polymer SMG: 0.5 s raise, 2.0 s reload. Light-alloy assault rifle: 350 m from 30 rounds. Roller-delayed SMG: 60 m, the steadiest SMG. First-generation assault rifle: 300 m, sturdier than the light-alloy rifle, and a collector's provenance. Service carbine: 300 m from a 0.6 s raise. Straight-pull: 350 m bolt that cycles in 0.6 s. PDW: 50 rounds, 70 m. Bullpup: 300 m from a 0.5 s raise |
| S4 ($8,000 to $18,749) | 0006 suppressed SMG $8.5k; 0074 short-barrel carbine $8.8k; 0052 battle rifle $9.8k; 0001 drum SMG $11k; 0010 gold pair $12k; 0065 modular assault rifle $12.5k; 0081 1960s marksman rifle $14.5k; 0082 lightweight marksman rifle $17.5k; 0011 plasma SMG $18k | Suppressed SMG: Low noise in automatic. Short-barrel carbine: rifle rounds from a 0.4 s raise. Battle rifle: 20 heavy shots to 400 m. Drum SMG: 50 rounds with a medium hit. Gold pair: 64 rounds from the holster. Modular rifle: 400 m, 2.0 s reload, mlpr 2. 1960s marksman rifle: 600 m with a heavy hit. Lightweight marksman rifle: 550 m at Loud, mlpr 2. Plasma SMG: a heavy hit at Low noise, with only 24 shots a cell and cells found only on Chrononauts |

---

## F. Sources carried

| Source | What it asks of Gate 16 | Here | How |
| --- | --- | --- | --- |
| SB-001 The Armoury Codex (adopted; Appendix D) | Family 7 (SMGs: 1920s drum-fed, stamped grease guns, modern compact, PDWs) and family 8 (rifles: lever, bolt, battle, assault, marksman), each with its own handling; Codex +5%; prices under C.6 tiers; Era 1 keeps grounded rifles and SMGs | Carried | A, B, D. Gate 16's seven pages each give +5% reload. Prices under F080 (ED-330, ED-331). Era 1 the story's (XG-092) |
| SB-001's three critics' Fix: "tommy-pattern" leans on a real trademark; say "1920s drum-fed SMG" | Name | Carried | 0001 is "1920s drum-fed SMG". No row anywhere in the gate uses a real nickname |
| SB-001's text: "I suggest the 'Uzi' and 'Mk48' labels be swapped for generic or house names" | Names | Carried | 0010 is named by XO-06. The Mk48 is Gate 17's and is never offered |
| SB-002 The Eight Houses (declined) | Houses per gang; Calavera's "Novia" SMG, Tsurugi's "Kagero" carbine, Liberty Hollow's "Homesteader" lever rifle, Bates's SmartShot | Considered, not adopted | No house name and no house product is used (Gate 23 reconsiders the houses, F082). The critics' Fixes (rename Krasny Molot; clear Kestrel) are Gate 23's. Every `maker` is PENDING:G23 |
| SB-005 The Whisper Arsenal (declined) | The Black Bell bolt rifle (critics: rename from "Mauser-pattern") | Considered, not adopted | Legends are Gate 22's (ED-338). Gate 16's bolt rows carry no maker name, which keeps the critics' Fix. XO-12's "the Black Bell bolt rifle" waits for Gate 22 |
| SB-063 The Street Card (declined) | A five-key card on every row | Considered, not adopted | Its critics' Fixes are honoured where they touch this gate: no accuracy key (P5); durability bought only by price (E1, ED-332); spreads at Gate 6's shares. The keys here are Gate 14's working keys for Gate 27 (ED-303, ED-332), not the Street Card |
| SB-064 Band Edges (declined) | Non-point Edges per row | Considered, not adopted | The need it served (a cheap gun that wins a job) is met by each family's fixed facts and the street check (E2), with no Edge list. No cheap row sells durability cheap: the mlpr checks (E1, E2) |
| SB-074 Last Thirty (split, XQ-65) | Readable wear tells | Pending, marked | B's tells are written as working design, pending Rachel (ED-337; Gate 14 a1 M-5) |
| SB-003, SB-004, SB-007 (adopted) | Bench parts, Patina, ammunition | Linked | `idea_refs` SB-003 and SB-004 on every row (Gate 14 a1 M-13). Rounds and cells at Gate 26 (AMO.RFL, AMO.SPL) |
| XG-092 Every known weapon | The grounded catalogue at the stores by rank; Era 1 the story's | Carried | Every row; Gate 12 C to mark Gate 16's part at logging |
| XG-087 Section 9's weapons pass | Weapons and trunk inventory | Carried | Every row (Gate 14 a1 M-13); carry per Gate 7 D1 |
| XG-042 The monster safari | Safari slot use from each hunt's door | Carried | SF rows' `use_door` |
| XG-115 The factions' combat gimmicks | Grounded ones Day 1 in Era 2; above-the-line ones Found | Carried for two items | 0010 (Las Tóxicas, grounded, D1) and 0051 (the Boomers' rifle, grounded); 0011 (above the line, Found). The gimmicks themselves (drive-bys from cars, golf-cart turrets) are Gates 21, 66 and 76 |
| XG-037 The Chrononauts (F-13) | Their gear Found through contracts; Era 1 Nothing | Carried | 0011 (ED-335). Gate 21 links it |
| GDD p8 to p9, Section 8 and Section 7 | "Dual gold Micro-Uzis" (Las Tóxicas); "plasma-rigged MP40s" (the Chrononauts); "M1 Garands" (Boomers; Citizen Strike's [1945] clan); "M4 carbines" (the arsenal prep); "auto-aim smart-rifles" (Gill Bates); "Uzis" (the Chosen Ones); "Lightning SMG flanks" (Red Lotus, a clan style) | Carried or sent | 0010, 0011 and 0051 by XO-06. 0073 is named by kind (Gate 3 A2), and the logging step asks Gate 3 to add the carbines to XO-06. Gill's smart-rifles are part of the cheat, not gear (Gate 6 D.9), so they get no row. The Chosen Ones' machine pistols are Gate 15's. A clan's style is Gate 71's |
| Roadmap acceptance (5) | The named items carried with original names (XO rows) | Carried | 0010, 0011 (and 0051). See ED-334 and ED-335 for the filing |
| GP-01 Open-world scale | A scale for street fights | Answered for this gate | Working keys and `hit_class` (ED-303, ED-332), as Gate 14 does. Gate 13's card=Gn reading differs, and Gate 28 settles the two (ED-314; Gate 14 a1 M-17) |
| GP-02 A real choice at every band | K3 | Carried | E1, E2 |
| GP-05 Sci-fi weapons without joining | Limits on a plasma gun | Carried for 0011 | Contracts only (no joining, Gate 9 D1); Era 2 only; cells found only on Chrononauts, so its use costs contracts; 6 s lock after each cell; Gate 21 owns the general rule |
| GP-12, XG-114 Troop 66 | No scout hurt; the troop's arms never offered | Carried | No row is a Troop 66 weapon. In Citizen Strike, Troop 66's clan scores points only (Gate 6 A; ED-011). The cookie-table gun is Gate 17's and is never offered (E4) |
| GP-14 At-risk families | Every family and notable type | Carried | A. Sent elsewhere: anti-materiel and elephant (17), machine pistols (15), legends (22) |
| GP-15 Weapons in competitions | Safari rifles; Citizen Strike | Carried for the safari; asked for Citizen Strike | SF rows (ED-330). The operator rig is KIT.CSK (Gate 71), and XQ-76 asks how it links to RFL rows |
| Map ideas (Gate 1 E; Gate 2 addendum) | MI ideas landing in Gate 16 | None land | Gate 1 E and the Gate 2 addendum land no MI idea in sandbox Gate 16. The map ledger's "Gate 16" (the foundry-to-docks freight line, L1502) is the map program's Gate 16, not this one. Recorded, not carried |

---

## G. Decisions

| ID | Decision | Reason | Revisit |
| --- | --- | --- | --- |
| ED-329 | Gate 16 claims serial block WPN.RFL.0001 to 0999. Sub-families take blocks of ten or twenty with gaps (SM 0001 to 0019, LV 0021 to 0029, BL 0031 to 0049, BR 0051 to 0059, AR 0061 to 0069, CB 0071 to 0079, DM 0081 to 0089). Gate 47's hunting rifles claim their own block | Gate 10 A1 (shared families take blocks, claimed when writing starts); Gate 10 C (Gate 47 writes WPN.RFL in its own block) | Gate 28 |
| ED-330 | The lever, bolt, battle and marksman families may fill Gate 6 D.7's safari rifle slot at G1 to G5 (SF rows). SMGs, assault rifles and carbines are G0 street stock only. Trick-free G4 safari rows are priced below $1.45M | D.7's slot rates Stopping power and Reach, which suits the hunting forms. Gate 14's curios start at $1.45M, and Gate 6 G puts trick items above trick-free ones (Gate 14 a1 M-2) | Gate 47; Gate 28 |
| ED-331 | Street rows use Gate 14's street ladder (ED-302) unchanged. No Gate 16 street row is priced at or above $18,750, so every street row is tier 0 | One street ladder for the arms catalogue (C0 d). Gate 10 B3: below $25k, tier 0 | Gate 92 |
| ED-332 | `combat_stats` uses ED-303's keys plus `mode` (Auto, Semi, Burst, Lever, Bolt), with harm as `more=PENDING:G27`. Street firearm wear is 1% per fight (SMGs 1.5%, inside ±50%). Safari rows wear by D.7's 0.5% per hunt ±50% (0.4% to 0.75%) | Fire mode is a fixed fact of the family that Gate 27 needs. The street wear figure is logged here, as Gate 13 logged its own figure (Gate 14 a1 M-17) | Gate 27 |
| ED-333 | Store-rank doors at the arms counters (Gate 5 T5): SMGs of the 1920s to 1950s, the micro SMG, the polymer SMG, lever, bolt, and the light and pistol-calibre carbines at Stranger; assault rifles, the later SMGs (0005, 0006, 0008), the service rifle and the modern carbines at Known; the battle rifle and the street marksman rifles at Regular | A progression door inside the grounded catalogue (Gate 8 B3: "at the stores by rank"); buying alone never raises rep (T5) | Gate 23 (XQ-78) |
| ED-334 | Las Tóxicas' gold-plated micro machine pistols (0010) are filed at WPN.RFL. They are a pair that counts as one sidearm, Drop and Steal only, never sold at a counter. Their price is the fence's base | Roadmap entry 16 (5) gives them to this gate ("the gold Micro-SMGs"); the form is a micro SMG. Gate 10 E1's first-named family would be HGN, so Gate 15 links and does not write them (XQ-77). Gate 7 D1's one sidearm (Gate 14 a1 M-9) | Gate 15; Gate 21 |
| ED-335 | The Chrononauts' plasma-rigged wartime SMG (0011) is filed at WPN.RFL. It is Era 2 only, Found through Chrononaut contracts. Its cells (AMO.SPL) come only from Chrononauts. It locks for 6 s after each 24-shot cell, and is never sold at a counter. `obtained_how` is PENDING:G21 | Roadmap entry 16 (5); Gate 10 E1 (RFL is named before FAC in A2); Gate 8 XG-037 (Era 1 Nothing); GP-05's limits (no joining; Era 2 only; its use costs contracts) | Gate 21 (XQ-77) |
| ED-336 | Gate 13's ED-316 reading applied to guns: a family's action, follow-up time, magazine, range class, noise and carry are fixed facts. Gate 6 G's same-price and dearer-row rules run inside one family of the slot. Where families share the safari rifle slot, E1's table shows each wins one fixed fact and gives up another | Gate 13 a1 and a2 R-1; ED-316; Gate 6 G; Gate 10 E2 | Gate 28 |
| ED-337 | B's below-30% tells are SB-074's mechanic, written as this gate's working design and pending Rachel's ruling on XQ-65 | Gate 14 a1 M-5; SB-074 split | Rachel (XQ-65); Gates 24, 27 |
| ED-338 | Coverage boundary: anti-materiel rifles, sniper rifles and the elephant double rifle are Gate 17's; machine pistols are Gate 15's (except 0010); the SmartShot (F082) is Gate 23's to reconsider; the Black Bell bolt rifle is Gate 22's; grenade launchers on rifles are Gate 24's and Gate 18's | Roadmap entries 15, 17, 18, 22, 23, 24; SB-005 and SB-002 declined | Gate 28 |

---

## H. Questions

| ID | To | Question | Working assumption |
| --- | --- | --- | --- |
| XQ-76 | Gate 71 (and Rachel) | Citizen Strike's operator rig (Gate 6 D.9: Aim 100, Firepower 100; F050) is a KIT.CSK row. Does it name the gun the host carries as a WPN.RFL row in `applies_to`, or carry its own arms? | The rig is its own KIT.CSK row, graded on Gate 6 G's ladder. It may name RFL rows in `applies_to` as the guns it ships with. No RFL row fills the slot, and no RFL row's price changes |
| XQ-77 | Gate 15 and Gate 21 (lead author) | The gold micro machine pistols (0010) and the plasma-rigged wartime SMG (0011) are written here under roadmap entry 16 (5). Do Gates 15 and 21 agree to link these rows and not write their own? | Yes: each is one row here, and Gates 15 and 21 link by ID (Gate 10 E1). Gate 15's draft already agrees for 0010 (its ED-327) |
| XQ-78 | Rachel; Gate 23 | Should military rifles (assault, battle, marksman) open by the arms counter's rank (Known, Regular), or be black-market only (SB-068's four doors, Gate 23)? | Rank doors at the counter plus the web store (ED-333). Gate 23 may add a black-market door on top |

---

## I. Links

- Gate 6: slot, grades, wear.
- Gate 10: schema; the Codes sheet for the RFL block.
- Gate 14: the street ladder; curio prices; the combined safari check.
- Gate 15: machine pistols; XQ-77.
- Gate 17: sniper rifles, anti-materiel rifles, the elephant gun.
- Gate 18: launchers.
- Gate 21: faction weapons; XQ-77.
- Gate 22: legends.
- Gate 23: makers, counters, ranks; XQ-78.
- Gate 24: optics, muzzle parts, magazines, the drum's box swap.
- Gate 25: finishes.
- Gate 26: AMO.RFL; AMO.SPL plasma cells.
- Gate 27: harm keys, recoil, cover.
- Gate 28: balance sheet; ED-336.
- Gates 47 to 50: safari.
- Gate 71: the operator rig; XQ-76.
- Gate 92: markups; ladder check.

---

## Gate 14's minors, read for this gate

Gate 14's critic list (M-1 to M-18) was read before writing. How each touches this gate:
- **M-1** (curio spreads repeat store rows). There are no curios here, and no two Gate 16 rows of one grade share a lean.
- **M-2** (the curio price cap). Every trick-free G4 row is below $1.45M (ED-330).
- **M-3** (XQ-69 narrower than ED-300). XQ-76 to XQ-78 are worded to match their decisions.
- **M-4, M-15** (oddball tricks). No row carries a trick.
- **M-5** (SB-074 tells). Marked pending (ED-337).
- **M-6, M-12** (false sentences, B's spans). B's and E's spans and claims are taken from the script's output.
- **M-7** (wrong decision cited). Every ED cited in a row is checked against G.
- **M-8** (rarity labels). No Limited without a count. The named drops are Rare.
- **M-9** (pair carry). The gold pair counts as one sidearm.
- **M-10** (new names before Gate 3's screen). No new store or person name is used.
- **M-11** (notable types missing). Section A names every family and where each type outside it lives (ED-338).
- **M-13** (field slips). SB-003 is in `idea_refs` and XG-087 is in every row's `xg_rows`. Sources match `sold_where`.
- **M-14** (NONE in the dominance check). Every compared key holds a number.
- **M-16** (a row reads as a boss key). No row is an elephant gun, and the big-bore lever rifle is a hunting rifle, not a boss key (Gate 17's).
- **M-17** (GP-01 and street wear). GP-01 is listed in F, and street wear is logged (ED-332).
- **M-18** (UI aids). No handling line draws a guide. The cues are in-world: the clip's ping, the bolt's sound, the climb of the muzzle.

---

## Record (author's self-check)

| Item | Result |
| --- | --- |
| **K1** | 47 rows. Every Gate 10 field is resolved for every row through C's field map (45 B2 and B3 fields and 11 ext keys, each class) and the row table (script: 16 cells per row, none empty, no cell with a value and a token). PENDING appears only in fields other gates own: `maker` (G23), `store` (G23), `web_markup` (G92), `combat_stats` harm (G27), 0011's `obtained_how` (G21) |
| **K2** | A covers every item of the roadmap's deliverable (SMGs from the 1920s drum-fed gun to modern PDWs; lever and bolt rifles; battle and assault rifles; carbines; DMRs) and SB-001 families 7 and 8, with the types outside it named to their gates (ED-338). Script: every family in A has rows, and every row's family is in A |
| **K3** | E1: graded rows sit inside Gate 6 G's bands, with points at the grade's share, spreads within half a share, no duplicate leans, durability bought by price (also when merged with Gate 14's rows), and trick-free G4 rows under the curios. Families in one slot are shown by fixed facts (ED-336). E2: street rows checked pairwise, none dominated, no shared price with each other or with Gate 14 |
| **K4** | Every name is a kind, a decade and a kind, or a generic term (bullpup, PDW, carbine, battle rifle). No maker or model name, and no real nickname ("tommy" dropped by SB-001's Fix). GDD items by XO-06 (0010, 0011, 0051) and by Gate 3 A2 (0073) |
| **(5)** | The gold Micro-SMGs of Las Tóxicas are 0010, "Gold-plated micro machine pistols, pair". The 4th Reich MP-pattern guns are 0011, "Plasma-rigged wartime SMG", with the plain pattern at 0003. Names by XO-06 |
| Phase 2 rule | Each family's handling model, skill rewarded, economy place and era: B |
| C0 a | B's depth paragraph, with numbers, doors and named rows |
| C0 b | No contradiction found with Gates 1 to 14, DOC-04 rows 77, 79, 85 and 87, or the map. Filing questions put to XQ-77 |
| C0 c | XG and 19.4 rows are on every row that 19.4 lists (0010 row 85, 0011 row 79, 0051 row 87). 0011 is the only row above the Era 1 line, and its `era_1` is Nothing |
| C0 d | F080, F001 to F005 and Gate 6 G's safari ladder are used as written. The street ladder is Gate 14's ED-302, unchanged (ED-331) |
| C0 e | K4 |
| C0 f | R-8: no row describes harm to a minor; there is no Troop 66 row, and the troop's guns are never offered |
| C0 g | F: SB-001 carried with every Fix line. SB-002, SB-005, SB-063 and SB-064 considered, with their Fixes honoured where they touch this gate. SB-074 marked pending. No MI idea lands here |
| C0 h | XQ-76 to XQ-78 are working assumptions, not decided. XO-06 is open at Gate 3 D and marked so. SB-074 is pending XQ-65 |
| C0 i | Gates 6, 8, 10, 12 and 14 read at their current versions. DOC-04 rows from the export of 9 Dec (pending, R-9) |
| C0 j | No competition added. The safari's broadcast moments are Gate 47's; Citizen Strike's are Gate 71's |
| C0 k | Troop 66: XQ-11's working assumption held (F) |
| C0 l | No chore: no cleaning or upkeep loop. Reloads are timed inputs in the fight; repair is a store or bay visit (Gate 6 E); a dropped magazine is a fight's stake, not a chore |
