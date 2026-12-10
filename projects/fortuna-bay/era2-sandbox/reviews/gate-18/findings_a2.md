Reviewed commit: f51632440f52d6ca11b6c80196cf986ddf782ffb
Deliverable: gates/gate-18_launchers_explosives_heavy.md
Critic: general-purpose subagent, Opus 5.5, max effort, launched 2026-12-10T07:21Z
Started: 2026-12-10T07:21Z
Finished: 2026-12-10T07:50Z
Tool calls: 77
Verdict: REVISE

Attempt 1's two Required findings are fixed:
- a1 R-1 (keys per boss kind) holds on every point of its option (a) list, with one gap. Two of the places that list names, E3 (L439) and XQ-83, say "one kind" but leave out "sold only against that kind's Sign" (M-2).
- a1 R-2 (the nitrogen charge is hauled, not sold) holds on every point of its option (a) list.

Version 2's changes for a1's minors and optionals are in place, as its "Version 2 changes" section lists them; I diffed it against the archive. I reran my own checks over all 67 rows at the commit, and the rows hold. The checks covered:
- bands, tiers and graded bands;
- shared prices, inside the gate and against the 259 priced rows of Gates 13 to 17;
- the 366 dominance pairs and durability order;
- B's spans, E3's claims, E4's named pairs and E5's sums;
- store ranks, carry places, mounts and the field map.

One sentence that version 2 added breaks a passed gate. A L96 lets the punt gun ride every roster boat from the Classic Runabout up, superyachts, workboats and submersibles included. Passed Gate 17 says the punt gun fires only from the bow of a small boat (R-1). The fix is one sentence. There are five Minor findings.

### Criterion (1)
Met: yes
> E: gates/gate-18_launchers_explosives_heavy.md L228: "Every one of Gate 10's 45 B2 and B3 fields and 11 ext keys resolves to one value or one token on every row."
> E: gates/gate-18_launchers_explosives_heavy.md L230: "| Field | ST | OR | KY | MT | VW | RW | RF |"
> E: gates/gate-10_item_database.md L240: "A cell holds a value or one token, never both, and never a comment."

My parser read Gate 10's schema at the commit: 28 B2 core fields, 17 B3 gear fields and 11 WPN `ext` keys.
- C's field map (L230 to L262) gives each of the 56 a source in all seven class columns, with no gap.
- All 67 D rows have their 17 cells. None is empty, and none holds both a value and a token.
- PENDING sits only in fields other gates own: `maker` and the counter rows' `store` (G23), `web_markup` (G92), and harm in `combat_stats` (G27).
- Notes in brackets inside price cells follow the convention Gates 14 to 17 passed with.

Three reference cells of the key rows are incomplete (M-3). They are filled, so K1 holds.

### Criterion (2)
Met: yes
> E: 01_roadmap.md L161: "Rocket and grenade launchers, recoilless rifles, mortars, flamethrowers, mines, grenades, demolition charges (including the GDD's pink-soap putty)"
> E: gates/gate-18_launchers_explosives_heavy.md L114: "Types with no row, named for Gate 28's gap check (Gate 14 a1 M-11)."
> E: gates/gate-18_launchers_explosives_heavy.md L26: "Faction gimmicks, such as 2 Fast 2 Familia's harpooning of 18-wheelers"

Every item of the deliverable has rows:
- rocket and grenade launchers, recoilless rifles, mortars and flamethrowers;
- mines, grenades, and demolition charges with the pink soap putty (0076);
- harpoon guns (HG: the two spearguns 0081 and 0082, the deck cannon 0083, and the keys 0084 and 0085);
- mounts (MT, 0101 to 0105) and vehicle weapons (VW, 0111 to 0114);
- the Death Race's rig weapons (RW, 0121 to 0127) and rack fills (RF, 0131 to 0134).

