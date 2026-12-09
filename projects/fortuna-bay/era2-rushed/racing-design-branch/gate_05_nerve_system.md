# Fortuna Bay Street Racing: Road to 100
## Gate 5: The Nerve system in full

*Status: PASSED by self-critic. Draft 1, 7 December 2026.*

**Goal.** Design the duel's heart: the Nerve bar, every input that drains it, the earned comeback, how duels end and how every rival cracks in their own way. Easy to learn, deep to master, no rubber band.

**Pass criteria.**
1. Every Nerve input has a value and a trigger the game can measure.
2. The fixed rule holds: near misses, drafting, leading and clean lines drain the rival; scrapes, wall hits and falling behind drain yours.
3. The comeback is an earned mechanic that the leader can see and answer, and it never changes car physics.
4. Every rival has a Nerve profile and one of a set of crack types, each with a tell and an answer.
5. A beginner can win by "go fast, stay ahead, don't crash". A master has at least five more levers.
6. Duel lengths meet EX-1 and swings meet EX-2.

---

### 5.1 The bars

- Each racer has a **Nerve bar**. The player's maximum is always **1,000**. It never grows with gear or level (D-R15): Nerve is skill, gear is SI.
- Rivals' maximum Nerve ranges from 700 (Tier 1 loudmouth) to 1,800 (the Last Toll). Their profile also sets resistances (5.5).
- **Nerve does not regenerate during a duel.** Every point lost is gone. The only way back is to drain the rival faster (D-R16).
- The HUD shows two bars at the top of the screen, yours on the left, the rival's on the right, with no numbers by default. A "Purist" option hides both bars; you read the duel from sound, mirrors and the rival's driving.

### 5.2 Drains you inflict on the rival

| Input | Trigger (measured) | Rival loses | Notes |
| --- | --- | --- | --- |
| **Leading** | You are ahead along the road | Per second, by gap: 0 to 10 m: 0; 10 to 50 m: 6; 50 to 150 m: 12; 150 to 300 m: 20; over 300 m: 32 | The main drain. Bigger gap, faster drain. |
| **Overtake** | You pass the rival (lead changes) | 60 | Lead changes are the big swing moments |
| **Near miss** | You pass a traffic car within 0.6 m lateral at 40 km/h or more relative speed, without contact | 20 | Only counts if the rival is within 150 m (they have to see it) |
| **Thread** | Two near misses within 1.5 s, or a pass between two traffic cars with under 0.5 m each side | 45 (instead of 2 × 20) | The signature move |
| **Draft** | You are in the rival's wake: 3 to 30 m behind, within 1.2 m lateral | 5 per second, scaled by their car's wake strength (Gate 3 F) | Also builds Pressure (5.4) |
| **Clean streak** | Each 6 s without contact, without lifting under 85% throttle except to brake into a bend, and without steering corrections over 25° | 15 | Rewards a smooth, committed line. Resets on any contact. |
| **Shadow** | Holding within 0 to 10 m side by side for 4 s or more through traffic | 10 per second to whichever car has less Nerve left | Side-by-side tests both nerves; the weaker one breaks first |

*Notes added at Gate 96: the Leading bands are read as time gaps at 144 km/h (0.25, 1.25, 3.75, 7.5 s), which equal these metres at that speed (D-R362). When both racers are Tier 4 or above, Leading drains ×0.6 (D-R363). On a pad, the clean streak allows 75% throttle and 35° corrections (D-R366).*

### 5.3 Drains you suffer

| Input | Trigger | You lose | Notes |
| --- | --- | --- | --- |
| **Falling behind** | The rival leads | The leading table in 5.2, against you | Symmetric with Leading |
| **Being overtaken** | The rival passes you | 60 | Symmetric with Overtake |
| **Scrape** | Contact with traffic or a barrier under 20 km/h of speed lost | 40 + 2 per km/h lost | Damage applies too (Gate 7) |
| **Wall hit** | Barrier contact losing 20 km/h or more | 150 + 4 per km/h lost, max 400 | |
| **Traffic hit** | Contact with a traffic vehicle losing 20 km/h or more | 120 + 4 per km/h lost, max 400 | |
| **Crash** | Speed falls below 30% of the speed before the impact, or the car spins 120° or more | 400, and you must recover | Usually decides the duel |
| **Ram (attacker)** | You hit the rival from behind or the side | 150 | Ramming is costly and ugly. The scene remembers (Gate 87). |
| **Rammed (victim)** | The rival hits you | 50 | The victim loses less |
| **Lift in the open** | Lifting under 50% throttle for 1 s or more on a straight with no traffic within 60 m ahead | 10 per second | Hesitation costs. Braking for a real gap doesn't. |
| **Wrong way** | Driving against traffic flow on a carriageway | 20 per second | Allowed, but terrifying |
| **The long haul** | After 4 min (Tiers 1 to 3) or 6 min (Tiers 4 and up) | Both lose 4 per second, plus 1 per second for each further 30 s | Guarantees an end |

