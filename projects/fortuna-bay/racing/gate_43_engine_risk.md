# Fortuna Bay Street Racing: Road to 100
## Gate 43: Engine risk and failures

*Status: PASSED by self-critic. Draft 1, 7 December 2026.*

**Goal.** The fixed rule's second half: boost needs fuel and internals, and the warning line ("Boost without fuel and forged insides is a rental. The engine is the deposit.", Gate 29) has to be true. This gate gives every forward reference to Gate 43 its numbers: stress above strength (Gate 27), knock and detonation (Gate 29), clutch and gearbox (Gate 31, L-64), anti-lag (Gate 28), cooling, condition grades (Gate 7) and the failure factors of tiers, brands and layouts (Gates 26 and 39).

**Pass criteria.**
1. One model, computed (`tools/risk.py`), shows a stock car as Safe, a properly supported build as Safe, and boost without support as a rental.
2. RP-4 holds: **no failure without a tell.** The garage shows the risk before you race, and the car warns you before it breaks.
3. A failure costs something real (RP-7) without wiping out a player's whole run.
4. Skill matters: the driver can sometimes save the engine, at a price in the race.

### 43.1 Two ways a part dies

| Way | How it works | Inputs |
| --- | --- | --- |
| **Wear** | Every part loses condition each night (Gate 7.3; one night is about 100 km at race pace, about 10 minutes at full throttle). At condition 0 it fails for certain | Gate 7 wear rates, multiplied by stress (43.2) |
| **Chance** | Each system has a small chance per night of failing on its own | Base 0.15% per system per night × condition grade × tier × brand × layout × over-limit factors (43.3) |

### 43.2 Engine stress (wear multipliers)

| Condition | Engine wear multiplier | Source |
| --- | --- | --- |
| Torque at or under strength | ×1 | Gate 27.3 |
| Torque over strength | ×5 × (1 + 5 × the share over). 6% over is ×6.5; 42% over is ×15.5 | Gate 7 ("boost over support ×5") and Gate 27 |
| Knock warning zone (margin 10 to 24) | ×2 | Gate 29 |
| Power over cooling capacity (1.15 × stock hp × the cooling part) | ×1.5; rotaries count as 10% over before any tuning (L-55) | Gate 27 |
| Anti-lag fitted | Turbo wear ×1.5 | Gate 28 |
| Holding the limiter for more than 3 seconds | ×2 while held | Gate 7 |

### 43.3 Failure chance

**Per system per night = 0.15% × grade (Good 1, Worn 1.2, Tired 1.5, Scrap 3) × tier (Race 1.2, Pro 1.5, Prototype 2.5) × brand (0.80 to 1.20) × layout (Gate 39) × (1 + 10 × the share over its limit).**

- **Systems:** engine, induction, cooling, clutch, gearbox and differential, electronics. Brakes fail through fade (Gate 33), not chance.
- **Detonation** (knock margin under 10, Gate 29) adds a chance on top: up to 150% "per night" at a margin of 0, which works out to about 78% that the engine lets go before the night is done. That's the rental.
- **Clutch over capacity** (Gate 31): wear ×4, as Gate 31 already says.
- **Gearbox over capacity** (closes L-64): each full-throttle shift costs 0.5 condition × (1 + 10 × the share over). The gearbox loses one gear at condition 20 and fails at 0.
- **Nitrous**: each shot adds Gate 29's −10 knock margin while it flows, so it's covered by detonation. A backfire (an intake failure) has a chance of 1 in 200 per shot without a Sport fuel system.

### 43.4 Worked example: the Kaname's boost story

Every row is computed by `python3 -I tools/risk.py`.

| Kaname build | hp | Nm | Strength use | Knock margin | Engine wear per night | Nights from Mint to Tired | Nights to a worn-out failure | Engine failure per night | Any failure per night | Garage band |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Stock | 160 | 162 | 77% | 71 | 1.0 | 56 | 100 | 0.1% | 0.9% | Safe |
| Sport turbo kit only (Gate 26 step 1) | 266 | 300 | 142% | 18 | 46.8 | 1 | 2 | 1.2% | 1.9% | Rental |
| + Sport fuel system and intercooler | 266 | 300 | 142% | 43 | 23.4 | 2 | 4 | 1.2% | 1.9% | High |
| + Sport internals and cooling | 266 | 300 | 106% | 43 | 9.6 | 6 | 10 | 0.3% | 1.1% | High |
| + Race internals instead | 266 | 300 | 84% | 43 | 1.5 | 37 | 66 | 0.2% | 1.0% | Safe |
| Race turbo kit on Sport supports, 98 fuel | 320 | 364 | 128% | -1 | 18.0 | 3 | 5 | 77.9% | 78.0% | Rental |

What this shows:
- **Stock is Safe**: about 1 failure in 110 nights across all systems, and 100 nights of wear before the engine is gone.
- **The turbo kit on its own is a rental.** The engine is worn out in 2 nights. That's the warning line, in numbers.
- **The fuel system and intercooler** fix the knock but not the torque. It's still High: the engine lasts about 4 nights.
- **Sport internals** bring it to 6% over strength. That's still High: 10 nights.
- **Race internals** make it Safe at 266 hp. The full, honest build costs internals, fuel and cooling as well as the turbo, and that's the design (Gate 28 C-1).
- **A Race turbo kit on Sport supports** detonates. It's a 78% chance of losing the engine in one night.