Each of Gate 17's mounted guns has its mount (L89 to L95). The Tomorrow-Man's hardpoints are cross-referenced to Gate 68 (L24), and faction gimmicks to Gate 21 (L26). The list of types with no row (L114 to L124) names each type and its owner. It misses one GDD vehicle harpoon, the Welcher hit-squads' (M-5). That is a small gap for Gate 28's check, not a missing family.

### Criterion (3)
Met: yes
> E: 01_roadmap.md L60: "(K3) stat values sit inside the Gate 6 model's ranges and the catalogue shows a meaningful choice at each price band"
> E: gates/gate-18_launchers_explosives_heavy.md L403: "The script grouped rows by use and compared every unordered pair inside each group, both ways, 366 pairs in all"
> E: gates/gate-18_launchers_explosives_heavy.md L373: "no Gate 18 price lies inside a graded band"
> E: gates/gate-06_stats_kit_rating.md L385: "Keys (C.14) | No points; required for one boss"

My own scripts, run on the rows at the commit, found:
- **Bands and tiers.** The 66 priced rows sit in their stated bands: S0 1, S1 15, S2 9, S3 12, S4 10, H1 6, H2 3, H3 8, K2 2 and K3 1. Their tiers follow price (Gate 10 B3). Every row is G0, and no price lies in a graded band.
- **Prices.** No two rows share a price. No price equals any of the 259 priced rows of Gates 13 to 17; my parser also finds 259.
- **Dominance.** I grouped the rows by use and compared each pair both ways. The groups were on-foot launchers 210 pairs, the one tube 0, thrown 55, placed 55, keys 3, mounts 10, vehicle 6, rig 21 and fills 6, so 366 pairs in all. No row is matched or beaten on every stat by a row that costs the same or less.
- **Durability.** Inside each sub-family, no dearer row has a higher `max_loss_per_repair`. ED-376's three moves clear a1 M-2.
- **Keys.** They carry no points, as Gate 6 G says.
- **B's spans and E's claims.** B's per-family spans match the rows. Every "only", "cheapest", "fastest" and "longest" claim in E3 is true. So is each of E4's named wins over other gates' rows.

There is a real choice in each band: E3 gives each cheaper row a fixed fact the dearer one lacks.

### Criterion (4)
Met: yes
> E: gates/gate-18_launchers_explosives_heavy.md L616: "Every name is a kind, a period and a kind, or a generic term (stick grenade, satchel charge, limpet mine, recoilless rifle, depth-charge mortar)."
> E: gates/gate-18_launchers_explosives_heavy.md L245: "The Quarry Lodge (working, SB-073; Gate 17 ED-348; owner Gate 47, ED-378; on Gate 3's screen list)"
> E: gates/gate-03_originality_bible.md L313: "Ricochet Bombs, Remote C4"

I read every name in D:
- Each is a kind, a period and a kind, or a generic term. None has a maker, a model code or a nickname.
- Section 8's branded racks take XO-13's wording; for example, the Homing Hellfires are the "Guided missile pod" (0123). Gate 3 cleared "Ricochet Bombs" and "Remote C4" as generic.
- The GDD's own names, "pink soap demolition putty" and "Lab Coat liquid-nitrogen cannon", are kept under XS-01.
- "The Quarry Lodge" stays a working name on Gate 3's screen list (ED-378).

The art briefs describe a type and a period. I believe no name is a real trademark.

### Criterion (5)
Met: yes
> E: 01_roadmap.md L162: "K1 to K4. (5) Ordnance prices match Section 8's"
> E: gates/gate-18_launchers_explosives_heavy.md L643: "RW and RF rows are Counter only at Slag Bros Armoury"
> E: gates/gate-18_launchers_explosives_heavy.md L650: "Rig weapons are $415k to $860k, inside J8's war-rig parts at tier 3 to 5 ($400k to $5M a part)."
> E: gates/gate-04_economy_model.md L205: "The Death Race buy-in and the war-rig build (J8) | $1M plus the rig"

