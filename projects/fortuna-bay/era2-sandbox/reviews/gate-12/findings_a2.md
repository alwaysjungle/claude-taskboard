Reviewed commit: d8e783e5f23fd6cfc8e50afae9c84f5ea4745a88
Deliverable: gates/gate-12_foundations_integration.md
Critic: general-purpose, Opus 5.5, max effort, launched 2026-12-09T08:56Z
Started: 2026-12-09T08:55Z
Finished: 2026-12-09T09:26Z
Tool calls: 139
Verdict: PASS

### Criterion (1)
Met: yes, with Minor findings M-1, M-2 and M-4.

> E: 01_roadmap.md L121: "(1) No contradiction between the foundation gates."
> E: gates/gate-12_foundations_integration.md L123: "No other contradiction was found. Section D lists the shared numbers, which all agree."
> E: gates/gate-07_player_in_era2.md L291: "in a raid by another player, a downed follower reboots at no cost and is never lost or captured (Gate 9 A3 W1, E4)"
> E: 04_decisions_log.md L266: "a downed follower reboots through Brain-Link at no cost, is never captured and is no W1 loss"

**Attempt 1's R-1 is fixed.** Every item on its "What a fix must show" list is met:
- **One rule is logged: ED-230** (decisions log L266).
  - In a raid by another player, a downed follower reboots free, is never captured and is no W1 loss.
  - In an NPC raid, Gate 7 C6 stands.
  - Followers are never lost to a player, so the meter question does not arise.
  - ED-230 also reads Gate 9's "Gate 7 C5" citation as itself.
- **The notes sit on the side that loses.**
  - Gate 7 C6's "A raid lost" row (L291) covers all three cells: henchmen are downed, not killed, once the outbound meter is full; the legends are the Retired; followers depend on the raid type.
  - Gate 9 W1 (L114, N35) says "C5 has no such line".
  - Gate 9 E4 (L511, N36) carries the reboot note.
- **Gate 9's other two narrowings are noted at Gate 7:** henchmen at C6 (L291), and no death fee for a visit at B4's fee line (L148, N34).
- **The records are updated.**
  - F lists N32 and N34 to N36 with their sources (L441 to L444), and L450 says why N33 is unused.
  - B3 item 6 and XL-054 are updated.
  - The Gate 7 and Gate 9 archives are byte-identical to those files at the parent commit 800bb16.

**Fresh check.** I re-read the following against the gates they cite, and they hold:
- B1's 24 seams;
- B2's 17 hand-offs, with B2a's 19.4 map checked against Gate 1 B row by row (XG-087 reaches row 124 through B3);
- B4's 15 terms.

Gate 12 sets its own test in section A: earlier text that still reads against a later logged rule counts as a contradiction. By that test, two things are left over:
- **Two logged seams are still un-noted (M-4).**
  - Death costs before Day 1: Gate 7 A and B4 against Gate 8 A4 item 3 and ED-149.
  - The trophy certifier: Gate 4 L485 against Gate 5 L315.
- **ED-230 leaves Gate 9 F5's hitman contracts between its two cases (M-1).**

Neither holds the gate under XD-06:
- In each seam, the governing text is a later passed gate or a logged decision, which a later gate must read under C0 (b) and (c).
- Gate 9 A3's closed catalogue forbids the unmetered loss that a misreading of ED-230 would create.

So no later gate would build something different.

> E: gates/gate-12_foundations_integration.md L36: "Gate 12 counts that as a contradiction to fix, and fixes it with a one-line note at the earlier rule"
> E: gates/gate-07_player_in_era2.md L46: "except death and respawn in free roam, which follow DOC-04 section 4 throughout (B4)"
> E: gates/gate-08_era_line.md L81: "The sandbox adds no drop, wear, injury or fee of its own before Day 1"

### Criterion (2)
Met: yes, with Minor findings M-3 and M-7.

