Reviewed commit: 286d728945a906ef1747df23f0151bb3b25077b7
Deliverable: gates/gate-11_information_rule.md
Critic: Claude Code general-purpose subagent, Opus 5.5, max effort, launched 2026-12-09T05:06Z
Started: 2026-12-09T05:06Z
Finished: 2026-12-09T05:26Z
Tool calls: 69
Verdict: REVISE

I checked version 3's fixes against attempt 2's "What a fix must show" lists:
- **a2 R-1 is met in letter.**
  - Every source has a hearing, and false leads stay inside it (L77).
  - Fixers sell P2 and P3 only, never say "none", and count a false sale as that day's lead (L286, L289).
  - The worked example is redone, and ED-192 and ED-216 are amended (decisions L228, L252).
  - The list asked that false places are "never repeated". That became an echo of 1 in 2 within a family, and the reason is given (L81).
  - **The fix opens a new hole.** False leads are now drawn away from the subject's own candidates, while A6 now assumes a guide lists those candidates. So where a lead points tells its truth again (R-1).
  - The per-subject P3 cap also turns a second sale into a presence check (M-1).
- **a2 R-2 is met.**
  - No free tell narrows a seeded choice below 4 (L130).
  - A robbed store moves to one of at least 3 districts, then to one of at least 4 sites there, and the arrow names only the district (L109).
  - The guide test assumes a full candidate list and limits the grammar claim to vessels (L132 to L138).
  - Henchmen watch only sites a lead names, at most 2 per subject (L303).
  - Field 19, XQ-23 and XQ-47 are updated.
  - One arithmetic slip remains (M-2).
- **Attempt 1's seven fixes (section L) still stand:**
  - R-1: MI-046 is in E1 and B17, skin routes keep to the line, and the Era 1 state is given.
  - R-2: A10 gives the rule and the table (gaps in M-7).
  - R-3: the cache clock.
  - R-4: chain links are seeded.
  - R-5: henchmen never give the spot, and paid leads are bought by kind and district, with a cap.
  - R-6: "Polaroid" no longer appears (zero hits).
  - R-7: MI-127's stock stays an Era 2 find.

### Criterion (1)
Met: yes
> E: 01_roadmap.md L114: "system in the register uses it. (2) The engine is anti-guide"
> E: gates/gate-11_information_rule.md L329: "system in the register writes its subjects and their tells at its own gate"
> E: gates/gate-11_information_rule.md L351: "Rule for every owning gate (spec template field 19, Gate 2)"
> E: gates/gate-01_sandbox_baseline.md L116: "Tutorial-proof roaming weapon skins"

