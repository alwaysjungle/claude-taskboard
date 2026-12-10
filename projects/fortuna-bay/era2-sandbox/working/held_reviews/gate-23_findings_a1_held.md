Reviewed commit: bce43eaf3771474cffb96f90bf694e924a63d80c
Deliverable: gates/gate-23_arms_makers_trade.md
Critic: Claude Code subagent (general-purpose agent), Opus 5.5, max effort, launched 2026-12-10T11:05Z
Started: 2026-12-10T11:05Z
Finished: 2026-12-10T11:42Z
Tool calls: 139
Verdict: PASS

### Criterion (1)
Met: yes, with Minor findings M-8 and M-9.
> E: gates/gate-23_arms_makers_trade.md L510: "every row of Gates 13 to 22: 504 rows, 398 with a house and 106 with a stated reason"
> E: gates/gate-23_arms_makers_trade.md L133: "Totals: 504 rows. 398 have a maker"
> E: gates/gate-15_handguns.md L80: "Own ID, except 0012 (line 0002) and 0062 (line 0052)"

I parsed every row table of Gates 13 to 22 with my own script. There are 504 rows (13: 76, 14: 51, 15: 50, 16: 46, 17: 45, 18: 67, 19: 65, 20: 52, 21: 38, 22: 14), with no duplicate IDs and no row with a missing cell. I then read B's table back, expanding each range over the serials actually written in its family:
- Every row falls in exactly one assignment or reason, and no range covers an unwritten serial.
- Every sub-family list matches the rows.
- The totals match L133: LH 89, OW 68, PQ 58, KK 54, TB 34, BD 32, TK 19, CB 14, GC 13, CA 13, SL 4. Reasons: R4 31, R1 23, R5 15, R6 14, R2 12, R3 9, R7 2.

Each reason agrees with the NONE its own gate wrote. Examples:
- Gate 13: the C8 rows are R7 and the C9 rows are R3.
- Gate 14: 0001 to 0004 and 0011 are R1, the CU rows and 0101 are R2, and the OD rows are R3.
- Gate 18: 0060 and 0076 are R1, and 0112 with the RW rows is R5.
- Gate 19: the FD and PP rows are R1.
- Gate 21: FK to U3 are R4.
- Gate 22: R6.

The store table holds exactly the 252 rows left PENDING:G23 (13: 45, 14: 27, 15: 40, 16: 26, 17: 36, 18: 51, 19: 27). Each goes to its maker's counter, except BOW.0002 to 0004 and 0011 (the Pell & Quarrel counter) and EXP.0060 (the Krasny Kuznets truck), as L135 says.

Two small faults:
- L135 counts the handmade rows wrong (M-9).
- Gate 15 ties two engraved rows to the line of another row, and B splits each of those lines across two houses (M-8).

### Criterion (2)
Met: yes, with Minor finding M-1.
> E: gates/gate-23_arms_makers_trade.md L519: "two rows that together would have drawn one real house"
> E: gates/gate-23_arms_makers_trade.md L24: "Matte grey phosphate and polymer, stencilled serials"
> E: gates/gate-03_originality_bible.md L54: "Real model codes (A-10, Mi-8, G650, R34, Mk48, 747, 172, XI)"

How each house was cleared:
- TB, OW, CA, TK, GC, LH and BD are names Gate 3 E1 already cleared (L233). Bates is canon.
- Slag Bros is E2's.
- Krasny Kuznets is XO-12's proposal, with a C3 line that records its near-hits.
- Pell & Quarrel and Copperbend are new, each with a six-search C3 line.

I know of no arms maker or famous mark under any of the eleven names, and none of the names is a real surname-brand. The faction loyalties quote the GDD, and I checked the quotes in the GDD text: "running heavy arms" (Volkov), "blade precision" (Kuro-Kai), "meat-cleaver alley brawls" and "firework smuggling" (Red Lotus), "Bates never calls F.B.P.D. when robbed", "raided police armories" (Black Cats) and "dual gold Micro-Uzis" (Las Tóxicas). The makers pass Gate 3.

The A5 note on looks is right that Ostvald Werke's line as a whole mixes many origins:
- the polymer striker pistol (Austrian);
- the top-magazine PDW and the squad MG (Belgian);
- the rotary MG and the semi-automatic anti-materiel rifle (US);
- the revolving grenade launcher (South African);
- the block gun (Australian).

But three OW rows still point at one German police supplier by origin, era and product (M-1). That is a near-hit to fix cheaply, not an A5 fail of the house.

