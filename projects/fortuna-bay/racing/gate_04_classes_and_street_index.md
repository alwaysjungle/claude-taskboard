# Fortuna Bay Street Racing: Road to 100
## Gate 4: Car classes and the performance index

*Status: PASSED by self-critic. Draft 1, 7 December 2026.*

**Goal.** One honest number for how fast a build is, the Street Index (SI), and a class system that makes "gear decides who can compete, skill decides who wins" exact.

**Pass criteria.**
1. SI is computed from Gate 3's derived performance by a stated formula, never hand-set, and recomputed after every part, tune change and damage.
2. Classes are SI bands with clear event rules.
3. The advantage an SI gap gives is quantified, so "comparable kit" has a number.
4. The rules stop both sandbagging (hiding a fast car in a low class) and bullying (a fast car farming slow rivals).

---

### 4.1 The Street Index formula

SI runs from 100 to 999.

**SI = 100 + round(899 × S)**, where

**S = 0.22 × Speed + 0.26 × Acceleration + 0.24 × Grip + 0.12 × Braking + 0.16 × Handling**, each bar divided by 10 (Gate 3.4).

| Weight | Bar | Reason |
| --- | --- | --- |
| 0.26 | Acceleration | Duels are won out of traffic gaps and on corner exits |
| 0.24 | Grip | Night Ring sweepers and the mountain road |
| 0.22 | Speed | Long expressway straights |
| 0.16 | Handling | Lane changes through traffic |
| 0.12 | Braking | Matters on the mountain more than the Ring |

Toughness is **not** in SI (D-R11). It decides how long a car lasts, not how fast it is, and it shows separately on the spec card.

**Worked:** the Mizuchi Kaname stock (bars 3.7 / 4.2 / 2.1 / 4.2 / 6.0) gives **SI 448 (Class C)**. After the six parts in Gate 3.5 (bars 4.9 / 6.5 / 5.5 / 8.1 / 6.7), **SI 651 (Class A)**. *(Gate 45: the full parts model gives 677, still Class A; see Gate 26.6.)*

**Live SI.** Damage and worn tyres lower the bars, so the spec card shows both: "SI 634 (rated 651)". Events check the **rated** SI (undamaged, fresh tyres) so a player can't sneak into a lower class by racing a wrecked car (anti-sandbagging).

### 4.2 Classes

| Class | SI band | Typical cars, stock | Speed feel | Player tier where it lives |
| --- | --- | --- | --- | --- |
| **D** | 100 to 399 | Kei cars, vans, old hatches, work trucks | Up to about 170 km/h | Tier 1 |
| **C** | 400 to 499 | Light coupés, hot hatches, base muscle | 190 to 220 km/h | Tier 1 to 2 |
| **B** | 500 to 599 | Sport coupés, mid muscle, tuned hatches | 220 to 250 km/h | Tier 2 to 3 |
| **A** | 600 to 699 | Turbo tuners, big muscle, entry exotics | 250 to 285 km/h | Tier 3 to 4 |
| **S** | 700 to 799 | Flagship tuners, supercars, built muscle | 285 to 320 km/h | Tier 4 to 5 |
| **X** | 800 to 899 | Hypercars, full builds of flagship tuners | 320 to 350 km/h | Tier 5 to Legend |
| **L** | 900 to 999 | Legends, one-offs, the boss cars, maximal builds | 340 km/h and over | Legend |

**Ceilings.** Every car has a **max SI**, the highest any legal combination of its parts can reach (computed in Gate 44). A kei car's ceiling is about 640, so it can be a giant-killer in B and A but never in S. A flagship tuner can climb from S to L. The roster will show both stock SI and max SI.

### 4.3 What an SI gap is worth

Design target at equal driving skill, on a 5 km Night Ring reference run with medium traffic. Gate 96 tunes the real numbers.

