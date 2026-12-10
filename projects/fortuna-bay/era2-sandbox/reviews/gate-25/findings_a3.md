Reviewed commit: 0c8791298eb9b68ea3352c0ed549ad0abbe7bfe2
Deliverable: gates/gate-25_skins_wear_provenance.md
Critic: Claude Code general-purpose subagent, Opus 5.5, max effort, launched 2026-12-10T18:37Z
Started: 2026-12-10T18:37Z
Finished: 2026-12-10T19:04Z
Tool calls: 87
Verdict: PASS

### Criterion (1)
Met: yes
> E: gates/gate-25_skins_wear_provenance.md L419: "A script expanded all 88 live rows through this map: 28 B2 fields, 17 B3 fields and 13 ext keys on every row"
> E: gates/gate-25_skins_wear_provenance.md L417: "It is counted apart from the 88 live rows and sits outside every band, count and check in F."

I parsed E with my own script. It has 89 row lines: 88 live rows plus SKN.FIN.0203, which is a Not used row. Every line has 13 cells. The live rows split FIN 52, MAT 11, ENG 10, NTC 3 and RSK 12. All 89 lines carry the 13 ext keys in order, and there is no PENDING token. D's field map resolves all 28 Gate 10 B2 fields and all 17 B3 fields by class. Fields that other gates own resolve to NONE by rule. a2 M-1 to M-3 are fixed (L432, L426, L520). One label is off (M-8).

### Criterion (2)
Met: yes
> E: gates/gate-25_skins_wear_provenance.md L7: "in five families (FIN 52, MAT 11, ENG 10, NTC 3, RSK 12), in 14 sub-families (C)"
> E: gates/gate-25_skins_wear_provenance.md L354: "blued (FIN.0004), parkerized, read as a phosphate matte finish by kind (FIN.0002; ED-513)"

B1 maps every item of entry 25 to rows, and each of C's 14 sub-families has rows. SB-004's material list is placed item by item.

The twelve roaming skins use all six GDD carrier kinds. Each route has at least two kinds, and the Megalodon appears only on RSK.0004.

MI-135 gives 27 rows. MI-075 gives four champions, and its other venues are routed (L181 to L192).

Every applies_to ID I checked exists in its gate and matches. These include the three tracer rows of Gate 26, the duelling pair and the Golden Flintlock.

A grep of every passed gate found each Gate 25 hand-off answered in B2 with a row or a reason. The notable types still missing are optional (O-2).

### Criterion (3)
Met: yes
> E: gates/gate-25_skins_wear_provenance.md L586: "A skin has no points, so Gate 6 G"
> E: gates/gate-25_skins_wear_provenance.md L621: "829 dollar values (652 distinct) in the row lines of those thirteen gates"
> E: gates/gate-06_stats_kit_rating.md L378: "A dearer item of the same grade buys durability, provenance or looks, never more points"

No row has a stat, so Gate 6 G's ranges are never reached, and its unique-kit line (L382) is kept.

My band count matches F1: K1 9, K2 21, K3 18, K4 10, E1 6, E2 2, E3 3, N0 1, N1 1, R0 17. Every price sits inside F085 to F087.

No two SKN rows share a price. Across Gates 13 to 24 and 26, my script found the same 829 values (652 distinct) that the gate reports. Only two figures are shared:
- $5,000 (NTC.0002), which is F085's fixed drum price.
- $0 (NTC.0001), which is not a price.

In the sub-families I checked (TR, CC, LQ, DP, GR, TP, SI, EN), a dearer row never wears faster than a cheaper one. I sampled K1 to K3 and found no row strictly better than another at its price. a2 M-5 is fixed (L592).

### Criterion (4)
Met: yes
> E: gates/gate-25_skins_wear_provenance.md L308: "Every new name in this gate, screened on 10 December 2026 by Gate 3 C1"
> E: gates/gate-25_skins_wear_provenance.md L313: "No firearm, finish, ammunition or game-skin use of the phrase"

