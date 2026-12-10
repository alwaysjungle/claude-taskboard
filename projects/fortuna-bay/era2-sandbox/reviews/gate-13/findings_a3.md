Reviewed commit: 0a7f19672c2b4a047feac43d0d2f50160882163f
Deliverable: gates/gate-13_melee.md
Critic: Claude Code general-purpose subagent, Opus 5.5, max effort, launched 2026-12-10T11:47Z
Started: 2026-12-10T11:47Z
Finished: 2026-12-10T12:23Z
Tool calls: 95 before this handback
Verdict: PASS

### Criterion (1)
Met: yes
> E: gates/gate-13_melee.md L98: "Every other field holds the value below, so each row has every field of the Items sheet (B2, B3, B4)."
> E: gates/gate-10_item_database.md L240: "A cell holds a value or one token, never both, and never a comment."
> E: gates/gate-13_melee.md L112: "Store; Drop (gang NPCs carry and drop melee)"

K1 asks that every row has every Gate 10 field.
- For the 70 table rows, C1's defaults plus each row's own columns resolve every B2, B3 and B4 field. I checked this field by field with a script.
- The six prose rows (0065, 0066, 0067, 0072, 0073, 0076) give their own cells, and C1 fills the rest.
- PENDING tokens appear only where another gate owns the field: `maker` PENDING:G23 on store rows, `web_markup` PENDING:G92, and `more=PENDING:G27`.
- Some values are wrong or carry comments (M-3; a2 M-7 is still open). No field is missing, and fixing those values changes no other gate's design. They are Minor.

### Criterion (2)
Met: yes
> E: 01_roadmap.md L136: "Blades (knives, swords of every tradition, axes), blunt (clubs, bats, hammers, maces), polearms"
> E: gates/gate-13_melee.md L90: "hammers and maces (0037 to 0040, the flail 0040 among them)"
> E: gates/gate-21_faction_scifi.md L91: "the Iron Hogs' heavy chain (a MEL kind)"

Every group in the roadmap entry has rows. Counts are of the 70 table rows:
- knives and daggers 8;
- swords of many traditions 23, short swords 1;
- axes 3;
- clubs and bats 4, plus the two skillets;
- hammers and maces 4, the flail among them;
- polearms and staves 8;
- chain and flexible weapons 8, the urumi among them;
- martial-arts weapons 4, hand weapons 3, shields 2, primitive 2;
- the GDD's named melee: the Crow-arang 0065, the prop broadsword 0066 and the Cast-Iron Skillet 0067.

Against the gate's own list (B), every id from 0001 to 0076 appears once, 76 rows in all (L256).

Some notable types are still missing (M-12), as a1 M-7 and a2 M-12 said; both are still open in the ledger. Passed Gate 21 already routes the heavy chain to Gate 28. Adding a row changes no other gate's design, so this stays Minor.

### Criterion (3)
Met: yes
> E: gates/gate-06_stats_kit_rating.md L378: "Items of one grade, slot and price differ only in spread"
> E: 04_decisions_log.md L352: "Gate 6 G's same-price and dearer-row rules run inside one family of a slot"
> E: gates/gate-13_melee.md L70: "Maces and hammers (with the flail 0040) | Medium | Tight"
> E: gates/gate-13_melee.md L271: "The hammer and the flail break armour (one family: Tight parry, ×1.2)"
> E: gates/gate-13_melee.md L410: "A3's Flails row is deleted, the flail 0040 is one of the maces and hammers"
> E: gates/gate-13_melee.md L218: "Kusarigama, curio, snaring | K | O | OS | $46,500 (G4) | 1 | Power | 3"

**a2's R-1, point by point against its "A fix must show" list:**
1. *One handling model for the flail, by route 1 or route 2.* Route 1 is taken.
   - A3 no longer has a Flails row. The v3 row "Flails | Medium | None | ×1.3" is deleted.
   - A3's maces row names the flail (L70), and B lists the flail with the maces (L90).
   - D1's G4 line gives the hammer and the flail the facts of their one family (L271).
   - No other gate mentions a flail.
   - Met.
2. *A corrected v3 note.* The v4 note states the change (L410). The v3 note at L400 stays as history and no longer contradicts A3. ED-318 logs the fix. Met.

