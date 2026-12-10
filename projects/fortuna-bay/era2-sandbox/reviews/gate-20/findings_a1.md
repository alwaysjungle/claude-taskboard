Reviewed commit: c3d27c4b36883e7ab45ad6885f8210a139b00b4d
Deliverable: gates/gate-20_experimental_prototype.md
Critic: general-purpose, Opus 5.5, max effort, launched 2026-12-10T08:53Z
Started: 2026-12-10T08:53Z
Finished: 2026-12-10T09:25Z
Tool calls: 102
Verdict: PASS

### Criterion (1)
Met: yes
> E: 01_roadmap.md L60: "(K1) every row has every field of the Gate 10 schema"
> E: gates/gate-20_experimental_prototype.md L180: "A script expanded all 52 rows through this map. Every one of Gate 10's 45 B2 and B3 fields and WPN's 11 ext keys resolves to one value or one token on every row"
> E: gates/gate-20_experimental_prototype.md L518: "PENDING appears only in fields other gates own: `maker` (G23), `web_markup` (G92) and `combat_stats` harm (G27)"
> E: gates/gate-10_item_database.md L352: "`line` + ext `mk_stage`; `source` (Steal) and `store` (Bates, BlackStone, Sector 51 as places)"
I ran the expansion again with my own script at the reviewed commit. D has 52 rows, all `WPN.PRO`, with 18 cells each and none empty. Through C's field map, every row resolves Gate 10's 28 B2 fields, 17 B3 fields and WPN's 11 ext keys to one value or one token. I also checked rows 0047 and 0055 by hand in full. The only tokens are NONE and PENDING, and PENDING appears only in fields that other gates own (`maker` G23, `web_markup` G92, `combat_stats` harm G27). A line's four Mk. stages are separate rows that share `line` and carry ext `mk_stage`, as Gate 10 A1 and its C row ask. `tier` follows B3's price rule for items with no slot: G0 / 1 to 4 against C.6's $25k, $100k, $400k and $1.5M floors, which holds on all 52 rows. `store` names the site the item is stolen from, as Gate 10 C reads it. This pulls against B2's "NONE if never sold at a counter", but that tension is XQ-90, which the brief treats as settled, and ED-397 applies it the same way everywhere (Mk. 0 Web; Mk. I to III None). K1 is met.

### Criterion (2)
Met: yes
> E: 01_roadmap.md L171: "Real-world experimental tech by type (gyrojet, caseless, flechette, stacked-round, coil and rail, directed energy, sonic, active denial), the Mk. 0 to Mk. III field-test ladder (SB-006), and where they are stolen (Bates, BlackStone, Sector 51)."
> E: gates/gate-20_experimental_prototype.md L57: "Coil and rail | EM | Hand coilgun (0041 to 0044); shoulder railgun (0045 to 0048)"
> E: gates/gate-20_experimental_prototype.md L139: "BlackStone armouries | CL, FL, SR, SN | XG-093: Found; BlackStone returns on Day 1 (Gate 8 B3)"
> E: gates/gate-20_experimental_prototype.md L118: "Four conditions shown | 2 | A full Mk. I card and $400,000 | PV3; 3 | PC"
> E: gates/gate-20_experimental_prototype.md L88: "**Bates's drones and robot dogs:** enemies."
All eight roadmap types have a sub-family code and rows: RB 4, CL 4, FL 4, SR 4, EM 8, DE 8, SN 4, AD 4. SB-006's guided rounds (GD 8) and exoskeleton (EX 4) bring the total to 13 lines and 52 rows. My script confirms that every row's sub-family is in A and every sub-family in A has rows. The Mk. 0 to Mk. III ladder is B's table, with the Trial Card and the $100,000, $400,000 and $1,500,000 fees. Each of the roadmap's three theft names is a real site: Bates R&D cleanrooms, BlackStone armouries and the Sector 51 Breeder Lab. The GDD p. 4 tech lab, trucks in transit, the web after a fence and MI-134 builds are added on top. A names its gaps for Gate 28: duplex rounds, pulse and stun beams, EMP guns, the GDD's science fiction, the SmartShot and the mech railgun. K2 is judged against the gate's own list, and that list is complete. One notable real type is missing from the gap list and has no owner: player-usable armed drones and loitering munitions. A names drones only as Bates's enemies, and the roadmap's only drone is the web store's delivery route (M-7).

