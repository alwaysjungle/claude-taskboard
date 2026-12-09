Reviewed commit: 545c30ed375edaf7c2eb0352ccd1d73e41413af9
Deliverable: gates/gate-09_multiplayer.md
Critic: general-purpose subagent, Opus 5.5, max effort, launched 2026-12-09T02:40Z
Started: 2026-12-09T02:40Z
Finished: 2026-12-09T03:11Z
Tool calls: 93
Verdict: REVISE

### Criterion (1)
Met: yes
> E: gates/gate-09_multiplayer.md L184: "register (XG-001 to XG-146) with its mode"
> E: gates/gate-02_pillars_and_template.md L83: "Solo, co-op, competitive or invadable, and how"
> E: gates/gate-09_multiplayer.md L270: "C.10 Hobby stores | Solo; goods; invadable (robbery)"
I checked B2 row by row against Gate 1 section B with a script and by eye. All 146 XG rows are present, there are no extra rows, and the subjects match. Every row has a mode (solo, co-op, competitive, invadable or raidable) or is a Rule or World row, and every row has a "how" column. The modes fit what each row is: for example, hobby-store robberies are invadable, Stein Island (XG-129) is a rule row that binds every mode, and fishing contests are competitive and go to Gate 51. This meets Gate 2 template field 21. Two labels are loose (M-9), but neither leaves a row without a mode.

### Criterion (2)
Met: yes
> E: gates/gate-09_multiplayer.md L130: "While a player is offline, their bases are attacked only by NPC gangs (C.3)"
> E: gates/gate-09_multiplayer.md L455: "Who can raid (C.16 answered; ED-169, amended)"
> E: gates/gate-09_multiplayer.md L466: "a player set to Offline (A4); a base in its first **24 real hours** after purchase"
C.16 left four open items, and each one is answered and logged for Rachel's veto:
- Offline PvP: offline bases face no PvP. This is C.16's assumption, kept as ED-164.
- Who may raid: a Captain may raid an owner with Notoriety 2 or more, within the size band, with the bully cut. No war or feud is needed (ED-169).
- Raid length and limits: 15 minutes, 2 respawns, the loss cap, and E3's per-pair and per-day limits.
- Who is never raided: a player set to Offline, an Iron Cradle plot by turf raid, and a base in its first 24 real hours.

### Criterion (3)
Met: no
> E: 01_roadmap.md L98: "(3) Anti-griefing rules (rank bands, C.4) are numbers."
> E: 04_decisions_log.md L238: "no player can impose on another a loss that is uncapped per event or that repetition can sustain without limit"
> E: gates/gate-09_multiplayer.md L424: "invaders together can hold at most **one step** of any one district"
> E: sources/gdd/appendix_c_rough_concepts_v2_12.md L580: "Each move adds a permanent security tier: roll-down shutters, then armed staff"
> E: gates/gate-09_multiplayer.md L559: "It is paid to the harvester at 30% to 60% of new (Gate 4 F094) when the hold ends, through both meters; nothing is paid before."
> E: gates/gate-09_multiplayer.md L72: "what does not fit is **not taken** and stays with the loser (cash in the safe, the part on the body, the item on the wall)"
Most of the rebuild holds:
- The rank band is numeric and one-way, measured on effective rank on both sides (D3, ED-209).
- The loss cap is numeric: 25% of the safe, less 5% per vault floor, never below 10%.
- The J8 cap and both meters are keyed to Gate 4 C's effective stage.
- The contested-outcome rule (3 real minutes, died to the crew, or the bag changed hands) and void pairs and linked accounts close minted rewards.
- F4's band and bully cut, F5's halving, and E3's two feud raids per pair per day bound the feud's drain.

I ran the five attacks on money and on progression, and checked K's table rather than trusting it:
- Alternate account: pairs and linked accounts are void (L78). Unlinked alternates meet the contested-outcome rule and the inbound meter, and feeding inside the cap is not a finding (ED-202).
- Staged trigger, then quit: quitting counts as being killed (L503), and minted pay needs a contested outcome (L76).
- Absence or reload: there is one rolling save, so no load undoes an entry (L162). Exposure windows count only the bearer's own online time (L146, L510).
- Host and visitor swapped: X9 is metered whoever wins, the host included (L96). X16 meters the host's harvest.
- Buying a right off: there is no buying out (L549), and the sit-down needs both sides (L548).

