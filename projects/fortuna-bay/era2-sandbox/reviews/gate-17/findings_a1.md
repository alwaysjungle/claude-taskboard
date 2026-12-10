Reviewed commit: 516050917bb6e057f5e78adaa0373fb2217950bd
Deliverable: gates/gate-17_shotguns_mgs_snipers.md
Critic: general-purpose subagent, Opus 5.5, max effort, launched 2026-12-10T05:27Z
Started: 2026-12-10T05:27Z
Finished: 2026-12-10T05:59Z
Tool calls: 93
Verdict: REVISE

One Required finding holds the gate. The elephant-gun keys are keyed to a boss tier, so one gun can finish several boss kinds. The adopted SB-073 keys each gun to one boss kind, and section F says SB-073 was carried. Everything else passes. I re-derived the schema, coverage, numbers, names, Troop 66 handling and eras with my own scripts, and they are sound. There are 8 Minor findings and 4 Optional ones. "Met" below means no Required finding against that item.

### Criterion (1)
Met: yes
> E: gates/gate-17_shotguns_mgs_snipers.md L78: "A script expanded all 45 rows through this map"
> E: gates/gate-17_shotguns_mgs_snipers.md L352: "PENDING appears only in fields other gates own"
> E: gates/gate-10_item_database.md L238: "A catalogue gate passes only when no row it owns has a PENDING token in a field it owns"
> E: gates/gate-15_handguns.md L91: "PENDING:G23 (the arms counters)"
I parsed D myself. It has 45 rows of 17 cells each, and no cell is empty. Through C's field map, all 45 of Gate 10's B2 and B3 fields and all 11 WPN ext keys resolve to one value or one token on every row, for each class (ST, SF, KY). combat_stats carries reload_s, ready_s, range_m, noise, hit_class, shots and modes on every row.

PENDING appears only in fields that other gates own:
- maker (G23)
- store on street rows (G23, the arms counters)
- web_markup (G92)
- the more= key of combat_stats (G27)

Gate 17 owns none of these, so Gate 10's PENDING rule holds. The field map's notes in brackets follow the same style as passed Gates 14 and 15. They explain a value; they are not a token with a comment inside a cell.

### Criterion (2)
Met: yes
> E: 01_roadmap.md L156: "Pump, break, semi and drum shotguns; light, medium and heavy machine guns"
> E: gates/gate-17_shotguns_mgs_snipers.md L353: "all 11 families in A have rows (PU 8, BK 6, SE 3, DR 3, PT 1, LM 4, MM 3, HM 3, SN 5, AM 6, EL 3)"
> E: gates/gate-17_shotguns_mgs_snipers.md L29: "No row is that gun, takes its name or look"
My count matches: 45 rows in 11 sub-families. Every roadmap item has rows: the four shotgun actions, light, medium and heavy machine guns, bolt and anti-materiel rifles, and elephant guns. The SB-001 families are covered too:
- family 9: side-by-side, pump, semi, drum, sawn-off and the punt gun;
- family 10: water-cooled, belt-fed LMG, GPMG and the rotary;
- family 8's anti-materiel rifle and elephant double rifle.

The cookie-table gun is not offered, and no row looks like it (ED-350; Gate 10 L548). L31 names the types that have no row, for Gate 28. O-4 adds a few more.

### Criterion (3)
Met: yes
> E: gates/gate-17_shotguns_mgs_snipers.md L189: "G1 $18,750 to $25k; G2 $75k to $100k; G3 $300k to $400k"
> E: gates/gate-17_shotguns_mgs_snipers.md L198: "in every pair each side wins at least one fixed fact and gives one up"
> E: gates/gate-17_shotguns_mgs_snipers.md L230: "No row is equal or better on every key than a row at the same or a higher price"
> E: gates/gate-17_shotguns_mgs_snipers.md L230: "a cheaper street row may outlast a dearer one of another sub-family"
> E: 04_decisions_log.md L378: "Inside a Gate 16 street sub-family, a dearer row is never less durable"
My scripts covered every row, not a sample. I also read 0008, 0091 to 0093, 0113 and 0121 to 0123 line by line.