### Criterion (3)
Met: yes
> E: 01_roadmap.md L60: "(K3) stat values sit inside the Gate 6 model's ranges and the catalogue shows a meaningful choice at each price band"
> E: gates/gate-06_stats_kit_rating.md L379: "| Maximum condition lost per repair | 1 to 5 points; better durability only at a higher price |"
> E: gates/gate-06_stats_kit_rating.md L384: "worth at most 2 rating points in d, never removing a loss condition outright"
> E: gates/gate-20_experimental_prototype.md L310: "compared every unordered pair inside each group both ways, 286 pairs"
> E: gates/gate-20_experimental_prototype.md L302: "For every line and every step, half the book-value gain is less than the step's fee"
> E: gates/gate-20_experimental_prototype.md L233: "Early burn: a round reaches its full hit from 10 m, not 30 m (arm_m 10); worth at most 1 point where a game admits it"
Rows I checked by hand:
- 0004 (RB Mk. III): $1,610,000, PV4, `fail_pct` 0, wear 0.75%, mlpr 1.
- 0014 (CL Mk. III): $1,720,000.
- 0045 to 0048 (railgun): $69,800, $254,300, $917,000 and $3,240,000, with range 2,500 m rising to 2,750 m from Mk. II.
- 0085 (launcher Mk. 0): $53,600, wear 1.5%, mlpr 4.
- 0091 (EX Mk. 0): $73,400.

My script checked all 52 rows:
- `fail_pct` runs 20, 12, 5, 0 by Mk.
- `clear_s` runs base, −0.5, −1.0, −1.0.
- Range rises 10% at Mk. II and III.
- Wear runs 1.5, 1.25, 1 and 0.75% a fight, inside Gate 6 G's ±50% of 1%.
- mlpr runs 4, 3, 2, 1: inside 1 to 5, and the dearer row is always the more durable.
- Every price sits inside its PV band and is unique, and every band keeps the same price order.

Each Mk. III trick names its one change against its own row's key (0004 `arm_m` 30 to 10; 0014 `heat_s` 6 to 20). Each is worth at most 1 point, inside C.6's 2, and none removes a loss condition, since a Mk. III still fails by wear.

Choice checks:
- I reproduced E2's 286 same-class pairs: none is dominated. The 20 cheaper-but-as-good pairs across damage classes are different jobs, and K3's test is at the same price, where no two rows meet.
- My own cross-catalogue pass over 241 rows of Gates 15 to 20 found no Gate 20 row dominated by a cheaper row of the same damage class in Gates 15 to 19.
- The fence step holds on all 39 steps. The tightest is EX Mk. 0 to I: half the gain is $97,250 against a $100,000 fee, so any re-tune must re-run it.
- E5 reports that Gate 16's $12.5k store rifle out-performs the $36,400 Mk. 0 carbine on reliability. That is SB-006's stated design, not a counter choice.

K3 is met.

### Criterion (4)
Met: yes
> E: gates/gate-20_experimental_prototype.md L64: "the roadmap's words stay design labels, and the rows use the category words"
> E: gates/gate-20_experimental_prototype.md L64: "the row is named by kind. No row names a real programme, maker or model."
> E: gates/gate-20_experimental_prototype.md L521: "Every name is a kind, a period and a kind, or a category word."
Row names are kinds with a period, such as "Rocket-bullet pistol, 1960s test pattern" and "Heat-beam crowd projector". "Gyrojet" and "Active Denial" stay only as labels for the roadmap's own words and never appear in a row. SB-006's "Volley" is dropped. The parody label on GDD p. 4 is not used (F, GDD p. 4 row). BlackStone is the canon name that Gate 3 keeps (XO-24). "The calibration lab" is marked as a working name for Gate 3's screen. I read the art briefs looking for a real model or a film look. The exoskeleton brief (a leg-and-spine frame with a cannon on a swing arm at the hip) is the closest call, and I do not read it as one franchise's look. No name is a trademark, model name or catchphrase. K4 is met.

