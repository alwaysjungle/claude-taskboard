Reviewed commit: 0a7f19672c2b4a047feac43d0d2f50160882163f
Deliverable: gates/gate-18_launchers_explosives_heavy.md
Critic: general-purpose subagent, Opus 5.5, max effort, launched 2026-12-10T12:48Z
Started: 2026-12-10T12:48Z
Finished: 2026-12-10T13:22Z
Tool calls: 133
Verdict: PASS

**a2's R-1 is fixed.** I checked version 3 against each point of a2's "A fix must show" list:
- **Small boats only (the option taken).** L96 lists the Classic Runabout class only, "the one small boat in Gate 17's sense", and quotes both of Gate 17 0061's lines. It names every larger class with a long-gun rack as not taking the punt gun: Go-Fast / Offshore, Patrol / Military, the Submersible, both Yachts and the Workboat. It also says the Personal Watercraft has no long-gun rack. Together that covers every boat class in Gate 7 D2 (L359 to L365). a2 left Go-Fast / Offshore to the author; reading it as not small is the stricter choice.
- **Larger boats, logged.** This option was not taken, so no conflict-register entry is needed. ED-392 (decisions log L428) still records the change.
- **0102 unchanged; the fix touches only the punt gun's list.** I diffed version 3 against the version 2 archive. It changes L1, L36, L96, L339, L365, L439, L549, L580 and L626, and adds the "Version 3 changes" section. 0102 (L341) is unchanged, and no other row's fields change except 0091's note (a2 M-1). Gate 17's 0061 (L159) and ED-371 (log L407) stand as written.

**a1's R-1 and R-2 still hold.**
- **R-1 (keys per boss kind).** Each key is a finishing hit on one boss kind and is sold only against that kind's Sign. The gate says so in each place a1 named: 0084 and 0085 (L337, L338), 0091 (L339), B (L166, L167), E3 (L439), ED-374 (L534), XQ-83 (L549) and F (L483). ED-362's amendment note (L529) points to ED-374.
- **R-2 (the nitrogen charge is hauled, never sold).** This holds in ED-375 (L535), 0091 (L339), B (L167), the depth paragraph (L194), E5 (L473) and F (L486). The cannon stays a Lodge key and the harpoon heads stay Lodge-only. The $8k figure is now the charge's cargo value for Gate 92, and Gate 48 writes the haul.

**a2's minors.** M-1, M-2 and M-4 are fixed as the "Version 3 changes" table (L683 to L694) says; I checked each fix at its line. M-3 (the KY reference cells), M-5 (the Welcher car harpoon) and a2's O-1 to O-4 went to the backlog as XF-665 (findings ledger L671) under ED-392, and they stay open. I do not raise them again, except where Gate 21 now bears on M-5 (my M-1).

**Fresh review.** I reran my own scripts over all 67 rows at the commit and checked each claim at its source, not against the gate's self-check. The checks covered:
- every Gate 10 field for every row, through C's field map;
- bands, tiers and Gate 6's ranges;
- shared prices, inside the gate, against Gates 13 to 17, and against Gates 19 to 22;
- all 366 dominance pairs and the durability order;
- B's spans, E3's claims, E4's pairs and E5's sums;
- store ranks, carry places, mounts and era cells, against Gates 5, 7 and 8;
- the ideas, the DOC-04 rows, the GDD (through pdftotext) and roster v3.

All of these hold. There is no Required finding. There are four Minor findings, and none of them changes what a later gate builds:
- M-1 and M-2 come from Gate 21, which passed after version 3.
- M-3 is a GDD clause that XQ-82 leaves out.
- M-4 is a roster v3 aircraft weapon missing from A's list.

### Criterion (1)
Met: yes
> E: gates/gate-18_launchers_explosives_heavy.md L228: "A script expanded all 67 rows through this map. Every one of Gate 10's 45 B2 and B3 fields and 11 ext keys resolves to one value or one token on every row."
> E: gates/gate-10_item_database.md L240: "A cell holds a value or one token, never both, and never a comment."
> E: 01_roadmap.md L60: "(K1) every row has every field of the Gate 10 schema"