**a1's R-1 still holds:**
- ED-316 is logged (decisions log L352; the gate at L344).
- D2 runs the check across families (L274 to L286).
- 0057 costs $46,500 with mlpr 3, above 0053 at $40,000.
- The flint knife 0001 is filed with the knives, so 0001 to 0004 is a durability step inside one family (L268).
- A2 states the long-gun place (L47).

**My own check of the rows** (a script over all 70 table rows; the six prose rows by hand):
- Every price sits in its band, and every tier matches it: G4 is tier 1 from F001, G5 is tier 2 from F002.
- mlpr is 1 to 5 everywhere. Every lean is Power, Pace or Even.
- Inside one family and slot, rows at the same price differ in lean.
- A dearer row buys one of two things:
  - durability: 0068 and 0070 over 0016 and 0018; 0074 and 0020 over 0019; 0069 over 0021;
  - one trick: 0062 over 0023; 0025 over 0024; 0056 over 0055; 0057 over 0053.
- Every trick row costs more than the trick-free rows of its group and grade.
- Where families share a slot, D2 shows that each wins one fact and loses another. The only pair it does not list is primitive against maces (a2 M-4, still open).
- D1 gives three rows another family's trait (M-1). No K3 result rests on those phrases, because each of the three rows is alone in its slot at its grade.

### Criterion (4)
Met: yes
> E: gates/gate-13_melee.md L365: "Names are by kind or generic historic terms; no maker or model name"
> E: 00_program.md L34: "Public-domain historic and legendary names (katana, urumi, Excalibur, Greek fire) are allowed."
> E: gates/gate-03_originality_bible.md L71: "the Crow-arangs' gadget name is kept on Gate 1's reading of D-65 and D-66 and is put to Rachel (G3)"

I read all 76 names. Each one is one of these:
- a name by kind, for example "Heavy butcher's cleaver" or "Bronze-faced round shield";
- a public-domain historic term, for example katar, gladius, kusarigama or urumi;
- a canon story name: the Crow-arang, the Cast-Iron Skillet or the Blood-Seasoned Skillet.

I found no maker name, model name, catchphrase or franchise look. The Crow-arang is a canon parody; Gate 3 keeps it, and it is put to Rachel (XQ-66).

### Criterion (5)
Met: yes
> E: sources/gdd/appendix_d_era2_sandbox_content_v1.md L125: "flint knife, club, sling, atlatl and dart, stone axe, bolas"
> E: sources/gdd/appendix_d_era2_sandbox_content_v1.md L127: "longsword, arming sword, katana, nodachi, dao, jian, kris, scimitar, halberd, glaive"
> E: gates/gate-13_melee.md L88: "long 0041 to 0049, 0075; whip 0050 to 0057. Every class has items."

- **SB-001 families 1 to 3.** B maps every melee type these families name to rows (L84 to L86). The sling, the atlatl and the bolas are ranged weapons, which belong to Gate 14.
- **SB-008's reach classes.** Hand, short, medium, long and whip all have rows (B, L88). I grouped every table row by reach with a script, and none of the five classes is empty.

### Criterion (6)
Met: yes
> E: 01_roadmap.md L137: "Troop 66's arms are never offered to the player"
> E: gates/gate-13_melee.md L296: "D-59's reading already gives the scouts bats: no scout's bat is ever offered, dropped, taken or sold"
> E: sources/story/pending_directions_b11.md L17: "D-59 settles the Troop 66 weapons part of ruling 8 (bats; relentless"

- Section E says that no scout's bat is ever offered, dropped, taken or sold (L296).
- No row's `source` can be met through a scout: no Drop, Steal, Win or Reward from the troop (L297).
- No row is a gift, loan or reward from the troop (L299).
- I read every row's `source` and `era_2` cells; none of them names the troop.
- Whether the troop carries any other arms stays open as XQ-68 (L353), as the roadmap entry asks. The question register still carries the v3 wording of XQ-68 (M-7).

### C0 (a)
Met: yes
> E: 01_roadmap.md L132: "each weapon family has its handling model (how it feels, what skill it rewards), its place in the economy and its era"
> E: gates/gate-13_melee.md L368: "Minute one: a bat or a machete from a counter swings right (A3)."