**Graded rows (0005 to 0007, 0114 to 0116).**
- They sit inside Gate 6 G's bands of 75% to 100% of F00n.
- Points total 30, 60, 90, 120 and 150: the rifle slot's 150 times each grade's share.
- Spreads stay within half a share.
- Wear is 0.6% and 0.75% per hunt, inside 0.5% ±50%. mlpr is between 1 and 5.
- The trick-free G4 row (0114, $1.33M) is under $1.45M.

**The merged safari slot (52 graded rows from Gates 14 to 17).**
- No dearer row is less durable at any grade, and no Gate 17 lean repeats.
- Every Gate 17 graded row wins at least one of ED-349's seven fixed facts against every other family at its grade, and gives at least one up. So E1's table (L200 to L220) is true by the numbers.

**Street and key rows (39).**
- No row is dominated on the eight keys.
- No price is shared inside Gate 17, or with any priced row of Gates 14 to 16.
- B's spans match the rows in all 11 sub-families. Bands, price_ref labels and tiers are correct.

Open points: M-1 (street durability runs against price inside four sub-families, which Gates 15 and 16 do not allow), M-2 (fixed-fact list clash with Gate 16 v2; no AM bolt time) and O-1 (the rotary is a thin choice).

### Criterion (4)
Met: yes
> E: gates/gate-17_shotguns_mgs_snipers.md L355: "No maker, model code or nickname"
> E: gates/gate-17_shotguns_mgs_snipers.md L142: "Short boxy bullpup shotgun, two tubes under the barrel, a selector between them"
> E: gates/gate-17_shotguns_mgs_snipers.md L173: "Massive rifle with a long slab receiver, ten-round box, bipod"
> E: reviews/gate-15/findings_a1.md L294: "describes one living model"
All 45 names are a kind plus a period, line or grade. None uses a maker, model code, service designation or nickname. The rotary, the crank gun, the automatic rifle and the squad gun are all described generically. I found no name that I believe is a real trademark or model name.

Near misses:
- Art briefs that draw one product line's signature look (M-6). 0008 is today's twin-tube bullpup pump with 14 shells and a tube selector. 0113 is the 1980s ten-round semi-automatic anti-materiel rifle with a slab receiver. Both are living lines, and two more briefs point at single historic models. Gate 15 a1 M-8 sorted the same kind of finding as Minor.
- "The Quarry Lodge" (M-7).
- "magnum" in a row name (O-2).

### C0 (a)
Met: yes
> E: gates/gate-17_shotguns_mgs_snipers.md L56: "it fires with no tuition; every row works from the first trigger pull"
> E: gates/gate-17_shotguns_mgs_snipers.md L65: "$260 to $61k street, $240k for the rotary"
All eight layers are present and concrete:
- Minute one: the $260 and $780 guns.
- Hour ten: 6 m, 150 rounds, lens flash and the rank doors.
- Hour fifty: the safari slot, the Lodge, base guns and the +5% Codex bonus.
- Customization: parts, finishes, and 0105's built-in suppressor.
- Stakes, money, links and Era 1.

B gives each of the 11 sub-families a handling model and the skill it rewards, as the roadmap's Phase 2 rule asks. The key wording in L62 and L64 reads per boss, so it changes with R-1.

### C0 (b)
Met: yes
> E: gates/gate-17_shotguns_mgs_snipers.md L358: "No contradiction found with Gates 1 to 16"
> E: sources/gdd/appendix_c_rough_concepts_v2_12.md L647: "(C.10) or won from smaller hunts"
> E: gates/gate-17_shotguns_mgs_snipers.md L53: "bought, never dropped (SB-073)"
I found no clash with story canon, Rachel's rulings or the map. The troop's gun follows DOC-04 row 77 and XG-036. I checked the map ledger's "Gate 17" rows (L412, L1001, L1407, L1425, L2591): they are the map program's Gate 17, Waterways (map_01_roadmap L97), as F says.

