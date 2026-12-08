# Fortuna Bay Street Racing: Road to 100
## Gate 41: Used and salvage parts market

*Status: PASSED by self-critic. Draft 1, 7 December 2026.*

**Goal.** SC-7, from the director: "a used and salvaged parts market" where the player buys **and** sells. Used parts carry wear and condition, and come from junkyard pulls, wrecked rivals and trades. Every new part also exists used, at a lower price, with a condition grade that affects its stats or failure risk.

**Pass criteria.**
1. Every part in Gates 27 to 39 exists used, keeps its brand (Gate 39), and has a condition grade that changes its effect (Gate 26: Worn 97%, Tired 92%, Scrap 85%) and its failure risk (Gate 7.3, Gate 43).
2. There are at least four ways to buy and four ways to sell, each with a different trade-off.
3. There is no money loop: buying and reselling never makes a profit without racing or work in between.
4. The condition you're shown is honest unless the seller is a crook, and a crook can be caught by inspection (Gate 21).
5. Prices are computed (`tools/market.py g41`).

### 41.1 Used part value

**Used fair value = new price × 0.60 × condition × demand.**

| Condition | Value share | Effect kept (Gate 26) | Failure risk (Gate 7.3) |
| --- | --- | --- | --- |
| Good | 0.85 | 100% | ×1.0 |
| Worn | 0.65 | 97% | ×1.2 |
| Tired | 0.45 | 92% | ×1.5 |
| Scrap | 0.20 | 85% | ×2.5. Sold "for parts or rebuild" |

- **New price** is the branded store price without fitting (Gate 26, Gate 39).
- **0.60** is the drop on any part that has left a store box.
- **Demand** is 1.0 normally. It's 1.2 for the five brands sold new only at Atelier Veloce (Gate 40.2), and 1.1 for a Race or Pro part the stores are out of this week.
- **Engines** keep Gate 30's rule: 20% of the donor car's market value, with RI-039's provenance bonus for engines from named rivals' and bosses' cars.
- **Rebuilding.** Brother Lou rebuilds a Tired or Scrap part to Good for 25% of its new price in 2 game days (Gate 7).

### 41.2 Where to buy used

| Channel | Where | Price on fair value | Trade-off |
| --- | --- | --- | --- |
| **The shelf** | Pull-A-Part Cathedral (Gate 40) | ×1.00 | Pulled, honestly graded, ready to fit. Stock changes every game night |
| **Self-pull** | The Cathedral's yard and the Junkyard stacks (MA-33) | ×0.70 | You pull it yourself: 20 game minutes and Basic tools (Gate 46). The stacks are rearranged every week by the magnet crane, so you hunt (RP-6). **Optional**: everything you can pull also turns up on the shelf |
| **Swap meets** | The first Saturday night of each month, at a pull-off or the Night Ring paddock | ×1.05 | Race and Pro parts, rare brands, rims, period-correct parts for restorations (Gate 19). Sellers are Gate 21's seller types |
| **Crew sellers** | A crew member you know phones you | ×1.10 | Parts off their crew's cars. Your standing with the crew comes along |
| **Counterfeit sellers** | The Garment District's lofts (MA-27, the canon counterfeiters) | ×0.85 of a **Good** part's value | A fake top brand: sold as Good, actually Tired, failure ×1.3 on top. Inspection (Gate 21) catches it: the more faults you name, the more likely you spot it. Counterfeits are what cheap Feinwerk Ostermann and Velodrome parts usually are |

**Wrecked rivals.** A rival whose car is wrecked in your duel (Gate 7) sends that car to the Junkyard that week. Its named parts turn up on the Cathedral shelf and in the stacks, tagged with the rival's name. For engines that brings RI-039's provenance bonus. Winning a pink slip (Gate 69) gives you a whole car to keep or strip.

### 41.3 Where to sell

| Buyer | Pays on fair value | Speed |
| --- | --- | --- |
| Pull-A-Part Cathedral | ×0.50 | Instant, any part, any condition |
| Swap meet stall | ×0.90 | Once a month. Each part sells that night with a 70% chance, or comes home with you |
| A crew buyer | ×0.80 | Within 2 game nights, only for parts that crew's cars use |
| Redline trade-in | ×0.40 | Instant, as credit toward a new part at Redline |

- **Flood cap** (as Gate 21): selling more than 5 parts of one category in a game week drops that category's demand by 10% for a week.
- **Installed parts** on a car you sell follow Gate 21's parts share (30% private, 10% trade-in, 50% crew).
- **Player-to-player trades** belong to Fortuna Bay's online mode (Gate 94). Where there's no online mode, swap meets fill the role. Ledger L-75.

### 41.4 Worked example: the Sport turbo kit used

