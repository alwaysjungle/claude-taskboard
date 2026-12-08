# Fortuna Bay Street Racing: Road to 100
## Gate 21: Buying: dealers, private sales and auctions

*Status: PASSED by self-critic. Draft 1, 7 December 2026.*

**Goal.** Every way a car changes hands for money, and the used market that SC-6 promises: what it costs, how the player finds it, how they get cheated, and how buying and selling feed back into racing.

**Pass criteria.**
1. SC-6: at least 40 used listings are live at any time, refreshing on the world clock, found through papers, boards, meets and word of mouth (no markers). Every used car has mileage, condition, history, previous owners and installed parts, and the player can sell there too.
2. Every channel is a decision with a cost, not a shop menu: price against information, speed against value, clean cash against dirty.
3. Buying and selling feed the racing loop (stakes, rivals, heat). The market must never out-earn racing.
4. Haggling and inspection never become minigames or chores (RP-9).
5. Close the obligations earlier gates left here (21.0).

### 21.0 Obligations carried in

| From | Obligation | Where closed |
| --- | --- | --- |
| Gate 9.4 | Used prices are 40 to 85% of new by condition and history | 21.2 |
| Gate 9 C-3 | Cap used-market demand so pink-slip wins can't flood it | 21.7 |
| Gate 9 L-20 | Lucky Lot starter prices overlap Class D new prices | 21.3 (closed) |
| Gate 7.3 | Condition grades shared with the used market | 21.2 |
| Gate 11 D-R38 | Older cars are priced at street market value, which drifts | 21.6 |
| Gate 13 D-R45 | Ex-police sedans sold at police auctions | 21.5 |
| Gate 14 D-R48 | Union Forge record hypercars only by private sale, found at Tier 5 | 21.3 |
| Gate 15 D-R50 | Collectibles above $8M sold only at auction | 21.5 |
| RI-023, RI-024 | Rivals hunt the same finds; engine stamps checked by auction houses | 21.4, 21.5 |
| RI-026 (declined) | Gate 20 still says crates can be robbed | D-R74 |

### 21.1 The ways to get a car

| Channel | What's there | Found by | Cash | Papers | The trade-off |
| --- | --- | --- | --- | --- | --- |
| **New-car showrooms** | The 78 roster models from 2018 on, at list price | The showroom strip, Motor Row *(working name)*, on the arterial; exotics by appointment through Atelier Veloce's book (Gate 8, Tier 4) | Clean only (fixed rule, A-02) | Certified, titled in your name | Known condition and a warranty, but full price, clean cash, and a car the police can trace to you (Gate 22) |
| **Certified pre-owned** | Low-mileage 2018-on trade-ins, inspected | The showrooms' back row | Clean only | Certified | No hidden faults (the dealer has already inspected it), but you pay for that: 1.10× fair value |
| **Used lots** | Three lots: **Lucky Lot Motors** *(working name, Gate 8)* under the Ring for starters; the **Harbour Import Yard** *(working name)*, where a ship each week brings import-market cars, some with missing papers; and one more lot per district as the map allows | Rumour (Lucky Lot), then just driving past | Dirty accepted, no questions | Mixed | Cars in stock today with no waiting, at a 1.20× markup |
| **Private sales** | The bulk of the market: anyone selling anything | Classifieds in the daily paper, notice boards (the six stores, diners, meets), word of mouth at pull-offs | Usually dirty | As the seller has them | Best prices and rarest cars, but sellers lie (21.4) |
| **Auctions** | Impound and police auctions, Trophy Lot auctions (Gate 70), the collector house (21.5) | Notices, catalogues | By house | By house | Cars nobody else sells, but you bid against named rivals |
| **Finds, kits, slips** | Barn finds (Gate 19), kits (Gate 20), pink slips (Gate 69) | Their own systems | — | Often none | Covered in those gates |
| **Union Forge private sale** (D-R48) | The record hypercars | Their factory rep calls after you're seen in a top-speed run at Tier 5 | Clean only | Certified | The only way to buy them; one offer, take it or leave it, valid for 3 game days |

