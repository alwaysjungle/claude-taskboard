Reviewed commit: f17c12e0ebde2627366d775fa3b9bfe87914d808
Deliverable: gates/gate-29_body_map.md
Critic: general-purpose, Opus 5.5, max effort, launched 2026-12-09T21:51Z
Started: 2026-12-09T21:50Z
Finished: 2026-12-09T22:27Z
Tool calls: 159
Verdict: REVISE

### Criterion (1)
Met: yes, with Minor findings M-1, M-2, M-5 and M-15.

> E: 01_roadmap.md L55: "(S1) the spec meets the Gate 2 template in full"
> E: gates/gate-29_body_map.md L183: "The player has followed a lead to a chop-doc's back room or to Chrome & Co. (field 19)."
> E: gates/gate-29_body_map.md L205: "None of these is a stat: strike every stat and all five remain."
> E: gates/gate-29_body_map.md L398: "**Not applicable:** a system with no contest; its competitions are Gate 6's, where the 2-point gap holds"

**The template is complete.** All 29 fields are present, in order, under Gate 2 B's six headings:
- identity, fields 1 to 5 (L13 to L40);
- play, fields 6 to 11 (L44 to L218);
- the player's stake, fields 12 to 16 (L222 to L230);
- the world, fields 17 to 23 (L234 to L279);
- checks, fields 24 to 27 (L283 to L314);
- the walkthroughs, fields 28 and 29 (L318 to L338).

Every depth layer is a rule, a control, a number or a named item.

**Gate 2 C1, run on field 8 alone.** The player can do four things: point at a chalked slot, pick a part from the tray, pay, then step out and aim. Each part of the test holds:
- **Cues:** the chalk chart and the lamp-lit tray are seen; the doc's line is heard.
- **Inputs:** the core verb takes three inputs (field 6). The first success, a ×2 zoom, comes inside 60 s.
- **Visible failure:** the 2 s flare and the flinch.
- **Cheap start:** $25k, chrome's lowest band (F001), or $12.5k at the wall's box.
- **Pull:** eleven empty outlines, an enforcer with ram fists, and a chromed Volkov heavy.

The test passes on the chop-doc route. On the Chrome & Co. route, the gate's own one-day licensed install (L218) breaks the 60 s success (M-15).

**Gate 2 C2, run on field 10.** Striking the stats leaves all five skills:
- heat cadence (inputs);
- bypass timing (inputs and decisions);
- EMP reads (knowledge of tells);
- dial budgeting (decisions on resources);
- riding Rejection (decisions on risk).

Each skill has a measure: overheats, second overheats, EMP stalls, refusals and fits taken. C2.3 is marked not applicable, for the reason Gate 2 L130 allows: a system with no contest. Field 15 still gives a kit gap, which understates the case (M-5). C2.4 holds: field 9 lists the chases, and L207 lists what is still being learned. As the walkthrough plays them, two skills break the gate's own control and cooling rules (M-1, M-2). Both survive the fix as skills, so C2 holds.

### Criterion (2)
Met: yes, with Minor findings M-1, M-2, M-7, M-13, M-14 and M-16.

> E: 01_roadmap.md L55: "(S2) every rule and number is stated precisely enough to build and to tune"
> E: gates/gate-29_body_map.md L116: "**× trunk spread** (SB-049): a trunk carrying 1 or 2 parts draws ×0.8, 3 parts ×1.0, 4 parts ×1.2."
> E: gates/gate-29_body_map.md L46: "Flick toward a part, tap to step Eco → Stock → Push → Eco. Each step takes 0.3 s."
> E: gates/gate-29_body_map.md L122: "**Cooling:** a trunk with no part used in the last 2 s sheds **8 per second**; otherwise 2 per second."

The model can be built from the text:
- **Load (7.3):** the formula, the spread, the dial and the refusal.
- **Heat (7.4):** three pools, the burst and sustained formulas, cooling, the cues, the trunk stall, the bypass and a defined fight.
- **Rejection (7.5):** the limit, what moves it, the bands and the doc's refusal.
- **Upkeep (7.6):** meds, Service states and death.
- **The rest:** Strain (7.7), collars (7.8), the THX slot (7.9), EMP (7.10), the chip (7.11), Redline's trigger and cost (7.12), and the wall's prices (7.13).

I recomputed field 29.1 from these rules, and it holds:
- **Load:** Upper 5.6, Core 14.4 and Limb 6.0, a total of 26.0 of 26. Push on the fists needs 28.0.
- **Rejection:** 12 from the parts plus 1 from the collar, a total of 13.

A programmer would still hit these gaps:
- the dial cannot step down at capacity (M-1);
- the walkthrough misreads the cooling rule (M-2);
- the Governor's Shakes key acts only in a case no gate rules (M-7);
- followers' chrome is underspecified (M-13);
- the wall leaves open points (M-14);
- eight smaller points are undefined (M-16).

Each gap is local to this gate's own rules, or is a placeholder that the named later gate fills. None changes what Gates 30 to 34 build.

