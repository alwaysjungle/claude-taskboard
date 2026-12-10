Reviewed commit: 3231af86fe2db6ab3058d48eacf054ed68e8e697
Deliverable: gates/gate-13_melee.md
Critic: Claude Code general-purpose subagent, Opus 5.5, max effort, launched 2026-12-10T02:10Z
Started: 2026-12-10T02:10Z
Finished: 2026-12-10T02:51Z
Tool calls: 79
Verdict: REVISE

### Criterion (1)
Met: yes
> E: gates/gate-13_melee.md L91: "Every other field holds the value below, so each row has every field of the Items sheet"
> E: gates/gate-10_item_database.md L240: "A cell holds a value or one token, never both, and never a comment."
> E: gates/gate-10_item_database.md L263: "How the player gets it: Store, Web, Drop, Craft, Steal, Win, Reward, Teach, Find, Contract, Hunt"
> E: gates/gate-13_melee.md L242: "Loan (per duel, handed back to the society"
Every row resolves every Gate 10 field.
- C1 (L95 to L117) gives each field a default.
- The 70 table rows add their own 13 columns.
- The six prose rows (0065 to 0067, 0076, 0072, 0073) list what differs from C1.
- IDs run from 0001 to 0076 with no gap.
- PENDING tokens appear only in fields another gate owns: maker and the AC store (G23), web markup (G92), and the rest of combat_stats (G27). This meets Gate 10 L238.

The slips I found are format only and change nothing a later gate builds:
- 0072 uses source Loan, which is not in Gate 10's closed list.
- Several never-sold cells put a comment beside a value or token.
- 0076's cash cell is empty, and its resale cell holds NONE; Never sold.
- 0067 keeps C1's Any cash.
- The primitive rows are free to make but have no Craft source.
These are M-1, M-2 and M-3.

### Criterion (2)
Met: yes
> E: 01_roadmap.md L136: "Blades (knives, swords of every tradition, axes), blunt (clubs, bats, hammers, maces), polearms, chain and flexible weapons (including the urumi), martial-arts weapons"
> E: gates/gate-13_melee.md L83: "the Crow-arangs 0065, the prop broadswords 0066, the Cast-Iron Skillet 0067 and the Blood-Seasoned Skillet 0076"
> E: gates/gate-13_melee.md L317: "Swords of every tradition adds the talwar, kampilan, takouba, cutlass, cavalry sabre and great sword"
> E: 00_program.md L182: "is read as every family and every notable type, not every real model"
B's list (L83) gives rows for every part of the roadmap entry: knives, swords, axes, clubs and bats, maces and hammers, polearms, chain and flexible weapons with the urumi, martial-arts weapons, and the GDD's named melee.

I checked v2's swords fix and it holds in substance. Each of these traditions has a sword:
- Europe, Japan and China;
- South Asia (talwar 0068), Southeast Asia (kampilan 0069) and sub-Saharan Africa (takouba 0070);
- the Middle East and North Africa (0018, 0021);
- the sabre and cutlass (0071 to 0074) and the great sword 0075;
- Greece and Rome (the gladius 0014) and the Americas (the machete 0015).

ED-006 asks for every family and every notable type. Some notable types are missing: a melee hatchet or tomahawk, the switchblade and balisong, the bikers' heavy chain, the pike, trident, war scythe, meteor hammer and macuahuitl, and a Korean sword (M-7). B's sword list also breaks its own rule that only swords-family rows count as swords (M-10). Adding rows later changes no other row, so both are Minor.

### Criterion (3)
Met: no
> E: gates/gate-06_stats_kit_rating.md L378: "Items of one grade, slot and price differ only in spread"
> E: gates/gate-06_stats_kit_rating.md L379: "better durability only at a higher price"
> E: gates/gate-13_melee.md L309: "for melee is the pair of reach class and action"
> E: gates/gate-13_melee.md L205: "Urumi | P | F | SH | $40,000 (G4) | 1 | Pace | 3"
> E: gates/gate-13_melee.md L209: "Kusarigama, curio | K | O | OS | $40,000 (G4) | 1 | Power | 2"
> E: gates/gate-13_melee.md L164: "Two-handed great sword | P | S | AC | $5,000 (G3) | 0 | Power | 3 | Heavy; back sling | swords / long"
> E: gates/gate-13_melee.md L192: "Glaive | P | S | AC | $5,000 (G3) | 0 | Pace | 3 | Heavy; back sling | polearms and staves / long"
> E: gates/gate-13_melee.md L59: "Swords | Medium (nodachi long) | Mid"
> E: gates/gate-13_melee.md L64: "Polearms and staves | Long | Wide"
> E: gates/gate-13_melee.md L125: "Knapped flint knife | K | S | AC | $75 (G1) | 0 | Pace | 5"
> E: gates/gate-13_melee.md L128: "Folding lock-knife | K | S | AC | $80 (G1) | 0 | Pace | 3"
> E: gates/gate-13_melee.md L55: "Primitive (stone and wood) | Short, medium | Tight"
> E: gates/gate-13_melee.md L56: "Knives and daggers | Short | Tight"
> E: gates/gate-13_melee.md L36: "rows at one price differ in lean, so neither is strictly better"
> E: gates/gate-13_melee.md L263: "no two rows of one group and price differ in anything but lean or looks"
What holds: I ran a script over all 70 table rows.
- Every price is inside its band, and every lean is at most half a share.
- Leans differ inside every same-price group, so each band offers a choice.
- The trick rows 0025, 0056 and 0062 are priced above their trick-free groups. Each differs only in the trick and its looks.

