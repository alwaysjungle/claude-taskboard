# Fortuna Bay Street Racing: Road to 100
## Gate 30: Engine and motor swaps

*Status: PASSED by self-critic. Draft 1, 7 December 2026.*

**Goal.** Swapping engines: the street's oldest build culture (the six swap, the V8 in everything) and the newest (electric conversions). This gate sets what fits where, what it costs, what it does to balance and value, and how it's made legal.

**Pass criteria.**
1. Fit rules by chassis size and engine family. No swap is impossible "because the game says so" unless a physical rule says why.
2. A swap changes power, weight and balance, computed by [`tools/build.py`](tools/build.py) (`swap()`).
3. Swaps cost what real swaps cost: a kit plus a donor engine, and that donor comes from the world.
4. Swaps have value, legal and authenticity consequences (Gates 21, 22, RI-024).

### 30.1 What fits where

Chassis size comes from body and kerb weight: **kei** (kei, kei truck), **small** (under 1,150 kg), **medium** (1,150 to 1,550 kg), **large** (over 1,550 kg), **truck and van**.

| Engine family into → | Kei | Small | Medium | Large | Truck and van |
| --- | --- | --- | --- | --- | --- |
| Kei three-cylinder | Street | Street | — | — | — |
| I4, flat-four, rotary | Race | Street or Sport | Street or Sport | Sport | Sport (no rotary) |
| V6, I6, flat-six | — | Race | Sport | Sport | Sport |
| V8 small-block | — | Pro | Race | Street or Sport | Street |
| V8 big-block, V10, V12 | — | — | Pro | Race | Sport |
| Diesel | — | — | Race | Sport | Street |
| Electric conversion | Race | Race | Race | Race | Race |

The swap **tier** is the kit's tier: Street is a bolt-in from the same family, Sport needs new mounts and wiring, Race needs fabrication (bay, tunnel, cooling), and Pro means cutting the car. A dash means no: the engine physically won't go in without making a different car. Kei trucks take nothing bigger than an I4, at Race tier (ledger L-61 asks Gate 34 about frame changes).

### 30.2 What a swap does

- **Power, torque, redline, engine family** come from the donor. The family then governs every later part (Gates 27 to 29).
- **Weight** changes by the difference in engine mass, plus 15 kg for mounts, wiring and cooling. Engine masses: kei 70 kg, I4 140, boosted I4 155, I6 and V6 about 190 to 205, rotary 100, flat-six 180, V8 small-block 250, boosted V8 275, V10 and V12 270 to 300, diesel 220, electric motor 90 (plus the battery).
- **Balance** shifts: in a front-engined car, 95% of the added mass goes on the front axle. A heavy V8 in a light coupé makes it nose-heavy, and the handling bar and Plough or Snap traits follow.
- **Drivetrain.** The donor's torque must be within the clutch and gearbox capacity (Gate 31), or they become the next weak part.

