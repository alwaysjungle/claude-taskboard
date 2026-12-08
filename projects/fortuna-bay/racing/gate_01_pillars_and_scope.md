# Fortuna Bay Street Racing: Road to 100
## Gate 1: Feature pillars and scope

*Era 2 content. Status: PASSED by self-critic (pending director veto). Draft 1, 7 December 2026.*

**Goal.** Fix what the street racing feature is, what it promises the player, what it contains and what it does not, so that every later gate can be checked against it.

**Pass criteria.**
1. Pillars are few, testable and traceable to the fixed rules and the 14 Era 2 pillars.
2. Scope lists every content area the 100 gates will deliver, with target counts.
3. Out-of-scope is explicit, and every dependency on another program is a flagged assumption.
4. "The most exciting street racing game" is turned into measurable targets, not adjectives.
5. No fixed rule is changed. No real maker, model, brand or catchphrase appears.

---

### 1.1 The feature in one paragraph

After the story ends, Fortuna Bay's night belongs to the racers. On the Night Ring, an elevated expressway loop full of live traffic, and on the 16 km mountain road, drivers flash their lights, pull alongside and duel one on one. Each driver has a **Nerve** bar: pass close, draft, lead and hold clean lines and the rival's Nerve bleeds; scrape, hit walls and fall back and yours does. Empty Nerve loses. Every rival cracks in their own way. Between races you live in the garage: real parts with real numbers, paint, wraps, rims, tyres and sponsor stickers, on a roster of 500 cars from 60 invented makers, each based on a real-world car's look and performance with none of its branding. Nobody tells you where the racing is. You find it through rumours, crews and the night itself. At the top it is for keeps: pink slips, blown engines and the long walk home.

### 1.2 The ten racing pillars

Each pillar has a test that a later gate must pass. "Era 2 pillar" shows which of the 14 canon pillars it serves.

| # | Pillar | What it means | The test a gate must pass | Era 2 pillar |
| --- | --- | --- | --- | --- |
| RP-1 | **The duel is the heart** | Every system (cars, parts, tuning, rivals, events) exists to make the one-on-one Nerve duel richer. Other formats (touge, drift, drag, sprint, crew battles) are the duel's cousins and use Nerve or a named variant of it. | Every gate names how its content changes a duel. A system that does not touch a duel, a car or a rival is cut. | 1, 2 |
| RP-2 | **Three inputs to race, a lifetime to master** | Minute one: steer, throttle, brake. Mastery lives in lines, drafting timing, traffic reading, Nerve management, tuning and rival knowledge. | A new player wins their first duel without reading any text. A top player beats a same-kit mid player 9 times in 10. | 1 |
| RP-3 | **Gear decides who can compete, skill decides who wins** | Parts give real stat changes. A car's Street Index (SI, Gate 4) sets which duels you can enter and win. Inside a class band, skill decides. | Stock vs fully kitted in the same class: the kitted car wins with equal driving. Within 25 SI points: a measurably better driver wins more than 80% of duels. | 5 |
| RP-4 | **Fair and readable, no tricks** | No rubber-band AI, no catch-up boost, no glowing route lines, no hand-holding UI. Every comeback is an earned mechanic the leader can see and answer (Gate 5 designs it). | The AI's car has exactly its listed stats at all times. Every comeback tool has a visible tell and a counter. | 13 |
| RP-5 | **Every car is a character** | Lots of cars, each with a maker, a heritage, a sound, a flaw and a reason to own it. Cars carry history: wins, owners, dents, the plates it took. | 500 raceable cars, none a stat clone of another. Each has a one-line flaw and a one-line reason to want it. | 3, 12 |
| RP-6 | **Found, not marked** | Rivals, meets and secret races are found through rumours, crews, sounds, lights and places. The map never marks a race. | Zero map markers for racing content. Every racer and event has at least two in-world ways to be found. | 7 |
| RP-7 | **For keeps** | Pink slips, the Welcher Blacklist, Trophy Lots, engine risk from boost without support. Losing costs something real. | Every race tier above the first has a stake that cannot be undone by retrying. | 6 |
| RP-8 | **You are competing for something** | Crowds at the pull-offs, phone flashes, commentators, replays, magazine covers, your name on the wall. | Every duel above the lowest tier has a crowd, a voice and a replay. Every win changes how the city talks about you. | 8 |
| RP-9 | **The night is an escape** | No chores: no fuel stops, no insurance forms, no washing the car. Garage time is play, not admin. Garage to duel in under 60 seconds. | No mandatory step in the loop that a player would describe as busywork. | 9 |
| RP-10 | **Two registers, one voice with an edge** | The top crews (above all the Kuro-Kai mountain-pass crews) are played dead straight. Lower crews can be satire. Every rival and announcer is prejudiced, profane where it fits and never sanitised. | No top-tier crew is ever the joke. Every bark passes the tone bible's three-question test. | 10, 11, 14 |