What fails: Gate 6 G and Gate 10 E2 (L517, L519) set two rules:
- rows of one grade, slot and price differ only in spread;
- a dearer row buys only durability, provenance, looks or a trick.

ED-293 makes the melee slot reach class plus action. ED-292 fixes parry window and tempo per family, and C1 (L113) holds both in combat_stats. So rows of different families in one slot carry different stats. The rows break the two rules in these ways:
- **Mixed families at one price.** Five groups:
  - the great sword 0075 (swords: Mid parry, x1.0) against the glaive 0045 and naginata 0046 (polearms: Wide, x1.8), long cut G3 at $5,000;
  - the nodachi 0048 against the guandao 0047, long cut G4;
  - the tetsubo 0036 against the mace 0037, medium crush G3;
  - the flail 0040 against the morning star 0038 and war hammer 0039, medium crush G4;
  - the kama 0060 against the knives 0007 and 0008, short cut G2.
- **Carry.** Carry also differs inside groups (back sling against belt). A2 (L36) calls this a cost, but A3 never says whether a two-handed medium weapon on the back sling takes the long-gun place.
- **Durability.** The curio 0057 and the urumi 0053 share whip cut G4 and $40,000, but 0057 loses 2 points per repair against 0053's 3. That is better durability at the same price.
- **Dearer row.** The flint knife 0001 ($75) and the lock-knife 0004 ($80) are both short cut G1 and both Pace. The dearer row buys a faster tempo (x0.7 against x1.0, with the same Tight parry), not only the durability that D (L257) names.

D's check (L263) says the opposite of what the rows show. No logged decision puts family facts or carry outside Gate 6 G, because ED-293 logs only the slot. I found no row strictly better overall, since each mixed pair trades something. So the fault is an unlogged reading of a passed gate's rule, plus one durability breach. Gate 28's E2 run and Gate 27's handling numbers depend on how this is read, so it is Required (R-1).

A smaller range issue: the kept skillet 0076 never wears, which is outside Gate 6's 1 to 5 range (M-16).

### Criterion (4)
Met: yes
> E: gates/gate-13_melee.md L337: "Names are by kind or generic historic terms; no maker or model name"
> E: 00_program.md L34: "Public-domain historic and legendary names (katana, urumi, Excalibur, Greek fire) are allowed."
> E: gates/gate-03_originality_bible.md L322: "cover a parody, not this gadget name"
> E: gates/gate-13_melee.md L97: "kept, put to Rachel (Gate 3 A4, G3; XQ-66)"
I read all 76 names. They fall into three kinds:
- generic kinds, such as folding lock-knife, horseman's war hammer and ball-and-chain flail;
- public-domain historic terms, such as gladius-pattern, kopis, khopesh, urumi, kusarigama, guandao and takouba;
- story names, such as Cast-Iron Skillet and Blood-Seasoned Skillet.

I searched the names for known knife, tool and bat makers and found none. Gill Bates and the Dark Stalker are GDD canon names, not new here. The Crow-arang plays on a comic-book gadget name, but Gate 3 already put it to Rachel. It is marked R and logged (ED-297, XQ-66), so under the no-blockers rule it stands. Of the stores, Shisa Martial Supply is cleared (Gate 3 L271). AC and the Odd Shelf are screened at Gate 23.

