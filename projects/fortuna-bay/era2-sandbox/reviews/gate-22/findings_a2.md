Reviewed commit: 0a7f19672c2b4a047feac43d0d2f50160882163f
Deliverable: gates/gate-22_legendary.md
Critic: Claude Code subagent (general-purpose), Opus 5.5, max effort, launched 2026-12-10T11:47Z
Started: 2026-12-10T11:47Z
Finished: 2026-12-10T12:19Z
Tool calls: 93
Verdict: PASS

### Criterion (1)
Met: yes
> E: gates/gate-22_legendary.md L122: "D has 17 cells per row, none empty, and no cell holds both a value and a token."
> E: gates/gate-22_legendary.md L177: "Common rule (ED-420): one of the other 4 sarcophagi"
> E: gates/gate-10_item_database.md L238: "A catalogue gate passes only when no row it owns has a PENDING token in a field it owns."
> E: gates/gate-10_item_database.md L240: "A token stands alone"
> E: reviews/gate-22/findings_a1.md L278: "holds only its value (ED-420"

This is K1. I parsed D: the header is L171 and the rows are L173 to L186. There are 14 rows of 17 cells, and no cell is empty. With C's common values (L126 to L161), the rows cover all of Gate 10's fields:
- the 28 B2 core fields
- the 17 B3 gear fields
- the 11 WPN ext keys (Gate 10 L305)

The only token left in an owned cell is `more=PENDING:G27` in combat_stats. It stands alone on its own key, which B1 allows (L240). Gate 10's pass condition (L238) now holds.

a1 R-3, point by point:
1. 0005's relocation holds only its value. Met: L177's relocation cell is just the ED-420 common rule.
2. No owned cell holds a token next to a value or a comment. Met: a search of L173 to L186 finds no such cell.
3. The Cliffs' fog is stated in words. Met in four places:
   - 0005's notes
   - F L358
   - ED-440 (L394)
   - XQ-96 (L408), which says the Cliffs' three sarcophagi crack with no fog until Gate 94 rules
4. The claims at v1 L118, L201 and L397 are corrected. Met at C L122, E2 L273 and record L479.

### Criterion (2)
Met: yes
> E: 01_roadmap.md L181: "The once-per-world legends (declined SB-005 reconsidered with its fix), mythic and cursed weapons, their rumour chains, curses and relocation."
> E: gates/gate-22_legendary.md L51: "twelve, reconsidered with its Fix"
> E: sources/gdd/appendix_d_era2_sandbox_content_v1.md L1194: "### SB-005 The Whisper Arsenal"

This is K2. A's list (L10: 14 rows in four sub-families) matches D's 14 rows one for one:
- SB-005's twelve from Appendix D (from L1194), each with critic A's Fix.
- The two cursed weapons the map places (L64): 0004 from MI-049 and 0005 from MI-048.

Every row has a rumour chain, a curse and a relocation cell. Each kind with no row is named with an owner:
- the bomb lance (L76, Gate 28; see M-4)
- meteorite iron as a material (E6; Gates 83 and 90)

### Criterion (3)
Met: yes
> E: gates/gate-22_legendary.md L279: "37 pairs (36 Pierce, 1 Fire)"
> E: gates/gate-22_legendary.md L180: "reload_s=4;ready_s=1.0;range_m=800;noise=Loud;hit_class=Heavy"
> E: gates/gate-16_smgs_carbines_rifles.md L39: "| BL | 3.0 to 3.5 (clip or box) | 0.9 to 1.1 | 300 to 500 |"
> E: gates/gate-22_legendary.md L325: "Its plain numbers are not above the best store rows of its kind."

This is K3. All 14 legends share one notional price (tier 5, F005), so Gate 6 G applies across the whole set.

**Damage classes and pairs.** The classes are Pierce 9, Fire 2, Penetrator 1, Line 1 and Blast 1, which gives E2's 37 same-class pairs.
- 17 pairs can be compared on numbers: 6 blade pairs, 10 ranged Pierce pairs and 1 Fire pair. I recomputed all 17, and none is dominated.
- The other 20 pairs set a blade against a gun, so they differ in reach.

