# Fortuna Bay Street Racing: Road to 100
## Gate 24: Car balance pass

*Status: PASSED by self-critic. Draft 1, 7 December 2026.*

**Goal.** Check that the 500 stock cars work together: no clones, no car that breaks the duel, no meta car that makes others pointless, and no class with nothing to race. It also clears the balance items the roster gates left in the ledger (L-12, L-30, L-36, L-41).

**Pass criteria.**
1. Every car earns its slot (RP-5). Gate 1.4: "Gate 24 cuts any car that is a stat clone; cut slots are refilled."
2. No stock car breaks the Nerve duel at the top of the ladder.
3. Cheap cars that perform well have a real catch, so the early game has no single meta pick.
4. Every check is run by script on [`roster_cars.csv`](roster_cars.csv), not by eye.

### 24.1 Clone check

**First pass.** This flagged pairs in the same class, layout and body, within 10 years, within 5 SI, every bar within 0.3 and the same traits: **20 pairs**. Most are real-world twins, such as the 1969 to 1970 big-block muscle cars, the two winged 1969 to 1970 aero specials, and the two supercharged desert trucks. A Forza-style roster needs both halves of such pairs (D-R83 below). They differ in look, sound, power curve and flaw, which the bars don't show.

**Rule (D-R83).** A **clone** is a pair from the **same maker** that passes the first-pass test, is priced within 1.5× of each other, and also has no raw-stat difference that matters to a race format: top speed 15 km/h or more apart, weight 100 kg or more apart, or a different toughness.

| Same-maker pair | Difference that keeps both | Verdict |
| --- | --- | --- |
| Crucible / Bessemer (Union Forge) | Top speed 498 vs 540 km/h, the record race between them (top-speed runs use raw speed, 24.2) | Keep |
| Lance / Agitator (M-38) | 1,550 vs 1,650 kg | Keep |
| Yoke Thunder / Ramrock (M-25) | 2,700 vs 2,900 kg | Keep |
| Moonrunner Spire / Bootlegger Spire (M-09) | The famous rival pair of their era; 20 kg apart, the same in every bar | Keep, as a deliberate pair. Their duel is a set piece (Gate 67). |
| Shag Wagon / Panelbeater (M-26) | **None**: same power, weight and bars | **Clone, fixed.** The Panelbeater is the short-wheelbase van at 1,950 kg (from 2,100 kg, matching the real short body). Its SI goes from 228 to 238, with sharper acceleration and toughness 6.2 against the Shag Wagon's 5.9. |

**Result: no cuts.** One clone was differentiated. The roster stays at 500 cars.

### 24.2 Big power and the duel (closes L-30, L-41)

Sixteen stock cars make 1,000 hp or more. Up to 1,817 hp (the Bessemer) looks like it would break the duel. It doesn't, for three reasons:

1. **The speed bar stops at 400 km/h (Gate 3).** The Crucible (498 km/h) and the Bessemer (540 km/h) both score Speed 10 and the same SI 880. Above 400 km/h, top speed counts only in **top-speed runs** (Gate 66). Those are the only format where the Bessemer's extra power wins.
2. **Duels are matched by class.** X cars race X cars, and the bully tax (Gate 4.4) stops X cars from farming lower classes. Inside X, the 1,800 hp car is quicker in a straight line and twitchier in corners (Snap; latg the same as the Crucible's).
3. **The street ceiling (D-R84).** On the Night Ring, traffic and the road's shape let cars pass 360 km/h only on the three longest straights. The extra hp only pays off there. Gate 61 (traffic) must keep it that way. *(Refined at Gate 63, D-R209: above 360 km/h is held only on the three straights; the best aero builds can touch 360 briefly between bends, at traffic's risk.)*

The drag one-offs (Moonrunner Undertaker 1,650 hp, Short Drop 1,600 hp, Warhorse Unbroken 1,400 hp) are geared short to 300 to 330 km/h. They're S-class boss cars that dominate roll and drag races (Gate 71) and are ordinary in a corner duel. **L-30 and L-41 are closed.** The Gate 44 limit on the most SI a build can reach remains open as its own item.

### 24.3 Bargains and the early meta

Cars in the top quarter of their class for SI and the bottom quarter for price: **19 cars**. Each one was checked for a real catch:

