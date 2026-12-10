Reviewed commit: 4a0fabb8bc9f13505a5450a11a1c17321000094e
Deliverable: gates/gate-14_bows_thrown_blackpowder.md
Critic: general-purpose subagent (Claude Code), Opus 5.5, max effort, launched 2026-12-10T02:10Z
Started: 2026-12-10T02:10Z
Finished: 2026-12-10T02:47Z
Tool calls: 113
Verdict: PASS

### Criterion (1)
Met: yes
> E: gates/gate-14_bows_thrown_blackpowder.md L61: "A script expanded all 51 rows through this map and found every field present on every row"
> E: gates/gate-14_bows_thrown_blackpowder.md L69: "PENDING:G23; NONE for 0001 to 0004, 0011 (handmade) and 0101 (antique of no house)"
> E: gates/gate-10_item_database.md L240: "A cell holds a value or one token, never both, and never a comment."
> E: gates/gate-10_item_database.md L272: "Limited (fixed count), Unique (one in the world), Once-per-world (legends, Gate 22)"
> E: gates/gate-14_bows_thrown_blackpowder.md L124: "One per world (Limited)"
K1 is met. C's field map has all 45 B2 and B3 fields in Gate 10's order and WPN's 11 ext keys. I counted them against Gate 10 B2 to B4. Each field has a default per class (ST, SF, CU, OD), per sub-family, or per row. I checked the author's claim with my own parser on all 51 rows of D: every field resolves on every row, and no cell holds both a value and a token.

PENDING appears only in fields another gate owns:
- maker and store: G23. The store token on arms-counter rows copies Gate 10's own sample row WPN.HGN.0001.
- web_markup: G92.
- harm: G27, written as more=PENDING:G27 inside combat_stats. That is the form Gate 10 B1 sets for keys whose owner has not named them yet.

The faults are labels and small field slips that no later gate builds on: the curios' rarity label (M-8) and M-13.

### Criterion (2)
Met: yes
> E: 01_roadmap.md L141: "Slings, bows and crossbows, thrown blades and spears, the atlatl, early firearms"
> E: gates/gate-14_bows_thrown_blackpowder.md L23: "0071 arquebus, 0072 hand cannon, 0073 hand mortar"
> E: sources/gdd/appendix_d_era2_sandbox_content_v1.md L128: "matchlock, flintlock (the GDD's 1776 Flintlock), blunderbuss, pepperbox, Kentucky long rifle, hand mortar"
> E: 04_decisions_log.md L18: "Every family and notable type, each with several original patterns"
> E: 01_roadmap.md L213: "(1) No family or notable type is missing (the critic samples ten itself)"
Every item in the roadmap's deliverable has rows:

| Deliverable item | Rows |
| --- | --- |
| Slings | 0002, 0003 |
| Bows | 0051 to 0058 |
| Crossbows | 0061 to 0066 |
| Thrown blades | 0031 to 0034 |
| Spears | 0035 to 0037 |
| Atlatl | 0011 |
| Matchlock | 0071 |
| Flintlocks | 0081 to 0086 |
| Blunderbuss | 0084 |
| 1776 Flintlock | 0088 |
| Cap-and-ball | 0091 to 0096 |

- Every missile or powder type in SB-001 families 1 to 4 (Appendix D) is present; the Kentucky long rifle appears under a generic name.
- SB-076 assigns Gate 14 five families: sling, bolas, atlatl, blowgun and the returning stick. Each has a street row and a curio. So do the air guns that SB-076's critic A added.
- K2 is measured against the gate's own list in A, and that list is complete.

Some notable types have no row in any gate yet, and three families have only one street pattern (M-11). Gate 28's sample can add rows for these without changing any design, so they are Minor.

### Criterion (3)
Met: yes
> E: gates/gate-06_stats_kit_rating.md L402: "Safari rifles, scopes and haul rigs | $25k | $100k | $400k | $1.5M | $5M"
> E: gates/gate-06_stats_kit_rating.md L377: "They may move up to half of any one rating's share to another rating the same slot feeds"
> E: gates/gate-06_stats_kit_rating.md L378: "A trick item is priced above every trick-free item of its grade and slot, inside that band"
> E: gates/gate-14_bows_thrown_blackpowder.md L180: "are priced above every trick-free G4 row ($1.3M, $1.4M), inside the band"
> E: gates/gate-14_bows_thrown_blackpowder.md L184: "A script compared every pair of street rows: no row is equal or better on every working key"
> E: gates/gate-13_melee.md L17: "A melee weapon's power in a street fight is its"
K3 is met. I re-ran all 20 graded rows myself:
- Every price is inside its grade's band: 75% to 100% of $25k, $100k, $400k, $1.5M and $5M.
- No two graded rows share a price.
- Rating points total 30, 60, 90, 120 and 150 by grade.
- Every spread moves at most half the moving rating's share.
- No row has Stopping power above 100.
- Wear is 0.4% to 0.75% per hunt, inside D.7's 0.5% plus or minus 50%.
- Tier equals grade.
- Within a grade, a dearer row never loses more maximum condition per repair.

