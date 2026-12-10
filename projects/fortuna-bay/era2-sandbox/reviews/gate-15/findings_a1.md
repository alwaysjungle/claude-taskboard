Reviewed commit: 7834546982f3c71cfe6e3bddc8c44a4258768251
Deliverable: gates/gate-15_handguns.md
Critic: general-purpose subagent, Opus 5.5, max effort, launched 2026-12-10T03:45Z
Started: 2026-12-10T03:45Z
Finished: 2026-12-10T04:21Z
Tool calls: 97
Verdict: PASS

### Criterion (1)
Met: yes
> E: gates/gate-15_handguns.md L74: "A script expanded all 50 rows through this map: 45 B2 and B3 fields and 11 ext keys present on every row"
> E: gates/gate-10_item_database.md L238: "the gear fields (B3) are present on every Item and Service row"
> E: gates/gate-15_handguns.md L78: "(never sold; 0046 is a no-cash prize, Gate 4 I14)"
> E: gates/gate-15_handguns.md L175: "(SO; MI-181; G0, tier 0)"
K1 asks that every row has every field of the Gate 10 schema. I checked C's field map (L76 to L107) against Gate 10's schema: the 28 core fields (B2), the 17 gear fields (B3) and the 11 WPN ext keys (B4).
- Every field has a value or a rule for each of the three row classes: street (ST), graded (GR) and society (SO).
- Every row in D resolves through the map.
- The only stand-in tokens are NONE and PENDING:Gnn.
- PENDING appears only in fields that other gates own: `maker` (G23), `store` (G23, the arms counters; ED-308), `web_markup` (G92) and the harm keys in `combat_stats` (G27). So Gate 10 B1's rule holds: no PENDING in a field the catalogue gate owns.

I re-parsed all 50 rows myself (40 street, 8 graded, 2 SO). Every `combat_stats` cell carries the same eight keys, and every price sits on the ladder its price_ref names.

There are some slips, but none stops a row resolving (M-6):
- `sold_where` is mapped twice.
- `rating_points` and `spread` are given as Row for the SO class, but D3 has neither column.
- 0045's `source` is Reward, although the pair is only lent.

### Criterion (2)
Met: yes
> E: 01_roadmap.md L146: "Revolvers, single-shot and derringers, semi-automatic and select-fire pistols, machine pistols, from the 1870s to today, by pattern, never by real model name."
> E: gates/gate-15_handguns.md L21: "Machine pistols (roadmap; SB-001 family 6; XO-06)"
> E: sources/gdd/appendix_d_era2_sandbox_content_v1.md L130: "service, compact, machine pistol, match target"
> E: gates/gate-15_handguns.md L23: "1870s (0002, 0012, 0031, 0032, 0045, 0046), 1880s (0003, 0004, 0033, 0036)"
K2 asks that coverage is complete against the gate's own list.
- **Roadmap items.** A's table (L15 to L21) has one sub-family for each item in the roadmap deliverable. Rows per sub-family: revolvers 16, single-shot and derringers 13 (with the two society pairs), semi-automatics 13, select-fire 4, machine pistols 4.
- **SB-001 family 5.** Six-gun 0002; top-break 0003; snub 0006 and 0011; hand cannon 0009.
- **SB-001 family 6.** Service 0052, 0054 and 0057; compact 0056 and 0061; machine pistol 0091 to 0094; match and target 0055 and 0058.
- **Periods.** They run from the 1870s (0002, 0031, 0045) to today (0011, 0060, 0061, 0083, 0094).
- **Items from other gates.** Gate 14's disguised guns (ED-305) are 0036 and 0037. MI-181's pistols are 0045 and 0046.

Every row is a pattern, not a model. Notable types that have no row are a matter for Gate 28's sample, not for K2 (M-10).

### Criterion (3)
Met: yes
> E: 01_roadmap.md L60: "no item strictly better than another at the same price"
> E: gates/gate-15_handguns.md L198: "The script compared every ordered pair of the 40 street rows on ten keys"
> E: gates/gate-15_handguns.md L189: "Every Gate 15 graded row sits in its grade"
> E: gates/gate-15_handguns.md L43: "fixed facts are its shots, reload form, failure form and carry place; price never buys them."
> E: gates/gate-15_handguns.md L53: "Range to 160 m (0096, the longest in the slot), heavy to massive hits"
> E: gates/gate-15_handguns.md L122: "reload_s=7.5;ready_s=0.5;range_m=30;noise=Loud;hit_class=Heavy;shots=6"
> E: gates/gate-14_bows_thrown_blackpowder.md L155: "reload_s=15;ready_s=0.6;range_m=20;noise=Loud;hit_class=Heavy"
I re-ran E's checks with my own script.

