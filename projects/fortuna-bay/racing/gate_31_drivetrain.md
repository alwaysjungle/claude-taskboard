# Fortuna Bay Street Racing: Road to 100
## Gate 31: Drivetrain: clutch, gearbox, differential and conversions

*Status: PASSED by self-critic. Draft 1, 7 December 2026.*

**Goal.** The parts that carry power to the road: clutches that survive it, gearboxes that shift it, differentials that put it down, and conversions that change a car's layout. This gate also sets the **torque capacity** that boost, nitrous and swaps run into.

**Pass criteria.**
1. Each category's tiers move real inputs (shift time, power-curve use, traction, handling, layout), computed by [`tools/build.py`](tools/build.py). The calculator gains a traction factor for differentials (`tracf`, default 1.0, so every stock number is unchanged).
2. Torque capacity is defined for clutches and gearboxes, with a visible consequence for exceeding it.
3. Layout conversions are a trade-off, not an upgrade.

### 31.1 Tier tables

| Category (weight) | Street | Sport | Race | Pro | Prototype |
| --- | --- | --- | --- | --- | --- |
| **Clutch and flywheel** (0.5): torque capacity · shift time | ×1.3 · — | ×1.6 · −5% | ×2.0 · −10% | ×2.6 · −15% | ×3.2 · −20% |
| **Gearbox**: type · shift time · curve use · capacity | Short shifter (0.4) · −10% · — · ×1.2 | Close-ratio (1.0) · −15% · flatness +0.03 · ×1.5 | Sequential (1.0) · −50% · +0.04 · ×2.0 | Dog-box sequential · −65% · +0.045 · ×2.6 | Paddle dual-clutch · −80% · +0.05 · ×3.2 |
| **Differential** (0.6): traction · handling | 1-way LSD · ×1.03 · +0.1 | 2-way LSD · ×1.05 · +0.2 | Adjustable 1.5-way · ×1.07 · +0.3 | Clutch-pack or Torsen · ×1.08 · +0.35 | Active · ×1.10 · +0.5 |

**Torque steer** (Gate 3) is removed on front-drive cars by a Sport LSD or better. A Race LSD or better on a rear-drive car turns the **Lively** trait into a controllable slide that drift battles reward (Gate 67).

### 31.2 Torque capacity

Stock clutches hold 1.2× stock torque, and stock gearboxes 1.3×. Parts multiply those numbers. The lower of the two is the drivetrain's **capacity**, drawn on the dyno beside the engine's strength line (Gate 27.3).

- **Above clutch capacity**, the clutch slips. Torque above capacity is lost (the dyno shows a flat-topped curve), you hear the revs flare, and clutch wear runs ×4 until it fails (Gate 43). The car then limps in neutral to the shoulder.
- **Above gearbox capacity**, every full-throttle shift adds gearbox stress. A failure loses one gear for the rest of the night (you notice the gap in your shifts), then the box.
- **Nitrous and launches** add their torque spike on top (Gate 29). A drag launch on a stock clutch with a 125 hp shot is the classic way to lose a night.

**Example.** The Gate 30 V8 swap into the Hayase makes 542 Nm. Its stock clutch holds 1.2 × 298 = 358 Nm, so it slips on the first pull. A Sport clutch (×1.6 = 477 Nm) still slips, and a Race clutch (×2.0 = 596 Nm) holds it. Every swap quietly includes a clutch bill, and the garage shows it in the before-and-after (SC-5).

### 31.3 Conversions

| Conversion | Tier (weight) | Change | Trade-off |
| --- | --- | --- | --- |
| **AWD conversion** (FR or FF to AWD) | Pro (1.2) | Layout AWD, drivetrain loss 19%, +70 kg, +2% front | Launch and wet grip; worse handling and top speed |
| **Drift conversion** (AWD to RWD) | Race (1.0) | Layout FR, −40 kg, loss 15% | The rally car becomes a drift car: lighter and sideways-capable, worse launch and rain grip |
| **FF to RWD** | Pro (1.5) | Layout FR, rear subframe, +35 kg | The front-driver's dream of rear-wheel drive, at a price |

**Worked drivetrain builds** (computed by `build.py`):

