# Gate 5: The progression and reputation framework (version 1)

This is the deliverable of roadmap Gate 5 (`../01_roadmap.md` version 7). It needs Gates 2 and 4, which have both passed. It sets every progression track in the Era 2 sandbox, how the tracks relate to each other, and how the player reads them in the world. Sources:
- Appendix C v2.12: C.1, C.2, C.4, C.7, C.10 to C.12, C.14 and C.15.
- Session 1 (Appendix D v1): SB-016, SB-017, SB-026, SB-033, SB-034, SB-043 and SB-048.
- Map ideas MI-091 (the Assay Office, which Gate 1 section E lands here) and MI-096 (the Open House).
- GDD section 8's rule: "Fortuna Bay rejects casual open-world filler, rubber-band AI forgiveness, and glowing hand-holding lines".
- Gate 2's pillars, above all:
  - P6, permanent stakes;
  - P7, found, not marked;
  - P9, no chores;
  - P13, no hand-holding.

**Every number here is a tuning placeholder (program R-10).** This gate sets the framework: what each track is, how it moves, what it opens, and how it shows. The spec gates named in each row write the full content: every rank's jobs, every title, every store's rare stock.

**Rachel's no-blockers rule.** Every call this gate makes in place of Rachel is logged as a decision in `../04_decisions_log.md` (ED-085 to ED-092), and stands until she vetoes it.