**Graded rows.** All 8 sit inside their grade's band:
- G1: 0021 at $20k, 0040 at $22.5k.
- G2: 0022 at $82k, 0041 at $92k.
- G3: 0023 at $320k, 0042 at $372k.
- G4: 0024 at $1.2M.
- G5: 0043 at $3.9M.

They also meet the rest of Gate 6 G and D.7:
- Points equal the slot's 150 times the grade's share.
- Every spread is under half a share.
- Wear is 0.5% or 0.6% per hunt, inside D.7's figure plus or minus 50%.
- Loss per repair is between 1 and 5.
- The trick-free G4 row is under Gate 14's curios at $1.45M.
- No price and no lean repeats one of Gate 14's 20 graded rows.
- Across the merged slot, no dearer row loses more condition per repair than a cheaper one.

**Street rows.** All 40 sit in ED-302's S1 to S4 bands, and no two share a price. I compared every ordered pair on E's ten keys twice: once with carry place counted only when equal, and once with a pocket counted at least as good as a holster. In neither run was any row equal or better on every key than a row at the same or a higher price. Inside each sub-family, loss per repair never rises with price. B's ranges are the rows' own minima and maxima. So the catalogue offers a real choice at every band.

Two Minor points concern the merged arms catalogue, not Gate 15's own rows:
- On the one street ladder (ED-320), cheaper Gate 15 rows equal or beat passed Gate 14's black-powder handguns (M-1). For example, 0002 at $2.2k against the flintlock pistol BOW.0081 at $2.4k.
- B2's safari table gives range and hits as the black-powder rifles' fixed-fact win, which L43's own definition does not allow (M-4).

### Criterion (4)
Met: yes
> E: gates/gate-15_handguns.md L276: "Every name is a kind, a period and a pattern word"
> E: gates/gate-03_originality_bible.md L55: "Uzi, Beretta, Kevlar, Hellfire, Stinger (as a name)"
> E: gates/gate-15_handguns.md L148: "Massive triangular-barrelled steel pistol"
I read all 50 names against Gate 3 A2's weapons row and its common-words row.
- Every name is a kind plus a period or a feature.
- No name is a maker, a model designation, a model nickname or a calibre code.
- No name is one sound or one letter away from a mark I know.
- Derringer is the roadmap's own generic word.
- The society rows use MI-181's map name.
- The one store value, the Poacher's Butcher Shop, is cleared in Gate 3 E2.

Two points sit below the name test: 0059's art brief, which describes one living model's look (M-8), and "Parkerized" (Optional).

### Criterion (5)
Met: yes
> E: 01_roadmap.md L147: "Patterns carry descriptive working names; maker names come at Gate 23."
> E: gates/gate-15_handguns.md L81: "Working: named by kind (Gate 3 A2)"
> E: gates/gate-15_handguns.md L82: "PENDING:G23 | PENDING:G23 | NONE (the society"
- Every name describes its pattern, and `name_check` is Working on all 50 rows.
- `maker` is PENDING:G23 on all 48 sold rows.
- The two SO pairs have `maker` NONE, because they belong to the society and to no house. That puts no maker name in early.

### C0 (a)
Met: yes
> E: 01_roadmap.md L37: "minute one, hour ten, hour fifty, customization, stakes, money, links, Era 1"
> E: gates/gate-15_handguns.md L39: "pick up a revolver or a pistol and hit a can; every handgun fires with no tuition"
L39 fills all eight layers with rules, numbers or rows:
- **Minute one:** any handgun fires without tuition.
- **Hour ten:** revolvers never jam but reload in 2.5 to 8 s. Pistols reload in 1.5 to 3.4 s but jam below 30%. Plus the pocket gun, and the machine pistol at 10 m.
- **Hour fifty:** the holstered safari lines with the key gun on the sling, the full-moon revolver, the cased pair, and the Codex pages for 5% off reload.
- **Customization:** Gate 24 parts and Gate 25 finishes.
- **Stakes:** jams, dead chambers and frisks.
- **Money:** $150 to $16.5k on the street, $20k to $3.9M graded.
- **Links:** named gates.
- **Era 1:** the story's only.