### 21.2 What a used car is worth

Every used car carries a full record (SC-6): model and year, **mileage**, **condition of every part** (Gate 7 grades), **history** (major repairs, engine failures, every pink slip it changed hands in, famous wins), **number of previous owners**, **installed parts**, **papers** (21.8) and, on rare cars, **engine numbers** (RI-024).

**Fair value** = M × U × C × K × H × D, where:

| Factor | Values |
| --- | --- |
| **M**, market value (D-R66) | The roster price: the value in Mint condition with a clean history |
| **U**, drive-off | 0.85 for a 2018-on car once it has been registered; 1.0 otherwise |
| **C**, condition (overall, weighted by part value) | Mint 1.00 · Good 0.90 · Worn 0.75 · Tired 0.55 · Scrap 0.35 |
| **K**, mileage | Under 100,000 km 1.0 · under 200,000 km 0.95 · above 0.85 |
| **H**, history (Gate 7.5) | −5% per major repair (to −20%), −15% engine failure, +5 to +40% famous win, −30% salvage title, −40% no papers, +20% matching numbers on rare cars (RI-024); floor 0.2 |
| **D**, demand | 0.85 to 1.25 per model, drifting on the world clock (21.6) |

For 2018-on cars, a running car (Mint to Tired) comes out at 47 to 85% of new, inside Gate 9's 40 to 85%. Scrap cars (30%) are salvage, outside that range by design.

**Installed parts are never worth what you paid for them.** The buyer adds a share of the parts' used value (Gate 41): 30% in a private sale, 10% on a trade-in, 50% from a crew buyer (they want the parts), and **minus 10%** from a collector, who wants originality. Whether to strip the parts and sell them separately (Gate 41) or sell the car built is a decision every time.

**Worked listings** (computed by [`tools/market.py`](tools/market.py)):

| Car | Listing | True condition, km | Seller | Fair value | Ask | Haggle floor |
| --- | --- | --- | --- | --- | --- | --- |
| C-302 Sumo (1987, M $8,000) | Lucky Lot starter | Worn, 160,000 | lot | $5,700 | $6,800 | $6,200 |
| C-311 Jet (1988, M $7,000) | Lucky Lot starter | Worn, 120,000 | lot | $5,000 | $6,000 | $5,400 |
| C-319 Pétard (2000, M $5,000) | Lucky Lot starter | Worn, 210,000 | lot | $3,200 | $3,800 | $3,400 |
| C-210 Payday (2004, M $5,000) | Lucky Lot starter | Worn, 150,000 | lot | $3,600 | $4,300 | $3,800 |
| C-389 Hako Kei (2000, M $5,000) | Lucky Lot starter | Good, 90,000 | lot | $4,500 | $5,400 | $4,900 |
| C-034 Hayase (2001, M $11,000) | Lucky Lot starter (bad history) | Good, 140,000 | lot | $8,000 | $9,600 | $8,600 |
| C-013 Kurenai S (1999, M $30,000) | Classifieds, Sport-tier parts fitted | Good, 130,000 | honest | $26,800 | $28,600 | $26,300 |
| C-009 Yamikaze R (1999, M $160,000) | Notice board; fresh paint hides a Bent rear corner | Tired, 180,000 | flipper | $90,300 | $162,500 | $146,300 |
| C-006 Hibana Nova (2023, M $55,000) | Certified pre-owned at the dealer | Mint, 8,000 | cpo | $46,800 | $51,400 | $48,900 |
| C-136 Marshal (2008, M $4,000) | Impound auction reserve (ex-police) | Worn, 240,000 | honest | $2,600 | $2,600 | $2,300 |
| C-003 Hibana Z (1990, M $32,000) | Word of mouth: a rival selling after a loss | Good, 110,000 | racer | $28,600 | $29,900 | $25,400 |
| C-474 Foxhound Dealer Special (1969, M $400,000) | Estate sale, sight unseen | Tired, 60,000 | estate | $264,000 | $184,800 | $184,800 |

The flipper's Yamikaze shows the point of inspection: it is listed as Good at $162,500, it is really Tired, and it is worth $90,300.