> E: 01_roadmap.md L121: "(2) Every XG row still has an owning gate."
> E: gates/gate-12_foundations_integration.md L159: "Every one of the 147 XG rows has an owning gate"
> E: gates/gate-12_foundations_integration.md L319: "89 (the whole spec, ED-231); 10; 11; 23; 35; 45; 92"
> E: 01_roadmap.md L540: "This gate writes the store as a system under R-4"

**Attempt 1's R-2 is fixed.** Every item on its list is met:
- **C has a new row, XG-147 (L319).**
  - Gate 89 owns the whole spec.
  - Gate 89's roadmap entry now says so (L540, ED-231) and names flash auctions, seller reputation and scams, the delivery routes, and crate size by base size.
  - ED-231 (L267) and the row name the parts other gates keep: 10, 11, 23, 35, 45 and 92.
- **Era and mode:** the row gives its era (Day 1 with a base, from Gate 8 B3) and its mode (world; solo, a service).
- **Listings:** the row is listed in C's changes, and XG-004 names XD-11, with Gate 7 C5 as its Phase 1 part.

**Fresh check of the register:**
- All 146 of Gate 1 B's rows are present, plus XG-147, with no duplicates.
- Owners match Gate 1, apart from Gate 8 C's two additions: XG-004 adds Gate 7, and XG-044 adds Gate 53.
- Every owner is a roadmap entry.

**What is left:**
- ED-231 rereads Gate 8's owner, but the reading is not noted at Gate 8 or in the table (M-3).
- XG-147 drops ED-132's Gate 9 interception (M-7).

> E: 04_decisions_log.md L267: "is read as 23 and 89, since Gate 87"
> E: gates/gate-08_era_line.md L157: "Open to anyone with a base of any size, so in practice from the first plot | 23; 87 |"
> E: gates/cross_system_table.md L52: "The black market from the first plot (B3) | Owed: Gates 23, 87 (not yet written)"

### Criterion (3)
Met: yes, with Minor finding M-5.

> E: 01_roadmap.md L121: "(3) The economy, stats and progression models agree on every shared number."
> E: gates/gate-12_foundations_integration.md L338: "Disagreed on the unit; settled per follower per in-game week (ED-223)"
> E: gates/gate-04_economy_model.md L310: "per follower per in-game week, drawn with upkeep (Gate 12, ED-223)"
> E: gates/gate-12_foundations_integration.md L331: "Gate 6 C.1 (brackets T1 to T5) | Agree |"

**I re-did the arithmetic or re-read the sources for these rows:**
- D1, D2 and D8.
- D9, against the C.3 capacities in Appendix C L195 to L199.
- D10: F047's unit now agrees in Gate 4's text, the workbook and prices.py.
- D15: the hold times for H2 to H5.
- D16: F5 at 54, 55 and 87 hours.
- D18, D20 to D22, and D28.
- Gate 4 G's upkeep table: H1 $4.5k, H2 $25k, H3 $97.5k, H4 $200k, H5 $450k.

Since attempt 1, the workbook has changed in three text cells only, and in no number.

**The exception is D3.** It says "Agree", but XF-472 and XF-490, logged by Gate 6's critics, are still open:
- Gate 6 C.1's generic column puts T3 at F017 or F018 ($100k to $500k).
- The Death Race opens at T3 (Gate 6 L99), and its own row is $1M and up (F020; Gate 4 A09).
- Citizen Strike's Granny tier is $100k, clean (F039), where C.1's T1 says $5k to $50k, dirty.

The precedence rule, "a game's own Gate 4 row governs", sits only in the ledger's status cell.

**Why this is Minor (M-5):**
- Gate 6 itself sends the Death Race to A09 (L99) and gives F039 for the Granny tier (L317), so a builder who reads Gate 6 in full gets the right figure.
- The later gate's critic checks against Gate 4 under C0 (d).
- Still, D3 should not say "Agree", and the one line Gate 6 a7's M-3 asked for is still missing.

