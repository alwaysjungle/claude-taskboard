Reviewed commit: 4ea5a5cc89f4346dff240280e7e6e96e18e7b0e6
Deliverable: gates/gate-09_multiplayer.md
Critic: general-purpose subagent, Opus 5.5, max effort, launched 2026-12-09T03:21Z
Started: 2026-12-09T03:21Z
Finished: 2026-12-09T03:53Z
Tool calls: 96
Verdict: REVISE

### Criterion (1)
Met: yes
> E: 01_roadmap.md L98: "(1) Every activity in the register says whether it is solo, co-op, competitive or invadable, and how."
> E: gates/gate-09_multiplayer.md L187: "Every row of Gate 1's register (XG-001 to XG-146) with its mode"
> E: gates/gate-02_pillars_and_template.md L83: "Solo, co-op, competitive or invadable, and how."
B1 defines the modes from Gate 2's field 21. I compared B2 with Gate 1 section B using a script: all 146 XG rows are there, with no extra rows and matching subjects. Every row has a mode (solo, co-op, competitive, invadable or raidable) or is a Rule or World row, and every row has a "how". I checked by eye that each mode fits its row. For example, XG-129 (Stein Island) is a Rule row binding every mode, and XG-090 is world-bound under A2. No row is missing a mode or has the wrong one.

### Criterion (2)
Met: yes
> E: sources/gdd/appendix_c_rough_concepts_v2_12.md L697: "Whether gang base raids need an open turf war or feud, or can come at random from Captain rank"
> E: sources/gdd/appendix_c_rough_concepts_v2_12.md L698: "Whether offline bases should face any PvP at all (assumed: no, only contracted NPC hitmen)."
> E: gates/gate-09_multiplayer.md L133: "While a player is offline, their bases are attacked only by NPC gangs (C.3)"
> E: gates/gate-09_multiplayer.md L467: "C.16's assumption is kept: a turf raid needs no open war or feud, and targets only players who are online"
C.16 has three open items that bear on raids and offline PvP, and all three are answered and on Rachel's veto list (L698):
- Offline PvP: none. Offline bases face only NPC gangs and contracted NPC hitmen (A4, ED-164).
- Raids: no war or feud is needed. A raider needs Captain rank, and the target must be online in their own world (E1, ED-169).
- Joinability: handled under criterion (4).

### Criterion (3)
Met: no
> E: 01_roadmap.md L98: "(3) Anti-griefing rules (rank bands, C.4) are numbers."
> E: 04_decisions_log.md L238: "everything a world gains because of a visit passes one receiving-side cap keyed to the effective stage"
> E: gates/gate-09_multiplayer.md L433: "The store's cash is not a catalogue row: whatever a visitor takes from it drops in the host's world when the visit ends (A3)"
> E: gates/gate-09_multiplayer.md L758: "the tier and the owner's memory fall on the alt, never the host; the take pays nothing (no entry)"
The rules are numbers, and they mostly work together: D3's one-way gap on effective rank, E1's tests and bully cut, E3's limits, F3's loss caps, F4's band, F5's halving per repeat, F6's endings, and A3's two meters keyed to Gate 4 C's effective stage. I ran the five attacks over X1 to X19, W1 and K's table, in money and in progression.
- An alternate account: linked accounts and friends make a pair, and every entry except X1 is void between a pair (L80). An unlinked alt passes both meters. This holds for entries. It fails for the store take, which is not an entry, so the pair rule never reaches it (R-1).
- A staged trigger, then quit: a quit counts as killed, and visit rewards need a contested outcome (L78; L121 to L126). Holds.
- Absence or reload: the save is rolling (A8). Exposure runs on online hours and protection on real time (A5). The Return Address runs on 72 hours of the answerer's own online time (L520), so it cannot be run out while its owner plays elsewhere. Holds.
- Host and visitor swapped: host-side and visitor-side rows are of one kind (X9, X11 with X16). This fails for the stores: the visitor commits the robbery and the host collects the cash (R-1).
- Buying a right off: nothing one side pays burns the other side's token (L559), and only the holder ends a Grudge (F6). Holds.

