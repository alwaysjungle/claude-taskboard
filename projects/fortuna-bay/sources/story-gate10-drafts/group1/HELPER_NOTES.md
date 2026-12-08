# HELPER_NOTES: Gate 10, group 1

Group 1: DOS-60 Cártel del Eclipse, DOS-61 BlackStone Asset Group, DOS-62 The ship's company of the MY Good Standing, DOS-63 The Stein Island garrison. Files in this folder: the four dossiers, `TX-14_menu_biographies_group1.md`, `SATIRE_ROWS_group1.md`, `CONTRIBUTIONS_AND_MECHANICS_group1.md`, `REL_EDGES_group1.md` and these notes. The scripts used to search the input are in `tools/` and were run as `python3 -I`; none writes outside this folder.

**How lines are cited.** "DOS-NN, line N" is a card's or dossier's numbered sample line, as the cards cite one another. Where a dossier cites a line of a file that has no such number, it says "file line N" (DOS-01, file line 48; DOS-02, file line 270; DOS-04, file line 151; DOS-39, file line 59; DOS-55 and DOS-56, file line 75). In these notes every other line number is a file line in `/tmp/rta/g10/input/`.

**Working names used:** Thayer (OD-02), Brightwell (OD-03), the MY Good Standing (OD-04), Paloma (OD-05), Ryo Takeda (OD-01), Russia (OD-08). "Ambrose" is final (D-88).

---

## (a) Adopted ideas that touch these factions, and declined ideas kept out

Found by searching the idea ledger (`ideas_and_critics_votes_ledger_rev540.md`) for each faction's names, its people, its items and their IDs (`tools/idea_hits.py`, `tools/idea_brief.py`), and by every idea the dossiers cite. Each row was read with its critics' "Fix".

### Adopted

