# Gate 11: The information rule: rumours, no markers, the phone (version 1)

This is the deliverable of roadmap Gate 11 (`../01_roadmap.md` version 8). It needs Gates 2 and 5, which have both passed. It sets the one rumour engine for everything the game keeps off the map, the sources that feed it, how every system feeds and reads it, and what the phone shows.

Every call made in Rachel's place is logged as ED-191 to ED-199 and stands until she vetoes it (XD-03). One question goes to the story thread (XQ-46), with a working assumption that binds until it answers.

**Every number here is a tuning placeholder (program R-10).** Gate 92 balances the whole sandbox.

**Sources read for this version (9 December 2026):**
- The roadmap's C0 and the Gate 11 entry, with XD-10 (ED-132).
- The program's R-4 (the depth standard) and R-8.
- Gate 1: the register (B1 to B4), the store table, and section E with its session 5 addendum.
- Gate 2: P7 ("Found, not marked"), P13, template field 19, and section E's addendum landing map session 6 here.
- Gate 4: the units (one in-game day is one hour of play, ED-069), stage incomes (S1 $192.5k an hour), J10 (MI-121's find rule, ED-076), and the cap on tips and tribute (J: no more than 10% of the target's hourly income).
- Gate 5: section F item 5 (the phone shows only what Gate 11 allows), T7 (the Read, SB-033), T10 (SB-042's set bonus, Insight's weekly radio rumour), T15 (the Grudge Book), and the readouts list.
- Gate 7: the people who work for the survivor, the Retired (MI-153), and the pockets (keys, phone).
- Gate 8: A2's six Era 1 states (the sandbox writes no Era 1 rumour), A4, A5 and A6 (the class rule for grounded finds, which this gate applies to each session 6 idea).
- Gates 3, 6 and 10, for names, ranges and the WPN.LEG `rumour_chain` field.
- Appendix C v2.12: C.1 (the intel network), C.8 (the Find route), C.10, C.11 (Strays), C.12, C.13 (relocation and the footprint map), C.14 (no map markers) and C.16.
- GDD v2.12, pages 12 and 13 (the Poacher's Butcher Shop's "zero map markers"; Tutorial-Proof roaming skins, "bound to a per-save randomized seed and live migration clock").
- DOC-04 revision 230: section 3's pools (TX-07 to TX-11 for radio, television, texts and street talk) and section 15 (phone, contacts and messages).
- The map idea ledger: sessions 5 and 6 in full for every idea landed here, with the critics' agreed fixes.

Gate 9 (multiplayer) is not passed. No rule here rests on it (J).

---

## A. The engine

### A1. What the engine tracks: subjects (ED-191)

A **subject** is anything the game hides: one thing with a true location the player has to work out. Every owning gate registers its subjects with the engine. There are six kinds:

| Kind | What it is | Examples | How it changes |
| --- | --- | --- | --- |
| **Cache** | A fixed find in a fixed place | MI-121's vessels and their contents; MI-126's sealed shelters; MI-147's buried shops; MI-172's paintings | Never moves. It is gone once taken |
| **Mover** | Something on a route | Roaming skins (XG-055); roaming bosses (C.14); Strays (C.11); MI-162's falls | Moves on the migration clock (A5) |
| **Relocator** | Something that moves when hit or on a rota | Robbed stores (C.13); MI-180's supper club; MI-181's duelling grounds | Moves to a new seeded site on its trigger |
| **Person** | Someone with habits | Street dancers and skaters who teach (XG-104, XG-108); MI-066's masters; the Retired (MI-153); MI-178's Occupants | Keeps a schedule (where, when, in what weather) |
| **Event** | Something on the world clock | MI-161's eclipse; MI-164's snow; MI-167's glowing tide; MI-168's bore; MI-179's train | Recurs on the world clock (Rachel, 7 December: "no one time events") |
| **Chain** | A trail of clues, each pointing to the next | Legendary weapons' rumour chains (Gate 22); MI-176's hide; MI-185's follies; MI-197's proof trail | Each link is a subject of its own |

### A2. Leads and the precision ladder (ED-191)

A **lead** is one piece of information about one subject. The player gets leads from the sources (B) and keeps them in the Lead Book (A8). A lead has:
- **a subject;**
- **a rung** on the precision ladder (below);
- **a truth state:** true, false, or stale (true when given, but the subject has since moved);
- **a source,** the person, broadcast or sign it came from;
- **its day,** the in-game day the player got it.

**The precision ladder:**

| Rung | How precise | Example |
| --- | --- | --- |
| **P1. District** | One of the city's districts | "Something big's been taking dogs out past the Reserve" |
| **P2. Area** | One map area (an MA code) | "The Bratva's moving a painted rifle through the Docks this week" |
| **P3. Site** | One block, building, beach stretch or reach of water, about 100 m across | "The hatter's old place on Tannery, the one with the sign that shows in rain" |
| **P4. The spot** | The vessel, the door, the vehicle, the person | The walled-up partition behind the hatter's counter |

**Words never give P4.** No person, broadcast, text or listing names the spot. The last step is always the world's own: reading a district's hiding grammar (MI-121), a chalk mark (MI-122), fresh tracks (C.14), a bird going home (MI-125), a plate on a car, a person seen at their habit. This is what makes the engine anti-guide at the last step, and it keeps P7: the player finds the thing, the game never points to it.

