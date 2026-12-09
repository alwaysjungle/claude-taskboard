Reviewed commit: 5b369e7502d70e188ed08202d574182acac7ce90
Deliverable: gates/gate-09_multiplayer.md
Critic: general-purpose subagent (Claude Code), Opus 5.5, max effort, launched 2026-12-09T04:13Z
Started: 2026-12-09T04:13Z
Finished: 2026-12-09T04:58Z
Tool calls: 91
Verdict: PASS

Version 6 meets all six acceptance criteria in Gate 9's roadmap entry and all twelve C0 letters. Attempt 5's R-1 is fixed on every point its fix had to show. The fixes for attempt 4's R-1 and R-2 still stand.

I found no Required correction. I found fourteen Minor findings, all wording, record or hand-off points. Every number is a tuning placeholder (R-10).

I read only the checkout at the reviewed commit. I wrote, edited and committed nothing, and used no memory tools. The tool-call count of 91 includes both date commands and leaves out the final hand-back call. A read-only script checked every evidence line below: each quote appears in its file at this commit, within 5 lines of the line cited.

### Criterion (1)
Met: yes
> E: 01_roadmap.md L101: "(1) Every activity in the register says whether it is solo, co-op, competitive or invadable, and how."
> E: gates/gate-09_multiplayer.md L192: "Every row of Gate 1's register (XG-001 to XG-146) with its mode."
> E: gates/gate-09_multiplayer.md L326: "Rule row: binds every mode"
> E: gates/gate-01_sandbox_baseline.md L261: "A quality bar: no gimmick is that childish."
> E: gates/gate-09_multiplayer.md L281: "C.13 rises in the host's city for every crime done there, by host, guests and invaders"
> E: gates/gate-09_multiplayer.md L341: "hosted in a player's world with players and NPCs (G); solo against NPCs. Never invadable."
> E: gates/gate-09_multiplayer.md L723: "Field 21 is filled by B2's mode for every row"
> E: gates/gate-02_pillars_and_template.md L83: "Solo, co-op, competitive or invadable, and how."

B2 goes through Gate 1's register row by row. A read-only script compared B2's IDs with the register's, and all 146 are there.

XG-135 to XG-140 share one Rule row (L326). That is correct: they are Rachel's quality and satire rules (Gate 1 L261 to L266), not activities.

Every activity row gives its mode and how it works. Rule and world rows say how the rule acts in the host's world, for example XG-085, C.13, at L281. The Links table hands the mode to field 21 of the template (L723; Gate 2 L83).

### Criterion (2)
Met: yes
> E: sources/gdd/appendix_c_rough_concepts_v2_12.md L697: "Whether gang base raids need an open turf war or feud, or can come at random from Captain rank"
> E: sources/gdd/appendix_c_rough_concepts_v2_12.md L698: "Whether offline bases should face any PvP at all (assumed: no, only contracted NPC hitmen)."
> E: gates/gate-09_multiplayer.md L475: "C.16's assumption is kept: a turf raid needs no open war or feud, and targets only players who are online"
> E: gates/gate-09_multiplayer.md L481: "Rank is not a test for raids beyond the raider's Captain rank"
> E: gates/gate-09_multiplayer.md L138: "While a player is offline, their bases are attacked only by NPC gangs (C.3) and by NPC hitmen another player has contracted"
> E: gates/gate-09_multiplayer.md L139: "nothing a player does can enter their world"
> E: sources/gdd/appendix_c_rough_concepts_v2_12.md L233: "PvP raids only happen while you are online, as in souls-likes, where invasions come into your live session."
> E: gates/gate-09_multiplayer.md L706: "the sci-fi factions are not joinable yet (ED-016, carried); offline bases face no PvP (ED-164)"

Both C.16 items are answered, and both answers sit on Rachel's veto list (L706).
- **Raids.** A turf raid needs Captain rank but no war or feud, and targets online players only (E1). E1 adds two tests and a bully cut, and E3 sets daily limits.
- **Offline.** An offline player's bases face only NPC gangs and contracted NPC hitmen (A4; F5).
- **Away.** A player visiting another world is also out of reach: nothing another player does can enter their world (L139).

This keeps C.3's rule that PvP raids only come into live sessions.

### Criterion (3)
Met: yes
> E: 04_decisions_log.md L238: "Gate 9's acceptance 3 is read as: no player can impose on another a loss that is uncapped per event or that repetition can sustain without limit"
> E: gates/gate-09_multiplayer.md L62: "A rule anywhere in this gate, or in a later gate, that gives anything because another player took part makes an entry and passes both meters below"
> E: gates/gate-09_multiplayer.md L118: "Turf tax, protection, tribute, Lo Pike's tip, contracted hitmen | C.2, C.4, C.6 | 36 to 46, 45 | No more than 10% of the target's hourly income"
> E: gates/gate-04_economy_model.md L535: "No more than 10% of the target's hourly income"
> E: gates/gate-09_multiplayer.md L118: "$10k (S1: $109k an hour), $85k (S2: $850k), $400k (S3: $4.05M), $950k (S4: $9.6M)"
> E: gates/gate-04_economy_model.md L157: "A13 30%, A12 20%, A15 20%, A16 20%, A03 10% | $109k"
> E: gates/gate-04_economy_model.md L142: "| S4 | A02 45%, A04 30%, A03 25% | $9.6M"
> E: gates/gate-09_multiplayer.md L70: "$200k | $1.7M | $8M | $19M"
> E: gates/gate-09_multiplayer.md L74: "$400k | $3.4M | $16M | $38M"
> E: gates/gate-09_multiplayer.md L76: "The money figures are about two hours (inbound) and four hours (outbound) of Gate 4 C's lowest play style at that stage."
> E: gates/gate-09_multiplayer.md L527: "it lasts until the holder uses it or lets it go (F6), never runs out on a timer, and nothing the other side does or pays can burn it"
> E: gates/gate-09_multiplayer.md L709: "Nothing else limits when the holder strikes."
> E: gates/gate-09_multiplayer.md L567: "Nothing one side pays can burn a token the other side holds."
> E: gates/gate-09_multiplayer.md L154: "time spent inside a story mission or open story content, where no raid can reach the bearer (A6), does not count, so story content is no shelter"
> E: gates/gate-09_multiplayer.md L528: "It cannot be run out by playing in other worlds or staying away; it runs out only by play."
> E: gates/gate-09_multiplayer.md L156: "An exposed player who stops playing is not exposed (offline bases face no PvP, ED-164), and their window does not run down: it waits for them."
> E: gates/gate-09_multiplayer.md L432: "So invaders cannot ratchet an area toward Militarized faster than it cools (a3 M-8); the host's own crimes are not limited."
> E: gates/gate-09_multiplayer.md L439: "counts only the host's and NPCs' crimes; a visitor's crime, a robbery included, never restarts it"
> E: gates/gate-09_multiplayer.md L435: "Any further store a visitor robs in that area that week locks down instead"
> E: gates/gate-09_multiplayer.md L491: "Nobody is wiped out in a night."
> E: gates/gate-09_multiplayer.md L490: "it is repaired at Gate 4's repair prices, and the repair bill counts on the owner's outbound meter (W1)"
> E: gates/gate-09_multiplayer.md L677: "1 turf raid per target per real day; 2 feud raids per pair per real day; 1 NPC attack per base per real day"
> E: gates/gate-09_multiplayer.md L682: "Ranks within 2 or Notoriety within 1 (ED-092); outside it, half share"

