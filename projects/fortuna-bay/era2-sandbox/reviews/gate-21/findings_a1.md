Reviewed commit: 2f7b696b009447b948a2b8dcfca4cd37f6939304
Deliverable: gates/gate-21_faction_scifi.md
Critic: Claude Code subagent (general-purpose agent), Opus 5.5, max effort, launched 2026-12-10T09:29Z
Started: 2026-12-10T09:29Z
Finished: 2026-12-10T10:12Z
Tool calls: 115
Verdict: PASS

### Criterion (1)
Met: yes
> E: gates/gate-21_faction_scifi.md L180: "A script expanded all 38 rows through this map."
> E: gates/gate-21_faction_scifi.md L170: "as U0, and also built from MI-134's schematic (CR, GV)."
> E: gates/gate-21_faction_scifi.md L194: "CR, SK 97; BM 112; else NONE | NONE (GV) | NONE | NONE | 123"
K1 is met: every row has every field of the Gate 10 schema.
- I parsed D again myself: 38 rows, 20 cells per row, none empty.
- I checked C's field map, class by class (FK, U0, UB, UC, U3, RK, RW), against Gate 10's 28 B2 fields, 17 B3 fields and WPN's 11 ext keys. Every field gives one value or one token on every row.
- PENDING appears only in fields other gates own: `maker` (Gate 23), `web_markup` (Gate 92), and the harm part of `combat_stats` (Gate 27).

Two cells hold wrong values. No field is missing, so K1 still holds.
- **The UB column is written as if UB were only the GV line.** UB covers both CR and GV (L170; L295 counts UB 2). As a result:
  - CR's Mk. 0 row, 0002, gets `doc04_row` NONE, but L401 and L462 give it 97.
  - Its `delivery` (L199) leaves out the MI-017 shed, though UB's `source` (L195, "CR adds Win") opens that route.
  - This is M-6.
- **The BM calibrated rows' `era_1`** is wrong. This is M-7, covered under C0 (c).

### Criterion (2)
Met: yes
> E: gates/gate-21_faction_scifi.md L295: "Every family in A has rows (RW 7; CR, SK, BL, DS, GV, BM 5 each; RK 1), and every row's family is in A."
> E: 01_roadmap.md L176: "Every faction weapon the GDD names above the line (plasma, freeze rays, shrink beams"
> E: gates/gate-21_faction_scifi.md L126: "a line's three cards use each of its twelve once"
> E: gates/gate-20_experimental_prototype.md L122: "drop a target at the far edge of the weapon's range; win a fight outnumbered 3 to 1; beat armour one grade above"
> E: gates/gate-12_foundations_integration.md L464: "Sci-fi faction weapons without joining"
K2 is met: coverage is complete against the gate's own list (section A) and the roadmap's deliverable.

| Roadmap item | Where it is covered |
| --- | --- |
| Plasma | Gate 16's 0011 by link, plus the DS line and 0077 |
| Freeze rays | CR |
| Shrink beams | SK |
| Memory-flash devices | BL |
| Alien disintegrators | DS |
| The Ghost Crushers' streams | BM, the Haulers' brine mortar, under XQ-91's working assumption |
| The Root Key's riot | 0061 |
| Row 97's gimmicks above the line | 0071 to 0077 |

- Grounded gimmicks are filed in earlier families or named for Gate 28 (ED-405).
- Every row has `obtained_how` and `certification`. So "how each is obtained, and what certifies or limits it" is answered row by row.
- Gate 12's gap GP-05 ("Sci-fi faction weapons without joining", owned by Gate 21) is answered in substance but never named (M-14):
  - ways in: Issue, Buyout, theft, the web, MI-017 lots and MI-134 builds;
  - limits: the leash, failure rates, Limited serials and faction attention.

**One weakness in "what certifies it" (M-2).**
- Calibrated rows are certified by Gate 20's Trial Card. A line's three cards use all twelve of its conditions (L126).
- So S1 ("drop a target at the far edge") and S3 ("beat armour one grade above") land on every line. That includes SK, BL, GV and BM, whose rows are all lethal=No.
- For those lines the gate never says what "drop" or "beat armour" means.
- ED-414 noted exactly this defect "for Gate 21's cards and Gate 28". Gate 21 instead uses S1 to S8 "as written" (L31).

I sorted it Minor for three reasons:
- the Gate 20 critic sorted the same defect Minor;
- ED-414 also sends it to Gate 28, which will define it either way;
- each line's own family conditions (L127 to L132) can be met.

