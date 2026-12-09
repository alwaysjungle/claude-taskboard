Reviewed commit: dbd69ae059bbe31939cf32690ac43595c4ea9a35
Deliverable: gates/gate-11_information_rule.md
Critic: Claude Code general-purpose agent, Opus 5.5, max effort, launched 2026-12-09T06:45Z
Started: 2026-12-09T06:45Z
Finished: 2026-12-09T07:24Z
Tool calls: 100
Verdict: PASS

**Summary.** Version 5 meets the gate. The rebuild from XE-04's diagnosis holds: every output about a subject reads only its live set and an independent truth draw.

- **The wheel.** A false lead names each live place at the live set's own odds. I checked A6's arithmetic: a lead naming x is true at t for a player who holds every fixed fact and free tell. That gives 75% in attempt 4's case, and 3t/(2t + 1), about 85%, after two empty sites.
- **Earlier findings.** Attempt 4's R-1 and R-2 are met against their "What a fix must show" lists, and R-3 is done (XE-04). The fixes in sections L to L3 still stand.
- **Why nothing is Required (XD-06).** Nothing I found:
  - fails ED-220's fixed-fact test;
  - gives P4 in words;
  - lets money or crew skip the last step;
  - would change what a later gate builds.
- **Minor findings.** Eleven remain. The largest is M-1: one family's repeat is keyed to the subject's hidden stop. That makes a change in a family's lead a move notice. With agreement, it also makes a near-certain presence check that can be bought again and again.

### Criterion (1)
Met: yes
> E: 01_roadmap.md L113: "One rumour engine for everything the GDD keeps off the map"
> E: gates/gate-11_information_rule.md L377: "This gate writes the rules that hold for all."
> E: gates/gate-01_sandbox_baseline.md L116: "Tutorial-proof roaming weapon skins"
> E: gates/gate-11_information_rule.md L381: "Tutorial-proof roaming weapon skins | Mover"
> E: gates/gate-11_information_rule.md L399: "A spec that hides nothing writes"

