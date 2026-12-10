Reviewed commit: 7834546982f3c71cfe6e3bddc8c44a4258768251
Deliverable: gates/gate-16_smgs_carbines_rifles.md
Critic: general-purpose subagent (Claude Code), Opus 5.5, max effort, launched 2026-12-10T03:45Z
Started: 2026-12-10T03:45Z
Finished: 2026-12-10T04:22Z
Tool calls: 75
Verdict: REVISE

### Criterion (1)
Met: yes
> E: gates/gate-16_smgs_carbines_rifles.md L66: "45 B2 and B3 fields and 11 ext keys a value or a token for each of the four classes"
> E: gates/gate-10_item_database.md L238: "A catalogue gate passes only when no row it owns has a PENDING token in a field it owns."
> E: gates/gate-16_smgs_carbines_rifles.md L102: "0010 NONE; 0011 PENDING:G21"
> E: gates/gate-16_smgs_carbines_rifles.md L128: "mode=Auto; Burst;more=PENDING:G27"

I parsed D's 47 rows myself. Each has 16 cells, none empty, and no cell holds both a value and a token.

I then resolved every Gate 10 field through C's field map for the four classes (ST, SF, XS, XD). That covers the 28 B2 core fields, the 17 B3 gear fields and the 11 WPN ext keys, and every one resolves to a value or a single token for every row.

PENDING appears only in fields another gate owns:
- `maker` and `store`: Gate 23;
- `web_markup`: Gate 92;
- harm inside `combat_stats`: `more=PENDING:G27`, Gate 27 (ED-303, ED-332);
- 0011's `obtained_how`: Gate 21 (Gate 10 L305).

K1 holds. Two slips do not change what a later gate builds:
- nine two-mode cells break the key=value list (M-5);
- a few field values contradict the class text or each other (M-6).

### Criterion (2)
Met: yes
> E: 01_roadmap.md L151: "SMGs (1920s drum-fed to modern PDWs), lever and bolt rifles, battle and assault rifles, carbines, DMRs."
> E: sources/gdd/appendix_d_era2_sandbox_content_v1.md L131: "1920s drum-fed SMGs, stamped grease guns, modern compact SMGs, PDWs"
> E: gates/gate-16_smgs_carbines_rifles.md L17: "0001 1920s drum-fed; 0002 1940s stamped; 0003 1940s wartime"
> E: gates/gate-16_smgs_carbines_rifles.md L268: "Coverage boundary: anti-materiel rifles, sniper rifles and the elephant double rifle are Gate 17"

All seven sub-families in A have rows: SM 11, LV 5, BL 12, BR 5, AR 5, CB 4 and DM 5, which makes 47. Together they cover every item in the roadmap deliverable and in SB-001's families 7 and 8 (Appendix D L131 to L132):
- SMGs: drum-fed, stamped, compact and PDW;
- rifles: lever, bolt, battle, assault and marksman;
- carbines.

ED-338 names the types left out to their gates, and this matches the roadmap's Gate 17 entry (L156). Coverage is complete against the gate's own list and against the roadmap. Two minors:
- 0009's filing against ED-338's "machine pistols are Gate 15's" (M-2);
- types that are missing everywhere or have only one pattern (M-8).

### Criterion (3)
Met: no
> E: gates/gate-16_smgs_carbines_rifles.md L195: "the table shows that each family wins one fixed fact and gives up another"
> E: gates/gate-16_smgs_carbines_rifles.md L200: "The only line at all five grades. It has the most rows per band"
> E: gates/gate-16_smgs_carbines_rifles.md L202: "No entry below G3, a lighter hit at G3 (Medium), and the top price of each band it is in"
> E: gates/gate-16_smgs_carbines_rifles.md L149: "Sporting bolt rifle, heavy barrel, G4 | SF | BL | $1.42M"
> E: gates/gate-16_smgs_carbines_rifles.md L149: "reload_s=3.5;ready_s=1.1;range_m=480;noise=Loud;hit_class=Heavy;shots=5"
> E: gates/gate-16_smgs_carbines_rifles.md L169: "Hunting marksman rifle, G4 | SF | DM | $1.35M"
> E: gates/gate-16_smgs_carbines_rifles.md L169: "reload_s=2.4;ready_s=1.2;range_m=650;noise=Loud;hit_class=Heavy;shots=10"
> E: 04_decisions_log.md L372: "Where families share the safari rifle slot, E1"

