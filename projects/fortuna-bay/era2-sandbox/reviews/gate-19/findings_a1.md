Reviewed commit: d0fa61089db30569da2319c6d0e5dc7c05cc7898
Deliverable: gates/gate-19_less_lethal_tools_improvised.md
Critic: general-purpose, Opus 5.5, max effort, launched 2026-12-10T07:54Z
Started: 2026-12-10T07:54Z
Finished: 2026-12-10T08:26Z
Tool calls: 112
Verdict: PASS

### Criterion (1)
Met: yes
> E: gates/gate-19_less_lethal_tools_improvised.md L141: "D has 17 cells per row with none empty"
> E: gates/gate-19_less_lethal_tools_improvised.md L551: "Every Gate 10 field resolves for every row"
> E: 01_roadmap.md L60: "(K1) every row has every field of the Gate 10 schema"
K1 (schema). I parsed section D myself at the reviewed commit:
- **Rows:** 65 (52 WPN.LSL, 13 HNT.CAP), 17 cells each, no empty cell.
- **Counts:** the class counts (ST 18, ML 14, CP 10, PP 9, FD 7, KY 3, OR 2, CU 2) and the family counts (TL 13, EP 9, PR 7, SD 5, CN 5, SG 4, BT 4, IR 4, DG 4, NL 3, KN 3, KI 2, FG 2) match A and C.
- **Fields:** I checked the shared field map (C) against Gate 10 B2 and B3. Every one of the 28 core fields and 17 gear fields resolves for every row. So do the 11 WPN ext keys and HNT's per_hunt.
- **Tokens:** NONE or PENDING:Gnn only. PENDING appears only in fields another gate owns (stores PENDING:G23; the melee grammar more=PENDING:G27).
- **IDs:** LSL and CAP are the Gate 10 subclasses this gate owns (Gate 10 L66 and L78).

