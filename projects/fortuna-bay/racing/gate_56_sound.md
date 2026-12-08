# Fortuna Bay Street Racing: Road to 100
## Gate 56: Sound

*Status: PASSED by self-critic. Draft 1, 7 December 2026.*

**Goal.** Sound is information in this game. Rivals guess your class from your note (Gate 4.5), engines ping before they fail (Gates 29, 43), gearing has an audio tell (RI-040), loud cars draw crowds and police (Gate 27.5), and a sleeper (RI-034) has to sound stock. This gate sets the engine voices for 500 cars, the tone choices in the garage, and the rule that every audio tell has a caption or visual fallback.

**Pass criteria.**
1. Every car has a voice that matches its engine and its maker. 500 cars must not sound like five.
2. Sound changes with parts. The player hears the build change (EX-9's sound side).
3. Every gameplay sound has a visual or caption fallback, as RI-037's and RI-040's conditions require.
4. Tone choices are cosmetic, and loudness stays Gate 27.5's trade-off.

### 56.1 Engine voices

The roster has 218 distinct engines in 10 families (computed from roster_cars.csv): turbo fours and sixes 145 cars, NA fours and sixes 115, NA V8s 112, forced V8s 55, NA V10 and V12 32, rotary 10, flat-six 10, diesel 9, electric 8, forced V10 and V12 4.

- **A voice per engine, not per car.** Each of the 218 engines gets its own recorded or synthesised voice: firing order, cylinder count, displacement and redline. Cars that share an engine share its voice, and the intake, exhaust and body make each car different.
- **Layers on top of the engine:** induction (turbo spool and blow-off, supercharger whine, Gate 28), exhaust (tier and brand, Gates 27 and 39), transmission (dog-box whine, straight-cut gears, Gate 31), and anti-lag pops (Gate 28).
- **Every part that changes sound is heard in the garage preview** (Gate 47), on the dyno (Gate 49) and on the Strip (Gate 50).

### 56.2 What sound tells you

| Sound | Tells you | Visual or caption fallback |
| --- | --- | --- |
| A rival's engine note at a pull-off | A class guess: "probably B, sounds built" (Gate 4.5) | The guess text on the rival's tag |
| Turbo whistle or supercharger whine | The car has boost; a sleeper loses its cover if it's heard (RI-034) | "Turbo" in the guess text |
| Gearing tell (RI-040) | Short or long gearing, from the revs at a cruise | A rev needle icon on the rival's tag when studied |
| Knock pinging (Gate 29) | You're in the knock zone | Knock light on the dash, red band on the rev counter |
| Failure tells (Gate 43.5) | 3 to 4 s before a failure | A dash light and a screen-edge pulse |
| A car approaching with its lights off (Gate 54.2) | A loud car is **heard before it's seen** | A directional sound marker at the screen edge |
| Sirens | Police within range (Gate 72) | Siren icon with direction |

**The rule:** no gameplay information is ever only in the sound. Every line above has its fallback, switched on with the subtitles option (on by default).

### 56.3 Tone and loudness in the garage

- **Tone** is a free choice for any exhaust: Deep, Rasp, Scream or Burble. Changing it costs $300 at a store and doesn't change power or noise level. Brand tones (Corsa Lunga's high note, Tailgate's roar, Gate 39) are their starting point.
- **Pops and bangs** map: an ECU option from Race tier, $500. +2 dB, a little crowd hype (SC-12), exhaust wear ×1.1 (Gate 43).
- **Loudness** stays Gate 27.5's trade-off: crowd hype at parties against police notice range on the street. A **loud car running dark is still heard** at the noise range, so lights-off only hides quiet cars.
- **Sleeper exhaust**: a stock-looking, stock-sounding silencer for Sport and up, at the 20% sleeper premium (RI-034). It caps noise at +5 dB, which keeps the car quiet and its cover intact.

### 56.4 Decisions

| ID | Decision |
| --- | --- |
| D-R187 | 218 engine voices (one per engine in the roster), with induction, exhaust, transmission and anti-lag layers that change with parts |
| D-R188 | Every gameplay sound has a visual or caption fallback (56.2), on by default |
| D-R189 | Tone is a free $300 choice with no performance effect. Pops-and-bangs map $500 (+2 dB, exhaust wear ×1.1). Sleeper exhaust caps noise at +5 dB. A loud car running dark is still heard |

### 56.5 Idea man

No pitch this gate. The loop parts of sound (being heard while running dark, a sleeper's cover) follow from earlier gates and are written in here.

### 56.6 Critic pass

| # | Issue | Size | Fix |
| --- | --- | --- | --- |
| C-1 | Running dark (Gate 54) could hide even the loudest car. | **Medium** | Fixed: a loud car is heard at its noise range with its lights off (56.3) |
| C-2 | Audio tells exclude deaf and hard-of-hearing players. | **Medium** | Fixed: every gameplay sound has a fallback, on by default (D-R188) |
| C-3 | 218 engine voices is a large audio brief. | Small | Ledger L-93: Gate 97's audio brief sets recording or synthesis per family |

**Verdict:** PASS after fixes C-1 and C-2.

Progress: 56 of 100 | Ledger: 92 small issues (25 closed) | Next: Gate 57 Crew garages.