B also gives each sub-family a handling model: controls, timings, the skill it rewards, a tell below 30% and its economy place. That satisfies the Phase 2 rule.

### C0 (b)
Met: yes
> E: gates/gate-15_handguns.md L280: "No contradiction found with Gates 1 to 12, Gate 14, Gate 13 C9, MI-181 or the GDD"
> E: gates/gate-14_bows_thrown_blackpowder.md L156: "carry=Light; holster (two). Two shots before reload; Gate 70"
> E: gates/gate-04_economy_model.md L508: "They are bound to the base that holds them; stolen in a raid"
> E: gates/gate-15_handguns.md L180: "never bound to a base; shown in the study (Gate 87)"
Gate 15 breaks no canon and no ruling:
- MI-181's canon check holds: the duellists are adults, and no row is found at a duelling ground.
- The pairs are Gate 2 D field 15's plain loaned pair and matched rifled pair, with its 8% gap.
- Gate 8 makes duels Era 2.
- GDD handguns become kinds (ED-327).

L280's claim is too broad in two places, both Minor:
- **BOW.0082.** Passed Gate 14's row still says the society uses it, but Gate 15 never names it. BOW.0082 also reloads and readies faster than both society pairs (M-2). This is Minor because Gate 70 sets the pairs' use (L265), and Gate 14 a1 M-9 already flagged the note.
- **0046 and Gate 4 I14.** 0046 cites Gate 4 I14 as a no-cash prize but drops I14's base binding without a logged reading. Gate 14 a1 M-4 found the same misfit for a carried prize (M-3).

### C0 (c)
Met: yes
> E: 01_roadmap.md L39: "Every GDD item it touches carries its DOC-04 19.4 row and era"
> E: gates/gate-15_handguns.md L281: "XG rows on every row; 19.4 lists no handgun; nothing above the Era 1 line"
> E: gates/gate-08_era_line.md L114: "A duel can end in death, and Era 1 deaths are never canon"
- `doc04_row` is NONE on every row, with a reason: 19.4 lists no handgun.
- Every row is a grounded, real-world pattern.
- `era_1` is the story's own on street and graded rows.
- `era_1` is Nothing on the society pairs, because Gate 8 makes duels Era 2.
- 0045 keeps the Era 1 loan out (XQ-43).
- `era_2` gives each class a door: D1 at Stranger, and Friend of the House for G4 and G5 (Gate 5 T5).

### C0 (d)
Met: yes
> E: gates/gate-15_handguns.md L188: "G1 $18,750 to $25k; G2 $75k to $100k; G3 $300k to $400k"
> E: gates/gate-15_handguns.md L102: "0045 NONE; 0046 Store; Bay"
> E: gates/gate-06_stats_kit_rating.md L334: "scaled by the condition restored"
These are used as written:
- F001 to F005 for the graded ceilings, with Gate 6 G's 25% band.
- F080 for the street.
- ED-302's ladder.
- Gate 10 D's sample row, which keeps $4k and Counter (ED-320).
- ED-299's 1% wear per fight, with each family's step inside plus or minus 50% (ED-323).
- D.7's safari wear.

One gap (part of M-3): 0046 can be repaired at Store or Bay, but its price is NONE. Gate 6 E charges 30% of the new price for a store repair, so that cost is undefined.

### C0 (e)
Met: yes
> E: 01_roadmap.md L41: "every name that the critic believes is a real trademark, model name, catchphrase or franchise look is Required (R-5)"
> E: gates/gate-03_originality_bible.md L45: "Every name, brand, logo, character, catchphrase, track, item and look is the game"
> E: gates/gate-15_handguns.md L148: "Massive triangular-barrelled steel pistol"
No name is a trademark, a model name or a catchphrase, so nothing is Required under R-5.

0059's art brief is the one look problem. It gives a triangular barrel to a 1980s big-bore pistol with a gas-operated rotating bolt, and players would name one living product line from that feature alone. I sort it as Minor (M-8) for two reasons: the roadmap asks for real patterns, and no name is used. Gate 3 A1 still asks that every look be the game's own.

### C0 (f)
Met: yes
> E: 00_program.md L40: "No harm to minors anywhere"
> E: gates/gate-15_handguns.md L284: "R-8: no row describes harm to a minor; no Troop 66 row; duellists are adults"
- No row, note or art brief involves a minor.
- No row is a Troop 66 weapon.
- The duellists are adults.
- Nothing touches Stein Island or Gill Bates.

