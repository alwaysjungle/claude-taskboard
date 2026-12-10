Reviewed commit: d9a0efcc10279114e3422d4b41a22b60b92a7228
Deliverable: gates/gate-24_gunsmithing_attachments.md
Critic: general-purpose subagent (Claude Code), Opus 5.5, max effort, launched 2026-12-10T16:10Z
Started: 2026-12-10T16:10Z
Finished: 2026-12-10T16:38Z
Tool calls: 103 (including this hand-off)
Verdict: PASS

### Criterion (1)
Met: yes
> E: 01_roadmap.md L60: "(K1) every row has every field of the Gate 10 schema"
> E: gates/gate-24_gunsmithing_attachments.md L734: "103 rows, 19 cells each; 15 families"
> E: gates/gate-24_gunsmithing_attachments.md L743: "A script expanded each row to 49 fields (28 B2, 17 B3, and the 4 ATT ext keys"

K1 holds. My own parse of E at the reviewed commit finds 103 ATT rows, each with all 19 cells, in 15 families (OPT 28, MUZ 11, PRX 10, STK 8, BRL 7, MAG 7, UBR 6, GRP 6, HGD 4, TRG 4, LGT 3, BWS 3, EDG 2, BAL 2, FLD 2) and six classes (ST 74, SF 10, PX 10, CX 6, FK 2, FD 1). Every id has Gate 10's ATT.FAM.nnnn form. Every price sits inside its P or G band, and every tier follows from the price under Gate 10 B3 (SF tier equals grade). No ATT row carries a PENDING token, so Gate 10's catalogue rule (no PENDING in a field the gate owns) is met. The field map (L260 onward) routes every B2 and B3 field plus the ATT `ext` keys. I did not re-run the 49-field expansion myself; every row has the 19 cells the map reads, and attempt 1 checked the map's union against Gate 10's 49 fields.

### Criterion (2)
Met: yes
> E: 01_roadmap.md L192: "The bench (SB-003): slots, every attachment type with stats and trade-offs, the test range, build sheets, NPC smiths."
> E: gates/gate-24_gunsmithing_attachments.md L10: "in 15 families: 74 street parts (ST), 10 graded safari scopes (SF), 6 contraband parts (CX)"
> E: gates/gate-24_gunsmithing_attachments.md L162: "Every Mk. I to III row can fill all its slots, so ED-395 is not narrowed for any line"

K2 holds against the gate's own list and the roadmap deliverable. The class counts in L10 and the band counts in F1 match my parse (P1 25, P2 32, P3 21, P4 4, P5 7, P6 4, G1 to G5 2 each). Every family, sub-family, melee action and row range named in an `applies_to` cell resolves to real rows: my resolver, run over all 491 WPN rows of Gates 13 to 22, left nothing unresolved. All five parts of the deliverable are present: slots (A3), every attachment type with stats and trade-offs (E, with C and D), the test range (A6), build sheets (A7) and NPC smiths (A8). Repairs (A9), patent builds (A10) and prototype parts (A11) are there too. Attempt 1's R-1 is fixed. I checked all 39 Mk. I to III rows of Gate 20 against A11: each can fill its slots with different parts (at most one housing and one jacket), and every key is real on its rows. Two coverage edges do not break K2: M-3 (two tool guns swept into the melee group) and M-7 (d) (a single-use launcher and a depth-charge mortar in the launcher group).

### Criterion (3)
Met: yes
> E: 01_roadmap.md L60: "(K3) stat values sit inside the Gate 6 model's ranges"
> E: gates/gate-06_stats_kit_rating.md L378: "So no item is strictly better than another at the same price"
> E: gates/gate-24_gunsmithing_attachments.md L474: "A script checked every pair across each shared slot, ignoring"
> E: gates/gate-24_gunsmithing_attachments.md L507: "Inside every street sub-family a dearer part never loses more maximum condition per repair (ED-369, ED-376)"

