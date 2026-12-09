# Gate 9: Multiplayer, invasions and persistence (version 1)

This is the deliverable of roadmap Gate 9 (`../01_roadmap.md` version 8). It needs Gates 4 and 7, which have both passed (Gate 8, which it also builds on, passed on 8 December). It sets who plays with whom in Era 2 and how: co-op, gang invasions (C.2), base raids (C.3), blood feuds (C.4), hosted competitions, sponsor challenges (XD-05, with Gate 74), offline play, and what is saved per character and per world. It gives every row of Gate 1's register its mode (solo, co-op, competitive, invadable, raidable), and it turns C.4's fairness rules into numbers.

Every number here is a tuning placeholder (R-10). Every call made in Rachel's place is logged in `../04_decisions_log.md` as ED-163 to ED-172 and stands until she vetoes it (XD-03). Questions for other threads are XQ-44 and XQ-45.

**Sources read for this version (8 December 2026):**
- GDD Appendix C v2.12: C.2 (Rival Gang Invasions), C.3 (Land Plots and Player Bases), C.4 (Blood Feuds), C.13, C.14 and C.16 (open items).
- Rachel's directions: map MD-03 (bases, invasions, the blood feud: "similar to souls like games"); XD-05 (the sponsor challenge and the broadcast); XD-10 and XD-11; story D-29, D-59 to D-63, D-66 and D-81.
- Gate 1 (sections B, D and E: XQ-16, XQ-27 to XQ-29; MI-118 lands here), Gate 2 (template field 21; the duel's "A duel never starts a feud"), Gate 4 (A, E3, I3 to I14, J8), Gate 5 (T2, T3, T15, C and the hand-offs to Gate 9), Gate 6 (brackets T1 to T5, B and C), Gate 7 (B2, B4, C, C6, C7 and F), Gate 8 (B3, B4, A3 and A4).
- The decisions log (ED-001 to ED-162), the conflict register (XC-01 to XC-09) and the findings ledger (to XF-562).
- The map idea ledger: MI-040, MI-102, MI-114, MI-118 (lands here), MI-119, MI-120; the sandbox idea ledger's index (no SB idea lands in Gate 9).
- **Changed sources since Gate 8 (R-9):** the map program's Gate 8 (passed 8 December 18:30Z) and Gate 9 (passed about 20:45Z), and the story thread's answers of 8 December 18:05Z. None changes a rule here; Gate 9 cites no map layer beyond MI-118's drops, which the map thread sites.

---

## A. Worlds, characters and what is saved

### A1. One world per save (C.2: "Every player's home is their own crime save")

Every player has a **world**: their own Fortuna Bay in Era 2, with their own survivor (ED-003). Everything in this gate is a visit between worlds. A visitor is a **guest** (co-op, a hosted competition, a sponsor challenge) or an **invader** (an invasion, a raid, a feud round). There is no shared server city.

**How a visitor appears.** A visitor is seen as their own survivor, with their own looks (Gate 7; sculpting, XD-04). The host's world treats them as a stranger in town: no story line in the host's world names, greets or describes a visitor (DOC-04 section 9; ED-026's rule that no line describes the survivor's body or face applies all the more to a stranger). NPC crews, gangs and police react to a visitor by what they do (gang colours, a weapon out, a crime), never by who they are.

### A2. What is saved where

| Saved with the **character** (it travels with the player into any world) | Saved with the **world** (it never leaves it) |
| --- | --- |
| The survivor's looks, base ratings and game levels (Gate 7 B1), injuries (Gate 7 B3) | Bases, plots, deeds and every module (C.3) |
| Worn gear and the weapons in hand or holstered, with their wear (Gate 6 E) | Safes and every dollar in them; garages and every vehicle |
| The move book (Gate 8 B5) | Trophies on walls, the Ledger's entries, the Krane's head (Gate 8 B4) |
| Gang, gang rank and Rep, traitor marks, perks (Gate 5 T2) | Henchmen, crew, followers, legends (Gate 7 C) |
| Notoriety level (Gate 5 T3) | Store rep (T5), Presence, district perks |
| The Grudge Book: open feuds, Calling Cards held, Return Addresses (Gate 5 T15) | The city's state: C.13's crime footprint, boss spawns and their clocks, gang turf, police heat |
| Certifications held (C.7) | The world's in-game clock (ED-094) |

**HQ-bound persistence (XG-090; GDD section 10: "account/HQ-bound persistence protecting player garages, sneaker walls, and core syndicate assets").** Everything in the right-hand column is bound to the world. Within it, three things are **HQ-bound**, meaning no visitor can ever take them, only damage or deface them: the garage's vehicles (a raider can wreck a car in the bay, never drive it out), the sneaker wall (Gate 80), and the Krane's head (Gate 8 B4). Everything else a raider can reach follows C.3's raid rules (E).

### A3. What a visitor brings and takes home (ED-163)

The rule that stops duping and stops one world feeding another: **a visitor brings no cash and carries home only what this gate names.**
- **Brings:** their worn gear and the weapons they carry, nothing else. Cash, loot, deeds and goods stay in the visitor's own world. A visitor's own vehicle comes only as a hosted competition's entry (G2) or an invader's gang car (D4).
- **Takes home, delivered to their own world's safe or base at the end of the visit:** their **cut** of a co-op job (C2), an invader's **cut** of loot carried to a drop (D4), a tribute paid to them (D4), a hosted competition's winnings (G2), and the trophies the rules name (taken colours, C.2; a feud's trophy, C.4; a sponsor-challenge trophy, Gate 4 E3). Each arrives in its colour under Gate 4 I8 (dirty unless the rule says otherwise).
- **Never takes home:** anything picked up in the host's world that this list does not name. Loot a visitor is still carrying when the visit ends goes back to the host's world, where it drops (Gate 7 B4).
- **Death as a visitor.** A visitor who dies goes home (C.2). Their worn gear takes Gate 7 B4's 10 condition, and they wake at their own nearest wake point with one injury. They carry no cash, so nothing of theirs drops; what they were carrying of the host's drops in the host's world. No death fee is charged for a visit.