### 21.3 Dealers and lots

**Showrooms.**
- **Stock.** S class and below are on the floor. **X-class new cars come by allocation**: each maker gets one per month, which goes to the buyer with the best standing. Standing = tier + cars already bought from that maker + a clean fraud record (21.5). A named rival who wants the same car competes for the allocation under RI-023's rules, and the salesman tells you who's ahead of you on the list. Wait: 3 to 14 game days.
- **Warranty.** 60 game days, covering engine and drivetrain failures from wear. Any change to the engine, induction, fuel, drivetrain or ECU voids it, and so does a pink-slip change of hands. The decision: race it stock under warranty, or tune it now.
- **Finance.** 25% down in clean cash, then 12 weekly payments, 18% total interest. The lender has a lien on the title, so the car can't be sold until it's paid off. Miss two payments and the car is repossessed the next time it's left unattended (outside your garage, at a pull-off while you're in another car). The debt stays on you, along with a $2,000 fee, and the car carries a repo flag that stops dealers from financing you for 30 game days. **A financed car can be put up in a pink slip.** If you lose it, the debt stays with you and the lender's repo agents go after the new owner, whose crew then blames you (Gate 79 standing −1). The player can buy speed early, but owes money for it (SC-8).
- **Trade-in.** 70% of fair value plus 10% of the parts, as clean credit against a new or CPO car (never as cash). Cars with no papers or forged papers are refused.

**Lucky Lot Motors (closes L-20).** The six starters are used Worn and Good cars with the 1.20 lot markup, which comes to **$3,800 to $9,600**. That amends D-R31's $4,000 to $11,000. Class D new cars (2018 on) are rare in the roster, and the lot's cars are 15 to 35 years old, so the overlap Gate 9 flagged is just the old-car market working. L-20 is closed.

**Harbour Import Yard.** The ship comes in weekly on a fixed day. Each ship brings 6 to 10 import cars. A third of them have no papers or incomplete papers: they're cheap (0.6× fair value), but they need a cert (Gate 22) before they're legal. The best cars go on ship day, and rivals know the day too.

### 21.4 Private sales: finding, inspecting and haggling

**Finding.** No listing is ever a map marker. A classified gives the car, the price and a phone number or a description ("ask for Dez at the tyre place on Fifth"). The seller names the place to meet. Word-of-mouth listings come from rivals at pull-offs ("Kenji's selling his Kurenai, he needs the money"). Notice boards are physical: you read them in person.

**Sellers.** Each listing has a seller type, which the player infers from the ad, the conversation and the seller's patter. It is never labelled.

| Seller | Ask | Floor | Behaviour |
| --- | --- | --- | --- |
| Honest | 1.00× | 92% | States known faults. Lets you inspect. |
| Motivated | 0.80× | 80% | Needs cash tonight. Takes dirty cash and leaves the listing within 1 to 2 days. |
| Dreamer | 1.30× | 98% | Overprices and won't move. Relists 10% lower after 5 days. |
| Flipper | 1.10× on the *claimed* condition | 90% | Fresh paint, steam-cleaned engine. Hides one or two faults and may clock the mileage. |
| Estate | 0.70× | Fixed | Sold sight unseen through a lawyer. You learn what you bought when you open the garage. |
| Crook | 0.50× | 70% | The car is stolen or rebadged. Papers are forged or missing (21.8). |
| Racer | 0.90× | 85% | Selling after a loss or before an upgrade. Full history, parts fitted. |

**Hidden faults.** Each private car has 0 to 4 hidden facts: a part one or more grades worse than claimed, hidden damage from a back-alley repair (Gate 7.4), clocked mileage, overstated horsepower, non-matching engine numbers, or a stolen status. The player can pay to uncover them:

