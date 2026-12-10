# The cross-system table (definition item 6)

Started by Gate 12, the Phase 1 integration gate (ED-227). Roadmap: "Each phase's integration gate copies its phase's links into the cross-system table (`gates/cross_system_table.md`) and checks each pair against every passed gate of the other phases: the rule is written on both sides, or the gate that owes it is named. Gate 97 needs the table closed."

**How to read it.** Each row is one link a Phase 1 gate wrote: the gate and the line of its links table (or its template field), the gate or gates on the other side, the rule on the writing gate's side (copied from that table), and the other side's state. **Written** names where the other side's rule stands in a passed gate. **Owed** names the gate that must write it; that gate's spec copies the row into its own links field (Gate 2 field 22) and its phase's integration gate marks it written. **Checked here** marks a link to this gate. Line numbers are the source gate's at the commit Gate 12 was written (9 December 2026). IDs are `XL-nnn` (program R-6); an ID is never reused.

**State at Gate 12.** 163 links from Gates 1 to 11. Every link between two Phase 1 gates has both sides written; where the earlier gate lacked its side, Gate 12 added a one-line note there (ED-222; Gate 12 B). Every link to a later gate names the gate that owes it. No gate outside Phase 1 has passed, so no other phase's side can be checked yet.

| ID | Written by | Other side (gates) | The rule on the writing side | The other side's state |
| --- | --- | --- | --- | --- |
| XL-001 | Gate 6 I L451 | 2 | Field 15's in-bracket kit gap is 2 rating points (+14.6 points of win chance). Field 10's skills sum to 4 rating points at perfect play, compared before conversion (C.4) | Written: Gate 2 B, fields 10 and 15, and C2.3 (Gate 2 D stands for the duel: Gate 6 D.6) |
| XL-002 | Gate 6 I L452 | 4 | Prices agree (G). The competition-kit ladders and the T5 wear check go to Gate 92 (E, ED-120) | Written: Gate 4 F (F001 to F009, F016 to F020, F040 to F042, F050 to F053, F063, F080, F090 to F092) and J8 |
| XL-003 | Gate 6 I L453 | 5 | T12's ladders take C.1's five brackets. T17's sponsor parts are G3, bound; the Works Driver prototype is unique kit (G). T5's Friend of the House stock and T1's hidden floor sell gear rated here | Written: Gate 5 B: T1, T5, T12, T17 |
| XL-004 | Gate 6 I L454 | 7 | The player's base ratings and level curve per game, inside G's range; the injury term (A) | Written: Gate 7 B1 (level curve) and B3 (injury term) |
| XL-005 | Gate 6 I L455 | 10 | The item schema carries family, grade, slot, points per rating, condition, maximum condition, wear rate and trick | Written: Gate 10 B3 (gear fields) |
| XL-006 | Gate 6 I L456 | 12 | Phase 1's integration checks this gate against Gates 4, 5 and 7 | Checked here (Gate 12) |
| XL-007 | Gate 6 I L457 | 13 to 28 | Weapons on safari, in the Death Race and in Citizen Strike use these slots and grades; a skin carries no stats (G) | Owed: Gates 13 to 28 (not yet written) |
| XL-008 | Gate 6 I L458 | 29 to 34 | Chrome replaces a slot at its C.6 tier, and its effects are tricks (C.6, ED-124). Gate 34's acceptance (2), "No combination breaks Gate 6's ranges", tests against the band, the one-trick rule and the slot rule. Drugs (32) and moveset costumes (33) are tricks | Owed: Gates 29 to 34 (not yet written) |
| XL-009 | Gate 6 I L459 | 47 to 52 | Boss stat blocks as bracket champions; keys outside KR (D.7) | Owed: Gates 47 to 52 (not yet written) |
| XL-010 | Gate 6 I L460 | 55 to 75 | Each game's spec fills its own section D row in full, and says which of its brackets are street | Owed: Gates 55 to 75 (not yet written) |
| XL-011 | Gate 6 I L461 | 63 | Speed, Max Tuned Speed per car, part effects, the restrictor and part prices by class, bound by ED-131's five rules (D.1); off-street chassis on the street Speed scale with Gate 66 | Owed: Gate 63 (not yet written) |
| XL-012 | Gate 6 I L462 | 64 | Tuning ranges, inside ED-131's rules | Owed: Gate 64 (not yet written) |
| XL-013 | Gate 6 I L463 | 59, 61, 62 | Racing's duel, rivals and formats: the fade penalty is from the line in every format; the Kings and the Night Stalker carry one trick each; every street rival's refusal reads street Speed (Speed plus 85 per point of each side's trick worth), so the in-class gap is at most 2 points whatever the tricks are worth; each racing trick states its worth; the Kings' and the Stalker's full builds measure 1,169 to 1,680 Speed (D.1, ED-131) | Owed: Gates 59, 61 to 62 (not yet written) |
| XL-014 | Gate 6 I L464 | 80 | The power sneakers' tricks (XG-052) | Owed: Gate 80 (not yet written) |
| XL-015 | Gate 6 I L465 | 92 | The competition-kit ladders, chrome's two price sources, and T5 wear against Gate 4's rates | Owed: Gate 92 (not yet written) |
| XL-016 | Gate 7 F L409 | 6 | The level curve, its units and sessions, and the injury term with its groups and reach (B1, B3), filling Gate 6 A's and E's hand-offs | Written: Gate 6 A ("Gate 7 fills the injury term") and E (sessions) |
| XL-017 | Gate 7 F L410 | 8 | When the sandbox starts after the postgame; the first trophy; the Era 1 state of the halls, the Retired and the Occupants | Written: Gate 8 E (the halls, the Retired and the Occupants in Era 1) and B4 |
| XL-018 | Gate 7 F L411 | 9 | Co-op downs and revives (B2); invader respawn stays C.2's; base raids, raids on the recluse's store, capture of crew, and the floor plan sale (C4, C6, C7) | Written: Gate 9 C3 (downs and revives) and E4 (capture, the floor plan, the recluse's store) |
| XL-019 | Gate 7 F L412 | 11 | The billboard man's sightings under the information rule (C7) | Written in part: Gate 11 B12 (the billboard man); Owed: Gate 11's next touch, for the rest of Gate 7 C7's terms (XF-614) |
| XL-020 | Gate 7 F L413 | 27 | Henchman tiers, health, aim and break points as combat numbers, the veteran tier (C2); weapon slots inside D1 | Owed: Gate 27 (not yet written) |
| XL-021 | Gate 7 F L414 | 29 to 31 | The Brain-Link chip on the body map; the surgery room; Rejection and Load for followers (SB-009) | Owed: Gates 29 to 31 (not yet written) |
| XL-022 | Gate 7 F L415 | 32 | Medkits and Bates Juice as treatment | Owed: Gate 32 (not yet written) |
| XL-023 | Gate 7 F L416 | 33 | Scars removed; sculpting changes no rating, name, voice or history (A) | Owed: Gate 33 (not yet written) |
| XL-024 | Gate 7 F L417 | 37, 38, 40, 41, 43, 44 | The cash-safe trunk and the welder's locks; car break-ins; getaways and Wheelman firmware; the watchman's points for smuggling; kidnap as a surgery route; heist crews | Owed: Gates 37 to 38, 40 to 41, 43 to 44 (not yet written) |
| XL-025 | Gate 7 F L418 | 42 | Loyal workers lent to crews; followers' costs for the stable (C5); C-Note and the empire (XQ-31) | Owed: Gate 42 (not yet written) |
| XL-026 | Gate 7 F L419 | 45 | Arrest, inside B4's bounds; licensed clinics report gunshots; police stops, the hidden compartment, the recluse's store and the counterweight bridge in pursuits | Owed: Gate 45 (not yet written) |
| XL-027 | Gate 7 F L420 | 46 | The house doctor; the Alibi room from D rank; the retired safecracker and wheelman reconciled with C.12 (ED-143) | Owed: Gate 46 (not yet written) |
| XL-028 | Gate 7 F L421 | 55 to 57 | Concrete Jam's crew cards, chemistry and friends, the crew player creator, and the salary cap with wages (C3) | Owed: Gates 55 to 57 (not yet written) |
| XL-029 | Gate 7 F L422 | 61, 62, 66 | Racing crew; the Death Race co-pilot's permadeath; oddities' trunks | Owed: Gates 61 to 62, 66 (not yet written) |
| XL-030 | Gate 7 F L423 | 67 | C.5's remote booth overtakes GDD s8's Bolt Club ribs | Owed: Gate 67 (not yet written) |
| XL-031 | Gate 7 F L424 | 70 | The duelling society's second, its rank as bracket, and "to the death" (B1, B4) | Owed: Gate 70 (not yet written) |
| XL-032 | Gate 7 F L425 | 89 | Base med bay, the surgery room's floor (Medium), barracks, armory, the garage, and the raid risk of a failed chip | Owed: Gate 89 (not yet written) |
| XL-033 | Gate 7 F L426 | 90 | Bates's recall as a live-calendar event | Owed: Gate 90 (not yet written) |
| XL-034 | Gate 7 F L427 | 92 | The prices this gate adds (C6); F047 is per follower (settled at Gate 12, ED-223) | Owed: Gate 92 (not yet written) |
| XL-035 | Gate 7 F L428 | 94 | XQ-26, XQ-31, XQ-35, XQ-36 and MI-153's cast check with the story thread; DOC-04 citations checked against the live revision | Owed: Gate 94 (not yet written) |
| XL-036 | Gate 8 F L530 | 2 | Its worked example's duel hand-off is answered: watch, bet and second in Era 1; fighting in Era 2 (A6) | Written: Gate 2 D, field 4 ("to be confirmed with the story thread at Gate 8") |
| XL-037 | Gate 8 F L531 | 4 | Day 1 starts at the close; H1 at once; no sandbox costs before Day 1 (A4); the first certificate needs clean cash (B3); I14 does not apply to the Krane's head (B4; XC-08; XF-555) | Written: Gate 4 A, D (H1 at once), B, I14 (the Krane's head: Gate 12 note) |
| XL-038 | Gate 8 F L532 | 5 | No track progress before Day 1 except its own MI-199 exception, which stands (A6); the Krane's head is certified as T10 says, by a house call (B4, state 5); the exceptions to T10's place and loss line and the in-game name (XC-08; XF-546; XF-555); stores start at Stranger (B3) | Written: Gate 5 A rule 2, T5 (Stranger), T10 and T16 (the Krane's head: Gate 12 notes) |
| XL-039 | Gate 8 F L533 | 7 | Death costs start on Day 1 (A4 item 3); the Krane's head is never carried from Day 1 on, so B4's drop, trophy-part and arrest rules never reach it (B4; XF-555); the halls, the Retired and the Occupants in Era 1 (E); one move book (B5); the story thread's answers to XQ-26, XQ-31, XQ-35 and XQ-36 (ED-157) | Written: Gate 7 B4 and E (the Krane's head never carried: Gate 12 note) |
| XL-040 | Gate 8 F L534 | 9 | The first trophy is HQ-bound from its first mount: defaced, never taken (B4, state 8); invasions from gang rank 1 on Day 1 | Written: Gate 9 A6 (multiplayer from Day 1) and E2 (deface only) |
| XL-041 | Gate 8 F L535 | 11 | No sandbox rumour lines in Era 1; Era 1 rumours are the story's (A2). It applies A6's class rule to each session 6 idea | Written: Gate 11 A9 and E2 (the class rule, idea by idea) |
| XL-042 | Gate 8 F L536 | 23; 87 | The black market from the first plot (B3) | Owed: Gates 23, 87 (not yet written) |
| XL-043 | Gate 8 F L537 | 45; 91 | The police and BlackStone return on Day 1; heat starts at zero; Tier 6 needs police (B3, C1); who pays them within XQ-41's limits; an arrest finds no head to take (B4) | Owed: Gates 45, 91 (not yet written) |
| XL-044 | Gate 8 F L538 | 53 | The first mount; head only; the house call; the appraisal basis that sets its fee; the restore fee after a raid (B4) | Owed: Gate 53 (not yet written) |
| XL-045 | Gate 8 F L539 | 70; 80; 81; 87 | A6's rulings on MI-181, MI-139 and MI-123 | Owed: Gates 70, 80 to 81, 87 (not yet written) |
| XL-046 | Gate 8 F L540 | 72; 73 | B5's lesson rule, the teacher rule and its deferrals (the Shuffle's teacher, the lindy teacher, the salt-hall keeper), the task rule, finishers as moves, Era 1 tricks counting toward MI-073, and its invitation at the Alibi desk for a player with no base | Owed: Gates 72 to 73 (not yet written) |
| XL-047 | Gate 8 F L541 | 87; 89 | The head arrives with the first base he owns, however owned; it moves by delivery, goes to the base he names (or his largest) when the base holding it is lost while he owns another, and back to the hold only when his last base is sold or lost (B4); a player with no base gets his deliveries at the Alibi desk (ED-161) | Owed: Gates 87, 89 (not yet written) |
| XL-048 | Gate 8 F L542 | 94 | PG-03's lines when written; L6; DOC-04 checked again at its live revision | Owed: Gate 94 (not yet written) |
| XL-049 | Gate 8 F L543 | Every gate | C0 (c): the Era 1 column of C, with A6, is the line for every row it touches | Owed: every gate it names (not yet written) |
| XL-050 | Gate 9 J L723 | 2 | Field 21 is filled by B2's mode for every row | Written: Gate 2 B, field 21 |
| XL-051 | Gate 9 J L724 | 4 | The effective stage as every cap's key (A3); the J8 cap for J8's five fees only; the meters (A3); I2's repeat rule for hitmen and Rep from one opponent; the bully cut as an I9 exception; Open Wire, invaded-job pay and the Most Wanted multiplier inside I3; the floor plan; clean buy-ins for sanctioned events; the catalogue X1 to X19 and W1 (W1 now with cars in the bay and the head's restore); the island's holding rung (XF-578) | Written: Gate 4 C (stages; island as H3: Gate 12 note), I2, I3, I8, I9 (bully cut: Gate 12 note) and J8 |
| XL-052 | Gate 9 J L725 | 5 | Head mounts carried out (X14; T10 and C); T15's war narrowed (F6); crew Notoriety is the highest member's (C2); one real-time clock for seasons and player boards (A5); T2's Rep numbers (D5, E2, F6, G5) and the progression meter (A3); ED-092's band for feuds (F4) and ED-105's for harvesting (F7), both read on effective rank (D3; ED-092 and ED-105 as amended; XF-596) | Written: Gate 5 C and H (crew Notoriety, effective rank, real-time boards: Gate 12 notes), T2, T10, T15 (Gate 12 notes), G (T2 and the meter: Gate 12 note) |
| XL-053 | Gate 9 J L726 | 6 | Brackets gate hosted events and sponsor challenges (G) | Written: Gate 6 C.1 (brackets; the mid-event challenger) |
| XL-054 | Gate 9 J L727 | 7 | Visitors' death (A3; XF-577); visit loot returns to its source or the host, never left for anyone to take (A3; XF-597); co-op downs (C3); the revenge's death costs (G5); capture, the floor plan and the recluse's store (E4); henchmen killed by players count on the outbound meter (W1) | Written: Gate 7 B4 (visitors and the visit death fee: Gate 12 notes), C3, C6 (raids by another player: Gate 12 note, ED-230) |
| XL-055 | Gate 9 J L728 | 8 | Multiplayer from Day 1; Era 1 and the postgame single-player (A6); the head defaced only (E2); a baseless player's things at the Alibi front desk (F1; ED-161) | Written: Gate 8 A6 and B4 (state 8) |
| XL-056 | Gate 9 J L729 | 21 | The sci-fi factions stay contracts only (D1) | Gate 21 (passed 10 Dec; ED-405, ED-406) |
| XL-057 | Gate 9 J L730 | 31 | Chrome harvesting between players (F7; X11, X16; Mister Spare's hold) | Owed: Gate 31 (not yet written) |
| XL-058 | Gate 9 J L731 | 35 to 46 | Every crime's invadable flag (B2); the turf tax's price inside the J8 cap (D2); police stay AI (D4); invaders' Crime Level step per area (D4); **Gate 36** builds C.13's relocation and tiers under D4's visitor rules (one move per area per real week; the tier and the owner's memory on the visitor; I2 on the robber; the take is visit loot and returns to its source; visitors' crimes never reset cooling; the host's tier shown to all, the visitor's tier as a response, lock-down shown to the visitor only) | Owed: Gates 35 to 46 (not yet written) |
| XL-059 | Gate 9 J L732 | 42 | The Velvet Syndicate's racket, and its kit if XQ-44 holds | Owed: Gate 42 (not yet written) |
| XL-060 | Gate 9 J L733 | 45 | Tier 6 crossover in invasions (D4); the hitmen's price inside the J8 cap (F5) | Owed: Gate 45 (not yet written) |
| XL-061 | Gate 9 J L734 | 46 | Player-posted contracts (A3, X13), inside the inbound meter | Owed: Gate 46 (not yet written) |
| XL-062 | Gate 9 J L735 | 47 to 54 | Hunts invadable only with Open Wire (D2); the bosses that need other players (A4); Davey's duel solo (49); Kuthulu at 4 (50); head mounts (X14, 53) | Owed: Gates 47 to 54 (not yet written) |
| XL-063 | Gate 9 J L736 | 55 to 75 | Hosting, visitors' entries and winnings, the broadcast moments, sponsor challenges and revenge (G); every new prize between players is a catalogue row under the meters | Owed: Gates 55 to 75 (not yet written) |
| XL-064 | Gate 9 J L737 | 62 | Pink slips (X10) inside both meters | Owed: Gate 62 (not yet written) |
| XL-065 | Gate 9 J L738 | 67 | Bolt Club heads between players (X15) | Owed: Gate 67 (not yet written) |
| XL-066 | Gate 9 J L739 | 74 | G3's moments and G4's callout become the broadcast template | Owed: Gate 74 (not yet written) |
| XL-067 | Gate 9 J L740 | 80 | The sneaker wall is HQ-bound (A2) | Owed: Gate 80 (not yet written) |
| XL-068 | Gate 9 J L741 | 87; 89 | Raids, loss caps, limits and grace (E); the size band with the island; the Iron Cradle plot; the island's stage rung | Owed: Gates 87, 89 (not yet written) |
| XL-069 | Gate 9 J L742 | 92 | The meters' figures, the contested-outcome threshold and the progression caps are tuned here, never removed | Owed: Gate 92 (not yet written) |
| XL-070 | Gate 10 G L578 | 2 | Field 1's ID (ED-188; A7) | Written: Gate 2 B, field 1 |
| XL-071 | Gate 10 G L579 | 19 | HNT.CAP (tranquillisers and nets, the shock nets C.14 names as a key among them) | Owed: Gate 19 (not yet written) |
| XL-072 | Gate 10 G L580 | 17, 18, 26 | The boss keys they write (elephant guns, harpoon guns and the nitrogen cannon, silver buckshot), linked from BOS `key_kit` (ED-213) | Owed: Gates 17 to 18, 26 (not yet written) |
| XL-073 | Gate 10 G L581 | 31 | CNS.FIR, firmware (Both) | Owed: Gate 31 (not yet written) |
| XL-074 | Gate 10 G L582 | 52, 62, 68, 75 | Their game codes, set under A6 before their first row (A3) | Owed: Gates 52, 62, 68, 75 (not yet written) |
| XL-075 | Gate 10 G L583 | 80 | KIT.CJM's competition shoes, in its own serial block (ED-214) | Owed: Gate 80 (not yet written) |
| XL-076 | Gate 10 G L584 | 87 | COL `display_slot` types | Owed: Gate 87 (not yet written) |
| XL-077 | Gate 10 G L585 | 11 | WPN.LEG `rumour_chain` and every rumour-grade row are read by the engine | Written: Gate 11 A10 and C (rumour-grade rows; WPN.LEG's chains) |
| XL-078 | Gate 10 G L586 | 13 to 26, 30, 33, 47 to 51, 55, 58, 61, 63, 65 to 67, 69 to 73, 78 to 80, 82, 83 | Their rows, in this format, with K1 to K4 read against B and E | Owed: Gates 13 to 26, 30, 33, 47 to 51, 55, 58, 61, 63, 65 to 67, 69 to 73, 78 to 80, 82 to 83 (not yet written) |
| XL-079 | Gate 10 G L587 | 23 | Makers (`maker`) for arms | Owed: Gate 23 (not yet written) |
| XL-080 | Gate 10 G L588 | 27 | `combat_stats` keys and ranges for weapons, armour and ammo | Owed: Gate 27 (not yet written) |
| XL-081 | Gate 10 G L589 | 28, 34, 54, 76, 88 | Each integration gate runs E2's checks over its phase | Owed: Gates 28, 34, 54, 76, 88 (not yet written) |
| XL-082 | Gate 10 G L590 | 29 | CHR family codes (body-map slots), checked against A6 before use | Owed: Gate 29 (not yet written) |
| XL-083 | Gate 10 G L591 | 62, 63, 65, 75 | Vehicles' seats and trunk per model (A5; XF-520) | Owed: Gates 62 to 63, 65, 75 (not yet written) |
| XL-084 | Gate 10 G L592 | 77, 81 | `read_value`; release dates | Owed: Gates 77, 81 (not yet written) |
| XL-085 | Gate 10 G L593 | 92 | `web_markup`; checks and retunes every price, those its catalogue gates set without a Gate 4 row included (ED-212) | Owed: Gate 92 (not yet written) |
| XL-086 | Gate 10 G L594 | 24 to 89 | Their SPC IDs (A7) | Owed: Gates 24 to 89 (not yet written) |
| XL-087 | Gate 10 G L595 | 93, 94 | Re-run A6's collision check against the map's and the story's schemes | Owed: Gates 93 to 94 (not yet written) |
| XL-088 | Gate 10 G L596 | 95 | Fills the file | Owed: Gate 95 (not yet written) |
| XL-089 | Gate 11 J L586 | 2 | Field 19 is filled by naming a subject kind, candidates, sources, tells and a clock (C) (other side: Every spec) | Written: Gate 2 B, field 19 |
| XL-090 | Gate 11 J L587 | 5 | The phone shows no rank; the Ledger stays off the phone; Insight's weekly lead (B16) (other side: T7, T10, T15) | Written: Gate 5 B: T7, T10, T15 (no rank on the phone; the Ledger stays off it) |
| XL-091 | Gate 11 J L588 | 7 | Henchmen on watch (B13); the Retired found by habit (other side: Henchmen's wages and injuries) | Written: Gate 7 C2 (henchmen's wages and injuries) and C1 (the Retired) |
| XL-092 | Gate 11 J L589 | 8 | A9 and E2 apply A2 and A6 (other side: The era line) | Written: Gate 8 A2 and A6 |
| XL-093 | Gate 11 J L590 | 12 | Reads field 19 in every Phase 1 spec, including any fixed subject a gate adds to A10 (other side: Integration) | Checked here (Gate 12) |
| XL-094 | Gate 11 J L591 | 22 | Legendary chains are contested subjects, each link among at least 4 candidate sites; one of a kind, the chain live while nobody in that world holds it; taken only by NPCs; sale, loss and relocation are Gate 22's, bound by Gate 9 A3, Gate 10's once-per-world rule, ED-215 and Gate 4 I14 (A6; ED-221) (other side: WPN.LEG rows and `rumour_chain` (Gate 10)) | Owed: Gate 22 (not yet written) |
| XL-095 | Gate 11 J L592 | 25 | Roaming skins' route rules, kept to MI-046's Pylon Line; Chop Radio and its wall (A5, B17) (other side: The skins, the carriers' list, which skins are contested) | Owed: Gate 25 (not yet written) |
| XL-096 | Gate 11 J L593 | 36 | Relocation's sites and regulars (A5, B11) (other side: Robbery, and the shell left behind) | Owed: Gate 36 (not yet written) |
| XL-097 | Gate 11 J L594 | 40, 63 | Chop-shop chatter (B6); the scanner fitting (other side: Garages and fittings) | Owed: Gates 40, 63 (not yet written) |
| XL-098 | Gate 11 J L595 | 42 | Loyal workers' leads (B7) (other side: The workers) | Owed: Gate 42 (not yet written) |
| XL-099 | Gate 11 J L596 | 44 | Heist intel as leads (C) (other side: Heists) | Owed: Gate 44 (not yet written) |
| XL-100 | Gate 11 J L597 | 45 | Set-ups, stings and the Watcher (other side: Police and escalation) | Owed: Gate 45 (not yet written) |
| XL-101 | Gate 11 J L598 | 46 | Concierges as informants (B12) (other side: The Alibi Hotels) | Owed: Gate 46 (not yet written) |
| XL-102 | Gate 11 J L599 | 47 to 50 | Tracks, buoys, bait, the night call-in (B9 to B10); at least 4 lairs (XQ-47), except where A10 keeps an idea's fixed lair (the Wolfman and the Blob at 48, the Ghost Yachts' fog bank at 49 and 51, Davey at 49) (other side: Boss sheets) | Owed: Gates 47 to 50 (not yet written) |
| XL-103 | Gate 11 J L600 | 61 | Strays' haunts (C) (other side: The rival roster) | Owed: Gate 61 (not yet written) |
| XL-104 | Gate 11 J L601 | 70, 72, 73 | Teachers as persons with schedules; MI-066's masters fixed at their posts, pointed to only by lesson lines and clues (A10) (other side: The teachers) | Owed: Gates 70, 72 to 73 (not yet written) |
| XL-105 | Gate 11 J L602 | 74 | The four radio slots are rumour items, not broadcasts (other side: Broadcast moments) | Owed: Gate 74 (not yet written) |
| XL-106 | Gate 11 J L603 | 87 | The cork board and base radio fittings (other side: Bases) | Owed: Gate 87 (not yet written) |
| XL-107 | Gate 11 J L604 | 90 | Events' intervals and the drought, snow and eclipse dates (ED-197); the cache clock's season (A5; ED-215) (other side: The world clock) | Owed: Gate 90 (not yet written) |
| XL-108 | Gate 11 J L605 | 92 | Paid leads and fittings; the web store's prices (other side: The spreadsheet) | Owed: Gate 92 (not yet written) |
| XL-109 | Gate 11 J L606 | 93 | The seed's candidates are the map's places (other side: Map sync) | Owed: Gate 93 (not yet written) |
| XL-110 | Gate 11 J L607 | 9 (passed 9 December) | Gate 9 sets none of this, so this gate rules it (ED-218; a3 M-4): a hosted world runs on the host's seed, its subjects and clocks being the world's state (Gate 9 A2: "boss spawns and their clocks"); the Lead Book travels with the character, but a lead belongs to the world it was heard in, reads as another city's elsewhere and cannot be chased there; no game action hands a lead between players; no other player's raid takes or holds a legend (A6; ED-221); the web store's scam rate reads only NPC buyers' vouches (D4) (other side: Gate 9 A2's table; Gate 12 records the Lead Book beside it) | Written: Gate 9 A2 (boss spawns and their clocks; the Lead Book: Gate 12 note; ED-218) |
| XL-111 | Gate 5 E L211 | Money (Gate 4 B) | T1 D: The laundry, after the first hour (pay waits in the room safe until A) | Written: Gate 4 A, B, D, I1, I8 |
| XL-112 | Gate 5 E L214 | Travel; the haul (Gate 4 A) | T1 A: The vault and the hotel transfer | Written: Gate 4 A, B, D, I1, I8 |
| XL-113 | Gate 5 E L215 | Kit Rating (Gate 6) | T1 S: The hidden floor's gear for every activity | Written: Gate 6 G (S-rank gear, sponsor parts, unique kit) and I |
| XL-114 | Gate 5 E L217 | Heists (Gate 44) | T1 S, with T11 Journeyman safecracker: The retired safecracker's chain | Owed: Gate 44 (not yet written) |
| XL-115 | Gate 5 E L218 | Multiplayer (Gate 9) | T2 rank 3: Invading gangs at war with yours, anywhere | Written: Gate 9 C2, D2, D3, F6 |
| XL-116 | Gate 5 E L220 | Gate 9 | T2 rank 5: Lead a two-invader crash on high-Notoriety crews | Written: Gate 9 C2, D2, D3, F6 |
| XL-117 | Gate 5 E L221 | Bases (Gate 89) | T2 rank 6: Base raids on rival players | Owed: Gate 89 (not yet written) |
| XL-118 | Gate 5 E L226 | Gate 9 | T3 level 2: You can be invaded | Written: Gate 9 C2, D2, D3, F6 |
| XL-119 | Gate 5 E L229 | The garage (Gates 63 to 65) | T4 a Welch: Every tuner garage is locked until the blood-tax is paid | Owed: Gates 63 to 65 (not yet written) |
| XL-120 | Gate 5 E L230 | The Night Ring (Gate 60) | T4 a crew sticker: Claim a pull-off parking row | Owed: Gate 60 (not yet written) |
| XL-121 | Gate 5 E L231 | Sneakers (Gate 80) | T12 a Gold Cage win: Updraft's signature line | Owed: Gate 80 (not yet written) |
| XL-122 | Gate 5 E L232 | Cards (Gate 83) | T12 a bracket win: Your own card: rookie, then Foil, Patch and 1-of-1 (a readout too, F.4) | Owed: Gate 83 (not yet written) |
| XL-123 | Gate 5 E L234 | Kit Rating (Gate 6); C.9's hp cap | T17 Sponsored and Works Driver: Free parts, stickers, the prototype (gear Gate 6 rates; never sold) | Written: Gate 6 G (S-rank gear, sponsor parts, unique kit) and I |
| XL-124 | Gate 5 E L237 | Kit Rating (6) | T5 Friend of the House: Rare stock, including competition gear | Written: Gate 6 G (S-rank gear, sponsor parts, unique kit) and I |
| XL-125 | Gate 5 E L238 | SB-045; Gate 86 | T6 Client: A Fashion Week invitation | Owed: Gate 86 (not yet written) |
| XL-126 | Gate 5 E L241 | The resale floor (SB-037); T2; rackets (Gate 42) | T7 high Street: The back door on release day; corner crews talk to you, and a Colours read changes who will join your crew and what corners pay you (GDD section 4's dressing: "NPC respect, gang recruitment, and corner payouts"; Gate 42 sets the payout change inside Gate 4's rates) | Owed: Gate 42 (not yet written) |
| XL-127 | Gate 5 E L242 | Gate 45 | T7 high Presence during a crime: Witnesses remember you; personal heat cools more slowly | Owed: Gate 45 (not yet written) |
| XL-128 | Gate 5 E L243 | T1; raids | T8 F or R: The crew's pilot role; air smuggling; rooftop raid entry | Written: Gate 5 T1 (same gate); raids: Gate 9 E (written); Owed: Gate 89 (bases, not yet written) |
| XL-129 | Gate 5 E L247 | Bases (Gate 89) | T9 any rank: The stable's size is capped by your bases' operation slots and bandwidth | Owed: Gate 89 (not yet written) |
| XL-130 | Gate 5 E L248 | Gate 42 | T9 rank 6: The Crown council seat, or its overthrow | Owed: Gate 42 (not yet written) |
| XL-131 | Gate 5 E L249 | T3; Gate 4 I1 | T10 entries: Certified Notoriety; The Gavel for clean earned lots | Written: Gate 4 A, B, D, I1, I8 |
| XL-132 | Gate 5 E L250 | Bases; raids; T13; Gate 11 (89; 9) | T10 a displayed full set: A set bonus (Open House Rep, morale, fear, or Insight's weekly rumour) | Written: Gate 9 C2, D2, D3, F6; Written: Gate 11 B16 (Insight's weekly lead); Owed: Gate 89 (not yet written) |
| XL-133 | Gate 5 E L251 | T4; Gate 4 I1 | T12 a champion beaten: That game's titles, and its champion's car or kit where the game stakes one | Written: Gate 4 A, B, D, I1, I8 |
| XL-134 | Gate 5 E L254 | T2; Gate 9 | T15 a feud: Can drag both players' gangs into a turf war (Gate 9 F6: the feuding pair and their crews only, once per feud; Gate 12 note, XF-566) | Written: Gate 9 C2, D2, D3, F6 |
| XL-135 | Gate 5 E L257 | Bases (Gate 89); Gate 4 D | T16 rank: How many bases of each size you can hold | Written: Gate 4 A, B, D, I1, I8; Owed: Gate 89 (not yet written) |
| XL-136 | Gate 4 J8 L530 | 66 | The war-rig build: Tier 3 to tier 5 gear prices ($400k to $5M a part) | Owed: Gate 66 (not yet written) |
| XL-137 | Gate 4 J8 L531 | 49 | Pressure-seal refits for subs: 10% of the sub's price per refit | Owed: Gate 49 (not yet written) |
| XL-138 | Gate 4 J8 L532 | 31 | Chrome's daily meds and servicing: Drawn with upkeep; under 2% of the chrome's price per in-game week | Owed: Gate 31 (not yet written) |
| XL-139 | Gate 4 J8 L533 | 85 | The street label's laundering capacity rising with sales (SB-044): From B's $500k a day at 12%, up to a tower front's $1M; the simulation leaves the label out (B) | Owed: Gate 85 (not yet written) |
| XL-140 | Gate 4 J8 L534 | 89 (with XQ-30 and XC-04) | BlackStone's foreclosure fee: More than the plot's price: fast and expensive | Owed: Gate 89 (not yet written) |
| XL-141 | Gate 4 J8 L535 | 36 to 46, 45 | Turf tax, protection, tribute, Lo Pike's tip, contracted hitmen: No more than 10% of the target's hourly income | Owed: Gates 36 to 46 (not yet written) |
| XL-142 | Gate 4 J8 L536 | 9 | Open Wire and invaded-mission bonuses; the Most Wanted multiplier: Inside I3: they reward risk, never heat | Written: Gate 9 A3 (J8 quoted in full; Open Wire and the Most Wanted multiplier inside I3, D2, D5) and G (sponsor challenges, the revenge) |
| XL-143 | Gate 4 J8 L537 | 46 | Alibi invoices and the minibar: Small: under $50k an invoice | Owed: Gate 46 (not yet written) |
| XL-144 | Gate 4 J8 L538 | 42 | Coats, pimpmobile upgrades, the throne room, severance: Gear and floor-module prices (C.6, C.3) | Owed: Gate 42 (not yet written) |
| XL-145 | Gate 4 J8 L539 | 60 | Night Ring tolls and pull-off vending: Under $1k a toll | Owed: Gate 60 (not yet written) |
| XL-146 | Gate 4 J8 L540 | 62 | Murals: Like the sign-writer: $2k to $50k | Owed: Gate 62 (not yet written) |
| XL-147 | Gate 4 J8 L541 | 65 | Body kits, paint and labour: C.9's part bands | Owed: Gate 65 (not yet written) |
| XL-148 | Gate 4 J L543 | 6; 9; 74; 13 to 28; 29 to 34; 35 to 46; 47 to 54; 55 to 75; 76; 77 to 88; 89; 92 | Gates that take prices from here (F, J8, I): one item, one price | Written: Gate 6 G (price ladders anchored on F rows) and C.1 (buy-in bands); Written: Gate 9 A3 (J8 quoted in full; Open Wire and the Most Wanted multiplier inside I3, D2, D5) and G (sponsor challenges, the revenge); Owed: Gates 13 to 89, 92 (not yet written) |
| XL-149 | Gate 2 B field 1 | 3; 10 | Field 1: original names (Gate 3) and the spec ID (Gate 10 A7) | Written: Gate 3 A to C (names) and Gate 10 A7 (spec IDs; ED-188) |
| XL-150 | Gate 2 B field 4 | 8 | Field 4: era (Gate 8) | Written: Gate 8 A (the Era line) |
| XL-151 | Gate 2 B field 11 | 5 | Field 11: progression on Gate 5's framework and pacing | Written: Gate 5 (framework; G's play styles: Gate 12 note) |
| XL-152 | Gate 2 B field 13 | 7 | Field 13: injury, death and respawn (Gate 7) | Written: Gate 7 B (injury, death, respawn) |
| XL-153 | Gate 2 B field 14 | 4 | Field 14: prices from Gate 4's bands | Written: Gate 4 F (bands) |
| XL-154 | Gate 2 B field 15 | 6 | Field 15: the kit gap and Kit Rating math (Gate 6) | Written: Gate 6 C.4 (conversions) and D.6 |
| XL-155 | Gate 2 B field 19 | 11 | Field 19: found, not marked (Gate 11) | Written: Gate 11 C (field 19) |
| XL-156 | Gate 2 B field 20 | 74 | Field 20: broadcast moments, Gate 74's template | Owed: Gate 74 (not yet written) |
| XL-157 | Gate 2 B field 21 | 9 | Field 21: multiplayer (Gate 9) | Written: Gate 9 B2 (every register row's mode) |
| XL-158 | Gate 2 B field 22 | 12; 28; 34; 46; 54; 76; 88 | Field 22: links rows go into the cross-system table | Checked here (Gate 12) |
| XL-159 | Gate 2 B field 18 | 93 | Field 18: place requests to the map program | Owed: Gate 93 (not yet written) |
| XL-160 | Gate 3 A to C | 10; 13 to 89 | Every new name runs Gate 3's searches and rules (A, C); Gate 10 A6 keeps IDs apart | Written: Gate 10 A6 (no collision with other schemes); Owed: Gates 13 to 89 (not yet written) |
| XL-161 | Gate 1 B | 12; every owning gate | The register: each owning gate marks its part done (now in Gate 12 C, ED-226) | Checked here (Gate 12) |
| XL-162 | Gate 5 E L245 | World bosses (49, 50); T10 | T8 U: Sea-floor targets and the hunts that need a sub; the trench register (MI-199) | Written: Gate 5 T10 (same gate); Owed: Gates 49 and 50 (not yet written) |
| XL-163 | Gate 2 B field 12 | 6 | Field 12: each customization says whether it changes play, with its stat and Gate 6 range | Written: Gate 6 G (ranges the catalogue gates must stay inside) and C.6 (tricks) |