The Phase 2 preamble asks each family for a handling model, a place in the economy and an era.
- A3 gives every family its reach, parry window, tempo, trait, economy and grades, as numbers or named rules.
- A2 gives reach and carry.
- The record runs from minute one to Era 1 with named rows and prices.

Two layers are thinner than the rest. Weight classes have no stated cost (M-4), and the axes' "cheap repairs" is not a mechanic (M-8). Fixing either changes no other gate's design.

### C0 (b)
Met: yes
> E: gates/gate-13_melee.md L369: "Gate 6, 8, 10 rules kept; D-59 to D-61; no conflict register entry needed"
> E: sources/map/map_idea_ledger.md L2926: "Duellists are adults, and grounds are never seal sites."

- **Story canon.** Section E keeps D-59 to D-61 (Troop 66) and ED-011. The GDD's named melee keeps its canon form.
- **Map program.** MI-181's duellists are adults, and the society rows 0072 and 0073 keep that.
- **Passed gates.** I found no contradiction. Three readings of passed gates are worth recording, and they are in Minor findings:
  - Gate 4 I14 for prize weapons the player carries (M-11);
  - Gate 2 field 15's in-rank sabre gap (M-6);
  - Gate 7 D's carry limits for shields (M-9).

### C0 (c)
Met: yes
> E: gates/gate-13_melee.md L370: "doc04 rows given for 0005, 0065 to 0067 and 0076"
> E: sources/story/story_plan_doc/doc04_narrative_rules.md L751: "minivan drive-bys, oat-milk smoke bombs, counterfeit-cash cannons, chains, harpoons"
> E: gates/gate-08_era_line.md L376: "The story's grounded weapons are World"

- The GDD items that Gate 13 touches carry their DOC-04 rows:
  - the cleaver squads' cleaver 0005 (row 97);
  - the Crow-arang 0065 (row 143);
  - the prop broadsword 0066;
  - the skillets 0067 and 0076 (row 123).
- Era states match Gate 8. The skillets are Nothing in Era 1 (XG-065). The Crow-arang is not shown in Era 1 (row 143). Grounded weapons are World (XG-092).
- In Era 1 the society lends no sabre to the player (L251), so nothing above the Era 1 line is shown.
- Row 97's "chains" has no row yet (M-12).

### C0 (d)
Met: yes
> E: gates/gate-04_economy_model.md L343: "Weapons, rocks to anti-materiel and heavy | $0 to $5M"
> E: gates/gate-13_melee.md L32: "$40,000 | $30,000 to $49,999 | 1 (F001, from $25k)"
> E: gates/gate-06_stats_kit_rating.md L379: "1 to 5 points; better durability only at a higher price"

- The ladder, $100 to $160,000, sits inside F080's $0 to $5M.
- G4 and G5 take tiers 1 and 2 from F001 ($25k) and F002 ($100k). Both sit below their bands' floors, and no band crosses a tier edge (L35).
- I checked every table row's price against its band, and all fit.
- Better durability comes only at a higher price.
- Every trick row is G4 or G5, so each is priced on F001 or F002 at its grade (Gate 6 C.6).
- The prize and loan rows are Not cash, with F039 or F062 as their reference.

Two notes:
- Drop gives G4 and G5 rows a free route that has no door (M-2).
- Gate 4's consistency check still says weapons start at $25k a slot (O-4).

### C0 (e)
Met: yes
> E: gates/gate-03_originality_bible.md L316: "The Crow-arangs are kept on Gate 1's reading of D-65 and D-66, which cover a parody"
> E: gates/gate-13_melee.md L104: "kept, put to Rachel (Gate 3 A4, G3; XQ-66)"
> E: gates/gate-13_melee.md L336: "No nunchaku, no sai, no bundled staff-and-twin-sword set in any catalogue row"

I believe no name is a real trademark, model name, catchphrase or franchise look.
- ED-295 keeps out the nunchaku, the sai and a staff-and-twin-sword set. Together these would read as a well-known franchise's look (Gate 3 XO-03).
- The Crow-arang is a canon parody. It is kept on Gate 1's reading and put to Rachel.

### C0 (f)
Met: yes
> E: 00_program.md L40: "No Troop 66 scout is ever hurt"
> E: gates/gate-13_melee.md L300: "No row describes harm to a minor."
> E: gates/gate-13_melee.md L220: "the chain wraps an adult opponent's weapon arm for one exchange, once per fight"

