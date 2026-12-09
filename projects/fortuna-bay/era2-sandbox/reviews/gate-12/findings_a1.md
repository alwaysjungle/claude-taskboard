Reviewed commit: 7ff6b3e3e92810846dfcc1f52c72c99f0437b608
Deliverable: gates/gate-12_foundations_integration.md
Critic: general-purpose, Opus 5.5, max effort, launched 2026-12-09T07:50Z
Started: 2026-12-09T07:49Z
Finished: 2026-12-09T08:21Z
Tool calls: 136
Verdict: REVISE

### Criterion (1)
Met: no
> E: gates/gate-12_foundations_integration.md L100: "No other contradiction was found. Section D lists the shared numbers, which all agree."
> E: gates/gate-07_player_in_era2.md L291: "Henchmen downed in the raid die"
> E: gates/gate-07_player_in_era2.md L287: "Gone; the chip is lost. Replace by a new chip"
> E: gates/gate-09_multiplayer.md L114: "followers downed by a player are rebooted by Brain-Link at no cost (Gate 7 C5)"
> E: gates/gate-09_multiplayer.md L511: "Followers are never captured: Brain-Link reboots them (Gate 7 C5)."
> E: gates/gate-07_player_in_era2.md L262: "every follower reboots at once on a"
> E: gates/gate-09_multiplayer.md L78: "equipment is knocked out, not broken, and henchmen are downed, not killed"
> E: gates/gate-07_player_in_era2.md L148: "$10k at a clinic (any cash), nothing at his own base"
> E: gates/gate-09_multiplayer.md L133: "No death fee is charged for a visit."

B1 (24 logged seams), B2 (15 hand-offs) and B3 (five settlements) are real work. I checked each B3 settlement against the gates:
- ED-223: Premium Tier is now per follower in Gate 4 F047, the workbook, prices.py and Gate 7 C5 and F.
- ED-228: Gate 2 field 11 and the D example now read by Gate 5 G.
- ED-224: noted in Gate 6 C.1.
- ED-225: noted at Gate 9 A2 and E4, with a gap (M-5).
- ED-229: binds a gate it does not name (M-8).

The B1 seams I re-read are now noted at the earlier rule: crew Notoriety, effective rank, clocks, T15's war, the Krane's head, visit loot, the bully cut, the island's stage and the base ratings. The B2 hand-offs are answered, except Gate 11 J's Lead Book hand-off to Gate 12 (M-2) and two ledger hand-offs (M-7).

One real contradiction is missed:
- **Gate 7 C6** sends followers through the "A raid lost" row "As henchmen", who die. A dead follower's chip is lost and must be replaced.
- **Gate 9** says something else in two places. Its W1 row (in A3) says followers downed by a player are rebooted by Brain-Link at no cost, so they are no W1 loss. E4 says Brain-Link reboots them and they are never captured.
- **The citation is wrong.** Both Gate 9 lines cite "Gate 7 C5", but C5's only reboots are the weekly Firmware Update and EMP (L262). No rule there revives a downed follower.
- **Nothing settles it.** No ED row or ledger row does; I searched the decisions log and the ledger for any follower rule on raids or reboots.

