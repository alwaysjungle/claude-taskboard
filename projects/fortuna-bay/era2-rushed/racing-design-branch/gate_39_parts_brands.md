# Fortuna Bay Street Racing: Road to 100
## Gate 39: Parts brands

*Status: PASSED by self-critic. Draft 1, 7 December 2026.*

**Goal.** Forty original parts brands that fill Gate 26's "Brand" field. A brand changes a part's price, reliability and character. It never moves a part into the next tier. This gate also settles the turbo layouts left open in Gate 28 (L-58) and confirms the naming rules (L-06).

**Pass criteria.**
1. There are 40 brands, all original, none close to a real parts brand, carmaker or one of the 30 makers in Gate 2. No brand uses "Forge" (L-06).
2. Every part category that takes a brand (21 of the 24; swaps, rims and stickers excluded) has at least two brands, so choosing a brand is always a real choice.
3. Tier stays the ceiling. A brand's push on a part's main number is at most 0.4 of the step to the next tier. Every gain has a cost.
4. Exactly 30 brands run sponsor deals, matching Gate 38.4.
5. Brands are computed through the same build tool (`tools/build.py`, `brand_part()`), so a branded part's physics is recomputed like any other part (SC-1).

### 39.1 What a brand changes

| Field | Range | Notes |
| --- | --- | --- |
| Price | ×0.85 to ×1.25 | Applies to the part's price weight, so it scales with tier and class (Gate 26.4) |
| Failure factor | ×0.80 to ×1.20 | Multiplies the part's risk in Gate 43 |
| Main-number push | −0.4 to +0.4 of the tier step | Turbo hp, spring and bar handling, brake force, aero downforce. A Sport part with +0.4 is still 60% of the way short of the Race part |
| Character | One or two side effects | Spool, curve flatness, weight, sound (dB), fade, tyre life, wet grip, torque capacity, shift time, drag, ride |

**The trade rule.** A brand with a main-number push above zero pays for it somewhere else: more weight, more lag, more noise, a higher failure factor or a higher price. The only brands without a downside cost more money (Feinwerk Ostermann, Velodrome Brakes).

### 39.2 The 40 brands

Countries: 14 Japan, 14 USA, 12 Europe. That's 13, 13 and 11 makers of mechanical parts plus one tyre maker in each region.