R-8 holds.
- A scout who is knocked down always gets up unhurt (ED-011; E at L298).
- The disarm, Link and Snare tricks work on adult opponents only (L298). The Link text (L234) and the Snare text (L220) now say "adult" themselves.
- No row describes harm to a minor (L300).

### C0 (g)
Met: yes
> E: working/sandbox_idea_ledger.md L489: "back-shelf G4 curios keep Gate 6's half-share spread; unique spreads are G5 unique kit"
> E: working/sandbox_idea_ledger.md L490: "a family mechanic like the whip's disarm is its one trick, priced as one (Gate 6 G)"
> E: gates/gate-13_melee.md L254: "Critic A (rename the black-bordered calling cards, a term C.4 uses): no row names a calling card"
> E: gates/gate-02_pillars_and_template.md L416: "MI-181 | The Seconds | 70 (the spec, on the competition list); 13; 15; 27"

- **Adopted sandbox ideas.** The ideas that land here are carried: SB-001, SB-004, SB-008, SB-014 and SB-076 (F). SB-076's three Fix lines are met:
  - air, flare and disguised guns go to other gates;
  - the curios keep a half-share spread;
  - each family mechanic is one priced trick (0056, 0057).
- **Declined ideas.** SB-063, SB-064 and SB-075 are named for the gate. Each is considered, and the decision is recorded (L313 to L315).
- **Map ideas.** MI-181 lands here through Gate 2's table (L416). It is carried with every Fix line (L254, L322).
  - Gate 1 E lands no other MI idea here (L323).
  - In the map ledger, the other landings that say "Gates 13" name map-program gates.
- The curio note states its spread claim too widely (M-10).

### C0 (h)
Met: yes
> E: gates/gate-13_melee.md L354: "One per world (Unique), with XQ-70: a later winner gets F062's pot only"
> E: CROSS_THREAD_QUESTIONS.md L39: "One per player, kept with XQ-70's answer"

Everything that waits on Rachel or the story thread is marked open:
- the Crow-arang name (XQ-66);
- the troop's other arms (XQ-68);
- the skillet count (XQ-72);
- the sabres' Era 1 view (XQ-43);
- the DOC-04 export (R-9).

None is presented as decided. The register still holds the v3 text for XQ-68 and XQ-72 (M-7), which is an out-of-date record.

### C0 (i)
Met: yes
> E: 04_decisions_log.md L354: "Version 4 fixes a2's R-1 (the flail is one of the maces and hammers; A3's empty Flails row removed)"
> E: gates/gate-19_less_lethal_tools_improvised.md L361: "Gate 13's facts are as its A3 table gives them."
> E: gates/gate-13_melee.md L379: "Passed gates cited at their current versions; DOC-04 read from the 9 Dec export (R-9 pending)"

- Every passed gate that Gate 13 touches still stands (table below).
- No passed rule changes without a logged decision. Version 4's one design change, the flail's family, is logged as ED-318.
- Gate 13 reads Gate 4 I14 for prize weapons the player carries. The reading fits I14's own scope (trophies) and Gate 9 A2, but it is not logged (M-11).
- Passed Gate 19 builds on version 4 (ED-384) and agrees with it. One difference: Gate 19 gives its own Heavy back-sling rows a sprint cost, and Gate 13 states no cost for weight (M-4).
- DOC-04 is cited from the 9 December export and is marked pending (R-9).

### C0 (j)
Met: n/a
> E: 01_roadmap.md L45: "Every activity that has a reference Rachel named (program R-5) states how it delivers that feel."
> E: 01_roadmap.md L50: "A competition is any contest with an audience and a result: a win, a place, a title or a pot."
> E: gates/gate-13_melee.md L376: "C0 (j) feel | Yes | No competition here"

This does not apply, because Gate 13 is a catalogue.
- It holds no activity with a reference that Rachel named. R-5's list names none for melee; its superhero brawler is for the Dark Stalker's pursuit.
- It holds no competition. The duels are Gate 70's and Citizen Strike is Gate 71's; the rows here are only their kit and prizes.

A3's feel column goes beyond what (j) asks.