**E3 and E4.** E3's extremes are all true:
- 0012 has the fastest ready time (0.4 s).
- 0021 has the fastest reload (2 s).
- 0013 has the longest range (800 m).
- Each of these is the only one of its kind: the pocket carry, the Silent ranged row, the Massive melee row, the Whip reach, and the Penetrator, Line and Blast rows.

E4's claims are also true.

**Trick value.** A Trick is worth at most 1 point (L159; ED-418), which is inside Gate 6 C.6's cap of 2.

**Bands.** The numbers I checked against Gates 15 to 20 sit inside their families' bands, with one exception (M-1): 0013's 800 m is above Gate 16 BL, the family ED-443 puts it in. 0013 is still not dominated, because BL reloads faster and reaches Massive at G4 and G5. Numbers are placeholders (R-10), so M-1 is Minor.

### Criterion (4)
Met: yes
> E: gates/gate-22_legendary.md L482: "Every weapon is named by kind and pattern, never a maker or model."
> E: gates/gate-22_legendary.md L395: "made of common words, not a mark"
> E: gates/gate-03_originality_bible.md L124: "A shared word in another trade, or a shared generic word, is a near-hit"

This is K4. Every row's name_check is "Working (descriptive, Gate 3 A2)", sent to Gate 3's screen (L129).

I searched canon, the sources and every gate for each name and each Keeper:
- The invented parts (Lysander, Corwith, Vesper, Embalmer) appear nowhere else.
- The other words are generic, or come from SB-005's own text.
- "The Thirsting Blade" is also a rules term in a tabletop game. ED-441 records this, and under Gate 3 L124 it is a near-hit, not a clash.

I believe no name is a real trademark, model name, catchphrase or franchise look.

### Criterion (5)
Met: yes
> E: gates/gate-22_legendary.md L197: "The end yields the legend only to a character holding every token of the current seeding."
> E: gates/gate-22_legendary.md L245: "on every row, a guide saves nothing."
> E: gates/gate-11_information_rule.md L143: "A three-link chain costs up to 12 visits (7.5 on average), each link found before the next is known."
> E: gates/gate-22_legendary.md L248: "So a find with no written lead still starts the race."
> E: gates/gate-22_legendary.md L507: "One no-farming rule covers every legend"
> E: reviews/gate-22/findings_a1.md L264: "the guide test recomputed in visits, both for a chain-follower and for a guide-holder who goes straight to the end"

a1 R-1, point by point:
1. Each row a1 named now has option (a), (b) or (c). Met:
   - 0002, 0003, 0011, 0014 and 0032 use (b), tokens.
   - 0001, 0005, 0013, 0021, 0022 and 0031 use (c), A10 entries (L208 to L218), each paired with (b).
   - 0033 uses (a) with (b).
   - 0004 keeps its tallies, and 0012 keeps its pawn ticket.

   Each row's "Find needs" names a token from every link, and the end yields the legend only to someone holding all of them (L197).
2. The guide test is recounted in visits for both the chain-follower and the guide-holder. Met. I recomputed all 14 rows of D1's table (L226 to L241) using Gate 11's counting (L143):

   | What is searched | Worst case | Average |
   | --- | --- | --- |
   | A link with 4 candidate sites | 4 | 2.5 |
   | An end with 5 candidate sites | 5 | 3 |
   | A blind search over 12 sites | 12 | 6.5 |

   Every figure in the table is right. For example, 0033 costs 21 visits worst case and 13 on average for the follower, against 32 and 19 for the guide-holder. 0022's count uses the Kraken's 4 reaches, which Gate 11 L212 allows. On 0012, skipping L1 costs 17 and 9.5, against the follower's 13 and 8.
3. ED-419 is corrected. Met: ED-438 (L392) replaces it, and both G and the log note this on ED-419.
4. What starts the rival without a lead is stated. Met: ED-439 (L393; D1 L247 to L254) names three triggers: the first lead, the first token, or the first entry into a candidate end site.

Fresh check:
- Every link has at least 4 candidate sites.
- An end that sits in a single area is only ever spoken at P3, following the Wolfman precedent.
- The A10 entries go through the owning gate's field 19, each with a reason (Gate 11 L192).
- L507's single no-farming rule rests on two of Gate 11's rules:
  - A legend is one of a kind per world, and its chain is reseeded each season it closes without the player holding it (ED-215).
  - Only NPCs can take a legend.