### Criterion (5)
Met: yes
> E: 01_roadmap.md L172: "K1 to K4. (5) Era 1 shows only grounded items (DOC-04 19.1 point 3)."
> E: gates/gate-20_experimental_prototype.md L541: "No Gate 20 row appears in Era 1."
> E: gates/gate-08_era_line.md L377: "| XG-093 | Urban-legend and experimental weapons | Nothing (above the line) | Found | 20; 22 |"
> E: sources/story/story_plan_doc/doc04_narrative_rules.md L676: "The lab may stand, closed. Its prototypes are above the line: PG-03.L3"
All 52 rows carry `era_1` Nothing (script). This matches Gate 8 C's XG-093 and, for the tech-lab lines, XG-008. Every `era_2` door is Found, or a calibration of a row that is itself Found. Gate 8 A4 bars sandbox progress before Day 1, so no card ticks and no calibration runs in Era 1. The tech lab stands closed, as DOC-04 row 22 has it. SB-006's museum gyrojet and SB-066's Era 1 card are held for Rachel as XQ-88 instead of being written past Gate 8. That follows the Gate 18 a2 R-1 precedent and ED-400, which is settled. Era 1 therefore shows nothing from this gate, grounded or not. (5) is met. One related point is Optional (O-3).

### C0 (a)
Met: yes
> E: 01_roadmap.md L37: "minute one, hour ten, hour fifty, customization, stakes, money, links, Era 1"
> E: gates/gate-20_experimental_prototype.md L157: "A BlackStone armoury heist (Gate 44) nets a Mk. 0 caseless carbine, book value $36,400."
> E: gates/gate-20_experimental_prototype.md L159: "or it is fenced at Mk. II for half its $917,000 book value, which is less than the fees paid, so calibration is never a money machine (E2)."
> E: gates/gate-20_experimental_prototype.md L121: "A line's three cards use each of its twelve conditions once."
> E: gates/gate-20_experimental_prototype.md L131: "drop a target past 500 m; drop a target in a moving vehicle; drop two targets painted in one fight."
> E: gates/gate-20_experimental_prototype.md L274: "range_m=500;noise=Loud;hit_class=Heavy;damage_class=Fragment;blast_m=4;shots=5;modes=Semi;fail=Fuse"
> E: gates/gate-20_experimental_prototype.md L122: "drop a target at the far edge of the weapon's range; win a fight outnumbered 3 to 1; beat armour one grade above"
> E: gates/gate-20_experimental_prototype.md L438: "New damage classes: **Dazzle** (blinds), **Sonic** (a stunning cone), **Heat** (makes adults flee)"
B's depth paragraph covers all eight layers with rules and numbers, and they agree with the rows:
- The carbine is $36,400 and cooks off at 20%.
- The railgun's 2,500 m becomes 2,750 m at Mk. III.
- Half of the Mk. II's $917,000 is $458,500, under the $500,000 already paid in fees.
- The fees match SB-066.

B's table gives each sub-family a handling model and the skill it rewards (Phase 2 rule).

The depth system has one defect (M-1), in the Trial Card:
- The airburst launcher has no paint key, so the GD condition "drop two targets painted in one fight" can never tick with it. A line's three cards must use all twelve of its conditions, so the launcher's Mk. III (0088) can never be reached, and possibly not its Mk. I.
- GD's "past 500 m" condition sits at the launcher's own 500 m range at Mk. 0 and I.
- The shared "drop" and "beat armour" conditions have no stated meaning for the dazzler and heat-beam lines, which blind or make adults flee.

This is Minor: it is local to Gate 20's own card rules and changes no row, price or other gate's design. Gate 21 reuses the shared eight (ED-395, SB-067), so the definition should land before Gate 21 writes its cards.

### C0 (b)
Met: yes
> E: 01_roadmap.md L38: "Nothing contradicts story canon, Rachel's rulings (program section 7 and R-3), the map program's passed gates or adopted MI ideas, or a passed gate of this program"
> E: gates/gate-20_experimental_prototype.md L434: "Its keeper is SB-006's Lab Coat Cabal technician or C.12's Bates Foundation engineer (S-rank special contact); Gate 23 sets the site and the contract (XQ-89)."
> E: sources/gdd/appendix_c_rough_concepts_v2_12.md L544: "Named characters who only deal with Black-card guests, each with a unique mission chain."
> E: gates/gate-20_experimental_prototype.md L158: "A full card and $100,000 at the calibration lab make a Mk. I"
> E: gates/gate-20_experimental_prototype.md L543: "its prototypes are above the line (PG-03.L3)"
I checked the gate against these sources:
- SB-006, item by item.
- The GDD: p. 4 (tech lab), p. 18 (Breeder Lab) and p. 25 (Bates R&D, robot dogs, Juice).
- DOC-04 rows 22, 43, 45, 46, 80, 122, 128 and 130, which all match their citations.
- Gate 8 B3: BlackStone sends no team.
- The map: MI-132 and MI-134 are carried, MI-050 and MI-051 are respected, and the Breeder Lab is not FG-61's hangar.

