Reviewed commit: 02f4758388d2819b1fc251c1395cff249c36daff
Deliverable: gates/gate-26_ammunition_handloading.md
Critic: general-purpose subagent (Claude Code), Opus 5.5, max effort, launched 2026-12-10T14:44Z
Started: 2026-12-10T14:44Z
Finished: 2026-12-10T15:12Z
Tool calls: 80
Verdict: REVISE

### Criterion (1)
Met: yes
> E: gates/gate-26_ammunition_handloading.md L267: "A script expanded all 133 rows through this map to 51 fields (28 B2, 17 B3, 6 ext)"
> E: 01_roadmap.md L60: "(K1) every row has every field of the Gate 10 schema"
K1 is met. I parsed section D with my own script:
- 133 rows, 21 columns each, no empty cell and no duplicate ID.
- The family counts match the gate's count at L9: BOW 16, HGN 16, RFL 15, HVY 23, EXP 27, LSL 8, PRO 13, FAC 6, SPL 3, CMP 6.
- The field map (L271 to L294) places all 51 Gate 10 fields: 28 B2 core fields, 17 B3 gear fields and the six AMO ext fields (Gate 10 L308). So every row carries all 51.

Two cells are present but weak:
- The FX rows' xg_rows points to notes that say NONE (M-6).
- The CM rows' repair value is Replace, given for a raid loss (M-11).

Gate 10 D's sample AMO.HGN.0001 is kept at $50 and renamed by class (ED-475). Gate 10 lets an owner gate replace its sample.

### Criterion (2)
Met: no
> E: gates/gate-26_ammunition_handloading.md L206: "Every AMO token in Gates 13 to 24 has a row or a reason"
> E: gates/gate-26_ammunition_handloading.md L174: "Gate 22: legends fire ordinary rows (ED-418)"
> E: gates/gate-22_legendary.md L183: "harpoon guns / NONE / 1890s whaling / line-fired harpoon / AMO.EXP"
K2 is judged against the gate's own list: roadmap L202 and B. Every part of the deliverable is present:
- one family for each WPN family that fires a load;
- silver buckshot, the venom coating, and the dense-core fill for the GDD's depleted-uranium belts;
- the bench and kits;
- the carry rules (A2).

My coverage script read all 491 WPN rows of Gates 13 to 22:
- Every HGN, RFL, HVY and PRO row is covered.
- Every ID in an applies_to cell exists.
- Every uncovered row is either a NONE class in its own gate or has a stated reason. The NONE rows are slings, thrown weapons, mines, pods and fills, melee, LSL.0001, LSL.0082, the FAC.0061 key, and FAC.0071 to 0077, which recharge. The reason case is BOW.0088's issued kit (L208).

The gap is Gate 22:
- Five legends carry AMO tokens (gate-22 L178 to L185).
- No E row names a LEG ID.
- B says "Gate 22: no token" (L212).

So L206's claim fails, and two legends have no ordinary load of their kind at all (R-1).

### Criterion (3)
Met: yes
> E: gates/gate-26_ammunition_handloading.md L591: "no row price is held by any priced row of Gates 13 to 24 (492 distinct figures read)"
> E: gates/gate-26_ammunition_handloading.md L564: "a store box is always Consistency A, needs no bench and opens at Stranger"
> E: gates/gate-06_stats_kit_rating.md L378: "So no item is strictly better than another at the same price"
K3 is met. Every row is G0 and carries no rating points (A13), so no row stat leaves Gate 6's ranges.

My price script confirmed:
- F1's band counts: A1 53, A2 37, A3 7, A4 4, A5 20, A6 4, A0 2, KEY 3, RIG 3.
- Every price sits inside its band.
- No two E rows share a price.
- None of the 492 distinct priced figures in Gates 13 to 24 is reused.

Each band offers a real choice:
- A store box is always grade A and needs no bench.
- A recipe adds a Lean or a saving, but needs the bench and risks misfire grades and forensics links.
- Within a family, each variant trades one field for another. For example, hollow-point gives +1 hit against -1 cover.

The Hot Lean's rating in a Gate 6 competition is a bench rule, not a row value. I judge it under C0 (d), (g) and (i) as R-2.

### Criterion (4)
Met: no
> E: gates/gate-26_ammunition_handloading.md L466: "Gyro-jet style finned rounds with a tiny nozzle, packed in a foam sleeve"
> E: gates/gate-20_experimental_prototype.md L64: "words stay design labels, and the rows use the category words"
> E: gates/gate-26_ammunition_handloading.md L883: "No real maker, brand, calibre designation or box livery is used"
Most of the naming is sound:
- Loads are named by kind and era.
- Tallis & Bramwell keeps Gate 3's rename (gate-03 L212).
- The makers are Gate 23's working names.
- The new names (the Push dial, the Leans, Wendell Pruitt) go to Gate 3's screen (L604).