- Release also bars the releasing character from that legend's chain (L109).
- ED-439's wording is M-6, and the headquarters route is O-1.

### C0 (a)
Met: yes
> E: gates/gate-22_legendary.md L93: "At the placeholder $50,000 a week that choice bites at S1 and S2 only"
> E: gates/gate-22_legendary.md L101: "Each legend has one Keeper, an NPC at a post near its home (D)."

Each of B's depth layers (L90 to L98) is a rule or a number:
- **Minute one:** the player hears a rumour in a bar and writes it in the Lead Book, which starts the rival's 20-day clock (L91).
- **The hold-or-release choice** and the Due.
- **Money:** about $7,100 an hour (L96).
- **Stakes:** the unpaid weeks (L104 to L107) bring a tell, then hunters, then relocation.
- **Customization:** skin and engraving only (SB-065).
- **Links:** listed in I.
- **Era 1:** L98.

The Keeper, Release, Display and the Codex (L101 to L111) are rules, not adjectives.

The money claim checks out. $50,000 over 7 hours of play is about $7,143 an hour. That is 3.7% to 6.6% of S1's gross per hour (Gate 4 L139 to L157), and 0.84% of S2's Mogul rate. Where a Keeper stands is M-2.

### C0 (b)
Met: yes
> E: gates/gate-22_legendary.md L337: "Main falls recur on the world clock at an interval Gate 90 sets (Rachel 07:32Z; ED-440)"
> E: sources/map/map_idea_ledger.md L71: "Every once-per-save event in this session recurs on the world clock instead"
> E: gates/gate-22_legendary.md L185: "moved from Paradise Strip so the rival hunts its own ground"
> E: sources/map/map_idea_ledger.md L314: "| MI-025 | The Belfry | A-01, A-02 | Both |"

a1 R-2, point by point:
1. The main mass recurs on the world clock at Gate 90's interval. Met: E6 L337.
2. E6's "How many" column says so. Met: L331 to L337.
3. F's MI-162 row and ED-424 cite the ruling. Met:
   - F L362 reads "adopted; Recurs, Rachel 07:32Z".
   - ED-440 (L394) replaces ED-424's count, and ED-424 carries a note saying so (L391).

These sources now agree with the gate:
- Rachel's ruling (map ledger L71)
- MI-162's adopted "Recurs" status (map ledger L242 and L3133)
- Gate 2 L400
- Gate 11 L50
- Gate 8 L116

Fresh check:
- Each rival's ground and presence match map Gate 1 section C (MA-02, MA-04, MA-07, MA-10, MA-15, MA-17, MA-24).
- No post stands in MA-30 or MA-31.
- 0032's moved end stays clear of MI-025's belfries and MI-101's bells (L185, L367).
- MI-048's five sarcophagi and MI-049's darker fog are kept.
- DOC-04 row 21 ("No ritual has any effect") is kept (L373).

Nothing contradicts canon, so no conflict-register entry is needed. D1's statement about the map's roster (L195) is M-3.

### C0 (c)
Met: yes
> E: gates/gate-08_era_line.md L377: "| XG-093 | Urban-legend and experimental weapons | Nothing (above the line) | Found | 20; 22 |"
> E: gates/gate-22_legendary.md L341: "Falls and pieces are world in Era 1"
> E: gates/gate-08_era_line.md L282: "Found: a legend weapon"

Every legend is Era 2 (F L370; XG-087). The `xg_rows` on 0004, 0005, 0013 and 0022 carry their DOC-04 rows (36, 41, 44, 79, 112 and 151; F L374), and Gate 8's Era 1 states are kept:
- XG-093 shows nothing above the line in Era 1.
- XG-014 is a rumour, and finding it leads to a legend's source.
- Meteorite falls and pieces exist in the Era 1 world (L341; Gate 8 L116).

`doc04_row` is NONE on every row, because no row is itself a GDD item (L439). Nothing above the Era 1 line is shown in Era 1.

