Reviewed commit: d9a0efcc10279114e3422d4b41a22b60b92a7228
Deliverable: gates/gate-26_ammunition_handloading.md
Critic: Claude Code general-purpose subagent, Opus 5.5, max effort, launched 2026-12-10T16:10Z
Started: 2026-12-10T16:10Z
Finished: 2026-12-10T16:39Z
Tool calls: 135
Verdict: PASS

### Criterion (1)
Met: yes
> E: gates/gate-26_ammunition_handloading.md L886: "Every Gate 10 field is resolved for every row through D's field map and E's table."
> E: gates/gate-10_item_database.md L308: "calibre_class, load_type, special_effect, box_size, components (handloading), weight per box"
> E: gates/gate-26_ammunition_handloading.md L147: "| AMO.EXP.0055 | Shoulder harpoon and reel line, 1 | OR |"
> E: gates/gate-26_ammunition_handloading.md L428: "### AMO.EXP: ordnance (27 rows)"
K1 (every row has every field of the Gate 10 schema). I parsed every `| AMO.` line of the gate myself (script in /tmp, outside the repo): 134 rows of 21 cells, no duplicate ID, no empty cell. Families BOW 16, HGN 16, RFL 15, HVY 23, EXP 28, LSL 8, PRO 13, FAC 6, SPL 3, CMP 6, and the classes match L11. I walked D's field map (L281 to L304) column by column: every B2 and B3 field resolves for every class. The six AMO `ext` keys come from the row's own cells (calibre_class; load_type; box_size, special_effect, components, and carry; weight). The only tokens are NONE and two PENDING tokens owned elsewhere: `web_markup` PENDING:G92 and `more=PENDING:G27` in `combat_stats`. On my sample, Gate 10 E1 to E4 hold: web rows deliver to Base, `era_2` holds the door, and Counter or None rows carry `web_markup` NONE. The `repair` field is NONE for the bench and kits under ED-493 (3), which fixes attempt 1's M-11.
One defect. AMO.EXP.0055, the Kraken Harpoon's load that version 2 adds (ED-488), sits at L147 inside A9's four-column key-load table, not in E. E's AMO.EXP table has 27 rows under the heading "(27 rows)", while B (L207), L11, the Record (L886) and the scripts line (L980) count 28 and 134. The row has all 21 cells, so every field resolves and K1 is met in substance. But D defines "Row" as E's table, and in a rendered view the line shows four cells under A9's key-load header and drops the rest. Sorted Minor (M-1): moving one line changes no gate's design.

