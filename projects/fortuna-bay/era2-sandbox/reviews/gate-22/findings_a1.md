Reviewed commit: cda8babdd1908255e92b14ca26bc6244ceb2c8ab
Deliverable: gates/gate-22_legendary.md
Critic: Claude Code subagent (general-purpose), Opus 5.5, max effort, launched 2026-12-10T10:18Z
Started: 2026-12-10T10:18Z
Finished: 2026-12-10T11:00Z
Tool calls: 153 (before the hand-back call)
Verdict: REVISE

### Criterion (1)
Met: no
> E: gates/gate-22_legendary.md L173: "Common rule (ED-420): one of the other 4 sarcophagi. Cracking one brings MI-048"
> E: gates/gate-22_legendary.md L173: "fog is PENDING:G94 (Fix; XQ-96)"
> E: gates/gate-10_item_database.md L305: "relocation (Gate 22)"
> E: gates/gate-10_item_database.md L238: "A catalogue gate passes only when no row it owns has a PENDING token in a field it owns."
> E: gates/gate-22_legendary.md L397: "PENDING appears only in fields other gates own"

I expanded C's field map (L122 to L157) and D (17 columns) over all 14 rows. All 28 B2 fields, 17 B3 fields and 11 WPN ext keys resolve, and no cell is empty. The NONE values follow precedent: `maker` NONE for found items, wear NONE as for chrome, cash NONE as in Gate 16, and `price` "Not cash" as Gate 13's "Not sold". `combat_stats` keeps `more=PENDING:G27` on a key of its own, as B1 allows.

One cell fails. 0005's `relocation` holds a value, a comment and a `PENDING:G94` token together. Gate 10 B4 gives `relocation` to Gate 22, so this is a PENDING token in a field Gate 22 owns, which Gate 10's K1 pass condition forbids. It also breaks B1 ("A token stands alone"). The gate's claims at L118, L201 and L397 are therefore wrong: L397 says the token sits in a field another gate owns, and it does not. This is **R-3**. Smaller schema points: M-1 (D's `kind` column), M-2 (`name_check` and `upkeep`), M-3 (ext and key vocabulary).

### Criterion (2)
Met: yes
> E: gates/gate-22_legendary.md L8: "There are 14 rows, one per legend, in four sub-families with serials grouped by tens"
> E: 01_roadmap.md L181: "The once-per-world legends (declined SB-005 reconsidered with its fix), mythic and cursed weapons, their rumour chains, curses and relocation."

Section A's table (L48 to L67) gives a row to:
- each SB-005 legend (renamed or re-patterned where its Fix asks);
- the items Gates 13 to 16 forwarded here;
- XG-093's urban-legend items shared with Gate 20;
- the cursed and mythic weapons.

Chains, curses and relocation are columns of D on all 14 rows. Two types have no row, and each is named with its owner: MI-154 and MI-132's bomb-lance gun goes to Gate 28 under ED-398, and the Golden Flintlock stays Gate 14's. I found nothing that the roadmap, SB-005, SB-065 or the forwarding gates send here without a row. O-1 notes families with no legend at all.

### Criterion (3)
Met: yes
> E: gates/gate-22_legendary.md L207: "every pair inside each damage class was taken: 37 pairs (36 Pierce, 1 Fire)"
> E: gates/gate-22_legendary.md L252: "reloads in 6 s, slower than 12 of Gate 15"
> E: gates/gate-15_handguns.md L17: "graded: 0021 to 0024 hunting revolver G1 to G4"

Every row sits at one notional value (F005), so the same-price rule is read across all 14 at once. I recounted the pairs: C(9,2) = 36 Pierce pairs plus 1 Fire pair. I recomputed the 17 pairs compared on numbers inside one handling model, and none is dominated. The 20 blade-against-gun pairs differ by handling.

E3's extremes are all true:
- 0.4 s ready (0012);
- 2 s reload (0021);
- 800 m range (0013);
- the only pocket carry;
- the only Silent ranged row;
- the only Massive melee row;
- the only Whip reach;
- the only Penetrator, Line and Blast rows.

Values sit under the best store rows of their kind: 800 m against Gate 17's 1,000 to 1,500 m, and the Death Ray's 120 m against Gate 20's 200 to 220 m. Two numbers are wrong but change no choice:
- E5's revolver count. Gate 15 has 16 revolver rows, and 13 of them reload faster than 6 s (M-4).
- 0021's cord is 15 m in ext but 20 m in `range_m` and in E4 (M-5).