The six curios cost $1.45M to $1.5M, above this gate's trick-free G4 rows at $1.3M and $1.4M.

Each grade offers a real choice: the rows differ in noise, reload, range, durability or a trick. No item is strictly better than another at the same price.

I compared every pair of the 31 street rows myself (reload, ready, range, noise, hit class, shots, loss per repair). Two cases come close to domination:
- The harpoon is dominated on working keys by the hatchet, ring, javelin and spear. Its line mechanic exempts it, as E says.
- The free stone beats the $90 blowgun on every key if the stone's NONE loss is read as best (M-14).

Two faults that do not hold the gate: two false sentences in E (M-6), and the trick-price rule is checked only against this gate's own rows (M-2).

Note on Gate 13 v1 (same commit; noted, not judged). Gate 13 reads the grade rule differently:

| | Gate 13 v1 | Gate 14 |
| --- | --- | --- |
| Grade on rows | Every melee row G0 | Grades only rows that fill a competition slot (the safari rifle) |
| Open-world power | combat_stats card=Gn (ED-291), on a $100 to $160k ladder | Working keys and hit_class (ED-303); street ladder below $25k, all tier 0 |
| G4 curios | Card grade near $40k; open after all eight Curio contracts; leans no store row carries (ED-296) | Safari-slot G4 at $1.45M to $1.5M; open after A's families' contracts; store-legal spreads, one identical to a store row's |
| Street wear | 1% per fight, logged (ED-299) | 1% per fight, no decision logged |

Gates 27 and 28 have to reconcile these (M-17).

### Criterion (4)
Met: yes
> E: gates/gate-14_bows_thrown_blackpowder.md L260: "Every name is a kind or a historic generic term (longbow, flintlock, arbalest, pepperbox, blunderbuss)"
> E: gates/gate-14_bows_thrown_blackpowder.md L200: "(a real place as a model nickname; Gate 3 A2)"
> E: gates/gate-03_originality_bible.md L271: "Strike Lab, The Poacher's Butcher Shop | C.10 | Stores | Cleared"
> E: gates/gate-14_bows_thrown_blackpowder.md L68: "Ottilie Varnes from adopted SB-076, working, to Gate 3's screen"
K4 is met. I read every one of the 51 names. Each is a kind or a historic generic term. None is a real maker, a model name or a franchise term:
- The antique air rifle is described without the historic maker's name.
- Kentucky was dropped.
- The two GDD names are kept under XS-01.
- The Poacher's Butcher Shop has cleared Gate 3.

The new names Odd Shelf and Ottilie Varnes come from adopted SB-076 and are marked working. My search of the repository found no clash. They are not yet on Gate 3's list, though Gate 10 E1 asks for store names from that list (M-10).

### Criterion (5)
Met: yes
> E: 01_roadmap.md L142: "K1 to K4. (5) Reload and handling are written per family."
> E: gates/gate-14_bows_thrown_blackpowder.md L36: "Handling model: how it feels, what skill it rewards"
> E: gates/gate-14_bows_thrown_blackpowder.md L261: "B gives reload, ready, range, noise, handling model, skill rewarded, failure tell, economy and era for each of the ten sub-families"
> E: 01_roadmap.md L132: "each weapon family has its handling model (how it feels, what skill it rewards), its place in the economy and its era"
> E: gates/gate-14_bows_thrown_blackpowder.md L43: "1.0 (repeating) to 14.0 (windlass, arbalest)"
Acceptance (5) and the Phase 2 rule are met. B's table gives each of the ten sub-families:
- reload, ready, range and noise;
- a handling model with a concrete control and the skill it rewards;
- a tell before failure;
- its economy and era.

D carries reload_s and ready_s on every row.

