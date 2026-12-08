# Fortuna Bay Street Racing: Road to 100
## Gate 33: Brakes

*Status: PASSED by self-critic. Draft 1, 7 December 2026.*

**Goal.** Pads, rotors, calipers and lines. These decide how late you can brake once, and how many times you can do it before the pedal goes soft, which matters most on the mountain road's descent (Gate 64).

**Pass criteria.**
1. Tiers move braking distance, weight and fade resistance, computed by [`tools/build.py`](tools/build.py).
2. Brake fade (Gate 3's trait) is a real, readable state with a counter.
3. Brakes are never more important than tyres. The model must say why.

### 33.1 Tier table

| Brakes (weight 0.7) | Street | Sport | Race | Pro | Prototype |
| --- | --- | --- | --- | --- | --- |
| Braking factor | ×0.97 | ×0.94 | ×0.91 | ×0.88 | ×0.85 |
| Unsprung weight | — | −2 kg | −4 kg | −6 kg (two-piece rotors) | −8 kg (carbon-ceramic) |
| Fade resistance (km of hard descent before fade) | ×1.3 | ×2.0 | ×3.0 | ×4.5 | ×6.0 |
| Cert (Gate 22) | Road | Road | Road (brakes are always certifiable) | Endorsement | Endorsement |

**Tyres come first.** Stopping distance is set by grip. Brake parts shorten it only a little on stock tyres: the Kaname goes from 39 m to 35 m with Race brakes, while semi-slick tyres alone take it to 30 m (Gate 26). What brakes buy is **repeatability**: the tenth hard stop on the mountain is as good as the first.

### 33.2 Fade

Every car has a fade distance: the kilometres of hard downhill braking before the pads overheat. Stock values are 4 km for heavy cars (the **Brake fade** trait), 6 km for light ones and 8 km for cars with factory performance brakes. Parts multiply it (33.1).

| Brake temperature | Effect | Tell |
| --- | --- | --- |
| Normal | Full braking | — |
| Hot (80% of fade distance) | Braking ×1.10 (longer) | The pedal goes long; a smell and a faint glow on the rotors at night (the rival sees it too) |
| Faded | Braking ×1.35, and 30% chance of locking a wheel in a hard stop | Smoke from the wheels; the pedal sinks |

Brakes cool at 1 km of fade per 30 seconds of light braking or flat road. **The counter is driving:** short-shifting downhill, lifting early, and engine braking all slow the fade. The mountain road's descent is a battle of fade as much as of speed, and a rival on Race brakes can out-wait you.

**Worked builds** (computed by `build.py`):

| Car | Build | Lat g | 100-0 m | Handling bar | Brake bar | SI | Class | Off-road | Cost (store fitted) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C-019 Kaname | Stock | 0.89 | 39 | 6.0 | 4.2 | 448 | C | 1 | — |
| C-019 Kaname | Sport brakes | 0.89 | 36 | 6.0 | 5.2 | 459 | C | 1 | $4,347 |
| C-019 Kaname | Race brakes | 0.89 | 35 | 6.0 | 5.8 | 465 | C | 1 | $14,490 |
| C-141 Moonrunner | Stock (Floaty, Brake fade) | 0.8 | 43 | 3.9 | 2.2 | 442 | C | 2 | — |
| C-141 Moonrunner | Sport suspension and Sport brakes | 0.8 | 40 | 4.6 | 3.4 | 465 | C | 1 | $13,041 |

### 33.3 The idea man (Gate 33 pitch; vote in session 6)

No pitch this gate. The idea man had none that passed his own loop test (fade on the descent is already the decision).

### 33.4 Decisions

| ID | Decision |
| --- | --- |
| D-R113 | Brake tier table (33.1); fade distance by car (4, 6 or 8 km) multiplied by tier; three temperature states with visible tells |

---

### 33.5 Critic pass

| # | Issue | Size | Fix |
| --- | --- | --- | --- |
| C-1 | Brake parts change stopping distance only a little, which could look like a fake part. | **Medium** | Fixed: SC-1 is met (the Brake bar and distance move), and the main effect, fade distance, is shown on the spec card and tested on the descent (Gate 50's test track has a fade run). |
| C-2 | A wheel locking at random when faded is a hidden die roll. | **Medium** | Fixed: it happens only in the Faded state, which has two clear tells (smoke, a sinking pedal) and a stated chance; ABS-equipped cars (Gate 35) reduce it to 10%. |

**Verdict:** PASS after fixes C-1 and C-2.

Progress: 33 of 100 | Ledger: 65 small issues (9 closed) | Next: Gate 34 Weight, chassis and aero.