**What holds.**
- *Ranges.* I rechecked every graded row against Gate 6 G:
  - each price sits in its grade's band (25% under F001 to F005, up to the ceiling);
  - rating points equal the grade's share;
  - no spread moves more than half of one rating's share;
  - no rating passes 100;
  - wear stays inside D.7's 0.5% per hunt ±50%;
  - max loss per repair stays between 1 and 5.
- *Street rows.* My own pairwise check on the working keys found no row equal or better on every key at the same or a lower price, so E2 holds.
- *Inside one family.* The dearer rows differ only in durability and spread: 0025 over 0023, 0035 over 0034, 0037 over 0036, 0040 over 0039, and 0042 over 0041.

**What fails: the choice between families in the safari slot.** ED-336 lets families that share the slot differ beyond spread on one condition: E1's table must show that each family wins one fixed fact and gives up another. The fixed facts are action, follow-up time, magazine, range class, noise and carry.

By the table's own entries, DM (G3 to G5) against BL (G1 to G5) comes out like this:
- follow-up: DM 0.5 s against BL 1.2 s;
- magazine: DM 10 against BL 5;
- range: DM 600 to 700 m against BL 400 to 500 m;
- noise: equal (Loud);
- carry: equal (Medium);
- action: a kind, not a number, and E1 claims no win from it.

BL wins nothing. The table hides this in three ways:
- BL's "win" (all five grades, the most rows) is not a fixed fact.
- BR's "shots that go through light cover" is not BR's alone. B gives the cover rule to full-power rounds (L38), and BL and DM also fire AMO.RFL (full-power) (L110, L114).
- DM's "top price of each band" is false at G4.

At G4 the dearer 0040 ($1.42M) is level with the cheaper 0084 ($1.35M) on hit class (Heavy) and on max loss per repair (2). It is worse on:
- range: 480 m against 650 m;
- magazine: 5 against 10;
- reload: 3.5 s against 2.4 s;
- follow-up.

It is better only by 0.1 s on ready and 0.1% on wear.

So ED-336's condition is not met, and the catalogue does not show a meaningful choice between these two families at G3 to G5 (R-1). The other pairs that share a grade do pass: LV and BL, LV and BR, BL and BR, BR and DM. LV and DM share no grade. Gate 15's same-slot rows clash with this gate's checks (M-1).

### Criterion (4)
Met: yes
> E: gates/gate-16_smgs_carbines_rifles.md L333: "No maker or model name, and no real nickname"
> E: gates/gate-03_originality_bible.md L55: "Uzi, Beretta, Kevlar, Hellfire, Stinger (as a name), Crown Vic, G-Wagon"
> E: gates/gate-16_smgs_carbines_rifles.md L125: "1940s stamped SMG | ST | SM | $1.2k"

I read all 47 names. Each is one of three things: a kind, a decade with a kind, or a generic term (bullpup, PDW, carbine, battle rifle). None uses a maker, a model, a real nickname or anything on Gate 3's banned list.

The GDD's real names are replaced: Micro-Uzis, MP40s, M1 Garands and M4 carbines. "Tommy" is dropped, which carries SB-001's Fix. I do not believe any name is a real trademark or franchise term. Two near-hits are recorded in O-1.

### Criterion (5)
Met: yes
> E: 01_roadmap.md L152: "are carried with original names (XO rows)"
> E: gates/gate-03_originality_bible.md L170: "plasma-rigged wartime SMGs"
> E: gates/gate-16_smgs_carbines_rifles.md L334: "The 4th Reich MP-pattern guns are 0011"
> E: gates/gate-16_smgs_carbines_rifles.md L133: "Gold-plated micro machine pistols, pair | XD | SM | $12k"

Both named items are carried with original names:
- Las Tóxicas' gold Micro-SMGs are 0010, "Gold-plated micro machine pistols, pair".
- The 4th Reich MP-pattern guns are 0011, "Plasma-rigged wartime SMG".

