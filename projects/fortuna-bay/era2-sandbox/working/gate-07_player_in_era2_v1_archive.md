# Gate 7: The player in Era 2 (version 1)

This is the deliverable of roadmap Gate 7 (`../01_roadmap.md` version 8). It needs Gates 1, 2, 4 and 6, which have all passed. It sets who the player is in Era 2, the player's ratings and how they rise, health and the injuries that persist, death and respawn, crew, henchmen and Brain-Linked followers as one system, what the player and each vehicle class can carry, and what carries over from Era 1.

**Sources.**
- Story canon (the story thread's, R-1): DOC-04 sections 4 (failure, free roam), 5 (safe places), 16 (the postgame) and 19 (the Era line), read from the local copy at rev 197 (`/mnt/project-files/road-to-triple-a/working/doc04_revision4_2_rev197.md`); Gate 1 read the live document at rev 212, and nothing cited here differs in Gate 1's record. Rachel's story directions D-59 to D-61 (Troop 66), D-66 (the Dark Stalker in Era 2), D-67 (the activities are Era 2), D-81 (dance moves any time), D-82 (the first trophy), D-85 and D-86 (the cookie ban), in `pending_directions_b11.md`.
- Appendix C v2.12: C.1 (the pimp empire's recruit-anyone and Brain-Link), C.3 (bases: henchman caps and Brain-Link bandwidth), C.6 (crew upgrades, wages, walkouts), C.12 (the Alibi house doctor), C.14 (henchmen are real).
- The GDD v2.12, section 8's stakes table (p13): "Injured starters stay bruised in the real world"; "cracked ribs slow open-world sprint speed and add weapon-aim sway until treated at a back-alley clinic"; the Death Race's "co-pilot permadeath"; section 9's "trunk-inventory rules" (XG-087).
- Session 1 (Appendix D v1): SB-009 and SB-010 (chrome, the base med bay and its surgeon), SB-015 (con crew roles), SB-020 (recruit anyone, the player creator, "your own player levels by playing").
- Map ideas: MI-102 The Hiring Hall and MI-153 The Retired (Gate 1 section E lands both here).
- Gate 1: XQ-03, XQ-26, XQ-31 (answered or carried in A), XG-087 (trunk inventory), XG-122 (Troop 66 never hireable).
- Gate 2: field 13 (stakes: "the injury, death and respawn rules (Gate 7)") and the worked example's duelling stakes.
- Gate 4: start cash (J3), carrying cash (section A: pockets $20k, backpack $500k, duffel $1M, car boot $20M, van $60M, armoured truck $150M; $1M weighs about 10 kg), F006 crew upgrades, F048 bandwidth, F049 wages, F069 chipped labour, upkeep (G), one in-game day = one hour of play.
- Gate 5: T7 (a Colours read changes who will join your crew), T11 (trade marks), T12 (a champion in 12 to 25 hours of one game).
- Gate 6: section A (base, gear, skill; the injury term), G (base ratings 3 to 5 at the start, 8 and up only from T4 play), ED-126 (crew training on F006).
- Rachel's XD-11 (ED-133): Brain-Link by surgery and Bates firmware.

**Every number here is a tuning placeholder (program R-10).** Gate 92 balances the whole sandbox.

**Rachel's no-blockers rule.** Every call this gate makes in Rachel's place is logged in `../04_decisions_log.md` (ED-134 to ED-142) and stands until she vetoes it. Questions for the story thread are XQ-35 to XQ-37; each has a working assumption used here and marked as such.

---

## A. Who the player is in Era 2

**The survivor.** The Era 2 player is the story's survivor: Dulce, C-Note or Ryo, whoever M-C2-20 set (DOC-04 section 1's "Version" and section 3: `PLAYED` is "from M-C2-20 on the survivor"). This answers **XQ-03** with Gate 1's working assumption, now decided under the no-blockers rule (ED-134). The sandbox is the survivor's: his name, his history, his voice pool (TX-06, DOC-04 section 9) and his own hustle, which "never closes" (DOC-04 section 16: Dulce's house calls, C-Note's cash boxes or Ryo's getaway jobs). Lines the sandbox writes for him follow D-70 and D-71 (program R-8) and are written once per survivor where they name him (DOC-04 section 9: "A line that names something variable ... is written once for each value it can take").

- **XQ-31** (would C-Note refuse the pimp empire) stays moot while only the survivor is played; if C-Note is the survivor, Gate 42 asks the story thread before any line of his touches the empire. Carried to Gate 42.
- **XQ-26** (story content and a sculpted survivor) is carried as Gate 1's working assumption: sculpting opens only after the postgame (Gate 8), so story-owned content never meets a sculpted survivor; in the sandbox, NPC lines react to the look he now has (D-70), while his name, history and voice pool stay his. Gate 33 owns sculpting; this gate sets that **no sculpt changes a rating** (Gate 6 A; XQ-20).
- **The postgame comes first.** PG-02 to PG-08 are the story's (DOC-04 section 16). Everything here applies from the end of the postgame, except death and respawn in free roam, which follow DOC-04 section 4 throughout (B4).

**No player creator for the survivor.** The survivor's face, build and height are the story's (D-19 to D-27, D-72). SB-020's player creator makes **a crew player** for Concrete Jam, never the survivor; the survivor plays Concrete Jam as himself, with the start ratings in B1.

---

## B. The player's body: ratings, health, injuries, death

### B1. Ratings and how they rise

Gate 6 splits every competition into base ratings, gear and skill. This gate writes the base ratings' **level curve** (Gate 6 section I's row for Gate 7).

- **Start.** In each person game (Gate 6 D.3 to D.8) the survivor starts with every base rating at 3 to 5 (Gate 6 G). The spec gate sets the spread for each survivor (Ryo the getaway driver starts higher on footwork than on shooting, and so on), always summing to the same total, so no survivor is stronger overall.
- **Game level.** Each person game has a **level from 0 to 7**. Every base rating in that game is its start value plus the level, capped at 10.
- **What raises a level.** Paid bracket matches only (Gate 6 A: "which means paid bracket play"; P4). Level *n* needs **4 × (n + 3)** matches since the last level: 16, 20, 24, 28, 32, 36 and 40, so **196 matches** from level 0 to level 7. At a typical five minutes a match that is about 16 hours, inside T12's 12 to 25 hours for a champion (Gate 5).
- **Which brackets count.** A match counts toward a level only if its bracket may hold the highest rating that level would give (Gate 6 C.1's caps; G's "base 8 and up comes only from T4 play"):

| A rating rising to | Counts in |
| --- | --- |
| 4, 5 or 6 | Any bracket |
| 7 | T2 or higher |
| 8 or 9 | T4 or T5 |
| 10 | T5 only |

  A rating already at its start value plus the level, or at 10, simply stays; the level still rises for the others.
- **Never bought.** No item, trainer, chip or firmware raises the survivor's base ratings. Tuition and crew training are gear (Gate 6 ED-126); body sculpting is looks (XQ-20); chrome replaces a gear slot (Gate 6 ED-124).
- **Machines.** Racing, the bots and the Death Race rig take their base from the machine (Gate 6 D.1, D.2, D.5). The survivor's own level there is skill, not a rating.
- **Crew members** with a rating card (C below) level on the same curve when they play paid matches with the survivor. **Brain-Linked followers never level** (C5).

### B2. Health, stamina and healing

- **Health** 100 (armour and chrome add to it, Gates 27 and 31). **Stamina** 100, spent by sprinting, climbing and melee.
- **Out of a fight, health comes back by itself to 60** over a minute. Above 60 it needs treatment: a medkit (a consumable, Gate 32), a clinic, a base med bay or the Alibi house doctor (B3). Nothing here is a chore (P9): a medkit is used in one press, and a visit is a choice, not a schedule.
- **Downed.** At 0 health the survivor is downed for 30 seconds. A crew member, henchman, follower or co-op player can lift him (he rises at 20 health with a fresh injury, B3); otherwise he dies (B4).

### B3. Injuries that persist

An injury is a named condition with an open-world effect, an **injury term** that Gate 6 subtracts from effective ratings, a duration if untreated, and a treatment. It shows on the body (a limp, a strapped hand, a bloodied shirt), never as an icon (P13).

| Injury | Typical cause | Open world | Injury term (Gate 6 A) | Untreated | Treatment |
| --- | --- | --- | --- | --- | --- |
| **Bruised** | Concrete Jam contact, a fall, a brawl, a bad landing (skate, dance) | Stamina −10% | −1 on the game's physical ratings (Speed, Turbo, Power; the dojo's Body; dance and skate's Power) | 3 in-game days | Any clinic, $5k; or one in-game day resting at your own base |
| **Cracked ribs** | The Bolt Club, the dojos, the Smelter Pit, a crash (GDD s8) | Sprint −20%, weapon-aim sway +30% | −2 on physical ratings | **Never heals until treated** (GDD s8: "until treated at a back-alley clinic") | Back-alley clinic $25k; licensed clinic $50k; base med bay |
| **Fracture, arm** | Dojo limb targeting (GDD s8), a crash, a fall | No two-handed weapons; aim sway +50% | −3 on the arm's ratings (Three, Pass, Strike, Aim) | Never heals until treated; then 3 in-game days in a cast at −1 | Clinic $50k, or base med bay |
| **Fracture, leg** | As above | No sprint; a limp | −3 on Speed, Turbo, Footwork | As above | As above |
| **Gunshot, shoulder** | Combat, a pistol duel (Gate 2) | Aim sway +40% | −2 on aim ratings | 7 in-game days (Gate 2: "a shoulder costs aim for a week") | Any clinic: 1 in-game day |
| **Gunshot, leg** | Combat | Sprint −30% | −2 on Speed | 7 in-game days | Any clinic: 1 in-game day |
| **Gunshot, torso** | Combat | Bleeds 1 health a second until bandaged (a medkit); then maximum health −20 | −1 on all ratings | 7 in-game days | Any clinic: 1 in-game day |
| **Concussion** | A crash, a heavy blow, a bot's slam | The camera sways after sprints | −1 on decision ratings (Pass, the dojo's Read) | 2 in-game days | Any clinic, $10k |
| **Burns** | Chrome overheat (SB-009), flame weapons, the Death Race | Maximum health −10 | 0 | 3 in-game days | Any clinic |
| **Infection** | A back-alley install or treatment gone wrong (SB-010's roll) | Fever: stamina −30% | −1 on all ratings | Never heals until treated | Antibiotics at any clinic, $10k |
| **Scar** | A sabre cut (Gate 2), a knife, a mauling | None: looks only, kept as status | 0 | Permanent | Removed only at Bates (Gate 33) |

- **Stacking.** The injury term on one rating is its largest injury plus 1 for each other injury touching it, **at most 3** (Gate 6 keeps effective ratings at 1 or more).
- **Clinics.**
  - **Back-alley clinics** take any cash; each treatment rolls 10% for an Infection, less with a better doc (SB-010's chop-docs, learned by word of mouth).
  - **Licensed clinics** take clean cash only, at twice the price, with no roll; once the police return (Gate 45, XQ-30) they report gunshot wounds.
  - **A base med bay** (SB-010: a Medium base or larger, with a surgeon henchman or a robot surgeon arm) treats at a quarter of the clinic price and with no trip.
  - **The Alibi house doctor** (C.12, B rank) treats and revives on the hotel's terms (Gate 46).
- **Crew and henchmen** take the same injuries. A henchman's injury takes him off the roster until treated; a named crew member's adds to their own injury term in games (Gate 6 A: "crew are rated and penalised member by member").

### B4. Death and respawn

**Story rule first.** DOC-04 section 4: "Death or arrest in free roam is never canon in any chapter. The player is put back at the nearest safe place the chapter allows (section 5), with no scene and no line that mentions it; no character ever learns of it ... Any cost in money is a matter for the game's design, outside this package." In the postgame the safe place is "the place PG-08 names" (section 5). This gate keeps that rule in Era 2 and sets the costs.

**Where he wakes.** The nearest of: one of his own bases with a med bay; his Alibi room (C.12, any rank); a back-alley clinic. In the postgame, PG-08's place.

**What it costs** (ED-135):
- **Everything carried and not worn drops where he died:** cash, the backpack's and duffels' contents, loot. It stays for one in-game hour for anyone to take (gangs, invaders, passers-by); after that it is gone. "No Funny Money" makes this the sting (Gate 4: cash is physical).
- **Worn gear stays with him** and loses 10 condition (Gate 6 E).
- **He wakes with one injury** from what killed him (B3).
- **A fee:** $10k at a clinic (any cash), nothing at his own base, the hotel's rate at the Alibi.
- **The vehicle** he was in stays where it is, with its trunk (D2), until towed, stolen or burned.
- **No story state changes,** as DOC-04 section 4 says.

**Death inside an activity.** Each spec gate's field 13 (Gate 2) uses these rules, with these bounds:

| Activity | Can the player die? | What is lost for good |
| --- | --- | --- |
| Person games (Concrete Jam, bowling and darts, dojos, dance, skate) | No. Losing is a loss, and injuries persist (B3) | The buy-in (Gate 4) |
| The duelling society, pistols and sabres | Wounded (B3) | The stake |
| **The duelling society, "to the death"** (Gate 2: "Permanent, under Gate 7's death rules") | He falls and wakes at a clinic (B4) | **Permanent for the society:** his name is entered on the roll as dead, his titles are struck, he keeps a scar, and he may return only by a new challenge after 7 in-game days. An NPC who loses to the death is dead for good |
| Street racing, the Death Race, Cradle Carnage | Yes, in a crash or a kill | The race and the buy-in; the car or rig as Gates 61, 62 and 66 rule. **The Death Race's co-pilot is a crew member and dies for good** (GDD s8: "co-pilot permadeath") |
| The Bolt Club, the Smelter Pit, the mech | Not the pilot (the bot or mech takes the damage); Project TOMORROW's eject (GDD s8) | The machine's repairs |
| Citizen Strike | No (a LAN match) | The charges and the buy-in |
| Hunting and world bosses (C.14) | Yes | Henchmen who die are gone (C.14); a downed hunter loses the carried trophy parts |
| Crime, raids, invasions and feuds (C.2 to C.4) | Yes | As above. C.3: "downing the boss ends the raid". C.2's invader respawn stays C.2's (Gate 9) |
| The Dark Stalker (D-66: "does not care about property or killing you") | Yes | As above, plus what Gate 45 adds |

**Arrest** (once the police return, XQ-30 and Gate 45). Bounded here: an arrest costs what is carried (as death) and a release fee, and never takes a base, a vehicle in a garage or more than one in-game day. Gate 45 sets the rest.

**No permadeath of the survivor.** The survivor is a story lead and the sandbox is his; nothing in Era 2 ends his save. Permanence lives in what is lost: cash, trophies, cars, titles, crew.

---

## C. Crew, henchmen and followers

Three kinds of people work for the survivor. They are hired differently, paid differently, and lost differently.

| Kind | Who | How many | Paid | Rated |
| --- | --- | --- | --- | --- |
| **Henchmen** | The rank and file: garrison, raid defence, hunting parties, muscle on jobs (C.3, C.14) | C.3's caps by base: Small 4, Medium 12, Large 40, a tower 10 per barracks floor | Wages per in-game day (F049) | By tier (C2) |
| **Crew** | Named people with a rating card: drivers, safecrackers, the Concrete Jam crew, the duelling second, the Death Race co-pilot, con roles (SB-015) | Up to 12 named crew, who live at a base and count against its henchman cap | A wage, or a share of the job (C3) | Rating card (Gate 6 A), levels by play (B1) |
| **Followers** | Brain-Linked people (C.1's chips, the Root Key, or surgery: XD-11) | C.3's Brain-Link bandwidth: Small 5, Medium 20, Large 75, a tower 300 plus 50 per server floor | No wage (F069); bandwidth $500 per slot per in-game day (F048); Bates's 15% of what they earn (C.1) | Frozen card; firmware only (C5) |

**Never hireable:** Troop 66 (D-61: "you cannot recruit them, or partner with them"; XG-122), minors (R-8), other players' characters, and named story characters (XQ-36, working assumption).

### C1. Where people come from

- **The hiring halls** (MI-102, Era 2; Era 1 they are day-labour halls). Four halls, each sending its own kind:

| Hall | Map area | Sends | Specialist roles |
| --- | --- | --- | --- |
| The Docks dispatch hall | MA-12 | Many cheap grunts | Crane, boat |
| The Cradle gym | MA-15 | Brawlers and heavies, slow but hard to drop | Heavy, bodyguard |
| The Hood barbershop | MA-02 | Lookouts and drivers who know every street | Lookout, driver |
| The Marina cantina | MA-10 | Marksmen and boat crews | Marksman, boat crew |

  Each hall has a board of six to twelve men, refreshed every in-game day, each with tier, role and wage. Hiring is free; the wage starts that day. The top of each board sometimes holds a named crew candidate with a rating card. Adults only; not the harbour master's office (I-138) or MI-040's union gate (MI-102's canon check).
- **Scouting anyone** (SB-020, C.1). Any adult NPC can be watched, rated and offered cash, a favour or gear, as SB-020 and C.1's "recruit anyone" say. A gang member may cost Rep with their gang (SB-020). Gate 5's T7: a strong Colours read changes who will join.
- **The Retired** (MI-153). Seven retired legends, found by their habits with no markers (the wheelman, the safecracker, the cat burglar, the forger, the powder man, the fixer, the con man). Each sets one test job, then joins for a one-off **fee** ($250k to $1M by legend, for Gate 92) **plus a specialist wage**, and brings a **signature skill** money cannot buy (MI-153: "such as the wheelman's escape lines"). C.12 already names a retired safecracker and an old getaway driver as S-rank Alibi contacts; Gate 46 reconciles them (Gate 1 XG-084). Working assumption here: the same two people, met as contacts at S rank, recruitable after their test job.
- **C.1's Loyal workers** can be called into a heist "as a lookout, a distraction or a getaway driver" (C.1). They stay the stable's (Gate 42) and are lent, not hired.
- **Brain-Link** (C5).

### C2. Henchmen

| Tier | Wage per in-game day (F049) | Health | Aim | Breaks and runs when | Training to reach it (F006) |
| --- | --- | --- | --- | --- | --- |
| Grunt | $1k | 100 | Poor | Half the squad is down | Hired so |
| Soldier | $3k | 150 | Fair | Three quarters are down | $50k per man |
| Specialist | $10k | 200 | Good, or a role's craft (driver, marksman, boat crew, surgeon) | Never while you are standing | $150k per man |

- Training is bought on the hall's training floor (MI-102: "pay to raise them a tier ($50k to $2M, C.6)"); the two steps above are F006's first two grades (Gate 6 G: $50k, $150k).
- The base's **armory** module gives every henchman in the tower better guns and armour (C.3). Trophies and displayed sets raise **morale** (C.14; SB-042), which moves the break point one step later.
- Gate 27 turns Health, Aim and the break point into the combat model's numbers.

### C3. Crew

- **Rating card.** Each named crew member has a card in every game they play (Gate 6 A; SB-020), and levels by play with the survivor (B1). Off the court they have an open-world role (driver, safecracker, marksman, pilot with a certification, C.7) and a henchman tier for combat.
- **Pay.** A crew member takes either a **wage** (the specialist rate, $10k per in-game day) or a **share** of each job they work (5% to 20%, set when hired, paid in the job's cash colour, Gate 4 B). A legend takes the fee and the wage (C1).
- **Loyalty** (ED-137). Four steps:

| Step | Reached by | Walks after | What it adds |
| --- | --- | --- | --- |
| Hired | Joining | 1 unpaid day | The job |
| Steady | 10 paid days in a row | 2 unpaid days | Takes a share instead of a wage if asked |
| Loyal | 10 more paid days and 3 jobs won together | 4 unpaid days | C.1's crew support: warns of inbound colours, covers a getaway; answers a raid while off shift |
| Family | 20 more paid days and a feud or boss fought together | Never walks; goes quiet after 7 unpaid days and comes back when paid | Never sells a floor plan; takes a 20% wage cut in a lean week |

  An unpaid day drops one step. A crewmate killed on a job the survivor led drops the dead member's friends one step (Gate 55's chemistry links, SB-020, mark who counts as a friend). Brain-Linked crew have no step (C5).

### C4. Pay, the runner, and walking out

- **Wages are paid every in-game day from the base safe, with no chore** (Gate 4 G; C.6: "paid daily from the base safe"; P9).
- **The runner** (MI-102). One of the survivor's grunts carries each hall's wages to its window every in-game day, on his own. A runner can be robbed (rival gangs, invaders, C.2); that day those men go unpaid unless the survivor pays the hall in person before the day ends. The wage run is geography someone can rob, never a task the player must do.
- **Walking out.** Henchmen walk after 2 unpaid days in a row; crew by their loyalty step (C3). **One in five who walk sells the base's floor plan** to a feud rival, at the same hall (C.6; MI-102; C.4).
- **Staffing below the cap** is allowed and cheaper, at the cost of raid defence (Gate 4 G).

### C5. Followers: Brain-Link (C.1, C.3, XD-11)

Rachel's XD-11, verbatim: "also you can make anyone a brain link user by having a base big enough for a surgery room, and turns the most helpful grandma into a hardened devoted follower, you can also buy bates firmware updates that give them kungfoo or expert marksman , etc, these are expensive upgrades".

**Three routes to a follower.**
1. **Tag a chipped civilian** (C.1: "bootleg chips from the Pavilion line").
2. **The Root Key** (C.1, the Brain-Link endgame).
3. **Surgery** (XD-11; ED-133). The **surgery room** is SB-010's base med bay: a Medium base or larger, with a surgeon (a specialist henchman with the surgeon role, or a robot surgeon arm, SB-010). The subject is brought in alive: talked into it, paid, lured, or taken (kidnap is Gate 43's). The operation takes one in-game day and a **chip at $250k** (a new price for Gate 92). It rolls: with a surgeon henchman, 5% the subject dies on the table and 5% the chip fails at the first reboot (the subject wakes, runs, and knows where the base is, which Gate 89 turns into a raid risk); with a robot arm, 10% each.

**What a follower is.** Devoted: they never walk, never sell a floor plan, never refuse an order, and run more chrome without rejection (SB-009). But, as C.1's design intent has it ("Force and Brain-Link are fast but cap your empire. Loyalty scales best"):
- **No initiative.** No Loyal or Family perks: no warnings, no covering a getaway unasked, no improvising when a plan breaks.
- **Frozen card.** A follower's ratings never level by play (B1). Only firmware moves them.
- **Bates's grip.** Bandwidth is leased and throttled at peak hours (C.3); Bates takes 15% of every Brain-Linked earning (C.1); **every follower reboots at once on a Firmware Update**, mid-shift (C.1), once an in-game week; an EMP on a server floor reboots every follower in the building (C.3); a "Jailbreak" cuts Bates's 15% but sets Bates Security on you (C.1); and Bates Biomechanics keeps a remote kill-switch it can use if you cross Gill (SB-010).
- **What is left inside** (proposal, XQ-37). C.1's chipped workers are "cheerful under PR Auto-Correct, screaming inside". Here: during each reboot the follower is themselves for ten seconds. The grandma asks where she is and whose house this is; then the update finishes and she is devoted again. The story thread is asked whether this fits its Brain-Link canon.

**Bates firmware** (XD-11; ED-133; ED-138). Skill packs for followers only:

| Pack | What it fills | Grades and price per follower (2 × F006; for Gate 92) |
| --- | --- | --- |
| Kung Fu | The dojo's tuition slot (Gate 6 D.6) and melee in the open world | G1 $100k, G2 $300k, G3 $800k, G4 $2M, G5 $4M |
| Expert Marksman | Aim in the open world (Gate 27); Citizen Strike is excluded (no chrome or firmware there, Gate 6 ED-124) | As above |
| Wheelman | Driving for getaways and as a racing crew member's card | As above |
| Streetballer | Concrete Jam's crew-training slot (Gate 6 ED-126) | As above |
| Bodyguard, Boat Crew, Lookout | The henchman role of that name | As above |

- In a person game a pack **fills the trained slot** (crew training or tuition) at its grade, so it counts inside the bracket's band like any gear (Gate 6), and it never lapses while the follower stays linked.
- In the open world a pack raises the follower's combat tier in its discipline: G1 and G2 to soldier, G3 and G4 to specialist, G5 one step above specialist.
- **Never sold as firmware:** a certification (C.7), a trade mastery mark (T11), a legend's signature skill (C1), or a rating above what the follower's frozen card plus the pack's grade allows.
- Packs are sold by Bates and on the shadow web store (ED-132), delivered to a base.

**Limits.** Adults only. Never a Troop 66 scout, never a minor, never another player's character, and never a named story character unless the story thread allows it (XQ-36).

### C6. Loss and replacement (acceptance 3, C.6)

| Loss | Henchmen | Crew | Followers |
| --- | --- | --- | --- |
| **Death** | Gone (C.14). Rehire the same in-game day at a hall; training is lost and must be bought again (F006) | Gone for good. A legend (MI-153) is never replaced; anyone else is replaced by a new hire or scout, starting at level 0 and Hired | Gone; the chip is lost. Replace by a new chip |
| **Unpaid** | Walk after 2 days; one in five sells the floor plan (C.6) | By loyalty step (C3) | Never walk; unpaid bandwidth throttles them (Gate 4 A) |
| **Injury** | Off the roster until treated (B3) | Injury term in games (B3) | As henchmen |
| **Arrest** (Gate 45) | Released on a fee Gate 45 sets | As henchmen | As henchmen |
| **A raid lost** (C.3) | Those downed in the raid die | As henchmen | As henchmen |
| **Bates** | — | — | Reboots, EMP, a Jailbreak hunt, the kill-switch (C5) |

**Wages and upgrades match C.6 and Gate 4:** wages per in-game day from the safe (F049: $1k, $3k, $10k); training $50k to $2M per member per tier (F006); unpaid walk out and some sell the floor plan (C.6). New prices this gate adds, for Gate 92: a legend's fee, the surgery chip, firmware packs.

---

## D. Carrying and trunk inventory

### D1. On foot

Cash is physical: $1M in hundreds weighs about 10 kg (Gate 4 A).

| Where | Holds | What it costs to move |
| --- | --- | --- |
| Pockets | $20k (Gate 4), keys, phone, one small item | Nothing |
| Holsters and belt | One sidearm, one melee weapon, up to four throwables | Nothing |
| Sling | One long gun | Nothing |
| Backpack | $500k (5 kg) or 5 kg of goods (Gate 4) | Nothing |
| A duffel, one hand | $1M (10 kg) (Gate 4) | Sprint −10%; one-handed weapons only |
| Two duffels | $2M | Both hands; no weapon; sprint −25% |
| A person or a body (a downed crew member, a hostage, a kill for the trophy hall) | One | Both hands; walking only |

The arms gates (13 to 27) may refine weapon slots inside these limits. The fixed rule is that a bigger haul costs hands and speed.

### D2. Vehicles, by roster class

Gate 4's anchors are kept: a car boot $20M, a van $60M, an armoured truck $150M, and a cargo plane or a ship beyond that. "Cash" is the most the trunk holds in hundreds; "kg" is the same space for goods. Seats are the roster's.

| Roster class (roster v3) | Trunk: cash / kg | Long-gun rack | A person in the trunk |
| --- | --- | --- | --- |
| Motorcycles: Dirt / Street, Superbike / Hyperbike | $1M / 10 kg (saddlebags) | None (the rider's sling) | No |
| Motorcycles: Cruiser / Chopper | $2M / 20 kg | None | No |
| Hypercar, Euro Exotic | $5M / 50 kg | 1 | No |
| GT / Track Special, Group B / Rally, 90s/00s Tuner, JDM Legend | $10M / 100 kg | 2 | One |
| Classic and Modern Muscle | $20M / 200 kg (Gate 4's car boot) | 2 | One |
| Heavy / SUV / Utility | $40M / 400 kg | 4 | One |
| Service: Box Truck, vans | $60M / 600 kg (Gate 4's van) | 8 | Several |
| Service: Armored | $150M / 1,500 kg (Gate 4's armoured truck) | 12 | Several |
| Service: Bus / Coach | $100M / 1,000 kg (the hold) | 8 | Several |
| Industrial: Hauler, Port & Utility | $500M / 5 t | 4 | Several |
| Other industrial (earthmovers, cranes, road, forestry, demolition) | $2M / 20 kg (the cab) | 1 | No |
| Boats: Personal Watercraft | $1M / 10 kg | None | No |
| Boats: Classic Runabout | $10M / 100 kg | 2 | One |
| Boats: Go-Fast / Offshore | $50M / 500 kg | 4 | Several |
| Boats: Patrol / Military | $100M / 1 t | 12 | Several |
| Boats: Submersible | $20M / 200 kg | 2 | One |
| Boats: Yacht / Sportfisher, Superyacht | $200M / 2 t, plus a safe (Gate 89) | 8 | Several |
| Boats: Workboat | $300M / 3 t | 4 | Several |
| Aircraft: Light Prop, Bush / Floatplane | $30M to $40M / 300 to 400 kg | 2 | One |
| Aircraft: Light Helicopter | $20M / 200 kg | 2 | One |
| Aircraft: Heavy Helicopter, Military Rotor | $300M / 3 t | 8 | Several |
| Aircraft: Private Jet | $100M / 1 t | 4 | Several |
| Aircraft: Airliner / Cargo | $3B / 30 t ("beyond that": the Strip island's $600M, about 6 t, fits; Gate 4) | 12 | Several |
| Oddities (airships, sea oddities) | By the vehicle's spec gate, inside its nearest class above | — | — |

**Trunk rules** (GDD section 9's "trunk-inventory rules"; XG-087; ED-141):
- **What is in a trunk stays with the vehicle.** If the vehicle is stolen, impounded or towed, its trunk goes with it. If it burns, half the cash burns and the rest scatters for anyone to take.
- **A parked vehicle can be broken into** (Gate 38's car break-ins). In the survivor's own base garage only a raid reaches it (C.3).
- **A hidden compartment** (Gate 65 fits it) hides up to a quarter of the trunk from searches (gang checkpoints, police stops once Gate 45 brings them back).
- **C.1's cash-safe trunk** (a pimpmobile upgrade) locks the trunk's cash in a safe a thief must crack (Gate 37's safecracking).
- **The trunk is opened in the world, never in a menu** (P13): the lid lifts and what is inside is there to see.
- **Seats carry crew and henchmen** (the roster's seats); a person in the trunk is a hostage or a body, the city's oldest joke (the GDD's crusher cubes).

---

## E. What carries over from Era 1

| What | In Era 2 | Source |
| --- | --- | --- |
| The survivor: name, history, looks, voice pool | Yes | A; DOC-04 sections 1, 3 and 9 |
| His own hustle | Yes, open from the postgame and never closes | DOC-04 section 16 |
| Allies, territories, wildcards and the dead men's people | As the endings left them | DOC-04 section 16 (END-WS) |
| Faction chains | Open from where he reached | DOC-04 section 16 |
| Money | $1M dirty, all the crime money the crew carried out | Gate 4 J3 |
| Bases | None. The Second Chance has burned (DOC-04 section 16); D-09 ("no empire stands") holds for the postgame. The first base is bought with the start cash (Gate 4 D, H1) | DOC-04 section 16 |
| Weapons he carries at the end, and vehicles in his garages | **Working assumption: yes** (XQ-35, for the story thread) | — |
| The first trophy | The Krane's head (D-82: "your first trophie will be the last missions boss the terminator robot you kill"; C.14's first trophy; Gate 8 hands it over) | Story directions file; Gate 8 |
| Dance moves collected in Era 1 | Yes, as moves he knows; never rated (D-81; Gate 6, XD-07) | D-81 |
| Troop 66's cookie ban | Yes, for life (D-85, D-86; Gate 5) | Gate 5 |
| Ratings in the sub-games | None: the activities are Era 2 (D-67), so every game starts at B1's start values | D-67 |
| Free-roam deaths and arrests in Era 1 | Nothing: never canon (DOC-04 section 4) | DOC-04 section 4 |

---

## F. Links to other gates

| Gate | Takes from this gate |
| --- | --- |
| 6 | The level curve and the injury term (B1, B3), filling Gate 6 A's two hand-offs |
| 8 | When the sandbox starts after the postgame; the first trophy; the halls' Era 1 state (day-labour) |
| 9 | Co-op downs and revives (B2); invader respawn stays C.2's; base raids and the floor plan sale (C4) |
| 27 | Henchman tiers, health, aim and break points as combat numbers (C2); weapon slots inside D1 |
| 29 to 31 | The Brain-Link chip on the body map; the surgery room; Rejection and Load for followers (SB-009) |
| 32 | Medkits and Bates Juice as treatment |
| 33 | Scars removed; sculpting changes no rating |
| 37, 38, 43 | The cash-safe trunk; car break-ins; kidnap as a surgery route |
| 42 | Loyal workers lent to crews; C-Note and the empire (XQ-31) |
| 45 | Arrest, inside B4's bounds; licensed clinics report gunshots; police stops and the hidden compartment |
| 46 | The house doctor; the retired safecracker and wheelman reconciled with C.12 |
| 55 to 57 | Concrete Jam's crew cards, chemistry, the crew player creator, and the salary cap with wages (C3) |
| 61, 62, 66 | Racing crew; the Death Race co-pilot's permadeath |
| 70 | The duelling society's second and "to the death" (B4) |
| 89 | Base med bay, surgery room size, barracks, armory, the garage, and the raid risk of a failed chip |
| 92 | Prices this gate adds: a legend's fee, the $250k chip, firmware packs at 2 × F006, clinic prices |
| 94 | XQ-35 to XQ-37 with the story thread |

---

## G. Decisions and questions

**Decisions (logged as ED-134 to ED-142):**
- ED-134: the Era 2 player is the survivor (XQ-03).
- ED-135: free-roam death drops what is carried for one in-game hour, keeps worn gear at −10 condition, gives one injury and a $10k clinic fee.
- ED-136: the level curve: game level 0 to 7, 4 × (n + 3) paid matches a level, brackets as B1's table.
- ED-137: crew loyalty's four steps.
- ED-138: firmware packs fill the trained slot at a grade; 2 × F006 prices; never a cert, a trade mark or a signature skill.
- ED-139: the surgery chip at $250k, its rolls, and followers' frozen cards.
- ED-140: injuries: the table in B3 and the stacking cap of 3.
- ED-141: trunk capacity by roster class and the trunk rules.
- ED-142: the runner: wages travel to the halls on their own and can be robbed; the player is never made to carry them.

**Questions for the story thread** (raised through the coordinator; each has a working assumption used here):
- **XQ-35.** Do the weapons the survivor carries at the end and the vehicles in his garages carry into Era 2? Working assumption: yes.
- **XQ-36.** May named story characters be hired as crew, or chipped? Working assumption: no.
- **XQ-37.** What does a Brain-Linked person experience inside, in the story's canon? Working assumption: ten seconds of themselves at each reboot (C5).

---

## H. Acceptance check (the author's own)

1. **Story facts cited, none invented; XQ-03, XQ-26, XQ-31 answered or carried.** A and E cite DOC-04 sections 3, 4, 5, 9 and 16 and the story directions; XQ-03 is decided (ED-134), XQ-26 carried with its working assumption, XQ-31 moot and carried to Gate 42. New story questions are XQ-35 to XQ-37.
2. **Injury, death and respawn cover every activity's stakes.** B3's table and B4's activity table cover the person games, duelling, racing and the Death Race, the bots and the mech, Citizen Strike, hunting, crime, raids, invasions, feuds and the Dark Stalker.
3. **Crew and henchmen have hire, pay, loss and replacement rules matching C.6.** C1 to C6, with F006 and F049.
4. **Carrying limits and trunk inventory are numbers per vehicle class.** D1 and D2, kept on Gate 4's anchors.
