Reviewed commit: 02f4758388d2819b1fc251c1395cff249c36daff
Deliverable: gates/gate-23_arms_makers_trade.md
Critic: Claude Code general-purpose subagent, Opus 5.5, max effort, launched 2026-12-10T14:44Z
Started: 2026-12-10T14:44Z
Finished: 2026-12-10T15:19Z
Tool calls: 102
Verdict: PASS

### Criterion (1)
Met: yes
> E: gates/gate-23_arms_makers_trade.md L137: "Totals: 504 rows. 398 have a maker (TB 34, OW 62, KK 55, CA 13, TK 20, GC 13, LH 89, BD 36, PQ 58, CB 14, SL 4); 106 have a reason (R1 23, R2 12, R3 9, R4 31, R5 15, R6 14, R7 2)."
> E: gates/gate-23_arms_makers_trade.md L64: "A row with no maker carries `maker` NONE and its reason code in"
I parsed every catalogue row of Gates 13 to 22 at the reviewed commit with my own script: 504 rows, no duplicate IDs (Gate 13: 76, 14: 51, 15: 50, 16: 46, 17: 45, 18: 67, 19: 65, 20: 52, 21: 38, 22: 14). Every row falls in exactly one of B's 59 lines (L75 to L135). No range ends on an unwritten serial. Every line count, every house total and every reason total matches L137, and the sub-family column matches the rows on all 59 lines. The reasons R1 to R7 (L66 to L73) fit the rows they hold. Version 3 did not change B (I diffed it against the version 2 archive).

### Criterion (2)
Met: yes
> E: gates/gate-23_arms_makers_trade.md L19: "Eleven makers stand behind the catalogue. Nine keep an arms counter."
> E: gates/gate-03_originality_bible.md L233: "SB-002's houses (declined): Ostvald Werke, Calavera Armas, Tsurugi Kōsaku, Golden Carp Arsenal, Liberty Hollow Firearms Co., Bates Defense Solutions"
> E: gates/gate-03_originality_bible.md L176: "declined SB-002's **Krasny Molot → Krasny Kuznets**"
> E: gates/gate-03_originality_bible.md L212: "Changed → Tallis & Bramwell** (Kestrel is a real ballistics-meter brand, XO-12)"
> E: gates/gate-23_arms_makers_trade.md L590: "Exact name with factory and arms: no maker, brand or product."
- Gate 3 E1 cleared six of the houses (L233).
- Tallis & Bramwell is Gate 3's rename of Kestrel (L212), and Krasny Kuznets is XO-12's rename of Krasny Molot (L176).
- Slag Bros Armoury is a Gate 3 E2 store.
- Pell & Quarrel, Copperbend and the new store names each have a C1.6 screen in the Record (L586 to L596).

I know of no real arms maker, model or franchise term behind any of the eleven names. I weighed three near-hits and left them:
- "Liberty" is used by real ammunition and suppressor brands, but it is a common word and Gate 3 cleared the full name.
- "Calavera" is a common Spanish word.
- The British best-gun look (Tallis & Bramwell) and the Soviet-factory look (Krasny Kuznets) are genre dress. Neither points at one maker.

Version 3 adds no new name.

### Criterion (3)
Met: yes
> E: gates/gate-23_arms_makers_trade.md L265: "Each route below keeps that trade-off and gives it numbers."
> E: gates/gate-23_arms_makers_trade.md L274: "Three also sell used stock (SB-068's fourth door): the street pawnshops at 65% of the row price, the Alibi's bartender at 60%, the Salvage Cathedral at 55% (D6, ED-469)"
> E: gates/gate-23_arms_makers_trade.md L347: "Gate 6 E's found-gear roll: hidden, from 30% to 100%, and shown once the piece is fitted or tested."
> E: gates/gate-23_arms_makers_trade.md L348: "Rolled by the seed when the piece is bought, with the seller's odds above, and hidden until play shows it:"
> E: gates/gate-23_arms_makers_trade.md L397: "No pin, icon, glow, route line, arrow, distance readout or"
> E: gates/gate-23_arms_makers_trade.md L399: "At the street in the photo, a witness points the way it went (Gate 11 A2's going-there step: a few words, rung +1)."
> E: gates/gate-23_arms_makers_trade.md L400: "The seed picks the stash among at least 4 candidate stashes of that gang in its turf (Gate 11 A6's floor)."
All four C.8 routes are present, and each has numbers:
- **Buy** (D1 and D2, L269 to L289): the counter, the black-market door, the web, the fences and the quartermasters. Each door states when it opens, its price, the cash it takes, papers and rep.
- **Find** (D3, L293 to L299): drops, vessels and MI-121.
- **Win** (D4, L303 to L307): Gate 5's hobby wins, the C.14 keys and the owner's pick (at most 36 picks, each under $8,000).
- **Steal** (D5, L311 to L320): the stick-up, the burglary, the van, the container and the property room.

