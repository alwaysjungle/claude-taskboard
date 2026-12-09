# Fortuna Bay Street Racing: Road to 100
## Gate 44: Build ceilings, max SI and trims

*Status: PASSED by self-critic. Draft 1, 7 December 2026.*

**Goal.** Gate 26 promised that "a Prototype part on a kei car is still a kei car". This gate sets the most SI any build can reach, for every one of the 500 cars, and delivers the factory trims owed since Gate 1.4 (L-50).

**Pass criteria.**
1. Every car has a ceiling, computed and checked against an unlimited build.
2. Class L stays special. It's reached only by cars that start in S or higher (Gate 4.2: "a flagship tuner can climb from S to L"), never by a cheap car with money behind it. Kei cars never reach S (Gate 4.2).
3. The ceiling is honest and readable (RP-4, SC-5). Nothing is secretly nerfed. The garage shows it, and parts never do less than the dyno says.
4. There are about 150 trims, computed through the same tools, and none passes its car's ceiling.

### 44.1 The problem, in numbers

`tools/ceilings.py` builds every car in the roster with every category at one tier (Slick tyres, ignoring failure risk), then measures it.

| Body | Cars | Headroom | Cap | Stock SI (median) | Ceiling (median) | Unlimited Prototype build (median) | Ceiling binds on |
| --- | --- | --- | --- | --- | --- | --- | --- |
| kei_truck | 2 | +300 | 649 | 213 | 513 | 775 | 2 of 2 |
| kei | 10 | +350 | 699 | 266 | 616 | 813 | 10 of 10 |
| van | 11 | +350 | 799 | 238 | 588 | 763 | 11 of 11 |
| wagon | 8 | +400 | 849 | 492 | 849 | 886 | 8 of 8 |
| truck | 54 | +400 | 849 | 399 | 799 | 858 | 53 of 54 |
| coupe | 137 | +450 | 899 | 522 | 899 | 925 | 129 of 137 |
| gt | 39 | +350 | 899 | 622 | 899 | 953 | 39 of 39 |
| hatch | 60 | +450 | 899 | 454 | 899 | 885 | 45 of 60 |
| sedan | 68 | +400 | 899 | 534 | 899 | 914 | 61 of 68 |
| exotic | 40 | +250 | 899 | 763 | 949 | 989 | 40 of 40 |
| muscle | 48 | +400 | 899 | 463 | 863 | 907 | 46 of 48 |
| hyper | 23 | +150 | 999 | 857 | 999 | 992 | 10 of 23 |

Ceiling class counts: D 0, C 2, B 10, A 37, S 52, X 312, L 87

Without ceilings, every coupe with Prototype parts reaches the L class (median 925), a kei car gets to X (813), and a kei truck to S (775). All 500 cars end up in the top two classes and the roster's character disappears. The "Ceiling" columns show the fix.

### 44.2 The platform limit