### Criterion (3)
Met: yes
> E: gates/gate-21_faction_scifi.md L296: "No row is equal or better on every compared key than a row at the same or a higher price."
> E: gates/gate-06_stats_kit_rating.md L380: "Inside section D's figure for that slot, ±50%"
> E: gates/gate-21_faction_scifi.md L243: "Calibrated from WPN.FAC.0023 for $400,000 once its Trial Card is full"
K3 is met: stats sit inside Gate 6's ranges, and every price band offers a real choice. My own scripts on D found the following.

**Ranges**
- Wear on foot runs 0.75% to 1.5% a fight, inside ±50% of ED-359's 1%.
- Rig weapons wear 2% an event (D.2).
- mlpr runs 1 to 5.
- Mk. III tricks are worth at most 1 point. RW tricks are worth 2 points in the Death Race's d (C.6).

**Trick pricing.** Every row with a trick costs more than the trick-free rows of its grade and slot.
- Mk. III sits in FV4, above every other on-foot row.
- The RW rows ($872,600 to $1,018,900) sit above every Gate 18 RW row ($415k to $860k).

**Ladders.**
- All 30 on-foot rows follow ED-395's ladder:
  - fail 20/12/5/0;
  - clear time at base, then −0.5, −1, −1;
  - wear 1.5/1.25/1/0.75;
  - mlpr 4/3/2/1;
  - +10% range from Mk. II.
- The keyed rows keep their stated settings: fail 0, wear 1%, mlpr 2, base range.

**Dominance.** I compared 85 ordered pairs within each damage class and 581 pairs across classes, on the keys both rows share. Tricks and mounting counted as fixed facts. No row is equal or better on every key than a row at the same or a higher price.

**Choice in each band.**
- FV1 and FV2: six lines in six damage classes.
- FV3: the keyed issue (never fails, but leashed) against the calibrated Mk. II (more range, fails 5%, no leash).
- FV4: six different tricks.
- H3: seven different tricks.

One stated step never happens. Row 0024 (BL Mk. II) says "Range +10%", but range_m stays 2 (M-13).

### Criterion (4)
Met: yes
> E: gates/gate-21_faction_scifi.md L61: "Every other row is named by kind (Gate 3 A2)."
> E: gates/gate-21_faction_scifi.md L187: "the Sundae Hearse, Foreclosure Prime, Vreeb & Kevin and the Bilge Van are Gate 3's"
> E: gates/gate-21_faction_scifi.md L262: "Taken off the Mutant Toads' Bilge Van (Upper Seed)"
> E: gates/gate-03_originality_bible.md L167: "The Brood and the Plague Sensei"
K4 is met: every name passes Gate 3.
- The GDD's franchise names are not used: Neuralyzer, MIB, Ghost Crushers, Zorg, MP40, Look Right Here, Sewer Party Wagon.
- Row names are either Gate 3's (Blanker, Haunt Haulers, Bilge Van, Fill This Out, Sundae Hearse, Vreeb & Kevin) or plain names of kinds.
- The art briefs avoid copying any one real product.
- I believe no name here is a real trademark, model name, catchphrase or franchise look. So nothing is Required under R-5.

The naming record still has slips (M-9):
- "the Mutant Toads" appears in A and in 0072's `notes` and `obtained_how`. Gate 3 (XO-03, ED-039) gives "The Brood".
- `name_check` calls "Double Scoop" a Gate 3 name. Gate 3 has no entry for it; it is the GDD's own name (L545).
- The seed rigs named in row text are on no list: "Pump & Dump", the Standard Issue Sedan, "Panzer-Glocke" and the "1984 Normal Human Wagon".
- "Panzer-Glocke" also goes against L61's rule that the Glocke is a label only.
- L30 and L547 say "the Micro-Nuke", where Gate 3 XO-35 gives "Forced Update".

### Criterion (5)
Met: yes
> E: gates/gate-21_faction_scifi.md L507: "sections 5 to 8 and 10 read in full and searched for weapon words"
> E: gates/gate-21_faction_scifi.md L545: "the paralytic-sludge cannons (0072)"
> E: gates/gate-21_faction_scifi.md L548: "The Velvet Major's prize (p. 24): the Master Brain-Link Root Key's"
Criterion (5) is met. I ran the GDD through pdftotext myself and searched sections 5 to 8 and 10 for weapon words. I read these parts in full:
- the faction table (pp. 8, 9);
- the Ghost Crushers, the robot league, Concrete Jam, street racing and the mech league;
- Cradle Carnage (pp. 20, 21);
- Citizen Strike;
- the Velvet Major (p. 24);
- section 10.