One GDD line has no recorded reading (M-4). C.14 says boss kit is bought at the Poacher's or won from smaller hunts. F L267 reads the Poacher's part, but the rows say keys are bought, never dropped. The Gate 14 hand-cannon line is covered under C0 (i).

### C0 (c)
Met: yes
> E: gates/gate-17_shotguns_mgs_snipers.md L93: "19.4 lists none of these kinds"
> E: gates/gate-17_shotguns_mgs_snipers.md L67: "The elephant guns are Era 2 keys (XG-042: Era 1 Nothing)"
DOC-04 19.4 (the 9 Dec export) has no generic shotgun, machine-gun or sniper row. Row 77 is the troop's arsenal and is not offered. Row 100 is the monster safari, which the KY rows carry. The SF rows carry NONE, as the graded rows of Gates 14 to 16 do. Nothing above the Era 1 line is shown in Era 1: the keys are Era 1 Nothing, and every street gun is a grounded pattern.

### C0 (d)
Met: yes
> E: gates/gate-17_shotguns_mgs_snipers.md L228: "then the heavy ladder H1 $25,000 to $74,999"
> E: gates/gate-04_economy_model.md L343: "Weapons, rocks to anti-materiel and heavy"
> E: gates/gate-17_shotguns_mgs_snipers.md L284: "K1 $50k for Tier I (half F002), K2 $200k for Tier II (half F003)"
Every price sits under F080 ($0 to $5M, any cash): street $260 to $240k, keys $50k to $750k, graded $18.8k to $4.95M. The graded bands are 75% to 100% of F001 to F005. The heavy ladder (H1 to H3) sits between the safari bands, so no G0 row falls inside a graded band. The key ladder is exactly half of F002, F003 and F004. Tier follows price for gear outside the slot (Gate 10 B3), and resale is Store-new 70% (Gate 4). I found no arithmetic errors.

### C0 (e)
Met: yes
> E: gates/gate-17_shotguns_mgs_snipers.md L355: "The Quarry Lodge is working (ED-348)"
> E: gates/gate-17_shotguns_mgs_snipers.md L153: "Fat cylinder under a short barrel, folding stock above"
These are the same points as Criterion (4). I do not believe any name is a real trademark, model name, catchphrase or franchise term, so nothing is Required under R-5. Two points go to Gate 3:
- M-6: four art-brief looks.
- M-7: "The Quarry Lodge" sits close to the title and premise of a 2022 horror game about a werewolf-hunting family at a summer camp, and here it sells silver for the Wolfman. SB-073's steward name, which ED-348 adopts as "its steward", is one letter from Brannock, a real company name that Appendix D already removed (Gate 3 XO-12).

### C0 (f)
Met: yes
> E: gates/gate-17_shotguns_mgs_snipers.md L362: "no row describes harm to a minor; no Troop 66 row"
> E: 00_program.md L40: "No Troop 66 scout is ever hurt"
R-8 holds:
- No row describes harm to a minor, and there is no Troop 66 row.
- No row is, or looks like, the troop's gun, and nothing can be taken from, dropped by, won from or traded with the troop (L29, ED-350).
- A Gate 17 gun used against the troop in a competition scores points only, never a scout (GP-15, L265).

### C0 (g)
Met: no (R-1)
> E: working/ideas_session2.md L117: "Reusable keys (the guns) are bought once per boss and work only on that boss"
> E: working/ideas_session2.md L120: "the Sign keeps it from being a shopping list"
> E: gates/gate-17_shotguns_mgs_snipers.md L53: "each a finishing hit on the boss kinds whose"
> E: gates/gate-17_shotguns_mgs_snipers.md L301: "Each of rows 0121 to 0123 serves at least one boss of its tier"
> E: gates/gate-17_shotguns_mgs_snipers.md L251: "reusable key guns bought once and keyed to a boss kind"
**What SB-073 says.** The key guns "are bought once per boss and work only on that boss's kind". The steward sells a boss's key only against a Sign, which is proof you have met that boss. The idea's own second take says the Sign "keeps it from being a shopping list".

