# Gate 18: Launchers, explosives, flame and heavy weapons *(catalogue)* (version 1)

> **Placeholders (program R-10).** Every price, time, range, blast radius, rate and percentage in this gate is a tuning placeholder, marked once here. Each figure is still consistent: one price per item everywhere, and every band, tier and claim in E checked by script against the rows in D.

**Owns.** Every row of family `WPN.EXP` (Gate 10 A2: "EXP launchers, explosives, flame and heavy (18)"), in the serial block it claims, **WPN.EXP.0001 to 0999** (Gate 10 A1; ED-357). The block covers:
- rocket launchers, including the GDD's arsenal-prep RPGs and shoulder-fired missiles under XO-13's wording;
- grenade launchers, including the underbarrel launcher (filed here by A2's order, ED-358), recoilless rifles, mortars and flamethrowers;
- hand grenades, mines and demolition charges, including the GDD's pink soap demolition putty;
- harpoon guns, both the plain ones and GDD Section 6's explosive harpoons, which are C.14 boss keys (ED-213); and the Lab Coat liquid-nitrogen cannon, also a key;
- every vehicle, boat, helicopter, turret and base mount that Gate 17's ED-353 sends here, and the vehicle-only weapons;
- the war-rig weapons and their rack fills for GDD Section 8's Death Race and Cradle Carnage. These are the contents of Gate 66's graded hardpoints and racks.

There are 67 rows, serials 0001 to 0134 with gaps by sub-family (A1 allows gaps to group a line). The gate also owns:
- each family's handling table (the Phase 2 rule);
- the ordnance price rule for Section 8's "every rack" (ED-361; acceptance 5);
- the readings of the heavy and key ladders it uses (ED-360, ED-362);
- the store-rank doors for these families (ED-364);
- the open-world rule for placed explosives (ED-365);
- MI-133's schematic route for heavy and emplacement weapons (ED-366).

**Does not own.**
- **Troop 66.** The troop's arsenal and anything it holds: its table-turrets, the warehouse loader and the merit badges. None has a row in any catalogue, and none is ever offered (Gate 10 E4; XG-036; XG-122; ED-350).
- **Gate 66's rig parts.** The war rig's graded slot parts: weapon hardpoints (RIG.HPT), ammo racks (RIG.AMR), armour, the ram, hull cover and the crane-dropped ammo crates. Gate 66 lists this gate's rig weapons in RIG `mounts`.
- **Gate 68's mech.** The Tomorrow-Man's hardpoints and their engineering trade-offs. The one scavenged cannon pod is filed here (0112) because GDD Section 8 and XO-13 name it as a weapon. The railgun, plasma projector, pile-bunker and the anchor and chain are Gate 68's or Gate 21's.
- **The story's own kit.** The Dark Stalker's EMP mine and harpoon coil.
- **Gate 21.** Faction gimmicks, such as 2 Fast 2 Familia's harpooning of 18-wheelers, the twin-flamethrower walkers and the Copper Tweakers' transformer harpoons (XG-115).
- **Gate 19.** Less-lethal items, net guns, shock nets, tranquillisers, flare guns, tools and improvised weapons. Stun, irritant and smoke grenades are filed here, because A2 names EXP before LSL (ED-358).
- **Gate 26.** Rockets, launcher grenades, mortar bombs, fuel, spears, harpoon heads, nitrogen charges and belts (AMO.EXP and AMO.HVY), and how they are carried.
- **Gate 27.** Harm values, blast fall-off and the cover rule (`combat_stats` harm keys).
- **Other gates.** BOS `key_kit` (Gate 48). Makers and the arms counters' names (Gate 23). Clamps, sights and shrouds (Gate 24). Finishes (Gate 25). Web markups (Gate 92). Base traps and defence places (Gate 89). Which doors a charge opens (Gate 37). The MI-171 bomb casing, which is a trophy (Gate 53; ED-366).

**Read for this gate (10 December 2026, branch era2-program):**
- **Program and brief.** `01_roadmap.md` (C0, K1 to K4, the Phase 2 preamble, entries 13 to 28 and 66 to 71); `00_program.md` (R-8, R-10); `working/author_brief_g18.md`.
- **The template and earlier catalogues.** Gate 14 (the template) and `reviews/gate-14/findings_a1.md` (M-1 to M-18). Gates 15 and 16 (passed) for `modes` (ED-322, ED-341) and their prices. Gate 17 (in revision) for ED-345 to ED-354. `reviews/gate-17/findings_a1.md` does not exist: its hand-back was lost (ED-356), so Gate 17 a1's minors are taken from the brief's list. `reviews/gate-13/findings_a1.md` and `findings_a2.md`, R-1 in each.
- **Foundation gates.**
  - Gate 10: A1, A2, B1 to B5, C, E1 to E4.
  - Gate 6: A, B, C.6, D.2, D.7, D.9, E, G.
  - Gate 4: A, the F register (F001 to F005, F070, F080, F088, F089) and J8.
  - Gate 5 T5; Gate 7 D1 and D2; Gate 8 C.
  - Gate 12: C (XG-021, XG-036, XG-040, XG-042, XG-063, XG-064, XG-087, XG-092, XG-115, XG-122) and G (GP-01, GP-02, GP-10, GP-12, GP-14, GP-15).
  - Gate 1 C and E; the Gate 2 addendum.
  - Gate 3: A2, A4, A5, E2, F, XO-13, XO-31.
- **Logs.** `04_decisions_log.md` (ED-011, ED-213, ED-299 to ED-356); `CROSS_THREAD_QUESTIONS.md` (XQ-11, XQ-65, XQ-79 to XQ-81).
- **Ideas.**
  - `working/sandbox_idea_ledger.md` and `working/ideas_session2.md`: SB-001, SB-063, SB-064, SB-073, SB-074 and SB-075, each with every critic line.
  - Appendix D: SB-001 family 11.
  - `sources/map/map_idea_ledger.md`: MI-133 and MI-171 with every critic line, MD-13, MI-050, MI-053 and MI-121.
- **GDD and story.** GDD v2.12 (pdftotext):
  - Section 5's Bolt Club;
  - Section 6;
  - Section 7's arsenal prep;
  - Section 8's Cradle Carnage, Uncle Slag's contract and the mech hardpoint table;
  - Appendix C (C.3 turrets, C.12's minibar, C.14).

  DOC-04 19.4 rows 76 to 146 (export of 9 Dec, marked pending under R-9).

---

## A. Coverage list by family (K2)

The list covers:
- the roadmap's deliverable;
- SB-001 family 11 ("Launchers and heavy: RPG-pattern, recoilless, grenade launchers, mortar, the harpoon gun, the flamethrower");
- the GDD's named items;
- the mounts Gate 17 sends here.

Each family is listed with its rows. `family_class` (ext) carries the sub-family code. Every family named here has rows, and every row's family is named here (script check, Record).

| Code | Sub-family | Roadmap or source item | Rows |
| --- | --- | --- | --- |
| RL | Rocket launchers | "Rocket ... launchers" (roadmap); "RPG-pattern" (SB-001 family 11); Section 7's "RPGs/rocket launchers" and shoulder-fired surface-to-air missiles (XO-13: "surplus shoulder-fired missiles") | 0001 1940s shoulder rocket tube; 0002 single-use folding tube; 0003 reloadable rocket-propelled grenade launcher; 0004 guided anti-armour launcher; 0005 surplus anti-aircraft missile launcher |
| GL | Grenade launchers | "Grenade launchers" (roadmap; SB-001); the GDD's Latin Town enclave ("defend your grand staircase with an underbarrel grenade launcher") | 0011 break-open; 0012 underbarrel; 0013 six-shot revolving; 0014 automatic on tripod; 0015 pump |
| RC | Recoilless rifles | "Recoilless rifles" (roadmap); "recoilless" (SB-001); MI-133's "recoilless gun" | 0021 1940s shoulder; 0022 tripod (MI-133); 0023 1970s reloadable |
| MO | Mortars | "Mortars" (roadmap); "mortar" (SB-001); MI-133's "mortars" | 0031 light hand-held; 0032 medium on bipod; 0033 heavy on carriage (MI-133) |
| FL | Flamethrowers | "Flamethrowers" (roadmap); "the flamethrower" (SB-001); Section 7's "pressurized flamethrower" | 0041 1940s backpack; 0042 lightweight; 0043 four-tube incendiary rockets |
| GR | Hand grenades | "Grenades" (roadmap); C.12's minibar grenades (Gate 46 may stock these rows) | 0051 segmented fragmentation; 0052 smooth fragmentation; 0053 stick; 0054 offensive blast; 0055 incendiary; 0056 smoke; 0057 stun; 0058 irritant gas; 0059 adhesive; 0060 bottle firebomb |
| MN | Mines | "Mines" (roadmap) | 0061 pressure blast; 0062 directional; 0063 anti-vehicle; 0064 bounding; 0065 limpet |
| DC | Demolition charges | "Demolition charges (including the GDD's pink-soap putty)" (roadmap); Section 7's "blow the vault seals" | 0071 dynamite; 0072 plastic remote block; 0073 shaped breaching; 0074 satchel; 0075 thermite; 0076 pink soap putty; 0077 ignition-wired vehicle charge |
| HG | Harpoon guns | "Harpoon guns (Section 6)" (roadmap); "the harpoon gun" (SB-001); Section 6's "explosive harpoons" (C.14 keys) | 0081 band speargun; 0082 pneumatic speargun; 0083 plain deck harpoon cannon; 0084 Tier II key shoulder harpoon gun; 0085 Tier III key deck harpoon cannon |
| NC | Nitrogen cannon (C.14 key) | Section 6 and C.14's "Lab Coat liquid-nitrogen cannon" for the Blob (the Slurry, XO-31) | 0091 |
| MT | Mounts | "Mounted ... weapons" (roadmap); Section 7's "heavy machine gun bolted directly onto the pickup bed"; MI-133's "pedestal machine gun" and "disappearing turret"; Gate 17 ED-353 | 0101 pickup-bed pedestal; 0102 boat pintle; 0103 helicopter door mount; 0104 disappearing base turret (MI-133); 0105 coast-battery pedestal (MI-133) |
| VW | Vehicle weapons | "Vehicle weapons" (roadmap); "the vehicle-only autocannon" (Gate 17 A); XO-13's "twin 30 mm rotary cannons"; the GDD's depth-charge mortar (Section 8's mech table) | 0111 vehicle autocannon; 0112 twin 30 mm rotary pod (scavenged); 0113 depth-charge mortar; 0114 vehicle flame projector |
| RW | Rig weapons | "Death Race, Cradle Carnage" (roadmap); Section 8's twin hood guns, cupolas, Homing Hellfires (XO-13: "guided missiles"), unguided rockets, Ricochet Bombs, Remote C4 (both cleared, Gate 3 F) and shotgun broadsides | 0121 twin hood heavy MGs; 0122 roof cupola heavy MG; 0123 guided missile pod; 0124 unguided rocket pod; 0125 ricochet bomb chute; 0126 remote charge layer; 0127 broadside shotgun battery |
| RF | Rack fills | Section 8's "every rack ... must be bought upfront with physical cash from your safe" (acceptance 5) | 0131 guided missiles (four); 0132 unguided rockets (twelve); 0133 ricochet bombs (eight); 0134 remote charges (six) |

**Gate 17's mounts, named (ED-353; ED-363).** Each of these Gate 17 guns stays its own row and is fitted to a mount row:
- **0081** (1910s water-cooled MG on tripod): 0101, 0102 and 0105.
- **0083** (1960s general-purpose MG): 0101, 0102, 0103 and 0105.
- **0091** (1870s crank gun): on a boat only through 0102, with its carriage lashed to the deck.
- **0092** (1930s heavy MG on tripod): 0101, 0102, 0104 and 0105. It is also the pattern of the rig's hood guns and cupola (0121, 0122).
- **0093** (electric rotary): 0103 and 0104.
- **0082** (1940s high-rate belt-fed): the helicopter door mount 0103.
- **The punt gun (Gate 17 0061)** keeps its own bow fitting (Gate 17 ED-353) and needs no mount row.

Gate 18's own tripod weapons (0014, 0022) take the same mounts, as `applies_to` lists.

**Not offered (R-8; XG-036, XG-122; ED-350).**
- Troop 66's table-turrets, its loader and its badges have no row.
- No row looks like them.
- No row can be taken from, dropped by, won from or traded with the troop.

**Not a row.**
- **MI-171's coreless bomb casing.** It is inert, so it is a trophy (TRP, Gate 53), pending Rachel's veto under MD-13 (ED-366). The bomber's tail guns are wreckage, not weapons.
- **"Hot-dog vendors deal frag grenades" (DOC-04 19.4 row 78).** This is the story's Era 1 world. The grenades they deal are the GR kinds above; no vendor row is written.

**Gaps.** The serials left free inside each sub-family's block on purpose (A1 gaps) are:
- 0006 to 0010, 0016 to 0020, 0024 to 0030, 0034 to 0040 and 0044 to 0050;
- 0066 to 0070, 0078 to 0080, 0086 to 0090, 0092 to 0100 and 0106 to 0110;
- 0115 to 0120, 0128 to 0130, and 0135 onward.

**Types with no row, named for Gate 28's gap check (Gate 14 a1 M-11).**
- The rifle grenade fired from a muzzle cup.
- The multi-shot drum grenade launcher.
- The wire-guided anti-tank launcher, whose role 0004 covers.
- The bangalore-style tube charge.
- Sea mines, which are Gate 62 or 68's if a water circuit needs them.
- The anti-aircraft autocannon on a trailer.

Each pattern here has one row. Gate 28 decides whether any type needs a second pattern under ED-006.

---

## B. Handling, per family (the Phase 2 rule)

Times are game values in seconds at full condition, before the Codex bonus. Every number is a working value for Gate 27 to tune.

**The keys.** The rows use Gate 14's keys (ED-303), Gate 15's `modes` (ED-322, as Gate 16 ED-341 and Gate 17 ED-351 use it), and the keys this gate adds (ED-359):
- **Reload** is one round, a clip, a belt, a fuel tank or a dewar.
- **Ready** is the time from carried to firing. For a thrown or placed item, it is drawn to thrown, or the held input that sets it down.
- **`blast_m`** is the radius in metres inside which the row hits at its `hit_class`. For the directional mine it is the reach of its fan.
- **`fuse_s`** is the arming or fuse time:
  - fired rounds arm after it and bounce as duds inside that distance (B);
  - a timed grenade goes off after it;
  - a mine arms that many seconds after it is placed.
- **`damage_class`** names what the hit does: Blast, Fragment, Penetrator, Fire, Cold, Line (a held harpoon line), Pierce, Shot, Smoke, Stun or Irritant. Gate 27 turns these into harm.
- **`trigger`** is how a placed or thrown item goes off.
- **`fuel_s`** is the seconds of stream per tank.
- **`heat_s` and `cool_s`** are the seconds a rig weapon fires before it must cool, and the cooling time. A `heat_s` of 0 means it cools after every volley.
- **Mount keys.** `arc_deg` is the traverse, `cover_pct` the cover the mount gives its gunner, and `fit_min` the in-game minutes to fit it at a base or bay.

**Codex (SB-001 family 11).** Completing the family's pages cuts reload by 5%, or ready for thrown and placed items. Pages exist for RL, GL, RC, MO, FL, HG, NC, GR, MN, DC and VW. MT, RW and RF have none, because they are fittings and rig parts (ED-357).

**Sights and markers (P5, P13).** No arc, impact point or blast ring is drawn on screen. Ranges are read off sights and dials on the weapon itself. Guided rows give a rising tone from the sight unit, never a marker.

**Wear tells.** Below 30% condition each wearing family shows one tell before a failure can roll (Gate 6 E). The tells are SB-074's mechanic, which is split and waiting on Rachel (XQ-65). They are written here as working design pending that ruling, as Gates 16 and 17 do. Consumables (GR, MN, DC, RF, and 0002) carry no wear and no tell.

The spans below are the rows' own minima and maxima (script, Record; Gate 14 a1 M-12).

| Code | Reload | Ready | Range (m) | Blast (m); fuse (s) | Noise | Handling model: how it feels, what skill it rewards | Tell below 30% (pending XQ-65) | Economy and era |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RL | 4.5 to 8.0 (0002: none, the tube is spent) | 1.3 to 2.5 | 150 to 3,000 | 2.5 to 4; 0.3 to 0.8 | Very loud | **Fire.** One shot, then a long reload. A back-blast cone 6 m behind the tube hits anyone standing in it (Gate 27). Inside its arming time the round bounces as a dud, so point-blank shots fail. **Guided rows.** The two guided rows need the aim held on the target: 2 s on a vehicle or boat (0004), or 2.5 s on an aircraft or drone (0005). Meanwhile the sight unit's tone rises; then the missile flies itself. **Skill rewarded.** Picking the one target worth a rocket, and where to stand | The sight unit rattles in its clips | $2.35k to $44k (tier 0 to 1). Rounds are AMO.EXP (Gate 26). Grounded; Era 1 the story's |
| GL | 2.2 to 8.0 | 0.7 to 6.0 (0014's tripod) | 300 to 1,500 | 5; 0.15 to 0.2 | Loud to Very loud | **Fire.** Lobbed fire: a grenade flies a high arc that the player learns from the leaf sight's marks, and it arms 12 m out (16 m for 0014). The break-open and underbarrel guns load one at a time. The pump fires four and the revolver six, 0.5 to 0.8 s apart. The automatic fires 32 from its tripod or a mount. **Skill rewarded.** Judging distance and dropping a grenade behind cover | The breech sticks open after a shot | $1.45k to $52k (tier 0 to 1). Grounded |
| RC | 4.0 to 7.0 | 1.4 to 8.0 (0022's tripod) | 450 to 1,100 | 2 to 4; 0.3 | Very loud | **Fire.** A flat, fast shot with an 8 m back-blast cone. From standing, the shoulder guns sway twice as much as from prone or kneeling. 0022 fires its spotting rifle first: where the marked round strikes, the main round goes. 0023 takes four kinds of round (Gate 26). Its penetrator rounds go through vehicles and brick (Gate 27). **Skill rewarded.** Setting up the shot, and the spotting round's rhythm | The vent coughs smoke before the shot | $6.95k to $31k (tier 0 to 1). Grounded |
| MO | 2.0 to 4.0 | 2.5 to 10.0 (set-up) | 800 to 7,000 | 7 to 16; 0.5 | Loud to Very loud | **Fire.** Indirect fire: no sight line is needed. The range comes from the tube's bubble (0031) or a range drum (0032, 0033). A round lands about 1 s per 250 m of range after the drop. The player walks rounds onto a target by the splashes. Nothing can be fired under 70 m (0031) or 100 m (0032, 0033). **Skill rewarded.** Reading range off the map and the land, and walking rounds in | The baseplate slips a degree after each round | $4.35k to $67k (tier 0 to 1). Grounded |
| FL | 7.0 to 9.0 (tank swap) | 0.9 to 1.6 | 25 to 35 (stream); 200 (0043's rockets) | 0043: 6; 0.3 | Loud to Very loud | **Fire.** A held stream for 8 to 10 s per tank. It lights what it touches and leaves burning pools for 8 s that block a doorway or a street. 0043 fires four incendiary rockets 0.6 s apart. A Heavy hit on 0041's tanks ruptures them 1 time in 10 (Gate 27). **Skill rewarded.** Closing the distance, and closing ground to others | The igniter sputters before it lights | $8.15k to $17.9k (tier 0). Grounded |
| GR | none (one use) | 0.7 to 1.5 | 15 to 45 (throw) | 3 to 12; 0 to 5 | Low to Very loud | **Throw.** Hold to throw further, up to the row's range, and release. Timed grenades can be cooked: held after the pin, the fuse shortens, and held for the full fuse a grenade goes off in the hand. Grenades bounce and roll. The bottle firebomb bursts on impact. Four ride on the belt. **Skill rewarded.** Timing the fuse and the bounce | None (consumable) | $25 to $270 (tier 0). Grounded |
| MN | none (one use) | 2.0 to 4.0 (set down) | placed | 3 to 25; arms 5 to 30 | Very loud | **Place.** A held input to set it down. The mine arms after `fuse_s` and then waits for its trigger: pressure, tripwire, remote (300 m) or timer. A mine left in the open world disarms (ED-365). No mine harms a minor or a Troop 66 scout (R-8). **Skill rewarded.** Reading the route a pursuer or a convoy will take | None (consumable) | $165 to $720 (tier 0). Grounded |
| DC | none (one use) | 1.5 to 8.0 (set down) | 20 (0071's throw) or placed | 1 to 12; 0.5 to 10 | Low to Very loud | **Place.** Set it on a door, a seal, a hinge or a vehicle, step clear, and set it off by timer, lit fuse, remote or the vehicle's ignition. The shaped charge's blast goes through the surface; thermite burns quietly through a hinge in 15 s. Gate 37 sets which doors each opens. **Skill rewarded.** Planning the entry and the timing | None (consumable) | Free (the putty, found) to $1.68k (tier 0). Grounded; the putty is the GDD's (XG-040) |
| HG | 3.0 to 20 | 0.5 to 2.0 | 8 to 90 | Keys: 2 to 4; 1.5 | Silent to Very loud | **Fire.** One shot. A hit holds the target on a line: 150 m on the plain deck cannon and 400 m on the Tier III key, so the boat tows the target or is towed. The spearguns work under water and out of it. On a boss whose `key_kit` lists it, a key's head bursts 1.5 s after it holds, a finishing hit; on anything else it is a plain line harpoon gun. **Skill rewarded.** Closing in, and holding the line while the target fights | The line reel drags | $395 to $16.1k street; $188k and $715k keys (ED-362). Grounded; the keys are Era 2 safari only |
| NC | 12 (dewar swap) | 1.2 | 20 | none (Cold stream) | Loud | **Fire.** A held stream for 15 s that freezes what it touches; a frozen target shatters at the next heavy hit (GDD Section 8's "freeze-to-shatter"). On the Slurry it is the finishing hit (C.14). Its charge comes only from MI-050's tank farm (MI-053). **Skill rewarded.** Holding the stream on one spot while the boss moves | Frost creeps along the hose seams | $182k key (ED-362). Era 2 safari only |
| MT | none | 1.0 to 2.0 (to the gun) | the gun's own | none | the gun's own | **Fit.** A mount takes a gun row (`applies_to`) and holds it with no sway and no carry cost. The gunner is a henchman, a crew member or the player, never the driver or the pilot. Arcs run 180° to 360°, and the gunner gets 0% to 90% cover. Fitting takes 10 to 60 in-game minutes at a base or bay. **Skill rewarded.** Crew roles: who drives and who shoots | The cradle binds at one point of its turn | $2.75k to $71k (tier 0 to 1). Grounded; 0104 and 0105 come through MI-133's schematics |
| VW | 6 to 30 | 1.0 to 2.0 | 50 to 2,500 | 1 to 15; 0.1 to 3 | Loud to Very loud | **Fire.** Fitted to a roster class (Gate 7 D2) and fired from a gunner's seat. The autocannon fires 100 rounds through light armour. The depth-charge mortar throws a charge 40 to 120 m that bursts at a dialled depth of 5 to 60 m. The flame projector fires 60 s of stream from a trunk tank. The scavenged rotary pod is the mech's only (Gate 68). **Skill rewarded.** Driving for the gunner's angle | The feed stutters for a beat | $118k to $620k (tier 2 to 3). Grounded, except 0112 (Era 2, XG-064) |
| RW | none (fills from the rack) | 0.3 to 1.5 | 10 to 700 | 3 to 6; 0.2 to 3 | Very loud | **Fire.** Rig weapons on Gate 66's hardpoints. The hood guns and the broadside are fixed, and the driver aims the rig; the cupola turns under the co-pilot. Guns fire 8 to 10 s and then cool 4 to 5 s; the broadside cools 3 s after every volley (the GDD's heat rationing). The missile, rocket, bomb and charge pods fire only what their rack fill holds (RF). **Skill rewarded.** Rationing rounds and heat, and choosing when to spend a fill | The heat lamp on the dash flickers | $415k to $860k (tier 3, J8's floor). Era 2 Death Race only (XG-063) |
| RF | none | none (in the rack) | the pod's own | 3 to 6; 0.2 to 3 | the pod's own | **Load.** Bought before the event and racked at the base. The only refill during an event is the crane-dropped crates (Gate 66). A fill left racked carries to the next event (ED-361). **Skill rewarded.** Deciding before the event what the safe can pay for | None (consumable) | $5.15k to $14.6k (tier 0). Era 2 Death Race only |

**Carry costs on foot (Gate 7 D1; ED-364).** Every on-foot carry value in D names the D1 place it uses and that place's cost:
- **Medium on the sling:** no cost.
- **Heavy on the sling:** sprint −10% while slung, which is D1's one-duffel cost.
- **Heavy in both hands:** no other weapon and sprint −25% (D1's two-duffel row); it is set down to fire.
- **The heavy mortar:** wheeled walking only (D1's heaviest row), or towed.
- **The flamethrowers:** take the backpack and the sling, at −25% (0041) or −10% (0042).
- **The nitrogen cannon:** takes the backpack and the sling, at −25%.
- **Mounted rows:** never carried on foot.

**Depth (C0 a), for the whole family.**
- **Minute one.** Pick up a $95 grenade or a $2.35k folding rocket tube and it works with no tuition: pull, throw; extend, aim, fire.
- **Hour ten.** The player has learned these lessons:
  - A rocket needs 6 m clear behind it.
  - A launcher grenade fired at a wall 5 m away bounces off as a dud.
  - A mortar walks its rounds onto a rooftop no rifle can see.
  - A flamethrower holds a doorway for 8 s.
  - A cooked grenade gives an enemy no time to throw it back.
  - The arms counter's Known and Regular ranks open the launchers, mines and charges (ED-364).
- **Hour fifty.**
  - The guided launchers, the tripod grenade launcher and the vehicle weapons sit behind Friend of the House.
  - MI-133's batteries have given up their schematics for the heavy mortar, the tripod recoilless rifle, the pedestal and the disappearing turret (ED-366).
  - The Quarry Lodge sells the harpoon and nitrogen keys for the bosses met (SB-073).
  - A war rig carries two of the RW pods, with fills bought from the safe before every event (ED-361).
- **Customization.** ST, KY and VW rows take SB-003 Bench parts (Gate 24): sights, the underbarrel clamp and shrouds. They also take SB-004 finishes (Gate 25). Rig weapons take Gate 66's armour and welds.
- **Stakes.**
  - Failures below 30% (Gate 6 E).
  - A back-blast in a closed room.
  - A grenade cooked too long.
  - A placed mine the player forgets on their own route.
  - A rig cubed without hull cover takes its racked fills with it (F070).
  - Very loud shots carry furthest (Gates 27 and 45 read `noise`).
- **Money.** Free (the putty) to $860k (the guided missile pod), all under F080. Rack fills are $5.15k to $14.6k an event. Keys are $182k to $715k.
- **Links.** Gate 6 (slots, wear), Gate 10 (schema, `key_kit`, RIG `mounts`), Gates 14 to 17 (shared ladders), Gate 19, Gate 21, Gates 23 to 28, Gate 37 (which doors), Gate 45 (noise), Gates 47 to 49 (hunts), Gate 53 (trophies), Gate 66 (rigs), Gate 68 (the mech), Gate 89 (bases).
- **Era 1.**
  - The grounded launchers, grenades, mines, charges, flamethrowers, mounts and plain harpoons are the story's (XG-092), as ordinary weapons with no Codex (SB-001).
  - The keys are Era 2 safari only (XG-042: Era 1 Nothing).
  - The rig weapons and fills are the Death Race's (XG-063: Era 1 Nothing).
  - The rotary pod is the mech's (XG-064).
  - The putty is the Fist Club's (XG-040: Era 1 Nothing).

---

## C. Row classes and the field map (K1)

Each row has one **class**, which sets most of its fields. No row fills a Gate 6 competition slot, so every row is G0, with its tier set by its price (Gate 10 B3). The merged graded-slot checks of ED-316 and ED-336 are therefore not triggered (ED-358).
- **ST, street:** a reusable weapon carried or towed on foot. It is priced on Gate 14's street ladder (ED-302) below $18,750 (tier 0), or on the heavy street ladder above it (ED-346 as read by ED-360; tier 1 or 2).
- **OR, ordnance:** a single-use item: a thrown grenade, a placed mine or charge, or the single-use rocket tube. It is consumable and priced on the street ladder.
- **KY, key:** a C.14 boss key (ED-213). It has no points, no slot and no trick. It is priced in the key bands (ED-362) and sold at the Quarry Lodge against a Sign (SB-073).
- **MT, mount:** a fitting that takes a gun row (`applies_to`) on a vehicle, boat, helicopter or base. It is not a weapon itself.
- **VW, vehicle weapon:** a weapon fitted to a roster class or the mech, never carried on foot. It is priced on the heavy ladder.
- **RW, rig weapon:** fitted to a war rig's weapon hardpoint (RIG.HPT, Gate 66). The hardpoint is the graded part that gives Firepower; this row is what it fires (Gate 6 D.2). It is priced at J8's tier-3 floor or above.
- **RF, rack fill:** the consumable load of an RW pod, racked in RIG.AMR (Gate 66) and paid in cash before each event (ED-361).

**Field map.** Every Gate 10 field, in Gate 10's order (B2, B3, then WPN's `ext`), and where each row's value comes from. "Row" means the row table (D).

A script expanded all 67 rows through this map. Every one of Gate 10's 45 B2 and B3 fields and 11 ext keys resolves to one value or one token on every row. D has 17 cells per row with none empty. No `PENDING` sits in a field Gate 18 owns (K1, Record).

| Field | ST | OR | KY | MT | VW | RW | RF |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `id`, `name`, `price`, `price_ref`, `rarity`, `art_brief`, `notes`, `tier`, `combat_stats`, `wear_per_use`, `max_loss_per_repair`, `carry`, `applies_to`, `era_2`; ext `family_class`, `period`, `action` | Row | Row | Row | Row | Row | Row | Row |
| `kind`; `catalogue`; `family` | Item; WPN; EXP | same | same | same | same | same | same |
| `line` | Own ID | Own ID | Own ID | Own ID | Own ID | Own ID | Own ID |
| `name_check` | Working: named by kind (Gate 3 A2) | same; 0076 the GDD's name (XS-01) | same; 0091 the GDD's name, "Lab Coat liquid-nitrogen cannon" (XS-01; XO-31 open, XQ-83) | same | same; 0112 XO-13's wording | same; "ricochet bomb" and "remote charge" are generic (Gate 3 F); "Homing Hellfires" is not used (XO-13: "guided missiles") | same |
| `maker` | PENDING:G23 | PENDING:G23; NONE for 0060 (handmade) and 0076 (found) | PENDING:G23 | PENDING:G23 | PENDING:G23; NONE for 0112 (scavenged, of no house) | NONE (rig-built, Gate 66) | PENDING:G23 |
| `owner_gate` | 18 | 18 | 18 | 18 | 18 | 18 | 18 |
| `xg_rows` | XG-092; XG-087 | XG-092; XG-087; 0076 XG-040; XG-087 | XG-042; XG-092; XG-087 | XG-092; XG-087 | XG-092; XG-087; 0112 XG-064; XG-087 | XG-063; XG-021; XG-087 | XG-063; XG-021; XG-087 |
| `idea_refs` | SB-001; SB-003; SB-004 (0022, 0033 add MI-133) | SB-001 | SB-073; SB-001; SB-003; SB-004 | NONE (0104, 0105: MI-133) | SB-001; SB-003; SB-004 | NONE | NONE |
| `grade` | G0 | G0 | G0 | G0 | G0 | G0 | G0 |
| `era_1` | The story's (XG-092) | The story's (XG-092); 0076 Nothing (XG-040) | Nothing (XG-042) | The story's (XG-092) | The story's (XG-092); 0112 Nothing (XG-064) | Nothing (XG-063) | Nothing (XG-063) |
| `use_door` | NONE | NONE | Each hunt Found (Gate 8 XG-042): the key works on a boss once that hunt is open | NONE | NONE | NONE (the Death Race's door is `era_2`) | NONE |
| `doc04_row` | NONE | NONE; 0076 96 | 100 | NONE | NONE; 0112 122 | 121 | 121 |
| `source` | Store; Steal (0081, 0082: Store; Web; Steal) | Store; Drop; Steal; 0076 Find | Store (against a Sign) | Store | Store; Steal; 0112 Find; Steal | Store | Store |
| `store` | PENDING:G23 (the arms counters) | PENDING:G23; 0076 NONE | The Quarry Lodge (working, SB-073; Gate 17 ED-348) | PENDING:G23 | PENDING:G23; 0112 NONE | Slag Bros Armoury (Gate 1 C; cleared, Gate 3) | Slag Bros Armoury |
| `sold_where` | Counter; 0081, 0082 Both | Counter; 0076 None | Counter | Counter | Counter; 0112 None | Counter | Counter |
| `web_markup` | PENDING:G92 for 0081, 0082; else NONE | NONE | NONE | NONE | NONE | NONE | NONE |
| `delivery` | Hand; Base for web orders of 0081, 0082 and for 0033 and 0083 (too heavy to hand over) | Hand; 0076 NONE | Hand; 0085 Base (bow-mounted) | Base | Base; 0112 NONE | Base (the base that garages the rig, Gate 66) | Base (racked at the rig's base before the event) |
| `cash` | Any cash | Any cash | Any cash | Any cash | Any cash | Any cash (physical, from the safe; paid upfront, no credit: ED-361) | Any cash (physical, from the safe; paid upfront, no credit: ED-361) |
| `resale` | Store-new 70%; Fence ladder | Never sold (consumable) | Store-new 70%; Fence ladder | Store-new 70%; Fence ladder | Store-new 70%; Fence ladder; 0112 Fence ladder | Parts 40% (Gate 4 I1) | Never sold (consumable) |
| `status` | Draft | Draft | Draft | Draft | Draft | Draft | Draft |
| `game` | NONE | NONE | NONE (a key feeds no Kit Rating, Gate 6 D.7) | NONE | NONE | DRC | DRC |
| `slot` | NONE | NONE | NONE | NONE | NONE | NONE (RIG.HPT fills D.2's weapon hardpoint slot) | NONE (RIG.AMR fills the ammo-rack slot) |
| `rating_points`; `spread` | NONE; NONE | same | same | same | same | same (the hardpoint's Firepower 50 is Gate 66's) | same |
| `trick` | NONE | NONE | NONE (a key is not a trick, Gate 6 C.6) | NONE | NONE | NONE | NONE |
| `max_condition` | 100 | NONE (consumable) | 100 | 100 | 100 | 100 | NONE (consumable) |
| `repair` | Store; Bay | Replace | Store; Bay | Store; Bay | Store; Bay | Store; Bay (Slag Bros Armoury's bay; paid in cash like the GDD's "boiler-plate repairs", Gate 66) | Replace |
| `consumable` | No | Yes | No | No | No | No | Yes |
| `upkeep` | NONE | NONE | NONE | NONE | NONE | NONE (the rig's hull cover, F070, is Gate 66's) | NONE |
| `provenance` | Yes | No | Yes | No | Yes | Yes | No |
| ext `calibre_class` | By sub-family (below) | By sub-family | By sub-family | NONE (the gun's own) | By row (below) | By row (below) | NONE (the fill is the round) |
| ext `reach_class`; `mk_stage`; `obtained_how`; `certification`; `rumour_chain`; `curse`; `relocation` | NONE (reach classes are SB-008's melee classes; the rest are Gates 20 to 22's) | NONE | NONE (the Lodge's rumours are Gate 11's engine, not a legend's chain) | NONE | NONE | NONE | NONE |

**`calibre_class` by sub-family or row.** There is one AMO family per WPN family (ED-304), and Gate 26 names the classes.

| Code | `calibre_class` |
| --- | --- |
| RL | AMO.EXP (rocket; 0004 and 0005 guided missile); 0002 NONE (sealed: the tube is the round) |
| GL | AMO.EXP (launcher grenade) |
| RC | AMO.EXP (recoilless round) |
| MO | AMO.EXP (mortar bomb) |
| FL | AMO.EXP (fuel); 0043 AMO.EXP (incendiary rocket clip) |
| GR, MN, DC | NONE (the item is the round) |
| HG | AMO.EXP (spear for 0081, 0082; harpoon for 0083; explosive harpoon head for 0084, 0085) |
| NC | AMO.EXP (nitrogen charge) |
| VW | 0111 AMO.EXP (autocannon belt); 0112 AMO.EXP (30 mm drum); 0113 AMO.EXP (depth charge); 0114 AMO.EXP (fuel) |
| RW | 0121, 0122 AMO.HVY (heavy machine-gun belt, Gate 17's); 0127 AMO.HVY (shell); 0123 to 0126 NONE (their loads are RF rows 0131 to 0134) |

---

## D. The rows

The columns follow Gate 10's order for the fields that vary by row. Grade and tier are shown as "G / tier"; every row is G0, with its tier set by price (Gate 10 B3).

**`combat_stats`.** It holds ED-359's keys. `hit_class` (Light, Medium, Heavy, Massive) orders hits for Gate 27, which sets the harm values (`more=PENDING:G27`). Mount rows carry no harm key, because the gun they take carries it. `modes` is Semi, Semi/Auto or Auto (ED-322); a single-shot launcher's Semi is one shot per press.

**`price_ref`.** It names the ladder and band; E gives every band.

**`era_2`.** It names the door. For store rows that is D1 at the arms counter's rank (Gate 8 B3; Gate 5 T5; ED-364).

| id | name | class | family_class | price (price_ref) | rarity | period | action | art_brief | notes | G / tier | combat_stats | wear_per_use | mlpr | carry | applies_to | era_2 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| WPN.EXP.0001 | Shoulder rocket tube, 1940s pattern | ST | RL | $4.15k (Gate 14 street ladder S3 (ED-302, under F080)) | Uncommon | 1940s to 1950s | Single shot, rocket, rear-loaded | Long open steel tube with a shoulder rest, a wire-frame sight and a small blast shield | Back-blast cone 6 m behind the tube (B). A second input pair loads the rocket | G0 / 0 | reload_s=6;ready_s=1.5;range_m=150;noise=Very loud;hit_class=Massive;damage_class=Blast;blast_m=3.5;fuse_s=0.3;shots=1;modes=Semi;more=PENDING:G27 | 1% per fight | 3 | Medium; sling (the one long gun, Gate 7 D1): no cost to move | NONE | D1 at the arms counter's Regular rank (Gate 5 T5; ED-364) |
| WPN.EXP.0002 | Single-use folding rocket tube, 1960s pattern | OR | RL | $2.35k (Gate 14 street ladder S3 (ED-302, under F080)) | Common | 1960s to today | Single shot, disposable tube | Telescoping olive tube with a pop-up sight, dropped after the shot | Extend, aim, fire, drop: the tube is spent (consumable). The lowest price of any rocket launcher in the gate | G0 / 0 | ready_s=1.4;range_m=200;noise=Very loud;hit_class=Massive;damage_class=Blast;blast_m=3;fuse_s=0.3;trigger=Impact;shots=1;modes=Semi;more=PENDING:G27 | NONE | NONE | Medium; sling (the one long gun, Gate 7 D1): no cost to move | NONE | D1 at the arms counter's Known rank (Gate 5 T5; ED-364) |
| WPN.EXP.0003 | Reloadable rocket-propelled grenade launcher, 1960s pattern | ST | RL | $5.45k (Gate 14 street ladder S3 (ED-302, under F080)) | Common | 1960s to today | Single shot, muzzle-loaded rocket grenade | Wood-shrouded tube, a bulbous warhead sitting out of the muzzle, an optical sight | Back-blast cone 6 m (B). The warhead rides outside the tube, so a reload is one input | G0 / 0 | reload_s=4.5;ready_s=1.3;range_m=200;noise=Very loud;hit_class=Massive;damage_class=Blast;blast_m=4;fuse_s=0.3;shots=1;modes=Semi;more=PENDING:G27 | 1% per fight | 4 | Medium; sling (the one long gun, Gate 7 D1): no cost to move | NONE | D1 at the arms counter's Regular rank (Gate 5 T5; ED-364) |
| WPN.EXP.0004 | Guided anti-armour missile launcher, today | ST | RL | $44k (Heavy street ladder H1 (ED-346 as read by ED-360, under F080)) | Rare | 2000s to today | Single shot, guided missile; reusable sight unit | Squat sealed tube clipped to a boxy thermal sight unit, carried on a strap | Hold the aim on a vehicle or boat for 2 s and the sight unit's tone rises (a sound from the unit, never a marker); the missile then flies to that vehicle. Against people it flies straight. Back-blast cone 6 m | G0 / 1 | reload_s=7;ready_s=2.2;range_m=1200;noise=Very loud;hit_class=Massive;damage_class=Penetrator;blast_m=2.5;fuse_s=0.5;shots=1;modes=Semi;more=PENDING:G27 | 1% per fight | 2 | Heavy; sling (the one long gun): sprint −10% while slung (D1's one-duffel cost) | NONE | D1 at the arms counter's Friend of the House rank (Gate 5 T5; ED-364) |
| WPN.EXP.0005 | Surplus shoulder-fired anti-aircraft missile launcher, 1980s pattern | ST | RL | $36k (Heavy street ladder H1 (ED-346 as read by ED-360, under F080)) | Rare | 1980s to today | Single shot, heat-seeking missile | Slim tube with a fold-out antenna frame and a grip-stock battery | Locks only on aircraft and drones (a 2.5 s rising tone from the grip-stock); it cannot be fired at a ground target. The GDD's arsenal-prep missiles under XO-13's wording | G0 / 1 | reload_s=8;ready_s=2.5;range_m=3000;noise=Very loud;hit_class=Massive;damage_class=Blast;blast_m=3;fuse_s=0.8;shots=1;modes=Semi;more=PENDING:G27 | 1% per fight | 3 | Heavy; sling (the one long gun): sprint −10% while slung (D1's one-duffel cost) | NONE | D1 at the arms counter's Friend of the House rank (Gate 5 T5; ED-364) |
| WPN.EXP.0011 | Single-shot break-open grenade launcher, 1960s pattern | ST | GL | $3.35k (Gate 14 street ladder S3 (ED-302, under F080)) | Common | 1960s to today | Single shot, break-open | Stubby fat-barrelled single shot with a folding leaf sight | The grenade arms 0.15 s out (about 12 m); inside that it bounces as a dud (B) | G0 / 0 | reload_s=2.2;ready_s=0.7;range_m=350;noise=Loud;hit_class=Heavy;damage_class=Fragment;blast_m=5;fuse_s=0.15;shots=1;modes=Semi;more=PENDING:G27 | 1% per fight | 3 | Medium; sling (the one long gun, Gate 7 D1): no cost to move | NONE | D1 at the arms counter's Known rank (Gate 5 T5; ED-364) |
| WPN.EXP.0012 | Underbarrel grenade launcher | ST | GL | $1.45k (Gate 14 street ladder S2 (ED-302, under F080)) | Common | 1960s to today | Single shot, slide-open, under a rifle | Short tube clamped under a rifle's fore-end, with its own trigger | Fits under a Gate 16 rifle (applies_to); Gate 24 writes the clamp. Rides on its rifle and takes no carry place of its own. Filed here by Gate 10 A2's order (WPN before ATT; ED-358) | G0 / 0 | reload_s=2.6;ready_s=0.9;range_m=300;noise=Loud;hit_class=Heavy;damage_class=Fragment;blast_m=5;fuse_s=0.15;shots=1;modes=Semi;more=PENDING:G27 | 1% per fight | 4 | Light; on its rifle (the rifle's sling place): no cost to move | WPN.RFL (Gate 16 rifles with an underbarrel rail; Gate 24 lists them) | D1 at the arms counter's Known rank (Gate 5 T5; ED-364) |
| WPN.EXP.0013 | Six-shot revolving grenade launcher, 1980s pattern | ST | GL | $9.3k (Gate 14 street ladder S4 (ED-302, under F080)) | Uncommon | 1980s to today | Semi-automatic, revolving cylinder | Big spring-wound six-round cylinder, folding stock, reflex sight | Six as fast as the trigger, 0.5 s apart; reloads one chamber at a time (1 s each) | G0 / 0 | reload_s=6;ready_s=0.9;range_m=375;noise=Loud;hit_class=Heavy;damage_class=Fragment;blast_m=5;fuse_s=0.15;shots=6;modes=Semi;more=PENDING:G27 | 1% per fight | 3 | Heavy; sling (the one long gun): sprint −10% while slung (D1's one-duffel cost) | NONE | D1 at the arms counter's Regular rank (Gate 5 T5; ED-364) |
| WPN.EXP.0014 | Automatic grenade launcher on tripod, 1960s pattern | ST | GL | $52k (Heavy street ladder H1 (ED-346 as read by ED-360, under F080)) | Rare | 1960s to today | Automatic, belt | Squat box receiver on a low tripod, a belt can of fat grenades on its side | Fires only from its tripod (6 s to set up) or a mount (0101, 0102, 0104, 0105). A 32-round belt (Gate 26) | G0 / 1 | reload_s=8;ready_s=6;range_m=1500;noise=Very loud;hit_class=Heavy;damage_class=Fragment;blast_m=5;fuse_s=0.2;shots=32;modes=Auto;more=PENDING:G27 | 1% per fight | 2 | Heavy; both hands (D1's two-duffel row): no other weapon, sprint −25%; set down to fire | NONE | D1 at the arms counter's Friend of the House rank (Gate 5 T5; ED-364) |
| WPN.EXP.0015 | Pump-action grenade launcher, 1960s pattern | ST | GL | $6.35k (Gate 14 street ladder S3 (ED-302, under F080)) | Uncommon | 1960s to 1970s | Pump, tube magazine | Long pump gun with a fat barrel and a three-round tube under it | Three in the tube and one chambered; the pump between shots takes 0.8 s | G0 / 0 | reload_s=4.5;ready_s=0.8;range_m=350;noise=Loud;hit_class=Heavy;damage_class=Fragment;blast_m=5;fuse_s=0.15;shots=4;modes=Semi;more=PENDING:G27 | 1% per fight | 3 | Medium; sling (the one long gun, Gate 7 D1): no cost to move | NONE | D1 at the arms counter's Regular rank (Gate 5 T5; ED-364) |
| WPN.EXP.0021 | Shoulder recoilless rifle, 1940s pattern | ST | RC | $6.95k (Gate 14 street ladder S3 (ED-302, under F080)) | Uncommon | 1940s to 1950s | Single shot, breech-loaded, vented | Long thin rifled tube with a flared vent at the back and a folding monopod | Fired prone or kneeling; from standing the sway doubles. Back-blast cone 8 m | G0 / 0 | reload_s=5;ready_s=1.8;range_m=450;noise=Very loud;hit_class=Massive;damage_class=Penetrator;blast_m=2;fuse_s=0.3;shots=1;modes=Semi;more=PENDING:G27 | 1% per fight | 3 | Heavy; sling (the one long gun): sprint −10% while slung (D1's one-duffel cost) | NONE | D1 at the arms counter's Regular rank (Gate 5 T5; ED-364) |
| WPN.EXP.0022 | Recoilless rifle on tripod, 1950s pattern | ST | RC | $31k (Heavy street ladder H1 (ED-346 as read by ED-360, under F080)) | Rare | 1950s to 1980s | Single shot, breech-loaded, with spotting rifle | Very long tube on a low tripod, a small spotting rifle along its top | Fire the spotting rifle first: where its marked round strikes, the main round goes (B). From its tripod (8 s) or a mount (0101, 0102, 0105). Schematic found at MI-133's batteries, then built at the counter (ED-366) | G0 / 1 | reload_s=7;ready_s=8;range_m=1100;noise=Very loud;hit_class=Massive;damage_class=Penetrator;blast_m=3;fuse_s=0.3;shots=1;modes=Semi;more=PENDING:G27 | 1% per fight | 2 | Heavy; both hands (D1's two-duffel row): no other weapon, sprint −25%; set down to fire | NONE | Found: an MI-133 schematic, then D1 at the arms counter's Friend of the House rank (ED-366) |
| WPN.EXP.0023 | Reloadable shoulder recoilless gun, 1970s pattern | ST | RC | $13.3k (Gate 14 street ladder S4 (ED-302, under F080)) | Rare | 1970s to today | Single shot, hinged breech, multi-role | Thick tube with a hinged breech, twin grips and a forward handle | Takes four round kinds (Gate 26): blast, penetrator, smoke and flare. Back-blast cone 8 m | G0 / 0 | reload_s=4;ready_s=1.4;range_m=700;noise=Very loud;hit_class=Massive;damage_class=Blast;blast_m=4;fuse_s=0.3;shots=1;modes=Semi;more=PENDING:G27 | 1% per fight | 2 | Heavy; sling (the one long gun): sprint −10% while slung (D1's one-duffel cost) | NONE | D1 at the arms counter's Regular rank (Gate 5 T5; ED-364) |
| WPN.EXP.0031 | Light commando mortar, hand-held, 1940s pattern | ST | MO | $4.35k (Gate 14 street ladder S3 (ED-302, under F080)) | Uncommon | 1940s to today | Single shot, drop-fired, hand-held | Short tube with a small spade baseplate and a carry strap, no bipod | Held at an angle by hand; the range comes from the tilt, read on the bubble on the tube. 70 to 800 m; no fire under 70 m | G0 / 0 | reload_s=2;ready_s=2.5;range_m=800;noise=Loud;hit_class=Heavy;damage_class=Fragment;blast_m=7;fuse_s=0.5;shots=1;modes=Semi;more=PENDING:G27 | 1% per fight | 3 | Medium; sling (the one long gun, Gate 7 D1): no cost to move | NONE | D1 at the arms counter's Known rank (Gate 5 T5; ED-364) |
| WPN.EXP.0032 | Medium mortar with baseplate and bipod | ST | MO | $11.6k (Gate 14 street ladder S4 (ED-302, under F080)) | Uncommon | 1940s to today | Single shot, drop-fired, bipod | Tube on a bipod with a round baseplate and a range drum | Set up 5 s; turn the range drum and drop rounds; walk them onto the target by the splashes (B). 100 to 3,500 m | G0 / 0 | reload_s=2.5;ready_s=5;range_m=3500;noise=Very loud;hit_class=Heavy;damage_class=Fragment;blast_m=10;fuse_s=0.5;shots=1;modes=Semi;more=PENDING:G27 | 1% per fight | 2 | Heavy; both hands (D1's two-duffel row): no other weapon, sprint −25%; set down to fire | NONE | D1 at the arms counter's Regular rank (Gate 5 T5; ED-364) |
| WPN.EXP.0033 | Heavy mortar on wheeled carriage, 1940s pattern | ST | MO | $67k (Heavy street ladder H1 (ED-346 as read by ED-360, under F080)) | Rare | 1940s to 1990s | Single shot, drop-fired, carriage | A huge tube folded onto a two-wheel carriage with a tow eye | Towed behind a vehicle; 10 s to unlimber. Schematic found at MI-133's batteries, then built at the counter (ED-366) | G0 / 1 | reload_s=4;ready_s=10;range_m=7000;noise=Very loud;hit_class=Massive;damage_class=Blast;blast_m=16;fuse_s=0.5;shots=1;modes=Semi;more=PENDING:G27 | 1% per fight | 2 | Heavy; both hands, walking only, to wheel it (D1's heaviest row); on the road it is towed by a Heavy / SUV / Utility vehicle or bigger (D2) | NONE | Found: an MI-133 schematic, then D1 at the arms counter's Friend of the House rank (ED-366) |
| WPN.EXP.0041 | Backpack flamethrower, 1940s pattern | ST | FL | $8.15k (Gate 14 street ladder S4 (ED-302, under F080)) | Uncommon | 1940s to 1960s | Pressurised stream, two fuel tanks | Twin steel tanks on a back frame, a hose to a long wand with an igniter | The GDD's arsenal-prep flamethrower (Section 7). Stream to 25 m; burning pools last 8 s; a Heavy hit on the tanks ruptures them 1 time in 10 (Gate 27) | G0 / 0 | reload_s=9;ready_s=1.2;range_m=25;noise=Loud;hit_class=Massive;damage_class=Fire;fuel_s=10;modes=Auto;more=PENDING:G27 | 1% per fight | 3 | Heavy; backpack (the tanks fill it) and sling (the wand is the long gun): sprint −25% (D1's two-duffel cost) | NONE | D1 at the arms counter's Regular rank (Gate 5 T5; ED-364) |
| WPN.EXP.0042 | Lightweight backpack flamethrower, 1970s pattern | ST | FL | $15.2k (Gate 14 street ladder S4 (ED-302, under F080)) | Rare | 1970s to today | Pressurised stream, single tank | One slim tank on a frame, a short wand with a pistol grip | Stream to 35 m; burning pools last 8 s | G0 / 0 | reload_s=7;ready_s=0.9;range_m=35;noise=Loud;hit_class=Massive;damage_class=Fire;fuel_s=8;modes=Auto;more=PENDING:G27 | 1% per fight | 2 | Medium; backpack (the tank fills it) and sling (the wand is the long gun): sprint −10% (D1's one-duffel cost) | NONE | D1 at the arms counter's Regular rank (Gate 5 T5; ED-364) |
| WPN.EXP.0043 | Four-tube incendiary rocket launcher, 1970s pattern | ST | FL | $17.9k (Gate 14 street ladder S4 (ED-302, under F080)) | Rare | 1970s to 1990s | Four shots, clip of tubes | Boxy four-barrel launcher with a flip-up sight, shouldered like a suitcase | Four rockets, 0.6 s apart; each leaves a fire pool 6 m wide for 8 s | G0 / 0 | reload_s=8;ready_s=1.6;range_m=200;noise=Very loud;hit_class=Heavy;damage_class=Fire;blast_m=6;fuse_s=0.3;shots=4;modes=Semi;more=PENDING:G27 | 1% per fight | 3 | Heavy; sling (the one long gun): sprint −10% while slung (D1's one-duffel cost) | NONE | D1 at the arms counter's Friend of the House rank (Gate 5 T5; ED-364) |
| WPN.EXP.0051 | Segmented fragmentation grenade, 1940s pattern | OR | GR | $95 (Gate 14 street ladder S1 (ED-302, under F080)) | Common | 1940s to 1970s | Thrown; lever and pin; timed fuse | Ribbed oval iron body, a spoon lever and a ring | Cook it: hold after the pin to shorten the fuse; hold the full fuse and it goes off in the hand (B) | G0 / 0 | ready_s=0.8;range_m=30;noise=Very loud;hit_class=Heavy;damage_class=Fragment;blast_m=8;fuse_s=4.5;trigger=Timer;more=PENDING:G27 | NONE | NONE | Light; belt (one of the four throwable places, Gate 7 D1) | NONE | D1 at the arms counter's Known rank (Gate 5 T5; ED-364) |
| WPN.EXP.0052 | Smooth-bodied fragmentation grenade, today | OR | GR | $140 (Gate 14 street ladder S1 (ED-302, under F080)) | Common | 1970s to today | Thrown; lever and pin; timed fuse | Smooth olive egg with a squat fuse head | Cook as 0051 | G0 / 0 | ready_s=0.7;range_m=35;noise=Very loud;hit_class=Heavy;damage_class=Fragment;blast_m=10;fuse_s=4;trigger=Timer;more=PENDING:G27 | NONE | NONE | Light; belt (one of the four throwable places, Gate 7 D1) | NONE | D1 at the arms counter's Known rank (Gate 5 T5; ED-364) |
| WPN.EXP.0053 | Stick grenade, 1910s pattern | OR | GR | $70 (Gate 14 street ladder S1 (ED-302, under F080)) | Common | 1910s to 1940s | Thrown; pull-cord; timed fuse | A can-shaped head on a long wooden handle | The handle throws furthest of the hand grenades | G0 / 0 | ready_s=1;range_m=45;noise=Very loud;hit_class=Heavy;damage_class=Blast;blast_m=6;fuse_s=5;trigger=Timer;more=PENDING:G27 | NONE | NONE | Light; belt (one of the four throwable places, Gate 7 D1) | NONE | D1 at the arms counter's Known rank (Gate 5 T5; ED-364) |
| WPN.EXP.0054 | Offensive blast grenade, 1960s pattern | OR | GR | $115 (Gate 14 street ladder S1 (ED-302, under F080)) | Common | 1960s to today | Thrown; lever and pin; timed fuse | Smooth black cylinder with a bright band | Blast only, no fragments: a thrower 6 m away behind cover is safe. Inside a room it staggers everyone 2 s | G0 / 0 | ready_s=0.7;range_m=30;noise=Very loud;hit_class=Heavy;damage_class=Blast;blast_m=5;fuse_s=3.5;trigger=Timer;more=PENDING:G27 | NONE | NONE | Light; belt (one of the four throwable places, Gate 7 D1) | NONE | D1 at the arms counter's Known rank (Gate 5 T5; ED-364) |
| WPN.EXP.0055 | Incendiary grenade | OR | GR | $210 (Gate 14 street ladder S1 (ED-302, under F080)) | Uncommon | 1940s to today | Thrown; lever and pin; short fuse | Grey canister with a red band | Burns 20 s through metal: it stops a parked vehicle's engine and seals a door's lock. Quiet | G0 / 0 | ready_s=0.8;range_m=25;noise=Low;hit_class=Heavy;damage_class=Fire;blast_m=3;fuse_s=2;trigger=Timer;more=PENDING:G27 | NONE | NONE | Light; belt (one of the four throwable places, Gate 7 D1) | NONE | D1 at the arms counter's Known rank (Gate 5 T5; ED-364) |
| WPN.EXP.0056 | Coloured smoke grenade | OR | GR | $45 (Gate 14 street ladder S1 (ED-302, under F080)) | Common | 1940s to today | Thrown; lever and pin; short fuse | Tall can with a coloured cap (red, green, violet, yellow) | A cloud 12 m across for 40 s; blocks sight and scopes. The colour is a signal the player's crew and pilots read (Gate 7) | G0 / 0 | ready_s=0.8;range_m=30;noise=Low;hit_class=Light;damage_class=Smoke;blast_m=12;fuse_s=1.5;trigger=Timer;more=PENDING:G27 | NONE | NONE | Light; belt (one of the four throwable places, Gate 7 D1) | NONE | D1 at the arms counter's Stranger rank (Gate 5 T5; ED-364) |
| WPN.EXP.0057 | Stun grenade, today | OR | GR | $65 (Gate 14 street ladder S1 (ED-302, under F080)) | Common | 1980s to today | Thrown; lever and pin; short fuse | Perforated steel tube with a pull ring | Blinds and deafens 4 s inside 6 m; no fragments | G0 / 0 | ready_s=0.7;range_m=30;noise=Very loud;hit_class=Light;damage_class=Stun;blast_m=6;fuse_s=1.5;trigger=Timer;more=PENDING:G27 | NONE | NONE | Light; belt (one of the four throwable places, Gate 7 D1) | NONE | D1 at the arms counter's Stranger rank (Gate 5 T5; ED-364) |
| WPN.EXP.0058 | Irritant gas grenade | OR | GR | $55 (Gate 14 street ladder S1 (ED-302, under F080)) | Common | 1960s to today | Thrown; lever and pin; short fuse | Fat grey canister with vent holes | A cloud 10 m across for 30 s: anyone in it without a mask coughs and staggers 10 s. Masks are Gate 19's and the clothing gates' | G0 / 0 | ready_s=0.7;range_m=35;noise=Low;hit_class=Light;damage_class=Irritant;blast_m=10;fuse_s=2;trigger=Timer;more=PENDING:G27 | NONE | NONE | Light; belt (one of the four throwable places, Gate 7 D1) | NONE | D1 at the arms counter's Stranger rank (Gate 5 T5; ED-364) |
| WPN.EXP.0059 | Adhesive grenade, 1940s pattern | OR | GR | $270 (Gate 14 street ladder S1 (ED-302, under F080)) | Uncommon | 1940s | Thrown; sticks where it lands; timed fuse | Glass ball in a sticky sock on a short handle | Sticks to a vehicle, a wall or a boat hull and stays there; the heaviest hit of the hand grenades against vehicles | G0 / 0 | ready_s=1.2;range_m=15;noise=Very loud;hit_class=Massive;damage_class=Blast;blast_m=4;fuse_s=5;trigger=Timer;more=PENDING:G27 | NONE | NONE | Light; belt (one of the four throwable places, Gate 7 D1) | NONE | D1 at the arms counter's Known rank (Gate 5 T5; ED-364) |
| WPN.EXP.0060 | Bottle firebomb | OR | GR | $25 (Gate 14 street ladder S1 (ED-302, under F080)) | Common | 1930s to today | Thrown; lit rag; bursts on impact | A corked bottle with a rag in its neck | Improvised: filed here by Gate 10 A2's order (EXP before LSL; ED-358). Light the rag (1 s), throw; it bursts on impact into a fire pool 4 m wide for 10 s | G0 / 0 | ready_s=1.5;range_m=25;noise=Low;hit_class=Medium;damage_class=Fire;blast_m=4;fuse_s=0;trigger=Impact;more=PENDING:G27 | NONE | NONE | Light; belt (one of the four throwable places, Gate 7 D1) | NONE | D1 at the arms counter's Stranger rank (Gate 5 T5; ED-364) |
| WPN.EXP.0061 | Pressure-plate blast mine | OR | MN | $165 (Gate 14 street ladder S1 (ED-302, under F080)) | Uncommon | 1940s to today | Placed; pressure trigger; arming delay | Flat round green disc with a raised pressure cap | Arms 10 s after placing; goes off under a person's weight. A placed mine shows only as itself, a disturbed patch, never as a marker (P13) | G0 / 0 | ready_s=2.5;noise=Very loud;hit_class=Heavy;damage_class=Blast;blast_m=3;fuse_s=10;trigger=Pressure;more=PENDING:G27 | NONE | NONE | Light; belt (one of the four throwable places, Gate 7 D1) | NONE | D1 at the arms counter's Regular rank (Gate 5 T5; ED-364) |
| WPN.EXP.0062 | Directional fragmentation mine | OR | MN | $310 (Gate 14 street ladder S1 (ED-302, under F080)) | Uncommon | 1960s to today | Placed; tripwire or remote | Curved olive box on folding legs, a printed face | Throws its fragments forward in a 60° fan to 25 m; set by a tripwire or the player's remote (300 m) | G0 / 0 | ready_s=3;noise=Very loud;hit_class=Heavy;damage_class=Fragment;blast_m=25;fuse_s=5;trigger=Tripwire or remote;more=PENDING:G27 | NONE | NONE | Light; belt (one of the four throwable places, Gate 7 D1) | NONE | D1 at the arms counter's Regular rank (Gate 5 T5; ED-364) |
| WPN.EXP.0063 | Anti-vehicle pressure mine | OR | MN | $720 (Gate 14 street ladder S2 (ED-302, under F080)) | Rare | 1950s to today | Placed; heavy-pressure trigger; arming delay | Wide heavy steel drum with a pressure plate | Goes off only under a vehicle (150 kg or more); people can walk over it | G0 / 0 | ready_s=4;noise=Very loud;hit_class=Massive;damage_class=Penetrator;blast_m=7;fuse_s=15;trigger=Pressure (vehicles);more=PENDING:G27 | NONE | NONE | Medium; backpack (one fills its 5 kg place, Gate 7 D1): no cost to move | NONE | D1 at the arms counter's Friend of the House rank (Gate 5 T5; ED-364) |
| WPN.EXP.0064 | Bounding fragmentation mine, 1940s pattern | OR | MN | $235 (Gate 14 street ladder S1 (ED-302, under F080)) | Uncommon | 1940s to 1960s | Placed; tripwire; arming delay | Squat steel can with three prongs on top | Springs to waist height before it bursts: no prone escape inside 12 m | G0 / 0 | ready_s=3;noise=Very loud;hit_class=Heavy;damage_class=Fragment;blast_m=12;fuse_s=10;trigger=Tripwire;more=PENDING:G27 | NONE | NONE | Light; belt (one of the four throwable places, Gate 7 D1) | NONE | D1 at the arms counter's Regular rank (Gate 5 T5; ED-364) |
| WPN.EXP.0065 | Magnetic limpet mine with timer | OR | MN | $560 (Gate 14 street ladder S2 (ED-302, under F080)) | Uncommon | 1940s to today | Placed; magnetic; timer | Flat dish with magnets round its rim and a dial | Clamps to a boat hull or a vehicle, works under water; the dial sets 30 s to 60 min | G0 / 0 | ready_s=2;noise=Very loud;hit_class=Massive;damage_class=Blast;blast_m=3;fuse_s=30;trigger=Timer;more=PENDING:G27 | NONE | NONE | Light; belt (one of the four throwable places, Gate 7 D1) | NONE | D1 at the arms counter's Regular rank (Gate 5 T5; ED-364) |
| WPN.EXP.0071 | Dynamite, bundle of three | OR | DC | $125 (Gate 14 street ladder S1 (ED-302, under F080)) | Common | 1880s to today | Lit fuse; thrown or placed | Three red paper sticks taped together, a length of fuse | The fuse burns 8 s, visibly and audibly; thrown or left. Mining-supply stock | G0 / 0 | ready_s=1.5;range_m=20;noise=Very loud;hit_class=Heavy;damage_class=Blast;blast_m=9;fuse_s=8;trigger=Lit fuse;more=PENDING:G27 | NONE | NONE | Light; belt (one of the four throwable places, Gate 7 D1) | NONE | D1 at the arms counter's Known rank (Gate 5 T5; ED-364) |
| WPN.EXP.0072 | Plastic explosive block with remote detonator | OR | DC | $590 (Gate 14 street ladder S2 (ED-302, under F080)) | Uncommon | 1960s to today | Placed; sticks to a surface; remote | Off-white putty block in film, a clip-on receiver and a pocket trigger | Sticks to walls, ceilings and vehicles; the trigger works to 300 m. The GDD's "pre-rigged C4" traps and "Remote C4" are this kind (Gate 3 F: "Ricochet Bombs, Remote C4" cleared as generic) | G0 / 0 | ready_s=3;noise=Very loud;hit_class=Massive;damage_class=Blast;blast_m=5;fuse_s=0.5;trigger=Remote;more=PENDING:G27 | NONE | NONE | Light; belt (one of the four throwable places, Gate 7 D1) | NONE | D1 at the arms counter's Regular rank (Gate 5 T5; ED-364) |
| WPN.EXP.0073 | Shaped breaching charge | OR | DC | $520 (Gate 14 street ladder S2 (ED-302, under F080)) | Uncommon | 1960s to today | Placed; directional; timer | A flat frame of charge strips with a carry handle | Opens a locked door, a vault's outer seal or a car roof (the GDD's "blow the vault seals"); Gate 37 sets which doors. Its blast goes through the surface, 1.5 m beyond | G0 / 0 | ready_s=4;noise=Very loud;hit_class=Massive;damage_class=Penetrator;blast_m=1.5;fuse_s=5;trigger=Timer;more=PENDING:G27 | NONE | NONE | Light; belt (one of the four throwable places, Gate 7 D1) | NONE | D1 at the arms counter's Regular rank (Gate 5 T5; ED-364) |
| WPN.EXP.0074 | Satchel charge | OR | DC | $940 (Gate 14 street ladder S2 (ED-302, under F080)) | Rare | 1940s to today | Placed; timer | A canvas bag of blocks with a pull-ring timer | The widest all-round blast of the charges: 12 m | G0 / 0 | ready_s=3;noise=Very loud;hit_class=Massive;damage_class=Blast;blast_m=12;fuse_s=10;trigger=Timer;more=PENDING:G27 | NONE | NONE | Medium; backpack (one fills its 5 kg place, Gate 7 D1): no cost to move | NONE | D1 at the arms counter's Regular rank (Gate 5 T5; ED-364) |
| WPN.EXP.0075 | Thermite cutting charge | OR | DC | $660 (Gate 14 street ladder S2 (ED-302, under F080)) | Uncommon | 1940s to today | Placed; timer; burns | A heavy tin cup with a clamp and a fuse cap | Burns through a safe's hinge, an engine block or a gate lock in 15 s, quietly | G0 / 0 | ready_s=3;noise=Low;hit_class=Massive;damage_class=Fire;blast_m=1;fuse_s=3;trigger=Timer;more=PENDING:G27 | NONE | NONE | Light; belt (one of the four throwable places, Gate 7 D1) | NONE | D1 at the arms counter's Regular rank (Gate 5 T5; ED-364) |
| WPN.EXP.0076 | Pink soap demolition putty | OR | DC | Not cash (Found only: the GDD's "$0.00" (ED-360); never sold) | Uncommon | Era 2 | Placed; kitchen-timer detonator | A slab of pink bar soap with a wind-up kitchen timer pressed into it | The GDD's name (Section 5: "clinic dumpsters yield $0.00 pink soap demolition putty"); found in back-alley clinic dumpsters near the Bolt Club, never sold. The timer winds 10 to 60 s. The robot club's Fight Club callback is kept by Rachel (Gate 3 A4) | G0 / 0 | ready_s=3;noise=Very loud;hit_class=Heavy;damage_class=Blast;blast_m=4;fuse_s=10;trigger=Timer;more=PENDING:G27 | NONE | NONE | Light; pocket (the one small item, Gate 7 D1) | NONE | Found: back-alley clinic dumpsters (XG-040, Era 2 Found) |
| WPN.EXP.0077 | Ignition-wired vehicle charge | OR | DC | $1.68k (Gate 14 street ladder S2 (ED-302, under F080)) | Rare | 1950s to today | Placed under a vehicle; ignition or remote | A flat box with magnets and a coil of wire | Fitting it under a parked vehicle is an 8 s held input; it goes off when the engine starts or on the remote. A vehicle with a minor aboard cannot be fitted or set off (R-8) | G0 / 0 | ready_s=8;noise=Very loud;hit_class=Massive;damage_class=Blast;blast_m=6;fuse_s=0.5;trigger=Ignition or remote;more=PENDING:G27 | NONE | NONE | Medium; backpack (one fills its 5 kg place, Gate 7 D1): no cost to move | NONE | D1 at the arms counter's Friend of the House rank (Gate 5 T5; ED-364) |
| WPN.EXP.0081 | Band-powered speargun | ST | HG | $395 (Gate 14 street ladder S1 (ED-302, under F080)) | Common | 1950s to today | Single shot, rubber bands | Wooden stock, steel shaft, two thick rubber bands | Works under water and to 8 m in air; a hit holds a fish or a diver on the line. Gate 51's fishing links | G0 / 0 | reload_s=4;ready_s=0.6;range_m=8;noise=Silent;hit_class=Medium;damage_class=Pierce;shots=1;modes=Semi;more=PENDING:G27 | 1% per fight | 4 | Medium; sling (the one long gun, Gate 7 D1): no cost to move | NONE | D1 at the arms counter's Stranger rank (Gate 5 T5; ED-364) |
| WPN.EXP.0082 | Pneumatic speargun | ST | HG | $1.05k (Gate 14 street ladder S2 (ED-302, under F080)) | Common | 1960s to today | Single shot, compressed air | Aluminium tube gun with a pistol grip and a pump handle | Faster to load than 0081; quiet, not silent | G0 / 0 | reload_s=3;ready_s=0.5;range_m=10;noise=Low;hit_class=Medium;damage_class=Pierce;shots=1;modes=Semi;more=PENDING:G27 | 1% per fight | 3 | Medium; sling (the one long gun, Gate 7 D1): no cost to move | NONE | D1 at the arms counter's Stranger rank (Gate 5 T5; ED-364) |
| WPN.EXP.0083 | Deck harpoon cannon, 1880s whaling pattern | ST | HG | $16.1k (Gate 14 street ladder S4 (ED-302, under F080)) | Rare | 1880s to 1950s | Single shot, muzzle-loaded, line | Short iron cannon on a swivel post at a boat's bow, a coil of line in a tub | Fires only from a boat's bow (sold with its post). A hit holds the target on 150 m of line; the boat tows it or is towed (B). A plain harpoon gun with no key power (SB-073's Era 1 reading) | G0 / 0 | reload_s=20;ready_s=2;range_m=60;noise=Very loud;hit_class=Massive;damage_class=Line;shots=1;modes=Semi;more=PENDING:G27 | 1% per fight | 1 | Heavy; mounted on a boat's bow (Gate 7 D2: Classic Runabout or bigger); never carried on foot | NONE | D1 at the arms counter's Known rank (Gate 5 T5; ED-364) |
| WPN.EXP.0084 | Explosive-head shoulder harpoon gun, Tier II key | KY | HG | $188k (Key ladder K2 band (ED-347 as read by ED-362; under half of F003)) | Rare | 1950s to today | Single shot, gas-charged, line | Heavy shoulder launcher with a reel under the barrel and a fat barbed head | Key (C.14; ED-213; ED-362): the head bursts 1.5 s after it holds, a finishing hit on a Tier II boss whose `key_kit` lists this row (Gate 48). Elsewhere a plain line harpoon gun. Heads: AMO.EXP (Gate 26), $8k a hunt | G0 / 2 | reload_s=6;ready_s=1.4;range_m=40;noise=Loud;hit_class=Massive;damage_class=Line;blast_m=2;fuse_s=1.5;shots=1;modes=Semi;more=PENDING:G27 | 0.5% per hunt | 2 | Heavy; sling (the one long gun): sprint −10% while slung (D1's one-duffel cost) | NONE | Found: a Quarry Lodge door, through Gate 11's rumours (SB-073; XG-042) |
| WPN.EXP.0085 | Explosive-head deck harpoon cannon, Tier III key | KY | HG | $715k (Key ladder K3 band (ED-347 as read by ED-362; under half of F004)) | Rare | 1900s to today | Single shot, gas-charged, line | Long bow-mounted harpoon cannon with a steel line drum and a shield | Key: a finishing hit on a Tier III boss whose `key_kit` lists this row (the Megalodon towed home behind a boat, Gate 49; ED-307). Fires from a boat's bow; holds on 400 m of line. Heads: AMO.EXP, $30k a hunt | G0 / 3 | reload_s=15;ready_s=2;range_m=90;noise=Very loud;hit_class=Massive;damage_class=Line;blast_m=4;fuse_s=1.5;shots=1;modes=Semi;more=PENDING:G27 | 0.5% per hunt | 1 | Heavy; mounted on a boat's bow (Gate 7 D2: Go-Fast / Offshore or bigger); never carried on foot | NONE | Found: a Quarry Lodge door, through Gate 11's rumours (SB-073; XG-042) |
| WPN.EXP.0091 | Lab Coat liquid-nitrogen cannon, Tier II key | KY | NC | $182k (Key ladder K2 band (ED-347 as read by ED-362; under half of F003)) | Rare | Era 2 | Pressurised cryogenic stream, backpack dewar | Frosted silver dewar on a back frame, a hose to a stubby flared nozzle venting fog | The GDD's name (Section 6). Key: the finishing hit on the Slurry (C.14's Blob, XO-31) and any Tier II boss whose `key_kit` lists it (Gate 48). Its charge comes only from MI-050's tank farm (MI-053, map canon); a charge is AMO.EXP, $8k a hunt. If Rachel takes XO-31's magnet cannon, this row is renamed and keeps its ID (A1) | G0 / 2 | reload_s=12;ready_s=1.2;range_m=20;noise=Loud;hit_class=Heavy;damage_class=Cold;fuel_s=15;modes=Auto;more=PENDING:G27 | 0.5% per hunt | 2 | Heavy; backpack (the dewar fills it) and sling (the nozzle is the long gun): sprint −25% (D1's two-duffel cost) | NONE | Found: a Quarry Lodge door, through Gate 11's rumours (SB-073; XG-042) |
| WPN.EXP.0101 | Pickup-bed pedestal mount | MT | MT | $3.65k (Gate 14 street ladder S3 (ED-302, under F080)) | Uncommon | 1940s to today | Pedestal, 360° | A steel post bolted through a pickup bed, a swivel cradle and a spade-grip stop | The GDD's "heavy machine gun bolted directly onto the pickup bed" (Section 7): takes the gun, which stays its own row. A henchman or the player in the bed fires it; the driver cannot | G0 / 0 | ready_s=1.5;arc_deg=360;cover_pct=0;fit_min=10 | 1% per fight | 3 | Heavy; mounted on a Heavy / SUV / Utility vehicle (Gate 7 D2); never carried on foot | WPN.HVY.0092; WPN.HVY.0081; WPN.HVY.0083; WPN.EXP.0014; WPN.EXP.0022; roster class Heavy / SUV / Utility | D1 at the arms counter's Known rank (Gate 5 T5; ED-364) |
| WPN.EXP.0102 | Boat deck pintle mount | MT | MT | $2.75k (Gate 14 street ladder S3 (ED-302, under F080)) | Common | 1940s to today | Pintle post, 270° | A short steel post through a deck plate with a U-shaped gun cradle | Gate 17's tripod guns (0081, 0092) and its crank gun (0091, its carriage lashed to the deck) fire from a boat only on this mount (ED-353's boat use) | G0 / 0 | ready_s=1.2;arc_deg=270;cover_pct=0;fit_min=10 | 1% per fight | 3 | Heavy; mounted on a boat, Classic Runabout or bigger (Gate 7 D2); never carried on foot | WPN.HVY.0081; WPN.HVY.0083; WPN.HVY.0091; WPN.HVY.0092; WPN.EXP.0014; WPN.EXP.0022; roster boat classes with a long-gun rack | D1 at the arms counter's Known rank (Gate 5 T5; ED-364) |
| WPN.EXP.0103 | Helicopter door-gun mount | MT | MT | $8.35k (Gate 14 street ladder S4 (ED-302, under F080)) | Uncommon | 1960s to today | Door arm, 180° | A swinging arm in a helicopter's side door with a canvas brass bag | Fires from the cabin door; the pilot cannot fire it | G0 / 0 | ready_s=1;arc_deg=180;cover_pct=0;fit_min=15 | 1% per fight | 2 | Heavy; mounted on a Light Helicopter, Heavy Helicopter or Military Rotor (Gate 7 D2); never carried on foot | WPN.HVY.0082; WPN.HVY.0083; WPN.HVY.0093; roster helicopter classes | D1 at the arms counter's Regular rank (Gate 5 T5; ED-364) |
| WPN.EXP.0104 | Disappearing base turret | MT | MT | $71k (Heavy street ladder H1 (ED-346 as read by ED-360, under F080)) | Rare | 1890s to 1940s design, built today | Rising emplacement, 360° | An armoured gun cradle on a lift that sinks flush with the floor between bursts | A base defence (C.3's turrets; Gate 89): rises 2 s, fires, sinks. Fired by a henchman posted to it or by the player. Schematic found at MI-133's batteries, then built at the counter (ED-366) | G0 / 1 | ready_s=2;arc_deg=360;cover_pct=90;fit_min=60 | 1% per raid | 2 | Heavy; mounted on a Medium or Large base (C.3); never carried | WPN.HVY.0092; WPN.HVY.0093; WPN.EXP.0014; a base defence place (Gate 89) | Found: an MI-133 schematic, then D1 at the arms counter's Friend of the House rank (ED-366) |
| WPN.EXP.0105 | Fixed pedestal mount, coast-battery pattern | MT | MT | $5.65k (Gate 14 street ladder S3 (ED-302, under F080)) | Uncommon | 1890s to 1940s design, built today | Pedestal, 360° | A squat cast-iron pedestal with a curved shield plate | For a base roof, a pier or a yacht deck. Schematic found at MI-133's batteries (the "pedestal machine gun"), then built at the counter (ED-366) | G0 / 0 | ready_s=1;arc_deg=360;cover_pct=50;fit_min=30 | 1% per fight | 1 | Heavy; mounted on a base, a pier or a Yacht-class boat (Gate 7 D2); never carried on foot | WPN.HVY.0081; WPN.HVY.0083; WPN.HVY.0092; WPN.EXP.0014; WPN.EXP.0022 | Found: an MI-133 schematic, then D1 at the arms counter's Regular rank (ED-366) |
| WPN.EXP.0111 | Vehicle autocannon, 1960s pattern | VW | VW | $142k (Heavy street ladder H2 (ED-346 as read by ED-360, under F080)) | Rare | 1960s to today | Automatic, belt, vehicle-fed | A long-barrelled cannon in a ring mount with a belt chute to the bed | The vehicle-only autocannon Gate 17 names. Fitted to a Heavy / SUV / Utility truck, an Armored service vehicle or a Patrol / Military boat; its rounds go through light vehicle armour and brick (Gate 27) | G0 / 2 | reload_s=10;ready_s=2;range_m=2000;noise=Very loud;hit_class=Massive;damage_class=Penetrator;blast_m=1;fuse_s=0.1;shots=100;modes=Semi/Auto;more=PENDING:G27 | 1% per fight | 2 | Heavy; mounted on a vehicle or boat (Gate 7 D2); never carried on foot | Roster classes Heavy / SUV / Utility, Service: Armored, Boats: Patrol / Military | D1 at the arms counter's Friend of the House rank (Gate 5 T5; ED-364) |
| WPN.EXP.0112 | Twin 30 mm rotary cannon pod | VW | VW | $620k (Heavy street ladder H3 (ED-346 as read by ED-360; the fence ladder's value, never sold new)) | Rare | 1970s to today | Electric rotary, twin, drum-fed | Two seven-barrel cannons side by side in a riveted pod, a drum behind | XO-13's name for the GDD's mech ordnance (Section 8). A Tomorrow-Man Heavy Ordnance part (Gate 68): scavenged, never sold new; its price is the value the fence ladder pays from. It jams under water without a waterproof shroud (GDD; Gate 68) | G0 / 3 | reload_s=15;ready_s=1;range_m=2500;noise=Very loud;hit_class=Massive;damage_class=Penetrator;blast_m=1;fuse_s=0.1;shots=1200;modes=Auto;more=PENDING:G27 | 1% per fight | 2 | Heavy; mounted on the Tomorrow-Man (Gate 68); never carried on foot | The Tomorrow-Man's Heavy Ordnance hardpoint (Gate 68, spec) | Found: scavenged (XG-064) |
| WPN.EXP.0113 | Depth-charge mortar | VW | VW | $118k (Heavy street ladder H2 (ED-346 as read by ED-360, under F080)) | Rare | 1940s to today | Single shot, lobbed sinking charge | A short fat mortar on a deck mount beside a rack of drum-shaped charges | Throws a charge 40 to 120 m that bursts at a set depth (a dial, 5 to 60 m). A patrol-boat weapon and the GDD's mech example (Gate 68); against an abyss boss it is plain harm, not a key | G0 / 2 | reload_s=6;ready_s=2;range_m=120;noise=Very loud;hit_class=Massive;damage_class=Blast;blast_m=15;fuse_s=3;shots=1;modes=Semi;more=PENDING:G27 | 1% per fight | 2 | Heavy; mounted on a boat (Patrol / Military, Workboat) or the Tomorrow-Man (Gate 68); never carried on foot | Roster classes Boats: Patrol / Military and Workboat; the Tomorrow-Man's Heavy Ordnance hardpoint (Gate 68) | D1 at the arms counter's Friend of the House rank (Gate 5 T5; ED-364) |
| WPN.EXP.0114 | Vehicle flame projector | VW | VW | $128k (Heavy street ladder H2 (ED-346 as read by ED-360, under F080)) | Rare | 1940s to today | Pressurised stream, vehicle tank | A stubby armoured nozzle in a ball mount, a hose to a tank in the load bed | 60 s of fuel from a tank in the trunk (400 kg of trunk space, Gate 7 D2); stream to 50 m | G0 / 2 | reload_s=30;ready_s=1;range_m=50;noise=Loud;hit_class=Massive;damage_class=Fire;fuel_s=60;modes=Auto;more=PENDING:G27 | 1% per fight | 2 | Heavy; mounted on a Heavy / SUV / Utility vehicle, an Armored service vehicle or a boat with 400 kg of trunk (Gate 7 D2); never carried on foot | Roster classes Heavy / SUV / Utility, Service: Armored, boats with 400 kg of trunk | D1 at the arms counter's Friend of the House rank (Gate 5 T5; ED-364) |
| WPN.EXP.0121 | Twin hood heavy machine guns | RW | RW | $455k (Heavy street ladder H3 (ED-346 as read by ED-360; Gate 4 J8's tier-3 floor for rig parts)) | Rare | 1930s design, rig-built | Automatic, twin belt, fixed forward | Two heavy guns faired into a scrap-steel hood, belt boxes under the bonnet | The GDD's "twin hood" guns (Section 8): two guns of WPN.HVY.0092's kind, rig-rated. Fixed forward: the driver aims the rig. Fires 8 s, then cools 4 s (the GDD's heat rationing). Belts: AMO.HVY from the ammo rack (Gate 26) | G0 / 3 | ready_s=0.3;range_m=600;noise=Very loud;hit_class=Heavy;damage_class=Penetrator;heat_s=8;cool_s=4;modes=Auto;more=PENDING:G27 | 2% per event | 3 | Heavy; mounted on a war rig's weapon hardpoint (RIG.HPT, Gate 66); fitted at the Iron Cradle weld bay; never carried on foot | RIG.HPT (Gate 66 lists this row in `mounts`) | Found: the Death Race's door (XG-063) |
| WPN.EXP.0122 | Roof cupola heavy machine gun | RW | RW | $485k (Heavy street ladder H3 (ED-346 as read by ED-360; Gate 4 J8's tier-3 floor for rig parts)) | Rare | 1930s design, rig-built | Automatic, belt, turning cupola | A heavy gun in a riveted turning cupola on the roof | The GDD's cupolas (Section 8). Turns 360° under a gunner (the co-pilot, Gate 66). Fires 10 s, then cools 5 s. Belts: AMO.HVY (Gate 26) | G0 / 3 | ready_s=0.8;range_m=700;noise=Very loud;hit_class=Heavy;damage_class=Penetrator;heat_s=10;cool_s=5;modes=Auto;more=PENDING:G27 | 2% per event | 2 | Heavy; mounted on a war rig's weapon hardpoint (RIG.HPT, Gate 66); fitted at the Iron Cradle weld bay; never carried on foot | RIG.HPT (Gate 66 lists this row in `mounts`) | Found: the Death Race's door (XG-063) |
| WPN.EXP.0123 | Guided missile pod | RW | RW | $860k (Heavy street ladder H3 (ED-346 as read by ED-360; Gate 4 J8's tier-3 floor for rig parts)) | Rare | Today | Salvo pod, lock-on | A box of four tubes on a roof rail and a lock lamp on the dash | The GDD's "Homing Hellfires" under XO-13's wording (guided missiles). Hold the rig's nose on a rival 1.5 s: the cab's tone rises and the missile follows. Fills: WPN.EXP.0131 | G0 / 3 | ready_s=1.5;range_m=400;noise=Very loud;hit_class=Massive;damage_class=Blast;blast_m=4;fuse_s=0.2;modes=Semi;more=PENDING:G27 | 2% per event | 1 | Heavy; mounted on a war rig's weapon hardpoint (RIG.HPT, Gate 66); fitted at the Iron Cradle weld bay; never carried on foot | RIG.HPT (Gate 66 lists this row in `mounts`) | Found: the Death Race's door (XG-063) |
| WPN.EXP.0124 | Unguided rocket pod | RW | RW | $590k (Heavy street ladder H3 (ED-346 as read by ED-360; Gate 4 J8's tier-3 floor for rig parts)) | Rare | Today | Rocket rails, single or ripple | A honeycomb pod of short rails on a bonnet frame | The GDD's "unguided rockets" (Section 8). Rockets fly straight: lead the target. One press fires one; holding ripples four. Fills: WPN.EXP.0132 | G0 / 3 | ready_s=0.5;range_m=300;noise=Very loud;hit_class=Massive;damage_class=Blast;blast_m=3;fuse_s=0.2;modes=Semi/Auto;more=PENDING:G27 | 2% per event | 2 | Heavy; mounted on a war rig's weapon hardpoint (RIG.HPT, Gate 66); fitted at the Iron Cradle weld bay; never carried on foot | RIG.HPT (Gate 66 lists this row in `mounts`) | Found: the Death Race's door (XG-063) |
| WPN.EXP.0125 | Ricochet bomb chute | RW | RW | $640k (Heavy street ladder H3 (ED-346 as read by ED-360; Gate 4 J8's tier-3 floor for rig parts)) | Rare | Today | Rear chute, bouncing bombs | A sloped steel chute at the tailgate and a hopper of round bombs | The GDD's "Ricochet Bombs" (cleared, Gate 3 F). A bomb bounces three times off walls and goes off on the third bounce or on touching a rig. Fills: WPN.EXP.0133 | G0 / 3 | ready_s=0.6;range_m=60;noise=Very loud;hit_class=Massive;damage_class=Blast;blast_m=5;fuse_s=3;modes=Semi;more=PENDING:G27 | 2% per event | 2 | Heavy; mounted on a war rig's weapon hardpoint (RIG.HPT, Gate 66); fitted at the Iron Cradle weld bay; never carried on foot | RIG.HPT (Gate 66 lists this row in `mounts`) | Found: the Death Race's door (XG-063) |
| WPN.EXP.0126 | Remote charge layer | RW | RW | $535k (Heavy street ladder H3 (ED-346 as read by ED-360; Gate 4 J8's tier-3 floor for rig parts)) | Rare | Today | Rear dispenser, remote charges | A drop-hatch under the rear bumper and a red button on the wheel | The GDD's "Remote C4" (cleared, Gate 3 F). Drops a magnetic charge that sticks where it lands; one press sets off any or all. Fills: WPN.EXP.0134 | G0 / 3 | ready_s=0.4;range_m=10;noise=Very loud;hit_class=Massive;damage_class=Blast;blast_m=6;fuse_s=0.5;modes=Semi;more=PENDING:G27 | 2% per event | 2 | Heavy; mounted on a war rig's weapon hardpoint (RIG.HPT, Gate 66); fitted at the Iron Cradle weld bay; never carried on foot | RIG.HPT (Gate 66 lists this row in `mounts`) | Found: the Death Race's door (XG-063) |
| WPN.EXP.0127 | Broadside shotgun battery | RW | RW | $415k (Heavy street ladder H3 (ED-346 as read by ED-360; Gate 4 J8's tier-3 floor for rig parts)) | Rare | Rig-built | Side battery, six barrels a side | Six short barrels welded in a row along each door | The GDD's "shotgun broadsides" (Section 8): fires sideways at a rig alongside, both sides at once. One volley, then 3 s to cool (heat_s=0: it cools after every volley). Shells: AMO.HVY from the ammo rack (Gate 26) | G0 / 3 | ready_s=0.3;range_m=15;noise=Very loud;hit_class=Massive;damage_class=Shot;heat_s=0;cool_s=3;modes=Semi;more=PENDING:G27 | 2% per event | 3 | Heavy; mounted on a war rig's weapon hardpoint (RIG.HPT, Gate 66); fitted at the Iron Cradle weld bay; never carried on foot | RIG.HPT (Gate 66 lists this row in `mounts`) | Found: the Death Race's door (XG-063) |
| WPN.EXP.0131 | Guided missile rack fill, four | RF | RF | $14.6k (Gate 14 street ladder S4 (ED-302, under F080)) | Uncommon | Today | Rack fill, consumable | Four sealed missiles in a steel rack cradle | Four missiles for 0123, $3,650 each. Paid in physical cash before the event (ED-361) | G0 / 0 | hit_class=Massive;damage_class=Blast;blast_m=4;fuse_s=0.2;shots=4;more=PENDING:G27 | NONE | NONE | Heavy; delivered to the rig's ammo rack (RIG.AMR, Gate 66) at the Iron Cradle; never carried on foot | WPN.EXP.0123; RIG.AMR (Gate 66) | Found: the Death Race's door (XG-063) |
| WPN.EXP.0132 | Unguided rocket rack fill, twelve | RF | RF | $5.15k (Gate 14 street ladder S3 (ED-302, under F080)) | Uncommon | Today | Rack fill, consumable | Twelve short rockets in a stencilled crate | Twelve rockets for 0124, about $430 each. Paid in physical cash before the event (ED-361) | G0 / 0 | hit_class=Massive;damage_class=Blast;blast_m=3;fuse_s=0.2;shots=12;more=PENDING:G27 | NONE | NONE | Heavy; delivered to the rig's ammo rack (RIG.AMR, Gate 66) at the Iron Cradle; never carried on foot | WPN.EXP.0124; RIG.AMR (Gate 66) | Found: the Death Race's door (XG-063) |
| WPN.EXP.0133 | Ricochet bomb rack fill, eight | RF | RF | $8.9k (Gate 14 street ladder S4 (ED-302, under F080)) | Uncommon | Today | Rack fill, consumable | Eight round bombs in a hopper sleeve | Eight bombs for 0125, about $1,110 each. Paid in physical cash before the event (ED-361) | G0 / 0 | hit_class=Massive;damage_class=Blast;blast_m=5;fuse_s=3;shots=8;more=PENDING:G27 | NONE | NONE | Heavy; delivered to the rig's ammo rack (RIG.AMR, Gate 66) at the Iron Cradle; never carried on foot | WPN.EXP.0125; RIG.AMR (Gate 66) | Found: the Death Race's door (XG-063) |
| WPN.EXP.0134 | Remote charge rack fill, six | RF | RF | $6.15k (Gate 14 street ladder S3 (ED-302, under F080)) | Uncommon | Today | Rack fill, consumable | Six magnetic charges in a dispenser cassette | Six charges for 0126, $1,025 each. Paid in physical cash before the event (ED-361) | G0 / 0 | hit_class=Massive;damage_class=Blast;blast_m=6;fuse_s=0.5;shots=6;more=PENDING:G27 | NONE | NONE | Heavy; delivered to the rig's ammo rack (RIG.AMR, Gate 66) at the Iron Cradle; never carried on foot | WPN.EXP.0126; RIG.AMR (Gate 66) | Found: the Death Race's door (XG-063) |

---

## E. Price-band choice check (K3)

A script ran on 10 December over every row in D and reported no failure. The 268 priced rows of Gates 13 to 17 as they stand on disk were merged into its price checks. Gate 17 is in revision, so Gate 28 reruns the merged check.

### E1. No graded rows

No Gate 18 row fills a Gate 6 competition slot: not the safari rifle slot, not D.2's rig slots, and not any other (ED-358).
- **The safari keys** (0084, 0085, 0091) are keys with no points (Gate 6 G; ED-213).
- **The rig weapons and fills** are the contents of Gate 66's graded hardpoints and racks (Gate 6 D.2: "the rack is the durable part that gives the points, the rounds in it are the consumable").

So the merged graded-slot checks (ED-316, ED-336: no shared price, durability order, no repeated lean, the fixed-fact table between families) have nothing to check here. The one graded-band rule that does bind G0 rows is checked: no Gate 18 price lies inside a graded band (G1 $18,750 to $25k; G2 $75k to $100k; G3 $300k to $400k; G4 $1.125M to $1.5M; G5 $3.75M to $5M).

### E2. The ladders, and the checks run

| Band | Range | Tier | Rows |
| --- | --- | --- | --- |
| S0 | Found only (the GDD's "$0.00") | 0 | 1 |
| S1 | $1 to $499 | 0 | 15 |
| S2 | $500 to $1,999 | 0 | 9 |
| S3 | $2,000 to $7,999 | 0 | 12 |
| S4 | $8,000 to $18,749 | 0 | 10 |
| H1 | $25,001 to $74,999 | 1 | 6 |
| H2 | $100,001 to $299,999 | 2 | 3 |
| H3 | $400,001 to $1,124,999 | 3 | 8 |
| K2 (keys) | $180,000 to $199,999, inside H2 | 2 | 2 |
| K3 (keys) | $675,000 to $749,999, inside H3 | 3 | 1 |

**The ladders.**
- **S0 to S4** are Gate 14's street ladder (ED-302), unchanged.
- **H1 to H3** are Gate 17's heavy ladder (ED-346) with its lower edges read $1 above each graded ceiling (ED-360). So no band's floor equals another band's ceiling (a Gate 17 a1 minor): S4 ends at $18,749 under G1's $18,750; H1 starts at $25,001 over G1's $25,000; H2 starts at $100,001 over G2's ceiling; H3 starts at $400,001 over G3's ceiling. Gate 17's revision should state the same edges.
- **K2 and K3** are the key bands (ED-362). They sit just under Gate 17's Tier II and Tier III key points ($200k, $750k: ED-347), so Gate 18's keys share no price with Gate 17's. Keys are compared only with keys.

**Checked by script.**
- Every row's price sits in its band, and every tier matches its price.
- No price lies in a graded band or on a band edge.
- No two Gate 18 rows share a price, and no Gate 18 price equals any priced row of Gates 13 to 17.
- Every family in A has rows (GR 10, DC 7, RW 7, RL 5, GL 5, MN 5, HG 5, MT 5, VW 4, RF 4, RC 3, MO 3, FL 3, NC 1), and every row's family is in A.
- Classes: OR 23, ST 21, RW 7, MT 5, VW 4, RF 4, KY 3.

**No row is dominated.** The script grouped rows by use and compared every ordered pair inside each group, 366 pairs in all. The groups are:
- reusable weapons fired on foot (21);
- the single-use tube (1);
- thrown items (11) and placed items (11);
- keys (3);
- mounts (5);
- vehicle weapons (4);
- rig weapons (7);
- rack fills (4).

The script compared each pair on every numeric key both rows hold: reload, ready, range, noise, hit class, shots, fuel, blast, fuse (shorter is better), mlpr, carry weight, arc, cover, fit time, heat and cool. A key one row lacks is never ranked, so no NONE is read as best (Gate 14 a1 M-14). No row is equal or better on every compared key than a row at the same or a higher price. `damage_class`, `trigger` and `modes` are fixed facts of a row's form and are not ranked; where they differ, the "wins at" column names them.

The script's first run found seven dominated pairs, and each was fixed in the rows before this version:
- the flamethrowers' hit class;
- 0083's durability;
- dynamite's blast;
- the anti-vehicle mine's blast;
- the plastic charge's price;
- the mounts' cover key.

**Durability on the street** follows the card, not the price. G0 rows sit outside Gate 6 G's slot rule (Gate 14 a1 O-3), so a cheaper row may outlast a dearer one of another sub-family.

### E3. What each row wins at, by band

Each claim is true by the numbers in D. Words like "only", "widest" and "cheapest" are checked against every row of this gate (Gate 17 a1's wording minor).

| Band | Rows, cheapest first | What each wins at |
| --- | --- | --- |
| S0 (found) | 0076 pink soap putty | Free; rides in a pocket, not a belt place; a 10 s kitchen timer, 4 m blast |
| S1 ($1 to $499) | 0060 bottle firebomb $25; 0056 smoke $45; 0058 irritant gas $55; 0057 stun $65; 0053 stick $70; 0051 segmented fragmentation $95; 0054 offensive blast $115; 0071 dynamite $125; 0052 smooth fragmentation $140; 0061 pressure mine $165; 0055 incendiary $210; 0064 bounding mine $235; 0059 adhesive $270; 0062 directional mine $310; 0081 band speargun $395 | **Firebomb:** the cheapest row in the gate; bursts on impact (no fuse) into fire, Low noise. **Smoke:** the widest cloud of the grenades, 12 m. **Irritant gas:** a 10 m Low-noise cloud thrown 35 m. **Stun:** the only Stun row; 1.5 s fuse. **Stick:** the longest throw of the grenades, 45 m. **Segmented fragmentation:** the cheapest fragmentation grenade, 8 m. **Offensive blast:** the shortest fuse of the blast and fragmentation grenades, 3.5 s. **Dynamite:** a 9 m blast for $125, thrown 20 m on a lit fuse. **Smooth fragmentation:** the widest fragmentation radius of the grenades, 10 m, raised in 0.7 s. **Pressure mine:** the cheapest mine. **Incendiary:** fire at Low noise, 2 s fuse. **Bounding mine:** a tripwire with 12 m of fragments. **Adhesive:** the only grenade that hits at Massive; sticks to a vehicle or hull. **Directional mine:** the widest reach in the gate, a 25 m fan, set off by tripwire or remote. **Band speargun:** the only Silent row in the gate; sold on the web too |
| S2 ($500 to $1,999) | 0073 shaped breaching $520; 0065 limpet $560; 0072 plastic remote $590; 0075 thermite $660; 0063 anti-vehicle mine $720; 0074 satchel $940; 0082 pneumatic speargun $1.05k; 0012 underbarrel launcher $1.45k; 0077 ignition-wired charge $1.68k | **Shaped breaching:** a Penetrator blast through a door or seal, 1.5 m beyond. **Limpet:** the longest timer, 30 s to 60 min, works under water. **Plastic remote:** goes off 0.5 s after the press, at any time. **Thermite:** the only Low-noise charge; cuts a hinge or lock in 15 s. **Anti-vehicle mine:** the only Penetrator mine, 7 m. **Satchel:** the widest all-round blast of the charges, 12 m. **Pneumatic speargun:** the fastest ready of the on-foot weapons, 0.5 s; 10 m, 3.0 s reload. **Underbarrel launcher:** the cheapest launcher; it rides on a rifle and takes no carry place. **Ignition-wired charge:** the only charge that goes off when the engine starts |
| S3 ($2,000 to $7,999) | 0002 folding rocket tube $2.35k; 0102 boat pintle $2.75k; 0011 break-open launcher $3.35k; 0101 pickup-bed pedestal $3.65k; 0001 1940s rocket tube $4.15k; 0031 light mortar $4.35k; 0132 unguided rocket fill $5.15k; 0003 reloadable rocket launcher $5.45k; 0105 coast-battery pedestal $5.65k; 0134 remote charge fill $6.15k; 0015 pump launcher $6.35k; 0021 1940s recoilless $6.95k | **Folding tube:** the lowest price of any rocket launcher; nothing to reload or repair. **Pintle:** the cheapest mount; a boat's 270°. **Break-open:** the fastest grenade-launcher reload, 2.2 s; 0.7 s ready. **Pickup pedestal:** 360° from a truck bed. **1940s rocket tube:** the cheapest reloadable rocket launcher; mlpr 3 against 0003's 4. **Light mortar:** indirect fire to 800 m from the sling; the quickest reload in the gate, 2.0 s. **Rocket fill:** twelve rounds, the cheapest fill. **Reloadable rocket launcher:** the fastest rocket-launcher reload, 4.5 s; 4 m blast. **Coast-battery pedestal:** 50% cover; mlpr 1, the most durable mount. **Remote charge fill:** six charges. **Pump launcher:** four grenades at Medium carry. **1940s recoilless:** the cheapest Penetrator launcher, 450 m |
| S4 ($8,000 to $18,749) | 0041 1940s flamethrower $8.15k; 0103 helicopter door mount $8.35k; 0133 ricochet bomb fill $8.9k; 0013 six-shot launcher $9.3k; 0032 medium mortar $11.6k; 0023 1970s recoilless $13.3k; 0131 guided missile fill $14.6k; 0042 lightweight flamethrower $15.2k; 0083 deck harpoon cannon $16.1k; 0043 incendiary rocket launcher $17.9k | **1940s flamethrower:** the cheapest flamethrower; the longest stream of the carried flamethrowers, 10 s. **Door mount:** the only helicopter mount. **Ricochet fill:** eight bombs. **Six-shot launcher:** the most shots of the shoulder-fired launchers, six. **Medium mortar:** 3,500 m with a 10 m blast. **1970s recoilless:** four round kinds; the fastest recoilless reload, 4.0 s; 700 m. **Missile fill:** four guided missiles. **Lightweight flamethrower:** a 35 m stream, 0.9 s ready, Medium carry. **Deck harpoon cannon:** a 150 m line from a boat's bow; mlpr 1. **Incendiary rockets:** four fire pools out to 200 m |
| H1 ($25,001 to $74,999; tier 1) | 0022 tripod recoilless $31k; 0005 anti-aircraft launcher $36k; 0004 guided anti-armour launcher $44k; 0014 automatic grenade launcher $52k; 0033 heavy mortar $67k; 0104 disappearing turret $71k | **Tripod recoilless:** a Penetrator to 1,100 m with a spotting round. **Anti-aircraft launcher:** the only row that locks on aircraft; 3,000 m. **Guided anti-armour:** flies itself to a vehicle at 1,200 m. **Automatic launcher:** 32 grenades to 1,500 m. **Heavy mortar:** the longest range in the gate, 7,000 m, and the widest blast of any fired row, 16 m. **Disappearing turret:** 90% cover; rises, fires and sinks |
| H2 ($100,001 to $299,999; tier 2) | 0113 depth-charge mortar $118k; 0114 vehicle flame projector $128k; 0111 vehicle autocannon $142k | **Depth charge:** bursts at a dialled depth of 5 to 60 m, 15 m blast. **Flame projector:** 60 s of stream to 50 m. **Autocannon:** 100 rounds through light armour to 2,000 m, Semi/Auto |
| H3 ($400,001 to $1,124,999; tier 3) | 0127 broadside $415k; 0121 twin hood guns $455k; 0122 cupola $485k; 0126 charge layer $535k; 0124 rocket pod $590k; 0112 rotary pod $620k; 0125 ricochet chute $640k; 0123 guided missile pod $860k | **Broadside:** the cheapest rig weapon; Massive shot both sides, 0.3 s ready. **Hood guns:** 0.3 s ready, 8 s of fire before cooling. **Cupola:** turns under the co-pilot; 700 m, the longest of the rig weapons; 10 s of fire. **Charge layer:** drops charges behind, one press sets them off. **Rocket pod:** Semi/Auto, twelve to a fill. **Rotary pod:** 1,200 rounds to 2,500 m, the mech's only (never sold new). **Ricochet chute:** bombs that bounce round cover, 5 m blast. **Missile pod:** guided to 400 m; mlpr 1 |
| K2, K3 (keys) | 0091 nitrogen cannon $182k; 0084 Tier II harpoon key $188k; 0085 Tier III harpoon key $715k | Each is the only gun that finishes the bosses whose `key_kit` lists it. No other row has that power, so no key is compared on price with a non-key. Between the two Tier II keys, the nitrogen cannon freezes (Cold) and the harpoon holds (Line) |

### E4. Across the arms catalogue (for Gate 28)

The same test was run on the firing keys (reload, ready, range, noise, hit class, shots) against the street rows of Gates 14 to 17. It reports two things for Gate 28, as Gate 17 E2 reported WPN.BOW.0072.

**Rows here that beat rows elsewhere.**
- **On Gate 14's rows:**
  - 0011 and 0012 equal or beat Gate 14's arquebus (WPN.BOW.0071) and musket (0083) on every firing key, and both are cheaper.
  - 0012 also beats the hand cannon (0072).
  - 0001, 0003 and 0021 beat Gate 14's hand mortar (WPN.BOW.0073, $9.5k).
- **On Gate 17's rows:** 0001 beats Gate 17's punt gun (WPN.HVY.0061, $4.75k).

The Gate 14 and 17 rows keep their periods, their Codex pages and their place in the black-powder and boat families. Gate 28 decides whether any of them moves.

**Rows elsewhere that match rows here.** Some cheaper guns of Gates 14 to 17 equal or beat a Gate 18 row on the gun keys alone:
- Gate 14's throwing hatchet (WPN.BOW.0033, $220) against the band speargun (0081);
- Gate 16's and Gate 17's rifles and machine guns against the incendiary rockets (0043);
- Gate 17's magnum precision rifle (0104) and anti-materiel rifles (0112, 0113) against 0004, 0022, 0085 and 0113;
- Gate 17's anti-tank rifle (0111) against 0083, 0085 and 0113;
- Gate 17's elephant keys (0121, 0122) against 0085 and 0113;
- a few Gate 14 and Gate 16 rows against the nitrogen cannon (0091).

In every such pair, the Gate 18 row has a fixed fact the other row has none of: a blast radius (0004 2.5 m, 0022 3 m, 0043 6 m, 0085 4 m, 0113 15 m), a damage class no gun has (Fire, Line, Cold), or the speargun's use under water. So the choice holds across catalogues. Gate 28 reruns this check with Gate 27's harm values.

### E5. Ordnance prices (acceptance 5)

| Item | Price | Rule |
| --- | --- | --- |
| Rig weapons (RW, 0121 to 0127) | $415k to $860k each | J8: war-rig parts at tier 3 to 5 ($400k to $5M a part), inside F080. All seven sit in tier 3, J8's floor, because the hardpoint (Gate 66) carries the grade |
| Rack fills (RF, 0131 to 0134) | $5.15k to $14.6k a fill | **Missiles $3,650 each (four for $14.6k).** Rockets about $430 (twelve for $5.15k). Bombs about $1,110 (eight for $8.9k). Charges $1,025 (six for $6.15k). Each fill is 1.3% to 3.7% of J8's $400k tier-3 floor. That reads Gate 6 G's consumable rule (2% of the grade's price, per use; set for safari consumables) by analogy, since G sets no Death Race consumable rule. F080 covers the fills, as weapons-class ordnance |
| On-foot rounds (AMO.EXP, Gate 26) | Working figures for Gate 26: launcher grenade $45; 1940s rocket $190; RPG-pattern round $240; recoilless round $320; mortar bomb $70, $150 and $420 (light, medium, heavy); fuel $60 a tank | F089: store ammo $1 to $500 a round. Every figure is under $500 |
| Sealed guided missiles for 0004 and 0005 | Above F089's $500 | Gate 26 reads them under F080 as a sealed weapon load; noted as unresolved for Gate 26 and Gate 92 |
| Key loads (heads for 0084, 0085; charges for 0091) | $8k a hunt (Tier II); $30k a hunt (Tier III) | Gate 6 G's safari consumables row: 2% of the bracket's F00n per hunt (F003 $400k, F004 $1.5M; SB-073 critic B's Fix). Inside F088's exotic loads ($5k to $100k a load) |
| A full rig load for one event | Two pods' fills, for example $14.6k + $5.15k = $19.75k | Under 2% of the Death Race buy-in (A09: $1M plus the rig) |

---

## F. Sources carried

| Source | What it asks of Gate 18 | Here | How |
| --- | --- | --- | --- |
| SB-001 The Armoury Codex (adopted; Appendix D) | Family 11: "RPG-pattern, recoilless, grenade launchers, mortar, the harpoon gun, the flamethrower"; own handling per family; Codex +5%; prices under F080 | Carried | A, B, D. The Codex for family 11 covers the held weapons and the grenades, mines, charges and vehicle weapons (ED-357). SB-001's critics' one Fix ("tommy-pattern") is Gate 16's, not applicable |
| SB-073 The Quarry Lodge (adopted; lands at Gates 17, 18, 19, 26) | Keys outside Kit Rating, filed by kind, sold at a rumour-found Lodge against a Sign | Carried for the harpoon and nitrogen keys | KY rows 0084, 0085, 0091 (ED-362) |
| SB-073 critic A (Yes; no Fix) | Keys with no points, by type, at a rumour-found Lodge | Carried | KY class: no points, `game` NONE, `trick` NONE; `era_2` Found through Gate 11 |
| SB-073 critic B's Fix: "price the key guns (none given) and peg nets and loads to the boss's tier, since keys have no grade" | Prices for key guns and loads | Carried | K2 and K3 bands under Gate 17's key points (ED-362). Loads pegged at 2% of the bracket's F00n per hunt (E5). Nets are Gate 19's |
| SB-073 critic C's Fix: "SB-007 keeps silver loads, so silver shot stays Lodge-only for handloaders too" | Silver shot | Not this gate's | Gate 26's (Gate 17 ED-354). Harpoon heads and nitrogen charges are Lodge-only too (ED-362), on the same reading |
| SB-075 The House Rack (declined; lands at Gates 17, 18, 66, 71) | Sealed check-in; a House Rack in any bracket Troop 66 enters | Considered, not adopted | No check-in or rack is written. Its three critics' Fix ("only the troop draws from the House Rack; its arms still never move") is honoured where it touches this gate: no Troop 66 arm is a row (A), and nothing bought here is barred from a bracket by the troop |
| SB-063 The Street Card (declined) | A five-key card on every row | Considered, not adopted | Its critics' Fixes are honoured where they touch this gate: no accuracy key (P5); durability by price where a slot exists. The keys here are Gate 14's working keys plus ED-359's, for Gate 27 |
| SB-064 Band Edges (declined) | Non-point Edges per row | Considered, not adopted | The need it served (a cheap item that wins a job) is met by each row's numbers in E3's "wins at" column, with no Edge list |
| SB-074 Last Thirty (split, XQ-65) | Readable wear tells | Pending, marked | B's tells are working design pending Rachel |
| SB-003, SB-004, SB-007 (adopted) | Bench parts, Patina, ammunition | Linked | `idea_refs` SB-003 and SB-004 on ST, KY and VW rows. Rounds at Gate 26 (C) |
| MI-133 The Disappearing Guns (adopted; lands at sandbox Gates 18 and 24) | "Schematics for mortars, a recoilless gun, a pedestal machine gun, and a 'disappearing' turret for a base's defences (C.3 turrets)"; Era 2 schematics | Carried | Rows 0033 (heavy mortar), 0022 (tripod recoilless), 0105 (pedestal) and 0104 (disappearing turret). Each is found as a schematic, then built at the counter for its price (MI-121: a find is the right to buy what money then builds; ED-366). The range tables' scope finish is Gate 24's. The three critics are all Yes with no Fix line |
| MI-171 The Broken Arrow (adopted; MD-13: the casing appears, Rachel may veto) | The coreless bomb casing as a trophy | Sent | No WPN row: it is inert, so it is a trophy (TRP, Gate 53). Critic C's Fix ("the casing as a base trophy is Era 2 (C.14), and Rachel rules on the bomb itself") is carried to Gate 53 in ED-366. Critics A and B: Yes with no Fix |
| Map ideas, other | MI ideas landing in Gate 18 | None others | Gate 1 E and the Gate 2 addendum land only MI-133 and MI-171 in sandbox Gate 18. MI-053 (map canon: the nitrogen comes only from MI-050's tank farm) is kept on 0091 |
| XG-092 Every known weapon | The grounded catalogue at the stores by rank; Era 1 the story's | Carried | ST, OR, MT and VW rows; Gate 12 C to mark Gate 18's part at logging |
| XG-087 Section 9's weapons pass | Weapons and trunk inventory | Carried | Every row; carry per Gate 7 D1 and D2 |
| XG-042 The monster safari | Keys from each hunt's door | Carried | KY rows' `use_door`, `era_1` Nothing, `doc04_row` 100 |
| XG-063 and XG-021, the Death Race and Cradle Carnage; DOC-04 row 121 | Rig weapons and "every rack" paid in cash | Carried | RW and RF rows (ED-361); Gate 66 lists them in RIG `mounts` |
| XG-064 TOMORROW; DOC-04 row 122 | The mech's Heavy Ordnance | Carried in part | 0112 (the rotary pod) and 0113 (the depth-charge mortar, also a boat weapon) are rows; the rest of the hardpoint table is Gate 68's |
| XG-040 the Fist Club; DOC-04 row 96 | "Clinic dumpsters yield $0.00 pink soap demolition putty" | Carried | 0076: found, never sold, Era 2 Found, Era 1 Nothing. The Fight Club callback is kept by Rachel (Gate 3 A4) |
| XG-115 faction gimmicks | Faction weapons | Sent | Gate 21. 2 Fast 2 Familia's harpoons, the walkers' twin flamethrowers and the transformer harpoons link to the HG and FL rows here by kind |
| XG-036 and XG-122; GP-12 Troop 66 | The troop's arms never offered | Carried | No row (A). No blast harms a scout (ED-365; ED-011) |
| GP-10 Boss keys as weapons | How each key is found or bought | Answered for the harpoons and the nitrogen cannon | KY rows; bought at the Lodge against a Sign, found through rumours, never dropped (SB-073) |
| GP-15 Weapons in competitions | The Death Race's mounted guns | Answered | RW and RF rows (ED-361); Gate 66's hardpoints carry the points |
| GP-01, GP-02, GP-14 | A street scale; a choice at every band; every family | Carried | ED-359's keys with `hit_class` and `damage_class` (Gate 28 settles Gate 13's card reading, ED-314); E3; A, with the types left out named for Gate 28 |
| GDD Section 6 and C.14 | "Explosive harpoons" at the Poacher's; "Lab Coat liquid-nitrogen cannon" for the Blob | Carried | KY rows. The Poacher's back room is the Lodge's first door (Gate 17 ED-348; XQ-80) |
| GDD Section 7 (arsenal prep) | "RPGs/rocket launchers, Stinger surface-to-air missiles, a pressurized flamethrower, and a heavy machine gun bolted directly onto the pickup bed" | Carried by kind | 0001 to 0005, 0041 to 0043, 0101 (with Gate 17's 0092). "Stinger" is not used: 0005 is a "surplus shoulder-fired anti-aircraft missile launcher" (XO-13). The story's scenes stay the story's |
| GDD Section 8 (Cradle Carnage) | "Every rack of Homing Hellfires, Ricochet Bombs, Remote C4, .50-caliber depleted uranium belts, and boiler-plate repairs must be bought upfront with physical cash from your safe"; twin hood guns, cupolas, shotgun broadsides; liquid-nitrogen freeze-to-shatter | Carried | RW and RF rows; acceptance 5 (E5, Record). The belts are AMO.HVY for Gate 26; repairs are Gate 66's. The arena's freeze combo is Gate 66's rig special; 0091 is the safari key |
| GDD Section 8: Uncle Slag's contract | "Permanent free military ordnance refills" | Read, put to Rachel | XQ-82: the refills cover open-world on-foot ordnance only, never rig fills, so "every rack" stays paid |
| GDD Section 8's mech table | "Twin ... 30mm Rotaries", "Depth-Charge Mortar" | Carried in part | 0112 (XO-13's wording), 0113. The rotary pod "jams underwater without" a shroud (Gate 68) |
| GDD Appendix C.12 | The Alibi minibar "sells grenades at airport prices" | Linked | Gate 46 may stock GR rows at a markup; no new row |
| GDD Appendix C.3 | Base turrets | Carried | 0104 for Gate 89's defence places |
| Gate 17 ED-353 | Every vehicle, boat, turret and rig mount, and boat use of the tripod and crank guns | Carried | MT rows name 0081, 0082, 0083, 0091, 0092 and 0093 (A; ED-363) |
| Gate 14 ED-307 | The Megalodon's harpoons are Gate 18's harpoon guns | Carried | 0085 (Tier III), pending Gate 48 (XQ-83) |

---

## G. Decisions

| ID | Decision | Reason | Revisit |
| --- | --- | --- | --- |
| ED-357 | **Serial block and Codex.** Gate 18 claims serial block WPN.EXP.0001 to 0999. Sub-families sit in `family_class` in blocks with gaps: RL 0001 to 0010; GL 0011 to 0020; RC 0021 to 0030; MO 0031 to 0040; FL 0041 to 0050; GR 0051 to 0060; MN 0061 to 0070; DC 0071 to 0080; HG 0081 to 0090; NC 0091 to 0100; MT 0101 to 0110; VW 0111 to 0120; RW 0121 to 0130; RF 0131 onward. SB-001 family 11's Codex pages cover RL, GL, RC, MO, FL, HG and NC, with GR, MN, DC and VW; completing them gives +5% reload, or ready for thrown and placed items. MT, RW and RF have no pages | Gate 10 A1 (blocks, gaps) and A2 (one family); SB-001 | Gate 28 |
| ED-358 | **Classes and filing.** Row classes are ST, OR, KY, MT, VW, RW and RF. No row fills a Gate 6 competition slot, so all are G0 with tier by price. The filing follows Gate 10 A2's order, the first family named wins (E1): <br>– The underbarrel launcher is WPN.EXP, because WPN comes before ATT. <br>– Smoke, stun, irritant and firebomb grenades are EXP, because EXP comes before LSL. <br>– Mounts are here: Gate 10 C gives Gate 18 "mounted and vehicle weapons" and `applies_to`. <br>– The rotary pod is a WPN row: the catalogue comes before Gate 68's spec. <br>– Gate 66's RIG.HPT and RIG.AMR and Gate 68's mech hardpoints stay theirs. <br>– The Dark Stalker's EMP mine and harpoon coil stay the story's | Gate 10 A2, C, E1; Gate 6 D.2; Gate 17 ED-353 | Gate 28 |
| ED-359 | **Combat keys and wear.** `combat_stats` uses ED-303's keys and ED-322's `modes`. It adds `damage_class`, `blast_m`, `fuse_s`, `trigger` and `fuel_s` for weapons; `heat_s` and `cool_s` for rig weapons; and `arc_deg`, `cover_pct` and `fit_min` for mounts. Harm stays `more=PENDING:G27`, and mounts carry no harm key. Wear rates: <br>– street and vehicle weapons and mounts, 1% per fight (the disappearing turret, 1% per raid); <br>– keys, 0.5% per hunt (D.7); <br>– rig weapons, 2% per event (D.2); <br>– consumables, NONE | Acceptance (5) and the brief's stat card; Gate 6 D.2, D.7, E; Gate 16 a1 M-5 | Gate 27 |
| ED-360 | **Ladder readings.** Gate 14's S1 to S4 are kept. Gate 17's heavy ladder is read with its lower edges $1 above the graded ceilings: H1 $25,001 to $74,999; H2 $100,001 to $299,999; H3 $400,001 to $1,124,999. So no band's floor equals another band's ceiling. Tier is set by price: H1 tier 1, H2 tier 2, H3 tier 3. The putty is S0: found only, priced "Not cash" (the GDD's $0.00) | ED-212, ED-302, ED-346; Gate 10 B3; Gate 17 a1's band-edge minor | Gate 17's revision; Gate 92 |
| ED-361 | **The ordnance rule (acceptance 5).** <br>– Every rig weapon and every rack fill has a cash price and is sold Counter at Slag Bros Armoury. <br>– Fills are paid in full, in physical cash from the player's money (XC-01), before the event, with no credit. They are racked at the rig's base. <br>– During an event the only refills are the crane-dropped crates (Gate 66). <br>– Unspent fills stay racked for the next event, and are lost with the rig if it is cubed without hull cover (F070). <br>– Rig weapons sit at J8's tier-3 floor or above. Fills cost 1.3% to 3.7% of that floor, inside F080. <br>– On-foot rounds are AMO.EXP under F089's $500 cap; Gate 26 reads sealed guided missiles under F080 | GDD Section 8; Gate 4 F080, F089, J8, XC-01; Gate 6 D.2 and G | Gates 26, 66, 92 |
| ED-362 | **Keys.** The two harpoon keys and the nitrogen cannon are C.14 keys (ED-213). Tier II keys sit in K2 ($180,000 to $199,999) and Tier III in K3 ($675,000 to $749,999), just under Gate 17's key points (ED-347), so no price is shared. They are sold at the Quarry Lodge against a Sign (SB-073; ED-348). Loads (heads, charges) are AMO.EXP, Lodge-only, at 2% of the bracket's F00n per hunt: $8k for Tier II, $30k for Tier III | Gate 6 G; SB-073 and critic B's Fix; ED-347 | Gate 48 (XQ-83); Gate 92 |
| ED-363 | **Mounts.** Mounts name the Gate 17 guns they take (A). A gun stays its own row, and the mount's `applies_to` lists the guns and roster classes it fits. On a mount the gunner is a henchman, a crew member or the player, never the driver or the pilot. The exception is the rig's fixed hood guns and broadside, which the driver aims with the rig | Gate 17 ED-353; Gate 10 C; Gate 7 D2 | Gates 65, 66, 89 |
| ED-364 | **Store-rank doors and carry** (Gate 5 T5). Store ranks: <br>– **Stranger:** the plain grenades (smoke, stun, gas, firebomb) and the spearguns. <br>– **Known:** the fragmentation, blast, incendiary and adhesive grenades, the dynamite, the break-open, underbarrel and light-mortar launchers, the folding tube, the plain deck harpoon cannon, and the pickup and boat mounts. <br>– **Regular:** the reloadable rocket launchers, the pump and revolving launchers, the recoilless rifles, the medium mortar, the flamethrowers, the mines and the remaining charges, and the helicopter and pedestal mounts. <br>– **Friend of the House:** the guided launchers, the automatic launcher, the incendiary rockets, the anti-vehicle mine, the vehicle charge and the vehicle weapons; and, once MI-133's schematics are found, 0022, 0033 and 0104 (0105 at Regular; ED-366). <br>Counter only, except the spearguns (Both). `delivery` is Base for rows too heavy to hand over. Carry reads Gate 7 D1: thrown and small placed items take the belt's four throwable places; the anti-vehicle mine, satchel and vehicle charge fill the backpack; each heavy row states D1's cost | Gate 8 B3 ("at the stores by rank"); Gate 7 D1; Gate 17 ED-352's pattern | Gate 23 (XQ-79) |
| ED-365 | **Placed explosives in the open world.** <br>– A mine or charge the player leaves in the open world disarms 10 in-game minutes after the player is more than 300 m away. <br>– In the player's own base it is a base trap under Gate 89. <br>– Under R-8 no blast, fire, gas or stun of any row harms a minor or a Troop 66 scout. A scout in a blast is knocked down, gets up unhurt, and the troop marks the player (ED-011; D-60); Gate 27 writes how. <br>– A vehicle with a minor aboard cannot take or set off 0077 | R-8; ED-011; Gate 7 D1; GDD's zero-chore rule (C0 l) | Gates 9, 27, 89 (XQ-84) |
| ED-366 | **MI-133 and MI-171.** <br>– **MI-133's schematics.** The heavy mortar (0033), the tripod recoilless rifle (0022), the coast-battery pedestal (0105) and the disappearing turret (0104) are found as schematics in MI-133's batteries. Each find opens its row at the arms counter at the stated rank, for the stated price (MI-121). <br>– **MI-171's casing.** The coreless bomb casing has no WPN row. It is inert, so it is a trophy (TRP, Gate 53), Era 2 per MI-171 critic C's Fix, and Rachel may veto it (MD-13) | MI-133, MI-121; MI-171 and its critics; MD-13; Gate 10 E1 (filed by what it is) | Gate 53; Rachel |

---

## H. Questions

| ID | To | Question | Working assumption |
| --- | --- | --- | --- |
| XQ-82 | Rachel; Gate 66 | Uncle Slag's Winner's Contract grants "permanent free military ordnance refills", but Section 8 says every rack is bought upfront with cash. What do the refills cover? | Open-world, on-foot ordnance only: AMO.EXP rounds and this gate's OR rows, restocked free at the arms counter. Rig fills (RF) and anything inside Cradle Carnage stay paid (ED-361) |
| XQ-83 | Gate 48; Rachel | Which bosses list the harpoon keys (0084, 0085) and the nitrogen cannon (0091) in `key_kit`? And does XO-31's magnet cannon replace the Lab Coat cannon? | 0084 serves Tier II water bosses; 0085 serves the Megalodon (Tier III; Gate 14 ED-307), and the Kraken if Gate 48 agrees; 0091 serves the Slurry (C.14's Blob). If Rachel takes the magnet cannon, 0091 is renamed and keeps its ID (A1) |
| XQ-84 | Rachel; Gates 9 and 89 | Should placed explosives persist past ED-365's disarm rule? Can a base trap hit another player who visits a shared world? | No: they disarm as ED-365 says. A base trap hits raiders only, never an invited visitor (Gate 9) or a minor (R-8) |

---

## I. Links

- **Gate 6:** slots, D.2's rig slots, keys, wear (E, G).
- **Gate 10:** the schema; the Codes sheet for the EXP block; BOS `key_kit`; RIG `mounts`.
- **Gate 11:** the rumours that find the Lodge's doors.
- **Gates 14 to 17:** the shared ladders. E4's cross-catalogue pairs for Gate 28. Gate 17's mounted guns (A) and its band edges (ED-360).
- **Gate 19:** less-lethal items, nets, flares and tools.
- **Gate 21:** faction weapons. **Gate 23:** makers, counters, ranks (XQ-79). **Gate 24:** sights, clamps, shrouds, MI-133's range tables. **Gate 25:** finishes.
- **Gate 26:** AMO.EXP and AMO.HVY, and the per-round figures in E5. **Gate 27:** harm, blast fall-off, cover, the R-8 rule for blasts. **Gate 28:** balance sheet, the gap list (A) and E4.
- **Gate 37:** which doors a charge opens. **Gate 45:** noise and heat. **Gate 46:** the Alibi minibar. **Gates 47 to 49:** hunts, `key_kit` (XQ-83), the Megalodon tow. **Gate 53:** the MI-171 casing.
- **Gates 65 and 66:** vehicle fitting; rigs, racks, crates, hull cover (XQ-82). **Gate 68:** the mech. **Gate 89:** base traps and defence places (XQ-84). **Gate 92:** prices.

---

## Gate 14's minors, and Gate 17 a1's, read for this gate

**Gate 17 a1's minors** (from the brief; its findings file was lost, ED-356):
- **The placeholder mark.** It sits under R-10 at the top of the file.
- **Carry and delivery.** Every carry value names a Gate 7 D1 place, or a D2 roster class for mounted rows, and states the on-foot cost of anything heavy (B, D). Every `delivery` value is one of Gate 10's (Hand, Base, NONE).
- **Filing.** Every filing reason follows Gate 10 A2's order (ED-358).
- **Band edges.** No band's floor equals another band's ceiling (ED-360; E2).
- **Wording.** Every "only", "widest", "cheapest" and "fastest" in D and E3 was checked against the rows. Two false claims were corrected while writing: 0002 is the lowest price "of any rocket launcher", not of any launcher, and 0074 is the widest blast "of the charges", not of the gate.

**Gate 14's minors:**
- **M-1** (door narrower than its source). MI-133's door is kept as the source gives it: a find, then the counter (ED-366).
- **M-2** (prices checked in-gate only). Prices are checked against all 268 priced rows of Gates 13 to 17 (E2).
- **M-3** (question narrower than its decision). XQ-82 to XQ-84 are worded to match ED-361, ED-362 and ED-365.
- **M-4, M-15** (oddball tricks). No row carries a trick; keys are not tricks (C).
- **M-5** (SB-074 tells). Marked pending XQ-65 (B).
- **M-6, M-12** (false sentences; B's spans). B's spans and E's claims come from the script's output.
- **M-7** (wrong decision cited). Every ED cited was checked against G and the decisions log.
- **M-8** (rarity labels). No Limited or Unique row.
- **M-9** (pair carry). No pair is written.
- **M-10** (new names before Gate 3's screen). Slag Bros Armoury is on Gate 3's cleared list. The Quarry Lodge is SB-073's working name (Gate 17 ED-348). No other new proper name is used.
- **M-11** (notable types missing). A names the types with no row.
- **M-13** (field slips). XG-087 is in every row's `xg_rows`. `source` includes Web only where `sold_where` is Both. `idea_refs` names MI-133 on its four rows.
- **M-14** (NONE in the dominance check). Only keys both rows hold are compared (E2).
- **M-16** (a row reads as a boss key). Only the KY rows are keys. 0083's and 0113's notes say they have no key power.
- **M-17** (GP-01 and street wear). GP-01 is in F, and street wear is logged (ED-359).
- **M-18** (UI aids). No handling line draws a guide. Ranges come from sights, bubbles and dials on the weapon, and locks come as tones from the sight unit (B).

**Gate 13's R-1 (the same-price rule).** No Gate 18 row fills a graded slot, so ED-316's in-family rule and the cross-family table are not triggered (E1). No price is shared (E2).

---

## The minors read (R-8)

- No row describes harm to a minor. ED-365 states that no blast, fire, gas or stun of any row harms a minor or a Troop 66 scout. A scout is knocked down, gets up unhurt, and the troop marks the player (ED-011; D-60).
- 0077 cannot be fitted to or set off in a vehicle with a minor aboard.
- Troop 66's table-turrets, loader and badges are never offered and have no row (A; ED-350). SB-075's critics' Fix is honoured (F).
- Gate 7 D1's carry rows are used as written. None carries a person.

---

## Record (author's self-check)

| Item | Result |
| --- | --- |
| **K1** | 67 rows. Every Gate 10 field resolves for every row through C's field map and D. A script expanded each row: 45 B2 and B3 fields and 11 ext keys, 17 cells per row in D, none empty, no cell holding a value and a token. PENDING appears only in fields other gates own: `maker` (G23), `store` on counter rows (G23), `web_markup` (G92), `combat_stats` harm (G27) |
| **K2** | A covers every item of the roadmap's deliverable: rocket and grenade launchers, recoilless rifles, mortars, flamethrowers, mines, grenades, demolition charges with the pink soap putty, harpoon guns, and mounted and vehicle weapons with the Death Race's. It also covers SB-001 family 11, the GDD's named items, and Gate 17's mounted guns. Script: all 14 families in A have rows, and every row's family is in A. Rig parts and mech hardpoints are cross-referenced to Gates 66 and 68 |
| **K3** | E1: no graded row, and no price inside a graded band. E2: every band and tier checked; no shared price within the gate or with Gates 13 to 17; 366 ordered pairs checked, none dominated. E3: a "wins at" for every row, true by the numbers. E4: cross-catalogue pairs named for Gate 28 |
| **K4** | Every name is a kind, a period and a kind, or a generic term (stick grenade, satchel charge, limpet mine, recoilless rifle, depth-charge mortar). There is no maker, model code or nickname: "Stinger", "Hellfire", "C4" and "Mk" names are not used. The GDD's own names "pink soap demolition putty" and "Lab Coat liquid-nitrogen cannon" are kept (XS-01); Gate 3 F cleared "Ricochet Bombs" and "Remote C4" as generic. The Quarry Lodge is working (ED-348) |
| Phase 2 rule | Each family's handling model, skill rewarded, economy place and era: B |
| C0 a | B's depth paragraph, with numbers, doors and named rows |
| C0 b | No contradiction found with Gates 1 to 17, DOC-04 rows 96, 100, 121 and 122, or the map (MI-053's nitrogen source is kept). Uncle Slag's free refills against "every rack" is read and put to XQ-82 |
| C0 c | XG rows on every row. The keys, rig rows, rotary pod and putty carry `era_1` Nothing; no other row is above the Era 1 line |
| C0 d | F080, F088, F089, F070, J8 and Gate 6 G used as written. The heavy ladder's edges and the key bands are stated (ED-360, ED-362) |
| C0 e | K4 |
| C0 f | R-8: no row describes harm to a minor; no Troop 66 row; ED-365's rule for every blast; 0077's minor lock (the minors read, above) |
| C0 g | F: SB-001, SB-073, MI-133 and MI-171 carried with every Fix line; SB-063, SB-064 and SB-075 considered; SB-074 pending |
| C0 h | XQ-82 to XQ-84 are working assumptions, not decided. SB-074 is pending XQ-65. XO-31 is open (XQ-83). The Lodge's names wait for Gate 3 |
| C0 i | Gates 4, 6, 7, 8, 10, 12, 14, 15 and 16 read at their current versions. Gate 17 read on disk, in revision: E2 names its band edges, and its a1 findings file does not exist (ED-356). DOC-04 rows are from the export of 9 Dec (pending, R-9) |
| C0 j | No competition added. Section 8's cash-rationed racks are kept as the Death Race's tension: what the safe can pay for before the event. Gate 66 writes the broadcast moments |
| C0 k | Troop 66: XQ-11's working assumption held (ED-365; A) |
| C0 l | No chore. Reloads, set-up and fuel swaps are timed inputs inside a fight. Repair is a store or bay visit (Gate 6 E). Placed explosives disarm by themselves (ED-365), so there is no clean-up loop. Rack fills are a purchase, not a task |

### Criterion (5)

**The source.** GDD Section 8: "Every rack of Homing Hellfires, Ricochet Bombs, Remote C4, .50-caliber depleted uranium belts, and boiler-plate repairs must be bought upfront with physical cash from your safe—forcing smart drivers to ration unguided rockets or brawl over crane-dropped ammo crates." The evidence that Gate 18's ordnance prices match it and Gate 4:

1. **Every rack named in Section 8 has a priced row.**
   - Homing Hellfires: 0123 pod and 0131 fill, $14.6k.
   - Ricochet Bombs: 0125 and 0133, $8.9k.
   - Remote C4: 0126 and 0134, $6.15k.
   - Unguided rockets: 0124 and 0132, $5.15k.
   - The .50-calibre belts are AMO.HVY for 0121 and 0122, priced by Gate 26 under F089.
   - Boiler-plate repairs are Gate 66's armour repair, paid in cash under the same rule (C, `repair` for RW).
2. **"Bought upfront with physical cash from your safe."**
   - RW and RF rows are Counter only at Slag Bros Armoury, `cash` Any cash. All player money is physical (XC-01), so the purchase is paid from carried or safe cash.
   - Fills are paid in full before the event with no credit, and racked at the rig's base (ED-361).
3. **"Ration ... or brawl over crane-dropped ammo crates."**
   - Each pod fires only its fill: 4, 6, 8 or 12 rounds.
   - Guns fire 8 to 10 s before cooling.
   - The only mid-event refill is Gate 66's crane crates (ED-361; B).
4. **Gate 4.**
   - Rig weapons are $415k to $860k, inside J8's war-rig parts at tier 3 to 5 ($400k to $5M a part).
   - Fills are $5.15k to $14.6k, 1.3% to 3.7% of J8's floor, under F080.
   - On-foot rounds are under F089's $500 a round.
   - Key loads are inside F088's $5k to $100k a load.
   - A full two-pod load ($19.75k in E5's example) is under 2% of A09's $1M buy-in (E5).
5. **Stakes.** Fills lost with a rig cubed without hull cover (F070) are cash lost, as Section 8's "permanently cubed" says.
6. **Open.** XQ-82 reads Uncle Slag's "free ordnance refills" so that "every rack" stays paid. The sealed guided missiles of 0004 and 0005 sit above F089's cap and are left for Gate 26 under F080 (E5).