| Idea | What it gives | Dossier | How the dossier carries it |
| --- | --- | --- | --- |
| I-001 | The founding table, twenty years ago | DOS-60 | The house signed in under its new name in the founding month, in a chair Thayer set (Header; Where it appears); its history begins there (Culture, What it tells itself) |
| I-008 | Ambrose pays for Dulce's funeral mass | DOS-60; TX-14; SATIRE_ROWS | Rites (the mass paid in advance, the eulogy by the house's head); the one joke it owns; Paloma's candle (Relationships); SL-06 row |
| I-014 | Each boss's going-away gift: Ambrose's engraved watch | DOS-60 | Where it appears: M-C1D-17.C1 and M-C2-06.C2 |
| I-018 | The block's trial; Dulce paid nineteen years of the island's funerals (DOS-10 proposes the deposits came from Ambrose's own pay, never through the house's books) | DOS-60 | No line. The house does not know of the deposits, and its rule 2 (a man on the books is a man the house answers for) is why they stayed off them |
| I-019 | Teller Day; its critic notes BlackStone's take-alive order | DOS-61 | Agrees: the witness is taken alive until six on Curfew Night (Culture, Rules; Agenda) |
| I-020 | BlackStone's one face: the depot commander, promoted, hunting the survivor alive until Curfew Night | DOS-61; TX-14 | Ostrander keeps every fact of his card and is the only BlackStone voice in the hunt; Esterly is never in the field and Pennock never hunts (notes (d), item 12); the Second Chance burned and its schedule read (M-C3-08.S13); TX-14 holds back the report |
| I-023 | Curfew Night's candles, read from CH-16 to CH-20 | DOS-61 | BlackStone reads the candles in the windows as its map (Where it appears, M-C3-07) |
| I-026 | Sealed on the sinking vault deck, Ambrose calls the bank and asks to have the page read | DOS-60; DOS-62 | What it holds that reaches the Reserve; Ketley's line 6; the outcomes by CH-23. DOS-62: no steward is on the vault deck when it seals (Relationships, the Regulator) |
| I-027 | Thayer offers the gun: shot, a martyr; watched, a suicide | DOS-63 | Outcomes: Thayer dies by the survivor's shot or by the poison while he watches (CH-31), as DOS-01, file line 197 |
| I-028 | The island's invoices; every guest an adult, as contracted (critic B's fix) | DOS-63; TX-14; SATIRE_ROWS | Rules 3 and 4; the waivers the beach sectors hand out while their number is pending (mechanic); SL-23 row |
| I-032 | The proof-of-life lamps stop with Thayer's pulse | DOS-63 | Agrees: the garrison stands down within the minute of the principal's death (Tremlett, line 8); no lamp is written |
| I-042 | The garrison waits for approved incident reports; approvals clear on a timer | DOS-63 (rule 2, the joke, the whole mechanic); DOS-61 and DOS-62 (nearest joke and mechanic); TX-14; SATIRE_ROWS; CONTRIBUTIONS | As the idea and its critics give it |
| I-043 | The sea battle; the Trailer Park at sea | DOS-61 | Where it appears: M-C3-09.S1 to S6, the alliance against its escorts |
| I-057 | Dulce's white jacket left on the chair | DOS-60 | Its bond: the jacket behind the L4 seal on the Eclipse's account; Dress and places |
| I-064 | The oath sworn job by job on the vault deck | DOS-60 | Ketley's /D outcome: at Ambrose's side while Dulce swears (M-C3-10.C2) |
| I-066 | The bank's phone menu in Thayer's voice; C-Note's single on hold | DOS-60 | /N and /R items: under aboard nobody answers, and Ambrose dies on hold |
| I-068 | The night manager; the envelope | DOS-60 | Ketley took the envelope to the night desk and it came back unopened (Who; Relationships, Felix Lambert; proposal for SA-01.S1) |
| I-084 | Ambrose signs the licence with Dulce's pen; the pen on the filing photograph | DOS-60 | Where it appears, M-C1D-16 and M-C2-13.C1; Relationships, Dulce |
| I-089 | Each man's filing photograph shows his wound; Dulce's is tied to declined I-067 | DOS-60 | Carried only through I-084's pen; nothing of I-067 |
| I-092 | The forfeits read aboard; the three claimants' inspectors on the dock | DOS-60 | Kind and items; SF-13 in the mechanic (its inspector forbidden to board); Ketley's Contradiction |
| I-095 | "Freezer 9. Frozen goods, one lot. Disposal by sale" | DOS-61 | The sheet is Pennock's (her Seat, proposal); Where it appears, T-RU-CO1 |
| I-098 | T-RU-PA1: BlackStone's checkpoints wave Lev through | DOS-61 | Where it appears |
| I-099 | The substitute's recital, set up at M-C2-07.S3 | DOS-62 | The recital aboard, served by the stewards; Haddow's line 2 (proposal for Gate 40) |
| I-101 | T-CT-PA2, The Barrage: blind the escorts (M-C3-09.S4) | DOS-61 | Where it appears, T-CT-PA2 and M-C3-09 |
| I-104 | SF-19, Novak's inspection; Pier 7 | DOS-61 | Where it appears (waited for on Pier 7); Relationships, Novak |
| I-106 | T-LO-PA1, Silent Decks; M-C3-09.S5 | DOS-61; DOS-62; DOS-60 | A BlackStone ship cleared in silence (DOS-61); the clan's silent boarders at the tender garage (DOS-62); nearest mechanic (DOS-60, DOS-62) |
| I-110 | The insurer's file | DOS-62 | The tender garage's shell door and the watertight doors beyond it, where CH-19 is allied |
| I-122 | Rolling Vault | DOS-60 | Nearest mechanic |
| I-123 | Each territory's arrival on Maturity Day by its outcome, feeding M-C3-09.S2 to S6 | DOS-62 | The ways aboard are read from the houses' outcomes through their own parts (CH line; mechanic) |
| I-124 | The Copper Tweakers' floodlights onto BlackStone's night-vision (M-C3-08.S12) | DOS-61 | Where it appears, M-C3-08 |
| I-126 | The Foreclosure Office: bells, leaderboard, two hundred headsets, a young man foreclosing his mother's house | DOS-61 (Culture, the joke, P-03.S1, Esterly's line 4); DOS-60 and DOS-63 (nearest joke); TX-14; SATIRE_ROWS | As given |
| I-127 | FS-13: the trailer repossessed | DOS-61 | Where it appears |
| I-129 | L-04: the gyms' foreclosure sale | DOS-61 | Where it appears, L-04.S1 |
| I-130 | W-06; the counterfeit badges (M-C3-08.S7); the passes at M-C3-11.S10 | DOS-61 (Money: the cheapest badges; Pennock's line 1; M-C3-08.S7); DOS-63 (nearest contribution, S10); SATIRE_ROWS | As given |
| I-131 | T-LI-PA1: BlackStone's boarding party (M-C3-09.S2) | DOS-61 | Where it appears |
| I-132 | T-HD-PA1, Block Tax: the collector's hand | DOS-61 | Where it appears; Relationships, the frozen houses |
| I-134 | T-LO-PA2: the shrine at night | DOS-61; REL_EDGES | The shrine foreclosed at three |
| I-137 | SF-18, Tip Line: the wrong door | DOS-61 | Ostrander's line 3 at the Mayor's campaign office (proposal that he leads the team) |
| I-141 | Midnight: nobody buys the city's paper; badges unclipped | DOS-61; DOS-60 | Rules ("work stops when the pay app does"); Esterly's line 8 is the last line before the minute, which plays without speech; Why the player...; DOS-60's BlackStone row |
| I-142 | L-05's lots; the first army at sea in repossessed furniture (M-C3-11.S15) | DOS-61 (Money, ground, L-05); DOS-63 (S15); TX-14 | As given |
| I-144 | M-C2-17: the survivor gives himself up with nothing in his hands | DOS-62 | M-C2-17.S1 to S2: searched at the stage; the police launch off the stern |
| I-145 | The TX-14 verb follows what the city has sworn | TX-14 | All four verbs are "is" and never change |
| I-146 | TX-07: the radio on Curfew Night | DOS-61 | The radio codes BlackStone as traffic (M-C3-07); its "closes the streets" yields to DOS-03 (notes (d), item 15) |
| I-151 | T-RU-CQ1: the freighters (M-C3-09.S3) | DOS-62 | The freighter laid alongside, the one way aboard the master cannot throw off (CH-17 allied) |
| I-152 | FS-10, Room Service: BlackStone's regional director checks in | DOS-61 | Esterly is that director (Contradiction; line 6); "forty years" is not used (notes (d), item 11) |
| I-155 | Twelve Points; the reserved machine | DOS-60 | Money (washed at twelve points); the nearest joke; Relationships, the Kuro-Kai |
| I-156 | M-C3-04.S2: the first street foreclosed; the polite sergeant; the piano | DOS-61 | Pennock's line 3 |
| I-160 | P-01.C1: the truck stop at four, one lifted finger, the napkin | DOS-60; CONTRIBUTIONS | Rule 6; Rites; P-01.C1; Cuevas's line 1; Ambrose's line 4 |
| I-162 | The Notary's verse from the lifeboat | DOS-60; DOS-62 | The Eclipse's verse (What it holds); the Notary leaves in a Red Lotus boat, not a crew pod (DOS-62) |
| I-167 | FS-07: the sealed box in a foreclosed house | DOS-61 | Where it appears |
| I-171 | Vance burns her file in the archive | DOS-63 | Relationships, Vance |
| I-174 | The Mayor's file: two island invoices; BlackStone paid her ads (critic's fix) | DOS-63 (Agenda; contribution); DOS-61 (Esterly's line 3, the ad buy) | As given |
| I-178 | The two burned pages; Dulce owns the two policemen on the bridge (M-C2-08) | DOS-61; DOS-60 | Esterly's line 2: two of the Mayor's officers on the bridge saw nothing. DOS-60's ledgers handed over (What it tells itself) say nothing against the two pages |
| I-185 | The second mass; the Eclipse calls for the man it swore dead; its men on the Cliffs | DOS-60 (Rites; the joke; Ketley reads the forfeit; Ambrose's line 2); DOS-61 (nearest joke) | As given |
| I-186 | W-07: the Iron Hogs; twenty-six motorcycles at twenty-five | DOS-61 (Ostrander's line 2); DOS-60 and DOS-63 (nearest mechanic and joke) | As given |
| I-187 | Dulce takes his key at the Peninsula's desk on the night of the robbery | DOS-60 | Its bond and the breach |
| I-188 | M-C3-02.C3, the Banker's receipt from Ambrose | DOS-60 (/D items; Where it appears); DOS-61 (through the wall at S2) | As given |
| I-189 | P-05: the casualty office's armband and the company flag | DOS-61 | Rites; Relationships, the Cave Emirate |
| I-191 | FS-12: the armoured car; the drivers' pension restructured | DOS-61 | Money |

Checked and found not to touch these factions: I-041, I-125 (the survivor's road to Stein Island; no garrison line needed), I-149, I-163.

### Declined, kept out

| Idea | What it was | Kept out how |
| --- | --- | --- |
| I-060 | A room of every bribe offered the Regulator, behind the archive | No such room on the island or aboard |
| I-065 | Every keeper the same face | No line; DOS-62's standing order 5 forbids any crew line that counts, describes or compares the Regulator's people |
| I-067 | Dulce never swears; Gus's signature on the filing | Not used; I-084's pen is the only filing-photograph detail |
| I-073 | The wardens vote which door to point BlackStone at | Not used; BlackStone's map is the candles (I-023) |
| I-088 | The Banker's camera flash at the Cup | Not used. "The photograph of his oath" at M-C2-13.C3 is the inventory's own part name (inventory line 358) |
| I-169 | The Regulator standing in each opened seal's doorway | Not used; what stands behind the L4 door is left to PG-03.L4 |
| I-176 | Morales weighs the crate (Rachel's No) | Not used; Pennock's scale is her own, from W-02 and SF-17 |

---

## (b) Facts the dossiers add, with the later gate that owns each; and the Gate 6 to 9 record proposals

Every fact below is a proposal decided under D-89 ("no blockers, you guys decide"): no canon file gives it, and a later gate's writer would have to read the dossier to know it. Every sample line is offered to the gate that scripts its part, as its tag gives.

### DOS-60 Cártel del Eclipse

- Size: about forty drivers and pen hands, six clerks and a dozen quiet men. Gates 49 and 72.
- Rule 4 (no colours, no house cars, nobody fires where a gardener can see him) made the whole house's since the forfeit; DOS-10, line 6 gave it to the quiet men. Gates 49 and 72.
- Rule 5: "the convoy never stops for a red light or a body" (SVC-04's words) is the road's rule since the house's second year, made by Cuevas the night his brother died. Gate 72.
- Rule 7: since the forfeit nobody from the house enters First Fortuna Trust; the house never approaches Paloma. Gates 72, 74 and 82.
- Dress: navy and plain, no rings (DOS-10's Look made the house's); drivers in work jackets with nothing on them. Gates 49 and 72; TX-14 line 3 rests on it.
- Rites: the drivers eat at the truck stop at four before every run, Ambrose alone at the counter (I-160 gives P-01.C1's morning; "every run" is ours). Gate 72.
- Promotion: Ketley given the quiet men the evening he read the forfeit aloud. Gates 43, 44 and 49.
- The house's policy of having no history before its founding month (no saint, feast, flag, dish or word from any one country's street): ruling 20 made the house's own habit. Every gate that writes the Eclipse (17, 43, 44, 49, 72, 77 to 83).
- Its pledges stand at the bottom of BlackStone's schedule with no date against them: counted among the six frozen houses and never served (notes (d), item 5). Gates 72 and 73.
- Its internal split: the desk, the road and the quiet men; the hunters hired after the founding and knowing Dulce from a photograph, the watchers older road hands who know his walk; the road lives and the desk drowns. Gates 49, 72, 77, 79, 82 and 83.
- P-01.S1: four trucks carry BlackStone's foreclosure teams from the depots to an off-ramp for a six o'clock foreclosure on the survivor's friends; Cuevas calls each exit on a radio the survivor can hear; contact at Exit Nine, the ramp at Exit Fourteen; the roof hatch over each cab; it fails if the convoy makes its ramp on time; it retries from the last exit called. Gate 72.
- P-01.S2: one scuttle valve on each boat; fails if the survivor is seen and the night men cast the loaded boats off; retries from the pen's gate; two pen hands die (Ambrose, line 5); its DONE means fewer boats at M-C3-09.S7. Gates 72 and 79.
- Curfew Night: at six the convoys carry BlackStone's teams to every front and park across the ways out: across the quay road and the cannery road at the docks (M-C3-07.S2, S3), across the avenue below the park gate in the Hood (S6), with BlackStone's dispatchers in the cabs. Gates 77 and 78.
- What it wants of the Castellanos and the Bratva: the docks quiet at the berths its quota lands at. Gate 77.
- The war stock behind the L4 seal returns to the depositor if he lives (Dulce on /D) and otherwise to the next of kin (Paloma on /N and /R); the jacket's route to Paloma is canon (M-C3-13). Gates 83 and 94.
- Era 2: the road under Cuevas runs Latin Town without a table; Latin Town is neutral to the survivor in PG-02; nobody of the house has a PG-07 conversation. Gate 94.
- Ambrose's six new lines: line 1 at the promise (Gates 12 and 72: the convoys at the depots by six on any night named, the boats want two days, BlackStone's orders in writing a day ahead); line 2 (Gate 43: the matter given to Ketley, never written down); line 3 (Gate 77: Cuevas's sister-in-law's operation); line 4 (Gate 72, P-01.C1 /R); line 5 (Gate 72: the widows paid through the year, the letters written by Ambrose himself); line 6 (Gate 80).
- Leandro "Ruedas" Cuevas, head of the runs: fifty-six; seven years driving under Dulce with Ambrose dispatching, twenty since running the road and the water; his brother out of a cab door at Exit Nine in the house's second year ("Eighteen years ago", line 3); his voice, swearing and prejudice words ("greaseballs", "commies", "zipperheads", "boy", "the boys", "fleece" for BlackStone); a driver named Danny. Lines 1, 2, 3 and 5 at Gate 72, lines 4 and 6 at Gate 77. Outcome: lives on every route; parks on Curfew Night; runs the boats by radio from the pen, ashore, on Maturity Day; runs the road in Era 2. Gates 72, 77, 79, 83 and 94.
- Ellis Ketley, the desk's envelope man and head of the quiet men: forty-one; hired in the house's fourth year; never met Dulce; carried the filing to the glass (Gate 17), read the forfeit (Gate 43), took the envelope to the night desk and drove six men without colours onto the Cliffs (Gate 44); a broken-off attempt in Latin Town on /D (line 4, Gate 49: no part, a proposal); at Ambrose's side on the vault deck (lines 5 and the /D outcome, Gate 80); drowns on the sealed deck on every route (line 6, Gate 82). His voice (the courier's words, "the addressee"), his swearing (in the car and the street, never at the table) and his prejudice without slurs.
- M-C3-04: its pledges scheduled and never served (Where it appears). Gate 73.

### DOS-61 BlackStone Asset Group

- Its leader in the city: Preston Esterly, regional director (the role is I-152's), forty-six; started at twenty-two repossessing cars at night; regional director for twelve years; renewed the carrier contract eight years ago by accepting the clause his predecessor refused; built floor eleven and put a bell on every desk; his wound (the widower's supper, at twenty-four), look (grey quarter-zip, a conference badge from another city, a wallet of hotel key cards), voice ("doors", never "home"), swearing (never to a client), prejudice ("the jungle" for the Hood, the Chinese grocer, the ninety-cent book). Gates 36, 41, 72, 73, 77, 83 and 90.
- Esterly's eight lines: 1 (Gate 36: he makes Ostrander head bailiff "from Monday, on eleven"; the bond whole at midnight); 2 (Gate 41: he begs Thayer not to call the bond, offers carriage at cost); 3 (Gate 73: the ad buy says "Clean Bay", bills to community outreach, a Chinese grocer in the second ad); 4 (Gate 72: the morning call; four hundred and six doors yesterday; Hood doors pay double through Friday); 5 (Gate 73: the Cliffs gate); 6 (Gate 90: he takes the dead guest's room by the month); 7 (Gate 77: the order "written down tonight"); 8 (Gate 83: the conference call at eleven fifty-eight). Outcome: lives on every route, never in the fight; regional director again when BlackStone returns after PG-08 (the Era 2 sandbox's, ED-030, ED-036).
- Seat: the Foreclosure Office on floor eleven of a tower in New Downtown, the director's office on twelve. Gate 72.
- Size: about six hundred contractors on Clean Bay's payroll by Curfew Night. Gates 72 and 77.
- The morning call at a quarter to nine, the day's file to the field at nine. Gate 72.
- Thursday's auctions at the Iron Cradle lots. Gates 58 and 88.
- After M-C2-08 the carrier bond stands forfeit and uncalled; Thayer never has to mention it. Gate 41.
- P-03.S1: up the stairwell at a quarter to nine, across two hundred desks to the glass office before the week's file for the survivor's friends' ground goes to the field at nine; a floor manager asks if he has an appointment; firing brings the floor's contractors to take him alive; fails if he is taken, dies or the clock reaches nine; retries from the stairwell door. P-03.C1: Ostrander strikes the friends' addresses off the week's file, initials and dates the strike, and says they go back on it on Monday. Gate 72.
- Ostrander leads the team at SF-18.S1. Gate 88. His four new lines: 1 (Gate 77: the order to clear, entered by race and sex); 2 (Gate 70: the checkpoint at mile two, "nobody laughs on an open net"); 3 (Gate 88); 4 (Gate 73: "Bates, G., spelling disputed", served again at fourteen hundred).
- Doreen Pennock, chief appraiser: fifty-seven; thirty years at pawn counters and auction yards; I-095's sheet is hers; her voice (weight and lots; never "item" or "piece"), swearing ("go fuck yourself", only at a man who argues with her scale) and prejudice ("gypped"; "a scale for every congregation"; the Chinese and the stitching). Lines: 1 (Gate 70, W-06.S1: the safe on the schedule as fixtures); 2 (Gate 69, W-02.S1's end, her van walked back into the Chosen Ones' loading bay: four hundred and twelve carats, as is; the scale goes with the lot); 3 (Gate 73); 4 (Gate 88). Lives on every route.
- BlackStone bids for the island contract every year and loses it to Palisade. Gate 81.
- The satire divided with the garrison: BlackStone is the sale (the bell, the bonus), the garrison the compliance (the approval). Gates 72 and 81.
- Added at the author's check, phase A, at other groups' request, each owned by the gate of the part it names (the requests table, below, gives every requesting file and line): the Cave Emirate contract's terms and the Powderkeg Quarter's deed on completion as BlackStone certifies it; the ranks below the head bailiff (commanders in command posts and vans, field officers, sergeants, the bailiff named on the order as the foreclosure officer); paper served on a unit to legal before it moves; the dispatch desk, the tip line's queue at nine and Order Nine's patrols; the patrol sent on a tip against the Mayor's own warden; the truce kept at a scout's table; its own convoy trucks between the fronts, as roadblocks and as a checkpoint's barrier truck; the chase car while it is on the job; the repo wreckers (IND-15); the appraisers' scanners; the lot guards and the auctioneers; the city's discards, sent to its lots; a parish's pews at Thursday's auction (I-142); the volunteers' liaison, the list at six and the sign-up photographs; the Clean Bay pay office; the notices as the bank's paper; its parts in L-01, L-02, L-06, W-10, FS-18, P-04, P-07, SF-14 and on the wildcards' fronts (M-C3-08.S1 to S11); Pennock's line 2 set at W-02.S1's end.

### DOS-62 The ship's company of the MY Good Standing

- Size: a hundred and eighty; forty on the bridge and deck, thirty in the engine room, twenty in the galley, ninety in the interior, sixty of whom are the ship's security in stewards' white jackets. Gate 79.
- The master's six standing orders: position kept, never helmed, not at full ahead since her trials; weapons left at the stage, cleaned and returned there; nothing alongside but her own tender (the police launch lies off the stern, Gate 48); guests keep to guest spaces, the crew passages are the company's; since M-C2-09.S2 nobody goes below the main deck and nobody looks at the Regulator, and no crew line ever counts, describes or compares his people (Gates 41, 80 and 81); nobody aboard lives in the city. Gates 79 and 80.
- The hourly safety call on the open channel, its words ("Securite, securite, securite. Motor yacht Good Standing, on station over the Trench...", "Position unchanged"), logged every watch and piped into the owner's study, which has no clock. Gate 79, and any gate that plays the open marine channel.
- Breakfast at six on the aft deck, one place at a table for twelve, the city's paper folded to the municipal bond prices. Gate 79 (and Gate 12 for any SA-09 scene aboard).
- Pay by passport from a crewing agency's scale; the delegates' tips pooled by the chief steward and paid out on the same scale. Gate 79.
- White mess jackets cut to carry a carbine under the left arm. Gate 79.
- Punishment: put off at the city's harbour steps with a passport and a month's pay at its rate. Gate 79.
- On recital days the stewards serve the delegates, and the silver is counted after each house leaves. Gates 40 and 41.
- M-C3-09.S8: the pods' wash thrown on anything alongside, a pulse the player times; the climb under hoses and rifles; the fight through the guest decks and the crew passages behind them; the six ways aboard (the davit rows in every state; the stern stage, CH-18; the tender garage, CH-19; the freighter, CH-17; a pilot ladder from a pilot boat, CH-16; every corner crew's boat at once, CH-20); each survivor's approach; retry from the start with the boat alongside. Gate 79.
- M-C3-09.C1 ends at the stairs to the vault deck; the stewards do not follow, by order 5. Gates 79 and 80.
- M-C3-10.S5: the helideck crew log one passenger, the owner. Gate 80.
- M-C3-11.C1: no steward goes below to the houses kept aboard. Gate 81.
- The BSV Fiduciary (SEA-35) backs onto her quarter at the boarding and shoves her eleven metres off station; two deckhands die at the starboard davits. Gate 79.
- The tender kills its lights at four hundred metres on the night of the seat (Gate 45); her head brought round to two-seven-five so the coast is behind the cameras at M-C3-04.S1 (Gate 73).
- Captain Edmund Ashcombe, master: sixty-three; twenty-six years master of dynamic-positioning ships; his wound (a mayday answered off station, six fishermen saved, the cable parted, four years without a command); look, voice ("the coast", "below", never "the Banker"), swearing (only when the position changes), prejudice (the rate by passport; "Manila rate on the hoses, the English rate on this bridge"; Ryo taken for Japanese). Lines: 1 (Gate 45), 2 (Gate 48), 3 (Gate 73), 4 (Gate 41), 5, 6 and 7 (Gate 79), 8 (Gate 83). He goes down on the bridge on every route. Gates 82 and 83.
- Clive Haddow, chief steward: fifty-five; born in a walk-up in Old Downtown, a ship's purser's son; went to sea at nineteen; has run the interior since the owner moved aboard; his voice (third person, by house, in the passive; "the Banker", the guests' word), swearing (to guests' faces, inside the formula), prejudice ("the darkies", his mother's word; his silver book by nation). Lines: 1 (Gate 45), 2 (Gate 40), 3 (Gate 79), 4 (Gate 83). Lives, in the first pod away. Gate 83.
- Era 2: the company no longer exists; its survivors are ashore, owed by a dead man; no PG-07 part, no PG-02 or PG-03 row. Gate 94.

### DOS-63 The Stein Island garrison

- Whose garrison: Palisade Assurance's, not BlackStone's, for four reasons (SL-23's "the people who pay them less"; Thayer will not let the carrier whose lie he holds guard the archive that holds it; the guests will not be guarded by the company foreclosing the city on television; the satire divides). Gates 81 and 82.
- Size: about two hundred and forty; sixty on the airstrip, thirty at the battery, seventy in the garrison block, sixty on the villas and the archive's perimeter, a compliance cell of twenty. Gate 81.
- The statement of work's six rules; rule 6, the contract terminates on the death of the principal. Gates 81 and 82.
- The operations room and its approvals board (PENDING, APPROVED); the morning stand-up; the weekly timed approvals drill, written up if it clears too fast; tan field shirts with no insignia and a number on every sleeve; no bonus, a deduction for every late report; promotion by a clean audit; the call sign "Stein Ops". Gate 81.
- The mechanic: a number for each sector; the garrison's net heard on every captured set; the battery's approval clearing first puts missiles into the boats, a fail; taking the operations room freezes every pending approval; the villas are client property and the safe way to the archive's outer door if taken slowly; waivers on the beach. Gate 81.
- It vets every name on the island's eleven-page invitation and processes through only the guests the island flies. Gates 23 and 82.
- The principal's aircraft down at eleven-forty; one pax on the manifest, two off the aircraft; the second logged as the client's own, unarmed, approved, never asked about. Gates 81 and 82.
- Judith Tremlett, detachment commander: fifty-six; twenty years in uniform (military police, then rules of engagement for checkpoints) and eleven in contracts; wrote the island's security plan and its approval procedure; three renewals; her wound (an inquiry after a contractor fired without authority); look (the statement of work in a map case); voice ("engage", "pax", "the mainland", "the lead trespasser"); swearing (only at her own people and paperwork); prejudice ("spooks"; "the homosexual element"). Lines 1 to 7, Gate 81; line 8, Gate 82; she never meets the survivor face to face. Era 2: by the runway, invoicing the quarter to a dead principal. Gate 83.
- Gavin Sorley, duty approvals officer: thirty-four; eight years a county permits examiner; his "correction" on the recorded net; "white trash on pension plans"; the queue at eleven thousand tickets (line 3). Lines 1 to 4, Gate 81; Era 2, Gate 83.
- Dwyer, the contractor who fires on the strip without a number (Tremlett, line 2; Sorley, line 1). Gate 81.
- The manifest office at the archive's outer door. Gate 82.
- Added at the author's check, phase A, at other groups' request (the requests table, below): who signs an incident report, and that nothing more is signed once the officers are taken; the queue as Palisade's own, its terminals with no login, the beach's guard hut; the villa round, and the work order a guest's call raises; the island's layout (the beach and its floodlights, the runway's three posts and tower, the aprons' tugs and fuel bowsers, the battery's wire and gate, the guest wing with its desk, itinerary, side door into the archive's outer room and compliance alarm); the garrison's fire at M-C3-11.S5, S6, S9 and S10. Gate 81.

### Group files

- TX-14: the four unlock parts (M-C1D-16.S1; M-C3-04.C1; M-C2-13.S1; M-C3-11.S1) and the sixteen lines are this gate's own (TX-14).
- REL_EDGES and CONTRIBUTIONS repeat the dossiers' facts and add none.

### Record proposals that name Gate 10 or these dossiers, and how each was taken up

| Record, line | What it proposes | Taken up |
| --- | --- | --- |
| Gate 6, 96 | I-042: the island run like a compliance department; the landing Gate 81's | Accepted: DOS-63's whole mechanic |
| Gate 6, 104 | BlackStone's Clean Bay work in SF-19, FS-13, L-04, W-06 and L-05, under the Mayor's orders | Accepted: DOS-61, Where it appears |
| Gate 6, 155 and 186 | The promise to Ambrose aboard, the week before Clean Bay: a part under SA-09 for Gate 12; the three terms and nothing added | Accepted without an ID: DOS-60 (Ambrose's line 1 adds no term) and DOS-62 (Where it appears) cite it as "no part; Gate 6 record, proposal 2" |
| Gate 6, 171 | Thayer has lived aboard for years and goes ashore as rarely as business allows (Gate 10, DOS-62) | Accepted: DOS-62, Agenda and Rites (the study, the breakfast) |
| Gate 6, 209 (and 514) | The Krane count: sixteen aboard from the eve; one field Krane leaves with the Banker (Gate 10, DOS-62) | Accepted: DOS-62's order 5 (no crew line counts or describes them); the helideck logs one passenger; DOS-63's Tremlett logs the second as the client's own and never asks |
| Gate 6, 228 | Each held item's account: Dulce's jacket on the Eclipse's account, Paloma next of kin (names Gate 10 for DOS-79) | Its Eclipse half carried in DOS-60's bond section and the war stock's route (notes (d), item 6) |
| Gate 6, 243 and 244 | The renamed programmes; on Curfew Night the Mayor's order empties the streets and nothing else; BlackStone raises the bridges where Gate 78 raises them | Accepted: DOS-61, Resources |
| Gate 6, 272 | BlackStone through the brownstone's wall by ten past nine | Agrees: DOS-61, M-C3-02.S2 |
| Gate 6, 273 | Vance's name on the island's manifest (Gates 81 and 82) | Accepted: DOS-63, Agenda and Relationships |
| Gate 6, 296 | The Terrarium's east airlock jams under BlackStone's charge (Gate 73) | Agrees; not restated |
| Gate 6, 397 and 398 | Every guest an adult; the joke is the paperwork; Gill Bates never on the island | Accepted: DOS-63, rule 4; no line places Bates there |
| Gate 6, 426 ((d) 18) | The island's aircraft has no roster entry | Accepted: DOS-63 names it by kind and owner |
| Gate 6, 168, 173, 188, 207, 214, 220, 287, 290, 304, 415, 428 | Name Gate 10 for DOS-77, DOS-79, DOS-87, DOS-90 or the ledger rows SL-09, SL-10, SL-20 | Other groups'; not taken up |
| Gate 7 | No line names Gate 10 or DOS-60 to DOS-63. Lines 180 (I-160), 199 (I-185), 241 (I-020), 250 (I-042), 280 (I-142) and 629 (DOC-04 22.2) touch these factions | All agree |
| Gate 8, 236 | The jacket on the Eclipse's account | Agrees |
| Gate 8, 238 | The source of nineteen years of funerals is DOS-10's deposits | Agrees: DOS-60 keeps them off the house's books ((a), I-018) |
| Gate 8, 255 to 281 | DOS-10's facts with their gates (the desk on the Marina; no word with Paloma since the founding month; P-01.C1 /D after M-C3-06) | Kept: DOS-60's leader section and P-01.C1 |
| Gate 8, 387, 403, 422 | Petrak's map goes grey; Vera buys the hill's walls; Morales refuses BlackStone the log (no parts; Gate 73) | Agree; no part, so not in Where it appears |
| Gate 8, 474 ((d) 5) | Whether the recital reads the Eclipse's depositor aloud | DOS-60: recited by the house's name; the page read aloud once, by Paloma to Ambrose (M-C3-12.S5) |
| Gate 8, 480 ((d) 6) | What the L4 seal returns on the Eclipse's account | DOS-60's war-stock proposal |
| Gate 8, 501 ((d) 21) and 568 | BlackStone the Club's only client after W-03; its officers at the customs house and dining room are proposals | DOS-61 lists W-03 as spoken of and adds no officers there |
| Gate 8, 752 | Shep filled in the island's eleven-page invitation; no manifest carries his name (Gates 23 and 82) | Accepted: DOS-63 vets the invitation and never flew him |
| Gate 8, 924 | BlackStone comes through the wall at M-C3-02.S2 | Agrees |
| Gate 8, 1088, 1166, 1277 | BlackStone's date for C-Note's body; it came for the witness and not for the council | Agree: DOS-61, M-C2-16.S1 and M-C3-02.C4 |
| Gate 8, 1548 | Pops under the car when BlackStone's men come through the door (CH-24) | Accepted: DOS-61, M-C3-24 |
| Gate 8, 2094 to 2108 (DOS-36's proposals) | 2 his past (Gate 10, DOS-61); 5 head bailiff and the commander on the road (Gate 10, DOS-61); 13 race-first boxes, "hajjis", "the bachelors at the Palazzo" (Gate 10); 9 his voice on the net at six; 10 the schedule read from a patrol boat; 11 ashore on Maturity Day; 12 his last report at midnight; 14 never swears; 15 his look | 2, 5 and 13 accepted in Ostrander's section, his lines 1 and 3 and P-03.C1; 9 is his line 1; 10 is M-C3-08.S13 in Where it appears; 11, 12, 14 and 15 kept; 1, 3, 4, 6, 7 and 8 agree |
| Gate 8, 2225 ((d) 7) | SL-13's radio name for Latin Town | Not repeated anywhere (ruling 20) |
| Gate 8, 2226 ((d) 8), 2271, 2281 | The head bailiff and the commander on the road are DOS-36; BlackStone's regional director in FS-10, its patrol boats, the Cave Emirate's contract | Accepted: Esterly is the regional director; SEA-34; SL-38 |
| Gate 8, 2462, 2468 | BlackStone bought Novak's books; SF-19.C2's appraisers in SVC-03 take everything but the jacket | Accepted: DOS-61, Relationships, Novak |
| Gate 8, 2553 | No BlackStone SUV in the roster; the appraisers come in SVC-03 | Accepted: SVC-03 only |
| Gate 8, 573, 923, 932, 933, 2085, 2127, 2135, 2142, 2152, 2211, 2272, 2273, 2282 to 2285 | Name Gate 10 for DOS-64, DOS-73, DOS-88, DOS-89, DOS-91 | Other groups'; not taken up |
| Gate 9, 428 and 429 | Ambrose's "bombs and hooks"; its convoys work Curfew Night | Agrees: DOS-60, Relationships and M-C3-07 |
| Gate 9, 435 | Each house's view of the Castellanos and the Bratva | Taken up: DOS-60's relationship row, Ambrose's line 6, Cuevas's line 4 |
| Gate 9, 439 | Whether the convoys reach the docks on Curfew Night | Yes: across the quay road and the cannery road (Cuevas, line 4) |
| Gate 9, 476 and 644 | I-092's claimants: the Eclipse, the Crown, the Kuro-Kai | Agrees: SF-13 |
| Gate 9, 590 and 680 | "They keep the letter of every promise and sell the rest" is Ambrose's opinion; "would have taken fourteen and signed for twelve" | Kept: Ambrose's line 4 says it as his own; DOS-60, Relationships |
| Gate 9, 682 | BlackStone: SEA-34, the Fiduciary (SEA-35), the report, Clean Bay's foreclosures (M-C3-04, M-C3-24), midnight | Accepted; M-C3-24 added to Where it appears |
| Gate 9, 234, 244, 251, 280, 289, 290, 293 | BlackStone in the Castellano and Bratva chains: the stranger for PA; T-LI-CO1.C1's appraisers; T-LI-PA1.S1's boats without lights; T-RU-PA's checkpoints; T-RU-CO1.C1's tags; T-RU-CO2.S1's refrigerated truck at midnight for "one lot"; T-RU-TO2.S1's pier gate | Accepted: DOS-61, Where it appears |
| Gate 9, 517, 551, 568, 798 | The opera hall foreclosed in Clean Bay's first week; the clan's brokerage placed the ship's cover; the shrine foreclosed; the orange valuation stickers | Accepted: DOS-61 (T-CT-CO1.C1, T-LO-PA2.S1, Dress and kit, T-HD-E.S1) and DOS-62 (the Kuro-Kai row; the tender garage) |
| Gate 9, 902 ((d) 6) and 985 | Whether DOS-60 uses DOM-18; DOS-61's stickers and the collector's hand | DOS-60 uses no DOM-18 (Resources); DOS-61 takes both |
| Gate 9, 961 | Ruling 20 for names | Followed for Cuevas ((f)) |
| Gate 9, 972 | The Eclipse hunts Dulce in Latin Town to the end | Agrees: DOS-60, /D |
| Gate 9, 381, 431, 440, 683, 684, 903, 975 | Name Gate 10 for DOS-64, DOS-69, DOS-74, DOS-85 | Other groups'; not taken up |

---

## (c) The author's limit, lines hesitated over, and the Rachel review log

**Entry 20.** No line in the four dossiers, TX-14 or the satire rows writes the n-word or the anti-gay slur beginning with f. No line was written with a stand-in for either. The places nearest the limit, each the speaker's own word as his or her voice section gives it, are listed so Rachel can rule on them:

- Cuevas's "boy" (his Prejudice section; the /N outcome, where he calls C-Note "boy" to the drivers) and "the boys" (line 6): his word for a Black man under fifty, from the docks. If Rachel reads either place as one that calls for the n-word, "boy" and "the boys" are the words he reaches for next, and these are the places.
- Tremlett's "the homosexual element" (line 4): the old regulations' phrase, her own register. If Rachel reads the line as calling for the f-slur, this is the place and the phrase.
- Haddow's "the darkies" (line 2) is his mother's word, which he believes is the courteous one; it is not in place of another word.

**Lines hesitated over, written as they should be:**

- DOS-60: Cuevas, line 4 ("greaseballs", "commies"), line 5 ("zipperhead"), line 6 ("the boys" on the roofs). Ketley, line 3 ("men from somewhere else" for the gardeners) and line 5 (the Chinese "keep it all in a head"). Ambrose, line 3 ("They buy from us on thirty days and call it a neighborhood economy") and line 6 (the Italians' hands, the Russians' feet).
- DOS-61: Esterly, line 3 ("Nobody argues with a Chinese grocer"), line 4 ("the jungle"; Hood doors pay double), line 5 (the Cliffs and the Iron Cradle), line 7 (anybody "close enough to be in the photograph" written down with him on Curfew Night: nothing names or implies a minor). Pennock, line 1 ("the Chinese make the stitching too") and line 2 ("gypped"; "a scale for every congregation", the faith prejudice, aimed at the Diamond District of W-02). Ostrander, line 1 (occupants entered "by race and sex"; "age" was taken out of the form's fields so that no line implies a minor among the cleared) and line 3 (the race-first box), both as DOS-36 gives his register; line 4 (Gill Bates, a parody under his own name, at the Terrarium only, with no real person's words).
- DOS-62: Ashcombe, line 2 ("The Japanese build the best ships afloat and can't sit still in one") and line 5 ("Manila rate on the hoses, the English rate on this bridge"). Haddow, line 2 ("The Crown's darkies take their coffee black").
- DOS-63: Tremlett, line 3 ("spooks") and line 4 ("the homosexual element"). Sorley, line 2 ("white trash on pension plans").

**Review log entries that touch these factions** (`rachel_review_log_rev39.md`):

| Entry | What it is | How the dossiers answer it, or what stays for Rachel |
| --- | --- | --- |
| 3 | No minor harmed anywhere; Stein Island's wording | DOS-63, rule 4 (every guest an adult, as contracted); Ostrander's line 1 has no age field. The wording stays open for Rachel |
| 20 | Rule 13 and the author's limit | Answered above; open for Rachel's review of the places listed |
| 25 | DOS-03's Curfew Night line; the bridges off her order | DOS-61 uses DOS-03's words: her order "empties the streets at six and does nothing else", and BlackStone raises the bridges where Gate 78 raises them. The entry stays open for Rachel |
| 42 | DOS-08, line 22: "every chink in that convoy" | That convoy is the Notary's motorcade at M-C2-07.S1, not the Eclipse's; nothing in group 1 turns on it. Cuevas's "zipperheads" is his own word |
| 47 | DOS-16, line 2: every house pays its quota through Morales's office ("coons") | DOS-60's quota, never fined, agrees with DOS-16; the line stays Rachel's |
| 54 | Gate 8 group A, DOS-10 to DOS-16, each line in full | DOS-60 keeps Ambrose's register exactly (no swearing; administrative contempt) and his six new lines carry prejudice in it (lines 3 and 6). Stays for Rachel |
| 58 | Gate 8 group E: DOS-36's race-first boxes and "hajjis" | DOS-61 keeps them as the card gives them (Ostrander, lines 1 and 3; P-03.C1's first box). Stays for Rachel |
| 60 | Six canon names stay, BlackStone among them; the sandbox's alternatives if a change is wanted | DOS-61 keeps BlackStone; "Slatehouse Asset Group" stays Rachel's call (DOC-04 19.5) |

---

## (d) Contradictions and gaps found in the canon files, and how each was handled

1. **The yacht's year.** `vehicle_roster_v3.txt` lines 270 and 477 give SEA-28 the year 2024, and line 136 gives DOM-18 2025; DOS-55, file line 75 gives "Nineteen years of its boatmen carrying the Notary aboard for every recital", and the spine's Chapter 2 table has the ship standing off the harbour mouth "since the first scene of the game". *Handled:* no file of group 1 states a year for the ship; DOS-62 follows DOS-55.
2. **Twenty and nineteen years.** The spine counts twenty from the founding (lines 21 and 37) and nineteen for Dulce's sentence and Ambrose's wait (lines 49 and 59); DOS-10 (file lines 13 and 25), DOS-32 (line 8) and the bible's sorting test (`doc05_tone_and_voice_bible_rev153.md` line 586) use nineteen. Canon never says how long the game's present lasts. *Handled:* the dossiers read the present as running from the nineteenth year (Dulce's release) to the twentieth (Maturity Day), and every Chapter 3 line counts from the twentieth year (Ketley, line 5; Cuevas's Who, "the twenty since", and his lines 3 and 6).
3. **The depot's ID in the group brief.** `h1/BRIEF.md` line 8 gives "the depot (M-C2-13 to M-C2-20)"; the depot is M-C2-01 (inventory; spine §3). *Handled:* DOS-61 cites the depot as M-C2-01 and lists every part of M-C2-13 to M-C2-20 where BlackStone appears (M-C2-16.S1).
4. **Section O's name for the Eclipse's ground.** `inventory_checks_rev245.md` line 927 (baseline L-10, Latin Town) uses a word that points to one country. *Handled:* DOS-60's Ground line gives the rest of the row and leaves the word out under ruling 20; the word is not repeated here. The same holds for SL-13's radio name for Latin Town (`doc05_satire_ledger_rev99.md` line 41; Gate 8 record line 2225), which no line repeats.
5. **Six frozen houses and the promise.** The spine has BlackStone "foreclosing on six frozen houses" (line 114) and promises Ambrose that "BlackStone will not foreclose on him" (line 120). *Handled:* the Eclipse's pledges stand at the bottom of BlackStone's schedule with no date against them: counted among the six, never served (DOS-60, For or against; DOS-61, Relationships; proposal for Gates 72 and 73).
6. **The L4 war stock.** Gate 6 record line 228 puts each house's war stock on its own account and Dulce's jacket on the Eclipse's; Gate 8 record line 480 leaves open who receives the Eclipse's stock. *Handled:* DOS-60 proposes the depositor if he lives, else the next of kin, for Gates 83 and 94.
7. **DOM-18's owner.** The roster gives DOM-18 to "Latin Town Cartel / Chinchilla Kings" (lines 136 and 351); Gate 9 record line 902 ((d) 6) gives it to the Kings. *Handled:* no DOM-18 is the Eclipse's (DOS-60, Resources).
8. **"Diplomatic immunity".** Baseline F-05 (`canon_baseline_B10_rev189.md` line 229) gives the Eclipse "corrupt diplomatic immunity". *Handled:* not used: a diplomat stands for a nation, which ruling 20 forbids for the Eclipse.
9. **Vehicles whose in-world names carry real designations.** AIR-16, AIR-17, AIR-21, IND-04, IND-15 and SVC-03 (roster lines 204, 205, 209, 244, 255 and 283) have in-world names that keep a real make's or model's designation. *Handled:* each is cited by roster ID only. SEA-22's maker and in-world name ("Cártel Jungle Yard", "El Fantasma") and its "built in the mangroves" (roster lines 236 and 471) would point the Eclipse toward one region; DOS-60 calls the boats semi-submersibles, cites SEA-22 and uses only its "rides awash", "shows nothing on radar" and "one scuttle valve".
10. **The island's aircraft has no roster row** (Gate 6 record line 426). *Handled:* named by kind and owner (DOS-63, Resources).
11. **I-152's "forty years".** The idea's text has the Peninsula's oldest guest killing "for forty years"; its critic's fix reads "nineteen years of peace (spine), not forty killing". *Handled:* DOS-61 gives no number for the guest (Esterly's line 6 tag says only "its oldest guest carried down that morning").
12. **I-020's "one face".** The idea gives BlackStone one face; DOS-61 adds a director and an appraiser. *Handled:* Ostrander remains the only BlackStone face in the hunt and the response; Esterly works from floor twelve, his car and the phone, Pennock from the lots and the vans.
13. **The garrison's guests and the label.** The spine (Chapter 3, Stein Island) says the label's executives "brag about an invitation"; Gate 8 record line 752 and DOS-19 (file line 126) say no manifest carries Shep's name. *Handled:* DOS-63 says the garrison vetted every invited name and processed only those the island flew, and that the man who runs the label was never flown.
14. **BlackStone's biography unlock.** BlackStone is on screen from the depot in Chapter 1, and its menu lines are true only from Clean Bay. *Handled:* TX-14 unlocks it at M-C3-04.C1, the first part by which every one of its lines has been shown.
15. **I-146 and DOS-03 on the streets.** I-146 says "the Mayor's order closes the streets"; DOS-03 (Gate 6, file line 40) says her order "empties the streets at six and does nothing else". *Handled:* DOS-61 uses DOS-03's words; I-146 is used only for the radio.
16. **Ostrander's title in Chapter 2.** DOS-36 says he is "depot commander" on the radio in Chapter 2 and "head bailiff" in Chapter 3, and that he is promoted in Chapter 2 after M-C2-03.S1 (file line 116). *Handled:* Esterly promotes him "from Monday" at M-C2-03.S1 (line 1); no group 1 line has him on the radio again before Chapter 3.

---

## (e) Counts

**Sample lines per speaker** (new lines written here):

| Dossier | Speaker | Lines |
| --- | --- | --- |
| DOS-60 | Ambrose (DOS-10, carded) | 6 |
| DOS-60 | Leandro "Ruedas" Cuevas | 6 |
| DOS-60 | Ellis Ketley | 6 |
| DOS-61 | Preston Esterly | 8 |
| DOS-61 | Neil Ostrander (DOS-36, carded) | 4 |
| DOS-61 | Doreen Pennock | 4 |
| DOS-62 | Captain Edmund Ashcombe | 8 |
| DOS-62 | Clive Haddow | 4 |
| DOS-63 | Judith Tremlett | 8 |
| DOS-63 | Gavin Sorley | 4 |
| | **Total** | **58** |

**Biographies (TX-14):** four, four lines each. Lines written in both tenses: 0. Budgets: Cártel del Eclipse 4; BlackStone Asset Group 4; the ship's company of the MY Good Standing 4; the Stein Island garrison 4. Group total: 16.

**Word counts** (`wc -w`, after the author's check, phase A): DOS-60 7,581; DOS-61 7,481; DOS-62 7,087; DOS-63 5,895 (before it: 7,511; 6,189; 7,043; 5,259). The brief's figures are about 4,000 to 6,000 for the Eclipse and about 1,800 to 3,000 for a standard dossier; all four run over them.

---

## (f) Names given, and what was searched

Each first name and surname was searched in every input file, whole word and case-blind (`tools/name_search.py`), and by prefix for names a player could confuse. Every final name has no hit.

| Name | Who | Searched and cleared |
| --- | --- | --- |
| Leandro "Ruedas" Cuevas | DOS-60, head of the runs | Leandro, Cuevas, Ruedas: 0 hits; prefixes "Lea", "Cue", "Rued". Ruling 20: each is used across many Spanish-speaking countries and none points to one, as the Gate 9 record (line 961) reads such names. Set aside: Anselmo, Teodoro, Vidal, Saavedra, Benavides, Lazaro, "Wheels" |
| Ellis Ketley | DOS-60, the envelope man | 0 hits; prefixes "Ket", "Kel". Renamed the garrison commander away from "Kellaway" so the two are not confused |
| Danny | A driver addressed in Cuevas's line 1 | 0 hits; checked against Dante "Cobalt" Reyes (DOS-42) |
| Preston Esterly | DOS-61, regional director | 0 hits; prefixes "Pres", "Est", "Easter". Replaces "Reid", which sounds like the Black Cats' "Brother Amos Reed" (ledger line 118). Set aside: Trent ("the Trench"; "Tren"), Darren (Darnell Whitlock, DOS-40), Grant, Royce, Malcolm, Lionel |
| Doreen Pennock | DOS-61, chief appraiser | 0 hits; prefixes "Dor", "Penn". Replaces "Lorna", whose initials and first syllable match Detective Lorraine "Lo" Pike (DOS-47), also in Gate 88; replaced "Haskett" earlier, too close to canon Haskins. Set aside: Velma, Wanda, Edna, Irene (famous fictional characters), Glenda, Rhoda, Pellow (too close to Pennock), Mabbott (Mabry is canon) |
| Captain Edmund Ashcombe | DOS-62, master | 0 hits; prefixes "Edm", "Ashc". Set aside: Lattimore, Prosser, Tisdale, Fairlie |
| Clive Haddow | DOS-62, chief steward | 0 hits; prefixes "Cli", "Hadd". Replaces "Dunmore", too close to Hollis Dunn (DOS-24) and to Dulce. Set aside: Hollis, Drury, Pettifer |
| Judith Tremlett | DOS-63, detachment commander | 0 hits; prefixes "Jud", "Trem". Replaces "Kellaway", too close to Ketley. Set aside: Celia, Ruth, Ormerod (Ortega is canon), Yelland (Yesi is canon), Treloar |
| Gavin Sorley | DOS-63, duty approvals officer | 0 hits; prefixes "Gav", "Sorl" |
| Dwyer | DOS-63, the contractor who fires without a number | 0 hits; prefix "Dwy" |
| Palisade Assurance | DOS-63, the garrison's contractor | 0 hits; prefix "Palis". Set aside: Bastion, Rampart, Bulwark, Halcyon, Quorum, Cordon |
| Exit Nine, Exit Fourteen | DOS-60, Beltway exits | Not names of people; no canon Beltway exit numbers conflict |

Other names searched and set aside during drafting: Desmond, Varney, Garnet, Oakes, Eli, Elias, Tredwell, Mossop, Gedge, Fearnley, Mallender, Hesketh, Rutter, Sallow, Gisby. Esterly and Ostrander share "st"; they were kept because the first names and the jobs differ.

---

## (g) Facts stated about other groups' factions, with their canon sources; facts needed from other groups

### Stated, each from canon

| Faction (group) | Fact in a group 1 file | Canon source |
| --- | --- | --- |
| The F.B.P.D. and the Precinct (2, DOS-64) | The police walk in front of BlackStone at police rates (forty dollars an hour against four hundred) | P-02; DOS-36, line 5; spine §4 |
| The F.B.P.D. (2, DOS-64) | Two of the Mayor's officers on the bridge at M-C2-08 saw nothing | I-178 |
| The F.B.P.D. (2, DOS-64) | Their launch at M-C2-17.S2; a boat ride billed as six | M-C2-17; DOS-51, line 1 |
| The F.B.P.D. (2, DOS-64) | The polite sergeant at the first street foreclosed | I-156 |
| The Cave Emirate (2, DOS-68) | BlackStone's contract against the Diamond District; "hajjis"; the casualty office's flag | P-05; SL-38; DOS-36; I-189 |
| First Fortuna Trust (3, DOS-90) | Where the page is kept; the phone menu and hold music; Ambrose's call | Spine §1, §4; DOS-11; I-026; I-066 |
| Bates Corporate Security and Gill Bates (3, DOS-87) | Bates at the Terrarium's gate, his name with one L | M-C3-05.S1; DOS-05, lines 7 and 8 |
| The label (3, DOS-89) | Its executives brag about an invitation; the man who runs it filled in the form and was never flown | Spine §4; DOS-19, line 3; Gate 8 record line 752 |
| The G-Mafia (4, DOS-69) | They read the archive's books at M-C3-11.S9 | Inventory, M-C3-11.S9 |
| The Sneakerheads (4, DOS-70) | Hype Row's back room at W-06.S1; their fakes better than BlackStone's badges; their passes at M-C3-11.S10 | W-06; I-130 |
| The Black Cats (4, DOS-71) | Old men on the villa roofs at M-C3-11.S5 | Inventory, M-C3-11.S5; F-10; SL-27 |
| The Chosen Ones (4, DOS-72) | BlackStone's appraisers against them in the Diamond District at W-02.S1 | W-02 |
| The Peninsula Club (5, DOS-73) | Its killers take the garrison's officers in their quarters at S7; the officers sleep in the second building on the left; its oldest guest carried down at FS-10.S1; BlackStone its only client after W-03 | Inventory, M-C3-11.S7; DOS-49, line 9; I-152; inventory line 717 |
| The Iron Hogs (5, DOS-75) | Twenty-six motorcycles at exactly twenty-five at the checkpoint; their motions; the runway vote at S11; FS-12's armoured car | W-07; I-186; SL-30; I-191 |
| The Trailer Park (5, DOS-76) | The restraining order served on the battery at S12; FS-13's trailer | I-042; W-08; I-127 |
| The Billionaire Apex Club (5, DOS-79) | Its members know the island as guests (S14); the Cliffs foreclosed at M-C3-05 | Inventory, M-C3-11.S14; spine §4 |
| The first army (6, DOS-80 to DOS-84) | The Copper Tweakers' floodlights onto BlackStone's night-vision; the LARPers and the Rugpull Boyz at S15; the gyms' sale; the lots | I-124; I-042; L-04 and I-129; L-05 and I-142 |
| The racing crews (6, DOS-85) | They run the cars between the fronts at M-C3-08.S14 | Inventory, M-C3-08.S14 |

### Stated at other groups' request (author's check, phase A)

DOS-61 and DOS-63 now also state facts that the requesting dossiers give about their own factions and parts: the White Hoods' plywood and porch (DOS-67), the tip line's night shift (DOS-66), the Marina's liveaboards (DOS-65), the Cave Emirate's tapes (DOS-68), Dre's crew on the first street and at the debtor's hall (DOS-88), Holm's road (DOS-87), the Chosen Ones' loading bay (DOS-72), the Black Cats' roofs, the Palazzo's stairs and Hype Row's scanners (DOS-69 to DOS-71), the Peninsula's plaza, the closed roads, the Beltway's ramps, the park's gate and the stay (DOS-73 to DOS-76, DOS-79), the castle, the pay office, the gyms' sale, the lots and the checkpoints of L-01 to L-06 (DOS-80 to DOS-85), the scouts' table (DOS-86) and the Moms' photographs (DOS-77). Each is listed with its requesting file and line in the requests table at the end of these notes; none is drawn from canon alone.

### Needed from other groups' dossiers

- DOS-64: the police side of the rate card and the bridge at M-C2-08, as above.
- DOS-68: who pays whom in the Cave Emirate's contract with BlackStone (SL-38).
- DOS-69 to DOS-76 and DOS-79: each landing's own play at M-C3-11.S5 to S14; DOS-63 states only the garrison's side.
- DOS-71: that the Black Cats on the villa roofs are old men, as Tremlett's line 3 says.
- DOS-72: the Diamond District's scales, which Pennock's line 2 runs down.
- DOS-73: the three old killers at the officers' quarters (S7) and the oldest guest at FS-10.S1.
- DOS-75: the Iron Hogs' race. Canon gives none; Sorley's "white trash on pension plans" (line 2) assumes white bikers, and changes if DOS-75 says otherwise.
- DOS-80 to DOS-85: the first army's landing at S15 (the Rugpull Boyz' coin offer in Sorley's line 3) and the racing crews at M-C3-08.S14.
- DOS-89: the label's executives and the invitation.
- DOS-90: the bank, the page and Paloma's desk on Maturity Day.

---

## (h) DOC-04 sections 22 and 23, and DOC-05's samples, sorting test and ledger lines

**DOC-04 22.2, TX-05.L7, the Eclipse's quiet hunters for Dulce in Latin Town** (`doc04_narrative_rules_rev230.md` lines 1190 to 1222). Every row agrees with DOS-60 and none is changed:

- Rows 010 to 070, ECLIPSE-WATCHER: the watcher phones Ambrose; "Same walk. Same rings." (020) and "Keep walking, boss." (070) are why DOS-60's watchers are older road hands who knew Dulce before the founding; 030 swears ("who the fuck is that?") in the hunters' register; 050 and 060 run down Dulce and the Hood, the register Ketley names (his Prejudice: "the Hood is where a dead man gets stepped over, as his men say").
- Rows 100 to 130, ECLIPSE-HUNTER: the plain car, the invitation and "Get in the fucking car" (120, 130) are Ketley's register, which he taught them (his Swearing).
- Rows 200 to 230: breaking off when the police come or the phones come out; 220's "Ambrose wants him quiet, not famous" is rule 4 and the custom kept where it can be seen (Culture; the internal split).

**DOC-04 22.1** (M-C1D-21's dossier): line 1188, "the houses' nameless runners came for the clinic, and no house would put its name to them", names no house and agrees with the quiet men's rule; line 1006, a reporter on Latin Town's last time "on the news", is about the area, and DOS-60 says only that the house has never been in the news. No change.

**DOC-04 section 23:** no line by a group 1 speaker or about these factions (23.5's SA-01.C1 lines do not speak of the Eclipse).

**DOC-05, the bible** (`doc05_tone_and_voice_bible_rev153.md`):

- Rule 3 (lines 55 to 60): RYO, "They shot the van. I liked the van." after BlackStone's guards empty a magazine into it at M-C2-01. Agrees: the guards were told to leave nothing alive (DOS-61, Agenda). The fail line's joke on the company's name is the joke DOS-61 never makes: its joke is the bell.
- Rule 9 (lines 141 to 146): the Iron Hogs vote to break a BlackStone checkpoint (W-07). Agrees: Ostrander's line 2 holds the post at mile two while they come up "in formation"; the garrison's nearest joke is the Hogs' motion (DOS-63).
- Rule 14 (lines 211 to 217): Stein Island, "Item 441. One evening of companionship, adult, as contracted. Billed to the Judicial Retreat Fund. Receipt in triplicate." Agrees: DOS-63's rules 3 and 4 (the villas itemised and invoiced by the island office; every guest an adult, as contracted).
- The three sample parts (4.1 to 4.3): none of their lines is by a group 1 speaker or about these factions; each part's checks say Stein Island is not in it.
- The sorting test (lines 580 to 606): no line is by a group 1 speaker. Line 13 (a White Hood at the Clean Bay sign-up table) and line 10 ("a union steward") are about other groups; line 1 (Thayer's "nineteen years") is item 2 of (d).

**DOC-05, the satire ledger's sample lines** (`doc05_satire_ledger_rev99.md`):

- SL-06 (line 28): AMBROSE, "Nobody is killing anybody. We are filing." Agrees: DOS-10's line 2, the answer to Ketley's question (Ketley, line 1 and Wound).
- SL-11 (line 39): BLACKSTONE OFFICER, "Sir, you're standing on pledged collateral. Step off it or become part of it." Agrees and stays a field officer's bark in the response (TX-09.L14); none of DOS-61's three speakers says it, since Ostrander never threatens aloud and Esterly is never on the street.
- SL-22 (line 50): STEWARD, "The Banker will see you now. Please leave your weapons and your opinions here." The row's example stands as the ledger's. Spoken by a named steward, it changes: Haddow's line 1 puts it in his grammar, "The Banker will see the guest now. The guest's weapons are left at the stage, and his opinions with them. Both are returned at the stage, cleaned.", because he never says "you" to a guest (his Voice). SATIRE_ROWS, SL-22's last line, says so.
- SL-23 (line 51): GARRISON OFFICER, "Nobody lands without a manifest. If they land without a manifest, they're not guests, they're targets." Kept word for word as the opening of Tremlett's line 1, which goes on to the approval.

---

## Requests from other groups (author's check, phase A)

Every request in `h1/CHECK_A.md`, each read at its passage in the requesting group's files. The first column gives the requesting files' lines as this check read them; the last column gives this folder's lines after the check. Two requests conflicted, and each is decided under D-89 in its row: group 5's BlackStone convoys on the Beltway against the Eclipse's convoys of the spine, DOS-60 and group 6; and group 4's staging of Pennock's line 2 against DOS-61's own. One question is answered no (the portal, group 6); every other request is accepted.

| Requested by (file:line) | The fact | Accepted or declined | Where it now stands in your files, or what the requester must say instead |
| --- | --- | --- | --- |
| `h2/draft/HELPER_NOTES.md`:253; `h2/draft/DOS-68_Cave_Emirate.md`:19, 23, 25, 79, 111 | The Cave Emirate's contract: an hourly rate and a per diem, paid against tape as proof of performance; the prayer breaks approved (DOS-36, line 8); the Powderkeg Quarter as the fee | Accepted | DOS-61, Resources, Politics and debts (line 70): paid net thirty against tape, which its auditors watch for the hours; the prayer breaks, which the Emirate invoices, approved without a question and invoiced on to the client; the Quarter as the fee (`spine_checks_draft6_S6_4_rev114.md` line 42), its deed passing on completion, the Diamond District foreclosed and sold as BlackStone certifies it (proposal); the Emirate has not read past the payment schedule. REL_EDGES line 100; notes (b) |
| `h2/draft/HELPER_NOTES.md`:253; `h2/draft/DOS-67_White_Hoods.md`:24, 76, 83, 132 | The lists BlackStone sends the White Hoods; its liaison, who asked the sawmill for plywood; the badge photographs at the sign-up table | Accepted | DOS-61, Rites (line 28: each volunteer photographed for a badge and given the armband); Resources, People (line 68: the liaison, the plywood on the first morning, the day's list to their porch at six); Relationships (line 150); Where it appears (line 159, P-05.S1); REL_EDGES line 35 |
| `h2/draft/HELPER_NOTES.md`:253; `h2/draft/DOS-66_Antifun.md`:48, 68, 86, 118 | The tip line's dispatch link to BlackStone, which no other volunteer has, and the night's queue at nine | Accepted | DOS-61, Resources, People (line 68: the dispatch desk); Rules (line 26: dispatch does not question the tip line); Relationships (line 151); Where it appears (line 159, P-04.S1); REL_EDGES line 36 |
| `h2/draft/HELPER_NOTES.md`:253; `h2/draft/DOS-64_FBPD_and_Loose_Cannon_Precinct.md`:8, 24, 140 | Order Nine: from it the city's patrols take BlackStone's dispatch, and on Curfew Night every one of them | Accepted (`gate6_dossiers/DOS-03_Mayor_Brightwell.md` line 36) | DOS-61, Money (line 30: until the ninth gives it the patrols outright); Resources, People (line 68: from Order Nine the dispatch desk sends the city's patrol cars); Relationships (line 143); Where it appears (line 159, M-C3-07.S1); REL_EDGES line 34 |
| `h2/draft/HELPER_NOTES.md`:253; `h2/draft/DOS-65_Boomers.md`:54, 103 | The Marina's other liveaboards towed over the open phase (SF-14.C2) | Accepted | DOS-61, Where it appears (line 159, SF-14.C2: towed one by one, because no house claims them); Relationships (line 151); REL_EDGES line 36 |
| `h2/draft/HELPER_NOTES.md`:253 | "Hajjis", DOS-36's word for the Emirate, in BlackStone's satire row as its people's word | Accepted; it already stood | SATIRE_ROWS line 23 (SL-11's distrust: the Cave Emirate, "hajjis" who invoice their prayer breaks; DOS-36, line 8). No change was needed |
| `h3/draft/HELPER_NOTES.md`:314; `h3/draft/DOS-87_Bates_Corporate_Security.md`:94, 95 | About forty men on the Cliffs road during the standstill, and a sergeant | Accepted | DOS-61, Where it appears (line 159, M-C3-05.S1, S2: about forty men on the road under the head bailiff, with a sergeant); Promotion and punishment (line 34: sergeants) |
| `h3/draft/HELPER_NOTES.md`:314; `h3/draft/DOS-88_Dres_old-label_crew.md`:97, 111 | A BlackStone bailiff at a debtor's hall in P-07.S1, come to foreclose on the same debtor | Accepted | DOS-61, Where it appears (line 159, P-07.S1) |
| `h3/draft/HELPER_NOTES.md`:314; `h3/draft/DOS-88_Dres_old-label_crew.md`:21, 85, 125 | BlackStone's trucks on the first street foreclosed (M-C3-04.S2), with Dre's crew loading out ahead of them | Accepted | DOS-61, Where it appears (line 159, M-C3-04.S2) |
| `h3/draft/HELPER_NOTES.md`:314; `h3/draft/DOS-90_First_Fortuna_Trust.md`:20, 116 | The notices BlackStone serves are the bank's paper | Accepted | DOS-61, Agenda, In Chapter 3 (line 22: served on the bank's notices, which are First Fortuna Trust's paper; TX-21.L11) |
| `h4/draft/HELPER_NOTES.md`:260; `h4/draft/DOS-70_Sneakerheads.md`:63, 122, 152 | The appraisers carry their own scales and scanners in SVC-03 vans (W-02, W-06) | Accepted | DOS-61, Dress and kit (line 32: handheld scanners that read a label and beep "authentic" at anything that carries one); Pennock, Seat (line 122); Where it appears (line 159, W-06.S1) |
| `h4/draft/HELPER_NOTES.md`:260; `h4/draft/DOS-71_Black_Cats.md`:25, 60, 63, 142; `h4/draft/DOS-72_Chosen_Ones.md`:63, 140; `h4/draft/DOS-69_G-Mafia.md`:69, 162, 195, 216 | The foreclosure teams as the opposition in W-01.S1 and in M-C3-08.S2, S3 (its own team where P-05 is DONE) and S6 | Accepted | DOS-61, Where it appears (line 159: W-01.S1; M-C3-08.S2, S3, S6); Relationships (line 153); REL_EDGES line 43 |
| `h4/draft/HELPER_NOTES.md`:260; `h4/draft/DOS-70_Sneakerheads.md`:55, 66, 155, 202 | I-130's sergeant at the checkpoint in M-C3-08.S7 | Accepted | DOS-61, Promotion and punishment (line 34: sergeants at the posts and checkpoints, I-130); Where it appears (line 159, S7) |
| `h4/draft/HELPER_NOTES.md`:390; `h4/draft/DOS-72_Chosen_Ones.md`:60, 103 | Pennock's line 2 set at W-02.S1's end as DOS-72 plays it: the appraisers' van boxed in and walked back into the house's loading bay unopened, the survivor at the wheel of the lead van, not at her door with a gun; the District's scales | Accepted. Decided under D-89 for DOS-72, whose mission W-02 is, against DOS-61's own staging, which gave way | DOS-61, Pennock, line 2 (line 131), its last sentence now "The scale goes with the lot."; Swearing (line 126) and the note after her lines (line 135); REL_EDGES line 49; notes (b). The scales stand in her line 2 |
| `h4/draft/HELPER_NOTES.md`:260; `h4/draft/DOS-71_Black_Cats.md`:64; `h4/draft/DOS-72_Chosen_Ones.md`:64; `h4/draft/DOS-69_G-Mafia.md`:70; `h4/draft/DOS-70_Sneakerheads.md`:56, 67 | The garrison's fire at the Black Cats' (S5), the Chosen Ones' (S6), the G-Mafia's (S9) and the Sneakerheads' (S10) landings | Accepted (a proposal for Gate 81) | DOS-63, The landings that stall the clock (line 67): a number for each piece of ground; at S5 up at a roof only when that roof is approved; at S6 the runway's posts down the beach, and rifles do not stop armour; at S9 at the book room's door, for the trespass and not the reading; at S10 never at a pass that reads valid, and at whoever is still at the gate when the ground behind it clears. CONTRIBUTIONS line 32 |
| `h5/draft/HELPER_NOTES.md`:278; `h5/draft/DOS-73_Peninsula_Club.md`:64, 78; `h5/draft/DOS-79_Billionaire_Apex_Club.md`:64, 80, 117 | What BlackStone calls its officers and commanders, and whether they work from command posts | Accepted: a commander for each front, in a command post behind it or a command van where the front moves; field officers, who lead the teams and give their orders by name; sergeants | DOS-61, Promotion and punishment (line 34, a proposal); Where it appears (line 159, M-C3-08.S4, S11) |
| `h5/draft/HELPER_NOTES.md`:278; `h5/draft/DOS-74_2_Fast_2_Familia.md`:63, 77 | Roadblock trucks rolled into the closed roads (M-C3-08.S5) | Accepted | DOS-61, Resources, Vehicles (line 69: its convoy trucks, SVC-04, as roadblocks); Where it appears (line 159, S5) |
| `h5/draft/HELPER_NOTES.md`:278; `h5/draft/DOS-75_Iron_Hogs_MC.md`:63, 79, 117 | BlackStone's convoys moving its teams between the fronts along the Beltway and up its ramps (M-C3-08.S8) | Accepted, as its own convoy trucks: the roster gives SVC-04 to both the Eclipse and BlackStone (`vehicle_roster_v3.txt` line 284). Decided under D-89 against the reading that every convoy on Curfew Night is the Eclipse's (`story_spine_draft6_S6_4_rev84.md` line 136; `inventory_checks_rev245.md` line 903; DOS-60 line 65; `h6/draft/DOS-85_The_Racing_Crews.md`:52): the Eclipse's convoys carry the teams out at six and park across the ways out, and BlackStone's own trucks move them between the fronts all night | DOS-61, Resources, Vehicles (line 69) and To the Purge (line 71); Where it appears (line 159, S8). DOS-75 needs no change: its "BlackStone convoy" is one of these trucks |
| `h5/draft/HELPER_NOTES.md`:278; `h5/draft/DOS-75_Iron_Hogs_MC.md`:74, 114 | The checkpoint's barrier truck, its gunners and its spotlight (W-07.S1) | Accepted | DOS-61, Resources, Vehicles (line 69: an SVC-04 across the lanes, gunners at the roof hatch the roster gives it, and a spotlight); Where it appears (line 159, W-07.S1) |
| `h5/draft/HELPER_NOTES.md`:278; `h5/draft/DOS-75_Iron_Hogs_MC.md`:78, 180; `h5/draft/CONTRIBUTIONS_AND_MECHANICS_group5.md`:28 | A chase car behind the armoured truck (FS-12.S1) | Accepted, by kind, while BlackStone is on the job, which agrees with DOS-75's postgame run with none (`doc04_narrative_rules_rev230.md` line 527) | DOS-61, Resources, Vehicles (line 69); Where it appears (line 159, FS-12) |
| `h5/draft/HELPER_NOTES.md`:278; `h5/draft/DOS-76_Trailer_Park.md`:20, 71 | Repo wreckers at the park's foreclosure (W-08.S1) | Accepted, as IND-15, which DOS-76 proposes (`vehicle_roster_v3.txt` line 255; cited by ID only, notes (d) 9) | DOS-61, Resources, Vehicles (line 69); Where it appears (line 159, W-08.S1, FS-13) |
| `h5/draft/HELPER_NOTES.md`:278; `h5/draft/DOS-76_Trailer_Park.md`:62; `h5/draft/DOS-79_Billionaire_Apex_Club.md`:64, 117 | Paper served on a unit goes to its legal department before the unit moves; a commander served with the stay pulls his unit back to wait for it | Accepted (a proposal) | DOS-61, Rules (line 26); Where it appears (line 159, M-C3-08.S11) |
| `h5/draft/HELPER_NOTES.md`:278; `h5/draft/DOS-76_Trailer_Park.md`:109; `h5/draft/DOS-79_Billionaire_Apex_Club.md`:75, 114 | A foreclosure officer at the park's gate; a cordon round a foreclosed house; the officer named in the order, who signs the inventory | Accepted as one office: the bailiff named on the order, whom the field calls the foreclosure officer, reads it, holds the cordon and signs the inventory | DOS-61, Promotion and punishment (line 34); Kind and items (line 5, W-10.S1); Where it appears (line 159, W-08.S1, W-10.S1) |
| `h5/draft/HELPER_NOTES.md`:279; `h5/draft/DOS-73_Peninsula_Club.md`:79 | Who signs an incident report; the officers taken before any of them signs (S7) | Accepted: the sector files it, one of the detachment's officers signs it, and the compliance cell approves it and issues the number; the officers sign from their quarters, so once they are taken, the commander among them, nothing more is signed | DOS-63, rule 2 (line 30); The landings (line 67, S7); CONTRIBUTIONS line 32 |
| `h5/draft/HELPER_NOTES.md`:279; `h5/draft/DOS-75_Iron_Hogs_MC.md`:80; `h5/draft/DOS-74_2_Fast_2_Familia.md`:78; `h5/draft/DOS-76_Trailer_Park.md`:77, 120; `h5/draft/DOS-79_Billionaire_Apex_Club.md`:66, 81 | The island's layout as the landings use it: the runway from the beach to the garrison's gate, with three guard posts and the tower; tugs and fuel bowsers on the aprons; the battery's gate; a guest-relations desk, a guest wing, an itinerary, wristbands, a compliance alarm and a side door to the archive | Accepted (a proposal for Gate 81) | DOS-63, Dress and places (line 40); Resources, Ground and Vehicles and kit (lines 76 and 77) |
| `h5/draft/HELPER_NOTES.md`:279; `h5/draft/DOS-79_Billionaire_Apex_Club.md`:81 | Whether the guest desk is staffed on the night | Accepted: round the clock. The desk is the island office's; its compliance alarm rings in the garrison's operations room, and the villa sector answers it | DOS-63, Dress and places (line 40); The landings (line 67, S14) |
| `h6/draft/HELPER_NOTES.md`:307; `h6/draft/DOS-82_Rugpull_Boyz.md`:36, 41, 47, 74 | The Clean Bay pay office, a repossessed bank branch, with its clerk, floor guard, cameras and the contractor portal and its admin login | Accepted (a proposal for Gate 58) | DOS-61, Resources, People (line 68); Where it appears (line 159, L-03.S1) |
| `h6/draft/HELPER_NOTES.md`:307; `h6/draft/DOS-80_Copper_Tweakers.md`:43; `h6/draft/DOS-83_Alpha_Swole.md`:41; `h6/draft/DOS-84_Iron_Cradle_Scrappers.md`:41 | Lot guards at the repossession lots and on the sale's back door | Accepted | DOS-61, Rites (line 28); Resources, People (line 68); Where it appears (line 159, L-04.S1, L-05, FS-18.S1) |
| `h6/draft/HELPER_NOTES.md`:307; `h6/draft/DOS-81_LARPers.md`:28, 41, 57, 74 | The castle's foreclosure crew up the track behind IND-04, and the bailiff who reads the writ at the gate; whether he is the head bailiff's man | Accepted: he is one of the head bailiff's men | DOS-61, Resources, Vehicles (line 69: IND-04 in front of a foreclosure crew); Kind and items (line 5); Where it appears (line 159, L-02.S1) |
| `h6/draft/HELPER_NOTES.md`:307; `h6/draft/DOS-80_Copper_Tweakers.md`:19, 41; `h6/draft/DOS-84_Iron_Cradle_Scrappers.md`:18, 92 | Its notices on the Tweakers' mesas and on the Scrappers' gate | Accepted | DOS-61, Where it appears (line 159, M-C3-03 and L-01.C1) |
| `h6/draft/HELPER_NOTES.md`:307; `h6/draft/DOS-84_Iron_Cradle_Scrappers.md`:18, 32 | Clean Bay sends the city's discards to BlackStone's lots instead of to the yard | Accepted (a proposal) | DOS-61, Ground and seat (line 6) |
| `h6/draft/HELPER_NOTES.md`:307; `h6/draft/DOS-84_Iron_Cradle_Scrappers.md`:72, 75 | The parish whose pews BlackStone took first, and the auction of the lots' contents | Accepted (I-142; I-129) | DOS-61, Rites (line 28: Thursday's auction, a parish's pews among its lots, and the sale on site) |
| `h6/draft/HELPER_NOTES.md`:307; `h6/draft/DOS-83_Alpha_Swole.md`:32, 40 | The file on Bixler's pledge carries his signature, as I-129 has it | Accepted | DOS-61, Where it appears (line 159, L-04.C1) |
| `h6/draft/HELPER_NOTES.md`:307; `h6/draft/DOS-85_The_Racing_Crews.md`:57, 115 | A contractor at a Clean Bay checkpoint in L-06.S1 | Accepted | DOS-61, Kind and items (line 5, L-06.S1); Where it appears (line 159, L-06.S1: three of its checkpoints, a contractor at the third) |
| `h1/CHECK_A.md` (group 6, "the convoys"); `h6/draft/DOS-85_The_Racing_Crews.md`:52, 130; `h6/draft/HELPER_NOTES.md`:425 | The convoys on Curfew Night | Accepted as group 6 now has them: the Eclipse's (spine line 136), which carry BlackStone's teams out at six and then park across the ways out (DOS-60 line 65); BlackStone's own trucks run between the fronts (the group 5 row above) | DOS-61, To the Purge (line 71); DOS-60 line 65. DOS-85 needs no change |
| `h6/draft/HELPER_NOTES.md`:308, 426; `h6/draft/DOS-82_Rugpull_Boyz.md`:36 | Whether the garrison files on BlackStone's portal | Declined: the garrison is Palisade's (DOS-63 line 4), and its queue is Palisade's own. DOS-82 as it now stands (line 36), which rests on no system, says what it must and needs no change | DOS-63, rule 2 (line 30) |
| `h6/draft/HELPER_NOTES.md`:308; `h6/draft/DOS-82_Rugpull_Boyz.md`:36, 42, 77 | A guard hut on the beach with a contractor terminal that needs no login | Accepted: the statement of work assumes that anyone at a garrison terminal is garrison | DOS-63, rule 2 (line 30); Dress and places (line 40); The landings (line 67, S15) |
| `h6/draft/HELPER_NOTES.md`:308; `h6/draft/DOS-80_Copper_Tweakers.md`:37 | Beach floodlights on a feed Fuse can cut | Accepted: floodlights on a single feed | DOS-63, Dress and places (line 40); Resources, Vehicles and kit (line 77); The landings (line 67, S15) |
| `h7/draft/HELPER_NOTES.md`:222; `h7/draft/DOS-86_Troop_66.md`:21, 60, 160 | BlackStone keeps Troop 66's truce at a table, walking round it on the first street (M-C3-04.S2) | Accepted (`doc04_narrative_rules_rev230.md` line 573) | DOS-61, Rules (line 26); Relationships (line 152); Where it appears (line 159, M-C3-04.S2, M-C3-08.S1); REL_EDGES line 37 |
| `h7/draft/HELPER_NOTES.md`:222; `h7/draft/DOS-77_Purse-Head_Moms.md`:50, 62, 138; `h2/draft/DOS-64_FBPD_and_Loose_Cannon_Precinct.md`:23, 141 | Its patrols act on a tip-line report even against one of the Mayor's own wardens (M-C3-08.S10) | Accepted (a proposal for Gate 78) | DOS-61, Rules (line 26); Relationships (line 151); Where it appears (line 159, S10, where the Moms were recruited); REL_EDGES line 36 |
| `h7/draft/HELPER_NOTES.md`:205, 224; `h7/draft/DOS-77_Purse-Head_Moms.md`:64; `h7/draft/DOS-78_Las_Toxicas.md`:64; `h7/draft/CONTRIBUTIONS_AND_MECHANICS_group7.md`:21, 26 | The garrison patrols the guest villas during the landing (M-C3-11.S13's clock) | Accepted: the villa sector walks the villa row on a fixed round, outside the doors, landing or no landing; a guest who calls the garrison raises a work order | DOS-63, rule 3 (line 31); The landings (line 67, S13); CONTRIBUTIONS line 32 |

---

## Author's check, phase A

Every change this check made, file by file, one line each, with its reason. Canon files are named as they stand in `/tmp/rta/g10/input/`, with their line numbers; other groups' drafts by their `hN/draft/` paths; "item" means an item of CHECK_A_COMMON section 2. Line numbers in this folder are the files' lines after the check, and every change was read against the copies taken before it (`h1/prephaseA/`). Counts: sample lines 58 and TX-14 lines 16, unchanged; the word counts in (e) are recounted.

**DOS-60_Cartel_del_Eclipse.md (9)**

1. Money (line 41): Dulce's white-glove trade with the Cliffs is on the Eclipse's licence only "in Chapter 1's last week ... from M-C1D-16". Reason: item 1; he traded unlicensed until Ambrose brought the licence, the week Ambrose filed him (`story_spine_draft6_S6_4_rev84.md` lines 55 and 59; `inventory_v2_16_rev346.md` line 75).
2. P-01.C1 (line 71): "DOC-04 section 4" became "sections 4 and 9". Reason: item 5; that a conversation inside a mission cannot be walked away from is section 9's rule (`doc04_narrative_rules_rev230.md` line 290), and P-01 is a mission (`inventory_v2_16_rev346.md` line 22).
3. The internal split (line 105): "a man in a BlackStone fleece" became "BlackStone's dispatcher". Reason: item 7; Cuevas's line 4 (line 146) makes the man BlackStone's dispatcher.
4. Ambrose, line 3 (line 117): the tag adds "where the Hood is held or friendly (CH-20)". Reason: item 1; the line sends the drivers onto the Crown's blocks, and the Hood front plays only where the Hood is held or friendly (`inventory_v2_16_rev346.md` line 460; `doc04_narrative_rules_rev230.md` line 570), as Cuevas's line 6 already had it.
5. Ambrose, line 6 (line 120): the tag adds "where CH-16 and CH-17 are both reached", and "every house's people" became "the houses' people". Reason: item 1; the line watches the Italians and the Russians at the table, and a house not reached has no seat on the vault deck (`gate9_dossiers/Alliance_tables_Gate9.md` lines 36, 38 and 39).
6. Ketley, Who (line 161): he knows Dulce from "a photograph", not "the founding photograph". Reason: items 1 and 2; nobody learns of the founding photograph until it turns up in the archive, and Dulce is not in it, only his jacket on the empty chair (`gate6_dossiers/DOS-01_Conrad_Thayer.md` line 41; I-168 with critic B's fix, `ideas_and_critics_votes_ledger_rev540.md` lines 174 and 417).
7. Ketley, Who (line 161): "a grey suit" became "a brown suit". Reason: item 6 (L-202); the grey suit is Thayer's and the Krane's (`gate6_dossiers/DOS-01_Conrad_Thayer.md` line 48; `gate6_dossiers/DOS-02_Viktor_Krane.md` line 246) and a Sneakerheads speaker's (`h4/draft/DOS-70_Sneakerheads.md`:106).
8. Ketley, Voice (line 169): the house's acts are passive "as they are in Ambrose's mouth ... and he learned both at the desk". Reason: item 6 (L-202); the passive is Ambrose's verbal rule (`gate8_dossiers/DOS-10_Ambrose.md` line 33), kept, and the dossier now says why Ketley shares it.
9. Ketley, line 4 (line 179): the tag adds "shown in the same scripted part, which reads no free-roam event (DOC-04 section 13, item 4 ...)". Reason: items 1 and 5; TX-05's hunt lines read only the stage, never what happened in a quiet attempt in free roam (`doc04_narrative_rules_rev230.md` line 475).

**DOS-61_BlackStone_Asset_Group.md (28)**

1. Kind and items (line 5): W-10.S1, the first army's chains from L-02 (it said L-03) and the racing crews' run (L-06.S1) added to the parts where it is the opposition. Reason: groups 5 and 6's requests (`h5/draft/DOS-79_Billionaire_Apex_Club.md`:75; `h6/draft/DOS-81_LARPers.md`:41; `h6/draft/DOS-85_The_Racing_Crews.md`:57).
2. Ground and seat (line 6): Clean Bay also sends the city's discards to its lots instead of to the Scrappers' yard (proposal). Reason: group 6's request (`h6/draft/HELPER_NOTES.md`:307; `h6/draft/DOS-84_Iron_Cradle_Scrappers.md`:18).
3. Agenda, In Chapter 3 (line 22): the foreclosures are served on the bank's notices, First Fortuna Trust's paper. Reason: group 3's request (`h3/draft/HELPER_NOTES.md`:314; `h3/draft/DOS-90_First_Fortuna_Trust.md`:20).
4. Rules (line 26): three rules added: paper served on a unit goes to legal before it moves, and a commander served with a stay pulls his unit back; dispatch does not question the tip line, even against the Mayor's own wardens; nobody draws within sight of a scout's open table. Reason: groups 5 and 7's requests (`h5/draft/DOS-76_Trailer_Park.md`:62; `h5/draft/DOS-79_Billionaire_Apex_Club.md`:64; `h7/draft/HELPER_NOTES.md`:222); the truce holds on both sides of the Purge (`doc04_narrative_rules_rev230.md` line 573).
5. Rites (line 28): Thursday's auction with a parish's pews among the lots, the sale on site with an auctioneer and a lot guard, and the sign-up table's badge photographs. Reason: groups 2 and 6's requests (`h2/draft/DOS-67_White_Hoods.md`:24; `h6/draft/DOS-83_Alpha_Swole.md`:41; `h6/draft/DOS-84_Iron_Cradle_Scrappers.md`:72); I-129 and I-142 (`ideas_and_critics_votes_ledger_rev540.md` lines 135 and 148).
6. Money (line 30): the police work signed over "until the ninth gives it the patrols outright". Reason: group 2's request (`h2/draft/DOS-64_FBPD_and_Loose_Cannon_Precinct.md`:24); `gate6_dossiers/DOS-03_Mayor_Brightwell.md` line 36.
7. Dress and kit (line 32): the appraisers' handheld scanners that beep "authentic". Reason: group 4's request (`h4/draft/HELPER_NOTES.md`:260; `h4/draft/DOS-70_Sneakerheads.md`:63, 152); W-06 and I-130 (ledger line 136).
8. Promotion and punishment (line 34): the ranks below the regional director and the head bailiff (proposal): a commander for each front in a command post or van, field officers, sergeants, and the bailiff named on the order, called in the field the foreclosure officer. Reason: groups 3, 4 and 5's requests (`h5/draft/HELPER_NOTES.md`:278; `h3/draft/DOS-87_Bates_Corporate_Security.md`:95; `h4/draft/DOS-70_Sneakerheads.md`:55); I-130.
9. Resources, People (line 68): the lot guards and the auctioneers; the volunteers' liaison; the dispatch desk with the tip line's queue at nine and, from Order Nine, the city's patrol cars; the Clean Bay pay office, its clerk, floor guard, cameras and portal. Reason: groups 2 and 6's requests (`h2/draft/HELPER_NOTES.md`:253; `h6/draft/HELPER_NOTES.md`:307).
10. Resources, Vehicles (line 69): its SVC-04 trucks between the fronts on the Beltway, as roadblocks and as a checkpoint's barrier truck; a chase car, by kind, while BlackStone is on the job; repo wreckers (IND-15); IND-04 in front of a foreclosure crew. Reason: groups 5 and 6's requests (`h5/draft/HELPER_NOTES.md`:278; `h6/draft/DOS-81_LARPers.md`:41); `vehicle_roster_v3.txt` lines 244, 255 and 284; `doc04_narrative_rules_rev230.md` line 527; the convoys decided under D-89 (the requests table).
11. Resources, Politics and debts (line 70): the Cave Emirate contract's terms and the Quarter's deed on completion. Reason: group 2's request (`h2/draft/HELPER_NOTES.md`:253; `h2/draft/DOS-68_Cave_Emirate.md`:25, 79); `spine_checks_draft6_S6_4_rev114.md` line 42; `gate8_dossiers/DOS-36_Neil_Ostrander.md` line 64 (his line 8).
12. Resources, To the Purge (line 71): the teams carried out at six by the Eclipse's convoys, which then park across the ways out, and moved between the fronts all night in its own trucks. Reason: group 5's request (`h5/draft/DOS-75_Iron_Hogs_MC.md`:63, 79), decided under D-89 with DOS-60 line 65 and `story_spine_draft6_S6_4_rev84.md` line 136.
13. Esterly, Look (line 85): the tan and the white sneakers out; a conference badge from another city in. Reason: item 6 (L-202); the tan is Shep Lerner's (`gate8_dossiers/DOS-19_Shep_Lerner.md` lines 12 and 36) and Bixler's (`h6/draft/DOS-83_Alpha_Swole.md`:61); white sneakers are C-Note's (`gate7_dossiers/DOS-07_C-Note.md` line 52).
14. Esterly, Prejudice and distrust (line 91): "the jungle" is "the repossession lots' word, which they shared with the patrol cars". Reason: item 6 (L-202); Quarles says it too (`h2/draft/DOS-64_FBPD_and_Loose_Cannon_Precinct.md`:88), and both dossiers now say why.
15. Esterly, line 1 (line 94): "I wrote that clause" became "I signed that clause". Reason: items 1 and 2; the clause that makes BlackStone's commander lie is Thayer's, who alone knows it (`gate6_dossiers/DOS-01_Conrad_Thayer.md` line 133); Esterly signed it (his Contradiction, line 83).
16. Esterly, line 5 (line 98): "on the Eclipse's license" struck. Reason: item 1; the three months of Dulce's trade that made the Cliffs smugglers were unlicensed until M-C1D-16 (`inventory_v2_16_rev346.md` line 391; `story_spine_draft6_S6_4_rev84.md` lines 55 and 59).
17. Ostrander, line 3 (line 115): "No vocalist. No driver. No white suit." became "None matches the open entry." Reason: item 2; by Chapter 3 he knows two of the three are dead and that whichever walks out is "the one entry still open" (`gate8_dossiers/DOS-36_Neil_Ostrander.md` lines 53 and 89), so on every route he checks one entry, not three.
18. Pennock, Seat (line 122): "the scanners" added. Reason: group 4's request, as change 7.
19. Pennock, Voice (line 124): "never says real or fake, and never 'item'" became "never says 'item' or 'piece'". Reason: item 6 (L-202); never saying "real" or "fake" is Ask's rule (`h4/draft/DOS-70_Sneakerheads.md`:108), and her own line 1 broke it ("the real ones").
20. Pennock, Swearing (line 126): the man she does not swear at is "a man who has just taken her van, stones and all". Reason: item 7, with change 21.
21. Pennock, line 2 (line 131): set at W-02.S1's end, in the house's loading bay, her van walked back into it unopened and the survivor at the wheel of the lead van; its last sentence, which assumed her own van and its heater, became "The scale goes with the lot." Reason: group 4's request, decided under D-89 for DOS-72, whose mission W-02 is (`h4/draft/HELPER_NOTES.md`:390; `h4/draft/DOS-72_Chosen_Ones.md`:60, 103).
22. Pennock, the note after her lines (line 135): "a gun in her door" became "her van walked into the house's bay with her in it". Reason: item 7, as change 21.
23. Relationships, the police row (line 143): from Order Nine, the patrols on its dispatch. Reason: group 2's request, as change 6.
24. Relationships, the White Hoods (line 150): a new row. Reason: group 2's request (`h2/draft/DOS-67_White_Hoods.md`:132).
25. Relationships, the wardens and the tip line (line 151): a new row. Reason: groups 2 and 7's requests (`h2/draft/DOS-66_Antifun.md`:118; `h2/draft/DOS-65_Boomers.md`:54; `h7/draft/DOS-77_Purse-Head_Moms.md`:138).
26. Relationships, Troop 66 (line 152): a new row. Reason: group 7's request (`h7/draft/DOS-86_Troop_66.md`:160); `doc04_narrative_rules_rev230.md` line 573.
27. Relationships, the wildcards (line 153): now the wildcards, the first army and the racing crews, with W-10.S1, L-01 to L-06 and their fronts on Curfew Night. Reason: groups 4, 5 and 6's requests (the requests table).
28. Where it appears (line 159): every part the requests name, each with its requester: M-C3-03's notices; M-C3-04.S2; M-C3-05.S1, S2; the W-items' detail and W-10.S1; FS-12; FS-13; L-01.C1 to L-06.S1; FS-18.S1; P-02 and P-05's detail; P-04.S1; P-07.S1; SF-14.C2; Order Nine at M-C3-07.S1; M-C3-08.S1 to S11. Reason: the requests table; item 7.

**DOS-62_The_ships_company_of_the_MY_Good_Standing.md (7)**

1. Ashcombe, Voice (line 102): "log it" kept, as "the master's order for the deck log". Reason: item 6 (L-202); the Precinct's dispatcher and a Bates speaker say "log it" too (`h2/draft/DOS-64_FBPD_and_Loose_Cannon_Precinct.md`:70; `h3/draft/DOS-87_Bates_Corporate_Security.md`:99); the dossier now says why it is his.
2. Ashcombe, Voice (line 102): "never says 'sorry'" became "never says 'anchored'", because she holds station without an anchor. Reason: item 6 (L-202); never saying "sorry" is Josie Nine's and the oyabun's (`gate8_dossiers/DOS-21_Josie_Nine.md` line 35; `gate8_dossiers/DOS-32_Tokuzo_Ebisawa_the_oyabun.md` line 33) and Fuse's (`h6/draft/DOS-80_Copper_Tweakers.md`:64); the new word is the ship's own (`vehicle_roster_v3.txt` line 270).
3. Haddow, Who (line 126): "the son of a woman who spent forty years in service in other people's houses" became "the son of a ship's purser". Reason: item 6 (L-202); a mother who served in the rich's houses is Felix Lambert's wound (`gate8_dossiers/DOS-13_Felix_Lambert.md` line 21), and DOS-62 sets Haddow beside Lambert.
4. Haddow, Voice (line 128): his third-person register is said to be the Palazzo floor's too ("Comp sir a suite", SL-18). Reason: item 6 (L-202); the register is the pit boss's (`doc05_satire_ledger_rev99.md` line 46), which the G-Mafia's Arvanitis also speaks (`h4/draft/HELPER_NOTES.md`:372); the dossier now says why both have it.
5. Haddow, line 4 (line 138): the tag adds "where Russia is allied (CH-17)". Reason: item 1; the line has the Bratva's boatman at the pods, and a Russia not reached has no boat in the alliance (`gate9_dossiers/Alliance_tables_Gate9.md` lines 36 and 39).
6. Haddow, Outcome (line 142): he keeps the Bratva out of the crew's pod "where Russia is allied (CH-17)". Reason: as change 5.
7. Relationships, the Bratva (line 156): its boatman at the pods "where CH-17 is allied". Reason: as change 5.

**DOS-63_The_Stein_Island_garrison.md (18)**

1. Rule 2 (line 30): who signs (the sector files, an officer signs, the compliance cell approves and issues the number); the officers sign from their quarters, so once they are taken nothing more is signed; the queue is Palisade's own, not BlackStone's portal; the contractor terminals need no login, the beach's guard hut among them. Reason: groups 5 and 6's requests (`h5/draft/HELPER_NOTES.md`:279; `h5/draft/DOS-73_Peninsula_Club.md`:79; `h6/draft/HELPER_NOTES.md`:308; `h6/draft/DOS-82_Rugpull_Boyz.md`:36); I-042 (`ideas_and_critics_votes_ledger_rev540.md` line 48).
2. Rule 3 (line 31): a guest who calls the garrison raises a work order, and the villa sector walks a fixed round outside the doors, landing or no landing. Reason: group 7's request (`h7/draft/HELPER_NOTES.md`:224; `h7/draft/DOS-77_Purse-Head_Moms.md`:64; `h7/draft/DOS-78_Las_Toxicas.md`:64).
3. Dress and places (line 40): the beach under floodlights on a single feed, with a guard hut and its terminal; the runway from the beach to the garrison block's gate, past three posts and the tower, and the aprons' tugs and fuel bowsers; the battery behind wire and a gate; the guest wing and its desk, staffed round the clock, with waivers, wristbands and an itinerary that ends at a side door into the archive's outer room; the desk's compliance alarm, answered by the villa sector; all a proposal for Gate 81. Reason: groups 5 and 6's requests (`h5/draft/HELPER_NOTES.md`:279; `h6/draft/HELPER_NOTES.md`:308); I-028 (ledger line 34).
4. Its mission mechanic, the landings that stall the clock (line 67): the garrison's fire at S5, S6, S9 and S10, and S7, S13, S14 and S15 in its terms. Reason: groups 4, 5, 6 and 7's requests (`h4/draft/HELPER_NOTES.md`:260; the requests table); I-042.
5. Resources, Ground (line 76): the beach and the guest wing added. Reason: item 7, as change 3.
6. Resources, Vehicles and kit (line 77): the aircraft tugs and fuel bowsers and the beach floodlights, by kind. Reason: item 7, as change 3 (`h5/draft/DOS-74_2_Fast_2_Familia.md`:78; `h6/draft/DOS-80_Copper_Tweakers.md`:37).
7. Tremlett, Who (line 85): "Twenty-two years in uniform" became "Twenty". Reason: item 6 (L-202); "twenty-two years" is Felix Lambert's (`gate8_dossiers/DOS-13_Felix_Lambert.md` line 21) and Boadu's (`h4/draft/DOS-70_Sneakerheads.md`:136, 146).
8. Tremlett, Look (line 93): the "ring binder" became a "map case". Reason: item 6 (L-202); the Trailer Park's chair carries a three-ring binder of filings (`h5/draft/DOS-76_Trailer_Park.md`:97).
9. Tremlett, Voice (line 95): "the mainland" now says why: the word any island has for the shore, Supermax Island's too. Reason: item 6 (L-202); the Annex's people and Josie Nine say it of Supermax Island (`h3/draft/DOS-91_The_Annex.md`:93, 102; `gate8_dossiers/DOS-21_Josie_Nine.md` line 55; `inventory_v2_16_rev346.md` line 384).
10. Tremlett, Voice (line 95): "engage" now says why: the word of the rules of engagement she wrote. Reason: item 6 (L-202); never saying "kill" is Dulce's, the oyabun's and Cobalt's rule (`gate7_dossiers/DOS-06_Dulce.md` line 67; `gate8_dossiers/DOS-32_Tokuzo_Ebisawa_the_oyabun.md` line 33; `gate8_dossiers/DOS-42_Cobalt.md` line 33).
11. Tremlett, Voice (line 95): "never says 'guest'" became "never calls a guest a guest ... except in the island's first rule, which she gives in SL-23's own words (line 1)". Reason: item 7; her line 1 says "they're not guests" in SL-23's words (`doc05_satire_ledger_rev99.md` line 51).
12. Tremlett, Voice (line 95): "never says 'I think'" became "never says 'enemy'". Reason: item 6 (L-202); never saying "I think" is the Crown council's rule (`gate8_dossiers/DOS-40_The_Crowns_council.md` line 82).
13. Tremlett, line 4 (line 105): "Log it as a disclosure" became "Code it as a disclosure". Reason: item 6 (L-202); "log it" is Ashcombe's order (DOS-62 line 102) and the Precinct dispatcher's and a Bates speaker's (`h2/draft/DOS-64_FBPD_and_Loose_Cannon_Precinct.md`:70; `h3/draft/DOS-87_Bates_Corporate_Security.md`:99).
14. Tremlett, line 5 (line 106): the tag adds "after her lines in the operations room (proposal for Gate 81)". Reason: item 7; she is taken at her quarters at S7 (`inventory_v2_16_rev346.md` line 501; `h5/draft/DOS-73_Peninsula_Club.md`:79), and her lines 3 and 4, at S5 and S9, are spoken in the operations room.
15. Tremlett, line 5 (line 106): "It's on page nine of the statement of work" became "It's paragraph eleven". Reason: item 6 (L-202); "page nine" is Bates Security's (`h3/draft/DOS-87_Bates_Corporate_Security.md`:28, 110).
16. Tremlett, line 7 (line 108): "Log it as approved" became "Code him as approved". Reason: item 6 (L-202), as change 13.
17. Tremlett, line 8 (line 109): "the operations room" became "wherever the alliance holds her, her earpiece still on the island's net". Reason: item 7; by M-C3-12.S5 the operations room has fallen or she has been taken at S7 (her Outcome, line 113).
18. Sorley, Outcome (line 135): he is "kept at it under guard after it falls (proposal)". Reason: item 7; he closes the queue when the principal dies (M-C3-12.S5, `inventory_v2_16_rev346.md` line 517), after the operations room has fallen.

**TX-14_menu_biographies_group1.md (1)**

1. The garrison's Sources (line 79): the quotation of Tremlett's line 7 now reads "Code him as approved." Reason: item 7, as DOS-63 change 16.

**SATIRE_ROWS_group1.md (1)**

1. SL-06 (line 11): "boy" for a Black man is cited to Cuevas's Prejudice and distrust, and his line 6 to "the boys". Reason: item 7; his line 6 says "the boys" (DOS-60 line 148), and "boy" is in his Prejudice section (line 140).

**CONTRIBUTIONS_AND_MECHANICS_group1.md (1)**

1. Row 32, DOS-63 at M-C3-11.S5 to S15: the officers taken before any can sign (S7); the fire at each landing (S5, S6, S9, S10); the villa round as the clock (S13); the guest desk checks the Apex Club in as pax (S14; a proposal for Gate 81). Reason: groups 4, 5 and 7's requests, as DOS-63 changes 1, 2 and 4.

**REL_EDGES_group1.md (8)**

1. Line 34, BlackStone to the police: from Order Nine, the patrols on its dispatch. Reason: as DOS-61 change 23.
2. Line 35: a new edge, BlackStone to the White Hoods. Reason: as DOS-61 change 24.
3. Line 36: a new edge, BlackStone to the wardens and the tip line. Reason: as DOS-61 change 25.
4. Line 37: a new edge, BlackStone to Troop 66. Reason: as DOS-61 change 26.
5. Line 43, BlackStone to the wildcards: now with the first army and the racing crews. Reason: as DOS-61 change 27.
6. Line 49, Pennock to the Chosen Ones: W-02.S1's end, her van walked back into the house's bay unopened. Reason: as DOS-61 change 21.
7. Line 65, the ship's company to the Bratva: its boatman at the pods where CH-17 is allied. Reason: as DOS-62 change 7.
8. Line 100, Ostrander to the Cave Emirate (Gate 8 map, line 279): the contract's terms added. Reason: as DOS-61 change 11.

**HELPER_NOTES.md (11)**

1. (b), Esterly (line 124): his look as DOS-61 now gives it. Reason: item 7, as DOS-61 change 13.
2. (b), Pennock (line 133): her voice rule, and line 2 at W-02.S1's end. Reason: item 7, as DOS-61 changes 19 and 21.
3. (b), DOS-61 (line 136): a new bullet listing the facts added at other groups' request. Reason: section 3.
4. (b), Haddow (line 155): a ship's purser's son. Reason: item 7, as DOS-62 change 3.
5. (b), Tremlett (line 167): twenty years in uniform; the map case. Reason: item 7, as DOS-63 changes 7 and 8.
6. (b), DOS-63 (line 171): a new bullet listing the facts added at other groups' request. Reason: section 3.
7. (d) 9 (line 268): IND-15 added to the vehicles cited by roster ID only. Reason: item 4; its in-world name keeps a real model's number (`vehicle_roster_v3.txt` line 255).
8. (e), word counts: recounted after the check. Reason: section 4.
9. (g): a new subsection, "Stated at other groups' request". Reason: section 3 and item 7.
10. "Requests from other groups (author's check, phase A)": new. Reason: section 3.
11. This section. Reason: section 4.

**Searched and left as it was.** Every group 1 speaker's props, verbal rules, counting habits and coined words were searched in the six other drafts and in canon (L-202); each clash found is a change above, and where a shared item stays, the dossier now says why. Ostrander's "never 'kill'" and "never 'sorry'" are his card's own rules (`gate8_dossiers/DOS-36_Neil_Ostrander.md` line 39) and stay. No line was softened, and nothing was cut for length.

**Left for the author.**

1. Esterly's line 1 ("I'm not going to ask how you counted") lets the director suspect that the depot report is false, which no canon line gives him (`doc04_narrative_rules_rev230.md` line 613 gives that knowledge to the depot's commander and Thayer). Kept.
2. Tremlett's line 7, at M-C3-11.S1, has two passengers come off the principal's aircraft. The Krane goes with Thayer "unseen by any boarder" (`gate6_dossiers/DOS-01_Conrad_Thayer.md` line 180; `gate6_dossiers/DOS-02_Viktor_Krane.md` line 176). The garrison is no boarder, but whether the player may hear of the second passenger before the archive's last door is a ruling.
3. Gate 81 must play M-C3-11.S7 after Tremlett's lines in the operations room (her line 5's tag, a proposal).
4. Pennock's line 2 has a new last sentence written by this check ("The scale goes with the lot."), in place of one that depended on her own van.
5. At M-C3-11.S14 the guest desk checks the Apex Club's members in as pax, but the island's first rule is that nobody lands without a manifest and every guest comes on the island's own aircraft (DOS-63, rule 1; `h5/draft/DOS-79_Billionaire_Apex_Club.md`:66). How the members are on a manifest that night is for Gate 81.
6. For phase B: two bank branches, the tip line's (`h2/draft/DOS-66_Antifun.md`:6) and BlackStone's pay office (`h6/draft/DOS-82_Rugpull_Boyz.md`:41), with nothing to say whether they are one building; DOS-70 prints the island's passes from a contractor's pass taken at a Curfew Night checkpoint, which are BlackStone's, though the island is Palisade's (`h4/draft/DOS-70_Sneakerheads.md`:56); DOS-72 counts "the story's armoured vans and convoys" as three, which leaves out BlackStone's own SVC-04 trucks (`h4/draft/DOS-72_Chosen_Ones.md`:53); DOS-76 sends the restraining order to the garrison's "legal", which in DOS-63 is Sorley's approvals desk (`h5/draft/DOS-76_Trailer_Park.md`:62; DOS-63, Sorley's line 4).
7. The check's scripts are in `h1/tools/`, as the instruction for this run said, not under the draft folder.