Both use XO-06's forms (Gate 3 L170; ED-042, decisions log L66), and so does the Boomers' 1940s service rifle (0051). The XO row is marked open at Gate 3 D as Rachel's proposal (L73). 0010's linked plain pattern does not match 0010's own facts (M-2), but that does not touch the naming.

### C0 (a)
Met: yes
> E: 01_roadmap.md L37: "Every activity or system the gate specifies meets the depth standard"
> E: gates/gate-16_smgs_carbines_rifles.md L44: "Pick up a $1.2k stamped SMG or an $850 surplus bolt rifle, and it fires with no tuition"
> E: gates/gate-16_smgs_carbines_rifles.md L37: "Working the bolt takes 1.2 s (straight-pull 0.6 s), so every shot is a decision"

B's handling table gives each of the seven families the Phase 2 handling model (roadmap L132). Each entry has concrete times and ranges, the skill it rewards, a below-30% tell, its economy place and its era.

B's depth paragraph is concrete in every layer:
- minute one: priced rows that need no tuition;
- hour ten: SMG taps, topping up the lever gun, cover, the service rifle's clip ping, and the Known door;
- hour fifty: G4 and G5 safari rows behind the Friend of the House door;
- customization: SB-003 parts and SB-004 finishes;
- stakes: Gate 6 E failures, lost magazines, noise;
- money: $850 to $4.6M;
- links;
- Era 1: the story's grounded guns only (L54).

Two slips are minor:
- the car-seat rule cites a Gate 7 rule that does not exist, and the Links line is bare gate numbers (M-10);
- the Codex bonus changes SB-001 (M-3).

### C0 (b)
Met: yes
> E: 01_roadmap.md L38: "Nothing contradicts story canon"
> E: gates/gate-08_era_line.md L305: "The Chrononauts (F-13) | Nothing | Sight (L8) | Found: contracts"
> E: gates/gate-16_smgs_carbines_rifles.md L265: "It is Era 2 only, Found through Chrononaut contracts"
> E: sources/story/story_plan_doc/doc04_narrative_rules.md L741: "Boomers (F-19), LARPers (F-20) and AntiFun (F-25)"

I checked the three faction items against DOC-04 19.4 and Gate 8's era line:
- 0011 matches XG-037: Era 1 Nothing, Found through contracts.
- 0010 (Las Tóxicas, row 85) is grounded, so it is Day 1 in Era 2.
- 0051 (the Boomers, row 87) is grounded.

Troop 66's guns are not offered, as the roadmap requires (L156). I found no contradiction with Rachel's rulings, the map program, adopted MI ideas or a passed gate's canon. The rule breaks I found are judged under (i).

### C0 (c)
Met: yes
> E: 01_roadmap.md L39: "Every GDD item it touches carries its DOC-04 19.4 row and era"
> E: gates/gate-16_smgs_carbines_rifles.md L81: "has no 19.4 row) | 0010: 85; 0011: 79"
> E: gates/gate-16_smgs_carbines_rifles.md L78: "0011: Nothing (XG-037; DOC-04 row 79, Era 2)"
> E: sources/story/story_plan_doc/doc04_narrative_rules.md L733: "The 4th Reich Chrononauts (F-13) | 8 | 2 | W-02: PG-03.L8"

The 19.4 rows match DOC-04: 0010 is row 85, 0011 is row 79 and 0051 is row 87. Each carries its era. 0011 is the only row above the Era 1 line, and its `era_1` is Nothing. 0073 has no 19.4 row, and the gate says so.

The GDD sweep misses two weapon mentions and leaves the carbines' XO line open (M-9).

### C0 (d)
Met: yes
> E: 01_roadmap.md L40: "Its numbers add up and match the economy model"
> E: gates/gate-04_economy_model.md L343: "Weapons, rocks to anti-materiel and heavy | $0 to $5M"
> E: 04_decisions_log.md L338: "S2 $500 to $1,999, S3 $2,000 to $7,999, S4 $8,000 to $18,749"
> E: gates/gate-16_smgs_carbines_rifles.md L52: "From $850 to $18k street, and $19k to $4.6M graded, all under F080."