Every faction weapon above the line has a row, or a reason among the gate's 34 numbered entries. The reasons are:
- mechs are Gate 68's;
- bots are Gate 67's;
- enemies have no row;
- Citizen Strike's match kit and killstreaks are Gate 71's;
- grounded Cradle Carnage specials are Gate 66's, on Gate 18's kinds;
- the force-field bubble is a boss gimmick;
- the freeze half of the "shrink-ray/freeze siege turrets" belongs to 0074's class.

I found no weapon left without a row or a reason.

### C0 (a)
Met: yes
> E: gates/gate-21_faction_scifi.md L159: "the keyed freeze ray on loan for a $122,944 deposit (20% of its $614,720 issue value)"
> E: gates/gate-21_faction_scifi.md L160: "The player robs the observatory's vault (Gate 44) for an Unkeyed Mk. 0 shrink beam, book value $54,100"
> E: gates/gate-21_faction_scifi.md L417: "of 20% of V, returned when the weapon comes back"
Depth is met. Minute one, hour ten and hour fifty are concrete, with numbers and named rows. I checked the sums:
- deposit: 20% of $614,720 = $122,944;
- hire: 2% of V = $12,294;
- cells: 2% of $768,400 = $15,368;
- Bell-field Buyout: 1.25 × $642,960 = $803,700;
- Mk. III fees: $100k + $400k + $1.5M = $2M.

The other R-4 layers are also concrete, in B, G and Criterion (5):
- customization: skins only, no Bench, the Mk. ladder;
- stakes: the leash, failure rates, Limited serials, faction attention;
- money: deposit, hire, cells, Buyout, fees, fences;
- links: Gates 9, 23, 43, 44, 45, 66, 71 and 89;
- Era 1: L553 to L557.

The depth paragraph itself labels only three of the eight layers (listed under Optional).

Two Minor gaps:
- **The deposit route (M-5).** ED-406 has the player pay the deposit and get it back, with only hire and cells taken off the pay. L159 and the FK `cash` cell take the deposit off the pay as well.
- **Who calibrates a stolen Cabal piece at hour ten** (M-11).

### C0 (b)
Met: yes
> E: gates/gate-21_faction_scifi.md L493: "No contradiction found with Gates 1 to 20, the DOC-04 rows read, or the map (F)."
> E: gates/gate-21_faction_scifi.md L260: "NONE (Gate 4 I14: a no-cash prize; F069)"
> E: gates/gate-04_economy_model.md L508: "They are bound to the base that holds them; stolen in a raid, they go to the raider's reliquary, never to cash."
> E: gates/gate-07_player_in_era2.md L145: "Everything carried and not worn drops where he died"
> E: gates/gate-09_multiplayer.md L56: "A visitor brings their worn gear, the weapons they carry"
Canon is met. I found no contradiction that would change a later build in any of these:
- story canon as the gate uses it: ED-011, D-31, Appendix C's Root Key, and C.12;
- passed Gates 3, 4, 6, 7, 8, 9, 10, 12, 16 and 20;
- the adopted MI ideas, with their Fix lines.

**The Root Key needs one sentence (M-1).**
- Row 0061 takes its NONE price from Gate 4 I14 ("a no-cash prize"). Yet ED-412 binds the key "to its winner", and L152 keeps it in the pocket.
- Three passed rules bear on that, and the gate does not say how:
  - I14 binds no-cash prizes to the base that holds them, and sends a raided one to the raider's reliquary;
  - Gate 7 B4 drops everything carried and not worn where its holder died, for anyone to take;
  - Gate 9 A3 lets a visitor bring the weapons he carries.
- Here is the reading under which nothing breaks:
  - I14 lists trophies, so its base binding is best read as not reaching a carried device.
  - "Bound" means only its winner can use it, as L146 treats a taken faction issue.
  - B4's drop and A3's visit rule still apply.
- On that reading no passed gate breaks and no later build changes. ED-412 is also settled. So this is Minor, but the gate should state that reading.