I found no contradiction. One soft point: ED-395 (settled) lets the calibration lab's keeper be C.12's Bates engineer, and C.12's special contacts deal only with Black-card guests. Meanwhile hour ten, and every Mk. I to III `era_2` door, assumes any player with a full card can calibrate. The gate should say the lab's door is open to any holder of a full card, so that Gate 23's choice of keeper cannot quietly move 39 rows behind S rank (M-2). It is Minor because the decision is settled and already hands the keeper to Gate 23. The fix is one sentence.

### C0 (c)
Met: yes
> E: 01_roadmap.md L39: "nothing above the Era 1 line (DOC-04 19.1) is shown in Era 1"
> E: gates/gate-20_experimental_prototype.md L439: "Every Gate 20 row's `era_1` is Nothing (XG-093; the tech-lab lines also XG-008)."
> E: gates/gate-08_era_line.md L276: "| XG-008 | 22 | The cliffside tech lab and its prototypes | World (the lab, closed); prototypes Nothing | Sight (L3) | Found: prototype heists | 20 |"
Every row carries its XG row and an `era_1` of Nothing. The tech-lab lines (RB, EX) carry DOC-04 row 22 and XG-008's states exactly as Gate 8 C writes them. The observatory (row 46) is not a Gate 20 site. The Breeder Lab's open OQ-38 is routed through XQ-89. Nothing above the line is shown in Era 1.

### C0 (d)
Met: yes
> E: gates/gate-04_economy_model.md L343: "| F080 | SB-001 | Weapons, rocks to anti-materiel and heavy | $0 to $5M | each (C.6 gear tiers) | Any cash | Adopted |"
> E: gates/gate-04_economy_model.md L351: "| F088 | SB-006 | Prototype batteries and exotic ammo | $5k to $100k | per load | Any cash | Adopted |"
> E: gates/gate-04_economy_model.md L483: "Pawnshop 30%, fence 50%, Frostline 70% (graded pieces only, I1a)"
> E: gates/gate-20_experimental_prototype.md L435: "PV4 $1,500,001 to $3,749,999 (tier 4, Mk. III), new. Under F080."
> E: gates/gate-20_experimental_prototype.md L301: "No Gate 20 price lies inside a safari band"
Prices:
- All book values sit inside F080.
- PV1 to PV3 reuse Gate 17's H1 to H3 figures (ED-346, ED-372). PV4 is new and ends below the G5 safari floor of $3.75M.
- My price script compared 374 distinct amounts in Gates 13 to 19 and found no clash, and no PV price falls inside a safari, key (K1 to K3, KN1 to KN3) or capture (C1 to C5) band. PV1 overlaps Gate 13's melee G4 band, as Gate 17's passed H1 already does, with no shared price.

Money flows:
- Fences pay 50% under I1, in Dirty money. Frostline is barred because it takes graded pieces only.
- Loads ($5,100 to $41,300) sit inside F088.
- Fees are Any cash.
- E3's table matches D for all 13 lines.

The numbers add up.

### C0 (e)
Met: yes
> E: 01_roadmap.md L41: "every name that the critic believes is a real trademark, model name, catchphrase or franchise look is Required (R-5)"
> E: gates/gate-20_experimental_prototype.md L64: "the row is named by kind. No row names a real programme, maker or model."
> E: gates/gate-20_experimental_prototype.md L391: "Gate 16's WPN.RFL.0011 already names it by kind"
This section is the same as Criterion (4). SB-006 critic A's Fix (the plasma gun's real model name) is answered: the gun belongs to Gate 21, and Gate 16 already names it by kind. I believe no name or art brief is a real trademark, model name, catchphrase or franchise look.