**What Gate 17 does instead.** It writes three key rows, one per tier:
- L53 makes each gun a finishing hit on "the boss kinds" that list it.
- XQ-81 lets each row serve "at least one boss of its tier", so Gate 48 may list one gun on several boss kinds.
- ED-348 sells a row against the Sign of any one boss that lists it. So one Sign buys the finishing hit for kinds the hunter has never met.
- F L251 restates SB-073 as "keyed to a boss kind" and marks it Carried. The departure is therefore neither carried nor recorded.

**Why it is Required (XD-06).** Later gates would build something different:
- Gate 48 would share a tier key across kinds instead of asking for one gun per kind.
- Gate 17's row count would change.
- Gate 92's key sink would change: one $50k gun for every Tier I kind, instead of one per kind.
- The Lodge's Sign loop would play differently.

ED-347's prices pegged to tier are not in question; they work unchanged with per-kind keys. Gate 6 L291 ("boss-specific kit is required to finish that boss") also reads more naturally per kind.

**The rest of C0 (g) is met.**
- SB-001: families 8 to 10, the Codex +5% and the customization line are carried. The critics' one Fix (tommy-pattern) belongs to Gate 16, and the Mk48 line is honoured.
- SB-073 critic B's Fix is carried by ED-347. Critic C's Fix goes to Gate 26, recorded in ED-354.
- SB-075, SB-063 and SB-064 are considered, with their Fixes honoured. SB-074 is marked pending.
- No MI idea lands here. Neither Gate 1 E nor the Gate 2 addendum names sandbox Gate 17 or the arms gates.

No gate is named as owner of SB-073's $250k-a-season membership or of the Lodge itself (M-5).

### C0 (h)
Met: yes
> E: gates/gate-17_shotguns_mgs_snipers.md L364: "XQ-79 to XQ-81 are working assumptions, not decided"
> E: gates/gate-17_shotguns_mgs_snipers.md L300: "the other two doors and their sites wait for the map thread"
XQ-79 to XQ-81 are marked as working assumptions, each with an owner (Rachel, the map thread, Gate 23 or Gate 48). SB-074's tells wait on XQ-65, and the Lodge's names wait for Gate 3. None is presented as final.

### C0 (i)
Met: yes
> E: gates/gate-17_shotguns_mgs_snipers.md L365: "Gate 16 read at version 2 on disk, in revision"
> E: gates/gate-17_shotguns_mgs_snipers.md L242: "Three Gate 17 rows beat one Gate 14 row"
> E: gates/gate-14_bows_thrown_blackpowder.md L190: "Hand cannon: heavy hit, cheapest gun"
> E: gates/gate-17_shotguns_mgs_snipers.md L163: "Towed on its carriage behind a vehicle (Gate 7 D2)"
Every passed gate that Gate 17 touches still stands, with two Minor exceptions:
- Gate 14 E's "cheapest gun" line for the hand cannon no longer holds. Gate 17 records this honestly at L242 for Gate 28, but there is no register entry (M-8).
- 0091 cites Gate 7 D2 for towing, and D2 has no towing (M-3).

Gate 16 v2 is read at the version on disk and marked as in revision. Clashes with it are noted below.

### C0 (j)
Met: n/a
> E: gates/gate-17_shotguns_mgs_snipers.md L366: "No competition added. The safari"
Gate 17 adds no competition, and no activity with a reference Rachel named (R-5). The safari's broadcast moments belong to Gate 47, and Citizen Strike's to Gate 71.

### C0 (k)
Met: yes
> E: gates/gate-17_shotguns_mgs_snipers.md L367: "working assumption held (F, ED-350)"
> E: gates/gate-17_shotguns_mgs_snipers.md L265: "scores points only, never a scout"
Troop 66 appears in two places only: as owner of a gun that is never offered, and as a target in competitions, where a Gate 17 gun scores points only and never hurts a scout. Both follow XQ-11's working assumption (D-59).

