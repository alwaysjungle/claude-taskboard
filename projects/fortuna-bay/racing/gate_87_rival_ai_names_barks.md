# Fortuna Bay Street Racing: Road to 100
## Gate 87: Rival AI, names and barks

*Status: PASSED by self-critic. Draft 1, 7 December 2026.*

**Goal.** Turn Gates 76 to 86 into a file a team can load: all 300 rivals with names, rides, Nerve profiles, cracks, weather and sacred cars. Then write the decisions the AI makes (flashes, roads, saves, slips, captains' orders, memory), build RI-055 "They know the colour" where rivals use it, and write the bark rules and sample barks. This gate closes L-21 and L-105.

**Read before writing:** the briefing (3.1 tone, the 14 rules, 8.3 naming), Gate 4.4 (matching, the bully tax), Gate 5 (5.3 Ram, 5.5 profiles, 5.6 cracks), Gate 6 and 35 (assists, "some sneer"), Gate 8 (name patterns), Gate 10 (L-21), Gate 43 (the save, AI temperament), Gate 51 and 52 (paint, wraps, the once-a-week rule), Gate 62.4 (weather refusals), Gate 63 (RI-041, the leader picks the road), Gate 68 (orders, L-105), Gate 69 (slips, sacred cars), Gate 76.5 (the rival record), Gates 77 to 86, RI-001, RI-034, RI-055 (session 10 limits, the director's ruling), RI-060 (session 12 conditions).

**Pass criteria.**
1. Every field of Gate 76.5's rival record exists for all 300 rivals, and the file reproduces Gate 76.2's counts.
2. Every AI decision is readable by the player (RP-4, Gate 69's "readable rules").
3. RI-055 and RI-060 are built to every condition their critics set.
4. Barks pass the tone bible's three-question test, and no line belongs to nobody.

### 87.1 The rival file

[`tools/rival_roster.py`](tools/rival_roster.py) writes [`tools/data/rivals.csv`](tools/data/rivals.csv): one row per rival with id, faction, team, tier, rank, name, car, stock and ceiling class, Nerve, skill, the five profile fields, crack, weather, sacred, welch rate and plate. Named rivals come from Gates 77 to 86; members are generated from each faction's name pool and its car pool (Gate 76.4) with a fixed seed, so the file is stable.

Its last run:

| Check | Result |
| --- | --- |
| Rivals | **300**: Tier 1 51, Tier 2 50, Tier 3 67, Tier 4 77, Tier 5 48, 6 tourists, the Last Toll |
| Gate 76.2 counts by faction and tier | All match |
| Rides inside Gate 76's fit rule | All |
| Ranks | 6 bosses, 26 leaders (including the four pass crews), 27 lieutenants, 221 members, 13 freelancers, 6 tourists, 1 legend |
| Sacred cars (Gate 69.4) | 10, all members at Tier 3 and up, none needed for a deed |
| Weather (RI-060) | 71 like rain, 15 refuse it, the rest don't care; no leader, lieutenant or ace is weather-locked |
| Shared cars | Men In Suits' three identical saloons (80.2), and four models shared in the thinnest pools (Gate 76.4 allows it) |

**Kuro-Kai teams** in the file: the Syndicate 3 / 3 / 5, the Kirisame 5, the Ishigaki 4, the Nagare 4, the Yamagami 4 (83.1). One Kirisame member, Goro Taniguchi, drives C-390, the kei truck.

**Gate 76.3's ranks, as built.** Each great house's boss is its team leader (one person, ×5 Rep). The Kuro-Kai have a boss (Ishida) and four pass crew leaders, Kanzaki's among them, so their top crew's leader isn't the house's team leader as 76.3 first said. A note is added to 76.3.

### 87.2 Names

- **Rules** (briefing 8.3): original names only; no real person's name used on purpose; no famous fictional racer's name; no two rivals with the same name; no two named characters close enough to confuse in a bark.
- **Pools.** Each faction draws first names and surnames from a pool that fits who they are (the houses from their old countries, the highway and circus gangs from the city's streets), and a third of the playoff and lower members carry a nickname from their group's list. The house members have none: they're called by their names.
- **Screening at this gate.** Five names clashed with others and were changed in the passed gates: the freelancer Cass Delaney (against Cass Driscoll and Tanner Delaney) is now **Roz Kettering**; Dee Kowalczyk (against Dee Halloran) is **Dot Kowalczyk**; the Cartel's Marisol Achebe-Quint (against Marisol Ocampo) is **Imani Achebe-Quint**; Men In Suits' Lyle Pruett (against Chadwick Pruitt) is **Lyle Ransome**; the builders Wes Calloway and Dale Kincaid (against Mags Calloway and Dale Mulroney) are **Wes Kincannon** and **Hal Kincaid**. Ransome's two agents are Dunmore and Faulk, and the game only ever shows them as "Agent ?".
- **The player's street names** (Gate 8 wrote 8 of about 40). The rest:

| Earned by (most in the city, top 5%) | Name |
| --- | --- |
| Top-speed runs | "Long Road" |
| Drag wins | "Quarter" |
| Getting away from police in a race | "Vapour" |
| Races finished at heat Wanted | "Sirens" |
| Wins in a kei car | "Pocket Knife" |
| Wins in an electric car | "Hush" |
| Wins in muscle cars | "Big Block" |
| Wins in cars from before 1975 | "Vintage" |
| Bluffs baited | "Poker" |
| Last Stands denied | "the Closer" |
| Wins from behind on Pressure | "the Undertow" |
| Wins in heavy traffic | "Rush Hour" |
| Wins after 5 am | "Milk Run" |
| Slips lost | "the Donor" |
| Welches | "the Runner" |
| Rams | "the Battering Ram" |
| House times on the boards (RI-006) | "the Clock" |
| Drift battle wins | "Smoke Show" |
| Team battles won as captain | "the General" |
| Team battles won as a ringer | "Hired Hand" |
| Wins in show condition (81.2) | "Sunday Best" |
| Wins with a sleeper build (RI-034) | "the Sleeper" |
| Wins with a prototype part | "the Lab Rat" |
| Wins against one faction | "the [faction]'s Problem" |
| Wins in fog | "Pea Soup" |
| Wins on moonless nights | "New Moon" |
| Wins in front of a crowd | "Showtime" |
| Wins with nobody watching | "Nobody Saw" |
| Wins against the tourists | "Customs" |
| Wins against the Last Toll | "the Toll Booth" |
| Wins with damage unrepaired | "Scrapheap" |
| Cars owned | "the Collector" |

### 87.3 What the AI decides

Every decision uses only what the rival could know, and every one has a tell or a bark the player can learn (the notebook records it).

| Decision | Rule | What the player sees |
| --- | --- | --- |
| **Flashing and answering** | Gate 4.4's matching and Gate 8.2's tier rules. A rival flashes more often when it recognises your car (87.4), when you've beaten one of its faction this week, or when its faction is Hostile to you (85.3) | Who flashes you, and their bark |
| **Picking the road** (RI-041) | A leading rival picks the road that suits its car against yours: more power than you takes the straights (the Spine, straight C); better handling takes the sweepers. It judges your car by what it knows: your build if it has read your hood (RI-034) or bought your file (83.3), otherwise your spec card's stock car | The turn it takes; a sleeper fools it |
| **Weather** (RI-060) | A rival that likes rain flashes more on wet nights; one that refuses it uses Gate 62.4's refusal and says why. Preference follows the build (all-wheel drive, trucks, or semi-slicks on a big rear-drive car), never a hidden wet skill | Its tyres and stance; the refusal bark |
| **The save** (Gate 43) | Holds a failing engine if aggression ≥ 7, or its crack is Last Stand and it's within 20% of your Nerve, or it's a boss in a title race. Lifts if its own car is on a slip (unless aggression ≥ 9), if the car is sacred, or otherwise | Gate 43's tells, then the lift or the hold |
| **Slips** (Gate 69.6) | Gate 69.6's offer and accept rules; aggression ≥ 8 adds +10 SI to the band it accepts. Sacred cars are never staked | Its answer to your stake wheel |
| **Captains' orders** (closes L-105) | An AI captain re-decides every 10 s with Gate 68's signals: **Push** when its team's total Nerve is ahead and the other side's weakest car is within 150 m; **Shield me** when the captain leads and is under 40% Nerve; otherwise **Free**. The Kuro-Kai's mountain pairings take no orders | The captain's flash and horn, as yours |
| **Memory: rams** | Every Ram you make is logged against that rival. A rival you've rammed gets +2 aggression against you for the season and calls you a rammer. Three Rams in a game week and the great houses and the Kuro-Kai refuse your flash for 3 nights (Gate 79.2's −1 standing still applies) | Barks; refused flashes |
| **Assists** (Gates 6, 35) | Rivals read your spec card and some sneer at your assists. It changes their barks and nothing else: no Nerve, no matching | Barks only |
| **Welching** | Gate 70.2's rate by group (now in the file per rival) | The drive-off |

### 87.4 They know the colour (RI-055, adopted with the critics' limits)

- **A look** is a car's body, colour or wrap, and plate (RI-001). Rivals and crowds know your car by its look, not by a menu.
- **Street fame.** Each win seen by a named rival or a crowd adds a point to that look: **10** points and it's noticed, **25** known, **60** famous. There's **no meter**: you find out from barks ("the green Hibana again") and the crowd (Gate 89).
- **What it does.** Class-matched rivals (Gate 4.4) call out a known look half as often again, a famous one twice as often. Wins in a known look earn **+5% Rep**, famous **+10%**, **on top of** Gate 8's Rep, never instead of it (the critics' first limit).
- **What a respray costs.** A respray starts a new look at zero. Your own Rep and standing are untouched; the car's street fame is gone. That's the trade: hide a car the police know (Gate 51's heat rule), or keep the car the scene knows.
- **Wraps** hide the look underneath while they're fitted: the wrap is its own look. Peeling one shares paint's once-a-week limit (D-R175), so wraps can't be cycled.
- **Ghost cars** can earn fame on the street, though they can't enter sanctioned events (D-R79).
- **The crowd's side** of recognition is built in Gate 89, inside Gate 9's caps.

### 87.5 Barks

**The rules** (tone bible): each line passes the three questions (would this person say it here to get what they want; is the joke aimed at a behaviour; did anyone clean it up, explain it or wink). Every voice is its own: if another character could say the line unchanged, it's rewritten. Profanity where the character would use it; slurs only under rule 13 (who says them and why), flagged for the director. Everyone is prejudiced in their own words (D-70). The great houses and the pass crews are never the joke; the tourists never wink.

**Situations** (each rival's bark set covers all of them): flash; answer; refusal (tier, weather, standing, dress code); line-up; overtaking; being overtaken; the crack tell; the crack; win; loss; slip won; slip lost; welching; being rammed; ramming; assists; recognition; and, for the Kuro-Kai, the lift.

**Sample lines**, one voice each, as the standard to write the rest to:

| Who | Situation | Line |
| --- | --- | --- |
| A Copper Tweakers member (Tier 1) | Loses and folds (replaces Gate 10's placeholder, closes L-21) | "My brakes are shot. That's the only reason. Fuck you and your brakes." |
| Darla Penhurst, "Carpool" | Flash | "I have a pickup at six. This won't take long, sweetheart." |
| Tanner Delaney, "Max Rep" | Assists | "Traction control? Bro. You skip leg day on the car too." |
| Wendell Harker, "Torch" | Win | "Built that out of a bathtub and a fence. What'd yours cost?" |
| Gary Pomeroy, "Sir Gareth" | Refusal (wet) | "No knight rides on such a night. Also my wipers don't work." |
| Bobby Ray Kessler, "Blower" | Line-up against an import | "Look at that. Sounds like a sewing machine with a grudge." |
| Teo Casillas, "Primo" | Being overtaken | "Okay. Okay. Now you're family. Now I have to kill you." |
| Hiro Watanuki, "Sideways" | Loss | "You won. Nobody filmed it. So did you?" |
| Dr. Ingrid Vossberg | Loss | "A promising result. For you. Write that down, Klaus." (Klaus is a chimp.) |
| Captain Eckhart Lorenz | Line-up | "Your car is inspected. It is inferior. We begin in twenty minutes." |
| Boyd Tolliver | Refusal (unlit road) | "Ain't racing where I can't see. And I don't need to see you." |
| Salvatore Benedetti | Dress code | "Come back dressed. I don't race a car that looks like it slept outside." |
| Jalen Pike, "Tags" | Contact | "You touched it. You *touched* it. Now it's personal." |
| Enzo Ruggiero | Win | "Tell your family you raced well. Tell them where." |
| Arkady Belov | Slip won | "A small misunderstanding. You have three nights to fix it." |
| Leung Ka-wai | Loss | "Again. Double. Tonight." |
| Valentina Arce | Contact | "Clause four. My office will send the invoice." |
| Andre Whitlock | Refusal (off the Hood) | "You want me, you come home. Everybody here's already watching." |
| A Yamagami driver | The lift | (Nothing. Hazards once, then the lift.) |
| Rentaro Ishida | Win | "The tower sends its regards." |
| Roz Kettering | Hired against you | "Nothing personal. They paid first." |
| Linda From Accounts | Line-up | "I've had a long day of spreadsheets. This relaxes me." |
| Big Tony | Loss (gets out, applauds) | "Beautiful. Beautiful. Now I gotta break your legs. That's what we say. It's a compliment." |
| The Last Toll | Every situation | (Never speaks. Its anthem, then nothing.) |

The full bark sets (about 20 situations for each named rival, and a set per member type) are written to these lines in production. They're flagged for the director's tone review with every other line in the game (L-122).

### 87.6 Decisions

| ID | Decision |
| --- | --- |
| D-R324 | The 300-rival file is built by tools/rival_roster.py into tools/data/rivals.csv with every field of Gate 76.5; its checks match Gate 76.2 and the fit rule; great house bosses are their team leaders, and the Kuro-Kai have five leaders (note added to 76.3) |
| D-R325 | Names: original, screened, no duplicates or near-clashes; five renames made in Gates 80, 81, 85 and 86; faction name pools and nicknames; 32 more player street names (40 in all) as in 87.2 |
| D-R326 | AI decisions as in 87.3: flashing, road choice from what the rival knows of your build, weather from the build (RI-060), the save (Gate 43), slips with aggression, captains' orders every 10 s (closes L-105), ram memory (+2 aggression for the season; 3 Rams a week brings 3 nights of refusals from the houses and the Kuro-Kai), assists only in barks |
| D-R327 | RI-055 as in 87.4: looks, street fame at 10 / 25 / 60 with no meter, more class-matched call-outs and +5% / +10% Rep on top of Gate 8, a respray resets the look, wraps are their own look and share the once-a-week limit |
| D-R328 | Bark rules, situations and the sample lines in 87.5; Gate 10's placeholder replaced (closes L-21) |

### 87.7 Idea man

No new pitch.

### 87.8 Critic pass

| # | Issue | Size | Fix |
| --- | --- | --- | --- |
| C-1 | Gate 76.3 said the Kuro-Kai's top crew leader is the house's team leader, but Gate 83 gave the house a separate Syndicate leader. | **Medium** | Fixed: the file and 76.3's new note: Ishida is the boss, and the four crews have their own leaders (87.1) |
| C-2 | Five names were close enough to confuse in barks and commentary. | **Medium** | Fixed: renamed in the passed gates (87.2) |
| C-3 | Road choice could use knowledge the rival doesn't have. | **Medium** | Fixed: only a hood read, a bought file or your spec card's stock car; a sleeper fools it (87.3) |
| C-4 | RI-055's limits had to be met in full. | **Medium** | Fixed: Rep bonus on top, never instead; no meter; class-matched call-outs; wraps can't be cycled; the crowd within Gate 9's caps (87.4, Gate 89) |
| C-5 | "Tourist" in Gate 10's placeholder now means something else in the game. | Small | Replaced (87.5), closes L-21 |
| C-6 | Thousands of bark lines need the director's tone review. | Small | Ledger L-122 |

**Verdict:** PASS after fixes C-1 to C-4.

Progress: 87 of 100 | Ledger: 121 small issues (32 closed) | Next: Gate 88 Rivals integration check.
