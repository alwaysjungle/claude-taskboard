Reviewed commit: 3bcae27556512c8e7c5bf42dffc19d764716ba0a
Deliverable: gates/gate-25_skins_wear_provenance.md
Critic: general-purpose subagent, Opus 5.5, max effort, launched 2026-12-10T17:07Z
Started: 2026-12-10T17:07Z
Finished: 2026-12-10T17:35Z
Tool calls: 89
Verdict: REVISE

### Criterion (1)
Met: yes
> E: gates/gate-25_skins_wear_provenance.md L298: "class; sub-family; layer | price (price_ref) | rarity | art_brief"
> E: gates/gate-25_skins_wear_provenance.md L612: "five families are written whole by this gate, serials 0001 to 0999"
K1 asks that every row has every field of the Gate 10 schema. A script parsed all 89 rows of E and found:
- 13 cells on every row, with no empty cell.
- All 13 `ext` keys on every row, in the same order: Gate 10's eight SKN keys plus ED-502's five, which are added under Gate 10 E1.
- NONE and PENDING tokens always standing alone.
- No duplicate id, name, art brief or price among the SKN rows.

D maps every one of Gate 10's 28 B2 core fields and 17 B3 gear fields to a column, to an `ext` key, or to NONE with a reason.

### Criterion (2)
Met: yes
> E: gates/gate-25_skins_wear_provenance.md L7: "in five families (FIN 53, MAT 11, ENG 10, NTC 3, RSK 12)"
> E: gates/gate-25_skins_wear_provenance.md L455: "Every family in C has rows"
K2 asks for complete coverage against the gate's own list. The script counts match L7 and F1 exactly:
- Families: FIN 53, MAT 11, ENG 10, NTC 3, RSK 12, total 89.
- Bands: K1 9, K2 21, K3 18, K4 10, E1 6, E2 2, E3 3, N0 1, N1 1, R0 18.
- All 14 sub-families in C have rows.

Every item in roadmap entry 25's deliverable is present:
- Materials (MAT) and finishes (FIN).
- Wear grades (A2) and kill notches (NTC, A5).
- Engraving at MI-075's engravers (ENG, A12).
- Provenance chains (A11).
- Section 7's roaming skins on MI-046's Pylon Line (RSK, A7).
- Skins won by play and exploration (A8; 55 rows).

The fault in the champions' rows comes from how MI-075 was read, not from a gap against the gate's own list, so it is judged under C0 (g) as R-2.

### Criterion (3)
Met: yes
> E: gates/gate-25_skins_wear_provenance.md L84: "and no skin changes any key of the weapon it is on"
> E: gates/gate-25_skins_wear_provenance.md L457: "the two cheapest coats wear fastest of any row"
**Stats.** No SKN row has a stat: rating_points, spread, trick and combat_stats are NONE on all 89 rows (checked). So nothing can leave Gate 6's ranges, and Gate 6 G's unique-kit line (Gate 6 L382) holds.

**Choice in each band.**
- Every priced row sits inside its band.
- Inside every sub-family (TR, CC, LQ, DP, GR, TP, SI, EN), wear_rate never falls as price rises. A dearer row wears slower or the same.
- A cheap, fast-wearing coat reaches Worked sooner, and with it the veteran tag (A6). That is a real trade-off, so no row is strictly better than another.
- Rows in the same band differ in look, layer or fit.

**Rows sampled:** FIN.0021, 0023 and 0026 (K1); MAT.0001 to 0003 (grips); FIN.0123 (K4 Mark, $177,000); ENG.0001 to 0010 (E1 to E3); the R0 rows.

The one false price claim (M-1) is a fault in the record, not in the choice.

### Criterion (4)
Met: no
> E: gates/gate-25_skins_wear_provenance.md L379: "SKN.RSK.0003 | Marlin Blue | RS; RS; Full"
> E: gates/gate-03_originality_bible.md L124: "a product or maker name fails if its one distinctive word"
> E: gates/gate-03_originality_bible.md L135: "Arms houses, gunsmiths, engravers | Firearms and ammunition makers"
**Marlin Blue fails.** It is a rifle skin (it fits WPN.RFL and WPN.HVY) sold in the gunsmith and engraver trade. "Blue" is a colour and a gun-finish word (bluing), so the one distinctive word is "Marlin". Marlin is a real firearms maker's mark in the same trade, and Gate 3 C2 screens engravers against firearms makers. The name fails C1.1's shared-word rule and reads like that maker's factory finish. C0 (e) makes this Required (R-4).