It holds:
- **A.** Four rules every track follows.
- **B.** The track register: every track, its ladder, how it moves, what it unlocks, how it is lost and how it shows.
- **C.** Notoriety: the one track that counts against you.
- **D.** One act, one reward: the double-reward table (acceptance 2).
- **E.** The cross-system table: what a high rank in one track opens in another (acceptance 3).
- **F.** The profile read in the world: the wallet, the body, the boards (acceptance 1 and 4).
- **G.** Pacing: hours to each track's tiers at three play styles.
- **H.** Ideas, declined ideas, and what goes to later gates.
- **K.** Record (author's self-check).

## A. Four rules every track follows

1. **Someone in the world keeps the score.** Every track belongs to a person or an institution in the city:
   - the Night Clerk keeps Alibi Standing;
   - the gang keeps gang Rep;
   - the racers at the pull-offs keep racing Rep;
   - the store owner keeps store rep;
   - the house keeps its client book;
   - the Assay Office keeps the Ledger.

   The score is what that keeper remembers. A rank-up is something the keeper does in person: a card is handed over, a name is painted, a tattoo is inked, a title is called out. No track shows an experience bar, and no rank-up appears as a pop-up.
2. **Earned by doing, never by time.** No track grows from time logged in, from daily log-ins, or from repeating a task that has no risk.
   - Where a source gives a daily structure (the Alibi's dailies and streaks, C.12), the streak raises payouts and Standing for jobs actually done, and missing a day only ends the streak (P9).
   - No rank decays with time away. A rank is lost only through an act: a demerit, a loss, a betrayal, a theft, a switch of gang. This is ED-085.
3. **Losses are real (P6).** Each track names what can take it away, and nothing gives it back for free:
   - demerits drop an Alibi rank;
   - a Welch brands you;
   - a raider can carry out a head mount;
   - a gang switch starts you at the bottom.

   Seats are positions, not ranks, and they turn over on their own clock:
   - a gang's Street Boss seat (by season);
   - the Wall's top 50 (by week);
   - the Lens's Best Dressed 100 (by week);
   - *Fortuna Living*'s base spread (by month).
4. **Found, not marked (P7, P13).** Nothing points the way up:
   - Promotion jobs are offered in person by the keeper, never placed on the map.
   - Titles are never listed. SB-026's 120 racing titles are found by how you play, and racers' talk at the pull-offs hints at a few.
   - What a rank opens is learned from the keeper's own words when the card is handed over, and from other players' bases.

## B. The track register

"Gate" is the spec gate that writes the track in full. "Era" is Era 2 for every track. In Era 1, stores, hotels, gangs and tattoo shops stand as world, with no rank, rep or Presence shown (SB-033, SB-043, C.12; Gate 8 draws the line). The decay and loss column is acceptance (1)'s "decay or loss rules".

| # | Track | Keeper | Ladder | Moves up by | Unlocks | Loss and decay | Readout in the world | Gate |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T1 | **Alibi Standing and rank** (C.12) | The Night Clerk, for the whole chain | E, D, C, B, A, S (paper key, brass key, bronze, silver, gold and black cards) | Standing per contract completed; at the top of each rank, one promotion contract pulled off clean. Streaks of dailies raise Standing per job | C.12's table: the room, the laundry (D), the garage, range and gym (C), the restaurant, tailor and house doctor (B), the vault and the hotel transfer (A), the hidden floor, special contacts and posting your own contracts (S) | Demerits (failed contracts, unpaid invoices, robbing a client) cost Standing, and enough drop one rank. Betraying a client blacklists you from every Alibi until the reinstatement fee is paid ($2M to $10M by rank, Gate 4 F) | The key card in your wallet; the bartender's and doorman's greeting by card; the floors the lift lets you reach; at S, the key tattoo (SB-043) | 46 |
| T2 | **Gang Rep and rank** (C.2) | Your gang, at its corner and HQ | 8 ranks: Lookout to Boss (each gang has its own titles) | Rep per invasion: a spoiled job is large, a dropped host medium, loot by value, plus bonuses for turf defended, a gang at war, and a season with no payoffs ("Solid"). Alibi contracts posted by your gang add a little (D) | C.2's table: turf invasions (1), NPC backup and colours (2), anywhere-at-war (3), signature kit and a second Muscle slot (4), two-invader crashes (5), base raids (6), choosing turf targets (7), the Street Boss seat (8) | Penalties: losing your gang's car, killing civilians on your own turf, taking a payoff. A job taken against your own gang costs Rep with it (C.12). Switching gangs starts you at Lookout, and your old gang treats you as a traitor (C.2). The Boss seat is seasonal | Your colours and the gang's tattoos by rank; how the corner greets you; the HQ throne and crown for the Street Boss; your name on your gang's Most Wanted board when rivals hunt you | 9 (invasions); 36 to 46 (gang jobs) |
| T3 | **Notoriety** (C.2, C.3, MI-091, MI-096) | The city: radio, the tour bus, the papers | Levels 0 to 5 | See C | Invasions at 2 and up; a second invader at 4 and up; bounty multipliers for those who hunt you; the tour bus stop and *Fortuna Living* spread | See C | Radio mentions; the tour bus stopping at your base; *Fortuna Living*'s ranked spread; your face on rival HQs' Most Wanted boards | 9; 87 |
| T4 | **Racing Rep, titles and the Wall** (C.11, SB-026) | The racers at the pull-offs | Rep per circuit (street, the Apex tiers, the Night Ring); gang stickers by tier (C.11); 120 titles; car names; the Wall's top 50 | Rep per win, more for beating higher numbers, leaders and Strays, and for style (near-misses, no contact). Titles come from behaviour. A car names itself at 25 wins | Leaders accept you only with enough Rep (C.11); the next tier after a leader's sticker; a title spoken aloud; a sign-writer's car name ($2k); a mural at #1 | Lost for a loss, a quit duel or a Welch. A Welch brands you a Welcher until the $500k blood-tax is paid (GDD section 8, the Welcher Blacklist). The Wall is weekly. Stickers and titles once earned are kept | Racers say your title when you park; stickers on the car; the name painted on it; the Wall at Vending Row | 59 to 62 |
| T5 | **Hobby-store rep** (C.10) | Each store's owner, one per store (17 in C.10) | 5 steps: Stranger, Known, Regular, Friend of the House, Family | Winning in that store's hobby. Buying alone does not raise it (D) | Up to 15% off at that store (Gate 4 I6, with Presence never past 25% together); rare stock on request at Friend; the owner's side job at Family | Robbing the store: you are banned, the store relocates (C.13), its regulars come after you, and its rep starts again at the new site. No decay | The owner greets you by name; your Polaroid goes on the shop's wall at Regular; the back room opens | Each store's gate (63 to 65, 67, 30, 47, 66, 71, 78 and so on) |
| T6 | **House client books** (SB-034) | Each of the six fashion houses | Walk-In, Client, Private Client, Family | Clean spend at that house (houses refuse dirty notes, SB-034; Gate 4 B) | A private fitting room, made-to-measure, archive pieces, after-hours sales; Fashion Week invitations (SB-045) | No decay. A house feud can freeze it: wearing a rival house costs 10% more (Gate 4 F), and robbing a house drops you to Walk-In | The client card in your wallet; the doorman's welcome; the fitting room's name plate | 78 |
| T7 | **Presence and the Read** (SB-033) | Everyone who sees you | Presence 1 to 10, read live from the outfit on five axes (Money, Street, Colours, Uniform, Odd) | Clothes, condition, fit, labels, crew uniform | Prices (up to 15% off, a 20% markup if you look broke); doors; crowd heat (cosmetic, never Turbo, C.8); Fashion Week invitations (SB-045) | Not a rank: it changes as you change clothes, and wear lowers it. High Presence makes witnesses remember you, which slows your personal heat cooling (C.13) | NPC reactions; SB-033's five-line card on the phone (adopted) | 77 |
| T8 | **Certifications** (C.7) | The flight schools, marinas and dealers | Flight F1 to F5; rotor R1 to R3; sailing S1 to S5; submarine U1 to U3; military ground M1 to M3 (held, XQ-09) | Buying a vehicle of that tier certifies you for it and every tier below on that ladder. U2 is sold only by the Eclipse, after you earn their trust (E). U3 and the never-certifiable craft come only as story, boss or heist rewards | Starting and driving the class; being the crew's pilot in co-op; smuggling contracts by air and sea (C.12); rooftop raid entry (C.15) | Never lost (C.7: per character, never lost) | A licence card per ladder in your wallet; without one, your character says "I don't know what half these switches do" and will not start the craft | 40; 75 |
| T9 | **Pimp empire Rep and rank** (C.1) | The Strip, the stable and the Sovereign Crown | 6 ranks: Curb Hustler to Chairman of the Fur | Rep from cash collected, venues held, rivals beaten, and the stable's rating at each rank-up (the employee satisfaction survey) | C.1's table: workers, venues, the Velvet Lounge, bookings, the throne room, the Crown council seat | Losing venues to rivals, robbed collection runs and a Shook stable lower Rep; below a rank's threshold for a full in-game week, you drop that rank and its newest venue closes. No decay with time | Your fur coat tier; the pimpmobile; the throne room; how the Strip's doormen treat you | 42 |
| T10 | **Trophies, bounties and the Ledger of Exploits** (C.14, MI-091, MI-045, MI-114) | The Assay Office (the Ledger); your base (the mounts) | Not a ladder: a record. Each certified exploit is one Ledger entry with a brass plate | A boss kill or live capture (C.14), a pink slip, a gang's colours, a feud won, a vault plate, a record catch; each brought to the Assay Office and certified for 5% of its appraised value (MI-091) | A certified trophy raises your base's Notoriety on top of C.14's mount bonus (C below; MI-091's Fix); certified clean earned trophies can go to The Gavel (Gate 4 I1); a full set of displayed pieces gives a set bonus (SB-042) | A raider can carry out a head mount (C.14); its Ledger entry stays, marked "taken by" the raider. A bribed fake certificate is struck out of the Ledger when a rival brings in the real one, and its Notoriety goes with it (MI-091) | The Ledger of Exploits in the Assay Office window, which anyone can read; brass plates; the Trophy Hall; the reliquary (MI-114) | 53 |
| T11 | **Trade mastery marks** (SB-016) | The trade's old hands: fences, safe men, the Alibi armourer | 5 marks per trade (burglary, cat burglary, safecracking, pickpocketing), Apprentice to Master | Feats done clean, never points: crack a Hartgrave without tools, lift a watch from a Bratva captain | Harder locks and jobs offered; S-rank special contacts who only work with a Master (E) | Never lost, but a job botched in front of the trade's old hands is talked about, and the next mark needs a second clean feat | What fences and safe men say to you; the tools the armourer offers | 37, 38 |
| T12 | **Sub-game ladders** (C.8, Section 8, SB-017) | Each game's own circuit and crowd | Each sub-game has a rep track, tiers, leaders and a champion, on T4's pattern: Concrete Jam's tour and ranked ladder (SB-017), the Smelter Pit, Cradle Carnage and the Death Race, Citizen Strike, the dojo circuit, darts and bowling, the dance ladder (MI-065; breakdancing and street dancing, XD-07), skateboarding | Wins, more against higher tiers and in style; each game names its style feats | The next tier; the champion's challenge; the game's titles | Losses lower Rep; the permanent stakes each game names (P6: a lost pink slip, a cubed rig, a bruised starter) | Each game's crowd and announcer call your name and title; the game's own wall or board | 55 to 75 (each game) |
| T13 | **Public rankings** (SB-048, MI-096) | The Lens column; *Fortuna Living* | The Best Dressed 100 (weekly); the top bases spread (monthly) | Street Snaps photos and Presence (the Lens); certified Notoriety and Open House Rep (*Fortuna Living*) | Lens top 50: guest lists (held, H); top 10: private appointments at every house and back doors on release day (SB-037); number one: a cover. Top five bases: the tour bus stops at yours | Positions turn over each week or month | The newsstand; your cover framed on your wall; the tour bus outside | 86; 87 |
| T14 | **Earned ink** (SB-043) | One tattoo artist who checks the deed | One design per deed: a feud won (C.4), a boss kill (C.14), a full gang beaten (C.11), S rank at the Alibi (C.12) | The deed, then a visit to the artist | NPCs who know the code react; nobody else can get the design | Permanent: ink cannot be removed, only covered ($80k, Gate 4 F), and a cover-up loses the reaction | On your body, seen in the mirror and by everyone | 84 |
| T15 | **Feud record** (C.4) | The Grudge Book (an in-world notebook) | Feud Heat per open feud; "Made Peace" traits | Rounds of a feud | Higher loot caps and bigger trophies per round; "Made Peace" lowers future feud raids | A feud ends by letting it go, a sit-down or a win (C.4) | The Grudge Book; radio DJs reporting the feud; graffiti on both bases | 9 |

**Penalty states that cross tracks** are listed once here:
- the Alibi blacklist (T1);
- the Welcher brand (T4);
- store bans (T5);
- a gang's traitor mark (T2).

Each is lifted only by its own price: the reinstatement fee, the blood-tax, a new store site with rep at zero, or time in a new gang. None is lifted by waiting. Personal heat and an area's Crime Level are not progression tracks; Gate 45 writes them, and T7 and T3 feed them as C and E say.

**Kit Rating** (C.8) is not a progression track. It is what your gear adds up to, and Gate 6 writes it. A track never adds to Kit Rating directly. A track can open the store or the floor where gear is sold (the Alibi's S floor, a store's rare stock).

**Troop 66** (XQ-11, XQ-16, ED-011, ED-016) has no track. The troop cannot be joined, and nobody earns rep with it, recruits it or partners with it (R-8).

## C. Notoriety: the one track that counts against you

C.2 uses a crew's Notoriety to decide when it can be invaded. MI-091 and MI-096 raise and show it. This gate sets how it is counted. **Notoriety points** are recounted at the end of each in-game day.

| Source | Points |
| --- | --- |
| Holdings: a Medium base 1, a Large base 2, a tower 4, a completed tower 6, an island 8 (the highest one only) | 0 to 8 |
| Each certified trophy in the Ledger (MI-091) | 1 each, up to 10 |
| A pimp empire at rank 3 and up (C.15) | 2 |
| Each invaded mission the crew finished, in the last 7 in-game days (C.2: "Invaded missions pay more and add Notoriety") | 1 each, up to 6 |
| A rank on the Wall's top 50, the Lens's top 50, or *Fortuna Living*'s spread | 2 each |

Levels: 0 points is level 0; 1 to 4 is 1; 5 to 9 is 2; 10 to 15 is 3; 16 to 22 is 4; 23 and up is 5. So:
- a fresh survivor with a Small base starts at level 0;
- a player with a Large base, three certified trophies and one invaded job is at level 2, and can now be invaded;
- a completed tower with ten certified trophies reaches level 4.

**It cools by acts, not by waiting.** The invaded-mission points fall off after 7 in-game days. Holdings and trophies stay while you own them. Selling a tower, or losing a head mount to a raider, drops its points.

**What it opens and costs.**
- It opens invasions at level 2 and up, and a second invader at level 4 and up (C.2).
- Invaders' NPC backup (Muscle Points) scales with it (C.2).
- It sets the Most Wanted bounty multiplier for gangs who hunt you (C.2).
- It decides the tour bus stop (the top five bases, MI-096).

Notoriety buys no discount and no stat. It is the price of showing off, which is P4's "somewhere to show it off" with P6's risk attached.

## D. One act, one reward (acceptance 2)

The rule: **an act moves one track fully.** It may move a second track only if the second track's keeper saw the act and cares about something different, and only if the table below lists it with its reason and its limit. An act never moves three tracks.

| Act | Main track | Second track | Why both | Limit |
| --- | --- | --- | --- | --- |
| An Alibi contract posted by a gang | T1 Standing | T2 Rep with the posting gang (C.12) | The hotel rates your reliability, and the gang rates your loyalty | Contract Rep is at most a quarter of a spoiled invasion's Rep, and at most 3 contracts a day count toward T2, so the Alibi board cannot replace invasions as the gang ladder |
| A win in a hobby (a race, a court game, a bout) | That game's ladder (T4 or T12) | T5 at that hobby's store | The racers rate the win; the store owner rates a customer worth keeping | T5 buys only price and stock: at most 15% off (Gate 4 I6), never Rep or a stat |
| A boss kill, certified | T10 (the Ledger entry) | T3 Notoriety | The record and the exposure are different things; MI-091's Fix: the stamp adds Notoriety on top of C.14's mount bonus | 1 point each, up to 10 points from trophies |
| An earned deed that has its own ink (a feud won, a boss kill, a gang beaten, S rank) | The deed's own track (T15, T10, T4 or T1) | T14, the ink | The ink is only a mark of the deed, and opens no power | One design per deed, once |
| Clean spend at a fashion house | T6, that house's client book | T7, through the clothes worn | Different keepers: the house counts your money, the street reads what you wear | Presence comes from wearing the piece, not buying it, and T6 gives no Presence of its own |
| A Street Snaps photo | T13, the Lens | none | | Presence feeds the Lens, but Presence is T7's live reading and not a reward |
| An invasion spoiled | T2 | none (the loot is money, not a track) | | |

**Not double counted:**
- Buying something never moves a rank, except T6, where spend is what the house counts.
- A purse, a bounty or a sale moves no track. Money is Gate 4's.
- A certification is bought, not earned, so it moves no other track.
- A title (T4) gives no Rep beyond the wins that earned it.

## E. The cross-system table (acceptance 3)

What a high rank in one track opens in another. "Held" marks a link that waits on a declined idea or an open question.

| From (track and rank) | Opens | In (track or system) | Source |
| --- | --- | --- | --- |
| T1 Alibi D | The laundry (Gate 4: the Alibi laundry opens after the first hour) | Money (Gate 4 B) | C.12; ED-072 |
| T1 Alibi B | The tailor (crew gear, Cut & Sew stock), at house standards | T6 and T7: armour-weave linings and alterations | C.12; SB-033 |
| T1 Alibi A | The hotel transfer between the nine hotels | Travel; the haul (Gate 4 A) | C.12 |
| T1 Alibi S | The hidden floor's armourer and outfitter: special gear for every activity (racing parts, streetball shoes, bowling balls, bot parts, Citizen Strike rigs) | Kit Rating in every game (C.8, Gate 6) | C.12; C.15 |
| T1 Alibi S | The key tattoo | T14 | SB-043 |
| T1 Alibi S, with T11 Master in safecracking | The retired safecracker's chain (vaults he built himself) | Heists (Gate 44) | C.12's example contacts |
| T2 Gang rank 3 | Contracts against gangs at war with yours, anywhere | T1's board offers them | C.2; C.12 |
| T2 Gang rank 6 | Base raids on rival players | Bases (C.3, Gate 89) | C.2 |
| T2 Gang rank 8 (Street Boss) | The seat, the throne and the crown in your gang's HQ; 2 Notoriety points | T3 | C.2 |
| T2 with the Cártel del Eclipse (rank 4 with them, or 10 of their Alibi contracts done) | Their trust: the U2 narco-sub sale and its cert | T8 | C.7 ("only after you earn their trust") |
| T2 a traitor mark | That gang's regulars come after you at the stores they use | T5 stores | C.2; C.10 |
| T3 Notoriety 2 and up | You can be invaded (C.2) | Multiplayer (Gate 9) | C.2 |
| T3 Notoriety, top five bases | The tour bus stop and Sunday open houses (Open House Rep) | T13 | MI-096 |
| T4 The Wall #1 | A crew paints your car on the Wall (a mural), and 2 Notoriety points | T3 | SB-026 |
| T4 a full gang beaten (its leader's sticker) | That gang's earned ink design | T14 | SB-043 |
| T5 Friend of the House | Rare stock on request, including the store's competition gear | Kit Rating (C.8) | C.10 |
| T6 Client at any house | A Fashion Week invitation | Fashion Week (SB-045, Gate 86) | SB-045 |
| T6 Family | Archive pieces (an SB-042 set) | The shelf's set bonuses | SB-034; SB-042 |
| T7 Presence 8 and up | Fashion Week invitations; the good tray at jewellers; the rope opens | SB-045; SB-040's dealers; door access (held: SB-047's club doors are a declined idea, Gate 86) | SB-033 |
| T7 high Presence during a crime | Witnesses remember you: your personal heat cools more slowly | Heat (Gate 45) | SB-033; C.13 |
| T8 any F or R cert | The crew's pilot role; air smuggling contracts; rooftop raid entry | T1's board; base raids | C.7; C.12; C.15 |
| T8 any S or U cert | Sea smuggling contracts; sea-floor targets and the hunts that need a sub | T1's board; world bosses (Gates 49, 50) | C.7; C.14; C.15 |
| T9 Pimp rank 3 | Collection runs become invadable, and a Sovereign Crown invader gets a bonus for spoiling one; 2 Notoriety points | T2 invasions; T3 | C.15 |
| T9 Pimp rank 6 | A seat on the Sovereign Crown council, or its overthrow | The Crown's turf (Gate 42) | C.1 |
| T10 certified trophies | Notoriety (C); The Gavel for clean earned lots | T3; money (Gate 4 I1) | MI-091; ED-081 |
| T10 a displayed full set | A set bonus: Presence, morale or fear (SB-042) | Bases (C.3); raids | SB-042 |
| T12 a sub-game champion beaten | That game's titles and its champion's car or kit (where the game stakes one) | T4's titles; Gate 4 I1 (a named champion's car) | C.11; Gate 4 |
| T13 the Lens top 10 | Private appointments at every house; back doors on release day | T6; the resale floor (SB-037) | SB-048 |
| T13 the Lens top 50 | Guest lists | Held: SB-047's clubs were declined (Gate 86 reconsiders) | SB-048 |
| T15 a feud won in three rounds | The rival's trophy (colours, cane, roof sign) for your Hall of Exploits | T10 (certifiable; never sold, Gate 4 I14) | C.4; ED-081 |

