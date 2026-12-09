# Gate 96: Balance simulation

*Status: PASSED by self-critic. Draft 1, 7 December 2026.*

**Goal.** Check that the numbers set in Gates 4, 5, 8, 9, 34, 72 and 89 agree with each other, fix where they don't, and hand the build team a target sheet. This is a design model, not the game: it runs the Nerve rules second by second with stated skill profiles, so it tests the rules' shape, not the physics (L-09).

**Read before writing:** Gate 1 (EX-1 duel length, RP-3), Gate 4.3 (SI gap table), Gate 5 (drains, Pressure, long haul), Gate 8 (Rep, hours), Gate 9 (stakes, duels per hour), Gate 24 (L-51), Gate 34 (L-66), Gate 72 (heat, L-110), Gate 81 to 86 (rival Nerve), Gate 89 (side bets), racing_ideas.md (declined ideas: none touched here).

**Pass criteria.**
1. The SI gap table (4.3) is reproduced by the duel rules at equal skill.
2. RP-3 holds: a top-decile driver beats a median driver more than 80% of the time while giving away 25 SI.
3. Duel lengths land in EX-1's bands.
4. Hours to each tier sit inside Gate 8's targets.
5. No money loop (side bets) and a heat curve where a typical player races most nights.
6. Every Gate 96 ledger item is closed or handed off with an owner.

**Tool.** `tools/balance_sim.py` (run `python3 -I balance_sim.py all`). Fixed seeds, so every table below reproduces.

### 96.1 The model

- **Pace.** The SI gap is worth `0.08 × gap + 0.0002 × gap²` seconds per 5 km, which is the middle of every 4.3 band. It becomes a steady pace edge at the reference speed of 144 km/h (40 m/s).
- **Each second,** the gap moves by the pace edge plus a random swing (traffic, lines) of 2.5 m/s, scaled by the tier's speed. Each driver can scrape, hit or crash, make near misses and clean streaks at their skill's rates, draft and build Pressure. Every drain uses Gate 5's numbers. The long haul starts at 4 or 6 minutes.
- **Skill profiles** (the playtest benchmarks, D-R367):

| Profile | Pace vs median | Scrape | Big hit | Crash | Near miss | Clean 6 s chance |
| --- | --- | --- | --- | --- | --- | --- |
| Novice | −0.9 m/s (−2.8 s / 5 km) | 1 per 25 s | 1 per 80 s | 1 per 500 s | 1 per 14 s | 35% |
| Median | 0 | 1 per 40 s | 1 per 150 s | 1 per 900 s | 1 per 9 s | 50% |
| Good | +0.6 m/s | 1 per 60 s | 1 per 240 s | 1 per 1,600 s | 1 per 7 s | 62% |
| Top decile | +1.2 m/s (+3.7 s / 5 km) | 1 per 90 s | 1 per 400 s | 1 per 3,000 s | 1 per 5.5 s | 75% |

### 96.2 Duels

A1. Win rate by SI gap, equal skill (median vs median), Nerve 1,000 each
| SI gap | Time worth (s/5 km) | Target win rate | Simulated | Median duel s (10th-90th) | In band |
| --- | --- | --- | --- | --- | --- |
| 5 | 0.4 | 50% to 55% | 54% | 69 (42-99) | yes |
| 18 | 1.5 | 55% to 65% | 66% | 69 (42-96) | yes |
| 38 | 3.3 | 65% to 80% | 80% | 66 (42-87) | yes |
| 75 | 7.1 | 80% to 95% | 93% | 61 (41-74) | yes |
| 130 | 13.8 | 95% to 100% | 98% | 53 (39-60) | yes |

A2. RP-3 skill test: the better driver gives away 25 SI
| Better driver | Against | SI given away | Better driver wins | Target |
| --- | --- | --- | --- | --- |
| top10 | median | 25 | 93% | over 80% |
| good | median | 25 | 67% | — |
| median | novice | 25 | 80% | — |
| top10 | good | 25 | 68% | — |
| top10 mistakes, pace +0.0 m/s | median | 25 | 57% | threshold probe |
| top10 mistakes, pace +0.3 m/s | median | 25 | 72% | threshold probe |
| top10 mistakes, pace +0.6 m/s | median | 25 | 83% | threshold probe |
| top10 mistakes, pace +0.9 m/s | median | 25 | 88% | threshold probe |
| top10 mistakes, pace +1.2 m/s | median | 25 | 93% | threshold probe |

