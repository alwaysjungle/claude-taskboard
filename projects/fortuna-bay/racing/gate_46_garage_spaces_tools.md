# Fortuna Bay Street Racing: Road to 100
## Gate 46: Garage spaces and tools

*Status: PASSED by self-critic. Draft 1, 7 December 2026.*

**Goal.** Where the player keeps, builds and fixes cars: the four garage sizes from Gate 1's scope row, the three tool levels that every earlier gate points to (Gate 7 self-repair, Gate 20 kit building, Gate 26 self-install, Gate 41 self-pull), storage for a growing collection, and what a garage's location means.

**Pass criteria.**
1. Four sizes, with clear prices and a clear reason to move up.
2. Three tool levels that match every earlier reference: Basic fits Street and Sport parts and repairs to 70%, Full fits Race and repairs to 90%, Pro fits Pro and Prototype and repairs to 100%.
3. RP-9 holds: garage time is play, not admin, and it's under 60 seconds from the garage to a duel.
4. A garage is a place in the world with consequences (heat, rivals, travel), not just a menu.

### 46.1 The four sizes

| Size | Bays (working) | Storage (stored, not worked on) | Buy | Rent per game week | Comes with | Can add |
| --- | --- | --- | --- | --- | --- | --- |
| **Lock-up** (Small) | 1 | 0 | $25,000 | $300 | Basic tools | Full tools |
| **Shop** (Medium) | 2 | 2 | $150,000 | $1,500 | Basic tools, a two-post lift | Full or Pro tools, a paint booth (Gate 51) |
| **Workshop** (Large) | 4 | 6 | $600,000 | $6,000 | Full tools, a lift for each bay | Pro tools, a paint booth, a **dyno cell** (Gate 49) |
| **Crew garage** | 8 or more | 20 | $2,500,000 (Gate 9.5) | — | Pro tools, a dyno cell, a paint booth | Crew mechanics and members (Gate 57) |

- **The start.** Every Era 2 player starts with a rented Lock-up under the arches near Lucky Lot, with the first week paid (Assumption A-10, flagged for the Era 2 sandbox program).
- **Kit building** (Gate 20) needs a Shop or bigger.
- **Garages stack.** The player can own several in different districts. Each one is a place to start a night from.
- **The Long Shed.** Cheap storage for the collection: $100 a car per game week at a warehouse in the industrial corridor (MA-21). No work can be done there. It's 2 game hours to bring a car out. It's where the 500-car collection lives (Gate 9.5).

### 46.2 Tool levels

| Tools | Price | Fits yourself | Self-repair quality (Gate 7.4) | Other uses |
| --- | --- | --- | --- | --- |
| **Basic** | Included with every garage | Street and Sport parts | 70% | Self-pull at the Cathedral (Gate 41) |
| **Full** | $15,000 | Race parts, mail-order kits (Gate 20) | 90% | Engine refresh at home, swaps up to Race (Gate 30) |
| **Pro** | $80,000 | Pro and Prototype parts, Ishigami kits | 100% | Any swap, AWD conversion (Gate 31), rebuilding Tired parts (Gate 41 rebuilds at 20% of new instead of 25%) |

- **Self-install** saves the 15% fitting charge (Gate 26). It takes 10 game minutes for a Street part up to 2 game hours for a Pro engine part. The clock skips forward and nothing is ever a waiting screen (RP-9).
- **Borrowing a bay.** A crew contact or a store at Friend standing (Gate 40.4) lets you use their bay and tools for one install a game week, at 5% of the part's price. That's how the Gate 45 walkthrough fitted Race internals before owning Full tools.

### 46.3 Where a garage is

Every garage is a real address, and the address matters.