**When pillars pull apart:** hard limits, then the fixed rules of this prompt, then RP-4 (fair), RP-1 (the duel), RP-3 (gear and skill), then the rest.

### 1.3 The excitement contract

The director wants "the most exciting street racing game". These are the measurable targets every later gate is checked against. Values are targets for an average duel at the stated tier and are tuned in Gate 96.

| # | Target | Value | Why it matters | Owning gates |
| --- | --- | --- | --- | --- |
| EX-1 | Duel length | 45 to 120 s (Tier 1 to 3), 90 to 240 s (Tier 4 to 5), up to 9 min for touge and boss duels | Short enough to chain, long enough to swing | 5, 59, 64 |
| EX-2 | Nerve swings | At least 3 lead or Nerve-lead changes in a close duel (within 25 SI) | Back-and-forth is the core thrill | 5, 59 |
| EX-3 | Near-miss rhythm | A traffic event (pass, gap, block, near miss) every 4 to 8 s at racing pace on the Night Ring | Traffic is the opponent's ally and yours | 61 |
| EX-4 | Speed ceiling | Class D cars top out around 170 km/h and Class C around 190 to 220 km/h; legends and one-offs pass 340 km/h | A ladder you can feel in your hands | 3, 4, 11 to 18 |
| EX-5 | Reveal rhythm | One big view opening up every 90 s at race pace (map canon) | The city sells the speed | 63, 64 |
| EX-6 | Crack moments | Every named rival has a visible "crack" when their Nerve breaks (a lift, a wobble, a wild move, a flash of the hazards) | You see your pressure land | 5, 87 |
| EX-7 | Stakes density | From Tier 3 up, at least 1 in 4 duels the player enters carries a real stake (pink slip, part, rep or title) | Fear of loss sharpens every metre | 69, 74 |
| EX-8 | Discovery rhythm | A new rumour, rival sighting or secret race reachable within 10 minutes of night driving at any point before Tier 5 is cleared | The night always has something | 71, 76, 89 |
| EX-9 | Garage payoff | Every purchase above $5,000 changes the dyno or telemetry in a way the player can see before leaving the garage | Money feels like speed | 47, 49, 50 |
| EX-10 | Aura | Every win above Tier 2 is shown back to you: replay, photo, a commentator line, a crowd reaction or a magazine mention within 24 game hours | Winning carries weight | 73, 91 |
| EX-11 | Engine-risk fear | A player running boost without support hears the warning and has a 10 to 35% chance per heavy-boost duel of a failure (Gate 43) | Greed has a price | 29, 43 |
| EX-12 | Variety | No two duels in a row against the same rival archetype unless the player seeks it | Freshness | 76, 87 |

### 1.4 Scope: what the 100 gates deliver

