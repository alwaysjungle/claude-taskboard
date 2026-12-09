# Fortuna Bay Street Racing: Road to 100
## Gate 32: Suspension and off-road

*Status: PASSED by self-critic. Draft 1, 7 December 2026.*

**Goal.** Springs, dampers, anti-roll bars and bushings, and the **off-road rating** that Ledger L-38 asked for. The off-road rating matters now that the Baja Trophy Raiders race (SC-13) and the Night Ring's on-ramps have truck jumps (Gate 17).

**Pass criteria.**
1. Tiers move centre of gravity, yaw response and handling, computed by [`tools/build.py`](tools/build.py).
2. Lowering is a trade-off, never free.
3. The off-road rating is defined, is changed by parts, and has a use. This closes L-38.

### 32.1 Tier tables

| Category (weight) | Street | Sport | Race | Pro | Prototype |
| --- | --- | --- | --- | --- | --- |
| **Springs and dampers** (1.0): centre of gravity · yaw · off-road | −0.01 m · ×0.99 · −1 | −0.02 · ×0.97 · −1 | −0.03 · ×0.95 · −2 | −0.04 · ×0.93 · −2 | −0.05 · ×0.91 · −3 |
| **Anti-roll bars and bushings** (0.4): handling · yaw | +0.1 · — | +0.2 · ×0.99 | +0.3 · ×0.98 | +0.35 · ×0.97 | +0.4 · ×0.96 |
| **Long-travel lift kit** (trucks, vans, wagons, 1.0): centre of gravity · off-road | +0.02 m · +2 | +0.03 · +3 | +0.04 · +4 | +0.05 · +5 | +0.06 · +6 |

- **Floaty** (Gate 3) goes away with Sport springs or better.
- From Race tier, coilovers are **adjustable**: ride height, damping and bar stiffness become Gate 48 settings.
- Sport and better bars let you shift the car's balance toward understeer or oversteer (Gate 48).

### 32.2 Lowering has a cost

Every step of lowering costs off-road rating. Below off-road 1, a car **bottoms out** on rough surfaces: Old Downtown's cobbles, the mountain road's broken far side, the harbour and rail crossings. Each bottoming hit is a small Underbody damage event (Gate 7). In a duel it also kills momentum (−10% speed for a moment) and is audible to the rival. Lowered cars are faster on smooth roads and fragile on bad ones, and the route a rival picks can exploit that.

### 32.3 Off-road rating (closes L-38)

A 0 to 10 rating. Stock values by body: truck 7, kei truck 5, van 4, wagon 3, sedan, hatch, kei and muscle 2, coupé and GT 1, exotic and hypercar 0. It changes with parts (32.1) and with tyres (all-terrain tyres +2, Gate 36).

| Off-road | Can do |
| --- | --- |
| 0 to 1 | Paved roads only; bottoms on rough surfaces |
| 2 to 3 | Gravel and dirt shortcuts at reduced speed |
| 4 to 6 | Dirt at speed; the Ring's on-ramp jumps without damage |
| 7 to 8 | Desert and quarry runs; the Baja Trophy Raiders' races (SC-13) |
| 9 to 10 | Anything: dry riverbeds, the quarry's ledges and the long jumps |

**Shortcuts are found, not marked (RP-6).** Off-road rating decides which ones a car can use. A Baja truck race is a different race from a street duel because the truck can take lines the street car can't.

**Worked builds** (computed by `build.py`):

| Car | Build | Lat g | 100-0 m | Handling bar | Brake bar | SI | Class | Off-road | Cost (store fitted) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C-019 Kaname | Stock | 0.89 | 39 | 6.0 | 4.2 | 448 | C | 1 | — |
| C-019 Kaname | Street coilovers and anti-roll bars | 0.89 | 39 | 6.2 | 4.2 | 452 | C | 0 | $1,449 |
| C-019 Kaname | Sport coilovers and anti-roll bars | 0.89 | 39 | 6.6 | 4.2 | 457 | C | 0 | $8,694 |
| C-019 Kaname | Race coilovers and anti-roll bars | 0.9 | 39 | 6.9 | 4.2 | 463 | C | 0 | $28,980 |
| C-361 Yoke Thunder | Stock | 0.95 | 35 | 2.0 | 5.8 | 568 | B | 7 | — |
| C-361 Yoke Thunder | Sport lift kit | 0.95 | 35 | 1.9 | 5.8 | 564 | B | 10 | $7,590 |
| C-361 Yoke Thunder | Sport coilovers and anti-roll bars (lowered) | 0.96 | 35 | 2.7 | 5.8 | 579 | B | 6 | $10,626 |
| C-141 Moonrunner | Stock (Floaty, Brake fade) | 0.8 | 43 | 3.9 | 2.2 | 442 | C | 2 | — |
| C-141 Moonrunner | Sport suspension and Sport brakes | 0.8 | 40 | 4.6 | 3.4 | 465 | C | 1 | $13,041 |

**What the numbers say.**
- **Suspension alone barely moves SI on a light car**: Race tier on the Kaname gives +15 SI for $28,980. Suspension's real value is in the traits it removes (Floaty) and in Gate 48's settings. That's authentic: tyres move grip, and suspension decides whether the car can use it.
- **The lift kit costs the Yoke Thunder 4 SI and makes it a 10 off-road car.** Lowering it adds 11 SI but loses off-road ability. It's a real decision for a truck that races both the street and the Baja.
- **The Moonrunner's Sport suspension and brakes** fix its two flaws (Floaty, Brake fade) for $13,041. That's the muscle car's second build step, after tyres.

### 32.4 The idea man (Gate 32 pitch; vote in session 6)

| ID | Idea | Loop change |
| --- | --- | --- |
| RI-041 | **Pick the road.** In an open-road duel, the car in front chooses the route at every junction (Gate 63). A lowered car can lead a truck onto smooth roads, and a truck can drag a lowered car through the cobbles and the rail crossing. Knowing your rival's ride height (hood up, RI-034; the stance you can see) lets you plan where to lead them. | Suspension and off-road become a tactical weapon in the duel, not just a stat: the route itself becomes Pressure |

### 32.5 Decisions

| ID | Decision |
| --- | --- |
| D-R111 | Gate 32 tier tables (32.1); Floaty removed by Sport springs; adjustable from Race |
| D-R112 | Off-road rating 0 to 10 by body, changed by suspension and tyres; bottoming below 1 on rough surfaces (Underbody damage, momentum loss) |

---

### 32.6 Critic pass

| # | Issue | Size | Fix |
| --- | --- | --- | --- |
| C-1 | Suspension tiers give so little SI that players skip them. | **Medium** | Fixed by purpose: they remove Floaty, unlock adjustment (Gate 48) and set balance. The garage shows trait changes beside SI. Gate 50's lane-change test will measure handling directly, and the Handling bar formula moves to it (L-08). |
| C-2 | Bottoming out on cobbles could feel like a random penalty. | **Medium** | Fixed: rough surfaces look and sound rough, the off-road rating is shown in the garage, and bottoming is predictable from ride height. |
| C-3 | Surface roughness needs the map program's road tags. | Small | Ledger L-65 |

**Verdict:** PASS after fixes C-1 and C-2. L-38 closed.

Progress: 32 of 100 | Ledger: 65 small issues (9 closed) | Next: Gate 33 Brakes.