### Criterion (5)
Met: yes
> E: gates/gate-13_melee.md L81: "whip 0050 to 0057. Every class has items."
> E: sources/gdd/appendix_d_era2_sandbox_content_v1.md L237: "Hand, short (knife, baton), medium (sword, bat), long (spear, halberd), whip (urumi, chain)"
> E: sources/gdd/appendix_d_era2_sandbox_content_v1.md L125: "flint knife, club, sling, atlatl and dart, stone axe, bolas. Silent, free to make, short range."
All five SB-008 reach classes have rows. B's reach list (L81) matches the rows' ext values, which my script checked: hand 0011 to 0013, short, medium, long 0041 to 0049 plus 0075, and whip 0050 to 0057.

SB-001 families 1 to 3 have their melee items here (B, L77 to L79). That includes the primitive flint knife, stone axe and club, and the medieval and martial list of Appendix D L127. The nunchaku is left out by SB-001 itself. The sling, atlatl, bolas and crossbow are Gate 14's (L7). The sai is left out by ED-295 (M-8). Some reach-by-family statements in A3 do not match the rows (M-5).

### Criterion (6)
Met: yes
> E: gates/gate-13_melee.md L271: "No row of WPN.MEL is a Troop 66 weapon, a copy of one or a"
> E: gates/gate-13_melee.md L272: "A melee weapon a scout holds (if the story gives one) never drops, is never taken, and never enters a store"
> E: 01_roadmap.md L137: "how armed the troop is stays open under story D-59 and 19.4 row 77"
> E: sources/story/pending_directions_b11.md L17: "D-59 settles the Troop 66 weapons part of ruling 8"
Section E's five parts keep troop arms out of every row, drop, store, gift, loan and reward. They keep scouts unhurt (ED-011). How armed the troop is stays open, as the roadmap requires (XQ-68). D-59 and its reading already give the troop bats, so section E could name the bats as never offered (M-12).

### C0 (a)
Met: yes
> E: 01_roadmap.md L132: "each weapon family has its handling model (how it feels, what skill it rewards), its place in the economy and its era"
> E: gates/gate-13_melee.md L63: "Swings around a guard; rewards rhythm, punishes misses"
> E: gates/gate-13_melee.md L340: "Minute one: a bat or a machete from a counter swings right (A3)."
All 13 families in A3 (L55 to L67) have the Phase 2 preamble's three parts: a handling model, a place in the economy and an era. Each handling model gives reach, parry window, tempo, feel and the skill it rewards. The depth layers are concrete:
- minute one: a bat or machete bought at a counter;
- hours ten and fifty: G4 and G5 at Friend of the House, the curios after eight contracts, and the Champion-rank sabre;
- customization: Gate 24's ATT rows and Gate 25's skins;
- stakes: 1% wear per fight, repair and the fence;
- money: the ladder from $100 to $160k;
- links: F and the owner columns;
- Era 1: World, or Nothing where an XG row says so.

### C0 (b)
Met: yes
> E: gates/gate-13_melee.md L341: "Gate 6, 8, 10 rules kept; D-59 to D-61; no conflict register entry needed"
> E: gates/gate-08_era_line.md L114: "find the society, watch a duel, bet ordinary cash on it, and act as a second"
Nothing goes against story canon (D-59 to D-61, D-65), Rachel's rulings or adopted MI ideas. MI-181 keeps its Fix lines and stays apart from MI-041 and SB-025. ED-310 follows Gate 8's split: fighting is Era 2, while watching, betting and acting as a second are Era 1.

The one passed-gate conflict is Gate 6 G's same-price rule, judged under (i) (R-1). The other cross-gate gaps are Minor:
- Shisa's stock is missing from Gate 1's store table (M-14);
- base-bound prizes are carried on the belt (M-15);
- the Granny-draft trick reaches beyond the draft (M-16);
- XQ-43 is not marked (M-13).

### C0 (c)
Met: yes
> E: gates/gate-13_melee.md L342: "doc04 rows given for 0005, 0065 to 0067 and 0076"
> E: gates/gate-13_melee.md L129: "cleaver | K | S | AC | $90 (G1) | 0 | Power | 3 | Light; belt | knives and daggers / short / modern / hack"
> E: gates/gate-08_era_line.md L334: "Nothing (Gill Bates himself is World, M-C3-05)"
> E: gates/gate-08_era_line.md L309: "Era 1 where grounded: the story"
Each GDD-named item carries its DOC-04 19.4 row and an era that matches Gate 8's XG rows:
- the Crow-arang: row 143, Nothing in Era 1 and With Tier 6 in Era 2, as in XG-069;
- the prop broadsword: row 97, World where grounded and D1, as in XG-115;
- both skillets: row 123, Nothing in Era 1 and Found in Era 2, as in XG-065.

