# Gate 9: Multiplayer, invasions and persistence (version 6)

This is the deliverable of roadmap Gate 9 (`../01_roadmap.md` version 8). It needs Gates 4 and 7, which have both passed (Gate 8, which it also builds on, passed on 8 December). It sets who plays with whom in Era 2 and how: co-op, gang invasions (C.2), base raids (C.3), blood feuds (C.4), hosted competitions, sponsor challenges (XD-05, with Gate 74), offline play, and what is saved per character and per world. It gives every row of Gate 1's register its mode (solo, co-op, competitive, invadable, raidable), and it turns C.4's fairness rules into numbers.

Every number here is a tuning placeholder (R-10). Every call made in Rachel's place is logged in `../04_decisions_log.md` as ED-163 to ED-183 (several amended in versions 2 to 4) and ED-202 to ED-211 (ED-092, ED-105 and ED-210 amended in version 6), and stands until she vetoes it (XD-03). Questions for other threads are XQ-44 and XQ-45.

**Version 6** fixes attempt 5's one required finding: a visitor's take from an NPC source is **visit loot** (A3), which goes back to its source and never reaches the host (section L).

**Version 4** is the rebuild after escalation XE-03 (three failed reviews; the research team's reports and the diagnosis are in `../reviews/gate-09/research/`). It changes the structure, not the numbers:
- **One door, two meters (A3, which absorbs version 3's A7).** Nothing reaches a world because of another player except as an entry the game's service holds (A8). Every entry, whether value another player supplied or a reward the game mints because another player acted, is metered when it is made: against the receiver's weekly inbound meter, and, where it was taken by force or fee, against the loser's weekly outbound meter. Both are keyed on Gate 4 C's effective stage. Version 3's three leaks (a host keeping visitors' buy-ins, a host's harvest, Open Wire on a staged drop-in) are entries like any other.
- **One key (A3, "Stages and Gate 4 J8").** Every cap reads Gate 4 C's effective stage, never base size. J8 is quoted as written and applies to its five named fees only.
- **Rights belong to their holder (F2, F6).** The feud token is renamed the **Grudge**; only its holder can spend it or let it go. Buy peace is deleted. The drain a feud can cause is bounded by the outbound meter and the repeat rule, not by the token's life.
- **One clock rule (A5).** Exposure windows count the exposed player's online hours from when the result is applied; protection windows stay in real time.

**Version 5** fixes attempt 4's two required findings (`../reviews/gate-09/findings_a4.md`), both narrow: a visitor's robbery can no longer harden the host's stores for good (D4, "Visitors and the host's stores"; ED-210), and a harvest is metered at the cut, at the part's value, so a part that does not fit stays on the body (F7; ED-211). Its thirteen minor findings are fixed in passing.

Section L records every round of fixes. Versions 1 to 4 are archived in `../working/`.

**Sources read for this version (8 and 9 December 2026):**
- GDD Appendix C v2.12: C.2 (Rival Gang Invasions), C.3 (Land Plots and Player Bases), C.4 (Blood Feuds), C.13, C.14 and C.16 (open items).
- Rachel's directions: map MD-03 (bases, invasions, the blood feud: "similar to souls like games"); XD-05 (the sponsor challenge and the broadcast); XD-10 and XD-11; story D-29, D-59 to D-63, D-66 and D-81.
- Gate 1 (sections B, D and E: XQ-16, XQ-27 to XQ-29; MI-118 lands here), Gate 2 (template field 21; the duel's "A duel never starts a feud"), Gate 4 (A, E3, I3 to I14, J8), Gate 5 (T2, T3, T15, C and the hand-offs to Gate 9), Gate 6 (brackets T1 to T5, B and C), Gate 7 (B2, B4, C, C6, C7 and F), Gate 8 (B3, B4, A3 and A4).
- The decisions log (ED-001 to ED-201), the conflict register (XC-01 to XC-09) and the findings ledger (to XF-575).
- **For version 4:** attempt 3's findings (`../reviews/gate-09/findings_a3.md`) and the XE-03 reports and diagnosis (`../reviews/gate-09/research/`). **For version 5:** attempt 4's findings (`../reviews/gate-09/findings_a4.md`), C.13's store rules, Gate 5 C and G, and the findings ledger to XF-581.
- The map idea ledger: MI-040, MI-102, MI-114, MI-118 (lands here); MI-119 and MI-120, both **declined** by the map's critics (J); the sandbox idea ledger's index and SB-011 (Second-Hand Arms, adopted, lands at Gate 31, with Gate 5's band hand-off).
- Gate 5's hand-off list for Gate 9 (ED-092, ED-105), C.12 (player-posted contracts), C.15 (collection runs).
- The story thread's answers of 8 December about 20:45Z (XQ-39's follow-up, XQ-42, XQ-43, ACT-06 and ACT-08), saved in `../working/story_answers_2026-12-08b.md`; none changes a rule here.
- **Changed sources since Gate 8 (R-9):** the map program's Gate 8 (passed 8 December 18:30Z) and Gate 9 (passed about 20:45Z), and the story thread's answers of 8 December 18:05Z. None changes a rule here; Gate 9 cites no map layer beyond MI-118's drops, which the map thread sites.

---

## A. Worlds, characters and what is saved

### A1. One world per save (C.2: "Every player's home is their own crime save")

Every player has a **world**: their own Fortuna Bay in Era 2, with their own survivor (ED-003). Everything in this gate is a visit between worlds. A visitor is a **guest** (co-op, a hosted competition, a sponsor challenge) or an **invader** (an invasion, a raid, a feud round). There is no shared server city.

**How a visitor appears.** A visitor is seen as their own survivor, with their own looks (Gate 7; sculpting, XD-04). The host's world treats them as a stranger in town: no story line in the host's world names, greets or describes a visitor (DOC-04 section 9; ED-026's rule that no line describes the survivor's body or face applies all the more to a stranger). NPC crews, gangs and police react to a visitor by what they do (gang colours, a weapon out, a crime), never by who they are.

### A2. What is saved where

| Saved with the **character** (it travels with the player into any world) | Saved with the **world** (it leaves only by an entry A3 names) |
| --- | --- |
| The survivor's looks, base ratings and game levels (Gate 7 B1), injuries (Gate 7 B3) | Bases, plots, deeds and every module (C.3) |
| Worn gear and the weapons in hand or holstered, with their wear (Gate 6 E) | Safes and every dollar in them; garages and every vehicle |
| The move book (Gate 8 B5) | Trophies on walls, the Ledger's entries, the Krane's head (Gate 8 B4) |
| Gang, traitor marks and perks (C.2) | Henchmen, crew, followers, the Retired (Gate 7 C; MI-153's "retired legends", not Gate 22's legendary weapons: Gate 12 note, ED-225) |
| Gate 5's character tracks: T1 Alibi standing, T2 gang Rep and rank, T3 Notoriety, T4 racing Rep and titles, T8 certifications, T11 trade marks, T12 sub-game ladders, T14 ink, T15 the feud record | Gate 5's world tracks: T5 store rep, T6 house client books, T7 Presence, T9 the pimp empire, T10 the Ledger, T16 Empire rank and deeds, T17 maker loyalty; district perks |
| The Grudge Book: open feuds, Calling Cards held, Return Addresses. **Gate 12 note (Gate 11 J, ED-218):** the Lead Book (Gate 11 A8) travels with the character too, but each lead belongs to the world it was heard in and cannot be chased in another | The city's state: C.13's crime footprint, boss spawns and their clocks, gang turf, police heat |
| T13's boards rank characters across worlds, on real time (A5) | The world's in-game clock (ED-094) |

**HQ-bound persistence (XG-090; GDD section 10: "account/HQ-bound persistence protecting player garages, sneaker walls, and core syndicate assets").** Everything in the right-hand column is bound to the world. Within it, three things are **HQ-bound**, meaning no visitor can ever take them, only damage or deface them: the garage's vehicles (a raider can wreck a car in the bay, never drive it out), the sneaker wall (Gate 80), and the Krane's head (Gate 8 B4). Everything else a raider can reach follows C.3's raid rules (E).

### A3. The ledger between worlds: one door, two meters (ED-163, ED-174 and ED-206)

**A visitor brings no cash.** A visitor brings their worn gear, the weapons they carry, and the tools a rule names (SB-011's cutter kit, F7). A visitor's own vehicle comes only as a competition's entry or a pink-slip stake (G2), or as an invader's gang car (D4). Cash, loot, deeds and goods stay in their own world.

**The invariant (one door).** Nothing reaches a world because of another player except as an **entry** that the game's service holds and applies in order (A8). An entry is either:
- **value another player supplied**: anything another player's world or character paid, lost or carried in, counted at its Gate 4 value, including buy-ins pooled into a purse and chrome cut from a visitor; or
- **a reward the game mints because another player acted**: Open Wire's pay, D5's bonuses, Rep, Notoriety points and trophies won from other players.

This holds whoever pays the entry (the other player, an event's pot or the game itself) and whichever world it lands in, the host's own included. A rule anywhere in this gate, or in a later gate, that gives anything because another player took part makes an entry and passes both meters below; a later gate adds a catalogue row, never an exemption. **Visit loot (ED-210, amended in version 6).** Anything a visitor picks up in the host's world that is not an entry is **visit loot**. It is held only for the visit: it cannot be dropped, given, traded or stored there, and when the visit ends, or the visitor dies for the last time, it goes back to where it came from. It is **never dropped for anyone to pick up** (this narrows Gate 7 B4's "for anyone to take" for visitors: XF-597):
- **From an NPC source** (a store's or business's till, a bank, an armoured car, an NPC's pocket, a safehouse stash): it returns to that source, which stands restocked as it was before the visit. It reaches no one: not the visitor, the host, the host's crew or another visitor.
- **The host's own** (the bag from the host's job, a host's item lifted but not carried out, a host's part not yet cut): it goes back to the host, as the return of the receiver's own (below). A bag from the host's job is the one exception to "goes back at once": it drops where the visitor fell or left, for the crew to recover (D4), because it was always the host's job's take.

**The two meters.** Each entry is metered when it is made, by Gate 4 C's **effective stage** (below), per **real week** (A5):

| Meter | Kept on | What it counts | S1 | S2 | S3 | S4 |
| --- | --- | --- | --- | --- | --- | --- |
| **Inbound, money** | The receiving world | Cash entries, and items at value (a car at its Gate 4 catalogue price, a chrome part at Mister Spare's price) | $200k | $1.7M | $8M | $19M |
| **Inbound, trophies** | The receiving world | Never-sold items won from or taken from other players (X5, X6, X14, X15) | 2 | 2 | 2 | 2 |
| **Inbound, progression** | The receiving character | Gang Rep from events against other players (D5, E2, F6, G5) | 150 Rep | 150 Rep | 150 Rep | 150 Rep |
| | | Notoriety points from certified taken trophies (T10). Invaded-mission points are not counted here: Gate 5 C already caps them ("Up to 6", each kept only 7 in-game days), and they need a contested invasion (below) | 2 points | 2 points | 2 points | 2 points |
| **Outbound** | The losing world | Everything other players take from it or cost it by force or fee: cash carried out, tribute and ransom paid, hitmen's takings, a part cut, a stake lost, a wall item taken, and **equipment wrecked and henchmen killed** by players (at Gate 4's repair price and Gate 7 C6's replacement price) | $400k | $3.4M | $16M | $38M |

The money figures are about two hours (inbound) and four hours (outbound) of Gate 4 C's lowest play style at that stage. Gate 92 tunes them.

**How an entry is made.** In order: the entry is cut to the loser's outbound room, then to the receiver's inbound room; what does not fit is **not taken** and stays with the loser (cash in the safe, the part on the body, the item on the wall). Both meters are checked **at the moment of the taking** (the cash carried out, the part cut, the item lifted), even where payment comes later, as for a harvest (F7): the room is reserved then. Where an entry is made of several players' buy-ins (X9) and does not fit the winner's room, the rest is refunded to those players pro rata to their buy-ins. **Cash the host carries is never part of a bag** (X2): a bag is the job's take, never the host's own money. An entry the game mints that does not fit the receiver's room is not paid. When a world's outbound meter is full, raids, feud rounds and hitmen on it still run for their own sake until the week turns, but nothing more is taken, wrecked or killed: equipment is knocked out, not broken, and henchmen are downed, not killed. NPC attacks (C.3) are not caused by a player and are not metered.

**Rep from one opponent.** Rep from events against the same other world counts in full once per real week; after that, at one tenth (Gate 4 I2's repeat rule, applied to players).

**A contested outcome (ED-206).** A reward the game mints because another player acted (X17, D5's colours, invaded-mission points, Rep) is paid only if the visit was **contested**: the invader stayed at least **3 real minutes** after the drop, or died to the crew, or the bag changed hands. A visitor who quits before that has caused no contest: the job counts as not invaded, and nobody is paid for it (the quitter still drops a Calling Card, F1).

**Pairs and linked accounts: entries are void.** Two players are a **pair** if they have shared a crew, a party or a private event in the last **7 real days**, or are on each other's friends list; accounts the platform reports as linked (same owner, device or payment account) are a pair for good. Between a pair, every entry except X1 is **void**: a raid, a feud round, an invasion, a capture, a hitman contract, a pink-slip race or a harvest between them takes nothing and pays nothing, and the loser loses nothing (the fight still happens, for its own sake). D5's bonuses and colours are not paid when the invader and any crew member are a pair. In any event a purse paid to one of a pair is the purse **less the other's buy-in**, and when the pair both competed in that event the winner gets **none of the NPC-funded rest** either (X9) and no X18, so throwing a match to a friend pays nothing.

**The only exemptions,** each with its reason:
- **X1, a co-op guest's equal share** of a job they played: earned by their own play in that job, and never more than an equal share.
- **The return of the receiver's own:** their own buy-in refunded, their own part or captive taken back, their own stake returned, their own goods given back as visit loot. Nothing new reaches the world.
- **X19, a sponsor challenge's Presence boost:** it lands in the challenger's own world as a discount Gate 4 I6 already caps, and no value leaves the host.

**The catalogue.** Every way value moves because of another player is one of these rows. A later gate extends the table (Gates 31, 46, 59 to 67, 87 and 89); every new row passes the meters above.

| # | Entry | From → to | Colour | Meters | Per-event cap |
| --- | --- | --- | --- | --- | --- |
| X1 | A co-op guest's cut (C2) | Host's job → guest's safe | As the job pays (Gate 4 I8) | Exempt (earned by play) | An equal share at most |
| X2 | An invader's cut of a bag carried to the drop (D4) | Host's job → invader's safe | Dirty | Inbound (the bag was never the host's holding, so no outbound) | 30% of the bag |
| X3 | Tribute, including hush money (D4) | Host → invader's safe | Dirty | Inbound; outbound | The J8 cap for the host's stage (a J8 fee) |
| X4 | Raid cash (E2) | Owner's safe → raider's safe (a raider with no base: the Alibi front desk, ED-161) | Dirty | Inbound; outbound | The loss cap (E2, F3) |
| X5 | A no-cash prize taken in a raid (Gate 4 I14) | Owner's wall → raider's reliquary | None (never sold) | Trophies; outbound at its Gate 4 value | **One wall item per raid** (X5 or X14) |
| X6 | Taken colours (D5), a feud's trophy (F6), a sponsor-challenge trophy (G4) | → the winner's base | None (never sold, I14) | Trophies | One per event |
| X7 | A ransom (E4) | Owner → raider's safe | Dirty | Inbound; outbound | 10 in-game days of the member's wage (priced on its own, not a J8 fee) |
| X8 | Hitmen's takings (F5) | Target's safe → hirer's safe | Dirty | Inbound; outbound | Half the loss cap, halved per repeat (F5) |
| X9 | The part of a purse or pot made of other players' buy-ins (G2), **whoever wins, the host included** | The event → winner's safe | As Gate 4 I8 (clean for a sanctioned event) | Inbound | The purse, paid once (I5); the NPC-funded rest of a purse is ordinary pay, except to one of a pair who both competed (above) |
| X10 | A pink-slip stake (G2; XF-329) | Loser's garage → winner's garage | A sanctioned race takes **only clean-titled cars** and the car keeps its clean title; a street race's stake goes dirty (Gate 4 I8) | Inbound and outbound at its catalogue price; a stake that would not fit cannot be put up | One car per event |
| X11 | A host's chrome part harvested by a visitor (F7; SB-011) | Downed host → Mister Spare in the visitor's world | Dirty | Checked **at the cut**: outbound at the part's Gate 4 new price, inbound at Mister Spare's price, both reserved; a part that does not fit is not cut. Paid when his hold ends (F7); a take-back returns both rooms | One part per fight |
| X12 | A buy-in or a challenge fee (G2, G4) | Visitor's safe → the event, or Bates | Clean for sanctioned events and challenges | None: the payer's own spend; what it funds is metered when paid out (X9) | The fee |
| X13 | A player-posted contract's reward (below) | Poster's safe → taker's safe | Dirty | Inbound | Gate 46 sets it, inside the inbound meter |
| X14 | A boss head mount carried out in a raid or feud raid (Gate 5 T10 and C; C.14; XF-547) | Owner's wall → raider's base | Dirty, as anything taken by force (Gate 4 I8); never sold, because Gate 4 I1's Gavel row takes only clean earned trophies and Mister Spare's fence refuses a taken mount. Its Ledger entry stays in the owner's world marked "taken by" the raider, who may certify it in their own name (T10) | Trophies; progression (its Notoriety points); outbound at its Gate 4 value | **One wall item per raid** (X5 or X14); never the Krane's head (Gate 8 B4) |
| X15 | A Bolt Club head won from a visiting player's bot (MI-114; Gate 4 C, I14) | Loser's bot → winner's reliquary | None (never sold) | Trophies; outbound at the refit price | One per bout; the bot goes home headless and is refitted at Gate 4's repair price |
| X16 | An invader's chrome part harvested by the host (F7) | Downed invader → Mister Spare in the host's world | Dirty | As X11: checked at the cut (outbound at the part's Gate 4 new price, inbound at Mister Spare's price), paid when the hold ends, a take-back returns both rooms | One part per fight |
| X17 | Pay the game mints because a player invaded: Open Wire's +25% (D2), D5's +15% and +10% | The game → the crew's safes | As the job pays | Inbound; contested outcome only | As D2 and D5 |
| X18 | Rep and Notoriety points won from other players (D5, E2, F6, G5; Gate 5 C); titles, ladder standing and Ledger entries won in hosted events against other players (T4, T12, T10; G2) | The game → the character | — | Progression; contested outcome only; **void between a pair** (a win over a pair earns no title, ladder standing, Ledger entry or Rep) | As each rule gives; a title or Ledger entry once per event (Gate 4 I5) |
| X19 | A sponsor challenge's Presence boost (G4; Gate 4 E3) | The game → the **challenger's own world** (their T7 Presence, a world track) | — | None: Gate 4 I6 already caps Presence discounts, and no value leaves the host | Once per challenge |
| W1 | Equipment wrecked, a car in the bay wrecked, the Krane's head defaced, and henchmen killed by a player (E2; Gate 7 C6; Gate 8 B4) | The owner's world → nobody (a loss with no receiver) | — | Outbound, at the repair price (Gate 4's for equipment and cars; $10k to restore the head, Gate 8 B4) or the replacement price (henchmen); once the meter is full, a car is knocked out of use for the raid, not wrecked, and the head is not defaced | As E2. Named crew and legends are never killed by a player, only downed (Gate 7: "left injured, never killed by one raid"; capture is E4); followers downed by a player are rebooted by Brain-Link at no cost (Gate 7 C5), so neither is a W1 loss. **Gate 12 note:** the legends here are the Retired (ED-225); the free reboot is ED-230's rule, now written at Gate 7 C6 (C5 has no such line) |

**Stages and Gate 4 J8 (ED-203).** Every cap in this gate reads Gate 4 C's **effective stage**: the stage set by net worth (cash plus holdings at their purchase price: S1 to $5M, S2 to $50M, S3 to $500M, S4 above), **capped by the holding owned**: "A player whose net worth passes a threshold without owning that stage's holding earns at the highest stage whose holding they own." The holdings (Gate 4 G): a Small base (H1) gives S1; a Medium or Large base (H2, H3) S2; a tower with 10 module floors (H4) S3; the completed tower (H5) S4. An island base is not on Gate 4 G's ladder: it counts as H3 (S2) until Gate 89 places it (XF-578). Base size is never a stage: it is used only for the turf-raid size band (E1) and the floor plan's price (E4).

Gate 4 J8's row reads, in full: "Turf tax, protection, tribute, Lo Pike's tip, contracted hitmen | C.2, C.4, C.6 | 36 to 46, 45 | No more than 10% of the target's hourly income". The **target** is the player the cost falls on: the payer of the turf tax, protection, tribute and the tip; the hit's target for hitmen. This gate uses about 10% of Gate 4 C's lowest play style's gross per hour at the target's effective stage: **$10k (S1: $109k an hour), $85k (S2: $850k), $400k (S3: $4.05M), $950k (S4: $9.6M)**: "the J8 cap". It applies to those five costs only. The sit-down's price (F6), the ransom (E4) and the floor plan (E4) are not J8 costs and are priced on their own. Gate 9's own J8 row (Open Wire, the invaded-mission bonuses, the Most Wanted multiplier: "Inside I3: they reward risk, never heat") is met in D2 and D5. Gate 4 I2 (repeat targets) is a separate rule, which this gate applies to hitmen (F5) and to Rep from one opponent (above).

**A Calling Card** is a clue, not an entry: whoever picks it up, guest or host, holds it with their character (A2).

Equipment in a raid is **wrecked, never carried off** (E2; W1).

**Player-posted contracts** (C.12: "S players can post their own contracts for other players"; XG-084; roadmap Gate 46, "with Gate 9"). Deferred to Gate 46, bound by these rules: the poster pays the reward into escrow from their own safe when they post (X13); the taker runs the contract in the taker's own world, against an NPC target; a contract never names another player or another player's world; the reward is delivered dirty on completion as an entry on the taker's inbound meter; a contract is never offered to the poster's pair.

**When an entry is made, and quits (ED-173).** An entry is made only when the visit's result stands in both worlds, at its end; until then nothing has moved. No load ever undoes it (A8). **A quit or a disconnect counts against the quitter:**
- an invader or raider who quits counts as killed: they drop a Calling Card (F1) and take nothing; a revenge invader who quits drops no card (G5) and takes nothing;
- a guest who quits forfeits their cut (X1);
- a host who quits mid-job fails the job, and no guest cut is paid;
- an owner who quits during a raid, **its 60-second warning included** (E2), counts as downed: the raid ends, and the raider takes the loss cap (through the meters). Quitting never makes an owner offline for a raid already announced;
- a competitor who quits forfeits, and their buy-in stays in the pot.

**Death as a visitor.** A visitor who dies **for the last time** (after the respawns their mode gives) goes home (C.2). Their worn gear takes Gate 7 B4's 10 condition, and they wake at their own nearest wake point with one injury. They carry no cash, so nothing of theirs drops. What they were carrying follows **visit loot** (above): a bag from the host's job drops where they fell for the crew to recover; anything else of the host's goes back to the host; anything taken from an NPC source returns to that source and reaches no one. No death fee is charged for a visit. (This narrows Gate 7 B4 for visitors, who lose no carried cash because they carry none, XF-577, and whose visit loot is never left "for anyone to take", XF-597.)

### A4. Online and offline (C.16 answered; ED-164)

- **Offline play** is every activity's solo mode, with NPC rivals (ED-164, amended). It reaches every track except: what is by nature against players (the T2 Street Boss seat and the boards that rank players, T13); and **the bosses that need other players** (C.14, Rachel's call: "the biggest need other players too, Kuthulu included"): **Kuthulu** (XG-051; Gate 8; C.14's Tier IV, "4 or more players": with C1's crew cap of 4, exactly **4**; ED-183) and the **Tier III** bosses (C.14: 2 to 4 players; XG-013, XG-030, XG-032), **except Barnacle Davey**, who fights a one-on-one dice-and-cutlass duel (C.14; Gate 8 XG-032 "Found: the duel"; Gate 49) and is solo, offline too (ED-183). An offline player cannot take those Ledger entries (T10) or their Notoriety points (T3). Everything else, Tier I and II bosses included, is soloable with henchmen.
- **Offline bases face no PvP** (C.16's assumption, kept). While a player is offline, their bases are attacked only by NPC gangs (C.3) and by NPC hitmen another player has contracted (C.4; F5).
- **Online, away and offline.** A player is **online** while their own world is running. A player visiting another world (as a guest, an invader or a competitor) is **away**: nothing a player does can enter their world (Grudge invasions, turf and feud raids wait), but their bases count as offline for NPC attacks and hitmen. A player not running the game, or set to Offline, is **offline**.
- **PvP comes only into a live session** (C.3: "PvP raids only happen while you are online, as in souls-likes"). A player who sets their game to **Offline** is never matched as a target and cannot invade, host for others or take a sponsor challenge.

### A5. One clock across players (Gate 5's hand-off; ED-165, amended by ED-208)

Each world keeps its own in-game clock (ED-094: one in-game day per hour of play). Everything between players runs on clocks both worlds can agree on, of two kinds:

**Protection windows run in real time.** They protect a player, so they must run out whatever the player does:
- invasion limits (one per job; one per invader per host per real hour, C.2);
- raid and feud limits (E3: two feud raids per pair per real day), grace after purchase and after a raid;
- the matchmaking separation after a feud ends (F6) and the pair rule's 7 days (A3);
- a captive's longest hold (E4) and the revenge's 24 hours (G5);
- the meters' weeks (A3), the seasons of the Street Boss seat (one real month), and the boards that rank players: the Wall (Gate 5 T4) turns weekly, and the Lens and the *Fortuna Living* spread (Gate 5 T13) close at the end of each real calendar month (UTC).

**Exposure windows count the exposed player's online hours** (ED-208). They give someone a right against a player, so they must not run out while that player plays elsewhere or stays away:
- a **Return Address** (F2, E4, F5) lasts **72 hours of its bearer's online time** (A4: their own world running), starting when the result that made it has been applied in both worlds (A8); time spent inside a story mission or open story content, where no raid can reach the bearer (A6), does not count, so story content is no shelter;
- **Mister Spare's hold** on a harvested part (F7) lasts until its harvester has been online in their own world for **72 hours**, and at least 7 real days.
An exposed player who stops playing is not exposed (offline bases face no PvP, ED-164), and their window does not run down: it waits for them. (Counting play, not time, is how shipped games stop absence dodging a penalty: `../reviews/gate-09/research/report_outside.md`, section 2.)

Inside one world, every track keeps ED-094's in-game time.

### A6. When multiplayer starts

Multiplayer of every kind starts on **Day 1** (Gate 8 B3: invasions "with gang rank 1"). Era 1 and the postgame are single-player: no co-op, no invasions, no visits, and no story mission or story `ERA = 2` row is ever invaded (C.2: "Story missions are never invaded"). The Era 1 exceptions (D-81 lessons, grounded finds; Gate 8 A6) are solo. After Day 1, a story mission or any open story content (a story `ERA = 2` row) takes no co-op guests, and a turf or feud raid on a player who is in one waits until it ends, as the host's revenge does (G5).

### A7. No feeding one world from another (ED-174, rewritten as ED-206)

Version 3's three tests are replaced by A3's one door and two meters. What they did is kept there: the inbound meter on the receiving world, so any number of alternate accounts share one cap; the pair rule, now voiding entries; and the limit on staged invasions, now the contested-outcome rule and D5's limits. Gate 4 I12's crew rule stays the template.

### A8. Saves in Era 2 (ED-179)

From Day 1, each world keeps **one rolling save**, written at the start and end of every visit and at every ordinary save point. Loading always loads it. There is no earlier save to return to, so **no load ever undoes a completed entry** (A3's X1 to X18 and W1) or anything in A2's character column, on either side. (Era 1 and story saves are untouched.)

**A world that is not running.** What happens to it while its owner is away or offline (an NPC attack, a hitman contract, a captive's hold running out, an entry delivered to it) is held by the game's service as an entry for that world, and applied in order the next time the world loads, with the news: "While you were out". An entry into a world is final when it is made, so it cannot be dodged by not loading; an exposure window it opens starts only when it has been applied in both worlds (A5).

---

## B. The four modes, and every register row's mode (acceptance 1)

### B1. The modes (Gate 2 template field 21)

| Mode | What it means | Who | Rules |
| --- | --- | --- | --- |
| **Solo** | The player alone in their world, with NPCs | One | The default for everything |
| **Co-op** | A host and up to 3 guests in the host's world | 2 to 4 players | C |
| **Competitive** | Players against players (and NPCs) in a contest: a hosted competition or a sponsor challenge | Up to the game's field size | G |
| **Invadable** | A co-op crew job (or a solo job with Open Wire) that a rival gang's player may crash | The crew, plus 1 or 2 invaders | D |
| **Raidable** | A base that a rival may raid while its owner is online | The owner, plus 1 raider | E |

**What is never invadable:** solo play without Open Wire, except a Grudge invasion (F2) and the host's revenge (G5); story missions and story rows; hosted competitions and sponsor challenges (they have their own rules, G); the Iron Cradle and every safehouse, Alibi room and base interior outside a raid (C.2); anything at a Troop 66 cookie table (the Sacred Cookie Truce, C.2); and the first 60 seconds of any job (C.2).

### B2. The register

Every row of Gate 1's register (XG-001 to XG-146) with its mode. "Rule" rows bind every mode and have none of their own. "World" rows are a state or a threat present in whatever mode the host's world runs. Spec gates keep the mode given here in their field 21 and may narrow it, never widen it, without a record.

| XG | Row | Mode | How |
| --- | --- | --- | --- |
| XG-001 | The two registers | Rule | Rule row: binds every mode |
| XG-002 | Haunted Victorian mansions | World | A state or threat in the host's world, in every mode |
| XG-003 | The DARPA Portal Ring | World | A state or threat in the host's world, in every mode |
| XG-004 | The Bates Pavilion and its Brain-Link line | World; solo (a service) | The pavilion is world; the Brain-Link line is a service, Era 2 (Gate 8) |
| XG-005 | Supertower penthouses | Solo, raidable | Base |
| XG-006 | The Floor 13 robotics vault | Solo, co-op, invadable | Crime |
| XG-007 | Laser perimeters on the Cliffs | Solo, co-op, invadable | Crime |
| XG-008 | The cliffside tech lab and its prototypes | Solo, co-op, invadable | Crime: stealing the prototypes is a heist (Gate 8: above the line) |
| XG-009 | Rookwood Manor's raincloud | World | A state or threat in the host's world, in every mode |
| XG-010 | Hangar 18-B's saucer | Solo, co-op, invadable | Crime |
| XG-011 | Sub-Pen 09 drydock | World; solo, competitive | The drydock is world (Gate 1); its contests are Contests |
| XG-012 | Ghost Yachts | Solo, co-op; invadable with Open Wire | Hunt |
| XG-013 | The Megalodon and the Movie Kraken | Co-op (C.14: 2 to 4 players) | Hunt: a Tier III boss needs other players (A4); invadable with Open Wire |
| XG-014 | The cursed woods shrine | Solo; goods | Goods or service |
| XG-015 | The genetics hatch and the raptor | Solo, co-op; invadable with Open Wire | Hunt |
| XG-016 | The Bell-UFO crater | Solo, co-op, invadable | Crime |
| XG-017 | The Men In Suits' hangar | Solo, co-op, invadable | Crime |
| XG-018 | The Lab Coat Cabal's observatory | Solo, co-op, invadable | Crime |
| XG-019 | The Velvet Bunker | Solo, competitive | Contest: Citizen Strike's first door (Gate 8), against NPC clans solo |
| XG-020 | The Crater Graboids (in game: the Crater Sappers, ED-049) | Solo, co-op; invadable with Open Wire | Hunt |
| XG-021 | The Cradle Death Race | Solo, competitive | Contest |
| XG-022 | The Fist Club, robots only (XQ-10) | Solo, competitive | Contest |
| XG-023 | The Smelter Pit Robot Arena | Solo, competitive | Contest |
| XG-024 | Constitutional Joe's chop shops | Solo, co-op, invadable | Crime |
| XG-025 | The car crusher (in game: the Gilt Press) and the crane | Solo, co-op, invadable | Crime |
| XG-026 | "Ruby" (DOM-22) | Solo; goods | Goods or service |
| XG-027 | "Chopper" | Solo; goods | Goods or service |
| XG-028 | The giant robot; the car-trebuchet | Solo, competitive | Contest |
| XG-029 | Catacombs, flood tubes, the seabed | Solo, co-op; invadable with Open Wire | Hunt |
| XG-030 | The Toads and the Plague Sensei | Co-op (C.14: 2 to 4 players) | Hunt: a Tier III boss needs other players (A4); invadable with Open Wire |
| XG-031 | The albino sewer croc | Solo, co-op; invadable with Open Wire | Hunt |
| XG-032 | Atlantis and Barnacle Davey's galleon | Co-op (C.14: 2 to 4 players); Davey solo (his duel) | Hunt: Atlantis's Tier III fights need other players (A4); Davey's duel is solo (ED-183); invadable with Open Wire |
| XG-033 | Each enclave's crime-lord fantasy | Solo, raidable | Base |
| XG-034 | Genre-switching; dress codes | Solo; goods | Goods or service |
| XG-035 | El Barrio | Solo, competitive | Contest |
| XG-036 | Troop 66's arsenal | World | Never offered as goods; Troop 66 is never a guest, partner, target or captive in any mode (XG-122) |
| XG-037 | The Chrononauts (F-13) | Solo, co-op, invadable (contracts) | Crime; not joinable at first (D1; ED-016) |
| XG-038 | The Lab Coat Cabal (F-14) | Solo, co-op, invadable (contracts) | Crime; not joinable at first (D1; ED-016) |
| XG-039 | The Men In Suits (F-30) | Solo, co-op, invadable (contracts) | Crime; not joinable at first (D1; ED-016) |
| XG-040 | The Fist Club as a faction | Solo, competitive | Contest |
| XG-115 | The factions' combat gimmicks | World; solo; goods | A threat in the host's world; above the line the gimmicks are Era 2 weapons and rigs (Goods) |
| XG-041 | The roster's supernatural and sci-fi cars | Solo; goods | Goods or service |
| XG-042 | The monster safari | Solo, co-op; invadable with Open Wire; competitive (the pits) | Hunt; the Cliffs' fighting pits are Contests |
| XG-043 | The giant anaconda (in game: Old Wallace) | Solo, co-op; invadable with Open Wire | Hunt |
| XG-044 | The Bengal tiger | Solo, co-op; invadable with Open Wire | Hunt |
| XG-045 | The clown of the drains (in game: Mister Merriment) | Solo, co-op; invadable with Open Wire | Hunt |
| XG-046 | The vampire bat of the belfries | Solo, co-op; invadable with Open Wire | Hunt |
| XG-047 | The bonus horrors (Glass-Eyes, the Crater Sappers, the Trillionaire Wolfman, the Scrapyard Blob) | Solo, co-op; invadable with Open Wire | Hunt |
| XG-048 | The sky playground and the Traveling Circus | Solo, competitive | Contest |
| XG-049 | Cosplay transformations | Solo; goods | Goods or service |
| XG-050 | Ripperdoc chrome; Smelter mech fights | Solo; goods; competitive (mech fights) | Goods (chrome); Smelter mech fights are Contests; harvesting between players, F7 |
| XG-051 | Barnacle Davey and Kuthulu | Co-op, exactly 4 (Kuthulu: C.14 Tier IV, under C1's cap); Davey solo (his duel) | Hunt: Kuthulu needs other players (A4; ED-183); Davey's duel is one-on-one (Gate 8; Gate 49); invadable with Open Wire |
| XG-052 | Sneakers as power-ups | Solo; goods | Goods or service |
| XG-053 | Tier 6, "Super Villain" | World, in every mode | Tier 6 crossover in invasions (D4) |
| XG-054 | Ancient spirits; the Ghost Crushers (in game: the Haunt Haulers) | Solo, co-op; invadable with Open Wire | Hunt |
| XG-055 | Roaming weapon skins | Solo; goods | Goods or service |
| XG-056 | The Hall of Exploits | Solo, raidable | Base: displayed trophies follow E2 and Gate 4 I14 |
| XG-057 | Every gang fields a team | Solo, competitive | Contest |
| XG-058 | Pink-slip street racing | Solo, competitive | Contest |
| XG-059 | The Night Stalker's 3 AM race; the Beak Mk. I (DOM-23) | Solo, competitive | Contest |
| XG-060 | Concrete Jam | Solo, competitive | Contest |
| XG-061 | The Fist Club, the dojos, the robot league | Solo, competitive | Contest |
| XG-062 | Starlight Bowling and darts | Solo, competitive | Contest |
| XG-063 | The Death Race and Cradle Carnage | Solo, competitive | Contest |
| XG-064 | Project TOMORROW | Solo, co-op, invadable (the heist); co-op (Kuthulu, A4) | Crime and Hunt |
| XG-065 | Citizen Strike | Solo, competitive | Contest: solo against NPC clans, or a LAN clan match (Gate 7 B4); never invadable |
| XG-066 | The Era 1 "taste-test" hustles | Solo, competitive (Era 2) | Contests: parked by D-67, so Era 2 like every side pillar; nothing in Era 1 |
| XG-067 | Bates Juice | Solo; goods | Goods or service |
| XG-068 | Bootleg Bates Juice | Solo; goods | Goods or service |
| XG-069 | The Dark Stalker's GDD kit | World | A state or threat in the host's world, in every mode |
| XG-070 | Rookwood's guano cave and its Tier 6 response | World | A state or threat in the host's world, in every mode |
| XG-071 | The Chinchilla Kings (F-38) | Solo, competitive | Contest |
| XG-072 | Section 7's list of what the sandbox supports | Rule: each activity in its own kind | Section 7's list: crimes are Crime, races and fishing contests are Contests, the rest Goods or service |
| XG-073 | C.1 Pimp empire | Solo, co-op, invadable | Crime: collection runs invadable from empire rank 3 (D2; C.15) |
| XG-074 | C.2 Rival gang invasions | Invadable | This gate, D: co-op crew jobs at Notoriety 2+, solo with Open Wire |
| XG-075 | C.3 Land plots and bases | Solo, raidable | Base |
| XG-076 | C.4 Blood feuds | Invadable (feud rounds) | This gate, F |
| XG-077 | C.5 The robot club | Solo, competitive | Contest |
| XG-078 | C.6 Economy and money sinks | Rule | Rule row: binds every mode |
| XG-079 | C.7 Certifications | Solo; goods | Goods or service |
| XG-080 | C.8 Gear-gated competition | Rule | Rule row: binds every mode |
| XG-081 | C.9 Car parts and tuning | Solo; goods | Goods or service |
| XG-082 | C.10 Hobby stores | Solo; goods; invadable (robbery) | Goods or service; a store robbery (C.10) is a Crime |
| XG-083 | C.11 Gang street racing | Solo, competitive | Contest |
| XG-084 | C.12 The Alibi Hotels | Solo, co-op, invadable (contracts) | Crime; an Alibi room is a safehouse, never invaded (B1) |
| XG-085 | C.13 Crime footprint | Rule in the host's world | C.13 rises in the host's city for every crime done there, by host, guests and invaders |
| XG-086 | C.14 World bosses and trophies | Solo, co-op; invadable with Open Wire | Hunt |
| XG-087 | Section 9's passes (weapons, trunk inventory, cyberware, radio and TV, heists) | Solo; goods; heists co-op and invadable | Goods or service; heists are crew jobs, invadable as D2 gives |
| XG-088 | Section 8's 12-to-25-hour pillars | Rule | Rule row: binds every mode |
| XG-089 | "No Funny Money" | Rule | Rule row: binds every mode |
| XG-090 | Era 2's HQ-bound persistence | World | This gate, A2: world-bound; garages, sneaker wall and the Krane's head HQ-bound |
| XG-091 | Layers of play | Rule | Rule row: binds every mode |
| XG-092 | Every known weapon | Solo; goods | Goods or service |
| XG-093 | Urban-legend and experimental weapons | Solo; goods | Goods or service |
| XG-094 | Basketball | Solo, competitive | Contest |
| XG-095 | Racing | Solo, competitive | Contest |
| XG-096 | The garage | Solo; goods | Goods or service |
| XG-097 | Weapon add-ons and skins | Solo; goods | Goods or service |
| XG-098 | Sneaker collecting | Solo; HQ-bound wall | Goods; the sneaker wall is HQ-bound (A2) |
| XG-099 | Clothing lines | Solo; goods | Goods or service |
| XG-100 | World bosses | Solo, co-op; invadable with Open Wire | Hunt |
| XG-101 | Types of crimes | Solo, co-op, invadable | Crime |
| XG-102 | Bionic body parts | Solo; goods | Goods or service |
| XG-103 | Fill in the gaps | Rule | Rule row: binds every mode |
| XG-104 | Dance-offs and moves | Solo, competitive | Contest |
| XG-105 | Collecting from games and exploration | Solo; goods | Goods or service |
| XG-106 | Big-game hunting | Solo, co-op; invadable with Open Wire | Hunt |
| XG-107 | The robot fights | Solo, competitive | Contest |
| XG-108 | Skateboarding | Solo, competitive | Contest |
| XG-109 | Plots, raids, Brain-Links, feuds | Raidable; invadable | This gate, E and F; plots solo |
| XG-110 | Money with a purpose; certifications | Rule | Rule row: binds every mode |
| XG-111 | Fishing trophies; trophies from exploits | Solo, co-op; competitive (fishing contests) | Hunt; fishing contests are Contests (Gate 51) |
| XG-120 | Death matches and street races with lines of sight | Solo, competitive | Contest |
| XG-112 | D-66: the Dark Stalker at Tier 6 | World | A state or threat in the host's world, in every mode |
| XG-113 | D-81 | Solo (moves, any time); competitive (dance competitions) | Rule row: moves are taught any time, competitions are Era 2 (Gate 8 B5) |
| XG-114 | D-59: no scout is ever hurt | Rule | No scout is hurt in any mode, invasions and raids included |
| XG-121 | D-60: the radar; the cookie business | Rule | Rule row: binds every mode |
| XG-122 | D-61: never recruited, never a partner | Rule | Troop 66 is never a guest, partner, target or captive in any mode |
| XG-123 | D-62, D-63: the G-Mafia's racket | Solo, co-op, invadable | Crime (Gate 42's racket); the faction is joinable if XQ-44 holds (D1) |
| XG-124 | D-70, D-71: voice | Rule | Rule row: binds every mode |
| XG-125 | D-68: the G-Mafia's crews | Solo, co-op, invadable | Crime: the G-Mafia's crews as NPC rivals (story's if never recruited) |
| XG-126 | D-69: yakuza played straight | Rule | Rule row: binds every mode |
| XG-127 | D-65: the escape from the Dark Stalker | Rule | Rule row: binds every mode |
| XG-128 | D-09: no empire inherited | Rule | Rule row: binds every mode |
| XG-129 | D-14: Stein Island | Rule | Rule row: binds every mode |
| XG-130 | D-17: straight until the end | Rule | Rule row: binds every mode |
| XG-131 | D-21: the three escapes | Rule: each escape in its own mode | The kingpin: solo, co-op, invadable (Gate 42); the rap life: solo, competitive (Gates 85, 86); racing: solo, competitive (Gates 59 to 65) |
| XG-132 | D-23: stunts | Solo, competitive | Contest; stunts in any mode |
| XG-133 | D-28: characters with depth | Rule | Rule row: binds every mode |
| XG-134 | D-29: the G-Mafia, Sneakerheads, Antifun | Solo, co-op, invadable; competitive; joinable gangs | The factions are crews and rivals (Crime), field teams (Gate 76) and are joinable gangs (D1; XQ-44 for the Velvet Syndicate) |
| XG-135 to XG-140 | D-31, D-32, D-33 with D-38 and D-43, D-34 with D-36 and D-41, D-35 with D-37 and D-39, D-40 | Rule | Rule row: binds every mode |
| XG-141 | D-48: design on paper | Rule | Rule row: binds every mode |
| XG-142 | D-64: the Dark Stalker's look | Rule | Rule row: binds every mode |
| XG-143 | D-73, D-74: the roster | Solo; goods | Goods or service |
| XG-144 | D-75, D-78: adopted story ideas | Rule | Rule row: binds every mode |
| XG-145 | D-76: Ryo and Lev's race | Rule: solo, competitive | Pink-slip racing (C.11) against NPCs or players (X10); must not contradict the story race; never invadable |
| XG-146 | D-30: smarter writing for the G-Mafia and the Sneakerheads | Rule | Rule row: binds every mode |
| XG-116 | XD-04: Bates sculpting | Solo; goods | Goods or service |
| XG-117 | XD-05: the island, the top plot | Solo, raidable | Base: the island plot is raided by sea or air ways in (E2) |
| XG-118 | XD-05: commentators and replays | Competitive (presentation) | G3's broadcast moments |
| XG-119 | XD-05: sponsor challenges | Competitive (sponsor challenge) | This gate, G4 |

**Kinds used in the "How" column:**
- **Crime.** Solo or co-op. Invadable in co-op at crew Notoriety 2 or higher, or solo with Open Wire (D2).
- **Hunt.** Solo or co-op, with C.14's group sizes. Invadable only with Open Wire (D2): a hunt is not a crew job.
- **Contest.** Competitive: hosted in a player's world with players and NPCs (G); solo against NPCs. Never invadable. Sponsor challenges apply where the event is public, or is a solo event against an NPC champion (G4).
- **Base.** Solo; raidable while online (E); NPC attacks only while offline (A4).
- **Goods or service.** Bought, fitted, collected or used solo; carried into any mode as worn or carried gear (A3). A guest may come along; nothing transfers.

---

## C. Co-op

### C1. Joining

- **A crew** is a host and up to **3 guests** (4 players). The host invites from their phone; guests arrive at the host's nearest wake point (Gate 7 B4) or ride in with the host.
- **Guests bring their own survivor and kit, no cash** (A3). The host's henchmen, crew and followers may join the job; guests bring none of theirs (they are world-bound, A2).
- **Who decides.** The host picks the job, the split and when to leave. A guest may leave at any time; leaving mid-job forfeits that guest's cut.

### C2. Pay and progress

- **The split.** The job pays as its spec says, in the host's world. At the end the host sets each guest's share of the haul, from 0 to an equal share; the default is equal shares. A guest's cut is carried home and delivered to their own safe, dirty unless the job's spec says otherwise (Gate 4 I8). The host keeps the rest in their world.
- **Progress.** Character progress travels (A2): ratings and levels from play, gang Rep for invasion outcomes, Notoriety's invaded-mission points. World progress stays with the host: store rep, Presence, the crime footprint (C.13 rises in the host's city), boss kills and Ledger entries. A guest who helps kill a boss gets the Ledger entry only by killing it in their own world.
- **A crew's Notoriety for matchmaking is its highest member's** (ED-166; it overrides Gate 5 C's default of the host's, which Gate 5 asked this gate to decide). Otherwise a high-Notoriety player could hide behind a low host. Each member who completes an invaded job gets its invaded-mission point (Gate 5 C).

### C3. Downs, revives and death

- A downed player (Gate 7 B2: 30 seconds) can be lifted by any crew member, guest or host. They rise at 20 health with a fresh injury.
- A guest who dies goes home (A3). The host who dies follows Gate 7 B4 in their own world, and the job fails unless the job's spec says it can go on without the host (a heist's crew can finish a getaway).

### C4. The souls-like summons (MD-03's feel)

A host can also **ring for help** without a friend: a phone on the wall of any Alibi lobby (E rank is enough, ED-070) posts the job to players who have set themselves "for hire", of any gang not at war with the host's, whose effective rank (D3) is within 3 of the crew's effective rank. A hired guest gets the default equal share. This is how strangers meet as allies, the other half of the souls-like feel alongside invasion.

---

## D. Gang invasions (C.2; XG-074)

### D1. Gangs, and who can join which (acceptance 4; XQ-16; P-14)

Every player picks a gang in Era 2 (C.2). **Joinable:**
- the street and suburban crews from the start: the Copper Tweakers, **the Deadstock Cartel** (Rachel's "Sneakerheads", D-29: the same faction under her name, P-14, ED-032, agreed in DOC-04 19.5), Las Tóxicas, the Trailer Park crews, **AntiFun** (Rachel's "Antifun", the same faction, P-14) and the rest of the GDD's street factions;
- the syndicates from street-crew rank 5, joined at rank 3 (Gate 5 T2; ED-095): the Sovereign Crown, the Castellano Commission, the Volkov Bratva, the Kuro-Kai, the Red Lotus Triads and the Cártel del Eclipse;
- **the Velvet Syndicate** (Rachel's "G-Mafia", the same faction, P-14; D-62, D-63; XG-123, XG-134): working assumption, joinable as a syndicate. Its racket is Gate 42's. The story thread is asked first, because its crews are story content if never recruited (SYS-21; Gate 8 B2): **XQ-44**.

**Not joinable.** Never: Troop 66 (D-61; C.2: "nobody recruits the Girl Scouts"); the police, BlackStone and the Dark Stalker (AI; C.2: police "play no invader role"); Bates Pharmaceuticals (a sponsor and a store, not a gang). **Not at first:** **the Men In Suits, the Chrononauts, the Lab Coat Cabal and the other science-fiction factions** (XQ-16; ED-016: contracts only at first, with joining held for a later idea session, because their specs, Gate 21, do not exist yet). This is carried, not decided again, and stays on Rachel's veto list.

**Signature kits for three factions C.2's table folds into its rows.** C.2 gives the street crews one shared row; the Deadstock Cartel and AntiFun get their own within it, and the Velvet Syndicate gets a syndicate kit:

| Faction | Fantasy | Signature invasion kit |
| --- | --- | --- |
| **The Deadstock Cartel** (the Sneakerheads) | Resale hustlers who camp every drop and know every back alley | Fast on foot: sprint stamina cost −25%; a lookout network that marks the loot carrier for 10 seconds once per match; line-campers they can call to block a doorway |
| **AntiFun** (Antifun) | Masked killjoys who turn up to shut down anybody's good time, with banners, umbrellas and a megaphone | A flash protest: 20 NPC marchers who flood a street for 60 seconds, slowing every vehicle to walking pace and hiding the invader in the crowd; a megaphone that scrambles the crew's **in-game** radio and map markers for 15 seconds (players' own voice chat is never touched) |
| **The Velvet Syndicate** (the G-Mafia; if XQ-44 holds) | D-62's mafia: "mafia tag isnt for show" | A shakedown crew that seizes one crew vehicle at a choke point (held for the rest of the job only and returned at its end; if wrecked, it is W1); a blackmail drop: photographs of the job that, if the invader escapes with them, cost hush money, paid by the **host alone** from the host's safe to the invader as tribute (X3, inside the J8 cap for the host's stage, counted once per job; guests pay nothing; it is not a payoff, so no Rep penalty) |

### D2. When a job can be invaded (numbers for C.2)

- **Co-op crew jobs** at crew Notoriety **2 or higher** (Gate 5 T3 level 2: "You can be invaded"). Notoriety 4 and up lets a **second invader** join (C.2), led by a rank-5 Lieutenant (Gate 5 T2).
- **Solo jobs only with Open Wire** (ED-175), which a player at **Notoriety 2 or higher** switches on at the job's start, so every Open Wire job is in a band (D3). The **+25%** is paid only if an invader drops in and the invasion is **contested** (A3: the invader stayed 3 real minutes, died to the crew, or the bag changed hands); it is an entry on the crew's inbound meter (X17). Only then does the job count as invaded for Notoriety. With Open Wire, a hunt (C.14) can be crashed too; for a co-op hunt the host switches it on, at crew Notoriety 2 or higher.
- **Collection runs** (C.15: "A pimp empire collection run is an invadable activity once the empire reaches rank 3"; Gate 5 E, T9 rank 3) are invadable at empire rank 3 and up, solo or co-op, without Open Wire, under the same bands. A Sovereign Crown invader who spoils one gets **+5 Rep**.
- **Turf.** On a gang's turf, that gang's players defend it (rank 1 and up). **Gangs at war** means only a gang feud called under F6, and only for the players it names: they can invade each other's crews anywhere (rank 3 and up, Gate 5 T2) for its 7 real days. No other war between players' gangs exists in this gate.
- **Timing.** Never in a job's first 60 seconds. The host is warned "Colours inbound" 10 seconds before the drop, 30 with Lo Pike's tip (C.2).
- **Limits (real time, A5).** One invasion per job. The same invader cannot crash the same host twice within one real hour unless a feud is open (C.2).
- **Counterplay before the drop** (C.2): the turf tax (halves the invasion chance for that job; priced by Gates 36 to 46 inside the J8 cap, as Gate 4 J8 gives it), Lo Pike's tip (30 seconds' warning), a lookout henchman (marks the invader's spawn corner), or routing through the Iron Cradle (no invasion while inside it).

### D3. The rank band (acceptance 3; ED-167, amended)

An invader is matched only to crews in their band, by **two tests, both required**:

| Invader's gang rank (T2) | Crew Notoriety they can be matched to |
| --- | --- |
| 1 Lookout, 2 Corner Boy | 2 (on their own gang's turf only at rank 1) |
| 3 Soldier, 4 Enforcer | 2 to 3 |
| 5 Lieutenant and up | 2 to 5 |

- **The rank gap, one way, effective rank on both sides (ED-182, amended by ED-209).** A player's **effective rank** is the highest of: their gang rank now, the highest gang rank they have held in any gang in the last **90 real days**, and their Notoriety + 1. A crew's effective rank is its highest member's. The invader's effective rank may be at most **2 above** the crew's. There is no lower limit: a novice may crash a veteran crew, as C.2's Lookout row and the table allow. Because the invader's measure remembers ranks held, switching gangs (which resets gang rank to Lookout, Gate 5 T2) does not open a lower band. The table's first column reads the invader's gang rank now.
- A **second invader** must also pass both tests.

So a novice crew with low Notoriety meets only invaders a little above it, and a player who never invades but grows notorious is still reachable. **Worked case:** a rank-1 player with a completed tower and a full Ledger is Notoriety 4 (Gate 5 C), effective rank 5: invaders of rank 5 to 7 can be matched (the table admits rank 5 and up at Notoriety 4), and a second invader can join, as Gate 5 C says. A rank-1 player at Notoriety 2 is effective rank 3: invaders of rank 1 to 5. A rank-8 Street Boss (effective rank 8 or more) can crash only a crew whose effective rank is 6 or more.

These are the numbers for C.2's "a rank-1 Lookout is not dropped into a Notoriety-5 crew" and C.4's rank band. (Version 2's two-way gap of 2 shut out every player who never invades; attempt 2, R-4.)

### D4. The invader's match (C.2, with numbers)

- **Arrival.** The invader spawns at their gang's nearest corner in the host's world with a gang car (C.2). They bring no cash (A3).
- **Winning.** Any one of C.2's three ends the job:
  1. **Take the loot** to their gang's **drop** (MI-118, below). The invader keeps **30%** of the bag, delivered home dirty (A3); the rest goes to their gang (no player gets it) and is lost to the host.
  2. **Drop the host** (down and not revived within 30 seconds): the job fails.
  3. **Run them dry**: the crew passes the job's timer or aborts.
- **Muscle Points** for NPC backup: **2 per crew Notoriety level**, **+2 on the invader's home turf**, **+1 per perk slot** (Enforcer's second Muscle slot, C.2). One soldier costs 1 point, a gang vehicle with two soldiers 3.
- **Respawn.** An invader who dies respawns at the corner after **20 seconds**; each death costs their gang 1 **Street Cred** for the match (start 5), and each point lost adds 10 seconds to backup arrivals. At 0 Street Cred the invader's next death sends them home.
- **Ending.** The invasion lasts until the job ends or **15 minutes** pass. An invader who is killed for the last time goes home and **drops a Calling Card** (C.4; F1); one who quits drops it too (A3).
- **The payoff.** The crew can offer tribute: a share of the haul from 10% to 40%, **never more than the J8 cap for the host's stage** (Gate 4 J8), which the invader may take (ending the invasion; X3; Rep −1 "took a payoff") or refuse ("Solid": +1 Rep per refusal, and +20 Rep at the season's end for refusing every payoff that season; C.2).
- **Tier 6 crossover** (C.2; D-66). If the crew's police heat passes the top during the job, the Dark Stalker comes for **both** sides (Gate 45).
- **Police stay AI** (C.2; R-3): they answer crimes in the host's world, against the crew and the invader alike.

**Invaders and the host's city.** An invader's crimes in the host's world raise C.13's footprint at **half** weight, and invaders together can hold at most **one step** of any one area's Crime Level (C.13's unit: the map's MA codes) at a time: an area already carrying an invader-added step takes no more from invaders until C.13's weekly cooling has removed it. So invaders cannot ratchet an area toward Militarized faster than it cools (a3 M-8); the host's own crimes are not limited.

**Visitors and the host's stores (ED-210).** C.13 makes every robbery move the store and harden it. In a host's world, a **visitor** (an invader, a raider, a Grudge holder, a revenge invader or a visiting competitor; not a co-op guest, whose crimes are the crew's and the host's) who robs a store or business does this:
- **It moves** (C.13, Rachel's call: "When you rob a place, it moves"), but visitors together can move **at most one store per area per real week**. Any further store a visitor robs in that area that week locks down instead: shutters drop, staff hide, nothing is taken, and it reopens unchanged when the visit ends.
- **The security tier is the robber's, not the host's.** The tier C.13 adds is remembered against the visitor's character: the store shows it whenever that visitor is in the host's world, and never to the host or the host's crew. **The owner remembers the visitor** (prices and bans) the same way, never the host.
- **Gate 4 I2's 20% cut** falls on the robber's own repeats, as I2 says; it never cuts the host's rates.
- **No entry, and no pickup.** The take is **visit loot** (A3): it cannot be dropped, handed over or stored, and when the visit ends or the visitor dies for the last time it goes back to the till, vault or truck it came from. It never reaches the host, the host's crew or another visitor, so a robbery by a visitor pays **nobody**, and the host has nothing to collect. That is why C.13's tier, the owner's memory and I2 rightly fall on the visitor alone: the host has neither robbed nor gained.
- **Visitors' crimes do not reset C.13's cooling.** An area's "long stretch with no crime" counts only the host's and NPCs' crimes; a visitor's crime, a robbery included, never restarts it. So visits cannot hold an area's invader step in place (a5 M-5).
- **What each player sees (a5 M-6).** The store's physical state (shutters, staff, guards on the floor) is the **host's tier for everyone** in the world. A visitor's own higher tier shows as a **response**: when that visitor draws or demands the till, the tier's extra guards arrive at the door on the owner's call, visible to all and hostile to that visitor only. A **lock-down** shows only to the visitor whose robbery caused it: they see the shutter drop and hear the owner through it ("Not you. Not this week."); to the host and anyone else the store stays open.
- **Competitors** visiting for a hosted event or a sponsor challenge are visitors under this rule (a5 M-11).
So the most visitors can do to a host's stores is one move per area per week, which costs the host the walk to find it again, and nothing lasting, and no robbery by a visitor pays anyone. Gate 36 builds relocation, tiers and their presentation under these rules (binding hand-off, XF-581 as updated).

**The drops (MI-118, carried with its critics' Fix lines; ED-168).** Each gang has one drop point, a physical place the bag must reach, with **two approaches** so the crew can cut the invader off (MI-118). The map thread sites them; this gate sets one per gang, including the three the critics asked for:

| Gang | Drop (MI-118's, and the critics' additions) |
| --- | --- |
| Castellano Commission | A bakery's back door |
| Volkov Bratva | The meat truck, **at a fixed loading bay** (Critic A's and C's Fix), so its two approaches hold |
| Red Lotus Triads | A laundry chute |
| Cártel del Eclipse | A boat ramp |
| **Sovereign Crown** (Fix) | A lowrider garage's roll-up door |
| **Kuro-Kai** (Fix) | A rooftop bike lift above a parking structure |
| **The street crews** (Fix): the Copper Tweakers, the Deadstock Cartel, Las Tóxicas, AntiFun, the Trailer Park crews | One drop per gang: each crew's own corner stash, a dumpster, a stairwell, a squat (the map thread sites one per gang, XQ-45) |
| The Velvet Syndicate (if XQ-44 holds) | A members-only club's service door |

Every drop keeps MI-118's canon check: not on L5, FG-55, Pier 7 or any seal site.

### D5. Why each side plays (C.2, with numbers; Gate 4 J8 inside I3)

- **The crew.** An invaded job that the crew completes pays **+15%** on its take; beating the invader pays a further **+10%** and **Take Their Colours**: the invader's gang colours as a trophy, certifiable at the Assay Office (T10), never sold (Gate 4 I14), dirty (I8). Invaded jobs add Notoriety's invaded-mission point (Gate 5 C). All of these are paid only for a contested invasion (A3) and are entries on the crew's meters (X17, X6, X18); for a given invader they are paid **at most once per real week** per crew, and for at most **3 invasions per real day** per crew. None of them rises with heat (Gate 4 I3).
- **The invader.** Rep per invasion (Gate 5 T2): job spoiled 10, host dropped 6, loot taken 1 per $50k carried to the drop, turf defended +4, gang at war +3. **Most Wanted**: Rep × (1 + 0.25 × (crew Notoriety − 2)), at most × 1.75. Loot Rep is capped at **10 per invasion**. Penalties (C.2): losing your gang's car −3, killing civilians on your own turf −1 each, a payoff −1. A turf raid, a feud raid, a feud won and a capture count as invasions for T2 and add no other Gate 5 act (Gate 5 D). Their Rep: a turf raid as E2 gives; a feud raid that carries anything out **10**; a feud won (F6) **25**; a capture **5**. All Rep won from other players is progression on A3's meter (X18), contested only, and counts at one tenth after the first event against the same world in a real week.
- **Perks** (C.2), one per two ranks: "Eyes on the Street" (marks the loot carrier), "Home Turf" (+2 Muscle on home turf), "Getaway" (+20% speed with the bag), "Hard to Kill" (respawn −5 seconds), "Solid" (the season bonus).

### D6. The Street Boss seat (C.2 rank 8)

Per gang, per real month (A5): the player with the most Rep that month among those of rank 7 holds the seat, the throne and the crown in the gang's HQ (C.2's rank 8; the map program's Gate 67, "drop points and HQ with its Street Boss throne", and map Gate 9's ES-143). The seat is shown in every world of that gang's players as the throne's nameplate.

---

## E. Base raids (C.3; XG-075, XG-109)

### E1. Who can raid (C.16 answered; ED-169, amended)

- **Turf raids** need gang rank **6, Captain** (C.2; Gate 5 T2). C.16's assumption is kept: a turf raid needs no open war or feud, and targets only players who are online **in their own world**. An owner who is visiting another player's world (as a guest or an invader) counts as away: their bases face only NPC attacks until they come home (A4).
- **Feud raids** need an open Grudge or a live Return Address (C.4; F). No rank is needed.
- **NPC attacks** (C.3: "NPC gangs can attack at any time") come whether the owner is online or not, at most **once per real day per base**.
- **The band for turf raids: two tests, both required.**
  1. **Notoriety.** The owner's own Notoriety is **2 or higher**.
  2. **Size band, both ways.** Base sizes run **Small, Medium, Large, Skyscraper, Island** (the island plots, Gate 4 E1's L6 to L8, are the fifth size). The raided base is **at most one size above and at most one size below** the raider's own largest base. A player with no base can raid only Small bases.
  So a starter's house is never raided by a tower lord, and a tower is only raided by someone with at least a Large base. Rank is not a test for raids beyond the raider's Captain rank: size and Notoriety protect newcomers, so a notorious owner who never invades is still raidable (MD-03: "invasions your spaces can be raided by invaders"). **Worked case:** the rank-1 owner of a completed tower at Notoriety 4 can be turf-raided by a Captain who owns a Large base or bigger.
- **The bully cut on turf raids.** A raid on a base **one size below** the raider's largest pays the raider only **half** of what they carry out; the other half stays in the owner's safe (the victim loses half as much). Like F4's, this pays the stronger side less because it is ahead: an exception to Gate 4 I9 that C.4 asks for (XF-567).
- **Feud raids** ignore the size band (the victim chose to answer), but keep F4's band and bully cut.
- **Never raided:** an Iron Cradle plot by a turf raid (C.3; feud raids still reach it); a player set to Offline (A4); a base in its first **24 real hours** after purchase.

### E2. The raid

- **Warning.** The owner is warned "Colours at the gate" **60 seconds** before the raider arrives and sees which way in the raider chose. **City bases** (C.3): lobby, roof, garage ramp or window-washer rig. **Island bases:** the dock, the beach, the helipad or the cliff stair; the raider arrives by boat or by air, from their gang car's slot (D4). If the owner is not in a mission, they may fast-travel to that base at once.
- **Length.** A raid lasts at most **15 minutes**. It ends early when the raider leaves, dies for the last time (2 respawns), or downs the owner (C.3: "downing the boss ends the raid"), or when the owner reaches the panic room (stalemate; nothing more is taken).
- **What can be taken.** Cash from the physical safe, up to the **loss cap** and A3's meters (X4), carried out in the raider's bags and vehicle (C.3). **One wall item per raid**: a no-cash prize to the raider's reliquary (X5; Gate 4 I14) or a boss head mount to the raider's base (X14; Gate 5 T10), never the Krane's head. **Equipment** (labs, bots, parts, modules) is **wrecked, never carried off**: it is repaired at Gate 4's repair prices, and the repair bill counts on the owner's outbound meter (W1); henchmen a raider kills count there at Gate 7 C6's replacement price. Once the meter is full, equipment is knocked out, not broken, and henchmen are downed, not killed (A3). The Krane's head is only defaced (Gate 8 B4). Garage vehicles and the sneaker wall are HQ-bound (A2): wrecked at most, never taken.
- **The loss cap.** **25%** of the safe per raid (C.3), less **5% per vault floor**, never below **10%**. Nobody is wiped out in a night.
- **Defence.** Henchman floors, the armory, turrets, trap floors, the base's bots, Brain-Linked meat shields (C.3; Gate 7 C5), the Trophy Hall's auras (Gate 4 I14; they work on defenders as in any fight), the panic room, and the Flash-Mob Riot for a Root Key holder (C.3).
- **What the raider gets.** Cash taken (dirty, home, X4), Rep (a turf raid: 15, plus 1 per $100k carried out, at most 10 from cash; D5), and, if they die for the last time or quit, a Calling Card left behind (F1).

### E3. Raid limits (real time; acceptance 3)

| Limit | Number |
| --- | --- |
| Turf raids on one player, by anyone | At most **1 per real day** |
| Feud raids between one pair | At most **2 per real day** (C.4) |
| NPC attacks on one base | At most **1 per real day** |
| A base's grace after purchase | 24 real hours |
| A base's grace after any raid ends | 2 real hours |

### E4. Gate 7's hand-offs: capture, the floor plan, the recluse's store (ED-170, amended)

- **Capture of crew.** A named crew member or one of the Retired (MI-153's legends; Gate 12 note, ED-225) downed in a raid (Gate 7: "left injured, never killed by one raid") can be **carried to the raider's vehicle and taken**. The captive **never leaves the owner's world** (A2): they are held off the map, in a lock-up the raider's gang keeps in that world, for at most **72 real hours**. The owner gets them back:
  - by paying the **ransom** the raider sets, at most 10 in-game days of that member's wage (Gate 7 C), dirty, an entry on both meters (X7). A ransom is not one of Gate 4 J8's five fees (A3) and is priced on its own; or
  - by a **feud raid** on the raider: every capture leaves a **Return Address** on the raider (72 hours of the raider's online time, A5), so no Calling Card is needed; reaching the raider's base frees the captive; or
  - by waiting: after 72 real hours (a protection window, A5) they come home on their own, injured.
  **At most one captive per raid, and at most two held from one owner at a time.** Henchmen are never captured (they die, Gate 7). Followers are never captured: Brain-Link reboots them (Gate 7 C5; Gate 12 note: the rule is ED-230's, written at Gate 7 C6).
- **The floor plan.** A walked-out henchman's floor plan (Gate 7 C6; MI-102) sells at the hiring hall to a feud rival for **$10k (Small), $25k (Medium), $75k (Large), $250k (Skyscraper or Island)**, dirty, a sink paid in the buyer's own world (it buys information, so no entry is made). For 7 real days it shows that base's module order and trap floors, and opens one more way in for one raid (a service door, or on an island a sea cave).
- **The recluse's store** (Gate 7 C7) is raided like a Small base, under E1 to E3; she is downed, not killed. Her store holds up to $200M (Gate 7 C7), so a Small-base raider could reach a rich safe; the loss cap (E2) still binds, and this stays on Rachel's veto list.

---

## F. Blood feuds (C.4; XG-076, XG-109; acceptance 3)

### F1. The Calling Card

An invader (gang invasion, turf raid or feud round) who is **killed** for the last time drops a **Calling Card** at the place they fell (MD-03: "if you have attacked someone and they kill you you leave behind a type clue to were you are located"). **Quitting counts as being killed** (A3's quit rule): an invader who quits, disconnects or reloads mid-visit drops the card where they stood. An invader who wins, or whose visit ends on the timer, drops nothing. The card is a physical clue pointing to their world and one of their bases, or, if they own none, to their Alibi hotel, where what they own waits at the front desk (Gate 8 ED-161) (C.4: a matchbook, a parking ticket, a dry-cleaning tag, a torn patch of colours). A feud round against a player with no base is fought in that hotel's garage level: it is a round like any other (F3, F6), but there is no safe, and the front desk is HQ-bound (A2), so it carries nothing out. It lies there **10 real minutes** (Gate 7 B4's drop time).

### F2. The Grudge and the Return Address (ED-176, amended by ED-207)

The token version 3 called the Vendetta is renamed the **Grudge** (the word "Vendetta" names a feature of a patented nemesis system: `../reviews/gate-09/research/report_outside.md`, section 4). It is held in the holder's Grudge Book (A2).

- **Picking up the card opens a Grudge.** The holder can invade the card's owner's world **whenever that player is online** (A4: not while they are away) (MD-03: "they can invade your game when ever they want"), and go for the named base. No matchmaking, no Notoriety requirement (C.4). **The Grudge belongs to its holder:** it lasts until the holder uses it or lets it go (F6), never runs out on a timer, and nothing the other side does or pays can burn it. **It buys one feud round:** the holder uses it in person, or, if the card's owner is offline or away, by a hitman contract (F5; C.4: "Offline targets can only be hit by contracting it out"). Either way it is spent. The feud goes on only if the other side answers (the Return Address below), and a new card comes only from a new kill.
- **Answering it leaves a Return Address** on the answerer (C.4; MD-03: "temp tag that allows someone to raid you") for **72 hours of the answerer's online time**, starting when the round's result has been applied in both worlds (A5, A8). During it, the other side can raid back. It cannot be run out by playing in other worlds or staying away; it runs out only by play.
- **Feud Heat** rises by 1 per exchange, from 1 to **5**.
- **What bounds the drain** is not the token's life but A3's outbound meter (everything other players take from one world in a real week), F4's band and bully cut, F5's halving per repeat contract, and E3's two feud raids per pair per real day.

### F3. What Feud Heat changes (C.4's two lines reconciled; ED-171)

C.4 says each round brings "higher loot caps" and also that "the 25% loot cap from C.3 still applies". This gate reads both: the cap rises with Feud Heat but never past a ceiling, so nobody is wiped out in a night.

| Feud Heat | Loss cap per feud raid | Trophy at stake | The world hears |
| --- | --- | --- | --- |
| 1 to 2 | 25% (C.3) | — | Nothing |
| 3 to 4 | 30% | The rival's colours | Radio DJs name the feud; graffiti on both bases |
| 5 | 35% (never higher) | The rival's best trophy: colours, cane or the tower's roof sign (C.4) | The feud makes the news; the tour bus points at both bases |

Vault floors lower each figure as in E2 (never below 10%).

### F4. Fairness in numbers (C.4's "rank band"; ED-092)

- **Online only** (C.4). An offline target can be hit only by **contracted NPC hitmen** (F5).
- **The feud band is Gate 5's (ED-092):** the two players are in band if their **effective ranks** (D3: the highest of gang rank now, the highest held in 90 real days, and Notoriety + 1) are **within 2**, **or** their Notoriety is **within 1** level, so a gang switch never moves a player out of band. (Version 1's base-size test is withdrawn; the size band binds turf raids only, E1.)
- **The bully cut.** A feud round fought **outside** the band pays the stronger side (higher **effective rank**, D3, or higher Notoriety if those tie) only **half** of what they carry out; the other half stays in the victim's safe. The stronger side still drops a card if killed, as C.4 says.
- **Caps:** 2 feud raids per pair per real day (E3).
- **A newcomer who invades a veteran** can be hunted back; the veteran's share is cut as above.
- The bully cut is an exception to Gate 4 I9 (no payout changes because a player is ahead), asked for by C.4 (XF-567).

### F5. Contracting it out (C.4)

A Grudge holder may spend the Grudge on a hitman contract at the hiring hall (MI-102) when its target is offline or away (A4). The price is a Gate 4 J8 fee, "No more than 10% of the target's hourly income": Gate 45 sets it inside **the J8 cap for the target's effective stage** (A3); the placeholder is the cap itself, **$10k (S1), $85k (S2), $400k (S3), $950k (S4)**, dirty or clean, a sink paid in the hirer's own world. The hitmen fight the base's henchmen with no player present; if they win, they carry out **half** the normal loss cap, through A3's meters, and the hirer gets it, dirty (X8; C.4: "a smaller payout").
- **One contract per Grudge** (F2): it spends the card.
- **Repeat targets** (Gate 4 I2; C.13): each contract on the same target within **30 real days** of the last, by anyone, carries out half as much again (half the cap, then a quarter, then an eighth).
- At most **one contract per target per real day**, counted inside E3's NPC limit. Hitmen never capture (E4) and never harvest (F7).
- The result reaches the target's world as A8 gives, and the target hears who paid for it, which gives them a **Return Address** on the hirer: 72 hours of the hirer's online time, starting when the result has been applied in both worlds (A5).

### F6. How it ends (C.4; ED-176, amended by ED-207)

Only a token's holder can end their own side of a feud, and every way a feud ends keeps the two players apart afterwards (MD-03: "it will be unlikely that they will find you again in a random invasion").

- **Let it go.** A holder burns their own Grudge, or leaves a Return Address they hold unused until it runs out. The hunted side's way out is MD-03's: **don't answer**, which makes no new exposure. When neither side holds a live token, the feud closes, and the two players are kept apart by matchmaking for **30 real days**, then matched at one tenth of the normal weight.
- **The sit-down.** Either side may propose one; it happens only if the other **accepts**, and it is held in the accepting side's world, on neutral ground (MI-040's espresso court, or a Troop 66 cookie table under the Sacred Cookie Truce, where nobody may draw). Each side pays its own price, **Feud Heat × $2k (S1), $17k (S2), $80k (S3) or $190k (S4)** by its own effective stage, clean or dirty, a sink paid in the payer's own world, so no entry is made. This is a one-off price, not one of Gate 4 J8's fees (Gate 5 B: "a one-off price, not the running tribute Gate 4 J8 limits"). By both sides' consent every Grudge and Return Address between them is burned. Both get **Made Peace**: neither can open a new Grudge on the other for **30 real days**, and they are kept apart by matchmaking as above. A side that does not turn up within **10 real minutes** of the agreed time pays nothing, loses **3 Rep**, and the feud goes on.
- **No buying out.** Nothing one side pays can burn a token the other side holds. (Version 3's "buy peace" is withdrawn: it let the target cancel the holder's right, against MD-03, ED-204.)
- **Win it.** Win three feud rounds in a row and take the trophy at stake (F3; X6), certifiable under T10, never sold (Gate 5 T15; Gate 4 I14). The feud is recorded as won (Gate 5 T15), and the winner's own tokens against the loser are spent. The loser's live Grudge or Return Address, if any, **survives the win**, because only its holder can end it; once the loser lets it go or uses it, the feud closes with the same separation.
- **Gang feuds.** At Feud Heat 3 or more, either side may call in their gang, **once per feud**. The war is **between the feuding pair and their crews only** (the players who fought on either side in one of its rounds): for **7 real days** each of them can crash the other side's jobs anywhere (D2's rank-3 rule, for these players alone). Nobody else in either gang is drawn in. This narrows Gate 5 T15's "Can drag both players' gangs into a turf war" to the players who fought (XF-566). A feud never drags in Troop 66 (D-61).
- **A duel never starts a feud** (Gate 2), and a sponsor challenge's revenge is one-off (G5).

### F7. Chrome harvesting between players (SB-011; ED-105; ED-177; Gate 31 builds the rest)

SB-011 (Second-Hand Arms, adopted): "If an invader or feud rival downs you, they can harvest one part (never more per fight)."
- **When.** In an invasion, a raid or a feud round, a player who downs a chromed rival may harvest **one part per fight**, only if **both** of ED-105's conditions hold: effective ranks (D3) **within 2 and** Notoriety **within 1**. Outside that band, no harvest.
- **The kit.** The **cutter kit** ($10k, Gate 4 F093) may be carried into another world as gear (A3). Cutting takes 8 to 20 seconds on the ground, exposed (SB-011).
- **The meters, at the cut (ED-211).** Before the cut starts, the game checks both meters (A3): the victim's outbound room at the part's **Gate 4 new price** (what the victim has really lost, as W1 counts replacement), and the harvester's inbound room at **Mister Spare's price**. Both are reserved at once. If either has no room for the part, the cutter will not bite: the part stays on the body, and the harvester may choose another part that fits or leave it.
- **Where the part goes.** A host who harvests an invader sends the part to Mister Spare's fence in the host's own world (X16). A visitor who harvests a host carries the part home in the ice cooler when the visit ends (X11), straight to Mister Spare's fence in the visitor's world (SB-011), dirty, with the victim's name on it. Either way it is an entry, and Mister Spare **holds** it before he sells it: until its harvester has been online in their own world for 72 hours, and at least 7 real days (A5). It is paid to the harvester at 30% to 60% of new (Gate 4 F094) when the hold ends, against the room reserved at the cut; nothing is paid before.
- **The victim.** Wakes with the hook-and-strap temporary prosthetic (SB-011). Being harvested gives the victim a **Grudge** on the harvester, with or without a card (SB-011: "starting a feud (C.4) to recover it is allowed"). A feud raid that reaches the harvester's base takes the part back while Mister Spare still holds it, which cancels the entry and returns both reserved rooms (it is the victim's own, A3); after the hold it is sold. **The rooms come back whenever the part goes back** without reaching the harvester: a take-back, a visitor harvester who dies for the last time before the visit ends (the part returns to the host as visit loot, A3), or a cut the victim recovers in the same fight. Staying away or offline does not run the hold down (A5).
- **Never** from Troop 66, a minor or a civilian (SB-011's canon check). Gate 31 sets the parts, quirks and ice timing.

---

## G. Hosted competitions and sponsor challenges (XG-119; acceptance 5 and 6)

### G1. Hosting

Any player whose standing at a venue lets them enter its events (the game's spec gate sets it, from Gate 6's brackets and Gate 5 T4) can **host** an event in their own world: they pick the bracket (T1 to T5), the buy-in from Gate 4's band for that game, and **public** (matchmade and listed) or **private** (invited only). Players join as guests (A3) with their own kit, held to the bracket's Kit Rating rules (Gate 6 C). Empty places are filled by NPC rivals.

### G2. Money and what travels

- Buy-ins and purses follow Gate 4 (I5: a purse is paid once per event instance). A visitor's buy-in is paid **from their own world's safe** when they join (X12: they carry no cash). A **sanctioned** event's buy-in is paid in **clean** cash only (Gate 4 I8); a street event's in either. Winnings are delivered home in the colour Gate 4 I8 gives. The part of a purse made of other players' buy-ins is an entry on the winner's inbound meter **whoever wins, the host included** (X9); the rest of the purse, which Gate 4 funds for the event, is ordinary pay.
- A visitor's vehicle, bot or rig for a machine game comes from their own garage or workshop as the event's **entry** and goes home with its damage after the event (Gates 61, 62, 66, 67). A pink-slip stake moves one car (X10; XF-329).
- Titles and Ledger entries are earned in the winner's own world (T10, T4): the visitor's win is recorded in their world and shown as a result in the host's.
- Pairs of players are bound by A3: a purse paid to one of a pair is the purse less the other's buy-in, and a pink slip between a pair is void.

### G3. Broadcast moments (C0 j; XD-05; Gate 74 builds the template)

**Every** hosted event, public or private, and every sponsor challenge runs the broadcast (XD-05: every competition carries it). A private event differs only in that it is **unlisted** and **cannot be challenged** (G4); its broadcast still runs. Each game's spec gate lists its own plays; this gate fixes the moments every one of them shows:

| Moment | What is shown |
| --- | --- |
| **The entrance** | Each competitor's walk-in or roll-in, with their gang colours, title, record and Notoriety on screen; camera flashes |
| **The stakes** | The pot, the buy-ins, any pink slip or trophy on the line, and the bracket; a sponsor challenge's fee and Bates's banner |
| **The rivalry** | What the commentators talk about: past meetings, an open feud (Feud Heat, F3), a gang war, a sponsor challenger's callout |
| **The plays worth a replay** | Each game's list (its spec gate); every lead change, knockout or finish line is replayed from two angles |
| **The crowd's cues** | Cheers on a big play, boos on a foul or a dodge, chants for the home favourite, flashes at the finish |
| **The result** | The winner's moment: the announcer's call, the replay, the podium or the belt; in a sponsor challenge, the challenge's Presence boost (Gate 4 E3) |

### G4. Sponsor challenges (XD-05; XQ-27 to XQ-29; ED-027 to ED-029, ED-073; ED-172, amended)

Rachel's words: "find a player competing, got enogh money and gear you can challenge that player mid game by paying the event sponsor bates pharmasuticals, and troll the host lol. all though he may kill you after the game lol."

- **Finding one (reach across worlds).** The challenge board in any Bates storefront lists live **public** events in other players' worlds in the challenger's brackets (Gate 6), and marks any host whose revenge on the viewer is still pending (G5; O-4). A private event is never listed: a host who wants no challengers runs it private. Its broadcast still runs (G3).
- **Paying.** The challenger pays Bates Gate 4 E3's fee (SC1 $250k, SC2 $1M, SC3 $5M against a player; half against an NPC champion), clean cash, from their own safe (X12). Bates keeps it, win or lose.
- **Gear.** The challenger must meet the event's bracket (Gate 6 C), as every entrant does: "got enogh money and gear".
- **Where it runs.** In the **challenged player's world** (XQ-27); a challenge against an NPC champion runs in the challenger's own world, at that champion's event there: the challenger joins mid-event as a guest, taking an NPC's place or a head-to-head heat the game's spec gate defines.
- **Trolling the host (XQ-28).** The challenged player is the host. The challenger gets the broadcast's **callout**: one taunt line on air before the start, and three emotes during the event that the crowd reacts to. The announcer plays along (Gate 74).
- **What a win pays.** Never cash (Gate 4 E3): the broadcast moment, the challenge's Presence boost, and a challenge trophy for the base (X6; I14).
- **The host's revenge (XQ-29):** G5.
- **Limits** (Gate 4 E3): one challenge per player per event; the same rival once per real day.

### G5. The host's revenge (XQ-29; ED-029, ED-073; ED-178)

Rachel's words: "all though he may kill you after the game lol."
- **Who and where.** After the event, the challenged host may **invade the challenger's world once**, within **24 real hours**, the next time both are online. The target is the challenger **in free roam**: this is an exception to B1's rule that a solo player outside Open Wire is never invaded, as F2's Grudge invasion is. It never lands in a story mission (B1); if the challenger is in one, the revenge waits until it ends.
- **Warning and length.** The challenger gets **60 seconds'** warning ("Bates says hi"). The revenge lasts up to **10 minutes**, or until one side is downed.
- **Risks.** If the host downs the challenger, the challenger bears Gate 7 B4's ordinary death costs **in their own world**. The host is a visitor under A3: they bring no cash, and if downed they go home as any visitor does. No entry is made either way except the winner's Rep (X18).
- **What it pays.** A revenge win gives the winner **+5 Rep** (T2). No Calling Card is dropped and no feud starts (ED-029); a feud starts only if either side then invades the other again (C.4).
- **An NPC champion's revenge** (ED-073): **4 of the champion's crew soldiers**, sent once, under the same warning and length. **Troop 66 never takes revenge** (D-61; XQ-11).
- **Dodging.** Going Offline (A4) does not erase it. If the host was online in their own world at some time in the 24 hours and the challenger was not reachable at any of those times (Offline, away, or never in free roam), the challenge board marks them **"ran"** and they lose **3 Rep**. If the host never came online, the revenge lapses with no mark.

---

## H. The souls-like feel (MD-03)

Rachel's words: "invasions your spaces can be raided by invaders ... once you die as an invader you go back to your game, if you have attacked someone and they kill you you leave behind a type clue to were you are located, and they can invade your game when ever they want blood fued type thing, but if you invade back then you leave a clue which is temp tag that allows someone to raid you, so you can let it go or invade, if you choose not to invade, it will be unlikely that they will find you again in a random invasion, similar to souls like games".

How this gate delivers it:
- **Invasion comes into your live session**, uninvited, with a short warning (D2; E2): the dread of "Colours inbound".
- **Death as an invader is cheap but leaves a trace** (A3; F1): you go home, and your card lies where you fell. Quitting does not dodge it.
- **The clue is physical** and points to a real base (F1).
- **The hunt is yours to time, and yours alone:** the Grudge never expires, only you can let it go, and nobody can buy it off; you use it whenever they are online (F2, F6).
- **Answering costs exposure** (F2: the Return Address, 72 hours of your own play, which no absence runs down).
- **Letting go is real** (F6: don't answer, and you are 30 days apart, then rare).
- **Help comes from strangers too** (C4's ring-for-help phone).

---

## I. Numbers at a glance (acceptance 3)

| Rule | Number |
| --- | --- |
| Crew size | Host + up to 3 guests |
| Invadable from | Crew Notoriety 2; second invader from 4 |
| Invasion band | D3's table, and the invader's effective rank at most 2 above the crew's (effective rank: the highest of gang rank now, the highest held in 90 real days, and Notoriety + 1) |
| Warning | 10 s (30 s with Lo Pike); raids 60 s; revenge 60 s |
| No-invasion window | First 60 s of a job |
| Invasion length | 15 minutes |
| Invader respawn | 20 s; Street Cred 5 |
| Contested outcome (pays any minted reward) | Invader stayed 3 real minutes, died to the crew, or the bag changed hands |
| Invader's cut of the bag | 30% |
| Open Wire | Notoriety 2+; +25% pay, only if contested |
| Invaded job completed / invader beaten | +15% / +10% more; once per invader per crew per real week; 3 invasions per crew per real day |
| Invaders and Crime Level | Half weight; at most one invader-added step held per area |
| Visitors and the host's stores | One store moved per area per real week by visitors; the tier and the owner's memory on the visitor; no entry |
| Tribute | 10% to 40% of the haul, never above the J8 cap for the host's effective stage |
| The J8 cap (Gate 4 J8: turf tax, protection, tribute, Lo Pike's tip, hitmen only) | $10k / $85k / $400k / $950k by the target's effective stage (S1 to S4) |
| Inbound meter, per receiving world per real week | Money $200k / $1.7M / $8M / $19M by effective stage; 2 trophies; 150 Rep and 2 Notoriety points per character |
| Outbound meter, per losing world per real week | $400k / $3.4M / $16M / $38M by effective stage (cash, fees, takings, stakes, items, wrecks, henchmen killed) |
| Rep from one opponent world | Full once per real week, then one tenth |
| Pairs | Shared crew, party or private event in 7 real days, friends, or linked accounts: entries void (X1 aside) |
| Raid rank | Captain (6); owner's Notoriety 2+; base one size up or down (five sizes, Island the fifth) |
| Raiding down a size | Half share (bully cut) |
| Raid length | 15 minutes; 2 respawns |
| Loss cap | 25% (−5% per vault floor, floor 10%); feuds 30% at Heat 3, 35% at Heat 5 |
| Raid limits | 1 turf raid per target per real day; 2 feud raids per pair per real day; 1 NPC attack per base per real day |
| Grace | 24 h after purchase; 2 h after a raid |
| Calling Card | Dropped when killed (a quit counts); 10 minutes on the ground |
| Grudge | One feud round (in person, or a hitman contract if the target is offline or away); only its holder spends it or lets it go |
| Return Address | 72 hours of its bearer's online time, from when the result is applied in both worlds (also after any capture or contract) |
| Feud band | Ranks within 2 or Notoriety within 1 (ED-092); outside it, half share |
| Harvest band | Ranks within 2 and Notoriety within 1 (ED-105); one part per fight; both meters checked at the cut (outbound at the part's new price, inbound at Mister Spare's); Mister Spare holds it 72 online hours of the harvester and at least 7 real days |
| Let it go; Made Peace | 30 real days apart, then one tenth weight; no new Grudge for 30 days after a sit-down |
| Sit-down | Both must accept; Feud Heat × $2k / $17k / $80k / $190k each by own effective stage; no-show −3 Rep |
| Feud Rep | Feud raid 10; feud won 25; capture 5 |
| Contracted hitmen | Inside the J8 cap for the target's effective stage (Gate 45; placeholder the cap); half the loss cap; halved again per repeat on a target within 30 days |
| Capture | Held up to 72 real hours in the owner's world; ransom up to 10 in-game days' wage, through both meters |
| Floor plan | $10k / $25k / $75k / $250k by base size; 7 real days |
| Saves (A8) | One rolling save per Era 2 world; no load undoes an entry |
| Raid takes | One wall item (prize or head mount); one captive, two held at most |
| Sponsor challenge revenge | One invasion within 24 real hours; 10 minutes; +5 Rep; "ran" −3 Rep |
| Seasons and player boards | The Wall weekly; seasons and the T13 boards real calendar months, UTC |

---

## J. Questions, conflicts, ideas and links

**Open questions:**

| XQ | Question | Owner | Working assumption |
| --- | --- | --- | --- |
| XQ-44 | May players join the Velvet Syndicate (Rachel's "G-Mafia", P-14) as a gang in Era 2 (D1)? Its crews are the story's if never recruited (SYS-21) | Story thread | Yes, as a syndicate, with no story character named in it |
| XQ-45 | Do C.2's street gangs (the Copper Tweakers, the Deadstock Cartel, Las Tóxicas, AntiFun, the Trailer Park crews) each get a corner and a drop in the map's houses? | Map thread | Yes; the map thread sites each gang's corner and drop (D4) |

**Rachel's veto list from this gate:** the sci-fi factions are not joinable yet (ED-016, carried); offline bases face no PvP (ED-164); turf raids need no war or feud (ED-169); the Feud Heat cap rises to 35% (ED-171); the recluse's $200M store raids as a Small base (E4); the host's revenge reaches a solo player in free roam (G5; ED-178); a sponsor challenge reaches only public hosted events and NPC champions' events, never a private event or a player's solo play (G4; XD-05 narrowed; ED-172); invaders respawn (D4: 20 s, Street Cred 5; raids 2 respawns; a narrowing, listed below); one rolling save per world (A8; ED-179); Barnacle Davey is a solo duel (ED-183); **new in version 4:** the two meters and their figures, which also cap honest winners (A3; ED-206); the token renamed the Grudge, and buy peace withdrawn (F2, F6; ED-207); exposure windows on online time (A5; ED-208); an island base counts as H3 for the stage (A3; ED-209); **new in version 5:** visitors move at most one store per area per real week, and a visitor's security tier and the owner's memory attach to the visitor, never the host (D4; ED-210, a narrowing, listed below); a harvest is metered at the cut (F7; ED-211).

**Narrowings of Rachel's words (ED-204's rule: each quotes the words, names the binding rule that forces it, is the least narrowing that serves it, and is listed here):**
- MD-03, "they can invade your game when ever they want": the Grudge invades only while its target is online (A4), because C.3 binds PvP to live sessions ("PvP raids only happen while you are online, as in souls-likes") and ED-164 keeps offline bases free of PvP; offline or away, the holder spends it by contract (F5), as C.4 gives. Nothing else limits when the holder strikes.
- XD-05, the sponsor challenge "find a player competing": reaches public events only (G4), because a private event cannot be found (ED-172).
- C.4's "higher loot caps": rise to a 35% ceiling (F3), because C.4's own "the 25% loot cap from C.3 still applies" and acceptance 3 forbid a wipe-out (ED-171).
- MD-03, "once you die as an invader you go back to your game": read as the **last** death, after the respawns D4 gives (20 s, Street Cred 5; raids 2 respawns), because Gate 7, a passed gate, keeps invader respawn (its section F row for Gate 9: "invader respawn stays C.2's") within its death rules (B4). The least narrowing: one death still sends a raider home once their 2 respawns are spent, and every last death drops a Calling Card (F1).
- C.13, "When you rob a place, it moves" (Rachel's call): in a host's world, visitors together move at most **one store per area per real week**; any further store a visitor robs there that week locks down instead (D4; ED-210). The binding rule is Gate 9's acceptance 3 as ED-202 reads it (no loss another player can sustain without limit). It is the least narrowing that serves it: the first robbery still moves the store, and the tier and the owner's memory still fall on the robber, as C.13 intends ("it gets harder" for the one who robs); only the host is spared the repeat.

**Changes to passed gates (ledger):** Gate 5 C's default (the host's Notoriety for a crew) becomes the crew's highest member's (ED-166; XF-563). Gate 5's season clocks run on real time between players (ED-165; XF-564). Gate 5 T15's gang war is narrowed to the feuding players (F6; XF-566). The bully cut is an exception to Gate 4 I9 (E1, F4; XF-567, for Gate 92). A visitor's death costs narrow Gate 7 B4 (A3; XF-577); a visitor's visit loot is never left "for anyone to take" (A3; XF-597). F4's and F7's bands read effective rank (D3) where ED-092, ED-105 and Gate 5's hand-off say gang rank (ED-092 and ED-105 amended; XF-596). An island base's place on Gate 4 G's holding ladder (A3; XF-578, for Gates 4 and 89). The progression meter (150 Rep and 2 trophy Notoriety points a week from other players) against Gate 5 G's T2 pacing (A3; XF-580, for Gate 92). Visitors' store robberies under C.13 (D4; XF-581, binding Gate 36).

**Ideas (C0 g).** MI-118 lands here (Gate 1 E) and is carried with all three critics' Fix lines (D4). **Declined ideas, not used:** MI-119 (the throne houses) and MI-120 (the Cold Trail) were both declined by the map's critics. Version 1 linked them; versions 2 to 4 do not. The Street Boss throne stands on C.2 and the map program's Gate 67 (D6); the Calling Card stands on C.4 alone (F1). SB-011 is carried for its multiplayer part (F7) and lands at Gate 31. The XE-03 idea man's pitches are research input, not adopted ideas: pitch 1's single meter and pitch 2's holder-owned tokens shaped A3 and F6 as the author's fix; pitches 3 to 5 were not used (the diagnosis says why).

**Links to other gates:**

| Gate | Takes from this gate |
| --- | --- |
| 2 | Field 21 is filled by B2's mode for every row |
| 4 | The effective stage as every cap's key (A3); the J8 cap for J8's five fees only; the meters (A3); I2's repeat rule for hitmen and Rep from one opponent; the bully cut as an I9 exception; Open Wire, invaded-job pay and the Most Wanted multiplier inside I3; the floor plan; clean buy-ins for sanctioned events; the catalogue X1 to X19 and W1 (W1 now with cars in the bay and the head's restore); the island's holding rung (XF-578) |
| 5 | Head mounts carried out (X14; T10 and C); T15's war narrowed (F6); crew Notoriety is the highest member's (C2); one real-time clock for seasons and player boards (A5); T2's Rep numbers (D5, E2, F6, G5) and the progression meter (A3); ED-092's band for feuds (F4) and ED-105's for harvesting (F7), both read on effective rank (D3; ED-092 and ED-105 as amended; XF-596) |
| 6 | Brackets gate hosted events and sponsor challenges (G) |
| 7 | Visitors' death (A3; XF-577); visit loot returns to its source or the host, never left for anyone to take (A3; XF-597); co-op downs (C3); the revenge's death costs (G5); capture, the floor plan and the recluse's store (E4); henchmen killed by players count on the outbound meter (W1) |
| 8 | Multiplayer from Day 1; Era 1 and the postgame single-player (A6); the head defaced only (E2); a baseless player's things at the Alibi front desk (F1; ED-161) |
| 21 | The sci-fi factions stay contracts only (D1) |
| 31 | Chrome harvesting between players (F7; X11, X16; Mister Spare's hold) |
| 35 to 46 | Every crime's invadable flag (B2); the turf tax's price inside the J8 cap (D2); police stay AI (D4); invaders' Crime Level step per area (D4); **Gate 36** builds C.13's relocation and tiers under D4's visitor rules (one move per area per real week; the tier and the owner's memory on the visitor; I2 on the robber; the take is visit loot and returns to its source; visitors' crimes never reset cooling; the host's tier shown to all, the visitor's tier as a response, lock-down shown to the visitor only) |
| 42 | The Velvet Syndicate's racket, and its kit if XQ-44 holds |
| 45 | Tier 6 crossover in invasions (D4); the hitmen's price inside the J8 cap (F5) |
| 46 | Player-posted contracts (A3, X13), inside the inbound meter |
| 47 to 54 | Hunts invadable only with Open Wire (D2); the bosses that need other players (A4); Davey's duel solo (49); Kuthulu at 4 (50); head mounts (X14, 53) |
| 55 to 75 | Hosting, visitors' entries and winnings, the broadcast moments, sponsor challenges and revenge (G); every new prize between players is a catalogue row under the meters |
| 62 | Pink slips (X10) inside both meters |
| 67 | Bolt Club heads between players (X15) |
| 74 | G3's moments and G4's callout become the broadcast template |
| 80 | The sneaker wall is HQ-bound (A2) |
| 87; 89 | Raids, loss caps, limits and grace (E); the size band with the island; the Iron Cradle plot; the island's stage rung |
| 92 | The meters' figures, the contested-outcome threshold and the progression caps are tuned here, never removed |

---

## K. Record (author's self-check against the acceptance)

1. **Every activity in the register has its mode.** B2 gives all 146 rows (XG-001 to XG-146) a mode and how, with rule and world rows marked.
2. **C.16's open items on raids and offline PvP** are answered: turf raids from Captain rank with no war needed, online targets in their own world only (E1); offline bases face only NPC attacks and contracted hitmen (A4; F5).
3. **Anti-griefing rules are numbers** (read with ED-202: no player can impose on another a loss uncapped per event or sustainable without limit; everything a world gains because of a visit passes one receiving-side cap keyed to the effective stage): D3's one-way gap on effective ranks, E1's two tests and bully cut, F2's one round per Grudge, F5's repeat rule, E3's limits, F4's band and bully cut, F6's separation and the gang war's scope, A3's two meters, contested outcome and pair rule, A8's save rule, D4's Crime Level step and visitors' store rule, F7's harvest metered at the cut, I.
4. **XQ-16** is carried (D1; ED-016): the sci-fi factions and the Men In Suits are not joinable; Troop 66 never.
5. **Every competition lists its broadcast moments** (G3), private ones included.
6. **The sponsor challenge's reach and the host's revenge** follow XQ-27 to XQ-29 (G4, G5; ED-027 to ED-029, ED-073).
7. **C0.** (a) per ED-205, what this gate itself specifies (visits, saves, co-op, offline play, hosting) is specified here; C.2 to C.4's full R-4 treatment is Gate 89's. (b) no contradiction of canon: story missions never invaded, revenge included; no story line names a visitor; police stay AI (R-3); Troop 66 never in any mode and never takes revenge; P-14's names used (D1). (c) all Era 2, from Day 1 (A6). (d) every J8 fee (tribute, the turf tax, Lo Pike's tip, protection, hitmen) sits inside the J8 cap for the target's effective stage; Open Wire's +25% needs Notoriety 2 and a contested invasion; nothing reaches a world because of another player outside A3's door and meters (a visitor's take from an NPC source is visit loot and reaches no one), and no load undoes an entry (A8); prices are listed for Gate 92. (e) new names: "the Grudge" (renamed from "Vendetta" after the outside report's flag), the three faction kits, "Colours at the gate", "Bates says hi", "ring for help" are descriptive; the drop names are MI-118's; all go to Gate 95's name screen with Gate 3's rules. (f) R-8: no minor or scout is a target, guest, captive or harvest. (g) MI-118 carried; MI-119 and MI-120 declined and not used. (h) XQ-44 and XQ-45 pending. (i) the R-9 sources are listed. (j) G3. (k) Troop 66 follows XQ-11. (l) no chores: ring-for-help, hosting and the revenge are choices.

**The attack test.** Every mechanic against the five attacks the critics used, in money and in progression. "Meters" means A3's inbound and outbound meters by effective stage; "void" means the pair rule.

| Mechanic | An alternate account | A staged trigger, then quit | Absence or reload | Host and visitor swapped | Buying a right off |
| --- | --- | --- | --- | --- | --- |
| Co-op cut (X1) | Equal share of a job the alt played: earned by play; Rep only from jobs, not from the host | A quitting guest forfeits the cut | Rolling save (A8) | No row pays the host from a guest | No right involved |
| Invasion: bag, tribute, bonuses (X2, X3, X17, D5) | Linked: void; unlinked: inbound meter, colours on the trophy meter, Rep one tenth after the first event per week | No contest, no pay; the quitter drops a card | Rolling save; entries made when the result stands | Invader's take and crew's bonuses each pass the receiver's meter | Tribute is the crew's choice inside the J8 cap |
| Turf raid (X4, X5, X14, W1) | Void, or both meters; one wall item per raid | An owner who quits counts as downed, through the meters | A raider who reloads counts as killed; an away owner faces only NPCs | The raided world's outbound meter bounds every raider together | No right involved |
| Feud round, hitmen (X8) | Void, or both meters; repeat contracts halve | A quitting invader drops a card | Return Address counts online hours (A5); offline targets only by contract, through the outbound meter | Each side's losses pass its own outbound meter | Impossible: only the holder ends a Grudge (F6) |
| Capture, ransom (X7) | Void, or both meters | No ransom without a raid that stands | Captive home after 72 real hours; the raider's Return Address counts online hours | One captive per raid, two held at most | The ransom buys the captive back, not a right |
| Harvest both ways (X11, X16) | Void, or both meters checked at the cut (outbound at the part's new price, inbound at Mister Spare's); no room, no cut | No harvest without a downed rival in band | Mister Spare's hold counts the harvester's online hours; a take-back returns both rooms | Host and visitor harvests are rows of the same kind | Take-back is by feud raid only |
| The host's stores (C.13; D4), visitor's side | An alt invading to rob the host's stores moves at most one store per area per week; the tier and the owner's memory fall on the alt, never the host; the take is visit loot and returns to the till (A3), so the alt gains nothing | A staged visit that robs and quits: the store still counts toward the one move a week; the take returns to its source | Rolling save; the move is world state; visitors' crimes never reset C.13's cooling | A host robbing a visitor's stores is impossible (visits are always to the host's world); a raider, Grudge holder or visiting competitor is a visitor here | No right involved |
| The host's stores, **host's side** (a5 R-1) | **Money:** an alt robs at Gate 4 A01's rate (about $150k an hour at S1, three quarters of the S1 inbound meter); none of it can be dropped, handed over or left on the alt's body, and all of it goes back to the till when the visit ends or the alt dies, so the host collects **$0**, nothing passes any meter, and there is nothing to meter. **Progression:** the host robbed nothing, so C.13's tier, the owner's memory and I2 rightly do not touch the host; the host gains no Rep, Notoriety or heat relief from it either | A visitor who robs, then lets the host kill them: the take returns to its source, not to the floor | A visit that ends by quit or disconnect: the same, at the visit's end | **Swapped:** the visitor commits the robbery and the host collects nothing, so the swap that a5 R-1 found gives the host nothing; the stores the host robs himself carry C.13's costs on the host as usual | No right involved |
| Hosted event, pink slip (X9, X10) | The buy-in part of a purse is an entry whoever wins; pairs: purse less the other's buy-in | A quitter forfeits; buy-in stays in the pot | Rolling save | A host winning their own event passes the same meter | No right involved |
| Sponsor challenge, revenge (X6, X18) | A challenge pays no cash (Gate 4 E3); trophy and Rep on the meters | A quitting revenge invader drops no card and takes nothing | "Ran" mark if unreachable in 24 h | The revenge makes no entry but Rep | The fee is Bates's, never the host's |
| Bolt Club bout, trophies (X15, X6) | Void, or the trophy meter (2 a week) | No head without a bout that stands | Rolling save | One per bout either way | No right involved |
| Player-posted contracts (X13) | Never offered to the poster's pair; inbound meter | No reward without completion | Escrow at posting | The contract never names a player | No right involved |

---

## L. How the findings were fixed

**Attempt 3 (rebuilt in version 4 after escalation XE-03):**

| Finding | Fix in version 4 |
| --- | --- |
| R-1 feeding a world (a host's purse of visitors' buy-ins, a host's harvest, Open Wire on a staged drop-in) | A3 rebuilt as one door and two meters (ED-206): every entry caused by another player, minted by the game or supplied by a player, in any world, the host's own included, passes the inbound meter; force and fees also pass the loser's outbound meter. X9 counts a purse's buy-in part whoever wins; X16 is the host's harvest, paid after Mister Spare's hold; X17 is Open Wire and D5's pay, contested only; the take-back cancels an entry |
| R-2 buy peace, waiting out the Return Address, F5's clock start | Buy peace withdrawn; only a token's holder can end it; every ending keeps the pair 30 days apart (F6; ED-207). Exposure windows count the exposed player's online hours from when the result is applied in both worlds (A5; ED-208) |
| R-3 base size as stage; caps over J8; J8 misquoted | Every cap keyed on Gate 4 C's effective stage, quoted (A3; ED-203); J8 quoted in full and applied to its five fees only; hitmen keyed on the target's effective stage (F5); the sit-down, ransom and floor plan priced on their own |
| Minors | M-1 records updated (sources, ED rows, links to X1 to X18, K 7(d)); M-2 floor plan in real days, the Wall is T4's and weekly (A5); M-3 D3's rank-8 sentence and C4's measure; M-4 Rep for a feud raid, a feud won and a capture (D5); M-5 "gangs at war" defined (D2); M-6 a baseless player as a feud target and a baseless raider's X4 (F1, X4); M-7 XF-577; M-8 one invader-added Crime Level step per district (D4); M-9 trophies, Rep and Notoriety on the inbound meter (A3); M-10 no guests or raids in open story content (A6); M-11 labels checked; M-12 X14's Gavel and fence citation; repair at Gate 4's repair price; M-13 effective rank on both sides (D3; ED-209) |
| Optional | O-1 F5's price is Gate 45's, inside the cap; O-2 sent to Gates 59 to 65 through the links table (every prize a catalogue row under the meters); O-3 a feud raid that answers a Return Address leaves a new Return Address on its raider (F2's rule for every answer) |

**Attempt 5 (fixed in version 6):**

| Finding | Fix in version 6 |
| --- | --- |
| R-1 a visitor's store take reaching the host, unmetered, free of C.13's costs for him | One rule, **visit loot** (A3; ED-210 amended): anything a visitor picks up that is not an entry is held only for the visit, cannot be dropped, given or stored, and goes back to where it came from when the visit ends or the visitor dies for the last time. From an NPC source (till, bank, armoured car, pocket, stash) it returns to that source and reaches no one; the host's own goes back to the host (the return of the receiver's own), and only the host's job bag drops where the visitor fell. A3, the death rule and D4 say the same; the narrowing of Gate 7 B4's "for anyone to take" is XF-597; XF-581 updated for Gate 36; K has a host's-side row tested in money (A01 at S1 against the meter: the host collects $0) and progression, under the alt and swap attacks. Attempt 4's fix stands: no visitor hardens the host's stores |
| Minors | M-1 the bully cut's stronger side reads effective rank (F4); M-2 ED-092 and ED-105 amended to effective rank, XF-596 for Gate 5; M-3 X19 named on the exemption list; M-4 between a pair who both competed, no NPC-funded rest and no X18 (A3, X9); M-5 visitors' crimes never reset C.13's cooling (D4); M-6 a presentation rule for per-viewer tiers (D4); M-7 W1 adds cars wrecked in the bay and the head's $10k restore; M-8 reserved rooms come back whenever the part goes back (F7); M-9 the host alone pays hush money, inside the host's J8 cap (D1); M-10 a quit in a raid's warning counts as downed (A3); M-11 visiting competitors are visitors for the stores rule (D4); M-12 Gate 7 F quoted exactly |
| Optional | O-2 taken (the owner's line through the shutter, D4); O-1 (meter readouts) and O-3 (a worked week) to the ledger with XF-583 |

**Attempt 4 (fixed in version 5):**

| Finding | Fix in version 5 |
| --- | --- |
| R-1 visitors hardening the host's stores through C.13 | D4's "Visitors and the host's stores" (ED-210): visitors move at most one store per area per real week, further robberies lock down; the tier and the owner's memory attach to the visitor's character, never the host; I2 falls on the robber; no entry. Listed as a narrowing of C.13 under ED-204; binding hand-off to Gate 36 (XF-581); a row in K |
| R-2 the harvest metered after the cut | F7 and X11, X16 (ED-211): both meters checked and reserved at the cut (outbound at the part's Gate 4 new price, inbound at Mister Spare's); no room, no cut; paid at the end of the hold; a take-back returns both rooms; A3 states that meters are checked at the moment of taking; K's row updated |
| Minors | M-1 the respawn reading moved to the narrowings list, citing Gate 7; M-2 "Win it" keeps the loser's live token; M-3 invaded-mission points left to Gate 5 C's own cap, Rep pacing logged (XF-580); M-4 F4 and F7 use effective rank; M-5 pooled overflow refunded pro rata; M-6 titles, ladder standing and Ledger entries in X18, void between pairs; M-7 X19, the Presence boost in the challenger's own world; M-8 the seized vehicle held for the job only; M-9 XG-087 and XG-090 labels; M-10 F5's clock wording and the sources line (the "C3 Grudge line" is a record point left to the ledger, XF-579); M-11 "area" (MA codes) for the Crime Level; M-12 crew and followers in W1's cap column; M-13 the host's carried cash is never a bag |
| Optional | O-2 taken (story content does not count toward a Return Address); O-1, O-3, O-4 to the ledger with XF-579 |

**XE-03.** The research team's four reports and the diagnosis are in `../reviews/gate-09/research/`. The criteria challenger's clarifications are logged as ED-202 to ED-205.

**Attempt 2 (fixed in version 3):**

| Finding | Fix in version 3 |
| --- | --- |
| R-1 the Vendetta and hitmen | A Vendetta buys one round, in person or by contract (F2, F5); repeat contracts on a target halve each time within 30 days (Gate 4 I2); the target can buy peace alone (F6, withdrawn in version 4); every contract gives the target a Return Address on the hirer |
| R-2 reloads | A8: one rolling save per Era 2 world; results for a world not running are held and applied at its next load |
| R-3 feeding a world | A7: an inbound cap on the receiving world by stage (alternate accounts share it); the pair rule covers every row; pairs' purses lose the other's buy-in; X13 capped; sanctioned stakes clean-titled only; items counted at value; D5's bonuses once per invader per week (all carried into version 4's A3) |
| R-4 the rank gap | D3: one-way gap against effective rank (top rank or Notoriety + 1); E1: no rank test beyond Captain; both checked on the worked case |
| R-5 head mounts, Bolt Club heads | X14 and X15; one wall item per raid (X5 or X14) |
| R-6 Davey and Kuthulu | Davey is a solo duel; Kuthulu exactly 4 (C.14's "4 or more" under C1's cap); ED-183 |
| Minors | M-1 the J8 cap named and derived (A3); M-2 revenge quit; M-3 "ran"; M-4 quote and veto line; M-5 radar line dropped, XG-036 reworded; M-6 "not at first"; M-7 A7 rewritten; M-8 XF-566; M-9 XF-567; M-10 veto line, NPC champion's world; M-11 cards; M-12 F7; M-13 online, away, offline (A4); M-14 B1 and G5; M-15 Open Wire for co-op hunts; M-16 captive limits; M-17 the inbound cap scales by stage; M-18 labels; M-19 records |

**Attempt 1 (fixed in version 2):**

| Finding | Fix in version 2 |
| --- | --- |
| R-1 griefing holes | D3's rank gap is 2, both ways, one number everywhere; E1's three tests (Notoriety 2+, ranks within 2, base one size up or down) with Island as the fifth size and a half-share bully cut for raiding down; E2's island ways in; F6's gang war is limited to the feuding pair and their crews, called once per feud |
| R-2 Gate 4 J8 | Open Wire needs Notoriety 2 and pays only if invaded (D2); tribute, sit-down, hitmen, ransom and the turf tax all sit inside the J8 cap; K 7(d) corrected |
| R-3 A3's closed list | A3 is one table, X1 to X13, with a quit rule; equipment is wrecked, never carried; captives stay in the owner's world; pink slips are X10; player-posted contracts are deferred to Gate 46 under X13 |
| R-4 two players feeding a world | A7 (ED-174): transfers between a pair need 7 real days apart or a friend link, and are capped at $2M per week per pair of worlds, after Gate 4 I12 |
| R-5 Gate 5's bands | F4 uses ED-092 (ranks within 2 or Notoriety within 1); F7 carries SB-011 under ED-105 (both); collection runs invadable at empire rank 3 with the Crown's +5 Rep (D2) |
| R-6 P-14 | D1 and D4 name the Deadstock Cartel, AntiFun and the Velvet Syndicate as Rachel's three, never as new gangs |
| R-7 offline and the bosses | A4 names Kuthulu and the Tier III bosses as needing other players (C.14: 2 to 4); B2 marks them co-op; Citizen Strike and the LAN clan match run solo against NPC clans |
| R-8 XD-05 and MD-03 | Every event carries the broadcast (G3; ED-172 amended); the card drops only when killed, a quit counts (F1); the Vendetta lasts until used, burned or settled (F2) |
| R-9 the host's revenge | G5 gives target, warning, length, risks, pay, the NPC form, no Troop 66, and the dodge |
| R-10 declined ideas | MI-119 and MI-120 removed (D6, F1, H, J); the throne stands on C.2 and map Gate 67 |
| Minors fixed in passing | M-1 labels and M-2 XG-065's citation (B2); M-3 XG-073's claim withdrawn; M-4 A2's tracks; M-5 XF-564; M-6 to M-8; M-9 the sit-down's world and no-show (F6); M-10 an owner away (E1); M-11 capture opens a Return Address (E4); M-12 the recluse on the veto list; M-13 to M-16; M-17 G4 cites ED-027 to ED-029 only; M-18; M-19 the challenge's Presence boost (G3); M-20 E2's defences; M-21 clean buy-ins (G2); M-22 |
| Optional | O-2 (E1's bully cut leaves half in the victim's safe) and O-4 (G4's board) taken; O-1, O-3 (already D3), O-5 (A7) noted |

---

## M. Review record

Passed at attempt 6 (reviews/gate-09/findings_a6.md, fresh critic, 9 Dec 04:13Z to 04:58Z): 0 required, 14 minor (XF-600) and 4 optional (XF-601) to the ledger, for this gate's next touch and the gates named there.
