Reviewed commit: 75707a979185d047f70ba1856ec8f9649b1ef70a
Deliverable: gates/gate-13_melee.md
Critic: Claude Code general-purpose subagent, Opus 5.5, max effort, launched 2026-12-10T02:59Z
Started: 2026-12-10T02:59Z
Finished: 2026-12-10T03:28Z
Tool calls: 92 before this handback
Verdict: REVISE

### Criterion (1)
Met: yes
> E: gates/gate-13_melee.md L97: "Every other field holds the value below, so each row has every field of the Items sheet"
> E: gates/gate-10_item_database.md L240: "A cell holds a value or one token, never both, and never a comment."
> E: gates/gate-13_melee.md L239: "Not sold (resale only)"
> E: gates/gate-13_melee.md L241: "lean=Power; `max_condition`, `wear_per_use`, `repair`, `mlpr` NONE (cast iron does not wear)"

Every field of Gate 10's Items sheet resolves for every row.
- C1 (L99 to L123) gives a value for each field.
- The 70 table rows set the 13 fields that vary.
- The six prose rows (0065 to 0067, 0072, 0073, 0076) list what differs from C1.
- IDs run from 0001 to 0076 with no gap, and each line names its first row.
- PENDING tokens appear only in fields that other gates own: maker and the AC store (G23), web_markup (G92), and combat_stats more= (G27).

Version 3's fixes are in place: Craft on 0001 to 0003, row 97 and XG-115 on the cleaver, Reward on 0072, and the skillets' cash and resale cells. Some format slips remain, but they change no build (M-7).

### Criterion (2)
Met: yes
> E: 01_roadmap.md L136: "Blades (knives, swords of every tradition, axes), blunt (clubs, bats, hammers, maces), polearms"
> E: gates/gate-13_melee.md L89: "swords-family rows only: European 0016, 0019, 0020, 0026, 0027, 0029"
> E: sources/story/story_plan_doc/doc04_narrative_rules.md L751: "minivan drive-bys, oat-milk smoke bombs, counterfeit-cash cannons, chains, harpoons"
> E: 01_roadmap.md L213: "No family or notable type is missing (the critic samples ten itself)"

Every part of the roadmap's list has rows. B's sword list now counts only swords-family rows, so a1 M-10 is fixed.

Some notable types are still missing (a1 M-7, ledgered as XF-646): the melee hatchet, the switchblade and DOC-04 row 97's chains. Adding them changes no other row, and Gate 28 (1) samples exactly this, so it stays Minor (M-12).

### Criterion (3)
Met: no
> E: 01_roadmap.md L60: "stat values sit inside the Gate 6 model's ranges and the catalogue shows a meaningful choice at each price band"
> E: gates/gate-13_melee.md L119: "parry and tempo = the family's (A3)"
> E: gates/gate-13_melee.md L68: "Maces and hammers (with the flail 0040) | Medium | Tight"
> E: gates/gate-13_melee.md L69: "Swings around a guard; rewards rhythm, punishes misses"
> E: gates/gate-13_melee.md L270: "war hammer 0039 Even, morning star 0038 Power, flail 0040 Pace"
> E: gates/gate-13_melee.md L270: "The flail swings around a guard; the hammer breaks armour"
> E: gates/gate-13_melee.md L399: "The flail 0040 is filed with maces and hammers (A3 had no flails family)"
> E: gates/gate-06_stats_kit_rating.md L378: "Items of one grade, slot and price differ only in spread"
> E: 01_roadmap.md L208: "Every weapon family's handling from Gates 13 to 22 is expressed in the model's terms"

I ran a script over the 70 table rows. The stat values hold:
- every price is in its band, with the tier that band gives;
- every trick row is priced above every trick-free row of its slot and grade;
- leans move at most half a share, mlpr is 1 to 5, and wear is 1% (1.5% on 0066);
- no row is strictly better than another at the same price.

