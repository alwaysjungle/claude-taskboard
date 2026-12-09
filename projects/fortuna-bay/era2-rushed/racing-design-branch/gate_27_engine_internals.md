# Fortuna Bay Street Racing: Road to 100
## Gate 27: Engine internals, intake, exhaust and cooling

*Status: PASSED by self-critic. Draft 1, 7 December 2026.*

**Goal.** The four categories that build a naturally aspirated engine and support every other one: what each tier does, how engine families respond differently, and the two limits these parts set for everything later: **strength** (how much torque the engine survives) and **cooling** (how much power it can hold under load).

**Pass criteria.**
1. Every tier of every category has stated effects, weight and price under the Gate 26 model, and is computed by [`tools/build.py`](tools/build.py).
2. Engine families respond differently, so the same part is a different decision on a rotary, a turbo four and a big-block.
3. Strength and cooling are defined well enough for Gates 28, 29 and 43 to use them.
4. Every category gives the player a decision beyond "buy the next tier".

### 27.1 Tier tables

| Category (weight) | Street | Sport | Race | Pro | Prototype |
| --- | --- | --- | --- | --- | --- |
| **Intake** (0.3): power | ×1.02 | ×1.04 | ×1.06 | ×1.08 | ×1.10 |
| **Exhaust** (0.5): power · weight · noise | ×1.02 · −2 kg · +3 dB | ×1.04 · −5 kg · +6 dB | ×1.06 · −8 kg · +10 dB (straight-through: track only, Gate 22) | ×1.08 · −12 kg · +14 dB | ×1.10 · −15 kg · +18 dB |
| **Internals** (1.2): power · redline · strength · curve | ×1.00 · +0 · ×1.15 · — | ×1.02 · +300 rpm · ×1.35 · — | ×1.04 · +600 · ×1.70 · peakier (flat −0.02) | ×1.06 · +1,000 · ×2.20 · −0.04 | ×1.08 · +1,500 · ×3.00 · −0.06 |
| **Cooling** (0.4): capacity · weight | ×1.10 · +3 kg | ×1.25 · +4 kg | ×1.45 · +5 kg | ×1.70 · +6 kg | ×2.00 · +7 kg |

Street internals are a **refresh** (new bearings, rings, gaskets): no power, but more strength and a reset of the engine's condition to Mint (Gate 7). Sport and above add forged pistons and rods, cams and a balanced crank.

### 27.2 Engine families respond differently

The family is read from the engine description; there are 13 fitment families (Gate 26.4). Intake and exhaust gains are scaled per family:

| Family | Intake gain | Exhaust gain | Why |
| --- | --- | --- | --- |
| Small NA (I4, I6, V6, kei) | ×1.0 | ×1.0 | The baseline |
| Small forced (turbo or supercharged four and six) | ×0.8 | ×1.5 | A free-flowing exhaust lets a turbo spool and breathe |
| Twin-drum rotary | ×1.2 | ×1.2 | Rotaries love to breathe |
| Flat-six | ×1.0 | ×1.0 | — |
| V8 NA | ×0.9 | ×0.9 | Big-blocks already breathe; they want cams and tyres |
| V8 and V10/V12 forced | ×0.8 | ×1.3 | — |
| Diesel | ×0.6 | ×0.6 | Diesels gain power through fuel and boost (Gates 28, 29), not breathing |
| Electric | — | — | Blocked (no intake or exhaust); EV power comes from Gate 30 and 35 |

**Worked examples** (intake + exhaust + internals at the same tier, store-fitted; computed by `build.py`):

| Car | Family | Tier (intake + exhaust + internals) | hp | Top km/h | 0-100 s | SI | Parts cost (store fitted) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| C-019 Kaname | na-small | Stock | 160 | 225 | 7.8 | 448 | — |
| | | Street | 166 | 227 | 7.6 | 452 | $2,070 |
| | | Sport | 177 | 233 | 7.3 | 462 | $12,420 |
| | | Race | 187 | 237 | 7.2 | 472 | $41,400 |
| C-013 Kurenai S | forced-small | Stock | 250 | 261 | 6.4 | 538 | — |
| | | Street | 262 | 266 | 6.3 | 546 | $2,530 |
| | | Sport | 279 | 272 | 6.2 | 555 | $15,180 |
| | | Race | 297 | 278 | 6.1 | 562 | $50,600 |
| C-141 Moonrunner | v8-na | Stock | 375 | 266 | 7.3 | 442 | — |
| | | Street | 389 | 269 | 7.3 | 447 | $2,070 |
| | | Sport | 411 | 274 | 7.3 | 453 | $12,420 |
| | | Race | 433 | 279 | 7.3 | 458 | $41,400 |
| C-036 Sora 7 Nova | rotary | Stock | 255 | 263 | 6.0 | 568 | — |
| | | Street | 267 | 267 | 5.9 | 576 | $2,530 |
| | | Sport | 286 | 274 | 5.7 | 587 | $15,180 |
| | | Race | 305 | 280 | 5.6 | 594 | $50,600 |