### C0 (f)
Met: yes
> E: 00_program.md L40: "No harm to minors anywhere, and nothing on Stein Island shows or implies it."
> E: gates/gate-20_experimental_prototype.md L441: "No effect of any row (blinding, stunning, heat, sonic, a failure's blast) harms a minor or a Troop 66 scout"
> E: gates/gate-20_experimental_prototype.md L145: "A recovery team is adults and machines and never acts on a minor or a scout (ED-402)."
R-8 holds:
- Crowd effects touch adults only.
- A scout caught in a cone is knocked down and gets up unhurt, as ED-011 and Gate 19's ED-391 also rule.
- Recovery teams never act on a minor or a scout.
- No row is a troop weapon, and no row's source passes through a scout.
- Nothing science-fiction appears in Era 1 (Criterion 5).

### C0 (g)
Met: yes
> E: 01_roadmap.md L43: "Every adopted sandbox idea (SB-nnn) whose"
> E: gates/gate-20_experimental_prototype.md L390: "SB-006 Prototype Row (adopted; lands at Gate 20) | About twenty prototypes by type;"
> E: gates/gate-20_experimental_prototype.md L394: "It reveals nothing: a range session is not a fight that matters (B; ED-395)"
> E: gates/gate-20_experimental_prototype.md L404: "ED-398: four PB lines, built at the calibration lab for the Mk. 0 price, no serial, no recovery team."
> E: gates/gate-20_experimental_prototype.md L397: "One page per sub-family; completing it gives +5% reload with that sub-family (ED-393)."
> E: gates/gate-13_melee.md L308: "Each `line` is one Codex page; a family's pages are its `family_class` rows, for the +5% recovery bonus (Codex rules Gate 28)."
Sandbox ideas that land here:
- SB-006 and SB-066 are carried, with their Fix lines answered: critic A's plasma name and critic B's test range.
- SB-067 is linked to Gate 21. SB-003 and SB-004 are linked. SB-074 is pending XQ-65.
- The declined ideas SB-002, SB-063 and SB-064 are considered, with the decision recorded.
- SB-001 family 14 is carried. Its "+5% reload" sits inside SB-001's "reload or recovery", but one page per sub-family differs from passed Gate 13's one page per line, and F does not record that (M-5).
- SB-006's "Feeds C.8 Kit Rating" is not named in F. ED-394's G0 tier-by-price and the 1-point trick answer it in substance (M-6).

Map ideas that land here (Gate 1 E and the map ledger):
- MI-134 is carried; its critics all voted Yes with no Fix.
- MI-132 is carried as a filing ruling, and its critic A Fix is the map's.
- MI-133 lands at 18 and 24, not here.

### C0 (h)
Met: yes
> E: 01_roadmap.md L44: "Everything waiting on Rachel, the story thread or the map thread is marked so and is not presented as decided."
> E: gates/gate-20_experimental_prototype.md L531: "XQ-88 to XQ-90 are working assumptions, not decided."
> E: gates/gate-20_experimental_prototype.md L403: "B's tells are working design pending Rachel"
XQ-88 to XQ-90 are marked as working assumptions. SB-074's tells are marked pending Rachel. The recovery team's numbers wait for Gate 45, the sites for Gates 23 and 44 and the map thread, and OQ-38 is open. Nothing that is waiting is presented as decided.

### C0 (i)
Met: yes
> E: 01_roadmap.md L48: "Every passed gate it touches still stands, and every source it cites is at its current version, or is marked pending (R-9)."
> E: gates/gate-20_experimental_prototype.md L532: "Gate 19 at version 1 (in review)."
> E: 04_decisions_log.md L439: "**Gate 19 passed** at attempt 1 (0 required, 14 minor, XF-666)."
> E: 04_decisions_log.md L439: "M-1 (the Juiced stun immunity) is passed to Gates 32 and 34"
> E: 04_decisions_log.md L421: "Stun does nothing to monsters, world bosses, the Copper Tweakers or any adult surged on Bates Juice"
> E: gates/gate-19_less_lethal_tools_improvised.md L76: "Long-range acoustic devices and vehicle-mounted water cannon: crowd-control hardware for Gate 45's police escalation, not a carried row."
> E: gates/gate-20_experimental_prototype.md L360: "Gate 27 rules whether they also hold against Sonic (ED-399)."
> E: gates/gate-20_experimental_prototype.md L438: "whether the Tweakers' and Juice's immunities to Stun also cover Sonic is Gate 27's"
Every passed gate it touches still stands (see the section below). There are three record or cross-reference gaps, and none of them breaks anything:
- C0 i still lists Gate 19 as "in review", but ED-403 passed it in this commit (M-8).
- ED-385's immunity is to Stun, and ED-399 leaves Sonic explicitly open, so nothing is contradicted. But the question goes to Gate 27 only, while ED-403 sent Gate 19's M-1 on the Juiced stun immunity to Gates 32 and 34 (M-3).
- Gate 19 rules that long-range acoustic devices are Gate 45's police hardware and not a carried row. Gate 20's carried acoustic cannon is the roadmap's own sonic type and a different kit, but the gate does not cite Gate 19's line (M-4).