**Ceiling = the lower of (stock SI + the body's headroom) and the body's cap.** It's never lower than stock.

- **Headroom** is how far a car can be built up (+150 for hypercars, which are already near the top, up to +450 for coupes and hatches, the tuners' bodies).
- **The cap** is the most the body can carry. Kei trucks top out at 649 and kei cars at 699 (A; Gate 4.2 says a kei car is "a giant-killer in B and A but never in S"), vans at 799, trucks and wagons at 849, and road cars and exotics at 899. Hypercars cap at 999.
- **Flagships.** Any car that starts at SI 700 or more (S class or better), except kei cars, kei trucks and vans, can go 50 above its body cap, into L. That's Gate 4.2's "a flagship tuner can climb from S to L". The Black Toll (stock 905) reaches 949.
- **In the garage**, the ceiling shows as the far end of the SI bar, and the space left is the **build budget**. When a part would take the car past it, the fitter refuses it and says why ("the shell won't take it: it'll tear the strut towers out"). Parts never quietly lose effect.
- **Swaps don't move the ceiling** (Gate 30). A V8 in a kei car is still bound by the kei car's limit.
- **Ceilings are judged at the highest-SI setting** (boost controller RI-037, gearing presets RI-040, tyres carried), so nobody can sandbag past them.

**Worked ceilings:**

| Car | Body | Stock SI | Ceiling | Race-tier build | Unlimited Prototype build |
| --- | --- | --- | --- | --- | --- |
| C-019 Kaname | coupe | 448 C | 898 X | 816 | 904 |
| C-346 Goggles | coupe | 191 D | 641 A | 632 | 732 |
| C-389 Hako Kei | kei truck | 182 D | 482 C | 589 | 694 |
| C-453 Hornet's Nest | kei | 562 B | 699 A | 845 | 930 |
| C-252 (exotic) | exotic | 868 X | 949 L | 985 | 999 |
| C-292 Orage | hyper | 858 X | 999 L | 988 | 999 |
| C-441 Black Toll | coupe (legend) | 905 L | 949 L | 976 | 999 |

Ceiling classes across the roster: C 2, B 10, A 37, S 52, X 312, L 87.

What this means:
- **Most cars can be built to X**, the street's top class, which fits the director's "forza selections" request. The gap between cars is how much it costs and risks to get there (Gates 26 to 43), and what each car's ceiling allows.
- **L is 87 cars, all of them S class or better from the factory:** 22 hypers, 26 exotics and 39 flagship tuners, GTs and muscle cars. No car that starts below S can reach L.
- **Character survives.** The Goggles stops at A, the Hako Kei at C. A cheap car has a real limit, which gives a reason to buy the next car (Gate 21).

### 44.3 Factory trims (closes L-50)

A trim is a factory-built version of a roster car with a Sport-tier package fitted. It's road-certified and has a clean title (Gate 22). Trims are bought from showrooms and lots like any car (Gate 21), and sold used.

| Region (source gate) | Suffix | Package |
| --- | --- | --- |
| Japanese tuners (11, 12) | **Kai** | Sport intake and exhaust, coilovers and anti-roll bars, Sport brakes, Performance tyres |
| American (13, 14) | **Stage One** | The same |
| European (15) | **Leggera** | The same |
| Kei and hatch (16) | **Hot** | The same |
| Vans and trucks (17) | **Trail** | Sport intake and exhaust, a lift kit, All-terrain tyres |

- **Which cars:** for each maker, up to three of its cheapest cars from 1965 on, in classes D to S, where the package adds at least 10 SI. Rare, hidden and one-off cars have no trims.
- **Price:** the car's price plus 70% of the package's store price. A factory package is cheaper than building it yourself, but never free.
- **Count: 133 trims** (in `tools/data/trims.csv`, built by `python3 -I tools/ceilings.py write`). That's close to Gate 1.4's "about 150". The remaining gap is accepted, because forcing more would add trims worth less than 10 SI. By class: D 20, C 21, B 49, A 22, S 19, X 2. **None passes its car's ceiling.**

| Trim | Base car | Base SI | Trim SI | Base price | Trim price |
| --- | --- | --- | --- | --- | --- |
| Ginga Kai | C-017 | 429 C | 549 B | $9,000 | $21,100 |
| Kurenai Kai | C-014 | 470 C | 582 B | $16,000 | $28,100 |
| Fusée Hot | C-315 | 378 D | 493 C | $18,000 | $26,900 |
| Filament Stage One | C-235 | 608 A | 655 A | $35,000 | $55,500 |
| Tumbler Hot | C-347 | 495 C | 594 B | $65,000 | $77,100 |

The suffixes avoid real trim names. Ledger L-81 screens them with the rest.

### 44.4 Decisions

| ID | Decision |
| --- | --- |
| D-R148 | Build ceiling per car = min(stock SI + body headroom, body cap, 999), never below stock. The headroom and cap table is in tools/ceilings.py PLATFORM. Cars at stock SI 700 or more (not kei, kei truck or van) get +50 on the cap (corrected at Gate 46 to match Gate 4.2) |
| D-R149 | Only cars that start in S or higher can reach L (87 cars). Kei cars cap at 699 (corrected at Gate 46 to match Gate 4.2) |
| D-R150 | The ceiling is a visible build budget. The fitter refuses parts past it, and parts never secretly lose effect. Ceilings are judged at the highest-SI setting, and swaps don't move them |
| D-R151 | 133 factory trims (Kai, Stage One, Leggera, Hot, Trail) priced at car + 70% of the package. Closes L-50 |

### 44.5 Idea man

| ID | Idea | Loop change |
| --- | --- | --- |
| RI-049 | **Buy the trim or build it.** A trim is cheaper, but its package parts are factory Sport parts with no brand. Building it yourself costs more, but you choose the brands and keep the old stock parts to sell (Gate 41). Rivals at a party can tell a trim from a build with the hood up (RI-034): a trim reads as "bought it", a build reads as "built it", and the call-outs and Rep differ. | Gives a real reason to build instead of buying factory power, and makes the hood read say something about the driver as well as the car. |

**Session 8 result: declined** (three No votes, Harm: dressing). The buy-or-build trade-off already lives in D-R151's pricing.

### 44.6 Critic pass

| # | Issue | Size | Fix |
| --- | --- | --- | --- |
| C-1 | Without ceilings, all 500 cars crowd into X and L at full build, and L stops meaning anything (44.1). | **Large** | Fixed by the platform limit (44.2) |
| C-2 | A ceiling that quietly reduces part effects would break SC-5 and RP-4. | **Medium** | Fixed: the ceiling is a visible budget, and the fitter refuses past it. Every fitted part does what the dyno shows |
| C-3 | At +25% of the car's price, the first trim draft was far cheaper than buying the parts, so it beat every build. | **Medium** | Fixed: the price is the car plus 70% of the package's store price |
| C-4 | 133 trims against Gate 1.4's "about 150". | Small | Accepted and stated (44.3); no ledger item |
| C-5 | Roster car C-252's model name, "Tramontana", is the name of a real small-run supercar maker. Gate 39 avoided it for a brand, but the roster uses it. | Small | Ledger L-80: rename it in the name screen |
| C-6 | Trim suffixes need the name screen. | Small | Ledger L-81 |
| C-7 | *(Found at Gate 46.)* The first draft contradicted Gate 4.2: it let kei cars reach S and stopped flagship tuners short of L. | **Medium** | Fixed: kei cap 699, kei truck 649, and the flagship rule (D-R148, D-R149). Trims are rechecked: none passes its ceiling |

**Verdict:** PASS after fixes C-1, C-2 and C-3. L-50 is closed.

Progress: 44 of 100 | Ledger: 81 small issues (17 closed) | Next: Gate 45 Parts integration check.
