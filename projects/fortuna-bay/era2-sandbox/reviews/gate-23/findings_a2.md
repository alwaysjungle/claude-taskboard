Reviewed commit: 24c93b84c2b84b77e8c267758d449ba1e37fc869
Deliverable: gates/gate-23_arms_makers_trade.md
Critic: Claude Code general-purpose subagent, Opus 5.5, max effort, launched 2026-12-10T13:28Z
Started: 2026-12-10T13:28Z
Finished: 2026-12-10T14:07Z
Tool calls: 138
Verdict: REVISE

### Criterion (1)
Met: yes
> E: gates/gate-23_arms_makers_trade.md L135: "Totals: 504 rows. 398 have a maker (TB 34, OW 62, KK 55, CA 13, TK 20, GC 13, LH 89, BD 36, PQ 58, CB 14, SL 4); 106 have a reason (R1 23, R2 12, R3 9, R4 31, R5 15, R6 14, R7 2)."
> E: 01_roadmap.md L187: "(1) Every catalogue row has a maker or a reason."
I wrote my own parser for the row tables of Gates 13 to 22 and found 504 rows: Gate 13 76, Gate 14 51, Gate 15 50, Gate 16 46, Gate 17 45, Gate 18 67, Gate 19 65, Gate 20 52, Gate 21 38, Gate 22 14. I then expanded every serial range in B. Every row falls in exactly one B line: none is missing, none appears twice, and every range end is a written serial. Each line's stated count, each house count and each reason count matches L135. The seven reasons (L64 to L71) are real causes: faction-built, lore maker, handmade, and so on. Gate 18 was assigned from version 3. That is the version that passed (ED-456), so no assignment moves.

### Criterion (2)
Met: yes
> E: gates/gate-03_originality_bible.md L233: "Golden Carp Arsenal, Liberty Hollow Firearms Co., Bates Defense Solutions | 002 | Arms houses | Cleared (no arms maker found; Bates is canon)"
> E: working/sandbox_idea_ledger.md L110: "Molot is a real Russian arms maker, so rename Krasny Molot"
Gate 3 has already cleared most of the names:
- E1 cleared SB-002's six houses and Tallis & Bramwell.
- E2 cleared Slag Bros, Shisa and the Poacher's.
- Krasny Kuznets is XO-12's proposal. It replaces Krasny Molot, as both SB-002 critics' Fix asks, and Kestrel is gone.
- Pell & Quarrel, Copperbend, the Odd Shelf, Ottilie Varnes and the Quarry Lodge are screened in the Record and sent to Gate 3's E list (L533).

I applied A2's maker rule (an invented word, an invented founder's surname or a plain compound, never a real surname-brand or a one-letter change) and its famous-mark half. I find no real arms maker, no near-spelling of one and no famous mark in another trade. Each house look (A, L25 to L35) is a period or regional genre convention, not one real maker's calling card. Krasny Kuznets's Soviet-pattern rows are kinds, as the Record says.

### Criterion (3)
Met: yes
> E: gates/gate-23_arms_makers_trade.md L263: "Each route below keeps that trade-off and gives it numbers."
> E: sources/gdd/appendix_c_rough_concepts_v2_12.md L396: "The best gear, but you have to beat someone first"
> E: gates/gate-23_arms_makers_trade.md L318: "3 rows at most $18,749 each, at 50%, plus a $15,000 till"
All four C.8 routes open on Day 1, and each has numbers. I checked the quotes against Appendix C (L383 to L415).
- **Buy:** the maker's counter at T5's 5, 10 and 15% off, inside I6's 25%; the black-market door at +20% at four counters; the web at +25% (PENDING:G92, never cheaper than the counter, ED-132).
- **Find:** only rows whose source has Find or Drop; the 70% loyal-house drop; ED-452's cap at G3; Gate 6 E's 30% to 100% condition; vessels at about one in forty, which matches MI-121's one in four seeded.
- **Win:** the passed gates' wins, plus the owner's pick (36 picks at most, under $288,000).
- **Steal:** tills of $15,000 and $5,000; 3 and 6 rows; the alarm at 40% plus 10 a tier; vans of 3 to 6 rows; the container of 6 to 10 rows; the property room.