### Criterion (3)
Met: yes, with Minor finding M-10.

> E: 01_roadmap.md L55: "(S3) every XG row the gate owns (Gate 1 section B) is covered, and each is marked done in the register"
> E: gates/gate-12_foundations_integration.md L223: "XG-050 | Ripperdoc chrome; Smelter mech fights | 29 to 31; 67"
> E: gates/gate-12_foundations_integration.md L260: "trunk inventory 7 and 26; cyberware 29 to 31"
> E: gates/gate-12_foundations_integration.md L275: "XG-102 | Bionic body parts | 29 to 31"
> E: gates/gate-12_foundations_integration.md L296: "29 to 31 (ties to bionics)"
> E: gates/gate-29_body_map.md L383: "**Not yet entered in Gate 12 C** (no edits to other files in this pass)"

**Coverage is complete.** Gate 12 C names Gate 29 in four rows, and the gate covers each one:
- **XG-050:** the body map and Section 7's three parts; the mech fights stay Gate 67's.
- **XG-087:** the cyberware build model, with XQ-50 on "trees".
- **XG-102:** slots, classes and meters.
- **XG-116:** the tie to bionics, in field 22.

The roadmap adds XD-11's chip (XG-004), which 7.11 covers.

**The marks are not yet entered.** Section C writes every mark but stages it "for copying ... when the gate is logged" (L365). Gate 12 C (L159) asks the owning gate to mark its part in that table. The text of the marks is fixed, and copying it changes nothing that a later gate builds. That makes the gap Minor (M-10), not a missed criterion.

### Criterion (4)
Met: yes, with Minor findings M-1, M-2 and M-3.

> E: 01_roadmap.md L55: "(S4) a paper walkthrough is attached: one new player's first fifteen minutes and one expert's session"
> E: gates/gate-29_body_map.md L325: "He double-jumps a fence, then six times in eight seconds: a hiss at 95, a 6 s **stall**"
> E: gates/gate-29_body_map.md L333: "He steps the read eyes to Eco (−2.0), then the fists to Push: it fits at 26.0"
> E: gates/gate-29_body_map.md L334: "the mesh-aided idle cooling sheds 20 between them. Limb ends at 28, not 48."

Both walkthroughs go step by step:
- field 28 has nine timed steps, from 0:00 to 14:00;
- field 29 has nine steps and uses every skill in field 10.

These numbers hold:
- 29.1's Load and Rejection sums;
- 29.4's refusal at 28.0;
- 29.5's Strain of 1;
- 29.7's bypass (92 + 20 = 112, under the Fresh pool of 115);
- 29.8's 45 s down, which agrees with Gate 32's pump rule.

Three steps break the gate's own rules:
- **28.7:** seven T1 bursts make at most 42 Heat, so there is no hiss at 95 and no stall (M-3).
- **29.4:** the dial passes through Push on the way to Eco, and Push is refused at 26.0 (M-1).
- **29.5:** blows 2 s apart never reach the idle rate, so Limb ends near 40, not 28 (M-2).

Field 29's outcomes still hold, and field 28's beat only needs a different trigger. No later gate builds on these steps, so the slips are Minor.

### C0 (a)
Met: yes, with Minor finding M-15.

> E: 01_roadmap.md L34: "Each layer is concrete: a rule, a control, a number or a named item, not an adjective."
> E: gates/gate-29_body_map.md L186: "pick the T1 zoom eye, pay $25k (the stock cell comes fitted). Step out, aim: the world jumps ×2. First success inside 60 s."
> E: gates/gate-29_body_map.md L218: "a licensed install takes one in-game day (one hour of play, Gate 31)"

All eight layers are concrete:
- **Minute one:** field 8.
- **Hour ten:** field 9, with a Rejection figure, the Crash sum and four chases.
- **Hour fifty:** field 10's five skills, each measured.
- **Customization:** field 12, which separates what changes play from what only shows status.
- **Stakes:** field 13. Death costs nothing permanent, and harvest happens only inside F7's band.
- **Money:** field 14, with every price.
- **Links:** field 22's table.
- **Era 1:** field 23.

The only slip in a layer is minute one on the Chrome & Co. route (M-15).

### C0 (b)
Met: no (R-1).

> E: gates/gate-29_body_map.md L255: "Leads: bar talk and chop-shop chatter (P1, P2), Chop Radio's wall (B17), a chromed NPC asked"
> E: gates/gate-11_information_rule.md L283: "reached only by its ladder | Roaming skins (XG-055) only"
> E: gates/gate-11_information_rule.md L272: "Vehicles, movers in vehicles (skins in trunks, getaway cars, Strays), stolen goods"
> E: gates/gate-07_player_in_era2.md L250: "runs more chrome without rejection (SB-009)"

Field 19 contradicts the hearings of Gate 11, a passed gate:
- it routes leads on chop-docs through two sources that hear neither persons nor relocators;
- it adds a third source that Gate 11 does not have.

No logged decision and no conflict-register entry covers either change (R-1).