| Inspection | Cost | Time | What it reveals |
| --- | --- | --- | --- |
| Look it over | Free | 1 real minute | Body zones and tyres exactly; each hidden fact has a 25% chance to show (a tell: overspray, fresh bolts, a pedal worn smoother than the mileage) |
| Test drive | Free | 3 to 5 real minutes, with the seller in the car | Engine, drivetrain, brakes and suspension faults at 70%. Push it past 80% of the car's limit and the seller ends the drive. |
| Mechanic's inspection | $200 to $2,000 by class, or the midnight mechanic (RI-005) for free if he respects you | 1 game hour; the car goes to his bay | Every fault except forged stamps and stolen status |
| Dyno pull | $150 at any of the six stores | 30 game minutes | True horsepower and torque |
| Papers and stamps check | $500 at a cert office (Gate 22) or a specialist | Next game day | Stolen status, forged papers and engine numbers |

**"Buy as seen" is always available**, and most cheap cars are bought that way. Inspection is a choice about risk, not a chore.

**Drive-off.** On a test drive, you can just keep driving. The car is reported stolen (heat, Gate 72), has no papers, and sells only at chop prices (0.4×). That seller and everyone who heard about it never deal with you again.

**Haggling is one decision (RP-9).** You make one offer per visit. The seller accepts if it's at or above their floor. Each fault you found and **name** lowers the floor by its repair cost (dreamers ignore this). The floor also drops 2% per game day the car has been listed after day 3. An offer 15% or more under the floor offends the seller, who won't deal with you again for 3 game days (motivated sellers excepted). The whole loop is: inspect to learn, then name what you found to pay less.

**Rivals read the same paper (RI-023).** Named rivals buy listings priced under 85% of fair value, usually within 1 to 2 game days. You see "SOLD" on the board with a name, and later the car turns up at a pull-off. Rivals follow fixed rules (they read the paper in the morning, they buy within their class and budget). The market is never scripted to beat you to a car.

### 21.5 Auctions

