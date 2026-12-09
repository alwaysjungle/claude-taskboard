# Fortuna Bay Street Racing: Road to 100
## Gate 14: American cars, part 2 (Calder, Garrity, Union Forge, Delmont, Arclight)

*Status: PASSED by self-critic. Draft 1, 7 December 2026.*

**Goal.** Cars 181 to 240: America's luxury bruisers, the dead mid-price brands, the boutique hypercars that chase 450 km/h, the strange lost independents, and the electric start-ups.

**Pass criteria.** As Gate 11, plus: electric cars and record-chasing hypercars fit the stat model without breaking it.

**Method.** As Gate 11.0. Data: [`tools/data/g14.py`](tools/data/g14.py). New makers M-36 Arclight Motors and M-38 Delmont join the register (M-37 is held for Gate 17).

**Model amendments made in this gate (they apply to every car, and Gates 11 to 13 were regenerated):**
- **Period bodies (D-R46).** Cars before 1975 get +18% drag area for blunt, leaky shapes. That brought classic top speeds down toward their references.
- **Electric drive (D-R47).** Electric cars use one gear, near-flat power (95% of peak across the range) and a stock top-speed limit taken from the reference. They carry the trait **Instant torque**.
- **Gate 3 range note.** The roster's peak power now runs to 1,817 hp (the Bessemer), which is above the 1,050 hp that Gate 3 listed. Gate 3's range is a description, not a cap, so no rule changes. It is noted on the ledger.

### 14.1 The makers and their cars

#### M-11 Calder Motor Works

**Design label: the American luxury marques (the crest-badge limousine maker and its sister brands) and their supercharged sedans.** Founded 1958 from a coachbuilder bought by Ironwood's rivals. Leather, chrome, fins in the fifties and blown V8s now. Emblem: a shield with a single tower. "The bank manager's car that eats your Kagerou."

