# Gate 2: Design pillars and the depth template (version 3)

This is the deliverable of roadmap Gate 2 (`../01_roadmap.md` version 7). It needs only Gate 1, which passed on 7 December 2026.

It holds:
- **A.** The sandbox's design pillars, each traced to Rachel's words or the GDD.
- **B.** The spec template every spec gate fills.
- **C.** How "easy to play" and "hard to master" are tested on paper.
- **D.** One worked example that fills the template end to end.
- **E.** The record. This includes the dated addendum that lands the map's idea session 6, as program R-9 asks of the next gate's record.

Every number here is a tuning placeholder (program R-10).

**Version 2 (7 December 2026)** fixes attempt 1's three required findings (P13 added, C2.3 made a paper test, the example given a spec gate, Gate 70) and some of its small ones. The table at the end of section E lists the fixes.

**Version 3 (7 December 2026)** fixes attempt 2's two required findings: C2.3 now converts every edge into one outcome measure (R-1), and P14 carries the two registers, the Real Deals played dead straight (R-2). It also fixes attempt 2's M-1, M-2, M-4, M-5 and parts of M-14.

## A. The design pillars

Every spec gate is judged against these fourteen pillars. A spec that breaks a pillar must name the pillar and give the reason. Each pillar quotes its source: Rachel's words come from the program's section 7, story directions are cited as D-nn, and GDD text is cited by page or Appendix C section.

| # | Pillar | What it means for a spec | Source (quoted) |
| --- | --- | --- | --- |
| P1 | **Easy to play, hard to master** | Minute one needs no tutorial text, and the core verb takes three inputs or fewer. Mastery lives in inputs, decisions and knowledge, never in stats alone. Section C sets the tests | XD-01: "easy to play hard to master" |
| P2 | **Layers and layers** | Every activity is a rabbit hole of 12 to 25 hours, with at least four layers that a new player meets in order: minute one, hour ten, hour fifty, and mastery play | XD-01: "i want each game to have layers and layers of play"; GDD section 8 (p13): "each functioning as a punishing, 12-to-25-hour standalone mechanical rabbit hole that respects player intelligence" |
| P3 | **Fully customizable** | The player changes how the activity looks, plays and sounds: their kit, their style or loadout, their crew, their space. Each customization either changes play or shows status, and the spec says which | XD-01: "fully customizable, everything"; "customimzation in a garage feels like changing parts in modern day racing game" |
| P4 | **Money has a purpose** | Everything that makes you stronger costs money. Every activity has something big worth saving for, and somewhere to show it off | Appendix C.6: "Rachel's call: in Era 2 everything that makes you stronger costs money, and a lot of it. Money is not a score."; MD-04: "give moeny a purpose"; MD-05: "add trophies and stuff to their homes" |
| P5 | **Gear decides who can compete; skill decides who wins** | Gear moves your stats (C.8). Between two players with comparable kit, skill decides. The Kit Rating band is a proposal (Gate 6, XQ-02) | Appendix C.8: "Gear gives real stat changes, so a stock player against a fully kitted champion loses even with perfect play"; XD-01: "hard to master" |
| P6 | **Permanent stakes** | Failure costs something that lasts: a car, a limb, money, standing or a title. There is no free retry at the top tiers | GDD section 8 (p13): "enforces permanent physical, mechanical, or financial stakes"; C.11: "Win their car, or lose yours and walk home or steal one" |
| P7 | **Found, not marked** | The player finds things by exploring, through rumours, people and the world's own signs, never by map markers. Playing and exploring are how rewards are earned | MD-01: "playing these games is how you get them, than and exploration"; Appendix C.13: "It is not marked on your map. You find it the way you find anything else in Fortuna Bay: exploring, rumours in bars, overheard radio, or following its regulars home" |
| P8 | **You are competing for something** | Every competition has an audience, commentators, replays, flashes and a crowd. The stakes are shown, and winning carries aura | XD-05: "all even competition have to have the comentators and replays etc, camera flashing people cheering, etc, to add aura and excitment builds that feel that your competing for something" |
| P9 | **An escape, never a chore** | No domestic busywork. Preparation earns its place through character, strategy, anticipation, conflict or payoff (D-43; roadmap C0 l) | D-33: "this game is an escape not a reminder of your boring life"; D-38: "no domestic shit like gta 6 painting wallks and building ikea furniture"; D-43 |
| P10 | **Insane, but played straight** | Era 2 is where the city goes insane. The characters still mean it: outrageous situations, committed people, consequences taken seriously, no quips that undercut danger | D-17: "we play it straight until the end of the story when it gets insane"; D-42: "Absurdity and emotional credibility must coexist"; D-28: "gta levels of absurdaty" |
| P11 | **A voice with an edge** | Every announcer, rival and bark is prejudiced, distrustful, profane where it fits, and never sanitised. Every group is roasted equally | D-70: "every one is racsists prejediced and not trusting"; D-71: "just make sure not to sanatize"; D-32: "every groap is roastable" |
| P12 | **Never ordinary, always original** | Nothing is domestic or ordinary. Every name, look and catchphrase is the game's own, and the feel may echo only the references Rachel named, plus general genre conventions (program R-5) | Map MD-08: "i just want to avoid domestic and ordinary"; Appendix C.16's IP check on the Toads (the precedent for R-5) |
| P13 | **No filler, no forgiveness, no hand-holding** | No rubber-band AI: an opponent never gets faster or luckier because the player is ahead. No guide lines drawn by the game (route lines, glowing paths, markers); signs that people in the world have left, such as chalk codes or paint, are P7's finds. No filler activity that exists only to pad the map. A comeback is only ever an earned mechanic the leader can see and answer | GDD section 8 (p13): "Fortuna Bay rejects casual open-world filler, rubber-band AI forgiveness, and glowing hand-holding lines." |
| P14 | **Two registers: the Real Deals play it dead straight** | The top syndicates (the Real Deals) are played as stone-cold crime cinema: their teams, bosses, entrances, rackets and commentary are never the joke. The low- and mid-tier crews, cabals and movie-trope factions carry the satire. Everyone may roast the Real Deals (D-32, D-55), and they are scrutinised through their own behaviour, hypocrisy and power (D-40), but they are never played for laughs. Troop 66 sits across the line: a joke gang that is deadly serious about its business (D-59 to D-61). D-69's straight Kuro-Kai is one case of this rule | GDD p1: "a razor-sharp, high-stakes crime drama played completely straight among desperate protagonists and apex syndicates, colliding directly against an uncensored, equal-opportunity satirical playground"; GDD p7: "High-tier syndicates operate like stone-cold crime cinema while low- and mid-tier street crews turn intersections into an uncensored culture-war and sci-fi circus" and "PARODY NAMES, PLAYED DEAD STRAIGHT"; canon W-04; DOC-04 19.4 row 2 (XG-001) |