I walked Gate 1's register (B1 to B4) for everything kept off the map. Each system is in C (L379 to L397) with a subject kind, its sources, rules on this side and an owning gate:
- roaming skins (XG-055, Gate 25, on MI-046's Pylon Line);
- relocated stores (XG-085, Gate 36);
- every world boss row (Gates 47 to 50), with Kuthulu summoned and no subject, and Davey fixed;
- Strays (XG-083, Gate 61) and legendary weapons (XG-093, Gate 22);
- the Ghost Yachts (XG-012);
- hauntings and the Ghost Crushers (XG-002, XG-054);
- the saucer (XG-010), the Floor 13 vault (XG-006) and the Alibi Hotels' hidden floor (XG-084);
- teachers found by habit (XG-104, XG-108, XG-113), MI-066's masters and the Retired;
- exploration finds (XG-105) and fishing runs (XG-111);
- radio (XG-087) and the shadow web store (ED-132).

Two more are ruled out explicitly:
- the Poacher's Butcher Shop (GDD footer page 10, "zero map markers") is a place, not a subject (A10);
- Troop 66's arsenal holds no subject (H).

Field 19 (Gate 2's hand-off) now asks only for the facts each live set is derived from: the candidate tree, the odds, each free tell's set, and at least 3 places at every spoken rung. Gate 12 reads it. I found no missing system.

Two small gaps, neither a missing system:
- Two of C's lists lag behind the rest of the gate (M-10).
- C carries DOC-04 19.4 rows only through the register ids. That was already logged for Gate 12 (XF-598).

### Criterion (2)
Met: yes
> E: gates/gate-11_information_rule.md L86: "No slice is more than half the wheel (below), so the opposite point never lands in the true place"
> E: gates/gate-11_information_rule.md L146: "and the wheel makes q(x) = p(x)"
> E: gates/gate-11_information_rule.md L143: "Each seeded choice still costs up to 4 site visits"
> E: gates/gate-11_information_rule.md L150: "After two empty sites of four, a fixer"
> E: gates/gate-11_information_rule.md L565: "an exploit holds the gate only if it fails the fixed-fact test, lets money or crew skip the last step, or cannot work as written"

- **The seed (A6).** It sets every open choice among at least 4 candidates (sites, lairs, links, vessels, schedules, codes) and reseeds on the clocks. No free tell narrows a choice below 4, except the gifts A10 lists with reasons. Another save's answer is right 1 time in 4 and saves nothing on average: 2.5 visits of 4, and 7.5 of 12 for a three-link chain.
- **The wheel, checked.**
  - The true place is drawn at the live set's odds, and a point is spread evenly over its slice. So the point is even over the whole wheel, and so is its opposite.
  - A false lead therefore names each place exactly at its weight (q = p). The half-slice cap keeps it off the true place.
  - So P(true given it names x) = t for the fully informed player, as A6 says.
  - The worked cases check out:
    - the uneven-areas case: no P2 when one area holds 4 of 6;
    - attempt 4's case: 75% wherever the lead points;
    - the own-search case: 3t/(2t + 1) = 84.8% at t = 65%.
  - Agreement's reweighting keeps the later of two agreeing leads true and moves only the odds of places no family has named, as declared.
- **What else reads only public facts.** Silences, "nothing like that", hearings, fixers' sales and the weekly cap read only the live set and the lead record (A11).
- **Crew and money.** Henchmen watch only a site a source named, at most 2 per subject, and report presence and a tell, never the spot. Words never give P4 (P7, A2, A7). B12's S3 and S4 example holds: money buys speed up to a sure P3, never the spot.
- **Verdict on the criterion.** ED-220's fixed-fact test holds, and the GDD's per-save seed is honoured. What remains is M-1 (the family repeat keyed to the subject's hidden stop), M-2 (the player's own leads count for agreement), M-4 and M-5. None of these fails the fixed-fact test or lets money or crew skip the last step, which ED-220 makes the bar for holding the gate. I sort them Minor.

### Criterion (3)
Met: yes
> E: gates/gate-11_information_rule.md L245: "Each source has rules and numbers."
> E: gates/gate-11_information_rule.md L278: "one subject per kind, district and in-game week, and one paid P3 on it"
> E: gates/gate-11_information_rule.md L351: "At most 2 henchmen watch for one subject at a time"
> E: gates/gate-11_information_rule.md L436: "0 to 1 vouch, 30% of orders are scams"
> E: gates/gate-11_information_rule.md L357: "once an in-game week, a true P2 lead on one subject the player has an open lead on"

- **Rules and numbers.** B1 gives each of the 16 sources a family, a hearing, its subjects, a highest rung, a base truth and ceiling, a rate and a cost. B2 to B18 give the rules. The following are concrete and tunable:
  - trust: 0 to 5, +5 points a level to a ceiling, +1 for a true lead, -2 for a false one;
  - hostility: 50%, 1 false lead in 5 a set-up, made right by repayment and a favour;
  - decay: the subjects' clocks, and stale leads that keep their trail;
  - the web store: vouch bands, exit scams and stings.

  Insight (Gate 5 T10) is B16.
- **Exploits checked.**
  - Agreement cannot be farmed inside a family (the repeat rule).
  - Paid leads cannot be voted.
  - The weekly cap and the 2-henchman limit hold.
  - Players' vouches cannot farm a seller's scam rate.
  - Henchmen and money do not trivialise the hunt.
- **Consistency gaps, all Minor:**
  - M-1: the repeat's key;
  - M-2: player-made leads in agreement;
  - M-3: Insight shares the Air family with radio;
  - M-4: "one rung finer" can pass a source's highest rung;
  - M-6: two-valued seller leads under rules written for places;
  - M-7: the billboard man;
  - M-8: the concierges.

  With those lines settled, a designer could build and tune every source as written.

### C0 (a)
Met: yes
> E: gates/gate-11_information_rule.md L516: "On Day 1 a player walks into a bar and hears, unprompted"
> E: gates/gate-11_information_rule.md L518: "What separates them is judgement about truth, not a list."

F covers every layer of R-4 for the engine as rules, controls, numbers or named items: minute one, hour ten, hour fifty, customization, stakes, money, links (J) and Era 1 (A9). O-1 asks for one line on when the first overheard lead comes.

### C0 (b)
Met: yes
> E: gates/gate-11_information_rule.md L539: "The phone follows DOC-04 section 15 (who can call whom)."
> E: gates/gate-11_information_rule.md L418: "The Ledger is not on the phone"
> E: gates/gate-11_information_rule.md L433: "ED-132 sets the store: Era 2, reached from the phone or a laptop at a base, for base owners only"
> E: gates/gate-07_player_in_era2.md L303: "in the last in-game day, on the avenues he can see"

- **The phone (task 4).** D1 follows:
  - DOC-04 section 15: the phone he had at the end of M-C3-02, and nobody who believes him dead calls or is called;
  - Gate 5's F item 5: the Ledger stays off the phone, with no rank or readout list (P13);
  - C.13: a shade per area for Crime Level, the boarded-shop symbol, updated when opened.

  No page shows a pin, a list of what is not yet found, or where a store went.
- **XD-10 (ED-132).** D4 matches ED-132: Era 2, phone or laptop at a base, base owners only, cash from a stash, delivery to a base. Listings, seller reputation (vouches, some bought) and scams are rumour-grade: boards true half the time, scam rates by vouch band, exit scams and stings. Prices go to Gate 92. Nothing contradicts ED-132.
- **Other canon.**
  - Rachel's "no one time events" (MD-09) holds through the cache clock, recurring events and reopening chains.
  - A10 keeps every adopted idea's fixed place and clock.
  - No subject or false lead touches a seal site or a fenced story place.
- **Wording-level items.** None needs a conflict entry once fixed:
  - Gate 7's billboard man loses "on the avenues he can see" and "in the last in-game day" (M-7).
  - A6 and ED-221 misread Gate 9 on legends (M-9).
  - The fix one map critic asked for on MI-165, to keep it off the story's ground, is not recorded (M-11).

### C0 (c)
Met: yes
> E: gates/gate-11_information_rule.md L185: "The sandbox writes no Era 1 rumour."
> E: gates/gate-11_information_rule.md L188: "Nothing above the line has a lead in Era 1."

- **Gate 8 A2 is A9.** In Era 1 the spoken sources play the story's pools. The engine's spoken sources start on Day 1.
- **Gate 8 A6 is applied idea by idea in E2:**
  - MI-180 and MI-182 open on Day 1 under tests 2 or 3;
  - throwing an MI-192 switch is Day 1;
  - MI-178 has no sandbox line.
- **E1 keeps three things out of Era 1:** MI-127's stock, MI-125's loft stashes and MI-126's numbers station.
- **Other Era 1 rules.**
  - No rival runs in Era 1.
  - Found photos show only grounded subjects.
  - The Pylon Line's wall is empty until Day 1.
  - XQ-46 covers world-clock events in Era 1 free roam.
- **Result.** Nothing above the line gets a lead in Era 1.

Two items are already known or minor:
- DOC-04 19.4 rows are carried through the register ids, as XF-598 logs for Gate 12.
- Two ideas' rivals have no Day 1 ruling (M-11).

### C0 (d)
Met: yes
> E: gates/gate-11_information_rule.md L334: "about $10k at S1 ($109k an hour), $85k at S2 ($850k), $400k at S3 ($4.05M) and $950k at S4 ($9.6M)"
> E: gates/gate-04_economy_model.md L139: "A01 35%, A02 20%, A04 25%, A05 20% | $192.5k"
> E: gates/gate-04_economy_model.md L535: "Turf tax, protection, tribute, Lo Pike"

Checked against Gate 4:
- A $25k P3 is 13.0% of S1's $192.5k hour and 22.9% of the lowest play style's $109k.
- Lo Pike at 10% of the lowest style's hour comes to $10.9k, $85k, $405k and $960k. The gate gives about $10k, $85k, $400k and $950k.
- Barbers' $40 to $400 sit inside F148's $25 to $500.
- J8's five costs are named correctly.
- One in-game day is one hour of play (ED-069).

Trust ceilings, A6's visit counts and its probabilities add up. New prices go to Gate 92 (R-10).

### C0 (e)
Met: yes
> E: gates/gate-11_information_rule.md L541: "No real station, show, app or website is named."

- The new names are descriptive: the Lead Book, the night call-in show, the dockside band, the photo wall, vouches.
- "Instant photos" still replaces the trademark (a1 R-6).
- Chop Radio is MI-046's own name.

I found no real trademark, model name or catchphrase.

### C0 (f)
Met: yes
> E: gates/gate-11_information_rule.md L542: "No subject, lead, set-up or rival involves a minor."
> E: gates/gate-11_information_rule.md L80: "A false lead never points to a story place, a seal site or anywhere R-8 bars."

R-8 holds:
- no minors;
- no Troop 66 scout in any source or rival;
- no subject or false lead on a seal site, Stein Island, the Supermax or a fenced story place;
- MI-197's killer and victims are fictional adults;
- MI-182's photo condition holds by era.

### C0 (g)
Met: yes
> E: gates/gate-11_information_rule.md L577: "E1 and E2 carry every idea Gate 1 section E and Gate 2"
> E: gates/gate-11_information_rule.md L476: "Event; uncovered wrecks and graves are caches; dry-lightning glass is a find"
> E: sources/map/map_idea_ledger.md L2764: "say whose graves, never the story"

- **What is carried.**
  - E1 carries MI-046 and Gate 1 section E's ideas (MI-121, MI-122, MI-123, MI-125, MI-126, MI-127, MI-147, MI-157, MI-199) with their conditions.
  - E2 carries all 33 adopted session 6 ideas.
  - The declined ideas are considered, and MI-188 is folded into MI-126 as its critics asked.
- **Fixes checked against the ledger's vote records.** All of these are met:
  - MI-161's eclipse-only cause;
  - MI-166's ghost town;
  - MI-168's shallow reach;
  - MI-172's changed year, count and disguise;
  - MI-174's panning rule;
  - MI-176's and MI-189's Peninsula Club;
  - MI-178's welder and bridge;
  - MI-179's and MI-180's tokens and deeds;
  - MI-182's photo condition;
  - MI-184's seeded MI-121 vessels;
  - MI-192's seal lamps;
  - MI-197's proof trail;
  - MI-199's sub and wreck.
- **Gaps (M-11).** Some single critics' fix lines are not recorded, and two ideas' rivals are not placed. I sort these Minor, as attempt 4 sorted the same class (its M-6).

### C0 (h)
Met: yes
> E: gates/gate-11_information_rule.md L578: "XQ-46 waits on the story thread; XQ-47 (lairs) waits on the map thread"

These are marked as waiting where they appear:
- XQ-46 (story thread);
- XQ-47 and XQ-23 (map thread);
- MI-157's identity (map thread);
- MI-171's casing use (Rachel).

Every call made in Rachel's place is an ED open to her veto.

### C0 (i)
Met: yes
> E: gates/gate-11_information_rule.md L34: "Nothing here contradicts Gate 9; where Gate 9 is silent on leads, J rules it (ED-218)."
> E: gates/gate-09_multiplayer.md L45: "Worn gear and the weapons in hand or holstered, with their wear"

- **Passed gates.** Every gate cited (1 to 10) has passed; Gate 9 is at version 6, and Gates 9 and 10 passed on 9 December.
- **Sources.** Those cited are current: Appendix C v2.12, GDD v2.12, DOC-04 revision 230 and the map ledger.
- **Gate 9's silences.** ED-218 rules them in line with Gate 9 A2: boss spawns and their clocks are the world's state.
- **Result.** Nothing here changes a passed gate. One sentence misreads Gate 9 (M-9).

### C0 (j)
Met: n/a
> E: 01_roadmap.md L42: "A competition is any contest with an audience and a result"
> E: gates/gate-11_information_rule.md L618: "(j) no competition here"

Nothing here is a contest with an audience and a result:
- contested hunts are races against NPC crews, with no audience;
- flash auctions are a market.

No reference Rachel named applies to the engine.

### C0 (k)
Met: yes
> E: gates/gate-11_information_rule.md L542: "No Troop 66 scout appears in any source or rival crew (XQ-11)."
> E: gates/gate-11_information_rule.md L157: "never Troop 66 (XQ-11)"

Troop 66 is in no source or rival crew, and its arsenal (XG-036) is no subject, following XQ-11.

### C0 (l)
Met: yes
> E: gates/gate-11_information_rule.md L305: "so it is never a chore taken for the lead alone"
> E: gates/gate-11_information_rule.md L288: "one lead every 10 minutes of real time spent inside"

No source asks for busywork:
- barber visits also groom for the Read;
- emptied caches refill elsewhere rather than asking for a re-run;
- the paper map is optional;
- leads pay in finds (C.8).

O-1 asks that the first overheard lead come on entering, so sitting in a bar is never a wait for its own sake.

### Required corrections
None.

I applied XD-06 strictly and found nothing that would make a later gate build something different. Attempt 4's R-1 and R-2 are met against their lists (see the section on earlier gates below). Nothing new reaches ED-220's bar for holding the gate.

### Minor findings

**M-1. One family's repeat is keyed to the subject's hidden stop, so it tells when a subject moves and, with agreement, can tell presence.** (A2, A3, A11, B12)
> E: gates/gate-11_information_rule.md L75: "every later lead from one family on one subject at one stop repeats the family"
> E: gates/gate-11_information_rule.md L103: "A lead on a mover or relocator goes stale when its subject moves. Nothing marks it stale."
> E: gates/gate-11_information_rule.md L166: "a notification that a subject has moved"
> E: gates/gate-11_information_rule.md L337: "Every paid lead on one subject at one stop is one family and repeats the first (A2)"

- **The move notice.** A family's lead stays the same while the subject stays at its stop, and is drawn again when it moves. A $5k paid P2 on the week's subject (one subject per kind, district and week) therefore changes exactly when the subject moves. That is the move notice A7 bars, and the staleness A3 says nothing marks.
- **The presence check.** With agreement, the repeat becomes a presence check:
  1. Two families agree on place x, and the player leaves those leads open.
  2. At every other stop, the first family can no longer name x. A true lead names that stop's place, and the open lead bars a false one (L90).
  3. At x's stop, the family repeats x.
  4. So a repeated paid sale names x when, and nearly only when, the subject is at x now. It fails only where that family's lead at another stop was drawn before the agreement.

  That is close to the repeatable sale ED-220 bars.
- **Why Minor.** It fails no fixed-fact test and never gives the spot, which is ED-220's bar.
- **Fix.** One line in A2: key the repeat to something public. For example, the family's first lead stands until the Lead Book settles it or the in-game week turns, whatever the subject does. Then update A11's truth row (L232).

**M-2. The player's own leads count for agreement and the family repeat.** (A3, B5, E1 MI-125)
> E: gates/gate-11_information_rule.md L90: "A false lead never names a place that an open lead on the same subject from another family names, stale leads included"
> E: gates/gate-11_information_rule.md L456: "the player writes a false lead on one subject naming a wrong place"
> E: gates/gate-11_information_rule.md L351: "a lead the player planted, or a photo from the player"

- **The problem.** A planted lead names a place the player chooses, and the Lead Book keeps it. Its family is not stated, and nothing excludes it from A3's exclusion. If it counts as an open lead:
  - it bars every other family's false leads from that place;
  - so a later source lead naming the planted place is certainly true;
  - leads naming other places fall below their rate.

  The player gets agreement they can make at will. The player's own camera leads (B5) raise the same question.
- **Already half fixed.** B13 already excludes both kinds of lead for henchmen (a3 O-3).
- **A second gap.** The text does not say what happens when a player plants the "wrong place" and it is in fact the true place. If a build refuses that plant, planting becomes a presence test.
- **Fix.** Only leads a B1 source gives count for agreement and the repeat. A plant is accepted whatever place it names.

**M-3. Insight and the radio share the Air family, so the repeat rule and Insight's "true P2" collide.** (B1, B16, A2)
> E: gates/gate-11_information_rule.md L269: "Air | Car radios, base radios, a crank radio"
> E: gates/gate-11_information_rule.md L282: "One subject the player has an open lead on | P2 | 100%"

- If the scanner's P2 on a subject came first at a stop and was false, A2 makes Insight repeat it. That goes against B16 and A11 ("a true P2").
- If Insight came first, every later Air lead at that stop is 100% true.
- **Fix.** Make Insight (and any 100% source) its own family, or put it outside the repeat.

**M-4. "One rung finer" can pass a source's highest rung, and A6's worked case relies on it.** (A3, B1, A11)
> E: gates/gate-11_information_rule.md L87: "Otherwise it speaks one rung finer where that rung qualifies, or not of that subject at all."
> E: gates/gate-11_information_rule.md L147: "A bartender at 75% gives a P3"
> E: gates/gate-11_information_rule.md L268: "Overheard P1; asked P2 (P3 from a bartender at trust 4+)"

- A bartender at 75% is at trust 3, and B1 caps that at P2.
- As written, a P1-only source (overheard talk, the night call-in show) would give free P3s on the Wolfman's dens and on moved stores.
- A11 (L235) names both the highest rung and A3's rule without saying which wins.
- **Fix.** Allow one rung finer only up to the source's highest rung, otherwise silence. Rework the example as a bartender at trust 4 (80%).

**M-5. Whether a gift cuts the live set is not said.** (A3, A6, A10, B17)
> E: gates/gate-11_information_rule.md L140: "adopted ideas give by design are the exceptions"
> E: gates/gate-11_information_rule.md L363: "it is true when pinned and stale once the skin moves"

- A3 cuts the live set by every free tell standing in the world, and A6 calls the gifts free tells.
- Suppose a pinned wall photo cut a skin's live set below 3 places. Sources would go quiet on that skin until the photo goes stale. The photo goes stale when the skin really moves, so the silence would tell the move.
- **Fix.** Add one line: gifts are declared channels and never cut the live set, or cut it only by what stays public.

**M-6. Two-valued seller leads run under rules written for places.** (D4)
> E: gates/gate-11_information_rule.md L438: "and a false one says the opposite; families, trust, agreement and the family"

- **Agreement silences.** A seller lead has only two values. Under agreement "as for places", once any family has judged a seller, A3's pre-draw check leaves fewer than 3 values. Every other family then speaks of another subject, so a seller can never get a second family's word.
- **A6's claim.** A seller lead's truth moves with the public vouch band, so A6's claim (true at its source's rate) does not hold for it. ED-220 allows this as this save's own evidence, but A6 and K state the claim without the exception.
- **Fix.** Say which of A3's rules apply to two-valued leads (for example, each family's verdict drawn on its own, with no exclusion), and qualify the claim.