### C0 (j)
Met: yes
> E: 01_roadmap.md L45: "Every competition (defined below) lists its broadcast moments"
> E: gates/gate-20_experimental_prototype.md L533: "No competition added; no row fills a slot (ED-394)"
> E: gates/gate-20_experimental_prototype.md L97: "Nothing draws a guide on screen: the player reads the charge lamp, the heat shimmer and the target's body, never a bar (Gate 11; P13)."
The gate adds no competition and fills no slot. Every row is G0, and a trick counts only where a game admits the weapon, with Citizen Strike's oddball rule left to Gate 71. So no list of broadcast moments is owed. Feel is stated per sub-family in B: the player reads the weapon's own tells, never a bar. I found no reference Rachel named for prototypes.

### C0 (k)
Met: yes
> E: 01_roadmap.md L47: "Every game or system in which Troop 66 appears follows XQ-11's answer, or its working assumption until Rachel rules."
> E: gates/gate-20_experimental_prototype.md L534: "Troop 66: XQ-11's working assumption held (ED-402; A)"
> E: gates/gate-20_experimental_prototype.md L19: "No row is a troop weapon or pattern, and none is ever offered"
The gate follows XQ-11's working assumption: no troop row, no source through a scout, and scouts are never hurt by any effect.

### C0 (l)
Met: yes
> E: 01_roadmap.md L46: "Nothing is domestic busywork"
> E: gates/gate-20_experimental_prototype.md L535: "A condition ticks once, in a fight the player already wanted; calibration is one visit with no wait"
> E: gates/gate-20_experimental_prototype.md L122: "win the fight after clearing a failure"
There is no domestic busywork:
- Conditions tick once, in fights the player wants anyway.
- Calibration is one visit with no wait.
- The test range is never a grind route.
- The weekly recovery team is a fight, and it comes only while the player holds a serial.

One soft spot: S6, "win the fight after clearing a failure". If it is dealt to the Mk. II card, it waits on a 5% failure (O-1). That is a luck wait, not a chore.

### Required corrections
None. No finding meets XD-06's test for Required (program section 3, step 5). Nothing contradicts canon, Rachel's rulings, the map or a passed gate. There is no R-5 or R-8 breach. No fault changes what a later gate builds.

### Minor findings
- **M-1. Trial Card conditions some lines cannot meet** (B L121, L122, L131; row 0085 L274).
  - What: The airburst launcher (0085 to 0088) has no paint key, so the GD condition "drop two targets painted in one fight" can never tick with it. Because a line's three cards use all twelve conditions, the launcher can never fill its cards, and 0088 (and possibly 0086 and 0087) can never be reached. GD's "drop a target past 500 m" sits at the launcher's own 500 m range at Mk. 0 and I. Shared S1 ("drop a target at the far edge") and S3 ("beat armour one grade above") have no stated meaning for the dazzler (0051 to 0054) and heat-beam (0071 to 0074) lines, whose effects blind or make adults flee.
  - Fix: Give the launcher a condition it can meet in place of the painted one (or write per-line family lists). Keep the past-500 m condition to cards where the line's range passes 500 m. Add one sentence saying what "drop" and "beat armour" mean for a non-lethal effect. Land it before Gate 21 writes its cards from S1 to S8.
- **M-2. The calibration lab's door** (ED-395 L434; B L158).
  - What: The keeper may be C.12's Bates engineer, and C.12's contacts deal only with Black-card guests (Appendix C L544). Hour ten and every Mk. I to III door assume any player can calibrate.
  - Fix: Say the lab serves any holder of a full card, whichever keeper Gate 23 picks. Otherwise move hour ten and the doors to S rank.
- **M-3. Sonic and the Stun immunities** (L360; ED-399 L438).
  - What: The question goes to Gate 27 only, but ED-403 sent Gate 19's M-1 (the Juiced stun immunity) to Gates 32 and 34.
  - Fix: Name those gates too, so one ruling covers Stun and Sonic.