Each rack that Section 8 names has a priced row (L635 to L641), and the rule "every missile rack costs physical safe cash" is kept:
- RW and RF rows are sold at the counter only.
- Fills are paid in full before the event and racked at the rig's base (ED-361).
- All money is physical (XC-01).

My own sums for the Gate 4 side:
- **Fills.** 4 × $3,650 = $14.6k. The rocket, bomb and charge fills come to about $430, about $1,110 and $1,025 a round. Fills are 1.29% to 3.65% of J8's $400k floor, and $5.15k to $14.6k sits inside F088's $5k to $100k a load.
- **Full loads.** A two-pod load is $10.3k to $29.2k, which is 1.03% to 2.92% of A09's $1M.
- **Rig weapons.** They run from $415k to $860k, inside J8's $400k to $5M a part.
- **Rounds and heads.** On-foot rounds are under F089's $500. The harpoon heads are 2% of F003 and F004 ($8k and $30k), inside F088.
- **Nitrogen.** The charge is not sold (ED-375), so it has no price to check. $8k is its cargo value for Gate 92.

### C0 (a)
Met: yes
> E: gates/gate-18_launchers_explosives_heavy.md L618: "B's depth paragraph, with numbers, doors and named rows"
> E: gates/gate-18_launchers_explosives_heavy.md L194: "The Quarry Lodge sells each harpoon or nitrogen key only against a Sign of its one boss kind (SB-073; ED-374)."

B gives each family what the Phase 2 rule asks for: its handling model, the skill it rewards, its place in the economy and its era. Its depth paragraph names a rule, a number, a door or a row at each layer: minute one, hour ten, hour fifty, customization, stakes, money, links and Era 1. Version 2's hour fifty adds the Sign rule and the tanker haul with its puncture risk.

### C0 (b)
Met: no
> E: gates/gate-18_launchers_explosives_heavy.md L96: "Its boats are this gate's to list (Gate 17 ED-371): any roster boat that takes 0102, Classic Runabout or bigger (Gate 7 D2)."
> E: gates/gate-17_shotguns_mgs_snipers.md L159: "Fires only from the bow of a small boat, on its own bow fitting (part of this row)."
> E: gates/gate-07_player_in_era2.md L364: "Boats: Yacht / Sportfisher, Yacht / Superyacht"
> E: gates/gate-18_launchers_explosives_heavy.md L619: "No contradiction found with Gates 1 to 17"

R-1. The Record (L619) finds no contradiction with Gates 1 to 17, but L96 contradicts passed Gate 17's 0061, and the conflict register has no entry for it. The rest holds:
- ED-374 follows SB-073 and Gate 17's ED-367.
- ED-375 follows MI-053, MI-050 and ED-060.
- The DOC-04 rows and the GDD's named items are used as written.

### C0 (c)
Met: yes
> E: gates/gate-18_launchers_explosives_heavy.md L620: "XG rows on every row. The keys, rig rows, rotary pod and putty carry `era_1` Nothing"
> E: gates/gate-08_era_line.md L316: "The bonus horrors (Glass-Eyes, the Crater Sappers, the Trillionaire Wolfman, the Scrapyard Blob) | Nothing"
> E: gates/gate-18_launchers_explosives_heavy.md L238: "XG-042; XG-092; XG-087"

Every row has `xg_rows`, `doc04_row` and its era cells, and the era cells match Gate 8:
- the safari and the Lodge are Found (XG-042);
- the Death Race is Found (XG-063);
- the keys, the rig rows, the rotary pod and the putty are Nothing in Era 1.

The key rows leave out two DOC-04 rows and two XG rows that the gate's own text points to (M-3). The bosses behind them are Nothing or Rumour in Era 1, and the keys are already Nothing, so no era cell changes.