**The other new names are unscreened.** The twelve roaming skins, the three engravers' people and the grip stall are left as "working names for Gate 3's screen" (field 1; L652). No C1 searches or C3 result lines are recorded, so the gate cannot show that they pass. My own screen found no other fail, but these near-hits should be recorded:
- Jawbone: a former consumer-electronics brand. Different trade, and an ordinary word.
- Transformer Burn: an ordinary electrical word, shared with a famous toy and film franchise.
- Ringmaster: a generic word.
- Ottavio Brusca: the surname is shared with a notorious real Mafia killer, and here it belongs to a Little Italy engraver.

### Criterion (5)
Met: yes
> E: gates/gate-25_skins_wear_provenance.md L84: "No skin changes a combat stat."
> E: gates/gate-25_skins_wear_provenance.md L616: "Acceptance (5): no skin changes any combat stat, part step, noise, trace, Legality, frisk or competition card"
All combat fields are NONE. No skin changes any of these: a weapon key, a Gate 24 step, noise, a tracer's trace or seen_m, Legality, a frisk, or a competition card. Gate 6 G's line is quoted.

The one effect is the veteran and local tags' 10% chance that a street-tier crew backs down (A6 L88). It is written as a rule (ED-506) and:
- acts only before a fight, never during one;
- never applies in a competition;
- never applies to bosses, champions, hunters or rivals;
- belongs to Gate 77, which owns the tags.

That is the "unless a rule says so" clause used as written. Whether the two tags stack is M-9.

### Criterion (6)
Met: no
> E: gates/gate-25_skins_wear_provenance.md L481: "Outcome measure: roaming skins held Settled (of 12) and district Marks held (of 9)."
> E: gates/gate-02_pillars_and_template.md L134: "Strike every stat from field 10. If fewer than three skills are left, the test fails."
> E: gates/gate-02_pillars_and_template.md L130: "Each spec names one outcome measure (field 10)."
S1 asks for the Gate 2 template in full. All 29 fields are present in G, and field 8 passes C1 (Seen, Done, Learned).

Field 10 fails Gate 2's C2 test as Gate 2 writes it:
- It lists holdings (four Settled skins, two Marks, an engraving, a chain) and names no mastery skill, so step 1 of the test leaves zero skills.
- It names two outcome measures, not one.
- It converts nothing into a measure.
- It does not show what the best players are still learning at hour fifty (C2.4).

The skills already exist elsewhere in the gate, so the fix is to write field 10, not to design anything new. They include:
- C's skill for each sub-family.
- A7's race against two rivals' 20-day clocks and their false leads.
- The climb to the seeded masters.
- Choosing which jobs will Settle a Warm skin with the fewest ambushes.
- Spotting forged links.

Field 15 cites C0 (j). Gate 2's addendum (L455) lets a system with no contest mark C2.3 "not applicable", and field 15 should say exactly that. Field 11 also lacks the hours to each tier (M-17).

This is Required (R-5) because S1 is an acceptance criterion and Gate 28 reads field 10's measure (field 26).

### Criterion (7)
Met: yes
> E: gates/gate-25_skins_wear_provenance.md L45: "is one fight in which the weapon is fired or swung"
> E: gates/gate-25_skins_wear_provenance.md L539: "Coat (factory), Grip (factory), Engraving (none), Count (none)"
S2 asks that every rule and number is precise enough to build and tune. The rules carry their numbers:
- A use is defined as one fight.
- wear_rate is set per row, 6 to 60 fights a grade.
- Refinish costs 30%; a seal costs 10% or $2,650.
- Fitting times are given.
- A notch takes 2 s, 30 are shown, and the drum counts to 9,999.
- Each crew sends at most one hunter team of four every 2 in-game days, within an hour of the broadcast.
- A skin Settles after 5 jobs.
- A fence pays +5 points per link, at most +15, never above 70%.
- A forged link is spotted 1 time in 3.
- Spotters cost $10k, at most 2.

The gaps are small and change no other gate's design:
- Factory layers have no wear_rate (M-3).
- Whether the two tags stack is unstated (M-9).
- The spotters' unit does not match B13 (M-5).
- Skins can Settle through C.8 events (M-4).
- Who is paid for star iron is unclear (M-13).

### Criterion (8)
Met: yes
> E: gates/gate-25_skins_wear_provenance.md L584: "XG-055 Roaming weapon skins (19.4 row 113) | Era 1 Nothing; Era 2 Found"
> E: gates/gate-25_skins_wear_provenance.md L588: "GP-07 Skins that move | Which skins roam, who carries them, which are contested"
Gate 12's register gives Gate 25 these rows: XG-055 (shared with 11), XG-097 (shared with 24), XG-105 (shared with 33, 80, 81 and 86), XG-137 (C0 l) and GP-07. H carries each one, says where and how, and marks it to be closed for Gate 25 when the gate passes. That is how the register handles Gates 24 and 26 (Gate 12 L270, L309). XL-095 is also carried. GP-16 (Gate 12 L475, Gates 23 and 25) is covered by A11 but not listed (M-11).