Everything else I checked agrees:
- **Gate 7:** C5 (never chipped, devoted outside, the weekly reboot, the Tangerine Screen); B3 (Burns from a chrome overheat at L111, and Cracked ribs); B4.
- **Gate 9:** F7's harvest band (L575), and the saves in A2 and A3.
- **ED-118 and ED-124:** applied in field 15.
- **MI-137's own text:** the box, Unblessed parts, the high vault, Mother Sabina.
- **Gate 32:** Shakes from Habit 3 (L239), the Governor's cap (L245), and the pump (L267).

### C0 (c)
Met: yes, with Minor finding M-12.

> E: gates/gate-29_body_map.md L38: "DOC-04 19.4 **row 108** (Ripperdoc chrome and Smelter mech fights): Era 2, Parked; **row 123** (Brain-Link OS): Era 2."
> E: sources/story/story_plan_doc/doc04_narrative_rules.md L762: "| 108 | Ripperdoc chrome and Smelter mech fights | 11 | 2 | Parked |"
> E: sources/story/story_plan_doc/doc04_narrative_rules.md L797: "the grapnel, the EMP mine, the harpoon coil and the cape (A-18; 19.2)"

The gate's own GDD items carry their rows, and both match the export: row 108 for chrome and row 123 for Brain-Link.

Field 23 keeps all of the following out of Era 1, which agrees with Gate 8 C:
- chrome, the chip and the cell;
- the dial and the doc's chart;
- the wall's chrome.

The 1920s steel arm is MI-137's own, so it is not row 59's robot.

Three items the gate touches, but does not own, lack their rows (M-12):
- Juice, rows 131 and 132;
- the harpoons, row 97;
- the Dark Stalker's EMP mine, row 143, which 19.2 puts in his Era 1 kit.

None of the three puts anything from above the line into Era 1.

### C0 (d)
Met: yes, with Minor findings M-3, M-4, M-5 and M-6.

> E: gates/gate-04_economy_model.md L264: "Gear and stats, tier 1 (armour, chrome, weapon mods, sneakers) | $25k | per slot"
> E: gates/gate-06_stats_kit_rating.md L408: "Chrome, in any game that admits it | $25k | $100k | $400k | $1.5M | $5M"
> E: gates/gate-04_economy_model.md L532: "Drawn with upkeep; under 2% of the chrome's price per in-game week"
> E: gates/gate-29_body_map.md L191: "Eight parts at T1 to T3 (Rejection 9) on a T2 cell, some at Eco to fit."

The economy numbers match:
- **Prices:** part and cell prices match F001 to F005, F091 and F092, and Gate 6 G's chrome row. The cutter kit is F093.
- **Upkeep:** meds of 0.05% a day (0.35% a week) plus servicing under 1.6% a week stay under Gate 4's 2% a week.
- **Milestones:** the costs of $2.1M, $9.1M and $26.6M add up.
- **Calendar:** the columns follow from the hours. For example, 35 h is 7, 3.5 or 1.75 weeks.
- **Worked checks:** twelve T1 to T3 parts, or six T4 or T5 parts, fill the limit of 12. A full T5 body at Stock draws about 79, against a cell of 32.

Four sums do not add up:
- field 9's Rejection of 9 (M-4);
- field 28's overheat (M-3);
- field 15's kit gap (M-5);
- field 11's hours (M-6).

Each is a placeholder (R-10) or an example, so all four are Minor.

### C0 (e)
Met: yes, with Minor finding M-9.

> E: gates/gate-29_body_map.md L291: "(a known game's implant names) become **kickstart coil** and **ram fists**"
> E: gates/gate-29_body_map.md L291: "Gate 3 C1's six searches are still owed on each"
> E: gates/gate-06_stats_kit_rating.md L151: "the reflex booster, the stabiliser, the pneumatic calves' double jump"

**The franchise terms I recognise are all replaced.** Ripperdoc, Second Heart and Gorilla Arms are Cyberpunk 2077 cyberware terms; the gate replaces them with chop-doc, kickstart coil and ram fists. "Hot" becomes Push.

**I believe no other name in the gate is a real mark, model name, catchphrase or franchise look.** That covers:
- the part names, such as tank lungs, read eyes, drop eyes, heat mesh and the Governor;
- the two new characters, Dr. Imogen Vask and Lottie Breen.

My clash check (Gate 3 C1 item 6) found no earlier use of "ram fists" or "kickstart coil" in the program's files. The family codes are clear of every code in Gate 10 A2.

Three points are still open, all Minor (M-9):
- the Gate 3 C1 searches are owed;
- "reflex booster" should be recorded as a near-hit;
- two passed gates still use names this gate replaces.

### C0 (f)
Met: yes.

> E: gates/gate-29_body_map.md L284: "**Minors:** never chromed, chipped or harvested (SB-011; Gate 7 C5)."
> E: gates/gate-29_body_map.md L287: "**Real-person parodies:** Gill Bates appears only through his company's ads and kill-switch."
> E: gates/gate-07_player_in_era2.md L247: "minors (Mani among them) and all of Troop 66, adults too (D-61)"