The numbers sit inside Gate 4 (see C0 (d)). They also fit Gate 9: Gate 9 writes no legality rule (L382), so papers and frisks are this gate's world rules.

**a2 R-1 (the fence door), checked against its fix list:**
- **Which fences sell, and when.** Met. The street pawnshops (Day 1, day hours), the Alibi's bartender (Day 1, while the lobby bar is open) and the Salvage Cathedral (Day 1, all hours) stock 2, 1 and 4 pieces, with carry limits (L339 to L341).
- **Price inside I1's 70% cap.** Met. They charge 65%, 60% and 55% of the row price (L339 to L341, L344). M-1 covers a wording point on I6.
- **Cash.** Met. Any cash, per Gate 4 B's fence line, with the colour rule (L345).
- **Papers.** Met. Used pieces are never papered on sale; a clean piece can be papered later for D2's 15% (L346).
- **Condition.** Met. Gate 6 E's hidden 30% to 100% roll applies (L347; Gate 6 L345).
- **History.** Met. Clean, stolen or traced, rolled when the piece is bought, with odds by seller and a stated consequence for each. Provenance value is left to Gate 25 (L348 to L352).
- **Updates to D1, D6, F and a logged ED.** Met: D1 L274, D6 L339 to L352, F L501, and ED-469 at L545 and in the log at L505.

R-1 is fixed.