**M-7. The billboard man keeps Gate 7's terms only in part.** (B12; Gate 7 C7)
> E: gates/gate-11_information_rule.md L338: "He is the one paid source where the player names a subject, and only a person or a vehicle"
> E: gates/gate-07_player_in_era2.md L303: "in the last in-game day, on the avenues he can see"

- **Terms dropped.** B1 gives him no hearing, so Gate 7's "on the avenues he can see" and "in the last in-game day" are lost.
- **Cases not covered.** The text does not say what he answers for:
  - a named person or vehicle that is not a subject;
  - a vehicle that carries a skin. That vehicle is a stop, not a subject, so its weekly cap and "That one's been sold" would belong to the skin.
- **The risk.** One way of building this (answering only for subjects or carriers) would let $10k questions tell which car at a site holds the skin. That would be money skipping the last step, though it is not what the text says.
- **Fix.**
  - His hearing is his avenues: subjects whose live set reaches them.
  - He takes only subjects named from the Lead Book.
  - Any named vehicle is answered the same way, so the answer never tells what it carries.

**M-8. The concierges' "never to a hotel's neutral ground" does not fit the live set.** (B12; C XG-084)
> E: gates/gate-11_information_rule.md L340: "and their leads never go to a hotel"
> E: gates/gate-11_information_rule.md L390: "entry is by rank, never by lead"