B has some imprecise figures and some economy entries left out (M-12). Gate 27 owns these keys and retunes them (ED-303), so none of this changes a later gate's build.

### C0 (a)
Met: yes
> E: gates/gate-14_bows_thrown_blackpowder.md L49: "pick up a stone or a sling and hit a can; every weapon here works with no tuition"
> E: 01_roadmap.md L37: "Each layer is concrete: a rule, a control, a number or a named item, not an adjective."
For the family as a whole, the depth paragraph covers all eight layers: minute one, hour ten, hour fifty, customization, stakes, money, links and Era 1. Each layer is concrete:
- named rows: the stone, sling, blunderbuss and lit match;
- numbers: Codex +5%, failure below 30%, free to $5M;
- links to named gates.

Per sub-family, B adds the controls: the sling's release window, the atlatl's arc, the blowgun's breath meter, the bow's hold limit, the crossbow's spanned shot, the matchlock's match, the flintlock's hang-fire and the cap-and-ball's sixes.

### C0 (b)
Met: yes
> E: gates/gate-06_stats_kit_rating.md L163: "so each may exceed the 2-point bound, once per match, against one named target"
> E: gates/gate-14_bows_thrown_blackpowder.md L162: "The 1776 Upset, kept: the same oddball trick, carried as the one trick in any Citizen Strike street bracket"
> E: gates/gate-07_player_in_era2.md L333: "One sidearm, one melee weapon, up to four throwables"
> E: gates/gate-02_pillars_and_template.md L139: "this example shows the template, it does not bind them"
> E: gates/gate-02_pillars_and_template.md L36: "No guide lines drawn by the game (route lines, glowing paths, markers)"
I checked the gate against:
- the GDD: the 1776 Flintlock is free in the Granny draft with an 18 s reload, and beating Gill Bates unlocks the Golden Flintlock;
- DOC-04 row 123;
- Gates 2, 4, 6, 7, 8 and 10.

Nothing contradicts them in a way that holds the gate.

Points to tidy:
- ED-306 extends Gate 6 C.6's named oddball exception to the Golden Flintlock, carried in any street bracket. It is logged and keeps C.6's bounds: one trick per competitor, once per match, one named target, with a counter. Gate 71 revisits it, so it stands (M-4).
- The duelling pair's holster (two), and its claim on Gate 70 (M-9). Gate 2's example does not bind Gate 70, so this is not a break.
- Row 0088's plate wording and its unstated worth (M-15).
- Row 0095's description (M-16).
- The atlatl's aim line and the sling's bright beat. Both read against P13 (M-18).

### C0 (c)
Met: yes
> E: gates/gate-14_bows_thrown_blackpowder.md L73: "The story's (XG-092) | same | same | Nothing (XG-065)"
> E: gates/gate-10_item_database.md L259: "World, Rumour, Sight, Nothing, Closed, Open (D-81 or a grounded find), or the story's"
> E: gates/gate-08_era_line.md L376: "The story's grounded weapons are World"
> E: sources/story/doc04_revision4_2_rev197.md L777: "Parked (baseline C-33). Gill Bates himself is Era 1 (M-C3-05)"
The gate touches two GDD items, rows 0088 and 0089. Both carry doc04_row 123 and era_1 Nothing (XG-065), which matches Gate 8 C and DOC-04 row 123 (era 2, parked).

Every grounded row's era_1 is The story's. That is one of Gate 10 B2's values, under XG-092 (ED-309).

Nothing in the family sits above the Era 1 line. The air rifle is a black-powder-era antique.

The DOC-04 export is marked pending under R-9.

### C0 (d)
Met: yes
> E: gates/gate-04_economy_model.md L343: "Weapons, rocks to anti-materiel and heavy | $0 to $5M"
> E: gates/gate-04_economy_model.md L325: "Gill Bates's table pot (won by the flintlock shot)"
> E: gates/gate-14_bows_thrown_blackpowder.md L176: "G4 $1.125M to $1.5M; G5 $3.75M to $5M"
> E: gates/gate-06_stats_kit_rating.md L293: "rifles 0.5% per hunt; bait, tranquillisers and nets are consumable"
> E: gates/gate-10_item_database.md L361: "hunting rifles are WPN.RFL or WPN.HVY rows and their loads AMO rows"
I checked every price and rating number myself.

