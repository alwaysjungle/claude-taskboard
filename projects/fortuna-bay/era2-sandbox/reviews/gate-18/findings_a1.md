Reviewed commit: 604af7f9e3e7f94d924e34930e8a63ca15d63aa3
Deliverable: gates/gate-18_launchers_explosives_heavy.md
Critic: general-purpose subagent, Opus 5.5, max effort, launched 2026-12-10T06:04Z
Started: 2026-12-10T06:04Z
Finished: 2026-12-10T06:44Z
Tool calls: 128
Verdict: REVISE

Two Required findings hold the gate, and both are in the boss keys.

First, the keys are keyed to a boss tier, so one harpoon gun or nitrogen cannon finishes several boss kinds and can be bought with any one Sign. The adopted SB-073 keys each gun to one boss kind, and section F says SB-073 was carried. Gate 17 a1 found the same fault (its R-1), and this commit logs it as XF-657.

Second, ED-362 and F make the nitrogen cannon's charges Lodge-only. The adopted map ideas MI-053 and MI-050, which stay canon until Rachel rules (ED-060), say the charge comes only from MI-050's tank farm, by a cryogenic tanker haul. The gate's own B line and row 0091 repeat the tank-farm rule, so the gate contradicts both itself and the map.

Everything else passes. I re-checked the following with my own scripts, and they are sound:
- the schema;
- bands, tiers and shared prices;
- dominance;
- B's spans;
- E5's arithmetic;
- the store doors;
- the eras.

There are 12 Minor findings and 3 Optional ones. "Met" below means no Required finding against that item.

### Criterion (1)
Met: yes
> E: gates/gate-18_launchers_explosives_heavy.md L221: "A script expanded all 67 rows through this map."
> E: gates/gate-18_launchers_explosives_heavy.md L594: "PENDING appears only in fields other gates own"
K1 asks for every Gate 10 field on every row. I parsed all 67 rows of D: each has 17 cells, and none is empty. Through C's field map, all 28 B2 fields, 17 B3 fields and 11 WPN ext keys resolve to one value or one standalone token for each of the seven classes.

PENDING appears only where another gate owns the value:
- maker and the counter stores (G23);
- web_markup (G92);
- harm (G27).

Values use Gate 10's vocabularies:
- delivery: Hand, Base or NONE;
- sold_where;
- cash: Any cash, which Gate 10 L270 allows;
- repair: Store, Bay or Replace;
- rarity;
- tier by price, under B3.

The putty's price, "Not cash", follows Gate 10's own trophy sample. A few cells hold the wrong value under E4 or B3: RW and RF era_2, some doc04_row cells, and RW game. They leave no field empty, so they are Minor (M-4).