### C0 (d)
Met: yes
> E: gates/gate-04_economy_model.md L343: "Weapons, rocks to anti-materiel and heavy | $0 to $5M"
> E: gates/gate-18_launchers_explosives_heavy.md L398: "no Gate 18 price equals any of the 259 priced rows of Gates 13 to 17 (Gate 17 at version 2)."
> E: gates/gate-18_launchers_explosives_heavy.md L580: "Prices are checked against all 268 priced rows of Gates 13 to 17 (E2)."

Every price sits inside F080 and on the shared ladders:
- ED-302's street ladder, ED-360's heavy ladder and ED-362's key bands.
- The key band tops ($199,999 and $749,999) are the ones ED-381 now gives Gate 17's ED-367, so the two key catalogues agree.
- Heads are 2% of their bracket (Gate 6 G). Fills and rounds fit F088 and F089.

L580 still says 268 rows where E and the Record say 259 (M-4). No price depends on it.

### C0 (e)
Met: yes
> E: gates/gate-18_launchers_explosives_heavy.md L616: "There is no maker, model code or nickname"
> E: gates/gate-18_launchers_explosives_heavy.md L538: "Gate 47 owns the Quarry Lodge: its steward, its three doors, the Sign rules (ED-374's one-kind rule binds them) and the membership."

As K4. The one name with an echo, the Lodge, is on Gate 3's screen list with its owner named (ED-378).

### C0 (f)
Met: yes
> E: gates/gate-18_launchers_explosives_heavy.md L602: "ED-379 states that no hit of any row, of any damage class, harms a minor or a Troop 66 scout."
> E: gates/gate-18_launchers_explosives_heavy.md L100: "Not offered (R-8; XG-036, XG-122; ED-350)."

R-8 holds:
- No row describes harm to a minor, and ED-379 covers every damage class.
- No Troop 66 row is offered, and 0077 keeps its lock for minors.
- The items R-8 rules out are listed under "Not offered".

### C0 (g)
Met: yes
> E: working/ideas_session2.md L117: "They are sold only at the Quarry Lodge, a hunters' club with three rotating doors around the bay, never on the map."
> E: gates/gate-18_launchers_explosives_heavy.md L483: "each is a finishing hit on one boss kind only and is sold only against that kind's Sign"
> E: gates/gate-18_launchers_explosives_heavy.md L494: "the charge is never sold at the Lodge, and Gate 48 writes the haul (ED-375; 0091; B; E5)"
> E: gates/gate-18_launchers_explosives_heavy.md L492: "Rows 0033 (heavy mortar), 0022 (tripod recoilless), 0105 (pedestal) and 0104 (disappearing turret)."

Each idea for this gate is carried with its critics' Fix lines:
- **SB-073** is carried per kind, so a1 R-1 is fixed.
- **SB-001** family 11 is carried.
- **MI-133** is carried in four rows.
- **MI-171** is sent on, under the Gate 2 addendum, with critic C's Fix: Rachel rules on the bomb.
- **MI-053 and MI-050** are carried, so a1 R-2 is fixed.

SB-063, SB-064 and SB-075 are considered, and SB-074 waits on XQ-65. 0091's `idea_refs` leaves out the two map ideas that F says it carries (M-3).

### C0 (h)
Met: yes
> E: gates/gate-18_launchers_explosives_heavy.md L625: "XQ-82 to XQ-84 are working assumptions, not decided."
> E: gates/gate-18_launchers_explosives_heavy.md L549: "its charge (MI-050's nitrogen and MI-053's haul, ED-375, which the map thread would then rule on too)"
> E: gates/gate-03_originality_bible.md L195: "the magnet cannon is superconducting and runs on liquid nitrogen, so its charge still comes only from MI-050's tank farm and the cryogenic tanker haul stands"

Everything that waits on Rachel or another thread is marked as waiting:
- XQ-82 to XQ-84 in CROSS_THREAD_QUESTIONS.md match H.
- XO-31 is open.
- SB-074 is pending.
- The Lodge's names wait for Gate 3.
- ED-377 is a working reading for Gate 26.

