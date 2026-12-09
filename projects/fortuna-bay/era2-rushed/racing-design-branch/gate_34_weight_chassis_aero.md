# Fortuna Bay Street Racing: Road to 100
## Gate 34: Weight, chassis and aero

*Status: PASSED by self-critic. Draft 1, 7 December 2026.*

**Goal.** Three categories that trade against each other: taking weight out, adding stiffness and protection back in, and buying downforce with drag. This gate also settles two loose ends: aero on body kits (D-R91) and frame changes for kei trucks (L-61).

**Pass criteria.**
1. Tiers move weight, yaw, zone HP (toughness), downforce and drag, computed by [`tools/build.py`](tools/build.py).
2. Each category has a cost on another axis, so none is a pure upgrade.
3. `build.py` now reproduces every stock car exactly, including per-car aero and limiter extras: all 500 stock SIs match the roster.

### 34.1 Tier tables

| Category (weight) | Street | Sport | Race | Pro | Prototype |
| --- | --- | --- | --- | --- | --- |
| **Weight reduction** (0.2 / 0.3 / 0.5 / 0.8 / 1.2): mass · yaw · zone HP | −2% · ×0.99 · — | −4% · ×0.98 · ×0.95 | −7% · ×0.96 · ×0.90 (interior out: no passenger) | −10% · ×0.94 · ×0.85 (glass to polycarbonate) | −14% · ×0.92 · ×0.80 (carbon panels) |
| **Chassis bracing and cage** (0.5): zone HP · yaw · mass | ×1.05 · ×0.99 · +5 kg | ×1.10 · ×0.98 · +10 kg | Roll cage: ×1.20 · ×0.97 · +25 kg | ×1.30 · ×0.96 · +35 kg | ×1.40 · ×0.95 · +40 kg |
| **Aero** (0.8): downforce (ClA) · drag (CdA) · mass | −0.15 · +0.01 · +3 kg | −0.30 · +0.02 · +6 kg | −0.50 · +0.03 · +8 kg | −0.80 · +0.05 · +10 kg | −1.20 · +0.08 · +12 kg |

- **Weight reduction costs toughness.** A stripped car crumples. A Race strip takes the passenger seat out, so you can't carry a passenger (a crew member for a team battle, Gate 68, or a date to a party, SC-12). That's a real cost, not just a number.
- **A cage gives toughness back and protects the driver.** With a Race cage or better, a Broken crash zone never injures the driver (Era 2 health). Without one, a big crash can (Gate 43). A cage is also a **competition endorsement requirement** (Gate 22) for Race-tier events.
- **Aero costs top speed.** Downforce only works at speed. It helps fast corners and the mountain's sweepers, and it costs the Night Ring's long straights.

### 34.2 Body kits carry aero (D-R91 confirmed)

A body kit (Gate 53) with a wing, splitter or diffuser uses that piece's aero tier from 34.1, and its weight. Kits without aero pieces are cosmetic and only add their weight. A kit can never be a free performance part, or a fake one.

### 34.3 Kei truck frames (closes L-61)

No frame changes are sold. A kei truck can take a four-cylinder at Race tier (Gate 30), and the swap kit includes the subframe. Anything bigger makes it a different vehicle, which the game doesn't build. The kei truck's identity (Gate 17) is that it's light and silly.

**Worked builds** (computed by `build.py`):