I checked every price myself:
- All 47 sit inside Gate 4's weapons range.
- The street rows sit on ED-302's ladder from S2 to S4, and all are tier 0 (ED-331).
- The graded rows sit in Gate 6 G's bands under F001 to F005 (Gate 6 L402).
- Rating totals and spreads add up.
- Within a grade, max loss per repair never rises with price, both in Gate 16's own rows and when Gate 14's rows are merged in.
- The trick-free G4 rows stay under Gate 14's curios.
- Every row of a grade carries the same points, so Gate 6 G's "never more points" holds.

Two related findings are judged elsewhere:
- the order between BL and DM is a dearer-row and choice question, under (3) and (i);
- the clash with Gate 15's same-slot rows is M-1.

### C0 (e)
Met: yes
> E: 01_roadmap.md L41: "Every new name passes the naming bible (Gate 3)"
> E: gates/gate-16_smgs_carbines_rifles.md L230: "No row anywhere in the gate uses a real nickname"
> E: gates/gate-03_originality_bible.md L271: "Slag Bros Armoury, Strike Lab, The Poacher"

As under K4, the rows are named by kind, and the sellers are Gate 3's names (the Poacher's Butcher Shop, the arms counters). I found no name I believe is a real trademark, model name, catchphrase or franchise look, so nothing is Required under (e). The near-hits are O-1.

### C0 (f)
Met: yes
> E: 00_program.md L40: "No harm to minors anywhere"
> E: gates/gate-16_smgs_carbines_rifles.md L341: "no row describes harm to a minor; there is no Troop 66 row"

R-8 holds. No row, art brief or handling text describes harm to a minor. There is no Troop 66 row, and no Troop 66 weapon is offered. I found no other hard-limit content.

### C0 (g)
Met: yes
> E: working/sandbox_idea_ledger.md L25: "The Armoury Codex | Gate 13 to 22, 28"
> E: working/sandbox_idea_ledger.md L105: "leans on a real trademark (Tommy Gun); say"
> E: gates/gate-16_smgs_carbines_rifles.md L251: "Gate 1 E and the Gate 2 addendum land no MI idea in sandbox Gate 16"
> E: sources/map/map_idea_ledger.md L1502: "Citywide, and the foundry-to-docks freight line (Gate 16). Gates 16, 77, 78 and 95."

The ideas that land here are carried:
- SB-001 (adopted, lands here) is carried: its families, its handling, and its Fix (no "tommy"). The exception is the Codex +5%: Gate 16 makes seven bonuses where SB-001 has two families, with no logged decision (M-3).
- SB-003, SB-004 and SB-007 are linked.
- The declined SB-002, SB-005, SB-063 and SB-064 are named as considered. However, F's claims that the durability Fixes of SB-063 and SB-064 are honoured are false for the street rows (M-4).
- SB-074 is marked pending XQ-65.

No adopted session 2 idea names this gate. SB-067 lands at Gates 21 and 23 but bears on 0011 (M-7).

No MI idea lands here through Gate 1 E. The map ledger's "Gate 16" (L1502) is the map program's own gate, and F says so.

### C0 (h)
Met: yes
> E: 01_roadmap.md L44: "Everything waiting on Rachel, the story thread or the map thread is marked so"
> E: gates/gate-16_smgs_carbines_rifles.md L343: "XQ-76 to XQ-78 are working assumptions, not decided"
> E: gates/gate-03_originality_bible.md L170: "Rachel; GDD thread; story thread (row 77) | Open (proposal)"
> E: gates/gate-16_smgs_carbines_rifles.md L31: "which is split and waiting on Rachel (XQ-65)"

Everything that is waiting on someone is marked:
- XQ-76 to XQ-78 are Open in CROSS_THREAD_QUESTIONS.md (L43 to L45) and are written as working assumptions.
- XO-06's names are marked as Rachel's open proposal (L73).
- SB-074's tells are marked pending XQ-65 (ED-337).

Nothing waiting on Rachel, the story thread or the map thread is presented as decided.