K1 asks that every row has every Gate 10 field. I checked it with my own parser:
- D has 67 rows of 17 cells each, and no cell is empty.
- Gate 10 has 28 B2 fields, 17 B3 fields and 11 WPN ext keys. C's field map (L230 to L262) resolves all 56 for each of the seven classes (ST, OR, KY, MT, VW, RW, RF), and names its row exceptions by serial (for example `maker` NONE for 0060 and 0076).
- No cell holds both a value and a token. PENDING appears only in fields another gate owns:
  - `maker` and the counter `store` (Gate 23);
  - `web_markup` for 0081 and 0082 (Gate 92);
  - `more=PENDING:G27` inside `combat_stats` (Gate 27's harm).
- The class counts match L401 (OR 23, ST 21, RW 7, MT 5, VW 4, RF 4, KY 3), and the family counts match L400.
- Every row's tier matches its price under Gate 10 B3.

### Criterion (2)
Met: yes
> E: 01_roadmap.md L161: "Rocket and grenade launchers, recoilless rifles, mortars, flamethrowers, mines, grenades, demolition charges (including the GDD's pink-soap putty), harpoon guns (Section 6)"
> E: gates/gate-18_launchers_explosives_heavy.md L13: "There are 67 rows, serials 0001 to 0134 with gaps by sub-family (A1 allows gaps to group a line)."
> E: gates/gate-18_launchers_explosives_heavy.md L114: "Types with no row, named for Gate 28's gap check (Gate 14 a1 M-11)."
> E: gates/gate-10_item_database.md L75: "Mounted weapons are Gate 18's and Gate 21's WPN rows"

K2 asks for complete coverage against the gate's own list and the roadmap entry. I read all 67 names and notes. Every item in the deliverable has rows:
- **Rocket launchers (0001 to 0005):** the 1940s tube, the folding single-use tube, the reloadable RPG pattern, the guided anti-armour launcher and the surplus anti-aircraft launcher.
- **Grenade launchers (0011 to 0015):** break-open, underbarrel, six-shot revolving, automatic on a tripod, and pump.
- **Recoilless rifles (0021 to 0023) and mortars (0031 to 0033):** the mortars run from the hand-held commando mortar to the heavy mortar on a carriage.
- **Flamethrowers (0041 to 0043):** two backpacks and a four-tube incendiary rocket launcher.
- **Grenades (0051 to 0060):** fragmentation, stick, offensive, incendiary, smoke, stun, irritant, adhesive and the bottle firebomb.
- **Mines (0061 to 0065):** pressure, directional, anti-vehicle, bounding and limpet.
- **Demolition charges (0071 to 0077),** with the GDD's pink soap putty (0076).
- **Harpoon guns (0081 to 0085):** two spearguns, the whaling deck cannon and two explosive-head keys, plus the Lab Coat cannon (0091).
- **Mounted and vehicle weapons:** five mounts (0101 to 0105), four vehicle weapons (0111 to 0114), the Death Race's seven rig weapons (0121 to 0127) and four rack fills (0131 to 0134).
  - Gate 66's hardpoints and racks and the mech's hardpoint table (Gate 68) are cross-referenced (L11, L23, L499), as the entry asks.
  - Gate 17's mounted guns are each fitted to named mounts (L89 to L98), and every mount's `applies_to` agrees.
- **The GDD's named items** are all here:
  - Section 8: the guided missiles (0123, XO-13's wording for "Homing Hellfires"), unguided rockets (0124), Ricochet Bombs (0125), Remote C4 (0126), shotgun broadsides (0127) and cupolas (0122);
  - Section 4: the twin hood guns (0121);
  - the putty (0076), and Section 6's Lab Coat cannon (0091) and explosive harpoons (0084, 0085).

A's no-row list (L114 to L124) names the rest, each with an owner: the rifle grenade, the drum launcher, the wire-guided launcher, the bangalore, sea mines, the trailer anti-aircraft gun, roster v3's aircraft weapons, field guns and rocket artillery, the torpedo and the pipe bomb.

No family is missing. Three notable types still lack a single owner on record, and Gate 28's gap check can close each one:
- the vehicle-fired harpoon (M-1);
- the base kinds of the grounded Cradle Carnage specials (M-2);
- one roster v3 aircraft weapon (M-4).

### Criterion (3)
Met: yes
> E: gates/gate-18_launchers_explosives_heavy.md L403: "The script grouped rows by use and compared every unordered pair inside each group, both ways, 366 pairs in all"
> E: gates/gate-18_launchers_explosives_heavy.md L398: "No two Gate 18 rows share a price, and no Gate 18 price equals any of the 259 priced rows of Gates 13 to 17 (Gate 17 at version 2)."
> E: gates/gate-06_stats_kit_rating.md L379: "1 to 5 points; better durability only at a higher price"
> E: 01_roadmap.md L60: "no item strictly better than another at the same price"

K3 asks for values inside Gate 6's ranges and a meaningful choice at each price band. My own checks:
- **Bands.** Every row sits in its band: S0 1 (the free putty), S1 15, S2 9, S3 12, S4 10, H1 6, H2 3, H3 8, K2 2 and K3 1. Every row is G0 with its tier set by its price, and no price lies in a graded band or on a band edge.
- **Shared prices.** No price is shared inside the gate. None equals any of the 259 priced rows of Gates 13 to 17 (13: 70, 14: 50, 15: 48, 16: 46, 17: 45). None equals any of the 138 priced rows of Gates 19 to 22 either.
- **Ranges.**
  - `max_loss_per_repair` runs 1 to 4, inside Gate 6 G's 1 to 5.
  - Wear is 1% per fight (29 rows); 2% per event (7, Gate 6 D.2's rig rate); 0.5% per hunt (3, D.7's rifle rate); 1% per raid (1); or NONE (27: the single-use, thrown and placed rows and the fills).
  - The harpoon heads, at 2% of F003 and F004, follow G's consumable rule.
- **Choice.** I grouped rows by use as the gate does and compared all 366 unordered pairs both ways (ST 210, thrown 55, placed 55, KY 3, MT 10, VW 6, RW 21, RF 6). No row is strictly better than another. A dearer reusable row is never less sturdy inside a sub-family, except across HG's key line, which ED-376 allows (O-1).
- **B, E3 and E4.** B's per-family spans match the rows. Each E3 "wins at" claim I tested is true by the numbers:
  - Stun only on 0057, Silent only on 0081, the one Low-noise charge 0075, the one Massive grenade 0059 and the one Penetrator mine 0063;
  - the widest blast, 25 m (0062), and the longest range, 7,000 m (0033);
  - the quickest reload, 2.0 s (0031), and the fastest on-foot ready, 0.5 s (0082);
  - the longest rig-weapon range, 700 m (0122).
  E4's cross-catalogue pairs are true too: Gate 14's BOW.0071 ($3.8k), 0072 ($1.6k), 0073 ($9.5k) and 0083 ($4.5k), and Gate 17's punt gun 0061 ($4.75k).

### Criterion (4)
Met: yes
> E: gates/gate-18_launchers_explosives_heavy.md L616: "Every name is a kind, a period and a kind, or a generic term (stick grenade, satchel charge, limpet mine, recoilless rifle, depth-charge mortar)."
> E: gates/gate-03_originality_bible.md L313: "Ricochet Bombs, Remote C4"
> E: gates/gate-03_originality_bible.md L177: "**guided missiles** and **missile salvos**"

K4 asks that every name passes Gate 3. I read all 67 names and their art briefs:
- Each name is a kind, a period pattern or a generic term. There is no maker, model code or nickname.
- The GDD's own names are kept under XS-01: the pink soap putty, part of the Fight Club callback that Gate 3 A4 records as Rachel's own call (L71), and the Lab Coat cannon.
- Gate 3 uses:
  - F clears Ricochet Bombs and Remote C4 as generic (L313).
  - XO-13 gives the guided-missile wording for Homing Hellfires (L177).
  - Slag Bros Armoury is a cleared store (L271).
- ED-378 takes a single product's signature look out of six art briefs.
- The Quarry Lodge is marked as a working name on Gate 3's screen list (ED-378), not presented as cleared.

I flag no name as a real trademark, model name or franchise term.

### Criterion (5)
Met: yes
> E: 01_roadmap.md L162: "K1 to K4. (5) Ordnance prices match Section 8's"
> E: gates/gate-18_launchers_explosives_heavy.md L528: "Every rig weapon and every rack fill has a cash price and is sold Counter at Slag Bros Armoury."
> E: gates/gate-18_launchers_explosives_heavy.md L650: "Rig weapons are $415k to $860k, inside J8's war-rig parts at tier 3 to 5 ($400k to $5M a part)."
> E: gates/gate-04_economy_model.md L530: "Tier 3 to tier 5 gear prices ($400k to $5M a part)"
> E: gates/gate-04_economy_model.md L351: "Prototype batteries and exotic ammo | $5k to $100k | per load"

**Section 8.** ED-361 (L528) makes every rig weapon and every fill a cash item, sold Counter at Slag Bros Armoury:
- Fills are paid in full, in physical cash, before the event, with no credit.
- The only refill during an event is Gate 66's crane crates.
- Unspent fills stay racked, and are lost with the rig if it is cubed without hull cover (F070).
Each RF row says "Paid in physical cash before the event (ED-361)" (L356 to L359), and F quotes Section 8's sentence (L508).

**Gate 4.**
- The rig weapons, at $415k to $860k, sit inside J8's tier 3 ($400k to $5M a part).
- The fills, at $5.15k to $14.6k, sit inside F088 ($5k to $100k a load), with F080 as the class line.
- A09 sets the $1M buy-in.

**E5's sums**, which I redid:
- a missile costs $3,650 (four for $14.6k);
- a fill is 1.29% to 3.65% of J8's $400k floor;
- a two-pod load runs $10.3k to $29.2k, which is 1.03% to 2.92% of A09's $1M;
- the dearest pair of different fills is $23.5k.

Uncle Slag's free refills go to Rachel as XQ-82, with "every rack" kept paid. M-3 adds a GDD clause that the question leaves out.

### C0 (a)
Met: yes
> E: gates/gate-18_launchers_explosives_heavy.md L183: "Pick up a $95 grenade or a $2.35k folding rocket tube and it works with no tuition"
> E: 00_program.md L32: "Every activity and system spec states, in this order: (a) minute one"

B's depth paragraph (L182 to L211) gives every R-4 layer a rule, a number or a named row:
- **Minute one:** a $95 grenade or the $2.35k tube.
- **Hour ten:** 6 m of back-blast, a dud at 5 m, a mortar onto an unseen roof, 8 s to hold a door, and the Known and Regular doors.
- **Hour fifty:** the Friend of the House rows, MI-133's schematics, keys against a Sign, and two RW pods on a rig.
- **Customization:** Bench parts, finishes, and Gate 66's welds.
- **Stakes:** failures below 30%, back-blast, a cooked grenade, a forgotten mine, and fills lost with a cubed rig.
- **Money** (L204), **links** (L205) and **Era 1** (L206 to L211).

B's handling table (L156 to L171) gives each family its input, timing, range, noise, skill rewarded, economy place and era, as the Phase 2 rule asks (L617).

I checked the paragraph's prices against D ($95, $2.35k, fills of $5.15k to $14.6k, keys of $182k to $715k), and its hour-ten numbers against B (the 6 m back-blast cone, the 12 m arming distance, the 8 s burning pools).

### C0 (b)
Met: yes
> E: gates/gate-18_launchers_explosives_heavy.md L96: "the Classic Runabout class only (Gate 7 D2), the one small boat in Gate 17's sense"
> E: gates/gate-17_shotguns_mgs_snipers.md L159: "Fires only from the bow of a small boat, on its own bow fitting (part of this row)."
> E: gates/gate-18_launchers_explosives_heavy.md L535: "The charge for 0091 comes only from MI-050's tank farm, through MI-053's cryogenic tanker haul"

I found no contradiction with story canon, Rachel's rulings, the map program or a passed gate:
- a2's R-1 is fixed (above).
- The DOC-04 19.4 rows are used as their verdicts say:
  - rows 6, 78 and 136 are Not used, and only kinds are carried;
  - the Death Race and its rigs, rows 51, 54 and 121, are parked, and the RW rows carry them.
- The map's MI-050 and MI-053 haul is the charge's only source (ED-375). MI-133 lands as schematics (ED-366), and MI-171's casing becomes a trophy, pending Rachel's veto.
- Section 8's "every rack" is kept, and Uncle Slag's refills go to Rachel (XQ-82; see M-3 for the GDD clause it leaves out).

Gates 21 and 22 bear on a few of this gate's lines (M-1, M-2, and the Gate 22 note under "Earlier passed gates still stand"). Both were written after version 3, so these are clashes for Gate 28 to settle, not contradictions this gate made.

### C0 (c)
Met: yes
> E: gates/gate-18_launchers_explosives_heavy.md L620: "XG rows on every row. The keys, rig rows, rotary pod and putty carry"
> E: gates/gate-18_launchers_explosives_heavy.md L209: "The rig weapons and fills are the Death Race's (XG-063: Era 1 Nothing)."
> E: gates/gate-08_era_line.md L332: "The Death Race and Cradle Carnage | Nothing (the Fortuna Galleria is World, MI-012) | Nothing | Found | 66"

- **XG rows and eras.** Every row carries `xg_rows` and its era cells. I checked each against Gate 8's XG rows (XG-013, 021, 024, 040, 042, 047, 063, 064, 087 and 092).
  - The keys, the RW and RF rows, the rotary pod (0112) and the putty carry `era_1` Nothing.
  - The rest are grounded hardware below the Era 1 line, which the story uses under XG-092.
- **DOC-04 rows.** Every `doc04_row` cell agrees with 19.4: rows 6, 36, 51, 54, 78, 96, 100, 105, 121, 122 and 136.
- **Still open.** The KY reference cells for 0091 and 0085 are incomplete (a2 M-3, now XF-665). That is a reference gap; the era cells are right.

### C0 (d)
Met: yes
> E: gates/gate-04_economy_model.md L343: "Weapons, rocks to anti-materiel and heavy | $0 to $5M | each (C.6 gear tiers)"
> E: gates/gate-18_launchers_explosives_heavy.md L204: "Rack fills are $5.15k to $14.6k an event. Keys are $182k to $715k."
> E: gates/gate-18_launchers_explosives_heavy.md L580: "Prices are checked against all 259 priced rows of Gates 13 to 17 (E2)."

I checked the prices against Gate 4 and Gate 6 G myself:
- **Gate 4.** F001 to F005 ($25k, $100k, $400k, $1.5M, $5M), F070, F080 ($0 to $5M), F088 ($5k to $100k a load), F089, A09 and J8 are used as written.
- **Gate 6 G.** Maximum loss per repair stays inside 1 to 5. Keys carry no points. The heads are consumables at 2% of their tier ($8k of F003, $30k of F004).
- **Gate 17.** Its ED-346 heavy ladder and ED-347 key points agree with Gate 18's H and K bands (K2 $180,000 to $199,999; K3 $675,000 to $749,999).
- **Sums.** E5's sums and the depth paragraph's prices add up (Criterion 5; C0 a).
- **One price per item (R-10).** Each item has one price everywhere. D, E5 and ED-361 agree on the fills.

### C0 (e)
Met: yes
> E: gates/gate-18_launchers_explosives_heavy.md L616: "There is no maker, model code or nickname"
> E: gates/gate-03_originality_bible.md L271: "Slag Bros Armoury, Strike Lab, The Poacher's Butcher Shop | C.10 | Stores | Cleared"

As Criterion (4): every new name passes Gate 3, and I believe none is a real trademark, model name, catchphrase or franchise look. ED-378's art-brief changes remove six single-product looks (for example 0003's cone-nosed warhead and 0013's spring-wound drum). The Quarry Lodge is marked working until Gate 3 clears or replaces it.

### C0 (f)
Met: yes
> E: 00_program.md L40: "No harm to minors anywhere, and nothing on Stein Island shows or implies it."
> E: gates/gate-18_launchers_explosives_heavy.md L602: "ED-379 states that no hit of any row, of any damage class, harms a minor or a Troop 66 scout."
> E: gates/gate-18_launchers_explosives_heavy.md L100: "Not offered (R-8; XG-036, XG-122; ED-350)."

R-8 holds:
- **Minors and scouts.** No hit of any row, of any damage class, harms a minor or a scout (ED-379), and a minor aboard blocks 0077.
- **Troop 66.** The troop's table-turrets, loader and badges have no row. No row looks like them, and nothing can be taken from, won from or traded with the troop (L100 to L103).
- **Era 1.** Nothing above the Era 1 line appears in Era 1 (C0 c).
- **Other limits.** I found no Stein Island, no Gill Bates and no group satire anywhere in the gate.

### C0 (g)
Met: yes
> E: gates/gate-18_launchers_explosives_heavy.md L624: "F: SB-001, SB-073 (one kind per key, ED-374), MI-133 and MI-171 carried with every Fix line"
> E: working/sandbox_idea_ledger.md L97: "The Quarry Lodge | Gates 17, 18, 19, 26; Gate 11 links."
> E: sources/map/map_idea_ledger.md L2244: "Gates 8, 32, 34, 35, 36 and 77. Sandbox Gates 18 and 24."

Every idea that lands here is carried or reasoned:
- **SB-073 (adopted)** is carried as one kind per key (ED-374), with both critic Fix lines:
  - critic B's (ledger L474): the key guns are priced (the K2 and K3 bands) and the loads are pegged to the boss's tier (heads at $8k and $30k a hunt);
  - critic C's (ledger L475): silver shot stays Lodge-only, which F L486 passes to Gate 26, with the harpoon heads read the same way.
- **SB-001's family 11** is carried, with its Codex at L148.
- **Map ideas.**
  - Gate 1 E lands MI-133 here (Gate 1 L501), and MI-133's own "Where it lands" names sandbox Gate 18 (map ledger L2244). Its critics are all Yes with no Fix, and ED-366 carries it.
  - The Gate 2 addendum lands MI-171 (Gate 2 L406), carried as a trophy.
  - MI-050 and MI-053 are carried as the haul (ED-375).
- **Considered.** SB-063, SB-064 and SB-075 are considered with reasons, and SB-074 is marked pending.

### C0 (h)
Met: yes
> E: gates/gate-18_launchers_explosives_heavy.md L625: "XQ-82 to XQ-84 are working assumptions, not decided."
> E: CROSS_THREAD_QUESTIONS.md L51: "Should placed explosives persist past ED-365's disarm rule?"

Nothing that waits on Rachel or another thread is shown as decided:
- XQ-82 to XQ-84 are open with working assumptions, and they match CROSS_THREAD_QUESTIONS.md (L49 to L51).
- ED-361's sealed-missile clause is a working reading (ED-377).
- XO-31 is open (XQ-83), and SB-074 is pending.
- The Lodge's name waits for Gate 3, and MI-171's casing waits on Rachel's veto (MD-13).

### C0 (i)
Met: yes
> E: 04_decisions_log.md L428: "Version 3 fixes a2's R-1: the punt gun (Gate 17 0061) rides the Classic Runabout class only"
> E: gates/gate-07_player_in_era2.md L360: "Boats: Classic Runabout | $10M / 100 kg | 2 | One"
> E: gates/gate-18_launchers_explosives_heavy.md L626: "Gates 4, 6, 7, 8, 10, 12, 14, 15 and 16 read at their current versions."

Every passed gate this one touches still stands (see "Earlier passed gates still stand"). Version 3's one rule change, the punt gun's boats, is logged (ED-392) and agrees with Gate 7 D2 and Gate 17 0061. The DOC-04 rows are marked pending (R-9).

### C0 (j)
Met: n/a
> E: gates/gate-18_launchers_explosives_heavy.md L627: "No competition added. Section 8's cash-rationed racks are kept as the Death Race's tension"
> E: 01_roadmap.md L422: "every faction rig of Section 8, with the car-combat feel Rachel named"

Neither part of (j) applies:
- This gate adds no competition.
- The one reference Rachel named near it, the car-combat feel of the death matches, is Gate 66's to deliver (roadmap 66), and Gate 66 also writes the Death Race's broadcast moments.

### C0 (k)
Met: yes
> E: gates/gate-18_launchers_explosives_heavy.md L628: "Troop 66: XQ-11's working assumption held (ED-365; A)"
> E: gates/gate-18_launchers_explosives_heavy.md L602: "A scout is knocked down, gets up unhurt, and the troop marks the player (ED-011; D-60)."

The troop appears only as something no row harms (ED-379) and nothing is offered to or taken from (L100 to L103). That follows XQ-11's working assumption.

### C0 (l)
Met: yes
> E: gates/gate-18_launchers_explosives_heavy.md L629: "No chore. Reloads, set-up and fuel swaps are timed inputs inside a fight."
> E: 01_roadmap.md L46: "Any preparation loop (garage work, restoration, base fit-outs, handloading) states the strategy or payoff that earns it."

There is no chore:
- Placed explosives disarm by themselves, and nothing waits longer than an hour (ED-365, ED-379).
- Repair is a store or bay visit.
- The rack fill is the one preparation step, and its strategy is stated (L171: "Deciding before the event what the safe can pay for").
- The putty's find rate stops players farming one spot (ED-380; Appendix C L575).

### Required corrections
None.

### Minor findings
**M-1 (K2; a2 M-5 and XF-665, now crossed by Gate 21). The vehicle-fired harpoon has two owners on record, and a passed gate gives it a row that fires only from a boat.**
> E: gates/gate-18_launchers_explosives_heavy.md L336: "Fires only from a boat's bow (sold with its post)"
> E: gates/gate-21_faction_scifi.md L543: "a Gate 61 rule using WPN.EXP.0083's kind."
> E: gates/gate-18_launchers_explosives_heavy.md L694: "car harpoon (owner Gate 62 or a Gate 18 VW row)"

**What the gates say.**
- Gate 21 passed after version 3. It gives 2 Fast 2 Familia's harpooning of moving trucks to WPN.BOW.0037 and WPN.EXP.0083 (L87, L529). It gives the welcher's "4-car harpoon hit-squads" to a Gate 61 rule using 0083's kind (L543).
- 0083 is a whaling cannon that fires only from a boat's bow, sold with its post (L336).
- Gate 18's backlog line names Gate 62 or a Gate 18 VW row as the owner (L694; XF-665).
- Roster v3's DOM-17 can also mount a "harpoon winch" at the chop shop.

**The test.** Whichever street-racing gate writes the hit-squads (61 or 62) builds them either way. What is missing is one kind and one owner on record, so this is Minor.

**Fix, for Gate 28 or the next version.** Choose one of these:
- a VW car harpoon in the free serials 0115 to 0120;
- a clause in 0083 that a faction loadout fires its kind from a vehicle under Gate 61's rule.

Then set XF-665's owner to match Gate 21.

**M-2 (K2; L26 is out of date against Gate 21). No Gate 18 RW kind exists for the grounded Cradle Carnage specials that Gate 21 sends here.**
> E: gates/gate-18_launchers_explosives_heavy.md L26: "the Copper Tweakers' transformer harpoons (XG-115)"
> E: gates/gate-21_faction_scifi.md L91: "the Open Division's mortars) are Gate 66's specials on Gate 18's RW kinds."
> E: gates/gate-10_item_database.md L75: "Mounted weapons are Gate 18's and Gate 21's WPN rows"

**What the gates say.**
- L26 sends the Copper Tweakers' transformer harpoons to Gate 21.
- Gate 21 lists the grounded Cradle Carnage specials, transformer harpoons included, among its "kinds with no row anywhere". It calls them "Gate 66's specials on Gate 18's RW kinds" (L91, L546).
- That routing agrees with roadmap 66, which gives Gate 66 "every faction rig of Section 8".
- Gate 18's seven RW kinds (L86) include no harpoon, EMP harpoon, autocannon, mortar or buzzsaw. The nearest kinds, VW 0111 and 0112 and MO 0031 to 0033, are not rig weapons.
- Gate 10's RIG row takes mounted weapons only from Gates 18 and 21.

**The test.** Gate 66 builds these specials whatever this gate says, and Gate 21 has already named them for Gate 28's gap check. Who rows the base kinds is a record, so this is Minor.

**Fix.**
- L26 follows Gate 21's routing.
- A's no-row list names these kinds with one owner: Gate 18's free RW serials 0128 to 0130, or Gate 66's tricks on the existing RW kinds.

**M-3 (C0 b, C0 h). XQ-82 leaves out a GDD clause that supports another reading.**
> E: gates/gate-18_launchers_explosives_heavy.md L548: "Open-world, on-foot ordnance only: AMO.EXP rounds and this gate's OR rows, restocked free at the arms counter."
> E: gates/gate-18_launchers_explosives_heavy.md L242: "The Death Race's door (XG-063): used only in Death Race and Cradle Carnage events"

**What the sources say.**
- XQ-82 sets Uncle Slag's "permanent free military ordnance refills" against Section 8's "every rack". Its working answer is on-foot ordnance only.
- The GDD's Death Race paragraph in Section 4 (PDF p5, through pdftotext) says the welded vehicles, "twin hood .50 cals" included, are "all drivable in the open world outside races".
- The RW `use_door` (L242) limits rig weapons to events. F's Section 4 line (L511) cites the same paragraph without this clause.
- The clause supports a second reading that keeps both GDD lines true: rig racks refill free in the open world, and racks inside Cradle Carnage stay paid.

**The test.** The working answer stands until Rachel rules, and the rows are parked with the Death Race (DOC-04 rows 51, 54 and 121), so this is Minor.

**Fix.**
- XQ-82, here and in CROSS_THREAD_QUESTIONS.md, quotes the p5 clause and offers the second reading.
- L242's event-only door is marked as a working reading for Gate 66, which owns the rigs and Uncle Slag's contract (roadmap 66).
- If Rachel takes the second reading, the only change is the RW `use_door` cell.

**M-4 (K2). One roster v3 aircraft weapon is missing from A's list.**
> E: gates/gate-18_launchers_explosives_heavy.md L121: "AIR-13's stub-wing rocket pods and AIR-21's side-door howitzer"
> E: gates/gate-08_era_line.md L295: "Found: a Citizen Strike killstreak | 71; 21"

**What the sources say.**
- Roster v3's AIR-16 (the Little-Bird 6, "Era 1 benches, Era 2 guns") says: "Era 2 unlocks the minigun pods of the BlackStone Chopper Gunner."
- A's list of roster v3 aircraft weapons (L121) names AIR-13, AIR-21 and AIR-19, but not these pods.
- The Chopper Gunner is XG-027, a Citizen Strike killstreak owned by Gates 71 and 21 (Gate 8 L295; Gate 21 L30 passes it to Gate 71). So the pods may not be Gate 18's at all.

**The test.** This is a small omission in a list made for Gate 28, so it is Minor.

**Fix.** One clause in L121 names the pods and their owner: Gate 71's killstreak, Gate 17's electric rotary on a pod mount, or a VW row in 0115 to 0120.

### Optional
- **O-1 (ED-376; HG durability).** In the same sub-family, 0083 ($16.1k, maximum loss per repair 1) is sturdier than the dearer key 0084 ($188k, 2). ED-376 checks keys only against keys (L399), so this is allowed. Gate 28 could confirm the reading against Gate 6 G's "better durability only at a higher price" (L379).
- **O-2 (ED-379 in a shared world).** A timer the player sets runs to its end wherever the player is. The gate does not say what happens if a visitor sets 0065's dial (up to 60 in-game minutes) in a host's world and then leaves. Gates 9 and 89 could add that case to XQ-84.
- **O-3 (who fits aircraft weapons).** L121 has Gate 65 fit the aircraft weapons to their airframes. But roadmap 65 is body, livery, interior and sound (SB-029, SB-030), and roadmap 63 installs parts, aircraft parts (Wingman Aviation) included. Gate 28 could confirm which gate fits them.
- **O-4 (a record outside the gate).** `gates/cross_system_table.md` XL-072 (L82) still reads "Owed: Gates 17 to 18, 26 (not yet written)". Once this gate passes, the row can show the keys of Gates 17 and 18 as written and Gate 26's as owed.

### Earlier passed gates still stand
- **Gates 1 and 2.** Gate 1 E lands MI-133 here (L501), and the Gate 2 addendum lands MI-171 (L406). Both are used as written.
- **Gate 3.** Every name passes. XO-13's wording, F's clearances, the cleared store names and A4's callback are used as written. The Quarry Lodge stays a working name (ED-378).
- **Gate 4.** F001 to F005, F070, F080, F088, F089, A09 and J8 are used as written.
- **Gate 5.** T5's ranks are the store doors (ED-364), and I checked every row's `era_2` against them.
- **Gate 6.** All of these hold:
  - D.2 (rig weapons wear 2% per event);
  - D.7 (0.5% per hunt);
  - E (failures below 30%);
  - G (maximum loss per repair 1 to 5 with the durability order; keys with no points; consumables at 2%).
- **Gate 7.** D1's carry places and D2's boat classes and racks are used as written. B3 and C5 are not contradicted.
- **Gate 8.** B3's store openings and the XG rows' era cells are used as written.
- **Gate 9.** A2 and A3 stand. XQ-84's working assumption uses Gate 9's own words: invaders, not guests.
- **Gate 10.** The schema, the token rule, tier by price, `key_kit` (ED-213), the RIG row and A1's serial gaps all stand.
- **Gate 11.** A7's no-marker rule (L159) holds. No arc, impact point or blast ring is drawn (L150), and guided rows give a tone, never a marker.
- **Gate 12.** C's XG rows are cited as the register has them, including XG-036, XG-063, XG-092 and XG-115.
- **Gates 14, 15 and 16.** The street and heavy ladders and the durability readings (ED-323, ED-342) stand, and E4's Gate 14 pairs are true.
- **Gate 17 (passed at version 2).**
  - 0061 stands, now with the small-boat list it asks for (a2 R-1).
  - ED-353's mounts and ED-371's boat and towing use are applied.
  - ED-374 is its ED-367 rule.
  - ED-347's key points agree with Gate 18's K2 and K3 bands.
- **Gate 13** is parked, not passed. Its ED-316 same-price reading is not needed here, because no Gate 18 price is shared.

**Later gates, written after version 3 (clashes noted, not judged).**
- **Gate 19 (passed).** No clash. Its sponge and baton rounds are AMO.EXP for Gate 18's launchers.
- **Gate 20 (passed).** No clash. Its ED-398 maps MI-132's flame projector and bomb lance to the nearest rows, 0041 and 0083.
- **Gate 21 (passed).** Two clashes: M-1 (0083 used from a vehicle) and M-2 (the grounded specials sent to "Gate 18's RW kinds"). Otherwise it agrees with Gate 18. Its ED-411 reads Gate 18's ED-361 as covering only Gate 18's own RW rows, and it keeps 0091 as the Slurry's key.
- **Gate 22 (version 2, in review at this commit).** Its L76 files MI-154's shoulder bomb-lance gun as an EXP kind with no row, named for Gate 28. Gate 18's no-row list (L114 to L124) predates it, so Gate 28 needs to give that kind an owner.
- **Gate 23 (version 1).** It gives Gate 18's rows their makers (for example Tallis & Bramwell for 0083 to 0085, 0104 and 0105, at its L108). It reads the rank doors as the maker's counter (L149). That fills the `maker` PENDING:G23 cells and keeps the NONE cells. XC-11 (conflict register L15) leaves every `cash` cell as Any cash.

### What I read
I read only the reviewed commit, through `git show` and a `git archive` copy of `projects/fortuna-bay` in /tmp:
- Gate 18's file at the commit matches the working tree.
- The working tree differs from the commit in `00_program.md`, `01_roadmap.md`, `04_decisions_log.md` and Gate 12, so for those I used the commit's copies.
- I edited and committed nothing, and used no memory.
- I did not open `working/held_reviews/` or `/mnt/project-files/`.

In the program's folder:
- **The review and its history:**
  - `reviews/gate-18/brief_a3.md` (working tree; it is not at the commit);
  - Gate 18 in full (694 lines), and the version 2 archive, which I diffed;
  - `reviews/gate-18/findings_a1.md` and `findings_a2.md`, and the end of `reviews/gate-17/findings_a2.md`.
- **Program records:**
  - `00_program.md`: R-4, R-5, R-8, R-10, section 3's step 5, and section 7's weapon lines (L191, L192);
  - `01_roadmap.md`: C0, K1 to K4, the Phase 2 preamble, and entries 18, 28, 47 to 49, 61 to 66 and 71;
  - `02_findings_ledger.md` (XF-665) and `04_decisions_log.md` (ED-011, ED-060, ED-213, ED-302, ED-346 to ED-348, ED-350, ED-353, ED-367, ED-370, ED-371, ED-392 and ED-411);
  - `CROSS_THREAD_QUESTIONS.md` (XQ-82 to XQ-84), `working/conflict_register.md` (XC-10 to XC-13), `gates/cross_system_table.md` (XL-072) and `tools/check_gates.py`.
- **Passed gates:**
  - Gate 1 (E; L166); Gate 2 (the addendum); Gate 3 (A4, XO-13, F, the store names); Gate 4 (F001 to F005, F070, F080, F088, F089, A09, J8); Gate 5 (T5);
  - Gate 6 (D.2, D.7, E, G); Gate 7 (B3, C5, D1, D2); Gate 8 (B3, C); Gate 9 (A2, A3); Gate 10 (A, B2 to B4, C, E, the RIG row); Gate 11 (A7); Gate 12 (C).
- **Other catalogues:**
  - every priced row of Gates 13 to 17, through my price script;
  - Gate 17's 0061 and 0081 to 0093 with its ED-367 to ED-372, and Gate 14's BOW.0071 to 0073 and 0083;
  - Gates 19 to 23, for their prices and for every line that names Gate 18 or its rows.
- **Ideas:** `working/sandbox_idea_ledger.md` (SB-001, SB-063, SB-064, SB-073 and SB-075, with votes and critic lines) and `working/ideas_session2.md` (SB-073).

In `projects/fortuna-bay/sources/`:
- the GDD PDF, through pdftotext. I read Sections 4 to 8 and 11, Uncle Slag's contract, the Welcher hit-squads and the arena killstreaks;
- `gdd/appendix_d_era2_sandbox_content_v1.md` (SB-001, family 11) and `gdd/appendix_c_rough_concepts_v2_12.md` (C.13 L575, C.14 L647);
- `map/map_idea_ledger.md`: MI-133 and its critics, and every row that names sandbox Gate 18;
- `story/story_plan_doc/doc04_narrative_rules.md`: 19.4 rows 6, 36, 51, 54, 78, 96, 100, 105, 121, 122 and 136;
- `vehicles/fortuna_bay_vehicle_roster_v3.xlsx`: every row that names a gun, cannon, harpoon, rocket or mount.

Verdict: PASS
No R-n.
M-1: Gate 21 (passed after v3) gives truck harpooning and the welcher's hit-squads to 0083's kind, but 0083 fires only from a boat's bow (L336), and XF-665 names Gate 62 or a Gate 18 VW row as owner; record one vehicle-harpoon kind and one owner.
M-2: L26 sends the transformer harpoons to Gate 21, while Gate 21 L91 and L546 send the grounded Cradle Carnage specials to "Gate 18's RW kinds", and no RW harpoon, autocannon, mortar or buzzsaw kind exists; follow Gate 21's routing and name those kinds with an owner in A's no-row list.
M-3: XQ-82 and the RW door (L242) leave out GDD p5's "all drivable in the open world outside races"; quote it in XQ-82 with the reading that open-world rig racks refill free while Cradle Carnage racks stay paid, and mark L242 a working reading for Gate 66.
M-4: A's aircraft-weapon list (L121) leaves out roster v3 AIR-16's Era 2 minigun pods (XG-027's Chopper Gunner, Gates 71 and 21); name them with an owner.
