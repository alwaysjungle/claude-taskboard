Reviewed commit: 8bdd5c522583890d68461f790bf8a7f8e4d54631
Deliverable: gates/gate-24_gunsmithing_attachments.md
Critic: general-purpose subagent (Claude Code), Opus 5.5, max effort, launched 2026-12-10T15:25Z
Started: 2026-12-10T15:25Z
Finished: 2026-12-10T15:53Z
Tool calls: 127
Verdict: REVISE

### Criterion (1)
Met: yes
> E: gates/gate-24_gunsmithing_attachments.md L241: "A script expanded all 99 rows through this map."
> E: gates/gate-24_gunsmithing_attachments.md L246: "Item; ATT; the id's family code"
> E: gates/gate-10_item_database.md L306: "`mount`, `trade_off`, `bench_level`"
K1 (every row has every Gate 10 field). I did not take the author's script on trust. My own parse of E found 99 rows, each with all 19 cells. The union of the row table's columns and the field map (L243 to L278, one column per class ST, SF, CX, PX, FK, FD, with `notes` overrides) covers all 28 B2 fields, all 17 B3 fields, B4's ATT keys `mount`, `trade_off` and `bench_level`, and the added `part_class`: 49 fields, none missing. `kind`, `catalogue` and `family` resolve at L246. Token rules: `web_markup` is PENDING:G92 only on Web or Both rows (Gate 92 owns markups) and NONE on Counter and None rows; `doc04_row` is NONE with a reason (I); `delivery` is Base for web rows; field kits are consumables that resell as Never sold. My scripts checked each price against the F1 bands and C.6 tiers: every street row sits in its P band, tier 0, 1 or 2 by price, and the SF rows carry tier equal to grade. They also checked that no dearer part in a sub-family has a higher mlpr (0 violations) and that wear values are only 1%, 1.5%, 0.5% per hunt or NONE. The only PENDING token is in a field Gate 92 owns. Met.