### 5.4 The comeback: Pressure

Pressure is the earned comeback. It belongs only to the trailing car. It never changes speed, grip or power (no rubber band).

**Building it (trailing car only):**

| Action while trailing | Pressure gained |
| --- | --- |
| In the leader's draft | 8 per second |
| Near miss | 10 |
| Thread | 20 |
| Passing traffic the leader had to brake for | 25 |
| Staying within 60 m of the leader | 2 per second |

**When Pressure reaches 100, it lands.** For 8 seconds every Nerve drain the trailing car inflicts on the leader is **×1.6**, and the leader's own Lift and Scrape penalties are ×1.5. Pressure then empties.

**What the leader sees.** The moment Pressure passes 50, the trailing car's headlights start pulsing high beams in the leader's mirrors, the rival bar's edge glows, and the trailing engine note gets louder in the mix. At 100, the trailing car flashes three times. The player always knows Pressure is coming and when it lands.

**How the leader answers it.**

| Counter | Effect |
| --- | --- |
| Break the draft (move more than 1.5 m laterally for 1 s) | Pressure −15 per second while broken |
| Pull out of reach (gap over 60 m) | Pressure −10 per second |
| Put traffic between you (a traffic car between the two racers) | Pressure stops building |
| Block (move into the trailer's line within 1 s of them committing to a pass) | Pressure −30, but if the block causes contact the leader takes Ram (attacker) |
| Leading clean (a Clean streak while Pressure is landed) | The landed window shortens by 2 s per streak |

**Why this is not a rubber band.** Pressure only comes from what the trailing driver does, it only multiplies Nerve drain (never physics), it builds in the open, and every source has a counter. A leader who drives well and keeps a big gap never faces landed Pressure.

### 5.5 Rival Nerve profiles

Every named rival has a profile. It is learned by racing them, watching them or hearing about them; it is never shown as a stat sheet. The player's racer notebook fills in as they learn (Gate 76).

| Field | Range | Example |
| --- | --- | --- |
| Max Nerve | 700 to 1,800 | 950 |
| Traffic nerve (multiplier on near misses and threads against them) | 0.5 (iron) to 1.6 (jumpy) | 1.3 |
| Draft dislike (multiplier on Draft and Pressure drains) | 0.6 to 1.6 | 0.8 |
| Lead hunger (multiplier on Leading drains they suffer) | 0.6 to 1.5 | 1.4 |
| Contact fear (multiplier on Scrape and Rammed drains they suffer) | 0.5 to 1.8 | 0.7 |
| Aggression | 1 to 10 | 7 (blocks and rams more often) |
| Skill | 1 to 10 | Racing line, traffic reading and mistake rate |
| Crack type | One of eight (5.6) | Bolt |
| Bark set | Lines per situation (Gate 87) | — |

**AI honesty rule.** A rival's car always has exactly its listed build. Skill changes how the AI drives (lines, braking points, traffic reading, mistake rate), never what the car can do. A Tier 1 rival's mistakes are real mistakes the player can see.

### 5.6 Crack types

When a rival's Nerve hits zero, they crack in their own way. Each crack has a tell (which shows as Nerve falls below 25%) and an answer.

| # | Crack | What happens at zero | The tell under 25% | The answer | Who uses it |
| --- | --- | --- | --- | --- | --- |
| 1 | **Fold** | Lifts, hazards on, pulls onto the shoulder. Clean loss. | Late braking, lane twitching | None needed | Most Tier 1 and 2 |
| 2 | **Bolt** | Panics and floors it for 6 s, taking wild gaps. If they pass you in that time, they get a one-time 150 Nerve "second wind". If not, they fold. | High beams flashing wildly, the engine held on the limiter | Hold the lead and block once | Hotheads, young racers |
| 3 | **Ram** | Tries to hit you for 5 s. If they connect, you take Rammed and damage; they lose anyway. | Drifting toward your lane, matching your speed | Put traffic between you, or out-brake them | Satirical low crews, sore losers |
| 4 | **Freeze** | Stops attacking, sits in one lane at a steady speed, and loses after 4 s | Stops changing lanes | Pass cleanly | Nervous Strays |
| 5 | **Bluff** | Hazards on as if folding, then re-attacks with 200 Nerve back. Once per duel. | No tyre squeal or brake lights when the hazards come on | Don't lift when they "fold"; keep driving the line | Top crews, Kuro-Kai |
| 6 | **Last Stand** | Enters a 10 s last stand at zero. If they retake the lead in that time, they are back at 150 Nerve; if not, they lose. | Pulls alongside and holds Shadow | Stay ahead for 10 s; Thread to deny them | Crew leaders, prideful veterans |
| 7 | **Ghost** | Lights go off, then they take the next exit. You never see them leave. | The rival's engine note drops out of the mix | None. Respect. | The Kuro-Kai pass crews, the Last Toll |
| 8 | **Spite** | Folds, then calls their crew. The next time you stop at a pull-off, their crew is waiting to challenge you in a row (Gate 68). | Phone light in their cabin | Win the row, or avoid that pull-off tonight | Crews with something to prove |

### 5.7 How a duel ends

| End | Condition | Result |
| --- | --- | --- |
| **Crack** | A racer's Nerve reaches zero and their crack resolves | The other wins |
| **Wreck** | A racer's car is disabled (Gate 7) | The other wins, Nerve aside |
| **Bail** | A racer takes an exit or stops | Counts as a loss for the one who bails (Rep penalty) |
| **Cops** | Both cars stopped by police (Gate 72) | No result; stakes held over |
| **Double crack** | Both reach zero within 1 s | Whoever is ahead on the road wins |

*Note from Gate 75 (D-R275): Phase 5's formats change some of these rules in stated places (neighbours, touge Pressure, drift Nerve, memorial lifts, dark-race contact, long haul, police stops). The full list is in Gate 75.3.*

### 5.8 Example duel (Tier 2, Night Ring, about 85 s)

| Time | Event | Player Nerve | Rival Nerve (max 900, traffic nerve 1.3) |
| --- | --- | --- | --- |
| 0 s | Flash, pull alongside, three hazard blinks, go | 1,000 | 900 |
| 0 to 12 s | Side by side (Shadow, rival had less Nerve) | 1,000 | 780 |
| 14 s | Rival threads a gap and leads by 40 m | 1,000 | 780 |
| 14 to 30 s | Rival leads at 10 to 50 m | 904 | 780 |
| 30 to 38 s | Player drafts (−40); 2 near misses (2 × 20 × 1.3 = −52); Pressure builds to 100 | 856 | 688 |
| 38 s | Overtake (−60); Pressure lands | 856 | 628 |
| 38 to 46 s | Player leads 50 to 150 m at ×1.6 (−154), one Clean streak (−24) | 856 | 450 |
| 46 to 52 s | Lead holds (−72); player scrapes a truck (−52) | 804 | 378 |
| 52 to 75 s | Player holds 50 to 150 m lead (−276), one Thread (45 × 1.3 = −58) | 804 | 44 |
| 75 s | Under 25%: rival's high beams flash wildly (Bolt tell) | 804 | 44 |
| 79 s | Nerve zero. Rival bolts for 6 s, fails to pass, folds onto the shoulder at 85 s | 804 | 0 |

This shows two lead changes and a Pressure swing, within EX-1 and close to EX-2 (three swings in a closer duel).

### 5.9 Easy to learn, deep to master

| Level | What the player does |
| --- | --- |
| Minute one | Get ahead, stay ahead, don't hit anything. The bars move the right way on their own. |
| Hour ten | Draft on purpose, chase near misses, avoid lifting, learn that ramming backfires. |
| Hour fifty | Time Pressure to land on a long straight; break a leader's draft at the right moment; read crack tells; choose lanes by traffic density. |
| Mastery | Know each rival's multipliers; pick the night and route that suits their weakness (jumpy rivals in heavy traffic); bait a Bluff; deny a Last Stand with a Thread; win against 25 SI more. |

### 5.10 Decisions

| ID | Decision |
| --- | --- |
| D-R15 | The player's Nerve is always 1,000; nothing raises it |
| D-R16 | Nerve never regenerates during a duel |
| D-R17 | The comeback is Pressure: built only by the trailing car, multiplies Nerve drain only, visible from 50, with five counters |
| D-R18 | Eight crack types; each rival has one |
| D-R19 | A "Purist" HUD option hides the bars |

---

### 5.11 Critic pass

| # | Issue | Size | Fix |
| --- | --- | --- | --- |
| C-1 | The first draft let Nerve regenerate while leading. That rewards the leader twice and makes comebacks near impossible. | **Large** | Fixed: no regeneration (D-R16). |
| C-2 | The Bolt crack's "second wind" looked like a hidden rubber band. | **Medium** | Fixed: it is shown by a tell, only triggers if the rival actually passes you, and is once per duel. |
| C-3 | Near misses could be farmed with the rival far away. | **Medium** | Fixed: they only count with the rival within 150 m. |
| C-4 | No end condition for two equal racers circling forever. | **Medium** | Fixed: the long haul drain (5.3). |
| C-5 | The Bluff crack could feel like cheating. | **Medium** | Fixed: a clear tell (no squeal or brake lights) and once per duel, top crews only. |
| C-6 | "Clean streak" thresholds (85% throttle, 25° steering) may feel strict on pads. | Small | Ledger L-13: tune at Gate 96 per input device. |
| C-7 | Pressure numbers for touge need their own version. | Small | Ledger L-14: Gate 64. |

**Verdict:** PASS after fixes C-1 to C-5.

Progress: 5 of 100 | Ledger: 14 small issues | Next: Gate 6 Controls and the driving feel.
