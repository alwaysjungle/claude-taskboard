# Street Racing Road to 100: running Decisions list and Ledger

*Updated after every gate. Last rebuilt 8 December 2026, after the director's calls in Gate 99.6.*

## Decisions (the director can veto any)

| ID | Decision | Gate |
| --- | --- | --- |
| D-R01 | 150 raceable cars (120 buyable, 18 rare or hidden, 12 one-offs and rival-only), about 60 trims on top | 1 |
| D-R02 | 300 named rivals | 1 |
| D-R03 | Cars, vans and trucks only. No motorcycles in racing v1 | 1 |
| D-R04 | "Night Stalker" kept as design label; in-game name proposed "the Last Toll" | 1 |
| D-R05 | Units: km/h, hp, kg, Nm | 1 |
| D-R06 | The car rating is called the **Street Index (SI)** to avoid clashing with Era 2's "Kit Rating" | 1 |
| D-R07 | The program's documents live in `/mnt/project-files/racing/`, one file per gate, plus a running `racing_ledger_and_decisions.md` | 1 |
| D-R08 | Every performance part changes the car's real physics values, per car; nothing performance-related is a fake number (SC-1) | 1 |
| D-R09 | The used car and parts markets are living, player-facing systems where the player buys and sells (SC-6, SC-7) | 1 |
| D-R10 | Damage persists until repaired and affects physics; racing is a crime with heat, impound and live police during races (SC-8 to SC-11) | 1 |
| D-R11 | Toughness is not in SI; it shows separately | 4 |
| D-R12 | Seven classes, D to L, at 100-point bands above 400 | 4 |
| D-R13 | Comparable kit means within 25 SI | 4 |
| D-R14 | Rivals' SI is hidden until learned | 4 |
| D-R15 | The player's Nerve is always 1,000; nothing raises it | 5 |
| D-R16 | Nerve never regenerates during a duel | 5 |
| D-R17 | The comeback is Pressure: built only by the trailing car, multiplies Nerve drain only, visible from 50, with five counters | 5 |
| D-R18 | Eight crack types; each rival has one | 5 |
| D-R19 | A "Purist" HUD option hides the bars | 5 |
| D-R20 | Flash is its own button (right bumper), so a challenge is one deliberate act | 6 |
| D-R21 | Assists are visible to rivals; no assist affects Nerve | 6 |
| D-R22 | No minimap during duels | 6 |
| D-R23 | 11 damage zones, 4 damage levels, damage = impact speed² ÷ 20 × mass factor | 7 |
| D-R24 | No oil, fuel or wash chores; wear is serviced only when the player chooses | 7 |
| D-R25 | Six repair options; repair time makes the car unavailable | 7 |
| D-R26 | Damage history follows the car into its title and resale value | 7 |
| D-R27 | Five tiers plus Legend, with Rep thresholds and deeds | 8 |
| D-R28 | Rival refusal by tier gap (two below refuses, three below ignores) | 8 |
| D-R29 | You drop a tier after 7 nights under 80% of its floor; Rep never decays on its own | 8 |
| D-R30 | Every player gets a guaranteed second car from their first named win | 8 |
| D-R31 | Starter lot "Lucky Lot Motors" (working name), six starters $4,000 to $11,000 | 8 |
| D-R32 | Street money is dirty; sanctioned events and sponsors pay clean | 9 |
| D-R33 | Stake bands per tier; challenger proposes, rival can counter | 9 |
| D-R34 | Net kept about 65% after running costs at T3 | 9 |
| D-R35 | Same-rival pay halves on the second win in a night and stops after | 9 |
| D-R36 | Challenge acceptance runs the tier check (Gate 8.2) first, then the SI check (Gate 4.4) | 10 |
| D-R37 | Every car is based on a real-world car (team-only design reference); invented maker, name and badges; no 1:1 design marks | 1 |
| D-R38 | Gate 9 price bands apply to cars of model year 2018 or later; older cars are priced at market value; collectibles marked | 11 |
| D-R39 | Hoshikaze's engine is the original twin-drum (two counter-rotating drum rotors): light, high-revving, thirsty, fragile; wear ×1.5 on engine condition | 11 |
| D-R40 | Stock limiters are modelled where the real reference had one that matters to its role (Daimyo, 180 km/h); a limiter is removed by the ECU (Gate 35) | 11 |
| D-R41 | Each family's makers are each a stand-in for a real maker's role in car culture (team-only label) | 11 |
| D-R42 | Factory tuning-house complete cars are separate roster entries with build plates; they can't be recreated with parts | 12 |
| D-R43 | Hybrid drivetrains (Shinobi Nova) are modelled as one engine with an instant-torque flag; hybrid parts are covered in Gate 35 | 12 |
| D-R44 | New American performance cars may sit up to 50% below their class price band | 13 |
| D-R45 | Ex-police sedans (Marshal) can be bought at police auctions (Gate 21) and scare traffic: traffic AI yields to them 20% more (Gate 61) | 13 |
| D-R46 | Cars from before 1975 get +18% drag area in the stat model | 14 |
| D-R47 | Electric cars: one gear, 95% flat power, the reference's stock top-speed limit, the "Instant torque" trait | 14 |
| D-R48 | Record hypercars (Crucible, Bessemer) are buyable but only through Union Forge's private sale, found at Tier 5 (Gate 21) | 14 |
| D-R49 | No film gadgets on any car, ever (the Sterling 64 is a GT, not a spy car) | 15 |
| D-R50 | Collectibles above the L band ($8M) exist (Centreline $20M); they are sold only at auction (Gate 21) | 15 |
| D-R51 | Real makers' signature emblem animals and shapes are banned in our emblems (horse, bull, rings, three-point star, roundel) | 15 |
| D-R52 | Small cars get a traffic-gap advantage from their real width (no bonus stat), cheap Class D running costs, and high max SI relative to stock | 16 |
| D-R53 | The kei 64 hp factory limit is a stock value that the ECU and engine parts lift | 16 |
| D-R54 | Heavy vehicles: big wakes, mass in contact, traffic presence over 2,400 kg, and their own events | 17 |
| D-R55 | No film liveries on vans (no black-and-red van with a red stripe, no ghost-hunting ambulance) | 17 |
| D-R56 | The idea man pitches RI-nnn ideas; three blind critics vote; adopted = 2+ Yes and no No; a No names a Conflict or Harm | ideas |
| D-R57 | The idea man pitches with every gate from 18; critics vote every 2 to 3 gates | ideas |
| D-R58 | One-offs: never for sale, won by pink slip only, each with a builder and an owner slot | 18 |
| D-R59 | The Last Toll's car is the Black Toll (1,050 hp AWD straight-six, black, no plates, L class stock, geared for 370 km/h) | 18 |
| D-R60 | Drag and drift one-offs are geared short (stock limits 260 to 330 km/h); their power shows in acceleration, not top speed | 18 |
| D-R61 | Each unique rare car exists once per save; its rumour chain recurs until found; find sources never stop producing (patina finds after the pool is empty) | 19 |
| D-R62 | Four restoration paths: running, concours, restomod, leave it, with the costs and values in 19.2 | 19 |
| D-R63 | Kits are five crates; Ishigami crates recur weekly; duplicates are spare parts; crates can be found first by rivals (robbery in transit removed by D-R74, Gate 21) | 20 |
| D-R64 | The roster is complete at 500 cars (C-001 to C-500) and 60 makers (M-01 to M-60) | 20 |
| D-R65 | The loop bar: 1 to 3 pitches per gate, each must change what the player does or decides; dressing gets a No | ideas |
| D-R66 | Roster price = market value M in Mint condition with a clean history. Fair value = M × U × C × K × H × D (21.2). 2018-on cars lose 15% when registered. | 21 |
| D-R67 | Channels: showrooms, CPO, three used lots, private sales, three auction houses, Union Forge's private sale, plus finds, kits and slips. Working names: Motor Row, Harbour Import Yard, Lantern Rooms. | 21 |
| D-R68 | Seven seller types, never labelled. Five inspection levels. "Buy as seen" is always available. Haggling is one offer per visit, and each named fault lowers the floor. | 21 |
| D-R69 | The live market holds 60 to 90 listings: classifieds 25 to 35, notice boards 12 to 18, word of mouth 4 to 8, the three lots 18 to 30, CPO 4 to 8. 10 to 15 new listings appear per game day, and each lives 2 to 10 game days. Rivals buy listings under 85% of fair value. | 21 |
| D-R70 | Flood cap: −10% per extra sale in the same class within 7 game days, floor −40%. Market income stays at about a third of racing income. | 21 |
| D-R71 | Showrooms: clean cash only, X-class by monthly allocation, 60-day warranty voided by mods, finance with a lien and repossession; financed cars can be slipped and the debt stays. Trade-in is credit only, at 70%. | 21 |
| D-R72 | Auctions: impound (where unpaid impounds end up), Trophy Lot (Gate 70) and the collector house (verifies stamps). Live bidding with tells, jump bids, and wallets that follow duel results. A caught forgery creates a fraud record, separate from the Welcher Blacklist (session 2 condition on RI-024). | 21 |
| D-R73 | Installed parts add 30% (private), 10% (trade-in), 50% (crew) or −10% (collector) of their used value | 21 |
| D-R74 | Amends D-R63. Kit crates are not robbed in transit (RI-026 was declined). Rivals can still reach a crate drop first under RI-023. | 21 |
| D-R75 | Amends D-R31: Lucky Lot's starters cost $3,800 to $9,600 (closes L-20) | 21 |
| D-R76 | Street race parties (SC-12): the genre-film party scene, every element with a loop job | 1 |
| D-R77 | Two papers: title (ownership, plate) and cert (certified spec). The garage shows the cert gap before buying (SC-5). | 22 |
| D-R78 | Road cert covers Street and Sport tiers; the competition endorsement adds Race tier at half gap on the street; Pro, Prototype and track-only parts are never street-legal. The cert gap sets stop chance and outcome (22.3). | 22 |
| D-R79 | Titled cars carry personal heat; ghosts (no papers or fake plates) carry car heat and are impounded at any plate check | 22 |
| D-R80 | No-papers routes: Papers crate, find report (10% claim chance), customs duty 15%, slip bill of sale, forged papers (30% detection per check). Fraud record has 3 levels and clears in 60 game days. Racing's dirty-to-clean routes stay below Era 2 laundering (A-09). | 22 |
| D-R81 | Rivals are the city's real gangs in the official Fortuna Bay competition (SC-13); 300 allocated by faction; Strays become freelance wheelmen | 1 |
| D-R82 | The roster table is generated from `roster_cars.csv` by `tools/roster_table.py`; no hand-edited roster tables | 23 |
| D-R83 | Clone rule: same maker, same first-pass stats, price within 1.5×, and no format-relevant raw difference. Real-world twins from different makers are kept. | 24 |
| D-R84 | The street ceiling: above 360 km/h only on the Night Ring's three longest straights. Above 400 km/h counts only in top-speed runs. | 24 |
| D-R85 | Running costs (repairs, tyres, parts) scale with class, never with purchase price. Display rule (from RI-033, session 3): listings, lot patter and the SC-5 before-you-buy line show that car's running cost per night (class plus toughness and wear multipliers); no weekly dashboard. | 24 |
| D-R86 | Class D duels are matched in two sub-bands, D-low under 300 and D-high 300 to 399 | 24 |
| D-R87 | Gate map for 26 to 100 as in 25.5. Formats run 59 to 75, and Gate 74 is the official competition. | 25 |
| D-R88 | The secret top tier: six alien tourists above the great houses; L-class cars, Nerve drains only from being outdriven, Men In Suits as the heat (SC-14) | 1 |
| D-R89 | Every part is a list of changes to the calculator's physics inputs; `tools/build.py` applies them. 24 categories, 5 tiers, fitment groups (13 engine, 5 chassis, universal), about 900 SKUs. | 26 |
| D-R90 | Price = tier base × category weight × class factor, plus 15% labour at a store bay. Used parts keep 97 to 85% of their effect by grade. | 26 |
| D-R91 | Body kits with aero pieces carry category 21 values | 26 |
| D-R92 | Tier ceilings never exceed Gate 44's maximum SI per body | 26 |
| D-R93 | Gate 27 tier tables and family gain scaling as in 27.1 and 27.2 | 27 |
| D-R94 | Strength: stock 1.30× torque (NA) or 1.15× (factory forced), multiplied by internals; above strength, full throttle adds stress (Gate 43) | 27 |
| D-R95 | Cooling capacity: stock 1.15× power; above capacity, −5% power per 10 s after 20 s of full throttle; cooling damage reduces capacity | 27 |
| D-R96 | Exhaust noise raises crowd hype at parties and police notice range on the street | 27 |
| D-R97 | Gate 28 kit and upgrade tables, with family scaling (V8 NA ×0.8 power / ×0.6 torque; diesel ×1.3; electric blocked) | 28 |
| D-R98 | Superchargers give 90% of the turbo's power gain with no lag; anti-lag is Pro and above, turbo only, flames visible at night | 28 |
| D-R99 | Heat soak without an intercooler falls to 92% of boosted power after 10 s. A front-mount sits in the front damage zone; a top-mount is 2 points worse but safe. | 28 |
| D-R100 | Knock margin model and zones as in 29.1; computed by `knock_margin()` | 29 |
| D-R101 | The fixed-rule warning line: "Boost without fuel and forged insides is a rental. The engine is the deposit." It is shown in-world in four places (29.2) and never locks a build. | 29 |
| D-R102 | Five fuel types with margins and nightly costs; fuel is garage stock, never a stop (RP-9) (29.3) | 29 |
| D-R103 | Nitrous: five tiers, a finite bottle, refills only at stores and your garage, track-only cert, knock and stress costs (29.4) | 29 |
| D-R104 | Swap fit table by chassis size and family (30.1); the swap tier sets the kit price (tier base × 3.0 × class factor) | 30 |
| D-R105 | Swaps change power, weight (engine mass difference + 15 kg) and balance (95% front in front-engined cars); computed by `swap()` | 30 |
| D-R106 | Donors come from the world: salvage at 20% of the donor's value, whole donor cars, slips, crate engines (35%, modern families only), EV packs | 30 |
| D-R107 | A swap needs a re-cert (road if same fuel and same or later model year); loses matching numbers; −10% to collectors, +10% to crews for famous swaps | 30 |
| D-R108 | Gate 31 tier tables (31.1); carcalc gains the traction factor `tracf` (default 1.0) | 31 |
| D-R109 | Capacity: stock clutch 1.2× and gearbox 1.3× stock torque, multiplied by parts. Above it the clutch slips (wear ×4) or the gearbox takes stress per shift. | 31 |
| D-R110 | Conversions (AWD, drift RWD, FF to RWD) change layout and loss and are trade-offs | 31 |
| D-R111 | Gate 32 tier tables (32.1); Floaty removed by Sport springs; adjustable from Race | 32 |
| D-R112 | Off-road rating 0 to 10 by body, changed by suspension and tyres; bottoming below 1 on rough surfaces (Underbody damage, momentum loss) | 32 |
| D-R113 | Brake tier table (33.1); fade distance by car (4, 6 or 8 km) multiplied by tier; three temperature states with visible tells | 33 |
| D-R114 | Gate 34 tier tables (34.1); a Race strip removes the passenger seat; a Race cage protects the driver and is an endorsement requirement | 34 |
| D-R115 | `build.py` loads every car's per-car extras, so all 500 stock SIs reproduce exactly | 34 |
| D-R116 | No frame changes; kei trucks take a four-cylinder at Race tier with the subframe in the kit (closes L-61) | 34 |
| D-R117 | ECU tier table (35.1), including the kei derestriction and electric inverter maps | 35 |
| D-R118 | Assists (ABS, TC, stability) are on the spec card and never touch Nerve | 35 |
| D-R119 | Hybrid kit (Race, +60 kg, Instant torque, flatness +0.06); EV pack heat at 1.10× stock power (closes L-62) | 35 |
| D-R120 | The cockpit layer: hold View + D-pad for boost, valve and map (35.4) | 35 |
| D-R121 | Eight compounds as in 36.1; tyre prices by class base × compound factor (replaces Gate 26's weight for tyres) | 36 |
| D-R122 | Width up to the rim's limit; wear, cold and overheating as in 36.3 | 36 |
| D-R123 | Rim construction table (37.1) and the diameter, width and offset rules (37.2) | 37 |
| D-R124 | Twelve rim makers and 140 designs (37.3); names flagged for screening | 37 |
| D-R125 | Chrome and gold rims add party crowd hype (+10%, +15%) and weight | 37 |
| D-R126 | Fixed rule implemented: +1 hp per sponsor sticker, cap +15, applied as hp in the physics and shown on the dyno | 38 |
| D-R127 | Stickers come free with parts and store purchases; deals at four levels with conditions, exclusivity, at most three at once | 38 |
| D-R128 | 45 sponsors: 30 parts brands, the 6 stores, 9 city businesses including three faction fronts | 38 |
| D-R129 | 40 parts brands (14 Japan, 14 USA, 12 Europe) cover 21 categories. Brand modifiers: price ×0.85–1.25, failure ×0.80–1.20, main push at most 0.4 of the tier step, and every push has a cost | 39 |
| D-R130 | Turbo layouts (single, twin-scroll, twin, sequential) are options on forced-induction parts, not separate parts. Closes L-58 | 39 |
| D-R131 | The 30 sponsoring brands are fixed; a brand's sponsor deal gives 20% off that brand's parts | 39 |
| D-R132 | The six stores' places, character, inventories, price factors, money rules and access as in 40.1 and 40.2. Five European brands are sold new only at Atelier Veloce | 40 |
| D-R133 | Street and Sport parts are always in stock and can be phone-ordered to the garage. Race and Pro rotate weekly with Tuesday deliveries. Redline's back room sells Race and Pro for dirty cash with no cert check. Atelier sells Pro for track use with clean receipts | 40 |
| D-R134 | Store standing per store (Walk-in, Regular, Friend, Family) by money spent, never drops | 40 |
| D-R135 | L-02 is closed: "Redline Supply" (a car parts store) and the "Redline crotch-rockets" (a bike crew; racing has no bikes, Gate 1) are kept as canon. Different things in different scenes. Gold Rim Kings' GRK Crown is its house rim line (closes L-69's store link) | 40 |
| D-R136 | Used part value = new price × 0.60 × condition (Good 0.85, Worn 0.65, Tired 0.45, Scrap 0.20) × demand. Engines keep Gate 30's 20% rule | 41 |
| D-R137 | Five ways to buy (shelf, self-pull, swap meet, crew, counterfeit) and four ways to sell (Cathedral, swap meet, crew, Redline trade-in), as 41.2 and 41.3. Flood cap as Gate 21 | 41 |
| D-R138 | Wrecked rivals' cars go to the Junkyard that week with their named parts. Counterfeits come from the Garment District and inspection catches them | 41 |
| D-R139 | Self-pulled parts must race one night before a swap-meet sale. Rebuilds cost 25% of new and take 2 game days | 41 |
| D-R140 | The black market is the Quartermaster's tunnels under the Powderkeg Quarter, from Tier 4, dirty only. Stolen parts are ×0.60 and hot for 2 weeks. Smuggled parts are ×0.90 and have no receipt. Methanol, fake plates, re-stamping, ghost papers and prototype rumours are sold here | 42 |
| D-R141 | 30 prototype parts, each one named and unique with one quirk, from five sources (test programmes 10, Ishigami crates 6, bosses' cars 8, the Lantern Rooms 3, stolen 3) | 42 |
| D-R142 | Prototype parts are never lost from the world: wrecked ones are rebuilt and return to their source, and the Cathedral won't buy them | 42 |
| D-R143 | The alien tourists' cars give no parts, and no alien technology enters the build model (taste call, logged) | 42 |
| D-R144 | Failure model: wear to condition 0 (Gate 7 rates × stress, 43.2) plus chance per system per night (0.15% × grade × tier × brand × layout × over-limit), plus detonation (43.3). Computed by tools/risk.py | 43 |
| D-R145 | Over-strength engine wear is ×5 × (1 + 5 × share over). Gearbox over-capacity stress is 0.5 condition per full-throttle shift × (1 + 10 × share over). Closes L-64 | 43 |
| D-R146 | Every failure has a 3-second tell, and engine, turbo and cooling failures can be saved by lifting, which gives limp mode, a 15% repair and no history mark | 43 |
| D-R147 | Garage risk bands: Safe, Low, High, Rental. Each is the worse of the chance band (<1%, <5%, <25%, more) and the wear band (more than 60 nights, more than 20, more than 3, 3 or fewer) | 43 |
| D-R148 | Build ceiling per car = min(stock SI + body headroom, body cap), never below stock. The headroom and cap table is in tools/ceilings.py PLATFORM. Legends at SI 800 or more get +50 on the cap | 44 |
| D-R149 | Only hypercars and those legends reach L by building (35 cars). Exotics cap at X 899 (taste call, logged) | 44 |
| D-R150 | The ceiling is a visible build budget. The fitter refuses parts past it, and parts never secretly lose effect. Ceilings are judged at the highest-SI setting, and swaps don't move them | 44 |
| D-R151 | 133 factory trims (Kai, Stage One, Leggera, Hot, Trail) priced at car + 70% of the package. Closes L-50 | 44 |
| D-R152 | Gate 9.4's bands are for a Class C car, ×0.78 to ×3.6 by class. Gate 9.5's hours follow the computed builds (Race on an A car $207,000; Pro on an S car $968,000) | 45 |
| D-R153 | The Gate 26 reference build uses Gate 31's differential and Gate 36's tyre price: SI 677, $29,940 in parts. Closes L-53, L-63 and L-68 | 45 |
| D-R154 | Four garage sizes (Lock-up, Shop, Workshop, Crew garage) with the bays, storage, prices and fittings in 46.1. The Long Shed stores collection cars at $100 a week | 46 |
| D-R155 | Tool levels: Basic (included; Street and Sport; 70% repairs), Full ($15,000; Race; 90%), Pro ($80,000; Pro and Prototype; 100%) | 46 |
| D-R156 | A garage is an address: it's where nights start, it can be raided (a front costs 30% more and is harder to find), and rivals learn it at Tier 3 | 46 |
| D-R157 | Every player starts with a rented Lock-up, first week paid (Assumption A-10, for the Era 2 sandbox) | 46 |
| D-R158 | The garage flow: car, category wheel (24 categories in six groups), part on the car in 3D, source, fit, try. Three presses to any part. Parts locker and saved build plans | 47 |
| D-R159 | The before-and-after panel shows SI, physics, bars, traits, build budget, risk band with the warning line, cert gap, running cost per night, brand modifiers, price and money type, and whether you can fit it yourself | 47 |
| D-R160 | The spec card shows TC's 0 to 100 cost (closes L-67) and market value for found cars (closes L-49) | 47 |
| D-R161 | Fitter's suggestion: a safe build plan to a target class and budget, from parts you can get. Optional | 47 |
| D-R162 | The settings table (48.1): each is unlocked by a part, moves a carcalc input and has a stated trade-off | 48 |
| D-R163 | Ride: −3 to +3, from damping, ride height and brand. 3% grip per point on rough surfaces only. Closes L-73 | 48 |
| D-R164 | Three saved setups per car. 1 game minute to change in a garage (plus 20 for gearing). Only tyre pressure and cockpit controls change at a pull-off. SI is judged at the best setup | 48 |
| D-R165 | Dynos at Redline, Neon Two-Stroke and Atelier Veloce ($100 to $400 a pull), a $60,000 dyno cell for Workshops, and a free preview pull on every purchase | 49 |
| D-R166 | One dyno chart carries every limit: strength, capacity, knock, spool, cooling, nitrous, stickers and the risk band, with the pull heard at full sound | 49 |
| D-R167 | Dyno tune: 10% of the ECU price, 1 game hour, +2% hp or +5 knock margin, lost when the ECU or engine changes | 49 |
| D-R168 | The Strip: 2.4 km closed service road in the industrial corridor, after 22:00, $200 a session from Tier 1 | 50 |
| D-R169 | Tests: 0 to 100 and 0 to 200, 400 m, braking with fade, skidpad, lane change, rough section. Ghost and telemetry overlays. No top-speed runs (Gate 66) | 50 |
| D-R170 | Lane-change speed = 60 + 5 × the Handling bar, in km/h. Gate 3's formula stays the bar's definition. Closes L-08 | 50 |
| D-R171 | Respray price = class base (D $400 to L $10,000) × finish (Solid 1 to Chameleon 6). Second colour +40%. Matches Gate 9's range | 51 |
| D-R172 | Paint's loop jobs: a ghost car's respray drops its heat one level (once a week); colour is on the title and must be reported; original paint +5% on rare cars and at the concours; bright finishes are seen from farther at night, matte black from closer | 51 |
| D-R173 | Paint booth: $40,000 add-on for a Shop or Workshop. Panel repairs are 25% of a full respray, except matte | 51 |
| D-R174 | Full wrap price by class from $1,500 (D) to $25,000 (L). Chrome and brushed metal are wrap-only. Fit 1 game day, removal 2 game hours ($300) | 52 |
| D-R175 | Wraps keep original paint underneath, tear at Dented zones (patch 10%), and share paint's once-a-week heat rule | 52 |
| D-R176 | Livery editor: 1,000 layers per side, mirrored, saved designs, printed on a wrap at +20%. 60 ready-made liveries. Sponsor placements show as locked outlines, and house-colour matches are shown before printing | 52 |
| D-R177 | 12 kit makers, 18 styles; every buyable car has at least 3 makers (median 8), and each legend, rare and one-off car has one bespoke period kit. SC-2 passes | 53 |
| D-R178 | Full kit price = class base (D $2,000 to L $40,000) × style (Street 1.0 to Widebody 2.25). Pieces 30% each | 53 |
| D-R179 | Widebody: +18 kg, drag +0.02, tyre width limit +40 mm over the rim. Vented bonnet +5% cooling; carbon bonnet −8 kg; off-road kit +1 off-road rating | 53 |
| D-R180 | Headlights in four tiers from Street to Pro, setting sight distance on unlit roads (60/100 m stock up to 140/230 m). High beam dazzles the car in front. Non-white or amber colours are cert gap 0.25 | 54 |
| D-R181 | Running dark: 15 m sight, police notice −50%, rivals see you only within 30 m; illegal | 54 |
| D-R182 | Underglow $800 to $6,000: crowd hype at parties, police notice +20% when on, cert gap 0.25 when fitted | 54 |
| D-R183 | Tint: Light (legal), Dark (−25% sighting heat, cert gap 0.25), Limo (−50%, cert gap 0.25, +10% stop chance) | 54 |
| D-R184 | Gauge pod ($600) and Race digital dash ($3,000) bring Gate 43's engine, turbo and cooling tells 1 s earlier (4 s). Boost gauge $200 | 55 |
| D-R185 | Seats: Sport bucket −6 kg; Race seat and harness −10 kg and halves the chance of driver injury, with a Race cage removing it | 55 |
| D-R186 | Retrim price = class base (D $1,000 to L $20,000) × material (Cloth 1 to Bespoke 2.5). Originality −3% at the concours for non-factory materials. Interiors never need cleaning | 55 |
| D-R187 | 218 engine voices (one per engine in the roster), with induction, exhaust, transmission and anti-lag layers that change with parts | 56 |
| D-R188 | Every gameplay sound has a visual or caption fallback (56.2), on by default | 56 |
| D-R189 | Tone is a free $300 choice with no performance effect. Pops-and-bangs map $500 (+2 dB, exhaust wear ×1.1). Sleeper exhaust caps noise at +5 dB. A loud car running dark is still heard | 56 |
| D-R190 | Crew garage people: a head mechanic ($8,000 a week), up to 3 mechanics ($5,000), up to 3 wheelmen ($15,000, hired from the 13 freelance wheelmen after beating them) and a lookout ($3,000). No passive income | 57 |
| D-R191 | The crew garage is the entry to team battles (Gate 68) and lets the player host one party a week, taking the host share and raising raid risk | 57 |
| D-R192 | A crew garage can only be bought in a district where the player's faction standing isn't hostile (Gate 79) | 57 |
| D-R193 | Phase 4 passes integration. Gate 44's ceilings follow Gate 4.2 (corrected during Gate 46) | 58 |
| D-R194 | Every format is defined by eight fields: venue, field, Nerve, finish, matching, stakes, found by, heat | 59 |
| D-R195 | The format table in 59.2: nine formats and when each opens. Pink slips and the Blacklist are stakes, and the official competition is a season, not formats | 59 |
| D-R196 | Nerve with more cars: each car drains only its neighbours ahead and behind, Pressure builds only on the car ahead, a crack is a DNF, the first over the line wins | 59 |
| D-R197 | Top-speed runs and standing drag have no Nerve because they're measurements; roll racing does (RP-1's exception, stated) | 59 |
| D-R198 | Flashing: tap within 50 m to challenge at the default stake, hold for the stake wheel. Answers: flash back (accept), hazards (counter), nothing for 5 s (refuse). Line up side by side, optional start ritual, and the challenger's throttle starts the duel | 60 |
| D-R199 | The six Night Ring pull-offs always hold racers from your tier and the one above, 22:00 to 04:00 (the EX-8 guarantee) | 60 |
| D-R200 | Call-outs by flyer, phone (Tier 2), garage (Tier 3), revenge and CB. Answer by turning up; a no-show costs a little Rep and gets sprayed under an overpass, nothing more | 60 |
| D-R201 | Parties: found through flyers and rumours, entry by tier, hood up on arrival, races by walking up and revving or by the promoter's board, crowd pot on every race, raids possible | 60 |
| D-R202 | Traffic density by hour: Heavy 8 per km (22:00 to 00:00), Medium 5 (00:00 to 02:00), Light 3 (02:00 to 04:00); sections ±50%. Pull-off tiers follow the same schedule. EX-3 is met for each tier in its hours | 61 |
| D-R203 | Traffic mix and behaviour: signals 1.5 s ahead, brake lights 0.5 s ahead, flinches never cross a lane, no traffic acts for or against a racer, no spawning in sight | 61 |
| D-R204 | The Night Ring's needs for the map program (61.5) | 61 |
| D-R205 | Five weather states (Dry, Damp, Rain, Storm, Fog) with grip, sight and traffic factors as in 62.1. Storm aquaplaning for wide Slicks and Semi-slicks above 200 km/h. Assumption A-11 | 62 |
| D-R206 | Weather is forecast (right 3 nights in 4), changes one step at a time after 10 game minutes of signs, and never changes during a duel | 62 |
| D-R207 | Moon: ±20% unlit-road sight. Racing hours 22:00 to 04:00, dawn until 05:30, no street duels in the day | 62 |
| D-R208 | The Night Ring has 12 sections totalling 30 km (63.1), with traffic factors, 6 pull-offs no more than 5.8 km apart, and 7 big views | 63 |
| D-R209 | D-R84 refined: speeds above 360 km/h are *held* only on the 3 long straights. Outside them the Ring has a bend of radius 250 m or tighter (or a toll) at least every 1.2 km, which caps even the best aero build near 330 km/h. L cars may touch 360 briefly between bends, at traffic's risk | 63 |
| D-R210 | A Ring duel has no finish line and ends only by Gate 5.7. An exit during a Ring duel is a bail. Off-ramps are for cruising, city duels and escaping police | 63 |
| D-R211 | Section times (RI-006): timed in racing hours, clean runs only, two lines per board (house and street), crossed out at the overpass's shoulder bay, a call-out from the faction, resprayed 0.5% faster only if their best driver can beat it | 63 |
| D-R212 | Wheels with flowers (RI-012): 7 on the Ring, visible from 300 m. Lifting within 150 m waives "lift in the open" for both cars and earns Kuro-Kai standing once per wheel per night. Keeping your foot down while they lift means 3 nights of refused flashes | 63 |
| D-R213 | City duels: the finish point is a skyline landmark named at the line-up. Straight-line distance 1.5 to 3 km for Tiers 1 to 3 and 3 to 5 km for Tiers 4 and 5. A crack ends it first; otherwise the first to the landmark wins | 63 |
| D-R214 | Route choice (RI-041): the car in front picks the road. The gap is measured along the leader's path, or by road distance left when the follower leaves that path (then there's no Pressure). Streets are tagged smooth, rough or dirt, and bottoming uses Gate 32.2's values. The AI follows the four route rules in 63.6 | 63 |
| D-R215 | Touge courses: the lower climb (5 km), the upper descent (5 km), the far side (4 km) and the full descent (12 km, boss runs only), each finishing at a visible landmark | 64 |
| D-R216 | A touge is two runs, lead and chase, with roles swapped. The challenged driver chooses the first role. Nerve carries over between runs with no regain; brakes cool on the untimed drive back. The long haul clock runs per run | 64 |
| D-R217 | Scoring: a run goes to the chaser if they pass and hold the lead or finish within 1.0 s, otherwise to the leader. Two runs win; at one each, more Nerve left wins. A crack, wreck, bail or cops ends the touge at once (5.7). Boss runs are one full descent, side by side, crack only | 64 |
| D-R218 | Touge Pressure (closes L-14): within 60 m 1 per second, within 15 m through a bend 4, later braking 10, showing the nose 15, and draft only on the climb. Landing and counters as Gate 5.4, without the traffic counter | 64 |
| D-R219 | Mountain dangers: unlit (Gate 54 sight, moon ±20%), fog on about 5% of nights, visible rail gaps where a car goes over and is disabled with a doubled tow, about one oncoming car per 5 km (called by lookouts on crew nights), 5 wheels with flowers | 64 |
| D-R220 | Who and heat: the four pass crews by tier, the Touge Drift Kings, and anyone from Tier 3. No patrols; three race nights in a row bring a roadblock at the foot, with a visible tell | 64 |
| D-R221 | RI-058 built (64.5a): +40 m sight for a chaser within 60 m on unlit roads; the leader may go dark for at most 4 s with a 20 s wait, using D-R181's values, with no Nerve effect of its own; tail lights going out are the tell; a dark chaser builds no Pressure | 64 |
| D-R222 | Three kinds of sprint: the crew sprint (fixed route through the host's turf, 4 to 8 km), point-to-point (open route to a landmark, 3 to 6 km straight-line) and the Ring sprint (3 to 5 sections, 7 to 14 km). Tier 4 and up use the long end of each range so every class gets at least 2 minutes | 65 |
| D-R223 | Race order is remaining road distance to the finish (along the route on fixed routes). Neighbours and drains follow that order; Pressure needs the car directly ahead within 60 m on the same road. Places aren't shown during the race; the HUD shows the two neighbours' Nerve bars | 65 |
| D-R224 | Crew sprint routes are shown by a flare and a crew member at every turn, visible from 150 m. Passing more than 30 m from a flare is off route, counted as a bail | 65 |
| D-R225 | City traffic uses D-R202's densities by hour, cruising at 50 km/h. Lights cycle in view, cross traffic goes only on its green, running a red puts you in cross traffic. One-way streets use the wrong-way drain | 65 |
| D-R226 | Sprint ends follow Gate 5.7 per car; there's no long haul in formats with a finish line. The pot is one tier stake per car: with 5 or 6 cars second gets 1.5× and the winner the rest; with 3 or 4 the winner takes all. Crowd pot and event purses on top | 65 |
| D-R227 | Top-speed venues: the Ring's three long straights (flying start, trap in the last 100 m, Tier 3, Light hours) and the Long Road (12 km desert straight, 8 km run-up, trap at km 8, Tier 4, hosted by the Baja Trophy Raiders with the Cártel del Eclipse's money). Assumption A-12 | 66 |
| D-R228 | One run per driver per event (RP-7), lowest rated SI first, a 100 m trap averaged to 0.1 km/h, ties within 0.5 km/h. Class runs by rated SI, plus an Unlimited run on the Long Road. 1-on-1 bets are one run each | 66 |
| D-R229 | Dangers without Nerve: Ring traffic (a hit is a wreck and a void run), the Bay Bridge's crosswind, the Long Road's dark (edges lit by the hosts' parked cars every 500 m), lift above 300 km/h for lift-bodied cars, and engine wear of 0.2 nights per run | 66 |
| D-R230 | Top-speed prep: long gearing (a saved setup, 20 minutes), low-drag aero, limiter removal by ECU, fresh engine parts. The dyno and test track show the predicted top speed for each setup | 66 |
| D-R231 | The Long Road Unlimited record starts with the Eclipse; taking it brings a magazine mention and an Eclipse call-out | 66 |
| D-R232 | Circuit venues: the Box Yard (docks, 2.2 km), the Foundry (industrial corridor, 3.0 km), the Spiral (car park, 1.2 km) and block circuits on faction turf (1.5 to 2.5 km). Laps set so a race runs 3 to 8 minutes | 67 |
| D-R233 | Circuits: up to 8 cars by class band, a reverse grid by rated SI, neighbour Nerve ordered by laps then distance, lapped cars treated as traffic, ram rules between racers, no long haul, D-R226's pot, raids not patrols | 67 |
| D-R234 | Set pieces: a moving hazard on a visible fixed cycle (carrier, freight train, ramp barrier, tram), never triggered by the player's position. A near miss with it counts as a traffic near miss | 67 |
| D-R235 | Drift battles: 1 to 1.5 km courses with 3 to 5 clipping points, two tandem runs with roles swapped, Nerve carried over. Needs rear drive (or conversion), a Race LSD and stability control Off or Sport to be competitive. Half a night of rear tyre life | 67 |
| D-R236 | Drift Nerve replaces the gap table: chaser within 3 m at 30° or more drains 10 per second (18 within 1.5 m); the leader drains a chaser who falls 10 m or 20 m back (6 or 15 per second) and 30 for each clip the chaser misses; straightening costs 25, a spin 400; a kiss costs nothing. No Pressure. More Nerve left after two runs wins; the judges announce it | 67 |
| D-R237 | Two ways into team battles: ringer from Tier 3 (a faction's third seat, by call-out, a third of the team stake, standing up and down, one ringer seat per faction pair per week) and captain from Tier 5 (you plus two wheelmen from a crew garage; wheelmen paid wages only). The player's crew isn't a faction | 68 |
| D-R238 | Ring team battles: six cars, three rows of two from a pull-off. Neighbours are the nearest opponents, teammates skipped and never drained. A teammate between you and an opponent stops their Pressure. A crack costs each surviving teammate 100. The last team with a driver running wins. Long haul applies | 68 |
| D-R239 | Orders by headlights and horn: tap Flash = Push, double-tap = Shield me, Horn = Free. Wheelmen acknowledge with a hazard blink and follow orders by their profile. Faction captains use the same signals | 68 |
| D-R240 | Mountain team battles: three single-run touge pairings with running orders revealed at the line, the home team leading runs 1 and 3, D-R217's run rule, 2 of 3 wins, about 8 minutes | 68 |
| D-R241 | Team stakes: three tier stakes a side, winner takes all, a ringer takes a third. No pink slips in team battles | 68 |
| D-R242 | Slips inside ±50 rated SI by the stake wheel. From 51 to 100 apart, only as "slip plus": the stronger car adds cash at 1% of the weaker car's value for each SI point over 50. No slips over 100 apart. 1-on-1 formats only. Liened cars, loaners and sacred cars can't be staked | 69 |
| D-R243 | The slip covers the car as raced, with parts, damage, history and papers. Stored parts, other cars and setups aren't on it. A slip voids the warranty | 69 |
| D-R244 | After the race: the keys at the finish; the winner takes the car or strips two parts (RI-047: value no more than the car's, stock parts refitted, mercy once per rival per car, a friendly rematch with a stake). The second car is delivered for $300 (free with a crew member) or goes to the Long Shed | 69 |
| D-R245 | Sacred cars (RI-010): about 1 in 30 named rivals. Learned from the notebook and refusals. Taken only through a debt; doing it costs 7 nights of refused flashes from every crew and 10% Rep, and that rival never races you again | 69 |
| D-R246 | The loaner: with no raceable car and too little clean cash for the cheapest used car, the Lock-up landlord lends a tired D-class car that can't be staked, sold or modified, returned once you own another car | 69 |
| D-R247 | Rival slip rules: offers in 10% / 20% / 30% of flashes at Tiers 3 / 4 / 5; accepts within +20 SI unless sacred or a slip was lost in the last 3 nights; AI winners take the car unless it's two classes below their main car, then strip the two most valuable parts | 69 |
| D-R248 | When a rival welches: chase and box them (under 20 km/h within 5 m for 5 s) for the keys and +50% Rep, or the Club's repo takes the car within 3 nights to the Trophy Lot, collected for $500. A winner always gets the car | 70 |
| D-R249 | Welch chances: great houses 0%, wildcards 2%, highway gangs 5%, low-tier circus 15% (Rugpull Boyz 40%), doubled for a past welcher | 70 |
| D-R250 | A player who welches: Rep to the tier floor, no named rival or faction races them, parties refuse them, and a two-car repo crew (one tier up, the white lantern mark) hunts the car on the street, never in a garage. It lasts until cleared | 70 |
| D-R251 | Clearing: hand the car over plus a 10% fine, or pay the winner 1.5× market value, or be caught and wait 7 more nights. A cleared welcher's record halves slip offers for 30 nights; a second welch bars them from the official competition for the season | 70 |
| D-R252 | The Trophy Lot: seized cars held 14 days for their winners, dead racers' cars, a monthly dirty-cash auction, the monthly concours (RI-020: originality, condition, history; +5/10/15% value; showing a slip-won car brings a call-out) and the Blacklist board | 70 |
| D-R253 | Standing drag: 400 m on El Barrio's drag avenue, a flag-drop start, a foul start if rolling more than 0.5 m before the drop, the challenged driver picks the lane (the left lane's patched manhole at 120 m), a burnout adds up to 10% launch traction, first to the line wins, times and trap speeds recorded, no Nerve | 71 |
| D-R254 | Bracket nights: dial-ins, the slower dial-in starts first by the difference, breaking out loses (the smaller breakout wins if both break out), no SI band. Thursdays, Sundays and at parties | 71 |
| D-R255 | Roll racing: three horns, foul if more than a car length ahead before the third. Tiers 1 and 2 from 60 km/h over 1 km; Tier 3 and up from 100 km/h over one of the Ring's long straights in Light hours. Gate 5's Nerve applies; first to the finish or a crack wins; no long haul | 71 |
| D-R256 | Drag and roll matching by rated SI with no giant-killer bonus. Slips allowed. A standing drag counts as 0.05 nights of engine, clutch and drivetrain wear | 71 |
| D-R257 | Heat 0 to 100 in five levels (Cold, Warm, Hot, Wanted, Burning). Racing feeds heat up to 79; at 80 the Era 2 wanted system takes over. Gains and losses as 72.1. Heat is read on the phone, the CB, the plate checks and the radio, never the HUD | 72 |
| D-R258 | The notice model: 150 m lit and 80 m unlit, multiplied by noise, flames, paint, underglow and running dark, held between ×0.4 and ×3. Lights on means a patrol saw you (closes L-56, L-57, L-87) | 72 |
| D-R259 | Patrols (3% of traffic; a quarter unmarked at Hot), speed traps at on-ramps and tunnel exits, and roadblocks at the tolls at Wanted. Traffic yields to police-looking cars, including ex-police Marshals (D-R45), as a stated trait | 72 |
| D-R260 | Police in a race chase the nearest racer. A race goes on during a chase. A stop of either car ends a duel with no result and stakes held over; in multi-car formats only the stopped car is out. Stops by boxing (under 20 km/h within 5 m for 5 s) or pulling over. Getting away takes 20 s out of sight, 10 s in a tunnel | 72 |
| D-R261 | Stops: base chance by heat (2 / 5 / 10 / 20%), times the cert gap factor, +10 points for Limo tint, ×1.5 for a model under crackdown. Fines by heat, bribes at 1.5× below Wanted, dirty cash over $5,000 seized at Hot and above, impound for a gap over 5, a ghost plate, Wanted or an earlier flight | 72 |
| D-R262 | Raid chances and tells: parties 10% (+5% per other party on the turf that week), closed sites 8%, the drag avenue 6% a night, the Long Road 5%, the mountain roadblock after three nights, garages 10% a night at Wanted (halved for a front), each with a visible or audible warning | 72 |
| D-R263 | Impound: $300 tow, $100 a day, the heat fine and a cert check; auctioned after 14 unpaid days; ghosts never released. Crackdowns: 3 logged races in a week puts a model under a 2-week crackdown | 72 |
| D-R264 | Secret races (Tier 3 and up): a base format plus one condition, told at the meeting point: lights out, closed district, storm run, the tunnels, ghost plates. No contraflow races. Found through rumours, never markers. Purses 3 to 10×, dirty | 73 |
| D-R265 | Dark races (Tier 4 and up, one a week): contact allowed (Ram drains and the ram Rep penalty waived, damage applies), always for slips or cars, no crowd, no lookouts (sirens only, about 20 s), 10× purses and sometimes a prototype part. The host enforces welches with a contact-allowed chase | 73 |
| D-R266 | EX-8 by tier: Tiers 1 and 2 by rumours, sightings and the pull-offs; Tier 3 and up with 1 or 2 secret races a night; Tier 4 and up with a dark race a week | 73 |
| D-R267 | Crowds at races: behind cones and parked cars; they always clear in time; hitting their parked cars costs damage and host Rep. No crowd at dark races | 73 |
| D-R268 | Crowd pot = stake × 0.40 × (1 + hype), hype capped at +60%: noise +10/20/30%, hood up +10%, underglow on +10%, a burnout +10%, a finish within 0.5 s +20%, a crack in front of the crowd +10% | 73 |
| D-R269 | Three stages: play-ins (Nobody, Regular; the 9 circus gangs and 4 highway gangs), playoffs (Known, Feared; the wildcards, mid tier and the top 4 play-in teams) and the championship (Name on the Wall, Legend; the six great houses). The player's tier sets their stage from the next season. The top 4 play-in teams go up and the bottom 4 playoff teams go down; the great houses never drop | 74 |
| D-R270 | Two tables: drivers (anyone, including the independent player) and teams (factions; ringers score for their faction). Entry needs a titled car and a fee of 5 to 10% of the purses; Blacklisted players can't enter. "Club events" are sanctioned by the Peninsula Club, not the law | 74 |
| D-R271 | A round is a party night with three events: a multi-car opener, an 8-driver knockout bracket and the host's main event (the hosts' specialities in 74.3) | 74 |
| D-R272 | Points: 10-7-5-3-2-1 in multi-car events; brackets 10 / 7 / 5 / 2; team battles 10 to each winner and 3 to each losing driver still running. A raid voids the events not yet run; missing a round costs nothing | 74 |
| D-R273 | A season is 6 rounds, one a game week, then an off week with the Club's awards night. Stage champions get 20× the tier stake, a title and 25% of their tier's Rep band; second and third get 8× and 4× | 74 |
| D-R274 | Winning the championship drivers' title, or Name on the Wall plus the rumour chain, leads to the tourists' race (SC-14, Gate 86). The Last Toll stays separate | 74 |
| D-R275 | Gate 5's rules hold everywhere except the changes listed in 75.3. Any later gate that changes a Gate 5 rule adds a row to that table | 75 |
| D-R276 | Phase 5 is complete: 10 formats across Gates 63 to 71, police and heat (72), secret and dark races and the crowd (73), and the official competition (74) | 75 |
| D-R277 | Every gang in the briefing fields a racing team, including all seven mid-tier factions. Troop 66 never races (hard limits). Bike gangs don't race. Men In Suits race and also police the tourists' races | 76 |
| D-R278 | The 300 rivals by faction and tier as in 76.2: 51, 50, 67, 77 and 48 in Tiers 1 to 5, plus 6 tourists and the Last Toll | 76 |
| D-R279 | Ranks: members, lieutenants (about 1 in 5), one team leader per faction (plus 3 more pass crew leaders) and 6 house bosses, with Gate 8.3's Rep multipliers | 76 |
| D-R280 | Faction ride pools are filtered from the roster by `tools/rivals.py`. A car fits a tier if it's no faster than the tier stock and its Gate 44 ceiling reaches the tier. The Rugpull Boyz race only at Tier 2 | 76 |
| D-R281 | The rival record (76.5): Nerve and skill ranges by tier, crack leanings by group (76.6), weather from the build, about 10 sacred cars, slip and welch rules from Gates 69 and 70, turf and hours, plates, recognition and barks | 76 |
| D-R282 | Gate 8's deeds reworded for SC-13 (76.7). Closes L-95 | 76 |
| D-R283 | The circus's shared rules: Fold, Ram and Spite cracks; Tier 1 and 2 Nerve and skill ranges; Heavy hours; 15% welching (Rugpull Boyz 40%); no weapons in a race or at a Club event | 77 |
| D-R284 | The nine teams' rides, leaders and lieutenants as in 77.2. Members are named in Gate 87 | 77 |
| D-R285 | Quirks: the Moms carpool (block for each other by a readable rule), the Tóxicas' feud with the Moms (7 nights of refusals for driving for the other side), the Rugpull lien (1 in 3 slip wins voided, half value paid by the Club), Alpha Swole's double-stake rematch within 2 nights, the Iron Hogs' rough roads, the Trailer Park's dirt home rounds, the Scrappers' High-band cars, the Tweakers' part theft (once a week, with a tell, recoverable), the LARPers' code (never ram; ram one and they never race you again) | 77 |
| D-R286 | Hard limit: no child is ever in or near a racing car | 77 |
| D-R287 | The highway gangs' shared rules: Fold, Bolt and Spite cracks; 5% welching; turf on the avenue and the Ring, plus the summit car park (Drift Kings) and the desert edge (Baja); no likeness to the films they echo | 78 |
| D-R288 | The four gangs' rides, leaders and lieutenants as in 78.2 | 78 |
| D-R289 | Quirks: 2F2F's underglow (patrol notice ×1.2 in their duels) and nitrous purge tell 2 s before a burst; the Wreckers race only roll, drag and Ring duels, with contact fear 0.5; the Drift Kings refuse drift battles from cars without rear drive and a Race LSD; the Baja Raiders' standing decides access to the Long Road | 78 |
| D-R290 | One faction standing shared with the Era 2 gang system, −10 to +10, in five levels (Hostile, Wary, Neutral, Respected, Ally). Racing can move it between −8 and +6, by at most 1 per faction per night, except welching and taking a sacred car (−3 at once) | 79 |
| D-R291 | Ordinary racing changes no standing. The choices in 79.2 do, each with its size | 79 |
| D-R292 | Standing's effects on racing by level (79.3). The Club admits every titled car to Club events whatever its standing | 79 |
| D-R293 | The way back: 1 toward Neutral every 2 game weeks without offence (to Wary at best), tribute of 5× the tier stake through the Club for +1 once a week, and ringer seats from Wary | 79 |
| D-R294 | Racing turf: the great houses' grounds and the drag avenue are fixed; the Ring's six pull-offs and the city meets are contested each season by the teams' table points of the factions racing there. A pull-off's holder holds the house times on the two sections after it. The player holds no turf | 79 |
| D-R295 | The mid tier's shared rules: Freeze, Bolt and Spite cracks; Tier 3 and 4 ranges; welching 5% (Men In Suits 0%), added to Gate 70.2; no real symbols, titles or ranks on the extremist factions' cars, with their presentation flagged for the director (L-116) | 80 |
| D-R296 | The seven teams' rides and leaders as in 80.2 | 80 |
| D-R297 | Quirks: the Chosen Ones pay in stones (1.3× stake, full value only at Respected, 0.8× at a fence); the Cabal's cars each carry one prototype part (High or Rental band, won with the car); the Black Cats halve patrol notice on their turf and tax stakes won there 10%; Men In Suits are indistinguishable in the notebook and give the first tourist rumour at Respected; the Chrononauts arrive up to 30 minutes late and inspect your car, and leaving counts as your forfeit; the White Hoods see half their headlights' reach; the Cave Emirate halve your Rep for wins without witnesses, and host the tunnel secret races | 80 |
| D-R298 | Wildcard shared rules: G-Mafia lean Bluff and Last Stand, the Deadstock Cartel Spite and Bluff; Tier 3 and 4 ranges; 2% welch rate, 0% at G-Mafia-hosted rounds; OD-09 doesn't affect racing | 81 |
| D-R299 | Rides and leaders: the G-Mafia race pre-1995 European GTs and exotics (Salvatore Benedetti, "the Tailor", C-454, changed at Gate 86; Nico Ferrante, C-249); the Cartel race limited-run and rare cars under 1,000 km (Jalen Pike, "Tags", C-425; Imani Achebe-Quint, "Ice", C-487) | 81 |
| D-R300 | G-Mafia quirks: the dress code (no Scuffed zones; show condition raises the stake ×1.25); the count (keys and stakes held, 0% welch, 12% of the crowd pot at their rounds); welched debts grow by half each game week and are collected by an Era 2 gang system encounter; they start every player at Wary, and each night raced against them in show condition gives +1 with them up to Neutral (a new row in Gate 79.2) | 81 |
| D-R301 | Cartel quirks: Shadow within 3 m drains them ×1.5 and a scuff flips them to Spite; slips they lose are offered back once, within 3 nights, at 1.25× market value from real condition, refusable and inside the flood cap (RI-062's return conditions); on Hype Row, same-night authentication at Respected ($250) and forged papers at Ally (15% of value; pass street checks and lots, fail the cert office and the Lantern Rooms) | 81 |
| D-R302 | The wildcards never drop out of the playoffs: if either finishes in the bottom 4, the next team up drops instead (adds to D-R269). Hype Row rounds are drag, roll and short sprints. A G-Mafia car against a Cartel car adds +10% crowd hype (new row in Gate 73.4) | 81 |
| D-R303 | Great house shared rules: Bluff and Last Stand, never Ram; tier ranges as D-R281, leaders 1,400 to 1,600 and skill 9; 0% welch; the heads of houses don't race; Lev Volkov's race is the story's call, held open for Gate 86 (L-119) | 82 |
| D-R304 | Castellano: Italian exotics and GTs; Enzo Ruggiero (C-252) and Carmine Lo Duca (C-245); to call out the leader, beat 3 Castellanos including the lieutenant, each win bringing the next call-out within a week at 1.25× the last stake (a place on the ladder lapses after 4 game weeks); dock rounds through container stacks that change weekly, with the stack plan the night before at Respected | 82 |
| D-R305 | Volkov: heavy German cars and armoured four-by-fours; Arkady Belov (C-272) and Zoya Markelova (C-277); armour +150 to +300 kg and Shadow at half rate; slip cars they win can be won back by a slip rematch within 3 nights and are then cut up, their parts surfacing in the used parts market over a month; no cash buy-back | 82 |
| D-R306 | Red Lotus: tuned imports and luxury saloons; Leung Ka-wai, "Firecracker" (C-459, changed at Gate 86), and Chan Mei-ling (C-115); a loser offers a double-stake rematch once a night; beating them in front of a crowd costs −1 standing with them, in private nothing (added to Gate 79.2); a firework with the flag at their rounds | 82 |
| D-R307 | The Kuro-Kai's 28 drivers: the Syndicate's own team 3 / 3 / 5 (leader Rentaro Ishida, C-457; lieutenant Kaede Fujimoto, C-069); the Kirisame, lower climb, 5 at Tier 3 (Shin Okubo, C-453); the Ishigaki, upper descent, 4 at Tier 4 (Jun Morikawa, C-116); the Nagare, far side, 4 at Tier 4 (Rei Tamura, C-089); the Yamagami, full descent, 4 at Tier 5 (Masaru Kanzaki, "the Emperor", C-442, working, with Aoi Nakahara as the fallback, L-120) | 83 |
| D-R308 | The marks: beating a crew's leader paints the crew's mark on that car; the Yamagami race only a car with the Kirisame's mark and an upper crew's; a respray removes marks and a lost slip passes them on | 83 |
| D-R309 | The file: racing a Syndicate team driver lets the other five houses read your build as a hood read for 2 game weeks; at Respected with the Kuro-Kai, the player can buy any house driver's file ($5,000, or a Tier 5 stake for a house leader) | 83 |
| D-R310 | Pass crews accept only on their own course, once a night per player, full stake and no side bets; the Kuro-Kai neither hire nor serve as ringers; cracks Ghost and Bluff for crews, Bluff and Last Stand for the city team | 83 |
| D-R311 | Sovereign Crown: muscle and lowriders in purple and gold; Andre Whitlock, "Alderman" (C-456), and Tasha Merriweather (C-166); on their turf, no Wrong way drain and alleys only they know in open-road duels; off the Hood only at Respected or Club events; rounds close the streets (no traffic, no patrols) and add +20% crowd hype (new row in Gate 73.4) | 84 |
| D-R312 | Cártel del Eclipse: hypercars and armoured SUVs; Valentina Arce (C-216) and Rubén Saldaña (C-408); patrols never stop an Eclipse car; a diplomatic plate on loan at Ally, one night a week for 10% of that night's winnings; every race a contract at 1.5× the tier stake, and any contact the player causes voids it and costs 2× Gate 7 repair at their dealer | 84 |
| D-R313 | Ambrose doesn't race; the one-off owner list in 84.4 is kept up to date through Gate 86 | 84 |
| D-R314 | The 13 freelance wheelmen, their cars, profiles, cracks, order behaviour and deal-breakers as in 85.1; nine of Gate 18's one-offs are theirs (C-443, C-447 to C-452, C-455, C-458); Ryo isn't in the pool | 85 |
| D-R315 | Hiring as Gate 57; a deal-breaker, told once at hiring, makes a wheelman quit at the end of the night for a season; Roz Kettering warns you before she's poached | 85 |
| D-R316 | Hired guns: a faction at Hostile hires the freelancer nearest your tier (not in your crew) to call you out within a game week at the tier stake; losing makes that faction's next tribute 1.5×; factions short of drivers hire freelancers as team-battle ringers, never one of yours | 85 |
| D-R317 | Twenty aces: the 19 boss leaders in 86.1 plus a seat held for Lev Volkov; each has a signature race on their ground; house leaders and Kanzaki use the boss range, other aces their tier's top plus 100 Nerve; aces are found by two leads and call you out; stake ×2 | 86 |
| D-R318 | Two signature-race wins in a season bring a title race (the only race where a boss stakes their car, Gate 69.6); winning it takes their car and their seat for the season; the lieutenant takes the seat; the fallen ace returns next season with a revenge call-out; one ace in five falls off-screen each season, and their one-off surfaces as a barn find or at the Trophy Lot | 86 |
| D-R319 | The six tourists, their cars and the rules in 86.3: Nerve 1,700, skill 10; Nerve drains only from Leading, Overtake and lost sections (40 each), plus the long haul; Fold as applause; two leads; 2 game weeks a season each; consecutive-serial banknotes at 3× (dirty) or their car by slip | 86 |
| D-R320 | Men In Suits police the tourist races with doubled notice; a stop ends the race and takes both stakes; winning in their sight costs −1 standing with them and brings their saloons to your next 3 race nights | 86 |
| D-R321 | The Last Toll: Legend tier, Ring, 2 to 4 am, at most weekly, flashes you; open-road duel, Ghost crack; after 3 wins a slip for the Black Toll; a lost car returns at the Trophy Lot a month later; a new black car returns the season after the Black Toll is won | 86 |
| D-R322 | One-off owners and builders as in 86.5, with C-454 to Benedetti, C-459 to Leung and C-460 to the new Volkov driver Grigori Pasternak | 86 |
| D-R323 | Racing's story flags collected in 86.6; the Peninsula Club's role is a proposal for the story thread (L-121) | 86 |
| D-R324 | The 300-rival file is built by tools/rival_roster.py into tools/data/rivals.csv with every field of Gate 76.5; its checks match Gate 76.2 and the fit rule; great house bosses are their team leaders, and the Kuro-Kai have five leaders (note added to 76.3) | 87 |
| D-R325 | Names: original, screened, no duplicates or near-clashes; five renames made in Gates 80, 81, 85 and 86; faction name pools and nicknames; 32 more player street names (40 in all) as in 87.2 | 87 |
| D-R326 | AI decisions as in 87.3: flashing, road choice from what the rival knows of your build, weather from the build (RI-060), the save (Gate 43), slips with aggression, captains' orders every 10 s (closes L-105), ram memory (+2 aggression for the season; 3 Rams a week brings 3 nights of refusals from the houses and the Kuro-Kai), assists only in barks | 87 |
| D-R327 | RI-055 as in 87.4: looks, street fame at 10 / 25 / 60 with no meter, more class-matched call-outs and +5% / +10% Rep on top of Gate 8, a respray resets the look, wraps are their own look and share the once-a-week limit | 87 |
| D-R328 | Bark rules, situations and the sample lines in 87.5; Gate 10's placeholder replaced (closes L-21) | 87 |
| D-R329 | Welch rates completed in Gate 70.2: freelancers 5%; the tourists and the Last Toll 0% (the file carries Rugpull 40% and Men In Suits 0%) | 88 |
| D-R330 | Phase 6 closes with the checks in 88.1 to 88.3 and the change list in 88.4; the next phase is Culture (Gates 89 to 94), starting with Gate 89 street parties and meets (SC-12, RI-055's crowd side) | 88 |
| D-R331 | Two kinds of night: parties (Club rounds or open parties) and meets (no racing on the lot, 3% raid chance); each tier has two open parties and two meets a game week plus the Club's rounds, all found, never marked | 89 |
| D-R332 | The party's pieces and loop jobs as in 89.2: loud music +10% hype and a 40 s raid warning; a jumped flag voids the race and the night's crowd Rep; sponsors' first contact and faction scouts at parties; MC and projected replay at Club rounds | 89 |
| D-R333 | Side bets: one a race on others' races, up to 10% of the tier's typical stake, paid 1.8×, dirty, three paid bets a night per bookie | 89 |
| D-R334 | RI-055 crowd side: known +10% and famous +20% hype, new rows in Gate 73.4 inside its cap; no meter; a new look starts again | 89 |
| D-R335 | Meets: hood reads with no stake, notice-board sales at ordinary prices, rumours, hiring wheelmen, show and shine (+1 street fame once a week per car when a named rival sees a show-condition car), call-outs for the next night; no money or Rep from meets themselves | 89 |
| D-R336 | The FBMSA licence in four grades (C, B, A, Pro) with the needs and classes in 90.1; the endorsement as Gate 22.2; an impound, a night at Wanted or a welch suspends the licence for 2 game weeks, a fraud record revokes it for a season | 90 |
| D-R337 | Bayside Raceway (working name, map program, L-124): 3.4 km circuit, quarter-mile strip, paddock; day and early evening on game weekends | 90 |
| D-R338 | Sanctioned events: club racing and bracket drags every weekend (3× / 1.5×), a six-round season championship per class band (5×), monthly sponsor invitationals (4× and partner stickers), magazine shoot-outs (Gate 91); results print times but no standing board | 90 |
| D-R339 | Legal grids: the Eclipse, the Kuro-Kai Syndicate team, Men In Suits, the Lab Coat Cabal (prototypes banned), the Deadstock Cartel, four freelancers (52 licensed rivals in the file), and unnamed licensed amateurs; legal racing pays clean money, ×0.5 Rep, no heat, no slips, no deeds | 90 |
| D-R340 | RI-044 holds at sanctioned events with its conditions; invitationals meet deal conditions; faction fronts never host | 90 |
| D-R341 | Four outlets (working names): Pull-Off (monthly magazine), Street Value (monthly price guide), the Bay Herald (daily paper), KBAY 99.7 "The Night Shift" (radio); read in one screen at the garage or a diner | 91 |
| D-R342 | Mentions: earned by the deeds in 91.2, one an issue; for a month, class-matched call-outs ×1.5, a sponsor of the next level makes contact, +5 street fame; plates blurred, no heat | 91 |
| D-R343 | Covers from Tier 5 for the month's biggest story: a mention, +20 street fame and +1,000 Rep once; never bought; an ace with a cover is harder to get a race from that month | 91 |
| D-R344 | The monthly shoot-out at Bayside Raceway: the class's eight cars with the most mentions and fame, head-to-head drag, circuit and rolling top speed, Gate 74 points, clean 4× / 1.5×; titled car and licence needed | 91 |
| D-R345 | Street Value: monthly fair-value bands by grade, demand arrows and notable sales, stale within the month, flood cap unchanged. The Herald's blotter prints impounds by plate (a Name or Headline sponsor forgives one a month); KBAY hints at the hour's patrol density and reads one secret-race rumour a night | 91 |
| D-R346 | The city's leaderboards are the five in 92.1, each found in the world; no menu leaderboard in single player; no standing time board on a closed track | 92 |
| D-R347 | The Wall: under the Ring at the Downtown Spine pull-off (map program, L-125); a street name is painted within a week and is Gate 8's "Name on the Wall"; it fades after a month without racing at your tier and is painted over after a season; title-race wins draw a line under the fallen rival's name | 92 |
| D-R348 | The Book records every model ever owned; set rewards: a maker's set gives first call on that maker's rare cars and a 4% Lantern Rooms seller's fee; an era opens a concours category; a class brings a feature and a shoot-out invitation; all twenty one-offs make every builder service them | 92 |
| D-R349 | Trophies as in 92.4, kept on the garage's trophy shelf and in the Era 2 Hall of Exploits (housing program, L-126); no stats, never sold | 92 |
| D-R350 | The calendar in 93.1: a season of 7 game weeks; racing assumes one game day in 48 real minutes (about 39 hours a season), owned by the Era 2 world clock (A-13, L-127) | 93 |
| D-R351 | Each season: team moves, aces' falls and returns, one rival in four rebuilt at the same tier with SI hidden again and the notebook marked out of date, the hosts' order rotated, demand re-rolled, one new rumour chain | 93 |
| D-R352 | The legend circuit: Legend drivers, six weekly races at the great houses' signature races plus the full descent against the top crew's leader, Legend stakes, 10× to the winner, a cover invitation and a gold name on the Wall; winning it and the drivers' title brings the next tourist directly | 93 |
| D-R353 | Live-service updates follow 93.4: new cars and rivals pass the same tools and checks, nothing is time-limited for good, nothing sold changes stats outside the parts system (L-128) | 93 |
| D-R354 | Players race each other by the single-player rules, found in the world, decided on the server; AI rivals flash and remember each player separately | 94 |
| D-R355 | Between players, stakes and slips are held in escrow by the Club (no welching between players); slips confirmed twice; a disconnect is no result, but the fourth while losing in a game week counts as a loss; anti-farming as Gate 9.6, and no car won from the same player twice in a season | 94 |
| D-R356 | Player crews of up to six are friends, not factions: crew battles by Gate 68's rules, ringer seats as individuals, no turf, standing or teams' table seat | 94 |
| D-R357 | Shared boards (overpass times, records, the Wall) include the server's players; no menu leaderboard | 94 |
| D-R358 | Trading face to face at meets, clean cash, titled cars only, counted by the flood cap, a one-week hold on bought or won cars (closes L-75). Livery sharing through Pull-Off's readers' rides with the moderation rules in 94.6 (closes L-88); ramming players three times a week marks you as a rammer | 94 |
| D-R359 | The item database is tools/data/item_db.json, rebuilt by rival_roster.py, prototypes.py and item_db.py; each list's owner is in 95.1 | 95 |
| D-R360 | The 30 prototype parts in tools/data/prototypes.csv, by Gate 42's sources; four of the ten test-programme parts start on Lab Coat Cabal cars; eight sit on the bosses' cars listed in 95.2 (closes L-78) | 95 |
| D-R361 | Renames from screening: "Firecracker" → "Fuse", "Weld" → "Torch", "the Ferryman" (freelancer) → "Sixpence", Lyle Garrity → Lyle Ransome, nickname "Ledger" → "Overtime"; the change is made in every gate (closes L-25) | 95 |
| D-R362 | Gate 5's Leading drain bands are time gaps at 144 km/h (0.25, 1.25, 3.75, 7.5 s), equal to the metres at that speed, so fast classes don't drain faster for speed alone | 96 |
| D-R363 | When both racers are Tier 4 or above, the Leading drain is ×0.6, which puts top-tier duels in EX-1's band | 96 |
| D-R364 | Side bets are priced from the visible SI gap: 0 to 10 at 1.8× each way, 11 to 25 at 1.4× / 2.4×, 26 to 50 at 1.15× / 3.5×, no book over 50 | 96 |
| D-R365 | Heat starting values: a patrol within notice range in about 3 Ring duels in 10; 4% notice if you lift past a patrol you spotted, 30% if you blast past (× the notice multiplier) | 96 |
| D-R366 | Clean streak on a pad: 75% throttle and 35° corrections; wheel and keys keep 85% and 25° | 96 |
| D-R367 | The four skill profiles in 96.1 are the playtest benchmarks; RP-3 is met if the top decile is 0.5 m/s or more faster than the median | 96 |
| D-R368 | Items needing the full physics (L-09, L-23, L-43, L-85) are handed off to the build team with tools/balance_sim.py as the target sheet | 96 |
| D-R369 | The art budget is counted per design (under 600 cosmetic designs, 500 car models, 79 hero characters plus the aces, 221 modular members), and the menu count per fitment; both go in the bible (closes L-03, L-90) | 97 |
| D-R370 | The three-of-five check: every car changes at least three of grille, lamps, emblem, glasshouse and tail, and name script, always including grille, lamps and emblem (closes L-24, L-33) | 97 |
| D-R371 | Engine voices: small families recorded per engine; the four big families from 32 recorded anchors plus synthesis; blind test 7 in 10 (closes L-93) | 97 |
| D-R372 | The mix: whistle, sirens, CB, rival engine, own engine, crowd, music. Loud music buries the whistle without hiding it; captions always show it; the penalty is Gate 89's 40 s (closes L-123) | 97 |
| D-R373 | Music is a commissioned and licensed soundtrack; no song names a real car maker | 97 |
| D-R374 | Everyone at a party, meet or race is an adult and reads as one; the crowd is styled, not sexualised; Troop 66 is never there | 97 |
| D-R375 | The first rival to flash a new player is a Tier 1 regular with Nerve 700, skill 2, a visible Freeze or Fold crack and the default stake; a loss brings the same rival back the next night | 98 |
| D-R376 | The first ten hours introduce systems in 98.3's order, one at a time after the first hour, each met in the world; nothing in 98.4 shows before its tier | 98 |
| D-R377 | Gate 46.4 corrected: Full tools at about hour 6 | 98 |
| D-R378 | Assumption A-14: Era 2 lets the player reach a car before racing opens; racing gives no starting grant | 98 |
| D-R379 | The party host's share is 10% of each crowd pot, paid by the bookies on top; the G-Mafia's count takes its 12% out of the pot | 99 |
| D-R380 | From Tier 3, named rivals offer a part stake in 10% of flashes, and half of all call-outs carry a slip or a part | 99 |
| D-R381 | An electric car's limp mode is battery-heat limp: 50% power until the pack cools (60 s under 50% throttle) | 99 |
| D-R382 | Each pull-off holds 3 to 6 named rivals from the player's tier and the one above, plus 2 to 4 unnamed racers, refilled every game night | 99 |
| D-R383 | C-252 Tramontana is renamed Orsolini Campanile; the Gate 10 placeholder "Tuna" is "Pigeon" | 99 |
| D-R384 | Cars whose price is mostly history carry a Collector tag on the spec card | 99 |
| D-R385 | Gate 3's stat ranges describe the roster; they are not limits | 99 |
| D-R386 | Every handed-off item keeps its racing default until its owner rules; the hand-off list goes into the bible (Gate 100) | 99 |
| D-R387 | This bible is the entry point to the racing design; where it and a gate differ, the gate wins and the bible is corrected | 100 |
| D-R388 | The Road to 100 closes at 388 decisions, 24 adopted ideas and a ledger with nothing open; new work starts a new numbered list from D-R389 and L-137 | 100 |
| D-R389 | Atelier Veloce keeps its briefing name; it joins Legal's name list, with Atelier Lucciola as the fallback (closes L-01) | 99 |
| D-R390 | Bark lines that pass Gate 87's three questions are approved; only the extremist teams' lines and lines near a hard limit get a director read before recording (closes L-122) | 99 |
| D-R391 | The White Hoods, Chrononauts and Cave Emirate race as satire aimed at their behaviour: no real symbols or names, no slurs as punchlines, and they never win the scene's respect (closes L-116) | 99 |

## Ledger (small issues, cleared at Gate 99)

135 items, 76 closed.

| ID | Gate | Issue | Status |
| --- | --- | --- | --- |
| L-01 | 1 | "Atelier Veloce": "Veloce" is a real maker's trim name. Director to rule or rename. | Closed (Gate 99.6) |
| L-02 | 1 | "Redline Supply" shares a word with the GDD crew "Redline crotch-rockets". | Closed Gate 40 (both names kept as canon) |
| L-03 | 1 | Part SKU and cosmetic counts are estimates (resolve at Gates 26 and 51). | Closed (Gate 97) |
| L-04 | 1 | EX-11 engine failure chance is a placeholder until Gate 43. | Closed Gate 43 (failure model) |
| L-05 | 2 | All 30 maker names screened from knowledge only; web screen at Gate 39 or 95. | Handed off: Legal (Gate 99) |
| L-06 | 2 | Avoid "Forge" in parts brands (Union Forge is a maker). | Closed Gate 39 |
| L-07 | 2 | "Ironwood" may clash with a future map place name. | Handed off: Map program (Gate 99) |
| L-08 | 3 | Handling bar test scale to be defined with the test track (Gate 50). | Closed Gate 50 (lane-change scale) |
| L-09 | 3 | Design formulas vs live simulation must agree within 5% (Gate 96). | Handed off: build team (Gate 96) |
| L-10 | 3 | Six bars may under-describe feel; traits and dyno carry it. | Closed (Gate 99) |
| L-11 | 4 | SI gap time-advantage table is a target; Gate 96 measures. | Closed (Gate 96) |
| L-12 | 4 | Class D band is wide (100 to 399); review at Gate 24. | Closed Gate 24 (D-R86) |
| L-13 | 5 | Clean streak thresholds may be strict on pads; tune per device. | Closed (Gate 96) |
| L-14 | 5 | Touge needs its own Pressure numbers (Gate 64). | Closed at Gate 64 (touge Pressure, D-R218) |
| L-15 | 6 | Confirm signs and landmarks suffice without a duel minimap (Gate 63). | Closed (Gate 99) |
| L-16 | 7 | Repair prices are working figures (A-01). | Handed off: Era 2 world and sandbox programs (Gate 99) |
| L-17 | 8 | "Lucky Lot Motors" needs screening. | Handed off: Legal (Gate 99) |
| L-18 | 8 | Hours per tier are estimates; check at Gate 98. | Closed (Gate 98) |
| L-19 | 9 | Money hours depend on Era 2 economy Gate 4 (A-01). | Handed off: Era 2 world and sandbox programs (Gate 99) |
| L-20 | 9 | Starter lot prices overlap Class D new prices; recheck at Gate 21. | Closed Gate 21 (D-R75) |
| L-21 | 10 | Walkthrough bark is a placeholder; Gate 87 replaces it. | Closed at Gate 87 (bark written, D-R328) |
| L-22 | 10 | Rival nickname "Tuna" is a placeholder. | Closed (Gate 99) |
| L-23 | 11 | Calculated 0 to 100 times for the strongest cars are 0.5 to 1 s slower than their references. Ledger L-23: Gate 96 calibrates (ties to L-09). | Handed off: build team (Gate 96) |
| L-24 | 11 | Tenryo's emblem idea is close to a real three-diamond emblem. Already reworked to waves; Ledger L-24 for the art brief (Gate 97). | Closed (Gate 97) |
| L-25 | 11 | Several model names are Japanese words also used for ships, trains or anime. Ledger L-25: Gate 95 web-screens all model names. | Closed (Gate 95) |
| L-26 | 12 | The Kabutomushi (a joke SUV-coupé) has no racing purpose. Accepted: it's a satire-crew car (Gate 77 onward). Ledger L-26. | Closed (Gate 99) |
| L-27 | 12 | The Nue is a truck body in a tuner family. Accepted: Kumoi is a truck maker. Ledger L-27 to cross-list in Gate 17. | Closed (Gate 99) |
| L-28 | 13 | Several in-game names (Firecracker, Haybaler, Malt Shop) are satire-register; are they too jokey for a straight top crew? Accepted: they are cheap cars for low crews. Ledger L-28. | Closed (Gate 99) |
| L-29 | 13 | The Vigilant 66 is priced at $4.5M but rates C. Collectible; its value is history, not pace. Ledger L-29: check that collectibles are not mistaken for upgrades in the garage UI (Gate 47). | Closed (Gate 99) |
| L-30 | 14 | 1,800 hp cars may break the duel at the top of the ladder. Ledger L-30: Gate 24 balance pass and Gate 44 max SI. | Closed Gate 24 |
| L-31 | 14 | Gate 3 lists a power range that the roster now exceeds. Ledger L-31: update Gate 3's range text in Gate 99. | Closed (Gate 99) |
| L-32 | 14 | The Basecamp (the ugliest car ever sold) is pure satire. Ledger L-32: confirm it's a satire-crew car. | Closed (Gate 99) |
| L-33 | 15 | Kronauer and Ringwald emblems were close to real ones. Reworked in heritage text; Ledger L-33 for the art brief. | Closed (Gate 97) |
| L-34 | 15 | Only one Dellacqua car is here. By design: Dellacqua's roadsters and hatches are in Gate 16. Ledger L-34. | Closed (Gate 99) |
| L-35 | 16 | The Getaway (a real 1990s getaway car) leans on a real crime story. Accepted: the reference is team only; its in-game reputation is fiction. Ledger L-35. | Closed (Gate 99) |
| L-36 | 16 | Hatches with no AWD and 300 hp may be over-represented in B. Ledger L-36: Gate 24. | Closed Gate 24 |
| L-37 | 17 | Several trucks exceed Gate 3's 2,650 kg mass range (up to 3,600 kg). Fixed: Gate 3's range is descriptive (as with power in Gate 14); masses stay real. Ledger L-37 updates Gate 3 text at Gate 99. | Closed (Gate 99) |
| L-38 | 17 | Off-road ability (ride height, approach angle) isn't in the stat model, but desert trucks are famous for it. Ledger L-38: add an off-road rating in Gate 32 (suspension). | Closed Gate 32 (off-road rating) |
| L-39 | 18 | The register count was unclear after adding one-offs. Fixed: stated in Method; Gates 19 and 20 close the register (L-39 to confirm 60). | Closed Gate 25 (60 makers confirmed) |
| L-40 | 18 | Two legends are priced over $100M. Accepted: they're museum pieces at auction (D-R50). Ledger L-40: show them at the concours (RI-020 if adopted). | Closed (Gate 99) |
| L-41 | 18 | One-offs over 1,000 hp may be unbeatable in the duel. By design they're boss cars; the Gate 24 balance pass checks them. Ledger L-41. | Closed Gate 24 |
| L-42 | 19 | Values above $8M again. D-R50 covers it. Ledger L-42. | Closed (Gate 99) |
| L-43 | 20 | The three-wheeler doesn't fit a four-wheel physics model. Ledger L-43: Gate 96 (simulation team) models it; stat model approximates. | Handed off: build team (Gate 96) |
| L-44 | 21 | Showroom, lot and auction house working names need screening against real businesses. Ledger L-44 (joins L-17) | Handed off: Legal (Gate 99) |
| L-45 | 21 | Trade-ins turn dirty-bought cars into clean money, an exploit around A-02. Fixed: credit only, never cash; at 70% it loses 30% and needs papers. This is laundering at a bad rate, which is authentic. The rate must stay worse than the Era 2 laundering system's (Ledger L-45). | Closed Gate 22 (A-09) |
| L-46 | 21 | Phones in classifieds assume Era 2's period technology. Ledger L-46: check against the Era 2 setting bible | Handed off: Era 2 world and sandbox programs (Gate 99) |
| L-47 | 22 | The office's name and the investigator character need screening and the Era 2 team's sign-off. Ledger L-47 | Handed off: Legal (Gate 99) |
| L-48 | 22 | The Financial District cameras assume map content. Ledger L-48: check with the map program | Handed off: Map program (Gate 99) |
| L-49 | 23 | Price "—" for found cars hides their insurance and auction value. Ledger L-49: show market value in brackets for found cars | Closed Gate 47 |
| L-50 | 23 | Trims (about 150 in Gate 1.4) aren't in the table. Ledger L-50: Gate 24 or a trims appendix | Closed Gate 44 (133 trims) |
| L-51 | 24 | Bargains with a soft catch (the Duchess Eight) could still become forum favourites. Ledger L-51: watch in the Gate 96 balance simulation | Closed (Gate 96) |
| L-52 | 24 | 360 km/h straights need the map program's Ring layout. Ledger L-52 | Handed off: Map program (Gate 99) |
| L-53 | 26 | The worked build's SI (675) disagrees with Gate 3.5 (651). | Closed Gate 45 |
| L-54 | 26 | Turbo plus fuel costs $11,880 here, against "about $9,000" in Gate 9.5's first-turbo row. | Closed Gate 28 |
| L-55 | 27 | The rotary at ×1.2 on both intake and exhaust could make it the best NA platform. | Closed (Gate 99) |
| L-56 | 27 | Noise-based police range needs Gate 72's notice model. | Closed at Gate 72 (notice model, D-R258) |
| L-57 | 28 | Anti-lag flames as a visibility penalty need Gate 72's notice model. | Closed at Gate 72 (notice model, D-R258) |
| L-58 | 28 | Twin-turbo and sequential setups aren't separate SKUs. | Closed Gate 39 (turbo layouts) |
| L-59 | 29 | Place the E-blend fuel supplier on the map. | Handed off: Map program (Gate 99) |
| L-60 | 29 | The −6 per 0.1 bar slope is a design number. | Handed off: Build team (physics and playtest) (Gate 99) |
| L-61 | 30 | Kei truck frame changes aren't defined. | Closed |
| L-62 | 30 | Electric pack heat needs its own cooling numbers. | Closed |
| L-63 | 31 | Gate 26's reference LSD has no traction factor, so it's slightly weaker than Gate 31's. | Closed Gate 45 |
| L-64 | 31 | Losing a gear needs Gate 43's odds. | Closed Gate 43 |
| L-65 | 32 | Surface roughness needs the map program's road tags. | Handed off: Map program (Gate 99) |
| L-66 | 34 | Weight reduction was priced like a performance part ($79,695 at Pro on a C car) for +5 SI. | Closed (Gate 96) |
| L-67 | 35 | Traction control costing time on high-power cars may confuse new players. | Closed Gate 47 |
| L-68 | 36 | Gate 26's tyre price is now inconsistent. | Closed Gate 45 |
| L-69 | 37 | "GRK Crown" ties a store to a rim brand. | Closed Gate 40 |
| L-70 | 37 | Rim maker names need the web screen. | Handed off: Legal (Gate 99) |
| L-71 | 38 | City sponsor names need the screen. | Handed off: Legal (Gate 99) |
| L-72 | 39 | The name screen for 40 names isn't done. | Handed off: Legal (Gate 99) |
| L-73 | 39 | Ride comfort (Mukade −1, Rennzeit +1) isn't a stat in the carcalc model. | Closed Gate 48 (ride) |
| L-74 | 40 | Store places and people are proposals the map and story threads own. | Handed off: Map program (Gate 99) |
| L-75 | 41 | Player-to-player trades depend on an online mode not yet designed. | Closed at Gate 94 (face-to-face trades at meets, D-R358) |
| L-76 | 41 | The Garment District's counterfeiters are canon for clothes; extending them to car parts needs a story check. | Handed off: Story program (Gate 99) |
| L-77 | 42 | Who runs the Quartermaster's tunnels is the gang system's call. | Handed off: Era 2 gang system (Gate 99) |
| L-78 | 42 | The 25 unlisted prototype parts are deferred to Gate 95. | Closed (Gate 95) |
| L-79 | 43 | Limp mode's 50% power for an electric car is not defined (no knock, battery heat instead). | Closed (Gate 99) |
| L-80 | 44 | Roster car C-252's model name, "Tramontana", is the name of a real small-run supercar maker. Gate 39 avoided it for a brand, but the roster uses it. | Closed (Gate 99) |
| L-81 | 44 | Trim suffixes need the name screen. | Handed off: Legal (Gate 99) |
| L-82 | 45 | Parts for a cheap car in a high class can cost more than the car (a typical Race build is about 3× a $70,000 A car). | Closed (Gate 99) |
| L-83 | 46 | Garage districts and the starting Lock-up are proposals the map and Era 2 sandbox own. | Handed off: Map program (Gate 99) |
| L-84 | 46 | Rent "per game week" needs the Era 2 clock's week length. | Closed (Gate 99) |
| L-85 | 48 | "Within 1% of the best setup" needs the simulation. | Handed off: build team (Gate 96) |
| L-86 | 50 | The Strip's location is the map program's call. | Handed off: Map program (Gate 99) |
| L-87 | 51 | The night-visibility percentages need Gate 72's notice model. | Closed at Gate 72 (notice model, D-R258) |
| L-88 | 52 | Sharing liveries online needs moderation rules. | Closed at Gate 94 (moderation rules, D-R358; tools in L-129) |
| L-89 | 53 | Faction kit preferences need the gang system's sign-off. | Handed off: Era 2 gang system (Gate 99) |
| L-90 | 53 | Gate 1.4 estimated about 1,200 cosmetic items in total, but kits alone are 4,354 fitments. | Closed (Gate 97) |
| L-92 | 55 | Car theft and driver injury belong to the Era 2 sandbox, not racing. | Handed off: Era 2 world and sandbox programs (Gate 99) |
| L-93 | 56 | 218 engine voices is a large audio brief. | Closed (Gate 97) |
| L-94 | 57 | The host share of the crowd pot needs Gate 89's numbers. | Closed (Gate 99) |
| L-95 | 59 | Gate 8's table still names "7 crew leaders" and Strays, from before SC-13. | Closed at Gate 76 (deeds reworded, D-R282) |
| L-96 | 60 | Pull-off population needs Gate 61's traffic and spawn rules. | Closed (Gate 99) |
| L-97 | 62 | Weather frequencies belong to the Era 2 weather system. | Handed off: Era 2 world and sandbox programs (Gate 99) |
| L-98 | 63 | The house times need real lap physics to set. | Handed off: Build team (physics and playtest) (Gate 99) |
| L-99 | 64 | Gate 3's mountain lap index uses a 2 km reference segment, and these courses are 4 to 12 km. The two should agree. | Closed (Gate 99) |
| L-100 | 65 | Traffic light timing, one-way streets and red-light cameras need the map program and Gate 72. | Handed off: Map program (Gate 99) |
| L-101 | 66 | The Long Road needs a 12 km straight from the map program. | Handed off: Map program (Gate 99) |
| L-102 | 66 | 0.2 nights of wear per run, and the lift threshold of 300 km/h, need checking against the physics build. | Handed off: Build team (physics and playtest) (Gate 99) |
| L-103 | 67 | The four venues need the map program. | Handed off: Map program (Gate 99) |
| L-104 | 67 | Drift Nerve numbers need a playtest: a 50 s run at 10 per second is 500, which might crack weak rivals in one run. | Closed (Gate 99) |
| L-105 | 68 | AI captains need rules for when they give each order. | Closed at Gate 87 (captains' orders, D-R326) |
| L-106 | 69 | Slip offer rates need checking against EX-7 with the full rival population. | Closed (Gate 99) |
| L-107 | 69 | Faction consequences of a slip, and of mercy, need the Era 2 gang system's sign-off (RI-047's condition). | Handed off: Era 2 gang system (Gate 99) |
| L-108 | 70 | The Trophy Lot's place behind the Peninsula Club needs the map program and the story thread. | Handed off: Map program (Gate 99) |
| L-109 | 71 | The avenue's lanes, patch and extension need the map program (MA-11). | Handed off: Map program (Gate 99) |
| L-110 | 72 | The heat numbers, stop chances and raid chances need tuning. | Closed (Gate 96) |
| L-111 | 72 | Racing heat could clash with the Era 2 wanted system. | Handed off: Era 2 world and sandbox programs (Gate 99) |
| L-112 | 73 | Crowds and fast cars raise pedestrian safety, which belongs to the Era 2 sandbox. | Handed off: Era 2 world and sandbox programs (Gate 99) |
| L-113 | 73 | Secret race venues (closed districts, the tunnels' route) need the map program. | Handed off: Map program (Gate 99) |
| L-114 | 74 | Six rounds at one a game week depends on how long an Era 2 game week is. | Closed (Gate 99) |
| L-115 | 75 | EX-3 on city streets for fast cars rests on a claim about junctions that hasn't been checked. | Handed off: Build team (physics and playtest) (Gate 99) |
| L-116 | 76 | Racing teams for the White Hoods, the Chrononauts and the Cave Emirate need careful handling. The tone rules say roast everyone equally and protect no one, and the target is always behaviour. | Closed (Gate 99.6) |
| L-117 | 77 | The Trailer Park's dirt venue needs the map program. | Handed off: Map program (Gate 99) |
| L-118 | 81 | The growing welch debt needs the Era 2 gang system to send collectors. | Handed off: Era 2 gang system (Gate 99) |
| L-119 | 82 | Whether Lev Volkov races, and how, needs the story's ruling. | Handed off: Story program (Gate 99) |
| L-120 | 83 | Kanzaki's seat needs the story program's ruling. | Handed off: Story program (Gate 99) |
| L-121 | 86 | The Peninsula Club's racing role needs the story thread's ruling. | Handed off: Story program (Gate 99) |
| L-122 | 87 | Thousands of bark lines need the director's tone review. | Closed (Gate 99.6) |
| L-123 | 89 | The music-versus-whistle trade needs the audio program to mix the whistle so it's hard, not impossible, to hear. | Closed (Gate 97) |
| L-124 | 90 | The legal venue needs the map program. | Handed off: Map program (Gate 99) |
| L-125 | 92 | The Wall's place needs the map program. | Handed off: Map program (Gate 99) |
| L-126 | 92 | Trophies in the player's home need the Era 2 housing program. | Handed off: Era 2 world and sandbox programs (Gate 99) |
| L-127 | 93 | The game-clock ratio is the Era 2 world program's call. | Handed off: Era 2 world and sandbox programs (Gate 99) |
| L-128 | 93 | Whether Era 2 is a live service is the Era 2 program's call. | Handed off: Era 2 world and sandbox programs (Gate 99) |
| L-129 | 94 | The moderation tools and the server need the Era 2 program. | Handed off: Era 2 world and sandbox programs (Gate 99) |
| L-130 | 95 | Full trademark clearance needs the publisher's legal team. | Handed off: Legal (Gate 99) |
| L-131 | 96 | A top-decile player needs about +25 SI for even odds against a boss and +50 against the Last Toll. | Handed off: Build team (physics and playtest) (Gate 99) |
| L-132 | 96 | Brakes give about 1.6× the SI per dollar of the next chassis part. | Handed off: Build team (physics and playtest) (Gate 99) |
| L-133 | 97 | A legal check of 500 silhouettes is outside design. | Handed off: Legal (Gate 99) |
| L-134 | 97 | Night readability of the unmarked Marshal's aerials depends on the lighting engine. | Handed off: Build team (physics and playtest) (Gate 99) |
| L-135 | 98 | A median player wins about 9 duels in 10 at Tier 1, so Tier 1 may feel easy for experienced racers. | Handed off: Build team (physics and playtest) (Gate 99) |
| L-136 | 98 | A player with no car and no cash depends on the Era 2 sandbox. | Handed off: Era 2 world and sandbox programs (Gate 99) |