**a2 R-2 (the hijacked crate), checked against its fix list:**
- **No marker.** Met. L397 removes it and forbids every form of marker for the crew and the crate. ED-470 (L546) supersedes ED-454's wording, and the log's ED-454 (L490) carries the supersession note.
- **How the player finds the crew within the hour.** Met. The crew is a Gate 11 Mover. The courier's photograph is a B5 lead at P3 (L398); B5's row lists photos of movers (Gate 11 L271). The car can be seen from the road, and a witness at the street points the way (A2's going-there step, L399). The seed picks the stash among at least 4 candidates (A6, L400).
- **No marker added anywhere.** Met. I searched the gate for marker, map, pin, icon, waypoint and highlight. Every hit is a ban or a history note (L3, L13, L397, L399, L501, L543, L546, L620, L645).

R-2 is fixed.

### Criterion (4)
Met: yes
> E: gates/gate-23_arms_makers_trade.md L181: "Every pattern, with one model name per house that makes it** (75 patterns"
> E: gates/gate-23_arms_makers_trade.md L165: "In all, 28 of the 398 codes carry the fallback, and all 398 are distinct."
> E: gates/gate-23_arms_makers_trade.md L547: "The 9xx fallback is applied to fourteen more codes"
I rebuilt all 398 codes from C's rule: house mark, family letter, last three digits of the serial, and the 9xx fallback where ED-449 and ED-471 apply it.
- All 398 codes are distinct.
- All 28 fallback codes are where the gate says they are.
- The 75-pattern table (L183 to L259) covers every pattern of Gates 13 to 22 with at least one house.
- Every example code matches its row's name and sub-family.
- The pre-fallback codes appear only in the Record (L595) and in the change map (L677), as history.

I also screened the 398 codes myself against well-known real codes of the same kind. No code spells a real designation. One weak echo, judged by the gate's own stricter test, is M-5.

### Criterion (5)
Met: yes
> E: gates/gate-23_arms_makers_trade.md L484: "The counter keeps the machine guns, anti-materiel rifles and punt guns, the launchers and explosives, graded firearms, keys, the fitted-case handguns and the curios."
> E: gates/gate-23_arms_makers_trade.md L490: "The crate, delivered to the base the order names (ED-132)."
> E: 04_decisions_log.md L168: "only a player who owns a base of any size (C.3, the house with a stash upward) can use it"
**The web/counter split.** E's table (L469 to L482) puts 227 rows on the web (208 Both, 19 Web only), 161 at the counter only and 116 nowhere, which is all 504 rows. It matches the `sold_where` fields of Gates 13 to 22. a2 checked this by script, version 3 left it unchanged, and I rechecked the HGN and MEL splits.

**How the web works:**
- It needs a base of any size (L273; ED-132).
- A web row costs its price plus a working 25%, with no discount and no papers (L486).
- Each listing opens at the row's own rank door (L486, ED-472).
- The wait is 1 to 3 in-game days by carry class (L488).
- It delivers one crate per row to the base, and Gate 7 D1's carry rules apply to the crate (L490).

**Physical stores stay needed.** The counter keeps the heavy, graded, keyed and cased rows (L484). It is the only place that papers a piece, and the only one that gives T5's discounts.

### C0 (a)
Met: yes
> E: gates/gate-23_arms_makers_trade.md L427: "The player walks into the nearest counter as a Stranger and buys a papered sidearm at the row's price"
> E: gates/gate-23_arms_makers_trade.md L429: "a cased game gun or duelling pair made to order at Tallis & Bramwell"
> E: gates/gate-23_arms_makers_trade.md L434: "None: no house, counter, frisk or price shows before Day 1 (Gate 8 A4; XQ-99)."
D11 (L427 to L434) makes all eight layers concrete:
- **Minute one:** a counter, a papered sidearm and the first checkpoint.
- **Hour ten:** the black-market door, the web, the papers choice, a van's clipboard and a used piece.
- **Hour fifty:** Friend of the House, made-to-order pieces and web crates.
- **Customization:** which houses to court, which look to carry, papered or not.
- **Stakes:** confiscation, fines, bans, faction crews, and used pieces that turn out stolen or traced.
- **Money:** every figure, each inside Gate 4.
- **Links:** named gates.
- **Era 1:** none.

The hour-fifty contradiction that a2 raised as M-4 is gone (L429).

### C0 (b)
Met: yes
> E: gates/gate-23_arms_makers_trade.md L645: "The marker is gone, and no marker is added anywhere."
> E: gates/gate-02_pillars_and_template.md L30: "never by map markers. Playing and exploring are how rewards are earned"
> E: working/conflict_register.md L15: "Who takes dirty cash at the arms counter."
> E: gates/gate-04_economy_model.md L500: "the cheapest a piece can be bought (75%) stays above the most a store-new piece fetches anywhere (70%, I1)"
The one contradiction a2 found is removed: the map marker, which broke Gate 2 P7 and P13 and Gate 11 A7.

The gate's other tensions with passed gates are in the conflict register (L15 to L18):
- XC-11: dirty cash at the counter.
- XC-12: the SmartShot.
- XC-13: who owns frisks.
- XC-14: Frostline's colour.

Rachel's XD-10 (ED-132) is followed (Criterion (5)). I found no contradiction with story canon or with the map program.

One point on Gate 4: used stock is priced below the 75% that Gate 4 I6 gives as its reason (L500). As ED-469 is written, this is a record gap and opens no loop (M-1).

### C0 (c)
Met: yes
> E: gates/gate-23_arms_makers_trade.md L21: "Nothing in this gate is shown before Day 1 (Gate 8 A4): no house mark, counter, van or price."
> E: gates/gate-23_arms_makers_trade.md L459: "the Boomers and the LARPers: row 87, Era 1 (A's loyalties apply in Era 2 only);"
> E: working/doc04_rev230/part3_sections_17_to_22.md L633: "The Black Cats (F-10)"
Nothing in the gate shows in Era 1 (L21, L434). Whether the story's grounded weapons carry a house mark waits on XQ-99.

L455 to L461 carry six 19.4 rows, among them row 87 for A's Boomers and LARPers loyalty. The other factions and places the gate names carry no row (M-3). All of that content is Era 2 only and no era changes, so this is a record gap.

### C0 (d)
Met: yes
> E: gates/gate-23_arms_makers_trade.md L320: "The best stick-up nets under $45,000 at the fence (3 rows at most $18,749 each, at 50%, plus a $15,000 till)"
> E: gates/gate-23_arms_makers_trade.md L344: "Each price is under I1's 70% cap on a store-new piece."
> E: gates/gate-04_economy_model.md L483: "Pawnshop 30%, fence 50%, Frostline 70% (graded pieces only, I1a)"
> E: gates/gate-23_arms_makers_trade.md L287: "for 120% of the row price, any cash, never papered, with no discount and no rep"
> E: gates/gate-23_arms_makers_trade.md L23: "the dearest is Tallis & Bramwell's TB-H116 at $4.95M"
I recomputed the figures:
- **Price bands.** Each house's price span and F081 band match its rows. The dearest row in the catalogue, TB-H116 at $4.95M, stays under F081's $5M (L23). Street-step (S1 to S4) membership is also correct.
- **Best stick-up.** 3 × $18,749 × 50% + $15,000 = $43,123.50. That is under $45,000 and inside A01's robbery rate.
- **Robbed door.** 120% × 125% = 150% (L287, ED-472).
- **Owner's pick.** 36 picks, each under $8,000, total under $288,000. Every counter has at least two rows under $8,000 (Tsurugi has two).
- **Crates.** The crate weights fit Gate 7 D1's carry places (L490).
- **Used stock.** 65%, 60% and 55% are under I1's 70% cap, and above both the fences' 30% and 50% and the counter's 50% buy-back. Frostline's 70% needs a graded piece, and used stock is never graded. So, with no discount at all as ED-469 says, no buy-and-sell loop pays.

D7's frisk odds and fines and E's interception odds are unchanged from version 2, which a2 checked. The two record points on I6 and Presence are M-1.

### C0 (e)
Met: yes
> E: gates/gate-23_arms_makers_trade.md L596: "Ostvald Werke shares no word or sound with it."
> E: gates/gate-23_arms_makers_trade.md L595: "each of the 398 codes was compared by hand with the well-known real model codes of its own kind"
The reasoning is the same as Criteria (2) and (4). I do not believe any name or code is a real trademark, model name, catchphrase or franchise look (R-5). The A5 lines for Ostvald Werke (L596) and Krasny Kuznets (L590) handle the origin-plus-era-plus-product test. M-5 is about consistency with the gate's own stricter code screen. It is not an R-5 hit.

### C0 (f)
Met: yes
> E: gates/gate-23_arms_makers_trade.md L453: "No house sells to a scout, no frisk touches a minor, no vessel stands on a cookie-table pad"
D12 (L438 to L453) states the R-8 limits that the trade touches: no sale to and no frisk of minors, and Troop 66's arms are never offered. Version 3's additions (used stock and the hijack chase) touch no R-8 limit.

### C0 (g)
Met: yes
> E: gates/gate-23_arms_makers_trade.md L500: "Both critics' Fixes applied: Krasny Molot renamed (Krasny Kuznets, Gate 3 XO-12), Kestrel cleared (Tallis & Bramwell, Gate 3 E1)."
> E: gates/gate-23_arms_makers_trade.md L501: "Carried; the Back Room narrowed; customization assigned to Gate 89"
> E: gates/gate-23_arms_makers_trade.md L504: "SB-064 Band Edges (declined; named Gate 23's frisk reading Pocket and Clean)"
> E: gates/gate-01_sandbox_baseline.md L447: "The Drive-In Swap Meet | Trade in skins, costumes and powered shoes | 23; 63; 81"
**Sandbox ideas:**
- SB-002 is reconsidered with both critics' Fixes (L500).
- SB-068 is now carried in full, since the fence door is in (L501, ED-469). It carries critic B's Legality reading and critic C's price and cash. Critic C's "each take a different cash" is reasoned against Gate 4 B (L345).
- SB-067 is carried as Gate 21 passed it (L502).
- SB-069 is held with Rachel (L503).
- Declined SB-064 is considered (L504).

**Map ideas:** Gate 1 section E lands three map ideas here: MI-006, MI-077 and MI-121 (Gate 1 L380, L447, L489). All three are carried with their Fix lines (L508 to L510). MI-147 lands at Gate 11 only, and no session 5 map idea names Gate 23 as a sandbox gate.

### C0 (h)
Met: yes
> E: gates/gate-23_arms_makers_trade.md L626: "XQ-97 to XQ-99 are working assumptions, not decided"
These items are marked as open, not decided:
- XQ-97 to XQ-99 (H, L558 to L560) are working assumptions.
- MI-121's rule 3 and SB-069 wait on Rachel.
- The Era 1 marks wait on the story thread (XQ-99).
- The two parked GDD items are marked parked (L460, L461).

The gate's own choices are logged as ED-469 to ED-474. Under the no-blockers rule, they stand until vetoed.

### C0 (i)
Met: yes
> E: gates/gate-23_arms_makers_trade.md L627: "Gates 13 to 22 read at their current versions (13 v4 passed, ED-447; 22 v2 passed, ED-446; 18 v3 passed, ED-456"
> E: gates/gate-13_melee.md L35: "At a store, G4 and G5 are rare stock, sold only at Friend of the House (Gate 10 E4; XF-572)"
> E: gates/gate-23_arms_makers_trade.md L548: "Friend of the House for Gate 13's G4 and G5 blades MEL.0023 to 0025 and the G5 poleaxe MEL.0049"
Gates 13 to 22 have all passed, and the gate reads each at its current version. No row's price, stat, source, `sold_where` or rank door changes:
- B writes `maker` (ED-427).
- The store table (L143 to L155) fills only the `store` values that the row gates left PENDING:G23 (ED-429).
- ED-472's web door follows each row's own door. For Gate 13's G4 and G5 rows that is the Friend door (L35).
- Legends follow Gate 22's ED-420 and ED-421 (L317).

Gates 24 and 26 cite this gate but have not passed.

### C0 (j)
Met: n/a
> E: gates/gate-23_arms_makers_trade.md L628: "No competition is added; the counters' hobby wins are Gate 5's existing ones"
This gate adds no competition, and none of its activities has a feel reference in R-5's list (00_program.md L34). The gate writes no dialogue: the houses' one-line voices (A) are character notes. Neither half of (j) applies.

### C0 (k)
Met: yes
> E: gates/gate-23_arms_makers_trade.md L629: "Troop 66: XQ-11's working assumption held (C0 f)"
> E: gates/gate-23_arms_makers_trade.md L453: "the troop's arms are never offered (no row is a Troop 66 weapon)"
Troop 66 appears only in D12's limits (L453) and in row 77 of the 19.4 list (L458). Both follow XQ-11's working assumption.

### C0 (l)
Met: yes
> E: gates/gate-23_arms_makers_trade.md L630: "No chore: restock, papers and crates are one action each (buy, pay the slip, collect)"
Restock, papers and crates are one action each. The owner's jobs pay off in rank and the pick. Buying used stock is a choice with a stake, the hidden history, not upkeep. No preparation loop is added.

### Required corrections
None.

### Minor findings
**M-1. D6's fence prices and Gate 4 I6** (D6 L344; ED-469 L545; Gate 4 I6 L500).
- **The problem.** D6 sells used pieces at 65%, 60% and 55% of the row price. That is under the 75% that Gate 4 I6 calls "the cheapest a piece can be bought". A used arm counts as a store-new piece under I1 ("anything a store or dealer ever sold new", Gate 4 L484).
- **Why there is no loop today.** Fences pay 30% and 50%, and the counter buys back at 50%. Frostline pays 70% for graded pieces only, and The Gavel takes earned lots only (Gate 4 L86).
- **What is missing.** Neither D6 nor ED-469 names I6 or this exception.
- **A wording gap.** D6 L344 excludes only T5's discount, where ED-469 says "No discount". Presence takes up to 15% off (Gate 4 F113, and Gate 5 T7: "everyone who sees you"). If it applied at a fence, the Salvage Cathedral's 55% would fall to 46.75%. That is under the 50% a fence pays, and L344's "no buy-and-sell loop pays" would fail.
- **Fix.** Say in D6 that no discount of any kind applies at a fence, as the door and the web already say. Note I6's exception in D6 and ED-469 so that Gates 25 and 92 see it.

**M-2. Consumables in used stock** (D6 L343; Gate 18 L224, L356 to L359).
- **The problem.** L343's stock test admits consumables:
  - Gate 18's four RF rack fills (EXP.0131 to 0134, $5.15k to $14.6k). They are Counter only at Slag Bros, open at Stranger, never carried on foot, and bought before each event under ED-361.
  - The thrown OR grenades (EXP.0056 to 0058).
- **The effect.** The Salvage Cathedral ("any carry") can stock a used missile rack fill at 55%, with a 30% to 100% condition and possibly a "traced" history. No rule defines condition or history for a one-shot load. A rack fill also cannot leave the Cathedral on foot.
- **Fix.** Keep RF fills and one-shot thrown rows out of used stock, or say what condition, history and carry mean for them.

**M-3. Missing 19.4 rows** (C0 (c); D12 L455 to L461).
- **The problem.** The 19.4 list carries row 87 for A's Boomers and LARPers loyalty. It has no row for the other factions and places the gate gives loyalties, drops, crews or homes:
  - BlackStone (row 80) and the F.B.P.D. (row 148), L28.
  - Las Tóxicas (row 85), L30.
  - The Kuro-Kai (its towers are row 14), L31.
  - The Copper Tweakers (row 86), L36.
  - The Lab Coat Cabal (row 84, Era 2), L68.
  - The Iron Cradle (row 50), L386.
  - The Chrononauts (row 79, Era 2) and Men In Suits (row 93, Era 2), L412.
  - The Black Cats (row 82), L449.
- I found no 19.4 row for the Volkov Bratva, Eclipse or the Red Lotus.
- Nothing shows in Era 1, so no era is wrong.
- **Fix.** Add the rows, or say where they are carried.

**M-4. Out-of-date note for the log** (H L562). The note says CROSS_THREAD_QUESTIONS.md L64 and L65 still carry version 1's XQ-97 (a) and an XQ-98 without the Keeper posts. At the reviewed commit, both rows already carry version 3's text.
- **Fix.** Drop the note.

**M-5. One code the gate's own screen should have caught** (C; ED-471 L547).
- **The problem.** OW-H074 (WPN.HVY.0074, a squad light machine gun of 1980s pattern) echoes a well-known squad light machine gun's "74". The same test moved TK-R074 (a short-barrel carbine, against a short carbine's "74"; a2 L256) to TK-R974.
- **Weaker echoes, by the same test:**
  - OW-P057: a polymer service pistol, against a well-known polymer pistol's "57".
  - LH-H004: a pump shotgun, against a combat shotgun's "M4".