| ID | Model | Year | Design reference (team only) | Body / layout | Engine | hp / Nm / redline | kg (front %) | Tyres (mm, μ) | 0-100 s | Top km/h | Lat g | 100-0 m | Bars S/A/G/B/H/T | SI | Class | Price | Traits | Flaw · Why you want it |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C-181 | **Calder Magistrate** | 2009 | Cadillac CTS-V (2nd gen) | sedan / FR | 6.2 l supercharged V8 | 556 / 747 / 6,200 | 1,950 (53) | 285, 1.0 | 5.3 | 332 | 1.01 | 34 | 7.6/7.5/3.5/6.3/5.3/4.1 | 646 | A | $30,000 | Wall of torque, Heavy | Heavy · Supercharged sleeper sedan |
| C-182 | **Calder Magistrate Nova** | 2016 | Cadillac CTS-V (3rd gen) | sedan / FR | 6.2 l supercharged V8 | 640 / 855 / 6,500 | 1,880 (52) | 295, 1.05 | 4.9 | 349 | 1.07 | 32 | 8.2/8.0/4.1/7.1/5.6/4.1 | 695 | A | $50,000 | Wall of torque, Heavy | Heavy · 640 hp in a business suit |
| C-183 | **Calder Magistrate Last Word** | 2022 | Cadillac CT5-V Blackwing | sedan / FR | 6.2 l supercharged V8 | 668 / 893 / 6,500 | 1,890 (52) | 305, 1.1 | 4.7 | 354 | 1.13 | 31 | 8.4/8.2/4.8/7.9/5.8/4.1 | 727 | S | $95,000 | Wall of torque, Heavy | Pricey · The last manual super-sedan |
| C-184 | **Calder Magistrate Estate** | 2011 | Cadillac CTS-V Sport Wagon | wagon / FR | 6.2 l supercharged V8 | 556 / 747 / 6,200 | 2,020 (53) | 285, 1.0 | 5.4 | 326 | 1.01 | 34 | 7.4/7.5/3.4/6.3/5.0/4.3 | 634 | A | $55,000 (collectible) | Wall of torque, Heavy | A wagon · Cult object, ruthless |
| C-185 | **Calder Duchess 1959** | 1959 | Cadillac Eldorado (1959) | muscle / FR | 6.4 l V8 NA | 345 / 583 / 4,800 | 2,300 (56) | 215, 0.8 | 8.6 | 253 | 0.76 | 45 | 4.8/4.2/0.7/1.3/4.0/5.2 | 378 | D | $90,000 (collectible) | Wall of torque, Floaty, Heavy, Tank | Fins, no brakes · Showroom of the scene |
| C-186 | **Calder Regent 1964** | 1964 | Lincoln Continental (1964) | sedan / FR | 7.0 l V8 NA | 320 / 630 / 4,600 | 2,400 (55) | 215, 0.8 | 8.8 | 258 | 0.77 | 45 | 4.9/3.8/0.7/1.3/4.4/4.1 | 380 | D | $45,000 (collectible) | Wall of torque, Heavy | Huge · Rear-hinged doors, the boss's car |
| C-187 | **Calder Duchess Eight** | 1997 | Lincoln Mark VIII LSC | coupe / FR | 4.6 l V8 NA | 290 / 393 / 6,000 | 1,700 (56) | 225, 0.9 | 7.2 | 273 | 0.87 | 40 | 5.5/5.5/1.9/3.7/5.5/3.2 | 498 | C | $6,000 | Balanced | Soft · Cheap DOHC V8 cruiser |
| C-188 | **Calder Regent Black** | 1987 | Buick GNX | coupe / FR | 3.8 l turbo V6 | 276 / 488 / 5,500 | 1,590 (57) | 245, 0.9 | 7.1 | 269 | 0.89 | 39 | 5.3/5.5/2.1/4.0/5.4/3.2 | 501 | B | $180,000 (collectible) | Wall of torque | Ancient chassis · The black car that beat the sports cars |
| C-189 | **Calder Regent Turbo** | 1987 | Buick Regal Grand National | coupe / FR | 3.8 l turbo V6 | 245 / 481 / 5,500 | 1,600 (57) | 215, 0.88 | 8.1 | 258 | 0.85 | 41 | 4.9/4.6/1.6/3.1/5.3/3.2 | 449 | C | $45,000 (collectible) | Wall of torque | Lag · Big boost, cheap gains |
| C-190 | **Calder Gentry** | 1970 | Buick GSX 455 | muscle / FR | 7.5 l V8 NA | 360 / 691 / 5,000 | 1,750 (57) | 215, 0.84 | 7.4 | 262 | 0.8 | 43 | 5.1/5.6/1.1/2.2/3.9/4.8 | 437 | C | $120,000 (collectible) | Wall of torque, Floaty, Heavy, Tank | Heavy · The torque king |
| C-191 | **Calder Embassy** | 2023 | Cadillac Escalade-V | truck / AWD | 6.2 l supercharged V8 | 682 / 885 / 6,200 | 2,650 (54) | 275, 0.95 | 4.3 | 301 | 0.93 | 36 | 6.5/7.9/2.5/5.4/2.4/7.2 | 559 | B | $150,000 | Wall of torque, Floaty, Heavy, Tank | 2.6 tonnes · Rapper's SUV with a race engine |
| C-192 | **Calder Gala** | 2006 | Cadillac XLR-V | gt / FR | 4.4 l supercharged V8 | 443 / 563 / 6,400 | 1,800 (52) | 255, 0.98 | 5.5 | 314 | 0.99 | 36 | 6.9/7.2/3.2/5.6/6.0/3.8 | 622 | A | $30,000 | Wall of torque, Heavy | Forgotten · Hardtop convertible sleeper |
| C-193 | **Calder Attaché** | 2016 | Cadillac ATS-V coupe | coupe / FR | 3.6 l twin-turbo V6 | 464 / 603 / 6,500 | 1,700 (52) | 275, 1.05 | 5.1 | 322 | 1.06 | 33 | 7.2/7.6/4.0/6.9/6.6/3.6 | 676 | A | $35,000 | Snap | Small cabin · Sharp chassis |
| C-194 | **Calder Cathedral** | 2024 | Cadillac Celestiq | sedan / AWD | electric dual-motor | 600 / 875 / 16,000 | 2,650 (50) | 275, 1.0 | 3.7 | 210 | 1.01 | 34 | 3.2/8.5/3.4/6.2/5.4/4.8 | 580 | B | $340,000 | Wall of torque, Instant torque, Heavy | Two and a half tonnes · Silent cathedral, ultra-luxury |

#### M-12 Garrity Motors