XQ-83's fallback says what XO-31 would change, but it gets the charge wrong (M-1).

### C0 (i)
Met: no
> E: gates/gate-18_launchers_explosives_heavy.md L626: "Gate 17 read at version 2 (in its last review), with its ED-367 to ED-372"
> E: 04_decisions_log.md L417: "ED-367's K2 and K3 band tops read $199,999 and $749,999, as Gate 18 ED-362"
> E: gates/gate-17_shotguns_mgs_snipers.md L159: "Which boats take it is Gate 18's (its A list: no mount row; ED-371)."

Gate 17's row 0061 does not stand under L96 (R-1). Gate 17 gave this gate the list of boats, not the right to widen "a small boat". Every other passed gate stands; see the section below. Gate 17 passed in this same commit (ED-381), so L36, L365 and L626 are out of date (M-4).

### C0 (j)
Met: n/a
> E: gates/gate-18_launchers_explosives_heavy.md L627: "No competition added. Section 8's cash-rationed racks are kept as the Death Race's tension"
> E: 00_program.md L34: "Mechanics and feel may echo the games, films and events Rachel has named"

Neither part of (j) applies here:
- Gate 18 adds no competition.
- The Death Race's broadcast moments belong to Gate 66.
- The one reference Rachel named near this gate, the Death Race's car-combat feel, is also Gate 66's to deliver (roadmap entry 66).

### C0 (k)
Met: yes
> E: gates/gate-18_launchers_explosives_heavy.md L628: "Troop 66: XQ-11's working assumption held (ED-365; A)"

The troop appears only under XQ-11's working assumption (ED-365; A), and no hit of any row harms a scout (ED-379).

### C0 (l)
Met: yes
> E: gates/gate-18_launchers_explosives_heavy.md L629: "Placed explosives disarm by themselves (ED-365), so there is no clean-up loop."

There is no chore:
- Reloads, set-up and fuel swaps are timed inputs inside a fight.
- Repair is a store or bay visit.
- Placed charges disarm by themselves.
- Rack fills are a purchase that the Death Race's cash rationing pays off.

### Required corrections
**R-1 (C0 b, C0 i; new in version 2; touches Gate 17 0061 and ED-371, Gate 7 D2, Gates 27 and 28).** A's mount list ends at L96 with "any roster boat that takes 0102, Classic Runabout or bigger (Gate 7 D2)".
> E: gates/gate-18_launchers_explosives_heavy.md L96: "any roster boat that takes 0102, Classic Runabout or bigger (Gate 7 D2)"
> E: gates/gate-17_shotguns_mgs_snipers.md L159: "The shot pushes the boat back 2 m"

**What the sentence covers.** In Gate 7 D2 (L360 to L365) that is every boat class with a long-gun rack: the Classic Runabout, Go-Fast / Offshore, Patrol / Military, the Submersible, the Yacht / Sportfisher, the Yacht / Superyacht and the Workboat. Only the Personal Watercraft is left out.

**What the passed gate says.** Gate 17's row 0061 (L159) says the punt gun "Fires only from the bow of a small boat" and "The shot pushes the boat back 2 m". Its ED-371 gives Gate 18 the list of boats, not the rule. A superyacht, a workboat and a submersible are not small boats, and no single shot pushes them back 2 m.

**Where it came from.** Version 1 had only the first sentence of the bullet (archive L93), so the fault came in with version 2. The conflict register has no entry for it.

**The test.** Program step 5 sorts anything that contradicts a passed gate as Required, and XD-06's test gives the same answer. Gate 18 owns this list (ED-371), so the gates that fit or fire guns on boats take it from here:
- Gate 27's combat model, which owns 0061's `more` stats (PENDING:G27) and would model the push;
- Gate 28's merged mount check;
- any later gate that fits weapons to boats.

Left as it is, they would fit the punt gun to boat classes a passed gate rules out.

