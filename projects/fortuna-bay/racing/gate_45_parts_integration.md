# Fortuna Bay Street Racing: Road to 100
## Gate 45: Parts integration check

*Status: PASSED by self-critic. Draft 1, 7 December 2026. Phase 3 (Gates 26 to 45) complete.*

**Goal.** Check that Gates 26 to 44 agree with each other and with Phase 1 and 2: numbers, money, forward references, scope and adopted ideas. Clear the ledger items assigned to this gate (L-53, L-63, L-68).

### 45.1 Scope delivered

| Scope item | Where | Status |
| --- | --- | --- |
| SC-1 Physics recomputed after every upgrade | Every part is a set of carcalc inputs applied by `tools/build.py apply()`, including brands (39), tyres (36), rims (37) and trims (44) | **Done** |
| SC-3 Every upgrade | 24 categories × 5 tiers (26), detailed in 27 to 38. 40 brands (39), turbo layouts (39), 30 prototype parts (42) | **Done** |
| SC-4 Tyres and rims | 8 compounds (36), 12 rim makers and 140 designs (37). Paint stays in Gate 51 | **Done** for parts |
| SC-2 Body kits | Gate 53 (cosmetic), with widebody fitment rules already set in 36 and 37 | Phase 4 |
| SC-7 Used and salvaged parts | Five ways to buy and four to sell, wrecked rivals, counterfeits, rebuilds (41) | **Done** |
| Fixed rule: stickers +1 hp, cap +15 | Gate 38 | **Done** |
| Fixed rule: boost needs fuel and internals, with a warning line | Gates 27, 29 and 43. The line is shown before purchase, and the risk model makes it true | **Done** |
| Stores, black market, prototypes (Gate 1 scope row) | Gates 40 and 42 | **Done** |

### 45.2 Numbers that must agree

| Check | Result |
| --- | --- |
| **Gate 26's reference build** with Gate 31's differential and Gate 36's tyre price (L-63, L-68) | SI **677 (A)**, 0 to 100 in 5.3 s, parts $29,940, store-fitted $34,431. Gate 26 is updated. **L-63 and L-68 closed** |
| **Gate 3.5 and Gate 4 examples** (SI 651) against the full model | Both now carry a note pointing to 677, still Class A. **L-53 closed** |
| **Gate 9.4's price bands** against computed prices | Agree for a **Class C car** (Street $270–1,620, Sport $1,620–9,720, Race $5,400–32,400, Pro $18,900–113,400, Prototype $75,600–453,600). Across all classes the range is ×0.78 to ×3.6. Gate 9.4 now says so (fix C-1) |
| **Gate 9.5's hours** against computed builds | A typical Race build on an A car is $207,000 (9 hours at Tier 3, was 7). A typical Pro build on an S car is $968,000 (6 to 15 hours at Tiers 4 and 5, was 4 to 7). Gate 9.5 is updated (fix C-1) |
| **Gate 26's ceiling promise** ("a kei car is still a kei car") | Kept by Gate 44: the Hornet's Nest stops at 699 A with any parts, which also matches Gate 4.2 (corrected at Gate 46). **Agrees** |
| **The warning line** against Gate 43's risk model | Turbo kit alone: Rental (engine gone in 2 nights). Full support: Safe. **Agrees** |
| **Gate 38's 30 sponsoring brands** against Gate 39 | 30 marked. **Agrees** |
| **Gate 40's brand coverage** | All 40 brands sold new in at least one store. **Agrees** |
| **No money loops** (41.5) | One loop found and fixed in Gate 41 (self-pull to swap meet). Rebuild flipping pays about $1,000 a part, once a month: below a Tier 1 duel's purse. **Agrees** |
| **All 500 stock SIs reproduce** through `car_from_row` | Rechecked after the Gate 45 tool changes: unchanged. **Agrees** |

### 45.3 Forward references