Checks:
- I recomputed the best stick-up: 3 x $18,749 x 50% + $15,000 = $43,123.50. That is under the stated $45,000 and inside A01's $150,000 to $1.5M an hour.
- T5's robbery terms match Gate 5.
- The fence ladder matches I1, and nothing pays above the 70% store-new cap.
- Gate 9 writes no legality rule. L360 says so and reads it with A2 travel, Gate 8 B3's police return and Gate 45's heat, which is a fair reading.

The routes still have gaps, listed below: SB-068's fence door (R-1), the owner's pick (M-5) and the property room (M-3).

### Criterion (4)
Met: yes
> E: gates/gate-23_arms_makers_trade.md L163: "the fallback is applied now to the eleven codes it hit, so no later gate renames anything"
> E: 01_roadmap.md L187: "(4) Every pattern of Gates 13 to 22 gets an original maker and model name from these houses."
I rebuilt all 398 codes from B and the L163 rule: mark, family letter, three-digit serial, with the 9xx fallback on the eleven listed hits. All 398 are distinct, and C's 75-pattern table matches my output for every house, example code and name. Every pattern has a house and an invented model name, so the criterion is met.

The screen is not complete, though, and that matters because the gate says no later gate will rename anything. Under ED-449's own hit rule (the digits, without leading zeros, are a real code's number on the same kind), several more codes hit. Two examples: LH-P003, a top-break six-shot revolver of the 1880s, reads as the famous top-break service revolver's Model 3; KK-H092, a 1930s tripod heavy machine gun, reads as the 1932 tripod gun's Type 92. The full list is in M-2. As written, each code carries a house mark and a three-digit serial, so none is the real designation. I do not count them as R-5 breaches.

### Criterion (5)
Met: yes
> E: gates/gate-23_arms_makers_trade.md L457: "The counter keeps the machine guns, anti-materiel rifles and punt guns, the launchers and explosives, graded firearms, keys, the fitted-case handguns and the curios."
> E: gates/gate-23_arms_makers_trade.md L463: "The crate, delivered to the base the order names (ED-132)."
> E: 01_roadmap.md L188: "Which arms sell on the shadow web store and which stay counter-only; crates delivered to the base."
E answers XD-10 from each row's passed `sold_where`, and changes none. My script over the field maps gives E's split for every family (web / counter only / never sold):

| Family | Web | Counter | None |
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
| **All** | **227** (208 Both, 19 Web) | **161** | **116** |

Physical stores stay needed, as ED-132 asks: the counter keeps the military families, launchers, explosives, graded firearms, keys, cased handguns and curios, and papers come only from counters.

The crates:
- An order needs a base of any size and ships one crate per row.
- Waits are 1, 2 and 3 days by carry class.
- Crates weigh 2, 5 and 15 kg. I checked them against Gate 7 D1: 15 kg is over the duffel's 10 kg, so the crate is carried in both hands at sprint -25%, or in a trunk.
- Interception is 0, 0, 5, 10 and 20% by Crime Level, and ED-454's rival hijack sits inside that total.
- Payment is any cash from the base safe, and earns no rep.

One gap: the web's rank door (M-1).

### C0 (a)
Met: yes
> E: gates/gate-23_arms_makers_trade.md L400: "The player walks into the nearest counter as a Stranger and buys a papered sidearm at the row's price"
> E: gates/gate-23_arms_makers_trade.md L402: "made-to-order graded pieces from Tallis & Bramwell"
D11 (L398 to L407) gives every R-4 layer as a rule or a number:
- **Minute one:** a papered sidearm at a Stranger counter, then the first checkpoint.
- **Hour ten:** the black-market door, the web, the papers choice, the van's clipboard, Known or Regular at a counter.
- **Hour fifty:** Friend of the House at a favourite counter, a web crate a day, a ledger of the counters that still serve the player.
- **Customization, stakes, money, links and Era 1** (L403 to L407): each gives a rule or a number. For example, the links name Gates 5, 7, 9, 20 to 25, 43 to 47, 89 and 92.