### C0 (c)
Met: yes
> E: gates/gate-21_faction_scifi.md L192: "Nothing (XG-037, 038, 039); BM Rumour (XG-054) | same as FK | Nothing | Nothing | Nothing"
> E: gates/gate-10_item_database.md L259: "Gate 8's Era 1 state for the row's XG row"
> E: gates/gate-08_era_line.md L323: "the Ghost Crushers (in game: the Haunt Haulers) | Rumour"
> E: gates/gate-21_faction_scifi.md L401: "97 on the Cabal's freeze ray and shrink beam (keyed and Mk. 0)"
> E: sources/story/story_plan_doc/doc04_narrative_rules.md L751: "combat gimmicks (minivan drive-bys, oat-milk smoke bombs, counterfeit-cash cannons, chains, harpoons)"
Era is met. Every row carries `xg_rows`, `era_1`, `era_2` and `doc04_row`. Nothing above the line is shown in Era 1:
- 36 rows are Nothing in Era 1;
- the BM keyed and Mk. 0 rows are Rumour, as Gate 8 rules for XG-054;
- the sites in Era 1 follow MI-050's and XG-016's rules (L556);
- DOC-04 rows 112, 121 and 123 are marked parked.

Two cell errors, both Minor:
- 0002's `doc04_row` comes out as NONE, where L401 and L462 say 97 (M-6).
- 0053 to 0055 (BM Mk. I to III) carry `era_1` Nothing (M-7):
  - Gate 10 B2 makes `era_1` the Gate 8 state of the row's XG row;
  - their XG row is XG-054, which is Rumour;
  - the intent (calibration exists only in Era 2) is sound, and 0051 and 0052 already carry the rumour, so no Era 1 build changes.

### C0 (d)
Met: yes
> E: gates/gate-21_faction_scifi.md L419: "FV1 $25,001 to $74,999 (tier 1), FV2 $100,001 to $299,999 (tier 2), FV3 $400,001 to $1,124,999 (tier 3)"
> E: gates/gate-21_faction_scifi.md L287: "Each keyed row's issue value (its price ÷ 1.25) lies in FV3 too ($489,040 to $671,280)"
> E: gates/gate-21_faction_scifi.md L288: "half of $2,185,000 − $583,600 is $800,700, under the $1,500,000 fee"
> E: gates/gate-04_economy_model.md L483: "Pawnshop 30%, fence 50%, Frostline 70% (graded pieces only, I1a)"
Numbers are met. My scripts and hand checks found:

**Bands and prices**
- Every price sits in its FV or H3 band with the matching tier, and no two prices repeat.
- FV1 to FV4 are Gate 20's PV figures (ED-396) and stay clear of the safari graded bands.
- H3 is ED-346 / ED-360, at J8's tier-3 floor for rig parts.

**Keyed rows and fees**
- On all six keyed rows, the Buyout is 1.25 × the issue value, and every issue value is in FV3 (Fix A).
- Fees match ED-395.
- The fence step holds for every line and every step. My check matches L288's worked example.
- 0011's offered values hold: $18,000 = 1.25 × $14,400, and both are inside S4.

**Earlier gates**
- No Gate 21 price or E6 load equals any of the 439 distinct dollar amounts I pulled from Gates 13 to 20. The gate counts 442; either way, there is no match.
- F080, F088, I1, I14 and F069 are used as written.

The only figure that does not add up is BL's Mk. II range (M-13).

### C0 (e)
Met: yes
> E: gates/gate-21_faction_scifi.md L489: "Art briefs varied from any one real product. The quartermasters are working names for Gate 3's screen"
> E: gates/gate-21_faction_scifi.md L30: "the killstreaks (XG-027's Rotor Rain, the Micro-Nuke) are Gate 71's"
> E: gates/gate-21_faction_scifi.md L265: "Taken off the Chrononauts' Panzer-Glocke (Upper Seed)"
Originality is met, as under Criterion (4). The new names are:
- row names by kind;
- the five quartermasters, which are working names for Gate 3's screen;
- the trick names: Deep freeze, Plate drop, Sludge lock, Fill This Out, Double Scoop, Vortex, Shrink and Strip.

None of them reads to me as a real trademark, model name, catchphrase or franchise look.

Some names still appear in row or design text:
- "Mutant Toads" and "Micro-Nuke", which are GDD labels Gate 3 renamed;
- "Panzer-Glocke", built from the Glocke label that L61 keeps out of rows.

Gate 3 A1 allows GDD names as labels. So these are Minor (M-9), not Required.