Nothing above the Era 1 line appears in Era 1. One gap: the cleaver 0005 is a plain table row with C1's doc04_row NONE and no XG-115, though F (L295) and the self-check (L342) say it carries row 97. Its era is right, so this is Minor (M-4).

### C0 (d)
Met: no
> E: gates/gate-04_economy_model.md L343: "Weapons, rocks to anti-materiel and heavy | $0 to $5M"
> E: gates/gate-13_melee.md L28: "$40,000 | $30,000 to $49,999 | 1 (F001, from $25k)"
> E: gates/gate-06_stats_kit_rating.md L379: "better durability only at a higher price"
> E: gates/gate-13_melee.md L109: "Any cash; Fence ladder (used); Store-new 70% (Gate 4 I1)"
I checked prices against Gate 4 and Gate 6 G myself. What holds:
- Every price sits inside F080 and inside its band, and the edge goes to the higher grade.
- G4 and G5 sit in F001's and F002's tiers (ED-290).
- Resale follows Gate 4 I1's 70% cap.
- The trick rows are priced above their trick-free groups.

Two prices break Gate 6 G, both part of R-1:
- 0057 has better durability than 0053 at the same $40,000;
- 0004 buys tempo, not only durability, for $5 more than 0001.

The smaller gaps are Minor:
- 0067's cash cell does not follow F039's clean-only buy-in (M-2);
- 0065 has no value for its fence ladder (M-3);
- the halberd-to-knife tempo ratio is about 2.9, where SB-008 says twice (M-6).

### C0 (e)
Met: yes
> E: gates/gate-03_originality_bible.md L316: "The Dark Stalker is kept by D-65. The Crow-arangs are kept on Gate 1"
> E: gates/gate-03_originality_bible.md L271: "Shisa Martial Supply, Slag Bros Armoury, Strike Lab"
> E: gates/gate-13_melee.md L337: "Names are by kind or generic historic terms; no maker or model name"
I believe no new name is a real trademark, model name, catchphrase or franchise look (see Criterion 4). The Crow-arang's echo of a comic gadget name is already Gate 3's open item (XQ-66, ED-297), so it is not a new R-5 finding. ED-295 keeps the Brood's franchise-like set out (SB-014), but its ban on the sai goes further than that source (M-8).

### C0 (f)
Met: yes
> E: gates/gate-13_melee.md L275: "No row describes harm to a minor."
> E: gates/gate-13_melee.md L273: "Under ED-011 a scout may be knocked down and always gets up unhurt. No melee hit on a scout scores harm"
> E: gates/gate-13_melee.md L245: "the society lends and awards to adult duellists only (R-8; section E)"
> E: 00_program.md L40: "No Troop 66 scout is ever hurt"
R-8 holds:
- no row harms a minor;
- scouts are never hurt (ED-011);
- the duelling society is adults only;
- the disarm trick works only against an adult opponent (L211);
- no art brief describes gore.

### C0 (g)
Met: yes
> E: gates/gate-13_melee.md L245: "Critic A (rename the black-bordered calling cards, a term C.4 uses): no row names a calling card"
> E: sources/map/map_idea_ledger.md L2921: "pistols at twenty paces or sabres to first blood, a few to the death"
> E: working/sandbox_idea_ledger.md L490: "is its one trick, priced as one (Gate 6 G)"
> E: working/ideas_session2.md L150: "Finishing all eight unlocks her back shelf: G4 curios with spreads no store carries."
> E: gates/gate-13_melee.md L312: "Found after all eight Curio contracts, with half-share leans no store row carries; one trick row priced as a trick"
F (L283 to L298) covers the sandbox ideas:
- SB-001, SB-004, SB-008 and SB-014 are carried, SB-014 as a limit.
- SB-076 is carried with critics B's and C's Fix lines. Critic A's Fix is passed on to the gun gates.
- SB-063, SB-064 and SB-075 are considered and declined, each with a reason.

MI-181 is landed here by Gate 2's addendum (L416). It is carried with all three critics' Fix lines, which I checked against the map ledger (L2928). I confirmed that no Gate 1 E row and no map-ledger landing names Gate 13 for any other MI idea. v2's MI-181 fix holds: the loaned sabre 0072 and the honour sabre 0073 are both never sold and adults only.

Some idea content is still missing:
- SB-076's mechanic for the chain family is not on 0057, and no reason is recorded (M-9);
- SB-001's free-to-make items have no Craft source (M-1);
- SB-008's "twice as slow" comes out at about 2.9 (M-6).

