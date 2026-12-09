Reviewed commit: 73bbaffee33fb75fe187e81b3562da7637a023a8
Deliverable: gates/gate-11_information_rule.md
Critic: Claude Code general-purpose subagent, Opus 5.5, max effort, launched 2026-12-09T01:44Z
Started: 2026-12-09T01:43Z
Finished: 2026-12-09T02:23Z
Tool calls: 72
Verdict: REVISE

The engine itself is well built. It has one subject model, the precision ladder, "words never give P4", false leads that name real candidate places, agreement across source families, per-save seeding among at least 4 candidates, and the world's own last step. Section C's coverage of the register is complete. The gate does not pass for seven reasons:
- an adopted idea landed here is missing (MI-046);
- generic rules overwrite subjects that adopted ideas or a passed gate fix;
- caches never recur, which breaks MD-09 and Gate 4 J10;
- chain links are not seeded, though A6 claims they are;
- henchmen and paid leads let money skip the last step;
- the "Polaroid" trademark is used;
- MI-127's Era 2 stock is opened in Era 1.

### Criterion (1)
Met: no
> E: 01_roadmap.md L108: "One rumour engine for everything the GDD keeps off the map"
> E: gates/gate-11_information_rule.md L234: "writes its subjects and their tells at its own gate, and reads the engine for how they are found"
> E: gates/gate-01_sandbox_baseline.md L417: "Skins migrate with the Tweakers along the Pylon Line"
> E: sources/map/map_idea_ledger.md L1317: "and MI-046 stays their rumour board"
> E: gates/gate-11_information_rule.md L243: "Ghost Yachts | Mover (at sea) | Dockside band, night call-in"
> E: sources/map/map_idea_ledger.md L579: "the Ghost Yachts lived in a fog bank under the Cliffs that rolled out at midnight"

Coverage is good. I walked Gate 1's register, and every system that keeps something off the map has a C row with its subject kind, sources, rules and owning gate:
- roaming skins (XG-055), relocated stores (XG-085), world bosses, Strays (XG-083), legends (XG-093) and the Ghost Yachts (XG-012);
- hauntings, the saucer, the Floor 13 vault and the Alibi floor;
- teachers found by habit, MI-066's masters and the Retired;
- exploration finds and fishing runs.

The division of labour is also right: this gate writes the rules, and each owner writes its candidates, tells and lines.

Two things keep the criterion from being met:
- The skins' adopted rumour board is not in the engine at all. That board is MI-046's pirate radio shack on a pylon, with its photo wall. Gate 1 section E lands MI-046 here, and three other adopted ideas defer to it (R-1).
- The rules this side writes for the Ghost Yachts, for the bosses whose adopted ideas fix a place or clock, and for MI-066's masters cannot be applied without breaking those ideas and Gate 8 (R-2).

Separately, the bosses row lists only some of the boss rows (M-11).

### Criterion (2)
Met: no
> E: 01_roadmap.md L109: "The engine is anti-guide"
> E: gates/gate-11_information_rule.md L94: "links do not move. A contested chain has a rival clock"
> E: gates/gate-11_information_rule.md L111: "at most 1 in 64 across a three-link chain"
> E: gates/gate-11_information_rule.md L458: "the per-save seed sets every subject"
> E: gates/gate-11_information_rule.md L222: "If the subject is there, the henchman reports the spot (P4)"
> E: gates/gate-11_information_rule.md L61: "No person, broadcast, text or listing names the spot"
> E: sources/map/map_idea_ledger.md L938: "on full-moon nights, the Wolfman comes out of the private forest at the 7th hole"
> E: gates/gate-11_information_rule.md L98: "This gate extends that to every subject"
> E: gates/gate-02_pillars_and_template.md L81: "How each venue, teacher and reward is found"
> E: gates/gate-02_pillars_and_template.md L30: "The player finds things by exploring, through rumours, people and the world"

The core is anti-guide and well judged:
- Words never give P4 (A2).
- A false lead names a real candidate place of the right kind (A3).
- The seed sets contents, routes, sites, lairs, schedules and false places, each among at least 4 candidates (A6, ED-193).
- The last step is always the world's own: a sign, a track, a bird or a habit.
- A guide can still teach the skill: the hiding grammar, which sources to cultivate, how to read tracks.

Gate 2's P7 ("Found, not marked") and template field 19 are honoured, in A7 and in C's field 19 rule. That hand-off is met, subject to the findings below.

The criterion fails in three places:
- **Chain links are not seeded (R-4).** Legends and the fixed chains can be solved from a guide, yet A6 and K claim the seed sets every subject.
- **Henchmen name the spot (R-5).** That makes a henchman a marker by proxy. Together with paid P3 leads, money and crew can buy the whole hunt.
- **Fixed subjects get no exception (R-2).** Some subjects have a place or clock fixed by an adopted idea, such as the Wolfman's 7th hole at full moon or the yachts' midnight fog bank. A guide's answer for them works in every save, yet A6 says the seed extends to every subject and records no exception.

Caches that never refill (R-3) also leave unstated what the seed does across a save.

