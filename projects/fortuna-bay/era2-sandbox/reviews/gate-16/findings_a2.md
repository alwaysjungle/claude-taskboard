Reviewed commit: 516050917bb6e057f5e78adaa0373fb2217950bd
Deliverable: gates/gate-16_smgs_carbines_rifles.md
Critic: general-purpose subagent (Claude Code), Opus 5.5, max effort, launched 2026-12-10T04:43Z
Started: 2026-12-10T04:43Z
Finished: 2026-12-10T05:18Z
Tool calls: 75
Verdict: PASS

### Criterion (1)
Met: yes
> E: gates/gate-16_smgs_carbines_rifles.md L68: "45 B2 and B3 fields and 11 ext keys a value or a token for each of the four classes"
> E: gates/gate-16_smgs_carbines_rifles.md L350: "46 rows (0009 retired, ED-343). Every Gate 10 field is resolved for every row"
> E: 01_roadmap.md L60: "(K1) every row has every field of the Gate 10 schema"
> E: gates/gate-10_item_database.md L238: "A catalogue gate passes only when no row it owns has a PENDING token in a field it owns."
I parsed the row table at the reviewed commit with my own script:
- 46 rows, 16 cells each, no empty cell.
- No cell mixes a value and a token. The only token inside text is in 0011's notes, which are prose.

C's field map gives every class (ST, SF, XO, XD) a value or a token for each of Gate 10's 28 B2 fields, its 17 B3 fields and the 11 WPN ext keys (family_class to relocation, Gate 10 L305). With the row cells, every field resolves for every row.

PENDING appears only where another gate owns the field, so Gate 10's pass rule (L238) holds:
- maker and store: Gate 23.
- web_markup: Gate 92.
- the harm keys (more=PENDING:G27): Gate 27.
- 0011's obtained_how and certification: Gate 21, which owns SB-067's contract terms.

Every combat_stats cell is a key=value list in one order (reload_s, ready_s, range_m, noise, hit_class, shots, modes, more), with modes taken from ED-322's values. One gap touches the schema: retired 0009 has no Not used row (M-3). It leaves none of the 46 rows short of a field.

### Criterion (2)
Met: yes
> E: 01_roadmap.md L60: "(K2) coverage is complete against the gate"
> E: 01_roadmap.md L151: "SMGs (1920s drum-fed to modern PDWs), lever and bolt rifles, battle and assault rifles, carbines, DMRs."
> E: gates/gate-16_smgs_carbines_rifles.md L17: "0001 1920s drum-fed; 0002 1940s stamped; 0003 1940s wartime; 0004 1950s compact"
> E: gates/gate-16_smgs_carbines_rifles.md L25: "Every safari grade G1 to G5 has at least two Gate 16 rows"
> E: gates/gate-16_smgs_carbines_rifles.md L27: "No gate yet has rows for single-shot cartridge rifles, small-bore rimfire rifles or pump-action rifles."
> E: sources/gdd/appendix_d_era2_sandbox_content_v1.md L131: "1920s drum-fed SMGs, stamped grease guns, modern compact SMGs, PDWs."
Every type in the roadmap entry has rows:
- SMGs, from the 1920s drum-fed gun through the stamped, wartime and compact guns to the modern compact SMGs and the PDW (0001 to 0008).
- Rifles in six sub-families, street and graded: lever (LV), bolt (BL), battle (BR), assault (AR), carbine (CB) and marksman (DM).

SB-001's families 7 and 8 (Appendix D L131, L132) are covered, except the anti-materiel and elephant double rifles, which roadmap entry 17 gives to Gate 17. Every safari grade has at least two Gate 16 rows.

Types outside the list (single-shot cartridge, rimfire and pump-action rifles) are named for Gate 28's gap check. F's GDD sweep gives the White Hoods' antique rifles and the ranch rifle a reason for having no row. Coverage is complete against the gate's own list in A.