### Criterion (2)
Met: yes
> E: gates/gate-18_launchers_explosives_heavy.md L595: "A covers every item of the roadmap's deliverable"
> E: 01_roadmap.md L161: "Rocket and grenade launchers, recoilless rifles, mortars, flamethrowers, mines, grenades"
> E: gates/gate-18_launchers_explosives_heavy.md L111: "Types with no row, named for Gate 28's gap check"
> E: gates/gate-10_item_database.md L351: "mounted and vehicle weapons (18)"
Every item of entry 18 has rows, 67 in all:
- RL 5, GL 5, RC 3, MO 3, FL 3;
- GR 10, MN 5, and DC 7 (including the putty, 0076);
- HG 5 (including Section 6's explosive harpoons as keys) and NC 1;
- MT 5, VW 4, RW 7 and RF 4.

The totals by family, class and band all match E2. The Tomorrow-Man's hardpoints and the RIG slot parts are cross-referenced to Gates 68 and 66 (L23, L24). SB-001 family 11 is complete.

I checked each of Gate 17's mounted guns (0081, 0082, 0083, 0091, 0092 and 0093) against Gate 17's rows. Each has a mount, and the punt gun keeps its own fitting.

The GDD's named items are covered by kind. The clown's fear-toxin grenades are not a gap, because ED-049 dropped them.

Gate 10 C gives this gate the vehicle weapons, yet roster v3's armed Era 2 aircraft and a few notable types are neither rowed nor named for Gate 28. This is Minor (M-3), following Gate 14 a1 M-11: Gate 28 runs the full gap check, and the free serials 0115 to 0120 take new rows without changing the structure.

### Criterion (3)
Met: yes
> E: gates/gate-18_launchers_explosives_heavy.md L389: "Every row's price sits in its band, and every tier matches its price."
> E: gates/gate-18_launchers_explosives_heavy.md L405: "No row is equal or better on every compared key than a row at the same or a higher price."
> E: gates/gate-18_launchers_explosives_heavy.md L415: "so a cheaper row may outlast a dearer one of another sub-family"
> E: gates/gate-06_stats_kit_rating.md L379: "1 to 5 points; better durability only at a higher price"
My own python -I scripts, run on the reviewed commit, confirm:
- Every price sits inside its stated band, and every tier matches B3's price rule.
- No price lies in a G1 to G5 band or on a band edge.
- No two Gate 18 rows share a price, and no Gate 18 price equals a priced row of Gates 13 to 17. My parser found 259 such rows, against the gate's 268; there is no clash either way.
- No pair is dominated inside the nine use groups (366 unordered pairs).
- B's spans match the rows.
- Wear sits inside Gate 6 E: 1% per fight, 0.5% per hunt for keys (D.7), and 2% per event for rig weapons (D.2).
- mlpr is 1 to 5 on every row.
- E3's "wins at" claims hold, apart from one wording slip (M-12).
- E4 names its cross-catalogue pairs for Gate 28, as Gate 17 E2 did.

The one pattern problem is durability against price inside three sub-families. In RL, FL and MT a cheaper row loses less per repair than a dearer one. L415 says this happens only across sub-families. The passed gates keep the order inside a family: Gate 15 by ED-323, and Gate 16 in practice. This is M-2, the same as Gate 17 a1 M-1.

### Criterion (4)
Met: yes
> E: gates/gate-18_launchers_explosives_heavy.md L597: "There is no maker, model code or nickname"
> E: gates/gate-03_originality_bible.md L271: "Slag Bros Armoury, Strike Lab, The Poacher's Butcher Shop"
Every row name is a kind, or a kind and a period:
- The GDD's two names are kept under XS-01.
- "Stinger", "Hellfire" and "C4" are avoided, and XO-13's wording is used.
- Ricochet bombs and remote charges are cleared as generic (Gate 3 L313).
- Slag Bros Armoury is on Gate 3's cleared list.

"The Quarry Lodge" is SB-073's working store value, taken from Gate 17 ED-348. Its echo of a 2022 game is Minor (M-11). Several art briefs draw one real product's signature look. Passed gates treated that as Minor, so it is M-11 too.

### Criterion (5)
Met: yes
> E: gates/gate-18_launchers_explosives_heavy.md L614: "must be bought upfront with physical cash from your safe"
> E: gates/gate-18_launchers_explosives_heavy.md L461: "Missiles $3,650 each (four for $14.6k)."
> E: gates/gate-04_economy_model.md L351: "Prototype batteries and exotic ammo | $5k to $100k | per load"
> E: gates/gate-18_launchers_explosives_heavy.md L465: "Under 2% of the Death Race buy-in (A09: $1M plus the rig)"
Every Section 8 rack has a priced fill:
- Hellfires: 0131.
- Ricochet Bombs: 0133.
- Remote C4: 0134.
- Unguided rockets: 0132.
- The DU belts are Gate 26's AMO.HVY, as its roadmap entry says.

Fills are sold Counter only at Slag Bros Armoury and paid in full, in physical cash, before the event, with no credit (ED-361; XC-01). The only refill during an event is Gate 66's crane crates.

I re-did the arithmetic: $3,650 x 4 = $14.6k. Twelve rockets for $5.15k is about $430 each, eight bombs for $8.9k about $1,110, and six charges for $6.15k is $1,025.

Against Gate 4:
- The rig weapons cost $415k to $860k, at J8's tier-3 floor.
- The fills fit F080, and also F088 ($5k to $100k a load).
- On-foot rounds are under F089.
- Key loads, $8k and $30k, are inside F088.
- A full load is about 2% of A09's $1M.

The GDD calls Uncle Slag's refills "massive open-world rewards". That supports XQ-82's working assumption that "every rack" stays paid, and the question is marked for Rachel.

Three loose ends are Minor (M-6): the fills are filed as WPN without a logged reason; ED-361 states Gate 26's reading as settled; and "under 2%" holds only for the example.

### C0 (a)
Met: yes
> E: gates/gate-18_launchers_explosives_heavy.md L176: "Pick up a $95 grenade or a $2.35k folding rocket tube and it works with no tuition"
> E: gates/gate-18_launchers_explosives_heavy.md L188: "A war rig carries two of the RW pods, with fills bought from the safe before every event"
The depth paragraph (L175 to L204) covers all eight layers with numbers, doors and named rows: minute one, hour ten, hour fifty, customization, stakes, money, links and Era 1.

B's table meets the Phase 2 rule. For each family it gives:
- a handling model;
- the skill it rewards;
- a wear tell;
- its economy;
- its era.

The gate writes two systems, the ordnance rule (ED-361) and the open-world rule (ED-365), and both have concrete numbers. How ED-365 interacts with the limpet's long dial and the ignition charge is M-8.

### C0 (b)
Met: no (R-2)
> E: sources/map/map_idea_ledger.md L949: "whose charge comes only from MI-050's tank farm in Sector 51"
> E: 04_decisions_log.md L84: "Gate 48 builds them as adopted until Rachel rules"
> E: gates/gate-18_launchers_explosives_heavy.md L518: "Loads (heads, charges) are AMO.EXP, Lodge-only, at 2% of the bracket's F00n per hunt"
> E: gates/gate-18_launchers_explosives_heavy.md L477: "Harpoon heads and nitrogen charges are Lodge-only too (ED-362)"
> E: gates/gate-18_launchers_explosives_heavy.md L332: "Its charge comes only from MI-050's tank farm (MI-053, map canon)"
> E: gates/gate-18_launchers_explosives_heavy.md L498: "GDD Section 7 (arsenal prep)"
**What the map canon says.**
- MI-053 (adopted, Yes Yes Yes) says the Slurry's kill needs a Lab Coat nitrogen cannon "whose charge comes only from MI-050's tank farm in Sector 51". It goes on: "That means a cryogenic tanker haul across the mountains and into the zero-cop Cradle while rival crews try to puncture it."
- MI-050 makes the tank farm "the city's only source of the cannon charge", and there the player "steals a nitrogen tanker".
- ED-060 records this as map canon that stands until Rachel rules, and Gate 48 builds it as adopted.

**What Gate 18 does.** It keeps the tank-farm rule on 0091, in B (L160) and in F (L485). But ED-362 and F (L477) also make nitrogen charges Lodge-only, at $8k a hunt. Two "only" sources cannot both hold. Lodge-only charges remove the haul, which is MI-053's mechanic, and no conflict-register entry or question records the departure.

The Lodge-only reading is Gate 18's own. SB-073 critic C's Fix makes only silver shot Lodge-only; Gate 18 extends it to nitrogen charges "on the same reading". If it stands, Gate 26 would write the charge row's source and store from ED-362, while Gate 48 builds the haul from MI-053. A later gate would build something different, so this is Required (R-2).

The rest of canon holds:
- Gate 6 D.7's "liquid nitrogen for the Slurry" is kept.
- XO-31's magnet cannon is left open (XQ-83).
- Gate 3 A4's Fight Club callback is kept.
- Troop 66's arsenal is never offered.
- Uncle Slag's refills are put to Rachel.

The wrong GDD and 19.4 references are Minor (M-5):
- "Section 7's arsenal prep" is GDD Section 11, step 7.
- The twin hood guns come from Section 4's Iron Cradle text, not Section 8.
- The hot-dog vendors are 19.4 row 6, which is Not used.

### C0 (c)
Met: yes
> E: gates/gate-18_launchers_explosives_heavy.md L601: "The keys, rig rows, rotary pod and putty carry"
> E: gates/gate-18_launchers_explosives_heavy.md L490: "0112 (the rotary pod) and 0113 (the depth-charge mortar, also a boat weapon) are rows"
> E: gates/gate-18_launchers_explosives_heavy.md L104: "This is the story's Era 1 world."
> E: sources/story/story_plan_doc/doc04_narrative_rules.md L732: "Not used: GDD storyline (ruling 7)"
Every row's era_1 copies Gate 8:
- XG-092 rows are the story's.
- XG-042's keys, XG-063's rig rows, XG-064's rotary pod and XG-040's putty are Nothing.

Nothing science-fictional or supernatural shows in Era 1: the keys and the rotary pod are Era 2 only.

The 19.4 slips are Minor (M-4, M-5):
- 0113 is the GDD mech table's depth-charge mortar, but its doc04_row is NONE and it lacks XG-064.
- The rig rows carry row 121 but not row 51, which holds the GDD's twin hood guns.
- L104 calls the hot-dog vendors the story's Era 1 world. 19.4 marks that text Not used: it is row 6, and row 78 is also Not used.

### C0 (d)
Met: yes
> E: gates/gate-18_launchers_explosives_heavy.md L366: "no Gate 18 price lies inside a graded band"
> E: gates/gate-18_launchers_explosives_heavy.md L464: "$8k a hunt (Tier II); $30k a hunt (Tier III)"
The numbers add up and match Gate 4 and the earlier gates:
- The totals agree: 67 rows by family, class, band and group, and 366 pairs.
- The band edges are consistent with Gates 14 and 17.
- The key bands sit under Gate 17's key points.
- Key loads are 2% of F003 and F004, as SB-073 critic B's Fix and Gate 6 G's consumable row ask.
- Fills are 1.3% to 3.7% of $400k.
- Resale is Gate 4 I1's: Store-new 70%, parts 40%.

The free putty has no find rate (M-9). Two wording slips are Minor: "under 2%" (M-6) and "ordered" pairs (M-12).

### C0 (e)
Met: yes
> E: gates/gate-18_launchers_explosives_heavy.md L569: "The Quarry Lodge is SB-073's working name (Gate 17 ED-348)."
> E: gates/gate-18_launchers_explosives_heavy.md L339: "Two seven-barrel cannons side by side in a riveted pod"
I do not believe any row name is a real trademark, model name or catchphrase. The looks are of generic military types, not franchise looks. Two things should still go to Gate 3's screen, as Gate 17 a1's M-6 and M-7 did (M-11 here):
- The KY rows' store value, "The Quarry Lodge", echoes a 2022 werewolf-hunting game.
- Some art briefs draw a single product's signature look, for example 0112's seven barrels and 0005's fold-out antenna frame with its grip-stock battery.

### C0 (f)
Met: yes
> E: gates/gate-18_launchers_explosives_heavy.md L521: "Under R-8 no blast, fire, gas or stun of any row harms a minor or a Troop 66 scout."
> E: gates/gate-18_launchers_explosives_heavy.md L584: "0077 cannot be fitted to or set off in a vehicle with a minor aboard."
R-8 holds:
- No row describes harm to a minor.
- Troop 66's arms have no row, and no row looks like them.
- A scout in a blast gets up unhurt (ED-011).
- The vehicle charge cannot be fitted to a car with a minor aboard.
- Nothing above the Era 1 line shows in Era 1.

ED-365 names only blast, fire, gas and stun, while B also lists Fragment, Penetrator, Cold, Line, Pierce, Shot and Irritant. R-8 binds those anyway as a program rule, so this is a wording fix (M-8).

### C0 (g)
Met: no (R-1)
> E: working/ideas_session2.md L117: "Reusable keys (the guns) are bought once per boss and work only on that boss"
> E: gates/gate-18_launchers_explosives_heavy.md L330: "a finishing hit on a Tier II boss whose"
> E: gates/gate-18_launchers_explosives_heavy.md L431: "Each is the only gun that finishes the bosses whose"
> E: gates/gate-18_launchers_explosives_heavy.md L531: "0084 serves Tier II water bosses"
> E: gates/gate-18_launchers_explosives_heavy.md L474: "Carried for the harpoon and nitrogen keys"
> E: gates/gate-06_stats_kit_rating.md L385: "No points; required for one boss"
> E: 02_findings_ledger.md L663: "Elephant-gun keys (0121 to 0123) are keyed to a boss tier"
**What SB-073 says.** The adopted idea lands in Gates 17, 18, 19 and 26. Reusable keys "are bought once per boss and work only on that boss's kind". The steward sells a boss's key only against that boss's Sign.

**What Gate 18 does instead.** It keys each gun to a tier:
- 0084 is a finishing hit on a Tier II boss whose key_kit lists the row. XQ-83 has it serve "Tier II water bosses".
- 0085 serves the Megalodon "and the Kraken if Gate 48 agrees".
- 0091 serves the Slurry and any Tier II boss whose key_kit lists it.
- ED-362 sells the keys "against a Sign" under ED-348, which means a Sign of any boss whose key_kit lists the row.

So one purchase, with any one Sign, finishes every boss kind on the list. F (L474) marks SB-073 as Carried and records no departure, so C0 (g)'s "or a recorded reason" is not met.

Gate 6 G reads the same way as SB-073: keys are "required for one boss", and its kit is boss-specific (L291). This commit logs the identical Gate 17 fault as Required (XF-657, L663), and this gate repeats it.

A later gate would build something different: Gate 48's key_kit lists, the number of KY rows, and what a Sign buys at the Lodge. So this is Required (R-1).

The other ideas are carried, or considered with reasons:
- SB-001 is carried, with the Codex and family 11's handling.
- SB-063, SB-064 and SB-075 are declined, and their critics' Fixes are honoured where they touch this gate.
- SB-074 is pending XQ-65.
- SB-073 critic B's Fix (prices, and loads by tier) is carried, and critic C's Fix is read.
- MI-133 is carried through schematics, with the MI-121 price route.
- MI-171 is sent to Gate 53 with critic C's Fix.

I checked Gate 1 E (L501), the Gate 2 addendum (L406) and every map idea's own "Where it lands" line. Only MI-133 and MI-171 land in sandbox Gate 18. C.14's "or won from smaller hunts" has no recorded reading (M-7).

### C0 (h)
Met: yes
> E: gates/gate-18_launchers_explosives_heavy.md L606: "XQ-82 to XQ-84 are working assumptions, not decided."
> E: gates/gate-18_launchers_explosives_heavy.md L517: "Gate 26 reads sealed guided missiles under F080"
> E: gates/gate-18_launchers_explosives_heavy.md L463: "noted as unresolved for Gate 26 and Gate 92"
These are all marked as waiting on Rachel or another thread:
- XQ-82 to XQ-84 (open in CROSS_THREAD_QUESTIONS, L49 to L51);
- MI-171's veto (MD-13);
- SB-074's wear tells (XQ-65);
- XO-31 (XQ-83);
- the Lodge's name, which waits for Gate 3.

Two items read as more settled than they are, both Minor:
- ED-361's last clause decides Gate 26's reading of the sealed missiles, while E5 calls it unresolved (M-6).
- XQ-83's fallback, "renamed and keeps its ID", understates what ED-060's magnet cannon would change (M-10).

### C0 (i)
Met: yes
> E: gates/gate-18_launchers_explosives_heavy.md L34: "does not exist: its hand-back was lost (ED-356)"
> E: reviews/gate-17/findings_a1.md L306: "Elephant-gun keys are keyed to a boss tier (one gun finishes several boss kinds"
The passed gates are read at their current versions. Gate 17 is marked as in revision, and the DOC-04 export is pending under R-9.

One record is out of date. L34, L552 and L607 say Gate 17's a1 findings file does not exist, but at the reviewed commit it does. It was committed in d4ad826, 38 seconds before this commit, and this commit logs it as XF-657 and XF-658. So its R-1 and its minors were not read, and R-1 recurs here. The stale record is Minor (M-1); the fault itself is R-1.

### C0 (j)
Met: n/a
> E: gates/gate-18_launchers_explosives_heavy.md L608: "No competition added. Section 8's cash-rationed racks are kept as the Death Race's tension"
The gate adds no competition and no activity with a reference Rachel named. The Death Race's car-combat feel and its broadcast moments are Gate 66's.

### C0 (k)
Met: yes
> E: gates/gate-18_launchers_explosives_heavy.md L521: "A scout in a blast is knocked down, gets up unhurt, and the troop marks the player"
> E: gates/gate-18_launchers_explosives_heavy.md L22: "None has a row in any catalogue, and none is ever offered"
Troop 66 appears only as arms that are never offered and as scouts a blast cannot hurt. Both follow ED-011, which is XQ-11's answer, and SB-075's critics' Fix.

### C0 (l)
Met: yes
> E: gates/gate-18_launchers_explosives_heavy.md L610: "Placed explosives disarm by themselves (ED-365), so there is no clean-up loop."
> E: gates/gate-18_launchers_explosives_heavy.md L164: "Deciding before the event what the safe can pay for"
There is no domestic busywork:
- Buying fills before an event earns its place through strategy: what the safe can pay for.
- Fitting a mount takes 10 to 60 minutes at a base or bay, and pays off in crew roles.
- Reloads and fuel swaps happen inside the fight.
- Repair is a visit to a store or bay.

### Required corrections
**R-1 (C0 g; touches Gate 6 G, Gate 48 and Gate 17's XF-657).** The harpoon keys and the nitrogen cannon are keyed to a boss tier. The adopted SB-073 keys each gun to one boss kind, bought once per boss against that boss's Sign. A fix must show (a) or (b). It should also use the same rule Gate 17 v2 adopts for XF-657, so that the two key catalogues agree.

(a) Keys per boss kind:
- The notes of 0084, 0085 and 0091, B's HG and NC lines, E3 L431, ED-362 and XQ-83 all say each key is a finishing hit only on the one boss kind whose key_kit lists it, and that the Lodge sells it only against that kind's Sign.
- Gate 48 lists each KY row on one kind: for example, 0091 on the Slurry and 0085 on the Megalodon.
- Each further kind gets its own KY row in the free serials (0086 to 0090, 0092 to 0100), priced in ED-362's bands. Examples are the Kraken and each Tier II water boss that needs a harpoon. Alternatively, ED-362 states that each purchase is bound to the kind on its Sign, so a second kind needs a second purchase.
- F L474 matches.

(b) A logged decision that replaces per-kind keying with per-tier keys:
- It gives the reason.
- It states which Sign buys a tier key, so that a hunter cannot buy the finishing hit for a kind not yet met, or it says why that is now intended.
- F L474 changes from Carried to a recorded departure, as C0 (g) allows.

**R-2 (C0 b; touches Gates 26 and 48).** ED-362 and F L477 make the nitrogen cannon's charges Lodge-only, at $8k a hunt. The adopted MI-053 and MI-050 make MI-050's tank farm the only source of the charge, by a cryogenic tanker haul, and ED-060 holds that as canon until Rachel rules. A fix must show (a) or (b).

(a) The haul is kept:
- ED-362, F L477, E5 L464, B L160 and 0091 agree that the charge comes only from MI-050's tank farm, through MI-053's haul. The player steals or hauls a tanker, and rival crews can puncture it. The charge is not sold at the Lodge.
- The cannon itself can stay a Lodge key bought against a Sign, and the harpoon heads can stay Lodge-only.
- If the $8k figure stays, the gate says what it now means (for example, the cargo value Gate 92 uses) and names the gate that writes the haul (Gate 48, per ED-060).

(b) The departure is routed:
- It goes to Rachel and the map thread as a question or conflict entry, the way ED-060 routes XO-31.
- The gate marks Lodge-only charges as pending, not decided.

### Minor findings
- **M-1 (C0 i; an out-of-date record).** L34, L552 and L607 say reviews/gate-17/findings_a1.md does not exist, and they take Gate 17 a1's minors "from the brief". At the reviewed commit the file exists (d4ad826), and this commit logs it as XF-657 and XF-658. Read it and update the three lines. Its R-1 is this gate's R-1, and its M-1, M-3, M-4 and M-7 recur here as M-2, M-5, M-7 and M-11.
- **M-2 (K3; the durability pattern of Gates 15 and 16, ED-323).** Inside three sub-families, a dearer row loses more condition per repair than a cheaper one:
  - RL: 0001 ($4.15k, mlpr 3) against 0003 ($5.45k, mlpr 4). E3 L426 sells 0001 on this point.
  - FL: 0042 ($15.2k, mlpr 2) against 0043 ($17.9k, mlpr 3).
  - MT: 0105 ($5.65k, mlpr 1) against 0103 ($8.35k, mlpr 2) and 0104 ($71k, mlpr 2).

  L415 says this happens only across sub-families. Move the values, or log the reason and reword L415 and L426.
- **M-3 (K2; vehicle weapons and notable types).** Roster v3's armed Era 2 aircraft carry weapons that no row covers and that L111's list does not name:
  - AIR-13's stub-wing rocket pods.
  - AIR-21's side-door howitzer.
  - AIR-19's nose 30 mm rotary. The roster calls it "a Project TOMORROW hardpoint part", while B L162 and E3 L430 call 0112 "the mech's only". If the scavenged pod comes from AIR-19, say so.

  Also unnamed are the field gun or howitzer, rocket artillery, the torpedo, and the pipe bomb, which ED-358's EXP-before-LSL reading would file here. Gate 10 C L351 gives this gate the vehicle weapons. Row these in the free serials, or add them to L111 with an owner.
- **M-4 (K1; Gate 10 E4 and B3 field slips).**
  - The RW and RF rows are store stock (source Store, sold Counter at Slag Bros Armoury), but their era_2 is "Found: the Death Race's door" and their use_door is NONE. E4 puts store stock at the store's T5 rank door, as Gate 10's RIG.RAM.0001 sample does at Slag Bros. The Death Race's door belongs in use_door.
  - doc04_row: 0113, the GDD mech table's depth-charge mortar, carries NONE and lacks XG-064, though F L490 calls it the mech's. The RW rows lack row 51, the GDD's twin hood guns. The rows drawn from the arsenal prep could carry row 136.
  - RW game is DRC, although these rows feed no kit card. The KY rows take NONE for that same reason.
  - 0083 is class ST, defined as "carried or towed on foot", but it is bow-mounted and never carried.
  - The RF carry cells say "at the Iron Cradle", but their delivery says "the rig's base".
- **M-5 (C0 b; wrong GDD and 19.4 references).**
  - "Section 7" for the arsenal prep (L51, L71, L75, L78, L81, L333, L498) is GDD Section 11, step 7. 19.4 row 136 marks that text Not used, so L498's "The story's scenes stay the story's" has no scene to keep.
  - L104 cites row 78 and calls the hot-dog vendors "the story's Era 1 world". The text is the GDD's Act 1 mass text (row 6), and both rows are Not used.
  - The "twin hood" guns (L83, L342) come from GDD Section 4's Iron Cradle text (p5, rows 51 and 54), not Section 8. The GDD welds them at Constitutional Joe's chop shops, so the rows' "Iron Cradle weld bay" is not a source place. Leave the bay to Gate 66, or cite row 54.
  - 0033's towing cites Gate 7 D2, which has no towing rule.
- **M-6 (acceptance 5; C0 h; the fills).**
  - The RF rows file rack rounds as WPN.EXP. Gate 10 A2 gives AMO one family per WPN family (Gate 26's), the gate's own launcher rockets are AMO.EXP, and the DU belts from the same GDD sentence are AMO.HVY. No decision says why the four fills are WPN. Log the reason in ED-358, and name the Gate 4 line for Gate 92 (F088, per load, fits as well as F080).
  - ED-361's last clause states "Gate 26 reads sealed guided missiles under F080" as settled, while E5 L463 and L637 call it unresolved.
  - E5 L465 and L635 say "under 2%", which holds only for the example. The dearest pair of different fills is $23.5k (2.35% of $1M), and two missile pods would take $29.2k.
- **M-7 (C0 g; C.14).** C.14 L647 says boss kit is "bought at the Poacher's Butcher Shop (C.10) or won from smaller hunts". The gate, following SB-073, says keys are never dropped, and it records no reading of the "won from smaller hunts" route. Gate 17 a1 M-4 is the same finding.
- **M-8 (C0 f and C0 a; ED-365).**
  - ED-365 and L583 protect minors and scouts from "blast, fire, gas or stun" only. Name every damage class, or say "no hit of any row".
  - The disarm rule (10 in-game minutes after the player is 300 m away) cuts short the limpet's 60-minute dial (0065). It also defuses a vehicle charge left for a target who starts the engine later (0077). Neither row says so. State it in both rows, or exempt a timer or trigger the player sets.
- **M-9 (C0 d).** The free putty (0076) has no find rate or restock rule. A dumpster that always refills would undercut the DC rows ($125 to $1.68k) and goes against Rachel's call in C.13 L575, "stop players farming one spot". State a rate, or name the gate that sets it.
- **M-10 (C0 h; XQ-83).** The fallback "renamed and keeps its ID" (L332, L531) understates ED-060. That magnet cannon is "not cold", so the row's damage_class, B's freeze-to-shatter line, the charge source and the art brief would all change. Say so in XQ-83.
- **M-11 (C0 e; K4).** Put "The Quarry Lodge" on Gate 3's screen list, because it echoes the 2022 werewolf-hunting game (as Gate 17 a1 M-7). Vary one feature of each art brief that draws a single real product's signature look: 0003, 0005, 0013, 0043, 0062 ("a printed face") and 0112 ("seven-barrel").
- **M-12 (wording).**
  - L395 and L596 call the 366 pairs "ordered". They are unordered pairs: 210 + 55 + 55 + 3 + 10 + 6 + 21 + 6.
  - E3 L424 calls the firebomb "the cheapest row in the gate", but the putty is free. Say "the cheapest sold row".

### Optional
- **O-1 (K2; ED-006).** ED-006 asks for "several original patterns" of each notable type. Many types here have one pattern each: the limpet, the satchel charge, thermite, the bounding and anti-vehicle mines, and the stick grenade. L119 leaves this to Gate 28. Adding a second pattern now for two or three of the most-used types would lighten Gate 28's work.
- **O-2 (XQ-84).** Gate 9 calls visitors guests or invaders, but the working assumption says "raiders". Use Gate 9's words so that Gate 89 reads the rule the same way.
- **O-3.** The bottle firebomb (0060) is "handmade", with maker NONE, yet it is counter stock at Stranger. PENDING:G23 or a named street supplier would say who makes the stock.

### Earlier passed gates still stand
- **Gates 1 and 2:** stand. Only MI-133 and MI-171 land here, and both are handled.
- **Gate 3:** stands. Names are by kind. Slag Bros Armoury and the generic rig weapons are cleared, XO-13's wording is used, XO-31 is left open, and A4's callback is kept.
- **Gate 4:** stands. F080, F088, F089, J8, A09, I1 and F070 are used as written (Criterion 5).
- **Gate 5:** stands. ED-364's rank doors fit T5.
- **Gate 6:** stands. No row is graded, wear follows D.2, D.7 and E, and keys carry no points. Its "required for one boss" (L385) and its boss-specific kit (L291) fit R-1's option (a).
- **Gate 7:** stands. Every carry cell names a D1 place and its cost, or a D2 class. The towing citation is M-5.
- **Gate 8:** stands. The Era 1 values copy XG-092, XG-042, XG-063, XG-064 and XG-040.
- **Gate 9:** stands. XQ-84 is a working assumption (O-2).
- **Gate 10:** stands. The schema, A1 blocks, A2 filing and E1 tie-breaks are followed. The E4 and B3 slips are M-4, and the missing filing reason for RF is M-6.
- **Gate 11:** stands. The Lodge's doors are found through rumours.
- **Gate 12:** stands. This commit's edit to the XG-092 register row is a status update of the live register.
- **Gates 13 to 16:** stand. No price is shared. E4's cross-catalogue pairs go to Gate 28 and change no passed row. The durability pattern is M-2.

**This gate's decisions and questions.**
- ED-357 and ED-363 follow Gate 10 A1, Gate 10 C and Gate 17 ED-353.
- ED-358 follows A2 and E1, except that RF has no logged reason (M-6).
- ED-359 follows Gate 6 D.2, D.7 and E.
- ED-360 is consistent here.
- ED-361 meets acceptance 5, apart from its clause on Gate 26 (M-6).
- ED-362 is the subject of R-1 and R-2.
- ED-364 fits T5, apart from the RW and RF era_2 values (M-4).
- ED-365 is M-8.
- ED-366 matches Gate 1 E, the Gate 2 addendum and MI-121.
- None of them breaks a passed gate.
- XQ-82's working assumption is supported by the GDD's "open-world rewards". XQ-83's per-tier assumption is part of R-1, and its fallback is M-10. XQ-84 is O-2.

**Gate 17 (in revision; noted, not judged).**
- ED-360 raises ED-346's band floors by $1.
- ED-362 reads ED-347's single key prices as bands just below them.
- R-1 is Gate 17's XF-657, and both gates need one rule.
- ED-353's "Section 7's pickup bed" carries the same wrong section (M-5).

### What I read
I read only the reviewed commit, through git show, and edited and committed nothing. Paths are relative to P unless they start with sources/. The tool-call count includes this hand-back call. About 66 of the calls came before a context summary partway through the review; that part is my own running count, not a log.

**Brief and deliverable**
- reviews/gate-18/brief_a1.md.
- gates/gate-18_launchers_explosives_heavy.md, in full. My own python -I scripts parsed all 67 rows and checked:
  - cells and the field map;
  - bands, tiers and graded-band edges;
  - shared prices, inside the gate and against Gates 13 to 17;
  - B's spans;
  - dominance in the nine use groups;
  - mlpr order inside each sub-family;
  - E5's arithmetic.

**Program and logs**
- 00_program.md: R-1 to R-10, section 3, section 7 and XD-01 to XD-12a.
- 01_roadmap.md: C0, K1 to K4, the Phase 2 preamble, and entries 18, 19, 21 to 28, 63 and 66.
- 04_decisions_log.md: ED-006, ED-011, ED-049, ED-060, ED-212, ED-213, ED-299, ED-302 to ED-304, ED-316, ED-322, ED-323, ED-336, ED-341, and ED-345 to ED-366.
- 02_findings_ledger.md: XF-657 and XF-658.
- CROSS_THREAD_QUESTIONS.md: XQ-82 to XQ-84.
- reviews/gate-17/findings_a1.md and reviews/gate-14/findings_a1.md.

**Gates**
- Gate 1: E and XO-31.
- Gate 2: the addendum.
- Gate 3: A, XO-06, XO-13, XO-15, XO-31 and the cleared lists.
- Gate 4: F001 to F005, F070, F080, F088, F089, J8, A09 and I1.
- Gate 5: T5.
- Gate 6: C.6, D.2, D.7, E and G.
- Gate 7: D1 and D2.
- Gate 8: B3 and the XG rows cited.
- Gate 9: A.
- Gate 10: A1, A2, B1 to B5, C, the D samples, and E1 to E4.
- Gate 12: C.
- Gates 15, 16 and 17: the parts cited.

**Ideas and sources**
- working/session2_context.md: GP-01, GP-02, GP-10, GP-12, GP-14 and GP-15.
- working/ideas_session2.md: SB-073, SB-074 and SB-075.
- working/sandbox_idea_ledger.md: the session 2 votes and SB-001.
- sources/gdd/appendix_d_era2_sandbox_content_v1.md: SB-001.
- sources/map/map_idea_ledger.md: MI-050, MI-053, MI-121, MI-133, MI-134 and MI-171, and every "Where it lands" line.
- The GDD PDF (the v2.12 file, with a v2.4 body), through pdftotext: Sections 4, 5, 6, 8 and 11, and the faction and rig tables.
- sources/gdd/appendix_c_rough_concepts_v2_12.md: C.10, C.12, C.13 and C.14.
- DOC-04 19.4: rows 6, 51, 54, 77, 78, 96, 100, 121, 122, 136 and 143.
- Vehicle roster v3 (xlsx): the AIR and SEA rows.

No memory was used.

Verdict: REVISE
R-1: The harpoon and nitrogen keys are keyed to a boss tier (one gun finishes several boss kinds and is bought with any one Sign), against adopted SB-073's one gun per boss kind. Key them per kind, or log the departure with a Sign rule and fix F L474.
R-2: ED-362 and F L477 make nitrogen charges Lodge-only, against adopted MI-053 and MI-050's tank-farm-only charge and its tanker haul (canon under ED-060). Keep the haul, or route the departure and mark it pending.
M-1: L34, L552 and L607 say Gate 17's a1 findings file does not exist, but it exists at this commit and is logged as XF-657 and XF-658. Read it and update the record.
M-2: Street mlpr runs against price inside RL, FL and MT (four pairs), unlike Gates 15 and 16. Move the values, or log the reason and reword L415 and L426.
M-3: Roster v3's armed aircraft (AIR-13's rocket pods, AIR-21's howitzer, AIR-19's nose rotary), the field gun, rocket artillery, the torpedo and the pipe bomb are neither rowed nor named for Gate 28.
M-4: Field slips: RW and RF era_2 and use_door against E4; doc04_row for 0113 (122, with XG-064), the RW rows (51) and the arsenal-prep rows; RW game DRC; 0083's class; RF carry against delivery.
M-5: Wrong references: the arsenal prep is GDD Section 11 (row 136, Not used); the hot-dog line is row 6 and Not used; the hood guns are Section 4 (rows 51 and 54); 0033's towing cites Gate 7 D2.
M-6: The fills are filed as WPN with no logged reason; ED-361 settles Gate 26's missile reading while E5 calls it unresolved; "under 2%" holds only for the example.
M-7: C.14's "or won from smaller hunts" route for boss kit has no recorded reading against "never dropped".
M-8: ED-365 protects minors from four damage classes only, and its 10-minute disarm cuts short 0065's 60-minute dial and 0077's wait for the engine, which the rows do not say.
M-9: The free putty has no find rate or restock rule (C.13's no-farming call).
M-10: XQ-83's fallback ("renamed and keeps its ID") understates ED-060's magnet cannon, which changes the damage class, mechanic, charge and art.
M-11: Put "The Quarry Lodge" on Gate 3's screen list, and vary one feature of each art brief that draws a single product's look (0003, 0005, 0013, 0043, 0062, 0112).
M-12: The 366 pairs are unordered, not ordered, and the firebomb is the cheapest sold row, not the cheapest row (the putty is free).