| Rows | Checked against | Result |
| --- | --- | --- |
| Graded | F001 to F005 and Gate 6 G's safari ladder | Inside the bands |
| Street | ED-302's ladder under F080 ($0 to $5M; ED-212 lets a catalogue gate state it); S4 stops below the G1 band | Inside the ladder |
| 0088 | F039 | Cash: clean only, as the $100k buy-in requires |
| 0089 | F062 and I14 | Not cash; never sold |
| Graded | Shares, spreads and wear | All add up (Criterion 3) |

The one numbers point for a later gate: other gates also write G4 safari rifles (Gate 47, A1 in Gate 10 C), and Gate 6's trick rule now caps their trick-free prices below $1.45M. Prices are placeholders, so this is Minor (M-2).

### C0 (e)
Met: yes
> E: gates/gate-14_bows_thrown_blackpowder.md L200: "(a real place as a model nickname; Gate 3 A2)"
> E: gates/gate-10_item_database.md L506: "Store and maker names are Gate 3's current names"
> E: 01_roadmap.md L41: "every name that the critic believes is a real trademark, model name, catchphrase or franchise look is Required"
Met, as in Criterion (4). I found no real trademark, model name, catchphrase or franchise look. That covers the generic historic terms (arquebus, arbalest, pepperbox, blunderbuss), the descriptive curio and trick names, and The 1776 Upset, which is a GDD phrase.

The only point is that the working names are not yet on Gate 3's list (M-10). One optional note: 0072's name, Hand cannon, also appears in SB-001's family 5 (O-2).

### C0 (f)
Met: yes
> E: gates/gate-14_bows_thrown_blackpowder.md L212: "A 1776 Upset against a Troop 66 player in Citizen Strike scores as points only"
> E: gates/gate-10_item_database.md L548: "Troop 66's arsenal has no row in any catalogue"
> E: 00_program.md L40: "No harm to minors anywhere, and nothing on Stein Island shows or implies it."
R-8 holds:
- No row or description involves minors or Stein Island.
- No row is a Troop 66 weapon.
- The one Troop 66 touchpoint is in Citizen Strike, where a scout is never hurt: scoring there is points only, under Gate 6 A and ED-011.

### C0 (g)
Met: yes
> E: working/ideas_session2.md L150: "Finishing all eight unlocks her back shelf: G4 curios with spreads no store carries."
> E: gates/gate-14_bows_thrown_blackpowder.md L74: "Found: the back shelf opens when every Curio contract of A's families is done (SB-076)"
> E: working/sandbox_idea_ledger.md L489: "back-shelf G4 curios keep Gate 6's half-share spread; unique spreads are G5 unique kit"
> E: working/ideas_session2.md L128: "Below 30% condition each family has one Tell, a sound or visual sign shown a moment before a failure can happen."
> E: gates/gate-14_bows_thrown_blackpowder.md L215: "Gate 1 E lands no MI idea here"
Ideas are carried, with two Minor lapses.

| Idea | How the gate handles it |
| --- | --- |
| SB-001 | Carried: families, handling, Codex +5% and C.6 tiers. Its only Fix line (tommy-pattern) is rightly left to Gate 16 |
| SB-076 | Carried with all three critics' Fix lines: critic A's air guns, critic B's half-share spreads, critic C's mechanic as the one trick |
| SB-063 and SB-064 (declined) | Considered; the decisions are recorded |
| MI ideas | Gate 1 E lands none here (I checked). MI-063's Gate 14 is the map program's own Gate 14 |

The lapses:
- The back shelf's door is narrowed from SB-076's all eight contracts, and one curio repeats a store spread (M-1).
- B's tells are SB-074's mechanic. SB-074 is split and waiting on Rachel, and the gate does not cite it (M-5).

### C0 (h)
Met: yes
> E: gates/gate-14_bows_thrown_blackpowder.md L241: "May a bow, crossbow or black-powder rifle fill the safari"
> E: gates/gate-14_bows_thrown_blackpowder.md L224: "Bows, crossbows, long black-powder guns and the curios may fill Gate 6 D.7's safari rifle slot at G1 to G5"
> E: CROSS_THREAD_QUESTIONS.md L32: "SB-074 Last Thirty (readable wear tells, jams cleared by skill, three repair routes)"
> E: gates/gate-14_bows_thrown_blackpowder.md L270: "XQ-69 to XQ-71 marked as working assumptions, not decided"
These items are marked open, each with a working assumption:
- XQ-69 to XQ-71, in H and in CROSS_THREAD_QUESTIONS;
- the Odd Shelf names, marked working;
- the Golden Flintlock's count (XQ-70);
- the Odd Shelf's site (XQ-71).