### Criterion (3)
Met: yes
> E: 01_roadmap.md L60: "(K3) stat values sit inside the Gate 6 model"
> E: reviews/gate-16/findings_a1.md L309: "For BL against DM, one fixed fact on ED-336"
> E: 04_decisions_log.md L376: "In the safari slot the sporting bolt rifle (BL) hits one class harder than the hunting marksman rifle (DM) at every grade they share"
> E: gates/gate-16_smgs_carbines_rifles.md L39: "(Heavy against Medium at G3, Massive against Heavy at G4 and G5; ED-340)"
> E: gates/gate-16_smgs_carbines_rifles.md L214: "0084 is now the dearer row ($1.44M against 0040"
> E: gates/gate-16_smgs_carbines_rifles.md L179: "G1 $18,750 to $25k; G2 $75k to $100k; G3 $300k to $400k; G4 $1.125M to $1.5M; G5 $3.75M to $5M"
> E: gates/gate-06_stats_kit_rating.md L402: "| Safari rifles, scopes and haul rigs | $25k | $100k | $400k | $1.5M | $5M | C.6 tiers; F080 |"
> E: gates/gate-06_stats_kit_rating.md L378: "A dearer item of the same grade buys durability, provenance or looks, never more points."
> E: gates/gate-16_smgs_carbines_rifles.md L227: "No row is equal or better on every key at the same or a lower price."
**a1's R-1, point by point against its "A fix must show" list (a1 L308 to L313).**
1. A fixed fact BL wins against DM at every shared grade, with its number: met.
   - ED-340 makes hit class at a grade a fixed fact, and the rows carry it:
     - G3: 0038 Heavy against 0083 Medium.
     - G4: 0039 and 0040 Massive against 0084 Heavy.
     - G5: 0041 and 0042 Massive against 0085 Heavy.
   - B (L39) and E1 (L202, L204, L211) say the same.
2. E1's table true for every pair that shares a grade, with BR's cover claim and DM's price claim corrected: met.
   - I checked every number in L201 to L212 against the rows for LV/BL, LV/BR, BL/BR, BL/DM and BR/DM. LV and DM share no grade.
   - Each family wins at least one fixed fact from every family it shares a grade with.
   - Cover is no longer counted (L214).
   - DM is the dearest Gate 16 row at G3 ($380k), G4 ($1.44M) and G5 ($4.6M).
3. 0040 rechecked against 0084: met.
   - 0040 ($1.38M, Massive) is now cheaper than 0084 ($1.44M; 10 rounds, 650 m, 0.5 s follow-up).
   - The dearer row wins three facts and the cheaper row wins hit class.
   - No dearer Gate 16 row is beaten on every fixed fact by a cheaper Gate 16 row.