- The concierges are the only source for the Alibi Hotels' hidden floor, which is on hotel ground.
- Under version 5, one of two things breaks:
  - a true lead cannot name the true place, so silence depends on it;
  - or false leads avoid hotel ground, so leads naming it are true.
- **Fix.** Say what the line means in live-set terms, or drop it.

**M-9. Legends: one rule worded three ways, and Gate 9 misread.** (A6, C, J, ED-215, ED-221)
> E: gates/gate-11_information_rule.md L385: "the chain live whenever the legend is not in the player"
> E: gates/gate-11_information_rule.md L591: "the chain live while nobody in that world holds it"
> E: gates/gate-11_information_rule.md L155: "and a legend never leaves its world"
> E: gates/gate-09_multiplayer.md L47: "Henchmen, crew, followers, legends (Gate 7 C)"

- **Three wordings of one rule.**
  - C's XG-093 row and ED-215's row say the chain is live whenever the legend is not in the player's hands.
  - A6 and J say it is live while nobody in that world holds it.
  - A6 then has the last link point to the rival's headquarters while the rival holds it.
- **Gate 9 misread.**
  - A6 and ED-221 cite "a legend never leaves its world" as passed Gate 9's rule.
  - Gate 9's world-saved "legends" are Gate 7 C's people. Its captive "never leaves the owner's world" (Gate 9 L507).
  - Gate 9 A2 saves "the weapons in hand or holstered" with the character, and the character travels into any world (L45).
  - So whether a held legendary weapon travels on a visit, and whether it then counts as held in the host's world, is unaddressed.