## F. The profile read in the world (acceptance 1 and 4)

The player's profile is not a menu. It is spread over the things a person really carries and shows, and a player reads it the way a stranger would. This is ED-086.

1. **The wallet.** An in-world object the survivor takes out and opens in first person. It holds:
   - the Alibi key card (T1);
   - one licence card per certification ladder (T8);
   - the house client cards (T6);
   - the store cards, punched by rep step (T5);
   - your gang's marker by rank, a folded colour (T2);
   - the Welcher notice, if you have one (T4).

   A raider or a mugger who takes your wallet takes nothing that matters: the keepers remember you, and a new wallet comes with the same cards. Losing it is a joke, not a stake. Opening it never pauses the game.
2. **The body and the mirror.** Earned ink (T14), gang tattoos (T2), the fur coat tier (T9), and the clothes whose Read sets Presence (T7). Every base has a mirror, and other players see the same.
3. **The voices.** Keepers and crowds say who you are:
   - the bartender reads your card;
   - racers say your title when you park (T4);
   - announcers call your sub-game title (T12);
   - the Strip's doormen use your rank (T9);
   - store owners use your name (T5).
4. **The boards.** Public records anyone in the city, and other players in their own worlds, can go and read:
   - the Ledger of Exploits in the Assay Office window (T10);
   - the Wall at Vending Row (T4);
   - the Lens's Best Dressed 100 and *Fortuna Living* at every newsstand (T13);
   - each gang's Most Wanted board at its HQ (T2, T3);
   - the Grudge Book (T15).