### C0 (g)
Met: yes
> E: gates/gate-15_handguns.md L213: "SB-001 The Armoury Codex (adopted; Appendix D)"
> E: working/sandbox_idea_ledger.md L105: "Fourteen families, each with its own handling, plus a Codex wall"
> E: gates/gate-15_handguns.md L223: "MI-181 The Seconds (adopted; lands at Gates 70, 13, 15, 27 through Gate 2"
> E: sources/map/map_idea_ledger.md L2928: "Fix: rename its black-bordered calling cards, a term C.4 already uses."
> E: gates/gate-15_handguns.md L216: "SB-076 does not land in Gate 15, so no Curio contract or back-shelf row is added here"
> E: gates/gate-15_handguns.md L218: "SB-064 Band Edges (declined)"
**SB-001 is carried.** Families 5 and 6 become rows, the handling is in B, and the Codex bonus is ED-319. Every critic's Fix concerns "tommy-pattern", which belongs to Gate 16.

**MI-181 is carried.** It arrives through Gate 2's addendum; Gate 1 E lands no MI idea here (L224). All three Fix lines are answered:
- the calling-card term is not used;
- the stats are the sandbox's own, with no link to MI-041 or SB-025;
- no row is found at a duelling ground.

**The other ideas:**
- SB-063 and SB-064 are declined and recorded as considered.
- SB-074 is split and pending (XQ-65).
- SB-076 critic A's Fix is carried in part, with the reason recorded.
- SB-003, SB-004, SB-007, SB-068 and SB-072 are linked.

One citation slip is listed in M-6.

### C0 (h)
Met: yes
> E: gates/gate-15_handguns.md L286: "XQ-73 to XQ-75 marked as working assumptions"
> E: CROSS_THREAD_QUESTIONS.md L41: "One per world, Unique, as XQ-70 assumes for the Golden Flintlock"
> E: gates/gate-15_handguns.md L29: "the tells stay as presentation only and nothing else changes (ED-328)"
> E: 04_decisions_log.md L364: "the tells stay as presentation only and a jam clears by itself after"
Open questions are marked as open:
- XQ-73 to XQ-75 are open, each with a working assumption that the rows follow.
- SB-074's tells and the jam input are marked pending XQ-65.
- XQ-43 stays open.
- The Working `name_check` value marks Gate 3's open kinds, XO-06 and XO-13.

Two Minor gaps:
- L29 misstates ED-328's fallback (M-5).
- XQ-74 does not cover carrying 0046 into another world (M-3).

### C0 (i)
Met: yes
> E: gates/gate-15_handguns.md L287: "Gates 6, 7, 8, 10 and 14 read at their current versions"
> E: gates/gate-15_handguns.md L248: "first-family rule is set aside for that one item, and Gate 16 links to 0094"
> E: reviews/gate-14/findings_a1.md L317: "which does not fit a weapon carried to matches"
> E: gates/gate-09_multiplayer.md L45: "Worn gear and the weapons in hand or holstered"
The gate cites current sources, and Gate 13 is cited as parked at version 4. The new decisions sit with the passed gates as follows:
- ED-320 replaces the Gate 10 sample, as B1 asks.
- ED-321 follows ED-300.
- ED-324 refines Gate 7 D1 within its limits.
- ED-327 sets Gate 10 E1 aside for one item. That exception is logged and required by roadmap entry 16 (5).
- ED-319, ED-322, ED-323, ED-325, ED-326 and ED-328 change no rule of a passed gate.

Three Minor carry-overs remain: M-1 (the merged street ladder), M-2 (BOW.0082) and M-3 (Gate 4 I14 and Gate 9 A2 for a carried prize).

### C0 (j)
Met: n/a
> E: 01_roadmap.md L45: "Every competition (defined below) lists its broadcast moments"
> E: gates/gate-15_handguns.md L288: "No competition added. Society duels are Gate 70"
This criterion does not apply:
- Gate 15 adds no competition.
- No activity here has a reference Rachel named.
- The safari competition belongs to Gates 47 to 49.
- The duels and their broadcast moments belong to Gates 70 and 74.

### C0 (k)
Met: yes
> E: 01_roadmap.md L47: "Every game or system in which Troop 66 appears follows XQ-11"
> E: gates/gate-15_handguns.md L289: "Troop 66 appears in no row"
Troop 66 appears in no row or system here. GP-15's rule on competition weapons (Gate 12 L474) is owed by Gates 17, 18, 66 and 71.