- **Fix.**
  - Use one wording everywhere: the chain is live unless the player holds the legend, and it points to the rival's headquarters while the rival does.
  - Replace the Gate 9 gloss.
  - Name the visit case for Gate 22, bound by Gate 9 A2 and Gate 10's once-per-world rarity.
- **Why Minor.** ED-221 already gives Gate 22 legends' sale, loss and relocation under Gate 9's terms. This gate's own rules stand: only NPCs take a legend, and raids take no weapon.

**M-10. Stale lists and terms.** (C, J, B3, I)
> E: gates/gate-11_information_rule.md L599: "the Wolfman and the Blob at 48"
> E: gates/gate-11_information_rule.md L209: "The albino croc in the flood tubes (MI-014)"
> E: gates/gate-11_information_rule.md L381: "chop-shop chatter, Loyal workers, instant photos, dockside band (jaws)"
> E: gates/gate-11_information_rule.md L344: "if a Street source (a bartender) and the Trade family (a chop-shop foreman) name the same site, it is true"
> E: gates/gate-11_information_rule.md L299: "the arrow leaves its district a pool of one (A3)"

- **Boss lists.** C's boss row (L383) and J's row for Gates 47 to 50 list only the Wolfman, the Blob, the bat, the fog bank and Davey as fixed. A10 now also fixes the grounds of the albino croc, the anaconda, the Trophy-Hunter and the Megalodon.
- **Skin sources.** C's XG-055 sources leave out the bar talk and fixers that B1 and B12's worked example use for skins.
- **Old term.** B3 still says "a pool of one", version 4's term.
- **XQ-23.** Its line (L574) asks only for district and site counts, not the spread of sites across areas that P2s need (A3). ED-221 gives that spread to field 19.
- **Fix.** Update the rows.