| Area | Content | Target count | Gates |
| --- | --- | --- | --- |
| Foundations | Pillars, glossary, stat model, classes and Street Index, Nerve, controls, damage, progression, money | 10 systems | 1 to 10 |
| Makers | Original manufacturers across six families: Japanese-style tuners, American muscle, European exotics, kei and hatchbacks, vans and trucks, legends and one-offs | 60 makers | 11 to 18 |
| Cars | Raceable cars with full stats | **500 cars**: 440 buyable, 40 rare or hidden (barn finds, kits), 20 one-offs and rival-only (won only by pink slip). Every car is based on a real-world car (team-only design reference) with original maker, name and badges. | 11 to 25 |
| Car variants | Trims and factory specials of a base model, counted separately only when stats differ | About 150 trims on top of the 500 | 11 to 18, 23 |
| Parts | Every part category with tiers and stat effects | 24 categories, 5 tiers, about 900 part SKUs | 26 to 45 |
| Parts brands | Original part makers | 40 brands | 39 |
| Stores | The six named stores, each with a distinct inventory and character | 6, plus junkyards, black market and prototype sources | 40 to 42 |
| Tyres and rims | Compounds, sizes, wear, heat; rim makers and designs | 8 compounds, 12 rim makers, about 140 rim designs | 36, 37 |
| Cosmetics | Paint, finishes, wraps, livery editor, body kits, lights, underglow, tint, interiors, sound | About 1,200 cosmetic items | 51 to 56 |
| Sponsor stickers | Sticker sponsors, +1 hp each, cap +15 | 45 sponsors | 38, 90 |
| Garage | Spaces, install flow, tuning, dyno, telemetry, test track, crew garages | 4 garage sizes | 46 to 58 |
| Race formats | Nerve duel, touge, sprint, circuit, point-to-point, drift battle, drag and roll racing, crew battles, secret and dark races; the official competition (SC-13) | 9 formats | 59 to 75 (D-R87) |
| Stakes | Pink slips, the Welcher Blacklist, Trophy Lots | 3 systems | 69, 70 |
| Rivals | The city's real gangs, each fielding a racing team in their own rides, in the official Fortuna Bay competition (SC-13); freelance wheelmen; the legendary Night Stalker | **300 named rivals** from the factions (SC-13 table), about 20 faction aces as bosses, 1 legend | 76 to 88 |
| Culture | Meets, sponsors, media and magazines, leaderboards, collecting, live events and seasons, multiplayer racing | 7 systems | 89 to 94 |
| Lock | Item database, balance, art and audio briefs, the first ten hours, ledger clear, design bible | 6 deliverables | 95 to 100 |