Each trade system (counters, door, papers, frisks, fences, vans, crates) has its figures. Hour fifty makes one false claim: Tallis & Bramwell's counter sells no graded row, so it cannot make graded pieces to order (M-4). The layer holds without it.

### C0 (b)
Met: no
> E: gates/gate-23_arms_makers_trade.md L375: "for one in-game hour it rides to the gang's stash, marked on the map, and beating the crew before it gets there returns it"
> E: gates/gate-02_pillars_and_template.md L36: "No guide lines drawn by the game (route lines, glowing paths, markers)"
> E: gates/gate-11_information_rule.md L162: "a map pin, icon, glow, circle or radius on any map, including the phone's"
> E: gates/gate-23_arms_makers_trade.md L315: "Each held weapon stays 7 in-game days, then is destroyed"
Most of the gate keeps faith with canon and the passed gates:
- No row's price, stats, source or `sold_where` changes. The 252 store values fill only PENDING:G23 tokens: I checked all 252, and each is its maker's counter except the five stated R1 rows.
- Rank doors stand (L155).
- XC-11 to XC-14 are logged.
- ED-452 and ED-453 add a door and posts without editing Gates 13 and 22.
- MI-006 (OQ-01 untouched), MI-077 and MI-121 are kept.
- The faction lines match the GDD: the Volkov "running heavy arms and freighters", the Kuro-Kai's "blade precision", the Red Lotus cleaver squads, and Bates, who "never calls F.B.P.D.".

One contradiction is new in version 2. ED-454's hijacked crate is "marked on the map". Gate 2's pillars P7 ("never by map markers", L30) and P13 forbid that, and so does Gate 11 A7's never-a-marker list. Gate 11 L47 makes "something on a route" a Mover, one of its subject kinds, and no passed gate draws such a marker. It is not in the conflict register (R-2).

Two literal gaps fall short of a contradiction, because the passed gate's own specific rule governs:
- D5 destroys "each held weapon" after 7 days, while Gate 22 ED-420 and ED-421 hold a legend there until the season's turn and then relocate it (M-3).
- The web row has no rank door, while Gate 13 sells its G4 and G5 blades only at Friend of the House (M-1).

### C0 (c)
Met: yes
> E: gates/gate-23_arms_makers_trade.md L19: "Nothing in this gate is shown before Day 1 (Gate 8 A4): no house mark, counter, van or price."
> E: gates/gate-08_era_line.md L157: "Open to anyone with a base of any size, so in practice from the first plot"
Every house and counter is Era 2 from Day 1. The black-market door and the web open with the first plot, as Gate 8 B3 says. The GDD items carry their 19.4 rows (L428 to L434), and no era changes. Era 1 marks on the story's grounded weapons stay with the story thread (XQ-99); until it rules they carry none.

### C0 (d)
Met: yes
> E: gates/gate-04_economy_model.md L483: "Pawnshop 30%, fence 50%, Frostline 70% (graded pieces only, I1a)"
> E: gates/gate-05_progression_framework.md L88: "Stranger, Known (5% off), Regular (10%), Friend of the House (15%), Family (15%, and the owner's side job)"
> E: gates/gate-23_arms_makers_trade.md L303: "at most 36 picks in a playthrough, worth under $288,000 together"
I checked these myself:
- The eleven price spans against each house's rows. Each matches; for example, TB runs $1,500 to $4.95M and SL $5,150 to $14,600.
- The F081 bands. The dearest row is HVY.0116 at $4.95M, so no house carries $$$$$.
- The S1 to S4 membership at L37.
- The trade facts: each counter wins exactly two, and the nine pairs are distinct.
- T5's discounts, and the fence ladder with its 70% cap.
- The stick-up sum, and the owner's pick sum (4 x 9 x $8,000 = $288,000).
- The crate weights against Gate 7, and the web markup above the counter (ED-132).