a1 R-4 is fixed: A14 has a C3 line for every new name.

I screened from my own knowledge, with no web searches. That covered the row names, the art briefs, the twelve roaming-skin names and the three people. Trademarked finishes are read by kind. I believe no name is a real maker, model, franchise term or catchphrase.

I agree with the recorded near-hits: Transformer Burn, Big Top, Ringmaster, Brignoli and lime. Pedigree is not recorded (M-9).

### Criterion (5)
Met: yes
> E: 01_roadmap.md L198: "Skins carry no combat stats unless a rule says so"
> E: gates/gate-25_skins_wear_provenance.md L145: "and no skin changes any key of the weapon it is on, any Gate 24 step, noise"
> E: gates/gate-25_skins_wear_provenance.md L149: "each tag gives that crew a 10% chance to back down instead"

A6 is the one stated rule. It works only before a fight. It never applies to bosses, champions, hunters or rivals, or in competitions (L150). The two tags roll separately, so a crew facing both backs down 19% of the time. Tracer colour changes no trace or seen_m (L219).

### Criterion (6)
Met: yes
> E: gates/gate-25_skins_wear_provenance.md L652: "Outcome measure: hours of play per roaming skin Settled"
> E: gates/gate-25_skins_wear_provenance.md L681: "Gate 25 is a system spec with no contest"

G fills fields 1 to 29.

a1 R-5 is fixed. Field 10 has four non-stat skills, each measured and converted; they add up to 7.7 h of 12 h, and I checked the sum. It also has one outcome measure and the C2.4 line.

Field 15 marks C2.3 not applicable, with Gate 2's reason. Field 8 passes C1's tests for cue, inputs, cheap start and pull. Three minor template gaps remain (M-5, M-6, M-7).

### Criterion (7)
Met: yes
> E: gates/gate-25_skins_wear_provenance.md L901: "Every rule has its number: wear rates per row and five grades (A2)"
> E: gates/gate-25_skins_wear_provenance.md L165: "each crew sends one hunter team of four adults, at most once every 2 in-game days per crew"

A2 to A13 give numbers a builder can use for every rule:
- wear, fees, fitting times, counts and tag odds;
- rivals and hunters, and Settling at 5 jobs;
- spotters at F049's wage, masters and the premium cap;
- rank doors, job counts and every Pedigree figure.

One cadence is a cap rather than a trigger (M-11).

### Criterion (8)
Met: yes
> E: gates/gate-25_skins_wear_provenance.md L905: "Gate 1 B gives Gate 25 XG-055 (25; 11), XG-097 (24; 25) and XG-105 (25; 33; 80; 81; 86)"
> E: gates/gate-12_foundations_integration.md L475: "Second-hand arms and provenance"

The links handed to Gate 25:
- Gate 12 C gives XG-055 (L228), XG-097 (L270), XG-105 (L278) and XG-137 (L309).
- Gate 12 G gives GP-07 (L466) and GP-16 (L475).
- The cross-system table gives only XL-095.

All are carried in H, XG-137 with the C0 (l) line. The marking is listed for the logging step at pass, as at every gate.

### Criterion (9)
Met: yes
> E: gates/gate-25_skins_wear_provenance.md L909: "each showing the layers in play"
> E: gates/gate-25_skins_wear_provenance.md L748: "$102,000 net of the fee, against $99,000 today at the Salvage Cathedral"

Walkthrough 28 gives ten timed steps, each with its cue. Walkthrough 29 gives eleven steps that show at least three field 10 skills and the customization choices. I checked the sums in steps 8, 9 and 11. Step 8 gives 60%. Step 9 gives $117,000 minus $15,000 = $102,000, against $99,000. Step 11 gives $40,800.