A fix must show one of these:
- **Small boats only.** L96 names the Gate 7 D2 classes that take the punt gun, each a small boat in Gate 17's sense: the Classic Runabout at least, and Go-Fast / Offshore if the author reads it as small. It says the larger classes do not take it.
- **Larger boats, logged.** If larger boats are wanted, a logged decision gives the reason, and a conflict-register entry is made against Gate 17 0061's "small boat", so the passed rule does not change silently.

Either way, 0102's own boat classes stay as they are for the guns it carries. The fix touches only the punt gun's list.

### Minor findings
**M-1 (C0 h; XQ-83's fallback and 0091's note misstate XO-31).** If Rachel takes XO-31's magnet cannon, two places say the charge would change:
- 0091's note (L339) says its "charge source" would change.
- XQ-83 (L549, and CROSS_THREAD_QUESTIONS.md L50) lists "its charge (MI-050's nitrogen and MI-053's haul ...)" among what would change.
> E: gates/gate-18_launchers_explosives_heavy.md L339: "its damage class, B's freeze line, its charge source and its art all change (XQ-83)"

ED-060 (Gate 3 XO-31, L195) proposes the opposite for the charge: the magnet cannon "runs on liquid nitrogen, so its charge still comes only from MI-050's tank farm and the cryogenic tanker haul stands". XO-31 changes the kill, from cold to the magnet pulse. That changes `damage_class`, B's freeze-to-shatter line, MI-053's loot, the art and the name. The wrong wording came from a1 M-10.

Fix: drop the charge from both lists, and say that under XO-31 the charge and the haul stand (ED-060). This is Minor because XQ-83 is still open, and Gate 48 builds the Slurry from ED-060 and Rachel's ruling.

