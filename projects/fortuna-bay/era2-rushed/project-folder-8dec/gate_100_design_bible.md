# Gate 100: The design bible

*Status: PASSED by self-critic. Draft 1, 7 December 2026. This is the front door to the whole design: one page per system with its key numbers, and a pointer to the gate that owns the detail.*

**Goal.** Bind the 99 gates into one design a team can build from: what the game is, the rules that matter most, where every detail lives, how to rerun the numbers, and who owns what is still outside racing.

**Pass criteria.**
1. Every system has its owning gate and its key numbers here, and no number here differs from its gate.
2. The pillars, the excitement contract and the director's scope (SC-1 to SC-14) are each traced to where they're met.
3. Every tool reruns from one command, and the hand-off list is complete.

---

## 1. The game in one paragraph

Era 2 of Fortuna Bay at night. You drive any car you own onto the Night Ring, flash a stranger, and race them for money, Rep and sometimes their car. The duel is a fight of **Nerve**, not laps: lead, thread traffic and hold your line, and the rival's bar drains until they crack in their own way. Win and you climb from **Nobody** to **Legend** through the city's real gangs, whose parties are the official Fortuna Bay competition; above the great houses, a few very strange tourists race for fun, and on the late Ring, the Last Toll. Every part you buy changes the car's physics, every scrape stays until you pay for it, the police can end any race, and what you stake you can lose for keeps.

## 2. Pillars and promises

| Pillar | Promise | Met in |
| --- | --- | --- |
| RP-1 The duel is the heart | Every system feeds the duel | 5, 59, 96 |
| RP-2 Three inputs, a lifetime to master | Minute one is steer, throttle, brake | 6, 60, 98 |
| RP-3 Gear decides who can compete, skill who wins | Top decile beats median >80% giving away 25 SI (model: 93%) | 4, 96 |
| RP-4 Fair and readable | No rubber band, no catch-up, no glowing lines; Pressure is earned | 5, 72, 87 |
| RP-5 Every car is a character | 500 cars, 60 makers, a flaw and a sound each | 11 to 25, 56 |
| RP-6 Found, not marked | Rumours, plates, sounds; nothing on the map | 8.6, 60 |
| RP-7 For keeps | Slips, the Blacklist, Trophy Lots, engine risk | 43, 69, 70 |
| RP-8 Competing for something | Crowds, the Wall, magazines, titles | 73, 86, 91, 92 |
| RP-9 The night is an escape | No chores: fuel is garage stock, never a stop | 29, 46 |
| RP-10 Two registers, one voice | The great houses straight, the circus roasted for behaviour | 77 to 87 |

**Excitement contract (EX-1 to EX-12, Gate 1).** Checked in Gate 96 (duel length after D-R362 and D-R363: medians 50 to 70 s at Tiers 1 to 3, 90 to 99 s at Tiers 4, 5 and bosses), Gate 75 (formats) and Gate 98 (discovery, garage payoff and aura inside ten hours). EX-3 in the city for fast cars is handed to the build team (L-115).

**The director's scope.** SC-1 to SC-7 (physics per upgrade, kits, every upgrade, paint/tyres/rims, the garage menu, used cars, used parts): Gates 21, 26 to 58. SC-8 to SC-11 (a racer's life, permanent damage, illegality, cops mid-race): Gates 7, 60, 72. SC-12 (parties): 60, 89, 97.7. SC-13 (the competition against the real gangs): 74, 76 to 88. SC-14 (the alien tourists): 74, 86.

**Hard limits.** No harm to minors; everyone at a race, meet or party is an adult and reads as one (D-R374); Troop 66 never races. No real makers' names, badges or 1:1 design marks (D-R37, D-R370).

## 3. The systems

| System | Key numbers | Gates |
| --- | --- | --- |
| **Cars** | 500 (440 buyable, 40 rare or hidden, 20 one-offs) from 60 makers; every car based on a real one (team-only column), none named or badged as it; 133 trims | 2, 11 to 25, 44 |
| **Stats and SI** | Six bars from carcalc physics; Street Index rates a car; classes D to L; the SI gap is worth 0.08 × gap + 0.0002 × gap² s per 5 km | 3, 4, 96 |
| **Matching** | 0 to 10 SI coin toss; 11 to 25 comparable kit; over 100 gear decides; slips inside ±50 SI, slip plus 51 to 100 | 4, 69 |
| **Nerve** | Player always 1,000; rivals 700 to 1,800; Leading drain by time gap (0.25 / 1.25 / 3.75 / 7.5 s: 0, 6, 12, 20, 32 a second), ×0.6 when both are Tier 4+; overtake 60; near miss 20; thread 45; Pressure ×1.6 for 8 s; long haul after 4 or 6 min; 8 crack types | 5, 96 |
| **Damage** | Permanent until repaired; affects physics; car left on the road impounded after 2 game hours | 7 |
| **Progression** | Nobody 0 / Regular 1,000 / Known 4,000 / Feared 10,000 / Name on the Wall 25,000 / Legend 60,000 Rep; model hours 4.6, 13.8, 25.9, 44.1, 73.6 | 8, 96, 98 |
| **Money** | Typical stakes $1k / $4k / $14k / $45k / $140k / $500k; crowd pot +40 to 64%; 65% kept after costs; dirty and clean cash; anti-farming rules | 9, 22 |
| **Parts** | 5 tiers (Street to Prototype), price = tier base × category weight × class factor; 40 parts brands; 6 stores; used and salvage market; black market; 30 prototypes; failures with lift-to-save tells | 26 to 45 |
| **Garage** | Lock-up, Shop, Workshop, crew garage; Basic, Full, Pro tools; menu with before-and-after; tuning; dyno; the Strip; paint, wraps, 18 kit styles from 12 makers, 140 rims, lights, interiors; 218 engine voices | 46 to 58 |
| **Formats** | Ring duels (12 sections), touge, sprints, the Long Road, circuits and drift, team battles, slips, drag and roll, secret and dark races, the official competition (3 stages) | 59 to 75 |
| **Police and heat** | 0 to 100: Cold, Warm, Hot, Wanted, Burning (Era 2 takes over at 80); logged +10, fleeing +20; −10 a night off, −2 a racing night; notice 4% lifting past a seen patrol, 30% blasting past; a stop ends a duel with no result | 72, 96 |
| **Rivals** | 300: T1 51, T2 50, T3 67, T4 77, T5 48, 6 tourists, the Last Toll; the real gangs by tier; 13 freelancers; 20 aces; title races; barks; RI-055 fame | 76 to 88 |
| **Culture** | Parties and meets, side bets priced by SI gap (no book over 50), FBMSA licences and Bayside Raceway (×0.5 Rep, clean money), Pull-Off, Street Value, Bay Herald, KBAY, the Wall, the Book, trophies | 89 to 92, 96 |
| **Seasons and multiplayer** | 7-game-week seasons (A-13: about 39 h of play); legend circuit; Club escrow for stakes; crews are friends, not factions | 93, 94 |
| **First ten hours** | Minute one is a duel against a Nerve 700 rival; Tier 2 at about 4.6 h; one system at a time after hour one | 98 |

