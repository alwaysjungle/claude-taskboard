Reviewed commit: 497a7cca2e5c6f4abc7523e5ee2af3e03ca5904c
Deliverable: gates/gate-27_combat_model.md
Critic: Claude Code subagent (general-purpose), Opus 5.5, max effort, launched 2026-12-10T19:10Z
Started: 2026-12-10T19:10Z
Finished: 2026-12-10T19:53Z
Tool calls: 122 (every call before this hand-off, including three that errored or were refused; this hand-off is call 123)
Verdict: REVISE

Gate 27 version 1 is close to a complete draft. All 29 template fields are filled in, and the order of operations can be built. Its worked examples check out. All 75 keys and all 94 families of Gates 13 to 22 are read in the model's terms, and the prices match Gate 4. Two things would make a later gate build something different:
- **R-1.** C3 narrows Gate 22's passed Ploughshare row, with no conflict entry.
- **R-2.** The model gives NPCs no melee numbers by tier, so Gate 7's Kung Fu pack has no open-world effect to build or to price.

Everything else is Minor. That includes the walkthrough slips (none of them changes the result of the C1 or C2 test), an armour rule under which AP does worse than ball against tier 2, and several gaps in the stacking rules. I checked every evidence line below with a script against `git show` of the reviewed commit: all 46 quotes are found within 5 lines of the line cited.

### Criterion (1)
Met: yes
> E: gates/gate-27_combat_model.md L546: "The Gate 2 template (S1)"
> E: gates/gate-27_combat_model.md L550: "The combat model, Gate 27; spec ID SPC.027.0001"
> E: gates/gate-27_combat_model.md L653: "Open-world combat has no C.8 bracket, so the bracket is one Gate 4 price band"

Section H has Gate 2's 29 fields in order (L550 to L775), each filled with a rule, a number or a named item.

**C1 (minute one).** Field 8 has a first success inside 60 s: one head hit from cover drops a grunt (34 × 3 = 102, against 100).

**C2 (hour fifty).** Field 10 puts the summed skill edge at 7.3 s, and field 15 puts the in-bracket kit gap at 3.2 s, with the bracket defined as one Gate 4 band (S3). I re-derived both numbers. Corrected for M-1 and M-2, they are about 6.9 s and 5.1 s. Skill still beats kit, so the test holds, but the margin is thin.

### Criterion (2)
Met: no
> E: gates/gate-07_player_in_era2.md L214: "Gate 27 turns Health, Aim and the break point into the combat"
> E: gates/gate-07_player_in_era2.md L270: "slot (Gate 6 D.6) and melee in the open world"
> E: gates/gate-07_player_in_era2.md L277: "G1 and G2 to soldier, G3 and G4 to specialist"
> E: gates/gate-27_combat_model.md L308: "G1 to G5 sets Aim 5, 6, 7, 8 or 9"
> E: gates/gate-27_combat_model.md L51: "Across stages, results multiply in stage order"

**What can be built as written.** These parts are clear:
- the 7-step hit pipeline and the 7-stage card stack (A1);
- the stacking rule (L51) and the floors (L53);
- the harm, zones, fall-off, penetration, cover and armour rules (A2 to A4);
- gun handling (B);
- suppression, pressure and the break point (D1, D3);
- the gun-side NPC numbers in D2: aim error 0.25° × (11 − Aim), reaction 1.0 − 0.07 × Aim, and head aim from Aim 8.

I re-ran the A1 worked example (0.24 s, 0.26 s, −24%, 0.28°), E2's noise example (20, 17, 15 and 138 m), C4's harm pairs (21/42, 33/66, 45/90, 60/120) and D2's figures (2.0°, 0.5°, 0.79 s). All of them hold.

**What is missing.** Section C writes the grammar for whoever presses the buttons. Nothing says how a grunt, soldier, specialist or veteran uses it:
- whether and when they guard, and on which stance line;
- how often they parry, and with what timing;
- how fast they answer a wind-up;
- whether they feint or chain.

**Why this was owed here.** Gate 7 hands the tier numbers to this gate and calls the veteran "Very good in the pack's discipline". Gate 7 C5 gives Kung Fu "melee in the open world" and raises the follower's tier in its discipline. Gate 27 sets Expert Marksman's Aim (L308) but never mentions Kung Fu. D4's "one grade above: Aim −2" also applies to melee cards, where Aim acts on nothing. My Fight B stalls at exactly this point. This is R-2.

**Other gaps.** There are gaps between A, B, D and E. A programmer can resolve each one with one line, so they are Minor: M-4, M-9 and M-14.

### Criterion (3)
Met: yes
> E: gates/gate-27_combat_model.md L802: "Gate 27 owns no XG row. A script read the owner columns of Gate 1 B and Gate 12 C"
> E: gates/gate-12_foundations_integration.md L468: "henchmen tiers, aim and break points, weapons as a sink for the crew"

I checked this myself. An awk over the owner columns of Gate 12 C (147 rows) and Gate 1 B (146 rows) finds no XG row that Gate 27 owns, so S3 has nothing to mark. The GP rows that name this gate (GP-01, GP-09 "Arming the crew" and GP-13) are answered in A to D, and section K (L803) records them.

