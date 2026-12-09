# Gate 4: The Era 2 economy model (version 1)

This is the deliverable of roadmap Gate 4 (`../01_roadmap.md` version 7). It needs Gates 1 and 2, which have both passed. It builds on Appendix C.6 ("Gearing Up Costs Money"), C.13 and C.14 (anti-farming), session 1 (Appendix D, SB-001 to SB-048), Rachel's XD-04 and XD-05, Gate 1's XC-01, XQ-01, XQ-18, XQ-21 and XQ-22, and Gate 2's pillars P4 (money has a purpose), P6 (permanent stakes) and P13 (no forgiveness).

**Every number in this model is a tuning placeholder (program R-10).** The numbers still add up: one item has one price, and the spreadsheet `gate-04_economy_model.xlsx` holds the same numbers as this text, both written from one data file. Gate 92 re-checks every later gate's prices against this model.

It holds:
- **A.** What money is: physical cash, and what is not cash (XC-01).
- **B.** Clean and dirty money, and laundering.
- **C.** Progression stages, income by activity, and three play styles.
- **D.** Hours of play to each big purchase, at three play styles.
- **E.** The three ladders no source prices: plots up to the private island, body sculpting, and the sponsor challenge.
- **F.** The price register: every price in Appendix C and session 1.
- **G.** Upkeep.
- **H.** Sinks, and the purpose test.
- **I.** The anti-farming rules.
- **J.** Open questions, and what is carried.
- **K.** Record (author's self-check).

**Units.** Earn rates and upkeep are per hour of play. Where a source prices something per in-game day, week or year, this model reads one in-game day as one hour of play, a week as 7 hours and a year as 365 hours (a placeholder until the world clock is set; J2).

## A. What money is (XC-01)

**Working assumption (XQ-01, pending the story thread):** in Era 2 the player's money is physical cash. DOC-04 19.3 rules that "No Funny Money" is not a rule of the world and leaves "whether the player's own money must be carried and stored" to the economy (19.3 point 3). C.6 makes it Rachel's call for Era 2 ("every big purchase is also a haul"). This model takes C.6's reading for the player's own money only: the world keeps its banks, cards and wires, but the player's empire runs on cash, because it is dirty, watched and fought over. This does not contradict 19.3, which leaves the question open; it answers it for the economy. XC-01 stays in the conflict register as pending until the story thread confirms (J1).

| Form | Physical? | How it moves | Notes |
| --- | --- | --- | --- |
| Cash, dirty and clean | Yes | Carried, driven, flown or shipped; stored in safes | $1M in hundreds weighs about 10 kg (C.6). Raiders take at most 25% of a safe per raid (C.3) |
| Goods that hold value (watches, chains, art, cards, sneakers, trophies, pedigreed guns) | Yes | Carried, displayed, stolen | Turn back into cash only through the fence ladder (SB-040): pawnshop 30%, fence 50%, Frostline 70% if graded, The Gavel 90% to 300% |
| Vehicles and pink slips | Yes | The title paper travels with the car | A pink slip is the stake in C.11 and SB-022 |
| Deeds | Yes | Hauled to the seller with the cash (C.3) | |
| Bates bills (bandwidth, Premium Tier, SmartShot subscriptions) | A debt, paid in cash | Paid at any Bates kiosk; an unpaid bill throttles the service | No bank balance: the bill is a running tab |
| Store reputation, Presence discounts | No | A price effect, not money | Capped (I6) |
| Bank accounts, cards, wires | Not for the player | The world has them (19.3); the player's empire does not use them | If the story thread rules otherwise, A and B change, and the hauls go (J1) |

**Carrying cash.** Pockets $20k; a backpack $500k (5 kg); a duffel $1M; a car boot $20M; a van $60M; an armoured truck $150M; a cargo plane or a ship beyond that. A private island bought for $600M is about 6 tonnes of cash: a convoy or a ship, and the biggest haul in the game.

## B. Clean and dirty money

- **Dirty cash** comes from crime: robberies, heists, contracts, street racing, rackets, fakes, the resale floor, the pimp empire. **Clean cash** comes from sanctioned purses (the Apex tiers, the death matches, Citizen Strike, Concrete Jam's gate money, Bolt Club purses), bounties, cons run clean (SB-015), and laundering. Section C's activity table marks each source.
- **Who wants clean cash:** dealers of certified vehicles, flight schools and marinas (C.6); deed sellers for Medium plots and up (a Small plot takes any cash: a house, a trailer, a corner unit); the fashion houses (SB-034) and the high-end stores (XQ-18, working assumption yes); The Gavel and the art trade; Bates (body sculpting, sponsor challenges, bandwidth, subscriptions) and every sanctioned buy-in.
- **Everyone else takes any cash:** street labels and the resale floor (SB-035, SB-037), arms counters and back-alley chrome, the Bolt Club's bot sellers, street buy-ins and pink-slip nights, fences, and the Eclipse's narco-sub. F marks each price "Clean only" or "Any cash".
- **Laundering** runs through fronts (C.3). Each front washes up to its capacity per in-game day and keeps a cut:

| Front | Capacity per in-game day | Cut |
| --- | --- | --- |
| Medium base front (laundromat, barbershop, body shop) | $250k | 15% |
| Large base front | $1M | 12% |
| Skyscraper front or casino and club floor | $4M | 10% |
| Your street label (SB-044), by sales | $500k | 12% |
| A club you own (SB-047) | $2M | 10% |

Laundering capacity, not earning, is the Hustler's bottleneck by design: a Hustler who wants an island has to build the fronts to wash it.

## C. Stages, income and play styles

**Stages** are set by net worth (cash plus goods at fence value). The model starts Era 2 with $1M in cash, a working assumption (J3).

| Stage | Name | Net worth |
| --- | --- | --- |
| S1 | Fresh out | Era 2 opens, to $5M net worth |
| S2 | Operator | $5M to $50M |
| S3 | Kingpin | $50M to $500M |
| S4 | Magnate | $500M and up |

**Income by activity**, net per hour of play after that activity's own running costs (buy-ins, ammo, repairs, crew cuts). "—" means not open at that stage.

| ID | Activity | Source | Cash | S1 | S2 | S3 | S4 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A01 | Robbery: stores, banks, armoured cars | C.13; GDD s4, s5 | Pays dirty | $150k | $400k | $900k | $1.5M |
| A02 | Heists and truck hijacks | GDD s8; SB-037 (trucks $200k to $3M in stock) | Pays dirty | $300k | $1.2M | $5M | $12M |
| A03 | Cons and the Big Store | SB-015 (Big Store set-up $500k, take up to $5M) | Pays clean | $100k | $800k | $3M | $6M |
| A04 | Alibi Hotel contracts | C.12 | Pays dirty | $200k | $1M | $4M | $9M |
| A05 | Street racing and pink slips | C.11; SB-022 to SB-026 | Pays dirty | $150k | $900k | $3M | $7M |
| A06 | Sanctioned racing (the Apex tiers) | GDD s8; C.6 buy-ins | Pays clean | — | $1M | $5M | $12M |
| A07 | Concrete Jam (street basketball) | SB-017 to SB-021 | Pays clean | $80k | $500k | $2M | $5M |
| A08 | Bolt Club (robot fights) | C.5; SB-031 | Pays clean | $100k | $900k | $4M | $10M |
| A09 | Cradle Carnage and the death matches | GDD s8; C.6 | Pays clean | — | $1.5M | $6M | $14M |
| A10 | Citizen Strike | C.8; GDD s8 | Pays clean | $250k | $1.2M | $5M | $15M |
| A11 | World boss hunts (bounties, live capture) | C.14; SB-012 | Pays clean | $150k | $1M | $4M | $10M |
| A12 | Pimp empire collections | C.1 | Pays dirty | $80k | $700k | $2.5M | $5M |
| A13 | Base rackets (labs, presses, chop shops) | C.3 operation slots | Pays dirty | $100k | $1.2M | $6M | $16M |
| A14 | Street label and Fashion Week | SB-044, SB-045 | Pays clean | — | $600k | $4M | $12M |
| A15 | Fakes (Street, Batch, Ghost grades) | SB-046 | Pays dirty | $80k | $700k | $3M | $6M |
| A16 | Resale floor flipping | SB-037 | Pays dirty | $50k | $300k | $1M | $2M |

**Play styles.** Each style is a mix of activities by stage. Its rate is the weighted sum of the activity rates, less the stage's upkeep (G).

**Hustler** (Crime first: robberies, heists, contracts, street races).

| Stage | Mix | Gross per hour | Upkeep per hour | Net per hour |
| --- | --- | --- | --- | --- |
| S1 | A01 35%, A02 20%, A04 25%, A05 20% | $192.5k | $10k | $182.5k |
| S2 | A01 10%, A02 35%, A04 30%, A05 15%, A03 10% | $975k | $80k | $895k |
| S3 | A02 40%, A04 30%, A03 20%, A05 10% | $4.1M | $400k | $3.7M |
| S4 | A02 45%, A04 30%, A03 25% | $9.6M | $1.2M | $8.4M |

**Competitor** (Competitions first: racing, Concrete Jam, Bolt Club, Citizen Strike, hunts).

| Stage | Mix | Gross per hour | Upkeep per hour | Net per hour |
| --- | --- | --- | --- | --- |
| S1 | A05 30%, A07 20%, A08 20%, A10 15%, A11 15% | $141k | $10k | $131k |
| S2 | A06 25%, A08 20%, A09 20%, A10 20%, A11 15% | $1.12M | $80k | $1.04M |
| S3 | A06 25%, A08 20%, A09 25%, A10 15%, A11 15% | $4.9M | $400k | $4.5M |
| S4 | A06 20%, A08 15%, A09 30%, A10 25%, A11 10% | $12.85M | $1.2M | $11.65M |

**Mogul** (Empire first: bases, rackets, the pimp empire, labels, fakes, cons).

| Stage | Mix | Gross per hour | Upkeep per hour | Net per hour |
| --- | --- | --- | --- | --- |
| S1 | A13 30%, A12 20%, A15 20%, A16 20%, A03 10% | $82k | $10k | $72k |
| S2 | A13 30%, A12 15%, A15 15%, A14 10%, A03 30% | $870k | $80k | $790k |
| S3 | A13 30%, A12 10%, A14 20%, A03 30%, A15 10% | $4.05M | $400k | $3.65M |
| S4 | A13 35%, A14 25%, A03 30%, A15 10% | $11M | $1.2M | $9.8M |

The Mogul starts slowest and ends near the top: rackets need bases, and bases need money. The Competitor is fastest in the middle, because purses scale with gear (C.8). The Hustler is fastest at the start and is held back later by laundering (B) and by the city getting harder (I). No style is forced: a player can mix all three.

## D. Hours of play to each big purchase

Hours from the start of Era 2, at each style's net rate, if the player **saves everything** and, in brackets, if the player **saves half** and spends the rest on gear, fun and show. The stage changes as net worth crosses each threshold.

| Purchase | Price | Hustler | Competitor | Mogul |
| --- | --- | --- | --- | --- |
| Medium plot (top of band) | $2M | 5 (11) | 8 (15) | 14 (28) |
| Bolt Club champion bot | $3M | 11 (22) | 15 (31) | 28 (56) |
| Abyss-3 research sub (SEA-23) | $3.8M | 15 (31) | 21 (43) | 39 (78) |
| Body sculpt, full remake (low) | $15M | 33 (66) | 40 (80) | 68 (136) |
| Warthog A-10 (F5) | $18M | 36 (73) | 43 (86) | 72 (144) |
| Skyscraper plot (top of band) | $60M | 75 (150) | 76 (152) | 115 (231) |
| G-650 jet (roster top) | $68M | 77 (154) | 78 (156) | 117 (235) |
| Skyscraper fully built (top) | $200M | 113 (225) | 107 (214) | 154 (307) |
| Offshore islet (low) | $250M | 126 (253) | 118 (236) | 167 (335) |
| The private island (low) | $600M | 206 (411) | 182 (365) | 246 (492) |
| The Unlisted Isle | $1.2B | 277 (554) | 234 (468) | 307 (614) |

The island sits at the far end on purpose: XD-05 makes it "the peak of wealth". The first big toy (a Medium plot, a champion bot, the research sub) comes inside the first 40 hours at every style, so every activity has something big worth saving for early (P4).

## E. The three ladders

### E1. The plot ladder (C.3, XD-05)

| Rung | Plot | Source | Price |
| --- | --- | --- | --- |
| L1 | Small plot (house, row house, trailer) | C.3 | $150k to $400k |
| L2 | Medium plot (shop, flex space; 1 front) | C.3 | $750k to $2M |
| L3 | Large plot (warehouse, compound, marina) | C.3 | $3M to $8M |
| L4 | Skyscraper (the tower; top floor yours) | C.3 | $25M to $60M |
| L5 | Skyscraper fully built (20 to 40 module floors and the penthouse fit-out) | C.3 floors $500k to $3M each, penthouse $2M to $20M | $37M to $200M |
| L6 | Offshore islet (a dock, a house, a helipad) | XD-05; map Gate 76; XQ-21 | $250M to $350M |
| L7 | The private island (the peak of wealth) | XD-05: "most expensive plot" | $600M to $900M |
| L8 | The Unlisted Isle (sold only to the holder of its burned deed) | map MI-131; XQ-21 | $1.2B |

The island rungs sit above every tower, fully built, as the map roadmap's Gate 76 requires (acceptance 5: "priced above every tower"). How many islands there are is XQ-21 (working assumption: a small fixed number, sold once each in each player's game). Stein Island and the Supermax island are never for sale (R-8). Island upkeep is in G.

### E2. The body-sculpting ladder (XD-04: "it wont be cheap million easy to do it")

| Rung | What changes | Price |
| --- | --- | --- |
| BS1 | Touch-up: one feature (nose, jaw, eyes, scars) | $1M to $2M |
| BS2 | Face and voice: the whole face, hair line, voice | $3M to $5M |
| BS3 | Body recast: height, build, skin tone | $8M to $12M |
| BS4 | Full remake: anything, sex included (XD-04) | $15M to $25M |
| BS5 | Reversal of any earlier sculpt | The price of the rung it reverses |

Clean cash only, paid to Bates Pharmaceuticals. Procedure, recovery and limits are Gate 33's (including R-8: no sculpt ever produces a childlike body). The ladder starts at $1M, as program section 7 records.

### E3. The sponsor challenge (XD-05; XQ-22)

Pay the event's sponsor, Bates Pharmaceuticals, to challenge a competitor mid-event. Clean cash only.

| Rung | Event tier | Against a player | Against an NPC champion (XQ-22) |
| --- | --- | --- | --- |
| SC1 | Street tier event (street races, pull-offs, Concrete Jam street games) | $250k | $125k |
| SC2 | Mid tier event (pink-slip nights, Bolt Club contender, Citizen Strike) | $1M | $500k |
| SC3 | Top tier event (Apex, Cradle Death Race, Bolt Club champion) | $5M | $2.5M |

Win, and Bates pays a sponsor's bonus of 1.5 times the fee, on air. Lose, and the fee is gone along with whatever the event itself stakes. One challenge per rival per event, and one sponsor bonus per rival per in-game day (I5). The host's revenge ("he may kill you after the game") is Gate 9's, not a price.

## F. The price register (Appendix C and session 1)

Every price in Appendix C v2.12 and session 1 (Appendix D v1), plus the GDD prices those sections cite. "Adopted" keeps the source's price. "Set here" gives a number where the source names a cost but no figure. "Mapped" turns a symbol into C.6's bands. No price in the sources is superseded: they fit one scale, C.6's gear tiers, and the checks under the table show it.

| # | Source | Item | Price | Unit | Cash | Status |
| --- | --- | --- | --- | --- | --- | --- |
| F001 | C.6 | Gear and stats, tier 1 (armour, chrome, weapon mods, sneakers) | $25k | per slot | Any cash | Adopted |
| F002 | C.6 | Gear and stats, tier 2 | $100k | per slot | Any cash | Adopted |
| F003 | C.6 | Gear and stats, tier 3 | $400k | per slot | Any cash | Adopted |
| F004 | C.6 | Gear and stats, tier 4 | $1.5M | per slot | Any cash | Adopted |
| F005 | C.6 | Gear and stats, tier 5 | $5M | per slot | Any cash | Adopted |
| F006 | C.6 | Crew upgrades | $50k to $2M | per crew member per tier | Any cash | Adopted |
| F007 | C.6; C.5 | Bolt Club bot, scrap starter | $50k | each | Any cash | Adopted |
| F008 | C.6; C.5 | Bolt Club bot, contender | $500k | each | Any cash | Adopted |
| F009 | C.6; C.5 | Bolt Club bot, champion | $3M | and up | Any cash | Adopted |
| F010 | C.6; C.3 | Small plot | $150k to $400k | each | Any cash | Adopted |
| F011 | C.6; C.3 | Medium plot | $750k to $2M | each | Clean only | Adopted |
| F012 | C.6; C.3 | Large plot | $3M to $8M | each | Clean only | Adopted |
| F013 | C.6; C.3 | Skyscraper | $25M to $60M | each | Clean only | Adopted |
| F014 | C.6; C.3 | Skyscraper floor module | $500k to $3M | per floor | Clean only | Adopted |
| F015 | C.6; C.3 | Penthouse fit-out | $2M to $20M | each | Clean only | Adopted |
| F016 | C.6 | Buy-in, street races and street events | $5k to $50k | per entry | Any cash | Adopted |
| F017 | C.6 | Buy-in, mid tier (pink-slip nights and the like) | $100k to $500k | per entry | Any cash | Adopted |
| F018 | C.6 | Buy-in, Apex and the Cradle Death Race | $1M | per entry and up, plus the war-rig build | Clean only | Adopted |
| F019 | C.6 | Vehicles, roster v3 (Blaze-73 to G-650 jet) | $1.2k to $68M | each, at roster price | C for certified vehicles, else E | Adopted |
| F020 | C.6; C.7 | Abyss-3 Bubble Sub (SEA-23, U1) | $3.8M | each | Clean only | Adopted |
| F021 | C.6; C.7 | Narco-sub El Fantasma (SEA-22, U2) | $1M | each, sold only by the Eclipse | Any cash | Adopted |
| F022 | C.6 | Certifications | — | bundled with the vehicle | Not cash | Adopted (no separate price) |
| F023 | C.7 | Lawn-Chair Ultralight (F1) | $3.5k | each | Clean only | Adopted |
| F024 | C.7 | Skyhawker 172 "Student Loan" (F1) | $65k | each | Clean only | Adopted |
| F025 | C.7 | Bush-2 "Old Mule" (F2) | $185k | each | Clean only | Adopted |
| F026 | C.7 | Lear-35 "Rap Video" (F3) | $1.4M | each | Clean only | Adopted |
| F027 | C.7 | An-12 "Smoky Ivan" (F4) | $3.2M | each | Clean only | Adopted |
| F028 | C.7 | Warthog A-10 (F5) | $18M | each | Clean only | Adopted |
| F029 | C.7 | Robbie R-44 "Lawn Dart" (R1) | $480k | each | Clean only | Adopted |
| F030 | C.7 | Mi-8 "Babushka" (R2) | $4.2M | each | Clean only | Adopted |
| F031 | C.7 | Hind-24 "Krokodil" (R3) | $9.5M | each | Clean only | Adopted |
| F032 | C.7 | Unsinkable 17 Skiff (S1) | $14k | each | Clean only | Adopted |
| F033 | C.7 | Top-Gun 38 "Contraband" (S2) | $145k | each | Clean only | Adopted |
| F034 | C.7 | Surplus Mike Boat (S3) | $140k | each | Clean only | Adopted |
| F035 | C.7 | Marlin-Slayer 54 (S4) | $2.9M | each | Clean only | Adopted |
| F036 | C.7 | Raider RIB-7 (S5) | $210k | each | Clean only | Adopted |
| F037 | C.8; GDD s8 | Citizen Strike buy-in, the Granny tier | $100k | per entry | Clean only | Adopted |
| F038 | C.8; GDD s8 | Citizen Strike whale rig (Flesh Auction hosts) | $1M to $15M | per rig | Clean only | Adopted |
| F039 | C.9 | Car parts (a starter intake to a hypercar aero kit) | $200 to $500k | per part | Any cash | Set here (C.9 says hundreds to hundreds of thousands) |
| F040 | C.9 | Store fitting labour | 15% | share of the part price; free in a Medium or Large base bay | Any cash | Set here |
| F041 | C.10 | Hobby store rep discount | 5% to 15% | off the shelf price, by rep | Not cash | Set here |
| F042 | C.12 | Alibi blacklist reinstatement fee | $2M to $10M | once, by rank | Clean only | Set here (C.12 says very large) |
| F043 | C.14 | Taxidermy, raptor head to full Megalodon | $50k to $5M | per mount | Any cash | Adopted |
| F044 | C.1; GDD s8 | Brain-Link Premium Tier (removes the ad freezes) | $25k | per in-game week | Clean only | Set here (C.1 gives $ per week) |
| F045 | C.3; C.6 | Bates bandwidth lease | $500 | per Brain-Link slot per in-game day; overage at double | Clean only | Set here |
| F046 | C.3; C.6 | Henchman wages, grunt to specialist | $1k to $10k | per henchman per in-game day | Any cash | Set here |
| F047 | GDD s8 | Citizen Strike operator rig | $600k | each | Clean only | Adopted |
| F048 | GDD s8 | Adrenaline Overclock | $250k | each | Clean only | Adopted |
| F049 | GDD s8 | Remote Defib Revive | $850k | each | Clean only | Adopted |
| F050 | GDD s8 | Chopper or Hound drop | $2M | each | Clean only | Adopted |
| F051 | GDD s8 | Corpse-cleanup fee | $5k | each | Any cash | Adopted |
| F052 | GDD s8 | Skip a Bates ad (Brain-Link) | $50k | each | Any cash | Adopted |
| F053 | GDD s8 | Iron Cradle starter car | $2.5k | each | Any cash | Adopted |
| F054 | GDD s8 | Iron Cradle blood-tax | $500k | once | Any cash | Adopted |
| F055 | GDD s8 | Bullseye side pot | $50k | per pot | Any cash | Adopted |
| F056 | GDD s7; SB-038 | Shoe-Shine Throne restoration | $500 | each | Any cash | Adopted |
| F057 | SB-001 | The Codex | $500 | each | Any cash | Adopted |
| F058 | SB-001 | Weapons, rocks to anti-materiel and heavy | $0 to $5M | each (C.6 gear tiers) | Any cash | Adopted |
| F059 | SB-002 | House price marks $ to $$$$$ | — | $ = tier 1 ($25k), $$ = tier 2, $$$ = tier 3, $$$$ = tier 4, $$$$$ = tier 5 ($5M) | Any cash | Mapped to C.6 tiers |
| F060 | SB-002 | Bates SmartShot rifle | $40k | each | Clean only | Adopted |
| F061 | SB-002 | SmartShot subscription | $5k | per in-game week | Clean only | Set here (SB-002 gives a monthly fee) |
| F062 | SB-003 | Gun parts, a sling to a match barrel | $200 to $250k | per part | Any cash | Adopted |
| F063 | SB-004 | Tally drum | $5k | each | Any cash | Adopted |
| F064 | SB-004 | Finishes | $1k to $500k | each | Any cash | Adopted |
| F065 | SB-004 | Engraving | $10k to $2M | each | Any cash | Adopted |
| F066 | SB-006 | Prototype batteries and exotic ammo | $5k to $100k | per load | Any cash | Adopted |
| F067 | SB-007 | Store ammo | $1 to $500 | per round; own components save 60% | Any cash | Adopted |
| F068 | SB-008 | Fighting-style tuition | $25k to $1M | per style | Any cash | Adopted |
| F069 | SB-009 | Chrome, tier 1 to tier 5 | $25k to $5M | per slot (C.6 tiers), plus daily meds and servicing | Any cash | Adopted |
| F070 | SB-011 | Cutter kit | $10k | each | Any cash | Adopted |
| F071 | SB-011 | Harvested parts resale | 30% to 60% | share of new price | Any cash | Adopted |
| F072 | SB-012 | Hunting baits | $1k to $250k | each | Any cash | Adopted |
| F073 | SB-012 | Hunting dogs | $20k to $500k | each | Any cash | Adopted |
| F074 | SB-012 | Record-grade taxidermy | 2x | C.14's price | Any cash | Adopted |
| F075 | SB-015 | Big Store set-up | $500k | each run | Clean only | Adopted |
| F076 | SB-015 | Big Store take (income, not a price) | $5M | top take | Clean only | Adopted |
| F077 | SB-016 | Burglary tools | $1k to $500k | each | Any cash | Adopted |
| F078 | SB-018 | The Reverend's partisan call | $5k | per game | Any cash | Adopted |
| F079 | SB-018 | Fire-colour packs (the hot-state colours) | $2k to $50k | per pack | Any cash | Set here |
| F080 | SB-021 | Court building, surface to glass | $40k to $2M | each | Any cash | Adopted |
| F081 | SB-021 | Ref bribe | $10k to $250k | per game, by tier | Any cash | Set here |
| F082 | SB-022 | Lucky charm and Nerve seat | — | the charm is cosmetic at gear tier 1; the seat is a C.9 part | Any cash | Mapped |
| F083 | SB-026 | Sign-writer's car name | $2k | each | Any cash | Adopted |
| F084 | SB-028 | Dyno run | $500 | each | Any cash | Adopted |
| F085 | SB-028 | Track rent | $5k | per hour | Any cash | Set here |
| F086 | SB-031 | Bolt Club bots | $50k to $3M | each (C.6) | Any cash | Adopted |
| F087 | SB-033 | Dry cleaning | $40 to $4k | per item | Any cash | Adopted |
| F088 | SB-033 | Tailoring | $80 to $40k | per job | Any cash | Adopted |
| F089 | SB-033 | Armour-weave linings | $25k to $400k | each (C.6 tiers 1 to 3) | Any cash | Adopted |
| F090 | SB-033 | Presence price effect | -15% to 20% | 15% off at high Presence, 20% markup if you look broke | Not cash | Adopted |
| F091 | SB-034 | Fashion houses, ready-to-wear | $800 to $15k | per piece | Clean only | Adopted |
| F092 | SB-034 | Fashion houses, signature pieces | $12k to $180k | per piece | Clean only | Adopted |
| F093 | SB-034 | Made to measure | $40k | and up | Clean only | Adopted |
| F094 | SB-034 | Archive pieces at The Gavel | $500k | and up | Clean only | Adopted |
| F095 | SB-034 | Rival house markup | 10% | wearing a rival house | Not cash | Adopted |
| F096 | SB-035 | THRIFT KING grandfather's clothes | $300 | per piece | Any cash | Adopted |
| F097 | SB-035 | Estate Box | $200 | each | Any cash | Adopted |
| F098 | SB-035 | Street label tees | $40 to $250 | each | Any cash | Adopted |
| F099 | SB-035 | Street label hoodies | $150 to $900 | each | Any cash | Adopted |
| F100 | SB-035 | Street label jackets | $3.5k | each, up to | Any cash | Adopted |
| F101 | SB-035 | Collabs and samples (resale) | $5k to $60k | each | Any cash | Adopted |
| F102 | SB-036 | Sneakers, general release | $120 to $400 | pair | Any cash | Adopted |
| F103 | SB-036 | Sneakers, limited (retail) | $600 to $3k | pair | Any cash | Adopted |
| F104 | SB-036 | Sneakers, limited (resale) | $5k to $80k | pair | Any cash | Adopted |
| F105 | SB-036 | Samples and one-of-ones | $100k to $2M | pair | Any cash | Adopted |
| F106 | SB-037 | Resale floor markup | 0x to 200x | over retail | Any cash | Adopted |
| F107 | SB-037 | Sneaker truck robbery (stock value) | $200k to $3M | per truck | Any cash | Adopted |
| F108 | SB-037 | The Tape's cut | 9% | of each sale | Any cash | Adopted |
| F109 | SB-038 | Cobbler's tools | $500 to $40k | each | Any cash | Adopted |
| F110 | SB-038 | Shop restoration | $500 to $25k | per pair | Any cash | Adopted |
| F111 | SB-038 | Customs resale | $2k to $250k | per pair | Any cash | Adopted |
| F112 | SB-040 | Watches | $1k to $4M | each | Any cash | Adopted |
| F113 | SB-040 | Chain pieces | $20k to $8M | each | Any cash | Adopted |
| F114 | SB-040 | Cutting and grading | 5% | of value | Any cash | Adopted |
| F115 | SB-040 | Fence ladder: pawnshop, fence, Frostline (graded), The Gavel | 30% to 300% | of value: 30%, 50%, 70%, 90% to 300% | Any cash | Adopted |
| F116 | SB-040 | Mugging threshold | $250k | visible piece value | Not cash | Adopted |
| F117 | SB-041 | Card packs | $5 | each | Any cash | Adopted |
| F118 | SB-041 | Rare boxes | $500 | each | Any cash | Adopted |
| F119 | SB-041 | Graded 10s and 1-of-1s | $50k to $5M | each | Any cash | Adopted |
| F120 | SB-042 | Blind boxes | $25 | each | Any cash | Adopted |
| F121 | SB-042 | Chase figures | $5k to $200k | each | Any cash | Adopted |
| F122 | SB-042 | Art | $50k to $40M | each | Clean only | Adopted |
| F123 | SB-042 | Records | $5 to $250k | each | Any cash | Adopted |
| F124 | SB-043 | Haircuts | $25 to $500 | each | Any cash | Adopted |
| F125 | SB-043 | Tattoos | $100 to $20k | each | Any cash | Adopted |
| F126 | SB-043 | Cover-ups | $80k | each, up to | Any cash | Adopted |
| F127 | SB-044 | Label startup | $50k | once | Any cash | Adopted |
| F128 | SB-044 | A run of 500 hoodies | $15k to $120k | per run | Any cash | Adopted |
| F129 | SB-044 | Flagship lease | $400k | per in-game year | Clean only | Adopted |
| F130 | SB-044 | Your own Fashion Week show | $2M | each | Clean only | Adopted |
| F131 | SB-045 | Fashion Week show slot | $500k to $2M | each | Clean only | Adopted |
| F132 | SB-045 | Samples | $250k to $5M | each | Clean only | Adopted |
| F133 | SB-045 | Forged invites | $10k | each | Any cash | Adopted |
| F134 | SB-046 | A Street fake | $40 | each | Any cash | Adopted |
| F135 | SB-046 | Fake factory floor | $200k | each | Any cash | Adopted |
| F136 | SB-046 | Ghost-grade run | $500k | per run | Any cash | Adopted |
| F137 | SB-046 | Fake margins (income) | 200% to 2000% | of cost | Any cash | Adopted |
| F138 | SB-047 | Bottle-service tables | $5k to $500k | per night | Any cash | Adopted |
| F139 | SB-047 | Clubs (to buy) | $2M to $20M | each | Clean only | Adopted |
| F140 | SB-047 | DJs | $10k to $1M | per night | Any cash | Adopted |

**Consistency checks.** (1) SB-001's weapons, SB-009's chrome and SB-033's armour-weave linings all price inside C.6's tiers ($25k to $5M a slot), and SB-002's $ to $$$$$ marks map onto the same five tiers. (2) SB-031's bots match C.5 and C.6. (3) The GDD's $50k ad skip (s8) and SB-009's $50k match; the GDD's $500 Shoe-Shine Thrones and SB-038's match. (4) SB-044's own Fashion Week show ($2M) is the top of SB-045's slot band. (5) SB-011's harvested parts (30% to 60% of new) sit inside SB-040's fence ladder. (6) The Gavel's 90% to 300%, with store discounts, would let a player buy at a store and sell at a profit; I3 and I6 close it.

## G. Upkeep

| Holding | Upkeep per hour of play | What it pays for |
| --- | --- | --- |
| Small base | $3k | Wages for up to 4 henchmen; Bates bandwidth for 5 slots |
| Medium base | $15k | Wages for up to 12; bandwidth 20; the front's running costs |
| Large base | $60k | Wages for up to 40; bandwidth 75; the yard and the bays |
| Skyscraper | $150k plus $8k per module floor | Barracks wages, server-floor racks leased from Bates, the penthouse |
| Offshore islet | $400k | Boats, the dock crew, the helipad, a private guard |
| Private island or the Unlisted Isle | $1M | A garrison, the harbour, the airstrip, the house staff |

Upkeep is drawn from the base safe without a chore (P9): the count drops, and the henchmen are paid. Unpaid henchmen walk out, and some sell your floor plan to a feud rival (C.6). Repairs after raids, races and fights are paid when the thing is fixed; nothing self-repairs. Protection payments are a choice (C.6). The stage upkeep used in C is a typical holding at each stage plus that stage's repairs and Bates fees:

| Stage | Typical holding | Holding upkeep | Repairs and fees | Total per hour |
| --- | --- | --- | --- | --- |
| S1 | A Small base | $3k | $7k | $10k |
| S2 | A Medium and a Large base | $75k | $5k | $80k |
| S3 | A Large base and a tower with 10 module floors | $290k | $110k | $400k |
| S4 | A tower with 40 module floors, and an offshore islet | $870k | $330k | $1.2M |

## H. Sinks and the purpose test

C.6's test: a sink passes if it buys something you can feel (a stat, a win, a place you can now go, a vehicle you can now take) or show off. Every recurring cost in this model is listed with what it pays back.

| Sink | What it pays back |
| --- | --- |
| Gear tiers, chrome, weapon mods, sneakers | Feel: direct stat increases (C.6, C.8) |
| Crew upgrades and henchman wages | Feel: a stronger crew, bigger hunting and raid parties |
| Bolt Club bots and repairs | Feel and show: purses, the reliquary (MI-114) |
| Plots, floors, the penthouse, the island | Feel and show: operation slots, fronts, bandwidth, a landmark on other players' skylines |
| Base upkeep | Feel: the base keeps its slots, its guards and its fronts working |
| Buy-ins | Feel: entry to a purse that pays more than the buy-in |
| Vehicles and their certifications | Feel: new places and vehicles you can now steal and fly |
| Repairs (cars, bots, gear, clothes) | Feel: the stat comes back; worn gear is weaker (C.8) |
| Laundering cut | Feel: clean cash opens the dealers, houses, deeds and Bates |
| Bates bandwidth, Premium Tier, subscriptions | Feel: chipped workers and SmartShots keep working; no ad freezes |
| Taxidermy | Show: mounts, and a small base bonus (C.14) |
| Body sculpting | Show: a new body; a story-world reaction (XQ-26) |
| Sponsor challenges | Feel and show: a duel on air, a sponsor's bonus |
| Fashion, jewellery, tattoos, cuts, dry cleaning, tailoring | Feel and show: Presence (SB-033) moves prices and opens doors |
| Bottle service, clubs, DJs | Show: Presence for a week in that district (SB-047) |
| Tuition, the Codex, the dyno, track rent | Feel: styles, handling bonuses, a better tune |
| Fence losses | Feel: goods turned back into spendable cash |
| Reinstatement fee | Feel: the Alibi Hotels open again |
| Ref bribes, the Reverend's call, fire-colour packs | Feel and show: a crowd and a ref on your side, your colours |

No sink only drains. Two costs that would have failed are left out on purpose: there is no way to buy down an area's Crime Level (C.13), and no tax or fee that buys nothing.

## I. Anti-farming rules (C.13, C.14)

| Rule | What it says |
| --- | --- |
| I1 | No payout grows with heat. Takes, purses and bounties never rise with an area's Crime Level or a store's security tier (C.13: "Only harder, never richer"). |
| I2 | Repeat targets cost more. Each repeat robbery of the same kind of target in the same area adds a permanent security tier to it and pays the same or less (C.13); in this model each repeat within an in-game week cuts that activity's net rate by 20%, because the crew, gear and Heat cost more. Moving to another district resets it. |
| I3 | No store-to-auction loop. The Gavel's premium (above 90%) is paid only for pieces with provenance: graded, record-grade, worn in a win, taken in a famous heist, or once owned by a named character. A piece bought new in a store fetches at most 70% anywhere (the Frostline rate). |
| I4 | Bosses come back late and somewhere new. A killed boss returns only after a long time (placeholder: one real-time week, as C.13's cooling), at a new site, and must be tracked again (C.14). Its bounty is paid once per spawn; live capture pays three times (C.14). |
| I5 | Competitions pay once. A purse is paid once per event instance; every entry has a buy-in; a sponsor's bonus is paid once per rival per in-game day. |
| I6 | Discounts are capped. Store rep (up to 15%) and Presence (up to 15% off) together never take more than 25% off a price, so the cheapest a piece can be bought (75%) stays above the most a store-new piece fetches (70%, I3). |
| I7 | Contracts pay the same anywhere. Alibi contracts avoid targets you have hit and pay the same whatever the area's Crime Level (C.13). |
| I8 | Laundering is capped per front per in-game day (B), so dirty money cannot be washed faster by repeating a front's cycle. |
| I9 | No catch-up money. No payout, price or opponent changes because the player is ahead or behind (P13). |

## J. Open questions and what is carried

| ID | Question | Owner | Working assumption |
| --- | --- | --- | --- |
| J1 (XC-01, XQ-01) | Is the player's Era 2 money physical cash? | Story thread; Rachel | Yes, as A sets out. XC-01 stays pending in the conflict register |
| J2 | How long is an in-game day in hours of play? | The world clock's owner; Gate 92 | One hour of play (units note) |
| J3 | How much cash does the player bring into Era 2? | Story thread; Rachel | $1M |
| J4 (XQ-18) | Do high-end stores want clean money? | Rachel | Yes (B) |
| J5 (XQ-21) | How many islands are for sale? | Rachel; map thread | A small fixed number, sold once each in each player's game |
| J6 (XQ-22) | Can a sponsor challenge be bought against NPC champions? | Rachel | Yes, at half the price (E3) |

**Gates that take prices from here:** 6 (gear tiers and Kit Rating), 9 (sponsor challenges across worlds), 21 to 35 (arms, chrome, sculpting), 36 to 46 (crime payouts), 47 to 54 (bosses, taxidermy, bounties), 55 to 75 (buy-ins and purses), 76 to 87 (fashion, sneakers, collectables), 87 and 89 (plots and the island), and 92 (the re-check).

## K. Record (author's self-check, 7 December 2026)

- **(1) Every price in Appendix C and session 1 is in the model, or marked superseded with a reason; the plot, sculpting and sponsor ladders are in it.** F lists 140 price lines from C.1, C.3, C.5 to C.10, C.12, C.14, SB-001 to SB-004, SB-006 to SB-009, SB-011, SB-012, SB-015, SB-016, SB-018, SB-021, SB-022, SB-026, SB-028, SB-031, SB-033 to SB-038, SB-040 to SB-047, and the GDD prices they cite. The session 1 entries not listed carry no price. None is superseded. E1 to E3 hold the ladders.
- **(2) Hours to each big purchase at three play styles, and no sink that only drains.** D and H.
- **(3) XC-01 is resolved, or carried as pending with a working assumption.** Carried (A, J1).
- **(4) The spreadsheet's numbers match the text.** Both are written from one data file; the spreadsheet holds the sheets Prices, Activities, Styles, Hours, Ladders, Laundering, Upkeep, Sinks, AntiFarming and Questions.
- **C0.** (b) Canon: no story fact is set; the island rungs follow map Gate 76 and MI-131; Stein Island and the Supermax are excluded. (c) Era: everything here is Era 2. (d) Numbers: placeholders, consistent (F's checks). (e) Originality: no new names. (f) Limits: R-8 holds (no minors; sculpting limits are Gate 33's). (h) Proposals: J. (i) Gates 1, 2 and 3 stand. (l) No chores: upkeep is automatic (G).