- This is not an R-5 hit: no code spells a real designation.
- **Fix.** Apply ED-449's 9xx fallback to OW-H074.

### Optional
**O-1. A frisk that finds a keyed faction arm or a prototype** (a2 O-1, not taken: L660). A frisk that finds an issued, keyed faction arm (Gate 21) or a calibrated prototype (Gate 20) still applies D7's fine and D5's 7-day destruction. One line saying whose recovery rule wins would close this.

**O-2. Receipts** (Gate 4 L69). Gate 4 says "a piece with no receipt is dirty". The door, the web and the fences never paper a piece, but the gate says the piece keeps the colour of the cash that bought it (L274, L345). Say whether they give a receipt, a record of colour that is separate from papers.

**O-3. Stale wording in ED-427** (L526 and log L463). "Rows added to parked Gates 13 and 18" is out of date: both gates have passed (ED-447, ED-456).

**O-4. The hijack window** (L397, ED-470). The crew's one in-game hour is 2.5 minutes of play under ED-069 (log L98). Stating it in minutes of play would let Gate 45, which places the stashes and writes the chase, make the photo, the street, the witness and the follow fit that window.

**O-5. Asks from unpassed gates.** Gates 24 and 26 ask things of this gate's next version. None of them changes a passed gate.
- Gate 24's ED-464: Old Man Kessock's Iron Cradle lockup in D10.
- Gate 24's ED-466: a house maker for each part.
- Gate 26: Copperbend as the maker of AMO.CMP.0001.