### C0 (a)
Met: yes
> E: gates/gate-25_skins_wear_provenance.md L406: "a $1,000 coat in any of 24 colours at the pinstriper, on in an hour"

The C depth paragraph and G fields 8 to 14, 22 and 23 make every layer concrete. Each layer has rows, prices, job counts, hours and limits.

### C0 (b)
Met: yes
> E: gates/gate-25_skins_wear_provenance.md L276: "which trades skins, costumes and powered shoes and sells no arms"
> E: gates/gate-23_arms_makers_trade.md L423: "No arms are sold there: its Era 2 trade is skins, costumes and powered shoes"

a2 R-1 is fixed. NPC sellers stand only at the consignment table (ED-533), so MI-077 and Gate 23 D6 stand as written. XC-25 to XC-29 record how adopted ideas read against passed gates. I found no contradiction left unrecorded. M-2 is an ambiguity, not a contradiction.

### C0 (c)
Met: yes
> E: gates/gate-25_skins_wear_provenance.md L396: "Rubbing: Era 1 open as a grounded find; cut: Era 2"
> E: gates/gate-08_era_line.md L100: "In Era 1 the player may follow the trail, find the thing, take it and keep it."

era_1 and era_2 follow Gate 8. Rubbings and meteorite pieces pass Gate 8 A6. RSK rows carry 19.4 row 113, and A8 cites rows 101 and 36. Nothing above the line shows in Era 1.

### C0 (d)
Met: yes
> E: gates/gate-25_skins_wear_provenance.md L288: "the 1-point gain is at most $15,000 (1% of $1,500,000), under the $50,000 fee"
> E: gates/gate-04_economy_model.md L483: "Pawnshop 30%, fence 50%, Frostline 70% (graded pieces only, I1a)"

Prices sit inside F085 to F087. Every payment is inside I1's cap and keeps its colour under I8.

I reworked the sums in A13.6, A13.7's loss proof and the walkthrough, and all hold. Up to $1.5M, no route nets more than the ask, with or without papers: the best unpapered fence pays 65%, and every graded fee outweighs its 1-point gain. Spotters cost F049's wage. Reference slips are listed in M-12.

### C0 (e)
Met: yes
> E: gates/gate-25_skins_wear_provenance.md L323: "but here it is the ordinary electrical word (arc-flash on a pylon"
> E: gates/gate-25_skins_wear_provenance.md L215: "lime panels on a dark cordless power tool come close to a power-tool maker"

I believe no name is a real trademark, model, catchphrase or franchise look. The near-hits are recorded with their reasons. M-9 is a missing record only.

### C0 (f)
Met: yes
> E: gates/gate-25_skins_wear_provenance.md L719: "No minor is shown, harmed, counted or named in any rule, row or line here"

R-8 holds:
- Only adults are counted, and carriers and hunters are adults.
- Nothing is on Stein Island or a seal site.
- No real person is named.

M-6 is a missing line, not a breach.

### C0 (g)
Met: yes
> E: gates/gate-25_skins_wear_provenance.md L759: "Settled after 5 jobs worn, days never count"
> E: working/sandbox_idea_ledger.md L455: "cap premiums so a self-notched gun never sells above new"
> E: sources/map/map_idea_ledger.md L2266: "Gates 77, 79 and 95, and every area sheet of Gates 21 to 58 names its ornament family"

- SB-004 is carried part by part. Its 20-times figure (XC-27) and its raid line (Gate 9 X5) are given reasons.
- SB-070 is carried with critic C's Fix (Settled by jobs).
- SB-069 is carried pending Rachel's vote, with all three Fixes. That fixes a1 R-1.
- Carried map ideas: MI-046, MI-075, MI-077, MI-127, MI-135 (XC-29), MI-136, MI-147, MI-149 and MI-162.
- MI-158 is held, as Gate 2 L429 rules.
- I found no other idea that lands on this gate. The declined SB-002 and SB-005 are considered (L784).

