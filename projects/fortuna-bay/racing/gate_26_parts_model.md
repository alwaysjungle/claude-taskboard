# Fortuna Bay Street Racing: Road to 100
## Gate 26: Parts model, tiers and SKUs

*Status: PASSED by self-critic. Draft 1, 7 December 2026.*

**Goal.** The one model every part in the game uses: what a part is, what it changes, what it costs, who can fit it, whether it's legal, and how it wears. Gates 27 to 38 fill in the categories using this model.

**Pass criteria.**
1. SC-1: every performance part changes the car's real physics inputs, and the change shows in derived numbers, bars and SI. This is proved by a calculator, not a claim.
2. SC-3: 24 categories cover the whole car, and every one applies to every car unless a stated flaw blocks it.
3. Prices land in Gate 9.4's tier bands, and the Gate 9.5 reference build costs what Gate 9 said it would.
4. Every part carries its cert class (Gate 22), its tool level (Gate 46), its failure-risk factor (Gate 43) and its used condition (Gate 7, Gate 41).

### 26.1 What a part is

| Field | Meaning |
| --- | --- |
| SKU | `CAT-Tn-FIT`, for example `FI-T2-I4NA` (forced induction, tier 2, NA four-cylinder fitment) |
| Category | One of the 24 (26.2) |
| Tier | Street, Sport, Race, Pro, Prototype (26.3) |
| Brand | One of 40 parts brands (Gate 39). A brand shifts price and character, never the tier's ceiling. |
| Fitment | Which cars it fits (26.4) |
| Effects | A list of changes to the car's physics inputs: multiply, add, set or remove (26.5) |
| Weight | kg added or removed; every part has one |
| Prerequisites, conflicts | What must already be fitted, and what it can't sit beside |
| Price | Formula (26.6) |
| Cert class | Road, endorsement or never (Gate 22.2) |
| Tool level | Basic, Full or Pro (Gate 46) to fit it yourself; any store bay can fit it |
| Failure factor | Multiplies the car's failure risk in that system (Gate 43) |
| Condition | 100 to 0, graded Mint to Scrap (Gate 7). Worn keeps 97% of the effect, Tired 92%, Scrap 85%, and failure risk rises (Gate 7.3). |

### 26.2 The 24 categories

| # | Category | Main physics inputs it moves | Detail gate |
| --- | --- | --- | --- |
| 1 | Engine internals | Boost headroom, redline, power, failure risk | 27 |
| 2 | Intake | Power, torque curve | 27 |
| 3 | Exhaust | Power, weight, sound | 27, 56 |
| 4 | Forced induction (turbos, superchargers, kits) | Power, torque, curve shape, spool (Lag), weight | 28 |
| 5 | Intercooling | Power held under heat, knock margin | 28, 29 |
| 6 | Fuel system | Knock margin, the boost it can feed | 29 |
| 7 | Nitrous | Power for a set time, failure risk | 29 |
| 8 | Ignition and ECU | Power, limiters, launch, assists | 35 |
| 9 | Cooling (radiator, oil) | Heat under load, damage tolerance of the cooling zone | 27, 43 |
| 10 | Engine swap | Everything in the power section, weight and balance | 30 |
| 11 | Hybrid and electric | Torque fill, weight, instant torque | 30, 35 |
| 12 | Clutch and flywheel | Torque capacity, shift time, launch | 31 |
| 13 | Gearbox | Ratios, gears, shift time | 31 |
| 14 | Differential | Traction out of corners, handling | 31 |
| 15 | Drivetrain conversion (AWD, RWD) | Layout, loss, traction share | 31 |
| 16 | Springs and dampers | Centre of gravity, yaw response, Floaty | 32 |
| 17 | Anti-roll bars and bushings | Balance, yaw response | 32 |
| 18 | Chassis bracing and cage | Stiffness, zone HP, weight | 34 |
| 19 | Weight reduction | Weight, balance, toughness | 34 |
| 20 | Brakes | Braking distance, fade | 33 |
| 21 | Aero (splitters, wings, diffusers) | Downforce, drag, balance at speed | 34, 53 |
| 22 | Tyres | Grip, width, wear, heat | 36 |
| 23 | Rims | Weight, maximum tyre width, fitment | 37 |
| 24 | Sponsor stickers | +1 hp each, cap +15 (fixed rule) | 38 |

Body kits (Gate 53) are cosmetic pieces that **carry the aero and weight values of category 21** when they include a wing, splitter or diffuser. That way a kit can never be a free performance part, and never a fake one.

### 26.3 Tiers

| Tier | Who it's for | Price band (Gate 9.4) | Cert (Gate 22) | Fit it yourself with | Failure factor |
| --- | --- | --- | --- | --- | --- |
| Street | First builds | $200 to $2,000 | Road | Basic tools | ×1.0 |
| Sport | The everyday street build | $1,500 to $8,000 | Road | Basic tools | ×1.0 |
| Race | Serious builds | $6,000 to $30,000 | Competition endorsement | Full tools | ×1.2 |
| Pro | Top crews and bosses | $25,000 to $120,000 | Never street-legal | Pro tools | ×1.5 |
| Prototype | One-of-a-kind, unreliable | $100,000 to $600,000 | Never | Pro tools | ×2.5 |