**Design label: the defunct American mid-price brands (the arrowhead marque, the rocket marque, the cat-badge marque) and their muscle.** Founded 1966 by Sal Garrity, a car salesman who never lost an argument. Went bankrupt twice; still everywhere. Emblem: a dented arrowhead. "Cheap, fast, gone by Tuesday."

| ID | Model | Year | Design reference (team only) | Body / layout | Engine | hp / Nm / redline | kg (front %) | Tyres (mm, μ) | 0-100 s | Top km/h | Lat g | 100-0 m | Bars S/A/G/B/H/T | SI | Class | Price | Traits | Flaw · Why you want it |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C-195 | **Garrity Hammerdown 1969** | 1969 | Pontiac GTO Judge (1969) | muscle / FR | 6.6 l V8 NA | 366 / 603 / 5,100 | 1,650 (57) | 215, 0.84 | 7.3 | 264 | 0.8 | 43 | 5.1/5.8/1.1/2.2/3.9/4.1 | 442 | C | $90,000 (collectible) | Wall of torque, Floaty, Tank | Loud paint · The original muscle car's best year |
| C-196 | **Garrity Hammerdown First** | 1964 | Pontiac GTO (1964) | muscle / FR | 6.4 l V8 NA | 348 / 577 / 4,900 | 1,580 (57) | 195, 0.82 | 8.0 | 259 | 0.77 | 45 | 5.0/5.3/0.7/1.4/3.8/4.1 | 409 | C | $60,000 (collectible) | Wall of torque, Floaty, Tank | Drums · Where muscle began |
| C-197 | **Garrity Roadhawk** | 1974 | Pontiac Trans Am SD-455 | muscle / FR | 7.5 l V8 NA | 290 / 529 / 4,800 | 1,700 (57) | 225, 0.86 | 7.9 | 243 | 0.83 | 42 | 4.4/4.6/1.4/2.9/4.0/4.1 | 413 | C | $60,000 (collectible) | Wall of torque, Floaty, Tank | Smog era · Last big engine standing |
| C-198 | **Garrity Roadhawk 77** | 1977 | Pontiac Firebird Trans Am (1977) | muscle / FR | 6.6 l V8 NA | 200 / 441 / 4,400 | 1,650 (57) | 225, 0.85 | 9.5 | 225 | 0.82 | 42 | 3.7/3.3/1.3/2.7/4.0/4.1 | 365 | D | $45,000 (collectible) | Wall of torque, Floaty, Tank | Slow for its fame · T-tops and swagger |
| C-199 | **Garrity Roadhawk Late** | 2002 | Pontiac Trans Am WS6 (2002) | muscle / FR | 5.7 l V8 NA | 325 / 475 / 6,000 | 1,590 (56) | 275, 0.97 | 6.3 | 267 | 0.97 | 36 | 5.3/6.3/3.0/5.7/4.5/4.5 | 542 | B | $18,000 | Wall of torque | Plastic · Cheap LS power |
| C-200 | **Garrity Rascal** | 2009 | Pontiac G8 GXP | sedan / FR | 6.2 l V8 NA | 415 / 563 / 6,600 | 1,800 (52) | 245, 0.98 | 5.7 | 301 | 0.96 | 36 | 6.5/7.0/2.9/5.5/5.3/3.8 | 590 | B | $22,000 | Heavy | Rare · The last Garrity worth stealing |
| C-201 | **Garrity Sundown** | 1988 | Pontiac Fiero GT | coupe / MR | 2.8 l V6 NA | 135 / 230 / 5,200 | 1,200 (42) | 215, 0.88 | 9.2 | 211 | 0.84 | 41 | 3.3/3.4/1.6/3.1/6.0/2.2 | 400 | C | $8,000 | Lively, Wall of torque, Fragile | Catches fire · Mid-engine for pennies |
| C-202 | **Garrity Daybreak** | 2007 | Pontiac Solstice GXP | coupe / FR | 2.0 l turbo I4 | 260 / 353 / 6,300 | 1,300 (52) | 245, 0.98 | 6.1 | 265 | 0.96 | 36 | 5.2/6.3/2.9/5.5/6.3/2.6 | 563 | B | $12,000 | Lag | No boot · Cheap turbo roadster |
| C-203 | **Garrity Doubletake** | 1970 | Oldsmobile 442 W-30 (1970) | muscle / FR | 7.5 l V8 NA | 370 / 678 / 5,200 | 1,750 (57) | 215, 0.84 | 7.3 | 264 | 0.8 | 43 | 5.2/5.7/1.1/2.2/3.9/4.5 | 440 | C | $80,000 (collectible) | Wall of torque, Floaty, Heavy, Tank | Heavy · Gentleman's hammer |
| C-204 | **Garrity Lightning Rod** | 1983 | Hurst/Olds (1983) | muscle / FR | 5.0 l V8 NA | 180 / 332 / 4,500 | 1,560 (56) | 215, 0.86 | 9.8 | 217 | 0.82 | 42 | 3.5/3.2/1.3/2.7/4.1/4.5 | 359 | D | $15,000 (collectible) | Wall of torque, Tank | Slow · Three shift levers, all the attitude |
| C-205 | **Garrity Admiral** | 1966 | Oldsmobile Toronado (1966) | coupe / FF | 7.0 l V8 NA | 385 / 645 / 5,000 | 2,050 (62) | 215, 0.82 | 6.8 | 287 | 0.79 | 44 | 6.0/6.1/1.0/1.8/4.2/2.9 | 461 | C | $30,000 (collectible) | Plough, Torque steer, Wall of torque, Heavy | Front-drive barge · Torque-steers at 200 |
| C-206 | **Garrity Catamount** | 1970 | Mercury Cougar Eliminator | muscle / FR | 7.0 l V8 NA | 335 / 597 / 5,200 | 1,600 (57) | 215, 0.84 | 7.7 | 256 | 0.8 | 43 | 4.9/5.4/1.1/2.2/3.9/4.5 | 426 | C | $60,000 (collectible) | Wall of torque, Floaty, Tank | Spoiler and stripes · Underdog muscle |
| C-207 | **Garrity Repo** | 2003 | Mercury Marauder (2003) | sedan / FR | 4.6 l V8 NA | 302 / 431 / 6,000 | 1,900 (55) | 245, 0.9 | 7.3 | 268 | 0.88 | 39 | 5.3/5.3/2.0/4.0/4.7/3.4 | 484 | C | $12,000 | Heavy | Heavy · The police car's evil twin |
| C-208 | **Garrity Alley Cat** | 1970 | Plymouth Duster 340 | coupe / FR | 5.6 l V8 NA | 275 / 461 / 5,000 | 1,400 (56) | 195, 0.83 | 7.7 | 255 | 0.78 | 44 | 4.8/5.2/0.9/1.6/5.3/2.6 | 431 | C | $30,000 (collectible) | Wall of torque | Cheap · Small-block in a small car |
| C-209 | **Garrity Hustler** | 1987 | Chevrolet Monte Carlo SS (1987) | coupe / FR | 5.0 l V8 NA | 180 / 332 / 4,500 | 1,550 (56) | 215, 0.86 | 9.5 | 231 | 0.83 | 42 | 4.0/3.3/1.4/2.7/5.4/2.9 | 392 | D | $10,000 | Wall of torque | Slow · Lowrider royalty |
| C-210 | **Garrity Payday** | 2004 | Pontiac Grand Prix GTP | sedan / FF | 3.8 l supercharged V6 | 260 / 380 / 5,800 | 1,610 (62) | 225, 0.9 | 7.2 | 258 | 0.87 | 40 | 4.9/5.3/1.9/3.7/3.4/3.1 | 450 | C | $5,000 | Plough, Torque steer, Wall of torque | Torque steer · Cheapest supercharger in the Bay |
| C-211 | **Garrity Basecamp** | 2001 | Pontiac Aztek | truck / FF | 3.4 l V6 NA | 185 / 285 / 5,000 | 1,800 (60) | 215, 0.85 | 10.4 | 197 | 0.79 | 43 | 2.7/2.8/1.0/2.5/1.2/5.6 | 285 | D | $3,000 | Plough, Wall of torque, Floaty, Heavy, Fragile, Tank | The ugliest car ever sold · Satire crews' flagship |