| Car | Build | kg | Top km/h | 0-100 s | Lat g | 100-0 m | Bars S/A/G/B/H/T | SI | Class | Cost (store fitted) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C-019 Kaname | Stock | 1040 | 225 | 7.8 | 0.89 | 39 | 3.7/4.2/2.1/4.2/6.0/3.2 | 448 | C | — |
| C-019 Kaname | Sport weight reduction | 998 | 225 | 7.6 | 0.89 | 39 | 3.7/4.3/2.1/4.2/6.1/3.1 | 452 | C | $1,863 |
| C-019 Kaname | Race weight reduction | 967 | 225 | 7.5 | 0.89 | 39 | 3.7/4.3/2.1/4.2/6.3/2.9 | 456 | C | $10,350 |
| C-019 Kaname | Pro weight reduction | 936 | 225 | 7.4 | 0.89 | 39 | 3.8/4.4/2.1/4.2/6.4/2.8 | 459 | C | $57,960 |
| C-019 Kaname | Sport bracing or cage | 1050 | 224 | 7.8 | 0.89 | 39 | 3.7/4.2/2.1/4.2/6.1/3.5 | 450 | C | $3,105 |
| C-019 Kaname | Race bracing or cage | 1065 | 224 | 7.9 | 0.89 | 39 | 3.7/4.1/2.1/4.2/6.2/3.8 | 450 | C | $10,350 |
| C-019 Kaname | Sport aero package | 1046 | 222 | 7.8 | 0.92 | 39 | 3.7/4.2/2.4/4.3/6.0/3.2 | 454 | C | $4,968 |
| C-019 Kaname | Race aero package | 1048 | 221 | 7.8 | 0.93 | 38 | 3.6/4.2/2.6/4.3/6.1/3.2 | 459 | C | $16,560 |
| C-019 Kaname | Pro aero package | 1050 | 219 | 7.8 | 0.96 | 38 | 3.5/4.1/2.9/4.5/6.2/3.2 | 466 | C | $57,960 |
| C-296 Nordlys | Stock | 1420 | 464 | 3.5 | 1.41 | 27 | 10.0/9.3/7.9/9.6/9.1/4.3 | 918 | L | — |
| C-296 Nordlys | Pro aero package | 1430 | 453 | 3.5 | 1.48 | 27 | 10.0/9.2/8.7/9.7/9.3/4.3 | 940 | L | $206,080 |

**What the numbers say.**
- **Downforce helps a car in proportion to its speed.** On the Kaname, Pro aero gives +18 SI and costs 6 km/h at the top. On the Nordlys hypercar it gives +22 SI (lateral g from 1.41 to 1.48) and costs 11 km/h. Aero is a fast car's part.
- **Weight reduction is undervalued by the bars.** The model's grip and braking ignore tyre load sensitivity, so taking out 104 kg (Pro) gives only +11 SI here. In the full simulation (Gate 96), a lighter car corners and brakes better. Ledger L-66 asks Gate 96 to add tyre load sensitivity and re-check.

### 34.4 The idea man (Gate 34 pitch; vote in session 6)

| ID | Idea | Loop change |
| --- | --- | --- |
| RI-042 | **Passenger seat as a stake and an asset.** A passenger (a crew member, a date from a party, a hired navigator) gives a real benefit: a navigator calls cops and shortcuts on the CB (RI-011), and a crew member can take over for a team-battle leg. They also raise the stakes, because a big crash with them in the car hurts them too, and your standing with them follows. Stripping the seat (Race weight reduction) means racing alone. | Makes the Race strip a decision about how you race, solo or with someone, and gives passengers a gameplay role at parties and in duels |

### 34.5 Decisions

| ID | Decision |
| --- | --- |
| D-R114 | Gate 34 tier tables (34.1); a Race strip removes the passenger seat; a Race cage protects the driver and is an endorsement requirement |
| D-R115 | `build.py` loads every car's per-car extras, so all 500 stock SIs reproduce exactly |
| D-R116 | No frame changes; kei trucks take a four-cylinder at Race tier with the subframe in the kit (closes L-61) |

---

### 34.6 Critic pass

| # | Issue | Size | Fix |
| --- | --- | --- | --- |
| C-1 | The parts code was dropping per-car extras (hypercar aero, limiters), so the Nordlys showed SI 907 instead of 918. | **Large** | Fixed: `car_from_row` merges each car's extras from its data file. Checked: 0 of 500 stock SIs differ. Tables in Gates 26 to 33 used cars with no extras and are unchanged. |
| C-2 | Weight reduction was priced like a performance part ($79,695 at Pro on a C car) for +5 SI. | **Medium** | Fixed: its own weights (0.2 to 1.2) and a yaw benefit. Pro now costs $57,960 for +11 SI. L-66 covers the model's under-valuing of weight. |
| C-3 | Weight reduction undervalued by the stat model | Small | Ledger L-66 (Gate 96) |

**Verdict:** PASS after fixes C-1 and C-2. L-61 closed.

Progress: 34 of 100 | Ledger: 66 small issues (10 closed) | Next: Gate 35 Electronics: ECU, limiters, assists and hybrid.