**Fresh checks.** My own script ran over all 46 rows and the merged safari slot (Gates 14, 15 and 16; Gate 17's rows also fit):
- Every graded price is in Gate 6 G's band for its grade, at the matching F001 to F005 tier.
- Points equal the slot's points times the grade's share. Spreads are at most half a share, and no rating passes 100.
- Wear is within ±50% of D.7's 0.5% per hunt, and loss per repair is 1 to 5.
- Loss per repair never rises with price, across the merged slot and inside each street sub-family.
- No Gate 16 price equals a price in Gates 14, 15 or 17.
- No Gate 16 lean repeats another row's lean at its grade.
- Trick-free G4 rows stay under the curios.
- E2 holds for street rows: no row is equal or better on reload, ready, range, noise, hit class, shots and loss per repair at the same or a lower price.

Gate 15's critic's M-11 (shared prices, G3 durability order, repeated G5 lean, tie for cheapest G5) is cleared on Gate 16's side.

**What the fix broke.** ED-340 opens one gap across gates. BOW.0095 loses its G4 edge, and LV and BL now tie or beat Gate 14's flintlock and percussion rows on fixed facts. The full cards still differ: those rows keep their Stopping-power leans and their lower loss per repair. So K3's no-strictly-better test holds as written. The fixed-fact check across gates belongs to Gate 28 (Gate 10 E2), so this is Minor (M-1).

### Criterion (4)
Met: yes
> E: 01_roadmap.md L60: "(K4) every name passes Gate 3"
> E: gates/gate-16_smgs_carbines_rifles.md L353: "Every name is a kind, a decade and a kind, or a generic term (bullpup, PDW, carbine, battle rifle)"
> E: gates/gate-16_smgs_carbines_rifles.md L244: "No row anywhere in the gate uses a real nickname"
> E: gates/gate-03_originality_bible.md L55: "Uzi, Beretta, Kevlar, Hellfire, Stinger (as a name), Crown Vic, G-Wagon"
> E: working/sandbox_idea_ledger.md L105: "leans on a real trademark (Tommy Gun); say"
I read all 46 names. Each is a kind, a decade and a kind, a finish or a grade: for example "1940s stamped SMG", "Sporting bolt rifle, G1", "Hunting marksman rifle, G3". PDW, bullpup, carbine and battle rifle are generic terms.
- No name is a maker, a model designation or a real nickname from Gate 3's barred list.
- SB-001's Fix (no "tommy") is honoured.
- The GDD items keep their XO-06 names (0010, 0011, 0051). 0073 is named by kind (Gate 3 A2).

Two art briefs describe one living model's look (M-8). Those are looks, not names, so K4 holds.

### Criterion (5)
Met: yes
> E: 01_roadmap.md L152: "the gold Micro-SMGs of Las Tóxicas, the 4th Reich MP-pattern guns"
> E: gates/gate-16_smgs_carbines_rifles.md L259: "| Roadmap acceptance (5) | The named items carried with original names (XO rows) | Carried | 0010, 0011 (and 0051)"
> E: gates/gate-16_smgs_carbines_rifles.md L354: "The 4th Reich MP-pattern guns are 0011"
> E: gates/gate-16_smgs_carbines_rifles.md L134: "reload_s=3.6;ready_s=0.6;range_m=20;noise=Very loud;hit_class=Medium;shots=60;modes=Semi/Auto"
> E: gates/gate-03_originality_bible.md L170: "Rachel; GDD thread; story thread (row 77) | Open (proposal)"
Both named items are carried:
- The gold Micro-SMGs of Las Tóxicas are 0010, "Gold-plated micro machine pistols, pair" (DOC-04 row 85).
- The 4th Reich MP-pattern guns are 0011, the plasma-rigged wartime SMG (row 79), with its plain pattern at 0003.

Both are XD named drops and are never sold. Both keep their GDD names through XO-06, which Gate 3 D still holds as an open proposal (L170), and the gate marks it as open.

0010 now takes HGN.0094's facts (closed bolt, Semi/Auto, Medium; holster, Very loud, AMO.HGN service), so ED-327's link is true. The exception is the reload number (M-2).

### C0 (a)
Met: yes
> E: 01_roadmap.md L37: "Every activity or system the gate specifies meets the depth standard (program R-4)"
> E: gates/gate-16_smgs_carbines_rifles.md L39: "Working the bolt takes 1.2 s (straight-pull 0.6 s), so every shot is a decision."
> E: gates/gate-16_smgs_carbines_rifles.md L46: "Pick up a $1.25k stamped SMG or an $850 surplus bolt rifle, and it fires with no tuition."
> E: gates/gate-16_smgs_carbines_rifles.md L51: "with its door at Friend of the House at the Poacher"
> E: gates/gate-16_smgs_carbines_rifles.md L52: "Every row takes SB-003 Bench parts (Gate 24): optics, muzzle parts, magazines, stocks."
B gives each sub-family a handling rule with a number:
- open-bolt delay 0.1 s;
- lever 0.6 s;
- bolt 1.2 s (straight-pull 0.6 s);
- battle-rifle recovery 0.35 s;
- marksman settle 0.8 s.

Each rule also names the skill it rewards and the family's place in the economy. The depth paragraph is concrete at every layer:
- Minute one: a $1.25k SMG or an $850 bolt rifle that fires with no tuition.
- Hour ten and hour fifty: the Friend of the House door at the Poacher's Butcher Shop.
- Customization: SB-003 Bench parts (Gate 24).
- Stakes, money (street $850 to $18k, graded $19k to $4.6M), links, and Era 1 (grounded guns only).

DM's 0.5 s follow-up is missing from B. That is a wording slip (M-6).

### C0 (b)
Met: yes
> E: 01_roadmap.md L38: "Nothing contradicts story canon"
> E: gates/gate-16_smgs_carbines_rifles.md L56: "Nothing above the Era 1 line is shown there (ED-335)."
> E: gates/gate-16_smgs_carbines_rifles.md L357: "No contradiction found with Gates 1 to 15, DOC-04 rows 77, 79, 85 and 87, or the map"
> E: gates/gate-16_smgs_carbines_rifles.md L263: "No row is a Troop 66 weapon."
I checked the GDD items against three sources:
- DOC-04 19.4 rows 77 to 87: Las Tóxicas row 85, the Chrononauts row 79, the White Hoods row 83, the Boomers row 87.
- Gate 8 C and Gate 12 C: XG-037, XG-042, XG-087, XG-092 and XG-115.
- The GDD's faction pages.

What I found:
- The Era 1 story shows grounded guns only (XG-092).
- 0011's Era 1 value is Nothing.
- The faction guns are never sold, which matches how the GDD uses them.
- No row is a Troop 66 weapon.

I found no contradiction with canon or with any passed gate's rule. The fixed-fact gap across gates (M-1) is a balance finding, not a rule change.

### C0 (c)
Met: yes
> E: 01_roadmap.md L39: "Every GDD item it touches carries its DOC-04 19.4 row and era"
> E: gates/gate-16_smgs_carbines_rifles.md L83: "arsenal prep has no 19.4 row) | 0010: 85; 0011: 79"
> E: sources/story/story_plan_doc/doc04_narrative_rules.md L739: "Purse-Head Moms (F-15) and Las Tóxicas (F-16)"
> E: sources/story/story_plan_doc/doc04_narrative_rules.md L733: "The 4th Reich Chrononauts (F-13)"
> E: gates/gate-16_smgs_carbines_rifles.md L80: "0011: Nothing (XG-037; DOC-04 row 79, Era 2)"
> E: gates/gate-16_smgs_carbines_rifles.md L358: "0011 is the only row above the Era 1 line"
- The GDD items carry their 19.4 rows: 0010 row 85, 0011 row 79, 0051 row 87.
- 0073 (Section 7's arsenal prep) has no 19.4 row, and the gate says so.
- 0011 is the only row above the Era 1 line. Its era_1 is Nothing, in line with XG-037.
- DOC-04 is cited from the 9 December export and marked pending (R-9).
- era_2 doors follow ED-333. The web door is unclear (M-7).

### C0 (d)
Met: yes
> E: 01_roadmap.md L40: "Its numbers add up and match the economy model"
> E: gates/gate-16_smgs_carbines_rifles.md L54: "From $850 to $18k street, and $19k to $4.6M graded, all under F080."
> E: gates/gate-04_economy_model.md L343: "Weapons, rocks to anti-materiel and heavy | $0 to $5M"
> E: 04_decisions_log.md L338: "S3 $2,000 to $7,999, S4 $8,000 to $18,749"
> E: gates/gate-06_stats_kit_rating.md L379: "1 to 5 points; better durability only at a higher price"
I worked the numbers out again myself:
- Street prices sit on ED-302's ladder (S2 to S4).
- Graded prices sit in Gate 6 G's safari bands and in Gate 4's weapons range under F080, at the F001 to F005 tiers.
- Points, spreads, wear and loss per repair are inside Gate 6's rules (C.6, D.7, G).
- The XD rows' cash is NONE. Their list prices ($12k, $18k) are read only by Gate 4's fence ladder.
- No price is shared with Gates 14, 15 or 17.

The one number slip is 0010's reload: 3.6 s, where HGN.0094's reload doubled is 4.0 s (M-2).

### C0 (e)
Met: yes
> E: 01_roadmap.md L41: "Every new name passes the naming bible (Gate 3)"
> E: gates/gate-16_smgs_carbines_rifles.md L75: "0073: working, named by kind (Gate 3 A2); it needs no XO-06 line (ED-344)"
> E: gates/gate-03_originality_bible.md L55: "Uzi, Beretta, Kevlar, Hellfire"
See Criterion (4). No name is, to my knowledge, a real trademark, model designation, catchphrase or franchise look. "Micro machine pistols" is XO-06's own wording and stays with Gate 3 (O-3). The two art-brief looks are in M-8.

### C0 (f)
Met: yes
> E: 01_roadmap.md L42: "(f) **Limits.** R-8 holds."
> E: gates/gate-16_smgs_carbines_rifles.md L361: "R-8: no row describes harm to a minor; there is no Troop 66 row"
> E: 04_decisions_log.md L23: "a scout may be knocked down or run over in play, and always gets back up unhurt"
I read R-8 and every row's art brief and notes.
- No row describes harm to a minor, and none describes gore.
- No row is tied to Troop 66 or its scouts, so ED-011 is untouched.
- The harm keys belong to Gate 27 (more=PENDING:G27).

### C0 (g)
Met: yes
> E: 01_roadmap.md L43: "Every adopted sandbox idea (SB-nnn) whose"
> E: working/sandbox_idea_ledger.md L25: "The Armoury Codex | Gate 13 to 22, 28"
> E: gates/gate-16_smgs_carbines_rifles.md L33: "(rifles: LV, BL, BR, AR, CB, DM) cuts it by 5% for every rifle and carbine"
> E: gates/gate-16_smgs_carbines_rifles.md L362: "SB-001 carried with every Fix line and its two Codex families"
> E: gates/gate-16_smgs_carbines_rifles.md L266: "Gate 1 E and the Gate 2 addendum land no MI idea in sandbox Gate 16."
Sandbox ideas:
- SB-001 (the Armoury Codex) is carried with its Fix lines: no real nickname, and SB-001's own two families (7 and 8) at +5% reload, numbered as Gate 15's ED-319 keeps them.
- SB-067 is named on 0011 for Gate 21.
- SB-002 (the declined house table), SB-005, SB-063, SB-064 and SB-074 are considered, each with its decision.
- SB-063's and SB-064's durability claims are narrowed to what the checks prove.
- SB-074 waits on XQ-65.

Map ideas:
- I searched the map idea ledger for "Gate 16". Its hits, such as MI-089's freight line, are the map program's gates.
- None names sandbox Gate 16, and the gate records that Gate 1 E lands none here.

Family 8's page list leaves out SB-001's anti-materiel and elephant rifles, which Gate 17's ED-345 adds (M-5).

### C0 (h)
Met: yes
> E: 01_roadmap.md L44: "Everything waiting on Rachel, the story thread or the map thread is marked so"
> E: gates/gate-16_smgs_carbines_rifles.md L363: "XQ-76 to XQ-78 are working assumptions, not decided. XO-06 is open at Gate 3 D and marked so."
> E: CROSS_THREAD_QUESTIONS.md L45: "Rank doors at the counter plus the web store (ED-333). Gate 23 may add a black-market door on top"
Everything that is waiting is marked as waiting:
- XQ-76 to XQ-78 are open in CROSS_THREAD_QUESTIONS (L43 to L45), and the gate calls them working assumptions.
- XO-06 is open at Gate 3 D.
- SB-074 waits on XQ-65.
- DOC-04 is marked pending.
- The car-seat and cover rules are marked as working design for Gate 27 (ED-344).
- 0011's contract fields are PENDING:G21.

Nothing that is waiting is presented as decided.

### C0 (i)
Met: yes
> E: 01_roadmap.md L48: "Every passed gate it touches still stands"
> E: gates/gate-10_item_database.md L521: "Gate 95 runs these checks over the whole file, and Gate 28"
> E: gates/gate-16_smgs_carbines_rifles.md L216: "Gate 28 runs the combined fixed-fact check over the three gates."
> E: gates/gate-14_bows_thrown_blackpowder.md L167: "reload_s=16;ready_s=1.1;range_m=110;noise=Loud;hit_class=Massive"
> E: gates/gate-15_handguns.md L53: "Range to 160 m (0096, the longest in the slot), heavy to massive hits"
> E: 04_decisions_log.md L352: "where two families share a slot, neither family"
Gate 16 v2 moves only its own rows. Gates 14 and 15 are not edited in this commit, and every clash with them was resolved on Gate 16's side (ED-342, ED-343). The commit's other edits change no passed gate's rule: the decisions log, CROSS_THREAD_QUESTIONS, the roadmap's free-ID line and Gate 12 C's XG-092 gate list (see "Earlier passed gates still stand").

One qualification is M-1:
- On ED-336 and ED-340's own list, LV and BL tie or beat Gate 14's flintlock and percussion rows (BOW.0085, 0086, 0094, 0095, 0096) at every shared grade.
- At each grade, a cheaper BL or LV row does so.
- Before v2, BOW.0095's Massive hit was its edge over BL at G4. ED-340 removed it.
- So ED-316 is not met for these family pairs. L216 says otherwise, and Gate 15 L53's "the longest in the slot" is no longer true.

Gate 10 E2 (L521) gives the check across all the arms to Gate 28, and Gate 16 names Gate 28 for it. The passed gates' rules are intact, and the balance call belongs to Gate 28.

### C0 (j)
Met: n/a
> E: 01_roadmap.md L45: "Every activity that has a reference Rachel named (program R-5) states how it delivers that feel."
> E: 01_roadmap.md L50: "The competitions of this roadmap are those of Gates 9 (hosted competitions), 51, 52, 55 to 62, 66 to 73 and 75."
> E: gates/gate-16_smgs_carbines_rifles.md L365: "No competition added. The safari"
The gate is a catalogue. It adds no competition, so the roadmap's list is unchanged, and it specifies no activity that has a reference Rachel named. The safari's broadcast moments belong to Gate 47, and Citizen Strike's to Gate 71.

### C0 (k)
Met: yes
> E: 01_roadmap.md L47: "Every game or system in which Troop 66 appears follows XQ-11"
> E: gates/gate-16_smgs_carbines_rifles.md L361: "there is no Troop 66 row, and the troop"
> E: gates/gate-16_smgs_carbines_rifles.md L263: "No row is a Troop 66 weapon."
Troop 66 appears only in F, which says no row belongs to the troop and its guns are never offered. That follows XQ-11's working assumption.

### C0 (l)
Met: yes
> E: 01_roadmap.md L46: "Nothing is domestic busywork"
> E: gates/gate-16_smgs_carbines_rifles.md L367: "No chore: no cleaning or upkeep loop."
There is no cleaning, upkeep or handloading loop.
- Reloads are timed inputs inside the fight.
- Repair is a store or bay visit (Gate 6 E).
- Bench parts are customization with a payoff (Gate 24).

### Required corrections
None. a1's R-1 is met on all three points of its "A fix must show" list (Criterion (3)). Nothing else I found would make a later gate build something different.

### Minor findings
**M-1. Merged safari slot: Gate 14's black-powder rifles lose every fixed fact (L216; ED-316, ED-336, ED-340).**
- L216 says Gate 14's families "win silence or the held first shot".
  - That is true of bows, which are Silent, and of crossbows, which hold a spanned first shot.
  - It is false of the flintlock and percussion rifles. They are Loud like LV and BL, and they hold no shot that a chambered bolt rifle does not.
- ED-336 and ED-340's list is follow-up, magazine, range, noise, carry and hit class. On it, these Gate 16 rows tie or beat a Gate 14 row of the same grade while costing less:
  - G1: 0034 ($19k; 400 m, 5 rounds, Heavy) against BOW.0085 ($19.5k; 120 m, one shot, 24 s reload, Heavy).
  - G2: 0024 ($80k) and 0036 ($84k) against BOW.0086 ($88k).
  - G3: 0038 ($330k) against BOW.0094 ($385k).
  - G4: 0039 ($1.25M) and 0040 ($1.38M) against BOW.0095 ($1.4M). This pair is new in v2: ED-340 made 0039 and 0040 Massive, which removed BOW.0095's only edge. BL also wins carry here (Medium against Heavy).
  - G5: 0041 ($3.95M) and 0042 ($4.25M) against BOW.0096 ($4.8M).
- LV's G1 rows (0023, 0025) do the same to BOW.0085, at higher prices.
- The Gate 14 rows keep their Stopping-power leans and their lower loss per repair. So K3's literal test holds, but ED-316's rule ("neither family's fixed facts may dominate") fails for these pairs.
- Related clashes:
  - Gate 15 B2 calls BOW.0096's 160 m "the longest in the slot" (L53). That is untrue beside Gate 16's 180 to 700 m.
  - Three fixed-fact lists now govern one slot: Gate 15 B2, Gate 16's ED-336 and ED-340, and Gate 17's ED-349. Under Gate 17's list, BOW.0094 wins ready (1.0 against 1.1 s).
- Why Minor:
  - Gate 10 E2 (L521) gives the check across all the arms to Gate 28, whose acceptance is no dominant item at any band.
  - Gate 16 already names Gate 28 for it, and correcting this gate's text would not change what Gate 28 builds.
  - The remedy needs a decision across gates, because Gate 14 has passed.
- Fix:
  - Correct L216 for the flintlock and percussion rifles.
  - List these pairs with their numbers in E1 for Gate 28, noting what ED-340 changed at G4.
  - Optionally, propose a fixed fact the black-powder rifles should win, such as the double rifle's second-barrel follow-up stated as a number.

**M-2. 0010's reload and family (L134; ED-343).**
- The reload number is wrong.
  - ED-343 says the pair doubles HGN.0094's rounds and reload.
  - HGN.0094 has reload_s=2 and 30 rounds (Gate 15 L160), so the pair should have 4.0 s and 60 rounds.
  - 0010 has 3.6 s, which is v1's doubled 1.8 s.
- The family is split.
  - 0010 is filed in SM, so it takes family 7's Codex page, SM handling and the SM tell.
  - Its pattern sits in Gate 15's MP family: Codex family 6 (ED-319), with MP handling (Gate 15 L37).
- Fix: set reload_s=4, or log why it is 3.6. Then either say which family's page, handling and tell govern 0010, or file it as MP with its notes naming HGN.0094 (Gate 10 A1's re-filing rule).

**M-3. 0009's ID (L3; ED-343).**
- 0009 has been removed from the table.
- Gate 10 A1 (L51, L52; program R-6) keeps a withdrawn row with the status Not used. Its notes name the row that replaced it, here HGN.0091.
- Fix: restore 0009 as a Not used row that names HGN.0091.

**M-4. Two texts for four decisions (G L277 to L281 against the log's L368 to L372).**
- G shows rewritten texts:
  - ED-332 amended to modes;
  - ED-333 without the micro SMG;
  - ED-334 restated;
  - ED-336 with hit class.
- The log keeps the v1 texts:
  - ED-332 with mode and its Lever and Bolt values;
  - ED-333 with the micro SMG at Stranger;
  - ED-336 without hit class.
- ED-340, ED-341 and ED-343 replace them in effect, so anyone who reads the whole log gets the right rule.
- Fix: keep the v1 texts in G and point to ED-340 to ED-343, or mark the log entries "amended by".

**M-5. Clashes with Gate 17, which is under review (noted, not judged).**
- Family 8's pages:
  - B (L33) lists them as LV, BL, BR, AR, CB and DM.
  - SB-001's family 8 (Appendix D L132) also has the anti-materiel and elephant double rifles.
  - Gate 17's ED-345 joins SN, AM and EL pages to family 8.
- The modes values:
  - ED-341 sets lever and bolt guns to modes=Semi, which is Gate 15's revolver reading.
  - Gate 17's ED-351 adds Bolt, Pump, Single and Crank, and HVY.0101 is modes=Bolt.
  - Gate 27 needs one answer.
- Fix: add a line in B naming Gate 17's pages, and a note for Gates 27 and 28 on the modes values.

**M-6. Wording slips.**
- L216 says the revolver "gives up magazine", but its six rounds beat BL's and BR's five.
- L227 calls modes "a fixed fact of the family", but it varies inside SM and CB. Leaving it out of E2 is the cautious choice, so E2's result stands.
- DM's 0.5 s follow-up is in E1 (L204, L211) but not in B (L43).
- L211 counts "the lower price" as a fixed-fact win.
- L210 lists a tie (hit class) in BR's wins column.
- B's open-bolt and closed-bolt lists (L37) leave out 0011.

**M-7. Web door against rank doors (C L81, L86; XQ-78).**
- Known and Regular rows are sold at the counter and on the web (sold_where Both).
- era_2 names only the counter rank, yet Gate 10 E4 (L541) makes era_2 the source's door.
- The web store gives no rank (ED-132), and nothing in Gate 16 says the web honours the counter's rank door.
  - XQ-75's wording ("on the web from Stranger rank") reads as if it does.
  - Gate 17 avoids the question by selling its rank-gated rows at the Counter only.
- Fix: add one sentence in C saying a rank-gated row goes on the web only once its counter door is open, or make those rows Counter only.

**M-8. Art briefs that describe a living model's look.** Gate 3 L45 says every item and look is the game's own.
- 0008's brief describes one real PDW's calling card: a rounded bullpup shell with a translucent 50-round magazine along the top.
- 0064's brief describes one real bullpup's: a short one-piece shell with a carry-handle optic.
- 0005's drum-style rear sight is a near-hit, since it is one detail.
- Why Minor: Gate 15's critic sorted the same case this way (Gate 15 a1 M-8), and the art gate tests looks under Gate 3 before drawing.
- Fix: change a signature element of each, such as the magazine's position or form for 0008 and the optic for 0064, or write Gate 3's four-element lines for them.

### Optional
- **O-1.** 0010 and 0011 drop from faction members, and their list prices ($12k, $18k) reach the fence ladder (Gate 4 L483) with no drop rate or cap. Gate 4's I2 to I14 have no rule for weapons dropped by NPCs. Name the owner (Gate 21 or 23).
- **O-2.** Gate 17's HVY.0101 (a scoped service sniper rifle, 1940s pattern) is close to Gate 16's 0031 with a scope fitted. Gate 16 treats scopes as ATT.OPT rows, so this is a note for Gate 28's duplicate check.
- **O-3.** "Micro machine pistols" (XO-06's wording) is a near-hit to settle with Gate 3 at logging, where the hyphen question already sits.

### Earlier passed gates still stand
**Passed gates.**
- Gates 1 to 12, 14 and 15 stand. Gate 16 changes none of their rules.
- Gates 14 and 15 are not edited in this commit, and every v2 change against them is on Gate 16's side.
- Two sentences in them are made untrue by Gate 16's rows: Gate 15 L53, and the black-powder fixed facts. Both go to Gate 28 with M-1.
- Gate 13 is parked at version 4. Its ED-316 is applied as a logged decision.
- Gate 17 has not passed and is judged by its own critic.

**Other edits in this commit:**
- The roadmap changes only the next-free-IDs line.
- Gate 12 C only adds to XG-092's gate list.
- CROSS_THREAD_QUESTIONS only appends XQ-79 to XQ-81.
- The decisions log only appends ED-340 to ED-354.

**Gate 16's own decisions.** ED-340 to ED-344 adopt Gate 15's key and round class, move only Gate 16 rows, and mark working design for Gate 27. None changes a passed rule.

**Gate 17's decisions, noted for its critic:**
- ED-346 keeps Gate 10 B3's tiers.
- ED-347 and ED-348 do not contradict Gate 6 G or Gate 8. ED-348 waits on XQ-80.
- ED-351 extends Gate 15's modes values without changing Gate 15's rows, but it clashes with ED-341 (M-5).
- ED-352 widens how Gate 5 T5's "rare stock" is read (Gate 10 E4, ED-190) to tier 1 and 2 street rows. It is logged, but it widens a passed gate's reading, so I flag it.

### What I read
I read every file at the reviewed commit through git show. The working tree's HEAD is 3134c47, which is later than that commit. I checked every evidence line above against the commit's text with a script.
- **Brief and Gate 16:**
  - reviews/gate-16/brief_a2.md, in full.
  - gates/gate-16_smgs_carbines_rifles.md v2, in full, and its diff against working/gate-16_smgs_carbines_rifles_v1_archive.md.
- **Program:**
  - 00_program.md sections 2, 3 and 7.
  - 01_roadmap.md: C0, K1 to K4, the Phase 2 preamble, and entries 16, 17 and 28.
  - PATHS_IN_THIS_REPO.md.
- **Earlier reviews:**
  - reviews/gate-16/findings_a1.md, in full.
  - reviews/gate-15/findings_a1.md M-11 and M-12, and the closing lines.
  - reviews/gate-14/findings_a1.md and reviews/gate-12/findings_a2.md, closing lines only.
- **Passed gates:**
  - Gate 10: A1, A2, B2 to B4, C, E1 to E4.
  - Gate 6: C.6, D.7, G.
  - Gate 4: F001 to F005, F080, F082, the fence ladder, I2 to I14.
  - Gate 3: A1, A2, A5 (the look test), the barred list, D (XO-06).
  - Gate 5: T5.
  - Gate 7: D1.
  - Gate 8: C (XG-037, XG-042, XG-087, XG-092, XG-115).
  - Gate 12: C and G.
  - cross_system_table.md: the arms and weapon rows.
  - Gate 14: B, E, and its graded safari rows including BOW.0085, 0086 and 0094 to 0096.
  - Gate 15: B, the modes reading, HGN.0021 to 0024, 0040 to 0043 and 0091 to 0094.
- **Gate 17 v1:** E1; HVY.0005 to 0007, 0101 and 0114 to 0116; ED-345 to ED-354.
- **Registers:**
  - 04_decisions_log.md: ED-011, ED-042, ED-132, ED-302, ED-316, ED-319, ED-322, ED-323, ED-327 and ED-329 to ED-354.
  - CROSS_THREAD_QUESTIONS.md: XQ-65 and XQ-75 to XQ-81.
  - working/sandbox_idea_ledger.md: the index; SB-001, SB-002, SB-005, SB-063, SB-064, SB-067 and SB-074; the Session 2 retry votes and Fix lines.
- **Sources:**
  - sources/gdd/appendix_d_era2_sandbox_content_v1.md: families 6 to 8 and the Codex.
  - The GDD v2.12 PDF (pdftotext to /tmp): the faction tables, Citizen Strike, Section 7's arsenal prep, the White Hoods and the ranch rifle.
  - sources/story/story_plan_doc/doc04_narrative_rules.md: 19.4 rows 77 to 87.
  - sources/map/map_idea_ledger.md: every Gate 16 mention, MI-002, MI-015 and MI-089.
- **Tools:**
  - tools/check_gates.py, for its format rules only.
  - My own scripts in /tmp, outside the repository. They cover row parsing, bands, tiers, points, spreads, wear, loss per repair and durability order across the merged slot and the street sub-families, street dominance, the fixed-fact pairs, and prices shared with Gates 14, 15 and 17.

Verdict: PASS
R-n: none
M-1: L216 is false for Gate 14's flintlock and percussion rifles; LV and BL tie or beat them on ED-336/ED-340's fixed facts at every shared grade, more cheaply at each grade, and ED-340 removed BOW.0095's G4 edge; correct L216 and list the pairs for Gate 28.
M-2: 0010's reload is 3.6 s where HGN.0094's doubled is 4.0 s, and 0010 is filed in SM while its pattern is in Gate 15's MP family; fix the number and say which page, handling and tell govern it.
M-3: Retired 0009 is deleted instead of kept as a Not used row naming HGN.0091 (Gate 10 A1).
M-4: G shows ED-332, ED-333, ED-334 and ED-336 rewritten while the log keeps the v1 texts; point to ED-340 to ED-343 instead.
M-5: Clashes with Gate 17: family 8's page list leaves out SB-001's anti-materiel and elephant rifles (ED-345), and ED-341's modes=Semi for lever and bolt guns meets ED-351's Bolt and Pump; Gate 27 needs one answer.
M-6: Wording slips: revolver magazine (L216), modes called a family fact (L227), DM follow-up missing from B, price counted as a fixed fact (L211), a tie in BR's wins column (L210), 0011 missing from B's open-bolt and closed-bolt lists.
M-7: Known and Regular rows are also sold on the web, but nothing says the web honours the counter's rank door; add one sentence, or sell them at the Counter only.
M-8: 0008's and 0064's art briefs each describe one living model's look (0005's drum sight is a near-hit); change a signature element.