**ED-202's invariant holds.** Anything a world gains because another player took part is an entry. The entry passes the receiver's inbound meter and the loser's outbound meter, both keyed to Gate 4 C's effective stage. A later gate may add a row to the catalogue but never an exemption. The only exemptions are X1, the return of one's own, and X19.

**J8 is quoted exactly.** The row copies Gate 4 J8 word for word. Each cap is 10% of Gate 4 C's lowest-style hourly income at that stage, rounded down:

| Stage | 10% of the hour | Cap |
| --- | --- | --- |
| S1 | $10.9k | $10k |
| S2 | $85k | $85k |
| S3 | $405k | $400k |
| S4 | $960k | $950k |

The meters are two and four hours of the same rates, rounded down the same way:

| Stage | Inbound: 2 hours | Inbound meter | Outbound: 4 hours | Outbound meter |
| --- | --- | --- | --- | --- |
| S1 | $218k | $200k | $436k | $400k |
| S2 | $1.7M | $1.7M | $3.4M | $3.4M |
| S3 | $8.1M | $8M | $16.2M | $16M |
| S4 | $19.2M | $19M | $38.4M | $38M |

Every J8 fee sits inside the cap for the target's effective stage. The sit-down, the ransom and the floor plan are priced on their own (L118). The brief says not to hold those prices against J8.

**The holder times the strike.** The Grudge has no timer, and nothing the other side does or pays can burn it. Its one narrowing, online targets only, is listed under ED-204, and nothing else limits when the holder strikes. Only a token's holder can end their own side of a feud (L563).

**Playing elsewhere cannot run out a Return Address.**
- It lasts 72 hours of the bearer's own online time. The bearer is online only while their own world is running (A4).
- It starts when the result has been applied in both worlds.
- Story content does not count, so it is no shelter (L154).
- It waits while the bearer is offline.
- Time spent visiting other worlds does not count, so playing there cannot run it out (L528).

**ED-202's harms are bounded.**
- A raid takes at most 25% of the safe, 5% less per vault floor, and never less than 10% (L491).
- Every loss passes the outbound meter, repair bills included (W1).
- Once that meter is full, equipment is knocked out, not broken, and henchmen are downed, not killed (L78, L490).
- Invaders' crimes count at half weight, and invaders hold at most one Crime Level step per area.
- Visitors' crimes never restart C.13's cooling, so invaders cannot ratchet an area.
- Visitors move at most one store per area per week.
- E3 sets daily raid limits, and F4 sets the rank band and the bully cut.

The only gap left is M-1: visiting competitors and sponsor challengers.

**The attacks the brief names.**
1. **An alternate account.**
   - One inbound meter on the receiving world caps every alternate account together (L166).
   - Linked accounts and friends are a pair, and every entry between a pair is void (L84).
   - An alt that robs the host's stores leaves the host $0, because the take goes back to the till (L767, L63).
2. **A staged trigger, then quit.** A quit inside 3 minutes is no contest (L82). After that, the quitter counts as killed and takes nothing (L127), and a store take goes back to its source (L438). M-13 corrects K's wording on this case.
3. **Absence or reload.** The save rolls, so there is no earlier save to go back to (L170). Exposure windows count online hours and wait for the player (L156). Offline bases face no PvP (L138).
4. **Host and visitor swapped.** The meters bind whichever world an entry lands in, the host's own included (L62). NPC takes go back to their source and the host's own goods go back to the host (L63, L64). Swapping roles therefore moves nothing past the meters.
5. **Buying a right off.** Nothing one side pays can burn the other side's token (L567, L643). The sit-down is a sink paid in the payer's own world, so it makes no entry (L566).

Evidence for the attacks:
> E: gates/gate-09_multiplayer.md L166: "the inbound meter on the receiving world, so any number of alternate accounts share one cap"
> E: gates/gate-09_multiplayer.md L84: "Between a pair, every entry except X1 is"
> E: gates/gate-09_multiplayer.md L767: "an alt robs at Gate 4 A01's rate (about $150k an hour at S1, three quarters of the S1 inbound meter)"
> E: gates/gate-09_multiplayer.md L82: "A visitor who quits before that has caused no contest"
> E: gates/gate-09_multiplayer.md L127: "an invader or raider who quits counts as killed: they drop a Calling Card (F1) and take nothing"
> E: gates/gate-09_multiplayer.md L170: "There is no earlier save to return to, so"
> E: gates/gate-09_multiplayer.md L62: "This holds whoever pays the entry (the other player, an event's pot or the game itself) and whichever world it lands in, the host's own included."
> E: gates/gate-09_multiplayer.md L643: "the Grudge never expires, only you can let it go, and nobody can buy it off"
> E: gates/gate-09_multiplayer.md L566: "by its own effective stage, clean or dirty, a sink paid in the payer's own world, so no entry is made"

### Criterion (4)
Met: yes
> E: 01_roadmap.md L101: "(4) Whether the Men In Suits or the sci-fi factions are joinable (XQ-16) is answered or carried."
> E: gates/gate-09_multiplayer.md L381: "(XQ-16; ED-016: contracts only at first, with joining held for a later idea session, because their specs, Gate 21, do not exist yet)"
> E: gates/gate-09_multiplayer.md L381: "This is carried, not decided again, and stays on Rachel's veto list."
> E: gates/gate-01_sandbox_baseline.md L349: "Troop 66 never (D-61). For the science-fiction factions this program departs from"
> E: gates/gate-09_multiplayer.md L751: "the sci-fi factions and the Men In Suits are not joinable; Troop 66 never"
> E: gates/gate-09_multiplayer.md L703: "May players join the Velvet Syndicate (Rachel's"

The question is carried, which the criterion allows. D1 follows XQ-16's working answer and ED-016 (contracts only for now; joining waits for Gate 21's specs) and does not decide it again. Troop 66 is never joinable (D-61).

Separately, J puts a question to Rachel: may players join the Velvet Syndicate? The working assumption is yes, as a syndicate (L379; L703).