### C0 (d)
Met: yes
> E: gates/gate-22_legendary.md L265: "It is used for two things only: the tier (5, the C.6 band of F005; Gate 10 B3) and the Due (1%, $50,000 a week; SB-065)."
> E: gates/gate-04_economy_model.md L268: "| F005 | C.6 | Gear and stats, tier 5 | $5M | per slot | Any cash | Adopted |"
> E: gates/gate-04_economy_model.md L139: "| S1 | A01 35%, A02 20%, A04 25%, A05 20% | $192.5k | $192.5k (100%) |"
> E: gates/gate-22_legendary.md L325: "slower than 13 of Gate 15"

- The notional value is F005's $5M. It is used only for the tier and for the Due, which is 1% of it, $50,000 a week.
- The hourly figure (L96) and the S1/S2 claim (L93) both check out against Gate 4.
- E5's comparisons check out against Gates 15, 17, 19 and 20. For example, 13 of Gate 15's 16 revolver rows reload in 2.5 to 5 s.
- The Trick's 1-point value follows Gate 21's precedent and stays inside Gate 6 C.6.
- Gate 4's F057, F070, I4 and I14 are read as written.
- The one mismatch is 0013 against Gate 16's BL band (M-1). I class it as Minor because numbers are placeholders (R-10).

### C0 (e)
Met: yes
> E: gates/gate-22_legendary.md L129: "Working (descriptive, Gate 3 A2)"
> E: gates/gate-22_legendary.md L395: "an invented name that repeats no name in canon"

Every new name is a descriptive working name, sent to Gate 3's screen. ED-441 (L395) records the screening; my own name search is under Criterion (4). In my judgement no name is a real trademark, model name, catchphrase or franchise look, so nothing is Required under R-5.

### C0 (f)
Met: yes
> E: gates/gate-22_legendary.md L469: "A trick that acts on a vehicle or boat spares one with a minor or a scout aboard"
> E: gates/gate-22_legendary.md L471: "hook pulls an adult driver out of a car"

R-8 holds on every row:
- ED-423: no Trick or Curse harms a minor or a scout.
  - The Thirsting Blade stops dead at one.
  - Greek Fire parts around one.
  - The Urumi, the revolver's curve and the Lucky Hand's wish act on adults only (L467).
- Fog, police, blackout and monsters brought by a curse, the Chrononauts and the week-2 hunters never act on a minor (L468; ED-444).
- 0033's blackout spares hospitals, the police and anything on a generator (L398).
- 0004 never fells vault, safe or strong-room doors (L398).
- 0001's curse needs an adult enemy (L173).
- 0011's misfire applies only on a shot at an adult (L178).
- No row carries a person (L471).

There is one clarity gap: ED-444's list of vehicle tricks leaves out the Khopesh's hook (M-7).

### C0 (g)
Met: yes
> E: working/sandbox_idea_ledger.md L433: "Fix: Trick off in unpaid weeks, so no free power (C.6)."
> E: working/sandbox_idea_ledger.md L434: "Fix: make the Due a standing debit, not a weekly errand to the Keeper (no chores)."
> E: gates/gate-22_legendary.md L351: "Carried with Fixes A, B and C"
> E: working/ideas_session2.md L31: "A permanent sink scaled to late-game income; C.13 (Curse tells feed heat), C.14 (hunters)."

Sandbox ideas:
- SB-005 was declined, and Gate 1 L371 sends it here to be reconsidered. It is carried in all twelve rows with critic A's Fix (F L350).
- SB-065 (adopted; lands at Gate 22) is carried with Fixes A, B and C. Its collector sale is held for Rachel as XQ-94, with a reason.
- SB-001's Codex half, SB-004 and SB-008 are carried (F L352 to L354).
- SB-063 and SB-064 (both declined) are considered, and the decision is recorded (L355).

Map ideas:
- Gate 1 section E lands four map ideas here:
  - MI-048 (L418)
  - MI-049 (L419)
  - MI-132 (L500)
  - MI-154 (L522)