### Criterion (4)
Met: yes
> E: gates/gate-22_legendary.md L400: "Every weapon is named by kind and pattern, never a maker or model."
> E: gates/gate-22_legendary.md L182: "Built in lore by Ambrose Vell, a fictional 1930s inventor."
> E: sources/story/story_plan_doc/canon_baseline.md L182: "a logistics prodigy who took the empire like a corporate acquisition"
> E: gates/gate-03_originality_bible.md L129: "It fails if it repeats the name, surname or nickname of a named character"

The 14 names are kinds, myths and invented phrases. SB-005's real-maker pattern is replaced by XO-12's Black Bell, and the real saint's name by the Vespers Mortar (ED-416). `name_check` is "Working: to Gate 3's screen", which is how Gates 20 and 21 passed. I found no real maker or model name.

Two names should be noted at Gate 3's screen (M-8):
- **Ambrose Vell.** This lore inventor repeats canon C-06's name, Ambrose (Rachel's name for him, D-88). As written, that fails Gate 3 C1.6's clash check, because the repeat is not deliberate and not recorded.
- **The Thirsting Blade.** This name is carried from SB-005. I believe it is also the name of a warlock invocation in the fifth edition of Dungeons & Dragons. It is a rules term made of common words, not a trademark, model name, catchphrase or look, so I sort it Minor for the screen to note under C1.1.

Renaming either changes no gate's design.

### Criterion (5)
Met: no
> E: gates/gate-22_legendary.md L169: "End: one of at least 5 sea-sprayed shrines of Little Okinawa (MA-07; FG-89)"
> E: gates/gate-22_legendary.md L312: "Every end has at least 5 sites, so at least 4 remain when the last site is excluded on relocation."
> E: gates/gate-22_legendary.md L312: "Guide test: knowing D, a player still visits on average 2.5 and at worst 4 sites per seeded link"
> E: gates/gate-11_information_rule.md L143: "A three-link chain costs up to 12 visits (7.5 on average), each link found before the next is known."
> E: gates/gate-11_information_rule.md L157: "when the player writes the first lead on a contested subject, the rival starts"
> E: gates/gate-11_information_rule.md L399: "and at least 3 places with none over half the weight at every rung a source is to speak"
> E: gates/gate-11_information_rule.md L192: "Where nothing is left open, the subject is **guide-able by design**, and this list says why."

**The no-farming half is met.** ED-420 closes every cash route. Release pays nothing and bars the chain for good. Relocation waits for the season's turn, with links reseeded and never at the last site. There is one copy per world.

**The chain half is not in Gate 11's engine.** ED-419 spreads every link before the end over at least 3 areas, so each clue's P2 narrows the search. But every end except 0033's sits in one fixed area, or one fixed set, that D publishes. Gate 11's guide test assumes a guide that lists every candidate. With one, a player goes straight to the end:
- **The whole chain skipped:** 0001 (MA-07), 0002 (MA-05), 0003 (MA-17), 0011 (MA-01), 0013 (MA-20), 0014 (MA-25), 0021 (MI-026's Sawmill Bayou), 0031 (MA-24), 0032 (MA-08), and 0005 (MI-048's five sarcophagi, a public set).
- **L1 skipped:** 0022, whose Kraken and Broken Lane are public.

At a 5-site end, going straight there costs at worst 5 visits, 3 on average. That is the same end search a chain-follower pays after all the links, because the last clue names an area the guide already gives. Only three rows need their chains: 0004 (the three tallies), 0012 (the pawn ticket) and 0033 (ends spread over 3 areas).

What follows:
1. Gate 11's guide test fails for 11 of 14 chains: links are not "found before the next is known", and a guide saves visits.
2. A player who skips writes no lead, so the rival never starts (Gate 11 L157) and the contest is void. 0022 is the exception, because its clock starts at the kill.
3. Field 19 asks for at least 3 places, none over half the weight, at every rung a source speaks. An end's area rung holds one place, so any false lead about an end's area is known to be false.
4. ED-419 names only 0004, 0005 and 0022 as A10 fixes, and gives no guide-able-by-design reason for the others.
5. ED-419's "at worst 4" is wrong for a first find at a 5-site end, which costs up to 5 visits.

