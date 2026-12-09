# Gate 11: The information rule: rumours, no markers, the phone (version 5)

This is the deliverable of roadmap Gate 11 (`../01_roadmap.md` version 8). It needs Gates 2 and 5, which have both passed. It sets the one rumour engine for everything the game keeps off the map, the sources that feed it, how every system feeds and reads it, and what the phone shows.

Every call made in Rachel's place is logged as ED-191 to ED-199 (several amended in versions 2 to 5), ED-215 to ED-218 and ED-219 to ED-221, and stands until she vetoes it (XD-03). One question goes to the story thread (XQ-46) and one to the map thread (XQ-47; XQ-23 is updated), each with a working assumption that binds until it answers.

**Version 5** is rebuilt from the research team's diagnosis (escalation XE-04, `reviews/gate-11/research/diagnosis.md`), after attempt 4 failed (section L4). Every round since attempt 2 had found the same kind of fault: something a lead or a source did depended on the subject's true place by a path the design never declared, and each version closed only the channel last named. Version 5 changes the generator instead: every output about a subject reads only its **live set** (the places it could be, as far as everything public in this world tells, with the seed's own odds) and an independent truth draw; a false lead is drawn from the live set with exactly those odds (A3), so for a player who holds every fixed fact and every free tell, a lead is true at its source's rate wherever it points (A6). Section A11 lists every output and what it may depend on. A legend can be taken only by NPCs (A6), and the criteria challenger's readings of the criteria are logged for Rachel's veto (ED-220, ED-221).

**Version 4** fixed attempt 3's required finding (section L3): every subject has a **false-lead pool**, the places it could be as far as anything public tells (its own candidates; the Pylon Line's corridor for roaming skins; the ground an adopted idea fixes for A10's subjects), and a false lead names a place from that pool inside its source's hearing. So a guide's full candidate list, or a subject's public lore, cannot sort true leads from false: a lead naming any place on the list is true at its source's own rate (A3, A6). A source speaks of a subject only where its hearing holds at least 3 of the subject's pool places; paid leads look the same whether a subject is there or not (B12); and the eleven minor findings are fixed, among them MI-197's proof trail written out step by step (A10) and the seams Gate 9 left (J; ED-218).

**Version 3** fixed attempt 2's two required findings (section L): a false lead now points inside what its source can hear, so where a lead points never tells its truth, and a paid lead's sale proves nothing (A3, B12); and no free tell can narrow a seeded choice below 4 candidates, so a robbed store's arrow leaves 4 sites in its district, and henchmen watch only sites a lead names (A6, B13).

**Version 2** fixed attempt 1's seven required findings (section L): MI-046's Pylon Line and Chop Radio's photo wall are carried (B17); subjects whose place or clock an adopted idea or a passed gate fixes keep it (A10); caches refill on the world clock (A1, A5); chain links are seeded and the guide test is counted in visits (A6); henchmen report presence and a tell, never the spot, and paid leads have a subject rule and a cap (B12, B13); "instant photos" replaces a trademark; MI-127's walled-up stock stays an Era 2 find (E1).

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
- Gate 9 (version 6, passed 9 December): A2's table of what is saved with the character and with the world ("The city's state: C.13's crime footprint, boss spawns and their clocks").
- GDD v2.12: footer page 10 (the Poacher's Butcher Shop's "zero map markers") and page 13 (Tutorial-Proof roaming skins, "bound to a per-save randomized seed and live migration clock", tracked "strictly" through chop-shop radio chatter, dockside rumours and photos).
- DOC-04 revision 230: section 3's pools (TX-07 to TX-11 for radio, television, texts and street talk) and section 15 (phone, contacts and messages).
- The map idea ledger: sessions 5 and 6 in full for every idea landed here, with the critics' agreed fixes; and, for version 2, MI-024 (the fog bank), MI-025 (the belfry), MI-046 (the Pylon Line), MI-052 (the Back Nine), MI-053 (the Sump), MI-066 (the masters), MI-080 (the GPS shadows) and the declined session 6 ideas; and, for version 4, MI-024's Maelstrom and its printed tide table, MI-127's critics' fix on MI-123's sheet, MI-141 (the old city directory), MI-179 (the Last Train), MI-195 (the Hum) and MI-197 (the Statue) with their critics' fixes.
- The map program's MD-09 ("no one time events": every map event, find or appearance recurs on the world clock) and map Gate 1's C.14 row ("Two or more candidate lairs per boss").

Gate 9 (multiplayer) passed on 9 December (version 6), and Gate 10 (the item database) passed the same day. Nothing here contradicts Gate 9; where Gate 9 is silent on leads, J rules it (ED-218).

---

## A. The engine

### A1. What the engine tracks: subjects (ED-191)

A **subject** is anything the game hides: one thing with a true location the player has to work out. Every owning gate registers its subjects with the engine. There are six kinds:

| Kind | What it is | Examples | How it changes |
| --- | --- | --- | --- |
| **Cache** | A find in a fixed vessel | MI-121's vessels and their contents; MI-126's sealed shelters; MI-147's buried shops; MI-172's paintings | The vessel never moves. Its contents **refill on the world clock** (A5, the cache clock): an emptied vessel stays empty until the season turns, and its district refills another vessel (MI-121; MD-09; Gate 4 J10) |
| **Mover** | Something on a route | Roaming skins (XG-055); roaming bosses (C.14); Strays (C.11) | Moves on the migration clock (A5) |
| **Relocator** | Something that moves when hit or on a rota | Robbed stores (C.13); MI-180's supper club; MI-181's duelling grounds | Moves to a new seeded site on its trigger |
| **Person** | Someone with habits | Street dancers and skaters who teach (XG-104, XG-108); MI-066's masters; the Retired (MI-153); MI-178's Occupants | Keeps a schedule (where, when, in what weather) |
| **Event** | Something on the world clock | MI-161's eclipse; MI-162's falls; MI-164's snow; MI-167's glowing tide; MI-168's bore; MI-179's train; the Ghost Yachts in MI-024's fog bank | Recurs on the world clock (Rachel, 7 December: "no one time events"; map MD-09) |
| **Chain** | A trail of clues, each pointing to the next | Legendary weapons' rumour chains (Gate 22); MI-176's hide; MI-185's follies; MI-197's proof trail | Each link is a subject of its own, at a seeded site (A6) unless an adopted idea fixes it (A10) |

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

**Words never give P4.** No person, broadcast, text or listing names the spot. The last step is always the world's own: reading a district's hiding grammar (MI-121), a chalk mark (MI-122), fresh tracks (C.14), a bird going home (MI-125), a car read at the site, a person seen at their habit. This is what makes the engine anti-guide at the last step, and it keeps P7: the player finds the thing, the game never points to it.

**Climbing the ladder.** A lead's rung rises in two ways, and agreement makes it sure:
1. **A better source.** Sources differ in the highest rung they can give (B, table).
2. **Agreement confirms; it does not climb (a2 M-6).** Two leads on the same subject that name the same place at the same rung, from two **different** source families (B's "family" column), prove the place: the later of the two is always true (A3), so the subject is there, or was on the later lead's day (a mover may have reached it since the earlier lead, which is then judged on its own day, A3). The survivor writes them together and marks them "confirmed". A false lead never names a place that an open lead on the same subject from another family names (A3), so agreement across families is proof: it is one of the declared channels (A11). **Within one family it proves nothing:** street talk echoes itself, so every later lead from one family on one subject at one stop repeats the family's first lead there, place and truth alike (A3; a4 M-2), and buying or asking again cannot be averaged. That is what the family rule is for. Agreement tells the player a lead is true without going; it does not give a finer rung.
3. **Going there** (the second way to climb). At the place a P2 or P3 lead names, the world shows the next step: a witness who points (a few words, rung +1), a tell the grammar explains, a track.

### A3. Truth (ED-192)

Every lead is decided true or false when it is given, by its source's **truth rate** (B). A false lead names a real place of the right kind for the subject (a real warehouse, a real cellar), so it cannot be told from a true one by its wording. A false lead never points to a story place, a seal site or anywhere R-8 bars.

**The live set (XE-04; ED-219, amending ED-192).** For each subject the engine keeps a **live set**: the places it could be, as far as everything public in this world tells now. It is the subject's candidates (its owning gate writes them as a tree of district, area and site under field 19, C), cut by what its adopted idea fixes (A10) and by **every free tell standing in the world** (a moved store's chalk arrow, the footprint map's shell, a boss's spoor seen from the road, a chain link's clue). It is the same for every player in that world, and it does not depend on what any one player has seen or heard. Each place in it carries a **weight**: the seed's own odds that the subject is there. For an even seeded pick each candidate site weighs the same, and a district or an area weighs the candidate sites it holds; where a gate seeds unevenly, it writes the odds.

**One path to the truth.** Every lead is made from two things only: the subject's live set and an independent truth draw at the source's rate (B1, trust, hostility).
- **A true lead** names the subject's true place at its rung.
- **A false lead** names another place of the live set at that rung, drawn with the live set's own weights by **the wheel**: for each lead the seed lays the live set's places round a wheel in a fresh order, each with a slice the size of its weight, picks a point evenly inside the true place's slice, and the false lead names the place directly opposite that point. No slice is more than half the wheel (below), so the opposite point never lands in the true place; and since the point is spread over the true slice and the order is fresh, false leads name each place exactly as often as the subject could be there. With equal weights this is an even draw among the other places.
- **Which rungs can be spoken.** A source speaks of a subject at a rung only where the live set holds **at least 3 places at that rung and none carries more than half the weight**. Otherwise it speaks one rung finer where that rung qualifies, or not of that subject at all. So: no source gives a P1 on a moved store (its arrow leaves one district), and a P2 only where that district's candidate sites lie in at least 3 areas with none holding more than half (field 19); the Wolfman's dens all lie in the private forest, so his leads are P3s among his dens; a skin's leads name stops along the Pylon Line's corridor.
- **The hearing chooses subjects, not places.** A source speaks of subjects whose **live set** reaches its hearing (B1), never by where a subject really is. Its lead, true or false, may name any place of the live set, inside the hearing or across the city ("it left the Docks on Tuesday"). So whether a source speaks, about which subject, and what it names never tell presence. A source with no subject of the asked kind whose live set reaches its hearing says so ("Nothing like that round here"), which only repeats what a guide could say (a4 M-1).
- **Chains.** A source speaks of a chain's next link only once the Lead Book holds the clue that names its area, so a lead never gives away a clue the player has not found (outside report, section 4).
- **Agreement, a declared channel (a3 M-8).** A false lead never names a place that an open lead on the same subject from another family names, stale leads included, so when two leads from different families name the same place, the later one is true on its own day. The wheel is then drawn over the live set less those places, reweighted (where the true place is among them, the false place is drawn straight from the reweighted odds). Before the truth draw, if removing those places leaves fewer than 3 places at the rung or any place over half the weight, the source speaks of another subject that day; that check reads only the live set and the open leads, never the true place. Agreement is the one declared channel that moves the odds of the places other families have not named.
- **Within one family** every later lead on one subject at one stop repeats the family's first lead there, place and truth alike (A2).

The only ways to beat a source's rate are the **declared channels** that A11 lists: agreement across families, trust, Insight, Chop Radio's wall, henchmen on watch, the player's own searches and the world's last-step tells, and the gifts adopted ideas give (A10). Anything else that lets a lead's place, a source's silence or a sale tell the truth is a fault in the build, and A11's table is how Gate 92's simulation tests for it.

**Where false leads come from.** Honest mistakes (most of them), planted rumours (a rival crew covering its own hunt, A6; MI-125's kept bird, E1), scams (paid informants and web sellers with no record, B12 and D4), and set-ups.

**Set-ups: one rule (ED-192, amended in version 2; a1 M-9).** A source is **hostile** while the player has wronged it: a contact the player has robbed, shorted or betrayed (D2), or a stranger tied to a gang the player has an open feud with (C.4). **Made right** means the player pays back the wrong (returns what was taken, or pays its Gate 4 value) and does the contact one favour, or the feud ends; hostility then ends and the contact's trust is 1 (a2 M-7). A hostile source's truth rate is **50%** whatever its trust, until it is made right, and **1 in 5 of its false leads is a set-up**: an ambush waits at the place it names. A hostile source still gives true leads half the time, so its tips cannot be used as a list of where not to look.

**Trust (a1 M-7).** Every named contact (a bartender, a barber, a chop-shop foreman, an informant, a Loyal worker) has a trust level from 0 to 5. B1's base truth rate is the rate at **trust 0**; each level adds 5 points, up to the source's ceiling, so a contact at trust 5 reaches base + 25 (a paid informant's 65% becomes 90%). A **stranger** (a source the player has not yet dealt with) is not yet a contact: their truth is 50% for paid informants (B12) and the base rate for everyone else. After the first dealing the stranger becomes a contact at **trust 1**. Trust rises by 1 each time a lead from that contact **proves true** (to 5), and falls by 2 each time one **proves false** (to 0). A contact at 0 gives nothing until the player buys their goodwill back (a favour or $5k), which restores **trust 1**.

**When a lead proves true or false.** The player reaches the place a lead names (the district for P1, the area for P2, the site for P3). A henchman's report (B13) counts as reaching the place. It **proves true** if the subject is there, or if the world shows its trail from the lead's day (a stale lead was true when given, so it counts as true). It **proves false** if the subject was never there: no trail, no tell. A P1 or P2 lead whose place the player has walked without finding the subject stays open until a later P3 or P4 on the same subject settles it, then it is marked true or false in the Lead Book. The record is the survivor's own (A8). Nothing shows a contact's trust as a number: the player reads it in the Lead Book's own record of hits and busts (A8), and in the contact's manner (a bartender at 5 leans in; at 0 he wipes the same glass).

**Stale leads.** A lead on a mover or relocator goes stale when its subject moves. Nothing marks it stale. The player finds out at the place: an empty bay with fresh oil, a boarded shop with MI-122's chalk arrow on it (E1), tracks a day old. A stale lead is still worth something: the place shows which way the subject went (a P1 lead to its next stop), because the world keeps the trail. For trust it counts as true (above).

### A4. What the player does with a lead

The engine never sets a route, a waypoint, a distance or a glow. It gives the player:
- **Words,** spoken or written, in the voice of whoever said them.
- **Pictures,** where the source is a photograph (B5).
- **The world's tells,** which exist whether or not the player has a lead.

The player decides which leads to chase, in what order, and with whom. A lead does not expire on a timer: only the subject's own clock moves it (A5).

### A5. Clocks (ED-191)

All clocks run on the world clock, where one in-game day is one hour of play (Gate 4, ED-069). Where an adopted idea or a passed gate fixes a subject's clock, that clock rules (A10).
- **Caches (the cache clock; MI-121; MD-09; Gate 4 J10; a1 R-3).** The seed fills **about one vessel in four** in each district. An emptied vessel stays empty until the season turns (placeholder: one real-time month; Gate 90 owns the interval), and its district then refills **another** vessel, chosen by the seed among at least 4 of that district's empty vessels of the right grammar. Nothing marks a refill: a vessel's own tell (its prism, cornerstone date, rust bloom) stands whether the vessel is full or empty, as MI-121 gives every vessel one, so the tell says "a vessel is here", never "something is in it". MI-122's chalk X is the one exception: it marks a filled cache, by design, and is wiped when the cache is emptied (a2 M-5); the seed chalks an X on **1 filled cache in 4** in each district, re-chalked at each refill, so the X is a gift, not a list (A10; a3 M-10). The same clock runs for MI-126's sealed shelters (contents only; the 40 shelters stay fixed), MI-147's buried shops (their stock), MI-172's paintings (a recovered work is replaced next season by another work of the same collection going missing, on a new chain), MI-199's registers (a new page each season, so each summit can be signed again, for the name on the page only: Gate 5 T10 counts each register once) and every other cache an owning gate registers, unless its own idea or gate gives another clock (A10).
- **Movers.** Each mover has a seeded route of 5 to 8 stops (carriers, lairs, haunts). It stays at a stop for 3 to 6 in-game days, then moves to the next. A roaming skin's stops are its carriers: gang car trunks, a migrating marlin's or the Megalodon's jaws, a Copper Tweaker on the run, a Traveling Circus wagon, an MIS-captured alien van (GDD p13), and **every route keeps to MI-046's Pylon Line** (B17): each stop is a Tweaker camp under one of the line's pylons or a carrier within 500 m of the line, and the sea carriers take a skin on at the line's harbour substation. The seed picks the stops within that corridor. A boss whose lair no adopted idea fixes roams within its lair range for 2 to 4 days, then shifts lair (Gates 47 to 50 set the ranges); a boss whose lair or clock an idea fixes keeps them (A10). A **Stray** (C.11) has the same 5 to 8 haunts on the expressway and its pull-offs, and appears at one only under its C.11 condition (rain, a full moon, the car class the player drives, a highway at an hour; Gate 61 gives each Stray one).
- **Relocators (a2 R-2).** A robbed store reopens the next in-game day: the seed first picks its next **district** (among at least 3 the store can move to, never the one it left), then its **site** among at least 4 candidate sites inside that district, chosen evenly, a site it used before as likely as any other, so memory of where it reopened before tells nothing (C.13: a next site the player cannot predict; a3 M-2 removed version 3's last-two-sites exclusion, which could leave 3). MI-122's arrow on the shell names the district only, so it leaves at least 4 sites. A rota venue (MI-180's supper club) moves every in-game week (7 hours of play). Duelling grounds (MI-181) change with each duel.
- **Persons.** Each person keeps a seeded weekly schedule of 2 to 4 places by time of day and weather. Some appear only in rain, at night, or at a tide. Where the places are fixed (MI-061's 24 pitches, each with its rain pitch; Gate 8 B5's teachers at posts the map sites), the seed picks only who works which place on which shift (A10).
- **Events.** Each event recurs on the world clock at a seeded interval Gate 90 sets inside each idea's own terms (A9). When it recurs, its seeded contents reseed: the eclipse's caches are new caches each time.
- **Chains.** A chain's links are placed by the seed at the start (A6) and do not move while the chain is open. When a chain closes (the prize found or taken), it reopens on the world clock at the season's turn with its links reseeded, unless A10 fixes them. A contested chain has a rival clock (A6).

### A6. The per-save seed: why guides fail (acceptance 2; ED-193)

The GDD binds roaming skins to "a per-save randomized seed and live migration clock so online guides never work" (p13). This gate extends that to every subject, inside whatever an adopted idea or a passed gate fixes (A10).

**What the seed sets** at the start of the save (the start of Era 1, so Era 1's grounded finds are seeded too), and again wherever a clock reseeds (a cache's refill, an event's recurrence, a closed chain's reopening; A5):
- which vessels are filled (about one in four per district, MI-121) and with what, with every vessel's place fixed by the map; and, at each season's turn, which emptied district refills which vessel (A5's cache clock);
- each mover's route and its timing, and each relocator's next sites;
- each boss's lairs, from the candidate lairs the boss gates name, and, for a boss whose lair an idea fixes, what A10 leaves open (which drain, which den, which belfry);
- **each chain's links:** for every link an owning gate writes at least 4 candidate sites, and the seed picks one; the clue at each link points to the site the seed picked for the next (a1 R-4). Legendary weapons' chains (Gate 22, 3 to 5 links) are seeded this way;
- each person's schedule;
- the place every false lead names;
- the codes and coordinates that ideas leave open (MI-126's numbers station, folding declined MI-188's pad and drops in as the critics asked);
- which of an event's caches hold what, reseeded at each recurrence.

**What the seed never touches:** the places themselves (the map's), each district's hiding grammar, the sources and where they stand, the people and their faces, the riddles' logic. MI-126's 40 sealed shelters stay fixed on the map, with only their contents seeded, as its critics asked.

**No free tell pins a seeded choice (a2 R-2; ED-193 amended in version 3).** A **free tell** is anything the player learns without reaching a P3 site: a chalk arrow on a boarded shell, the footprint map's shell, a classified advert, a boss's spoor seen from the road. However the free tells add up, they never narrow a seeded choice below **4 candidates** (the **gifts** adopted ideas give by design are the exceptions, each listed in A10 with its reason: MI-122's chalk X and spiral, MI-126's numbers station, MI-180's menu card, MI-024's printed tide table, Chop Radio's wall; a4 M-5): so a relocated store has at least 4 candidate sites in each district its arrow can name (A5), a boss at least 4 candidate lairs inside any district its free tells point to, and a chain link at least 4 candidate sites inside the area its clue names. The world's own last-step tells (tracks followed, a bird followed home, a regular followed) are not free: following them is the work.

**The guide test, counted in visits (a1 R-4; restated in version 3).** Assume the worst case: the player has a guide that lists every subject's candidates (the map's places are the same in every save) and every free tell. Then:
- **Each seeded choice still costs up to 4 site visits** (2.5 on average), because the free tells leave at least 4 candidates and the seed's pick among them differs by save; for a relocated store the pick is even among the district's candidates, so memory of where it reopened before does not help. A three-link chain costs up to 12 visits (7.5 on average), each link found before the next is known.
- **A guide's answer from another save** (which candidate it was there) is right 1 time in 4, so trying it first saves nothing on average.
- **Henchmen cannot watch a list.** A henchman watches only a site that a lead in the Lead Book names, and at most 2 henchmen watch for one subject at a time (B13), so a known list cannot be swept in a day.
- **Neither a guide nor this save's free tells sort leads (XE-04; a4 R-1).** Take a player who holds every fixed fact (a guide's full candidate lists, the lore, the map) and every free tell standing in this world, so that for them the subject is at place x with the live set's weight p(x). A source with truth rate t gives a lead. A true lead names x with chance t·p(x); a false lead names x with chance (1 − t)·q(x), and the wheel makes q(x) = p(x). So a lead naming x is true with chance t·p(x) / (t·p(x) + (1 − t)·p(x)) = t, wherever it points. A player who knows less believes an average of what this player believes, so for them too the lead is true at t. Worked cases:
  - **Attempt 4's case.** A store's 3 candidate districts hold 4 sites each; its arrow names one. The live set is those 4 sites (no P1, A3). A bartender at 75% gives a P3: every site it can name is in the arrow's district, and each lead is 75% true wherever it points (version 4 gave about 92% inside the district and 0% outside).
  - **Uneven areas (outside report).** A free tell leaves 6 sites, 4 in area A and 1 each in B and C. A holds 4/6, more than half, so no P2 is spoken; P3s are drawn evenly among the 6 sites, and each is true at t.
  - **A guide's list alone** (attempts 2 and 3): the live set already holds every candidate the list holds, so the list adds nothing.
- **The player's own evidence is meant to move the odds (ED-220, the criteria challenger's CC-1).** After two empty sites of four, a fixer's 65% lead on a third site is about 85% true: that is the player's own search, a declared channel, and the skill F promises. What must never happen is knowledge that is the same in every save leaving fewer than 4 candidates, sorting leads at their rung, or telling presence for certain at P1 or finer.
- **True leads** are the way to do better: a true P3 lead makes a link one visit.

What a guide can still teach is what a guide should: for caches, each district's hiding grammar (MI-121), which teaches vessels; for everything else, which sources are worth cultivating and how to read a track. That is mastery (F), and the game rewards it. Subjects that A10 leaves guide-able by design are listed there with their reasons.

**Legendary weapons and MD-09 (ED-215, amended by ED-221; a4 R-2).** A legend is one of a kind in each world (the roadmap's "once-per-world legends" with their "relocation", Gate 22). On this gate's side: its chain is seeded and contested (above); it is **live while nobody in that world holds the legend**; its links name places in that world only (ED-218); and when Gate 22's relocation sends it back into the world, the chain reopens at the season's turn with its links reseeded (MD-09), so the find recurs without one weapon being found every season (a2 M-10). **Only NPCs can take a legend:** the rival crew (below) or an NPC raid that its owning gate names. While the rival holds it, it sits at the rival's headquarters, the chain's last link points there, and it is taken back by force. **No other player's raid can take or hold one:** passed Gate 9's raid takes cash, one wall item and one captive (E2, E4), never a weapon, and a legend never leaves its world. How a legend is sold, lost or relocated is Gate 22's (its acceptance 5, the no-farming rule), bound by Gate 9 A3's closed catalogue, Gate 10's once-per-world rule, ED-215 and Gate 4 I14; the working rule until then is that no fence, pawn or web seller touches one (as Mister Spare refuses a taken mount).

**Contested subjects.** Some chains and caches have a rival: an NPC crew hunting the same thing (legendary weapons, Gate 22; MI-172's paintings; MI-175's getaway cars; MI-176's hide). From Day 1 (never in Era 1: a rival is a sandbox system, Gate 8 A2 and A6; a2 M-9), when the player writes the first lead on a contested subject, the rival starts: it takes 20 in-game days to reach the end, one link at a time, and it plants one false lead on its own trail. If the rival gets there first, the prize is not lost: it goes to the rival's headquarters, where it can be taken back by force (C.2 and Gate 36's robberies). **A planted lead** (MI-125's kept bird, E1) can slow a rival: a rival who hears a planted lead on its subject loses 2 in-game days going to the wrong place, once per subject per rival. The rival is a faction of the area (the Bratva at the Docks, and so on), never Troop 66 (XQ-11) and never a story character the story has fenced off.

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
- pencil marks on a paper street map bought at a gas station or newsstand ($20 for the city), or on MI-080's hand-drawn enclave maps ($5 at each enclave's newsstand, where the phone's map dot fails): the player can mark only the spot where they are standing, at the moment they mark it.

### A8. The Lead Book (ED-194)

Leads live in a paper notebook the survivor carries, beside the Grudge Book (Gate 5 T15). It is not the phone.
- **Each lead is a line in the survivor's hand:** the words as heard, who said them, where and the day. A photograph lead is the photograph, stuck in.
- **The book groups leads by subject** when the player has two or more on one subject, and the survivor writes agreeing leads together (A2 item 2) and marks them "confirmed"; agreement does not raise the rung.
- **Hits and busts.** When the player reaches the spot a lead named, the survivor writes "found" or "nothing there" beside it. That record is how the player judges a contact's trust (A3). Nothing else grades a source.
- **Closed subjects** (found, taken, beaten to it) are struck through, never deleted.
- The book holds no map and no list of the unknown.
- **Whose book (a1 M-14).** The Lead Book belongs to the character the player is playing. In Era 1 it holds only grounded finds (A9), whoever is played; a chapter's book closes with that chapter. The survivor's book carries into Era 2 with its open entries on grounded finds.

### A9. Era 1 (Gate 8 A2 and A6; ED-199)

- **The sandbox writes no Era 1 rumour.** In Era 1 every spoken source (bars, barbers, radio, chop shops, informants, contacts' texts) plays only the story's own pools (TX-07 to TX-11). The engine's spoken sources start on Day 1.
- **The world's signs work in Era 1** for grounded finds that pass Gate 8 A6's four tests: the hiding grammar, the chalk code, the benchmarks, the ghost signs in rain, the fallout signs, homing birds, the prism lights, and the session 6 ideas this gate rules open (E2). These are world, not rumour: they are marks, buildings and animals, not lines.
- **The Lead Book exists in Era 1** for those grounded finds only. A grounded find kept in Era 1 carries into Era 2 as an item (Gate 8 A6), and earns no Gate 5 progress until its Era 2 act.
- **Nothing above the line has a lead in Era 1.** A monster, a roaming skin, a sci-fi faction's cache: in Era 1 these are only what the story's own street talk says of them (Rumour state), and the engine holds no subject for them until Day 1. **No contested rival runs in Era 1** (A6): a contested find taken in Era 1 is taken with no race. **Found photos in Era 1** (B5) show only grounded subjects: never a mover, a boss or a chain above the line (a1 M-15). MI-046's Pylon Line, the Tweakers' camps and the shack on pylon 31 are world in Era 1 and can be climbed, but its wall holds only old photos with no subject until Day 1 (B17).

### A10. Subjects an adopted idea or a passed gate fixes (ED-216; a1 R-2)

**The rule.** Where an adopted idea or a passed gate fixes a subject's place, clock, tell or pointer, the engine keeps it, and the seed chooses only what the idea leaves open. Facts the idea itself makes public lore (a wolf on the full moon, a lagoon gone down) may be spoken in any source; words still never give P4 (A2). Where nothing is left open, the subject is **guide-able by design**, and this list says why. An owning gate that fixes something else adds it through its own field 19, with its reason, and the integration gate of its phase checks it (Gate 12 for Phase 1; a4 M-8).

| Subject | What the idea or gate fixes | What the seed chooses | Guide-able by design, and why |
| --- | --- | --- | --- |
| **The Ghost Yachts** (XG-012; MI-024 The Fog Bank, Gates 49 and 51) | An event, not a mover: the fog bank rolls out from under the Cliffs at midnight, and the yachts drift inside it until dawn, when they vanish with anyone still aboard (MI-024; Gate 1 E: "The fog bank gives the Ghost Yachts and the Maelstrom times and rules") | Which nights the fog comes (Gate 49 and 51 set the rule, Gate 90 the clock), where in the fog each yacht drifts that night (among at least 4 berths), and which safes and cabins hold what, reseeded each fog night | The place and the hour, by the idea: the fog bank is the yachts' home. The finding is the night's drift and the safes |
| **The Wolfman** (MI-052 The Back Nine, Gate 48) | He comes out of the private forest at the 7th hole on full-moon nights; the bunkers are his ambush pits; the silver is in the clubhouse | Which of at least 4 dens in the private forest he lies up in by day (found by tracks, B10), and which bunkers he hunts from each full-moon night | The night and the 7th hole, by the idea: the hunt is the supply chain (steal, melt, return before the moon sets), not the finding. Found at his den by day, he wakes and is gone into the forest; he can be killed only under the full moon, with the silver, so the den never bypasses MI-052's run (a2 O-2) |
| **The Blob** (MI-053 The Sump, Gate 48) | It lives in the Iron Cradle lagoon and leaves at night through the scrapyard's drains; its tell is the gauge post standing in dry sludge | Which of at least 4 drains it leaves by each night, and its route along the yard roads (tracks, B10) | The lagoon and the gauge, by the idea: the tell is the point. The haul for the nitrogen charge is the challenge |
| **The vampire bat** (MI-025 The Belfry) | It roosts in Old Downtown's belfries | Which of at least 4 belfries it roosts in, moving on the boss clock (A5); MI-125's birds bend round the one it holds (B9) | No: the seed picks the belfry |
| **MI-066's six masters** (Gate 8 B5; ED-160; Gates 70 and 72) | Each master is at a post under Gate 8's teacher rule, named by three helped performers in their own lesson lines (not rumour: Gate 8 "MI-066's pointers are lesson lines, not rumour") and marked by a physical clue (chalked footprints, a song only one bar plays) | Nothing: no source but the lesson lines and the clue points to a master | Yes: the master's task is the gate, and the pointer is earned by helping three performers |
| **MI-157's eight lens panels** | Each panel's place is named by the idea (a chandelier, a teahouse ceiling, a back-bar, a bank lobby, the Breakers' scrap, the Pledge House, the Backlot's prop store, the seabed) | Nothing | Yes: the challenge is getting each panel out (a bank lobby, the seabed), not finding it |
| **The riddle chains** (MI-163 The Sun Slot, MI-185 The Follies, MI-186 The Orrery, MI-195 The Hum) | Each idea fixes its steps: the beam at equinox dawn, nine follies spelling a riddle, the projector's date, the hum triangulated on still nights. MI-195's surface tell, as its critic asked: Old Downtown's steam vents breathe in time with the hum, loudest above the engine's shaft (a3 O-4) | Nothing | Yes: a riddle's reward is solving it, and the ideas make the steps the content. A player who reads the answer spoils it for themselves only. (MI-197's proof trail is not a riddle: it is a seeded chain, below; a3 M-5) |
| **Street performers at MI-061's pitches and Gate 8 B5's teachers** (Gates 72, 73) | MI-061's 24 pitches (each with its rain pitch), chosen for echo and foot traffic, found by ear (the music carries 150 m, 300 m along a canyon wall, 60 m in rain); every teacher at a post the map sites (Gate 8 B5) | Which performer works which pitch on which shift, and which shifts move to the rain pitch | No: the seed picks who is where and when; the music is the tell, heard without a lead (a2 M-13) |
| **Barnacle Davey** (XG-032, XG-051; Gate 49) | His galleon at crystal-domed Atlantis (Gate 1's register) | Nothing | Yes: the one-on-one duel is the challenge, and the place is the GDD's |
| **The relocated stores' sign** (MI-122) | The chalk arrow on a moved store's boarded shell points toward the district it moved to, never its door | The new site (A5) | No |
| **MI-122's spiral** (a4 M-5) | "A spiral": something big was seen here (MI-122), chalked where a boss passed | Which of the boss's passes get a spiral (1 in 3, wiped by rain) | A gift by the idea: a P3 on a boss's recent path, free from Day 1. It shows where the boss was (stale within a day), not its lair |
| **MI-126's numbers station** (a4 M-5) | The crank radio reads coordinates to one dead drop a week (B3) | The drop's site each week (among at least 4) and the code | A gift by the idea: a true P3 once the code book (MI-126's find) is held. The code and the sites are this save's |
| **MI-180's menu card** (a4 M-5) | A printed menu card's dish names riddle the week's venue | The week's venue among at least 4 odd rooms, and where the cards turn up | A gift by the idea: solving the riddle gives the venue. A guide can teach how the riddles work, never this week's answer |
| **Bosses whose ground an adopted idea or a passed map gate fixes** (a4 M-4) | The albino croc in the flood tubes (MI-014); the anaconda in the Sawmill Bayou (MI-026); the Trophy-Hunter's noon hunting ground at the Burning Plaza (MI-027); the Megalodon at the sandbar with the tide (MI-009), its offal-chute dinner bell (MI-013) and its breaching by the container cranes and naval piers (map Gate 1) | Inside that ground only: which tube, reach, stretch of plaza or breach the boss uses each day (among at least 4, where the ground allows; Gates 47 to 50 write them) | The ground, by the ideas. The seed's choices inside it are this save's |
| **The Poacher's Butcher Shop** (GDD footer p10, "zero map markers"; XF-598 O-5; a4 M-8) | A fixed venue the GDD places, found by word | Nothing: it is a place, not a subject | Yes: the GDD fixes it, and finding it is word of mouth (bar talk and contacts name it as a place, true at their rates) |
| **MI-122's chalk X** (a3 M-10) | Street people chalk an X on a box that holds a find (MI-122: "a box with an X") | Which filled caches carry an X: **1 filled cache in 4** in each district, chalked when it fills and wiped when it is emptied | The one exception to A6's free-tell floor: an X pins a filled vessel for free, by the idea. A guide cannot give the X's, which are this save's, and 3 filled caches in 4 carry none |
| **The Movie Kraken and the Maelstrom** (XG-013; MI-024 The Fog Bank; C.14's "Movie Kraken (the Maelstrom)"; Gate 49) | The Maelstrom opens at the Trench lip at the times on a tide table the harbourmaster prints, like the drawbridge timetable (MI-024), and the Kraken's lair is the Maelstrom | The printed times (seeded for each save and reprinted each season, so another save's table is wrong), and where on the rim the Kraken surfaces at each opening (among at least 4 reaches) (a3 M-7) | The place, by design: MI-024 gives the Maelstrom an address and a timetable, and the table is a free, printed tell sold at the harbourmaster's office. The times are this save's |
| **MI-179 The Last Train** (Gates 42, 83) | The train runs at 2 a.m. on the first night of each in-game month on a disused branch to a mountain halt, and its whistle is heard on a line that carries no trains | Where the timetable scraps lie (each among at least 4 sites), and where the three brass tokens are (a pawned watch case, a left-luggage locker, a crashed car's keyring: which pawnshop, which station, which wreck, each among at least 4; the locker replaces the idea's suicide's pocket, so the token hunt no longer repeats MI-180's dead guest, as MI-180's critic asked; a4 M-6) (a3 M-7) | The hour and the halt, by design: the idea's world runs on a secret but fixed schedule, and its reward is getting aboard (stowing away, or a token), not finding the line. A guide can give the hour; the scraps and the tokens are this save's |

**Chains the ideas leave open** are seeded link by link (A6): MI-171's trail to the crash site, MI-174's cairns, mule shoes and assay slip (the mine's place is the map's; the seed picks which cairns stand among at least 4 per stage), MI-176's three collections (which collection holds which piece), MI-179's timetable scraps and tokens (above), MI-197's proof trail (below), and every legendary weapon's chain.

**MI-197's proof trail, written out (a3 M-5).** All three of the idea's critics found the trail was one line ("archives, a family and the dockworkers' union") and asked for real steps and places, with each piece of proof, who holds it and where. It has four pieces. The player needs all four to take to the city's newspaper, which then runs the story, and the statue comes down: a world change. Each piece's clue points to the next, and the seed picks each piece's site among its candidates (A6), so MI-197 is a seeded chain, not a guide-able riddle:
1. **The coroner's day-books, 1931 to 1934.** Nobody holds them; they sit in one of at least 4 old record rooms the map names in the old quarter (seeded). Eleven dockworkers drowned, each with the same blow behind the ear. Each entry names the pier where the body was found, and the most-named pier points to step 2.
2. **A victim's granddaughter** (an adult; a person found by habit, A5, keeping a seeded schedule among at least 4 places near that pier). She keeps her grandmother's letters, which say the man who paid for the funeral was the philanthropist's yard foreman. She gives them for one favour (in Era 1, a favour that passes Gate 8 B5's task rule). The letters name the union local.
3. **The dockworkers' union's strike-fund book.** The local's old treasurer holds it (a person found by habit), in one of at least 4 places he keeps his papers (seeded). It records a payout to each widow in the week after each death, signed off by the philanthropist's company. Its last page names the foreman's lodging.
4. **The foreman's confession.** A sealed letter, written before he died, naming who gave the orders. It is walled up in his old lodging, one of at least 4 candidate rooms in the district the strike-fund book names (seeded), and it is an MI-121 vessel of that district's grammar.
The killer and the victims are fictional adults (the idea's canon check). No step touches a seal site or a story place (H).

### A11. Every output, and what it may depend on (XE-04; ED-219)

The table a critic and Gate 92's simulation audit row by row. "Live set" is A3's. Nothing in the right-hand column may change an output in the middle one.

| Output | May depend on | Never on |
| --- | --- | --- |
| Which subject a source speaks of | The kind asked or the source's trade; which subjects' live sets reach its hearing; the player's own lead record (weighting toward subjects with no lead) | Where any subject really is |
| Whether a source speaks, or says "nothing like that round here" | Whether any subject of that kind has a live set reaching its hearing | Where any subject really is |
| A lead's truth | The source's rate, trust and hostility (A3, B1); a family's first lead at that stop (A2) | Anything else |
| A true lead's place | The subject's true place | — |
| A false lead's place | The live set and its weights (the wheel); other families' open leads on the subject (agreement) | The true place, beyond never naming it |
| The rung | The source's highest rung and trust; A3's rule (at least 3 places, none over half the weight) on the live set | Where the subject really is |
| What a fixer sells, and its price | The kind and district named; the source's rung; the weekly cap on paid P3s per subject (B12) | Where the subject really is |
| Declared channels | Agreement across families (A2); trust (A3); Insight (B16, a true P2); Chop Radio's wall (B17, 100% when pinned); henchmen on watch (B13, presence at a site a source's lead named); the player's own searches; the world's last-step tells (P4: grammar, chalk, tracks, birds, regulars); the gifts in A10 | — |

---

## B. The sources (acceptance 3)

### B1. The table

Each source has rules and numbers. "Family" groups sources for agreement (A2): two leads from the same family never confirm each other. "Base truth" is the rate at trust 0, and "ceiling" is the highest truth rate trust can raise it to (A3). Rates are per in-game day (one hour of play).

**Which subject a lead is about (a1 M-18).** Where the player asks, they name a **kind** ("anything moving with paint on it?"), never a subject; where the source volunteers, it chooses. Either way the seed picks the subject among those whose **live set** reaches the source's hearing (A3), weighted toward subjects the player has no lead on yet, never by where any subject really is:

| Source | Its **hearing** (A3): it speaks of subjects whose live set reaches it; its leads may name any place of that live set | Who chooses the kind |
| --- | --- | --- |
| Bar talk, overheard | The bar's district and the next | The seed |
| Bar talk, asked | The bar's district and the next | The player |
| Radio | The whole city, of the slot's kinds (B3) | The slot |
| Barbers | The shop's district and the next: persons and relocators | The seed |
| Chop-shop chatter | The shop's district and the next: vehicles and anything carried in one | The player, among those |
| Loyal workers | The areas each worker works and the areas next to them | The seed |
| Contacts' tips | The contact's district and the next, of their trade | The seed |
| Paid informants | The district the player names, of the informant's trade (B12); paid leads are P2 or P3, never P1 | The player |
| Henchmen on watch | The site they watch, which a lead in the Lead Book names (B13) | The player names one subject with an open lead |
| Chop Radio's wall | The Pylon Line's corridor (B17); 100% true, so it has no false leads | The seed |
| The Listening Places | The place's district and the next (B18) | The seed |
| Insight | Anywhere | The player names one subject with an open lead |

**No widening (version 5).** Version 4 widened a hearing to find 3 pool places. Since a hearing now only chooses subjects and leads may name any place of the live set, there is nothing to widen; the rung rule is A3's, on the live set.

| Source | Family | Where | Subjects it hears | Highest rung | Base truth (ceiling) | How often | Cost |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **Bar talk** (B2) | Street | Any bar, dive or club with a bartender | All kinds, by the bar's district | Overheard P1; asked P2 (P3 from a bartender at trust 4+) | 60% (85%) | Overheard: 1 lead per 10 minutes in the bar, at most 3 per bar per day; asked: 1 per bartender per day | Overheard free; asking is a drink ($20) and a tip ($200) |
| **Radio** (B3) | Air | Car radios, base radios, a crank radio | Movers, events, bosses, relocated stores' adverts | P1 (P2 on the scanner, Chop Radio) | 80% (fixed) | 1 lead per station per day | Free |
| **Barbers and salons** (B4) | Street | Barbershops, salons, shoeshine stands | Persons, relocators, the area's gossip | P2 (P3 at trust 3+) | 70% (90%) | 1 lead per visit, one visit per day per shop | A cut or shine ($40 to $400 by the shop, inside Gate 4 F148's $25 to $500; a shine at a restored throne, F059) |
| **Photographs** (B5) | Image | Found instant photos, MI-187's postcards, MI-182's darkroom, the player's own camera | Caches, chains, movers (a photo of a gang car's open trunk at a place) | P3 (a place in the picture) | 100% when taken; stale for movers | Found, never bought | Free |
| **Chop-shop chatter** (B6) | Trade | Chop shops, junkyards, garages, the tuners' counters | Vehicles, movers in vehicles (skins in trunks, getaway cars, Strays), stolen goods | P3 | 75% (95%) | 1 lead per visit, one visit per day per shop | Free with business (a sale or a job); otherwise $500 |
| **Loyal workers** (B7) | Street | The player's own workers (C.1, Gate 42) | Anything in the areas they work | P2 | 70% (90%) | 1 lead per Loyal worker per day, by text | Their wages (no extra) |
| **The city's signs** (B8) | World | Chalk marks, fallout signs, ghost signs, benchmarks, prism lights, district tells | Caches and persons | P4 (the world's own last step) | 100% (stale only if taken) | Fixed in the world | Learning them (MI-122's 30 signs, for favours) |
| **Animals** (B9) | World | Homing birds (MI-125), which also bend their routes round the belfry where the vampire bat roosts (MI-025); gulls on a kill | Caches (lofts), bosses | P4 by following | 100% | Where they are | Bread or a net |
| **Tracks and sign** (B10) | World | Spoor, kills, wrecks, sonar buoys, bait (C.14) | Bosses and hunted movers | P4 by following | 100%; fresh for 1 day | Where the subject has been | Buoys and bait (Gate 47) |
| **Regulars** (B11) | World | The people who used a relocated store or a hidden venue | Relocators | P4 by following them home | 100% | Each relocator has 3 regulars who walk to it once a day | Free |
| **Paid informants** (B12) | Paid | Fixers in bars, the Alibi concierges (C.12, Gate 46), dockside spotters | Any kind the informant's trade covers | P3 | 65% at trust 0 (90%); 50% for a stranger | 1 lead per informant per day; **one subject per kind, district and in-game week, and one paid P3 on it; later sales that week are P2** (B12) | $5k (P2), $25k (P3), to Gate 92; Lo Pike's inside the J8 cap |
| **Henchmen on watch** (B13) | Crew | The player's own henchmen sent to watch a P3 site that a lead names, at most 2 per subject at a time (Gate 7) | The subject the player names, at that site | **P3 confirmed, never P4:** after 1 in-game day, whether the subject was at the site and one tell the henchman saw | 100% on presence; the henchman can be spotted (B13) | One site per henchman | Their wages; 1 in 10 is spotted and the subject moves early (movers) or the henchman is beaten up (persons, caches under guard) |
| **The web's boards** (B14) | Web | The shadow web store's boards (D4) | Contraband, sellers, flash auctions, stolen goods | P2 | 50% (fixed) | 3 posts per day | Free for a base owner |
| **Contacts' tips** (B15) | Street | Texts from the player's contacts (D2) | What the contact's trade covers | P2 | 70% (90%), by the contact's trust | At most 1 tip per contact per in-game week | Free |
| **Insight** (B16) | Air | SB-042's set bonus (Gate 5 T10) | One subject the player has an open lead on | P2 | 100% | 1 per in-game week | The displayed set |
| **Chop Radio's photo wall** (B17; MI-046) | Image | The plywood shack 30 m up one pylon of the Pylon Line (MI-046's pylon 31), reached only by its ladder | Roaming skins (XG-055) only | P3 (a photo shows the place and the kind of carrier, never which one) | 100% when pinned; stale once the skin moves | The wall holds the 6 latest sightings; 2 new photos a day replace the oldest | The climb (30 m, exposed, past the Tweakers' camp) |
| **The Listening Places** (B18; MI-189) | Street | MI-189's places to eavesdrop from afar | What is said in the room or yard overheard: persons, relocators, heist intel (C) | P2 | 75% (fixed: the speakers do not know you) | 1 lead per place per day | Getting there unseen |

### B2. Bar talk

- **Overheard.** In a bar the player hears one lead every 10 minutes of real time spent inside, from the tables nearest them, **at P1 and at most 3 per bar per in-game day** (a1 M-12): sitting longer hears the same talk again. The lead is about a subject whose live set reaches the bar's district or the next one (A3), chosen by the seed with weight to subjects the player has no lead on yet (so bars open new trails).
- **Asked.** The player can ask a bartender once a day. It costs a drink and a tip, and gives one lead at P2 on a subject kind the player names ("anything moving with paint on it?", "seen any new shops open?"). At trust 4 or more the bartender gives P3.
- **What raises it.** Presence (Gate 5 T7) above 6 in a bar's own style makes the bartender's first asked lead each day free.
- **Who talks.** Lines are new Era 2 street talk, written by the gates that own the subjects, in TX-09's register (DOC-04 section 3), in the voice Rachel set for the whole game's dialogue (D-70 and D-71, program R-5), under the barks' interruption rules.

### B3. Radio

- **Stations.** The story's stations (TX-07, TX-08, TX-11, TX-16.L1) keep their content. Day 1 adds four Era 2 slots to them:
  - **the night call-in show,** where callers report sightings (bosses, Ghost Yachts, strange lights, hauntings), at P1;
  - **the dockside band,** marine traffic and fishermen's talk (fish runs, sea bosses, wrecks, the glowing tide), at P1;
  - **the chop-shop scanner chatter** the GDD names (roaming skins in trunks, hot cars, Strays), broadcast by **Chop Radio** from the shack on pylon 31 (MI-046; B17), heard on a car or base radio with a scanner fitted (a $2k fitting, Gate 63 or 87), at P2;
  - **the classified adverts,** where a relocated store announces it has reopened "under new management", with no address and no district (C.13: no new address). It tells only that the store is open again; it is not a place lead, because the arrow leaves its district a pool of one (A3).
- **Rate.** One lead per station per in-game day, heard if the player is listening when it plays (a car or base radio). The radio's truth is 80% and cannot be raised: callers are callers.
- **The crank radio** (MI-126) picks up the numbers station (from Day 1: it is a broadcast, and the sandbox writes no Era 1 rumour; a1 M-1) from a sealed shelter or anywhere high: the coordinates it reads are a P3 lead to one seeded dead drop a week, true, and the code book that reads them is MI-126's find.

### B4. Barbers and salons

One lead per visit. A barber hears about people: where a teacher dances on Thursdays, where the supper club ate last, which store reopened. It costs the service, at Gate 4 F148's haircut prices ($25 to $500; this gate uses $40 to $400 by the shop) or a shine at a Shoe-Shine Throne restored under F059. At trust 3 or more it is P3. A visit also refreshes the player's grooming for the Read (Gate 84), so it is never a chore taken for the lead alone.

### B5. Photographs

- **Found instant photos** are left at a subject's past stops and in stashes (one in every fourth seeded vessel). Each shows a place at the time it was taken: true at P3 for caches and chains, stale for movers (it shows where the mover was, which points to its route).
- **The player's own camera** (D1) adds any photo to the Lead Book. A photo of a ghost sign in the rain, a chalk mark or a plate is a lead of the player's own, at the rung of what it shows.
- **MI-187's postcards** and **MI-182's darkroom** are photograph sources of their own (E).

### B6. Chop-shop chatter

Chop shops, junkyards and garages hear about vehicles: which trunk a painted rifle rode in, which getaway car's plates were seen, where a Stray runs. One lead per visit, free with business, $500 without. A foreman at trust 3 or more names the carrier's **make and colour** ("a green Bratva box van"), never its plate: at the site it narrows which vehicles to read, but the player still finds the one by reading them (trunks, plates, the crew around it), the world's last step (a2 M-8).

### B7. Loyal workers (C.1)

Each Loyal worker texts one lead a day about the areas they work: the GDD's "your stable becomes your best map of where the rare skins are". Truth 70%, raised by each worker's own trust. A Shook worker gives nothing; a worker the player let go with severance becomes a contact (C.1's rumour contact), at trust 3.

### B8. The city's signs

These are the world's own last step (P4), and they work in Era 1 for grounded finds. Each is an adopted map idea carried here (E1): the hiding grammar (MI-121), the chalk code (MI-122), the benchmarks (MI-123), the fallout signs (MI-126), the ghost signs (MI-127) and the prism lights (MI-147). Learning a sign system is the investment: MI-122's 30 signs are taught three for each favour.

### B9 to B11. Animals, tracks and regulars

- **Animals.** A homing bird caught and released flies straight home 0.6 to 4 km (MI-125). In Era 2 the homing birds bend their routes round the belfry where the vampire bat roosts (MI-025), which tells the player the bat is there without a word. Gulls circle a sea kill.
- **Tracks and sign** (C.14: "rumours, tracks, sightings on the radio, bait and sonar buoys"). A boss leaves spoor, kills and damage; they stay fresh for one in-game day and point the way it went. A sonar buoy dropped in a reach pings once if a sea boss passes within 300 m in the next in-game day. Bait draws a boss whose current lair lies within 300 m of the bait to it in 1 to 3 hours of in-game time: it tests a place, and never calls a boss across its range, so it does not bypass the lair seed (a3 O-1). Gates 47 to 50 write each boss's tracks.
- **Regulars.** Every relocator has 3 regulars who go to it once a day. Following one home (C.13: "following its regulars home") is P4. A regular who sees they are followed goes elsewhere that day.

### B12. Paid informants

Fixers sell leads by the rung: $5k for P2 and $25k for P3 (priced here, no Gate 4 row; to Gate 92). A fixer sells no P1: his hearing is the district the player names (B1), so a district lead would tell the player nothing.
- **Prices against Gate 4 (a1 M-5).** Gate 4 J8 caps five named costs, Lo Pike's tip among them, at "No more than 10% of the target's hourly income". A fixer's fee is not one of the five, so J8 does not bind it, but the figure is plain: a $25k P3 lead is **13%** of Gate 4's S1 hour ($192.5k) and **23%** of S1's lowest play style ($109k), paid once. ED-198 says so for Rachel's veto. **Lo Pike** (C.2: she "sells information to everyone") is an informant whose price is a J8 cost: any rung costs at most 10% of Gate 4 C's lowest play style's hour at the buyer's stage (Gate 4 C's stage, net worth capped by the holding owned): about $10k at S1 ($109k an hour), $85k at S2 ($850k), $400k at S3 ($4.05M) and $950k at S4 ($9.6M), so at S1 her P3 is $10k; she covers every kind, at 65% base (a2 M-1: these come from Gate 4 alone).
- **What the player buys (a1 R-5; a2 R-1; a3 R-1, M-1; XE-04).** The player names a **kind and a district** ("painted guns at the Docks"), never a subject, and pays first. The seed picks the subject among that kind's subjects whose **live set** reaches the named district (A3), weighted toward subjects the player has no lead on, never by where any subject really is. The lead, true or false, names a place of the subject's live set, which may lie outside the district ("It left the Docks on Tuesday"). So a sale never tells presence, and there are no decoys to need (version 4's decoy rule is withdrawn).
- **"Nothing like that works there."** A fixer says so only when no subject of the kind has a live set reaching the district, which a guide could tell the player anyway.
- **The cap per subject.** At most **one paid P3 lead per subject per in-game week**, across every informant in the city; a later sale on it that week is a P2 at P2's price ("That one's been sold. Somebody's ahead of you."). Since the subject is chosen without reading where it is, the cap tells nothing either. Every paid lead on one subject at one stop is one family and repeats the first (A2), so four P2s cannot be voted (a4 M-2).
- **The billboard man (Gate 7; a4 M-3).** Gate 7's billboard man sells "one named person or vehicle's last place" at $10k a sighting, three a day, "under the information rule". He is the one paid source where the player names a subject, and only a person or a vehicle (never a boss, a cache or a chain). His sighting is family Paid, P3 at most and never the spot, true at the fixers' 65% at trust 0 (90%), drawn by A3's live set and wheel, and it counts against the per-subject cap above. For a vehicle carrying a roaming skin he gives where the vehicle was, never which trunk.
- **Strangers and hostility.** A stranger is right half the time (when there is something to find), and A3's hostile rule applies: an informant tied to a gang the player feuds with is hostile, at 50%, with 1 in 5 of his false leads a set-up.
- **The Alibi concierges** (C.12) are informants at trust 3 from the start for a guest of rank C or above (Gate 5), and their leads never go to a hotel's neutral ground (C.13).

**Money and crew never skip the last step: a worked example (a1 R-5; redone in version 3).** A player at S3 ($4.05M an hour at the lowest style) or S4 ($9.6M) wants a roaming skin they believe is at the Docks.
1. They buy "painted guns at the Docks" from five fixers. The seed picks one skin whose live set (stops along the Pylon Line's corridor, A3) reaches the Docks; the first fixer sells a P3 on it ($25k), and the other four sell P2s that repeat the family's first lead ($5k each: "That one's been sold"), $45k in all, small change at S3. The P3 names a stop on the corridor, at the Docks or elsewhere on the line, and it is 65% true at trust 0 wherever it points (A6's count), whatever the player knows of the line or a guide. Whether the skin is really at the Docks changed nothing they were told.
2. Agreement helps only across families: if a Street source (a bartender) and the Trade family (a chop-shop foreman) name the same site, it is true. Two fixers naming the same site prove nothing: they are one family.
3. They send a henchman to the P3's site (the P2s name areas, too wide to watch; at most 2 henchmen for this skin at a time, B13). After one in-game day he reports **whether the skin was at the site, and one sign that it was** ("a Bratva crew sat round the reefer stacks all night"), never which car (B13). One in ten is spotted, and a spotted watch moves the skin at once.
4. At best they now know a site of about 100 m with a Bratva crew in it, a day old, for a skin that moves every 3 to 6 days. They still have to go, read the vehicles and the crew, find the right trunk and open it: the world's last step (A2).
So money and crew buy speed up to a sure P3, at a price, a cap and a 2-henchman limit, and never the spot or a free presence check. At S4 the price is trivial and the limits are the same, so a rich player is no closer to P4 than one who cultivated a chop-shop foreman to trust 5.

### B13. Henchmen on watch

The player sends a henchman to watch a P3 site **that a lead from a source names** (true or not; the henchman finds out; a lead the player planted, or a photo from the player's own camera, does not count: a3 O-3) for one in-game day (Gate 7's people), naming that lead's subject. **At most 2 henchmen watch for one subject at a time**, so a candidate list cannot be swept (A6; a2 R-2). **The henchman reports presence and a tell, never the spot (a1 R-5; ED-191 holds: words never give P4):** whether the subject was at the site during the watch, and one sign of it that does not single out the vessel, vehicle, door or person (a crew hanging round, a smell of paint and oil, fresh spoor by the fence, music at night; never "the third car" or "the green door"; a2 M-8). The report confirms the P3 as true or false for the Lead Book; finding the vessel, car, door or person is still the player's own step. One in ten is spotted: a mover then moves at once; a person skips that place for a week; a relocator's regulars stay away for a day (a4 M-8); a guarded cache's guards beat the henchman, who is injured and off the roster until treated (Gate 7 B3). Reports come by text where Brain-Link or the phone reaches, otherwise in person when he returns.

### B14 to B16. The web's boards, contacts' tips and Insight

- **The web's boards** (D4) are rumour-grade by Rachel's XD-10: posts are true half the time. On the boards themselves a poster's vouches are the only guide; off the boards, street sources can name a seller as genuine (D4).
- **Contacts' tips.** A contact texts a tip at most once an in-game week, about their own trade, at P2. A contact the player has wronged is hostile (A3): its tips are true half the time, and 1 in 5 of its false tips is a set-up, until it is made right.
- **Insight** (Gate 5 T10, SB-042's set bonus): once an in-game week, a true P2 lead on one subject the player has an open lead on, heard as a radio item at a base.

### B17. Chop Radio and its photo wall (MI-046 The Pylon Line; ED-217; a1 R-1)

MI-046 (adopted): "The Copper Tweakers follow a high-voltage line across the city, and a pirate radio shack on one pylon tracks the roaming weapon skins." The line runs from the Bates substation in the industrial corridor across the Iron Cradle and the Reserve's southern fringe to a harbour substation at the Docks: about 9 to 11 km as the map's passed Gate 6 measures it (the idea's 18 km is superseded there; OQ-126), with a 40 m cleared easement under it. The map sets the pylon count; the Tweakers camp at the pylons' feet (a2 M-3). One pylon (MI-046's "pylon 31") carries **Chop Radio**, a plywood shack 30 m up the climbing ladder, reached by the ladder and nothing else.
- **The broadcast.** Chop Radio is the chop-shop scanner chatter (B3): the skins' sightings, at P2, on any radio with a scanner.
- **The wall.** Inside, a wall of instant photos of sightings is the skins' rumour board. It holds the **6 latest sightings**; 2 new photos a day replace the oldest. Each photo shows the place at P3 and the **kind** of carrier (a gang car's open trunk, a circus wagon, a Tweaker's handcart), never a plate, a face or a mark that singles out the car, wagon or person, under B13's rule (a3 M-11); it is true when pinned and stale once the skin moves (it then shows where the skin was, A3). Reading the wall means the climb: 30 m of ladder, exposed, above a Tweaker camp that does not like visitors.
- **Burning it** ("burns it to blind his rivals"). The player can burn the shack (any fire, 10 seconds). For **3 in-game days** the wall is gone and Chop Radio is off the air, for everyone. Every NPC rival hunting a roaming skin (A6's contested rule, where Gate 25 makes a skin contested) loses those 3 days on its clock, and the player loses the source too. The Tweakers on the line are hostile to the player for 7 in-game days. The Tweakers rebuild the shack and the wall starts again from empty on the fourth day, so nothing is lost for good (MD-09).
- **The route.** Every roaming skin's route keeps to the line (A5): each stop is a Tweaker camp under a pylon or a carrier within 500 m of the line, and the sea carriers take skins on at the harbour substation. The seed picks the stops within that corridor (A6), so the line is the place to look, and the wall says where on it. Because every false lead on a skin also names a place of its live set on the corridor (A3), knowing the line sorts nothing.
- **Era 1** (A9; ED-199). The line, the camps and the shack are world, and the shack can be climbed; the wall holds only old photos with no subject, and Chop Radio plays only the story's pools. The skins are above the line.
- **Gate 25** writes the skins, the carriers and which skins are contested; the map thread sites the line (MI-046).

### B18. The Listening Places (MI-189)

MI-189's places let the player eavesdrop from afar on a room or yard. Each gives 1 lead a day at P2, true 75% (the speakers do not know they are heard, and they are often wrong), about persons, relocators and heist intel that the people there talk about. Getting to the place unseen is the cost. In Era 1 they carry only the story's own ambient pools (E2).

---

## C. How every system feeds and reads the engine (acceptance 1)

Every "no map markers" system in the register writes its subjects and their tells at its own gate, and reads the engine for how they are found. The owning gate writes the subject's candidates, its tells and its lines. This gate writes the rules that hold for all.

| Register row | System | Subject kind | Sources that carry it | Rules on this side | Owning gate (the other side) |
| --- | --- | --- | --- | --- | --- |
| XG-055 | Tutorial-proof roaming weapon skins | Mover | Chop Radio's photo wall and scanner chatter (MI-046), chop-shop chatter, Loyal workers, instant photos, dockside band (jaws) | Route of 5 to 8 carriers along MI-046's Pylon Line (A5, B17); 3 to 6 days a stop; the carrier's plate or the fish is P4. GDD p13's "strictly" (chop-shop radio chatter, dockside rumours and photos) is read as ruling out markers, not other in-world sources: Loyal workers and the scanner are C.1's and the GDD's own (a1 M-16) | 25 (the skins and carriers' list) |
| XG-085 | Relocated stores (C.13) | Relocator | Classifieds (reopened, no place), barbers, bar talk, regulars, MI-122's chalk arrow on the shell (a free tell naming the new district, never the door) | The next district among at least 3, then at least 4 candidate sites inside it, chosen evenly (A5); the arrow names the district only, so no free tell leaves fewer than 4 (A6), and the live set is that district's candidate sites (no P1 on a moved store; P2 only where its sites lie in at least 3 areas, A3); regulars and deliveries are the P4; the footprint map shows only the shell (D3) | 36 (robbery), 4; the map thread places the candidates (XQ-23) |
| XG-086, XG-100, XG-106; XG-013, XG-015, XG-020, XG-030, XG-031, XG-032, XG-043 to XG-047 | World bosses (C.14) | Mover (roaming within lairs), unless A10 fixes the lair | Night call-in, dockside band, bar talk, tracks, buoys, bait, animals | At least 4 candidate lairs (the working figure; XQ-47 asks the map thread, whose C.14 row says "two or more"), except where an adopted idea fixes the lair and the seed picks only what it leaves open (A10: the Wolfman, the Blob, the bat); tracks fresh 1 day; words never give the lair. Kuthulu (in XG-051) is summoned, not hunted, and is no subject; Barnacle Davey keeps his galleon (A10) | 47 to 50 (each boss sheet names its lairs, tracks and lines) |
| XG-083 | Strays (C.11) | Mover (by night) | Chop-shop chatter, bar talk at car meets, scanner | Each Stray has 5 to 8 haunts on the expressway and pull-offs (A5) and appears only under its C.11 condition (rain, a full moon, a car class, a highway at an hour); seen is P4 | 61 |
| XG-093 | Legendary weapons (Gate 22) | Chain, contested | Bar talk, informants, instant photos, the city's signs | 3 to 5 links, each seeded among at least 4 candidate sites (A6); one of a kind per world, the chain live whenever the legend is not in the player's hands (ED-215); a rival hunter (A6) | 22 (WPN.LEG `rumour_chain`, Gate 10: each link's candidates) |
| XG-012 | Ghost Yachts | Event (MI-024's fog bank) | Dockside band, night call-in | The fog bank under the Cliffs, midnight to dawn on fog nights (A10); the seed picks each night's drift and the safes; P4 by sight inside the fog | 49; 51 |
| XG-002, XG-054 | Hauntings and the Ghost Crushers | Cache (a house) and event | Night call-in, bar talk | Era 2 only; the house is world, the haunting is the lead | 45; 8 |
| XG-010 | Hangar 18-B's saucer | Cache | Informants, the web's boards | Era 2; P3 at most by words | 21; 40 |
| XG-006 | The Floor 13 vault | Cache (heist target) | Informants, henchmen on watch | Heist intel is leads (P3 by words, P4 by casing) | 44 |
| XG-084 | The Alibi Hotels' hidden floor and contacts' chains | Person and cache | Concierges (B12) | The floor's existence is a lead; entry is by rank, never by lead | 46; 5 |
| XG-104, XG-108, XG-113 | Moves learned from street performers | Person | Barbers, bar talk, the city's signs (MI-160's brass steps) | Each performer keeps a schedule; seen is P4; D-81's "just get the move" | 72; 73 |
| (Gate 8 B5) | MI-066's masters | Person, fixed (A10) | Only the three helped performers' lesson lines and each master's physical clue; no barber, informant or other source names a master | Each master at a post under the teacher rule (ED-160; Gate 8 B5); guide-able by design (A10) | 70; 72 |
| (Gate 7) | The Retired (MI-153) | Person | Bar talk, informants, contacts | Found by habit with no markers (Gate 7) | 7; 89; 46 |
| XG-105 | Exploration finds (skins, costumes, sneakers) | Cache | The city's signs, instant photos, MI-121's grammar | Vessel contents seeded; vessels fixed | 25; 33; 80; 81; 86 |
| XG-111 | Fishing grounds and runs | Mover (seasonal) | Dockside band, bait shops (as barbers) | Runs move with the season (Gate 90) | 51 |
| XG-087 | Radio as a rumour source | Source | (B3) | This gate writes the four Era 2 slots | 11 (here); 74 (broadcasts) |
| ED-132 (XD-10) | The shadow web store | Source and market | (B14, D4) | Listings, seller reputation and scams are rumour-grade | 92 (prices); 45 (stings); 9's seams ruled in J (ED-218) |

**Rule for every owning gate (spec template field 19, Gate 2).** A spec states, for each thing it hides: its subject kind; its candidates (at least 4; for a chain, at least 4 per link; for a relocated store, at least 3 districts it can move to and at least 4 sites in each), and **every free tell it gives**, showing that the free tells together never leave fewer than 4 candidates (A6); the sources that hear it and the highest rung each gives; its candidates as a **tree** (district, area, site), with the seed's odds where it does not pick evenly, and at least 3 places with none over half the weight at every rung a source is to speak (A3; XE-04: Gate 11 derives each live set from these facts, so the owning gate writes no false-lead pool); **each free tell as the set of candidates it leaves**; its tells (the world's P4); its clock (a cache's refill, A5); and anything an adopted idea or a passed gate fixes, with what the seed still chooses or why it is guide-able by design (A10). A spec that hides nothing writes "none". Gate 12's integration check reads this field.

---

## D. The phone and the laptop (ED-194; ED-195)

### D1. What the phone is

In Era 2 the survivor carries the phone he had by the end of M-C3-02 (DOC-04 section 15), with the contacts the story gave him. The sandbox adds contacts as he meets people. The phone has these pages and no others:

| Page | What it shows | What it never shows |
| --- | --- | --- |
| **Contacts and calls** | People the survivor has met, each with a photo he took or none. He can call a contact who has answering lines (DOC-04 section 15's rule) | Trust levels, ranks, where anyone is |
| **Messages** | Texts and emails (DOC-04 section 15; TX-10), including contacts' tips (B15) and Loyal workers' leads (B7), and C.1's incidents ("Incidents pop up on your phone"), which name a place in words, never as a pin (a4 M-8). A tip is copied into the Lead Book when read | A list of tips by subject |
| **Camera** | The survivor's own photos. Any photo can go into the Lead Book (B5) | Any label the survivor did not write |
| **The map** (C.13's footprint map) | A street map with the survivor's own position as a dot, which drifts and fails where MI-080 says (Chinatown's floor, the Iron Cradle's canyons, under the Beltway, underground, under water, the Reserve's fog); each area's Crime Level (Quiet to Militarized) as a shade; the boarded shells of stores that moved (a2 M-14) | Where any store went; any subject; any pin; any mark but the player's own pencil (on paper, A7) |
| **The Read** (SB-033; Gate 5 T7; Gate 77) | The outfit's live Read card | A rank or a score beyond the Read's own axes |
| **The shadow web store** (Era 2; only for an owner of a base of any size, ED-132) | Listings, boards, orders (D4) | Anything a counter sells exclusively (ED-132 item 1) |

**The Ledger is not on the phone** (Gate 5 left this to Gate 11). The Ledger's public pages stay in the Assay Office window and the other places Gate 5 lists, where the world shows standing. A phone page would be a readout list, which Gate 5's no-hand-holding rule and P13 keep out.

### D2. Contacts

- A contact is added by a scene or a meeting: introduced, hired, sold to, bought from, or helped.
- The story's rule holds: nobody who believes the survivor dead can call or be called; reaching them is a scene (DOC-04 section 15).
- A contact the player has wronged (robbed, betrayed in a feud, shorted) stays in the phone and is **hostile** until made right (A3): its tips are true half the time, and 1 in 5 of its false tips is a set-up.
- Story contacts keep their story pools. Sandbox lines are written for sandbox contacts only.

### D3. The footprint map

The page is C.13's: one shade per map area for its Crime Level 0 to 4, and a small boarded-shop symbol where a store used to be. It updates when the player next opens it. It is a record of the player's own damage, not a guide: it shows where not to go for easy money, which is C.13's point.

### D4. The shadow web store (XD-10, ED-132): rumour-grade

ED-132 sets the store: Era 2, reached from the phone or a laptop at a base, for base owners only, cash from a stash, delivery to a base, a markup and a wait, contraband the counters never sell, flash auctions, seller reputation and scams. Its prices are Gate 92's. This gate sets what makes it rumour-grade:
- **Listings** are a seller's words and one photo. The engine decides when a listing is placed whether it is genuine, by the seller's record (below). Nothing marks a listing as safe.
- **Seller reputation is vouches:** NPC buyers vouch after 1 completed sale in 3. The player, and any visiting player, may vouch too, and those vouches show on the listing, but **the scam rate reads only NPC buyers' earned vouches** (a3 M-9; ED-218), so a run of cheap orders cannot farm a seller's rate down, and a player's vouch is only words to other players. Vouches can be bought by a seller (1 seller in 10 has bought vouches, and nothing says which). **A seller with bought vouches scams at the rate of his earned vouches only**, so the bought ones are a lie the scam rate does not believe.
- **Scam rates by vouches:** 0 to 1 vouch, 30% of orders are scams (the cash goes, nothing comes); 2 to 9, 10%; 10 or more, 3%. A seller with 50 or more vouches has a 1% chance every 30 in-game days (30 hours of play) of an exit scam: every open order with them is lost.
- **Stings.** Some sellers are police (Gate 45 sets the rate by the buyer's Heat). A sting delivery is raided at the base.
- **The boards** (B14) carry rumours about sellers and goods: true half the time. The player learns which sellers are good the street way: bar talk, Loyal workers and informants can say whether a seller is genuine. **Seller and hour leads are not place leads (a4 M-7):** a seller lead says "genuine" or "a scammer", true at its source's rate, and a false one says the opposite; families, trust, agreement and the family's repeat rule (A2) work as for places. The player weighs it against the seller's public vouch band, which is this save's own evidence (ED-220).
- **Flash auctions** are announced only by rumour: a lead gives the in-game hour, true or false at its source's truth rate; a false hour is drawn evenly from the other hours of that in-game day (the auction's live set: the seed picks its hour evenly), so the hour named never tells its truth; the auction is open for 10 minutes of real time.
- **The laptop** at a base shows the same store with bigger crates for bigger bases (ED-132). It shows nothing the phone does not, beyond that.
- Nothing bought on the web raises store rep (T5) or maker loyalty (T17), and web cash is physical cash from a stash (XC-01), as ED-132 rules.

---

## E. Adopted ideas carried here (C0 g)

Each idea below lands at Gate 11 (Gate 1 section E and Gate 2's addendum). This gate writes each one's place in the engine. The idea's own gates write the rest. The map ledger's agreed critics' fixes are conditions, and are met as stated.

### E1. Map session 5 and the session 5 corrections

| Idea | In the engine | Conditions met | Era 1 (Gate 8 A6) |
| --- | --- | --- | --- |
| **MI-121 The Hiding Grammar** | The P4 rule for every cache: each district hides in its own way (cellars in Old Downtown, towers' cores in the Hood, plant floors in New Downtown, cliffs and stairs in the Cliffs, sand and walls on the Strip and Latin Town, boxes and water at the Docks, signs and girders in Chinatown, rock and tide in Little Okinawa, machines in the Iron Cradle and El Barrio). Vessels are fixed; contents are seeded (A6). Its find rule ("a find is the right to something money then builds") is decided by ED-076 (Gate 4 J10) | MI-184's hidden rooms are registered as MI-121 vessels (session 6 fix) | Open (Gate 8's ruling) |
| **MI-122 The Chalk Code** | A sign source (B8): 30 signs, taught by Deacon Abernathy three for each favour. "A box with an X" is a P4 on a cache; "a spiral" (something big seen here) is a P3 on a boss from Day 1; **the boarded-store arrow** on a moved store's shell points toward the district it moved to, never its door (a P1 tell, C; A10) | The teacher's camp is the map's | Open: the marks, the grounded caches and **Abernathy's sign lessons, for favours that pass Gate 8 B5's task rule** (they are Era 1 free-roam acts; XF-559); the spiral and the store arrow are Day 1 (no boss and no robbed sandbox store before then) |
| **MI-123 The Benchmarks** | A navigation aid: the 1891 survey sheets read the benchmarks' own heights and lines. They do not translate MI-127's 1904 addresses (an 1891 sheet cannot know 1904 numbers: MI-127's critics' fix; a3 M-6) | — | Open (Gate 8) |
| **MI-125 Homing** | An animal source (B9): a released bird flies home to its loft (P4). A kept bird does two things, as the idea says (a1 M-4): it **calls the player's henchmen** from outside Brain-Link reach (an order goes out; reports come back by text or in person, B13), and it **plants one false rumour a week at a bar's loft**: the player writes a false lead on one subject naming a wrong place; it is overheard in that bar for 3 in-game days; an NPC rival hunting that subject (A6) who hears it loses 2 in-game days, once per subject per rival; the player's own Lead Book marks it "planted" | Rookwood's crows untouched | Open: following birds home to the lofts and the race trophies; **the loft stashes are Era 2 finds** (the idea's era line), and the messenger uses are Day 1 |
| **MI-126 The Yellow Signs** | A sign source (B8) and the crank radio's numbers station (B3), with declined MI-188's pad and drops folded in; the shelters' contents refill on the cache clock (A5) | 40 sealed shelters fixed on the map, only contents seeded; the depot squared with Atom-Ville by the map | Open: the signs and shelters; the Geiger counter's clicks near Era 2 things and **the numbers station are Day 1** (a broadcast is rumour, A9; a1 M-1) |
| **MI-127 The Ghost Signs** | A sign source read only when the wall is wet; the 1904 address is a P3 that only MI-141's old city directory turns into a door (the critics' fix: MI-123's 1891 sheet cannot; a3 M-6) | Lands at Gates 11, 77 and 25 (Gate 2's correction) | Open: **the signs and the rain only**. The walled-up stock is an Era 2 find, as the idea's era line says ("The signs and the rain are world. The walled-up stock is an Era 2 find."; a1 R-7) |
| **MI-147 The Prism Lights** | A sign source: violet dots underfoot are the P3 tell for the buried street; its shops are caches | Clear of FG-67, FG-51, FG-116, MI-014 and MI-054 | Open (world, explorable) |
| **MI-157 The Widow Light** | A chain of 8 lens panels, each a cache with its own trail (a chandelier, a teahouse ceiling, a back-bar, a bank lobby, the Breakers' scrap, the Pledge House, the Backlot's prop store, the seabed). Relit, the beam is the player's mark on the city | Whether it is MI-066's dark light or renamed is the map thread's call (session 5 fix) | The dark lighthouse and its keeper are world; **the panels are Day 1**, as the idea's era line and the map's passed era state give (map Gate 9 ES-122: "The dark lighthouse and its keeper are world."; a2 M-12) |
| **MI-046 The Pylon Line** (Gate 1 E: Gates 25 and 11) | Chop Radio's photo wall is the roaming skins' rumour board (B17, a new Image source); Chop Radio is the scanner chatter (B3); the skins' routes keep to the line (A5); burning the wall blinds rivals for 3 in-game days and is rebuilt (B17) | The map sites the line and the shack (MI-046's place) | Open: the line, the camps and the shack are world and can be climbed; the wall holds no subject and Chop Radio plays only story pools until Day 1; the skins are above the line (B17) |
| **MI-199 The Summit Registers** | Caches at the city's extremes; signing is Gate 5 H's exception; a new page each season, on the cache clock (A5). A re-signing earns no new Ledger entry and no Notoriety: each register counts once, as Gate 5 T10 says (a2 M-11) | The trench register needs an Era 2 sub and stays clear of the Good Standing's wreck | Open, as Gate 8 rules; the deepest is Day 1 |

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
| MI-166 The Fata Morgana | Event; a dawn mirage after a cold night shows the ghost town, which no road shows (a P2 lead from the world); its houses are caches (a4 M-6: Critic A's choice of the airstrip or the ghost town, made here as the ghost town, so no plane or C.7 certificate is needed) | Open | — | A dawn mirage after a cold night (the inversion fix); the ghost town and what it holds | 11 alone |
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
| MI-178 The Occupants | Persons, found by habit (the welder at his funnel, the recluse in her anchorage; Gate 7 C7's terms, scope and raid rules stand, with Gate 9 E4) | Open: meeting them as people, **with no sandbox line**: what they say in Era 1 is the story's ambient pool or nothing (Gate 8 E; a1 M-1) | Their services (Gate 7) | The welder cuts no seal (DOS-02); the bridge is not FG-31's drawbridge | 7 |
| MI-179 The Last Train | Event (monthly) and relocator; the halt is found by timetable scraps (A10) | Open: finding the halt and watching the train | The game and the auction (Gates 42; 83) | A deed sold aboard is never a base plot (plots hang only on MI-097's wall) and a deed at auction is Era 2 (C.3); the tokens no longer repeat MI-180's dead guest (A10) (a4 M-6) | 42; 83 |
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
| MI-197 The Statue | Chain: the proof trail in four seeded steps, each piece of proof with who holds it and where (A10; a3 M-5) | Open: the trail and the proof | What the city does with it | The trail has real steps and places (A10) | 11 alone |
| MI-199 The Summit Registers | (E1) | | | | 5; 53 |

**Declined session 6 ideas, considered and not used (a1 M-19):** MI-170 The Whale Fall, MI-183 The Forty-One, MI-193 The Cable Landing, MI-196 The Lit Window, MI-198 Echo Night (held for later by Rachel, 06:48Z) and MI-200 The Daredevils were declined by the map's critics, and this gate uses none of them. Declined MI-188 is folded into MI-126 only because its critics asked for that.

**No idea fails a test outright.** Two (MI-180 and MI-182) open only on Day 1, because test 2 or 3 bars their Era 1 part. One part of MI-192 waits for Day 1.

**XQ-46 (to the story thread).** The world-clock events (MI-161, MI-162, MI-164 to MI-169) may fall in Era 1 free roam, because Gate 8 A6 opens their grounded finds in Era 1. The story owns Era 1's calendar and weather. **Working assumption (ED-197):** they fall in free roam only, never during a mission, a sequence or a story call, and never on a date the story names; Gate 90 places them. The story thread may veto.

---

## F. Depth (program R-4) for the engine

- **(a) Minute one.** On Day 1 a player walks into a bar and hears, unprompted, that "somebody's been riding round with a gold-plated shotgun in his trunk, out by the Docks". The player has a lead in the Lead Book. No marker appears. They can go to the Docks and look at trunks, or ask the bartender.
- **(b) Hour ten.** The player has met a dozen contacts and learned whose leads hold. They wait for two leads to agree before driving across the city, they fit a scanner to the car, they have climbed to Chop Radio's wall, they know a Hood find is in a tower's core and a Docks find is under water. They have chased stale leads and learned to read which way a mover went.
- **(c) Hour fifty.** Mastery is a network: three bartenders and a chop-shop foreman at trust 5, Loyal workers texting from four areas, henchmen on watch at the sites that matter, kept birds calling the crew from out of reach, and the climb to Chop Radio's wall before anyone else reads it. The best players read a district on sight, plant false leads for rivals, and beat contested hunts by days. They also read the web: which sellers are real, which boards lie. What separates them is judgement about truth, not a list.
- **(d) Customization.** Which sources to cultivate; where to send henchmen; which leads to chase; a base's cork board and radio fittings; the paper map's pencil marks; what to tell rivals.
- **(e) Stakes.** Time lost on false and stale leads; ambushes from set-ups (1 false lead in 5 from a hostile source); a burned wall that blinds the player too; a contested prize taken to a rival's headquarters, where it has to be taken back by force; henchmen spotted and hurt; cash lost to web scams and stings.
- **(f) Money.** Paid leads ($5k to $25k; Lo Pike's inside J8), drinks and tips, services at barbers, a scanner ($2k), paper maps ($20; MI-080's $5), bait and buoys, henchmen's wages, goodwill bought back ($5k). It pays in finds: the engine is how the Find route (C.8) earns.
- **(g) Links.** Section J.
- **(h) Era 1.** A9: the world's signs and grounded finds work; the spoken sources are the story's own.

---

## G. Numbers (C0 d)

- **One in-game day is one hour of play** (ED-069). Every "per day" here is per hour of play.
- **Paid leads** ($5k for P2, $25k for P3; no paid P1 since version 3) have no Gate 4 row. They are set here and passed to Gate 92. A P3 lead is **13%** of Gate 4's S1 hour ($192.5k) and **23%** of S1's lowest play style ($109k), paid once, and it can lead to a find worth more; at S4 ($9.6M an hour) it is pocket money, and B12's one P3 per kind, district and week, not the price, is what holds a rich player back (a1 M-5).
- **Gate 4 J8** caps five named costs at "No more than 10% of the target's hourly income": turf tax, protection, tribute, **Lo Pike's tip** and contracted hitmen. Lo Pike's leads are priced inside it, from Gate 4 C's own figures (B12). A fixer's fee and a bartender's $200 tip are not among the five, so J8 does not bind them; their real share of an S1 hour is stated above for Rachel's veto (ED-198).
- **Fittings and services:** barbers' $40 to $400 sit inside Gate 4 F148's haircut row ($25 to $500), and a shine at a restored throne is F059's; the $20 paper map, MI-080's $5 enclave maps and the $2k scanner are new, set here, to Gate 92.
- **Web store prices** are Gate 92's (ED-132). The scam rates (D4) are rates, not prices.

---

## H. Canon, era, names and limits

- **(b) Canon.** The phone follows DOC-04 section 15 (who can call whom). The story's radio and street pools keep their content; this gate adds Era 2 slots and lines only. No subject is placed on a seal site, Stein Island, the Supermax, or a story place the story program has fenced off, and no false lead points there (A3). MI-181 stands as Gate 8 rules it.
- **(c) Era.** A9 and E2. Nothing above the line has a lead in Era 1.
- **(e) Names.** New working names, each descriptive under Gate 3 A2: the Lead Book, the night call-in show, the dockside band, the chop-shop scanner chatter, the classified adverts, the boards, vouches, the photo wall. Deacon Abernathy is the map's (MI-122). No real station, show, app or website is named. **"Instant photos"** replaces the GDD's trademarked word everywhere, as Gate 3 changed it (a1 R-6); "Chop Radio" is MI-046's own name.
- **(f) R-8.** No subject, lead, set-up or rival involves a minor. No Troop 66 scout appears in any source or rival crew (XQ-11).
- **(k) Troop 66.** The engine holds no subject for the troop's arsenal (XG-036): nothing of it can be found or bought.

---

## I. Decisions, questions and ideas

| ED | Call | Why |
| --- | --- | --- |
| ED-191 | One engine: six subject kinds; leads with a rung (P1 district to P4 the spot), a truth state, a source and a day; words never give P4; two agreeing leads from different families confirm each other (amended in version 3: they do not climb a rung); clocks on the world clock; the never-a-marker list (A7) | The roadmap's deliverable; P7; C.14's no-markers rule extended to every hidden thing |
| ED-192 | Truth is decided when a lead is given, by source rates (B1); trust 0 to 5 per contact, +5 points a level to a ceiling; false leads name real places of the right kind; set-ups 1 in 5 from a wronged party. **Amended in version 2 (a1 M-7 to M-9):** base rates at trust 0, contacts start at 1, goodwill restores 1; true and false proved at the named place, stale counts as true; false places drawn from every place of the kind, never the true district or area, never repeated; one hostile rule (50%, 1 in 5 false leads a set-up). **Amended in version 3 (a2 R-1, M-6, M-7):** a false lead points inside its source's hearing, never at the true place; across families false leads never coincide, within a family they echo 1 time in 2; agreement confirms and does not climb; "made right" defined; a henchman's report proves a lead. **Amended in version 4 (a3 R-1, M-8):** every subject has a false-lead pool (its own candidates; the Pylon Line's corridor for skins; the ground an adopted idea fixes for A10's subjects), written under field 19, and a false lead names a place from that pool inside the hearing, so a guide's list or the lore cannot sort leads (A6 counts it); a source speaks of a subject at a rung only where its hearing holds at least 3 pool places, widened ring by ring, and a rung whose pool holds fewer than 3 citywide is never spoken; a false lead never names a place another family's open lead on that subject names, stale leads included | Reliability with rules and numbers (acceptance 3) |
| ED-193 | The per-save seed sets contents, routes, sites, lairs, schedules, false places and open codes; never places, grammar or sources; every seeded choice among 4 or more candidates (a relocated store: at least 3 districts, at least 4 sites in each, XQ-23); contested subjects with a 20-day rival who takes the prize to a headquarters. **Amended in version 2 (a1 R-3, R-4):** the seed also sets each chain link among at least 4 candidate sites, and the cache clock's fills (one vessel in four) and refills each season; the guide test is counted in visits (A6). **Amended in version 3 (a2 R-2):** no free tell narrows a seeded choice below 4; a relocated store moves to one of at least 3 districts and one of at least 4 sites there, never its last two; the guide test assumes a guide that lists every candidate **Amended in version 4 (a3 M-2, M-10):** a robbed store's site is chosen evenly among the district's candidates, with no last-two exclusion; MI-122's chalk X (1 filled cache in 4) is the one exception to the free-tell floor | The GDD's per-save seed, applied to all; acceptance 2 |
| ED-194 | Leads live in a paper Lead Book, not on the phone. The phone's pages are contacts, messages, camera, the footprint map, the Read and the web store. The Ledger is not on the phone | Gate 5 F item 5 left the Ledger to this gate; no readout lists (P13) |
| ED-195 | The web store is rumour-grade: listings and boards true by seller record; vouches (some bought); scam rates 30%, 10% and 3% by vouches; exit scams; stings by Gate 45; flash auctions announced only by rumour | XD-10's "seller reputation and scams" made concrete |
| ED-196 | Radio gains four Era 2 slots (night call-in, dockside band, scanner chatter, classifieds), 80% true; the crank radio's numbers station (MI-126, with MI-188's pad folded in) | GDD p13's "chop-shop radio chatter, dockside rumors"; C.13's "overheard radio"; XG-087 |
| ED-197 | Session 6's class rule rulings (E2); world-clock events may fall in Era 1 free roam, never in a mission, a sequence, a call or on a story date (XQ-46's working assumption) | Gate 8 A6 hands the rulings here and already opens those events' finds |
| ED-198 | Paid leads $1k, $5k and $25k by rung (P1 withdrawn in version 3, a2 R-1); drinks, tips, services, the scanner, the paper map; to Gate 92. **Amended in version 2 (a1 M-5, M-6):** a $25k P3 lead is 13% of Gate 4's S1 hour and 23% of S1's lowest style; fixers' fees are not J8 costs, Lo Pike's are and sit inside the J8 cap; barbers sit inside F148, shines F059 | No Gate 4 row for fixers; J8 binds only its five costs |
| ED-199 | In Era 1 the spoken sources play only the story's pools; the world's signs and the Lead Book work for grounded finds only | Gate 8 A2: the sandbox writes no Era 1 rumour |
| ED-215 | Caches refill on the world clock (MI-121: one vessel in four filled; an emptied vessel waits for the season's turn and its district refills another); the same clock for shelters, buried shops, paintings (another work of the collection goes missing) and registers (a new page); a legendary weapon is one of a kind per world, and its chain is live whenever the legend is not in the player's hands, reseeded each season (the reading of MD-09 for unique items) | MD-09 ("no one time events"); Gate 4 J10; MI-121's rules (a1 R-3) |
| ED-216 | Where an adopted idea or a passed gate fixes a subject's place, clock, tell or pointer, the engine keeps it and the seed chooses only inside it; otherwise the subject is guide-able by design, listed with its reason (A10): the Ghost Yachts in MI-024's fog bank, the Wolfman (MI-052), the Blob (MI-053), MI-066's masters, MI-157's panels, Barnacle Davey and the riddle chains. Henchmen report presence and a tell, never the spot; paid leads are bought by kind and district, at most one paid P3 per subject per in-game week. **Amended in version 3 (a2 R-1, R-2, M-8):** henchmen watch only sites a lead names, at most 2 per subject; a tell never singles out the vessel, vehicle, door or person; fixers sell P2 and P3 only, never say "none", and a sale proves nothing **Amended in version 4 (a3 M-1, M-5, M-7, M-10, M-11, O-1, O-3):** paid leads: one subject per kind, district and week (a decoy when none is there), one P3 then P2s, so a sale is never a presence check; A10 gains the Kraken's Maelstrom (printed times seeded), MI-179's Last Train (scraps and tokens seeded) and MI-122's X; MI-197 leaves A10 as a seeded four-step chain; wall photos show the kind of carrier, never which one; bait reaches 300 m; henchmen watch only sites a source's lead names | Adopted ideas and passed gates bind (C0 b, g); ED-191's "words never give P4" (a1 R-2, R-5) |
| ED-217 | MI-046: Chop Radio on pylon 31 is the scanner chatter; its photo wall is an Image source (6 sightings, 2 new a day, P3); burning it blinds every skin rival and the player for 3 in-game days, the Tweakers turn hostile for 7, and the shack is rebuilt; skins' routes keep to the Pylon Line | MI-046, landed here by Gate 1 E (a1 R-1) |
| ED-218 | Where Gate 9 (passed) is silent on leads: the seed, every subject and its clocks are the world's state (Gate 9 A2's "city's state"), so a hosted world runs on the host's seed; the Lead Book travels with the character, like the Grudge Book, but a lead belongs to the world it was heard in: in another world it reads as another city's and cannot be chased there, and leads heard as a visitor go dead at home; no game action hands a lead from one player to another; on the web store the scam rate reads only NPC buyers' earned vouches, and players' vouches are words on the listing (J, D4) | Gate 9 v6 passed on 9 December and set none of these (a3 M-4); A2's table does not list the Lead Book, so Gate 12's integration check records it beside Gate 9 A2 |
| ED-219 | XE-04's rebuild of the truth layer: each subject's live set (candidates from field 19's tree, cut by its idea's fixed ground and every free tell standing in the world, with the seed's odds); every output reads only the live set and an independent truth draw (A11); false leads drawn by the wheel with the live set's weights; a rung spoken only with at least 3 places and none over half the weight; hearings choose subjects by live set; one family's later leads at a stop repeat its first; agreement, trust, Insight, the wall, henchmen, the player's own searches, P4 tells and A10's gifts are the declared channels. Amends ED-192, ED-193 and ED-216 (B12's decoys and the widening withdrawn) | Attempts 2 to 4 each found an output that read the true place by an undeclared path; the pattern and outside reports (q = p) |
| ED-220 | Readings for Rachel's veto (the criteria challenger's CC-1, CC-2, CC-4): criterion 2 is the fixed-fact test (knowledge the same in every save never leaves fewer than 4 candidates, never sorts leads at their rung, never tells presence for certain at P1 or finer), with "words never give P4" and "no repeatable sale, question or silence tells presence for certain at P1 or finer"; this save's own evidence may move the odds. A source's rate is its base rate before the player's own evidence; an exploit holds the gate only if it fails the fixed-fact test, lets money or crew skip the last step, or cannot work as written. Briefs quote the roadmap and keep passed gates' status current | The GDD's words ("so online guides never work"); program section 3 (critics judge against the roadmap entry). Version 5 meets the stricter reading too (A6), so it does not lean on this one to pass |
| ED-221 | Deferrals and legends (CC-3; a4 R-2): only NPCs take a legend; no other player's raid takes or holds one; sale, loss and relocation are Gate 22's, bound by Gate 9 A3, Gate 10's once-per-world rule, ED-215 and Gate 4 I14. Per-subject counts (a moved store's sites per area, XQ-23, XQ-47) are the owning gates' and the map thread's under field 19, checked by their phase's integration gate. Amends ED-215 | Passed Gate 9's raid takes no weapon and a legend never leaves its world; the roadmap gives sale and loss to Gate 22 |

- **Questions:**

| XQ | Question | Who answers | Working assumption |
| --- | --- | --- | --- |
| XQ-47 | Map Gate 1's C.14 row gives "Two or more candidate lairs per boss"; this gate's guide test uses at least 4 (ED-193), and at least 4 inside any district a boss's free tells point to (A6). May the boss gates name at least 4 candidate lairs for each boss whose lair no adopted idea fixes (A10)? | Map thread | Yes, 4 or more where the ground allows; where the map can give only 2 or 3, the boss gate says so and the seed's other choices (which den, which drain, which belfry, the route) carry the guide test |
| XQ-46 | May the world-clock natural events (MI-161's eclipse, MI-162's falls, MI-164's snow, MI-165's dust storm, MI-166's mirage, MI-167's glowing tide, MI-168's bore, MI-169's drought) fall in Era 1 free roam, since Gate 8 A6 opens their grounded finds in Era 1? | Story thread | Yes, in free roam only: never during a mission, a sequence or a story call, and never on a date the story names. Gate 90 places them (ED-197) |
- **XQ-23 (map thread), updated in versions 3 and 4:** a relocated store needs at least 3 districts it can move to and at least 4 candidate sites in each (A5, A6), so at least 12 sites per store; since version 4 the site is chosen evenly with no exclusion, so 4 per district is enough (a3 M-2); the map thread sets the real figures.
- **Conflicts:** none new. Version 2 keeps every adopted idea's fixed place and clock (A10), so no entry is needed; MI-127's stock stays in Era 2 as the idea says. XQ-23's candidate-site count and XQ-47's lair count stay with the map thread; 3 districts by 4 sites, and 4 lairs, are working figures for the guide test only.
- **Open findings closed here (a1 M-2):** XF-559 (Abernathy's sign lessons open in Era 1 under Gate 8 B5's task rule, E1; the duel doctor's card code stays Gate 70's); XF-527 for Gate 11's part (the welder and the recluse are Persons found by habit, E2; their scope and raid rules stand in Gate 7 C7 and Gate 9 E4; Gate 37 keeps the lock catalogue); XF-551 for Gate 11's part (MI-074 and SB-017, SB-027, SB-033, SB-034, SB-035 and SB-037 do not land at Gate 11; none is ruled here).
- **Ideas (C0 g):** E1 and E2 carry every idea Gate 1 section E and Gate 2's addendum land here: MI-046 (B17), MI-121, MI-122, MI-123, MI-125, MI-126, MI-127, MI-147, MI-157, MI-199, and the 33 adopted session 6 ideas (MI-161 to MI-169, MI-171 to MI-182, MI-184 to MI-187, MI-189 to MI-192, MI-194, MI-195, MI-197, MI-199). Declined MI-188 is folded into MI-126 as its critics asked.
- **Proposals (C0 h):** XQ-46 waits on the story thread; XQ-47 (lairs) waits on the map thread; MI-157's identity waits on the map thread; MI-171's casing use waits on Rachel (MD-13 is the map's decision). Each is marked as waiting where it appears.

---

## J. Links (R-4 g)

| Gate | The rule on this side | The other side |
| --- | --- | --- |
| 2 | Field 19 is filled by naming a subject kind, candidates, sources, tells and a clock (C) | Every spec |
| 5 | The phone shows no rank; the Ledger stays off the phone; Insight's weekly lead (B16) | T7, T10, T15 |
| 7 | Henchmen on watch (B13); the Retired found by habit | Henchmen's wages and injuries |
| 8 | A9 and E2 apply A2 and A6 | The era line |
| 12 | Reads field 19 in every Phase 1 spec, including any fixed subject a gate adds to A10 | Integration |
| 22 | Legendary chains are contested subjects, each link among at least 4 candidate sites; one of a kind, the chain live while nobody in that world holds it; taken only by NPCs; sale, loss and relocation are Gate 22's, bound by Gate 9 A3, Gate 10's once-per-world rule, ED-215 and Gate 4 I14 (A6; ED-221) | WPN.LEG rows and `rumour_chain` (Gate 10) |
| 25 | Roaming skins' route rules, kept to MI-046's Pylon Line; Chop Radio and its wall (A5, B17) | The skins, the carriers' list, which skins are contested |
| 36 | Relocation's sites and regulars (A5, B11) | Robbery, and the shell left behind |
| 40, 63 | Chop-shop chatter (B6); the scanner fitting | Garages and fittings |
| 42 | Loyal workers' leads (B7) | The workers |
| 44 | Heist intel as leads (C) | Heists |
| 45 | Set-ups, stings and the Watcher | Police and escalation |
| 46 | Concierges as informants (B12) | The Alibi Hotels |
| 47 to 50 | Tracks, buoys, bait, the night call-in (B9 to B10); at least 4 lairs (XQ-47), except where A10 keeps an idea's fixed lair (the Wolfman and the Blob at 48, the Ghost Yachts' fog bank at 49 and 51, Davey at 49) | Boss sheets |
| 61 | Strays' haunts (C) | The rival roster |
| 70, 72, 73 | Teachers as persons with schedules; MI-066's masters fixed at their posts, pointed to only by lesson lines and clues (A10) | The teachers |
| 74 | The four radio slots are rumour items, not broadcasts | Broadcast moments |
| 87 | The cork board and base radio fittings | Bases |
| 90 | Events' intervals and the drought, snow and eclipse dates (ED-197); the cache clock's season (A5; ED-215) | The world clock |
| 92 | Paid leads and fittings; the web store's prices | The spreadsheet |
| 93 | The seed's candidates are the map's places | Map sync |
| 9 (passed 9 December) | Gate 9 sets none of this, so this gate rules it (ED-218; a3 M-4): a hosted world runs on the host's seed, its subjects and clocks being the world's state (Gate 9 A2: "boss spawns and their clocks"); the Lead Book travels with the character, but a lead belongs to the world it was heard in, reads as another city's elsewhere and cannot be chased there; no game action hands a lead between players; no other player's raid takes or holds a legend (A6; ED-221); the web store's scam rate reads only NPC buyers' vouches (D4) | Gate 9 A2's table; Gate 12 records the Lead Book beside it |

---

## K. Record (author's self-check against the acceptance)

1. **Every "no map markers" system in the register uses the engine.** C lists each one with its subject kind, sources, rules and owning gate, and binds every spec through field 19.
2. **The engine is anti-guide.** A6: the per-save seed sets every open choice among at least 4 candidates, chain links included, no free tell narrows a choice below 4, and caches refill on the world clock (A5); even with a guide that lists every candidate, each choice costs up to 4 visits, henchmen cannot sweep a list, and words never give the last step (A2). Every output reads only the subject's live set and an independent truth draw (A3, A11), and false leads are drawn with the live set's own odds, so for a player holding every fixed fact and every free tell a lead is true at its source's rate wherever it points (A6's count and worked cases); no source's choice, silence or sale reads where a subject really is (A11, B12). The player's own evidence moves the odds only through the declared channels (A11; ED-220). Where an adopted idea or a passed gate fixes a subject, A10 keeps it and says what the seed still chooses or why it is guide-able by design. Money and crew buy speed up to P3, never the spot (B12's worked example).
3. **Each source has rules and numbers.** B1's table and B2 to B16: rung, truth, rate and cost for each.
4. **XD-10.** D4: listings, seller reputation and scams are rumour-grade, reached through the phone or laptop.
5. **The phone.** D1: its pages, including C.13's footprint map; the Ledger decision.
6. **C0.** (a) F; (b), (c), (e), (f), (k) H; (d) G; (g) E and I; (h) I; (i) every gate cited has passed (Gates 9 and 10 on 9 December), and Gate 9's silences are ruled in J (ED-218); (j) no competition here; (l) nothing is a chore: barbers also groom (B4), and no source asks the player to repeat a task for its own sake.

---

## L. How attempt 1's findings were fixed (version 2)

| Finding | Fix |
| --- | --- |
| R-1 MI-046 The Pylon Line not carried | E1 row; B17 (Chop Radio and its photo wall: family Image, P3, 6 sightings, 2 new a day, the 30 m climb); burning blinds every skin rival and the player for 3 in-game days, the Tweakers hostile for 7, rebuilt on the fourth day (MD-09); skins' routes kept to the line (A5), the seed choosing stops within it; Era 1 state (A9, B17); the ideas claim in I corrected; ED-217 |
| R-2 generic rules over fixed subjects | A10's rule and table (ED-216): the Ghost Yachts are an event in MI-024's fog bank; the Wolfman (MI-052) and the Blob (MI-053) keep their fixed places and clocks, the seed picking dens, bunkers and drains; MI-066's masters at their posts, pointed to only by lesson lines and clues, barbers and informants removed; MI-157's panels, Davey and the riddle chains guide-able by design with reasons; no departure remains, so no conflict entry |
| R-3 caches gone once taken | A5's cache clock (MI-121: one in four filled; an emptied vessel waits for the season, its district refills another among at least 4); shelters, buried shops, paintings and registers on the same clock; legends' chains live whenever the legend is not held (ED-215); A1, A6 and ED-193 amended |
| R-4 chain links not seeded | A6 seeds each link among at least 4 candidate sites; legends' chains seeded; fixed chains listed in A10 with reasons; the guide test counted in visits (a guide saves nothing on average); field 19 asks for candidates per link |
| R-5 money and crew skip the last step | B13: henchmen report presence and one tell, never the spot; B12: paid leads by kind and district, at most one paid P3 per subject per in-game week, hostile informants; a worked S3 and S4 example; ED-216 |
| R-6 a real trademark as a source's name | "Instant photos" everywhere (B1, B5, C, A9); H records it |
| R-7 MI-127's stock in Era 1 | E1: in Era 1 the signs and the rain only; the stock is an Era 2 find, as the idea says |
| M-1 | MI-125's stashes Era 2; MI-178 with no sandbox line; MI-126's numbers station Day 1 (E1, E2, B3) |
| M-2 | XF-559, XF-527 and XF-551 closed for Gate 11's part (I) |
| M-3 | MI-122's chalk arrow on a moved store's shell, a P1 tell (C, E1, A10) |
| M-4 | MI-125's kept bird calls henchmen; the planted rumour's effect rule (E1, A6) |
| M-5 | The real figures (13% and 23%) in B12, G and ED-198; Lo Pike inside J8 (also O-3) |
| M-6 | Barbers cite F148, shines F059 (B1, B4, G) |
| M-7 | Trust at 0 is the base; contacts start at 1; goodwill restores 1; when a lead proves true or false; stale counts as true (A3) |
| M-8 | False places from every place of the kind, never the true district or area, never repeated (A3; also O-2). Superseded in version 3: false places lie inside the source's hearing (L2, R-1) |
| M-9 | One hostile rule across A3, B12, B15 and D2 (ED-192 amended) |
| M-10 | Bought vouches do not lower the scam rate; NPC vouch rate 1 in 3; exit scams per 30 in-game days; auction hour leads; boards against street leads; Gate 9 for other players' vouches (D4, B14) |
| M-11 | Strays 5 to 8 haunts with C.11's conditions; henchman injury per Gate 7; GDD footer page 10; bosses row completed, Kuthulu summoned; Gate 10 cited as passed; MI-080's $5 maps. **Not done:** DOC-04 19.4 rows for C's systems stay on the ledger for Gate 12 (XF-598) |
| M-12 | Overheard talk at P1, at most 3 per bar per in-game day (B1, B2) |
| M-13 | B18 and a B1 row for MI-189 |
| M-14 | The Lead Book's owner (A8) |
| M-15 | Era 1 found photos show grounded subjects only (A9) |
| M-16 | "Strictly" recorded as ruling out markers (C, XG-055) |
| M-17 | XQ-47 to the map thread |
| M-18 | B1's subject-choice table |
| M-19 | Declined session 6 ideas listed (E2) |
| Optional | O-2 and O-3 taken (above); O-1 (a line for every candidate place) to Gate 12 and the owning gates with field 19, O-4 (story courtesy note), O-5 (the Butcher Shop as a subject) and O-6 (MI-123's sheet and 1904 numbers) to the ledger (XF-598) |

## L2. How attempt 2's findings were fixed (version 3)

| Finding | Fix |
| --- | --- |
| R-1 leads give away their own truth | A3: every source has a hearing (B1's table), and a false lead points inside it, never at the true place; so a true and a false lead from one source point inside the same ground. Fixers sell P2 and P3 only (a P1 inside one named district would say nothing), never say "none", and sell a false lead when nothing is there, so a sale proves nothing. Across families false leads never coincide; within a family they echo 1 time in 2, which is what the family rule is for. B12's worked example redone. ED-192 and ED-216 amended |
| R-2 a robbed store's next site guessable | A6's rule that no free tell narrows a seeded choice below 4; A5: a robbed store moves to one of at least 3 districts, then one of at least 4 sites there, never its last two; the arrow names the district only. The guide test restated with a guide that lists every candidate and every free tell; the grammar claim limited to vessels. B13: henchmen watch only sites a lead names, at most 2 per subject. Field 19, XQ-23 and XQ-47 updated. ED-193 amended |
| M-1 | Lo Pike's caps from Gate 4 C's figures alone (B12, G) |
| M-2 | ED-198's reason column updated in the decisions log |
| M-3 | The Pylon Line at the map's measured 9 to 11 km; the pylon count left to the map (B17, A5) |
| M-4 | The homing birds, not bats, bend round the bat's belfry (B1, B9) |
| M-5 | A vessel's tell stands full or empty; MI-122's X is the exception (A5) |
| M-6 | Agreement confirms and does not climb; the family rule's purpose (A2, A3) |
| M-7 | Contacts' tips at 70% (90%); "made right" defined; a henchman's report proves a lead (A3, B1) |
| M-8 | Tells never single out the vessel, vehicle, door or person; the foreman names make and colour, not the plate (A2, B6, B13, B12's example) |
| M-9 | Contested rivals from Day 1 only (A6, A9) |
| M-10 | A legend cannot be sold; where it is while held by a rival; its chain reopens only on Gate 22's relocation (A6; ED-215 amended) |
| M-11 | A re-signing earns no Ledger entry or Notoriety (A5, E1) |
| M-12 | MI-157's panels are Day 1, as the idea and map ES-122 give (E1) |
| M-13 | MI-061's pitches and Gate 8 B5's teacher posts in A10 and A5 |
| M-14 | The map page shows the player's own drifting dot (MI-080); messages include emails (D1) |
| Optional | O-1 taken (B2's voice); O-2 taken (the Wolfman's den, A10); O-3, O-4 and O-5 to the ledger (XF-603) |

## L3. How attempt 3's findings were fixed (version 4)

| Finding | Fix |
| --- | --- |
| R-1 a candidate list or the lore sorts false leads | A3: every subject has a false-lead pool (its own candidates at each rung; for roaming skins the Pylon Line's corridor and the harbour substation; for A10's subjects the ground the idea fixes), and a false lead names a place from it inside the hearing, never the true place. A source speaks of a subject at a rung only where its hearing holds at least 3 pool places, widened ring by ring (B1's widening note), and a rung whose pool holds fewer than 3 citywide is never spoken. A3's "never list candidates" claim withdrawn; A6 shows with its count why a guide's list does not sort leads (a lead naming a listed place is true at the source's rate). Field 19 asks for the pool. B12's worked example rechecked; B17 says knowing the line sorts nothing. ED-192 amended |
| M-1 a second paid sale as a presence check | B12: one subject per kind, district and week, a decoy when none is there; one P3, then P2s on the same subject, grouped, either way; K item 2 corrected |
| M-2 the store floor | A5: the site is chosen evenly, with no last-two exclusion, so 4 per district holds; C, XQ-23 and ED-193 updated |
| M-3 stale records | A8 (confirmed, no rung); I's ED-191 and ED-193 rows; the conflicts line; A4 cites B5 |
| M-4 Gate 9 cited as unpassed | Gate 9 cited as passed (header, C, J, K); its silences ruled here (J, D4; ED-218), with Gate 12 to record the Lead Book beside Gate 9 A2 |
| M-5 MI-197's steps | A10: four pieces of proof, each with who holds it and where, each seeded among at least 4; MI-197 moved out of the riddle row; E2 updated |
| M-6 MI-123's sheet and 1904 addresses | E1: only MI-141's old city directory translates them; MI-123's row corrected. XF-598's O-6 closed |
| M-7 subjects missing from A10 | A10 rows for the Kraken's Maelstrom (printed times seeded) and MI-179's Last Train (scraps and tokens seeded) |
| M-8 agreement across days | A3: a false lead never names a place another family's open lead names, stale leads included |
| M-9 farmed vouches | D4: the scam rate reads only NPC buyers' earned vouches |
| M-10 MI-122's X | A10 row (1 filled cache in 4); A5 and A6 name it as the one exception |
| M-11 wall photos and the carrier | B17 and B1: the place and the kind of carrier, never which one |
| Optional | O-1 taken (bait reaches 300 m, B9); O-3 taken (henchmen watch only a source's lead, B13); O-4 taken (MI-195's steam vents, A10); O-2 (map-placed stores under C.13, and whether a district runs out of sites) to the ledger (XF-605) |

## L4. How attempt 4's findings were met (version 5, rebuilt from XE-04)

| Finding | Fix |
| --- | --- |
| R-1 free tells sort leads | Rebuilt, not patched (diagnosis.md): A3's live set is cut by every free tell standing in the world, false leads are drawn by the wheel with its weights, the rung rule runs on the live set, and hearings, fixers and silences read the live set, never the true place (A3, A11, B1, B12). A6 works attempt 4's case (75% wherever a lead points) and the uneven-areas case. Field 19 asks for facts only (the candidate tree, odds, each free tell's set). The moved store's P1 is not spoken and the classifieds carry no place (B3, C). ED-219 |
| R-2 a legend held by another player's raid | A6: only NPCs take a legend; no other player's raid takes or holds one; sale, loss and relocation deferred to Gate 22 under stated bounds. J's Gate 9 and Gate 22 rows match. ED-221 amends ED-215 |
| R-3 the research team not run | Run as XE-04 (reviews/gate-11/research/: context, four briefs, four reports saved verbatim, diagnosis), late, after attempt 4; recorded as the author's error in the audit log, XE-04 and section 6 |
| M-1 hearings as a presence signal | Hearings choose subjects by live set; "nothing like that round here" reads only the live set (A3, B1, A11) |
| M-2 paid-lead corner cases | Decoys withdrawn; the per-subject cap restored and true; a family's later leads repeat its first, so P2s cannot be voted (A2, B12) |
| M-3 the billboard man | B12: family Paid, person or vehicle only, P3 at most, 65% (90%), live set and wheel, counts against the cap |
| M-4 bosses missing from A10 | A10 row for the croc, the anaconda, the Trophy-Hunter and the Megalodon |
| M-5 gifts beyond the X | A10 rows for the spiral, the numbers station and the menu card; A6 lists the gifts |
| M-6 single critics' fix lines | E2: MI-166 made the ghost town; MI-179's deeds never base plots and Era 2; MI-179's token in a left-luggage locker instead of a pocket (A10) |
| M-7 seller and hour leads | D4: seller leads true at the rate, families and repeats as for places; a false auction hour drawn evenly from the day's other hours |
| M-8 small items | C.1's incidents in Messages, in words (D1); spotted watches on relocators (B13); XF-598 O-5 (the Butcher Shop, A10) taken and O-4 sent as a courtesy note (CROSS_THREAD_QUESTIONS); owning gates add fixed subjects through their own field 19, checked by their phase's integration gate (A10); full stops in the decisions log |
| Optional | O-2 taken (MI-125's race trophies are grounded and pass the class rule: E1 stands); O-1 (trust drift) and O-4 (the fog calendar) to the ledger (XF-607); O-3 already sent as XF-603's courtesy note |

## L5. Review record

Passed at attempt 5 (reviews/gate-11/findings_a5.md, fresh critic, 9 Dec 06:45Z to 07:24Z, 100 tool calls): 0 required, 11 minor (XF-608 to XF-618) and 6 optional (XF-619) to the ledger, for this gate's next touch and the gates named there. Attempts 1 to 4 were REVISE (findings_a1 to a4); XE-04's research team ran after attempt 4 by the author's error (recorded in the audit log and XE-04).