- Gate 2 lands MI-162 here.
- All five are carried with their Fix lines (F L358 to L362).
- MI-158 (Gate 1 L526, held for later) was moved to Gates 48 and 25 (Gate 21 a1 L288; Gate 22 a1 L200).
- MI-147's own "Where it lands" line names Gate 22, but Gate 1 L515 and Gate 12 L394 send it to Gate 11 only.
- MI-012, MI-025, MI-047, MI-091 and MI-093 list "22" in map sessions 1 to 4. There the numbers are map gates, as C0 (g) itself notes, and section E lands none of them here. MI-047 was also declined.

There is one small gap: SB-065's link "C.13 (Curse tells feed heat)" is not stated for the unpaid tells (M-10).

### C0 (h)
Met: yes
> E: gates/gate-22_legendary.md L492: "XQ-94 to XQ-96 are working assumptions, not decided."
> E: CROSS_THREAD_QUESTIONS.md L63: "D names candidate areas and site kinds for every link"

Each open question carries a working assumption and is not presented as decided (H L406 to L408):
- XQ-94: the collector sale, for Rachel.
- XQ-95: Gate 9's raids.
- XQ-96: for the map thread and Gate 94, covering siting, the named presences and the Cliffs' fog.

Gate 90's recurrence interval is named as Gate 90's (L337). The questions log, however, still holds version 1's XQ-96 text, PENDING token included (L63), although L547 says the text was edited. That is M-4.

### C0 (i)
Met: yes
> E: gates/gate-22_legendary.md L493: "Gates 13 (ED-318) and 18 (version 3) are parked, not passed, and are read as written."
> E: 04_decisions_log.md L478: "A dropped legend narrows Gate 7 B4 (amends ED-421 by naming it; a1 M-12)."
> E: gates/gate-22_legendary.md L440: "rule is widened or narrowed"

Every passed gate it touches still stands; see the section below. The sources it cites are current:
- Gate 21 has passed (ED-425).
- Gates 13 and 18 are parked and read as written.
- Gate 23 is only named.

Two rules change, for legends only:
- Gate 7 B4 lets anyone take a dropped item; ED-442 narrows that for legends and says so. This follows Gate 11's passed rule that only NPCs can take a legend (L157).
- Gate 11 A6's rival start gains two triggers for legends (ED-439). This goes through the route Gate 11 L192 gives an owning gate.

So L440's blanket sentence, that no passed gate's rule is widened or narrowed, is stale (M-4).

### C0 (j)
Met: n/a (the gate holds no competition and names no R-5 reference)
> E: gates/gate-22_legendary.md L494: "No competition: no legend fills a slot, and its Trick is off in sanctioned brackets (ED-418)."

No legend fills a competition slot. ED-418 (L385) switches the Trick off in sanctioned brackets, never makes it a boss key, and never lets it land a boss's finishing hit. Any street bracket that admits a legend belongs to its own gate. I found no reference Rachel named under R-5 for legend hunts, so there is no feel to state here.

### C0 (k)
Met: yes
> E: gates/gate-22_legendary.md L470: "No row is a Troop 66 weapon or pattern. No chain, rival or Keeper is the troop or passes through a scout."

Troop 66 appears only as people that every system spares:
- ED-423: no Trick or Curse harms a scout.
- ED-444 and L469: a vehicle trick spares a car or boat with a scout aboard.
- 0031's fire parts around a scout (L184).
- The adults a curse brings never act on a scout (L468).

This matches the working assumption the passed gates apply (Gate 7 L338: never a Troop 66 scout).

### C0 (l)
Met: yes
> E: gates/gate-22_legendary.md L496: "No chore. The Due is a standing debit, not an errand (SB-065 Fixes B and C)."
> E: gates/gate-22_legendary.md L102: "not an errand: it comes out of the base safes"

- The Due is taken automatically. The player never walks it to a Keeper (L102).
- Unpaid weeks escalate through stakes, not tasks: the Trick goes off, then a tell, hunters and relocation.
- The chain is a race against a rival crew, so it earns its place through conflict and payoff (D-43).
- There is no preparation loop.

### Required corrections
None. a1's R-1, R-2 and R-3 are fixed on every point of their "A fix must show" lists. The point-by-point checks are under Criterion (5), C0 (b) and Criterion (1).

