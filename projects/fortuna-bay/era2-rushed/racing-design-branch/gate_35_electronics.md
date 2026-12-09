# Fortuna Bay Street Racing: Road to 100
## Gate 35: Electronics: ECU, limiters, assists, hybrid and the cockpit controls

*Status: PASSED by self-critic. Draft 1, 7 December 2026.*

**Goal.** The ECU and its maps, factory limiters (top speed and the kei 64 hp agreement), driver assists, hybrid and electric power, and the cockpit controls that two adopted ideas need: the boost controller (RI-037) and the valved exhaust (27.5). This gate also closes L-62 (EV pack heat).

**Pass criteria.**
1. ECU tiers move power, timing (knock margin), limiters and shift time, computed by [`tools/build.py`](tools/build.py).
2. Assists stay visible to rivals and never touch Nerve (D-R21).
3. The cockpit controls fit Gate 6's layout without displacing anything.

### 35.1 ECU tiers

| ECU (weight 0.5) | Street piggyback | Sport standalone | Race | Pro | Prototype |
| --- | --- | --- | --- | --- | --- |
| Power, NA engine | ×1.02 | ×1.04 | ×1.06 | ×1.08 | ×1.10 |
| Power, boosted engine | ×1.03 | ×1.06 | ×1.09 | ×1.12 | ×1.15 |
| Kei turbo (64 hp agreement) | ×1.25 | ×1.40 | ×1.55 | ×1.70 | ×1.85 |
| Electric (inverter map) | ×1.05 | ×1.10 | ×1.15 | ×1.20 | ×1.25 |
| Timing advance (knock margin cost, Gate 29) | +2° (−2) | +4° (−4) | +6° (−6) | +8° (−8) | +10° (−10) |
| Features | Removes the factory top-speed limiter | + Launch control, adjustable timing | + Flat-shift (shift time ×0.85), two switchable maps | + Anti-lag allowed (Gate 28), traction-control maps | + Live telemetry overlay in the cockpit |

**The cheapest upgrade in the game.** The Komaru Pon's Street ECU lifts the kei agreement: 64 hp to 80 hp and SI 260 to 306 for $402. That's why kei racers exist.

**Worked builds** (computed by `build.py`):

| Car | ECU | hp | Top km/h | 0-100 s | SI | Class | Knock margin cost | Cost (store fitted) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C-019 Kaname (1.6 l I4 NA) | Stock | 160 | 225 | 7.8 | 448 | C | — | — |
| | Sport | 166 | 227 | 7.6 | 452 | C | −4 | $3,105 |
| | Race | 170 | 229 | 7.4 | 456 | C | −6 | $10,350 |
| C-301 Pon (0.66 l turbo I4) | Stock | 64 | 166 | 14.3 | 260 | D | — | — |
| | Street | 80 | 180 | 11.3 | 306 | D | −2 | $402 |
| | Sport | 90 | 188 | 10.2 | 325 | D | −4 | $2,415 |
| C-006 Hibana Nova (3.0 l twin-turbo V6) | Stock | 400 | 306 | 5.5 | 651 | A | — | — |
| | Sport | 424 | 313 | 5.4 | 658 | A | −4 | $4,830 |
| | Race | 436 | 316 | 5.3 | 662 | A | −6 | $16,100 |
| C-136 Marshal (4.6 l V8 NA) | Stock | 250 | 251 | 8.3 | 426 | C | — | — |
| | Street | 255 | 253 | 8.2 | 431 | C | −2 | $518 |

### 35.2 Assists

| Assist | Effect | Who sees it |
| --- | --- | --- |
| ABS | Wheel lock in a faded-brake stop drops from 30% to 10% (Gate 33). Stock on most cars from 1995 on; a Street-tier retrofit for older ones. | The spec card (D-R21) |
| Traction control | Cuts wheelspin. Costs 0.1 to 0.3 s from 0 to 100 on high-power cars, as real TC does. Pro maps make it adjustable. | The spec card |
| Stability control | Catches slides, which slows drift entries. Can be switched off. | The spec card |

Assists never change Nerve or Pressure (Gate 5, D-R21). Rivals read them and some sneer (Gate 87).

### 35.3 Hybrid and electric

- **Hybrid kit** (Race tier, weight 1.5): +60 kg, adds the **Instant torque** trait, curve flatness +0.06 (the motor fills the turbo's lag). It stacks with boost. Factory hybrids (D-R43) take the same ECU maps.
- **Electric cars and conversions** (Gate 30) can't take induction, fuel or nitrous. Their tuning comes from the inverter map (35.1), the gearbox (a two-speed is a Race part, Gate 31) and the battery.
- **Pack heat (closes L-62).** Battery packs follow Gate 27.4's cooling rule: capacity is 1.10× stock power for EVs. Above it, sustained full power for more than 30 seconds derates 5% per 10 seconds. Cooling parts (category 9) apply to the pack. EVs are brutal off the line and fade on the Ring's long pulls unless you cool the pack.

### 35.4 The cockpit layer: boost and exhaust controls

Gate 6 uses every D-pad direction, so the new controls go on a **hold layer**. Hold **View/Select** (a tap still opens the notebook) and the D-pad becomes:

| Hold View + | Control | Fitted by |
| --- | --- | --- |
| D-pad up / down | Boost setting: Low, Street, Scramble (RI-037). Superchargers with a pulley kit get two settings. | Any boost build with a Sport ECU or better |
| D-pad left | Exhaust valve: quiet or loud (27.5) | Valved exhaust (Pro and up) |
| D-pad right | ECU map switch (two maps) | Race ECU and up |

Keyboard: 1, 2 and 3 for the boost settings, V for the valve, M for the map. On a wheel, any two spare buttons. Per RI-037's conditions, SI and class are judged at the Scramble setting, the default is Street, and rivals use the same controls by the same rules.

### 35.5 The idea man

No pitch this gate. The idea man had nothing that passed his own loop test beyond RI-037, which this gate implements.

### 35.6 Decisions

| ID | Decision |
| --- | --- |
| D-R117 | ECU tier table (35.1), including the kei derestriction and electric inverter maps |
| D-R118 | Assists (ABS, TC, stability) are on the spec card and never touch Nerve |
| D-R119 | Hybrid kit (Race, +60 kg, Instant torque, flatness +0.06); EV pack heat at 1.10× stock power (closes L-62) |
| D-R120 | The cockpit layer: hold View + D-pad for boost, valve and map (35.4) |

---

### 35.7 Critic pass

| # | Issue | Size | Fix |
| --- | --- | --- | --- |
| C-1 | A $402 ECU giving +46 SI makes kei derestriction look like an exploit. | **Medium** | Fixed by design: it's the real kei culture, it stays in Class D, and Gate 4's bully tax keeps derestricted keis from farming. Gate 44 caps kei builds. |
| C-2 | A hold layer could fire the notebook by accident. | **Medium** | Fixed: a tap (under 0.25 s) opens the notebook; holding shows the layer's four icons on the dash. Nothing changes until a D-pad press. |
| C-3 | Traction control costing time on high-power cars may confuse new players. | Small | Ledger L-67: Gate 47 shows the TC on/off 0 to 100 on the spec card |

**Verdict:** PASS after fixes C-1 and C-2. L-62 closed.

Progress: 35 of 100 | Ledger: 67 small issues (11 closed) | Next: Gate 36 Tyres.
