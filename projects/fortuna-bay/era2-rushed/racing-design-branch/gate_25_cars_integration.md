# Fortuna Bay Street Racing: Road to 100
## Gate 25: Cars integration check (Phase 2 close)

*Status: PASSED by self-critic. Draft 1, 7 December 2026.*

**Goal.** Close Phase 2 (Gates 11 to 25). This gate traces every car-phase commitment to where it is met, checks that the numbers agree across gates, walks the player's first car purchase through to the first party, and fixes the gate map for Gates 26 to 100, so forward references stop drifting.

**Pass criteria.**
1. Gate 1.4's car rows and SC-1 to SC-13 are each either met or handed to a named gate.
2. Numbers agree across Gates 3, 4, 7, 8, 9 and 21 to 24.
3. The walkthrough runs with no marker, menu race, rubber band or route line.
4. Every forward reference from Gates 1 to 24 lands on a gate whose title owns it.

### 25.1 Phase 2 deliverables

| Gate 1.4 row | Target | Delivered | Where |
| --- | --- | --- | --- |
| Makers | 60 | 60 (M-01 to M-60) plus the one-off builders' row | Gates 2, 11 to 20 |
| Cars | 500: 440 buyable, 40 rare or hidden, 20 one-offs | 500: 440, 40, 20 (script-checked) | Gates 11 to 20, 23 |
| Real-world basis | Every car | Every car has a team-only design reference; no real names or badges, and no 1:1 design marks (D-R37, D-R51) | Gates 11 to 20 |
| Car variants (trims) | About 150 | **Not yet** | Ledger L-50: a trims appendix at Gate 44 (trims are mostly factory part sets, which the parts gates define) |
| Buying and the used market | SC-6 | 60 to 90 live listings, 7 seller types, auctions, selling | Gate 21 |
| Papers and certification | SC-10 (part) | Title, cert, cert gap, ghost cars, fraud record | Gate 22 |
| Balance | No clones, no duel-breakers | 1 clone fixed, 4 ledger items closed | Gate 24 |

### 25.2 Scope commitments traced

| # | Status after Phase 2 | Next owner |
| --- | --- | --- |
| SC-1 Physics after every upgrade | Stock physics profile done for all 500 cars (`carcalc.py`) | 26 to 37, 44, 48 to 50 |
| SC-2 Body kits | — | 53 |
| SC-3 Everything upgradeable | — | 26 to 45 |
| SC-4 Paint, tyres, rims | — | 36, 37, 51, 52 |
| SC-5 Garage menu | The cert gap and the running cost per night are added to the before-you-buy line (Gate 22, D-R85) | 47 |
| SC-6 Used car market | **Met** | 41 (parts side), 70 (Trophy Lots) |
| SC-7 Used parts market | Used-parts value shares set (D-R73) | 41 |
| SC-8 Street racer's life | Finance and debt, ghost cars, the double life of the papers system | 60, 89 |
| SC-9 Permanent damage | Damage carries into used value and inspections (Gate 21) | 43, 47 |
| SC-10 Illegal | Cert gap, impound and fraud done | 60, 72 |
| SC-11 Cops mid-race | — | 61, 72, 89 |
| SC-12 Street parties | Scoped (D-R76) | 60, 89 |
| SC-13 Real gangs as the competition | Scoped, with 300 rivals allocated (D-R81) | 74, 76 to 88 |

### 25.3 Numbers that must agree

| Check | Result |
| --- | --- |
| Gate 9 used prices of 40 to 85% of new, against Gate 21's formula | 47 to 85% for running 2018-on cars. **Agrees.** |
| Gate 8 Lucky Lot $4,000 to $11,000, against Gate 21 | Changed to $3,800 to $9,600 (D-R75); Gate 8 has been updated. **Agrees.** |
| Gate 4 bully tax and Gate 24's duel matching | D sub-bands added (D-R86); otherwise unchanged. **Agrees.** |
| Gate 3 speed bar (400 km/h cap), against Gate 24's street ceiling | **Agrees** (D-R84). |
| Gate 7 repair costs by class, against Gate 24's bargain rule | **Agrees** (D-R85). |
| Gate 9.1 clean and dirty flows, against Gates 21 and 22 | Showrooms, CPO, the cert office, customs, the collector house and the impound auction take clean cash; lots, crews, private buyers and the black market take dirty. **Agrees.** |
| Gate 9.2 racing income (Tier 3 $23,500 per hour), against Gate 21 flipping ($6,000 to $9,000 per hour) | Flipping is about a third of racing income (D-R70). **Agrees.** |
| Gate 20 D-R63 crate robbery, against RI-026 (declined) | Amended by D-R74; Gate 20 has been updated. **Agrees.** |
| Gate 19's toll-collector find source, against RI-002 (declined) | Replaced by the old-timers (RI-005). **Fixed in this gate.** |

### 25.4 Walkthrough: the first car to the first party

1. After a few nights of Tier 1 duels (about $2,900 net per hour, Gate 9.2), the player has about $7,000 dirty. A loser mentions Lucky Lot (Gate 10.4).
2. At the lot under the Ring there are six starters. The Komaru Sumo is $6,800, Worn, 160,000 km. The owner's patter gives its running cost per night (D-R85). On the free test drive the clutch slips in third, which uncovers a hidden fact (Gate 21.4).
3. The player names the clutch (about $400 to fix at Class D rates) and offers $5,800. The lot's floor of $6,200, cut by the named fault, is $5,800, so the offer is accepted. The cash is dirty and the lot asks no questions.
4. The car has a clean title and a stock cert, so its cert gap is 0 (Gate 22.1). The title is in the player's name, so any heat from tonight lands on them (Gate 22.4).
5. A week later the player fits a Sport turbo. The garage shows the stat change and the cert gap (0, because Sport tier is certifiable). The player presses Certify, and the inspection is booked for the next morning (Gate 22.2).
6. A flyer under a wiper names a car park in El Barrio for Saturday night. It's the play-in party of the official competition, hosted by 2 Fast 2 Familia (SC-12, SC-13). The player pops the hood. The crowd reads the build, a Familia racer in the same class calls them out, and the crowd pot is on (Gate 9.2).