Two gaps that do not hold the gate:
- XQ-69 asks Rachel only about bows, crossbows and black-powder rifles. ED-300 also puts six curios in the slot, among them the sling, bolas and blowgun (M-3).
- The tells come from SB-074, which is still pending (XQ-65), but they appear without that mark (M-5).

### C0 (i)
Met: yes
> E: gates/gate-14_bows_thrown_blackpowder.md L271: "Gates 6, 8 and 10 read at their current versions"
> E: gates/gate-10_item_database.md L507: "Anything that could sit in two families sits in the one A2 names first for it"
> E: gates/gate-06_stats_kit_rating.md L320: "they are the poor player's way through"
> E: gates/gate-14_bows_thrown_blackpowder.md L230: "the Golden Flintlock is filed here as a kept weapon with the same oddball trick and a provenance chain, never sold"
The sources the gate cites are at their current versions at this commit, and DOC-04 is marked pending (R-9).

Each new decision applies a passed gate without breaking it:

| Decision | What it does | Why it stands |
| --- | --- | --- |
| ED-300 | Reads Gate 6 D.7's rifle slot as the slot's ratings, not one weapon class | Logged; revisited at Gates 47 and 48 |
| ED-302 | Sets the street ladder | Under ED-212 |
| ED-303 | Adds working keys | Defers to Gate 27, in Gate 10 B1's more= form |
| ED-306 | Gives the Golden Flintlock the oddball trick | Logged; see below |
| ED-309 | Sets era_1 | Follows XG-092 |
| Filing | Black-powder hunting rifles go under BOW | Gate 10 E1's first-family rule (A2 order: MEL, BOW, then the rest) |

The only stretch is ED-306. D.9 names two oddballs and calls them the poor player's way through, and ED-306 gives the trick to a trophy. It keeps C.6's bounds and is logged, so it does not break Gate 6 (M-4).

### C0 (j)
Met: n/a
> E: gates/gate-14_bows_thrown_blackpowder.md L272: "No competition added. The 1776 Upset keeps the GDD's feel"
> E: 01_roadmap.md L45: "Every competition (defined below) lists its broadcast moments"
Not applicable:
- The gate adds no competition.
- It specifies no activity that has an R-5 reference.

The oddball's feel, the GDD's point-blank shot that steals the table pot, is kept, and Gate 71 writes the broadcast moments.

### C0 (k)
Met: yes
> E: gates/gate-14_bows_thrown_blackpowder.md L273: "Troop 66: XQ-11's working assumption held (F, XG-114)"
> E: 01_roadmap.md L47: "Every game or system in which Troop 66 appears follows XQ-11's answer"
Troop 66 appears only as an opponent in Citizen Strike, and the gate follows XQ-11's working assumption there: points only, no injury, and no troop arms offered (L212).

### C0 (l)
Met: yes
> E: gates/gate-14_bows_thrown_blackpowder.md L274: "No chore: no cleaning or upkeep loop; reload is a timed input in the fight"
> E: 01_roadmap.md L46: "Any preparation loop (garage work, restoration, base fit-outs, handloading) states the strategy or payoff that earns it."
The gate adds no domestic loop:
- Reload is a skill input inside the fight.
- Repair is a store or bay visit.
- The air reservoir refills with no input.
- The match burns with no input.
- Bench parts and finishes are Gates 24 and 25.

### Required corrections
None. I checked each candidate against the test in section 3, step 5 of the program: "a fault a later gate would build on in a way that changes what it builds". None qualifies:
- M-1 does not, because the gates bound by SB-076 (13, 19, 28) build its all-eight door whatever this row says.
- M-2 does not, because prices are placeholders.
- M-4 does not, because ED-306 is logged and Gate 71 revisits it.
- M-5 does not, because Gates 24 and 27 build the tells by Rachel's ruling on XQ-65.
- M-11 does not, because adding rows changes no design.

### Minor findings
- M-1 (C0 g). The back-shelf door on CU rows is narrower than SB-076.
  - Row (L74): opens when every Curio contract of A's families is done. That is five of SB-076's eight families plus air guns.
  - SB-076 opens it when all eight are finished, and Gate 13 v1 writes the same (L101).
  - Curio 0006's spread (Stopping power 60, Reach 60) equals store row 0057's, against SB-076's G4 curios with spreads no store carries. Critic B's Fix allows that only inside half a share.
  - Fix: write the shelf's single door as all eight Curio contracts (SB-076), and give 0006 a lean no Gate 14 store row carries. Or log a decision.
