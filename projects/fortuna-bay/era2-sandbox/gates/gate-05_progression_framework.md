# Gate 5: The progression and reputation framework (version 4)

This is the deliverable of roadmap Gate 5 (`../01_roadmap.md` version 7). It needs Gates 2 and 4, which have both passed. It sets every progression track in the Era 2 sandbox, how the tracks relate, and how the player reads them in the world.

**Sources.**
- Appendix C v2.12: C.1 to C.4, C.7, C.10 to C.15.
- Session 1 (Appendix D v1): SB-011, SB-016, SB-017, SB-026, SB-030, SB-033, SB-034, SB-043, SB-045 and SB-048.
- Map ideas:
  - MI-091, the Assay Office (Gate 1 section E lands it here);
  - MI-199, the Summit Registers (Gate 2's session 6 addendum lands it here);
  - MI-093 and MI-096, which this framework counts.
- The GDD section 8 rule: "Fortuna Bay rejects casual open-world filler, rubber-band AI forgiveness, and glowing hand-holding lines".
- Gate 2's pillars, above all P6 (permanent stakes), P7 (found, not marked), P9 (no chores) and P13 (no hand-holding).
- Gate 4 (the economy model).

**Every number here is a tuning placeholder (program R-10).** The spec gates named in each row write the full content.

**Rachel's no-blockers rule.** Every call this gate makes in Rachel's place is logged in `../04_decisions_log.md` (ED-085 to ED-112) and stands until she vetoes it.

**Version 4 (7 December 2026)** fixes attempt 3's required finding: SB-030's maker loyalty is registered as T17, with its own place in D (a race on a maker's parts counts for that maker instead of the store), discounts inside I6, sponsor gear as gear Gate 6 rates and never sells, and its losses and readout (ED-111).

**Version 3 (7 December 2026)** fixed attempt 2's two required findings. Store rep and trade marks now move only by separate acts at their keepers, and a backstop stops any act from moving three tracks (D, ED-106). Empire rank counts every bought deed with its floors, so Gate 4's holdings path meets it step by step (T16, ED-107). The table at the end of K lists each fix.

**Version 2 (7 December 2026)** fixed the six required findings from attempt 1:
- MI-199 is carried (T10);
- Presence gets district boosts (T7);
- a robbed store's owner remembers you at every new site (T5);
- Notoriety is one count, weighted to C.2's examples, MI-093 and MI-096 (C);
- the one-act rule is restated so that it holds (D, ED-093);
- C.3's Empire rank is a track (T16).

The table at the end of K lists each fix.

It holds:
- **A.** Four rules every track follows, and the clocks.
- **B.** The track register.
- **C.** Notoriety, the one count that works against you.
- **D.** One act, one reward (acceptance 2).
- **E.** The cross-system table (acceptance 3).
- **F.** The profile read in the world (acceptance 1 and 4).
- **G.** Pacing.
- **H.** Ideas, declined ideas, what is not a track, and hand-offs.
- **K.** Record.

## A. Four rules every track follows

1. **Someone in the world keeps the score.** Every track belongs to a person or institution that remembers you, and a rank-up is something that keeper does in person: hands over a card, paints a name, inks a design or calls a title. No track shows an experience bar, and no rank-up is a pop-up.
2. **Earned by doing, never by time (ED-085).**
   - No track grows from time logged in or from risk-free repetition. The exceptions are T8, where buying a craft certifies you (C.7), T16, which counts deeds bought, and T6, where a house counts what you spend, and the clean cash you spend there has to be hauled to it (Gate 4 A).
   - A streak (C.12's dailies) raises Standing for jobs actually done. Missing a day only ends the streak.
   - No rank decays with time away. A rank is lost only through an act.
3. **Losses are real (P6).** Each track names what can take it away, and nothing gives it back for free.
   - **Seats** are positions, and they turn over on their own clock:
     - a gang's Street Boss (per season);
     - the Wall's top 50 (weekly);
     - the Lens's Best Dressed 100 (monthly);
     - *Fortuna Living*'s base spread (monthly).
   - **Penalty states** are lifted only by a named act or price, never by waiting (B, after the table).
4. **Found, not marked (P7, P13).**
   - Promotion jobs are offered in person.
   - Titles are never listed.
   - Rare stock is asked for at the counter.
   - What a rank opens is told by the keeper, once, in the keeper's words.

**Clocks (ED-094).** Every period here runs on in-game time, where one in-game day is one hour of play (ED-069). That covers:
- the Wall's week and the Lens's month;
- C's 7 in-game days;
- T9's week below threshold;
- the Alibi's dailies (three per hotel per in-game day) and streaks;
- the gang season (30 in-game days);
- SB-034's two seasons a year.

**Gate 12 note (ED-222):** between players, Gate 9 A5 runs the boards that rank players (the Wall weekly, the Lens and the *Fortuna Living* spread monthly) and the Street Boss seat's season on real time (UTC); inside one world every track keeps in-game time (XF-564).

The exceptions are boss returns and C.13's cooling, which Gate 4 I4 keeps in real time.

## B. The track register

"Gate" is the spec gate that writes the track. Every track is Era 2. In Era 1, stores, hotels, gangs, tattoo shops and the Assay Office's gold trade stand as world, with no rank, rep, Presence or Ledger stamp shown (SB-033, SB-043, C.12, MI-091; Gate 8 draws the line). The one Era 1 piece is MI-199's logbooks, as T10 says. Rows for GDD items carry their DOC-04 19.4 row through Gate 1's register (for example XG-084: C.12, ranks at Gate 5). Citing 19.4 rows for every track is logged as XF-303's follow-up.

| # | Track | Keeper | Ladder | Moves up by | Unlocks | Loss | Readout in the world | Gate |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T1 | **Alibi Standing and rank** (C.12; XG-084) | The Night Clerk | E, D, C, B, A, S (paper key, brass key, bronze, silver, gold, black card) | Standing per contract; one promotion contract, pulled off clean, at the top of each rank; streaks | C.12's table: the room (pay waits in its safe until A opens the vault), the laundry (D), the garage, range and gym (C), the restaurant, tailor and house doctor (B), the vault and the hotel transfer (A), the hidden floor, special contacts and posting contracts (S) | Demerits (failed contracts, unpaid invoices, robbing a client) cost Standing; enough of them drop one rank. Betraying a client blacklists you until the reinstatement fee is paid ($2M to $10M by rank, Gate 4 F) | The key card in your wallet; the bartender's greeting by card; the floors the lift reaches; at S, the key tattoo (T14) | 46 |
| T2 | **Gang Rep and rank** (C.2) | Your gang | Eight ranks, Lookout to Boss (each gang has its own titles). The street crews are open from the start; a syndicate takes you only at rank 5 with a street crew, and moving up into one is a promotion, not a switch: you join it at rank 3 (ED-095) | Rep per invasion (spoiled job large, dropped host medium, loot by value; bonuses for turf defended, a gang at war, a "Solid" season); Alibi contracts posted by your gang add a little (D) | C.2's table, from turf invasions (1) to the Street Boss seat (8) | Penalties: losing your gang's car, killing civilians on your own turf, taking a payoff, or a job against your own gang (C.12). Switching gangs (other than up to a syndicate) puts you back at Lookout with a traitor mark from your old gang. The Boss seat is a seat | Colours and gang tattoos by rank; the corner's greeting; the HQ throne for the Street Boss; your face on **rivals'** Most Wanted boards (T3) | 9; 36 to 46 |
| T2b | **Rep with gangs you are not in** (C.12) | Each gang | No ranks: a standing from their Alibi contracts done and their jobs spoiled | Their contracts done | Their corners let you pass; at 10 of their contracts, their faction work at the Alibi restaurant (B rank); the Eclipse's trust (ED-090) | Spoiling their jobs | How their corners treat you | 46 |
| T3 | **Notoriety** | The city | Levels 0 to 5 | See C (a daily recount, not a reward) | See C | See C | Radio mentions; rivals' Most Wanted boards; the tour bus (certified Notoriety, C) | 9; 87 |
| T4 | **Racing Rep, titles and the Wall** (C.11, SB-026) | The racers at the pull-offs | Rep per circuit; gang stickers by tier (C.11); 120 titles; car names; the Wall's top 50 | Rep per win, more for beating higher numbers, leaders and Strays, and for style. Titles come from behaviour. A car names itself at 25 wins | Leaders take your challenge only with enough Rep; the next tier after a leader's sticker; titles spoken aloud; a car name ($2k); a mural at #1 | Lost for a loss, a quit duel or a Welch. A Welch brands you a Welcher until the $500k blood-tax is paid: every tuner garage is locked to you, and 4-car harpoon hit-squads come to drag your car to the Iron Cradle crusher (GDD section 8). Stickers and titles once earned are kept | Racers say your title when you park. **You choose the title you wear** at the sign-writer's at Pull-Off 2, who paints it on the car with its name; the racers use the painted one. Stickers; the Wall at Vending Row | 59 to 62 |
| T5 | **Hobby-store rep** (C.10) | Each store's owner | Stranger, Known (5% off), Regular (10%), Friend of the House (15%), Family (15%, and the owner's side job) | **The owner's own jobs, offered at the counter, are a separate act from any contract (ED-106).** At stores with a contest, wins in that hobby count too: Tachline Supply, JDM-class races; Gold Rim Kings, lowrider shows and muscle races; Atelier Fibra, Euro-exotic races; Neon Two-Stroke, bike races; Mud Pope Outfitters, off-road and rally; Hang Time, Concrete Jam; Strike Lab, bowling and darts; Servo Saints, the Smelter Pit; Slag Bros, the Death Race and Cradle Carnage; Shisa, the dojo circuit; Overlook Outfitters, Citizen Strike. At stores without one, only the owner's jobs count: Chrome & Co. (test a new piece of chrome in a fight the owner names); Prop & Rudder Aviation and Sounding & Co. (a delivery flight or run the owner books); Cut & Sew (wear a new crew uniform to a job the owner names, then bring it back for the tailors); the Salvage Cathedral (strip a named car the owner wants from a car you won or stole; bought cars never count, so buy, strip and sell does not raise it); the Poacher's Butcher Shop (bring the owner a live capture or a named hide). Buying alone never raises rep | The discount (inside Gate 4 I6's 25% cap together with Presence); rare stock on request at Friend; the side job at Family | **The owner remembers you at every new site (C.13).** Rob the store once and your rep drops to Stranger, can rise no higher than Known, and you pay a 25% markup at every site it moves to. Rob it again, or rob it while a Friend or Family, and you are banned at every site. The markup is lifted by paying the owner the stock's value; the ban only by paying three times it and doing the owner's side job. Its regulars come after you either way (ED-097) | The owner greets you by name; your instant photo on the shop's wall at Regular; the back room at Friend; a "not welcome" instant photo at the till if you are banned | Each store's gate |
| T6 | **House client books** (SB-034, SB-045) | Each of the six houses | Walk-In, Client, Private Client, Family | Clean spend at that house; and on-theme looks at Fashion Week (SB-045) | A private fitting room, made-to-measure, archive pieces, after-hours sales; Fashion Week invitations | Robbing a house drops you to Walk-In (ED-098), and the house remembers you at every new location on T5's terms (ED-097, C.13); during a house feud you pay 10% more for wearing its rival (Gate 4 F) | The client card in your wallet; the doorman; the fitting room's name plate | 78; 86 |
| T7 | **Presence and the Read** (SB-033) | Everyone who sees you | Presence 1 to 10: the outfit's live Read on five axes, plus district boosts | The outfit (clothes, condition, fit, labels, crew uniform), plus **boosts** (ED-099), each in in-game time: <br>- a sponsor-challenge win: +2 in that event's district until your next loss in that game (Gate 4 E3: not a timed week); <br>- a snap that runs in the Lens: +1 in that photographer's district for 7 in-game days (SB-048); <br>- a fresh cut: +1 everywhere for one in-game day (SB-043). <br>Boosts together add at most +2, Presence never passes 10, and its price effect never passes 15% off (I6; 25% with store rep) | Prices; doors; crowd heat (cosmetic, never Turbo, C.8); Fashion Week invitations | Not a rank: it changes as you change clothes, and wear lowers it. High Presence makes witnesses remember you and slows your personal heat (C.13) | NPC reactions; SB-033's five-line card on the phone (adopted) | 77 |
| T8 | **Certifications** (C.7) | Flight schools, marinas, dealers | F1 to F5; R1 to R3; S1 to S5; U1 to U3; M1 to M3 (held, ED-009) | Buying a craft of that tier certifies you for it and every tier below. U2 needs the Eclipse's trust (T2b). U3 and the never-certifiable craft come only as story, boss or heist rewards | Starting the craft; the crew's pilot role; smuggling contracts by air (F, R) and sea (S, U); rooftop raid entry (F, R); sea-floor hunts (U only) | Never lost (C.7) | A licence card per ladder in your wallet; without one, your character says "I don't know what half these switches do" | 40; 75 |
| T9 | **Pimp empire Rep and rank** (C.1) | The Strip, the stable, the Sovereign Crown | Curb Hustler to Chairman of the Fur | Rep from cash collected, venues held, rivals beaten, and the stable's rating at each rank-up | C.1's table | Venues lost, robbed runs and a Shook stable lower Rep. Below a rank's threshold for 7 in-game days drops that rank, and its newest venue closes (ED-089) | Your rank's own places and things (C.1's table): the Hop Strip corner, the Velvet Lounge, the throne room; how the Strip's doormen treat you | 42 |
| T10 | **The Ledger of Exploits** (C.14, MI-091, MI-199, MI-045, MI-114) | The Assay Office | A record, not a ladder: each certified exploit is one entry and a brass plate | Bringing an exploit to the Assay Office and paying 5% of its appraised value, **in clean cash** (spend keeps its colour, Gate 4 B). That covers a boss kill or capture, a bot's head (MI-091; shown, never sold, I14), a pink slip, a gang's colours, a feud won and its trophy, a vault plate, a record catch, a sanctioned title's belt or cup, the Fashion Week best-dressed trophy, and **an explorers' register signed (MI-199)** | Notoriety (C, certified points); clean earned trophies can go to The Gavel (Gate 4 I1); displayed sets give bonuses (SB-042) | A raider can carry out a head mount (C.14), except the Krane's head, which is certified on its wall by a house call and which a raid can only deface (Gate 8 B4; Gate 12 note, XF-547, XF-555). Its entry stays, marked "taken by" the raider, who may certify it in their own name (it is dirty, so it is never sold, Gate 4 I8). A bribed fake is struck out when a rival brings in the real one, and its points go with it | The Ledger in the Assay Office window, which anyone can read; brass plates; the Trophy Hall; the reliquary; the Rented Wing's cases (MI-093). **MI-199:** the explorers' society hangs a copy of the Ledger's register page on its wall: one record, not a second ranking (Critic B's Fix). Signing gives you its club room, whose trophy display is Era 2 | 53 |
| T11 | **Trade mastery marks** (SB-016) | The trade's old hands | Five marks per trade (burglary and cat burglary, safecracking, pickpocketing): Apprentice, Hand, Journeyman, Craftsman, Master | Feats done clean, never points. **A mark is awarded when you bring the feat to the old hands** (the lifted watch to the fence, the cracked dial to the safe man): a separate act from any contract that held the feat (ED-106) | Harder locks and jobs; the retired safecracker teaches advanced methods once you are a Journeyman safecracker (ED-100) | Never lost. A job botched in front of the old hands means the next mark needs a second clean feat | What fences and safe men say to you; the tools the armourer offers | 37; 38 |
| T12 | **Sub-game ladders** (C.8, Section 8, SB-017) | Each game's circuit and crowd | On T4's pattern, every competition on the roadmap's list: fishing (MI-094's released catches and record board; MI-095's 40-year board), the fighting pits, Concrete Jam's tour and ranked ladder, the other circuits, Cradle Carnage and the Death Race, the Bolt Club's and Bantam Circuit's tiers (heads, not cash, MI-114, MI-085) and the Smelter Pit, the mech league, darts and bowling, the dojo circuit and the duelling society, Citizen Strike, the dance ladder (MI-065; breakdancing and street dancing, XD-07), skateboarding, the sky playground and the Circus | Wins, more against higher tiers and in style | The next tier; the champion's challenge; the game's titles | Losses lower Rep; each game's permanent stakes | Crowd and announcer call your name and title | 51, 52, 55 to 75 |
| T13 | **Public rankings** (SB-048, MI-096) | The Lens column; *Fortuna Living* | The Best Dressed 100 (monthly, in the Lens column, which prints the month's best snaps); the top bases spread (monthly) | The Lens: Street Snaps and Presence. The spread: certified Notoriety (C), ties broken by Open House Rep. Open House Rep is the visitors a player's Sunday open houses have drawn, counted by the tour company; any player can open on a Sunday (MI-096) | Lens top 50: guest lists (held, H); top 10: private appointments at every house and back doors on release day (SB-037); number one: a cover. Top five bases by certified Notoriety: the tour bus stops at yours | The tour bus's route rewrites weekly; the Lens and the spread turn over monthly | The newsstand; your cover on your wall; the tour bus outside | 86; 87 |
| T14 | **Earned ink** (SB-043) | One artist who checks the deed | One design per deed: a feud won, a boss kill, a full gang beaten, S rank | The deed, then the visit (a separate act) | NPCs who know the code react | Permanent: earned ink cannot be lasered (only gang ink can, SB-043), only covered ($80k, Gate 4 F), and a cover-up loses the reaction | On your body | 84 |
| T15 | **Feud record** (C.4) | The Grudge Book, a notebook you carry | Feud Heat per feud; "Made Peace" traits | Rounds of a feud | Higher loot caps and bigger trophies per round; Made Peace lowers future feud raids; a feud can drag both gangs into a turf war (C.4; narrowed by Gate 9 F6 to the feuding pair and their crews, once per feud: Gate 12 note, XF-566) | Let it go, the sit-down, or a win (C.4) | The notebook, which is private (C.4's screen is dropped for it, ED-101); radio DJs and graffiti make a feud public | 9 |
| T16 | **Empire rank** (C.3's ownership caps; ED-102, ED-107) | The clerk of the Plat Room at the City Hall land registry (MI-097), who keeps the plat book | Squatter, Landlord, Freeholder, Developer, Baron | **The value of every deed you bought, in any cash, at the price paid, with its floors and fit-outs** (ED-107). A plot BlackStone forecloses for you (C.3) counts at the price you paid BlackStone. Landlord at $250k, Freeholder at $1.25M, Developer at $6.5M, Baron at $60M | The caps: Squatter 2 Small plots; Landlord 3 Small and 1 Medium; Freeholder 3 Small, 2 Medium and 1 Large; Developer adds 1 Skyscraper (C.3's example, "3 Small, 2 Medium, 1 Large and 1 Skyscraper at the top"); Baron adds the islands, Gate 4 E1's L6 to L8 (never Stein Island or the Supermax island) | Deeds sold or lost (foreclosed on you, or taken by force) drop the value and the rank (the Krane's head on that base's wall moves by delivery, Gate 8 B4 state 7; Gate 12 note, XF-555); bases over a lower cap are kept, but none can be added. A plot you took by force (C.3) fills a cap slot but adds no value | Your name on the plats in the Plat Room's book; the clerk's greeting; a framed deed per base | 89 |
| T17 | **Maker loyalty** (SB-030; ED-111) | Each tuner maker's founder (Yamakaze, Ironmonger, Velluto Corse, Candela Customs, Mudlark Rally, Hellbox and the rest of SB-030's eight) | Customer, Runner, Sponsored, Works Driver | A race won on a build mostly of that maker's parts counts for that maker **instead of** the store that sells it (D). Works Driver needs SB-030's own act: beating the maker's test driver, a named racer, at the maker's home track | Runner: the maker's discount on its own parts. Sponsored: free parts and the maker's sticker (+1 hp each toward C.9's cap, ED-019). Works Driver: the prototype part no one else can buy. The maker's discount replaces store rep's on that maker's parts (the higher of the two, never both), so I6's 25% holds | The founders' feud: running a feuding maker's parts holds your rep with the other below Sponsored (SB-030: "Yamakaze's founder will not sell to you at full rep"). Robbing a maker's warehouse (a C.12 theft job) triggers C.13 and ED-097's terms at that maker: one robbery, Customer with a 25% markup; two, a ban | The maker's sticker on your car; the founder's greeting at the home track; the prototype in your garage; the racers name the build ("a Velluto car") | 65 |

**Gate 4's holdings path meets T16 step by step** (every bought deed counts, so the dirty-bought H1 counts too):

| Step | You hold | Counted value | Rank | What the rank lets you buy next |
| --- | --- | --- | --- | --- |
| Start | H1 (Small, $250k) | $250k | Landlord | H2, a Medium |
| After H2 | Plus the Medium ($1.25M) | $1.5M | Freeholder | H3, a Large |
| After H3 | Plus the Large ($5M) | $6.5M | Developer | H4, the tower |
| After H4 | Plus the tower: the $40M plot and 10 floors at $1.5M ($55M) | $61.5M | Baron | The islands (L6 to L8) |
| After H5 | Plus 30 floors and the penthouse fit-out ($55M) | $116.5M | Baron | |

**Penalty states.** Each is lifted only by its own act or price, never by waiting:
- the Alibi blacklist, lifted by the reinstatement fee (T1);
- the Welcher brand, lifted by the blood-tax (T4);
- a store markup or ban, lifted by restitution (T5);
- a gang's traitor mark, lifted by a sit-down with the old gang and tribute of $50k per rank you held with it (ED-103; a one-off price, not the running tribute Gate 4 J8 limits; any cash, and the old gang receives it as dirty, Gate 4 I8);
- Troop 66's lifetime cookie ban, carried into Era 2 from Era 1 and never lifted (Gate 1; D-85, D-86);
- a scout fouled by accident puts you "on their radar" (D-60; XG-121). Gate 45 writes what it does and what act ends it; it never ends by waiting, and no scout is ever hurt (ED-011).

**Markups** add together, and discounts then apply: a robbed-store markup (25%), a broke-looking Presence markup (up to 20%) and a house-feud 10% can stack to 55%. A Presence discount cannot apply while Presence is marking you up, and a robbed store's rep stops at Known (5%), so a robber never pays less than the shelf price (ED-108).

Personal heat and an area's Crime Level are Gate 45's, not tracks. **Kit Rating** (C.8) is Gate 6's, not a track: a track opens the store or floor that sells gear, or hands gear over (T17's free parts, stickers and prototype), and Gate 6 rates that gear like any other; no rank adds to Kit Rating by itself. Gear handed over by a sponsor is bound to you: it can be fitted, lost or stolen, never sold (as Gate 4 I14's no-cash prizes) (ED-111). **Troop 66** has no track (ED-011, ED-016). On T4 and T12, the troop's champions race and play under ED-011: no scout injury is ever scored, the troop can win, and beating the troop earns no ink (SB-043: "Gang ink for Troop 66 does not exist").

## C. Notoriety, the one count that works against you

C.2 uses a crew's Notoriety to decide who can be invaded. It is **a daily recount of what you own and hold, not a reward for an act** (ED-087, restated by ED-104). Points are recounted at the end of each in-game day.

| Source | Points | Certified? |
| --- | --- | --- |
| Holdings, the highest one only: Medium base 1, Large base 3, tower 5, completed tower 7, an island 9 | 0 to 9 | No |
| A pimp empire at rank 3 or 4: 5; at rank 5 or 6: 7 (C.2: "a big pimp empire"; C.15) | 0 to 7 | No |
| Each Ledger entry (T10), by weight: a pink slip, gang colours, a vault plate or a register signed, 1; a Tier I or II boss, 2; a Tier III boss, 3; Kuthulu, 5; any other entry (a title's belt or cup, a record catch, a feud trophy, a bot's head, the best-dressed trophy), 1. Doubled for a piece on loan in the Rented Wing (MI-093: "raises your Notoriety more than one at home") | Up to 12 | Yes |
| Each invaded mission the crew finished, 1 point while it is among the last 7 in-game days (C.2: "Invaded missions ... add Notoriety") | Up to 6 | No |
| A seat: the Wall's top 50, the Lens's top 50 or *Fortuna Living*'s spread, 2 each; the Wall's #1, the Lens's #1 or a gang's Street Boss seat, 4 instead | Up to 10 | No |

**Levels.**

| Points | Level |
| --- | --- |
| 0 | 0 |
| 1 to 4 | 1 |
| 5 to 9 | 2 |
| 10 to 15 | 3 |
| 16 to 22 | 4 |
| 23 and up | 5 |

**C.2's own examples now land where C.2 puts them:**
- a tower alone is 5 points, level 2, so it can be invaded;
- a rank-3 pimp empire alone is level 2, so its collection runs can be invaded (C.15);
- a completed tower with a full Ledger (7 + 12) is level 4, and a second invader can join;
- level 5 needs that and 4 more points: a #1 or Street Boss seat, two seats, or a pimp empire (7 + 12 + 4 = 23).

**Certified Notoriety** is the Ledger row alone. It ranks the tour bus's five stops and *Fortuna Living*'s spread (MI-096: "the highest certified Notoriety").

**How points leave:**
- invaded-mission points leave after 7 in-game days;
- seat points leave when the seat turns over;
- holding and Ledger points leave when you sell or lose the thing (a raider carrying off a head mount takes its points). **Gate 12 note (ED-222):** the Krane's head is never carried off: a raid can only deface it (Gate 8 B4, ED-159; XF-547).

Gate 9 decides whose Notoriety counts for a crew. This gate's default is the host's. **Gate 12 note (ED-222):** Gate 9 decided it: a crew's Notoriety for matchmaking is its highest member's (Gate 9 C2; ED-166; XF-563).

**What it opens and costs (C.2):**
- invasions from level 2;
- a second invader from level 4;
- invaders' Muscle Points scale with it;
- the Most Wanted bounty multiplier for those who hunt you.

It buys no discount and no stat. It is the price of showing off, P4 with P6 attached.

## D. One act, one reward (acceptance 2)

**The rule (ED-093, restating ED-091): one act moves its main track, and at most one second track, only as this table lists.** Three things are not counted as an act moving a track:
- Notoriety, which is a daily recount (C);
- a later act at another keeper, which is an act of its own: certifying at the Assay Office, being inked by the artist, being photographed;
- Presence's live Read, which is what you wear, not a reward.

A Presence boost is a reward, so it is listed.

**Backstop (ED-106, ED-112).** The rule counts rewards; losses follow each track's own rule. D's table is closed: any second track an act would move that the table does not list is dropped, and if an act would still reward three tracks, the gang Rep (T2 or T2b) is dropped first. Contracts and invasions count for T2; they never also count for T5 or T11. T5 counts hobby wins and the owner's jobs; T11 counts only feats brought to the old hands. **The act at the keeper moves the track, not any payment that comes with it**: bringing a lifted watch to the fence or a live capture to the Butcher Shop moves T11 or T5 even though the sale or bounty moves nothing. Chrome & Co.'s move is the report at the counter after the fight, as with Cut & Sew's return. C.1's "rivals beaten" (T9) means NPC pimps and corners taken; a player invasion counts only for T2.

| Act | Main track | Second track | Why both | Limit |
| --- | --- | --- | --- | --- |
| An Alibi contract posted by your gang | T1 | T2 | The hotel rates reliability, the gang loyalty | Contract Rep is at most a quarter of a spoiled invasion's, and at most 3 such contracts count each in-game day (ED-091 kept) |
| An Alibi contract posted by another gang | T1 | T2b | As above, for that gang | As above |
| A race won on a build mostly of one maker's parts (SB-030) | T4 or T12 | T17 with that maker, **instead of** T5 | The racers rate the win; the maker rates its parts winning | T17's discount replaces store rep's on its parts, never stacks (I6) |
| A win in a hobby (a race, a court game, a bout), on no one maker's build | T4 or T12 | T5 at that hobby's store | The racers rate the win; the owner rates a customer worth keeping | T5 moves price and stock only: 15% at most (I6) |
| A sponsor-challenge win (its own act, not the event's win) | The event's ladder (T4 or T12) | T7's district boost (Gate 4 E3) | The ladder rates the duel; the street sees the winner | +2 Presence, inside I6; never T5 (ED-099) |
| A snap that runs in the Lens | T13 | T7's district boost (SB-048) | The column ranks; the district copies you | +1 Presence for 7 in-game days |
| On-theme looks at Fashion Week (SB-045) | T6 at the house whose theme it is | none | | The best-dressed trophy at the week's end is a T10 exploit, certified separately |
| Clean spend at a house | T6 | none | Presence comes from wearing a piece, not buying it | |
| An invasion spoiled | T2 | none | The loot is money | |
| A full gang's last leader beaten in a race | T4 (the sticker) | T5 | As a hobby win | The ink (T14) is a later act at the artist |
| Joining a gang | T2 | none | Gang ink is a later act at the artist, and Colours are part of the live Read | |
| A store owner's job, done (ED-106) | T5 | none | | Offered at the counter, never a contract |
| A feat brought to the old hands | T11 | none | | Once per mark |
| A fresh cut | none (a purchase) | T7's boost (SB-043) | | +1 for one in-game day, inside the +2 cap |
| A displayed full set (SB-042) | none (a standing display, recounted like Notoriety) | Its set bonus: SB-042's Presence bonus is the base's Open House Rep (T13's tiebreak), not personal Presence; or morale, fear or Insight (a weekly radio rumour) | | |
| A released catch (MI-094) | T12, fishing | none | | |
| Buying a craft | T8 (bought, C.7) | none | | |
| Buying a deed | T16 | none | | |
| Beating a maker's test driver at its home track | T17 (Works Driver) | none | | Once per maker |

Buying never moves a rank except T6 (what a house counts), T8 (a craft certifies you, C.7) and T16 (deeds bought). A sale moves no track; the Salvage Cathedral's route is the owner's job of stripping a named car, not the sale. A purse, a bounty or a sale moves no track. A certification is bought, so it moves nothing else. A title gives no Rep beyond the wins that earned it.

## E. The cross-system table (acceptance 3)

"Held" marks a link that waits on a declined idea.

| From | Opens | In | Source |
| --- | --- | --- | --- |
| T1 D | The laundry, after the first hour (pay waits in the room safe until A) | Money (Gate 4 B) | C.12; ED-070 |
| T1 B | The tailor: crew gear, alterations, armour-weave linings from Cut & Sew stock | T7 (the Read) | C.12; SB-033 |
| T1 B | Faction clients in person, and their contracts | T2b | C.12 |
| T1 A | The vault and the hotel transfer | Travel; the haul (Gate 4 A) | C.12 |
| T1 S | The hidden floor's gear for every activity | Kit Rating (Gate 6) | C.12; C.15 |
| T1 S | The key design | T14 | SB-043 |
| T1 S, with T11 Journeyman safecracker | The retired safecracker's chain | Heists (Gate 44) | C.12; SB-016 |
| T2 rank 3 | Invading gangs at war with yours, anywhere | Multiplayer (Gate 9) | C.2 |
| T2 rank 5 (street crew) | A syndicate will take you, at rank 3 | T2 | C.2; ED-095 |
| T2 rank 5 | Lead a two-invader crash on high-Notoriety crews | Gate 9 | C.2 |
| T2 rank 6 | Base raids on rival players | Bases (Gate 89) | C.2 |
| T2 rank 8 | The Street Boss seat (4 Notoriety points) | T3 | C.2; C |
| T2 any rank | Gang ink, which shows your Colours permanently; leaving the gang needs a cover-up or the laser | T7; T14 | SB-043 |
| T2b with the Eclipse (10 of their contracts), or T2 rank 4 in the Eclipse | The U2 narco-sub sale and its cert | T8 | C.7; ED-090 |
| T2 a traitor mark | The old gang's regulars come after you at the stores they use | T5 stores | C.2; C.10 |
| T3 level 2 | You can be invaded | Gate 9 | C.2 |
| T16 and holdings | 1 to 9 Notoriety points; T13 seats 2 or 4; T9 ranks 5 and 6, 7 points | T3 | C |
| T3 certified, top five | The tour bus stop | T13 | MI-096 |
| T4 a Welch | Every tuner garage is locked until the blood-tax is paid | The garage (Gates 63 to 65) | GDD section 8 |
| T4 a crew sticker | Claim a pull-off parking row | The Night Ring (Gate 60) | SB-023 |
| T12 a Gold Cage win | Updraft's signature line | Sneakers (Gate 80) | SB-036 |
| T12 a bracket win | Your own card: rookie, then Foil, Patch and 1-of-1 (a readout too, F.4) | Cards (Gate 83) | SB-041 |
| T4 a race on a maker's build | T17 with that maker | T17 | SB-030 |
| T17 Sponsored and Works Driver | Free parts, stickers, the prototype (gear Gate 6 rates; never sold) | Kit Rating (Gate 6); C.9's hp cap | SB-030; ED-019; ED-111 |
| T4 the Wall's #1 | A mural; 4 Notoriety points | T3 | SB-026; C |
| T4 a full gang beaten | That gang's earned ink design (not the troop's) | T14 | SB-043 |
| T5 Friend of the House | Rare stock, including competition gear | Kit Rating | C.10 |
| T6 Client | A Fashion Week invitation | SB-045; Gate 86 | SB-045 |
| T6 Family | Archive pieces (an SB-042 set) | The shelf's set bonuses | SB-034; SB-042 |
| T7 Presence 8 and up | Fashion Week invitations; the good tray; the rope (club doors held: SB-047 declined, Gate 86) | SB-045; SB-040 | SB-033 |
| T7 high Street | The back door on release day; corner crews talk to you, and a Colours read changes who will join your crew and what corners pay you (GDD section 4's dressing: "NPC respect, gang recruitment, and corner payouts"; Gate 42 sets the payout change inside Gate 4's rates) | The resale floor (SB-037); T2; rackets (Gate 42) | SB-037; SB-033; GDD section 4 |
| T7 high Presence during a crime | Witnesses remember you; personal heat cools more slowly | Gate 45 | SB-033; C.13 |
| T8 F or R | The crew's pilot role; air smuggling; rooftop raid entry | T1; raids | C.7; C.12; C.15 |
| T8 S | Sea smuggling | T1 | C.7; C.12 |
| T8 U | Sea-floor targets and the hunts that need a sub; the trench register (MI-199) | World bosses (49, 50); T10 | C.7; C.14; MI-199 |
| T9 rank 3 | Collection runs can be invaded, with a Crown bonus for spoiling one; 5 Notoriety points | T2; T3 | C.15; C |
| T9 any rank | The stable's size is capped by your bases' operation slots and bandwidth | Bases (Gate 89) | C.15 |
| T9 rank 6 | The Crown council seat, or its overthrow | Gate 42 | C.1 |
| T10 entries | Certified Notoriety; The Gavel for clean earned lots | T3; Gate 4 I1 | MI-091; ED-081 |
| T10 a displayed full set | A set bonus (Open House Rep, morale, fear, or Insight's weekly rumour) | Bases; raids; T13; Gate 11 | SB-042 |
| T12 a champion beaten | That game's titles, and its champion's car or kit where the game stakes one | T4; Gate 4 I1 | C.11; Gate 4 |
| T13 the Lens top 10 | Private appointments at every house; back doors on release day | T6; SB-037 | SB-048 |
| T13 the Lens top 50 | Guest lists (held: SB-047 declined, Gate 86) | | SB-048 |
| T15 a feud | Can drag both players' gangs into a turf war (Gate 9 F6: the feuding pair and their crews only, once per feud; Gate 12 note, XF-566) | T2; Gate 9 | C.4 |
| T5 an owner's job | Uses what T1, T8 or the hobby's gear opens (chrome, a certified craft, a crew uniform) | T5 | ED-106 |
| T15 a feud won in three rounds | The rival's trophy (colours, cane, roof sign), certifiable but never sold: taken by force, so dirty (Gate 4 I8; ED-081) | T10 | C.4 |
| T16 rank | How many bases of each size you can hold | Bases (Gate 89); Gate 4 D | C.3; ED-102; ED-107 |

## F. The profile read in the world (acceptance 1 and 4)

The profile is not a menu (ED-086). It lives in five places.

1. **The wallet.** You take it out and open it in first person; it never pauses the game. It holds:
   - the Alibi key card (T1);
   - a licence card per ladder (T8);
   - the house client cards (T6);
   - the store cards, punched by step (T5);
   - your gang's folded colour (T2);
   - the Welcher notice, if you have one (T4).

   A pickpocket (SB-016) or a mugger who lifts it takes the cash in it, up to the $20k pockets carry (Gate 4 A), but not your standing: the keepers remember you, and a new wallet carries the same cards.
2. **The body and the mirror.** Earned ink and gang tattoos (T2, T14), the clothes that set the Read (T7), and your pimp rank's own things (T9). Every base has a mirror.
3. **The voices.** The keepers and crowds say who you are:
   - the bartender reads your card;
   - racers use your painted title;
   - announcers call your sub-game title;
   - doormen and store owners use your name.
4. **The boards.** Anyone can go and read these in the world:
   - the Ledger of Exploits at the Assay Office, and its register page on the explorers' society wall (T10);
   - the Wall (T4);
   - the Lens and *Fortuna Living* at newsstands (T13);
   - rival HQs' Most Wanted boards (T3);
   - the Plat Room's book at the City Hall land registry (T16);
   - your own base walls, where the Trophy Hall (T10), a Lens cover (T13) and framed deeds (T16) hang;
   - your own card, if a bracket win printed one (SB-041).

   The Grudge Book (T15) is a private notebook you carry; radio and graffiti make a feud public.
5. **The phone** shows only what Gate 11 allows: contacts, C.13's footprint map and SB-033's Read card. It shows no rank, no bar and no title list. Whether the phone also shows the Ledger's public pages (the roadmap's Gate 11 entry lists the Ledger) is Gate 11's call; this gate's readout is the book in the Assay Office window.

**No hand-holding (acceptance 4; GDD section 8; P13).** No track draws a line, marker or glowing path to its next step. Requirements are said in words by the keeper ("Come back when the pull-off knows your name"), never listed. No opponent, price or track gets easier for a player who is behind (Gate 4 I9).

## G. Pacing

The table gives total hours of play to each tier for a player who spends about half their play on that track, playing well. Placeholders for the spec gates to tune, inside Gate 4's hours.

A **casual** player (about 5 hours a week) and a **grinder** (about 20) need the same hours of play, spread over a different number of real weeks. The exceptions are where the last column names a limit: a limit per in-game day stops a grinder going faster in hours, and a real-time limit (boss returns, ED-094) means a grinder needs more hours of play than a casual player to reach the same entry.

| Track | Tier at about 10 hours | Tier at about 50 hours | Top tier, hours | Limit per in-game day |
| --- | --- | --- | --- | --- |
| T1 Alibi | C | A | S at about 60 | Three dailies per hotel; one weekly heist per hotel |
| T2 Gang | Soldier (3) | Lieutenant (5) | Shot Caller (7) at about 75; Boss is a seat | One invasion per mission per session (C.2); **Gate 12 note (ED-222):** and Gate 9 A3's progression meter, 150 Rep a real week from other players, a real-time limit (a grinder who ranks mostly by invading needs more hours; the gate that sets T2's Rep per rank keeps Shot Caller inside this pacing, and Gate 92 checks it: ED-229, XF-580) |
| T3 Notoriety | 0 to 1 | 2 (a Large base and a boss entry, or a rank-3 pimp empire) | 5: a completed tower (Gate 4: about 105 to 160 hours across its three styles), a full Ledger and a seat, a #1 or Street Boss seat, about 200 | The Ledger's boss entries follow boss returns (Gate 4 I4) |
| T4 Racing | A title; Tier 1's first sticker | Tier 3 entry; a named car | The Night Stalker at about 70 | The Wall is weekly |
| T5 a store | Known | Regular | Family at about 35 | None |
| T6 a house | Client | Family at one house | Family at all six: about 150, set by Gate 4's clean cash (the Competitor's clean income reaches $15M of clean spend by about 50 hours, Gate 4 D) | Two seasons a year |
| T8 Certs | F1 or S1 | F3 or S4 | F5 when $18M clean is saved: Gate 4 D, 54 to 87 hours across its styles | None |
| T9 Pimp | Corner Manager (2) | Throne of the Hood (5) | Chairman of the Fur at about 85 | Collection runs by venue |
| T10 Ledger | The Krane's head certified (C.14: your first trophy; in-game text never says "R-800", DOC-04 19.5; Gate 12 note, XF-546) | Tier II mounts | No top | Boss returns |
| T11 Mastery | Hand or Journeyman in one trade | Master in one trade | Master in all three at about 120 | None |
| T12 a sub-game | Tier 1 | Tier 3 entry | Its champion: 12 to 25 hours of that game alone (P2), on top of the gear Gate 4 prices | Each game's own |
| T16 Empire | Landlord (from the start), then Freeholder (Gate 4: about 11 to 17 hours) | Developer (about 32 to 60) | Baron, when the tower is bought (about 90 to 143) | None |

## H. Ideas, declined ideas, what is not a track, and hand-offs

**MI-091 (the Assay Office)** is T10. The stamp adds Notoriety on top of C.14's mount bonus (Critic B's Fix). Its 3x price applies only to clean earned trophies at The Gavel (Gate 4 I1, XC-05; Critic C's Fix). The fee is paid in clean cash. The Assay Office, not the Hall of Exploits, certifies (corrects XF-327).

**MI-199 (the Summit Registers)** is carried in T10, with every critic's Fix line:
- A signed register is a Ledger entry, not a second ranking. The explorers' society wall hangs a copy of the Ledger's register page (Critic B).
- The deepest register sits in city waters, clear of FG-24's Trench and of the Good Standing's wreck (Critics A, B, C).
- It needs an Era 2 sub with a U cert (C.7).
- The club room's trophy display is Era 2 (Critic C).

**Era split.** The logbooks stand in both eras, and in Era 1 signing one writes your name in the book and opens the explorers' society's club room to you, without its trophy display (Critic C's Fix makes only the display Era 2): no Ledger, no Notoriety. In Era 2, a book you signed in Era 1 can be certified once at the Assay Office. Each register counts 1 Notoriety point. No register is on a seal site (its own canon check).

**MI-093 (the Rented Wing)** doubles a piece's Ledger points while it is on loan (C).

**MI-096 (the Open House)** feeds T13 (any player's Sunday open house; Open House Rep) and C (certified Notoriety for the bus).

**SB-011, SB-016, SB-017, SB-026, SB-033, SB-034, SB-043, SB-045 and SB-048** are carried in B as the tracks they define.

**Declined ideas considered:**
- **SB-032:** its four rep tracks and the "Four Elements" title are not used; Gate 62 reconsiders under T12's pattern.
- **SB-047:** its doors and DJ ladder are not used; the Lens's guest lists and Presence's club doors are held for Gate 86.
- **SB-012:** the Fortuna Book is not used; the Ledger records exploits; Gate 47 reconsiders.

**Not separate tracks.** Each is content inside the track or gate named:
- C.1's perk trees and Little Black Book (T9; Gate 42);
- C.2's perks (T2, by rank; Gate 9);
- an artist's book unlocked by rep with that artist (T14; Gate 84);
- SB-044's label Hype, which is market demand that rises and falls, not a rank (Gate 85);
- SB-035's label trust (pre-release samples) and SB-044's factory Rep: each label's or factory's owner counts runs bought and sold through them; Gates 79 and 85 write them as T5-style steps inside I6;
- SB-020's own-player level and chemistry: stats, Gate 6's; **Gate 12 note (ED-222):** Gate 6 B files chemistry and rivalry as skill-layer effects inside the 4-point skill sum, never in d or Kit Rating (Gate 57 writes them), and the own-player level is Gate 7 B1's base-rating curve (XF-491);
- SB-025's mode reps and leader boards: T4's "Rep per circuit", one circuit per mode, all feeding the one Wall;
- SB-029's car-show prizes ("cash and Rep"): T4 Rep in the show's circuit; Gate 65;
- learned moves and styles: D-81's moves, SB-008's masters, MI-066 and MI-072. These are kept forever once learned, never ranked, and Gates 70 and 72 write them, with D-81's era rule.

**Hand-offs:**
- **Gate 9:** whose Notoriety counts for a crew (default: the host's); the rank band.
  - For feuds, ED-092's band stands (gang rank within 2, or Notoriety within 1).
  - **Gate 12 note (ED-222):** Gate 9 answered both: "rank" in these bands is the **effective rank** (Gate 9 D3: the highest of gang rank now, the highest held in 90 real days, and Notoriety + 1), and the bully cut's stronger side reads the same (ED-092 and ED-105 amended; XF-596); a crew's Notoriety is its highest member's (Gate 9 C2).
  - For chrome harvesting, both conditions are required, so a veteran with low Notoriety still cannot strip a newcomer (ED-092 narrowed by ED-105; SB-011's Critic C).
- **Gate 9:** one clock across players for boards that rank other players (the Wall, the Lens, the spread) under ED-094. **Gate 12 note (ED-222):** answered by Gate 9 A5 (real time between players; XF-564).
- **Gate 11:** the phone's pages, including the Ledger.
- **Gate 84:** may lengthen the fresh cut's one in-game day (one hour of play) as a tuning number (P9).
- **Gate 87:** the size of *Fortuna Living*'s spread.
- **Gate 53:** an appraisal basis for T10's 5% fee on exploits with no taxidermy price or purse (a register, a pink slip, colours, a vault plate, the Krane's head; Gate 12 note, XF-546: not "the R-800 skull").
- **Each spec gate:** its track's full ranks.
- **Gate 92:** G's hours.

## K. Record (author's self-check, version 4, 7 December 2026)

**Gate 5's acceptance criteria:**
- **(1) Every track has its unlocks, its loss rules and its readout.** B: T1 to T17, with T2b, each with all three, plus the penalty states. H says what is not a track.
- **(2) One act, one reward.** D: ED-093's rule, with every pair listed. C and E add no unlisted reward: Notoriety is a recount, and later acts at other keepers are separate acts.
- **(3) The cross-system table.** E.
- **(4) No hand-holding.** A rule 4 and F.

**C0:**
- **(a) Depth:** n/a; each spec gate meets it.
- **(b) Canon:** C.1 to C.4, C.7, C.10 to C.15 are kept as written. This version follows C.13's owner memory (T5) and C.3's Empire rank (T16), and gives Presence the boosts that Gate 4 E3, SB-043 and SB-048 set. New numbers appear only where the sources give none, each logged (ED-085 to ED-112). No conflict-register entry is needed.
- **(c) Era:** every track is Era 2. MI-199's Era 1 logbooks are stated. XG-084 is cited; the remaining 19.4 rows are logged as XF-303's follow-up.
- **(d) Numbers:** they match Gate 4 (I6, F's fees, D's hours). C's worked examples add up. G's rows follow from C and Gate 4.
- **(e) Originality:** plain words (Stranger to Family; Squatter to Baron, with Freeholder in place of "Proprietor", which sits beside C.1's "Lounge Proprietor"; Journeyman; the wallet).
- **(f) Limits:** R-8 holds. No minors appear in any track or ranking. Troop 66 has no track and no ink, and appears on ladders under ED-011.
- **(g) Ideas:** H carries MI-091, MI-093, MI-096 and MI-199 with their Fix lines, and records the declined ideas.
- **(h) Proposals:** ED-085 to ED-112.
- **(i) Stands:** Gates 1 to 4 stand. T7's sponsor boost is Gate 4 E3's.
- **(j) Feel and presentation:** no competition is added. T4, T12 and T13's seats are presented by their spec gates under Gate 74.
- **(k) Troop 66:** ED-011 on T4 and T12; no troop ink.
- **(l) No chores:** no log-in reward, no decay by time, and the wallet is never a task.

### How attempt 3's findings were fixed (version 4)

| Finding | Fix |
| --- | --- |
| R-1: SB-030's maker loyalty had no place | T17 (ED-111): keeper, steps, its own D row in place of T5, the test-driver act, discounts that replace store rep's (inside I6), sponsor gear bound and rated by Gate 6 (B's Kit Rating line reworded), the founders' feud and a robbed warehouse as losses, the readout, E rows, sources line |

Minor findings fixed:
- M-1: H places the smaller tracks.
- M-2: T16 in the buying rule and D.
- M-3: the set bonus is Open House Rep, and Insight is added.
- M-4: the backstop counts rewards, D's table is closed, and the act at the keeper moves the track (ED-112).
- M-5: ED-088 and ED-096 marked as refined.
- M-6: T10's entries and a default weight.
- M-7: a robbed house remembers you.
- M-8: E rows.
- M-9: F's places; G's real-time note.
- M-10: the tribute's colour; Gate 42's payouts.

Optional points: O-1 and O-3 go to Gates 84 and 87; O-2 is taken (F.4).

### How attempt 2's findings were fixed (version 3)

| Finding | Fix |
| --- | --- |
| R-1: store routes and trade feats rode on contracts, making three-track acts; the Salvage Cathedral route was a sale | T5 moves only by wins in the hobby or the owner's own jobs offered at the counter; T11's mark is awarded when the feat is brought to the old hands; both are separate acts (ED-106); D lists them, adds a backstop (gang Rep dropped if any act would move three tracks) and says contracts and invasions never count for T5 or T11; the Salvage Cathedral counts only stripping a named car from one won or stolen; C.1's rivals are NPCs |
| R-2: T16's clean-deed count broke Gate 4's path | Every bought deed counts in any cash, with floors and fit-outs (ED-107); the path table is recomputed step by step to H5 |

Minor findings fixed:
- M-1: every store's route.
- M-2: T12 covers every competition on the list.
- M-3: the bus is weekly.
- M-4: MI-097's Plat Room; foreclosure for you counts; forced plots fill caps without value.
- M-5: the GDD's Welcher terms, with no racing bar.
- M-6: markups (ED-108).
- M-7: the radar is Gate 45's to end.
- M-8: the tribute is one-off.
- M-9: the Notoriety sums.
- M-10: D rows.
- M-11: E rows.
- M-12: the Ledger on the phone is Gate 11's call.
- M-13: G.
- M-14: the Era 1 club room.
- M-15: Gate 9's clock.

Optional points taken: O-1 (Freeholder), O-2 (T11's marks named), O-4 (to Gate 53) and O-5. O-3: the bounty side of "bounty and trophy records" is C's Most Wanted multiplier, rivals' boards and T10's captures.

### How attempt 1's findings were fixed (version 2)

| Finding | Fix |
| --- | --- |
| R-1: MI-199 not carried | T10 and H carry it with every Fix line, the era split, its Notoriety point and its readout |
| R-2: Presence had no boosts | T7 has live Read plus three district boosts, stacking to +2 inside I6; D lists them |
| R-3: a robbed store forgot you | T5: the owner remembers at every site (C.13); markup after one robbery, ban after two or a betrayal; each lifted by its stated price |
| R-4: Notoriety not one count | C is the only table, weighted so that C.2's examples and C.15 land at level 2; MI-093's loan doubling; MI-096's certified Notoriety for the bus; any player opens on Sundays; G reworked from C |
| R-5: the one-act rule broken | ED-093 restates it (Notoriety is a recount; later acts at other keepers are separate), and D lists every remaining pair, none with three tracks |
| R-6: Empire rank missing | T16, with caps that Gate 4's holdings path fits |

Minor findings fixed:
- M-1: stores with no contest.
- M-2: syndicates, T2b, rivals' boards, the traitor's price.
- M-3: what is not a track.
- M-4: the cookie ban and the scout radar.
- M-5: E's added rows.
- M-6: E's citations.
- M-7: no laser for earned ink.
- M-8: three trades; the safecracker teaches.
- M-9: the title is chosen at the sign-writer's.
- M-10: the Lens is monthly.
- M-11: the Grudge Book is private.
- M-12: C's wording.
- M-13: clocks.
- M-14: G.
- M-15: T6 is A.2's exception.
- M-16: Troop 66.
- M-18: decisions logged.
- M-19: pointers.
- M-20: K.

M-17's remaining 19.4 rows go to the ledger. Optional points taken:
- O-1: Ledger weights;
- O-2: the host, by default;
- O-3: T5's discounts;
- O-4: raiders;
- O-5: the lifted wallet;
- O-6: harvesting needs both conditions.

### Pass

Gate 5 passed at attempt 4 (fresh critic, 7 December 2026): 0 required, 9 minor, logged as XF-395 to XF-404 (`../reviews/gate-05/findings_a4.md`). Gate 3's replaced store names and "instant photo" were swapped in after the pass (the critic's M-1 and O-1); the other minors wait for the repair pass or the named gates.
