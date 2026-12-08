# Fortuna Bay Street Racing: Road to 100
## Gate 72: Police, heat, raids and impound

*Status: PASSED by self-critic. Draft 1, 7 December 2026.*

**Goal.** Racing is illegal, and the police can turn up during any street race (SC-11). This gate designs only how the police and heat behave during and around races (Gate 1's boundary: the general police and wanted system belongs to the Era 2 program). It pays off what earlier gates left to it: the notice model for noise, flames, paint, underglow and running dark (L-56, L-57, L-87), traffic stops and cert gaps (Gate 22), fines and bribes (Gate 9), raids on parties, closed sites and garages, the mountain roadblock (Gate 64), and the impound.

**Read before writing:** Gate 1 (SC-11, the Era 2 boundary), Gate 5.7 (the Cops end), Gate 7.6 (a car left on the road is impounded after 2 game hours), Gate 9 (fines and bribes $500 to $50,000), Gate 13 (D-R45, ex-police Marshals), Gate 21 (impound auctions, model crackdowns, drive-off theft), Gate 22 (cert gap and traffic stops, titled and ghost cars, personal and car heat, fraud record), Gate 27 (noise), Gate 28 (anti-lag flames), Gate 46 (heat at garages), Gate 51 (paint visibility), Gate 54 (running dark, underglow, tint), Gate 57 (the lookout), Gate 60.4 (party raids), Gate 61 (police are 3% of traffic; tunnels have no signal), Gate 63 to 71 (each format's heat), RI-011 (truckers on the CB), RI-030 (cash seized at a stop).

**Pass criteria.**
1. Every forward reference to Gate 72 in Gates 1 to 71 gets an answer.
2. The player can always read their heat and what the police are doing, without a HUD marker (RP-4, RP-6).
3. Police can end a race, but never by a hidden or unfair rule.
4. Racing heat and the Era 2 wanted system share one heat, with a clear hand-over.

### 72.1 Heat

Heat follows Gate 22.4. A titled car's plate puts **personal heat** on you; a ghost car carries **car heat** itself. Both run from 0 to 100.

| Level | Heat | What the police do |
| --- | --- | --- |
| **Cold** | 0 to 19 | Patrols stop you only if they see you racing |
| **Warm** | 20 to 39 | Patrols run your plate when they pass you |
| **Hot** | 40 to 59 | A quarter of the patrols looking for you are unmarked |
| **Wanted** | 60 to 79 | Roadblocks at the Ring's tolls on the nights you race. Raids on garages in your name are possible |
| **Burning** | 80 to 100 | **The Era 2 wanted system takes over** (helicopters, warrants, anything beyond racing). Racing heat feeds it and stops there |

**Gaining heat.**

| Event | Heat |
| --- | --- |
| A patrol sees you racing and logs your plate | +10 |
| A speed camera flashes you (fixed gantries at 6 points on the Ring; you see the flash) | +5 |
| A red-light camera (city, Gate 65) | +3 |
| Wrecking a traffic car (Gate 61.4) | +15 |
| Fleeing a stop and getting away | +20 |
| Your plate logged in a party raid | +10 |
| Reported stolen (a test-drive drive-off, Gate 21) | +30, car heat |
| Noise complaints at your garage after midnight (+10 dB and up, Gate 27) | +2 a night |

**Losing heat.** Personal heat falls by 10 on a night you don't race, and by 2 on a night you do. That's "lying low" (Gate 22.4). Car heat falls by 15 on each night the car stays parked. Dumping a ghost car dumps its heat.

**Reading your heat.** It's never on the HUD. Your phone shows the level by name, the CB truckers talk about you as it rises (RI-011), the patrols run your plate as they pass (you see the officer look down at the screen), and at Wanted the late radio news reads out your car's description.

### 72.2 The notice model (closes L-56, L-57, L-87)

A patrol notices a car **150 m** away on a lit road at night, **80 m** on an unlit one. Each of these multiplies that distance:

| Source | Multiplier | From |
| --- | --- | --- |
| Noise +6 to +9 dB over stock | ×1.3 | Gate 27 |
| Noise +10 to +14 dB | ×1.6 | Gate 27 |
| Noise +15 dB and up | ×2.0 | Gate 27 |
| Anti-lag flames, for 3 s after each lift-off | ×2.0 | Gate 28 |
| Pearl paint / Chameleon / matte black | ×1.1 / ×1.2 / ×0.9 | Gate 51 |
| Underglow switched on | ×1.2 | Gate 54 |
| Running dark | ×0.5 | Gate 54 |

**Multipliers multiply,** and the result is held between **×0.4 and ×3**. A loud, flaming, chameleon car with its underglow on is noticed from 450 m, not from a kilometre.

*Note added at Gate 96 (D-R365, closes L-110): starting values are a patrol within notice range in about 3 Ring duels in 10, a 4% notice chance if you lift past a patrol you spotted, and 30% if you pass at racing speed (× the multiplier above).*

**Noticing isn't stopping.** A patrol that notices a car doing nothing wrong only runs its plate (from Warm). A patrol that notices racing, or a speed well over the limit, turns its lights on and gives chase. That's the tell: lights on means it saw you.

### 72.3 Police on the street

| Police | Where and when | The tell |
| --- | --- | --- |
| **Patrols** | 3% of traffic on the Ring and city streets (Gate 61). More in the Heavy hours | They look like police cars. At Hot, a quarter are unmarked: ex-police Marshal saloons with two aerials and steel wheels |
| **Speed traps** | A parked patrol with radar at known places: on-ramps and tunnel exits | No lights, parked half on the shoulder. The CB truckers call them out, late and vaguely (RI-011) |
| **Roadblocks** | At Wanted, across one of the Ring's two tolls, on nights you race. In the mountains after three race nights in a row (Gate 64) | Blue light on the toll canopy or the rock faces, visible from 500 m |

**Traffic and police-looking cars.** Traffic signals and moves to a slower lane when a police car is close behind. It does the same, 20% more often, for an ex-police Marshal (D-R45), because traffic reacts to the look of the car, not to who's driving. That's a stated trait any player can use, so it doesn't break D-R203 ("traffic doesn't help either racer"). A note goes into Gate 61.

### 72.4 Police in a race

| Rule | How |
| --- | --- |
| **Who they chase** | A patrol that notices a race logs both plates (+10 heat each, if titled) and chases the **nearest** racer. The other may get away |
| **The race goes on** | A duel or sprint carries on while police chase. Nerve isn't affected by sirens (Gate 5 has no police inputs) |
| **A stop ends it for that car** | If police stop either car in a duel, the duel ends with no result and the stakes are held over (extends Gate 5.7's Cops end). In sprints and circuits, only the stopped car is out (D-R226). In a team battle, the stopped car is out without a wobble (D-R238) |
| **How police stop a car** | They box it: under 20 km/h with a patrol car within 5 m for 5 s, the same rule as the repo crews (D-R250). Or you pull over: hazards and stop |
| **Getting away** | Break their line of sight for 20 s. In a tunnel there's no radio, so 10 s is enough (Gate 61.5). The chase ends, and fleeing adds +20 heat if they logged your plate |

### 72.5 At a stop

The stop chance when a patrol passes a car it's interested in:

| Heat | Base stop chance per pass |
| --- | --- |
| Cold | 2% (only if seen racing; otherwise none) |
| Warm | 5% |
| Hot | 10% |
| Wanted | 20% |

This is multiplied by Gate 22.3's cert gap factor (×1.2 to ×2), and Limo tint adds 10 points (Gate 54). A model under a crackdown (72.7) is ×1.5.

| Outcome | When | Cost |
| --- | --- | --- |
| **Papers checked, drive on** | Cert gap 0, heat Cold or Warm | None |
| **Fine** | Cert gap 0.25 to 5 (Gate 22.3), or Hot | $500 to $50,000 by heat level (Gate 9): Warm $500 to $2,000, Hot $2,000 to $10,000, Wanted $10,000 to $50,000, plus Gate 22.3's fine per cert point. Defect orders as Gate 22.3 |
| **Bribe** | Instead of a fine, below Wanted | Dirty cash at 1.5× the fine (Gate 22.3). No record. At Wanted, no officer takes a bribe |
| **Cash seized** | Hot or above, carrying more than $5,000 dirty cash (RI-030) | All the dirty cash in the car |
| **Impound** | Cert gap over 5, a ghost car's plate run, Wanted, or fleeing earlier the same night | The car goes to the impound yard (72.6) |

### 72.6 Raids

| Raid | Chance | The tell | What happens |
| --- | --- | --- | --- |
| **Party** (SC-12) | 10% per party, +5% for each other party on the same turf that week | The host's lookout whistles; sirens come 60 s later | Police block the exits. Cars still inside the cordon have their plates logged (+10). Gaps in the cordon let fast drivers out. Leaving early is part of the night |
| **Closed sites** (circuits, drift, Gate 67) | 8% per event | The same lookout whistle, 60 s | The same as a party |
| **The drag avenue** (Gate 71) | 6% a night | Sirens from the far end of the avenue, 45 s | Racers scatter into El Barrio's side streets |
| **The Long Road** (Gate 66) | 5% per event | Blue light on the horizon at the far end, 90 s | A chase on open desert roads |
| **The mountain** (Gate 64) | A roadblock at the foot after three race nights in a row | Blue light on the rock faces | Turn back over the summit, or face the stop |
| **Your garage** | At Wanted, 10% per night for a garage in your name; a front-rented garage halves it (Gate 46) | A patrol parks outside the night before. A crew lookout gives 10 game minutes' warning (Gate 57) | Cars with cert gaps get defect orders; ghost cars are impounded; dirty cash over $20,000 is seized |

*Note added at Gate 89 (D-R332): at a party with loud music the lookout's whistle is harder to hear, and the warning before the sirens is 40 s instead of 60 s.*

### 72.7 Impound and crackdowns

- **The impound yard.** Getting a car out costs the tow ($300), $100 a game day, and the fine for your heat. The car must pass a cert check: a gap over 2 needs a defect order cleared first (Gate 22.3). Ghost cars can't be released; they go to auction.
- **Unpaid for 14 game days,** the car goes to the monthly impound auction (Gate 21.5), where you can bid for it like anyone else.
- **A car left on the road** is impounded after 2 game hours (Gate 7.6).
- **Crackdowns.** When one model is logged in 3 or more races in a game week, the police crack down on it for 2 weeks: stop chance ×1.5 for that model, and its used price −10% (Gate 21). The radio news and the CB announce it.

### 72.8 Decisions

| ID | Decision |
| --- | --- |
| D-R257 | Heat 0 to 100 in five levels (Cold, Warm, Hot, Wanted, Burning). Racing feeds heat up to 79; at 80 the Era 2 wanted system takes over. Gains and losses as 72.1. Heat is read on the phone, the CB, the plate checks and the radio, never the HUD |
| D-R258 | The notice model: 150 m lit and 80 m unlit, multiplied by noise, flames, paint, underglow and running dark, held between ×0.4 and ×3. Lights on means a patrol saw you (closes L-56, L-57, L-87) |
| D-R259 | Patrols (3% of traffic; a quarter unmarked at Hot), speed traps at on-ramps and tunnel exits, and roadblocks at the tolls at Wanted. Traffic yields to police-looking cars, including ex-police Marshals (D-R45), as a stated trait |
| D-R260 | Police in a race chase the nearest racer. A race goes on during a chase. A stop of either car ends a duel with no result and stakes held over; in multi-car formats only the stopped car is out. Stops by boxing (under 20 km/h within 5 m for 5 s) or pulling over. Getting away takes 20 s out of sight, 10 s in a tunnel |
| D-R261 | Stops: base chance by heat (2 / 5 / 10 / 20%), times the cert gap factor, +10 points for Limo tint, ×1.5 for a model under crackdown. Fines by heat, bribes at 1.5× below Wanted, dirty cash over $5,000 seized at Hot and above, impound for a gap over 5, a ghost plate, Wanted or an earlier flight |
| D-R262 | Raid chances and tells: parties 10% (+5% per other party on the turf that week), closed sites 8%, the drag avenue 6% a night, the Long Road 5%, the mountain roadblock after three nights, garages 10% a night at Wanted (halved for a front), each with a visible or audible warning |
| D-R263 | Impound: $300 tow, $100 a day, the heat fine and a cert check; auctioned after 14 unpaid days; ghosts never released. Crackdowns: 3 logged races in a week puts a model under a 2-week crackdown |

### 72.9 Idea man

No pitch this gate. The idea man's police ideas so far have been dressing; the loop changes the police need are all in the rules above.

### 72.10 Critic pass

| # | Issue | Size | Fix |
| --- | --- | --- | --- |
| C-1 | Police ending a duel could feel arbitrary, for example by always going after the player. | **Large** | Fixed: they chase the nearest racer, the race goes on, getting away is possible, and a stop gives no result rather than a loss (72.4) |
| C-2 | Heat with no readout would be a hidden rule (RP-4); a heat bar would break RP-6. | **Large** | Fixed: the phone, the CB, plate checks and the radio (72.1) |
| C-3 | Stacked notice multipliers could reach a kilometre or more. | **Medium** | Fixed: held between ×0.4 and ×3 (72.2) |
| C-4 | D-R45 (traffic yields to ex-police Marshals) contradicts D-R203 (traffic doesn't help either racer). Found by reading Gate 13 before writing. | **Medium** | Fixed: yielding is a reaction to the car's look, a stated trait anyone can use. A note goes into Gate 61 (72.3) |
| C-5 | Garage raids taking ghost cars without warning would feel unfair. | **Medium** | Fixed: only at Wanted, with a patrol outside the night before and the lookout's warning (72.6) |
| C-6 | Racing heat could clash with the Era 2 wanted system. | **Medium** | Fixed: one shared heat; racing feeds it up to 79, and the Era 2 system owns Burning (72.1). Ledger L-111 flags the hand-over to that program |
| C-7 | The heat numbers, stop chances and raid chances need tuning. | Small | Ledger L-110 (Gate 95) |

**Verdict:** PASS after fixes C-1 to C-6.

Progress: 72 of 100 | Ledger: 110 small issues (29 closed) | Next: Gate 73 Secret and dark races, and the crowd.