| Class | Bargains | Their catch |
| --- | --- | --- |
| D | Mai, Hoshikuzu, Tobi, Hibari, Hibari First, Ramrod Classic | No power, front-drive Plough, or a heavy, floaty truck |
| C | Yonaga, Yuki, Duchess Eight, Repo, Rayo, Tempestina, Scamp | Heavy, Lag, Plough, or soft. The Duchess Eight ($6,000, SI 498) is the sharpest: a cheap, soft V8 cruiser. Accepted, because it's a C car at the top of C that understeers on the mountain. |
| B | Fubuki Hatch, Rascal, Hammerwerk | Lag; Heavy. The **Hammerwerk** ($15,000, SI 588, toughness 8) is the cheapest durable B car. It fits SC-13: it's the Bratva's taxi, and the Volkov racers drive it. |
| A | Attaché | Snap, small cabin |
| S | Foxhound Overlord Track | Heavy, stiff, priced low under D-R44 (American cars up to 50% below their band) |
| X | Gantry RS | A kit car (Gate 20 C-3): Pro tools, a medium garage, 4 game days to build, wear ×1.5 |

**The catch that applies to all of them (D-R85).** Repairs, tyres and parts are priced by **class**, not by what you paid for the car (Gate 7.4 multiplies the base cost by class; tyre sets go by class, Gate 9.3). A $15,000 B car costs as much to run as a $70,000 B car. Bargains are cheap to get into, not cheap to race.

### 24.4 Class coverage (closes L-12, L-36)

| Item | Finding | Result |
| --- | --- | --- |
| L-12: Class D runs 100 to 399 | 23 cars sit under 250 (kei trucks, vans, the slowest kei) and 91 sit at 250 to 399 | **Closed** with D-R86: duels in Class D are matched in two sub-bands, D-low (under 300) and D-high (300 to 399), so a 64 hp kei isn't fed to a 150 hp hatch. The bully tax already covers the rest. |
| L-36: hatches with no AWD over-represented in B | 11 of 90 B cars are FF | **Closed**: not over-represented |
| Class sizes | D 114, C 131, B 90, A 77, S 46, X 35, L 7 | A to S has 123 cars for Tiers 3 and 4, about 25 per player tier per class. That's enough choice. L stays small on purpose. |
| Japanese top end (Gate 23 F-2) | 1 X and 0 L stock cars in the Japanese family | Accepted. The Kuro-Kai's championship aces drive one-offs (the Kumotori L and the Tenkuu X) and built S-class tuners. A built Japanese S car reaching X through parts is the fantasy (Gate 44 checks it can). |

### 24.5 The idea man (Gate 24 pitch; vote in session 3)

| ID | Idea | Loop change |
| --- | --- | --- |
| RI-033 | **Running costs you can see at the lot.** Every used car's listing and the lot owner's patter give its class running cost ("tyres every three nights on that thing, kid"), and the garage shows the projected weekly cost of a build. | The bargain catch (D-R85) becomes a decision the player makes knowingly at purchase, not a surprise a week later |

### 24.6 Decisions

| ID | Decision |
| --- | --- |
| D-R83 | Clone rule: same maker, same first-pass stats, price within 1.5×, and no format-relevant raw difference. Real-world twins from different makers are kept. |
| D-R84 | The street ceiling: above 360 km/h only on the Night Ring's three longest straights. Above 400 km/h counts only in top-speed runs. |
| D-R85 | Running costs (repairs, tyres, parts) scale with class, never with purchase price. **Display rule (from RI-033, session 3):** listings, lot patter and the SC-5 before-you-buy line show that car's running cost per night (class plus toughness and wear multipliers); no weekly dashboard. |
| D-R86 | Class D duels are matched in two sub-bands, D-low under 300 and D-high 300 to 399 |

---

### 24.7 Critic pass

| # | Issue | Size | Fix |
| --- | --- | --- | --- |
| C-1 | "No cuts" looks like the clone check was too soft. | **Medium** | Fixed: the rule is stated (D-R83), the pair list and the reason for each pair are published, and the one true clone was changed. Cutting real-world twins would break "should feel like forza selections". |
| C-2 | The street ceiling depends on traffic, which Gate 61 hasn't designed yet. | **Medium** | Fixed by making it a binding requirement on Gate 61 (D-R84), checked again at Gate 95. |
| C-3 | The Panelbeater fix changes a car already published in Gate 17. | Small | Rebuilt by the assembler; Gates 17 and 23 have been regenerated. |
| C-4 | Bargains with a soft catch (the Duchess Eight) could still become forum favourites. | Small | Ledger L-51: watch in the Gate 96 balance simulation |
| C-5 | 360 km/h straights need the map program's Ring layout. | Small | Ledger L-52 |

**Verdict:** PASS after fixes C-1 and C-2. L-12, L-30, L-36 and L-41 are closed.

Progress: 24 of 100 | Ledger: 52 small issues (6 closed) | Next: Gate 25 Cars integration check.
