# Fortuna Bay Street Racing: Road to 100
## Gate 50: The test track and lane-change test

*Status: PASSED by self-critic. Draft 1, 7 December 2026.*

**Goal.** A place to feel the build before risking it in a duel. SC-5 ends with "test on the dyno or test track". The test track carries what the dyno can't show: grip, braking, handling, shifting and launch. It also defines the lane-change test that Gate 3 named as the Handling bar's measure (L-08).

**Pass criteria.**
1. Every chassis, drivetrain and wheel purchase shows on a test (EX-9, Gate 49.4).
2. The Handling bar gets a defined real-world scale (closes L-08).
3. Testing is quick, optional and never needed to race (RP-9).
4. Results are numbers the player can compare build to build, with a ghost of their previous run.

### 50.1 The strip

**Where:** a closed 2.4 km stretch of service road and a disused truck apron in the industrial corridor (MA-21), open after 22:00. Its working name is "the Strip" (L-86, map program). Locals run it; it's never sanctioned.

**Access:** $200 a session, dirty or clean, from Tier 1. A session is 20 game minutes and as many runs as you like.

### 50.2 The tests

| Test | What it measures | Shows the effect of |
| --- | --- | --- |
| **0 to 100 and 0 to 200 km/h** | Launch and acceleration | Power, gearing (RI-040), clutch, differential, traction control (L-67), tyres |
| **400 m** | Time and trap speed | The same; previews drag racing (Gate 71) |
| **100 to 0 and 200 to 0** | Stopping distance, then fade over 5 stops in a row | Brakes, fade (Gate 33), tyres, brake bias (Gate 48) |
| **Skidpad** | Steady lateral g on a 40 m circle | Tyres, suspension, aero at speed, alignment |
| **Lane change** (50.3) | Highest entry speed through the double lane change without hitting a cone | Handling: yaw, balance, centre of gravity, grip, damping |
| **Rough section** | Grip loss over a 200 m stretch of broken concrete and a rail crossing | Ride (Gate 48.2), off-road rating and bottoming (Gate 32) |

- **Ghost and overlay.** Each test shows your last run as a ghost car and overlays speed, throttle, brake and steering traces (the telemetry). Before and after a purchase, the two runs sit side by side.
- **Top speed** isn't tested here; 2.4 km isn't enough for fast cars. Top-speed runs are Gate 66.

### 50.3 The lane-change test (closes L-08)

**Layout:** a double lane change of the ISO type: a 12 m entry lane, a 3.5 m sideways move over 13.5 m, a 11 m middle lane, a move back over 12.5 m, and a 12 m exit lane. Cone widths are set by the car's width.

**Scale:** **entry speed through the lane change = 60 + 5 × the Handling bar, in km/h.** A bar of 0 is 60 km/h; 10.0 is 110 km/h.

| Car | Handling bar | Lane change |
| --- | --- | --- |
| Stock Kaname (Gate 3.5) | 6.0 | 90 km/h |
| Kaname, Gate 26 build | 7.3 | 96.5 km/h |
| A Floaty, Heavy, Tank truck | about 2.5 | about 72 km/h |

- Gate 3's formula (yaw, balance, centre of gravity, grip) stays the Handling bar's definition, so no SI changes. The lane-change speed is how that bar shows up in the world.
- Gate 96's simulation must reproduce the lane-change speed within 5% of this scale (with L-09). Where it can't, the formula's weights are retuned, not the scale.

### 50.4 Testing without the Strip

- The **preview** in the garage (Gate 47) estimates every test number from the stat model, marked "estimate".
- Store dynos (Gate 49) do the launch tests on rollers.
- Nobody has to visit the Strip to race. It's for players who want to feel and compare.

### 50.5 Decisions

| ID | Decision |
| --- | --- |
| D-R168 | The Strip: 2.4 km closed service road in the industrial corridor, after 22:00, $200 a session from Tier 1 |
| D-R169 | Tests: 0 to 100 and 0 to 200, 400 m, braking with fade, skidpad, lane change, rough section. Ghost and telemetry overlays. No top-speed runs (Gate 66) |
| D-R170 | Lane-change speed = 60 + 5 × the Handling bar, in km/h. Gate 3's formula stays the bar's definition. Closes L-08 |

### 50.6 Idea man

| ID | Idea | Loop change |
| --- | --- | --- |
| RI-054 | **The board at the Strip.** A chalk board at the Strip lists the best time in each class for each test, with names. Most names are named rivals. When you beat a rival's time on the board, they come looking for you: a call-out at your next pull-off, in your class. | The test track becomes a way to find duels and a way to provoke a specific rival, without a map marker (RP-6). Tuning for a test gives you a reason to race. |

**Session 10 result:** see racing_ideas.md, session 10.

### 50.7 Critic pass

| # | Issue | Size | Fix |
| --- | --- | --- | --- |
| C-1 | Redefining the Handling bar as a measured test would change every car's SI. | **Large** | Fixed: Gate 3's formula stays the definition, and the test is its scale (50.3). No SI changes |
| C-2 | A required visit to test parts would break RP-9. | **Medium** | Fixed: garage estimates and store rollers cover it, and the Strip is optional |
| C-3 | The Strip's location is the map program's call. | Small | Ledger L-86 |

**Verdict:** PASS after fixes C-1 and C-2. L-08 is closed.

Progress: 50 of 100 | Ledger: 86 small issues (25 closed) | Next: Gate 51 Paint and finishes.