a1's R-1, checked against its "A fix must show" list:
1. Met. ED-316 is logged, and D2 is the no-domination check.
2. Met for four of the five groups a1 named. Not met for the fifth (see below).
3. Met. 0057 is $46,500 with mlpr 3.
4. Met. 0001 is now filed with knives, so the step up to 0004 buys durability only.
5. Met. A2 at L45 and ED-316 state the long-gun place.

The fifth group was "closed" by moving 0040 into maces, on a false premise (L399).
- A3 still has a Flails family (L69: None parry, ×1.3, swings around a guard), and it now has no rows.
- Each row takes its parry and tempo from its A3 family (L119). Filed in maces, 0040 is Tight and ×1.2.
- D1 calls the three rows at $40,000 one family that differs only in lean, yet gives the flail the Flails family's trait.
- No decisions-log entry, XQ or ledger row mentions the flail. The move rests on the v3 note alone.

So the only flail has two handling models. Gate 27 (roadmap L208) and Gate 28 would each build differently depending on which line they follow, so this is Required (R-1).

Within one family at the same price, two other facts differ:
- Carry place: 0022 differs from 0019 and 0021, and 0024 from 0027.
- Weight: 0026 differs from 0023, and 0039 from 0038 and 0040.

The leans differ too, so nothing is dominated. But D1's "differ only in lean" overstates it (M-4).

### Criterion (4)
Met: yes
> E: gates/gate-13_melee.md L364: "Names are by kind or generic historic terms; no maker or model name"
> E: 00_program.md L34: "Public-domain historic and legendary names (katana, urumi, Excalibur, Greek fire) are allowed."
> E: gates/gate-03_originality_bible.md L316: "The Crow-arangs are kept on Gate 1's reading of D-65 and D-66"
> E: gates/gate-03_originality_bible.md L271: "Shisa Martial Supply, Slag Bros Armoury, Strike Lab"

I read all 76 names, including the new "Kusarigama, curio, snaring".
- Every name is a name by kind, a public-domain historic term, or a canon story name.
- None is a maker or model name.
- The Crow-arang is canon. Gate 3 keeps it, and it is put to Rachel (XQ-66).
- Shisa is cleared. AC and the Odd Shelf are screened at Gate 23.

### Criterion (5)
Met: yes
> E: sources/gdd/appendix_d_era2_sandbox_content_v1.md L125: "flint knife, club, sling, atlatl and dart, stone axe, bolas"
> E: sources/gdd/appendix_d_era2_sandbox_content_v1.md L127: "longsword, arming sword, katana, nodachi, dao, jian, kris, scimitar, halberd, glaive"
> E: sources/gdd/appendix_d_era2_sandbox_content_v1.md L237: "Hand, short (knife, baton), medium (sword, bat), long (spear, halberd), whip (urumi, chain)"
> E: gates/gate-13_melee.md L87: "long 0041 to 0049, 0075; whip 0050 to 0057. Every class has items."

- Every SB-001 melee item has a row. The paired sets stand in for the sets without nunchaku. The projectile items belong to Gate 14.
- All five SB-008 reach classes have items, and the script's reach lists match B's.
- The flint knife stays in SB-001 family 1.

### Criterion (6)
Met: yes
> E: 01_roadmap.md L137: "Troop 66's arms are never offered to the player"
> E: gates/gate-13_melee.md L295: "D-59's reading already gives the scouts bats: no scout's bat is ever offered, dropped, taken or sold"
> E: sources/story/pending_directions_b11.md L17: "D-59 settles the Troop 66 weapons part of ruling 8 (bats; relentless"
> E: gates/gate-13_melee.md L297: "the disarm trick (0056) and the Link trick (0062) name adult opponents only"
> E: gates/gate-13_melee.md L233: "hook the two blades together to catch an opponent's guard and pull it open, once per fight"

All five parts of section E hold, and the bats from D-59 are now covered (a1 M-12 fixed). XQ-68 keeps open how armed the troop is.

One claim is wrong. E says the Link trick names adults, but it does not, and E does not cover the new Snare (M-2). This is Minor.

### C0 (a)
Met: yes
> E: 01_roadmap.md L132: "each weapon family has its handling model (how it feels, what skill it rewards), its place in the economy and its era"
> E: gates/gate-13_melee.md L367: "Minute one: a bat or a machete from a counter swings right (A3)."

