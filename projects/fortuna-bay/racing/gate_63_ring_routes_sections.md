# Fortuna Bay Street Racing: Road to 100
## Gate 63: Night Ring routes and sections

*Status: PASSED by self-critic. Draft 1, 7 December 2026.*

**Goal.** Give the Night Ring a shape that a racer learns section by section. Then define the open-road city duel, where the leader picks the road (RI-041). Two adopted ideas live here: the section times sprayed under the overpasses (RI-006) and the wheels with flowers (RI-012). Everything stays a list of needs for the map program (Gate 1 boundary), not a drawn layout.

**Read before writing:** Gate 1 (A-03, EX-1, EX-5, RP-4, RP-6, RP-10), Gate 5 (5.2 leading drain, 5.3 lift in the open, 5.4 Pressure, 5.7 how a duel ends), Gate 24 (D-R84), Gate 32.2 (bottoming, D-R112), Gate 36 (tyre off-road effect), Gate 60.1 (flashing), Gate 61 (D-R202 to D-R204, 61.5), Gate 62 (weather), RI-006, RI-012, RI-034, RI-041 and their critics' conditions.

**Pass criteria.**
1. The Ring's sections add up to Gate 61.5's needs: about 30 km, 6 pull-offs no more than 7 km apart, exactly 3 straights of 2 km or more, 2 tolls, 2 tunnels, and a big view about every 90 s.
2. D-R84 is checked against the road's shape and the stat model, with no hidden limit.
3. RI-006, RI-012 and RI-041 are built to every condition their critics set.
4. Each city duel's length fits EX-1 for its tier.
5. No rule here contradicts Gate 5's drains or 5.7's ends.

### 63.1 The twelve sections

The names are working labels for the map program. The section number is what crews spray under the overpasses ("RING SECT 4").

| # | Section | Length | Starts at km | Traffic (61.1) | What it tests | Big view (EX-5) |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Harbour Run | 3.4 km | 0.0 | ×0.5 | Fast sweepers along the water, truck convoys from the port | Container cranes lit up |
| 2 | **Causeway** (straight A) | 2.4 km | 3.4 | ×1 | Top speed, draft off trucks | The bay opening up |
| 3 | East Toll | 0.8 km | 5.8 | ×1.5 | Booth chicane, braking from top speed | — |
| 4 | Downtown Canyon | 2.6 km | 6.6 | ×1.5 | Tight kinks between towers, short sightlines, taxis | — |
| 5 | The Drain (tunnel 1) | 2.2 km | 9.2 | ×1 | Sodium light, no phone or CB signal, echo | — |
| 6 | Interchange | 2.4 km | 11.4 | ×1 | Merges and stacked ramps, lane choice | Ramps layered over the city |
| 7 | **Bay Bridge** (straight B) | 2.8 km | 13.8 | ×1 | The longest straight, crosswind in rain (Gate 62) | The whole skyline |
| 8 | Outer Sweepers | 5.0 km | 16.6 | ×0.5 | Long fast curves over the hills, commitment | The crest above the bay |
| 9 | Hill Tunnel (tunnel 2) | 2.0 km | 21.6 | ×1 | A curving tunnel, a blind exit | — |
| 10 | West Toll | 0.8 km | 23.6 | ×1.5 | Booth chicane | — |
| 11 | Downtown Spine | 3.0 km | 24.4 | ×1.5 | Dense traffic, lane threading | The towers above the road |
| 12 | **Airport Straight** (straight C) | 2.6 km | 27.4 | ×1 | Top speed, a long braking zone into the harbour | Landing lights overhead |

**Total 30.0 km.** Downtown and toll sections run ×1.5 and harbour and outer sections ×0.5, as D-R202 says.

**Pull-offs (D-R199)** sit at km 3.4, 9.2, 13.8, 19.0 (a lay-by on the crest), 24.4 and 30.0. The gaps are 3.4, 5.8, 4.6, 5.2, 5.4 and 5.6 km, so none is more than 7 km from the next.

**Big views** come at sections 1, 2, 6, 7, 8, 11 and 12. The longest gap without one runs from the end of section 2 to the start of section 6, which is 5.6 km. At a B-class pace of 230 km/h that's 88 s, so EX-5's 90 s holds for every class.

### 63.2 How the road holds D-R84

D-R84 says cars pass 360 km/h only on the three long straights. Gate 24 wrote it to mean that **the extra power only pays off there**. Checking the road's shape against the stat model shows that the shape alone can't hold a hard ceiling for the best cars:

- **The check.** The best aero builds in the roster (C-498 and C-499 with full aero, Gate 34, on semi-slicks) hold about 3.3 to 3.5 g at 360 km/h by `carcalc.py`'s downforce model. They would take a 600 m bend flat at 360. A hypercar gains the last 30 km/h below 360 in about 200 m. No street layout can keep such a car under 360 everywhere without becoming a slow road for everyone else.
- **What the road does instead.** Outside sections 2, 7 and 12, no stretch runs more than 1.2 km without a bend of radius 250 m or tighter, or a toll. Those bends cap even the best aero build at about 330 km/h (3.5 g at 250 m). Between them an L car may touch 360 for a second or two, but it has to brake again, so the time gained is small. Only the three straights give the length to **hold** 360 and more, which is where the extra power pays off.
- **Traffic does the rest** (Gate 61). Above 360, the closing speed on traffic is 270 km/h or more, so a traffic event comes every 4.4 s or less even at Light density, and a traffic hit costs 120 Nerve plus 4 per km/h lost (Gate 5). Going over 360 off the straights is allowed, brief and very risky. That's the X and L player's choice.
- **D-R84 is refined, not dropped** (D-R209): speeds above 360 km/h are *held* only on the three long straights. A note is added to Gate 24.
- **This is a need, not a layout.** It goes to the map program with 61.5's list. L-52 stays open until the layout exists and Gate 95 checks it with the physics build.

### 63.3 Duels on the Ring

- **A Ring duel has no finish line.** It ends only by Gate 5.7's ends. The loop never runs out, so Nerve sets the length, as EX-1 intends.
- **Taking an exit during a Ring duel is a bail** (5.7: a loss and a Rep penalty). The off-ramps in 61.5 connect the Ring to the city for cruising, for city duels (63.6) and for escaping police (Gate 72). They are not a way out of a lost duel.
- **Where you are matters.** A duel that starts at the pull-off at km 24.4 meets the Downtown Spine and then straight C, so a high-powered car likes it. One that starts at km 13.8 runs the Bay Bridge into the long Outer Sweepers, which suits a handling car. Racers choose where to flash (Gate 60), and good players learn which pull-off suits their car.

### 63.4 Section times under the overpasses (RI-006)

Each section ends at an overpass, a sign gantry or a tunnel mouth. Crews spray their times on its underside, lit by your headlights as you pass under it.