These slips do not hold the gate: M-6 (the CP rows' game value is not the A3 code; FD repair and condition loss disagree), M-7 (two doc04_row tags) and M-10 (the AMO.LSL sentence; two ranged rows with no damage class).

### Criterion (2)
Met: yes
> E: 01_roadmap.md L166: "Tasers, batons, beanbag and pepper rounds, nets (the live-capture shock nets of Section 6)"
> E: gates/gate-19_less_lethal_tools_improvised.md L74: "Types with no row, named for Gate 28"
> E: sources/gdd/appendix_d_era2_sandbox_content_v1.md L136: "shank, sock-and-padlock, pipe gun, zip gun, nail-gun conversion"
K2 (coverage). Every item of the roadmap deliverable has rows:
- **Tasers:** stun devices 0001 to 0005, named stun gun (Gate 3 A2).
- **Batons and saps:** 0011 to 0014.
- **Beanbag:** shells (AMO.LSL) for 0031 and 0032.
- **Pepper:** pepper rounds 0023 and 0024, plus sprays 0021 and 0022.
- **Nets:** 0041 to 0043; the live-capture shock nets HNT.CAP 0011 to 0015; the three key nets 0021 to 0023.
- **Tranquillisers:** 0051 to 0054, with dart loads HNT.CAP 0001 to 0005.
- **Tools as weapons:** 0071 to 0082, and the curios 0091 and 0092.
- **Prison and improvised arms:** 0101 to 0107.
- **Everyday props (SB-008):** 0121 to 0129.

Other coverage:
- SB-001 families 12 and 13 (Appendix D L136 and L137) are covered, except the nail-gun conversion, which ED-383 drops (O-2).
- The hand-offs from Gates 13 to 18 are carried, including the flare guns Gate 14 sends here (Gate 14 L202).
- A names the types with no row for Gate 28 (L75: stun gloves, stun belts, remote collars and others).

The one notable type I found missing is a modern riot shield. It is in neither Gate 13 nor this gate, nor on A's list (O-1).

### Criterion (3)
Met: yes
> E: gates/gate-19_less_lethal_tools_improvised.md L338: "No row is equal or better on every compared key than a row at the same or a higher price"
> E: gates/gate-06_stats_kit_rating.md L378: "So no item is strictly better than another at the same price"
> E: gates/gate-19_less_lethal_tools_improvised.md L294: "at every grade the net costs more than the dart, and each family wins one fixed fact and gives one up"
K3 (ranges and choice). I re-ran the dominance check from D myself rather than trusting E2.
- **Within a class:** 24 pairs, none dominated.
- **Across classes:** 11 pairs where the cheaper row is as good on the shared keys. These are exactly the eleven E2 reports (L340). All cross classes that fill different roles, which ED-316's same-family reading allows.
- **Shared prices:** only two ($88: 0011 and 0012; $112: 0071 to 0073). No row in either group is dominated.
- **Durability:** inside each sub-family, the maximum condition lost per repair never rises with price (L333 holds).
- **Capture rows:** they follow Gate 6 G: 2% of the same grade's safari rifle per hunt, the ceiling $1 under, the floor within 25%. At every grade SD and CN differ on a fixed fact.
- **Ranges:** rating points sit inside the slot's 0 to 100.
- **Self-claims:** B's spans and E3's claims (fastest, longest, only) are true by D.

These slips change no result: M-8 (a missing E4 pair and two untrue sentences) and M-3 (the 8%-a-point wording).

### Criterion (4)
Met: yes
> E: gates/gate-19_less_lethal_tools_improvised.md L554: "Every name is a kind, a period and a kind, or a generic term"
> E: gates/gate-03_originality_bible.md L63: "nitrous, hook-and-loop, aramid, stun gun, instant photo, wave bike, motorhome"
K4 (names). I read all 65 names. Each is one of:
- **A kind:** Pocket contact stun gun, Hardwood nightstick, Flat leather sap, Crowd fogger canister, Less-lethal pump shotgun, Heavy net cannon, Pole syringe, Steel crowbar, Pipe wrench, Sock and padlock, Zip gun, Traffic cone, Golf iron, Sedative dart load, Shock-net key.
- **A period and a kind:** Brass break-open flare pistol, 1910s pattern; Curio fireman's axe, 1920s.
- **A generic term.**

The gate avoids the marks I would flag (Taser, Mace for sprays, PepperBall, Kubotan, Maglite, Very pistol). I found no maker, model name, catchphrase or franchise look.

The one name I weighed is the pepper-ball pistol and launcher. PepperBall is a registered mark in this trade. The lowercase, hyphenated kind is ordinary descriptive use for a ball filled with pepper, and I do not believe the name as used is the mark. Gate 3 A2's list does not hold the term, although K4 cites A2 for it (M-9).

### Criterion (5)
Met: yes
> E: 01_roadmap.md L167: "(5) Live capture (Section 6, C.14) is fully served"
> E: gates/gate-19_less_lethal_tools_improvised.md L469: "Capture is of monsters and world bosses of Tiers I to III only: never a person, never a minor or a scout, never Kuthulu"
> E: sources/gdd/appendix_c_rough_concepts_v2_12.md L647: "each boss needs the right kit (silver buckshot for the Wolfman, liquid nitrogen for the Blob, elephant rifles, harpoons, shock nets)"
> E: sources/gdd/appendix_c_rough_concepts_v2_12.md L651: "still pays triple at the Cliffs fighting pits, or chains the monster in your base as a guard"
I read C.14 and GDD Section 6 through pdftotext; the gate quotes them verbatim. Every part has kit here or a named owner:
- **The Capture slot** (Gate 6 D.7) is filled by graded loads in two families, SD darts and CN nets, G1 to G5 (ED-386).
- **The launchers** are the dart guns 0051 to 0054 and the net guns 0041 to 0043.
- **The key shock nets** C.14 names are KY rows 0021 to 0023. Each covers one boss kind and is bought against that kind's Sign (ED-387, following Gate 17 ED-367 and Gate 18 ED-374).
- **The cage window** (working 60 s), with doses and holds by kind, goes to Gate 47 and its winch cage (ED-388, L448).
- **The triple pay** for a caged catch at the Cliffs goes to Gate 52 (L577).

Capture is limited to monsters and world bosses (R-8). The open parts (key kinds; window, doses, holds and payout) are XQ-85 and XQ-87, logged with working assumptions. M-2 concerns the payout's base. M-12 concerns the walkthrough's missing cage.

### C0 (a)
Met: yes
> E: gates/gate-19_less_lethal_tools_improvised.md L116: "A chair in a bar fight breaks on the third hit (0121)"
> E: gates/gate-19_less_lethal_tools_improvised.md L117: "a $1,020 dart pistol and a G1 dart load ($440) take a first live catch to the owner"
> E: gates/gate-19_less_lethal_tools_improvised.md L118: "A Tier II hunt planned around a $8,380 shock-net key bought against that kind"
Depth. B gives every family a handling model and the skill it rewards, as roadmap L132 requires. The controls are the shared on-foot set (L89). The depth paragraph is concrete at every layer:
- **Minute one:** a bar-fight chair breaks on the third hit.
- **Hour ten:** a $1,020 dart pistol and a $440 G1 load bring a first live catch to the owner (the Poacher's T5 step, Gate 5 L88).
- **Hour fifty:** a Tier II hunt is planned around an $8,380 key bought against a Sign.
- **Customization:** codex pages (ED-382).
- **Stakes:** condition, misfire 15% and 20% on the found guns (L249, L250), and the stun immunities.
- **Money:** every price in D, and the per-hunt loads.
- **Links:** I.
- **Era 1:** the era fields and the era_1 value.

M-12: hour ten's catch leaves out the winch cage that ED-388 requires.

### C0 (b)
Met: yes
> E: gates/gate-19_less_lethal_tools_improvised.md L557: "No contradiction found with Gates 1 to 18, the DOC-04 rows read, or the map"
> E: 04_decisions_log.md L406: "smaller hunts win Signs (a trace of a boss kind found on a hunt in its range), rumour leads or cash, never a key"
Canon. I checked the gate against:
- **The GDD:** pp. 9 and 25 (Copper Tweakers immune to tasers; Bates Juice's suppression and taser immunity; Bates's taser drones), Section 6 and C.14.
- **The rules:** R-8, and section 7's rulings (D-58: a hesitation is logged, never cut).
- **Other sources:** the DOC-04 rows it touches, and the map ideas it uses (MI-006, MI-007, MI-025, MI-125), which match their ledger text.
- **The passed gates.**

The keys follow Gate 17's rule: one kind each, bought against that kind's Sign, and never won from a smaller hunt (ED-370). The flare rows answer Gate 14's hand-off, and air guns stay with Gate 14. I found no contradiction. Two findings are records only:
- **M-1:** a stun immunity while Juiced, added to passed Gate 32. It is logged and GDD-grounded but not linked.
- **M-14:** a wording that could be read against Gate 7 D1.

### C0 (c)
Met: yes
> E: gates/gate-19_less_lethal_tools_improvised.md L558: "XG rows on every row. The Poacher"
> E: gates/gate-08_era_line.md L311: "XG-042 | 100 | The monster safari"
> E: gates/gate-19_less_lethal_tools_improvised.md L155: "NONE; 0071 97 (red crowbars read, Gate 21)"
Era. Every row carries Gate 10 E4's era fields and an XG row.
- **Safari rows:** they carry XG-042, DOC-04 row 100. Gate 8 puts that above the line with nothing in Era 1, and the gate shows none of them in Era 1.
- **Street rows:** era_1 reads as the story's (XG-092), as in Gates 14 to 18.

M-7: doc04_row 97 is set on the plain crowbar 0071 and row 136 on the tyre iron 0105, but neither row is that GDD item.

### C0 (d)
Met: yes
> E: gates/gate-19_less_lethal_tools_improvised.md L467: "Prices: SD $440, $1,720, $6,880, $26,400, $87,500; CN $470, $1,860, $7,440, $27,900, $94,000"
> E: gates/gate-06_stats_kit_rating.md L403: "Safari consumables (bait, tranquillisers, nets)"
> E: gates/gate-04_economy_model.md L498: "Its bounty is paid once per spawn; live capture pays three times (C.14)"
Numbers. I checked these by script against Gate 4 and Gate 6 G:
- **Capture bands:** 2% of the safari rifle at each grade ($25k, $100k, $400k, $1.5M, $5M), read $1 under, with a floor 25% below. Every SD and CN price sits inside its band.
- **Key-net bands:** these sit just above Gate 18 ED-362's peg (2% of the bracket's F00n per hunt).
- **Street and melee rows:** street rows sit in ED-302's S1 to S4 and melee rows in ED-290's G1 to G5.
- **Tiers:** every tier is right (CU tier 1; CP tier equals grade; KY 0, 0, 1).
- **No overlaps:** no G0 price lies inside a Capture or key-net band, and no Gate 19 price equals any of the 310 dollar amounts in Gates 13 to 18.
- **Gate 4 ranges:** the weapons range ($0 to $5M) and the store-ammo range ($1 to $500) hold. F080 and F089 are used within their ranges.

M-2 concerns the triple payout's base against Gate 4 I4. M-3 concerns the 8%-a-point wording, which needs Gate 6 B's conversion stated.

### C0 (e)
Met: yes
> E: gates/gate-19_less_lethal_tools_improvised.md L208: "WPN.LSL.0001 | Pocket contact stun gun"
> E: gates/gate-19_less_lethal_tools_improvised.md L554: "(as a kind, hyphenated) and"
Originality: as Criterion (4). No name is one I believe to be a real trademark, model name, catchphrase or franchise look, so nothing is Required under R-5. M-9 asks for the pepper-ball screen to be recorded.

### C0 (f)
Met: yes
> E: gates/gate-19_less_lethal_tools_improvised.md L472: "No hit of any row, stun, irritant, net, dart, flare or prop harms a minor or a Troop 66 scout"
> E: 00_program.md L40: "No harm to minors anywhere, and nothing on Stein Island shows or implies it"
> E: gates/gate-19_less_lethal_tools_improvised.md L540: "No row describes harm to a minor."
R-8 holds:
- No row describes harm to a minor, and no hit of any row harms a minor or a scout.
- Capture is of in-game monsters and world bosses only, never a person (ED-388).
- D1's body carry never applies to a minor or a scout (L113).
- Nothing is placed on Stein Island.
- The found arms carry no real-world making detail (ED-383).

### C0 (g)
Met: yes
> E: gates/gate-19_less_lethal_tools_improvised.md L562: "F: SB-001, SB-008, SB-073 and SB-076 carried with every Fix line"
> E: working/sandbox_idea_ledger.md L488: "add air guns, flare guns and disguised guns"
> E: sources/gdd/appendix_d_era2_sandbox_content_v1.md L139: "gives a small permanent handling bonus with that family (+5% reload or recovery)"
Ideas. The adopted ideas whose landing names Gate 19 are SB-001, SB-008, SB-073 (ledger L77) and SB-076 (ledger L80). All are carried with their Fix lines:
- **SB-073's Fix** (price the key guns; peg nets and loads to the boss; L474) is carried through ED-386 and ED-387.
- **SB-076's Fix** (add air guns, flare guns and disguised guns) is carried through the flare rows. Air guns are at Gate 14 and disguised guns at Gate 15.

SB-063 and SB-064 are named as considered, and SB-074 waits on XQ-65. No MI idea lands here through Gate 1 E or the Gate 2 addendum (I checked). The MI ideas the gate touches are used as their ledger text gives them.
- **M-4:** SB-001's bonus is reload or recovery; ED-382 makes it ready.
- **M-5:** the curio door's count is stale, and XQ-86's reason needs restating.

### C0 (h)
Met: yes
> E: gates/gate-19_less_lethal_tools_improvised.md L563: "XQ-85 to XQ-87 are working assumptions, not decided"
> E: CROSS_THREAD_QUESTIONS.md L54: "A 60 s cage window; doses and holds by kind from Gate 47"
Proposals. Nothing waiting is presented as decided:
- XQ-85 to XQ-87 are logged as Open in CROSS_THREAD_QUESTIONS.md (L52 to L54), and the gate marks them as working assumptions (L581).
- ED-382 to ED-391 are logged (decisions log L418 to L427).
- SB-074 is marked pending XQ-65.
- The flare curio and the masks are left to Rachel and to Gates 43 and 77 to 79.

### C0 (i)
Met: yes
> E: gates/gate-19_less_lethal_tools_improvised.md L564: "Gates 4, 5, 6, 7, 8, 10, 12, 13, 14, 15 and 16 read at their current versions"
> E: gates/gate-32_juice_and_consumables.md L224: "damage resistance +25%; sprint costs no stamina; Rejection effects off"
> E: gates/gate-19_less_lethal_tools_improvised.md L451: "ED-385: Stun does nothing to a Tweaker or a Juiced adult. The drones are enemy hardware with no row"
> E: gates/gate-07_player_in_era2.md L338: "An adult or a body (a downed crew member, a hostage, a kill for the trophy hall)"
Stands. The passed gates touched (1 to 12, 14 to 17, 32) still stand:
- Gate 6's slot, per-hunt price and spread are applied, not changed.
- Gate 10's codes and fields are used (slips in M-6).
- Gate 17's key rule is followed.
- Gate 7 D1's carry rows are used as written (L543).

DOC-04 rows are marked pending (R-9). Three findings are records to fix; none changes a passed rule:
- **M-1:** ED-385's stun immunity for a Juiced adult adds to Gate 32's Surge but is not linked to Gate 32 or Gate 34.
- **M-14:** the wording "left where they fall" sits beside D1's adult carry.
- **M-13:** the gate cites Gate 18 at version 2 (in review). At the commit Gate 18 is parked at version 3 (ED-392), and that change does not touch this gate.

### C0 (j)
Met: n/a
> E: gates/gate-19_less_lethal_tools_improvised.md L565: "No competition added. The Safari"
Gate 19 is a catalogue. It adds no activity with a reference Rachel named, and no competition. The safari's feel belongs to Gates 47 to 54, and the Cliffs pits' broadcast list to Gate 52. Its rows fill the Safari's Capture slot as Gate 6 D.7 defines it.

### C0 (k)
Met: yes
> E: gates/gate-19_less_lethal_tools_improvised.md L83: "no row, no source, never sold, dropped, taken, fenced or shelved"
> E: 04_decisions_log.md L23: "a scout may be knocked down or run over in play, and always gets back up unhurt"
> E: gates/gate-19_less_lethal_tools_improvised.md L566: "working assumption held (ED-391; A)"
Troop 66 appears only as an exclusion:
- Its arms, the scouts' bats included, have no row and no source.
- No row's source passes through a scout.
- A hit from any row knocks a scout down; the scout gets up unhurt, and the troop marks the player (L540).

That is XQ-11's working assumption (ED-011), applied as Gate 13 E and Gate 17 ED-350 apply it.

### C0 (l)
Met: yes
> E: gates/gate-19_less_lethal_tools_improvised.md L567: "No chore. A capture is one fight with a timed cage window"
No chores:
- Loads are a purchase per hunt, not a task.
- Props break and are left; found arms are picked up and dropped.
- Repair is a store or bay visit (Gate 6 E).
- The preparation that exists (choosing a load grade; buying a key against a Sign) is a strategic choice with a stated payoff: the catch and the triple pay.

### Required corrections
None.

### Minor findings
M-1 (C0 b, i). ED-385 (L451, L466) makes Stun do nothing to "any adult surged on Bates Juice".
- **Conflict:** passed Gate 32's Surge (L224: damage resistance +25%, no-stamina sprint, Rejection effects off) has no stun immunity. Gate 32's attempt-1 critic left taser immunity as an Optional (reviews/gate-32/findings_a1.md L524).
- **Why only Minor:** the rule is grounded in the GDD (p25, suppression and taser immunity) and logged, so it stands.
- **Gaps:** as written, it also covers a Juiced player in PvP. I's links (L486 to L496) name neither Gate 32 nor Gate 34.
- **A fix shows:** whether the immunity covers players; Gate 32's Surge named as the other side in I; the pair passed to Gate 34.

M-2 (C0 d). XQ-87 (L482) and the Criterion (5) check (L577) read the Cliffs' triple pay as three times "the kill haul". Gate 4 I4 (L498) pays the bounty once per spawn and live capture three times. A fix shows either the base named as Gate 4 I4's bounty, or the difference written into XQ-87 for Gate 52.

M-3 (K3, C0 d). L103, the CP rows (L260 to L269) and E1 (L282) say a Capture point speeds sedation by 8%, while the rows' rating_points run from 20 to 100 (Kit Rating). Gate 6 B converts gear Kit Rating at KR/10, capped at the band top. A G5 load therefore gives at most 10 points (80%), not 100. A fix states 8% per Capture rating point, after Gate 6 B's conversion.

M-4 (C0 g). ED-382 (L463) and F (L422) give a completed codex page "+5% ready". SB-001's text (Appendix D L139) is "+5% reload or recovery", and Gates 13 to 18 use recovery for melee and reload for guns. A fix shows reload or recovery by family, or gives ED-382's reason for ready.

M-5 (C0 g). The tool curios open "after all eight Curio contracts" (L242, L243).
- **Stale count:** passed Gate 14 words the door as every Curio contract of A's families (Gate 14 L74) and adds its own contract (ED-305).
- **XQ-86's reason:** a flare "rates nothing there" (L481). That reason fits the G0 tool curios this gate adds just as well. The real difference is that Gate 14's ranged curios are graded safari-slot rows.
- **A fix shows:** the door worded as Gate 14 words it, and XQ-86's reason restated.

M-6 (K1). Two schema slips:
- **Game code:** the CP rows' game value is "Safari (Gate 6 D.7)" (L164). Gate 10 A3's code is SAF (Gate 10 L104), and Gate 17 writes SAF in the same cell (Gate 17 L106).
- **FD repair:** the FD rows have repair Replace (L170) and lose 5 points of condition per repair (L244 to L250), while consumable is No. Gate 10 B3 keeps Replace for consumables and gives NONE for an item never repaired (Gate 10 L294, L295).
- **A fix shows:** SAF, and FD repair and condition loss made consistent.

M-7 (K1, C0 c). doc04_row 97 is set on the plain steel crowbar 0071, and 136 on the tyre iron 0105 (L155). Row 97 is the cartel's red crowbars, which the cell itself leaves to Gate 21. Row 136 is a story scene. Gate 10 B2 and E4 tie doc04_row to the GDD item that the row is. A fix shows NONE on both, with the cross-reference in notes.

M-8 (K3). E4 has three slips:
- **Missing pair:** no row for the medium-crush pair BT (0014) and TL (0071 to 0073, 0078).
- **L373:** says batons and martial arts share the "Same Mid parry", but the tonfa parries wide (Gate 13 L73).
- **L365:** says 0071 to 0073 "differ only in lean", while E3 (L352) gives each its own Gate 37 job.

My dominance run finds no row dominated, so no result changes. A fix adds the pair and corrects both sentences.

M-9 (K4, C0 e). K4 (L554) cites Gate 3 A2 for "pepper-ball", but A2's generic list (Gate 3 L63) holds "stun gun" only. PepperBall is a registered mark in this trade. I believe the lowercase, hyphenated kind is descriptive use, not the mark, so this does not hold the gate. A fix shows Gate 3 C1's screen for the term recorded (and the term added to A2 at Gate 3's next revision), or a rename.

M-10 (K1). Two wording slips:
- **L180** says every Gate 19 round is AMO.LSL, but the pipe gun 0106 takes AMO.HVY and the zip gun 0107 takes AMO.HGN (L174).
- **C** says ranged rows hold a damage_class (around L199), but 0106 and 0107 hold none (L249, L250).
- **A fix shows:** L180 reworded, and either a class for both rows or a note that rows firing standard rounds carry none, as in Gates 15 to 17.

M-11 (links). TL rows sell at "a hardware counter" behind T5 doors (L157; ED-391). No other gate has one, nor do C.10's or Gate 5 T5's store lists; Gates 14 to 18 sell at arms counters. A fix names the hardware counter as new in I's Gate 23 hand-off and for the map thread's site list, or sells tools at an existing counter.

M-12 (C0 a). The hour-ten line (L117) takes a first live catch with a dart pistol and a G1 load. ED-388 and L469 need the monster caged within the window, with Gate 47's winch cage. A fix puts the cage into hour ten's kit and cost.

M-13 (C0 i). L34 and L564 cite Gate 18 at version 2 (in review). At the reviewed commit Gate 18 is parked at version 3 (ED-392), and that change (the punt gun's boat classes) does not touch this gate. A fix cites version 3.

M-14 (C0 i, wording). L113 and L543 say a netted or stunned adult "is left where they fall".
- **Gate 7:** passed Gate 7 D1 (L338) lets the player carry an adult or a body (a hostage, a downed crew member), using both hands and walking only. Gate 7 C5's surgery route takes a subject alive through Gate 43's kidnap (Gate 7 L245).
- **Why only Minor:** L113's own clause, that D1's body carry never applies to a minor or a scout, and L543's statement that D1 is used as written, both show the intent: the row moves no one. Read alone, though, the phrase could lead Gate 43 to build a stunned adult who cannot be moved.
- **A fix shows:** the sentence says the row moves no one, and that D1's adult carry applies to a netted or stunned adult as written, never to a minor or a scout.

### Optional
- O-1. A modern riot shield has no row in Gate 13 or here, and is not on A's list of types with no row. Add it to that list for Gate 28.
- O-2. ED-383 drops SB-001's nail-gun conversion (no making detail). If Rachel wants it back, a found-only FD row like the pipe gun would carry it without a recipe.
- O-3. Gate 12 C lists XG-042's owners as Gates 47 to 54. Add Gate 19 when the register is next updated.
- O-4. ED-387 leaves out SB-073's member rumour lead standing in for a Sign, which Gate 17 ED-367 includes. Say whether it applies to the key nets.
- O-5. Say whether MI-025's bell trap is a capture route under ED-388's two routes.
- O-6. Gate 47 should confirm the key nets' weight against the 5 kg backpack (Gate 7 D1).

### Earlier passed gates still stand
- **Gates 1 and 2:** stand. XG-042 and XQ-11 are used; the depth layers are filled.
- **Gate 3:** stands. Every name passes; M-9 is a record.
- **Gate 4:** stands. The weapon and ammo ranges hold; M-2 is wording against I4.
- **Gate 5:** stands. T5 doors and the Poacher's rep are used.
- **Gate 6:** stands. D.7's Capture slot, G's 2% per hunt with the 25% spread, and E's repair are applied; M-3 is wording against B.
- **Gate 7:** stands. D1 is used as written and no row carries a person; M-14 is wording.
- **Gate 8:** stands. XG-042 is above the line; era_1 is the story's.
- **Gate 9:** stands. Safari co-op and visit loot cover drops.
- **Gate 10:** stands. Schema and IDs are used; M-6, M-7 and M-10 are slips.
- **Gate 11:** stands. No markers; the flare is a world light.
- **Gate 12:** stands (O-3).
- **Gates 14 to 17:** stand. Hand-offs are carried and Gate 17's key rules are followed.
- **Gate 32:** stands. ED-385 is an addition to record (M-1).
- **Parked Gates 13 and 18:** used consistently (ED-290, ED-316, ED-359, ED-362, ED-374). Gate 18's version is cited wrongly (M-13).

### What I read
- **Program files:** 00_program.md sections 2, 3 and 7. 01_roadmap.md at the commit: C0, catalogue K1 to K4, the Phase 2 preamble, entries 13 to 20 and 52.
- **The deliverable:** in full (581 lines), with my own scripts over D: row parse, field map, bands and tiers, shared prices, dominance, and the 310 dollar amounts of Gates 13 to 18.
- **Foundation gates:**
  - Gate 10: A1 to A3, B1 to B5, the D samples, E1 to E4.
  - Gate 6: B, C.6, D.7, E, G.
  - Gate 4: the F rows and I4.
  - Gate 5: T5.
  - Gate 7: D1, and C5's surgery route.
  - Gate 8: the XG rows.
  - Gate 9: A2, A3, B.
  - Gate 11: its channels.
  - Gate 12: C and the gap list.
  - Gate 3: A2, A6, C1, E1, E2.
  - cross_system_table.md.
- **Arms gates:** Gate 13 (A1 to A3, C2, C4, C6, C7, D, E). Gates 14 to 18: hand-offs, field maps and key rules. Gate 18's reports a1 and a2. Gate 17's findings_a2, for the format.
- **Gate 32:** C1, and its findings_a1.
- **Logs:**
  - 04_decisions_log.md: ED-011, ED-290, ED-302, ED-305, ED-316, ED-350, ED-359, ED-362, ED-367, ED-370, ED-374, ED-382 to ED-392.
  - CROSS_THREAD_QUESTIONS.md: XQ-85 to XQ-87.
  - Gate 1's XQ-11.
- **Working files:**
  - working/sandbox_idea_ledger.md: SB-001, SB-008, SB-063, SB-064, SB-073, SB-074, SB-076, with votes and Fix lines.
  - working/ideas_session2.md and working/session2_context.md.
  - The author brief's rule lines.
- **Repo tools:** PATHS_IN_THIS_REPO.md; tools/check_gates.py.
- **Sources:**
  - Appendix C (C.14); Appendix D (SB-001, SB-008).
  - The GDD PDF through pdftotext: Section 6, pp. 9, 11 and 25.
  - doc04_narrative_rules.md 19.4: rows 97, 100 and 136.
  - map_idea_ledger.md: MI-006, MI-007, MI-025, MI-125.

Verdict: PASS
No R-n.
M-1: ED-385's stun immunity for a Juiced adult adds to passed Gate 32's Surge with no link to Gate 32 or 34 and no word on whether it covers players.
M-2: XQ-87 and L577 read the triple pay as three times the kill haul; Gate 4 I4 pays three times the bounty.
M-3: 8% a Capture point sits beside rating_points of 20 to 100; state Gate 6 B's KR/10 conversion.
M-4: ED-382's +5% ready departs from SB-001's +5% reload or recovery without a stated reason.
M-5: "all eight Curio contracts" is stale against Gate 14's every-contract door; XQ-86's reason also fits the tool curios.
M-6: CP game value is not the A3 code SAF; FD rows pair repair Replace with 5 points lost per repair.
M-7: doc04_row 97 on 0071 and 136 on 0105 are not those rows' GDD items.
M-8: E4 lacks the medium-crush BT and TL pair; L373 (tonfa parry) and L365 (lean only) are untrue; no dominance result changes.
M-9: K4 cites Gate 3 A2 for pepper-ball, which A2 does not list; record the screen or rename.
M-10: L180's claim that every round is AMO.LSL is untrue for 0106 and 0107, which also hold no damage_class.
M-11: The hardware counter for TL rows exists in no other gate or store list; name it in the Gate 23 hand-off or use an existing counter.
M-12: Hour ten's first live catch leaves out the winch cage that ED-388 requires.
M-13: Gate 18 is cited at version 2 (in review); at the commit it is parked at version 3 (ED-392).
M-14: "left where they fall" (L113, L543) should say the row moves no one; Gate 7 D1's adult carry applies as written.
