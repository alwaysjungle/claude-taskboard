# Gate 6: Stats, Kit Rating and the skill-versus-gear rule (version 7)

This is the deliverable of roadmap Gate 6 (`../01_roadmap.md` version 7). It needs Gates 2 and 4, which have both passed. It sets the stat model of the player, the crew and their gear; the Kit Rating (KR) math for every game in C.8's table, with the bracket penalty curve; wear and repair; and how C.8's gear gate is reconciled with "hard to master" (session 1's SB-020 band).

**Sources.**
- Appendix C v2.12: C.5, C.6, C.8 (in full), C.9, C.10, C.11, C.14.
- Session 1 (Appendix D v1): SB-004, SB-008, SB-009 and SB-010 (chrome), SB-017, SB-020 (the band), SB-022 (Nerve), SB-028 (the Tune Sheet), SB-030 (the makers), SB-031, SB-036, SB-039.
- Gate 1: XG-052 (power sneakers), XG-080 (Kit Rating math per game lands here), XG-119 (the sponsor challenge's gear gate), XQ-02 (does C.8 allow a band?), XQ-11 and ED-011 (Troop 66 in contests), XQ-20 (body sculpting is looks only).
- Gate 2: P4, P5, P9 and P13, C2.3 (skill beats the in-bracket kit gap, on paper) and template fields 10 and 15.
- Gate 3: XO-02 (the sneaker names) and XO-31 (the Slurry).
- Gate 4: the C.6 gear tiers (F001 to F005), crew upgrades (F006), the bots (F007 to F009), the buy-ins (F016 to F020, F039, F063), Citizen Strike (F040, F050 to F053), car parts (F041 to F043), the Shoe-Shine Throne (F059), grails (F067), tuition (F090), chrome (F091, F092), sneakers (F125 to F128), J8's war-rig limit, and the stage income table.
- Gate 5: T5 (store rep), T12 (sub-game ladders), T17 (maker loyalty, ED-111) and B's Kit Rating line.
- Vehicle roster v3: stock PI (street cars 240 to 999) and prices. The roster was revised in place on 7 December (10 renames); no PI or price changed, so nothing here moves.
- Map MI-075 (the Champions' Kit, with critic A's Fix), MI-085 (the Bantam Circuit), MI-087 (the High Country), MI-060 (the Velvet Ranch).
- Rachel's XD-07: dance is breaking and street dancing.

**Every number here is a tuning placeholder (program R-10).** The spec gates named in each row write the full content.

**Rachel's no-blockers rule.** Every call this gate makes in Rachel's place is logged in `../04_decisions_log.md` (ED-113 to ED-131; ED-122, ED-129 and ED-131 revised in version 5) and stands until she vetoes it. **The one change to C.8 is the band, in section F, marked as a proposal for Rachel (acceptance 3).** Racing no longer changes C.8 or C.11 (D.1).

**Version 7 (8 December 2026)** fixes attempt 6's two required findings with one trick rule for every game: a trick displaces gear equal to its stated worth in its game's d, on whatever the bracket checks (**Gate 12 note, XF-488:** read "at least its stated worth": exactly its worth where the check is relative or split, as in street racing and the Death Race, and a flat 20 KR in the band games, C.6; either way the gap stays at most 2). In street racing the refusal counts each side's trick at 85 Speed per point of its worth, so the in-class gap is at most 2 whatever the tricks are worth (R-1; C.6, D.1, G, I; ED-122, ED-128); in the Death Race a trick counts on both halves, so the gap with a trick is 2 (R-2; D.2). It also fixes M-1 to M-7 (table at the end).

**Version 6 (8 December 2026)** (its trick costs superseded by version 7's one rule; Gate 12 note, XF-488) fixes attempt 5's one required finding: in street racing the 170-Speed refusal now reads street Speed, measured Speed plus 170 for a trick carried on both sides, so a trick can never stack on a full class lead and the in-class gap stays 2 points (R-1; B, C.6, D.1, I; ED-122, ED-128). It also fixes M-1, M-2 (the Death Race checks each half on its own, gap 2), M-3, M-6, O-2 and O-3 (table at the end).

**Version 5 (8 December 2026)** fixes attempt 4's two required findings: racing's fade penalty now applies from the line in every format, with nursing inside the skill sum and the Kings' and Night Stalker's one trick counted, so the stock-versus-King result no longer depends on contest length (R-1; D.1, H, F; ED-122); and section A limits the Troop 66 line to skins, with the troop's van won by pink slip under ED-011 (R-2). It also fixes attempt 4's M-1, M-2, M-4 to M-7, M-9 to M-11 and part of M-3 (table at the end).

**Version 4 (8 December 2026)** is rebuilt after Gate 6's third failed review, from the diagnosis of a fresh research team (escalation XE-01, program section 3 step 8; reports in `../reviews/gate-06/research/`). **The diagnosis**: the gate laid SB-020's unit-free arcade scale over games whose sources carry their own numbers, and translated by hand. That failed hardest in racing, whose source is a physics roster. **The fix**: racing is rebuilt from roster v3 on one measured unit. Speed (the measured index) sets the ceiling and Build (the KR) sets the floor; fade is the penalty; the Racing Kings sit at T5. The physics is deferred to Gates 63 and 64 under binding rules (D.1; ED-122 rebuilt; ED-131), and the 108 rows ship as a table. This fixes attempt 3's R-1 and R-2. Every other section stands as version 3 had it, with attempt 3's cheap minors fixed (table at the end).

**Version 3 (8 December 2026)** fixed attempt 2's three required findings:
- Citizen Strike's hosts are priced inside F040 ($1M to $15M, the Flesh Auction), and F050 is the operator rig alone (R-1; D.9, G, ED-125 revised).
- (Superseded in part by version 7's one rule; Gate 12 note, XF-488.) A trick's worth is bounded at 2 rating points and counted as 20 KR toward the bracket check, so it costs every entrant, at or below the floor too, and field 15 can count it (R-2; C.6, ED-128).
- Every game's KR is now weighted by its d weights, so in the machine games the refusal holds the in-bracket gap at 2 rating points (R-3; B, C.2, ED-129).
It also fixed attempt 2's M-1, M-3, M-4, M-7 to M-10, M-12 and M-15.

The **Era**: every competition in this model is Era 2 (D-67). Moves learnable in Era 1 (dance, C.8) are skill and never rated.

**Version 2 (8 December 2026)** fixed attempt 1's four required findings:
- Racing brackets are set by the build's KR, not by PI, so no stock car reaches a band without parts (R-1; D.1, ED-122).
- Every gear effect that is not a rating point is a **trick**, under one rule (R-2; section C.6, ED-123), and chrome replaces a gear slot instead of adding one (ED-124).
- Prices now agree with Gate 4. Competition kit is its own family, and F001 to F005 price the C.6 stat gear (armour, chrome, weapon mods, power sneakers). The war-rig ladder sits inside J8 (R-3; G, ED-120).
- Concrete Jam's crew training is a slot priced on F006 (ED-126). Citizen Strike's KR comes from graded slots priced on F040 and F050 to F053 (ED-125) (R-4).

It also fixed attempt 1's minor findings M-1 to M-9 and M-11 to M-16.

---

## A. The stat model in one page

Every competition is decided by three things, and only one of them is bought with money.

| Layer | What it is | Scale | Where it comes from | Owner |
| --- | --- | --- | --- | --- |
| **Base ratings** | Native ability in one game: a person's (the player, a crew member, a rival), or a machine's stock spec | 1 to 10 per rating, capped by the bracket (C.1) | The player levels by playing that game (SB-020: "your own player levels by playing"), which means paid bracket play (P4). Crew and rivals have rating cards (SB-020). A machine's base comes from its stock spec (D.1, D.5) | Gate 7 (the player's level curve); the spec gates (crew and rival cards) |
| **Gear bonus** | What kit adds | 0 to +10 per rating | Kit Rating (B), capped by the bracket's band (C) | This gate; the catalogue gates write the items |
| **Skill** | What the hands and head add: execution, decisions, knowledge (Gate 2 C2.3: "none of them is a stat") | 0 to 4 rating-point equivalents per side | Play only | Each spec's field 10 |

**Effective rating** = base (capped by the bracket) + gear bonus − bracket penalty − injury (Gate 7 fills the injury term). It runs from 1 to 20 and never falls below 1. Wear is already inside the gear bonus (E).

**Body sculpting changes no stat** (XQ-20). A height chosen in SB-020's player creator keeps the ratings it gave at creation, even if sculpting changes the height later.

**Crew.** In team games each member is rated and checked on their own. A team's KR on its crew card is the mean of its members' KRs, for show. The bracket penalty falls on each member below the floor, so one fully kitted star cannot carry two stock players past the gate.

**Troop 66** sits at the top of T5 in every game it plays (C.1). Under ED-011 (XQ-11), no scout injury is ever scored or shown, and the troop can win. Damage per rating point (D) applies to scouts only as points on a scoreboard, never as harm. No Troop 66 member is ever a champion whose skin is taken (MI-075, critic A's Fix). The troop's cookie van is won by pink slip like every Racing King's car (C.11; GDD section 8, Tier 3): the van only spins out, no scout is hurt, and the troop is never recruited or partnered (SB-024; ED-011).

---

## B. Kit Rating

**Each game has 4 to 8 visible ratings** (section D lists them; darts' three is the one recorded exception, D.4) **and a set of gear slots.** Each slot feeds named ratings. A full kit of the best grade gives every rating 100 points.

**Grades.** Every item has a grade from G1 to G5. An item gives its ratings 20%, 40%, 60%, 80% or 100% of its slot's points. Stock gear, or no item, is G0 (0 points).

**Per-rating KR.** A rating's KR is the sum of the points its slots give it, from 0 to 100, after wear (E).

**The game's KR** is the mean of the visible ratings' KRs **weighted by the game's d weights** (D), rounded to a whole number (ED-129). This is the number on the kit card and the number brackets check. With a balanced kit it equals the plain mean; with a lopsided kit it counts the ratings that decide games more. A trick carried counts 20 KR toward the band-top check only, never toward the floor (C.6, ED-128). **SB-020's chemistry and rivalry** (Gate 5 H's hand-off) are skill-layer effects: linked players' faster passes and wider oop windows, and rival pairs who refuse to pass, sit inside the 4-point skill sum and never in d or KR (Gate 57 writes them).

**Gear bonus on a rating** = per-rating KR ÷ 10. **In the person games** it is capped at min(per-rating KR, band top) ÷ 10. **In the bots and the Death Race rig** it is not capped per rating (parts are physics); the scrutineer refuses any build whose weighted KR is above the band top. **Racing** works on measured Speed (D.1). Either way, in the person games, the bots and the rig, the weighted gear bonus can never pass band top ÷ 10. In racing gear runs to the bracket's Speed cap and the 2-point gap is held by the 170-Speed class (D.1). So the in-bracket kit gap is 2 rating points in every game (C.2).

**Readout.** The kit card is printed by the store or the circuit's scrutineer, not floated on screen (P13). It shows the game's KR, each rating's bar, each item's condition, and the trick carried (C.6). The GDD's overall-rating display ("99-OVR") is the kit card's top line: the weighted effective rating (1 to 20) × 5, shown out of 99 (a full champion at 20 reads 99). Rivals' KRs are read from their walkout sheet or by eye, never from a marker.

---

## C. Brackets, the band, the penalty and tricks

### C.1 Five brackets per game

Gate 5's T12 gives every game a tiered ladder. **Gate 12 note (ED-222):** these bracket labels (T1 to T5) are not Gate 5's tracks (T1 to T17); where a line could be read either way, later gates write "bracket T3" or "track T5" (ED-224). This gate sets its shape: five brackets, matching Gate 4's buy-in bands (ED-115). Each bracket also caps base ratings, so a veteran cannot farm a bracket below their level (ED-127).

| Bracket | KR band (floor to top) | Base cap | Buy-in band (Gate 4) | Who sits at the top |
| --- | --- | --- | --- | --- |
| T1 Street | 0 to 20 | 6 | F016, $5k to $50k (pays dirty) | Local hustlers |
| T2 Club | 20 to 40 | 7 | F016 | District crews |
| T3 Circuit | 40 to 60 | 8 | F017 street ($100k to $500k, dirty) or F018 sanctioned (clean) | Gang teams seeded by pedigree (GDD: street crews in early play-ins) |
| T4 Pro | 60 to 80 | 9 | F017 or F018 | Sci-fi cabals (upper playoffs) |
| T5 Championship | 80 to 100 | 10 | F019, F020, F063 ($1M; Concrete Jam finals $100k to $900k) | The Real Deals, Troop 66 and the secret bosses (Section 8), at KR 100 |

Each bracket runs in two kinds: **street** (unsanctioned: the pull-offs, the courts, the scrap bouts) and **sanctioned** (the tours, the Smelter Pit's contender bouts and up, the Apex). The kind decides what tricks are allowed (C.6) and how the purse is paid (Gate 4).

A game whose ladder starts higher (the Death Race opens at T3, Gate 4 A09) uses only its upper brackets. Bosses use C.14's tiers in place of these names (D.7). In GDD section 8 the Velvet Major is Citizen Strike's whole championship; its final is T5 (D.9).

**A mid-event challenger** (XG-119, the sponsor challenge of XD-05) is checked against the event's bracket like any entrant: the same band, the same penalty and the same trick rule.

### C.2 The band (SB-020, adopted program-wide by ED-113)

- **Inside the band**, gear adds up to +2 per rating over the bracket's floor: the whole in-bracket kit gap is 2 rating points.
- **Above the band**, extra gear is ignored in the person games: the bonus is min(KR, band top) ÷ 10, so a KR-70 kit in a T3 bracket counts as KR 60. **In racing** the extra is ignored by measurement: a car is restricted to the bracket's Speed cap (D.1). **In the bots and the Death Race rig** the extra cannot be ignored, because their parts are physics, and a build whose weighted KR is above the band top is refused at the scrutineer's table or by the challenged racer, and must race the higher bracket or come back with parts removed (D.1). Because the check is weighted, a lopsided build (a Tier 1 sleeper's drag motor on a stock chassis) is legal, but it can never put more weighted gear on the road than a balanced one.
- **Below the band**, the gap costs ratings (C.8's penalty, C.3 below).

So at the top of every ladder everyone is fully kitted, and skill decides. "Gear gates the bracket, skill wins the game" (SB-020).

### C.3 The penalty curve

Entering below a bracket's floor costs **0.05 rating points on every rating for each point of KR shortfall** (0.5 per 10), on top of the smaller gear bonus. The penalty is continuous. C.8: "you can enter below it, but the gap turns into a real stat penalty (slower, weaker, less accurate)".

| KR shortfall below the floor | 10 | 20 | 40 | 60 | 80 |
| --- | --- | --- | --- | --- | --- |
| Penalty per rating | −0.5 | −1 | −2 | −3 | −4 |
| Total gap to the bracket's champion (gear plus penalty) | 3.5 | 5 | 8 | 11 | 14 |

It is felt as the GDD's "slower, weaker, less accurate": each game's row in D says what one rating point is in the world.

### C.4 From ratings to the outcome (the conversion C2.3 asks for)

Each game turns its ratings into one composite gap, **d** = the weighted sum, over its ratings, of (side A's effective rating − side B's), with the weights in D summing to 1. Skill adds **s**, side A's skill minus side B's, in rating-point equivalents.

**Chance that side A wins an even contest = 1 ÷ (1 + e^(−0.3 × (d + s)))** (ED-114).

| d + s | 0 | 1 | 2 | 3 | 4 | 6.5 | 10 | 14 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Side A wins | 50% | 57% | 65% | 71% | 77% | 88% | 95% | 98.5% |

**The skill scale (fixed).** Every game's mastery skills, converted by field 10, sum to exactly **4 rating points** at perfect play; a novice plays at 0. AI skill is on the same scale: lower tiers 1 to 2.5 (the spec gates set them), circuit champions 3, the Real Deals and secret bosses 3.5, and the GDD's "Frame-Perfect Bosses" (the dojo and Bolt Club Real Deals) 4, which only perfect play matches.

**What this means for every spec (Gate 2, fields 10 and 15, and C2.3):**
- The whole in-bracket kit gap is **2 rating points**. Field 15 states it in rating points; converted, it is +14.6 points of win chance (50% to 64.6%). Where a spec's game sets no C.8 bracket, Gate 2's own rule applies.
- Field 10 sums the skill edges **in rating points**, then converts once (adding win-chance points skill by skill overstates the total). C2.3 passes when that sum, 4, is larger than the kit gap, 2.
- A stock entry into a higher bracket starts behind even with perfect play: the gap to that bracket's champion (C.3) is 5 points into T2 and 14 into T5, against at most 4 of skill. Against weaker AI in T2 (skill 1 to 2.5) a stock entry can still win a game in three or four.

### C.5 What skill can and cannot close

| Gap | Rating points | Can perfect play close it? (+4 against a novice; +0.5 against a 3.5 champion; 0 against a Frame-Perfect boss) |
| --- | --- | --- |
| The in-bracket kit gap | 2 | Yes against most of the field. Against a champion, only with the kit near the band top |
| One bracket under the floor (shortfall 20) | 5 | Against a weak field, just. Against that bracket's champion, rarely (about 20% a game) |
| Stock into the top bracket (shortfall 80) | 14 | No. The residual is 1.7% a game and about 0.005% (1 in 20,000) over a best-of-5 final, so C.8's "a stock player against a fully kitted champion loses even with perfect play" holds as a near-certainty (section H) |
| Stock into the top street bracket, carrying a trick worth the full 2 points | 12 | No. 3.1% a game, about 0.03% (1 in 3,600) over a best-of-5 final (H) |

### C.6 Tricks: every gear effect that is not a rating point (ED-123)

Some gear does something no rating point does. Examples:
- SB-009's chrome: the steel jaw ("cannot be knocked out"), the second heart ("revive once"), the reflex booster, the stabiliser, the pneumatic calves' double jump.
- SB-010's maker three-sets: Hōsei's flawless aim, Volkov's knockdown immunity.
- The power sneakers (XG-052, Gate 80, names per XO-02), such as the Updraft Abductor Lows' moon-gravity leaps and hover landings.
- Moveset costumes (Gate 33), combat drugs (Gate 32), SB-022's mirror charm (its 1% start), SB-030's factory-set bonus, and Citizen Strike's oddballs (Meemaw Ethel's butterscotch, the 1776 Flintlock).

Every such effect is a **trick**, and in every C.8 competition one rule bounds it:
- **Sanctioned brackets:** tricks are off. The scrutineer's sheet lists the gear, and drugs are tested. A spec gate may make one named trick legal in its own sanctioned game, and says why.
- **Street brackets:** each competitor may carry **one trick**.
- **What a trick may be worth** (ED-128). Its spec gate converts its effect into rating points through field 10's method, and **no trick may be worth more than 2 rating points** in its game's d. A trick may not remove a loss condition outright: "cannot be knocked out" becomes "survives the first knockout of a match", "revive once" is one revive, and "flawless aim" is a bounded spread cut. Each trick names the one thing it does and its worth.
- **What a trick costs.** A trick counts as **20 KR toward the band-top check** (B), for everyone; it never counts toward the floor, so it never reduces a shortfall penalty. At the band top it pushes the competitor over, so they must drop 20 KR of gear (person games: the excess is ignored; bots and Death Race rigs: refused; racing: the trick counts as 85 Speed per point of its stated worth toward both the cap and the street refusal, on both sides, D.1; the Death Race: on both halves, D.2): there it is a trade, not a stack. **The one line behind every game** (version 7): a trick displaces gear equal to its stated worth in its game's d, on whatever the bracket checks. **Gate 12 note (XF-488):** read "at least its stated worth": exactly its worth where the check is relative or split, and the flat 20 KR in the band games, which is at least a trick's worth since a trick is worth at most 2 points. In the band games a rival's trick never earns the rival more gear, so the flat 20 KR holds the gap; where the check is relative (street racing) or split (the Death Race), the trick counts at its worth, so it never stacks on top of a full lead. **At or below the floor it costs no band room**, stated plainly: there its cost is money (the C.6 price, below) and its bound is its worth. A trick is worth at most what 20 KR of gear is worth (2 points), so a stock entrant with a trick is no better off than one with 20 KR more gear and no penalty relief (C.5, H).
- **Field 15 and C2.3.** A street bracket's top kit is "band-top KR, trick included". The in-bracket kit gap stays 2 rating points, because the trick and the gear share the same 20 KR (in street racing, the refusal counts each side's trick at 85 Speed per point of its worth; in the Death Race the trick counts on both halves: D.1, D.2).
- **Pricing.** An item that carries a trick is priced on the C.6 stat-gear family (F001 to F005) at its grade, never on the competition ladder. So it costs more than a trick-free item of the same grade and slot, and neither is strictly better at the same price.
- **Named exception: Citizen Strike's oddballs** (Meemaw Ethel's butterscotch, the 1776 Flintlock). C.8 says they "break the rules", so each may exceed the 2-point bound, once per match, against one named target, with a counter Gate 71 writes. The Granny draft's free kit (GDD section 8: Meemaw's traits, the Flintlock, the skillet) counts as one trick, the draft's.
- **Keys that need no rating** (C.14's boss kit) are not tricks (D.7).
- **Gill Bates's admin wallhack** is the only effect above every band and outside this rule: a cheat, not gear (D.9).

GDD section 8 fields a Concrete Jam playoff team hovering on power sneakers. Under this rule that team plays a street bracket, with one trick each. Gate 55 says which Concrete Jam brackets are street.

---

## D. Every game in C.8's table

Each row gives the ratings with their weights (for d), the gear slots and the points each slot gives, the KR formula, the brackets, what one rating point is in the world, and how the gear wears. Slot points are out of 100 per rating, so the slots feeding a rating sum to 100.

### D.1 Street racing (C.11; Gates 59 to 62; the physics is Gates 63 and 64's)

Rebuilt in version 4 from the research team's diagnosis (XE-01). Every racing number below is read from roster v3, not translated by hand; the 108 street rows are computed in `gate-06_racing_table.md` beside this file.

- **Two numbers on every Tune Sheet** (SB-028; ED-122 as rebuilt):
  - **Speed** is the car's measured performance index from Gate 63's physics, on roster v3's PI scale and open above 999 (the readout shows "999+"). It measures what the car does, not what it carries, as shipped racing games' performance indexes and real-world classing do (research report_outside: Forza's PI, Gran Turismo's PP, NASA's move to dyno classing). A stock car's Speed is its roster PI.
  - **Build** is the KR: how much of the car's own tuning headroom is fitted, from 0 (stock) to 100 (every slot at G5, which is the car's roster Max Tuned figure). The slot table below gives each slot's share of each rating's headroom; Build is the weighted mean of the six ratings' slot points with weights Power 0.25, Launch 0.15, Grip 0.25, Braking 0.15, Top speed 0.10, Durability 0.10. These weights serve only the Build count; d in racing is measured Speed.
- **One racing rating point is 85 Speed**, for base and gear alike, for every car. Base = (stock Speed − 150) ÷ 85, from 1 to 10 (JDM-36, PI 645, is base 6; JDM-30, PI 905, is 9; EUR-25, PI 999, is 10). Gear = (built Speed − stock Speed) ÷ 85. So each car's gear points run up to its own ceiling (DOM-12's roster gain is 360 to 1,020 hp; EUR-26's is 1,914 to 2,100), and more points never make a car slower. The flat "5% of output" of version 3 is struck.
- **d in racing** is the Speed gap ÷ 85, plus the penalty below. The six ratings (Power, Launch, Grip, Braking, Top speed, Durability) are the shape of a car's Speed, which Gate 63 measures; they carry the slot table and the spread, not a separate d.
- **Slots: C.9's categories**, with each slot's share of the six ratings' headroom:

| Slot | Power | Launch | Grip | Braking | Top speed | Durability |
| --- | --- | --- | --- | --- | --- | --- |
| Engine (intake to forged internals) | 70 | | | | 40 | |
| Drivetrain | 30 | 60 | | | | |
| Suspension | | | 50 | | | |
| Tyres | | 40 | 50 | 30 | | |
| Brakes | | | | 70 | | |
| Weight | | | | | 30 | |
| Chassis (roll cage, seam welding) | | | | | | 100 |
| Aero | | | | | 30 | |

- **Brackets: a Build floor and a Speed cap.** The floor is C.8's gear gate; the cap is C.11's "They accept if your car's class and Rep are close enough". The cap is 150 + 85 × (the bracket's base cap + band top ÷ 10), so a car at the cap performs like a base-cap car with a full band of gear.

| Bracket | C.11 and Section 8 tier | Build (KR) band | Speed cap |
| --- | --- | --- | --- |
| T1 | Tier 1, street | 0 to 20 | 830 |
| T2 | Tier 1, suburban sleepers | 20 to 40 | 1,085 |
| T3 | Tier 2, specialist crews | 40 to 60 | 1,340 |
| T4 | Tier 2, sci-fi interceptors | 60 to 80 | 1,595 |
| T5 | Tier 3, the Racing Kings ("The Real Deals", Troop 66's van among them) at Build 100, and the Night Stalker as T5's secret boss at 3:00 AM | 80 to 100 | 1,850 |

  The roster's "Midnight Pink-Slip Tier-4" car, JDM-14, is read here as a T5 prize, a reading for Gate 61, which also places the GDD's Tier 1 hypercar crews (under Tier 1's two brackets by Speed cap). This is C.8 as written: the Real Deals are at the top of the KR range, and C.11's "Tier 3 cars are fully built".
- **Above the cap, extra gear is ignored by measurement.** A sanctioned event fits a restrictor and ballast until the dyno reads the cap (SB-028); a street rival refuses the race. A car restricted to Speed S performs like a stock car of Speed S because both are measured. So the band works in racing as in the person games, and a stock hypercar cannot farm Tier 1: 39 of the roster's 108 street vehicles are over T1's cap of 830 stock (table).
- **The in-bracket gap.** Sanctioned events run Speed classes 170 Speed wide (2 rating points) under each bracket's cap, and a street rival refuses a car whose **street Speed** is more than 170 above their own. **Street Speed** is measured Speed plus 85 for each point of a carried trick's stated worth, on both sides (version 6, made exact in version 7, attempts 5 and 6 R-1). So in any street duel (Speed gap ÷ 85) + (challenger's trick worth − rival's trick worth) is at most 2, whatever each trick is worth. **Worked line (T5, cap 1,850):** a rival at 1,500 Speed with no trick accepts a car at 1,670 with no trick, or at 1,500 with a 2-point trick, never 1,670 with one. A rival at 1,500 with the mirror charm (worth 0.1, street Speed 1,508.5) accepts a trickless car up to 1,678.5, not 1,840. Two 2-point tricks cancel: 1,500 + 170 against 1,670 + 170 is accepted, gap 2. Every racing trick states its worth (Gate 61 for rivals and Kings, Gate 63 for parts). So the kit gap a skill must beat is 2 rating points, as in every game (C.4; Gate 2 C2.3 counts the class as the bracket).
- **Below the floor: fade, from the line** (research report_ideaman, pitch 2; bounded in version 5). C.8's penalty in racing is heat, and it applies **from the line, in every format a below-floor car can enter**: SB-025's eight formats, each Crew Battle leg and each Gauntlet duel, sanctioned or street, and the Death Race's car half. Below the Build floor a car runs at **five times C.3's figure** for the whole contest (0.5 rating points per 10 KR of shortfall, × 5; 20 points at T5's shortfall of 80). A stock car's tyres, brakes and engine are out of their window at that bracket's pace from the first corner: road tyres go greasy, brakes smoke, the engine heat-soaks or, past its internals, gives the tuning laptop's "BOOST GREED DETECTED" (ED-058, the game's own line for C.9's warning). Because it does not depend on time, no format length can change it, and Gates 59 and 62 need no length rule. **Nursing** a fading car is one of racing's field-10 skills, inside the 4-point skill sum; it never moves the penalty. At or above the floor nothing fades. Nerve (SB-022) keeps its own role in duels and is not the penalty.
- **Tricks in racing.** Each street competitor may carry one (C.6), counted at 85 Speed per point of its stated worth (170 for a full 2-point trick) toward both the cap and the refusal. The Racing Kings and the Night Stalker each carry one: the Stalker's talon-cables and rooftop jump-rams (GDD section 8) are his one trick: one trick with two named effects, 2 points in all, a boss move Gate 61 writes.
- **Stickers** (+1 hp each, capped at +15; C.9, ED-019) are horsepower, so they show in measured Speed. They have no points of their own. SB-022's Nerve seat is a Chassis part; the mirror charm and SB-030's factory-set bonus are tricks (C.6).
- **Engine swaps** (SB-027, "any engine into any car") move the car's ceiling to what the donor engine allows; Build is re-read against the new ceiling (Gate 63).
- **Deferred to Gates 63 and 64, and bound** (ED-131). Gate 63 owns the physics that measures Speed, each car's Max Tuned Speed, each part's effect, the restrictor's mechanics and part prices by car class (C.9: "Prices scale with the car", inside F041 and F042). Gate 64 owns the tuning ranges. They are bound by these rules:
  1. Roster v3 is the anchor: a stock car reproduces its Stock HP and PI, and a full build reaches its Max Tuned HP.
  2. More points never make a car slower.
  3. The class gap stays at 2 rating points.
  4. Every Racing King's full build, and the Night Stalker's, is at least 170 Speed (2 points) faster than the fastest stock car (999), so they are above anything a stock car can bring. Its ceiling is 1,680, so that the build plus its 2-point trick stays under T5's 1,850 cap: the window is 1,169 to 1,680. A King car that measures more is built below Build 100 to fit, never left over the cap. Gate 63 checks that DOM-23 (the Beak: PI 960, 1,400 to 1,650 hp) reaches 1,169 under rule 1.
  5. Gate 63 publishes Max Tuned Speed for all 108 rows, and its calibration reproduces section H's racing result, which covers every format because the penalty does not depend on length.
  Vehicles off the four street sheets (the service and industrial chassis the Death Race and Cradle Carnage take) are measured by Gate 63 with Gate 66 on the street Speed scale; their roster PI, rated within their own category, is not their Speed. Gate 62's boat and air circuits run D.1's model on their own category's Speed scale (measured by Gate 63 with Gate 62), with their own caps and 170-Speed classes; they never race street cars. Motorbikes are on the street sheets and covered here.
- **Wear**: tyres 5% to 15% per race (consumable: replaced, never repaired); engine 1% to 3% per race, double on nitrous; crash damage by panel.

### D.2 The Death Race and Cradle Carnage (Gate 66)

- **d**: 0.5 × (the car's Speed gap ÷ 85 − its fade penalty, D.1), plus the rig's weighted rating gaps: Firepower 0.20, Armour 0.15, Ram 0.05, Ammo 0.10.
- **Slots (the rig)**: two weapon hardpoints (Firepower 50 each), ammo racks (Ammo 100; the rack is the durable part that gives the points, the rounds in it are the consumable), armour front, sides and rear (Armour 40, 30, 30), the ram (Ram 100).
- **KR** is half the car's Build (D.1) and half the rig's weighted KR, a recorded exception to B's single mean because the car half is measured. The car half uses D.1's Speed, cap, 170-Speed classes and fade, and its fade reads the car's own Build floor. **Each half is checked on its own** (version 6, attempt 5 M-2): the car in its Speed class, the rig's weighted KR inside the bracket's 20-KR band (the scrutineer refuses a rig above the band top). So the in-bracket gap is 0.5 × 2 for the car plus 0.5 × 2 for the rig, 2 points as in every game. **A trick in the Death Race** (version 7, attempt 6 R-2) counts on both halves: a trick worth w takes 85 × w Speed of the car's class and 10 × w KR of the rig's band. A 2-point trick therefore costs 1 point of car (0.5 × 2) and 1 of rig (0.5 × 2) and is worth 2: the gap with a trick is (1 − w ÷ 2) + (1 − w ÷ 2) + w = 2. The rig has no base of its own: its ratings are base 1 on a stock car. Brackets T3 to T5 only (Gate 4 A09 opens at S2). A rig starts at G3, which is J8's floor (G).
- **One rating point**: Firepower, 10% damage per second; Armour, 10% less damage taken.
- **Wear**: armour condition falls with hits (the arena's damage model); weapons 2% per event; ammo is consumable.

### D.3 Concrete Jam, 3v3 streetball (SB-017, SB-020; Gates 55 to 58)

- **Ratings (SB-020's eight)**: Speed 0.15, Turbo 0.10, Three 0.15, Dunk 0.10, Pass 0.15, Steal 0.10, Block 0.10, Power 0.15. **Clutch**, SB-020's hidden ninth, shows only in the last 30 seconds. Gear can lift it (the jersey), but it has no weight in d and no place in the game's KR.
- **Slots**: SB-020's six, plus C.8's crew training (ED-126):

| Slot | Speed | Turbo | Three | Dunk | Pass | Steal | Block | Power | Clutch |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Crew training (C.8; C.10 Hang Time's packages; F006) | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | |
| Shoes (competition model) | 80 | | | 80 | | | 50 | | |
| Sleeves | | | 80 | | | | | | |
| Wristbands | | | | | 30 | 80 | | | |
| Knee brace (and fewer injuries) | | | | | | | | 80 | |
| Headband | | 80 | | | | | | | |
| Jersey (SB-020's crew morale) | | | | | 50 | | 30 | | 100 |

- **Crew training** is bought per member per grade on F006's ladder, and it lapses like dojo tuition (E). It is the crew's own work at Hang Time's court, rated as kit so that it counts inside the band.
- **Chrome** on the street courts replaces a slot (ED-124): chrome legs fill the shoes' slot.
- **KR**: B's d-weighted mean of the eight visible ratings' KRs. Each crew member has their own (A).
- **One rating point**: Speed and Turbo, 3% run speed and turbo refill; Three, 3 points of shot percentage from deep; Dunk and Block, 4% jump height; Steal, 3% steal window; Power, 5% shove.
- **Wear**: shoes crease 1% per game (GDD section 7: the sludge and blood of the street); competition shoes are repaired at the store (E); the Shoe-Shine Throne is for fashion sneakers. Other pieces wear 0.5% per game.
- **Competition shoes are not fashion sneakers** (ED-120). A competition model is graded by the hobby store that sells it, on the competition ladder (G). A fashion pair from the release calendar (F125 to F128), or a grail (F067), is G0 in competition whatever its price: that price buys looks and resale (SB-036), not points. The power pairs (XG-052) are tricks (C.6).

### D.4 Starlight Bowling and the darts league (Gate 69)

**Bowling**, played completely straight ("100% Normal Bowling").
- **Ratings**: Hook 0.25, Carry 0.25, Speed 0.15, Slide 0.15, Accuracy 0.20.
- **Slots**: the ball's coverstock (Hook 100), the ball's drilled core (Carry 100, Accuracy 40; the drill is a pro-shop service on the ball), shoes (Slide 100), the wrist support (Speed 100, Accuracy 60).
- **One rating point**: Hook, 3% more break at the same speed; Carry, 2% more strikes on a pocket hit; Accuracy, 3% tighter spread at the arrows.
- **Wear**: a reactive coverstock loses its hook as it soaks up oil, 1% per game, until it is resurfaced at the pro shop (the repair); shoes 0.5% per game.

**Darts** (the recorded exception to the 4-to-8 rule: a dart is barrel, flight and shaft, and a fourth rating would be padding).
- **Ratings**: Grouping 0.40, Drift 0.30, Release 0.30.
- **Slots**: tungsten barrels (Grouping 100), flights (Drift 100), shafts and points (Release 100).
- **One rating point**: 4% tighter grouping at the treble; 4% less drift.
- **Wear**: flights are consumable (5% per match); barrels 0.2% per match.

### D.5 The Bolt Club and the Smelter Pit (C.5, SB-031; Gate 67), and the Bantam Circuit (MI-085)

- **Ratings (the bot's)**: Drive 0.15, Push 0.15, Weapon 0.25, Armour 0.20, Control 0.15, Reliability 0.10. Every bot's frame is base 3 on every rating; the rest is parts.
- **Slots**: frame (Armour 40, Reliability 100), motors (Drive 100, Push 100), armour plates (Armour 60), weapon (Weapon 100), control chip (Control 100). SB-031's punch-card brain is skill; the chip is only how fast it is read.
- **KR ladder fits Gate 4**: five slots at G1 make a scrap starter (F007, $50k, KR 20); at G3 a contender (F008, $500k, KR 60); at G5 a champion (F009, $3M, KR 100).
- **Brackets**: the Smelter Pit's scrap bouts (T1 and T2), contender bouts (T3 and T4) and the championship (T5). The Bolt Club's tiers use the same bands, for heads, not cash (C.5). The Bantam Circuit is a light weight class with the same model. Weight limits per bracket are Gate 67's. A build above the band is refused (C.2).
- **One rating point**: Weapon, 10% damage per hit; Armour, 10% less damage; Drive, 4% speed.
- **Wear**: damage carries over between fights (C.5): every hit takes condition off the slot it lands on, so every fight has a repair bill.

### D.6 The dojos (Gate 70)

- **Ratings**: Strike 0.25, Grapple 0.20, Guard 0.20, Footwork 0.15, Conditioning 0.20.
- **Slots**: gloves (Strike 50, Guard 50), wraps (Strike 50), a conditioning programme (Conditioning 100, Footwork 40), a sensei's tuition (Grapple 100, Guard 50, Footwork 60).
- **Moves are skill.** A fighting style's moves (SB-008's Steel Language) are learned and executed by the player and are never rated. Tuition and conditioning are rated because they are the body's training, and they lapse (ED-121, E).
- **Chrome** in a dojo's open brackets replaces a slot (ED-124): a pair of chrome arms (SB-009's two arm slots, bought as one pair at the C.6 tier) fills the gloves and wraps; chrome heart and lungs (SB-009's slot) fill the conditioning programme. The arm pair costs two slots at the C.6 tier, one per arm (F091, F092 price per slot). The sanctioned dojo circuit bans chrome.
- **One rating point**: Strike, 5% damage; Guard, 5% damage blocked; Conditioning, 5% more stamina.
- **The duelling society** keeps Gate 2's example: its bracket is the society's own rank, not KR (Gate 2 D, field 15).

### D.7 The monster safari and world bosses (C.14; Gates 47 to 52)

- **Ratings (the hunter's)**: Stopping power 0.25, Reach 0.15, Steadiness 0.15, Tracking 0.15, Capture 0.15, Haul 0.15.
- **Slots**: rifle (Stopping power 100, Reach 50), scope (Reach 50, Steadiness 100), bait and calls (Tracking 100), tranquillisers and nets (Capture 100), the haul rig (Haul 100). Chrome eyes replace the scope (ED-124).
- **Brackets are C.14's tiers**: the High Country's game (MI-087) KR 0 to 20, Tier I Hunter 20 to 40, Tier II Crew 40 to 60, Tier III Syndicate 60 to 80, Tier IV Old God 80 to 100 (Kuthulu). The Tier IV check reads the hunter's KR; the mech is Gate 68's own model.
- **The boss's stat block** is a champion of its bracket: base 8 or the bracket's base cap if lower, gear bonus at the band top, skill 3.
- **The right kit is a key, not KR.** C.14's boss-specific kit is required to finish that boss, whatever the KR: silver buckshot for the Wolfman, liquid nitrogen for the Slurry (C.14's Blob, renamed by XO-31), harpoons, shock nets. It has no rating points and is not a trick.
- **One rating point**: Stopping power, 8% damage; Capture, 8% faster sedation.
- **Wear**: rifles 0.5% per hunt; bait, tranquillisers and nets are consumable.

### D.8 Dance and skate (XD-07; Gates 72 and 73)

**Dance: breaking and street dancing** (XD-07).
- **Ratings**: Power 0.20, Footwork 0.20, Freeze 0.20, Flow 0.20, Stamina 0.10, Style 0.10. Musicality, timing to the beat, is a skill, not a rating.
- **Slots**: shoes (Footwork 100, Power 50), a spin cap or beanie (Power 50, Freeze 40), pads and gloves (Freeze 60, Stamina 100), the outfit (Flow 100, Style 100: freedom of movement and the judges' eye).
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
- **Whose base ratings.** The player pilots a host, so the base ratings are the host's, and the player brings only skill. Every host is base 5 on every rating (Meemaw Ethel's traits are a host's, written by Gate 71 as a trick). A host's grade sets only its slot points. Chrome is not admitted: the host is already the body (ED-118).
- **Slots** (ED-125): the host (Toughness 100, Mobility 60), the operator rig (Aim 100, Firepower 100), Adrenaline Overclocks (Mobility 40), Remote Defib Revives (Revives 100), Chopper or Hound drops (Support 100).
- **The host is F040**, bought at the Flesh Auction for $1M to $15M (GDD section 8: "Whales drop $1M–$15M at the Flesh Auction"). **The operator rig is F050** ($600k, its G3), with its other grades priced in G and passed to Gate 92. The Granny tier's host comes with the $100k buy-in and is G0.
- **Charges.** The three consumables are graded by the charges bought for one match at the cage desk, 1 to 5 charges for G1 to G5, at F051, F052 and F053's prices each. Unspent charges are bought back at half price after the match, so carried charges are a real cost every match, not durable KR.
- **KR is B's d-weighted mean of the per-rating points**, as in every game. The $100K Granny tier (F039) is the stock player, KR 0. A G5 host and G5 operator rig alone are about KR 69 (T4); KR 100 also needs five charges of each consumable, $15.5M carried into the match on top of an $18M host and rig. C.8's line holds as a model result: "the rich don't play better, they buy better".
- **Brackets are seeded by KR**, so the GDD's "zero skill-based matchmaking" stays true: the matchmaking is by kit, which is to say by money. The Velvet Major is the whole championship, and its final is T5.
- **The band holds here too**, so a whale's extra spending is still KR 100 in the final. **The one thing above the band is Gill Bates's admin wallhack** (Section 8): a cheat, not gear. The "auto-aim smart-rifles" his side fields are part of the cheat. Beating it is the biggest win in the game, and Gate 71 writes how.
- **The oddballs** (Meemaw Ethel's butterscotch, the 1776 Flintlock; Section 8) are tricks (C.6). Citizen Strike's brackets are street brackets for this rule, so each competitor may carry one. With buying smarter and stealing a whale's shipment on its way to the Velvet Ranch (MI-060), they are the poor player's way through.
- **One rating point**: Aim, 3% tighter spread; Toughness, 8% more health.

### D.10 Competitions outside C.8's table

Fishing (MI-094, MI-095), the sky playground, the Circus and the mech league are on Gate 5's T12 list but not in C.8's table. Their spec gates use this model as written: 4 to 8 ratings, slots, five brackets (or Gate 2's own-tier rule), the trick rule, and the ranges in G.

---

## E. Wear and repair

**Condition** runs from 100% down. An item gives its full points at 70% or more. From 70% to 30% its points fall in a straight line to half. Below 30% it gives half, and has a 2% chance per event, for each 10% below 30, of failing outright (a snapped deck, a thrown belt, a jammed rifle). C.8: "Keeping your gear sharp is part of the cost."

**Repair** (ED-119):
- **At a store**: 30% of the item's new price, scaled by the condition restored (40% restored costs 12% of new).
- **In your own Medium or Large base bay** (C.3): 15%, parts only, as F043 saves the fitting labour.
- **Each repair takes 1 to 5 points off the item's maximum condition** (the catalogue sets it). Gear retires in the end, and that is the money sink.
- **Consumables** (tyres, ammo, bait, tranquillisers, nets, flights, Overclocks, Defibs, drops) are replaced, never repaired.
- **Exceptions in canon**: the Shoe-Shine Throne restores a pair of fashion sneakers in full for F059's $500, with no loss of maximum (GDD section 7, "dulling buffs"). Competition shoes are repaired at the store like other kit. Resurfacing a bowling ball is its repair.

**Lapsing training** (tuition, conditioning programmes, crew training; ED-121). Its condition falls 5% for each in-game week without a session.
- **A session** is one in-game hour at the dojo, gym or court. It costs 1% of the item's price and restores the condition in full.
- **The payoff**: the slot keeps its points, and a session also counts as play for the base-rating curve (Gate 7).
- One session a week keeps it whole. A player who skips a month is at about 80% condition and still has full points (E's curve); the points start to fall after about six weeks. That is a cost, not a chore loop (P9): nothing is lost for good.

**Found, stolen and junkyard gear** has a hidden condition roll from 30% to 100% (C.9), shown only once it is fitted or tested.

**Gate 4.** Gate 4's net hourly rates already count repairs and consumables inside each activity. At the heaviest end (G5 Death Race armour and ammo, racing tyres) this gate's rates may cost more than those rates assume. Gate 92 checks the hourly wear cost at T5 against A05, A06, A09 and A10 (a KR-100 Citizen Strike player spends at least $7.75M a match on charges; T5's floor needs about $2.7M carried) and tunes one side (ledger).

---

## F. The change to C.8 (proposal for Rachel, ED-113)

**C.8 as written** says gear adds up, and that a stock player loses to a fully kitted champion "even with perfect play". It sets no top to a bracket's band. XQ-02 asked whether one is allowed.

**The proposal** (SB-020, adopted by session 1, with critic B's Maybe noting that it amends C.8): every C.8 game has a band. **Gear above a bracket's band top is ignored** (in the person games) **or refused** (in the bots and the Death Race rig, C.2) **or restricted to the bracket's Speed cap** (in racing, D.1).

**What changes**: a player cannot buy past a bracket. At the top of a ladder every finalist is fully kitted, and skill decides between them (P5).

**What does not change**:
- C.8's gate still holds below the band, in every game, racing included (D.1), and in street brackets with a trick (C.5). A stock player can enter any bracket and pays the penalty (C.3). With perfect play they lose to the champion in 98 games of 100 in the person games, and in all but about 1 in 20,000 best-of-5 finals (H); in the bots, where a stock base below 4 meets the floor of 1, 97 in 100; in the Death Race about 99 in 100; in racing, 99.8 in 100 in every format, 99.7 with a trick (H).
- Gear still gives real stat changes, up to +10 on every rating.
- The best teams still sit at the top of the KR range.
- Citizen Strike's satire holds: the rich still buy their way up the brackets, and Gill Bates's cheat is the one thing above the band.

**If Rachel vetoes it**, the band top stops capping the gear bonus: a game's gear bonus becomes KR ÷ 10 with no cap, and the in-bracket kit gap becomes the whole of the bracket's range above the floor. A build above a bracket's range is still refused entry (C.8: "Brackets have a KR range"), so full kits cannot farm low brackets (C.13). In racing the street refusal and the sanctioned restrictor at each bracket's Speed cap stay, since they come from C.11's "class and Rep are close enough". Gate 2's C2.3 then needs each top bracket defined as a single KR level (the champions'). The rest of this gate stands.

---

## G. Ranges the catalogue gates must stay inside (K3)

| What | Range |
| --- | --- |
| Base ratings | 1 to 10, capped by bracket (C.1). A new player starts each game at 3 to 5; base 8 and up comes only from T4 play in the person games (Gate 7 writes the curve); a racing base comes with the car (D.1). Champions are 8 to 10 |
| Effective ratings | 1 to 20 |
| Visible ratings per game | 4 to 8 (Concrete Jam's hidden Clutch and darts' three are recorded) |
| An item's points | Its slot's points × its grade's share (20%, 40%, 60%, 80% or 100%). No item gives more points than its grade allows |
| Spread | Items of one slot and grade keep the slot's total points. They may move up to half of any one rating's share to another rating the same slot feeds, so two G3 shoes can lean Speed or lean Dunk |
| Price within a grade | Within 25% of its family's ladder price (below; where two grades' bands touch, the edge belongs to the higher grade only, so no two grades share a price, K3), clipped at the Gate 4 row the ladder is anchored to (F006, F041 and F042, F090, J8's $400k floor, F001 to F005, F040, F050, F091, F092). Where the row is a single price, that price is the grade's ceiling. A trick item is priced above every trick-free item of its grade and slot, inside that band (and hosts inside F040); a trick is one of the things a dearer item may buy. Items of one grade, slot and price differ only in spread. A dearer item of the same grade buys durability, provenance or looks, never more points. So no item is strictly better than another at the same price |
| Maximum condition lost per repair | 1 to 5 points; better durability only at a higher price |
| Wear per use | Inside section D's figure for that slot, ±50% |
| S-rank gear (C.15; the hidden floor, Gate 5 T1) | G5 store stock with the hidden floor's own spreads, inside the band |
| Unique kit (champions' kit, MI-075; boss drops, C.14; T17's prototype) | Grade 5 with a spread no store item has; it counts inside the band like anything else. MI-075's champions' kit is weapon skins, and under Gate 25 (5) a skin carries no stats: the stats belong to the gear the skin is on, and the skin is provenance (SB-004) |
| Sponsor parts (T17, ED-111) | G3, bound, never sold; the Works Driver prototype is unique kit (above) |
| Tricks | One per competitor in street brackets; worth at most 2 rating points in d, never removing a loss condition outright; counted as 20 KR toward the band-top check in the band games (free in band room at or below the floor), at 85 Speed per point of its worth on both sides in street racing, and on both halves in the Death Race (C.6); priced on the C.6 family; off in sanctioned brackets (C.6). Each names the one thing it does and its worth. Exception: Citizen Strike's oddballs (C.6) |
| Keys (C.14) | No points; required for one boss |

**Price ladders per slot, G1 to G5** (ED-120). There are two price families, so one item has one price across Gates 4 and 6:
- **Competition kit** is sold at the hobby stores (C.10) and the pro shops: performance shoes, sleeves, balls, barrels, decks, gloves, bait and the rest. Gate 4 had no rows for most of it, so it is set here and passed to Gate 92's spreadsheet.
- **C.6 stat gear** is priced by F001 to F005 at $25k, $100k, $400k, $1.5M and $5M a slot: armour, chrome, weapon mods and the power sneakers (XG-052). In competition, chrome replaces a slot at its grade (ED-124), and power sneakers are tricks (C.6). Grade equals C.6 tier.

| Game and family | G1 | G2 | G3 | G4 | G5 | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Car parts | $200 | $2k | $20k | $100k | $500k | F041, F042 (per part, from a starter's G1 to a hypercar's G5; Gate 63 sets each class's ladder inside F041 and F042, ED-131) |
| Death Race rig | none | none | $400k | $1.5M | $5M | J8 (tier 3 to tier 5, $400k to $5M a part); a rig starts at G3 |
| Concrete Jam competition kit | $1k | $5k | $25k | $100k | $400k | Set here (competition family) |
| Concrete Jam crew training | $50k | $150k | $400k | $1M | $2M | F006 (per member per grade) |
| Bowling | $150 | $1k | $5k | $25k | $100k | Set here |
| Darts | $50 | $300 | $2k | $10k | $40k | Set here |
| Bots | $10k | $40k | $100k | $250k | $600k | Fits F007 to F009 (a full G1 bot $50k; G3 $500k; G5 $3M) |
| Dojo gloves, wraps, programmes | $500 | $2k | $10k | $40k | $150k | Set here (programmes per in-game month) |
| Dojo tuition | $25k | $75k | $200k | $500k | $1M | F090 |
| Safari rifles, scopes and haul rigs | $25k | $100k | $400k | $1.5M | $5M | C.6 tiers; F080 |
| Safari consumables (bait, tranquillisers, nets) | 2% of the same grade's rifle price, per hunt | | | | | Set here |
| Dance and skate competition kit | $100 | $500 | $2k | $10k | $40k | Set here (competition family) |
| Citizen Strike host | $1M | $2.5M | $5M | $9M | $15M | F040 (Flesh Auction hosts, $1M to $15M) |
| Citizen Strike operator rig | $150k | $300k | $600k | $1.2M | $3M | F050 ($600k) is G3; the others are set here, to Gate 92 |
| Citizen Strike consumables | 1 to 5 charges per match, at $250k (Overclock), $850k (Defib) or $2M (drop) each; unspent charges bought back at half | | | | | F051 to F053 |
| Chrome, in any game that admits it | $25k | $100k | $400k | $1.5M | $5M | F001 to F005; F091 (clinics), F092 (back-alley) |

**Why chrome is worth its price.** Chrome costs more than competition kit at the same grade, except on safari, where chrome eyes and the scope share the C.6 tiers. In return it does not wear (it has daily meds and servicing instead, SB-009), it cannot be stolen off you between events, and it can carry its maker's trick.

**Store-new cap**: Gate 4's 70% store-new cap and its resale rules apply to all of these unchanged.

---

## H. Worked example: Concrete Jam at the Gold Cage

Three player crews meet the Real Deals in the T5 final (band 80 to 100, base cap 10). To show the gear alone, every player here has base 7 on every rating, and every rating moves together, so d is the same on each rating. The Real Deals play at skill 3.5. Our player plays perfectly (4), so s = +0.5.

| Player | Kit | KR | Gear bonus | Penalty | Effective | Gap d to the Real Deals (17) | d + s | Our player wins |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **Stock** | Fashion sneakers (G0), no kit | 0 | 0 | −4 (shortfall 80) | 3 | −14 | −13.5 | **1.7%** |
| **Mid** | A G2 and G3 mix averaging KR 50, crew training at G2 (about $240k a player) | 50 | +5 | −1.5 (shortfall 30) | 10.5 | −6.5 | −6 | **14.2%** |
| **Band floor** | G4 in every slot | 80 | +8 | 0 | 15 | −2 | −1.5 | **38.9%** |
| **Fully kitted** | G5 in every slot (about $4.4M a player, crew training included) | 100 | +10 | 0 | 17 | 0 | +0.5 | **53.7%** |

**What skill can close.** With equal kits, perfect play beats the Real Deals a little over half the time; an average player (skill 2) wins 38.9%. At the band floor, perfect play gets within 11 points of even.

**What it cannot close.**
- The stock crew loses 98 games in 100 even with perfect play, and a best-of-5 final in all but about 1 in 20,000. C.8 holds.
- The mid crew loses 6 in 7.

**The same mid crew one ladder down.** In a T3 final (band 40 to 60, base cap 8) against that circuit's champion (KR 60, skill 3): effective 12 against 13, so d = −1. With perfect play, s = +1, and the final is a coin flip (50%). The KR-50 kit is a T3 kit.

**Base ratings.** The Real Deals' own base is 9, not 7. That is 2 more rating points, which the player closes by levelling (Gate 7), not by buying or by skill. With them, the stock row falls to 0.95%.

**The stock crew with a trick** (a street final, a trick worth the full 2 points): d = −12, d + s = −11.5, so it wins 3.1% a game and about 1 in 3,600 best-of-5 finals. The trick helps, and C.8 still holds.

**The same gap in racing.** The strongest stock entry is EUR-25 or EUR-26 (Speed 999 and 992, base 10, Build 0) in a T5 street duel against a Racing King. The king's full build is at least 170 Speed faster (D.1 rule 4), so the Speed gap is −2, and fade from the line adds −20 in every format. With perfect play, nursing included (s = +0.5), the stock car wins 0.16% of races of any length; carrying a 2-point trick against a king who carries none, 0.29%. That is the bounding case: every King carries a trick (D.1), which only lowers the stock car's chance. In the Death Race, a stock entrant against a champion whose car has the same Speed wins about 1.3% (car half −10, rig half −5). C.8 and C.11 hold in racing as near-certainties, whatever the format. The roster's raw power does not decide it: EUR-26's 1,914 hp stock is more than two kings' 1,400 and 1,500, and it still cooks.

**The same table in Citizen Strike.** The $100K Granny player against a fully kitted whale in the Velvet Major's final is the stock row on stats, in C.8's words: 1.7% a game with perfect play (the Granny draft's free kit is its one trick, C.6, which comes on top: at least 3.1%, more in a match where the Flintlock lands, Gate 71), and about 1 in 20,000 over a best-of-5. That is C.8's "a $15M whale rig beats a $100K granny rig on stats every time", true in all but a freak match. The poor player's way out is not this table. It is buying smarter (a $1M G1 host, a $300k G2 operator rig and one charge of each consumable, $3.1M carried, is about KR 28, a T2 kit), stealing a whale's shipment, or carrying an oddball, the one trick C.8 lets break the 2-point bound.

**Money and time (Gate 4).** A fully kitted crew of three costs about $13M in Concrete Jam gear before repairs: six competition slots at $400k and G5 crew training at $2M, for each of three players. That is about 26 hours of the sanctioned tour's Stage 2 rate (A07, $500k an hour), or under 7 hours at Stage 3. So the T5 final is a Stage 3 goal, in line with Gate 5's T12 row (a champion is 12 to 25 hours of one game). The T5 buy-in (F063) is $100k to $900k on top.

---

## I. Links to other gates

| Gate | What it takes from here |
| --- | --- |
| 2 | Field 15's in-bracket kit gap is 2 rating points (+14.6 points of win chance). Field 10's skills sum to 4 rating points at perfect play, compared before conversion (C.4) |
| 4 | Prices agree (G). The competition-kit ladders and the T5 wear check go to Gate 92 (E, ED-120) |
| 5 | T12's ladders take C.1's five brackets. T17's sponsor parts are G3, bound; the Works Driver prototype is unique kit (G). T5's Friend of the House stock and T1's hidden floor sell gear rated here |
| 7 | The player's base ratings and level curve per game, inside G's range; the injury term (A) |
| 10 | The item schema carries family, grade, slot, points per rating, condition, maximum condition, wear rate and trick |
| 12 | Phase 1's integration checks this gate against Gates 4, 5 and 7 |
| 13 to 28 | Weapons on safari, in the Death Race and in Citizen Strike use these slots and grades; a skin carries no stats (G) |
| 29 to 34 | Chrome replaces a slot at its C.6 tier, and its effects are tricks (C.6, ED-124). Gate 34's acceptance (2), "No combination breaks Gate 6's ranges", tests against the band, the one-trick rule and the slot rule. Drugs (32) and moveset costumes (33) are tricks |
| 47 to 52 | Boss stat blocks as bracket champions; keys outside KR (D.7) |
| 55 to 75 | Each game's spec fills its own section D row in full, and says which of its brackets are street |
| 63 | Speed, Max Tuned Speed per car, part effects, the restrictor and part prices by class, bound by ED-131's five rules (D.1); off-street chassis on the street Speed scale with Gate 66 |
| 64 | Tuning ranges, inside ED-131's rules |
| 59, 61, 62 | Racing's duel, rivals and formats: the fade penalty is from the line in every format; the Kings and the Night Stalker carry one trick each; every street rival's refusal reads street Speed (Speed plus 85 per point of each side's trick worth), so the in-class gap is at most 2 points whatever the tricks are worth; each racing trick states its worth; the Kings' and the Stalker's full builds measure 1,169 to 1,680 Speed (D.1, ED-131) |
| 80 | The power sneakers' tricks (XG-052) |
| 92 | The competition-kit ladders, chrome's two price sources, and T5 wear against Gate 4's rates |

**Gate 1's open items.** XG-080 (Kit Rating math per game) is met here, and XG-119's gear gate is in C.1. XQ-02 is answered by ED-113, as a proposal Rachel can veto.

---

## J. Self-check record (program section 3, step 2)

**Acceptance.**
1. Every C.8 game has its stat list and KR formula (D.1 to D.9), with crew training and Citizen Strike's slots now in. Darts' three ratings are a recorded exception.
2. Section H shows the worked example, with the racing and Citizen Strike cases.
3. The band is the one change to C.8, marked in F and logged as ED-113. Racing now keeps C.8 and C.11 as written (D.1).
4. Section G gives the ranges, the trick rule and the price families.

**Ideas carried.** SB-020 is carried: the eight ratings, the hidden Clutch, the slots and the band. Critic B's Maybe (the band amends C.8) is section F. Critic C's "Lob City" Fix is already in Appendix D v1. No adopted map idea lands in Gate 6 (Gate 1 section E, Gate 2's session 6 addendum). MI-075's critic A Fix is carried in A.

**Decisions.**
- ED-113 to ED-115 and ED-118 to ED-121 are from version 1; ED-118 and ED-120 are revised.
- ED-116 and ED-117 are superseded by ED-122 (racing) and ED-125 (Citizen Strike).
- ED-123 (tricks), ED-124 (chrome replaces a slot), ED-126 (crew training) and ED-127 (base caps by bracket) are new in version 2.
- Version 3: ED-125 revised (hosts on F040); ED-128 (a trick's worth and cost); ED-129 (the weighted KR); ED-130 (charges bought per match). ED-114 and ED-115's text is brought up to date.

**Sources (R-9).** Appendix C v2.12, GDD v2.12 and Appendix D v1 are current. The roster's in-place renames change no PI or price.

**Left to the ledger.** DOC-04 section 19.4 row numbers and eras for the GDD items used (all Era 2, D-67): XF-414.

### Fixes in version 7

| Attempt 6 finding | Fix |
| --- | --- |
| R-1: a flat 170 for any trick opens the street gap to 4 − w | Street Speed counts each side's trick at 85 Speed per point of its stated worth; worked line in D.1; C.6, G, I, ED-122 and ED-128 agree |
| R-2: a Death Race trick counted on one half nets +1 | A trick counts on both halves (85w Speed and 10w KR); D.2 shows the arithmetic; C.6, G and ED-128 agree |
| M-1 | SB-020's chemistry and rivalry are skill-layer effects inside the 4-point sum (B; Gate 57) |
| M-2 | Rule 4's window 1,169 to 1,680; the Beak check for Gate 63 (D.1, ED-131) |
| M-3 | The Granny's 3.1% is a floor (H) |
| M-4 | ED-124's text |
| M-5 | Touching price edges belong to the higher grade (G) |
| M-6 | Boat and air circuits on their own Speed scale (D.1) |
| M-7 | O-1 no longer listed as ledger |
| O-1, O-4 | Taken (C.6's one line; D.1's worked line) |
| O-2, O-3, O-5 | Ledger |

### Fixes in version 6

| Attempt 5 finding | Fix |
| --- | --- |
| R-1: the street trick is not counted in the 170-Speed refusal, so the gap is 4 | Street Speed (Speed plus 170 for a trick carried, both sides) is what the refusal reads; B, C.6, D.1, I and ED-122, ED-128 agree (O-1's fix) |
| M-1 | B: a trick counts toward the band-top check only |
| M-2 | D.2: the Death Race runs D.1's classes, fade reads the car's own Build, each half is checked on its own: gap 2 |
| M-3 | ED-058's "BOOST GREED DETECTED" |
| M-6 | $2.7M |
| O-2, O-3 | Taken (D.1, H) |
| M-4, M-5, M-7, M-8 | Ledger (M-4 for Gates 62, 66, 71, 92; M-5 for Gate 55; M-7 with XF-449 for Gate 58; M-8 for Gate 70) |

### Fixes in version 5

| Attempt 4 finding | Fix |
| --- | --- |
| R-1: racing's result depends on length, nursing and the trick | Fade is five times C.3's figure from the line in every format, including SB-025's, Crew Battle legs, Gauntlet duels and the Death Race's car half; nursing is inside the 4-point skill sum; the Kings and the Night Stalker carry one trick; H and F restated (0.16%, 0.29% with a trick, Death Race about 1.3%); rule 5 covers every format (D.1, D.2, H, F, ED-122) |
| R-2: Troop 66 "kit or skin" | Skins only; the van is won by pink slip under ED-011 (A) |
| M-1 | Build's weights stated (D.1) |
| M-2 | D.2's d written out |
| M-3 (part) | Off-street chassis measured by Gates 63 and 66 on the street scale (D.1) |
| M-4 | The car-part ladder runs starter to hypercar (G) |
| M-5 | B, G and ED-129 wording fit racing |
| M-6 | E's charge figures |
| M-7 | The Night Stalker in rule 4; his edges are his one trick (D.1) |
| M-9 | JDM-14 marked as a reading; drag figure superseded by the new H |
| M-10 | Section I rows for Gates 59, 61, 62, 63 and 64 |
| M-11 | The veto fallback keeps racing's refusal and restrictor (F) |
| M-8, O-1 to O-3 | Ledger |

### Fixes in version 4

| Attempt 3 finding | Fix |
| --- | --- |
| R-1: a racing rating point cannot be built | One unit: 85 Speed of measured performance for base and gear; each car's gear runs to its roster Max Tuned ceiling; the flat 5% is struck; restrictor, stickers and swaps are measurements; the physics is deferred to Gates 63 and 64 under five binding rules (D.1, ED-122, ED-131); the 108 rows ship as `gate-06_racing_table.md` |
| R-2: the Racing Kings at T4 | The kings at T5, Build 100, with the Night Stalker as T5's secret boss; Tier 1 over T1 and T2, Tier 2 over T3 and T4 (D.1) |
| M-1 | Trick items are priced above every trick-free item of their grade and slot, inside the band (G) |
| M-2 | A10 is in Gate 92's wear check (E) |
| M-3 | The Throne is for fashion sneakers only (D.3) |
| M-4 | Chrome heart and lungs; the arm pair costs two slots; the safari exception (D.6, G) |
| M-5 | Single-price rows are the grade's ceiling; F050 added (G) |
| M-7 | F's figure is given per game family |
| M-8 | The Granny row is "on stats", with the trick on top; the mid kit is about $240k (H) |
| M-9 | "Weighted mean" in D.3 and D.9; D.1 is rebuilt |
| M-11 | Fade is the penalty in every racing format (D.1) |
| M-14 | S-rank gear is G5 hidden-floor stock inside the band (G) |
| M-15 | Tier IV checks the hunter's KR (D.7) |
| M-6, M-10, M-12, M-13, O-1 to O-3 | Ledger (XF-443, XF-447, XF-449, XF-450, XF-453) |

### Fixes in version 3

| Attempt 2 finding | Fix |
| --- | --- |
| R-1: the host ladder against F040 | Hosts are F040, $1M to $15M by grade; F050 is the operator rig, G3, with its other grades to Gate 92; the Granny's host is G0 in the buy-in; D.9, G and H restated (G5 host and rig KR 69; KR 100 with charges) (ED-125) |
| R-2: a trick's worth and cost | A trick is worth at most 2 rating points, never removes a loss condition, counts as 20 KR toward the band-top check (never toward the floor), and is priced on the C.6 family; field 15 counts it inside the band; C.5 and H show the stock entrant with a trick (3.1%); the oddballs are the named exception (C.6, ED-128) |
| R-3: the machine games' gap | Every game's KR is weighted by its d weights; machine games refuse a build whose weighted KR is above the band top, so the weighted bonus never passes top ÷ 10 (B, C.2, ED-129) |
| M-1 | Chrome is not admitted in Citizen Strike (the host is the body); the dojo's chrome is a torso and a pair of arms (D.6, ED-118) |
| M-3 | Price bands clipped at their Gate 4 rows (G) |
| M-4 | Stickers count inside the engine part's share (D.1) |
| M-5 | The base cap is a fitted restrictor; C.11's check is the KR bracket; the PI-999 readout (D.1) |
| M-7 | The Granny draft's kit is one trick (C.6) |
| M-8 | The Throne takes fashion sneakers only (E) |
| M-9 | The fallback keeps the refusal above a range (F) |
| M-10 | Wording fixed (C.4, E, D.7, B's 99-OVR) |
| M-11 (part) | Ammo racks and the rig's base (D.2); the rest to the spec gates |
| M-12 | Charges are bought per match and bought back at half (D.9, ED-130) |
| M-15 | ED-114 and ED-115 updated; the Era sentence (header) |
| M-2, M-6, M-11 (rest), M-13, M-14, O-1 to O-5 | Ledger (XF-422 to XF-437) for Gates 55, 63, 67, 69 to 73, 80 and the roadmap |

### Fixes in version 2

| Attempt 1 finding | Fix |
| --- | --- |
| R-1: stock cars reach the band in racing; 10 PI per point is wrong | Racing KR is the build's (parts); base comes from stock PI; brackets are C.11's tiers on the build; a stock hypercar pays the full penalty (D.1, ED-122). PI is a readout: one rating point moves PI by a tenth of the car's headroom to 999. Racing no longer changes C.8 or C.11 |
| R-2: non-point effects escape the band; the chrome slot is undefined | The trick rule (C.6, ED-123): off in sanctioned brackets; one per competitor in street brackets, at 20 KR of band room. Chrome replaces a named slot in every game that admits it, at its C.6 tier price (ED-124). Section I corrected |
| R-3: prices contradict Gate 4 | Two families: competition kit (set here) and C.6 stat gear on F001 to F005. The war-rig ladder starts at G3 ($400k, J8). Fashion sneakers (F067, F125 to F128) are G0 in competition; power sneakers are tricks (ED-120) |
| R-4a: crew training | A Concrete Jam slot on F006's ladder that lapses like tuition (D.3, ED-126) |
| R-4b: Citizen Strike's money into ratings | Graded slots: the rig (host and operator rig, F040, F050) and consumables graded by charges (F051 to F053) (D.9, ED-125) |
| M-1 | H's mid row is a half G2, half G3 kit at KR 50 |
| M-2 | The residual chances are stated (C.5, F, H) |
| M-3 | The skill sum is fixed at 4; AI skill is on the same scale; Frame-Perfect bosses are 4 (C.4) |
| M-4 | Wear is counted once, inside the gear bonus (A) |
| M-5 | Darts' three ratings are a recorded exception (D.4) |
| M-6 | The spread rule is redefined (G) |
| M-7 | Labels fixed: the D.6 and D.7 cross-references; Gates 66, 69 and 92; Gate 34's acceptance; T12's tiers; the street's sludge (not the Crease Police); grails F067; the Slurry; PI ranges; the Velvet Major; F128 |
| M-8 | XG-119's gear gate (C.1) |
| M-9 | This record |
| M-11 | Flagged to Gate 92 (E) |
| M-12 | The session is defined (E) |
| M-13 | The Nerve seat is a Chassis part; the charm and the factory set are tricks (D.1) |
| M-14 | ED-011 and MI-075's Fix (A) |
| M-15 | The haul rig is on the safari ladder; consumables are 2% of the same grade's rifle price (G) |
| M-16 | Skins carry no stats (G) |
| O-1 to O-6, O-8 to O-10, O-12 | Taken (C.4, C.1, A, D.9, D.8, B, A, A, D.9, C.3) |
| M-10, O-7, O-11 | Ledger (XF-414, XF-421); O-11 at the roadmap's next version |