| House | When | Lots | Cash, fees | Special rule |
| --- | --- | --- | --- | --- |
| **Impound and police auction** | Monthly, first weekend, at the city impound yard | 15 to 25: seized street cars (often with racers' parts still fitted), abandoned cars, ex-police Marshals (D-R45) | Clean; 5% buyer's premium | One viewing hour, look only. **Your own impounded car comes up here** if you leave its release fee unpaid for 14 game days (Gate 72), so you can win it back cheap or watch a rival take it. |
| **Trophy Lot auction** | Gate 70 | Welchers' cars | Dirty; no premium | Gate 70 |
| **The Lantern Rooms** *(working name)*: the collector house | A minor sale monthly and a major sale every quarter; catalogues found at Atelier Veloce, in magazines (Gate 91) and at estate lawyers | Collectibles, legends, D-R50 cars above $8M, the best barn finds | Clean; 12% buyer's premium, 8% seller's fee | **Verifies engine numbers** before the sale (RI-024) and prints "matching numbers verified" in the catalogue. A forged stamp found here wipes the car's value premium and puts a **fraud record** on you (D-R72). To bid you need Tier 4 or a 10% deposit; anyone with papers can consign. |

**Bidding.** Bidding happens live, in real time, against 6 to 20 bidders, of whom 3 to 6 are named rivals. Each bidder's ceiling is their value estimate × how much they want the car (0.8 to 1.3), capped by their **wallet**.
- **Tells (RP-4).** Within 10% of their ceiling, a bidder hesitates: the paddle comes up late, they check with their partner. It's always visible, never a number.
- **The jump bid.** You can raise 20% in one go. A rival within 15% of their ceiling folds even though they could still afford it; one further away calls, and you've overpaid. It works like Pressure in the duel.
- **Wallets follow the street.** A rival's wallet is their crew's real cash. Beat them for a big stake the night before and their ceiling drops at the next sale. Rumours tell you who's flush and who's broke. Racing sets up the auction.

### 21.6 A market that moves

Demand **D** for each model drifts between 0.85 and 1.25 on the world clock. The player can see it in the papers' asking prices, the monthly price guide at newsstands (Gate 91) and what lot owners say. It is never shown as a stock ticker.

| Driver | Effect on demand |
| --- | --- |
| Public wins by that model (crowd present or magazine coverage), **including the player's** | +2% per famous win, up to +25%; fades 1% per game day |
| A crew rising or falling (Gate 79) | Its signature models rise or fall 5 to 10% |
| Wet season | AWD cars +10% |
| Police crackdown on a model (Gate 72) | −10% while it lasts |

**The buy, race, sell loop.** Buy an unloved model cheap, win in public with it, and the whole model rises, while your own car also earns its famous-win premium on top. Then sell it high or keep it.

### 21.7 Selling

| Channel | Pays | Speed | Notes |
| --- | --- | --- | --- |
| Trade-in at a showroom | 70% of fair value + 10% of parts, as clean credit | Instant | Papers needed; credit only |
| Used lot | 60% of fair value + 10% of parts, cash | Instant | Lucky Lot buys anything with papers; the Harbour yard buys anything |
| Private listing | Your asking price, if a buyer accepts | 1 to 7 game days; buyers come to test-drive | Price over fair value sells slowly; at 0.9× fair value it sells in a day |
| Crew buyer | 85% of fair value + 50% of parts, dirty | 1 game day | Your old car, with your parts, races for their crew |
| Collector house | Hammer price minus 8% | Next sale | The best route for collectibles. X and L cars sell **only** here or to a collector contact (3 to 14 game days). |
| Scrap | 0.35× fair value | Instant | Pull-A-Part Cathedral |

**Flood cap (closes Gate 9 C-3).** Each car the player sells in the same class within 7 game days pays 10% less than the last, down to −40%. The cap recovers 5% per game day. Cars won in pink slips also carry their slip history, and selling one inside its former owner's territory within 7 game days tells that crew where it went.

**Market income never beats racing.** Flips are capped by the haggling floors, by the 30 to 40% gap between buying and selling prices (dealers and lots), by the flood cap, and by rivals buying underpriced listings first. A dedicated flipper at Tier 3 nets about $6,000 to $9,000 per hour. Racing nets about $23,500 (Gate 9.2). That makes flipping a side income, worth it mainly for the cars you couldn't otherwise reach.

### 21.8 Papers on the used market

| Papers | Value | Can be sold to | Risk |
| --- | --- | --- | --- |
| Clean title | 1.0 | Anyone | — |
| Salvage title (rebuilt from Scrap) | −30% | Anyone; dealers trade in at 50% | Must pass a cert inspection (Gate 22) |
| No papers (finds, kits without the Papers crate, imports) | −40% | Lots, crews, private buyers | Heat at checkpoints; impound if stopped |
| Forged papers | Shows as clean | Anyone, until a check | A check at a cert office, auction or traffic stop finds it: impound and fraud record |
| Stolen | Shows as clean or none | Crook network at 0.4× | Found by a papers check; impound, heat, and the owner's crew comes for you |

The full cert system, including turning no-papers cars legal, is Gate 22.

### 21.9 The idea man (Gate 21 pitches; vote in session 3)

| ID | Idea | Loop change |
| --- | --- | --- |
| RI-028 | **Your old cars come back.** A car you sell (built or stock) goes to a real buyer in the world. If the buyer is a named racer, they race it, with your parts, in your class, and they call you out in it. | Selling a built car becomes a choice about arming a rival: strip it first, sell to an outsider for less, or accept you'll meet it again |
| RI-029 | **The want list.** Tell a lot owner, a mechanic or the Harbour yard which model you're after and pay a finder's fee. When one turns up, they call you before it's listed, unless a rival paid more for the same model, in which case they call the rival first. | Lets the player hunt a specific car with no marker, and pits them against named rivals' money for it |
| RI-030 | **Pull-off fire sales.** After a duel, a broke loser may offer you their car for cash on the spot, well below fair value, no papers check. You have to be carrying the cash, and cash carried at night can be seized in a traffic stop (Gate 72). | Winning creates buying chances, and how much cash you carry at night becomes a risk decision |

### 21.10 Decisions

| ID | Decision |
| --- | --- |
| D-R66 | Roster price = **market value M** in Mint condition with a clean history. Fair value = M × U × C × K × H × D (21.2). 2018-on cars lose 15% when registered. |
| D-R67 | Channels: showrooms, CPO, three used lots, private sales, three auction houses, Union Forge's private sale, plus finds, kits and slips. Working names: Motor Row, Harbour Import Yard, Lantern Rooms. |
| D-R68 | Seven seller types, never labelled. Five inspection levels. "Buy as seen" is always available. Haggling is one offer per visit, and each named fault lowers the floor. |
| D-R69 | The live market holds 60 to 90 listings: classifieds 25 to 35, notice boards 12 to 18, word of mouth 4 to 8, the three lots 18 to 30, CPO 4 to 8. 10 to 15 new listings appear per game day, and each lives 2 to 10 game days. Rivals buy listings under 85% of fair value. |
| D-R70 | Flood cap: −10% per extra sale in the same class within 7 game days, floor −40%. Market income stays at about a third of racing income. |
| D-R71 | Showrooms: clean cash only, X-class by monthly allocation, 60-day warranty voided by mods, finance with a lien and repossession; financed cars can be slipped and the debt stays. Trade-in is credit only, at 70%. |
| D-R72 | Auctions: impound (where unpaid impounds end up), Trophy Lot (Gate 70) and the collector house (verifies stamps). Live bidding with tells, jump bids, and wallets that follow duel results. A caught forgery creates a **fraud record**, separate from the Welcher Blacklist (session 2 condition on RI-024). |
| D-R73 | Installed parts add 30% (private), 10% (trade-in), 50% (crew) or −10% (collector) of their used value |
| D-R74 | **Amends D-R63.** Kit crates are not robbed in transit (RI-026 was declined). Rivals can still reach a crate drop first under RI-023. |
| D-R75 | Amends D-R31: Lucky Lot's starters cost $3,800 to $9,600 (closes L-20) |

---

### 21.11 Critic pass

| # | Issue | Size | Fix |
| --- | --- | --- | --- |
| C-1 | Buy low, sell high could become a spreadsheet trading game that pays better than racing and pulls players off the street. | **Large** | Fixed: flood cap, haggling floors, a 30 to 40% gap between buying and selling at dealers and lots, private sales taking days, and rivals buying underpriced listings. Flipping nets about a third of racing's hourly rate (21.7). The best market move is the buy, race, sell loop (21.6), which runs **through** racing. |
| C-2 | Inspection and haggling on every purchase would be a chore and a minigame (RP-9). | **Medium** | Fixed: "Buy as seen" is always available; inspections are single choices with a cost; haggling is one number per visit. |
| C-3 | Trade-ins turn dirty-bought cars into clean money, an exploit around A-02. | **Medium** | Fixed: credit only, never cash; at 70% it loses 30% and needs papers. This is laundering at a bad rate, which is authentic. The rate must stay worse than the Era 2 laundering system's (Ledger L-45). |
| C-4 | A Tier 2 player who finds a $15M barn car couldn't sell it if the collector house needed Tier 4. | **Medium** | Fixed: anyone with papers can consign; only **bidding** needs Tier 4 or a 10% deposit. |
| C-5 | Rivals buying listings before you looks like the game cheating. | **Medium** | Fixed: rivals follow fixed rules (morning paper, their class and budget, under 85% of fair value only), "SOLD" shows the buyer's name, and the car later turns up in the world. |
| C-6 | Certified pre-owned priced above new (an early draft had 1.25×). | **Medium** | Fixed: 1.10× fair value; the worked Hibana Nova CPO is $51,400 against $55,000 new. |
| C-7 | Showroom, lot and auction house working names need screening against real businesses. | Small | Ledger L-44 (joins L-17) |
| C-8 | The trade-in rate depends on the Era 2 laundering rate, which racing doesn't own. | Small | Ledger L-45 |
| C-9 | Phones in classifieds assume Era 2's period technology. | Small | Ledger L-46: check against the Era 2 setting bible |

**Verdict:** PASS after fixes C-1 to C-6.

Progress: 21 of 100 | Ledger: 46 small issues (L-20 closed) | Next: Gate 22 Certifications, papers and laundered cash.