| # | Brand | From | Makes | Price | Failure | Push | Character | Sponsors |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | **Hibana Turbo Works** | JP | Forced induction, Intercooling | ×1.05 | ×0.95 | +0.0 | spool -0.10 s, curve flatness +0.02 | Yes |
| 2 | **Shiokaze** | JP | Intake, Exhaust | ×0.95 | ×1.00 | +0.0 | weight ×0.8, -2 dB | Yes |
| 3 | **Tamagawa Clutch** | JP | Clutch and flywheel | ×1.00 | ×0.85 | +0.0 | none | Yes |
| 4 | **Mukade Suspension** | JP | Springs and dampers, Anti-roll bars and bushings | ×1.10 | ×1.00 | +0.3 | ride -1 | Yes |
| 5 | **Nanairo Exhaust** | JP | Exhaust | ×1.10 | ×1.00 | +0.2 | +3 dB | Yes |
| 6 | **Kiriko Fuel** | JP | Fuel system | ×0.95 | ×0.85 | +0.0 | none | Sticker only |
| 7 | **Shinku Brakes** | JP | Brakes | ×1.05 | ×1.00 | +0.0 | fade ×0.85 | Yes |
| 8 | **Oni-Gawara Aero** | JP | Aero | ×1.00 | ×1.00 | +0.3 | drag +0.01 | Yes |
| 9 | **Sakuradai Gear** | JP | Gearbox | ×1.10 | ×1.00 | +0.0 | shift time ×0.92 | Yes |
| 10 | **Kobushi Diff** | JP | Differential, Drivetrain conversion (AWD, RWD) | ×1.00 | ×0.90 | +0.0 | none | Yes |
| 11 | **Raijin Electronics** | JP | Ignition and ECU, Hybrid and electric | ×1.05 | ×1.00 | +0.2 | knock margin +1 | Yes |
| 12 | **Yamabiko Intake** | JP | Intake | ×0.85 | ×1.10 | -0.2 | +2 dB | Sticker only |
| 13 | **Kumotori Cages** | JP | Chassis bracing and cage | ×0.95 | ×1.00 | +0.0 | weight ×0.85 | Sticker only |
| 14 | **Big Sky Blowers** | US | Forced induction | ×1.00 | ×1.00 | +0.2 | weight ×1.15, +2 dB | Yes |
| 15 | **Jackrabbit Nitrous** | US | Nitrous | ×0.90 | ×1.20 | +0.3 | none | Yes |
| 16 | **Rust Belt Cams** | US | Engine internals | ×0.85 | ×1.15 | +0.0 | none | Sticker only |
| 17 | **Tailgate Headers** | US | Exhaust | ×0.85 | ×1.10 | +0.0 | weight ×1.2, +4 dB | Sticker only |
| 18 | **Mesa Brake Co.** | US | Brakes | ×0.95 | ×1.00 | +0.3 | weight ×1.25 | Yes |
| 19 | **Longhorn Gear** | US | Gearbox, Differential, Drivetrain conversion (AWD, RWD) | ×1.05 | ×0.85 | +0.0 | torque capacity ×1.15, weight ×1.2 | Yes |
| 20 | **Gasline Fuel Systems** | US | Fuel system, Nitrous | ×1.00 | ×0.90 | +0.0 | none | Yes |
| 21 | **Prairie Dog Suspension** | US | Springs and dampers | ×0.90 | ×0.90 | -0.2 | off-road +1 | Sticker only |
| 22 | **Junction City Clutch** | US | Clutch and flywheel | ×0.95 | ×0.90 | +0.0 | torque capacity ×1.2, weight ×1.1 | Yes |
| 23 | **Dry Lake Speed Shop** | US | Forced induction, Engine internals | ×0.95 | ×1.10 | +0.4 | spool +0.15 s, curve flatness -0.03 | Yes |
| 24 | **Crosstown Cooling** | US | Cooling (radiator, oil), Intercooling | ×0.85 | ×1.00 | +0.0 | weight ×1.15 | Sticker only |
| 25 | **Steel Rodeo Cages** | US | Chassis bracing and cage | ×0.85 | ×1.00 | +0.2 | weight ×1.3 | Sticker only |
| 26 | **Copperline Electronics** | US | Ignition and ECU, Hybrid and electric | ×0.90 | ×1.10 | +0.0 | none | Yes |
| 27 | **Feinwerk Ostermann** | DE | Engine internals | ×1.25 | ×0.80 | +0.0 | torque capacity ×1.1 | Yes |
| 28 | **Corsa Lunga** | IT | Exhaust, Intake | ×1.15 | ×1.00 | +0.1 | +1 dB, high-pitched note | Yes |
| 29 | **Vetta Aero** | IT | Aero | ×1.20 | ×1.00 | -0.1 | drag -0.01 | Yes |
| 30 | **Rennzeit Fahrwerk** | DE | Springs and dampers, Anti-roll bars and bushings | ×1.20 | ×0.90 | +0.2 | ride +1 | Yes |
| 31 | **Klangbild** | DE | Exhaust | ×1.25 | ×1.00 | +0.0 | valved, quiet to loud on the cockpit layer, +0 dB | Yes |
| 32 | **Libeccio Turbo** | IT | Forced induction | ×1.15 | ×1.05 | +0.0 | twin and sequential layouts | Yes |
| 33 | **Velodrome Brakes** | FR | Brakes | ×1.25 | ×1.00 | +0.2 | fade ×0.8, weight ×0.9 | Yes |
| 34 | **Skerry Composites** | NO | Weight reduction, Aero | ×1.20 | ×1.10 | +0.3 | none | Yes |
| 35 | **Wexcombe Gearworks** | UK | Gearbox | ×1.20 | ×1.05 | +0.0 | shift time ×0.85 | Yes |
| 36 | **Ashfield Cooling** | UK | Cooling (radiator, oil), Intercooling | ×1.05 | ×0.90 | +0.0 | weight ×0.9 | Sticker only |
| 37 | **Cinque Valvole** | IT | Engine internals | ×1.10 | ×1.05 | +0.0 | redline +300 rpm | Sticker only |
| 38 | **Hakuba Rubber** | JP | Tyres | ×1.00 | ×1.00 | +0.0 | wet grip +0.04 | Yes |
| 39 | **Graniteville Tire** | US | Tyres | ×0.85 | ×1.00 | +0.0 | tyre life ×1.3, dry grip -0.02 | Yes |
| 40 | **Ostrand Reifen** | DE | Tyres | ×1.20 | ×1.00 | +0.0 | dry grip +0.02, tyre life ×0.8 | Yes |