This is **R-1**. Smaller engine points are in M-11 (link tells) and M-14 (rivals of the area).

### C0 (a)
Met: yes
> E: gates/gate-22_legendary.md L89: "A first legend in hand, chased through 3 to 5 links at seeded sites."
> E: gates/gate-22_legendary.md L90: "Several legends held, each with $50,000 a week owed, so the player chooses which to keep."

All eight layers are present at L87 to L95, each with rules, numbers or named items. Two weak spots:
- The hour-fifty choice rests on a $50,000 weekly Due that is under 1% of gross per hour from S2 on (M-7).
- Three effects have no stated bounds: 0004 fells "a door", 0033 blacks out a district, and some curses apply while "held", which includes on display (M-15).

### C0 (b)
Met: no
> E: gates/gate-22_legendary.md L264: "| Main mass | 200 to 400 kg | A vehicle haul, never on foot | Once per save |"
> E: sources/map/map_idea_ledger.md L71: "Every once-per-save event in this session recurs on the world clock instead"
> E: sources/map/map_idea_ledger.md L242: "| MI-162 | Starfall | Yes, Yes, Yes | Adopted | Recurs (Rachel 07:32Z) |"
> E: gates/gate-11_information_rule.md L50: "Recurs on the world clock (Rachel, 7 December:"
> E: gates/gate-22_legendary.md L404: "No contradiction found with Gates 1 to 21"

E6 makes MI-162's main mass once per save. Every source on this point says it recurs:
- Rachel's 07:32Z ruling names "MI-162's big mass" as an event that recurs.
- The map ledger adopts MI-162 as "Recurs" (L242, and again at L3133).
- Gate 2 lands it as "90 (recurs)" (L400).
- Gate 11's event row (L50) puts MI-162's falls on the world clock.

There is no conflict-register entry, so the record at L404 is wrong. This is **R-2**. 0005's PENDING token also breaks passed Gate 10's pass condition (**R-3**, under Criterion (1)). Smaller: ED-421's death rule narrows Gate 7 B4 without saying so (M-12).

Everything else I checked against canon, DOC-04, the map and passed gates holds:
- The cursed woods shrine stays rumour in Era 1 (row 41, XG-014).
- No ritual has an effect (row 21).
- Chain ends keep clear of FG-48, FG-61, FG-68, ES-029, MI-025, MI-042, MI-101, pylon 31 and MI-019's castle.

### C0 (c)
Met: yes
> E: gates/gate-22_legendary.md L95: "No legend, rumour, Keeper or rival exists before Day 1"
> E: gates/gate-08_era_line.md L377: "| XG-093 | Urban-legend and experimental weapons | Nothing (above the line) | Found | 20; 22 |"
> E: gates/gate-08_era_line.md L116: "meteorites and capsule; MI-172"

- `era_1` is Nothing (XG-093) and `era_2` is Found from Day 1.
- No legend, rumour, rival or Keeper exists in Era 1.
- 0004 carries DOC-04 row 41, rumour in Era 1 (XG-014).
- `doc04_row` is NONE because no row is itself a GDD item.

One small gap: E6's meteorite iron has no Era line, though Gate 8 opens MI-162's meteorites in Era 1 (M-6).

### C0 (d)
Met: yes
> E: gates/gate-22_legendary.md L193: "It is used for two things only: the tier (5, the C.6 band of F005; Gate 10 B3) and the Due (1%, $50,000 a week; SB-065)."
> E: gates/gate-04_economy_model.md L268: "| F005 | C.6 | Gear and stats, tier 5 | $5M | per slot | Any cash | Adopted |"
> E: working/ideas_session2.md L29: "Holding it costs a weekly Due paid to the Keeper: 1% of its notional G5 price ($50k, placeholder)."
> E: gates/gate-04_economy_model.md L159: "| S3 | A13 30%, A12 10%, A14 20%, A03 30%, A15 10% | $4.05M | $3.25M (80%) |"
> E: gates/gate-22_legendary.md L263: "| Specimen | 1 to 20 kg | Backpack up to 5 kg: no cost; over 5 kg one duffel"
> E: gates/gate-07_player_in_era2.md L336: "| A duffel, one hand | $1M (10 kg) (Gate 4) |"