**"Lots of cars" decision (revised 7 Dec at the director's request, "should feel like forza selections").** 500 raceable cars across every era from the 1930s to today, the breadth of a big modern racing game. With trims that is about 650 driveable configurations, before parts. Every car must earn its slot (RP-5). Gate 24 cuts any car that is a stat clone; cut slots are refilled, not lost.

### 1.5 Out of scope

| Out of scope | Who owns it | How racing handles it |
| --- | --- | --- |
| Story, including Ryo's Era 1 races, Lev Volkov and Masaru Kanzaki "the Emperor" | Story program | Racing never writes story. Any Era 2 appearance of a story character is proposed and flagged for the story thread (Gate 86). |
| Map layout, road geometry, district placement | Map program | Racing states **needs only** (Gate 63, 64): lengths, lane counts, pull-off counts, sightlines. |
| The wider economy: prices outside racing, laundering rates, income from other activities | Era 2 Gate 4 (economy) | Racing uses working dollar figures, flagged, and reconciles once Gate 4 passes. |
| Other activities: Cradle Death Race, Cradle Carnage, car combat, robot fights | Era 2 program | Not designed here. Shared parts or cars are flagged, not specified. |
| Motorcycles, boats, aircraft | Era 2 vehicles | **Decision D-R03:** cars only (including vans and trucks). Bikes are flagged as a possible later expansion. |
| General police and wanted system | Era 2 program | Gate 72 designs only how police and heat behave during and around races. |
| Multiplayer framework and persistence | Era 2 Phase 1 | Gate 94 designs racing on top of it. |

### 1.6 What stands of racing in Era 1 (depth standard h)

- The Night Ring, the mountain road, the six named stores and the garages exist as world in Era 1. Stores sell ordinary parts; the deep catalogue opens in Era 2. **(Assumption A-07, flagged for the story thread.)**
- Ryo's story races belong to the story. The Era 2 duel system, Nerve, pink slips for the player, crews and the Night Stalker are Era 2 only.
- Pull-offs on the Night Ring can show parked cars and a few loiterers in Era 1, with no challenges. In Era 2 they fill with crews.

### 1.7 Depth standard for the feature as a whole

| Layer | Racing |
| --- | --- |
| (a) Minute one | You see headlights flash in your mirror on the Night Ring. You flash back. The bars appear. You race. No text. |
| (b) Hour ten | You know three crews, own three cars, have a tuned Tier 2 build, have lost a car to a pink slip and won one back. You read traffic and draft on purpose. |
| (c) Hour fifty and mastery | Tier 4 and 5 duels, the Kuro-Kai passes, boss duels, a car collection with history. The best players read each rival's crack, tune per route and per night, and hold Nerve through traffic other players lift for. |
| (d) Customization | Performance parts (change play), tuning (change play), cosmetics (show status), stickers (both: +1 hp each). Every item is tagged "play", "status" or "both". |
| (e) Stakes | Pink slips, engine failure, the Blacklist, titles and rep. |
| (f) Money | Payouts in dirty cash; dealers need laundered cash for certified cars. Big things worth saving for: legend cars, prototype parts, a crew garage. |
| (g) Links | Economy (cash, laundering), certifications, heat, the rumour engine, fashion (driver look at meets, flagged), bases (garage spaces), multiplayer. |
| (h) Era 1 | See 1.6. |

### 1.8 Assumptions (flagged)

| ID | Assumption | Owner to confirm |
| --- | --- | --- |
| A-01 | Working dollar figures for all racing prices and payouts, scaled to Era 2 Gate 4 once it passes | Era 2 economy |
| A-02 | Race payouts and pink-slip cash are dirty cash; certified dealer cars need laundered cash (fixed rule) | Era 2 economy |
| A-03 | The Night Ring is an elevated loop of about 30 km with six pull-offs (SB-023), three to four lanes each way, toll plazas, tunnels and junctions | Map program |
| A-04 | The mountain road is about 16 km (12 km climb, 4 km far side), two lanes, guard rails and drops (map canon) | Map program |
| A-05 | Era 2 has a day and night clock; racing activity peaks 22:00 to 04:00 game time | Era 2 program |
| A-06 | A rumour engine exists (Era 2 Phase 1) that racing can feed with rumours, sightings and tip-offs | Era 2 program |
| A-07 | The stores and roads exist in Era 1 with an ordinary inventory | Story and map |
| A-08 | Era 2 multiplayer allows other players to appear on the Night Ring | Era 2 program |
| A-09 | Era 2 laundering turns dirty cash clean at 75 to 90%, with capacity limits (Gate 22.7) | Era 2 economy |
| A-10 | Every Era 2 player starts with a rented Lock-up garage, first week paid (Gate 46, D-R157) | Era 2 sandbox program |
| A-11 | Era 2 has a weather system with dry, damp, rain, storm and fog states that racing can read (Gate 62) | Era 2 sandbox and map programs |
| A-12 | A straight desert highway of about 12 km on Sector 51's outskirts can be closed for top-speed runs (the Long Road, Gate 66) | Map program |
| A-13 | The Era 2 world clock runs one game day in 48 real minutes, so a racing season of 7 game weeks is about 39 hours of play (added at Gate 93) | Era 2 program |
| A-14 | Era 2 lets the player reach a car before the Ring's racers notice them; racing gives no starting grant (Gate 98, D-R378) | Era 2 sandbox program |

### 1.9 Naming flags raised at Gate 1

| Name | Issue | Handling |
| --- | --- | --- |
| **Night Stalker** | The naming bible flags it: it is the press name of a real criminal. The prompt lists it as an existing name. | **Decision D-R04:** "Night Stalker" is kept as the **design label** in these documents. Its in-game name is proposed as **"the Last Toll"** (screened: no known racing character, car or film by that exact name; near-hits are generic phrases only). Director to rule. |
| Atelier Veloce | "Veloce" is used by a real maker as a trim name | Existing name, not ours to rename. Ledger L-01. |
| Redline Supply | Shares "Redline" with the GDD crew "Redline crotch-rockets" | Ledger L-02 |

### 1.10 Decisions list (opened at Gate 1)

| ID | Decision | Reason |
| --- | --- | --- |
| D-R01 | 500 raceable cars (440 buyable, 40 rare or hidden, 20 one-offs and rival-only), about 150 trims on top, from 60 makers (revised from 150 / 30) | The director asked for "lots of cars ... forza selections" |
| D-R37 | Every car is based on a real-world car's look, era and performance. The real car is a **team-only design reference** column. In game: invented maker, model name, badges and logos; the body is reworked so no grille, badge, light signature or famous design mark is copied 1:1 | The director: "real world cars none of their branding". Copying protected design marks exactly is a legal risk; reworking keeps the car recognisable as its type |
| D-R02 | 300 named rivals | Builds on SB-024 "the Thousand Plates"; enough that the night never repeats faces too soon |
| D-R03 | Cars, vans and trucks only. No motorcycles in racing v1 | The duel, garage and stat model are car-shaped; bikes would need their own Nerve physics |
| D-R04 | "Night Stalker" kept as design label; in-game name proposed "the Last Toll" | Naming bible conflict |
| D-R05 | Units: km/h, hp, kg, Nm | Map canon uses km; hp is the sticker rule's unit |
| D-R06 | The car rating is called the **Street Index (SI)** to avoid clashing with Era 2's "Kit Rating" | Clear, original, defined in Gate 4 |
| D-R08 | Every performance part changes the car's real physics values, per car; nothing performance-related is a fake number (SC-1) | Director's request; also enforces "parts give real stat changes" |
| D-R09 | The used car and parts markets are living, player-facing systems where the player buys and sells (SC-6, SC-7) | Director's request |
| D-R10 | Damage persists until repaired and affects physics; racing is a crime with heat, impound and live police during races (SC-8 to SC-11) | Director's request: "real risks", "dmged for good", "cops may come" |
| D-R07 | The program's documents live in `/mnt/project-files/racing/`, one file per gate, plus a running `racing_ledger_and_decisions.md` | Easy to find, hand off and review |

### 1.12 Scope amendment (director's request, 7 Dec 2026)

The director asked for "body kits, upgrades, paint jobs, tires, rims, everything, racing physics for every car after every upgrade, garage menu to upgrade and used car and part market". These are now hard scope commitments, each with a test.

| # | Commitment | Test a gate must pass | Gates |
| --- | --- | --- | --- |
| SC-1 | **Per-car physics after every upgrade.** Every car has its own physics profile (mass and balance, power curve, gearing, tyre grip and heat, suspension, aero, drivetrain). Every installed part changes that profile's actual simulation values, not a cosmetic number. A car with a new turbo, wing or set of rims drives differently, and the change can be measured on the dyno and the test track. | Any two builds of the same car that differ by one performance part show a measurable difference in at least one of: dyno curve, 0 to 100 km/h, top speed, lateral grip, braking distance, or handling trait. Cosmetic-only parts change nothing except where they add weight or drag (wings, widebody, heavy rims), and that change is shown. | 3, 26 to 37, 44, 48 to 50 |
| SC-2 | **Body kits for every car family.** Bumpers, side skirts, wings, spoilers, bonnets, widebody, diffusers, from original kit makers. | Every buyable car has at least 3 full kits plus individual pieces; legends and one-offs have at least 1. | 53 |
| SC-3 | **Everything upgradeable.** Engine, induction, fuel, drivetrain, suspension, brakes, weight, aero, electronics, tyres, rims, stickers. | All 24 part categories apply to every car, except where a car's flaw blocks one (stated per car). | 26 to 45 |
| SC-4 | **Full paint, tyres and rims.** Paint types and finishes, wraps and livery editor, tyre compounds and sizes, rim makers and designs. | As in 1.4 (8 compounds, 12 rim makers, about 140 rims), plus per-car rim fitment. | 36, 37, 51, 52 |
| SC-5 | **A garage menu that feels like a modern racing game.** Browse by category, see the part on the car, see the stat and physics change before buying, install, then test on the dyno or test track. | Before purchase the player sees the before and after for every affected stat and the new SI. | 47 |
| SC-6 | **A living used car market.** Private sellers, auctions, rivals' cars, impound and Trophy Lot sales. Every used car has mileage, condition, history, previous owners and installed parts. The player can sell cars there too. | At least 40 used listings live at any time, refreshing on the world clock, found through papers, notice boards, meets and word of mouth (no markers). | 21, 22, 70 |
| SC-7 | **A used and salvaged parts market.** Used parts with wear and condition, junkyard pulls, parts from wrecked rivals, and player-to-player trades. | Every new part also exists used at a lower price with a condition grade that affects stats or failure risk. | 41, 94 |
| SC-8 | **Living the life of a street racer.** Racing is a life, not a menu of events: you drive to the scene, wait at pull-offs, get called out, run from cops, nurse a hurt car home, owe money, and get known. | Every racing session starts and ends in the open world. No race is entered from a menu or fast-travel list. | 8, 60, 89 |
| SC-9 | **Damage is permanent until repaired.** Every scrape, dent, bent wheel, cracked radiator and worn part stays on the car across sessions until the player pays to fix it. Damage changes physics (alignment pull, lost downforce, overheating, lost power). | A damaged car drives measurably worse in the next race and the one after, until repaired. Repairs cost money and garage time and are chosen by the player (cheap and partial, or full). They are a decision, not a minigame, so RP-9 still holds. | 7, 43, 47 |
| SC-10 | **It is illegal.** Street racing is a crime in Fortuna Bay. Racing builds heat, unregistered mods and missing certifications draw attention, and racers' cars can be impounded. | Every race format states its heat cost. Being caught can cost the car (impound), cash (fines and bribes) or rep. | 22, 60, 72 |
| SC-11 | **Cops spice things up.** Police can turn up during any street race: a patrol in traffic, a speed trap, a roadblock, a raid on a meet. A duel can become a two-car chase with both racers still on the Nerve bars. | Police arrival is driven by heat and location, never scripted to a race. A player can win a duel while losing the cops, or lose both. | 61, 72, 89 |

**Decisions added:** D-R08, D-R09, D-R10.

**Second amendment (director's request, 7 Dec 2026):** "there should be street race parties in the streets, should feel like a fast and furious movie, sexy girls walking around, hoods popped showin off cool engines etc"

| # | Commitment | Test a gate must pass | Gates |
| --- | --- | --- | --- |
| SC-12 | **Street race parties.** Big, loud, glamorous street parties: a closed-off block or car park at night, music from car sound systems, a dense crowd of racers, crews, promoters and good-looking, stylish people dressed for the night out (women and men), a flag-dropper, hoods popped all along the line to show off engines, phones and cameras up, side bets and cash in hand. It should feel like the big street-race party scene in the genre's films, but no film's characters, cars, liveries or scenes are recreated (D-R55). | Every party also has a loop job, so it is never just dressing (D-R65). **Hood up:** popping your hood lets the crowd and rivals read your build, which earns Rep and draws call-outs from rivals in your class (and tells them your weak spot). **Crowd:** the crowd pot and side bets (Gate 9) are biggest here, and the crowd's attention is how a Nobody gets noticed. **Risk:** a party's size raises heat, and a police raid (SC-11) scatters it mid-race. **Found, not marked:** parties are found through rumours, flyers and texts from contacts, and the location changes each time. The crowd reacts live to the race (cheers, gasps, crowd surging to the line), and its size and energy rise with the stakes and the names racing. | 60, 89, 72, art and audio briefs 97 to 98 |

**Decisions added:** D-R76 (SC-12).

**Third amendment (director's request, 7 Dec 2026):** "this would be the official fortuna competition you face other gangs and their rides, not street racer gangs but the real gangs"

| # | Commitment | Test a gate must pass | Gates |
| --- | --- | --- | --- |
| SC-13 | **The official Fortuna Bay competition, raced against the city's real gangs.** The street parties (SC-12) are the venues of the city's underground championship. Every rival belongs to one of the factions from the project briefing (section 6) and drives that faction's own kind of car. There are no invented racing-only crews. Teams are seeded by pedigree, following the GDD rule that every gang fields a team in every sub-game: low-tier gangs in the play-ins, wildcards and mid-tier gangs in the playoffs, and the six great houses as the championship bosses. The highway gangs already in canon (2 Fast 2 Familia, Blown-V8 Wreckers, Touge Drift Kings, Baja Trophy Raiders) are the racing-native gangs of the lower tiers. | Every named rival has a faction, a ride that fits it and a place in the competition's seeding. The great houses are played straight (canon tone rule 8); the low and mid tiers carry the satire. Racing against a faction has consequences outside racing: standing with that faction (Era 2 gang system), turf, and who comes for you after a pink slip. | 76 to 88, 60, 69, 70, 89 |

**How the competition works (outline; detail in Gates 76 to 89).**
- **The sanctioning body is the Peninsula Club** (briefing 6.2), the contract killers' hotel turned arbitration court. It rules on pink slips and keeps the Welcher Blacklist. A gang that welches answers to the Club, which is why even the great houses hand over the keys. *(Working proposal, flagged for the story thread: Gate 86.)*
- **Hosts rotate by turf.** Each faction hosts parties on its own ground, which sets the party's flavour and the home team's advantage: the Castellano docks in Little Italy, the Bratva's end of the docks, the Red Lotus in the Chinatown gorge, the Kuro-Kai on the bluff and the 16 km mountain road, the Sovereign Crown in the Hood, the Eclipse at the Marina, and the El Barrio drag avenue for the highway gangs.
- **Seasons and tiers.** The player's tier ladder (Gate 8) maps onto the seeding. Nobody and Regular race the low-tier play-ins. Known and Feared race the wildcard and mid-tier playoffs. Name on the Wall races the great houses. Legend is the championship plus the Night Stalker.
- **Open-road duels stay.** Away from the parties, the same gang drivers cruise the Night Ring and the mountain road and can be flashed for duels. Every rival is still found, not marked.
- **Freelance wheelmen replace the Strays.** These are unaffiliated drivers who race for any gang that pays, in the mould of Ryo, who "belongs to nobody". A gang can hire one against you, and you can hire one too.

**Rival allocation (300 named, working numbers for Gate 76).**

| Group | Factions and rides (first pass) | Named racers |
| --- | --- | --- |
| Great houses (championship) | Castellano Commission: Italian exotics and long-bonnet GTs · Volkov Bratva: heavy German saloons and armoured four-by-fours · Red Lotus Triads: tuned imports and luxury saloons, immaculate · Kuro-Kai Syndicate: Japanese tuners, plus 4 mountain pass crews · Sovereign Crown: American muscle and lowriders in purple and gold · Cártel del Eclipse: hypercars and armoured SUVs, never a scratch | 18, 18, 18, 28, 20, 18 = **120** |
| Wildcards (playoffs) | G-Mafia: impeccable classic European GTs · Sneakerheads / Deadstock Cartel: limited-run hype cars, kept "deadstock" | 14, 12 = **26** |
| Mid tier (playoffs) | The Chosen Ones, the Lab Coat Cabal, the Black Cats, Men In Suits. The other mid-tier factions are decided at Gate 76. | 6 each = **24** |
| Highway gangs (play-ins and the Night Ring) | 2 Fast 2 Familia: neon tuned imports · Blown-V8 Wreckers: muscle · Touge Drift Kings: drift cars on the mountain · Baja Trophy Raiders: desert trucks | 16, 14, 14, 12 = **56** |
| Low-tier street circus (play-ins) | Purse-Head Moms: hot minivans (Gate 17) · Las Tóxicas: convertibles · Rugpull Boyz: leased supercars mid-repossession · Alpha Swole: lifted trucks, livestreamed · Iron Hogs MC: pickups (racing is cars only) · Trailer Park: farm trucks · Iron Cradle Scrappers: rat rods from junk · Copper Tweakers · LARPers | 8, 8, 6, 6, 6, 6, 6, 4, 4 = **54** |
| Freelance wheelmen | Unaffiliated hired drivers | **13** |
| **The secret top tier** (SC-14) | The alien tourists | **6** |
| Legend | The Night Stalker (in-game "the Last Toll", D-R04) | **1** |
| **Total** | | **300** |

Troop 66 enters no racing team: nobody races a scout troop (canon 3.3). Gate 76 checks whether that is itself a joke worth keeping.

**Decisions added:** D-R81 (SC-13). It replaces the 7 invented crews, the 40 Strays and the racing-only crew names in Gate 1.4. Earlier gates that say "crew" (Gates 5, 8 and 9) now mean a faction's racing team, and their mechanics are unchanged.

**Fourth amendment (director's request, 7 Dec 2026):** "you work your way from low tier all the way up to top tear secret race is the alien tourists who come to Fortuna as invincible tourists to live like crazy humans lol"

| # | Commitment | Test a gate must pass | Gates |
| --- | --- | --- | --- |
| SC-14 | **The secret top tier: the alien tourists.** Above the great houses' championship sits a race nobody admits exists. A handful of off-world tourists (the briefing's Disguised Aliens, in their "Fellow Human" outfits) visit Fortuna Bay to live like crazy humans, and street racing is the craziest thing they've found. They can't be hurt, so they drive with no fear at all: full throttle through traffic, flat through the mountain's last hairpin, laughing. Era 2 only; nothing of this is seen in Era 1. | The player reaches it only by climbing the whole ladder (the great houses' championship won, or Name on the Wall plus a rumour chain), and it's found, not marked. **They're beatable on skill, never by rubber band.** They drive L-class cars at the top of the stat model, never beyond it. Because danger means nothing to them, Pressure from risky moves does nothing; their Nerve drains only from **being outdriven** (gap held, cleaner lines, sections lost), so beating them is the purest skill test in the game. **Risk and stakes:** they bet absurd things (a pink slip for a car you've never seen, cash in mint banknotes with consecutive serials), and **Men In Suits** (the mid-tier faction that hunts them) turn up at their races the way cops turn up at street races (SC-11). Being seen winning against them draws MIS heat. | 74, 86, 72 |

**Where it sits.** Play-ins (low tier) → playoffs (wildcards, mid tier) → the great houses' championship → **the tourists' secret race**. The Last Toll (the Night Stalker) stays the one legend encounter, a myth that can appear at Legend tier any time. Six tourists are added; the freelance wheelmen drop from 19 to 13 to keep 300 rivals.

**Decisions added:** D-R88 (SC-14).

---

### 1.11 Critic pass (fresh, harsh)

| # | Issue | Size | Fix |
| --- | --- | --- | --- |
| C-1 | "Night Stalker" collides with the naming bible's real-criminal flag. Using it in in-game text would break a canon rule. | **Large** | Fixed: design label only, in-game name proposed (D-R04). |
| C-2 | "Most exciting" was an adjective with no test. | **Medium** | Fixed: excitement contract EX-1 to EX-12 with numbers and owning gates. |
| C-3 | Scope did not say whether motorcycles are in. The "Redline crotch-rockets" GDD crew implies bikes. | **Medium** | Fixed: D-R03, out of scope, flagged as expansion. |
| C-4 | RP-3 test "more than 80% wins within 25 SI" depends on a scale not yet defined. | **Medium** | Fixed: named the Street Index (D-R06) and tied the test to Gate 4. |
| C-5 | Pillars did not say which wins when they conflict. | **Medium** | Fixed: priority order added under 1.2. |
| C-6 | Era 1 standing was not stated (Era 2 depth standard h). | **Medium** | Fixed: section 1.6 and A-07. |
| C-7 | "Atelier Veloce" uses a real trim name. | Small | Ledger L-01 |
| C-8 | "Redline Supply" vs "Redline crotch-rockets" name clash. | Small | Ledger L-02 |
| C-9 | 900 part SKUs and 1,200 cosmetics are estimates with no breakdown yet. | Small | Ledger L-03 (resolved at Gates 26 and 51) |
| C-10 | EX-11 failure chance is a placeholder that may conflict with Gate 43. | Small | Ledger L-04 |

**Verdict:** PASS after fixes C-1 to C-6.

### Ledger (running)

| ID | Gate | Issue |
| --- | --- | --- |
| L-01 | 1 | "Atelier Veloce": "Veloce" is a real maker's trim name. Director to rule or rename. |
| L-02 | 1 | "Redline Supply" shares a word with the GDD crew "Redline crotch-rockets". |
| L-03 | 1 | Part SKU and cosmetic counts are estimates. |
| L-04 | 1 | EX-11 failure chance is a placeholder until Gate 43. |

---

Progress: 1 of 100 | Ledger: 4 small issues | Next: Gate 2 Glossary and naming rules for makers, models and parts. Wait for "go".