A builder of Gate 89's raids or Gate 92's meter gets two rules for one loss: a lost chip (ED-139's surgery chip is $250k), or nothing. Gate 12 read this exact pair. B2 checks Gate 7 F's capture hand-off against Gate 9 E4, and the cross-system table's XL-054 records Gate 7 C6 as the written other side of Gate 9's W1.

Two smaller narrowings of Gate 7 by Gate 9 are also left without notes, although section A defines this case as "a contradiction to fix":
- Once a world's outbound meter is full, Gate 9 A3 downs henchmen instead of killing them; Gate 7 C6 says they die.
- Gate 9 A3 charges no death fee for a visit, while Gate 7 B4's fee line (L148) still reads $10k at a clinic. N15 noted only the loot and the cash, at L145.

See R-1.

### Criterion (2)
Met: no
> E: gates/gate-12_foundations_integration.md L135: "Every one of the 146 XG rows has an owning gate, and every owning gate is a roadmap entry whose deliverable covers the row."
> E: gates/gate-12_foundations_integration.md L140: "No row lost its owner."
> E: 00_program.md L11: "every adopted sandbox idea (SB-nnn) and every Rachel direction."
> E: 04_decisions_log.md L168: "An Era 2 black-market store reached from a phone or laptop"
> E: 04_decisions_log.md L168: "flash auctions, seller reputation and scams, drop-shipped crates by drone, sewer pipe or a bribed courier"
> E: gates/gate-08_era_line.md L157: "Open to anyone with a base of any size, so in practice from the first plot"
> E: 01_roadmap.md L596: "The report: every XG row done, with evidence"

**The existing rows pass.** All 146 rows of Gate 1 B are in C with owners. The two owners Gate 8 C added are carried, the Phase 1 parts are marked, and every row has Gate 9 B2's mode. The owners I checked against the roadmap entries cover their rows.

**The revised register does not.** C is the revised register, and program section 1 item 1 defines the register as every GDD item, Appendix C system, MI activity and adopted SB idea "and every Rachel direction". Two content directions came after Gate 1 passed:
- **XD-11** (ED-133, Brain-Link by surgery and firmware) fits inside existing rows: XG-004's Brain-Link line and XG-109's Brain-Links. Gate 7 C5 wrote its Phase 1 part.
- **XD-10** (ED-132, the shadow web store) has no row. No row in C names the store, the black market or web deliveries; it appears only in GP-06.

XD-10's parts are scattered:
- roadmap notes at Gates 10, 11, 23, 35, 45, 89 and 92;
- Gate 8 B3, which gives "the black market" to Gates 23 and 87.

But no entry owns the store's spec as a system under R-4. Two things ED-132 opens appear in no roadmap entry:
- flash auctions, beyond Gate 11 D4's announcement rule;
- drop-shipped crates by drone, sewer pipe or bribed courier.

Gate 100 reports "every XG row done", so as it stands the store would never be checked. See R-2.

The other directions need no row. XD-07 (the dance style) is a canon reading for Gate 72 inside an existing row. XD-02, 03, 06, 08, 09, 12 and 12a are process directions.

### Criterion (3)
Met: yes
> E: gates/gate-12_foundations_integration.md L316: "Holdings bought at (hours, saving all): H2 11 to 17, H3 32 to 60, H4 92 to 143, H5 105 to 159"
> E: gates/gate-04_economy_model.md L310: "per follower per in-game week, drawn with upkeep (Gate 12, ED-223)"
> E: gates/gate-12_foundations_integration.md L330: "does not read F047, so its hours are unchanged."
> E: gates/gate-04_economy_model.md L253: "Mid tier event (pink-slip nights, Smelter Pit contender bouts, Citizen Strike)"
> E: gates/gate-06_stats_kit_rating.md L318: "The Velvet Major is the whole championship, and its final is T5."

I checked D1 to D27 against:
- Gate 4's text (C, D, E, F rows, G, I, J8) and the workbook. Between the archive and the current workbook, only the Prices sheet's F047 unit cell differs.
- Gate 5 G, Gate 6 C.1 and G, Gate 7 B1, C1, C5 and C6, and Gate 9 A3.

They agree, including the derived figures:
- Gate 6 G's bot slots at $10k, $100k and $600k times five;
- Gate 5's "about" holdings hours, which round Gate 4 D's;
- Gate 9's meters, built from Gate 4's stage rates;
- Gate 4 G's upkeep arithmetic.

Gate 10's sample item rows carry the same prices and grades. F047's new unit (ED-223) is outside D's simulation, as D says. The two disagreements B3 found are settled by logged decisions.

Two small points go to the ledger: Citizen Strike's sponsor-challenge tier against its T5 final (M-10), and Gate 4's notes living outside its build script (M-4). Neither changes a number another gate builds on today.

### Criterion (4)
Met: no
> E: gates/gate-12_foundations_integration.md L347: "SB-020 The Playbook and the Crew"
> E: working/sandbox_idea_ledger.md L171: "SB-020 The Playbook and the Crew: Adopted"
> E: gates/gate-12_foundations_integration.md L369: "template fields that name a gate, Gate 3"
> E: gates/gate-05_progression_framework.md L245: "Sea-floor targets and the hunts that need a sub; the trench register (MI-199)"
> E: gates/gate-02_pillars_and_template.md L72: "say whether it changes play (with its stat and Gate 6 range)"
> E: gates/gate-11_information_rule.md L684: "with Gate 12 to record the Lead Book beside Gate 9 A2"
> E: gates/cross_system_table.md L120: "Written: Gate 9 A2 (boss spawns and their clocks; ED-218)"
> E: gates/cross_system_table.md L64: "Written: Gate 7 B4 (visitors: Gate 12 note), C3, C6"

**The first sentence is met.** The sandbox ledger's index lands exactly four adopted ideas in Phase 1 gates: SB-014, SB-018 and SB-039 at Gate 3, and SB-020 at Gate 6. Each is carried where E1 says, and no declined idea names a Phase 1 gate.

**The second sentence is not met in full.** The table is real work: 161 rows, and the rows I spot-checked against their sources read right (XL-001 to 016, 050, 070, 089, 111 to 135, 149 to 159). But:
- **Two Phase 1 links are missing**, although E2 says the table holds them:
  - Gate 5 E's T8 U row (L245), owed by the world bosses at Gates 49 and 50. The table jumps from L243 (XL-128) to L247 (XL-129).
  - Gate 2 B field 12 (L72), which names a Gate 6 range.
- **Three rows are marked written where the other side does not carry the rule:**
  - XL-054: Gate 7 C6 contradicts Gate 9 W1 and E4 (R-1).
  - XL-110: Gate 9 never mentions the Lead Book. Gate 11 J left Gate 12 the job of recording it beside Gate 9 A2, and F holds no such note.
  - XL-019: written "in part"; the rest is open on XF-614.

Apart from XL-054, these are record gaps that change no later design (M-1, M-2).

### C0 (a)
Met: yes
> E: gates/gate-12_foundations_integration.md L437: "Gate 12 specifies no activity or system."
> E: gates/gate-12_foundations_integration.md L29: "was listed (60 lines) and checked against the later gate"

R-4's layers do not apply, so the question here is whether the cross-check is real. It is:
- B1's seams cite the governing ED and XF rows and quote the earlier text.
- D quotes each number in each gate.
- F lists 31 notes with their sources, and every diff I ran matches F.

The misses (R-1, M-1, M-2) are misses of a real check, not a summary standing in for one.

### C0 (b)
Met: no
> E: gates/gate-12_foundations_integration.md L438: "Where two passed gates disagreed, B3 settles it with a logged decision"
> E: gates/gate-09_multiplayer.md L511: "Followers are never captured: Brain-Link reboots them (Gate 7 C5)."

Gate 12's own notes and decisions contradict no canon, Rachel ruling, map gate or passed gate, and ED-222 to ED-229 apply the no-blockers rule. But H (b) claims every disagreement between passed gates is settled by a logged decision. That fails for R-1's pair, which has neither a decision nor a conflict-register entry. This is the only reason (b) is not met.

### C0 (c)
Met: yes
> E: gates/gate-12_foundations_integration.md L439: "No GDD item is newly placed."
> E: gates/gate-08_era_line.md L79: "That includes the black market (XD-10), which needs a base anyway."
> E: 02_findings_ledger.md L604: "Open: Gate 12 (M-11, O-1)"

Gate 12 places nothing and leaves era to Gate 8 C. R-2's new row can take its era from Gate 8 B3: Day 1, from the first base.

XF-598 left Gate 12 a check of Gate 11 C's systems against DOC-04 19.4. Gate 12 neither does it nor re-defers it (M-7).

### C0 (d)
Met: yes
> E: gates/gate-12_foundations_integration.md L440: "D compares every shared number."
> E: gates/gate-04_economy_model.md L11: "Both are written from one data file"

See Criterion (3): the numbers add up and match Gate 4.

Gate 4's line "Both are written from one data file" no longer holds for its text. The four Gate 12 notes there (N13, N14, N16, N17) are not in build.py, which writes that file (M-4).

### C0 (e)
Met: yes
> E: gates/gate-12_foundations_integration.md L441: "This gate adds no name."
> E: 02_findings_ledger.md L626: "The name Mister Spare is used in Gate 9 but not on Gate 3"

No new name. Mister Spare is logged to Gate 31 (XF-620). I did not repeat B5's 59-pair search for old names.

### C0 (f)
Met: yes
> E: gates/gate-12_foundations_integration.md L442: "The only R-8 matter touched is Troop 66"
> E: gates/gate-12_foundations_integration.md L427: "menace without ever being offered to the player"

R-8 holds:
- GP-12 keeps Troop 66's arms away from the player.
- XG-117 keeps "never Stein Island".
- No gap touches a hard limit.

### C0 (g)
Met: yes
> E: gates/gate-12_foundations_integration.md L443: "No idea lands in Gate 12."
> E: gates/gate-12_foundations_integration.md L338: "Three blind critics voted all 48 ideas: 43 adopted, 5 declined"

No idea lands here, and E1's session 1 table is right (Criterion 4). The map-idea list leaves out nine MI ideas that Gate 1 E lands in Gates 4, 7 and 11. They are carried in those gates (M-6).

Section G works as session 2's brief:
- Each of the sixteen gaps gives the open question, the passed rule it must keep, and its gates.
- It lists session 1's adopted arms ideas, and the two declined ones that come back, so session 2 will not repeat them.
- Legends (GP-03) keep ED-215 and ED-221, and prototypes (GP-04) keep Gate 5 A's rule of no progress from time.
- XD-10 is in GP-06, and R-8 is kept by GP-12.

### C0 (h)
Met: yes
> E: gates/gate-12_foundations_integration.md L444: "ED-222 to ED-229 are this program"
> E: 04_decisions_log.md L265: "progression meter is a real-time limit on top, never a second pace"

ED-113's band stays a proposal, and ED-222 to ED-229 are logged as open to Rachel's veto.

ED-229 binds "the gate that sets T2's Rep per rank" without naming it (M-8).

I did not check each open cross-thread question that H (h) lists against CROSS_THREAD_QUESTIONS.md.

### C0 (i)
Met: yes
> E: gates/gate-12_foundations_integration.md L445: "Gates 1 to 11 still stand"
> E: gates/gate-12_foundations_integration.md L380: "No note changes a design that a passed gate has not already changed"
> E: gates/gate-06_stats_kit_rating.md L160: "a trick displaces gear equal to its stated worth in its game"

See "Earlier passed gates still stand". Every changed file matches its archive except the hunks F lists, and no note breaks a passed gate's acceptance.

Gate 6 C.6's own rule line still says "equal to its stated worth". So XF-488 is not fixed in the place its finding named (M-3).

### C0 (j)
Met: n/a
> E: gates/gate-12_foundations_integration.md L446: "No activity or competition is specified here."

No activity or competition is specified.

### C0 (k)
Met: yes
> E: gates/gate-12_foundations_integration.md L447: "No game or system with Troop 66 is specified."
> E: gates/gate-12_foundations_integration.md L427: "menace without ever being offered to the player"

GP-12 carries XQ-11 into session 2. GP-15 (weapons in competitions) also reaches Troop 66 (see Optional).

### C0 (l)
Met: yes
> E: gates/gate-12_foundations_integration.md L448: "No preparation loop is written."
> E: gates/gate-12_foundations_integration.md L423: "Handloading that earns its place"

No preparation loop is written. GP-08 asks session 2 for handloading's strategy or payoff under C0 (l).

### Required corrections

R-1. **Gates 7 and 9 give two rules for followers lost in a player raid, and nothing settles it** (acceptance 1; C0 b).
- Gate 7 C6 (L287, L291) treats followers in a lost raid "As henchmen": they die and the chip is lost.
- Gate 9 W1 (L114) and E4 (L511) say followers downed by a player are rebooted by Brain-Link at no cost and never captured. They cite a Gate 7 C5 rule that does not exist.
- No ED or ledger row settles it. B3 says no other contradiction was found, and XL-054 records Gate 7 C6 as Gate 9's written other side.
- Later gates would build differently depending on which rule they read: Gate 89's raid losses, Gate 92's outbound meter (W1 counts henchmen killed, not followers), and what ED-139's surgery chip is worth.

A fix must show:
- a logged decision choosing one rule for followers downed or lost in a raid by a player, and, if they can be lost, whether the loss counts on the outbound meter at the chip's replacement price;
- a one-line note at the side that loses (Gate 7 C6, or Gate 9 W1 and E4), with Gate 9's "Gate 7 C5" citation corrected or noted;
- notes at the earlier rule for Gate 9 A3's two other narrowings of Gate 7:
  - henchmen are downed, not killed, once the outbound meter is full (at Gate 7 C6);
  - no death fee for a visit (at Gate 7 B4's fee line, L148);
- each new note listed in F with its source and archived first, and B1 or B3 and XL-054 updated.

R-2. **The revised register has no row for Rachel's XD-10, the shadow web store** (acceptance 2; the deliverable's "a revised register").
- Program section 1 item 1 counts every Rachel direction in the register, and Gate 100 reports "every XG row done".
- ED-132 opened a whole system after Gate 1 passed. C adds no row for it; it appears only in GP-06.
- Its parts are scattered as roadmap notes (Gates 10, 11, 23, 35, 45, 89, 92), and Gate 8 B3 gives "the black market" to Gates 23 and 87. But no gate owns the store's spec as a system.
- Two things it opens are in no roadmap entry: flash auctions beyond Gate 11 D4's announcement rule, and crates drop-shipped by drone, sewer pipe or bribed courier.
- So the program can reach 100% with the store specified only in pieces.

A fix must show:
- an XG row (or rows) for XD-10 in C, with owning gates whose roadmap entries cover each part. This includes the gate that writes the store's whole spec and the gates for flash auctions and the delivery routes, or a logged decision recording where those go.
- the row's era (Gate 8 B3) and mode (Gate 9 B1);
- the row listed in C's "Changes since Gate 1";
- XD-11 named in XG-004 or XG-109 (or given its own row), with Gate 7 C5 marked as its Phase 1 part;
- where an owner's roadmap entry does not yet cover its part, a logged decision adding that note.

### Minor findings

M-1. **Two Phase 1 links are missing from the cross-system table**, although E2 says it holds every Gate 5 E row that names another system's gate and every template field that names a gate:
- Gate 5 E's T8 U row (L245): sea-floor targets and the hunts that need a sub, owed by Gates 49 and 50.
- Gate 2 B field 12 (L72): its stat and Gate 6 range.

Add both.

M-2. **Two rows are marked written where the other side does not carry the rule** (the third, XL-054, is in R-1).
- XL-110: Gate 9 never mentions the Lead Book. Gate 11 J (L607, L684) left Gate 12 to record it beside Gate 9 A2, but F has no such note and B2 omits this hand-off.
- XL-019: written only "in part". The rest is open on XF-614 (Gate 11's next touch), and the row should name that as owed.

Add the Gate 9 A2 note (listed in F) or mark XL-110 as owed, and correct XL-019.

M-3. **XF-488 is not fixed where its finding asked.** Gate 6 a7 M-1 asked for "at least its stated worth" in C.6, ED-123 and ED-128. N29 to N31 changed only the version notes and the decisions log. C.6's own rule line (Gate 6 L160) still says "equal to its stated worth", yet the ledger marks XF-488 fixed "to be confirmed by Gate 12's critic". I do not confirm it. Add a note at C.6 L160.

M-4. **Gate 4's notes live only in a generated file.** build.py writes gate-04_economy_model.md and the workbook. Its four Gate 12 notes (N13, N14, N16, N17) are in none of build.py, data.py or prices.py, so a rebuild (at Gate 92, say) drops them. Gate 4's line "Both are written from one data file" (L11, L564) then no longer holds for its text. Move the notes into build.py, or record in Gate 4 that they are added by hand after the build.

M-5. **ED-225 is logged narrower than B3 (4)'s rule.** ED-225's text covers only Gate 9 A2 and E4. B3 (4) states a forward rule, that "legend" alone means a legendary weapon, which is not logged. Under that rule these lines read wrong, and none is noted: Gate 9 W1 (L114, "Named crew and legends are never killed by a player"), Gate 7 C6 (L287, L291) and ED-146. Log the forward rule as ED-224 does for brackets and note W1, or say the rule binds only new text.

M-6. **E1's map-idea list is incomplete.** It leaves out MI-121, 122, 125, 126, 127, 131, 147, 153 and 157, which Gate 1 E's session 5 addendum lands in Gates 4, 7 and 11 (Gate 1 L489 to L525). It also says Gate 4 L has eight rows; it has nine. All of these ideas are carried in Gate 4 L, Gate 7 C1 and Gate 11, so only the record needs completing.

M-7. **Two ledger hand-offs to Gate 12 are left unanswered:**
- XF-598 ("Open: Gate 12 (M-11, O-1)"): check Gate 11 C's systems against DOC-04 19.4.
- XF-619's O-6: widen XF-599's hand-off to A10's new rows and each integration gate.

Section I mentions neither. Do them, or re-defer each with an owner and log it.

M-8. **ED-229 names no owner.** B3 (5) binds "the gate that sets T2's Rep per rank". J (L469) files it under Gate 89, while Gate 5 T2 lists its owners as "9; 36 to 46" (Gate 5 L84). Name the gate or gates in ED-229 and J, matching Gate 5 T2.

M-9. **XG-135 to XG-140 in C all carry the same combined label.** Gate 1 B gives each its own direction (L261 to L266). Restore each row's own label.

M-10. **Citizen Strike's sponsor-challenge tier is unstated.** Gate 4 E3 (L253) puts Citizen Strike at SC2 (mid tier, $1M). Gate 6 D.9 (L318) makes the Velvet Major its whole championship, with a T5 final, and SC3 (top tier) lists only other games. D does not compare the two. Say which tier a Velvet Major challenge takes, or hand that to Gate 74 by name.

M-11. **XF-547 is kept open without reason.** Section I keeps it open for Gate 9's next touch. But B1 says Gate 9 already reads "defaced only", and Gate 9 E1 (L490) already keeps the Krane's head out of the wall items a raider can take. Close Gate 9's part or say what is left.

M-12. **Two notes sit outside F's stated rules.**
- N27 (ED-226) changes Gate 1 B's own process rule: later gates now mark their parts done in Gate 12 C. Neither F's exception list nor ED-222's (ED-223, ED-224, ED-228) names it, though it changes no design.
- N11 renames "the R-800 skull" in place in Gate 5 H's Gate 53 line, without the "Gate 12 note" tag the other notes carry.

Name ED-226 as a process change in the exceptions, and tag N11.

M-13. **Two wording points:**
- B3 (1) glosses P13 as "nothing gets easier for a player who plays more in a week". P13 (Gate 2 L36) is about rubber-band AI, guide lines and filler; the rule B3 means is Gate 5 G's.
- "Play style" now means two things, as "legend" did. Gate 4 C's three play styles are activity mixes (the Hustler, the Mogul, the Competitor); ED-228's are hours a week. B4 does not list the term.

Fix the gloss, and add "play style" to B4 with a reading.

### Optional

O-1. GP-15 (weapons in competitions) could cite XQ-11, ED-011 and R-8 beside Gate 6 D.2, D.7 and D.9. Troop 66 sits at the top of T5 in every game it plays (Gate 6 L63), so competition weapons reach it.

O-2. D could show two checks it relies on but does not list:
- Gate 10's item rows against Gate 4 F and Gate 6 G (I sampled them; they agree).
- Gate 9 A3's meters as derived from Gate 4's stage rates.

### Earlier passed gates still stand

**Archives.** Each pre-Gate-12 archive is byte-identical to its file at the parent commit (d1a22c0): the `*_pre_g12_archive.md` files, the workbook archive, prices_pre_g12.py.bak and 04_decisions_log_pre_g12.bak.

**Every changed hunk is in F (N1 to N31):**
- Gate 1: N27.
- Gate 2: N19 and N20 (field 11 and the example table).
- Gate 4: N13, N14, N16, N17 and N21.
- Gate 5: N1 to N12, N18 and N28.
- Gate 6: N24, N29 and N30.
- Gate 7: N15, N22 and N23.
- Gate 9: N25 and N26.
- prices.py: F047 only.
- The workbook: the Prices sheet's F047 unit cell only.
- The decisions log: ED-123 and ED-128 amended, and ED-222 to ED-229 added.

**No note changes a design beyond ED-223, ED-224 and ED-228.** The Gate 2 example's anti-farming line now runs in game time, which is field 16's own rule and part of ED-228's settlement. ED-226 is a process change left out of the exception list (M-12).

**No passed gate's own acceptance breaks:**
- Gate 4's numbers still match its workbook (its one-data-file line: M-4).
- Gate 2's field 11 and example now agree with Gate 5 G.
- Gate 6's trick rule is unchanged (M-3 is wording only).

Gates 1 to 11 stand. R-1's fix will add notes to Gate 7 or Gate 9 under the same ED-222 rules.

### What I read

**Sources.** I read only the checkout at 7ff6b3e. I did not open /mnt/project-files/.

**Read:**
- The brief and PATHS_IN_THIS_REPO.md.
- 00_program.md: section 1 item 1, section 2, section 3 step 5, section 6 and section 7.
- 01_roadmap.md: C0; entry 12 and the Phase 2 preamble; entries 23, 35, 87 and 100; every XD-10 and XD-11 note.
- Gate 12 and cross_system_table.md in full. I spot-checked table rows against their sources.
- Diffs of every changed file against its archive, and of each archive against the parent commit. I compared the two workbooks cell by cell with openpyxl.
- Gate 1: B and E, including the session 5 addendum.
- Gate 2: the pillars (P13), the template fields and D's example.
- Gate 4: C, D, E, F, G, the noted lines of I, J and L. build.py, data.py and prices.py by search only.
- Gate 5: A, B (T2, T10, T15, T16), C, E, G and H.
- Gate 6: C.1, C.6, D.9, E, G and I.
- Gate 7: B1, B4, C1 and C5 to C7, and F.
- Gate 8: B3's black-market lines only.
- Gate 9: A2, A3, A5, D2, D3, E1 to E4, F1 to F6, G1 to G5 and J.
- Gate 10: the workbook's sample item rows only.
- Gate 11: D4, J, and the record lines that hand items to Gate 12.
- 04_decisions_log.md: ED-222 to ED-229, ED-094, ED-123, ED-128, ED-132, ED-133, ED-139, ED-146, ED-209 and ED-221, plus a search for any rule on followers lost in raids.
- 02_findings_ledger.md: XF-488, XF-547, XF-598, XF-599, XF-614, XF-619 and XF-620.
- working/sandbox_idea_ledger.md: the index and SB-020.
- The end of sources/map/map_idea_ledger.md (MI-200).
- Appendix C v2.12's Premium Tier line.
- reviews/gate-06/findings_a7.md: M-1.
- working/conflict_register.md and CROSS_THREAD_QUESTIONS.md: searched for Gate 12 items only; none found.

**Not read:**
- Gate 3; Gate 8 beyond B3; Gate 10's text; gate-06_racing_table.md.
- The GDD body, DOC-04 and Appendix D extracts, and the story exports.
- Review files other than Gate 6 a7.

I did not repeat B5's name search or check H (h)'s open questions one by one.

**Evidence lines.** I checked every evidence line with a script against the reviewed commit. Each quote sits on its stated line.

**Tool calls and times.** The tool-call count includes the final date call and this hand-back. My first date call read 07:49Z, one minute before the launch time I was given; both are reported as given.

Final verdict: REVISE. Two required findings hold the gate; thirteen minor findings go to the ledger.
- R-1: Gate 7 C6 and Gate 9 W1 and E4 give two rules for followers lost in a player raid, unlogged. Gate 9's other two narrowings of Gate 7 (henchmen at a full meter; the visit death fee) are not noted.
- R-2: The revised register has no row for XD-10's shadow web store, so no gate owns its whole spec and Gate 100 would not check it.
- M-1: Cross-system table misses Gate 5 E's T8 U link (Gates 49, 50) and Gate 2 field 12 (Gate 6).
- M-2: XL-110 (Lead Book not at Gate 9 A2) and XL-019 (in part, XF-614) are marked written.
- M-3: XF-488 is not fixed at Gate 6 C.6 L160.
- M-4: Gate 4's four notes are not in build.py, so a rebuild drops them.
- M-5: ED-225 is logged narrower than B3 (4)'s forward rule; Gate 9 W1 and Gate 7 C6 have no notes.
- M-6: E1 omits nine map ideas landed in Gates 4, 7 and 11, and miscounts Gate 4 L's rows.
- M-7: XF-598 (M-11, O-1) and XF-619 (O-6) are neither answered nor re-deferred.
- M-8: ED-229 names no owner; J says Gate 89, Gate 5 T2 says 9 and 36 to 46.
- M-9: XG-135 to XG-140 share one label; restore Gate 1 B's.
- M-10: Citizen Strike's sponsor-challenge tier (SC2) against its T5 final is unstated.
- M-11: XF-547 is kept open for Gate 9, though Gate 9 already carries it.
- M-12: ED-226 (N27) is a process change missing from the exception list; N11 has no tag.
- M-13: B3 (1) misglosses P13; "play style" is used two ways and is not in B4.
