# Fortuna Bay Street Racing: Road to 100
## Gate 3: The car stat model

*Status: PASSED by self-critic. Draft 1, 7 December 2026.*

**Goal.** Define every number a car carries, so that every car drives as its own physical object, and every part changes real physics values (SC-1, D-R08).

**Pass criteria.**
1. Every stat has a unit, a range across the roster, and a stated physical effect.
2. The six areas the gate names are covered: power, weight, grip, aero, gearing, durability, plus handling traits.
3. Derived performance (0 to 100, top speed, grip, braking) is computed from the raw stats by stated formulas, not hand-set, so any build gives honest numbers.
4. A worked example car shows stock and modified numbers.
5. The display the player sees is defined.

---

### 3.1 Three layers

| Layer | Who sees it | What it is |
| --- | --- | --- |
| **Raw physics values** | The simulation; the player in the Tune Sheet and Telemetry | About 60 numbers per car: the true physical model |
| **Derived performance** | Player, on the dyno, test track and spec card | Computed from raw values: 0 to 100 km/h, top speed, lateral g, braking distance, power-to-weight |
| **Display ratings and SI** | Player, everywhere | Six 0.0 to 10.0 bars and the Street Index (Gate 4), computed from derived performance |

Parts change raw values only. Derived numbers, bars and SI are always recomputed. Nothing is hand-set above the raw layer.

### 3.2 Raw stats

#### A. Power

| Stat | Unit | Roster range (stock) | Effect |
| --- | --- | --- | --- |
| Peak power | hp | 43 (kei) to 1,817 (hypercar one-off); the range describes the roster, it doesn't limit it (Gate 99, L-31) | Acceleration and top speed |
| Peak power rpm | rpm | 5,000 to 9,800 | Where the car pulls hardest |
| Peak torque | Nm | 63 to 1,250 | Pull out of corners, in-gear acceleration |
| Peak torque rpm | rpm | 2,200 to 7,800 | Low or high-end character |
| Torque curve | 12-point table, 1,000 rpm to redline | Shape per engine | The engine's personality; drawn on the dyno |
| Idle / redline / limiter | rpm | Idle 750 to 1,100; redline 5,800 to 10,000 | Shift points, sound |
| Rev response | rpm per s free-revving | 4,000 (heavy V8) to 18,000 (kei, twin-drum) | Throttle snap, downshift blips |
| Induction | NA, turbo, twin-turbo, supercharger, twin-drum NA | Per car | Boost behaviour (Gate 29) |
| Boost | bar | 0 to 1.4 stock | Power multiplier on turbo cars |
| Spool rpm and lag | rpm; seconds to 90% boost | 2,800 to 5,500; 0.2 to 1.6 s | Turbo lag felt on corner exit |
| Engine temperature limit | °C | 105 to 120 | Overheating threshold (damage, Gate 7) |
| Fuel type | Street 91, Street 98, Race 102, Methanol, E-blend | Per part setup | Knock limit for boost and timing |
| Knock margin | 0 to 100 | 40 to 85 stock | How much boost and timing it takes before engine risk (Gate 43) |

#### B. Weight and chassis

| Stat | Unit | Range | Effect |
| --- | --- | --- | --- |
| Kerb mass | kg | 450 (three-wheeler) to 3,600 (heavy truck); descriptive, as power (Gate 99, L-37) | Everything |
| Front weight share | % | 38 (rear-engine) to 64 (front-heavy FF) | Turn-in, understeer and oversteer balance, traction |
| Centre of gravity height | m | 0.38 to 0.78 | Roll, weight transfer, rollover risk |
| Yaw inertia factor | 0.80 to 1.25 | Per layout | How fast the car rotates (mid-engine low, long trucks high) |
| Wheelbase | m | 2.17 to 3.50 | Stability at speed vs agility |
| Track width front/rear | m | 1.25 to 1.75 | Roll and grip |
| Chassis stiffness | 1 to 10 | 3 (old truck) to 10 (carbon tub) | How well suspension tuning works; flex under load |
| Body material | Steel, aluminium, carbon, mixed | Per car | Weight-reduction ceiling and repair cost |