No step needed a marker, a menu race, a tutorial box, a rubber band or a route line. **Passes.**

### 25.5 The gate map, Gates 26 to 100 (D-R87)

These titles fit every forward reference made in Gates 1 to 24 (checked by script). Later gates may refine a title, but not move its subject.

| Gates | Titles |
| --- | --- |
| Parts, 26 to 45 | 26 Parts model, tiers and SKUs · 27 Engine internals · 28 Induction: turbos and superchargers · 29 Boost, fuel and the knock warning · 30 Engine and motor swaps · 31 Drivetrain: clutch, gearbox, differential · 32 Suspension and off-road · 33 Brakes · 34 Weight and chassis · 35 Electronics: ECU, limiters, hybrid · 36 Tyres · 37 Rims · 38 Sponsor stickers · 39 Parts brands · 40 The six stores · 41 Used and salvage parts market · 42 Black market and prototype sources · 43 Engine risk and failures · 44 Build ceilings, max SI and trims · 45 Parts integration check |
| Garage, 46 to 58 | 46 Garage spaces and tools · 47 The garage menu and install flow · 48 Tuning settings · 49 The dyno · 50 The test track and lane-change test · 51 Paint and finishes · 52 Wraps and the livery editor · 53 Body kits · 54 Lights, underglow and tint · 55 Interiors · 56 Sound · 57 Crew garages · 58 Garage integration check |
| Racing, 59 to 75 | 59 The race format framework · 60 Finding and starting races (flashing, call-outs, party entry) · 61 Traffic and the Night Ring · 62 Weather and night · 63 Night Ring routes and sections · 64 The mountain road (touge) · 65 Sprints and point-to-point · 66 Top-speed runs · 67 Circuits, set pieces and drift battles · 68 Team battles between factions · 69 Pink slips · 70 The Welcher Blacklist and Trophy Lots · 71 Drag and roll racing · 72 Police, heat, raids and impound · 73 Secret and dark races, and the crowd · 74 **The official Fortuna Bay competition** (SC-13: seasons, seeding, hosts, the Peninsula Club) · 75 Racing integration check |
| Rivals, 76 to 88 | 76 The rival framework and faction allocation · 77 The low-tier street circus teams · 78 The highway gangs · 79 Faction standing and racing turf · 80 The mid-tier teams · 81 Wildcards: the G-Mafia and the Sneakerheads · 82 Great houses I: Castellano, Volkov, Red Lotus · 83 Great houses II: the Kuro-Kai and the pass crews · 84 Great houses III: the Sovereign Crown and the Eclipse · 85 Freelance wheelmen · 86 Aces, bosses, the alien tourists (SC-14) and the legend · 87 Rival AI, names and barks · 88 Rivals integration check |
| Culture, 89 to 94 | 89 Street parties and meets (SC-12) · 90 Sanctioned events, licences and sponsors · 91 Media, magazines and the price guide · 92 Leaderboards and collecting · 93 Live seasons · 94 Multiplayer racing |
| Lock, 95 to 100 | 95 Item database · 96 Balance simulation · 97 Art and audio briefs · 98 The first ten hours · 99 Ledger clear · 100 Design bible |

**Changes from Gate 1.4.** Race formats now run 59 to 75 (not 72), because the official competition (SC-13) needs its own gate, 74. The racing integration check moves to 75. Gate 1.4's other ranges are unchanged. One stray reference was corrected (Gate 24 had sent drag cars to Gate 68; it's 71).

### 25.6 Ideas standing after Phase 2

14 adopted ideas: RI-001, 005, 006, 010, 011, 012, 017, 020, 023, 024 (sessions 1 and 2), and RI-028, 029, 031, 032 (session 3). The details are in [racing_ideas.md](racing_ideas.md). Each binds the gates listed with it.

### 25.7 Decisions

| ID | Decision |
| --- | --- |
| D-R87 | Gate map for 26 to 100 as in 25.5. Formats run 59 to 75, and Gate 74 is the official competition. |

---

### 25.8 Critic pass

| # | Issue | Size | Fix |
| --- | --- | --- | --- |
| C-1 | Gate 19 still sent players to the toll collector, an idea declined in session 2. | **Medium** | Fixed (25.3). |
| C-2 | Forward references had drifted: Gate 68 was used for both team battles and drag racing. | **Medium** | Fixed: the gate map (D-R87) and the correction to Gate 24. |
| C-3 | SC-13 had no gate of its own; a competition structure spread over Gates 60, 89 and 76 would get lost. | **Medium** | Fixed: Gate 74. |
| C-4 | The trims count (about 150) from Gate 1.4 is not delivered in Phase 2. | Small | Ledger L-50, moved to Gate 44 |
| C-5 | The ledger and decisions file hasn't been rebuilt since Gate 10. | Small | Rebuilt alongside this gate (see the file) |

**Verdict:** PASS after fixes C-1 to C-3. **Phase 2 (cars) is complete.**

Progress: 25 of 100 | Ledger: 52 small issues (7 closed, 45 open) | Next: Gate 26 Parts model, tiers and SKUs.