### C0 (h)
Met: yes
> E: gates/gate-25_skins_wear_provenance.md L258: "if she votes SB-069 out, A13 is struck whole and A11 stands alone"
> E: gates/gate-25_skins_wear_provenance.md L927: "XQ-106 to XQ-108 are working assumptions, not decided"

Pending items are marked as pending. Places go to the map thread as requests, and items for other gates are written as asks.

### C0 (i)
Met: yes
> E: gates/gate-25_skins_wear_provenance.md L928: "Gate 23 stands as written (version 3: L423, L509 and D6 untouched; A13.7)"
> E: gates/gate-05_progression_framework.md L203: "Buying never moves a rank except T6 (what a house counts)"

- Gate 5 T5 moves only through the owner's jobs, which fixes a1 R-3.
- Gate 23 D6 and Gate 9 X5 stand.
- Gate 11 is read through XC-25 and XC-26.
- Gate 22 L384's no-wear rule is kept.
- Gate 4 I1's cap is kept (XC-27, XC-28).

Fit-list details are in M-1.

### C0 (j)
Met: n/a
> E: gates/gate-25_skins_wear_provenance.md L929: "No competition added; skins feed no kit card"
> E: gates/gate-25_skins_wear_provenance.md L194: "is shown emptied and the commentator gives one line on it"

Gate 25 adds no competition and has no R-5 reference. A8 offers a broadcast beat to Gate 74 and the venue gates.

### C0 (k)
Met: yes
> E: gates/gate-25_skins_wear_provenance.md L175: "No Troop 66 member is ever a champion whose skin is taken (MI-075 critic A)"
> E: gates/gate-25_skins_wear_provenance.md L719: "Troop 66 is never a champion, a carrier, a hunter crew or a rival, and no scout is ever counted"

XQ-11's working assumption holds. No Troop 66 crew holds a corner (L177).

### C0 (l)
Met: yes
> E: gates/gate-25_skins_wear_provenance.md L721: "No cleaning, oiling or upkeep loop: wear is a look, never a penalty"
> E: gates/gate-25_skins_wear_provenance.md L246: "a false brief would cost a job with no choice in it, a chore (C0 l)"

Refinishing and sealing are one visit each, and notches are optional. The owner's jobs carry real choices and pay in rank.

### Required corrections
None. findings_a1 R-1 to R-5 and findings_a2 R-1 are fixed. I asked of each finding whether a later gate would build something different if it stayed as it is (XD-06), and none would.

### Minor findings

**M-1. Rig weapons in the fit lists.**
A9's ALL-WPN (L208) excludes only Gate 18's rig and mount weapons. Gate 21's RW rig weapons, WPN.FAC.0071 to 0077, are fired as Gate 18's RW rows. As written, though, they still take SKN coats, while Gate 18's rig weapons take Gate 66's armour (Gate 18 L196). The wording also leaves open whether VW counts as a mount weapon, though Gate 18 L196 says VW takes finishes.
> E: gates/gate-21_faction_scifi.md L110: "the driver or co-pilot fires them as Gate 18"

Fix: exclude Gate 21's RW rows too, or say why they differ. Name Gate 18's excluded classes, RW and MT.

**M-2. Gate 23 D6 used stock against A11's premium.**
Gate 25 never says whether D6's used pieces carry named links. D6 fences sell at 55% and 60%. Under A11, a fence pays up to 65% (L226) for named links when the coat is Carried or worse. If used pieces can carry named links, buying at one fence and selling at another pays up to 10 points. That breaks Gate 23 L344 (no buy-and-sell loop pays) and C.13.

Fix: say D6 stock carries no named link, or that A11 pays nothing on a piece bought used from a fence.

**M-3. Scrimshaw-ready.**
MAT.0003's art brief (L526) and F3 (L611) promise scrimshaw, but no row cuts it. ENG rows are cut on metal, and MI-154 lands at sandbox Gates 22 and 84.

