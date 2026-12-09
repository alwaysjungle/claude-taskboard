# Fortuna Bay Street Racing: Road to 100
## Gate 48: Tuning settings

*Status: PASSED by self-critic. Draft 1, 7 December 2026.*

**Goal.** The settings that parts unlock: gearing (RI-040), ride height, damping, bars and balance (Gate 32), alignment, tyre pressure, brake bias, aero angle, differential and boost (RI-037, Gate 35). Each setting is a trade-off between venues, never a free gain. This gate also defines "ride" (L-73).

**Pass criteria.**
1. Every setting moves a real physics input (SC-1). No setting adds performance everywhere at once.
2. Settings come from parts: stock cars have few, and better parts unlock more (Gates 31, 32, 35).
3. No sandbagging: SI and class are always judged at the highest-SI setting (RI-037, RI-040, Gate 44).
4. Tuning is optional depth. Every car has a balanced default that's never a bad choice (RP-2).

### 48.1 The settings

| Setting | Unlocked by | Range | Moves (carcalc input) | The trade-off |
| --- | --- | --- | --- | --- |
| **Gearing preset** (RI-040) | Any car (one-speed EVs exempt) | Ring (long), Balanced, Mountain (short), Drag (shortest) | Final drive: top speed against acceleration | Ring wins straights and loses hairpins. 20 game minutes to change, in a garage |
| **Fine gearing** | Race gearbox (Gate 31) | Each ratio ±10% | Per-gear acceleration | Gaps between gears drop you off the boost (Lag) |
| **Ride height** | Sport coilovers (Gate 32) | 0 to −50 mm in 10 mm steps | Centre of gravity (−0.004 per 10 mm) against the off-road rating | Below off-road 1, the car bottoms on rough roads (Gate 32) |
| **Damping** | Race coilovers | Soft, Medium, Stiff | Yaw response against **ride** (48.2) | Stiff is sharp on smooth roads and skips on rough ones |
| **Bar balance** | Sport anti-roll bars | 5 steps from understeer to oversteer | Handling balance (hadj ±0.2) | Oversteer is quicker in the hands of a good driver, and the Snap trait appears at the last step |
| **Alignment** (camber and toe) | Race suspension | Road, Fast road, Track | Peak grip (+1.5%, +3%) against tyre wear (×1.2, ×1.5) | Track alignment eats a tyre set in half the nights (Gate 36) |
| **Tyre pressure** | Any car | −2 to +2 steps | Grip against heat build-up (Gate 36.3) | Low pressure grips more and overheats sooner |
| **Brake bias** | Race brakes | 55 to 70% front | Stopping distance against stability under braking | Too far rear spins the car on the mountain descent |
| **Aero angle** | Race aero | 3 steps | Downforce (ClA) against drag (CdA) | High wing for the mountain, low for the Ring |
| **Differential** | Race LSD (Gate 31) | Lock 20 to 80% | Traction against turn-in | High lock pushes wide on entry |
| **Boost** (RI-037) | A turbo and a Sport ECU | Low, Street, Scramble | On the cockpit controls (Gate 35), not in the garage | Scramble: +20% boost, stress ×3 |
| **ECU maps** | Race ECU (Gate 35: two switchable maps) | Each of the two maps is set to Economy, Street or Attack, and the cockpit switches between them (Gate 35.4) | Power and timing against knock margin | Attack: +4% hp, knock margin −6. SI is judged at the higher map |

### 48.2 Ride (closes L-73)

**Ride** is how well a car keeps its grip on rough roads: cobbles, the broken far side of the mountain road, harbour and rail crossings (Gate 32, L-65). It's shown on the spec card as a number from −3 to +3, next to the off-road rating.

| Input | Ride |
| --- | --- |
| Stock suspension | 0 |
| Damping: Soft, Medium, Stiff | +1, 0, −1 |
| Ride height below −30 mm | −1 |
| Mukade Suspension (Gate 39) | −1 |
| Rennzeit Fahrwerk (Gate 39) | +1 |

**Effect:** on a rough surface, grip changes by **3% per ride point** (−3 is 9% less grip on cobbles). On smooth roads, ride does nothing. This is what makes RI-041 (pick the road) work: the leader can choose a rough road that hurts the follower's stiff, low car.

### 48.3 Setups

- **Three saved setups per car**, named by the player (the defaults are "Ring", "Mountain" and "Drag"). Each saves every setting in 48.1.
- **Changing setups** takes 1 game minute in a garage or at a store bay, plus 20 minutes if the gearing changes (RI-040). Nothing changes at a pull-off, except tyre pressure and the cockpit controls.
- **Rivals read your setup** the way they read your gearing (RI-040's tell): a high wing, a low stance or a short-geared engine note.
- **The balanced default** is set per car so that it scores within 1% of its best setup on the reference run (Gate 96 checks this, L-85).

### 48.4 Worked example: the Kaname, Race suspension

| Setup | Ride height | Damping | Bars | Aero | Gearing | What changes |
| --- | --- | --- | --- | --- | --- | --- |
| Ring | −20 mm | Medium | Neutral | Low | Ring | Highest top speed; ride 0 |
| Mountain | −30 mm | Stiff | 1 step oversteer | High | Mountain | Quickest through hairpins; ride −1, so the broken far side costs 3% grip |
| Drag | −10 mm | Soft | Neutral | Low | Drag | Best launch; Soft keeps weight on the rear |

SI is judged at whichever setup scores highest (Gate 44), so a player can't enter a lower class by running the Drag setup.

### 48.5 Decisions

| ID | Decision |
| --- | --- |
| D-R162 | The settings table (48.1): each is unlocked by a part, moves a carcalc input and has a stated trade-off |
| D-R163 | Ride: −3 to +3, from damping, ride height and brand. 3% grip per point on rough surfaces only. Closes L-73 |
| D-R164 | Three saved setups per car. 1 game minute to change in a garage (plus 20 for gearing). Only tyre pressure and cockpit controls change at a pull-off. SI is judged at the best setup |

### 48.6 Idea man

| ID | Idea | Loop change |
| --- | --- | --- |
| RI-052 | **Setup sheets.** After you beat a rival, you can ask to see their setup sheet (a sign of respect on the street). Their settings for their home road are copied to your notebook, so you can try them on your own car. Bosses never show theirs. | Beating a rival gives you knowledge you can use on their road, so the rival ladder teaches tuning one step at a time. |

**Session 9 result: declined** (see racing_ideas.md, session 9).

### 48.7 Critic pass

| # | Issue | Size | Fix |
| --- | --- | --- | --- |
| C-1 | If any setting were better everywhere, it would become a mandatory chore (RP-9). | **Medium** | Fixed: every setting has a venue trade-off (48.1), and the default is within 1% of the best (48.3) |
| C-2 | Changing setups at a pull-off would let a player sandbag by switching after the class check. | **Medium** | Fixed: only tyre pressure and cockpit controls change at a pull-off, and SI is judged at the best setup |
| C-3 | "Within 1% of the best setup" needs the simulation. | Small | Ledger L-85 (Gate 96) |

**Verdict:** PASS after fixes C-1 and C-2. L-73 is closed.

Progress: 48 of 100 | Ledger: 85 small issues (24 closed) | Next: Gate 49 The dyno.