The failure is the art brief of AMO.PRO.0001, which names a real product. Gyrojet was MBAssociates' 1960s rocket-pistol round.
- Passed Gate 20 ruled the word out of its rows and used the category word "rocket-bullet" instead (L64; its K4 at L521).
- Gate 10's art_brief rule says a brief never names a real product (gate-10 L273).
- This gate's own rule (L315) and its K4 claim (L883) say the same.

Under C0 (e), a real model name is Required (R-3). Wendell Pruitt is also a real person's full name (M-13), but it is already sent to Gate 3's screen.

### Criterion (5)
Met: yes
> E: gates/gate-26_ammunition_handloading.md L887: "G fills fields 1 to 29. Field 20 says"
> E: gates/gate-02_pillars_and_template.md L50: "Every spec gate fills every field below, in this order"
S1 is met. G fills Gate 2's 29 fields in order. Field 20 says none and gives its reason: ammunition is not a competition (L692).

- **C1 test (field 8):** passes. Each minute-one action has a cue in the world and the start is cheap.
- **C2 test (field 10):** passes.
  - At least three skills are not stats, including the dial read (L637) and load timing (L635).
  - There is one outcome measure: seconds on a carbine run (L633).
  - Every edge is converted, and the skill sum beats field 15's in-bracket kit gap.

Two problems with the figures, neither of which changes the result:
- C and G disagree on the totals (M-1).
- Field 15 counts a match load that no carbine fires (M-2). Without it the gap is 1.1 s against a 3.0 s skill sum.

### Criterion (6)
Met: yes
> E: gates/gate-26_ammunition_handloading.md L620: "Timings (placeholders): wheel hold 500 ms; bench holds 2,000 ms"
> E: gates/gate-26_ammunition_handloading.md L123: "1 in 50; each misfire also costs the weapon 5 condition"
> E: gates/gate-26_ammunition_handloading.md L900: "Field 26 names eight numbers to tune."
S2 is met. The rules are numbers a builder can use:
- the carry table (A2);
- the Lean table. I recomputed its bills from the $118 base: $83, $142, $118, $130 and $47 at 70%, 120%, 100%, 110% and 40%, and all match;
- the dial and misfire grades (L118 to L123);
- the timings (L620);
- eight tuning numbers in field 26.

The gaps are small:
- The venom gel's legal status is not tied to A12 (M-8).
- Loads with effects in graded competitions have no stated trick rule (M-7).
- Misfire damage is not placed against Gate 6's wear band (M-12).

The Lean rule for Gate 6 competitions is precise but wrong (R-2).

### Criterion (7)
Met: yes
> E: gates/gate-26_ammunition_handloading.md L904: "Each is to be marked for Gate 26 in Gate 12 C and G at review (L)."
> E: gates/gate-12_foundations_integration.md L309: "C0 (l) at every gate; 24; 26; 63 to 65; 81; 84; 87; 89"
S3 is met. Every Gate 12 C row that names Gate 26 is carried in field 3 and in D's xg cells: XG-013, 037, 038, 039, 042, 054, 063, 064, 086, 087, 092, 093 and 137.
- XG-093 is the Era 1 rule.
- XG-137 is the no-chore rule (L91).
- XG-087 resolves on every row, including the FX rows through the field map (M-6).

Marking them done in Gate 12 is the review step the gate names at L904.

### Criterion (8)
Met: yes
> E: gates/gate-26_ammunition_handloading.md L908: "first fifteen minutes) and field 29 (an expert"
> E: gates/gate-26_ammunition_handloading.md L749: "The player runs dry after the fight and digs the second box out of a pocket"
S4 is met.
- **Field 28** runs fifteen minutes in timed steps, with a cue and a decision at each: the clerk's line, the tag, the load wheel, a car door that hollow-point cannot get through, and the counter's warning about armour-piercing.
- **Field 29** shows two mastery skills (the dial read and recipe rotation against forensics) and a customization choice (a Lean) in play.

Two details do not fit the rows:
- Step 6 takes a second box from a pocket, but a pocket holds one small item (M-4).
- The carbine loads in fields 9 and 29 are not one weapon's real set (M-3).

### C0 (a)
Met: yes
> E: gates/gate-26_ammunition_handloading.md L918: "Depth paragraph in C; template fields 8 to 15; numbers, not adjectives"
> E: gates/gate-26_ammunition_handloading.md L245: "a Soft subsonic for quiet work, a Hot hollow-point for a bank"
Depth is met. C (L241 to L248) and fields 8 to 15, 22 and 23 cover each layer as a rule or a number:
- minute one, hour ten and hour fifty;
- customization: the Leans and the Push dial;
- stakes: misfires, forensics links and the frisk;
- money: the bills, and the bench plus first kit at $6,110;
- links and Era 1.