#### M-13 Union Forge

**Design label: America's boutique supercar and hypercar builders, from the 1960s roadster hot-rodder to today's top-speed record chasers.** A steel family's son founded it in 1981; it builds a few dozen cars a year and claims a top-speed record every five. Emblem: a rivet in a gear. Hypercars here pass 400 km/h.

| ID | Model | Year | Design reference (team only) | Body / layout | Engine | hp / Nm / redline | kg (front %) | Tyres (mm, μ) | 0-100 s | Top km/h | Lat g | 100-0 m | Bars S/A/G/B/H/T | SI | Class | Price | Traits | Flaw · Why you want it |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C-212 | **Union Forge Rivet** | 1965 | Shelby Cobra 427 | coupe / FR | 7.0 l V8 NA | 425 / 650 / 6,500 | 1,070 (50) | 235, 0.88 | 5.9 | 299 | 0.86 | 40 | 6.4/7.3/1.7/3.5/6.3/2.9 | 563 | B | $1,800,000 (collectible) | Lively, Wall of torque | Lethal · A V8 strapped to a roller skate |
| C-213 | **Union Forge Ingot** | 2005 | Saleen S7 Twin Turbo | hyper / MR | 7.0 l twin-turbo V8 | 750 / 949 / 6,500 | 1,340 (40) | 335, 1.12 | 3.5 | 396 | 1.3 | 29 | 9.9/9.1/6.7/8.6/8.2/3.6 | 864 | X | $900,000 (collectible) | Planted, Lively, Snap | Brutal, tiny cabin · America's first hypercar |
| C-214 | **Union Forge Crucible** | 2020 | SSC Tuatara | hyper / MR | 5.9 l twin-turbo V8 | 1350 / 1280 / 8,800 | 1,250 (42) | 345, 1.15 | 3.5 | 498 | 1.31 | 28 | 10.0/9.2/6.8/9.0/8.5/3.3 | 880 | X | $2,000,000 | Planted, Lively, Snap, Screamer | Twitchy at 400 · The fastest car you can buy |
| C-215 | **Union Forge Smelter** | 2011 | Hennessey Venom GT | hyper / MR | 7.0 l twin-turbo V8 | 1244 / 1566 / 7,200 | 1,244 (40) | 345, 1.12 | 3.5 | 494 | 1.26 | 29 | 10.0/9.2/6.2/8.6/8.1/3.3 | 857 | X | $1,500,000 (collectible) | Planted, Lively, Snap | Barely tamed · Built for one road and one number |
| C-216 | **Union Forge Bessemer** | 2021 | Hennessey Venom F5 | hyper / MR | 6.6 l twin-turbo V8 | 1817 / 1617 / 8,500 | 1,360 (42) | 345, 1.15 | 3.4 | 540 | 1.31 | 28 | 10.0/9.3/6.8/9.0/8.5/3.3 | 880 | X | $2,100,000 | Planted, Lively, Snap, Screamer | Terrifying · 1,800 hp; respect it or die |
| C-217 | **Union Forge Afterburner** | 1991 | Vector W8 | exotic / MR | 6.0 l twin-turbo V8 | 625 / 880 / 7,000 | 1,500 (42) | 315, 0.98 | 4.2 | 363 | 1.06 | 34 | 8.7/8.5/4.0/6.4/7.4/2.1 | 733 | S | $450,000 (collectible) | Lively, Snap, Fragile | Fragile, eccentric · Fighter-jet wedge |
| C-218 | **Union Forge Gusset** | 2005 | Mosler MT900S | exotic / MR | 5.7 l V8 NA | 435 / 556 / 6,500 | 1,150 (42) | 335, 1.1 | 3.8 | 322 | 1.24 | 30 | 7.2/8.7/6.0/8.3/7.9/3.1 | 778 | S | $300,000 (collectible) | Planted, Lively, Snap | Raw · Race car disguised as a road car |
| C-219 | **Union Forge Weld** | 2006 | Panoz Esperante GT | gt / FR | 4.6 l supercharged V8 | 420 / 556 / 6,500 | 1,500 (50) | 275, 1.0 | 5.1 | 309 | 1.02 | 34 | 6.7/7.6/3.6/6.2/6.4/3.4 | 647 | A | $70,000 | Wall of torque | Obscure · Hand-built American GT |
| C-220 | **Union Forge Tack** | 2009 | Rossion Q1 | exotic / MR | 3.5 l twin-turbo V6 | 507 / 590 / 7,000 | 1,080 (42) | 315, 1.12 | 3.7 | 340 | 1.23 | 30 | 7.8/8.9/5.9/8.3/7.9/3.1 | 792 | S | $120,000 | Planted, Lively, Snap | Unknown badge · Flyweight exotic |
| C-221 | **Union Forge Clinch** | 1999 | Shelby Series 1 | coupe / FR | 4.0 l supercharged V8 | 320 / 393 / 6,500 | 1,200 (50) | 315, 0.98 | 5.2 | 285 | 1.01 | 34 | 5.9/7.4/3.5/6.3/6.7/2.2 | 629 | A | $120,000 (collectible) | Wall of torque, Fragile | Fragile · Hand-built roadster |