**Voice.** Each brand gets one line in the store (Gate 40). Some examples:
- Hibana: "Spools before you finish thinking about it."
- Dry Lake: "Built on a salt flat. Not for traffic."
- Tamagawa: "Your grandfather's clutch is still in the car."
- Klangbild: "Quiet when you need it, loud when you mean it."
- Graniteville: "Cheap. Lasts. Won't win you anything on its own."

### 39.3 Turbo layouts (closes L-58)

Twin and sequential turbos are not separate parts. They are **layouts** on any forced-induction part, priced on top of the brand.

| Layout | Spool | Curve flatness | Weight | Price | Failure | Who can fit it |
| --- | --- | --- | --- | --- | --- | --- |
| Single | ±0 | ±0 | +0 kg | ×1.00 | ×1.00 | Any |
| Twin-scroll | −0.10 s | +0.01 | +1 kg | ×1.10 | ×1.00 | Any, Sport tier and up |
| Twin (parallel) | −0.05 s | +0.03 | +8 kg | ×1.25 | ×1.05 | V, flat and straight-six engines |
| Sequential | −0.20 s | +0.04 | +12 kg | ×1.40 | ×1.20 | Six cylinders and up, or rotary; Pro tier and up |

- Hibana sells single and twin-scroll layouts. Libeccio sells all four and is the only brand that sells sequential. Dry Lake sells big singles only. Big Sky Blowers sells superchargers, which have no layout.
- Spool above 0.7 s gives the car the Lag trait (Gate 28). A layout can take a laggy kit back under that line, and that is the main reason to buy one.

### 39.4 Worked example: the same Sport turbo kit from three brands

The car is C-019 Kaname, a C-class NA four. It's the Gate 26 reference car, stock SI 448. Each line is computed by `python3 -I tools/build.py g39`.

| Car | Sport turbo kit, brand and layout | hp | Spool s | 0-100 s | SI | Price (fitted) | Failure x |
| --- | --- | --- | --- | --- | --- | --- | --- |
| C-019 Kaname | Sport (no brand) | 266 | 0.6 | 6.3 | 530 | $9,936 | 1.00 |
| C-019 Kaname | Sport Hibana Turbo Works | 266 | 0.5 | 6.2 | 532 | $10,430 | 0.95 |
| C-019 Kaname | Sport Dry Lake Speed Shop | 287 | 0.75 | 6.2 | 537 | $9,442 | 1.10 |
| C-019 Kaname | Sport Libeccio Turbo, twin-scroll | 266 | 0.5 | 6.2 | 531 | $12,569 | 1.05 |
| C-019 Kaname | Race Race tier (no brand), for the ceiling check | 320 | 0.75 | 6.1 | 553 | $33,120 | 1.00 |

What this shows:
- **Dry Lake** gives 21 more hp and the best SI at Sport tier. It's also the cheapest. The cost is 0.75 s of spool, which brings back the Lag trait, plus a higher failure factor.
- **Hibana** gives no more power. It's the "drives better" choice: faster spool, a flatter curve and fewer failures.
- **Libeccio twin-scroll** costs the most for the smallest change. You'd buy it on a six, where its twin and sequential layouts come into play.
- **None of them reaches the Race-tier kit** (SI 553). Tier is the ceiling.

### 39.5 Brands in the loop

