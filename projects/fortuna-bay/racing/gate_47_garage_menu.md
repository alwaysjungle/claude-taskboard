# Fortuna Bay Street Racing: Road to 100
## Gate 47: The garage menu and install flow

*Status: PASSED by self-critic. Draft 1, 7 December 2026.*

**Goal.** SC-5, from the director: "a garage menu that feels like a modern racing game". Browse by category, see the part on the car, see every stat and physics change before buying, install, then test on the dyno or the test track. This gate is the screen where Gates 22, 26 to 46 meet the player.

**Pass criteria.**
1. SC-5's test: before buying, the player sees the before and after for every affected stat and the new SI.
2. Every number earlier gates promised to show is on the screen: cert gap (Gate 22), running cost per night (D-R85), build budget to the ceiling (Gate 44), risk band (Gate 43), tool level (Gate 46), brand character (Gate 39), traction control's cost (L-67).
3. EX-9: every purchase over $5,000 changes the dyno or telemetry in a way the player sees before leaving the garage.
4. RP-9: any part is three presses away, and the garage to the street is under 60 seconds.

### 47.1 The flow

| Step | What the player does | What the screen shows |
| --- | --- | --- |
| 1. **The car** | Walk up to the car in the garage, press A | The spec card (47.3). The camera stays on the car, never a flat menu |
| 2. **Category** | A wheel of 24 categories (Gate 26.2), grouped as Engine, Drivetrain, Chassis, Wheels, Body, Look | The part of the car the category lives in (the bonnet opens for Engine; the car lifts for Chassis) |
| 3. **Part** | Tier, then brand, then layout or compound where they exist | The part **fitted on the car** in 3D, and the before-and-after panel (47.2) |
| 4. **Get it** | Choose where it comes from: in stock at a known store, phone order, the Cathedral shelf, your parts locker | Price, money type (clean or dirty), arrival (now, next night, or "collect at the store") |
| 5. **Fit it** | Self-install (tool level permitting) or a store bay | Time cost on the game clock, and the fitting charge (Gate 26) |
| 6. **Try it** | Dyno (Gate 49), test track (Gate 50) or "Head out" | Before and after on the dyno sheet, overlaid |

- **Three presses to any part:** category, part, confirm. The wheel remembers your last category.
- **The parts locker.** Everything bought and not fitted, and everything taken off, goes to the locker. Taking a part off returns it there with its condition. Selling from the locker uses Gate 41.
- **Build plans.** Several parts can be queued and previewed together, with one total price, before anything is bought. Plans can be saved and named.

### 47.2 The before-and-after panel (SC-5)

Shown for every part before purchase. Worked example: a Hibana Sport turbo kit on the C-019 Kaname, computed with `tools/build.py`.

| Line | Before | After |
| --- | --- | --- |
| SI and class | 448 C | **532 B** |
| Power and torque | 160 hp, 162 Nm | 266 hp, 300 Nm |
| Weight | 1,040 kg | 1,066 kg |
| Top speed | 225 km/h | 268 km/h |
| 0 to 100 | 7.8 s | 6.2 s |
| Lateral g · 100 to 0 | 0.89 · 39 m | 0.89 · 39 m (unchanged, shown greyed) |
| Bars | Speed, Accel, Grip, Brake, Handling, Tough as bars, with the change in a second colour | |
| Traits | Lively | Lively, **Lag** (spool 0.5 s) |
| **Build budget** (Gate 44) | 450 to the ceiling of 898 | 366 left |
| **Risk band** (Gate 43) | Safe | **Rental**, with the fitter's warning line: "Boost without fuel and forged insides is a rental. The engine is the deposit." The parts that would fix it are one press away |
| **Cert gap** (Gate 22) | 0 | 0 (Sport is certifiable) |
| **Running cost per night** (D-R85) | Class C rate | Class B rate, shown in dollars |
| **Brand** (Gate 39) | | Price ×1.05, failure ×0.95, spool −0.10 s, curve +0.02 |
| **Price** | | $9,070, or $10,430 store-fitted. Dirty cash accepted at Redline |
| **Fit it yourself** | | Basic tools: yes |