| Rule | How |
| --- | --- |
| **What's timed** | Every section you drive in racing hours (22:00 to 04:00) is timed, in a duel or alone. A run with a traffic hit or a wreck doesn't count. Nothing is shown during the run; you see your time only when you stop at a pull-off and check your phone (RP-6) |
| **Two lines per board** | The **house time** belongs to the faction that holds that stretch of the Ring (Gate 1's turf rotation), set by its best driver. The **street time** is the best by any Tier 1 to 3 racer. The street time gives an early player a target they can beat. The house time is a Tier 4 or 5 goal |
| **Crossing out** | Beat a time, then stop on the shoulder bay beside that section's overpass before the night ends. Hold Interact for 5 s and you cross out their time and spray yours. A car stopped on the shoulder can be noticed by a passing patrol (Gate 72) |
| **Crews notice** | Crossing out a house time earns Rep and a call-out from that faction within 3 nights (Gate 60.3): they want it back. If their best driver can beat your time in their car, they respray it 0.5% faster within a week. A time they can't beat stays yours |
| **Weather** | Rain times count. In rain everyone is slower, so a dry time rarely falls on a wet night (Gate 62) |

**Why it improves the loop.** The Ring gets a solo goal for the quiet hours, which answers Gate 61's C-3: a Tier 1 player out at 3 am, when the Ring is empty, can hunt street times. Each crossed-out house time brings a call-out, which leads to a duel. Learning sections pays off in duels, because a driver who knows section 9's blind exit doesn't lift there (Gate 5.3).

### 63.5 Wheels with flowers (RI-012)

Where racers have died, crews leave a wheel by the barrier with flowers and candles.

| Rule | How |
| --- | --- |
| **Where** | 7 on the Ring, at the places where people really would die: both toll exits, both tunnel exits, the tightest kink in the Downtown Canyon, the end of straight C, and the fastest crest of the Outer Sweepers. The mountain road has its own (Gate 64), and the city has more (Gate 84) |
| **Readable at speed** | Lit by a red road flare and candles, visible 300 m ahead, which is 3 s at 360 km/h (the critics' condition, RP-4). Kuro-Kai drivers flash their hazards once as they lift, so the player learns what's happening before they understand why |
| **Lifting** | Below 50% throttle for at least 1 s within the 150 m before the wheel |
| **The Nerve rule** | Inside that 150 m, Gate 5.3's "lift in the open" drain doesn't apply to either car. That is the only change to Gate 5. A driver who keeps their foot down just gains road, and the leading drain (5.2) does the rest |
| **The respect** | Lift while duelling a Kuro-Kai driver, or with one in sight, and you gain Kuro-Kai standing and Rep with the four pass crews. Keep your foot down while they lift, and you'll probably win the section, but Kuro-Kai drivers refuse your flash for 3 nights ("You don't lift for Daichi, you don't race us") |
| **Who cares** | The Kuro-Kai and its pass crews always lift. The other great houses lift if they're ahead and don't if they're behind. The highway gangs and the low-tier circus don't care (RP-10) |
| **No farming** | Respect counts once per wheel per night, and only with a Kuro-Kai driver present |

**Why it improves the loop.** It's a real choice in a duel, with a price either way: give up road, or give up the crews at the top of the ladder. The wheels also mark the most dangerous places on the Ring, so lifting there is often sensible driving anyway.

### 63.6 Open-road city duels

Flashing (Gate 60.1) works in the city too. A city duel is a Nerve duel with a **finish point** and a leader who chooses the road.

| Rule | How |
| --- | --- |
| **Finish point** | The landmark that the start line faces and that falls in the tier's distance band, chosen from about 24 landmarks visible on the night skyline (cranes, lit towers, the Ring's on-ramps, the bluff's beacon). The rival names it as you line up ("To the cranes"). There's never a marker (RP-6) |
| **Length cap (EX-1)** | Straight-line distance to the finish: **1.5 to 3 km for Tiers 1 to 3** (roughly 2 to 4 km by road and 60 to 120 s), and **3 to 5 km for Tiers 4 and 5** (90 to 240 s) |
| **How it ends** | A crack ends it first, as Gate 5.7 says. Otherwise the first car to reach the landmark's plaza (within 50 m) wins. Leaving the city or going the wrong way is a bail |
| **Who picks the road (RI-041)** | The car in front chooses the route at every junction. Overtaking takes over the choice |
| **The gap** | While the follower is on the leader's path, the gap is measured along that path (the critics' condition). A follower who takes a different street gambles: the gap is then the difference in road distance left to the finish, and they can't build Pressure (Gate 5.4 needs them within 60 m on the same road). A shortcut can win the race, but it can't land Pressure |
| **Surfaces** | Every street is tagged smooth, rough (cobbles, broken asphalt, rail crossings, speed humps) or dirt (alleys, building sites). Below off-road 1 a car bottoms out on rough and dirt with exactly Gate 32.2's values and no extra Nerve penalty. Tyre off-road effects follow Gate 36. Rough roads cost the leader too |
| **Readable** | A rough street can be seen and heard 150 m before the junction: the shine of cobbles, the crossing bells, the patched road under streetlights. There are no markers |
| **Reading the rival's ride** | Only from visible stance, or from a hood read at a party (RI-034). The game never shows the rival's off-road rating |

**How the AI chooses the road.** These rules are tied to the AI's ride and are readable, as the critics asked:

1. By default, it takes the shortest road route to the finish.
2. A leader with off-road 3 or more, against a follower whose stance shows they're lowered, takes a rough route if it's no more than 20% longer.
3. A lowered leader avoids rough streets if a smooth route is no more than 20% longer.
4. Faction habits: the Baja Trophy Raiders take dirt whenever they can. The Cártel del Eclipse never takes rough roads ("never a scratch"). The Sovereign Crown's lowriders keep to the boulevards.

**Why it improves the loop.** Suspension and off-road become a weapon in the duel (Gate 32), and reading a rival's car before the race pays off. A truck and a lowered coupe of the same SI fight very different races in the city.

### 63.7 What goes to the map program

These are added to 61.5's list:

| Need | Value |
| --- | --- |
| Ring sections | The 12 in 63.1, with their order, lengths and traffic factors |
| Bend rule | Outside the 3 straights, no stretch over 1.2 km without a bend of radius 250 m or tighter, or a toll |
| Overpasses | One at the end of each section, each with a lit underside and a shoulder bay |
| Memorials | 7 sites on the Ring (63.5) |
| City landmarks | About 24 that can be seen from 3 km at night |
| Road tags | Smooth, rough or dirt on every city street (closes the spec half of L-65; L-65 stays open until the tags exist) |

### 63.8 Decisions

| ID | Decision |
| --- | --- |
| D-R208 | The Night Ring has 12 sections totalling 30 km (63.1), with traffic factors, 6 pull-offs no more than 5.8 km apart, and 7 big views |
| D-R209 | D-R84 refined: speeds above 360 km/h are *held* only on the 3 long straights. Outside them the Ring has a bend of radius 250 m or tighter (or a toll) at least every 1.2 km, which caps even the best aero build near 330 km/h. L cars may touch 360 briefly between bends, at traffic's risk |
| D-R210 | A Ring duel has no finish line and ends only by Gate 5.7. An exit during a Ring duel is a bail. Off-ramps are for cruising, city duels and escaping police |
| D-R211 | Section times (RI-006): timed in racing hours, clean runs only, two lines per board (house and street), crossed out at the overpass's shoulder bay, a call-out from the faction, resprayed 0.5% faster only if their best driver can beat it |
| D-R212 | Wheels with flowers (RI-012): 7 on the Ring, visible from 300 m. Lifting within 150 m waives "lift in the open" for both cars and earns Kuro-Kai standing once per wheel per night. Keeping your foot down while they lift means 3 nights of refused flashes |
| D-R213 | City duels: the finish point is a skyline landmark named at the line-up. Straight-line distance 1.5 to 3 km for Tiers 1 to 3 and 3 to 5 km for Tiers 4 and 5. A crack ends it first; otherwise the first to the landmark wins |
| D-R214 | Route choice (RI-041): the car in front picks the road. The gap is measured along the leader's path, or by road distance left when the follower leaves that path (then there's no Pressure). Streets are tagged smooth, rough or dirt, and bottoming uses Gate 32.2's values. The AI follows the four route rules in 63.6 |