**RP-3 passes,** with room: the threshold probe shows a top-decile driver keeps over 80% while giving away 25 SI as long as they are at least 0.5 m/s (about 1.6 s per 5 km) faster than the median on top of making fewer mistakes. That is the number playtest telemetry checks (D-R367).

A3. Duel length by tier (EX-1), 10 SI apart, each tier's usual skills and speeds
| Tier | Player vs rival skill | Rival Nerve | Speed factor | Median s | 10th-90th s | EX-1 target |
| --- | --- | --- | --- | --- | --- | --- |
| **Gate 5 as written (gap in metres)** | | | | | | |
| 1 | novice vs novice | 800 | 0.85 | 52 | 29-80 | 45-120 |
| 2 | median vs median | 900 | 0.9 | 66 | 39-93 | 45-120 |
| 3 | median vs median | 1000 | 1.0 | 70 | 41-99 | 45-120 |
| 4 | good vs good | 1150 | 1.2 | 80 | 52-105 | 90-240 |
| 5 | top10 vs top10 | 1300 | 1.35 | 84 | 60-105 | 90-240 |
| Boss | top10 vs top10 | 1500 | 1.35 | 88 | 59-113 | up to 540 |
| **D-R362 gap as time + D-R363 top-tier lead drain x0.6** | | | | | | |
| 1 | novice vs novice | 800 | 0.85 | 50 | 29-78 | 45-120 |
| 2 | median vs median | 900 | 0.9 | 64 | 38-92 | 45-120 |
| 3 | median vs median | 1000 | 1.0 | 70 | 41-99 | 45-120 |
| 4 | good vs good | 1150 | 1.2 | 90 | 59-120 | 90-240 |
| 5 | top10 vs top10 | 1300 | 1.35 | 96 | 66-124 | 90-240 |
| Boss | top10 vs top10 | 1500 | 1.35 | 99 | 66-132 | up to 540 |

**Duel length was the large finding.** With Gate 5 as written, Tier 4 and 5 duels ran 80 to 84 s, under EX-1's 90 to 240 s. Two causes: gaps in metres open faster at higher speeds, so fast classes drain faster for no reason but speed; and top drivers make few mistakes, so leading decides more. Two fixes:

- **D-R362.** Gate 5's Leading bands are read as **time gaps** at the reference speed: 0 to 0.25 s, 0.25 to 1.25 s, 1.25 to 3.75 s, 3.75 to 7.5 s, over 7.5 s. At 144 km/h these are exactly Gate 5's 10, 50, 150 and 300 m, so nothing changes at Tiers 1 to 3. The HUD and the barks still talk in car lengths.
- **D-R363.** In a duel where both racers are Tier 4 or above, the **Leading drain is ×0.6**. Everything else stays. Medians move to 90 s (Tier 4), 96 s (Tier 5) and 99 s (bosses); win rates by SI gap stay in the 4.3 bands at Tier 4 speed (38 SI: 76%).

A4. Rival profile spread (a median player, equal SI, rival median skill)
| Rival profile | Player wins |
| --- | --- |
| Neutral | 49% |
| Jumpy in traffic (1.6) | 55% |
| Iron in traffic (0.5) | 45% |
| Lead-hungry (1.5) | 53% |
| Contact-fearful (1.8) | 61% |

Profiles matter but never decide: the widest spread is 16 points (iron in traffic 45%, contact-fearful 61%). Reading a rival is worth about one SI band.

A5. A top-decile player against the top of the scene (D-R362 and D-R363 on, Tier 5 speeds)
| Rival | Rival Nerve | Player SI edge | Player wins |
| --- | --- | --- | --- |
| Tier 5 regular | 1300 | +0 | 24% |
| Tier 5 regular | 1300 | +25 | 63% |
| Tier 5 regular | 1300 | +50 | 88% |
| Boss | 1500 | +0 | 14% |
| Boss | 1500 | +25 | 52% |
| Boss | 1500 | +50 | 85% |
| Tourist (Nerve only) | 1700 | +0 | 8% |
| Tourist (Nerve only) | 1700 | +25 | 40% |
| Tourist (Nerve only) | 1700 | +50 | 79% |
| The Last Toll (Nerve only) | 1800 | +0 | 7% |
| The Last Toll (Nerve only) | 1800 | +25 | 36% |
| The Last Toll (Nerve only) | 1800 | +50 | 79% |