### Criterion (5)
Met: yes
> E: 01_roadmap.md L101: "(5) Hosted competitions list their broadcast moments (C0 j)."
> E: gates/gate-09_multiplayer.md L599: "hosted event, public or private, and every sponsor challenge runs the broadcast (XD-05: every competition carries it)"
> E: gates/gate-09_multiplayer.md L603: "Each competitor's walk-in or roll-in, with their gang colours, title, record and Notoriety on screen; camera flashes"
> E: gates/gate-09_multiplayer.md L604: "The pot, the buy-ins, any pink slip or trophy on the line, and the bracket; a sponsor challenge's fee and Bates's banner"
> E: gates/gate-09_multiplayer.md L605: "past meetings, an open feud (Feud Heat, F3), a gang war, a sponsor challenger's callout"
> E: gates/gate-09_multiplayer.md L606: "every lead change, knockout or finish line is replayed from two angles"
> E: gates/gate-09_multiplayer.md L607: "Cheers on a big play, boos on a foul or a dodge, chants for the home favourite, flashes at the finish"
> E: gates/gate-09_multiplayer.md L739: "G3's moments and G4's callout become the broadcast template"

G3 lists all five of XD-05's moments: the entrance, the stakes shown, what the commentators talk about, the crowd's cues and the plays worth a replay. It adds the result. Every hosted event, public or private, and every sponsor challenge runs the broadcast. Each game's spec gate adds its own plays, and Gate 74 turns the list into the template.

### Criterion (6)
Met: yes
> E: 01_roadmap.md L101: "(6) The sponsor challenge's reach across worlds and the host's revenge follow XQ-27 to XQ-29."
> E: 04_decisions_log.md L39: "The challenged player's world: the challenger joins it as a guest under C.2's invasion rules"
> E: 04_decisions_log.md L40: "The challenged player, in whose world the event runs. The broadcast's announcer plays along (Gate 74)"
> E: 04_decisions_log.md L41: "A one-off: after the event the host gets a short window to invade the challenger once, without the clue trail of a feud"
> E: gates/gate-09_multiplayer.md L618: "The challenged player is the host. The challenger gets the broadcast's"
> E: gates/gate-09_multiplayer.md L617: "a challenge against an NPC champion runs in the challenger's own world, at that champion's event there"
> E: gates/gate-09_multiplayer.md L615: "The challenger pays Bates Gate 4 E3's fee (SC1 $250k, SC2 $1M, SC3 $5M against a player; half against an NPC champion), clean cash, from their own safe (X12). Bates keeps it, win or lose."
> E: gates/gate-04_economy_model.md L256: "the challenged player is the host the challenger trolls, and the host's revenge is a one-off invasion"
> E: gates/gate-09_multiplayer.md L629: "No Calling Card is dropped and no feud starts (ED-029); a feud starts only if either side then invades the other again (C.4)."
> E: gates/gate-09_multiplayer.md L626: "It never lands in a story mission (B1); if the challenger is in one, the revenge waits until it ends."
> E: gates/gate-09_multiplayer.md L631: "If the host never came online, the revenge lapses with no mark."
> E: gates/gate-09_multiplayer.md L710: "reaches public events only (G4), because a private event cannot be found (ED-172)."

G4 and G5 follow XQ-27 to XQ-29 and ED-027 to ED-029:
- The challenger joins the challenged player's world as a guest under C.2's invasion rules.
- The challenged player is the host.
- The host's revenge is a one-off invasion with no clue trail. It drops no Calling Card and starts no feud.

Other points:
- A challenge against an NPC champion runs in the challenger's own world, because no other world exists to run it in.
- The fee is Gate 4 E3's.
- The revenge waits until a story mission ends. It lapses if the host never comes online, which the brief says not to hold.
- The narrowing of XD-05 to public events is listed under ED-204 (L710).

### C0 (a)
Met: yes
> E: 01_roadmap.md L27: "Every activity or system the gate specifies meets the depth standard (program R-4)"
> E: 04_decisions_log.md L241: "covers what Gate 9 itself specifies (visits, saves, co-op, offline play, hosting)"
> E: gates/gate-09_multiplayer.md L754: "(a) per ED-205, what this gate itself specifies (visits, saves, co-op, offline play, hosting) is specified here"
> E: gates/gate-09_multiplayer.md L357: "At the end the host sets each guest's share of the haul, from 0 to an equal share; the default is equal shares."
> E: gates/gate-09_multiplayer.md L363: "A downed player (Gate 7 B2: 30 seconds) can be lifted by any crew member, guest or host."
> E: gates/gate-09_multiplayer.md L124: "Deferred to Gate 46, bound by these rules: the poster pays the reward into escrow from their own safe when they post (X13)"

ED-205 reads C0 (a), for this gate, as covering what Gate 9 itself specifies. Each of these is concrete:
- visits and the meters (A1 to A3);
- saves (A5);
- offline play (A4);
- co-op, with crew size, the split, revives and ring-for-help (C);
- hosting (G1 to G3).

Deferred depth is bound by rules: bounties go to Gate 46 and store relocation to Gate 36. The brief says not to hold deferred depth. O-3 suggests layer lines.

### C0 (b)
Met: yes
> E: 01_roadmap.md L28: "Nothing contradicts story canon, Rachel's rulings (program section 7 and R-3), the map program's passed gates or adopted MI ideas, or a passed gate of this program, without an entry in the conflict register."
> E: sources/gdd/appendix_c_rough_concepts_v2_12.md L105: "Police stay as AI (F.B.P.D., the Loose Cannon Precinct) and play no invader role."
> E: gates/gate-09_multiplayer.md L430: "they answer crimes in the host's world, against the crew and the invader alike"
> E: gates/gate-09_multiplayer.md L38: "no story line in the host's world names, greets or describes a visitor"
> E: gates/gate-08_era_line.md L194: "A raid (Gate 9) can deface it (a scorch and a spray tag that stays until the player pays $10k to restore it) but never take it."
> E: working/conflict_register.md L12: "the head is never in the player's inventory from Day 1 on (hold, wall, delivery)"
> E: gates/gate-09_multiplayer.md L715: "A visitor's death costs narrow Gate 7 B4 (A3; XF-577); a visitor's visit loot is never left"
> E: 02_findings_ledger.md L603: "a visitor's visit loot is never dropped for pickup: NPC takes return to their source, the host's own goods to the host"
> E: gates/gate-09_multiplayer.md L713: "The binding rule is Gate 9's acceptance 3 as ED-202 reads it (no loss another player can sustain without limit)."