K3 holds.
- **Dominance.** My own script compared every pair inside each family and across the shared slots (Under = UBR + LGT; Head = EDG + BAL.1202), ignoring `applies_to`. No ST, CX, PX or FK part is equal or better on every key at the same or a lower price. The only hits are graded scopes of one line, which differ only by grade points, as Gate 6 intends.
- **Prices.** All 103 prices are distinct. None clashes with the 599 priced rows I found in Gates 13 to 23 and 26 (the gate's count of 598 was taken earlier; there is no clash either way).
- **Wear.** Wear sits inside Gate 6 G: 1% per fight on 85 rows, 0.5% per hunt on 10, 1.5% per fight on 6, and none on 2.
- **Durability.** No dearer street part loses more maximum condition per repair than a cheaper one in its sub-family.
- **Graded scopes.** They give 30, 60, 90, 120 and 150 points against D.7's Reach 50 and Steadiness 100. Spreads stay within half the smaller share. The dearer VR line buys zoom and durability, never points.
- **Costs.** Every street part has a stated cost.

The one void step (Heat on the water-cooled gun) is M-1. It is a dead stat on one row, not a range breach.

### Criterion (4)
Met: yes
> E: 01_roadmap.md L60: "(K4) every name passes Gate 3"
> E: gates/gate-24_gunsmithing_attachments.md L764: "Every part is named by kind and era (fibre sights, tang sight, match barrel, double-set trigger, cell housing)."
> E: gates/gate-03_originality_bible.md L63: "Use the generic word | nitrous, hook-and-loop, aramid, stun gun"

K4 holds. Attempt 1's R-2 is fixed: ATT.BWS.1001 is now the generic Low-stretch bowstring, and the old name survives only in the rename record (L694, L715, L764). I read every row name in E and every new proper name: Edmund Sallow, Rosario Quintal, Kenji Moribe, Dale Pardee, Old Man (Abel) Kessock and the Iron Cradle lockup. Part names are generic kind-and-era words, and the makers are Gate 23's houses, unchanged. I know of no real person, brand, model or franchise character behind any of these names. Kestrel, Novia and Pryce appear only in rename records. The Gate 3 screen of the new names is asked for in L.

### Criterion (5)
Met: yes
> E: 01_roadmap.md L58: "(S1) the spec meets the Gate 2 template in full"
> E: gates/gate-24_gunsmithing_attachments.md L768: "G fills fields 1 to 29; field 20 says"
> E: gates/gate-02_pillars_and_template.md L114: "A failure in minute one is visible and readable"

S1 holds. Section G has all 29 template fields in order (L513 to L602), and each is concrete.
- **Field 15 (C2.3 test).** It passes on my arithmetic. The best P2 carbine build against the bare carbine gains 1.10 + 0.55 + 0.25 + 0.25 = 2.15 s, less 0.12 s for three Weight steps, so 2.03 s. That is under the 4.0 s skill edge. The dot's 0.25 s a plate is generous to gear, so the test is conservative.
- **Field 16.** The lap loss is 75% − 40% = 35%.
- **Field 20.** It says None and gives the reason (C0 j).

The one template gap is M-8: field 8 shows no failure in minute one, which Gate 2 C1 asks for.

### Criterion (6)
Met: yes
> E: 01_roadmap.md L58: "(S2) every rule and number is stated precisely enough to build and to tune"
> E: gates/gate-24_gunsmithing_attachments.md L772: "Every rule in A has its number: step values, clamps, slot table, fit time and labour"
> E: gates/gate-24_gunsmithing_attachments.md L40: "No part carries a Heat step for a row that cannot heat (ED-495)"
> E: gates/gate-17_shotguns_mgs_snipers.md L164: "Fires only from its tripod; setting it up takes 6 s. Never overheats."
> E: gates/gate-24_gunsmithing_attachments.md L42: "and the harsh-place wear (rain, sand, sewer) at most ±50% (Gate 6 G)"

S2 holds overall. Each of these has a number a builder can use and a tuner can move:
- step values and clamps (A1)
- the slot table (A3)
- fit time and labour (A4)
- legality and fines (A5)
- range shot counts (A6)
- sheets (A7)
- smith prices and days (A8)
- repair shares and maximum losses (A9)
- schematic shares (A10)
- prototype parts by line (A11)

Each precision gap I found can be fixed with one cell or one sentence in this gate. None would make a later gate build something different (XD-06), so all are Minor:
- **M-1.** BRL.0221 and HGD.0303 carry Heat +2 onto WPN.HVY.0081, which never overheats. That breaks L40's own rule.
- **M-2 and M-3.** Some fit lists are wider than the rows' own text.
- **M-4.** Harsh-place wear is used but never defined; Gate 6 G gives only the ±50% band.
- **M-7.** A tripod fits guns that already have one, railgun shots can come out fractional, and schematic copies and papers are not settled.

### Criterion (7)
Met: yes
> E: 01_roadmap.md L58: "(S3) every XG row the gate owns (Gate 1 section B) is covered"
> E: gates/gate-12_foundations_integration.md L270: "| XG-097 | Weapon add-ons and skins | 24; 25 |"
> E: gates/gate-12_foundations_integration.md L309: "XG-137 | D-33 with D-38 and D-43: big crime-film missions, no domestic chores"
> E: gates/gate-24_gunsmithing_attachments.md L776: "XG-097 (Gate 24's part: add-ons; skins are Gate 25's), XG-137 (field 25) and GP-11 (A9) are covered."
> E: gates/gate-01_sandbox_baseline.md L64: "Gate 8's part done: the Era line (passed 8 Dec)"

S3 holds. The register gives Gate 24 two rows: XG-097 (add-ons; skins are Gate 25's) and XG-137 (no domestic chores). Every row carries XG-097 (Era 1 Nothing; Era 2 at the stores), field 25 carries XG-137, and A9 carries GP-11 (wear that matters). H records XG-097's mark as "to mark at review" (L627). A row is marked when its gate passes (Gate 8's mark on XG-004, "passed 8 Dec", is the pattern), so this mark falls due on a PASS and is not a gap.

### Criterion (8)
Met: yes
> E: 01_roadmap.md L58: "(S4) a paper walkthrough is attached"
> E: gates/gate-24_gunsmithing_attachments.md L592: "A new player's first fifteen minutes"
> E: gates/gate-24_gunsmithing_attachments.md L596: "Pardee fits the sights (15% labour, $36)"
> E: gates/gate-24_gunsmithing_attachments.md L603: "Edmund Sallow fits the $250,000 hand-lapped match barrel (two in-game days"

S4 holds.
- **Field 28** walks a new player step by step from the counter to a fitted and tested build.
- **Field 29** walks an expert's session through a smith fit, a sheet whose Smith-level kit went to a smith, the sewer job and a field kit.

Both walkthroughs show the layers in play: counter rank, fit time and labour, the range card, legality and wear. The numbers check: $36 is 15% of $240, and $948 is 15% of $6,320. The field kit's 30% cap and its cost of 1 maximum condition match A9 and SB-074's applied Fix. Attempt 1's M-11 (BRL.0232 is a two-day fit) and M-12 (the sheet's Smith-level kit goes to Pardee) are fixed here.

### C0 (a)
Met: yes
> E: gates/gate-24_gunsmithing_attachments.md L527: "The player walks up to any arms counter at Stranger."
> E: gates/gate-24_gunsmithing_attachments.md L542: "Below 30% condition a part's steps halve and the weapon's failure chance rises (Gate 6 E; GP-11)."
> E: gates/gate-24_gunsmithing_attachments.md L582: "Nothing of the Bench stands in Era 1 (XG-097)."

Depth holds. Each layer is a rule, a control or a number:
- minute one (field 8)
- hour ten (field 9)
- hour fifty (field 10)
- customization (field 12)
- stakes (field 13)
- money (field 14)
- links (field 22)
- Era 1 (field 23)

Minute one has no visible failure (M-8), but the layer is still there.

### C0 (b)
Met: yes
> E: gates/gate-24_gunsmithing_attachments.md L686: "No row of Gates 13 to 23 is changed."
> E: working/conflict_register.md L28: "| XC-24 | Gate 20's Bench parts, read line by line."
> E: gates/gate-23_arms_makers_trade.md L11: "Legal and illegal builds (SB-003's Legality, Gate 24)"

Canon holds. Every place where the gate reads a passed gate narrowly is logged:
- XC-15: F084's top against Gate 6 G.
- XC-16: the fixed-fact lists against parts and jobs that come close to magazine, noise and `modes`.
- XC-17: SB-074's routes against Gate 6 E.
- XC-23: the mortars in Gate 18 L196.
- XC-24: Gate 20's parts, line by line.

Gate 23's own scope line gives legal and illegal builds to Gate 24, so A5's fines are within its remit (see O-2). I found no contradiction of story canon or of Rachel's rulings. A1's claim that MM barrels heat misreads one Gate 17 row (the water-cooled gun), but it changes nothing in Gate 17. That is M-1.

### C0 (c)
Met: yes
> E: gates/gate-24_gunsmithing_attachments.md L792: "XG-097 on every row (Era 1 Nothing); no GDD item here has its own 19.4 row (I)"
> E: gates/gate-24_gunsmithing_attachments.md L246: "nothing (XG-097: Era 1 Nothing)"

Era holds. Every row carries XG-097 with Era 1 Nothing, and no GDD item touched here has its own 19.4 row. The prototype parts are Era 2 web goods, and nothing of the Bench stands in Era 1.

### C0 (d)
Met: yes
> E: gates/gate-04_economy_model.md L347: "| F084 | SB-003 | Gun parts, a sling to a match barrel | $200 to $250k | per part |"
> E: gates/gate-24_gunsmithing_attachments.md L459: "P1's floor is F084's $200 (SB-003's sling); P6's ceiling is F084's $250k"
> E: gates/gate-04_economy_model.md L490: "Car and gun parts you remove | 40% of the part's price"

Numbers hold.
- **Price ranges.** Every street, CX, PX and FK price sits inside F084's $200 to $250k. The graded scopes sit in their G bands, from $18,750 to $25,000 (G1) up to $3.75M to $5M (G5), as logged in XC-15.
- **Labour.** Labour is F043's 15%.
- **Resale.** A loose part resells at I1's 40%.
- **Lap loss.** I6's 25% cap gives field 16's 35% lap loss.
- **Field 11 and field 28.** The weeks in field 11 (7, 3.5 and 1.75) and the $36 and $948 in field 28 are right.

The errors in M-5 are labels, not numbers.

### C0 (e)
Met: yes
> E: gates/gate-24_gunsmithing_attachments.md L694: "screen Edmund Sallow, Rosario Quintal, Kenji Moribe, Dale Pardee, Old Man (Abel) Kessock"
> E: gates/gate-03_originality_bible.md L63: "Use the generic word | nitrous, hook-and-loop, aramid, stun gun"

Originality holds. I believe no name left in the gate is a real trademark, model name, catchphrase or franchise look. R-2's bowstring has been renamed. The art briefs describe kinds of object, not real products.

### C0 (f)
Met: yes
> E: 00_program.md L40: "No harm to minors anywhere, and nothing on Stein Island shows or implies it."
> E: gates/gate-24_gunsmithing_attachments.md L584: "Minors: no minor is shown, harmed or employed in any rule, row or line here."

R-8 holds. No minor appears, Stein Island is untouched, and there is no real-person parody (Bates Defense is Gate 23's). Nothing science-fictional appears in Era 1.

### C0 (g)
Met: yes
> E: gates/gate-01_sandbox_baseline.md L500: "| MI-132 | The Model Room | 20; 22; 24 | Adopted |"
> E: working/sandbox_idea_ledger.md L98: "| SB-074 | Last Thirty | Gate 24; Gate 27 (failure in the combat model)."
> E: gates/gate-24_gunsmithing_attachments.md L633: "no other MI idea names this gate"

Ideas hold.
- **SB ideas.** The idea index lands SB-003 (adopted) and SB-074 (split) on Gate 24. SB-003 is the gate itself. SB-074's Fix (a field kit costs at least 1 maximum condition) is carried as the FLD rows' max_cost=1.
- **Critic Fixes.** SB-066's and SB-068's critic B Fixes are carried at A6 and A5. The declined SB-063 and SB-064 are considered.
- **MI ideas.** Gate 1 E lands MI-132 (L500) and MI-133 (L501) here. A10 and OPT.0051 carry both. The map idea ledger's other mentions of Gate 24 refer to map-program gates.

The gaps in the record are M-6.

### C0 (h)
Met: yes
> E: gates/gate-24_gunsmithing_attachments.md L797: "XQ-100 to XQ-102 and SB-074's split are marked as working assumptions, not decided"
> E: gates/gate-24_gunsmithing_attachments.md L680: "Should suppressors and short barrel conversions be web-only contraband"
> E: gates/gate-24_gunsmithing_attachments.md L557: "No placement is made here."

Proposals hold. Three questions are open in CROSS_THREAD_QUESTIONS.md, each with a working assumption: XQ-100 (web-only suppressors), XQ-101 (Kessock's lockup) and XQ-102 (MI-133's finish). Field 18's places are requests to the map program, and nothing is placed.

### C0 (i)
Met: yes
> E: gates/gate-24_gunsmithing_attachments.md L162: "Every Mk. I to III row can fill all its slots, so ED-395 is not narrowed for any line"
> E: gates/gate-24_gunsmithing_attachments.md L793: "F084, F043, F001 to F005, I1, I6, I8 used as written"
> E: gates/gate-17_shotguns_mgs_snipers.md L67: "Every row takes SB-003 Bench parts (Gate 24)"

Stands holds; the section below covers each gate.
- No row of Gates 13 to 23 changes.
- Gate 17 L67 holds: the EL key rows take parts.
- Gate 18 L196 is narrowed for mortars only, and that is logged as XC-23.
- Gate 20's ED-395 is not narrowed (XC-24).
- Gate 23 is read as written; the notes to its owner are not edits (ED-499).

### C0 (j)
Met: yes
> E: gates/gate-24_gunsmithing_attachments.md L515: "You know what would be cool if building a gun felt like a racing garage"
> E: gates/gate-24_gunsmithing_attachments.md L521: "Echoed: part-by-part builds, arrows that show the direction at once"
> E: gates/gate-24_gunsmithing_attachments.md L561: "None: the Bench is not a competition (C0 j)."

Feel holds. Field 5 names the racing-garage reference and says how the Bench delivers it: part-by-part builds, and arrows that show each part's direction at once. The Bench is not a competition, so no broadcast moments are owed.

### C0 (k)
Met: yes
> E: gates/gate-24_gunsmithing_attachments.md L584: "Troop 66: no row is a Troop 66 arm, and no part is offered for one (XQ-11 working assumption held)."
> E: gates/gate-24_gunsmithing_attachments.md L800: "Troop 66: XQ-11's working assumption held; no part for a troop arm"

Troop 66 does not appear, and XQ-11's working assumption is held.

### C0 (l)
Met: yes
> E: 01_roadmap.md L46: "Nothing is domestic busywork"
> E: gates/gate-24_gunsmithing_attachments.md L586: "No cleaning, oiling or upkeep loop"

No chores holds.
- Wear is paid at a repair visit or with a field kit.
- Fitting is a 2 s hold.
- A saved sheet fits a whole build in one go.
- The range earns its place by revealing a part's numbers.

### Attempt 1 findings
All are fixed in version 2. I checked each one against the text, and the numeric ones by script.
- **R-1: fixed** (A11's table, ED-494, XC-24). All 39 Mk. I to III rows fill their slots with different parts:
  - Housings fit EM, DE, SN and AD only.
  - Jackets fit rows with heat_s only: 1313 fits CL; 1311 and 1312 fit AD, EX and the DE burning laser (0055 to 0058).
  - 1321 fits the GD carbines 0081 to 0084 only. 1322 fits EM only.
  - 1323 and 1324 fit all ten lines. 1325 fits RB, FL, SR and GD.
  - Every key is a stat its rows carry. The lowest Mk. II or III clear_s is 1.0, so 1323's 0.5 s floor holds.
- **R-2: fixed.** The row is now Low-stretch bowstring; the old name appears only in the rename record.
- **M-1: fixed** (A1 L49, ED-496).
- **M-2: fixed**, but see the new M-1.
- **M-3: fixed.** EL rows take parts, FL and NC join the launcher group, and MO is logged as XC-23.
- **M-4: fixed**, but see the new M-3.
- **M-5: fixed** (A5 L106).
- **M-6: fixed** (A3 L76).
- **M-7: fixed** for its four rows, but the same problem recurs on other rows (the new M-2).
- **M-8: fixed** (L548).
- **M-9: fixed.** OPT.0075 is now 50/100 with no lean.
- **M-10: fixed** (A12, ED-499, L; XQ-101).
- **M-11: fixed** (A8 L122 and L132; field 29).
- **M-12: fixed** (A4 L98; A7 L114; field 29).
- **O-1 to O-3: done.** O-4 is left to Gates 66 and 70, which is acceptable.

### Required corrections
None. Nothing I found would make a later gate build something different if it stayed as it is (XD-06).

### Minor findings
- **M-1. Heat steps on the water-cooled gun.**
  - The problem: BRL.0221 heavy barrel (`WPN.HVY (LM, MM)`, L374) and HGD.0303 heat shield (`WPN.HVY (LM, MM, HM)`, L381) both fit WPN.HVY.0081. Gate 17 says that gun never overheats (MM line at L53; row at L164). A1 states "No part carries a Heat step for a row that cannot heat (ED-495)" (L40), yet it lists MM as heating with no exception. On 0081 the heat shield is a pure loss (Weight −1 for a void Heat +2), and the heavy barrel's Heat +2 is void.
  - Why Minor: L40's "Acts only on a row that heats" already voids the step, and the fit list is this gate's own.
  - A fix must show: 0081 removed from both rows' `applies_to` (or an exception stated in A1 and ED-495), and A1's heating list naming that exception.
- **M-2. Fit lists wider than the rows' own text.** This is attempt 1's M-7 problem again, on rows that finding did not name.
  - (a) MAG.0906 spare cylinder (L415). Its text says "single-action and cap-and-ball revolvers only", but `WPN.BOW (CB)` also takes in the pepperbox 0093 and the percussion rifles 0094 to 0096 (Gate 14 L25; reload_s 28, 15, 16 and 15). Its reload_s=4 would cut a percussion rifle's 15 s reload to 4 s.
  - (b) STK.0606 (L397). Its text says "only on pistols with a stock lug", but `applies_to` covers all SA, SX and MP rows, and no Gate 15 row marks a lug. So A3's "pistols with a stock lug" selects nothing definite.
  - (c) OPT.0014 period tang sight (L337). Its text says "it fits only period arms", but it lists all of WPN.BOW, which includes bows and crossbows. The Period mount is not stated to act as a filter.
  - (d) MAG.0905 speed loader fits every RV row, including the loading-gate revolvers 0002 and 0012 and the fixed-cylinder 0004.
  - (e) BAL.1201 pommel counterweight fits every MEL row, including shields (guard) and wrap weapons.
  - A fix must show: each `applies_to` narrowed to the rows its text names (as version 2 did for OPT.0041, OPT.0042, OPT.0052 and GRP.0712), or the text widened to match.
- **M-3. The melee group sweeps in guns.**
  - The problem: A3's melee group (L87; ED-497) takes all of LSL TL, and GRP.0711 (`WPN.MEL; WPN.LSL (BT, SG, TL)`, L403) and BAL.1202 (`WPN.LSL (TL)`, L423) follow it. TL includes WPN.LSL.0081, the cordless nail gun, and 0082, the grapnel launcher pistol. Both are ST guns with no melee card (Gate 19 L240 and L241). GRP.0711's SG code also takes in the probe stun pistols 0002 and 0003, while A3 lists only SG 0001 and 0005. A lean notch or a disarm cut does nothing on a row with no melee card.
  - A fix must show: TL 0071 to 0079, 0091 and 0092 (and SG 0001 and 0005) listed in A3 and in both rows, and a statement of whether the two tool guns take any part.
- **M-4. Harsh-place wear is used but never defined.**
  - The problem: several places rest on "the harsh-place wear (rain, sand, sewer)": A1's Reliability row (L42), the `harsh` key (L68), BRL.0241's harsh=Sealed (L377), C's barrel line (L224) and field 29's sewer job (L605). Gate 6 G gives only the ±50% wear band, and no other gate uses the term.
  - A fix must show: a working rule (which places or weather count, and how much wear they add, inside ±50%), and the gate that will own it, named as an ask in L.
- **M-5. Three wrong labels.**
  - (a) F4's P1 line says "Wrapped suppressor: the cheapest quiet part" (L496). But BWS.1002 string dampers, at $375, carry noise_step −1 and are cheaper than MUZ.0105 at $435. L503's check states the narrower claim that is true: the lowest-priced of the five suppressors.
  - (b) F4's P5 line says fast-cycle firmware works "on the round- and block-fed lines" (L500). But PRX.1325 fits only RB, FL, SR and GD, not CL, which is fed by caseless blocks.
  - (c) C's OPT line says magnified optics are slower, by +0.06 to +0.25 s (L222). But OPT.0024 (3x) is −0.04 s, as L503 itself notes.
  - A fix must show: all three labels corrected.
- **M-6. Gaps in the record (H).**
  - (a) SB-074's own failure curve (2% at 29%, rising to 20% at 5%; ideas_session2.md L128) and its Bench overhaul (back to full, 3 to 5 maximum lost) are not recorded as replaced by Gate 6 E's curve and the rows' mlpr, or as sent to Gate 27.
  - (b) H's SB-063 line says no part has an accuracy key (L623). Yet BRL.0231 and 0232 carry group_pct, and LGT.0502 and 0503 carry hip_pct. H should either say why these are not the accuracy key the Fix ruled out, or qualify the claim.
  - (c) BWS.1001's 1.5% wear is missing from A9's wear list (L142) and from ED-465.
  - A fix must show: each of the three recorded.
- **M-7. Small gaps in buildability (S2).**
  - (a) UBR.0404 heavy tripod (L386) fits LM, MM and HM. That includes rows that already fire only from their own tripod or carriage: HVY.0081 (6 s set-up), 0092 (7 s) and 0091 (on a carriage). The part's deploy_s 3 and its range +10% are undefined on those rows.
  - (b) Housings 1301 and 1302 fit EM, whose railgun has shots=3. So cell_pct +50% or −20% gives fractional shots, and there is no rounding rule.
  - (c) A10 does not say whether a schematic builds one weapon or any number, or whether the built weapon is papered (Gate 23 D7 confiscates unpapered arms).
  - (d) The launcher group's RL code takes in WPN.EXP.0002 (class OR, single use, no reload_s), which is outside the "ST, KY and VW" of Gate 18 L196. VW 0113, a depth-charge mortar, gets dot sights, though A3 excludes MO mortars because they fire indirectly (L90).
  - A fix must show: each settled with one sentence or a narrowed `applies_to`.
- **M-8. Minute one shows no failure.**
  - The problem: field 8 (L527) gives what is seen and heard, a line and a first action, but no failure. Gate 2 C1 asks for one (gate-02 L114).
  - A fix must show: a failure added, for example what the player sees when a part does not fit the weapon in hand, or the range card's ?? before the first lane.

### Optional
- **O-1.** The smiths' lines in field 17 are dry. They could carry more of the cast's voice (story D-70 and D-71).
- **O-2.** A5 and field 13 fine a build that holds a web part 20% (L106, L542). That reads Gate 23 D7's contraband line (L375) onto parts, while D7's own illegal-build line says 10% (L373). Gate 23 L11 makes legal and illegal builds Gate 24's to decide, so this stands. But ED-462 and the ED-499 notes to Gate 23's owner could state the reading, so that Gates 43, 45 and 46, which use D7's table, read the same figure.
- **O-3.** A note for Gate 10's owner: A3's SAF row lists kit in HNT, WPN and CHR, but not ATT, though the graded safari scopes are ATT rows.

### Earlier passed gates still stand
- **Gates 2 to 12.** The parts this gate uses are used as written and still stand:
  - Gate 2's template and C1 and C2.
  - Gate 3's naming rules.
  - Gate 4's F084, F043, F001 to F005, I1, I6 and I8.
  - Gate 6 B, D.7, E and G, with XC-15 and XC-17 logged.
  - Gate 7 D1's carry places.
  - Gate 10 A and B. The asks to its owner are logged in L.
  - Gate 12's register.

  Gates 5, 8, 9 and 11 are cited for ranks, bench sizes, papers between worlds and rumours. I did not re-read them.
- **Gate 13** stands. The lean notch stays inside L23's half share (ED-496).
- **Gates 14, 15 and 16** stand. No row changes; M-2 is about this gate's fit lists, not their rows.
- **Gate 17** stands. L67 holds; see M-1.
- **Gate 18** stands. L196 is narrowed for mortars only, logged as XC-23; see M-7 (d).
- **Gate 19** stands; see M-3.
- **Gate 20** stands. R-1 is fixed, ED-395 is not narrowed, and XC-24 is logged.
- **Gates 21 and 22** stand. Faction arms and legends take no Bench slot (ED-407, ED-417).
- **Gate 23** stands. Its makers, counters, D6 and D7 are used as written, and the notes to its owner are not edits (ED-499).
- **Gate 26** (under review, not judged) is consistent: its AMO.PRO loads match L's ask, and no price clashes.

### What I read
- **The brief and its rules.** brief_a2.md, findings_a1.md (in full) and tools/check_gates.py.
- **The program and the roadmap.** 00_program.md sections 2, 3 and 7. From 01_roadmap.md: C0, the Spec and Catalogue acceptance paragraphs, and Phase 2 entries 13 to 28.
- **The deliverable.** The Gate 24 deliverable, all 824 lines.
- **Phase 1 gates:**
  - Gate 1: E rows 500 and 501, B rows XG-004, XG-087 and XG-097.
  - Gate 2: the template fields 1 to 29, C1 and C2.
  - Gate 3: A2's common-word row.
  - Gate 4: F001 to F005, F043, F080, F081, F084, F088, I1's parts row and I6.
  - Gate 6: B, D.7, D.9, E and G.
  - Gate 7: D1.
  - Gate 10: A1 to A3 and B1 to B4.
  - Gate 12: the XG register rows for Gate 24.
- **Phase 2 gates:**
  - Gate 13: L20 to L26, the row formats and actions.
  - Gate 14: A, the sub-family codes, and rows 0051 to 0066 and 0081 to 0102.
  - Gates 15 and 16: the rows and actions.
  - Gate 17: the B lines for LM, MM and HM, L67 and L68, and the MG and EL rows.
  - Gate 18: the rows and classes, L196 and L220.
  - Gate 19: the LSL rows, including SG and TL.
  - Gate 20: B, the Mk. table and all 52 PRO rows.
  - Gates 21 and 22: the row headers.
  - Gate 23: A, D1 to D3, D6, D7 and D10.
  - Gate 26: the AMO.PRO rows, for the clash check only.
- **The decisions log (04_decisions_log.md):** ED-124, 212, 222, 292, 299, 316, 323, 336, 341, 360, 366, 368, 369, 372, 376, 395, 398, 401, 407, 417, 450 to 468 and 494 to 499.
- **The registers:**
  - The conflict register: XC-15 to 17, 23 and 24.
  - CROSS_THREAD_QUESTIONS.md: XQ-65 and XQ-100 to 103.
- **The idea records:**
  - The sandbox idea ledger: the index, SB-003's votes, and the retry votes for SB-063, 064, 066, 068 and 074.
  - ideas_session2.md: SB-066 and SB-074.
  - Appendix D: SB-003.
  - The map idea ledger: MI-132 to MI-134, and every Sandbox Gate 24 landing.
- **Scripts.** My own scripts, outside the repo and read-only on it:
  - They parsed all 103 Gate 24 rows and all 491 WPN rows of Gates 13 to 22.
  - They resolved every `applies_to` code.
  - They checked bands, tiers and price clashes against 599 priced rows.
  - They ran the pairwise dominance check, the mlpr order and wear values, and A11's slot filling for all 39 Mk. I to III rows.
  - Before handing back, they confirmed all 59 evidence quotes in this report with the checker's own rule (within 5 lines, whitespace-normalised, at the reviewed commit). None failed.
- **Not read.** I did not open the GDD PDF, PATHS_IN_THIS_REPO.md, Gates 5, 8, 9 and 11, or P/working/held_reviews/. Nothing was edited or committed.

Verdict: PASS
M-1. Remove WPN.HVY.0081 (never overheats) from BRL.0221's and HGD.0303's applies_to, or state the exception in A1 and ED-495.
M-2. Narrow applies_to to the row text: MAG.0906 (CB takes in the pepperbox and percussion rifles), STK.0606 (stock lug undefined), OPT.0014 (all BOW), MAG.0905 (loading-gate revolvers), BAL.1201 (shields and wraps).
M-3. The melee group's LSL TL (and GRP.0711's SG) takes in the nail gun 0081, the grapnel pistol 0082 and the probe stun pistols; list the melee rows.
M-4. Define harsh-place wear (where and how much, inside ±50%) and name its owner; BRL.0241's harsh=Sealed rests on it.
M-5. Fix three labels: F4 P1 cheapest quiet part (BWS.1002 is cheaper), F4 P5 fast-cycle lines (not CL), C's OPT range (OPT.0024 is −0.04 s).
M-6. Record SB-074's replaced curve and overhaul, qualify H's no-accuracy-key claim (group_pct, hip_pct), and add BWS.1001's 1.5% wear to A9 and ED-465.
M-7. Settle the heavy tripod on guns that have their own tripod or carriage, railgun fractional shots, schematic copies and papers, and EXP.0002 and VW 0113 in the launcher group.
M-8. Add a visible, readable failure to minute one (Gate 2 C1).