### C0 (k)
Met: yes
> E: 04_decisions_log.md L23: "a scout may be knocked down or run over in play, and always gets back up unhurt"
> E: gates/gate-13_melee.md L298: "Under ED-011 a scout may be knocked down and always gets up unhurt."

Section E follows ED-011, the logged answer to XQ-11:
- a scout may be knocked down and always gets up unhurt;
- the tricks that hold or disarm work on adults only;
- nothing of the troop's is offered, dropped, taken or sold.

### C0 (l)
Met: yes
> E: gates/gate-13_melee.md L377: "No sharpening loop: repair is Gate 6 E's store or bay job, paid once"
> E: gates/gate-06_stats_kit_rating.md L336: "Each repair takes 1 to 5 points off the item's maximum condition"

There is no preparation loop. Repair is a paid job at a store or bay (Gate 6 E). Each repair costs maximum condition at the row's mlpr, so durability is a choice made when buying, not a chore.

### Required corrections

None.
- Version 4 meets both points of a2's R-1, and a1's R-1 still holds.
- All my new findings are Minor under the strict test. In each one, either the governing rule is clear elsewhere (a logged decision, A3 or a passed gate), or the gate that owns the design is named and can build it without a change here.

The two closest calls:
- **D1's traits (M-1).** D1 reads armour and guard by action, while A3, ED-316 and D2 read them by family. This is the same shape of problem as a2's R-1, but the cases differ:
  - here every row's family is clear;
  - ED-316 settles a trait as a family fact, and D2 applies that explicitly;
  - the one later gate that has built on Gate 13, Gate 19, took the family reading.

  No later gate would build differently.
- **Drop on G4 and G5 rows (M-2).** Gate 23, not yet passed, builds loyal-house drops on this, G5 blades included. But:
  - drop tables, rates and condition belong to Gate 23 (its acceptance 3) and to Gates 27 and 45;
  - Gate 6 E's found-gear roll already sets condition;
  - Gate 10 E4 defines a store row's era_2 by its door.

  Gate 13 does not decide what those gates build.

### Minor findings

**M-1. D1 gives three rows a trait that A3 gives to another family.**
- The phrases:
  - the cleaver 0005 "chips guard" (L268), which is the axes' trait;
  - the cudgel 0035 "crushes guards where swords cut" (L269);
  - the poleaxe 0049 "breaks armour" (L272), which is the maces' trait.
- Each phrase follows the row's action (hack, crush, crush). That echoes A2 L39: "action decides how a hit meets armour and guard".
- But ED-316 makes a trait a fixed fact of the family, and D2 applies it:
  - the stone axe gives up the guard chip to the axes, though both hack (L282);
  - clubs give up the armour break to maces, though both crush (L284).
- Under an action reading, clubs would break armour too, and D2's medium-crush row would lose the fact it rests on.
- It is Minor because:
  - each of the three rows is alone in its slot at its grade;
  - ED-316 governs;
  - Gate 19 took the family reading (Gate 19 L384, L386).
- **Fix:** drop the three phrases, or list them in A3 as per-type exceptions with a logged reason. In A2, say that the guard chip and the armour break are family traits, applied on top of the action.

**M-2. Drop has no door on G4 and G5 rows.**
- C1 gives every store row Drop (L112), G4 and G5 included, with no door, condition or limit. At a store those rows are sold only at Friend of the House (L35). Gate 10 E4 allows that as their era_2, because a store row's era_2 is its door.
- The effect: a gang drop can hand over a $160,000 to $195,000 sword. Rachel's line that in Era 2 everything that makes you stronger costs money (Appendix C L297) then rests only on the drop rates that Gates 23, 27 and 45 set.
- Gate 23, not yet passed, already builds loyal-house drops on this (Gate 23 L283). Kuro-Kai members drop Tsurugi blades, and Tsurugi makes the G5 swords 0024 and 0025 (Gate 23's maker table). Gate 23 also points to "the condition its gate's drop rule sets", and Gate 13 has no drop rule.
- Passed Gates 14 to 17 keep graded rows to Store; Steal.
- **Fix:** give Drop to G1 to G3 rows only, or give Drop a door for G4 and G5. Name Gate 6 E's found-gear roll as the condition.

**M-3. Four cell values are off.**
- (a) `source` (L112) lacks Web. Yet `sold_where` is Both, with Base delivery for web orders (L114), and Gate 10 B2 lists Web as its own route (L263).
- (b) `source` lacks Steal. Yet Gate 23's counter stick-up takes up to 3 street rows priced under $18,750 (Gate 23 L300).
- (c) 0065, 0066, 0072 and 0073 inherit C1's "Any cash" (L116), though none of them is sold. 0067 and 0076 set NONE.
- (d) The society's loaned sabre 0072 inherits C1's Store; Bay repair. Say who repairs a loan.
- Still open as well: a2 M-7's comments in value cells (0067 `price`, 0073 `source`, 0076 `wear_per_use`, and 0067's NONE with a note).