### Criterion (9)
Met: yes
> E: gates/gate-25_skins_wear_provenance.md L537: "first fifteen minutes (S4)"
> E: gates/gate-25_skins_wear_provenance.md L550: "Hour 52. Skin card on their main rifle: star-iron full skin (Carried)"
Both walkthroughs are timed, go step by step, and show the layers in play.
- The new player buys a coat, cuts notches, hears a lead, sees the pylon and takes a rubbing.
- The expert reads the wall, sets spotters, burns the shack and fights both crews until Jawbone Settles. They then complete a Mark, meet the local tag, and fence a grave pistol at 50 + 10 = 60%, under 70% (checked).

There are two slips, both Minor:
- Walkthrough 28, step 9: FIN.0021 moves to Light after only the second fight described, though its card says 6 fights a grade (M-6).
- Walkthrough 29, step 2: spotters are set on "the next likely stops", which Gate 11 B13 does not allow (M-5).

### C0 (a)
Met: yes
> E: gates/gate-25_skins_wear_provenance.md L477: "The player walks into the Iron Cradle pinstriper"
> E: gates/gate-25_skins_wear_provenance.md L483: "Beside them, doors that money does not open: a master rubbing (climb)"
Every R-4 layer is written concretely, with named rows, prices, times and counts:
- C gives each sub-family's feel, skill, economy and era.
- G gives minute one (field 8), hour ten (9), hour fifty (10), customization (12), stakes (13), money (14), links (22) and Era 1 (23).

The hour-fifty layer has a concrete measure but fails Gate 2's C2 test. That fault belongs to S1 (R-5).

### C0 (b)
Met: no
> E: sources/map/map_idea_ledger.md L1306: "Every venue of Gates 68 and 70, plus the ladders of MI-064, MI-065, MI-073 and MI-085"
> E: gates/gate-05_progression_framework.md L203: "Buying never moves a rank except T6 (what a house counts)"
> E: sources/map/map_idea_ledger.md L2280: "The seed picks one master copy in each family, crisp and unworn."
There are two contradictions with no conflict-register entry:
- A12 lets rep move "by spend", which contradicts passed Gate 5 (R-3).
- MI-075's venues, which are map gates, are read as sandbox gates, and one champion is written twice (R-2).

I found no contradiction with story canon or Rachel's rulings. Seasonal copies meet the "no one time events" ruling (XQ-106), and Troop 66 and R-8 hold.

MI-135 says one master per family. Gate 25 makes it three masters per district, with the Mark needing all three. The gate cites critic C's Fix for this (H L575), and it is a fair reading, but it is not recorded as a reading for Gate 93 (M-8).

XC-25 to XC-27 are logged and applied as written.

### C0 (c)
Met: yes
> E: gates/gate-25_skins_wear_provenance.md L469: "Era 1: nothing of Patina"
> E: gates/gate-25_skins_wear_provenance.md L104: "never in a competition venue, never in Era 1"
- Every row carries era_2 and its DOC-04 row; the RSK rows carry row 113 (ED-509).
- Gate 8's XG-055, XG-097 and XG-105 (Era 1 Nothing, Era 2 Found) are followed.
- The two Era 1 finds (rubbings and meteorite pieces) are grounded goods, and their cut waits for Day 1 (Gate 8 A6).
- No rival runs and no hunter comes in Era 1 (Gate 11 A9).

### C0 (d)
Met: yes
> E: gates/gate-04_economy_model.md L349: "Finishes | $1k to $500k | each | Any cash"
> E: gates/gate-25_skins_wear_provenance.md L613: "Ladders: finish K1 $1,000 to $4,999, K2 $5,000 to $24,999"
> E: gates/gate-19_less_lethal_tools_improvised.md L261: "Sedative dart load, G2 (one hunt) | CP | SD | $1,720"
What matches:
- The ladders sit exactly on F085 ($5k drum), F086 ($1k to $500k) and F087 ($10k to $2M).
- Every priced row is inside its band (script).
- The fence premium stays inside I1's 70% and matches Gate 23's ED-434 shares: pawnshop 30 + 15 = 45; the Alibi's bartender and the Salvage Cathedral 50 + 15 = 65; Frostline 70 + 0.
- No-cash prizes are never sold (I14).
- Field 14's ranges match the rows.

Two number faults, both Minor:
- FIN.0026's $1,720 equals Gate 19's HNT.CAP.0002, so the claim that no price is shared (L3, L411, F4 check 3, ED-503) is false (M-1).
- MAT.0001 to 0003 resell at 70%, but I1 pays 40% for gun parts you remove (M-2).