- **Nothing is hidden** (SC-5, RP-4). Rival-facing information stays hidden from rivals (Gate 4's D-R14), not from you.
- **Refusals are explained.** Over the ceiling: the fitter's line from Gate 44. Over your tools: "you'll need Full tools, or a bay". Not in stock: where it is, or how long to order.

### 47.3 The spec card

The spec card is the car's one-page summary, in the garage and at a pull-off.

- SI as a big number with the class colour, rated and live (Gate 4.5), and the **build budget** as a thin line on the SI bar.
- Power, torque, weight, top speed, 0 to 100, lateral g, 100 to 0, and the six bars.
- Traits, flaws and the off-road rating (Gate 32).
- **Collector value** (Gate 99, L-29): a car whose price is mostly history (Gate 18 and 19 legends, the Vigilant 66) shows a gold "Collector" tag next to its SI, and the garage's parts suggestions never treat its price as pace.
- **Assists** (Gate 35). Traction control shows its cost here: "0 to 100: 4.6 s with TC, 4.4 s without" (**closes L-67**).
- Cert status and cert gap, title status (Gate 22), history (Gate 21), running cost per night.
- Risk band per system (Gate 43).
- For found cars, the market value in brackets where the roster shows "—" (**closes L-49**).

### 47.4 Fitter's suggestion

At any store counter or in your garage, you can ask for a build to a target: a class, a budget, or both ("get me into A for $40,000"). The fitter (Nando, Queenie, Mei-Lin or the garage's own mechanic) proposes a build plan from parts you can actually get, always including the support parts so it comes out Safe. The player can take it, edit it or ignore it.

This is a shortcut for players who don't want to tinker, not a route line in the race. It never names a rival or a race (RP-6).

### 47.5 Decisions

| ID | Decision |
| --- | --- |
| D-R158 | The garage flow: car, category wheel (24 categories in six groups), part on the car in 3D, source, fit, try. Three presses to any part. Parts locker and saved build plans |
| D-R159 | The before-and-after panel shows SI, physics, bars, traits, build budget, risk band with the warning line, cert gap, running cost per night, brand modifiers, price and money type, and whether you can fit it yourself |
| D-R160 | The spec card shows TC's 0 to 100 cost (closes L-67) and market value for found cars (closes L-49) |
| D-R161 | Fitter's suggestion: a safe build plan to a target class and budget, from parts you can get. Optional |

### 47.6 Idea man

| ID | Idea | Loop change |
| --- | --- | --- |
| RI-051 | **Build against a rival you've studied.** Once you've learned a rival's SI and car (Gate 4, D-R14: by racing or studying them), you can pin them in the garage. The panel then shows your expected gap to them on their home road (Gate 4.3's time table) for every part you preview. | Studying a rival pays off in the garage: you build for a specific opponent and a specific road, and the next duel becomes the reason for the next part. |

**Session 9 result: declined** (see racing_ideas.md, session 9).

### 47.7 Critic pass

| # | Issue | Size | Fix |
| --- | --- | --- | --- |
| C-1 | The panel is so full that it could bury the one number that matters. | **Medium** | Fixed: SI, the build budget and the risk band are at the top in large type. The rest fold under "Details", which opens by default only for Race tier and up |
| C-2 | The fitter's suggestion could make the build loop automatic. | **Medium** | Fixed: it's a plan you still buy and fit part by part, it always costs the same as doing it yourself, and it doesn't pick brands for character (it picks the cheapest that's Safe) |
| C-3 | "Collect at the store" for rotating Race and Pro stock could become a chore. | Small | Accepted: it only applies to back-room and Atelier parts, which are worth the trip. Phone orders cover everything else (Gate 40.3). No ledger item |

**Verdict:** PASS after fixes C-1 and C-2. L-49 and L-67 are closed.

Progress: 47 of 100 | Ledger: 84 small issues (23 closed) | Next: Gate 48 Tuning settings.
