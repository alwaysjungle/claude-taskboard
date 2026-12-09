# Fortuna Bay Street Racing: Road to 100
## Gate 49: The dyno

*Status: PASSED by self-critic. Draft 1, 7 December 2026.*

**Goal.** The dyno is where the garage's numbers become something you can see and hear. Every earlier gate draws on it: the torque curve (Gate 3), the strength line (Gate 27), the knock zone (Gate 29), spool and lag (Gate 28), clutch and gearbox capacity (Gate 31), cooling (Gate 27), sticker horsepower (Gate 38) and the risk band (Gate 43). EX-9 says every purchase over $5,000 must show here or on the test track (Gate 50) before the player leaves the garage.

**Pass criteria.**
1. One chart carries every limit from the parts gates, so the player sees why a build is a rental (Gate 29 C-2).
2. A dyno pull is quick (RP-9) and anyone can get one, not just players with a Workshop.
3. EX-9 holds for every part category over $5,000.
4. The dyno has a job in the loop beyond showing numbers.

### 49.1 Where

| Dyno | Where | Cost per pull | Notes |
| --- | --- | --- | --- |
| Redline Supply's yard dyno | El Barrio (Gate 40) | $100, dirty or clean | Open until 4 am. A crowd gathers on a good pull |
| Neon Two-Stroke | Chinatown | $100 | Also reads hybrid and electric power (Gate 35) |
| Atelier Veloce | New Downtown | $400, clean | Gives a certified sheet, which counts at Gate 22's cert office |
| Your dyno cell | A Workshop or crew garage (Gate 46) | Free | $60,000 to add to a Workshop |
| **The preview pull** | Any garage, any time | Free | A simulated chart from the before-and-after panel (Gate 47), marked "estimate" |

Every purchase shows a preview pull (closes EX-9 for the garage). A real pull is needed for a **dyno tune** (49.3).

### 49.2 The chart

One chart, power and torque against rpm, with everything the build runs into drawn on it:

| Layer | Drawn as | From |
| --- | --- | --- |
| Power and torque | Two curves, before (grey) and after (colour) | Gate 3, every part |
| **Strength line** | A red horizontal line across the torque curve. Torque above it is shaded red | Gate 27 |
| **Clutch and gearbox capacity** | An orange line. Torque above it is cut flat (the clutch slips) | Gate 31 |
| **Knock zone** | A red band where the knock margin falls under 25, darker under 10 | Gate 29 |
| **Boost and spool** | A boost curve with the spool point marked; the Lag trait shows if it's above 0.7 s | Gate 28 |
| **Cooling capacity** | A blue line on the power curve. Power above it is fine for 20 seconds, then heats | Gate 27 |
| **Nitrous** | A dotted curve on top, for the shot size | Gate 29 |
| **Stickers** | A thin line of "+1 hp (sponsor)" entries, up to +15 | Gate 38 |
| **Risk band** | Safe, Low, High or Rental in the corner, with the reason ("over strength by 42%") | Gate 43 |

- **You hear it.** The pull runs in the game, at full sound: turbo spool, the limiter, pinging in the knock zone. A Rental build sounds wrong.
- **Wheel and engine figures.** The chart shows engine hp (the number used everywhere else), with the drivetrain loss (Gate 31) as a line under it.

### 49.3 The dyno tune

A **dyno tune** is a custom ECU map written on a real dyno, not a part.

- Needs a Sport ECU or better (Gate 35) and a real pull (49.1).
- Costs 10% of the ECU's price and 1 game hour.
- Gives **+2% hp** or **+5 knock margin**, the player's choice, on top of the ECU's tier. It's recorded on the car and lost if the ECU or the engine changes.
- At a store dyno, the tuner is the store's person (Nando, Mei-Lin or Matthias). At your own dyno cell you tune it yourself, with Pro tools.

Why it matters: the dyno tune is how a skilled builder turns a Low-risk build into Safe without buying parts, or squeezes the last 2% for a class line.

### 49.4 EX-9 check: every purchase over $5,000 shows

| Category over $5,000 (C car, Sport or above) | Shows on |
| --- | --- |
| Engine internals, intake, exhaust, induction, intercooling, fuel, nitrous, ECU, cooling, swaps, hybrid | Dyno: power, torque, strength, knock, cooling, boost |
| Clutch, gearbox, differential, drivetrain conversion | Dyno (capacity line); test track (shift time, 0 to 100) |
| Suspension, bars, cage, weight reduction, brakes, aero, tyres, rims | Test track (Gate 50): lateral g, lane change, braking, top speed |
| Paint, wraps, body kits, lights, interiors (Gates 51 to 55) | Cosmetic; EX-9 covers performance purchases. A widebody (Gate 53) shows on the test track through tyre width |

**All performance categories pass.**

### 49.5 Decisions

| ID | Decision |
| --- | --- |
| D-R165 | Dynos at Redline, Neon Two-Stroke and Atelier Veloce ($100 to $400 a pull), a $60,000 dyno cell for Workshops, and a free preview pull on every purchase |
| D-R166 | One dyno chart carries every limit: strength, capacity, knock, spool, cooling, nitrous, stickers and the risk band, with the pull heard at full sound |
| D-R167 | Dyno tune: 10% of the ECU price, 1 game hour, +2% hp or +5 knock margin, lost when the ECU or engine changes |

### 49.6 Idea man

| ID | Idea | Loop change |
| --- | --- | --- |
| RI-053 | **Dyno day.** Once a week, Redline's yard dyno has a night where crews line up to pull. Anyone can call out the car that just pulled more than them: the dyno gives both of you a number, and the call-out is a duel on the Night Ring for a stake. Turning one down is allowed, but the crowd remembers. | Gives the dyno a social job: a place to find a duel by measuring yourself against cars in your class, and a reason for rivals to come to you (RP-6, found not marked). |

**Session 10 result:** see racing_ideas.md, session 10.

### 49.7 Critic pass

| # | Issue | Size | Fix |
| --- | --- | --- | --- |
| C-1 | If only Workshops had a dyno, early players would never see the strength or knock lines that Gate 29 relies on to teach the warning line. | **Large** | Fixed: a free preview pull on every purchase, and $100 store pulls from Tier 1 |
| C-2 | The dyno tune's +2% could push a car over its class line after the class check. | **Medium** | Fixed: the tune is part of the car's rated SI (Gate 4) and counts against the ceiling (Gate 44) |
| C-3 | Gate 48's draft gave the Race ECU three map choices, while Gate 35 says two switchable maps. | Small | Fixed in Gate 48 (each of the two maps is set to one of three modes). No ledger item |

**Verdict:** PASS after fixes C-1 and C-2.

Progress: 49 of 100 | Ledger: 85 small issues (24 closed) | Next: Gate 50 The test track and lane-change test.
