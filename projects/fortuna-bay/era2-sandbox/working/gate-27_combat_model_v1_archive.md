# Gate 27: The combat model *(spec)* (version 1)

> **Status (version 1, 10 Dec 2026, author agent).** Written on branch `era2-program` for its first critic pass. Paths are repo paths (`../PATHS_IN_THIS_REPO.md`). Needs (roadmap entry 27): Gates 6, 7, 13 to 26. Gates 6, 7 and 13 to 26 have passed (Gate 25 at version 3, ED-536, after this version was written; its ED-506 and ED-507, which this gate cites, stand unchanged at version 3); nothing here edits them. Gate 29 is parked (ED-286) and Gates 30, 31, 33 and 34 are not written, so section F writes only the interface chrome plugs into. Gate 32 has passed.

> **Placeholders (program R-10).** Every harm value, multiplier, time, window, distance, threshold, price and chance in this gate is a tuning placeholder, marked once here. Each number is stated once, in one section, and every other section that uses it points there. Gate 28 (balance sheet) and Gate 92 (economy audit) retune them.

**What this gate is.** A spec of the game's open-world combat as a game system: how a shot or a blow becomes harm, how armour and cover read it, how handling turns a weapon's card into timings the player feels, the melee grammar (adopted SB-008), suppression and the break point, and how gear, chrome, consumables and the player's own skill combine. It turns the working keys that Gates 13 to 26 wrote into rules. It is a design document for a fictional game's mechanics: it holds no real-world weapon handling, ballistics, construction or acquisition detail, and every number is a game value.

**Owns.**
- The **hit pipeline** and the **order of operations** for every number on a weapon's card (A1; ED-520).
- The **harm table** by hit class and hit zone, range fall-off, and the reading of every `more=PENDING:G27` token (A2; ED-521).
- The **damage classes'** rules, immunities, effect durations against each kind of body, and the R-8 rule for every hit, blast, cloud and beam (A3; ED-522).
- **Penetration, cover and armour**, including Gate 10's `armour_value` (A4; ED-523).
- **Gun handling**: recoil, sway, settle, ready, reload, fire modes, failures, heat, the car-seat and doorway rule (B; ED-524, ED-529).
- The **melee grammar** (SB-008): four inputs, timings, reach in metres, stance, parry, posture, finishers, and Gate 13's melee card keys (C; ED-525).
- **Suppression, pressure and the break point**, henchman Aim and Health as numbers (Gate 7 C2; GP-09), the **Crew Locker** (SB-072) and the **standoff** Gate 25 asked for (D; ED-526, ED-527, ED-530).
- How **parts, loads, Leans, wear and harsh places** move the model's numbers and how they stack, with Gate 26 a2 M-8's noise stack and Gate 24 a2 M-4's harsh-place rule (E; ED-528).
- The **interface** that chrome, consumables and injuries plug into (F; ED-531).

**Does not own.** Any weapon, part, load or skin row, or any fixed fact on them (Gates 13 to 26; ED-316, ED-336, ED-368, ED-460): no row moves here, and every key is read as written. Competition ratings and brackets (Gate 6). The player's health, injuries, death and carrying (Gate 7 B2 to B4, D1: this gate turns them into combat numbers and changes none). Chrome parts, installs and stacking caps (Gates 29 to 31 and 34). Juice and the belt (Gate 32). Heat, police, Crime Level and forensics (Gate 45). Bosses' stat sheets and key kits (Gates 47 to 49). War rigs and mounts on vehicles (Gate 66). Styles, masters and the duelling society (Gate 70). Armour-weave rows (Gate 79). The base rooms (Gate 89). Prices of new sinks (Gate 92).

**Read for this gate.** Gate 2 (A, B, C, D field 17); Gate 4 (F006, F049, F112); Gate 5 (D, G); Gate 6 (A, B, C.1 to C.6, D.6, D.7, E, G); Gate 7 (B1 to B4, C2, C5, C6, D1); Gate 8 (A2, A4); Gate 9 (C3, D4); Gate 10 (B3's `combat_stats`; UNI's `armour_value`); Gate 11 (A7, B2); Gate 12 (C, G: GP-01, GP-09, GP-13); the cross-system table (XL-020, XL-080); Gates 13 to 22 in full for every key and every "Gate 27" line; Gate 23 (D7); Gate 24 (A1, A2, ED-458, ED-460, ED-465, ED-495, ED-496, ED-500); Gate 25 (ED-506, ED-507); Gate 26 (A1 to A6, A13, ED-477, ED-490, ED-491); Gate 29 (ED-245; parked); Gate 32 (C1, C3, C4); the sandbox idea ledger (SB-008, SB-063, SB-072, SB-074 and their critics); `ideas_session2.md` (SB-072, SB-074 full text); Appendix D (SB-008 full text); the map idea ledger (MI-041); the critics' findings of Gates 24, 25 and 26 (a1) and of Gates 24 and 26 (a2).

---

## A. Harm: the hit pipeline

### A1. The pipeline and the order of operations (ED-520)

**One hit resolves in this order.** Nothing is rolled that the player could have aimed: a shot goes where the muzzle points, plus the sway and spread of B, and lands on whatever body part or cover is first on its line.
1. **Line.** The projectile, cone, beam, blast or blade travels; the first thing on its line is hit. A cover object first on the line is read by A4.
2. **Zone.** On a body: head, torso, arm or leg (A2).
3. **Cover.** If the line passed through cover, A4's penetration rule sets what is left.
4. **Range.** A2's fall-off.
5. **Armour.** If the zone is armoured, A4's armour rule splits the harm between the armour's pool and Health.
6. **Resist.** Person modifiers (F) reduce what reaches Health.
7. **Effects.** The damage class's effect (A3), flinch and stagger (B5), limb harm and injuries (F3), suppression on everyone the line passed (D1).

**Every number on a weapon's card passes through seven stages, in this order** (the "card stack"):

| Stage | What it holds | Source |
| --- | --- | --- |
| 1. Row | The row's keys and its family's fixed facts | Gates 13 to 22 (never moved) |
| 2. Codex | SB-001's +5%: reload time −5% or recoil settle time −5%, one chosen per completed family page at the Codex wall | SB-001; Gate 89 holds the wall |
| 3. Build | Gate 24's six steps (summed over parts, clamped at ±3 per stat) and A2's function keys | Gate 24 A1, A2 |
| 4. Load | Gate 26's load card, then its Lean | Gate 26 A1, A5 |
| 5. Condition | Failure chance only (E3); in the open world condition never scales harm or handling | Gate 6 E; E3 |
| 6. Person | Injuries, Juice, the Crash, the Shakes, chrome | Gate 7 B3; Gate 32 C1, C3; F |
| 7. Situation | Stance, movement, brace, cover, weather, suppression, irritants | B, D, E |

**Stacking rule.** Inside one stage, flat seconds add first, then percentages add, then the summed percentage is applied once. Across stages, results multiply in stage order. **Step clamp across stages 3 and 4:** a stat's steps from parts are clamped at ±3 (Gate 24 A1); the load's and the Lean's steps then add to that clamped total, and the sum is clamped at ±3 again. A step acts only on the number its own gate names: Gate 24's Balance step moves the recoil climb and the aimed sway; Gate 26's Hot cost ("recoil recovery 8% slower", one Balance step) moves the settle time only, so it never meets the parts' Balance steps.

**Floors that no stack passes.** Reload never below 50% of the row's `reload_s`; ready never below 0.15 s; settle never below 0.10 s; aimed sway never below 50% or above 250% of the family base (B2); `clear_s` never below 0.5 s (Gate 24 ED-494); resist never above 50% (F1); alert radius never below 0 m.

**Worked example (the card stack).** The polymer striker service pistol WPN.HGN.0057 (`reload_s=1.6; ready_s=0.5; range_m=30; noise=Loud; hit_class=Medium; shots=17`). The player has completed the handgun pages and chose settle. Parts: target grip with palm shelf ATT.GRP.0702 (`bal=+2; ready_d=+0.05`), compensator ATT.MUZ.0121 (`bal=+1; nse=-1`), light match trigger ATT.TRG.0801 (`bal=+1; rel=-1; first_d=-0.05`). Load: a Hot recipe of service ball AMO.HGN.0011. Juice Surge on, cracked ribs untreated.
- Stage 2: settle 0.25 s (Gate 15 B, semi-automatic pistols) −5% = 0.24 s.
- Stage 3: Balance +4, clamped +3: recoil kick and aimed sway −24%. Ready 0.50 + 0.05 = 0.55 s. Noise −1 step: alert radius +15%. Reliability −1: failure chance +25%.
- Stage 4: Hot: `hit_step +1` against unarmoured targets (Medium harm becomes Heavy harm, A2); recovery 8% slower: settle 0.24 s × 1.08 ≈ 0.26 s, while the climb keeps the build's −24%. Weapon wear ×1.5 (E4).
- Stage 6: cracked ribs sway +30% (Gate 7 B3). Juice resist +25% on harm received (Gate 32 C1).
- Stage 7: crouched sway ×0.8 (B2).
- Aimed sway: base 0.35° × (1 − 0.24) × 1.30 × 0.8 = 0.28°.

### A2. Harm by hit class and zone (ED-521)

**Harm (H) for one hit at full effect**, by the row's `hit_class` (Gates 14 to 22; ED-340 orders them):

| Hit class | H | Torso hits to drop 100 Health (the player, a grunt) | Torso hits to drop 150 (a soldier) | Head hits to drop 150 |
| --- | --- | --- | --- | --- |
| Light | 24 | 5 | 7 | 3 |
| Medium | 34 | 3 | 5 | 2 |
| Heavy | 46 | 3 | 4 | 2 |
| Massive | 100 | 1 | 2 | 1 |

**Zone multipliers.** Head ×3.0, torso ×1.0, arm ×0.6, leg ×0.7. Hit zones are the body's own shapes; nothing is shown on screen when a zone is hit beyond the body's reaction (B5).

**`hit_step`** (Gate 26 A1): against a target wearing no armour piece, or a monster's soft side, the hit uses the next class's H (Massive stays 100). The row's hit class, its penetration and its recoil stay the row's.

**Range fall-off.** Full H up to the row's `range_m` (after any `range_pct`, which moves it inside its range class, Gate 24 A2, Gate 26 A1). From `range_m` to twice `range_m`, H falls in a straight line to 50%. Beyond twice `range_m`, 50%. A thrown or lobbed item uses its throw range the same way.

**Shot (a cone).** A shotgun or any row with `cone_pct` or the Shot class: H × the share of the cone's pellets that strike the body. Inside the row's `range_m` the family's baseline cone (Gate 17 B) fits inside an adult's torso, so the share is 1.0; the share falls as the cone widens past it. `cone_pct` scales the cone's width; `cone_pct=-100` (a slug) makes a single projectile with the cone's H. Breaking both barrels together (Gate 17 B, BK) is one hit one class higher, as Gate 17 writes.

**Blast and Fragment (a whole-body hit).** No zone. Harm = 2.5 × H(hit class) at the centre. Blast: full to 25% of `blast_m`, falling in a straight line to 10% at `blast_m`. Fragment: full to 50% of `blast_m`, falling to 20% at the edge. A3 and A4 say what armour and cover do.

**Melee.** C4 gives H for a light and a heavy from the melee card; zones come from the striker's stance line (C3).

**Health.** The player 100 (Gate 7 B2). Henchmen and NPC adults by tier: grunt 100, soldier 150, specialist 200, veteran 250 (Gate 7 C2). Bosses and monsters: their sheets (Gates 47 to 49).

**`more=PENDING:G27`.** Every row of Gates 13 to 22 and every AMO row of Gate 26 carries `more=PENDING:G27`. It is read here, for every row, as **"harm from Gate 27's tables: H by `hit_class` (A2), the damage class's rule (A3), penetration by round class (A4)"**. No row needs a value of its own. The token itself stays on the rows until Gate 28's balance sheet rewrites it (`more=G27`) at logging; nothing here edits a row (L).

**Down and death.** At 0 Health an adult is down. The player: Gate 7 B2 (downed 30 s; lifted at 20 Health with a fresh injury). An NPC adult hit by a `lethal=Yes` weapon (or any row with no `lethal` key) dies 10 s after going down unless a squad-mate lifts them in that time (2 s held). A `lethal=No` hit (Gate 19 ED-385) knocks the adult out for 30 s; they never die of it, never bleed, and wake unhurt (Gate 45 reads knock-outs for arrests).

### A3. Damage classes, effects and bodies (ED-522)

Every `damage_class` in use (21, by script over Gates 18 to 22: ED-359's eleven, ED-385's two, ED-399's four, ED-409's four) gets one rule. A row with no `damage_class` (Gates 13 to 17, most of 19) reads by its family: guns and bows are **Pierce**, shotguns firing shot are **Shot**, melee reads its action (C4).

| Class | Rule in the model |
| --- | --- |
| Pierce | A single projectile. A2 and A4 as written |
| Penetrator | Pierce with penetration +1 (A4) |
| Shot | A2's cone rule. Penetration 0 per pellet; a slug (`cone_pct=-100`) takes the row's round class |
| Blast | A2's whole-body rule. Cover of class Hard or Heavy between the centre and the body blocks it; Soft cover halves it. Armour's pool takes half; Health takes the rest whatever the class |
| Fragment | A2's whole-body rule. Any cover blocks it. Penetration 0 against armour |
| Fire | A direct hit's H, then **burning**: 8 harm a second for the row's `fire_s` (4 s if it has none). Rolling (Dodge twice within 1.0 s) or water ends it. Armour does nothing. The player's Burns injury is Gate 7 B3's |
| Cold | Held in the beam or stream for 1.0 s in total, an adult freezes for `freeze_s` (5 s if none); frozen, it takes double harm from crush hits and Heavy or Massive hits. On monsters and world bosses Cold only slows them 50% for the same time (ED-409) |
| Line | The hit holds the target on the line at up to the row's line length; Reload reels in at `reel_m` per press (Gate 22) or the family's own rate (Gate 18 B, HG) |
| Smoke | No harm. A cloud for `cloud_s` (20 s if none) that blocks every NPC's line of sight; NPCs fire into it (D1's blind fire). The player sees silhouettes inside 3 m |
| Stun | No harm. The adult drops their weapon and is down for `stun_s` |
| Irritant | No harm. For `irritant_s`: aimed sway +100% (stage 7), the screen or the NPC's sight blurs; a spray drifts with the wind (Gate 19 B) |
| Impact | A blunt hit at the row's H; at 0 Health the row's `lethal` decides (A2) |
| Net | No harm. The target cannot move or attack for `hold_s`; a held player shortens it 50% by pressing Guard and Dodge in turn |
| Dazzle | No harm. For `blind_s` an NPC fires at the last place they saw you, at Aim −5 (D2); the player's screen whites out |
| Sonic | No harm. A stun cone for `stun_s`; windscreens in the cone crack (C1 glass becomes open) |
| Heat | No harm. The adult runs from the source for `flee_s` |
| Beam | A held beam: H × 2 per second of continuous hold on the body, until `heat_s` (B6) |
| Shrink, Blank, Gravity, Riot | No harm. Their row keys set the effect and its time (`shrink_s`; `blank_s`, `forget_s`; `field_m`, `float_s`; `riot_n`, `riot_s`, `hold_s`), as Gate 21 B writes them |