**M-11. Ideas: some critics' fix lines are not recorded, and two ideas' rivals are not placed.** (E2; C0 g)
> E: sources/map/map_idea_ledger.md L2764: "say whose graves, never the story"
> E: sources/map/map_idea_ledger.md L2724: "the base plate is Era 2"
> E: sources/map/map_idea_ledger.md L2866: "each car needs a roster v3 entry, with the sandbox"
> E: sources/map/map_idea_ledger.md L3062: "favours work in free roam only, never on a story mission, Clean Bay or Curfew Night, and own no story character"
> E: sources/map/map_idea_ledger.md L2728: "Collectors and the federal recovery truck race you to the capsule"
> E: sources/map/map_idea_ledger.md L2846: "with a preparator who charges and a rival crew"

- **Fix lines E2 does not record:**
  - MI-165, Critic C: say whose graves, never the story's Cártel del Eclipse. E2's conditions read "—".
  - MI-161, Critic C: the framed plate for a base is Era 2. E2 does not mention it, though Gate 8's test 2 gives the same result.
  - MI-175, Critic C: a roster v3 entry for each car.
  - MI-163, Critic A: the dawn line must clear the towers. This one is for the map's gates.
  - Part of MI-194's Critic A fix: free roam only, never on Clean Bay or Curfew Night, owning no story character. E2 keeps only "never changes a story mission".