### C0 (i)
Met: no
> E: 01_roadmap.md L48: "Every passed gate it touches still stands"
> E: gates/gate-10_item_database.md L517: "a dearer row of the same slot and grade differs only in durability, provenance, looks or a trick"
> E: gates/gate-13_melee.md L344: "each wins one and gives up one; D2"
> E: 04_decisions_log.md L372: "Where families share the safari rifle slot, E1"

Gate 10 E2 (passed) says a dearer row of the same slot and grade differs only in durability, provenance, looks or a trick. ED-336 (settled) applies ED-316's reading: the rule runs inside one family, provided no family's fixed facts dominate another's, each winning one and giving up one.

That proviso fails for BL against DM (see (3)), so Gate 10 E2 applies unmodified at G3 to G5. It is broken by:
- 0083 ($370k) over 0038 ($330k) at G3;
- 0084 ($1.35M) over 0039 ($1.25M) at G4;
- 0085 ($4.6M) over 0041 ($3.9M) and 0042 ($4.25M) at G5;
- the dearer 0040 ($1.42M) against the cheaper 0084 ($1.35M), which is worse on three fixed facts.

These pairs differ in action, follow-up, magazine and range, not just durability or looks. For these pairs Gate 10 E2 does not stand (R-1).

The other decisions are applied as logged:
- ED-329 to ED-335, ED-337 and ED-338 hold.
- ED-334 and ED-327 set Gate 10 E1 aside for 0010. 0009's filing is M-2.
- The citation of Gate 7 D2 is wrong (M-10), but it changes no Gate 7 rule.

Sources are at their current versions, and DOC-04 is marked pending (R-9).

### C0 (j)
Met: n/a
> E: 01_roadmap.md L45: "Every activity that has a reference Rachel named (program R-5) states how it delivers that feel."
> E: 01_roadmap.md L50: "The competitions of this roadmap are those of Gates 9 (hosted competitions), 51, 52, 55 to 62, 66 to 73 and 75."
> E: gates/gate-16_smgs_carbines_rifles.md L345: "No competition added. The safari"

This gate is a catalogue. It specifies no activity with a reference Rachel named, and it adds no competition. Its SF rows fill the safari slot, but the safari's broadcast moments belong to Gate 47 and Citizen Strike's to Gate 71. So (j) does not apply.

### C0 (k)
Met: yes
> E: 01_roadmap.md L47: "Every game or system in which Troop 66 appears follows XQ-11"
> E: 04_decisions_log.md L23: "a scout may be knocked down or run over in play, and always gets back up unhurt"
> E: gates/gate-16_smgs_carbines_rifles.md L248: "No row is a Troop 66 weapon"

Troop 66 appears only in F's note on Citizen Strike, where the troop's clan scores points only (ED-011). No row is the troop's weapon, and the cookie-table gun stays with Gate 17 and is never offered. XQ-11's working assumption holds.

### C0 (l)
Met: yes
> E: 01_roadmap.md L46: "Nothing is domestic busywork"
> E: gates/gate-16_smgs_carbines_rifles.md L347: "No chore: no cleaning or upkeep loop."

There is no domestic busywork:
- `upkeep` is NONE in every class (L97);
- reloads are timed inputs inside a fight;
- repair is a store or bay visit (Gate 6 E);
- a dropped magazine is a stake of the fight.

### Required corrections

**R-1 (K3; C0 i). The cross-family table for the safari slot (E1, ED-336) is false for the bolt rifles (BL) against the hunting marksman rifles (DM).** The two families share G3, G4 and G5.

On ED-336's own fixed facts, DM wins three, ties two, and BL wins none:
- follow-up: DM 0.5 s against BL 1.2 s;
- magazine: DM 10 against BL 5;
- range: DM 600 to 700 m against BL 400 to 500 m;
- noise (Loud) and carry (Medium): equal.

E1's claims also fail in three places:
- BL's "win" (five grades, the most rows) is not a fixed fact.
- BR's "through light cover" is shared by every AMO.RFL (full-power) gun (L38, L110, L114).
- DM's "top price of each band" is false at G4.