A script listed every "Gate NN" reference from Gates 26 to 44 that points past Gate 45, and checked each against the gate map (D-R87). Two were wrong and are now fixed:
- Gate 40: store rumours pointed to Gate 61 (traffic). They now point to **Gate 60** (finding races).
- Gate 43: AI temperament pointed to Gate 76 (rival framework). It now points to **Gate 87** (rival AI).

All the others match their gate's title.

### 45.4 Adopted ideas landed in Phase 3

| Idea | Lands in | Status |
| --- | --- | --- |
| RI-034 Read the build at the party (sleepers) | 26, 39 (brands readable), 42 | Landed |
| RI-037 Boost controller | 28, 35 (cockpit layer), 44 (ceilings judged at its top setting) | Landed |
| RI-039 Engine provenance | 30, 41 | Landed |
| RI-040 Gearing for the venue | 31, 44 | Landed |
| RI-041 Pick the road | 32; needs Gate 63 and L-65 | Landed in parts |
| RI-044 Sponsor poaching | 38 | Landed; binds Gate 90 |
| RI-047 Strip the slip | 41, 42 | Landed; binds Gate 69 |

### 45.5 Walkthrough: from a rental to a safe A-class car

1. A Tier 2 player has the stock Kaname (SI 448, C) and $20,000 dirty.
2. At Redline, Nando tells them what they need. The fitter's warning line shows on the Sport turbo kit. The garage band for "turbo kit and fuel system only" reads **High**: the engine is gone in about 4 nights (Gate 43).
3. They buy it anyway, together with the fuel system, a Sport intercooler and cooling ($18,630 fitted), and race it. On night three the oil light flickers during a duel. They lift within the tell, lose the duel, and save the engine: limp mode and a 15% repair instead of a rebuild (Gate 43.5).
4. Next week they find **Worn Race internals** on the Cathedral shelf at $8,420, against $21,600 new (Gate 41). With Full tools, a friend's garage fits them (Gate 46). The band drops to **Safe**.
5. Coilovers, an LSD, semi-slicks and a wing take it to **SI 680 (A)**, 276 hp (computed). The safe build cost about $45,000 in total, used parts included. That's six hours at Tier 2, with the build's own winnings paying for most of it.
6. The garage shows the remaining **build budget**: 218 SI to the Kaname's ceiling of 898 (Gate 44).

No step was a chore, and nothing was hidden: every risk was on the screen before the car left the garage. **Passes.**

### 45.6 Decisions

| ID | Decision |
| --- | --- |
| D-R152 | Gate 9.4's bands are for a Class C car, ×0.78 to ×3.6 by class. Gate 9.5's hours follow the computed builds (Race on an A car $207,000; Pro on an S car $968,000) |
| D-R153 | The Gate 26 reference build uses Gate 31's differential and Gate 36's tyre price: SI 677, $29,940 in parts. Closes L-53, L-63 and L-68 |

### 45.7 Critic pass

| # | Issue | Size | Fix |
| --- | --- | --- | --- |
| C-1 | Gate 9's price bands and hours were written before the parts model. Computed builds cost up to 2× more at Pro tier on S cars, which would have made Gate 9's pacing false. | **Large** | Fixed: Gate 9.4 and 9.5 are updated to the computed numbers (D-R152). Pacing still holds: no purchase in 9.5 takes more than 16 hours at its tier |
| C-2 | Two forward references pointed to the wrong gates. | **Medium** | Fixed (45.3) |
| C-3 | Parts for a cheap car in a high class can cost more than the car (a typical Race build is about 3× a $70,000 A car). | Small | Accepted as the tuner's life and stated in Gate 9.4. Ledger L-82: check against player spending in the Gate 96 simulation |

**Verdict:** PASS after fixes C-1 and C-2. L-53, L-63 and L-68 are closed. L-04 (Gate 1's placeholder engine-failure chance) is also closed, because Gate 43 sets the real model. **Phase 3 is complete.**

Progress: 45 of 100 | Ledger: 82 small issues (21 closed) | Next: Gate 46 Garage spaces and tools.
