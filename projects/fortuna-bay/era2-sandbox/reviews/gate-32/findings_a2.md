Reviewed commit: 118a9335e8811b2e5b40ef615026132121d1e0d8
Deliverable: gates/gate-32_juice_and_consumables.md
Critic: general-purpose, Opus 5.5, max effort, launched 2026-12-09T22:53Z
Started: 2026-12-09T22:52Z
Finished: 2026-12-09T23:26Z
Tool calls: about 146 (about 84 before a context summary, by my running count then; 62 after it, counted exactly, including one refused file write and this hand-off)
Verdict: PASS

### Criterion (1)
Met: yes
> E: gates/gate-32_juice_and_consumables.md L70: "With skill 1 struck it is 1.6, so skill 1 carries the case"
> E: gates/gate-02_pillars_and_template.md L118: "A critic tests this by reading field 8 alone and listing what the player can do"
> E: gates/gate-11_information_rule.md L399: "A spec states, for each thing it hides: its subject kind; its candidates"

All 29 fields are present and in order (L19 to L216). Each R-4 layer is a rule, a control, a number or a named item.

C1 on field 8 alone (L54 to L57). The player can walk into the counter (seen: the storefront and the ad; heard: Tilly's call), buy a dose ($4.5k of the $1M start, under Gate 4's small tier: C1.4), press the belt key in a fight (the belt is seen on the hip; one input: C1.2), feel Surge and then the Crash (heartbeat and colour bloom; the drain, ragged breath and stumble), and see failure (dose early and the stumble comes mid-fight: C1.3). Prudence then names a seller, her tell and a district (C1.5). No action needs text the world does not show. C1 passes.

C2 on field 10. Four skills: Surge timing (input), Tolerance discipline (decision), the band-room read (knowledge) and the rival's Crash (knowledge and decision). None is a stat, so striking stats leaves four. I re-derived each edge. Skill 1: an all-Crash window (−1) against full Surge cover (+1.5) is 2.5. Skill 2: 1.5 against 0.75 × 1.5 − 0.25 = 0.875 is 0.625. Skill 3: g/10 − 0.5 at the band top is −0.5, against 0 for leaving it. Skill 4: a −1 Crash over half the window is 0.5. The sum, 4.1, beats field 15's 2.0 (Gate 6: a 20 KR band at 10 KR a point). With skill 1 struck the sum is 1.6, as the gate says. Skill 1 is a genuine timing skill, so C2.3 passes. Hour fifty's still-to-learn list is concrete (C2.4).

Field 19 now meets Gate 11 C's rule in structure: the kind (a Person, and a Relocator for the move), 4 districts × 3 areas × 2 sites (above the moved-store minimum of 3 districts × 4 sites), every free tell with the set it leaves (never under 6; A6's floor is 4), sources with rungs, the tree, and A10's fixed and seeded facts. Its remaining gaps are Minor (M-4, M-5, M-6).

### Criterion (2)
Met: yes
> E: gates/gate-32_juice_and_consumables.md L227: "A dose taken during a Crash ends that Crash and starts a new Surge, adds"
> E: gates/gate-32_juice_and_consumables.md L307: "Every entrant is tested: a test finds any Juice or drug dose taken in the"
> E: gates/gate-32_juice_and_consumables.md L255: "Each in-game week Bates Security hits one seller (seeded, weighted to the most-bought)"

A programmer can build and tune the core from the text:
- Surge and Crash lengths and effects (C1.1, C1.2);
- Tolerance's range, gain, decay clock and length scaling (C1.3);
- chaining, with a bank of 2 Crashes (C1.4), and the grades (C1.5);
- the lot draw's order, and the four sellers' odds and ranges (C2.1, C2.2);
- the week, the 20-dose cap and buy-outs (C2.3, C2.5);
- Habit's gain, effects and three exits (C3);
- the belt: capacity, the pocket and stack rules, one timed item, and instants (C4);
- the pump's three settings, with "a fight" defined (C5);
- the tonics' frame (C6), and the competition profile and test (C7).