**O-6. Banned players and the web** (ED-472). Say whether a player banned at a counter (Gate 5 T5) can still buy that counter's rows on the web.

### Earlier passed gates still stand
- **Gate 1, section E:** MI-006, MI-077 and MI-121 are carried (L508 to L510).
- **Gate 2:** P7 and P13 hold. There is no marker anywhere (L397, L645).
- **Gate 3:** Every house and store name is cleared or screened (E1 L212 and L233; XO-12 L176; E2; Record L586 to L596). The model codes follow A2; M-5 is a consistency point only.
- **Gate 4:** These all stand:
  - B: any cash at counters and fences (XC-11).
  - F080: no row price moves.
  - F081: the price bands (L23).
  - F082 and F083: the SmartShot (XC-12).
  - F044 and I6: the discount cap at the counter (L279).
  - I1: the fence ladder and the 70% cap (L344).
  - I8: money keeps its colour.
  - I14: no-cash prizes are never in stock.
  - A01: robbery rates (L320).

  I6's 75% wording needs the note in M-1. As ED-469 is written, no loop pays.
- **Gate 5:** T5's ranks, discounts, robbery markup and bans (L157, L313, ED-472).
- **Gate 6:** E's hidden condition roll (L347).
- **Gate 7:** D1's carry places for crates (L490).
- **Gate 10:** `maker`, `store`, `sold_where` and `era_2` are used as written, and XL-079 is answered (ED-427).
- **Gate 11:** A1 (Mover), A2 (going there), A6 (the 4-candidate floor), A7 (never a marker) and B5 (photographs) all hold (L397 to L400).
- **Gates 13 to 22:** No price, stat, source, `sold_where` or rank door changes (C0 (i)). Legends follow Gate 22 (L317). The G4 and G5 web door follows Gate 13 (L35).
- **Gates 8 and 9** (Day 1, the Era 1 line, and Gate 9 A2): these stand as the gate cites them (L21, L382) and as a2 checked them. I did not reopen those two gates.

