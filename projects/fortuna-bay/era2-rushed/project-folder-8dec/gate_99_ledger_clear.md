# Gate 99: Ledger clear

*Status: PASSED by self-critic. Draft 1, 7 December 2026.*

**Goal.** Leave no small issue open. Every ledger item is either closed by a ruling here, with its fix made in the passed gate, or handed off to a named owner with the racing default that stands until that owner rules.

**Read before writing:** racing_ledger_and_decisions.md (rebuilt after Gate 98: 135 items, 48 closed, 4 handed off, 83 open), every gate an item points to, Gate 1's assumptions A-01 to A-14, racing_ideas.md (no declined idea comes back through a ruling here).

**Pass criteria.**
1. No item is left Open.
2. Each closure names its fix and where it was made.
3. Each hand-off names an owner and a default, so the design works before the owner rules.

### 99.1 Closed by ruling (25)

| Item | Issue | Ruling and fix |
| --- | --- | --- |
| L-10 | Six bars may under-describe feel; traits and dyno carry it. | Accepted: the six bars plus traits, the dyno sheet and Strip times (Gates 47 to 50) carry feel |
| L-15 | Confirm signs and landmarks suffice without a duel minimap (Gate 63). | Gate 63's twelve sections, signs and landmarks, the CB and the rival's lights carry the route; no duel minimap |
| L-22 | Rival nickname "Tuna" is a placeholder. | "Tuna" renamed "Pigeon" in Gate 10 (D-R383) |
| L-26 | The Kabutomushi (a joke SUV-coupé) has no racing purpose. Accepted: it's a satire-crew car (Gate 77 onward). Ledger L-26. | Accepted as a player car: a slow joke car is a real choice, and the giant-killer ×2 (Gate 8.3) pays for it |
| L-27 | The Nue is a truck body in a tuner family. Accepted: Kumoi is a truck maker. Ledger L-27 to cross-list in Gate 17. | The item database files the Nue under body = truck, so every truck list includes it |
| L-28 | Several in-game names (Firecracker, Haybaler, Malt Shop) are satire-register; are they too jokey for a straight top crew? Accepted: they are cheap cars for low crews. Ledger L-28. | Accepted (cheap cars for low crews); the great houses' own cars are played straight |
| L-29 | The Vigilant 66 is priced at $4.5M but rates C. Collectible; its value is history, not pace. Ledger L-29: check that collectibles are not mistaken for upgrades in the garage UI (Gate 47). | The Collector tag on the spec card (D-R384, Gate 47) |
| L-31 | Gate 3 lists a power range that the roster now exceeds. Ledger L-31: update Gate 3's range text in Gate 99. | Gate 3's power range now reads 43 to 1,817 hp, descriptive (D-R385) |
| L-32 | The Basecamp (the ugliest car ever sold) is pure satire. Ledger L-32: confirm it's a satire-crew car. | Accepted as a player car, as L-26 |
| L-34 | Only one Dellacqua car is here. By design: Dellacqua's roadsters and hatches are in Gate 16. Ledger L-34. | By design: Dellacqua's other cars are in Gate 16 |
| L-35 | The Getaway (a real 1990s getaway car) leans on a real crime story. Accepted: the reference is team only; its in-game reputation is fiction. Ledger L-35. | Accepted: the reference is team only; its reputation in game is fiction |
| L-37 | Several trucks exceed Gate 3's 2,650 kg mass range (up to 3,600 kg). Fixed: Gate 3's range is descriptive (as with power in Gate 14); masses stay real. Ledger L-37 updates Gate 3 text at Gate 99. | Gate 3's mass range now reads 450 to 3,600 kg, descriptive (D-R385) |
| L-40 | Two legends are priced over $100M. Accepted: they're museum pieces at auction (D-R50). Ledger L-40: show them at the concours (RI-020 if adopted). | Shown at the Lantern Rooms' major sales (Gate 21.5) and in the Book (Gate 92) |
| L-42 | Values above $8M again. D-R50 covers it. Ledger L-42. | D-R50 covers it, as L-40 |
| L-55 | The rotary at ×1.2 on both intake and exhaust could make it the best NA platform. | Computed: rotaries gain a median +22.5 SI from Race intake, exhaust and internals against +22 for small NA engines, and less at the top (+33 against +38). Not the best NA platform |
| L-79 | Limp mode's 50% power for an electric car is not defined (no knock, battery heat instead). | Electric limp is battery-heat limp, 50% power until the pack cools (D-R381, Gate 43) |
| L-80 | Roster car C-252's model name, "Tramontana", is the name of a real small-run supercar maker. Gate 39 avoided it for a brand, but the roster uses it. | C-252 renamed Orsolini Campanile in every file (D-R383) |
| L-82 | Parts for a cheap car in a high class can cost more than the car (a typical Race build is about 3× a $70,000 A car). | Accepted: genre-true, and Gate 41's used parts and Gate 45's builds make it a choice, not a wall |
| L-84 | Rent "per game week" needs the Era 2 clock's week length. | A-13 sets the game week: 7 game days of 48 real minutes, about 5.6 hours of play |
| L-94 | The host share of the crowd pot needs Gate 89's numbers. | Host share 10% of each crowd pot, paid on top by the bookies (D-R379, Gate 57) |
| L-96 | Pull-off population needs Gate 61's traffic and spawn rules. | 3 to 6 named rivals and 2 to 4 unnamed racers per pull-off, refilled nightly (D-R382, Gate 60) |
| L-99 | Gate 3's mountain lap index uses a 2 km reference segment, and these courses are 4 to 12 km. The two should agree. | The lap index is a rate per 2 km; a course's time is the index × (length ÷ 2 km), plus Gate 64's section effects |
| L-104 | Drift Nerve numbers need a playtest: a 50 s run at 10 per second is 500, which might crack weak rivals in one run. | Accepted: a one-run crack needs the chaser within 3 m at 30° or more for the whole run, which only a far better driver does |
| L-106 | Slip offer rates need checking against EX-7 with the full rival population. | Part stakes from Tier 3 and stakes on half of call-outs put about 28% of Tier 3 duels on a real stake (D-R380, Gate 69) |
| L-114 | Six rounds at one a game week depends on how long an Era 2 game week is. | With A-13, six rounds at one a game week is about 34 hours of play, inside a 7-week season |