### Minor findings
**M-1. 0013's range against its own family.**
- ED-443 (L397) puts 0013 in Gate 16's bolt rifles (BL), whose band is 300 to 500 m (Gate 16 L39). Even BL's $4.25M G5 reaches only 500 m. 0013 has 800 m (L180).
- E5 (L325) says its plain numbers are not above the best store rows of its kind. That holds only against Gate 17's SN rows, where 0102 also has 800 m.
- E5's "1,000 m to 1,500 m" for Gate 17's long rifles also leaves out AM 0113, which reaches 1,800 m.

Fix: compare 0013 with BL in E5. Then either bring it into BL's band, or state the excess as a legend's exception for Gate 28 to check.

**M-2. Where a Keeper stands.**
- B says each Keeper is "an NPC at a post near its home (D)" (L101). But D names only each Keeper's role, such as a knife-grinder or a temple drummer (L173 to L186), and never a post.
- Every end is reseeded each season (ED-215), so "near its home" moves.
- Ownership is circular:
  - XQ-96 (L408) says the posts are Gate 23's to site.
  - Gate 23 L372 calls the Keepers "People at their Gate 22 posts".
- Both the find (L101) and Release (L109) need the Keeper.

Fix: write one rule for where a Keeper stands, for example a fixed post in a named area of the row that does not move with the reseed, and name one owner for siting it.

**M-3. D1 states the map's site kinds as fact.** L195 says each moved end's new area is one the map's roster holds for that kind of site. The moved ends are 0011 (MA-10), 0012 (MA-04) and 0032 (MA-02). But map Gate 1 section C (L205 to L245) lists ground and presence only, not site kinds, and XQ-96 already asks the map to site these ends.

Fix: mark the site-kind half of L195 as XQ-96's working assumption.

**M-4. Stale or wrong records.**
- (a) CROSS_THREAD_QUESTIONS.md L63 still holds version 1's XQ-96, including "(PENDING:G94)". L547 and the M-13 row (L540) say the text was edited, but only the gate's H was.
- (b) L440 says no passed gate's rule is widened or narrowed. ED-442 says it narrows Gate 7 B4, and ED-439 adds rival-start triggers to Gate 11 A6 for legends.
- (c) L76 gives WPN.EXP.0041 and 0083 as the bomb lance's nearest rows. Gate 20 L405 pairs them in order:
  - 0041 is the backpack flamethrower (Gate 18 L309), the flame projector's nearest row.
  - 0083 is the deck harpoon cannon (Gate 18 L336), the bomb lance's nearest row.

Fix: update the log, qualify L440, and give the bomb lance 0083 only.

**M-5. Two Halls of Exploits.**
- L30 and L110 put SB-005's Hall of Exploits with the Codex wall at Gate 89, and say no raid takes a legend on display.
- Gate 12 L229 gives XG-056, "The Hall of Exploits", to Gates 53 and 87 as "Solo, raidable". Gate 1 L416 (MI-045) also puts it at Gates 53 and 87.

Fix: either say that SB-005's display is the Codex wall only, or tell Gates 53 and 87 that a legend shown in XG-056's Hall is never raided (Gate 11).

**M-6. ED-439 cites the wrong route.**
- ED-439 (L393) calls its three triggers "the clock field 19 asks the owning gate to write".
- Field 19's clock is the subject's own: "its clock (a cache's refill, A5)" (Gate 11 L399).
- The triggers change A6's rival start. That is the other kind of fix an owning gate may add through field 19 with a reason (Gate 11 L192).

Fix: cite L192 instead of the clock, and name Gate 28's phase integration check, as ED-438 does (L392).

**M-7. The hook and minors.** ED-444 and L469 list the tricks that act on a vehicle: 0033, 0022, 0013 and 0031. L471 says the Khopesh's hook (0005) pulls an adult driver out of a car, but nothing says what happens when a minor or a scout is aboard. ED-423's general rule probably covers this case, but the list reads as complete.

Fix: add 0005 to ED-444, so the hook never takes a driver from a car with a minor or a scout aboard.