### C0 (h)
Met: yes
> E: gates/gate-13_melee.md L347: "XQ-66 to XQ-68 marked open; Crow-arang name and LARPer trade not presented as decided"
> E: CROSS_THREAD_QUESTIONS.md L15: "MI-181 duel split | See Gate 8 record"
XQ-66 (the Crow-arang name), XQ-67 (whether the LARPers trade their swords) and XQ-68 (how armed the troop is) are logged and marked open in the rows. ED-295 goes to Rachel. One gap: the sabres' era_1 Nothing rests on Gate 8's MI-181 split. XQ-43 still holds that split open for the story thread, and Gate 13 does not mark it (M-13).

### C0 (i)
Met: no
> E: gates/gate-10_item_database.md L519: "rows of one grade, slot and price differ only in spread."
> E: gates/gate-10_item_database.md L521: "arms balance sheet runs them over the arms"
> E: gates/gate-13_melee.md L309: "for melee is the pair of reach class and action"
> E: gates/gate-13_melee.md L351: "Passed gates cited at their current versions; DOC-04 read from the 9 Dec export"
Gate 6 G and Gate 10 E2 (L517, L519) are passed rules. Gate 13 applies them to melee with a looser reading that no decision logs:
- A2 (L36) treats carry and family facts as allowed differences;
- the SB-064 line in F (L289) calls reach, carry and concealment family facts;
- ED-293 logs only the slot.
Gate 28 runs these checks over the arms (L521), so the reading must be logged or the rows changed (R-1).

The rest stands:
- Neither Gate 13 commit (4a0fabb, 3231af8) edits a passed gate's file. v1 changed only the roadmap's next-free-IDs line.
- Cited versions are current, and DOC-04 is marked pending (R-9).
- The roadmap's next free ED is still ED-310, although v2 used ED-310 to ED-313 (M-17).

### C0 (j)
Met: n/a
> E: gates/gate-13_melee.md L348: "C0 (j) feel | Yes | No competition here"
> E: 01_roadmap.md L50: "A competition is any contest with an audience and a result: a win, a place, a title or a pot."
> E: gates/gate-02_pillars_and_template.md L416: "MI-181 | The Seconds | 70 (the spec, on the competition list); 13; 15; 27"
This gate holds no activity with an R-5 reference and no competition. The society's duels and Citizen Strike belong to Gates 70 and 71, which carry their broadcast moments. A3 still states SB-008's minute-one feel.

### C0 (k)
Met: yes
> E: gates/gate-13_melee.md L274: "No row is a gift, loan or reward from the troop"
> E: gates/gate-13_melee.md L350: "C0 (k) Troop 66 | Yes | E follows ED-011"
> E: gates/gate-12_foundations_integration.md L471: "menace without ever being offered to the player"
No game in this gate involves Troop 66. Section E still answers GP-12 under XQ-11's working rule and ED-011: troop arms are never offered, scouts are never hurt, and nothing comes from the troop.

### C0 (l)
Met: yes
> E: gates/gate-13_melee.md L349: "No sharpening loop: repair is Gate 6 E"
> E: gates/gate-13_melee.md L115: "no Gate 6 D slot holds melee, ED-299); Store; Bay; 3"
There is no preparation loop and no sharpening or upkeep. Repair is Gate 6 E's paid store or bay job, and wear is a flat 1% per fight. The Odd Shelf contracts are real jobs with a one-off payoff.

### Required corrections
R-1 (K3; C0 d and i). Gate 13 reads Gate 6 G's same-price and dearer-row rules more loosely than written, without a logged decision. The rules are at Gate 6 L378 and L379 and Gate 10 E2 L517 and L519. ED-293 makes the slot reach class plus action, and ED-292 fixes parry and tempo per family. So rows of one slot, grade and price differ beyond spread:
- **Mixed families at one price:**
  - 0075 with 0045 and 0046 (long cut G3);
  - 0048 with 0047 (long cut G4);
  - 0036 with 0037 (medium crush G3);
  - 0040 with 0038 and 0039 (medium crush G4);
  - 0060 with 0007 and 0008 (short cut G2).
- **Carry:** carry differs inside groups. A2 (L36) calls this a cost, but A3 never says whether a two-handed medium weapon on the back sling takes the long-gun place.
- **Durability:** 0057 has better durability than 0053 (mlpr 2 against 3) at the same price (whip cut G4, $40,000).
- **Dearer row:** the step from 0001 to 0004 (short cut G1) buys a faster family tempo, not only the durability D (L257) names.

