# Fortuna Bay Street Racing: Road to 100
## Gate 7: Damage, wear and repair

*Status: PASSED by self-critic. Draft 1, 7 December 2026.*

**Goal.** Make every hit count and every mile cost something. Damage stays on the car until it is repaired (SC-9), changes the physics, and repairing it is a real decision rather than a chore (RP-9).

**Pass criteria.**
1. Damage zones, levels and their physics effects are defined with values.
2. Wear rates per part type are defined, with the condition grades that the used market also uses.
3. Repair options with cost, time and quality.
4. Persistence: damage carries across sessions, shows on the car, and follows it into its history and resale value.
5. A disabled car has consequences (tow or walk).

---

### 7.1 Damage zones

Each car has 11 zones, each with hit points from Gate 3 (400 to 2,400).

| Zone | What it holds | Physics effects when damaged |
| --- | --- | --- |
| Front | Bumper, splitter, headlights | Lost front downforce, more drag; broken headlights cut your sight at night and you cannot Flash a challenge (Gate 60) until they are fixed |
| Rear | Bumper, diffuser, wing, tail lights | Lost rear downforce, wing drops off at Broken |
| Left side / Right side | Doors, skirts, mirrors | More drag; a lost mirror hides that side's traffic |
| Roof and glass | Windscreen, windows | Cracked screen reduces sight; Broken adds wind noise and blocks part of view |
| Front-left, front-right, rear-left, rear-right corner | Wheel, tyre, suspension arm, hub | Toe and camber knocked out (the car pulls), tyre damage, puncture |
| Cooling | Radiator, intercooler | Engine heats faster; intercooler damage cuts boost power |
| Underbody | Floor, exhaust, fuel lines | Scraped by bottoming; Broken risks a fuel leak and fire |

### 7.2 Damage levels

| Level | Zone HP left | Look | Physics |
| --- | --- | --- | --- |
| **Scuffed** | 99 to 80% | Paint scuffs, scratched decals | None |
| **Dented** | 79 to 50% | Dents, loose trim, cracked lights | Aero values of that zone ×0.85; drag +2% |
| **Bent** | 49 to 20% | Crumpled panels, wheel at an angle | Corner: toe out by 0.8 to 2.0° (pull), camber change; body: downforce ×0.5, drag +6% |
| **Broken** | Under 20% | Panels hanging or gone, smoke, a wheel splayed | Corner: puncture or collapsed suspension (top speed capped at 80 km/h); Cooling: engine overheats in 60 s at load; body: part falls off |

**Disabled.** A car is disabled when two corners are Broken, the engine fails (Gate 43), or Underbody Broken starts a fire. A disabled car loses the duel, can't drive, and must be towed (7.6).

**Damage inputs.** Each impact deals damage = (impact speed in km/h)² ÷ 20 × mass factor, spread over the hit zones. Example: a 60 km/h side-swipe on a barrier deals 180 points to one side zone. A 120 km/h head-on into a truck deals 720 points to the front plus spillover to cooling and both front corners: usually a crash and a disabled car.

### 7.3 Wear

Every part has **condition** from 100 to 0. Grades are shared with the used market (Gate 21, 41).

| Grade | Condition | Effect |
| --- | --- | --- |
| **Mint** | 100 to 90 | Full performance |
| **Good** | 89 to 70 | Full performance |
| **Worn** | 69 to 45 | −2 to −4% of that part's stat contribution |
| **Tired** | 44 to 20 | −5 to −10%; failure risk ×1.5 (Gate 43) |
| **Scrap** | Under 20 | −15%; failure risk ×3; sells only as scrap |

| Part type | Wear per 100 km at race pace | What wears it faster |
| --- | --- | --- |
| Tyres | 20 to 250% of a set (Gate 3 D) | Drifting, burnouts, hot laps, soft compound |
| Brake pads | 4 to 15 | Mountain descents, heavy cars |
| Brake discs | 1 to 3 | Fade episodes |
| Clutch | 1 to 4, plus 1 per hard launch | Drag launches, slipping above its torque rating |
| Engine (internals) | 0.5 to 1.5 | Holding the limiter, overheating, boost over support (×5) |
| Turbo / supercharger | 0.8 to 2 | Hot shutdowns right after a duel, overboost |
| Gearbox / differential | 0.4 to 1.2 | Missed shifts (manual), clutch kicks |
| Suspension | 0.3 to 1.0 | Joints at speed, kerbs, jumps |

There are no oil changes, fuel stops or washes (RP-9). Wear is handled when you choose to service.

### 7.4 Repair options

Repairs are chosen from the garage menu or a shop counter in one screen. Car values and prices are working figures (A-01).

