Reviewed commit: f17c12e0ebde2627366d775fa3b9bfe87914d808
Deliverable: gates/gate-32_juice_and_consumables.md
Critic: general-purpose, Opus 5.5, max effort, launched 2026-12-09T21:51Z
Started: 2026-12-09T21:50Z
Finished: 2026-12-09T22:34Z
Tool calls: about 126 (73 counted exactly in this context, including the hand-off; about 53 before a context summary, by that summary's own count)
Verdict: REVISE

### Criterion (1)
Met: no. Field 19 falls short of Gate 11's field-19 rule (R-2). The other 28 fields, C1 and C2 pass.

> E: gates/gate-32_juice_and_consumables.md L13: "B. The spec (Gate 2 template, fields 1 to 29)"
> E: gates/gate-32_juice_and_consumables.md L57: "buy one dose ($5k from the start cash's $1M: a cheap start, Gate 2 C1.4)"
> E: gates/gate-32_juice_and_consumables.md L70: "Sum of edges: 1.25 + 0.6 + 0.5 + 0.5 ="
> E: gates/gate-11_information_rule.md L399: "its candidates (at least 4; for a chain, at least 4 per link"

- **Template.** Fields 1 to 29 are all present and in Gate 2's order (L19 to L193).
- **Depth.** Each R-4 layer is concrete: a rule, a control, a number or a named item.
- **Field 19 (R-2).** It is short of what Gate 11 requires of every owning gate's field 19 (L399):
  - the subject's kind;
  - candidates as a district/area/site tree, with at least 4 per seeded choice;
  - every free tell, with the count that shows they never leave fewer than 4;
  - the sources and the highest rung each gives.

  The sellers' places, schedules and relocation sites are not written. So the template is not met in full.
- **C1 on field 8 alone: passes.**
  - Cues: seen (the white cap, the three-pocket belt with two medkits), heard (heartbeat and colour bloom; the drain, ragged breath and stumble) and spoken (Tilly).
  - Inputs: one press, out of field 6's three.
  - Visible failure: dose early and the stumble lands mid-fight.
  - Cheap start: $5k of $1M.
  - Pull back: a seller and a place. Its rung label is M-6.
- **C2 on field 10: passes.**
  - With the stats struck, four skills remain: Surge timing, Tolerance discipline, the band-room read and the rival's crash.
  - Each is converted to ERP (Gate 6 rating points held over the deciding window).
  - The sum, 2.85 ERP, is above field 15's in-bracket gap of 2.0. Field 15 also derives that gap correctly from Gate 6 C.6: the trick and the gear share the same 20 KR.
  - Two conversions are shaky (M-2, M-3). Even with skill 3 struck, the sum is 2.35.

### Criterion (2)
Met: no. R-1, R-2 and R-4 leave rules a programmer cannot build. R-3 and R-5 contradict passed gates.

> E: gates/gate-32_juice_and_consumables.md L143: "a base's consumable stash taken in a raid is goods, an entry at counter price through A3's meters"
> E: gates/gate-32_juice_and_consumables.md L132: "in its district for relocation. Era 2 only."
> E: gates/gate-32_juice_and_consumables.md L249: "3 for everyone. Chrome adds: a reinforced spine +1 (any item)"
> E: gates/gate-32_juice_and_consumables.md L180: "They drop into the third belt pocket beside two free medkits."
> E: gates/gate-32_juice_and_consumables.md L219: "lot's Surge is at most 90%. So no lot beats Bates on every axis"

Most of the gate is precise enough to build and tune:
- C1: Surge, Crash, Tolerance and chaining, with lengths per point and a cap at 2 banked Crashes (L204), so chaining cannot loop.
- C2: the lot draw, with per-seller kick odds and ranges.
- C3: Habit's steps, the Shakes and three priced exits.
- C7.2: the sanctioned test window and the ban.
- Field 14 and D: the prices.

What cannot be built from the text:
- **The raid take (R-1).** No catalogue row, colour, cap, or value for lots that have no counter price.
- **The sellers (R-2).** No candidates, no schedule, relocation among only three sites, and a web channel with no rules.
- **The belt (R-4).** What a slot holds; field 8 shows one item per pocket and field 28 two.

Smaller gaps:
- Kolb's lean cannot draw a legal Bonus lot (M-7).
- The Governor at Habit above 2 (M-10).
- Tilly's discount, Scrubber against banked Crashes, and the pump's Low setting (M-18).

### Criterion (3)
Met: no (R-6).

> E: gates/gate-32_juice_and_consumables.md L336: "copies the marks into the register, since this gate edits no other file"
> E: gates/gate-12_foundations_integration.md L159: "From Gate 13 on, a gate that owns a row marks its part done in this table"
> E: gates/gate-12_foundations_integration.md L240: "XG-067 | Bates Juice | 32 | — | Solo; goods"

Gate 12 C names Gate 32 as owner of two rows only, XG-067 and XG-068. I checked every row for 32 alone and inside a range.

Both rows are covered:
- XG-067 in C1, C3 to C5, C7, D, and fields 4 and 23.
- XG-068 in C2, C7, D, and fields 4, 17, 19 and 23.

S3 also requires each row to be "marked done in the register". Gate 12 C is that register, and its rule (ED-226) is that the owning gate marks its own part there. Both rows still show "—" in the done-where column. The gate marks them only in its own section G and defers to Gate 34 with no logged decision.

### Criterion (4)
Met: yes, with Minor findings M-1, M-2, M-4, M-5 and M-6. One step depends on R-4.

> E: gates/gate-32_juice_and_consumables.md L188: "Juice (pump-stored, setting Manual), Plumb Drops, one trauma kit"
> E: gates/gate-32_juice_and_consumables.md L182: "He uses a medkit (instant: bleed stops, health to 100)."
> E: gates/gate-32_juice_and_consumables.md L184: "At a bar on the way, he asks about cheap Juice (Gate 11 B2, bar talk asked)"
> E: gates/gate-11_information_rule.md L289: "At trust 4 or more the bartender gives P3."
> E: gates/gate-07_player_in_era2.md L109: "Bleeds 1 health a second until bandaged (a medkit); then maximum health"

Both walkthroughs are attached, timed and step by step, and both show the layers:
- **Field 28** runs:
  - the cue;
  - the buy;
  - the dose, the Surge and the Crash;
  - a real decision (chain or medkit);
  - a lead in the Lead Book;
  - the pull back.
- **Field 29** shows:
  - all four skills;
  - two customizations (the preset and the pump setting);
  - lot reading, a seller's lean, a relocated seller found by tip and tell, and a buy-out inside the 20-dose cap;
  - the Habit budget.

Its lot figures check against the ranges:
- Kolb at 120%/150% with Fizz.
- The Twins' Bonus lot at 85%/90%, which fits ED-254.
- $1.35k after the 10% discount.

Five steps break a rule stated elsewhere:
- Two tricks in a street final (M-1).
- "The trick costs him no gear" (M-2).
- "Three in-game hours" (M-4).
- Health to 100 after a torso gunshot (M-5).
- P3 from a Day-1 bartender (M-6).

Each rule is clearly written where it lives, so fixing the walkthrough changes no later gate's build. Step 2's two doses in one pocket waits on R-4.

### Criterion (5)
Met: yes

> E: gates/gate-32_juice_and_consumables.md L162: "Row 131's limit holds: no Era 1 line or scene the sandbox writes shows Juice used, sold or made"
> E: gates/gate-01_sandbox_baseline.md L128: "no Era 1 line or scene shows it used, sold or cut into product"
> E: gates/gate-32_juice_and_consumables.md L42: "Era 1: Nothing. Postgame: named with row 131. Era 2: Found (E2-3)."

**Row 131's Era 1 limits (Gate 1 B):** at most Rumour, unseen in the locked cleanrooms, and never shown used, sold or cut into product. Field 23 meets them:
- It puts no Juice, seller, belt, raid, Patient Circle or tonic before Day 1.
- It writes no Era 1 rumour, since rumours are the story's (Gate 8 A2).
- In the postgame it keeps Juice to PG-03.L2's named sight and registers no seller subject.

**Row 132** is Nothing in Era 1.

Two more Era 1 calls are right:
- The gate declines SB-058's "belt could stand in Era 1", with its reason (Gate 8 A4).
- MI-150's hall is World in Era 1, selling ordinary herbs, with no system on it.

### C0 (a)
Met: yes

> E: gates/gate-32_juice_and_consumables.md L59: "Two sellers found by rumour, a lot book of 5 lots, each seller's lean known."
> E: gates/gate-32_juice_and_consumables.md L107: "a steady S1 fighter spends about $30k an hour (2 doses, 2 belt items), 10% to 20% of Gate 4 C's S1 rates"

Every R-4 layer is concrete:

| Layer | Where | What makes it concrete |
| --- | --- | --- |
| Minute one | Field 8 | Cues, one key, $5k |
| Hour ten | Field 9 | Two sellers, 5 lots, a Coolant Shot in place of a medkit, Habit 2 |
| Hour fifty | Field 10 | Four skills in ERP |
| Customization | Field 12 | Slots, four presets, grade, seller and lot, pump setting, a way off; looks with no stats |
| Stakes | Field 13 | The Crash, the raid fine, the sanctioned ban, the death drop |
| Money | Field 14 | A full ladder, upkeep, big purchases, a start kit |
| Links | Field 22 | Twelve systems, each with its gate |
| Era 1 | Field 23 | Nothing before Day 1 (criterion 5) |

Two figures inside the layers are wrong: hour ten's five lots and the upkeep share (M-8).

### C0 (b)
Met: no. The gate contradicts six passed-gate rules with no conflict-register entry or logged decision (R-1 to R-6).

> E: gates/gate-09_multiplayer.md L691: "One wall item (prize or head mount); one captive, two held at most"
> E: gates/gate-06_stats_kit_rating.md L148: "Tricks: every gear effect that is not a rating point (ED-123)"
> E: gates/gate-10_item_database.md L271: "Never sold for no-cash prizes (I14), consumables and services"
> E: sources/map/map_idea_ledger.md L2500: "No Bates Juice here. Chinatown is Red Lotus ground (FG-46)."

**Story canon holds.**
- Rows 131 and 132 and GDD 10.1 are followed: a surge, then a crash; bootlegs in the Tweakers, Alpha Swole, the Smelter Pit and the hit squads, with NPCs dosing too (C1.7).
- Gill never appears, and Tilly is XO-23's.

**The map holds.**
- MI-150's canon check ("No Bates Juice here") is kept: the tonics are their own line, with no Tolerance or Habit.
- MI-006's Cold Row is used as an Era 2 pitch.

**Rachel's rulings hold**, apart from the voice point (M-17).

**Passed gates do not.** The gate contradicts six passed-gate rules:
- Gate 9 E2 and A3: a raid takes only cash and one wall item (R-1).
- Gate 11 A6 and its field-19 rule (R-2).
- Gate 6 C.6, the trick rule, and the adopted SB-058 (R-3).
- Gate 7 D1's carry table (R-4).
- Gate 10's consumable resale (R-5).
- Gate 12 C's register rule (R-6).

### C0 (c)
Met: yes

> E: gates/gate-32_juice_and_consumables.md L42: "Era 1: Nothing. Postgame: named with row 131. Era 2: Found (E2-3)."
> E: gates/gate-01_sandbox_baseline.md L128: "no Era 1 line or scene shows it used, sold or cut into product"

The gate places every GDD item it touches by DOC-04 row and era:
- Fields 4 and 23 carry rows 131 and 132 with each era's state.
- Every D row carries its xg_rows, doc04_row and era_2.
- The tonics carry row 71 (XG-033).
- Medkits and drugs stand under XG-067's counter (ED-190; XQ-55 asks whether they get their own row).

Nothing above the Era 1 line is shown in Era 1 (criterion 5).

### C0 (d)
Met: no. This fails only through R-5's resale. The prices and ranges otherwise match.

> E: gates/gate-32_juice_and_consumables.md L289: "D1 (Bates counter) | Store-new 70%"
> E: gates/gate-04_economy_model.md L157: "A13 30%, A12 20%, A15 20%, A16 20%, A03 10% | $109k"
> E: gates/gate-06_stats_kit_rating.md L384: "priced on the C.6 family; off in sanctioned brackets (C.6)"

**Prices match Gate 4 (checked against its rows):**
- Juice is $5k, SB-055's placeholder.
- Reserve is $25k and Executive $100k, matching F001 and F002.
- Bootleg is 30% of the counter price, $1.5k.
- The 10% seller discount ($1.35k) sits inside I6's 25% cap.
- The Step-Down Plan from Habit 5 is 5 × $250k = $1.25M.
- At S3, three Executive doses an hour ($300k) are 6% to 7% of $4.05M to $4.9M, as stated.

**Ranges match Gate 6 G:**
- Juice's +1.5/−1 and Plumb Drops' +1 sit inside the 2-point bound.
- A competitor carries one trick.
- The sanctioned test makes tricks off.

**ED-256 is logged and fits.** It moves doses off "priced on the C.6 family". That matches Gate 6 G's own per-use consumable rows (safari consumables, Citizen Strike charges); M-14 asks for a Gate 6 note.

**Wrong figures:**
- **Upkeep share.** $30k an hour is 16% to 28% of Gate 4 C's S1 style rates, not 10% to 20% (M-8).
- **Lot timing.** Five lots from two sellers cannot come by hour 10 (M-8).
- **Skill 1's naive case** (M-3).

**R-5:** the resale value contradicts Gate 10, the earlier gate that sets this very item's resale.

### C0 (e)
Met: yes. No name is believed to be a real mark. The record is Minor (M-16).

> E: gates/gate-32_juice_and_consumables.md L168: "The web searches of C1.1 to C1.5 (drug and supplement brands, Gate 3 C2's class for Gate 32) were"
> E: gates/gate-03_originality_bible.md L147: "Drug brands and generic names used as brands, supplement lines (Gate 32)"

**The Fix-line renames are done.**
- "Easy Off" became the Bates Step-Down Plan.
- "Juice Club" became the Bates Patient Circle.
- "Steadies" became Plumb Drops.
- "Second heart" is not used.

**The screen.** The author left Gate 3 C1.1 to C1.5 open, so I ran them myself. Some searches ran before a context summary and their result links were not kept; those since are listed in What I read. I screened the gate's new names against:
- drug and supplement brands;
- famous marks in any trade;
- game items in the genre's best-sellers.

The names screened:
- People: Prudence Vashti-Lind, Pinky Ruiz, the Brask twins (the Lighthouse Twins), Brenna Kolb, Sparks Quillon, Corliss, Dr. Wai.
- Products and programmes: Plumb Drops, the Step-Down Plan, the Patient Circle, Brand Enforcement, Reserve, Executive.
- Carried from SB-056 and SB-058: Gristle, Coolant Shot, Scrubber, Static Tab, Fizz, Glow, Lag, Bonus.

**Result.** I found no real mark, model or game-item name among them. Two near-hits are recorded in M-16:
- **Wai Sang Tong**, the map's name, which differs by one word from a listed Hong Kong herbal-medicine brand.
- **Surge**, a soft-drink mark, used here as row 131's own common noun.

### C0 (f)
Met: yes. The voice point is Minor (M-17).

> E: gates/gate-32_juice_and_consumables.md L166: "dependence is a game meter with exits; no real drug, dose or method is named"
> E: 00_program.md L40: "the criminals curse and are not sanitised (D-71)"

Field 24 covers each limit:
- No minor at a counter or seller, and no item used on or shown with a minor.
- Stein Island is never involved, and Gill is never there.
- Troop 66 is excluded.
- Real people stay the story's.
- Era 1 is field 23.

**Satire** runs both ways: Bates, Tilly, the bootleggers, gym culture and folk medicine are all roasted.

**No real substance, dose or method is described.** The gate rightly declines to write MI-150's real animal-part ingredients and holds the map ledger's own flag for Rachel (XQ-57) instead of cutting it (D-58).

**Voice.** The four sellers' lines are rude and distrustful but never curse. That falls short of D-71's voice (M-17).

### C0 (g)
Met: no. SB-058's adopted competition rule is changed for medkits without a record (R-3).

> E: gates/gate-32_juice_and_consumables.md L33: "Carried with every Fix: instants never end a running item (C4.2); Steadies renamed Plumb Drops"
> E: working/ideas_session3.md L159: "any belt item is the competitor's one trick in a street bracket"
> E: working/sandbox_idea_ledger.md L380: "every item is paid and counts as the one street trick"
> E: 04_decisions_log.md L297: "MI-150 carried as rules; its forty recipes held for later"
> E: gates/gate-01_sandbox_baseline.md L518: "The Thousand Drawers | 32 | Adopted, held for later"

| Idea | Fix lines carried | What is wrong |
| --- | --- | --- |
| SB-055 | The pump fires on a down and never revives (C5, ED-264); "before the second heart" is dropped. Tolerance decay is changed and marked (ED-252) | Nothing |
| SB-056 | A fixed lean per seller (C2.2); the tag check is removed (ED-255); a Bonus lot's Surge is capped at 90% so no lot beats Bates (ED-254) | Turning the fine into a choice (ED-259) is logged but not marked Changed in field 3 (M-15) |
| SB-057 | Both renames done; the Governor goes to Gate 29 | Nothing |
| SB-058 | Instants never end a running item; Steadies is renamed | The pitch says every belt item is the one street trick and is banned in sanctioned play, and all three critics agreed. C4.4 and C7.2 exempt medkits and trauma kits with no decision, while field 3 says "Carried with every Fix" (R-3) |

**Other ideas:**
- SB-059 is named for Gate 34, and each item carries its effect type (ED-251).
- SB-061 lands in Gates 29 and 34, not here. The gate still considers it and records why it is not used (ED-262).

**Map ideas.** MI-150 is the only map idea Gate 1 E lands here.
- It is carried as rules with all three Fix lines met: a third herbalist, not MI-042's stall and not MI-044's clinic (C6).
- Its forty recipes are held under Rachel's steer, with a reason (ED-261).
- Map ideas whose own "Where it lands" says "Gates 32" (MI-007 and others) name map gates. Those with a "Sandbox Gates" clause name other sandbox gates.

### C0 (h)
Met: yes. Missing records are Minor (M-15).

> E: gates/gate-32_juice_and_consumables.md L332: "MI-150's endangered-animal ingredients: keep, reshape or drop?"
> E: CROSS_THREAD_QUESTIONS.md L3: "Every question this program would have sent them goes here instead."
> E: gates/gate-32_juice_and_consumables.md L328: "Answered by Gate 29 7.5 (written the same day)"

**In the gate itself, nothing that waits on Rachel or a thread is shown as decided.**
- XQ-57 is held with Rachel, through the map thread, and nothing about it is written.
- The Shakes are proposed to Gate 7 (ED-257, XQ-54).
- Police joining raids is left to Gate 45 (XQ-56).

**Records are missing (M-15).**
- None of XQ-53 to XQ-57 is in the decisions log.
- XQ-57 is not in the cross-thread file, which is where every question for the threads goes.
- XQ-53 is shown as answered by Gate 29, an unreviewed sister gate, while line 9 calls Gate 29 unwritten.

### C0 (i)
Met: no. See R-1 to R-6.

> E: gates/gate-09_multiplayer.md L91: "Every way value moves because of another player is one of these rows"
> E: gates/gate-07_player_in_era2.md L333: "One sidearm, one melee weapon, up to four throwables"
> E: gates/gate-32_juice_and_consumables.md L9: "Gates 29, 31 and 34 are unwritten"

**Unlogged changes to passed gates:**
- **Gate 9's raid take (R-1).** A raid may now carry off a stash, which E2 does not allow. A3's closed catalogue gains no row.
- **Gate 11's field-19 floor (R-2).**
- **Gate 6 C.6's trick rule (R-3)**, for medkits.
- **Gate 7 D1's carry table (R-4).** The belt is added to it.
- **Gate 10's resale rule (R-5).**
- **Gate 12's register (R-6).**

**Logged decisions.** ED-250 to ED-264 are applied as logged. None of them breaks a passed gate on its own, though three need notes (see Earlier passed gates still stand).

**Pending sources.**
- Gates 29, 31 and 34 are marked pending.
- Gate 29 is in fact written (version 1, unreviewed), and XQ-53 cites its numbers (M-15).

### C0 (j)
Met: yes

> E: gates/gate-32_juice_and_consumables.md L46: "Rachel named no reference for consumables (R-5)."
> E: gates/gate-32_juice_and_consumables.md L141: "None: consumables are not a competition (roadmap C0 j)."

- **Reference.** Rachel named no reference for consumables, so no feel is owed. The gate records the genre conventions it echoes and names nothing from any game (field 5).
- **Broadcast.** Consumables are not a competition under the roadmap's definition, so no broadcast list is owed.
- **Cues offered.** Field 20 still gives Gate 74 and the game gates three cues: the commentator's dose call, the crowd counting down a Surge, and the Crash-stumble replay.

### C0 (k)
Met: yes

> E: gates/gate-32_juice_and_consumables.md L166: "never sells, carries, uses or is targeted by any item here; no scout is shown dosed"

Troop 66 can compete in contact sub-games under XQ-11's working assumption, so a trick rule touches it. The gate keeps every item away from scouts and rules that a scout's trick is never a consumable. That fits ED-011 and R-8: no scout is hurt or dosed.

### C0 (l)
Met: yes

> E: gates/gate-32_juice_and_consumables.md L170: "Riding out Habit is playing anything. Filling Wai's drawers is exploring for named ingredients"

No loop here is busywork:
- Buying is one counter stop, or a seller visit that is play: finding, trust, raid risk.
- Presets swap in one press.
- Chrome meds are drawn with upkeep.
- Habit falls while the player does anything at all.
- Wai's drawers are an exploration loop, paid off by tonics no counter sells.
- The lot week is counted in hours of play, so it costs every style the same (ED-228).

### Required corrections
R-1. **A raid now takes consumables, against Gate 9.**
- **What the gate says.** Field 21 makes "a base's consumable stash taken in a raid" a goods entry at counter price through A3's meters (L143). C2.5 lets a feud raider take a bought-out lot (L233).
- **What Gate 9 says.** E2's "What can be taken" is cash from the safe (X4) and one wall item (X5 or X14). Equipment is wrecked, never carried off (Gate 9 L490, L691). A3's catalogue is closed: every way value moves between players is a row, and a later gate adds a row, never an exemption (Gate 9 L91). Gate 32 is not among the gates named to extend it.
- **What is missing.** The gate adds no X row, no colour, no per-event cap and no logged decision (ED-260 covers belts only). Bootleg lots and tonics have no counter price at all; they are "Never sold" in D.
- **Why Required.** Gate 9's raid and feud-raid builds and Gate 34's integration would each build a different raid.
- **A fix must show one of these:**
  - stashes cannot be taken, wrecked or untouched as E2 has it; or
  - a logged decision amending E2, with a new catalogue row: from and to, colour (dirty, I8), meters, per-event cap, a value for lots and tonics, and a Gate 9 note for Gate 34.

R-2. **The bootleg sellers are not written as Gate 11 subjects, so the supply side cannot be built.**
- **What the gate says.**
  - Field 19 calls the sellers Person subjects "(a schedule: where, when, in what weather)" that become Relocators (L137).
  - Field 17 fixes one pitch per seller: Pinky's chest "between the meat lockers", the Twins' pilot boat, Kolb's gym door, Quillon's pit gate.
  - Field 18 gives "three or more alternative sites in its district for relocation" (L132).
- **What Gate 11 asks.**
  - A Person keeps a seeded weekly schedule of 2 to 4 places by time of day and weather (Gate 11 L120).
  - Field 19 must give the candidates as a district/area/site tree (at least 4 per seeded choice; for a moved store, at least 3 districts with at least 4 sites in each), every free tell, the sources and each one's highest rung (L399).
  - Free tells may never leave fewer than 4 candidates (L140). Each seller's district is public lore here, so three alternative sites leave 3.
  - A fixed place is allowed only if declared guide-able by design, through the owning gate's field 19 with its reason (A10, L192). ED-221 puts these per-subject counts in this gate's field 19.
- **Scripted leads.** Prudence's line and the bar line in field 28 name Cold Row, the cooler and the time in every save. They are fixed free tells, labelled P2 and P3 without the live-set rung test.
- **The web channel.** D sells bootleg doses on the Web ("None (seller) and Web", L292, L296). Fields 19 and 22 say only that web boards carry rumour-grade listings (L156).
- **Why Required.** The map thread (Gate 93's requests), Gate 11's engine, Gate 89's web store and Gate 34's field-19 check would each build something different.
- **A fix must show, for each seller:**
  - the subject kind, and when it switches from Person to Relocator;
  - the candidate tree, with at least 4 per seeded choice. For relocation, at least 3 districts with at least 4 sites in each, or a logged reason to stay in one district with at least 4 sites and the A6 count;
  - the schedule;
  - every free tell, scripted lines included;
  - the sources, with each one's highest rung;
  - any fixed pitch declared guide-able by design, with its reason.

  It must also say whether bootleg doses are sold on the web. If they are, it must give which seller's lot, the price, the delivery and the raid exposure. If not, `sold_where` must say so.

R-3. **Medkits are taken out of the trick rule with no decision.**
- **What the gate says.** C4.4: "never tested, never tricks" (L263). C7.2: "Medkits are not tested".
- **What the passed gates say.** Gate 6 C.6 makes every gear effect that is not a rating point a trick: one in a street bracket, off in sanctioned ones (Gate 6 L148). SB-058, as adopted, says "any belt item is the competitor's one trick in a street bracket; sanctioned brackets test and ban them" (ideas L159), and all three critics voted on exactly that (ledger L380 to L382).
- **What is missing.** No ED covers the change, and field 3 still says "Carried with every Fix" (L33). As written, a sanctioned or street competitor can heal +40 health, or to full, mid-round, once per filled pocket, outside the 2-point bound. C4.4 rules only on healing between rounds.
- **Why Required.** Every competition gate on the roadmap's list (9, 51, 52, 55 to 62, 66 to 73 and 75) would build healing differently.
- **A fix must show one of these:**
  - medkits are tricks as SB-058 has it; or
  - a logged decision that they are not, with a rule that bars belt healing inside a round (or bounds it inside Gate 6's 2 points), and SB-058's row marked Changed.

R-4. **The belt's capacity is undefined, and the belt is not placed in Gate 7's carry table.**
- **What the gate says.** C4.1 gives "3 for everyone", +1 for a reinforced spine and +1 for the pump, maximum 5 (L249). It never says what a slot holds.
- **The walkthroughs disagree.** Field 8 shows one medkit per pocket (L55). Field 28 drops two Juice into one pocket (L180). Field 26's "choice, not stockpile" needs a limit to mean anything.
- **What Gate 7 says.** Gate 7 D1, passed, lists what is carried on foot. The belt there holds "One sidearm, one melee weapon, up to four throwables", and the pockets hold one small item (Gate 7 L332, L333).
- **What else is missing.** D sets no `carry` value (Gate 10 L298), and Gate 10's own sample row has the dose in Pocket. SB-058's area is "combat consumables and carry limits".
- **Why Required.** Gate 34's carry limits, the arms gates refining slots "inside these limits", and each game gate's healing count would build differently.
- **A fix must show:**
  - what one slot holds (one item, or a stack of N of one kind);
  - where the belt sits in Gate 7 D1, with a logged decision and a Gate 7 note if it adds a carry row;
  - the `carry` value for every CNS row;
  - fields 8, 28 and 29 brought into line with it.

R-5. **Consumable resale contradicts Gate 10.**
- **What the gate says.** D gives Bates doses, medkits and the five drugs `resale` "Store-new 70%" (L289 to L295). Field 16's anti-farming argument rests on that (L111).
- **What Gate 10 says.** Its schema rule is "Never sold for no-cash prizes (I14), consumables and services" (Gate 10 L271). Its passed sample row CNS.JUC.0001 has resale Never sold (and cash Any cash) in the workbook.
- **What is missing.** No logged decision.
- **Why Required.** Whoever builds sell-back (the fences and stores, and Gate 92's simulation) would add consumable resale.
- **A fix must show one of these:**
  - `resale` Never sold on every CNS row, with field 16 restated; or
  - a logged decision amending Gate 10's consumable rule, with its anti-farming check (looted or raided doses at 70%).

R-6. **S3 is not met: the register is not marked.**
- **What S3 asks.** Each owned row must be "marked done in the register" (roadmap L55). Gate 12 C is the live register, and from Gate 13 on the owning gate marks its part there (Gate 12 L159; ED-226).
- **What the gate does.** XG-067 and XG-068 still show "—" in the done-where column (Gate 12 L240, L241). The gate marks only its own section G and defers to Gate 34 "since this gate edits no other file" (L336). No logged decision covers that.
- **Why Required.** No build depends on the mark. But S3 is this gate's acceptance criterion, and a criterion is never lowered to pass a gate (program section 3, step 7).
- **A fix must show one of these:**
  - "Gate 32" in Gate 12 C's done-where cell for both rows; or
  - a logged decision moving the mark to Gate 34, amending ED-226.

### Minor findings
M-1. **Two tricks in a street final.** Field 29's "Final" preset carries Juice and Plumb Drops into a street dojo final (L188), but C7.1 says a competitor carries one (L277; Gate 6 C.6). Why Minor: the rule is clear, and only the walkthrough breaks it. Fix: carry one trick.

M-2. **"The trick costs him no gear" is wrong (field 29 step 2, L189; skill 3).**
- The bracket is 20 KR wide (the in-bracket gap is 2 points, and 10 KR is a point), so 20 KR under the top is the floor.
- There the fighter fields 2 points less gear than a band-top rival. That is the same as dropping 20 KR at the top, so the step shows no edge.
- Skill 3's +0.5 can only come from not carrying Juice when its 1.5 misses the window.

Why Minor: the C2 sum stays above 2.0 with skill 3 struck (2.35). Fix: restate the step and skill 3's reason.

M-3. **Skill 1's naive case does not match ED-263's bout.**
- At Tolerance 0, a dose at the bell runs Surge from 0 to 90 s and the Crash from 90 to 210 s, so the 120 to 180 s window is all Crash (−1), not half (L61, L65).
- The edge is then 2.5, not 1.25.
- "Bouts end at varying times" is not part of the placeholder.

Why Minor: the sum clears 2.0 either way. Fix: derive the case from the stated bout, or state the spread of bout lengths used.

M-4. **"In-game hours" should be hours of play (L66, L190).** Under ED-252, Tolerance falls 1 per 20 minutes of play. Three in-game hours is 7.5 minutes of play: no step at all. Clearing Tolerance 6 takes two hours of play. Fix: write "hours of play".

M-5. **Health cannot reach 100 there (field 28 step 4, L182).** A medkit gives +40 (L255), and Gate 7 B3's torso gunshot cuts maximum health by 20 (Gate 7 L109). Fix: +40, with the bleed stopped.

M-6. **Rungs in field 28.**
- Asked bar talk gives P2 below trust 4, and contacts start at 1 (Gate 11 L289; ED-192), so step 6's P3 from a new bartender on Day 1 is not available.
- Prudence's P2 names Cold Row, a 400 m alley across three map areas (map ledger MI-006), not one area.

Fix: take the rungs from R-2's tree and Gate 11's trust levels.

M-7. **Kolb can never draw a legal Bonus lot (C2.1, L219, L227 to L228).** Kolb's Surge range starts at 100% and Pinky's at 90%, and each has a 10% Bonus kick. A Bonus lot's Surge is at most 90%. Fix: give the draw order (kick first, then Surge clamped), or set those Bonus odds to 0.

M-8. **Two figures that do not add up.**
- **Upkeep share.** $30k an hour is 16% to 28% of Gate 4 C's S1 style rates ($192.5k, $152.5k, $109k), not "10% to 20%" (L107; Gate 4 L157).
- **Five lots by hour 10** (L59, L78). Each seller has one lot per 7-hour week (L231), so two sellers show at most four lots before hour 14.

Fix: restate both.

M-9. **Cash colour for Bates goods.**
- Gate 4 B lists "Bates's own goods (the SmartShot)" among clean-cash buys (Gate 4 L49).
- D sells doses, medkits and drugs for any cash. That follows Gate 10's passed sample row (cash Any cash).

Why Minor: the later passed gate already sets Juice at any cash. Fix: one line naming the exception, for Gate 34's note.

M-10. **The Governor never lowers Habit.**
- "Habit cannot rise above 2" (L245) never brings down a Habit already at 3 to 5, yet C3.3 lists the Governor as a way off (L243).
- Gate 29 reads "Habit never above 2" and adds a Shakes cut by tier that matters only if Habit can exceed 2 (Gate 29 L93).

Why Minor: Gate 32's own rule is literal and buildable. Fix: say what installing at Habit 3+ and removing the part do, and align the wording with Gate 29.

M-11. **Belts across worlds and deaths.**
- ED-260 says the belt travels and lots belong to their world (L143, L318). It does not say what happens to a lot's doses on a belt in another world.
- Field 13 sends the belt into Gate 7 B4's death drop, which is "for anyone to take (gangs, invaders, passers-by)" (Gate 7 L145; L89). But field 21 says no player loots a belt.

Fix: doses travel and the lot-book entry stays in its world; a dropped belt is taken by NPCs only, with a Gate 7 B4 note.

M-12. **Two Gate 7 and Gate 9 points.**
- The pump's 45 s down (L267, ED-264) changes Gate 7 B2's 30 s (Gate 7 L93). Field 22's Gate 7 row omits it, and no Gate 7 note is asked for.
- Field 21 cites Gate 9 C3 for "it heals, never lifts", which Gate 9 C3 does not say (Gate 9 L361).

Fix: add both.

M-13. **D's labels.**
- "None (seller) and Web" (L292, L296) is not a Gate 10 `sold_where` value.
- The tonics' token "PENDING:G32" (L297) names this gate, though C6 hands the recipes to row 71's owners, Gates 89 and 53 (Gate 12 L205).

Fix: use Gate 10's values and name the owning gate in the token.

M-14. **ED-256 asks for no Gate 6 note.** It moves doses off Gate 6's "priced on the C.6 family" (C.6 and G, Gate 6 L384). The reading fits G's own per-use consumable rows, but its revisit names only Gates 34 and 92. Fix: ask Gate 34 for the Gate 6 note.

M-15. **Records.**
- XQ-53 to XQ-57 are not in 04_decisions_log.md, and XQ-57 is not in CROSS_THREAD_QUESTIONS.md.
- XQ-53 is shown as answered by Gate 29 7.5 (L328), while L7 says Gate 29 is cited only as the part's writer and L9 calls it unwritten.
- Field 3's SB-056 row says "Carried with every Fix" although ED-259 changes the fine; SB-055's row marks its own change.
- The R-10 placeholder line is missing at the top (Gate 7 L28 shows the form).

Fix: log the questions, mark Gate 29's figures pending, mark the change, and add the line.

M-16. **Originality record.** C1.1 to C1.5 are left open (L168). My screen found no real mark. Two near-hits should be recorded:
- **"Wai Sang Tong"** (MI-150's map name, carried here). It is one word away from Wai Yuen Tong, a listed Hong Kong herbal-medicine brand in the same trade. It is not one letter or one sound away, and its shared words are a surname and the generic "Tong".
- **"Surge"**, a soft-drink mark, used here as row 131's own common noun ("surge and crash").

Fix: record the screen in field 24, and pass the Wai Sang Tong near-hit to the map thread with XQ-57.

M-17. **Voice (R-8, D-71).** The criminals curse and are not sanitised (00_program L40). The four sellers' twelve lines (L121 to L124) are rude and distrustful, but none curses. Why Minor: these are sample lines, and no rule, number or build changes. Fix: rewrite them in D-71's voice.

M-18. **Small undefined terms.**
- Tilly's "first-timer discount" (L54) has no figure, and field 28 pays full price.
- Scrubber's "End a Crash now" (L260) does not say whether the Crashes banked under C1.4 are cleared.
- The pump's Low setting, "in a fight", is undefined.

Fix: one line each.

### Optional
- O-1. GDD 10.1 gives the Surge taser immunity, delayed bleedout, bone-cracking melee and slowed perception. One of these per grade (or per lot kick) would give grades a feel beyond length. The pump's longer down already echoes "delayed bleedout".
- O-2. Make the unpaid Brand Enforcement fine's +50% apply to the Step-Down Plan too. A bootleg-only user who never visits the counter then still feels it when trying to quit.
- O-3. A short table of NPC dose tells by faction (hit squads, Alpha Swole) would hand Gate 27 and the game gates C1.7's opening ready-made.

### Earlier passed gates still stand
- **Gate 1 (register):** stands. Rows 131 and 132 are carried with their Era limits (criterion 5). MI-150 is carried as Gate 1 E lands it.
- **Gate 2 (template):** stands. Field 19 is short, but that is R-2's Gate 11 content.
- **Gate 3 (names):** stands. No new name fails. The near-hits are M-16.
- **Gate 4 (economy):** stands. Prices fit F001, F002 and I6. The Bates cash-colour exception follows Gate 10 (M-9).
- **Gate 5 (tracks):** not touched beyond store rep under I6.
- **Gate 6 (stats, kit, tricks):** stands once R-3 is fixed. The fixed Juice profile (ED-250) and the one-trick rule keep every item inside 2 points. ED-256's per-dose pricing matches G's per-use consumable rows; a note is asked in M-14.
- **Gate 7 (player):** stands once R-4 is fixed. Three logged changes need notes at Gate 34:
  - ED-264's 45 s down against B2's 30 s (M-12).
  - ED-260's "never looted" against B4's "anyone to take" (M-11).
  - ED-257's Shakes, proposed for the B3 table and owned by Gate 7 (XQ-54).
- **Gate 8 (Era line):** stands. Day 1 at the counter (B3), Found street supply, no rumour (A2).
- **Gate 9 (multiplayer):** broken by R-1. ED-260's travelling belt narrows A3's "goods stay in their own world", but it is logged, and it moves no value between worlds, since belts are never looted and a medkit used on a partner is the user's own consumption. So the one-door rule holds. A Gate 9 note is due at Gate 34, as ED-260 says.
- **Gate 10 (items):** broken by R-5 (resale). Two other points:
  - D's trick field rightly follows Gate 6 C.6, where Gate 10's sample row had NONE. Gate 34 should note it.
  - `sold_where` and the PENDING tokens are M-13.
- **Gate 11 (information):** broken by R-2.
- **Gate 12 (integration):** R-6 (register).
- **Gate 29 (unreviewed, agreement only):** they agree on:
  - Rejection (Surge reads 0, Crash ×1.5, Habit −1 per step on a 12-point limit);
  - the Heart and lungs slot holding the pump or the Governor;
  - the pump never reviving;
  - the spine and pump each adding a pocket.

  They differ on the Governor's wording and Gate 29's Shakes cut (M-10).

### What I read
All repository files were read at commit f17c12e (the working tree matches it for these files):
- **The brief and the checker:** `reviews/gate-32/brief_a1.md`; `tools/check_gates.py`.
- **Program files:** `00_program.md` (sections 2, 3 and 7); `01_roadmap.md` (C0, the spec acceptance and entry 32); `04_decisions_log.md` (ED-250 to ED-264, and ED-011, 118, 121, 124, 128, 130, 189, 190, 206, 210, 212, 221 to 229, 233 to 235); `CROSS_THREAD_QUESTIONS.md`; `PATHS_IN_THIS_REPO.md`.
- **The deliverable:** `gates/gate-32_juice_and_consumables.md`, in full.
- **Passed gates:**
  - `gates/gate-01_sandbox_baseline.md` (B rows 131, 132; E)
  - `gates/gate-02_pillars_and_template.md` (B, C)
  - `gates/gate-03_originality_bible.md` (A1, A2, A5, C1 to C3, XO-23)
  - `gates/gate-04_economy_model.md` (A, B, C, D, F, I, J)
  - `gates/gate-06_stats_kit_rating.md` (A, B, C.1 to C.6, D.6, D.9, G)
  - `gates/gate-07_player_in_era2.md` (B2 to B4, C5, D1, D2, F)
  - `gates/gate-08_era_line.md` (A2, A4, B3, C)
  - `gates/gate-09_multiplayer.md` (A2, A3, B2, C3, E2)
  - `gates/gate-10_item_database.md` (A1, A2, A7, B, D) and `gates/gate-10_item_database.xlsx` (row CNS.JUC.0001)
  - `gates/gate-11_information_rule.md` (A1 to A11, B1, B2, C, D4)
  - `gates/gate-12_foundations_integration.md` (C, F)
  - `gates/cross_system_table.md` (XL-008, XL-022)
- **Unreviewed:** `gates/gate-29_body_map.md` (Governor, pump, belt and Rejection rows, for agreement only).
- **Earlier review records:** `reviews/gate-11/findings_a5.md` and `reviews/gate-12/findings_a2.md`, for the report format and sorting precedent; other findings files grepped for precedent.
- **Ideas:**
  - `working/ideas_session3.md` (SB-049 to SB-062)
  - `working/sandbox_idea_ledger.md` (index; session 3 votes; SB-009 to SB-011)
  - `sources/map/map_idea_ledger.md` (MI-006, MI-042, MI-044, MI-150 and its flag)
- **Story and GDD sources:**
  - `sources/gdd/appendix_c_rough_concepts_v2_12.md` (C.6's money rule, C.10's Chrome & Co. front)
  - `sources/gdd/appendix_d_era2_sandbox_content_v1.md` (L262, L271)
  - `sources/story/story_plan_doc/doc04_narrative_rules.md` (L785, L786)
  - The GDD PDF, extracted with pdftotext to /tmp (section 10.1, and p7's herbalist tonics)

Web screens (Gate 3 C1). The searches before a context summary are not listed, because their links were not kept. The searches after it:
- [Wai Yuen Tong, Time Out Hong Kong](https://www.timeout.com/hong-kong/health-and-beauty/wai-yuen-tong)
- [Wai Yuen Tong Medicine Holdings, HKTDC](https://sourcing.hktdc.com/en/Supplier-Store-Directory/Wai-Yuen-Tong-Medicine-Holdings-Limited/1X0A4O00)
- [Wai Yuen Tong Medicine Holdings](https://wyth.net/?lang=en)
- [ARC Raiders "Coolant" item, Dexerto](https://www.dexerto.com/wikis/arc-raiders/items/recyclable/coolant/)
- [Don't Starve "coolant" prefab docs](https://vietnd69.github.io/dst-api-webdocs/docs/game-scripts/prefabs/coolant)
- [IQVIA patient support services](https://www.iqvia.com/ro-ro/locations/united-states/solutions/life-sciences/contract-sales-and-medical-solutions/patient-services) (a "Patient Circle" check: no programme by that name found)

An exact search for "Wai Sang Tong" returned only Wai Yuen Tong.

I wrote, edited and committed nothing in the repository. I used no memory tools.

Final verdict: REVISE (6 required, 18 minor)
R-1: a raid may carry off a consumable stash; Gate 9 E2 and A3 allow no such take and the gate adds no catalogue row, value or cap.
R-2: the bootleg sellers are not written as Gate 11 subjects (no tree, schedule or tells; relocation among 3 sites; scripted fixed leads) and the web channel has no rules.
R-3: medkits and trauma kits are made never tricks and never tested, against Gate 6 C.6 and the adopted SB-058, with no decision and no rule on mid-round healing.
R-4: a belt slot's capacity is undefined and the belt is not placed in Gate 7 D1's carry table or Gate 10's carry field.
R-5: consumable resale Store-new 70% contradicts Gate 10's Never sold rule and sample row.
R-6: XG-067 and XG-068 are not marked done in Gate 12 C as S3 and ED-226 require.
M-1: field 29 carries two tricks into a street final.
M-2: field 29's 20 KR under the top is the floor; the trick still costs gear.
M-3: skill 1's naive case contradicts ED-263's bout (edge 2.5, not 1.25).
M-4: in-game hours where hours of play are meant (Tolerance decay).
M-5: a medkit cannot bring health to 100 after a torso gunshot.
M-6: field 28's P3 from a trust-1 bartender, and Prudence's Cold Row is not one area.
M-7: Kolb's and Pinky's Bonus odds collide with the 90% Bonus cap.
M-8: S1 upkeep share is 16% to 28%, and five lots by hour 10 cannot happen.
M-9: Bates goods at any cash need a noted exception to Gate 4 B.
M-10: the Governor never lowers Habit yet is listed as a way off; Gate 29's wording differs.
M-11: lot doses on a travelling belt, and B4's drop against never looted, are unsaid.
M-12: the pump's 45 s down is not in links or noted at Gate 7; Gate 9 C3 is miscited.
M-13: sold_where values and the tonics' PENDING token are not Gate 10's.
M-14: ED-256 asks no Gate 6 note.
M-15: XQ-53 to XQ-57 unlogged; Gate 29 cited as answered yet called unwritten; SB-056's change unmarked; no R-10 line.
M-16: originality screen unrecorded; near-hits Wai Sang Tong and Surge.
M-17: the sellers' lines never curse (D-71).
M-18: Tilly's discount, Scrubber against banked Crashes, and the pump's Low setting are undefined.