- **Rivals not placed:** MI-162's race (collectors and the federal recovery truck) and MI-173's rival crew.
  - Neither is in A6's contested list (L157), and neither has a Day 1 ruling.
  - A9 already keeps any rival out of Era 1.
- **Fix.**
  - Add the conditions, or a recorded reason such as "map's".
  - List both ideas as contested from Day 1, or say the race is flavour only.

### Optional
- **O-1.** B2 should say the first overheard lead comes on entering and the 10 real minutes is the gap after it. Then F's minute one holds and a bar is never a wait (C0 l).
> E: gates/gate-11_information_rule.md L288: "one lead every 10 minutes of real time spent inside"
- **O-2.** Trust can be bought. After a paid P3 proves true, later P2s from other fixers that week repeat it. Each then proves true at one visit, which is +1 trust for $5k each. Gate 92 may want repeats not to count toward trust.
> E: gates/gate-11_information_rule.md L99: "Trust rises by 1 each time a lead from that contact"
- **O-3.** The Butcher Shop: false word about a place a guide can give only misleads players without a guide. Consider making word of it always true.
> E: gates/gate-11_information_rule.md L210: "bar talk and contacts name it as a place, true at their rates"
- **O-4.** Sea carriers: say a marlin's or the Megalodon's stop is the reach by the harbour substation, and its leads name that reach. Then no true lead names open sea outside the corridor.
> E: gates/gate-11_information_rule.md L118: "the sea carriers take a skin on at the line"
- **O-5.** The rival's planted lead: say it is one of the wheel's false leads, heard through a named family.
> E: gates/gate-11_information_rule.md L157: "it plants one false lead on its own trail"
- **O-6.** When the ledger is updated at pass, widen XF-599's hand-off. It should cover A10's new rows (bosses' grounds, the Maelstrom, MI-179, the gifts) and additions through each phase's integration gate.
> E: 02_findings_ledger.md L605: "any new fixed subject is added through Gate 12"

### Earlier passed gates still stand
- **Passed gates.** This gate applies the following and changes none of them:
  - Gate 1: the register and section E;
  - Gate 2: P7, P13, field 19 and the session 6 addendum;
  - Gate 4: the units, stage incomes, F059, F148 and J8;
  - Gate 5: F item 5, T7, T10 and T15;
  - Gate 7: the people, and the billboard man (M-7);
  - Gate 8: A2 and A6;
  - Gate 9 (version 6): A2, raids, visits and capture (M-9);
  - Gate 10: rarity and `rumour_chain`.

  No passed gate is reopened, and no conflict entry is needed.
- **Attempt 4's R-1 (section L4), against its list.** Met:
  - The live set is cut by every free tell: a moved store to its arrow's district, a boss to the district its tells point to, a link to its clue's area, and any free tell field 19 lists.
  - The rung rule runs on the live set: no P1 on a moved store, a P2 only with at least 3 areas, and the classifieds are not a place lead.
  - Field 19 must give at least 3 places, with none over half the weight, at each spoken rung.
  - A6's count is restated for a player holding every free tell, and K item 2 matches.
  - ED-219 amends ED-192, ED-193 and ED-216.

  Only the boss-row and XQ-23 wording lag (M-10).
- **Attempt 4's R-2, against its list.** Met: NPCs only (A6), ED-221 amends ED-215, and J's rows for Gates 9 and 22 match. The leftover wording is M-9.
- **Attempt 4's R-3.** Done: XE-04 was run and logged in the findings ledger and the audit log.
- **Sections L to L3.** The earlier fixes still stand where version 5 kept them:
  - a1: B17, A10's rule, the cache clock, seeded links and the visit count, the henchmen and paid-lead limits, instant photos, MI-127's stock in Era 2;
  - a2: the free-tell floor of 4, the district-then-site move, henchmen tied to a source's lead;
  - a3: a guide's list adds nothing to the live set.

  Version 5 replaces version 4's pools, widening and decoys rather than undoing those fixes.

### What I read
Everything was read at the reviewed commit, read-only.

**Read:**
- the brief;
- the program's sections 2, 3, 6 and 7;
- the roadmap's C0, Gate 11 and Gate 22 entries;
- the deliverable, in full;
- findings_a1.md to findings_a4.md;
- the research folder: _context.md, diagnosis.md, report_criteria.md, report_pattern.md and report_outside.md;
- the decisions log: ED-132, ED-191 to ED-199, ED-215 to ED-221;
- the findings ledger's Gate 11 rows and XE-04;
- the audit log's Gate 11 rows;
- the conflict register;
- tools/check_gates.py and PATHS_IN_THIS_REPO.md;
- Gate 1: register B1 to B8, section E;
- Gate 2: P7, P13, field 19, the session 6 addendum;
- Gate 4: C tables, F059, F148, J8;
- Gate 5: F item 5, T7, T10, T15;
- Gate 7: C7 and the billboard man;
- Gate 8: A2 to A6 and the session 6 row;
- Gate 9: A2, raids, visits, capture;
- Gate 10: rarity, WPN.LEG, the Gate 11 link;
- Appendix C v2.12: C.11, C.13, the no-markers line, the neutral-ground lines;
- GDD v2.12 footer pages 10 and 13, via pdftotext into a scratch file under /tmp, outside the repository;
- DOC-04 revision 230, section 15;
- the map idea ledger: the vote records, MI-024, MI-025, MI-046, MI-121 to MI-127, and the critics' votes for MI-161 to MI-200.

**Not read:**
- the research briefs and report_ideaman.md;
- DOC-04 section 3's pools;
- Appendix C's C.1, C.8, C.10, C.12, C.14 and C.16 in full;
- Gates 3 and 6;
- the map program's own gates and its 00_program.md (MD-09 taken as quoted);
- the story plan.

I wrote, edited and committed nothing in the repository, and used no memory tools or Claude Docs. The tool-call count includes this final hand-off.

Final verdict: PASS (0 required, 11 minor)
Required: none
M-1: one family's repeat is keyed to the subject's hidden stop: a move notice, and with agreement a near-certain presence check that can be bought again and again.
M-2: planted and own-camera leads count for agreement and the repeat, so a plant works as a probe; a plant naming the true place is unruled.
M-3: Insight shares the Air family with radio, so the repeat rule and Insight's true P2 collide.
M-4: "one rung finer" can pass a source's highest rung; A6's 75% bartender relies on it.
M-5: whether gifts cut the live set is unsaid; if the wall's photo does, silence tells a skin's move.
M-6: two-valued seller leads under place rules: agreement silences every second family, and A6's claim needs the exception.
M-7: the billboard man lacks Gate 7's avenues and last-day terms, and a rule for non-subjects and carriers.
M-8: the concierges' hotel-ground line conflicts with the live set and with XG-084's hidden floor.
M-9: legends' liveness is worded three ways; "a legend never leaves its world" misreads Gate 9; the visit case is not named for Gate 22.
M-10: stale lists and terms in C, J, B3 and XQ-23.
M-11: critics' fix lines for MI-161, MI-163, MI-165, MI-175 and MI-194 not recorded; MI-162's and MI-173's rivals not placed.