| Option | Where | Quality | Time | Cost | Catch |
| --- | --- | --- | --- | --- | --- |
| **Self repair** | Your own garage (Gate 46) | Up to the garage's tool level: Basic 70%, Full 90%, Pro 100% | 1 to 6 game hours per zone; car unavailable | Parts only (base cost ×0.6) | Needs the garage tier and the parts in stock |
| **Back-alley body shop** | Any of several unlisted shops, found by word of mouth | 80%; leaves "hidden damage" on Bent or worse | 1 game hour | Base ×0.8, dirty cash | Hidden damage shows on a used-market inspection and lowers resale 10% |
| **Store service bay** | The six stores (Gate 40) | 100% | 6 game hours | Base ×1.0 | Clean or dirty, by store |
| **Express service** | Atelier Veloce and Gold Rim Kings only | 100% | 30 game minutes | Base ×2.0 | — |
| **Crew mechanic** | Your crew garage (Gate 57) | 95% | 2 game hours | Base ×0.7 | Needs a crew garage and a hired mechanic |
| **Patch-up** | Roadside, from the boot, once per night | Brings a Broken corner to Bent (80 km/h cap lifted) | 2 real minutes | $200 | Only one patch per night; the car is still damaged |

**Base repair cost** (Class C reference; multiply by class: D ×0.5, C ×1, B ×1.6, A ×2.5, S ×4, X ×7, L ×10):

| Repair | Base |
| --- | --- |
| Scuffed zone | $150 |
| Dented zone | $600 |
| Bent zone | $1,800 |
| Broken zone | $4,500 |
| Corner alignment only | $250 |
| Cooling (radiator and intercooler) | $1,200 |
| Engine refresh (condition back to 100) | 15% of engine value |
| Engine rebuild after failure | 45% of engine value |
| Paint respray after Broken panels | Paint tier price (Gate 51) |

Example: an A-class car with one Bent corner and a Dented front at the store bay: ($1,800 + $600) × 2.5 = **$6,000**, 6 game hours.

### 7.5 Persistence and history

- All damage and wear save with the car and show on it until repaired.
- The car's **history** records every Bent or worse repair, every engine failure and every pink slip it changed hands in. History shows on its title (Gate 22) and affects used-market value: −5% per major repair, −15% for an engine failure, +5 to +40% for a famous win (patina, SB-004 thinking).
- A rival's car carries its damage too. Beat a rival who crashed, and their car is dented next time you meet unless they fixed it (they repair on their own clock).

### 7.6 Disabled cars, towing and walking home

| Situation | Options |
| --- | --- |
| Disabled on the Night Ring | Call a tow ($300 to $1,500 by distance, car delivered to your garage in 1 game hour), call a crew member (free if you have one), or leave it |
| Left car | After 2 game hours the police impound it (Gate 72): fines and a cert check to get it back |
| Lost a pink slip | You hand the keys over on the spot. You walk, hail a cab or call someone (fixed rule: walk home). |

### 7.7 Why repair is a decision, not a chore

Repairing costs money and time, and the car is unavailable while it is repaired. Owning more than one car lets the player keep racing while one is in the shop, which gives every extra car in the garage a purpose. Cheap and fast repairs exist, but they leave marks on the car's history.

### 7.8 Decisions

| ID | Decision |
| --- | --- |
| D-R23 | 11 damage zones, 4 damage levels, damage = impact speed² ÷ 20 × mass factor |
| D-R24 | No oil, fuel or wash chores; wear is serviced only when the player chooses |
| D-R25 | Six repair options; repair time makes the car unavailable |
| D-R26 | Damage history follows the car into its title and resale value |

---

### 7.9 Critic pass

| # | Issue | Size | Fix |
| --- | --- | --- | --- |
| C-1 | Permanent damage plus long repairs could lock a one-car player out of racing. | **Large** | Fixed: Patch-up once per night, cheap back-alley shops, and Gate 8 guarantees a second car early. |
| C-2 | Broken headlights reducing sight at night has no stated value. | **Medium** | Fixed in 7.1: also stops the Flash challenge (Gate 60) until repaired. Values in Gate 62. |
| C-3 | The damage formula lets heavy trucks deal huge damage to small cars with no cost to themselves. | **Medium** | Fixed: mass factor applies both ways (bigger mass takes less, deals more, but heavy cars lose more speed in impacts in Gate 3's model). |
| C-4 | Repair prices are working figures. | Small | Ledger L-16 (A-01). |

**Verdict:** PASS after fixes C-1 to C-3.

Progress: 7 of 100 | Ledger: 16 small issues | Next: Gate 8 The progression ladder from first car to legend.