**M-4. Weight classes have no stated cost.**
- Rows carry Light, Medium or Heavy, but no section says what Heavy costs.
- So D1 can treat the Heavy hammer 0038 and the Heavy flail 0040 against the Medium war hammer 0039 as a choice of lean alone. a2 M-4 already noted that their weight differs.
- Gate 19 gives its own Heavy back-sling rows a sprint cost (Gate 19 L111).
- **Fix:** state the cost of weight in A2, or mark it PENDING:G27.

**M-5. 0076's trick does not say whether it turns bullets.**
- The trick is "The skillet parry, kept" (L243).
- In the GDD, the Cast-Iron Skillet ricochets rifle rounds (p22), and the Blood-Seasoned Skillet's trick is a "skillet bullet-parry" (p23).
- Outside Citizen Strike, where 0076 can be carried, a bullet parry meets SB-008's limit as A3 restates it: bullets only for legendary or plated kit (L74).
- ED-317 logs only the Citizen Strike scope, for Gate 71.
- **Fix:** say whether the parry turns bullets outside Citizen Strike, and if it does, under which SB-008 head.

**M-6. Gate 2's in-rank sabre gap has no row below Champion.**
- Gate 2 field 15 sets an in-rank kit gap, from the society's loaned sabre "to the best a holder of that rank may bring (balanced sabre, …)" (Gate 2 L265).
- Gate 13 has two society sabres: the loaned 0072, and 0073, won only at Champion rank (L252). Below Champion, Gate 13 names no better sabre that a holder may bring.
- **Fix:** say which rows a holder below Champion may bring, or put it to Gate 70 as a question.

**M-7. The question register is out of date.**
- CROSS_THREAD_QUESTIONS.md still gives the v3 text for XQ-68 (L35) and XQ-72 (L39: "One per player").
- Gate 13 H asks the narrowed v4 questions (L353, L354).
- **Fix:** copy the v4 text into the register.

**M-8. Slips in A2, A3 and D2.**
- (a) A2's carry column puts hand reach in the pocket and short reach on the belt (L55, L56). Three rows break it, with no listed exception:
  - the katar 0013 (hand reach) rides on the belt;
  - the short knives 0001 and 0004 go in the pocket.

  The shield 0064 is listed as an exception (L47).
- (b) A3 gives clubs "G1 and G2" (L69), but the tetsubo 0036 is G3.
- (c) The axes' "cheap repairs" (L68) is not a mechanic. Repair cost comes from price and mlpr (Gate 6 E).
- (d) D2's short-cut row credits the martial-arts side (the kama 0060 and the butterfly swords 0061) with paired combos (L280). But the kama is a single sickle.

**M-9. Shields and carry.**
- The buckler 0063 takes the belt's one melee place. The round shield 0064 takes the sling's one long-gun place (L47; Gate 7 L333, L334).
- Three consequences:
  - SB-001's spear and shield (B L85: "spear 0042 and shield 0064") cannot be carried together;
  - the buckler rules out any belt weapon;
  - the short swords' "stab-and-shield rhythm" (A3 L66) works only with the round shield.
- Nothing says whether a shield is used with a weapon in the other hand.
- This sits inside Gate 7's limits (Gate 7 L340), so it is Gate 27's to build. **Fix:** say so in A2 and in the hand-off to Gate 27.

**M-10. The curio note's spread claim is too wide.**
- The note (L220) says each curio has "a lean no store row of its group carries".
- The store chain whip 0051 is a whip wrap that leans Power, like the curios 0055 and 0056. The claim holds only at G4.
- **Fix:** say "no G4 store row".