D's check (L263) states the opposite of what the rows show. Gate 28 runs these checks over the arms (Gate 10 L521), and Gate 27 builds the handling numbers. Both would build differently depending on the reading.

A fix must show:
1. A logged decision giving the melee reading of Gate 6 G. Either family (and carry, if it counts) is part of the slot, or family facts and carry are fixed facts outside the same-price comparison. In the second case, add a check that no family's facts dominate another's at one price.
2. A2 and D rewritten to match, with D naming for each mixed group what each side gives up.
3. 0057 priced above 0053 inside G4's band, or given mlpr 3.
4. The step from 0001 to 0004 either allowed by that reading or re-priced.
5. If carry counts as a cost, A3 stating whether a two-handed medium weapon on the back sling takes the long-gun place (Gate 7 L333, L334).

### Minor findings
M-1. The primitive rows 0001 to 0003 are free to make (A3 L55; D L257; SB-001), but C1's source is only Store; Drop (L105). Gate 10 E1 (L507) files crafted gear with source Craft. Add Craft, or say which gate files the crafted copy.

M-2. Cell format breaks Gate 10 in four places:
- 0072's source Loan is not in the closed list (L263). Reward or Contract fits, with the per-duel return in notes.
- Never-sold cells mix a comment with a value or token, against L240: 0065 price_ref, 0066 price_ref, 0067 price and 0072 resale.
- 0076's cash cell is empty, and its resale cell holds NONE; Never sold.
- 0067 keeps C1's Any cash, but nothing buys it, and its F039 buy-in is Clean only (Gate 4 L302).

M-3. Three never-sold rows lack a value basis:
- 0065's resale is the fence ladder, but the row has no price or fence value to apply it to. 0066, by contrast, states $110.
- 0065 and 0073 keep C1's Store; Bay repair but have no price to cost the repair from.
- Nothing says whether the Crow-arang find repeats with each pursuit. If that is for Gate 45, say so.

M-4. Register tags are incomplete:
- The cleaver 0005 carries doc04_row NONE and no XG-115, though F (L295) and the self-check (L342) say it serves row 97 and XG-115.
- The logging note (L353) marks only XG-092, XG-087, XG-036 and XG-122. It omits XG-065, XG-069 and XG-115, which Gate 13 partly carries but whose Gate 12 C owners (L213, L238, L242) do not include 13.

M-5. The rows do not follow ED-292's reach-by-family rule (L43):
- A3's swords line says Medium (nodachi long), but the great sword 0075 is long too.
- The skillets 0067 and 0076 are short-reach clubs, but A3 gives clubs Medium.
- A3 gives axes Medium and long, but no axes-family row is long.
- The Link trick (L225) gives 0062 a whip-reach sweep, which reads as reach bought by a trick.
List the per-type exceptions in A3, and say how Link fits ED-292.

M-6. A3 cites SB-008 for its tempos, but the halberd at x2.0 against knives at x0.7 is about 2.9 times slower. SB-008 says twice (Appendix D L236). Gate 27 sets the timings, so either state the ratio or note the change.

M-7. ED-006 and GP-14 ask for every notable type. These are missing:
- a melee hatchet or tomahawk, for the GDD's Triad hatchet-men (Gate 14 has only a throwing hatchet, 0033);
- the switchblade, which the GDD names, and the balisong;
- the bikers' heavy chain (DOC-04 row 97 chains). XG-115's owners take only above-the-line gimmicks (Gate 12 L213), so this grounded chain has no home except here;
- the pike, trident, war scythe and meteor hammer;
- the macuahuitl (the Americas have only the machete 0015);
- a Korean sword.

M-8. ED-295 bans the sai and any staff-and-twin-sword set from every catalogue. SB-001 (Appendix D L127) leaves out only nunchaku sets, and SB-014's concern is the Brood's whole set (Appendix D L351). The ban narrows ED-006 and reaches Gate 70's styles. It is logged for Rachel, so it stands, but the record should say it narrows ED-006.

M-9. SB-076 gives each odd family one mechanic on its card (ideas_session2 L150). Gate 13 carries the whip's disarm (0056) but gives the chain-family curio 0057 none. Neither F (L287) nor ED-296 records a reason. Add the chain family's mechanic as its one priced trick, or record why not.

M-10. B's sword list (L83) breaks its own swords-family rule and ED-311:
- it lists 0014 (short swords), 0030 (axes), 0047 (polearms) and 0061 (martial-arts) as swords of their tradition;
- it lists the halberd 0044 (polearms) as an axe.

M-11. The shield 0064's carry reads Medium; back. That is not one of A3's carry places: pocket, belt, belt coiled and back sling.