| SI gap | Time advantage | Expected win rate, equal skill | Meaning |
| --- | --- | --- | --- |
| 0 to 10 | 0 to 0.8 s | 50 to 55% | Coin toss; pure skill |
| 11 to 25 | 0.8 to 2 s | 55 to 65% | **Comparable kit.** A better driver wins most of the time. |
| 26 to 50 | 2 to 4.5 s | 65 to 80% | Clear advantage; skill can still overturn it |
| 51 to 100 | 4.5 to 10 s | 80 to 95% | Only a far better driver, using traffic, wins |
| Over 100 | Over 10 s | Over 95% | Gear decides. "You can't walk in and win." |

**The skill test (RP-3):** within 25 SI, a top-decile player beats a median player more than 80% of the time. Skill is worth more than up to about 2 s per 5 km.

### 4.4 Event and challenge rules

| Rule | Value | Why |
| --- | --- | --- |
| **Class events** | Entry by rated SI band. "Class B" means rated SI 500 to 599. | Gear gates entry |
| **Open duels** | Any flash on the Night Ring between any two cars | The street has no rules |
| **Not worth my time** | Checked after the tier check in Gate 8.2 (D-R36). A named rival refuses a flash from a car more than 60 SI below theirs ("Come back when that thing's a car.") | Stops pointless losses; tells the player to build |
| **Bully tax** | Beating a car more than 75 SI below you pays 25% of normal, earns no Rep, and costs Rep if done three nights running | Stops farming the bottom |
| **Giant-killer bonus** | Beating a car 40 or more SI above you pays +50% and +100% Rep | Rewards skill and nerve |
| **Pink-slip balance** | A rival only accepts slips within ±50 SI unless you offer something extra (cash, a second car) | Keeps slips fair enough to be worth the risk |
| **Sandbagging** | Rated SI uses undamaged parts and fresh tyres; removed parts must stay off for 24 game hours before a lower class accepts the car | Stops downgrade-and-dominate |

### 4.5 Display

- Spec card: big SI number, class letter in its colour (D grey, C green, B blue, A purple, S gold, X red, L black on chrome), live SI in brackets when damaged, max SI as a thin line on the SI bar.
- Garage: every part shows the SI change before buying (SC-5), e.g. "SI 448 → 471 (C)".
- At a pull-off, a rival's SI is only known if you've raced or studied them. Otherwise you see a class guess from the car's look and sound ("probably B, sounds built"). Found, not marked, applies to rivals' numbers too.

### 4.6 Decisions

| ID | Decision |
| --- | --- |
| D-R11 | Toughness is not in SI; it shows separately |
| D-R12 | Seven classes, D to L, at 100-point bands above 400 |
| D-R13 | Comparable kit means within 25 SI |
| D-R14 | Rivals' SI is hidden until learned |

---

### 4.7 Critic pass

| # | Issue | Size | Fix |
| --- | --- | --- | --- |
| C-1 | Live SI dropping with damage would let players enter lower classes with a wrecked fast car. | **Large** | Fixed: events check rated SI (4.1, 4.4). |
| C-2 | A kei car with a full build could be pushed into S and win on paper. | **Medium** | Fixed: max SI ceilings per car (4.2). |
| C-3 | "Gear decides who can compete" was not enforced on the open street, only in events. | **Medium** | Fixed: "Not worth my time" and the bully tax (4.4). |
| C-4 | Showing rivals' exact SI breaks "found, not marked". | **Medium** | Fixed: SI hidden until learned (4.5, D-R14). |
| C-5 | The time-advantage table is a target, not a measurement. | Small | Ledger L-11: Gate 96 measures. |
| C-6 | Class D is a very wide band (100 to 399). | Small | Ledger L-12: few cars sit below 250, review at Gate 24. |

**Verdict:** PASS after fixes C-1 to C-4.

Progress: 4 of 100 | Ledger: 12 small issues | Next: Gate 5 The Nerve system in full.