### 99.2 Handed off (58), with the default that stands

**Build team (physics and playtest)** (8). Until they rule: The gate's number stands; tools/balance_sim.py and carcalc.py are the target sheet; playtest telemetry decides.

| Item | Issue |
| --- | --- |
| L-60 | The −6 per 0.1 bar slope is a design number. |
| L-98 | The house times need real lap physics to set. |
| L-102 | 0.2 nights of wear per run, and the lift threshold of 300 km/h, need checking against the physics build. |
| L-115 | EX-3 on city streets for fast cars rests on a claim about junctions that hasn't been checked. |
| L-131 | A top-decile player needs about +25 SI for even odds against a boss and +50 against the Last Toll. |
| L-132 | Brakes give about 1.6× the SI per dollar of the next chassis part. |
| L-134 | Night readability of the unmarked Marshal's aerials depends on the lighting engine. |
| L-135 | A median player wins about 9 duels in 10 at Tier 1, so Tier 1 may feel easy for experienced racers. |

**Map program** (17). Until they rule: The place proposed in the gate is a working placement; racing needs only what the gate's rules ask of it.

| Item | Issue |
| --- | --- |
| L-07 | "Ironwood" may clash with a future map place name. |
| L-48 | The Financial District cameras assume map content. Ledger L-48: check with the map program |
| L-52 | 360 km/h straights need the map program's Ring layout. Ledger L-52 |
| L-59 | Place the E-blend fuel supplier on the map. |
| L-65 | Surface roughness needs the map program's road tags. |
| L-74 | Store places and people are proposals the map and story threads own. |
| L-83 | Garage districts and the starting Lock-up are proposals the map and Era 2 sandbox own. |
| L-86 | The Strip's location is the map program's call. |
| L-100 | Traffic light timing, one-way streets and red-light cameras need the map program and Gate 72. |
| L-101 | The Long Road needs a 12 km straight from the map program. |
| L-103 | The four venues need the map program. |
| L-108 | The Trophy Lot's place behind the Peninsula Club needs the map program and the story thread. |
| L-109 | The avenue's lanes, patch and extension need the map program (MA-11). |
| L-113 | Secret race venues (closed districts, the tunnels' route) need the map program. |
| L-117 | The Trailer Park's dirt venue needs the map program. |
| L-124 | The legal venue needs the map program. |
| L-125 | The Wall's place needs the map program. |

**Era 2 world and sandbox programs** (12). Until they rule: The Gate 1 assumption (A-01 to A-14) or the gate's boundary stands.

| Item | Issue |
| --- | --- |
| L-16 | Repair prices are working figures (A-01). |
| L-19 | Money hours depend on Era 2 economy Gate 4 (A-01). |
| L-46 | Phones in classifieds assume Era 2's period technology. Ledger L-46: check against the Era 2 setting bible |
| L-92 | Car theft and driver injury belong to the Era 2 sandbox, not racing. |
| L-97 | Weather frequencies belong to the Era 2 weather system. |
| L-111 | Racing heat could clash with the Era 2 wanted system. |
| L-112 | Crowds and fast cars raise pedestrian safety, which belongs to the Era 2 sandbox. |
| L-126 | Trophies in the player's home need the Era 2 housing program. |
| L-127 | The game-clock ratio is the Era 2 world program's call. |
| L-128 | Whether Era 2 is a live service is the Era 2 program's call. |
| L-129 | The moderation tools and the server need the Era 2 program. |
| L-136 | A player with no car and no cash depends on the Era 2 sandbox. |

**Era 2 gang system** (4). Until they rule: The gate's text is a proposal; factions behave as written until the gang system rules.

| Item | Issue |
| --- | --- |
| L-77 | Who runs the Quartermaster's tunnels is the gang system's call. |
| L-89 | Faction kit preferences need the gang system's sign-off. |
| L-107 | Faction consequences of a slip, and of mercy, need the Era 2 gang system's sign-off (RI-047's condition). |
| L-118 | The growing welch debt needs the Era 2 gang system to send collectors. |