All of them add up. Two small definition gaps are Minor: the owner's pick (M-5) and Tsurugi's frisk look (M-6).

### C0 (e)
Met: yes
> E: gates/gate-03_originality_bible.md L54: "model codes are short and invented"
> E: gates/gate-23_arms_makers_trade.md L163: "The per-code screen has been run on all 398 codes"
I find no house, store or model name that is a real maker, a real model designation, a catchphrase or a franchise look. The codes are invented: a house mark plus a three-digit serial. The look lines describe kinds and finishes, not one real product. The gate's own screen is incomplete under its rule (M-2), but those codes only echo a real model's number on the same kind; none of them spells the real designation. Gate 4 owns the SmartShot, and XC-12 logs it.

### C0 (f)
Met: yes
> E: 00_program.md L40: "No harm to minors anywhere, and nothing on Stein Island shows or implies it."
> E: gates/gate-23_arms_makers_trade.md L335: "A frisk checks the player only."
R-8 holds:
- No scout is sold to, frisked or hurt, and no Troop 66 weapon is offered (L426).
- A frisk checks the player only.
- Gate 7 D1's "never a minor" stands.
- Nothing science-fictional is shown in Era 1.
- The satire is spread evenly: every faction's house, and Bates's.

### C0 (g)
Met: no
> E: working/ideas_session2.md L62: "Fence: used stock under Gate 4's 70% store-new cap, condition and history unknown until bought."
> E: gates/gate-23_arms_makers_trade.md L272: "| The fences and pawnshops | Day 1 | They buy: D6 | They pay dirty | Papers void on sale | None | Anything not bound (I14) |"
> E: gates/gate-23_arms_makers_trade.md L474: "Counter, Back Room, Shadow Store crates, fences, vans, frisks from Day 1, papers | Carried, narrowed"
What is carried:
- **SB-002** is reconsidered with both critics' Fixes: Molot renamed, Kestrel cleared. ED-455 decides its traits.
- **SB-068** carries the counter (with XC-11), the Back Room (narrowed, with its reason recorded), the web's crates, the vans, Day 1 frisks, papering at 15% clean, critic B's Fix (D7) and critic C's Fix (E).
- **SB-067, SB-069 and SB-064** are considered.
- **MI-006, MI-077 and MI-121** are carried with their Fix lines, and MI-121's rule 3 is marked pending.

What is not: SB-068's fourth door, the fence as a way in ("used stock ... condition and history unknown until bought"; critic C: fences "each take a different cash"). The gate has fences only as buyers: D1 L272, D6, and ED-434. F records SB-068 as "Carried, narrowed" and names only the Back Room's narrowing, and no ED logs the change. So this door is neither carried nor reasoned (R-1). SB-068's customization line (standing orders; delivery to base or safehouse) is also not placed (M-9).

### C0 (h)
Met: yes
> E: gates/gate-23_arms_makers_trade.md L589: "XQ-97 to XQ-99 are working assumptions, not decided"
> E: CROSS_THREAD_QUESTIONS.md L64: "with light and medium street arms and fenced contraband on the web and everything heavy, graded, keyed or cased at the counter"
In the gate, XQ-97 to XQ-99 are working assumptions. MI-121's rule 3, SB-069, the Era 1 marks and every site are marked pending, and nothing waiting on Rachel, the story or the map is presented as decided.

The log Rachel copies from is behind. It still carries version 1's XQ-97 (a), which the gate's H (L525) corrected in version 2, and its XQ-98 lacks version 2's Keeper posts (M-8).