> E: gates/gate-06_stats_kit_rating.md L93: "F017 street ($100k to $500k, dirty) or F018 sanctioned (clean)"
> E: gates/gate-06_stats_kit_rating.md L99: "the Death Race opens at T3, Gate 4 A09"
> E: gates/gate-04_economy_model.md L283: "Buy-in, Apex and the Cradle Death Race | $1M | per entry and up, plus the war-rig build"
> E: 02_findings_ledger.md L496: "C.1 buy-in column vs F020 and F039 (with XF-472)"

### Criterion (4)
Met: yes, with Minor findings M-3, M-4 and M-6.

> E: 01_roadmap.md L121: "Every cross-system link of the phase is in the cross-system table, with both sides written or the owing gate named."
> E: gates/gate-12_foundations_integration.md L368: "Three blind critics voted all 48 ideas: 43 adopted, 5 declined"
> E: gates/gate-12_foundations_integration.md L403: "holds 163 links (XL-001 to XL-163, ED-227; XL-162 and XL-163 added in version 2)"
> E: gates/cross_system_table.md L7: "163 links from Gates 1 to 11"

**Ideas.**
- E1's landings match the idea ledger's index. Every adopted idea that lands in Gates 1 to 11 is carried, including those landing "(and Gate 3)" (SB-014, SB-018, SB-039) and "(and Gate 6)" (SB-020).
- The five declined ideas land at Gates 22, 23, 47, 62 and 86, none of them in Phase 1.
- E1 now lists the session 5 map ideas (attempt 1's M-6).

**The table.**
- I counted it with python3: 163 rows with no gaps in the numbering, split as E2 says (55 written, 111 owed, 4 checked here, 7 both).
- Row counts per source match each links table:

| Source | Rows |
| --- | --- |
| Gate 4 J8 | 12, plus its J line |
| Gate 5 E | 26 |
| Gate 6 I | 15 |
| Gate 7 F | 20 |
| Gate 8 F | 14 |
| Gate 9 J | 20 |
| Gate 10 G | 19 |
| Gate 11 J | 22 |
| Gate 2's fields that name a gate | 12 |
| Gate 3 | 1 |
| Gate 1 | 1 |

- Attempt 1's M-1 and M-2 are fixed: XL-162, XL-163, XL-019 and XL-110.

**What is left:**
- XL-039 marks Gate 8's death-cost rule as written at Gate 7 B4 and E, which do not say it (M-4).
- XL-042 still names Gate 87, against ED-231 (M-3).
- Three Gate 5 E links that go to later gates by idea are missing, and XL-126 names only Gate 42 (M-6).

> E: gates/cross_system_table.md L49: "Death costs start on Day 1 (A4 item 3)"
> E: gates/gate-05_progression_framework.md L240: "Fashion Week invitations; the good tray; the rope"

### C0 (a)
Met: yes. Gate 12 specifies no activity or system. ED-228 and ED-230 settle readings of passed gates, with numbers; neither opens a system that R-4 would need to cover.
> E: 01_roadmap.md L30: "Every activity or system the gate specifies meets the depth standard (program R-4)"
> E: gates/gate-12_foundations_integration.md L481: "Gate 12 specifies no activity or system."

### C0 (b)
Met: yes.
- Gate 12 contradicts no canon, no ruling of Rachel's and nothing in the map program.
- ED-230 keeps each passed gate's own case: Gate 9 for player raids, Gate 7 for NPC raids.
- ED-231's reading of Gate 8 B3's owner fits Gate 87's entry (no store part) and Gate 89's XD-10 note.
- Some lines in passed gates are left stale (M-3, M-4). For example, Gate 7 E still says XC-03 stands, though the register closed it at Gate 8 v1.
> E: 01_roadmap.md L31: "Nothing contradicts story canon"
> E: gates/gate-12_foundations_integration.md L482: "Nothing here contradicts canon"
> E: working/conflict_register.md L7: "Closed 8 Dec 2026 (Gate 8 v1)"
> E: gates/gate-07_player_in_era2.md L395: "still stands; this row follows it"

### C0 (c)
Met: yes.
- No item is newly placed.
- XG-147 takes its era from Gate 8 B3.
- B2a maps Gate 11 C's systems to their DOC-04 19.4 rows through Gate 1 B, and I checked it.
> E: 01_roadmap.md L32: "Every GDD item it touches carries its DOC-04 19.4 row and era"
> E: gates/gate-12_foundations_integration.md L483: "No GDD item is newly placed."
> E: gates/gate-12_foundations_integration.md L319: "Era 2 from Day 1, with a base of any size (Gate 8 B3)"

### C0 (d)
Met: yes, with M-5 (D3).
- The upkeep table and the D rows add up.
- ED-223's unit agrees in the text, the workbook and prices.py.
- build.py now holds the four version 1 notes verbatim.
> E: 01_roadmap.md L33: "Its numbers add up and match the economy model (Gate 4, then Gate 92)"
> E: gates/gate-12_foundations_integration.md L484: "D compares every shared number."

### C0 (e)
Met: yes.
- Gate 12 adds no in-game name. XG-147 uses ED-132's working name.
- B5's search of Gates 4 to 11 holds.
- Old store names remain in Gate 1 B2 and in the roadmap (XF-570); see O-1.
> E: 01_roadmap.md L34: "Every new name passes the naming bible (Gate 3)"
> E: gates/gate-12_foundations_integration.md L485: "Labels it adds are program IDs (XL-nnn, GP-nn), not names in the game."

### C0 (f)
Met: yes.
- The only R-8 matter is Troop 66's arms, listed as a gap with its rule: GP-12, and GP-15 citing XQ-11, ED-011 and R-8 (attempt 1's O-1).
- Nothing here gives the troop weapons or describes harm to minors.
> E: 01_roadmap.md L35: "(f) **Limits.** R-8 holds."
> E: gates/gate-12_foundations_integration.md L486: "The only R-8 matter touched is Troop 66"