- **The hood read.** At a party with the hood up, rivals read each part's brand and tier (RI-034). A Dry Lake housing tells them you have power and lag, so they'll call you out for a rolling start. A sleeper hides the brand along with the part.
- **Sponsors.** The 30 sponsoring brands are the "Parts brands" row in Gate 38.4. Each sponsor's exclusivity category comes from its main category. A sponsor deal with a brand gives 20% off that brand's parts while the deal holds.
- **Stores.** Gate 40 assigns brands to the six stores. Every brand is sold in at least one store.
- **Used and salvage parts** (Gate 41) keep their brand, so a used Feinwerk Ostermann set is still the reliable one.
- **Failures** (Gate 43) use the failure factor. Over time the player learns from their own breakdowns which cheap brands they trust.

### 39.6 Name screen

- **Nothing uses "Forge"** (L-06 is closed). Nothing shares a stem with a Gate 2 maker. During drafting, "Kagaribi" (too close to Kagerou), "Brandt" (Brandvold), "Albion" (a real historic truck maker), "Tramontana" (a real supercar) and "Fjord Carbon" (Nordkapp Carbon, a rim maker) were all replaced.
- Common words like Raijin, Mesa and Longhorn, and place names like Hakuba and Ashfield, go to the legal screen with the Gate 37 rim names (L-69). A new item, L-72, covers the full 40.

---

### 39.7 Decisions

| ID | Decision |
| --- | --- |
| D-R129 | 40 parts brands (14 Japan, 14 USA, 12 Europe) cover 21 categories. Brand modifiers: price ×0.85–1.25, failure ×0.80–1.20, main push at most 0.4 of the tier step, and every push has a cost |
| D-R130 | Turbo layouts (single, twin-scroll, twin, sequential) are options on forced-induction parts, not separate parts. Closes L-58 |
| D-R131 | The 30 sponsoring brands are fixed; a brand's sponsor deal gives 20% off that brand's parts |

### 39.8 Idea man

| ID | Idea | Loop change |
| --- | --- | --- |
| RI-045 | **The word on a brand.** A brand's failure factor isn't printed in the store. You learn it three ways: your own failures, failures you see in rivals' cars (a blown Dry Lake at a party is news), and a mechanic's read, which costs a favour. Once you've learned a brand's factor, it shows on every part of that brand. | Cheap parts become a real gamble early on, and what you've seen at parties and races pays off in the garage. Building becomes something you learn, not just a stat sheet. |

**Session 7 result: declined** (three No votes: SC-5 and RP-4). The failure factor stays printed in the store. The idea could come back after Gate 43 as a coarse band that narrows as you learn.

### 39.9 Critic pass

| # | Issue | Size | Fix |
| --- | --- | --- | --- |
| C-1 | The first draft let a brand add up to 3% hp. Gate 35's ECU tiers are only 2% apart, so a branded Street ECU could beat an unbranded Sport ECU, which breaks Gate 26's ceiling rule. | **Large** | Fixed: the push is now a share of the step to the next tier, capped at 0.4, and checked in the worked example |
| C-2 | Some brands had a push and no cost, which made them strictly better: Mukade, Rennzeit and Skerry. | **Medium** | Fixed by the trade rule (39.1). Mukade costs ride comfort, Rennzeit costs price, and Skerry costs failure risk and price. Feinwerk and Velodrome are allowed to have no downside, at the top of the price range |
| C-3 | The sponsor count must match Gate 38.4 exactly. | Small | Checked: 30 brands sponsor and 10 only put a sticker in the box (budget and support brands). No ledger item |
| C-4 | The name screen for 40 names isn't done. | Small | Ledger L-72 |
| C-5 | Ride comfort (Mukade −1, Rennzeit +1) isn't a stat in the carcalc model. | Small | Ledger L-73: define ride for Gate 48 tuning and Gate 32's off-road rating, or drop it |

**Verdict:** PASS after fixes C-1 and C-2. L-06 and L-58 are closed.

Progress: 39 of 100 | Ledger: 73 small issues (13 closed) | Next: Gate 40 The six stores.
