# Gate 12: Foundations integration check (version 2)

This is the deliverable of roadmap Gate 12 (`../01_roadmap.md`, "12. Foundations integration check"). It needs Gates 1 to 11, which have all passed (the checker, `tools/check_gates.py`, prints "Passed gates on record: 11 [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]" and OK on 9 December 2026 at 07:29Z). Every gate from 13 on needs this one.

**Roadmap entry.** Deliverable: "A cross-check of Gates 1 to 11 against each other, a revised register, and a gap list for the idea man's session 2." Acceptance: "(1) No contradiction between the foundation gates. (2) Every XG row still has an owning gate. (3) The economy, stats and progression models agree on every shared number. (4) Idea session 1's adopted ideas that land in Phase 1 are carried. Every cross-system link of the phase is in the cross-system table, with both sides written or the owing gate named."

**Every number in this gate is a tuning placeholder (program R-10).** This gate sets almost none of its own. Where it states one (the steady player's hours a week, ED-228), it is a placeholder like the rest, and the numbers still add up.

**What it holds:**
- **A.** How the cross-check was done.
- **B.** Acceptance (1): every seam between the foundation gates, the contradictions this gate found, and how each now stands.
- **C.** Acceptance (2): the revised register, all 147 XG rows (Gate 1's 146 and XG-147, Rachel's XD-10, added here) with their owning gates and every Phase 1 part marked.
- **D.** Acceptance (3): the shared numbers of the economy, stats and progression models, side by side.
- **E.** Acceptance (4): the ideas that land in Phase 1, and the cross-system table (`cross_system_table.md`, 163 links).
- **F.** The notes this gate added to passed gates (ED-222), with their archives.
- **G.** The gap list for idea session 2 (arms, legends, prototypes).
- **H.** C0 (a) to (l).
- **I.** Decisions, ledger rows and questions.
- **J.** Links.
- **K.** Record (the author's self-check).
- **L.** Fixes in version 2 (attempt 1's findings, `../reviews/gate-12/findings_a1.md`).

**Read for this gate (9 December 2026):** Gates 1 to 11 at the commit this gate was written on, each with its record and links sections; `../00_program.md`; `../01_roadmap.md`; `../02_findings_ledger.md` (every row of the type "Change to a passed gate", "Binding hand-off" and every row naming Gate 12); `../04_decisions_log.md` (every ED row that names a second Phase 1 gate: ED-026, 031, 050, 092, 105, 111, 113, 133, 136, 138, 140, 155, 165, 166, 170, 176, 182, 188, 189, 198, 209 to 211, 215, 216); `../working/sandbox_idea_ledger.md`; `../working/conflict_register.md`; `../CROSS_THREAD_QUESTIONS.md`; `../working/gate-04-model/` (`prices.py`, `data.py`); the sources the gates cite where a seam turned on them (Appendix C.1, C.2 and C.3, at `../../sources/gdd/appendix_c_rough_concepts_v2_12.md`; Appendix D's SB-048 at `../../sources/gdd/appendix_d_era2_sandbox_content_v1.md`; the map idea ledger at `../../sources/map/map_idea_ledger.md`).

---

## A. How the cross-check was done

1. **The logged seams.** Every place where a later passed gate changed, bounded or excepted an earlier one is already logged: as an amended ED row, or a findings-ledger row of the type "Change to a passed gate", "Binding hand-off" or "interaction with a passed gate". This gate read each one and checked the earlier gate's text against it (B1).
2. **The hand-offs.** Every sentence in Gates 1 to 10 that hands a question to a later Phase 1 gate ("Gate 9 decides", "Gate 7 writes", "Gate 11 applies") was listed (60 lines) and checked against the later gate's answer (B2). Mentions of the story program's own "Gate 10" (Gate 1 B1 rows 96 and 365; Gate 7's and Gate 8's source lists) are the story's gate, not this roadmap's, and are left out.
3. **Shared terms.** Every term two or more Phase 1 gates use was read in each (B4).
4. **Shared numbers.** Every number of the economy (Gate 4), stats (Gate 6) and progression (Gate 5) models that another Phase 1 gate quotes or builds on was compared (D).
5. **The register.** Every XG row of Gate 1 B was read with its owning gates, against the roadmap's 100 entries, Gate 8 C's era table and Gate 9 B2's mode table (C).
6. **Links.** Every links table of Gates 4 to 11, Gate 5 E's cross-system table, Gate 2's template fields and Gate 3's naming rule were copied into the cross-system table, each with its other side (E2).

**What counts as a contradiction here.** Two passed gates contradict each other when a builder reading both would get two different rules or two different numbers for the same thing. A later gate's rule that says it overrides an earlier one, logged in the decisions log, settles the design. But the earlier gate's text still reads otherwise until it is noted, so a builder reading only that gate would be misled. Gate 12 counts that as a contradiction to fix, and fixes it with a one-line note at the earlier rule (F; ED-222).

---

## B. Acceptance (1): no contradiction between the foundation gates

### B1. The logged seams, and how each stands now

| Seam | Gates | The rule that governs | The earlier text, before this gate | Now |
| --- | --- | --- | --- | --- |
| Whose Notoriety counts for a crew | 5 C, H; 9 C2 | The crew's highest member's (ED-166; XF-563) | Gate 5 C: "This gate's default is the host's"; H's hand-off said the same | Gate 12 notes at both places (F, N1 and N2) |
| The rank band for feuds and harvesting | 5 H; 9 D3, F4, F7 | Effective rank (Gate 9 D3), the bully cut's stronger side included (ED-092 and ED-105 amended; XF-596) | Gate 5 H: "gang rank within 2" | Gate 12 note (N3) |
| Clocks between players | 5 A (clocks), H; 9 A5 | Boards that rank players and the Street Boss season run on real time (UTC) between players; in-game time inside one world (ED-165, ED-208; XF-564) | Gate 5 A: "Every period here runs on in-game time" | Gate 12 notes (N4, N5) |
| T15's turf war | 5 B, E; 9 F6 | The feuding pair and their crews only, once per feud (XF-566) | Gate 5: "a feud can drag both gangs into a turf war" | Gate 12 notes (N6, N7) |
| The Krane's head (the first trophy) | 4 I, I14; 5 C, T10, T16, G, H; 7 B4, E; 8 B4; 9 A2, E2 | Never lost; on a wall from the first base; a raid only defaces it; moved by delivery; certified on the wall by a house call; its in-game name (ED-159; XC-08; XF-546, XF-547, XF-555). Gate 8 B4 says its rule wins where another gate's says otherwise | Gate 5 T10: "A raider can carry out a head mount"; "The R-800 skull certified"; Gate 4 I14: prizes stolen in a raid go to the reliquary; Gate 7 B4's drop | Gate 12 notes in Gates 4, 5 and 7 (N8 to N14). Gate 9 already reads "defaced only" (E2). The parts owed by Gates 45, 53, 87 and 89 stay open on XF-555 |
| A visitor's death and visit loot | 7 B4; 9 A3 | Visit loot is never left for anyone to take; a visitor's last death carries no cash (XF-577, XF-597) | Gate 7 B4: "for anyone to take" | Gate 12 note (N15) |
| The bully cut | 4 I9; 9 E1, F4 | A named exception to I9, asked for by C.4 (XF-567) | Gate 4 I9: "No payout ... changes because the player is ahead" | Gate 12 note (N16) |
| An island base's stage | 4 C, G; 9 A3 | Gate 9 counts an island as H3 (S2) until Gate 89 places it on G's ladder (ED-209; XF-578) | Gate 4 G's ladder has no island rung | Gate 12 note (N17); the rung itself stays Gate 89's (XF-578 open) |
| The progression meter against T2's pacing | 5 G; 9 A3 | 150 Rep a real week from other players (XF-580) | Gate 5 G's T2 row names only C.2's one invasion per mission per session | Gate 12 note (N18); ED-229 binds the gate that sets T2's Rep per rank; Gate 92 checks (XF-580 open) |
| Sculpting and story content (XQ-26) | 1 D; 7 A; 8 A3 | ED-026, amended twice (8 December): the story-owned pools never describe the survivor's looks; the open postgame conversations are listed in Gate 8 A3 | Gate 1 D's XQ-26 row holds the 7 December working assumption | The decisions log is the record of every XQ's answer (its own header), and Gates 7 and 8 carry the amended rule. No note needed |
| C-Note and the empire (XQ-31) | 1 D; 7 G | ED-031, answered by the story thread: every survivor may run the empire | Gate 1 D: "Moot" | As XQ-26: the decisions log holds the answer; Gate 7 G carries it |
| The base-rating curve | 6 A, G; 7 B1 | Gate 7's curve (ED-136, amended): levels 0 to 7 on start values 3 to 5; a rise to 7 counts at bracket T2 and up, 8 and 9 at T4 and up, 10 at T5 | Gate 6 G: "base 8 and up comes only from T4 play" | Agree. Gate 6 C.1's bracket caps (6 to 10) allow a rating the player already holds; Gate 7 sets where it is earned |
| Injury in the effective rating | 6 A; 7 B3 | Gate 7's injury term, at most 3 per rating (ED-140) | Gate 6 A: "Gate 7 fills the injury term" | Agree |
| Firmware and the band | 6 C.2; 7 C5 | Firmware fills the trained slot at G1 to G5 inside Gate 6's band; none in Citizen Strike; chrome-banned brackets ban chipped entrants (ED-138, amended) | — | Agree |
| Maker loyalty's discount | 4 I6; 5 T17; 6 G | T17's discount replaces store rep's, inside I6's 25% (ED-111) | — | Agree |
| The C.8 band | 2 P5; 6 C.2 | SB-020's band adopted program-wide as a proposal for Rachel (ED-113, answering XQ-02) | Gate 2 P5: "The Kit Rating band is a proposal (Gate 6, XQ-02)" | Agree, and still marked a proposal (C0 h) |
| Tier is the grade | 6 B, G; 10 B3, E2 | ED-189 (amended): tier is the grade for slot-filling gear; one price per item across Gates 4 and 6 (ED-120) | — | Agree |
| Spec IDs | 2 B field 1; 10 A7 | ED-188 (amended) | — | Agree |
| Leads and tips priced inside J8 | 4 J8; 11 B12 | Gate 11's paid leads sit inside J8's 10% cap (ED-198) | — | Agree |
| Fixed subjects | 8 A6; 11 A10 | Subjects an adopted idea or a passed gate fixes keep their place and clock (ED-216; XF-599, binding Gates 48 to 51, 70 and 72) | — | Agree. Gate 12 adds no fixed subject (Gate 11 J's row for this gate) |
| Legends | 9 A2, E4; 10 A2 (rarity); 11 A6, J | Only NPCs take a legend; sale, loss and relocation are Gate 22's (ED-215, ED-221) | — | Agree. The word "legend" is used for two different things; see B3 (4) |
| SB-020's chemistry: stats or skill | 5 H; 6 B | Skill-layer effects inside the 4-point skill sum, never in d or Kit Rating; the own-player level is Gate 7 B1's curve (Gate 6 a7 M-4; XF-491) | Gate 5 H: "SB-020's own-player level and chemistry: stats, Gate 6's" | Gate 12 note (N28); Gate 57's part stays open on XF-491 |
| Trick cost wording | 6 (version notes), C.6; decisions log ED-123, ED-128 | A trick displaces at least its worth: exactly its worth where the check is relative or split, a flat 20 KR in the band games (Gate 6 a7 M-1; XF-488, "next Gate 6 touch or Gate 12") | Version 7's note: "equal to its stated worth"; ED-123 with no pointer to ED-128; the version 6 and 3 notes | Gate 12 notes (N29 to N31) |
| Era 1 progress | 5 A rule 2; 7 E; 8 A6 | Nothing done in Era 1 earns track progress; grounded finds carry as items (ED-155, amended) | Gate 5 B's note: "The one Era 1 piece is MI-199's logbooks" | Agree: Gate 5's line is about track progress, which Gate 8 A6 also withholds until the Era 2 act |

### B2. Hand-offs between Phase 1 gates, and their answers

| Asked by | Asked of | The question | The answer |
| --- | --- | --- | --- |
| Gate 2 D, field 4 | Gate 8 | MI-181's era split for the duels | Gate 8 A6: watch, bet and second in Era 1; fighting in Era 2 |
| Gate 2 P5, B field 15 | Gate 6 | The Kit Rating band (XQ-02) and the conversions | Gate 6 C.2 and C.4 (ED-113, ED-114); the duelling society keeps Gate 2's own rule (Gate 6 D.6) |
| Gate 1 D, XQ-25; Gate 1 C | Gate 3 | The naming rule and every borderline name | Gate 3 A to G |
| Gate 4 E3 | Gate 9 | The sponsor challenge's host and revenge (XQ-27 to XQ-29) | Gate 9 G4 and G5 |
| Gate 4 J8 | Gate 9 | Open Wire, invaded-job pay and the Most Wanted multiplier inside I3 | Gate 9 D2 and D5 |
| Gate 5 C, H | Gate 9 | Whose Notoriety counts for a crew; the rank band; one clock across players | Gate 9 C2, D3, F4, F7 and A5 (B1) |
| Gate 5 H | Gate 11 | The phone's pages, including the Ledger | Gate 11 D (no rank on the phone; the Ledger stays off it) |
| Gate 6 A, G, I | Gate 7 | The level curve and the injury term | Gate 7 B1 and B3 |
| Gate 7 F | Gate 9 | Capture of crew in raids ("Gate 9 may add capture") | Gate 9 E4 |
| Gate 7 C1, C7 | Gate 8 | The halls, the Retired and the Occupants in Era 1 | Gate 8 E |
| Gate 7 C7 | Gate 11 | The billboard man's sightings | Gate 11 B12 (in part: findings_a5 M-7, XF-614) |
| Gate 8 A6, F | Gate 11 | The class rule, idea by idea, for map session 6 | Gate 11 E2 |
| Gate 8 B4, F | Gate 9 | Raids deface the head, never take it | Gate 9 E2 and W1 |
| Gate 10 G | Gate 11 | WPN.LEG's `rumour_chain` and rumour-grade rows | Gate 11 A10, C and J |
| Gate 11 J (D4, ED-218) | Gate 12, for Gate 9 | Record the Lead Book beside Gate 9 A2 | Gate 9 A2's Grudge Book row (Gate 12 note, N37) |
| XF-598 (Gate 11 a1 M-11) | Gate 12 | Check Gate 11 C's systems against DOC-04 19.4 | B2a below |
| Gate 6 I; Gate 11 J | Gate 12 | Check Gate 6 against Gates 4, 5 and 7; read field 19 in every Phase 1 spec | D (the numbers) and E2. No Phase 1 gate is a spec under R-4 with its own field 19, and Gate 11 A10's fixed subjects are unchanged by this gate |

Every hand-off between two Phase 1 gates has its answer in a passed gate.

### B2a. Gate 11 C against DOC-04 19.4 (XF-598, Gate 11 a1 M-11)

Gate 11 C names its systems by register row, and Gate 1 B gives each register row its 19.4 row (DOC-04 at rev 212, as Gate 1 read it). Read through Gate 1 B:

| Gate 11 C's system | Register rows | DOC-04 19.4 rows |
| --- | --- | --- |
| Roaming weapon skins | XG-055 | 113 |
| World bosses (C.14) | XG-013, 015, 020, 030, 031, 032, 043 to 047; XG-086, 100, 106 | 36, 42, 48, 61, 62, 63, 101 to 105; XG-086 comes from Appendix C (Gate 1 B2) and XG-100 and XG-106 from Rachel's asks (B4), with no 19.4 row |
| Ghost Yachts | XG-012 | 35 |
| Hauntings and the Ghost Crushers | XG-002, XG-054 | 10, 112 |
| Hangar 18-B's saucer | XG-010 | 30 |
| The Floor 13 vault | XG-006 | 18 |
| Radio as a rumour source | XG-087 | 124 |
| Relocated stores, Strays, legendary weapons, the Alibi's hidden floor, street performers' moves, exploration finds, fishing runs | XG-085, 083, 093, 084, 104, 108, 113, 105, 111 | None: these rows come from Appendix C (Gate 1 B2), the GDD's lines (B3) or Rachel's asks (B4), not from 19.4 |
| MI-066's masters; the Retired | Gate 8 B5; Gate 7 (MI-153) | None: map ideas |

So every row of Gate 11 C now has its 19.4 row named, or is shown to have none. Whether any "no markers" system is missing from Gate 11 C was Gate 11's acceptance 1, met at its attempt 5. XF-598's O-1, one line for each candidate place, true and false, at every rung, is each owning gate's work under template field 19 (Gate 2). Each phase's integration gate checks it.

### B3. Contradictions this gate found, and how each is resolved

1. **Hours of play by play style (Gate 2 against Gate 5).** Gate 2's field 11 asks for "the hours to each tier for three play styles: casual, steady and grinder", and its worked example gave different hours of play to each (casual 8 and 30, steady 5 and 20, grinder 4 and 15). Gate 5 G, written later, rules that a casual player (about 5 hours a week) and a grinder (about 20) "need the same hours of play, spread over a different number of real weeks". The exception is a limit: a real-time limit costs the grinder more hours. A spec gate following Gate 2's example would break Gate 5 G's pacing rule (the same hours of play to a tier for every style). **Resolved (ED-228):** field 11 now reads by Gate 5 G, with steady at about 10 hours a week. The example table keeps its steady figures for all three styles and adds the real weeks. Its anti-farming refusal runs in game time, so it costs every style the same. Gate 12 notes in Gate 2 B and D (N19, N20).
2. **Premium Tier's unit (Gate 4 against Gate 7).** Gate 4 F047 prices Premium Tier at "$25k per in-game week". Gate 7 C5 charges "$25k per follower per in-game week" and left Gate 92 to confirm. That gives two prices for one thing, and Gate 7 F's own row hands the question on. **Resolved (ED-223):** per follower. Bandwidth (F048) is per slot, and every other Bates cost scales with the empire (C.1, C.3). A flat fee would be a sink that buys nothing worth choosing (Gate 4 H's purpose test). F047 is outside Gate 4 D's simulation (`../working/gate-04-model/data.py` never reads it), so no hour in D changes. Gate 4's text, workbook and `prices.py`, and Gate 7 C5 and F, now read the same (N21 to N23).
3. **"T1" to "T5" mean two things (Gate 5 against Gates 6, 7 and 9).** Gate 5 numbers its tracks T1 to T17; Gate 6 C.1 names its brackets T1 Street to T5 Championship. Both are used in the same tables. Gate 6 I's row for Gate 5 reads "T12's ladders take C.1's five brackets ... T5's Friend of the House stock and T1's hidden floor", where T5 and T1 are tracks. Gate 7 B1's "7: T2 or higher" means brackets. The meaning is clear from context in every Phase 1 line, so no rule contradicts, but a builder can misread. **Resolved (ED-224):** no relabelling of passed gates. Where a line could be read either way, later gates write "bracket T3" or "track T5" ("Gate 5 T5" also serves). Gate 12 notes the rule in Gate 6 C.1 (N24).
4. **"Legend" means two things (Gates 7 and 9 against Gates 10 and 11).** Gate 7 C1's "retired legends" are MI-153's seven people, the Retired. Gate 10's rarity "Once-per-world (legends, Gate 22)" and Gate 11's legends are weapons. Gate 9 A2's "legends (Gate 7 C)" and E4's "a named crew member or legend" mean the people. Gate 11's attempt 5 critic misread the A2 line as weapons (findings_a5 M-9, XF-616). **Resolved (ED-225, amended in version 2):** from Gate 12 on, "legend" alone in new text means a legendary weapon (Gate 22), and the people are "the Retired" (Gate 7 C1). Older lines are read by ED-225: Gate 7 C6, Gate 9 A2, W1 and E4, and ED-146 mean the people. Gate 12 notes in Gate 9 A2 and E4 (N25, N26), Gate 7 C6 (N32) and Gate 9 W1 (N35).
5. **The progression meter against T2's pacing (Gate 9 against Gate 5).** No number disagrees yet, because no gate has set T2's Rep per rank. But Gate 5 G's T2 row named no real-time limit while Gate 9's meter is one. **Resolved:** N18 names the meter there, and ED-229 binds the gates that set T2's Rep per rank (Gate 5 T2's owners, Gates 36 to 46) to keep Shot Caller reachable inside Gate 5 G's pacing. Gate 92 checks it (XF-580).

6. **Followers lost in a raid (Gate 7 against Gate 9; found by attempt 1, R-1).** Gate 7 C6's "A raid lost" row sends followers "As henchmen", who die, and a dead follower's chip is lost. Gate 9 W1 and E4 say a follower downed by a player reboots through Brain-Link at no cost and is never captured, citing a Gate 7 C5 rule that C5 does not hold. Gate 9 also narrows Gate 7 in two smaller ways: henchmen are downed, not killed, once the raided world's outbound meter is full (A3), and a visit charges no death fee (A3), while Gate 7 B4's fee line still read $10k at a clinic. **Resolved (ED-230):** in a raid by another player, a downed follower reboots at no cost, is never captured and is no W1 loss. In an NPC raid (C.3), Gate 7 C6 stands: followers die as henchmen do and the chip is lost. Gate 9's "Gate 7 C5" reads as ED-230. Gate 12 notes at Gate 7 C6 (N32) and B4's fee line (N34), and at Gate 9 W1 (N35) and E4 (N36).

No other contradiction was found. Section D lists the shared numbers, which all agree.

### B4. Shared terms, read in every gate that uses them

| Term | Defined in | Used in | Same meaning? |
| --- | --- | --- | --- |
| One in-game day is one hour of play | Gate 4 J2 (ED-069) | 5 A, 7 B2, 9 A5, 11 A5 and G | Yes. Between players, Gate 9 A5's real-time windows (B1) |
| Cash colour (clean, dirty, mixed counts as dirty) | Gate 4 B, I8 | 5 T10, T15; 7 C3; 9 A3, D5; 11 B12 | Yes |
| Stage S1 to S4 (net worth with its holding) | Gate 4 C | 9 A3 ("effective stage"); 11 (S1's rate) | Yes |
| Era 2 stages E2-0 to E2-3 (the turn, the postgame, Day 1, Found) | Gate 8 A3 | 7 B4 (Day 1), 9 A6, 11 A9 | Yes. A different label from Gate 4's S1 to S4, so the two never collide |
| Grade G1 to G5 (G0 stock) | Gate 6 B | 7 B1, C5; 10 B3, E2 | Yes; tier is the grade (ED-189) |
| Bracket T1 to T5; track T1 to T17 | Gate 6 C.1; Gate 5 B | 7 B1; 9 G1 | Yes, by context; ED-224 for later gates (B3, 3) |
| Notoriety and its levels 0 to 5 | Gate 5 C | 9 D2, D3 (worked case: a completed tower and a full Ledger, 19 points, level 4) | Yes |
| Effective rank | Gate 9 D3 | 5 H (Gate 12 note) | Yes |
| Kit Rating, band and penalty | Gate 6 B, C | 2 P5, field 15; 5 T1, T5, T17; 7 C5; 9 G4 | Yes |
| Condition and wear | Gate 6 E | 7 B4 (−10 condition on death); 10 B3 | Yes |
| The Ledger (T10) and the Lead Book | Gate 5 T10; Gate 11 A8 | 8 B4; 9 A2; 11 D | Yes: two different books, never confused in the text |
| Found (no markers) | Gate 2 P7; Gate 8 A3 (E2-3); Gate 11 A7 | 5 A rule 4; 7 C1 | Yes |
| The Retired; a legend | Gate 7 C1; Gate 22 (via Gates 10 and 11) | 7 C6; 9 A2, W1, E4 | Two things under one word; ED-225 (B3, 4) |
| Play style | Gate 4 C (the Hustler, the Mogul, the Competitor: mixes of activities by stage); Gate 5 G and Gate 2 field 11 (casual, steady, grinder: hours a week, ED-228) | 4 D; 9 A3 (meters at Gate 4 C's lowest style); 2 D | Two things under one phrase. Gate 4's styles are what a player does; ED-228's are how long a week they play. A later gate writes "activity mix" for Gate 4 C's sense and "hours a week" for ED-228's |
| Mode (solo, co-op, competitive, invadable; Rule; World) | Gate 9 B1 | 2 field 21; every register row (C) | Yes |
| The Krane's head | Gate 8 B4 | 4, 5, 7, 9 | Yes after N8 to N15 (B1) |

### B5. Names across the gates

Gate 3's renames are kept in Gates 4 to 11. Every old name Gate 3 D replaces was searched for in Gates 4 to 11 (59 pairs). Each place an old name stands is one of the following:
- a roster vehicle name marked † "await renames XO-11 and XO-20" (Gate 4 F021 to F035), because roster names are the roster thread's until Rachel rules (ED-005; the roster rule in program section 7);
- a GDD name quoted with its pending rename ("the GDD's 'Samoa Shredder' stays until the GDD thread records it", Gate 4 E3);
- a source quoted as a design label (Gate 9 D1 quotes C.2's "nobody recruits the Girl Scouts", which Gate 3 A2 allows in design labels only).

New names in Gates 4 to 11 come from session 1, from the map's ideas, or from the story's canon (for example the Gavel, MI-116; Chop Radio, MI-046; the Plat Room, MI-097; the Lens and *Fortuna Living*, SB-048; Mister Spare, SB-011). Gate 3 A3 leaves the map's and the story's names to their owners. Mister Spare is a session 1 name that Gate 3 E1's list does not show. It is a common-words name (Gate 3 E's own rule clears those), and Gate 31, where SB-011 lands, runs Gate 3's check on it (XF-620).

---

## C. Acceptance (2): the revised register

**Every one of the 147 XG rows has an owning gate, and every owning gate is a roadmap entry whose deliverable covers the row.** The table below gives every row, read against the 100 roadmap entries. It records where each Phase 1 part is done and Gate 9 B2's mode. Gate 8 C gives each row's Era 1 and Era 2 state and is not repeated here. From Gate 13 on, a gate that owns a row marks its part done in this table (ED-226; Gate 1 B carries a Gate 12 note pointing here). Each phase's integration gate revises it.

**Changes since Gate 1.**
- Gate 8 C added Gate 7 as an owner of XG-004 (the Pavilion booths, Gate 7 C5) and Gate 53 of XG-044 (the tiger's mount).
- Gates 2 and 8 marked their parts done in Gate 1 B. The other Phase 1 parts (Gates 3, 4, 5, 6, 7, 9 and 11) are marked here for the first time.
- **XG-147 is added (ED-231): Rachel's XD-10, the shadow web store** (ED-132, 8 December, after Gate 1 passed). Program section 1 item 1 counts every Rachel direction in the register. Gate 89 owns the store's whole spec; Gates 10 and 11 have written their parts; Gates 23, 35, 45 and 92 keep the parts the roadmap gives them.
- **XD-11** (ED-133, Brain-Link by surgery and firmware) needs no row of its own: it is named in XG-004, and Gate 7 C5 is its Phase 1 part (ED-138, ED-139). XG-109's Brain-Links are the same line in raids. Rachel's other directions since Gate 1 are process directions (XD-02, 03, 06, 08, 09, 12, 12a) or a reading inside an existing row (XD-07's dance style, Gate 72).
- No row lost its owner.
- No owning gate was renumbered by the roadmap's later versions (version 7's change to Gate 70 added the duelling society to it and moved no row).

**Rows Gate 12 owns.** XG-103 ("you fill in the gaps"): its Gate 12 part is the gap check, section G.

| XG | Row | Owning gates (Gate 1 B, with Gate 8's additions) | Phase 1 parts: done where | Mode (Gate 9 B2) |
| --- | --- | --- | --- | --- |
| XG-001 | The two registers | 2 (pillars, tone) | Gate 2 P14 | Rule |
| XG-002 | Haunted Victorian mansions | 8; 45 (hauntings as escalation) | Gate 8 C1 | World |
| XG-003 | The DARPA Portal Ring | 8 (era state only; the ring is story Gate 94 and the map's) | Gate 8 C1 | World |
| XG-004 | The Bates Pavilion and its Brain-Link line (with XD-11's surgery chip and firmware, ED-133) | 71; 8; 7 (Gate 8 C1 adds it); 29 (the chip as a body-map entry, ED-285) | Gate 8 C1; Gate 7 C5 (the Pavilion booths; XD-11's chip and firmware, ED-138, ED-139); Gate 29 7.11 (the chip entry; pending its pass) | World; solo (a service) |
| XG-005 | Supertower penthouses | 87; 89 | — | Solo, raidable |
| XG-006 | The Floor 13 robotics vault | 44 (heist target); 8 | Gate 8 C1 | Solo, co-op, invadable |
| XG-007 | Laser perimeters on the Cliffs | 36, 44 (security); 8 | Gate 8 C1 | Solo, co-op, invadable |
| XG-008 | The cliffside tech lab and its prototypes | 20 | — | Solo, co-op, invadable |
| XG-009 | Rookwood Manor's raincloud | 8 (world state only) | Gate 8 C1 | World |
| XG-010 | Hangar 18-B's saucer | 21; 40 (never certifiable, C.7) | — | Solo, co-op, invadable |
| XG-011 | Sub-Pen 09 drydock | 68 | — | World; solo, competitive |
| XG-012 | Ghost Yachts | 8; 49 | Gate 8 C1 | Solo, co-op; invadable with Open Wire |
| XG-013 | The Megalodon and the Movie Kraken | 49 | — | Co-op (C.14: 2 to 4 players) |
| XG-014 | The cursed woods shrine | 22; 8 | Gate 8 C1 | Solo; goods |
| XG-015 | The genetics hatch and the raptor | 48 | — | Solo, co-op; invadable with Open Wire |
| XG-016 | The Bell-UFO crater | 21; 68 (the Bell isotope core) | — | Solo, co-op, invadable |
| XG-017 | The Men In Suits' hangar | 21; 44 | — | Solo, co-op, invadable |
| XG-018 | The Lab Coat Cabal's observatory | 21; 44 | — | Solo, co-op, invadable |
| XG-019 | The Velvet Bunker | 71 | — | Solo, competitive |
| XG-020 | The Crater Graboids (in game: the Crater Sappers, ED-049) | 48 | — | Solo, co-op; invadable with Open Wire |
| XG-021 | The Cradle Death Race | 66 | — | Solo, competitive |
| XG-022 | The Fist Club, robots only (XQ-10) | 67 (XC-02) | — | Solo, competitive |
| XG-023 | The Smelter Pit Robot Arena | 67 | — | Solo, competitive |
| XG-024 | Constitutional Joe's chop shops | 40; 66 | — | Solo, co-op, invadable |
| XG-025 | The car crusher (in game: the Gilt Press) and the crane | 40; 66 | — | Solo, co-op, invadable |
| XG-026 | "Ruby" (DOM-22) | 61; 63 | — | Solo; goods |
| XG-027 | "Chopper" | 71 (killstreak); 21 | — | Solo; goods |
| XG-028 | The giant robot; the car-trebuchet | 66; 75 | — | Solo, competitive |
| XG-029 | Catacombs, flood tubes, the seabed | 48; 49 | — | Solo, co-op; invadable with Open Wire |
| XG-030 | The Toads and the Plague Sensei | 49 (XO-03) | — | Co-op (C.14: 2 to 4 players) |
| XG-031 | The albino sewer croc | 48 | — | Solo, co-op; invadable with Open Wire |
| XG-032 | Atlantis and Barnacle Davey's galleon | 49 | — | Co-op (C.14: 2 to 4 players); Davey solo (his duel) |
| XG-033 | Each enclave's crime-lord fantasy | 89; 53 (the tiger) | — | Solo, raidable |
| XG-034 | Genre-switching; dress codes | 77 (dress codes); 77, 89 (genre-switching) | — | Solo; goods |
| XG-035 | El Barrio | 59 to 62 | — | Solo, competitive |
| XG-036 | Troop 66's arsenal | 13, 17 (the arms are never offered to the player: this program's rule, which keeps D-61); 45 | — | World |
| XG-037 | The Chrononauts (F-13) | 21 | — | Solo, co-op, invadable (contracts) |
| XG-038 | The Lab Coat Cabal (F-14) | 21 | — | Solo, co-op, invadable (contracts) |
| XG-039 | The Men In Suits (F-30) | 21 | — | Solo, co-op, invadable (contracts) |
| XG-040 | The Fist Club as a faction | 67 (XC-02) | — | Solo, competitive |
| XG-115 | The factions' combat gimmicks | 21; 66; 76 (above-the-line gimmicks as Era 2 weapons and rigs) | — | World; solo; goods |
| XG-041 | The roster's supernatural and sci-fi cars | 61; 63 | — | Solo; goods |
| XG-042 | The monster safari | 47 to 54 | — | Solo, co-op; invadable with Open Wire; competitive (the pits) |
| XG-043 | The giant anaconda (in game: Old Wallace) | 48 | — | Solo, co-op; invadable with Open Wire |
| XG-044 | The Bengal tiger | 48; 53 (Gate 8 C1 adds it) | — | Solo, co-op; invadable with Open Wire |
| XG-045 | The clown of the drains (in game: Mister Merriment) | 48 | — | Solo, co-op; invadable with Open Wire |
| XG-046 | The vampire bat of the belfries | 48 | — | Solo, co-op; invadable with Open Wire |
| XG-047 | The bonus horrors (Glass-Eyes, the Crater Sappers, the Trillionaire Wolfman, the Scrapyard Blob) | 48 | — | Solo, co-op; invadable with Open Wire |
| XG-048 | The sky playground and the Traveling Circus | 75 | — | Solo, competitive |
| XG-049 | Cosplay transformations | 33 | — | Solo; goods |
| XG-050 | Ripperdoc chrome; Smelter mech fights | 29 to 31; 67 | Gate 29 (body map, Section 7's parts, chop-doc; pending its pass) | Solo; goods; competitive (mech fights) |
| XG-051 | Barnacle Davey and Kuthulu | 49; 50 | — | Co-op, exactly 4 (Kuthulu: C.14 Tier IV, under C1's cap); Davey solo (his duel) |
| XG-052 | Sneakers as power-ups | 80; 81; 87 (XO-02) | — | Solo; goods |
| XG-053 | Tier 6, "Super Villain" | 45 | — | World, in every mode |
| XG-054 | Ancient spirits; the Ghost Crushers (in game: the Haunt Haulers) | 45; 21 | — | Solo, co-op; invadable with Open Wire |
| XG-055 | Roaming weapon skins | 25; 11 | Gate 11 A1, A5, B17 (roaming skins as movers on MI-046's line); Gate 25 (passed 10 Dec, attempt 3) | Solo; goods |
| XG-056 | The Hall of Exploits | 53; 87 | — | Solo, raidable |
| XG-057 | Every gang fields a team | 76 | — | Solo, competitive |
| XG-058 | Pink-slip street racing | 59 to 62 | — | Solo, competitive |
| XG-059 | The Night Stalker's 3 AM race; the Beak Mk. I (DOM-23) | 61 | — | Solo, competitive |
| XG-060 | Concrete Jam | 55 to 58 (XO-01) | — | Solo, competitive |
| XG-061 | The Fist Club, the dojos, the robot league | 67; 70 (XC-02) | — | Solo, competitive |
| XG-062 | Starlight Bowling and darts | 69 | — | Solo, competitive |
| XG-063 | The Death Race and Cradle Carnage | 66 | — | Solo, competitive |
| XG-064 | Project TOMORROW | 68; 50 | — | Solo, co-op, invadable (the heist); co-op (Kuthulu, A4) |
| XG-065 | Citizen Strike | 71 | — | Solo, competitive |
| XG-066 | The Era 1 "taste-test" hustles | 8 | Gate 8 C1 | Solo, competitive (Era 2) |
| XG-067 | Bates Juice | 32 | Gate 32 (passed 9 Dec, attempt 2) | Solo; goods |
| XG-068 | Bootleg Bates Juice | 32 | Gate 32 (passed 9 Dec, attempt 2) | Solo; goods |
| XG-069 | The Dark Stalker's GDD kit | 45; 21 | — | World |
| XG-070 | Rookwood's guano cave and its Tier 6 response | 45 | — | World |
| XG-071 | The Chinchilla Kings (F-38) | 58 | — | Solo, competitive |
| XG-072 | Section 7's list of what the sandbox supports | 35; 41 (trafficking); 42 (vice, rackets); 51 (marlin); 44, 45 (paramilitary terrorism); 50, 22 (cosmic rituals) | — | Rule: each activity in its own kind |
| XG-073 | C.1 Pimp empire | 42; 89 | — | Solo, co-op, invadable |
| XG-074 | C.2 Rival gang invasions | 9; 89 | Gate 9 B, D | Invadable |
| XG-075 | C.3 Land plots and bases | 87; 89 | — | Solo, raidable |
| XG-076 | C.4 Blood feuds | 9; 89 | Gate 9 F | Invadable (feud rounds) |
| XG-077 | C.5 The robot club | 67 | — | Solo, competitive |
| XG-078 | C.6 Economy and money sinks | 4; 92 | Gate 4 (the whole model) | Rule |
| XG-079 | C.7 Certifications | 4; 40 | Gate 4 B and F (certified craft, clean cash only) | Solo; goods |
| XG-080 | C.8 Gear-gated competition | 6; 47; 55; 63; 66; 67; 69 to 73 | Gate 6 (the Kit Rating math per game) | Rule |
| XG-081 | C.9 Car parts and tuning | 63 to 65 | — | Solo; goods |
| XG-082 | C.10 Hobby stores | 4; 23; 88; and the gates below | Gate 4 F, I2, I6, I11 (prices, repeat robbery, rep discounts) | Solo; goods; invadable (robbery) |
| XG-083 | C.11 Gang street racing | 59 to 62 | — | Solo, competitive |
| XG-084 | C.12 The Alibi Hotels | 46 (the spec); 5 (the ranks); 35 (the crime list); 44 (the weekly hotel heist); 9 (player-posted and co-op contracts); 90 (the calendar); the nine sites, map Gate 76; map MI-153's retired legends are reconciled with C.12's S-rank contacts at Gate 46 (MI-153's critics' fix) | Gate 5 T1 (the ranks); Gate 9 A3 X13 and C (player-posted contracts' rules, co-op) | Solo, co-op, invadable (contracts) |
| XG-085 | C.13 Crime footprint | 35; 36; 4 | Gate 4 I2, I3, I7, I11 | Rule in the host's world |
| XG-086 | C.14 World bosses and trophies | 47 to 54 | — | Solo, co-op; invadable with Open Wire |
| XG-087 | Section 9's passes (weapons, trunk inventory, cyberware, radio and TV, heists) | Weapons 13 to 22; trunk inventory 7 and 26; cyberware 29 to 31; radio and TV as rumour sources 11, and as event broadcasts 74 (broadcast content in the story is the story's); heists 44 | Gate 7 D (trunk inventory); Gate 11 B3 (radio as a rumour source); Gate 29 (the cyberware build model; pending its pass); Gate 14 (weapons pass, its family; passed 10 Dec); Gate 26 (ammunition carry and the trunk; passed 10 Dec, attempt 2) | Solo; goods; heists co-op and invadable |
| XG-088 | Section 8's 12-to-25-hour pillars | 2 (pillar); every spec gate under R-4 (e) | Gate 2 P2, P6, P13 | Rule |
| XG-089 | "No Funny Money" | 4 (XC-01) | Gate 4 A (physical cash) | Rule |
| XG-090 | Era 2's HQ-bound persistence | 9; 87 | Gate 9 A2 (world-bound and HQ-bound) | World |
| XG-091 | Layers of play | 2 (template); C0 (a) on every gate | Gate 2 (the pillars and the template) | Rule |
| XG-092 | Every known weapon | 13 to 19; 28 | Gate 14 (bows, thrown, black powder; passed 10 Dec, attempt 1); Gate 13 (melee; passed 10 Dec, attempt 3, after parking); Gate 15 (handguns; passed 10 Dec, attempt 1); Gate 16 (SMGs, carbines and rifles; passed 10 Dec, attempt 2); Gate 17 (shotguns, machine guns, sniper rifles; passed 10 Dec, attempt 2); Gate 18 (launchers, explosives, flame and heavy weapons; passed 10 Dec, attempt 3, after parking); Gate 23 (arms makers and trade; passed 10 Dec, attempt 3); Gate 19 (less-lethal, tools and improvised weapons; passed 10 Dec, attempt 1); Gate 20 (experimental and prototype weapons; passed 10 Dec, attempt 1); Gate 21 (faction and science-fiction weapons; passed 10 Dec, attempt 1); Gate 22 (legendary and urban-legend weapons; passed 10 Dec, attempt 2) | Solo; goods |
| XG-093 | Urban-legend and experimental weapons | 20; 22 | — | Solo; goods |
| XG-094 | Basketball | 55 to 58 | — | Solo, competitive |
| XG-095 | Racing | 59 to 62 | — | Solo, competitive |
| XG-096 | The garage | 63 to 65 | — | Solo; goods |
| XG-097 | Weapon add-ons and skins | 24; 25 | Gate 24 (add-ons, the Bench; passed 10 Dec, attempt 2); Gate 25 (skins; passed 10 Dec, attempt 3) | Solo; goods |
| XG-098 | Sneaker collecting | 80 to 83; 87 | — | Solo; HQ-bound wall |
| XG-099 | Clothing lines | 77 to 79; 88 | — | Solo; goods |
| XG-100 | World bosses | 47 to 54 | — | Solo, co-op; invadable with Open Wire |
| XG-101 | Types of crimes | 35 to 46 | — | Solo, co-op, invadable |
| XG-102 | Bionic body parts | 29 to 31 | Gate 29 (slots, classes, meters; pending its pass) | Solo; goods |
| XG-103 | Fill in the gaps | Idea sessions (program section 4); gap checks at 12, 28, 34, 46, 54, 76, 88, 94 | Gate 12 G (the gap list for idea session 2) | Rule |
| XG-104 | Dance-offs and moves | 72 (with map MI-061 to MI-066 and MI-084) | — | Solo, competitive |
| XG-105 | Collecting from games and exploration | 25; 33; 80; 81; 86 (exploration finds at 11) | Gate 11 C (finds as seeded caches); Gate 25 (passed 10 Dec, attempt 3) | Solo; goods |
| XG-106 | Big-game hunting | 47 to 54 | — | Solo, co-op; invadable with Open Wire |
| XG-107 | The robot fights | 67 | — | Solo, competitive |
| XG-108 | Skateboarding | 73 (with map MI-067 to MI-073) | — | Solo, competitive |
| XG-109 | Plots, raids, Brain-Links, feuds | 9; 87; 89 | Gate 9 E and F | Raidable; invadable |
| XG-110 | Money with a purpose; certifications | 4; 40; 92 | Gate 4 (F's certified craft, H's purpose test) | Rule |
| XG-111 | Fishing trophies; trophies from exploits | 51; 53 | — | Solo, co-op; competitive (fishing contests) |
| XG-120 | Death matches and street races with lines of sight | Death matches 66; street races 59 to 62; the lines of sight are the map's, asked for at 93 | — | Solo, competitive |
| XG-112 | D-66: the Dark Stalker at Tier 6 | 45 | — | World |
| XG-113 | D-81 | 72; 73; 8 | Gate 8 B5 | Solo (moves, any time); competitive (dance competitions) |
| XG-114 | D-59: no scout is ever hurt | 45 (the troop as an obstacle in Era 2); 55, 58, 66, 67, 68, 70, 71, 76 (XQ-11) | — | Rule |
| XG-121 | D-60: the radar; the cookie business | 45 (on their radar); 42 (the cookie business as a racket the troop punishes); 36 (heat) | — | Rule |
| XG-122 | D-61: never recruited, never a partner | 7 (crew: never hireable); 13, 17 (their arms never offered, this program's rule); every crime gate | Gate 7 C (never hired, scouted, chipped or won over) | Rule |
| XG-123 | D-62, D-63: the G-Mafia's racket | 42 (the racket: extortion, blackmail, shakedowns; not sanitised, D-58); 9 (the faction's Era 2 rules) | Gate 9 D1 | Solo, co-op, invadable |
| XG-124 | D-70, D-71: voice | Every gate that writes dialogue, barks, commentary or copy (C0 (j)); checked at 74 (commentators) and 96 | — | Rule |
| XG-125 | D-68: the G-Mafia's crews | 42 (the racket and the crews); 45 (street attacks as heat); 74 (commentary); 76 (the G-Mafia's teams in every game) | — | Solo, co-op, invadable |
| XG-126 | D-69: yakuza played straight | 61 and 62 (the Kuro-Kai's touge and highway crews); 76 (their teams); 74 (commentary) | — | Rule |
| XG-127 | D-65: the escape from the Dark Stalker | 45 (the pursuit's feel, R-5); 96 (the look from D-64's character sheet) | — | Rule |
| XG-116 | XD-04: Bates sculpting | 33 (body sculpting, under XQ-20 and XQ-26); 29 to 31 (ties to bionics); 4 (the sculpting ladder) | Gate 4 E2 (the sculpting ladder); Gate 29 field 22 (the tie to bionics; pending its pass) | Solo; goods |
| XG-117 | XD-05: the island, the top plot | 4 (the plot ladder, with the island at its top); 87; 89 (the island tier; XQ-21); never Stein Island (R-8) | Gate 4 E1 (the plot ladder, the island at its top) | Solo, raidable |
| XG-118 | XD-05: commentators and replays | Each competition lists its broadcast moments: 9, 51, 52, 55 to 62, 66 to 73, 75 (the list under roadmap C0); 74 turns them into templates | Gate 9 G3 (hosted competitions' moments) | Competitive (presentation) |
| XG-119 | XD-05: sponsor challenges | 74 (sponsor challenges); 9 (across worlds and the revenge); 4 (price); 6 (gear gate). Pending on XQ-22 and XQ-27 to XQ-29 | Gate 4 E3 (price); Gate 6 C.1 (the gear gate); Gate 9 G4 and G5 (across worlds; the revenge) | Competitive (sponsor challenge) |
| XG-128 | D-09: no empire inherited | 8; 89 (6); 91 | Gate 8 B, C6 | Rule |
| XG-129 | D-14: Stein Island | R-8 at every gate; 87; 89 | — | Rule |
| XG-130 | D-17: straight until the end | 8; C0 (c) at every gate | Gate 8 A1 | Rule |
| XG-131 | D-21: the three escapes | 42 and 89 (kingpin); 85 and 86 (rap life, the label and the night); 59 to 65 (racing) | — | Rule: each escape in its own mode |
| XG-132 | D-23: stunts | 44; 59 to 62 | — | Solo, competitive |
| XG-133 | D-28: characters with depth | 56; 61; 70; 72; 73; 74; 78 to 80 (founders); every gate that names a character | — | Rule |
| XG-134 | D-29: the G-Mafia, Sneakerheads, Antifun | 76; 9; 42 | Gate 9 D1 | Solo, co-op, invadable; competitive; joinable gangs |
| XG-135 | D-31: no first-grader gimmicks (the ice cream gang example) | 21; 66; 76 | — | Rule |
| XG-136 | D-32: seedy and edgy; every group roastable | Every gate that writes copy; 74; 96 | — | Rule |
| XG-137 | D-33 with D-38 and D-43: big crime-film missions, no domestic chores | C0 (l) at every gate; 24; 26; 63 to 65; 81; 84; 87; 89 | Gate 24 (field 25; passed 10 Dec); Gate 26 (field 25; passed 10 Dec); Gate 25 (field 25; passed 10 Dec) | Rule |
| XG-138 | D-34 with D-36, D-41 and D-42: no wonky millennial humour; believable dialogue | 56; 74; every gate that writes copy | — | Rule |
| XG-139 | D-35 with D-37 and D-39: detailed matrices; adult language, no sanitising | Every gate that writes copy; 74 | — | Rule |
| XG-140 | D-40: satirical scrutiny applied consistently | 3; every gate that names a character, brand or faction | Gate 3 A2 | Rule |
| XG-141 | D-48: design on paper | Program section 1; 95 to 100 | — | Rule |
| XG-142 | D-64: the Dark Stalker's look | 45; 96 | — | Rule |
| XG-143 | D-73, D-74: the roster | 40; 59 to 66; 89 | — | Solo; goods |
| XG-144 | D-75, D-78: adopted story ideas | 94 (checked in full); C0 (b) | — | Rule |
| XG-145 | D-76: Ryo and Lev's race | 61; 62; 94 | — | Rule: solo, competitive |
| XG-146 | D-30: smarter writing for the G-Mafia and the Sneakerheads | 42; 58; 66; 74; 76; 80; 81 | — | Rule |
| XG-147 | The shadow web store (Rachel's XD-10, ED-132): listings, flash auctions, seller reputation and scams, contraband, deliveries to a base by drone, sewer pipe or bribed courier | 89 (the whole spec, ED-231); 10; 11; 23; 35; 45; 92 | Gate 10 (the schema's sold-where, markup and delivery fields); Gate 11 C, D4 (the phone and laptop; rumour-grade listings) | World; solo (a service); deliveries can be stung or intercepted (Gate 45). Era 2 from Day 1, with a base of any size (Gate 8 B3) |

---

## D. Acceptance (3): the shared numbers

Each row is a number one model sets and another Phase 1 gate quotes or builds on. "Agree" means the same figure, unit and cash colour in every gate named. One row disagreed before this gate (F047), and B3 settles it.

| # | Number | Set by | Also in | Agree? |
| --- | --- | --- | --- | --- |
| D1 | Gear and stat tiers: $25k, $100k, $400k, $1.5M, $5M a slot (F001 to F005) | Gate 4 F | Gate 6 G (C.6 stat gear; chrome rows; grade equals C.6 tier) | Agree |
| D2 | Crew upgrades: $50k to $2M per member per tier (F006) | Gate 4 F | Gate 6 G (Concrete Jam crew training, $50k to $2M); Gate 7 C2 (training, "$50k to $2M, C.6"); Gate 7 C5 (firmware packs at 2 × F006, ED-138) | Agree |
| D3 | Buy-ins: $5k to $50k, street, dirty (F016); $100k to $500k (F017 street, F018 sanctioned, clean); $1M (F019, F020); $100k to $900k Concrete Jam finals (F063) | Gate 4 F | Gate 6 C.1 (brackets T1 to T5) | Agree |
| D4 | Robot bots: $50k, $500k, $3M (F007 to F009) | Gate 4 F | Gate 6 G (a bot's five slots at $10k, $100k and $600k make $50k, $500k and $3M) | Agree |
| D5 | Car parts: $200 to $100k at street shops, $20k to $500k at the tuners (F041, F042) | Gate 4 F | Gate 6 G ($200 to $500k, G1 to G5) | Agree |
| D6 | Citizen Strike: hosts $1M to $15M (F040), operator rig $600k (F050), charges $250k, $850k, $2M (F051 to F053) | Gate 4 F | Gate 6 G | Agree |
| D7 | Tuition $25k to $1M (F090); chrome $25k to $5M a slot (F091, F092); weapons on C.6's tiers (F080) | Gate 4 F | Gate 6 G | Agree |
| D8 | Wages $1k, $3k, $10k a henchman per in-game day (F049) | Gate 4 F, G | Gate 7 C1 (a week up front, $7k for a grunt), C6 | Agree |
| D9 | Bandwidth: $500 a slot per in-game day (F048); capacity Small 5, Medium 20, Large 75, a tower 300 plus 50 per server floor (C.3) | Gate 4 F, G | Gate 7 C (capacity, quoting C.3) | Agree. Gate 4 G's "Bandwidth slots" (5, 20, 75, 150, 200) are the slots its model leases, at or under C.3's capacity for each holding |
| D10 | Premium Tier $25k (F047) | Gate 4 F | Gate 7 C5 | **Disagreed on the unit; settled per follower per in-game week (ED-223)** |
| D11 | Root Key labour: no wage, bandwidth still billed (F069) | Gate 4 F | Gate 7 C | Agree |
| D12 | Start cash $1M, all dirty (J3; ED-070) | Gate 4 J | Gate 7 E; Gate 8 A3 | Agree |
| D13 | Discounts: store rep 5%, 10%, 15%; Presence up to 15%; together at most 25% off (I6) | Gate 4 I6 | Gate 5 T5, T7 (boosts inside I6), T17 (replaces store rep's, never stacks) | Agree |
| D14 | J8's cap: tips, tribute, turf tax, protection, hitmen at most 10% of the target's hourly income | Gate 4 J8 | Gate 5 B (the traitor mark's $50k a rank is a one-off price, outside J8, as Gate 5 says); Gate 9 A3 (J8's five fees only); Gate 11 B12 (ED-198) | Agree |
| D15 | Holdings bought at (hours, saving all): H2 11 to 17, H3 32 to 60, H4 92 to 143, H5 105 to 159 | Gate 4 D | Gate 5 G: T16 Freeholder "about 11 to 17", Developer "about 32 to 60", Baron "about 90 to 143"; T3's completed tower "about 105 to 160" | Agree, as Gate 5's "about" figures round Gate 4's |
| D16 | The F5 certificate's $18M clean at 54 to 87 hours; $15M of clean spend by about 50 hours for the Competitor (the full sculpt at 52) | Gate 4 D | Gate 5 G (T8, T6) | Agree |
| D17 | S1's rate for the Hustler, $192.5k an hour | Gate 4 C | Gate 11's source list | Agree |
| D18 | One in-game day is one hour of play | Gate 4 J2 (ED-069) | Gates 5, 7, 9, 11 | Agree |
| D19 | Notoriety points and levels (a tower 5, completed 7, Ledger up to 12; levels at 1, 5, 10, 16, 23) | Gate 5 C | Gate 9 D3 (its worked case: 19 points, level 4) | Agree |
| D20 | Base ratings: start 3 to 5, champions 8 to 10; 8 and up only from bracket T4 play | Gate 6 G | Gate 7 B1 (levels 0 to 7; 196 units, about 16 hours) | Agree |
| D21 | A champion's climb, 12 to 25 hours of one game | Gate 5 G (T12) | Gate 7 B1 (about 16 hours) | Agree |
| D22 | Bracket base caps 6, 7, 8, 9, 10 | Gate 6 C.1 | Gate 7 B1 (rises to 7 at bracket T2 and up, 8 and 9 at T4 and up, 10 at T5) | Agree |
| D23 | The kit gap: 2 rating points in a bracket; skill 4 at perfect play | Gate 6 C.4 | Gate 2 fields 10 and 15 (the duelling society keeps Gate 2's own rule: Gate 6 D.6) | Agree |
| D24 | Repair: 30% of new at a store, scaled; 15% in a Medium or Large bay; −10 condition on death | Gate 6 E; Gate 7 B4 | Gate 4 C (repairs inside each activity's net rate) | Agree. Gate 6 E hands the T5 wear cost against A05, A06, A09 and A10 to Gate 92, and no figure in Phase 1 contradicts it: Gate 4's rates are nets and no Phase 1 gate sets those purses |
| D25 | Hours of play by play style | Gate 5 G | Gate 2 field 11 and its example | **Disagreed; settled by Gate 5 G's rule (ED-228)** |
| D26 | The progression meter, 150 Rep a real week from other players | Gate 9 A3 | Gate 5 G (T2) | No figure to disagree with yet (T2's Rep per rank is unset); ED-229 binds it |
| D27 | The Krane's head restore fee, $10k | Gate 8 B4 | Gate 9 W1 | Agree |
| D28 | A sponsor challenge at Citizen Strike: rung SC2 ($1M against a player) | Gate 4 E3 | Gate 6 D.9 (the Velvet Major is the whole championship; its final is bracket T5) | No figure disagrees. Gate 4 E3 lists Citizen Strike at SC2, and SC3 lists only other games. Gate 71, Citizen Strike's spec, states which rung a challenge at the Velvet Major's final takes (J) |
| D29 | Gate 10's item rows: price and grade | Gate 4 F; Gate 6 G | Gate 10's workbook sample rows | Agree (sampled by attempt 1's critic, O-2) |
| D30 | Gate 9 A3's meters, from Gate 4's stage rates | Gate 4 C | Gate 9 A3 (about 2 and 4 hours of the lowest style at each stage) | Agree |

The workbook `gate-04_economy_model.xlsx` matches Gate 4's text after ED-223 (its Prices sheet, row F047). Gate 4 D's simulation does not read F047, so its hours are unchanged. In version 2, Gate 4's four text notes (N13, N14, N16, N17) were moved into `../working/gate-04-model/build.py`, and Gate 4's text and workbook were rebuilt from it (N40). The rebuilt text is byte for byte the file as noted, and the workbook differs from version 1's only in those notes' three cells. So Gate 4's line "Both are written from one data file" holds again.

---

## E. Acceptance (4): the ideas that land in Phase 1, and the cross-system table

### E1. Idea session 1 and the map ideas landed in Phase 1

**Session 1 was voted.** Three blind critics voted all 48 ideas: 43 adopted, 5 declined (`../working/sandbox_idea_ledger.md`, index and votes). This is Phase 1's session (program section 4, item 1).

**Session 1's adopted ideas whose "Where it lands" names a Phase 1 gate:**

| Idea | Lands in | Carried where |
| --- | --- | --- |
| SB-014 The Brood (the Toads re-cut) | Gate 49, "and Gate 3" | Gate 3 D, XO-03 (the names), with its critics' fixes |
| SB-018 Smoke Alarm, Five Alarm | Gate 56, "and Gate 3" | Gate 3 D, XO-01 (the Reverend Rimshot's calls) |
| SB-039 Renaming the Grails | Gate 80, "and Gate 3" | Gate 3 D, XO-02, and E1 (Updraft Abductor Lows; "Evidence Bag") |
| SB-020 The Playbook and the Crew | Gate 57, "and Gate 6" | Gate 6 C.2 (the band, adopted program-wide by ED-113), B (chemistry and rivalry as skill) |

No declined session 1 idea is named for a Phase 1 gate (SB-002 at 23, SB-005 at 22, SB-012 at 47, SB-032 at 62, SB-047 at 86). Phase 1 gates also use many other session 1 ideas as inputs: Gate 4 F prices every session 1 idea that names a cost, and Gate 5 registers SB-011, 016, 017, 026, 030, 033, 034, 043, 045 and 048 as tracks. Their full carrying is their own gates' work.

**Map ideas landed in Phase 1** (Gate 1 E with its session 5 addendum, Gate 2's session 6 addendum, and Gate 11 E):

| Idea | Lands in | Carried where |
| --- | --- | --- |
| MI-046 The Pylon Line | 11 (and 25) | Gate 11 A10, B17 (Chop Radio and its wall) |
| MI-091 The Assay Office | 5 (and 53) | Gate 5 T10, H |
| MI-199 The Summit Registers | 5 (and 53) | Gate 5 T10, H, with every critic's fix |
| MI-102 The Hiring Hall | 7 (and 89) | Gate 7 C1 |
| MI-178 The Occupants | 7 | Gate 7 C7 |
| MI-105, MI-111, MI-112, MI-113, MI-116, MI-174 | 4 | Gate 4 L (its nine rows), B, F, I |
| MI-131 The Unlisted Isle | 87, 89; 4 (island-tier price) | Gate 4 L8 |
| MI-153 The Retired | 7 (and 89, 46) | Gate 7 C1 |
| MI-121 The Hiding Grammar | 11 (and 4, 23, 28) | Gate 11 (the find route; E1), Gate 4 |
| MI-122, MI-125, MI-126, MI-127, MI-147, MI-157 (map session 5) | 11 | Gate 11 C and E1, with the session 5 corrections; MI-127's stock Era 2 only |
| MI-118 The Drops | 9 | Gate 9 D4 (each gang's drop, two approaches, with its critics' fixes; ED-168) |
| MI-181 The Seconds | 2 (the worked example; 70) | Gate 2 D, with its critics' fixes |
| Map session 6 (MI-161 to MI-199), the class rule | 11 (with 8 A6) | Gate 11 E2, idea by idea |

**Later map sessions.** The map idea ledger in this repo (`../../sources/map/map_idea_ledger.md`) ends at session 6 (MI-200). No session has been voted since Gate 2's addendum, so R-9 adds nothing here. A later session lands through its own gates under C0 (g), and the next integration gate sweeps it.

### E2. The cross-system table

`cross_system_table.md` (new, beside the gates) holds 163 links (XL-001 to XL-163, ED-227; XL-162 and XL-163 added in version 2): every row of the links tables of Gates 4 (J8 and its "gates that take prices"), 5 (E, the rows that name another system's gate), 6 (I), 7 (F), 8 (F), 9 (J), 10 (G) and 11 (J), Gate 2's template fields that name a gate, Gate 3's naming rule, and Gate 1's register rule.
- **55 links have a Phase 1 gate on the other side** (two of them inside one gate). In every one the other side is written in that gate (named section by section). Where the earlier gate had no line of its own, Gate 12 added one (F). No Phase 1 link is left one-sided. One is written in part: XL-019, the billboard man, whose rest Gate 11's next touch owes (XF-614), and the row says so.
- **111 links have a gate on the other side that owes its part:** a later gate, or Gate 11's next touch (XL-019). Each names the gate that owes it. Seven links have both.
- **4 links name this gate.** They are met here: Gate 6 I's "Phase 1's integration checks this gate against Gates 4, 5 and 7" (D), Gate 11 J's field 19 read (B2), Gate 2's field 22 and Gate 1's register rule (C).

No gate outside Phase 1 has passed, so no other phase's side can be checked yet. Each later integration gate (28, 34, 46, 54, 76, 88) adds its phase's links and marks the Phase 1 rows its phase writes.

---

## F. The notes this gate added to passed gates (ED-222)

Each note is one sentence at the earlier rule. It says what a later passed gate or a decision already changed, and cites it. No note changes a design that a passed gate has not already changed, except the settlements here: ED-223, ED-228, ED-230 (in version 2; it keeps Gate 9's player-raid rule and Gate 7's NPC-raid rule, so each passed gate's own case stands), and ED-224's labelling rule, which adds a reading and changes no rule. ED-226 (N27) is a process change: it moves where later gates mark their register parts and changes no design. So no passed gate's criteria break, and none is reopened (R-7). Each file was archived before the change: `../working/<gate>_pre_g12_archive.md` and `../working/04_decisions_log_pre_g12.bak`, plus the Gate 4 workbook (`gate-04_economy_model_pre_g12_archive.xlsx`) and `../working/gate-04-model/prices_pre_g12.py.bak`. Version 2's notes were archived the same way first: `../working/<file>_pre_g12v2_archive.md`, `gate-04_economy_model_pre_g12v2_archive.xlsx`, `../working/gate-04-model/build_pre_g12v2.py.bak` and `04_decisions_log_pre_g12v2.bak`.

| Note | Gate and place | What it says | Source |
| --- | --- | --- | --- |
| N1 | Gate 5 C, "Gate 9 decides whose Notoriety counts" | The crew's highest member's (Gate 9 C2) | ED-166; XF-563 |
| N2, N3 | Gate 5 H, a new line under the Gate 9 hand-off | The crew's highest member's Notoriety (Gate 9 C2), and effective rank in both bands (Gate 9 D3), the bully cut's stronger side included | ED-166; ED-092, ED-105 amended; XF-563, XF-596 |
| N4 | Gate 5 A, Clocks | Boards that rank players and the Street Boss season on real time between players | ED-165; XF-564 |
| N5 | Gate 5 H, the clock hand-off | Answered by Gate 9 A5 | XF-564 |
| N6, N7 | Gate 5 B (T15) and E (T15 a feud) | The war narrowed to the feuding pair and their crews, once per feud | Gate 9 F6; XF-566 |
| N8 | Gate 5 C, how points leave | The Krane's head is never carried off, only defaced | ED-159; XF-547 |
| N9 | Gate 5 B, T10's loss line | The Krane's head: certified on its wall by a house call; a raid only defaces it | Gate 8 B4; XF-547, XF-555 |
| N10, N11 | Gate 5 G (T10 row) and H (Gate 53's hand-off) | "The Krane's head", not "the R-800 skull" (DOC-04 19.5) | XF-546 |
| N12 | Gate 5 B, T16's lost deeds | The head on a lost base's wall moves by delivery | Gate 8 B4 state 7; XF-555 |
| N13 | Gate 4 I14 | The Krane's head is never taken and never goes to a reliquary | XC-08; XF-555 |
| N14 | Gate 4 I1, deeds | The head on a sold base's wall moves by delivery, never with the deed | XF-555 |
| N15 | Gate 7 B4, the death drop | Visitors: visit loot never left for anyone; no cash on a last death. The Krane's head is never carried | XF-577, XF-597, XF-555 |
| N16 | Gate 4 I9 | The bully cut, C.4's named exception | XF-567 |
| N17 | Gate 4 C, stages | An island counts as H3 (S2) for Gate 9's caps until Gate 89 places it | ED-209; XF-578 |
| N18 | Gate 5 G, the T2 row | Gate 9's progression meter is a real-time limit; ED-229 | XF-580 |
| N19, N20 | Gate 2 B field 11; Gate 2 D field 11 | Play styles by Gate 5 G; the example's table corrected | ED-228 |
| N21, N22, N23 | Gate 4 F047 (text, workbook, `prices.py`); Gate 7 C5 and F | Premium Tier per follower per in-game week | ED-223 |
| N24 | Gate 6 C.1 | Brackets T1 to T5 are not Gate 5's tracks; "bracket T3", "track T5" where either could be read | ED-224 |
| N25, N26 | Gate 9 A2 and E4 | "Legends" there are the Retired (MI-153), not Gate 22's weapons | ED-225 |
| N27 | Gate 1 B, its opening | The revised register is Gate 12 C; later gates mark their parts done there | ED-226 |
| N28 | Gate 5 H, "Not separate tracks" | SB-020's chemistry is skill (Gate 6 B); the own-player level is Gate 7 B1's curve | XF-491 |
| N29, N30 | Gate 6's version 7, 6 and 3 notes | "At least its stated worth"; the version 6 and 3 trick costs marked superseded | XF-488 |
| N31 | Decisions log ED-123 and ED-128 | The same reading, and ED-123 points to ED-128 | XF-488 |
| N32 | Gate 7 C6, the "A raid lost" row | Henchmen: downed, not killed, in another player's raid once the outbound meter is full. Crew: the legends are the Retired. Followers: as henchmen in an NPC raid; in another player's raid they reboot at no cost and are never lost or captured | ED-230 (a1 R-1); Gate 9 A3, W1, E4; ED-225 |
| N34 | Gate 7 B4, the fee line | No death fee for a visit | Gate 9 A3 (a1 R-1) |
| N35 | Gate 9 W1 | The legends are the Retired; the free reboot is ED-230's rule, written at Gate 7 C6 | ED-225, ED-230 (a1 R-1, M-5) |
| N36 | Gate 9 E4 | Followers' reboot: ED-230, written at Gate 7 C6 | ED-230 (a1 R-1) |
| N37 | Gate 9 A2, the Grudge Book row | The Lead Book travels with the character; each lead belongs to the world it was heard in | Gate 11 J (ED-218; a1 M-2) |
| N38 | Gate 6 C.6, "The one line behind every game" | Read "at least its stated worth" | XF-488 (a1 M-3) |
| N39 | Gate 5 H, the Gate 53 line | Tags N11's rename | XF-546 (a1 M-12) |
| N40 | Gate 4: `build.py`, and the text and workbook rebuilt from it | N13, N14, N16 and N17 moved into the build script, so a rebuild keeps them; the workbook's three matching cells now carry them | a1 M-4 |

N33 is not used (N32 holds the three cells of one row).

---

## G. The gap list for idea session 2 (arms, legends, prototypes)

Roadmap Phase 2: "Idea session 2 (arms, legends, prototypes) runs before this phase." The idea man's brief (`../working/00_brief.md`, updated for the session) takes this list as its gaps. Each gap is a place where Phase 1 sets a rule but leaves the content open, or where Phase 2's gates must answer something Phase 1 asked. Each names the passed rule an idea must keep. Session 1's arms ideas already adopted are SB-001 (the Armoury Codex), SB-003 (the Bench), SB-004 (Patina), SB-006 (Prototype Row), SB-007 (the Reloading Room) and SB-008 (Steel Language). Declined SB-002 (the Eight Houses) and SB-005 (the Whisper Arsenal) come back with their fixes at Gates 23 and 22. Session 2 must not repeat any of them.

| Gap | What is open | The rule it must keep | Gate(s) |
| --- | --- | --- | --- |
| GP-01 | **Open-world combat has no stat scale yet.** Gate 6 rates competitions. A weapon's grade G1 to G5 and C.6's tier ($25k to $5M) say what it costs, not what it does in a street fight or an invasion | Gate 6 G (grades, one trick, the band); P5 (skill decides between comparable kit); Gate 10's `combat_stats` keys are Gate 27's | 13 to 22, 27 |
| GP-02 | **A real choice at every price band** for every family (K3): what a cheaper weapon does better | Gate 6 G (no item strictly better at the same price; a trick is priced above trick-free items) | 13 to 22, 28 |
| GP-03 | **What a legend does once you hold it**: its trick or curse, how it costs (P6), what happens to it on a visit to another world and whether it counts as held there (findings_a5 M-9) | Once per world (Gate 10 rarity); only NPCs take one; sale, loss and relocation are Gate 22's under Gate 9 A2 and A3 (ED-215, ED-221); each link of its chain among at least 4 candidate sites (Gate 11 J) | 22 |
| GP-04 | **Prototypes from theft to Mk. III**: how a stolen Mk. 0 becomes a field-tested Mk. III by acts, not time | Gate 5 A rule 2 (no progress from time or risk-free repetition); Gate 8 A5 (Era 1 sees only grounded items); heat is Gate 45's | 20, 45 |
| GP-05 | **Sci-fi faction weapons without joining**: the factions stay contracts only, so how does a player get a plasma rifle, and what limits it? | Gate 9 D1 (not joinable); Gate 8 (Era 2 only); C.6 (everything that makes you stronger costs money) | 21 |
| GP-06 | **The arms trade's routes**: counter, black market from the first plot, the shadow web store, fences, deliveries to steal, frisks once the police return on Day 1 | Gate 8 B3; XD-10 (ED-132; XG-147, its whole spec Gate 89's, ED-231); Gate 4 B (which sellers want clean cash) and I1 (resale ladders) | 23, 45, 89 |
| GP-07 | **Skins that move**: which skins roam, who carries them, which are contested | Gate 11 A10, B17 (MI-046's line; Chop Radio); a skin carries no stats (Gate 6 G; Gate 25 (5)) | 25 |
| GP-08 | **Handloading that earns its place**: the strategy or payoff of the bench | C0 (l); Gate 6 E (consumables are replaced, never repaired); Gate 7 D (carrying) | 26 |
| GP-09 | **Arming the crew**: henchmen tiers, aim and break points, weapons as a sink for the crew | Gate 7 C2 (tiers; Gate 27 writes the combat numbers); Gate 4 F006 and F049 | 27 |
| GP-10 | **Boss keys as weapons**: elephant guns, harpoon guns, the nitrogen cannon, silver buckshot, shock nets; how each is found or bought | Gate 10 (ED-213: filed by what they are; outside Kit Rating); Gate 11 (found, not marked) | 17, 18, 19, 26 |
| GP-11 | **Wear that matters**: jams and failures below 30% condition, the bench's repairs | Gate 6 E (failure chance; 1 to 5 maximum condition lost per repair) | 24 |
| GP-12 | **Troop 66's arms**: menace without ever being offered to the player | R-8; D-59 to D-61; XQ-11; roadmap Gates 13 (6) and 17 | 13, 17 |
| GP-13 | **Melee as a grammar**: SB-008's reach classes against the dojos' rule that moves are skill, never rated | Gate 6 D.6; SB-008 | 13, 27 |
| GP-14 | **"Every known weapon in existence"**: families at risk of being missed (the families no session 1 idea covers) | ED-006 (every family and notable type, with several original patterns); Gate 28's sample of ten | 13 to 22, 28 |
| GP-15 | **Weapons in competitions**: safari rifles, the Death Race's mounts, Citizen Strike's oddballs | Gate 6 D.2, D.7, D.9 (slots and grades; the oddball exception); Troop 66 tops bracket T5 in every game it plays (Gate 6 A), so competition weapons reach it: XQ-11, ED-011 and R-8 bind | 17, 18, 66, 71 |
| GP-16 | **Second-hand arms and provenance**: what a used or famous weapon is worth | Gate 4 I1 (store-new at most 70%; parts removed 40%); I8 (colour) | 23, 25 |

---

## H. C0 (a) to (l)

- **(a) Depth.** Gate 12 specifies no activity or system. Its deliverable is a cross-check, a register, a table and a gap list, so R-4's layers do not apply. The one rule it writes for play (ED-228's play styles) is a reading of Gate 5 G, with numbers.
- **(b) Canon.** Nothing here contradicts canon, Rachel's rulings, the map program or a passed gate. Where two passed gates disagreed, B3 settles it with a logged decision, and the earlier gate carries a note (F). Nothing new needs a conflict-register entry.
- **(c) Era.** No GDD item is newly placed. The register (C) leaves every Era state to Gate 8 C, unchanged.
- **(d) Numbers.** D compares every shared number. The two that disagreed are settled (ED-223, ED-228), and Gate 4's text, workbook and model data now match.
- **(e) Originality.** This gate adds no name. Labels it adds are program IDs (XL-nnn, GP-nn), not names in the game.
- **(f) Limits.** R-8 holds. The only R-8 matter touched is Troop 66's arms, listed as a gap with its rule (GP-12).
- **(g) Ideas.** No idea lands in Gate 12. E1 confirms Phase 1's landings and records that no declined idea is named for Phase 1.
- **(h) Proposals.** ED-113's band stays a proposal for Rachel (B1). ED-222 to ED-231 are this program's calls under her no-blockers rule, open to her veto. The story and map questions still open stay marked: XQ-23, XQ-39's follow-up, XQ-43 to XQ-47, XF-571, XF-603's courtesy note and MI-157's identity (`../CROSS_THREAD_QUESTIONS.md`).
- **(i) Stands.** Gates 1 to 11 still stand: every note in F records a change their own critics or decisions already made, or one settled here without changing a design (B3). Sources: the gates read at this commit. The story's documents are the 9 December exports (`../PATHS_IN_THIS_REPO.md`), marked so. The map ledger ends at session 6. Appendix C and D are v2.12 and v1, as cited in Gate 1.
- **(j) Feel and presentation.** No activity or competition is specified here.
- **(k) Troop 66.** No game or system with Troop 66 is specified. GP-12 carries XQ-11's rule into session 2.
- **(l) No chores.** No preparation loop is written. GP-08 asks session 2 for handloading's payoff.

---

## I. Decisions, ledger rows and questions

**Decisions** (`../04_decisions_log.md`, section 5): ED-222 (notes in passed gates at integration), ED-223 (Premium Tier per follower), ED-224 (bracket and track labels), ED-225 ("legend" and "the Retired"), ED-226 (the live register is Gate 12 C), ED-227 (the cross-system table and XL IDs), ED-228 (play styles and hours of play), ED-229 (T2's Rep per rank inside Gate 5 G's pacing and Gate 9's meter; amended in version 2 to name Gates 36 to 46), ED-230 (followers and henchmen in a raid, version 2), ED-231 (XG-147, the shadow web store's row and owner, version 2). ED-225 is amended in version 2 (the forward rule).

**Findings ledger.** XF-620 is opened: Mister Spare is not on Gate 3 E1's list, and Gate 31 checks it. The Phase 1 parts of XF-546, XF-563, XF-564, XF-566, XF-567, XF-577, XF-596 and XF-597 are closed by F's notes. XF-547 stays open for Gate 53 and XC-08 (its Gate 9 part is closed: Gate 9 E1 keeps the head off the raid list); XF-555 stays open for Gates 45, 53, 87 and 89. XF-488 is closed, and XF-491's Gate 12 part (Gate 57's stays open). XF-578 stays open for Gate 89 and XF-580 for Gate 92. Version 2: attempt 1's findings are XF-621 to XF-624; XF-598's Gate 12 part is done (B2a); XF-599 is widened to A10's rows and every integration gate (XF-619 O-6).

**Questions.** None new. The open cross-thread questions are as listed under (h). None of them holds a Phase 1 rule that this gate checks.

---

## J. Links

| Gate | The rule on this side | The other side |
| --- | --- | --- |
| 1 to 11 | The notes in F; the register in C | Their own sections, as cited |
| 13 to 28 | GP-01 to GP-16; the cross-system table's rows owed by Phase 2 | Idea session 2 and Phase 2's gates; Gate 28 adds Phase 2's links |
| 28, 34, 46, 54, 76, 88 | Each adds its phase's links to `cross_system_table.md` and revises C | Integration |
| 36 to 46 | ED-229 binds T2's Rep per rank (Gate 5 T2's owners) inside Gate 5 G's pacing, with Gate 9's meter on top | The crime specs |
| 71 | Which rung a sponsor challenge at the Velvet Major's final takes (D28) | Citizen Strike |
| 89 | XG-147: the shadow web store's whole spec (ED-231); the island's rung (XF-578) | Empire systems |
| 92 | ED-223's price is checked with the rest; XF-580's pacing check | The economy model, version 2 |
| 97 | Needs `cross_system_table.md` closed | The design bible |

---

## K. Record (author's self-check against the acceptance)

1. **No contradiction between the foundation gates.** B1 reads every logged seam (24), B2 every hand-off between Phase 1 gates (17, with B2a's 19.4 map), B4 the shared terms (15) and B5 the names. Six contradictions or misreadings were found (B3). Three were real disagreements: the play-style hours, Premium Tier's unit and followers lost in a raid (found by attempt 1). Two were words used two ways: T1 to T5, and "legend". One was a limit a pacing table did not name: the meter. All six are settled by logged decisions. Every earlier text that a later gate changed now says so at the rule (F, notes N1 to N40). Met.
2. **Every XG row still has an owning gate.** All 147 rows (XG-147 added for XD-10), read against the roadmap's 100 entries (C). The Phase 1 parts are marked, and the two owners Gate 8 added are carried. Met.
3. **The economy, stats and progression models agree on every shared number.** D's 30 rows agree, after ED-223 (F047) and ED-228 (play-style hours). Gate 6 E's T5 wear check is a declared hand-off to Gate 92 with no disagreeing figure. Gate 4's workbook matches. Met.
4. **Idea session 1's adopted ideas that land in Phase 1 are carried; every cross-system link of the phase is in the cross-system table.** E1: SB-014, SB-018 and SB-039 in Gate 3, SB-020 in Gate 6; the map ideas landed in Gates 2, 4, 5, 7, 9 and 11. E2: 163 links. Each Phase 1 pair is written on both sides (XL-019 in part, its rest owed by Gate 11's next touch), and each later side names the gate that owes it. Met.

**The roadmap's deliverable.** The cross-check (A, B, D), the revised register (C) and the gap list for session 2 (G) are all here, with the cross-system table beside the gates.

**Sources and their versions (R-9).** No source changed since Gate 11: the story exports of 9 December, the map ledger to MI-200, and Appendix C v2.12 and D v1.

---

## L. Fixes in version 2 (attempt 1, `../reviews/gate-12/findings_a1.md`)

Attempt 1 was REVISE: 2 required, 13 minor, 2 optional (ledger XF-621 to XF-624). Version 1 is archived at `../working/gate-12_foundations_integration_pre_g12v2_archive.md`, and the table at `../working/cross_system_table_pre_g12v2_archive.md`.

| Finding | Fix | Where |
| --- | --- | --- |
| R-1 Followers lost in a player raid: Gate 7 C6 against Gate 9 W1 and E4; two smaller narrowings not noted | ED-230 chooses: in another player's raid a downed follower reboots free, is never captured and is no W1 loss; in an NPC raid Gate 7 C6 stands. Henchmen are downed at a full meter; no visit death fee. Gate 9's "Gate 7 C5" reads as ED-230 | B3 (6); F N32, N34 to N36; XL-054 |
| R-2 No register row for XD-10 | XG-147 added, with Gate 89 owning the whole spec (flash auctions and delivery routes included) and the roadmap note added at Gate 89 (ED-231); its era (Gate 8 B3) and mode; XD-11 named in XG-004 with Gate 7 C5 as its Phase 1 part | C (changes, XG-004, XG-147); roadmap Gate 89; G (GP-06); J |
| M-1 Two links missing | XL-162 (Gate 5 E T8 U, Gates 49 and 50) and XL-163 (Gate 2 field 12, Gate 6) | Table; E2 |
| M-2 XL-110 and XL-019 | Gate 9 A2 note for the Lead Book (N37); XL-019 marked written in part, the rest owed by Gate 11's next touch (XF-614) | F; table; B2 |
| M-3 XF-488 not at C.6's rule line | Note at Gate 6 C.6 (N38) | F |
| M-4 Gate 4's notes outside build.py | Moved into `build.py`; text and workbook rebuilt (N40) | D; F |
| M-5 ED-225 narrower than B3 (4) | ED-225 amended with the forward rule; notes at Gate 7 C6 and Gate 9 W1 (N32, N35) | B3 (4); B4 |
| M-6 E1's map ideas | MI-121, 122, 125, 126, 127, 131, 147, 153 and 157 added; "nine rows" | E1 |
| M-7 XF-598 and XF-619 O-6 | B2a maps Gate 11 C to 19.4; O-1's lines left to field 19 at each owning gate; XF-599 widened | B2a; ledger |
| M-8 ED-229's owner | Gates 36 to 46, as Gate 5 T2 lists | B3 (5); J; ED-229 amended |
| M-9 XG-135 to XG-140 labels | Each row's own direction restored | C |
| M-10 Citizen Strike's rung | D28; handed to Gate 71 by name | D; J |
| M-11 XF-547 | Its Gate 9 part closed | I; ledger |
| M-12 ED-226 and N11 | ED-226 named as a process change in F; N11 tagged (N39) | F |
| M-13 P13 gloss; "play style" | B3 (1) cites Gate 5 G's rule; "play style" added to B4 with a reading | B3; B4 |
| O-1 | GP-15 cites XQ-11, ED-011 and R-8 | G |
| O-2 | D29 and D30 | D |

**Passed at attempt 2** (`../reviews/gate-12/findings_a2.md`, fresh critic, 9 Dec 08:55Z to 09:26Z, 139 tool calls): 0 required, 7 minor (XF-625) and 7 optional (XF-626) to the ledger, for the Phase 2 integration gate (28) and the gates named there. Attempt 1 was REVISE (findings_a1).