### C0 (i)
Met: yes
> E: gates/gate-23_arms_makers_trade.md L3: "Gate 18 is parked at version 3, in its post-park review"
> E: 04_decisions_log.md L492: "The launchers, explosives and heavy catalogue stands at version 3."
I read Gates 13 to 22 at their current versions and checked them by script. Gate 18 passed at version 3 (ED-456), and that is the version this gate assigned, so nothing moves. Three status lines still say Gate 18 is parked and that this gate waits on it: L3, L62 and L590 (M-7). The cited sources are at their current versions, and pending items are marked.

### C0 (j)
Met: n/a
> E: gates/gate-23_arms_makers_trade.md L591: "No competition is added; the counters' hobby wins are Gate 5's existing ones"
This gate adds no competition. R-5's list of Rachel's named references has none for an arms store, the arms trade or frisks, so the feel and broadcast clauses have nothing to apply to.

### C0 (k)
Met: yes
> E: gates/gate-23_arms_makers_trade.md L426: "No house sells to a scout, no frisk touches a minor, no vessel stands on a cookie-table pad"
Troop 66 appears only as a limit, and XQ-11's working assumption holds: no sale to a scout, no frisk of one, no Troop 66 weapon offered, and no vessel on a cookie-table pad.

### C0 (l)
Met: yes
> E: gates/gate-23_arms_makers_trade.md L593: "No chore: restock, papers and crates are one action each (buy, pay the slip, collect)"
Each preparation step is one action with a payoff:
- restocks, papers, made-to-order and crates (a clean slip, a delivery, a collected order);
- the owner's jobs (a rank, the pick);
- restoring a seized find (a usable weapon, for 25%).
There is no cleaning or upkeep loop.

### Required corrections
**R-1 (C0 g; SB-068; touches Gates 25, 45, 46 and 92).** SB-068's fence door is missing, and its removal is not logged.

SB-068 is adopted and lands here. Its pitch is "four ways in", and its fourth door is the fence that sells: "Fence: used stock under Gate 4's 70% store-new cap, condition and history unknown until bought" (working/ideas_session2.md L62). Its critics read the fences as a paid door: critic A's "I1-capped fences", and critic C's fences that "each take a different cash and carry a different risk".

This gate makes every fence a buyer only (D1 L272, D6, ED-434). F L474 still records SB-068 as "Carried, narrowed", and the only narrowing it names is the Back Room's. So a door of an adopted idea has been dropped without a decision Rachel can veto. The later gates that stage or price fences would build on buy-only fences: Gate 46's bartender (who "fences small goods"), Gate 92's prices, Gate 25's provenance and Gate 45's heat.

A fix must show one of two things.
- **(a) Carry the door.** State:
  - which of D6's fences sell, and when they open;
  - the price, inside I1's 70% store-new cap;
  - the cash they take;
  - that no papers come with it;
  - the condition, using Gate 6 E's hidden 30% to 100% roll;
  - what an unknown "history" can turn out to be (for example a traced weapon under D7 L358, with any provenance value left to Gate 25).
  Then update D1, D6 and F L474, and log an ED.
- **(b) Log the narrowing.** Log an ED that narrows SB-068's fence to a buyer, with its reason, and update F L474 and G so the departure is open to Rachel's veto.

**R-2 (C0 b; Gate 2 P7 and P13; Gate 11 A7; touches Gate 45).** A hijacked crate is drawn on the map.

L375 (ED-454, new in version 2) says a crate taken by a rival crew "rides to the gang's stash, marked on the map". Three passed rules forbid this:
- Gate 2's P7: the player finds things "never by map markers".
- Gate 2's P13: "No guide lines drawn by the game (route lines, glowing paths, markers)".
- Gate 11 A7: "a map pin, icon, glow, circle or radius on any map, including the phone's" exists "for any subject". A crate riding to a stash is "something on a route", which Gate 11 L47 makes a Mover, one of its subject kinds.