With ED-336's condition unmet, Gate 10 E2's dearer-row rule breaks for:
- 0083 over 0038;
- 0084 over 0039;
- 0085 over 0041 and 0042;
- the dearer 0040 ($1.42M) against the cheaper 0084 ($1.35M). 0040 is worse on range (480 against 650 m), magazine (5 against 10), reload (3.5 against 2.4 s) and follow-up, and level on hit class and max loss per repair.

**Why this is Required.** Later gates build on this table and its "no family dominates" claim:
- Gate 27 reads the fixed facts.
- Gate 28 balances against "No dominant item at any band" (roadmap L212).
- Gate 47 sends hunts to these rows.

If it stays, they build on a slot where one family is the strict pick from G3 up.

**A fix must show:**
1. For BL against DM, one fixed fact on ED-336's list that BL wins at every grade the two share, with its number. Or a logged change that makes the choice real, for example:
   - adding BL's held breath (L37) or a harder hit as a family fact with numbers for both families;
   - taking one family out of the grades they share.
2. E1's table made true for every family pair that shares a grade, with BR's cover claim and DM's price claim corrected.
3. 0040 rechecked against 0084, so that no dearer row in the slot is beaten on the fixed facts by a cheaper one.

### Minor findings

**M-1. E1 merges Gate 14's safari rows but leaves out Gate 15's graded rows,** which Gate 15 prices on the same ladder (Gate 15 L167, L169, L171).
- Four graded prices are shared:
  - $20k: 0023 and HGN.0021;
  - $22.5k: 0025 and HGN.0040;
  - $92k: 0037 and HGN.0041;
  - $3.9M: 0041 and HGN.0043.
- At G3 there is a durability inversion: 0083 at $370k loses 2 per repair, but the dearer HGN.0042 at $372k loses 3.
- Thirteen street prices are also shared.

Gate 15 is in parallel review, so this is noted as a clash, not judged. Fix: extend E1's merged checks to Gate 15, or name which gate moves, for Gate 28.

**M-2. 0009 "Micro SMG" is a machine pistol by its form:** pistol-sized, a stub stock, holster carry as one sidearm.
- ED-338 gives machine pistols to Gate 15, and Gate 10 E1 files them under HGN.
- 0009 duplicates HGN.0091 (Gate 15 L157).
- At the same $3.1k and in the same holster place, 0009 is equal or better than HGN.0093 on every working key.
- 0010's stated plain pattern is HGN.0094 (closed bolt, selector, today, 30 rounds, Medium, Very loud; Gate 15 L160). But 0010's own facts (open bolt, 1980s, Light, Loud) are 0009's.
- ED-334's reason reads backwards. ED-327 (decisions log L363) states the exception plainly.

Fix: refile 0009 or show why it is not a machine pistol, and point 0010 at the pattern whose facts it shares.

**M-3. B and F give seven Codex bonuses** ("Gate 16's seven pages each give +5% reload", L229). SB-001 sorts weapons into fourteen families, with SMGs as family 7 and rifles as family 8, each with one +5% bonus (Appendix D L124, L139). F still marks SB-001 "Carried", and no decision is logged. Gate 15's ED-319 keeps SB-001's numbering. Fix: keep two pages, or log the change.

**M-4. F's SB-063 row ("durability bought only by price", L234) and SB-064 row ("No cheap row sells durability cheap", L235) are false for the street rows:**
- 0062 ($2.5k, max loss 2) is more durable than the dearer 0061 ($5.8k, 3), 0063 ($4.8k, 4) and 0064 ($7.5k, 3).
- 0009 ($3.1k, 4) is less durable than the cheaper 0003 ($2.6k, 3).
- 0062's "most durable rifle on the street" ties 0065 and 0082 at 2.

This is legal at G0 (Gate 14 a1 O-3) but clashes with Gate 15's ED-323. Fix: make the rows match the claims, or narrow the claims to graded rows.

**M-5. Nine `combat_stats` cells write two modes as "mode=Auto; Semi" or "mode=Auto; Burst".** The rows are 0005, 0007, 0061 to 0065, 0073 and 0074 (for example L128). Split on ";", the second mode becomes an entry with no key, which breaks ED-303 and ED-332's key=value list. Gate 15 uses `modes` with "Semi/Auto" (ED-322). Fix: one key and one separator, agreed with Gate 15 for Gate 27.

