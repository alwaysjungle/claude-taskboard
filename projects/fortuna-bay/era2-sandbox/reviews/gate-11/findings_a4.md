Reviewed commit: 5e439e92810156814c8d2eedae300cb7aef4463d
Deliverable: gates/gate-11_information_rule.md
Critic: Claude Code general-purpose subagent, Opus 5.5, max effort, launched 2026-12-09T05:38Z
Started: 2026-12-09T05:38Z
Finished: 2026-12-09T06:14Z
Tool calls: 106 (every call before this hand-back, which is the 107th)
Verdict: REVISE

**Summary.** Version 4 is a buildable engine with rules and numbers for every source, and it meets attempt 3's R-1 list item by item. It does not pass, because of three required corrections:
- **R-1 (medium).** The new false-lead pool is not bounded by the gate's own free tells: MI-122's arrow, a boss's free tells and a chain clue's area. Once a player holds the free tell, a lead pointing outside it is false on sight, and a lead inside it is truer than its source's rate. A6's count and K's claim fail there.
- **R-2 (medium, narrow).** A6 lets another player's raid take and hold a legendary weapon. Passed Gate 9 allows no such take (E2's list; XG-093 is "Solo; goods"), the gate's own ED-218 cannot follow it, and there is no conflict entry.
- **R-3 (process).** Gate 11 failed its third review in a row at attempt 3. The research team of program section 3 step 8 (Rachel's XD-08 and XD-09) was not run: version 4 was revised from version 3, and the checker's P3 rule rejects attempt 4 without the four research reports.

Eight minor findings and four optional points follow.

**Attempt 3's R-1, checked against its "What a fix must show" list: met in letter.**
- The pool is "the places it could be, as far as anything public tells" (A3):
  - its own candidates inside the hearing;
  - the Pylon Line's corridor and the harbour substation for skins;
  - the ground an adopted idea fixes for A10's subjects.
- A false lead never names the true place. Across families, false leads never name the same place, stale leads included.
- When the hearing holds too few places: a source needs at least 3 pool places at a rung, widened ring by ring. A rung with fewer than 3 citywide is never spoken. A lone candidate never makes a lead sure.
- A3's "never list candidates" claim is withdrawn. A6 now counts why a list does not sort leads.
- Field 19 asks for the pool. B12's example is rechecked, B17 is updated, and ED-192 is amended and logged.

The fix holds against a guide's list and against lore. It does not reach the gate's own free tells (R-1).

**Attempt 3's minors and the earlier fixes.**
- Attempt 3's M-1 to M-11 and O-1, O-3 and O-4 are done in the places L3 names.
- Section L (a1 R-1 to R-7) still stands in version 4: B17, A10's rule, the cache clock, seeded chain links and the visit count, the henchmen and paid-lead limits, instant photos, and MI-127's stock in Era 2.
- Section L2 (a2 R-1 and R-2) still stands: hearings, the free-tell floor of 4, the store's district-then-site move, and henchmen tied to a source's lead.
- Version 4 reworks two of these (B12's decoy rule, A5's even site choice) without undoing them.

### Criterion (1)
Met: yes
> E: gates/gate-11_information_rule.md L349: "system in the register writes its subjects and their tells at its own gate"
> E: gates/gate-11_information_rule.md L355: "Kuthulu (in XG-051) is summoned, not hunted, and is no subject"
> E: gates/gate-01_sandbox_baseline.md L108: "The bonus horrors: the Concrete Trophy-Hunter, the Crater Graboids, the Trillionaire Wolfman, the Scrapyard Blob"
> E: sources/gdd/appendix_c_rough_concepts_v2_12.md L579: "It is not marked on your map. You find it the way you find anything else in Fortuna Bay"

I walked Gate 1's register (B1 to B4) for everything kept off the map. C's table carries each system with a subject kind, its sources, rules on this side and an owning gate:
- roaming skins (XG-055) on MI-046's line (Gate 25);
- relocated stores (XG-085, Gate 36);
- every world boss row (XG-086, 100 and 106; XG-013, 015, 020, 030, 031, 032 and 043 to 047; Gates 47 to 50), with Kuthulu summoned and Davey fixed;
- Strays (XG-083, Gate 61) and legends (XG-093, Gate 22);
- the Ghost Yachts, hauntings, the saucer, the Floor 13 vault and the Alibi floor;
- teachers, MI-066's masters and the Retired;
- exploration finds, fishing runs, radio and the web store.

Field 19 (L371) binds every later spec.

The gaps are small, and none is a missing system:
- Gate 7's billboard man is a source that B does not carry (M-3).
- A10 does not list the bosses whose places adopted ideas fix (M-4).
- Whether the Butcher Shop is itself a subject is still open (XF-598 O-5; M-8).

### Criterion (2)
Met: yes
> E: gates/gate-11_information_rule.md L136: "However the free tells add up, they never narrow a seeded choice below"
> E: gates/gate-11_information_rule.md L139: "Each seeded choice still costs up to 4 site visits"
> E: gates/gate-11_information_rule.md L69: "No person, broadcast, text or listing names the spot."

The per-save seed does its job:
- It sets contents, routes, sites, lairs, schedules, chain links, false places and open codes, inside what A10 keeps.
- Every seeded choice keeps at least 4 candidates after the free tells. MI-122's X is the stated exception; M-5 lists three more that the text does not name.
- The arithmetic is right. With 4 equal candidates a choice costs 2.5 visits on average and 4 at most, and a three-link chain 7.5 and 12. Another save's answer is right 1 time in 4.
- Henchmen watch only a source's lead, at most 2 per subject. Words never give P4. Caches refill. The Kraken's printed table and MI-179's scraps and tokens belong to this save.

So another save's answers are useless, and a guide can still teach grammar, sources and tracks.

A6's count of truth (L142) fails once the player holds a free tell (R-1). That fault is in this save's truth rules, not in a guide carried between saves, so I count it under criterion (3). Hearings also leak presence at about a P1 grain (M-1).

### Criterion (3)
Met: no
> E: gates/gate-11_information_rule.md L238: "Source | Family | Where | Subjects it hears | Highest rung"
> E: gates/gate-11_information_rule.md L93: "so its tips cannot be used as a list of where not to look"
> E: gates/gate-11_information_rule.md L142: "So a lead naming X is true with chance t, the source's own rate, whatever the player knows of the list or the lore."

The rules and numbers are there, and a designer could build and tune them:
- B1's seventeen source rows each have a family, a hearing, a highest rung, a base truth and ceiling, a rate and a cost. B2 to B18 add the rules.
- Trust runs 0 to 5, at +5 points a level. It goes up 1 when a lead proves true and down 2 when one proves false, and goodwill restores it.
- One hostile rule covers all sources. Stale leads count as true.
- Agreement works across families. Within a family, a false lead echoes 1 time in 2.
- Agreement is hard to farm: sources choose the subject, and the two sources where the player names the subject are 100% true.

It is not met because of R-1. Once a free tell is held, the truth rates, the hostile rule's "cannot be used as a list of where not to look" and A6's count all stop holding. That is an exploit the gate says it does not have.

There are also smaller weak points: M-1, M-2, M-3 and M-7.

### C0 (a)
Met: yes
> E: gates/gate-11_information_rule.md L490: "What separates them is judgement about truth, not a list."
> E: 00_program.md L32: "Every activity and system spec states, in this order"

F gives (a) to (h) for the engine, each concrete:
- (a) minute one: the Day 1 bar lead;
- (b) hour ten: contacts, agreement, the scanner and the wall;
- (c) hour fifty: contacts at trust 5, henchmen, kept birds and planted leads;
- (d) customization: sources, henchmen, the cork board and pencil marks;
- (e) stakes: lost time, set-ups 1 in 5, spotted henchmen and scams;
- (f) money, with figures;
- (g) links (J);
- (h) Era 1 (A9).

Hour fifty's "judgement about truth, not a list" holds only once R-1 is fixed.

### C0 (b)
Met: no
> E: gates/gate-11_information_rule.md L147: "while the rival or another player's raid holds it, it sits at that headquarters or base"
> E: gates/gate-09_multiplayer.md L490: "Garage vehicles and the sneaker wall are HQ-bound (A2): wrecked at most, never taken."
> E: gates/gate-09_multiplayer.md L289: "Urban-legend and experimental weapons | Solo; goods"

What holds:
- **Story canon.** The phone follows DOC-04 section 15: the M-C3-02 phone, answering lines only, and no calls with anyone who believes him dead. The story's pools are kept. No subject or false lead sits on a seal site, Stein Island, the Supermax or fenced story ground (A3, H).
- **Rachel's rulings in Appendix C.** C.13 holds: no new address, an unpredictable site, and a footprint map that shows only the shells. C.14 holds: tracks, and no markers.
- **MD-09** is met (A5, ED-215).
- **Adopted map ideas** keep their fixed places and clocks (A10), apart from M-4's gap in the list.

Not met: A6's legend clause contradicts passed Gate 9, and the conflict register has no entry for it (R-2).

Separately, the way this attempt was run skipped Rachel's XD-08 and XD-09 (R-3). That is a process fault, not something the deliverable says.

### C0 (c)
Met: yes
> E: gates/gate-11_information_rule.md L180: "Nothing above the line has a lead in Era 1."
> E: gates/gate-11_information_rule.md L177: "The engine's spoken sources start on Day 1."

In Era 1:
- The spoken sources play only the story's pools.
- The signs, the grounded finds and the Lead Book work, for grounded finds only.
- No rival runs.
- Found photos and Chop Radio's wall show nothing above the line.

On Day 1:
- MI-180 and MI-182 open.
- So do the spiral, the store arrow, the numbers station, MI-157's panels, the loft stashes and the throwing of MI-192's switches.

DOC-04 19.4 rows for C's systems are still not carried (XF-598, ledgered to Gate 12). For MI-125's race trophies, see O-2.

### C0 (d)
Met: yes
> E: gates/gate-11_information_rule.md L306: "about $10k at S1 ($109k an hour), $85k at S2 ($850k), $400k at S3 ($4.05M) and $950k at S4 ($9.6M)"
> E: gates/gate-04_economy_model.md L157: "A13 30%, A12 20%, A15 20%, A16 20%, A03 10% | $109k"
> E: gates/gate-04_economy_model.md L535: "No more than 10% of the target's hourly income"

- **Paid leads.** $25k is 13.0% of $192.5k and 22.9% of $109k. Fixers are not among J8's five costs, as ED-198 says.
- **Lo Pike.** Her figures sit at or under J8's 10% of the lowest style's hour at each stage: caps of $10.9k, $85k, $405k and $960k against her $10k, $85k, $400k and $950k.
- **Services.** Barbers' $40 to $400 fall inside F148's $25 to $500, and the shine is F059's.
- **New figures** (the scanner, the paper map and MI-080's maps) go to Gate 92.
- **Rates.** One in-game day is one hour (ED-069). The truth rates, the scam bands (30%, 10% and 3%) and the exit scam (1% per 30 days) are consistent.

### C0 (e)
Met: yes
> E: gates/gate-11_information_rule.md L513: "No real station, show, app or website is named."

- The new names are descriptive: the Lead Book, the night call-in show, the dockside band, the scanner chatter, the classifieds, the boards, vouches and the photo wall.
- Chop Radio, Deacon Abernathy and Lo Pike come from MI-046, MI-122 and C.2.
- "Instant photos" replaces the trademark everywhere.
- I found no real trademark, model name or catchphrase.

### C0 (f)
Met: yes
> E: gates/gate-11_information_rule.md L514: "No subject, lead, set-up or rival involves a minor."
> E: gates/gate-11_information_rule.md L209: "The killer and the victims are fictional adults"

- No minor appears anywhere; MI-197's granddaughter is an adult.
- No Troop 66 scout appears in any source or crew.
- No false lead points to a seal site or Stein Island.
- Nothing above the line shows in Era 1.

### C0 (g)
Met: yes
> E: gates/gate-11_information_rule.md L546: "and the 33 adopted session 6 ideas"
> E: sources/map/map_idea_ledger.md L2774: "Fix: pick the airstrip or the ghost town and say what it holds"

E1 carries MI-046 and the session 5 ideas that Gate 1 section E lands here (MI-121, 122, 123, 125, 126, 127, 147, 157 and 199), with their agreed fixes:
- MI-126's shelters stay fixed, with only their contents seeded;
- MI-127's addresses are read through MI-141's directory, not MI-123's sheet;
- MI-125's messenger uses are cited to this gate;
- MI-157's identity goes to the map thread.

E2 carries all 33 session 6 ideas. The six declined ideas are recorded, and MI-188 is folded into MI-126 as its critics asked.

The gaps are small under XD-06:
- single critics' Fix lines for MI-166, MI-179 and MI-180 (M-6);
- free-tell exceptions that the ideas create (M-5).

Each can be carried as a condition on the idea's own gate.

### C0 (h)
Met: yes
> E: gates/gate-11_information_rule.md L547: "XQ-46 waits on the story thread; XQ-47 (lairs) waits on the map thread"

- XQ-46, XQ-47, XQ-23, MI-157's identity and MI-171's casing are each marked as waiting, with a working assumption.
- ED-198's 13% and 23% figures, and ED-215's reading of MD-09, are logged for Rachel's veto.

### C0 (i)
Met: yes
> E: gates/gate-11_information_rule.md L587: "every gate cited has passed (Gates 9 and 10 on 9 December)"
> E: gates/gate-07_player_in_era2.md L303: "Sells sightings of who went where: one named person or vehicle's last place"

- Gates 1 to 10 are passed and are cited at their passed versions.
- Appendix C v2.12, the GDD v2.12, DOC-04 revision 230 and the map ledger are current.
- Two seams remain: Gate 9's raid rules (R-2, counted under (b)) and Gate 7's billboard man (M-3).

### C0 (j)
Met: yes
> E: gates/gate-11_information_rule.md L263: "in the voice Rachel set for the whole game's dialogue (D-70 and D-71, program R-5)"
> E: gates/gate-11_information_rule.md L587: "(j) no competition here"

- No competition is held here.
- The one Rachel-named reference that touches the engine is R-5's dialogue voice (D-70, D-71). B2 states it for street talk.

### C0 (k)
Met: yes
> E: gates/gate-11_information_rule.md L515: "The engine holds no subject for the troop's arsenal (XG-036)"
> E: gates/gate-11_information_rule.md L149: "never Troop 66 (XQ-11) and never a story character"

- No scout appears in any source or rival crew.
- The arsenal is not a subject.

### C0 (l)
Met: yes
> E: gates/gate-11_information_rule.md L277: "so it is never a chore taken for the lead alone"
> E: gates/gate-11_information_rule.md L260: "sitting longer hears the same talk again"

- Overheard talk is capped, so sitting in a bar is no grind.
- Barbers also groom, and Loyal workers text their leads.
- MI-122's lessons are favours that pass Gate 8 B5's task rule.
- No source asks for a repeated task for its own sake.

### Required corrections

**R-1 (medium). The false-lead pool ignores the gate's own free tells, so a free tell sorts true leads from false.**
(Criterion 3, and A6's count under criterion 2. It opens when version 4's pool fix is read together with version 3's free-tell rule.)

What the deliverable says:
> E: gates/gate-11_information_rule.md L80: "the places it could be, as far as anything public tells"
> E: gates/gate-11_information_rule.md L81: "a relocated store's districts and sites, a boss's lairs, a chain link's candidate sites"
> E: gates/gate-11_information_rule.md L371: "at each rung a source may speak (the places it could be as far as anything public tells: its candidates"
> E: gates/gate-11_information_rule.md L115: "MI-122's arrow on the shell names the district only, so it leaves at least 4 sites."
> E: gates/gate-11_information_rule.md L136: "a boss at least 4 candidate lairs inside any district its free tells point to"
> E: gates/gate-11_information_rule.md L226: "The shop's district and the next: persons and relocators"
> E: gates/gate-11_information_rule.md L583: "a guide's full list or a subject's lore never sorts true leads from false"

**The fault.**
- **The principle is right, but the rule is not.** A3's principle (L80) is right. But its concrete list (L81) and field 19's wording (L371) set the pool to all of the subject's candidates: a relocated store's districts and sites, a boss's lairs, a chain link's candidate sites. An owning gate that follows L81 and field 19 writes that unbounded pool, and A6's count assumes it.
- **The gate's own free tells narrow the subject's place below that pool:**
  - MI-122's arrow names a moved store's new district, and the store never goes back to the district it left (A5, C's XG-085 row);
  - a boss's free tells point to a district (A6);
  - a chain link's clue names an area (A6).
- **The hearings let a false lead fall outside the free tell.** Most hearings span several districts:
  - bars, barbers, chop shops, contacts and the Listening Places hear their own district and the next;
  - Loyal workers hear their areas and the next;
  - widening adds more rings.

  So a source near the store's new district may give a false P2 or P3 naming a site in another candidate district, or in the district the store left. A player who has read the arrow knows that lead is false on sight. A lead inside the arrow's district is then truer than its source's rate.
- **Paid leads leak too.** A fixer asked about another candidate district can sell the moved store there as that district's decoy (B12). A player who read the arrow knows every such lead is false.
- **A worked case.** A store's 3 candidate districts, with 4 sites each, all lie in a bar's hearing, so n = 12. A true P3 names one of the 4 sites in the arrow's district. A false P3 names one of the other 11 sites, 3 of them in that district. For a bartender at 75%:
  - a lead inside the arrow's district is true 0.75 / (0.75 + 0.25 × 3/11), about 92% of the time;
  - a lead outside it is false every time;
  - with 2 candidate districts in the hearing (n = 8), a lead inside is true about 88% of the time.

  In general, if the free tell leaves k of the n pool places, a lead inside is true t / (t + (1 − t)(k − 1)/(n − 1)) of the time. The same sort works on:
  - a boss's lairs outside the district its free tells point to;
  - a chain link's sites outside its clue's area;
  - P1 leads, such as B3's classifieds, checked against the arrow.
- **The consequences.**
  - A6's count holds only when the player's knowledge excludes no pool place, so L142 and K item 2 over-claim.
  - A hostile source's set-ups that point outside the free tell are avoided on sight, against A3's "cannot be used as a list of where not to look".
  - F's "judgement about truth, not a list" fails in the same cases.
  - This is attempt 3's fault in a new form: geography sorts truth, now through the free tells.

**Why it holds the gate (XD-06).** The pool is what field 19 makes Gates 22, 25, 36 and 47 to 50 write, and what the map thread places (XQ-23, XQ-47). Bounding the pool by the free tells changes what those gates build:
- A store's bounded pool is 4 sites in one district. If those sites lie in fewer than 3 areas, no source may give a P2 on it (L87), unless the map spreads each district's candidate sites over at least 3 areas.
- The arrow's district is a pool of 1, so no source could give a P1 on a moved store. The classifieds' P1 (B3; C's XG-085 row) has to change.
- Gate 92 prices paid leads on truth rates that this changes.

**What a fix must show.**
- **Pools bounded by the free tells.** Every subject's false-lead pool is bounded by every free tell that the gate or the owning gate gives:
  - a moved store's pool is the candidate sites of the district its arrow names, never the district it left;
  - a boss's pool is the lairs inside the district its free tells point to;
  - a chain link's pool is the candidate sites inside the area its clue names;
  - the same holds for any other free tell that field 19 lists.
- **The rung rules on the bounded pool.** The at-least-3 rule and the widening are restated on the bounded pool, with what each rung does when the pool holds fewer than 3 places there. That covers at least:
  - a P2 on a store whose sites lie in 1 or 2 areas;
  - a P1 on a moved store, including B3's classifieds;
  - whether field 19 must spread candidates (for example, a district's sites over at least 3 areas) so that a rung can be spoken.
- **A6's count.** It is restated for a player who holds every free tell, and the claims in A6 (L142) and K (item 2) are made to match.
- **The records.** Field 19 asks for bounded pools. C's XG-085 and bosses rows, XQ-23 and XQ-47 are updated where the counts change. ED-192 (and ED-193 if needed) is amended and logged.

**R-2 (medium, narrow). A legend "held by another player's raid" contradicts passed Gate 9 and the gate's own ED-218.** (C0 b)
> E: gates/gate-11_information_rule.md L147: "while the rival or another player's raid holds it, it sits at that headquarters or base"
> E: 04_decisions_log.md L251: "while a rival or a raider holds it, it sits at that headquarters or base and is taken back by force"
> E: gates/gate-09_multiplayer.md L490: "Garage vehicles and the sneaker wall are HQ-bound (A2): wrecked at most, never taken."
> E: gates/gate-09_multiplayer.md L289: "Urban-legend and experimental weapons | Solo; goods"
> E: gates/gate-11_information_rule.md L535: "a lead belongs to the world it was heard in"

**The fault.**
- **What A6 says.** A legend leaves the player's hands "by force (taken in a raid or by the rival)". While "another player's raid holds it", it sits at that base, the chain's last link points there, and it is taken back by force.
- **What passed Gate 9 says.** Gate 9 E2 lists what a raid can take:
  - cash up to the loss cap;
  - one wall item, either a no-cash prize (X5; Gate 4 I14's trophies) or a boss head mount (X14).

  Equipment is wrecked. Vehicles and the sneaker wall are never taken. Gate 9 files XG-093 as "Solo; goods". A legend is neither X5 nor X14, and the conflict register has no entry for this.
- **The gate's own ED-218 cannot follow it.** Under ED-218, a lead belongs to the world it was heard in and cannot be chased in another world. So a chain whose last link points into another player's base cannot be followed. A legend that crosses worlds also breaks "one of a kind in each world".
- **ED-215 does not force A6's reading.** As logged, ED-215 says "a raider", which can be read as an NPC raider. So treating that decision as settled does not require A6's reading that the raider is a player.

**Why it holds the gate.** It contradicts a passed gate (step 5). Gate 22 would build legend theft one way or the other, and Gate 9's meters and Gate 87's bases would change if a legend could cross worlds.

**What a fix must show.**
- A6 and ED-215 say who can take a legend, in one of two ways:
  - **NPCs only** (the rival, or an NPC raid that its owning gate names). "Another player's raid" is withdrawn, so Gate 9's take list and XG-093 stand.
  - **Player raids too.** Then there is a conflict-register entry, and Gate 9 is reopened under R-7 with:
    - the rule for a legend crossing worlds: its meter value, one of a kind in both worlds, and where it sits;
    - how the chain's last link and ED-218's lead rule work when the holder is in another world.
- J's Gate 9 and Gate 22 rows match whichever rule is chosen.

**R-3 (process). The research team was not brought in after the third failure in a row.** (Program section 3 step 8; Rachel's XD-08 and XD-09.)
> E: 00_program.md L56: "When a gate fails its third review in a row, the author stops revising from the failed drafts and brings in a research team"
> E: 03_audit_log.md L63: "REVISE (1 required, 11 minor) | reviews/gate-11/findings_a3.md"
> E: gates/gate-11_information_rule.md L7: "fixes attempt 3's required finding (section L3)"
> E: 01_roadmap.md L11: "Gate 11 version 4 is written (false-lead pools, A3); its a4 critic next"
> E: tools/check_gates.py L26: "After three REVISE verdicts in a row on one gate, the next attempt needs the four research reports"
> E: 02_findings_ledger.md L619: "XE-03 | 9 | a1, a2, a3 (reviews/gate-09/findings_a1.md to a3.md"

**What happened.**
- Attempts 1, 2 and 3 were each REVISE (audit log rows for Gate 11 a1 to a3).
- Step 8 says that after the third failure in a row:
  - the author stops revising from the failed drafts and brings in four fresh researchers;
  - their reports go in reviews/gate-11/research/;
  - the escalation is logged as an XE row and in the audit log;
  - the gate is rebuilt from one diagnosis.
- Instead, version 4 was revised from version 3:
  - there is no reviews/gate-11/research/ folder;
  - the XE table ends at XE-03;
  - the roadmap still gives XE-04 as the next free ID.
- The checker's P3 rule rejects attempt 4 for the missing research reports, whatever this verdict is.
- This is the pattern step 8 exists for: each fix to the truth layer has opened the next leak (a2 R-1, then a3 R-1, then R-1 above).

This is not a design fault in version 4, and the verdict would be REVISE on R-1 and R-2 alone. I list it as required for two reasons: it contradicts Rachel's rulings (step 5), and the next attempt cannot count without it.

**What a fix must show.**
- **The team.** Four fresh agents run: the pattern researcher, the outside researcher (with citations), the criteria challenger and the idea man, each with its own brief.
- **The reports.** They are saved in reviews/gate-11/research/ as report_pattern.md, report_outside.md, report_criteria.md and report_ideaman.md, and committed before the next findings file.
- **The rebuild.** There is one diagnosis and one recommended fix, and version 5 is rebuilt from them, not from version 4's text, answering R-1 and R-2.
- **The record.** An XE-04 row goes in the findings ledger, with an audit-log entry. Any criterion the challenger finds wrong is changed only by a logged decision.
- **Attempt 4's own P3 failure.** Later commits cannot cure it. How the record handles it is the author's call, but it is logged, not silenced.

### Minor findings

**M-1. Hearings are a presence signal.**
> E: gates/gate-11_information_rule.md L219: "Either way the seed picks the subject among those the source can hear"
- A source speaks only of subjects whose current place is in its hearing. So any lead, true or false, places its subject inside that hearing, and two hearings can triangulate it.
- Where the player names a kind (bar talk asked, chop-shop chatter), nothing says what the source answers when no subject of that kind is in its hearing. A $220 question to a bartender is then a presence check over two districts.
- This is coarse (about P1) and partly intended (C.1: the stable as "your best map"). But B12 added decoys so that paid leads are never a presence check, and the asked sources have no such rule.
- **Fix:** say what an asked source gives when nothing of the kind is in its hearing (a decoy as in B12, or small talk), and record that the presence signal is intended.

**M-2. Paid-informant corner cases.**
> E: gates/gate-11_information_rule.md L309: "Because a subject is in one district at a time, it can be sold at P3 at most once a week."
- **L309 is false.** A subject can be the week's decoy in any district where its pool holds 3 places (L308). So it can be sold at P3 in several districts in a week, all of them false but one at most.
- **A6's 65% is conditional.** A6's "A fixer's 65% stays 65%" holds only when the subject is present. B12 says so; A6 does not.
- **Several P2s on one subject can be voted.** P2s bought on one subject are one family. True ones always name the same area, while false ones echo only 1 time in 2. So the area most of four $5k P2s name is right more often than 65%. Say whether that speed-up below P3 is intended.

**M-3. B does not carry Gate 7's billboard man.**
> E: gates/gate-07_player_in_era2.md L303: "Sells sightings of who went where: one named person or vehicle's last place"
- He sells a named subject's last place at $10k a sighting, three a day.
- B has no row for him: no family, truth rate, rung cap or subject rule. Meanwhile B1 says the player names a kind, never a subject, and A2 says words never give P4.
- **Fix:** give him a family, a rung (P3 at most, never the spot) and a truth rate, and say whether he can sight a skin's carrier or a boss.

**M-4. A10 omits bosses whose place an adopted idea or a passed map gate fixes.**
> E: gates/gate-01_sandbox_baseline.md L388: "The albino croc lives in the flood tubes"
> E: sources/map/gate-01_map_baseline.md L379: "the Megalodon breaching in the harbour by the container cranes and naval piers"
- The missing bosses:
  - the croc in the flood tubes (MI-014);
  - the anaconda in the Sawmill Bayou (MI-026);
  - the Trophy-Hunter's noon hunting ground at the Burning Plaza (MI-027);
  - the Megalodon at the sandbar with the tide (MI-009), with its offal-chute dinner bell (MI-013), and breaching by the cranes and naval piers (map Gate 1).
- C's bosses row names only the Wolfman, the Blob and the bat. A10's general rule still binds the boss gates, so this is a gap in the list.

**M-5. Free-tell exceptions beyond the X are not listed.**
> E: gates/gate-11_information_rule.md L273: "a P3 lead to one seeded dead drop a week, true"
> E: sources/map/map_idea_ledger.md L2912: "A printed menu card turns up in odd places, with the venue as a riddle in the dish names."
- A6 calls MI-122's X "the one exception" to the floor of 4. But three more free tells pin a seeded choice:
  - the numbers station's weekly coordinates: a true P3, free once the code book is found (B3, MI-126);
  - MI-180's menu card, whose dish names riddle the week's venue;
  - MI-122's spiral, "a P3 on a boss from Day 1" (E1).
- Each comes from its idea. **Fix:** list them beside the X in A6 and A10, or bound them.

**M-6. Single critics' Fix lines are not carried (C0 g).**
> E: sources/map/map_idea_ledger.md L2908: "Fix: a deed sold aboard is never a base plot; plots hang only on MI-097's wall."
> E: sources/map/map_idea_ledger.md L2918: "Fix: a first pass found on a dead guest repeats MI-179's tokens; vary one."
- **MI-166** ("11 alone"): Critic A asked for a choice between the airstrip and the ghost town, with what it holds (a plane there needs a C.7 cert). E2 carries only the inversion fix.
- **MI-179:** Critic B's fix (a deed sold aboard is never a base plot) and Critic C's (a deed at auction is Era 2). E2 shows "—"; both fixes can bind Gates 42 and 83.
- **MI-180:** Critic A's "vary one". A10 keeps MI-179's dead man's token (the suicide's pocket), and MI-180's dead guest's invitation is unchanged.
- **Fix:** record each as a condition on its gate, or give a reason.

**M-7. Seller and auction-hour leads do not fit the place-based engine.**
> E: gates/gate-11_information_rule.md L411: "a lead gives the in-game hour, true or false at its source's truth rate"
- D4 lets street sources name a seller as genuine, and lets a lead give a flash auction's hour, true or false at the source's rate.
- But A1's kinds, A2's rungs, A3's pools, hearings, agreement and echo are all about places.
- **Fix:** say what a false "genuine" lead names, how families and agreement work for sellers and hours, and where a false hour is drawn from.

**M-8. Small items.**
> E: sources/gdd/appendix_c_rough_concepts_v2_12.md L37: "Incidents pop up on your phone and you drive there"
> E: 02_findings_ledger.md L604: "O-4 and O-5 to Gate 11 (next touch)"
> E: gates/gate-11_information_rule.md L184: "must add it here through Gate 12's integration check, with its reason"
> E: 01_roadmap.md L119: "A cross-check of Gates 1 to 11 against each other"
> E: gates/gate-11_information_rule.md L323: "a mover then moves at once; a person skips that place for a week"
- **C.1's phone incidents.** D1's pages are "these and no others", and the incidents are not placed in them. Say that they arrive as messages naming a place in words, never as a pin.
- **Spotted watches.** B13's rule covers movers, persons and guarded caches, but not relocators.
- **XF-598.** O-4 (a courtesy note to the story thread on B3's radio slots) and O-5 (whether the Butcher Shop is itself a subject) were sent to Gate 11's next touch. Version 4 answers neither.
- **"Through Gate 12".** A10 and J have owning gates add fixed subjects "through Gate 12's integration check". But Gate 12 checks Gates 1 to 11, and the owning gates (22, 25, 36, 47 to 50) come later. Say which check takes their additions.
- **Full stops.** I's ED-193 and ED-216 rows, and ED-215 in the decisions log, lack a full stop before the amendment notes.

### Optional
- **O-1. Trust drift.** Trust goes up 1 for a lead that proves true and down 2 for one that proves false, so a contact's expected change per settled lead is 3t − 2. Sources at 70% or more drift up to their ceiling on their own, and 60% bar talk hovers near trust 1 to 2. Gate 92 may want to state that this is intended.
- **O-2. MI-125's race trophies.** E1 opens them in Era 1, but the idea's era line names only the lofts and birds for Era 1, and the stashes for Era 2. The trophies are grounded and pass the class rule; say so.
- **O-3. A courtesy note to the story thread.** MI-169's sluice and MI-191's ropeway are Era 1 world acts that change the story's free-roam world. A note like XQ-46's would close this.
- **O-4. The Ghost Yachts' "which nights".** A10 makes the fog nights a seeded choice. Say whether another save's fog calendar is wrong, as the Kraken's table is, and whether this save's calendar is public or must be heard.

### Earlier passed gates still stand
- **Gates 1 to 10 stand.** Gate 11 keeps what the earlier gates set:
  - Gate 2's P7, P13, field 19 and session 6 addendum;
  - Gate 4's units, stage incomes, J8, J10, F148, F059 and I14;
  - Gate 5's F item 5, T7, T10 and T15;
  - Gate 8's A2 and A6 (applied idea by idea in E2);
  - Gate 10's WPN.LEG rumour_chain field (C's XG-093 row).
- **The map's gates and directions hold:**
  - map Gate 1's "two or more" lairs is handled by XQ-47's working assumption;
  - map Gate 6's 9 to 11 km Pylon Line is used;
  - map Gate 9's ES-122 is followed for MI-157;
  - MD-09 is met by A5, A6 and ED-215.
- **There are two seams:**
  - Gate 9, through the legend clause (R-2). Otherwise, ED-218 fills Gate 9's silences without overriding it.
  - Gate 7, through the billboard man (M-3).
- **Earlier attempts' fixes:** sections L and L2 still stand, and attempt 3's R-1 and minors are met as L3 says (see the top of this report).

### What I read
- **Read in full:**
  - this brief;
  - the deliverable at the reviewed commit (661 lines);
  - findings_a1, findings_a2 and findings_a3;
  - tools/check_gates.py and its handoff exemption list.
- **The program's records:**
  - 00_program.md: section 2 (R-1 to R-10), section 3 (steps 1 to 8 and the agent counts), the XD table and the progress table;
  - 01_roadmap.md: the takeover and handoff notes, C0, and the Gate 11 and Gate 12 entries;
  - 03_audit_log.md: the rows for Gates 9 to 11;
  - 02_findings_ledger.md: XF-598 to XF-605 and XE-01 to XE-03;
  - 04_decisions_log.md: ED-132, ED-191 to ED-199 and ED-215 to ED-218;
  - working/conflict_register.md: searched only, for Gate 11, legends and raids.
- **Passed gates:**
  - Gate 1: the register and section E;
  - Gate 2: P7, P13, field 19 and the session 6 addendum;
  - Gate 4: C's stage tables, F059, F148, I14, J8 and J10;
  - Gate 5: F item 5;
  - Gate 7: C7;
  - Gate 8: A2, A4, A6 and B5;
  - Gate 9: A2, the content table, D4, and E1 and E2's raid rules;
  - Gate 10: the sold_where, web and WPN.LEG rumour_chain fields.
- **Sources:**
  - Appendix C v2.12: C.1, C.13 and C.14;
  - GDD v2.12: footer pages 10 and 13 (pdftotext);
  - DOC-04 revision 230: section 15, compared with the 9 December export (same content; formatting differs);
  - the map idea ledger: the session 6 vote records, and MI-009, 013, 014, 024, 025, 026, 027, 046, 121, 122, 125, 126, 127, 166, 179 and 180;
  - map Gate 1's C.14 row, map Gate 6's Pylon Line, map Gate 9's ES-122, and the map program's MD-09.
- **Not read:**
  - sandbox Gates 3 and 6, beyond what Gate 11 cites;
  - Appendix C's C.8, C.10 to C.12 and C.16 in full;
  - DOC-04 section 3's pools;
  - the conflict register in full;
  - the story plan Claude Doc (not opened; I used the 9 December export);
  - working/, beyond the DOC-04 extracts.

I wrote, edited and committed nothing.

Final verdict: REVISE.
- R-1 (medium): false-lead pools are not bounded by the gate's own free tells (MI-122's arrow, a boss's free tells, a chain clue's area), so a free tell sorts true leads from false; A6's count and K over-claim.
- R-2 (medium, narrow): A6 and ED-215 let another player's raid take and hold a legend, against passed Gate 9 (E2's take list; XG-093 "Solo; goods") and the gate's own ED-218, with no conflict entry.
- R-3 (process): step 8's research team (XD-08, XD-09) was not run after three failures in a row; version 4 was revised from version 3, there is no XE-04, and the checker's P3 rejects attempt 4.
- M-1: hearings are a presence signal; an asked source has no rule for when nothing of the kind is near.
- M-2: paid-informant corner cases: L309's "at most once a week" is false, the 65% holds only when the subject is present, and several P2s can be voted.
- M-3: B does not carry Gate 7's billboard man.
- M-4: A10 omits bosses that adopted ideas or map Gate 1 fix (MI-009, MI-013, MI-014, MI-026, MI-027).
- M-5: free-tell exceptions beyond the X are not listed (the numbers station, MI-180's menu card, the spiral).
- M-6: single critics' Fix lines for MI-166, MI-179 and MI-180 are not carried.
- M-7: seller and auction-hour leads have no pool, hearing or agreement rule.
- M-8: small items: C.1's phone incidents, spotted watches on relocators, XF-598's O-4 and O-5, "through Gate 12", and missing full stops.