The rest of the challenger's hold list:
- J8 is quoted exactly, and every cap reads Gate 4 C (see C0 d).
- The holder times the strike, and no one can cancel it unilaterally.
- Invaders cannot ratchet the Crime Level (L427: one invader step per area). M-5 notes one open point.

The fault is ED-202's invariant: the visitor-store rule lets the host gain because of a visit, outside the closed list and the receiving-side cap (R-1).
> E: gates/gate-09_multiplayer.md L80: "Between a pair, every entry except X1 is"
> E: gates/gate-09_multiplayer.md L520: "starting when the round's result has been applied in both worlds (A5, A8)"
> E: gates/gate-09_multiplayer.md L559: "Nothing one side pays can burn a token the other side holds."

Attempt 4's required fixes:
- a4 R-1 (visitors hardening the host's stores): fixed as asked. Visitors can move at most one store per area per real week, then stores lock down. The tier, the owner's memory and I2 fall on the visitor. ED-210 and XF-581 are logged, the narrowing is listed under ED-204 (L705), and K has a row for it (L758). The fix's "No entry" bullet opened R-1.
> E: reviews/gate-09/findings_a4.md L50: "invaders can harden the host's city for good through C.13's store relocation and permanent security tiers"
> E: gates/gate-09_multiplayer.md L705: "any further store a visitor robs there that week locks down instead (D4; ED-210)"
- a4 R-2 (the harvest metered after the cut): fixed. Both meters are checked and reserved before the cut: outbound at the part's Gate 4 new price, inbound at Mister Spare's price. With no room, there is no cut. Pay comes when the hold ends, and a take-back returns both rooms. A3 meters every entry at the moment of taking. ED-211 is logged and K has a line for it (L757).
> E: reviews/gate-09/findings_a4.md L51: "a chrome harvest takes the part off the body before either meter is checked"
> E: gates/gate-09_multiplayer.md L569: "If either has no room for the part, the cutter will not bite: the part stays on the body"

### Criterion (4)
Met: yes
> E: 01_roadmap.md L98: "(4) Whether the Men In Suits or the sci-fi factions are joinable (XQ-16) is answered or carried."
> E: gates/gate-09_multiplayer.md L376: "the Men In Suits, the Chrononauts, the Lab Coat Cabal and the other science-fiction factions"
> E: gates/gate-01_sandbox_baseline.md L349: "Can the player join the Men In Suits or another science-fiction faction in Era 2?"
XQ-16 is carried, not decided again: contracts only at first, joining later (ED-016), on the veto list. Troop 66 can never be joined, the police, BlackStone and the Dark Stalker stay AI, and Bates is not a gang. The Velvet Syndicate is a working assumption under XQ-44.

### Criterion (5)
Met: yes
> E: 01_roadmap.md L98: "(5) Hosted competitions list their broadcast moments (C0 j)."
> E: gates/gate-09_multiplayer.md L591: "hosted event, public or private, and every sponsor challenge runs the broadcast (XD-05: every competition carries it)"
> E: gates/gate-09_multiplayer.md L595: "Each competitor's walk-in or roll-in, with their gang colours, title, record and Notoriety on screen"
G3 lists the entrance, the stakes, the rivalry (what the commentators talk about), the plays worth a replay, the crowd's cues and the result. It covers private events and sponsor challenges, and leaves the template to Gate 74. Each game's replay list stays with its spec gate, which is correct.

### Criterion (6)
Met: yes
> E: 01_roadmap.md L98: "(6) The sponsor challenge's reach across worlds and the host's revenge follow XQ-27 to XQ-29."
> E: gates/gate-01_sandbox_baseline.md L360: "Whose world does a sponsor challenge (XD-05) run in?"
> E: gates/gate-09_multiplayer.md L609: "a challenge against an NPC champion runs in the challenger's own world"
> E: gates/gate-09_multiplayer.md L610: "The challenged player is the host. The challenger gets the broadcast's"
> E: gates/gate-09_multiplayer.md L621: "No Calling Card is dropped and no feud starts (ED-029)"
- XQ-27: the challenge runs in the challenged player's world.
- XQ-28: the challenged player is the host, and the challenger gets the callout and emotes.
- XQ-29: the revenge is one invasion within 24 real hours, in free roam, with 60 s of warning, up to 10 minutes long, and no card or feud. An NPC champion's revenge (ED-073) sends four soldiers, and Troop 66 never takes revenge.
- Reach: public events only, a narrowing listed under ED-204 (L702).
- Money: the fees are Gate 4 E3's, in clean cash, and a win never pays cash.

### C0 (a)
Met: yes
> E: 04_decisions_log.md L241: "covers what Gate 9 itself specifies (visits, saves, co-op, offline play, hosting)"
> E: gates/gate-09_multiplayer.md L746: "(a) per ED-205, what this gate itself specifies (visits, saves, co-op, offline play, hosting) is specified here"
> E: gates/gate-09_multiplayer.md L363: "a phone on the wall of any Alibi lobby (E rank is enough, ED-070) posts the job to players who have set themselves"
Under ED-205 this covers the gate's own systems. Visits, saves, co-op, offline play and hosting each have concrete rules, controls and numbers: joining, the ring-for-help phone, pay shares, downs, the rolling save, offline reach, the hosting money rows, Era 1 single-player. The full R-4 depth of C.2 to C.4 is Gate 89's.

### C0 (b)
Met: no
> E: sources/gdd/appendix_c_rough_concepts_v2_12.md L575: "Every time you hit the same kind of target in the same area it gets harder, so raiding NPC spots costs you more each time."
> E: gates/gate-09_multiplayer.md L431: "the store shows it whenever that visitor is in the host's world, and never to the host or the host's crew"
> E: gates/gate-09_multiplayer.md L425: "they answer crimes in the host's world, against the crew and the invader alike"
C.13's Rachel's call is anti-farming: raiding NPC spots should cost more each time. Through D4, a host can have his stores robbed by a visitor and pick up the take, while the hardening lands only on the visitor's character. So the store robberies the host profits from never cost him more. This is R-1 seen from canon, and fixing R-1 fixes it.

Otherwise canon holds:
- Police stay AI, and C.2's retirement of cop invasions is kept.
- No story mission is ever invaded (A6).
- P-14's and D-29's names are used (D1).
- MD-03's words are delivered, and each narrowing is listed under ED-204 (L700 to L705).
- Nothing contradicts DOC-04 19.5 or the story thread's 8 December answers.

### C0 (c)
Met: yes
> E: gates/gate-09_multiplayer.md L157: "Era 1 and the postgame are single-player: no co-op, no invasions, no visits"
> E: gates/gate-08_era_line.md L161: "Joining a street crew; C.2's invasions start for missions the player takes from then"
All multiplayer is Era 2 and starts on Day 1, as Gate 8 B3 sets. Nothing above the Era 1 line appears in Era 1: chrome harvesting, the sci-fi factions and Bates's challenges are all Era 2.

### C0 (d)
Met: yes
> E: gates/gate-09_multiplayer.md L113: "$10k (S1: $109k an hour), $85k (S2: $850k), $400k (S3: $4.05M), $950k (S4: $9.6M)"
> E: gates/gate-04_economy_model.md L157: "A13 30%, A12 20%, A15 20%, A16 20%, A03 10% | $109k"
> E: gates/gate-04_economy_model.md L535: "No more than 10% of the target's hourly income"
> E: gates/gate-09_multiplayer.md L66: "$200k | $1.7M | $8M | $19M"
- J8's row is quoted exactly, matching Gate 4 L535 character for character, and is applied to its five fees only, keyed on the target's effective stage.
- The J8 cap is about 10% of the lowest-style hourly gross in Gate 4 C ($109k, $850k, $4.05M, $9.6M).
- The inbound meter is about two of those hours, and the outbound meter ($400k, $3.4M, $16M, $38M) about four.
- F094 (30% to 60% of new), E3's fees and the stage keys (an island counts as H3, XF-578) agree with Gate 4.
- Sit-down and ransom prices are priced on their own, which the challenger's list does not hold against the gate.
The unmetered store take is an invariant fault and is filed under R-1. The smaller inconsistencies are M-3 and M-4.

### C0 (e)
Met: yes
> E: gates/gate-09_multiplayer.md L517: "The token version 3 called the Vendetta is renamed the"
> E: gates/gate-09_multiplayer.md L746: "after the outside report's flag), the three faction kits,"
The flagged "Vendetta" (a patented nemesis feature) is renamed the Grudge. The other new names are descriptive and go to Gate 95's name screen. I found no real trademark, model name or catchphrase. I did not re-read Gate 3 in this attempt.

### C0 (f)
Met: yes
> E: gates/gate-09_multiplayer.md L315: "D-14: Stein Island | Rule | Rule row: binds every mode"
> E: gates/gate-09_multiplayer.md L746: "(f) R-8: no minor or scout is a target, guest, captive or harvest."
R-8 holds:
- No minor is harmed.
- Nothing happens on Stein Island: its rule row binds every mode.
- No Troop 66 scout is hurt, recruited or partnered. The cookie-table sit-down uses the scouts' truce ground only, with no scout taking part.
- Bates and the factions are fictional.

### C0 (g)
Met: yes
> E: gates/gate-09_multiplayer.md L709: "MI-118 lands here (Gate 1 E) and is carried with all three critics' Fix lines (D4)."
> E: gates/gate-09_multiplayer.md L436: "Each gang has one drop point, a physical place the bag must reach"
> E: gates/gate-09_multiplayer.md L564: "Chrome harvesting between players (SB-011; ED-105; ED-177; Gate 31 builds the rest)"
- MI-118 is carried with its critics' Fix lines: drops with two approaches, plus the three extra drops the critics asked for. I checked this against the map idea ledger.
- MI-040's espresso court is used for the sit-down, and MI-114's Bolt Club heads are X15.
- SB-011 is carried in F7, with Gate 5's band hand-off.
- MI-119 and MI-120 are recorded as declined and not used.

### C0 (h)
Met: yes
> E: gates/gate-09_multiplayer.md L695: "| XQ-44 | May players join the Velvet Syndicate"
> E: gates/gate-09_multiplayer.md L374: "working assumption, joinable as a syndicate"
> E: gates/gate-09_multiplayer.md L698: "Rachel's veto list from this gate:"
XQ-44 (story thread) and XQ-45 (map thread) are open, each with a working assumption, and nothing in D1 or D4 presents them as settled. Every call made in Rachel's place is logged and on the veto list.

### C0 (i)
Met: yes
> E: gates/gate-09_multiplayer.md L707: "Gate 5 C's default (the host's Notoriety for a crew) becomes the crew's highest member's (ED-166; XF-563)"
> E: 02_findings_ledger.md L587: "Visitors' store robberies in a host's world under C.13: one move per area per real week, then lock-down"
> E: gates/gate-05_progression_framework.md L347: "For feuds, ED-092's band stands (gang rank within 2, or Notoriety within 1)."
Every passed gate the deliverable touches still stands, and its changes are logged from XF-563 on: XF-577, XF-578, XF-580 and XF-581 among them. The sources are at their current versions (Appendix C v2.12, DOC-04 revision 230, roadmap version 8).

Two record gaps:
- F4 and F7 now read effective rank, where ED-092, ED-105 and Gate 5's hand-off say gang rank, and nothing logs the change (M-2).
- R-1's fix must log its change to Gate 7 B4.

### C0 (j)
Met: yes
> E: gates/gate-09_multiplayer.md L627: "H. The souls-like feel (MD-03)"
> E: gates/gate-09_multiplayer.md L632: "uninvited, with a short warning (D2; E2): the dread of"
> E: gates/gate-09_multiplayer.md L635: "the Grudge never expires, only you can let it go, and nobody can buy it off"
H delivers MD-03's souls-like feel:
- invasion comes into your live session;
- dying as an invader leaves a card where you fell;
- the clue is physical;
- the hunt is the holder's to time;
- answering costs exposure;
- letting go is real;
- strangers can be summoned.
G3 carries XD-05's broadcast, and G4 the troll's callout. M-6 notes one presentation gap in the per-viewer store tier.

### C0 (k)
Met: yes
> E: gates/gate-09_multiplayer.md L622: "Troop 66 never takes revenge"
> E: gates/gate-09_multiplayer.md L376: "Never: Troop 66 (D-61; C.2:"
> E: gates/gate-09_multiplayer.md L746: "(k) Troop 66 follows XQ-11."
Troop 66 appears in three places, each consistent with XQ-11's answer:
- D1: never joinable.
- G5: never takes revenge.
- F6: the cookie table under the truce, a neutral place where no one may draw.
The scouts are never targets, captives or harvests.

### C0 (l)
Met: yes
> E: gates/gate-09_multiplayer.md L746: "(l) no chores: ring-for-help, hosting and the revenge are choices"
> E: gates/gate-09_multiplayer.md L394: "the turf tax (halves the invasion chance for that job; priced by Gates 36 to 46 inside the J8 cap"
There is no domestic busywork. The preparation choices (turf tax, Lo Pike's tip, a lookout, routing through the Iron Cradle) each buy a stated strategic payoff. Mister Spare's hold is a wait, not a task.

### Required corrections

**R-1. A visitor's take from the host's NPC stores drops in the host's world for the host to collect. It is outside the meters, and C.13's cost never reaches him (ED-202's invariant; C.13's Rachel's call; acceptance 3).**
> E: gates/gate-09_multiplayer.md L60: "loot a visitor still carries when the visit ends drops in the host's world (Gate 7 B4)"
> E: gates/gate-09_multiplayer.md L128: "what they were carrying of the host's drops in the host's world"
> E: gates/gate-07_player_in_era2.md L145: "for anyone to take (gangs, invaders, passers-by)"
> E: gates/gate-09_multiplayer.md L432: "falls on the robber's own repeats, as I2 says; it never cuts the host's rates"
> E: gates/gate-04_economy_model.md L113: "Robbery: stores, banks, armoured cars | C.13; GDD s4, s5 | Pays dirty | $150k"
> E: gates/gate-09_multiplayer.md L746: "nothing reaches a world because of another player outside A3's door and meters"

Attempt 4's fix (ED-210) moves C.13's tier, the owner's memory and I2's cut onto the visitor, so the host never sees them. It also says the take "drops in the host's world when the visit ends". A3 says the same for any loot a visitor carries (L60), and the visitor death rule drops it there too (L128). Gate 7 B4 leaves a drop for ten real minutes, "for anyone to take".

So the host, or his crew, picks the take up:
- It is not an entry, so it is on no catalogue row and no inbound meter. That is against A3's own rule (L56, L60) and against ED-202's receiving-side cap.
- Because the tier, the memory and I2 sit on the visitor's character, the robberies the host profits from never get harder for him. C.13's Rachel's call (L575) says they should.

The route is practical, as both an alternate-account attack and a swap of host and visitor:
- A pair keeps a feud alive and the visitor robs one store or business per area per real week. Banks count (C.13 lists them).
- The visitor then leaves, or lets the host kill him, and the host collects.
- The pair rule voids entries only (L80), so it does not touch the take.
- Each new visitor sees an unhardened store.

The scale is material. Gate 4 A01 nets $150k an hour at S1, so one hour of proxy robbery is three quarters of the S1 inbound meter ($200k a week), on a route that has no meter at all. K's stores row tests only the visitor's side, and K's C0 (d) line claims the opposite.

Sorting: Gate 36 builds relocation and tiers "under these rules (binding hand-off)" (L434; XF-581), so a later gate would build something different. Required.

**A fix must show:**
1. One rule for anything a visitor takes from an NPC source in the host's world: a store's or business's till, a bank, an armoured car, NPC pockets. Either it never reaches the host, his crew or anyone else (for example, it goes back to its source or is lost when the visit ends or the visitor dies, and is never dropped for pickup); or the host's pickup is a catalogue row on his inbound meter, and the robbery counts as his own for C.13's tier, the owner's memory and I2.
2. A3 (L60), the visitor death rule (L128) and D4 (L433) all say the same thing. The narrowing of Gate 7 B4's "for anyone to take" is logged (XF-577 extended or a new XF row).
3. ED-210 is amended and XF-581's Gate 36 hand-off updated.
4. K's stores row tests the host's side under the alternate-account and swap attacks, in money (A01's rates against the inbound meter) and in progression (tier and I2).
5. Attempt 4's R-1 fix stands: no visitor hardens the host's stores.

### Minor findings

M-1. **The bully cut still keys on gang rank.** F4's band now uses effective rank, but its "stronger side" is still the higher gang rank. A veteran who switched gangs (effective rank 8, gang rank 1) fighting a rank-4 newcomer outside the band counts as the weaker side, so the cut falls on the newcomer. Use effective rank. Losses stay capped (F3, A3), so this is Minor, as attempt 4's M-4 was.
> E: gates/gate-09_multiplayer.md L540: "pays the stronger side (higher gang rank, or higher Notoriety if ranks tie) only"
> E: reviews/gate-09/findings_a4.md L253: "F4 and F7 use raw gang rank."

M-2. **ED-092 and ED-105 are changed without a record.** F4 and F7 now read effective rank (L539, L567). ED-092, ED-105 and Gate 5's hand-off (L347, L348) say gang rank, and ED-209 amends only ED-182. Yet L717 says the gate carries ED-092 and ED-105 as they stand. Amend both, and add an XF row for Gate 5.
> E: 04_decisions_log.md L128: "The rank band for feuds and chrome harvesting is gang rank within 2, or Notoriety within 1 level"
> E: gates/gate-09_multiplayer.md L717: "ED-092's band for feuds (F4) and ED-105's for harvesting (F7)"

M-3. **X19 is an exemption the list leaves out.** L82 to L84 name the only exemptions, X1 and the return of one's own, and A3 says a later gate adds "a catalogue row, never an exemption". X19's meters are "None". Its reason is sound (Gate 4 I6 caps Presence), so add X19 to the list.
> E: gates/gate-09_multiplayer.md L108: "None: Gate 4 I6 already caps Presence discounts, and no value leaves the host"
> E: gates/gate-09_multiplayer.md L60: "a later gate adds a catalogue row, never an exemption"

M-4. **Thrown matches.** A3 says throwing a match to a friend pays nothing. But X9 pays the NPC-funded rest of a purse as ordinary pay, so a thrown match still hands the friend that part. Say so, or withhold it between a pair.
> E: gates/gate-09_multiplayer.md L80: "so throwing a match to a friend pays nothing"
> E: gates/gate-09_multiplayer.md L98: "the NPC-funded rest of a purse is ordinary pay"

M-5. **Visitors' crimes and C.13's cooling.** An area cools only after a stretch with no crime. D4 says an area with an invader step takes no more from invaders, but not whether their later crimes reset its cooling clock. If they do, visitors can hold a host's area one step up for as long as visits go on. Say that they do not.
> E: sources/gdd/appendix_c_rough_concepts_v2_12.md L599: "An area drops one level after a long stretch with no crime there"
> E: gates/gate-09_multiplayer.md L427: "an area already carrying an invader-added step takes no more from invaders until C.13's weekly cooling has removed it"

M-6. **Per-viewer store tiers need a presentation rule (C0 j).** A host and a visitor at the same counter see different shutters, staff and guards. Gate 36 needs to know what the host sees when the visitor's guards fire, and which tier shows to a mixed group.
> E: gates/gate-09_multiplayer.md L431: "the store shows it whenever that visitor is in the host's world, and never to the host or the host's crew"

M-7. **Defacing and wrecked cars are off the meter.** A raid can deface the Krane's head, which costs $10k to restore (Gate 8 B4), and can wreck a car in the bay (A2). W1 names only equipment and henchmen. Add both, at their restore or repair price.
> E: gates/gate-09_multiplayer.md L109: "Equipment wrecked and henchmen killed by a player (E2; Gate 7 C6)"
> E: gates/gate-09_multiplayer.md L50: "meaning no visitor can ever take them, only damage or deface them"

M-8. **Reserved rooms when a harvest never arrives.** A visitor harvester who dies for the last time drops the host's part in the host's world (L128). Only a take-back returns the two reserved rooms. Say the rooms come back whenever the part goes back.
> E: gates/gate-09_multiplayer.md L571: "which cancels the entry and returns both reserved rooms"

M-9. **Who pays hush money.** The Velvet Syndicate's blackmail drop charges the host's crew, but X3 reads host to invader. Say whether each crew member pays (each under their own J8 cap) or the host alone.
> E: gates/gate-09_multiplayer.md L384: "cost the host's crew hush money, paid to the invader as tribute (X3, inside the J8 cap"

M-10. **A quit during a raid's 60-second warning.** Say whether it counts as a quit during the raid (the owner is downed) or makes the owner offline, which would stop the raid under A4.
> E: gates/gate-09_multiplayer.md L125: "an owner who quits during a raid counts as downed: the raid ends, and the raider takes the loss cap (through the meters)"
> E: gates/gate-09_multiplayer.md L480: "before the raider arrives and sees which way in the raider chose"

M-11. **Competitors and the stores rule.** The visitor list excludes co-op guests but does not name competitors visiting for a hosted event or a sponsor challenge. Say which rule covers a competitor who robs a store.
> E: gates/gate-09_multiplayer.md L429: "(an invader, a raider, a Grudge holder or a revenge invader; not a co-op guest, whose crimes are the crew's and the host's)"

M-12. **A misquote of Gate 7.** L704 quotes Gate 7 F's row as "invader respawn stays C.2"; the row reads "C.2's". Quote it exactly.
> E: gates/gate-09_multiplayer.md L704: "because Gate 7, a passed gate, keeps invader respawn (its section F row for Gate 9:"
> E: gates/gate-07_player_in_era2.md L411: "invader respawn stays C.2's; base raids"

### Optional

- O-1. Show the meters to the player: a "room left this week" readout on the safe and on the ice cooler's cutter, so "the cutter will not bite" reads as a rule, not a bug.
- O-2. Give the visitor lock-down an in-world cue, such as the owner's line through the shutter, so a visitor knows why a store closed on them.
- O-3. Add one worked week to K: a pair running a feud loop at S1, with every meter's figure, to show the one-door claim end to end.

### Earlier passed gates still stand

Every earlier gate's hand-off to Gate 9 is met, and Gates 1 to 8 still stand. The exceptions are the record gaps in M-2 and R-1's change to Gate 7 B4.
- **Gate 5, section C and its hand-offs:** a crew's Notoriety is now its highest member's (ED-166, XF-563); one real-time clock runs between players (A5, ED-094); the bands are carried, though with M-1 and M-2.
> E: gates/gate-05_progression_framework.md L158: "Gate 9 decides whose Notoriety counts for a crew."
- **Gate 7, section F's row for Gate 9:** co-op downs and revives (C3); invader respawn (D4, with the ED-204 narrowing at L704); base raids (E); the recluse's store, capture and the floor-plan sale (E4).
> E: gates/gate-07_player_in_era2.md L411: "Co-op downs and revives (B2); invader respawn stays C.2's; base raids"
- **Gate 8, B3 and B4:** multiplayer from Day 1 at gang rank 1 (A6); HQ-bound persistence (A2); the Krane's head is defaced only, never taken.
> E: gates/gate-08_era_line.md L194: "A raid (Gate 9) can deface it (a scorch and a spray tag that stays until the player pays $10k to restore it) but never take it."
- **Gate 4:** C's effective stage is the key for every cap; E3 (a challenge win is never cash); I3 to I14, with I9's bully-cut exception logged (XF-567); J8 quoted exactly.
> E: gates/gate-04_economy_model.md L535: "No more than 10% of the target's hourly income"
- **Gate 2, field 21:** carried by B1 and B2.
> E: gates/gate-02_pillars_and_template.md L83: "Solo, co-op, competitive or invadable, and how."
- **Gate 1's register** is matched in full (criterion 1). Gate 6's brackets are used in G4.

### What I read

I read everything at commit 4ea5a5c, through the read-only checkout and PATHS_IN_THIS_REPO.md, never the real /mnt/project-files/:
- brief_a5.md and PATHS_IN_THIS_REPO.md;
- 01_roadmap.md: C0, the Gate 9 entry, and the titles of Gates 36, 68, 89 and 92;
- the whole deliverable, gate-09_multiplayer.md (816 lines), and its cited lines again for exact text;
- findings_a4.md: R-1, R-2, M-1 to M-13, O-1 to O-4, the header and the closing;
- 04_decisions_log.md: ED-092, ED-105 and ED-202 to ED-211;
- 02_findings_ledger.md: XF-563 to XF-582;
- the conflict register, the story answers of 8 December, SB-011 in final/fixed_A.md, and the sandbox idea ledger's index;
- Gate 1: section B, compared row by row with a script; XQ-16 and XQ-27 to XQ-29; section E's landing for MI-118;
- Gate 2: field 21 and its worked example;
- Gate 4: C, E3, G, I, J8, F093 and F094;
- Gate 5: T2, C, D, G and the hand-offs;
- Gate 6: the bracket names;
- Gate 7: B2, B4, C4 and F;
- Gate 8: B3 and B4;
- Appendix C v2.12: C.2, C.3, C.4, C.13, C.14 and C.16;
- the map program's MD-03 row;
- the map idea ledger: MI-040, MI-102, MI-118 with its Fix lines, MI-119 and MI-120;
- pending_directions_b11.md: D-29, D-59 to D-63 and D-66;
- DOC-04 revision 230: the section 19 extract (19.5 and P-14).

Not read:
- 00_program.md in full: I relied on the brief's statement of R-3, R-8, R-10 and XD-06.
- the research reports and the diagnosis;
- findings_a1 to findings_a3;
- DOC-04 sections 4, 9 and 16;
- the GDD PDF;
- the story plan's Claude Doc and its exports;
- Gate 3;
- Gates 10 and later.

The tool-call count is partly approximate. About 74 calls came before this session's context was compacted partway through; I reconstructed that figure from my own notes and cannot verify it exactly. The 22 calls after it, including the final date call and this handback, are counted exactly.

Closing verdict: REVISE.
R-1. A visitor's take from the host's NPC stores drops in the host's world for the host to collect, outside the meters and free of C.13's tier, memory and I2 for him. Stop it reaching the host, or meter it and charge C.13's costs to him; log it, and test it in K.
M-1. The bully cut's stronger side should use effective rank, not gang rank.
M-2. Log F4's and F7's move from ED-092's and ED-105's gang rank to effective rank.
M-3. Add X19 to the list of exemptions.
M-4. A thrown match still pays the NPC part of a purse; say so or withhold it between a pair.
M-5. Say that visitors' crimes do not reset C.13's cooling.
M-6. Give Gate 36 a presentation rule for per-viewer store tiers.
M-7. Put the Krane's head restore and cars wrecked in the bay on W1.
M-8. Return reserved harvest rooms whenever the part goes back.
M-9. Say who pays hush money and under whose J8 cap.
M-10. Say whether a quit during a raid's warning counts as downed.
M-11. Say which store rule covers competitors visiting for an event.
M-12. Quote Gate 7 F's row exactly ("C.2's").