### Criterion (2)
Met: yes
> E: gates/gate-26_ammunition_handloading.md L216: "Every AMO token in Gates 13 to 24 has a row or a reason"
> E: gates/gate-26_ammunition_handloading.md L207: "rocket; guided missile; launcher grenade; recoilless round; mortar bomb"
> E: 04_decisions_log.md L522: "Each weapon has a load at or before its own door."
> E: gates/gate-14_bows_thrown_blackpowder.md L154: "Lobs one shell (Gate 26 AMO row); arc, no direct fire"
> E: gates/gate-26_ammunition_handloading.md L356: "| AMO.BOW.0061 | Hand-mortar shells, 4 | BP |"
K2 (coverage complete against the gate's own list). I ran my own coverage script over the 491 WPN rows of Gates 13 to 22. Every inline AMO token resolves to rows whose `applies_to` names that weapon, and no `applies_to` ID is missing from its gate. Every uncovered weapon fires nothing or is reasoned: Gate 13's melee; Gate 14's thrown and curio rows and the issued musket 0088 (Gate 71); Gate 18's sealed tube 0002, grenades and mines 0051 to 0065, charges 0071 to 0077, mounts, pods, and the RF rack-fill rows, which are Gate 18's own WPN rows (ED-377); Gate 19's contact, spray, tool and prop rows; Gate 21's key and recharge rows; and Gate 22's tokenless legends plus LEG.0014's NONE.
Attempt 1's R-1 is fixed. The five Gate 22 tokens are named in `applies_to`:
- 0011 and 0012 are fed by HGN.0001 to 0003.
- 0013 is fed by RFL.0021 to 0023, 0025, 0026, 0051 and 0052.
- 0022 is fed by the new EXP.0055.
- 0032 is fed by BOW.0061 (ED-489, XC-21).
The roadmap's deliverable is all present:
- ammunition per family (10 of 10 families, each with rows);
- silver buckshot (SPL.0001);
- venom (SPL.0002);
- the GDD's depleted-uranium belts (HVY.0072);
- the bench and kits (CMP.0001 to 0006; A4 to A8);
- weight and carrying (A2, A3, and every row's carry and weight cell).
B (L226 to L232) names six unowned types for Gate 28.
Door coverage (A12, ED-486). I listed every load's door and compared it with the weapon gates' field maps. Gates 15 to 19 match, including Gate 17's belts and heavy rounds and Gate 18's ordnance. The weapons of Gates 20 and 21 have Found, calibration or won doors (ED-400, ED-413), which A12 does not compare with their loads' web-with-a-base door (O-6). Gate 14 has one gap. The hand mortar WPN.BOW.0073 is an ST row, so it opens D1 at Stranger under Gate 14's field map (L74), and nothing in its notes overrides that. Its only load is BOW.0061, which opens D1 at Regular. The Vespers Mortar (LEG.0032), read to that row by ED-489, has no other load either. F5 (L609) checked only Gates 17 to 19 by hand, so it missed this. Minor (M-2): the governing rule (A12, ED-486) is already right, and the fix is one cell. Small omissions are in M-9 (SB-007's vest) and O-1 (silver for other families).

### Criterion (3)
Met: yes
> E: gates/gate-26_ammunition_handloading.md L541: "Per round, every F089 load row is inside $1 to $500."
> E: gates/gate-26_ammunition_handloading.md L112: "a Lean moves no rating and no card number"
> E: gates/gate-06_stats_kit_rating.md L385: "| Keys (C.14) | No points; required for one boss |"
K3 (inside Gate 6's ranges, and a meaningful choice at each band).
Ranges:
- Every row is G0/0 with tier NONE and no spread. No load fills a Gate 6 slot (A13).
- Keys carry no points (Gate 6 G; ED-213).
- Consumables are replaced (Gate 6 E).
- Hot's ×1.5 wear is capped at Gate 6 G's +50% edge even when it stacks with SB-072's issued wear or a D recipe's misfires (A5, L110).
- In any game Gate 6 grades, all card effects and every Lean are off (A13, ED-490, ED-491), so no grade gains a point. Attempt 1's R-2 is fixed.
My own price script found:
- band counts A1 53, A2 38, A3 7, A4 4, A5 20, A6 4, A0 2, KEY 3, RIG 3 (134 in all), with every price inside its band;
- no two rows of E share a price;
- no E price is held by a priced row of Gates 13 to 24, except Gate 18's own figures for these heads and Gate 19's band text ($8,000, $30,000), as F5 says.
Sample checked by hand:
- Heavy handgun: HGN.0001 ball $50 is the baseline, 0002 hollow-point $81 is hit +1 and cover −1, and 0003 subsonic $93 is one noise step quieter with −20% range.
- Full-power rifle: RFL.0021 ball $49; 0022 soft-point $63 (hit +1, pen −1); 0024 tracer $66 (faster burst correction, but shows the shooter at 300 m); 0023 match $77 (group −20%, a door later); 0025 AP $139 (pen +1, web only, illegal); 0026 incendiary $161 (Fire, illegal).
- Shells: HVY.0001 to 0008 each pay a stated cost in cone, range, door, legality or lethality.
No row is better than another at the same price, and every dearer step pays something. In the open world, store box against recipe is a real choice (F2, L577).
Two balance notes are Minor. In graded games Thrift is the only Lean worth taking (M-6). In the Death Race the dense-core fill is the plain fill at a higher price until Gate 66 rules (M-7).

### Criterion (4)
Met: yes
> E: gates/gate-26_ammunition_handloading.md L906: "Every load is named by kind and era (service handgun round, full-power rifle round, rock-salt shells, dense-core rig fill)."
> E: gates/gate-26_ammunition_handloading.md L698: "sells the bench and kits. He is sixties, a former foundry tallyman"
K4 (every name passes Gate 3). I read all 134 row names. Each is a kind, as Gate 3 A2 asks for weapons ("Named by kind ... or by an in-world maker"):
- no real calibre designation ("30 mm" and "four-bore" are generic bores);
- no brand, model or box livery.
The makers are Gate 23's passed houses and are not new here. I searched "Krasny Kuznets" anyway and found no arms maker of that name. The one new person, Orrin Tullock, matches no real person or brand that I could find, and his three lines are fresh, not catchphrases (D-70, D-71). PRO.0001's art brief now uses Gate 20's category word "rocket-bullet" and names no product, so attempt 1's R-3 is fixed. I weighed one name, "Pepper balls" (LSL.0002). PepperBall is a registered mark, but this is the lowercase kind, which is the token of passed Gate 19's sub-family, and Gate 19's critic weighed it the same way. I do not believe it is the mark (O-3). I found no name that I believe is a real trademark, model name, catchphrase or franchise look.

### Criterion (5)
Met: yes
> E: 01_roadmap.md L58: "(S1) the spec meets the Gate 2 template in full"
> E: gates/gate-26_ammunition_handloading.md L625: "Echoed: physical boxes, a needle gauge, a labelled recipe."
S1 (the Gate 2 template in full). Section G holds all 29 template fields in order (L617 to L770), each with content: the feel reference (field 5), minute one, hour ten, hour fifty with an outcome measure and a summed skill edge, progression, customization, stakes, money, people, broadcast (none, reasoned), multiplayer, links, limits, no chores, and both walkthroughs. A1 to A13 hold the spec, and C holds the per-family handling. Gaps sorted Minor: the two hour-ten accounts disagree (M-4); fields 21 and 22 cite Gate 9 for a Locker that is Gate 27's, and the links table has no row for it (M-3); the shipment contracts' gate is not named (M-10).

### Criterion (6)
Met: yes
> E: gates/gate-26_ammunition_handloading.md L78: "So a rifle's ready load (one 30-round magazine and three reloads, 120 rounds, about 3.6 kg) costs nothing."
> E: gates/gate-26_ammunition_handloading.md L44: "Alert radius one step smaller on Gate 24 A1's radii (Silent 0, Low 20, Loud 120, Very loud 300 m)"
S2 (precise enough to build and tune). Rules come as numbers: the ready load and its weight, reload +2 s from the backpack and +3 s from a duffel, a batch of 100 rounds in one unattended in-game hour, 12 recipes per bench, the dial grades A to D with their misfire chances, the bills, three jobs to a forensic link, the wear cap, rig fills as a percentage of $400k, and the key band.
I recomputed:
- A7's bills on the $118 base: $83, $142, $118, $130, $47.
- F3's rig sums ($10,470, $23,960, $10,640, $18,720): all inside Gate 18 E5's two-pod band of $10.3k to $29.2k.
- The rig fills: 1.33%, 1.465% and 2.34% of $400k, all inside ED-361's 1.3% to 3.7%.
- Field 10's dial edge: 20 rounds × 1/50 × 1.5 s = 0.6 s; the summed edge is 3.0 s.
- The carry weights against Gate 7 D1 (about 30 g a full-power round, so 300 rounds needs a duffel).
- Attempt 1's M-1 to M-15: each is fixed where the Version 2 table says.
Imprecisions (Minor or Optional):
- `noise_step` "one step" against Gate 24's ±15% Noise step, and how it stacks (M-8).
- F3 states the dense-core gain without A13's caveat (M-7).
- "Its sub-family's plain load" is undefined for sub-families that have no plain row (O-2).
- Gate 18's XQ-82 wording was copied with a referent that now points at the wrong gate (M-11).

### Criterion (7)
Met: yes
> E: gates/gate-26_ammunition_handloading.md L927: "XG-137 (field 25), GP-08 (A4 to A6, field 25) and GP-10 (A9) are covered."
S3 (owned XG rows covered and marked). Gate 12 C names Gate 26 in XG-087 (trunk inventory 7 and 26) and XG-137 (no chores, at every gate). Both are covered: A2 and every row's carry cell cover XG-087, and field 25 covers XG-137. Gate 12 G's GP-08 (handloading that earns its place) and GP-10 (boss keys) are covered in A4 to A6, field 25 and A9. Section L asks for the marks to be entered at logging, as the program has done before (ED-285's pattern: this gate edits no other file).

### Criterion (8)
Met: yes
> E: gates/gate-26_ammunition_handloading.md L755: "A new player's first fifteen minutes."
> E: gates/gate-26_ammunition_handloading.md L766: "Friend of the House with Copperbend. At base, the player saves a Hot hollow-point recipe"
S4 (paper walkthrough). Field 28 has eight timed steps from 0:00 to 15:00:
- buying the $50 box and putting it in a pocket;
- the $81 hollow-point choice, with the box going in the backpack;
- the load wheel;
- a car door the hollow-point cannot beat;
- the backpack's +2 s reload;
- the counter's line on AP (web route and frisk cost);
- a forensics poster.
Field 29 has five expert steps:
- a Hot-over-Long recipe chosen for a bank job;
- batches running while the player cases the bank, and a Soft recipe re-saved before its third job;
- ready-load planning;
- a frisk point, with the AP in the trunk;
- the Back Nine silver run under the full moon.
Every layer is shown in play.

### C0 (a)
Met: yes
> E: gates/gate-26_ammunition_handloading.md L646: "Working figure: 14.0 s for the pistol-calibre carbine (WPN.RFL.0072, range 100 m) on plain service ball (HGN.0011) at a skilled average."
> E: gates/gate-26_ammunition_handloading.md L253: "AP (HGN.0015, web) for a car-door job"
> E: gates/gate-26_ammunition_handloading.md L644: "the AP rounds they want are web-only and illegal at a frisk"
Depth (R-4). Each layer is concrete:
- Minute one: the $50 box and the $81 choice.
- Hour ten: two loads for one gun, and the 2 s backpack cost.
- Hour fifty: seconds per armoured plate run, with each skill's edge in seconds.
- Customization: Leans, recipes and labels.
- Stakes: misfires, forensic links, confiscation at a frisk, boxes lost with a bag, and rig fills lost if the rig is cubed without hull cover.
- Money: the bands, the $4,850 bench, and the bills.
- Links: field 22.
- Era 1: ordinary bought ammunition only.
One inconsistency. C's hour ten (L253) has the player using web AP, but field 9 (L644) says AP is web-only and the player is still saving for a first base, which web delivery needs (M-4).

### C0 (b)
Met: yes
> E: gates/gate-26_ammunition_handloading.md L806: "Every rack of Homing Hellfires, Ricochet Bombs, Remote C4"
> E: sources/gdd/appendix_c_rough_concepts_v2_12.md L667: "talon gauntlets, Albino Gator Boots, the Vampire Wingsuit, venom melee coating"
> E: gates/gate-26_ammunition_handloading.md L150: "the clubhouse silver is the only raw silver, and the Lodge sells finished loads made from it"
Canon. I checked the GDD PDF (pdftotext) myself:
- Silver buckshot is in the Poacher's stock. SPL.0001 is sold at the Lodge against a Sign (ED-367, ED-370, ED-374), or made through MI-052's run, under XC-10's working reading.
- The Toads' venom is kept through SB-014's Brood (SPL.0002). The GDD's "venom melee coating" for blades, which Appendix C L667 keeps as written, is a different item and is handed to Gates 28 and 49 (A10, B). That is reasoned, not dropped.
- Section 8's depleted-uranium belts become HVY.0072: cash upfront, racked at the rig's base, with the crane crates left to Gate 66 (ED-361).
Readings that touch passed gates are logged: XC-18 (F089's saving), XC-20 (Gate 7 D1), XC-21 (Gate 22's Vespers Mortar token), XC-22 (SB-071 critic A's Handling). I found no contradiction with Rachel's rulings or with an adopted MI idea. Gate 24 (not passed): the radii and plate run that A1 and field 10 cite match Gate 24 v2's A1 today.

### C0 (c)
Met: yes
> E: gates/gate-26_ammunition_handloading.md L803: "Explosive harpoon heads (EXP.0053, 0054) and silver (SPL.0001) are rows."
> E: gates/gate-26_ammunition_handloading.md L157: "The GDD's venom (Section 6; SB-007's"
> E: sources/story/story_plan_doc/doc04_narrative_rules.md L754: "The monster safari: the Poacher"
Era. Only ordinary bought ammunition is the story's in Era 1 (XG-092). Every other row's `era_1` is Nothing, and nothing above the 19.1 line shows in Era 1. `doc04_row` is 100 on silver and the two harpoon heads, and 121 on the dense-core fill. There is one gap. A10 (L157) calls SPL.0002 "the GDD's venom (Section 6)", which is the safari's row 100, yet its `doc04_row` is NONE, against the gate's own rule (Record C0 c: doc04_row on the GDD's named items). Minor (M-5): a tracing field that changes no design.

### C0 (d)
Met: yes
> E: gates/gate-04_economy_model.md L352: "| F089 | SB-007 | Store ammo | $1 to $500 | per round; own components save 60% |"
> E: gates/gate-26_ammunition_handloading.md L582: "The plain heavy fill ($5,320) has no gain."
> E: gates/gate-26_ammunition_handloading.md L543: "from $6.20 (the period kit over 100 balls) to $202.08 (the bench over a 24-arrow batch)"
Numbers, checked by my own script and by hand:
- Every F089 load row is inside $1 to $500 per round: the lowest is HGN.0001 at $1.00 and the highest is EXP.0073 at $460, as L541 says.
- The CM rows pass only under ED-493's reading (per round of the first batch), which the gate states.
- The prototype, faction and plasma loads sit in F088's $5k to $100k a load (bands A5 and A6).
- The rig fills sit in ED-361's share of J8's $400k, under F080.
- Silver at $8,340 is inside ED-387's KN2 band ($8,001 to $8,800) and does not collide with HNT.CAP.0022's $8,380.
- The A7 bills, F3's sums and the field 10 arithmetic add up (Criterion 6).
- Gate 6 G holds: no points, wear capped at +50%. The safari hunt load's 2% is marked as this gate's own reading for Gate 47.
- One price per item, with no collision.

### C0 (e)
Met: yes
> E: gates/gate-26_ammunition_handloading.md L906: "No real maker, brand, calibre designation or box livery is used"
Originality: as Criterion (4). I found no name that I believe is a real trademark, model name, catchphrase or franchise look, so nothing is Required under R-5. "Depleted uranium" stays only in the quoted GDD line and in the row's effect text, never as a name.

### C0 (f)
Met: yes
> E: gates/gate-26_ammunition_handloading.md L728: "Minors: no minor is shown, harmed or employed in any rule, row or line here."
> E: gates/gate-26_ammunition_handloading.md L625: "Not echoed: any real reloading procedure, figure or tool"
Limits (R-8). The gate shows no minors and no Troop 66 load or arm, and it does not touch Stein Island. It adds no new real-person parody: Bates Defense is Gate 23's, unchanged, and Gate 3 A3 keeps Bates as a story name. Nothing sci-fi shows in Era 1, and the voice is dry. Handloading is abstracted as a dial with three tells, holds, times and bills. I read A4 to A8, the six CM rows, the components cells and the art briefs, and found no real reloading procedure, recipe, quantity or tool.

### C0 (g)
Met: yes
> E: working/sandbox_idea_ledger.md L463: "Fix: Hot's +1 Stopping costs no point and passes the grade total (Gate 6 G), so add -1 Handling"
> E: gates/gate-26_ammunition_handloading.md L110: "Wear cap (SB-072 critics B and C's Fix; ED-491)."
> E: sources/gdd/appendix_d_era2_sandbox_content_v1.md L220: "Ammo lives in a backpack, a vest, a trunk and a base magazine room."
Ideas. By the ledger index, the adopted ideas whose landing gates include 26 are SB-007, SB-071 and SB-073. I checked with a script, including ranges, and no idea's range spans 26. All three are carried with every Fix line:
- SB-071, critic A: Hot pays −1 Handling in the open world, and the pressure signs survive as the gauge's three tells (A6).
- SB-071, critics B and C: one dial read per saved recipe (A4, A6).
- SB-072, critics B and C: the wear cap (A5).
- SB-073, critic B: silver at KN2 and the heads at the boss tier's 2% point (F3).
- SB-073, critic C: silver stays Lodge-only for handloaders (A9).
MI-052 (with critic C's Fix), MI-053 and MI-181 are carried. Declined SB-063, SB-064, SB-075 and SB-002 are considered (H).
SB-007's body is carried: thirty-plus types, weight that slows you, the bench with pressure signs, signature loads, $1 to $500 with a 60% saving, Era 2 exotics, tracer colours (to Gate 25), and shipments as contract cargo (A3). Two small parts are not: the vest gets no reading (M-9), and no gate is named to write the shipment contracts (M-10).

### C0 (h)
Met: yes
> E: gates/gate-26_ammunition_handloading.md L841: "These are logged working assumptions (no blockers; the lead may veto later)."
Proposals. XQ-103 to XQ-105 carry working assumptions, logged as ED-486, ED-482 and ED-483. The other open items are marked too: XC-10's silver reading is marked working; the makers are "for Gate 23 to confirm" (ED-486); the DOC-04 export is pending (R-9); Gate 24 is cited as in revision. Nothing that waits on Rachel, the story thread or the map thread is presented as decided.

### C0 (i)
Met: yes
> E: gates/gate-26_ammunition_handloading.md L26: "Gates 13 to 23 have all passed (Gate 18 at its post-park attempt 3, version 3, ED-456; Gate 23 at version 3, ED-487)."
> E: gates/gate-26_ammunition_handloading.md L93: "Recipes travel in the crew Locker (Gate 9)"
> E: gates/gate-15_handguns.md L220: "SB-072 Crew Locker (adopted, Gate 27)"
Stands. No row of Gates 13 to 24 moves, and every token resolves. Rulings of passed gates that the gate applies, each with a logged decision where needed:
- Gate 22's ED-418 (ED-488, ED-489, XC-21);
- Gate 6 C.6 and G in graded games (ED-490, ED-491);
- Gate 7 D1's invitation to refine weapon slots (XC-20);
- Gate 4's rows as written;
- Gate 10's serial blocks and E rules (ED-493);
- Gate 18's ED-361, ED-375 and ED-377.
Two cross-references are wrong but change no rule of the gates they name. Gate 9 has no Locker (a search finds none); SB-072's Crew Locker is adopted for Gate 27 (M-3). A11 copies Gate 18's XQ-82 answer, "this gate's OR rows", which in Gate 18 means Gate 18's grenades, mines, charges and single-use tubes (Gate 18 L219) but here reads as Gate 26's OR loads (M-11). Gate 24, not passed, risks a clash only on the noise step (M-8).

### C0 (j)
Met: n/a
> E: gates/gate-26_ammunition_handloading.md L704: "None: ammunition is not a competition (C0 j)."
Not applicable. No reference Rachel named under R-5 covers ammunition or a bench, and the gate adds no competition. Its rule for loads inside Gate 6's graded games adds no broadcast moment, and the Death Race's broadcast is Gate 66's. Field 5 still states a feel reference.

### C0 (k)
Met: n/a
> E: gates/gate-26_ammunition_handloading.md L729: "Troop 66: their arms are never offered, no row is a Troop 66 load"
Not applicable. Troop 66 appears in no game or system that this gate specifies. The gate applies Gate 10 E4: no row, no load and no arm.

### C0 (l)
Met: yes
> E: gates/gate-26_ammunition_handloading.md L741: "Handloading earns its place by its payoff (Leans the store cannot sell) and is never required"
> E: gates/gate-26_ammunition_handloading.md L94: "the player leaves and does anything else (no chore, XG-137)"
No chores:
- Batches run unattended for an in-game hour.
- The dial is read once per recipe, as SB-071 critics B and C asked.
- Components are billed, never stocked.
- The bench and kits never wear, and `upkeep` is NONE.
- Boxes go to the magazine room by themselves.
The payoff is stated: Leans the store cannot sell, F089's saving, and forensic play with signature loads. Handloading is never required, because every weapon has a store load. The one exception, the hand mortar between Stranger and Regular, is M-2's door slip, not a chore.

### Required corrections
None. No finding contradicts canon, Rachel's rulings, the map program or a passed gate, and none is a fault that a later gate would build on differently. Each finding below is a misplaced line, a door cell, a cross-reference, a tracing field or a missing caveat, against rules the gate already states correctly.

### Minor findings
- M-1 (K1, K2; A9, E). The full row AMO.EXP.0055 (ED-488) is at L147 inside A9's key-load table (header L142: Row, Boss kind, Where, Price), not in E. E's AMO.EXP heading (L428) says 27 rows; B (L207), L11 and the Record say 28 and 134. Rendered, the line shows as a bogus fourth key row and loses 17 cells. Fix: move it to E's AMO.EXP table in serial order (after EXP.0054), make the heading say 28 rows, and leave only the three key rows in A9.
- M-2 (A12, ED-486, F5). The hand mortar WPN.BOW.0073 (Gate 14, ST, D1 at Stranger) and the Vespers Mortar LEG.0032 (ED-489) fire only AMO.BOW.0061, which opens D1 at Regular (L356). That breaks "each weapon has at least one load at or before its own door". F5 checked only Gates 17 to 19 by hand. Fix: open BOW.0061 at Stranger, or give an earlier shell, and extend F5's door check to Gates 14 to 16 and 19 to 22. Among rank doors I found no other gap.
- M-3 (A4 L93, A8 L138, field 21 L706, M L878; field 22). Recipes "travel in the crew Locker (Gate 9)", but Gate 9 has no Locker. The Crew Locker is SB-072, adopted for Gate 27 (Gate 15 L220), and field 22 has no row for it. Fix: cite SB-072 and Gate 27, and add a links row and an L ask: the Crew Locker holds and copies saved recipes, and Gate 27 writes that side.
- M-4 (C0 a; C L253 against field 9 L644). C's hour ten has the player using web AP (HGN.0015). Field 9's hour ten says AP is web-only and the player has no base yet. Fix: make them agree (C could swap in the frangible or subsonic round).
- M-5 (C0 c; A10 L157, E L507). SPL.0002 is "the GDD's venom (Section 6)" but carries `doc04_row` NONE. The gate's own rule puts the row on the GDD's named items, and Section 6 is row 100. Fix: give it 100.
- M-6 (K3; A5 L112, A13 L193). In a Gate 6 graded game a recipe keeps its bill and loses every card number. So a grade A Thrift recipe fires as the store load at 40% of the bill, every other Lean pays more for nothing, and the bench cuts the safari hunt load's 2% consumable cost by 60%. This is not same-price dominance, but in graded games the Lean choice collapses to Thrift. Fix: say this is intended (F089's saving) and log it for Gate 47, or bill a recipe in a graded game as its store load.
- M-7 (F3 L582; HVY.0072). F3 says the dense-core fill gains `pen +2` and pays $4,040 more an event. A13 (L192) turns that gain off in the Death Race until Gate 66 rules, and rig fills have no other use. Until then HVY.0072 is the plain fill at $4,040 more. Fix: add A13's caveat to F3 and to the row's `trade_off`.
- M-8 (S2; A1 L44, HGN.0003, HGN.0013 and the other subsonic rows). `noise_step −1` is "one step smaller on Gate 24 A1's radii". But Gate 24 A1 (in review) defines a Noise step as ±15% of the radius and its suppressor as "one step". The gate does not say whether a step means the next radius down (Loud 120 m to Low 20 m) or −15%, or how it stacks with Soft's −25% and a suppressor. Fix: state the reading and the stacking order, or hand the stack to Gate 27 or 45 in L.
- M-9 (C0 g; SB-007 at Appendix D L220). "Ammo lives in a backpack, a vest, a trunk and a base magazine room". A2 reads every place except the vest. Fix: read the vest (for example as Gate 7 D1's belt places, or pouches on worn armour owned by another gate), or record why it is not a place.
- M-10 (links; A3 L84). "Ammunition shipments are contract cargo (SB-007, C.12)". Gate 92 is named for cargo values, but no gate is named to write the shipment contracts, and field 22 has no row. Fix: name the contracts gate in field 22 and L.
- M-11 (A11 L180; ED-493 (5)). Gate 18's XQ-82 answer is copied as "AMO.EXP rounds and this gate's OR rows". In Gate 18 those are its single-use ordnance (grenades, mines, charges, tubes; Gate 18 L219), but in Gate 26 the words read as Gate 26's OR loads. Fix: write "Gate 18's OR rows".

### Optional
- O-1 (K2). Silver rounds for handguns and rifles (the urban-legend silver bullet) are neither rows nor in B's list for Gate 28. Name them for Gate 28, or reason them out under ED-367 (one key per boss kind) and ED-354.
- O-2 (A13 L192). "Its sub-family's plain load" has no row for sub-families without a plain load (for example big-bore handgun HGN.0031, 0032). Define it, for example as the sub-family's cheapest row.
- O-3 (K4). Record the "pepper balls" screen in K4, as Gate 19's critic asked of Gate 19: PepperBall is a registered mark, and the lowercase kind is Gate 19's sub-family token.
- O-4 (Version 2 table, attempt 1 O-3). The Gate 23 v3 recheck is listed as an ask, but Gate 23 v3 has passed. My check of E's makers and counters against Gate 23 D10 found them consistent, so the check can be recorded as done.
- O-5 (C0 c). SPL.0001 could carry `doc04_row` 105 beside 100, because the Wolfman is one of row 105's bonus horrors.
- O-6 (A12, F5). A12 compares rank doors only. Gate 20 and 21 weapons are Found, calibrated or won (ED-400, ED-413), and their loads are web orders that need a base. State whether a found weapon arrives with its loaded fill (A3) or whether a base always comes first.

### Earlier passed gates still stand
- Gate 2: the template is used in full. Gate 2 D field 15's "Gate 26's black-powder loads" is answered by HGN.0061. Stands.
- Gate 3: names by kind, and makers are Gate 23's houses (A2). Stands.
- Gate 4: F003, F004, F070, F080, F088, F089 and J8 are used as written, and F089's 60% is read through XC-18. No row changes. Stands.
- Gate 5: T5 ranks as doors, and G's hours as cited. Stands.
- Gate 6: C.6 (the plain-load rule, ED-491), D.2, D.7 (keys), E (ammunition replaced; the bench's no-wear rule, ED-493, sits outside E's point-based wear) and G (no points; +50% wear cap). Stands.
- Gate 7: D1's places, with the ready load read as a refinement D1 invites (L340), logged as XC-20. Stands.
- Gate 8: XG-042, XG-063, XG-092 and XG-093 doors and eras are applied. Stands.
- Gate 9: trades and invaders are cited unchanged. The Locker citation is wrong (M-3) but changes nothing in Gate 9. Stands.
- Gate 10: the schema, A2's filing, E1 to E4, and the serial block (ED-493). Stands.
- Gate 11: cited for rumours only. Unchanged.
- Gate 12: C's XG rows and G's GP rows are carried, and the marks are asked for in L. Stands.
- Gates 13 to 22: no row moves and all tokens resolve. Applied as written: Gate 13 ED-316; Gate 16 ED-335 and ED-343; Gate 17 ED-353, ED-354, ED-367 and ED-368; Gate 18 ED-359, ED-361, ED-362, ED-374, ED-375, ED-377 and E5; Gate 19 E6, ED-386, ED-387 and ED-389; Gate 20 E6 and ED-401; Gate 21 E6 and ED-406; Gate 22 ED-418 (through ED-488 and ED-489). Gate 14's hand mortar row stands as written; its load's door is this gate's slip (M-2). Stand.
- Gate 23 (v3): makers, the D10 counters and the D7 frisks are used as written. Stands.
- Gate 24 (not passed, not judged): cited by section, and the cited text matches v2 today. Clash risk only on the noise step (M-8).

### What I read
- The brief, `P/00_program.md` (sections 2, 3 and 7, including R-4, R-5, R-8, R-10 and step 5's sorting), `P/01_roadmap.md` (C0, Spec gates, Catalogue gates, Phase 2 preamble, entries 25 to 27) and `P/PATHS_IN_THIS_REPO.md`.
- The whole of `P/gates/gate-26_ammunition_handloading.md` (1,009 lines), confirmed identical at d9a0efc with git diff.
- `P/reviews/gate-26/findings_a1.md`, and the Version 2 changes table against each finding.
- Gate 10 (A1, A2, B2 to B4, C, D, E1 to E4), Gate 6 (C.6, D.2, D.7, E, G), Gate 4 (F003, F004, F070, F080, F088, F089), Gate 7 D1, Gate 8's XG rows, Gate 9 (searched for a Locker), Gate 12 C, Gate 2 field 15, Gate 3 A2.
- Gates 14 to 22: calibre maps, field maps, doors and every WPN row, by script. Gate 17 (ED-353, ED-354, ED-367, ED-368, doors). Gate 18 (calibre map, E5, ED-361, ED-362, ED-374, ED-375, ED-377, XQ-82, OR class). Gate 19 (ED-386, ED-387, pepper-ball naming). Gate 22 (legend tokens, ED-418). Gate 23 (D10 counters, D7). Gate 16 (ED-336). Gate 24 (A1, the MUZ part line, for clashes only).
- `P/04_decisions_log.md` (ED-475 to ED-499), `P/working/conflict_register.md` (XC-10, XC-16, XC-18 to XC-24), `P/working/sandbox_idea_ledger.md` (the index; session 2 retry votes for SB-071 to SB-073; declined ideas), and `P/gates/cross_system_table.md` (XL-072, XL-078).
- Sources: Appendix D (SB-007, L215 to L229), Appendix C (L641, L647, L667), DOC-04 19.4 rows 77, 100, 105, 121, 122 and 136, the GDD PDF via pdftotext (Sections 6 and 8, the Poacher's stock, the Toads, the bonus horrors, the Death Race racks), and the map idea ledger (no MI names sandbox Gate 26).
- My own scripts in /tmp (outside the repo): the row parser (134 rows, 21 cells, families and classes), the price and band check with the collision scan over Gates 13 to 24, AMO token coverage over 491 WPN rows, and the door comparison. I also recomputed A7, F3, field 10 and the carry weights by hand, and ran web searches on the new names (Orrin Tullock, Krasny Kuznets).
- The checker `P/tools/check_gates.py`, to match the report's shape.

Verdict: PASS
Required: none.
M-1: AMO.EXP.0055 sits in A9's key-load table (L147), not in E; E's EXP heading says 27 rows. Move it to E and fix the heading.
M-2: The hand mortar (BOW.0073, Stranger) and the Vespers Mortar have only BOW.0061, which opens at Regular. Open it at Stranger and extend F5's door check to Gates 14 to 16 and 19 to 22.
M-3: The crew Locker is cited to Gate 9, which has none (SB-072, Gate 27). Fix the citation and add a field 22 links row and an L ask.
M-4: C's hour ten uses web AP; field 9's hour ten has no base yet. Make them agree.
M-5: SPL.0002 (the GDD's venom, Section 6) has doc04_row NONE. Give it 100.
M-6: In graded games Thrift keeps its 40% bill and loses its cost, so the Lean choice collapses to Thrift. State it as intended for Gate 47, or bill recipes there as store loads.
M-7: F3 states the dense-core pen +2 without A13's caveat (off in the Death Race until Gate 66 rules). Add the caveat to F3 and the row.
M-8: Say whether noise_step's "one step" is the next radius down or Gate 24's 15% step, and how it stacks with Soft and a suppressor.
M-9: SB-007's vest carry place has no reading. Read it or record why not.
M-10: Name the gate that writes ammunition shipment contracts (A3) in field 22 and L.
M-11: A11's copy of XQ-82 says "this gate's OR rows". Write "Gate 18's OR rows".