- **M-4. Gate 19's acoustic-device line is not cited** (Gate 19 L76; A L59; E5).
  - What: Gate 19 calls long-range acoustic devices Gate 45's police hardware, not a carried row. Gate 20 does not cite that line beside its carried shoulder acoustic cannon.
  - Fix: Add one cross-reference saying the cannon is a different, carried prototype, so Gate 45 does not double up.
- **M-5. Codex page granularity** (F L397; ED-393 L432).
  - What: One page per sub-family departs from passed Gate 13's one page per line, a family's pages giving the bonus (Gate 13 L308).
  - Fix: Record the difference in F's SB-001 row for Gate 28's Codex rules.
- **M-6. SB-006's "Feeds C.8 Kit Rating" is not recorded** (F L390).
  - What: ED-394's G0 tier-by-price and the trick worth at most 1 point are the answer, but F does not say so.
  - Fix: Say so in F's SB-006 row.
- **M-7. A notable type with no row and no owner** (A L84 to L89).
  - What: Player-usable armed drones and loitering munitions. A names drones only as Bates's enemies (L88), and the roadmap gives no gate a player drone weapon; its only drone is the web store's delivery route.
  - Fix: Name the type for Gate 28.
- **M-8. Record out of date** (Record L532).
  - What: C0 i says Gate 19 is "at version 1 (in review)", but ED-403 passed Gate 19 in the reviewed commit.
- **M-9. Cross-reference** (B L97).
  - What: "range rises 10% at Mk. II and III (C)" points to C, but the step is in B's ladder table (L118 to L119) and ED-395. C's field map does not state it.

### Optional
- O-1. S6 ("win the fight after clearing a failure") waits on a 5% event if dealt to the Mk. II card. Keep it to the Mk. 0 or Mk. I cards.
- O-2. Recovery: "taken back" (L145) has no rule for how a team takes a piece back. Gate 45 writes only strength and notches, so name who writes the take-back.
- O-3. DOC-04 row 22 puts the tech lab's prototypes above the line, while A marks RB grounded. If XQ-88 ever opens Era 1, say that a tech-lab serial stays above the line whatever its type's mark.
- O-4. The "Hand coilgun" is slung as the long gun (L151), so a carbine word would read truer.
- O-5. Built copies draw no recovery team (L147). Say whether their Mk. steps still raise Bates's attention (L145; ED-395).

### Earlier passed gates still stand
- Gate 3: names by kind (A1, A2), and BlackStone is kept as canon (XO-24).
- Gate 4: F080 and F088 ranges hold, the I1 fence ladder is applied at 50% Dirty, Frostline is barred (I1a), and fees are Any cash.
- Gate 6: C.6 tiers by price hold. G's mlpr, wear and durability-by-price rules hold. Tricks stay at or under 1 point, inside C.6's 2, and never remove a loss condition. E's wear failure is cited for Mk. III.
- Gate 7: D1 carry places and costs are used as written: holster, sling, sling and backpack, and the two-duffel row for the frame.
- Gate 8: XG-008 and XG-093 states are kept. A4 and A6 are not widened (ED-400). B3 holds: BlackStone sends no team.
- Gate 9: nothing in Gate 20 changes the rule that weapons in hand travel with the character.
- Gate 10: schema, A1 line rule, A2 PRO family, the C row and the E3 web reading are followed.
- Gate 12: register rows XG-008, XG-036, XG-087, XG-093 and XG-122 are carried. GP-04 and GP-12 are answered.
- Gates 13 to 17: no price clash (374 amounts) and no band edge shared. No Gate 20 row is dominated by a cheaper same-class row of Gates 15 to 19 (241 rows). Gate 16's WPN.RFL.0011 is untouched. Gate 17's H1 to H3 are reused as PV1 to PV3 by figure only.
- Gate 19 (passed, ED-403): KN and C bands are avoided, and ED-385's Stun list is untouched. M-3 and M-4 are cross-reference gaps, not breaks.
- Gate 18 is parked at version 3, not passed. Its heavy-sling reading is used as written.
- The ED-393 to ED-402 text in G is identical to the decisions log (script). No new decision changes a passed gate's row, rule or number.