### 43.5 Tells and the save

Every failure is announced before it happens (RP-4).

| What fails | Tell (3 seconds before) | The save |
| --- | --- | --- |
| Engine (bottom end) | Knock you can hear, the oil light, a change in the note | **Lift.** Ease off full throttle within the tell and the failure becomes limp mode instead |
| Head gasket, overheating | The temperature needle climbs, then steam | Lift and keep the revs under 4,000 for 20 seconds |
| Turbo | A siren whine, then blue smoke | Lift. Without that, you lose boost and the turbo is gone |
| Clutch | The revs flare without speed | Shift short and gently |
| Gearbox | A grind on the shift | Skip the gear (on a sequential box, the next shift is automatic) |
| Electronics | The dash flickers | No save. The car limps at 4,000 rpm until the ECU resets in 30 seconds |

- **Limp mode**: 50% power for the rest of the race. *For an electric car (Gate 99, D-R381, closes L-79): limp is battery-heat limp, 50% power until the pack cools, which takes 60 s under 50% throttle; there's no knock, and the tell is the dash's battery temperature and a falling whine.* In a duel, that's usually a lost duel, but **the engine survives**. Its repair is 15% of the engine's value instead of a 45% rebuild (Gate 7), and the car's history doesn't record an engine failure.
- **The save is a Nerve decision** (Gate 5). Lift and probably lose the duel, keep your engine and your car's value. Hold it, and maybe win, or lose the engine and the duel, and on a pink slip (Gate 69) the car as well. Rivals face the same choice and the AI decides by its temperament (Gate 87).
- The garage shows the **risk band** (Safe, Low, High, Rental) for each system before you leave. The dyno shows the strength line and the knock zone (Gates 27, 29). Nothing is ever hidden (RP-4, SC-5).

### 43.6 Consequences

| Failure | Car | Repair (Gate 7) | History (Gate 21) |
| --- | --- | --- | --- |
| Engine | Disabled; you lose the duel; towed (Gate 7.6) | Rebuild 45% of engine value, or a swap (Gate 30) | −15% (engine failure) |
| Engine saved (limp mode) | Limps, 50% power | 15% of engine value | None |
| Turbo | NA power minus 10%, smoke | 50% of the turbo's price | None |
| Clutch | Limps in neutral to the shoulder (Gate 31) | Clutch price + fitting | None |
| Gearbox | One gear lost, then the box | 50% of the gearbox's price | None |
| Cooling | Limp mode until it cools for 2 minutes; then engine wear ×3 if pushed | 30% of the cooling part's price | None |

### 43.7 Decisions

| ID | Decision |
| --- | --- |
| D-R144 | Failure model: wear to condition 0 (Gate 7 rates × stress, 43.2) plus chance per system per night (0.15% × grade × tier × brand × layout × over-limit), plus detonation (43.3). Computed by tools/risk.py |
| D-R145 | Over-strength engine wear is ×5 × (1 + 5 × share over). Gearbox over-capacity stress is 0.5 condition per full-throttle shift × (1 + 10 × share over). Closes L-64 |
| D-R146 | Every failure has a 3-second tell, and engine, turbo and cooling failures can be saved by lifting, which gives limp mode, a 15% repair and no history mark |
| D-R147 | Garage risk bands: Safe, Low, High, Rental. Each is the worse of the chance band (<1%, <5%, <25%, more) and the wear band (more than 60 nights, more than 20, more than 3, 3 or fewer) |

### 43.8 Idea man

No pitch this gate. RI-045 (the word on a brand) was declined in session 7, and the critics asked that it wait for this gate. The idea man passes rather than re-pitch it: with every number shown in the garage (D-R147), the gate already does the job.

### 43.9 Critic pass

| # | Issue | Size | Fix |
| --- | --- | --- | --- |
| C-1 | A random failure in a pink-slip race loses a car with nothing the player could do: unfair (RP-4). | **Large** | Fixed: every failure has a 3-second tell, and the three big ones can be saved by lifting (43.5). The risk band shows before you race. The chance on a stock Good car is under 1% a night |
| C-2 | The first draft showed a stock car as "Low" risk (1.2% a night across six systems), which would scare players off stock cars. | **Medium** | Fixed: the base chance is now 0.15% per system, so stock is Safe |
| C-3 | The first draft's bands used only the chance per night, so the turbo-only Kaname showed "Low" while wearing out its engine in 2 nights. | **Medium** | Fixed: the band is the worse of chance and wear (D-R147) |
| C-4 | Rotaries "run hot" (L-55) is only a 10% cooling handicap, not checked against the simulation. | Small | Stays in L-55 for Gate 96 |
| C-5 | Limp mode's 50% power for an electric car is not defined (no knock, battery heat instead). | Small | Ledger L-79: EV heat failure (Gate 35) uses the same tells and save |

**Verdict:** PASS after fixes C-1, C-2 and C-3. L-64 is closed.

Progress: 43 of 100 | Ledger: 79 small issues (16 closed) | Next: Gate 44 Build ceilings, max SI and trims.