A3 covers each family. The depth layers are concrete: minute one, hour ten, hour fifty, customization, stakes, money from $75 to $195,000, the links in F, and Era 1. The flail's two handling models are R-1.

### C0 (b)
Met: yes
> E: gates/gate-13_melee.md L368: "Gate 6, 8, 10 rules kept; D-59 to D-61; no conflict register entry needed"
> E: sources/map/map_idea_ledger.md L2926: "Duellists are adults, and grounds are never seal sites."
> E: gates/gate-13_melee.md L351: "After L-02, do the LARPers survive as a group that carries or trades sharpened prop broadswords in Era 2?"

Nothing contradicts canon, Rachel's rulings, MI-181 or a passed gate. The LARPers (XQ-67) and the duel split (XQ-43) are put to their owners.

### C0 (c)
Met: yes
> E: gates/gate-13_melee.md L369: "doc04 rows given for 0005, 0065 to 0067 and 0076"
> E: gates/gate-08_era_line.md L338: "Nothing (his Era 1 kit is Rachel's sheet: the grapnel, the EMP mine, the harpoon coil and the cape)"
> E: gates/gate-08_era_line.md L50: "It does not exist in Era 1, not even as talk"
> E: gates/gate-13_melee.md L250: "in the duels they watch, as set dressing only, never held"

The GDD items carry their DOC-04 row and era: the cleaver (row 97), the Crow-arang (row 143, Nothing), the prop broadsword (row 97) and the skillets (row 123). Two label slips remain: 0072 (M-3) and the cleaver's page reference (M-9).

### C0 (d)
Met: yes
> E: gates/gate-04_economy_model.md L343: "Weapons, rocks to anti-materiel and heavy | $0 to $5M"
> E: gates/gate-13_melee.md L30: "$40,000 | $30,000 to $49,999 | 1 (F001, from $25k)"
> E: gates/gate-06_stats_kit_rating.md L379: "1 to 5 points; better durability only at a higher price"
> E: gates/gate-13_melee.md L217: "Kusarigama, curio, snaring | K | O | OS | $46,500 (G4) | 1 | Power | 3"

- Prices sit inside F080, the bands and the tiers.
- Dearer rows buy only durability or a trick.
- I1, F039 and I14 are followed.
- a1's two price breaches are fixed.
- One gap: 0076 has no price to cost its repairs from (M-8).

### C0 (e)
Met: yes
> E: gates/gate-03_originality_bible.md L71: "the Crow-arangs' gadget name is kept on Gate 1's reading of D-65 and D-66 and is put to Rachel (G3)"
> E: gates/gate-13_melee.md L103: "kept, put to Rachel (Gate 3 A4, G3; XQ-66)"

I found no new name that is a trademark, a model name, a catchphrase or a franchise look. The Crow-arang is Gate 3's open item, and ED-295 keeps the Brood's franchise weapon set out.

### C0 (f)
Met: yes
> E: gates/gate-13_melee.md L299: "No row describes harm to a minor."
> E: 00_program.md L40: "No Troop 66 scout is ever hurt"
> E: gates/gate-13_melee.md L219: "the chain wraps an opponent's weapon arm for one exchange, once per fight"

R-8 holds. The trick texts do not say their targets are adults (M-2), but section E and R-8 still bind them.

### C0 (g)
Met: yes
> E: working/sandbox_idea_ledger.md L489: "back-shelf G4 curios keep Gate 6's half-share spread; unique spreads are G5 unique kit"
> E: working/sandbox_idea_ledger.md L490: "a family mechanic like the whip's disarm is its one trick, priced as one (Gate 6 G)"
> E: gates/gate-13_melee.md L219: "Snare (SB-076's one mechanic for the chain family, critic C's Fix)"
> E: sources/map/map_idea_ledger.md L2928: "Fix: rename its black-bordered calling cards, a term C.4 already uses."