### C0 (g)
Met: yes.
- No idea lands in Gate 12.
- E1's record of Phase 1's landings is complete.
- No declined idea is named for Phase 1.
> E: 01_roadmap.md L36: "Every adopted sandbox idea (SB-nnn) whose"
> E: gates/gate-12_foundations_integration.md L487: "No idea lands in Gate 12."

### C0 (h)
Met: yes.
- ED-222 to ED-231 are marked as the program's calls, open to Rachel's veto.
- ED-113's band stays a proposal.
- The open questions H names exist and are still open in CROSS_THREAD_QUESTIONS.md: XQ-23, and XQ-43 to XQ-47.
> E: 01_roadmap.md L37: "Everything waiting on Rachel, the story thread or the map thread is marked so and is not presented as decided."
> E: gates/gate-12_foundations_integration.md L488: "ED-222 to ED-231 are this program"
> E: gates/gate-12_foundations_integration.md L488: "band stays a proposal for Rachel (B1)"

### C0 (i)
Met: yes. See "Earlier passed gates still stand" below. The source claims are correct:
- the map ledger ends at session 6 (MI-200);
- Appendix C and Appendix D are at v2.12 and v1.
> E: 01_roadmap.md L41: "Every passed gate it touches still stands, and every source it cites is at its current version"
> E: gates/gate-12_foundations_integration.md L489: "Gates 1 to 11 still stand"
> E: gates/gate-12_foundations_integration.md L489: "The map ledger ends at session 6."

### C0 (j)
Met: n/a. Gate 12 specifies no activity or competition, so there is no feel or broadcast list to give.
> E: 01_roadmap.md L38: "Every activity that has a reference Rachel named (program R-5) states how it delivers that feel."
> E: gates/gate-12_foundations_integration.md L490: "No activity or competition is specified here."