#### C. Drivetrain and gearing

| Stat | Unit | Range | Effect |
| --- | --- | --- | --- |
| Layout | FF, FR, MR, RR, AWD (with front torque share 0 to 50%) | Per car | Traction, handling character |
| Gear count | 4 to 7 | Per car | Ratio spread |
| Gear ratios | per gear | 1st 2.4 to 4.2; top 0.62 to 1.00 | Acceleration in each gear and top-speed reach |
| Final drive | ratio | 2.7 to 4.9 | Trades acceleration for top speed |
| Shift time | s | 0.06 (sequential) to 0.45 (old manual) | Time lost per shift |
| Differential | Open, 1-way, 1.5-way, 2-way LSD, viscous, active | Per car | Traction on exit and under lift; turn-in behaviour |
| Drivetrain loss | % | 12 to 22 | Power lost to wheels (AWD most) |
| Clutch torque capacity | Nm | Stock 1.1 to 1.4 times stock torque | Clutch slip and wear above it (Gate 31) |

#### D. Tyres and grip

| Stat | Unit | Range | Effect |
| --- | --- | --- | --- |
| Tyre width front/rear | mm | 145 to 345 | Contact patch and grip |
| Rim diameter | inch | 12 to 21 | Sidewall flex, unsprung mass, look |
| Compound peak friction (μ) | coefficient | 0.82 (economy) to 1.45 (slick-like street) | Maximum grip (Gate 36) |
| Optimal temperature window | °C | e.g. 65 to 95 street, 80 to 105 semi-slick | Grip falls outside it |
| Wear rate | % per km at race pace | 0.2 to 2.5 | Grip loss over a night |
| Slip-angle peak | degrees | 5 (stiff) to 11 (soft sidewall) | How progressive the car feels at the limit |
| Unsprung mass per corner | kg | 14 to 42 | Bump response; heavy rims hurt grip on rough surfaces |

#### E. Suspension and brakes

| Stat | Unit | Range | Effect |
| --- | --- | --- | --- |
| Spring rate front/rear | N/mm | 18 to 180 | Roll, pitch, bump compliance |
| Damper bump/rebound | 1 to 20 clicks | Per setup | Transient response |
| Anti-roll bar front/rear | 1 to 10 | Per setup | Roll balance; under/oversteer |
| Ride height | mm | 70 to 260 | CoG, aero, bottoming out on joins and ramps |
| Camber, toe, caster | degrees | Gate 48 ranges | Tyre contact and steering feel |
| Brake torque front/rear | Nm | 1,200 to 6,500 front | Stopping distance |
| Brake bias | % front | 55 to 75 | Stability under braking |
| Brake fade temperature | °C | 450 (stock pads) to 850 (race pads) | Fade on the mountain descent |
| Steering lock | degrees | 28 to 62 (drift kits) | Drift angle, U-turns |
| Steering ratio | :1 | 11 to 18 | Quickness of turn-in |

#### F. Aero

| Stat | Unit | Range | Effect |
| --- | --- | --- | --- |
| Drag area (CdA) | m² | 0.55 (hypercar) to 1.40 (van) | Top speed |
| Lift / downforce area (ClA) front and rear | m², negative is downforce | +0.20 (lifting stock car) to −1.60 (one-off with wing) | High-speed grip and stability |
| Aero balance | % front | 30 to 55 | High-speed under or oversteer |
| Slipstream wake strength | 0.6 to 1.4 | Big boxy cars give a stronger draft | How much a car behind gains in its wake (Nerve, Gate 5) |

#### G. Durability

| Stat | Unit | Range | Effect |
| --- | --- | --- | --- |
| Zone hit points (11 zones) | points | Per car, 400 to 2,400 per zone | Damage capacity per zone (Gate 7) |
| Engine health | 0 to 100% | 100 stock | Power and failure risk |
| Cooling capacity | kW of heat rejected | Per car | How long it can run at full load before overheating |
| Build quality | 1 to 10 | 3 (Garrity) to 9 (Hartwig) | Base wear rates of parts |
| Mass factor in contact | derived from mass | — | Heavy cars push light ones in bumps |