**How the pillars rank when they pull apart.**
1. The hard limits (program R-8) always win.
2. Then story canon and Rachel's directions (R-1; program section 7).
3. Then Rachel's Appendix C calls (R-3) and adopted map idea rules (R-2).
4. Then P1, P9, P13 and P14 (fun, no chores, no forgiveness, the two registers).
5. Then the rest.

Example: if a stake (P6) would make an activity a chore to recover from (P9), the recovery itself must be play. You win the car back in a race, you do not grind for it.

## B. The spec template

Every spec gate fills every field below, in this order. A field that does not apply says "none" and gives the reason. Field numbers are the S-criteria's reference points:
- S1: the template is filled in full.
- S2: every rule and number is precise enough to build and tune.
- S3: the XG rows covered.
- S4: the walkthrough.

### B1. Identity
- **1. Name and ID.** Original names only, checked against Gate 3.
- **2. One line.** "You know what would be cool if..." in under 30 words.
- **3. Sources.** The XG rows, Appendix C sections, adopted SB and MI ideas (with their critics' Fix lines), and Rachel's directions the spec carries. Each is marked "carried", "changed (reason)" or "declined (reason)". This field drives S3.
- **4. Era.** What stands in Era 1 (world, rumour, closed or nothing), and what opens in Era 2 and when (Gate 8). Cite the DOC-04 19.4 row and era for every GDD item.
- **5. Feel reference.** The reference Rachel named for this activity (R-5), if any. Say what is echoed (mechanics, pacing, feel) and what is not (names, characters, catchphrases, looks).

### B2. Play (R-4 a to c)
- **6. The core verb and controls.** The verb in three inputs or fewer. Then the full control map, with timing windows in frames or milliseconds (placeholders).
- **7. Rules.** Win and lose conditions, scoring, fouls and time limits, written as rules, not prose.
- **8. Minute one (R-4 a).** What a new player sees, hears and can do with no tutorial text, and the cue for each action (section C1).
- **9. Hour ten (R-4 b).** What the player has learned, unlocked and is now chasing.
- **10. Hour fifty (R-4 c).** What mastery looks like, and the three or more skills that separate the best players (section C2). Name the activity's one **outcome measure** (for example: chance to win the exchange, points per possession, seconds per run, take per job). Give each skill's edge in its own unit, then converted into the outcome measure, with the conversion shown (placeholders).
- **11. Progression.** Tiers, ranks or ladders, and what moves the player between them (Gate 5's framework). The hours to each tier for three play styles: casual, steady and grinder. **Gate 12 note (ED-228):** read by Gate 5 G: the styles differ in hours of play a week (casual about 5, steady about 10, grinder about 20), and all three need the same hours of play to a tier; give those hours once, the real weeks each style takes, and any limit that changes them (a real-time limit costs the grinder more hours of play; a limit in game time costs every style the same).

### B3. The player's stake (R-4 d to f)
- **12. Customization (R-4 d).** Everything the player changes, and how far it goes. For each item, say whether it changes play (with its stat and Gate 6 range) or shows status (with where it is seen).
- **13. Stakes and failure (R-4 e).** What failure costs at each tier, what is lost for good, how it is won back through play, and the injury, death and respawn rules (Gate 7).
- **14. Money (R-4 f).** What it costs to start, to compete at each tier and to keep up. What it pays at each tier. The big purchase it gives a reason to save for, and where that purchase is shown off. Prices come from Gate 4's bands.
- **15. Gear (C.8).** The kit that changes stats in this activity, its catalogue gate and rows (K1 to K4), and the Kit Rating math (Gate 6). State the **whole in-bracket kit gap**: the top kit allowed in one bracket against that bracket's floor, converted into field 10's outcome measure. Where C.8 sets no bracket, use one Gate 4 price band or one of the activity's own tiers, and say which (section C2.3).
- **16. Anti-farming (C.13).** Why repeating one spot or one opponent stops paying.

### B4. The world around it (R-4 g, h)
- **17. People.** Rivals, champions, masters, teachers, owners and commentators. Each has a personality and a back story, not a label (D-28, D-30). Each has a voice sample of three lines under D-70 and D-71.
- **18. Places.** What the activity needs from the map: kind, size, count and Era. Each need is phrased as a request to the map program (R-2, Gate 93), never as a placement.
- **19. Found, not marked (P7).** How each venue, teacher and reward is found (Gate 11's rumour rules), with no map markers.
- **20. Broadcast moments (C0 j; competitions only).** The plays worth a replay, what the commentators talk about, the crowd's cues, the entrance, and the stakes shown on screen. Gate 74 builds its template from this list.
- **21. Multiplayer (Gate 9).** Solo, co-op, competitive or invadable, and how. Sponsor challenges apply where the activity is a competition (XQ-22, XQ-27 to XQ-29).
- **22. Links (R-4 g; definition item 6).** For each system this touches: the rule on this side, and the gate that writes the other side. These rows go into the cross-system table.
- **23. Era 1 (R-4 h).** What of this activity stands, grounded, before the seals open, and nothing above the DOC-04 19.1 line.

### B5. Checks
- **24. Limits (R-8).** One line each:
  - minors;
  - Stein Island (Gill Bates is never there, and the player's private island is never Stein Island);
  - Troop 66 (XQ-11, D-59 to D-61, D-85);
  - real-person parodies;
  - nothing science-fictional or supernatural in Era 1;
  - equal-opportunity satire, with the Real Deals played straight (P11, P14);
  - the adult floor.
- **25. No chores (C0 l).** Every preparation loop, with the strategy or payoff that earns it.
- **26. Telemetry hooks.** The five to ten numbers a designer would tune first, each with its placeholder value and its intended effect.
- **27. Open questions.** New XQ rows the spec raises, each with an owner and a working assumption.

### B6. The paper walkthrough (S4)
- **28. A new player's first fifteen minutes.** Step by step, with each cue and each decision.
- **29. An expert's session.** Step by step, showing at least two mastery skills from field 10 and one customization choice from field 12 in play.

## C. Testing "easy to play" and "hard to master" on paper

### C1. Easy to play (minute one)

A spec passes when its field 8 shows all of the following:
1. **No tutorial text.** Every action the player can take in minute one has a cue in the world:
   - something seen (a crowd, a sign, a chalk mark, a lit doorway);
   - something heard (a call, a beat, an engine);
   - or a line from a character.
2. **Three inputs or fewer.** The core verb is done with three inputs or fewer, and a first success comes within 60 seconds of starting the activity (placeholder).
3. **Visible failure.** A failure in minute one is visible and readable: the crowd boos, you fall, the car stalls. The player can see why it happened without being told.
4. **Cheap start.** Starting costs no more than a small-tier price (Gate 4), or there is a free way in, such as watching, betting or a back-alley version.
5. **A pull to come back.** Minute one ends with a visible next step: a person to find, a better venue seen, a rival named.

A critic tests this by reading field 8 alone and listing what the player can do. If any action on that list needs text the world does not show, the test fails.

### C2. Hard to master (hour fifty)

A spec passes when its field 10 shows all of the following:
1. **Three or more mastery skills.** Each one lives in at least one of:
   - **inputs:** timing, chains, precision;
   - **decisions:** reads, risk, resource use;
   - **knowledge:** routes, opponents' tells, hidden rules.

   None of them is a stat.
2. **Measurable.** Each skill says how it is expressed and measured. Examples: a frame window, a decision with two good answers and a cost to each, or a fact only found by play.
3. **Skill beats the in-bracket kit gap, on paper.** Each spec names one outcome measure (field 10). Field 10 converts each mastery skill's edge into it; field 15 converts the whole in-bracket kit gap into it. The bracket is C.8's KR range where C.8 sets one ("Brackets have a KR range: you can enter below it, but the gap turns into a real stat penalty"); otherwise one Gate 4 price band, or one of the activity's own tiers. The test passes when the summed skill edges are larger than the kit gap. That shows skill decides once gear is comparable (P5). The conversions are placeholders that Gate 6 tunes; whether the result holds in play is a playtest target, outside this program (D-48). A system spec with no contest (for example, a store or a base system) marks C2.3 "not applicable" and gives the reason.
4. **Something left to learn at hour fifty.** Field 9 shows what the player is chasing at hour ten, and field 10 shows that the best players are still learning something at hour fifty: a top rival, a hidden rule, a record.

A critic tests this in two steps:
1. Strike every stat from field 10. If fewer than three skills are left, the test fails.
2. Check that field 10 names one outcome measure and shows each conversion, then add the remaining skills' converted edges and compare the total with field 15's converted kit gap. If any edge is left unconverted, or the kit gap is larger, the test fails.

## D. Worked example: The Seconds (dawn duels)

This example is a small activity that fills the template end to end. It uses adopted map idea MI-181 (The Seconds) and its critics' Fix lines. MI-181's map ledger entry says that "duel rules and weapon stats are the sandbox's". Its spec gate is Gate 70, the dojo circuit and the duelling society (roadmap version 7), with Gates 13, 15 and 27 for the weapons and people. Those gates may change it: this example shows the template, it does not bind them.

### B1. Identity

**1. Name and ID.**
- **The activity:** "The Seconds", a working name.
- **The calling card:** "the white-edged card". The critics' fix renames the black-bordered calling card, because C.4 already uses that term.
- **ID:** fixed at Gate 10.

**2. One line.** You know what would be cool if a secret society still settled affairs of honour at dawn, and you could find it by following the doctor who attends every duel?

**3. Sources.**

| Source | Status |
| --- | --- |
| Map MI-181 | Carried, with Critic A's fix (rename the cards), Critic B's (weapon stats are the sandbox's) and Critic C's (keep the grounds apart from MI-041's katana courtyard; Critic C's Fix line) |
| Program R-8 | Carried: adults only, as MI-181 states |
| C.4 (blood feuds) | Kept separate: a duel never starts a feud, as MI-181 states |
| SB-025 (racing duels) | Kept separate, as MI-181 states |

No XG row is owned here: this is an example. Gate 70 owns the activity, and Gates 13, 15 and 27 own its pieces.

**4. Era.**
- **Era 1:** the society exists, grounded. You can find it, watch, bet and act as a second. Nothing here is above the 19.1 line.
- **Era 2:** fighting your own duel opens. This is a proposal, which keeps the sandbox's own activities in Era 2 as D-67 does. It is to be confirmed with the story thread at Gate 8.

**5. Feel reference.** None named by Rachel. The feel is drawn from genre convention only (formal duels), with no film's look or lines.

### B2. Play

**6. Core verb and controls.**

*Pistols at twenty paces:*
- **Walk:** each pace is one press, kept in rhythm with the second's count. A pace off the count draws a warning; two warnings and you forfeit with dishonour.
- **Turn:** one press on "Fire!".
- **Aim and fire:** hold to raise, release to fire.

Timing windows (placeholders):
- turning within 250 ms of the call is "clean";
- turning before the call is a foul, and the doctor's notes record it;
- the aim drifts with your heart rate, which rises with fear: the opponent's reputation, and your injuries.

*Sabres to first blood:*
- three inputs: cut, parry and step;
- a parry window of 6 frames at 60 fps (placeholder);
- distance is managed with the step.

**7. Rules.**
- A duel is set by a challenge, delivered by a second with the white-edged card. The challenged party chooses the weapon. The ground is chosen by the society and changes with each duel.
- **Pistols.** One shot each. If both miss, honour is satisfied unless both parties agree to a second exchange.
- **Sabres.** First blood ends the bout. A cut that draws blood is judged by the doctor.
- **To the death.** Only by both parties' written consent, and only at the top rank.
- **Fouls.** Turning early, a second interfering, or a hidden weapon. The penalty is struck off the roll, and the society's bravos come for you once.
- **Spectators** bet through the society's book-keeper.

**8. Minute one** (the cues):
1. At dawn, a coach with drawn blinds passes you, and a man with a doctor's bag gets out at a sculpture garden. This is the seen cue.
2. Follow, and you hear a count of paces through the hedge. This is the heard cue.
3. A second in a frock coat blocks the gate and says one line: "Witness or wager, friend. Pick one, or walk on." This is the character cue.
4. Pick "wager". The book-keeper takes a small bet (Gate 4's smallest band).
5. Two shots ring out. One man falls, and the doctor kneels. You win or lose the bet: the failure is visible, as the man you backed is on the grass.
6. The second hands you a white-edged card with tomorrow's ground written in a code you cannot read yet. That is the pull to come back.

**9. Hour ten.**
- You read the cards' ground code, learned from the doctor in return for favours.
- You have acted as second three times. A second loads, counts and judges fouls, and good seconds are paid.
- You have fought your first sabre bout in Era 2.
- You are chasing a place on the roll of honour, and the 1870s pistols.

**10. Hour fifty: mastery skills.**
- **Inputs.** Turning on the call inside the clean window under fear drift. Pace rhythm under pressure.
- **Decisions.**
  - Which weapon to choose when challenged, based on your opponent's tells: a sabre against a nervy shot, a pistol against a fencer with a bad knee.
  - When to accept a second exchange.
- **Knowledge.**
  - Each ground's light at dawn (sun in the eyes on the pier end, mist in the cemetery).
  - Each named duellist's tells, learned by watching them as a second.
  - The doctor's verdict rules.

**Edges** (placeholders, section C2.3). The outcome measure is the **chance to win the exchange** (to land the first telling shot or first blood), 50% between equals.

| Skill | Edge in its own unit | Conversion | Edge in the outcome measure |
| --- | --- | --- | --- |
| A clean turn under fear drift | 10% less sway | 1 point of win chance per 2% of sway | +5 points |
| The right weapon choice against the opponent's tells | 10% more hit or parry chance on your chosen weapon | 0.8 points per 1% | +8 points |
| Reading the ground's light (sun or mist on the opponent) | 8% lower opponent accuracy | 0.5 points per 1% | +4 points |
| **Total** | | | **+17 points** |

**11. Progression.** The roll of honour has five ranks (placeholders): Witness, Second, Duellist, Champion and the Master of the Ground. Promotion comes by wins and by clean conduct; fouls demote.

| Play style | Hours of play a week | Hours of play to Duellist | Hours of play to Champion | Real weeks to Champion |
| --- | --- | --- | --- | --- |
| Casual | about 5 | 5 | 20 | 4 |
| Steady | about 10 | 5 | 20 | 2 |
| Grinder | about 20 | 5 | 20 | 1 |

The anti-farming rule (field 16) runs in game time (30 in-game days, 30 hours of play), so it costs every style the same hours of play. **Gate 12 note (ED-228):** version 3 gave the styles different hours of play (casual 8 and 30, steady 5 and 20, grinder 4 and 15), which Gate 5 G's rule (the same hours for every style) contradicts; the steady figures are kept for all three (archived in `../working/gate-02_pillars_and_template_pre_g12_archive.md`).

### B3. The player's stake

**12. Customization.**
- **Your pistol pair and sabre.**
  - The sabre's balance changes play (Gate 6's range).
  - Finish and engraving show status, through SB-004 and map MI-075's engravers.
- **Your dress for the ground.** This shows status, read by the crowd and by Gate 77's "Read".
- **Your second.** A crew member you hire (Gate 7), whose skill reduces the chance of a foul being missed.
- **Your choice of grounds**, once you are Champion.

**13. Stakes.**
- **Pistols.** A hit is a real wound under Gate 7's injury rules: a shoulder costs aim for a week of game time.
- **Sabres.** A cut leaves a scar, which you can keep as status or have removed at Bates (Gate 33).
- **To the death.** Permanent, under Gate 7's death rules.
- **Losing a title.** The holder's name is struck from the roll and your portrait comes down. You win it back only by challenge.

**14. Money.**

| Item | Amount (placeholder) |
| --- | --- |
| Starting bets | Gate 4's smallest band |
| Seconds' fees | Small, paid per duel |
| Purse at Champion rank | Medium band |
| The 1870s duelling pistols | Not sold: won as a reward (MI-181) |
| Restoring and engraving them | Large band |

The 1870s pistols are shown in your base's study (Gate 87).

**15. Gear.** The pistols and sabres are rows in Gates 15 and 13, under K1 to K4. The ammunition is Gate 26's black-powder loads. Duels have no C.8 bracket, so the bracket is the society's own rank (field 11). The whole in-rank kit gap, from the society's plain loaned pair and sabre to the best a holder of that rank may bring (balanced sabre, matched rifled pair, fitted dress), is 8% less sway and 5% more parry chance: about +8 points of win chance by field 10's conversions (placeholder). That is below the skills' +17 points, so the C2.3 test passes. Gate 6 tunes the conversions; Gate 70 owns the spec.

**16. Anti-farming.** The same opponent will not accept a second challenge from you for 30 days of game time (placeholder). Bets on a favourite pay less the more often they win.

### B4. The world around it

**17. People.**

*The doctor.*
- **Who he is:** an old army surgeon who attends every duel because he believes it keeps men honest. He drinks before dawn and never after.
- **Voice sample:**
  - "Hold still, you weeping peacock, I've stitched better men than you with fishing line."
  - "Honour's cheaper than a lawyer and twice as final."
  - "Bleed on my shoes again and I'll let you."

*The Master of the Ground.*
- **Who he is:** a retired judge who never lost a duel and never lost a case. He despises new money.

*Three named duellists,* each with a tell and a grudge. Gate 27 names them.

**18. Places** (requests to the map program):
- six or more dawn grounds that rotate (lawns, pier ends, courtyards);
- each ground clear of MI-041's katana courtyard and of seal sites;
- a society house (the roll of honour);
- the doctor's home.

**19. Found, not marked.** You follow the doctor or the coach. Once learned, the cards' code tells you the next ground. No marker is ever shown.

**20. Broadcast moments.** This is a competition with an audience, and it is on the competition list through Gate 70.
- **Replays:** the turn and the shot in slow motion, and the parry that drew first blood.
- **Commentator:** the society's own caller, in a whisper, with odds and the duellists' grudges.
- **Crowd:** a hush before the call, then roars and cheering.
- **Entrance:** the coach arriving.
- **Stakes shown:** the roll of honour.
- **Flashes:** the society's pressmen fire their cameras the moment the shot lands, never before it (a flash before the shot is a foul), as XD-05 asks of every competition.

**21. Multiplayer.**
- Two players can duel each other in a challenged player's world (as XQ-27 assumes).
- Seconds can be players.
- It is never invadable mid-duel.

**22. Links.**

| System | Rule on this side | Gate that writes the other side |
| --- | --- | --- |
| Injury | Wounds by weapon and location | Gate 7 |
| Scars and their removal | Scars can be kept or removed | Gate 33 |
| Weapon rows | Pistols and sabres | Gates 13 and 15 |
| Black powder | Duelling loads | Gate 26 |
| Engraving | Status finish on the weapons | Gate 25 (SB-004, MI-075) |
| Bets and purses | Book-keeper odds and payouts | Gate 4 |
| The Read | How your dress is read on the ground | Gate 77 |
| Base display | The pistols in your study | Gate 87 |
| Feuds | A duel never starts a feud | Gate 9 (C.4) |

**23. Era 1.** Watching, betting and acting as a second, all grounded.

### B5. Checks

**24. Limits.**
- Duellists are adults, and no minor is present at any ground.
- No ground is on Stein Island.
- Troop 66 never duels and never appears at a ground (XQ-11).
- No real-person parody.
- Nothing science-fictional in Era 1. In Era 2 the only science-fictional touch is Bates scar removal (field 13, Gate 33).

**25. No chores.** Acting as a second is preparation that earns its place. It is how you learn the duellists' tells (knowledge mastery), and it pays.

**26. Telemetry hooks** (placeholders):

| Hook | Starting value |
| --- | --- |
| Clean-turn window | 250 ms |
| Fear drift per reputation step | +4% sway |
| Sabre parry window | 6 frames |
| Re-challenge cooldown | 30 days |
| Favourite's bet decay | −10% per win |
| Wound recovery | 7 days |
| Purse by rank | Bands from Gate 4 |

**27. Open questions.** Whether fighting a duel is Era 2 only (field 4) is for the story thread, at Gate 8.

### B6. The paper walkthrough

**28. A new player's first fifteen minutes.**
1. **0:00.** Out at dawn, the player sees the coach and the doctor (seen cue).
2. **0:01.** They follow on foot, keeping back; the doctor looks round once.
3. **0:03.** The count of paces through the hedge (heard cue).
4. **0:04.** The second's line at the gate. The player chooses "wager" and bets on the taller man.
5. **0:06.** The duel: the shorter man turns cleanly and the taller man falls. The bet is lost.
6. **0:07.** The doctor works on the fallen man, then mutters at the player: "Backed the tall one. Everyone backs the tall one."
7. **0:08.** The second gives the player a white-edged card with a coded ground.
8. **0:09 to 0:15.** The player tries to read the card and cannot. They return to the doctor's door (seen from the coach route), and he offers to teach the code for a favour. That favour is the next session.

**29. An expert's session.**
1. The player, a Champion, receives a challenge and chooses sabres. They have seconded for this opponent twice and know he favours his left knee (knowledge).
2. Their second checks the ground: the pier end at dawn puts the sun behind the opponent.
3. The player swaps to the sabre with the heavier balance, giving up speed for parry strength (customization, field 12).
4. In the bout they step left to put the sun in his eyes (decision), wait out his feint, and parry on the 6-frame window (input). They draw first blood on the riposte.
5. The replay shows the parry. The caller whispers the odds the player beat, the purse is paid, and the player's portrait goes up.

## E. Record (author's self-check, 7 December 2026)

**Acceptance.**
- **(1) Each pillar is traced.** Section A quotes Rachel's words or the GDD for P1 to P14.
- **Owned XG rows (roadmap S3).** XG-001 (the two registers) is covered by P14, with P10 and P11. XG-088 is covered by P2, P6 and P13. XG-091 is covered by P1 to P3 and template fields 8 to 12. P12 also rests on program R-5, whose precedent is C.16.
- **(2) The template covers R-4 and S1 to S4.**
  - Every R-4 item has a field: (a) 8, (b) 9, (c) 10, (d) 12, (e) 13, (f) 14, (g) 22, (h) 23.
  - S1 is the template itself, S2 is fields 6, 7, 11, 14 and 26, S3 is field 3, and S4 is fields 28 and 29.
  - The template also carries the roadmap's C0 (j), (k) and (l) as fields 5, 20, 24 and 25.
- **(3) One worked example fills the template end to end.** Section D does so.
- **(4) Easy to play and hard to master are tested on paper.** Section C defines both tests, with a critic's procedure for each.

**C0.**
- **(b) Canon:** the example follows MI-181 and its fixes.
- **(e) Originality:** "The Seconds" is MI-181's adopted name, and "white-edged card" is new.
- **(f) Limits:** field 24.
- **(h) Proposals:** field 4's Era split and field 21's world are marked as proposals or assumptions.
- **(l) No chores:** field 25.

**Waiting on others:** the Era split for duels (story thread, at Gate 8).

### Addendum to Gate 1 section E (program R-9): map idea session 6, and corrections to the session 5 table

*Dated 7 December 2026, written with Gate 2.*

**The session.** The map program voted idea session 6 (MI-161 to MI-200, "new reasons to explore") at about 07:50Z: 33 adopted and 7 declined (MI-170, MI-183, MI-188, MI-193, MI-196, MI-198 and MI-200). MI-198 is held for later. Rachel ruled after the vote (07:32Z): "no one time events". The map ledger says "The rule binds all sessions". So MI-161's eclipse, MI-162's falls and MI-164's snow recur on the world clock, and Gate 90 places them.

Session 6's ideas carry no "Where it lands" line for this program. Section E's test was therefore applied to each one: does the idea set a rule for something the player does in Era 2? The gates below carry the ideas that pass, under C0 (g), with the critics' agreed fixes from the map ledger as conditions.

**Gate 11 carries every session 6 idea.** Gate 11 owns the information rule (rumours, no markers), and every idea in the session is found by exploring. Further gates:

| MI | Title | Further sandbox gate(s) |
| --- | --- | --- |
| MI-161 | The Totality | 90 (recurs, Rachel 07:32Z) |
| MI-162 | Starfall | 22 (meteorite iron; "the sandbox owns its stats"); 90 (recurs) |
| MI-164 | The One Snow | 90 (recurs) |
| MI-165 | The Dust Wall | 83 (glass sculptures as collectables) |
| MI-167 | The Burning Water | 41 (the smugglers' sunken lines) |
| MI-168 | The Bore | 75 (riding the bore as an activity) |
| MI-169 | The Drowned Town | 90 (the drought cycle) |
| MI-171 | The Broken Arrow | 44; 18 (pending Rachel's ruling on the bomb casing) |
| MI-172 | The Missing Masters | 44; 83; 87 |
| MI-173 | The Bone Beds | 53; 87 |
| MI-174 | The Lost Lode | 4; 89 (the worked claim is Era 2) |
| MI-175 | The Getaway Cars | 40; 63 |
| MI-176 | The Inked Hide | 83 |
| MI-177 | The Hangman's Faces | 83; 87 |
| MI-178 | The Occupants | 7 (services only they can do) |
| MI-179 | The Last Train | 42 (the game); 83 (the auction) |
| MI-180 | The Unlicensed Table | 86 |
| MI-181 | The Seconds | 70 (the spec, on the competition list); 13; 15; 27 (this gate's section D works it as the example) |
| MI-182 | The Watcher | 45 |
| MI-184 | Count the Windows | 37 |
| MI-189 | The Listening Places | 44 |
| MI-190 | The Lost River | 75 |
| MI-191 | The Ore Line | 41; 45; 75 |
| MI-192 | The Blackout Switches | 44; 45 |
| MI-194 | The Black Envelopes | 39; 42 |
| MI-199 | The Summit Registers | 5; 53 |

MI-163, MI-166, MI-185, MI-186, MI-187, MI-195 and MI-197 are carried at Gate 11 alone.

**Corrections to the session 5 table.** These come from Gate 1 attempt 6, its minor findings M-1 to M-3 and optional O-1:
- **MI-158 (The Bell Barge)** lands at Gate 48 (the vampire bat, row 104) and Gate 25 (the bronze finish, SB-004), not at 21, 22 and 44. It is held for later, and Gate 48's boss sheet is where the hold ends. Its critics' fixes are conditions: "keep two or more silent L1 belfries as lairs (row 104, C.14), and spare the bell MI-025 traps the bat in and MI-101's Little Italy bells".
- **MI-121** adds Gate 93. Its find rule ("a find is the right to something that money then builds") is **pending Rachel** (map session 5, note 1). If Rachel confirms it, it overrides C.8's raw "Free, but random" for the find route.
- **MI-137** lands at Gates 29 to 31, and **MI-140** at Gates 77 to 79.
- **MI-125** adds Gates 48 and 89.
- **MI-127** lands at Gates 11, 77 and 25. Gate 81 is dropped.
- **MI-147** adds Gates 25 and 89.
- **MI-149** adds Gate 25.

The findings ledger rows XF-094 to XF-096 are marked fixed early by this addendum.

**Pointer.** Gate 1 section E now carries a one-line pointer to this addendum.

### How attempt 1's required findings were fixed (version 2)

| Finding | Fix |
| --- | --- |
| R-1: GDD p13's rejection of filler, rubber-band AI and hand-holding lines is in no pillar | P13 added with the GDD quote; it ranks with P1 and P9 |
| R-2: C2.3's "8 of 10 matches" cannot be tested on paper | C2.3 now compares field 10's skill edges with field 15's largest in-bracket gear edge (C.8's brackets); the playtest target is outside the program (D-48). Fields 10 and 15 ask for the units, and the example fills them |
| R-3: the worked example (MI-181) has no spec gate | Roadmap version 7 makes Gate 70 "The dojo circuit and the duelling society", already on the competition list; field 3, section D's intro, field 20 and the addendum row now point to it |

Small findings fixed early: the flashes and cheering line (XD-05), the Troop 66 line, the science-fiction line, the Fix-line credit, and the "twelve pillars" wording. The rest are in the findings ledger for Gate 98.

### How attempt 2's required findings were fixed (version 3)

| Finding | Fix |
| --- | --- |
| R-1: C2.3 adds edges in unlike units and relies on KR brackets most specs lack | Each spec names one outcome measure; field 10 converts each skill edge into it and field 15 converts the whole in-bracket kit gap; with no C.8 bracket, a Gate 4 price band or the activity's own tier is used; a system spec with no contest marks C2.3 not applicable. The example is redone in win chance (+17 points of skill against +8 points of kit gap) |
| R-2: the two-registers pillar (XG-001, W-04) is missing, and no owned XG row is marked | P14 added, quoting GDD p1 and p7 and citing W-04, XG-001 and D-69, squared with D-32, D-40 and D-55, and placing Troop 66; it ranks with P1, P9 and P13. The record marks XG-001, XG-088 and XG-091 covered |

Small findings fixed early in version 3: M-1 (field 24 matches R-8), M-2 (P13's guide lines are the game's own), M-4 (P9 and P12 wording), M-5 (the ranking), and two parts of M-14 (header version, MI-121 wording). The rest are in the findings ledger for Gate 98.

### Gate 2 passed (attempt 3, 7 December 2026)

A fresh critic returned PASS with no required findings and six small ones (`reviews/gate-02/findings_a3.md`; ledger XF-122 to XF-127, for Gate 98). XG-001, XG-088 and XG-091 are marked in Gate 1's register. Map Gate 2 passed at 08:35Z (MD-09, "no one time events", is the 07:32Z ruling carried in the addendum above); no sandbox row cites its MG rows, so nothing else changes (program R-9).