- M-2 (C0 d, K3). Gate 6 G's trick-price rule applies to the whole grade and slot, but E checks only this gate's rows.
  - With curios at $1.45M to $1.5M (0102 at the $1.5M ceiling), every trick-free G4 safari rifle other gates write must cost under $1.45M. Those gates are Gate 47 (Gate 10 C) and Gates 16 and 17.
  - Fix: record the cap in E and in the Links section for Gates 16, 17, 47 and 28, or reprice the curios.
- M-3 (C0 h). XQ-69 is narrower than ED-300.
  - It asks Rachel about bows, crossbows and black-powder rifles only.
  - ED-300 and ED-305 also put a sling, bolas, atlatl, blowgun, returning stick and air rifle in the safari rifle slot at G4 against world bosses.
  - Fix: widen XQ-69's wording to the curios.
- M-4 (C0 b, i). The Golden Flintlock (0089, ED-306) carries the oddball trick into any Citizen Strike street bracket.
  - Gate 6 C.6 names two oddballs, and D.9 calls them the poor player's way through.
  - ED-306 gives the over-bound trick to the game's biggest trophy, at any KR.
  - The bounds still hold: one trick per competitor, once per match, one named target, Gate 71's counter.
  - The cited I14 is about base-held trophies ("bound to the base that holds them"), which does not fit a weapon carried to matches.
  - Fix: say what I14 means for a carried prize (theft outside a raid), and flag ED-306's reach for Gate 71.
- M-5 (C0 g, h). B's Tell below 30% column is SB-074's mechanic, almost word for word. SB-074 (Last Thirty) is split and waiting on Rachel under XQ-65, which lands it at Gates 24 and 27. The gate neither cites SB-074 nor marks the tells as pending.
  - Fix: cite SB-074 and mark the column pending XQ-65, or state it as this gate's own working design.
- M-6 (K3, E at L182). Two sentences are false.
  - At G2 the windlass does not reload slowest: 12 s against the flintlock long rifle's 24 s.
  - The arbalest ($4.4M) is not the cheapest G5 row: the war bow ($4.1M) is.
  - Fix: correct both.
- M-7. Row 0037 (L136) cites ED-306 for "not a boss key". The harpoon decision is ED-307.
- M-8 (K1). The curios are labelled "One per world (Limited)" (L124; ED-305).
  - Gate 10 B2 defines one in the world as Unique, and Limited as a fixed count.
  - "One per world" also reads like Gate 10's Once-per-world rarity for legends.
  - Fix: use Unique, or state the count.
- M-9 (C0 b). Row 0082, the duelling pair, has two problems.
  - Its carry "holster (two)" sits against Gate 7 D1's one sidearm. Fix: say the pair counts as one sidearm, as the javelins say they count as one long gun.
  - "Gate 70's duelling society uses this row" (L156, L249) speaks for Gate 70. Gate 2 D's example puts the society's pistols at Gate 15, and MI-181's 1870s pair is won, not sold. Gate 2 says its example does not bind, so this is not a break. Fix: say "available to Gate 70".
- M-10 (K4, C0 e). The store value The Odd Shelf and the maker-facing name Ottilie Varnes are used on rows. Gate 10 E1 wants store names from Gate 3's list, but these are only "to Gate 3's screen".
  - My search found no clash.
  - Fix: record the screen result, or carry the store as working under ED-308.
- M-11 (K2). Some notable types have no row in this gate or any other gate yet: the wheellock, the elastic slingshot, the single-shot percussion pistol (Gate 15 starts at the 1870s), the volley gun and the rifled percussion musket. The atlatl, blowgun and air rifle have one street pattern each, against ED-006's "several original patterns".
  - Fix: add rows, or name the gate that owns each type.
- M-12 (Criterion 5). Small errors in B's table:
  - The economy column leaves out some prices. Bows say "$600 street", but the longbow is $1.8k. Crossbows say "$450 street", but the repeating crossbow is $3.5k. No curio price is listed.
  - The crossbow reload reads "14.0 (windlass, arbalest)", but the windlass reloads in 12 s.
  - The sling row's ready range leaves out the stone (0.3) and the curio bolas (1.1).
  - The cap-and-ball handling describes only the revolvers, not the three percussion rifles.
  - E calls the matchlock's smoke unique, but B gives flintlocks the same 3 s cloud.
  - The air rifle says both 20 shots and 30 shots per reservoir.