### C0 (k)
Met: yes. Gate 12 specifies no game or system with Troop 66. GP-12 carries XQ-11's rule into session 2.
> E: 01_roadmap.md L40: "Every game or system in which Troop 66 appears follows XQ-11"
> E: gates/gate-12_foundations_integration.md L491: "No game or system with Troop 66 is specified."

### C0 (l)
Met: yes. Gate 12 writes no preparation loop. GP-08 asks session 2 for handloading's payoff.
> E: 01_roadmap.md L39: "Any preparation loop (garage work, restoration, base fit-outs, handloading) states the strategy or payoff that earns it."
> E: gates/gate-12_foundations_integration.md L492: "No preparation loop is written."

### Required corrections
None. Every finding below fails XD-06's test: a later gate would build the same thing, because a later passed gate, a logged decision, Gate 9 A3's closed catalogue or the ideas' own text already governs.

### Minor findings
M-1. **ED-230 leaves hitman contracts between its two cases.** ED-230 has one rule for "a raid by another player (Gate 9 E)" and one for "an NPC raid (C.3)". Gate 9 F5's hitmen fit neither:
- A player pays for them, and their result passes through A3's meters.
- But they fight the base's henchmen, and they count inside E3's NPC limit.

If a hitman attack is read as an NPC raid, another player's contract can destroy a $250k chip (ED-139) with no meter pricing the loss. ED-230's own reason rules that out, and Gate 9 A3's closed catalogue forbids it.

There is a second, smaller gap. N35 ties W1's general sentence about "followers downed by a player" to this raid-only decision, so other player-caused downings now read as unruled.

**Why Minor:** F5 cites E4, where followers reboot, and A3 binds Gate 89, which writes C.4 in full.

**Fix:** add one line to ED-230, with a note at Gate 9 F5, saying followers downed by hitmen (or in any player-caused fight) reboot as in a player raid. Or hand the case to Gate 89 by name.
> E: gates/gate-09_multiplayer.md L558: "Hitmen never capture (E4) and never harvest (F7)."
> E: gates/gate-09_multiplayer.md L555: "the normal loss cap, through A3"
> E: 04_decisions_log.md L266: "in an NPC raid (C.3), Gate 7 C6 stands: they die as henchmen and the chip is lost"

M-2. **Records of the version 2 settlement.**
- ED-222's logged text still lists only ED-223, ED-228 and ED-224's labelling rule as settled designs. F (L414) now adds ED-230. Update ED-222 or point it at F.
- N32 wrote "in an NPC raid (C.3): they die and the chip is lost" into Gate 7 C6's followers cell itself, ahead of the "Gate 12 note" tag. That narrows the rule in place without a tag, which is the pattern attempt 1's M-12 flagged for N11. Move the words into the tagged note, or tag them.
> E: 04_decisions_log.md L258: "the only designs settled are ED-223, ED-228 and ED-224"
> E: gates/gate-07_player_in_era2.md L291: "As henchmen in an NPC raid (C.3): they die and the chip is lost."

M-3. **ED-231's reading of Gate 8 is not carried where builders look.**
- Gate 8 B3 (L157) and Gate 8 F (L536) still say "23; 87", with no Gate 12 note. The table's own XL-042 still says "Owed: Gates 23, 87".
- Gate 87 is "Showing off: walls, rooms and visitors", so its author would meet a black-market link with no home there. Gate 12's own rule in A counts such un-noted text as a contradiction.
- XG-147 sums up Gate 11 D4 as "rumour-grade listings". In fact D4 already sets vouches, scam rates of 30%, 10% and 3%, exit scams and the 10-minute auction. ED-231 gives "seller reputation and scams" to Gate 89 without saying it builds on those numbers.
- GP-06 lists "black market from the first plot" and "the shadow web store" as two routes, but ED-132 and Gate 8 B3 make them one store.