**Climbing the ladder.** A lead's rung rises in three ways:
1. **A better source.** Sources differ in the highest rung they can give (B, table).
2. **Agreement.** Two leads on the same subject, at the same rung, from two different source families (B's "family" column), both true, confirm each other: the player writes the next rung down, up to P3. Two false leads never agree, because each false lead points somewhere of its own (A3). So agreement is how the player knows a lead is true without going.
3. **Going there.** At the place a P2 or P3 lead names, the world shows the next step: a witness who points (a few words, rung +1), a tell the grammar explains, a track.

### A3. Truth (ED-192)

Every lead is decided true or false when it is given, by its source's **truth rate** (B). A false lead names a real place of the right kind for the subject (a real warehouse, a real cellar), chosen by the seed from the subject's own candidates, so it cannot be told from a true one by its wording. A false lead never points to a story place, a seal site or anywhere R-8 bars.

**Where false leads come from.** Honest mistakes (most of them), planted rumours (a rival crew covering its own hunt, A6; MI-125's kept bird), scams (paid informants and web sellers with no record, B11 and D4), and set-ups: a false lead bought from someone the player has wronged (a feud, C.4) leads to an ambush in 1 case in 5.

**Trust.** Every named contact (a bartender, a barber, a chop-shop foreman, an informant, a Loyal worker) has a trust level from 0 to 5. Trust starts at 1. It rises by 1 each time a lead from that contact proves true at the spot (to 5), and falls by 2 each time one proves false (to 0). Each level adds 5 points to that contact's truth rate, up to the source's ceiling (B). A contact at 0 gives nothing until the player buys their goodwill back (a favour or $5k). Nothing shows a contact's trust as a number: the player reads it in the Lead Book's own record of hits and busts (A8), and in the contact's manner (a bartender at 5 leans in; at 0 he wipes the same glass).

**Stale leads.** A lead on a mover or relocator goes stale when its subject moves. Nothing marks it stale. The player finds out at the place: an empty bay with fresh oil, a boarded shop, tracks a day old. A stale lead is still worth something: the place shows which way the subject went (a P1 lead to its next stop), because the world keeps the trail.

### A4. What the player does with a lead

The engine never sets a route, a waypoint, a distance or a glow. It gives the player:
- **Words,** spoken or written, in the voice of whoever said them.
- **Pictures,** where the source is a photograph (B4).
- **The world's tells,** which exist whether or not the player has a lead.

The player decides which leads to chase, in what order, and with whom. A lead does not expire on a timer: only the subject's own clock moves it (A5).

### A5. Clocks (ED-191)

All clocks run on the world clock, where one in-game day is one hour of play (Gate 4, ED-069).
- **Movers.** Each mover has a seeded route of 5 to 8 stops (carriers, lairs, haunts). It stays at a stop for 3 to 6 in-game days, then moves to the next. A roaming skin's stops are its carriers: gang car trunks, a migrating marlin's or the Megalodon's jaws, a Copper Tweaker on the run, a Traveling Circus wagon, an MIS-captured alien van (GDD p13). A boss roams within its lair range for 2 to 4 days, then shifts lair (Gates 47 to 50 set the ranges).
- **Relocators.** A robbed store reopens the next in-game day at a seeded site from its candidates (C.13). A rota venue (MI-180's supper club) moves every in-game week (7 hours of play). Duelling grounds (MI-181) change with each duel.
- **Persons.** Each person keeps a seeded weekly schedule of 2 to 4 places by time of day and weather. Some appear only in rain, at night, or at a tide.
- **Events.** Each event recurs on the world clock at a seeded interval Gate 90 sets inside each idea's own terms (A9). When it recurs, its seeded contents reseed: the eclipse's caches are new caches each time.
- **Chains.** A chain's links do not move. A contested chain has a rival clock (A6).

### A6. The per-save seed: why guides fail (acceptance 2; ED-193)

The GDD binds roaming skins to "a per-save randomized seed and live migration clock so online guides never work" (p13). This gate extends that to every subject.

**What the seed sets, once per save** (at the start of Era 1, so Era 1's grounded finds are seeded too):
- which reward each fixed vessel holds (MI-121), with every vessel's place fixed by the map;
- each mover's route and its timing, and each relocator's next sites;
- each boss's lairs, from the candidate lairs the boss gates name;
- each person's schedule;
- the place every false lead names;
- the codes and coordinates that ideas leave open (MI-126's numbers station, folding declined MI-188's pad and drops in as the critics asked);
- which of an event's caches hold what, reseeded at each recurrence.

**What the seed never touches:** the places themselves (the map's), each district's hiding grammar, the sources and where they stand, the people and their faces, the riddles' logic. MI-126's 40 sealed shelters stay fixed on the map, with only their contents seeded, as its critics asked.

**The guide test.** Every seeded choice picks among at least 4 candidates, and a robbed store among at least 5 sites (the working figure for XQ-23, which is the map thread's to set). So a guide's answer from another save is right at most 1 time in 4 for one subject, and at most 1 in 64 across a three-link chain. A guide can still teach what a guide should: how each district hides things, which sources are worth cultivating, how to read a track. That is mastery (F), and the game rewards it.

**Contested subjects.** Some chains and caches have a rival: an NPC crew hunting the same thing (legendary weapons, Gate 22; MI-172's paintings; MI-175's getaway cars; MI-176's hide). When the player writes the first lead on a contested subject, the rival starts: it takes 20 in-game days to reach the end, one link at a time, and it plants one false lead on its own trail. If the rival gets there first, the prize is not lost: it goes to the rival's headquarters, where it can be taken back by force (C.2 and Gate 36's robberies). The rival is a faction of the area (the Bratva at the Docks, and so on), never Troop 66 (XQ-11) and never a story character the story has fenced off.

### A7. Never a marker (P7; ED-191)

None of these exists for any subject, in any era:
- a map pin, icon, glow, circle or radius on any map, including the phone's;
- a compass mark, arrow, waypoint, route line, distance readout or "hot and cold" sound;
- a highlight on the thing itself (no shimmer, no outline, no prompt seen from afar);
- a list of subjects not yet found, or a count of them;
- a notification that a subject has moved.

What is allowed, because it is the player's own work:
- writing and sticking things in the Lead Book (A8);
- pinning photographs on a cork board at a base (a base fitting, Gate 87);
- pencil marks on a paper street map bought at a gas station or newsstand ($20): the player can mark only the spot where they are standing, at the moment they mark it.

### A8. The Lead Book (ED-194)

Leads live in a paper notebook the survivor carries, beside the Grudge Book (Gate 5 T15). It is not the phone.
- **Each lead is a line in the survivor's hand:** the words as heard, who said them, where and the day. A photograph lead is the photograph, stuck in.
- **The book groups leads by subject** when the player has two or more on one subject, and the survivor writes agreeing leads together (A2 item 2) with the next rung under them.
- **Hits and busts.** When the player reaches the spot a lead named, the survivor writes "found" or "nothing there" beside it. That record is how the player judges a contact's trust (A3). Nothing else grades a source.
- **Closed subjects** (found, taken, beaten to it) are struck through, never deleted.
- The book holds no map and no list of the unknown.

### A9. Era 1 (Gate 8 A2 and A6; ED-199)

- **The sandbox writes no Era 1 rumour.** In Era 1 every spoken source (bars, barbers, radio, chop shops, informants, contacts' texts) plays only the story's own pools (TX-07 to TX-11). The engine's spoken sources start on Day 1.
- **The world's signs work in Era 1** for grounded finds that pass Gate 8 A6's four tests: the hiding grammar, the chalk code, the benchmarks, the ghost signs in rain, the fallout signs, homing birds, the prism lights, and the session 6 ideas this gate rules open (E2). These are world, not rumour: they are marks, buildings and animals, not lines.
- **The Lead Book exists in Era 1** for those grounded finds only. A grounded find kept in Era 1 carries into Era 2 as an item (Gate 8 A6), and earns no Gate 5 progress until its Era 2 act.
- **Nothing above the line has a lead in Era 1.** A monster, a roaming skin, a sci-fi faction's cache: in Era 1 these are only what the story's own street talk says of them (Rumour state), and the engine holds no subject for them until Day 1.

---

## B. The sources (acceptance 3)

### B1. The table

Each source has rules and numbers. "Family" groups sources for agreement (A2): two leads from the same family never confirm each other. "Ceiling" is the highest truth rate trust can raise it to. Rates are per in-game day (one hour of play).

| Source | Family | Where | Subjects it hears | Highest rung | Base truth (ceiling) | How often | Cost |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **Bar talk** (B2) | Street | Any bar, dive or club with a bartender | All kinds, by the bar's district | P2 (P3 from a bartender at trust 4+) | 60% (85%) | 1 overheard lead per 10 minutes in the bar; 1 asked lead per bartender per day | Overheard free; asking is a drink ($20) and a tip ($200) |
| **Radio** (B3) | Air | Car radios, base radios, a crank radio | Movers, events, bosses, relocated stores' adverts | P1 (P2 on the scanner) | 80% (fixed) | 1 lead per station per day | Free |
| **Barbers and salons** (B4) | Street | Barbershops, salons, shoeshine stands | Persons, relocators, the area's gossip | P2 (P3 at trust 3+) | 70% (90%) | 1 lead per visit, one visit per day per shop | A cut or shine ($40 to $400 by the shop) |
| **Photographs** (B5) | Image | Found Polaroids, MI-187's postcards, MI-182's darkroom, the player's own camera | Caches, chains, movers (a photo of a trunk, a carrier's plate) | P3 (a place in the picture) | 100% when taken; stale for movers | Found, never bought | Free |
| **Chop-shop chatter** (B6) | Trade | Chop shops, junkyards, garages, the tuners' counters | Vehicles, movers in vehicles (skins in trunks, getaway cars, Strays), stolen goods | P3 | 75% (95%) | 1 lead per visit, one visit per day per shop | Free with business (a sale or a job); otherwise $500 |
| **Loyal workers** (B7) | Street | The player's own workers (C.1, Gate 42) | Anything in the areas they work | P2 | 70% (90%) | 1 lead per Loyal worker per day, by text | Their wages (no extra) |
| **The city's signs** (B8) | World | Chalk marks, fallout signs, ghost signs, benchmarks, prism lights, district tells | Caches and persons | P4 (the world's own last step) | 100% (stale only if taken) | Fixed in the world | Learning them (MI-122's 30 signs, for favours) |
| **Animals** (B9) | World | Homing birds (MI-125); bats bending round belfries (MI-025); gulls on a kill | Caches (lofts), bosses | P4 by following | 100% | Where they are | Bread or a net |
| **Tracks and sign** (B10) | World | Spoor, kills, wrecks, sonar buoys, bait (C.14) | Bosses and hunted movers | P4 by following | 100%; fresh for 1 day | Where the subject has been | Buoys and bait (Gate 47) |
| **Regulars** (B11) | World | The people who used a relocated store or a hidden venue | Relocators | P4 by following them home | 100% | Each relocator has 3 regulars who walk to it once a day | Free |
| **Paid informants** (B12) | Paid | Fixers in bars, the Alibi concierges (C.12, Gate 46), dockside spotters | Any kind the informant's trade covers | P3 | 65% (90%); 50% for a stranger at trust 0 or 1 | 1 lead per informant per day | $1k (P1), $5k (P2), $25k (P3), to Gate 92 |
| **Henchmen on watch** (B13) | Crew | The player's own henchmen sent to watch a P3 site (Gate 7) | Anything at that site | P4, after 1 in-game day of watching | 100%; the henchman can be spotted (B13) | One site per henchman | Their wages; 1 in 10 is spotted and the subject moves early (movers) or the henchman is beaten up (persons, caches under guard) |
| **The web's boards** (B14) | Web | The shadow web store's boards (D4) | Contraband, sellers, flash auctions, stolen goods | P2 | 50% (fixed; a seller's vouches are the only guide) | 3 posts per day | Free for a base owner |
| **Contacts' tips** (B15) | Street | Texts from the player's contacts (D2) | What the contact's trade covers | P2 | As the contact's trust | At most 1 tip per contact per in-game week | Free |
| **Insight** (B16) | Air | SB-042's set bonus (Gate 5 T10) | One subject the player has an open lead on | P2 | 100% | 1 per in-game week | The displayed set |

### B2. Bar talk

- **Overheard.** In a bar the player hears one lead every 10 minutes of real time spent inside, from the tables nearest them. The lead is about a subject whose current place is in the bar's district or the next one, chosen by the seed with weight to subjects the player has no lead on yet (so bars open new trails).
- **Asked.** The player can ask a bartender once a day. It costs a drink and a tip, and gives one lead at P2 on a subject kind the player names ("anything moving with paint on it?", "seen any new shops open?"). At trust 4 or more the bartender gives P3.
- **What raises it.** Presence (Gate 5 T7) above 6 in a bar's own style makes the bartender's first asked lead each day free.
- **Who talks.** Lines are new Era 2 street talk, written by the gates that own the subjects, in TX-09's register (DOC-04 section 3), under the barks' interruption rules.

### B3. Radio

- **Stations.** The story's stations (TX-07, TX-08, TX-11, TX-16.L1) keep their content. Day 1 adds four Era 2 slots to them:
  - **the night call-in show,** where callers report sightings (bosses, Ghost Yachts, strange lights, hauntings), at P1;
  - **the dockside band,** marine traffic and fishermen's talk (fish runs, sea bosses, wrecks, the glowing tide), at P1;
  - **the chop-shop scanner chatter** the GDD names (roaming skins in trunks, hot cars, Strays), heard on a car or base radio with a scanner fitted (a $2k fitting, Gate 63 or 87), at P2;
  - **the classified adverts,** where a relocated store announces it has reopened "under new management" with no address, at P1 (C.13: no new address).
- **Rate.** One lead per station per in-game day, heard if the player is listening when it plays (a car or base radio). The radio's truth is 80% and cannot be raised: callers are callers.
- **The crank radio** (MI-126) picks up the numbers station from a sealed shelter or anywhere high: the coordinates it reads are a P3 lead to one seeded dead drop a week, true, and the code book that reads them is MI-126's find.

### B4. Barbers and salons

One lead per visit. A barber hears about people: where a teacher dances on Thursdays, where the supper club ate last, which store reopened. It costs the service. At trust 3 or more it is P3. A visit also refreshes the player's grooming for the Read (Gate 84), so it is never a chore taken for the lead alone.

### B5. Photographs

- **Found Polaroids** are left at a subject's past stops and in stashes (one in every fourth seeded vessel). Each shows a place at the time it was taken: true at P3 for caches and chains, stale for movers (it shows where the mover was, which points to its route).
- **The player's own camera** (D1) adds any photo to the Lead Book. A photo of a ghost sign in the rain, a chalk mark or a plate is a lead of the player's own, at the rung of what it shows.
- **MI-187's postcards** and **MI-182's darkroom** are photograph sources of their own (E).

### B6. Chop-shop chatter

Chop shops, junkyards and garages hear about vehicles: which trunk a painted rifle rode in, which getaway car's plates were seen, where a Stray runs. One lead per visit, free with business, $500 without. A foreman at trust 3 or more names the carrier's plate, which makes a P3 lead on a mover into a P4 once the player sees the car.

### B7. Loyal workers (C.1)

Each Loyal worker texts one lead a day about the areas they work: the GDD's "your stable becomes your best map of where the rare skins are". Truth 70%, raised by each worker's own trust. A Shook worker gives nothing; a worker the player let go with severance becomes a contact (C.1's rumour contact), at trust 3.

### B8. The city's signs

These are the world's own last step (P4), and they work in Era 1 for grounded finds. Each is an adopted map idea carried here (E1): the hiding grammar (MI-121), the chalk code (MI-122), the benchmarks (MI-123), the fallout signs (MI-126), the ghost signs (MI-127) and the prism lights (MI-147). Learning a sign system is the investment: MI-122's 30 signs are taught three for each favour.

### B9 to B11. Animals, tracks and regulars

- **Animals.** A homing bird caught and released flies straight home 0.6 to 4 km (MI-125). Bats bend round a belfry that holds the vampire bat (MI-025). Gulls circle a sea kill.
- **Tracks and sign** (C.14: "rumours, tracks, sightings on the radio, bait and sonar buoys"). A boss leaves spoor, kills and damage; they stay fresh for one in-game day and point the way it went. A sonar buoy dropped in a reach pings once if a sea boss passes within 300 m in the next in-game day. Bait draws a boss in its range to the bait in 1 to 3 hours of in-game time. Gates 47 to 50 write each boss's tracks.
- **Regulars.** Every relocator has 3 regulars who go to it once a day. Following one home (C.13: "following its regulars home") is P4. A regular who sees they are followed goes elsewhere that day.

### B12. Paid informants

Fixers sell leads by the rung: $1k for P1, $5k for P2, $25k for P3 (priced here, no Gate 4 row; to Gate 92). These sit well under the cap Gate 4 sets on tips (no more than 10% of the target's hourly income): a P3 lead is 13% of one hour of S1 income, paid once. A stranger (trust 0 or 1) is right only half the time, and 1 in 5 of a stranger's false leads is a set-up if the player has a feud running (A3). The Alibi concierges (C.12) are informants at trust 3 from the start for a guest of rank C or above (Gate 5), and their leads never go to a hotel's neutral ground (C.13).

### B13. Henchmen on watch

The player sends a henchman to watch a P3 site for one in-game day (Gate 7's people). If the subject is there, the henchman reports the spot (P4). One in ten is spotted: a mover then moves at once; a person skips that place for a week; a guarded cache's guards beat the henchman (injured for 3 in-game days, Gate 7). A kept bird (MI-125) can carry the henchman's report from outside Brain-Link reach.

### B14 to B16. The web's boards, contacts' tips and Insight

- **The web's boards** (D4) are rumour-grade by Rachel's XD-10: posts are true half the time, and a poster's vouches are the only guide.
- **Contacts' tips.** A contact texts a tip at most once an in-game week, about their own trade, at P2. A contact the player has wronged texts false tips only (a set-up, A3).
- **Insight** (Gate 5 T10, SB-042's set bonus): once an in-game week, a true P2 lead on one subject the player has an open lead on, heard as a radio item at a base.

---

## C. How every system feeds and reads the engine (acceptance 1)

Every "no map markers" system in the register writes its subjects and their tells at its own gate, and reads the engine for how they are found. The owning gate writes the subject's candidates, its tells and its lines. This gate writes the rules that hold for all.

| Register row | System | Subject kind | Sources that carry it | Rules on this side | Owning gate (the other side) |
| --- | --- | --- | --- | --- | --- |
| XG-055 | Tutorial-proof roaming weapon skins | Mover | Chop-shop chatter, scanner, Loyal workers, Polaroids, dockside band (jaws) | Route of 5 to 8 carriers; 3 to 6 days a stop; the carrier's plate or the fish is P4 | 25 (the skins and carriers' list) |
| XG-085 | Relocated stores (C.13) | Relocator | Classifieds (P1), barbers, bar talk, regulars | At least 5 candidate sites; regulars and deliveries are the P4; the footprint map shows only the shell (D3) | 36 (robbery), 4; the map thread places the candidates (XQ-23) |
| XG-086, XG-100, XG-106; XG-013, XG-015, XG-020, XG-030, XG-031 | World bosses (C.14) | Mover (roaming within lairs) | Night call-in, dockside band, bar talk, tracks, buoys, bait, animals | At least 4 candidate lairs; tracks fresh 1 day; words never give the lair | 47 to 50 (each boss sheet names its lairs, tracks and lines) |
| XG-083 | Strays (C.11) | Mover (by night) | Chop-shop chatter, bar talk at car meets, scanner | Each Stray has 4 or more haunts on the expressway and pull-offs; seen is P4 | 61 |
| XG-093 | Legendary weapons (Gate 22) | Chain, contested | Bar talk, informants, Polaroids, the city's signs | 3 to 5 links; once per world; a rival hunter (A6) | 22 (WPN.LEG `rumour_chain`, Gate 10) |
| XG-012 | Ghost Yachts | Mover (at sea) | Dockside band, night call-in | Seen at sea only at night; P4 by sight | 49 |
| XG-002, XG-054 | Hauntings and the Ghost Crushers | Cache (a house) and event | Night call-in, bar talk | Era 2 only; the house is world, the haunting is the lead | 45; 8 |
| XG-010 | Hangar 18-B's saucer | Cache | Informants, the web's boards | Era 2; P3 at most by words | 21; 40 |
| XG-006 | The Floor 13 vault | Cache (heist target) | Informants, henchmen on watch | Heist intel is leads (P3 by words, P4 by casing) | 44 |
| XG-084 | The Alibi Hotels' hidden floor and contacts' chains | Person and cache | Concierges (B12) | The floor's existence is a lead; entry is by rank, never by lead | 46; 5 |
| XG-104, XG-108, XG-113 | Moves learned from street performers | Person | Barbers, bar talk, the city's signs (MI-160's brass steps) | Each performer keeps a schedule; seen is P4; D-81's "just get the move" | 72; 73 |
| (Gate 8 B5) | MI-066's masters | Person | Barbers, informants | As above; the teacher rule (ED-160) | 70; 72 |
| (Gate 7) | The Retired (MI-153) | Person | Bar talk, informants, contacts | Found by habit with no markers (Gate 7) | 7; 89; 46 |
| XG-105 | Exploration finds (skins, costumes, sneakers) | Cache | The city's signs, Polaroids, MI-121's grammar | Vessel contents seeded; vessels fixed | 25; 33; 80; 81; 86 |
| XG-111 | Fishing grounds and runs | Mover (seasonal) | Dockside band, bait shops (as barbers) | Runs move with the season (Gate 90) | 51 |
| XG-087 | Radio as a rumour source | Source | (B3) | This gate writes the four Era 2 slots | 11 (here); 74 (broadcasts) |
| ED-132 (XD-10) | The shadow web store | Source and market | (B14, D4) | Listings, seller reputation and scams are rumour-grade | 92 (prices); 45 (stings); 9 (pending) |

**Rule for every owning gate (spec template field 19, Gate 2).** A spec states, for each thing it hides: its subject kind; its candidates (at least 4; a relocated store 5); the sources that hear it and the highest rung each gives; its tells (the world's P4); its clock. A spec that hides nothing writes "none". Gate 12's integration check reads this field.

---

## D. The phone and the laptop (ED-194; ED-195)

### D1. What the phone is

In Era 2 the survivor carries the phone he had by the end of M-C3-02 (DOC-04 section 15), with the contacts the story gave him. The sandbox adds contacts as he meets people. The phone has these pages and no others:

| Page | What it shows | What it never shows |
| --- | --- | --- |
| **Contacts and calls** | People the survivor has met, each with a photo he took or none. He can call a contact who has answering lines (DOC-04 section 15's rule) | Trust levels, ranks, where anyone is |
| **Messages** | Texts, including contacts' tips (B15) and Loyal workers' leads (B7). A tip is copied into the Lead Book when read | A list of tips by subject |
| **Camera** | The survivor's own photos. Any photo can go into the Lead Book (B5) | Any label the survivor did not write |
| **The footprint map** (C.13) | Each area's Crime Level (Quiet to Militarized) as a shade, and the boarded shells of stores that moved | Where any store went; any subject; any pin |
| **The Read** (SB-033; Gate 5 T7; Gate 77) | The outfit's live Read card | A rank or a score beyond the Read's own axes |
| **The shadow web store** (Era 2; only for an owner of a base of any size, ED-132) | Listings, boards, orders (D4) | Anything a counter sells exclusively (ED-132 item 1) |

**The Ledger is not on the phone** (Gate 5 left this to Gate 11). The Ledger's public pages stay in the Assay Office window and the other places Gate 5 lists, where the world shows standing. A phone page would be a readout list, which Gate 5's no-hand-holding rule and P13 keep out.

### D2. Contacts

- A contact is added by a scene or a meeting: introduced, hired, sold to, bought from, or helped.
- The story's rule holds: nobody who believes the survivor dead can call or be called; reaching them is a scene (DOC-04 section 15).
- A contact the player has wronged (robbed, betrayed in a feud, shorted) stays in the phone and sends only false tips until made right.
- Story contacts keep their story pools. Sandbox lines are written for sandbox contacts only.

### D3. The footprint map

The page is C.13's: one shade per map area for its Crime Level 0 to 4, and a small boarded-shop symbol where a store used to be. It updates when the player next opens it. It is a record of the player's own damage, not a guide: it shows where not to go for easy money, which is C.13's point.

### D4. The shadow web store (XD-10, ED-132): rumour-grade

ED-132 sets the store: Era 2, reached from the phone or a laptop at a base, for base owners only, cash from a stash, delivery to a base, a markup and a wait, contraband the counters never sell, flash auctions, seller reputation and scams. Its prices are Gate 92's. This gate sets what makes it rumour-grade:
- **Listings** are a seller's words and one photo. The engine decides when a listing is placed whether it is genuine, by the seller's record (below). Nothing marks a listing as safe.
- **Seller reputation is vouches:** each completed sale lets the buyer vouch (players vouch for sellers they buy from; NPC buyers vouch at a seeded rate). Vouches can be bought by a seller (1 seller in 10 has bought vouches, and nothing says which).
- **Scam rates by vouches:** 0 to 1 vouch, 30% of orders are scams (the cash goes, nothing comes); 2 to 9, 10%; 10 or more, 3%. A seller with 50 or more vouches has a 1% chance a month of an exit scam: every open order with them is lost.
- **Stings.** Some sellers are police (Gate 45 sets the rate by the buyer's Heat). A sting delivery is raided at the base.
- **The boards** (B14) carry rumours about sellers and goods: true half the time. The player learns which sellers are good the street way: bar talk, Loyal workers and informants can name a seller as genuine (a lead whose subject is the seller).
- **Flash auctions** are announced only by rumour: a lead gives the time (P1 to P2 truth rates apply), and the auction is open for 10 minutes of real time.
- **The laptop** at a base shows the same store with bigger crates for bigger bases (ED-132). It shows nothing the phone does not, beyond that.
- Nothing bought on the web raises store rep (T5) or maker loyalty (T17), and web cash is physical cash from a stash (XC-01), as ED-132 rules.

---

## E. Adopted ideas carried here (C0 g)

Each idea below lands at Gate 11 (Gate 1 section E and Gate 2's addendum). This gate writes each one's place in the engine. The idea's own gates write the rest. The map ledger's agreed critics' fixes are conditions, and are met as stated.

### E1. Map session 5 and the session 5 corrections

| Idea | In the engine | Conditions met | Era 1 (Gate 8 A6) |
| --- | --- | --- | --- |
| **MI-121 The Hiding Grammar** | The P4 rule for every cache: each district hides in its own way (cellars in Old Downtown, towers' cores in the Hood, plant floors in New Downtown, cliffs and stairs in the Cliffs, sand and walls on the Strip and Latin Town, boxes and water at the Docks, signs and girders in Chinatown, rock and tide in Little Okinawa, machines in the Iron Cradle and El Barrio). Vessels are fixed; contents are seeded (A6). Its find rule ("a find is the right to something money then builds") is decided by ED-076 (Gate 4 J10) | MI-184's hidden rooms are registered as MI-121 vessels (session 6 fix) | Open (Gate 8's ruling) |
| **MI-122 The Chalk Code** | A sign source (B8): 30 signs, taught by Deacon Abernathy three for each favour. "A box with an X" is a P4 on a cache; "a spiral" (something big seen here) is a P3 on a boss from Day 1 | The teacher's camp is the map's | Open: the marks and the grounded caches; the spiral is Day 1 |
| **MI-123 The Benchmarks** | A navigation aid: the paper sheets let the player turn MI-127's 1904 addresses into today's doors | — | Open (Gate 8) |
| **MI-125 Homing** | An animal source (B9): a released bird flies home to its loft (P4). Kept birds carry a henchman's report (B13) or plant one false rumour a week about the player in a rival's bar (A3) | Rookwood's crows untouched | Open: following birds; the messenger use is Day 1 |
| **MI-126 The Yellow Signs** | A sign source (B8) and the crank radio's numbers station (B3), with declined MI-188's pad and drops folded in | 40 sealed shelters fixed on the map, only contents seeded; the depot squared with Atom-Ville by the map | Open: the signs and shelters; the Geiger counter's clicks near Era 2 things are Day 1 |
| **MI-127 The Ghost Signs** | A sign source read only when the wall is wet; the 1904 address is a P3 that MI-123's sheet or MI-141's directory turns into a door | Lands at Gates 11, 77 and 25 (Gate 2's correction) | Open: the signs and the walled-up grounded stock |
| **MI-147 The Prism Lights** | A sign source: violet dots underfoot are the P3 tell for the buried street; its shops are caches | Clear of FG-67, FG-51, FG-116, MI-014 and MI-054 | Open (world, explorable) |
| **MI-157 The Widow Light** | A chain of 8 lens panels, each a cache with its own trail (a chandelier, a teahouse ceiling, a back-bar, a bank lobby, the Breakers' scrap, the Pledge House, the Backlot's prop store, the seabed). Relit, the beam is the player's mark on the city | Whether it is MI-066's dark light or renamed is the map thread's call (session 5 fix) | Open for the grounded panels; the seabed panel needs diving gear the story allows or waits for Day 1 |
| **MI-199 The Summit Registers** | Caches at the city's extremes; signing is Gate 5 H's exception | The trench register needs an Era 2 sub and stays clear of the Good Standing's wreck | Open, as Gate 8 rules; the deepest is Day 1 |

### E2. Map session 6: the class rule, idea by idea (Gate 8 A6)

Gate 8 asks this gate to apply A6's class rule to each session 6 idea. The four tests are: (1) grounded; (2) found, taken and kept only, with anything needing a sandbox system waiting for Day 1; (3) few words; (4) no story ground. Every idea passed test 1 in the map's own era line ("Both", grounded) and test 4 in its canon check. Tests 2 and 3 decide what opens.

Rachel's ruling binds every event here: "no one time events". Each recurs on the world clock, and Gate 90 sets the interval.

| Idea | Kind, and how it is found | Era 1 under the class rule | From Day 1 | Conditions met | Further gate |
| --- | --- | --- | --- | --- | --- |
| MI-161 The Totality | Event; its caches show only in the eclipse's dark, by a cause only the eclipse makes (session 6 fix: no phosphor or photocell that every dusk would show). Found by being out in it | Open: the caches (Gate 8 names them) | Reseeded caches each recurrence | Eclipse-only cause | 90 |
| MI-162 Starfall | Event; a fall is triangulated from sightings (two sight lines from high points; from Day 1 also the night call-in show) | Open: meteorites and the capsule (Gate 8) | Meteorite iron's stats (Gate 22) | Falls from sporadic fireballs, not showers | 22; 90 |
| MI-163 The Sun Slot | Event and chain; the beam at equinox dawn shows the door | Open | — | — | 11 alone |
| MI-164 The One Snow | Event; footprints and bare patches are tells for hidden walkers and heated rooms (caches and persons) | Open: the tells and grounded rooms | Rooms holding Era 2 finds | Recurs | 90 |
| MI-165 The Dust Wall | Event; uncovered wrecks and graves are caches; dry-lightning glass is a find | Open | Glass sculptures as collectables (Gate 83) | — | 83 |
| MI-166 The Fata Morgana | Event; a dawn mirage after a cold night shows a place no road shows (a P2 lead from the world) | Open | — | A dawn mirage after a cold night (the inversion fix) | 11 alone |
| MI-167 The Burning Water | Event; the glowing tide shows the smugglers' sunken lines (caches) | Open: seeing the lines; grounded goods on them | Using the lines in smuggling (Gate 41) | — | 41 |
| MI-168 The Bore | Event; riding it end to end | Open: watching; riding is a boast with no system | Riding as an activity (Gate 75) | A shallow, funnelled reach, for the map's Gate 6 to square with B6 item 2 | 75 |
| MI-169 The Drowned Town | Event (drought) or the player opening the sluice; the town's houses are caches | Open: walking it when it is up; opening the sluice is a world act | — | — | 90 |
| MI-171 The Broken Arrow | Chain to the crash site in the mountains; the coreless casing is MD-13's | Open: finding the wreck; the casing is found and kept, inert | Its use (Gates 44; 18), pending Rachel | MD-13 (casing in) | 44; 18 |
| MI-172 The Missing Masters | Chain, contested (A6); empty frames are tells | Open: found and kept (Gate 8) | Returning a work for the brass plate | Year, count and police disguise changed so it does not copy a real theft (the map's text) | 44; 83; 87 |
| MI-173 The Bone Beds | Cache, uncovered by storms (an event) | Open: digging out is a world act | Preparing and standing it in a lobby (Gate 53; 87) | — | 53; 87 |
| MI-174 The Lost Lode | Chain: cairns, mule shoes, the assay slip | Open: finding the mine | Staking and working the claim (Gate 4; 89) | The panning rule reversed (gold below the lode, none above); a worked claim is Era 2 | 4; 89 |
| MI-175 The Getaway Cars | Caches, contested; walled up where they stopped | Open: found and kept, carrying wanted plates (Gate 8) | The unspent shares' laundering; certification (Gates 40; 63) | — | 40; 63 |
| MI-176 The Inked Hide | Chain, contested; three collections | Open: the trail | The map read to its end | The Peninsula Club is in New Downtown (FG-45) | 83 |
| MI-177 The Hangman's Faces | Caches; the diary's extra mask is the chain's end | Open | Collections | — | 83; 87 |
| MI-178 The Occupants | Persons; each does one thing nobody else can | Open: meeting them in few words | Their services (Gate 7) | The welder cuts no seal (DOS-02); the bridge is not FG-31's drawbridge | 7 |
| MI-179 The Last Train | Event (monthly) and relocator; the halt is found by timetable scraps | Open: finding the halt and watching the train | The game and the auction (Gates 42; 83) | — | 42; 83 |
| MI-180 The Unlicensed Table | Relocator (weekly); what is heard at the table is a source (bar talk at trust 5) | **Day 1**: it is a rumour source, and the sandbox writes no Era 1 rumour | All of it | — | 86 |
| MI-181 The Seconds | Relocator (grounds); Gate 8's ruling stands | Open as Gate 8 rules; fighting is Era 2 | Fighting, the roll of honour | — | 70; 13; 15; 27 |
| MI-182 The Watcher | Photographs of the player appear where they have been; the darkroom is a photograph source | **Day 1**: it needs the engine to react to the player | All of it | No photograph of the lead is shown in public while the lead is sworn dead (spine section 3); Day 1 is after the story, so the condition holds by era | 45 |
| MI-184 Count the Windows | Caches: rooms nobody admits to | Open | — | Its rooms are MI-121 vessels | 37 |
| MI-185 The Follies | Chain: nine follies spell a riddle | Open | — | — | 11 alone |
| MI-186 The Orrery | Chain: the projector set to the right date throws a star map matching the city's lights | Open | — | — | 11 alone |
| MI-187 The Postcards | Photograph source: stand where the photographer stood | Open | — | — | 11 alone |
| MI-189 The Listening Places | A source: eavesdrop from afar | Open as places; in Era 1 they carry only the story's own ambient pools | Leads heard through them | The Peninsula Club is in New Downtown (FG-45) | 44 |
| MI-190 The Lost River | A route: paddle it from the mountains to the bay | Open | — | Clear of FG-67, FG-116 and MI-147 | 75 |
| MI-191 The Ore Line | A world act: restart the ropeway | Open: restarting and riding | Smuggling and escape uses (Gates 41; 45) | — | 41; 45; 75 |
| MI-192 The Blackout Switches | Caches: the switches, found | Open: finding them | **Throwing one is Day 1**: it is a crime tool against police and the story owns Era 1's police | The seals' proof-of-life lamps stay lit | 44; 45 |
| MI-194 The Black Envelopes | Caches in hotel walls | Open: finding and keeping | The favours each envelope owns (Gates 39; 42) | A favour never changes a story mission | 39; 42 |
| MI-195 The Hum | Chain; the reward is knowing | Open | — | — | 11 alone |
| MI-197 The Statue | Chain: the proof trail, with real steps | Open: the trail and the proof | What the city does with it | The trail has real steps | 11 alone |
| MI-199 The Summit Registers | (E1) | | | | 5; 53 |

**No idea fails a test outright.** Two (MI-180 and MI-182) open only on Day 1, because test 2 or 3 bars their Era 1 part. One part of MI-192 waits for Day 1.

**XQ-46 (to the story thread).** The world-clock events (MI-161, MI-162, MI-164 to MI-169) may fall in Era 1 free roam, because Gate 8 A6 opens their grounded finds in Era 1. The story owns Era 1's calendar and weather. **Working assumption (ED-197):** they fall in free roam only, never during a mission, a sequence or a story call, and never on a date the story names; Gate 90 places them. The story thread may veto.

---

## F. Depth (program R-4) for the engine

- **(a) Minute one.** On Day 1 a player walks into a bar and hears, unprompted, that "somebody's been riding round with a gold-plated shotgun in his trunk, out by the Docks". The player has a lead in the Lead Book. No marker appears. They can go to the Docks and look at trunks, or ask the bartender.
- **(b) Hour ten.** The player has met a dozen contacts and learned whose leads hold. They wait for two leads to agree before driving across the city, they fit a scanner to the car, they know a Hood find is in a tower's core and a Docks find is under water. They have chased stale leads and learned to read which way a mover went.
- **(c) Hour fifty.** Mastery is a network: three bartenders and a chop-shop foreman at trust 5, Loyal workers texting from four areas, henchmen on watch at the sites that matter, kept birds carrying reports. The best players read a district on sight, plant false leads for rivals, and beat contested hunts by days. They also read the web: which sellers are real, which boards lie. What separates them is judgement about truth, not a list.
- **(d) Customization.** Which sources to cultivate; where to send henchmen; which leads to chase; a base's cork board and radio fittings; the paper map's pencil marks; what to tell rivals.
- **(e) Stakes.** Time lost on false and stale leads; ambushes from set-ups (1 false lead in 5 from a wronged party); a contested prize taken to a rival's headquarters, where it has to be taken back by force; henchmen spotted and hurt; cash lost to web scams and stings.
- **(f) Money.** Paid leads ($1k to $25k), drinks and tips, services at barbers, a scanner ($2k), bait and buoys, henchmen's wages, goodwill bought back ($5k). It pays in finds: the engine is how the Find route (C.8) earns.
- **(g) Links.** Section J.
- **(h) Era 1.** A9: the world's signs and grounded finds work; the spoken sources are the story's own.

---

## G. Numbers (C0 d)

- **One in-game day is one hour of play** (ED-069). Every "per day" here is per hour of play.
- **Paid leads** ($1k, $5k, $25k by rung) have no Gate 4 row. They are set here and passed to Gate 92. Against Gate 4's S1 income of $192.5k an hour, a P3 lead is 13% of an hour, paid once, and it can lead to a find worth more; at S4 ($9.6M an hour) it is pocket money, which is right for a rumour.
- **The tips cap.** Gate 4 J (costs handed to later gates) caps tips, protection and tribute at 10% of the target's hourly income. A bartender's $200 tip and a fixer's fee are prices for a service, not a levy on a target, so the cap does not bind them; they sit far below it in any case.
- **Fittings and services** ($20 paper map, $40 to $400 at a barber, $2k scanner) are new, set here, to Gate 92, and sit inside Gate 4's petty spending.
- **Web store prices** are Gate 92's (ED-132). The scam rates (D4) are rates, not prices.

---

## H. Canon, era, names and limits

- **(b) Canon.** The phone follows DOC-04 section 15 (who can call whom). The story's radio and street pools keep their content; this gate adds Era 2 slots and lines only. No subject is placed on a seal site, Stein Island, the Supermax, or a story place the story program has fenced off, and no false lead points there (A3). MI-181 stands as Gate 8 rules it.
- **(c) Era.** A9 and E2. Nothing above the line has a lead in Era 1.
- **(e) Names.** New working names, each descriptive under Gate 3 A2: the Lead Book, the night call-in show, the dockside band, the chop-shop scanner chatter, the classified adverts, the boards, vouches. Deacon Abernathy is the map's (MI-122). No real station, show, app or website is named.
- **(f) R-8.** No subject, lead, set-up or rival involves a minor. No Troop 66 scout appears in any source or rival crew (XQ-11).
- **(k) Troop 66.** The engine holds no subject for the troop's arsenal (XG-036): nothing of it can be found or bought.

---

## I. Decisions, questions and ideas

| ED | Call | Why |
| --- | --- | --- |
| ED-191 | One engine: six subject kinds; leads with a rung (P1 district to P4 the spot), a truth state, a source and a day; words never give P4; two agreeing leads from different families climb a rung up to P3; clocks on the world clock; the never-a-marker list (A7) | The roadmap's deliverable; P7; C.14's no-markers rule extended to every hidden thing |
| ED-192 | Truth is decided when a lead is given, by source rates (B1); trust 0 to 5 per contact, +5 points a level to a ceiling; false leads name real places of the right kind; set-ups 1 in 5 from a wronged party | Reliability with rules and numbers (acceptance 3) |
| ED-193 | The per-save seed sets contents, routes, sites, lairs, schedules, false places and open codes; never places, grammar or sources; every seeded choice among 4 or more candidates (5 for a relocated store, the working figure for XQ-23); contested subjects with a 20-day rival who takes the prize to a headquarters | The GDD's per-save seed, applied to all; acceptance 2 |
| ED-194 | Leads live in a paper Lead Book, not on the phone. The phone's pages are contacts, messages, camera, the footprint map, the Read and the web store. The Ledger is not on the phone | Gate 5 F item 5 left the Ledger to this gate; no readout lists (P13) |
| ED-195 | The web store is rumour-grade: listings and boards true by seller record; vouches (some bought); scam rates 30%, 10% and 3% by vouches; exit scams; stings by Gate 45; flash auctions announced only by rumour | XD-10's "seller reputation and scams" made concrete |
| ED-196 | Radio gains four Era 2 slots (night call-in, dockside band, scanner chatter, classifieds), 80% true; the crank radio's numbers station (MI-126, with MI-188's pad folded in) | GDD p13's "chop-shop radio chatter, dockside rumors"; C.13's "overheard radio"; XG-087 |
| ED-197 | Session 6's class rule rulings (E2); world-clock events may fall in Era 1 free roam, never in a mission, a sequence, a call or on a story date (XQ-46's working assumption) | Gate 8 A6 hands the rulings here and already opens those events' finds |
| ED-198 | Paid leads $1k, $5k and $25k by rung; drinks, tips, services, the scanner, the paper map; to Gate 92 | No Gate 4 row; well under any cap |
| ED-199 | In Era 1 the spoken sources play only the story's pools; the world's signs and the Lead Book work for grounded finds only | Gate 8 A2: the sandbox writes no Era 1 rumour |

- **Questions:**

| XQ | Question | Who answers | Working assumption |
| --- | --- | --- | --- |
| XQ-46 | May the world-clock natural events (MI-161's eclipse, MI-162's falls, MI-164's snow, MI-165's dust storm, MI-166's mirage, MI-167's glowing tide, MI-168's bore, MI-169's drought) fall in Era 1 free roam, since Gate 8 A6 opens their grounded finds in Era 1? | Story thread | Yes, in free roam only: never during a mission, a sequence or a story call, and never on a date the story names. Gate 90 places them (ED-197) |
- **Conflicts:** none new. XQ-23's candidate-site count stays with the map thread; 5 is a working figure for the guide test only.
- **Ideas (C0 g):** E1 and E2 carry every idea Gate 1 section E and Gate 2's addendum land here: MI-121, MI-122, MI-123, MI-125, MI-126, MI-127, MI-147, MI-157, MI-199, and the 33 adopted session 6 ideas (MI-161 to MI-169, MI-171 to MI-182, MI-184 to MI-187, MI-189 to MI-192, MI-194, MI-195, MI-197, MI-199). Declined MI-188 is folded into MI-126 as its critics asked.
- **Proposals (C0 h):** XQ-46 waits on the story thread; MI-157's identity waits on the map thread; MI-171's casing use waits on Rachel (MD-13 is the map's decision). Each is marked as waiting where it appears.

---

## J. Links (R-4 g)

| Gate | The rule on this side | The other side |
| --- | --- | --- |
| 2 | Field 19 is filled by naming a subject kind, candidates, sources, tells and a clock (C) | Every spec |
| 5 | The phone shows no rank; the Ledger stays off the phone; Insight's weekly lead (B16) | T7, T10, T15 |
| 7 | Henchmen on watch (B13); the Retired found by habit | Henchmen's wages and injuries |
| 8 | A9 and E2 apply A2 and A6 | The era line |
| 12 | Reads field 19 in every Phase 1 spec | Integration |
| 22 | Legendary chains are contested subjects (A6) | WPN.LEG rows and `rumour_chain` (Gate 10) |
| 25 | Roaming skins' route rules (A5) | The skins and the carriers' list |
| 36 | Relocation's sites and regulars (A5, B11) | Robbery, and the shell left behind |
| 40, 63 | Chop-shop chatter (B6); the scanner fitting | Garages and fittings |
| 42 | Loyal workers' leads (B7) | The workers |
| 44 | Heist intel as leads (C) | Heists |
| 45 | Set-ups, stings and the Watcher | Police and escalation |
| 46 | Concierges as informants (B12) | The Alibi Hotels |
| 47 to 50 | Tracks, buoys, bait, the night call-in (B9 to B10); at least 4 lairs | Boss sheets |
| 61 | Strays' haunts (C) | The rival roster |
| 70, 72, 73 | Teachers as persons with schedules | The teachers |
| 74 | The four radio slots are rumour items, not broadcasts | Broadcast moments |
| 87 | The cork board and base radio fittings | Bases |
| 90 | Events' intervals and the drought, snow and eclipse dates (ED-197) | The world clock |
| 92 | Paid leads and fittings; the web store's prices | The spreadsheet |
| 93 | The seed's candidates are the map's places | Map sync |
| 9 (pending) | No rule here rests on it. Whether leads can be shared between players, and whose seed rules a hosted world, are the multiplayer gate's to set | Multiplayer |

---

## K. Record (author's self-check against the acceptance)

1. **Every "no map markers" system in the register uses the engine.** C lists each one with its subject kind, sources, rules and owning gate, and binds every spec through field 19.
2. **The engine is anti-guide.** A6: the per-save seed sets every subject's place among at least 4 candidates, so a guide's answer holds at most 1 time in 4 per subject, and words never give the last step (A2).
3. **Each source has rules and numbers.** B1's table and B2 to B16: rung, truth, rate and cost for each.
4. **XD-10.** D4: listings, seller reputation and scams are rumour-grade, reached through the phone or laptop.
5. **The phone.** D1: its pages, including C.13's footprint map; the Ledger decision.
6. **C0.** (a) F; (b), (c), (e), (f), (k) H; (d) G; (g) E and I; (h) I; (i) every gate cited has passed, and Gate 9 is cited as pending only; (j) no competition here; (l) nothing is a chore: barbers also groom (B4), and no source asks the player to repeat a task for its own sake.