M-12. XQ-68 asks whether any scout carries a melee weapon in canon. D-59 and its reading (pending_directions_b11 L14, L17) already say bats. Section E can name the bats as never offered while XQ-68 keeps the rest open.

M-13. The sabres 0072 and 0073 are era_1 Nothing, which Gate 8 defines as not even as talk. That rests on Gate 8's MI-181 split, which XQ-43 holds open, while Era 1 still lets the player watch duels (Gate 8 L114). Mark XQ-43, and say whether duels watched in Era 1 show the loaned sabre.

M-14. 22 rows are stocked at Shisa Martial Supply. Gate 10 L383 names Gate 1's store table as the record of which store stocks which catalogue, and that table (L168) gives Shisa only Gate 70's dojo stock. Note the added stock for Gates 23, 70 and 95.

M-15. The prize weapons 0073 and 0076 are carried on the belt. Gate 4 I14 binds no-cash prizes to the base that holds them, while Gate 9 A2 lets carried weapons travel. Say which rule applies and what a raid or a death does. No question asks how many Blood-Seasoned Skillets exist; Gate 14 asks that about the Golden Flintlock (XQ-70).

M-16. The kept skillet 0076 takes the Granny-draft trick into any Citizen Strike street bracket. Gate 6 C.6 (L163) scopes that kit as the draft's one trick, and ED-312 says only that 0076 carries the trick. 0076 also never wears, which is outside Gate 6 G's 1 to 5 range. To fix this:
- either bound the trick's worth to Gate 6's 2 points outside the draft, or log the extension for Gate 71;
- give 0076 a wear figure for use outside Citizen Strike.

M-17. The roadmap's next-free-IDs line still gives ED-310, but v2 logged ED-310 to ED-313. Bump it to ED-314 so no later gate reuses those IDs.

### Optional
O-1. Gate 14 reads the grade rule differently:
- **Street rows.** Gate 14 makes them G0 below $25k with no open-world power key. Its graded rows exist only in the safari slot, on Gate 6's ladder from $25k to $5M (ED-300). Gate 13 makes every row G0 with a card grade from G1 to G5 on its own ladder from $100 to $160k (ED-290, ED-291).
- **Curios.** Gate 14's are Limited and open per family, each with its family mechanic as a trick (ED-305). Gate 13's are Rare, come after all eight contracts, and only one has a trick (ED-296).
- **era_1.** Gate 14 writes The story's (ED-309); Gate 13 writes World.
One Odd Shelf serves both catalogues, so Gate 28 should settle one reading for both.

O-2. Mark ED-291's card and lean keys as working keys that Gate 27 may rename, as Gate 14 does (ED-303).

O-3. Melee tops out at G5 inside tier 2 ($120k to $199,999). Gate 4's check (L429) reads SB-001's weapons as priced within C.6's tiers from $25k to $5M, while F080 runs from $0. Raise the floor and the ceiling with Gates 28 and 92, and say whether only legends (Gate 22) reach the higher tiers.

O-4. Say whether Gate 6's one trick per competitor binds a fighter in open-world fights, since GP-01 lists one trick. If that is Gate 27's call, say so.

### Earlier passed gates still stand
Gates 1 to 12 and 32 stand. Neither Gate 13 commit edits a passed gate's file. v1 (4a0fabb) changed only the roadmap's next-free-IDs line. v2 (3231af8) touched only the decisions log, this gate and its v1 archive. Gate by gate:
- **Gate 6.** G stands once R-1 is fixed, by logging the melee reading or changing the rows. As written, A2 and D read its same-price rule more loosely than it says.
- **Gates 4, 7, 8 and 10.** These stand: Gate 4's F039, F062, F080, I1 and I14; Gate 7's D carry limits, which Gate 13 may refine (L340); Gate 8's eras for XG-065, XG-069, XG-092, XG-115 and MI-181; and Gate 10's schema and E1. The gaps against them are Minor (M-1, M-2, M-15).
- **Gate 3.** It stands, with the Crow-arang name still its open item.
- **Gate 1.** Its store table needs Shisa's added stock (M-14).
- **Gates 9 and 11.** Gate 9 (A2, A3) and Gate 11 (A7, no markers) are untouched: no row adds a marker or a rule about moving between worlds.
- **Gate 12.** Its register needs the logging lines in M-4.