**M-11. The I14 reading is not logged.**
- 0073 and 0076 read Gate 4 I14 as binding trophies, not prize weapons the player carries (Gate 9 A2 carries them). No decision logs this.
- The reading fits I14's own words, whose examples are all trophies.
- But Gate 22 logged its own reading of I14 for legends (ED-418). Gate 14's Golden Flintlock BOW.0089 and Gate 15's 0046 raise the same question (XF-648, XF-653).
- **Fix:** log one reading for 0073, 0076, BOW.0089 and 0046, and say what a raid or a death does to each.

**M-12. Notable types are still missing.**
- a1 M-7 and a2 M-12 raised this, and both are still open (XF-646, XF-651). The missing types:
  - the Iron Hogs' heavy chain (GDD p9; DOC-04 row 97's "chains"). Passed Gate 21 L91 routes it to Gate 28;
  - the Triad hatchet (p7) and the stuntmen's switchblade (p15);
  - the balisong, karambit, pike, trident, war scythe, meteor hammer and macuahuitl, and a Korean sword.
- The short-swords family has one row (0014), against ED-006's "several original patterns".
- **Fix:** add rows, or name the gate that owns each type.

**Still open from earlier critics.** These are ledgered in XF-646 and XF-651, and the v3-to-v4 diff touches none of them:
- a1 M-3, M-8 and M-14;
- a2 M-4, M-6, M-7, M-8 and M-10.

### Optional

**O-1. Gate 14 reads the shared rules differently.** This is a clash note only; Gate 14 is passed and stands. Gate 28 will meet four differences:

| Topic | Gate 14 | Gate 13 |
| --- | --- | --- |
| Back-shelf door | Opens on its own families' contracts (Gate 14 L74) | Opens after all eight contracts, as SB-076 says (as does Gate 19) |
| Curio price and rarity | F004, $1.45M to $1.5M, Limited | $40,000 to $46,500, Rare |
| era_1 of story weapons | "The story's" (ED-309) | World (XG-092) |
| Grade model | A street ladder plus G1 to G5 | G0 plus a card grade |

One logged line would align them.

**O-2. One reading of Gate 6 C.6's "at its grade".**
- Gate 6 C.6 prices a trick item "on the C.6 stat-gear family (F001 to F005) at its grade" (Gate 6 L162).
- Gate 13 reads "at its grade" as the row's tier: G4 on F001 and G5 on F002. Gate 19's 0092 does the same.
- Gate 14 put its curios on F004.
- Logging one reading would settle it for Gates 15 to 27.

**O-3. Mark card and lean as working keys of `combat_stats`,** as Gate 14 does (ED-303). Gate 19 writes `parry=` and `tempo=` into each row, while Gate 13's C1 (L120) points to A3's family values. One form would help Gate 27.

**O-4. Gate 4's weapons floor.** Gate 4's consistency check (Gate 4 L429) says SB-001's weapons price inside C.6's tiers, from $25k to $5M a slot. Melee G1 to G3 sit at tier 0, below $25k but inside F080's $0 floor. A note in Gate 4 at its next touch would match them.

### Earlier passed gates still stand

All passed gates (1 to 12, 14 to 17, 19 to 21 and 32) still stand.