### What I read
- **Brief and earlier review:** the brief (reviews/gate-23/brief_a3.md) and reviews/gate-23/findings_a2.md.
- **The deliverable:** read in full at the reviewed commit (689 lines). I compared it with working/gate-23_arms_makers_trade_v2_archive.md by diff.
- **Program files:**
  - 00_program.md: sections 2 and 3, step 5 and section 7.
  - 01_roadmap.md: C0 and entry 23.
  - 04_decisions_log.md: ED-069, ED-097, ED-106, ED-132, ED-420, ED-426 to ED-474 (including Gate 24's ED-457 to ED-468), and the Gate 26 entries from ED-475.
  - CROSS_THREAD_QUESTIONS.md: XQ-75, XQ-78, XQ-79, XQ-82, XQ-97 to XQ-99.
  - working/conflict_register.md and PATHS_IN_THIS_REPO.md.
- **Passed gates, by section:**
  - Gate 1: section E (MI-006, MI-077, MI-121, MI-147). I searched Gate 2's session-6 addendum for 23.
  - Gate 2: P7, P13.
  - Gate 3: A2, A5, C1, E1, E2, the XO list.
  - Gate 4: B, A01, F001 to F005, F044, F080 to F083, F113, I1, I6, I8, I14, and the colour paragraph and the Gavel row.
  - Gate 5: T5, T7, markups.
  - Gate 6: E.
  - Gate 7: D1, D2.
  - Gate 10: B2, E3, E4, the cross-system table.
  - Gate 11: A1 to A7, B1, B5.
  - Gate 13: bands, store tokens.
  - Gate 15: the sold_where rule, carry.
  - Gate 18: field map, RF, EXP rows.
- **Catalogues:** every catalogue row of Gates 13 to 22, by script.
- **Sources and ledgers:**
  - sources/gdd/appendix_c_rough_concepts_v2_12.md: C.6, C.8, C.10, C.12, C.13, C.14.
  - working/ideas_session2.md: SB-068.
  - working/sandbox_idea_ledger.md: the index, and the votes for SB-002, SB-064, SB-067, SB-068, SB-069.
  - sources/map/map_idea_ledger.md: the entries that name 23.
  - working/doc04_rev230/part3_sections_17_to_22.md: the 19.4 rows.
- **Checker:** tools/check_gates.py.
- **My scripts** (outside the repository, in /tmp/g23a3, Python run with -I): row parser, maker-table coverage, reasons, sub-family check, prices and bands, street steps, store table, pick sets, EXP rows, code rebuild and pattern coverage. A last script checked every evidence line of this report against the reviewed commit, using the checker's rule: 17 of 17 sections, 50 evidence lines, 0 errors.
- **Tool calls** counts every tool call I made before this hand-off.
- **Repository:** nothing edited or committed (git status is clean).

Verdict: PASS
Required: none.
M-1: D6 L344 excludes only T5's discount at a fence where ED-469 says no discount, and neither names Gate 4 I6's 75% floor, which used stock goes under. Align them and note the exception.
M-2: D6 L343 admits Gate 18's RF rack fills and the OR grenades into used stock, where condition, history and carry are undefined. Exclude them or define them.
M-3: D12's 19.4 list lacks the rows of the factions and places the gate names (BlackStone 80, F.B.P.D. 148, Las Tóxicas 85, Kuro-Kai towers 14, Copper Tweakers 86, Lab Coat Cabal 84, Iron Cradle 50, Chrononauts 79, Men In Suits 93, Black Cats 82).
M-4: H L562's note on CROSS_THREAD_QUESTIONS.md L64 and L65 is out of date: both rows already carry version 3's text.
M-5: OW-H074 echoes a well-known squad machine gun's 74, by the test that moved TK-R074 to TK-R974. Apply the 9xx fallback.