**M-6. Field slips:**
- The XD class line says "bought from a fence" (L64), but `source` is Drop; Steal and `sold_where` is None (L82, L84).
- 0011 is Found through contracts, but its `source` has no Contract (Gate 10 L263).
- 0011's `certification` is NONE, but Gate 21 owns that key (Gate 10 L305).
- `cash` is "Any cash" on XD rows that are never sold (L87).
- 0033 is "the ungraded store version of the sporting line" but keeps its own `line`.
- L73 says ED-042 was "adopted in DOC-04", but ED-042 is in the decisions log.

**M-7. 0011 does not name SB-067 (faction quartermasters, adopted for Gates 21 and 23).** SB-067 covers issue on contract, a Buyout at 125%, and stolen arms going Unkeyed into SB-066 (ideas_session2 L51). Meanwhile 0011 fixes its source, an $18k fence base and Chrononaut-only cells, which Gate 21 can only link to. Fix: name SB-067 in 0011's notes, and leave the values that SB-067 sets to Gate 21.

**M-8. Some types are missing and some are thin.** No gate has rows for single-shot cartridge rifles, small-bore rimfire rifles or pump-action rifles. Several types have one pattern only (PDW, straight-pull, bullpup, pistol-calibre carbine, integrally suppressed SMG), against ED-006's "several original patterns". Fix: add rows, or name the types for Gate 28's gap check.

**M-9. The GDD sweep (L243) misses two mentions:** the White Hoods' "antique rifles" (GDD p8, DOC-04 row 83) and Section 9's "old ranch rifle". It also leaves the M4 carbines' XO-06 line to the logging step, with no decision or question. Fix: add both mentions with their 19.4 rows, or say why they are not touched, and log the XO request.

**M-10. B's carbine rule (fire from a car seat or a doorway, L40) cites "Gate 7 D2's seats".** Gate 7 D2 holds only a seat count ("roster v3 has no seat column", Gate 7 L344), so the rule is new and belongs to the combat model. B's Links line (L53) is bare gate numbers. Fix: mark the rule as working design for Gate 27, and say what each link carries.

### Optional

- **O-1. Record two naming near-hits.**
  - "Micro SMG" (0009) is also a weapon name in Grand Theft Auto V.
  - "micro machine pistols" (0010) sits close to the Micro Machines toy mark. Writing "micro machine-pistols" avoids that reading.
- **O-2. The Known and Regular doors (ED-333) need a stated route to the rank.** Buying alone never raises rep (Gate 5 L88), and the arms counters' owner jobs are Gate 23's.
- **O-3. Some leans repeat across gates within one grade.** 0025 matches Gate 14's 0085, and 0034 matches Gate 14's 0053 and 0054. Note them for Gate 28.
- **O-4. Cheap street rows here beat many Gate 14 and Gate 15 rows on the shared keys.** For example, 0031 at $850 beats the $4.5k flintlock musket, and 0072 at $1.1k beats HGN.0091. Add a line for Gate 28's balance sheet.

### Earlier passed gates still stand

**Standing:**
- Gates 1, 2, 9, 11 and 32 are touched only by citation or not at all.
- Gate 3: XO-06 and the shop names are used as written. Adding the carbines to XO-06 is left open (M-9).
- Gate 4: every price is inside its range.
- Gate 5: T5's doors are used (O-2).
- Gate 8: the era line holds.
- Gate 12: section C is the register.
- Gate 14: its ladders and rows are unchanged.

**Standing with qualifications:**
- Gate 6 stands except for the dearer-row order between BL and DM in the safari slot (R-1). G's bands, shares, half-share spreads, points and durability-by-price hold everywhere, and so do D.7's slot and wear.
- Gate 7 stands: the one-sidearm and one-long-gun limits hold. The D2 citation is wrong (M-10) but changes no rule.
- Gate 10 stands except for E2 on the BL and DM pairs (R-1). E1 is set aside for 0010 by logged decisions (ED-327, ED-334). 0009's filing is M-2.

**Not passed:**
- Gate 13 is parked. Its ED-316 is applied through ED-336.
- Gate 15 is in parallel review. The clashes noted are M-1 to M-5.