The one slip is the hour-ten load set (M-3).

### C0 (b)
Met: no
> E: working/conflict_register.md L22: "What handloading saves. Gate 4 F089: store ammo $1 to $500 a round"
> E: gates/gate-26_ammunition_handloading.md L838: "XC-10 stays open; this gate takes its working reading"
> E: gates/gate-22_legendary.md L185: "hand mortars / NONE / 1700s / muzzle-loaded / AMO.EXP"
Story canon, Rachel's rulings and the map program all hold:
- MI-052 is carried with critic C's Fix: the members' silverware is melted into buckshot at an Iron Cradle foundry, and the Wolfman stays unnamed (map ledger L938).
- Silver shot stays Lodge-only for handloaders (Gate 17 ED-354; L146).
- The gate's register entries are correct: XC-18 to XC-20, and its working reading of XC-10.

The criterion fails because two contradictions with passed gates have no register entry:
1. Gate 22's legend tokens are treated as absent (R-1). The Vespers Mortar's AMO.EXP token against Gate 14's hand-mortar shell, which is AMO.BOW, is the same kind of token conflict XC-19 logs for Gate 17.
2. The Hot Lean's competition trade breaks Gate 6 G (R-2).

### C0 (c)
Met: yes
> E: gates/gate-26_ammunition_handloading.md L181: "Nothing above the 19.1 line is shown in Era 1."
> E: gates/gate-26_ammunition_handloading.md L713: "The bench, keys, specials and every Era 2 load are absent."
> E: sources/story/story_plan_doc/doc04_narrative_rules.md L775: "The Cradle Death Race and Cradle Carnage, with Uncle Slag"
Era is met.
- Era 1 shows only ordinary bought ammunition. The bench, keys, specials, and the prototype, faction and rig loads are all Era 2.
- The GDD items carry their DOC-04 rows, which I checked against DOC-04 itself:
  - the depleted-uranium racks: row 121, the Cradle Death Race;
  - the Wolfman's silver: row 100, the monster safari, parked under D-67.

### C0 (d)
Met: no
> E: gates/gate-26_ammunition_handloading.md L921: "F080, F088, F089, I1, J8 used as written"
> E: gates/gate-04_economy_model.md L352: "per round; own components save 60%"
> E: gates/gate-26_ammunition_handloading.md L109: "so the grade total is unchanged"
The prices add up and match Gates 4 and 18:
- Every row sits inside its band and its Gate 4 row. The cheapest per round is $1.00 (HGN.0001).
- F089's 60% saving goes to Thrift's 40% bill only (XC-18).
- The three rig fills are 1.33%, 2.34% and 1.465% of $400k, inside ED-361's 1.3% to 3.7%.
- A full Death Race load costs $10,470 to $23,960 (pod plus gun fill) or $10,640 to $18,720 (two gun fills). Both sit inside Gate 18 E5's $10.3k to $29.2k.
- The on-foot prices $46, $72, $153, $243 and $427 are Gate 18 L470's figures, each moved by the smallest step.
- The bench plus first kit is $6,110.
- 300 rifle rounds weigh 9 kg.

The criterion fails on one rating: Gate 6 rates the safari rifle slot, and the Hot Lean's rating there does not match it (R-2).

Smaller slips:
- C and G give different skill and kit sums (M-1).
- The CMP rows are labelled under F089 (M-5).
- Misfire damage is not placed against Gate 6's wear band (M-12).
- Gate 6 G is credited with a safari ammunition price it does not set (M-15).

### C0 (e)
Met: no
> E: 01_roadmap.md L41: "every name that the critic believes is a real trademark, model name, catchphrase or franchise look is Required (R-5)"
> E: gates/gate-10_item_database.md L273: "Never names a real product (Gate 3 A1)"
> E: gates/gate-03_originality_bible.md L60: "living or dead, including famous criminals"
Originality fails on one name:
- **Gyro-jet (R-3, Required).** AMO.PRO.0001's art brief uses "Gyro-jet", a real product name.
- **Wendell Pruitt (M-13, Minor).** The field 17 character (L686) shares the full name of Capt. Wendell O. Pruitt, the Tuskegee Airman after whom St. Louis's Pruitt-Igoe homes were named. Gate 3 bars a real person's name, living or dead (L60). The gate already sends the name to Gate 3's screen as a working name (L604), so this stays Minor.