5. **The phone** shows only what Gate 11 allows: contacts, C.13's footprint map, SB-033's Read card (adopted), and the Ledger's public pages, as the program's information rule (Gate 11) will set. It shows no rank, no experience bar and no list of titles.

**No hand-holding (acceptance 4; GDD section 8; P13).**
- No track draws a line, a marker or a glowing path to its next step. Promotion jobs are offered in person (T1).
- Titles are found by play (T4).
- A store's rare stock is asked for at the counter (T5).
- A rank-up is told by the keeper in the keeper's own voice, once.
- Requirements are never listed on a screen. The keeper says what they want in words, so the player can learn it ("Come back when the pull-off knows your name").
- No opponent, price or track gets easier because a player is behind (Gate 4 I9).

## G. Pacing: hours to each track's tiers

Hours of play for a player who spends about half their time on that track, at three play styles (Gate 2's template item 11):
- **Casual:** about 5 hours a week, playing the activity's loop without optimising.
- **Steady:** about 10 hours a week, playing well.
- **Grinder:** about 20 hours a week, chasing the track.

The style changes the calendar, not the hours, except where a track has a weekly limit. These are placeholders that the spec gates tune, inside Gate 4's hours: for example, the Hustler buys a Medium base at about 17 hours.

| Track | Hour ten | Hour fifty | Top tier, hours (casual / steady / grinder) | Weekly limit that slows a grinder |
| --- | --- | --- | --- | --- |
| T1 Alibi | C rank | A rank | S rank: 70 / 60 / 55 | Three dailies a hotel a day; one weekly heist per hotel |
| T2 Gang | Soldier (3) | Lieutenant (5) | Shot Caller (7): 90 / 75 / 70; Boss is a seasonal seat | One invasion per mission per session (C.2) |
| T3 Notoriety | 0 to 1 | 2 to 3 | 5 follows holdings: about 160 hours (Gate 4: the completed tower at about 105 to 160) | Invaded-mission points fall off after 7 in-game days |
| T4 Racing | A title; Tier 1's first sticker | Tier 3 entry; a named car | The Night Stalker: 80 / 70 / 65 | The Wall is weekly |
| T5 a store | Known | Friend of the House | Family: 40 / 35 / 30 per hobby | None |
| T6 a house | Client (SB-034's hour ten) | Family at one house | Family at all six: about 150 (Gate 4's clean cash sets it) | Two seasons a year (SB-034) |
| T8 Certs | F1 or S1 | F3 or S4 | F5 when the $18M is saved: Gate 4 D (54 to 87 hours) | None |
| T9 Pimp | Corner Manager (2) | Throne of the Hood (5) | Chairman of the Fur (6): 100 / 85 / 80 | Collection runs by venue |
| T10 Ledger | The R-800 skull certified (C.14: your first trophy) | Tier II mounts | No top: a record | Boss returns (Gate 4 I4) |
| T11 Mastery | Journeyman in one trade | Master in one trade | Master in all four: about 120 | None |
| T12 a sub-game | Tier 1 | Tier 3 entry | Its champion: 12 to 25 hours of that game (P2), on top of the gear Gate 4 prices | Each game's own |

## H. Ideas, declined ideas, and what goes to later gates

**MI-091 The Assay Office** (lands here and at Gate 53) is carried:
- T10 is its Ledger, with brass plates, 5% certification and the bribed fake struck out.
- C gives the stamp's Notoriety on top of C.14's mount bonus (Critic B's Fix).
- The 3x price, flagged by Critic C as "a money faucet; tune it", is Gate 4's: it applies only to clean, earned trophies at The Gavel, inside the lot cap and the whale budget (Gate 4 I1, XC-05, ED-081).
- The Assay Office is also where a clean, earned trophy is certified before The Gavel (this corrects Gate 4's "the Hall of Exploits certifies", XF-327).

**MI-096 The Open House** feeds T3 and T13.

**SB-016, SB-017, SB-026, SB-033, SB-034, SB-043 and SB-048** are carried in B as the tracks they define.

**Declined ideas considered:**
- **SB-032** (The Other Circuits): its four rep tracks and the "Four Elements" title are not used. Gate 62 reconsiders the other circuits under T12's pattern.
- **SB-047** (After Dark): its door system and DJ ladder are not used. The Lens's guest lists and Presence's club doors are held for Gate 86.
- **SB-012** (Fieldcraft): its Fortuna Book of kill scores is not used; the Ledger (T10) records exploits instead. Gate 47 reconsiders.

**To later gates:**
- Gate 9: Notoriety's numbers in matchmaking; the rank band for feuds (C.4) and chrome harvesting (SB-011), set as gang rank within 2 ranks, or Notoriety within 1 level.
- Gate 11: the phone's pages.
- Each spec gate: its track's full rank content (B's last column).
- Gate 92: re-checks the pacing hours.

## K. Record (author's self-check, version 1, 7 December 2026)

**Gate 5's acceptance criteria:**
- **(1) Every track has its unlocks, its decay or loss rules and its in-world readout.** B: fifteen tracks (T1 to T15), each with all three columns, plus the penalty states. A's rule 2 sets no decay by time (ED-085).
- **(2) No two tracks reward the same act twice without a reason.** D: the one-act rule, with every allowed second reward listed with its reason and limit.
- **(3) The cross-system rule is a table.** E.
- **(4) Section 8's "no hand-holding" rule holds.** A's rule 4 and F.

**C0:**
- **(a) Depth:** n/a for a framework; each track's spec gate meets it.
- **(b) Canon:**
  - C.1, C.2, C.4, C.7, C.10, C.12 and C.14 are kept as written.
  - New numbers are added only where the sources give none: C's Notoriety points, T5's five steps, T9's drop rule, the Eclipse trust line, and D's limits.
  - Nothing here contradicts a passed gate or an adopted MI idea.
- **(c) Era:** every track is Era 2, and Era 1 shows none (B).
- **(d) Numbers:** they match Gate 4 (I6's 25% cap, the reinstatement fee, the blood-tax, the cover-up, D's hours).
- **(e) Originality:** the new labels are plain words (the wallet; Stranger to Family; Journeyman). "Family" is SB-034's top house rank, reused for T5's top step by the same meaning.
- **(f) Limits:** R-8 holds. No minors appear in any track, readout or ranking (SB-048's own check). Troop 66 has no track.
- **(g) Ideas:** H.
- **(h) Proposals:** ED-085 to ED-092 are logged as decisions under Rachel's no-blockers rule.
- **(i) Stands:** Gates 1 to 4 stand. C.7's per-character certs and C.12's ranks are unchanged.
- **(k) Troop 66:** no track, no rep.
- **(l) No chores:** no daily log-in rule, no decay that forces play, and the wallet is never a task.