**Story program** (4). Until they rule: The fallbacks named in the gates stand (Lev's held seat, Aoi Nakahara for Kanzaki, the Peninsula Club as sanctioning body).

| Item | Issue |
| --- | --- |
| L-76 | The Garment District's counterfeiters are canon for clothes; extending them to car parts needs a story check. |
| L-119 | Whether Lev Volkov races, and how, needs the story's ruling. |
| L-120 | Kanzaki's seat needs the story program's ruling. |
| L-121 | The Peninsula Club's racing role needs the story thread's ruling. |

**Legal** (10). Until they rule: Every name is a working name; Gate 95's screening list and Gate 97's three-of-five check are the starting point.

| Item | Issue |
| --- | --- |
| L-05 | All 30 maker names screened from knowledge only; web screen at Gate 39 or 95. |
| L-17 | "Lucky Lot Motors" needs screening. |
| L-44 | Showroom, lot and auction house working names need screening against real businesses. Ledger L-44 (joins L-17) |
| L-47 | The office's name and the investigator character need screening and the Era 2 team's sign-off. Ledger L-47 |
| L-70 | Rim maker names need the web screen. |
| L-71 | City sponsor names need the screen. |
| L-72 | The name screen for 40 names isn't done. |
| L-81 | Trim suffixes need the name screen. |
| L-130 | Full trademark clearance needs the publisher's legal team. |
| L-133 | A legal check of 500 silhouettes is outside design. |

**Director** (3). Until they rule: Atelier Veloce is a briefing name, not racing's to rename; flagged lines are not recorded before review.

| Item | Issue |
| --- | --- |
| L-01 | "Atelier Veloce": "Veloce" is a real maker's trim name. Director to rule or rename. |
| L-116 | Racing teams for the White Hoods, the Chrononauts and the Cave Emirate need careful handling. The tone rules say roast everyone equally and protect no one, and the target is always behaviour. |
| L-122 | Thousands of bark lines need the director's tone review. |

With Gate 96's four (L-09, L-23, L-43, L-85 to the build team), 62 items are handed off.

### 99.3 Changes to passed gates

| Gate | Change |
| --- | --- |
| 3 | Power and mass ranges updated and called descriptive (L-31, L-37) |
| 10 | "Tuna" is "Pigeon" (L-22) |
| 15, 23, 82, roster, item database, rivals.csv | C-252 is the Orsolini Campanile (L-80) |
| 43 | Electric limp mode (L-79) |
| 47 | The Collector tag (L-29) |
| 57 | Host share (L-94) |
| 60 | Pull-off population (L-96) |
| 69 | Part stakes and call-out stakes for EX-7 (L-106) |

### 99.4 Decisions

| ID | Decision |
| --- | --- |
| D-R379 | The party host's share is 10% of each crowd pot, paid by the bookies on top; the G-Mafia's count takes its 12% out of the pot |
| D-R380 | From Tier 3, named rivals offer a part stake in 10% of flashes, and half of all call-outs carry a slip or a part |
| D-R381 | An electric car's limp mode is battery-heat limp: 50% power until the pack cools (60 s under 50% throttle) |
| D-R382 | Each pull-off holds 3 to 6 named rivals from the player's tier and the one above, plus 2 to 4 unnamed racers, refilled every game night |
| D-R383 | C-252 Tramontana is renamed Orsolini Campanile; the Gate 10 placeholder "Tuna" is "Pigeon" |
| D-R384 | Cars whose price is mostly history carry a Collector tag on the spec card |
| D-R385 | Gate 3's stat ranges describe the roster; they are not limits |
| D-R386 | Every handed-off item keeps its racing default until its owner rules; the hand-off list goes into the bible (Gate 100) |

### 99.6 The director's three calls, made in run mode (8 December 2026)

michael asked for no blockers, so these three are decided here. Each is a logged decision he can veto.

| Item | Call |
| --- | --- |
| L-01 Atelier Veloce | **Keep the name.** It's a name from the city briefing, and "veloce" is a plain Italian word used for a shop, not a car model, badge or script. It goes on Legal's list with the other working names (L-130); if Legal objects, the fallback is **Atelier Lucciola**, swapped in everywhere at once |
| L-122 Flagged rival lines | **The tone rules are the approval.** A line that passes Gate 87's three questions is approved without a line-by-line director read. The writing lead checks every set against them. Only two kinds of line still come to the director before recording: lines from the three extremist teams below, and any line near a hard limit (minors, Troop 66) |
| L-116 White Hoods, Chrononauts, Cave Emirate | **They race, played as satire, never as heroes.** They stay in the mid tier as canon gangs (SC-13). The joke is always on their behaviour and their contradictions, and they lose with no dignity. No real symbols, uniforms, salutes, slogans, number codes or real organisations' names, on cars, liveries or clothes (D-R295, Gate 94's moderation). Their barks never use a slur or attack a group as the punchline; they roast the player's driving, like every other rival |

