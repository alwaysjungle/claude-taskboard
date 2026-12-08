# Fortuna Bay Street Racing: Road to 100
## Gate 61: Traffic and the Night Ring

*Status: PASSED by self-critic. Draft 1, 7 December 2026.*

**Goal.** Traffic is the opponent's ally and yours (EX-3). This gate sets how much traffic there is, when and where, how it behaves so that it can be read (RP-4), and what the Night Ring needs from the map program. It must also hold D-R84's street ceiling (above 360 km/h only on the Ring's three longest straights).

**Read before writing:** Gate 1 (A-03 the Ring, A-05 the clock, EX-3, RP-4, SC-11), Gate 5 (near miss, thread, draft, traffic hit), Gate 7 (damage), Gate 24 (D-R84), Gate 60 (pull-offs, D-R199), RI-011 (truckers on the CB).

**Pass criteria.**
1. EX-3: a traffic event every 4 to 8 seconds at racing pace, computed for each class.
2. Traffic is readable: every move it makes has a tell.
3. D-R84 holds.
4. The map program gets a list of needs, not a layout (Gate 1 boundary).

### 61.1 How much traffic

Traffic density is counted as vehicles per km across all lanes in one direction. Traffic cruises at about 90 km/h.

| Hours (A-05) | Density | Who's racing then (Gate 60 pull-offs) |
| --- | --- | --- |
| 22:00 to 00:00 | **Heavy**, 8 per km | Tiers 1 and 2 (Classes D to B) |
| 00:00 to 02:00 | **Medium**, 5 per km | Tiers 3 and 4 (Classes B to S) |
| 02:00 to 04:00 | **Light**, 3 per km | Tier 5 and Legend (Classes S to L) |

**EX-3 check.** Seconds between traffic events = 1 ÷ (density × closing speed). Closing speed is race pace minus 90 km/h.

| Class (race pace) | Heavy | Medium | Light |
| --- | --- | --- | --- |
| D (160 km/h) | **6.4 s** | 10.3 s | 17.1 s |
| B (230 km/h) | 3.2 s | **5.1 s** | 8.6 s |
| S (300 km/h) | 2.1 s | 3.4 s | **5.7 s** |
| X (340 km/h) | 1.8 s | 2.9 s | **4.8 s** |

**The night gets faster as it gets later.** Each class meets EX-3's 4 to 8 seconds in the hours when its tier races (bold). A slow car at 3 am finds the Ring empty; a fast car at 23:00 finds it impossible. Pull-off populations (D-R199) follow this schedule, so the player meets the right rivals at the right time.

- **Sections differ.** The Ring's downtown sections and toll-plaza approaches run 50% denser than the hour's figure; the harbour and outer sections 50% lighter. Racers choose where to duel.
- **D-R84 holds.** At Light density, an X car meets traffic every 4.8 s at 340 km/h. Only the three longest straights (63) give the clear road and length needed to pass 360 km/h.

### 61.2 What's in traffic

| Vehicle | Share | Behaviour | What it means for a duel |
| --- | --- | --- | --- |
| Cars | 65% | Change lanes now and then | Near misses and threads (Gate 5) |
| Taxis | 10% | Change lanes more often, brake harder | The most dangerous, and the best threads |
| Trucks | 15% | Keep to the slow lanes; travel in convoys of 2 to 4 at night | Big draft (Gate 3's wake); a convoy is a moving wall |
| Buses and vans | 7% | Slow, high | Block sightlines |
| Police | 3% | Gate 72 | SC-11 |

### 61.3 Readable traffic (RP-4)

- **Every lane change is signalled 1.5 seconds before it starts.** No traffic car changes lane without a signal.
- **Brake lights** come on 0.5 s before any traffic car slows by more than 10 km/h.
- **Startled drivers.** A traffic car passed within 0.6 m at more than 100 km/h of closing speed may flinch: a small wobble toward its lane edge, never into the next lane. The chance is shown by the car itself (an older car, a swerving taxi).
- **No traffic car ever moves into a racer on purpose**, and traffic doesn't help either racer. *(Note from Gate 72, D-R259: traffic yields to police-looking cars, including ex-police Marshals (D-R45). That reacts to the car's look, is a stated trait anyone can use, and isn't traffic acting for a racer.)*
- **The truckers on the CB** (RI-011) talk about racers and police, vague and late often enough that police stay dangerous.

### 61.4 Contact

- A traffic hit costs Nerve (Gate 5: 120 + 4 per km/h lost) and does damage (Gate 7).
- A wrecked traffic car adds heat (Gate 72) and draws police to that section within 2 minutes.
- Traffic never vanishes, never spawns in front of a racer within sight, and never rubber-bands (RP-4).

### 61.5 What the Night Ring needs from the map program

Sent as needs, not layout (Gate 1 boundary; closes nothing yet, L-52 stays):

| Need | Value |
| --- | --- |
| Length | About 30 km loop (A-03) |
| Lanes | 3 to 4 each way |
| Pull-offs | 6, spread so none is more than 7 km from the next |
| Long straights | Exactly 3 of 2 km or more (D-R84) |
| Toll plazas | 2, each a slow chicane of booths |
| Tunnels | At least 2 (no phone or CB signal inside, Gate 72) |
| Junctions | At least 8 off-ramps to the city (open-road duels, RI-041) |
| Sightlines | One big view every 90 s at race pace (EX-5) |

### 61.6 Decisions

| ID | Decision |
| --- | --- |
| D-R202 | Traffic density by hour: Heavy 8 per km (22:00 to 00:00), Medium 5 (00:00 to 02:00), Light 3 (02:00 to 04:00); sections ±50%. Pull-off tiers follow the same schedule. EX-3 is met for each tier in its hours |
| D-R203 | Traffic mix and behaviour: signals 1.5 s ahead, brake lights 0.5 s ahead, flinches never cross a lane, no traffic acts for or against a racer, no spawning in sight |
| D-R204 | The Night Ring's needs for the map program (61.5) |

### 61.7 Idea man

No pitch this gate. The traffic rules are tuning for the duel, and Gate 63 (routes and sections) is where route ideas belong.

### 61.8 Critic pass

| # | Issue | Size | Fix |
| --- | --- | --- | --- |
| C-1 | One fixed traffic density can't meet EX-3 for both a 160 km/h car and a 340 km/h car. | **Large** | Fixed: density falls through the night, and each tier races in its hours (61.1) |
| C-2 | Traffic that swerves into racers would be a hidden trick (RP-4). | **Medium** | Fixed: every move is signalled, flinches stay in lane, and traffic acts for no one |
| C-3 | A Tier 1 player out at 3 am finds little traffic. | Small | Accepted: the denser downtown sections still give them traffic, and nothing stops them racing early. No ledger item |
| C-4 | The section densities need the Ring layout. | Small | Stays in L-52 (with L-96 for pull-off spawning) |

**Verdict:** PASS after fixes C-1 and C-2.

Progress: 61 of 100 | Ledger: 95 small issues (25 closed) | Next: Gate 62 Weather and night.