## 4. The 24 adopted ideas

RI-001 Plate talk · RI-005 Midnight mechanic · RI-006 Times under the overpass · RI-010 His mother's car · RI-011 Truckers on the CB · RI-012 Wheels with flowers · RI-017 Audible crack tells · RI-020 Monthly concours · RI-023 Rivals hunt the same finds · RI-024 Engine stamps and forgers · RI-028 Your old cars come back · RI-029 The want list · RI-031 The bent inspector · RI-032 House colours · RI-034 Read the build at the party · RI-037 Boost controller · RI-039 Engine provenance · RI-040 Gearing for the venue · RI-041 Pick the road · RI-044 Sponsor poaching · RI-047 Strip the slip · RI-055 They know the colour (the director's adoption) · RI-058 The leader lights the road · RI-060 The rain list. Declined ideas and their return conditions stay in racing_ideas.md; check them before adding any new quirk.

## 5. Files and tools

| What | Where |
| --- | --- |
| The 100 gates | `racing/gate_01_*.md` to `gate_100_design_bible.md` |
| Decisions (391) and the ledger (135 items: 76 closed, 59 handed off, 0 open) | `racing/racing_ledger_and_decisions.md`, rebuilt by `tools/ledger.py` |
| Ideas | `racing/racing_ideas.md` |
| The roster | `racing/roster_cars.csv` (from `tools/data/g11.py` to `g20.py` via `tools/assemble.py`) |
| Car physics | `tools/carcalc.py`; parts `tools/build.py`; market `tools/market.py`; risk `tools/risk.py`; ceilings `tools/ceilings.py`; kits `tools/kits.py` |
| Rivals | `tools/rival_roster.py` → `tools/data/rivals.csv` (seed 87) |
| Prototypes and the item database | `tools/prototypes.py`, `tools/item_db.py` → `tools/data/item_db.json` |
| Balance model | `tools/balance_sim.py all` (duel, progression, side bets, heat, parts value) |

Run every tool with `python3 -I` from `racing/tools`.

## 6. What is outside racing (D-R386)

59 items are with their owners, each with a default that stands until they rule (Gate 99.2): the build team 12 (with Gate 96's four), the map program 17, the Era 2 world and sandbox programs 12, the gang system 4, the story program 4, legal 10. Fourteen working assumptions (A-01 to A-14, Gate 1) go with them.

**The director's three calls** were made in run mode on 8 December (Gate 99.6, D-R389 to D-R391, each vetoable): Atelier Veloce keeps its name with a fallback; the tone rules approve bark lines, with only the extremist teams' lines and lines near a hard limit read by the director; the three extremist teams race as satire with no real symbols. The story program holds Lev Volkov's seat (L-119), Kanzaki's (L-120) and the Peninsula Club's role (L-121).

## 7. Changes made at this gate

None to rules. This gate checked the numbers above against their gates and found one stale value, fixed before passing (C-1 below).

## 8. Decisions

| ID | Decision |
| --- | --- |
| D-R387 | This bible is the entry point to the racing design; where it and a gate differ, the gate wins and the bible is corrected |
| D-R388 | The Road to 100 closes at 388 decisions, 24 adopted ideas and a ledger with nothing open; new work starts from D-R392 and L-137 |

## 9. Critic pass

| ID | Issue | Severity | Fix |
| --- | --- | --- | --- |
| C-1 | The first draft quoted Gate 5's Leading bands in metres, not the time gaps Gate 96 set. | **Medium** | Fixed: section 3 quotes the time gaps and the Tier 4 multiplier |
| C-2 | A bible that restates numbers can drift from the gates. | **Medium** | Fixed: D-R387 makes the gates win, and every row names its gate |
| C-3 | The build team receives 12 items and two model files but no single brief. | Small | Accepted: Gates 96 and 97 are their briefs; section 5 lists the tools |

**Verdict: PASSED.** The Road to 100 is complete.

Progress: 100 of 100 | Ledger: 135 small issues (76 closed, 59 handed off, 0 open) | Next: none. The design is ready for the build team and the owners in section 6.