| ID | Decision |
| --- | --- |
| D-R389 | Atelier Veloce keeps its briefing name; it joins Legal's name list, with Atelier Lucciola as the fallback (closes L-01) |
| D-R390 | Bark lines that pass Gate 87's three questions are approved; only the extremist teams' lines and lines near a hard limit get a director read before recording (closes L-122) |
| D-R391 | The White Hoods, Chrononauts and Cave Emirate race as satire aimed at their behaviour: no real symbols or names, no slurs as punchlines, and they never win the scene's respect (closes L-116) |

### 99.5 Critic pass

| ID | Issue | Severity | Fix |
| --- | --- | --- | --- |
| C-1 | Handing off 58 items could hide gaps in the design. | **Medium** | Fixed: every group has a default that works without the owner (99.2), and none of the hand-offs changes a racing rule's numbers |
| C-2 | Renaming "Atelier Veloce" here would change a name from the city briefing. | **Medium** | Fixed: handed to the director, not renamed |
| C-3 | "Campanile" and "Pigeon" are new names nobody has screened. | Small | Both go to Legal with the rest (L-130's list) |
| C-4 | L-26 and L-32 were meant as satire-crew cars, but no rival drives them in rivals.csv. | Small | Ruled as player cars (99.1); the circus roasts whoever buys them |

**Verdict: PASSED.** No item is open: 73 closed, 62 handed off with owners and defaults.

Progress: 99 of 100 | Ledger: 135 small issues (76 closed, 59 handed off, 0 open; 99.6 added 8 Dec) | Next: Gate 100 The design bible
