# Fortuna Bay Street Racing: Road to 100
## Gate 36: Tyres

*Status: PASSED by self-critic. Draft 1, 7 December 2026.*

**Goal.** Eight compounds, sizes, wear, heat and rain. Tyres are the single biggest lever in the game, as they are on a real car. This gate makes them a running decision (which set tonight?) rather than a one-time upgrade.

**Pass criteria.**
1. Eight compounds, each with dry grip, wet grip, life, price, off-road effect and cert, computed by [`tools/build.py`](tools/build.py) (`COMPOUNDS`).
2. Tyre prices sit in Gate 9.3's range for street compounds and scale by class.
3. Every compound is the best choice somewhere and the worst somewhere else.

### 36.1 The eight compounds

| Compound | Dry grip (μ) | Wet factor | Nights per set | Price × | Off-road | Cert (Gate 22) | Best at |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Economy | 0.85 | ×0.70 | 12 | 0.6 | — | Road | Nothing; cheap to run |
| Sport | 1.00 | ×0.72 | 8 | 1.0 | — | Road | Every night, every road |
| Performance | 1.08 | ×0.68 | 6 | 1.4 | — | Road | Dry nights, the Ring and the mountain |
| Semi-slick | 1.18 | ×0.55 | 3 | 2.0 | −1 | Endorsement | Dry duels and events |
| Slick | 1.30 | ×0.35 | 1 (per event) | 2.6 | −2 | Track only | Sanctioned dry events; lethal in rain |
| Rain | 0.98 | ×0.92 | 6 | 1.1 | — | Road | Wet nights (Gate 62) |
| All-terrain | 0.86 | ×0.78 | 10 | 1.0 | +2 | Road | Baja races, dirt shortcuts (Gate 32.3) |
| Drag radial | 0.95 (traction ×1.25 in a straight line) | ×0.40 | 4 | 1.8 | −1 | Endorsement | Drag and roll racing (Gate 71) |

**Prices per set.** The class base is the Sport-compound price: D $400, C $1,200, B $2,000, A $3,500, S $6,000, X $10,000, L $14,000. It's multiplied by the compound's price factor. Sport sets run $400 to $14,000, which is Gate 9.3's range. Competition compounds cost more. This **replaces Gate 26's generic weight for tyres**: the Gate 26 build's semi-slicks drop from $5,400 to $2,400, so the C-to-A build costs about $35,600, still close to Gate 9.5's $38,000 (Ledger L-68 updates the Gate 26 table at Gate 45).

### 36.2 Size

Tyre width changes grip through the stat model's width factor (Gate 3: grip × (width ÷ 225)^0.2). Widths are limited by the **rim** (Gate 37): stock rims take up to +20 mm over the stock tyre, and wider rims and widebody kits (Gate 53) allow more.

### 36.3 Wear and heat

- **Wear.** A set lasts the nights in 36.1 of normal racing. Hard sliding (drift, burnouts) wears a set 3× faster. Grip falls 5% in the last quarter of a set's life, and the tread shows it. Running Scrap tyres (Gate 7) risks a puncture.
- **Cold tyres.** Everything is 10% down for the first kilometre. Semi-slicks and slicks are 20% down for 2 km. A duel started from cold is a real handicap, and racers warm up on the way to the pull-off.
- **Overheating.** Sustained sliding for 8 seconds or more costs 8% grip until the tyres cool (30 seconds of clean driving). Smoke is the tell.

**Worked builds: tyres only** (computed by `build.py`):

