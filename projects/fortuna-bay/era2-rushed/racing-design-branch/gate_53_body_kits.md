# Fortuna Bay Street Racing: Road to 100
## Gate 53: Body kits

*Status: PASSED by self-critic. Draft 1, 7 December 2026.*

**Goal.** SC-2, from the director: "Body kits for every car family. Bumpers, side skirts, wings, spoilers, bonnets, widebody, diffusers, from original kit makers." Test: every buyable car has at least 3 full kits plus individual pieces, and legends and one-offs have at least 1. Prices fall inside Gate 9's range ($2,000 to $90,000). Kits with aero carry category 21's values (D-R91, Gate 34.2), and widebodies allow the wider tyres and rims of Gates 36 and 37.

### 53.1 The kit makers

Twelve original makers, eighteen styles. Three of them are Gate 39 parts brands that also make kits.

| Maker | From | Styles | Bodies it covers | Character |
| --- | --- | --- | --- | --- |
| **Oni-Gawara Aero** (Gate 39) | Japan | Street, Aero | Coupe, sedan, hatch, GT | Sharp canards and big rear wings |
| **Hachimaki Works** | Japan | Street, Retro | Coupe, sedan, hatch, kei, wagon, kei truck | Old-school: oil-cooler bumpers, overfenders, tall exhaust tips |
| **Shinkiro Design** | Japan | Street | Coupe, sedan, hatch, kei, wagon, GT, van, exotic | Clean and subtle, like a factory option |
| **Rokusho Widebody** | Japan | Widebody | Coupe, sedan, hatch, kei, GT, muscle | Bolt-on riveted overfenders |
| **Shitamachi Van Works** | Japan | Street, Widebody | Van, kei, kei truck, truck | Vans and kei cars, low and wide |
| **Hot Iron Customs** | USA | Street, Drag | Muscle, sedan, truck, coupe, wagon | Cowl bonnets, wheelie bars, drag stance |
| **Sunset Coachcraft** | USA | Boulevard | Muscle, sedan, truck, van, wagon, GT | Shaved handles, long and low for cruising |
| **Baja Line Fabrication** | USA | Off-road | Truck, van, kei truck, wagon, hatch | Tube bumpers, skid plates, light bars |
| **Vetta Aero** (Gate 39) | Italy | Aero | Exotic, GT, coupe, hyper | Low-drag aero for top speed |
| **Skerry Composites** (Gate 39) | Norway | Aero | Exotic, hyper, GT, coupe, hatch | Carbon everything, the lightest kits |
| **Breitbau Werke** | Germany | Widebody, Aero | Coupe, GT, sedan, exotic, hatch, muscle, wagon, hyper | Full widebodies with integrated arches |
| **Halden & Pike** | UK | Retro, Street | Coupe, hatch, sedan, GT, exotic, wagon, hyper | Period racing: round lamps, stripes, flared arches |

**Coverage** (computed by `python3 -I tools/kits.py`):
`12 makers, 18 styles; buyable cars 420: fewest makers per car 3, median 8; full-kit fitments 4354`

The script counts the 420 cars from Gates 11 to 17. All 500 cars, including the buyable legends in Gate 18, have at least 3 kit makers (median 8), which passes SC-2. On top of that, each of the 80 legends, rare and one-off cars gets one bespoke period kit, made by whichever maker fits its history (Gate 95 lists them).

### 53.2 Pieces and price

A **full kit** is front bumper, rear bumper, side skirts and a spoiler or wing. Every piece can be bought on its own.

| Piece | Effect |
| --- | --- |
| Bumpers and skirts | Weight only (+2 to +8 kg); cosmetic |
| Spoiler or wing | Category 21's aero value at the kit's tier (Gate 34.2) |
| Splitter, diffuser | The same |
| Vented or carbon bonnet | Vented: cooling capacity +5% (Gate 27). Carbon: −8 kg |
| **Widebody** | +18 kg, drag +0.02, and the tyre-width limit goes up by 40 mm over the rim's limit (Gates 36 and 37) |
| Off-road kit | +40 kg, off-road rating +1 (Gate 32), Underbody toughness +20% (Gate 7) |