Fix: drop the word, or add or route the cut.

**M-4. NTC.0003 adds no link.**
NTC.0003 (L547) is cut by the Little Italy engraver but adds no link. ENG rows do add SB-069's engraving link.

Fix: add the player's own link, which pays nothing, or give the reason.

**M-5. Field 26 telemetry.**
Field 26 (L723) lacks the values and effects that Gate 2 L97 asks for; only items (4) and (5) have values. It also omits field 10's outcome measure, which L652 says Gate 28 reads from field 26.

Fix: add the values and effects, and add the outcome measure.

**M-6. Field 24 limits lines.**
Field 24 (L719) is missing two lines:
- equal-opportunity satire, with the Real Deals played straight (Gate 2 L94);
- Gill Bates is never on Stein Island.

Its Era 1 science-fiction line is only in field 23.

Fix: add one line for each to field 24.

**M-7. No visible failure in field 8.**
Field 8 (L648) shows no visible failure, which Gate 2 C1.3 (L114) asks for.

Fix: show one readable failure, for example the booth refusing a row the weapon cannot take (A9).

**M-8. Resale token, and A4 against A11.**
D L436 writes 40%, but Gate 10's token is Parts 40% (Gate 10 L271). A4 L130 says replacing a grip removes it for good. That conflicts with A11 L232, where MAT.0001 to 0003 come off to be sold.

Fix: use the token, and say those grips come off only to be sold.

**M-9. Pedigree Ticket has no A14 line.**
Pedigree is a famous mark in another trade. Here it is used in its ordinary meaning, which makes it a near-hit under Gate 3 C1.1, and the name stands.

Fix: record the line.

**M-10. Champions' skins and Gate 4 I14.**
Champions' skins are no-cash prizes (L175). Gate 4 I14 (L508) binds no-cash prizes to the base that holds them. A kept skin rides on a carried weapon (A4 L131) and travels between worlds with it (Gate 9 A2 L45).

Fix: say how I14 reads for a fitted skin, and note it for Gates 9 and 89.

**M-11. Hunter cadence.**
A7 L165 sets a cap (at most once every 2 in-game days per crew), not a trigger. In walkthrough 29 step 5 (L744), only crew two arrives on day one.

Fix: state when a crew sends a team, and align step 5.

**M-12. Small references.**
- A13.7 (L278) and ED-533 cite F081 for $1,500,000. The row with that figure is F004; F081 is SB-002's price-mark map.
- By the gate's own figures (25 / 20), field 11's grinder reaches Family in 1.25 weeks, not about 1.5 (L670).
- The era_2 cell of ENG.0001 and 0002 names only Little Italy, though the pinstriper also cuts them (L242, L535, L536).

Fix: correct all three.

### Optional
- O-1. SB-070 says the Warm broadcast names who holds the skin, but the gate has it name the area. Record that reading.
- O-2. For Gate 28's gap list: hard chrome as a coat you can buy (only RSK.0007 has it), hydro-dip pattern coats, and handle wraps for edged weapons.
- O-3. Gate 11 could seed a Megalodon stop only while the boss is alive (Gate 4 I4).

### Earlier passed gates still stand
- Gates 1, 2 and 3 stand.
- Gate 4 stands; see M-10.
- Gates 5, 6, 7, 8 and 9 stand.
- Gate 10 stands; see M-8.
- Gates 11 and 12 stand.
- Gates 13 to 17, 19, 20, 22, 24 and 26 stand. No row or price moved, and I found no price clash.
- Gate 18 stands; M-1 is about naming only.
- Gate 21 stands. Keyed rows on Issue take no skin and bought-out rows do, which is how SB-067's leash reads (Gate 21 L417, ED-406). Its RW rows are M-1.
- Gate 23 stands. a2 R-1 is fixed and D6 is untouched. M-2 is a risk, not a breach.
- Gate 32 stands: belt looks go to Gate 33.