**Effect times against each kind of body** (Gates 19, 20, 21 and 22 asked "how long against a particular body"). The row's time is for an adult, armoured or not. Then:
- **Plated armour** (A4, class 3) halves `stun_s` and `sedate_s` from a probe or dart (the point must reach skin).
- **Monsters and world bosses:** Stun, Sonic, Dazzle, Heat, Irritant, Shrink, Blank, Gravity and Riot do nothing (ED-385, ED-399, ED-409); Cold, Net, Line and Gate 22's `pin_s`, `rewind_s` and `turn_s` last a quarter of the row's time. A boss sheet may name a weakness that changes this (Gates 48, 49).
- **Vehicles:** only Shrink, Gravity and Sonic's glass rule act on the vehicle; Dazzle acts on its driver; harm acts on the vehicle's own model (Gate 63; Gate 66 for rigs).
- **Juice and the Copper Tweakers** (ED-385): no Stun, and **no Sonic stun either**: Sonic is read as a stun, so the immunity covers it (Gate 20's question in ED-399, answered). Irritant and Dazzle still act.
- **Repeat.** The same effect on the same body within 10 s of its end lasts half as long (no lock-down chains).

**R-8 (Gate 18's and Gate 19's asks; Gate 20 ED-402).** A minor or a Troop 66 scout is never harmed or given an effect by anything in this model:
- **Aim.** If the first body on the aim line, within the row's range, is a minor or a scout, the press fires nothing and the character lowers the weapon. A melee swing passes through them without contact.
- **Areas.** A blast, cone, cloud, beam, fire or field that reaches a minor or a scout does nothing to them; a scout in it is knocked down and gets up unhurt (ED-402's reading), and fire never spreads to where they stand.
- **No count.** Nothing here scores, shows or counts a hit on them (Gate 6 A, ED-011; Gate 25 ED-507 counts only adult hostile NPCs and bosses).

### A4. Penetration, cover and armour (ED-523)

**Penetration (pen)** is read from the round, never bought: a load's `pen` (Gate 26 A1) and the Penetrator class move it.

| pen | Round class (Gate 26 calibre classes; the family's ammunition line in Gates 14 to 22) | Melee action (C4) |
| --- | --- | --- |
| 0 | Light and small-bore handgun; black-powder ball; shot pellets; arrows, bolts, darts, sling stones, thrown weapons | Cut, wrap, guard |
| 1 | Service, heavy and big-bore handgun; intermediate and rimmed rifle; slug | Thrust, hack |
| 2 | Full-power and big-bore rifle, and full-power belts; rifle-class handgun; elephant rounds | Crush |
| 3 | Anti-materiel; heavy machine-gun belts; autocannon | — |

**Cover classes.** Every cover object in the world is one of three, read by its look and sound (a hollow knock, a dull thud, a ring), never by a label:
- **Soft (1):** wood, plaster, a car door or body panel, a hedge, thin sheet metal, glass.
- **Hard (2):** brick, block, a concrete wall, a car's engine block or wheel hub, a tree trunk, sandbags, light vehicle armour.
- **Heavy (3):** reinforced concrete, an armoured car's body and glass, a vault door, rock.

**A shot through cover.** If pen is greater than the cover's class, it passes: H × 0.5 when pen is one above, × 0.75 when two above, × 1.0 when three or more above. Otherwise it stops. So a service pistol (pen 1) is stopped by a car door; a full-power rifle (pen 2) passes a car door at half harm and stops at an engine block (Gate 16 B: "full-power rounds carry through light cover"); a heavy machine gun's belt (pen 3) passes light vehicle armour (Gate 17 B, HM). An armour-piercing load (`pen +1`) puts a service pistol through a car door; a hollow-point (`pen −1`) stops at a plaster wall. A load with `overpen=No` (Gate 26) never passes a body or cover. **Soft cover wears through:** 300 harm stopped at one spot (a 1 m patch) opens it. **A monster's hide** is read as cover of the class its boss sheet gives (Gate 26 A1's "Gate 27 reads hide as cover"; Gates 48, 49).

**Armour.** A worn armour piece has an **armour class** (1 Soft, 2 Hard, 3 Plated) and a **pool** of armour points that sits in front of Health on the zones it covers (Gate 7 B2: "armour and chrome add to it"). Gate 10's `armour_value` (UNI ext; Gate 79's armour-weave rows, F112) is read as **class/pool**:

| C.6 tier of the piece (F112: $25k to $400k, tiers 1 to 3) | `armour_value` | Covers |
| --- | --- | --- |
| Tier 1 | 1/50 | Torso |
| Tier 2 | 2/100 | Torso |
| Tier 3 | 3/150 | Torso |

A piece above tier 3, a helmet, or armour on arms and legs is chrome's or a later gate's, through F's interface. **A hit on an armoured zone, while the pool is above 0:**
- pen above the class: Health takes the full harm; the pool loses half of it;
- pen equal to the class: Health takes half; the pool loses half;
- pen below the class: Health takes a fifth; the pool loses the full harm.

At pool 0 the piece's class is 0 until it is repaired (Gate 6 E: at a store or a base bay). Pool points are the piece's condition: a full pool is 100% condition. Flechette darts (Gate 20 FL: "go through soft armour") read class 1 as class 0.

**Body armour and the Phase 2 claims.** Gate 20 FL, Gate 17 HM and Gate 16 BR each claimed a cover or armour win "under Gate 27's rule"; each holds above, and no other row gains one.

---

## B. Gun handling (ED-524)

### B1. The keys, read

Every key a ranged row carries is read here; section G's Criterion (5) table reads each family through them.

| Key | Meaning in the model |
| --- | --- |
| `reload_s` | Time of the reload input, in the family's own form (Gate 15 B: a held input that keeps what is loaded if released early; Gate 14 B: timed beats, a missed beat +3 s). Stage 2 and 3 move it |
| `ready_s` | Draw to aimed: from the press of Aim with the weapon drawn (or from the draw) until the aimed spread holds. A shot fired before it ends uses hip spread (B2) |
| `range_m` | Effective range: full harm (A2) and the aimed group inside an adult torso |
| `noise` | The alert radius class (E2): Silent 0 m, Low 20 m, Loud 120 m, Very loud 300 m (Gate 24 A1's radii, read by Gate 45) |
| `hit_class` | H (A2), the recoil kick (B3), the flinch it causes (B5) and the near-miss pressure (D1) |
| `shots` | Rounds loaded; one press uses one (B4 for bursts and autos) |
| `modes` | B4 |
| `misfire_pct` | Per shot, the round fails to fire; Reload clears it in 1.5 s (Gate 19, Gate 22) |
| `fail`, `fail_pct`, `clear_s` | Per fight, the weapon stops once (E3); hold Reload for `clear_s` |
| `heat_s`, `cool_s` | B6 |
| `charge_s`, `per_press`, `paint_s`, `arm_m`, `blind_s`, `flee_s` | Gate 20 B's controls, read as written: hold Fire for `charge_s` and release (released early, the shot fires at 50% H); `per_press` rounds leave on one press; hold aim `paint_s` to paint; inside `arm_m` the round hits one class lighter (RB) |

### B2. Sway, spread and the aim

- **Aimed sway** (the drift of the aim point): handguns 0.35°, shouldered long guns 0.20°, heavy weapons fired from the shoulder 0.50° (base, stage 1). Walking ×1.5, crouched ×0.8, prone or braced on cover or a bipod ×0.5 (Gate 17 B, LM: "sway halves"), sprinting: no fire. Gate 24's Balance step: ±8% (stage 3). Injuries, the Crash and the Shakes add their percentages (stage 6); an irritant +100% (stage 7). All sway percentages in one stage add; the result stays inside A1's floors.
- **Hip spread** (a shot fired before `ready_s` ends or without Aim): handguns 3.0°, long guns 4.0°, moved by `hip_pct` (Gate 24 A2).
- **Group** (`group_pct`, Gate 24 A2, Gate 26 A1) scales the aimed spread of each round around the aim point: 0.10° for a rifle at rest, 0.20° for a handgun (base).
- **Held breath** (BL, SN, Gate 16 B and Gate 17 B): sway ×0.3 for the family's time, then doubled for its stated time.
- **Aim slowdown (controllers only).** The reticle moves 30% slower over any adult body. It never snaps, never shows anything, and is the same for every player and every NPC; it is off with a mouse. No hit marker, damage number, health bar or outline is ever shown (P13): a hit shows on the body (B5).

### B3. Recoil and the settle

- Each shot kicks the aim point up by the **kick**: Light 0.5°, Medium 0.8°, Heavy 1.4°, Massive 2.5° (stage 1), ±8% per Balance step (stage 3).
- The aim returns over the **settle time**: the family's own (Gate 15 B: semi-automatic pistols 0.25 s; Gate 16 B: battle rifles 0.35 s, SMGs 0.3 s after release, DMRs 0.8 s after stopping); 0.30 s for a family whose gate gives none. Codex −5% (stage 2); Hot +8% (stage 4).
- **A shot on the settle** (fired after the settle ends) lands on the aim point. A shot fired early lands as far above it as the climb left. That is the skill Gate 15 B names ("a shot fired on the settle lands; a shot fired early climbs").

### B4. Fire modes and follow-up

- **Semi:** one shot per press. The next press is accepted after the family's follow-up time (Gate 17 ED-368: pump 0.5 s, second barrel 0.25 s, sniper bolt 1.2 s; Gate 16 B: lever 0.6 s, bolt 1.2 s, straight-pull 0.6 s), or after 0.12 s for a semi-automatic with none stated.
- **Burst:** three rounds 0.08 s apart on one press.
- **Auto:** as long as Fire is held, at the family's rate: machine pistols 16 rounds a second, SMGs 12, assault rifles and light and medium machine guns 10, the drum shotgun 4, the crank gun 6 while the crank turns steadily (Gate 17 B), the rotary 50 after its 1 s spin-up. The climb adds one kick a round; Gate 15 B's select-fire rule (a step a round after the third) and Gate 17 B's drum-shotgun rule (off target after the fourth) are those families' climbs.
- **Selector:** one press, 0.2 s (Gate 16 B).

### B5. Being hit: flinch and stagger

- **Flinch** (the player's aim jumps when hit): Light 0.3°, Medium 0.5°, Heavy 1.0°.
- **Stagger:** a Heavy torso hit on an unarmoured adult staggers them 0.3 s (they cannot fire). A Massive hit knocks an unarmoured adult down for 1.0 s; an armoured adult (class 2 or 3) staggers 0.4 s instead.
- **What the player sees:** the body flinches, cloth or a spark of armour, a limp after a leg hit; the target's own sounds. No number, bar or marker.

### B6. Heat

A row with `heat_s` (and Gate 17's machine-gun barrels: 150 to 200 rounds in a minute for LM, 250 to 300 for MM, Gate 17 B) has a heat meter, shown only on the weapon (a glow, a shimmer, the rate falling). Continuous fire fills it in `heat_s` seconds; it empties in `cool_s` (8 s if none) when not firing. Full: the row's `fail` happens (Overheat stops it until it cools to half; Cook-off fires one round unaimed). Gate 24's Heat step: `heat_s` ±10% per step, only on rows that heat (ED-495). The water-cooled gun never heats (Gate 17 B, MM 0081).

### B7. Movement, carry, vehicles and doorways

- **Carry** is Gate 7 D1's (sling, holster, belt, pocket); a gun's carry place sets nothing else in the model. Swapping the drawn weapon takes the new weapon's `ready_s` plus 0.3 s from the sling or 0.2 s from a holster, belt or pocket.
- **Car seats and doorways (Gate 16 ED-344, working design adopted here).** From a vehicle seat: handguns, machine pistols, SMGs and carbines fire through an open window or the windscreen (glass is Soft cover, so the first shot through it is halved and opens it); the driver fires one-handed handguns only, at sway ×2. Other long guns fire only from an open bed or roof hatch, or from a stopped vehicle through an open door. In a doorway or corridor under 1.2 m wide, carbines, SMGs and handguns raise at their `ready_s`; other long guns take +0.3 s.
- **Cover controls** are in field 6.

---

## C. The melee grammar (SB-008; ED-525)

### C1. Four inputs, one grammar

SB-008: "Light, heavy, guard and feint. Every weapon turns them into its own moves. Combos come from rhythm, not button lists." Every melee weapon, prop, gun butt and bare fist uses the same four inputs and the same timings, multiplied by the family's **tempo** (Gate 13 A3; `tempo` on Gate 19 and 22 rows). Base timings at tempo ×1.0 (the sword), in milliseconds:

| Input | Wind-up | Active | Recovery | Notes |
| --- | --- | --- | --- | --- |
| **Light** | 300 | 100 | 300 | Stamina 5 |
| **Heavy** | 600 | 150 | 500 | Stamina 10; posture damage ×1.5 when it closes a chain (C3) |
| **Guard** (hold) | 100 to raise | held | 100 to drop | Blocks attacks on the guarded line (C3); a press inside the parry window is a parry |
| **Feint** | 200 (a light's wind-up shown) | none | 150 | Or pressed during a heavy's first 400 ms: the heavy is cancelled and the fighter recovers in 150 ms |

- **Tempo.** Every wind-up, active and recovery time × the family's tempo: a knife (×0.7) lands a light in 280 ms from the press; a halberd (×2.0) in 800 ms. SB-008's "the halberd's timing is twice as slow" holds (Gate 13 A3 reads it against the sword's ×1.0).
- **Pace** (C4) moves recovery only: recovery × (1.2 − 0.008 × Pace).
- **Rhythm chains.** The next input pressed inside the **chain window** (the first 150 ms × tempo after an attack's active frames) starts at once and skips that attack's recovery. Up to three attacks chain; a heavy third is a **closer**. Light-light-heavy is one command for every weapon.
- **Dodge** (the movement input, not a grammar input): a 1.5 m step in 400 ms; a strike whose active frames meet the step's first 150 ms misses. Stamina 15.
- **Stamina** (Gate 7 B2's 100): spent as above and 3 per blocked hit; refills 25 a second after 0.8 s unspent. At 0, every wind-up is ×1.5 until it refills to 20.
- **Guns at arm's length.** Inside 1.0 m a long gun cannot aim; its Light is a butt-strike (melee card G1, crush, Even). A handgun fires at hip spread.

### C2. Reach (SB-008's classes; Gate 13 A3)

| Reach class | Strikes to (m) | Inside rule |
| --- | --- | --- |
| Hand | 0.6 | Wins inside every other class |
| Short | 1.0 | |
| Medium | 1.8 | Inside 0.6 m (grappling range), its strikes do half harm |
| Long | 3.0 | Inside 1.5 m, Lights only, at half harm; Heavies cannot land ("loses badly once passed") |
| Whip | 4.0 | Cannot guard; inside 2.0 m, Lights only, at half harm |

A strike lands only if the target is inside the striker's reach at its active frames. So the halberd reaches three times the knife's 1.0 m (SB-008). Reach is fixed by family (ED-292); nothing here moves it.

### C3. Stance, guard, parry and posture

- **Stance:** High, Mid or Low, changed by flicking the move stick up or down with Guard held (150 ms). An attack comes on its striker's stance line: High at the head, Mid at the torso, Low at the legs (Section 8's "limb-specific fracture targeting", read through F3).
- **Guard** blocks attacks on the stance line held. Families with a **Wide** window (polearms and staves, shields, the tonfa) also block the Mid line from any stance.
- **Parry windows** (Gate 13 A3, `parry` on Gate 19 and 22 rows): a Guard press that starts no more than this long before the attack's active frames is a parry: **Tight 100 ms, Mid 160 ms, Wide 240 ms**. "Guard only" (hand weapons) blocks but cannot parry. "None" (chain and flexible) cannot guard at all.
- **A parry** staggers the attacker 600 ms and costs them 25 posture; a Light in that time is a **riposte** at 1.5 × H.
- **Posture:** 100 for every adult. A blocked hit costs the blocker posture equal to its harm (hack ×1.5, a closer ×1.5, a shield's or guard action's bash ×2.0). It refills 20 a second after 1.0 s without a block. At 0: a **posture break**, 1.5 s with no guard. A Heavy that lands in a break is a **finisher**: it downs a grunt, soldier or specialist at once (death or knock-out by the weapon's `lethal`, A2), and does 3 × H to a veteran, the player or a boss.
- **Bullets.** No guard blocks a bullet, and a shield turns blows only (SB-008; Gate 13 A3). A row with `bullet_parry=Yes` (Gate 22's 0003) or chrome with the same key (F1) may parry one Pierce shot of Medium class or lighter, on the Tight window, timed on the muzzle flash.

### C4. The melee card and harm (Gate 13 A1; ED-290, ED-291, ED-496)

Gate 13 A1: "the card's total is 20%, 40%, 60%, 80% or 100% of Gate 27's melee card. A row's `lean` moves at most half of one key's share ... Gate 27 names the keys and sets the totals."
- **The full melee card** has two keys, **Power** and **Pace**, 50 points each (total 100).
- **At card grade Gn** each key holds 10 × n points (G1: 10 and 10; G5: 50 and 50).
- **Lean** Power moves half of one key's share, 5 × n, from Pace to Power; Lean Pace the reverse; Even moves nothing. Gate 24's notch (ED-496) moves a quarter share, 2.5 × n, inside the same half-share clamp.
- **Harm:** a Light's H = 15 + 0.6 × Power; a Heavy's H = 2 × the Light's. G1 Even: 21 and 42. G3 Even: 33 and 66. G5 Even: 45 and 90. G5 leaning Power (Power 75): 60 and 120.
- **Bare hands:** Light 12, Heavy 24, tempo ×0.6, Guard only (the hand family's).
- **Action** (Gate 13 A2) sets penetration against armour (A4): cut 0, wrap 0, guard 0, thrust 1, hack 1, crush 2. **Wrap:** a landed Heavy wraps an arm or a leg; a second Heavy within 0.5 s pulls (an arm: the weapon drops unless held two-handed; a leg: down 1.0 s).
- **Props** (Gate 19 EP, `breaks_after`): a prop breaks on its last counted hit; that hit lands in full.
- **Card stacking.** A Gate 6 rating never moves a street card (Gate 13 A1). The dojos' ratings scale harm in their bouts only (F4).

### C5. Styles and masters

Moves are skill and are never rated (Gate 6 D.6; ED-292). A style (Gate 70's MOV rows) is a set of named chains on these four inputs and these timings, with one changed number each (a style's Light chain window 200 ms, or its feint cancel at 500 ms), never a harm or posture number above C3 and C4. The eight masters, their tuition and the test fights are Gate 70's (SB-008). Picking a single move up by watching a street fighter win one (SB-008; D-81) is Gate 70's too.

### C6. The Spray Courtyard (MI-041, carried)

MI-041 (adopted, landed here by Gate 1 E with Gate 89): duels on the bluff courtyard are wet when the tide table says so. While spray falls (every few minutes at high tide; the lanterns hiss 1.0 s before each wave, a heard cue): footing is wet, so a Dodge slides 50% further, a stance change takes 250 ms, and a Heavy's recovery is +100 ms. Guns in the yard take the harsh-place wear (E4). The tide table is learned by play, never shown (P7). The courtyard's place and its duels' rules are the map's and Gate 70's.

---

## D. People in a fight: suppression, pressure, the break point, the crew and the standoff

### D1. Suppression (ED-526)

- **A near miss** is a round passing within 1.5 m of an adult's head, or striking within 1.0 m of them, without hitting. It adds **suppression**: Light 6, Medium 10, Heavy 15, Massive 30; ×1.5 from a Very loud weapon. A blast whose `blast_m` doubled reaches them adds 40. A hit adds the same as a near miss.
- Suppression runs 0 to 100 and falls 25 a second after 1.0 s with none added.
- **NPCs.** At 40 or more an NPC is **pinned**: they will not lean out to aim, they fire blind from cover (hip spread × 3, only their arm exposed), and their Aim is −2. At 70 or more they are **suppressed**: they stay down and move only away from the fire.
- **The player** is never slowed or made worse by suppression in numbers below 70 (P1: what the player does is skill). At 40 the screen's edge drains of colour and the sound narrows, a cue only; at 70 aimed sway +20% (stage 7).

### D2. Aim and Health for NPCs and henchmen (Gate 7 C2; SB-072; GP-09)

| Gate 7 C2 tier | Health | Aim (SB-072's 1 to 10) | Break point |
| --- | --- | --- | --- |
| Grunt | 100 | Poor = 3 | 5 |
| Soldier | 150 | Fair = 5 | 7 |
| Specialist | 200 | Good = 7 | None while the player (or the crew's leader) stands; 7 once they are down |
| Veteran | 250 | Very good = 9 | None |

- **Aim as numbers.** An NPC's aim error (one standard deviation) is 0.25° × (11 − Aim): 2.0° at Aim 3, 0.5° at Aim 9. Reaction time, from first seeing a target to the first shot: 1.0 s − 0.07 s × Aim. Aim 8 and up aims at the head of a target that is still and exposed; below that, at the torso.
- **Aim modifiers** (all add; Aim stays 1 to 10): pinned −2; a weapon above the wielder's tier grade −2 (D4); a Favourite +1 with it and −1 with any other (D4); dazzled −5 (A3).
- **Followers** (Gate 7 C5) fight as grunts until firmware; **Expert Marksman** (Gate 7 C5) G1 to G5 sets Aim 5, 6, 7, 8 or 9. Followers never break (Gate 7 C5).

### D3. Pressure and the break point (Gate 7 C2's "breaks and runs when")

- **Pressure** = 10 × (the share of the squad that is down, rounded down to a tenth), + 1 while pinned, + 2 while suppressed. A squad is the NPCs or henchmen who came together (up to eight).
- **Break.** When pressure reaches the break point, the member **falls back** to cover further from the threat and does not fire for 10 s. If pressure is still at or above it then, they **run**: they leave the fight, and a henchman drops their weapon where they stood (SB-072).
- **With no suppression,** Gate 7 C2's fractions hold exactly: a grunt (5) breaks with half the squad down; a soldier (7) with three quarters down (7 of 10 rounded, so 3 of 4). Suppression can bring the break forward by at most two tenths. This is the number Gate 7 C2 asked for ("Gate 27 turns Health, Aim and the break point into the combat model's numbers"), logged as **XC-31** in case it is read as a change.
- **Break point modifiers** (SB-072; Gate 7 C2): standing order Hold +1, Push −1, Fall Back +2 (the squad withdraws in order rather than breaking); a weapon at or below the member's tier grade +1 ("they trust it"); morale from trophies and displayed sets (Gate 7 C2, "one step later") +1.

### D4. The Crew Locker (SB-072, adopted, with critics B's and C's Fix; ED-527)

- **The Locker** is a stash at a base with **paid slots**: $20,000 each (SB-072's placeholder; a new sink for Gate 92; Gate 89 places the room, and the base's armory module, Gate 7 C2, is where it stands). One slot holds one weapon with its fitted parts and one load.
- **Issuing.** At the Locker, one press issues a saved loadout: one weapon per crew member, chosen per member or by a preset (Locker labels, crew loadout presets: SB-072's customization). Every henchman draws one weapon from the Locker. Henchmen never carry free weapons (SB-072's second take; C.6).
- **Tier grade** (the grade a member handles well): grunt up to the street ladder's S2 ($1,999) and melee card G2; soldier up to S3 ($7,999) and G3; specialist up to S4 ($18,749) and G4; veteran anything. Graded, prototype and faction rows count as above S4. A weapon at or below the grade: break point +1; one grade above: Aim −2; two or more above: it is not issued.
- **Favourite.** After three jobs with one weapon a henchman keeps it as a Favourite: +1 Aim with it, −1 with others (SB-072).
- **Wear.** Issued weapons wear ×1.5 (SB-072). Critics B and C's Fix: issued wear, a Hot recipe's ×1.5 and a D recipe's misfire wear share **one cap of ×1.5** per weapon per fight (Gate 6 G's +50% edge; Gate 26 A5), and the harsh-place add of E4 sits under the same cap.
- **Lost weapons.** A dropped weapon stays where it fell for the fight. Recover it (walk over it, no input) or lose it: a lost weapon is gone, and a lost weapon of S4 or above is logged by the police to the player (SB-072's "the police log it to you", C.13; Gate 45 sets what the log does).
- **Recipes (Gate 26's ask; a2 M-3).** The Locker also holds the player's **saved Reloading Room recipes** (Gate 26 A4) and copies them: one press copies a recipe to another base's bench (each bench still holds 12) and sets it as a crew member's issued load. A copy is not a new batch and costs nothing; the batch bill is paid when a bench runs it (Gate 26 A7). Copying never makes money (Gate 26 field 16).

### D5. The standoff (Gate 25 ED-506's ask; ED-530)

Gate 25 A: when a street-tier crew "squares up to the player (a standoff, if Gate 27 writes one ...)", "each tag gives that crew a 10% chance to back down instead" (ED-506). This gate writes one:
- **When.** A street-tier NPC crew (grunts and soldiers) of four or fewer and the player face each other inside 25 m, weapons drawn, with no shot fired in the last 10 s and no fight running. Never with bosses, champions, hunters or rivals, never in a fight and never in a competition (ED-506).
- **The stare.** 3.0 s, or until anyone fires, holsters or moves more than 2 m. At its start each tag the player shows rolls once: 10% each (two tags: 19%). On a success the crew lowers its weapons and walks off.
- **Otherwise,** when the stare ends the crew fires. Each NPC shows a **tell** 0.4 s before their shot (a shoulder dips, a thumb moves). The player may fire first at any moment of the stare; the crew then needs its reaction time (D2) before its first shot.
- **Holster** during the stare: the crew does not fire unless the player has robbed or hurt them; it watches the player leave 25 m.

---

## E. Steps, stacking, wear and failure (ED-528, ED-529)

### E1. What a step changes (Gate 24 A1, read as model numbers)

| Gate 24 stat | One step | Stage | In this model |
| --- | --- | --- | --- |
| Weight `wgt` | ±0.04 s on `ready_s` | 3 | B1's ready |
| Balance `bal` | ±8% on the kick and the aimed sway | 3 | B2, B3 |
| Heat `heat` | ±10% on `heat_s`, rows that heat only (ED-495) | 3 | B6 |
| Noise `nse` | ±15% on the alert radius | 3 | E2 |
| Reliability `rel` | Failure chance −15% per + step, +25% per − step, never above twice Gate 6 E's; the harsh-place add scaled the same way | 3 | E3, E4 |
| Legality `legal` | No combat number (Gate 23 D7's frisk) | — | — |

Gate 24 A2's function keys enter stage 3 as written (`ready_d`, `reload_d`, `first_d`, `range_pct`, `group_pct`, `hip_pct`, `cone_pct`, `shots_*`, `brace`, `deploy_s`, `clear_d`); Gate 26 A1's load keys enter stage 4 (`pen`, `hit_step`, `range_pct`, `group_pct`, `noise_step`, `cone_pct`, `projectiles`, `pass`, `overpen`, `trace` and `seen_m`, `reload_pct`, `slow_pct` and `slow_s`); Gate 26 A5's Leans enter stage 4 after the load. Each key keeps the meaning its gate gave it; this gate only places it.

### E2. Noise: how steps, Soft and a suppressor stack (Gate 26 a2 M-8)

1. Start from the row's noise class radius (Silent 0, Low 20, Loud 120, Very loud 300 m).
2. **`noise_step`** (a suppressor part, a subsonic or quiet load): the sum of all `noise_step` sources on the build and load is clamped at **−1**: the radius becomes the next class down's radius. The noise class on the card does not change (ED-460).
3. Each `noise_step −1` beyond the first counts as one **`nse +1`** (−15%) instead.
4. **Percentages add:** 15% per `nse` step (clamped at ±3 steps, A1) and Soft's −25% (Gate 26 A5); the total is clamped at −60% and +45%, then applied once to the radius from step 2.

Examples. A Loud pistol with a pistol suppressor (ATT.MUZ.0101): 20 m. The same with a load that also carries `noise_step −1`: 20 m × (1 − 0.15) = 17 m. A Loud pistol with the suppressor and a Soft recipe of service ball: 20 m × 0.75 = 15 m. A Loud pistol with a compensator (`nse −1`) and no suppressor: 120 m × 1.15 = 138 m.

### E3. Failure in a fight (Gate 6 E; SB-074 carried as a working assumption; ED-529)

- **A fight** begins at the first shot fired or first melee hit by or at the player and ends after 30 s with neither. Wear (`wear` per fight on each row) and failure chances count per fight.
- **The chance** that a weapon fails once in a fight, below 30% condition, is **Gate 6 E's: 2% for each 10% below 30**, counted in a straight line (2% at 20%, 5% at 5%), scaled by Reliability steps (E1). Gate 20's and 21's rows use their own `fail_pct` per Mk. (Gate 20's Mk. ladder) and fall to Gate 6 E at Mk. III. `misfire_pct` rows also misfire per shot.
- **When.** The chance is rolled at the fight's first shot; a failure falls on a random shot of the loaded magazine. **The tell** (each family's "Tell below 30%" in Gates 14 to 22 B) shows 0.5 s before it (SB-074: "a sound or visual sign shown a moment before a failure").
- **Clearing.** Rows with `clear_s`: hold Reload for it. A revolver's failure is a dead chamber, and the next press turns past it (Gate 15 B). Every other gun uses its family's clearing input from its gate's B column (Gate 15 B, semi-automatic pistols: "a tap-and-rack input (0.8 s, two presses in time)"; Gate 15 ED-328). Where a family gives no timing, "in time" means: press Reload, then again inside a 250 ms window that opens 350 ms after the first press, and the jam clears 0.8 s after the first press. A missed second press leaves the jam to clear itself at 1.5 s (the self-clear time ED-328 names). So an expert loses under a second and a novice loses the exchange (SB-074).
- **SB-074 (split, with Rachel, XQ-65) is carried, changed in one place:** its tells, its skill-cleared jams and its three repair routes stand (the routes are Gate 24's, with every critic's Fix, Gate 24 ED-465: a Field Kit costs at least 1 maximum condition, critic B's No). **Its own curve** (2% at 29% rising to 20% at 5%) is **not** used: Gate 6 E has passed and Gates 20 and 24 read its curve, so this gate keeps Gate 6 E's. The difference (5% against 20% at 5% condition) is logged as **XC-30** and put to Rachel with SB-074 (**XQ-110**). If Rachel adopts SB-074's curve, only E3's chance line changes. If she declines SB-074, the tells stay as presentation and a jam clears by itself after 1.5 s (Gate 15 ED-328).

### E4. Wear and harsh places (Gate 24 a2 M-4; ED-500; ED-528)

- **Harsh places** (owner: this gate): rain (any rain weather, Gate 90's live weather), sea spray (a boat's deck, MI-041's courtyard at high tide, within 20 m of breaking surf), sand and dust (a dry beach, a dust storm, a demolition site), and sewers, storm drains and flooded tunnels. The world shows each (wet sheen, drips, grit on the lens); none is marked.
- **The add:** one harsh place +25% wear per fight; two at once (rain at sea; a flooded sewer in rain) +50%. `harsh=Sealed` (Gate 24, BRL.0241) removes the add. Reliability scales the add: × (1 − 0.15 per + step), × (1 + 0.25 per − step).
- **One cap.** A weapon's wear in one fight is its row's `wear` × (1 + the harsh add) × Hot (×1.5) × issued (×1.5) × a D recipe's misfire wear, and the product is capped at **×1.5** (Gate 6 G's +50% edge; Gate 26 A5; D4).
- **Black-powder rain misfires** (Gate 14 B: matchlock 30%, flintlock 25% in rain) are those families' fixed facts, not wear, and stay as written.

---

## F. The interface: chrome, consumables, injuries and competitions (ED-531)

### F1. The plug-in keys

Gate 29 is parked and Gates 30, 31 and 34 are not written, so this gate defines what a body part, a drug or a costume may set, in which stage, and the working bounds Gate 34 is asked to confirm (**XQ-111**). Every key is a stage 6 ("person") modifier unless marked.

| Key | What it sets | Working bound | Who writes the values |
| --- | --- | --- | --- |
| `hp_add` | Maximum Health added (Gate 7 B2: "armour and chrome add to it") | Total chrome add +100 | Gates 30, 31 |
| `armour_value` on a zone | A4's class/pool on torso, arms, legs or head (Section 7's plated skin, SB-008's "Knight Plate") | Class 3, pool 150 per zone | Gate 30 |
| `resist_pct` | Harm that reaches Health, after armour, −% (Juice Surge +25%, Gate 32 C1) | Total 50% | Gates 30, 32 |
| `sway_pct`, `recoil_pct` | Aimed sway and kick ±% | Inside A1's sway floor and ceiling | Gates 30, 32 |
| `ready_pct`, `reload_pct` | ±% | Inside A1's floors | Gate 30 |
| `sprint_pct`, `stamina_pct` | Gate 7 B2's stamina and sprint ±% (the Crash −40% stamina, Gate 32 C1) | −50% to +50% | Gates 30, 32 |
| `card`, `lean` | A chrome blade arm's melee card: chrome tier T1 to T5 is card G1 to G5; short reach, the knives' Tight parry and ×0.7 tempo | As C4 | Gate 30 |
| `gun_arm` | A forearm pistol: it reads as a Gate 15 semi-automatic pistol row Gate 30 names at the tier's share, and cannot be disarmed (Gate 29's working line) | As that row | Gate 30 |
| `immune` | A damage class's effect off (Stun, Irritant, Dazzle) | One class per part | Gate 30 |
| `bullet_parry` | C3's bullet parry (plated forearms) | Tight window only | Gate 30 |

**Gate 29's placeholders for Gate 27, confirmed** (Gate 29 is parked; ED-286): chrome-delivered grenades and mines reach 6 m; a pin chirp 0.6 s before a grenade pops and a coil whine 0.8 s before a harpoon are their tells. **EMP** (Gate 29 ED-245, parked): an EMP stalls active chrome for Gate 29's time and throws a Brain-Linked follower to the Tangerine Screen for **10 s** (Gate 7 C5; Gate 29's placeholder, which this gate confirms). Passive keys (`hp_add`, `armour_value`) never stall.

### F2. Consumables (Gate 32, passed)

Gate 32's effects enter stage 6 as written: Surge `resist_pct +25` and sprint at no stamina; the Crash stamina −40% and sway +30%; the Shakes sway +20%; a medkit +40 Health and a trauma kit to the maximum, each stopping a bleed (Gate 32 C4); Gristle sets one injury's open-world effect aside for 90 s. They stack with chrome under F1's bounds.

### F3. Limb harm and injuries (Gate 7 B3, as combat numbers)

- **Limb harm** is the harm a limb takes in one fight, after armour. At **40** on one arm or one leg, the limb is injured: bullets (Pierce, Shot, Penetrator) and cut or thrust blades give Gate 7 B3's **gunshot, shoulder** or **gunshot, leg** row (a blade's deep cut uses the same row and also leaves a **scar**); crush, hack, Impact and Blast give **fracture, arm** or **fracture, leg**.
- **Torso.** One hit of Pierce, Shot or Penetrator that takes 30 or more Health gives **gunshot, torso** (the bleed). Crush and Impact harm to the torso of 60 in one fight gives **cracked ribs**.
- **Head.** A head hit that does not down the target gives **concussion**. A blast whose `blast_m` reaches the player gives concussion too. Fire gives **burns** (Gate 7 B3).
- Injuries stack by Gate 7 B3's rule. Crew and henchmen take the same rows (Gate 7 B3).
- **NPCs** carry the same thresholds as effects: an injured arm drops a two-handed weapon and costs Aim −3; an injured leg stops sprinting and halves speed; a torso bleed costs 1 Health a second.

### F4. Inside a Gate 6 competition

In any game Gate 6 grades (the dojos D.6, the duelling society, the safari D.7, the Death Race D.2), the bout runs on this model's physics, and its ratings scale it exactly as Gate 6 D writes ("one rating point: Strike, 5% damage; Guard, 5% damage blocked"; "Stopping power, 8% damage"), applied in stage 6. Every gear effect that is not a rating point is Gate 6 C.6's trick rule, as Gates 24 and 26 already apply it (Gate 26 A13; ED-491). This gate adds no rating and no trick.

---

## G. Every key and every family in the model's terms (acceptance 5; GP-01; XL-080)

### G1. The keys (script over Gates 13 to 22)

A script read every `key=value` pair in every `| WPN.` and `| HNT.` row of Gates 13 to 22 (in `/tmp`, outside the repo; it reads the files and writes nothing). It found 75 distinct keys. Gate 13's rows carry most of their keys through C1's defaults (`card`, `lean`, family `parry` and `tempo`, `more`), which are read with them. Each key has one reading:

| Keys | Gates (rows) | Reading |
| --- | --- | --- |
| `reload_s`, `ready_s`, `range_m`, `noise`, `hit_class`, `shots`, `modes` (ED-303, ED-322, ED-341) | 14 to 22 | B1; A2; B4; E2 |
| `more` | 13 to 22 (all) | A2: harm from this gate's tables |
| `damage_class` (ED-359, ED-385, ED-399, ED-409; 21 classes in use) | 18 to 22 | A3 |
| `blast_m`, `fuse_s`, `trigger`, `fuel_s` (ED-359) | 18 to 22 | A2's whole-body hit; the fuse runs from throw or landing (Hold Throw cooks it); `trigger` is how a placed item goes off (Gate 18 B); a stream lasts `fuel_s` per tank |
| `arc_deg`, `cover_pct`, `fit_min` (mounts) | 18 | Traverse; the mount's shield is Hard cover over `cover_pct` of the gunner (50%: torso; 80%: torso and arms); fitting time |
| `heat_s`, `cool_s` | 18, 20, 21, 22 | B6 |
| `stun_s`, `irritant_s`, `hold_s`, `sedate_s`, `lethal` (ED-385) | 19, 20, 21, 22 | A3; A2's down rule; `sedate_s` is the time from a dart's hit to sleep (the target keeps moving until then, Gate 19 B) |
| `misfire_pct`, `breaks_after` | 19, 22 | B1; C4 |
| `doses`, `nets`, `capture`, `hold`, `key` | 19 (HNT.CAP) | Not open-world harm keys: Gate 6 D.7's Capture slot and C.14's keys; their per-kind figures are Gates 47 and 48's (`hold=PENDING:G47`) |
| `fail`, `fail_pct`, `clear_s` (ED-399) | 20, 21 | E3 |
| `arm_m`, `charge_s`, `per_press`, `paint_s`, `blind_s`, `flee_s` | 20, 21 | B1; A3 |
| `freeze_s`, `shrink_s`, `blank_s`, `forget_s`, `ash_s`, `field_m`, `float_s`, `riot_n`, `riot_s`, `uses_day`, `cloud_s` (ED-409) | 21 | A3; `ash_s` is a Beam held that long on one body (a Massive hit, Gate 21 B, DS); `uses_day` per in-game day |
| `card`, `lean`, `parry`, `tempo` | 13, 19, 22 | C1 to C4 |
| `ring_m`, `bullet_parry`, `fell`, `hook`, `true_m`, `wish`, `rewind_s`, `turn_s`, `pin_s`, `reel_m`, `water_s`, `slag_s` (ED-422) | 22 | Each legend's trick, as Gate 22 B and its row write it. Times act on bodies by A3 (a monster takes a quarter); `true_m` bends a shot onto the aim point within that radius; `bullet_parry` is C3's; `water_s` is burning on water (A3's Fire) |
| `carry`, `line`, `family_class`, `reach_class`, `period`, `action`, `calibre_class`, `source`, `idea_refs` | 13, 14, 16, 17 | Not combat keys: the script caught them where a row's notes or ext cells use `=`. Read from their own fields: carry (B7; Gate 7 D1), reach and action (C2, C4), calibre class (A4) |

**Keys that cannot be read.** None. No row is changed (ED-316), so no conflict entry is needed for a key.

### G2. Every family and sub-family, in the model's terms

pen is A4's; "settle", "kick" and "sway" are B2 and B3's; "tempo" and "parry" are C's. Times are each gate's own.

| Gate | Family or sub-family | How its handling reads in the model |
| --- | --- | --- |
| 13 | Primitive | Medium reach (1.8 m), Tight parry 100 ms, ×1.0: plain timings; mostly cut and crush (pen 0 or 2) |
| 13 | Knives and daggers | Short (1.0 m), Tight, ×0.7: a light lands 280 ms from the press; wins inside every longer reach |
| 13 | Hand weapons | Hand (0.6 m), Guard only (blocks, never parries), ×0.6: the fastest chains |
| 13 | Short swords | Short, Mid 160 ms, ×0.85: guard-and-stab rhythm |
| 13 | Swords | Medium (long for the nodachi and great sword), Mid, ×1.0: the reference timings of C1 |
| 13 | Axes | Medium, Tight, ×1.1: hack (pen 1), posture damage ×1.5 on block |
| 13 | Clubs and bats | Medium (skillets short), Tight, ×1.0: crush (pen 2) |
| 13 | Maces and hammers | Medium, Tight, ×1.2: crush (pen 2): breaks armour pools fastest |
| 13 | Polearms and staves | Long (3.0 m), Wide 240 ms, ×1.8 (halberd ×2.0): blocks Mid from any stance; Lights only inside 1.5 m |
| 13 | Chain and flexible | Whip (4.0 m), no guard, ×1.4: wrap (C4's pull disarms or trips); Lights only inside 2.0 m |
| 13 | Martial-arts weapons | Short or medium, Mid (tonfa Wide), ×0.8: chains and stance changes |
| 13 | Shields | Short, guard action, Wide, ×1.2 bash: bash posture ×2.0; never stops a bullet |
| 14 | Slings and bolas | pen 0; release on the spin's bright beat or the shot pulls wide (Gate 14 B); a bolas leg hit is A3's Net for 3 s |
| 14 | Atlatl | pen 0; a lobbed throw (A2's throw range) |
| 14 | Blowgun | pen 0; Silent; darts carry a load's effect (Gate 26) |
| 14 | Thrown blades and spears | pen 0; A2's throw range; recovered by walking over them (Gate 26 A3) |
| 14 | Bows | pen 0; held draw: sway ×1 for 4 s (compound 10 s), then rising (Gate 14 B) |
| 14 | Crossbows | pen 0; held spanned with no sway cost; the second shot costs `reload_s` |
| 14 | Matchlock and early guns | pen 0 (ball); kick by hit class; smoke 3 s is A3's Smoke around the shooter; rain misfire (E4) |
| 14 | Flintlocks | pen 0; 0.3 s hang-fire between press and shot; misfire 5%, 25% in rain |
| 14 | Cap-and-ball | pen 0; six shots, the longest sidearm reload; misfire 2% |
| 14 | Antique pneumatic | pen 0; Low; 30 shots a reservoir, swap 5 s |
| 15 | Revolvers | pen 0 to 1 by round; double-action pull is a 0.15 s hold before the shot; settle 0.30 s; its failure below 30% is the one Gate 15 B names, at E3's chance |
| 15 | Single-shot and derringers | pen 0 to 2 (rifle-class hunting pistol 2); pocket draw 0.3 s beats a holster draw |
| 15 | Semi-automatic pistols | pen 0 to 1; settle 0.25 s; fastest reloads (B1's held reload) |
| 15 | Select-fire pistols | pen 1; Burst and Auto; climb a step a round after the third (B4) |
| 15 | Machine pistols | pen 0 to 1; Auto at 16 a second; spread opens each round, so past 10 m only the first rounds land |
| 16 | SM submachine guns | pen 1; Auto at 12; settle 0.3 s after release; full speed while firing |
| 16 | LV lever rifles and carbines | pen 1 (rimmed, service) or 2 (big-bore); lever follow-up 0.6 s; fire between single loads |
| 16 | BL bolt rifles | pen 2; bolt 1.2 s (straight-pull 0.6 s); held breath (B2) |
| 16 | BR service and battle rifles | pen 2: through Soft cover at half harm; settle 0.35 s |
| 16 | AR assault rifles | pen 1; Semi or Auto at 10; selector 0.2 s |
| 16 | CB carbines | pen 1; fastest long-gun ready; fires from a car seat and a doorway (B7) |
| 16 | DM marksman rifles | pen 2; sway settles 0.8 s after stopping; Semi |
| 17 | PU pump shotguns | Shot (pellets pen 0; slug pen 1); pump 0.5 s, an early release leaves the chamber empty |
| 17 | BK break-action shotguns | Shot; both barrels at once is one hit one class higher (A2) |
| 17 | SE semi-automatic shotguns | Shot; next shell 0.25 s (0042 0.15 s) |
| 17 | DR drum and box-fed shotguns | Shot; the drum gun's Auto at 4 a second climbs off target after the fourth |
| 17 | PT punt gun | Shot, pen 0; fired from a boat's bow, aimed with the boat; cone 7 m at 70 m |
| 17 | LM light machine guns | pen 2 (full-power belts) or 1 (intermediate); Auto 10; bipod halves sway; barrels heat (B6) |
| 17 | MM medium machine guns | pen 2; belt-fed, barrel swap 4 s; the water-cooled gun never heats |
| 17 | HM heavy machine guns | pen 3 (the crank gun 2); tripod set-up 7 s; through light vehicle armour |
| 17 | SN sniper bolt rifles | pen 2; bolt 1.2 s; held breath 6 s; wind read from the world |
| 17 | AM anti-materiel rifles | pen 3; past 300 m steady only braced; sway ×3 from the shoulder |
| 17 | EL elephant guns (keys) | pen 2; a C.14 finishing key on one boss kind; both barrels stagger the shooter 0.5 s unless braced |
| 18 | RL rocket launchers | Blast or Penetrator at the round; back-blast cone 6 m behind is a Blast on anyone there |
| 18 | GL grenade launchers | Fragment; a lobbed arc, no sight line past the arc |
| 18 | RC recoilless rifles | Penetrator and Blast; 8 m back-blast; standing sway ×2 |
| 18 | MO mortars | Blast and Fragment, indirect: no line needed |
| 18 | FL flamethrowers | Fire; a held stream for `fuel_s` |
| 18 | GR hand grenades | Fragment, Blast, Fire, Smoke, Stun or Irritant by row; hold to throw further; `fuse_s` cooks while held |
| 18 | MN mines | Blast, Fragment, Fire or Penetrator; `trigger`; arms after `fuse_s` |
| 18 | DC demolition charges | Blast, Penetrator or Fire; placed with a held input |
| 18 | HG harpoon guns | Pierce and Line; reel by Reload; keys finish one boss kind |
| 18 | NC nitrogen cannon (key) | Cold stream; a frozen target takes double harm from Heavy hits |
| 18 | MT mounts | No harm key: `arc_deg`, `cover_pct` (Hard cover over the gunner), `fit_min`; the gun is its own row |
| 18 | VW vehicle weapons | Blast, Penetrator or Fire by row; the vehicle's own model for harm to vehicles (Gate 63) |
| 18 | RW rig weapons | As VW, on Gate 66's hardpoints; Gate 6 D.2 in the Death Race |
| 18 | RF rack fills | The rig weapon's round: as RW |
| 19 | SG stun devices | Stun for `stun_s`; Juice and the Tweakers are immune (A3) |
| 19 | BT batons and saps | Melee: Mid parry, ×1.1; a Heavy from behind on an unaware adult is a finisher (C3) |
| 19 | IR irritants | Irritant: sway +100% for `irritant_s`; a spray into the wind comes back |
| 19 | KI kinetic | Impact, `lethal=No`: knock-outs, never deaths |
| 19 | NL net launchers | Net for `hold_s`; lead the target |
| 19 | DG dart guns | Pierce with `sedate_s`: the target keeps moving until it sleeps |
| 19 | FG flare pistols | Fire on a direct hit; lights the ground 30 s |
| 19 | TL tools | Melee on Gate 13's card (Tight, as rows); the nail gun Pierce pen 0; the grapnel Line |
| 19 | PR prison and improvised | Melee, fragile; the found guns misfire by `misfire_pct` |
| 19 | EP everyday props | Melee by reach; breaks after `breaks_after` hits |
| 19 | SD, CN, KN capture | Gate 6 D.7's Capture slot and C.14 keys; no open-world harm (G1) |
| 20 | RB rocket-bullet pistols | One class lighter inside `arm_m` 30 m, the row's class past it |
| 20 | CL caseless rifles | Auto; past `heat_s` 6 s a round may cook off (B6) |
| 20 | FL flechette rifles | Pierce; Soft armour reads as none (A4) |
| 20 | SR stacked-round guns | One press fires all `per_press` rounds; 9 s block swap |
| 20 | EM coil and rail | Penetrator (pen +1): through Hard cover and engine blocks; hold to charge |
| 20 | DE directed energy | Dazzle (`blind_s`) or a held Beam |
| 20 | SN sonic | Sonic cone stun (A3: Juice and Tweakers immune) |
| 20 | AD active denial | Heat: the adult flees for `flee_s` |
| 20 | GD guided | Hold aim `paint_s`; the next round bends up to 2 m toward the paint |
| 20 | EX exoframe cannon | A worn frame: no walking sway; heats (B6) |
| 21 | CR freeze rays | Cold: freeze after 1.0 s held, for `freeze_s` |
| 21 | SK shrink beams | Shrink, charged 1 s; no harm |
| 21 | BL Blankers | Blank at arm's length; forgets `forget_s` |
| 21 | DS disintegrator lamps | Beam; held `ash_s` on one body is a Massive hit |
| 21 | GV bell-field projectors | Gravity in `field_m`; pulls a target out of cover |
| 21 | BM brine mortars | Impact (Light) and Irritant over `blast_m` |
| 21 | RK the Root Key | Riot: `riot_n` chipped adults hold the target `hold_s` |
| 21 | RW rig weapons | As Gate 18's RW |
| 22 | LB legendary blades | Melee at card G5 with the family's parry and tempo; trick keys (G1) |
| 22 | LP legendary pistols and rifles | Gate 15 and 16 handling; the trick key moves where a shot ends |
| 22 | LT thrown and line | Gate 14's throw on a cord; `pin_s`, `reel_m` |
| 22 | LH heavy, fire and beam | Gate 18's heavy handling; Fire, Blast or Beam |

Gate 14's curio (CU) and graded (SF) rows, Gate 15's to 17's graded safari rows, and Gate 20's and 21's Mk. classes are row classes inside these families and read as their family does; in a Gate 6 game their ratings apply (F4).

---

## H. The Gate 2 template (S1)

### B1. Identity

**1. Name and ID.** The combat model, Gate 27; spec ID SPC.027.0001 (Gate 10 E4). New working names, sent to Gate 3's screen at logging: posture, pressure, the stare (the standoff), the chain window, the Yard (a paper benchmark only, field 10), and the people of field 17 (Ignatius Pellbrook, Corisande Vell, Absalom Strake, Tobiah Quarrender). No name here is a real product, model, person or catchphrase that this author knows of; Gate 3's web screen (C3) has not been run on them.

**2. One line.** You know what would be cool if every gun and blade in the city spoke one language, so you could read a fight and win it by hands and head, not by stats?

**3. Sources.**

| Source | What it gives | Status |
| --- | --- | --- |
| SB-008 Steel Language (adopted; Gate 13, 27) | Four inputs, reach classes, stance and posture, parry windows, masters, props, edges and weights | **Carried** (C). Its three critics wrote no Fix line; their points (one grammar, dojos stay human, the troop's judo bracket untouched) hold: no NPC style here is a dojo's, and nothing touches the troop's bracket. Masters and styles to Gate 70 (C5), edges and weights to Gate 24 (done there) |
| SB-072 Crew Locker (adopted; Gate 27) | Aim, Break Point, grade-to-tier trust, issued wear, dropped weapons, standing orders, Favourites, paid slots | **Carried** (D2 to D4), with critics B's and C's Fix (one ×1.5 cap with Hot loads, D4, E4) |
| SB-074 Last Thirty (split, to Rachel, XQ-65; Gate 24, 27) | Tells before failure, skill-cleared jams, repair routes | **Carried as a working assumption, changed in one place** (E3: Gate 6 E's curve kept, XC-30, XQ-110); every critic's Fix (a Field Kit costs at least 1 maximum condition) is Gate 24 ED-465's |
| SB-063 The Street Card (declined; "27 (key meanings)") | A five-key card on every row | **Considered, not adopted.** The keys of Gates 13 to 26 are read instead (G1). Its critics' points are honoured: no accuracy key for the player (P5: B2's aim is the player's own hands); reach fixed by SB-008's class (C2); no Hold key |
| MI-041 The Spray Courtyard (adopted; Gate 1 E lands it in 89 and 27) | Duels made wet by spray on a tide clock | **Carried** (C6; E4). Its three critics wrote no Fix line |
| GP-01, GP-09, GP-13 (Gate 12 G) | An open-world scale; arming the crew; melee as a grammar | **Answered** (A, B, G; D2 to D4; C) |
| XL-020, XL-080 (cross-system table) | Henchman numbers; `combat_stats` keys and ranges | **Written** (D2, D3; G1, A4) |
| Gate 2 D field 17 ("Three named duellists ... Gate 27 names them") | Names | **Answered** (field 17) |
| The asks of Gates 7, 10, 13 to 26, 29 and 32 (L lists each) | Harm, keys, timings, durations, immunities, stacking, harsh places, the standoff, the Locker's recipes | **Answered** in the section L names |
| Rachel: XD-01 ("easy to play hard to master"); C.6 (everything that makes you stronger costs money); C.8 (gear decides who can compete) | P1, P4, P5 | **Carried** (fields 8, 10, 14, 15) |

**4. Era.** Era 1: nothing of this model is the sandbox's to run. Gate 8 A4: no sandbox system runs and the sandbox adds no drop, wear, injury or fee before Day 1; the story's fights are the story's. A proposal to the story thread, not a rule (C0 h): the Era 1 fights may use this model's grounded core (A2's harm, A4's cover, B's handling, C's four inputs) so the hands the player learns carry over (**XQ-109**). Era 2, Day 1: the whole model. Above the Era 1 line and Era 2 only: the sci-fi and prototype damage classes of A3 (Gates 20 and 21; DOC-04 19.4 row 97 for the factions' combat gimmicks), the chrome interface (F1; row 108, Gate 29), Juice in a fight (F2; rows 131 and 132, Gate 32), followers' Aim (D2; row 123, Gate 29), the masters' styles (Gate 70) and MI-041's duels (row 71, parked). Troop 66's arms (row 77) are never offered. DOC-04 rows are from the 9 Dec export (pending, R-9).

**5. Feel reference.** Rachel named no single reference for combat (program R-5). The ones that touch it: invasions and feuds "similar to souls like games" (MD-03): echoed as readable wind-ups and recoveries, posture and stamina, committed heavies and tells before every NPC shot (C1, C3, D5). The superhero brawler of D-65 is the Dark Stalker's pursuit, which is Gate 45's. GDD Section 8's dojo line ("directional parries, limb-specific fracture targeting, stamina-posture") is carried as C3 and F3. Not echoed: any game's names, characters, button prompts, UI, hit markers or looks.

### B2. Play

**6. The core verb and controls.** Verb: **aim, fire, take cover** (three inputs). Melee: **light, heavy, guard** (feint is the fourth input, learned later).

| Input | Action | Timing (placeholders) |
| --- | --- | --- |
| Aim (hold) | Raise to aimed | The row's `ready_s` |
| Fire (press, hold) | Semi, Burst, Auto (B4); hold to charge or hold a beam (B1) | Follow-up per family (B4) |
| Reload (press, hold) | Reload; clear a jam (two presses in time, E3); hold for `clear_s`; reel a line | `reload_s`; E3 |
| Cover (press near cover) | Snap to the cover object within 1.5 m; press again or move away to leave | 250 ms to snap |
| Aim in cover | Lean out over or round the cover; release to duck | Lean 200 ms |
| Fire in cover without Aim | Blind fire: hip spread × 3, only the arm exposed | — |
| Light, Heavy, Guard, Feint | C1's grammar | C1's table × tempo |
| Stance (move stick up or down with Guard held) | High, Mid, Low | 150 ms |
| Dodge | 1.5 m step; rolls out a fire with two presses within 1.0 s | 400 ms; first 150 ms avoids a strike |
| Selector | Change fire mode | 200 ms |
| Weapon wheel (hold) | Change drawn weapon or load (Gate 26 A1: a load swap is a full reload) | Wheel 500 ms; draw per B7 |
| Throw (hold, release) | Throw further while held; a grenade's fuse runs while held | `fuse_s` |
| Holster (press) | Lower and holster; in a standoff, ends the stare (D5) | 300 ms |
| Order (hold the crew key) | Hold, Push, Fall Back for the crew (D3) | One press each |

**7. Rules.** A to F. There is no win or loss in the model itself: a fight ends after 30 s with no shot or hit (E3). Downs, death and respawn are Gate 7 B2 and B4's. Fouls: none in the open world; a Gate 6 game's own rules apply inside it (F4).

**8. Minute one (C1).** Day 1, a back street. Three men of a street crew (grunts, with S1 and S2 pistols) step out between the player and his car.
- *Seen:* three drawn pistols and a parked sedan beside the player, its engine block toward the crew. *Heard:* a hammer cocked; the crew's leader shifts his weight (his tell, D5). *A line:* the leader, "Wrong street, pretty boy. Empty your pockets slow."
- *What the player can do:* aim and fire (the stare: firing first wins him the crew's reaction time, D5); or take cover behind the car (the engine block is Hard cover: their pistol rounds stop with a dull thud, A4); or holster and walk (D5).
- *First success inside 60 s:* one head hit from cover drops a grunt (Medium: 102, A2). With one man down of three the others' pressure is 3; the second man down makes it 6, and the last one breaks and runs (grunt break point 5, D3).
- *Visible failure:* the player fires at a man crouched behind a car door: sparks, the door dents, the man flinches and keeps firing (a service round stops at Soft cover). Or he stands in the open and is staggered and knocked off his aim (B5), and the screen's edge drains (D1).
- *Cheap start:* free: the player's own carried weapon (Gate 7 E), or a dropped pistol walked over. *Pull to come back:* the last man's dropped rifle, which the player's pistol rounds could not reach through the car door his own rounds just passed; and a bar's talk of a retired armoured-car guard who teaches "how to stand behind things" (field 17).

**9. Hour ten.** The player has learned: the three cover classes by their sound; which rounds pass which cover (A4); head hits; firing on the settle (B3); that a pinned NPC stops leaning out (D1) and that a crew breaks when enough of it is down (D3); the melee grammar's light-light-heavy and the parry on a mid window (C1, C3). He has two henchmen (grunts at $1k a day, F049), three Locker slots ($60,000) and a preset that issues S2 pistols, so they trust their weapons (+1 break point). He carries a hollow-point and an armour-piercing load and knows when to swap (Gate 26). He is chasing: tier 1 armour-weave ($25k, F112), soldier training for his henchmen ($50k each, F006), a first style master (Gate 70), and the duellists' names he has heard (field 17).

**10. Hour fifty (C2).** **Outcome measure: seconds to clear the Yard**, a paper benchmark (not a place). Three soldier-tier gunmen (150 Health, Aim 5, unarmoured, S3 service pistols) at 12, 18 and 25 m, each behind a car door (Soft cover) and leaning out to fire for 1.5 s of every 3 s, showing head and gun arm. The player starts behind an engine block (Hard cover) with the polymer striker service pistol WPN.HGN.0057 drawn (Medium, 17 shots, reload 1.6 s, settle 0.25 s, Gate 15 B), plain service ball. His pistol cannot pass the car doors (pen 1 against Soft 1, A4), so only heads and arms are targets: a head hit 102, an arm hit 20.4 (A2). Clear means the third man is down or has broken (D3).

**The skilled average, as working figures:** 3.5 hits a man (heads and arms mixed), so 10.5 hits; 55% of shots hit, so 19 shots; one shot every 0.35 s while a target is out, so 6.7 s of firing; one reload mid-fight (19 shots against 17), 1.6 s; and 5.7 s of waiting for the men to lean out. **Total 14.0 s.**

**Mastery skills, each measured alone against that average, each edge in seconds:**

| Skill | Kind | How it is measured | Edge |
| --- | --- | --- | --- |
| **1. Firing on the settle** | Input: a 250 ms window | Shots fired after the 0.25 s settle land on the aim point; early shots climb (B3). Hit rate 55% to 75%: 19 shots to 14; 5 shots × 0.35 s | **1.8 s** |
| **2. Zone choice** | Knowledge and decision | Knowing that two Medium head hits drop a soldier (102 × 2) and that an arm is worth taking only when the head is not out: 3.5 hits a man to 2.5; 3 hits fewer at 55% is 5.5 shots × 0.35 s | **1.9 s** |
| **3. The pressure read** | Knowledge and decision: a fact found by play | With two of three soldiers down, pressure is 6, one under their break point of 7 (D3). Three near misses round the last man pin him (+1, D1), he reaches 7 and breaks: the player does not wait out his last 3 s lean-out cycle; less 1.0 s for the three shots | **2.0 s** |
| **4. Reloading in the gap** | Input and count | Counting rounds and reloading while all three are behind cover, not when the slide locks with a head showing: the 1.6 s reload costs no exposure time | **1.6 s** |

**Summed skill edge: 7.3 s**, 52% of the average. The conversions are placeholders; whether they hold in play is a playtest target (D-48). Each skill is an input, a decision or a fact; none is a stat (strike every stat: four remain).

**What the best still learn at hour fifty:** each NPC crew's lean-out rhythm and pre-shot tell, which differ by faction and are learned only by fighting them; the masters' styles and the chains they change (Gate 70); the three duellists (field 17), whose tells each hide a second, later tell; bosses' hides and weaknesses (Gates 48, 49); and MI-041's tide clock, against which a duel is won by timing the Heavy to land as the spray falls on the other man.

**11. Progression.** Combat has no ladder of its own and no combat rating (Gate 7 B1: base ratings are person games' only). What moves the player is play and money through other gates' ladders:
- Gate 5 T5's counter ranks open better stock (S3 at Stranger, S4 and the rare melee G4 and G5 at Friend of the House, Gate 13 A1). Gate 5 G: Known at about 10 hours of play, Family at one counter at about 35, the same hours for every style. Real weeks to Known: casual (about 5 hours a week) 2 weeks, steady (10) 1 week, grinder (20) half a week. No real-time limit applies.
- Henchmen rise a tier by paid training (F006: $50k to soldier, $150k to specialist; Gate 7 C2), never by kills.
- Favourites (D4) come from three jobs, the Codex bonus (A1) from pages found, the Mk. ladder from Trial Cards (Gate 20), styles from masters (Gate 70).
- Nothing here moves a rank by spending (Gate 5 D: "Buying never moves a rank" except T6, T8 and T16).

### B3. The player's stake

**12. Customization.**

| What | Changes play or shows status | Range |
| --- | --- | --- |
| Parts (Gate 24) | Play: E1's six steps and A2's keys, stages 3 | ±3 per stat (Gate 24 A1); Gate 6 G's wear ±50% |
| Loads and Leans (Gate 26) | Play: stage 4 | Gate 26 A1 and A5's one-step gains and costs |
| Melee lean and notches (Gate 13, Gate 24 ED-496) | Play: Power against Pace (C4) | Half of one key's share |
| Locker presets, standing orders, which member gets which weapon (D3, D4) | Play: Aim ±2, break point ±1 or +2 | D2 and D3's numbers |
| Stance habits and the chains a style gives (C3, C5) | Play: skill only | No number moves |
| Skins, engraving, kill counts (Gate 25) | Status only: seen on the weapon in the hand, and in the Read (Gate 77); the tags of D5 are the one stated effect (ED-506) | No combat number |

**13. Stakes and failure.** Downs, death, drops, wake points and fees are Gate 7 B2 and B4's; this gate adds no cost of its own.
- *Against grunts and soldiers (street fights):* injuries (F3) that persist until treated ($5k to $50k at a back-alley clinic, Gate 7 B3); a dropped weapon left on the street; ammunition spent (Gate 26); Crime Level from noise (Gate 45).
- *Against specialists and veterans (crew jobs, raids, invasions):* henchmen who die are gone for good (Gate 7 C6), with the Locker weapon they held unless it is recovered (D4); issued weapons wear ×1.5 (D4) and lose maximum condition at every repair (Gate 6 E).
- *Against bosses (Gates 47 to 49):* Gate 7 B4's table ("henchmen who die are gone"; "a downed hunter loses the carried trophy parts").
- *Lost for good:* a henchman, a lost Locker weapon, the maximum condition a repair takes. *Won back through play:* recover a dropped weapon in the same fight; take a dead rival's weapon (Gate 23's drop rules); replace a henchman by hiring and training (Gate 7 C6).

**14. Money.**
- *Start:* free (the player's carried weapon, Gate 7 E; drops; fists).
- *To keep up:* ammunition (a box of 50 service rounds $59, Gate 26 E); repairs (30% of new, scaled, Gate 6 E); medkits $1k and trauma kits $5k (Gate 32 C4); henchman wages $1k to $10k per in-game day (F049); Locker slots $20,000 each (D4; new sink for Gate 92); armour-weave linings $25k to $400k (F112).
- *What combat pays:* nothing of its own. Fights are how jobs, raids, hunts and invasions pay (Gate 4 A's rows); dropped weapons sell on the fence ladder (Gate 23).
- *The big purchases:* a crew of four specialists ($150k training each, F006; $10k a day each, F049) with a Locker of S4 kit; tier 3 armour-weave for the player and the crew (F112, up to $400k each); a G5 Expert Marksman follower ($4M, Gate 7 C5). *Where shown off:* the crew walking with the player in matched kit and colours (the Read, Gate 77), and the Locker room at the base (Gate 89).

**15. Gear (C.8; C2.3).** Open-world combat has no C.8 bracket, so the bracket is one Gate 4 price band: the **arms street ladder's S3** ($2,000 to $7,999, ED-302, inside F080), for the weapon and for every part, each priced inside S3 or below, with loads at Gate 26's A2 band or below. The floor is the bare WPN.HGN.0057 on plain ball, as field 10 runs it. Other S3 pistols are not counted: rows that share a slot each win one fixed fact and lose another (ED-336), so they are choices, not a ladder. The best S3 kit on that pistol, against field 10's average:
- **Balance +3** (target grip ATT.GRP.0702 +2, compensator ATT.MUZ.0121 +1, light match trigger ATT.TRG.0801 +1, clamped at +3; all under $2,000): the kick −24%, so the average's early shots climb less: hit rate 55% to 60%, 19 shots to 17.5: **0.6 s**.
- **Hollow-point** (AMO.HGN.0012, $87 a box; `hit_step +1` against these unarmoured men): an arm hit is 27.6, so one head and two arms drop a man: 3.5 hits a man to 3.0, 1.5 hits fewer, 2.7 shots × 0.35 s: **1.0 s**.
- **Extended pistol magazine** (ATT.MAG.0901, $425; `shots_pct +50`): 25 rounds, so no reload in the Yard: **1.6 s**.

**Whole in-bracket kit gap: 3.2 s**, under the summed skill edge of 7.3 s (field 10). So skill decides once gear is comparable (P5). Armour is not counted: the Yard's men are unarmoured, and armour-weave starts at $25k (F112), above S3. Gate 6's competitions use Gate 6's own kit gap (F4).

**16. Anti-farming.**
- No combat rating, no experience: a kill pays nothing by itself.
- Drops give a weapon and its loaded rounds only (Gate 26 A3), sold on the fence ladder at used prices (Gate 23); fences' limits are Gate 23's.
- Every fight raises Crime Level by its noise (E2; Gate 45), so one street farmed turns hot.
- Favourites need three jobs, not three fights; kill counts take only adult hostile NPCs and bosses (Gate 25 ED-507).
- Copying recipes in the Locker makes nothing (D4).

### B4. The world around it

**17. People.** (Voice under D-70 and D-71: edged, distrustful, never a catchphrase.)

*Ignatius "Iggy" Pellbrook*, the cover teacher. Sixties, twenty years an armoured-car guard who lost two partners to men behind car doors and never forgave the car makers. He drinks where the guards drink and teaches for a favour, never for cash. Found by bar talk about "the guard who walked out of the Tuesday job" (Gate 11 B2). He teaches the three cover classes by knocking on them.
- "Hear that? Hollow. That's a coffin with a radio in it. Get behind the engine, dumbass."
- "Everybody aims at the head. Nobody aims at the guy reloading. Be the guy who notices."
- "I don't do lessons. I do one favour, you do one favour, and we both pretend we never met."

*The three duellists* (Gate 2 D field 17's ask: "Three named duellists, each with a tell and a grudge. Gate 27 names them"). Gate 70 places them in the duelling society; their tells are C3 and D5's kind.
- **Corisande Vell.** Forties, an heiress who duels to keep her family's name off court papers. *Tell:* she touches her collar before a feint, and before her real Heavy too, once you are good enough to need the second tell. *Grudge:* the society's doctor, who once refused to stitch her brother. "Darling, I've buried better shots than you. Twice, one of them." / "Honour is what poor men call stubbornness." / "Stand still. It's rude to die moving."
- **Absalom Strake.** Fifties, a disgraced harbour pilot who lost his licence and kept his pistols. *Tell:* he breathes out through his nose 0.4 s before he fires. *Grudge:* the Master of the Ground, who ruled against him once. "The judge cheats. Write that down." / "Wind's off the water. You didn't notice. I did." / "Fire whenever you like, son. I'll still be standing there."
- **Tobiah Quarrender.** Thirties, a fencing coach's son who never won a bout his father watched. *Tell:* his guard drops a hand's width before every lunge. *Grudge:* whoever holds the honour sabre. "Dad said I'd never draw first. Dad's dead." / "Parry that, you lucky bastard." / "I don't want your money. I want your sabre."

**18. Places** (requests to the map program, R-2, Gate 93). (1) Fight lines in every district with cover of all three classes within 15 m (cars, walls, planters, dumpsters, pillars), read by look and sound. (2) Harsh places for E4: sewers, storm drains and flooded tunnels; dry beaches; breaking surf; demolition sites. Most exist; the request is that their surfaces show wet or grit. (3) MI-041's courtyard as the map placed it; nothing new. No other venue: this is a system, not a place.

**19. Found, not marked (P7).** Iggy Pellbrook by bar talk (Gate 11 B2); the duellists through the duelling society (Gate 70) and its white-edged cards (Gate 2 D); masters by Gate 70's rules; the Locker at the player's own base. In a fight nothing is marked: no enemy outline, no hit marker, no damage number, no health bar, no arrow to cover (B2; P13). Cover classes, tells, harsh places and the tide clock are read from the world.

**20. Broadcast moments.** None: the combat model is not a competition (C0 j). Cues offered to Gate 74 for the competitions that use it (dojos, the duelling society, the Death Race): the parry and riposte replay; the posture-break finisher; a head hit through a leaned-out gap; the stare before a duel's first shot.

**21. Multiplayer (Gate 9).** One model in every world and every mode: solo, co-op (Gate 9 C), invasions (Gate 9 D4), raids (Gate 9 E) and feuds (Gate 9 F). Nothing scales by who is ahead (P13). Co-op guests' and invaders' weapons wear as at home. Friendly fire: a crew member's or co-op partner's hit does half harm and never takes a partner below 1 Health. A visitor's NPC backup (Gate 9 D4's Muscle Points) fights by D's tiers: a soldier is a soldier in any world.

**22. Links (R-4 g; for the cross-system table).**

| System | This side's rule | The gate that writes the other side |
| --- | --- | --- |
| Competition ratings and tricks | F4: Gate 6 ratings scale this model's harm in graded games; no rating or trick added | Gate 6 (passed) |
| Health, injuries, death, carrying | A2, F3, B7 | Gate 7 B2 to B4, D1 (passed) |
| Henchmen and followers | D2, D3 (XL-020) | Gate 7 C2, C5 (passed) |
| Invasions, co-op, raids, feuds | Field 21 | Gate 9 (passed) |
| `combat_stats` keys and ranges; `armour_value` | G1, A4 (XL-080) | Gate 10 (passed; Codes sheet at logging) |
| Weapons | G2 | Gates 13 to 22 (passed) |
| Frisks, drops, fences | Field 16 | Gate 23 (passed) |
| Parts, loads, Leans | E1, E2, A1 | Gates 24, 26 (passed) |
| Skins and tags | D5 | Gate 25 (ED-506) |
| Balance sheet; `more` tokens | A2 | Gate 28 |
| Chrome, EMP | F1 | Gates 29, 30, 31 |
| Consumables | F2 | Gate 32 (passed) |
| Stacking caps | F1 (XQ-111) | Gate 34 |
| Noise, Crime Level, police logs, knock-outs and arrests | E2, D4, A2 | Gate 45 |
| Boss hides, weaknesses, key kits | A3, A4 | Gates 47 to 49 |
| Vehicles and rigs | A3, B7 | Gates 63, 66 |
| Styles, masters, the duelling society, the duellists | C5, field 17 | Gate 70 |
| Broadcast cues | Field 20 | Gate 74 |
| The Read's tags | D5 | Gate 77 |
| Armour-weave rows | A4 | Gate 79 |
| Locker room, armory, Codex wall | D4, A1 | Gate 89 |
| Live weather | E4 | Gate 90 |
| Locker slot price | D4 | Gate 92 |
| Cover density, harsh surfaces | Field 18 | Gate 93 (map) |

**23. Era 1 (R-4 h).** Nothing: field 4. A proposal only (XQ-109).

### B5. Checks

**24. Limits (R-8).**
- *Minors:* never harmed or given any effect; a press with a minor first on the aim line fires nothing; areas pass them by (A3).
- *Stein Island:* nothing here places a fight there or touches Gill Bates.
- *Troop 66:* no scout is ever hurt (A3: knocked down by an area at most, up unhurt; ED-402's reading); scouts are never a crew squad, never in a standoff, never counted; the troop's arms are never offered or issued (Gate 13 (6); Gate 17).
- *Real-person parodies:* none; field 17's people are invented.
- *Nothing science-fictional in Era 1:* A3's sci-fi classes, F's chrome and Juice are Era 2 only (field 4).
- *Equal-opportunity satire, Real Deals straight:* the voices of field 17 roast the player and each other; no Real Deal is a joke here (P14).
- *The adult floor:* every combatant is an adult (A3; Gate 7 D1).

**25. No chores (C0 l).** No cleaning loop: wear is repaired in one action at a store or bay (Gate 6 E). The Locker issues by one press and presets (D4). Standing orders are one press. Recipes copy in one press. Every preparation (Locker presets, loads, parts) pays off in the next fight's numbers (fields 10, 15).

**26. Telemetry hooks** (placeholder; intended effect).
1. H by class 24, 34, 46, 100 (A2): a fight lasts seconds, not a minute.
2. Head ×3 (A2): aim beats spray.
3. pen against cover classes (A4): rifles earn their price through doors.
4. Settle 0.25 s and kick by class (B3): rhythm, not mash.
5. Break points 5 and 7 and the pinned +1 (D3): pressure wins fights.
6. Suppression 40 and 70, fall 25 a second (D1): fire and move.
7. Parry windows 100, 160, 240 ms (C3): weapon choice is a skill choice.
8. Posture 100, refill 20 a second (C3): heavies and blocks matter.
9. Locker slot $20,000 and issued wear ×1.5 (D4): crew arms as a sink.
10. Harsh-place add +25% (E4): a sealed kit is worth buying for the sewer job.

**27. Open questions.**

| ID | To | Question | Working assumption |
| --- | --- | --- | --- |
| XQ-109 | Story thread | May the story's Era 1 fights use this model's grounded core (harm, cover, handling, the four melee inputs), so the player's hands carry over to Day 1? | Proposal only. The sandbox runs nothing before Day 1 (Gate 8 A4); the story decides |
| XQ-110 | Rachel (with XQ-65, SB-074) | SB-074's failure curve (2% at 29% to 20% at 5%) or Gate 6 E's (2% per 10% below 30, 5% at 5%)? | Gate 6 E's, with SB-074's tells and timed clear (E3; XC-30) |
| XQ-111 | Gates 34 and 30; Gate 29 when it passes | Do F1's working bounds stand (chrome Health add +100; resist 50% with Juice; armour class 3 and pool 150 a zone; one immunity a part)? | Yes, until Gate 34 sets the stacking caps |

### B6. The paper walkthrough (S4)

**28. A new player's first fifteen minutes** (Day 1; the player carries his Era 1 revolver, WPN.HGN.0007, six shots, Gate 7 E).
1. **0:00.** A back street. Three men step out by his car (field 8). *Seen:* drawn pistols; *heard:* a hammer cocked; *line:* "Wrong street, pretty boy." The stare begins (3 s). *Decision:* fire, take cover, or holster. He fires first at the leader's chest: the leader's reaction time (1.0 − 0.21 = 0.79 s at Aim 3, D2) gives him that one shot free. Torso hit 34; the leader flinches.
2. **0:02.** The crew fires. He is hit in the arm by a Medium round (20.4) and the screen's edge drains (suppression 40). *Cue:* the car beside him; he presses Cover and snaps behind it. A round knocks dull on the engine block: Hard cover, nothing passes.
3. **0:05.** He leans out (Aim in cover) and fires fast, before the settle: the shots climb over a man's head. *Visible failure:* he sees them go high.
4. **0:09.** He waits a beat between shots and the next lands in a leaning man's head (102): the man drops. Pressure on the other two: 3.
5. **0:13.** Six shots gone; he reloads in the open (a swing-out cylinder, Gate 15 B) and takes another arm hit (limb harm 40.8 in this fight: a gunshot, shoulder, F3; his aim sways +40%).
6. **0:20.** He drops the leader with two torso hits. Pressure 6, over the grunts' 5: the last man falls back, then runs, dropping his pistol (D3).
7. **0:30.** No shot for 30 s: the fight ends. He walks over the dropped pistol (an S2 semi-automatic) and picks it up.
8. **0:35 to 3:00.** At the car, his shoulder injury shows as a strapped arm when bandaged; untreated it lasts 7 in-game days (Gate 7 B3). *Decision:* a back-alley clinic ($20k, a 10% infection roll) or live with the sway. He has $20k in his pocket and chooses the clinic, which a street vendor points him to.
9. **3:00 to 9:00.** At a bar near the clinic he hears talk of "the guard who walked out of the Tuesday job" and who still drinks at the docks (field 17's lead, Gate 11 B2). He buys a box of hollow-point at an arms counter ($87) after the clerk tells him "hits harder, stops at a wall."
10. **9:00 to 15:00.** A second scuffle at a gas station: a man behind a car door. His revolver rounds stop at the door (sparks, a dent): he remembers the engine block, moves to flank through a gap and takes the man's arm, then his head. *Next step:* find the old guard; he has seen what a door does to a pistol.

**29. An expert's session** (hour fifty; a crew job against a rival crew's warehouse; skills 1, 3 and 4 of field 10 and one customization from field 12).
1. **Customization (field 12).** At the Locker he issues the "Warehouse" preset: his four specialists draw carbines priced at or below S4 (their tier grade: break point +1), each with a sealed kit fitted because the approach is through a storm drain (E4: no harsh add). His own pistol is WPN.HGN.0057 with field 15's S3 build and an armour-piercing load (AMO.HGN.0015), because this crew wears tier 1 armour-weave: pen 1 + 1 = 2 against class 1, full harm to Health (A4).
2. **The approach.** Standing order Hold (+1 break point). Through the drain (rain overhead: one harsh place, but sealed).
3. **Contact.** Five soldiers behind crates (Soft cover) and a forklift (its engine block, Hard). He reads the crates' hollow knock: his AP rounds pass Soft cover (pen 2 against 1: half harm), the forklift stops them. He orders Push (−1) for 5 s to move two specialists to the crates' flank, then Hold.
4. **Skill 1, the settle.** From the drain mouth he fires on each 0.25 s settle (B3): two shots, two head hits (102 each) on a leaning soldier, down.
5. **Skill 3, the pressure read.** Three of five soldiers down: pressure 6. He puts three near misses past the fourth man's head behind the forklift (pinned, +1): pressure 7, the man falls back and does not fire for 10 s. The fifth, alone and suppressed by his specialists' carbines (+2), breaks and runs.
6. **Skill 4, reloading in the gap.** With both men down or behind cover, he reloads (25 rounds in the extended magazine; 6 left) while no head shows.
7. **A jam.** His pistol is at 24% condition (Gate 6 E: 2% × 0.6 = 1.2%, × 1.5 for Reliability −2 = 1.8% this fight); the slide grinds as it returns (Gate 15 B's tell). He taps and racks in time: cleared in 0.8 s.
8. **After.** One specialist has a leg gunshot (F3); the base med bay treats it at a quarter of the back-alley price (Gate 7 B3). A carbine dropped by the runner is recovered from the floor (D4), so nothing is logged. Issued wear this fight: ×1.5 (the cap), on 1% per fight.

---

## I. Decisions

| ID | Decision | Reason | Revisit |
| --- | --- | --- | --- |
| ED-520 | **The hit pipeline and the card stack** (A1): seven stages in order; flat seconds, then summed percentages, inside a stage; stages multiply; steps clamped at ±3 across parts and loads; the floors of A1 | One order of operations for every number Gates 24 and 26 move (Gate 26 a2 M-8 asked for an order) | Gate 28; Gate 34 |
| ED-521 | **Harm** (A2): H Light 24, Medium 34, Heavy 46, Massive 100; zones head ×3, torso ×1, arm ×0.6, leg ×0.7; fall-off to 50% at twice `range_m`; cones; whole-body blasts (2.5 × H); NPC down and death; every `more=PENDING:G27` read as this gate's tables | GP-01's open-world scale; ED-340's order; Gate 7 B2 and C2's Health | Gate 28 |
| ED-522 | **Damage classes and bodies** (A3): one rule for each of the 21 classes; effect times against plated armour, monsters, vehicles, Juice and the Tweakers (Sonic counts as a stun); the repeat rule; R-8 for aim, areas and counts | The asks of Gates 18 to 22; ED-385, ED-399, ED-402, ED-409 | Gates 45, 48, 49 |
| ED-523 | **Penetration, cover and armour** (A4): pen 0 to 3 by round class and melee action; cover Soft, Hard, Heavy; the pass rule; armour class and pool read from `armour_value` by F112's tier; flechettes read class 1 as 0; hide as cover | Gates 16, 17, 20's "Gate 27's rule" claims; Gate 10 UNI; Gate 26 A1 | Gate 79; Gates 48, 49 |
| ED-524 | **Gun handling** (B): key readings; sway, hip spread, group; kick and settle; fire modes and rates; flinch and stagger; heat; carry, car seats and doorways (ED-344's working design adopted); no hit markers, numbers or bars | The handling keys of Gates 14 to 22; ED-322, ED-341, ED-344, ED-368; P13 | Gate 28 |
| ED-525 | **The melee grammar** (C): C1's timings × tempo; chains; reach in metres; stance lines; parry windows 100, 160, 240 ms; posture and finishers; the melee card's Power and Pace keys with Gate 13's shares, lean and notch; harm 15 + 0.6 × Power; action as pen; MI-041's wet footing | SB-008; Gate 13 A1 to A3; ED-290 to ED-293, ED-496; GP-13 | Gate 70 |
| ED-526 | **Suppression, pressure and the break point** (D1, D3): near-miss values; pinned at 40, suppressed at 70; pressure in tenths of the squad down; break points grunt 5, soldier 7, specialist none while the leader stands, veteran none; SB-072's modifiers | Gate 7 C2; SB-072; GP-09 | Gate 28; XC-31 |
| ED-527 | **Aim, Health and the Crew Locker** (D2, D4): Aim 3, 5, 7, 9; aim error and reaction formulas; Expert Marksman G1 to G5 as Aim 5 to 9; the Locker's $20,000 slots, tier grades by street ladder band, Favourites, one ×1.5 wear cap with Hot loads, lost weapons, and the Locker holding and copying Gate 26's recipes | SB-072 with critics B's and C's Fix; Gate 7 C2, C5; Gate 26 a2 M-3 | Gates 89, 92 |
| ED-528 | **Steps, noise and harsh places** (E1, E2, E4): Gate 24's six steps placed in stage 3; Gate 26's keys in stage 4; noise: `noise_step` clamped at one class, extra steps as `nse +1`, percentages added and clamped −60% to +45%; harsh places listed, +25% or +50% wear, `harsh=Sealed` removes it, one ×1.5 cap | Gate 26 a2 M-8; Gate 24 a2 M-4 and ED-500; Gate 6 G | Gates 45, 90 |
| ED-529 | **Failure in a fight** (E3): a fight's limits; Gate 6 E's curve per fight; Gate 20's `fail_pct`; the tell 0.5 s before; clearing by each family's input; SB-074 carried as a working assumption with its curve replaced by Gate 6 E's | Gate 6 E; Gate 15 ED-328; SB-074 (split; XQ-65); Gate 24 a2 M-6 | Rachel (XQ-110; XC-30) |
| ED-530 | **The standoff** (D5): when it starts, the 3 s stare, one 10% roll per tag (ED-506), the 0.4 s pre-shot tell, holstering | Gate 25 ED-506's ask | Gate 77 |
| ED-531 | **The interface and the people** (F, field 17): F1's plug-in keys and working bounds; Gate 29's EMP and tell placeholders confirmed; Gate 32's effects placed; limb harm 40 and torso thresholds mapped onto Gate 7 B3's rows; Gate 6 competitions run on this model scaled by their ratings; the three duellists named for Gate 70 | Gates 7, 29, 32; Gate 2 D field 17 | Gates 30, 31, 34 (XQ-111); Gate 70 |

## J. Questions

XQ-109 to XQ-111 are field 27's table. No other question is raised.

## K. The register (S3)

- **XG rows.** Gate 27 owns no XG row. A script read the owner columns of Gate 1 B and Gate 12 C: no row names 27 as an owning gate (the matches were "12:27Z" times and "XQ-27"). So S3 has nothing to mark, and that is recorded for the logging step.
- **GP rows** (Gate 12 G): GP-01 (an open-world scale: A, B, G), GP-09 (arming the crew: D2 to D4), GP-13 (melee as a grammar: C), each answered here.
- **Cross-system table:** XL-020 (henchman tiers, Health, Aim and break points, weapon slots inside D1: D2, D3, D4, B7) and XL-080 (`combat_stats` keys and ranges for weapons, armour and ammo: G1, A2, A4, E1) are written on this side. Field 22's rows are new links for the table.

## L. Conflicts and asks to other gates

**Conflicts logged** (appended to `../working/conflict_register.md`):
- **XC-30.** SB-074's failure curve against Gate 6 E's (E3).
- **XC-31.** Gate 7 C2's break fractions, refined by suppression (D3).

**Asks this gate answers** (each "Gate 27" line found by searching `gates/` and the idea ledger):

| Gate and line | Ask | Answered in |
| --- | --- | --- |
| Gate 2 D field 17 | Name three duellists | Field 17 |
| Gate 7 B2, C2, C5 | Armour and chrome add to Health; Health, Aim, break point as numbers; Expert Marksman's Aim | A4, F1; D2, D3 |
| Gate 10 B3, UNI | `combat_stats` keys; `armour_value` | G1; A4 |
| Gate 13 A1, A2, A3; ED-291, ED-292, ED-299 | The melee card's keys and totals; the grammar's timings; reach and action | C1 to C4 |
| Gate 14 ED-303; Gate 15 ED-322, ED-328 | Keys; `modes`; tells and jam clearing | B1, B4; E3 |
| Gate 16 ED-332, ED-340, ED-341, ED-344 | Harm per hit class; recoil; cover; the car-seat rule | A2; B3; A4; B7 |
| Gate 17 ED-351, ED-368 | Harm, cover, suppression, heat; `modes` and follow-up | A2, A4, D1, B6; B4 |
| Gate 18 (Links; ED-359) | Harm, blast fall-off, cover, the R-8 rule for blasts | A2, A4, A3 |
| Gate 19 (Links; ED-384, ED-385) | Harm; knock-down and sleep times; the grammar reading `card`, `lean`, `parry`, `tempo`; R-8 | A2, A3, C |
| Gate 20 (Links; ED-399, ED-402) | Harm; penetration; blind, stun and flight times; whether the Stun immunities cover Sonic | A2, A4, A3 |
| Gate 21 (Links; ED-409) | Harm; freeze, shrink, blank, float and riot times against bodies | A3 |
| Gate 22 (Links; ED-422) | Harm; pin, rewind and turn times against bodies | A3; G1 |
| Gate 24 A1, A2, ED-458; ED-500 (a2 M-4) | Steps as model numbers; harsh-place wear and its owner | E1; E4 |
| Gate 25 ED-506, ED-507, A (hunter teams) | Whether a standoff exists; kill counts; hunter teams use ordinary NPC combat | D5; A3; D2 (hunter teams fight at soldier tier unless Gate 25 names another) |
| Gate 26 A1 (`pen`, hide, `more`); a2 M-3, M-8 | Hide as cover; harm; the Locker's recipes; the noise stack | A4; A2; D4; E2 |
| Gate 29 (reach, tells, ED-245) | Ordnance reach and tells; EMP times | F1 |
| Gate 32 field 22 | Combat keys for resistance, sprint, stamina, sway | F1, F2 |
| SB-072 (ledger: Gate 27) | The Crew Locker | D4 |
| SB-074 (ledger: Gate 27) | Failure in the combat model | E3 |

**Asks to other gates** (for their authors; nothing here edits them):
- **Gate 10 (logging):** add G1's keys and A4's `armour_value` reading to the Codes sheet.
- **Gate 28:** run the balance sheet on A2 and A4's numbers; rewrite `more=PENDING:G27` as `more=G27` on every row at logging.
- **Gates 30, 31, 34:** values for F1's keys; armour above tier 3 and on other zones; the stacking caps (XQ-111).
- **Gate 45:** read E2's radii for alert and Crime Level; what the police log of a lost Locker weapon does (D4); arrests of knocked-out adults (A2).
- **Gates 48 and 49:** each boss's hide cover class and any weakness that changes A3's body rules.
- **Gate 70:** place the three duellists; write styles inside C5's rule.
- **Gate 74:** field 20's cues.
- **Gate 77:** the tags read in D5.
- **Gate 79:** UNI.ARW rows' `armour_value` by A4's tier table.
- **Gate 89:** the Locker room (D4) and the Codex wall's per-page choice (A1).
- **Gate 90:** the rain and storm states E4 reads.
- **Gate 92:** the Locker slot ($20,000) as a new sink.
- **Gate 93:** field 18's requests.
- **Story thread:** XQ-109. **Rachel:** XQ-110 (with XQ-65).

---

## Record (author's self-check, 10 December 2026)

### Criterion (1): S1, the Gate 2 template in full
Section H holds fields 1 to 29 in Gate 2's order, each with content; field 20 is "none" with its reason (not a competition) and cues; field 23 points to field 4 with the reason (Gate 8 A4). **Field 10's C2 test, as Gate 2 C2 writes it:** (1) four mastery skills, each an input, a decision or a fact found by play, none a stat; (2) each measured (a 250 ms settle window; the two-head-hit fact; the break point 7 and the pinned +1; a round count); (3) one outcome measure (seconds to clear the Yard), each edge converted into it with the conversion shown, summed once (7.3 s), against field 15's whole in-bracket kit gap converted the same way (3.2 s), with the bracket named (one Gate 4 price band, the street ladder's S3, because C.8 sets none); (4) field 9 names what hour ten chases and field 10 what the best still learn at hour fifty. **Field 8's C1 test:** each minute-one action has a seen, heard or spoken cue; the verb is three inputs; a first success comes inside 60 s; failure is visible (sparks on a car door, a stagger); the start is free; a next step is named (the old guard, the dropped rifle).

### Criterion (2): S2, precise enough to build and tune
Every rule is a number or a table: harm and zones (A2), every damage class (A3), penetration, cover and armour (A4), handling (B), melee timings in ms (C1 to C3), the melee card formula (C4), suppression, pressure and break points (D1 to D3), Aim formulas (D2), the Locker (D4), the standoff (D5), the step table, the noise order and the wear cap (E), failure chances and clearing (E3), and the interface keys with bounds (F1). The card stack (A1) gives the order of operations, with a worked example; E2 gives the noise stack with four worked cases. Field 26 names ten numbers to tune first.

### Criterion (3): S3, owned XG rows covered
None owned (K: a script over Gate 1 B's and Gate 12 C's owner columns). GP-01, GP-09 and GP-13, and XL-020 and XL-080, are answered (K).

### Criterion (4): S4, the paper walkthrough
Field 28 (a new player's first fifteen minutes, step by step with cues and decisions) and field 29 (an expert's session showing field 10's skills 1, 3 and 4, and the Locker preset and the AP load from field 12). The walkthroughs' numbers were checked against A2, D2, D3, E3 and F3 by hand: Aim 3's reaction 0.79 s; two arm hits 40.8 make a limb injury; three torso hits of 34 drop a grunt; 2 of 3 grunts down is pressure 6; 24% condition with Reliability −2 is 1.8%.

### Criterion (5): every weapon family's handling in the model's terms
G1 reads every one of the 75 keys a script found in Gates 13 to 22's rows; none is unreadable, so no conflict entry was needed and no row changed (ED-316). G2 gives one line for each of the 94 families and sub-families (Gate 13: 12; 14: 10; 15: 5; 16: 7; 17: 11; 18: 14; 19: 13; 20: 10; 21: 8; 22: 4), counted against each gate's own family table.

### C0
- **(a) Depth.** Minute one (field 8), hour ten (9), hour fifty (10), customization (12), stakes (13), money (14), links (22), Era 1 (23), each as a rule, a control, a number or a named item.
- **(b) Canon.** No passed gate is contradicted without an entry: XC-30 (SB-074's curve against Gate 6 E) and XC-31 (Gate 7 C2's break fractions refined) are logged. Gate 7's injuries, Health and death rules are used as written; Gate 8 A4 holds (no Era 1 system).
- **(c) Era.** Field 4 gives every GDD item's DOC-04 19.4 row and era (97, 108, 123, 131, 132, 71, 77; from the 9 Dec export, pending under R-9). Nothing above the line is in Era 1.
- **(d) Numbers.** Health (Gate 7 B2, C2), wages (F049), training (F006), armour-weave (F112), medkits (Gate 32 C4), ammunition and part prices (Gates 24, 26 rows) are the passed gates' figures. The Locker slot ($20,000) is SB-072's placeholder with no Gate 4 row, sent to Gate 92 as a new sink. Each figure of this gate is stated once; the sums of fields 10 and 15 were checked by hand.
- **(e) Originality.** New names (field 1) are working names for Gate 3's screen; no real product, model, maker, person or catchphrase is used. The type at Gate 20 is "rocket-bullet" (its own word), and SB-008's "Knight Plate" is quoted as the GDD's term only.
- **(f) Limits.** R-8: field 24 and A3's aim, area and count rules.
- **(g) Ideas.** SB-008 (carried), SB-072 (carried, with its Fixes), SB-074 (split; carried as a working assumption, changed in one place, never held: ED-289's lesson), MI-041 (carried). SB-063 (declined) considered and recorded. No other SB or MI idea names Gate 27 (a script over the ledger's "Where it lands" column and Gate 1 E). The map ledger's "Gates 26, 27, 71" lines are the map program's own gates, not this one.
- **(h) Proposals.** SB-074 (Rachel, XQ-65, XQ-110), the Era 1 proposal (story thread, XQ-109) and F1's bounds (Gate 34, XQ-111) are marked as working, not decided.
- **(i) Stands.** No passed gate is edited. Gate 25 is cited by ED-506 and ED-507 only (both unchanged at Gate 25 version 3, passed, ED-536). Gate 29 is parked and cited as such. Sources are at their current versions; DOC-04 rows are marked pending.
- **(j) Feel and presentation.** Field 5 (MD-03's souls-like feel for invasions and feuds; GDD Section 8's dojo line). Not a competition, so no broadcast list; cues offered (field 20).
- **(k) Troop 66.** XQ-11's answer (ED-011): no scout is hurt, counted, recruited or armed (A3, field 24).
- **(l) No chores.** Field 25.

### Lessons from the critics of Gates 23 to 26, applied
- **Citations.** Sections are cited by letter (checked to exist in each file by script); quoted lines are copied from the files read.
- **Stats void on the rows they name.** Every part and load named in fields 10, 15, 28 and 29 fits the row it is used on (`applies_to` and calibre checked): GRP.0702 (HGN RV, SA), MUZ.0121 and MAG.0901 (HGN SA, SX, MP), TRG.0801 (HGN SA), AMO.HGN.0012 and 0015 (service rounds) on WPN.HGN.0057 (SA, service).
- **No rating Gate 6 lacks.** Nothing here is paid in a rating; Gate 6's ratings act only inside Gate 6 games (F4).
- **No rank moved by spending** (Gate 5 D): field 11.
- **Field 10's C2 test** is run as Gate 2 C2 writes it (Criterion 1).
- **One figure per number.** Each number lives in one section; others point to it.
- **No real names or looks; no map markers** (fields 1, 19; B2).
- **A split idea carried, not held** (SB-074, E3).
