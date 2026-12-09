# Gate 97: Art and audio briefs

*Status: PASSED by self-critic. Draft 1, 7 December 2026.*

**Goal.** Give the art and audio teams one brief each: what to make, how much of it, what it must never look or sound like, and which gameplay tells it must carry. Pay off the ledger items left to this gate: the cosmetic count (L-03, L-90), the protected-design reworks (L-24, L-33, Gates 15 and 17), the engine voices (L-93) and the party mix (L-123).

**Read before writing:** Gate 1 (tone, SC-12, hard limits), D-R37 (no real branding, no 1:1 design marks), Gates 11 to 20 (makers and heritage reworks), Gates 37, 38, 51 to 55 (rims, sponsors, paint, wraps, kits, lights, interiors), Gate 56 (sound and the caption rule), Gate 60 and 89 (parties), Gate 72 (police tells), Gate 86 (tourists, the Last Toll), Gate 87 (barks), Gate 91 (KBAY), Gate 95 (item database), racing_ideas.md (declined ideas: RI-065's lane walk is not brought back by the crowd art).

**Pass criteria.**
1. Every asset family has a count drawn from the item database or a tool, not a guess.
2. Every protected-design rework has a rule the art team can check car by car.
3. No gameplay tell lives only in art or only in sound (Gate 56's rule).
4. The hard limits and tone rules are written into the briefs, not left to memory.

### 97.1 Art: what to make (closes L-03, L-90)

Counts come from `tools/data/item_db.json`, `rivals.csv`, `tools/kits.py` and the gates.

| Asset family | Count | How it's built |
| --- | --- | --- |
| Cars | 500 models (coupé 137, sedan 68, hatch 60, truck 54, muscle 48, exotic 40, GT 39, hyper 23, van 11, kei 10, wagon 8, kei truck 2) | One hero model each. The 133 trims (Gate 44) are part swaps on their car's model, not new models |
| Body kits | 18 styles from 12 makers; 4,354 kit fitments on buyable cars; 80 bespoke period kits | Art cost is per style and body family: each style is designed once per body family it covers, then fitted to each car by a fitting pass (mostly automated, checked by hand). The 80 bespoke kits are hand-made |
| Rims | 140 designs from 12 makers | Modelled once each, scaled to diameter and width |
| Paint and finishes | Gate 51's finishes (one shader each) | Shader work, not models |
| Wraps and livery vinyls | Gate 52's shapes; 45 sponsors' decals (Gate 38) | 2D. Sponsor decals are original marks (D-R37) |
| Lights, tint, underglow, interiors | Gates 54 and 55 | Per body family, like the kits |
| Parts on show | Gate 26 to 39 parts that are visible with the hood up (SC-12): turbos, intakes, intercoolers, strut braces, covers, 40 parts brands' looks | One model per part type and brand look; hood-up is a gameplay read (Gate 60), so turbos and superchargers must be seen from 5 m |
| Characters, hero | 79 (6 bosses, 26 team leaders, 27 lieutenants, 13 freelancers, 6 tourists, the Last Toll) plus the 20 aces' looks where they aren't already among these | Bespoke faces and outfits |
| Characters, modular | 221 faction members, the crowd, the flag-droppers, bookies, mechanics | A modular kit per faction look (Gate 81 to 85 dress codes) and a party crowd kit |
| Places | 40 stores, the pull-offs, party sites, the Wall, Bayside Raceway, the Lantern Rooms, Powderkeg tunnels, the impound yard | Set dressing on the Era 2 map; the map owns the buildings |

**Cosmetic count against Gate 1.4.** Gate 1 guessed about 1,200 cosmetic items. The real count, counted the way players see it (an item is a choice in a menu), is larger: 18 kit styles × their bodies, 140 rims, the finishes, the wraps and decals, the lights and interiors. Counted the way art pays for it (a design made once), it's under 600 designs. Both numbers go into the bible (D-R369).

### 97.2 Art: what the cars must never be (closes L-24, L-33)

Every car is based on a real one (team-only reference column) and carries no real name, badge or 1:1 design mark (D-R37). The rule the art team checks for each car:

| Cue | Rule |
| --- | --- |
| Grille | Never the real shape or pattern. Count and shape of openings change (Gate 17's off-road brand: five round ports instead of vertical slots) |
| Lamps | Never the real lamp graphic. Change the shape, the count or the signature light line |
| Emblem | An original maker emblem from the maker register (Gates 11 to 20). No arrangement of diamonds, rings, stars, crests or animals that echoes a real maker's mark (L-24: Tenryo's waves; L-33: Kronauer and Ringwald's heritage marks) |
| Glasshouse and tail | Proportions may follow the reference; protected silhouettes get the concrete rework their maker heritage names (Gate 15: a shorter tail, split rear glass and wider round lamps for the rear-engined flat-six coupé) |
| Name and script | Original model names only; no real typefaces of real makers' scripts |

**The three-of-five check (D-R370):** each car changes at least three of the five cues above, and always the grille, the lamps and the emblem. A car that can be named by a stranger from its front alone fails and goes back. Legal clearance of all 500 silhouettes comes before art lock (Ledger L-133), next to Gate 95's name clearance (L-130).

### 97.3 Art: the tells (no gameplay in art only)

Every tell below must read at night at the distance given, and has its non-visual fallback from Gate 56.

| Tell | Must read at | Owner gate |
| --- | --- | --- |
| A police patrol | 150 m (lit road) | 72 |
| An unmarked Marshal: two aerials and steel wheels | 50 m | 72 |
| Hood up: a turbo or supercharger | 5 m | 60, 89 |
| A crew's mark on a car (Kuro-Kai) | 10 m | 83 |
| A rival's crack tells (Gate 5.6: a Bluff weave, a Freeze lift, a Spite brake check) | 30 m in the mirror | 5, 87 |
| The Last Toll's car: no plate light, one lamp colour off | 100 m | 86 |
| Men In Suits at a tourist race | 30 m | 86 |
| Failure tells: smoke, a misfire flame | 20 m | 43 |
| Raid warning: the lookout | 30 m | 72, 89 |

### 97.4 Audio: engine voices (closes L-93)

218 engines in 10 families (Gate 56.1). **D-R371:**

| Family | Engines' cars | Method |
| --- | --- | --- |
| Rotary, flat-six, diesel, NA V10/V12, forced V10/V12, electric | 10, 10, 9, 32, 4, 8 | **Recorded**: a reference engine for each distinct engine in these small families |
| Turbo fours and sixes, NA fours and sixes, NA V8s, forced V8s | 145, 115, 112, 55 | **Anchors plus synthesis**: 8 recorded anchors per family (32 in all), and a granular engine model fills each engine from its firing order, cylinder count, displacement and redline |

Every voice is checked for "family but not twin": two engines in the same family must be told apart blind by a tester 7 times in 10 at a pull-off idle. Layers (induction, exhaust tone, transmission, pops) stay as Gate 56.

### 97.5 Audio: the mix and the whistle (closes L-123)

**The priority stack (D-R372),** loudest claim first: the lookout's whistle, sirens, the CB, the rival's engine, your engine, the crowd, the music.

- **At a party with loud music,** the whistle sits under the music's peak, inside the band where the music is busiest. It's hard to hear and never inaudible. Gate 89 already sets the real penalty, 40 s warning instead of 60.
- **Captions** show the whistle as soon as it sounds, music or not (Gate 56's rule). The 40 s is the same for everyone, so caption users lose nothing and gain nothing.
- **In a duel,** music ducks under the rival's engine within 30 m, so the draft and the side-by-side are heard (Gate 5).

### 97.6 Audio: music and voice

- **Music (D-R373).** A commissioned and licensed soundtrack by working artists, played through the car stereo, KBAY (Gate 91) and party sound systems. No song names a real car maker. Party sets lean loud (the music-versus-whistle trade, Gate 89).
- **Voice.** The barks (Gate 87), KBAY's hosts and the CB truckers are cast per faction with the tone rules: the great houses played straight, the circus roasted for what they do, never for who they are. Lines flagged for the director's review (Gates 81 to 87) are recorded only after review.

### 97.7 The people at the parties

SC-12's crowd is big, glamorous and dressed up: stylish women and men, hoods up, music, the flag-dropper. **D-R374:** every person at a party, meet or race is an adult and reads clearly as one; Troop 66 never appears at a race or a party. Outfits follow the faction dress codes (G-Mafia show condition, the Crown's block party, the Eclipse's diplomatic polish). The crowd is styled, not sexualised, and the flag-dropper is a role that any crowd member can hold.

### 97.8 Decisions

| ID | Decision |
| --- | --- |
| D-R369 | The art budget is counted per design (under 600 cosmetic designs, 500 car models, 79 hero characters plus the aces, 221 modular members), and the menu count per fitment; both go in the bible (closes L-03, L-90) |
| D-R370 | The three-of-five check: every car changes at least three of grille, lamps, emblem, glasshouse and tail, and name script, always including grille, lamps and emblem (closes L-24, L-33) |
| D-R371 | Engine voices: small families recorded per engine; the four big families from 32 recorded anchors plus synthesis; blind test 7 in 10 (closes L-93) |
| D-R372 | The mix: whistle, sirens, CB, rival engine, own engine, crowd, music. Loud music buries the whistle without hiding it; captions always show it; the penalty is Gate 89's 40 s (closes L-123) |
| D-R373 | Music is a commissioned and licensed soundtrack; no song names a real car maker |
| D-R374 | Everyone at a party, meet or race is an adult and reads as one; the crowd is styled, not sexualised; Troop 66 is never there |

### 97.9 Critic pass

| ID | Issue | Severity | Fix |
| --- | --- | --- | --- |
| C-1 | Captions show the whistle at once, so loud music seems to cost caption users nothing. | **Medium** | Fixed: the penalty is the 40 s warning for everyone (Gate 89); the mix only makes the sound harder to catch (97.5) |
| C-2 | 218 recorded engines is a large, slow programme. | **Medium** | Fixed: record only the 73 cars' engines in small families, anchors plus synthesis for the rest (D-R371) |
| C-3 | "Change three cues" alone could keep a famous front end. | **Medium** | Fixed: grille, lamps and emblem must always change, and the stranger test (97.2) |
| C-4 | A legal check of 500 silhouettes is outside design. | Small | Ledger L-133: legal clears the silhouettes before art lock |
| C-5 | Night readability of the unmarked Marshal's aerials depends on the lighting engine. | Small | Ledger L-134: the build team tests the 50 m read on the target hardware |

**Verdict: PASSED.** Counts are drawn from data, the reworks have a checkable rule, every tell has a fallback, and the hard limits are in the brief.

Progress: 97 of 100 | Ledger: 133 small issues (47 closed, 4 handed off) | Next: Gate 98 The first ten hours