- M-13 (K1). Field slips:
  - 0101's source keeps the default Web, but the row is sold at the counter only.
  - 0088 is consumable No but repair Replace, and its 2% per match wear never builds up because each match issues a fresh musket.
  - idea_refs leave out SB-003, though L49 says black-powder rows take SB-003 Bench parts.
  - CU rows' xg_rows leave out XG-087.
- M-14 (K3). The stone (free) matches or beats the $90 blowgun on every working key if the stone's NONE loss is read as best. E's list of exempt family mechanics does not name the blowgun's Gate 26 darts.
  - Fix: name the darts as the blowgun's mechanic, or say how NONE ranks.
- M-15 (C0 b). Row 0088's trick has two gaps.
  - It says "top-tier plate"; the GDD says Tier-4 ceramic plates.
  - It states no worth. Gate 6 C.6 says each trick names its worth.
  - Fix: use the GDD's wording and write the worth as PENDING:G71.
- M-16. Row 0095 is a "Percussion double rifle", "Not an elephant gun". The type is the classic elephant gun, and C.14's elephant guns are Gate 17's key (Gate 10 BOS key_kit). A reader at Gate 17 or 48 may take it for the key.
  - Fix: rename it, or say why it is not one.
- M-17 (C0 g, Criterion 3). Gate 12 G's GP-01 (no open-world scale; lands at Gates 13 to 22 and 27) is read for this gate but missing from F. The gate answers it with working keys and hit_class, while Gate 13 v1 answers it with card=Gn (ED-291). Street wear of 1% per fight is set with no decision, while Gate 13 logs the same figure (ED-299).
  - Fix: list GP-01 in F with this answer, and log the street wear.
- M-18 (C0 b). Two handling lines in B can be read as UI aids, against Gate 2 P13's "no guide lines drawn by the game":
  - The atlatl's "no aim line past 20 m" implies an aim line under 20 m (L39).
  - The sling's "release on the bright beat" (L38) could be a highlight.
  - Fix: state both as in-world cues (the cord's sound, the cast's posture), as L41 already does for thrown blades.

### Optional
- O-1. E's "never points" holds for raw points only. Under D.7's weights (Stopping power 0.25, Reach 0.15), a Reach lean costs KR. So the cheapest row has the most weighted KR at G1 (0085: 7.0 against 6.0) and at G2 (0063: 14.0 against 13.0 and 12.0). Gate 6 G allows this. A line for Gates 28 and 92 would help.
- O-2. Row 0072 Hand cannon shares its name with SB-001 family 5's revolver term. Appendix D gives it as "the hand cannon", which belongs to Gate 15. A distinct name avoids two rows with one name.
- O-3. Street rows where the dearer item is less durable:
  - 0038, the returning stick ($300, loss 4), against 0033, the hatchet ($220, loss 3);
  - 0072, the hand cannon ($1.6k, loss 5), which beats 0036, the spear ($900), on range only, by 5 m.
  Both are legal at G0, but they are thin choices.
- O-4. Six stars take one throwable place, while four knives take all four. Consider evening this out.
- O-5. F's GDD named items row could name the Crow-arangs as Gate 13's (roadmap entry 13), so no reader looks for them here.