No passed gate draws such a marker, and XC-11 to XC-14 do not cover it. Gate 45 "runs the hijack with the seizures", so it would build the chase around a marker the pillars forbid.

A fix must show how the player finds the crew in the hour without a marker, and add no marker anywhere. For example:
- the courier's call names the crew and the street it took, as a lead at a stated rung under Gate 11's engine;
- or the crew is tracked through a declared channel;
- or the crew can be seen from the road.

### Minor findings
**M-1 (E, D1; Gate 10 E4, Gate 13 L35).** The web's rank door is not stated.
- L457 puts the G4 and G5 blades MEL.0023 to 0025 and the G5 poleaxe MEL.0049 on the web. The web row in D1 (L271) opens with any base and names no rank door.
- ED-452 (L294) says these rows reach the player "only" through their stores' rank doors, a safe heist or their gates' wins.
- Gate 10 E4's `era_2` and Gate 13 L35 ("sold only at Friend of the House") hold the door.

Fix: say that a web listing opens at the row's `era_2` door (its store's T5 rank; Friend of the House for G4 and G5), as the black-market door does (L285), and add the web to ED-452's list.

**M-2 (C; ED-449).** The per-code screen misses codes that hit under its own rule. "So no later gate renames anything" (L163) is not yet true. Under ED-449's rule (the digits, without leading zeros, equal a real code's number on the same kind):

| Code | Row | Reads as |
| --- | --- | --- |
| LH-P003 | top-break six-shot revolver, 1880s | the top-break service revolver's Model 3 |
| KK-H092 | tripod heavy machine gun, 1930s | the 1932 tripod gun's Type 92 |
| KK-X041 | backpack flamethrower, 1940s | the 1941 backpack flamethrower's 41 |
| KK-R003 | 1940s wartime SMG | the 1942 wartime SMG's M3 |
| KK-R031 | surplus service bolt rifle | the Swiss surplus carbine's K31 |
| LH-M007 | clip-point fighting knife | the clip-point bayonet's M7 |

Weaker hits:
- TK-R074 (short-barrel carbine) against the short carbine "74";
- KK-R011 (an SMG) against the compact SMG "11";
- LH-R063 (light-alloy assault rifle) against the 1963 modular rifle "63";
- KK-P092 (a machine pistol) against the famous service pistol "92", since the screen treats pistols and revolvers as one kind;
- LH-M006 and TB-R038.

Fix: apply the 9xx fallback to these codes, or record why each is not a hit, then rerun the screen.

**M-3 (D5, D7; Gate 22 ED-420, ED-421).** D5 (L315) destroys "each held weapon" after 7 in-game days. Gate 22 keeps a legend in the police property room until the season's turn and then relocates it. D7's 10% fine also has no row price to work from for a legend.

Fix: exempt legends, so Gate 22's rule governs, and say what a frisk does with one.

**M-4 (D11 L402).** Hour fifty promises "made-to-order graded pieces from Tallis & Bramwell". Its counter sells ten rows, none of them graded: BOW.0082, EXP.0083, 0104, 0105, HGN.0035, 0036, HVY.0024 to 0026 and 0061. Its graded rows sell at the Poacher's and the Quarry Lodge, and made to order covers only rows "that its counter sells" (L53).

Fix: reword the line, for example to cased game guns made to order.

**M-5 (D4 L303).** The owner's pick is not fully defined.
- It is "one street row ... that the player's new rank opens". Most street rows open at Stranger, so a new rank opens none of them.
- Tsurugi's counter has only two street rows under $8,000 (BOW.0032, RFL.0007) for four picks.
- The pick's cash colour, and whether I14 binds it, are not stated (held O-2).

Fix: define the pick set, with repeats or a fallback, and state its colour and resale.

**M-6 (A L29, L45, L55).** Tsurugi Kōsaku's look includes "black lacquer", and L55 counts lacquer as Marked, but its counter is Plain.