### Criterion (4)
Met: yes
> E: gates/gate-27_combat_model.md L755: "the player carries his Era 1 revolver, WPN.HGN.0007, six shots, Gate 7 E"
> E: gates/gate-27_combat_model.md L767: "hour fifty; a crew job against a rival crew"
> E: gates/gate-27_combat_model.md L772: "Three of five soldiers down: pressure 6. He puts three near misses past the fourth man"
> E: gates/gate-27_combat_model.md L762: "No shot for 30 s: the fight ends. He walks over the dropped pistol"

Both walkthroughs go step by step, with times, cues, decisions and numbers. I checked these steps against A to E, and they hold:
- field 28: steps 1, 4, 5, 6, 8 and 10, and the price in step 9. For example: reaction 0.79 s at Aim 3; limb harm 40.8 gives a shoulder gunshot with +40% sway; 2 of 3 down gives pressure 6.
- field 29: steps 1, 3, 4, 7 and 8. For example: AP passes Soft cover at half harm; the jam chance is 1.8%; the ×1.5 wear cap.

I found these slips:
- **Field 29 step 5 (L772).** Three near misses make 30, which does not pin (M-1).
- **Field 28 step 7 (L762).** The fight ends at 0:50, not 0:30 (M-13).
- **Field 28 step 9.** The bar lead comes too soon (M-13).
- **Fields 8 and 28.** A street-crew grunt drops his weapon (M-13).

None of these changes the layers the walkthroughs show.

**My own fights through A to E:**

**Fight A (armour: A2, A4, D2).**
- *Setup.* The player has WPN.HGN.0057 (Medium, pen 1, `range_m` 30) at 20 m, so full harm H 34. The target is a soldier (Health 150) in tier 2 armour-weave (2/100, torso).
- *Plain ball* (pen 1, below class 2). Each torso hit takes 6.8 from Health and 34 from the pool. The pool is gone after 3 hits, with Health at 129.6. After that it is 34 a hit, so 4 more: **7 hits** in all.
- *AP* (pen 2, equal to the class). Each hit takes 17 from Health and 17 from the pool. The pool is gone after 6 hits, with Health at 48. Then 2 more: **8 hits**.
- *Head* (not armoured). 102 a hit: **2 hits**.
- *Result.* The model runs end to end. It shows that the head is the answer to armour, which field 9 wants. It also shows the AP inversion (M-3).

**Fight B (melee: C1 to C4, A2).**
- *Setup.* The player has a G3 Even sword: Light 33, Heavy 66, tempo ×1.0, Medium reach 1.8 m, Mid parry window. A grunt has a G1 knife: Short reach 1.0 m, tempo ×0.7. They stand 1.5 m apart, so only the sword reaches.
- *Mid line.* Light, light, heavy, each pressed as the last active frames end, land at 400, 800 and 1,550 ms. On the Mid line, 33 + 33 + 66 = 132, which downs him.
- *High line* (head ×3). The first Light does 99, and the second downs him at 800 ms (M-9).
- *If he guards Mid.* Posture takes 33 + 33 + 99 (the closer ×1.5) = 165, so his posture breaks at 1,550 ms and stays broken for 1.5 s. After the closer's 500 ms recovery, a Heavy lands at 2,800 ms as a finisher. Stamina spent: 30.
- *What the model could not tell me.* Whether a grunt guards at all, on which line, whether he parries on his knife's window, how fast he reacts to the wind-up, and whether he closes to his 1.0 m reach. This is R-2.

**Fight C (crew: D1, D2, D3).**
- *Setup.* Four grunts (Aim 3, break point 5) are behind car doors, which are Soft cover. The player's pistol on ball (pen 1) cannot pass the doors.
- *Pin.* Four Medium near misses on one man inside a second add 40, so he is pinned:
  - his Aim drops to 1;
  - he fires blind at hip spread × 3, with only his arm exposed;
  - his pressure is +1.

  His suppression starts to fall 1.0 s after the last near miss, so holding the pin takes about one near miss a second.
- *Break.* Two other men drop to head hits as they lean out (102 each). With 2 of 4 down, pressure is 5, or 6 for the pinned man. Both standing men reach the break point, fall back for 10 s, and run because pressure is still 5 or more.
- *Result.* D1 and D3 combine as written.

### Criterion (5)
Met: yes
> E: gates/gate-27_combat_model.md L421: "It found 75 distinct keys"
> E: gates/gate-27_combat_model.md L869: "G2 gives one line for each of the 94 families and sub-families"
> E: gates/gate-27_combat_model.md L197: "DMRs 0.8 s after stopping"
> E: gates/gate-16_smgs_carbines_rifles.md L204: "0.8 s settle after moving, then 0.5 s follow-up"

**Keys.** My own script (in /tmp, read-only) read every key=value pair in every WPN. and HNT. row of Gates 13 to 22. Rows per gate: 13: 76, 14: 51, 15: 50, 16: 46, 17: 45, 18: 67, 19: 65, 20: 52, 21: 38, 22: 14. It found 75 distinct keys. A comm against G1's keys (L423 to L440) shows identical sets, with none missing in either direction.