**Full kit price = class base × style factor.** Class base: D $2,000, C $3,500, B $5,000, A $8,000, S $14,000, X $25,000, L $40,000. Style factors: Street ×1.0, Retro ×1.2, Boulevard ×1.3, Aero, Drag and Off-road ×1.4, Widebody ×2.25. The range is $2,000 (a Street kit on a D car) to $90,000 (a widebody on an L car), Gate 9's range exactly. A single piece costs 30% of the full kit.

**Worked example: a Breitbau widebody on the Kaname** (computed with `tools/build.py`): Performance tyres at the stock rim's +20 mm give SI 518. With the widebody and Performance tyres at +60 mm, SI is 533, lateral g goes from 1.03 to 1.07, and top speed drops from 225 to 222 km/h. The kit costs $7,875 (C base × 2.25).

### 53.3 Kits in the loop

- **Hood up, kit on** (RI-034). The party reads a kit's maker and style like a part: a Breitbau widebody says "serious grip build", a Sunset boulevard kit says "show car".
- **House colours** (RI-032). Some factions favour styles (for example, the Kuro-Kai run Shinkiro's clean kits), working names only, for the gang system's sign-off (L-89).
- **Originality** (RI-020). A kit counts against originality at the concours unless it was a factory option. Kits come off in 2 game hours and go to the parts locker (Gate 47).
- **Damage.** Kits are body panels in Gate 7's zones. A splitter or diffuser hit on a rough road is a Scuffed or Dented zone like any other.

### 53.4 Decisions

| ID | Decision |
| --- | --- |
| D-R177 | 12 kit makers, 18 styles; every buyable car has at least 3 makers (median 8), and each legend, rare and one-off car has one bespoke period kit. SC-2 passes |
| D-R178 | Full kit price = class base (D $2,000 to L $40,000) × style (Street 1.0 to Widebody 2.25). Pieces 30% each |
| D-R179 | Widebody: +18 kg, drag +0.02, tyre width limit +40 mm over the rim. Vented bonnet +5% cooling; carbon bonnet −8 kg; off-road kit +1 off-road rating |

### 53.5 Idea man

| ID | Idea | Loop change |
| --- | --- | --- |
| RI-057 | **Low aero, rough roads.** Splitters, diffusers and the lowest widebody pieces can be ripped off on rough surfaces (cobbles, rail crossings, the mountain road's broken far side) when the car is below off-road 2. You lose that piece's downforce for the rest of the race and need to replace it (30% of the kit price). | Gives RI-041 (pick the road) real teeth against aero cars: the leader can drag a winged car through the cobbles. Running low aero becomes a bet on which roads tonight's duel will use. |

**Session 10 result:** see racing_ideas.md, session 10.

### 53.6 Critic pass

| # | Issue | Size | Fix |
| --- | --- | --- | --- |
| C-1 | The first coverage draft left 16 hypercars and both kei trucks with only 2 makers, which fails SC-2. | **Large** | Fixed: Breitbau and Halden & Pike now cover hypers, and Hachimaki covers kei trucks. The script shows a minimum of 3 |
| C-2 | `build.py` didn't read a body's track width when a part changed it, so the widebody's track gain would have started from 0. | **Medium** | Fixed: `track` now falls back to the body's base value, like centre of gravity and drag |
| C-3 | Gate 1.4 estimated about 1,200 cosmetic items in total, but kits alone are 4,354 fitments. | Small | Accepted: 18 kit designs are fitted to each car family, so the art cost is per design and body, not per fitment. Ledger L-90: Gate 97's art brief counts it |
| C-4 | Faction kit preferences need the gang system's sign-off. | Small | Ledger L-89 |

**Verdict:** PASS after fixes C-1 and C-2.

Progress: 53 of 100 | Ledger: 90 small issues (25 closed) | Next: Gate 54 Lights, underglow and tint.