| Gate | What Gate 13 touches | Stands |
| --- | --- | --- |
| 1 | E: no other MI idea lands here | Yes (a1 M-14 is still open) |
| 2 | The MI-181 landing (L416); field 15's sabres | Yes (M-6, for Gate 70) |
| 3 | Names; the Crow-arang (A4); XO-03 | Yes |
| 4 | F001, F002, F039, F062, F080; I1; I14 | Yes (M-11, O-4) |
| 6 | C.6, E, G | Yes |
| 7 | D's carry limits | Yes (M-9) |
| 8 | Era states (XG-065, XG-092, XG-115) | Yes |
| 9 | A2 (carried weapons) | Yes |
| 10 | Schema, tokens, E4 | Yes |
| 12 | The XG rows; GP-12 | Yes |
| 14 | The Golden Flintlock (one per world); the Odd Shelf | Yes (O-1, O-2) |
| 15 | XQ-74 (the honour sabre takes XQ-72's answer) | Yes |
| 16, 17 | Compared only (their graded rows are Store; Steal) | Yes |
| 19 | Builds on Gate 13 version 4 (ED-384) | Yes (M-4) |
| 21 | Maps the cleaver squads to 0005; routes the heavy chain to Gate 28 | Yes (M-12) |
| 5, 11, 20, 32 | Not touched | Yes |

Clashes with gates that have not passed (noted, not judged):
- **Gate 22:** its legendary urumi agrees with Gate 13.
- **Gate 23:** its makers, stores and web counts agree with Gate 13. Its drops and its stick-up rest on M-2 and M-3.

### What I read

- **The brief and the checker.** The brief, and `tools/check_gates.py` in full.
- **The deliverable.** Gate 13 version 4 in full, 414 lines. I diffed it against the v3 archive (`working/gate-13_melee_v3_archive.md`).
- **Earlier findings.** `findings_a1.md` and `findings_a2.md`, in full.
- **Program files:**
  - `00_program.md`, sections 2, 3, 6 and 7;
  - `01_roadmap.md`: C0, K1 to K4, the Phase 2 preamble, entry 13, and Gates 27 and 28;
  - `04_decisions_log.md`: ED-006, ED-011, ED-290 to ED-318, ED-384, ED-418, and ED-428 to ED-437;
  - `CROSS_THREAD_QUESTIONS.md`: XQ-43 and XQ-66 to XQ-74;
  - `02_findings_ledger.md`: XF-645 to XF-653.
- **Other gates:**
  - Gate 2: field 15 and the MI landing table;
  - Gate 3: A4, XO-03 and the store names;
  - Gate 4: the F rows, I1, I14 and the consistency checks;
  - Gate 6: C.6, D.6, D.9, E and G;
  - Gate 7: D;
  - Gate 8: A2 and the XG rows;
  - Gate 9: A2 and X5;
  - Gate 10: A1 to A3, B1 to B4, E1, E2 and E4;
  - Gate 12: C and G;
  - Gates 14, 15, 16, 17, 19, 21, 22 and 23: the parts that touch melee.
- **Idea files.** `working/sandbox_idea_ledger.md`: the index, and the session 1 and 2 votes and Fix lines for SB-001, SB-004, SB-008, SB-014, SB-063, SB-064, SB-075 and SB-076. Also `working/ideas_session2.md`.
- **Sources:**
  - Appendix D: SB-001, SB-008 and SB-014;
  - Appendix C: Rachel's line on money;
  - the map idea ledger: MI-181, and the landings that name Gate 13;
  - `pending_directions_b11`: D-59 to D-61;
  - the DOC-04 export: rows 71, 77, 87, 97, 123 and 143;
  - the GDD PDF, through pdftotext, for every melee mention.
- **My own scripts:**
  - a row check over the 70 table rows: bands, tiers, leans and mlpr, with rows grouped by family, reach and action;
  - a check of all 53 evidence quotes above against the reviewed commit, using the checker's window. All 53 pass.
- **Not read:** `working/held_reviews/`, as the brief says.
- I edited and committed nothing in the repository. My scratch scripts are outside it.

Verdict: PASS
Required: none
M-1: D1 gives the cleaver, the cudgel and the poleaxe other families' traits by action, against ED-316, A3 and D2.
M-2: Drop on G4 and G5 rows has no door, condition or limit (Gate 23 builds G5 blade drops on it).
M-3: `source` lacks Web and Steal; never-sold rows inherit Any cash; the loaned sabre inherits Store and Bay repair.
M-4: Weight classes have no stated cost, so Heavy against Medium is no stated choice.
M-5: 0076's skillet parry does not say whether it turns bullets outside Citizen Strike (SB-008's limit).
M-6: Gate 2 field 15's in-rank sabre gap has no row between the loaned 0072 and the Champion's 0073.
M-7: The question register still holds the v3 text of XQ-68 and XQ-72.
M-8: A2, A3 and D2 slips: the carry column, clubs' grades, the axes' cheap repairs, the kama's paired combos.
M-9: Shields take the belt or sling place, so spear and shield cannot be carried together; shield use is Gate 27's.
M-10: The curio note's "lean no store row of its group carries" holds only at G4.
M-11: The I14 reading for carried prize weapons 0073 and 0076 is not logged (with BOW.0089 and Gate 15's 0046).
M-12: Notable types still missing (heavy chain, hatchet, switchblade and others); short swords have one row.
