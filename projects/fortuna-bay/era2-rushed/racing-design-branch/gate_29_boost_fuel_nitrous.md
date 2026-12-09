# Fortuna Bay Street Racing: Road to 100
## Gate 29: Boost, fuel, nitrous and the knock warning

*Status: PASSED by self-critic. Draft 1, 7 December 2026.*

**Goal.** This gate carries the fixed rule from the director's prompt: **boost needs fuel and internals, with an original warning line.** It defines the knock margin that decides whether boost is safe, the fuel system and fuel types that buy margin, nitrous, and the warning itself.

**Pass criteria.**
1. Boost without supporting fuel is measurably unsafe, and boost without internals is measurably stressful (Gate 27 strength). Both are shown before purchase and in the car.
2. The warning line is original, in-world, and never a tutorial pop-up.
3. Nitrous is a finite, readable tool, never a rubber band, and it has a cost between races.
4. Computed by [`tools/build.py`](tools/build.py) (`knock_margin`).

### 29.1 Knock margin

Every engine has a **knock margin** from 0 to 100 (Gate 3). Stock values: small NA engines 71, factory-boosted small engines 50, rotaries 55, flat-sixes 70, NA V8s 72, boosted V8s and V12s 50 to 52, diesels 85. Electric cars don't knock.

| Change | Effect on knock margin |
| --- | --- |
| Boost added over stock | −6 per 0.1 bar. Factory-boosted upgrades add +0.15 / +0.3 / +0.6 / +0.9 / +1.2 bar by tier (Gate 28). |
| No intercooler on a boosted engine | −5 |
| Intercooler (Gate 28) | +3 / +5 / +8 / +10 / +12 by tier |
| Fuel system | +8 / +15 / +22 / +28 / +35 by tier |
| Boost above what the fuel system can feed (0.6 / 1.0 / 1.5 / 2.0 / 2.6 bar by tier; stock systems feed 0.3) | −30 (running lean) |
| Fuel type | 91 +0 · 98 +10 · Race 102 +20 · E-blend +30 · Methanol +40 (needs a Race fuel system or better) |
| ECU timing (Gate 35) | −1 per degree advanced |
| Nitrous shot in use | −10 per 50 hp of shot while it flows |

| Zone | Knock margin | What happens |
| --- | --- | --- |
| **Safe** | 25 and up | Nothing |
| **Knock warning** | 10 to 24 | At full throttle above 4,000 rpm you hear pinging, the knock light flickers, and the engine takes stress ×2 (Gate 43) |
| **Detonation** | Under 10 | Every full-throttle second carries a chance of a holed piston or head gasket (Gate 43): the engine fails, and the car limps or stops |

**Worked setups** (computed by `build.py`):

| Setup | Knock margin | Zone |
| --- | --- | --- |
| Kaname, stock | 71 | Safe |
| Kaname, Sport turbo kit (0.8 bar), nothing else | 18 | Knock warning |
| + Sport fuel system | 33 | Safe |
| + Sport intercooler | 43 | Safe |
| Kaname, Race kit (1.2 bar) on the Sport fuel system and intercooler | -11 | Detonation |
| Kaname, Race kit, Race fuel system and intercooler, 98 fuel | 39 | Safe |
| Kurenai S, stock | 50 | Safe |
| Kurenai S, Sport upgrade (+0.3 bar), Sport intercooler, no fuel | 37 | Safe |
| Kurenai S, Race upgrade (+0.6 bar), Race fuel system and intercooler, 102 | 64 | Safe |

The Kaname's turbo kit alone gives 18, which matches Gate 3.5's figure. With the fuel system it's safe. Fitting the Race kit on Sport fuel runs it lean, which is detonation and the fastest way in the game to lose an engine.

### 29.2 The warning: boost needs fuel and internals (fixed rule)

The warning shows whenever a build has boost and **either** a knock margin under 25 **or** torque above the engine's strength (Gate 27.3). It is never a tutorial pop-up. It comes in four places, all in-world:

1. **On the install screen (SC-5).** The fitter says it once, in the before-and-after panel, before you confirm:
   > **"Boost without fuel and forged insides is a rental. The engine is the deposit."**
2. **On the dyno.** The knock margin bar and the strength line are drawn in red where the build crosses them.
3. **In the car.** The knock light, the ping you can hear, and a needle on the oil-pressure gauge that dances at full throttle.
4. **From the midnight mechanic (RI-005).** He hears it at idle, before the telemetry does: "She's eating herself. You've got a week. Maybe."

The player can still race it. Nothing is locked. The rule is that **the game always tells you, and the engine always collects** (Gate 43).