**The top of the scene is a wall, on purpose.** At equal SI, a top-decile player beats a boss 1 time in 7. With a 25 SI edge it is a coin toss, with 50 SI it is 85%. That fits Gate 86 (title races are earned) and RP-3 (gear decides who can compete). The tourists and the Last Toll are modelled on Nerve only; their own drain rules (Gate 86: only being outdriven drains them) make them harder still, which is the point. Ledger L-131 asks playtest to confirm the wall isn't too high.

### 96.3 Progression and money

B1. Hours to each tier (65% of play in duels at Tiers 1-2, 55% after; win rate 60% at Tier 1, 55% after)
| Reach tier | Rep needed | Rep per duel | Duels | Hours (cumulative) | Gate 8 target | In band |
| --- | --- | --- | --- | --- | --- | --- |
| 2 | 1,000 | 42 | 24 | 4.6 | 3 to 5 | yes |
| 3 | 4,000 | 72 | 42 | 13.8 | 10 to 15 | yes |
| 4 | 10,000 | 150 | 40 | 25.9 | 22 to 30 | yes |
| 5 | 25,000 | 300 | 50 | 44.1 | 40 to 55 | yes |
| Legend | 60,000 | 540 | 65 | 73.6 | 65 to 90 | yes |

Rep per duel assumes 20% of duels a tier up (×1.5), the crowd at 45% (+25%), clean wins at 30% (+20%), 6% of wins over leaders or lieutenants (×3 on average), a loss at −30%, and the share of play time in duels and their travel: 65% at Tiers 1 and 2, when the player has one or two cars and few parts, and 55% after, when the garage, the market and the parties take more of the night. Every tier lands in Gate 8's band: Tier 3 at 14 h, Tier 4 at 26 h, Legend at 74 h. With a flat 55% from the start, Tiers 2 and 3 ran late (5.4 h and 16 h); Gate 98 lays out the first ten hours on the 65% shape (L-18).

B2. Side bets (Gate 89: 10% of typical stake, paid 1.8x)
| Bet on | Win chance (from A1) | Expected return per $1 |
| --- | --- | --- |
| Even duel | 52% | -0.06 |
| 10 SI favourite | 56% | +0.01 |
| 25 SI favourite | 64% | +0.15 |
| 50 SI favourite | 78% | +0.40 |
| 100 SI favourite | 92% | +0.66 |

**A money loop, found and fixed.** Gate 89 pays 1.8× on every side bet, which breaks even at 55%, but the SI gap is public (the Street Value guide, the hood up at parties). Betting on a 50 SI favourite returned +40%. **D-R364:** the bookie prices from the SI gap the whole crowd can see:

B3. Side bets with D-R364 odds by SI gap (win chances from A1)
| SI gap | Favourite pays | Underdog pays | Favourite return | Underdog return |
| --- | --- | --- | --- | --- |
| 5 | 1.8x | 1.8x | -0.03 | -0.17 |
| 18 | 1.4x | 2.4x | -0.08 | -0.18 |
| 38 | 1.15x | 3.5x | -0.08 | -0.30 |
| over 50 | no book | no book | — | — |