### C0 (f)
Met: yes
> E: gates/gate-21_faction_scifi.md L424: "No effect of any row harms a minor or a Troop 66 scout: freeze, shrink, blank, float, salt and riot touch adults only"
> E: gates/gate-21_faction_scifi.md L34: "Nothing here says how any device is built, changed or obtained outside the game."
R-8 holds:
- no effect touches a minor or a scout;
- a vehicle with a minor aboard is never frozen, shrunk or floated;
- the Root Key moves only adults Gate 7 C5 chips, and its riot touches adults only;
- a shrunk adult stays an adult under D1 and is never pocketed or bagged;
- cleanup crews never act on a minor or a scout;
- no source passes through a scout;
- nothing says how a device is made or obtained outside the game.

### C0 (g)
Met: yes
> E: gates/gate-21_faction_scifi.md L375: "keep the Buyout in Gate 6 G's band (125% tops a single-price ceiling); Issue takes a deposit"
> E: gates/gate-21_faction_scifi.md L379: "Cryo and freeze-ray, shrink beam, plasma MP40"
> E: gates/gate-21_faction_scifi.md L380: "SB-001's fourteen families have no faction or science-fiction family, and family 14 is"
> E: sources/gdd/appendix_d_era2_sandbox_content_v1.md L138: "SB-006 Prototype Row and SB-005 The Whisper Arsenal"
> E: working/sandbox_idea_ledger.md L87: "The Street Card | Gates 13 to 22 (every row gets a card)"
> E: working/sandbox_idea_ledger.md L88: "Band Edges | Gates 13 to 22 (Edge column per row)"
Ideas: mostly carried, with two Minor shortfalls.

**Sandbox ideas**
- SB-067 (lands at Gates 21 and 23) is carried with all three critic Fixes (L375 to L377).
- SB-066 and SB-006 are carried.
- SB-003 and SB-004 are linked.
- SB-001 (lands at Gates 13 to 22 and 28) was read, with a recorded reason for giving no page.

**Map ideas**
- MI-017 is carried with its Fix lines: DOS-02, Gate 94, and the Krane left with the map.
- MI-018 and MI-134 are carried.
- MI-050 and MI-051 are respected with their Fixes.
- MI-053 and MI-056 are respected.
- MI-158 was moved by Gate 12 F to Gates 48 and 25, so it is not owed here.

**Shortfalls.** Neither changes what a later gate builds, so both are Minor. I mark the section yes, as this program's PASS reports do for minors.
- **Declined ideas (M-4).** SB-063 and SB-064 are declined, and their "Where it lands" names Gates 13 to 22. Gate 21 never mentions them, so the rule "considered and the decision recorded" is not met for them. Gates 19 and 20 recorded both.
- **SB-001's recorded reason is partly wrong (M-3).**
  - Appendix D's family 14 is "SB-006 Prototype Row and SB-005 The Whisper Arsenal". Gate 21 itself carries SB-006's freeze-ray and shrink-beam bullets as its CR and SK lines.
  - So CR and SK do sit in family 14, where Gate 20 gives one page per sub-family (+5% reload, ED-393).
  - ED-404 is settled and hands the page question to Gates 28 and 89, so the decision stands. Its premise should be corrected so those gates rule on the right facts.

### C0 (h)
Met: yes
> E: gates/gate-21_faction_scifi.md L499: "XQ-91 to XQ-93 are working assumptions. Gate 20 is in review; ED-407 depends on its ladder."
> E: gates/gate-21_faction_scifi.md L432: "Yes: the brine mortar (0051 to 0055) is the Haulers' weapon as Gate 3 has it."
Proposals are met. Everything that waits on someone is marked, and none of it is presented as decided:
- XQ-91, to Rachel and the story thread, with a working assumption;
- XO-17 and XO-36, open at Gate 3;
- DOC-04 rows 112, 121 and 123, parked (the BM, RW and RK rows open only with their activities);
- the 9 Dec DOC-04 export, pending under R-9.

The record errs the other way: it calls Gate 20 "in review", though Gate 20 had already passed at the reviewed commit (ED-414). This is M-12.

### C0 (i)
Met: yes
> E: gates/gate-21_faction_scifi.md L469: "gate versions cited as they stand (Gates 18 v3 parked, 19 and 20 v1 in review)"
> E: 04_decisions_log.md L439: "at attempt 1 (0 required, 14 minor, XF-666)"
> E: 04_decisions_log.md L450: "M-1 (Trial Card conditions some lines cannot meet) is noted for Gate 21's cards and Gate 28"
> E: gates/gate-21_faction_scifi.md L31: "Gate 21 uses them as written, with the one change ED-407 logs"
> E: gates/gate-21_faction_scifi.md L466: "Two readings of gates not yet passed are logged"
Stands is met. The passed gates this deliverable touches still stand (see the list below).
- **Versions** are current: Gates 19 and 20 are both version 1.
- **Status is stale (M-12).** Both had passed at the reviewed commit (ED-403, ED-414). The gate still calls them "in review" (L38, L469, L499), and L466 still treats Gate 20 as not yet passed.
- **ED-407's Bench narrowing** applies to FAC rows only. Gate 20 set Bench slots for its own PRO rows, so its passed rule is unchanged.
- **ED-414's note** sent Gate 20's M-1 to Gate 21's cards, and that is still open (M-2).