I checked the numbers:
- each seller's kick odds sum to 100%;
- every Crash range starts at or above its Surge range's floor, and the draw keeps Crash at or above Surge;
- Bonus Surge sits at or under 90% (Kolb's Bonus odds are 0, since his Surge starts at 100%);
- a full belt is 4 pockets × 2 plus the pump's 1 = 9 Juice, or 4 items and the pump's dose;
- Tolerance 6 clears in 6 × 20 = 120 minutes of play, and at Tolerance 10 Surge is 40 s and the Crash 220 s.

Three gaps remain. Each is Minor because later gates cite this gate's rule rather than restate it, and the walkthroughs already imply one reading:
- the test's reach over medkits (M-1);
- Tolerance's order of operations, chaining against Executive and Bonus doses, and what counts as a dose for the undosed clocks (M-2);
- the raid's weights and timing, and the relocated seller's new places (M-3).

### Criterion (3)
Met: yes
> E: gates/gate-12_foundations_integration.md L240: "XG-067 | Bates Juice | 32 | Gate 32 (pending its pass)"
> E: gates/gate-01_sandbox_baseline.md L129: "Bootleg Bates Juice in the Tweakers, Alpha Swole, the Smelter Pit and the hit squads"
> E: gates/gate-32_juice_and_consumables.md L379: "Gate 12 C lists two rows owned by Gate 32. Both are done here"

I filtered every XG row of Gate 1 B and Gate 12 C by its owner column. Only XG-067 and XG-068 name Gate 32. Both are covered (C1 to C7, D, fields 4, 17, 19 and 23). Both now carry "Gate 32 (pending its pass)" in Gate 12 C's done-where cell, as ED-226 asks (entered under ED-285). Attempt 1's R-6 is fixed.

### Criterion (4)
Met: yes
> E: gates/gate-32_juice_and_consumables.md L205: "He uses a medkit (instant: +40, to 75; the bleed stops; his maximum is now 80"
> E: gates/gate-07_player_in_era2.md L109: "Bleeds 1 health a second until bandaged (a medkit); then maximum health"
> E: gates/gate-11_information_rule.md L268: "Overheard P1; asked P2 (P3 from a bartender at trust 4+) | 60% (85%)"

Field 28, step by step:
- The purchase: $4.5k, then $5k. One stack of 2 goes in the third pocket, beside two medkits (C4.1).
- Surge: +25% resistance and sprint that costs no stamina (C1.1).
- The Crash: −40% stamina and +30% sway (C1.2).
- The chain-or-medkit decision is priced correctly: chaining costs +4 Tolerance and banks the Crash (C1.4).
- The medkit: 35 + 40 = 75, under the torso gunshot's new maximum of 80 (Gate 7 L109).
- Prudence's line is lore, a free tell (19c).
- The bartender is a stranger, so 60%; below trust 4 he gives a P2; the price is a $20 drink and a $200 tip (Gate 11 B2).

Field 29, step by step:
- Two presets, with one trick in the final (C7.1).
- Skill 3's cost is −0.5 at the band top, and the trick is free at the floor of the bracket above (Gate 6 G L384).
- The rival ends 3 under the top, to the expert's 0.5.
- The Twins' Bonus lot fits its draw: Surge 85% (at or under 90%), Crash 90% (inside 80% to 120%, and at or above Surge).
- $1.35k is $1.5k less 10%.
- 4 + 6 = 10 doses, inside the cap.
- The stash is safe from a feud raid (ED-275).

Step 6 adds +4 to a chained Bonus dose, so M-2's precedence must be stated. Otherwise every step follows the rules.

### Criterion (5)
Met: yes
> E: sources/story/story_plan_doc/doc04_narrative_rules.md L785: "and at most as rumour: no Era 1 line or scene shows it used, sold or cut into product"
> E: gates/gate-08_era_line.md L337: "XG-068 | 132 | Bootleg Bates Juice | Nothing"
> E: gates/gate-32_juice_and_consumables.md L185: "Before Day 1 nothing here exists for the player: no Juice, bootleg, seller, belt, raid, Patient Circle or tonic"

Row 131 allows at most Rumour in Era 1, and unseen. Before Day 1 the gate shows, sells and uses nothing. It writes no Era 1 rumour (Gate 8 L48) and turns down SB-058's Era 1 belt (Gate 8 A4). Minute one and both walkthroughs are set on Day 1 or later. Row 132 is Nothing in Era 1, and there is no seller subject before Day 1. The postgame matches Gate 8 C: PG-03.L2's sight, and nothing sold. MI-150's hall is World in Era 1, with no system on it. Both limits hold.

### C0 (a)
Met: yes
> E: gates/gate-32_juice_and_consumables.md L85: "up to 4 presets, swapped in one press at a trunk (Gate 7 D2) or stash"
> E: gates/gate-32_juice_and_consumables.md L107: "spends about $30k an hour (2 doses, 2 belt items)"

Every R-4 layer is concrete:
- minute one (field 8): cues, a price, a visible failure and a pull;
- hour ten (field 9): two sellers, 3 or 4 lots and Habit 2;
- hour fifty (field 10): four skills, converted to ERP;
- customization (field 12): the belt, presets, grade, seller, pump setting and the Governor;
- stakes (field 13): Crash timing, Habit, kicks, fines, forfeits and the death drop;
- money (field 14): a priced ladder, upkeep shares and sinks;
- links (field 22): each system with the gate that owns its side;
- Era 1 (field 23).

The progression table's hours convert to weeks correctly at 5, 10 and 20 hours a week.

### C0 (b)
Met: yes
> E: gates/gate-32_juice_and_consumables.md L154: "fixed by this gate through this field, Gate 11 A10: each seller starts in its row-132"
> E: sources/story/story_plan_doc/doc04_narrative_rules.md L740: "The Copper Tweakers (F-17) | 9 | 1 | L-01"
> E: sources/story/story_plan_doc/doc04_narrative_rules.md L742: "Rugpull Boyz (F-21) and Alpha Swole (F-22) | 9 | 1 | L-03; L-04"

No passed gate's rule is contradicted without a logged decision (see C0 (i)). The gate uses these as their sources have them: rows 131 and 132, Tilly (Gate 3 XO-23), the Day-1 Bates storefront (Gate 8 B3), Cold Row's three areas (MI-006), MI-122's arrow, MI-150's third herbalist, and OQ-20's working assumption for MA-32.

One canon label is wrong. The Day-1 rule calls each seller's start district its world's "home district". DOC-04 19.4 homes the Copper Tweakers at L-01 (Old Downtown, district L1), and Rugpull Boyz and Alpha Swole at L-03 and L-04 (the Cliffs and Paradise Strip). The map puts Alpha Swole's flex-off at "the beach's outdoor gym". Yet the gate starts Pinky in L5 and Kolb in L1, and never lets Kolb work L3 or L4.

Why this is Minor:
- No game line states a faction's home. The Day-1 districts are this gate's own A10 facts.
- L5 is still a defensible choice for the Tweakers' supply: the map's MI-046 runs Tweaker camps along a line that ends at a harbour substation in A-12.
- Dropping the clause changes no gate's design.

By section 3's test this is a wrong label, so Minor (M-6).

### C0 (c)
Met: yes
> E: gates/gate-08_era_line.md L336: "Sight (L2 names it) | D1: over the counter at Bates; the street supply Found"
> E: gates/gate-32_juice_and_consumables.md L42: "Era 1: Nothing. Postgame: named with row 131. Era 2: Found"

Rows 131 and 132 are carried with their eras in fields 4 and 23 and in D, matching Gate 8 C. Row 71 (XG-033) is named for the tonics. Nothing above the line is shown in Era 1 (see criterion (5)). The gate touches the worlds the sellers serve (rows 86, 88 and 53) without citing those rows; that is part of M-6.

### C0 (d)
Met: yes
> E: gates/gate-04_economy_model.md L139: "A01 35%, A02 20%, A04 25%, A05 20% | $192.5k"
> E: gates/gate-04_economy_model.md L500: "together never take more than 25% off a price"
> E: gates/gate-06_stats_kit_rating.md L384: "counted as 20 KR toward the band-top check in the band games (free in band room at or below the floor)"

Against Gate 4:
- Reserve sits at F001's $25k, and Executive at F002's $100k, clean only (L264, L265).
- The bootleg price is 30% ($1.5k). Its −10% loyalty discount and the 10% first-dose discount both sit inside I6's 25% cap.
- Upkeep of $30k an hour is 15.6% to 27.5% of the S1 rates of $192.5k, $152.5k and $109k (L139, L148, L157).
- $300k an hour is 6.1% to 7.4% of S3's $4.9M to $4.05M (L150, L159), as field 14 says.
- The Habit 5 exit is 5 × $250k = $1.25M, and the loyalty price of $1.35k is right.

Against Gate 6:
- Every trick's worth is under 2: Juice +1.5 and −1, Plumb Drops +1, Fizz −1 for a second.
- One trick is allowed in a street bracket. It counts 20 KR toward the band top and is free at the floor. Tricks are off in sanctioned brackets.
- ED-256 prices doses on this gate's own ladder, where Gate 6 G prices tricks "on the C.6 family". That is a logged decision, and its Gate 6 note is owed under ED-285 (3).

### C0 (e)
Met: yes
> E: gates/gate-32_juice_and_consumables.md L191: "is one word from Wai Yuen Tong, a listed Hong Kong herbal-medicine brand"
> E: working/sandbox_idea_ledger.md L382: "Fix: rename Steadies; Fallout: New Vegas has an aim chem called Steady."

The renames the critics' Fix lines asked for are made: Easy Off is now the Step-Down Plan, Juice Club the Patient Circle, Steadies Plumb Drops, and "second heart" is dropped. Every name in version 2 was already in version 1 (I compared the two files name by name), and attempt 1's screen found no real mark.

My own web checks found no product or game item called Plumb Drops, Patient Circle (as a pharma programme), Static Tab, Coolant Shot or Gristle. "Coolant" on its own is a generic item word in other games. I believe no name here is a real trademark or a known game's term. The Wai Sang Tong near-hit is recorded and sent to the map thread (XQ-63), and "Surge" is used only as a common noun. One record nit is in M-7.

### C0 (f)
Met: yes
> E: gates/gate-32_juice_and_consumables.md L189: "never sells, carries, uses or is targeted by any item here; no scout is shown dosed"
> E: 00_program.md L40: "No Troop 66 scout is ever hurt"

R-8 holds:
- No minor is sold to, dosed or present.
- Nothing is on Stein Island, and no seller site is there, on a story place or on the Supermax (field 18).
- Troop 66 is untouched.
- Bates and Gill are the story's, and Gill never appears.
- Nothing appears in Era 1.

The satire is spread across Bates, Tilly, the sellers, gym culture and folk medicine. The Twins' joke about the hit squads is a roast, which P14 allows ("Everyone may roast the Real Deals"). No real substance, dose or method is named.

### C0 (g)
Met: yes
> E: working/sandbox_idea_ledger.md L371: "Fix: give each seller a lean (Surge or kick bias) so seller trust means more than the 10% discount."
> E: gates/gate-01_sandbox_baseline.md L518: "MI-150 | The Thousand Drawers | 32 | Adopted, held for later"
> E: gates/gate-32_juice_and_consumables.md L302: "The forty recipes are not written: MI-150 is held by"

The four adopted ideas that land here are carried with every Fix line. I checked them against the ledger's votes (L365 to L382):
- SB-055: the pump never revives, and "before the second heart" is dropped.
- SB-056: a fixed lean per seller; the tag check removed; no lot beats Bates on every axis (C2.1's draw makes that so).
- SB-057: both renames.
- SB-058: instants never end a running item; Steadies renamed; every belt item, medkits included, is a trick (which also fixes a1's R-3).

The other ideas named for this gate:
- SB-009's Juice parts are carried.
- SB-059 lands in Gate 34, and its effect types are named here.
- SB-060 lands in Gate 31, not here.
- The declined SB-061 is considered (ED-262).
- MI-150 is the only map idea Gate 1 E lands here. It is carried as rules with its Fix: a third herbalist, apart from MI-042 and MI-044. Its recipes are held by Rachel's steer, and its ingredient flag is sent on (XQ-57).

The two changes to adopted ideas are marked (ED-252, ED-259).

### C0 (h)
Met: yes
> E: CROSS_THREAD_QUESTIONS.md L30: "Can the map site 2 sites in each named area of Gate 32 field 19b"
> E: sources/map/gate-01_map_baseline.md L230: "Sector 51 Outskirts | baseline L-07 | L8, or outside? (OQ-19)"
> E: sources/map/gate-01_map_baseline.md L240: "The bay and harbour (water) | map | L5 (proposal, OQ-20)"

What waits on others is marked:
- Gate 29's figures, pending its pass (XQ-53);
- the sellers' 96 sites (XQ-62);
- MI-150's recipes and ingredients (XQ-57);
- the Wai Sang Tong name (XQ-63).

The three questions for the map thread or Rachel are in CROSS_THREAD_QUESTIONS.md, marked Open, and ED-285 logs the rest by pointing to section F. One gap: 19b's L8 rests on MA-20 (OQ-19 is open), and the Twins' L5 rests on MA-30 (an OQ-20 proposal). Neither carries a caveat like MA-32's (M-5).

### C0 (i)
Met: yes
> E: gates/gate-09_multiplayer.md L490: "Cash from the physical safe, up to the"
> E: gates/gate-10_item_database.md L271: "Never sold for no-cash prizes (I14), consumables and services"
> E: 04_decisions_log.md L292: "Spent per use; the 20 KR cost still applies"

Every passed gate the gate touches still stands (see the section below). Every departure is a logged decision whose note is owed at Gate 34 (ED-256, ED-264, ED-279, ED-284; ED-285 (3)). The sources cited are current or marked pending, although C3.2 and XQ-53 still say "Gate 29 v1" (M-7).

### C0 (j)
Met: yes
> E: gates/gate-32_juice_and_consumables.md L46: "Rachel named no reference (R-5)"
> E: gates/gate-32_juice_and_consumables.md L165: "None: not a competition (C0 j)"

Rachel named no reference for this activity. The gate holds no competition of its own: it sets the trick and test rules that competitions use. It still offers Gate 74 three broadcast cues.

### C0 (k)
Met: yes
> E: 04_decisions_log.md L23: "a scout may be knocked down or run over in play, and always gets back up unhurt"
> E: gates/gate-32_juice_and_consumables.md L189: "never sells, carries, uses or is targeted by any item here; no scout is shown dosed"

Troop 66 is kept wholly apart from every item here, inside ED-011's answer.

### C0 (l)
Met: yes
> E: gates/gate-32_juice_and_consumables.md L193: "Buying is one counter stop, or a seller visit that is play. Presets swap in one press."
> E: gates/gate-32_juice_and_consumables.md L278: "refill a pocket out of a fight in one press"

Nothing here is a chore:
- refills and preset swaps take one press;
- chrome meds are drawn with upkeep;
- Habit falls while the player plays anything;
- the weekly hunt for a seller's three places is Gate 11's information play, and it pays off in cheaper doses and a known lean.

### Required corrections
None.

Attempt 1's Required findings, each checked against its own "What a fix must show" list:
- **R-1 (raids and the stash): fixed.** A raid takes or wrecks no consumable and no bought-out lot, and no new row is added (field 21, C2.5; ED-275). This matches Gate 9 E2, which takes only cash and one wall item and wrecks only equipment.
- **R-2 (sellers as Gate 11 subjects): fixed.** The gate now gives the kind, schedule and switch (19a), the 4 × 3 × 2 tree (19b), every free tell with the set it leaves (19c), the sources with their rungs (19d), and the fixed and seeded facts (19e). Scripted place leads and fixed pitches are removed, and nothing is sold on the web (`sold_where` None; ED-276, ED-277). The remaining gaps are Minor (M-4, M-5).
- **R-3 (medkits): fixed, by the list's first option.** Medkits and trauma kits are tricks, no belt item is used in a sanctioned round, and healing between rounds is left to the game gates (C4.4, C7; ED-278). Whether the test finds medkits is now unstated (M-1).
- **R-4 (the belt): fixed.** One item to a pocket, with Juice stacking 2 of one kind; 3 + 1 + 1 pockets; a belt row beside Gate 7 D1's, on D1's terms; `carry` codes on every row; fields 8, 28 and 29 aligned (ED-279).
- **R-5 (resale): fixed.** Every CNS row is Never sold, as Gate 10 B2 requires (ED-280), and field 16 is restated.
- **R-6 (the register): fixed** (see criterion (3)).

Attempt 1's minors M-1 to M-18 are fixed or recorded as version 2's table says; I checked each one. M-14's Gate 6 note and M-12's Gate 7 note are in the gate, but not in the decisions log's ED-256 and ED-264 rows (M-7).

### Minor findings
**M-1. The test's reach over medkits and trauma kits is unstated (C7.2, L307).**
- What changed: version 1 said "Medkits are not tested". Version 2 dropped that sentence when medkits became tricks.
- The two readings: C7.2 now tests "any Juice or drug dose taken in the last in-game day". D files medkits under CNS.DRG (Gate 10 A2: "DRG drugs"), C7.1 says "Medkits, other drugs and tonics", and L7 defines a drug as whatever the circuits test for. Fields 11 and 14 and D's note, though, list medkits apart from drugs.
- Why it matters: on the first reading, healing after a street fight an hour of play before a sanctioned event forfeits that event and bans the player for a week.
- Fix: one line in C7.2 saying whether the test finds medkits, trauma kits and tonics, and a definition of "drug" by list (the five drugs, their bootlegs, the tonics).
- Why Minor: game gates cite C7.2 rather than restate it, so the fix changes no other gate's design.

**M-2. Tolerance's order of operations is unstated.**
- (a) Chaining adds 4 (C1.4), but the gate does not rule what a chained Executive dose (+1, C1.5) or Bonus dose (+0, C2.2) adds. Field 29 step 6 adds 4 to a chained Bonus dose.
- (b) C1.3 does not say whether a dose's own Surge and Crash lengths use the Tolerance before or after its +2. Fields 10 and 29 use the Tolerance before.
- (c) It does not say what counts as "a dose" for the undosed clocks (Tolerance decay, Habit's ride-out, the Shakes): a Bonus dose, a bootleg drug, a tonic?
- Fix: state (a) to (c) in C1.3, C1.4 and C3.
- Why Minor: the walkthroughs imply one reading, and Gate 92 tunes the numbers.

**M-3. Raids and relocation are missing three numbers (C2.4, 19a).**
- "Weighted to the most-bought" has no weights.
- The raid's moment in the week is not set.
- The relocated seller's three places in its new district are not said to be drawn when it reopens; 19a reseeds them only at the week's turn.
- Field 26's "risk without punishing loyalty" also reads against weighting raids toward the seller the player buys from most.
- Fix: give the weights and the raid's time, and draw three places at reopening.
- Why Minor: these are placeholders under Gate 11 A5's moved-store rule.

**M-4. Field 19d's source list falls short of Gate 11 B1, and it extends B11 without marking it.**
- Gate 11 C asks for "the sources that hear it". 19d leaves out Insight (B16: a true P2 on any subject with an open lead, once a week) and the billboard man (B12: "one named person or vehicle's last place", P3 at most). Both hear a Person.
- 19d also gives each seller 3 regulars "(B11)", but B11 gives regulars only to relocators.
- Fix: add the two rows, and mark the regulars as this gate's own rule, carrying B11's line that a regular who sees he is followed goes elsewhere that day.
- Why Minor: B1 already governs both sources for any Person.

**M-5. Two map dependencies are unmarked, and one site kind may have no water (19b; C0 (h)).**
- Every seller's L8 rests on MA-20, whose district is "L8, or outside? (OQ-19)". The Twins' L5 rests on MA-30, "L5 (proposal, OQ-20)". Only MA-32 gets a caveat.
- If either falls, that district has two areas and P2 cannot be spoken there (A3). That is the same fallback the gate already writes for MA-32.
- The Twins' L8 sites are "bayou landings", but the map's bayou is MI-026's, at A-12's edge (L5). MA-17's lake and swamp may be what is meant.
- Fix: add the OQ-19 and OQ-20 caveats with the A3 fallback, and name the L8 water so that XQ-62 can be sited.
- Why Minor: the fallback is already Gate 11 A3's rule.

**M-6. The "home district" clause mislabels canon (L154; C0 (b), (c)).**
- What canon says: DOC-04 19.4 homes the Copper Tweakers at L-01 (Old Downtown, district L1; canon_baseline L273), and Rugpull Boyz and Alpha Swole at L-03 and L-04 (the Cliffs and Paradise Strip). The map's Alpha Swole flex-off is at "the beach's outdoor gym" (map idea ledger L1135).
- What the gate says: Pinky starts in L5 and Kolb in L1, as their worlds' home districts, and Kolb never works L3 or L4.
- Also: nothing sources the hit squads' home, though Quillon's L7 (the Iron Cradle) does match. The worlds' DOC-04 rows (86, 88 and 53) are not cited.
- Fix, either way:
  - drop the clause and state the Day-1 districts as this gate's own choice; or
  - move Pinky's Day-1 district to L1 and give Kolb L4 (or L3) as both Day-1 and candidate district, then adjust field 8's lore and field 28.
- In both cases, cite rows 86, 88 and 53.
- Why Minor: no game line states a faction's home, and the first fix changes no gate's design.

**M-7. Some records are stale or do not match.**
- (a) C3.2 and XQ-53 cite "Gate 29 v1" (limit 12, step 1), but Gate 29 v2 at this commit carries the same figure (its ED-240).
- (b) The decisions log's ED-256 (L292) and ED-264 (L300) rows keep version 1's revisits. They lack the Gate 6 C.6 note and the Gate 7 B2 note that the gate's E table now names (a1 M-14, M-12).
- (c) ED-264's 45 s down also changes the 30 s that Gate 9 C3 restates ("Gate 7 B2: 30 seconds"), but XQ-64 lists no Gate 9 C3 note.
- (d) Field 24 says attempt 1's critic ran the Gate 3 C1.1 to C1.5 screen, while ED-285 (3) lists "the Gate 3 C1 searches for the new names" as owed.
- Fix: cite Gate 29 v2 (pending), make the log rows match E, add Gate 9 C3 to XQ-64, and say which record of the name screen stands.
- Why Minor: these are records only.

**M-8. Some of D's cells hold prose where Gate 10 B1 asks for values.**
- `sold_where` reads "None (from a seller, face to face; never Web, ED-277)"; B1 allows Counter, Web, Both or None.
- `trick` reads "C7.1 (game gate, at most 2)" or "C7.1"; B1 asks for the trick's name, the one thing it does, and its worth. Plumb Drops' +1 Arms is already known.
- `price` reads "C4.3" or "30%" on range lines (CNS.DRG.0003 to 0012), where each ID needs its own row and price.
- The tonics' price is PENDING:G89, while field 14 sets Wai's brewing fee here. Say which gate sets which.
- Fix: one row per ID with B1's tokens, and move the notes to D's note line.
- Why Minor: a later catalogue pass can expand the rows without changing any design.

**M-9. "Trunk" is used in two senses.**
- A car's trunk: field 12, and C4.1's "backpack, trunk, stash".
- Gate 29's trunk line: the Coolant Shot's "Dump 50 Heat from one trunk".
- Fix: write "one trunk line (Gate 29)".
- Why Minor: wording only.

### Optional
- **O-1.** GDD 10.1's named effects could colour Surge (slowed perception, taser immunity, melee force, delayed bleedout) and the Crash (tachycardia, tunnel vision), as attempt 1's O-1 suggested.
- **O-2.** Say when the Shakes' +20% sway starts in an in-game day without a dose (C3.2): for instance, after 20 minutes of play without one.
- **O-3.** Say whether an unpaid fine's +50% also applies to the Step-Down Plan and the Patient Circle cancellation (attempt 1's O-2).

### Earlier passed gates still stand
- **Gate 1:** XG-067 and XG-068 are carried with their eras, and MI-150 is landed (section E).
- **Gate 2:** the template is followed, and C1 and C2 are applied as written.
- **Gate 3:** the names pass, Tilly is XO-23's, and the near-hit is recorded.
- **Gate 4:**
  - prices sit inside its rows (F001, F002) and inside I6;
  - Bates goods are sold for any cash, following Gate 10's passed row; this exception is recorded for Gate 34 (field 14).
- **Gate 6:**
  - C.6's one trick, the 20 KR cost and the worth of at most 2 all hold;
  - tricks are off, and tests apply, in sanctioned brackets;
  - per-dose pricing is ED-256 (logged; its note is owed).
- **Gate 7:**
  - B2's 30 s down is lengthened only with the pump (ED-264);
  - B4's death drop goes to NPCs only (ED-284);
  - D1 gains a new belt row (ED-279);
  - all three are logged, with notes at Gate 34 (XQ-64);
  - B3's torso numbers are used as written;
  - treatment at L92 is kept (Juice heals nothing).
- **Gate 8:** the Era line, the Day-1 storefront and PG-03.L2's sight.
- **Gate 9:**
  - A2: the belt travels like holstered weapons;
  - A3: ED-260 and ED-284 are logged;
  - E2: ED-275 adds nothing to what a raid takes;
  - C3: its 30 s figure is changed by ED-264 without a note (M-7).
- **Gate 10:**
  - the A1 block is claimed, and B2's Never sold rule is kept;
  - the `trick` and `carry` values on CNS.JUC.0001 differ from the sample row, and are noted for Gate 34 (ED-279; ED-285 (3)).
- **Gate 11:** the field-19 rule is applied, with Minor gaps left (M-4, M-5), and A3, A6 and A10 are used as written.
- **Gate 12:**
  - for this gate, only the done-where cells of XG-067 and XG-068 changed;
  - the other edits in the diff (XG-004's owners, XG-050, XG-087, XG-102, XG-116) are Gate 29's, logged as ED-285, and change no rule;
  - CROSS_THREAD_QUESTIONS.md only gains questions, and the roadmap edit is status and next IDs only.

### What I read
All at commit 118a9335e8811b2e5b40ef615026132121d1e0d8 (the working tree matches it for these files; HEAD adds only the two briefs). Paths are relative to P unless they start with sources/.

**The brief and the program**
- reviews/gate-32/brief_a2.md, in full.
- 00_program.md: sections 2, 3 (step 5's sorting, L52) and 7.
- 01_roadmap.md: C0 and the spec acceptance (L33 to L56), and the entry "### 32." (L234 to L237).
- PATHS_IN_THIS_REPO.md.
- tools/check_gates.py (the format rules).

**The gate and its history**
- gates/gate-32_juice_and_consumables.md: all 437 lines, read twice.
- working/gate-32_juice_and_consumables_v1_archive.md, diffed against version 2.
- reviews/gate-32/findings_a1.md: R-1 to R-6 with their fix lists, M-1 to M-18, O-1 to O-3, and the header and closing format.

**Passed and pending gates**
- Gate 1: B (L128, L129) and E (L518).
- Gate 2: P14 (L37), B and C (L48 to L135).
- Gate 3: A5, C1, C2 and XO-23.
- Gate 4: B (L35 to L49, in parts), C (L96 to L160), F (L264, L265, L345, L346) and I (L460 to L508).
- Gate 6: A to C (C.6 at L148 to L167) and G (L369 to L414).
- Gate 7: B2 to B4 (L89 to L171), D1 (L326 to L340), and F (L401, L415).
- Gate 8: A2, A4, B3 (L41 to L175), L83 and L92, and C's rows at L336 and L337.
- Gate 9: A2, A3, C3 (L359 to L366) and E2 (L486 to L493).
- Gate 10: A2 (L85), B1 to B3 (L223 to L300), E1 to E4, and the workbook's sample row CNS.JUC.0001.
- Gate 11: A1 to A11 (L38 to L240), B1 (L243 to L284), B9 to B16 in parts (L325 to L357) and C (L375 to L403).
- Gate 12: C (L157, and every register row by its owner column), diffed against working/gate-12_foundations_integration_pre_g29v2_archive.md.
- Gate 29 v2: the header; the parts rows L90 to L106; L117 to L161 in parts (the trunk Heat pools, Juice's Rejection rule, the dial, the Heart and lungs slot, EMP); L291, L318, L358, L378 and L385.
- gates/cross_system_table.md: XL-008 and XL-022.

**Logs and questions**
- 04_decisions_log.md: ED-011 (L23), ED-250 to ED-264 (L286 to L300) and ED-275 to ED-285 (L311 to L321).
- CROSS_THREAD_QUESTIONS.md: L28 to L31, plus its diff at the reviewed commit.
- The roadmap diff at the reviewed commit.

**Ideas**
- working/sandbox_idea_ledger.md: the index (L33 to L35, L73 to L86), session 3's votes and Fix lines (L330 to L389), and SB-009.
- working/ideas_session3.md: SB-055 to SB-059 (L98 to L180).

**Map, story and GDD sources**
- sources/map/map_idea_ledger.md: MI-006, MI-026, MI-046, L1135, L1609, MI-122, and MI-150 (L2481 to L2502, including L2500).
- sources/map/gate-01_map_baseline.md: the MA table (L209 to L244), OQ-19 and OQ-20 (L267, L268), and the Alibi Hotels.
- sources/story/story_plan_doc/doc04_narrative_rules.md: the Home column (L651), rows 84 to 90 (L738 to L744), rows 129 to 133 (L783 to L787), and L1005.
- sources/story/story_plan_doc/canon_baseline.md: 4.3 Places (L268 to L282).
- The GDD PDF (pdftotext -layout to /tmp): 10.1 (Bates Juice), the syndicates (page 7) and the faction lists.
- Appendix C: I located the C.6, C.8 and C.13 headings (L291, L383, L572); I used their rules as program R-3 and Gate 6 carry them.

**Web checks (Gate 3 C1)**
I did not keep the links for the searches before a context summary. The searches after it:
- ["Patient Circle" programme check](https://trademarks.justia.com/991/82/c-rcle-99182735.html); other results: [Par patient assistance mark](https://insurancenewsnet.com/oarticle/an-application-for-the-trademark-par-patient-assistance-resource-has-been-filed-by-par-pharmaceuticals), [Radius Assist mark](https://uspto.report/TM/97242793). No programme of that name.
- "Plumb Drops": only plumbing brands, for example [Plumb Pak](https://www.acehardware.com/brands/Plumb-Pak) and [Plumb Rite](https://www.pmmag.com/articles/88138-product-of-the-month-br-wingtite-drain-replacement-system-by-plumb-rite). No product of that name.
- "Static Tab", "Coolant Shot", "Gristle": no game item of those names. "Coolant" alone is generic: [Arc Raiders coolant](https://www.dexerto.com/wikis/arc-raiders/items/recyclable/coolant/), [Don't Starve coolant prefab](https://vietnd69.github.io/dst-api-webdocs/docs/game-scripts/prefabs/coolant).

I wrote, edited and committed nothing in the repository. The harness refused my attempt to save this report to /tmp/g32a2/report.md (subagents may not write report files), so this report exists only in this message. I checked all 43 evidence lines against the reviewed commit with the checker's own window rule, and all were found. I used no memory tools.

Final verdict: PASS (0 required, 9 minor)
Required: none.
M-1: C7.2 does not say whether the test finds medkits, trauma kits and tonics, since version 1's "Medkits are not tested" was dropped.
M-2: Chaining against Executive and Bonus doses, the Tolerance a dose's lengths use, and what counts as a dose for the undosed clocks are unstated.
M-3: The raid's weights and timing, and the relocated seller's new three places, are not given.
M-4: 19d omits Insight and the billboard man, and gives a Person B11's regulars without marking it.
M-5: MA-20 (OQ-19) and MA-30 (OQ-20) are used without MA-32's caveat, and the Twins' L8 water is unnamed.
M-6: The "home district" clause disagrees with DOC-04's rows 86 and 88, and the worlds' rows are not cited.
M-7: "Gate 29 v1" is cited; the log's ED-256 and ED-264 rows lack the notes; Gate 9 C3 is not in XQ-64; the name-screen record conflicts with ED-285 (3).
M-8: D's cells hold prose and range lines where Gate 10 B1 asks for values; the tonic price and the fee owner are unclear.
M-9: "Trunk" means both a car's trunk and Gate 29's trunk line.