### 29.3 Fuel types

**No fuel stops (RP-9).** Fuel is chosen in the garage as part of the build and charged per night. The tank never runs dry and you never refuel on the road. What differs is which fuels you can **buy into your garage stock**:

| Fuel | Margin | Bought from | Cost per night |
| --- | --- | --- | --- |
| 91 | +0 | Always available | Included |
| 98 | +10 | Always available | +$20 |
| Race 102 | +20 | The six stores (Gate 40) | +$120 |
| E-blend | +30 | One supplier, found by word of mouth; stock is delivered to your garage | +$80 |
| Methanol | +40 | Black market (Gate 42) and the drag strip; needs a Race fuel system | +$300 |

A car mapped for a high-margin fuel needs that fuel in your garage stock. If you run out, the map falls back to 91 margins for the night: the knock warning at best. Restocking is a single purchase, never a trip.

### 29.4 Nitrous

| Tier | Shot | Bottle | Weight | Refill | Cert |
| --- | --- | --- | --- | --- | --- |
| Street | +40 hp | 20 s | +9 kg | $60 | Track only (Gate 22) |
| Sport | +75 hp | 16 s | +11 kg | $110 | Track only |
| Race | +125 hp | 14 s | +13 kg | $200 | Track only |
| Pro | +175 hp, progressive (builds over 1 s) | 12 s | +15 kg | $320 | Track only |
| Prototype | +250 hp, two-stage | 10 s | +17 kg | $500 | Track only |

- **Hold the left bumper (Gate 6).** The bottle drains while you hold. The gauge shows seconds left. A purge (a visible white plume) clears the line for a stronger first hit; rivals see the purge.
- **It's finite and yours.** A bottle is filled before the night and only refilled at the stores and your garage. A second bottle adds the same weight again. Nitrous is a resource the player spends, never a comeback the game hands out (RP-3), and Gate 5's Pressure stays the only earned comeback.
- **The cost.** Every shot drops the knock margin while it flows (29.1) and adds stress ×2 to the engine and drivetrain (Gates 31, 43). Spraying below 3,000 rpm or with a margin under 10 backfires: the intake takes damage, and the car loses 30% power until repaired.

### 29.5 The idea man (Gate 29 pitch; vote in session 5)

| ID | Idea | Loop change |
| --- | --- | --- |
| RI-038 | **Tuned for the station.** A car's ECU map is set to one fuel. A rival tuned for E-blend has to fill up at one of three stations, so rivals' fuel stops are a place to find them, read their build and call them out. Starving a rival's station (buy the E-blend truck's load at the depot) is a dirty move rivals answer. | Fuel choice creates a reason to be at a place, a way to find specific rivals, and a sabotage counter-play with consequences |

### 29.6 Decisions

| ID | Decision |
| --- | --- |
| D-R100 | Knock margin model and zones as in 29.1; computed by `knock_margin()` |
| D-R101 | The fixed-rule warning line: "Boost without fuel and forged insides is a rental. The engine is the deposit." It is shown in-world in four places (29.2) and never locks a build. |
| D-R102 | Five fuel types with margins and nightly costs; fuel is garage stock, never a stop (RP-9) (29.3) |
| D-R103 | Nitrous: five tiers, a finite bottle, refills only at stores and your garage, track-only cert, knock and stress costs (29.4) |

---

### 29.7 Critic pass

| # | Issue | Size | Fix |
| --- | --- | --- | --- |
| C-1 | Nitrous on the left bumper is a press-to-win button that could act as a comeback the game hands out. | **Large** | Fixed: it's a bought, finite resource with weight, a refill cost, knock and stress costs, and a visible purge tell. Rivals spray too, by the same rules. Gate 5's Pressure stays the only earned comeback. |
| C-2 | A warning that never locks a build means new players blow engines without understanding why. | **Medium** | Fixed: the fitter's line is shown before purchase, the dyno draws the red zone, the car pings audibly, and the first engine failure comes from the knock **warning** zone only after many seconds (Gate 43 sets the odds). It never happens on a first night with a stock car. |
| C-3 | A draft made fuel a station choice ("running out mid-night"), which broke RP-9's "no fuel stops" (found by critic session 5). | **Medium** | Fixed: fuel is garage stock charged per night; there is never a refuelling stop. L-59 (place the E-blend supplier) remains a small map item. |
| C-4 | The −6 per 0.1 bar slope is a design number. | Small | Ledger L-60: Gate 96 checks against the simulation |

**Verdict:** PASS after fixes C-1 to C-3.

Progress: 29 of 100 | Ledger: 60 small issues (8 closed) | Next: Gate 30 Engine and motor swaps.