### C0 (e)
Met: no
> E: gates/gate-25_skins_wear_provenance.md L379: "SKN.RSK.0003 | Marlin Blue | RS; RS; Full"
> E: gates/gate-25_skins_wear_provenance.md L652: "screen the working names: the three engravers and their people"
- "Marlin Blue" contains what I believe is a real firearms maker's trademark (R-4; see Criterion (4)).
- No screen is on record for the other new names.
- One look comes close. FIN.0023 offers lime panels on a dark body for the cordless nail gun and the chainsaw. Gate 19 sent these colours here as "never a maker's" (Gate 19 L511). Hi-vis lime is a generic safety colour, so I do not count this as a franchise look and sort it Minor (M-10).

### C0 (f)
Met: yes
> E: gates/gate-25_skins_wear_provenance.md L529: "No minor is shown, harmed, counted or named in any rule, row or line here"
> E: gates/gate-25_skins_wear_provenance.md L76: "no Troop 66 scout is ever counted or shown"
R-8 holds:
- Counts take only adult hostile NPCs and bosses.
- The Tweaker carriers are adults.
- No minor appears in any rule, row or line.
- Troop 66 is never a champion, carrier, hunter or rival, and no scout is ever counted.

### C0 (g)
Met: no
> E: 04_decisions_log.md L325: "each split idea is carried by its gate"
> E: gates/gate-25_skins_wear_provenance.md L567: "Considered, held | Nothing depends on it."
> E: sources/map/map_01_roadmap.md L181: "Every GDD sub-game (bowling, darts, Concrete Jam, the dojos, Smelter Pit, Death Race, Cradle Carnage, Citizen Strike, Project TOMORROW, street racing)"
> E: gates/gate-25_skins_wear_provenance.md L114: "Rows are written for the five places MI-075 names; the champions of Gate 68"
Carried, with their Fix lines:
- SB-004, with critic C's engravers Fix and critic A's original materials.
- SB-070, with critic C's jobs-worn Fix and critics A and B's NPC-only theft.
- MI-046, with Gate 11 A5 and B17 unchanged; critic B's scale Fix was done at Gate 11.
- MI-075's engravers and trophy recipes, with critic A's Troop 66 Fix and critics B and C's Moonglow Pavilion Fix.
- MI-135, with critic C's Fix.
- MI-136, MI-127 and MI-147, MI-149, MI-162, MI-077's grip stall, and SB-007's tracer colour.
- MI-158 is held for Gate 48. The declined SB-002 and SB-005 are considered and recorded.

Two failures:
- SB-069 is held, but ED-289 and XQ-65 say Gate 25 carries it (R-1).
- MI-075's venue scope is misread, and its champions' rows count one champion twice (R-2).