### A4. Online and offline (C.16 answered; ED-164)

- **Offline play** is the whole sandbox, alone: every activity's solo mode, with NPC rivals. Nothing in this gate is needed to reach 100% of any track, except what is by nature against players (the T2 Street Boss seat, which is per gang and per season, and the boards that rank players, T13).
- **Offline bases face no PvP** (C.16's assumption, kept). While a player is offline, their bases are attacked only by NPC gangs (C.3) and by NPC hitmen another player has contracted (C.4; F5).
- **PvP comes only into a live session** (C.3: "PvP raids only happen while you are online, as in souls-likes"). A player who sets their game to **Offline** is never matched as a target and cannot invade, host for others or take a sponsor challenge.

### A5. One clock across players (Gate 5's hand-off; ED-165)

Each world keeps its own in-game clock (ED-094: one in-game day per hour of play). Everything between players runs on **real time**, because two worlds' in-game clocks never agree:
- invasion limits (one per mission per session; one per invader per host per real hour, C.2);
- feud windows (a Return Address is 72 real hours, C.4) and feud caps (two raids per pair per real day);
- raid limits (E3);
- the seasons of the Street Boss seat (one real month);
- the boards that rank players: the Wall, the Lens and the *Fortuna Living* spread (Gate 5 T13) close at the end of each real calendar month (UTC).

Inside one world, every track keeps ED-094's in-game time.

### A6. When multiplayer starts

Multiplayer of every kind starts on **Day 1** (Gate 8 B3: invasions "with gang rank 1"). Era 1 and the postgame are single-player: no co-op, no invasions, no visits, and no story mission or story `ERA = 2` row is ever invaded (C.2: "Story missions are never invaded"). The Era 1 exceptions (D-81 lessons, grounded finds; Gate 8 A6) are solo.

---

## B. The four modes, and every register row's mode (acceptance 1)

### B1. The modes (Gate 2 template field 21)

| Mode | What it means | Who | Rules |
| --- | --- | --- | --- |
| **Solo** | The player alone in their world, with NPCs | One | The default for everything |
| **Co-op** | A host and up to 3 guests in the host's world | 2 to 4 players | C |
| **Competitive** | Players against players (and NPCs) in a contest: a hosted competition or a sponsor challenge | Up to the game's field size | G |
| **Invadable** | A co-op crew job (or a solo job with Open Wire) that a rival gang's player may crash | The crew, plus 1 or 2 invaders | D |
| **Raidable** | A base that a rival may raid while its owner is online | The owner, plus 1 raider (2 in a feud, F) | E |

**What is never invadable:** solo play without Open Wire; story missions and story rows; hosted competitions and sponsor challenges (they have their own rules, G); the Iron Cradle and every safehouse, Alibi room and base interior outside a raid (C.2); anything at a Troop 66 cookie table (the Sacred Cookie Truce, C.2); and the first 60 seconds of any job (C.2).

### B2. The register

Every row of Gate 1's register (XG-001 to XG-146) with its mode. "Rule" rows bind every mode and have none of their own. "World" rows are a state or a threat present in whatever mode the host's world runs. Spec gates keep the mode given here in their field 21 and may narrow it, never widen it, without a record.

| XG | Row | Mode | How |
| --- | --- | --- | --- |
| XG-001 | The two registers | Rule | Rule row: binds every mode |
| XG-002 | Haunted Victorian mansions | World | A state or threat in the host's world, in every mode |
| XG-003 | The DARPA Portal Ring | World | A state or threat in the host's world, in every mode |
| XG-004 | The Bates Pavilion and its Brain-Link line | Solo, co-op, invadable | Crime |
| XG-005 | Supertower penthouses | Solo, raidable | Base |
| XG-006 | The Floor 13 robotics vault | Solo, co-op, invadable | Crime |
| XG-007 | Laser perimeters on the Cliffs | Solo, co-op, invadable | Crime |
| XG-008 | The cliffside tech lab and its prototypes | Solo; goods | Goods or service |
| XG-009 | Rookwood Manor's raincloud | World | A state or threat in the host's world, in every mode |
| XG-010 | Hangar 18-B's saucer | Solo, co-op, invadable | Crime |
| XG-011 | Sub-Pen 09 drydock | Solo, competitive | Contest |
| XG-012 | Ghost Yachts | Solo, co-op; invadable with Open Wire | Hunt |
| XG-013 | The Megalodon and the Movie Kraken | Solo, co-op; invadable with Open Wire | Hunt |
| XG-014 | The cursed woods shrine | Solo; goods | Goods or service |
| XG-015 | The genetics hatch and the raptor | Solo, co-op; invadable with Open Wire | Hunt |
| XG-016 | The Bell-UFO crater | Solo, co-op, invadable | Crime |
| XG-017 | The Men In Suits' hangar | Solo, co-op, invadable | Crime |
| XG-018 | The Lab Coat Cabal's observatory | Solo, co-op, invadable | Crime |
| XG-019 | The Velvet Bunker | Competitive | Contest: Citizen Strike's first door (Gate 8) |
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
| XG-030 | The Toads and the Plague Sensei | Solo, co-op; invadable with Open Wire | Hunt |
| XG-031 | The albino sewer croc | Solo, co-op; invadable with Open Wire | Hunt |
| XG-032 | Atlantis and Barnacle Davey's galleon | Solo, co-op; invadable with Open Wire | Hunt |
| XG-033 | Each enclave's crime-lord fantasy | Solo, raidable | Base |
| XG-034 | Genre-switching; dress codes | Solo; goods | Goods or service |
| XG-035 | El Barrio | Solo, competitive | Contest |
| XG-036 | Troop 66's arsenal | World | Never offered; no scout in any mode |
| XG-037 | The Chrononauts (F-13) | Solo, co-op, invadable (contracts) | Crime; never joinable (D1; XQ-16) |
| XG-038 | The Lab Coat Cabal (F-14) | Solo, co-op, invadable (contracts) | Crime; never joinable (D1; XQ-16) |
| XG-039 | The Men In Suits (F-30) | Solo, co-op, invadable (contracts) | Crime; never joinable (D1; XQ-16) |
| XG-040 | The Fist Club as a faction | Solo, competitive | Contest |
| XG-115 | The factions' combat gimmicks | World | A state or threat in the host's world, in every mode |
| XG-041 | The roster's supernatural and sci-fi cars | Solo; goods | Goods or service |
| XG-042 | The monster safari | Solo, co-op; invadable with Open Wire | Hunt |
| XG-043 | The giant anaconda (in game: Old Wallace) | Solo, co-op; invadable with Open Wire | Hunt |
| XG-044 | The Bengal tiger | Solo, co-op; invadable with Open Wire | Hunt |
| XG-045 | The clown of the drains (in game: Mister Merriment) | Solo, co-op; invadable with Open Wire | Hunt |
| XG-046 | The vampire bat of the belfries | Solo, co-op; invadable with Open Wire | Hunt |
| XG-047 | The bonus horrors (Glass-Eyes, the Crater Sappers, the Trillionaire Wolfman, the Scrapyard Blob) | Solo, co-op; invadable with Open Wire | Hunt |
| XG-048 | The sky playground and the Traveling Circus | Solo, competitive | Contest |
| XG-049 | Cosplay transformations | Solo; goods | Goods or service |
| XG-050 | Ripperdoc chrome; Smelter mech fights | Solo; goods | Goods or service |
| XG-051 | Barnacle Davey and Kuthulu | Solo, co-op | Hunt; Kuthulu is C.14's group raid boss, co-op by design; invadable with Open Wire |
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
| XG-064 | Project TOMORROW | Solo, competitive | Contest |
| XG-065 | Citizen Strike | Competitive | Contest; a LAN clan match (Gate 6 D.9); never invadable |
| XG-066 | The Era 1 "taste-test" hustles | Era 1 only; solo | Single-player before Day 1 (A6) |
| XG-067 | Bates Juice | Solo; goods | Goods or service |
| XG-068 | Bootleg Bates Juice | Solo; goods | Goods or service |
| XG-069 | The Dark Stalker's GDD kit | World | A state or threat in the host's world, in every mode |
| XG-070 | Rookwood's guano cave and its Tier 6 response | World | A state or threat in the host's world, in every mode |
| XG-071 | The Chinchilla Kings (F-38) | Solo, competitive | Contest |
| XG-072 | Section 7's list of what the sandbox supports | Solo, co-op, invadable | Crime |
| XG-073 | C.1 Pimp empire | Solo, co-op, invadable; venues raidable | Crime; its venues are base fronts (E) |
| XG-074 | C.2 Rival gang invasions | Invadable | This gate, D: co-op crew jobs at Notoriety 2+, solo with Open Wire |
| XG-075 | C.3 Land plots and bases | Solo, raidable | Base |
| XG-076 | C.4 Blood feuds | Invadable (feud rounds) | This gate, F |
| XG-077 | C.5 The robot club | Solo, competitive | Contest |
| XG-078 | C.6 Economy and money sinks | Rule | Rule row: binds every mode |
| XG-079 | C.7 Certifications | Solo; goods | Goods or service |
| XG-080 | C.8 Gear-gated competition | Rule | Rule row: binds every mode |
| XG-081 | C.9 Car parts and tuning | Solo; goods | Goods or service |
| XG-082 | C.10 Hobby stores | Solo; goods | Goods or service |
| XG-083 | C.11 Gang street racing | Solo, competitive | Contest |
| XG-084 | C.12 The Alibi Hotels | Solo, co-op, invadable (contracts) | Crime; an Alibi room is a safehouse, never invaded (B1) |
| XG-085 | C.13 Crime footprint | Rule in the host's world | C.13 rises in the host's city for every crime done there, by host, guests and invaders |
| XG-086 | C.14 World bosses and trophies | Solo, co-op; invadable with Open Wire | Hunt |
| XG-087 | Section 9's passes (weapons, trunk inventory, cyberware, radio and TV, heists) | Solo; goods | Goods or service |
| XG-088 | Section 8's 12-to-25-hour pillars | Rule | Rule row: binds every mode |
| XG-089 | "No Funny Money" | Rule | Rule row: binds every mode |
| XG-090 | Era 2's HQ-bound persistence | Persistence | This gate, A2: world-bound; garages, sneaker wall and the Krane's head HQ-bound |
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
| XG-113 | D-81 | Era 1 only; solo | Single-player before Day 1 (A6) |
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
| XG-131 | D-21: the three escapes | Solo, co-op, invadable | Crime |
| XG-132 | D-23: stunts | Solo, competitive | Contest; stunts in any mode |
| XG-133 | D-28: characters with depth | Rule | Rule row: binds every mode |
| XG-134 | D-29: the G-Mafia, Sneakerheads, Antifun | Competitive; joinable gangs | The factions field teams (Gate 76) and are joinable gangs (D1; XQ-44 for the G-Mafia) |
| XG-135 to XG-140 | D-31, D-32, D-33 with D-38 and D-43, D-34 with D-36 and D-41, D-35 with D-37 and D-39, D-40 | Rule | Rule row: binds every mode |
| XG-141 | D-48: design on paper | Rule | Rule row: binds every mode |
| XG-142 | D-64: the Dark Stalker's look | Rule | Rule row: binds every mode |
| XG-143 | D-73, D-74: the roster | Solo; goods | Goods or service |
| XG-144 | D-75, D-78: adopted story ideas | Rule | Rule row: binds every mode |
| XG-145 | D-76: Ryo and Lev's race | Competitive | Contest (story-owned race, Gates 61, 62, 94); never invadable |
| XG-146 | D-30: smarter writing for the G-Mafia and the Sneakerheads | Rule | Rule row: binds every mode |
| XG-116 | XD-04: Bates sculpting | Solo; goods | Goods or service |
| XG-117 | XD-05: the island, the top plot | Solo, raidable | Base: the island plot is raided by sea or air ways in (E2) |
| XG-118 | XD-05: commentators and replays | Competitive (presentation) | G3's broadcast moments |
| XG-119 | XD-05: sponsor challenges | Competitive (sponsor challenge) | This gate, G4 |

**Kinds used in the "How" column:**
- **Crime.** Solo or co-op. Invadable in co-op at crew Notoriety 2 or higher, or solo with Open Wire (D2).
- **Hunt.** Solo or co-op, with C.14's group sizes. Invadable only with Open Wire (D2): a hunt is not a crew job.
- **Contest.** Competitive: hosted in a player's world with players and NPCs (G); solo against NPCs. Never invadable. Sponsor challenges apply where the event is public (G4).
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

A host can also **ring for help** without a friend: a phone on the wall of any Alibi lobby (E rank is enough, ED-070) posts the job to players of the same gang band (D3) who have set themselves "for hire". A hired guest gets the default equal share. This is how strangers meet as allies, the other half of the souls-like feel alongside invasion.

---

## D. Gang invasions (C.2; XG-074)

### D1. Gangs, and who can join which (acceptance 4; XQ-16)

Every player picks a gang in Era 2 (C.2). **Joinable:**
- the street and suburban crews from the start: the Copper Tweakers, the Deadstock Cartel, Las Tóxicas, the Trailer Park crews and the rest of the GDD's street factions, **and the Sneakerheads and Antifun**, which D-29 adds as low-tier gangs (XG-134);
- the syndicates from street-crew rank 5, joined at rank 3 (Gate 5 T2; ED-095): the Sovereign Crown, the Castellano Commission, the Volkov Bratva, the Kuro-Kai, the Red Lotus Triads and the Cártel del Eclipse;
- **the G-Mafia** (D-29, D-62, D-63; XG-123, XG-134): working assumption, joinable as a syndicate. Its racket is Gate 42's. The story thread is asked first, because its crews are story content if never recruited (SYS-21; Gate 8 B2): **XQ-44**.

**Never joinable:** Troop 66 (D-61; C.2: "nobody recruits the Girl Scouts"); the police, BlackStone and the Dark Stalker (AI; C.2: police "play no invader role"); Bates Pharmaceuticals (a sponsor and a store, not a gang); **the Men In Suits, the Chrononauts, the Lab Coat Cabal and the other science-fiction factions** (XQ-16; ED-016: contracts only at first, with joining held for a later idea session, because their specs, Gate 21, do not exist yet). This is carried, not decided again, and stays on Rachel's veto list.

**Kits for the three new gangs** (C.2's table gives the other seven):

| Gang | Fantasy | Signature invasion kit |
| --- | --- | --- |
| **The Sneakerheads** | Resale hustlers who know every back alley | Fast on foot: a lighter sprint cost (stamina −25%), a lookout network that marks the loot carrier for 10 seconds once per match, and a crowd of line-campers they can call to block a doorway |
| **Antifun** | The satire of D-29 | A flash protest: 20 NPC marchers with banners and umbrellas who flood a street for 60 seconds, slowing every vehicle to walking pace and hiding the invader in the crowd; a megaphone that jams the crew's comms for 15 seconds |
| **The G-Mafia** (if XQ-44 holds) | D-62's mafia, "tag isnt for show" | A shakedown crew that seizes one crew vehicle at a choke point; a blackmail drop: photographs of the job that, if the invader escapes with them, cost the host's crew 10% of the job's take as hush money, paid to the invader (a tribute, D4) |

### D2. When a job can be invaded (numbers for C.2)

- **Co-op crew jobs** at crew Notoriety **2 or higher** (Gate 5 T3 level 2: "You can be invaded"). Notoriety 4 and up lets a **second invader** join (C.2), led by a rank-5 Lieutenant (Gate 5 T2).
- **Solo jobs only with Open Wire**, which the player switches on at the job's start: the job pays **+25%** and counts as invaded for Notoriety if it is crashed. With Open Wire, a hunt (C.14) can be crashed too.
- **Turf.** On a gang's turf, that gang's players defend it (rank 1 and up). Gangs at war can invade each other's crews anywhere (rank 3 and up, Gate 5 T2).
- **Timing.** Never in a job's first 60 seconds. The host is warned "Colours inbound" 10 seconds before the drop, 30 with Lo Pike's tip (C.2).
- **Limits (real time, A5).** One invasion per job. The same invader cannot crash the same host twice within one real hour unless a feud is open (C.2).
- **Counterplay before the drop** (C.2): the turf tax (halves the invasion chance for that job; priced by Gate 35 inside Gate 4), Lo Pike's tip (30 seconds' warning), a lookout henchman (marks the invader's spawn corner), or routing through the Iron Cradle (no invasion while inside it).

### D3. The rank band (acceptance 3; ED-167)

An invader is matched only to crews in their band:

| Invader's gang rank (T2) | Crew Notoriety they can be matched to |
| --- | --- |
| 1 Lookout, 2 Corner Boy | 2 (on their own gang's turf only at rank 1) |
| 3 Soldier, 4 Enforcer | 2 to 3 |
| 5 Lieutenant and up | 2 to 5 |

A **second invader** must be within 2 ranks of the first. A crew whose highest member is more than **3 gang ranks** above the invader's rank cannot be crashed by that invader, so a veteran crew is never fed to a novice and a novice crew (Notoriety 2) is never fed to a rank-5 crash team. These bands are the numbers C.2's "a rank-1 Lookout is not dropped into a Notoriety-5 crew" asks for.

### D4. The invader's match (C.2, with numbers)

- **Arrival.** The invader spawns at their gang's nearest corner in the host's world with a gang car (C.2). They bring no cash (A3).
- **Winning.** Any one of C.2's three ends the job:
  1. **Take the loot** to their gang's **drop** (MI-118, below). The invader keeps **30%** of the bag, delivered home dirty (A3); the rest goes to their gang and leaves the host's world.
  2. **Drop the host** (down and not revived within 30 seconds): the job fails.
  3. **Run them dry**: the crew passes the job's timer or aborts.
- **Muscle Points** for NPC backup: **2 per crew Notoriety level**, **+2 on the invader's home turf**, **+1 per perk slot** (Enforcer's second Muscle slot, C.2). One soldier costs 1 point, a gang vehicle with two soldiers 3.
- **Respawn.** An invader who dies respawns at the corner after **20 seconds**; each death costs their gang 1 **Street Cred** for the match (start 5), and each point lost adds 10 seconds to backup arrivals. At 0 Street Cred the invader's next death sends them home.
- **Ending.** The invasion lasts until the job ends or **15 minutes** pass. An invader who dies for the last time, or leaves, goes home and **drops a Calling Card** (C.4; F1).
- **The payoff.** The crew can offer tribute: a share of the haul from **10% to 40%**, which the invader may take (ending the invasion; the cut goes home; Rep −1 "took a payoff") or refuse ("Solid", +1 Rep; C.2).
- **Tier 6 crossover** (C.2; D-66). If the crew's police heat passes the top during the job, the Dark Stalker comes for **both** sides (Gate 45).
- **Police stay AI** (C.2; R-3): they answer crimes in the host's world, against the crew and the invader alike.

**The drops (MI-118, carried with its critics' Fix lines; ED-168).** Each gang has one drop point, a physical place the bag must reach, with **two approaches** so the crew can cut the invader off (MI-118). The map thread sites them; this gate sets one per gang, including the three the critics asked for:

| Gang | Drop (MI-118's, and the critics' additions) |
| --- | --- |
| Castellano Commission | A bakery's back door |
| Volkov Bratva | The meat truck, **at a fixed loading bay** (Critic A's and C's Fix), so its two approaches hold |
| Red Lotus Triads | A laundry chute |
| Cártel del Eclipse | A boat ramp |
| **Sovereign Crown** (Fix) | A lowrider garage's roll-up door |
| **Kuro-Kai** (Fix) | A rooftop bike lift above a parking structure |
| **The street crews** (Fix), the Sneakerheads and Antifun | Each crew's own corner stash: a dumpster, a stairwell, a squat (the map thread sites one per crew) |
| The G-Mafia (if XQ-44 holds) | A members-only club's service door |

Every drop keeps MI-118's canon check: not on L5, FG-55, Pier 7 or any seal site.

### D5. Why each side plays (C.2, with numbers; Gate 4 J8 inside I3)

- **The crew.** An invaded job that the crew completes pays **+15%** on its take; beating the invader pays a further **+10%** and **Take Their Colours**: the invader's gang colours as a trophy, certifiable at the Assay Office (T10), never sold (Gate 4 I14), dirty (I8). Invaded jobs add Notoriety's invaded-mission point (Gate 5 C). None of these rises with heat (Gate 4 I3).
- **The invader.** Rep per invasion (Gate 5 T2): job spoiled 10, host dropped 6, loot taken 1 per $50k carried to the drop, turf defended +4, gang at war +3. **Most Wanted**: Rep × (1 + 0.25 × (crew Notoriety − 2)), at most × 1.75. Penalties (C.2): losing your gang's car −3, killing civilians on your own turf −1 each, a payoff −1.
- **Perks** (C.2), one per two ranks: "Eyes on the Street" (marks the loot carrier), "Home Turf" (+2 Muscle on home turf), "Getaway" (+20% speed with the bag), "Hard to Kill" (respawn −5 seconds), "Solid" (the season bonus).

### D6. The Street Boss seat (C.2 rank 8)

Per gang, per real month (A5): the player with the most Rep that month among those of rank 7 holds the seat, the throne and the crown in the gang's HQ (MI-119, which the map program lands at its Gates 67 and 68). The seat is shown in every world of that gang's players as the throne's nameplate.

---

## E. Base raids (C.3; XG-075, XG-109)

### E1. Who can raid (C.16 answered; ED-169)

- **Turf raids** need gang rank **6, Captain** (C.2; Gate 5 T2). C.16's assumption is kept: a turf raid needs no open war or feud, and targets only players who are online.
- **Feud raids** need an open Vendetta or a live Return Address (C.4; F). No rank is needed.
- **NPC attacks** (C.3: "NPC gangs can attack at any time") come whether the owner is online or not, at most **once per real day per base**.
- **The rank band for raids.** A raider is matched to a target of crew Notoriety 2 or higher, and only to a base **at most one size above the raider's own largest base** (Small, Medium, Large, Skyscraper). A player with no base can raid only Small bases. So a starter's house is never raided by a tower lord, and a tower is only raided by someone who has built at least a Large base. Feud raids ignore the size rule (the victim chose to answer), but keep F4's loot cut.
- **Never raided:** an Iron Cradle plot by a turf raid (C.3; feud raids still reach it); a player set to Offline (A4); a base in its first **24 real hours** after purchase.

### E2. The raid

- **Warning.** The owner is warned "Colours at the gate" **60 seconds** before the raider arrives and sees which way in the raider chose (C.3: lobby, roof, garage ramp or window-washer rig). If the owner is not in a mission, they may fast-travel to that base at once.
- **Length.** A raid lasts at most **15 minutes**. It ends early when the raider leaves, dies for the last time (2 respawns), or downs the owner (C.3: "downing the boss ends the raid"), or when the owner reaches the panic room (stalemate; nothing more is taken).
- **What can be taken.** Cash from the physical safe, up to the **loss cap**, carried out in the raider's bags and vehicle (C.3). Equipment can be wrecked (labs, bots, parts), and carried off only if it fits. No-cash prizes go to the raider's reliquary (Gate 4 I14). The Krane's head is only defaced (Gate 8 B4). Garage vehicles and the sneaker wall are HQ-bound (A2): wrecked at most, never taken.
- **The loss cap.** **25%** of the safe per raid (C.3), less **5% per vault floor**, never below **10%**. Nobody is wiped out in a night.
- **Defence.** Henchman floors, the armory, turrets, trap floors, Brain-Linked meat shields (C.3; Gate 7 C5), the panic room, and the Flash-Mob Riot for a Root Key holder (C.3).
- **What the raider gets.** Cash taken (dirty, home, A3), Rep (a turf raid: 15, plus 1 per $100k carried out), and a Calling Card dropped if they die for the last time (F1).

### E3. Raid limits (real time; acceptance 3)

| Limit | Number |
| --- | --- |
| Turf raids on one player, by anyone | At most **1 per real day** |
| Feud raids between one pair | At most **2 per real day** (C.4) |
| NPC attacks on one base | At most **1 per real day** |
| A base's grace after purchase | 24 real hours |
| A base's grace after any raid ends | 2 real hours |

### E4. Gate 7's hand-offs: capture, the floor plan, the recluse's store (ED-170)

- **Capture of crew.** A named crew member or legend downed in a raid (Gate 7: "left injured, never killed by one raid") can be **carried to the raider's vehicle and taken**. The owner gets them back by paying a **ransom** the raider sets, at most 10 in-game days of that member's wage (Gate 7 C), dirty, or by a feud raid within **72 real hours** that reaches the raider's base. After 72 hours they come home on their own, injured. Henchmen are never captured (they die, Gate 7). Followers are never captured: Brain-Link reboots them (Gate 7 C5).
- **The floor plan.** A walked-out henchman's floor plan (Gate 7 C6; MI-102) sells at the hiring hall to a feud rival for **$10k (Small), $25k (Medium), $75k (Large), $250k (Skyscraper)**, dirty, a sink. For 7 in-game days of the buyer's world it shows that base's module order and trap floors, and opens a fifth way in (a service door) for one raid.
- **The recluse's store** (Gate 7 C7) is raided like a Small base, under E1 to E3; she is downed, not killed.

---

## F. Blood feuds (C.4; XG-076, XG-109; acceptance 3)

### F1. The Calling Card

An invader (gang invasion, turf raid or feud round) who dies for the last time or leaves drops a **Calling Card** at the place they fell: a physical clue pointing to their world and one of their bases (C.4: a matchbook, a parking ticket, a dry-cleaning tag, a torn patch of colours). It lies there **10 real minutes** (Gate 7 B4's drop time). MI-120's Cold Trail (map Gates 75 and 77) lets the hunter follow it to a real shop; the trail is flavour, never required.

### F2. The Vendetta and the Return Address

- **Picking up the card opens a Vendetta**, valid **7 real days**: the holder can invade the card's owner's world whenever that player is online, and go for the named base. No matchmaking, no Notoriety requirement (C.4).
- **Answering it leaves a Return Address** on the answerer's world for **72 real hours** (C.4), during which the other side can raid back.
- **Feud Heat** rises by 1 per exchange, from 1 to **5**.

### F3. What Feud Heat changes (C.4's two lines reconciled; ED-171)

C.4 says each round brings "higher loot caps" and also that "the 25% loot cap from C.3 still applies". This gate reads both: the cap rises with Feud Heat but never past a ceiling, so nobody is wiped out in a night.

| Feud Heat | Loss cap per feud raid | Trophy at stake | The world hears |
| --- | --- | --- | --- |
| 1 to 2 | 25% (C.3) | — | Nothing |
| 3 to 4 | 30% | The rival's colours | Radio DJs name the feud; graffiti on both bases |
| 5 | 35% (never higher) | The rival's best trophy: colours, cane or the tower's roof sign (C.4) | The feud makes the news; the tour bus points at both bases |

Vault floors lower each figure as in E2 (never below 10%).

### F4. Fairness in numbers (C.4's "rank band")

- **Online only** (C.4). An offline target can be hit only by **contracted NPC hitmen** (F5).
- **Caps:** 2 feud raids per pair per real day (E3).
- **The bully cut.** If the hunter's gang rank is **3 or more above** the target's, or the hunter's largest base is two sizes above the target's, the hunter's loot share is cut to **half** of what they carry out, and they leave a card if they die, as C.4 says.
- **A newcomer who invades a veteran** can be hunted back; the veteran's share is cut as above.

### F5. Contracting it out (C.4)

A Vendetta holder may hire NPC hitmen at the hiring hall (MI-102) to raid an offline target: **$50k (Small), $150k (Medium), $400k (Large), $1M (Skyscraper)**, dirty or clean, a sink. The hitmen fight the base's henchmen with no player present; if they win, they carry out **half** the normal loss cap and the hirer gets it, dirty. At most **one contract per target per real day**, counted inside E3's NPC limit.

### F6. How it ends (C.4)

- **Let it go.** Burn the card, or let a Return Address run out. The two players are kept apart by matchmaking for **30 real days**, and after that are matched at one tenth of the normal weight (MD-03: "it will be unlikely that they will find you again in a random invasion").
- **The sit-down** on neutral ground (MI-040's espresso court; a Troop 66 cookie table under the Sacred Cookie Truce, where nobody may draw). Each side pays **$25k × Feud Heat** as tribute (clean or dirty, a sink), the feud closes, and both get **Made Peace**: Vendettas opened against them later last 3 real days instead of 7.
- **Win it.** Win three feud rounds in a row and take the trophy at stake (F3), certifiable under T10, never sold (Gate 5 T15; Gate 4 I14). The feud closes in the winner's favour.
- **Gang feuds.** At Feud Heat 3 or more, either side may call in their gang: the two gangs are **at war for 7 real days** (rank-3 crashes anywhere, D2). A feud never drags in Troop 66 (D-61).
- **A duel never starts a feud** (Gate 2), and a sponsor challenge's revenge is one-off (G4).

---

## G. Hosted competitions and sponsor challenges (XG-119; acceptance 5 and 6)

### G1. Hosting

Any player whose standing at a venue lets them enter its events (the game's spec gate sets it, from Gate 6's brackets and Gate 5 T4) can **host** an event in their own world: they pick the bracket (T1 to T5), the buy-in from Gate 4's band for that game, and **public** (matchmade) or **private** (invited). Players join as guests (A3) with their own kit, held to the bracket's Kit Rating rules (Gate 6 C). Empty places are filled by NPC rivals.

### G2. Money and what travels

- Buy-ins and purses follow Gate 4 (I5: a purse is paid once per event instance). A visitor's buy-in is paid **from their own world's safe** when they join (A3: they carry no cash), in its colour; their winnings are delivered home in the colour Gate 4 I8 gives.
- A visitor's vehicle, bot or rig for a machine game comes from their own garage or workshop as the event's **entry** and goes home with its damage after the event (Gates 61, 62, 66, 67).
- Titles and Ledger entries are earned in the winner's own world (T10, T4): the visitor's win is recorded in their world and shown as a result in the host's.

### G3. Broadcast moments (C0 j; XD-05; Gate 74 builds the template)

Every **public** hosted event, and every sponsor challenge, runs the broadcast; a private event runs it only if the host chooses. Each game's spec gate lists its own plays; this gate fixes the moments every one of them shows:

| Moment | What is shown |
| --- | --- |
| **The entrance** | Each competitor's walk-in or roll-in, with their gang colours, title, record and Notoriety on screen; camera flashes |
| **The stakes** | The pot, the buy-ins, any pink slip or trophy on the line, and the bracket; a sponsor challenge's fee and Bates's banner |
| **The rivalry** | What the commentators talk about: past meetings, an open feud (Feud Heat, F3), a gang war, a sponsor challenger's callout |
| **The plays worth a replay** | Each game's list (its spec gate); every lead change, knockout or finish line is replayed from two angles |
| **The crowd's cues** | Cheers on a big play, boos on a foul or a dodge, chants for the home favourite, flashes at the finish |
| **The result** | The winner's moment: the announcer's call, the replay, the podium or the belt, and the Presence boost (Gate 4 E3) |

### G4. Sponsor challenges (XD-05; XQ-27 to XQ-29; ED-027 to ED-029, ED-073; ED-172)

Rachel's words: "find a player competing, got enogh money and gear you can challenge that player mid game by paying the event sponsor bates pharmasuticals, and troll the host lol. all though he may kill you after the game lol."

- **Finding one (reach across worlds).** The challenge board in any Bates storefront lists live **public** events in other players' worlds in the challenger's brackets (Gate 6). A private event is never listed: a host who wants no challengers runs it private and gives up the broadcast's Presence boost.
- **Paying.** The challenger pays Bates Gate 4 E3's fee (SC1 $250k, SC2 $1M, SC3 $5M against a player; half against an NPC champion), clean cash, from their own safe. Bates keeps it, win or lose.
- **Gear.** The challenger must meet the event's bracket (Gate 6 C), as every entrant does: "got enogh money and gear".
- **Where it runs.** In the **challenged player's world** (XQ-27): the challenger joins mid-event as a guest, taking an NPC's place or a head-to-head heat the game's spec gate defines.
- **Trolling the host (XQ-28).** The challenged player is the host. The challenger gets the broadcast's **callout**: one taunt line on air before the start, and three emotes during the event that the crowd reacts to. The announcer plays along (Gate 74).
- **What a win pays.** Never cash (Gate 4 E3): the broadcast moment, Presence, and a challenge trophy for the base (I14).
- **The host's revenge (XQ-29).** After the event the host may **invade the challenger's world once**, within **24 real hours**, the next time both are online. It leaves no Calling Card and starts no feud. A feud starts only if either side then invades the other again (C.4). An NPC champion's crew takes the same one revenge (ED-073).
- **Limits** (Gate 4 E3): one challenge per player per event; the same rival once per real day.

---

## H. The souls-like feel (MD-03)

Rachel's words: "invasions your spaces can be raided by invaders ... if you die as an invader you go back to your game, if you have attacked someone and they kill you you leave behind a type clue to were you are located, and they can invade your game when ever they want blood fued type thing, but if you invade back then you leave a clue which is temp tag that allows someone to raid you, so you can let it go or invade, if you choose not to invade, it will be unlikely that they will find you again in a random invasion, similar to souls like games".

How this gate delivers it:
- **Invasion comes into your live session**, uninvited, with a short warning (D2; E2): the dread of "Colours inbound".
- **Death as an invader is cheap but leaves a trace** (A3; F1): you go home, and your card lies where you fell.
- **The clue is physical** and points to a real base (F1; MI-120).
- **Answering costs exposure** (F2: the 72-hour Return Address).
- **Letting go is real** (F6: 30 days apart, then rare).
- **Help comes from strangers too** (C4's ring-for-help phone).

---

## I. Numbers at a glance (acceptance 3)

| Rule | Number |
| --- | --- |
| Crew size | Host + up to 3 guests |
| Invadable from | Crew Notoriety 2; second invader from 4 |
| Rank bands | D3's table; 2 ranks between invaders; 3-rank ceiling over the invader |
| Warning | 10 s (30 s with Lo Pike); raids 60 s |
| No-invasion window | First 60 s of a job |
| Invasion length | 15 minutes |
| Invader respawn | 20 s; Street Cred 5 |
| Invader's cut of the bag | 30% |
| Open Wire | +25% pay |
| Invaded job completed / invader beaten | +15% / +10% more |
| Tribute | 10% to 40% of the haul |
| Raid rank | Captain (6); base size at most one above the raider's |
| Raid length | 15 minutes; 2 respawns |
| Loss cap | 25% (−5% per vault floor, floor 10%); feuds 30% at Heat 3, 35% at Heat 5 |
| Raid limits | 1 turf raid per target per real day; 2 feud raids per pair per real day; 1 NPC attack per base per real day |
| Grace | 24 h after purchase; 2 h after a raid |
| Calling Card | 10 minutes on the ground |
| Vendetta | 7 real days (3 after Made Peace) |
| Return Address | 72 real hours |
| Bully cut | Half, at 3+ ranks or 2 base sizes above |
| Let it go | 30 days apart, then one tenth weight |
| Sit-down | $25k × Feud Heat each |
| Contracted hitmen | $50k / $150k / $400k / $1M; half the cap |
| Capture | Ransom up to 10 days' wage; free after 72 h |
| Floor plan | $10k / $25k / $75k / $250k |
| Sponsor challenge revenge | One invasion within 24 real hours |
| Seasons and player boards | Real calendar months, UTC |

---

## J. Questions, conflicts, ideas and links

**Open questions:**

| XQ | Question | Owner | Working assumption |
| --- | --- | --- | --- |
| XQ-44 | May players join the G-Mafia as a gang in Era 2 (D1)? Its crews are the story's if never recruited (SYS-21) | Story thread | Yes, as a syndicate, with no story character named in it |
| XQ-45 | Do the GDD's gang names in C.2 (the Copper Tweakers, the Deadstock Cartel, Las Tóxicas, the Trailer Park crews) stand as joinable street gangs, and do the map's houses site a corner and a drop for each? | Map thread | Yes; the map thread sites each gang's corner and drop (D4) |

**Rachel's veto list from this gate:** the sci-fi factions are not joinable yet (ED-016, carried); offline bases face no PvP (ED-164); turf raids need no war or feud (ED-169); the Feud Heat cap rises to 35% (ED-171).

**Changes to passed gates (ledger):** Gate 5 C's default (the host's Notoriety for a crew) becomes the crew's highest member's (ED-166); Gate 5 asked for this (XF-563).

**Ideas (C0 g).** MI-118 lands here (Gate 1 E) and is carried with all three critics' Fix lines (D4). MI-119 (the throne houses) and MI-120 (the Cold Trail) are linked (D6, F1); they land at map gates. No SB idea lands in Gate 9, and no declined idea is named for it.

**Links to other gates:**

| Gate | Takes from this gate |
| --- | --- |
| 2 | Field 21 is filled by B2's mode for every row |
| 4 | Open Wire +25%, invaded-job +15%/+10%, the Most Wanted multiplier (Rep only), tribute, the sit-down, hitmen, the floor plan, ransom: all inside I3; visitors carry no cash (A3) |
| 5 | Crew Notoriety is the highest member's (C2); one real-time clock for seasons and player boards (A5); T2's Rep numbers (D5) |
| 6 | Brackets gate hosted events and sponsor challenges (G) |
| 7 | Visitors' death (A3); co-op downs (C3); capture, the floor plan and the recluse's store (E4) |
| 8 | Multiplayer from Day 1; Era 1 and the postgame single-player (A6); the head defaced only (E2) |
| 21 | The sci-fi factions stay contracts only (D1) |
| 35 to 46 | Every crime's invadable flag (B2); the turf tax's price (D2); police stay AI (D4) |
| 42 | The G-Mafia's racket, and its kit if XQ-44 holds |
| 45 | Tier 6 crossover in invasions (D4) |
| 47 to 54 | Hunts invadable only with Open Wire (D2) |
| 55 to 75 | Hosting, visitors' entries and winnings, the broadcast moments, sponsor challenges (G) |
| 74 | G3's moments and G4's callout become the broadcast template |
| 80 | The sneaker wall is HQ-bound (A2) |
| 87; 89 | Raids, loss caps, limits and grace (E); the size band; the Iron Cradle plot |

---

## K. Record (author's self-check against the acceptance)

1. **Every activity in the register has its mode.** B2 gives all 146 rows (XG-001 to XG-146) a mode and how, with rule and world rows marked.
2. **C.16's open items on raids and offline PvP** are answered: turf raids from Captain rank with no war needed, online targets only (E1); offline bases face only NPC attacks and contracted hitmen (A4; F5).
3. **Anti-griefing rules are numbers:** D3's rank bands, E1's size band, E3's limits, F4's bully cut, F6's separation, I.
4. **XQ-16** is carried (D1; ED-016): the sci-fi factions and the Men In Suits are not joinable; Troop 66 never.
5. **Hosted competitions list their broadcast moments** (G3).
6. **The sponsor challenge's reach and the host's revenge** follow XQ-27 to XQ-29 (G4; ED-027 to ED-029, ED-073).
7. **C0.** (b) no contradiction of canon (story missions never invaded; no story line names a visitor; police stay AI, R-3; Troop 66 never in any mode). (c) all Era 2, from Day 1 (A6). (d) prices sit in Gate 4's bands and are listed for Gate 92. (e) new names: the three gang kits, "Colours at the gate", "ring for help" are descriptive; the drop names are MI-118's. (f) R-8: no minor or scout is a target, guest or captive; the cookie truce holds (B1, F6). (g) MI-118 carried. (h) XQ-44 and XQ-45 pending. (i) the R-9 sources are listed. (j) G3. (k) Troop 66 follows XQ-11. (l) no chores: ring-for-help and hosting are choices.