**Worked swaps** (computed by `build.py`; kit store-fitted, donor engine bought used at 20% of the donor car's market value, Gate 41):

| Host | Donor engine | Swap tier | hp | kg (front %) | Top km/h | 0-100 s | SI | Class | Kit (fitted) + used donor engine |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C-019 Kaname (160 hp, 1040 kg, SI 448 C) | Yamikaze R: 2.6 l twin-turbo I6 | Race | 280 | 1120 (55) | 273 | 6.3 | 535 | B | $62,100 + $32,000 |
| C-034 Hayase (215 hp, 1450 kg, SI 452 C) | Yamikaze R: 2.6 l twin-turbo I6 | Sport | 280 | 1480 (54) | 263 | 6.6 | 509 | B | $18,630 + $32,000 |
| C-034 Hayase (215 hp, 1450 kg, SI 452 C) | Warhorse Nova: 5.0 l V8 NA | Race | 435 | 1525 (55) | 307 | 6.1 | 563 | B | $62,100 + $6,000 |
| C-014 Kurenai (205 hp, 1200 kg, SI 470 C) | Yamikaze R: 2.6 l twin-turbo I6 | Sport | 280 | 1265 (56) | 272 | 6.6 | 520 | B | $18,630 + $32,000 |
| C-160 Moonshine (275 hp, 1450 kg, SI 429 C) | Warhorse Nova: 5.0 l V8 NA | Street | 435 | 1465 (55) | 299 | 7.1 | 491 | C | $3,105 + $6,000 |
| C-019 Kaname | Electric conversion: 300 hp motor, 32 kWh battery | Race (conversion) | 300 | 1220 (46) | 230 | 5.1 | 532 | B | $41,400 kit + $24,000 motor and battery (salvage EV pack) |

**What the numbers say.**
- **The six swap into the Kaname** is the classic street dream: +120 hp, B class. It costs $94,100, because the donor is a legend's engine. The same swap into the heavier Hayase (Sport tier, the car was built for a six) costs $50,630. The engine you want costs more than the car you put it in, which is authentic.
- **The modern V8 into the Moonshine** is a Street-tier bolt-in for $9,105 and +160 hp. Muscle cars are cheap to re-engine, which is why so many do.
- **The electric Kaname** is the quickest from 0 to 100 here (5.1 s, instant torque) but tops out at 230 km/h on a one-speed. It's a touge and drag weapon and loses on the Ring.

### 30.3 Getting the donor

There's no engine shop that sells every engine new. A donor comes from the world:

| Source | Price | Catch |
| --- | --- | --- |
| Used engine at a salvage yard or the Pull-A-Part Cathedral (Gate 41) | 20% of the donor car's market value | Condition is graded and may be Worn or Tired (Gate 7) |
| Buy a whole donor car | The car's price | You get every other part to sell (Gate 41) or keep |
| A wrecked rival's car (pink slip, Trophy Lot) | The slip | It may be a famous engine (RI-028: rivals know where it went) |
| Crate engine from a store (modern families only) | 35% of the donor model's new price | Mint, with warranty; only for families still made (2018 on) |
| Electric pack | Salvage EV pack $24,000 (Gate 41), or a new crate pack | Battery condition sets range and power |

### 30.4 Value, papers and authenticity

| Consequence | Rule |
| --- | --- |
| **Papers** | A swap changes the cert. It is road-certifiable if the donor engine's model year is the same as the host's or later and it uses the same fuel. Otherwise it needs the competition endorsement (Gate 22). |
| **Matching numbers** (RI-024) | A swapped rare car loses its +20% matching-numbers premium. Keeping the original engine in your garage keeps the option to swap back. |
| **Collectors** | −10% on value for any non-original engine (D-R73) |
| **Street crews** | A famous swap (the six swap, a V8 in a kei-sized car) adds +10% to crew buyers (Gate 21.7) |
| **Electric conversions** | No knock, no boost or nitrous, almost silent (the noise rules in 27.5 work in your favour), and battery heat replaces cooling (Gate 27.4 applies to the pack) |

### 30.5 The idea man (Gate 30 pitch; vote in session 5)

| ID | Idea | Loop change |
| --- | --- | --- |
| RI-039 | **Engine provenance.** Engines are individual items with a history. An engine pulled from a famous car (a boss's one-off, a Kuro-Kai ace's tuner) is worth more to the street and is recognised: its owner's crew wants it back, and wearing it into their turf provokes them like house colours (RI-032). | Donor choice becomes a risk decision: a cheap anonymous engine, or a famous one that adds value and draws a feud |

### 30.6 Decisions

| ID | Decision |
| --- | --- |
| D-R104 | Swap fit table by chassis size and family (30.1); the swap tier sets the kit price (tier base × 3.0 × class factor) |
| D-R105 | Swaps change power, weight (engine mass difference + 15 kg) and balance (95% front in front-engined cars); computed by `swap()` |
| D-R106 | Donors come from the world: salvage at 20% of the donor's value, whole donor cars, slips, crate engines (35%, modern families only), EV packs |
| D-R107 | A swap needs a re-cert (road if same fuel and same or later model year); loses matching numbers; −10% to collectors, +10% to crews for famous swaps |

---

### 30.7 Critic pass

| # | Issue | Size | Fix |
| --- | --- | --- | --- |
| C-1 | An early EV conversion was priced at $434,700 as a Prototype part, which made it unreachable. | **Medium** | Fixed: Race tier with a 2.0 weight ($41,400 on a C car) plus the pack. |
| C-2 | The six swap at $94,100 into a $26,000 car looks absurd. | **Medium** | Fixed by design and stated: legendary engines are priced by their donor's value (D-R106). Cheaper sixes exist (any I6 donor in the roster), and the fit table's tier sets the kit cost. |
| C-3 | Swapping a V8 into a light car without strengthening could make torque monsters with no drawback. | **Medium** | Fixed: Gate 31's clutch and gearbox capacity, the nose-heavy balance shift, and traction limits (the Moonshine gains 160 hp but only 0.7 s from 0 to 100, at 7.1 s). |
| C-4 | Kei truck frame changes aren't defined. | Small | Ledger L-61 (Gate 34) |
| C-5 | Electric pack heat needs its own cooling numbers. | Small | Ledger L-62 (Gate 35) |

**Verdict:** PASS after fixes C-1 to C-3.

Progress: 30 of 100 | Ledger: 62 small issues (8 closed) | Next: Gate 31 Drivetrain: clutch, gearbox, differential and conversions.