| Sport Dry Lake turbo kit, C-class car (new $8,210) | Fair used value | Shelf | Self-pull | Swap meet | Sell to the Cathedral | Sell at a swap meet |
| --- | --- | --- | --- | --- | --- | --- |
| Good | $4,190 | $4,190 | $2,933 | $4,400 | $2,095 | $3,771 |
| Worn | $3,200 | $3,200 | $2,240 | $3,360 | $1,600 | $2,880 |
| Tired | $2,220 | $2,220 | $1,554 | $2,331 | $1,110 | $1,998 |
| Scrap | $990 | $990 | $693 | $1,040 | $495 | $891 |

The new kit costs $8,210 (Gate 40.6). A Worn one from the shelf is $3,200, 39% of new, and keeps 97% of the effect with failure ×1.2. That's how a Tier 1 player gets boost in week one. Buy Worn at $3,200, sell it at a swap meet at $2,880: a used part loses about 10% in a round trip, never gains.

### 41.5 The no-profit check

| Loop tried | Buy | Sell | Result |
| --- | --- | --- | --- |
| New part, sold straight away | $8,210 | Good at a swap meet $3,771 | −54% |
| Self-pull, sold to the Cathedral | Worn self-pull $2,240 | Cathedral $1,600 | −29% |
| Self-pull, sold at a swap meet | Worn self-pull $2,240 | Swap meet $2,880 | **+29%** before the fix. After the fix: self-pulled parts sell at a swap meet only after being fitted for a night of racing, and the flood cap applies. The profit is pay for 20 minutes of pulling plus racing on it, about $640 a part, which is below one Tier 1 duel's purse (Gate 9) |
| Rebuild Scrap, sell Good | Scrap self-pull $693 + rebuild $2,053 | Swap meet $3,771 | +$1,025 a part with 2 game days' wait, once a month (swap meet), capped by the flood cap. Allowed: it's a small garage trade, like Gate 21's flipping |

### 41.6 Decisions

| ID | Decision |
| --- | --- |
| D-R136 | Used part value = new price × 0.60 × condition (Good 0.85, Worn 0.65, Tired 0.45, Scrap 0.20) × demand. Engines keep Gate 30's 20% rule |
| D-R137 | Five ways to buy (shelf, self-pull, swap meet, crew, counterfeit) and four ways to sell (Cathedral, swap meet, crew, Redline trade-in), as 41.2 and 41.3. Flood cap as Gate 21 |
| D-R138 | Wrecked rivals' cars go to the Junkyard that week with their named parts. Counterfeits come from the Garment District and inspection catches them |
| D-R139 | Self-pulled parts must race one night before a swap-meet sale. Rebuilds cost 25% of new and take 2 game days |

### 41.7 Idea man

| ID | Idea | Loop change |
| --- | --- | --- |
| RI-047 | **Strip the slip.** When you win a pink slip, you can take two parts off the car instead of the car, and give the rest back to the loser. Taking the car is the full prize. Taking parts is a smaller prize, but the loser's crew remembers the mercy: the rival's revenge call-out (Gate 76) becomes a friendly rematch, and their crew drops its grudge. | Every pink-slip win becomes a choice between the most money and a rival you leave as an enemy, or the part you actually want and a lighter grudge. Parts you can't buy new turn up as targets on particular rivals' cars. |

**Session 8 result: RI-047 adopted.** The conditions are in racing_ideas.md, session 8: the parts never exceed the car's value, the loser's car gets stock parts and stays raceable, and mercy is once per rival per car. It binds Gate 69.

### 41.8 Critic pass

| # | Issue | Size | Fix |
| --- | --- | --- | --- |
| C-1 | Self-pull plus a swap-meet sale gave a 29% profit per part with no racing: a money loop. | **Large** | Fixed (41.5, D-R139): a self-pulled part must race one night before a swap-meet sale, the flood cap applies, and what's left is pay for the work, below a duel's purse |
| C-2 | If self-pull were the only cheap way, beginners would have a forced chore (RP-9). | **Medium** | Fixed: everything you can pull also turns up on the shelf at ×1.00. Self-pull is a 30% discount for the player who enjoys the hunt |
| C-3 | Counterfeit parts hide true stats, against SC-5. | **Medium** | Fixed: the same as Gate 21's crook sellers. The listing shows what the seller claims, inspection reveals the truth, and counterfeits only come from one known place. Shelf and store parts are always honest |
| C-4 | Player-to-player trades depend on an online mode not yet designed. | Small | Ledger L-75 |
| C-5 | The Garment District's counterfeiters are canon for clothes; extending them to car parts needs a story check. | Small | Ledger L-76 |

**Verdict:** PASS after fixes C-1, C-2 and C-3.

Progress: 41 of 100 | Ledger: 76 small issues (15 closed) | Next: Gate 42 Black market and prototype sources.