| Effect | How it works |
| --- | --- |
| **Starting a night** | You walk out to your car, start it and you're on the street (RP-9's under 60 seconds). Distance to the Night Ring or the mountain road is real driving, which is part of the night |
| **Heat** (Gate 72) | A garage in your name is where the police look when your heat is high. A car with a cert gap (Gate 22) parked there can be found in a raid. A garage rented under a front (Gate 22.5's laundering) is harder to find, and costs 30% more |
| **Districts** | Working proposals for the map program (L-83): Lock-ups in El Barrio and under the Ring's arches; Shops in the Docks and Little Okinawa; Workshops in the industrial corridor; a Crew garage anywhere the player's faction standing allows (Gate 79) |
| **Visitors** | At Known (Tier 3) and above, rivals know where your main garage is. Call-out flyers turn up under your wiper there (RP-6) |

### 46.4 Worked example: what the first 10 hours look like

| Hour | Garage | Tools | What it unlocks |
| --- | --- | --- | --- |
| 0 | The starting Lock-up (rent $300 a week) | Basic | Self-install of Street and Sport parts; 70% repairs |
| About 6 | Same | Buy Full tools ($15,000, about 2 hours at Tier 2; hour corrected at Gate 98, D-R377) | Race parts at home; the Gate 45 safe build without borrowing a bay |
| About 12 | Rent a Shop in the Docks ($1,500 a week) | Full | A second car to work on, kit building |
| Tier 4 | Buy a Workshop ($600,000, about 10 hours at Tier 4) | Pro | Pro parts, a dyno cell, any swap |

### 46.5 Decisions

| ID | Decision |
| --- | --- |
| D-R154 | Four garage sizes (Lock-up, Shop, Workshop, Crew garage) with the bays, storage, prices and fittings in 46.1. The Long Shed stores collection cars at $100 a week |
| D-R155 | Tool levels: Basic (included; Street and Sport; 70% repairs), Full ($15,000; Race; 90%), Pro ($80,000; Pro and Prototype; 100%) |
| D-R156 | A garage is an address: it's where nights start, it can be raided (a front costs 30% more and is harder to find), and rivals learn it at Tier 3 |
| D-R157 | Every player starts with a rented Lock-up, first week paid (Assumption A-10, for the Era 2 sandbox) |

### 46.6 Idea man

| ID | Idea | Loop change |
| --- | --- | --- |
| RI-050 | **The hidden garage.** A second garage that nobody connects to you: rented through a front, in a district where you have no heat. It's the only safe place to keep a car with a big cert gap or a hot part (Gate 42). It's found out if you're tailed home from a race (a cop or a rival follows you, and you can lose them on the way) or if a crew member who knows about it is turned. | Where you drive after a race becomes part of the night: lose your tail, or lead them to your best car. Illegal builds get a real place in the loop instead of just a fine. |

**Session 9 result: declined** (see racing_ideas.md, session 9).

### 46.7 Critic pass

| # | Issue | Size | Fix |
| --- | --- | --- | --- |
| C-1 | Self-install time could become waiting, against RP-9. | **Medium** | Fixed: the clock skips forward. Install time only matters when the night has started (it costs racing time, not real time) |
| C-2 | Without storage, the long-term goal of owning every car (Gate 9.5) needs dozens of Workshops. | **Medium** | Fixed: the Long Shed (46.1) |
| C-3 | Garage districts and the starting Lock-up are proposals the map and Era 2 sandbox own. | Small | Ledger L-83 |
| C-4 | Rent "per game week" needs the Era 2 clock's week length. | Small | Ledger L-84 (with A-05) |
| C-5 | While checking Gate 4's spec card for this phase, the critic found that Gate 44's ceilings contradicted Gate 4.2: kei cars could reach S, and flagship tuners couldn't reach L. | **Medium** | Fixed in Gate 44 (its C-7, D-R148 and D-R149 corrected; tools/ceilings.py and trims.csv rebuilt) |

**Verdict:** PASS after fixes C-1, C-2 and C-5.

Progress: 46 of 100 | Ledger: 84 small issues (21 closed) | Next: Gate 47 The garage menu and install flow.