### Earlier passed gates still stand
- Gate 1: E lands no MI idea here (checked).
- Gate 2: P13 holds, with M-18's wording to tidy. D's duelling example does not bind, so 0082's link is not a break (M-9).
- Gate 3: A2 holds (Kentucky dropped). E2 holds (Poacher's Butcher Shop cleared). The new working names still need Gate 3's screen (M-10).
- Gate 4: F080, F001 to F005, F039, F062 and I14 are all used. Arms counters take any cash. I14's base clause is noted in M-4.
- Gate 5: T5's Friend of the House door is used for G4 and G5 (XF-572).
- Gate 6: The checked numbers hold: B's cap, the G bands and spreads, the D.7 shares and wear, and E's failure line. ED-300 reads D.7's slot without changing its ratings. ED-306 stretches C.6's named exception within its bounds (M-4).
- Gate 7: D1's carry limits hold. "Holster (two)" needs one line (M-9).
- Gate 8: XG-042, XG-065, XG-092 and B3 are copied as written.
- Gate 9: Nothing changes. XQ-70 keeps the shared-world count open.
- Gate 10: The schema, tokens, E1 tie-break, E2 band rules and E4 doors are applied. The one mislabel is the curios' rarity (M-8).
- Gate 11: No marker is added. L41 keeps range bands out of the UI.
- Gate 12: C's XG rows are carried. G's GP-01 is missing from F (M-17).
- Gate 32 is not touched.

### What I read
- The review brief brief_a1.md and tools/check_gates.py.
- 00_program.md: section 2 (R-3 to R-10, with R-4, R-5 and R-8), section 3 step 5 and section 7's reading of every known weapon.
- 01_roadmap.md: C0 (a to l), K1 to K4, the Phase 2 preamble, and entries 13, 14, 15, 28, 47, 70 and 71.
- Gate 14 v1 in full, with my own parser and checks over all 51 rows: graded bands, totals, spreads, wear and durability order; pairwise street dominance; weighted KR.
- Gate 10 B1 to B4, C, E1 to E4, the samples, D and ED-212/213.
- Gate 6 B, C.6, D.7, D.9, E and G.
- Gate 4 F001 to F005, F039, F062, F080, the I-rules (I14) and who takes clean cash.
- Gate 7 D1. Gate 8 B3 and C (XG-042, XG-065, XG-092). Gate 3 A2 and E2. Gate 2 P13 and D (MI-181 example). Gate 11 A7. Gate 12 C and G.
- Gate 13 v1 at this commit: the grade rule, the curios and ED-289 to ED-299.
- 04_decisions_log.md (ED-006, ED-289 to ED-309) and CROSS_THREAD_QUESTIONS.md (XQ-65, XQ-69 to XQ-71).
- working/sandbox_idea_ledger.md: SB-001, SB-063, SB-064, SB-069, SB-074 and SB-076, with their votes and Fix lines.
- working/ideas_session2.md: SB-074 and SB-076. working/session2_context.md: GP-01, GP-02, GP-12, GP-14 and GP-15.
- Appendix D (SB-001 families). Appendix C (C.8, C.14, the oddballs).
- The GDD v2.12 PDF through pdftotext: Section 8, Citizen Strike, the 1776 Flintlock and the Golden Flintlock.
- The map idea ledger (MI-181, MI-063). DOC-04 19.4 rows 123 and 143.
- The conflict register.
- I checked that the working tree matches the commit for Gate 14. I read Gate 13 and the decisions log from the commit, because the working tree differs there.

Verdict: PASS
Required corrections: none
M-1: Back-shelf door narrowed from SB-076's all eight contracts to A's families; curio 0006 repeats store row 0057's spread.
M-2: Curio prices cap every other gate's trick-free G4 safari rifle below $1.45M; E checks only this gate's rows.
M-3: XQ-69 asks Rachel about bows, crossbows and black-powder rifles only; ED-300 also slots six curios.
M-4: Golden Flintlock carries the over-bound oddball trick into any bracket (ED-306); I14's base clause does not fit a carried weapon.
M-5: B's tells are pending SB-074's mechanic (XQ-65), used without citing or marking it.
M-6: E L182: windlass does not reload slowest at G2; arbalest is not the cheapest G5.
M-7: Row 0037 cites ED-306; the harpoon decision is ED-307.
M-8: Curio rarity One per world (Limited) where Gate 10 B2 defines one in the world as Unique.
M-9: Duelling pair holster (two) vs Gate 7 D1's one sidearm; the Gate 70 use claim speaks for another gate.
M-10: The Odd Shelf and Ottilie Varnes used as row values before Gate 3's screen.
M-11: Wheellock, slingshot, percussion single-shot pistol, volley gun, rifled musket unplaced; one pattern for atlatl, blowgun, air rifle.
M-12: B table errors: economy spans, crossbow reload span, sling ready span, rifle handling, smoke uniqueness, air-rifle shot count.
M-13: Field slips: 0101 source Web, 0088 consumable/repair/wear, SB-003 missing from idea_refs, CU xg_rows missing XG-087.
M-14: Free stone matches or beats the blowgun on every working key if NONE loss counts as best.
M-15: Row 0088 trick says top-tier plate (GDD: Tier-4 ceramic) and states no worth.
M-16: Row 0095 is the classic elephant gun by description; risk of reading it as Gate 17's key.
M-17: GP-01 not carried in F; open-world model differs from Gate 13 v1; street wear 1% per fight unlogged.
M-18: Atlatl aim line under 20 m and the sling's bright beat read as UI aids against P13.