### What I read
Everything below was read at 3231af8 through git show.
- **The deliverable.** The brief, and Gate 13 v2 in full. A script parsed the 70 table rows for bands, tiers, era codes, reach lists, IDs, same-price groups and dearer-row steps. I read the six prose rows by hand.
- **Program files:**
  - 00_program.md sections 2, 3 and 7;
  - 01_roadmap.md: C0, K1 to K4, the Phase 2 preamble, and entries 13, 14, 21, 23, 27, 28 and 70;
  - 04_decisions_log.md: ED-006, ED-011, ED-212, and ED-290 to ED-313;
  - CROSS_THREAD_QUESTIONS.md: XQ-43, and XQ-66 to XQ-71.
- **Passed gates:**
  - Gate 1: the store table and MI landings;
  - Gate 2: D field 15 and L416;
  - Gate 3: A2 to A5, G3, the stores, and the Crow-arang items;
  - Gate 4: F039, F062, F080, I1, I14 and L429;
  - Gate 6: C.6 tricks and exceptions, D.6, E and G;
  - Gate 7: D (carry);
  - Gate 8: the era vocabulary, the MI-181 row, and the XG rows 065, 069, 092 and 115;
  - Gate 9: A2 and A3;
  - Gate 10: A1, A2, B2 to B4, the field list, E1, E2 and store stock;
  - Gate 11: A7;
  - Gate 12: the C register and G (GP-01 to GP-16);
  - Gate 32: the pocket rule.
- **Other gates:** Gate 14 v1 (its grade model, ED-300 to ED-309, 0033, 0089 and the curios) and the cross-system table (XL-148, XL-160).
- **Idea files:** working/sandbox_idea_ledger.md (SB-001, SB-008, SB-014, SB-063, SB-064, SB-075 and SB-076, with votes and Fix lines) and working/ideas_session2.md (SB-063 to SB-076).
- **Sources:**
  - Appendix D (SB-001, SB-008, SB-014);
  - the map idea ledger (MI-181, and landings that name Gate 13);
  - pending_directions_b11 (D-59 to D-61);
  - DOC-04 19.4 rows 77, 97, 123 and 143;
  - the GDD PDF, through pdftotext, for its melee mentions.
- **Not read:** Appendix C and working/session2_context.md; I read the GP rows in Gate 12 itself. To stay blind, I also did not read the lost run's archive, which postdates the reviewed commit.

Verdict: REVISE
R-1: Log how Gate 6 G's same-price and dearer-row rules apply to melee rows that differ in family handling or carry (ED-293 logs only the slot), make A2 and D true group by group, price 0057 above 0053 or give it mlpr 3, and settle the tempo step from 0001 to 0004.
M-1: The primitive rows 0001 to 0003 are free to make but have no Craft source (Gate 10 E1).
M-2: Cell format: 0072's source Loan, comments in never-sold cells, 0076's empty cash cell and NONE; Never sold resale, and 0067's Any cash against F039's Clean only.
M-3: 0065's fence ladder has no value, 0065 and 0073 have no price to cost repair from, and the Crow-arang find frequency is unstated.
M-4: 0005 lacks the row 97 and XG-115 tags its F line claims, and the logging note omits XG-065, XG-069 and XG-115.
M-5: A3's reach by family misses the great sword, the skillets and the axes, and the Link trick buys whip reach against ED-292.
M-6: The halberd is about 2.9 times slower than the knife, not SB-008's twice.
M-7: Missing notable types: a melee hatchet or tomahawk, the switchblade, the balisong, the heavy chain, the pike, trident, war scythe, meteor hammer and macuahuitl, and a Korean sword.
M-8: ED-295's ban on the sai and staff-and-twin-sword sets goes beyond SB-001 and SB-014 and narrows ED-006; say so for Rachel.
M-9: SB-076's chain-family mechanic is missing on 0057, with no recorded reason.
M-10: B lists 0014, 0030, 0047 and 0061 as swords and 0044 as an axe, against its own rule and ED-311.
M-11: 0064's carry place, back, is not one of A3's carry places.
M-12: Section E can name D-59's bats as never offered; XQ-68 keeps the rest open.
M-13: Mark XQ-43 for the sabres' era_1 Nothing, and say whether duels watched in Era 1 show the loaned sabre.
M-14: Gate 1's store table does not list Shisa's 22 WPN.MEL rows.
M-15: The carried prize weapons 0073 and 0076 conflict with Gate 4 I14's base binding, and no question asks how many Blood-Seasoned Skillets exist.
M-16: 0076 takes the Granny-draft trick into every street bracket and never wears; bound the trick's worth or log it for Gate 71, and give 0076 wear.
M-17: The roadmap's next free ED is still ED-310 after v2 used ED-310 to ED-313.