The other new names are plain words: the Push dial, and the Leans Hot, Soft, Long and Thrift. The art briefs that drew one product's look were varied (L315).

### C0 (f)
Met: yes
> E: gates/gate-26_ammunition_handloading.md L716: "No load affects a minor, and the venom slows adults only."
> E: gates/gate-26_ammunition_handloading.md L717: "Troop 66: their arms are never offered, no row is a Troop 66 load"
Limits (R-8) hold:
- No load affects a minor, and the venom slows adults only.
- Troop 66 has no row, no load and no arm.
- Nothing science-fictional or supernatural is shown in Era 1 (L181, L713).
- No real person is parodied. Wendell Pruitt is a name collision, not a parody (M-13).

### C0 (g)
Met: no
> E: working/sandbox_idea_ledger.md L463: "costs no point and passes the grade total (Gate 6 G)"
> E: gates/gate-26_ammunition_handloading.md L924: "SB-071 (all three Fixes), SB-072 and SB-073"
> E: gates/gate-26_ammunition_handloading.md L109: "so the grade total is unchanged"
Most ideas are carried:
- SB-007: weight, carrying and pressure signs.
- SB-071: The Batch Book.
- SB-072: the wear cap (L107).
- SB-073: silver stays Lodge-only (L146).
- MI-052, with critic C's Fix.

L785 is right that no other MI idea lands here: Gate 1 E sends MI-050 and MI-053 elsewhere.

The criterion fails on SB-071 critic A's Fix, which is carried in words but not in effect.
- The Fix asked for a cost that keeps Gate 6 G's grade total.
- The gate pays Hot's +1 Stopping with -1 Handling, and no Gate 6 rating is called Handling.
- Gate 6 has no Handling or Tempo rating anywhere. D.7 rates Stopping power, Reach, Steadiness, Tracking, Capture and Haul.
- No recorded reason covers the gap (R-2).

### C0 (h)
Met: yes
> E: gates/gate-26_ammunition_handloading.md L823: "These are logged working assumptions (no blockers; the lead may veto later)"
> E: gates/gate-26_ammunition_handloading.md L925: "XQ-103 to XQ-105 and XC-10"
Proposals are marked correctly:
- XQ-103 to XQ-105 are working assumptions. XQ-103 is A12's contraband route.
- XC-10's reading is marked as a working reading.
- The makers rest on the unpassed Gate 23 and are marked for Gate 23 to confirm.
- The requests to other gates (L838 onward) are written as requests, not as edits.

### C0 (i)
Met: no
> E: gates/gate-22_legendary.md L28: "ordinary AMO (ED-418); there is no legendary load (named for Gate 28)"
> E: gates/gate-06_stats_kit_rating.md L376: "No item gives more points than its grade allows"
> E: gates/gate-26_ammunition_handloading.md L926: "Gates 13 to 22 at their passed versions (Gate 18 v3)"
Gates 13 to 21 stand (see the list below), and the sources are cited at their current versions. Two passed gates do not stand as applied:
- **Gate 22 (R-1).** ED-418 sends the legends' ordinary AMO to this gate, and this gate resolves none of their tokens.
- **Gate 6 (R-2).** In the safari's rifle slot, a Hot recipe gives +1 Stopping power with no point paid in any rating that slot feeds (gate-06 L287, L288, L377). L376 forbids that.

### C0 (j)
Met: n/a
> E: gates/gate-26_ammunition_handloading.md L692: "None: ammunition is not a competition (C0 j)."
> E: gates/gate-26_ammunition_handloading.md L612: "rounds that run out and weigh something, and a home bench whose gauge you learn to read"
This does not apply:
- The gate adds no competition. The Death Race's broadcast moments belong to Gate 66.
- Rachel named no R-5 reference for ammunition.

Field 5 still states what it echoes from SB-007 and what it leaves out.

### C0 (k)
Met: yes
> E: gates/gate-26_ammunition_handloading.md L928: "Troop 66: no row, no load, no arm offered (Gate 10 E4)"
> E: gates/gate-26_ammunition_handloading.md L717: "Troop 66: their arms are never offered, no row is a Troop 66 load"
Troop 66 is met:
- No row belongs to the troop.
- No load is sold to them or for them.
- Nothing puts a scout in harm's way.

This follows XQ-11's working assumption.

### C0 (l)
Met: yes
> E: gates/gate-26_ammunition_handloading.md L724: "Batches run unattended for an in-game hour."
> E: gates/gate-26_ammunition_handloading.md L91: "the player leaves and does anything else (no chore, XG-137)"
> E: 01_roadmap.md L46: "states the strategy or payoff that earns it"
No chores is met. Handloading is the preparation loop the roadmap names, and the gate states its payoff:
- a Lean the store cannot sell: Hot for a bank, a Soft subsonic for quiet work, Long, and Thrift's 60% saving;
- recipes rotated against forensics;
- a dial the player learns to read.