- SB-076 is carried with all three of its Fix lines. The chain curio now has its mechanic (a1 M-9 fixed).
- SB-001, SB-004, SB-008 and SB-014 are carried.
- SB-063, SB-064 and SB-075 are considered and declined.
- MI-181 is carried with its Fix lines and its canon check.
- No other MI idea lands here.

### C0 (h)
Met: yes
> E: gates/gate-13_melee.md L353: "One per player, kept with the Golden Flintlock's answer"
> E: CROSS_THREAD_QUESTIONS.md L37: "One per world, Unique (0089); a later winner gets F062's pot only"
> E: gates/gate-10_item_database.md L272: "Unique (one in the world)"

Open items are marked: XQ-66 to XQ-68, XQ-43, XQ-72 and ED-295. XQ-72's working assumption disagrees with its own row and with XQ-70 (M-1).

### C0 (i)
Met: yes
> E: 04_decisions_log.md L352: "Gate 6 G's same-price and dearer-row rules run inside one family of a slot"
> E: gates/gate-10_item_database.md L519: "rows of one grade, slot and price differ only in spread."
> E: 01_roadmap.md L20: "ED-318, XF-650, XQ-73, XC-10, XE-05, SB-077"
> E: gates/gate-06_stats_kit_rating.md L163: "The Granny draft's free kit (GDD section 8: Meemaw's traits, the Flintlock, the skillet) counts as one trick, the draft's."

- ED-316 adds a check and removes no protection. Gate 14 already uses the same pairwise test.
- ED-317 follows ED-306.
- XQ-72 changes no Gate 14 rule.
- The next free IDs are correct.
- The versions cited are current, and DOC-04 is marked pending.

### C0 (j)
Met: n/a
> E: 01_roadmap.md L50: "A competition is any contest with an audience and a result: a win, a place, a title or a pot."
> E: gates/gate-13_melee.md L375: "C0 (j) feel | Yes | No competition here"

This gate has no competition and no activity with an R-5 reference. Gates 70 and 71 own those.

### C0 (k)
Met: yes
> E: 04_decisions_log.md L23: "a scout may be knocked down or run over in play, and always gets back up unhurt"
> E: gates/gate-13_melee.md L297: "Under ED-011 a scout may be knocked down and always gets up unhurt."

Section E follows ED-011, which is the working rule for XQ-11.

### C0 (l)
Met: yes
> E: gates/gate-13_melee.md L376: "No sharpening loop: repair is Gate 6 E's store or bay job, paid once"
> E: gates/gate-06_stats_kit_rating.md L336: "Each repair takes 1 to 5 points off the item's maximum condition"

There is no upkeep loop. Crafting is a one-off, and the Curio contracts pay once.

### Required corrections
R-1. The flail 0040 has two handling models, and A3, B and D disagree about it.
- Version 3 moved 0040 into maces and hammers on the stated premise "A3 had no flails family" (L399). That premise is false.
- A3 still has a Flails family (L69: None parry, ×1.3), and it has no rows.
- Each row's parry and tempo come from its A3 family (L119), so 0040 is now Tight and ×1.2.
- D1 (L270) calls the three rows at $40,000 one family that differs only in lean, then gives the flail the Flails family's trait of swinging around a guard.
- No logged decision covers the move.
- Gate 27 (roadmap L208) and Gate 28 (L213) would build differently depending on which line they follow.

A fix must show:
1. One handling model for 0040, by either of these routes:
   - Delete the Flails row and D1's flail trait, and add 0040 to B's hammers-and-maces list.
   - Return 0040 to a Flails family, and add a D2 row for maces against flails at G4 $40,000 that names what each side wins and gives up.
2. A corrected version 3 note.

### Minor findings
M-1. XQ-72's working assumption, "One per player, kept with the Golden Flintlock's answer", disagrees with two things:
- XQ-70 says one per world.
- 0076's own rarity is Unique (one in the world).

The same F062 shot unlocks both items, so make them agree. Also say how the honour sabre 0073, which is also Unique, counts in a shared world.