Field 24 covers R-8 item by item, and each item holds:
- minors;
- Stein Island;
- Troop 66;
- real-person parody: Bates appears only as ads and a kill-switch;
- nothing sci-fi in Era 1;
- equal-opportunity satire: the makers and the Scrappers are trades;
- an adult floor.

The list of people never chipped matches Gate 7 C5.

### C0 (g)
Met: yes.

> E: working/sandbox_idea_ledger.md L73: "SB-049 | Trunk Lines | Gate 29 (body map, EMP and Brain-Link interactions)"
> E: working/sandbox_idea_ledger.md L85: "SB-061 | Meat Premium | Gate 29; Gate 34. | No, No, No | Declined"
> E: sources/map/map_idea_ledger.md L2307: "Gates 48, 49, 77 and 79. Sandbox Gates 29 to 31."
> E: gates/gate-29_body_map.md L33: "**Declined by the vote; considered and not taken** (ED-249)"

Six adopted ideas name Gate 29. I read each one's Fix lines in the ledger:
- **SB-009:** all three critics' "chop-doc".
- **SB-049:** A's chip rules and C's trunk stall. B gave no Fix.
- **SB-050:** A's cold storage, and B's and C's first fit by an install route.
- **SB-052:** A's ×1.5 and its rename, B's Push and the always-on eyes, and C's refusal.
- **SB-057:** the renames go to Gate 32; the Governor part is here.
- **SB-059:** no ribs-or-Burns pick, dials locked at Stock, and once per fight.

Every Fix line is carried, named in field 3 and written as a rule in field 7.

The vote declined SB-061, and the gate considers it and records the decision (ED-249). Its remnant is XQ-52.

MI-137 lands in Sandbox Gates 29 to 31. It is carried as rules, marked as a proposal (XQ-49), and its vote gave no Fix lines. No other adopted MI idea lands here; MI-138 names Sandbox Gates 30 and 31.

### C0 (h)
Met: yes, with Minor finding M-11.

> E: gates/gate-29_body_map.md L36: "Used as Gate 3 D proposes; **open, pending Rachel** (C0 h)"
> E: gates/gate-29_body_map.md L311: "Yes for the rules, as a proposal; the chapel is unchanged"
> E: CROSS_THREAD_QUESTIONS.md L5: "Every question carries a working assumption, is logged in `04_decisions_log.md`, and the work goes on with it."