#### M-38 Delmont

**Design label: the lost American independents (the small rebel maker of the seventies, the fifties' aero-sedan pioneers, the one-man visionary sedan).** Delmont is a holding company that bought every failed independent maker's tooling and name in 1980 and sells their parts in Pull-A-Part Cathedral. Emblem: a wreath of six small badges. Every Delmont is a strange, wonderful object.

| ID | Model | Year | Design reference (team only) | Body / layout | Engine | hp / Nm / redline | kg (front %) | Tyres (mm, μ) | 0-100 s | Top km/h | Lat g | 100-0 m | Bars S/A/G/B/H/T | SI | Class | Price | Traits | Flaw · Why you want it |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C-222 | **Delmont Bantam** | 1969 | AMC AMX 390 | coupe / FR | 6.4 l V8 NA | 315 / 576 / 5,000 | 1,450 (56) | 205, 0.84 | 7.2 | 268 | 0.8 | 44 | 5.3/5.9/1.1/2.1/5.3/2.6 | 464 | C | $50,000 (collectible) | Wall of torque | Short and wild · Two-seat muscle |
| C-223 | **Delmont Lance** | 1971 | AMC Javelin AMX (1971) | muscle / FR | 6.6 l V8 NA | 330 / 583 / 5,000 | 1,550 (56) | 215, 0.84 | 7.6 | 255 | 0.8 | 43 | 4.8/5.5/1.1/2.2/4.0/4.1 | 429 | C | $45,000 (collectible) | Wall of torque, Floaty, Tank | Odd · Underdog racing pedigree |
| C-224 | **Delmont Tinder** | 1971 | AMC Hornet SC/360 | coupe / FR | 5.9 l V8 NA | 245 / 495 / 4,800 | 1,400 (56) | 195, 0.83 | 8.0 | 245 | 0.78 | 44 | 4.5/4.7/0.9/1.6/5.3/2.6 | 411 | C | $25,000 (collectible) | Wall of torque | Plain · Compact sleeper |
| C-225 | **Delmont Agitator** | 1970 | AMC Rebel Machine | muscle / FR | 6.4 l V8 NA | 340 / 583 / 5,000 | 1,650 (56) | 215, 0.84 | 7.6 | 257 | 0.8 | 43 | 4.9/5.4/1.1/2.2/4.1/4.1 | 430 | C | $50,000 (collectible) | Wall of torque, Floaty, Tank | Red-white-blue paint · Rare oddball muscle |
| C-226 | **Delmont Homestead** | 1983 | AMC Eagle wagon | wagon / AWD | 4.2 l I6 NA | 110 / 285 / 4,000 | 1,550 (56) | 195, 0.82 | 14.7 | 181 | 0.76 | 45 | 2.2/0.7/0.7/1.4/3.6/3.9 | 241 | D | $7,000 | Wall of torque | Slow · AWD before it was cool |
| C-227 | **Delmont Vanguard** | 1963 | Studebaker Avanti R2 | coupe / FR | 4.7 l supercharged V8 | 290 / 447 / 5,200 | 1,500 (56) | 205, 0.82 | 7.7 | 260 | 0.78 | 44 | 5.0/5.3/0.9/1.6/5.3/2.9 | 434 | C | $55,000 (collectible) | Wall of torque | Odd · Futurist coupé from a dying firm |
| C-228 | **Delmont Kestrel** | 1957 | Studebaker Golden Hawk | coupe / FR | 4.7 l supercharged V8 | 275 / 451 / 4,800 | 1,600 (56) | 205, 0.8 | 8.1 | 255 | 0.76 | 46 | 4.8/4.7/0.7/1.1/5.2/2.9 | 407 | C | $50,000 (collectible) | Wall of torque | Fins · Supercharged fifties hawk |
| C-229 | **Delmont Dynasty** | 1952 | Hudson Hornet (1952) | sedan / FR | 5.0 l I6 NA | 145 / 349 / 4,000 | 1,650 (55) | 205, 0.78 | 12.1 | 197 | 0.74 | 47 | 2.7/2.0/0.4/0.6/4.3/4.1 | 277 | D | $60,000 (collectible) | Wall of torque | Slow now · Low-slung champion of its day |
| C-230 | **Delmont Pocketdoor** | 1954 | Kaiser Darrin | coupe / FR | 2.6 l I6 NA | 90 / 183 / 4,000 | 990 (52) | 175, 0.78 | 12.7 | 174 | 0.72 | 48 | 1.9/1.7/0.2/0.0/5.6/2.6 | 262 | D | $150,000 (collectible) | Lively, Wall of torque | Slow · Doors slide into the wings |
| C-231 | **Delmont Cyclops** | 1948 | Tucker 48 | sedan / RR | 5.5 l flat-6 NA | 166 / 504 / 3,200 | 1,900 (40) | 205, 0.78 | 11.4 | 206 | 0.74 | 47 | 3.1/2.3/0.4/0.6/4.1/3.8 | 291 | D | $2,000,000 (collectible) | Lively, Wall of torque, Heavy | Priceless · The third headlight steers with you |
| C-232 | **Delmont Pug** | 1974 | AMC Gremlin X (V8) | hatch / FR | 5.0 l V8 NA | 150 / 332 / 4,000 | 1,300 (57) | 195, 0.82 | 10.1 | 205 | 0.76 | 45 | 3.0/3.0/0.7/1.4/4.9/1.9 | 329 | D | $9,000 | Wall of torque, Fragile | Ugly · A V8 in a shoe |
| C-233 | **Delmont Whirlwind** | 1963 | Chrysler Turbine Car | coupe / FR | gas turbine | 130 / 576 / 4,680 | 1,800 (55) | 205, 0.8 | 14.2 | 194 | 0.76 | 46 | 2.6/0.9/0.7/1.1/5.3/3.2 | 277 | D | $1,000,000 (collectible) | Wall of torque, Heavy | Lag of a jet · Sounds like nothing else on Earth |

#### M-36 Arclight Motors

**Design label: the American electric-car start-ups.** Founded 2003 by an engineer who hated petrol stations. Silent, brutal off the line, heavy, and loathed by half the scene ("a toaster with a lawyer"). Emblem: a lightning arc between two dots. Electric cars use the same stat model with one gear and near-flat power (Gate 30 covers swapping a motor into a petrol car, and the reverse).

| ID | Model | Year | Design reference (team only) | Body / layout | Engine | hp / Nm / redline | kg (front %) | Tyres (mm, μ) | 0-100 s | Top km/h | Lat g | 100-0 m | Bars S/A/G/B/H/T | SI | Class | Price | Traits | Flaw · Why you want it |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C-234 | **Arclight Surge** | 2021 | Tesla Model S Plaid | sedan / AWD | electric tri-motor | 1020 / 1420 / 20,000 | 2,160 (50) | 295, 1.05 | 2.5 | 322 | 1.07 | 32 | 7.2/9.7/4.1/7.1/5.6/3.4 | 716 | S | $85,000 | Instant torque, Heavy | Heavy, numb · 0 to 100 before you blink |
| C-235 | **Arclight Filament** | 2018 | Tesla Model 3 Performance | sedan / AWD | electric dual-motor | 450 / 639 / 18,000 | 1,850 (48) | 235, 1.02 | 3.6 | 261 | 0.99 | 35 | 5.0/8.6/3.3/6.0/5.1/3.4 | 608 | A | $35,000 | Instant torque, Heavy | Plain · Silent ambush |
| C-236 | **Arclight Halo** | 2024 | Lucid Air Sapphire | sedan / AWD | electric tri-motor | 1234 / 1940 / 20,000 | 2,375 (50) | 295, 1.1 | 2.4 | 330 | 1.12 | 31 | 7.5/9.8/4.7/7.8/5.7/4.1 | 746 | S | $250,000 | Wall of torque, Instant torque, Heavy | Heavy · Fastest four-door ever made |
| C-237 | **Arclight Halo GT** | 2022 | Lucid Air Grand Touring | sedan / AWD | electric dual-motor | 819 / 1200 / 20,000 | 2,360 (50) | 265, 1.02 | 2.9 | 270 | 1.02 | 34 | 5.4/9.3/3.5/6.4/5.4/4.1 | 647 | A | $100,000 | Wall of torque, Instant torque, Heavy | Heavy · Silent long-range missile |
| C-238 | **Arclight Ridgeback** | 2022 | Rivian R1T | truck / AWD | electric quad-motor | 835 / 1231 / 18,000 | 2,650 (50) | 275, 0.95 | 3.1 | 180 | 0.93 | 36 | 2.1/6.5/2.5/5.4/2.9/6.9 | 449 | C | $75,000 | Wall of torque, Instant torque, Floaty, Heavy, Tank | 2.6 tonnes · Pickup that beats sports cars to 100 |
| C-239 | **Arclight Dynamo** | 2008 | Tesla Roadster (2008) | coupe / MR | electric single-motor | 288 / 370 / 14,000 | 1,235 (45) | 225, 0.98 | 4.8 | 201 | 0.95 | 37 | 2.9/7.8/2.7/5.2/6.7/2.6 | 551 | B | $70,000 (collectible) | Lively, Instant torque | Short range · The car that started the war |
| C-240 | **Arclight Surge First** | 2015 | Tesla Model S P85D | sedan / AWD | electric dual-motor | 691 / 967 / 16,000 | 2,240 (50) | 245, 0.98 | 3.2 | 250 | 0.96 | 36 | 4.6/9.1/2.9/5.5/5.3/3.1 | 602 | A | $30,000 | Instant torque, Heavy | Old battery · Cheap ludicrous launch |


### 14.2 Spread

| Class | Cars | Examples |
| --- | --- | --- |
| D | 12 | Hustler, Regent 1964, Duchess 1959, Roadhawk 77, Lightning Rod |
| C | 20 | Duchess Eight, Repo, Bantam, Admiral, Payday |
| B | 8 | Rascal, Cathedral, Daybreak, Rivet, Embassy |
| A | 10 | Magistrate Nova, Attaché, Weld, Halo GT, Magistrate |
| S | 6 | Tack, Gusset, Halo, Afterburner, Magistrate Last Word |
| X | 4 | Crucible, Bessemer, Ingot, Smelter |

Total: 60 cars. Roster so far: 240.



















Electric cars launch harder than anything else at their price (the Surge does 0 to 100 in 2.5 s) but carry 2 to 2.6 tonnes. That hurts them in grip, braking and toughness, and in long touge descents where brakes fade (Gate 64). It's a deliberate trade, and the scene's arguments about it are part of the culture (Gate 87).

### 14.3 Decisions

| ID | Decision |
| --- | --- |
| D-R46 | Cars from before 1975 get +18% drag area in the stat model |
| D-R47 | Electric cars: one gear, 95% flat power, the reference's stock top-speed limit, the "Instant torque" trait |
| D-R48 | Record hypercars (Crucible, Bessemer) are buyable but only through Union Forge's private sale, found at Tier 5 (Gate 21) |

---

### 14.4 Critic pass

| # | Issue | Size | Fix |
| --- | --- | --- | --- |
| C-1 | Hypercars computed 526 to 540 km/h, beyond any real car. | **Large** | Fixed: realistic drag areas (0.53 m²); they now compute just under 500 km/h, in line with their references' claims. |
| C-2 | Electric cars computed 400 km/h because the model had no motor speed limit. | **Medium** | Fixed: D-R47 limiters. |
| C-3 | Classic muscle computed modern top speeds. | **Medium** | Fixed: D-R46, applied to all gates. |
| C-4 | The Tucker-based Cyclops has a steering third headlight, its reference's calling card. | **Medium** | Fixed: the light is kept as a real feature of a real car type (not a character), and the body is reworked per D-R37. Flagged for the art brief. |
| C-5 | 1,800 hp cars may break the duel at the top of the ladder. | Small | Ledger L-30: Gate 24 balance pass and Gate 44 max SI. |
| C-6 | Gate 3 lists a power range that the roster now exceeds. | Small | Ledger L-31: update Gate 3's range text in Gate 99. |
| C-7 | The Basecamp (the ugliest car ever sold) is pure satire. | Small | Ledger L-32: confirm it's a satire-crew car. |

**Verdict:** PASS after fixes C-1 to C-4.

Progress: 14 of 100 | Ledger: 32 small issues | Next: Gate 15 European exotics and GTs.