### Criterion (3)
Met: no
> E: 01_roadmap.md L109: "Each source has rules and numbers"
> E: gates/gate-11_information_rule.md L165: "Fixers in bars, the Alibi concierges (C.12, Gate 46), dockside spotters"
> E: gates/gate-11_information_rule.md L165: "65% (90%); 50% for a stranger at trust 0 or 1"
> E: gates/gate-11_information_rule.md L166: "P4, after 1 in-game day of watching"
> E: gates/gate-07_player_in_era2.md L179: "Small 4, Medium 12, Large 40"
> E: gates/gate-11_information_rule.md L74: "Trust starts at 1. It rises by 1 each time a lead from that contact proves true at the spot"
> E: gates/gate-11_information_rule.md L173: "In a bar the player hears one lead every 10 minutes of real time spent inside"

B1 gives each of sixteen sources a family, highest rung, base truth and ceiling, rate and cost. B2 to B16 add rules a designer can build from. The criterion fails on the exploit question that task 3 asks:
- Paid informants have no rule for which subject a bought lead concerns, or how many leads one subject can take.
- A henchman turns a P3 lead into P4 within one in-game day.
- Gate 7 allows up to 40 henchmen at a Large base.

Together these let money skip the hunt (R-5). The smaller gaps are minor findings:
- trust arithmetic (M-7);
- false places against a finite candidate set (M-8);
- set-ups defined three ways (M-9);
- uncapped overheard talk (M-12);
- MI-189 without numbers (M-13);
- no subject-choice rule for the other sources (M-18).

**Hand-offs and XD-10 (brief tasks 4 and 5), judged separately from this criterion:**
> E: gates/gate-05_progression_framework.md L286: "shows only what Gate 11 allows: contacts, C.13"
> E: gates/gate-11_information_rule.md L275: "The Ledger is not on the phone"
> E: working/doc04_rev230/part1_sections_1_to_16.md L486: "Nobody who believes a man dead can call him or be called by him"
> E: gates/gate-11_information_rule.md L280: "nobody who believes the survivor dead can call or be called"
> E: gates/gate-11_information_rule.md L228: "once an in-game week, a true P2 lead on one subject the player has an open lead on"
> E: 01_roadmap.md L110: "listings, seller rep and scams are rumour-grade"
> E: gates/gate-11_information_rule.md L293: "0 to 1 vouch, 30% of orders are scams (the cash goes, nothing comes); 2 to 9, 10%; 10 or more, 3%"
> E: 04_decisions_log.md L168: "Physical stores stay needed"
- **The phone (Gate 5 F item 5; DOC-04 section 15; C.13): met.**
  - D1 starts from the phone the survivor holds at the end of M-C3-02.
  - It keeps the story's rule that nobody who believes him dead can call or be called.
  - It shows C.13's footprint map, with no pin and no store's new site.
  - It keeps the Ledger off the phone (ED-194), the question Gate 5 left to this gate.
