Reviewed commit: 2c4b40872defee0ec51a86685da9f29150778a2a
Deliverable: gates/gate-25_skins_wear_provenance.md
Critic: general-purpose subagent, Opus 5.5, max effort, launched 2026-12-10T18:02Z
Started: 2026-12-10T18:02Z
Finished: 2026-12-10T18:27Z
Tool calls: 120
Verdict: REVISE

### Criterion (1)
K1: every row has every field of the Gate 10 schema.
Met: yes
> E: gates/gate-25_skins_wear_provenance.md L381: "A script expanded all 88 rows through this map: 28 B2 fields, 17 B3 fields and 13 ext keys on every row"
> E: gates/gate-25_skins_wear_provenance.md L176: "the row's price is the forge work, paid to the counter that forges it"
> E: gates/gate-10_item_database.md L264: "NONE if never sold at a counter"
I parsed E's 88 rows myself. Every row has 13 cells and the same 13 ext keys in the same order: B4's eight, plus sub_family, layer, wear_rate, carrier and contested, which Gate 10 E1 lets an owner gate add. There is no PENDING anywhere and no cell holds a value and a token. All 45 Gate 10 B2 and B3 fields resolve for every row through D's map. No field is missing, so K1 holds. Three cell values are wrong. None changes what a later gate builds, because each row cites a rule that is explicit:
- MAT.0031 and 0032 have store NONE and sold_where None (D's FD column, L394), but A8 L176 now pays the forge work to a counter (M-1).
- The RS rows' name_check value is not a Gate 10 status (M-2).
- Version 1's FIN.0203 is retired in the text but is not kept as a Not used row (M-3).

### Criterion (2)
K2: coverage is complete against the gate's own list.
Met: yes
> E: 01_roadmap.md L197: "materials, finishes, wear grades, kill notches, engraving (via map MI-075's engravers), provenance chains"
> E: gates/gate-25_skins_wear_provenance.md L7: "in five families (FIN 52, MAT 11, ENG 10, NTC 3, RSK 12)"
> E: gates/gate-25_skins_wear_provenance.md L188: "Gate 18's rig and mount weapons in WPN.HVY"
> E: gates/gate-18_launchers_explosives_heavy.md L196: "Rig weapons take Gate 66's armour and welds"
Every item in the roadmap deliverable has rows or a rule:
- materials: MAT and A1;
- finishes: FIN;
- wear grades: A2;
- kill notches: NTC and A5;
- engraving through MI-075's three engravers: ENG and A12;
- provenance chains: A11 and A13;
- the tutorial-proof roaming skins on MI-046's Pylon Line: RSK and A7;
- skins won by play and exploration: A8.

My count of E matches L7 and C's table (FIN 52, MAT 11, ENG 10, NTC 3, RSK 12, total 88), and F3's lists match the rows.

Hand-off sweep: every Gate 25 mention in Gates 1 to 24, 26 and 32 and in the cross-system table either has a B2 row or is only a reference. Every MI idea that Gate 1 E or Gate 2's addendum lands here is carried, or held with a reason. Every row outside SKN that an applies_to cell names exists at the reviewed commit: WPN.LSL.0003, 0031, 0079 and 0081, and AMO.RFL.0024, 0033 and AMO.HVY.0023.

One label is wrong. A9 puts Gate 18's rig and mount weapons in WPN.HVY, but they are WPN.EXP rows. No roaming skin names WPN.EXP, so the exclusion does nothing (M-4).

### Criterion (3)
K3: stat values sit inside Gate 6's ranges, and each price band offers a meaningful choice.
Met: yes
> E: gates/gate-06_stats_kit_rating.md L378: "A dearer item of the same grade buys durability, provenance or looks, never more points"
> E: gates/gate-25_skins_wear_provenance.md L553: "Wears at 10 to 12, faster than every TR row"
No SKN row carries rating points, spread, a trick or combat stats (D, and my parse), so Gate 6's ranges hold trivially.

My band check:
- Every one of the 88 prices sits inside its ladder band: K1 9 rows, K2 21, K3 18, K4 10, E1 6, E2 2, E3 3, N0 1, N1 1, R0 17.
- Every price_ref names its band.
- No two SKN rows share a price.
- Within every sub-family, wear_rate never falls as the price rises: TR 12 to 22, CC 6 to 30, LQ 10 and 12, DP 12 to 30, GR 10 to 16, TP 12 to 20, SI 40, EN 40 to 60.

So a dearer row buys durability or looks, and no row is strictly better than another at the same price.

I checked SKN prices against 652 distinct dollar values in Gates 13 to 24 and 26. The only shared price is $5,000, which is F085's drum price. FIN.0026 now sits at $1,730 and is clear (a1 M-1).

One claim is false. F2 L553 says lacquer wears faster than every TR row, but FIN.0042 (12) ties FIN.0002 and 0003 (12) (M-5).

### Criterion (4)
K4: every name passes Gate 3.
Met: yes
> E: gates/gate-25_skins_wear_provenance.md L680: "No real person, maker, model or trademark is named (A14 records the screen)"
> E: gates/gate-25_skins_wear_provenance.md L38: "Renamed Billfish Dusk. Gate 3 C1 searches and C3 lines are recorded for every new name"
> E: gates/gate-25_skins_wear_provenance.md L388: "Product names, screened under Gate 3 C1 to C3 (A14)"
> E: gates/gate-10_item_database.md L254: "working (descriptive, A2), story or map name (A3), or an XO row"
A14 records Gate 3's C1 searches and C3 lines for every new name. a1 R-4 is fixed: Marlin Blue is now Billfish Dusk, and Jawbone, Lab Seal and the other screen failures are renamed (ED-517). I screened all 88 names, the 88 art briefs and the counter and person names myself and found no real maker, model, franchise term or trademark. The one fault is in the records: the RS rows' name_check value is not one of Gate 10 L254's four statuses (M-2).

### Criterion (5)
Skins carry no combat stats unless a rule says so.
Met: yes
> E: gates/gate-25_skins_wear_provenance.md L122: "No skin changes a combat stat"
> E: gates/gate-06_stats_kit_rating.md L382: "MI-075's champions' kit is weapon skins, and under Gate 25 (5) a skin carries no stats"
> E: gates/gate-25_skins_wear_provenance.md L126: "a crew facing both backs down 19% of the time"
Every row has rating_points, spread, trick and combat_stats set to NONE. A6 bars any change to the host weapon's keys, to Gate 24 steps, noise, trace, Legality, frisks, kit cards and C.8 ratings, and it keeps Gate 6's unique-kit line word for word.

The one effect on play is A6's veteran and local tags, and A6 states it as a rule. A street crew of four or fewer may back down before a fight: 10% per tag, rolled separately, so 19% with both (a1 M-9 fixed). The tags change whether a fight starts, never a number inside it. That is the "unless a rule says so" the criterion allows.

### Criterion (6)
S1: the spec meets the Gate 2 template in full.
Met: yes
> E: gates/gate-25_skins_wear_provenance.md L613: "hours of play per roaming skin Settled"
> E: gates/gate-25_skins_wear_provenance.md L620: "each season's copy runs a fresh seeded route with new crews and new false leads"
> E: gates/gate-25_skins_wear_provenance.md L642: "Gate 25 is a system spec with no contest"
G has all 29 template fields in Gate 2's order; I checked them against Gate 2 L52 to L100.

a1 R-5 is fixed. Field 10 names one outcome measure and four non-stat skills, each expressed and measured, and converts each skill's edge into hours. The edges are 2.55, 1.05, 1.2 and 3.0 hours, about 7.7 of a new player's 12, which leaves the expert's 4 or so. The sums agree.

C2.4 is answered three ways: seasonal reseeding, seeded masters, and a forgery's gap that moves. C2.3 is marked not applicable, with the reason Gate 2 asks for. Field 11 gives the hours to each tier for casual, steady and grinder play.

### Criterion (7)
S2: every rule and number is stated precisely enough to build and to tune.
Met: yes
> E: gates/gate-25_skins_wear_provenance.md L223: "He gives a P2 lead (Gate 11) to an Old Downtown or Little Italy attic"
> E: gates/gate-11_information_rule.md L80: "Every lead is decided true or false when it is given, by its source's"
> E: gates/gate-25_skins_wear_provenance.md L137: "read as B13's one-day watch, ED-518"
> E: gates/gate-11_information_rule.md L279: "Their wages; 1 in 10 is spotted"
> E: gates/gate-25_skins_wear_provenance.md L154: "Gate 72 names the person and the crew"
Rules carry their numbers and owners: wear rates per row, the refinish's 30%, the seal, fitting times, 2 s a notch, the tags' odds, the hunt's clocks and caps, A13's fee, wait and shares, and the jobs needed for each rank. I re-derived A6's 19%, A13.6, walkthrough 29's money and F3's lists, and all of them agree.

Three gaps are at the tuning level and leave the build the same:
- The Little Italy job's daily P2 lead names no Gate 11 source class and no truth rate, which Gate 11 L80 needs (M-6).
- A spotter's $10k a watch is not said to be the B13 henchman's wage or a fee on top of it (M-7).
- FIN.0202's holder is called both the seed's pick and the person Gate 72 names. Its "holds the most of MI-064's 13 corners" means nothing while MI-064 gives each crew one corner (M-8).

A13.7 also leaves unstated the condition, colour and papers of what NPC sellers sell; R-1's fix covers that.

### Criterion (8)
S3: every XG row the gate owns is covered and marked done in the register.
Met: yes
> E: gates/gate-25_skins_wear_provenance.md L862: "Gate 1 B gives Gate 25 XG-055 (25; 11), XG-097 (24; 25) and XG-105 (25; 33; 80; 81; 86)"
> E: gates/gate-01_sandbox_baseline.md L116: "Tutorial-proof roaming weapon skins"
> E: gates/gate-12_foundations_integration.md L228: "Roaming weapon skins | 25; 11"
Gate 1 B gives Gate 25 XG-055, XG-097 and XG-105; XG-137 is C0 (l) at every gate. Each is carried:
- XG-055 by A7 and the RSK rows (doc04_row 113);
- XG-097 by the whole catalogue;
- XG-105 by A8's found and won skins;
- XG-137 by field 25.

Gate 12 C still lists earlier gates against these rows (L228, L270, L278, L309). The gate says each is to be marked done for Gate 25 there at review, the same way Gates 24 and 26 were marked when they passed. That is the program's order, so S3 is met for a gate still under review.

### Criterion (9)
S4: a paper walkthrough is attached, one new player and one expert.
Met: yes
> E: gates/gate-25_skins_wear_provenance.md L688: "A new player's first fifteen minutes (S4)"
> E: gates/gate-25_skins_wear_provenance.md L700: "An expert's session (S4)"
> E: gates/gate-25_skins_wear_provenance.md L709: "$102,000 net of the fee, against $99,000 today at the Salvage Cathedral"
Both walkthroughs are there and go step by step, and they show the layers in play:
- New player: the first coat, the skin card, three notches, a rumour written in the Lead Book, the pylon seen, and a first rubbing.
- Expert at hour 52: the wall, a B13 spotter, burning the shack, a Warm run of 5 jobs to Settled, the Ticket rising, a district Mark, a grave pistol fenced with its links, and an appraisal and auction.

Step 9's sums are right: $180,000 at 65% is $117,000, less the $15,000 fee is $102,000, against the Salvage Cathedral's 55%, $99,000. Neither walkthrough uses A13.7's sellers at the swap meet or on the fence shelves, so R-1 does not touch them.

### C0 (a)
Depth.
Met: yes
> E: gates/gate-25_skins_wear_provenance.md L369: "a $1,000 coat in any of 24 colours at the pinstriper, on in an hour"
> E: gates/gate-25_skins_wear_provenance.md L611: "At Known with the Little Italy engraver after one owner's job"
C's depth paragraph and fields 8 to 14 give every R-4 layer as a rule, a number or a named item:
- minute one: a $1,000 coat (FIN.0021), on in an in-game hour;
- hour ten: a rank won by a job, stag grips, notches and the veteran tag;
- hour fifty: hours per Settled roaming skin;
- customization: layers, fit groups, colours and engravings;
- stakes: hunters, the skin taken back, forgeries;
- money: the F085 to F087 bands, fees and shares;
- links: H, I and field 22;
- Era 1: field 4.

### C0 (b)
Canon.
Met: no
> E: gates/gate-25_skins_wear_provenance.md L253: "and at the Sunday swap meet (MI-077)"
> E: gates/gate-23_arms_makers_trade.md L423: "No arms are sold there: its Era 2 trade is skins, costumes and powered shoes"
> E: gates/gate-23_arms_makers_trade.md L344: "Each price is under I1's 70% cap on a store-new piece"
> E: sources/map/map_idea_ledger.md L1341: "Trade in skins, costumes and powered shoes is Era 2"
A13.7 contradicts passed Gate 23 in two places:
- It has NPC sellers offering weapons at the Sunday swap meet. Gate 23 says no arms are sold there (L423, repeated at L509), and adopted MI-077 gives the swap meet only skins, costumes and powered shoes in Era 2.
- It also puts those sellers on the fences' shelves as "Gate 23 D6's stock", asking 75%, 80% or 85% of the row's price. Passed D6 prices every piece there under I1's 70% cap.

No XC or ED records either change. ED-514 names no venue. XC-28 covers where a pedigree pays (the sell side), not who sells or at what price. Gate 25's own B2 table cites Gate 23 L423 (L340), so this is not a stale read. R-1.

Everything else I checked against canon holds. XC-25 to XC-29 record the gate's other readings: two A6 rivals, A5's pace, provenance value, where a pedigree pays, and seeded masters. Gate 5 T5 is now kept (a1 R-3 fixed).

### C0 (c)
Era.
Met: yes
> E: gates/gate-25_skins_wear_provenance.md L601: "Era 1: nothing of Patina (XG-055, XG-097"
> E: gates/gate-25_skins_wear_provenance.md L393: "each RSK row is one of them; Gate 12 B2a"
In Era 1 only grounded finds show, as goods: district rubbings and meteorite pieces. Every SKN row is Era 2 from Day 1, under Gate 8's rows for XG-055, XG-097 and XG-105. The one GDD item the gate touches, DOC-04 19.4 row 113 (roaming skins), is in every RSK row's doc04_row.

### C0 (d)
Numbers.
Met: no
> E: gates/gate-04_economy_model.md L349: "Finishes | $1k to $500k | each | Any cash"
> E: gates/gate-25_skins_wear_provenance.md L253: "of the row's price: always above every resale share (at most 70%)"
> E: gates/gate-23_arms_makers_trade.md L344: "Each price is under I1's 70% cap on a store-new piece"
Inside the gate the numbers add up:
- every price sits inside F085 to F087 through its band;
- F1's band counts, F3's lists and field 14's ranges match the rows;
- A6's 19%, field 10's hours, A13.6's example and walkthrough 29 all re-derive;
- A13.5's auction shares (60% to 70%) and A11's fence premium (at most +15 points, never above 70%) keep within I1.

The one mismatch with an earlier gate that prices the same thing is A13.7. It prices used pieces on the fences' shelves at 75% to 85% of the row's price, where Gate 23 D6 prices them under 70% (R-1). F2's lacquer claim is a small wrong statement (M-5).

### C0 (e)
Originality.
Met: yes
> E: gates/gate-25_skins_wear_provenance.md L275: "Marlin Blue (RSK.0003, version 1) | Rifle skin, gunsmith trade"
> E: gates/gate-25_skins_wear_provenance.md L680: "No real person, maker, model or trademark is named (A14 records the screen)"
No name is left that I believe is a real trademark, model name, catchphrase or franchise look. A14 records the screen, including the renames that fixed a1 R-4 (ED-517), and the near-hits are passed to Gate 3 (L821). My own screen of the names and art briefs found nothing further.

### C0 (f)
Limits.
Met: yes
> E: gates/gate-25_skins_wear_provenance.md L680: "No minor is shown, harmed, counted or named in any rule, row or line here"
> E: gates/gate-25_skins_wear_provenance.md L114: "No minor is ever in a fight (program R-8)"
R-8 holds:
- Notches count only adult hostiles and bosses.
- The Tweaker carrier is an adult.
- Troop 66 is never a champion, a carrier, a hunter crew or a rival, and its arms are never offered.

### C0 (g)
Ideas.
Met: yes
> E: gates/gate-25_skins_wear_provenance.md L599: "SB-069 carried, pending Rachel (A13; XQ-65); MI-158 held"
> E: working/ideas_session2.md L73: "Resale value is store-new times a condition share, never above 70% (I1)"
> E: working/ideas_session2.md L74: "Customization: engraving through MI-075's engravers adds a link to the chain"
H carries these ideas:
- SB-004 and SB-070, with every Fix;
- every MI idea that Gate 1 E lands here: MI-046, MI-075, MI-135 and MI-136;
- every MI idea that Gate 2's addendum lands here: MI-127, MI-147 and MI-149, with MI-158 held and its reason given;
- MI-077 and MI-162, through Gates 23 and 22.

I read the critics' Fix lines in the map ledger and each is applied:
- MI-075: the Moonglow Pavilion is named in full, and there is no Troop 66 champion.
- MI-135: masters are seeded among several hard copies.

a1 R-1 is fixed: SB-069 is carried in A13 under ED-289's working assumption, pending Rachel. Two of SB-069's own parts are neither carried nor given a reason (M-9). SB-069 is split, not adopted, so this is not a C0 (g) failure.

A13.7's arms at MI-077 break MI-077's canon. That falls under C0 (b) and R-1, not under carrying the idea.

### C0 (h)
Proposals.
Met: yes
> E: gates/gate-25_skins_wear_provenance.md L235: "SB-069 is split (2 Yes, 1 No) and with Rachel"
> E: gates/gate-25_skins_wear_provenance.md L791: "Is each roaming skin one copy a season"
Nothing pending is presented as decided:
- A13 is marked pending Rachel, and the gate says what happens if she votes it out (A13 is struck whole).
- K lists the open questions, XQ-106 to XQ-108, with working answers.
- XC-25 to XC-29 are Open, with working readings.
- Requests to the map thread go through field 18 and Gate 93.

### C0 (i)
Stands.
Met: no
> E: gates/gate-23_arms_makers_trade.md L509: "weapon skins change hands on its Era 2 rows; no arms are sold there"
> E: gates/gate-25_skins_wear_provenance.md L340: "Gate 23 L333, L352, L423, L506, L509 | Provenance value; MI-077's swap meet trades skins"
> E: gates/gate-05_progression_framework.md L203: "Buying never moves a rank except T6"
Passed Gate 23 does not stand as written. A13.7 sells arms where Gate 23 L423 and L509 say none are sold, and it prices fence-shelf stock above D6's 70% rule (R-1).

Every other passed gate the deliverable touches stands:
- Gate 5: T5 and L203 (ranks move by jobs only; a1 R-3 fixed).
- Gate 4: F085 to F087, I1, I6, I8 and I14.
- Gate 6: E and G.
- Gate 10: the schema (only minor cell values are wrong).
- Gate 11: A5, A6, B13 and B17 (two rivals and A5's pace are recorded as XC-25 and XC-26).
- Gates 17, 18, 19, 21, 22, 24 and 26: the rows named in applies_to exist, and each of their "set by Gate 25" lines is answered.

The sources cited are at their current versions.

### C0 (j)
Feel and presentation.
Met: yes
> E: gates/gate-25_skins_wear_provenance.md L656: "No competition (C0 j)"
Gate 25 holds no competition. Champions' skins are won in other gates' venues, and A8 routes each one to the gate that owns its venue (XQ-108), so the gate owes no broadcast list. Field 20 still names its one broadcast beat, Chop Radio's daily call that a Warm skin is out.

### C0 (k)
Troop 66.
Met: yes
> E: gates/gate-25_skins_wear_provenance.md L139: "Never Troop 66 (A6; XQ-11)"
> E: gates/gate-25_skins_wear_provenance.md L680: "Troop 66 is never a champion, a carrier, a hunter crew or a rival"
XQ-11's answer is followed everywhere Troop 66 could appear:
- hunter crews and rivals;
- champions (no Troop 66 crew holds a Boombox corner, MI-064's canon check);
- notches (no scout is counted);
- arms (Gate 10 E4).

### C0 (l)
No chores.
Met: yes
> E: gates/gate-25_skins_wear_provenance.md L682: "No cleaning, oiling or upkeep loop: wear is a look, never a penalty"
Wear is a look, with no upkeep. Refinish and seal are one visit each, the drum counts itself, and cutting a notch is optional and takes 2 s. The owner's jobs are deliveries and finds with a strategy in them (a route, a 2-hour clock, a dawn deadline), not chores.

### Required corrections
R-1. A13.7 (L253) contradicts passed Gate 23 and adopted MI-077, and no conflict entry records it (C0 b, d, i). It has NPC sellers offering pedigreed weapons:
- at the Sunday swap meet (MI-077), where Gate 23 L423 and L509 say no arms are sold;
- on the fences' shelves as Gate 23 D6's stock, at 75%, 80% or 85% of the row's price, where D6 L343 to L344 prices that stock under I1's 70% cap.

A later gate builds something different depending on which text it follows: Gate 23's D6 stock and D10 homes, Gate 81's swap meet (MI-077's spec), or Gate 92's sinks. A fix must show:
1. Where NPC sellers stand. Either put them somewhere no passed gate forbids selling arms (for example as lots offered through the Little Italy engraver's collectors' auction, or a dealer at a counter) and keep the swap meet to skins; or, if they stay at the fences, keep their asks under D6's 70% rule; or add an XC entry against Gate 23 L423 and D6, with an ED, for Rachel or Gate 92 to rule on.
2. For the pieces they sell: the condition (Gate 6 E's found-gear roll or a stated grade), the colour of the cash and of the piece (I8), papers and history odds (as D6 states them for its stock), and the stock count and redraw.
3. The claim that buying to resell always loses, proved again at the new asks. If the ask drops under 70%, the appraisal fee and the 1-in-3 forgery rate can carry it.
4. ED-514, and field 10's C2.4 line, updated if A13.7's venue changes.

### Minor findings
M-1. MAT.0031 and 0032 (star iron) have store NONE and sold_where None in E and in D's FD column (L394). Since M-13 of attempt 1, A8 L176 pays the forge work to a counter: any of Gate 23's nine arms counters or the three engravers. Gate 10 L264 to L265 makes store NONE only for things never sold at a counter. A fix names those counters in store, sets sold_where to Counter, and changes D's FD column to match.
M-2. The RS rows' name_check value, "Product names, screened under Gate 3 C1 to C3 (A14)" (D L388), is not a Gate 10 L254 status. A fix gives each RS row a status: Working (descriptive, Gate 3 A2), with the A14 screen noted. Gate 22 L129 does it this way after its own a1 M-2.
M-3. FIN.0203 is withdrawn in the text only (A8 L153, ED-515, Record L838). Gate 10 L51 and program R-6 keep a withdrawn row's ID with the status Not used. A fix keeps an SKN.FIN.0203 row in E with status Not used and notes naming FIN.0201, and counts it apart from the 88 live rows.
M-4. A9 L188 says Gate 18's rig and mount weapons are in WPN.HVY. They are WPN.EXP rows (Gate 18 L196), and Gate 17 (ED-353) puts no rig or mount weapon in WPN.HVY. A fix either drops the clause, since no roaming skin names WPN.EXP, or names the right family.
M-5. F2 L553 says lacquer wears faster than every TR row. FIN.0042 wears at 12 fights a grade, the same as FIN.0002 and 0003. A fix corrects the claim or the rate and adds the claim to F4's checked claims.
M-6. A12's Little Italy owner's job gives "a P2 lead (Gate 11)" every in-game day but names no Gate 11 source class and no truth rate. Gate 11 L80 decides every lead by its source's truth rate. A fix states the class and the rate (or makes the job's lead true by design and gives the reason), and says whether a source cap such as B15's one per week applies.
M-7. Spotters cost $10k a watch (A7 L137, ED-518), but Gate 11 B13's cost is the henchmen's wages, and F049 pays them $1k to $10k a day by tier. A fix says whether the $10k is the watcher's day wage or a fee on top of it. If it is on top, the fix records it against B13 for Gate 92.
M-8. FIN.0202 (A8 L154): MI-064 gives each crew its own one corner, so the rule's "holds the most of MI-064's 13 corners" has no meaning. The holder is also both "the seed's pick, so no guide names it" and named by Gate 72. A fix says Gate 72 names one corner champion per crew, the seed picks which of them holds the skin, and how that champion's claim is shown.
M-9. Two of SB-069's own parts are neither carried nor given a reason. One is its condition share ("Resale value is store-new times a condition share"; A13.5 pays a fixed share by tier, with only a coat-grade gate). The other is its engraving link ("engraving through MI-075's engravers adds a link to the chain"; every ENG row has provenance_chain NONE, and A11's list of links has no engraving). A fix carries each or records why it does not (for example: base resale belongs to Gate 23 D6).
M-10. A13.5's never-listed rule names only Gate 4 I14 and Gate 22. Gate 21's keyed faction rows on Issue are "Never sold (keyed to its faction; returned, never fenced)" (Gate 21 L201; Gate 23 L333). A fix extends the rule to every row whose resale is Never sold.

### Optional
O-1. Walkthrough 29 could add one step where the player buys an unappraised Pedigree and reads its gap. That would show in play the third C2.4 leg (A13.7's forgeries) once R-1 settles where NPC sellers stand.

### Earlier passed gates still stand
- Gate 23: no, as written. A13.7 contradicts L423, L509 and D6 L343 to L344 (R-1). Everything else Gate 25 takes from Gate 23 stands: D2's job pattern, D6's fence shares with A11's premium inside 70% (XC-27), the D10 homes, and L333 and L352 leaving provenance value to Gate 25.
- Gate 4: stands (F085 to F087, I1, I1a, I6, I8, I14; the auction never pays above 70%).
- Gate 5: stands (T5 by the owner's jobs only, L203; a1 R-3 fixed).
- Gate 6: stands (G's choice rule and unique-kit line; E's found-gear condition read into wear grades).
- Gate 10: stands (schema complete; cell values M-1 to M-3).
- Gate 11: stands (A5 and A6 read through XC-25 and XC-26; B13's watch, with M-7; B15; B17).
- Gates 1, 2, 3, 8, 9, 12: stand (Gate 1 E's MI landings; Gate 2 C2 and the template; Gate 3's C1 to C3 screen, applied in A14; Gate 8's Found rows for XG-055, XG-097 and XG-105; Gate 9 X5; Gate 12's registers, to be marked at pass).
- Gates 17, 18, 19, 21, 22, 24, 26: stand. The rows named exist, and each "by Gate 25" line is answered (M-4 is a label only; M-10 is Gate 21's resale field).

### What I read
- The brief: reviews/gate-25/brief_a2.md.
- The checker: tools/check_gates.py.
- 00_program.md: sections 2, 3, 6 and 7.
- PATHS_IN_THIS_REPO.md.
- 01_roadmap.md: C0, S1 to S4, K1 to K4, entry 25 and entry 81.
- The deliverable, all 926 lines, at 2c4b408. My scripts parsed the 88 rows, checked the bands, the wear order, the ext keys and the field map, and swept 835 dollar cells in Gates 13 to 24 and 26 for shared prices.
- reviews/gate-25/findings_a1.md: in full. Every R, M and O item was checked against version 2.
- Gate 10: A1, A2, B1 to B5, C, D and E1 to E4.
- Gate 6: E and G.
- Gate 4: F080 to F089 and I1 to I14.
- Gate 5: T5 and L203.
- Gate 23: D2, D3, D6, D10, L423, L503 and L509.
- Gate 11: A2 to A11, the B table, B12 to B17 and J.
- Gate 7: C2 and F049.
- Gate 9: X5.
- Gates 16, 17, 18, 19, 21, 22, 24 and 26: the rows and lines that touch skins.
- Gate 2: C2, the template, the addendum and the version tables.
- Gate 1: B and E.
- Gate 3: the C1 to C3 headings.
- Gate 8: the XG-055, XG-097 and XG-105 rows.
- Gate 12: the C and G registers.
- cross_system_table.md: XL-095.
- 04_decisions_log.md: ED-289 and ED-502 to ED-519.
- working/conflict_register.md: XC-25 to XC-29.
- CROSS_THREAD_QUESTIONS.md: XQ-65 and XQ-106 to XQ-108.
- working/sandbox_idea_ledger.md: SB-004, SB-069, SB-070 and SB-074.
- working/ideas_session2.md: SB-069, SB-070 and SB-074.
- sources/map/map_idea_ledger.md: MI-046, MI-064, MI-065, MI-075, MI-077, MI-127, MI-135, MI-136, MI-147, MI-149, MI-158 and MI-162.
- sources/map/map_01_roadmap.md: Gates 68 and 70.
- working/held_reviews/ was ignored, as the brief says.

---
Verdict: REVISE
R-1. A13.7 sells pedigreed arms at the swap meet and on the fences' shelves at 75% to 85%, against passed Gate 23 (L423, L509, D6 L343 to L344) and MI-077, unrecorded: move or re-price the NPC sellers (or record an XC and ED), and state their pieces' condition, colour, papers and stock.
M-1. MAT.0031 and 0032: store and sold_where should name the forging counters (A8 L176), not NONE and None.
M-2. RS rows' name_check is not a Gate 10 status: use Working (descriptive), screened in A14.
M-3. Keep FIN.0203 as a Not used row naming FIN.0201 (Gate 10 L51, R-6).
M-4. A9 L188: rig and mount weapons are WPN.EXP, not WPN.HVY.
M-5. F2 L553: lacquer does not wear faster than every TR row (FIN.0042 ties at 12).
M-6. A12's Little Italy job lead: name its Gate 11 source class and truth rate.
M-7. The spotter's $10k a watch: say whether it is the B13 wage or a fee on top of it.
M-8. FIN.0202: reconcile the seed's pick, Gate 72's naming and MI-064's one corner per crew.
M-9. SB-069's condition share and engraving link: carry each or record why not.
M-10. A13.5: never list any row whose resale is Never sold, Gate 21 issue included.
