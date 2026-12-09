# Fortuna Bay Street Racing: Road to 100
## Gate 28: Forced induction and intercooling

*Status: PASSED by self-critic. Draft 1, 7 December 2026.*

**Goal.** Turbos, superchargers and intercoolers: the cheapest big power in the game, and the start of the risks that Gates 29 and 43 turn into consequences.

**Pass criteria.**
1. Kits for naturally aspirated engines and upgrades for factory-boosted ones, at every tier, computed by [`tools/build.py`](tools/build.py).
2. Turbo and supercharger are a real choice with a different feel, not a stat swap.
3. Intercooling is a decision with its own trade-off.
4. Boost is never safe on its own: it always points to Gate 29 (fuel and knock) and Gate 27 (strength).

### 28.1 Kits for NA engines

| Tier | Boost | Turbo kit: power · torque | Supercharger kit | Turbo spool (Lag above 0.7 s) | Kit weight |
| --- | --- | --- | --- | --- | --- |
| Street | 0.4 bar | ×1.30 · ×1.45 | 90% of the turbo's power gain, 95% of its torque gain; flat curve (Wall of torque) | 0.45 s | +22 kg turbo, +25 kg blower |
| Sport | 0.8 bar | ×1.66 · ×1.85 | As above | 0.60 s | +26 / +29 kg |
| Race | 1.2 bar | ×2.00 · ×2.25 | As above | 0.75 s (Lag) | +30 / +33 kg |
| Pro | 1.6 bar | ×2.40 · ×2.70 | As above | 0.95 s | +34 / +37 kg |
| Prototype | 2.0 bar | ×2.90 · ×3.20 | As above | 1.10 s | +38 / +41 kg |