#### H. Handling traits

Traits are **outputs** of the physics plus a few named flags that describe behaviour the model produces. They are shown as tags on the spec card so a player can read a car's character. Each car's stock tag set is fixed in Gates 11 to 18 and recomputed after upgrades.

| Trait | Shown when | Physical cause |
| --- | --- | --- |
| **Planted** | Lateral grip high and yaw response damped | Wide tyres, low CoG, AWD or downforce |
| **Lively** | Yaw inertia below 0.95 and rear grip within 5% of front | Mid-engine, short wheelbase |
| **Snap** | Rear breaks away with little warning above 0.8 g | Stiff rear, short wheelbase, peaky turbo |
| **Plough** | Front gives up first under power | FF, front-heavy, open diff |
| **Torque steer** | FF over 280 hp without LSD | Unequal drive shafts and power |
| **Lag** | Turbo spool time over 0.7 s | Big turbo, low compression |
| **Wall of torque** | Torque within 90% of peak across 3,000 rpm | Big-displacement V8, supercharger |
| **Screamer** | Redline over 8,500 rpm and peak power within 800 rpm of it | High-rev four, twin-drum |
| **Floaty** | High ride height and soft springs over 180 km/h | Stock trucks, old muscle |
| **Nervous at speed** | Aero lift over +0.1 m² and wheelbase under 2.4 m | Small hatches and kei past 170 km/h |
| **Brake fade** | Fade temperature reached in under 4 km of mountain descent | Stock pads on a heavy car |
| **Heavy** | Mass over 1,700 kg | — |
| **Fragile** | Build quality 3 or lower | — |
| **Tank** | Zone HP average over 1,600 | Vans, trucks, old muscle |

### 3.3 Derived performance formulas

These are design formulas for the spec card and SI. The live simulation (vehicle model, tyre model) is more detailed, and Gate 96 checks that the two agree within 5%.

| Output | Formula (design level) |
| --- | --- |
| Power-to-weight | hp per tonne = peak hp ÷ (kerb mass + 80 kg driver) × 1,000 |
| Wheel power | peak hp × (1 − drivetrain loss) |
| Top speed (drag-limited) | Solve P_wheel = ½ ρ CdA v³ + C_rr m g v, with ρ = 1.20 kg/m³, C_rr = 0.012, then cap by redline in top gear: v_max = min(drag v, redline ÷ (top ratio × final drive) × 2π r_tyre ÷ 60) |
| 0 to 100 km/h | Simulated launch with traction limit F = μ × weight on driven wheels (AWD all), power-limited after; plus shift times |
| Lateral grip | g = μ_eff × (1 + downforce at 150 km/h ÷ weight), with μ_eff reduced by weight transfer (CoG height ÷ track width) |
| Braking 100 to 0 | d = v² ÷ (2 × g × min(μ_eff, brake torque limit)), plus fade penalty if hot |
| Mountain lap index | Simulated lap on a reference 2 km touge segment |
| Night Ring lap index | Simulated lap on a reference 5 km expressway segment with set traffic |

### 3.4 Display ratings (the six bars)

Each bar runs 0.0 to 10.0 and is computed from derived performance. Ranges are fixed across the roster so bars compare honestly.

| Bar | Computed from | 0.0 | 10.0 |
| --- | --- | --- | --- |
| **Speed** | Top speed | 120 km/h | 400 km/h |
| **Acceleration** | 70% from 0 to 100 km/h (16 s = 0, 2.2 s = 10), 30% from 0 to 200 km/h (40 s or never = 0, 6 s = 10) | — | — |
| **Grip** | Lateral g at 100 km/h | 0.70 g | 1.60 g |
| **Braking** | 100 to 0 distance | 48 m | 26 m |
| **Handling** | Until Gate 50's lane-change test exists: 35% yaw inertia (1.25 = 0, 0.80 = full), 20% weight balance (50:50 best, ±15 points = 0), 20% CoG height (0.78 m = 0, 0.38 m = full), 25% Grip bar | — | — |
| **Toughness** | Zone HP average, build quality, cooling | 400 HP average, quality 1 | 2,400 HP, quality 10 |