**M-2 (a1 R-1's point list; E3 and XQ-83).** a1 R-1 (a)'s first point lists E3 and XQ-83 among the places that must say both halves: one kind, and sold only against that kind's Sign.
> E: gates/gate-18_launchers_explosives_heavy.md L439: "Each is the only gun that finishes its one boss kind, the kind whose `key_kit` lists it (ED-374)"

E3's key row (L439) and XQ-83 (L549; CROSS_THREAD_QUESTIONS.md L50) carry only the one-kind half. The Sign half is stated in:
- B (L166, L167) and C (L220);
- the three key notes and hour fifty (L194);
- F (L483), ED-362's version 2 note (L529) and ED-374.

So no later gate builds differently. Add the clause to E3 and XQ-83.

**M-3 (C0 c, g; the key rows' reference cells).** C's KY column gives all three keys the same reference cells: `xg_rows` "XG-042; XG-092; XG-087" (L238), `idea_refs` "SB-073; SB-001; SB-003; SB-004" (L239) and `doc04_row` 100 (L243). Two rows need more:
- **0091.** F (L494) says it carries MI-053 and MI-050, but its `idea_refs` does not name them. It is also the kill for the Slurry, the GDD's Scrapyard Blob, yet its `doc04_row` and `xg_rows` leave out row 105 and XG-047 (the bonus horrors, owner Gate 48).
- **0085.** It is the Megalodon's key, but its cells leave out DOC-04 row 36 and XG-013 (Era 1 Rumour, owner Gate 49).

Fix: add these references with a per-row clause, as other columns of C already do (for example "0076 XG-040"). No era cell changes.

**M-4 (C0 d, i; records out of date at the reviewed commit).**
> E: gates/gate-18_launchers_explosives_heavy.md L365: "Gate 28 reruns the merged check when Gate 17 passes."

- L580 says the prices were checked against "all 268 priced rows" of Gates 13 to 17. E (L365, L398) and the Record (L615) say 259, which is also what my parser counts.
- L36 and L626 say Gate 17 is at version 2 "in its last review", and L365 says Gate 28 reruns the merged check "when Gate 17 passes". Gate 17 passed in this same commit (ED-381; reviews/gate-17/findings_a2.md).

Fix: update the count and the three status lines.

**M-5 (K2; a GDD vehicle harpoon with no row and no owner).** In the GDD's "Permanent Pink-Slip Stakes & Welcher Blacklist" (PDF p18, through pdftotext), a welcher has "4-car harpoon hit-squads" sent "to drag your car to the Iron Cradle crusher". That is a car-mounted harpoon, a vehicle weapon of the kind this gate files, and Gate 62 (pink slips and the Welcher Blacklist) will need it. No row covers it:
- The list of types with no row (L114 to L124) does not name it.
- A's Gate 21 line (L26) covers faction gimmicks only.

Fix: name it with an owner, either a Gate 18 VW or HG row or Gate 62, so Gate 28's gap check sees it.

### Optional
- **O-1 (ED-374's bands).** ED-374 prices further keys in K2 or K3 only. If Gate 48 gives a Tier I kind a harpoon or cold key, it has no band. One clause could take Gate 17's K1 band (ED-367).
- **O-2 (Codex).** SB-001's +5% for completing family 11 now needs every key for every kind, including any rows 0086 to 0100 written later. This is the same point as Gate 17 a2 O-1; Gate 28 could rule keys in or out of completion.
- **O-3 (key resale).** The KY `resale` cell, "Store-new 70%; Fence ladder" (L250), lets a key leave its buyer. If a fence restocks it, a hunter could get a key without the Sign (as Gate 17 a2 O-5). Gate 23 or Gate 28 could make keys never resold, or bound to their buyer.
- **O-4 (XC-10, for Gates 26 and 48).** The register's working reading has the Lodge selling finished silver loads made from "that same silver". Reading it so that the silver still comes only through MI-052's run keeps passed Gate 11's Wolfman line, "the hunt is the supply chain" (L197). This is not Gate 18's to decide; I note it because this commit added XC-10.

### Earlier passed gates still stand
- **Gates 1 and 2:** MI-133 lands here through Gate 1 E, and MI-171 through the Gate 2 addendum. Both are used as written.
- **Gate 3:** the names pass, XO-13's wording is used, and the Lodge is on the screen list. XO-31 stays open, apart from M-1's wording.
- **Gate 4:** used as written: F001 to F005, F070, F080, F088, F089, J8, A09, I1's resale rates and I4's boss returns.
- **Gate 5:** T5's ranks are the doors (ED-364). I checked each row's `era_2` door against its rank.
- **Gate 6:** G's bands, keys with no points, the 2% consumable rule and the `max_loss_per_repair` order all hold.
- **Gate 7:** D1's carry places and D2's classes are used as written. D2 itself stands; R-1 is about how L96 reads it.
- **Gate 8:** B3's store openings and the XG-042 and XG-063 doors are used as written. The era cells hold (M-3 is about references only).
- **Gate 10:** the schema, the token rule, tier by price, `key_kit` (ED-213) and E1 to E4 all stand.
- **Gate 11:** the Lodge is found by rumour. A10's Wolfman supply chain stands; XC-10 is an open entry and changes no rule (O-4).
- **Gate 12:** this commit only changes XG-092's status to Gate 17 passed.
- **Gates 14, 15 and 16:** the street ladder, the heavy ladder, the durability readings (ED-323, ED-342) and `modes` all stand.
- **Gate 17:** it stands except for 0061's small boat (R-1). ED-374 is its ED-367 rule. ED-381's band tops match ED-362, and its pass note and XQ-81's refresh change no rule.

The commit's other edits change no passed gate's rule. I checked the decisions log (ED-374 to ED-381), the findings ledger (XF-657 closed, XF-663 added), CROSS_THREAD_QUESTIONS.md (XQ-81, XQ-83, XQ-84), the conflict register (XC-10), the audit log, the program's progress row, Gate 17's pass note and the roadmap's next free IDs.

### What I read
I read only the reviewed commit, through git show or copies extracted to /tmp. For these files the working tree matches it; I confirmed the gate file byte for byte. I edited and committed nothing, and used no memory.

In the program's folder:
- `reviews/gate-18/brief_a2.md`;
- the gate in full (683 lines), and the version 1 archive (diffed);
- `reviews/gate-18/findings_a1.md` and `working/fix_brief_g18_v2.md`;
- `04_decisions_log.md`: ED-060, ED-213, ED-302, ED-307, and ED-345 to ED-381;
- `CROSS_THREAD_QUESTIONS.md`, `working/conflict_register.md`, `02_findings_ledger.md` and `03_audit_log.md`;
- `00_program.md`: R-1 to R-10, section 3 and section 7;
- `01_roadmap.md` at the commit: C0, K1 to K4, and entries 18, 47 to 50, 62 and 66;
- the gates: Gate 1 E, the Gate 2 addendum, Gate 3 (A2, XO-13, XO-31 and the cleared list), Gate 4 (A, F, I and J8), Gate 5 T5, Gate 6 (C.6, D.2, D.7, E and G), Gate 7 D1 and D2, Gate 8 (B3 and C), Gate 10 (A1, A2, B1 to B4, C and E1 to E4), Gate 11 A10, Gate 12 C, and Gate 17 (rows, A, decisions and pass note);
- `reviews/gate-17/findings_a1.md` and `findings_a2.md`, and `tools/check_gates.py`;
- `working/ideas_session2.md` (SB-073), `working/sandbox_idea_ledger.md` (the SB-001 and SB-073 critics) and `working/session2_context.md` (GP-01 to GP-16).

Sources:
- `sources/gdd/appendix_d_era2_sandbox_content_v1.md` (SB-001);
- `sources/map/map_idea_ledger.md`: MI-050, MI-052, MI-053, MI-133 and MI-171;
- `sources/story/story_plan_doc/doc04_narrative_rules.md` 19.4: rows 6, 36, 51, 54, 78, 96, 100 to 105, 121, 122 and 136;
- the GDD PDF through pdftotext: Sections 5 to 8, 11 and Appendix C.14, and the Welcher Blacklist on p18.

My own `python3 -I` scripts ran outside the repository. They:
- parsed all 67 rows, the field map and B's spans;
- checked bands, tiers, graded bands and band edges;
- checked shared prices against the 259 priced rows of Gates 13 to 17;
- compared the 366 dominance pairs and checked `max_loss_per_repair` order;
- checked E5's sums;
- checked all 52 evidence quotes in this report against the commit, using check_gates.py's own window rule. All were found.

The tool-call count includes 52 calls made before a context compaction in this session, carried across by my own tally.

Verdict: REVISE
R-1: A L96 lets the punt gun ride every boat class from the Classic Runabout up (including Patrol / Military, the Submersible, both Yachts and the Workboat), against passed Gate 17 0061's "Fires only from the bow of a small boat"; list small classes only, or log the change with a conflict-register entry.
M-1: 0091's note (L339) and XQ-83 (L549; CROSS_THREAD_QUESTIONS.md L50) say XO-31's magnet cannon changes the charge and the haul, but ED-060 (Gate 3 XO-31) keeps both; only the kill, the freeze line, MI-053's loot, the art and the name change.
M-2: E3's key row (L439) and XQ-83 say "one kind" but not "sold only against that kind's Sign", two of the places a1 R-1 (a) named.
M-3: The KY reference cells miss MI-053 and MI-050 in 0091's idea_refs, row 105 and XG-047 for 0091, and row 36 and XG-013 for 0085.
M-4: L580 says 268 priced rows (259 elsewhere); L36, L365 and L626 still treat Gate 17 as unpassed, though it passed in this commit (ED-381).
M-5: The GDD's Welcher "4-car harpoon hit-squads" (p18) need a car-mounted harpoon that no row covers and A's no-row list does not name; give it an owner for Gate 28.