### What I read
I read everything at the reviewed commit; the working tree is the same apart from brief_a3.md. I edited and committed nothing. My scripts live only in /tmp, outside the repo.

- **Reviews:** reviews/gate-25: brief_a3, findings_a1 and findings_a2.
- **Program and roadmap:** 00_program.md sections 1 to 5a and 7. 01_roadmap.md: the header, C0, the K and S paragraphs, Phase 2 and entries 23 to 28.
- **Gate 25 version 3:** all 970 lines. I parsed it with my own scripts for row cells, ext keys, band counts, price clashes, wear order, applies_to IDs and the arithmetic.
- **Passed gates, whole or the cited parts:**
  - Gate 1 E; Gate 2 B, C and the addendum; Gate 3 A and C.
  - Gate 4 F rows, B and I1 to I14; Gate 5 T5 and L203; Gate 6 E and G.
  - Gate 7 D1 and F049; Gate 8 A6 and C; Gate 9 A2, X5 and L490.
  - Gate 10 A1, A2 and B1 to B5; Gate 11 A3, A5, A6, B13 to B17 and J; Gate 12 C and G.
  - Gates 18, 19 and 21; Gate 22 E6; Gate 23 D2, D3, D6 and D10; Gate 24 A4; Gate 26 tracer rows.
  - The cross-system table.
  - I grepped every passed gate (1 to 24, 26, 32) for Gate 25 hand-offs, and collected every dollar value in the row lines of Gates 13 to 24 and 26.
- **Ideas:** the sandbox idea ledger, ideas_session2, and SB-004 in Appendix D (sources/gdd/appendix_d_era2_sandbox_content_v1.md).
- **Map idea ledger** (sources/map/map_idea_ledger.md): MI-046, 064, 065, 075, 077, 127, 135, 136, 147, 149, 154, 158 and 162, and the 07:32Z ruling at L71.
- **Logs:** the conflict register; the decisions log (ED-502 to ED-535); CROSS_THREAD_QUESTIONS (XQ-65, XQ-106 to XQ-108); and XC-25 to XC-29.
- **PATHS_IN_THIS_REPO.md:** the path table, read last. It confirms the source paths I used.

Not read: the GDD PDF, Appendix C and the story plan doc exports. I ignored working/held_reviews/, as the brief says.

Verdict: PASS
Required corrections: none
M-1: A9 fit lists: also exclude Gate 21's RW rig weapons (WPN.FAC.0071 to 0077), or say why, and name Gate 18's excluded classes (RW, MT).
M-2: Say that Gate 23 D6 used stock carries no named link, or that A11 pays nothing on a piece bought used from a fence.
M-3: MAT.0003 and F3 promise scrimshaw that no row cuts: drop the word, or add or route the cut.
M-4: NTC.0003 is cut by an engraver but adds no link: add the player's own link (pays nothing), or give the reason.
M-5: Field 26: add values and effects (Gate 2 L97) and field 10's outcome measure.
M-6: Field 24: add the equal-opportunity satire line, the Gill Bates never on Stein Island line and the Era 1 science-fiction line.
M-7: Field 8: show one readable failure (Gate 2 C1.3), such as the booth refusing a row the weapon cannot take.
M-8: D L436: use Gate 10's token Parts 40%; reword A4 L130 so MAT.0001 to 0003 come off only to be sold (A11 L232).
M-9: Add an A14 near-hit line for Pedigree Ticket.
M-10: Say how Gate 4 I14 reads for a champion's skin fitted to a carried weapon, and note it for Gates 9 and 89.
M-11: A7: state when a crew sends a hunter team, not only the cap, and align walkthrough 29 step 5.
M-12: Cite F004, not F081, for $1,500,000 (A13.7, ED-533); field 11 grinder reaches Family in 1.25 weeks; ENG.0001 and 0002 era_2 should also name the pinstriper.