Everything that waits on someone else has an owner and a working assumption, and none of it is presented as decided:
- XO-04 (chop-doc);
- XQ-48 (ram fists, for Rachel);
- XQ-49 (the wall's rules, for the map thread);
- XQ-50 (cyberware "trees");
- XQ-51 (the postgame, for the story thread);
- XQ-52 (SB-061's remnant);
- MI-137, which Rachel has "held for later", marked as a proposal.

M-11 covers the record gaps: two cross-thread questions are missing from the cross-thread file, and two questions have no log entry.

### C0 (i)
Met: no (R-1).

> E: gates/gate-11_information_rule.md L399: "**Rule for every owning gate (spec template field 19, Gate 2).** A spec states, for each thing it hides: its subject kind;"
> E: gates/gate-11_information_rule.md L192: "An owning gate that fixes something else adds it through its own field 19, with its reason"
> E: gates/gate-29_body_map.md L251: "Chrome & Co. (C.10, MA-05) as the GDD places it; no new request."

Gate 11 stands only if field 19 meets its hearings and its rule for owning gates, so R-1 holds this letter. Every other passed gate the body map touches still stands (see "Earlier passed gates still stand"). Field 4 marks the story rows as pending (R-9), and the record does too (L387).

### C0 (j)
Met: yes.

> E: gates/gate-29_body_map.md L40: "**5. Feel reference.** None named by Rachel for chrome."
> E: gates/gate-29_body_map.md L257: "**20. Broadcast moments.** None: a system, not a competition."

Rachel named no reference for chrome, and field 5 says so. The gate holds no competition: chrome's role in competitions is Gate 6's slot rule, and the Smelter Pit is Gate 67's. So no broadcast list is owed.

### C0 (k)
Met: yes.

> E: gates/gate-29_body_map.md L286: "**Troop 66:** no scout carries chrome or is harvested (SB-011; ED-011)."
> E: gates/gate-07_player_in_era2.md L247: "minors (Mani among them) and all of Troop 66, adults too (D-61)"

Troop 66 does not appear in this system. Field 24 keeps scouts out of chrome and harvest, and Gate 7 C5 keeps the whole troop unchipped, adults included. XQ-11 does not come into play.

### C0 (l)
Met: yes.

> E: gates/gate-29_body_map.md L293: "Meds and servicing are auto-drawn with upkeep (P9)."
> E: gates/gate-29_body_map.md L293: "None is needed to keep chrome at Good."

Meds and servicing are drawn automatically, and auto-pay keeps every part at Good. Each optional loop names its payoff:
- **Bench slots:** Fresh headroom for a timed job.
- **Collars:** versatility, at the cost of a 4 s harvest.
- **Presets:** the heist plan.
- **The cooler run:** a chase against a clock.

Cold storage is billed, not tended.

### Required corrections
**R-1. Field 19 sends leads through Gate 11 sources that cannot hear chop-docs, adds a source Gate 11 does not have, and leaves out the facts Gate 11 asks of an owning gate.**

What field 19 says (L255): chop-docs are "**Person** subjects (Gate 11 A1), Relocators once raided". They are found through bar talk, chop-shop chatter, Chop Radio's wall, "a chromed NPC asked" and Loyal workers.

What Gate 11, a passed gate, says:
- **Hearings.** Every source has a hearing, and its leads point inside it (A3; the B1 table).
  - Chop Radio's photo wall (B17) hears "Roaming skins (XG-055) only" (L283).
  - Chop-shop chatter (B6) hears "Vehicles, movers in vehicles (skins in trunks, getaway cars, Strays), stolen goods" (L272).
  - Neither hears a person or a relocator.
- **Channels.** The only ways to beat a source's rate are declared channels on a closed list (A11, L93). "A chromed NPC asked 'who cut you?' (P3)" appears in no B1 row: it has no family, hearing, truth, rate or cost.
- **The owning gate's facts (L399).** For each thing it hides, the owning gate must state:
  - one subject kind (A1 has six kinds; "Person ... Relocators once raided" is two of them);
  - its candidates: at least 4, and for a relocating subject at least 3 districts with at least 4 sites in each;
  - the candidate tree;
  - each free tell, as the set of candidates it leaves;
  - its tells;
  - its clock or trigger.
  Field 19 gives none of these. Field 18 says only that docs "relocate when raided".
- **Fixed places (A10, L192).** Chrome & Co. is a fixed GDD site (C.10, MA-05; field 18, L251). A10 asks the owning gate to say what is fixed and what the seed still chooses, or why the place can be found by guide. "Found the same way" does neither.

No decision from ED-236 to ED-249 widens a hearing, and the conflict register has no entry for this. Three later gates would build on field 19 as it stands:
- **Gate 31:** doc visits and SB-060's Doc Trust.
- **Gate 34:** the phase integration check of field 19 that Gate 11 A10 sets.
- **Gate 92:** A11's simulation.

It is a contradiction of a passed gate, and it also fails XD-06's test, so it is Required.

**What a fix must show:**
1. Every source in field 19 has a Gate 11 hearing that covers the subject's kind, or a logged ED widens that hearing, with a note at Gate 11.
2. The "who cut you?" source is either defined to B1's standard (family, where, hearing, highest rung, truth, rate, cost) and logged, or dropped. An existing source, such as bar talk or a paid informant, can carry the same line.
3. Each hidden subject has the facts L399 asks for:
   - the chop-docs as one kind (most likely Relocator, using the relocated-store numbers);
   - Chrome & Co. as an A10 line.
4. Alternatively, field 19 hands those facts by name to Gate 31, with the rule they must meet, and names no source that Gate 11 does not allow.

### Minor findings
M-1. **The dial cannot step a part down at capacity.**
- Field 6 (L46) cycles Eco → Stock → Push → Eco, and a refused step snaps back. 7.3 (L117) refuses any switch-up past capacity.
- So at full Load, a part at Stock can only step to Push. That step is refused, and the part never reaches Eco.
- Field 29.4 (L333) steps the read eyes from Stock to Eco at 26.0 of 26. That would first need Push, at 28.0.
- Field 10's dial budgeting (L202) relies on the same move.

**Why Minor:** the dial is this gate's own control, and no later gate builds it.

**Fix:** add a step-down input (flick away), or let a refused step skip to the next setting that fits. Then recheck 29.4.

M-2. **The walkthrough's cooling misreads 7.4.**
- The idle rate starts only after a trunk has gone 2 s with no use (L122), so two blows 2 s apart never reach it.
- With the T2 mesh (+2), Limb sheds (2 + 2) × 2 = 8 between the blows, not 20 (L334). It ends near 40, not 28.
- Field 10's heat cadence ("2 s idle windows (8/s, not 2/s)", L199) needs gaps of about 4 s.

**Why Minor:** there is no overheat either way, and the rule itself is clear.

**Fix:** correct 29.5 and field 10's row, or restate the idle rule.

M-3. **Field 28's overheat cannot happen.**
- T1 calves at Stock make 4 + 2 × 1 = 6 Heat a jump (L68). Seven jumps make at most 42 Heat, before cooling.
- So there is no hiss at 95 and no stall (L325). By field 26's own count (L298), a T1 part needs about 16 bursts.

**Why Minor:** this is a walkthrough beat, and minute one's visible failure is the flare.

**Fix:** change the beat (Push, a hotter part, more jumps), or change the numbers.

M-4. **Field 9's Rejection of 9 does not add up.**
- Eight parts at T1 to T3 add 8 (L71). A ninth point needs a collar or a maker's +1, and field 9 names neither.
- At 8, the Crash makes 12. That is at the limit, not over it (L191).

**Fix:** name the source of the ninth point, or change the example.

M-5. **Field 15's kit gap understates a whole build.**
- Makers may move each part by ±1 on Load, Heat or Rejection (L71, L222). Across eight parts of one tier, that spreads up to 16 points.
- For eight T4 parts, Rejection runs from 8 to 24 against a limit of 12: from no penalty to a pain fit every 20 s.
- Field 15 calls the gap "one 6 s stall on part of the build ... about 4 points" (L228), and does not show the arithmetic. A whole 6 s stall in a 90 s fight is 6.7 points.

**Why Minor:** C2.3 is marked not applicable (Gate 2 L130), and Gates 30 and 34 build from the ±1 rule and the caps, not from this figure.

**Fix:** convert the whole-build spread and show the sum, or have Gate 30 cap it.

M-6. **Field 11's hours do not follow from Gate 4 C.**
- Gate 4 C sets the stage by net worth plus the holding that stage needs (L98 to L107). S2 starts at $5M of net worth with H2.
- Chrome bought from income adds nothing to net worth unless it counts as a holding.
- So 35 h for $9.1M and 60 h for $26.6M assume a stage mix and a share of income that field 11 does not state. At S1 rates alone, $9.1M takes 61 h.

**Why Minor:** the hours are placeholders for Gate 92 (R-10), and the costs are right.

**Fix:** state the stage and holding assumed at each milestone, and whether chrome counts toward net worth.

M-7. **The Governor's Shakes cut acts only in a case no gate rules.**
- The Shakes come only at Habit 3 or more (Gate 32 L239).
- With the Governor fitted, Habit "cannot rise above 2" (Gate 32 L245; here, L93).
- So the 0 / 25 / 50 / 75% cut matters only if the Governor is fitted at Habit 3 or more, and neither gate says whether fitting it drops Habit to 2.

**Fix:** rule what fitting does at Habit 3 or more, or give the tiers a key that acts.

M-8. **Five tricks are counted, but only four are marked.**
- Fields 15 and 22 (L228, L265) count five tricks, and Gate 6 C.6 (L151) lists the reflex booster among them.
- 7.2 marks only the steel jaw, the stabiliser, the kickstart coil and the calves (L86, L87, L90, L105), not the reflex booster (L75).
- The steel jaw's trick here ("survives the first knockout of a match") also narrows Gate 6's "cannot be knocked out".

**Fix:** mark the reflex booster's trick, and add a note at Gate 6 on the jaw's reading.

M-9. **Some names are not yet settled.**
- Gate 3 C1's six searches are owed on every new name (L291), including Dr. Imogen Vask and Lottie Breen.
- "Reflex booster" (L75, from SB-009 and Gate 6) should be recorded as a near-hit. Deus Ex: Human Revolution has a "Quicksilver Reflex Booster" augmentation. The shared words are plain, so under C1 item 1 the name is tested as a whole phrase, and I sort it as a near-hit.
- XO-04 is called "open, pending Rachel" (L36), but ED-040 (decisions log, L64) logged chop-doc under the no-blockers rule. "Logged, open to veto" would be accurate.
- XQ-48 is an originality question, and would sit better as an XO row in Gate 3 D.
- Three passed gates still use names this gate replaces, and each needs a note:
  - Gate 6 L151: "the second heart";
  - Gate 8 L319 and L386: "the ripperdocs";
  - Gate 10 L408: "the ripperdocs".

M-10. **The register marks and the codes are not yet entered.**
- The marks for Gate 12 C are staged in section C, not entered in Gate 12 (L365, L383).
- XG-004's owners in Gate 12 (L176: "71; 8; 7") do not list Gate 29, although the roadmap gives Gate 29 the chip.
- The Codes sheet entry for ED-236 is owed (L400).

**Fix:** enter the marks and the codes at logging, and add Gate 29 to XG-004's owners.

M-11. **Some questions are not recorded everywhere.**
- XQ-49 (map thread) and XQ-51 (story thread) are missing from CROSS_THREAD_QUESTIONS.md. That file's rule (L5) is that every question is logged.
- XQ-50 and XQ-51 appear in no decisions-log entry. Only XQ-48, XQ-49 and XQ-52 are cited, in ED-243, ED-248 and ED-249.
- The roadmap's "Next free IDs" line (L17) still reads ED-234 and XQ-48.

M-12. **Some era rows are missing, and one source is pending.**
- Field 4 (L38) cites only rows 108 and 123. The gate also uses:
  - Juice's Surge and Crash: rows 131 and 132;
  - the harpoons: row 97;
  - the Dark Stalker's EMP mine: row 143. Section 19.2 puts the mine in his Era 1 kit (L797).
- 7.10 (L158) lists the Death Ray as an EMP source. The Death Ray comes from SB-005, which was declined and is to be reconsidered at Gate 22 (roadmap L178).

**Fix:** cite the rows, and mark the Death Ray as pending Gate 22.

M-13. **Followers' and crew chrome are underspecified.** 7.11 does not say:
- which price applies to a follower's chrome: F001 to F005, or F006's crew upgrades (Gate 4 L269);
- what becomes of a follower's chrome when the follower dies in an NPC raid (Gate 7 L291: "they die and the chip is lost");
- whether henchmen can be chromed;
- whether the chip counts toward the Upper trunk's spread. A full Upper trunk would then carry five entries, beyond 7.3's table of one to four (L116).

**Fix:** add one line for each, or name Gate 31 or Gate 89 for each.

M-14. **The Ex-Voto Wall leaves three points open (7.13, L177 to L181).**
- How many parts the high vault holds.
- Whether a doc will install an Unblessed part. "No fence or doc ... will buy or wash it" does not cover installing.
- Which resale family a wall part belongs to. The box price is the fence rung, 50% (F139), but harvested chrome resells at 30% to 60% (F094). Field 16's "box price equals its best resale" (L230) holds only if wall parts are not F094 goods.

M-15. **Minute one fails on the Chrome & Co. route.**
- Field 8 (L183) lets minute one start at Chrome & Co., a clean boutique clinic (Appendix C L463; Dr. Vask's "Clean money, clean seams").
- Field 11 (L218) gives a licensed install one in-game day, which is one hour of play. So "First success inside 60 s" (L186) holds only at a chop-doc.
- As a C.10 store, Chrome & Co. also carries Gate 5 T5's hobby-store rep and discounts (Gate 5 L88; Gate 8 L163). Neither field 14 nor field 22 says so.

**Fix:** keep minute one to the chop-doc route, or give Chrome & Co. a same-visit T1 fit. Link Gate 5 T5 in field 22.

M-16. **Eight smaller points are undefined:**
- what fires the Bates kill-switch (L163);
- the input that triggers Redline (field 6 gives none);
- whether Burns from repeated overheats stack (Gate 7 B3, L111);
- what happens to shelved parts and field cases when the base or vehicle is lost;
- the EMP radius that 29.6 and field 10 use (6 m). 7.10 does not state it, and leaving it in 0.6 s works only near its edge;
- the unit of a maker's ±1 Heat;
- where class, trunk and the maker's ±1 sit in Gate 10's CHR fields (Gate 10 L309);
- whether Strain ever falls without a rebuild.

### Optional
- **O-1.** All three new voices share a money-and-class prejudice: damp bills, uptown money, company men. D-70 and D-71 allow this, but one voice could bite on something else, such as a rival doc's training or a gang's colours.
- **O-2.** "SKU" as the Skull's code reads as "stock-keeping unit" in item-database talk. "SKL" would avoid the clash.
- **O-3.** Field 26's "7 to 16 bursts to overheat" comes out as 8 to 17 by the formula (100 ÷ 14 and 100 ÷ 6, rounded up), before cooling.

### Earlier passed gates still stand
Version 1 edits no other file. I checked every passed gate it cites against the text at the reviewed commit:
- **Gate 2.** The template and its C1 and C2 tests are followed. Stands.
- **Gate 3.** Followed (ED-243; XO-04 as proposed). The searches are owed (M-9). Stands.
- **Gate 4.** F001 to F005, F091 to F093, F139's fence rung and the 2% weekly upkeep are used as written. Stands. Field 11's hours (M-6) are this gate's placeholders.
- **Gate 5.** No body track. Chrome & Co.'s T5 rep is unmentioned but not contradicted (M-15). Stands.
- **Gate 6.** The slot at grade (ED-124), the chrome price row, and tricks at 2 points and 20 KR are used. Stands; M-8 and M-9 add notes.
- **Gate 7.** B3 (Burns, Cracked ribs), B4 (death) and C5 (the chip, never chipped, reboots, Tangerine Screen) are used. Stands; M-13 asks for a line on chrome lost with a follower.
- **Gate 8.** C (XG-050 and XG-102 Found in Era 2) and B3 (Chrome & Co. Found, L163) are followed. Stands; M-9 adds a note.
- **Gate 9.** A2 (chrome saved with the character), A3 (the meters) and F7 (the band, one part per fight, metered at the cut) are followed. Stands.
- **Gate 10.** A2 hands the slot codes here, and B4's CHR fields are used. Stands; the Codes sheet entry is owed (M-10).
- **Gate 11.** Does not stand until R-1 is fixed.
- **Gate 12.** C's register is unchanged; the marks are owed (M-10). Stands.
- **Gate 1.** Not touched. Stands.
- **The map program.** MI-137 is used as its own text says and is marked as a proposal. MA-05 and MA-15 are not changed.
- **Gate 32** (same commit, not passed). It agrees on every shared rule: Habit −1 per step, Shakes from Habit 3, the Governor's cap of 2, Surge 0 and Crash ×1.5, the pump never reviving, the 45 s down, and the Static Tab.

### What I read
**Method.** I read only the checkout. Working-tree files match commit f17c12e0 for everything reviewed: `git diff` against HEAD 0c7820e shows only the two new briefs. I used sed, grep, awk and git, and pdftotext on the GDD into /tmp. I checked every evidence line against its stated line with a script that applies the checker's own window test to `git show f17c12e0:<path>`. I edited no file in the repository and committed nothing.

**Times and count.** Both times are clock readings from my first and last steps. Started reads one minute before the stated launch time. The tool-call count is my own running tally. A context summary midway through the run carried the count of earlier calls (91); 68 calls followed it, the last being the reading of the finish time. The hand-off call itself is not counted.

**Files read:**
- **The brief:** reviews/gate-29/brief_a1.md; tools/check_gates.py; reviews/gate-12/findings_a2.md (for the report's form).
- **The deliverable:** gates/gate-29_body_map.md, in full.
- **Program records:**
  - 00_program.md, sections 2, 3 and 7;
  - 01_roadmap.md: C0, S1 to S4, the Phase 3 preamble and entries 22 and 29;
  - 04_decisions_log.md: ED-040, ED-226, and ED-236 to ED-249;
  - CROSS_THREAD_QUESTIONS.md;
  - PATHS_IN_THIS_REPO.md.
- **Passed gates:**
  - Gate 2: B and C;
  - Gate 3: C1, C2 and D;
  - Gate 4: C, F (F001 to F007, F089 to F095, F139) and the upkeep rule (L532);
  - Gate 5: T5;
  - Gate 6: C.6's tricks and G's price rows;
  - Gate 7: B3, C5 and C6;
  - Gate 8: B3 and C;
  - Gate 9: A2, A3 and F7;
  - Gate 10: A2, B4 and the CHR sample;
  - Gate 11: A1, A3, A10, A11, B1 to B3, B17, C and the owning-gate rule;
  - Gate 12: C (the register);
  - cross_system_table.md (the XL links the gate names).
- **The companion gate:** Gate 32, version 1: C3 (Habit, Shakes, the Governor) and C5 (the pump).
- **Working files:**
  - working/sandbox_idea_ledger.md: the index, Session 1's SB-009, and Session 3's votes;
  - working/ideas_session3.md and working/session3_context.md, searched for the Death Ray and SB-061 (grep hits only).
- **Sources:**
  - sources/map/map_idea_ledger.md: MI-137 and MI-138, and the session 5 notes on holds;
  - sources/gdd/appendix_c_rough_concepts_v2_12.md: C.6, C.10 and Chrome & Co.;
  - sources/gdd/appendix_d_era2_sandbox_content_v1.md: SB-009's EMP line (a grep hit at L273);
  - sources/story/story_plan_doc/doc04_narrative_rules.md: 19.4 rows 59, 97, 108, 123, 131, 132 and 143;
  - the GDD PDF, as text (p11's chrome line, s5's harpoons, the $50,000 skip-ad line, s9's cyberware trees).

### Verdict and lists
Verdict: REVISE
R-1 Field 19 uses Gate 11 sources that cannot hear chop-docs (B17, B6), adds an undefined source, and omits Gate 11's owning-gate facts (one kind, candidates, tree, free-tell sets, clock; A10 for Chrome & Co.).
M-1 The dial cycle cannot step a part from Stock to Eco at full Load, which 29.4 and field 10's dial budgeting need.
M-2 29.5 and field 10 misread the 2 s idle rule; Limb sheds 8, not 20, and ends near 40.
M-3 Field 28's overheat cannot happen: seven T1 jumps make at most 42 Heat.
M-4 Field 9's Rejection 9 needs a ninth point the field does not name.
M-5 Field 15's 4-point kit gap understates the whole-build maker spread (up to 16 Rejection or Load).
M-6 Field 11's hours do not follow from Gate 4 C's net-worth stages; state the assumptions.
M-7 The Governor's Shakes cut acts only if it is fitted at Habit 3 or more, which no gate rules.
M-8 Five tricks are counted, but the reflex booster's is unmarked, and the steel jaw's trick narrows Gate 6's.
M-9 Gate 3 searches are owed; record "reflex booster" as a near-hit; XO-04 against ED-040; XQ-48 as an XO row; notes at Gates 6, 8 and 10.
M-10 Gate 12 C marks are not entered, XG-004's owners lack Gate 29, and the Codes sheet entry is owed.
M-11 XQ-49 and XQ-51 are missing from the cross-thread file, XQ-50 and XQ-51 are unlogged, and the next-free-ID line is stale.
M-12 Rows 97, 131, 132 and 143 (19.2) are uncited, and the Death Ray is not marked pending Gate 22.
M-13 Followers' chrome price, its fate on a follower's death, crew chrome, and whether the chip counts toward spread are all unstated.
M-14 The Ex-Voto Wall's vault count, whether an Unblessed part can be installed, and the wall parts' resale family are unstated.
M-15 Minute one fails its 60 s at Chrome & Co. (one-day licensed install), and its Gate 5 T5 rep is unlinked.
M-16 Eight small undefined points: kill-switch trigger, Redline input, Burns stacking, losses of shelved parts and field cases, EMP radius, the unit of a maker's Heat, CHR field mapping, Strain decay.