### C0 (l)
Met: yes
> E: gates/gate-17_shotguns_mgs_snipers.md L368: "Reloads, barrel swaps and tripod set-up are timed inputs inside a fight"
There is no upkeep loop. Reloads, barrel swaps and tripod set-up happen inside fights, and repair is a store visit. The water-cooled gun never overheats, so there is nothing to refill.

### Required corrections
**R-1 (C0 g; touches Gate 6 G and Gate 48).** The elephant-gun keys are keyed to a boss tier, but the adopted SB-073 keys each one to a single boss kind. A fix must show (a) or (b).

(a) Keys per boss kind:
- L53, the notes of 0121 to 0123, ED-347, ED-348 and XQ-81 all say a key gun is a finishing hit only on the one boss kind whose key_kit lists it.
- Gate 48 lists each KY row on one boss kind.
- Each further kind that needs an elephant gun gets its own KY row in the free serials (0124 onward), priced on ED-347's ladder by its tier.
- L62 and L64 match.

(b) A logged decision that replaces per-kind keying with per-tier keys:
- It gives the reason.
- It states which Sign buys a tier key, so that a hunter cannot buy the finishing hit for a kind not yet met, or it says why that is now intended.
- F L251 changes from Carried to a recorded departure, as C0 (g) allows.

### Minor findings
- **M-1 (K3; durability pattern of Gates 15 and 16).** Inside four street sub-families, a dearer row loses more condition per repair:
  - BK: 0021 ($260, mlpr 4) vs 0023 ($410, mlpr 5)
  - LM: 0073 ($10.6k, mlpr 2) vs 0074 ($14.2k, mlpr 3)
  - HM: 0091 ($12.9k) and 0092 ($58k), both mlpr 2, vs 0093 ($240k, mlpr 3)
  - SN: 0102 ($7.7k, mlpr 2) vs 0103 ($11.8k, mlpr 3)

  This is legal at G0 (Gate 14 a1 O-3). But ED-323 and ED-342 keep the order inside a family, and L230's "of another sub-family" implies Gate 17 does too. Fix: move the five values, or log why Gate 17 differs and reword L230.
- **M-2 (K3; clash with Gate 16 v2).** ED-349 and L198 compare families on ready, range, shots, noise, reload, carry and hit class. For the same merged slot, Gate 16 v2 (L197; ED-336, ED-340) uses action, follow-up time, magazine, range class, noise, carry and hit class. By my check, E1 holds under both lists. But B gives no bolt or follow-up time for AM (L52), while SN has 1.2 s (L51). Fix: state AM's follow-up time, and name one list for Gate 28.
- **M-3 (C0 i; Gate 7 D1 and D2).**
  - 0091 (L163) is towed and cites Gate 7 D2, but D2 has no towing.
  - ED-353 names only 0081, 0092 and 0093 as IDs for Gate 18's mounts, so neither the punt gun's boat (0061) nor 0091's tow carriage has an owner.
  - 0081 and 0092 ride in a trunk, but how they are carried on foot to the tripod spot is not stated.

  Fix: name Gate 18 for 0061 and 0091, correct the D2 citation, and state how the tripod guns are carried on foot.
- **M-4 (C0 b; GDD C.14).** Appendix C L647 says boss kit is bought at the Poacher's "or won from smaller hunts". F L267 records a reading for the Poacher's part only (XQ-80), while L53 says "bought, never dropped". Fix: record a reading in F L267 or ED-348, for example that smaller hunts win Signs, leads or cash, not keys.
- **M-5 (C0 g, C0 i; Gate 5 T5).** ED-348 makes the Poacher's meat-locker back room the Lodge's first door. Gate 5 T5 (L88) gives "the back room at Friend". Does the first door, which sells the Tier I key, need Friend of the House? Does a ban at the Poacher's close it? Also, no gate is named as owner of SB-073's membership ($250k a season, a seasonal sink) or of the Lodge itself (steward, doors, Sign rules). Fix: state how T5 applies to that door, and name the owning gate.
- **M-6 (K4, C0 e).** Four art briefs draw one product line's signature silhouette:
  - 0008 (L142) and 0113 (L173): one living line each.
  - 0052 (L153): twelve-shot revolving cylinder with the stock folding over the top.
  - 0082 (L161): angular stamped receiver, bipod at the muzzle, belt drum on the side.

  This is the same kind of finding as Gate 15 a1 M-8. Fix: vary one defining feature of each look.
