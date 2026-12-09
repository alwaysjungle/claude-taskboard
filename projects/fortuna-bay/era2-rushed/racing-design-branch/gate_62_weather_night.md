# Fortuna Bay Street Racing: Road to 100
## Gate 62: Weather and night

*Status: PASSED by self-critic. Draft 1, 7 December 2026.*

**Goal.** Rain, fog and the dark change how a race goes, and they're readable in advance, so they're a choice and never a dice roll. Earlier gates depend on this: tyre wet factors (Gate 36), AWD and drift conversions in the rain (Gate 31), headlights and running dark (Gate 54), the tyre decision at the start of the night (Gate 36.3), and the Reserve's fog (map canon MA-17).

**Read before writing:** Gate 1 (A-05 the clock, RP-4, RP-9), Gate 31, Gate 36 (wet factors, changing tyres takes 1 game minute in a garage), Gate 54 (sight distances), Gate 61 (traffic density), the briefing (MA-17, the Reserve's fog; MI-071, the Arroyo floods in rain).

**Pass criteria.**
1. Every weather state changes real physics numbers through existing inputs (grip, sight, traffic).
2. Weather is readable before a race and never changes during a duel without warning (RP-4).
3. Adapting to weather never needs a chore (RP-9).

### 62.1 Weather states

Assumption A-11: Era 2's weather system supplies these states. Racing only reads them.

| State | How often (working) | Grip | Sight on unlit roads | Traffic | Other |
| --- | --- | --- | --- | --- | --- |
| **Dry** | 60% of nights | Tyre dry grip | Gate 54 values | Gate 61 | — |
| **Damp** | 15% | ×(1 + (wet factor − 1) × 0.4) | ×0.9 | ×0.95 | Puddles in dips |
| **Rain** | 15% | × the tyre's wet factor (Gate 36) | ×0.7 | ×0.8 | Spray behind cars: following within 30 m cuts sight to 40 m |
| **Storm** | 5% | × wet factor × 0.9 | ×0.5 | ×0.6 | Standing water: wide tyres (over 255 mm) on Slick or Semi-slick lose grip suddenly above 200 km/h (aquaplaning) |
| **Fog** | 5%, and every night in the Reserve | Tyre dry grip | ×0.4 | ×0.9 | Mountain road and Reserve only |

**Worked example (Gate 36's table):** the Kaname on Semi-slicks pulls 1.14 g dry and about 0.63 g in the rain (wet factor ×0.55). On Rain tyres it pulls 0.92 g dry and 0.85 g wet. That's why the tyre decision belongs to the start of the night.

### 62.2 Reading the weather (RP-4)

- **Before the night:** the sky, the radio forecast in the garage (right 3 nights in 4), and the CB (RI-011).
- **Changes come with warning.** Weather moves from one state to the next only one step at a time, and only after 10 game minutes of visible signs: clouds over the moon, the first drops on the windscreen, wipers on in traffic.
- **Never mid-duel.** A duel already running keeps its weather to the end. A change is held until the duel's result.

### 62.3 Night

| Hours (A-05) | Light | What it means |
| --- | --- | --- |
| 22:00 to 04:00 | Full dark; street lights on the Ring and in the city | Racing hours. Pull-offs are full (Gate 60) |
| Moon | Full moon: unlit-road sight +20%. New moon: −20% | A full moon is the touge night |
| 04:00 to 05:30 | Dawn | Pull-offs empty; the police shift changes (Gate 72); one last duel home |
| 05:30 to 22:00 | Day | No street racing in Era 2's day except drag at the avenue and the Strip (Gate 50). Day is for the garage, the stores and the city |

### 62.4 Adapting

- **Tyres** change in a garage in 1 game minute (Gate 36.3). Phone-ordered sets arrive the next night (Gate 40.3).
- **Setups** (Gate 48) can be saved for the rain: softer damping, more wing.
- **Rivals adapt by their own rules.** An AI racer on Slicks won't accept a duel in the rain, and says so (RP-4).
- **Rain helps some cars.** AWD conversions, the Rain compound and heavy, Planted cars gain on rain nights. Weather makes the garage choices of earlier gates count.

### 62.5 Decisions

| ID | Decision |
| --- | --- |
| D-R205 | Five weather states (Dry, Damp, Rain, Storm, Fog) with grip, sight and traffic factors as in 62.1. Storm aquaplaning for wide Slicks and Semi-slicks above 200 km/h. Assumption A-11 |
| D-R206 | Weather is forecast (right 3 nights in 4), changes one step at a time after 10 game minutes of signs, and never changes during a duel |
| D-R207 | Moon: ±20% unlit-road sight. Racing hours 22:00 to 04:00, dawn until 05:30, no street duels in the day |

### 62.6 Idea man

| ID | Idea | Loop change |
| --- | --- | --- |
| RI-060 | **The rain list.** Some rivals only race in the rain, and some refuse to. Every named rival has a weather preference you can learn (RI-001's notebook). A rival who's out of your class on a dry night may be within reach on a wet one, and the reverse. | Gives the player a reason to wait for the right night and to build a second set-up: the weather becomes part of picking a fight. |

### 62.7 Critic pass

| # | Issue | Size | Fix |
| --- | --- | --- | --- |
| C-1 | Weather that changes mid-duel would make results random. | **Large** | Fixed: a running duel keeps its weather (62.2) |
| C-2 | Players stuck on the wrong tyres would need to drive home, a chore. | **Medium** | Fixed: changes come with 10 minutes of signs, the forecast is right 3 times in 4, and any garage changes a set in 1 minute |
| C-3 | Weather frequencies belong to the Era 2 weather system. | Small | Ledger L-97 (with A-11) |

**Verdict:** PASS after fixes C-1 and C-2.

*Session 12 (after Gate 64): RI-060 adopted. Each named rival's weather preference follows from their visible build and extends 62.4's refusals; no rival needed for a tier gate or a boss is weather-locked. Assigned per rival in Gates 76 to 88.*

Progress: 62 of 100 | Ledger: 96 small issues (25 closed) | Next: Gate 63 Night Ring routes and sections.