- **Insight (Gate 5's SB-042 set bonus, L195 and L248): met.** B16 gives one true P2 lead an in-game week, heard as a radio item at a base.
- **XD-10 (ED-132): met.** D4 keeps ED-132's terms: base owners only, cash from a stash, no store rep or maker loyalty, and contraband the counters never sell. It also makes the store rumour-grade:
  - listings are genuine or not by the seller's record;
  - reputation is vouches, and some are bought;
  - scam rates fall in bands by vouch count, with exit scams and stings;
  - the boards are true half the time;
  - flash auctions are found only by rumour.

  ED-132's "physical stores stay needed" items hold. The remaining gaps are minor (M-10).
- **Gate 8 A2 and A6, Gate 2's session 6 addendum and Gate 1 section E:** see C0 (c) and C0 (g).

### C0 (a)
Met: yes
> E: gates/gate-11_information_rule.md L368: "Depth (program R-4) for the engine"

Section F walks R-4 (a) to (h) for the engine with concrete content:
- minute one: a bar lead on Day 1;
- hour ten and hour fifty: cultivated sources, henchmen and the wider network;
- customization: which sources to cultivate, where to send henchmen, the cork board, the pencil marks;
- stakes: set-ups and rivals;
- money: section G;
- links: section J;
- Era 1: A9.

The faults are in the rules named under R-1 to R-7, not in missing depth layers.

### C0 (b)
Met: no
> E: gates/gate-11_information_rule.md L36: "Never moves. It is gone once taken"
> E: sources/map/map_00_program.md L132: "Every map event, find or appearance recurs on the world clock"
> E: gates/gate-04_economy_model.md L524: "like every find it recurs on the world clock"
> E: gates/gate-11_information_rule.md L249: "Person | Barbers, informants | As above; the teacher rule (ED-160)"
> E: gates/gate-08_era_line.md L613: "pointers are lesson lines, not rumour"
> E: sources/map/map_idea_ledger.md L1183: "Each master is named in rumours by three helped performers and marked by a physical clue"
> E: gates/gate-11_information_rule.md L315: "Open: the signs and the walled-up grounded stock"
> E: sources/map/map_idea_ledger.md L2161: "The signs and the rain are world. The walled-up stock is an Era 2 find."

Three contradictions, with no entry in the conflict register (XC-01 to XC-09 hold nothing for this gate):
- **R-2:** generic seeded rules overwrite adopted map ideas MI-024, MI-052, MI-053 and MI-066, and contradict Gate 8's record on MI-066's pointers.
- **R-3:** caches never recur, against Rachel's "no one time events" as the map's MD-09 records it, and against Gate 4 J10.
- **R-7:** MI-127's Era 2 stock is opened in Era 1.

I treated ED-191 to ED-199 as settled. None of the corrections asks to reverse one.

### C0 (c)
Met: yes
> E: gates/gate-11_information_rule.md L143: "A monster, a roaming skin, a sci-fi faction"
> E: gates/gate-08_era_line.md L116: "the 33 adopted ideas Gate 11 carries"
> E: gates/gate-08_era_line.md L520: "A6 and B5 rule the Era 1 parts of MI-061 to MI-073, MI-121 to MI-123, MI-139, MI-160, MI-181, MI-199 and session 6"
> E: gates/gate-11_information_rule.md L353: "Open as places; in Era 1 they carry only the story"

A9 and ED-199 hold the Era 1 line:
- the spoken sources play only the story's own pools;
- the signs and the Lead Book work for grounded finds only;
- nothing above the line has a lead in Era 1.

Gate 8 A2 is met. Gate 8 A6 is met for session 6: E2 applies the class rule idea by idea (ED-197, logged). Its clarifications are minor (M-1).

MI-127 is a session 5 idea that Gate 8 did not rule. Its Era 1 opening is a canon fault, filed under (b) as R-7. C's rows also do not carry DOC-04 19.4 rows (M-11).

### C0 (d)
Met: yes
> E: gates/gate-11_information_rule.md L218: "These sit well under the cap Gate 4 sets on tips"
> E: gates/gate-11_information_rule.md L218: "a P3 lead is 13% of one hour of S1 income, paid once"
> E: gates/gate-04_economy_model.md L535: "No more than 10% of the target"
> E: gates/gate-04_economy_model.md L411: "Haircuts | $25 to $500 | each | Any cash"
> E: gates/gate-11_information_rule.md L157: "A cut or shine ($40 to $400 by the shop)"
> E: 04_decisions_log.md L234: "Paid leads cost $1k, $5k and $25k by rung"

Rates are per in-game day, matching Gate 4's units and clock. The paid-lead prices are logged decision ED-198, so they stand and do not hold the gate. Two parts of the record are wrong, though:
- **The cap claim (M-5).** The text calls 13% of an S1 hour "well under" a 10% cap.
- **The "No Gate 4 row" premise (M-5, M-6).** ED-198 says there is no Gate 4 row, but Gate 4 caps information tips at 10% (J8) and already prices haircuts (F148).

The trust and false-lead arithmetic also has gaps (M-7, M-8).

### C0 (e)
Met: no
> E: gates/gate-11_information_rule.md L158: "Image | Found Polaroids, MI-187"
> E: gates/gate-03_originality_bible.md L63: "NOS, Velcro, Kevlar, Taser, Polaroid, Jet Ski, Winnebago, Xanax"
> E: gates/gate-03_originality_bible.md L300: "instant photos, stun guns, wave bikes"
> E: 01_roadmap.md L28: "every name that the critic believes is a real trademark, model name, catchphrase or franchise look is Required (R-5)"

"Polaroid" names a source and an item five times (R-6). I searched the deliverable for other common trademarks and found none.

### C0 (f)
Met: yes
> E: gates/gate-11_information_rule.md L396: "No subject, lead, set-up or rival involves a minor"
> E: gates/gate-11_information_rule.md L70: "A false lead never points to a story place, a seal site or anywhere R-8 bars"

R-8 holds:
- no subject, lead, set-up or rival involves a minor;
- false leads avoid story places and seal sites;
- rivals are never Troop 66 or a fenced-off story character.

### C0 (g)
Met: no
> E: gates/gate-01_sandbox_baseline.md L417: "Skins migrate with the Tweakers along the Pylon Line"
> E: sources/map/map_idea_ledger.md L872: "In Era 2 the skins move with the Tweakers along the line on the seeded clock"
> E: gates/gate-11_information_rule.md L421: "E1 and E2 carry every idea Gate 1 section E and Gate 2"
> E: sources/map/map_idea_ledger.md L2063: "seed fills about one vessel in four"
> E: gates/gate-11_information_rule.md L310: "Vessels are fixed; contents are seeded (A6)"
> E: gates/gate-02_pillars_and_template.md L395: "Gate 11 owns the information rule (rumours, no markers)"
> E: gates/gate-11_information_rule.md L313: "Kept birds carry a henchman"

**What is carried.** E1 and E2 carry:
- MI-121 to MI-127, MI-147, MI-157 and MI-199;
- the 33 adopted session 6 ideas, with the agreed fixes as conditions. I checked, for example, MI-126's 40 fixed shelters and its depot, MI-161's eclipse-only cause, and MI-172's changes.

No SB idea lands at this gate.

**What is not carried:**
- MI-046, though Gate 1 lands it at Gates 25 and 11 and L421 claims every landed idea is carried (R-1). The brief's own list of ideas landed here also leaves MI-046 out.
- MI-121's refill and one-in-four fill (R-3).
- MI-127's Era line (R-7).
- MI-122's boarded-store sign (M-3).
- MI-125's messenger, which is carried reversed (M-4).

The six other declined session 6 ideas are not recorded by ID (M-19).

**Hand-offs.**
- Gate 2's session 6 addendum: met.
- Gate 1 section E: not met (R-1, R-3, R-7).

### C0 (h)
Met: yes
> E: gates/gate-11_information_rule.md L111: "the working figure for XQ-23, which is the map thread"
> E: gates/gate-11_information_rule.md L317: "dark light or renamed is the map thread"
> E: gates/gate-11_information_rule.md L451: "9 (pending) | No rule here rests on it"
> E: sources/map/gate-01_map_baseline.md L379: "Two or more candidate lairs per boss, no map markers"

These waiting items are all marked:
- XQ-23 (the map thread's candidate sites per store);
- MI-157's identity (the map thread's call);
- MI-171's use (pending Rachel);
- Gate 9 (pending);
- XQ-46's working assumption (ED-197).

One minor gap: ED-193 sets four candidate lairs per boss. That fits the map's passed figure of "two or more", but the map owns places, so it should be raised as a map-thread question (M-17).

### C0 (i)
Met: yes
> E: gates/gate-11_information_rule.md L18: "Gates 3, 6 and 10, for names, ranges and the WPN.LEG"
> E: gates/gate-11_information_rule.md L462: "every gate cited has passed, and Gate 9 is cited as pending only"

Every passed gate the deliverable touches still stands. It edits none of them, and its conflicts with them are its own to fix (R-2, R-3, R-6, R-7).

Gate 10 has not passed, yet it is cited without a pending mark (L18; C's legends row). K6's claim that every gate cited has passed is therefore untrue. This is minor because no later gate would build differently (M-11).

### C0 (j)
Met: n/a
> E: gates/gate-11_information_rule.md L462: "(j) no competition here"

The engine holds no competition as the roadmap defines it: flash auctions have no audience. I found no reference Rachel named for this system.

### C0 (k)
Met: yes
> E: gates/gate-11_information_rule.md L397: "The engine holds no subject for the troop"
> E: gates/gate-11_information_rule.md L113: "never Troop 66 (XQ-11) and never a story character"

Troop 66 appears only to be kept out, as XQ-11 requires.

### C0 (l)
Met: yes
> E: gates/gate-11_information_rule.md L190: "so it is never a chore taken for the lead alone"
> E: gates/gate-11_information_rule.md L173: "In a bar the player hears one lead every 10 minutes of real time spent inside"

No source is a chore:
- a barber visit also grooms for the Read;
- learning signs is paid in favours and has a payoff.

The one minor issue is that overheard bar talk rewards idling (M-12).

### Required corrections

**R-1 (medium). MI-046 The Pylon Line is landed here and not carried.** (C0 g; criterion 1)

Gate 1 section E lands MI-046 at Gates 25 and 11 (Gate 1 L417). What the idea says:
- a pirate radio shack on one pylon, with its photo wall, is the roaming skins' rumour board (map ledger L685, L872);
- the player climbs to read the wall, or burns it to blind his rivals;
- in Era 2 the skins move with the Tweakers along the line, on the seeded clock.

MI-091-era ideas elsewhere in the ledger keep MI-046 as "the skins' rumour board" (ledger L1317, L1346).

What the deliverable does instead:
- it never names MI-046, the shack, the wall, burning or the line;
- skins get a free seeded route of 5 to 8 carriers (A5; C's XG-055 row);
- L421 claims every landed idea is carried.

What a fix must show:
- an E row for MI-046;
- the shack and its wall as sources in B1, with family, highest rung, truth and ceiling, rate, cost, and the climb to read;
- what burning the wall does: to which rivals' leads, for how long on the world clock, and when the wall is rebuilt (nothing is one-time under MD-09);
- the skins' route kept to the Tweakers' line inside A5 and A6, with the seed choosing within it;
- its Era 1 state under A9 and ED-199: the shack and the Tweakers are world, and the skins are above the line;
- L421 corrected.

**R-2 (large). Generic seeded rules overwrite subjects whose place, clock or pointer an adopted idea or a passed gate fixes, with no conflict entry.** (C0 b; criteria 1 and 2)
- **The Ghost Yachts.** C types them as a Mover (L243), so A5 gives them a seeded route of 5 to 8 stops, 3 to 6 days each (L90). MI-024 puts them in a fog bank under the Cliffs that rolls out at midnight (ledger L579). Gate 1 lands that at Gates 49 and 51: "The fog bank gives the Ghost Yachts and the Maelstrom times and rules" (Gate 1 L397).
- **The bosses.** A5 and C make every world boss roam its lair range for 2 to 4 days and then shift lair, among at least 4 candidates, with "words never give the lair" (L90, L240). Two adopted ideas fix a boss's place and clock. MI-052's Wolfman comes out of the private forest at the 7th hole on full-moon nights (ledger L938). MI-053's Blob leaves the sump at night through the drains, and its tell is the gauge post standing in dry sludge (ledger L949). Both land at Gate 48. A6 says the seed extends to every subject (L98), yet "7th hole, full moon" works in every save. The gate does not say whether the seed works inside such an idea, or whether the idea is guide-able by design.
- **MI-066's masters.** C makes them Persons found through barbers and informants, on seeded schedules (L249). MI-066 has each master "named in rumours by three helped performers" and marked by a physical clue (ledger L1183). Gate 8 records that "MI-066's pointers are lesson lines, not rumour" (Gate 8 L613), with each master at a post under the teacher rule (ED-160; Gate 8 L234).

As written, Gates 48, 49, 51, 70 and 72 would each have to break either this gate or an adopted idea or passed gate.

What a fix must show:
- a general rule in A1 or A6: where an adopted idea or a passed gate fixes a subject's place, clock, tell or pointer, the engine keeps it and the seed chooses only inside it, or else the subject is recorded as guide-able by design, with the reason;
- the Ghost Yachts' kind and clock set to MI-024's fog bank;
- MI-052 and MI-053 squared with the boss rule, saying what the seed picks for each within ED-193's four candidates (for example, which drain the Blob leaves by);
- MI-066's pointers set to MI-066 and Gate 8 (lesson lines from helped performers and a physical clue; each master at a post), with barbers and informants removed or bounded;
- a conflict-register entry for any departure that remains.

**R-3 (medium). Caches are seeded once per save and are "gone once taken"; nothing refills.** (C0 b and g; criterion 2)

What the deliverable says:
- A1 says a cache "Never moves. It is gone once taken" (L36).
- A6 sets vessel rewards "once per save" (L100, L101).
- Only events recur (A1 L40; E2 L324).

What it contradicts:
- **MD-09.** Rachel's "no one time events", as the map program records it, covers every find (map program L132).
- **Gate 4 J10.** It says "like every find it recurs on the world clock" (Gate 4 L524). This is the same J10 that E1 cites for MI-121's find rule (L310).
- **MI-121's own rules.** "An emptied vessel stays empty until the season turns (placeholder: one real-time month), and its district refills somewhere else", and the seed fills about one vessel in four (ledger L2063). Neither is carried.

Legends are "once per world" (L242), which also needs squaring with MD-09.

What a fix must show:
- the cache clock: an emptied vessel refills on the world clock as MI-121 sets it, its district refills somewhere else, and Gate 90 owns the interval;
- the one-in-four fill;
- how the seed and the guide test work across refills: reseeded where, and among how many candidates;
- which other caches follow the same clock (MI-126's shelters, MI-147's shops, MI-172's paintings, MI-199's registers), or why they do not;
- how once-per-world legends square with MD-09 (for example through Gate 22's relocation), or a logged exception.

**R-4 (medium). Chain links are not seeded, yet the guide test counts them as seeded.** (criterion 2)

What the deliverable says:
- A5 says a chain's links do not move (L94).
- A6's list of what the seed sets (L100 to L107) has no chain link, and neither does ED-193's.
- Yet A6 claims a guide is right "at most 1 in 64 across a three-link chain" (L111), and K says the seed sets every subject's place (L458).

Which chains this affects:
- **Legendary weapons.** The roadmap's deliverable names them, and Gate 22's acceptance binds them to a rumour chain in this engine (roadmap L169). They are chains of 3 to 5 links (L242).
- **MI-157.** Its eight panels are named places (L317).

If the links are fixed, a guide gives every link in every save.

The 1-in-64 figure is also the wrong measure. With 4 candidates per link, a searching player finds each link in at most 4 visits, so 12 visits for three links. A guide's loss of value adds up link by link; it does not multiply.

What a fix must show:
- what the seed picks at each link, for example which of at least 4 candidate sites holds the next link (this fits ED-193's "sites");
- which chains stay fixed because their adopted ideas fix them (MI-157 and the E2 chains), and either why that is acceptable or how the seed works inside them;
- the guide test restated as the number of visits needed;
- the legends' place in the engine, with the rival (A6) and Gate 22.

**R-5 (large). Money and crew can skip the world's last step.** (criteria 2 and 3)
- **Henchmen name the spot.** B13 says "If the subject is there, the henchman reports the spot (P4)" (L222), and B1 gives henchmen P4 after one in-game day (L166). A2 says "No person, broadcast, text or listing names the spot" (L61), which ED-191 logs as "words never give P4". A henchman's report is a person naming the spot: a marker by proxy.
- **Paid leads have no subject rule.** Paid informants cover any kind their trade covers and sell P3 for $25k at 65% truth (90% at full trust), one lead per informant per day (L165). There are fixers in bars, concierges and dockside spotters. Nothing says whether the player names the subject he wants, or how many leads one subject can take.
- **The scale makes it cheap.** Gate 7 allows 40 henchmen at a Large base (Gate 7 L179), and section G calls a P3 lead "pocket money" at S4 (L384).

So at S3 or S4, a player can:
1. buy P3 leads on whatever he is hunting from several informants;
2. send one henchman to each site named;
3. have the spot within one in-game day, without ever reading a sign, a track or a habit.

Task 3 asks exactly this question, and the gate does not answer it. The henchman job and the informant trade would be built differently depending on the answer.

What a fix must show:
- henchmen report presence or a tell at the site, not the spot, or else a bounded exception logged against ED-191, with its cost and limit argued;
- a subject-choice rule for paid informants: whether the player names a subject or only a kind, what the seed picks, a cap per subject per in-game day or week, and how a stranger's half-true leads and set-ups bite;
- a worked S3 and S4 example showing that the hunt still ends at the world's own last step.

**R-6 (medium). "Polaroid" names a source and an item.** (C0 e; R-5)

Where it appears:
- "Found Polaroids" (L158, L194);
- "Polaroids" in C's skins, legends and exploration rows (L238, L242, L251).

Why it is Required:
- Gate 3 lists Polaroid among the real trademarks to avoid (Gate 3 L63), and changed the GDD's "Polaroids" to "instant photos" (Gate 3 L300).
- C0 (e) makes any real trademark Required (roadmap L28).

The roadmap's Gate 11 line and the map ideas use the GDD's word, but Gate 3's change binds the sandbox. XF-395 sorted a single stray "Polaroid" at Gate 5 as Minor. Here it is a source's name, used five times, and C0 (e) as written decides it.

What a fix must show: "instant photos", or another name that passes Gate 3, everywhere in the deliverable, the source name included, so that later gates inherit it.

**R-7 (medium). MI-127's walled-up stock is opened in Era 1, against the adopted idea.** (C0 b; the Gate 8 A6 hand-off)

What the deliverable says: E1 gives MI-127's Era 1 state as "Open: the signs and the walled-up grounded stock" (L315).

Why that cannot stand:
- **The idea says Era 2.** MI-127's adopted Era line reads "The signs and the rain are world. The walled-up stock is an Era 2 find." (ledger L2161). Critics A and B repeat "stock Era 2" in their votes.
- **Gate 8 does not cover it.** Gate 8 did not rule MI-127: its list stops at MI-121 to MI-123 among the session 5 ideas (Gate 8 L520). Its class rule opens only an idea's Era 1 part. A gate that wants more must go "through the conflict register" (Gate 8 L119). No entry exists.

Left as it is, the gates that place the stock would put an Era 2 find into Era 1.

What a fix must show: either the stock kept in Era 2 (in Era 1, only the signs and the rain, as the idea says), or a conflict-register entry under Gate 8 A6, with the stock held pending until it is ruled.

### Minor findings

**M-1. Era clarifications.**
- **MI-125.** The idea makes the loft stash Era 2 (ledger L2133). E1's "Open: following birds" (L313) does not say whether an Era 1 loft holds its stash, and A6 seeds Era 1 finds.
- **MI-178.** "Meeting them in few words" (L344) sits against Gate 8 E's "no line from the sandbox" (Gate 8 L498). Say the words are the story's pool lines, or none. ED-197 logs E2, so this does not hold the gate.
- **MI-126.** Its numbers station has no Era 1 state. ED-199 implies Day 1; say so.

**M-2. Open findings that name Gate 11 are not closed.**
- XF-559: Abernathy's sign lessons need one Era 1 line, either open under Gate 8 B5's task rule or Day 1.
- XF-527: the welder's lock scope and leaving, and the recluse downed in a raid.
- XF-551: record the A6 ruling for MI-074 and the listed SB ideas, or say none lands here.

**M-3. MI-122's boarded-store sign is not carried.** The idea's sign is an arrow toward a moved store's district, never its door. It is missing from the relocated stores' sources (L239) and from E1's MI-122 row (L311). Carry it as a P1 tell.

**M-4. MI-125's messenger is reversed.** In the idea, a kept bird calls the player's henchmen from outside Brain-Link reach (ledger L2135). Here it carries the henchman's report back (L313, L222), which also feeds R-5. The planted false rumour has no effect rule: who hears it, what a rival does with it, and for how long.

**M-5. The cap claim is wrong.** B12 says paid leads sit "well under" a 10% cap, then gives 13% of an S1 hour (L218). Gate 4 J8 caps Lo Pike's information tip at 10% (Gate 4 L535). ED-198's reason, "No Gate 4 row; far below any cap" (and section I, L412), is wrong as well. The prices stand as logged. Correct the text, and give Rachel the real figure in the log line so her veto can see it.

**M-6. Barber prices are not new.** L386 and ED-198 call them new, but Gate 4 F148 prices haircuts at $25 to $500 (Gate 4 L411), and F059 restores a Shoe-Shine Throne. Cite F148; $40 to $400 sits inside it.

**M-7. Trust arithmetic gaps.**
- Is the base truth rate at trust 0 or 1? 65% plus five levels of 5 reaches 90% only from trust 0, but trust starts at 1.
- A stranger at trust 0 or 1 is right half the time (B12), but a contact at 0 "gives nothing" (A3).
- Which level does bought-back goodwill restore?
- How does a P1 or P2 lead "prove true at the spot"?
- Does a stale lead count as false?

**M-8. False leads and a finite candidate set.**
- With 4 candidates there are only 3 false places, so a fourth false lead at one rung must repeat a place. "Two false leads never agree" (L65) then holds only if repeats across families are barred.
- At P1 and P2, a false place can share the true district or area.

State the rule for both.

**M-9. Set-ups are defined three ways.**
- A3: a false lead bought from someone the player has wronged, 1 in 5.
- B12: 1 in 5 of a stranger's false leads, if any feud is running.
- B15 and D2: a wronged contact sends only false tips.

ED-192 has a single rule. "Only false tips" also works as an anti-oracle, since each tip strikes out a candidate. Align all three with ED-192.

**M-10. Web store gaps.**
- What a seller with bought vouches actually scams at.
- The NPC vouch rate.
- Which clock "1% a month" runs on.
- What "P1 to P2 truth rates" mean for a time rather than a place (L296).
- B14's "a poster's vouches are the only guide" (L226) against D4's street leads on sellers (L295).
- "Players vouch" (L292) reads as multiplayer while Gate 9 is pending.

**M-11. Labels, numbers and citations.**
- Strays have "4 or more haunts" (L241), against movers' 5 to 8 stops (A5).
- C.11's appearance conditions are not carried: rain, a full moon, a car class, a highway at an hour.
- B13's "injured for 3 in-game days" conflicts with Gate 7's "off the roster until treated".
- The GDD's "zero map markers" passage is on footer page 10, not pages 12 and 13 (L20).
- The bosses row omits XG-043 to XG-047 and XG-032. Say that Kuthulu (XG-051) is summoned, not hunted.
- Gate 10 is cited without "pending" (L18, L242), so K6's claim is untrue (L462).
- The $20 paper map ignores MI-080's $5 hand-drawn enclave maps at newsstands.
- C carries no DOC-04 19.4 rows.

**M-12. Overheard bar talk can be farmed by idling.** It is free and uncapped: one lead per 10 real minutes, up to P2 at 60%. The mix of P1 and P2 is unstated. Cap it per bar per in-game day.

**M-13. MI-189 has no numbers.** The Listening Places are a source (L353) with no B1 row.

**M-14. The Lead Book's owner in early Era 1 is unclear.** Say whose book works before Chapter 3, when DOC-04 section 15 gives the earlier chapters' leads their own phones, and whether entries carry into Era 2.

**M-15. Found photos in Era 1.** B5's found photos can show movers and chains. Say in A9 that in Era 1 they show only grounded subjects.

**M-16. Record the reading of "strictly".** GDD p13 says skins are tracked "strictly" through chop-shop radio chatter, dockside rumours and photos. C adds Loyal workers and the scanner, which C.1 supports. Record the reading that "strictly" rules out markers, not other in-world sources.

**M-17. Raise the lair count with the map thread.** ED-193's four lairs per boss sit above the map's "two or more" (map Gate 1 L379; MG-255), and the map owns places. Raise it as a map-thread question, as XQ-23 does for stores.

**M-18. Subject choice for the other sources.** Which subject a radio, barber, chop-shop, Loyal worker or contact lead concerns is stated only for overheard talk (L173), the bartender (L174) and Insight (L228).

**M-19. Declined session 6 ideas are not recorded.** MI-170, MI-183, MI-193, MI-196, MI-198 and MI-200 do not appear by ID; only MI-188 does, folded into MI-126. Record that each was considered.

### Optional

- **O-1.** DOC-04 section 9 bars generated lines (DOC-04 L291). Field 19 could ask owning gates to write a line for every candidate place at every rung, true and false.
- **O-2.** Make candidate sets hard to enumerate from false leads (see M-8), and state the guide test as the number of visits needed.
- **O-3.** Name Lo Pike (C.2: she "sells information to everyone") among the informants, under J8's cap.
- **O-4.** Tell the story thread that B3 adds Era 2 slots to its stations (ED-196 is logged; this is a courtesy note only).
- **O-5.** Say whether the GDD's own example, the Poacher's Butcher Shop, is itself a hidden subject, and of which kind.
- **O-6.** Critic C's point on MI-127, which was not an agreed fix: an 1891 survey sheet cannot translate 1904 street numbers. Consider letting MI-141's directory do that job alone (L312, L315).

### Earlier passed gates still stand

**This program's gates.** Gates 1 to 8 stand, and Gate 11 edits none of them. Where it conflicts with them, the fix belongs in Gate 11:
- Gate 3: R-6.
- Gate 4: J10 (R-3); J8 and F148 (M-5, M-6).
- Gate 7: the injury rule (M-11).
- Gate 8: B5 and A6 (R-2, R-7); E (M-1).

**Hand-offs.**

| Hand-off | Status |
| --- | --- |
| Gate 2 P7 and field 19 | Met, subject to R-2, R-4 and R-5 |
| Gate 2 session 6 addendum | Met, with M-19 |
| Gate 5 F item 5 and Insight | Met |
| Gate 8 A2 | Met |
| Gate 8 A6 | Met for session 6, with M-1 |
| Gate 1 section E | Not met (R-1, R-3, R-7) |
| XD-10 | Met, with M-10 |

**The map's gates.** The map's passed gates stand. ED-193 fits their "two or more" lairs per boss (M-17).

**Unpassed gates.** Nothing rests on Gate 9 except M-10's "players vouch". Gate 10 needs its pending mark (M-11).

**Logged decisions.** ED-191 to ED-199 are treated as settled.
- R-4's fix fits ED-193.
- R-5's fix enforces ED-191.
- M-5 and M-6 only flag that ED-198's stated reason is wrong.

### What I read

**What I read:**
- The brief; PATHS_IN_THIS_REPO.md; the program (sections 2, 3 and 7).
- The roadmap: C0, the Gate 11 and Gate 22 entries, and the later gate titles.
- The deliverable in full.
- The decisions log: ED-069, ED-076, ED-132, ED-160 and ED-189 to ED-201.
- The conflict register.
- The findings ledger: XF-232, XF-395, XF-527, XF-551 and XF-559.
- The sandbox idea ledger's landings.
- This program's gates:
  - Gate 1: register B1 to B8, and section E.
  - Gate 2: P7, P13, field 19, and the session 6 addendum.
  - Gate 3: the trademark list and the changed names.
  - Gate 4: units, stage incomes, F059, F148, J8 and J10.
  - Gate 5: T7, T10, T15, the set-bonus rows, and F item 5.
  - Gate 7: henchman caps, injury, the Retired, and C7.
  - Gate 8: A2, A4, A6, B5, E, and the record.
  - Gate 10: the rarity and WPN.LEG rows only.
- Appendix C v2.12: C.1, C.2, C.8, C.10, C.11, C.13 and C.14.
- The GDD PDF through pdftotext (temporary text in /tmp, outside the repository): pages 10, 12 and 13.
- DOC-04 revision 230, part 1 extract: sections 9, 13 and 15.
- The map program's MD-09.
- The map idea ledger: the session 5 and session 6 vote summaries and agreed fixes; MI-024, MI-046, MI-052, MI-053, MI-066, MI-080, MI-121 to MI-127, MI-147 and MI-157; and the session 6 entries E2 names.
- The map's passed gates, by search only.
- The checker's rules.

**What I did not read:**
- The story plan Claude Doc and its exports. I used the DOC-04 extracts the brief names instead.
- Gates 6 and 9; most of Gates 3 and 10.
- Other GDD pages; Appendix C.12 and C.16.
- DOC-04 section 3's pools, sections 17 to 22, and the other extract parts.
- The roster.
- The map's passed gates beyond the lines found by search.

**Times and tool count.** Started and Finished are my own `date -u` readings. The start reading, 01:43Z, came a minute before the stated launch time; I report it as printed. The 72 tool calls cover everything up to the final `date`, across one context continuation. The call that delivers this report is not counted. I edited, created and committed nothing.

---
Verdict: REVISE
R-1 MI-046 The Pylon Line, landed here, is not carried; add its sources, the burn, the route along the line and its era, and correct L421.
R-2 Generic seeded rules overwrite the Ghost Yachts (MI-024), MI-052, MI-053 and MI-066's masters (Gate 8), with no conflict entry.
R-3 Caches are once per save and gone once taken, against MD-09, Gate 4 J10 and MI-121's refill and one-in-four fill.
R-4 Chain links are not seeded while A6 and K claim they are; legends and fixed chains can be solved from a guide; the 1-in-64 measure is wrong.
R-5 Henchmen report P4 against A2 and ED-191, and paid informants have no subject rule or cap, so money and crew skip the last step.
R-6 "Polaroid" names a source and an item against Gate 3 and C0 (e); use instant photos.
R-7 MI-127's walled-up stock is opened in Era 1 against the adopted idea and outside Gate 8 A6, with no conflict entry.
M-1 Clarify the Era 1 states of MI-125's stash, MI-178's words and MI-126's numbers station.
M-2 Close XF-559, XF-527 and XF-551.
M-3 Carry MI-122's boarded-store sign as a P1 tell for relocated stores.
M-4 MI-125's messenger is reversed, and the planted rumour has no effect rule.
M-5 The "well under the cap" claim is false (13% against 10%), and ED-198's stated reason is wrong.
M-6 Barber prices already have Gate 4 F148 and F059; cite them.
M-7 Fill the trust arithmetic gaps: base level, stranger against contact at 0, goodwill, proof of P1 and P2 leads, stale leads.
M-8 False leads against 4 candidates: repeats and shared districts break "never agree".
M-9 Set-ups are defined three ways, against ED-192; false-only tips work as an anti-oracle.
M-10 Web store gaps: bought vouches, NPC vouch rate, the clock for exit scams, auction rungs, "only guide", players vouching.
M-11 Labels and citations: Strays, C.11's conditions, injury days, GDD page, boss rows, Gate 10 pending, MI-080 maps, 19.4 rows.
M-12 Overheard bar talk is free and uncapped, so idling farms leads.
M-13 MI-189 is a source with no B1 numbers.
M-14 Say whose Lead Book works in early Era 1, and whether it carries over.
M-15 Found photos in Era 1 show grounded subjects only.
M-16 Record the reading of GDD p13's "strictly".
M-17 Raise four lairs per boss as a map-thread question.
M-18 State subject choice for radio, barbers, chop shops, Loyal workers and contacts.
M-19 Record the six declined session 6 ideas by ID.