- **M-7 (K4, C0 e).** "The Quarry Lodge" echoes the title and werewolf-hunting premise of a 2022 horror game. The SB-073 steward name behind ED-348's "its steward" is one letter from Brannock, which was already removed as a real company (Gate 3 XO-12). Both are marked working. Fix: put both on Gate 3's screen list explicitly.
- **M-8 (C0 i; Gate 14).** 0002, 0021 and 0022 each equal or beat WPN.BOW.0072 on every key at a lower price. So Gate 14 E's "Hand cannon: heavy hit, cheapest gun" no longer holds. L242 records this for Gate 28. Fix: also enter it in the conflict register or the findings ledger, as C0 (b) asks.

### Optional
- **O-1 (K3).** The $240k rotary (0093) is the only street gun in H2. It wins on shots (1,500) but trails rows costing $7.7k to $61k on most other keys. It is a thin choice for Gate 28 to watch (numbers are placeholders, R-10).
- **O-2 (K4).** 0104's name uses "magnum", which Gate 15's K4 avoided, and one 1990s long-range rifle line has Magnum in its model name. "Heavy-calibre" would do.
- **O-3.** ED-352's Known list (tactical and high-capacity shotguns, punt gun, early LMGs, police rifle) does not describe 0025, the engraved over-under that L91 places at Known.
- **O-4 (K2).** For L31's list of types with no row, which goes to Gate 28:
  - the dual-mode pump or semi-automatic combat shotgun;
  - the volley gun;
  - the First World War trench-pattern pump;
  - a grounded big-bore double rifle sold as an ordinary street item, which SB-073's Era line allows in Era 1.