Two new holes remain, and neither appears in K's attack table:
- **R-1:** invaders can harden the host's city for good through C.13's store relocation and permanent security tiers. D4 bounds only the Crime Level.
- **R-2:** a chrome harvest takes the part off the body before either meter is checked, and it charges the loser at the fence's price.
Both are losses that ED-202's reading of this criterion forbids, so the criterion is not met.

Attempt 3's required fixes, one line each:
- a3 R-1 (feeding a world through the host's purse, the host's harvest and Open Wire on a staged drop-in): fixed. X9 now applies whoever wins, X16 meters the host's harvest, and X17 pays only on a contested outcome.
> E: gates/gate-09_multiplayer.md L96: "whoever wins, the host included"
- a3 R-2 (buy peace, waiting out the Return Address, F5's clock start): fixed. Buy peace is withdrawn, only the holder ends their side, and the Return Address runs only on the bearer's online time and cannot be run out elsewhere. One wording mismatch remains (M-10).
> E: gates/gate-09_multiplayer.md L510: "It cannot be run out by playing in other worlds or staying away; it runs out only by play."
- a3 R-3 (base size as stage, caps over J8, J8 misquoted): fixed. Every cap reads Gate 4 C's effective stage, and J8's row is quoted exactly and applied to its five fees only.
> E: gates/gate-09_multiplayer.md L759: "J8 quoted in full and applied to its five fees only"

### Criterion (4)
Met: yes
> E: gates/gate-09_multiplayer.md L373: "the Men In Suits, the Chrononauts, the Lab Coat Cabal and the other science-fiction"
XQ-16 is answered. The Men In Suits and the science-fiction factions are not joinable at first (ED-016, carried, and on the veto list). The gate also says who is never joinable:
- Troop 66;
- the police, BlackStone and the Dark Stalker, which stay AI;
- Bates Pharmaceuticals, which is a sponsor and a store, not a gang.

### Criterion (5)
Met: yes
> E: gates/gate-09_multiplayer.md L580: "and every sponsor challenge runs the broadcast (XD-05: every competition carries it)"
G3 lists the broadcast moments for every hosted event, public or private, and for every sponsor challenge. It covers the entrance, the stakes shown, the plays worth a replay, what the commentators talk about, the crowd's cues and the result, and it hands the template to Gate 74.

### Criterion (6)
Met: yes
> E: gates/gate-09_multiplayer.md L591: "Sponsor challenges (XD-05; XQ-27 to XQ-29; ED-027 to ED-029, ED-073; ED-172, amended)"
> E: gates/gate-09_multiplayer.md L604: "revenge (XQ-29; ED-029, ED-073; ED-178)"
G4's reach follows ED-027 to ED-029: public hosted events and NPC champions' events, never a private event or solo play. Its one narrowing of XD-05 passes ED-204: it quotes the words, names ED-172 and is on the narrowings list (L690). A win never pays cash, as Gate 4 E3 requires. G5's revenge follows ED-029 and ED-178: it reaches a solo player in free roam, an NPC champion's revenge is 4 soldiers sent once, and Troop 66 never takes revenge.

### C0 (a)
Met: yes
> E: gates/gate-09_multiplayer.md L343: "is a host and up to **3 guests** (4 players)"
> E: gates/gate-09_multiplayer.md L355: "can be lifted by any crew member, guest or host. They rise at 20 health with a fresh injury."
ED-205 limits C0 (a) here to what Gate 9 itself specifies: visits, saves, co-op, offline play and hosting. Each is concrete:
- crew size, and the host's split from 0 to an equal share;
- downs and revives on Gate 7 B2's numbers;
- the Alibi ring-for-help phone;
- one rolling save;
- offline play as every activity's solo mode;
- hosting by bracket and buy-in band.

The full R-4 depth of C.2 to C.4 belongs to Gate 89.

### C0 (b)
Met: yes
> E: gates/gate-09_multiplayer.md L154: "no story mission or story `ERA = 2` row is ever invaded"
> E: gates/gate-09_multiplayer.md L373: "the police, BlackStone and the Dark Stalker (AI; C.2: police"
Appendix C's Rachel's-call lines are kept: C.2 retires cop invasions (police stay AI), and C.14 has the biggest bosses need other players (L129). MD-03's invasions, Calling Card, temporary tag and "let it go" are delivered. ED-204 narrowings are quoted and listed (L688 to L691), and changes to passed gates are logged (L693). I found no contradiction of DOC-04, the story answers of 8 December or the map's adopted ideas. Two caveats: the invader-respawn reading of MD-03 is recorded in the wrong place (M-1), and C.13's Rachel's call is respected for players but leaves a griefing path (R-1).

### C0 (c)
Met: yes
> E: gates/gate-09_multiplayer.md L154: "Era 1 and the postgame are single-player: no co-op, no invasions, no visits"
> E: gates/gate-08_era_line.md L348: "C.2 Rival gang invasions | Nothing | Nothing | D1: with gang rank 1"
Multiplayer starts on Day 1 of Era 2, matching Gate 8 B3. Nothing of it is shown in Era 1.

### C0 (d)
Met: yes
> E: gates/gate-09_multiplayer.md L110: "contracted hitmen | C.2, C.4, C.6 | 36 to 46, 45 | No more than 10% of the target"
> E: gates/gate-04_economy_model.md L535: "contracted hitmen | C.2, C.4, C.6 | 36 to 46, 45 | No more than 10% of the target"
> E: gates/gate-09_multiplayer.md L108: "the stage set by net worth (cash plus holdings at their purchase price: S1 to $5M, S2 to $50M, S3 to $500M, S4 above)"
The numbers I checked agree:
- J8 is quoted exactly.
- The stage thresholds and the holding cap match Gate 4 C.
- The J8 cap ($10k, $85k, $400k, $950k) is 10% of Gate 4 C's hourly income by stage.
- The inbound meter ($200k, $1.7M, $8M, $19M) and the outbound meter (double) are consistent wherever they are used.
- The loss cap matches C.3.
- The sit-down price is correctly a one-off, not a J8 fee (Gate 5 B).

Gaps are sorted elsewhere: the progression meter against Gate 5 is M-3, and the harvest's measure is part of R-2.

### C0 (e)
Met: yes
> E: gates/gate-09_multiplayer.md L507: "names a feature of a patented nemesis system"
"Vendetta" is replaced by "Grudge". The new names (Grudge, Grudge Book, Calling Card, Return Address, Take Their Colours, Made Peace, Street Cred, Open Wire) are common words or phrases. "Most Wanted" (D5's multiplier) is a common phrase used as a bonus name, not a game title, and it clears under Gate 3's common-word precedent (Payday was cleared). I believe none of these is a real trademark used as one.

### C0 (f)
Met: yes
> E: gates/gate-09_multiplayer.md L373: "Never: Troop 66 (D-61; C.2:"
> E: gates/gate-09_multiplayer.md L312: "D-14: Stein Island | Rule | Rule row: binds every mode"
R-8 holds:
- No minor is harmed.
- Troop 66 is never joinable and never takes revenge. Its cookie table is only neutral ground where nobody may draw, so no scout is recruited, partnered or hurt.
- Stein Island binds every mode.
- The parodies are fictional.

I have no D-58 hesitation to log.

### C0 (g)
Met: yes
> E: gates/gate-09_multiplayer.md L537: "A Grudge holder may spend the Grudge on a hitman contract at the hiring hall (MI-102)"
> E: gates/gate-09_multiplayer.md L554: "Chrome harvesting between players (SB-011; ED-105; ED-177; Gate 31 builds the rest)"
Every idea that lands here is carried:
- MI-040 is the sit-down venue.
- MI-102 is the hiring hall.
- MI-118 sets the gang drops, and its critics' Fix lines are followed.
- MI-114 gives the Bolt Club heads (X15).
- SB-011's harvest is carried: cutter kit, ice cooler, hook-and-strap prosthetic and Mister Spare's hold. The band follows the critic's Fix, both tests at once (ED-105).

MI-119 and MI-120, both declined, are not used.

### C0 (h)
Met: yes
> E: gates/gate-09_multiplayer.md L684: "Map thread | Yes; the map thread sites each gang"
Questions to the story and map threads carry working assumptions in section J. Every decision taken under Rachel's no-blockers rule is a logged ED on the veto list (L686). Nothing waiting on another thread is presented as decided.

### C0 (i)
Met: yes
> E: gates/gate-09_multiplayer.md L693: "The bully cut is an exception to Gate 4 I9 (E1, F4; XF-567, for Gate 92)"
The passed gates it touches still stand, and the changes are logged as XF-563 to XF-578: Gate 5 C's Notoriety default, Gate 5's season clocks, Gate 5 T15, Gate 4 I9, Gate 7 B4 and Gate 4 G's island rung. The sources are at their current versions: Appendix C v2.12, roadmap v8 and DOC-04 revision 230. One interaction with Gate 5 is not logged (M-3), and some records are small (M-10).

### C0 (j)
Met: yes
> E: gates/gate-09_multiplayer.md L621: "Invasion comes into your live session"
> E: gates/gate-09_multiplayer.md L580: "and every sponsor challenge runs the broadcast (XD-05: every competition carries it)"
Section H delivers MD-03's souls-like feel:
- an uninvited invasion with a short warning;
- the Calling Card left where the invader fell;
- the Grudge that strikes whenever its holder chooses;
- help summoned from the Alibi phone;
- the Return Address as the temporary tag.

Every competition here lists its broadcast moments (G3).

### C0 (k)
Met: yes
> E: gates/gate-09_multiplayer.md L611: "Troop 66 never takes revenge"
> E: gates/gate-09_multiplayer.md L548: "a Troop 66 cookie table under the Sacred Cookie Truce, where nobody may draw"
XQ-11's answer (D-61) is followed: Troop 66 is never joinable, never takes revenge and is never a combatant.

### C0 (l)
Met: yes
> E: gates/gate-09_multiplayer.md L558: "Cutting takes 8 to 20 seconds on the ground, exposed (SB-011)."
> E: gates/gate-09_multiplayer.md L162: "There is no earlier save to return to, so **no load ever undoes a completed entry**"
Nothing here is domestic busywork. Saving is automatic. The only preparation steps, carrying the cutter kit and setting up a hosted event, carry risk and strategy.

### Required corrections

**R-1. Invaders can permanently harden the host's city through C.13's store relocation and security tiers. This is an ED-202 harm of the same class as the Crime Level ratchet (acceptance 3).**
> E: gates/gate-09_multiplayer.md L273: "for every crime done there, by host, guests and invaders"
> E: gates/gate-01_sandbox_baseline.md L155: "Applied to every crime and store; the cool-down rate (XQ-23)"
> E: gates/gate-04_economy_model.md L496: "Each repeat robbery of the same kind of target in the same area adds a permanent security tier"
> E: reviews/gate-09/research/report_criteria.md L32: "Districts can ratchet toward Militarized, a lasting loss others impose."

Gate 9 applies C.13 to every crime in the host's world, invaders' crimes included, and nothing in D4 limits an invader to the job (police "answer crimes in the host's world"). Under C.13 and Gate 4 I2, every store robbery does three things:
- the store moves and is lost from the map;
- it gains a permanent security tier;
- a repeat within an in-game week cuts that activity's net rate by 20%.

D4 bounds only the Crime Level (one step per district, cooled weekly). Nothing bounds the store moves, the permanent tiers or I2's rate cut when they come from an invader, a turf raider or a Grudge holder in the host's world:
- The store's cash is not on A3's list, so the visitor gains nothing; the only reason to rob is the harm.
- The tiers never cool.
- Repeated visits can leave every store in a district at its top tier for good.

This is the lasting loss others impose that the criteria challenger asked to have fixed (report_criteria L32). Rebuilding the Crime Level rule left this part of C.13 open.

Sorting: Gate 36, which applies C.13's relocation and security tiers, would build something different depending on whether a visitor's robbery hardens the host's stores. So this holds the gate.

A fix must show:
1. what a visitor's store robbery does in the host's world: the move, the tier, I2's rate cut and the owner's memory;
2. a numeric bound. For example: a visitor adds no permanent tier; or visitor-added tiers cool with C.13's weekly cooling, at most one per store or district at a time. Alternatively, a binding hand-off to Gate 36 that states the bound and is logged;
3. if the bound narrows C.13's Rachel's call ("When you rob a place, it moves"), the ED-204 test and a line on the narrowings list;
4. a row in K's attack table testing an alternate account and a staged visit against the host's stores.

**R-2. A harvest takes the part before either meter is checked, and charges the loser at the fence's price (ED-202's invariant; A3's rule for making an entry).**
> E: gates/gate-09_multiplayer.md L98: "made **when his hold ends** (F7), so a take-back cancels it"
> E: gates/gate-09_multiplayer.md L560: "Wakes with the hook-and-strap temporary prosthetic (SB-011)."
> E: gates/gate-09_multiplayer.md L106: "Outbound, at the repair or replacement price"
> E: gates/gate-09_multiplayer.md L92: "Trophies; outbound at its Gate 4 value"

A3 makes an entry by cutting it first to the loser's outbound room and leaving what does not fit with the loser, naming "the part on the body". It also says that once a world's outbound meter is full, "nothing more is taken". F7 instead makes X11 and X16 only when Mister Spare's hold ends, at least 7 real days and 72 online hours after the cut, while the part leaves the body at the cut. This has three effects:
- (a) A victim whose outbound meter is already full can still be cut, which contradicts L72.
- (b) If the part does not fit at the end of the hold, the gate does not say what happens. A3's "stays with the loser" cannot apply to a part on Mister Spare's shelf.
- (c) The loser's meter is charged Mister Spare's 30% to 60% of new, while W1 charges replacement price and X5 charges Gate 4 value. The victim's real loss is under-counted.

So a victim's weekly loss can exceed the outbound meter, which the invariant forbids.

Sorting: Gate 31 (harvesting) and the A8 service would check the meters at a different moment, and Gate 92 would tune a meter that measures a different number. So this holds the gate.

A fix must show:
- both meters checked at the cut: the loser's outbound at the part's value (replacement or Gate 4 price), and the receiver's inbound at Mister Spare's price, with that room reserved;
- that a part that does not fit is not cut and stays on the body;
- that payment still comes at the end of the hold;
- that a take-back returns both meters' room;
- a line in K's table.

### Minor findings

**M-1. The invader-respawn narrowing is recorded in the wrong place.**
> E: gates/gate-09_multiplayer.md L686: "which this gate reads as the last death"
> E: gates/gate-07_player_in_era2.md L411: "Co-op downs and revives (B2); invader respawn stays C.2"

Reading MD-03's "once you die as an invader you go back to your game" as the last death is on the veto list but missing from the ED-204 narrowings list (L688 to L691). It also names C.2, whose respawn line (L128) is not a Rachel's call. The binding rule is Gate 7 B4 and F, a passed gate. In substance the narrowing passes ED-204. Move it into the list and cite Gate 7.

**M-2. "Win it" conflicts in wording with the holder-only ending.** L550 says a three-round streak closes the feud, but L547 closes a feud only when neither side holds a live token, and L509 says nothing the other side does can burn a Grudge. Say that the loser's live Grudge or Return Address survives the win. The explicit rules already govern, so this is Minor.

**M-3. The progression meter is not reconciled with Gate 5.**
> E: gates/gate-09_multiplayer.md L649: "Money $200k / $1.7M / $8M / $19M by effective stage; 2 trophies; 150 Rep and 2 Notoriety points per character"
> E: gates/gate-05_progression_framework.md L131: "Each invaded mission the crew finished, 1 point while it is among the last 7 in-game days"

The meter allows 2 Notoriety points per real week. That leaves Gate 5 C's "Up to 6" from invaded missions mostly out of reach, and the 150 Rep weekly cap sits against Gate 5 G's T2 pacing (Shot Caller at about 75 hours). Neither interaction is on L693's list of changes to passed gates. Log it for Gate 92, or show that both still hold.

**M-4. F4 and F7 use raw gang rank.** F4's band (L529) and F7's harvest band (L557) test gang rank now, while ED-209 made effective rank the measure so that "gang switches no longer open a lower band". Use effective rank there too, or say why not.

**M-5. X9's overflow is undefined for pooled buy-ins.** When a pot made of several players' buy-ins does not fit the winner's inbound room, "stays with the loser" has no single loser. Say who receives the excess, for example a pro-rata refund.

**M-6. Hosted-event progression is outside the list.**
> E: gates/gate-09_multiplayer.md L575: "Titles and Ledger entries are earned in the winner"

Titles, Ledger entries and ladder standing won against visitors (T4, T12) are not catalogue rows and are not under the progression meter. G2's pair rule covers only money (L576), and K's hosted row is money-only. Say whether a win over a pair counts.

**M-7. G4's Presence boost is not a catalogue row.** The boost (L600; Gate 4 E3 L256) is not a row, and the gate does not say which world's district gets it. Gate 4 I6 bounds it, so this is only a record fix.

**M-8. The Velvet Syndicate's seizure is undefined.** The kit "seizes one crew vehicle at a choke point" (L381). Say the car is held only for the job, and is W1 if wrecked. A kept car would be an unlisted entry.

**M-9. Two B2 labels are loose.**
> E: gates/gate-09_multiplayer.md L275: "trunk inventory, cyberware, radio and TV, heists) | Solo; goods"
> E: gates/gate-09_multiplayer.md L278: "HQ-bound persistence | Persistence | This gate, A2: world-bound"

XG-087 includes heists but is labelled "Solo; goods", although heists are co-op and invadable (L356). XG-090's mode "Persistence" is not one of B1's modes.

**M-10. Records.**
> E: gates/gate-09_multiplayer.md L146: "starting when the result that made it has been applied in both worlds (A8)"
> E: gates/gate-09_multiplayer.md L541: "starting when the result has been applied in the target"

- F5 starts the hirer's Return Address when the result is applied "in the target's world", while A5 says "in both worlds". The clock runs only on the hirer's own online time, so this is harmless but should match.
- The sources line is dated 8 December, while the gate cites ledger rows up to XF-578.
- C3 has no screen line naming the Grudge.

**M-11. D4 and C.13 use different units.**
> E: sources/gdd/appendix_c_rough_concepts_v2_12.md L585: "Every area (map MA codes) has a persistent **Crime Level**"

D4 bounds the Crime Level per "district", while C.13 keeps it per area (map MA codes). Use one unit.

**M-12. W1 covers too little.** W1 prices equipment and henchmen only. The host's crew and followers may join a job (L344). Say whether players can kill them, and at what outbound price.

**M-13. The bag needs one more sentence.** X2 says the bag "was never the host's holding", and L414 says the rest of it is lost to the host. Say that cash the host carries is never part of a bag. If it can be, charge it to the outbound meter.

### Optional

- O-1. Define what the "bag" is when a hunt is invaded or crashes, for Gates 47 to 54.
- O-2. Say whether a Return Address's clock keeps running while its bearer is inside story content that can never be invaded (L154), so that it cannot become a shelter.
- O-3. Say whether invaders may rob Gate 7 C4's wage runner, and under which entry.
- O-4. Say what happens to loot a guest drops in the host's world.

### Earlier passed gates still stand

Every earlier gate's hand-off to Gate 9 is met, and Gates 1 to 8 still stand. The changes are logged as XF-563 to XF-578 on L693, apart from the Gate 5 interaction in M-3.
- **Gate 5, section C and its hand-offs:** whose Notoriety counts is now the crew's highest member's (ED-166, XF-563). The clocks between players run on real time (ED-165). The bands are kept (ED-092).
> E: gates/gate-05_progression_framework.md L158: "Gate 9 decides whose Notoriety counts for a crew."
- **Gate 7, section F's row for Gate 9:** co-op downs and revives (C3), invader respawn (D4, see M-1), base raids (E), the recluse's store, capture and the floor-plan sale (E4).
> E: gates/gate-07_player_in_era2.md L411: "Co-op downs and revives (B2); invader respawn stays C.2"
- **Gate 8, B3 and B4:** Day 1 with gang rank 1 (A6). The Era 1 line is kept.
- **Gate 4:** C's effective stage; E3, where a sponsor win is never cash; I3 to I14 (I5 purse once, I8 colours, I9's bully-cut exception logged, I14 never sold); J8 quoted exactly.
> E: gates/gate-04_economy_model.md L497: "Takes, purses and bounties never rise with an area"
- **Gate 2, template field 21:** carried by B1 and B2.
- **Gates 3 and 6:** Gate 3's naming precedent is applied, and Gate 6's brackets are used in G1. Both stand.

### What I read

Read in full or in the parts that bear on this gate, at commit 545c30e, through the checkout and PATHS_IN_THIS_REPO.md:
- the brief brief_a4.md and PATHS_IN_THIS_REPO.md;
- 00_program.md, sections 2, 3 and 7;
- 01_roadmap.md: C0, the competition definition, the entries for Gates 9, 36 and 45;
- the whole deliverable gate-09_multiplayer.md, 792 lines;
- findings_a1 to findings_a3, and all five research files: diagnosis, report_criteria, report_pattern, report_outside, report_ideaman;
- 04_decisions_log.md: ED-011, ED-016, ED-027 to ED-029, ED-073, ED-092, ED-094, ED-095, ED-101, ED-105, ED-163 to ED-183 and ED-202 to ED-209;
- 02_findings_ledger.md: XF-563 to XF-578 and XE-03;
- Gate 1 section B, compared row by row with a script;
- Gate 2: field 21 and its worked example;
- Gate 3: the common-word precedent;
- Gate 4: C, E3, G, I1 to I14 and J8;
- Gate 5: B, C, G and the hand-offs;
- Gate 6: the C.1 brackets;
- Gate 7: B4, C4, C6, C7 and F;
- Gate 8: B2 to B4 and the XG-074 row;
- Appendix C v2.12: C.2, C.3, C.4, C.13, C.14 and C.16;
- the map program's MD-03 row;
- the map idea ledger: MI-040, MI-102, MI-118 with its Fix lines, MI-119 and MI-120;
- SB-011 in final/fixed_A.md and the sandbox idea ledger votes;
- working/story_answers_2026-12-08b.md;
- the DOC-04 revision 230 extracts, searched with grep for the terms that bear on this gate, not read in full.

Not read:
- the GDD PDF;
- the live Claude Doc of the story plan and its exports;
- pending_directions_b11.md: I checked story D-29, D-59 to D-63 and D-66 only as quoted by Gate 9 and Gate 1;
- the conflict register beyond a skim;
- Gates 10 and later.

The tool-call count is approximate. About 67 calls came before this session's context was compacted partway through; I reconstructed that figure and cannot verify it exactly. 26 came after, counted exactly, including the final date call and this hand-off. I did not use or change any memory.

Closing verdict: REVISE.
R-1. Invaders, raiders and Grudge holders can permanently harden the host's city through C.13's store relocation, security tiers and I2's rate cut; bound it, record it and test it in K.
R-2. A harvest is metered only at the end of Mister Spare's hold and at his price; check both meters at the cut, at the part's value, so a part that does not fit stays on the body.
M-1. The respawn reading of MD-03 belongs on the ED-204 narrowings list, citing Gate 7 B4 and F.
M-2. "Win it" should say the loser's live token survives.
M-3. Log the 150 Rep and 2 Notoriety weekly meter against Gate 5 C's "Up to 6" and G's T2 pacing.
M-4. F4's and F7's bands should use ED-209's effective rank.
M-5. Define where X9's overflow goes for pooled buy-ins.
M-6. Hosted titles, Ledger entries and ladder standing won from visitors and pairs are outside the list.
M-7. Add G4's Presence boost as a catalogue row and name its district.
M-8. Define what happens to the Velvet Syndicate's seized vehicle.
M-9. Fix the XG-087 and XG-090 labels.
M-10. Records: F5's clock-start wording, the sources date, the C3 Grudge line.
M-11. Use "district" or C.13's "area" consistently.
M-12. Give an outbound price for crew and followers killed by players.
M-13. Keep the host's carried cash out of X2's bag, or meter it.