**M-8. 0001's carry.**
- 0001 is a katana-pattern Edo-period sword (swords / medium / Edo period / cut). It is carried "Medium; belt (the one melee place)" (L173).
- Gate 13's katanas are carried on the back sling (Gate 13 L160 to L164).
- Logged decision ED-316 puts a two-handed weapon on the back sling (Gate 13 L47).

Fix: state that 0001 is one-handed and why, or move it to the back sling.

**M-9. 0022's "reel key".** L183 says the Kraken kill yields 0022's reel key. But ED-374 uses "keys" for keys per boss kind, and it reserves EXP serials for harpoon keys, the Kraken's included.

Fix: call it a token (D1's word), so Gate 49 does not build it as a boss key.

**M-10. SB-065's heat link.** SB-065's own text links to "C.13 (Curse tells feed heat)" (working/ideas_session2.md L31). The unpaid tells (L104, L108) are a look that anyone within 50 m can see, but the gate never says whether seeing one feeds heat.

Fix: say whether it does, through Gate 45, or record why not.

**M-11. 0033's unnamed areas.** 0033's L4 and its end use "three of its areas" of MI-046's Pylon Line (L186). But the Pylon Line has five areas (map ledger L685), and field 19 asks for each tell's set of candidates.

Fix: name the three MA codes.

### Optional
- **O-1.** Say whether taking a legend back from a rival's headquarters needs the tokens. Under ED-439, entering one public end site starts the race. A player could let the rival's 20 days run out, then take the legend by force (L93, L105; this is Gate 11's own route) and skip every link. D1's guide test does not count this route.
- **O-2.** a1's O-1 to O-3 are still open for Gates 28, 6 and 9 (L544).
- **O-3.** L91 calls the opening rumour P1. By my count, one area holds more than half of L1's candidate sites on 0001, 0002, 0004, 0011, 0014, 0022 and 0032. Gate 11 lets a source speak at a rung only where no place holds more than half the weight. Check which rung each opening rumour can speak at, or spread L1's sites. D1's visit counts do not change.

### Earlier passed gates still stand
**Gates read.**
- Passed: 1 to 12, 14 to 17, and 19 to 21.
- Parked: 13 and 18, read as written.
- Gate 23 is written but not reviewed (its attempt 1 is held under ED-445), and it is only named here.
- Gate 22 edits no other gate's text.

**Gate by gate.**
- **Gate 1:** section E's landings are followed (C0 g).
- **Gate 2:** MI-162's landing and its recurrence are now followed (ED-440).
- **Gate 3:** the names are screened.
- **Gate 4:** F005, F057, F070, I4 and I14 are read as written.
- **Gate 5:** the T10 Ledger has no legends, and Gate 22 adds none.
- **Gate 6:** C.6 and G hold. A Trick is worth at most 1 point, and no item is strictly better than another.
- **Gate 7:** B4 is narrowed for legends only, by ED-442. ED-442 names the change and rests on Gate 11's rule that only NPCs take a legend. D1's carry rows are used as written.
- **Gate 8:** the Era 1 states are kept.
- **Gate 9:** A2 and E2 are kept (ED-421, XQ-95).
- **Gate 10:** K1 now holds, with no PENDING token in an owned field (L238).
- **Gate 11:** the engine is used as written. The A10 entries and ED-439's start triggers go through L192's owner route; the wording issue is M-6.
- **Gate 12:** the XG rows are kept. XG-056's owner is M-5.
- **Gates 15 to 17, 19 and 20:** the numbers match, except 0013 against Gate 16 BL (M-1). Gate 20's ED-393, ED-394 and ED-398 are followed.
- **Gate 21:** its 1-point Trick precedent is followed.

**Edits since attempt 1.** None of them changes a rule of a passed gate. The commits are f042923, 7407523, bce43ea, a4a2acd, ead1867 and 0a7f196. They touch:
- 00_program.md: progress rows.
- 01_roadmap.md: the next free IDs.
- 02_findings_ledger.md: XF-669 to XF-672.
- The audit log.
- 04_decisions_log.md: ED-426 to ED-445. ED-426 to ED-437 are Gate 23's, and ED-445 holds Gate 23's review.
- The questions log: XQ-97 to XQ-99.
- The conflict register: XC-11 to XC-13, all Gate 23's.

ED-415 to ED-424 and ED-438 to ED-444 read the same in the log and in G. ED-416, ED-419, ED-421 and ED-424 differ only by notes pointing to their amendments.

### What I read
Everything was read at commit 0a7f196 through git. Paths are relative to P unless they start with `sources/`.

**This gate and its review:**
- reviews/gate-22/brief_a2.md
- reviews/gate-22/findings_a1.md (all of it)
- gates/gate-22_legendary.md version 2 (all 547 lines), and its diff from version 1 (cda8bab)

**Program files and logs:**
- 00_program.md (R-1 to R-10, sections 3 and 7, XD-06)
- 01_roadmap.md (C0, K1 to K4, entry 22)
- PATHS_IN_THIS_REPO.md
- 02_findings_ledger.md
- 04_decisions_log.md
- CROSS_THREAD_QUESTIONS.md
- working/conflict_register.md
- the audit log
- git log cda8bab..0a7f196

**Other gates:**
- gate-01_sandbox_baseline.md (section E)
- gate-02 (MI-162)
- gate-03_originality_bible.md
- gate-04_economy_model.md
- gate-05 (T10)
- gate-06
- gate-07_player_in_era2.md
- gate-08_era_line.md
- gate-09
- gate-10_item_database.md
- gate-11_information_rule.md
- gate-12_foundations_integration.md
- gate-13_melee.md
- gate-14 (searched only)
- gate-15
- gate-16_smgs_carbines_rifles.md
- gate-17_shotguns_mgs_snipers.md
- gate-18_launchers_explosives_heavy.md
- gate-19
- gate-20_experimental_prototype.md
- gate-21
- gate-23_arms_makers_trade.md (the Keepers and pawnshop lines only)

**Ideas and other reviews:**
- working/sandbox_idea_ledger.md
- working/ideas_session2.md
- reviews/gate-21/findings_a1.md (L286 to L288, L455 to L458)

**Sources:**
- sources/map/map_idea_ledger.md
- sources/map/gate-01_map_baseline.md (sections C and E)
- sources/gdd/appendix_d_era2_sandbox_content_v1.md (SB-005 from L1194, and L333)
- GDD Appendix C (C.14)
- the GDD text
- the DOC-04 export (rows 21, 36, 41 and 112)

**Not read or not used:**
- I did not read working/held_reviews/, as the brief says.
- I did not use /mnt/project-files/.
- Nothing in the repository was edited or committed. Scratch extracts and scripts went to /tmp only.
- "Tool calls" counts every call before this hand-back.

Verdict: PASS
No R-n.
M-1: 0013's 800 m is above Gate 16 BL (300 to 500 m), the family ED-443 files it in, and E5 (L325) compares it only with Gate 17.
M-2: No rule says where a Keeper stands: D names roles, not posts; XQ-96 gives the posts to Gate 23, and Gate 23 L372 calls them Gate 22's.
M-3: D1 L195 states the map's roster holds the moved ends' site kinds; map Gate 1 section C lists ground and presence only, so mark it as XQ-96's working assumption.
M-4: Stale records: the questions log L63 keeps version 1's XQ-96; L440 denies the narrowing ED-442 and ED-439 make; L76 gives the bomb lance 0041, the flame projector's nearest row.
M-5: SB-005's Hall of Exploits is placed at Gate 89 (L30, L110), but XG-056 The Hall of Exploits belongs to Gates 53 and 87 and is raidable (Gate 12 L229).
M-6: ED-439 calls its triggers field 19's clock; they are an owner fix under Gate 11 L192 and should name Gate 28's check, as ED-438 does.
M-7: ED-444's vehicle list (L398, L469) leaves out 0005's hook, which pulls a driver from a car (L471).
M-8: 0001, a katana-pattern sword, is carried on the belt (L173); Gate 13's katanas and ED-316 put a two-handed blade on the back sling.
M-9: 0022's reel key (L183) shares the word key with ED-374's boss keys; call it a token.
M-10: SB-065's link C.13, curse tells feed heat (ideas_session2 L31), is not stated for the unpaid tells (L108).
M-11: 0033's L4 and end use three of MI-046's areas without codes (L186); the Pylon Line has five.