### C0 (l)
Met: yes
> E: 01_roadmap.md L46: "Nothing is domestic busywork"
> E: gates/gate-15_handguns.md L290: "reload and jam clearing are inputs inside the fight"
There are no chores:
- Reloading and clearing a jam are inputs during the fight.
- Repair is Gate 6 E's store or Bay visit.
- `upkeep` is NONE and `consumable` is No.
- The Codex pages pay off as 5% off reload.

### Required corrections
None. Under XD-06's test, no finding would make a later gate build something different. Each one is one of these:
- a wording or record slip;
- a clash that a named later gate owns (23, 26, 27, 28 or 70);
- a placeholder number (R-10).

### Minor findings
- **M-1 (K3, C0 i: ED-320's single street ladder).** On the shared ladder, cheaper Gate 15 rows equal or beat passed Gate 14's black-powder handguns on all ten of E's keys:
  - 0002 ($2.2k) beats BOW.0081 ($2.4k) and BOW.0091 ($3k).
  - 0007, 0053 and 0057 beat BOW.0091.
  - 0001 and 0052 beat BOW.0092 ($6.5k).
  - At the same $1.9k, 0056 beats the pepperbox BOW.0093 on every card key except carry place (pocket against holster).

  E and B2's street table cover only Gate 15's own rows, so Gate 14's stated win at L191 (heavy hit from a holster) is now beaten by a cheaper six-shot gun.
  Fix: add the flintlock, cap-and-ball and pepperbox families to B2's street table with their fixed-fact win, or hand these pairs to Gates 27 and 28 by ID.
- **M-2 (C0 b, i: BOW.0082).** Gate 14 L156 still says the society uses its $14k street pair. Gate 15 makes 0045 the loaned pair and never names BOW.0082. BOW.0082 reloads in 15 s and readies in 0.5 s, against 20 s and 0.8 s for both society pairs. If a duellist may bring it, Gate 2 D field 15's 8% in-rank gap breaks.
  Fix: name BOW.0082 in D3 or ED-325 as a street pair that Gate 70 may admit or refuse, and correct L280.
- **M-3 (C0 b, d, h, i: 0046 as a carried prize).** Three gaps:
  - 0046 cites Gate 4 I14 but is "never bound to a base", while I14 binds no-cash prizes to their base and sends them to a raider's reliquary. No decision logs this reading; it is the same misfit as Gate 14 a1 M-4.
  - XQ-74's "one per world" does not say what happens when a holder carries the pair into another world, which Gate 9 A2 allows.
  - Repair at Store or Bay with price NONE leaves Gate 6 E's 30% store charge undefined.

  Fix: log one reading for all carried no-cash prizes (0046, Gate 14's 0089, Gate 13's 0073). It should cover base binding, raids and theft, other worlds, and the repair basis.
- **M-4 (K3 wording, B2 under ED-316).** L43 defines a fixed fact as shots, reload form, failure form or carry place, yet L53 gives the black-powder rifles range and hits as their win. On L43's four facts, the hunting pistol (one shot, 3 s, holster) matches or beats every single-barrelled black-powder rifle (one shot, 15 to 24 s, sling). Their ranges also tie at G1 (120 m) and G2 (130 m). What really separates the two is noise (Loud against Very loud) and the rating lean. The leans differ, so no row is dominated.
  Fix: restate the rifles' win as noise and lean, or add noise to the fixed facts.
- **M-5 (C0 h, ED-328).** L29 says nothing else changes if SB-074 is declined. ED-328 (L249; decisions log L364) says a jam then clears by itself after 1.5 s, which drops the tap-and-rack input at L35.
  Fix: make L29 say what ED-328 says.
- **M-6 (K1, C0 g: record slips).**
  - `sold_where` is mapped twice (L78 and L92), and D2 and D3 have no column for it.
  - SO rows have neither `rating_points` nor `spread` in D3, though L78 says Row.
  - 0045's `source` is Reward for a lent pair.
  - L23's free serials include 0030, 0050, 0080 and 0090, which lie outside ED-319's blocks, and omit 0095 to 0099, which lie inside them.
  - 0091 and L231 cite XO-06 and p3 for the commuters' machine pistols. Gate 1 records that item as XO-22 on p2, as story-only.
- **M-7 (K3 wording, E and B).**
  - L204 calls 0053 the cheapest eight-round holster pistol, but 0055 ($1.4k) holds ten in a holster. 0053's real wins are a medium hit over 0055 and 30 m over 0056.
  - L60 gives the pocket place to the single-shot family as its win, but revolvers 0004, 0005, 0006 and 0011 and semi-automatics 0051, 0056 and 0060 also ride in the pocket, and 0006, 0011 and 0060 also ready in 0.35 to 0.4 s.
  - L34's "draw in 0.3 s" does not fit 0033 (0.4 s) or 0037 (0.2 s).
- **M-8 (C0 e).** 0059's art brief (L148), "Massive triangular-barrelled steel pistol", on a 1980s gas-operated big-bore pistol, describes one living model's signature silhouette.
  Fix: drop the triangular barrel, or flag the row for the art pass's likeness check.
- **M-9 (Gate 6 D.7).** Rows 0021 to 0024 are named Scoped, and 0021, 0040 and 0043 show a scope in their art, but D.7 has a separate scope slot (Reach 50, Steadiness 100).
  Fix: say the scope is art only and the slot still takes its own row, or drop the word.
- **M-10 (K2, for Gate 28).** These have no row and no named owner:
  - the toggle-lock pistol;
  - an integrally suppressed pistol (Gate 16 has an integrally suppressed SMG);
  - a home-built or unserialised pistol;
  - a 1920s pattern;
  - Gate 14 a1 M-11's single-shot percussion pistol (L291 answers only the second half of that finding).
  Fix: name an owner for each, or list them for Gate 28's sample.
- **M-11 (clash with Gate 16 in the safari slot, noted but not judged).**
  - Four graded prices are shared: $20k (RFL.0023 and 0021), $22.5k (RFL.0025 and 0040), $92k (RFL.0037 and 0041) and $3.9M (RFL.0041 and 0043). This contradicts L189.
  - RFL.0083 ($370k) loses 2 per repair while the dearer 0042 ($372k) loses 3, contradicting L192.
  - RFL.0085 repeats 0043's lean (Stopping power 80, Reach 70), contradicting L194.
  - L196's "cheapest G5" becomes a tie.
  Whichever gate passes second moves its prices.
- **M-12 (clash with Gate 16 on keys, filing and doors, noted but not judged).**
  - The fire-mode key is `modes` here (ED-322) and `mode` in Gate 16 (ED-332), with different values.
  - RFL.0009 (open bolt, wire stock, $3.1k, Light; holster) is 0091's kind filed in a second family, against Gate 10 E1. It shares 0093's price and lets a player avoid L63's Medium-carry cost.
  - The gold pair RFL.0010 is open bolt, but its plain pattern, 0094, is closed bolt with a selector.
  - XQ-75 opens every select-fire and machine pistol at Stranger. Gate 16's ED-333 and XQ-78 hold later automatics at Known or Regular.
  - Calibre classes differ: AMO.HGN (service) here against AMO.RFL (pistol) in Gate 16, and the duelling ball under AMO.HGN against ED-304's AMO.BOW.
  Gates 23, 26 and 27 each need one answer.

### Optional
- The `name_check` of 0063, 0091 and 0094 could cite XO-13 and XO-06, as Gate 16's rows do.
- 0053's art brief says "Parkerized", a process word that comes from a trade name. Gate 3's common-words row suggests "phosphate-finished".
- The holster carry in ED-321 leaves the sling free for the C.14 key gun. That gives the two handgun lines an edge on key-gun hunts that no sling-carried family has. Gates 47 and 48, already in ED-321's revisit column, should weigh it under ED-316.
- 0046's 8% sway gap over 0045 exists only in the notes, and no `combat_stats` key carries sway. Gate 27 could add a key, or Gate 70 could hold the figure.

### Earlier passed gates still stand
- **Gate 1:** stands; E lands no MI idea here. The XO-22 citation is in M-6.
- **Gate 2:** stands; D field 15 is followed: the pistols are Gate 15 rows, both pairs exist and the 8% gap is kept.
- **Gate 3:** stands; names are by kind. The 0059 look note is M-8.
- **Gate 4:** stands; F001 to F005 and F080 are used as written. I14's base clause needs one logged reading for carried prizes (M-3).
- **Gate 5:** stands; the T5 ranks set the doors.
- **Gate 6:** stands; D.7, E and G are applied, and every figure is in range. The scope note is M-9.
- **Gate 7:** stands; ED-324 stays within D1's limits.
- **Gate 8:** stands; duels are Era 2.
- **Gate 9:** stands; A2 is cited. XQ-74 should cover other worlds (M-3).
- **Gate 10:** stands; ED-320 follows B1, and ED-327's one-item exception to E1 is logged and required by roadmap entry 16 (5).
- **Gate 11:** stands; it is untouched.
- **Gate 12:** stands; the XG rows are on every row, and the GP rows are answered or sent.
- **Gate 14:** stands for its own catalogue, with notes on BOW.0082 (M-2) and the merged street ladder (M-1).
- **Gate 13** has not passed (it is parked at version 4). Gate 15 does not depend on it.

### What I read
All at the reviewed commit; paths are relative to P.
- **The deliverable:** gates/gate-15_handguns.md, all 291 lines, re-parsed by my own scripts outside the repository.
- **The brief:** reviews/gate-15/brief_a1.md.
- **Roadmap:** 01_roadmap.md: C0, K1 to K4, entries 14 to 16, and Gate 28.
- **Program:** 00_program.md: R-4, R-5, R-8, R-10, section 3 and XD-06.
- **Decisions:** 04_decisions_log.md: ED-299 to ED-338, plus ED-159, ED-215 and ED-221.
- **Questions:** CROSS_THREAD_QUESTIONS.md: XQ-65, XQ-70, and XQ-73 to XQ-78.
- **Repository tools:** PATHS_IN_THIS_REPO.md and tools/check_gates.py.
- **Passed gates:**
  - Gate 10: A1, A2, B1 to B4, D, E1, E2 and E4.
  - Gate 6: D.7, E and G.
  - Gate 4: F001 to F005, F080 and I14.
  - Gate 9: A2 and A3.
  - Gate 7: D1.
  - Gate 5: T5.
  - Gate 8: MI-181's row.
  - Gate 2: D fields 11 and 15, and the addendum.
  - Gate 3: A1, A2, A5, XO-06, XO-13 and E2.
  - Gate 1: E and XO-22.
  - Gate 12: the XG rows and GP-01 to GP-15.
  - Gate 14: all of version 1, and reviews/gate-14/findings_a1.md.
- **Gate 16:** its rows, decisions and questions, read for clashes only.
- **Idea sources:**
  - working/sandbox_idea_ledger.md: SB-001, SB-063, SB-064, SB-068, SB-072, SB-074 and SB-076, with their critic lines.
  - sources/map/map_idea_ledger.md: MI-181.
  - sources/gdd/appendix_d_era2_sandbox_content_v1.md: SB-001.
  - The GDD v2.12 text, for its handgun mentions.
- **Context only:** working/author_brief_g15.md.

---
Verdict: PASS
R-n: none
M-1: Cheaper Gate 15 street rows equal or beat Gate 14's black-powder handguns on the shared ED-320 ladder; add those families to B2's street table or hand the pairs to Gate 28.
M-2: Gate 14's BOW.0082 still claims the society and outruns both society pairs; name it in D3 or ED-325 and correct L280.
M-3: 0046 drops Gate 4 I14's base binding without a logged reading; XQ-74 misses the cross-world case; its store repair is undefined at price NONE.
M-4: B2 gives the black-powder rifles range and hits as fixed facts against L43; the real difference is noise and lean.
M-5: L29 says nothing else changes if SB-074 is declined; ED-328 removes the tap-and-rack input.
M-6: Record slips: sold_where mapped twice, SO rating_points and spread missing, 0045 source Reward, free-serial list against ED-319's blocks, XO-22 not XO-06 for 0091.
M-7: E and B wording: 0053's eight-round claim, the pocket place as a single-shot fact, the 0.3 s draw.
M-8: 0059's triangular-barrelled art brief describes one living model's look; vary it.
M-9: The Scoped names and scope art on safari rows sit beside D.7's separate scope slot; clarify or drop.
M-10: Notable types without an owner (toggle-lock, integrally suppressed, home-built, 1920s, single-shot percussion) for Gate 28.
M-11: Gate 16 clash in the safari slot: four shared prices, G3 durability order, repeated G5 lean, tie for cheapest G5.
M-12: Gate 16 clash: modes against mode, RFL.0009 against 0091, gold pair action against 0094, rank doors against XQ-75, calibre classes.
