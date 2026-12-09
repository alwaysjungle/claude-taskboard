# Gate 6: Stats, Kit Rating and the skill-versus-gear rule (version 1)

This is the deliverable of roadmap Gate 6 (`../01_roadmap.md` version 7). It needs Gates 2 and 4, which have both passed. It sets the stat model of the player, the crew and their gear; the Kit Rating (KR) math for every game in C.8's table, with the bracket penalty curve; wear and repair; and how C.8's gear gate is reconciled with "hard to master" (session 1's SB-020 band).

**Sources.**
- Appendix C v2.12: C.5, C.6, C.8 (in full), C.9, C.10, C.11, C.14.
- Session 1 (Appendix D v1): SB-008, SB-009 and SB-010 (chrome), SB-017, SB-020 (the band), SB-022 (Nerve), SB-028 (the Tune Sheet), SB-030 (the makers), SB-036.
- Gate 1: XG-080 (Kit Rating math per game lands here) and XQ-02 (does C.8 allow a band?), XQ-20 (body sculpting is looks only).
- Gate 2: P5 and P13, C2.3 (skill beats the in-bracket kit gap, on paper) and template field 15.
- Gate 4: the C.6 gear tiers (F001 to F005), the bots (F007 to F009), the buy-ins (F016 to F020, F039, F063), car parts (F041 to F043), the Shoe-Shine Throne (F059), tuition (F090), sneakers (F125 to F127), the war-rig line, and the stage income table.
- Gate 5: T12 (sub-game ladders, five tiers), T5 (store rep), T17 (maker loyalty, ED-111) and B's Kit Rating line.
- Vehicle roster v3: Performance Index (PI, about 150 to 999 for street cars).
- Map MI-075 (the Champions' Kit), MI-085 (the Bantam Circuit), MI-087 (the High Country).
- Rachel's XD-07: dance is breaking and street dancing.

**Every number here is a tuning placeholder (program R-10).** The spec gates named in each row write the full content.

**Rachel's no-blockers rule.** Every call this gate makes in Rachel's place is logged in `../04_decisions_log.md` (ED-113 to ED-121) and stands until she vetoes it. **The one change to C.8 is in section F, marked as a proposal for Rachel (acceptance 3).**

---

## A. The stat model in one page

Every competition is decided by three things, and only one of them is a stat bought with money.

| Layer | What it is | Scale | Where it comes from | Owner |
| --- | --- | --- | --- | --- |
| **Base ratings** | A person's own ability in one game: the player's, a crew member's, a rival's | 1 to 10 per rating | The player levels by playing that game (SB-020: "your own player levels by playing"); crew and rivals have rating cards (SB-020) | Gate 7 (the player's level curve); the spec gates (crew and rival cards) |
| **Gear bonus** | What kit adds | 0 to +10 per rating | Kit Rating (B), capped by the bracket's band (C) | This gate; the catalogue gates write the items |
| **Skill** | What the hands and head add: execution, decisions, knowledge (Gate 2 C2.3: "none of them is a stat") | 0 to 4 rating-point equivalents per side | Play only | Each spec's field 10 |

**Effective rating** = base + gear bonus − bracket penalty − wear (section E). It runs from 1 to 20; it never falls below 1.

**Machines.** In the machine games (racing, the Death Race and Cradle Carnage, the Bolt Club and Smelter Pit) there are no base ratings. The machine's stock state is the start of its KR, and the driver or pilot adds only skill. In the person games (Concrete Jam, bowling and darts, dojos, the safari, dance and skate, Citizen Strike), the person has base ratings and the gear adds to them.

**Body sculpting changes no stat** (XQ-20). Chrome is gear under this model (D.4): it fills a body slot where a game allows one, and counts inside the band like any other kit.

**Crew.** In team games each member is rated and checked on their own. A team's KR on its crew card is the mean of its members' KRs, for show; the bracket penalty falls on each member below the floor, so one fully kitted star cannot carry two stock players past the gate.

---

## B. Kit Rating

**Each game has 4 to 8 visible ratings** (section D lists them) **and a set of gear slots.** Each slot feeds named ratings. A full kit of the best grade gives every rating 100 points.

**Grades.** Every item has a grade from G1 to G5. An item gives its ratings 20%, 40%, 60%, 80% or 100% of its slot's points. Stock or no item is G0 (0 points).

**Per-rating KR.** A rating's KR is the sum of the points its slots give it, from 0 to 100, after wear (E).

**The game's KR** is the mean of the visible ratings' KRs, rounded to a whole number. This is the number on the kit card and the number brackets check.

**Gear bonus on a rating** = min(per-rating KR, band top) ÷ 10. So a full champion kit is +10 on every rating, and nothing past the band top counts (C).

**Readout.** The kit card is printed by the store or the circuit's scrutineer, not floated on screen (P13): the game's KR, each rating's bar, and each item's condition. Rivals' KRs are read from their walkout sheet or by eye, never from a marker.

---

## C. Brackets, the band and the penalty curve

### C.1 Five brackets per game

Every game's ladder has five tiers, matching Gate 5's T12 tiers and Gate 4's buy-in bands (ED-115).

| Bracket | KR band (floor to top) | Buy-in band (Gate 4) | Who sits at the top |
| --- | --- | --- | --- |
| T1 Street | 0 to 20 | F016, $5k to $50k (pays dirty) | Local hustlers |
| T2 Club | 20 to 40 | F016 | District crews |
| T3 Circuit | 40 to 60 | F017 street ($100k to $500k, dirty) or F018 sanctioned (clean) | Gang teams seeded by pedigree (GDD: street crews in early play-ins) |
| T4 Pro | 60 to 80 | F017 or F018 | Sci-fi cabals (upper playoffs) |
| T5 Championship | 80 to 100 | F019, F020, F063 ($1M; Concrete Jam finals $100k to $900k) | The Real Deals, Troop 66 and the secret bosses (Section 8), at KR 100 |

A game whose ladder starts higher (the Death Race opens at T3, Gate 4 A09) uses only its upper brackets. Bosses use C.14's tiers in place of these names (D.6).

### C.2 The band (SB-020, adopted program-wide by ED-113)

- **Inside the band**, gear adds up to +2 per rating over the bracket's floor: the whole in-bracket kit gap is 2 rating points.
- **Above the band**, extra gear is ignored: the bonus is min(KR, band top) ÷ 10. A KR-70 kit in a T3 bracket counts as KR 60.
- **Below the band**, the gap costs ratings (C.8's penalty, C.3 below).

So at the top of every ladder everyone is fully kitted, and skill decides. "Gear gates the bracket, skill wins the game" (SB-020).

### C.3 The penalty curve

Entering below a bracket's floor costs **0.5 rating points on every rating for each 10 KR of shortfall**, on top of the smaller gear bonus. C.8: "you can enter below it, but the gap turns into a real stat penalty (slower, weaker, less accurate)".

| KR shortfall below the floor | 10 | 20 | 40 | 60 | 80 |
| --- | --- | --- | --- | --- | --- |
| Penalty per rating | −0.5 | −1 | −2 | −3 | −4 |
| Total gap to the bracket's champion (gear plus penalty) | 3.5 | 5 | 8 | 11 | 14 |

The penalty is linear on purpose: a player can read it off the scrutineer's sheet and plan the next buy. It is felt as the GDD's "slower, weaker, less accurate": each game's rating table (D) says what one rating point is in the world.

### C.4 From ratings to the outcome (the conversion C2.3 asks for)

Each game turns its ratings into one composite gap, **d** = the weighted sum, over its ratings, of (side A's effective rating − side B's), with the weights in D summing to 1. Skill adds **s**, side A's skill minus side B's, in rating-point equivalents (each spec's field 10 converts its skills into this unit).

**Chance that side A wins an even contest = 1 ÷ (1 + e^(−0.3 × (d + s)))** (ED-114).

| d + s | 0 | 1 | 2 | 3 | 4 | 6.5 | 10 | 14 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Side A wins | 50% | 57% | 65% | 71% | 77% | 88% | 95% | 98.5% |

**What this means for every spec (Gate 2, field 15 and C2.3):**
- The whole in-bracket kit gap is **2 rating points, +14.6 points of win chance** (50% to 64.6%). Field 15 uses this number unless the spec's game sets no C.8 bracket (then Gate 2's own rule applies).
- **The skill scale.** A novice plays at 0, perfect play at 4. A game's mastery skills, converted by field 10, must sum to **between 3 and 5 rating points**. At least 3 means skill beats the in-band kit gap (C2.3 passes with room). At most 5 means skill cannot beat a stock entry into the top bracket, which C.8 forbids.
- **AI opponents' skill.** Circuit champions play at 3; the Real Deals and secret bosses at 3.5. Lower tiers play at 1 to 2.5 (the spec gates set them).

### C.5 What skill can and cannot close

| Gap | Rating points | Can perfect play (+4 against a novice; +0.5 against a 3.5 champion) close it? |
| --- | --- | --- |
| The in-band kit gap | 2 | Yes against most of the field; against a champion only with the kit near the band top |
| One bracket under the floor (shortfall 20) | 5 | Against a weak field, just; never against that bracket's champion |
| Stock into the top bracket (shortfall 80) | 14 | Never: C.8's "a stock player against a fully kitted champion loses even with perfect play" (1.7%, section H) |

---

## D. Every game in C.8's table

Each row gives the ratings with their weights (for d), the gear slots and the points each slot gives, the KR formula, the brackets, what one rating point is in the world, and how the gear wears. Slot points are out of 100 per rating, so the slots feeding a rating sum to 100.

### D.1 Street racing (C.11; Gates 59 to 62)

- **Ratings (the car's)**: Power 0.25, Launch 0.15, Grip 0.25, Braking 0.15, Top speed 0.10, Durability 0.10.
- **Slots**: C.9's categories. Parts move the car's PI (roster v3's method; Gate 63 writes the PI calculator), and the ratings are read from the build.
- **KR = (PI − 400) ÷ 5**, clamped to 0 to 100. PI 400 is KR 0; PI 900 is KR 100.
- **Brackets are PI classes** (ED-116): T1 up to PI 500, T2 500 to 600, T3 600 to 700, T4 700 to 800, T5 800 to 900. A starter JDM tuner (PI 565 to 675) enters at T2 or T3 stock.
- **The band in racing is the class cap**, because a car cannot ignore its own horsepower. A car over the cap runs restricted to it: the marshal fits a restrictor and notes it on the Tune Sheet (SB-028). The hypercars (PI 960 to 972) race the T5 final restricted to PI 900.
- **Below the floor** the car is slower by physics, and C.8's penalty is **Nerve** (SB-022): the driver's Nerve bar starts 5% shorter for each 10 KR of shortfall (0.5 rating points in d).
- **Unsanctioned duels** at the pull-offs may be raced classless if both drivers agree; the challenged racer names the class (Gate 59).
- **Stickers**: every sponsor sticker is +1 hp, capped at +15 (C.9; ED-019). Stickers count in PI like any other part and have no KR of their own.
- **One rating point** is 10 PI: about 0.5% of lap time (placeholder).
- **Wear**: tyres 5% to 15% per race (consumable: replaced, never repaired); engine 1% to 3% per race, double on nitrous; crash damage by panel. Pushing power past the internals gives C.9's "DANGER TO MANIFOLD" blowout.

### D.2 The Death Race and Cradle Carnage (Gates 66 and 69)

- **Ratings**: the car's six (D.1) at half weight, plus the rig's: Firepower 0.20, Armour 0.15, Ram 0.05, Ammo 0.10.
- **Slots (the rig)**: two weapon hardpoints (Firepower 50 each; ammo racks Ammo 100), armour front, sides and rear (Armour 40, 30, 30), the ram (Ram 100).
- **KR = 0.5 × car KR + 0.5 × rig KR.** Brackets T3 to T5 only (Gate 4 A09 opens at S2).
- **One rating point**: Firepower, 10% damage per second; Armour, 10% less damage taken.
- **Wear**: armour condition falls with hits (the arena's damage model); weapons 2% per event; ammo is consumable.

### D.3 Concrete Jam, 3v3 streetball (SB-017, SB-020; Gates 55 to 58)

- **Ratings (SB-020's eight)**: Speed 0.15, Turbo 0.10, Three 0.15, Dunk 0.10, Pass 0.15, Steal 0.10, Block 0.10, Power 0.15. **Clutch**, SB-020's hidden ninth, shows only in the last 30 seconds: gear can lift it (the jersey), but it has no weight in d and no place in the game's KR.
- **Slots (SB-020)**: shoes (Speed 100, Dunk 100, Block 60), sleeves (Three 100), wristbands (Steal 100, Pass 40), knee brace (Power 100, and fewer injuries), headband (Turbo 100), jersey (Pass 60, Block 40, Clutch 100; SB-020's "crew morale").
- **KR**: the mean of the eight visible ratings' KRs. Each crew member has their own (A).
- **One rating point**: Speed and Turbo, 3% run speed and turbo refill; Three, 3 points of shot percentage from deep; Dunk and Block, 4% jump height; Steal, 3% steal window; Power, 5% shove.
- **Wear**: shoes crease 1% per game (GDD section 7's Crease Police); the Shoe-Shine Throne (F059, $500) restores a pair in full. Other pieces wear 0.5% per game.
- **Performance is the model, not the hype.** A pair's grade is fixed by its model, so a $80k grail on the resale floor (F127) can be a G1 shoe, and a general-release pair (F125) is G0. Price on the resale floor is SB-036's, not this gate's.

### D.4 Starlight Bowling and the darts league (Gates 70 and 71)

**Bowling**, played completely straight ("100% Normal Bowling").
- **Ratings**: Hook 0.25, Carry 0.25, Speed 0.15, Slide 0.15, Accuracy 0.20.
- **Slots**: the ball's coverstock (Hook 100), the ball's drilled core (Carry 100, Accuracy 40; the drill is a pro-shop service on the ball), shoes (Slide 100), the wrist support (Speed 100, Accuracy 60).
- **One rating point**: Hook, 3% more break at the same speed; Carry, 2% more strikes on a pocket hit; Accuracy, 3% tighter spread at the arrows.
- **Wear**: a reactive coverstock loses its hook as it soaks up oil, 1% per game, until it is resurfaced at the pro shop (the repair); shoes 0.5% per game.

**Darts.**
- **Ratings**: Grouping 0.40, Drift 0.30, Release 0.30.
- **Slots**: tungsten barrels (Grouping 100), flights (Drift 100), shafts and points (Release 100).
- **One rating point**: 4% tighter grouping at the treble; 4% less drift.
- **Wear**: flights are consumable (5% per match); barrels 0.2% per match.

### D.5 The Bolt Club and the Smelter Pit (C.5, SB-031; Gate 67), and the Bantam Circuit (MI-085)

- **Ratings (the bot's)**: Drive 0.15, Push 0.15, Weapon 0.25, Armour 0.20, Control 0.15, Reliability 0.10.
- **Slots**: frame (Armour 40, Reliability 100), motors (Drive 100, Push 100), armour plates (Armour 60), weapon (Weapon 100), control chip (Control 100; SB-031's punch-card brain is skill, the chip only how fast it is read).
- **KR ladder fits Gate 4**: a scrap starter (F007, $50k) is about KR 20, a contender (F008, $500k) about 60, a champion (F009, $3M) 100.
- **Brackets**: the Smelter Pit's scrap bouts (T1 and T2), contender bouts (T3 and T4) and the championship (T5); the Bolt Club's tiers use the same bands, for heads, not cash (C.5). The Bantam Circuit is a light weight class with the same model; weight limits per bracket are Gate 67's.
- **One rating point**: Weapon, 10% damage per hit; Armour, 10% less damage; Drive, 4% speed.
- **Wear**: damage carries over between fights (C.5): every hit takes condition off the slot it lands on, so every fight has a repair bill.

### D.6 The dojos and the duelling society (Gate 70)

- **Ratings**: Strike 0.25, Grapple 0.20, Guard 0.20, Footwork 0.15, Conditioning 0.20.
- **Slots**: gloves (Strike 50, Guard 50), wraps (Strike 50), a conditioning programme (Conditioning 100, Footwork 40), a sensei's tuition (Grapple 100, Guard 50, Footwork 60), and in open brackets only, a chrome body slot (see below).
- **Moves are skill.** A fighting style's moves (SB-008's Steel Language) are learned and executed by the player and are never rated. Tuition and conditioning are rated because they are the body's training, and they **lapse** (ED-121): their condition falls 5% for each in-game week without a session, and a session restores it.
- **Chrome** (SB-009, SB-010; Gates 29 to 31) fills a body slot in a dojo's open brackets, in Citizen Strike (the host), on safari and on the street courts only (ED-118). It gives points like any item of its grade and counts inside the band. The sanctioned dojo circuit and the sanctioned Concrete Jam tour ban it.
- **One rating point**: Strike, 5% damage; Guard, 5% damage blocked; Conditioning, 5% more stamina.
- **The duelling society** keeps Gate 2's example: its bracket is the society's own rank, not KR (Gate 2 D, field 15).

### D.7 The monster safari and world bosses (C.14; Gates 47 to 52)

- **Ratings (the hunter's)**: Stopping power 0.25, Reach 0.15, Steadiness 0.15, Tracking 0.15, Capture 0.15, Haul 0.15.
- **Slots**: rifle (Stopping power 100, Reach 50), scope (Reach 50, Steadiness 100), bait and calls (Tracking 100), tranquillisers and nets (Capture 100), the haul rig (Haul 100).
- **Brackets are C.14's tiers**: the High Country's game (MI-087) KR 0 to 20, Tier I Hunter 20 to 40, Tier II Crew 40 to 60, Tier III Syndicate 60 to 80, Tier IV Old God 80 to 100 (Kuthulu; the mech is Gate 68's).
- **The boss's stat block** is a champion of its bracket: base 8, gear bonus at the band top, skill 3.
- **The right kit is a key, not KR.** C.14's boss-specific kit (silver buckshot for the Wolfman, liquid nitrogen for the Blob, harpoons, shock nets) is required to finish that boss, whatever the KR. It has no rating points.
- **One rating point**: Stopping power, 8% damage; Capture, 8% faster sedation.
- **Wear**: rifles 0.5% per hunt; bait, tranquillisers and nets are consumable.

### D.8 Dance and skate (XD-07; Gates 72 and 73)

**Dance: breaking and street dancing** (XD-07).
- **Ratings**: Power 0.20, Footwork 0.20, Freeze 0.15, Flow 0.15, Musicality 0.15, Stamina 0.05, Style 0.10.
- **Slots**: shoes (Footwork 100, Power 50), a spin cap or beanie (Power 50, Freeze 40), pads and gloves (Freeze 60, Stamina 100), the outfit (Flow 100, Musicality 100, Style 100: freedom of movement and the judges' eye).
- **Moves are never gear.** Rachel's ruling (C.8): moves are learned from street dancers at any time, in either era, with no competition needed. Learning and landing them is skill; the gear changes how cleanly they land.
- **One rating point**: 4% wider timing window on that rating's moves; Style, one judge's tie-break.
- **Wear**: shoes 1% per battle; outfits 0.5%.

**Skate.**
- **Ratings**: Pop 0.20, Speed 0.15, Balance 0.15, Grind 0.15, Flip 0.15, Air 0.10, Style 0.10.
- **Slots**: deck (Pop 100, Flip 50), trucks (Grind 100, Balance 50), wheels and bearings (Speed 100), shoes (Flip 50, Balance 50), pads and helmet (Air 100), the outfit (Style 100).
- **One rating point**: Pop, 4% ollie height; Speed, 3% roll speed; Balance, 4% wider landing window.
- **Wear**: decks 2% per session (they snap at 0); wheels 1%; bearings 0.5%.

### D.9 Citizen Strike, the game of the rich (C.8; Gate 71)

- **Ratings**: Toughness 0.20, Mobility 0.15, Aim 0.20, Firepower 0.20, Revives 0.15, Support 0.10.
- **Slots (all Section 8 prices)**: the host from the Flesh Auction (Toughness 100, Mobility 60), the operator rig (Aim 100, Firepower 100), Adrenaline Overclocks (Mobility 40), Remote Defib Revives (Revives 100), Chopper drops (Support 100). The last three are consumables.
- **KR is the rig's value** (ED-117), as C.8 says: "the rich don't play better, they buy better". The $100K Granny tier (F039) is the stock player, KR 0. A rig of $1M is KR 20; $2.5M, 40; $5M, 60; $10M, 80; $15M (F040's whale rig), 100.
- **Brackets are seeded by rig value**, so the GDD's "zero skill-based matchmaking" stays true: the matchmaking is by money. The Velvet Major is T5.
- **The band holds here too**, so a whale's $40M is still KR 100 in the final. **The one thing above the band is Gill Bates's admin wallhack** (Section 8): a cheat, not gear, and beating it is the biggest win in the game. Gate 71 writes how it is beaten.
- **The oddballs** (Meemaw Ethel's butterscotch, the 1776 Flintlock; Section 8) are outside KR. They add no rating points; each breaks one rule. They are the poor player's way through, with buying smarter and stealing a whale's shipment on its way to the Velvet Ranch (MI-060).
- **One rating point**: Aim, 3% tighter spread; Toughness, 8% more health.

### D.10 Competitions outside C.8's table

Fishing (MI-094, MI-095), the sky playground, the Circus and the mech league are on Gate 5's T12 list but not in C.8's table. Their spec gates use this model as written: 4 to 8 ratings, slots, five brackets or Gate 2's own-tier rule, and the ranges in G.

---

## E. Wear and repair

**Condition** runs from 100% down. An item gives its full points at 70% or more; from 70% to 30% its points fall in a straight line to half; below 30% it gives half and has a 2% chance per event, for each 10% below 30, of failing outright (a snapped deck, a thrown belt, a jammed rifle). C.8: "Keeping your gear sharp is part of the cost."

**Repair** (ED-119):
- **At a store**: 30% of the item's new price, scaled by the condition restored (40% restored costs 12% of new).
- **In your own Medium or Large base bay** (C.3): 15%, parts only, as F043 saves the fitting labour.
- **Each repair takes 1 to 5 points off the item's maximum condition** (the catalogue sets it). Gear retires in the end, and that is the money sink.
- **Consumables** (tyres, bait, tranquillisers, nets, flights, ammo, Overclocks, Defibs, Chopper drops) are replaced, never repaired.
- **Exceptions in canon**: the Shoe-Shine Throne restores a pair of sneakers in full for F059's $500, with no loss of maximum (GDD section 7). Resurfacing a bowling ball is its repair. Lapsed tuition and conditioning are restored by a session.

**Found, stolen and junkyard gear** has a hidden condition roll from 30% to 100% (C.9), shown only once it is fitted or tested.

**Gate 4** already counts repairs inside every activity's net hourly rate, so this section changes no income figure.

---

## F. The change to C.8 (proposal for Rachel, ED-113)

**C.8 as written** says gear adds up and a stock player loses to a fully kitted champion "even with perfect play". It sets no top to a bracket's band. XQ-02 asked whether one is allowed.

**The proposal** (SB-020, adopted by session 1 with critic B's note that it amends C.8): every C.8 game has a band, and **gear above a bracket's band top is ignored**.

**What changes**: a player cannot buy past a bracket. At the top of a ladder every finalist is fully kitted, and skill decides between them (P5).

**What does not change**:
- C.8's gate still holds below the band. A stock player enters any bracket, pays the penalty (C.3), and loses to the champion even with perfect play (1.7% in H).
- Gear still gives real stat changes, up to +10 on every rating.
- The best teams still sit at the top of the KR range.
- Citizen Strike's satire holds: the rich still buy their way up the brackets, and Gill Bates's cheat is the one thing above the band.

**If Rachel vetoes it**, the band top is removed, a game's gear bonus becomes KR ÷ 10 with no cap, and the in-bracket kit gap becomes the whole of the bracket's range above the floor. Gate 2's C2.3 then needs each top bracket defined as a single KR level (the champions'), and the rest of this gate stands.

---

## G. Ranges the catalogue gates must stay inside (K3)

| What | Range |
| --- | --- |
| Base ratings | 1 to 10. A new player starts each game at 3 to 5; base 8 and up only from T4 play (Gate 7 writes the curve). Champions are 8 to 10 |
| Effective ratings | 1 to 20 |
| Visible ratings per game | 4 to 8 (Concrete Jam's hidden Clutch excepted) |
| An item's points | Its slot's points × its grade's share (20%, 40%, 60%, 80% or 100%), spread over the ratings the slot feeds. No item gives more points than its grade allows |
| Spread | An item puts 40% to 100% of its points on one rating where its slot feeds several. Items of one grade and one slot differ only in spread |
| Price within a grade | Within 25% of its game's ladder price (below). A dearer item of the same grade buys durability, provenance or looks, never more points, so no item is strictly better than another at the same price |
| Maximum condition lost per repair | 1 to 5 points |
| Wear per use | Inside section D's figure for that slot, ±50% |
| Unique kit (champions' kits, MI-075; boss drops, C.14; T17's prototype) | Grade 5 with a spread no store item has. It counts inside the band like anything else |
| Rule-breakers (Citizen Strike's oddballs, boss keys) | No rating points; each names the one rule it breaks |

**Price ladders per slot, G1 to G5** (ED-120; set here where Gate 4 has no row, and passed to Gate 97's spreadsheet):

| Game | G1 | G2 | G3 | G4 | G5 | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Car parts | $200 | $2k | $20k | $100k | $500k | F041, F042 (per part; PI per dollar is Gate 63's) |
| Death Race rig | $25k | $100k | $400k | $1.5M | $5M | C.6 tiers F001 to F005; Gate 4's war-rig line |
| Concrete Jam | $1k | $5k | $25k | $100k | $400k | Set here; G3 is F001's tier 1 |
| Bowling | $150 | $1k | $5k | $25k | $100k | Set here |
| Darts | $50 | $300 | $2k | $10k | $40k | Set here |
| Bots | $10k | $40k | $100k | $250k | $600k | Fits F007 to F009 (a full G1 bot $50k; G3 $500k; G5 $3M) |
| Dojo gloves, wraps, programmes | $500 | $2k | $10k | $40k | $150k | Set here (programmes per in-game month) |
| Dojo tuition | $25k | $75k | $200k | $500k | $1M | F090 |
| Safari rifles and scopes | $25k | $100k | $400k | $1.5M | $5M | C.6 tiers; F080 |
| Safari consumables | 2% of the tier price per hunt | | | | | Set here |
| Dance and skate | $100 | $500 | $2k | $10k | $40k | Set here |
| Citizen Strike rig | The rig values in D.9 ($1M to $15M) | | | | | F040 |

**Store-new cap**: Gate 4's 70% store-new cap and its resale rules apply to all of these unchanged.

---

## H. Worked example: Concrete Jam at the Gold Cage

Three players' crews meet the Real Deals in the T5 final (band 80 to 100). To show the gear alone, every player here has base 7 on every rating, and every rating moves together, so d is the same on each rating. The Real Deals play at skill 3.5. Our player plays perfectly (4), so s = +0.5.

| Player | Kit | KR | Gear bonus | Penalty | Effective | Gap d to the Real Deals (17) | d + s | Our player wins |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **Stock** | General-release shoes, no kit | 0 | 0 | −4 (shortfall 80) | 3 | −14 | −13.5 | **1.7%** |
| **Mid** | G3 across the slots (about $150k a player) | 50 | +5 | −1.5 (shortfall 30) | 10.5 | −6.5 | −6 | **14.2%** |
| **Band floor** | G4 across the slots | 80 | +8 | 0 | 15 | −2 | −1.5 | **38.9%** |
| **Fully kitted** | G5 across the slots (about $2.4M a player) | 100 | +10 | 0 | 17 | 0 | +0.5 | **53.7%** |

**What skill can close.** Between equal kits, perfect play beats the Real Deals a little over half the time; an average player (skill 2) wins 38.9%. At the band floor, perfect play gets within 11 points of even.

**What it cannot close.**
- The stock crew loses 98 times in 100 with perfect play: C.8 holds.
- The mid crew loses 6 in 7.

**The same mid crew one ladder down.** In a T3 final (band 40 to 60) against that circuit's champion (KR 60, skill 3): effective 12 against 13, d = −1. With perfect play, s = +1, so the final is a coin flip (50%). The KR-50 kit is a T3 kit.

**Base ratings.** The Real Deals' own base is 9, not 7. That is 2 more rating points, which the player closes by levelling (Gate 7), not by buying or by skill alone.

**The same table in Citizen Strike.** The $100K Granny player against a $15M whale in the Velvet Major is the stock row: 1.7% with perfect play, the "$15M whale rig beats a $100K granny rig on stats every time" of C.8. The poor player's way out is not this table: it is buying smarter (a $2.5M rig is KR 40, the top of T2), stealing a whale's shipment, or an oddball.

**Money and time (Gate 4).** A fully kitted crew of three costs about $7.2M in Concrete Jam gear before repairs (six G5 slots at $400k, three players). That is about 14 hours of the sanctioned tour's Stage 2 rate (A07, $500k an hour), or under 4 hours at Stage 3, so the T5 final is a Stage 2 to Stage 3 goal, as Gate 5's T12 row expects of a champion (12 to 25 hours of one game). The T5 buy-in (F063) is $100k to $900k on top.

---

## I. Links to other gates

| Gate | What it takes from here |
| --- | --- |
| 2 | Field 15's in-bracket kit gap is 2 rating points (+14.6 points of win chance); field 10's skill sum must be 3 to 5 (C.4) |
| 4 | No income figure changes (E). New price ladders go to Gate 97 (G, ED-120) |
| 5 | T12's five tiers are C.1's brackets. T17's sponsor parts are G3, bound; the Works Driver prototype is G5 with a unique spread (G). T5's Friend of the House stock and T1's hidden floor sell gear rated here |
| 7 | The player's base ratings and level curve per game, inside G's range |
| 10 | The item schema carries grade, slot, points per rating, condition, maximum condition and wear rate |
| 12 | "No combination breaks Gate 6's ranges": the band caps every stack, chrome included (ED-118) |
| 13 to 28 | Weapons in the safari, the Death Race and Citizen Strike use these slots and grades |
| 29 to 31 | Chrome is gear in a body slot where a game allows one (D.6) |
| 47 to 52 | Boss stat blocks as bracket champions; keys outside KR (D.7) |
| 55 to 75 | Each game's spec fills its own section D row in full |
| 63 | The PI calculator behind D.1 |

**Gate 1's open items.** XG-080 (Kit Rating math per game) is met here. XQ-02 is answered by ED-113, as a proposal Rachel can veto.