What holds:
- Police stay AI (R-3; C.2's v2.8 note).
- Story missions are never invaded, the revenge included (L162, L626).
- No story line names a visitor.
- The Krane's head can be defaced but never taken (Gate 8 L194; Gate 9 E2; the conflict register).
- Troop 66 is never drawn in.
- Each change to a passed gate is listed (L715) with its XF row. The Gate 7 B4 narrowing is XF-597.
- Each narrowing of Rachel's words quotes the words, names its binding rule and is the least narrowing that serves it (ED-204; L708 to L713).

The record gaps are M-5 (stale decision rows), M-6 (Gate 7's raid deaths) and M-7 (Gate 10's PENDING values).

### C0 (c)
Met: yes
> E: 01_roadmap.md L29: "Every GDD item it touches carries its DOC-04 19.4 row and era, and nothing above the Era 1 line (DOC-04 19.1) is shown in Era 1."
> E: gates/gate-09_multiplayer.md L162: "Era 1 and the postgame are single-player: no co-op, no invasions, no visits"
> E: gates/gate-08_era_line.md L161: "Joining a street crew; C.2's invasions start for missions the player takes from then"
> E: gates/gate-08_era_line.md L348: "C.2 Rival gang invasions | Nothing | Nothing | D1: with gang rank 1"
> E: gates/gate-09_multiplayer.md L754: "(c) all Era 2, from Day 1 (A6)."

B2 works from Gate 1's register, whose rows carry their DOC-04 19.4 row and era, so every GDD item Gate 9 touches carries them too.

All of Gate 9 is Era 2, from Day 1. Era 1 and the postgame are single-player, and the Era 1 exceptions (Gate 8 A6) are solo. This matches Gate 8's door: invasions open at gang rank 1, when the player joins a street crew. M-14 notes a citation slip at L162.

### C0 (d)
Met: yes
> E: 01_roadmap.md L30: "Its numbers add up and match the economy model (Gate 4, then Gate 92)"
> E: gates/gate-09_multiplayer.md L118: "$10k (S1: $109k an hour), $85k (S2: $850k), $400k (S3: $4.05M), $950k (S4: $9.6M)"
> E: gates/gate-04_economy_model.md L157: "A13 30%, A12 20%, A15 20%, A16 20%, A03 10% | $109k"
> E: gates/gate-09_multiplayer.md L615: "The challenger pays Bates Gate 4 E3's fee (SC1 $250k, SC2 $1M, SC3 $5M against a player; half against an NPC champion), clean cash, from their own safe (X12). Bates keeps it, win or lose."
> E: gates/gate-04_economy_model.md L248: "Pay the event's sponsor, Bates Pharmaceuticals, to challenge a competitor mid-event. Clean cash only."
> E: gates/gate-04_economy_model.md L113: "| A01 | Robbery: stores, banks, armoured cars | C.13; GDD s4, s5 | Pays dirty | $150k"
> E: gates/gate-09_multiplayer.md L767: "an alt robs at Gate 4 A01's rate (about $150k an hour at S1, three quarters of the S1 inbound meter)"
> E: gates/gate-09_multiplayer.md L578: "It is paid to the harvester at 30% to 60% of new (Gate 4 F094) when the hold ends, against the room reserved at the cut; nothing is paid before."
> E: gates/gate-09_multiplayer.md L754: "(d) every J8 fee (tribute, the turf tax, Lo Pike's tip, protection, hitmen) sits inside the J8 cap for the target's effective stage"
> E: gates/gate-09_multiplayer.md L116: "the stage set by net worth (cash plus holdings at their purchase price: S1 to $5M, S2 to $50M, S3 to $500M, S4 above)"

The arithmetic adds up (see Criterion (3)):
- The J8 caps and both meters come from Gate 4 C's rates and round down consistently.
- The sponsor fees are Gate 4 E3's.
- K's $150k an hour is Gate 4 A01's rate, three quarters of the $200k S1 meter.
- The harvest pays Gate 4 F094's band.
- The raid loss cap is C.3's 25%, less 5% per vault floor, never below 10%.
- The stage ladder follows Gate 4 (L116; Gate 4 L107).

M-12 asks how a trophy is handled when it is worth more Ledger points than the weekly room.

### C0 (e)
Met: yes
> E: 01_roadmap.md L31: "Every new name passes the naming bible (Gate 3)"
> E: 01_roadmap.md L31: "every name that the critic believes is a real trademark, model name, catchphrase or franchise look is Required (R-5)."
> E: gates/gate-09_multiplayer.md L525: "The token version 3 called the Vendetta is renamed the"

Version 4 dropped "Vendetta", because the word names a feature of a patented nemesis system. The gate cites report_outside section 4 for this; I did not read that report.

The new names are plain English words or phrases: Grudge, Grudge Book, Return Address, visit loot and "Colours at the gate". I do not believe any of them is a real trademark, model name, catchphrase or franchise look in games. O-5 notes a near-hit in another trade. I read Gate 3 only in part.

### C0 (f)
Met: yes
> E: 00_program.md L40: "No harm to minors anywhere, and nothing on Stein Island shows or implies it."
> E: gates/gate-09_multiplayer.md L754: "(f) R-8: no minor or scout is a target, guest, captive or harvest."
> E: gates/gate-09_multiplayer.md L580: "from Troop 66, a minor or a civilian (SB-011's canon check)"
> E: gates/gate-09_multiplayer.md L569: "A feud never drags in Troop 66 (D-61)."
> E: gates/gate-09_multiplayer.md L511: "Henchmen are never captured (they die, Gate 7). Followers are never captured: Brain-Link reboots them (Gate 7 C5)."

R-8 holds:
- No minor or scout is ever a target, guest, captive or harvest.
- Harvesting excludes Troop 66, minors and civilians (F7, with SB-011's canon check).
- A feud never draws in Troop 66.
- Henchmen and followers are never captured (E4).

### C0 (g)
Met: yes
> E: 01_roadmap.md L33: "Every adopted sandbox idea (SB-nnn) whose"
> E: gates/gate-01_sandbox_baseline.md L483: "| MI-118 | The Drops | Invasion drop points | 9 |"
> E: sources/map/map_idea_ledger.md L198: "| MI-118 | The Drops | Yes, Maybe, Yes | Adopted |"
> E: gates/gate-09_multiplayer.md L717: "MI-118 lands here (Gate 1 E) and is carried with all three critics' Fix lines (D4)."
> E: sources/map/map_idea_ledger.md L1943: "add drops for the Crown, Kuro-Kai and street crews"
> E: gates/gate-09_multiplayer.md L449: "(Critic A's and C's Fix), so its two approaches hold"
> E: gates/gate-09_multiplayer.md L457: "Every drop keeps MI-118's canon check: not on L5, FG-55, Pier 7 or any seal site."
> E: gates/gate-09_multiplayer.md L717: "MI-119 (the throne houses) and MI-120 (the Cold Trail) were both declined by the map's critics."
> E: gates/gate-09_multiplayer.md L717: "SB-011 is carried for its multiplayer part (F7) and lands at Gate 31."

MI-118 is the adopted map idea that Gate 1 section E lands here. It is carried with all three critics' Fix lines:
- drops for every gang;
- a fixed bay for the Bratva meat truck, so its two approaches hold;
- the canon check.

The map thread sites one drop per gang (XQ-45). MI-119 and MI-120 were declined, and the gate does not use them. SB-011 is carried for its multiplayer part and lands at Gate 31.

### C0 (h)
Met: yes
> E: 01_roadmap.md L34: "Everything waiting on Rachel, the story thread or the map thread is marked so and is not presented as decided."
> E: CROSS_THREAD_QUESTIONS.md L15: "| XQ-44 | Story | Gate 9's first gang question"
> E: CROSS_THREAD_QUESTIONS.md L16: "| XQ-45 | Map | Gate 9's second gang question (each street gang's corner and drop)"
> E: gates/gate-09_multiplayer.md L703: "May players join the Velvet Syndicate (Rachel's"
> E: gates/gate-09_multiplayer.md L704: "Yes; the map thread sites each gang's corner and drop (D4)"
> E: gates/gate-09_multiplayer.md L513: "the loss cap (E2) still binds, and this stays on Rachel's veto list."
> E: gates/gate-09_multiplayer.md L754: "(h) XQ-44 and XQ-45 pending."

XQ-44 (to the story thread) and XQ-45 (to the map thread) are open in the cross-thread file. J shows them as questions with working assumptions, not as decisions.

J also puts the Velvet Syndicate question to Rachel. Rachel's veto list (L706) carries the calls she may overturn: ED-016 (carried), ED-164 and the sponsor-challenge narrowing. The exposure of a rich safe to a Small-base raider also stays on that list (L513).

### C0 (i)
Met: yes
> E: 01_roadmap.md L38: "Every passed gate it touches still stands, and every source it cites is at its current version, or is marked pending (R-9)."
> E: gates/gate-09_multiplayer.md L754: "(i) the R-9 sources are listed."
> E: gates/gate-09_multiplayer.md L23: "The decisions log (ED-001 to ED-201), the conflict register (XC-01 to XC-09) and the findings ledger (to XF-575)."
> E: gates/gate-10_item_database.md L37: "Two values wait for it as PENDING: TRP's"

Passed gates 1 to 8 and 10 still stand (see "Earlier passed gates still stand"). The sources Gate 9 cites are the versions in the repository at this commit: Appendix C v2.12, the story directions b11, the map ledger, the decisions log and the findings ledger.

There are two record points. The sources list has stale ranges and no entry for version 6 (M-14). Gate 10's two PENDING values still wait on this gate (M-7).

### C0 (j)
Met: yes
> E: 01_roadmap.md L35: "Every activity that has a reference Rachel named (program R-5) states how it delivers that feel."
> E: sources/map/map_00_program.md L126: "if you choose not to invade, it will be unlikely that they will find you again in a random invasion, similar to souls like games"
> E: gates/gate-09_multiplayer.md L640: "uninvited, with a short warning (D2; E2)"
> E: gates/gate-09_multiplayer.md L643: "the Grudge never expires, only you can let it go, and nobody can buy it off"
> E: gates/gate-09_multiplayer.md L645: "(F6: don't answer, and you are 30 days apart, then rare)"
> E: gates/gate-09_multiplayer.md L599: "hosted event, public or private, and every sponsor challenge runs the broadcast (XD-05: every competition carries it)"

Rachel named a souls-like feel (MD-03; C.3), and H states how the gate delivers it:
- The invader comes uninvited, with a short warning.
- A death leaves a mark that the other side holds.
- The Grudge belongs to its holder alone and never expires.
- Not answering parts the two players: 30 days apart, then rare, as MD-03 asks.

Every competition carries the broadcast (see Criterion (5)).

### C0 (k)
Met: yes
> E: 01_roadmap.md L37: "Every game or system in which Troop 66 appears follows XQ-11's answer, or its working assumption until Rachel rules."
> E: sources/story/pending_directions_b11.md L16: "but you cannot recruit them, or partner with them in any missions"
> E: gates/gate-09_multiplayer.md L751: "the sci-fi factions and the Men In Suits are not joinable; Troop 66 never"
> E: gates/gate-09_multiplayer.md L569: "A feud never drags in Troop 66 (D-61)."
> E: gates/gate-09_multiplayer.md L754: "(k) Troop 66 follows XQ-11"

Troop 66 appears only where it is kept out. It is never joinable, never drawn into a feud and never a harvest (F7). This follows XQ-11 and D-61.

### C0 (l)
Met: yes
> E: 01_roadmap.md L36: "Any preparation loop (garage work, restoration, base fit-outs, handloading) states the strategy"
> E: gates/gate-09_multiplayer.md L754: "(l) no chores: ring-for-help, hosting and the revenge are choices."
> E: gates/gate-09_multiplayer.md L368: "a phone on the wall of any Alibi lobby (E rank is enough, ED-070) posts the job to players who have set themselves"
> E: gates/gate-09_multiplayer.md L137: "Everything else, Tier I and II bosses included, is soloable with henchmen."

The gate adds no preparation loop and no upkeep:
- Co-op is optional. Everything except the top-tier bosses is soloable with henchmen.
- Ring-for-help, hosting and the revenge are all choices.
- Nothing has to be tended: the Grudge has no timer, and exposure windows count play.

### Required corrections
None.

Every point on the brief's hold list holds:
- ED-202's invariant;
- J8, quoted exactly, with every cap keyed to Gate 4 C;
- the holder timing the strike;
- a Return Address that playing elsewhere cannot run out;
- ED-202's harms, with the Crime Level bounded for every invader (M-1 covers what is left);
- canon and R-8;
- the passed gates;
- acceptance 1, 2, 4, 5 and 6.

No finding below rests on anything the brief says not to hold.

### Minor findings
**M-1. The Crime Level cap names invaders only.**
> E: gates/gate-09_multiplayer.md L36: "(co-op, a hosted competition, a sponsor challenge) or an"
> E: gates/gate-09_multiplayer.md L36: "(an invasion, a raid, a feud round). There is no shared server city."
> E: gates/gate-09_multiplayer.md L281: "C.13 rises in the host's city for every crime done there, by host, guests and invaders"
> E: gates/gate-09_multiplayer.md L432: "an area already carrying an invader-added step takes no more from invaders until C.13's weekly cooling has removed it"
> E: gates/gate-09_multiplayer.md L434: "(an invader, a raider, a Grudge holder, a revenge invader or a visiting competitor; not a co-op guest, whose crimes are the crew's and the host's)"
> E: gates/gate-09_multiplayer.md L614: "A private event is never listed: a host who wants no challengers runs it private."
> E: gates/gate-09_multiplayer.md L731: "invaders' Crime Level step per area (D4)"

A1 counts raids and feud rounds as invasions, so D4's half weight and one-step cap cover raiders and Grudge holders. A visiting competitor or a sponsor challenger, though, is a guest, and XG-085 counts guests' crimes in full. D4's store rule already treats a visiting competitor as a visitor (L434; attempt 5's M-11). The Crime Level rule does not.

I sorted this Minor; it does not reach the brief's hold line on a Crime Level ratchet:
- The exposure needs a public event that the host chooses to hold. A private event can be neither found nor challenged (L599, L614).
- The rise cools weekly, and visitors cannot restart the cooling (L439).
- Attempt 5 sorted the same visitor class, for the store rule, as Minor.

Fix: apply L432's half weight and one-step cap to every visitor in L434's list. Say so in XG-085's row and in the links row for Gates 35 to 46 (L731).

**M-2. The Calling Card and visit loot.**
> E: gates/gate-09_multiplayer.md L62: "Anything a visitor picks up in the host's world that is not an entry is"
> E: gates/gate-09_multiplayer.md L120: "is a clue, not an entry: whoever picks it up, guest or host, holds it with their character (A2)"

A guest who picks up a Calling Card in the host's world has picked up something that is not an entry. Read literally, A3 makes the card visit loot, which goes back when the visit ends. F1 keeps it with the guest's character, and F1 is clearly what is meant.

Fix: in A3, carve the Calling Card, and anything else A2 puts in the character column, out of visit loot.

**M-3. Vehicles a visitor takes.**
> E: gates/gate-09_multiplayer.md L62: "it cannot be dropped, given, traded or stored there, and when the visit ends, or the visitor dies for the last time, it goes back to where it came from"
> E: gates/gate-09_multiplayer.md L438: "it goes back to the till, vault or truck it came from. It never reaches the host, the host's crew or another visitor"

Visit loot is what a visitor picks up. A visitor drives, rather than picks up, an NPC car they steal or a hijacked armoured car with its cargo aboard. Nothing says such a vehicle goes back, so a visitor could leave one where the host can take it. The harm is bounded: the host could take the same NPC vehicle himself, and he would rob the cargo in his own name.

Fix: say that any vehicle a visitor takes is visit loot and returns to its source when the visit ends. Hand the rule to Gates 40 and 44.

**M-4. The invader's gang car.**
> E: gates/gate-09_multiplayer.md L56: "A visitor's own vehicle comes only as a competition's entry or a pink-slip stake (G2), or as an invader's gang car (D4)."
> E: sources/gdd/appendix_c_rough_concepts_v2_12.md L153: "Invade on your gang's turf only, a starter gang car"

A3 calls the gang car the visitor's own vehicle, while C.2 issues it as a starter gang car. The gate never says what happens if the crew takes or wrecks it: whether that makes an entry, counts as W1, or does neither.

Fix: say whose car it is and name its row, or say that taking or wrecking it makes no entry.

**M-5. Four decision rows are stale.**
> E: 04_decisions_log.md L209: "A visitor who quits, disconnects or reloads mid-visit counts as killed: they go home, drop what they carry in the host's world, and an invader drops a Calling Card"
> E: 04_decisions_log.md L199: "anything else carried at the end goes back to the host's world"
> E: 04_decisions_log.md L242: "the only exemptions are X1 and the return of the receiver's own"
> E: 04_decisions_log.md L245: "invaders together hold at most one Crime Level step per district until C.13's weekly cooling removes it"

- ED-173 still says a quitter drops what they carry. In version 6 it goes back as visit loot.
- ED-163 still sends anything else carried to the host's world.
- ED-206 leaves out X19.
- ED-209 says district where D4 says area (the map's MA codes).

Fix: amend all four rows to match A3 and D4.

**M-6. Gate 7's raid deaths change without a ledger entry.**
> E: gates/gate-07_player_in_era2.md L291: "Henchmen downed in the raid die"
> E: gates/gate-09_multiplayer.md L78: "equipment is knocked out, not broken, and henchmen are downed, not killed"

Once the owner's outbound meter is full, Gate 9 keeps raid henchmen alive, where Gate 7 says they die. The change is right under ED-202. But L715's list of changes to passed gates has no row for it, and the findings ledger has no XF entry.

Fix: add both.

**M-7. Gate 10's PENDING values have no answer.**
> E: gates/gate-10_item_database.md L37: "Two values wait for it as PENDING: TRP's"
> E: gates/gate-10_item_database.md L323: "hq_bound (Yes or No; the multiplayer gate's to rule, PENDING until it passes)"
> E: gates/gate-09_multiplayer.md L490: "Garage vehicles and the sneaker wall are HQ-bound (A2): wrecked at most, never taken."

Gate 10, a passed gate, waits on this gate for two values: TRP's hq_bound, and any extra rules for CON.PPC. Gate 9 implies most of the hq_bound answer: a raider may take a boss head mount (X14) but never the Krane's head. But it does not state either value and says nothing of full-body mounts (C.14). Gate 9 never mentions Gate 10, and its links table has no Gate 10 row.

Fix:
- Give hq_bound for each kind of trophy, full-body mounts included.
- Say whether CON.PPC needs extra rules.
- Add a Gate 10 row to the links table.

**M-8. T2b is not placed.**
> E: gates/gate-05_progression_framework.md L83: "Rep with gangs you are not in"
> E: gates/gate-09_multiplayer.md L48: "Gate 5's character tracks: T1 Alibi standing, T2 gang Rep and rank, T3 Notoriety"

A2's split of character and world tracks names T2 but not T2b.

Fix: say that T2b travels with the character, as T2 does.

**M-9. A private event's players become a pair.**
> E: gates/gate-09_multiplayer.md L599: "A private event differs only in that it is"
> E: gates/gate-09_multiplayer.md L84: "if they have shared a crew, a party or a private event in the last"

Sharing a private event makes its players a pair, so pink slips and buy-ins between them are void. That is a real difference from a public event, but L599 says a private event differs only in being unlisted and unchallengeable.

Fix: say so in G3.

**M-10. Self-bets on a thrown match.**
> E: gates/gate-09_multiplayer.md L84: "so throwing a match to a friend pays nothing"
> E: gates/gate-04_economy_model.md L506: "and a bet is void (stake returned) if any opponent is in your crew or party"

Gate 4 I12 voids a self-bet only when an opponent is in your crew or party at the time. A pair made by the friends list or the seven-day rule can still throw a match, and the self-bet then pays up to one times the buy-in. The gain is bounded by I12's cap, by its odds priced on form, and by the inbound meter if the bet counts as an entry (L62).

Fix: either void I12's bet between a pair and log that change to Gate 4, or narrow L84's claim.

**M-11. W1's vehicle scope.**
> E: gates/gate-09_multiplayer.md L389: "held for the rest of the job only and returned at its end; if wrecked, it is W1"
> E: gates/gate-09_multiplayer.md L114: "Equipment wrecked, a car in the bay wrecked, the Krane's head defaced, and henchmen killed by a player"

A crew vehicle that the Velvet Syndicate seizes and then wrecks counts as W1. W1's row, though, names only a car in the bay.

Fix: widen W1 to any of the loser's vehicles that a visitor wrecks.

**M-12. A trophy can be worth more than the weekly room.**
> E: gates/gate-09_multiplayer.md L73: "Notoriety points from certified taken trophies (T10)"
> E: gates/gate-05_progression_framework.md L130: "a Tier I or II boss, 2; a Tier III boss, 3; Kuthulu, 5"
> E: gates/gate-09_multiplayer.md L78: "An entry the game mints that does not fit the receiver's room is not paid."

The room is 2 points a week at every stage. A taken Tier III head is worth 3 Ledger points, and Kuthulu's head is worth 5. Under L78, a minted entry that does not fit is not paid.

Fix: say whether such a trophy's points are cut to the room or not counted at all, and whether the trophy itself can still be taken.

**M-13. K's staged-quit cell overclaims.**
> E: gates/gate-09_multiplayer.md L761: "No contest, no pay; the quitter drops a card"
> E: gates/gate-09_multiplayer.md L82: "A visitor who quits before that has caused no contest"

An invader who stays past 3 minutes and then quits has caused a contest and counts as killed (L127). The crew's bonuses and Rep are then paid, inside the meters.

Fix: the cell should read "before 3 minutes: no contest, no pay; after: counts as killed, and entries pass the meters".

**M-14. Citations and the sources list.**
> E: gates/gate-09_multiplayer.md L162: "Multiplayer of every kind starts on"
> E: gates/gate-08_era_line.md L146: "B3. Day 1 of the open city (ED-147)"
> E: gates/gate-08_era_line.md L348: "C.2 Rival gang invasions | Nothing | Nothing | D1: with gang rank 1"
> E: gates/gate-09_multiplayer.md L23: "The decisions log (ED-001 to ED-201), the conflict register (XC-01 to XC-09) and the findings ledger (to XF-575)."
> E: gates/gate-09_multiplayer.md L64: "the bag from the host's job, a host's item lifted but not carried out, a host's part not yet cut"
> E: gates/gate-09_multiplayer.md L579: "a visitor harvester who dies for the last time before the visit ends (the part returns to the host as visit loot, A3)"

- (a) L162 cites Gate 8 B3 for the words "with gang rank 1". B3 says invasions start when the player joins a street crew (Gate 8 L161). The quoted words are in Gate 8 C2's XG-074 row (L348).
- (b) The sources list runs the decisions log only to ED-201 and the findings ledger only to XF-575 (XF-581 for version 5). The gate cites ED-202 to ED-211, XF-596 and XF-597. The list has no version 6 entry naming attempt 5's findings, which L787 to L801 answer.
- (c) L64's "a host's part not yet cut" means the part F7 has already cut and the visitor is carrying (L579). Say "a host's part cut but not yet delivered".

### Optional
**O-1. The raid grace runs down a Return Address.**
> E: gates/gate-09_multiplayer.md L503: "A base's grace after any raid ends | 2 real hours"

If the bearer's base is in its 2-hour grace from another raid, those hours still count toward the 72, although no one can raid the base. Consider pausing the window during the grace.

**O-2. A host cannot remove a guest.**
> E: gates/gate-09_multiplayer.md L353: "The host picks the job, the split and when to leave."

The host can set a guest's share to 0 (L357) but cannot remove a guest from the job. A kick that ends the guest's visit, under the visit-loot rules, would help with strangers who answered ring-for-help.

**O-3. Layer lines for C0 (a).**
> E: 01_roadmap.md L27: "minute one, hour ten, hour fifty, customization, stakes, money, links, Era 1"

A short list of R-4 layers for co-op and hosting would make C0 (a) quicker to check.

**O-4. Ordinary death costs.**
> E: gates/gate-09_multiplayer.md L628: "If the host downs the challenger, the challenger bears Gate 7 B4's ordinary death costs"

The death costs a visitor causes sit outside the meters by design. One line in A3 saying that ordinary death costs are not entries would settle the point for later gates.

**O-5. Grudge.**
> E: gates/gate-09_multiplayer.md L525: "The token version 3 called the Vendetta is renamed the"

"Grudge" is a common word, but *The Grudge* is the title of a horror-film franchise. That is a near-hit in another trade; note it for Gate 95's sweep.

### Earlier passed gates still stand
> E: gates/gate-09_multiplayer.md L715: "Gate 5 C's default (the host's Notoriety for a crew) becomes the crew's highest member's (ED-166; XF-563)."
> E: gates/gate-05_progression_framework.md L158: "Gate 9 decides whose Notoriety counts for a crew. This gate's default is the host's."
> E: gates/gate-02_pillars_and_template.md L156: "Kept separate: a duel never starts a feud, as MI-181 states"
> E: gates/gate-04_economy_model.md L107: "A player whose net worth passes a threshold without owning that stage's holding earns at the highest stage whose holding they own."
> E: gates/gate-09_multiplayer.md L482: "an exception to Gate 4 I9 that C.4 asks for (XF-567)"
> E: gates/gate-06_stats_kit_rating.md L85: "C.1 Five brackets per game"
> E: gates/gate-09_multiplayer.md L588: "they pick the bracket (T1 to T5), the buy-in from Gate 4's band for that game"
> E: gates/gate-08_era_line.md L194: "A raid (Gate 9) can deface it (a scorch and a spray tag that stays until the player pays $10k to restore it) but never take it."
> E: gates/gate-10_item_database.md L323: "hq_bound (Yes or No; the multiplayer gate's to rule, PENDING until it passes)"

- **Gate 1:** the register, the XQ answers and section E's landing are kept.
- **Gate 2:** the template field is filled, and "a duel never starts a feud" agrees with G5.
- **Gate 3:** Gate 9 adds names but changes nothing in the naming bible. I read it only in part.
- **Gate 4:** J8, C, E3, F094 and I2 to I14 are used as written.
  - The bully cut's exception to I9 is logged (XF-567).
  - The island base counts as H3 until Gate 89 places it (XF-578).
  - M-10 is about L84's claim, not a change to I12.
- **Gate 5:**
  - The crew's Notoriety default changes, as Gate 5 asked (XF-563).
  - The changes to the season clocks and to T15 are logged (XF-564, XF-566).
  - ED-092 and ED-105 now read effective rank (XF-596).
- **Gate 6:** the five brackets are used.
- **Gate 7:** the B4 narrowing is logged (XF-577, XF-597). The change to raid deaths is not (M-6).
- **Gate 8:** the Day 1 door and the Krane's head both hold.
- **Gate 10:** it still stands, with its two values PENDING on this gate (M-7).

No passed gate is broken.

### What I read
I read only the checkout at the reviewed commit.

**era2-sandbox files:**
- gates/gate-09_multiplayer.md: all of version 6.
- reviews/gate-09/brief_a6.md and PATHS_IN_THIS_REPO.md.
- 01_roadmap.md: C0 and Gate 9's entry.
- 00_program.md: R-3, R-8, R-10, section 3 and XD-06's sorting test.
- 04_decisions_log.md: ED-016, ED-027 to ED-029, ED-073, ED-092, ED-105, ED-163 to ED-173 and ED-202 to ED-211.
- 02_findings_ledger.md: XF-563 to XF-597.
- 03_audit_log.md: the attempt 5 row.
- CROSS_THREAD_QUESTIONS.md.
- working/conflict_register.md and working/story_answers_2026-12-08b.md.
- working/doc04_rev230/part3_sections_17_to_22.md: the Gate 9 and Gate 10 parts.
- reviews/gate-09/findings_a4.md and findings_a5.md: the Required and Minor lists and the fix points.
- reviews/gate-09/research/report_criteria.md.
- tools/check_gates.py.

**Passed gates, in the parts Gate 9 touches:**
- Gate 1: the register, the XQ rows and section E.
- Gate 2: the template and the duel rule.
- Gate 4: the stage rule, C, E3, F093 to F094, I2 to I14 and J8.
- Gate 5: the tracks, Notoriety, the Ledger weights and the hand-offs to Gate 9.
- Gate 6: C.1.
- Gate 7: B2, B4, C5 to C7, the raid rule and section F.
- Gate 8: B3, C2 and the Krane's head.
- Gate 10: the PENDING values and the TRP fields.

**Sources:**
- Appendix C v2.12: C.2, C.3, C.4, C.13, C.14 and C.16.
- sources/story/pending_directions_b11.md: D-60 to D-66.
- sources/story/story_plan_doc/canon_baseline.md.
- sources/map/map_00_program.md: MD-03.
- sources/map/map_idea_ledger.md: MI-118 to MI-120 and the critics' votes.

**Not read:**
- the live story-plan Claude Doc. I did not open it; I used the exports in sources/story/story_plan_doc/ and the DOC-04 rev 230 extracts instead.
- the GDD PDF.
- attempts 1 to 3's findings and briefs a1 to a5.
- the research reports other than report_criteria: the outside, pattern and idea reports.
- most of Gate 3 and Gate 6.
- Gate 11, the map gates and the vehicle roster.
- DOC-04 section 16 in detail.

### Earlier attempts' findings, re-checked
**Attempt 5's R-1 is fixed on all five points** (findings_a5 L227 to L232):
1. There is one rule, visit loot, in A3 (L62 to L64).
2. A3, the death rule (L133) and D4 (L438) agree.
3. The narrowing of Gate 7 B4 is logged as XF-597.
4. ED-210 is amended and XF-581 is updated.
5. K's host-side row tests money and progression under the alt and swap attacks. In money, $150k an hour at S1 against a $200k meter, the host collects $0.

> E: reviews/gate-09/findings_a5.md L228: "One rule for anything a visitor takes from an NPC source in the host's world"
> E: gates/gate-09_multiplayer.md L63: "it returns to that source, which stands restocked as it was before the visit"
> E: gates/gate-09_multiplayer.md L133: "a bag from the host's job drops where they fell for the crew to recover; anything else of the host's goes back to the host"
> E: gates/gate-09_multiplayer.md L438: "it goes back to the till, vault or truck it came from. It never reaches the host, the host's crew or another visitor"
> E: 02_findings_ledger.md L603: "Gate 7 B4 leaves a death drop for ten real minutes"
> E: 04_decisions_log.md L246: "it cannot be dropped, given or stored, and when the visit ends or the visitor dies for the last time it returns to its NPC source and reaches no one"
> E: 02_findings_ledger.md L587: "the take is visit loot and returns to its source, reaching no one; visiting competitors are visitors"
> E: gates/gate-09_multiplayer.md L767: "the visitor commits the robbery and the host collects nothing"
> E: gates/gate-09_multiplayer.md L791: "Attempt 4's fix stands: no visitor hardens the host's stores"

**Attempt 4's R-1 fix still stands** (visitors hardening the host's stores). It is in D4 L434 to L442, ED-210, XF-581 and K L766.
> E: gates/gate-09_multiplayer.md L436: "The tier C.13 adds is remembered against the visitor's character: the store shows it whenever that visitor is in the host's world, and never to the host or the host's crew."

**Attempt 4's R-2 fix still stands** (harvests past the meters). It is in F7 L577 to L579, X11, X16, ED-211 and K L765.
> E: gates/gate-09_multiplayer.md L577: "If either has no room for the part, the cutter will not bite: the part stays on the body"
> E: 04_decisions_log.md L247: "A harvest checks and reserves both meters at the cut"

**Attempt 5's M-1 to M-12 are all fixed.** See L548, ED-092 and ED-105 with XF-596, L89, L84, L439, L440, L114, L579, L389, L130, L441 and L712.
> E: gates/gate-09_multiplayer.md L548: "The stronger side still drops a card if killed, as C.4 says."
> E: 04_decisions_log.md L141: "is the effective rank (Gate 9 D3), as in ED-092 (XF-596)."

### Hand-offs checked
Each deferred piece names its gate and the rules that bind it:
- **Gate 36:** store relocation and tiers, under D4's visitor rules.
- **Gate 46:** bounties, with escrow from the poster's own safe.
- **Gate 74:** the broadcast template.
- **Gate 31:** SB-011.
- **Gate 89:** the island base.
- **Gate 42:** the Velvet Syndicate's racket.
- **Gates 47 to 54:** the bag in an invaded hunt (XF-579, O-1).
- **Gate 21:** the specs of the sci-fi factions.

> E: gates/gate-09_multiplayer.md L442: "Gate 36 builds relocation, tiers and their presentation under these rules (binding hand-off, XF-581 as updated)."
> E: gates/gate-09_multiplayer.md L124: "Deferred to Gate 46, bound by these rules: the poster pays the reward into escrow from their own safe when they post (X13)"
> E: 02_findings_ledger.md L585: "O-1 (the bag in an invaded hunt, Gates 47 to 54)"
> E: gates/gate-09_multiplayer.md L116: "An island base is not on Gate 4 G's ladder: it counts as H3 (S2) until Gate 89 places it (XF-578)."
> E: gates/gate-09_multiplayer.md L379: "working assumption, joinable as a syndicate. Its racket is Gate 42's."

### Closing verdict
Verdict: PASS
R-n: none.
M-n: M-1 Crime Level cap for visiting competitors and sponsor challengers; M-2 Calling Card carved out of visit loot; M-3 vehicles a visitor takes; M-4 the invader's gang car; M-5 four stale decision rows; M-6 Gate 7 raid deaths unlogged; M-7 Gate 10's PENDING values; M-8 T2b placed; M-9 private events make pairs; M-10 self-bets on a thrown match; M-11 W1's vehicle scope; M-12 trophies above the weekly room; M-13 K's staged-quit cell; M-14 citations and sources list.