These numbers check out:
- The Due is 1% of F005's $5M, the figure SB-065 itself sets.
- Tier 5 is F005's C.6 band.
- Gate 7 D1's carry places are used as written, and the heavy-sling sprint cost of 10% follows Gates 18 and 20.
- Gate 7 C6 and Gate 4 F057 are read as written.

Errors that change no design:
- E5's revolver count (M-4).
- 0021's cord (M-5).
- E6's specimen of 10 to 20 kg carried in "one duffel", which holds 10 kg (M-6).
- The flat Due against Gate 4's income ladder (M-7). A Due of $50,000 a week is about $7,100 per hour of play. That is under 1% of gross from S2 and under 0.2% at S3 and S4, while SB-065 asks for "a permanent sink scaled to late-game income". The figure is Gate 92's to set.

### C0 (e)
Met: yes
> E: gates/gate-22_legendary.md L59: "The Vespers Mortar (renamed from"
> E: gates/gate-22_legendary.md L54: "The Black Bell bolt rifle (critic A"
> E: gates/gate-03_originality_bible.md L176: "if either is reconsidered (Gates 22, 23)"

- XO-12's change for SB-005's real-maker rifle pattern is applied (the Black Bell).
- The real saint's name is gone (ED-416).
- Four art briefs are varied away from a real product's look.
- Lore makers are invented.

I believe no name is a real trademark, model name, catchphrase or franchise look, so nothing is Required under (e). Two names should be noted at Gate 3's screen (M-8): "Ambrose Vell" clashes with canon C-06 under C1.6, and "The Thirsting Blade" is, I believe, a D&D fifth-edition invocation name.

### C0 (f)
Met: yes
> E: gates/gate-22_legendary.md L386: "No row describes harm to a minor."
> E: gates/gate-22_legendary.md L316: "tricks and curses act on adults, robots, vehicles, monsters and the holder"
> E: gates/gate-22_legendary.md L182: "A vehicle held in the beam for slag_s 3 s is slag"

ED-423 bars every Trick and Curse from harming a minor or a scout, and its named mechanisms hold: the blade stops dead, the fire parts, and the targeting is adults only. Two things are not stated:
- What a trick that acts on a vehicle does when a minor is aboard: 0033's slag, 0022's reel, 0013's rewind and 0031's fire on boats.
- The minors read leaves out the Chrononauts that 0013's curse brings and the week-2 hunters.

ED-423's blanket rule covers both in principle (M-16). No Stein Island content, and no Troop 66 involvement.

### C0 (g)
Met: no
> E: gates/gate-22_legendary.md L288: "Meteorite iron as a forging material"
> E: sources/map/map_idea_ledger.md L905: "Cracking the shrine fills the ravine with a second, darker fog on top of the Reserve"
> E: gates/gate-22_legendary.md L285: "cracking it brings a darker fog | Carried with the Fix"
> E: working/sandbox_idea_ledger.md L433: "Fix: Trick off in unpaid weeks, so no free power (C.6)."

These are carried or routed correctly:
- SB-005, with its Fix and XO-12.
- SB-065, with Fix A (the Trick is off in unpaid weeks) and Fixes B and C (the Due is a standing debit).
- SB-001's Codex half, SB-004 and SB-008.
- MI-048 and MI-049, each with its Fix.
- MI-154, through ED-398, to Gate 28.
- MI-158, which Gate 2 moved away.

MI-162 is carried with its Fix (sporadic fireballs) but against its adopted status, "Recurs" (**R-2**). Smaller carry gaps:
- F says MI-049's fog on cracking the shrine is carried, but D never states it for 0004; the fog sits on the Curse instead (M-10).
- SB-065's per-legend week-1 visible tell is not written (M-11).
- 0003's note narrows SB-008 and GDD p11's Knight Plate pistol deflection (M-9).

### C0 (h)
Met: yes
> E: gates/gate-22_legendary.md L410: "XQ-94 to XQ-96 are working assumptions, not decided."