The work is one setting and a hold, then an unattended batch.

### Required corrections
R-1 (K2; C0 b, i). Gate 22's legend tokens are not resolved.
- **Gate 22's side.** Five legends carry AMO tokens (gate-22 L178 to L185):
  - 0011, the revolvers: AMO.HGN;
  - 0012, the derringers: AMO.HGN;
  - 0013, the bolt rifles: AMO.RFL;
  - 0022, the Kraken Harpoon: AMO.EXP;
  - 0032, the Vespers Mortar: AMO.EXP.
  ED-418 (gate-22 L28, L385, L419) hands their ordinary AMO to this gate.
- **This gate's side.** No E row names a LEG ID. L174 says only that legends fire ordinary rows, B says "Gate 22: no token" (L212), and so L206's claim is false. Gate 22's tokens give no sub-family (heavy, service or light; full-power or intermediate), so a later gate would have to pick one.
- **The Kraken Harpoon** is a shoulder-fired line harpoon carried on the sling. It has no ordinary load of its kind:
  - EXP.0051 is the spear load for 0081 and 0082;
  - EXP.0052 applies only to Gate 18's HG 0083;
  - EXP.0053 and 0054 are Lodge-only key heads.
- **The Vespers Mortar's** AMO.EXP token clashes with the hand mortar's ordinary shell, AMO.BOW.0061. That shell is in AMO.BOW and applies only to WPN.BOW.0073.

A fix must show:
- each of the five LEG rows named, with its sub-family, in the applies_to of the E rows it fires, or a recorded reason;
- a load row for the Kraken Harpoon, or a logged reason that it fires an existing row;
- the Vespers Mortar's token read and logged in an ED and a register entry, the way XC-19 does for Gate 17;
- B's Gate 22 line corrected.

R-2 (C0 b, d, g, i). The Leans break Gate 6 G in Gate 6 competitions.
- **What the gate says.** A5 says that in the safari's rifle slot (D.7), a Hot load's +1 Stopping is paid by its -1 Handling, "so the grade total is unchanged" (L109). A13 lets a Hot recipe stand in for the safari hunt load (L185).
- **What Gate 6 says.** Gate 6 has no Handling rating and no Tempo rating. D.7 rates Stopping power, Reach, Steadiness, Tracking, Capture and Haul (gate-06 L287), and the rifle slot feeds Stopping power and Reach (L288).
- **The result.** The -1 lands in no rating, so the rifle gives more points than its grade allows (gate-06 L376). Gate 6 G's Spread rule lets a share move only to another rating the same slot feeds (L377).
- **Long has the same fault.** Its +1 Reach is paid by -1 Tempo (A5), and Long has no competition rule at all.
- **The idea record.** This misreads SB-071 critic A's Fix, whose stated aim was to keep the grade total (ledger L463).
- **Why it is Required.** Gates 47 and 48 would build the safari hunt load on this rule.

A fix must show one rule for Leans in Gate 6 competitions that keeps every grade's total, either:
- a Lean moves no rating there, and a recipe counts as the plain hunt load; or
- each +1 is paid by -1 on another rating the same slot feeds. For example, Hot gives +1 Stopping power and -1 Reach, and Long gives +1 Reach and -1 Stopping power.

It must also show:
- A13's stand-in following that rule;
- ED-480 and the SB-071 record saying how critic A's Fix is met.

R-3 (K4; C0 e). A real product name in an art brief.
- AMO.PRO.0001's art brief reads "Gyro-jet style finned rounds with a tiny nozzle, packed in a foam sleeve" (L466). Gyrojet is a real product: MBAssociates' 1960s rocket-pistol round.
- Passed Gate 20 ruled the name out and calls the type "rocket-bullet" (gate-20 L64, L521).
- Gate 10's art_brief rule says a brief never names a real product (gate-10 L273).
- This gate's own rule (L315) and its K4 claim (L883) say the same.
- C0 (e) makes a real model name Required.

A fix must show:
- the brief describing the kind as rocket-bullet rounds, with the fins and nozzle varied away from the real round's look, as the four varied briefs from L315 on were;
- no "gyro-jet" in any row field;
- the K4 record updated.

### Minor findings
M-1. C and G give different skill and kit figures. C says the skill edge is 3.1 s and the kit gap 0.7 s (L248). G's field 10 sums to 3.0 s (L639) and field 15 to 1.4 s (L677). The C2.3 test passes on either pair. A fix shows one pair in both places.