### Criterion (2)
Met: no
> E: gates/gate-24_gunsmithing_attachments.md L10: "There are **99 rows** in 15 families"
> E: gates/gate-20_experimental_prototype.md L160: "Bench slots one per Mk. with SB-003's power cells, cooling jackets and firmware (Gate 24)"
> E: gates/gate-20_experimental_prototype.md L235: "Card revealed; one Bench slot"
> E: gates/gate-24_gunsmithing_attachments.md L405: "WPN.PRO (EM, DE, SN, AD, GD, EX)"
K2 (coverage against the gate's own list and the roadmap entry). The counts are as stated: 99 rows in 15 families, with ST 74, SF 10, CX 6, PX 6, FK 2 and FD 1 (OPT 28, MUZ 11, STK 8, BRL 7, MAG 7, UBR 6, GRP 6, PRX 6, HGD 4, TRG 4, LGT 3, BWS 3, EDG 2, BAL 2, FLD 2). The roadmap's deliverable is all there: slots (A3), every attachment type with stats and trade-offs (E), the test range (A6), build sheets (A7) and NPC smiths (A8). Each ask that Gates 13 to 19 sent here has rows. My script checked every `applies_to` family, sub-family and melee action against the 504 rows of Gates 13 to 22, and every code exists (WPN.RFL.0001 and WPN.EXP.0012 included). The underbarrel shotgun is named for Gate 28, which is acceptable.

The gap is Gate 20. ED-395 gives every prototype line one, two and three Bench slots at Mk. I, II and III, and every Mk. I to III row of Gate 20 says so (for example WPN.PRO.0012, the caseless carbine at L235). Gate 20's customization layer sends "power cells, cooling jackets and firmware" here. Gate 24's only parts for PRO rows are the six PRX rows, and none of them names RB, CL, FL or SR. So 12 rows (WPN.PRO.0002 to 0004, 0012 to 0014, 0022 to 0024 and 0032 to 0034) have 1 to 3 slots that nothing can fill. Of these, the caseless line has a `heat_s` 6 cook-off, which makes it the obvious client for a cooling jacket, yet PRX.1311 and 1312 leave it out. Going the other way, the cell housings list GD and EX, whose loads are guided rounds, airburst grenades and a cannon belt, not cells (Gate 20 L216). No decision narrows ED-395 for these lines, unlike ED-407 for FAC. This is R-1.

### Criterion (3)
Met: yes
> E: gates/gate-24_gunsmithing_attachments.md L469: "No part is equal or better on every key"
> E: gates/gate-24_gunsmithing_attachments.md L34: "each stat is clamped at −3 to +3 per build"
> E: gates/gate-06_stats_kit_rating.md L73: "A rating's KR is the sum of the points its slots give it, from 0 to 100"
K3 (ranges and choice), checked by hand.

Graded scopes: all ten SF rows are priced inside Gate 6 G's 25% bands on F001 to F005. Their points equal the D.7 scope slot (Reach 50, Steadiness 100) times the grade share: 30, 60, 90, 120 and 150. Each spread moves at most half the smaller share (5, 10, 15, 20 and 25). The dearer VR line buys durability (mlpr 2 or 1 against 3 or 2) and zoom, never points, as Gate 6 G requires.

Street parts: I compared pairs by hand inside OPT RD (0021 to 0024), STK (0601 to 0608), GRP (0701 to 0703), TRG (0801, 0802), UBR (0401, 0402), MUZ (0111, 0121), BRL (0231, 0232) and PRX (1311, 1312, 1322). No part at the same or a lower price is equal or better on every key, and A1's clamp keeps the stacked steps inside Gate 6's ranges. Field 15's C2.3 arithmetic is right.

There are three weaknesses, none of which makes a part strictly better than another at its price:
- Heat steps are void on weapons with no heat bar, so several stated costs and gains are empty (M-2).
- VR G5 leans into a Reach cap that a G4 or G5 rifle already fills (M-9).
- Some PRX costs are void on some lines (inside R-1).

### Criterion (4)
Met: no
> E: gates/gate-24_gunsmithing_attachments.md L398: "| ATT.BWS.1001 | Fast-flight bowstring | ST | FS | $295"
> E: gates/gate-03_originality_bible.md L63: "| **Common words that are trademarks** | Use the generic word |"
K4 (every name passes Gate 3).
- Makers: every maker is a Gate 23 house, already screened when Gate 23 passed.
- Smiths: I know no real person or mark called Edmund Sallow, Rosario Quintal, Kenji Moribe, Dale Pardee or Old Man (Abel) Kessock. The voice lines are fresh. The Pryce rename is right (an old-man gym leader of a real game series).
- Row names: generic (fibre sights, prism sight, rifle drum, magazine coupler, duty trigger and so on). Tallis & Bramwell replaces Kestrel & Bramwell, as XO-12 asked.

One name fails. "Fast-flight" is, I believe, a registered trademark for a bowstring material sold by a US archery string maker. Archers use it as a generic word, which is exactly Gate 3 A2's row "Common words that are trademarks: use the generic word". C0 (e) makes any name the critic believes is a real trademark Required: R-2. The art brief of MUZ.0104 is a look question, not a name (O-1).

### Criterion (5)
Met: yes
> E: gates/gate-24_gunsmithing_attachments.md L488: "## G. The Gate 2 template (S1)"
> E: gates/gate-24_gunsmithing_attachments.md L579: "**29. An expert's session.**"
S1 (the Gate 2 template in full). All 29 fields are present in Gate 2's order (L490 to L584).
- C1: minute one has a seen cue (the parts wall, the lane), a heard cue (plates ringing, the printer), a line, a $200 start and a pull to the next door.
- C2: hour fifty names four measurable skills in seconds per plate run. Field 15 gives the in-bracket kit gap. I re-did the sum: 1.10 + 0.55 + 0.25 + 0.25 = 2.15 s, less 0.12 s for three Weight steps = 2.03 s, against 4.0 s of skill. I also checked that adding any other P2 part (angled fore-grip −0.04 s, short barrel −0.08 s) leaves the gap far below 4.0 s.
- Field 20 is "none", correctly: the Bench is a system, not a contest.

### Criterion (6)
Met: no
> E: gates/gate-24_gunsmithing_attachments.md L160: "PRX.1301 and 1302 are **cell housings** that hold Gate 26's cell, never cells."
> E: gates/gate-20_experimental_prototype.md L109: "Carbine: hold the aim on a target for `paint_s` 1.0"
> E: gates/gate-24_gunsmithing_attachments.md L410: "charge_pct=+30 | WPN.PRO (EM, DE, SN, AD)"
S2 (precise enough to build and tune). Most of the spec is buildable as written: A1's step values and ±3 clamp, A4's three bench levels and their costs, A5's legality rule against papers, A6's plate distances and printout, A8's job costs and times, and A9's routes with shares and mlpr.

The PRX rows cannot be built on part of their own `applies_to`:
- A cell housing on GD (guided round, airburst grenade) or EX (cannon belt) has no cell to hold.
- PRX.1321's cost, cell −10%, has no cell on GD. Its gain, painting −25%, exists only on the GD carbine rows (Gate 20 L109); the launcher rows have no `paint_s`.
- PRX.1322's cost, charge +30%, exists only on EM. DE, SN and AD have no `charge_s`, so the part is cost-free there. Its heat gain is void on the EM coil, DE dazzler and SN rows.
- The jackets give heat and cool-down to rows with no heat: PRX.1311 on SN, and both jackets on the EM coil and DE dazzler rows.

That is R-1. Smaller imprecisions are minor: the melee lean notch (M-1), "LSL KI and other guns" (M-4) and A3's slot count (M-6).

### Criterion (7)
Met: yes
> E: gates/gate-24_gunsmithing_attachments.md L494: "XG-097 (carried), XG-137 (carried, field 25), GP-11 (carried, A9)"
> E: gates/gate-12_foundations_integration.md L270: "| XG-097 | Weapon add-ons and skins | 24; 25 |"
S3 (XG rows covered and marked done). The rows that land on Gate 24 are XG-097 (Gates 24 and 25), XG-137 (C0 l, naming 24) and Gate 12 G's GP-11. Each is carried:
- XG-097: Era 1 nothing; Era 2 D1 at the stores, in the field map.
- XG-137: field 25.
- GP-11: A9 and A1's Reliability step below 30%.

XG-042 and XG-093 are linked. On marking: the Gate 12 C register is marked when a gate passes (XG-092's cell records each pass), and H notes "to mark at review". That matches the program's practice. Met.

### Criterion (8)
Met: yes
> E: gates/gate-24_gunsmithing_attachments.md L569: "**28. A new player's first fifteen minutes.**"
> E: gates/gate-24_gunsmithing_attachments.md L583: "a FLD.1402 kit gets it to 30% in an 8 s input"
S4 (a paper walkthrough). Field 28 takes a new player through the lane, the $240 fibre sights fitted for $36 (15%), the $355 speed loader, a saved sheet, the suppressor refusal and a dropped part showing "??". Field 29 takes an expert through Sallow's barrel fit, a handguard choice, holdover on the lane, a sealed-kit sheet for the sewers, a field kit mid-job, a bay repair, and leaving the illegal pistol at home before a frisk-heavy run. The layers show and the numbers agree with A1, A4, A5 and A9.

Two steps disagree with the rules, both minor:
- The barrel fit takes "one in-game day", but BRL.0232's own `trade_off` says "a two-day fit" (M-11).
- The sealed-kit sheet, whose barrel BRL.0241 is Smith level, is fitted "with one 2 s hold per part", against A4 (M-12).

Met.

### C0 (a)
Met: yes
> E: gates/gate-24_gunsmithing_attachments.md L508: "**Outcome measure: seconds per plate run**"
> E: gates/gate-24_gunsmithing_attachments.md L224: "*Stakes:* part wear and jams below 30% (GP-11)"
Depth (R-4). Every layer is concrete:
- Minute one: the $200 sling, the clerk's line, the lane.
- Hour ten: Known at about 10 hours, with a named carbine build and what it taught.
- Hour fifty: four skills, each worth a stated number of seconds.
- Customization: steps, named sheets, provenance.
- Stakes: frisk confiscation with a 10% or 20% fine; wear and jams below 30%.
- Money: $200 to $250,000; resale 40%; 15% labour.
- Links: field 22.
- Era 1: nothing.

Section C adds a handling model, a skill, a tell and an economy line per family. Met.

### C0 (b)
Met: yes
> E: working/conflict_register.md L19: "| XC-15 | The top price of a gun part."
> E: gates/gate-24_gunsmithing_attachments.md L104: "XQ-100 asks Rachel whether suppressors and short barrels stay web-only."
Canon.
- Story and map canon are unchanged: MI-132 and MI-133 are used as written, Bates Defense is untouched, and Kessock's lockup is a request (XQ-101), not a placement.
- Rachel's XD-10 is honoured: CX and PX rows are web-only, delivered to a base.
- Where the gate meets passed-gate rules, it logged them: F084's top against the graded scopes (XC-15), the fixed facts against parts (XC-16) and Gate 6 E's mlpr against the Smith and kit routes (XC-17).

Two small narrowings have no record: Gate 17's "every row takes Bench parts" and Gate 18's "ST, KY and VW rows take Bench parts" (M-3). The Gate 20 gap is judged under (i).

### C0 (c)
Met: yes
> E: gates/gate-24_gunsmithing_attachments.md L559: "Nothing of the Bench stands in Era 1 (XG-097)."
> E: gates/gate-24_gunsmithing_attachments.md L626: "No GDD line names an attachment by name, so no row carries a `doc04_row`."
Era.
- `era_1` is Nothing on every row, through the field map.
- `era_2` doors are D1 at the row's counter rank, or with a base for web rows.
- PRX rows are Era 2, web only.
- DOC-04 19.4 rows 100 and 123 were read, and correctly no part is filed as either. The DOC-04 export is marked pending under R-9.

Met.

### C0 (d)
Met: yes
> E: gates/gate-04_economy_model.md L347: "| F084 | SB-003 | Gun parts, a sling to a match barrel | $200 to $250k | per part |"
> E: gates/gate-24_gunsmithing_attachments.md L420: "Street parts run on this gate's **parts ladder** under Gate 4 F084"
> E: gates/gate-24_gunsmithing_attachments.md L525: "A part bought at T5's best 15% off and sold back at 40% loses 45% of its list price every lap."
Numbers, checked myself.
- Every street price sits in its P band, and P1 to P6 sit inside F084's $200 to $250k. No band floor equals a ceiling.
- The graded scopes follow F001 to F005 and Gate 6 G. Pricing them above F084 is logged (ED-459, XC-15).
- Labour is F043's 15%, free at an own Medium or Large base. Resale is I1's 40% for removed parts. Fences are capped at 40% (ED-461), stated against I1.
- The Smith repair at 45% is SB-074's three times the 15% bay fee.
- My script found 99 distinct prices and none shared with the 461 priced rows of Gates 13 to 23.

Two minor numbers:
- Field 16 uses T5's 15%, but Gate 5 T7 with I6 allows 25% off with store rep. The lap loss is then 35%, which is still no farm (M-8).
- VR G5's Reach lean overflows Gate 6 B's cap of 100 (M-9).

### C0 (e)
Met: no
> E: gates/gate-24_gunsmithing_attachments.md L398: "Fast-flight bowstring"
> E: gates/gate-24_gunsmithing_attachments.md L345: "Wide square-section can on a shotgun barrel"
Originality. "Fast-flight" is a name I believe is a real trademark (a bowstring material), and C0 (e) makes it Required: R-2. Every other new name passes Gate 3 A2 and A5 as far as I know. The four smiths and Kessock are working names sent to Gate 3, and the Pryce rename is recorded. Separately, MUZ.0104's art brief (a wide square-section shotgun can) echoes the signature shape of one real modular shotgun suppressor. That is a look, not a name, so I list it as optional (O-1).

### C0 (f)
Met: yes
> E: gates/gate-24_gunsmithing_attachments.md L561: "No real-world construction, modification or acquisition detail: every part is a stat card"
Limits (R-8).
- No minors, and Stein Island is untouched.
- No Troop 66 arm, and no real-person parody.
- Nothing science-fictional in Era 1.

I checked the CX rows and the three smith jobs (calibre change, quiet barrel, fire-mode job). Each is a price, a time and a card change, and the art briefs describe looks only, with no procedure. Met.

### C0 (g)
Met: yes
> E: gates/gate-24_gunsmithing_attachments.md L593: "All three critics' Fix: a Field Kit costs at least 1 maximum condition"
> E: sources/map/map_idea_ledger.md L2247: "plus the range tables, which make a spotter's scope finish"
> E: gates/gate-24_gunsmithing_attachments.md L603: "| MI-133 The Disappearing Guns (adopted; critics A to C Yes, no Fix touching Gate 24)"
Ideas.
- SB-003: adopted with three Yes votes and no Fix lines. It is carried, and its changes are listed in H.
- SB-074: split and with Rachel (XQ-65). It is carried as a working assumption with all three critics' Fix applied: each FLD row has max_cost=1.
- SB-066 and SB-068: critic B's Fixes are carried (A6, A5).
- MI-132: carried through A10 and ED-467; its Fix is a map matter.
- MI-133: carried through OPT.0051, with the reading of "finish" put to XQ-102.
- Other MI ideas: I checked Gate 1 E's rows 500 and 501 and every "Sandbox Gate" line of the map idea ledger. Only MI-132 and MI-133 land on Gate 24.
- Declined SB-002 (the adapter, ED-455), SB-063 and SB-064 are considered, with reasons.

One record is missing. H's list of SB-003 changes omits that Heat now acts only on weapons with a heat bar, where SB-003 gave every gun heat with accuracy loss and cook-off on sustained fire (M-2).

### C0 (h)
Met: yes
> E: CROSS_THREAD_QUESTIONS.md L69: "| XQ-102 | Map thread; Gate 25 | MI-133:"
> E: gates/gate-24_gunsmithing_attachments.md L151: "The smith and kit routes are SB-074's Last Thirty, which is split (XQ-65)"
Proposals. Everything waiting on someone else is marked as waiting:
- XQ-100 (Rachel: web-only suppressors), XQ-101 (map thread: the lockup and the lanes) and XQ-102 (map thread and Gate 25: MI-133's "finish") are open, each with a working assumption.
- SB-074 is pending Rachel, with the removal path stated (XC-17).
- The smith names are working, to Gate 3's screen.
- Field 18 requests sites and places nothing.

The asks to passed Gate 23 are a routing matter (M-10). Met.

### C0 (i)
Met: no
> E: gates/gate-20_experimental_prototype.md L160: "Bench slots one per Mk. with SB-003's power cells, cooling jackets and firmware (Gate 24)"
> E: gates/gate-24_gunsmithing_attachments.md L86: "One per Mk. step: Mk. 0 none, Mk. I one, Mk. II two, Mk. III three (ED-395)"
> E: gates/gate-24_gunsmithing_attachments.md L164: "for Gate 23 to confirm at review"
Stands. Gates 4, 6, 10, 13 to 19 and 21 to 23 stand. Every point where this gate meets their rules is logged:
- F084 (XC-15).
- The fixed facts (ED-460, XC-16).
- Gate 6 E's mlpr (XC-17).
- FAC and LEG take no part (ED-407, ED-417).
- Gate 23 D7 reads SB-003's Legality as written here, and the 20% fine for a build with a web part extends D7's contraband rate (ED-462).

Gate 20 does not fully stand. A3 repeats ED-395's slot counts, but four of the ten lines get no part for those slots, and two lines get cell parts with no cell. What Gate 20's Mk. I to III steps give those lines is changed, with no logged decision (R-1). Gate 17 L67 and Gate 18 L196 are narrowed without a record (M-3). The cited sources are at their current versions, and the DOC-04 export is marked pending.

### C0 (j)
Met: yes
> E: gates/gate-24_gunsmithing_attachments.md L498: "Echoed: part-by-part builds, arrows that show the direction at once"
> E: gates/gate-24_gunsmithing_attachments.md L538: "None: the Bench is not a competition (C0 j)."
Feel. The reference, SB-003's "racing garage" (its pitch, which all three critics endorsed), is stated with what is echoed and what is not. The Bench has no audience and no result, so it lists no broadcast moments. Parts in other gates' competitions are covered by A13 (O-4). Met.

### C0 (k)
Met: yes
> E: gates/gate-24_gunsmithing_attachments.md L561: "Troop 66: no row is a Troop 66 arm, and no part is offered for one (XQ-11 working assumption held)."
Troop 66 does not appear. A3's "no slots" line repeats that Troop 66 arms do not exist as rows. Met.

### C0 (l)
Met: yes
> E: gates/gate-24_gunsmithing_attachments.md L563: "No cleaning, oiling or upkeep loop"
No chores.
- Fitting is a 2 s hold, and a saved sheet refits a build in one pass.
- The range earns its place by turning "??" into the numbers the player chooses by.
- Wear is paid at a repair visit or with a field kit, used mid-run as a timed input that costs maximum condition. That is strategy, not upkeep.
- Smith waits pass in in-game days.

Met.

### Required corrections
R-1. Prototype parts do not fit Gate 20's lines (K2, S2, C0 i). Gate 20 ED-395 and L160 give every line 1, 2 and 3 Bench slots at Mk. I to III, filled with "power cells, cooling jackets and firmware (Gate 24)". In this gate:
- No PRX row names RB, CL, FL or SR, so 12 Mk. I to III rows have slots nothing can fill. The caseless line's `heat_s` 6 cook-off has no jacket.
- The cell housings PRX.1301 and 1302 list GD and EX, whose loads are rounds, grenades and a belt, not cells (Gate 20 L216; Gate 26's AMO.PRO rows agree).
- PRX.1321's cell cost is void on GD, and its painting gain is void on GD's launcher rows.
- PRX.1322's charge cost exists only on EM, so it is cost-free on DE, SN and AD. Its heat gain is void on the EM coil, DE dazzler and SN rows.
- The cooling jackets give heat and cool-down to rows with no heat: PRX.1311 on SN, and both jackets on the EM coil and DE dazzler rows.

A fix must show:
(a) for each of the ten lines, which PRX parts fit its Mk. I to III slots. Every RB, CL, FL and SR row's slots must be served by at least one part, or a logged decision with a conflict entry (as ED-407 did for FAC) must narrow ED-395 for those lines and say what their Mk. steps give instead.
(b) cell housings only on lines whose load is a cell or power pack (EM, DE, SN, AD), or a stated reading for GD and EX.
(c) every stated cost and gain real on every line its `applies_to` names.
(d) the ask to Gate 26 in L matched to (b).

R-2. ATT.BWS.1001 "Fast-flight bowstring" uses a name I believe is a real trademark for a bowstring material (C0 e, K4; Gate 3 A2: common words that are trademarks take the generic word). A fix must show a generic or invented name in E, the same name in F4's P1 line, and the name in Gate 3's screening list in L.

### Minor findings
M-1. The melee lean notch is undefined. A2 L61 and EDG.1101, EDG.1102, BAL.1201 and BAL.1202 add "Power +1 notch" or "Pace +1 notch", but Gate 13 L23 has three lean values moving at most half of one key's share. Say what one notch is, what it does on a row that already leans that way, and clamp it inside Gate 13's half-share, as A1 clamps the six steps.

M-2. Heat is narrowed against SB-003 without a record, and several heat costs and gains are void. A1 L40 has Heat act only on Gates 17, 18 and 20 rows with a heat bar, so these do nothing:
- MUZ.0102 and 0103 "run hot" on RFL rows.
- BRL.0201 "runs hot" on AR, CB, PU and SE rows.
- BRL.0241 "runs warm" on HGN and RFL rows.
- HGD.0303 on EXP GL rows, where it is pure cost.

Record the change in H's SB-003 row, and trim the heat values or trade-off text on rows that cannot heat.

M-3. A3 narrows two passed gates without a record. Gate 17 L67 says "Every row takes SB-003 Bench parts", but its EL key rows get no slot. Gate 18 L196 says "ST, KY and VW rows take SB-003 Bench parts", but mortars (MO), flamethrowers (FL) and the nitrogen cannon (NC, a key row) get no slot group. List these in A3's no-slots line and in L, with a note or conflict entry. Treat Gate 17's key rows consistently with Gate 18's.

M-4. A3's group "Less-lethal guns (LSL KI and other guns)" does not say which LSL sub-families count as guns. List the codes.

M-5. A5 says the player fits contraband parts at their own base bench, but BRL.0201 is Smith level (A4), so only Kessock can fit it. Say so in A5.

M-6. A3 L74's slot count is wrong. A long gun with a rail handguard has ten bench slots plus ammo (eleven), not "nine bench slots, with the second Under, plus ammo". That is one over SB-003's "up to ten". Correct the count and record the second Under as an SB-003 change in H.

M-7. Some trade-off text states a restriction that neither `applies_to` nor the mount enforces:
- OPT.0041 says bows only but `applies_to` is all of WPN.BOW.
- OPT.0042 says crossbows only on a rail mount that also fits bows and black powder.
- OPT.0052 says classic rifles but names all of WPN.RFL.
- GRP.0712 says blades only on all of WPN.MEL.

Narrow `applies_to` to the sub-families or actions, so that A3's ceiling rule does the work.

M-8. Field 16's lap loss uses T5's 15% discount, but Gate 5 T7 with I6 allows 25% off with store rep. The worst lap loses 35%, not 45%. That is still a loss, but correct the figure (field 14 already states the 25% cap).

M-9. VR G5 (OPT.0075) leans 25 points to Reach. A G4 or G5 safari rifle already brings Reach 40 or 50, so Gate 6 B's cap of 100 eats most of the lean, and VR G5 gives less KR than the cheaper FX G5 with those rifles. Drop the G5 lean or state the trade. FX G5's `trade_off` also says "leans Steadiness" although it has no spread.

M-10. Two asks need routing or an answer:
- A12, ED-466 and L ask passed Gate 23 to "confirm" the makers, the four smiths and a new D10 place. Route these as passed-gate notes (ED-222) or own them here.
- Gate 23 D10 already puts the calibration lab "behind Copperbend's Iron Cradle machine shop". Say whether Kessock's lockup is a separate room, and add that to XQ-101.

M-11. The time to fit BRL.0232 disagrees in three places. A8 gives "1 day" to fit a Smith-level part, and field 29 says "one in-game day", but BRL.0232's `trade_off` says "a two-day fit at the Tallis & Bramwell smith". Sallow's own line ("Two days") agrees with the row. Make them agree, or list BRL.0232 in A8 as the exception.

M-12. A7 lets a sheet fit "one 2 s hold per part", but A4 says only a smith fits Smith-level parts. Field 29 step 3 fits the sealed-kit sheet (BRL.0241, Smith level) on a second rifle with 2 s holds. Say that a sheet's Smith-level parts still go to a smith (A8's time and labour), and fix step 3.

### Optional
O-1. MUZ.0104's art brief, "Wide square-section can on a shotgun barrel", echoes the signature shape of one real modular shotgun suppressor. Give it a look of its own.

O-2. The MI-133 spotter's scope can be made from the cheapest scope (OPT.0001, $1,230) plus a photo, and resells at 40% of $7,350, which is $2,940. Six copies make about $10k. That is harmless at Era 2 scale, but the row's resale could be Never sold.

O-3. H could say that SB-074's smith repair of "1 to 2 maximum lost" became mlpr − 1, at least 1, to stay inside Gate 6 E's per-row figure.

O-4. A13 could say whether fitted parts are allowed in the duelling society (Gate 70) and on Death Race rig weapons (Gate 66), since both use rows that take parts.

### Earlier passed gates still stand
- **Gate 3:** stands, except R-2.
- **Gate 4:** stands (F084, F043, I1, I6 and I8 read correctly; the graded scopes above F084 are logged as XC-15).
- **Gates 5, 7, 9 and 11:** stand (T5 doors; D1 backpack; trades between players; Kessock found by rumour, no markers).
- **Gate 6:** stands (D.7 scope slot, G bands and shares, E wear and failure; the Smith route is logged as XC-17).
- **Gate 10:** stands (schema complete; the new families, `part_class` and the re-priced sample are logged as ED-457 and asked in L).
- **Gate 12:** stands (XG-097, XG-137 and GP-11 carried).
- **Gates 13 to 16 and 19:** stand (fixed facts unchanged; RFL.0006 and HVY.0105 take no muzzle part; RFL.0001's 20-round box is as Gate 16 asked).
- **Gates 17 and 18:** stand, with the narrowings in M-3.
- **Gate 20:** its rules are unchanged, but its Mk. slot reward is unfilled on four lines and misapplied on two (R-1).
- **Gates 21 and 22:** stand (no slots, per ED-407 and ED-417).
- **Gate 23:** stands (houses, counters, D6 fences capped, D7 reads Legality; ED-455's adapter is not needed).
- **Gate 26 (in revision, not judged):** consistent on the ammo slot, the calibre job and the noise radii. One clash: L asks Gate 26 for cells on GD and EX, which Gate 26's AMO.PRO rows do not have.

### What I read
**Program and brief:**
- `reviews/gate-24/brief_a1.md`.
- `00_program.md`: R-1 to R-10, section 3, section 7.
- `01_roadmap.md`: C0, the Spec and Catalogue gates paragraphs, the competition definition and list, entry 24.
- `tools/check_gates.py`.

**The deliverable:** `gates/gate-24_gunsmithing_attachments.md`, all 758 lines.

**Gates 2 to 12:**
- Gate 2: template fields 1 to 29 and C1 and C2.
- Gate 3: A1 to A6.
- Gate 4: F001 to F005, F043, F080, F084, I1, I6 and I8.
- Gate 5: T5 and T7.
- Gate 6: B, C.6, D.7, D.9, E and G.
- Gate 7: C5.
- Gate 9: A2.
- Gate 10: A2, B1 to B4, C, D and E1 to E4.
- Gate 12: C (XG-042, 087, 092, 093, 097 and 137) and G (GP-11).

**Gates 13 to 26:**
- Gate 13: the L23 lean rule, the D2 reading (L41 to L43), A2, A3.
- Gate 14: sub-families.
- Gate 15: customization lines.
- Gates 16 and 17: customization lines and rows RFL.0001, 0006, 0074 and HVY.0105.
- Gate 18: L196, the classes, EXP.0012.
- Gate 20: the per-line table, the Mk. table, L28, L160, L216, and rows WPN.PRO.0001 to 0094 (by script and grep).
- Gate 21: its Bench lines.
- Gate 23: A, D6, D7, D10, F and G.
- Gate 26: AMO.PRO rows (clashes only, not judged).

**Logs and registers:**
- `04_decisions_log.md`: ED-124, 289, 316, 336, 341, 367, 395, 398, 401, 407, 417, 455 and 457 to 468.
- `working/conflict_register.md`: XC-15 to XC-17.
- `CROSS_THREAD_QUESTIONS.md`: XQ-65 and XQ-100 to XQ-103.

**Ideas and sources:**
- `working/sandbox_idea_ledger.md`: the index and the Session 2 retry votes for SB-003, SB-063, SB-064, SB-066, SB-068 and SB-074.
- `working/ideas_session2.md`: SB-074.
- `sources/gdd/appendix_d_era2_sandbox_content_v1.md`: SB-003.
- `sources/map/map_idea_ledger.md`: MI-132 and MI-133, plus every "Sandbox Gate" line.
- Gate 1 E: rows 500 and 501.

**My scripts (in /tmp, read-only on the repo), run with python3 -I:**
- Parsed all 504 rows of Gates 13 to 22 and checked every `applies_to` code.
- Parsed all 99 Gate 24 rows (19 cells each).
- Checked the field-map union against Gate 10's 49 fields.
- Checked every price band and tier, and mlpr order inside sub-families.
- Checked shared prices against Gates 13 to 23.
- Listed every row's steps for the pairwise dominance check.

Verdict: REVISE
R-1. Prototype parts do not fit Gate 20's lines: 12 RB, CL, FL and SR rows have Mk. slots no part fills, cell housings list GD and EX which use no cell, and several PRX costs and gains are void. Map parts to lines or log a narrowing of ED-395.
R-2. Rename ATT.BWS.1001 "Fast-flight bowstring" (believed real bowstring trademark) and record the Gate 3 screen.
M-1. Define the melee lean notch against Gate 13's half-share lean and clamp it.
M-2. Record SB-003's narrowed Heat in H and trim void heat costs and gains (MUZ.0102, 0103; BRL.0201, 0241; HGD.0303 on GL).
M-3. Record A3's narrowing of Gate 17 L67 (EL keys) and Gate 18 L196 (MO, FL, NC), and treat key rows consistently.
M-4. List which LSL sub-families are "other guns" in A3.
M-5. A5: BRL.0201 is Smith level, so only Kessock fits it, not the player at a base.
M-6. A3 L74's slot count is wrong (ten bench slots plus ammo); record the second Under against SB-003's ten.
M-7. Narrow `applies_to` for OPT.0041, OPT.0042, OPT.0052 and GRP.0712 to match their trade-off text.
M-8. Field 16: the worst lap loss is 35% at I6's 25% cap, not 45%.
M-9. VR G5's Reach lean overflows Gate 6 B's cap with G4 and G5 rifles; drop the lean or state the trade; fix FX G5's text.
M-10. Route the asks to passed Gate 23 as notes, and say whether Kessock's lockup is separate from the calibration lab (XQ-101).
M-11. Make BRL.0232's fit time agree: A8 and field 29 say one day, the row's `trade_off` says two days.
M-12. A7 and field 29 step 3 fit a Smith-level part (BRL.0241) from a sheet with a 2 s hold, against A4. Send sheet Smith parts to a smith.