### Criterion (3)
Met: yes
> E: gates/gate-23_arms_makers_trade.md L257: "GDD C.8 gives four ways to get gear"
> E: sources/gdd/appendix_c_rough_concepts_v2_12.md L399: "Rob a store after hours, hijack a delivery truck, strip a rival"
> E: gates/gate-23_arms_makers_trade.md L307: "The best stick-up nets under $45,000 at the fence"
> E: gates/gate-23_arms_makers_trade.md L292: "at most 36 picks in a playthrough, worth under $288,000 together"

All four C.8 routes are there, each with numbers:
- **Buy (D1, D2, E).**
  - The counter charges the row price less T5's 5%, 10% or 15% (I6 caps any discount at 25%).
  - The black-market door is at KK, CA, GC and PQ from the first plot (Gate 8 B3), at +20% and unpapered.
  - The web charges +25% (PENDING:G92).
- **Find (D3).**
  - A loyal faction drops its house 70% of the time.
  - One seeded vessel in about forty holds an arm, and restoring it costs 25%.
  - Junkyard pulls give tools only.
- **Win (D4).** Earlier gates' fixed wins, plus the owner's pick: 4 ranks at 9 counters is 36 picks, each under $8,000, so under $288,000.
- **Steal (D5).**
  - Stick-up: a till of $15,000 or $5,000, plus up to 3 street rows.
  - Burglary: up to 6 rows, with the alarm at 40% plus 10 points per security tier.
  - The van: 3 to 6 rows.
  - The KK container: 6 to 10 rows a week.
  - The property room: 7 days.

My arithmetic, all inside Gate 4 A01's $150k an hour:
- Stick-up: 3 x $18,749 x 50% + $15,000 = $43,123.50, under $45,000.
- Burglary: at most $56,247 at the fence.
- KK container: at most about $93,745 a week.

The robbery terms match Gate 5 T5 (rep capped at Known, a 25% markup, a ban on a second robbery or one at Friend or Family).

C.8's last two steal examples ("strip a rival's car", "raid a rival's base") get no arms numbers. Only Gate 9's invasion rules are named, and only for crates (Optional O-1).

### Criterion (4)
Met: yes, with Minor findings M-1 and M-2.
> E: gates/gate-23_arms_makers_trade.md L157: "The three digits keep a leading zero (LH-P001"
> E: gates/gate-23_arms_makers_trade.md L243: "OW-Q011 Caseless carbine, 1980s test pattern, Mk. 0"
> E: gates/gate-23_arms_makers_trade.md L525: "Cleared as a rule; each code is screened again when first shown"
> E: gates/gate-03_originality_bible.md L121: "Run on every new name before a gate passes."

C lists 75 patterns, and my script confirms the details:
- The houses named for each pattern match B.
- Every example's code (house mark, family letter, last three serial digits), sub-family and row name match the rows.
- The 398 generated names are all distinct.
- The house-examples table matches too.