### Earlier passed gates still stand
- **Gate 3:** stands. Names are by kind, and the Poacher's is cleared. The Lodge and steward names are working (M-7).
- **Gate 4:** stands. F080 ($0 to $5M, any cash), F001 to F005, and resale at Store-new 70%.
- **Gate 5:** stands. ED-352's rank doors fit T5, and buying alone never raises rep. The back-room question is M-5.
- **Gate 6:** stands. Bands, points, spreads, wear, mlpr, the $1.45M curio cap, and keys with no points all hold. Its boss-specific kit (L291) and "No points; required for one boss" (L385) fit R-1's option (a) better.
- **Gate 7:** stands within "the arms gates (13 to 27) may refine weapon slots", apart from the towing citation (M-3).
- **Gate 8:** stands (XG-042: the Poacher's opens at D1).
- **Gate 10:** stands. Schema, token rule, tier rule, key_kit, and no row for Troop 66's arsenal.
- **Gate 11:** stands (the Lodge is found, not marked).
- **Gate 12:** stands (GP-10, GP-12, GP-15, XG-036, XG-122).
- **Gate 13:** stands (ED-316 pattern).
- **Gate 14:** stands, except the hand-cannon line (M-8).
- **Gate 15:** stands. No shared prices; its durability pattern is behind M-1.
- **Gate 16 v2** (in review; noted, not judged):
  - The fixed-fact lists differ (M-2).
  - The same full-power rifle round is AMO.RFL in Gate 16 but AMO.HVY here. ED-353 already sends the merge to Gate 26, so this is not a finding.
  - ED-342's durability pattern is behind M-1.
  - E1's merged-slot order (L194) places Gate 17's rows against rows of Gates 14 to 16, for example Gate 16's $19k row at mlpr 4. If Gate 16's revision moves a graded price or mlpr, L194 needs a re-run.

### What I read
I read only the reviewed commit, extracted with git archive to /tmp, and edited and committed nothing. The tool-call count includes this hand-back call. Paths are relative to P unless they start with sources/.

**Brief and deliverable**
- reviews/gate-17/brief_a1.md.
- gates/gate-17_shotguns_mgs_snipers.md, in full. My own python -I scripts parsed all 45 rows and checked:
  - cells, the field map, B's spans, bands, tiers and shared prices;
  - SF points, spreads and wear;
  - the 52-row merged safari slot: durability, leans, and fixed-fact pairs under both ED-349 and ED-336/340;
  - street dominance on eight keys, inside Gate 17 and against 96 street rows of Gates 14 to 16;
  - mlpr order inside each sub-family;
  - every evidence quote in this report, against the commit.

**Program files**
- 00_program.md: R-4, R-5, R-8, R-10, sorting.
- 01_roadmap.md: C0, K1 to K4, Phase 2, entries 17 and 28.
- 04_decisions_log.md: ED-213, ED-300 to ED-354.
- PATHS_IN_THIS_REPO.md.

**Gates**
- Gate 1: B, E, XO. Gate 2: addendum. Gate 3: L53, XO-12, the Poacher's.
- Gate 4: F001 to F005, F080, resale. Gate 5: T5. Gate 6: D.7, E, G.
- Gate 7: D1, D2. Gate 8: XG-042. Gate 10: A1, A2, B2 to B4, E, token rule.
- Gate 12: XG-036, XG-122, GP-10, GP-12, GP-15.
- Gate 14: rows, E. Gate 15: rows, E, K4, ED-323. Gate 16 v2: rows, E1, L197, L227.

**Reviews and working files**
- reviews/gate-15/findings_a1.md: M-1, M-8, M-11, M-12.
- working/ideas_session2.md: SB-073, SB-075.
- working/sandbox_idea_ledger.md: SB-001, SB-073 and their critics.

**Sources**
- sources/gdd/appendix_c_rough_concepts_v2_12.md: C.14.
- sources/gdd/appendix_d_era2_sandbox_content_v1.md: SB-001.
- sources/story/story_plan_doc/doc04_narrative_rules.md: 19.4 rows 77 and 100.
- sources/map/map_idea_ledger.md: the five "Gate 17" rows. sources/map/map_01_roadmap.md: L97.
- GDD PDF text: Sections 4, 6 and 7, and the cookie table.

No memory was used.

Verdict: REVISE
R-1: Elephant-gun keys are keyed to a boss tier (one gun finishes several boss kinds and is bought with any one Sign), against adopted SB-073's one gun per boss kind. Key them per kind, or log the departure with a Sign rule and fix F L251.
M-1: Street mlpr runs against price inside BK, LM, HM and SN (five pairs), unlike Gates 15 and 16. Move the values, or log the reason and reword L230.
M-2: ED-349's fixed-fact list differs from Gate 16 v2's for the same slot, and AM has no stated bolt time. Add it and name one list for Gate 28.
M-3: 0091's towing cites Gate 7 D2, which has none. 0061 and 0091 are missing from ED-353's mount IDs, and the tripod guns' on-foot carry is not stated.
M-4: C.14's "or won from smaller hunts" route for boss kit has no recorded reading against "bought, never dropped".
M-5: State whether the Poacher's back-room door needs Gate 5 T5's Friend rank, and name the gate that owns the Lodge and its $250k membership.
M-6: The art briefs of 0008, 0113, 0052 and 0082 draw single product lines' signature looks. Vary one feature of each.
M-7: Put "The Quarry Lodge" (echoes a 2022 werewolf-hunting game) and the SB-073 steward name (one letter from Brannock) on Gate 3's screen list.
M-8: Gate 14's "cheapest gun" line for the hand cannon no longer holds. Log it in the register for Gate 28.