**Families.** The family codes per gate match G2's counts: 12, 10, 5, 7, 11, 14, 13, 10, 8 and 4, which make 94. G2's lines agree with Gate 13 A3 and with the B tables of Gates 14 to 17.

**Exceptions.** A few family facts were misread or left out of B. They do not change what gets built, because L20 says rows are read as written. They are M-5 (the DMR's settle) and M-6 (the LM bipod's climb, the held-sway onset, and LM and MM heat).

### C0 (a)
Met: yes
> E: gates/gate-27_combat_model.md L603: "The player has learned: the three cover classes by their sound"
> E: gates/gate-27_combat_model.md L605: "Outcome measure: seconds to clear the Yard"

All eight R-4 layers are concrete:
- **Minute one** (field 8): a head hit from cover.
- **Hour ten** (field 9): the cover classes by sound, firing on the settle, the parry on a Mid window, two grunts at $1k a day, and three Locker slots.
- **Hour fifty** (fields 10 and 15): measured in seconds, with the C2 test.
- **Customization** (field 12): parts, loads, Lean, notch and Locker presets.
- **Stakes**: injuries (F3), lost Locker weapons (D4) and death (A2).
- **Money** (field 14): the big purchases at F-row prices.
- **Links**: field 22 and section L.
- **Era 1** (field 4).

### C0 (b)
Met: no
> E: gates/gate-27_combat_model.md L264: "may parry one Pierce shot of Medium class or lighter, on the Tight window"
> E: gates/gate-22_legendary.md L175: "a parry inside the Mid window turns aside one pistol, rifle or shotgun hit"
> E: gates/gate-27_combat_model.md L20: "no row moves here, and every key is read as written"

**The Ploughshare (R-1).** Gate 22 has passed, and its row WPN.LEG.0003 (`parry=Mid`, `bullet_parry=Yes`) turns aside "one pistol, rifle or shotgun hit" on a parry inside the Mid window, which is 160 ms. C3 narrows this to one Pierce shot of Medium class or lighter, on the Tight window of 100 ms. That drops shotguns (Shot class) and Heavy-class rifles.

The gate also contradicts itself. G1 (L438) says the legends' tricks are read as Gate 22 writes them, and L20 says no fixed fact moves here. No logged decision, conflict entry or line in L covers the change: ED-525 does not mention it, and XC-30 and XC-31 are about other topics.