| Car | Tyres | Lat g dry | Lat g wet | 0-100 s | 100-0 m | SI | Class | Set price | Nights per set |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C-019 Kaname | Economy | 0.8 | 0.56 | 8.1 | 43 | 395 | D | $720 | 12 |
| C-019 Kaname | Sport 225 mm | 0.96 | 0.69 | 7.5 | 36 | 486 | C | $1,200 | 8 |
| C-019 Kaname | Performance 225 mm | 1.04 | 0.71 | 7.4 | 33 | 523 | B | $1,680 | 6 |
| C-019 Kaname | Semi-slick 225 mm | 1.14 | 0.63 | 7.2 | 30 | 566 | B | $2,400 | 3 |
| C-019 Kaname | Slick 225 mm | 1.25 | 0.44 | 7.0 | 28 | 614 | A | $3,120 | 1 |
| C-019 Kaname | Rain | 0.92 | 0.85 | 7.7 | 38 | 463 | C | $1,320 | 6 |
| C-019 Kaname | Drag radial 225 mm | 0.92 | 0.37 | 7.2 | 38 | 468 | C | $2,160 | 4 |
| C-141 Moonrunner | Economy | 0.81 | 0.57 | 7.2 | 42 | 448 | C | $720 | 12 |
| C-141 Moonrunner | Sport 275 mm | 1.0 | 0.72 | 6.2 | 34 | 556 | B | $1,200 | 8 |
| C-141 Moonrunner | Performance 275 mm | 1.08 | 0.73 | 5.9 | 32 | 595 | B | $1,680 | 6 |
| C-141 Moonrunner | Semi-slick 275 mm | 1.18 | 0.65 | 5.6 | 29 | 640 | A | $2,400 | 3 |
| C-141 Moonrunner | Slick 275 mm | 1.3 | 0.45 | 5.4 | 26 | 691 | A | $3,120 | 1 |
| C-141 Moonrunner | Rain | 0.93 | 0.86 | 6.5 | 37 | 521 | B | $1,320 | 6 |
| C-141 Moonrunner | Drag radial 275 mm | 0.95 | 0.38 | 5.6 | 36 | 542 | B | $2,160 | 4 |

**What the numbers say.**
- **Tyres are the biggest lever.** Semi-slicks alone take the Moonrunner from Class C 442 to A 640 (it needs wider rims for 275 mm, Gate 37). Its 0 to 100 drops from 7.3 s to 5.6 s, which the supercharger in Gate 28 could not do. This is the muscle car's lesson, and the garage shows it (SC-5).
- **Every compound loses somewhere.** Slicks are the best dry tyre and the worst wet one (0.44 g). Rain tyres are a C-class tyre in the dry and the best in the wet. Drag radials launch hard and can't turn.
- **Tyres are a nightly decision.** Changing a set at your garage takes one game minute (D-R85 running cost per night). Looking at the sky (Gate 62) and the rumour of where tonight's races are is part of the build.

### 36.4 The idea man (Gate 36 pitch; vote in session 7)

| ID | Idea | Loop change |
| --- | --- | --- |
| RI-043 | **The tyre gamble.** You can carry one spare set in the boot (+25 kg, and it takes up the passenger seat's space). Changing sets at a pull-off takes 2 game minutes, and a rival who sees you swapping to slicks knows what you're planning. | Lets players adapt to weather and venue during the night at a visible cost (weight and a tell), instead of being locked into the garage choice |

### 36.5 Decisions

| ID | Decision |
| --- | --- |
| D-R121 | Eight compounds as in 36.1; tyre prices by class base × compound factor (replaces Gate 26's weight for tyres) |
| D-R122 | Width up to the rim's limit; wear, cold and overheating as in 36.3 |

---

### 36.6 Critic pass

| # | Issue | Size | Fix |
| --- | --- | --- | --- |
| C-1 | Tyres moving a car two classes for $2,400 makes every other part look pointless. | **Large** | Fixed by purpose and cost over time. A semi-slick set lasts 3 nights ($800 a night on a C car), it needs the endorsement, and it's poor in the wet. Power parts last. Gate 44 checks that the best builds need both. The real-world truth (tyres first) is kept. |
| C-2 | Slicks on the street would be legal-looking dominance. | **Medium** | Fixed: track-only cert (cert gap 1.5 per Gate 22.3), 1 night of life, 0.44 g in the wet. |
| C-3 | Gate 26's tyre price is now inconsistent. | Small | Ledger L-68 (Gate 45) |

**Verdict:** PASS after fixes C-1 and C-2.

Progress: 36 of 100 | Ledger: 68 small issues (11 closed) | Next: Gate 37 Rims.