M-2. Field 15 counts "match rounds tighten the 100 m group: 0.3 s" (L674) on field 10's carbine run (L633), but no carbine fires a match load. Gate 16's carbines take these loads:
- 0071: ball only;
- 0072: service-handgun ball, hollow-point, subsonic, frangible and AP;
- 0073 and 0074: intermediate ball, soft-point, tracer and AP.

Without the match load the gap is 1.1 s, still under 3.0 s. A fix uses only loads the carbine fires.

M-3. The hour-ten and field 29 load sets are not one weapon's real set:
- Field 9 (L631) and C's hour ten (L243 to L245) give one carbine both soft-point and a Soft subsonic recipe, and field 29 (L755) reuses a Soft subsonic recipe.
- No carbine takes both soft-point and subsonic.
- The service-handgun subsonics (HGN.0003, HGN.0013) have no kit (components NONE).
- The only subsonic with a kit is HVY.0044, for SN 0105.

A fix names a weapon and loads that exist.

M-4. Field 28 puts more boxes in pockets than the rules allow:
- Step 2 puts the first box in a pocket (L744).
- Step 3 buys one box of each (L746).
- Step 6 takes "the second box out of a pocket" (L749).

A2 gives pockets one small item (L67; Gate 7 D1). A fix carries the second box in the ready load or a bag.

M-5. The six CMP rows are labelled "under F089" (L503 to L508), but F089 is store ammunition at $1 to $500 per round (gate-04 L352).
- These rows are a bench at $4,850 and kits at $620 to $2,380, each with box size 1.
- So F1's claim at L530, that every F089 row is inside $1 to $500 per round, fails for them, unless a kit is read per round of its output. The gate does not say that.

A fix anchors the bench and kits to their own Gate 4 row, or states the per-round reading.

M-6. The field map points the FX rows' xg_rows to "xg in notes" (L277), but the FAC rows' notes are NONE (L484 to L489). XG-087 still resolves for every FX row. A fix puts the XG ID in the cell.

M-7. A1 (L58) and ED-477 cite "Gate 6 C.14", which is not a Gate 6 section.
- Gate 6's C runs C.1 to C.6. "C.14" in Gate 6 names Appendix C.14, in D.7's heading at L285.
- Gate 6 C.6 (L148 to L167) makes every gear effect that is not a rating point a trick, with keys excepted.
- These load effects have no stated competition rule:
  - store loads whose applies_to includes graded safari rifles: RFL.0011 on LV 0023 to 0025; RFL.0022 on BL 0034 to 0042; HGN.0031 and 0032 on HGN 0021 to 0024; HVY.0041 and 0042 on AM 0114 to 0116;
  - the dense-core fill's pen +2 in banded Death Race events.

A fix cites C.6 and either states the rule or names Gates 47 and 66 to write it.

M-8. The venom gel (AMO.SPL.0002, L496) is legal=No, but A12's contraband list (L180) names only armour-piercing, incendiary, explosive, prototype, faction and plasma loads. Whether venom-coated rounds are contraband at a frisk is unstated. A fix adds venom to A12 or states the rule.

M-9. The GDD's venom melee coating is sent to Gate 28 only (L157, L217, L846). Gate 10 B4's BOS crafted_gear field puts boss-crafted gear with Gate 49, and the gel's own row already names Gate 49. A fix names Gate 49 next to Gate 28.

M-10. Gate 18's XQ-82 is not read. Its working answer is that Uncle Slag's contract gives free open-world restock of AMO.EXP rounds at the arms counter (gate-18 L548). Field 14's AMO.EXP costs leave it out. A fix reads it in one line.

M-11. The CM rows' repair cell is "Replace (a bench lost in a raid is bought again)" (L291). Replace is the value for a consumable, which is replaced and never repaired (Gate 6 E), and the bench does not wear. A fix gives the bench a durable repair value and states raid loss elsewhere.

M-12. A D-grade recipe costs the weapon 5 condition per misfire (L123), with no cap. A5, by contrast, caps Hot's wear at Gate 6 G's +50% edge (L107; gate-06 L380). A fix says whether misfire damage counts inside that band.

M-13. Wendell Pruitt (L686, L604) is the full name of a real WWII Tuskegee Airman, Capt. Wendell O. Pruitt, the namesake of Pruitt-Igoe. Gate 3 bars a real person's name, living or dead (gate-03 L60). The name is already sent to Gate 3's screen. A fix renames him, or records the screen's C3 line (step 5, gate-03 L128).

M-14. No serial block is claimed.
- ED-475 (L808) sets serials in blocks of ten per sub-family, but claims no Gate 10 A1 serial block (gate-10 L53).
- Gate 47 also writes AMO rows (gate-10 L361).
- The request to Gate 10 (L841) records no claim.