### C0 (j)
Met: n/a
> E: gates/gate-21_faction_scifi.md L501: "No competition added. The RW tricks use Gate 6 C.6's one-trick rule as written (ED-411)"
> E: 00_program.md L34: "the car-combat games for the death matches"
Not applicable: the gate specifies items, not an activity or a competition.
- R-5's car-combat reference belongs to the Death Race and Cradle Carnage (Gate 66).
- Broadcast moments belong to Gates 66, 71 and 74.
- Even so, the RW tricks give Gate 66 ready replay plays, such as 0074's freeze-then-triple-ram and 0077's armour strip.

### C0 (k)
Met: yes
> E: gates/gate-21_faction_scifi.md L502: "Troop 66: XQ-11's working assumption held (ED-413; A)"
> E: 04_decisions_log.md L23: "a scout may be knocked down or run over in play, and always gets back up unhurt"
Troop 66 is met. The troop appears near these rows in Cradle Carnage and Citizen Strike. Gate 21 is stricter than XQ-11's answer (ED-011), which is allowed:
- no row's effect touches a scout;
- a vehicle with a minor aboard is never frozen, shrunk or floated;
- the troop's kit is never offered.

One result to tell Gate 66: a troop rig ignores four of the seven RW tricks (0073 to 0076). This is listed under Optional.

### C0 (l)
Met: yes
> E: gates/gate-21_faction_scifi.md L503: "No chore. A condition ticks once, in a fight the player already wanted"
> E: gates/gate-21_faction_scifi.md L126: "A condition ticks only in a fight that matters (a bounty target, a job objective, or heat on), once."
No chores is met:
- Issue costs come off contract pay, not as errands;
- the Root Key's once-a-day use is a limit, not a log-in duty;
- reconciliation is a single contract;
- rig weapons are won by beating a seed.

Calibration is the one preparation loop, and it states its payoff: lower failure, more range at Mk. II, and the trick at Mk. III.

### Required corrections
None. Under XD-06, no finding below would make a later gate build something different. Each is one of:
- a wording, record or single-cell fix;
- a question that a named later gate (28, 66, 71 or 89) already owns.

### Minor findings
Each finding gives what is wrong and what a fix should show.

**M-1. Root Key binding** (0061; ED-412; L152)
- What: the key is filed under Gate 4 I14 but bound to its winner and kept in the pocket (see C0 (b)).
- Fix: one sentence saying what "bound to its winner" means (only the winner can use it), and what happens to the key:
  - on death (Gate 7 B4);
  - in a raid (Gate 4 I14);
  - on a visit (Gate 9 A3).
  If any of these departs from the passed rule, add a conflict-register entry.

**M-2. Trial Card S1 and S3 for lines that never kill** (L126, L31; Gate 20 L122; ED-414)
- What: S1 ("drop a target at the far edge") and S3 ("beat armour one grade above") are undefined for SK, BL, GV and BM, which are all lethal=No.
- Fix: one line per such class defining them, or swap in conditions those lines can meet, or hand the question to Gate 28 in so many words.

**M-3. SB-001's no-page reason** (L380; ED-404; L463)
- What: SB-001's family 14 includes SB-006, whose freeze-ray and shrink-beam bullets are the CR and SK lines.
- Fix: correct the premise, then keep or change the hand-off to Gates 28 and 89 on that basis.

**M-4. Declined ideas not recorded**
- What: SB-063 (The Street Card) and SB-064 (Band Edges) land at Gates 13 to 22 but are absent from F.
- Fix: add two F rows ("considered; declined as logged; nothing here"), as Gates 19 and 20 did.

**M-5. Deposit route**
- What: ED-406 (L417) has the deposit paid up front and returned, with hire and cells off the pay. L159 and the FK `cash` cell (L200) take the deposit off the pay too.
- Fix: use one wording in all three places.