### What I read
- **Brief and program:**
  - reviews/gate-20/brief_a1.md.
  - 00_program.md (R-1 to R-10, section 3 sorting, XD-06).
  - 01_roadmap.md (C0, K1 to K4, the Phase 2 preamble, the Gate 20 and Gate 28 entries; at the commit, since the working tree differs only at L20).
  - 04_decisions_log.md (ED-393 to ED-403, plus ED-289, ED-316, ED-346, ED-359, ED-367, ED-372, ED-374, ED-385 and ED-391).
  - CROSS_THREAD_QUESTIONS.md (XQ-65, XQ-88 to XQ-90).
  - 02_findings_ledger.md precedents XF-639, XF-650 and XF-654.
  - reviews/gate-19/findings_a1.md and reviews/gate-18/findings_a2.md.
  - tools/check_gates.py.
- **Gates (the sections cited):**
  - gate-20, all of it.
  - gate-03 A1 to A5 and XO-24.
  - gate-04 F001 to F005, F080, F082, F088, and I1 to I14.
  - gate-06 C.6, D.7, D.9, E and G.
  - gate-07 D1.
  - gate-08 A1 to A6, B3 and the C register.
  - gate-09 A2 and A3.
  - gate-10 A1, A2, B1 to B4, C and E1 to E4.
  - gate-12 register and GP list.
  - gate-13 Codex row and bands.
  - gate-14 Codex.
  - gate-15 and gate-16 rows cited by E5.
  - gate-17 H and K bands and rows 0112 and 0113.
  - gate-18 damage classes and heavy sling.
  - gate-19 L76, bands and immunities.
  - gate-32 Surge line.
- **Ideas:**
  - working/sandbox_idea_ledger.md (index, SB-001, SB-006, SB-063, SB-064, SB-066, SB-067 votes).
  - working/ideas_session2.md (SB-066, SB-067, SB-074).
- **Sources:**
  - sources/gdd appendix D (SB-001, SB-006) and appendix C (C.12).
  - sources/map/map_idea_ledger.md (MI-132, MI-133, MI-134).
  - sources/map/gate-09_era_states.md (ES-111, ES-112).
  - DOC-04 section 19.4 rows 22, 43, 45, 46, 80, 122, 128 and 130.
  - GDD PDF pp. 4, 18, 20 and 25 (text extracted to a scratch folder outside the repo).
- **My own scripts** (outside the repo; every file read at the commit through git show):
  - Rows: 52 rows, cells, bands, tiers, Mk. keys, the fence step and 286-pair dominance.
  - Prices: 374 amounts in Gates 13 to 19, and band edges.
  - ED text identity.
  - Cross-catalogue dominance over 241 rows.
  - Evidence: all 75 quotes in this report checked against the commit with the checker's window rule, 0 failures.
- I edited and committed nothing. Tool calls counts every call in this run, including the final hand-back.

Verdict: PASS
No R-n.
M-1 Trial Card: the airburst launcher has no paint key, so GD's painted condition can never tick and its Mk. III can never be reached; GD's past-500 m condition sits at its own 500 m range at Mk. 0 and I; shared "drop" and "beat armour" have no meaning for the dazzler and heat-beam lines (B L121, L122, L131).
M-2 Calibration lab door: ED-395's keeper may be C.12's Bates engineer, whose contacts deal only with Black-card guests; state that the lab serves any holder of a full card, or move hour ten (L158, L434).
M-3 Sonic and the Stun immunities: ED-399 and E5 send the question to Gate 27 only; ED-403 sent Gate 19's M-1 to Gates 32 and 34, so name them too (L360, L438).
M-4 Gate 19's line that acoustic devices are Gate 45's police hardware, not a carried row, is not cited beside the shoulder acoustic cannon (A, E5).
M-5 Codex: one page per sub-family departs from Gate 13's page-per-line reading; record it in F's SB-001 row for Gate 28 (L397, ED-393).
M-6 SB-006's Feeds line (C.8 Kit Rating) is not recorded in F; ED-394's G0 tier by price and the 1-point trick are the answer (L390).
M-7 Player-usable armed drones and loitering munitions are not in A's gap list and no gate owns them; name them for Gate 28 (L88).
M-8 Record out of date: C0 i says Gate 19 is at version 1 in review; ED-403 passed it in the reviewed commit (L532).
M-9 Cross-reference: the +10% range step points to C; it is B's ladder table and ED-395 (L97).