### C0 (h)
Met: yes
> E: gates/gate-25_skins_wear_provenance.md L631: "Is each roaming skin one copy a season"
> E: gates/gate-25_skins_wear_provenance.md L152: "are split and with Rachel; nothing here depends on them"
- XQ-106 (Rachel), XQ-107 (Rachel; Gate 11's owner) and XQ-108 (venue gates; map thread) each carry a working assumption.
- MI-158 is held.
- SB-069 is marked as waiting on Rachel.
- The engraver and grip-stall sites are left to the map thread.

Nothing that is waiting is shown as decided. Under ED-289, SB-069 should be carried and marked pending rather than held; that is judged under (g) as R-1.

### C0 (i)
Met: no
> E: gates/gate-25_skins_wear_provenance.md L156: "rep by spend and the owner"
> E: gates/gate-05_progression_framework.md L203: "Buying never moves a rank except T6 (what a house counts)"
> E: gates/gate-23_arms_makers_trade.md L289: "One job per counter, by kind (each open from Day 1)"
Gate 5 does not stand as Gate 25 uses it (R-3).

Every other passed gate it touches still stands, some with Minor reference or wording faults:
- Gate 4: F085 to F087, the I1 cap and I14 hold (M-2).
- Gate 6 G: the unique-kit line is kept word for word.
- Gate 7: the B4 drop rules are cited as E (M-7).
- Gate 8: Found status and A6 grounded finds hold.
- Gate 9: X5 is unchanged (wording, M-12).
- Gate 10: ED-502's keys are added under E1.
- Gate 11: A5, A6, B13 and B17 are unchanged (XC-25, XC-26; spotter wording, M-5).
- Gates 13 to 22 and 26: no row moves (ED-316). The tracer rows AMO.RFL.0024, AMO.RFL.0033 and AMO.HVY.0023 exist and are Gate 26's only tracers.
- Gate 19: its four colours are honoured (M-10).
- Gate 22: legends take skin and engraving (M-14).
- Gate 23: D6 base shares are unchanged, and the premium stays inside the cap.
- Gate 24: L22's engraver holds, and parts take the coat free.
- Gate 32: M-16.

ED-502 to ED-513 break no passed gate. The one exception is A12's T5 wording, which ED-513 leans on (R-3).

### C0 (j)
Met: yes
> E: gates/gate-25_skins_wear_provenance.md L471: "Echoed: wear that shows each fight on the model; notches cut by hand"
> E: gates/gate-25_skins_wear_provenance.md L505: "(A7). No competition (C0 j)."
Field 5 names the feel reference and says how the gate delivers it. Gate 25 holds no competition: champions' skins are won inside other gates' competitions, and those gates carry their own broadcast moments. Field 20 still lists Chop Radio's daily Warm broadcast. See O-1.

### C0 (k)
Met: yes
> E: gates/gate-25_skins_wear_provenance.md L114: "No Troop 66 member is ever a champion whose skin is taken"
> E: gates/gate-25_skins_wear_provenance.md L101: "Never Troop 66 (A6; XQ-11)."
The gate follows XQ-11's answer through Gate 11 A6. Troop 66 is never a rival crew, a hunter, a carrier or a champion whose skin is taken, and no scout is counted (A5). MI-075 critic A's Fix is applied.

### C0 (l)
Met: yes
> E: gates/gate-25_skins_wear_provenance.md L531: "No cleaning, oiling or upkeep loop: wear is a look, never a penalty"
There is no upkeep loop:
- Refinish and seal are single visits with a stated payoff: keep a look, or let it age into the veteran tag.
- Notching is optional and takes 2 s.
- Spotters are optional.
- The climb to the masters is exploration that pays off in a crisp cut, a Mark and the local tag.

### Required corrections
R-1. SB-069 Pedigree Tickets is held, not carried as ED-289 and XQ-65 record (C0 g).
- ED-289's working assumption: "each split idea is carried by its gate with the No's fix applied", marked pending Rachel. XQ-65 tells Rachel it is "Carried by Gates 23, 25 and 24".
- Gate 23 held SB-069 and left provenance value to Gate 25 (Gate 23 L333, L352, L503). Gate 15 L222 says that proving provenance belongs to Gates 23 and 25.
- Gate 25 marks it "Considered, held" (H L567; L20; A11 L152). It carries only the critics' Fix lines and a 1-in-3 forged-link check.
- So no gate carries SB-069's appraisal (fees and wait), its pedigree tiers, its week-long collectors' auction, or NPC sellers' forged pedigrees. SB-070's "Settled skins raise Pedigree" then has nothing to raise.
- The program's practice is to carry split ideas: SB-074 was carried by Gates 15, 16 and 24 (ED-328, ED-337, ED-465).
- Later gates would build differently (Gate 77's Read, Gate 89's wall, Gate 92's economy), so this is Required.

A fix must show:
- SB-069 carried in A11 (or a new section), with a number for each part: who appraises, the fee, the wait, the tiers, the auction, and the forgeries.
- All three critics' Fixes: fences pay inside I1's cap; no premium for the seller's own links; a self-notched gun never sells above new.
- Every payment checked against Gate 4 I1 and I8 (inside the 70% cap, or an XC logged).
- The idea marked pending Rachel (XQ-65) in H, J and the text, with SB-070's pedigree line wired to it.
- Or, if it cannot be carried here, a logged ED giving the reason and naming the gate that will carry it, with XQ-65's working assumption updated.

R-2. MI-075's venue scope is read in the wrong numbering, and one champion has two rows (C0 g, C0 b).
- C0 (g) says an MI idea's "Where it lands" names map gates. MI-064 and MI-065 use the same map numbering.
- In the map roadmap (L181, L183), map Gate 68 is every sub-game venue: bowling, darts, Concrete Jam, the dojos, Smelter Pit, Death Race, Cradle Carnage, Citizen Strike, Project TOMORROW, street racing and the Bolt Club. Map Gate 70 is the four Cradle Carnage arenas and the Smelter Pit.
- Gate 25 sends its ask only to sandbox Gate 68 (Project TOMORROW: the mech) and sandbox Gate 70 (the dojo circuit): A8 L114, ED-511, XQ-108's To column (L633) and L651. Gate 1 E sends MI-075 only to Gates 25 and 76, so the other sub-game and arena gates will build their champions without a skin.
- FIN.0201 (the Moonglow Pavilion's champion) and FIN.0203 (the champion at the top of The Ladder) are one person: The Ladder's Final is danced at the Moonglow Pavilion (map ledger L1162).
- FIN.0202's "Boombox Corners champion" is undefined: MI-064 has 13 corners with crowd judging.

A fix must show:
- The routing in A8, ED-511, XQ-108 and the L asks addressed to the sandbox gates that own each venue of map Gates 68 and 70 (or the map thread asked to map them), keeping ED-511's assumption that rows come later.
- One row per champion: either name and place a separate Pavilion champion, or merge FIN.0201 and FIN.0203 and amend ED-511.
- A definition of who holds Boombox Corners' skin.

R-3. The engravers' T5 rank route contradicts Gate 5 and has no owner's job (C0 i, C0 b).
- A12 L156 says rank moves "by spend and the owner's jobs, as T5 says".
- Gate 5 L203 says buying never moves a rank except under T6, T8 and T16. T5 moves only through the owner's jobs or wins in that hobby (Gate 5 L88).
- Gate 23 wrote one owner's job per counter (L289), and its D10 gives only homes. Gate 25 writes no job for the Little Italy engraver, the Chinatown lacquer workshop, the Iron Cradle pinstriper or the grip stall, and none of them has a contest.
- So 14 rows have a door that the rules cannot open, or one that Gate 5 forbids:
  - At Regular: FIN.0007, 0042, 0051; MAT.0004, 0005, 0021 to 0023; ENG.0006, 0007.
  - At Friend of the House: MAT.0024; ENG.0008 to 0010.

A fix must show:
- "By spend" removed.
- One owner's job per engraver (and for the grip stall if it ranks), by kind and open from Day 1, as Gate 23 L289 does.
- Field 11 and both walkthroughs consistent with those jobs, including hour ten's "At Known with one engraver".

R-4. "Marlin Blue" (SKN.RSK.0003) fails Gate 3's shared-word rule (K4, C0 e).
- Its one distinctive word is a real firearms maker's mark in the same trade (Gate 3 C2). With "Blue" (bluing) it reads as that maker's factory finish on a rifle.

A fix must show:
- A new name that contains no firearms or ammunition mark. The marlin carrier can stay in the text.
- Gate 3 C1 searches and C3 result lines for the new name and for the other new names: the twelve roaming skins, Ottavio Brusca, Hu Ling-Fei, Ruthie Szabo and the grip stall.
- Near-hits recorded: Jawbone, Transformer Burn, Ringmaster, Brusca.

R-5. Field 10 fails Gate 2's C2 test, so S1 is not met (Criterion 6).
- Field 10 names no mastery skill, gives two outcome measures and converts nothing. Step 1 of the C2 test therefore fails.

A fix must show, in field 10:
- Three or more mastery skills that are not stats (inputs, decisions or knowledge), each saying how it is expressed and measured.
- One outcome measure, or a stated rule that combines the two into one.
- Each skill's edge converted into that measure.
- What the best players are still learning at hour fifty (C2.4).

And in field 15: C2.3 marked "not applicable" with Gate 2's reason (no contest, addendum L455), or a converted kit gap.

### Minor findings
M-1. FIN.0026's $1,720 equals Gate 19's HNT.CAP.0002 ($1,720). So the claim that no price is shared except the drum (L3, L411, F4 check 3, ED-503) is false. Move FIN.0026 by the smallest free step and rerun the script against Gate 19.
M-2. A11 L152 sells MAT.0001 to 0003 back at "Gate 4 I1's store-new 70%". But 70% is I1's cap, not a rate, and I1 pays 40% for gun parts you remove (Gate 4 L490; Gate 12's GP-16 cites it). State which I1 family grips belong to and use that family's rate.
M-3. Factory (unbought) coats and grips have no wear_rate or starting grade. Yet the veteran tag (coat Worked), the fence premium ("only at Carried or worse", ED-508) and walkthrough 29 step 8 (a grave pistol's own coat at Worked) all read a factory coat's grade.
M-4. Settling counts "a completed contract, heist or C.8 event" (L107), but hunters never enter a competition venue (L104). Five quick C.8 events within two in-game days can Settle a Warm skin with at most one ambush per crew, which weakens SB-070's risk. Count C.8 events only where hunters can reach the player.
M-5. Spotters cost "$10k a week" (A7 L99, field 14), but a Gate 11 B13 watch lasts one in-game day on a P3 site that a lead names. Walkthrough 29 step 2 also sets spotters on "the next likely stops", which B13 does not allow. Restate the unit and the site as B13 has them.
M-6. Walkthrough 28 step 9 moves FIN.0021 (6 fights a grade) to Light after only the second fight described. Add the missing fights or change the step.
M-7. A7 L105 cites "Gate 7 E's drop rules", but the drop rules are Gate 7 B4 (L138 to L146). Field 24 and A5 also cite Gate 7 D1 for "no minor in a fight", but D1 is about carrying; cite R-8 instead.
M-8. MI-135 says one master per family and that a district's full set gives the Mark. Gate 25 uses three masters per district and requires all three for the Mark (A8 L115; H L575). Record this as a stated reading of critic C's Fix (in J or as an XC) so that Gate 93 places the masters by a written rule.
M-9. The veteran and local tags each give a 10% chance to back down (A6 L88). Say whether they add up (20%) or roll separately (19%).
M-10. FIN.0023 offers lime panels on a dark body for the cordless nail gun (0081) and the chainsaw (0079). Gate 19 L511 sent these colours here as "never a maker's", and lime on a dark cordless tool comes close to a power-tool maker's trade dress. Drop lime for 0079 and 0081, or record it as a near-hit.
M-11. GP-16, "Second-hand arms and provenance" (Gate 12 L475: Gates 23 and 25), is missing from H and field 3, though A11 covers it. List it and mark it for Gate 12 G.
M-12. A11 L151 makes "a weapon on the wall wearing a champion's skin" the item a raider can take under X5. Field 21 makes the skin the item. A kept skin moves at any bench (A4), and Gate 9 L490 never lets a raider carry equipment off. Name the skin (in its case) as the wall item and say the weapon stays.
M-13. The star-iron rows (MAT.0031 at $15,250 and MAT.0032 at $96,500) have a price but store NONE, and they are forged at any bench. Say who is paid, or mark them not cash.
M-14. Gate 22 L384 gives legends "No wear, no repair, no Bench, no Mk; skin and engraving only". A9 lets legends take every layer, and skins wear. State that a skin's grades on a legend change only its look and are not Gate 6 E's wear.
M-15. The RSK rows are marked rarity "Limited" (Gate 10: a fixed count), but a new copy is issued every season. State the count per season or use another term. Check FIN.0301's caleta gold the same way.
M-16. Gate 32 L85 cites "(Gate 25)" for a belt's look (leather, nylon, Bates white). B2 does not say whether belt looks are SKN rows or Gate 33's costume skins. Add the hand-off.
M-17. Field 11 gives the ladders but not the hours to each tier for the casual, steady and grinder play styles, which Gate 2's template asks for (Gate 2 L69, Gate 12 note ED-228).
M-18. The RSK rows fit WPN.RFL and WPN.HVY by family code. A9 and ED-513 exclude rig and mount weapons only from the fit groups. Restate that exclusion for the RSK rows.

### Optional
O-1. Give the venue gates one broadcast beat for a champion's skin changing hands: the venue's case emptied, a commentator's line. Gate 74's template could use it.
O-2. Minute one (field 8) could show the first visible scuff after the first fight, so wear is taught in the first session.
O-3. MI-077: let used bought coats and engravings, with their chains, change hands at the swap meet, not only grips.
O-4. The trophy-recipe rows (MAT.0021 to 0024) could start a chain with the player's own hunt. It would carry no value (A11) but would give the Codex wall its story.

### Earlier passed gates still stand
They stand, except Gate 5:
- Gate 5's T5 rule ("buying never moves a rank") is contradicted by A12's "rep by spend", and the gate's rank doors depend on it (R-3).

Gates that stand, with a Minor wording or reference fault to fix on the ledger:
- Gate 4 I1 (M-2), Gate 7 (M-7), Gate 9 X5 (M-12), Gate 11 B13 (M-5), Gate 19 (M-10), Gate 22 (M-14), Gate 32 (M-16).

Gates that stand with nothing to fix:
- Gates 2, 3, 6, 8, 10, 12, 13 to 18, 20, 21, 23, 24 and 26 (no row of Gates 13 to 24 or 26 is changed; ED-316 holds).

New decisions ED-502 to ED-513, XQ-106 to XQ-108 and XC-25 to XC-27 are logged and need no change, except that ED-511's and XQ-108's routing is wrong (R-2) and ED-513 relies on A12's T5 wording (R-3).

### What I read
**Program and records (paths relative to P = projects/fortuna-bay/era2-sandbox/):**
- reviews/gate-25/brief_a1.md
- 00_program.md: sections 2, 3 and 7
- 01_roadmap.md: C0, the spec and catalogue acceptance, the Phase 2 preamble, entries 25, 68, 70 and 77, and the takeover note
- 04_decisions_log.md: ED-289, ED-328, ED-337, ED-465, ED-502 to ED-513
- CROSS_THREAD_QUESTIONS.md: XQ-65, XQ-106 to XQ-108
- working/conflict_register.md: XC-25 to XC-27
- working/sandbox_idea_ledger.md: index; SB-004, SB-033, SB-065, SB-069, SB-070
- working/ideas_session2.md: SB-069, SB-070

**The deliverable:**
- gates/gate-25_skins_wear_provenance.md: all 757 lines. The 89 rows were parsed by script for cells, ext keys, tokens, bands, wear order, rank doors and duplicates.

**Earlier gates:**
- Gate 1 (E: MI-046, MI-075, MI-077, MI-135, MI-136; XG rows)
- Gate 2 (template, C1, C2, addendum)
- Gate 3 (A2, C1, C2, C3)
- Gate 4 (F085 to F087, I1, I1a, I8, I14)
- Gate 5 (T5, L203)
- Gate 6 (C.6, E, G)
- Gate 7 (B4, C2, D1, E)
- Gate 8 (A6, XG-055, 097, 105, 137)
- Gate 9 (X5, raids)
- Gate 10 (A1, A2, B1 to B4, C, D)
- Gate 11 (A5 to A9, B13, B17, J)
- Gate 12 (register; GP-07, GP-16)
- Gates 13 to 22, 24 and 26: row tables, scanned by script for price clashes and applies_to targets, and every Gate 25 mention
- Also Gate 15 L222, Gate 18's classes, Gate 19's colours and HNT rows, Gate 21 ED-406, Gate 22 L384, Gate 23 (D6, D10, the counters' T5 and owner's jobs, the SB-069 row, ED-434), Gate 32 L85, and cross_system_table XL-095

**Map sources (paths relative to projects/fortuna-bay/):**
- sources/map/map_idea_ledger.md: MI-046, MI-064, MI-065, MI-075, MI-077, MI-135, MI-136
- sources/map/map_01_roadmap.md: map Gates 68, 70, 75 and 77

**GDD:** Section 7 p13 and Appendix C.1, read through P/PATHS_IN_THIS_REPO.md and extracted to text in /tmp.

**How the review was done:**
- git diff against 3bcae27 shows that only the brief differs under projects/, so the files read match the reviewed commit.
- working/held_reviews/ was ignored, and /mnt/project-files/ was not used.
- My helper scripts are in /tmp/g25work, outside the repo.
- Nothing was edited or committed, and no memory was read or changed.
- The tool-call count spans a context reset, so it may be off by one or two.

Verdict: REVISE
R-1. Carry SB-069 as ED-289 and XQ-65 record (appraisal, tiers, auction, forgeries, all three Fixes, inside I1, pending Rachel), or log an ED saying why not and who carries it.
R-2. Route MI-075's venues to the sandbox gates that own the venues of map Gates 68 and 70; fix the FIN.0201 and FIN.0203 duplicate champion; define Boombox Corners' champion.
R-3. Remove "rep by spend" (Gate 5 L203) and write one owner's job per engraver and the grip stall, so the 14 rows at Regular and Friend of the House can be reached.
R-4. Rename "Marlin Blue" (a firearms maker's mark in the same trade) and record Gate 3 C1 and C3 lines for all new names, with near-hits.
R-5. Rewrite field 10 to Gate 2 C2: three or more measured non-stat skills, one outcome measure, conversions, hour-fifty learning; field 15 marks C2.3 not applicable.
M-1. FIN.0026's $1,720 is the same price as Gate 19's HNT.CAP.0002; move it and correct the no-shared-price claim.
M-2. MAT.0001 to 0003 resale: 70% is I1's cap; removed gun parts pay 40%.
M-3. Give factory coats and grips a wear_rate and a start grade.
M-4. Settling through C.8 events avoids the hunters; restrict it.
M-5. Spotters: align the unit and site with Gate 11 B13 (one day, a site a lead names).
M-6. Walkthrough 28 step 9 moves the coat to Light after 2 fights, not 6.
M-7. Cite Gate 7 B4 for drop rules (not E), and R-8 rather than D1.
M-8. Record the three-masters reading of MI-135 for Gate 93.
M-9. Say whether the two tags' 10% chances add up or roll separately.
M-10. FIN.0023's lime on a dark body for the power tools is a near-hit to a maker's trade dress.
M-11. List GP-16 in H and field 3.
M-12. Raids: make the skin, not the weapon, the X5 wall item, and say so consistently.
M-13. Star-iron rows: say who is paid, or mark them not cash.
M-14. Legends: skin wear is cosmetic, not Gate 22's "No wear".
M-15. RSK rarity "Limited" does not fit seasonal reissue; state a count per season.
M-16. Hand off belt looks cited by Gate 32 L85 (SKN or Gate 33).
M-17. Field 11: add hours to each tier for the three play styles.
M-18. Restate the rig and mount exclusion on the RSK rows' family fits.