**M-6. UB column written as GV only** (L194, L195, L199)
- What: three cells are wrong for CR:
  - CR's 0002 gets `doc04_row` NONE, though L401 and L462 say 97;
  - UB `delivery` leaves out the MI-017 shed that UB `source` opens for CR;
  - U0 `source` names CR, which has no U0 row.
- Fix: give per-line values in the UB column.

**M-7. `era_1` of 0053 to 0055**
- What: these rows say Nothing, but under Gate 10 B2 their XG row, XG-054, makes them Rumour.
- Fix: set Rumour, or log a rule that calibrated rows take Nothing because calibration exists only in Era 2.

**M-8. 0011's Drop source** (L66 to L68; L146)
- What: L68 keeps Gate 16's source "Contract; Drop; Steal" as written. But a piece taken off a faction member goes inert (ED-407), and A's `obtained_how` for 0011 leaves Drop out.
- Fix: say what a dropped 0011 is (an inert trophy, or not a drop at all).

**M-9. Names**
- What:
  - "the Mutant Toads" (L59, L262) instead of Gate 3's "The Brood";
  - `name_check` (L187) wrongly calls "Double Scoop" a Gate 3 name;
  - the seed rigs in L261, L263, L265 and L267 are on no list;
  - "Panzer-Glocke" goes against L61;
  - "the Micro-Nuke" (L30, L547) instead of "Forced Update".
- Fix: use Gate 3's names, and send the unlisted names to Gate 3's screen.

**M-10. XG-135** (L407)
- What: F answers D-31's childishness bar with balance points.
- Fix: one line saying why 0074, the ice-cream-styled row closest to D-31's example, clears the bar. It is a liquid-nitrogen weapon on Gate 3's grimmer hearse, and nothing is thrown as ice cream.

**M-11. Who calibrates stolen faction pieces** (L160; ED-395)
- What: ED-395's lab keeper is a Lab Coat Cabal technician or C.12's Bates Foundation engineer. Neither fits hour ten:
  - a Cabal technician would be calibrating stolen Cabal arms;
  - C.12's engineer serves Black-card guests only (Gate 20 findings M-2).
- Fix: name who calibrates Unkeyed FAC rows, or make hour ten conditional and hand the question to Gate 23.

**M-12. Stale status**
- What: L38, L469 and L499 call Gates 19 and 20 "in review", and L466 calls Gate 20 "not yet passed". Both had passed at the reviewed commit (ED-403, ED-414).
- Fix: update those record lines.

**M-13. Blanker range**
- What: 0024 (L243) says "Range +10%", but range_m stays 2 at Mk. II and Mk. III.
- Fix: set range_m to 2.2 (or 3), or drop the note for BL.

**M-14. GP-05 not named**
- What: Gate 12's gap "Sci-fi faction weapons without joining" (owned by Gate 21, gate-12 L464) is answered in substance but never cited.
- Fix: add one row in F so Gate 12's gap list can be closed.

### Optional
- SB-067's "a rival's contract" is widened to "any other faction's contract" (ED-406). Say so.
- The freeze half of the "shrink-ray/freeze siege turrets" is reasoned only in Criterion (5) (L545). A line in A would help.
- RW rows' `doc04_row`: DOC-04 row 121 names Frostbite and Zorg & Kevin. NONE is defensible, but a note would help.
- MI-018's "rescue one for weapons" is read as a contract plus a Buyout (L383). The idea may have meant a free gift.
- Limit ED-409's "Cold only slows them" to FAC rows, so it is not read against Gate 18's Cold key (0091).
- L124's "never fails in a fight" should read "while the faction maintains it", since Gate 6 E wear still applies.
- FK `store` names the quartermaster while `sold_where` is None. Gate 10 C reads `store` as the place that sells the item.
- Token cells with comments, such as "NONE (Gate 4 I14)" and "NONE (GV)", break the letter of Gate 10 B1. Gate 20 passed with the same habit.
- Label the other five R-4 layers in the depth paragraph (L158 to L161).
- For Gate 66: under ED-413, a troop rig ignores the tricks of 0073 to 0076.

### Earlier passed gates still stand
No passed gate's rule is changed without a logged decision. Gate by gate:

| Gate | What Gate 21 uses | Related finding |
| --- | --- | --- |
| 1 | XG rows owned here are tagged on rows or answered in F | M-10 (XG-135) |
| 3 | Names used as written | M-9 (labels) |
| 4 | F080, F088, F069, J8, I1 and I14 used as written | M-1 (the I14 sentence) |
| 6 | Ranges, C.6's one trick, D.2's rig wear, E and G | none |
| 7 | D1 carry places, C5 chipping, B4 | M-1 |
| 8 | Era 1 states as written | M-7 (cells only) |
| 9 | D1 contracts only, A2, A3, E | M-1 |
| 10 | Schema, A2 filing, E1, E3 | none |
| 12 | C's XG rows; F's move of MI-158 respected; GP-05 answered | M-14 |
| 14, 15, 17 | Named, not changed. ED-327 is read as loadouts, as A2 files grounded kinds | none |
| 16 | 0011 not edited; the offered values sit inside Gate 16's own allowance (its L135) | none |
| 19 | No shared price | none |
| 20 | Ladder, card, lab and PV figures used as written; the Bench narrowing applies to FAC rows only | none |

Gates 13 and 18 are parked. ED-411 reads parked Gate 18's ED-361, with a fallback logged.

### What I read
All files were read at commit 2f7b696, by git show or from the working tree where it is identical.

**Program files**
- the brief;
- 00_program.md (R-1 to R-10, sections 3 and 7);
- 01_roadmap.md (C0, K1 to K4, entries 21, 23 and 66);
- 04_decisions_log.md (ED-011 to ED-414 as cited);
- the deliverable in full (558 lines).

**Earlier gates**
- Gate 1: E, XG-092, XG-135;
- Gate 3: A1 to A3, XO rows;
- Gate 4: F rows, I1, I14, J8;
- Gate 6: C.6, D.2, D.7 to D.10, E, G;
- Gate 7: B3, B4, C5, D1;
- Gate 8: C;
- Gate 9: A1 to A3, D1, E;
- Gate 10: A to E;
- Gate 12: C, F, G;
- Gate 16: 0011;
- Gate 18: the RW rows;
- Gate 20: B, F, ED-393 to ED-399.

**Reviews and working files**
- reviews/gate-20/findings_a1.md, plus the Verdict and Met lines of the Gate 15 to 20 findings;
- working/sandbox_idea_ledger.md (index, SB-001, SB-006, SB-063, SB-064, SB-067);
- working/ideas_session2.md (SB-067);
- working/author_brief_g21.md.

**Sources**
- sources/map/map_idea_ledger.md (MI-017, 018, 050, 051, 053, 056, 134, 158);
- the sources/gdd appendices C and D;
- the GDD PDF through pdftotext (sections 5 to 8 and 10);
- DOC-04 19.4 rows 45, 46, 77, 79, 84, 93, 97, 112, 119, 121 and 123;
- PATHS_IN_THIS_REPO.md and tools/check_gates.py.

**My checks.** I ran my own scripts in /tmp for:
- the D parse and the field map;
- the ladders;
- dominance;
- bands and tiers;
- shared prices against Gates 13 to 20.

I also checked every evidence line above against the reviewed commit, using the checker's own rule.

Nothing in the repo was edited or committed. The tool-call count covers every call up to the final clock reading; it does not include the hand-back call that delivers this report.

Verdict: PASS
Required: none
M-1 Root Key binding: say what "bound to its winner" means on death, in a raid and on a visit (Gate 4 I14, Gate 7 B4, Gate 9 A3).
M-2 Trial Card S1 and S3 are undefined for the SK, BL, GV and BM lines (ED-414's note for Gate 21's cards).
M-3 SB-001's no-page reason is partly wrong: CR and SK sit in family 14 through SB-006.
M-4 Declined SB-063 and SB-064 (Gates 13 to 22) were not considered or recorded.
M-5 The deposit route differs between ED-406 and L159 / the FK cash cell.
M-6 The UB column is written as GV only: 0002's doc04_row (97) and delivery (MI-017 shed).
M-7 era_1 of 0053 to 0055 is Nothing, against XG-054's Rumour (Gate 10 B2).
M-8 0011 keeps Drop as a source while a piece taken off a member is inert, and its obtained_how omits Drop.
M-9 Names: Mutant Toads, the Double Scoop attribution, unlisted seed rigs, Panzer-Glocke, Micro-Nuke.
M-10 XG-135 is answered with balance, not with D-31's childishness bar (0074).
M-11 It is unclear which lab keeper calibrates stolen faction pieces (hour ten).
M-12 Gates 19 and 20 are still called "in review" or "not yet passed".
M-13 The Blanker's Mk. II says "Range +10%" but range_m is unchanged.
M-14 GP-05 is answered but not named.