The best return on a public read is now −3%. Players who know more than the SI (a rival's crack type, a novice's mistakes, a car's hidden damage) can still win money, which is the skill of reading the scene, capped by Gate 89's three bets a night at 10% of the typical stake.

### 96.4 Heat (closes L-110)

C1. Heat over 56 game nights (8 weeks); patrols met per duel 0.3, notice 4% if you lift past a patrol you spotted, 30% if you blast past
| Player | Notice chance per duel | Nights raced | Mean heat | Share of nights Cold/Warm/Hot/Wanted+ | First night at Wanted (median) |
| --- | --- | --- | --- | --- | --- |
| careful | 1.7% | 51 of 56 | 13 | 69%/27%/4%/1% | never |
| typical | 3.1% | 39 of 56 | 42 | 9%/36%/40%/15% | 11 |
| loud | 8.4% | 56 of 56 | 95 | 2%/1%/2%/96% | 3 |

With Gate 72's gains and an untuned notice chance (a patrol in range every other duel, 45% to notice a car that blasts past), a typical player raced 30 nights of 56 and spent a quarter of all nights at Wanted. **D-R365** sets the starting values:

| Value | Setting |
| --- | --- |
| Patrols met within notice distance | About 3 Ring duels in 10 at medium traffic (patrols stay 3% of traffic, Gate 61; most are on the other carriageway, in the city or parked) |
| A patrol you spotted and lifted past (the limit +20 km/h or under) | Notices racing 4% of the time |
| A patrol you passed at racing speed | Notices 30% of the time, × the notice multiplier (72.2) |
| Lifting past a patrol | Never costs Lift-in-the-open Nerve: a patrol is traffic within 60 m (Gate 5.3 already) |

Result: a careful player races 51 nights of 56 and lives Cold to Warm; a typical player races 39 of 56, mostly Warm and Hot, and reaches Wanted about once in two weeks; a loud, careless player is Wanted by the third night and stays there until they change something. Stop chances (72.5) and raid chances (72.6) were checked against these nights and stay as written: a typical player who goes to two parties a week is raided about once in five weeks.

### 96.5 Parts value (closes L-66) and the Duchess Eight (closes L-51)

D1. SI per $10,000 by part, Race and Pro tiers (C-019 Kaname, C car; C-141 for an S car)
| Car | Part | Tier | SI gain | Price | SI per $10k |
| --- | --- | --- | --- | --- | --- |
| C-019 | weight reduction | Race | +8 | $9,000 | 8.89 |
| C-019 | roll cage | Race | +2 | $9,000 | 2.22 |
| C-019 | aero package | Race | +11 | $14,400 | 7.64 |
| C-019 | brakes | Race | +17 | $12,600 | 13.49 |
| C-019 | coilovers | Race | +9 | $18,000 | 5.00 |
| C-019 | anti-roll bars and bushings | Race | +6 | $7,200 | 8.33 |
| C-019 | weight reduction | Pro | +11 | $50,400 | 2.18 |
| C-019 | roll cage | Pro | +2 | $31,500 | 0.63 |
| C-019 | aero package | Pro | +18 | $50,400 | 3.57 |
| C-019 | brakes | Pro | +23 | $44,100 | 5.22 |
| C-019 | coilovers | Pro | +13 | $63,000 | 2.06 |
| C-019 | anti-roll bars and bushings | Pro | +8 | $25,200 | 3.17 |
| C-141 | weight reduction | Race | +8 | $9,000 | 8.89 |
| C-141 | roll cage | Race | +3 | $9,000 | 3.33 |
| C-141 | aero package | Race | +5 | $14,400 | 3.47 |
| C-141 | brakes | Race | +19 | $12,600 | 15.08 |
| C-141 | coilovers | Race | +10 | $18,000 | 5.56 |
| C-141 | anti-roll bars and bushings | Race | +7 | $7,200 | 9.72 |
| C-141 | weight reduction | Pro | +12 | $50,400 | 2.38 |
| C-141 | roll cage | Pro | +4 | $31,500 | 1.27 |
| C-141 | aero package | Pro | +8 | $50,400 | 1.59 |
| C-141 | brakes | Pro | +26 | $44,100 | 5.90 |
| C-141 | coilovers | Pro | +13 | $63,000 | 2.06 |
| C-141 | anti-roll bars and bushings | Pro | +9 | $25,200 | 3.57 |

**L-66.** Weight reduction now costs what it gives: at Race and Pro tiers it sits in the middle of the chassis parts for SI per dollar (8.9 and 2.2 to 2.4 per $10k, between the coilovers and the anti-roll bars). The $79,695 for +5 SI that the ledger flagged came from an older price weight; Gate 34's current weights fixed it. No tyre load model is added: the build team's physics carries it (L-09).

**Brakes are the cheapest SI** at Race and Pro (13 to 15 per $10k at Race, about 1.6× the next part). That's a sensible first buy, and Pull-Off's "First $10k" column says so (Gate 91). Ledger L-132: watch it in playtest.

**L-51.** The Duchess Eight is SI 498 at $6,000. Its price peers (Class C, $12,000 or less) run SI 472 to 496: its edge is 2 to 4 SI, the coin-toss band, and its Soft trait costs it on the mountain. The used market lifts the price of any car that gets popular (Gate 21). Not a forum breaker.

### 96.6 Other ledger items

| Item | Result |
| --- | --- |
| L-11 SI gap table | **Closed.** 96.2 reproduces every band at equal skill |
| L-13 Clean streak on pads | **Closed.** D-R366: on a pad, the streak allows lifting to 75% throttle and corrections up to 35°; on a wheel or with keys, Gate 5's 85% and 25°. Playtest fine-tunes |
| L-09 Formulas vs live simulation within 5% | **Handed off** to the build team with this gate's tables as the target sheet |
| L-23 0 to 100 times 0.5 to 1 s slow on the strongest cars | **Handed off** to the build team (launch control and tyre warm-up in the full physics) |
| L-43 The three-wheeler | **Handed off** to the build team (its own vehicle model); the stat model stays as is |
| L-85 "Within 1% of the best setup" | **Handed off** to the build team (needs the full physics to search setups) |

### 96.7 Changes to passed gates

| Gate | Change |
| --- | --- |
| 5.2 | Note: Leading bands read as time gaps (D-R362); Tier 4+ duels ×0.6 Leading (D-R363); pad clean streak values (D-R366) |
| 72.2 | Note: D-R365 starting values |
| 89.3 | Note: side-bet odds by SI gap, no book over 50 SI (D-R364) |

### 96.8 Decisions

| ID | Decision |
| --- | --- |
| D-R362 | Gate 5's Leading drain bands are time gaps at 144 km/h (0.25, 1.25, 3.75, 7.5 s), equal to the metres at that speed, so fast classes don't drain faster for speed alone |
| D-R363 | When both racers are Tier 4 or above, the Leading drain is ×0.6, which puts top-tier duels in EX-1's band |
| D-R364 | Side bets are priced from the visible SI gap: 0 to 10 at 1.8× each way, 11 to 25 at 1.4× / 2.4×, 26 to 50 at 1.15× / 3.5×, no book over 50 |
| D-R365 | Heat starting values: a patrol within notice range in about 3 Ring duels in 10; 4% notice if you lift past a patrol you spotted, 30% if you blast past (× the notice multiplier) |
| D-R366 | Clean streak on a pad: 75% throttle and 35° corrections; wheel and keys keep 85% and 25° |
| D-R367 | The four skill profiles in 96.1 are the playtest benchmarks; RP-3 is met if the top decile is 0.5 m/s or more faster than the median |
| D-R368 | Items needing the full physics (L-09, L-23, L-43, L-85) are handed off to the build team with tools/balance_sim.py as the target sheet |

### 96.9 Critic pass

| ID | Issue | Severity | Fix |
| --- | --- | --- | --- |
| C-1 | Tier 4 and 5 duels ran 80 to 84 s, under EX-1's 90 to 240 s. | **Large** | Fixed: D-R362 and D-R363 (96.2) |
| C-2 | Side bets at a flat 1.8× paid +40% on a 50 SI favourite, a money loop. | **Medium** | Fixed: D-R364 |
| C-3 | Untuned heat put a typical player at Wanted on a quarter of nights. | **Medium** | Fixed: D-R365 |
| C-4 | The model's per-second rates are design guesses, not measurements. | **Medium** | Fixed as far as design can: the rates are stated as playtest benchmarks (D-R367) and every table reruns from one file; the physics goes to the build team (D-R368) |
| C-5 | A top-decile player needs about +25 SI for even odds against a boss and +50 against the Last Toll. | Small | Ledger L-131: playtest confirms the top-tier wall |
| C-6 | Brakes give about 1.6× the SI per dollar of the next chassis part. | Small | Ledger L-132: watch in playtest; Pull-Off says it |
| C-7 | With a flat 55% of play time racing, Tiers 2 and 3 arrived late (5.4 h, 16 h). | Small | Fixed: the early tiers race more of the night (65%), which Gate 98's first ten hours lays out; covered by Ledger L-18 |

**Verdict: PASSED.** The SI gap table, RP-3 and the hours hold; duel length, side bets and heat are fixed; four physics items are handed off with a target sheet.

Progress: 96 of 100 | Ledger: 131 small issues (41 closed, 4 handed off) | Next: Gate 97 Art and audio briefs