**Family scaling.** Big-displacement V8s gain 80% of the power step and 60% of the torque step (they already have the torque). Diesels gain 130% (they're built for boost). Electric cars can't take forced induction.

**Factory-boosted engines** take a bigger turbo or blower instead. Power goes ×1.10 / ×1.20 / ×1.35 / ×1.55 / ×1.80 by tier, torque slightly more, and the curve gets slightly peakier at each step.

### 28.2 Turbo or supercharger: the choice

| | Turbo | Supercharger |
| --- | --- | --- |
| Peak power | Higher | 10% less of the gain |
| Delivery | Lag below spool, then a surge (curve flatness 0.74 falling with tier) | Instant and linear (flatness 0.86, the Wall of torque trait) |
| Best for | Top speed, the Night Ring's long pulls, roll racing | Corner exits, the mountain road, drag launches |
| Sound | Spool whistle and blow-off (Gate 56) | Whine |
| Cost weight | 1.6 | 1.8 |
| Anti-lag (Pro and up, turbo only) | Removes lag below spool. Pops flames on lift-off, which adds +6 dB and makes the car visible from twice as far at night (police and rivals). Exhaust-zone stress ×1.5 (Gate 43). | — |

### 28.3 Intercooling

Boosted engines heat-soak: after 10 seconds at full boost **without an intercooler**, boosted power falls to 92%. Intercoolers hold it at 94% (Street), 96%, 98%, 99% and 100% (Prototype). They also add knock margin (Gate 29).

**Front-mount or top-mount.** A front-mount intercooler (the default) works fully, but it sits in the **front damage zone**. A Dented front costs 30% of its effect, and Bent or worse costs all of it, plus a boost leak (−10% power). A top-mount works 2 percentage points worse but sits safe under the bonnet. If you trade paint with rivals in a duel, you choose the top-mount. If you drive clean, you choose the front.

### 28.4 Worked builds (computed by `build.py`, store-fitted)

| Car | Build | hp | Nm | Top km/h | 0-100 s | Lat g | SI | Class | Cost (store fitted) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C-019 Kaname | Stock | 160 | 162 | 225 | 7.8 | 0.89 | 448 | C | — |
| | Street turbo kit (0.4 bar) + intercooler | 208 | 235 | 246 | 7.1 | 0.89 | 484 | C | $2,070 |
| | Sport turbo kit (0.8 bar) + intercooler | 266 | 300 | 268 | 6.3 | 0.89 | 529 | B | $12,420 |
| | Race turbo kit (1.2 bar) + intercooler | 320 | 364 | 286 | 6.1 | 0.89 | 552 | B | $41,400 |
| | Sport supercharger kit (0.8 bar) + intercooler | 255 | 293 | 264 | 6.1 | 0.89 | 536 | B | $13,662 |
| C-013 Kurenai S | Stock | 250 | 275 | 261 | 6.4 | 0.94 | 538 | B | — |
| | Street turbo upgrade + intercooler | 275 | 304 | 270 | 6.2 | 0.94 | 553 | B | $2,024 |
| | Sport turbo upgrade + intercooler | 300 | 333 | 279 | 6.1 | 0.94 | 564 | B | $12,144 |
| | Race turbo upgrade + intercooler | 338 | 376 | 290 | 6.0 | 0.94 | 578 | B | $40,480 |
| | Pro turbo upgrade + intercooler | 388 | 434 | 305 | 5.9 | 0.94 | 593 | B | $141,680 |
| C-141 Moonrunner | Stock | 375 | 650 | 266 | 7.3 | 0.8 | 442 | C | — |
| | Sport supercharger kit (0.8 bar) + intercooler | 553 | 965 | 304 | 7.3 | 0.8 | 485 | C | $13,662 |
| | Race supercharger kit (1.2 bar) + intercooler | 645 | 1113 | 320 | 7.3 | 0.8 | 499 | C | $45,540 |

**What the numbers say.**
- **The Kaname's Street kit** ($2,070 with intercooler) is the cheapest +30% in the game. Add Street fuel (Gate 29, about $620) and the first turbo build costs about $2,700. The Sport kit with Street fuel costs about $13,000. **Gate 9.5's "first turbo kit with fuel support, $9,000" sits between the two. L-54 is closed:** Gate 9.5's figure is a Sport kit bought without its intercooler, plus Street fuel.
- **The Race turbo is $41,400 for +54 hp over Sport, and 0 to 100 barely moves.** The Kaname is out of grip. The next dollar belongs in tyres.
- **The Moonrunner's supercharger gives +178 hp and nothing off the 0 to 100 time.** The old big-block is buried under its own torque on period tyres. That's authentic, and it is the muscle car's whole build story: tyres first, then the blower.
- **The Kurenai S's Pro upgrade ($141,680)** adds 138 hp and lifts it 55 SI, which isn't enough for A. Pro power on a B-class chassis is wasted until the chassis, brakes and tyres catch up (Gate 44).

### 28.5 The idea man (Gate 28 pitch; vote in session 4)

| ID | Idea | Loop change |
| --- | --- | --- |
| RI-037 | **Boost controller on the D-pad.** Every turbo build gets a cockpit boost knob with three positions: Low (−20% boost, no stress), Street, and Scramble (+20% boost, stress ×3, knock risk per Gate 29). Rivals see your setting the same way you see theirs, by their exhaust note. | Moves the power-versus-risk decision into the race itself: turn it up on the last straight to win, and pay for it in engine condition |

### 28.6 Decisions

| ID | Decision |
| --- | --- |
| D-R97 | Gate 28 kit and upgrade tables, with family scaling (V8 NA ×0.8 power / ×0.6 torque; diesel ×1.3; electric blocked) |
| D-R98 | Superchargers give 90% of the turbo's power gain with no lag; anti-lag is Pro and above, turbo only, flames visible at night |
| D-R99 | Heat soak without an intercooler falls to 92% of boosted power after 10 s. A front-mount sits in the front damage zone; a top-mount is 2 points worse but safe. |

---

### 28.7 Critic pass

| # | Issue | Size | Fix |
| --- | --- | --- | --- |
| C-1 | Turbo kits are so cheap per horsepower that every build is a turbo build, and the 66 NA classics lose their identity. | **Medium** | Fixed: the cost is in Gate 29 (fuel and knock), Gate 27 (strength, already exceeded by a Sport kit on stock internals), Gate 43 (failure) and Gate 22 (Race kits need the endorsement). Lag is a real handicap on the mountain road. The Gate 44 build-ceiling pass checks the share of NA builds. |
| C-2 | The Moonrunner gaining 178 hp and nothing measurable on the 0 to 100 looks like a broken model. | **Medium** | Fixed: it's traction, which the before-and-after view shows (the Grip bar unchanged, wheelspin flagged). Top speed rises 38 km/h, so the part does change derived numbers (SC-1). |
| C-3 | Anti-lag flames as a visibility penalty need Gate 72's notice model. | Small | Ledger L-57 |
| C-4 | Twin-turbo and sequential setups aren't separate SKUs. | Small | Ledger L-58: brands (Gate 39) offer them as variants with different spool and peak |

**Verdict:** PASS after fixes C-1 and C-2. L-54 closed.

Progress: 28 of 100 | Ledger: 58 small issues (8 closed) | Next: Gate 29 Boost, fuel, nitrous and the knock warning.