M-2. Section E item 3 says the Link trick names only adult opponents. In fact, neither 0062's Link text nor v3's new Snare on 0057 says its target is an adult, and item 3 does not mention Snare. Add "adult" to both trick texts, and add Snare to item 3.

M-3. 0072's era_1 is Nothing, which Gate 8 defines as "not even as talk". But its note says it can be seen in Era 1 duels, which is Gate 8's World state. Use World, or drop the sentence.

M-4. D and A2 overstate their checks:
- D1, and the check paragraph at L287, say rows at one price "differ only in lean". But carry place also differs (0022 against 0019 and 0021; 0024 against 0027), and so does weight (0026 against 0023; 0039 against 0038 and 0040).
- A2's dearer-row rule at L41 leaves out "grade".
- A2 lists parry, tempo, carry and concealment, but ED-316 and D2 also count trait.
- D2's header says each side wins a fact, but in the primitive-and-clubs row the facts are identical, and the skillet row gives clubs none.
- D2 does not list the primitive-and-maces pair.

M-5. A2 at L45 says shields go on the back sling, but the buckler 0063 rides on the belt.

M-6. Three slips in A3:
- The primitive row gives mlpr 5, but the club 0003 is 4.
- Martial-arts reach includes medium, but no martial-arts row is medium.
- D2 gives martial arts a Mid parry, but the tonfa 0059 is Wide.

M-7. Some cells hold a comment beside the value: 0065's price and price_ref, 0066's price_ref, 0067's price, 0073's source and 0076's wear_per_use. Also, 0066 and 0067 have no more=PENDING:G27 key (Gate 10 B1).

M-8. 0076 is repaired at a store or bay with mlpr 3 but has no price, so Gate 6 E's repair cost has no basis. This joins a1 M-3.

M-9. Three cross-references are wrong:
- The cleaver brawls are on GDD p7, not p10. DOC-04 row 97 gives pages 7 to 9.
- "Made at any bench, Gate 46": Gate 46 is the Alibi Hotels and has no bench. The bench is Gate 24's (SB-003).
- "Pocket (Gate 32: one item)" should cite Gate 7 D1's "one small item". Gate 32's pockets are on the consumables belt.

M-10. SB-008 says the halberd is twice as slow as a knife (Appendix D L236). But ×2.0 against ×0.7 is about 2.9 times as slow, so this changes SB-008 rather than reading it. Say so for Gate 27 (a1 M-6).

M-11. XQ-68 still asks whether any scout carries a melee weapon in canon. Section E now takes D-59's bats as given, so narrow the question to arms other than bats.

M-12. Notable types are still missing (a1 M-7, XF-646): DOC-04 row 97's chains, the Iron Hogs' heavy chains (p9), the stuntmen's switchblades (p15) and the Triad hatchet-men (p7). Gate 12 C gives grounded gimmicks no other owner. Add rows, or name the gate that takes them, before Gate 28.

### Optional
O-1. Gate 14 reads these rules differently from Gate 13. Gate 28 should settle them (see also XF-647 O-1):
- Ladder: Gate 14 uses an S-ladder plus safari rows G1 to G5 on Gate 6's ladder. Gate 13 uses G0 rows with a card grade on its own ladder.
- Curios: Gate 14 prices them at $1.45M to $1.5M on F004, as Limited, each with its family trick and opened by its own families' contracts. Gate 13 prices them at $40k to $46.5k, as Rare, one of them without a trick, opened after all eight contracts.
- era_1: Gate 14 uses "The story's"; Gate 13 uses World.
- Prize count: XQ-70 against XQ-72.

O-2. Gate 6 C.6 L162 prices an item with a trick on F001 to F005. Gate 13's G0 trick rows sit inside their card band instead, while Gate 14 used F004. Gate 28 should settle which applies.

O-3. Within a family, carry is set aside as a fixed fact. So no check catches a pair with the same lean and price that differs only in carry. No such pair exists now, but Gate 28's no-dominant-item check should cover the case.

O-4. F counts Codex pages by family_class, while SB-001 groups the Codex into 14 families. Moving the flint knife out of primitive shows the gap. Gate 28 should say which grouping applies.