| Car | Drivetrain build | Layout | kg | Top km/h | 0-100 s | Lat g | Handling bar | SI | Class | Cost (store fitted) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C-019 Kaname | Gate 26 build (turbo, coilovers, LSD, tyres, rims, aero) | FR | 1069 | 265 | 5.4 | 1.2 | 7.3 | 675 | A | — |
| C-019 Kaname | + Race clutch and sequential gearbox | FR | 1070 | 265 | 5.1 | 1.2 | 7.3 | 683 | A | $31,050 |
| C-013 Kurenai S | Stock | FR | 1250 | 261 | 6.4 | 0.94 | 5.8 | 538 | B | — |
| C-013 Kurenai S | Sport clutch, close-ratio box, 2-way LSD | FR | 1249 | 261 | 6.1 | 0.94 | 6.0 | 548 | B | $15,939 |
| C-013 Kurenai S | AWD conversion | AWD | 1320 | 257 | 5.7 | 0.94 | 5.3 | 531 | B | $106,260 |
| C-328 Rayo Nova | Stock (Torque steer) | FF | 1430 | 277 | 5.7 | 0.98 | 4.5 | 568 | B | — |
| C-328 Rayo Nova | Sport 2-way LSD | FF | 1431 | 277 | 5.6 | 0.98 | 4.7 | 572 | B | $4,554 |

**What the numbers say.**
- **The sequential box** takes 0.3 s off the built Kaname's 0 to 100 and gives +8 SI, for $31,050. It's a real but late upgrade.
- **The AWD conversion makes the Kurenai S slower on paper**: SI 538 down to 531, because of the weight and the AWD yaw penalty. It still gains 0.7 s from 0 to 100, and in the rain (Gate 62) it gains far more. It's a decision about where and how you race, not an upgrade.
- **An LSD on a 300 hp front-driver** removes the Torque steer trait for $4,554 and gains 0.1 s. That's the cheapest fix for the car's biggest flaw.

### 31.4 The idea man (Gate 31 pitch; vote in session 5)

| ID | Idea | Loop change |
| --- | --- | --- |
| RI-040 | **Gearing for the venue.** Final drive is a garage setting (Gate 48) with three named presets per car: Ring (long), Mountain (short), Drag (shortest). Each costs nothing to change but takes 20 game minutes in your garage, so you choose before you head out what kind of night it'll be, and a rival who catches you on the wrong road in the wrong gearing has an edge you can hear (bouncing off the limiter or bogging). | Turns "where am I racing tonight" into a garage decision with a readable consequence on the road |

### 31.5 Decisions

| ID | Decision |
| --- | --- |
| D-R108 | Gate 31 tier tables (31.1); carcalc gains the traction factor `tracf` (default 1.0) |
| D-R109 | Capacity: stock clutch 1.2× and gearbox 1.3× stock torque, multiplied by parts. Above it the clutch slips (wear ×4) or the gearbox takes stress per shift. |
| D-R110 | Conversions (AWD, drift RWD, FF to RWD) change layout and loss and are trade-offs |

---

### 31.6 Critic pass

| # | Issue | Size | Fix |
| --- | --- | --- | --- |
| C-1 | An early run gave every car with a differential "no 0 to 100 time", because the traction factor defaulted to 0 in the parts code. | **Large** | Fixed: default 1.0 in `build.py`. All tables were rerun, and the stock roster is unaffected (carcalc's default is also 1.0). |
| C-2 | An early AWD conversion cost $221,375 on a B car, which made it pointless. | **Medium** | Fixed: weight 1.2 ($106,260). It's still expensive, as real conversions are. |
| C-3 | A conversion that lowers SI might read as a bad part. | **Medium** | Fixed: the before-and-after shows 0 to 100 and a rain-grip line (Gate 62) beside SI, so the trade is visible. |
| C-4 | Gate 26's reference LSD has no traction factor, so it's slightly weaker than Gate 31's. | Small | Ledger L-63: rebuild the Gate 26 table at Gate 45 with Gate 31's differential |
| C-5 | Losing a gear needs Gate 43's odds. | Small | Ledger L-64 |

**Verdict:** PASS after fixes C-1 to C-3.

Progress: 31 of 100 | Ledger: 64 small issues (8 closed) | Next: Gate 32 Suspension and off-road.