**Fix:**
- add notes at Gate 8 L157 and L536;
- update XL-042 to Gates 23 and 89 (ED-231);
- add one clause to XG-147 or ED-231 saying Gate 89 builds on D4's numbers.
> E: gates/gate-08_era_line.md L536: "| 23; 87 | The black market from the first plot (B3) |"
> E: gates/cross_system_table.md L52: "The black market from the first plot (B3) | Owed: Gates 23, 87 (not yet written)"
> E: gates/gate-11_information_rule.md L436: "0 to 1 vouch, 30% of orders are scams"

M-4. **Two logged seams were left un-noted, and the records say they were done.**

(a) **Death costs before Day 1.**
- Gate 7 A (L46) applies B4's death rules "throughout". B4 "sets the costs" (L140) and has a postgame wake point.
- Gate 8 A4 item 3 (L81) and ED-149 rule that Gate 7 B4's costs start on Day 1.
- XF-548 logs this, open on Gate 7. XF-548 also notes that Gate 7 E (L395) still says XC-03 stands.
- Yet XL-039 marks the link "Written: Gate 7 B4 and E".

(b) **The trophy certifier.**
- Gate 4 L485 says the Hall of Exploits certifies trophies.
- Gate 5 L315 corrects this: the Assay Office certifies.
- Gate 4's text is left to be "corrected after 100%" (XF-327). Gate 12 is the vehicle for exactly this kind of note, and it has already added four to Gate 4.

Neither seam appears in B1, which selects only three ledger types. So K1's claim that every changed earlier text "now says so at the rule" overstates.

**Fix:** either do the notes, or narrow the claims and re-defer by name.
- The notes: Gate 7 A, B4 and E, and Gate 4 L485 (through build.py). Then mark XL-039 as owed or correct it, and update XF-548 and XF-327.
- Or narrow K1's and B1's claims and re-defer both seams by name.
> E: gates/cross_system_table.md L49: "Written: Gate 7 B4 and E"
> E: 02_findings_ledger.md L554: "Gate 7 A, B4 and ED-135 do not say death costs start on Day 1 (ED-149)"
> E: gates/gate-05_progression_framework.md L315: "The Assay Office, not the Hall of Exploits, certifies (corrects XF-327)."
> E: gates/gate-04_economy_model.md L485: "earned trophies the Hall of Exploits certifies"
> E: gates/gate-12_foundations_integration.md L523: "Every earlier text that a later gate changed now says so at the rule"

M-5. **D3's "Agree" covers a logged, open disagreement (XF-472, XF-490).**
- Gate 6 C.1's generic column puts T3 at F017 or F018 ($100k to $500k), and T1 at F016 ($5k to $50k, dirty).
- The Death Race opens at T3 on F020 ($1M and up).
- Citizen Strike's Granny tier is F039 ($100k, clean).
- The rule that settles it, "a game's own Gate 4 row governs", is only in a ledger status cell.
- Gate 6 a7's M-3 asked for one line under C.1. Gate 12's N24 added a note at C.1 (L87) but not that line.

**Fix:** list the pair in D, or in B1, and add the line at C.1 as a Gate 12 note, or log the rule as an ED.
> E: gates/gate-06_stats_kit_rating.md L91: "| T1 Street | 0 to 20 | 6 | F016, $5k to $50k (pays dirty) | Local hustlers |"
> E: gates/gate-04_economy_model.md L302: "Citizen Strike buy-in, the Granny tier | $100k | per entry | Clean only"
> E: reviews/gate-06/findings_a7.md L30: "resolution is only in the ledger. Add one line under C.1."

M-6. **Three Gate 5 E links to later gates are not in the table:**
- **L239** (T6 Family): the shelf's set bonuses, from SB-042 (Gate 83) and SB-034 (Gate 78).
- **L240** (T7 Presence 8 and up): Fashion Week, the good tray and the rope, from SB-045 (Gate 86) and SB-040 (Gate 82). This row names Gate 86 itself.
- **L252** (T13 the Lens top 10): private appointments and release-day back doors, from SB-048 (Gate 86) and SB-037 (Gate 81).