XQ-94 (sale), XQ-95 (Guest and visits) and XQ-96 (siting and the Cliffs' fog) are logged as open, each with a working answer and an owner. ED-415 to ED-424 are logged (decisions log L451 to L460). Nothing waiting on Rachel or the other threads is presented as decided. XQ-96's text overstates what D supplies (M-13).

### C0 (i)
Met: yes
> E: gates/gate-22_legendary.md L411: "Gate 18 at version 3 (parked); Gate 21 at version 1 (in review)."
> E: 04_decisions_log.md L461: "at attempt 1 (0 required, 14 minor, XF-668)"
> E: 04_decisions_log.md L354: "**Gate 13 parked** after two counted critic passes"
> E: gates/gate-07_player_in_era2.md L145: "It stays for **ten real minutes** for anyone to take (gangs, invaders, passers-by)"
> E: gates/gate-22_legendary.md L314: "Death drops it where the holder fell; only the holder or an NPC can take it up"

Every passed gate it touches still stands (details in the section below). Sources are at their current versions, but the status record is stale (M-13):
- Gate 21 passed at attempt 1 (ED-425), yet L34 and L411 call it "in review".
- L411 counts Gate 13 among "passed versions", though ED-318 parked it.

ED-421's rule (1 in-game day, holder or NPC only) narrows Gate 7 B4's ten real minutes for anyone, without naming B4 (M-12).

### C0 (j)
Met: n/a
> E: gates/gate-22_legendary.md L412: "No competition: no legend fills a slot, and its Trick is off in sanctioned brackets (ED-418)."

This criterion does not apply. Gate 22 has no competition (no legend fills a slot, and every Trick is off in sanctioned brackets), and no activity here has a reference Rachel named. The GDD's own feel, per-save seeds "so online guides never work" (p13), is what R-1 restores.

### C0 (k)
Met: yes
> E: gates/gate-22_legendary.md L388: "No row is a Troop 66 weapon or pattern."
> E: gates/gate-22_legendary.md L316: "No rival, Keeper or chain link is the troop or passes through a scout."

The gate follows XQ-11's working assumption: Troop 66's arms are never offered, no rival is the troop (Gate 11 A6), and no Trick or Curse touches a scout.

### C0 (l)
Met: yes
> E: gates/gate-22_legendary.md L414: "No chore. The Due is a standing debit, not an errand (SB-065 Fixes B and C)."

There is no chore loop:
- The Due is taken automatically from safes, then from cash carried.
- No legend wears, so there is no repair loop.
- Display is optional and owes no visit.
- Each chain link is a new place with a clue.

### Required corrections
**R-1. The chain ends let a player skip the chains (acceptance (5); Gate 11 A6, A10 and field 19; ED-419).** In 11 of 14 rows the end sits in one fixed area or set that D publishes:
- 0001, 0002, 0003, 0011, 0013, 0014, 0021, 0031 and 0032 each have one area.
- 0005 has MI-048's five sarcophagi.
- 0022 has the Broken Lane, after the public Kraken.

A guide-holder therefore goes straight to the end, at worst 5 visits and 3 on average, and skips every earlier link (only L1 for 0022). Such a player writes no lead, so the rival never starts (except 0022's, which starts at the kill). The last clue's P2 adds nothing, and an end's area rung holds one place against field 19's rule of at least 3. ED-419's "at worst 4" is wrong for first finds. 0004 (the tallies), 0012 (the ticket) and 0033 (ends over 3 areas) are sound.

A fix must show, for each of the 11 rows, one of these:
- (a) end candidates in at least 3 areas with at least 4 sites each, so the last clue narrows them, as 0033 does;
- (b) a find that needs something only the chain gives, as 0004's tallies and 0012's ticket do;
- (c) an A10 entry, with its reason, that the chain is guide-able by design.

It must also show:
- the guide test recomputed in visits, both for a chain-follower and for a guide-holder who goes straight to the end;
- ED-419 corrected;
- what starts the rival when a find comes with no lead.

The map thread's siting under XQ-96 builds on this.

**R-2. MI-162's main mass is "Once per save" (E6, L264).** This goes against Rachel's 07:32Z ruling ("no one time events"; map ledger L71, L242, L3133), Gate 2 L400 ("90 (recurs)") and Gate 11 L50. A fix must show:
- the main mass recurs on the world clock, at an interval Gate 90 sets;
- E6's "How many" column says so;
- F's MI-162 row and ED-424 cite the ruling.

Gates 83 (sale), 89 (the Codex wall) and 90 build on how many main masses exist.

**R-3. A PENDING token sits in a field Gate 22 owns.** 0005's `relocation` reads "...Cracking one brings MI-048's fog; the Cliffs' fog is PENDING:G94 (Fix; XQ-96)". Gate 10 B4 gives `relocation` to Gate 22, and Gate 10 L238 says a catalogue gate passes only when no owned field holds a PENDING token. B1 also requires a token to stand alone. A fix must show:
- 0005's `relocation` holds only its value (ED-420's common rule: one of the other 4 sarcophagi);
- no cell Gate 22 owns holds a token beside a value or a comment;
- the Cliffs' fog is stated in words as XQ-96's working answer (the Cliffs' sarcophagi crack with no fog until Gate 94 rules) in F, G or `notes`;
- the claims at L118, L201 and L397 are corrected.

### Minor findings
- **M-1.** D's last column is headed `kind` and holds Cursed, Mythic or Urban legend. L163 says D's columns are fields, but Gate 10's `kind` is Item (C, L123). Rename the column, for example to `legend_kind`, or say it is display only.
- **M-2.** `name_check` is one shared sentence. Under Gate 10 L254, 0013 should read its XO row (XO-12) and the others "working". `upkeep` gives no price ref (Gate 10 L297): cite SB-065 and F005 at 1%, and log the Due for Gate 92 as a new sink. Gate 4 F070's 1% a week is the nearest precedent.
- **M-3.** Ext and key vocabulary differs from the families' own values, and ED-415 has Gate 28 compare legends by `family_class`:
  - 0002 is "flexible", where Gate 13 has "chain and flexible".
  - Actions "slash" (0002) and "hook" (0005) are not in Gate 13's list (cut, thrust, hack, crush, wrap or guard).
  - 0004's reach is "long", where Gate 13 A3 fixes axes at Medium.
  - 0013 is "bolt-action rifles", where Gate 16 has BL, "Bolt rifles".
  - Melee rows carry ranged keys (`damage_class=Pierce`, `noise`, `ready_s`) that Gate 13's rows do not; Gate 27 should rule.
- **M-4.** E5 says "slower than 12 of Gate 15's 14 revolvers". Gate 15 has 16 revolver rows (12 street, 4 graded). 13 of them reload in 2.5 s to 5 s, and 3 (0002, 0004, 0012) are slower than 6 s.
- **M-5.** 0021's ext says "thrown on a 15 m cord", but `range_m` is 20 and E4 says "a 20 m cord". Make them one figure.
- **M-6.** E6's Specimen runs from 1 to 20 kg in "one duffel", but Gate 7 D1's duffel holds 10 kg, and two duffels mean no weapon and a 25% sprint cost. Say how a piece over 10 kg is carried. E6 also needs an Era line, since Gate 8 L116 opens MI-162's meteorites in Era 1.
- **M-7.** The Due is flat at $50,000 a week, about $7,100 an hour of play. Against Gate 4's gross per hour:
  - one legend costs 3.7% to 6.6% at S1, under 1% at S2 and under 0.2% at S3 and S4;
  - all 14 together cost about $100,000 an hour, 9% to 12% at S2 and 0.8% to 2.5% at S3 and S4.

  So the hour-fifty line ("so the player chooses which to keep") and SB-065's "sink scaled to late-game income" are not met by the numbers. Flag this for Gate 92.
- **M-8.** For Gate 3's screen:
  - "Ambrose Vell" (0033's lore inventor) repeats canon C-06's name, Ambrose, which fails C1.6 unless deliberate and recorded. Rename it.
  - "The Thirsting Blade" is, I believe, also a D&D fifth-edition warlock invocation name. Note it under C1.1.
- **M-9.** 0003's note says SB-008's bullet parry "is this sword's Trick, not armour's". That can be read as removing Knight Plate's pistol deflection (GDD p11), which SB-008 grants to "legendary or plated weapons" (Gate 33). Say that the plate keeps it, or log a decision.
- **M-10.** F (L285) says MI-049's "cracking it brings a darker fog" is carried, but 0004's row never states it. Its fog is on the Curse instead. State the fog on cracking the box, with Gate 45 running it under XG-054.
- **M-11.** Week 1 unpaid says the legend "shows its tell ... (D)", but D has only end-site tells (a ring of slick, red water) that a held weapon cannot show, and 0004 has none. Write SB-065's per-legend visible tell. Also say whether each link's clue object is its P4 tell (field 19 asks for each hidden thing's tells).
- **M-12.** ED-421 lets a dropped legend lie for 1 in-game day, to be taken by the holder or an NPC only. Gate 7 B4 gives everything dropped ten real minutes, for anyone. Name the narrowing, as Gate 12's ED-222 did for B4, or align with it.
- **M-13.** Stale records:
  - L34 and L411 call Gate 21 "in review", but ED-425 passed it.
  - L411 counts parked Gate 13 (ED-318) among "passed versions".
  - L358 cites "Gate 10 A3's codes" for `source`; the codes are B2's.
  - XQ-96 (L327) says D names "the Keepers' posts" and "the rival factions' presence in each end area"; D names neither.
- **M-14.** Gate 11 L157 says "The rival is a faction of the area", but four rivals hunt outside their factions' ground:
  - 0005, the Castellano (Little Italy), at MA-01 and MA-06.
  - 0011, the Cártel del Eclipse (Latin Town), at MA-01.
  - 0012, Deadstock (Hype Row), in the Hood, which the map calls "the Crown's ground".
  - 0032, the Sovereign Crown, at Paradise Strip.

  Also, the water areas MA-30 and MA-31 are given as candidate areas for ship chandlers, a dive shop, a bait shop and a diner. Name each faction's presence, or choose sites the map can hold.
- **M-15.** Three effects have no stated bounds:
  - 0004 fells "a door". Say which doors, never vault, safe or strong-room doors, and name Gates 37 and 44.
  - 0033 blacks out a district. Say what goes off (lights, alarms, cameras) for Gates 44 and 45.
  - "While held" curses also run on display, because display counts as held: 0005's 75% health cap and 0022's sea monsters. Say "while carried" where that is meant.
- **M-16.** Say how vehicle tricks spare a minor aboard (0033's slag, 0022's reel, 0013's rewind, 0031's fire on boats). Add the Chrononauts that 0013's curse brings, and the week-2 hunters, to the minors read (L384 to L389).

### Optional
- **O-1.** No legendary bow, hammer or club, shotgun or machine gun exists. Gate 28's gap check could place them at serials 0041 and on.
- **O-2.** Say which street brackets admit a G0 legend, and whether its Trick counts as that bracket's one trick.
- **O-3.** Say whether a visitor's find in a host world counts toward the visitor's Codex half (ED-420: a visitor's pick-up returns to its world).

### Earlier passed gates still stand
Gates 1 to 12, 14 to 17 and 19 to 21 are passed. Gates 13 and 18 are parked, not passed. Gate 22 edits no other gate's text. Gate by gate:
- **Gate 10:** stands. Gate 22 breaks its K1 pass condition in one cell (R-3) but proposes no change to it.
- **Gate 11:** stands. Most chain ends fall short of its guide test, contested rule and field 19 (R-1). Nothing in Gate 11 needs to change; its A10 list gains only the entries R-1's fix produces.
- **Gates 2 and 11, on MI-162 (recurs):** stand. E6 must follow them (R-2).
- **Gate 7:** B4 is narrowed for legends by ED-421 without a note (M-12). D1 and C6 stand; E6 misreads D1's duffel (M-6).
- **Gate 9:** A2 lets weapons in hand travel, while Gate 11 says a legend never leaves its world. That tension between two passed gates predates Gate 22. ED-421's Guest rule and XQ-95 resolve it without changing either.
- **Gate 4:** F005, F057 and I14 are read as written. The Due is a new sink for Gate 92 (M-7).
- **Gates 3, 5, 6, 8, 12, 14 to 17, 19, 20 and 21:** read as written. Gate 5's T10 Ledger leaves legends out, as ED-420 says; Gate 20's ED-393 and ED-398 and Gate 21's NONE legend keys line up.

### What I read
All files were read at commit cda8bab; the working tree matched it for every file below. P is projects/fortuna-bay/era2-sandbox.
- **The deliverable and its rules:**
  - P/reviews/gate-22/brief_a1.md;
  - P/gates/gate-22_legendary.md, in full;
  - P/00_program.md (sections 2, 3 and 7);
  - P/01_roadmap.md (C0, K1 to K4, entry 22);
  - P/tools/check_gates.py.
- **Gates read in part:**
  - 01 E;
  - 02 (the session 6 landing table);
  - 03 (A, C1, C2, XO-12, XO-17);
  - 04 (units, play-style gross per hour, the F rows, I rows);
  - 05 (T10);
  - 06 (C.6, G, E);
  - 07 (B4, C2, C5, C6, D1);
  - 08 (A4, B, the XG rows, map session 6);
  - 09 (A2, A3, E2);
  - 10 (A, B1 to B4, E1, E4);
  - 11 (A1 to A10, field 19, the rows for XG-093 and MI-162, J);
  - 12 (C);
  - 13 (A3, the family and G rows, 0053);
  - 15 (the revolver rows and family table);
  - 16 (BL);
  - 17;
  - 18 (`damage_class`, sling);
  - 20 (ED-393 to ED-402);
  - 21 (`name_check`, the legend keys).
- **Logs and working files:**
  - P/04_decisions_log.md (ED-303 to ED-425);
  - P/CROSS_THREAD_QUESTIONS.md (XQ-65, XQ-94 to XQ-96);
  - P/working/sandbox_idea_ledger.md (SB-005, SB-065 votes);
  - P/working/ideas_session2.md (SB-065);
  - P/PATHS_IN_THIS_REPO.md.
- **Sources:**
  - sources/gdd/appendix_d_era2_sandbox_content_v1.md (SB-001, SB-005, SB-008, the Rougarou);
  - sources/map/map_idea_ledger.md (the 07:32Z ruling, MI-019, MI-048, MI-049, MI-132, MI-154, MI-162);
  - sources/map/gate-10_grid_ids_naming.md (MA-01 to MA-33, MP-046);
  - sources/story/story_plan_doc/doc04_narrative_rules.md (19.4 rows 21, 36, 41, 112, 151);
  - sources/story/story_plan_doc/canon_baseline.md (C-06);
  - the GDD PDF as text (faction list, pp. 5, 11, 13, 24).

Verdict: REVISE
R-1: 11 of 14 chain ends sit in one published area or set, so a guide-holder skips the chain (0022 only its L1) and the rival never starts; spread the ends, gate them, or list them in A10, then redo the guide test (acceptance (5); Gate 11 A6, A10, field 19).
R-2: E6 makes MI-162's main mass once per save, against Rachel's 07:32Z "no one time events" and MI-162's adopted "Recurs"; make it recur on the world clock (Gate 90).
R-3: 0005's `relocation` holds PENDING:G94 beside a value, in a field Gate 22 owns, against Gate 10's K1 pass condition and B1; move the fog out as XQ-96's working answer.
M-1: D's `kind` column (Cursed, Mythic, Urban legend) clashes with Gate 10's `kind` (Item).
M-2: `name_check` should give 0013 its XO-12 row; `upkeep` lacks a price ref, and the Due is not logged as a new sink for Gate 92.
M-3: family, reach, action and key vocabulary differs from Gates 13 and 16 (flexible, slash, hook, long axe, bolt-action rifles, melee `damage_class`).
M-4: E5's "12 of 14 revolvers" should be 13 of 16.
M-5: 0021's cord is 15 m in ext but 20 m in `range_m` and E4.
M-6: E6's 10 to 20 kg specimen exceeds one 10 kg duffel; E6 has no Era line.
M-7: The flat $50,000 Due is under 1% of gross from S2, so the hour-fifty choice and SB-065's late-game scaling are not met (Gate 92).
M-8: Ambrose Vell repeats canon C-06's name (C1.6); The Thirsting Blade is a D&D 5e invocation name to note.
M-9: 0003's "not armour's" may remove Knight Plate's pistol deflection (GDD p11, SB-008).
M-10: MI-049's fog on cracking the shrine is claimed carried but not stated for 0004.
M-11: The week-1 tell points to D, which has only end-site tells; links have no stated P4 tells.
M-12: ED-421 narrows Gate 7 B4's ten-minute, anyone-may-take drop without naming it.
M-13: Stale records: Gate 21 "in review", Gate 13 counted as passed, "Gate 10 A3's codes", and XQ-96's claims about D.
M-14: Rivals for 0005, 0011, 0012 and 0032 are not factions of the end areas; water areas are given for shops and a diner.
M-15: Unbounded effects: any door (0004), a district blackout (0033), and "while held" curses on display.
M-16: Vehicle tricks with a minor aboard, plus the Chrononauts and hunters, are missing from the minors read.