Every row with a maker gets a model name from its house's rule. The reason rows keep their gates' names by kind, which Gate 3 A2 allows for weapons (ED-428's reading of "pattern" is sound). The leading zero means no code can exactly equal a short real code.

Gate 3 C1, however, says to run the screen on every new name before a gate passes, and L525 defers the per-code screen to first show. My own pass over the 398 codes against well-known real codes found several whose digits match the real code of the same kind of gun (M-2). ED-428's 9xx fallback already fixes any hit by rule, so no later gate builds differently: Minor.

### Criterion (5)
Met: yes, with Minor findings M-3 and M-4.
> E: gates/gate-23_arms_makers_trade.md L421: "67: every arms-counter and Shisa row"
> E: gates/gate-23_arms_makers_trade.md L434: "the counter keeps everything heavy, graded, keyed, cased or one of a kind"
> E: gates/gate-13_melee.md L114: "Both; PENDING:G92; Hand (counter), Base (web orders, ED-132)"
> E: gates/gate-23_arms_makers_trade.md L440: "Working weights: Light 2 kg, Medium 5 kg, Heavy 15 kg."

XD-10 is answered:
- Which arms are on the shadow web store and which stay counter-only (E's table, by family).
- The web price and cash.
- The wait by carry class.
- One crate per row, delivered to the base the order names, with working weights and how a crate moves (Gate 7 D1).
- Interception at 0% to 20% by Crime Level, with Gate 45 and Gate 89 named as owners.

I recomputed E's counts from each field map's `sold_where` rule and they all match:

| Family | Web | Counter only | Never sold |
| --- | --- | --- | --- |
| MEL | 67 | 3 | 6 |
| BOW | 27 | 21 | 3 |
| HGN | 37 | 11 | 2 |
| RFL | 26 | 18 | 2 |
| HVY | 22 | 23 | 0 |
| EXP | 2 | 63 | 2 |
| LSL | 27 | 9 | 16 |
| HNT.CAP | 0 | 13 | 0 |
| PRO | 13 | 0 | 39 |
| FAC | 6 | 0 | 32 |
| LEG | 0 | 0 | 14 |
| **Total** | **227** (208 Both, 19 Web) | **161** | **116** |

The list is right, and it is the passed gates' list. But L434's summary of it, which XQ-97 (a) repeats to Rachel, is not what the list does (M-3):
- Gate 13 sells every melee row Both, including the graded katanas MEL.0023 to 0025 (G4 and G5, up to $195,000) and the G5 poleaxe MEL.0049 ($160,000).
- The cased over-under HVY.0025 is a BK row, so it is Both.
- HVY.0052, 0053 and 0104 are Heavy carry and Both. The gate's own 3-day Heavy wait and 15 kg crate exist for rows like these.

XQ-97 (b) misstates the black-market door (M-4).

### C0 (a)
Met: yes
> E: gates/gate-23_arms_makers_trade.md L385: "The player walks into the nearest counter as a Stranger and buys a papered sidearm"
> E: gates/gate-23_arms_makers_trade.md L341: "a fine of 10% of the row price, paid on the spot in any cash from the pockets"

D11 gives all eight layers: minute one, hour ten, hour fifty, customization, stakes, money, links and Era 1. Each is a rule or a number, for example:
- T5 doors and discounts;
- the owner's jobs and the pick;
- papering at 15% clean;
- frisk odds by Gate 7 D1 place;
- fines;
- vans at 6 AM on the restock day;
- crates by weight and wait.

The trade's systems (counter, door, papers, frisks, fences, vans, crates) are each concrete. Two gaps in the frisk and papers rules are Minor (M-7).

### C0 (b)
Met: yes, with Minor finding M-6.
> E: gates/gate-23_arms_makers_trade.md L316: "Frostline | 70%, its colour"
> E: gates/gate-04_economy_model.md L85: "Fences, the pawnshop and Frostline (SB-040) | Dirty"
> E: gates/gate-05_progression_framework.md L88: "Stranger, Known (5% off), Regular (10%), Friend of the House (15%)"
> E: working/conflict_register.md L15: "Who takes dirty cash at the arms counter"

These hold against passed gates:
- Gate 5 T5's doors, discounts and robbery terms.
- Gate 7 D1's carry places. A 15 kg crate is carried like two duffels.
- Gate 8 A4 (nothing before Day 1) and B3 (black market from the first plot, hobby stores at Stranger).
- Gate 9 A2 (weapons travel with the character). L348 reads this correctly as Gate 9's only legality line.

The three clashes with adopted ideas are logged as XC-11 to XC-13, with working readings, and ED-426 to ED-437 match section G. I found no clash with story canon: the Arms Dealer stays the story's (XQ-99), Troop 66 follows R-8, and MI-006, MI-077 and MI-121 are kept as adopted.

One tension is not logged: D6 pays Frostline "its colour", while Gate 4 B's channel table (L85) and the I1 ladder (L483) say Frostline pays Dirty. Gate 4's own store-new row (L484) says "Its colour", so Gate 4 is ambiguous (M-6). I8 means this is not a laundering route.

### C0 (c)
Met: yes, with Minor finding M-11.
> E: gates/gate-23_arms_makers_trade.md L17: "Nothing in this gate is shown before Day 1 (Gate 8 A4)"
> E: gates/gate-23_arms_makers_trade.md L550: "GDD items carry their rows: the Powderkeg Arms Dealer (19.4 row 69"
> E: sources/story/story_plan_doc/doc04_narrative_rules.md L663: "The National Guard Armory | 4 | 1 | World"
> E: sources/story/story_plan_doc/doc04_narrative_rules.md L754: "The monster safari: the Poacher"

Nothing above the Era 1 line shows in Era 1 (L17, L392), and the story's Era 1 marks are left to the story (XQ-99). Row 69 for the Powderkeg Arms Dealer is correct, because he is that district's GDD entry.

But the other GDD items that D10 and D12 touch carry no 19.4 row or era:
- the National Guard Armory (row 9, Era 1, World);
- Troop 66's arsenal (row 77, Eras 1 and 2);
- the Boomers and LARPers (row 87, Era 1);
- the Poacher's (row 100, Era 2, parked by the story, D-67);
- the Death Race with Uncle Slag (row 121, Era 2, parked).

Their own gates carry them and nothing changes their era, so this is Minor.

### C0 (d)
Met: yes, with Minor findings M-5 and M-9.
> E: gates/gate-23_arms_makers_trade.md L19: "No house carries $$$$$, because no row of Gates 13 to 22 reaches $5M"
> E: gates/gate-17_shotguns_mgs_snipers.md L180: "Anti-materiel hunting rifle, master grade, G5"
> E: gates/gate-10_item_database.md L513: "so tier and grade agree at every price this band allows"
> E: gates/gate-23_arms_makers_trade.md L135: "rows sold at a counter (BOW.0002 to 0004 and 0011, R1)"

No row's price moves (F080), and these figures sit inside Gate 4:
- discounts within I6;
- the fence ladder at 30%, 50% and 70% (I1);
- robbery takes under A01;
- no take grows with heat (I3);
- web +25% and seizure odds as working figures for Gates 92 and 45.

My script confirmed every house's price span and street steps in A against the rows: TB $1,500 to $4.95M, OW $35 to $1.93M, KK $70 to $142,000, CA $1,700 to $1.2M, TK $85 to $4.6M, GC $45 to $47,000, LH $80 to $1.61M, BD $33,900 to $3.58M, PQ $75 to $4.4M, CB $78 to $4,650, SL $5,150 to $14,600. The E counts and the owner's-pick total add up.

Two number faults:
- **F081 marks (M-5).** The rule as worded ("the tier of a house's dearest row") gives tier 5 for TB's HVY.0116 (G5 / 5), PQ's BOW.0066 (G5 / 5) and TK's RFL.0085 (G5), and tier 4 for CA's HGN.0024 (G4). But L19 assigns marks by price threshold, so it says no house carries $$$$$.
- **L135 count (M-9).** L135 says "five" handmade rows and lists four.

### C0 (e)
Met: yes, with Minor findings M-1 and M-2.
> E: gates/gate-23_arms_makers_trade.md L243: "OW-Q011 Caseless carbine, 1980s test pattern, Mk. 0"
> E: gates/gate-15_handguns.md L154: "Three-round-burst service pistol, 1970s pattern"
> E: gates/gate-16_smgs_carbines_rifles.md L132: "WPN.RFL.0007 | Modern polymer SMG"
> E: gates/gate-23_arms_makers_trade.md L553: "no real maker or model name; art lines in A describe finishes, not one real product"

Every new name passes Gate 3 as a name: the eleven houses, the counters, the Odd Shelf, Ottilie Varnes, the Quarry Lodge and the code pattern. I found no real trademark, model name, catchphrase or franchise look used as a name, so nothing is Required under R-5.

Under the brief's own test (one real maker by origin plus era plus product), three OW rows still point at one German police and military supplier:
- **OW-Q011 to Q014.** The 1980s caseless test carbine, whose real counterpart is the G11. "Q011" also sits close to that designation.
- **OW-P082.** The 1970s three-round-burst service pistol, the VP70.
- **OW-R007.** The modern polymer SMG, the MP7. Its code ends in that 7.

This is the same signature-pair problem that L519 fixed for the SMG and battle rifle (M-1).

Separately, several generated codes coincide with a real code on the same kind of gun, and the per-code screen was deferred (M-2). Weak near-hits that need no change are in Optional.

### C0 (f)
Met: yes
> E: gates/gate-23_arms_makers_trade.md L411: "No house sells to a scout, no frisk touches a minor"
> E: 00_program.md L40: "No harm to minors anywhere"

R-8 holds:
- no scout is sold to, frisked or hurt;
- no Troop 66 weapon is a row;
- no vessel stands on a cookie-table pad;
- frisks check the player only;
- Gate 7 D1's carry rule stands;
- Gill Bates and Stein Island are not touched.

Gate 18's ED-379 rule that no hit harms a minor is not changed by any route here.

### C0 (g)
Met: yes, with Minor findings M-13, M-14 and M-15.
> E: gates/gate-23_arms_makers_trade.md L451: "(papers never clear an illegal build): D7"
> E: working/sandbox_idea_ledger.md L449: "Fix: frisks also read SB-003"
> E: working/ideas_session2.md L62: "crates are on the road and a rival crew can take them"
> E: sources/gdd/appendix_d_era2_sandbox_content_v1.md L1187: "Red Hammer never jams but kicks; Ostvald is accurate and fragile in mud"

Every idea whose landing names Gate 23 is recorded in F:
- SB-002 (declined, reconsidered);
- SB-064 (declined, considered);
- SB-067 (adopted; Gate 21's terms stand);
- SB-068 (adopted);
- SB-069 (split, held for Rachel).

So are the map ideas Gate 1 E lands here: MI-006, MI-077 and MI-121.

Critics' Fix lines:
- SB-068's two Fix lines are carried: B's (frisks read legality, so papers never clear an illegal build) in D7, and C's (the Shadow Store's price and cash) in E. Its clean-only counter becomes any cash, logged as XC-11 and put to Rachel in XQ-97 (c).
- SB-002's two Fixes are applied: Krasny Kuznets and Tallis & Bramwell.
- MI-006's three critics' Fixes are carried in D10. MI-121 is carried with rule 3 pending Rachel and the alternative written beside it.

Three idea parts have no recorded decision:
- SB-068's crates that "a rival crew can take" (M-13);
- SB-002's house traits, Rep bonus and cross-house parts adapter (M-14);
- MI-121's restore step for finds with no maker (M-15).

### C0 (h)
Met: yes
> E: gates/gate-23_arms_makers_trade.md L494: "Counter by rank plus the unpapered door (ED-432)"
> E: gates/gate-23_arms_makers_trade.md L436: "working figure +25%, kept as PENDING:G92"

Nothing that waits on someone else is presented as decided:
- XQ-97 (Rachel), XQ-98 (the map thread, all sites) and XQ-99 (the story thread) carry working answers, marked as such.
- MI-121's rule 3 and SB-069 are marked pending.
- The web markup and interception figures are marked as working figures owned by Gates 92 and 45.

The content of XQ-97 (a) and (b) misdescribes the state it asks about (M-3, M-4). That is a fault in the question, not one of marking.

### C0 (i)
Met: yes
> E: gates/gate-23_arms_makers_trade.md L556: "Gates 13 to 22 read at their current versions"
> E: 01_roadmap.md L56: "A gate may be written before its dependencies pass, but cannot be reviewed until they have"

Every passed gate Gate 23 touches still stands (table below). No row's price, stats, source or `sold_where` changes, and no T5 door moves. Gates 13 (v4, parked), 18 (v3, parked) and 22 (v1, in revision) are read at their current versions and marked so. ED-427 sends any revised row to its sub-family's house.

Process note: roadmap L56, and check_gates.py P2 ("A passed gate's Needs are all passed"), mean a PASS on Gate 23 cannot count until Gates 13, 18 and 22 pass. The brief tells me to judge only Gate 23, so this does not change the verdict. But recording this PASS now will make the checker fail P2 (see "Earlier passed gates still stand").

### C0 (j)
Met: yes
> E: gates/gate-23_arms_makers_trade.md L557: "No competition is added"
> E: 00_program.md L34: "the crime films she named for the story"

Gate 23 adds no competition, and its hobby wins are Gate 5's existing ones, so no broadcast list is owed. No activity here has a reference Rachel named. The crime-film and GTA 5 references in R-5 are permissive ("may set the feel"). Each house's Voice line gives the counters a distinct character.

### C0 (k)
Met: yes
> E: gates/gate-23_arms_makers_trade.md L411: "no vessel stands on a cookie-table pad"

Troop 66 appears only in D12's line. It follows XQ-11's working assumption and R-8:
- nothing is sold to a scout;
- no scout is frisked;
- no troop weapon is offered;
- no vessel stands on the troop's table pad.

### C0 (l)
Met: yes
> E: gates/gate-23_arms_makers_trade.md L559: "No chore: restock, papers and crates are one action each (buy, pay the slip, collect)"
> E: gates/gate-23_arms_makers_trade.md L284: "it cannot fire until restored at its"

The preparation steps are each one action with a payoff:
- **Papering:** one payment, and it buys safety at frisks.
- **Restoring a seized find:** one visit, and it gives a working gun.
- **Crates:** one pickup.
- **The owner's jobs:** jobs with rank and the pick as their payoff.

There is no cleaning, upkeep or busywork loop.

### Required corrections
None. Under XD-06, no finding below would make a later gate build something different. Each is one of:
- a wording or record fix;
- a rename or reassignment of a few rows whose house carries no rule a later gate builds on (M-1, M-2, M-8);
- a question to Rachel whose working answer keeps the passed gates' list (M-3, M-4);
- a gap that a named later gate (27, 45, 66, 89 or 92) already owns.

### Minor findings
Each finding gives what is wrong and what a fix should show.

**M-1. Ostvald Werke still points at one German maker** (C0 e; L24, L243; L519)
- What: L519 moved two rows out of OW so that its line "matches no single maker". But OW keeps three rows that each name a signature product of one real German police and military supplier, by origin, era and product:
  - the 1980s caseless test carbine (PRO.0011 to 0014, OW-Q011 to Q014), whose real counterpart is the G11. Its code Q011 sits close to that designation;
  - the 1970s three-round-burst service pistol (HGN.0082, OW-P082), the VP70;
  - the modern polymer SMG (RFL.0007, OW-R007), the MP7.

  With the house's polymer look and police supply, a gun-savvy player can name that maker.
- Fix: give the CL sub-family (and HGN.0082 or RFL.0007) to houses whose origin does not point there, or change OW's origin. Then write OW's A5 line (four elements against its nearest real maker), as Gate 3 A5 asks.

**M-2. Model codes not screened one by one** (L525; Gate 3 C1 L121)
- What: Gate 3 says the screen runs on every new name before a gate passes, and L525 clears the 398 codes "as a rule" and screens them at first show. A quick pass finds codes whose digits match a famous real code on the same kind of gun:
  - OW-Q011 (caseless carbine);
  - OW-R007 (polymer SMG);
  - CA-R005 (1960s roller-delayed SMG);
  - CA-R010 (gold micro machine pistols);
  - TB-R034, against R34, which is on Gate 3 A2's never list in another trade.
- Fix: record the per-code screen in Criterion (2). Apply ED-428's 9xx fallback now to each code that matches a real code of the same kind, so no later gate renames anything.

**M-3. The web list is misdescribed to Rachel** (L434; XQ-97 a, L494)
- What: the counts are right, but "the counter keeps everything heavy, graded, keyed, cased or one of a kind" is not what the list does:
  - graded melee is Both (MEL.0023 to 0025 at G4 and G5, up to $195,000; MEL.0049 at G5, $160,000);
  - the cased HVY.0025 is Both (BK);
  - Heavy-carry HVY.0052, 0053 and 0104 are Both, which is why E has a 3-day wait and a 15 kg crate.
- Fix: L434 and XQ-97 (a) describe the list as the field maps make it: graded melee, the cased game gun and Heavy-carry street shotguns and rifles are on the web. Or E changes those rows' `sold_where`, with a logged decision.

**M-4. XQ-97 (b) and the door's reach** (L264, L275, L494; F L451)
- What: (b) says military arms are sold "at the counter by rank with an unpapered black-market door at the same rank". But only KK, CA, GC and PQ have a door. The machine guns and anti-materiel rifles of OW (HVY.0074, 0093, 0112, 0113) and LH (0072, 0081, 0091) have none. F also does not record that SB-068's Back Room is narrowed to four of the nine counters.
- Fix: (b) names the counters that have a door, or the door is put at every counter that sells LM, MM, HM or AM rows. F records the narrowing.

**M-5. F081 marks** (L19; ED-426; Gate 10 L513)
- What: ED-426 sets the mark as "the tier of a house's dearest row". Gate 10 sets a graded row's tier to its grade. So TB (HVY.0116, G5 / 5), PQ (BOW.0066, G5 / 5) and TK (RFL.0085, G5) read as $$$$$, and CA (HGN.0024, G4) as $$$$. L19 uses price thresholds instead.
- Fix: word the rule as a price band (the dearest row's price against F081's figures), or change the four marks and L19's sentence.

**M-6. Frostline's colour** (D6 L316; Gate 4 L85, L483, L484)
- What: D6 pays "70%, its colour". Gate 4 B and the I1 ladder pay Dirty at Frostline, while Gate 4's store-new row pays its colour. The tension has no XC entry.
- Fix: cite I8 and the store-new row as the reading, or log an XC row for Gate 92.

**M-7. Papers and fines away from the nine counters** (D1 L271; D7 L335, L341)
- What: "every counter sale is papered", but D1 does not say whether the Poacher's papers its sales (TB's graded safari rows up to $4.95M are sold there, Gate 17 `store`). The same goes for the Quarry Lodge, Shisa, the Odd Shelf and Slag Bros. A slung long gun is always seen, so an unpapered G5 rifle is confiscated at the first frisk. D7 also does not say what happens when the pockets cannot cover the 10% fine (over $100,000 for a stolen $1M row).
- Fix: one line on papers at each non-house store, and one on an unpaid fine (for example a star or the base safe).

**M-8. One line, two houses** (B; Gate 15 L80; Gate 10 L252)
- What: Gate 15 gives HGN.0012 line 0002 and HGN.0062 line 0052, meaning "same card". B gives 0002 and 0052 to LH but 0012 and 0062 to CA. Gate 10 calls a line "one thing".
- Fix: one house per line, or one sentence in B (CA engraves LH's guns) saying which counter repairs and buys back each.

**M-9. Count at L135**
- What: "The five handmade rows sold at a counter (BOW.0002 to 0004 and 0011)" lists four rows. The fifth R1 row, 0001, is not sold at a counter.
- Fix: "four".

**M-10. Wrong row for the Arms Dealer** (D12 L404)
- What: the GDD's Arms Dealer trades for "CIA-surplus stinger" missiles (XO-13 lists them for renaming). The matching row is EXP.0005, the surplus shoulder-fired anti-aircraft launcher (KK-X005), not KK-X001, which is a 1940s rocket tube.
- Fix: KK-X005.

**M-11. 19.4 rows for touched GDD items** (C0 c; L550)
- What: only the Arms Dealer carries a row. Rows 9 (Armory), 77 (Troop 66's arsenal), 87 (Boomers, LARPers), 100 (the Poacher's, parked D-67) and 121 (Death Race and Uncle Slag, parked) are missing.
- Fix: give each its row and era, and mark rows 100 and 121 as parked by the story.

**M-12. Free ordnance refills** (XQ-82; ED-361)
- What: XQ-82's working answer restocks OR rows free "at the arms counter". B now spreads OR rows over the KK, OW, GC and CB counters, and Gate 23 does not say where the refill is drawn.
- Fix: one line, for example each OR row's own counter. Gate 66 is then told.

**M-13. SB-068's crates taken by rival crews** (ideas_session2 L62; L360)
- What: the adopted idea has crates on the road that "a rival crew can take them (or you can take theirs)". L360 carries police seizure, stings and Gate 9 invasions only.
- Fix: carry NPC crate hijacks (for example a share of Gate 45's interception, and a player route onto a rival's crate) or record why not.

**M-14. SB-002 parts not decided** (F L450; Appendix D L1184, L1187)
- What: F records houses, loyalties, renames, product names and the SmartShot. It does not record:
  - the house handling traits ("Red Hammer never jams but kicks; Ostvald is accurate and fragile in mud");
  - the own-house Rep bonus;
  - the gunsmith's adapter for cross-house parts.
- Fix: one line each, carried (with a gate, for example 24 or 27) or declined.

**M-15. Restoring finds that have no maker** (D3 L284; MI-121 rule 3)
- What: a seized find is "restored at its maker's counter", but nothing says where for Find rows with no house (R1, R2). "Cannot fire" does not fit melee and tool finds.
- Fix: name a restorer for those (for example the Pell & Quarrel counter or the Odd Shelf), and use "cannot be used" for non-firearms.

### Optional
- **O-1.** C.8's "strip a rival's car" and "raid a rival's base" could get arms numbers (how many arms a trunk or base safe yields), or a pointer to the gate that owns them.
- **O-2.** Say the owner's pick's cash colour and whether I14 applies to it.
- **O-3.** Record these weak near-hits in Criterion (2):
  - KK's AK-type rows under a Soviet house (a genre convention, A5 reading);
  - LH-R001 (the 1920s drum-fed SMG under an American house, also a genre icon);
  - OW-P051 against a real pocket pistol, Model 51;
  - PQ's museum-style card;
  - CB's orange-painted handles.

### Earlier passed gates still stand
No passed gate's rule is changed without a logged decision.

| Gate | What Gate 23 uses | Stands? |
| --- | --- | --- |
| 3 | A2 maker and code rules, A5, C1, E1 and E2 clearances, XO-12 | Yes. Per-code screen deferred (M-2), OW near-hit (M-1) |
| 4 | B channels, F080, F081, I1, I3, I6, I8, A01 | Yes. Frostline colour (M-6), F081 wording (M-5) |
| 5 | T5 doors, discounts, robbery terms | Yes, unchanged |
| 6 | Grades and repair (G, E) | Yes |
| 7 | D1 carry places; trunk | Yes; the crate weights fit |
| 8 | A4 Era line; B3 black market from the first plot, hobby stores at Stranger | Yes |
| 9 | A2 weapons travel; invasion rules | Yes. Gate 9 writes no legality rule, as L348 says |
| 10 | `maker`, `store`, `sold_where`, `line`, `tier` | Yes. Line split (M-8) |
| 11 | D4 stings (cited at L442) | Cited only; I did not re-read Gate 11 |
| 12 | XL-079 (makers owed by Gate 23) | Filled by B |
| 14 to 17, 19 to 21 | Rows, field maps, `store` PENDING:G23, faction drops | Yes. My scripts show no price, stat, source or `sold_where` change. The 252 store values are exactly the PENDING:G23 rows |
| 13 (v4, parked), 18 (v3, parked), 22 (v1, in revision) | Rows | Not passed. Rows unchanged, assigned by sub-family (ED-427) |

Process note for whoever records this verdict:
- `tools/check_gates.py` (I ran it read-only) reports 20 passed gates on record: 1 to 12, 14 to 17, 19 to 21 and 32.
- Gate 23's Needs include 13, 18 and 22. Roadmap L56 says a gate cannot be reviewed until its Needs pass, and check P2 will fail if Gate 23's PASS is recorded while 13, 18 and 22 have not passed.
- The brief asked me to judge only Gate 23, so the verdict stands on its content. Recording it needs a logged decision, or must wait for those three gates.

### What I read
I read everything at commit bce43ea. When I started, `git diff` showed only `reviews/gate-23/brief_a1.md` added since, so the working tree matched. Near the end, `gates/gate-22_legendary.md` showed uncommitted working-tree edits by another session. I confirmed that its 14 rows at bce43ea are the ones I parsed, and Gate 23 itself is unchanged.

**Program files**
- the brief;
- 00_program.md (R-1 to R-10, sections 3 and 7);
- 01_roadmap.md (C0, dependencies, entry 23);
- 04_decisions_log.md (ED-097, 132, 187, 233, 286, 302, 316, 318, 324, 333, 352, 360, 361, 364, 367, 370, 372, 374, 379, 391, 392, 395 to 398, 405, 410, 411, 417, 426 to 437);
- CROSS_THREAD_QUESTIONS.md (XQ-75, 78, 79, 82, 89, 90, 97 to 99);
- working/conflict_register.md (XC-11 to XC-13);
- working/sandbox_idea_ledger.md (index; SB-002, 064, 067, 068, 069 votes);
- working/ideas_session2.md (SB-064, 067, 068, 069);
- gates/cross_system_table.md (XL-079);
- PATHS_IN_THIS_REPO.md;
- tools/check_gates.py.

**Gates**
- Gate 23 in full.
- Gate 1 (SB-002 and MI landings, XO-06, XO-13).
- Gate 3 (A2, A5, item test, C1, C2, E1, E2, XO-12).
- Gate 4 (B, F001 to F005, F044, F080 to F083, I1, I2, I3, I6, I8, I14, A01, the ladder rows).
- Gate 5 T5.
- Gate 7 D1.
- Gate 8 A4 and B3.
- Gate 9 A2 and A3.
- Gate 10 (B2 fields `maker`, `store`, `sold_where`, `line`, `tier`; A2 codes).
- Gates 13 to 22: every row table and field map, plus Gate 20's caseless rows and look.

**Sources**
- GDD v2.12 PDF (text extracted; faction lines, Arms Dealer, Micro-Uzis);
- Appendix C (C.8 table);
- Appendix D (SB-002 in full);
- the map idea ledger (MI-006, MI-077, MI-121 with critics);
- the DOC-04 export, 19.4 rows 9, 69, 77, 87, 97, 100, 121, 123, 143.

**My scripts** (in /tmp, outside the repo)
- parsed all 504 rows;
- re-checked B, the store table, C's 75 patterns and 398 names, A's spans and families, E's counts, and melee dominance across Plain and Marked houses;
- traced lines across houses;
- screened all 398 codes against well-known real model numbers.

I checked every evidence line above against the reviewed commit, using the checker's own rule. Nothing in the repo was edited or committed. The tool-call count covers every call up to the final clock reading. It does not include the hand-back call that delivers this report.

Verdict: PASS
Required: none
M-1 Ostvald Werke still points at one German maker: caseless 1980s test carbine (OW-Q011 to Q014), 1970s burst pistol (OW-P082), polymer SMG (OW-R007).
M-2 Model codes are cleared "as a rule"; screen them now and apply the 9xx fallback to codes matching a real code of the same kind (OW-Q011, OW-R007, CA-R005, CA-R010, TB-R034).
M-3 L434 and XQ-97 (a) misdescribe the web list (graded melee, cased HVY.0025 and Heavy-carry rows are on the web).
M-4 XQ-97 (b) implies a black-market door at every counter; only KK, CA, GC and PQ have one, and F does not record the narrowing.
M-5 F081 marks are set by price while ED-426 says tier of the dearest row (TB, PQ, TK read $$$$$; CA $$$$).
M-6 Frostline pays its colour in D6 but Dirty in Gate 4 B and I1; no XC entry.
M-7 Papers at the Poacher's and other non-house stores, and an unpaid frisk fine, are not defined.
M-8 Lines 0002 and 0052 (Gate 15) are split between LH and CA.
M-9 L135 says five handmade counter rows and lists four.
M-10 L404 maps the Arms Dealer's surplus missiles to KK-X001; the row is KK-X005.
M-11 GDD items touched in D10 and D12 lack 19.4 rows and eras (rows 9, 77, 87, 100, 121).
M-12 XQ-82's free OR refills "at the arms counter" now span four counters; where is not said.
M-13 SB-068's crates taken by rival crews are neither carried nor declined.
M-14 SB-002's house traits, Rep bonus and parts adapter have no recorded decision.
M-15 MI-121 restoration has no counter for finds with no maker and says "cannot fire" for melee and tools.
