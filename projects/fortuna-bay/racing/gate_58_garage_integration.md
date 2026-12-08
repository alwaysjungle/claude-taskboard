# Fortuna Bay Street Racing: Road to 100
## Gate 58: Garage integration check

*Status: PASSED by self-critic. Draft 1, 7 December 2026. Phase 4 (Gates 46 to 58) complete.*

**Goal.** Check that Gates 46 to 57 agree with each other and with Phases 1 to 3, and that the director's garage requests are met.

### 58.1 Scope delivered

| Scope item | Where | Status |
| --- | --- | --- |
| SC-5 A garage menu like a modern racing game | Gate 47: car, category wheel, part on the car, before-and-after on every stat and SI, install, then dyno (49) or test track (50) | **Done** |
| SC-2 Body kits for every car family | Gate 53: 12 makers, 18 styles, at least 3 makers for every car (script-checked), bespoke kits for the 80 legends | **Done** |
| The director's "paint jobs" | Gate 51: 7 finishes, two-tone, factory palettes | **Done** |
| Wraps, livery editor, lights, underglow, tint, interiors, sound (Gate 1 cosmetics row) | Gates 52 to 56 | **Done** |
| Garage sizes, tools, crew garages (Gate 1 garage row) | Gates 46 and 57 | **Done** |
| EX-9 Every purchase over $5,000 shows before you leave | Gate 49.4: every performance category passes | **Done** |
| RP-9 Garage to duel in under 60 seconds; no chores | Three presses to any part (47), the clock skips forward for installs (46), phone orders (40), no cleaning (55) | **Done** |

### 58.2 Numbers that must agree

| Check | Result |
| --- | --- |
| Gate 9's cosmetic ranges | Paint $400–60,000 (51) ✓ · wraps $1,500–25,000 (52) ✓ · body kits $2,000–90,000 (53) ✓ · rims $800–40,000 (37; inside $600–40,000) ✓ · underglow $800–6,000 (54) ✓ · interiors $1,000–50,000 (55) ✓. **Agrees** |
| Gate 9.5's hours, with garage costs | Full tools $15,000 at Tier 2 is about 2 hours. A Workshop at $600,000 is about 10 hours at Tier 4. A full crew (8 people) costs $71,000 a game week, against $156,000 an hour at Tier 5. **Agrees** |
| **Gate 4.2 against Gate 44's ceilings** | **Disagreed.** Gate 44 let kei cars reach S and stopped flagship tuners short of L. Found and fixed during Gate 46 (Gate 44 C-7): kei cap 699, kei truck 649, and cars from SI 700 can climb to L. 87 cars can reach L. Trims rechecked: none passes its ceiling. **Agrees now** |
| Gate 7's repair qualities | Self-repair 70/90/100% by tool level (46.2), crew mechanic 95% at ×0.7 (57.2). **Agrees** |
| Gate 20's kit building | Shop or bigger with Full tools (46.1, 46.2), half the time in a crew garage (57.3). **Agrees** |
| Gate 22's cosmetic violations | Dark tint, underglow and non-white or non-amber lights are each a cert gap of 0.25 (54). Unreported colour changes are also 0.25 (51). **Agrees** |
| Gate 35's two ECU maps | Gate 48's first draft offered three. Corrected to two maps, each set to one of three modes (Gate 49 C-3). **Agrees now** |
| Gate 5's Nerve inputs | Gate 54's first draft added a high-beam Nerve drain. Removed (Gate 54 C-3). **Agrees now** |
| Heat rules (Gate 22, D-R79) | Respray and wrap shed a ghost car's heat one level, once a week between them. Personal heat is untouched by looks. Tint cuts only sighting heat. **Agrees** |
| Stock SIs | All 500 reproduce (rechecked after the `track` fix in Gate 53). **Agrees** |

### 58.3 Forward references

Every reference from Gates 46 to 57 to a later gate was listed by script and checked against the gate map (D-R87): 24 references to 61, 64, 66, 68, 71, 72, 79, 89, 94, 95, 96 and 97. **All of them match.**

### 58.4 Walkthrough: one night from the garage

1. 22:40. The player walks into the Docks Shop (Gate 46). The Kaname sits in bay 1.
2. Three presses: Drivetrain, Differential, Race LSD. The panel shows SI 680 → 682 (computed), the build budget, risk still Safe, cert gap +1 (Race parts need the endorsement, Gate 22). It's in the locker from last week, so it costs nothing. They fit it with Full tools; the clock moves 40 minutes.
3. They switch to the "Mountain" setup: 1 minute, plus 20 for the gearing (Gate 48).
4. A free preview pull on the garage's dyno screen shows the curve. No visit to a store is needed (Gate 49).
5. 23:42. They walk to the car, start it and roll out of the door: 8 seconds from the garage menu to the street.
6. On the unlit far side of the mountain road, the Race headlight units show 180 m (Gate 54). The gauge pod's oil light comes on a second early during a hard pull (Gate 55). They lift and finish in limp mode with the engine saved.

Nothing was a chore, nothing was hidden, and the garage changed what happened on the road. **Passes.**

### 58.5 Ideas this phase

Sessions 9 and 10 voted on eight pitches: none adopted, and one split, **RI-055 "They know the colour"** (Yes, No, Yes), goes to the director. The critics' note to the idea man stands: pitch decisions, not readouts. Gates 55 to 57 had no pitch.

### 58.6 Decisions

| ID | Decision |
| --- | --- |
| D-R193 | Phase 4 passes integration. Gate 44's ceilings follow Gate 4.2 (corrected during Gate 46) |

### 58.7 Critic pass

| # | Issue | Size | Fix |
| --- | --- | --- | --- |
| C-1 | Three earlier-gate contradictions were found during Phase 4 (Gate 44 against Gate 4.2, Gate 48 against Gate 35, Gate 54 against Gate 5). | **Medium** | All fixed where found (58.2). From Gate 59 on, every gate checks the passed gates it touches before writing, not after |
| C-2 | Gate 1's estimate of about 1,200 cosmetic items doesn't match how Phase 4 counts them (designs fitted per body). | Small | Stays in L-90 for Gate 97 |

**Verdict:** PASS after fix C-1. **Phase 4 is complete.**

Progress: 58 of 100 | Ledger: 93 small issues (25 closed) | Next: Gate 59 The race format framework.