Also, XL-126 (L241) records only Gate 42, though its link names SB-037's resale floor (Gate 81).

**Why Minor:** the ideas' own text carries these unlocks (Appendix D L950, L1157), so Gates 78 to 86 would build the same thing.

**Fix:** add the rows, or say in E2 that links named by an idea are carried by the idea ledger.
> E: gates/gate-05_progression_framework.md L252: "Private appointments at every house; back doors on release day"
> E: sources/gdd/appendix_d_era2_sandbox_content_v1.md L1157: "Top 10: private appointments at every House (SB-034) and back doors on release day (SB-037)."

M-7. **XG-147 drops Gate 9 from ED-132's delivery risks.**
- ED-132 says deliveries can be intercepted, stung or raided, and names Gates 9 and 45.
- XG-147's mode cell gives only Gate 45, and its owners leave out Gate 9.
- Gate 9 passed with no store-delivery or interception rule.

So nothing says whether another player can intercept a crate. If one can, the crate's value crosses worlds and needs a Gate 9 A3 catalogue row.

**Fix:** say which in ED-231 or XG-147. For example: "players cannot intercept deliveries", or "a player intercept is Gate 45's, through a new A3 row".
> E: 04_decisions_log.md L168: "deliveries can be intercepted, stung or raided (Gates 9, 45)"
> E: gates/gate-12_foundations_integration.md L319: "deliveries can be stung or intercepted (Gate 45)"

### Optional
- **O-1.** B5 searched only Gates 4 to 11. Gate 1 B2 and roadmap entries 63 and 71 still carry store names older than Gate 3's (XF-570). Gate 12 already notes Gate 1 (N27), so one more note there would close XF-570's Gate 1 part.
- **O-2.** XL-090 cites Gate 5 B for the phone rule. The rule is in Gate 5 F item 5 (L288).
- **O-3.** XF-598's status cell says "Gate 12 B2"; the section is B2a.
- **O-4.** Gate 2's worked example (gates/gate-02_pillars_and_template.md L163) still says the duel's era is "to be confirmed with the story thread at Gate 8". A note could say what Gate 8 settled.
- **O-5.** Gate 89's Needs (7, 9, 42, 67, 87) could add 11 and 45, now that Gate 89 writes the whole store around Gate 11 D4 and Gate 45's stings. Gate 89 comes after both, so the order is unaffected.
- **O-6.** The workbook's AntiFarming cells I9 and I14 contain literal markdown ** markers.
- **O-7.** The idea man's brief (working/00_brief.md, version 3, 7 December) does not yet point at G's gap list for session 2.

### Earlier passed gates still stand
**All gates.** Every file changed in version 2 was archived first. The ten archives are byte-identical (sha256) to those files at the parent commit 800bb16:
- Gates 5, 6, 7, 9 and 12;
- the table, the decisions log and the roadmap;
- build.py and the workbook.

Every version 2 change is listed in F or L.

**Gate by gate:**
- **Gate 4.** Its text is unchanged since version 1. build.py now holds the four version 1 notes verbatim. The workbook changed only in three text cells (Resale deeds; AntiFarming I9 and I14), and no number changed. prices.py and data.py are unchanged in version 2. Stands.
- **Gate 5.** Version 2 adds only N39's tag (L356). Version 1's changes are notes, plus "R-800 skull" changed to "Krane's head" at L308 and L356 (checked with difflib). Stands.
- **Gate 6.** N38 at C.6's rule line (L160) applies the reading already logged in ED-128. As the ledger asked, I confirm XF-488's fix. Stands.
- **Gate 7.** N32 and N34. ED-230 keeps Gate 9's later rule for player raids and Gate 7's own rule for NPC raids, and C6 still gives every loss a way back. Gate 7's acceptance holds. Stands; M-2 and M-4 are tidying.
- **Gate 9.** N35, N36 and N37 are notes, and N37 repeats Gate 11 J's passed rule (ED-218). No rule changed. Stands.
- **Gates 1, 2, 3, 8, 10 and 11.** Untouched in version 2. Stand. Gate 8 needs M-3's notes.
- **The map program.** No map gate or MI idea is changed.