### What I read

All files were read at the reviewed commit, using git show or the matching working tree.
- **Brief, paths, program:** the brief; P/PATHS_IN_THIS_REPO.md; 00_program.md sections 2, 3 and 7.
- **Roadmap:** 01_roadmap.md: C0, K1 to K4, the Phase 2 preamble, and entries 16, 17 and 28.
- **The deliverable:** Gate 16 in full (A to H, all 47 rows). My own scripts checked the fields, prices, bands, shares, spreads, durability order, street pairs and cross-family facts.
- **Passed gates:**
  - Gate 1 E and the Gate 2 addendum;
  - Gate 3: A2, the banned list, XO-06 and the shop names;
  - Gate 4: ranges and resale;
  - Gate 5: T5;
  - Gate 6: D.7, E and G;
  - Gate 7: D1 and D2;
  - Gate 8: B3, the XG-037 row and D1;
  - Gate 10: A to E;
  - Gate 12: section C;
  - Gate 14, with reviews/gate-14/findings_a1.md;
  - cross_system_table.md.
- **Gates not passed:**
  - Gate 13: ED-316 and D2, with reviews/gate-13/findings_a1.md and findings_a2.md;
  - Gate 15: the graded rows, HGN.0091 to 0094, and ED-319 to ED-327.
- **Decisions and questions:** 04_decisions_log.md (ED-006, ED-011, ED-042, ED-302 to ED-338); CROSS_THREAD_QUESTIONS.md (XQ-65, XQ-76 to XQ-78).
- **Working files:** sandbox_idea_ledger.md (SB-001; the Session 2 retry votes and Fix lines); ideas_session2.md; session2_context.md.
- **Sources:**
  - Appendix D (SB-001);
  - Appendix C (weapon mentions);
  - the GDD PDF through pdftotext to stdout (weapon mentions on p8 to p9 and in Sections 7 to 9);
  - DOC-04 19.4, rows 77 to 87;
  - the map idea ledger.
- **Checker:** tools/check_gates.py, for its format rules only.

Verdict: REVISE
R-1: The safari-slot table (E1, ED-336) is false for BL against DM at G3 to G5. DM wins follow-up, magazine and range, and BL wins no fixed fact, so Gate 10 E2 breaks for 0083 over 0038, 0084 over 0039, 0085 over 0041 and 0042, and 0040 against 0084. A fix must show a fixed fact BL wins at every shared grade (or a logged change), a true E1 table for every pair, and 0040 rechecked against 0084.
M-1: E1's merged checks leave out Gate 15's graded rows in the same slot: four shared graded prices, a G3 durability inversion (HGN.0042 against 0083), and thirteen shared street prices.
M-2: 0009 is a machine pistol by form (ED-338, Gate 10 E1) and duplicates HGN.0091. 0010's plain pattern HGN.0094 does not match 0010's facts, and ED-334's reason reads backwards.
M-3: Seven Codex +5% pages where SB-001 has two families (7 and 8), with no logged decision. Gate 15's ED-319 keeps SB-001's numbering.
M-4: F's SB-063 and SB-064 durability claims are false for street rows (0062 against 0061, 0063 and 0064; 0009 against 0003), which clashes with Gate 15's ED-323.
M-5: Nine two-mode cells (mode=Auto; Semi or Burst) break the key=value list. Gate 15 uses modes with Semi/Auto (ED-322).
M-6: Field slips: the XD fence wording, 0011's source without Contract, 0011's certification NONE, XD cash Any cash, 0033's own line, and ED-042 called a DOC-04 adoption.
M-7: 0011 does not name adopted SB-067 (issue on contract, 125% Buyout, stolen arms Unkeyed) yet fixes values Gate 21 can only link.
M-8: No gate has single-shot cartridge, rimfire or pump-action rifles, and several types have one pattern only (ED-006).
M-9: The GDD sweep misses the White Hoods' antique rifles (row 83) and Section 9's old ranch rifle, and leaves the carbines' XO-06 line to the logging step.
M-10: The car-seat fire rule cites Gate 7 D2, which holds no such rule (it is Gate 27's to own), and the depth Links line is bare gate numbers.