A fix claims 0001 to 0999 in each AMO family on the Codes sheet.

M-15. A13 (L185) says Gate 6 G prices safari ammunition at 2% of the grade rifle's price per hunt. Gate 6 G's line (L403) names only bait, tranquillisers and nets. A fix cites the price as this gate's own reading, logged for Gate 47.

### Optional
O-1. The dial-read skill (L637) is measured against a D recipe the player chose. Measuring it against a B recipe would make the edge less self-inflicted. Field 15's bracket (L677) also leaves out the bench that the Hot kit needs. The gate could say which band the bench sits in.

O-2. The K4 record (L883) says no calibre designation is used. It could add that "30 mm" (EXP.0072) and "four-bore" (HVY.0052) are generic bore sizes, not cartridge designations.

O-3. Recheck two items when the unpassed gates pass:
- Gate 23: the makers on the rows and the frisk rule (D7) are used as working.
- Gate 24: A5 uses Gate 24 A1's Balance step (L102), and Gate 24 A13 keeps G0 parts at no rating.

### Earlier passed gates still stand
**Do not stand as applied:**
- **Gate 6.** R-2: D.7 at L287 to L288, and G at L376 to L377. C.6 and G L403 are also misquoted (M-7, M-15).
- **Gate 22.** R-1: ED-418.

**Stand:**
- **Gate 2.** The template is filled (S1).
- **Gate 3.** Stands, with one name to fix and one to screen (R-3, M-13). Tallis & Bramwell keeps its rename (gate-03 L212).
- **Gate 4.** F080, F088 and F089 hold for every ammunition row, and F089's 60% saving is read through XC-18. The CMP labels are M-5.
- **Gate 7 D1.** Stands through XC-20 and A2's carry table. Field 28's pocket slip is M-4.
- **Gate 8.** Nothing from Era 2 is shown in Era 1 (L181, L713).
- **Gate 10.** Stands, except two points:
  - its art_brief rule (L273) is broken by R-3;
  - no serial block is claimed (M-14).

  The sample AMO.HGN.0001 is kept at $50 and renamed under ED-475, which an owner gate may do.
- **Gate 12.** The XG rows are carried, along with GP-08 and GP-10.
- **Gates 13 to 16.** Every token is covered or is a NONE class. BOW.0088 has a stated reason for its issued kit (L208). Gate 16's pistol-calibre guns are read as AMO.HGN (service), per ED-343.
- **Gate 17.** Stands through XC-19 and ED-353. ED-354's Lodge-only silver is kept (L146).
- **Gate 18.** ED-361's rig-fill band and ED-362, 374, 375 and 377 are applied. E5's totals hold, and the on-foot figures moved by the smallest step. XQ-82 is unread (M-10).
- **Gate 19.** Every round is AMO.LSL (ED-389). LSL.0001 and LSL.0082 are NONE.
- **Gate 20.** Its loads stand (ED-401: 13 lines, four rows each). One art brief breaks its naming ruling (R-3).
- **Gate 21.** Stands (ED-406, FAC by line). FAC.0061 is a key and FAC.0071 to 0077 recharge, so they need no load.
- **Map program.** MI-052 stands with critic C's Fix. MI-050 and MI-053 land at other gates (Gate 1 E).

**Clashes with unpassed gates, noted but not judged:**
- Gate 24 A13 (L168: "Every other part is G0 and moves no rating") against A5's Leans.
- Gate 23's makers and frisk rule, used as working.

### What I read
**Brief and program files:**
- reviews/gate-26/brief_a1.md
- 00_program.md, all
- 01_roadmap.md, L1 to L64 and L128 to L215
- PATHS_IN_THIS_REPO.md
- 04_decisions_log.md, L511 to L522
- working/conflict_register.md, all
- working/sandbox_idea_ledger.md: the index, L134 to L137 and L420 to L493

**Deliverable:** gates/gate-26_ammunition_handloading.md, all 952 lines.