Fix: drop the lacquer from the look, or say that Tsurugi's lacquer is plain.

**M-7 (L3, L62, L590).** These lines still say Gate 18 is "parked at version 3, in its post-park review", and L3 says this gate is "reviewed afresh once Gate 18 passes". Gate 18 passed at version 3 (ED-456).

Fix: update the three status lines. No assignment changes.

**M-8 (CROSS_THREAD_QUESTIONS.md L64 and L65).** XQ-97 still carries version 1's (a): "light and medium street arms ... everything heavy, graded, keyed or cased at the counter". That is held a1 M-3's misdescription, which H L525 fixed. XQ-98 lacks the Keeper posts (ED-453).

Fix: copy H's version 2 wording into the log.

**M-9 (F L474; SB-068 customization).** SB-068's "standing orders and a delivery address (base or safehouse)" is neither carried nor given to Gate 89.

Fix: carry it, or assign it in F.

**M-10 (D10 L381; Gate 11 L48 and L119).** Krasny Kuznets's truck "parks each night at one of three docks yards", and the gate does not say how the player knows which yard. Gate 11 counts a store that moves "on a rota" as a Relocator, and a seeded pick among three yards sits under Gate 11's floor of four candidates.

Fix: say the yard is known (a fixed rota the regulars text), or use at least four sites under Gate 11's relocator rule.