### Earlier passed gates still stand
The passed gates are 1 to 12, 14 and 32.

| Gate | Finding |
| --- | --- |
| 4 | F001, F002, F039, F062, F080, I1 and I14 hold. I read I14's base rule as applying to trophies, as Gate 14 reads it for 0089 |
| 6 | Stands under ED-316 and ED-317 |
| 7 | D1's limits are kept; A2 refines them within those limits |
| 8 | The era states hold, apart from the slip in M-3 |
| 9 | A2 is followed |
| 10 | Stands. The re-filings change family_class, an ext field, not A2's family code, so A1's re-filing rule does not apply to Draft rows |
| 11 | No marker is added |
| 12 | C's XG rows are carried, and the logging note now names XG-065, XG-069 and XG-115 |
| 14 | Stands. XQ-72 misstates it (M-1) but changes no rule |
| 1, 2, 3, 5, 32 | Stand. Gate 1's store table still lacks Shisa's stock (a1 M-14) |

The decisions-log, XQ-72 and next-free-ID edits change no rule of a passed gate, and the commit touched no passed gate's file.

### What I read
- The task material: the brief; Gate 13 v3 in full; the v2 archive and the v2 to v3 diff; findings_a1.
- Program files:
  - 00_program.md sections 2, 3 and 7;
  - the roadmap's C0, K1 to K4, the Phase 2 preamble, and entries 12 to 14, 24 to 28 and 46;
  - the decisions log for ED-006, ED-011, ED-212, ED-226 and ED-290 to ED-317;
  - CROSS_THREAD_QUESTIONS for XQ-43 and XQ-66 to XQ-72;
  - the findings ledger rows XF-644 to XF-649;
  - tools/check_gates.py.
- Passed gates:
  - Gate 1 store table;
  - Gate 2 L265 and L416;
  - Gate 3 A4 and the stores list;
  - Gate 4 F001, F002, F039, F062, F080, I1 and I14;
  - Gate 5 T5;
  - Gate 6 C.6, E and G;
  - Gate 7 D1;
  - Gate 8 A2 and its era rows;
  - Gate 9 A2;
  - Gate 10 A to E;
  - Gate 11 A7;
  - Gate 12 C;
  - Gate 14, with its a1 findings;
  - Gate 32 pockets;
  - the cross-system table rows XL-007, XL-078, XL-148 and XL-160.
- Idea files: the sandbox idea ledger (sessions 1 and 2), ideas_session2 and session2_context.
- Sources:
  - Appendix D (SB-001, SB-008);
  - Appendix C (Shisa, the Toads);
  - the map ledger (MI-181);
  - pending_directions_b11 (D-59 to D-61);
  - the DOC-04 export (rows 77, 87, 97, 123 and 143);
  - the GDD PDF via pdftotext.
- My own row-analysis script over all 70 table rows, and a check of every evidence quote above against the reviewed commit using the checker's window logic.

Verdict: REVISE
R-1: The flail 0040 has two handling models (A3's orphaned Flails row against maces; D1's trait), so a1's R-1 is not closed for the G4 medium crush group.
M-1: XQ-72's "one per player" contradicts XQ-70 and 0076's Unique rarity.
M-2: Section E says Link names adults; neither Link nor Snare does, and Snare is not covered.
M-3: 0072's era_1 is Nothing, but it is seen in Era 1 duels.
M-4: D and A2 overstate their checks (carry and weight differences, the missing grade, trait, D2 rows).
M-5: Shield carry: A2 says back sling, but the buckler is on the belt.
M-6: Three A3 slips (club mlpr, martial-arts reach, tonfa parry).
M-7: Comments in value cells, and 0066 and 0067 lack more=PENDING:G27.
M-8: 0076 has no price to cost its repairs from.
M-9: Three wrong cross-references (GDD page, Gate 46 bench, Gate 32 pocket).
M-10: The ×2.0 polearm tempo changes SB-008's ratio; say so.
M-11: Narrow XQ-68 to arms other than bats.
M-12: Notable types still missing (chains, switchblade, hatchet).