**Earlier gates, by section:**
- Gate 1: section E.
- Gate 2: B and C, L48 to L136.
- Gate 3, by search: the A table (L45 to L60), C3 (L124 to L129) and L212.
- Gate 4, by search: F001 to F005, F070, F080, F084, F088, F089 and I14.
- Gate 6: the headings; C.6 (L148 to L167); D.2; D.7 (L285 to L293); E (L329 to L347); G (L369 to L412). I also searched it for Handling and Tempo and found neither.
- Gate 8: L164, L311, L332, L366, L376 and L377.
- Gate 10: A1 to A3 (L41 to L69), B (L223 to L312), C L361 and D L407.
- Gate 12: the C rows, L260 to L309, and GP-08 and GP-10.
- Gate 13: the rows, by script only.
- Gate 14: the calibre map, L99 to L110.
- Gate 15: the row tokens.
- Gate 16: the calibre map (L106 to L116) and the AMO.SPL lines.
- Gate 17: the calibre map (L118 to L127), rows 0071 to 0123, and EDs at L290 to L303.
- Gate 18: the calibre map (L264 to L277), D rows, E (L363 to L475), EDs (L525 to L540) and XQ-82 (L548).
- Gate 19: L6, L22, L174, L180, L208, L241 and L463.
- Gate 20: the gyrojet lines at L53, L64, L68, L392, L449, L519 to L521 and L545.
- Gate 21: L213 to L216, and rows L260 to L267.
- Gate 22: L28, rows L178 to L185, ED-418 (L385) and L419.
- Gate 24, unpassed: A1 (L34 to L39), A13 (L166 to L168) and C (L197 to L211).

**Sources:**
- sources/map/map_idea_ledger.md: MI-050, MI-052, MI-053 and MI-181.
- sources/gdd/appendix_c_rough_concepts_v2_12.md: L641 to L667.
- The GDD PDF, converted with pdftotext: the Poacher's stock, the Toads' venom coating, the Wolfman's silverware buckshot and the Death Race racks.
- sources/story/story_plan_doc/doc04_narrative_rules.md: rows 77, 100, 121 and 136.

**Checks:**
- Three scripts of my own, kept in /tmp outside the repository:
  - a row parser: 133 rows and 21 columns, with counts checked against L9;
  - a price check: the bands, F1, and shared prices against 492 figures in Gates 13 to 24;
  - a coverage check: applies_to against 491 WPN rows of Gates 13 to 22, plus the LEG tokens.
- Hand checks: the bill shares, rig fills, event totals, weights and the bench cost.

**Repository:**
- HEAD 6e56934 differs from the reviewed commit only in two brief files, so every judged file is as reviewed.
- Nothing was edited or committed.
- /mnt/project-files and working/held_reviews were not used.

**Not read:**
- Gates 5, 7, 9 and 11.
- Gate 13's EDs.
- The text of Gate 19's ED-385 to ED-388, so the silver load's KN2 band is not verified.
- cross_system_table.md, ideas_session2.md, and earlier review reports.

**Tool count:** calls are counted up to and including the final date call. The hand-off call is not counted.

Verdict: REVISE
R-1: Gate 22's five legend AMO tokens resolve to no row and B says Gate 22 has no token; a fix names each legend in its ordinary rows' applies_to (with sub-family) or records a reason, adds or reasons a Kraken Harpoon load, logs the Vespers Mortar's token reading, and corrects B.
R-2: Hot's +1 Stopping (and Long's +1 Reach) is paid in a stat no Gate 6 game rates, so a Hot recipe in the safari slot breaks Gate 6 G; a fix keeps every grade total (no rating moved, or -1 on another rating the same slot feeds) and applies it to A13's stand-in, ED-480 and the SB-071 record.
R-3: AMO.PRO.0001's art brief names the real Gyrojet; a fix describes the kind (rocket-bullet) with no real product name or look and updates the K4 record.
M-1: C's skill edge and kit gap (3.1 s, 0.7 s) differ from fields 10 and 15 (3.0 s, 1.4 s).
M-2: Field 15's kit gap counts a match load that no carbine fires.
M-3: Fields 9 and 29 and C's hour ten give a carbine a load set (soft-point plus a Soft subsonic recipe) that no single weapon has.
M-4: Field 28 carries two boxes in pockets that hold one small item.
M-5: The CMP rows are labelled under F089 (store ammo per round), and F1's L530 claim fails for them.
M-6: The FX rows' xg_rows points to notes that say NONE.
M-7: "Gate 6 C.14" does not exist; load effects in graded safari and Death Race events need C.6's trick rule or a named owner.
M-8: The venom gel is legal=No but is missing from A12's contraband list.
M-9: The venom melee coating should name Gate 49 next to Gate 28.
M-10: Gate 18's XQ-82 (free AMO.EXP restock under Uncle Slag's contract) is not read.
M-11: The bench's repair value is Replace, the consumable value.
M-12: D-grade misfire damage is not placed against Gate 6 G's wear band.
M-13: Wendell Pruitt is a real WWII airman's full name; rename him or record the Gate 3 screen line.
M-14: No Gate 10 A1 serial block is claimed, though Gate 47 also writes AMO rows.
M-15: A13 credits Gate 6 G with a 2% safari ammunition price; Gate 6 G's line names only bait, tranquillisers and nets.