### Optional
**O-1.** Say what a frisk does with an issued, keyed faction arm (Gate 21 ED-406's deposit and return) and with a calibrated prototype (Gate 20). Both have `sold_where` None, so today they take the 10% fine (over $60,000 on an FV3 row) and the 7-day destruction.

**O-2.** Say whether T5's robbery markup ("25% markup at every site") applies at the black-market door. At 120%, the door undercuts a robbed counter's 125%.

**O-3.** Copperbend's counter and the calibration lab sit in the Iron Cradle, which C.13 keeps zero-cop. Say how D8's stars and D5's relocation apply there, or name Gate 45 as the owner of that question.

### Earlier passed gates still stand
I checked the passed gates against this gate.

**They stand:**
- **Gates 13 to 22:** no row's price, stats, carry, source or `sold_where` changes. I checked by script that the 252 store values fill only PENDING:G23 tokens and the maker values fill only maker tokens. Gate 18 is assigned at version 3, the version that passed (ED-456). Gate 13's Drop on G4 and G5 is narrowed by a logged decision (ED-452), without editing Gate 13. Gate 22's Keepers get posts (ED-453) without editing Gate 22.
- **Gate 4:**
  - F081 is read as a price band (ED-450, logged), and XC-11 and XC-14 are logged.
  - I1's ladder and its 70% cap, I6, I8, I14 and A01 hold.
  - The F rows are not changed.
- **Gate 5:** T5's discounts and robbery terms match, and T17 is not applied to arms.
- **Gate 6:** E's 30% to 100% condition roll holds, and the smart-rifle cheat stands (the SmartShot is not a player row, ED-437).
- **Gate 7:** D1's carry rules and D2's trunk are used correctly.
- **Gate 8:** A4 and B3 hold.
- **Gate 10:** `maker`, `store` and `line` are filled as defined. ED-448's one line with two makers fits Gate 10's `line`.

**They do not all stand:**
- **Gate 2 and Gate 11:** the crate marker breaks P7, P13 and A7 (R-2).
- **Gates 22 and 13:** the property-room gap and the web-door gap are literal only, because the passed gate's own rule governs (M-3, M-1).

### What I read
**The brief and the program:**
- P/reviews/gate-23/brief_a2.md.
- P/00_program.md: R-1 to R-10 (R-4, R-5, R-8, R-10), section 3 step 5, section 6, section 7 (XD-06, XD-10).
- P/01_roadmap.md: C0, the gate types, the Phase 2 preamble, entries 23 and 28.

**The deliverable and its records:**
- P/gates/gate-23_arms_makers_trade.md, all 628 lines.
- P/working/gate-23_arms_makers_trade_v1_archive.md (grep only).
- P/working/held_reviews/gate-23_findings_a1_held.md.
- P/04_decisions_log.md: ED-132, 187, 195, 231, 316, 333, 352, 360, 361, 364, 367, 370, 372, 374, 378, 391, 420, 421, 426 to 437, 445 to 456.
- P/working/conflict_register.md: XC-11 to XC-14.
- P/CROSS_THREAD_QUESTIONS.md: XQ-97 to XQ-99.

**Passed gates:**
- Gate 1 E (MI-006, MI-077, MI-121).
- Gate 2: P7, P13, field 19.
- Gate 3: A1 to A6, XO-12, E1, E2.
- Gate 4: B, C (A01), F001 to F005, F044, F080 to F083, I1 to I14.
- Gate 5: T5, T17.
- Gate 6: E and the smart-rifle cheat.
- Gate 7: D1, D2.
- Gate 8: A4, B3.
- Gate 10: A1, A2, `maker`, `store`, `line`, E3, E4.
- Gate 11: A7, the subject kinds, relocators, the owning-gate rule.
- Gates 13 to 22: every field map and row table, parsed by my script. Also Gate 13 L35, Gate 15's shared lines, Gate 20's recovery and web rules, Gate 21's issue and resale, and Gate 22's ED-420 and ED-421.
- Earlier reports for calibration: P/reviews/gate-13 to gate-22.

**Ideas and sources:**
- P/working/sandbox_idea_ledger.md: the index, SB-001, SB-002, SB-064, SB-067, SB-068 and SB-069 with their votes and Fix lines.
- P/working/ideas_session2.md: SB-068 in full.
- P/working/session2_context.md: GP-06, GP-16.
- projects/fortuna-bay/sources/map/map_idea_ledger.md: MI-006, MI-077, MI-121 with their Fix lines.
- projects/fortuna-bay/sources/gdd/appendix_c_rough_concepts_v2_12.md: C.8, C.13.
- The GDD PDF through pdftotext: the faction lines, Bates, the Armory.

**Tools:**
- P/tools/check_gates.py.
- My scripts, outside the repository in /tmp/g23check: the row parser, the maker-table coverage check, the store-table check, the web split, and the code rebuild and comparison.

Verdict: REVISE
R-1: SB-068's fence door (used stock, condition and history unknown until bought) is neither carried nor logged; carry it with numbers, or log the narrowing as an ED and fix F L474.
R-2: L375 marks a hijacked crate on the map, against Gate 2 P7 and P13 and Gate 11 A7; let the player find the crew without a marker.
M-1: State the web's rank door (the row's era_2; Friend for G4 and G5) and add the web to ED-452's list.
M-2: The ED-449 screen misses hits under its own rule (LH-P003, KK-H092, KK-X041, KK-R003, KK-R031, LH-M007 and weaker ones); apply the fallback and rerun it.
M-3: Exempt legends from D5's 7-day destruction (Gate 22 ED-420 and ED-421) and say what a frisk does with one.
M-4: D11's hour fifty claims made-to-order graded Tallis & Bramwell pieces, but its counter sells no graded row.
M-5: Define the owner's pick set (rank wording, too few rows at Tsurugi) and state its colour and resale.
M-6: Tsurugi's look has black lacquer (Marked by L55), but its counter is Plain.
M-7: L3, L62 and L590 still call Gate 18 parked; it passed at version 3 (ED-456).
M-8: CROSS_THREAD_QUESTIONS.md XQ-97 (a) still has version 1's wording, and XQ-98 lacks the Keeper posts.
M-9: Place SB-068's standing orders and delivery address (carry, or give to Gate 89).
M-10: Say how the player knows which of three yards the Krasny Kuznets truck uses tonight, or meet Gate 11's relocator floor.