I walked Gate 1's register, B1 to B4, and the B5 to B8 rows that C cites. Every system that keeps something off the map has a C row with its subject kind, sources, rules on this side and owning gate:
- roaming skins (XG-055), on MI-046's line;
- relocated stores (XG-085);
- world bosses (XG-086, XG-100, XG-106 and the boss rows XG-013, 015, 020, 030, 031, 032, 043 to 047), with Kuthulu summoned and Davey fixed;
- Strays (XG-083; C.11's "Wanderers");
- legends (XG-093);
- the Ghost Yachts (XG-012);
- hauntings and the Ghost Crushers;
- the saucer, the Floor 13 vault and the Alibi floor;
- teachers (XG-104, 108, 113), MI-066's masters and the Retired;
- exploration finds (XG-105), fishing runs (XG-111), radio (XG-087) and the web store (ED-132).

Field 19 binds every owning gate, and it now asks for candidates, free tells, sources, tells and clocks.

The place-only rows (XG-003, XG-014, XG-016 to 018, XG-029) belong to the map and the story. The Night Stalker (XG-059) spawns after the kings are beaten and is not hidden.

I found no missed system.

### Criterion (2)
Met: no
> E: 01_roadmap.md L114: "system in the register uses it. (2) The engine is anti-guide"
> E: gates/gate-11_information_rule.md L132: "Assume the worst case: the player has a guide that lists every subject"
> E: gates/gate-11_information_rule.md L77: "drawn by the seed from every such place there, not from the subject"
> E: gates/gate-11_information_rule.md L78: "where a lead points never tells whether it is true"
> E: gates/gate-11_information_rule.md L317: "so the line is the place to look, and the wall says where on it"
> E: gates/gate-11_information_rule.md L130: "However the free tells add up, they never narrow a seeded choice below"
> E: gates/gate-11_information_rule.md L109: "at least 4 candidate sites inside that district, never one of the store"

What holds:
- The seed sets contents, routes, sites, lairs, schedules, chain links and false places, inside what A10 keeps.
- Caches refill on the world clock.
- Words never give P4.
- The free-tell floor of 4 is stated, and the store rule gives 3 districts with 4 sites each.
- Henchmen are capped at 2 per subject.
- A6's arithmetic is right: with 4 equally likely candidates a search takes 2.5 visits on average and 4 at most, and a three-link chain 7.5 and 12. Another save's answer is right 1 time in 4.

What fails is R-1:
- A6 assumes a guide that lists every candidate.
- A3 draws false leads from every place of the kind in the hearing, "not from the subject's own candidates".
- So the guide becomes a lie detector: a lead naming a place off its subject's list is false, and one naming a place on it is almost surely true.
- For roaming skins and A10's bosses the subject's places are public lore, so no guide is needed at all. The GDD's "so online guides never work" fails for the truth layer.
- Smaller slips: M-2 (the store floor) and M-10 (MI-122's X).

### Criterion (3)
Met: no
> E: 01_roadmap.md L114: "(3) Each source has rules and numbers."
> E: gates/gate-11_information_rule.md L200: "Each source has rules and numbers."
> E: gates/gate-11_information_rule.md L87: "an ambush waits at the place it names"
> E: gates/gate-11_information_rule.md L289: "So buying is never a presence check"
> E: gates/gate-11_information_rule.md L290: "a fixer asked again for a subject already sold that week gives P2 at most"

What holds:
- B1 gives all eighteen sources a hearing, a family, a highest rung, a base truth and ceiling, a rate and a cost, and B2 to B18 add rules a designer can build.
- Trust starts at the base rate at 0, adds 5 points a level, and moves +1 on a lead that proves true and -2 on one that proves false.
- One hostile rule covers every hostile source, and "made right" is defined.
- Overheard talk is capped. Paid leads are bought by kind and district.
- Agreement confirms and does not climb. It is hard to farm: sources choose the subject, weighted to subjects with no lead, and the two sources where the player names the subject are 100% true.

What fails is the exploit test (R-1):
- The truth rates, trust, a stranger's 50% and a hostile source's set-ups never bite for a player who holds the candidate list or knows a subject's lore. That includes the fixers' 65%, which B12's worked example relies on.
- Smaller faults: a second paid sale is a presence check (M-1), agreement can match across days (M-8), and web vouches can be farmed (M-9).

**Hand-offs and XD-10 (judged separately from the criteria)**
> E: 01_roadmap.md L115: "The shadow web store is reached through the phone or laptop under the information rule"
> E: 04_decisions_log.md L168: "Physical stores stay needed"
> E: gates/gate-05_progression_framework.md L286: "shows only what Gate 11 allows: contacts, C.13"
> E: working/doc04_rev230/part1_sections_1_to_16.md L486: "Nobody who believes a man dead can call him or be called by him."
> E: gates/gate-08_era_line.md L119: "Gate 11 applies the class rule to each session 6 idea in its own text, idea by idea"
> E: gates/gate-02_pillars_and_template.md L81: "How each venue, teacher and reward is found"

- **XD-10 (ED-132): met.** D4 is rumour-grade:
  - each listing is genuine or not by the seller's record;
  - reputation is vouches, some of them bought, and bought vouches do not lower the scam rate;
  - scam bands, exit scams and stings;
  - the boards are true half the time;
  - auctions are heard only by rumour.
  
  ED-132's protections stand: base owners only, cash from a stash, no store rep or maker loyalty, and nothing a counter sells exclusively.
- **The phone: met.** It follows DOC-04 section 15: the phone the survivor has from M-C3-02, answering lines, and no calls with anyone who believes him dead. Gate 5 F item 5 is met: no rank, and the Ledger stays off the phone. So is C.13: the footprint map shows the shells and never where a store went.
- **Gate 5 T10 (Insight): met** (B16).
- **Gate 2: met.** P7 and P13 hold, field 19 is extended, and the session 6 addendum's 33 ideas and further gates match E2.
- **Gate 8 A2: met** (A9).
- **Gate 8 A6: met idea by idea.** All 33 E2 rows are there; MI-180 and MI-182 open on Day 1, and throwing MI-192's switches waits for Day 1.
- **Gate 1 section E: met.** E1 carries MI-046, MI-121, MI-122, MI-125, MI-126, MI-127, MI-147, MI-157 and MI-199 (MI-123 too). Gaps: M-5 and M-6.

### C0 (a)
Met: yes
> E: gates/gate-11_information_rule.md L468: "On Day 1 a player walks into a bar and hears, unprompted"
> E: gates/gate-11_information_rule.md L470: "Mastery is a network: three bartenders and a chop-shop foreman at trust 5"

Section F gives R-4 (a) to (h) with rules and numbers: minute one, hour ten, hour fifty, customization, stakes, money, links (J) and Era 1 (A9).

Hour fifty's line, "What separates them is judgement about truth, not a list" (L470), does not hold while R-1 stands. That is fixed under R-1, not here.

### C0 (b)
Met: yes
> E: gates/gate-11_information_rule.md L491: "The phone follows DOC-04 section 15 (who can call whom)"
> E: gates/gate-11_information_rule.md L177: "Facts the idea itself makes public lore (a wolf on the full moon, a lagoon gone down) may be spoken in any source"
> E: sources/map/gate-06_macro_geography.md L161: "the route measures about 9 to 11 km on this map, not 18"

- No contradiction with story canon, Rachel's rulings, the map's passed gates or adopted ideas that holds the gate:
  - MD-09 is applied everywhere;
  - the Pylon Line takes map Gate 6's 9 to 11 km;
  - MI-157's era follows map ES-122;
  - A10 keeps the fixed subjects.
- The open Fix-line gaps are small (M-5, M-6, M-7).
- No new conflict-register entry is needed.

### C0 (c)
Met: yes
> E: gates/gate-11_information_rule.md L173: "Nothing above the line has a lead in Era 1."
> E: gates/gate-08_era_line.md L119: "Gate 11 applies the class rule to each session 6 idea in its own text, idea by idea"

- In Era 1 the spoken sources play only the story's pools.
- Day 1 parts are named: the chalk spiral, the store arrow, the numbers station, MI-157's panels, the loft stashes and the contested rivals.
- Found photos and Chop Radio's wall show no subject above the line.

C's missing DOC-04 19.4 rows are still on the ledger (XF-598, for Gate 12).

### C0 (d)
Met: yes
> E: gates/gate-04_economy_model.md L139: "A01 35%, A02 20%, A04 25%, A05 20%"
> E: gates/gate-04_economy_model.md L157: "A13 30%, A12 20%, A15 20%, A16 20%, A03 10%"
> E: gates/gate-04_economy_model.md L535: "No more than 10% of the target"
> E: gates/gate-11_information_rule.md L258: "It costs the service, at Gate 4 F148"

I checked the numbers against Gate 4:
- A $25k P3 lead is 13% of S1 Hustler's $192.5k and 23% of S1 Mogul's $109k.
- Lo Pike's J8 caps use the lowest style at each stage: $109k, $850k, $4.05M, and S4 Hustler's $9.6M.
- Barbers sit inside F148's $25 to $500, and the throne is F059's.
- One in-game day is one hour of play (Gate 4 L27).

New prices are passed to Gate 92 (ED-212's rule).

### C0 (e)
Met: yes
> E: gates/gate-11_information_rule.md L493: "No real station, show, app or website is named."

- The new names are descriptive: Lead Book, call-in show, dockside band, scanner chatter, classifieds, boards, vouches, photo wall.
- "Chop Radio", Deacon Abernathy and Lo Pike are taken from the map ideas and C.2.
- "Instant photos" is used throughout. I found no real trademark.

### C0 (f)
Met: yes
> E: gates/gate-11_information_rule.md L494: "No subject, lead, set-up or rival involves a minor."

R-8 holds:
- no minors;
- no Troop 66 in any source or rival;
- nothing on a seal site, on Stein Island or in the Supermax, and no false lead points there;
- drifters and duellists are adults.

### C0 (g)
Met: yes
> E: gates/gate-02_pillars_and_template.md L393: "agreed fixes from the map ledger as conditions"
> E: gates/gate-11_information_rule.md L455: "Chain: the proof trail, with real steps"
> E: sources/map/map_idea_ledger.md L3094: "Fix: the trail is one line; give it real steps and places."
> E: sources/map/map_idea_ledger.md L2168: "an 1891 survey sheet (MI-123) cannot translate 1904 street numbers"

Every idea landed here is carried in E1 and E2. The declined session 6 ideas are recorded, and MI-188 is folded into MI-126 as its critics asked. The session 6 agreed fixes are met as conditions, except MI-197's: its "real steps" are marked met but are not written anywhere (M-5). MI-127's Fix line on MI-123's sheet is still open from the ledger (M-6). Both are small.

### C0 (h)
Met: yes
> E: gates/gate-11_information_rule.md L526: "XQ-46 waits on the story thread"

Proposals are marked as waiting and are not presented as decided:
- XQ-46 (story thread);
- XQ-47 and XQ-23 (map thread);
- MI-157's identity (map thread);
- MI-171's casing (Rachel).

### C0 (i)
Met: yes
> E: gates/gate-11_information_rule.md L29: "Gate 9 (multiplayer) is not passed."
> E: 03_audit_log.md L61: "PASS (0 required, 14 minor)"
> E: 00_program.md L149: "at attempt 6 (0 required, 14 minor to the ledger"

Gates 1 to 8 and 10 still stand (see below). Gate 9 passed on 9 December (version 6), and Gate 11 contradicts none of its rules. But the deliverable still calls Gate 9 unpassed and leaves it questions that Gate 9 did not set (M-4).

### C0 (j)
Met: n/a
> E: gates/gate-11_information_rule.md L566: "(j) no competition here"

The gate specifies no contest with an audience and a result. The card game aboard MI-179 and the auction are Gates 42 and 83.

### C0 (k)
Met: yes
> E: gates/gate-11_information_rule.md L495: "The engine holds no subject for the troop"

No scout appears in any source or rival crew, and the troop's arsenal is never a subject.

### C0 (l)
Met: yes
> E: gates/gate-11_information_rule.md L258: "so it is never a chore taken for the lead alone"

No source asks the player to repeat a task for its own sake:
- barbers also serve the Read (Gate 84);
- the climb, the birds and the tracks are play;
- paper maps and cork boards are the player's own work.

### Required corrections

**R-1 (large). Leads still give away their truth: a known candidate list, or a subject's public lore, sorts every false lead.** (criteria 2 and 3; opened by version 3's two fixes read together)

What the deliverable says:
> E: gates/gate-11_information_rule.md L77: "drawn by the seed from every such place there, not from the subject"
> E: gates/gate-11_information_rule.md L78: "where a lead points never tells whether it is true"
> E: gates/gate-11_information_rule.md L79: "false leads never list a subject"
> E: gates/gate-11_information_rule.md L132: "Assume the worst case: the player has a guide that lists every subject"
> E: gates/gate-11_information_rule.md L108: "each stop is a Tweaker camp under one of the line"
> E: gates/gate-11_information_rule.md L317: "so the line is the place to look, and the wall says where on it"
> E: gates/gate-11_information_rule.md L177: "Facts the idea itself makes public lore (a wolf on the full moon, a lagoon gone down) may be spoken in any source"
> E: gates/gate-11_information_rule.md L184: "It roosts in Old Downtown"
> E: gates/gate-11_information_rule.md L288: "a false one names another area or site of the right kind"
> E: 04_decisions_log.md L228: "so where a lead points never tells its truth"

- **A3 (ED-192 as amended):** a false lead names a place of the right kind inside its source's hearing, "drawn by the seed from every such place there, not from the subject's own candidates". Hence the claim that where a lead points "never tells whether it is true".
- **A6 (new in v3):** the guide test assumes a guide that lists every subject's candidates, because the map's places are the same in every save. Field 19 makes every owning gate publish those candidates.
- **Some candidate sets need no guide at all:**
  - Every roaming skin's stop is a Tweaker camp under a pylon or a carrier within 500 m of MI-046's line (A5), and B17 tells the player "the line is the place to look".
  - A10 lets any source speak a fixed subject's lore: the bat roosts in Old Downtown's belfries, the Blob leaves by the scrapyard's drains, and the Wolfman lies up in the private forest.

What follows:
- **A lead's place tells its truth.**
  - A true lead always names one of its subject's candidates (a district, area or site the subject can be at).
  - A false lead is drawn from every place of the kind in the hearing, so it almost never does.
  - With the list A6 assumes, a lead naming a place off its subject's list is false on sight, and one naming a place on it is almost surely true. This holds for store sites, boss lairs and legend links at every rung.
  - For skins and A10's bosses, the same sort needs only the lore: a skin lead off the Pylon Line, or a bat lead outside Old Downtown's belfries, is false.
- **This is the fault attempt 2's R-1 named, back in a new form:** geography sorts true from false, now through the candidate list instead of the hearing.
- **The truth rules never bite for a player with the list or the lore:**
  - the truth rates (60% to 80%), trust and the family rule;
  - a stranger's 50%;
  - a hostile source's set-ups: the ambush "at the place it names" is avoided on sight.
  
  A fixer's $25k P3 that lands on a candidate is as good as a sure P3, while B12's worked example assumes 65%. "What separates them is judgement about truth, not a list" (F) fails.
- **A3's "false leads never list a subject's candidates" protects nothing:** A6 already treats that list as public.
- **Why it holds the gate.** The false-lead pool is the engine's core rule, and each of these would build differently under a different rule:
  - Gates 22, 25, 36 and 47 to 50 write candidates and true and false lines under field 19;
  - the map thread places the candidates (XQ-23, XQ-47);
  - Gate 92 prices paid leads on their truth rates.

What a fix must show:
- A false lead's place is drawn from places the subject could be, as far as anything public tells:
  - for a subject with a candidate list, another of its own candidates (district, area or site) inside the source's hearing;
  - for roaming skins, a stop on the Pylon Line corridor or the harbour substation;
  - for A10 subjects, a place inside what the idea fixes (another belfry, drain or den).
  
  It is still never the true place, and two false leads from different families never name the same place.
- What a source does when its hearing holds too few of the subject's other candidates for that rule. For example, it gives no lead on that subject, or its hearing is widened for it. Either way, a lone candidate in the hearing never makes a lead sure.
- A3's claim that false leads never list candidates is withdrawn or squared with A6's premise. A6's guide test says, with its reason, that a guide's list does not sort leads.
- Field 19 asks each owning gate for its subjects' false-lead pools.
- B12's worked example is rechecked.
- ED-192 is amended and logged.

### Minor findings

**M-1. A second paid sale is still a presence check.**
> E: gates/gate-11_information_rule.md L289: "So buying is never a presence check"
> E: gates/gate-11_information_rule.md L290: "a fixer asked again for a subject already sold that week gives P2 at most"
> E: gates/gate-11_information_rule.md L162: "when the player has two or more on one subject"
> E: gates/gate-11_information_rule.md L295: "the rest are P2, or false, or about another skin"

- If one subject of the kind is in the named district, every later sale that week must pick it again. It comes back capped ("That one's been sold"), and the Lead Book groups it with the first lead.
- If none is, each sale names a different subject from elsewhere, at full P3, ungrouped.
- So two purchases ($30k to $50k) tell presence, and the worked example shows it.

A fix should make the empty case look the same: for example, one fixed elsewhere-subject per kind and district per week, capped and grouped like a real one. It should also correct L289 and K item 2.

**M-2. The relocated store's floor can drop to 3.**
> E: gates/gate-11_information_rule.md L109: "at least 4 candidate sites inside that district, never one of the store"
> E: gates/gate-11_information_rule.md L133: "so memory of where it reopened before does not help"

With exactly 4 sites per district (field 19, XQ-23), "never one of the store's last two sites" leaves 3 when the store goes back to a district it used before. The player remembers that site. The fix: 4 eligible sites after the exclusion, with field 19 and XQ-23 to match.

**M-3. Stale or wrong records inside the deliverable.**
> E: gates/gate-11_information_rule.md L162: "with the next rung under them"
> E: gates/gate-11_information_rule.md L503: "two agreeing leads from different families climb a rung up to P3"
> E: gates/gate-11_information_rule.md L523: "5 and 4 are working figures for the guide test only"
> E: gates/gate-11_information_rule.md L99: "where the source is a photograph (B4)"

- A8 still writes the next rung under agreeing leads, against A2's "does not climb".
- I's ED-191 row says leads climb a rung, though the log's ED-191 is amended.
- I's ED-193 row and the conflicts line keep a relocated store's working figure at 5, against XQ-23's 3 districts by 4 sites.
- A4 cites B4 for photographs; it should be B5.

**M-4. Gate 9 passed, but the deliverable says it has not.**
> E: gates/gate-11_information_rule.md L555: "Whether leads can be shared between players"
> E: gates/gate-11_information_rule.md L387: "the player vouches for sellers they buy from"
> E: gates/gate-09_multiplayer.md L49: "boss spawns and their clocks"

Gate 9 passed on 9 December. The deliverable still calls it unpassed (L29) and pending (J, C, D4). It leaves Gate 9 three questions that Gate 9 v6 does not set:
- whether leads can be shared between players;
- whose seed rules a hosted world (Gate 9 already puts boss spawns and their clocks in the host's world);
- whether other players' vouches count.

The fix: cite Gate 9 as passed, and name and log a new owner (for example Gate 12 or 89). That owner should also say what a visitor's Lead Book means in another player's seed.

**M-5. MI-197's agreed fix is marked met but not written.**
> E: gates/gate-11_information_rule.md L455: "Chain: the proof trail, with real steps"
> E: gates/gate-11_information_rule.md L187: "the ideas make the steps the content"
> E: sources/map/map_idea_ledger.md L3094: "Fix: the trail is one line; give it real steps and places."

MI-197 is carried at Gate 11 alone. E2 marks its agreed fix ("real steps") as met, and A10 says the ideas fix their steps. But all three critics found the proof trail is one line, and no gate writes its steps. The fix: name each piece of proof, who holds it and where, then either seed the sites under A6 or list it in A10 with a reason.

**M-6. MI-123's sheet still translates 1904 addresses.**
> E: gates/gate-11_information_rule.md L410: "the 1904 address is a P3 that MI-123"
> E: sources/map/map_idea_ledger.md L2168: "an 1891 survey sheet (MI-123) cannot translate 1904 street numbers"
> E: 02_findings_ledger.md L604: "1891 survey sheet against 1904 street numbers"

E1 still lets MI-123's sheet turn MI-127's 1904 addresses into doors (MI-123 and MI-127 rows), against MI-127's Fix line. XF-598 sent this to Gate 11's next touch, and v3 did not close it. The fix: MI-141's directory alone.

**M-7. A10's list misses subjects that an adopted idea fixes.**
> E: sources/map/map_idea_ledger.md L579: "the Maelstrom at the Trench lip opened on a tide table the harbourmaster prints"
> E: sources/gdd/appendix_c_rough_concepts_v2_12.md L642: "Movie Kraken (the Maelstrom)"
> E: sources/map/map_idea_ledger.md L2901: "runs at 2 a.m. on the first night of each in-game month"

- The Movie Kraken, in MI-024's printed-timetable Maelstrom, falls under C's generic 4-lair rule.
- MI-179's train runs at a fixed hour to a fixed halt, so its seeded timetable-scrap chain is guide-able by design.

A10's general rule governs both. Add them to the list with what the seed chooses, or say why they are guide-able.

**M-8. Agreement can match across days.**
> E: gates/gate-11_information_rule.md L70: "so agreement across families is proof"
> E: gates/gate-11_information_rule.md L93: "For trust it counts as true"

A stale lead counts as true, and A3 bars only two false leads from coinciding. So a later false lead from another family can name the subject's old place and "agree" with the stale lead. The fix: agreement counts only between leads given while the subject was at the same stop.

**M-9. Web vouches can be farmed.**
> E: gates/gate-11_information_rule.md L388: "0 to 1 vouch, 30% of orders are scams"

The player's own vouches lower a seller's scam rate for the player. A run of cheap orders turns a 30% seller into a 3% seller before a large order. The fix: the scam rate reads only other buyers' vouches.

**M-10. MI-122's chalk X is an unlisted exception to the free-tell floor.**
> E: gates/gate-11_information_rule.md L107: "chalk X is the one exception: it marks a filled cache"
> E: gates/gate-11_information_rule.md L130: "However the free tells add up, they never narrow a seeded choice below"

The X pins a filled cache for free, but A6's free-tell rule states no exception, and nothing says what share of filled caches carries an X. Record it in A10 with its share.

**M-11. Chop Radio's photos may single out the carrier.**
> E: gates/gate-11_information_rule.md L315: "Each photo shows a skin"
> E: gates/gate-11_information_rule.md L333: "3 to 6 days a stop; the carrier"

Each wall photo shows the skin's carrier. C makes the carrier the skin's P4, and B13 bars tells that single out the vehicle. Either say what a photo shows (the place and the kind of carrier, never the plate or the car itself), or record the wall as MI-046's exception.

### Optional
> E: gates/gate-11_information_rule.md L281: "Bait draws a boss in its range to the bait"
> E: sources/gdd/appendix_c_rough_concepts_v2_12.md L582: "It applies to the whole city."
> E: sources/map/gate-01_map_baseline.md L379: "the taxidermist at the back of the Poacher"
> E: gates/gate-11_information_rule.md L303: "The player sends a henchman to watch a P3 site"
> E: gates/gate-11_information_rule.md L263: "adds any photo to the Lead Book"
> E: sources/map/map_idea_ledger.md L3074: "Fix: give it a surface tell, such as Old Downtown"

- O-1. Define bait's "range". If it means the boss's lair range, bait bypasses the lair seed; a bait radius would not.
- O-2. C.13 applies to every business in the city, and A5 now forces every robbed one out of its district. Say how a store that a passed map gate places relocates under A10 (the Butcher Shop's taxidermist, map Gate 1 C.14 row), and whether a district can run out of shops.
- O-3. B13's "a site that a lead names" can be met by the player's own photo or a planted lead, so only the cap of 2 binds. Say so, or require a lead from a source.
- O-4. MI-195 is carried at Gate 11 alone. One of its critics asked for a surface tell, such as Old Downtown's steam vents, which could serve as the Hum's world tell.

### Earlier passed gates still stand
> E: gates/gate-10_item_database.md L354: "Once-per-world; rumour chains; curses; relocation"
> E: gates/gate-09_multiplayer.md L435: "but visitors together can move"
> E: sources/map/gate-06_macro_geography.md L161: "the route measures about 9 to 11 km on this map, not 18"

- **Gate 1:** the register is covered, and section E's Gate 11 landings are carried.
- **Gate 2:** P7 and P13 hold, field 19 is extended without change, and the session 6 addendum is matched.
- **Gate 3:** the names pass, and "instant photos" is used.
- **Gate 4:** the units, C's styles, F148, F059, J8 and J10 match.
- **Gate 5:** F item 5, T7, T10 and T15 hold, and MI-199 counts once.
- **Gate 6:** not touched.
- **Gate 7:** henchmen's wages and injuries, and the Retired found by habit, hold.
- **Gate 8:** A2, A6, B5, MI-181, MI-199 and XF-559 hold.
- **Gate 9 (passed 9 December):** nothing contradicts D4's store rule (one move per area per real week) or its world state. The record is out of date (M-4).
- **Gate 10:** WPN.LEG's rumour_chain stands.
- **Map passed gates:** Gate 6's measured line (OQ-126), Gate 9's ES-122, and Gate 1's C.14 lairs (XQ-47, as a proposal).

None is broken.

### What I read
**Read in full:**
- brief_a3.md and PATHS_IN_THIS_REPO.md;
- 00_program.md (sections 1 to 7 and the progress table);
- the roadmap's C0 and its Gate 10 to 12 entries;
- the deliverable, version 3, L1 to L622;
- findings_a2.md: the header, criteria (1) to (3) and the required corrections;
- findings_a1.md: the required corrections and their fix lists;
- the conflict register.

**Read in part:**
- **Gate 1:** register B1 to B8, section E's Gate 11 rows, the session 5 addendum and the session 6 pointer.
- **Gate 2:** P7, P13, field 19 and the session 6 addendum.
- **Gate 4:** section C's styles, F059, F148, J8, J10 and the units.
- **Gate 5:** F item 5 and the T10 row.
- **Gate 8:** A6 and its named rulings.
- **Gate 9:** the header, D4's store rule, the world-state table, and searches for rumour, seed, vouch and lead (none found).
- **Gate 10:** WPN.LEG rows.
- **Decisions log:** ED-132, ED-191 to ED-199, ED-212 and ED-215 to ED-217.
- **Findings ledger:** XF-596 to XF-609.
- **Audit log:** Gate 9 rows.
- **Appendix C v2.12:** C.1's intel network, C.11's Wanderers, C.13 in full, C.14's boss table and its no-markers line.
- **GDD v2.12** (pdftotext -layout to stdout): section 6's opening (the Butcher Shop, footer page 10), the Tutorial-Proof roaming skins row (page 13) and the Night Stalker lines.
- **DOC-04 rev 230, part 1:** section 15 in full, and section 3's lines on TX-07 to TX-11 and TX-16.
- **Map idea ledger:**
  - the session 5 and 6 vote records with their agreed fixes;
  - MI-024, MI-025, MI-046, MI-080, MI-121, MI-122, MI-125, MI-179 to MI-182, MI-195 and MI-197 in full;
  - the Era lines of all 33 session 6 ideas;
  - every critic's Fix line for the ideas landed here.
- **Map gates:** Gate 1's C.14 row, Gate 6's MI-046 row and OQ-126, Gate 9's ES-122, and MD-09.

**Not read:**
- the story plan Claude Doc and its exports (no finding rests on them);
- Gates 3, 6 and 7 in full;
- the sandbox idea ledger;
- the roster and the concept art;
- DOC-04 parts 2 and 3 beyond a search.

Everything came from the read-only checkout at the reviewed commit. I wrote, edited and committed nothing, and used no memory tools. Tool calls: 69 in all, counting both date calls and this hand-back.

Verdict: REVISE
R-1 Leads still give away their truth: false leads are drawn away from the subject's candidates while A6 assumes a guide lists them, and skins and A10 subjects have public places, so a list or the lore sorts true from false.
M-1 A second paid sale is a presence check: the P3 cap line and the Lead Book's grouping differ when a subject is present.
M-2 A store's last-two-sites exclusion can leave 3 candidates in a district of 4; memory helps.
M-3 Stale records: A8's next rung, I's ED-191 and ED-193 rows, the 5-site figure, and A4's B4 cross-reference.
M-4 Gate 9 passed but is cited as unpassed; lead sharing, hosted-world seeds and other players' vouches need a new owner.
M-5 MI-197's real-steps fix is marked met but no gate writes the steps.
M-6 MI-123's sheet still translates 1904 addresses against MI-127's Fix line (XF-598 O-6 still open).
M-7 A10 misses the Kraken's printed-timetable Maelstrom (MI-024) and MI-179's fixed train.
M-8 A stale lead and a later false lead can agree across families.
M-9 The player's own vouches farm a seller's scam rate down.
M-10 MI-122's X pins a cache and is not listed as an exception to A6's free-tell floor.
M-11 Chop Radio's wall photos may single out the carrier.