### 3.5 Worked example: Mizuchi Kaname (M-04, light FR coupé, Class C stock)

> **Updated at Gate 45 (closes L-53).** The parts model of Gates 26 to 44 now computes this same build at **SI 677 (Class A)**: 266 hp, 0 to 100 in 5.3 s, 1.20 g, 265 km/h, bars 5.2 / 6.9 / 5.5 / 8.1 / 7.3. Coilovers and the LSD now move centre of gravity, yaw, handling and traction, which this early example did not include. The table below is kept as the Gate 3 record, and Gate 26.6 (as updated at Gate 45) is the reference.

| Stat | Stock | After 6 parts (street turbo kit + supporting fuel, coilovers, 2-way LSD, semi-slick tyres, light rims, lip and wing) |
| --- | --- | --- |
| Peak power / rpm | 160 hp / 7,200 | 265 hp / 7,000 |
| Peak torque | 162 Nm / 5,400 | 300 Nm / 4,600 |
| Boost | 0 | 0.8 bar, spool 3,600 rpm, lag 0.6 s |
| Kerb mass | 1,040 kg | 1,066 kg (+30 turbo, +8 wing, −12 rims) |
| Front weight share | 53% | 54% |
| Tyres | 195/55 R15, μ 0.95 | 225/45 R16, μ 1.18 |
| ClA front/rear | +0.06 / +0.10 | −0.08 / −0.28 |
| CdA | 0.68 | 0.72 |
| Diff | Open | 2-way LSD |
| **Top speed** | 225 km/h | 258 km/h |
| **0 to 100** | 7.8 s | 5.8 s |
| **Lateral g** | 0.89 | 1.19 |
| **100 to 0** | 39 m | 30 m |
| Traits | Lively | Lively, Lag, Snap (new: the turbo and stiff rear) |
| Bars: Speed / Accel / Grip / Brake / Handling / Tough | 3.7 / 4.2 / 2.1 / 4.2 / 6.0 / 3.2 | 4.9 / 6.5 / 5.5 / 8.1 / 6.7 / 3.2 |

Numbers are computed by the program's calculator (`tools/carcalc.py`), which implements 3.3 and 3.4 exactly. The example shows SC-1 working: each part moved raw values, and the derived numbers and traits followed. Without the supporting fuel system, the same turbo would show a Knock margin of 18 and the warning (Gate 29).

---

### 3.6 Critic pass

| # | Issue | Size | Fix |
| --- | --- | --- | --- |
| C-1 | The Handling bar had no defined 10.0 end, so bars were not comparable. | **Medium** | Fixed by defining it as a simulated lane-change test score; the scoring scale is ledgered for Gate 50 (L-08) since that gate builds the test track. Downgraded to small after the fix. |
| C-2 | Traits were hand-set in the first draft, which breaks "recomputed after upgrades". | **Large** | Fixed: traits are now outputs with numeric triggers (3.2 H). |
| C-3 | No "fuel type" or knock stat, so the boost-risk rule had nothing to hook into. | **Medium** | Fixed: Fuel type and Knock margin added to A. |
| C-4 | Slipstream had no car stat, so drafting would be identical for a kei and a van. | **Medium** | Fixed: wake strength added to F. |
| C-5 | Design formulas and live simulation may disagree. | Small | Ledger L-09: Gate 96 checks within 5%. |
| C-6 | Six bars may hide how different two cars feel. | Small | Accepted: traits and the dyno carry the feel. Ledger L-10. |

**Verdict:** PASS after fixes C-1 to C-4.

Progress: 3 of 100 | Ledger: 10 small issues | Next: Gate 4 Car classes and the performance index.