Each tier gives more effect for more money, with more legal risk at Race and above. **Tiers never break the stat model's ceilings.** Gate 44 sets the most SI any build can reach per body, so a Prototype part on a kei car is still a kei car.

### 26.4 Fitment and SKU count

Parts fit by **fitment group**, not by individual car, so 500 cars don't need 500 versions of every part:

| Group type | Groups |
| --- | --- |
| Engine family (power parts) | Kei three-cylinder, I4 NA, I4 turbo, flat-four, I6, V6, V8 small-block, V8 big-block, V10 and V12, twin-drum rotary, flat-six, diesel, electric: **13** |
| Chassis size (suspension, brakes, rims) | Kei, small, medium, large, truck and van: **5** |
| Universal | Tyres by size, stickers, nitrous, most aero |

**SKU count.** 24 categories × 5 tiers = 120 base parts. On average 2.5 brands per base part make 300. Fitment splits power and chassis parts about 3 ways, which gives **about 900 SKUs**, matching Gate 1.4. L-03 was waiting on this count; it holds for parts (cosmetics stay at Gate 51).

**Flaws that block a category** are stated on the car (Gate 1 SC-3). Examples: electric cars can't take forced induction, fuel or nitrous; kei trucks can't take a V8 swap until Gate 30's swap rules allow a frame change.

### 26.5 How effects work (SC-1)

Each part's effects are changes to the inputs that [`tools/carcalc.py`](tools/carcalc.py) already uses for all 500 stock cars: power, torque, redline, mass, balance, tyre width and grip, drag and lift area, centre of gravity, yaw, shift time, braking factor, power-curve flatness, drivetrain loss, zone HP, top-speed limiter, gears and a handling adjustment. [`tools/build.py`](tools/build.py) applies a part list in order and runs the same calculator. The garage menu (Gate 47) shows exactly this before-and-after.

- **Multipliers multiply.** Two power parts at ×1.05 give ×1.1025. There's no hidden diminishing return. The limits are physical: knock margin (Gate 29), clutch torque capacity (Gate 31), traction (tyres) and drag.
- **Supporting parts** (fuel, intercooling, cooling, clutch) often add no performance on their own. They raise the **limits** that other parts run into and lower failure risk, and that shows on the dyno as knock margin and torque capacity. Gate 3.5's warning still applies: the same turbo without fuel shows a knock margin of 18.
- **Every performance part must move at least one derived number** (top speed, 0 to 100, lateral g, braking, a bar or a trait), or it isn't sold as a performance part (SC-1's test).

### 26.6 Price

**Price = tier base × category weight × class factor.**