**What the numbers say.**
- **NA power is expensive.** The Kaname gets +17% hp for $41,400 in Race bolt-ons, against +66% for $8,640 from the Gate 26 turbo kit. An NA build is chosen for what it **doesn't** bring: no lag, a higher redline (the Screamer trait at 8,500 rpm and up), lower failure risk, and road-legal through Sport.
- **Power without grip does nothing.** The Moonrunner gains 58 hp at Race tier, and its 0 to 100 time doesn't move: it is traction-limited on stock tyres. Its tyres (Gate 36) come first. The garage shows this before purchase (SC-5), so it's a lesson the player sees, not a trap.

### 27.3 Strength: the torque the engine survives

Every engine has a **strength**: the torque it can make for a full night without stress damage. Stock strength is 1.30× stock torque for NA engines and 1.15× for engines that left the factory with boost (they're already near the limit). Internals multiply it (27.1).

Above strength, every full-throttle second adds **stress** to the engine's condition (Gate 7). The odds of failure follow Gate 43. Strength is shown on the dyno as a line across the torque curve. Gate 28's turbo kits and Gate 29's boost and nitrous are where players cross it.

**Example.** The Kaname's stock 162 Nm has a strength of 211 Nm. The Gate 26 turbo kit makes 300 Nm, which is over strength by 42%. Sport internals raise strength to 284 Nm (still over by 6%), and Race internals to 358 Nm. Gate 26's build was therefore running hot. Gate 29 adds the knock side of the same story.

### 27.4 Cooling: power held under load

**Cooling capacity** is the power the engine can hold at full throttle for more than 20 seconds without heat. Stock capacity is 1.15× stock power. Cooling parts multiply it.

When power is above capacity, engine temperature climbs after 20 seconds of full throttle. For every 10 seconds after that, power drops 5% (the ECU pulls timing) and stress builds. The temperature gauge shows it, and the engine note goes flat as a tell. Easing off for 5 seconds resets it. Damage to the Cooling zone (Gate 7) cuts capacity: Dented ×0.85, Bent ×0.6, Broken means overheating in 60 seconds.

**Why it matters for decisions.** The Night Ring's long straights and the mountain climb punish an over-powered car with stock cooling. Short races (drag, roll) don't. A drag build can skip cooling; a touge build can't.

### 27.5 Noise: loud is a choice

Exhausts add decibels. The car's total noise (stock plus exhaust, induction and nitrous) is shown in the garage.

| Noise over stock | At a party (SC-12) | On the street |
| --- | --- | --- |
| +0 to +5 dB | No effect | No effect |
| +6 to +9 dB | Crowd hype +10% (bigger crowd pot) | Police notice you from 30% farther away (Gate 72) |
| +10 to +14 dB | Crowd hype +20%; the hood-up crowd gathers faster | Noticed 60% farther; noise complaints add heat at your garage after midnight |
| +15 dB and up | Crowd hype +30% | Noticed at double range; on the cert gap as a track-only part |

A quiet car is a stealth car. A loud car makes money at parties and draws cops on the Ring. Valved exhausts (Pro tier and up) switch between the two with a cockpit control (assigned in Gate 35 with the boost controller, RI-037), which is part of why they cost what they do.

### 27.6 The idea man (Gate 27 pitch; vote in session 4)

| ID | Idea | Loop change |
| --- | --- | --- |
| RI-036 | **Engine break-in.** Freshly rebuilt internals (Sport and up) need 150 km of gentle driving before full power: the rev limit sits 1,500 rpm lower until then. Race it before break-in and strength is permanently 10% lower. | Creates a real gap between "the build is done" and "race it tonight": cruise the Ring to break it in (and maybe get flashed while you can't rev), or risk it |

### 27.7 Decisions

| ID | Decision |
| --- | --- |
| D-R93 | Gate 27 tier tables and family gain scaling as in 27.1 and 27.2 |
| D-R94 | Strength: stock 1.30× torque (NA) or 1.15× (factory forced), multiplied by internals; above strength, full throttle adds stress (Gate 43) |
| D-R95 | Cooling capacity: stock 1.15× power; above capacity, −5% power per 10 s after 20 s of full throttle; cooling damage reduces capacity |
| D-R96 | Exhaust noise raises crowd hype at parties and police notice range on the street |

---

### 27.8 Critic pass

| # | Issue | Size | Fix |
| --- | --- | --- | --- |
| C-1 | NA bolt-ons are so poor value against turbos that NA builds die out. | **Medium** | Fixed: NA builds carry distinct benefits (no Lag, Screamer, lower failure, road-legal through Sport, quieter), and Gate 29's knock and Gate 43's failure odds tax forced builds. Gate 44 checks the share of top builds that are NA. |
| C-2 | Strength and cooling are two more hidden numbers. | **Medium** | Fixed: both are drawn on the dyno chart, cooling shows on the temperature gauge, and both have audible tells (a flat note, a knock). Nothing is hidden (RP-4). |
| C-3 | The rotary at ×1.2 on both intake and exhaust could make it the best NA platform. | Small | Ledger L-55: watch it in the Gate 96 simulation. Rotaries pay it back in cooling (Gate 43: they run hot). |
| C-4 | Noise-based police range needs Gate 72's notice model. | Small | Ledger L-56 |

**Verdict:** PASS after fixes C-1 and C-2.

Progress: 27 of 100 | Ledger: 56 small issues (7 closed) | Next: Gate 28 Forced induction and intercooling.