### 63.9 Idea man

| ID | Pitch | Loop change |
| --- | --- | --- |
| RI-061 | **Gantry to gantry.** Flash a racer as you pass under a section's overpass and hold Flash twice: it's a **section duel**, which ends at the next gantry. A crack ends it first; otherwise whoever is ahead at the gantry wins, and the time goes on the board if it beats one. | A short duel (12 to 70 s by section) that players can chain on the sections they know best. It ties RI-006's boards to duels: you can take a house time while beating its owner. |

RI-061 goes to critic session 12 with RI-060.

### 63.10 Critic pass

| # | Issue | Size | Fix |
| --- | --- | --- | --- |
| C-1 | RI-012 asks the player to lift, but Gate 5.3 drains Nerve for lifting in the open. Respecting the dead would cost Nerve. | **Large** | Fixed: the lift drain is waived within 150 m of a wheel, for both cars. It's the only change to Gate 5 (63.5) |
| C-2 | City duels with no finish point could run forever or far beyond EX-1. | **Large** | Fixed: a landmark finish point in a distance band for each tier (63.6, D-R213) |
| C-3 | Gate 61.5 lists off-ramps "for open-road duels", but Gate 5.7 calls taking an exit a bail. A Ring duel could slip into the city. | **Medium** | Fixed: on the Ring, an exit is a bail. Off-ramps serve city duels that start in the city (63.3) |
| C-4 | House times set by the top drivers are out of reach for most of the game. A board nobody can beat is dressing. | **Medium** | Fixed: two lines per board, with a street time for Tiers 1 to 3 (63.4) |
| C-5 | When the follower leaves the leader's path, "the gap along the leader's path" means nothing. | **Medium** | Fixed: the gap becomes road distance left, and no Pressure can be built off the leader's road (63.6) |
| C-6 | Memorial respect could be farmed by lifting past every wheel. | **Medium** | Fixed: once per wheel per night, and only with a Kuro-Kai driver present |
| C-7 | The house times need real lap physics to set. | Small | Ledger L-98: set house and street times from the physics build, checked at Gate 95 |
| C-9 | A grip-only bend rule assumed under 1.5 g, but the best aero builds hold about 3.5 g at 360 km/h. A hard 360 ceiling set by road shape would make the Ring slow for everyone. | **Medium** | Fixed: checked against carcalc.py's downforce model. D-R84 refined to 'held only on the straights' (D-R209), with 250 m bends every 1.2 km and a note in Gate 24 |
| C-8 | Sections, the bend rule, landmarks and road tags all wait on the map program. | Small | Stays in L-52 and L-65 (the specs are now written) |

**Verdict:** PASS after fixes C-1 to C-6 and C-9.

Progress: 63 of 100 | Ledger: 97 small issues (25 closed) | Next: Gate 64 The mountain road (touge).