**Other readings of passed gates.** These are Minor, because they do not change what gets built: M-11 (Expert Marksman) and M-24 (the armory's armour).

**Story canon and Rachel's rulings.** I found no clash. The souls-like feel for invasions and feuds (MD-03) is echoed in mechanics only, as field 5 says.

### C0 (c)
Met: yes
> E: gates/gate-27_combat_model.md L569: "no sandbox system runs and the sandbox adds no drop, wear, injury or fee before Day 1"

Field 4 cites the DOC-04 19.4 rows it touches: 71, 77, 97, 108, 123, 131 and 132. Each matches Gate 1 B's era. For example, 108 is "Ripperdoc chrome and Smelter mech fights", and 131 and 132 are Juice.

Nothing of the model runs in Era 1, so Gate 8 A4's "no drop, wear, injury or fee" holds. Using the grounded core in Era 1 is offered to the story thread only as a proposal (XQ-109).

### C0 (d)
Met: yes
> E: gates/gate-27_combat_model.md L321: "soldier up to S3 ($7,999) and G3; specialist up to S4 ($18,749) and G4"
> E: 04_decisions_log.md L338: "S3 $2,000 to $7,999, S4 $8,000 to $18,749"
> E: gates/gate-27_combat_model.md L292: "Light 6, Medium 10, Heavy 15, Massive 30"
> E: gates/gate-27_combat_model.md L615: "Three near misses round the last man pin him (+1, D1)"

**Prices that match:**
- ED-302's bands;
- F006 (crew upgrades), F049 (wages), F080, and F112 (armour-weave, $25k to $400k);
- Gate 7's wages, training and firmware ($100k to $4M);
- Gate 32's kits;
- the parts, all under $2,000;
- the loads ($59, $87, $187);
- both pistols, which are in S3.

**The Crew Locker.** Its $20,000 a slot is SB-072's placeholder. The gate marks it as a new sink for Gate 92 rather than a Gate 4 row. Hour ten's three slots cost $60k, which fits F006's scale.

**Hits to drop, by Health and hit class (Light / Medium / Heavy / Massive).**

| Health | Torso hits | Head hits |
| --- | --- | --- |
| 100 | 5 / 3 / 3 / 1 (A2's table; correct) | 2 / 1 / 1 / 1 |
| 150 | 7 / 5 / 4 / 2 | 3 / 2 / 2 / 1 |
| 200 | 9 / 6 / 5 / 2 | 3 / 2 / 2 / 1 |
| 250 | 11 / 8 / 6 / 3 | 4 / 3 / 2 / 1 |

**A soldier against a Medium pistol, torso hits, by armour band.**

| Armour | Ball | AP |
| --- | --- | --- |
| None | 5 | 5 |
| Tier 1 | 6 | 5 |
| Tier 2 | 7 | 8 |
| Tier 3 | 9 | 9 |

**Strict dominance.**
- No family dominates in G2: each row wins one fixed fact and loses another (ED-336).
- Inside the rules, AP is dominated by ball against tier 2 (M-3).
- Lean Power nearly dominates Lean Pace (M-9).
- `hit_step` on Heavy rows is a large jump (M-10).

**Arithmetic slips** in the walkthroughs (M-1, M-2, M-13). These are placeholders under R-10, and none of them changes a conclusion.

### C0 (e)
Met: yes
> E: gates/gate-27_combat_model.md L550: "New working names, sent to Gate 3"
> E: gates/gate-27_combat_model.md L876: "no real product, model, maker, person or catchphrase is used"

**New names.** Ignatius Pellbrook, Corisande Vell, Absalom Strake, Tobiah Quarrender, the stare, the chain window, posture, pressure and the Yard. I know of none of them as a trademark, a model name, a catchphrase or a term owned by a game or franchise. Field 1 says Gate 3's web screen has not yet been run on them. I did not run a web search.

**Souls-like terms.** "Posture", "riposte" and "finisher" echo souls-like games. They are generic words, and they already appear in the GDD's Section 8 dojo line and in SB-008, so I do not flag them (see O-4).

**Other names.** "Death Race" (L413, L685) is Gate 6's existing name for D.2, and it is already open at Gate 3 as XO-37. This gate only cites it, so it is not this gate's to fix.

### C0 (f)
Met: yes
> E: gates/gate-27_combat_model.md L124: "A minor or a Troop 66 scout is never harmed or given an effect by anything in this model"
> E: gates/gate-27_combat_model.md L723: "a press with a minor first on the aim line fires nothing"
> E: gates/gate-27_combat_model.md L724: "nothing here places a fight there or touches Gill Bates"

R-8 holds:
- **Minors.** Never harmed or given an effect. A press with a minor first on the aim line fires nothing, and areas pass them by.
- **Troop 66.** Never hurt, counted, armed or put in a squad.
- **Stein Island.** Nothing here places a fight there or touches Gill Bates.

The aim slowdown acts over adult bodies only (L192). One wording nit about knockdown is M-19.

### C0 (g)
Met: yes
> E: gates/gate-27_combat_model.md L562: "Duels made wet by spray on a tide clock"
> E: working/sandbox_idea_ledger.md L470: "cap the total when Hot batches stack on it"
> E: gates/gate-02_pillars_and_template.md L416: "70 (the spec, on the competition list); 13; 15; 27"

**Ideas carried:**
- SB-008: the four inputs, reach classes and bullet parries (but see R-1).
- SB-072: carried with critic B's Fix and critic C's. Critic C's Fix appears as D4's single ×1.5 cap.
- SB-074: carried as a working assumption, with XC-30 and XQ-110.
- MI-041: the wet footing and the tide clock (C6, E4).
- SB-063: declined, and recorded as such.

**My own sweep.**
- Only these four SB ideas name 27.
- Gate 1 E lands only MI-041 at 27.
- The session 6 addendum to Gate 1 E (gate-02 L387 and L416) also lands MI-181, The Seconds, at 27. Field 3 omits it, and L878 says no other idea names Gate 27.

MI-181's Fix lines are kept in substance by C3, D5 and field 17:
- adult duellists;
- the sandbox's rules and stats;
- grounds kept apart from MI-041's courtyard.

So this is a gap in the record (M-12), not a missing requirement.

### C0 (h)
Met: yes
> E: gates/gate-27_combat_model.md L749: "Proposal only. The sandbox runs nothing before Day 1 (Gate 8 A4); the story decides"
> E: CROSS_THREAD_QUESTIONS.md L76: "Proposal only. The sandbox runs nothing before Day 1 (Gate 8 A4); the story decides"

Field 27 marks the three open asks as waiting, and none is presented as decided:
- XQ-109 (story thread): proposal only.
- XQ-110 (Rachel): Gate 6 E's curve is used until she rules (XC-30).
- XQ-111 (Gates 34 and 30): F1's working bounds stand until then.

SB-074 is carried as a working assumption, not a ruling.

### C0 (i)
Met: no
> E: gates/gate-22_legendary.md L295: "The only row that parries bullets"
> E: gates/gate-27_combat_model.md L438: "as Gate 22 B and its row write it"

Gate 22's WPN.LEG.0003 does not stand as written while C3 stands (R-1). Every other passed gate I checked still stands; see "Earlier passed gates still stand".

The sources cited are the versions in the repo at the reviewed commit:
- the GDD PDF;
- Appendix D v1;
- the two idea ledgers.

I found no newer version and no open R-9 trigger for them.

### C0 (j)
Met: yes
> E: gates/gate-27_combat_model.md L571: "Rachel named no single reference for combat (program R-5)"
> E: gates/gate-27_combat_model.md L685: "None: the combat model is not a competition (C0 j)"

No reference Rachel named covers combat. The souls-like note (MD-03) is delivered through mechanics: readable wind-ups, posture, stamina and tells (C1, C3, D5).

The model is not a competition. It still offers Gate 74 cues for the contests that use it (L685), and it shows no UI marks (P13, L192).

### C0 (k)
Met: yes
> E: gates/gate-27_combat_model.md L882: "no scout is hurt, counted, recruited or armed"
> E: gates/gate-27_combat_model.md L126: "a scout in it is knocked down and gets up unhurt"

The gate follows XQ-11's answer and ED-402's reading for areas. ED-011 says canon allows a scout to be knocked down or run over in play, and he always gets up. So:
- scouts are never hurt, counted, recruited or armed;
- they are never in a squad or a standoff;
- an area can at most knock a scout down, and he gets up unhurt.

The wording clash between L124 and L126 is M-19.

### C0 (l)
Met: yes
> E: gates/gate-27_combat_model.md L731: "No cleaning loop: wear is repaired in one action at a store or bay"
> E: gates/gate-27_combat_model.md L320: "one press issues a saved loadout"

There is no cleaning, sorting or upkeep loop. Each of these is one press:
- repair at a store or bay;
- Locker issue and presets;
- standing orders;
- recipe copies.

Every preparation pays off in the next fight's numbers, as fields 10, 15 and 29 show.

### Required corrections

**R-1. C3 narrows a passed row without a conflict entry (C0 b, C0 i).**

*The problem.* Gate 22's WPN.LEG.0003, The Ploughshare (gate-22 L175, `parry=Mid`), turns aside "one pistol, rifle or shotgun hit" on a parry inside the Mid window. C3 (L264) lets a `bullet_parry=Yes` row parry only one Pierce shot of Medium class or lighter, on the Tight window. That removes:
- shotguns;
- Heavy-class rifles;
- 60 ms of the window.

G1 (L438) and L20 say the row is read as written. There is no logged decision, XC entry or line in L for the change.

*A fix must show one of these:*
- **(a)** C3 reading 0003 as its row writes it: the Mid window of 160 ms, and one pistol, rifle or shotgun hit, with "hit" defined for a Shot cone. Optionally, the narrower Tight, Pierce, Medium-or-lighter rule can be kept for chrome's `bullet_parry` only (F1 L395, Gate 30).
- **(b)** A logged decision, an XC entry naming Gate 22's row, and a line in L. After logging, Gate 22's text and Gate 27's must agree.

**R-2. No NPC melee numbers by tier, and no open-world effect for the Kung Fu pack (S2; Gate 7 L214, C2, C5).**

*The problem.* Section C gives no NPC melee behaviour by tier. Gate 7 hands this gate "Health, Aim and the break point" and calls the veteran "Very good in the pack's discipline". It gives Kung Fu "melee in the open world", raising a follower to soldier (G1 and G2), specialist (G3 and G4) or veteran (G5) in that discipline.

Gate 27 never names Kung Fu. D4's "one grade above: Aim −2" has nothing to act on for a melee card. Three later gates would each have to invent the missing numbers:
- Gate 70 (masters, duellists, the duelling society);
- Gate 92 (pricing the $100k to $4M pack);
- Gate 28 (the balance sheet).

*A fix must show:*
- a small NPC melee table for grunt, soldier, specialist and veteran, with:
  - how fast each reads a wind-up, in ms;
  - the chance to guard the line attacked;
  - parry use and its timing error, in ms;
  - feint and chain use;
- what D4's grade penalty means for a melee weapon;
- Kung Fu G1 to G5 setting those numbers in the open world, the way Expert Marksman sets Aim.

Alternatively, the fix can name the gate that owns NPC melee, give the reason, and add a line in L.

### Minor findings

**M-1. Near misses do not pin in two walkthroughs.**
- *Problem:* D1 (L292) gives a Medium near miss 10, and the ×1.5 applies only to a Very loud weapon. WPN.HGN.0057 is Loud (L55), so three near misses make 30, under the pin at 40. This affects field 10 skill 3 (L615) and field 29 step 5 (L772).
- *Fix:* use four near misses. Skill 3 then comes to about 1.6 s, and the summed edge to about 6.9 s. Also, in field 29 step 5 the fifth man should fall back for 10 s before he runs (D3 L313).

**M-2. Field 15's kit gap is understated (L655 to L658).**
- *Hollow-point:* a head hit is 138 and an arm hit 27.6. One head and one arm (165.6) drop a 150 soldier, so "one head and two arms" is one hit too many. The hollow-point edge is about 2.9 s rather than 1.0 s, and the kit gap is about 5.1 s rather than 3.2 s. The C2 test still passes, but narrowly.
- *AP:* the in-bracket AP load (AMO.HGN.0015, $187, A2) passes car doors and is not weighed.
- *Skill 1:* field 10's cadence of 0.35 s a shot (L607) is slower than the 0.25 s settle. So skill 1's rise from 55% to 75% is asserted, not derived from B3.

**M-3. The armour rule is not monotone in pen (A4 L156 to L158).**
- *Problem:* the total harm to drop a target depends on pen like this:

  | Pen against the armour class | Harm to drop |
  | --- | --- |
  | Below | Health + 0.8 × pool |
  | Equal | Health + pool |
  | Above | Health |

  So against tier 2, AP needs 8 torso hits and ball 7 (Fight A). A $187 box of AP is worse than a $59 box of ball against the armour it is bought for.
- *Contradiction:* G2 L456 says "crush (pen 2): breaks armour pools fastest". Under A4 that is false: pen below the class strips a pool at full harm.
- *Fix:* say which shape is meant, or adjust the fractions (see O-2).

**M-4. Stage assignments are missing in A1 and B.**
- *Multipliers with no stage:*
  - B2's posture multipliers;
  - held breath (L191);
  - the driver's ×2 (L220).
- *Crouched plus irritant:* the worked example puts crouched in stage 7 (L60). B2 also puts the irritant's +100% in stage 7 and says sway percentages in one stage add (L188). So crouched plus irritant gives ×1.8 if added and ×1.6 if multiplied.
- *AM sway:* the AM's "sway ×3 from the shoulder" (G2 L492) exceeds A1's 250% ceiling (L53), unless ×3 is part of its family base.
- *Fix:* state the stage of each multiplier and settle the AM case. Name E2's added noise percentages (L357, ED-528) in A1 as the exception to "stages multiply".

**M-5. The DMR timings are misread (B3 L197, B4 L202).**
- *Settle:* B3 takes Gate 16's 0.8 s movement settle (gate-16 L43) as the DMR's recoil settle. Gate 16 L204 gives a 0.5 s follow-up, and G2 reads it correctly.
- *Follow-ups:* B4 leaves out the DMR's 0.5 s, the anti-materiel bolt's 1.5 s and the semi-automatic AM's 0.6 s (Gate 17 ED-368; gate-17 L56).
- *Fix:* correct B3 and add the three follow-ups to B4.

**M-6. Some family facts are not carried into B.**
- *Missing facts:*
  - the LM bipod cuts the climb by two thirds (gate-17 L52; B2 takes only "sway halves");
  - Gate 15's held-sway onset (L34: 3 s held for one family against 1.5 s for the rest; B2 states no onset);
  - B6 gives LM and MM a rounds-a-minute budget (L215), but their rows carry no heat key, so what "Full" does to them is not stated.
- *Fix:* add these to B.

**M-7. Some keys are placed without a use.**
- *Unused keys:*
  - Gate 24's `disarm_pct` (gate-24 L64; −50 and −75 on GRP.0711 and GRP.0712) has no disarm chance to act on, because C4's wrap pull is certain.
  - `flash` (MUZ.0121) and `draw` (GRP.0702) are not placed in E1.
  - Gate 26's `projectiles` and `pass` have no harm rule.
  - F1's `gun_arm` "at the tier's share" does not say what share a gun has.
  - D4 does not say whether co-op crewmates can copy recipes (gate-26 L706).
- *Fix:* give each key its use, or say it has none here.

**M-8. Gate 10's ask is half answered.**
- *Problem:* Gate 10 (L587) and XL-080 ask for combat_stats "keys and ranges for weapons, armour and ammo". The gate gives keys (G1) and chrome's bounds (F1), but no per-key ranges for weapon, armour and ammo keys, which Gate 10's K3 check needs (gate-10 L290).
- *Fix:* state where each range comes from, for example the min and max of the owning gate's rows, with A1's floors.

**M-9. The melee numbers are lopsided (C3, C4; placeholders for Gate 28).**
- *Head ×3:* the High line takes A2's head ×3 (L259 with L74). A G3 Even Heavy on the High line does 198, enough to drop a soldier in one hit, and a G5 Even Light does 135.
- *Posture:* L263 does not say whether a block's posture cost is taken before or after the zone multiplier. A blocked G4 or G5 closer at Mid (117 or 135) breaks posture 100 at once.
- *Lean:* Pace moves only recovery (L239), and chains skip recovery. So at G5, Lean Power (60/120) does twice the harm of Lean Pace (30/60) for only 120 ms more recovery per Light.
- *Fix:* placeholders for Gate 28; at least say whether the zone multipliers apply to melee (see O-1).

**M-10. The harm steps are uneven (A2).**
- *Problem:* `hit_step +1` turns Heavy 46 into Massive 100. So a Heavy row on Hot or hollow-point drops a 100-Health grunt, or an unarmoured player, with one torso hit. Yet Medium and Heavy both need three torso hits on 100 Health.
- *Fix:* tune at Gate 28 (R-10).

**M-11. Expert Marksman's steps are finer than Gate 7's.**
- *Problem:* D2 (L308; ED-527, logged) gives G2 Aim 6 and G4 Aim 8. That is finer than Gate 7 C5's tier steps (L277, which would give Aim 5 and Aim 7).
- *Fix:* note the reading in section L. Say whether a firmware follower also takes the tier's Health and break point.

**M-12. MI-181, The Seconds, is missing from field 3 and from the record's claim at L878.**
- *Problem:* it lands at Gate 27 through gate-02 L416.
- *Fix:* list it in field 3 with its Fix lines, which C3, D5 and field 17 already keep in substance.

**M-13. Walkthrough slips.**
- *The slips:*
  - **Field 8 (L596, L601):** the crew has S1 and S2 pistols, but a "dropped rifle" appears later.
  - **Field 28 step 7:** the fight ends at 0:50, not 0:30.
  - **Fields 8 and 28:** a street-crew grunt drops his weapon, but D3 (L313) has only henchmen drop theirs.
  - **Field 28 step 9:** the bar lead is heard within 6 minutes, against Gate 11's one lead per 10 minutes (gate-11 L288).
- *Fix:* correct each step.

**M-14. Break-point details (D3 L312 to L314; XC-31 is logged).**
- *The gaps:*
  - "Hold exactly" fails for a soldier squad of seven: they break at 5 of 7, before three quarters are down.
  - That a suppressed man gets +2 and not +3 rests only on the words "at most two tenths".
  - "The leader" is not defined for an NPC squad.
- *Fix:* qualify "exactly", spell out the +2 rule, and define the leader.

**M-15. Gate 32's Plumb Drops loses part of its effect silently.**
- *Problem:* its "Aim sway −60%" (gate-32 L286) is cut to −50% by A1's floor, and F2 does not note it.
- *Fix:* note the cut in F2, or exempt Plumb Drops from the floor.

**M-16. D1 is silent on Juiced adults.**
- *Problem:* the GDD's Juice entry gives immunity to suppression and tasers, but Gate 19 L451 reads it for Stun only.
- *Fix:* say whether a Juiced adult can be pinned.

**M-17. The aim slowdown can find bodies the player cannot see.**
- *Problem:* B2's slowdown (L192) acts "over any adult body". That includes bodies in foliage, smoke or the dark (P7, P13).
- *Fix:* limit it to bodies in view.

**M-18. C6's lanterns warn when the map's do not.**
- *Problem:* the map has the lanterns "hiss when they get wet" (map ledger L817). C6 (L284) has them hiss 1.0 s before each wave.
- *Fix:* mark this as the gate's own reading, or move the cue.

**M-19. The R-8 wording contradicts itself.**
- *Problem:* L124 says a scout is never "given an effect", but L126 has an area knock him down, which ED-011's canon allows.
- *Fix:* write the knockdown into L124's rule.

**M-20. Two rules apply to DS rows with no order between them.**
- *Problem:* A3's Beam rule (L114) and `ash_s`, which is a Massive hit (G1 L436), both apply.
- *Fix:* say which governs.

**M-21. A2 L80 does not say which zone a Shot cone's pellets hit.**
- *Fix:* state the zone rule for pellets.

**M-22. Two of field 11 and 14's numbers do not match their sources.**
- *Problems:*
  - Field 11 counts hours from Known, but the combat stock opens at Stranger and Friend of the House.
  - Field 14's "$150k training each" (L651) is only the second step. Grunt to specialist costs $50k + $150k (Gate 7 C2).
- *Fix:* correct both numbers.

**M-23. D4's tier grade (L321) does not say whether fitted parts count toward a weapon's street-ladder band.**
- *Fix:* say whether they count.

**M-24. D4 leaves out the armory's armour.**
- *Problem:* D4 stands the Locker in Gate 7's armory (L319), but the armory also gives henchmen "better guns and armour" (gate-07 L213). The armour half has no rule here.
- *Fix:* add a rule for it, or name the gate that owns it.

### Optional

- **O-1.** A separate melee zone table would keep the stance game a real guess rather than "always High" (M-9). For example: High ×1.5, Mid ×1.0, Low ×0.8.
- **O-2.** A rule that the pool always loses the full harm makes pen monotone. Harm to drop would be Health + 0.8, 0.5 or 0 × pool, for pen below, equal to and above the class (M-3).
- **O-3.** Gate 28 could give LM and MM rows a heat key (M-6).
- **O-4.** "Posture", "riposte" and "finisher" are generic words, are already in the GDD and SB-008, and suit MD-03's feel. Gate 3's screen may still look at them alongside field 1's names.

### Earlier passed gates still stand

The checker, run read-only, lists 27 passed gates on record: 1 to 26, and 32.

**Does not stand:** Gate 22. WPN.LEG.0003 does not stand as written while C3 narrows its bullet parry (R-1).

**Stands, with two readings to note and one hand-off unanswered:** Gate 7.
- What matches: B2 Health 100, B3's injury rows, C2's tiers (100/150/200/250), C5's prices.
- Readings to note: Expert Marksman (M-11) and the armory's armour (M-24).
- Unanswered hand-off: melee skill and Kung Fu in the open world (R-2).

**Stand:**
- **Gate 1.** No XG row owned; MI-041 landed.
- **Gate 2.** The template is met, and the three duellists are named. MI-181 is missing from the record (M-12).
- **Gate 4.** F006, F049, F080 and F112 match.
- **Gate 6.** E's curve is kept until Rachel rules (XC-30, XQ-110). The D.6 and D.7 quotes match F4.
- **Gate 8.** A4 holds.
- **Gate 9.** It has no friendly-fire rule, so field 21's rule is new rather than a change.
- **Gate 10.** Keys stand; ranges are M-8.
- **Gate 11.** Bar talk stands; the timing slip is M-13.
- **Gate 12.** GP-01, GP-09 and GP-13 are answered.
- **Gates 13 to 21.** Every row is read as written. M-5 and M-6 are slips in Gate 27's own text.
- **Gate 23.** The fence ladder and the frisk are only cited.
- **Gate 24.** The six steps are placed as A1 gives them.
- **Gate 25.** Two tags give 19%, as D5 uses.
- **Gate 26.** A1 and A5 are read as written, and recipes travel in the Locker.
- **Gate 32.** C1, C3 and C4 are placed (M-15).

### What I read

**The brief and program files.**
- The brief (reviews/gate-27/brief_a1.md) and PATHS_IN_THIS_REPO.md.
- 00_program.md: R-4, R-5, R-8, R-9 and R-10.
- 01_roadmap.md: C0 (a) to (l), S1 to S4, and entry 27.
- tools/check_gates.py, which I read and ran once, read-only, to list the passed gates.

**The deliverable.** gates/gate-27_combat_model.md, all 893 lines.

**The logs.**
- 04_decisions_log.md: ED-011, ED-302, ED-506, ED-507, and ED-520 to ED-531.
- CROSS_THREAD_QUESTIONS.md: XQ-109 to XQ-111.
- working/conflict_register.md: XC-30 and XC-31.

**Passed gates.**
- Gate 1: B and E.
- Gate 2: pillars, template, D field 17, and the session 6 addendum.
- Gate 4: the F-rows cited.
- Gate 6: D.6, D.7, E and G.
- Gate 7: B2, B3, C2, C5 and E.
- Gate 8: A4.
- Gate 9: the crew rules.
- Gate 10: L290 and L587.
- Gate 11: B2.
- Gate 12: C and the GP rows.
- Gates 13 to 22: every WPN and HNT row, by script; the A3 and B tables; Gate 22's B, rows, record and ED-422.
- Gate 24: A1, A2 and the parts cited.
- Gate 25: the tag rule.
- Gate 26: A1, A4, A5 and the loads cited.
- Gate 32: C1, C3 and C4.
- gates/cross_system_table.md: XL-020 and XL-080.

**Ideas.**
- working/sandbox_idea_ledger.md: SB-008, SB-063, SB-072 and SB-074, with their critics.
- sources/gdd/appendix_d_era2_sandbox_content_v1.md: SB-008.
- sources/map/map_idea_ledger.md: MI-041, MI-181, and the ledger's "Where it lands" lines.
- The GDD PDF, through pdftotext in /tmp: Section 8's dojo line and Juice.

**My scripts.** /tmp/g27review/keys.py, fam.py, and an evidence-quote checker that I fed through stdin. All are read-only, outside the repo, and write nothing to it.

**Not read.** P/working/held_reviews/ (ignored, as the brief says) and the local /mnt/project-files/.

**Nothing changed.** Nothing in the repo was edited or committed. A file write I attempted to /tmp was refused, so this message is the only copy of the report.

Verdict: REVISE
R-1: C3 narrows Gate 22's Ploughshare bullet parry (Mid window; pistol, rifle or shotgun) to Tight and Pierce Medium or lighter, with no logged decision, XC entry or line in L.
R-2: No NPC melee numbers by tier, and no open-world effect for Gate 7's Kung Fu pack.
M-1: Three Medium near misses make 30, not a pin (field 10 skill 3, field 29 step 5).
M-2: Field 15 understates hollow-point (head plus one arm drops a soldier); the kit gap is about 5.1 s, and AP is not weighed.
M-3: The A4 armour rule is not monotone in pen (AP worse than ball against tier 2), and it contradicts G2's crush line.
M-4: Stages for posture multipliers, held breath and the driver's ×2; the irritant against crouched; AM ×3 against the 250% ceiling; E2 as the exception.
M-5: B3 misreads the DMR's settle; B4 omits the DMR, AM bolt and semi-AM follow-ups.
M-6: LM bipod climb cut, held-sway onset, and LM and MM heat are missing from B.
M-7: disarm_pct, flash, draw, projectiles, pass and F1's gun_arm have no defined use; co-op recipe copying is not stated.
M-8: No per-key ranges for Gate 10's K3 (XL-080).
M-9: Melee: High line ×3, posture cost before or after zones, Lean Power nearly dominates Lean Pace.
M-10: hit_step Heavy to Massive is a large jump; Medium and Heavy both need three torso hits on 100.
M-11: Expert Marksman's finer Aim steps are not noted against Gate 7 C5, and the tier's Health is not stated.
M-12: MI-181 is missing from field 3 and from the record's claim at L878.
M-13: Walkthrough slips: pistols and a rifle, 0:30 for 0:50, a crew grunt drops a weapon, the bar lead within 6 minutes.
M-14: "Hold exactly" fails for a soldier squad of seven; the +2 cap rests on one phrase; "the leader" is undefined.
M-15: Plumb Drops' −60% is cut to −50% by the floor, with no note.
M-16: D1 is silent on Juiced adults and suppression.
M-17: The aim slowdown can find unseen bodies.
M-18: C6's lantern hiss as a warning differs from the map text.
M-19: R-8 wording: "never given an effect" against the knockdown.
M-20: The DS Beam rule against ash_s: which governs is not stated.
M-21: There is no zone rule for Shot cone pellets.
M-22: Field 11's trust level; field 14's training cost is one step only.
M-23: The tier grade does not say whether fitted parts count.
M-24: The armory's armour has no rule.