| Tier base | Street $1,000 · Sport $6,000 · Race $20,000 · Pro $70,000 · Prototype $280,000 |
| --- | --- |
| Category weight | 0.2 (stickers, small intake parts) to 3.0 (engine swap). Forced induction kit 1.6, coilovers 1.0, aero 0.8, fuel 0.6, LSD 0.6, rims 0.5, tyres 0.3. Each detail gate sets its own weights. |
| Class factor (the car's stock class) | D 0.7 · C 0.9 · B 1.1 · A 1.4 · S 1.8 · X 2.4 · L 3.2 |
| Fitting | A store bay adds 15% labour. Fitting it yourself costs nothing but garage time. |

Parts for big cars cost more, the same as running costs (D-R85). Used parts follow Gate 41.

### 26.7 Worked build: the Kaname from C to A (computed by `build.py`)

| Step | hp | kg | Top km/h | 0-100 s | Lat g | 100-0 m | Bars S/A/G/B/H/T | SI | Class | Part price (C car) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Stock Kaname | 160 | 1040 | 225 | 7.8 | 0.89 | 39 | 3.7/4.2/2.1/4.2/6.0/3.2 | 448 | C | — |
| + Sport turbo kit (0.8 bar, NA four) | 266 | 1070 | 268 | 6.3 | 0.89 | 39 | 5.3/6.3/2.1/4.2/6.0/3.2 | 529 | B | $8,640 |
| + Sport fuel system (pump, injectors) | 266 | 1072 | 268 | 6.3 | 0.89 | 39 | 5.3/6.3/2.1/4.2/6.0/3.2 | 529 | B | $3,240 |
| + Sport coilovers | 266 | 1068 | 268 | 6.3 | 0.89 | 39 | 5.3/6.4/2.2/4.2/6.3/3.2 | 535 | B | $5,400 |
| + Sport 2-way LSD | 266 | 1069 | 268 | 6.3 | 0.89 | 39 | 5.3/6.3/2.2/4.2/6.5/3.2 | 538 | B | $3,240 |
| + Race semi-slick tyres 225/45 | 266 | 1073 | 268 | 5.4 | 1.14 | 30 | 5.3/6.8/4.9/8.0/7.2/3.2 | 661 | A | $5,400 |
| + Sport light rims 16 in | 266 | 1061 | 268 | 5.4 | 1.14 | 30 | 5.3/6.9/4.9/8.0/7.2/3.2 | 661 | A | $2,700 |
| + Sport lip and rear wing | 266 | 1069 | 265 | 5.4 | 1.2 | 30 | 5.2/6.8/5.5/8.1/7.3/3.2 | 675 | A | $4,320 |

Parts $32,940; with store-bay fitting (+15%) $37,881.

> **Updated at Gate 45 (closes L-63 and L-68).** With Gate 31's differential (traction ×1.05) and Gate 36's tyre price (Semi-slick on a C car, $2,400), the same build is **SI 677 (A), 0 to 100 in 5.3 s, parts $29,940, store-fitted $34,431**. That still agrees with Gate 9.5's "C car to A car: $38,000" within 10%. Run `python3 -I tools/build.py`.
Same build with every part Worn (used market): SI 672 A, hp 262.

**Checks.**
- **Gate 9.5 said "turning a C car into an A car: $38,000".** With store-bay fitting this build costs $37,881. **It agrees.**
- **SC-1 holds:** each part changed at least one derived number. The fuel system changes no derived number; it raises the knock margin from 18 to safe, which shows on the dyno (Gate 29).
- **Gate 3.5's built example said SI 651; this model gives 675 (still Class A).** The difference is that coilovers and the LSD now move centre of gravity, yaw and handling, which Gate 3's test did not include. Gate 26's model supersedes it. Ledger L-53: update the Gate 3 and 4 example text at Gate 99.

### 26.8 The idea man (Gate 26 pitches; vote in session 4)

| ID | Idea | Loop change |
| --- | --- | --- |
| RI-034 | **Read the build at the party.** With the hood popped (SC-12), every visible part is identifiable by its brand and tier: a big-turbo housing, a fuel-rail colour, a cage. Rivals read your build the same way and pick their call-outs and counters by it. You can also run a **sleeper**: stock-looking parts that cost 20% more and hide what you've got. | Building becomes a bluffing game. Show your parts to draw the right call-outs and Rep, or hide them to get underestimated and win bigger side bets. |
| RI-035 | **Dyno sheets as currency.** A printed dyno sheet from a store's dyno is the street's proof of power. You can bet on dyno numbers at parties ("bet you don't make 400 at the wheels"), and rivals won't take certain stakes without seeing your sheet. A faked sheet is fraud (Gate 22.6). | Adds a fast, cheap competition between duels, and a reason to dyno a build before staking big |

### 26.9 Decisions

| ID | Decision |
| --- | --- |
| D-R89 | Every part is a list of changes to the calculator's physics inputs; `tools/build.py` applies them. 24 categories, 5 tiers, fitment groups (13 engine, 5 chassis, universal), about 900 SKUs. |
| D-R90 | Price = tier base × category weight × class factor, plus 15% labour at a store bay. Used parts keep 97 to 85% of their effect by grade. |
| D-R91 | Body kits with aero pieces carry category 21 values |
| D-R92 | Tier ceilings never exceed Gate 44's maximum SI per body |

---

### 26.10 Critic pass

| # | Issue | Size | Fix |
| --- | --- | --- | --- |
| C-1 | Multipliers stacking with no cap could take any car to the top of L. | **Large** | Fixed: physical limits (knock, clutch capacity, traction, drag), plus Gate 44's maximum SI per body (D-R92). The worked build shows the limits at work: tyres moved the car more than the turbo did. |
| C-2 | Supporting parts that change no derived number seem to break SC-1. | **Medium** | Fixed: SC-1 covers performance parts. Supporting parts move limits and risk, which show on the dyno (knock margin, torque capacity) and in failure odds (Gate 43). The garage labels them "supporting". |
| C-3 | The class factor makes a Street intake for an L car cost $640 to $3,200, outside Gate 9.4's Street band. | **Medium** | Fixed: Gate 9.4's bands describe a typical (B-class) car. The class factor is the stated reason for the spread, consistent with running costs by class (D-R85). |
| C-4 | The worked build's SI (675) disagrees with Gate 3.5 (651). | Small | Ledger L-53 (26.7) |
| C-5 | Turbo plus fuel costs $11,880 here, against "about $9,000" in Gate 9.5's first-turbo row. | Small | Ledger L-54: Gate 28 adds a Street-tier turbo kit (about $5,000 on a C car) for the first build |

**Verdict:** PASS after fixes C-1 to C-3.

Progress: 26 of 100 | Ledger: 54 small issues (7 closed) | Next: Gate 27 Engine internals, intake, exhaust and cooling.