> E: gates/gate-12_foundations_integration.md L414: "No note changes a design that a passed gate has not already changed"

### What I read
**Method.** I read only the checkout at-d8e783e, using sed, grep, diff, sha256sum, and python3 -I with openpyxl and difflib. I checked every evidence line with sed -n and grep -F at its stated line. I wrote no file and ran no build script.

**Times.** Both times are the clock's own reading from my first and last steps. Started reads one minute before the stated launch time.

**Files read:**
- **The review:** reviews/gate-12/brief_a2.md; reviews/gate-12/findings_a1.md; reviews/gate-06/findings_a7.md; PATHS_IN_THIS_REPO.md; 00_program.md (its progress row).
- **The deliverable, in full:** gates/gate-12_foundations_integration.md (557 lines) and gates/cross_system_table.md (all 163 rows, counted with python3).
- **Gates 1 to 11:**
  - Gate 1: the B register rows and E.
  - Gate 2 (gate-02_pillars_and_template.md): the template fields and the worked example.
  - Gate 3: the naming rule.
  - Gate 4: F, G, I, J8 and the Gavel row, with working/gate-04-model build.py, prices.py and data.py, and the workbook.
  - Gate 5: the tracks, E, F, G and H.
  - Gate 6: B, C.1, C.6, D.2, D.9, G and I.
  - Gate 7: A, B1, B4, C1 to C6, E and F.
  - Gate 8: A3, A4, B3, B4, C and F.
  - Gate 9: A2, A3, B, C1, E, F5 and J.
  - Gate 10: the schema fields, E3 and G.
  - Gate 11: C, D4 and J.
- **Program records:**
  - 01_roadmap.md: C0, and entries 12, 23, 87 and 89.
  - 02_findings_ledger.md: the rows cited, and the hand-offs to Gate 12.
  - 04_decisions_log.md: ED-011, ED-094, ED-115, ED-123, ED-128, ED-132, ED-149, and ED-222 to ED-231.
- **Working files:** working/conflict_register.md; working/sandbox_idea_ledger.md (index and votes); working/00_brief.md; and the pre_g12 and pre_g12v2 archives in working/, diffed against the parent commit.
- **Other:** CROSS_THREAD_QUESTIONS.md.
- **Sources:**
  - sources/gdd/appendix_c_rough_concepts_v2_12.md: C.1's Premium Tier, and C.3's bandwidth.
  - sources/gdd/appendix_d_era2_sandbox_content_v1.md: SB-037 and SB-048.
  - sources/map/map_idea_ledger.md: its end, session 6 at MI-200.

### Verdict and lists
Verdict: PASS
R-n: none.
M-1 ED-230 leaves Gate 9 F5 hitman contracts, and W1's general downed-by-a-player sentence, between its player-raid and NPC-raid cases.
M-2 ED-222's logged text omits ED-230, and N32 narrows Gate 7 C6's followers cell in place without a tag.
M-3 ED-231's reading is not noted at Gate 8 B3 and F, XL-042 still names Gate 87, and XG-147 and GP-06 undersell or split the store.
M-4 Death costs before Day 1 (XF-548, XL-039, Gate 7 E's XC-03 line) and the trophy certifier (XF-327) are left un-noted, and K1 overstates.
M-5 D3 says Agree over the open C.1 buy-in seam (XF-472, XF-490), and C.1 still lacks its line.
M-6 Gate 5 E rows L239, L240 and L252, and XL-126's SB-037 side, are missing from the cross-system table.
M-7 XG-147 drops ED-132's Gate 9 interception; say whether a player can intercept a delivery.
