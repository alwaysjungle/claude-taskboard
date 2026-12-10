# Gate 26: Ammunition and handloading: the Reloading Room *(catalogue and spec)* (version 2)

> **Status (version 2, 10 Dec 2026).** Revised against critic a1's REVISE (R-1 to R-3, M-1 to M-15; section "Version 2 changes" at the end). Gates 13 to 23 have all passed (Gate 23 at version 3, ED-487). Gate 24 is in revision at the same time and is cited by section only; nothing here edits it.

> **Placeholders (program R-10).** Every price, fee, time, step, percentage, distance, weight, count and chance in this gate is a tuning placeholder, marked once here. Each figure is still consistent: one price per item everywhere (no ammunition row shares a price with any priced row of Gates 13 to 24, and no row of Gates 13 to 24 moves). Every band, door, carry place and dearer-row step in F was checked by script over E. Gate 27 (combat model) and Gate 28 (balance sheet) retune the numbers. Gate 92 (economy audit) retunes the prices.

**What this gate is.** A catalogue and a spec. The catalogue is every ammunition row (catalogue `AMO`): game objects with a load card (what the load changes on its weapon's card, and what it costs in another stat), a price, a door, a carry place and a weight. The spec is the Reloading Room (adopted SB-007, with adopted SB-071's Batch Book and its three Fixes) as a game system. It covers the bench, saved recipes, batches, Leans, Consistency, the bill, and signature loads that forensics learn. It also sets the carrying rule for rounds (SB-007's "ammo is physical"), inside Gate 7 D1's places. Handloading here is a game system: a bench, kit slots, a time, a bill and a payoff. It never gives real-world reloading detail. There are no powders, charges, measurements or procedures. The bench's dial and gauge are in-world controls with abstract tells (A6).

**Owns.** One catalogue (Gate 10 A2: "AMO Ammunition and handloading, 26": "One family per WPN family (HGN, RFL, HVY ...); SPL special loads; CMP handloading components"). Ten families: **BOW, HGN, RFL, HVY, EXP, LSL, PRO, FAC** (one per WPN family that fires a load), **SPL** (special loads) and **CMP** (the bench and batch kits). Gate 13's melee family (MEL) fires nothing, and Gate 22's legends fire ordinary AMO rows (ED-418), so there is no AMO.MEL and no AMO.LEG. Each of the five legends that carries an AMO token is named, with its sub-family, in the `applies_to` of the ordinary rows it fires (ED-488, ED-489). Serials are grouped by sub-family in blocks of ten inside each family (ED-475), inside this gate's claimed block 0001 to 0999 of each AMO family (ED-493).

There are **134 rows** in 10 families: 42 street loads (ST), 17 period loads (BP), 6 contraband loads (CX), 25 ordnance loads (OR), 8 less-lethal loads (LL), 15 prototype loads (PX), 7 faction and plasma loads (FX), 3 key loads (KL), 2 hauled or crafted loads (HL), 3 rig rack fills (RG) and 6 bench rows (CM). The gate also owns:
- the **load card** and its working keys (ED-477);
- the **ammunition ladder** A0 to A6 under F089 and F088 (ED-476);
- the **ready load** and the carrying of spare rounds, inside Gate 7 D1 (ED-478);
- the **Reloading Room**: bench, kits, recipes, batches (ED-479);
- SB-071's **Leans** and **Consistency** with their Fixes (ED-490, superseding ED-480), and the **batch bill** that reads F089's "own components save 60%" (ED-481);
- **signature loads** and the forensics link (ED-482);
- the **key loads**: silver buckshot, the explosive harpoon heads, and the nitrogen charge as hauled cargo (ED-483; ED-362, ED-375 stand);
- the **special loads**: venom gel, the dense-core rig fill (the GDD's depleted-uranium belts), the plasma cell load, and the rig rack fills Gate 18 sent here (ED-484);
- the reading of every **hand-off** from Gates 14 to 22 (ED-485), with Gate 22's five legend tokens (ED-488, ED-489);
- **loads in Gate 6 competitions**, misfire wear and the safari hunt load's price reading (ED-491);
- **stores, makers, doors, Era 1 and legality** of loads (ED-486), with version 2's catalogue rules (serial block, the bench's Gate 4 reading, venom legality, XQ-82: ED-493).

**Does not own.** The weapons and every fixed fact on their cards (Gates 13 to 22; ED-316, ED-336, ED-368): magazine size, noise class, range class, hit class, `modes`, carry. A load moves numbers inside those classes and never changes one (ED-477, as ED-460 does for parts). It does not own: open-world harm values (`more=PENDING:G27`, Gate 27); attachments and the Bench (Gate 24; Gate 24's ammo slot is this gate's AMO and its calibre job stays inside one round family here); makers, counters, frisk odds, fences and heat (Gate 23; Gate 45); the Quarry Lodge, its doors, Signs and membership (Gate 47, ED-370); the boss sheets, `key_kit` lists, MI-052's silver run and MI-053's tanker haul (Gates 48 and 49); the capture loads HNT.CAP (Gate 19, ED-386); war-rig racks RIG.AMR (Gate 66); the base and its magazine room (Gate 89); web markups (Gate 92); the 1776 Flintlock Musket's issued draft kit (Gate 71).

**Needs (roadmap entry 26: Gates 13 to 22).** Gates 13 to 23 have all passed (Gate 18 at its post-park attempt 3, version 3, ED-456; Gate 23 at version 3, ED-487). Gate 24 (in revision at the same time as this version) is cited by section for noise radii, the Balance step and the ammo slot. If Gate 24 changes, the places to re-read are A1's noise radii, A5's open-world Hot cost and L's ammo-slot line; E's `maker` and `store` cells and A12 are to be rechecked against Gate 23 version 3 (L).

**Read for this gate.** Gate 10 (A1 to A3, B2 to B4, C, D's AMO sample, E1 to E4); Gate 4 (F080, F088, F089, I1, I14, J8); Gate 5 (T5, G); Gate 6 (B, C.6, D.2, D.7, E, G); Gate 7 (D1, D2); Gate 8 (XG-042, XG-063, XG-087, XG-092, XG-093, XG-137); Gate 12 (C, G: GP-08, GP-10); Gates 13 to 24 in full for every AMO token and every "Gate 26" line; Gate 13 findings a1 and a2 R-1 (the same-price rule; the shared-slot win and give-up table); the GDD (Sections 6 and 8; Appendix C.6, C.8, C.14; Appendix D); the sandbox idea ledger (SB-001, SB-006, SB-007, SB-014, SB-067, SB-071, SB-072, SB-073 and their critics); the map idea ledger (MI-050, MI-052, MI-053, MI-181); the conflict register (XC-10).

---

## A. The Reloading Room and the load card (the spec)

### A1. The load card (ED-477)

A load changes its weapon's card while it is loaded, and only inside the weapon's classes. The card shows the load's changes as arrows beside the weapon's numbers (the same arrows as Gate 24 A1). Working keys, for Gate 27 to retune:

| Key | Meaning | Values used |
| --- | --- | --- |
| `pen` | Cover and armour steps, against the weapon's own (Gate 27 reads hide as cover) | −1, 0, +1, +2 |
| `hit_step` | Hit class steps on an unarmoured adult or a monster's soft side; the weapon's hit class stays | −1, 0, +1 |
| `range_pct` | Effective range inside the weapon's range class | −60% to +110% |
| `group_pct` | Aimed spread (negative is tighter) | −20% to +70% |
| `noise_step` | Alert radius one step smaller on Gate 24 A1's radii (Silent 0, Low 20, Loud 120, Very loud 300 m); the noise class stays (ED-460) | −1 |
| `cone_pct` | Shot cone against the family's baseline (Gate 17 B), or `−100` for a single projectile | −100% to +40% |
| `projectiles` | Projectiles per shot (duplex, triplex) | 2, 3 |
| `pass` | Targets one projectile can pass through | 2 |
| `overpen` | `No` if the load never passes through a target or a wall | No |
| `trace`, `seen_m` | The path glows; every adult within `seen_m` sees the source | Yes; 300 m |
| `recover_pct` | Share of spent arrows, bolts, darts or spears picked up again | 0% to 80% |
| `reload_pct` | Reload time (negative is faster); the reload's timed beats stay (Gate 14 B) | −20% |
| `damage_class` | Only where the load changes it; only ED-359's classes (Blast, Fragment, Penetrator, Fire, Cold, Line, Pierce, Shot, Smoke, Stun, Irritant) and ED-385's (Impact, Net) | as rows |
| `blast_m`, `fuse_s`, `fire_s`, `stun_s` | ED-359's and ED-385's keys, as Gates 18 and 19 use them | as rows |
| `lethal` | `No`: a downed adult does not die (Gate 19) | No |
| `slow_pct`, `slow_s` | Venom: movement slowed on a hit | 30%; 4 s |
| `key` | `Yes`: a C.14 key load (ED-213), a finishing hit on one boss kind only | Yes |
| `fills` | Prototype and faction loads: a load fills the weapon this many times (ED-401) | 3 |
| `legal` | `No` for contraband (Gate 23 D7: confiscated and fined at a frisk) | Yes, No |
| `more` | Open-world harm | PENDING:G27 |

**Rules.** A load never changes a fixed fact. Magazine size, noise class, range class, hit class, `modes` and carry are the weapon's own (ED-316, ED-336, ED-368, as ED-460 reads them for parts). A load carries no rating points and fills no Gate 6 slot. In a Gate 6 competition its card effects follow A13's rule (Gate 6 C.6; ED-491); key loads are C.14's keys, not tricks (Gate 6 C.6, D.7; ED-213). It fills no Gate 6 slot of its own. A load has no Codex page, so the Codex bonus stays the weapon family's "+5% reload or recovery" (SB-001), not the load's. One load is in a weapon at a time. Swapping loads is a full reload (the weapon's reload time).

### A2. The ready load and carrying (ED-478; Gate 7 D1; XC-20)

SB-007: "Every round has weight. A full combat load (300 rifle rounds) weighs about 9 kg and slows you." Carry uses Gate 7 D1's places and their on-foot costs, unchanged:

| Where | What it holds | On-foot cost (Gate 7 D1) |
| --- | --- | --- |
| **The ready load** (rides with the weapon in its own D1 place: holster, belt or sling) | The weapon's load plus **three reloads** of one load type. A quiver for bows and crossbows (Gate 14). A shot or cap pouch for period arms. One belt fitted on a belt-fed gun. Launchers carry the loaded round only | None (it is part of the weapon carried) |
| **Pockets** | One small item: one box of handgun, small-bore or rifle-class rounds; a tin; a case of up to 10 heavy rounds; a pair of probe cartridges | None |
| **Holsters and belt** | Each launcher grenade (AMO.EXP.0011 to 0013) counts as one of the four throwables | None |
| **Backpack** | 5 kg of goods, ammunition included (300 rifle rounds is 9 kg, so it does not fit) | None |
| **Duffel, one hand** | 10 kg: spare belts, rockets, bombs, a fuel tank | Sprint −10%; one-handed weapons only |
| **Two duffels** | Both hands | No weapon; sprint −25% |
| **Trunk** (Gate 7 D2) | By the vehicle's class in kg | Vehicle only |
| **Base** | Everything, in the base's magazine room (a room for Gate 89 to place) | n/a |

So a rifle's ready load (one 30-round magazine and three reloads, 120 rounds, about 3.6 kg) costs nothing. A backpack holds about 160 more. SB-007's 300 rounds therefore means a duffel and its −10% sprint. **Reloading from spares** takes the weapon's reload time plus 2 s from the backpack or 3 s from a duffel (digging a box out). Reloading from the ready load or a pocket takes the weapon's own time. Heavy items whose row says "trunk only", "delivered to a base" or "racked" are never carried on foot.

Gate 7 D1 lets arms gates "refine weapon slots inside these limits". The ready load is read as part of the weapon in its slot, as Gate 14 reads a quiver and Gate 24 reads a fitted part. This is a refinement of D1, not a new place, so it is logged as **XC-20** in case the lead reads it as a widening.

### A3. Spending, dropping, recovering (ED-477)

Rounds are consumables (Gate 6 E: replaced, never repaired). A fired round is gone. Spent arrows, bolts, darts and spears can be picked up at `recover_pct` (a walk-over pick-up, no input). A downed armed adult drops their weapon with its loaded rounds (Gate 23 D3's drop rules), never a box. Spare boxes are lost with the bag they are in, as Gate 7's other carried goods. Ammunition shipments are contract cargo (SB-007, C.12; Gate 92 audits the cargo values).

### A4. The Reloading Room bench (ED-479)

| Item | Rule |
| --- | --- |
| **Bench** | AMO.CMP.0001 ($4,850), installed at any base the player holds (any plot, Gate 5). One bench per base. Era 2. It never wears and is never repaired; a bench (or kit) lost when a base is raided (Gate 9) is bought again at its price (ED-493) |
| **Kits** | A kit fits the bench and opens a family's batches: handgun (0002), rifle (0003), shell (0004), heavy and belt (0005, which needs 0003), period (0006). Kits never wear |
| **What it makes** | Only rows whose `components` names a kit (E); their `source` includes Craft. Silver's Craft is MI-052's foundry run and the venom's is the kill (A9, A10), never the bench. Never contraband (AP, incendiary, explosive), never ordnance, never a key load, never silver (SB-073 critic C's Fix), never a prototype, faction or plasma load |
| **Recipe** | A recipe is one load row plus at most one Lean (A5), saved with a Consistency grade (A6) and a name the player types for the box label. Saving takes one dial read (A6). A base bench holds 12 recipes. Recipes travel in the crew Locker (Gate 9) |
| **Batch** | Hold Use 2 s on a saved recipe. A batch is 100 rounds, shells or balls, 24 arrows or bolts, or one belt. It takes **1 in-game hour, unattended**: the player leaves and does anything else (no chore, XG-137). Finished boxes go to the base's magazine room |
| **Bill** | Components are billed when the batch starts, as a share of the **base bill** (A7). No component is bought, carried or stocked: the bench orders what it needs |
| **Queue** | One batch at a time per bench. A second base doubles the rate |

### A5. Leans (ED-490, superseding ED-480; SB-071 and critic A's Fix; XC-22)

A Lean is one setting on a recipe. In the open world each gains one step and pays one step, in the load card's terms (A1). "Stopping", "Reach", "Handling" and "Tempo" are SB-071's labels for load-card steps here; none of them is a Gate 6 rating outside a Gate 6 competition (and Gate 6 has no Handling or Tempo rating at all):

| Lean | Gain (open world) | Cost (open world) | Bill (A7) | Dial band (A6) |
| --- | --- | --- | --- | --- |
| **None** (plain) | No gain over the store load | Consistency may be below A | 70% | Centre of green |
| **Hot** | +1 Stopping: `hit_step +1` on unarmoured adults and monsters | −1 Handling: recoil recovery 8% slower (Gate 24 A1's Balance step); weapon wear ×1.5 | 120% | Upper amber |
| **Soft** | Quiet Edge: alert radius −25%, inside the noise class (it never changes the class, ED-460) | −1 Reach: `range_pct −10` | 100% | Lower green |
| **Long** | +1 Reach: `range_pct +10` | −1 Tempo: follow-up shot 0.05 s slower | 110% | Upper green |
| **Thrift** | Bill 40% of the base bill (F089's 60% saving) | −1 Stopping: `hit_step −1` | 40% | Low green |

**Wear cap (SB-072 critics B and C's Fix; ED-491).** Hot's ×1.5 wear, SB-072's ×1.5 issued crew wear and a D recipe's misfires (A6) do not stack: a weapon's wear in one fight is capped at ×1.5 its row's wear per use, Gate 6 G's +50% edge.

**In a Gate 6 competition (one rule for every Lean; ED-490).** In any game Gate 6 grades (the safari's rifle slot, D.7, among them), **a Lean moves no rating and no card number**: a recipe fires as the plain store load it copies, and counts as that load. So Hot gives no +1 Stopping power, Long no +1 Reach, Soft no Quiet Edge and Thrift no −1 there, and every grade keeps its Gate 6 G total exactly (no point gained, none lost, no Spread used). The bill, the Consistency grade and its misfire chance still apply, since they are not ratings. This is how SB-071 critic A's Fix is met: its stated aim is that Hot "costs no point and passes the grade total (Gate 6 G)", and in a competition Hot now gains no point, so the total passes; the Fix's means ("add −1 Handling") is kept as Hot's open-world cost, where it buys the open-world +1. The gap between the Fix's literal means and Gate 6's ratings is logged as **XC-22**. Store loads have no Lean.

### A6. Consistency and the Push dial (ED-490; SB-071 critics B and C's Fixes; SB-007's pressure signs)

Consistency is read **once per saved recipe**, never per batch and never as a rhythm prompt.
- When saving, the player turns the bench's **Push dial** (a brass-bezelled needle gauge with a green band, an amber band and a red band) to the Lean's band. Then they fire one test round into the bench's catch box.
- The gauge shows three **tells**, in-world and abstract: how the needle settles (steady, a flicker, a hard swing), how the press lever feels (a controller rumble: none, light, heavy) and the colour of the test shot's flash (white, yellow, red). The tells show which side of the band's centre the needle sits.
- The player may nudge the dial **once** and fire a second test round. Then the grade locks.

| Grade | Where the needle locks | Misfire chance per round |
| --- | --- | --- |
| A | The centre of the Lean's band | Never |
| B | Inside the band, off centre | 1 in 1,000 |
| C | The band's edge | 1 in 200 |
| D | Outside the band (in red for a Hot recipe) | 1 in 50; each misfire also costs the weapon one more use's wear, inside A5's ×1.5 cap (ED-491) |

A misfire is a dead round. Pressing Reload clears it in 1.5 s. Store ammunition is always A and has no Lean. A recipe can be re-read at any time (a new save, a new label), which also breaks a forensics link (A8). Reading the tells well is a skill (field 10). No real-world sign, figure or step is shown; the dial and its tells are game controls.

### A7. The bill, and F089's saving (ED-481; XC-18)

The **base bill** for a batch is the Stranger list price of the same quantity of the store load the recipe copies. For example, 100 service rounds (AMO.HGN.0011, $59 a box of 50) is $118. The bench charges the Lean's share: plain 70% ($83), Hot 120% ($142), Soft 100% ($118), Long 110% ($130), Thrift 40% ($47). Shares are rounded to whole dollars.

Gate 4 F089 reads "own components save 60%". SB-071 makes 40% of store cost Thrift's, at −1 Stopping. Here the full 60% saving is **Thrift's**, and the other Leans save less or cost more. That narrows F089's saving to one Lean, so it is logged as **XC-18**, not decided past Gate 4.

### A8. Signature loads and forensics (ED-482; XQ-104)

A saved recipe's label is the player's **signature load**. Crewmates can copy it from the Locker. A recipe with a Lean that is used in **three jobs** inside one C.13 heat area is **linked**. The area's police learn its label, and posters name it ("the green-tip handloads"). A linked recipe's rounds found on the player at a frisk add Heat in that area (Gate 45 sets the amount). Re-saving the recipe (a new read and label) breaks the link. Store loads and plain recipes never link. The link works only through C.13's heat (Gate 45), never through a marker.

### A9. Key loads (ED-483; ED-362, ED-374, ED-375 stand; XC-10)

| Row | Boss kind | Where | Price |
| --- | --- | --- | --- |
| AMO.SPL.0001 silver buckshot, one hunt (10 shells) | The Wolfman (C.14; Tier II; Gate 48) | **The Quarry Lodge**, any of its doors (ED-370), sold only against a Wolfman Sign (ED-367, ED-374). **Or MI-052's run**: steal the Back Nine's silver and have it melted into buckshot at any Iron Cradle foundry, then return before the moon sets. Gate 48 writes the run | $8,340 a hunt, in Gate 19 ED-387's key band KN2 ($8,001 to $8,800, Tier II), per SB-073 critic B's Fix ("peg nets and loads to the boss's tier"). The run's shells cost no cash |
| AMO.EXP.0053 explosive harpoon head, Tier II | The Tier II water kind whose `key_kit` lists WPN.EXP.0084 (ED-374) | The Quarry Lodge, to a holder of 0084, against that kind's Sign | $8,000 a hunt (ED-362, stands) |
| AMO.EXP.0054 explosive harpoon head, Tier III | The Megalodon (WPN.EXP.0085, ED-374) | As above | $30,000 a hunt (ED-362, stands) |
| AMO.EXP.0055 | Shoulder harpoon and reel line, 1 | OR | AMO.EXP (harpoon); Harpoon; 1 | $148 (Ammunition ladder A2 (ED-476, under F089)) | Liberty Hollow Firearms Co. | Liberty Hollow Firearms Co. counter; Both | D1 at Stranger | NONE | Store; Web; Steal | Uncommon | Nothing (it fits only a legend, XG-093) | Ready: one harpoon loaded, three spares clipped along the gun (one long gun place, Gate 22 0022's sling); 2.2 kg | damage_class=Line;recover_pct=60;legal=Yes;more=PENDING:G27 | A plain line harpoon: the hit holds on the gun's own line and reel (Gate 22 0022's reel_m is the weapon's Trick, not the load's); not a key, never a finishing hit (ED-418) | Lost when the line parts; one gun only | WPN.LEG.0022 (the Kraken Harpoon, a shoulder line-fired harpoon gun: Gate 22's AMO.EXP token read as AMO.EXP (harpoon), ED-488) | NONE | NONE | A short barbed steel harpoon with a hinged toggle head, a spliced eye at the tail and a hank of waxed line, in a canvas roll | The ordinary load Gate 22 0022 lacked (ED-488); 0052 is the deck cannon's and stays boat-only |
| AMO.EXP.0061 nitrogen charge, one hunt | The Slurry (WPN.EXP.0091) | **Never sold** (ED-375): hauled from MI-050's tank farm through MI-053's tanker haul (Gate 48) | Not cash; $8k a hunt cargo value for Gate 92 |

- **Silver and the bench.** The bench never makes silver; silver shot stays Lodge-only for handloaders (SB-073 critic C). MI-052's foundry melt is not a bench and not the player's handloading, so both hold. That is XC-10's working reading: the clubhouse silver is the only raw silver, and the Lodge sells finished loads made from it. The Lodge holds **one hunt's silver per member per full moon** (XQ-105, working). One MI-052 run makes **two hunts'** shells (XQ-105, working).
- **What silver does.** The shells fire from any Gate 17 shotgun (ED-354). On the Wolfman they are the finishing hit. Against anything else they are heavy buckshot.
- **Rating points.** No key load carries rating points or fills a slot (Gate 6 G: "Keys (C.14): No points; required for one boss").
- **Smaller hunts.** C.14's "won from smaller hunts" gives Signs, leads or cash, never a key load (ED-370).

### A10. Special loads, rig fills and sealed missiles (ED-484)

- **Venom gel (AMO.SPL.0002).** The GDD's venom (Section 6; SB-007's "gel-poison").
  - Source: crafted from a kill of the Brood (SB-014; Gate 49), Not cash.
  - Use: one tin coats 50 rounds, darts or arrows of any family at the bench (one 2 s hold, no kit needed). A coated hit slows an adult's movement 30% for 4 s.
  - Limits: no effect on the Brood or on any boss; it never harms a minor (R-8).
  - Legality: `legal=No`; the tin and coated rounds are contraband at a frisk (A12).
  - The GDD's "venom melee coating" for blades is a different item, named for Gate 28 and Gate 49 (the Brood's crafted gear, Gate 10 B4's BOS `crafted_gear`) (L).
- **Rig rack fills (AMO.HVY.0071 to 0073).** These are Gate 18's RW guns' fills (Gate 18 C's calibre map: 0121 and 0122 fire AMO.HVY heavy belts; 0127 fires AMO.HVY shells). They follow ED-361 in full:
  - sold Counter at Slag Bros Armoury, paid upfront in physical cash and racked at the rig's base (RIG.AMR, Gate 66);
  - unspent fills stay racked, and are lost with the rig if it is cubed without hull cover (F070);
  - priced at 1.3% to 3.7% of J8's $400k tier-3 floor, under F080.
- **The dense-core fill (0072).** The GDD's ".50-caliber depleted-uranium belts" (Section 8) as a game load: Penetrator, `pen +2`, at $9,360 (2.34% of the floor). It files in AMO.HVY, not SPL: Gate 10 A2's order gives the first family that fits (ED-475).
- **Crane-dropped crates.** These are the only refill during an event (Gate 66).
- **Sealed missiles (AMO.EXP.0003, 0004).** The missile and its tube are the round. They are read under F080 as ED-361's last line asks (also inside F088's band).
- **The plasma cell load (AMO.SPL.0003).** Gate 16 ED-335 files RFL.0011's cells AMO.SPL. Three 24-shot cells for the stolen, Unkeyed piece. A keyed piece's cells are billed by the Chrononauts' quartermaster (ED-406).

### A11. Hand-offs adopted (ED-485)

Every working figure a passed gate sent here is adopted, at its figure, unless it collided with a priced row. Then it moved by the smallest step, logged in ED-476:
- Gate 18 E5: launcher grenade $45 to $46; mortar $70, $150, $420 to $72, $153, $427; reloadable-launcher rocket $240 to $243. The 1940s rocket $190, recoilless $320 and fuel $60 stand.
- Gate 19 E6: the per-round figures are kept and boxed. Beanbag $6 and rubber $5 a shell are boxed as 12 at $71 and $61 ($5.92 and $5.08 each), since 12 × $6 = $72 and 12 × $5 = $60 are taken.
- Gate 20 E6: 13 AMO.PRO loads at their figures. A load fills its weapon three times (ED-401). Web only.
- Gate 21 E6: 6 AMO.FAC loads at their figures. Web only, as fenced quartermaster stock. Keyed pieces take none (ED-406).
- Gate 22: legends fire their kind's ordinary rows (ED-418); there is no legendary load. Five legends carry AMO tokens, each named with its sub-family in the rows it fires (ED-488): 0011 (1880s single-action revolver) and 0012 (1900s two-barrel derringer) fire AMO.HGN (heavy), as Gate 15's six-gun 0002 and over-under derringer 0032 do (HGN.0001 to 0003); 0013 (1940s bolt rifle) fires AMO.RFL (full-power), as Gate 16's bolt rifles do (RFL.0021 to 0023, 0025, 0026, 0051, 0052); 0022, the Kraken Harpoon, fires the new ordinary shoulder harpoon AMO.EXP.0055 ($148), since no row of its kind existed (0051 is the spearguns', 0052 the boat-only deck cannon's, 0053 and 0054 are Lodge-only key heads); 0032, the Vespers Mortar, carries AMO.EXP but is a 1700s hand mortar, whose ordinary shell is AMO.BOW.0061: its token is read as AMO.BOW (shell) (ED-489; XC-21). The legends' own card keys always stand (a load never changes a fixed fact, A1).
- Gate 18's XQ-82 (working): Uncle Slag's Winner's Contract restocks open-world, on-foot ordnance free at the arms counter: AMO.EXP rounds and this gate's OR rows. So for a contract holder field 14's AMO.EXP costs fall to nothing on foot. Rig fills (RG) and anything inside Cradle Carnage stay paid (ED-361), and so do key loads (EXP.0053, 0054, SPL.0001: Lodge-only against a Sign; EXP.0061: hauled), which are keys, not ordnance refills (ED-493).

### A12. Stores, makers, doors, Era 1 and legality (ED-486)

- **Makers** are Gate 23's houses, for Gate 23 to confirm. Counter stock is at the nine arms counters (Gate 23 D10) at the row's T5 door. Period loads are at Pell & Quarrel. Bench rows and hardware loads are at Copperbend Tool & Powder Co. The Poacher's Butcher Shop stocks safari and big-bore loads.
- **Doors.** Each weapon has at least one load at or before its own door. Each street sub-family's plain load opens at Stranger, or at its weapon's door where that is later (Gate 17's belts and heavy rounds: Known to Friend; Gate 18's ordnance: Known to Friend). Dearer variants open at Known or Regular. The checks are in F5.
- **Contraband.** Armour-piercing, incendiary and explosive rounds are `legal=No`. They are Web only, delivered to a base, never sold at a counter, and confiscated and fined at a frisk (Gate 23 D7). This is XQ-103's working assumption. Prototype, faction and plasma loads are also `legal=No`, as their weapons are. **Venom** is `legal=No` too: the gel tin (AMO.SPL.0002) and any rounds, darts or arrows coated from it are confiscated and fined at a frisk (Gate 23 D7), though the tin is never sold (ED-493).
- **Era 1.** Ordinary bought ammunition is the story's (SB-007: "Era 1 for ordinary bought ammo"; XG-092). The Reloading Room, every key, special, prototype, faction and rig load, and the dense-core fill are Era 2 only. Nothing above the 19.1 line is shown in Era 1.

### A13. Competitions and the Codex (ED-477, ED-490, ED-491)

- **No points.** No ammunition row fills a Gate 6 competition slot or carries rating points (G0).
- **Card effects in a Gate 6 competition (Gate 6 C.6).** C.6 makes every gear effect that is not a rating point a trick, keys excepted. So that no load becomes an uncounted trick, in any game Gate 6 grades **every load fires as its sub-family's plain load**: its card effects (a soft-point's `hit_step +1`, a hard-cast's `pen +1`, a match round's group) are off, and a recipe's Lean is off (A5). Keys are not tricks and keep their one job (D.7). The owner gates may make one named load effect legal as a trick in their own game, worth its stated points under C.6, and say why: **Gate 47** for the safari's graded rifles (RFL.0011 on LV 0023 to 0025, RFL.0022 on BL 0034 to 0042, HGN.0031 and 0032 on HGN 0021 to 0024, HVY.0041 and 0042 on AM 0114 to 0116) and **Gate 66** for the Death Race's racks (the dense-core fill's `pen +2`). Until they rule, the plain-load rule stands (ED-491).
- **The safari hunt load.** A recipe may be loaded for a hunt, and it counts as the plain hunt load (A5). The hunt load's price is **this gate's own reading**, logged for Gate 47: 2% of the same grade's rifle price per hunt, by analogy with Gate 6 G's line for safari consumables, which names only bait, tranquillisers and nets. Gate 47 writes the hunt loads as AMO rows in its own serial block (Gate 10 C, entry 47; ED-493).
- **The Death Race.** The racks are RIG.AMR's points. The rounds in them are consumable (Gate 6 D.2), so the RG rows carry no points.
- **Codex:** as A1.

---

## B. Coverage by family (K2)

| Family | Sub-families (calibre classes) | Rows | What passed gates sent here | SB-007's thirty types covered here |
| --- | --- | --- | --- | --- |
| **AMO.BOW** | arrow; bolt; atlatl dart; blowgun dart; ball; ball and cap; shot; shell; air-rifle ball; (black-powder duelling ball is AMO.HGN, below) | 16 | Gate 14's calibre tokens; Gate 22's Vespers Mortar (0032, a hand mortar: its AMO.EXP token read as AMO.BOW (shell), BOW.0061; ED-489, XC-21); MI-181's duelling loads (Gate 2 D field 15) sit in HGN; the 1776 musket's issued kit is Gate 71's | chain shot (0043); paper cartridge (0042) |
| **AMO.HGN** | heavy; service; light; big-bore; small-bore; rifle-class; black-powder duelling ball | 16 | Gate 15's tokens; Gate 16's pistol-calibre SMGs and carbines (ED-343); Gate 22's revolver 0011 and derringer 0012, AMO.HGN (heavy) (ED-488); Gate 2 D field 15 | FMJ (ball rows); hollow-point (0002, 0012, 0022); soft-point (0031); subsonic (0003, 0013); frangible (0014); armour-piercing (0015) |
| **AMO.RFL** | rimmed rifle; big-bore; full-power; intermediate; light carbine | 15 | Gate 16's tokens; Gate 17's rifle-calibre guns merged here (ED-353; XC-19); Gate 22's bolt rifle 0013, AMO.RFL (full-power) (ED-488); SB-006's duplex and triplex (ED-401) | tracer (0024, 0033); incendiary (0026); match; duplex and triplex |
| **AMO.HVY** | shell; punt charge; intermediate belt; full-power belt; black-powder cartridge; heavy; subsonic; anti-tank; big-bore express | 23 | Gate 17's tokens; Gate 18 RW's belts and shells (ED-361) | birdshot (0001); buckshot sizes (0002, 0003); slug (0004); sabot (0005); flechette (0006); dragon's breath, as incendiary spark shells (0007); rock-salt (0008); explosive (0042); tungsten core, as the dense-core fill (0072) |
| **AMO.EXP** | rocket; guided missile; launcher grenade; recoilless round; mortar bomb; fuel; incendiary rocket clip; spear; harpoon; explosive harpoon head; nitrogen charge; autocannon belt; 30 mm drum; depth charge | 28 | Gate 18 C's calibre map and E5's figures; ED-361's sealed missiles; ED-362's heads; ED-375's charge; Gate 19's sponge and baton rounds; Gate 22's Kraken Harpoon 0022, AMO.EXP (harpoon), its new row 0055 (ED-488) | harpoon bolts (0052 to 0055); boss loads (0053, 0054, 0061) |
| **AMO.LSL** | probe cartridge; pepper ball; beanbag and rubber shells; street net cartridge; street dart; flare; nail strip | 8 | Gate 19 E6 | rubber (0004); beanbag (0003); tranquilliser: street darts (0006); hunt sedatives are HNT.CAP (Gate 19, ED-386) |
| **AMO.PRO** | one load per Gate 20 line | 13 | Gate 20 E6; ED-401 | |
| **AMO.FAC** | one load per Gate 21 line | 6 | Gate 21 E6; ED-406 | |
| **AMO.SPL** | silver buckshot; venom coating; plasma cell | 3 | Gate 17 ED-354; Gate 16 ED-335; GDD Section 6 | silver (0001); gel-poison venom (0002) |
| **AMO.CMP** | bench; batch kits | 6 | SB-007's bench; SB-071 | +P: a **Hot** recipe (A5), not a store row |

**Every type of SB-007's list has a row or a reason.** "Nitrogen-cored" boss loads are read as the nitrogen charge (0061): the Slurry's key is a cold stream, not a round (Gate 18 0091). "Tungsten core" is the dense-core rig fill on war rigs, and AP on foot. "+P" is the Hot Lean.

**Every AMO token in Gates 13 to 24 has a row or a reason** (checked by script over the 491 WPN rows of Gates 13 to 22, Gate 22's legends included; version 2 reran it):
- Gate 13 has none.
- Gate 14's BW, XB, AT, BG, ML, FL, CB and PN tokens are BOW rows. FL 0088 (Citizen Strike's issued musket) is the one exception: its balls are issued with the draft (Gate 71), so no row lists it.
- Gate 15 and Gate 16's tokens are HGN and RFL rows.
- Gate 17's "AMO.HVY (full-power rifle)" tokens are AMO.RFL (full-power) under ED-353 (XC-19).
- Gate 18's map and Gate 19 to 21's hand-offs are listed above.
- Gate 22: five legends carry tokens (0011, 0012: AMO.HGN; 0013: AMO.RFL; 0022, 0032: AMO.EXP). Each is named with its sub-family in the `applies_to` of the rows it fires (A11; ED-488). The Vespers Mortar's AMO.EXP token is read as AMO.BOW (shell) (ED-489; XC-21). The other legends carry no token (NONE): blades, the bolt gun with recovered bolts, the gig, Greek Fire and the grid-fed Death Ray.
- Gate 23 names no load.
- Gate 24's ammo slot reads these families, and its calibre job stays inside one.

**Notable types no gate owns (for Gate 28).**
- the venom melee coating for blades (the GDD's Toads gear; Gate 28, with Gate 49, which owns the Brood's crafted gear under Gate 10 B4's BOS `crafted_gear`);
- a breaching shell;
- shot-shell rounds for handguns;
- blanks (props and the stage);
- a buckshot round for launchers;
- coloured tracer as a cosmetic (SB-007's "tracer colours"; Gate 25 may take it).

---

## C. Handling, skill, economy and era, per family (the Phase 2 rule)

| Family | Handling model (controls and timings) | Skill rewarded | Economy place | Era |
| --- | --- | --- | --- | --- |
| BOW | Loads ride in a quiver or pouch. Nocking and the black-powder reload beats are the weapon's (Gate 14 B). Recovery is a walk-over pick-up | Retrieving arrows between fights; choosing broadhead against blunt; the paper cartridge's faster period reload | A1, $26 to $98; the hand mortar's shells $123 | Era 1 the story's; Era 2 D1 |
| HGN | Magazine or cylinder reloads are the weapon's. Swapping loads is a full reload | Counting rounds; carrying the right load (hollow for flesh, AP for armour, subsonic for quiet) | A1 and A2, $50 to $187 a box | Era 1 the story's; Era 2 D1 |
| RFL | As HGN. Belts and stripper strips are the weapon's | Load against distance and cover; tracer's correction against being seen | A1 and A2; duplex and triplex A5 | As HGN; duplex and triplex Era 2, web |
| HVY | Shells load one at a time (Gate 17 B). Belts are fitted with a 2 s hold. Rig fills are racked before an event | Shell choice by range (birdshot to slug); belt and spare-can planning; deciding what the safe pays for before a race | A1 to A3 on foot; rig fills $5,320 to $9,360 an event | Era 1 the story's; Era 2 D1; rig fills Era 2 |
| EXP | One round per launcher load; mortar drop. Heavy items go by trunk or base | Round against target (blast, armour, smoke); hauling heavy items by vehicle | A1 to A5; heads $8k and $30k a hunt | Era 1 the story's (ordinary ordnance); keys Era 2 |
| LSL | As Gate 19's weapons | Non-lethal choice under heat (C.13) | A1 and A2 | Era 1 the story's; Era 2 D1 |
| PRO | One load fills the weapon three times (ED-401) | Rationing a $5k-plus load | A5 and A6 | Era 2, web |
| FAC | As PRO; only for Unkeyed pieces | As PRO | A5 and A6 | Era 2, web |
| SPL | Silver as buckshot; venom as a 2 s coat at the bench; plasma cells as FAC | Bringing the right key on the right night | KN2; Not cash; A5 | Era 2 |
| CMP | A4 to A8 | A6's dial read; recipe planning against forensics | A3 and A4 | Era 2 |

**Depth (minute one, hour ten, hour fifty).**
- **Minute one:** buy a box. The clerk says what it fits, and the box goes in a pocket.
- **Hour ten:** the player carries more than one load type for one gun, the pistol-calibre carbine (WPN.RFL.0072, which fires AMO.HGN (service)), and swaps by the fight: hollow-point (HGN.0012) for a street fight, AP (HGN.0015, web) for a car-door job, subsonic (HGN.0013) for a night entry. They have learned that a second box in the backpack costs 2 s to reach, and that a duffel full of belts costs sprint.
- **Hour fifty:**
  - The player runs a bench at two bases with six saved recipes for that carbine, among them a Soft service ball (HGN.0011) for quiet work, a Hot hollow-point (HGN.0012) for a bank and a Thrift ball for the lanes. (The store subsonics have no kit, so quiet handloads are Soft recipes.)
  - They read the dial to A on the first nudge, so their Hot rounds never misfire. They rotate recipes before three jobs in one area, so posters never learn a label.
  - On a full-moon night they choose between the Lodge's one box and MI-052's run.
  - Hour fifty is measured in field 10: the skill edge (3.0 s) beats the in-band kit gap (1.1 s, field 15).

---

## D. Row classes and the field map (K1)

Each row has one **class**, which sets most of its fields:
- **BP, period load:** bow, crossbow, black-powder and air-rifle loads (G0). Mostly at Pell & Quarrel.
- **ST, street load:** a store round of a modern family (G0), at the arms counters at its door. Also Web (Both).
- **CX, contraband load:** `legal=No`; Web only, to a base (A12).
- **OR, ordnance load:** Gate 18's launcher, mortar, fuel, spear, harpoon and vehicle loads (G0). Mostly Counter, at the maker's counter; the less-lethal launcher rounds and the spears are also on the web.
- **LL, less-lethal load:** Gate 19's loads.
- **PX, prototype load:** Gate 20's AMO.PRO and SB-006's duplex and triplex. Bates Defense, Web only.
- **FX, faction load:** Gate 21's AMO.FAC and the plasma cell load. Web only, fenced quartermaster stock, no maker.
- **KL, key load:** C.14 keys, sold at the Quarry Lodge against a Sign.
- **HL, hauled or crafted load:** Not cash. The nitrogen charge (hauled) and the venom gel (crafted from a kill).
- **RG, rig rack fill:** ED-361's rule.
- **CM, bench row:** the bench and the batch kits.

**Field map.** Every Gate 10 field, in Gate 10's order (B2, then B3, then AMO's `ext`), and where each row's value comes from. "Row" means the row table (E). A script expanded all 134 rows through this map to 51 fields (rerun for version 2) (28 B2, 17 B3, 6 ext). Every field was present on every row, no cell held both a value and a token, and the only `PENDING` tokens are `web_markup` PENDING:G92 and `more=PENDING:G27` inside `combat_stats`.

| Field | BP | ST | CX | OR | LL | PX | FX | KL | HL | RG | CM |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `id`, `name`, `era_2`, `use_door`, `doc04_row`, `source`, `store`, `sold_where`, `price`, `price_ref`, `rarity`, `art_brief`, `notes`, `combat_stats`, `applies_to`, `carry`, `calibre_class`, `load_type`, `special_effect`, `box_size`, `components`, `weight` | Row | Row | Row | Row | Row | Row | Row | Row | Row | Row | Row |
| `kind`; `catalogue`; `family` | Item; AMO; the id's family code | same | same | same | same | same | same | same | same | same | same |
| `line` | Own ID | same | same | same | same | same | same | same | same | same | same |
| `name_check` | Working: named by kind (Gate 3 A2) | same | same | same | same | same | same | same | same | same | same |
| `maker` | Row (a Gate 23 house, for Gate 23 to confirm) | Row | Row | Row | Row | Bates Defense Solutions | NONE (fenced quartermaster stock) | Row (heads: Tallis & Bramwell; silver: NONE, the Lodge's or a foundry's) | NONE | Slag Bros Armoury | Row (Copperbend; 0006 Pell & Quarrel) |
| `owner_gate` | 26 | 26 | 26 | 26 | 26 | 26 | 26 | 26 | 26 | 26 | 26 |
| `xg_rows` | XG-092; XG-087 | XG-092; XG-087 (Poacher's rows add XG-042) | XG-092; XG-087 | XG-092; XG-087 (0072 adds XG-064; 0055 is XG-093; XG-087) | XG-092; XG-087 | XG-093; XG-087 | FAC.0001, 0011: XG-038; XG-087. FAC.0021, 0031: XG-039; XG-087. FAC.0041: XG-037; XG-087. FAC.0051: XG-054; XG-087. SPL.0003: XG-037; XG-087 (Gate 21's lines' own XG rows) | XG-042 | XG-042 | XG-063 | XG-137; XG-087 |
| `idea_refs` | SB-007 (HGN.0061: MI-181) | SB-007; SB-071 where `components` names a kit | SB-007 | SB-007 | SB-007 | SB-006; SB-007 | SB-067 | SB-073; SB-007 (SPL.0001 adds MI-052) | EXP.0061: MI-050; MI-053. SPL.0002: SB-014; SB-007 | SB-007 | SB-007; SB-071 |
| `era_1` | The story's (XG-092; SB-007's Era line); BOW.0071 Nothing (the Odd Shelf is Era 2) | The story's (XG-092) | The story's (XG-092) | The story's (XG-092); EXP.0055 Nothing (it fits only a legend, XG-093) | The story's (XG-092) | Nothing (XG-093) | Row: Gate 21's (Nothing; 0051 Rumour, XG-054) | Nothing | Nothing | Nothing (XG-063) | Nothing (ED-479) |
| `web_markup` | PENDING:G92 where Both; NONE where Counter | PENDING:G92 where Both; NONE where Counter | PENDING:G92 | PENDING:G92 where Both (0012, 0013, 0051, 0055); NONE where Counter | PENDING:G92 | PENDING:G92 | PENDING:G92 | NONE | NONE | NONE | PENDING:G92 |
| `delivery` | Hand; Base for web orders | Hand; Base for web orders (ED-132) | Base | Hand; Base for web orders and for 0014, 0033, 0043, 0071 to 0073 (too heavy to hand over) | Hand; Base for web orders | Base | Base | Hand; 0054 Base | NONE | Base (racked at the rig's base) | Base (installed or fitted) |
| `cash` | Any cash | Any cash | Any cash | Any cash | Any cash | Any cash | Any cash | Any cash; MI-052's shells none | NONE (not bought) | Any cash (physical, from the safe; paid upfront, no credit: ED-361) | Any cash |
| `resale` | Never sold (consumable) | same | same | same | same | same | same | same | same | same | Store-new 70%; Fence ladder (Gate 4 I1) |
| `status` | Draft | same | same | same | same | same | same | same | same | same | same |
| `game` | NONE | NONE | NONE | NONE | NONE | NONE | NONE | NONE (a key feeds no Kit Rating, Gate 6 G) | NONE | NONE (RIG.AMR carries the points, Gate 6 D.2) | NONE |
| `slot` | NONE | same | same | same | same | same | same | same | same | same | same |
| `tier` | NONE (not C.6 stat gear, Gate 10 B3) | same | same | same | same | same | same | same | same | same | same |
| `grade` | G0 | same | same | same | same | same | same | same | same | same | same |
| `rating_points`; `spread`; `trick` | NONE | same | same | same | same | same | same | same | same | same | same |
| `max_condition`; `wear_per_use`; `max_loss_per_repair` | NONE (consumable) | same | same | same | same | same | same | same | same | same | NONE (does not wear) |
| `repair` | Replace | same | same | same | same | same | same | same | same | same | NONE (does not wear, so is never repaired; raid loss is A4's) |
| `consumable` | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | No |
| `upkeep` | NONE | same | same | same | same | same | same | same | same | same | NONE (no chores, XG-137) |
| `provenance` | No | same | same | same | same | same | same | same | same | same | same |

**Carry and `delivery`** use Gate 7 D1's places with their on-foot costs (A2). Each row's `carry` cell names its place: ready (with its weapon), pockets, belt throwable place, backpack, duffel (sprint −10%), trunk, racked or base. Its weight is per box in kg (`weight`).

**Filing reasons (Gate 10 A2's order: the first family that fits).**
- A load files in the AMO family of the WPN family whose weapons fire it.
- A load fired by weapons of several families files in the first family A2 names. The dense-core fill fires from Gate 18's RW guns but is a Gate 17 heavy round (Gate 18 C's calibre map), so it is HVY, not EXP. The rock-salt shell is a Gate 17 shotgun load (HVY), not LSL: Gate 19's guns take AMO.LSL shells only.
- **SPL** holds a load that a passed gate names SPL (silver, ED-213 and ED-354; plasma cells, ED-335), or one that fits several families at once (venom gel).
- **CMP** holds the bench and kits, as A2 names it.
- Gate 17's full-power rifle round files in AMO.RFL (full-power) with Gate 16's battle rifles (ED-353 allows the merge; XC-19). Its heavy-rifle and machine-gun belts stay AMO.HVY.
- SB-006's duplex and triplex rounds file in AMO.RFL (full-power), by what fits them, not in AMO.PRO (ED-401: "Duplex and triplex rounds are Gate 26's").
- Capture loads stay HNT.CAP (Gate 19, ED-386).

**Sub-family codes.** The `calibre_class` cell is "AMO.<family> (<sub-family>)", the token the weapon gates use. B lists them. Where a passed gate's token names a sub-family differently, it resolves here as follows (XC-19; no passed text changes):
- Gate 17's "AMO.HVY (full-power rifle)" (LM, SN) is AMO.RFL (full-power), under ED-353.
- Gate 17's "heavy-calibre" (0104), "anti-materiel" (AM) and "heavy machine-gun round" (0092) are one round family, AMO.HVY (heavy), so Gate 24's calibre job stays inside one family.
- Gate 17's "shell: shot and slug" is AMO.HVY (shell).
- Gate 18's "heavy machine-gun belt, Gate 17's" for the RW guns is AMO.HVY (heavy), as the rig fills.
- Gate 14's "AMO.BOW (ball or shell)" (ML) and "(ball or shot)" (FL) are AMO.BOW (ball) with (shell) or (shot), by row.
- Gate 16's "AMO.RFL (pistol)" is AMO.HGN (service), as ED-343 already says.

**Art briefs** describe a kind of box or round and an era, never one real product's look. Five briefs that drew a known product were varied (four before version 1, one in version 2):
- the full-power ball packet: a paper-wrapped packet with a stencilled lot number, not a known surplus label;
- the shotgun shell boxes: plain card with a print of a bird or a drawn salt cellar, not a known brand's livery;
- the reloading bench: a steel top, a press, a brass-bezelled dial and labelled drawers, not a known press;
- the rocket rounds: a cone-nosed warhead with folded fins and a grey nose stripe, not one service round's markings;
- the rocket-bullet load (AMO.PRO.0001, version 2, R-3): described by Gate 20's category word, with swept fold-flat tail fins and one flared exhaust bell, not the real 1960s rocket-pistol round's finless body and ported base, and with no real product name.

---

## E. The rows

Prices are game placeholders (R-10). `combat_stats` uses A1's keys. `store; sold_where` and `carry; weight` join two fields each. `components` names the bench kit that makes the row (A4), or NONE. B2 and B3 fields set by class are in D.

### AMO.BOW: arrows, bolts, darts and black-powder loads (16 rows)

| id | name | class | calibre_class; load_type; box_size | price (price_ref) | maker | store; sold_where | era_2 (door) | use_door | source | rarity | era_1 | carry; weight | combat_stats | special_effect | trade_off | applies_to | components | doc04_row | art_brief | notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| AMO.BOW.0001 | Field-point arrows, quiver of 24 | BP | AMO.BOW (arrow); Field point; 24 | $86 (Ammunition ladder A1 (ED-476, under F089)) | Pell & Quarrel, Period Arms | Pell & Quarrel, Period Arms counter; The Poacher's Butcher Shop; Both | D1 at Stranger | NONE | Store; Web; Craft | Common | The story's (XG-092) | Ready: rides on the sling with its bow (Gate 14: bow and quiver count as one long gun); 0.7 kg | pen=0;hit_step=0;recover_pct=60;legal=Yes;more=PENDING:G27 | NONE | No edge: the plain point | WPN.BOW (BW: 0051 to 0058) | AMO.CMP.0006 | NONE | Two dozen wooden shafts with plain steel points and dyed fletching, in a leather back quiver | NONE |
| AMO.BOW.0002 | Broadhead hunting arrows, 12 | BP | AMO.BOW (arrow); Broadhead; 12 | $79 (Ammunition ladder A1 (ED-476, under F089)) | Pell & Quarrel, Period Arms | Pell & Quarrel, Period Arms counter; The Poacher's Butcher Shop; Both | D1 at Stranger | NONE | Store; Web; Craft | Common | The story's (XG-092) | Ready: in its bow's quiver (Gate 14); 0.4 kg | pen=-1;hit_step=1;recover_pct=40;legal=Yes;more=PENDING:G27 | A hit on an unarmoured adult or a monster's soft side lands one hit class harder | One cover step weaker (pen −1); fewer recovered | WPN.BOW (BW: 0051 to 0058) | AMO.CMP.0006 | NONE | Twelve heavier shafts with three-bladed steel heads under a cork guard | NONE |
| AMO.BOW.0003 | Blunt arrows, quiver of 24 | BP | AMO.BOW (arrow); Blunt; 24 | $64 (Ammunition ladder A1 (ED-476, under F089)) | Pell & Quarrel, Period Arms | Pell & Quarrel, Period Arms counter; Both | D1 at Stranger | NONE | Store; Web; Craft | Common | The story's (XG-092) | Ready: in its bow's quiver (Gate 14); 0.7 kg | pen=-1;hit_step=-1;damage_class=Impact;lethal=No;recover_pct=80;legal=Yes;more=PENDING:G27 | Impact: knocks an adult down at up to 30 m (Gate 19 ED-385's class); a downed adult does not die | Never kills; one hit class lighter | WPN.BOW (BW: 0051 to 0058) | AMO.CMP.0006 | NONE | Rubber-capped blunt heads on plain shafts, bright yellow fletching | NONE |
| AMO.BOW.0004 | Fire arrows, 12 | BP | AMO.BOW (arrow); Incendiary; 12 | $98 (Ammunition ladder A1 (ED-476, under F089)) | Golden Carp Arsenal | Golden Carp Arsenal counter; Both | D1 at Known | NONE | Store; Web | Uncommon | The story's (XG-092) | Ready: in its bow's quiver (Gate 14); 0.5 kg | pen=-1;damage_class=Fire;fire_s=4;recover_pct=0;legal=Yes;more=PENDING:G27 | Fire (Gate 18 ED-359's class): sets a target or dry cover burning for 4 s; never recovered | Never recovered; one cover step weaker | WPN.BOW (BW: 0051 to 0058) | NONE | NONE | Shafts with a pitch-soaked wrap behind the head, lit from a striker on the quiver | NONE |
| AMO.BOW.0011 | Crossbow bolts, 24 | BP | AMO.BOW (bolt); Field point; 24 | $92 (Ammunition ladder A1 (ED-476, under F089)) | Pell & Quarrel, Period Arms | Pell & Quarrel, Period Arms counter; The Poacher's Butcher Shop; Both | D1 at Stranger | NONE | Store; Web; Craft | Common | The story's (XG-092) | Ready: in a quiver clipped to the crossbow's sling place (one long gun; the pistol crossbow's on the belt); 0.6 kg | pen=0;hit_step=0;recover_pct=60;legal=Yes;more=PENDING:G27 | NONE | No edge: the plain point | WPN.BOW (XB: 0061 to 0064, 0066) | AMO.CMP.0006 | NONE | Short stout bolts with steel field points and stiff vanes, in a bolt quiver | NONE |
| AMO.BOW.0012 | Broadhead bolts, 12 | BP | AMO.BOW (bolt); Broadhead; 12 | $83 (Ammunition ladder A1 (ED-476, under F089)) | Pell & Quarrel, Period Arms | Pell & Quarrel, Period Arms counter; The Poacher's Butcher Shop; Both | D1 at Stranger | NONE | Store; Web; Craft | Common | The story's (XG-092) | Ready: in the bolt quiver (as 0011); 0.35 kg | pen=-1;hit_step=1;recover_pct=40;legal=Yes;more=PENDING:G27 | A hit on an unarmoured adult or a monster's soft side lands one hit class harder | One cover step weaker (pen −1); fewer recovered | WPN.BOW (XB: 0061 to 0064, 0066) | AMO.CMP.0006 | NONE | Bolts with wide cutting heads under a foam guard | NONE |
| AMO.BOW.0021 | Atlatl darts, three | BP | AMO.BOW (atlatl dart); Field point; 3 | $42 (Ammunition ladder A1 (ED-476, under F089)) | Pell & Quarrel, Period Arms | Pell & Quarrel, Period Arms counter; Both | D1 at Stranger | NONE | Store; Web; Craft | Common | The story's (XG-092) | Ready: carried in the hand with the board (one long gun place, Gate 14); 0.6 kg | pen=0;hit_step=0;recover_pct=70;legal=Yes;more=PENDING:G27 | NONE | Three darts only | WPN.BOW (AT: 0011, 0012) | AMO.CMP.0006 | NONE | Three long flexible darts with stone-coloured points and long feathers | NONE |
| AMO.BOW.0031 | Blowgun darts, 20 | BP | AMO.BOW (blowgun dart); Field point; 20 | $26 (Ammunition ladder A1 (ED-476, under F089)) | Pell & Quarrel, Period Arms | Pell & Quarrel, Period Arms counter; Both | D1 at Stranger | NONE | Store; Web; Craft | Common | The story's (XG-092) | Ready: a tube pouch on the belt (no place taken); 0.05 kg | pen=0;hit_step=0;recover_pct=50;legal=Yes;more=PENDING:G27 | No effect of its own: sedative loads are HNT.CAP (Gate 19); venom gel (AMO.SPL.0002) can coat these | Pea-shooter harm alone; coat them for effect | WPN.BOW (BG: 0021, 0022) | AMO.CMP.0006 | NONE | Twenty thin darts with cotton-tuft tails in a bamboo tube | NONE |
| AMO.BOW.0041 | Round ball and wads, pouch of 30 | BP | AMO.BOW (ball); Round ball; 30 | $33 (Ammunition ladder A1 (ED-476, under F089)) | Pell & Quarrel, Period Arms | Pell & Quarrel, Period Arms counter; Both | D1 at Stranger | NONE | Store; Web; Craft | Common | The story's (XG-092) | Ready: a shot pouch on the belt (no place taken); 0.6 kg | pen=0;hit_step=0;legal=Yes;more=PENDING:G27 | NONE | No edge: the plain load | WPN.BOW (ML: 0071, 0072; FL: 0081 to 0083, 0085, 0086, 0089) | AMO.CMP.0006 | NONE | Grey lead balls and cloth patches in a stitched leather pouch | NONE |
| AMO.BOW.0042 | Paper cartridges, 20 | BP | AMO.BOW (ball); Paper cartridge; 20 | $47 (Ammunition ladder A1 (ED-476, under F089)) | Pell & Quarrel, Period Arms | Pell & Quarrel, Period Arms counter; Both | D1 at Known | NONE | Store; Web; Craft | Common | The story's (XG-092) | Ready: a cartridge box on the belt (no place taken); 0.5 kg | pen=0;hit_step=0;reload_pct=-20;legal=Yes;more=PENDING:G27 | Reload 20% faster on a flintlock or matchlock (the whole charge comes in one wrap); the reload's timed beats stay (Gate 14 B) | Dearer than loose ball; no harder hit | WPN.BOW (ML: 0071; FL: 0081 to 0083, 0085, 0086, 0089) | AMO.CMP.0006 | NONE | Twenty twisted paper tubes in a tin-lined cartridge box with a flap | NONE |
| AMO.BOW.0043 | Chain shot, 10 charges | BP | AMO.BOW (ball); Chain shot; 10 | $58 (Ammunition ladder A1 (ED-476, under F089)) | Pell & Quarrel, Period Arms | Pell & Quarrel, Period Arms counter; Both | D1 at Known | NONE | Store; Web | Uncommon | The story's (XG-092) | Ready: a shot pouch on the belt (no place taken); 0.9 kg | pen=1;hit_step=0;range_pct=-50;pass=2;legal=Yes;more=PENDING:G27 | Passes through the first adult to a second within 15 m; half range | Half range | WPN.BOW (ML: 0072; FL: 0083, 0084) | NONE | NONE | Paired half-balls joined by a short chain, packed in sawdust | NONE |
| AMO.BOW.0044 | Blunderbuss scatter shot, 20 charges | BP | AMO.BOW (shot); Scatter shot; 20 | $44 (Ammunition ladder A1 (ED-476, under F089)) | Pell & Quarrel, Period Arms | Pell & Quarrel, Period Arms counter; Both | D1 at Stranger | NONE | Store; Web; Craft | Common | The story's (XG-092) | Ready: a shot pouch on the belt (no place taken); 0.8 kg | pen=-1;hit_step=0;damage_class=Shot;cone_pct=0;legal=Yes;more=PENDING:G27 | Shot (ED-359): fills the blunderbuss's 8 m cone (Gate 14 B); in a musket it makes a 4 m cone | Rarely stops an adult beyond the cone | WPN.BOW (FL: 0083, 0084) | AMO.CMP.0006 | NONE | Linen bags of mixed small shot, tied off in twine | NONE |
| AMO.BOW.0051 | Percussion caps and balls, tin for 36 shots | BP | AMO.BOW (ball, cap); Round ball and cap; 36 | $39 (Ammunition ladder A1 (ED-476, under F089)) | Pell & Quarrel, Period Arms | Pell & Quarrel, Period Arms counter; Both | D1 at Stranger | NONE | Store; Web; Craft | Common | The story's (XG-092) | Ready: a cap tin and ball pouch on the belt (no place taken); 0.5 kg | pen=0;hit_step=0;legal=Yes;more=PENDING:G27 | NONE | No edge: the plain load | WPN.BOW (CB: 0091 to 0093) | AMO.CMP.0006 | NONE | A flat brass cap tin and a pouch of soft lead balls | NONE |
| AMO.BOW.0052 | Conical ball and caps, 30 | BP | AMO.BOW (ball, cap); Conical ball and cap; 30 | $68 (Ammunition ladder A1 (ED-476, under F089)) | Pell & Quarrel, Period Arms | Pell & Quarrel, Period Arms counter; The Poacher's Butcher Shop; Both | D1 at Stranger | NONE | Store; Web; Craft | Common | The story's (XG-092) | Ready: a cap tin and ball pouch on the belt (no place taken); 0.7 kg | pen=0;hit_step=0;range_pct=10;legal=Yes;more=PENDING:G27 | NONE | Dearer than round ball; no harder hit | WPN.BOW (CB: 0094 to 0096) | AMO.CMP.0006 | NONE | Hollow-based conical balls in a paper roll, with a cap tin | NONE |
| AMO.BOW.0061 | Hand-mortar shells, 4 | BP | AMO.BOW (shell); Black-powder shell; 4 | $123 (Ammunition ladder A2 (ED-476, under F089)) | Pell & Quarrel, Period Arms | Pell & Quarrel, Period Arms counter; Counter | D1 at Regular | NONE | Store; Steal | Uncommon | The story's (XG-092) | Backpack (Gate 7 D1: 5 kg of goods; no cost); 2.4 kg | damage_class=Blast;blast_m=3;fuse_s=3;legal=Yes;more=PENDING:G27 | Blast (ED-359): 3 m; the fuse burns 3 s from the shot | A 3 s fuse: a fast target walks out of it | WPN.BOW (ML: 0073); WPN.LEG.0032 (the Vespers Mortar, a hand mortar: Gate 22's AMO.EXP token read as AMO.BOW (shell), ED-489; XC-21) | NONE | NONE | Four iron balls the size of an apple with a wooden fuse plug, in a straw-packed crate | On the Vespers Mortar (WPN.LEG.0032) the legend's own card keys stand (blast_m 4, true_m 3); the shell adds its fuse only (ED-489) |
| AMO.BOW.0071 | Air-rifle balls, tin of 30 | BP | AMO.BOW (air-rifle ball); Round ball; 30 | $36 (Ammunition ladder A1 (ED-476, under F089)) | Pell & Quarrel, Period Arms | The Odd Shelf; Counter | Found: the Odd Shelf opens (SB-076) | NONE | Store | Common | Nothing (the Odd Shelf is Era 2, SB-076) | Pockets (one small item); 0.5 kg | pen=0;hit_step=0;legal=Yes;more=PENDING:G27 | The reservoir is refilled free at a base or a store, with no input (Gate 14 B); the balls are the round | One gun pair only (PN 0101, 0102) | WPN.BOW (PN: 0101, 0102) | NONE | NONE | A round tin of small lead balls with a sliding lid | NONE |

### AMO.HGN: handgun rounds (16 rows)

| id | name | class | calibre_class; load_type; box_size | price (price_ref) | maker | store; sold_where | era_2 (door) | use_door | source | rarity | era_1 | carry; weight | combat_stats | special_effect | trade_off | applies_to | components | doc04_row | art_brief | notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| AMO.HGN.0001 | Heavy handgun round, lead round-nose, box of 50 | ST | AMO.HGN (heavy); Ball; 50 | $50 (Ammunition ladder A1 (ED-476, under F089)) | Ostvald Werke | The nine arms counters (Gate 23 D10); Both | D1 at Stranger | NONE | Store; Web; Drop; Steal; Craft | Common | The story's (XG-092) | Ready: the gun's load and three reloads on the belt; spare boxes pockets (one box) or backpack; 0.8 kg | pen=0;hit_step=0;legal=Yes;more=PENDING:G27 | NONE | No edge: the plain load the others are measured from | WPN.HGN (0001, 0002, 0008, 0012, 0032, 0052, 0062, 0084); WPN.LSL.0107; WPN.LEG (0011, 0012: Gate 22's 1880s revolver and 1900s derringer, read as AMO.HGN (heavy), ED-488) | AMO.CMP.0002 | NONE | Plain grey card box, fifty dull lead noses in a moulded tray | Gate 10 D's sample AMO.HGN.0001, kept at $50 and renamed by class (ED-475) |
| AMO.HGN.0002 | Heavy handgun round, hollow-point, box of 50 | ST | AMO.HGN (heavy); Expanding; 50 | $81 (Ammunition ladder A1 (ED-476, under F089)) | Ostvald Werke | The nine arms counters (Gate 23 D10); Both | D1 at Stranger | NONE | Store; Web; Steal; Craft | Common | The story's (XG-092) | As 0001; 0.8 kg | pen=-1;hit_step=1;legal=Yes;more=PENDING:G27 | One hit class harder on an unarmoured adult; one cover step weaker | One cover step weaker (pen −1); dearer than ball | WPN.HGN (0001, 0002, 0008, 0012, 0032, 0052, 0062, 0084); WPN.LEG (0011, 0012: Gate 22's 1880s revolver and 1900s derringer, read as AMO.HGN (heavy), ED-488) | AMO.CMP.0002 | NONE | Card box, cupped noses with a copper rim | NONE |
| AMO.HGN.0003 | Heavy handgun round, subsonic, box of 50 | ST | AMO.HGN (heavy); Subsonic; 50 | $93 (Ammunition ladder A1 (ED-476, under F089)) | Ostvald Werke | The nine arms counters (Gate 23 D10); Both | D1 at Known | NONE | Store; Web; Steal | Common | The story's (XG-092) | As 0001; 0.8 kg | pen=0;hit_step=0;noise_step=-1;range_pct=-20;legal=Yes;more=PENDING:G27 | Alert radius one noise step smaller (Gate 24 A1's radii; the noise class stays); 20% less range | Less range; dearer than ball | WPN.HGN (0001, 0002, 0008, 0012, 0032, 0052, 0062, 0084); WPN.LEG (0011, 0012: Gate 22's 1880s revolver and 1900s derringer, read as AMO.HGN (heavy), ED-488) | NONE | NONE | Dark green card box, a band of black tape round the lid | NONE |
| AMO.HGN.0011 | Service handgun round, ball, box of 50 | ST | AMO.HGN (service); Ball; 50 | $59 (Ammunition ladder A1 (ED-476, under F089)) | Ostvald Werke | The nine arms counters (Gate 23 D10); Both | D1 at Stranger | NONE | Store; Web; Drop; Steal; Craft | Common | The story's (XG-092) | Ready: the gun's load and three reloads on the belt or sling; spare boxes pockets (one box) or backpack; 0.65 kg | pen=0;hit_step=0;legal=Yes;more=PENDING:G27 | NONE | No edge: the plain load the others are measured from | WPN.HGN (0003, 0006, 0007, 0010, 0011, 0036, 0053, 0054, 0056 to 0058, 0060, 0061, 0063, 0081 to 0083, 0091, 0094); WPN.RFL (SM: 0001 to 0008, 0010; LV: 0021; CB: 0072) | AMO.CMP.0002 | NONE | Plain white card box of fifty brass rounds in a plastic tray | NONE |
| AMO.HGN.0012 | Service handgun round, hollow-point, box of 50 | ST | AMO.HGN (service); Expanding; 50 | $87 (Ammunition ladder A1 (ED-476, under F089)) | Ostvald Werke | The nine arms counters (Gate 23 D10); Both | D1 at Stranger | NONE | Store; Web; Steal; Craft | Common | The story's (XG-092) | As 0011; 0.65 kg | pen=-1;hit_step=1;legal=Yes;more=PENDING:G27 | One hit class harder on an unarmoured adult; one cover step weaker | One cover step weaker (pen −1); dearer than ball | WPN.HGN (0003, 0006, 0007, 0010, 0011, 0036, 0053, 0054, 0056 to 0058, 0060, 0061, 0063, 0081 to 0083, 0091, 0094); WPN.RFL (SM: 0001 to 0008, 0010; LV: 0021; CB: 0072) | AMO.CMP.0002 | NONE | White card box with a red stripe, cupped noses | NONE |
| AMO.HGN.0013 | Service handgun round, subsonic, box of 50 | ST | AMO.HGN (service); Subsonic; 50 | $96 (Ammunition ladder A1 (ED-476, under F089)) | Ostvald Werke | The nine arms counters (Gate 23 D10); Both | D1 at Known | NONE | Store; Web; Steal | Common | The story's (XG-092) | As 0011; 0.7 kg | pen=0;hit_step=0;noise_step=-1;range_pct=-30;legal=Yes;more=PENDING:G27 | Alert radius one noise step smaller (the noise class stays); 30% less range | Less range; dearer than ball | WPN.HGN (0003, 0006, 0007, 0010, 0011, 0036, 0053, 0054, 0056 to 0058, 0060, 0061, 0063, 0081 to 0083, 0091, 0094); WPN.RFL (SM: 0001 to 0008, 0010; LV: 0021; CB: 0072) | NONE | NONE | Black card box, heavier rounds with dark noses | NONE |
| AMO.HGN.0014 | Service handgun round, frangible, box of 50 | ST | AMO.HGN (service); Frangible; 50 | $109 (Ammunition ladder A2 (ED-476, under F089)) | Ostvald Werke | The nine arms counters (Gate 23 D10); Both | D1 at Known | NONE | Store; Web; Steal | Uncommon | The story's (XG-092) | As 0011; 0.6 kg | pen=-1;hit_step=0;overpen=No;legal=Yes;more=PENDING:G27 | Breaks up on any hard surface: never passes through a target or a wall, never ricochets | One cover step weaker; never passes through, so no shot through a door | WPN.HGN (0003, 0006, 0007, 0010, 0011, 0036, 0053, 0054, 0056 to 0058, 0060, 0061, 0063, 0081 to 0083, 0091, 0094); WPN.RFL (SM: 0001 to 0008, 0010; LV: 0021; CB: 0072) | NONE | NONE | Grey card box, rounds with a dull matte-grey nose | NONE |
| AMO.HGN.0015 | Service handgun round, armour-piercing, box of 50 | CX | AMO.HGN (service); Armour-piercing; 50 | $187 (Ammunition ladder A2 (ED-476, under F089)) | Krasny Kuznets | NONE; Web | D1 with a base (web) | NONE | Web; Steal | Uncommon | The story's (XG-092) | As 0011; 0.65 kg | pen=1;hit_step=0;legal=No;more=PENDING:G27 | Through soft body armour and light cover one step better; illegal at a frisk (Gate 23 D7) | No harder hit on flesh; illegal at a frisk (confiscated and fined, Gate 23 D7); web only | WPN.HGN (0003, 0006, 0007, 0010, 0011, 0036, 0053, 0054, 0056 to 0058, 0060, 0061, 0063, 0081 to 0083, 0091, 0094); WPN.RFL (SM: 0001 to 0008, 0010; LV: 0021; CB: 0072) | NONE | NONE | Unmarked olive card box, rounds with a black-painted tip | NONE |
| AMO.HGN.0021 | Light handgun round, ball, box of 50 | ST | AMO.HGN (light); Ball; 50 | $53 (Ammunition ladder A1 (ED-476, under F089)) | Ostvald Werke | The nine arms counters (Gate 23 D10); Both | D1 at Stranger | NONE | Store; Web; Drop; Steal; Craft | Common | The story's (XG-092) | Ready: the gun's load and three reloads in the pocket or holster place; spare boxes pockets (one box); 0.45 kg | pen=0;hit_step=0;legal=Yes;more=PENDING:G27 | NONE | No edge: the plain load the others are measured from | WPN.HGN (0004, 0005, 0031, 0033, 0034, 0037, 0051, 0092, 0093) | AMO.CMP.0002 | NONE | Small blue card box of fifty short rounds | NONE |
| AMO.HGN.0022 | Light handgun round, hollow-point, box of 50 | ST | AMO.HGN (light); Expanding; 50 | $76 (Ammunition ladder A1 (ED-476, under F089)) | Ostvald Werke | The nine arms counters (Gate 23 D10); Both | D1 at Stranger | NONE | Store; Web; Steal; Craft | Common | The story's (XG-092) | As 0021; 0.45 kg | pen=-1;hit_step=1;legal=Yes;more=PENDING:G27 | One hit class harder on an unarmoured adult; one cover step weaker | One cover step weaker (pen −1); dearer than ball | WPN.HGN (0004, 0005, 0031, 0033, 0034, 0037, 0051, 0092, 0093) | AMO.CMP.0002 | NONE | Small blue card box with a red corner, cupped noses | NONE |
| AMO.HGN.0031 | Big-bore handgun round, soft-point, box of 20 | ST | AMO.HGN (big-bore); Soft-point; 20 | $97 (Ammunition ladder A1 (ED-476, under F089)) | Liberty Hollow Firearms Co. | Liberty Hollow Firearms Co. counter; The Poacher's Butcher Shop; Both | D1 at Stranger | NONE | Store; Web; Steal; Craft | Common | The story's (XG-092) | Ready: the gun's load and three reloads on the belt; spare boxes pockets (one box) or backpack; 0.6 kg | pen=0;hit_step=1;legal=Yes;more=PENDING:G27 | One hit class harder on unarmoured adults and on monsters | No cover gain; dearer than the plain heavy round | WPN.HGN (0009, 0021 to 0024, 0059) | AMO.CMP.0002 | NONE | Long red card box, twenty fat rounds with exposed lead tips | NONE |
| AMO.HGN.0032 | Big-bore handgun round, hard-cast, box of 20 | ST | AMO.HGN (big-bore); Hard-cast; 20 | $107 (Ammunition ladder A2 (ED-476, under F089)) | Liberty Hollow Firearms Co. | Liberty Hollow Firearms Co. counter; The Poacher's Butcher Shop; Both | D1 at Stranger | NONE | Store; Web; Steal; Craft | Common | The story's (XG-092) | As 0031; 0.6 kg | pen=1;hit_step=0;legal=Yes;more=PENDING:G27 | Through light cover and a monster's hide one step better (Gate 27 reads hide as cover) | No harder hit on an unarmoured adult; dearer than the soft-point | WPN.HGN (0009, 0021 to 0024, 0059) | AMO.CMP.0002 | NONE | Long brown card box, flat-nosed grey lead heads | NONE |
| AMO.HGN.0041 | Small-bore round, box of 100 | ST | AMO.HGN (small-bore); Ball; 100 | $104 (Ammunition ladder A2 (ED-476, under F089)) | Liberty Hollow Firearms Co. | The nine arms counters (Gate 23 D10); Both | D1 at Stranger | NONE | Store; Web; Steal; Craft | Common | The story's (XG-092) | Pockets (one small item); 0.3 kg | pen=0;hit_step=0;legal=Yes;more=PENDING:G27 | NONE | No edge: the plain load the others are measured from | WPN.HGN (0035, 0055) | AMO.CMP.0002 | NONE | A brick-shaped box of a hundred tiny rimmed rounds | NONE |
| AMO.HGN.0042 | Small-bore match round, box of 100 | ST | AMO.HGN (small-bore); Match; 100 | $133 (Ammunition ladder A2 (ED-476, under F089)) | Tallis & Bramwell, Gunmakers | Tallis & Bramwell, Gunmakers counter; Liberty Hollow Firearms Co. counter; Both | D1 at Known | NONE | Store; Web; Steal | Uncommon | The story's (XG-092) | Pockets (one small item); 0.3 kg | pen=0;hit_step=0;group_pct=-15;legal=Yes;more=PENDING:G27 | Aimed spread 15% tighter | No harder hit; a door later | WPN.HGN (0035, 0055) | NONE | NONE | A slim box with a printed target card on the lid | NONE |
| AMO.HGN.0051 | Rifle-class hunting-pistol round, soft-point, box of 20 | ST | AMO.HGN (rifle-class); Soft-point; 20 | $128 (Ammunition ladder A2 (ED-476, under F089)) | Tallis & Bramwell, Gunmakers | The Poacher's Butcher Shop; Counter | D1 at Stranger at the Poacher's Butcher Shop (Gate 8 XG-042) | NONE | Store; Craft | Uncommon | The story's (XG-092) | Pockets (one small item); 0.55 kg | pen=0;hit_step=1;legal=Yes;more=PENDING:G27 | One hit class harder on unarmoured adults and on monsters | Sold only at the Poacher's; one family of guns | WPN.HGN (0040 to 0043) | AMO.CMP.0003 | NONE | Green card box, twenty long bottlenecked rounds with soft tips | NONE |
| AMO.HGN.0061 | Black-powder duelling balls and caps, case of 12 | BP | AMO.HGN (black-powder duelling ball); Round ball and cap; 12 | $108 (Ammunition ladder A2 (ED-476, under F089)) | Pell & Quarrel, Period Arms | Pell & Quarrel, Period Arms counter; Counter | D1 at Stranger | NONE | Store; Reward | Uncommon | The story's (XG-092) | Pockets (one small item); 0.3 kg | pen=0;hit_step=0;legal=Yes;more=PENDING:G27 | For a society duel the second issues these with the loaned pair and takes the case back after (MI-181; Gate 2 D field 15) | Society duels only; issued and taken back | WPN.HGN (0045, 0046) | NONE | NONE | A small rosewood case with twelve polished balls in a velvet tray and a cap flask | The duelling loads Gate 2 D field 15 names for Gate 26 |

### AMO.RFL: rifle rounds (15 rows)

| id | name | class | calibre_class; load_type; box_size | price (price_ref) | maker | store; sold_where | era_2 (door) | use_door | source | rarity | era_1 | carry; weight | combat_stats | special_effect | trade_off | applies_to | components | doc04_row | art_brief | notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| AMO.RFL.0001 | Rimmed rifle round, flat-point, box of 20 | ST | AMO.RFL (rimmed rifle); Soft-point; 20 | $52 (Ammunition ladder A1 (ED-476, under F089)) | Liberty Hollow Firearms Co. | The nine arms counters (Gate 23 D10); Both | D1 at Stranger | NONE | Store; Web; Steal; Craft | Common | The story's (XG-092) | Ready: the gun's load and three reloads on the sling; spare boxes pockets (one box) or backpack; 0.5 kg | pen=0;hit_step=0;legal=Yes;more=PENDING:G27 | NONE | No edge: the plain load of its one gun | WPN.RFL (LV: 0022) | AMO.CMP.0003 | NONE | Yellow card box of twenty rimmed rounds with flat lead noses | NONE |
| AMO.RFL.0011 | Big-bore lever-rifle round, heavy flat-point, box of 20 | ST | AMO.RFL (big-bore); Soft-point; 20 | $111 (Ammunition ladder A2 (ED-476, under F089)) | Liberty Hollow Firearms Co. | Liberty Hollow Firearms Co. counter; The Poacher's Butcher Shop; Both | D1 at Stranger at the Poacher's Butcher Shop (Gate 8 XG-042) | NONE | Store; Web; Craft | Uncommon | The story's (XG-092) | As 0001; 0.8 kg | pen=0;hit_step=1;legal=Yes;more=PENDING:G27 | One hit class harder on unarmoured adults and on monsters | One cover step no better than ball; dearer than ball | WPN.RFL (LV: 0023 to 0025) | AMO.CMP.0003 | NONE | Heavy red box, fat straight rounds with broad flat lead noses | NONE |
| AMO.RFL.0021 | Full-power rifle round, ball, box of 20 | ST | AMO.RFL (full-power); Ball; 20 | $49 (Ammunition ladder A1 (ED-476, under F089)) | Krasny Kuznets | The nine arms counters (Gate 23 D10); Both | D1 at Stranger | NONE | Store; Web; Drop; Steal; Craft | Common | The story's (XG-092) | Ready: the gun's load and three reloads on the sling; spare boxes pockets (one box), backpack, or a duffel; 0.6 kg | pen=0;hit_step=0;legal=Yes;more=PENDING:G27 | NONE | No edge: the plain load the others are measured from | WPN.RFL (BL: 0031 to 0042; BR: 0051 to 0055; DM: 0081 to 0085); WPN.HVY (LM: 0071 to 0073; SN: 0101 to 0103), merged here (ED-475; ED-353); WPN.LEG.0013 (Gate 22's 1940s bolt rifle, read as AMO.RFL (full-power), ED-488) | AMO.CMP.0003 | NONE | Brown paper-wrapped packet of twenty long brass rounds, stencilled lot number | NONE |
| AMO.RFL.0022 | Full-power rifle round, soft-point, box of 20 | ST | AMO.RFL (full-power); Soft-point; 20 | $63 (Ammunition ladder A1 (ED-476, under F089)) | Liberty Hollow Firearms Co. | The nine arms counters (Gate 23 D10); The Poacher's Butcher Shop; Both | D1 at Stranger | NONE | Store; Web; Steal; Craft | Common | The story's (XG-092) | As 0021; 0.6 kg | pen=-1;hit_step=1;legal=Yes;more=PENDING:G27 | One hit class harder on unarmoured adults and on monsters; one cover step weaker | One cover step weaker (pen −1); dearer than ball | WPN.RFL (BL: 0031 to 0042; BR: 0051 to 0055; DM: 0081 to 0085); WPN.HVY (LM: 0071 to 0073; SN: 0101 to 0103), merged here (ED-475; ED-353); WPN.LEG.0013 (Gate 22's 1940s bolt rifle, read as AMO.RFL (full-power), ED-488) | AMO.CMP.0003 | NONE | Green card box, exposed lead tips under a plastic window | NONE |
| AMO.RFL.0023 | Full-power rifle round, match, box of 20 | ST | AMO.RFL (full-power); Match; 20 | $77 (Ammunition ladder A1 (ED-476, under F089)) | Tallis & Bramwell, Gunmakers | Tallis & Bramwell, Gunmakers counter; The Poacher's Butcher Shop; Both | D1 at Known | NONE | Store; Web; Steal | Uncommon | The story's (XG-092) | As 0021; 0.6 kg | pen=0;hit_step=0;group_pct=-20;legal=Yes;more=PENDING:G27 | Aimed spread 20% tighter | No harder hit; a door later | WPN.RFL (BL: 0031 to 0042; BR: 0051 to 0055; DM: 0081 to 0085); WPN.HVY (LM: 0071 to 0073; SN: 0101 to 0103), merged here (ED-475; ED-353); WPN.LEG.0013 (Gate 22's 1940s bolt rifle, read as AMO.RFL (full-power), ED-488) | NONE | NONE | A plastic case of twenty rounds standing in a foam block | NONE |
| AMO.RFL.0024 | Full-power rifle round, tracer, box of 20 | ST | AMO.RFL (full-power); Tracer; 20 | $66 (Ammunition ladder A1 (ED-476, under F089)) | Krasny Kuznets | The nine arms counters (Gate 23 D10); Both | D1 at Known | NONE | Store; Web; Steal | Common | The story's (XG-092) | As 0021; 0.6 kg | pen=0;hit_step=0;trace=Yes;seen_m=300;legal=Yes;more=PENDING:G27 | The round's path glows: the shooter corrects a burst 15% faster, and every adult within 300 m sees where it came from | Shows the shooter to every adult within 300 m | WPN.RFL (BR: 0051, 0052; DM: 0081, 0082); WPN.HVY (LM: 0071 to 0073) | NONE | NONE | Paper packet, rounds with a red-painted tip | NONE |
| AMO.RFL.0025 | Full-power rifle round, armour-piercing, box of 20 | CX | AMO.RFL (full-power); Armour-piercing; 20 | $139 (Ammunition ladder A2 (ED-476, under F089)) | Krasny Kuznets | NONE; Web | D1 with a base (web) | NONE | Web; Steal | Uncommon | The story's (XG-092) | As 0021; 0.6 kg | pen=1;hit_step=0;legal=No;more=PENDING:G27 | Through body armour, car doors and light cover one step better; illegal at a frisk (Gate 23 D7) | No harder hit on flesh; illegal at a frisk (confiscated and fined, Gate 23 D7); web only | WPN.RFL (BL: 0031 to 0042; BR: 0051 to 0055; DM: 0081 to 0085); WPN.HVY (LM: 0071 to 0073; SN: 0101 to 0103), merged here (ED-475; ED-353); WPN.LEG.0013 (Gate 22's 1940s bolt rifle, read as AMO.RFL (full-power), ED-488) | NONE | NONE | Unmarked olive packet, black-tipped rounds | NONE |
| AMO.RFL.0026 | Full-power rifle round, incendiary, box of 20 | CX | AMO.RFL (full-power); Incendiary; 20 | $161 (Ammunition ladder A2 (ED-476, under F089)) | Krasny Kuznets | NONE; Web | D1 with a base (web) | NONE | Web; Steal | Rare | The story's (XG-092) | As 0021; 0.6 kg | pen=0;hit_step=0;damage_class=Fire;fire_s=2;legal=No;more=PENDING:G27 | Fire (ED-359): a hit sets fuel, dry cover or a car's tank burning for 2 s; illegal at a frisk | Illegal at a frisk; web only; dearer | WPN.RFL (BL: 0031 to 0042; BR: 0051 to 0055; DM: 0081 to 0085); WPN.HVY (LM: 0071 to 0073; SN: 0101 to 0103), merged here (ED-475; ED-353); WPN.LEG.0013 (Gate 22's 1940s bolt rifle, read as AMO.RFL (full-power), ED-488) | NONE | NONE | Unmarked packet, rounds with a blue-painted tip | NONE |
| AMO.RFL.0031 | Intermediate rifle round, ball, box of 30 | ST | AMO.RFL (intermediate); Ball; 30 | $51 (Ammunition ladder A1 (ED-476, under F089)) | Krasny Kuznets | The nine arms counters (Gate 23 D10); Both | D1 at Stranger | NONE | Store; Web; Drop; Steal; Craft | Common | The story's (XG-092) | Ready: the gun's load and three reloads on the sling; spare boxes pockets (one box) or backpack; 0.5 kg | pen=0;hit_step=0;legal=Yes;more=PENDING:G27 | NONE | No edge: the plain load the others are measured from | WPN.RFL (AR: 0061 to 0065; CB: 0073, 0074) | AMO.CMP.0003 | NONE | Grey card box of thirty short bottlenecked rounds | NONE |
| AMO.RFL.0032 | Intermediate rifle round, soft-point, box of 30 | ST | AMO.RFL (intermediate); Soft-point; 30 | $73 (Ammunition ladder A1 (ED-476, under F089)) | Liberty Hollow Firearms Co. | The nine arms counters (Gate 23 D10); Both | D1 at Stranger | NONE | Store; Web; Steal; Craft | Common | The story's (XG-092) | As 0031; 0.5 kg | pen=-1;hit_step=1;legal=Yes;more=PENDING:G27 | One hit class harder on an unarmoured adult; one cover step weaker | One cover step weaker (pen −1); dearer than ball | WPN.RFL (AR: 0061 to 0065; CB: 0073, 0074) | AMO.CMP.0003 | NONE | Green card box, soft tips in a moulded tray | NONE |
| AMO.RFL.0033 | Intermediate rifle round, tracer, box of 30 | ST | AMO.RFL (intermediate); Tracer; 30 | $69 (Ammunition ladder A1 (ED-476, under F089)) | Krasny Kuznets | The nine arms counters (Gate 23 D10); Both | D1 at Known | NONE | Store; Web; Steal | Common | The story's (XG-092) | As 0031; 0.5 kg | pen=0;hit_step=0;trace=Yes;seen_m=300;legal=Yes;more=PENDING:G27 | The round's path glows: bursts are corrected 15% faster, and every adult within 300 m sees where it came from | Shows the shooter to every adult within 300 m | WPN.RFL (AR: 0061 to 0065; CB: 0073, 0074) | NONE | NONE | Grey box, red-tipped rounds | NONE |
| AMO.RFL.0034 | Intermediate rifle round, armour-piercing, box of 30 | CX | AMO.RFL (intermediate); Armour-piercing; 30 | $149 (Ammunition ladder A2 (ED-476, under F089)) | Krasny Kuznets | NONE; Web | D1 with a base (web) | NONE | Web; Steal | Uncommon | The story's (XG-092) | As 0031; 0.5 kg | pen=1;hit_step=0;legal=No;more=PENDING:G27 | Through body armour, car doors and light cover one step better; illegal at a frisk | No harder hit on flesh; illegal at a frisk (confiscated and fined, Gate 23 D7); web only | WPN.RFL (AR: 0061 to 0065; CB: 0073, 0074) | NONE | NONE | Unmarked olive box, black-tipped rounds | NONE |
| AMO.RFL.0041 | Light-carbine round, box of 30 | ST | AMO.RFL (light carbine); Ball; 30 | $43 (Ammunition ladder A1 (ED-476, under F089)) | Liberty Hollow Firearms Co. | The nine arms counters (Gate 23 D10); Both | D1 at Stranger | NONE | Store; Web; Steal; Craft | Common | The story's (XG-092) | As 0031; 0.4 kg | pen=0;hit_step=0;legal=Yes;more=PENDING:G27 | NONE | No edge: the plain load the others are measured from | WPN.RFL (CB: 0071) | AMO.CMP.0003 | NONE | Small brown box of thirty short round-nosed rounds | NONE |
| AMO.RFL.0051 | Duplex rifle load, 60 rounds | PX | AMO.RFL (full-power); Duplex; 60 | $5,640 (Ammunition ladder A5 (ED-476, under F088)) | Bates Defense Solutions | NONE; Web | D1 with a base (web) | NONE | Web; Steal | Rare | Nothing | Backpack (5 kg of goods); 1.9 kg | pen=0;hit_step=0;projectiles=2;group_pct=40;range_pct=-30;legal=No;more=PENDING:G27 | Two projectiles per shot: two hits at 30 m and under, a wider group beyond | Group 40% wider and 30% less range; illegal; a $5k-plus load | WPN.RFL (BL: 0031 to 0042; BR: 0051 to 0055; DM: 0081 to 0085); WPN.LEG.0013 (Gate 22's 1940s bolt rifle, read as AMO.RFL (full-power), ED-488) | NONE | NONE | White plastic case, sixty rounds with a seam where two heads stack, Bates test stencil | SB-006's duplex rounds, filed by what they fit (ED-475) |
| AMO.RFL.0052 | Triplex rifle load, 60 rounds | PX | AMO.RFL (full-power); Triplex; 60 | $6,180 (Ammunition ladder A5 (ED-476, under F088)) | Bates Defense Solutions | NONE; Web | D1 with a base (web) | NONE | Web; Steal | Rare | Nothing | Backpack (5 kg of goods); 2.0 kg | pen=-1;hit_step=0;projectiles=3;group_pct=70;range_pct=-45;legal=No;more=PENDING:G27 | Three projectiles per shot: three hits at 20 m and under, a much wider group beyond | Group 70% wider, 45% less range, one cover step weaker; illegal | WPN.RFL (BL: 0031 to 0042; BR: 0051 to 0055; DM: 0081 to 0085); WPN.LEG.0013 (Gate 22's 1940s bolt rifle, read as AMO.RFL (full-power), ED-488) | NONE | NONE | White case, longer rounds with three stacked heads showing through a clear sleeve | SB-006's triplex rounds (ED-475) |

### AMO.HVY: shells, belts, heavy and big-bore rounds, rig fills (23 rows)

| id | name | class | calibre_class; load_type; box_size | price (price_ref) | maker | store; sold_where | era_2 (door) | use_door | source | rarity | era_1 | carry; weight | combat_stats | special_effect | trade_off | applies_to | components | doc04_row | art_brief | notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| AMO.HVY.0001 | Birdshot shells, box of 25 | ST | AMO.HVY (shell); Birdshot; 25 | $31 (Ammunition ladder A1 (ED-476, under F089)) | Liberty Hollow Firearms Co. | The nine arms counters (Gate 23 D10); Both | D1 at Stranger | NONE | Store; Web; Steal; Craft | Common | The story's (XG-092) | Ready: the gun's load and three reloads in a belt or stock carrier; spare boxes backpack; 1.1 kg | pen=-1;hit_step=-1;damage_class=Shot;cone_pct=40;range_pct=-30;legal=Yes;more=PENDING:G27 | A wide cone that rarely misses and rarely stops an adult; breaks glass and clay | Rarely stops an adult (hit −1, pen −1); 30% less range | WPN.HVY (PU: 0001 to 0008; BK: 0021 to 0026; SE: 0041 to 0043; DR: 0051 to 0053); WPN.LSL.0106 | AMO.CMP.0004 | NONE | Paper-hulled shells in a bright green box with a flying-bird print | NONE |
| AMO.HVY.0002 | Small buckshot shells, box of 25 | ST | AMO.HVY (shell); Small buckshot; 25 | $41 (Ammunition ladder A1 (ED-476, under F089)) | Liberty Hollow Firearms Co. | The nine arms counters (Gate 23 D10); Both | D1 at Stranger | NONE | Store; Web; Drop; Steal; Craft | Common | The story's (XG-092) | As 0001; 1.1 kg | pen=0;hit_step=0;damage_class=Shot;cone_pct=15;legal=Yes;more=PENDING:G27 | The family's baseline cone | No edge: the family's baseline shell | WPN.HVY (PU: 0001 to 0008; BK: 0021 to 0026; SE: 0041 to 0043; DR: 0051 to 0053); WPN.LSL.0106 | AMO.CMP.0004 | NONE | Red plastic shells in a plain card box | NONE |
| AMO.HVY.0003 | Heavy buckshot shells, box of 25 | ST | AMO.HVY (shell); Heavy buckshot; 25 | $48 (Ammunition ladder A1 (ED-476, under F089)) | Ostvald Werke | The nine arms counters (Gate 23 D10); Slag Bros Armoury; Both | D1 at Stranger | NONE | Store; Web; Drop; Steal; Craft | Common | The story's (XG-092) | As 0001; 1.2 kg | pen=0;hit_step=1;damage_class=Shot;cone_pct=0;range_pct=-10;legal=Yes;more=PENDING:G27 | One hit class harder inside the cone; 10% less range | A narrower cone than small buckshot; 10% less range | WPN.HVY (PU: 0001 to 0008; BK: 0021 to 0026; SE: 0041 to 0043; DR: 0051 to 0053); WPN.LSL.0106; WPN.EXP.0127 (the broadside battery, on foot loads only; rig racks are AMO.HVY.0073) | AMO.CMP.0004 | NONE | Dark blue shells, brass heads, a grey card box | NONE |
| AMO.HVY.0004 | Rifled slugs, box of 25 | ST | AMO.HVY (shell); Slug; 25 | $67 (Ammunition ladder A1 (ED-476, under F089)) | Liberty Hollow Firearms Co. | The nine arms counters (Gate 23 D10); The Poacher's Butcher Shop; Both | D1 at Stranger | NONE | Store; Web; Steal; Craft | Common | The story's (XG-092) | As 0001; 1.4 kg | pen=1;hit_step=1;damage_class=Pierce;cone_pct=-100;range_pct=60;legal=Yes;more=PENDING:G27 | One heavy projectile: no cone, 60% more range, through light cover | No cone: a miss is a miss | WPN.HVY (PU: 0001 to 0008; BK: 0021 to 0026; SE: 0041 to 0043; DR: 0051 to 0053) | AMO.CMP.0004 | NONE | Clear-hulled shells showing a single grooved lead slug | NONE |
| AMO.HVY.0005 | Sabot slugs, box of 25 | ST | AMO.HVY (shell); Sabot slug; 25 | $143 (Ammunition ladder A2 (ED-476, under F089)) | Tallis & Bramwell, Gunmakers | Tallis & Bramwell, Gunmakers counter; The Poacher's Butcher Shop; Both | D1 at Known | NONE | Store; Web; Steal | Uncommon | The story's (XG-092) | As 0001; 1.3 kg | pen=1;hit_step=0;damage_class=Pierce;cone_pct=-100;range_pct=110;group_pct=-15;legal=Yes;more=PENDING:G27 | Rifled-barrel guns only: twice the range of buckshot plus 10%, a tight group | Rifled-barrel guns only; no cone; one hit class lighter than the plain slug; a door later | WPN.HVY (PU: 0005 to 0007) | NONE | NONE | Black shells with a gold band, a slim slug in a split plastic cup showing at the mouth | NONE |
| AMO.HVY.0006 | Flechette shells, box of 25 | ST | AMO.HVY (shell); Flechette; 25 | $89 (Ammunition ladder A1 (ED-476, under F089)) | Krasny Kuznets | The nine arms counters (Gate 23 D10); Both | D1 at Known | NONE | Store; Web; Steal | Uncommon | The story's (XG-092) | As 0001; 1.1 kg | pen=1;hit_step=-1;damage_class=Pierce;cone_pct=-30;range_pct=20;legal=Yes;more=PENDING:G27 | A tight cone of darts: through soft armour one step better, one hit class lighter | One hit class lighter on flesh; a door later | WPN.HVY (PU: 0001 to 0008; BK: 0021 to 0026; SE: 0041 to 0043; DR: 0051 to 0053) | NONE | NONE | Grey shells, a clear window showing packed steel darts | NONE |
| AMO.HVY.0007 | Incendiary spark shells, box of 10 | CX | AMO.HVY (shell); Incendiary; 10 | $74 (Ammunition ladder A1 (ED-476, under F089)) | Golden Carp Arsenal | NONE; Web | D1 with a base (web) | NONE | Web; Steal | Uncommon | The story's (XG-092) | As 0001; 0.5 kg | pen=-1;hit_step=-1;damage_class=Fire;fire_s=3;cone_pct=10;range_pct=-60;legal=No;more=PENDING:G27 | Fire (ED-359): a 12 m jet of sparks sets adults and dry cover burning for 3 s; illegal at a frisk | Illegal at a frisk; web only; dearer | WPN.HVY (PU: 0001 to 0008; BK: 0021 to 0026; SE: 0041 to 0043; DR: 0051 to 0053) | NONE | NONE | Red paper shells with a firework-style printed wrapper | NONE |
| AMO.HVY.0008 | Rock-salt shells, box of 25 | ST | AMO.HVY (shell); Rock salt; 25 | $34 (Ammunition ladder A1 (ED-476, under F089)) | Liberty Hollow Firearms Co. | Liberty Hollow Firearms Co. counter; Both | D1 at Stranger | NONE | Store; Web; Craft | Common | The story's (XG-092) | As 0001; 1.0 kg | pen=-1;hit_step=-1;damage_class=Impact;lethal=No;cone_pct=10;range_pct=-40;legal=Yes;more=PENDING:G27 | Impact (ED-385): stings and knocks an adult back; a downed adult does not die. Gate 19's guns take AMO.LSL shells only, so these are Gate 17's guns' own | Never kills: no use when a fight must be ended | WPN.HVY (PU: 0001 to 0008; BK: 0021 to 0026; SE: 0041 to 0043; DR: 0051 to 0053); WPN.LSL.0106 | AMO.CMP.0004 | NONE | White paper shells marked with a hand-drawn salt cellar | NONE |
| AMO.HVY.0011 | Punt-gun charge, 4 | ST | AMO.HVY (punt charge); Punt charge; 4 | $62 (Ammunition ladder A1 (ED-476, under F089)) | Liberty Hollow Firearms Co. | Liberty Hollow Firearms Co. counter; Counter | D1 at Known | NONE | Store; Steal; Craft | Uncommon | The story's (XG-092) | Trunk or boat only (the punt gun fires only from a boat, Gate 17 ED-353); 2.0 kg | pen=-1;hit_step=0;damage_class=Shot;legal=Yes;more=PENDING:G27 | One charge fills the punt gun's cone (Gate 17 B) | Boat only | WPN.HVY (PT: 0061) | AMO.CMP.0004 | NONE | Four fat linen bags of shot, in a wooden box | NONE |
| AMO.HVY.0021 | Intermediate machine-gun belt, 100 | ST | AMO.HVY (intermediate belt); Ball; 100 | $172 (Ammunition ladder A2 (ED-476, under F089)) | Krasny Kuznets | Krasny Kuznets counter; Ostvald Werke counter; Counter | D1 at Known | NONE | Store; Steal; Craft | Common | The story's (XG-092) | Ready: one belt fitted; spare belts backpack (one) or a duffel; 1.8 kg | pen=0;hit_step=0;legal=Yes;more=PENDING:G27 | NONE | One gun only (LM 0074) | WPN.HVY (LM: 0074) | AMO.CMP.0003; AMO.CMP.0005 | NONE | A hundred linked rounds folded in a soft pouch | NONE |
| AMO.HVY.0022 | Full-power machine-gun belt, 100 | ST | AMO.HVY (full-power belt); Ball; 100 | $264 (Ammunition ladder A2 (ED-476, under F089)) | Krasny Kuznets | Krasny Kuznets counter; Ostvald Werke counter; Counter | D1 at Regular | NONE | Store; Steal; Craft | Common | The story's (XG-092) | Ready: one belt fitted; spare belts a duffel (two to a duffel; sprint −10%) or the trunk; 3.2 kg | pen=0;hit_step=0;legal=Yes;more=PENDING:G27 | NONE | No edge: the plain load the others are measured from | WPN.HVY (MM: 0081 to 0083; HM: 0093) | AMO.CMP.0003; AMO.CMP.0005 | NONE | A green steel can holding a hundred linked long rounds | NONE |
| AMO.HVY.0023 | Full-power machine-gun belt, one tracer in four, 100 | ST | AMO.HVY (full-power belt); Tracer mix; 100 | $279 (Ammunition ladder A2 (ED-476, under F089)) | Krasny Kuznets | Krasny Kuznets counter; Ostvald Werke counter; Counter | D1 at Regular | NONE | Store; Steal | Common | The story's (XG-092) | As 0022; 3.2 kg | pen=0;hit_step=0;trace=Yes;seen_m=300;legal=Yes;more=PENDING:G27 | Every fourth round glows: bursts are corrected 15% faster, and every adult within 300 m sees the gun | Shows the gun to every adult within 300 m | WPN.HVY (MM: 0081 to 0083; HM: 0093) | NONE | NONE | The same can with a red stripe; every fourth link shows a red tip | NONE |
| AMO.HVY.0031 | Black-powder machine-gun cartridges, 40 | ST | AMO.HVY (black-powder cartridge); Ball; 40 | $122 (Ammunition ladder A2 (ED-476, under F089)) | Pell & Quarrel, Period Arms | Pell & Quarrel, Period Arms counter; Counter | D1 at Regular | NONE | Store; Steal; Craft | Uncommon | The story's (XG-092) | Backpack (5 kg of goods); 1.6 kg | pen=0;hit_step=0;legal=Yes;more=PENDING:G27 | NONE | Fits only the 1880s gun | WPN.HVY (HM: 0091) | AMO.CMP.0006 | NONE | A wooden crate of forty long brass cartridges in feed strips | NONE |
| AMO.HVY.0041 | Heavy rifle round, box of 10 | ST | AMO.HVY (heavy); Ball; 10 | $142 (Ammunition ladder A2 (ED-476, under F089)) | Krasny Kuznets | Krasny Kuznets counter; Tallis & Bramwell, Gunmakers counter; The Poacher's Butcher Shop; Counter | D1 at Regular | NONE | Store; Steal; Craft | Uncommon | The story's (XG-092) | Pockets (one small item) or backpack; 1.2 kg | pen=0;hit_step=0;legal=Yes;more=PENDING:G27 | NONE | No harder hit; heavy | WPN.HVY (SN: 0104; AM: 0112 to 0116) | AMO.CMP.0003; AMO.CMP.0005 | NONE | Ten rounds as long as a hand in a hinged plastic case | NONE |
| AMO.HVY.0042 | Heavy rifle round, explosive, box of 10 | CX | AMO.HVY (heavy); Explosive; 10 | $397 (Ammunition ladder A2 (ED-476, under F089)) | Krasny Kuznets | NONE; Web | D1 with a base (web) | NONE | Web; Steal | Rare | The story's (XG-092) | Pockets (one small item) or backpack; 1.2 kg | pen=1;hit_step=0;damage_class=Blast;blast_m=1;legal=No;more=PENDING:G27 | Blast (ED-359): 1 m on impact, through light cover and car panels; illegal at a frisk | Illegal at a frisk; web only; nearly three times the plain heavy round's price | WPN.HVY (SN: 0104; AM: 0112 to 0116) | NONE | NONE | Unmarked case, rounds with a green-and-yellow banded tip | NONE |
| AMO.HVY.0043 | Heavy machine-gun belt, 50 | ST | AMO.HVY (heavy); Ball; 50 | $836 (Ammunition ladder A3 (ED-476, under F089)) | Krasny Kuznets | Krasny Kuznets counter; Counter | D1 at Friend of the House | NONE | Store; Steal | Rare | The story's (XG-092) | Ready: one belt fitted; spare belts a duffel (one belt; sprint −10%) or the trunk; 6.6 kg | pen=0;hit_step=0;legal=Yes;more=PENDING:G27 | NONE | A heavy can: a duffel or the trunk | WPN.HVY (HM: 0092) | NONE | NONE | A heavy steel can with a carry handle; fifty linked rounds as long as a hand | NONE |
| AMO.HVY.0044 | Subsonic heavy-rifle round, box of 20 | ST | AMO.HVY (subsonic); Subsonic; 20 | $127 (Ammunition ladder A2 (ED-476, under F089)) | Tsurugi Kōsaku | Tsurugi Kōsaku counter; Both | D1 at Regular | NONE | Store; Web; Steal; Craft | Uncommon | The story's (XG-092) | Pockets (one small item); 0.7 kg | pen=0;hit_step=0;legal=Yes;more=PENDING:G27 | The suppressed rifle's own round: no load changes its Low noise (Gate 17 B) | Fits only the suppressed rifle | WPN.HVY (SN: 0105) | AMO.CMP.0003; AMO.CMP.0005 | NONE | A matte black case of twenty long-headed rounds | NONE |
| AMO.HVY.0045 | Anti-tank rifle round, box of 5 | ST | AMO.HVY (anti-tank); Ball; 5 | $167 (Ammunition ladder A2 (ED-476, under F089)) | Krasny Kuznets | Krasny Kuznets counter; Counter | D1 at Regular | NONE | Store; Steal | Uncommon | The story's (XG-092) | Backpack (5 kg of goods); 1.1 kg | pen=0;hit_step=0;legal=Yes;more=PENDING:G27 | NONE | Five rounds a box; fits only the 1910s anti-tank rifle | WPN.HVY (AM: 0111) | NONE | NONE | Five huge 1910s-style rounds in a wooden box with rope handles | NONE |
| AMO.HVY.0051 | Big-bore express round, box of 10 | ST | AMO.HVY (big-bore express); Solid; 10 | $462 (Ammunition ladder A2 (ED-476, under F089)) | Tallis & Bramwell, Gunmakers | The Poacher's Butcher Shop; Counter | D1 at Stranger at the Poacher's Butcher Shop (Gate 8 XG-042) | NONE | Store; Craft | Rare | The story's (XG-092) | Pockets (one small item); 0.9 kg | pen=0;hit_step=0;legal=Yes;more=PENDING:G27 | No key power of its own: the key is the gun (Gate 17 ED-367) | No key power of its own (the gun is the key, ED-367) | WPN.HVY (EL: 0121, 0122) | AMO.CMP.0003; AMO.CMP.0005 | NONE | A leather cartridge wallet of ten fat rounds with rounded solid noses | NONE |
| AMO.HVY.0052 | Four-bore round, box of 5 | ST | AMO.HVY (big-bore express); Solid; 5 | $488 (Ammunition ladder A2 (ED-476, under F089)) | Tallis & Bramwell, Gunmakers | The Poacher's Butcher Shop; Counter | D1 at Stranger at the Poacher's Butcher Shop (Gate 8 XG-042) | NONE | Store; Craft | Rare | The story's (XG-092) | Backpack (5 kg of goods); 1.3 kg | pen=0;hit_step=0;legal=Yes;more=PENDING:G27 | No key power of its own: the key is the gun (Gate 17 ED-367) | One gun only (EL 0123); no key power | WPN.HVY (EL: 0123) | AMO.CMP.0003; AMO.CMP.0005 | NONE | Five brass rounds as thick as a thumb in a wooden block | NONE |
| AMO.HVY.0071 | Rig heavy machine-gun rack fill, 400 | RG | AMO.HVY (heavy); Ball; 400 | $5,320 (Rig-fill band (ED-361: 1.3% to 3.7% of Gate 4 J8's $400k tier-3 floor, under F080)) | Slag Bros Armoury | Slag Bros Armoury; Counter | D1 at Stranger at Slag Bros Armoury | The Death Race's door (XG-063) | Store | Uncommon | Nothing | Racked at the rig's base (ED-361); never carried on foot; 52.0 kg | pen=0;hit_step=0;legal=Yes;more=PENDING:G27 | Paid upfront in physical cash and racked before an event (ED-361); unspent belts stay racked; lost if the rig is cubed without hull cover (F070) | No gain over the gun's card; paid upfront in physical cash | WPN.EXP (RW: 0121, 0122) | NONE | NONE | Two steel cans welded into a rack cradle, a hand-painted serial on the lid | NONE |
| AMO.HVY.0072 | Dense-core rig rack fill, 400 | RG | AMO.HVY (heavy); Dense core; 400 | $9,360 (Rig-fill band (ED-361: 1.3% to 3.7% of Gate 4 J8's $400k tier-3 floor, under F080)) | Slag Bros Armoury | Slag Bros Armoury; Counter | D1 at Stranger at Slag Bros Armoury | The Death Race's door (XG-063) | Store | Rare | Nothing | Racked at the rig's base (ED-361); never carried on foot; 58.0 kg | pen=2;hit_step=0;damage_class=Penetrator;legal=Yes;more=PENDING:G27 | Penetrator (ED-359): through a rig's side and rear armour two steps better; the GDD's depleted-uranium belts (Section 8) | No harder hit on people; dearer than a plain rack fill by $4,040 | WPN.EXP (RW: 0121, 0122) | NONE | 121 | A rack cradle of dull grey linked rounds with dark, heavy cores showing at the tips; a yellow hazard stripe on the can | 2.3% of J8's $400k rig floor, inside ED-361's 1.3% to 3.7% |
| AMO.HVY.0073 | Rig broadside shell rack fill, 48 | RG | AMO.HVY (shell); Heavy buckshot; 48 | $5,860 (Rig-fill band (ED-361: 1.3% to 3.7% of Gate 4 J8's $400k tier-3 floor, under F080)) | Slag Bros Armoury | Slag Bros Armoury; Counter | D1 at Stranger at Slag Bros Armoury | The Death Race's door (XG-063) | Store | Uncommon | Nothing | Racked at the rig's base (ED-361); never carried on foot; 2.4 kg | pen=0;hit_step=1;damage_class=Shot;legal=Yes;more=PENDING:G27 | Paid upfront and racked (ED-361): 48 shells: four full volleys of the six-barrel sides | No gain over the battery's card; paid upfront in physical cash | WPN.EXP (RW: 0127) | NONE | NONE | A welded rack of forty-eight heavy shells, four rows of twelve | NONE |

### AMO.EXP: ordnance (27 rows)

| id | name | class | calibre_class; load_type; box_size | price (price_ref) | maker | store; sold_where | era_2 (door) | use_door | source | rarity | era_1 | carry; weight | combat_stats | special_effect | trade_off | applies_to | components | doc04_row | art_brief | notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| AMO.EXP.0001 | Shoulder rocket, 1940s pattern | OR | AMO.EXP (rocket); High explosive; 1 | $190 (Ammunition ladder A2 (ED-476, under F089)) | Krasny Kuznets | Krasny Kuznets counter; Counter | D1 at Known | NONE | Store; Steal | Uncommon | The story's (XG-092) | Backpack (one; 5 kg of goods) or a duffel (three; sprint −10%); 1.6 kg | damage_class=Blast;blast_m=3;legal=Yes;more=PENDING:G27 | Blast (ED-359) as Gate 18 B gives 0001 | A 1940s tube only; heavy | WPN.EXP (RL: 0001) | NONE | NONE | A finned olive rocket with a rounded warhead and a wire contact lead | NONE |
| AMO.EXP.0002 | Rocket grenade, reloadable launcher pattern | OR | AMO.EXP (rocket); High explosive; 1 | $243 (Ammunition ladder A2 (ED-476, under F089)) | Krasny Kuznets | Krasny Kuznets counter; Counter | D1 at Regular | NONE | Store; Steal; Drop | Common | The story's (XG-092) | Backpack (two) or a duffel (four; sprint −10%); 2.2 kg | damage_class=Blast;blast_m=3;legal=Yes;more=PENDING:G27 | Blast (ED-359) as Gate 18 B gives 0003 | One launcher only (RL 0003) | WPN.EXP (RL: 0003) | NONE | NONE | A cone-nosed warhead on a booster tube with folded fins, a grey stripe round the nose | NONE |
| AMO.EXP.0003 | Guided anti-armour missile, sealed tube | OR | AMO.EXP (guided missile); Guided; 1 | $6,870 (Ammunition ladder A5 (ED-476, under F080)) | Ostvald Werke | Ostvald Werke counter; Counter | D1 at Friend of the House | NONE | Store; Steal | Rare | The story's (XG-092) | The loaded tube rides on the sling; one spare in a duffel (sprint −10%) or the trunk; 9.5 kg | damage_class=Penetrator;blast_m=2.5;legal=Yes;more=PENDING:G27 | The missile and its tube are the round; the sight unit (0004) is kept. Read under F080 as a sealed weapon load (ED-361), also inside F088 | One round in the tube; a $6k-plus load | WPN.EXP (RL: 0004) | NONE | NONE | A squat sealed olive tube with end caps and a stencilled lot band | NONE |
| AMO.EXP.0004 | Heat-seeking missile, sealed tube | OR | AMO.EXP (guided missile); Guided; 1 | $7,370 (Ammunition ladder A5 (ED-476, under F080)) | Krasny Kuznets | Krasny Kuznets counter; Counter | D1 at Friend of the House | NONE | Store; Steal | Rare | The story's (XG-092) | As 0003; 9.0 kg | damage_class=Blast;blast_m=2;legal=Yes;more=PENDING:G27 | The tube is the round; read under F080 (ED-361), also inside F088 | One round in the tube; lock-on needs a heat target (Gate 18 B) | WPN.EXP (RL: 0005) | NONE | NONE | A slim sealed tube with a domed seeker cap, a battery cylinder taped to the side | NONE |
| AMO.EXP.0011 | Launcher grenade, high explosive | OR | AMO.EXP (launcher grenade); High explosive; 1 | $46 (Ammunition ladder A1 (ED-476, under F089)) | Krasny Kuznets | Krasny Kuznets counter; Ostvald Werke counter; Counter | D1 at Known | NONE | Store; Steal; Drop | Common | The story's (XG-092) | The belt (each counts as one of the four throwable places) or the backpack (ten); 0.25 kg | damage_class=Blast;blast_m=4;legal=Yes;more=PENDING:G27 | Blast (ED-359) as Gate 18 B gives the GL rows | Loud; a belt throwable place each | WPN.EXP (GL: 0011 to 0013, 0015) | NONE | NONE | A stubby brass-cased grenade with an olive ogive nose | NONE |
| AMO.EXP.0012 | Launcher sponge round | OR | AMO.EXP (launcher grenade); Sponge; 1 | $27 (Ammunition ladder A1 (ED-476, under F089)) | Ostvald Werke | Ostvald Werke counter; Both | D1 at Known | NONE | Store; Web; Drop | Common | The story's (XG-092) | As 0011; 0.2 kg | damage_class=Impact;lethal=No;stun_s=2;legal=Yes;more=PENDING:G27 | Impact (ED-385): knocks an adult down for 2 s; a downed adult does not die (Gate 19's hand-off) | Never kills; a 2 s knock-down only | WPN.EXP (GL: 0011 to 0013, 0015) | NONE | NONE | A fat round with a blue foam nose | NONE |
| AMO.EXP.0013 | Launcher baton round | OR | AMO.EXP (launcher grenade); Baton; 1 | $29 (Ammunition ladder A1 (ED-476, under F089)) | Ostvald Werke | Ostvald Werke counter; Both | D1 at Known | NONE | Store; Web; Drop | Common | The story's (XG-092) | As 0011; 0.25 kg | damage_class=Impact;lethal=No;stun_s=3;range_pct=-40;legal=Yes;more=PENDING:G27 | Impact (ED-385): three hard rubber batons; knocks an adult down for 3 s at shorter range (Gate 19's hand-off) | Never kills; 40% less range than the sponge | WPN.EXP (GL: 0011 to 0013, 0015) | NONE | NONE | A round with three black rubber cylinders showing at the mouth | NONE |
| AMO.EXP.0014 | Launcher grenade belt, 32 | OR | AMO.EXP (launcher grenade); High explosive; 32 | $1,540 (Ammunition ladder A3 (ED-476, under F089)) | Krasny Kuznets | Krasny Kuznets counter; Counter | D1 at Friend of the House | NONE | Store; Steal | Rare | The story's (XG-092) | Delivered to a base; carried with the tripod gun in a vehicle or set up on the ground (Gate 18 0014); 8.6 kg | damage_class=Blast;blast_m=4;legal=Yes;more=PENDING:G27 | The automatic launcher's belt can | Tripod gun only; delivered to a base | WPN.EXP (GL: 0014) | NONE | NONE | A square steel can holding a folded belt of linked fat grenades | NONE |
| AMO.EXP.0021 | Recoilless round, high explosive | OR | AMO.EXP (recoilless round); High explosive; 1 | $320 (Ammunition ladder A2 (ED-476, under F089)) | Krasny Kuznets | Krasny Kuznets counter; Counter | D1 at Regular | NONE | Store; Steal | Uncommon | The story's (XG-092) | Backpack (one) or a duffel (three; sprint −10%); 3.0 kg | damage_class=Blast;blast_m=3;legal=Yes;more=PENDING:G27 | Blast (ED-359) | Heavy; one round | WPN.EXP (RC: 0021 to 0023) | NONE | NONE | A long perforated-case round with a blunt olive warhead | NONE |
| AMO.EXP.0022 | Recoilless round, anti-armour | OR | AMO.EXP (recoilless round); Anti-armour; 1 | $372 (Ammunition ladder A2 (ED-476, under F089)) | Krasny Kuznets | Krasny Kuznets counter; Counter | D1 at Regular | NONE | Store; Steal | Uncommon | The story's (XG-092) | As 0021; 3.0 kg | damage_class=Penetrator;pen=2;legal=Yes;more=PENDING:G27 | Penetrator (ED-359): through vehicles and brick (Gate 18 B) | Smaller blast on people than the high-explosive round | WPN.EXP (RC: 0021 to 0023) | NONE | NONE | The same case with a pointed black-banded warhead | NONE |
| AMO.EXP.0023 | Recoilless round, anti-personnel flechette | OR | AMO.EXP (recoilless round); Flechette; 1 | $338 (Ammunition ladder A2 (ED-476, under F089)) | Ostvald Werke | Ostvald Werke counter; Counter | D1 at Regular | NONE | Store; Steal | Uncommon | The story's (XG-092) | As 0021; 3.0 kg | damage_class=Fragment;cone_pct=0;legal=Yes;more=PENDING:G27 | Fragment (ED-359): a 30 m cone of darts | Fragment, not Blast: nothing through cover | WPN.EXP (RC: 0023) | NONE | NONE | A flat-nosed round with a white band and a dart symbol | NONE |
| AMO.EXP.0024 | Recoilless round, smoke | OR | AMO.EXP (recoilless round); Smoke; 1 | $214 (Ammunition ladder A2 (ED-476, under F089)) | Ostvald Werke | Ostvald Werke counter; Counter | D1 at Regular | NONE | Store; Steal | Uncommon | The story's (XG-092) | As 0021; 3.0 kg | damage_class=Smoke;legal=Yes;more=PENDING:G27 | Smoke (ED-359): a 20 m screen for 25 s where it lands | No harm; a screen for both sides | WPN.EXP (RC: 0023) | NONE | NONE | A light-green banded round | NONE |
| AMO.EXP.0031 | Light mortar bomb | OR | AMO.EXP (mortar bomb); High explosive; 1 | $72 (Ammunition ladder A1 (ED-476, under F089)) | Krasny Kuznets | Krasny Kuznets counter; Counter | D1 at Known | NONE | Store; Steal | Common | The story's (XG-092) | Backpack (three) or a duffel (six; sprint −10%); 1.4 kg | damage_class=Blast;blast_m=4;legal=Yes;more=PENDING:G27 | Blast (ED-359) | Light blast; a mortar only | WPN.EXP (MO: 0031) | NONE | NONE | A small teardrop bomb with fins and a red safety pin | NONE |
| AMO.EXP.0032 | Medium mortar bomb | OR | AMO.EXP (mortar bomb); High explosive; 1 | $153 (Ammunition ladder A2 (ED-476, under F089)) | Krasny Kuznets | Krasny Kuznets counter; Counter | D1 at Regular | NONE | Store; Steal | Common | The story's (XG-092) | Backpack (one) or a duffel (three; sprint −10%); 3.3 kg | damage_class=Blast;blast_m=8;legal=Yes;more=PENDING:G27 | Blast (ED-359) | Heavy; a mortar only | WPN.EXP (MO: 0032) | NONE | NONE | A teardrop bomb as long as a forearm in a fibre tube | NONE |
| AMO.EXP.0033 | Heavy mortar bomb | OR | AMO.EXP (mortar bomb); High explosive; 1 | $427 (Ammunition ladder A2 (ED-476, under F089)) | Krasny Kuznets | Krasny Kuznets counter; Counter | D1 at Friend of the House | NONE | Store; Steal | Uncommon | The story's (XG-092) | Trunk only, or the carriage's limber (Gate 18 0033); not carried on foot; 13.0 kg | damage_class=Blast;blast_m=15;legal=Yes;more=PENDING:G27 | Blast (ED-359) | Trunk only | WPN.EXP (MO: 0033) | NONE | NONE | A long heavy bomb in a two-handled wooden crate | NONE |
| AMO.EXP.0034 | Medium mortar smoke bomb | OR | AMO.EXP (mortar bomb); Smoke; 1 | $131 (Ammunition ladder A2 (ED-476, under F089)) | Ostvald Werke | Ostvald Werke counter; Counter | D1 at Regular | NONE | Store; Steal | Common | The story's (XG-092) | As 0032; 3.2 kg | damage_class=Smoke;legal=Yes;more=PENDING:G27 | Smoke (ED-359): a 30 m screen for 40 s | No harm | WPN.EXP (MO: 0032) | NONE | NONE | The medium bomb with a pale green body | NONE |
| AMO.EXP.0041 | Flamethrower fuel tank | OR | AMO.EXP (fuel); Fuel; 1 | $60 (Ammunition ladder A1 (ED-476, under F089)) | Copperbend Tool & Powder Co. | Copperbend Tool & Powder Co. counter; Krasny Kuznets counter; Counter | D1 at Regular | NONE | Store; Steal | Common | The story's (XG-092) | The fitted tank rides on the back frame; a spare tank in a duffel (sprint −10%); 8.0 kg | damage_class=Fire;legal=Yes;more=PENDING:G27 | One tank's burn time is the weapon's `fuel_s` (Gate 18 B) | A heavy tank; one burn per tank | WPN.EXP (FL: 0041, 0042) | NONE | NONE | A dented steel tank with a quick-coupling valve and a stencilled hazard diamond | NONE |
| AMO.EXP.0042 | Incendiary rocket clip, four | OR | AMO.EXP (incendiary rocket clip); Incendiary; 4 | $764 (Ammunition ladder A3 (ED-476, under F089)) | Krasny Kuznets | Krasny Kuznets counter; Counter | D1 at Friend of the House | NONE | Store; Steal | Rare | The story's (XG-092) | Backpack (one clip); 4.6 kg | damage_class=Fire;blast_m=6;legal=Yes;more=PENDING:G27 | Fire (ED-359): Gate 18 B's 6 m | Four shots a clip; $764 | WPN.EXP (FL: 0043) | NONE | NONE | Four short tubes clipped in a carry frame, red caps on each | NONE |
| AMO.EXP.0043 | Vehicle flame projector fuel, one tank | OR | AMO.EXP (fuel); Fuel; 1 | $412 (Ammunition ladder A2 (ED-476, under F089)) | Copperbend Tool & Powder Co. | Copperbend Tool & Powder Co. counter; Counter | D1 at Friend of the House | NONE | Store; Steal | Uncommon | The story's (XG-092) | Delivered to the base that garages the vehicle; filled in the vehicle; 40.0 kg | damage_class=Fire;legal=Yes;more=PENDING:G27 | One vehicle tank (Gate 18 0114) | Vehicle only | WPN.EXP (VW: 0114) | NONE | NONE | A drum with a pump hose, stencilled flammable | NONE |
| AMO.EXP.0051 | Speargun spears, three | OR | AMO.EXP (spear); Spear; 3 | $57 (Ammunition ladder A1 (ED-476, under F089)) | Liberty Hollow Firearms Co. | Liberty Hollow Firearms Co. counter; Both | D1 at Stranger | NONE | Store; Web | Common | The story's (XG-092) | Ready: clipped along the speargun (one long gun place); 1.2 kg | pen=0;hit_step=0;recover_pct=70;legal=Yes;more=PENDING:G27 | Recovered by pick-up 70% of the time, under water too | A slow single shot; recovered only by pick-up | WPN.EXP (HG: 0081, 0082) | NONE | NONE | Three steel shafts with barbed flip-tips | NONE |
| AMO.EXP.0052 | Deck harpoon and line | OR | AMO.EXP (harpoon); Harpoon; 1 | $135 (Ammunition ladder A2 (ED-476, under F089)) | Liberty Hollow Firearms Co. | Liberty Hollow Firearms Co. counter; Counter | D1 at Known | NONE | Store; Steal | Uncommon | The story's (XG-092) | Stored at the boat's bow with the cannon (Gate 18 0083); not carried on foot; 6.0 kg | damage_class=Pierce;legal=Yes;more=PENDING:G27 | A hit holds a boat-sized target on the line (Gate 18 0083); not a key | Boat only; not a key | WPN.EXP (HG: 0083) | NONE | NONE | An iron harpoon with a toggling head and a coil of tarred line | NONE |
| AMO.EXP.0053 | Explosive harpoon head, Tier II, one hunt | KL | AMO.EXP (explosive harpoon head); Key load; 1 | $8,000 (Key-load point, Tier II (ED-362: 2% of F003 per hunt)) | Tallis & Bramwell, Gunmakers | The Quarry Lodge; Counter | Found: the Quarry Lodge, to a holder of WPN.EXP.0084 (sold only against that kind's Sign, ED-374) | Each hunt Found (Gate 8 XG-042) | Store | Rare | Nothing | Backpack (5 kg of goods); 3.5 kg | damage_class=Blast;blast_m=2;legal=Yes;more=PENDING:G27 | One hunt's heads for 0084, the key of one Tier II water kind (ED-374); no power on any other gun | Power on one Tier II water kind only; one hunt | WPN.EXP (HG: 0084) | NONE | 100 | Two fat brass-cased warheads that screw onto a harpoon shaft, in a padded case | Price stands as ED-362 set it |
| AMO.EXP.0054 | Explosive harpoon head, Tier III, one hunt | KL | AMO.EXP (explosive harpoon head); Key load; 1 | $30,000 (Key-load point, Tier III (ED-362: 2% of F004 per hunt)) | Tallis & Bramwell, Gunmakers | The Quarry Lodge; Counter | Found: the Quarry Lodge, to a holder of WPN.EXP.0085 (ED-374) | Each hunt Found (Gate 8 XG-042) | Store | Rare | Nothing | Delivered to a base with the bow-mounted cannon (Gate 18 0085: Base); 12.0 kg | damage_class=Blast;blast_m=4;legal=Yes;more=PENDING:G27 | One hunt's heads for 0085, the Megalodon's key (ED-374) | Power on the Megalodon only; one hunt; delivered to a base | WPN.EXP (HG: 0085) | NONE | 100 | A crate of two heavy steel warheads, each as long as an arm | Price stands as ED-362 set it |
| AMO.EXP.0061 | Nitrogen charge, one hunt | HL | AMO.EXP (nitrogen charge); Key load; 1 | Not cash (Not cash: hauled, never sold (ED-375; cargo value $8k a hunt for Gate 92)) | NONE | NONE; None | Found: MI-053's tanker haul (Gate 48) | Each hunt Found (Gate 8 XG-042) | Steal | Rare | Nothing | The cannon's backpack dewar holds one charge; more only in the tanker; 20.0 kg | damage_class=Cold;legal=Yes;more=PENDING:G27 | Charges the Lab Coat cannon (Gate 18 0091) for one hunt; comes only from MI-050's tank farm through MI-053's tanker haul | Not sold: hauled across the mountains (ED-375); power on the Slurry only | WPN.EXP (NC: 0091) | NONE | NONE | A frosted silver dewar flask with a hissing relief valve | If Rachel takes ED-060's magnet change, the charge still comes only from the haul (Gate 18 ED-375) |
| AMO.EXP.0071 | Autocannon belt, 50 | OR | AMO.EXP (autocannon belt); High explosive; 50 | $2,940 (Ammunition ladder A4 (ED-476, under F089)) | Krasny Kuznets | Krasny Kuznets counter; Counter | D1 at Friend of the House | NONE | Store; Steal | Rare | The story's (XG-092) | Delivered to the base that garages the vehicle; loaded in the vehicle; 22.0 kg | damage_class=Blast;blast_m=1;legal=Yes;more=PENDING:G27 | Blast (ED-359) | Vehicle only | WPN.EXP (VW: 0111) | NONE | NONE | A steel ammunition box of fifty linked cannon shells with yellow bands | NONE |
| AMO.EXP.0072 | 30 mm rotary-cannon drum, 100 | OR | AMO.EXP (30 mm drum); Penetrator; 100 | $4,470 (Ammunition ladder A4 (ED-476, under F089)) | Krasny Kuznets | Krasny Kuznets counter; Counter | D1 at Friend of the House | NONE | Store; Steal | Rare | The story's (XG-092) | Delivered to the base that garages the aircraft or vehicle; 70.0 kg | damage_class=Penetrator;pen=2;legal=Yes;more=PENDING:G27 | Penetrator (ED-359) | Vehicle or aircraft only; the gun is never sold new (fence only) | WPN.EXP (VW: 0112) | NONE | NONE | A drum-shaped magazine with a feed chute, stencilled 100 | 0112 is never sold new (fence only); its drum is sold so a found gun can fire |
| AMO.EXP.0073 | Depth charge | OR | AMO.EXP (depth charge); High explosive; 1 | $460 (Ammunition ladder A2 (ED-476, under F089)) | Krasny Kuznets | Krasny Kuznets counter; Counter | D1 at Friend of the House | NONE | Store; Steal | Uncommon | The story's (XG-092) | Racked beside the deck mount (Gate 18 0113); not carried on foot; 25.0 kg | damage_class=Blast;blast_m=15;legal=Yes;more=PENDING:G27 | Blast (ED-359) under water | Boat only | WPN.EXP (VW: 0113) | NONE | NONE | A drum-shaped charge with a pistol fuse in one end | NONE |

### AMO.LSL: less-lethal loads (8 rows)

| id | name | class | calibre_class; load_type; box_size | price (price_ref) | maker | store; sold_where | era_2 (door) | use_door | source | rarity | era_1 | carry; weight | combat_stats | special_effect | trade_off | applies_to | components | doc04_row | art_brief | notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| AMO.LSL.0001 | Probe cartridges, pair | LL | AMO.LSL (probe cartridge); Probe; 2 | $56 (Gate 19 E6 working figure ($28 each), Ammunition ladder A1 (ED-476, under F089)) | Ostvald Werke | Ostvald Werke counter; Both | D1 at Stranger | NONE | Store; Web; Drop | Common | The story's (XG-092) | Pockets (one small item); 0.1 kg | damage_class=Stun;lethal=No;legal=Yes;more=PENDING:G27 | Stun (ED-359) as Gate 19 gives its stun guns | Two shots only; contact range (Gate 19) | WPN.LSL (SG: 0002, 0003) | NONE | NONE | Two snap-in cartridges with yellow wire doors | NONE |
| AMO.LSL.0002 | Pepper balls, tube of 65 | LL | AMO.LSL (pepper ball); Irritant; 65 | $195 (Gate 19 E6 working figure ($3 each), Ammunition ladder A2 (ED-476, under F089)) | Ostvald Werke | Ostvald Werke counter; Both | D1 at Stranger | NONE | Store; Web; Drop | Common | The story's (XG-092) | Ready: the magazine or hopper and one tube; spare tubes backpack; 0.6 kg | damage_class=Irritant;lethal=No;legal=Yes;more=PENDING:G27 | Irritant (ED-359) as Gate 19 gives 0023, 0024 | Never kills; wind blows it back (Gate 19) | WPN.LSL (IR: 0023, 0024) | NONE | NONE | A clear tube of orange powder-filled balls | NONE |
| AMO.LSL.0003 | Beanbag shells, box of 12 | LL | AMO.LSL (beanbag and rubber shells); Beanbag; 12 | $71 (Gate 19 E6 working figure ($6 each, rounded to $5.92), Ammunition ladder A1 (ED-476, under F089)) | Ostvald Werke | Ostvald Werke counter; Both | D1 at Stranger | NONE | Store; Web; Drop | Common | The story's (XG-092) | As AMO.HVY.0001; 0.5 kg | damage_class=Impact;lethal=No;legal=Yes;more=PENDING:G27 | Impact (ED-385): knocks an adult down at range (Gate 19 KI) | Never kills; one target per shell | WPN.LSL (KI: 0031, 0032) | NONE | NONE | Clear shells with a folded cloth bag inside | NONE |
| AMO.LSL.0004 | Rubber-pellet shells, box of 12 | LL | AMO.LSL (beanbag and rubber shells); Rubber pellets; 12 | $61 (Gate 19 E6 working figure ($5 each, rounded to $5.08), Ammunition ladder A1 (ED-476, under F089)) | Ostvald Werke | Ostvald Werke counter; Both | D1 at Stranger | NONE | Store; Web; Drop | Common | The story's (XG-092) | As AMO.HVY.0001; 0.5 kg | damage_class=Impact;lethal=No;cone_pct=20;hit_step=-1;legal=Yes;more=PENDING:G27 | Impact (ED-385): a stinging cone that turns a crowd; rarely knocks down | Never kills; rarely knocks down | WPN.LSL (KI: 0031, 0032) | NONE | NONE | Green shells with black rubber balls visible at the mouth | NONE |
| AMO.LSL.0005 | Street net cartridge | LL | AMO.LSL (street net cartridge); Net; 1 | $38 (Gate 19 E6 working figure, Ammunition ladder A1 (ED-476, under F089)) | Ostvald Werke | Ostvald Werke counter; The Poacher's Butcher Shop; Both | D1 at Stranger | NONE | Store; Web | Common | The story's (XG-092) | Backpack (5 kg of goods); 0.6 kg | damage_class=Net;lethal=No;legal=Yes;more=PENDING:G27 | Net (ED-385): wraps an adult for Gate 19's hold_s | One wrap per cartridge | WPN.LSL (NL: 0041 to 0043) | NONE | NONE | A square canister with a folded net and four weights | NONE |
| AMO.LSL.0006 | Street darts, 12 | LL | AMO.LSL (street dart); Dart; 12 | $192 (Gate 19 E6 working figure ($16 each), Ammunition ladder A2 (ED-476, under F089)) | Liberty Hollow Firearms Co. | Liberty Hollow Firearms Co. counter; The Poacher's Butcher Shop; Both | D1 at Stranger | NONE | Store; Web | Common | The story's (XG-092) | Pockets (one small item); 0.1 kg | damage_class=Pierce;lethal=No;legal=Yes;more=PENDING:G27 | A street dart as Gate 19 gives it (sedate_s on an adult); sedative hunt loads are HNT.CAP | Slow to act (Gate 19 sedate_s) | WPN.LSL (DG: 0051 to 0054) | NONE | NONE | Twelve feathered darts in a foam case | NONE |
| AMO.LSL.0007 | Signal flares, 6 | LL | AMO.LSL (flare); Flare; 6 | $84 (Gate 19 E6 working figure ($14 each), Ammunition ladder A1 (ED-476, under F089)) | Copperbend Tool & Powder Co. | Copperbend Tool & Powder Co. counter; Both | D1 at Stranger | NONE | Store; Web | Common | The story's (XG-092) | Pockets (one small item); 0.4 kg | damage_class=Fire;legal=Yes;more=PENDING:G27 | Fire (ED-359) only on a direct hit; a red light seen 2 km away for 40 s | Shows where the shooter is for 40 s | WPN.LSL (FG: 0061, 0062) | NONE | NONE | Six fat red cartridges in a waterproof tub | NONE |
| AMO.LSL.0008 | Nail strips, box of 6 | LL | AMO.LSL (nail strip); Nail; 6 | $54 (Gate 19 E6 working figure ($9 a strip), Ammunition ladder A1 (ED-476, under F089)) | Copperbend Tool & Powder Co. | Copperbend Tool & Powder Co. counter; Both | D1 at Stranger | NONE | Store; Web | Common | The story's (XG-092) | Pockets (one small item); 1.0 kg | damage_class=Pierce;legal=Yes;more=PENDING:G27 | Gate 19 0081's strips | Stops a car, not a person | WPN.LSL (TL: 0081) | NONE | NONE | A cardboard box of six glued nail strips | NONE |

### AMO.PRO: prototype loads (Gate 20) (13 rows)

| id | name | class | calibre_class; load_type; box_size | price (price_ref) | maker | store; sold_where | era_2 (door) | use_door | source | rarity | era_1 | carry; weight | combat_stats | special_effect | trade_off | applies_to | components | doc04_row | art_brief | notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| AMO.PRO.0001 | Rocket-bullet round load | PX | AMO.PRO; Prototype load; 3 | $5,250 (Gate 20 E6 working figure; Ammunition ladder A5 (ED-476, under F088)) | Bates Defense Solutions | NONE; Web | D1 with a base (web) | NONE | Web; Steal | Rare | Nothing | Backpack (5 kg of goods); 2.5 kg | fills=3;legal=No;more=PENDING:G27 | A load fills the weapon three times (Gate 20 ED-401); the effect is the weapon's own (Gate 20 B) | Web only, illegal, $5k-plus a load | WPN.PRO (RB: 0001 to 0004) | NONE | NONE | Three stubby rocket-bullet rounds, each a blunt steel slug with three short swept fins folded flat along the tail and one wide flared exhaust bell at the base, banded in Bates test paint and clipped in a ribbed card strip | NONE |
| AMO.PRO.0011 | Caseless block load | PX | AMO.PRO; Prototype load; 3 | $9,350 (Gate 20 E6 working figure; Ammunition ladder A5 (ED-476, under F088)) | Bates Defense Solutions | NONE; Web | D1 with a base (web) | NONE | Web; Steal | Rare | Nothing | Backpack (5 kg of goods); 2.5 kg | fills=3;legal=No;more=PENDING:G27 | A load fills the weapon three times (Gate 20 ED-401); the effect is the weapon's own (Gate 20 B) | Web only, illegal, $5k-plus a load | WPN.PRO (CL: 0011 to 0014) | NONE | NONE | Square orange blocks with the bullet set in, in a sealed pouch | NONE |
| AMO.PRO.0021 | Flechette round load | PX | AMO.PRO; Prototype load; 3 | $5,950 (Gate 20 E6 working figure; Ammunition ladder A5 (ED-476, under F088)) | Bates Defense Solutions | NONE; Web | D1 with a base (web) | NONE | Web; Steal | Rare | Nothing | Backpack (5 kg of goods); 2.5 kg | fills=3;legal=No;more=PENDING:G27 | A load fills the weapon three times (Gate 20 ED-401); the effect is the weapon's own (Gate 20 B) | Web only, illegal, $5k-plus a load | WPN.PRO (FL: 0021 to 0024) | NONE | NONE | Slim plastic sabots each holding one steel dart | NONE |
| AMO.PRO.0031 | Stacked barrel block load | PX | AMO.PRO; Prototype load; 3 | $9,600 (Gate 20 E6 working figure; Ammunition ladder A5 (ED-476, under F088)) | Bates Defense Solutions | NONE; Web | D1 with a base (web) | NONE | Web; Steal | Rare | Nothing | Backpack (5 kg of goods); 2.5 kg | fills=3;legal=No;more=PENDING:G27 | A load fills the weapon three times (Gate 20 ED-401); the effect is the weapon's own (Gate 20 B) | Web only, illegal, $5k-plus a load | WPN.PRO (SR: 0031 to 0034) | NONE | NONE | A replacement barrel block with its rounds stacked nose to tail inside | NONE |
| AMO.PRO.0041 | Coil slug and cell load | PX | AMO.PRO; Prototype load; 3 | $12,700 (Gate 20 E6 working figure; Ammunition ladder A5 (ED-476, under F088)) | Bates Defense Solutions | NONE; Web | D1 with a base (web) | NONE | Web; Steal | Rare | Nothing | Backpack (5 kg of goods); 2.5 kg | fills=3;legal=No;more=PENDING:G27 | A load fills the weapon three times (Gate 20 ED-401); the effect is the weapon's own (Gate 20 B) | Web only, illegal, $5k-plus a load | WPN.PRO (EM: 0041 to 0044) | NONE | NONE | Steel slugs in a clip beside a white power cell | NONE |
| AMO.PRO.0045 | Rail slug and cell box | PX | AMO.PRO; Prototype load; 3 | $38,000 (Gate 20 E6 working figure; Ammunition ladder A6 (ED-476, under F088)) | Bates Defense Solutions | NONE; Web | D1 with a base (web) | NONE | Web; Steal | Rare | Nothing | Backpack (5 kg of goods); 5.0 kg | fills=3;legal=No;more=PENDING:G27 | A load fills the weapon three times (Gate 20 ED-401); the effect is the weapon's own (Gate 20 B) | Web only, illegal, $5k-plus a load | WPN.PRO (EM: 0045 to 0048) | NONE | NONE | A heavy white case of tungsten-coloured slugs and a large cell | NONE |
| AMO.PRO.0051 | Dazzler cell load | PX | AMO.PRO; Prototype load; 3 | $5,100 (Gate 20 E6 working figure; Ammunition ladder A5 (ED-476, under F088)) | Bates Defense Solutions | NONE; Web | D1 with a base (web) | NONE | Web; Steal | Rare | Nothing | Backpack (5 kg of goods); 2.5 kg | fills=3;legal=No;more=PENDING:G27 | A load fills the weapon three times (Gate 20 ED-401); the effect is the weapon's own (Gate 20 B) | Web only, illegal, $5k-plus a load | WPN.PRO (DE: 0051 to 0054) | NONE | NONE | Three white cells with a blue window | NONE |
| AMO.PRO.0055 | Beam power pack load | PX | AMO.PRO; Prototype load; 3 | $34,200 (Gate 20 E6 working figure; Ammunition ladder A6 (ED-476, under F088)) | Bates Defense Solutions | NONE; Web | D1 with a base (web) | NONE | Web; Steal | Rare | Nothing | Backpack (5 kg of goods); 5.0 kg | fills=3;legal=No;more=PENDING:G27 | A load fills the weapon three times (Gate 20 ED-401); the effect is the weapon's own (Gate 20 B) | Web only, illegal, $5k-plus a load | WPN.PRO (DE: 0055 to 0058) | NONE | NONE | A ribbed white power pack with a heat-sink fin | NONE |
| AMO.PRO.0061 | Acoustic cell load | PX | AMO.PRO; Prototype load; 3 | $8,950 (Gate 20 E6 working figure; Ammunition ladder A5 (ED-476, under F088)) | Bates Defense Solutions | NONE; Web | D1 with a base (web) | NONE | Web; Steal | Rare | Nothing | Backpack (5 kg of goods); 2.5 kg | fills=3;legal=No;more=PENDING:G27 | A load fills the weapon three times (Gate 20 ED-401); the effect is the weapon's own (Gate 20 B) | Web only, illegal, $5k-plus a load | WPN.PRO (SN: 0061 to 0064) | NONE | NONE | Square grey cells with a speaker-grille face | NONE |
| AMO.PRO.0071 | Heat-beam power pack load | PX | AMO.PRO; Prototype load; 3 | $16,800 (Gate 20 E6 working figure; Ammunition ladder A5 (ED-476, under F088)) | Bates Defense Solutions | NONE; Web | D1 with a base (web) | NONE | Web; Steal | Rare | Nothing | Backpack (5 kg of goods); 2.5 kg | fills=3;legal=No;more=PENDING:G27 | A load fills the weapon three times (Gate 20 ED-401); the effect is the weapon's own (Gate 20 B) | Web only, illegal, $5k-plus a load | WPN.PRO (AD: 0071 to 0074) | NONE | NONE | A flat battery slab with a thick cable | NONE |
| AMO.PRO.0081 | Guided round load | PX | AMO.PRO; Prototype load; 3 | $14,350 (Gate 20 E6 working figure; Ammunition ladder A5 (ED-476, under F088)) | Bates Defense Solutions | NONE; Web | D1 with a base (web) | NONE | Web; Steal | Rare | Nothing | Backpack (5 kg of goods); 2.5 kg | fills=3;legal=No;more=PENDING:G27 | A load fills the weapon three times (Gate 20 ED-401); the effect is the weapon's own (Gate 20 B) | Web only, illegal, $5k-plus a load | WPN.PRO (GD: 0081 to 0084) | NONE | NONE | Rounds with a tiny glass eye in the nose, in a padded box | NONE |
| AMO.PRO.0085 | Airburst grenade load | PX | AMO.PRO; Prototype load; 3 | $17,300 (Gate 20 E6 working figure; Ammunition ladder A5 (ED-476, under F088)) | Bates Defense Solutions | NONE; Web | D1 with a base (web) | NONE | Web; Steal | Rare | Nothing | Backpack (5 kg of goods); 2.5 kg | fills=3;legal=No;more=PENDING:G27 | A load fills the weapon three times (Gate 20 ED-401); the effect is the weapon's own (Gate 20 B) | Web only, illegal, $5k-plus a load | WPN.PRO (GD: 0085 to 0088) | NONE | NONE | Fat grenades with a programmable fuse ring | NONE |
| AMO.PRO.0091 | Cannon belt load | PX | AMO.PRO; Prototype load; 3 | $41,300 (Gate 20 E6 working figure; Ammunition ladder A6 (ED-476, under F088)) | Bates Defense Solutions | NONE; Web | D1 with a base (web) | NONE | Web; Steal | Rare | Nothing | Backpack (5 kg of goods); 5.0 kg | fills=3;legal=No;more=PENDING:G27 | A load fills the weapon three times (Gate 20 ED-401); the effect is the weapon's own (Gate 20 B) | Web only, illegal, $5k-plus a load | WPN.PRO (EX: 0091 to 0094) | NONE | NONE | A belt of linked shells in a backpack feed box | NONE |

### AMO.FAC: faction loads (Gate 21) (6 rows)

| id | name | class | calibre_class; load_type; box_size | price (price_ref) | maker | store; sold_where | era_2 (door) | use_door | source | rarity | era_1 | carry; weight | combat_stats | special_effect | trade_off | applies_to | components | doc04_row | art_brief | notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| AMO.FAC.0001 | Cryo canister load | FX | AMO.FAC; Faction load; 3 | $14,850 (Gate 21 E6 working figure; Ammunition ladder A5 (ED-476, under F088)) | NONE | NONE; Web | D1 with a base (web) | NONE | Web; Steal | Rare | Nothing (XG-038) | Backpack (5 kg of goods); 2.0 kg | fills=3;legal=No;more=PENDING:G27 | A load fills an Unkeyed piece three times; a keyed piece takes none (its cells are billed by the quartermaster, Gate 21 ED-406) | Web only (fenced quartermaster stock), illegal; useless in a keyed piece | WPN.FAC (CR: 0001 to 0005, Unkeyed rows) | NONE | NONE | Frosted canisters with a blue valve | NONE |
| AMO.FAC.0011 | Shrink cell load | FX | AMO.FAC; Faction load; 3 | $12,650 (Gate 21 E6 working figure; Ammunition ladder A5 (ED-476, under F088)) | NONE | NONE; Web | D1 with a base (web) | NONE | Web; Steal | Rare | Nothing (XG-038) | Backpack (5 kg of goods); 2.0 kg | fills=3;legal=No;more=PENDING:G27 | A load fills an Unkeyed piece three times; a keyed piece takes none (its cells are billed by the quartermaster, Gate 21 ED-406) | Web only (fenced quartermaster stock), illegal; useless in a keyed piece | WPN.FAC (SK: 0011 to 0015, Unkeyed rows) | NONE | NONE | Glass cells with a violet glow | NONE |
| AMO.FAC.0021 | Blanker cartridge load | FX | AMO.FAC; Faction load; 3 | $8,850 (Gate 21 E6 working figure; Ammunition ladder A5 (ED-476, under F088)) | NONE | NONE; Web | D1 with a base (web) | NONE | Web; Steal | Rare | Nothing (XG-039) | Backpack (5 kg of goods); 2.0 kg | fills=3;legal=No;more=PENDING:G27 | A load fills an Unkeyed piece three times; a keyed piece takes none (its cells are billed by the quartermaster, Gate 21 ED-406) | Web only (fenced quartermaster stock), illegal; useless in a keyed piece | WPN.FAC (BL: 0021 to 0025, Unkeyed rows) | NONE | NONE | Matte black cartridges with no markings at all | NONE |
| AMO.FAC.0031 | Disintegrator cell load | FX | AMO.FAC; Faction load; 3 | $54,350 (Gate 21 E6 working figure; Ammunition ladder A6 (ED-476, under F088)) | NONE | NONE; Web | D1 with a base (web) | NONE | Web; Steal | Rare | Nothing (XG-039) | Backpack (5 kg of goods); 2.0 kg | fills=3;legal=No;more=PENDING:G27 | A load fills an Unkeyed piece three times; a keyed piece takes none (its cells are billed by the quartermaster, Gate 21 ED-406) | Web only (fenced quartermaster stock), illegal; useless in a keyed piece | WPN.FAC (DS: 0031 to 0035, Unkeyed rows) | NONE | NONE | Green-lit cells in a ribbed alien housing | NONE |
| AMO.FAC.0041 | Field cell load | FX | AMO.FAC; Faction load; 3 | $18,350 (Gate 21 E6 working figure; Ammunition ladder A5 (ED-476, under F088)) | NONE | NONE; Web | D1 with a base (web) | NONE | Web; Steal | Rare | Nothing (XG-037) | Backpack (5 kg of goods); 2.0 kg | fills=3;legal=No;more=PENDING:G27 | A load fills an Unkeyed piece three times; a keyed piece takes none (its cells are billed by the quartermaster, Gate 21 ED-406) | Web only (fenced quartermaster stock), illegal; useless in a keyed piece | WPN.FAC (GV: 0041 to 0045, Unkeyed rows) | NONE | NONE | Bronze cells with valve tubes behind glass | NONE |
| AMO.FAC.0051 | Grave-salt jar load | FX | AMO.FAC; Faction load; 3 | $9,450 (Gate 21 E6 working figure; Ammunition ladder A5 (ED-476, under F088)) | NONE | NONE; Web | D1 with a base (web) | NONE | Web; Steal | Rare | Rumour (XG-054) | Backpack (5 kg of goods); 2.0 kg | fills=3;legal=No;more=PENDING:G27 | A load fills an Unkeyed piece three times; a keyed piece takes none (its cells are billed by the quartermaster, Gate 21 ED-406) | Web only (fenced quartermaster stock), illegal; useless in a keyed piece | WPN.FAC (BM: 0051 to 0055, Unkeyed rows) | NONE | NONE | Stoppered jars of grey salt sealed with wax | NONE |

### AMO.SPL: special loads (3 rows)

| id | name | class | calibre_class; load_type; box_size | price (price_ref) | maker | store; sold_where | era_2 (door) | use_door | source | rarity | era_1 | carry; weight | combat_stats | special_effect | trade_off | applies_to | components | doc04_row | art_brief | notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| AMO.SPL.0001 | Silver buckshot, one hunt (10 shells) | KL | AMO.SPL (silver buckshot); Silver buckshot; 10 | $8,340 (Key-net band KN2 as ED-387 sets it, applied to a key load (ED-483: $8,001 to $8,800; Tier II 2% point of F003 $400k is $8,000)) | NONE | The Quarry Lodge; Counter | Found: the Quarry Lodge against a Wolfman Sign (ED-367; ED-374); or Craft, MI-052's run | Each hunt Found (Gate 8 XG-042) | Store; Craft | Rare | Nothing | Pockets (one small item); 0.5 kg | pen=0;hit_step=1;damage_class=Shot;cone_pct=0;range_pct=-10;key=Yes;legal=Yes;more=PENDING:G27 | The Wolfman's key (C.14; ED-213): his finishing hit comes only from these shells; against anything else they are heavy buckshot. Fires from any shotgun of Gate 17 (ED-354) | Power on the Wolfman only; sold only against his Sign | WPN.HVY (PU: 0001 to 0008; BK: 0021 to 0026; SE: 0041 to 0043; DR: 0051 to 0053) | NONE | 100 | Ten heavy shells with dull silver shot showing through clear hulls, in a cut-down cigar box | The bench never makes silver (SB-073 critic C); XC-10 |
| AMO.SPL.0002 | Venom gel tin, coats 50 rounds | HL | AMO.SPL (venom coating); Venom coating; 50 | Not cash (Not cash: crafted from a kill (C.14 crafted gear; Gate 4 I14)) | NONE | NONE; None | Found: a kill of the Brood (Gate 49) | NONE | Hunt; Craft | Rare | Nothing | Pockets (one small item); 0.3 kg | slow_pct=30;slow_s=4;legal=No;more=PENDING:G27 | Coats 50 rounds, darts or arrows of any family at the bench (one 2 s hold): a hit slows an adult's movement 30% for 4 s; no effect on the Brood or on any boss | Not bought: crafted from a Brood kill; no effect on a boss | WPN.BOW; WPN.HGN; WPN.RFL; WPN.HVY (any row that fires a round, dart or arrow) | NONE | NONE | A squat green-glass tin with a wax seal and a toad-skin label | The GDD's venom (Section 6; SB-007's gel-poison); the venom melee coating is a different item (H; Gate 28, with Gate 49 for the Brood's crafted gear); legal=No: contraband at a frisk, the tin and any coated rounds (A12, ED-493) |
| AMO.SPL.0003 | Plasma cell load, three cells | FX | AMO.SPL (plasma cell); Plasma cell; 3 | $5,480 (Ammunition ladder A5 (ED-476, under F088)) | NONE | NONE; Web | D1 with a base (web) | NONE | Web; Steal; Contract | Rare | Nothing | Pockets (one small item); 0.9 kg | fills=3;legal=No;more=PENDING:G27 | Three 24-shot cells for the stolen, Unkeyed piece (Gate 21 A); a keyed piece's cells are billed by the Chrononauts' quartermaster (Gate 16 ED-335; Gate 21 ED-406) | Web only, illegal; useless in the keyed piece | WPN.RFL.0011 | NONE | NONE | Three glass cells with a bronze cap and a faint violet glow | Gate 16 ED-335 files these AMO.SPL |

### AMO.CMP: the bench and batch kits (6 rows)

| id | name | class | calibre_class; load_type; box_size | price (price_ref) | maker | store; sold_where | era_2 (door) | use_door | source | rarity | era_1 | carry; weight | combat_stats | special_effect | trade_off | applies_to | components | doc04_row | art_brief | notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| AMO.CMP.0001 | Reloading bench | CM | NONE; Bench; 1 | $4,850 (Bench ladder (ED-479; Ammunition ladder A4 (ED-476, under F089, read per round of the first batch, ED-493))) | Copperbend Tool & Powder Co. | Copperbend Tool & Powder Co. counter; Both | D1 with a base (any plot) | NONE | Store; Web | Common | Nothing | Installed at a base; never carried; NONE | legal=Yes | The Reloading Room: batches of 100 (A2 to A5) | Needs a base and a kit; batches take an in-game hour | NONE | NONE | NONE | A steel-topped bench with a press, a dial gauge in a brass bezel and labelled drawers | NONE |
| AMO.CMP.0002 | Handgun batch kit | CM | NONE; Kit; 1 | $1,260 (Ammunition ladder A3 (ED-476, under F089, read per round of the first batch, ED-493)) | Copperbend Tool & Powder Co. | Copperbend Tool & Powder Co. counter; Both | D1 with a base (any plot) | NONE | Store; Web | Common | Nothing | Fitted to the bench; NONE | legal=Yes | Opens AMO.HGN batches at the bench | Opens its families only; needs the bench | NONE | NONE | NONE | A wooden tray of fitted tools stencilled HANDGUN | NONE |
| AMO.CMP.0003 | Rifle batch kit | CM | NONE; Kit; 1 | $1,570 (Ammunition ladder A3 (ED-476, under F089, read per round of the first batch, ED-493)) | Copperbend Tool & Powder Co. | Copperbend Tool & Powder Co. counter; Both | D1 with a base (any plot) | NONE | Store; Web | Common | Nothing | Fitted to the bench; NONE | legal=Yes | Opens AMO.RFL batches (and AMO.HVY rifle rounds and belts, with 0005) | Opens its families only; needs the bench | NONE | NONE | NONE | A longer tray stencilled RIFLE | NONE |
| AMO.CMP.0004 | Shell batch kit | CM | NONE; Kit; 1 | $960 (Ammunition ladder A3 (ED-476, under F089, read per round of the first batch, ED-493)) | Copperbend Tool & Powder Co. | Copperbend Tool & Powder Co. counter; Both | D1 with a base (any plot) | NONE | Store; Web | Common | Nothing | Fitted to the bench; NONE | legal=Yes | Opens AMO.HVY shell batches (not silver: SB-073 critic C) | Opens its families only; needs the bench | NONE | NONE | NONE | A tray with a hand lever, stencilled SHELL | NONE |
| AMO.CMP.0005 | Heavy and belt batch kit | CM | NONE; Kit; 1 | $2,380 (Ammunition ladder A4 (ED-476, under F089, read per round of the first batch, ED-493)) | Copperbend Tool & Powder Co. | Copperbend Tool & Powder Co. counter; Both | D1 with a base (any plot), at Regular with Copperbend | NONE | Store; Web | Uncommon | Nothing | Fitted to the bench; NONE | legal=Yes | Opens AMO.HVY rifle rounds and belts (with 0003) | Opens its families only; needs the bench | NONE | NONE | NONE | A heavy steel tray with a belt-linking jig | NONE |
| AMO.CMP.0006 | Period batch kit | CM | NONE; Kit; 1 | $620 (Ammunition ladder A3 (ED-476, under F089, read per round of the first batch, ED-493)) | Pell & Quarrel, Period Arms | Pell & Quarrel, Period Arms counter; Both | D1 with a base (any plot) | NONE | Store; Web | Common | Nothing | Fitted to the bench; NONE | legal=Yes | Opens AMO.BOW batches (arrows, bolts, darts, balls, cartridges) | Opens its families only; needs the bench | NONE | NONE | NONE | A walnut box with a fletching jig and labelled trays | NONE |

---

## F. Price-band choice check (K3)

### F1. The ladder (ED-476)

Ammunition sits under Gate 4 F089 ("store ammo $1 to $500 a round; own components save 60%"). Prototype and exotic loads sit under F088 ($5k to $100k a load), and sealed missiles and rig fills under F080 (ED-361). The ammunition ladder prices a **box** (or a load, a tank, a fill). No band's floor equals another band's ceiling (ED-360, ED-372).

| Band | Range (a box or load) | Rows | Examples |
| --- | --- | --- | --- |
| A0 | Not cash | 2 | Nitrogen charge (hauled, ED-375); venom gel (crafted) |
| A1 | $1 to $99 | 53 | Blowgun darts $26 (the cheapest row); service ball $59; birdshot $31; launcher grenade $46 |
| A2 | $100 to $499 | 38 | Small-bore match $133; AP rifle $139; shoulder harpoon $148; full-power belt $264; four-bore $488 |
| A3 | $500 to $1,999 | 7 | Heavy MG belt $836; launcher grenade belt $1,540; kits $620 to $1,570 |
| A4 | $2,000 to $4,999 | 4 | Autocannon belt $2,940; 30 mm drum $4,470; heavy and belt kit $2,380; the bench $4,850 |
| A5 | $5,000 to $24,999 (F088; F080 for sealed missiles) | 20 | Duplex $5,640; guided missile $6,870; prototype and faction loads $5,100 to $18,350; plasma cell load $5,480 |
| A6 | $25,001 to $100,000 (F088) | 4 | Beam pack $34,200; rail box $38,000; cannon belt $41,300; disintegrator load $54,350 (the dearest row) |
| Key point and KN2 (ED-362; ED-387) | $8,000 and $30,000 (the heads, at the tier's 2% point); KN2 $8,001 to $8,800 | 3 | Heads $8,000 and $30,000; silver $8,340 |
| Rig fill (ED-361) | 1.3% to 3.7% of J8's $400k floor: $5,200 to $14,800 (F080) | 3 | $5,320; $5,860; $9,360 |

Per round, every F089 load row is inside $1 to $500. The lowest is the heavy handgun ball at $1.00 (AMO.HGN.0001). The highest is the depth charge at $460 (AMO.EXP.0073).

**The bench and kits (CM rows) under F089 (ED-493).** Gate 4 has no row for a reloading bench or its kits, and F089 prices store ammunition per round. The CM rows are read **per round of the first batch they make** (A4: 100 rounds, shells or balls, 24 arrows or bolts, or one belt): from $6.20 (the period kit over 100 balls) to $202.08 (the bench over a 24-arrow batch), all inside F089's $1 to $500. Their box size of 1 is the item, not a round count. Gate 92 may give the bench a Gate 4 row of its own (L).

**Moved to avoid a shared price** (ED-476). These are working figures only, never a passed gate's row:
- Gate 18 E5: $45 to $46; $70 to $72; $150 to $153; $240 to $243; $420 to $427.
- Gate 19 E6: boxed to $71 and $61.
- Silver: put in KN2 at $8,340, not under the 2% point, so it sits in no capture band (ED-386's C3 runs under $8,000).

### F2. Shared slots: each load wins one thing and gives up another (Gate 13 a1 and a2 R-1)

A weapon's load slot holds one load at a time, so every load of a calibre class shares one slot. Each wins one fact and gives up another against the plain load (ball, field point, small buckshot, round ball):

| Load | Wins | Gives up |
| --- | --- | --- |
| Expanding (hollow-point) | +1 hit class on flesh | −1 cover step; dearer |
| Soft-point (rifle, big-bore) | +1 hit class on flesh and monsters | −1 cover step (rifle) or dearer (big-bore) |
| Hard-cast | +1 cover step | No hit gain; dearer than the soft-point |
| Subsonic | Alert radius one step smaller | 20% to 30% less range; a door later |
| Frangible | Never passes through or ricochets | −1 cover step |
| Match | Tighter group (15% to 20%) | No hit or cover gain; a door later |
| Tracer | Bursts corrected 15% faster | Seen from 300 m |
| Armour-piercing (CX) | +1 cover and armour step | Illegal at a frisk; web only |
| Incendiary (CX) | Fire class | Illegal; web only; dearer |
| Birdshot | Widest cone | −1 hit, −1 cover, −30% range |
| Heavy buckshot | +1 hit inside a narrower cone | −10% range |
| Slug / sabot | Range, cover | No cone; the sabot is rifled-barrel only and one hit class lighter than the slug |
| Flechette | +1 cover step, tighter cone | −1 hit class |
| Rock salt | Never kills | Rarely stops |
| Duplex / triplex (PX) | Two or three hits up close | Wider group, less range; illegal; $5k-plus |
| **Hot recipe** | +1 Stopping (`hit_step +1`) | −1 Handling (recoil recovery 8% slower); ×1.5 wear; 120% bill |
| **Soft recipe** | Quiet Edge | −1 Reach (`range_pct −10`) |
| **Long recipe** | +1 Reach (`range_pct +10`) | −1 Tempo (follow-up 0.05 s slower) |
| **Thrift recipe** | 60% saving | −1 Stopping (`hit_step −1`) |
| **Plain recipe** | 30% saving | Consistency may be below A; it never beats a store load in anything but price |

Store loads against recipes: a store box is always Consistency A, needs no bench and opens at Stranger. A recipe gains a Lean or a saving, pays the bench ($6,110 with its first kit) and risks a misfire grade and a forensics link. So neither dominates. The Leans' steps are open-world steps; in a Gate 6 competition every recipe fires as its plain store load (A5, A13).

### F3. Key loads and rig fills

- **Key loads** are pegged to their boss's tier (SB-073 critic B), outside every graded band. The heads sit at ED-362's 2% point. Silver sits in ED-387's KN2 band, one tier with the Tier II key nets, at a price no net holds. Each key load works on one boss kind, so no two key loads compete for one slot.
- **Rig fills.** The plain heavy fill ($5,320) has no gain. The dense-core fill ($9,360) gains `pen +2` against rig armour and pays $4,040 more an event. The broadside fill ($5,860) is the broadside's only fill.
- **What an event costs.** A war rig carries two RW weapons (Gate 18). Where one is a gun, its fill replaces a pod's: a pod fill and a gun fill cost $10,470 (rockets and the plain gun fill) to $23,960 (missiles and the dense-core fill); two gun fills cost $10,640 to $18,720; the broadside's fill adds the same way. Every full load stays inside Gate 18 E5's $10.3k to $29.2k, so its 1.0% to 2.9% of the $1M buy-in holds. Gate 92 audits it (L).

### F4. Each band's choice

- **A1:** every sub-family's plain load and its first variants. The choice is by fight (flesh, cover, quiet).
- **A2:** the second variants and the contraband. Paying more buys a cover step or a range edge, but costs legality (CX) or a door (match, sabot).
- **A3:** belts and kits. A $836 heavy belt or a $1,260 handgun kit are different investments: one is spent, the other pays back over batches.
- **A4:** the bench ($4,850) against vehicle belts and drums. One is a base investment, the other a vehicle's one load.
- **A5 and A6:** prototype and faction loads ration a weapon that dominates fights. The price is the cost of keeping it fed (ED-401).
- **Superlatives checked:**
  - the cheapest row is the blowgun darts ($26) and the dearest is the disintegrator load ($54,350);
  - Thrift is the only recipe that saves 60%;
  - the bench is the only way to make a Lean;
  - crane crates are the only refill during an event (Gate 18's);
  - silver is the only key load with both a purchase route and a map-run route (the nitrogen charge has only the haul).

### F5. Script checks over E

A script read E and checked:
- every price sits in its band (F1);
- every F089 row's price per round is inside $1 to $500;
- no row price is held by any priced row of Gates 13 to 24 (version 2's rerun read 508 distinct figures from every ID row of Gates 13 to 24, a wider net than version 1's 492) or by another row of E. $8,000 and $30,000 appear in those gates only as Gate 18's figures for these same heads and as Gate 19's band descriptions;
- no row is dominated: no row is cheaper per round and at least as good in every numeric key than a dearer row of the same calibre class and `applies_to`, with equal categorical keys (none found);
- every family in A and B has rows (10 of 10), and every row's family is in them;
- every `damage_class` is one of ED-359's or ED-385's (12 used: Blast, Cold, Fire, Fragment, Impact, Irritant, Net, Penetrator, Pierce, Shot, Smoke, Stun).

By hand against Gates 17, 18 and 19's doors: every weapon has a load at or before its own door (A12).

Durability: no row wears (consumables are replaced; the bench and kits do not wear), so ED-369's dearer-row durability rule is met trivially. Tier is NONE on every row (Gate 10 B3: not C.6 stat gear). No row carries rating points or a spread, and no lean is duplicated in a grade (G0 only).

---

## G. The Gate 2 template (S1)

**1. Name and ID.** The Reloading Room (SB-007, with SB-071's Batch Book), Gate 26; spec ID SPC.026.0001 (Gate 10 E4). New names are working, to Gate 3's screen: the Push dial, the Leans (Hot, Soft, Long, Thrift) and Orrin Tullock (version 2's invented name, screened under Gate 3 C3: see K4 in the record).

**2. One line.** You know what would be cool if ammo was something you made, carried and ran out of, and your own load was your signature?

**3. Sources.** H carries each: SB-007 (carried, abstracted), SB-071 and its three Fixes (carried), SB-072's and SB-073's Fixes, SB-006, SB-014, SB-067, SB-001, MI-050, MI-052, MI-053, MI-181, XG-087, XG-137, GP-08, GP-10, and the hand-offs of Gates 14 to 22.

**4. Era.** Era 1: ordinary bought ammunition is the story's (SB-007; XG-092). Nothing else here shows. Era 2: D1, every row at its door; the bench at any base. Key, special, prototype, faction and rig loads open with their activities (XG-042, XG-063, XG-093; Gate 21's lines). DOC-04 19.4: rows 100 (the safari, on the three named key loads) and 121 (the Death Race, on the depleted-uranium fill) (I).

**5. Feel reference.** SB-007's "a floor everyone touches": rounds that run out and weigh something, and a home bench whose gauge you learn to read. Echoed: physical boxes, a needle gauge, a labelled recipe. Not echoed: any real reloading procedure, figure or tool, any real ammunition brand or box livery.

**6. The core verb and controls.** Verb: **load, carry, make.**
- Swap load: hold Reload 0.5 s on a weapon to open the load wheel (the loads carried), then release on one. That is a full reload.
- Clear a misfire: press Reload, 1.5 s.
- Reload from spares: the weapon's time plus 2 s (backpack) or 3 s (duffel).
- At the bench: hold Use 2 s on a saved recipe to start a batch. Saving a recipe is a dial turn (the stick), one test shot (fire), at most one nudge and one more test shot, then Use 2 s to save.
- Coat with venom: hold Use 2 s with a tin in hand at the bench.
- Timings (placeholders): wheel hold 500 ms; bench holds 2,000 ms; misfire clear 1,500 ms; dial test shot 800 ms; the tells show for 1,200 ms after each shot.

**7. Rules.** A1 to A13. There is no win or lose: the Reloading Room is a system, not a contest.

**8. Minute one (C1).** The player walks into an arms counter at Stranger with the revolver they own.
- *Seen:* a wall of small card boxes behind the clerk, colour-banded by load, with a price on each tag.
- *Heard:* the slap of a box on the glass.
- *A line:* the clerk, "Fifty in a box. That's fifty dollars, and it fits what you're carrying."

The player buys the $50 box (AMO.HGN.0001). The revolver's card shows its round count, and the box goes in a pocket (Gate 7 D1). A red-striped box beside it reads "hollow-point, $81". Its arrows show +1 hit and −1 cover when the player looks at it. That is the first choice.

**9. Hour ten.** At Known with one or two counters (Gate 5 G: about 10 hours), the player carries two loads for their pistol-calibre carbine (WPN.RFL.0072): hollow-point (HGN.0012) for the street and subsonic (HGN.0013) for night entries. They have learned that a spare box in the backpack costs 2 s to reach, and that the AP rounds they want are web-only and illegal at a frisk. They have seen a Copperbend clerk's bench at $4,850 and are saving for it and their first base.

**10. Hour fifty (C2).** **Outcome measure: seconds per armoured plate run.** This is Gate 24's plate run (four plates at 10, 25 and 50 m and one at 100 m, two hits each, from carry), with the 50 m plate armoured and one forced reload. A Heavy-class hit or `pen +1` takes it in two hits; otherwise it takes four. Working figure: 14.0 s for the pistol-calibre carbine (WPN.RFL.0072, range 100 m) on plain service ball (HGN.0011) at a skilled average. Mastery skills, each edge in seconds:
- *Ready-load planning* (never reaching into the backpack mid-run): 1.0 s.
- *Load timing* (swapping to an AP magazine (HGN.0015) before the armoured plate, not at it): 0.8 s.
- *Round counting* (reloading with one round left, never after a dry click): 0.6 s.
- *The dial read* (an A recipe, not a D: D's 1 in 50 misfire over a run's 20 rounds, at 1.5 s each, plus its extra wear): 0.6 s. Against a B recipe the edge is near zero (1 in 1,000), so the skill is reading to A or B rather than drifting to D.

Summed skill edge: **3.0 s.**

**11. Progression.** The ladders are Gate 5's T5 counter ranks (Stranger, Known, Regular, Friend of the House, Family), the web (with a base), and the Lodge and runs for keys.
- A load's door (`era_2`) sets when it can be bought.
- Gate 5 G: Known at about 10 hours; Family at one counter at about 35 hours, the same hours for every style.
- Real weeks to Known: casual (about 5 hours a week) 2 weeks, steady (10) 1 week, grinder (20) half a week.
- The bench needs a base (Gate 5) and $6,110 with its first kit.
- No per-day limit applies, except the Lodge's one silver box per member per full moon (XQ-105).

**12. Customization.** The player sets:
- Leans and recipes, inside A5's one-step gains and costs;
- box labels (the signature, A8);
- which loads to carry for a job.

Tracer colour is cosmetic and Gate 25's (B). Status is shown by a label crewmates copy, and by police posters that name it.

**13. Stakes and failure.**
- Running dry mid-fight.
- A misfire from a D recipe (1.5 s, and one more use's wear inside the ×1.5 cap).
- Hot wear on the weapon (×1.5, capped with SB-072's).
- Contraband rounds confiscated and fined at a frisk (Gate 23 D7).
- A linked recipe adds Heat (A8).
- A rig's racked fills lost with a cubed rig (F070).
- On a full-moon night with no silver, the Wolfman cannot be finished.

Recovering: buy again, re-save the recipe, or wait for the next moon.

**14. Money.**
- Start: $26 to $50 for a first box.
- To keep up: a box per fight or two, or a batch at 40% to 120% of the base bill. A holder of Uncle Slag's Winner's Contract restocks on-foot AMO.EXP and OR rows free at the arms counter (Gate 18 XQ-82, working; A11); rig fills and key loads stay paid.
- The big purchases: the bench and kits (a few thousand dollars), silver at $8,340 a hunt, harpoon heads at $30,000 a hunt, rig fills at $5,320 to $9,360 an event, and prototype and faction loads at up to $54,350.
- Resale: ammunition is never sold back (Gate 4 I1, consumables). The bench and kits sell at store-new 70% or on the fence ladder.

**15. Gear (C.8; C2.3).** C.8 sets no bracket for ammunition outside the safari, so the bracket is one band of this gate's own ladder, **A2** (each box at most $499). The best A2 kit against plain ball on the field 10 run:
- AP for the armoured plate saves two hits: 0.8 s;
- a Hot recipe of service ball (HGN.0011) saves a follow-up on two plates, less its slower recovery: 0.3 s net.

No match load fits this carbine (it fires ball, hollow-point, subsonic, frangible and AP), so none is counted. In-band kit gap: **1.1 s**, under the 3.0 s skill edge. The Hot batch's bill ($142 for 100 rounds) is inside A2. The bench is a base install, not carried kit; it sits in band A4 ($4,850), and with its first kit costs $6,110, outside the A2 bracket, so the Hot recipe is the A2 kit only for a player who already owns a bench.

**16. Anti-farming.**
- Ammunition is never sold, so no buy-and-sell loop exists.
- A Thrift batch at 40% cannot be flipped.
- Drops give the loaded rounds of a weapon, never boxes.
- The Lodge's silver is one box per member per moon. MI-052's run needs the moon and the clubhouse, and the clubhouse silver restocks once per moon (Gate 48).
- Recipes copied in the crew Locker are not new money.

**17. People.** **Orrin Tullock** (Copperbend Tool & Powder Co., the Iron Cradle hardware counter) sells the bench and kits. He is sixties, a former foundry tallyman who counts everything aloud and trusts nobody's gauge but his own. Voice (D-70, D-71: dry, specific, never a catchphrase): *"Read it once. Read it right. Then leave it alone." / "Thrift's fine for paper targets. Paper doesn't shoot back." / "Your label, your problem."* The Quarry Lodge's steward is Gate 47's, and the counters' clerks are Gate 23's.

**18. Places (requests to the map program, R-2, Gate 93).** (1) A magazine room at each base, with a bench place (Gate 89 places it). (2) MI-052's "any Iron Cradle foundry" is the map's, as adopted; nothing new is asked. No new counter: Copperbend's existing counter sells the bench.

**19. Found, not marked (P7).** The Quarry Lodge's doors are found through Gate 11's rumours (ED-370). MI-052's run is found the same way, by the clubhouse's silver and the moon. The Odd Shelf's air-rifle balls are found with the shelf (SB-076). A linked recipe is learned by seeing a poster, never by a marker.

**20. Broadcast moments.** None: ammunition is not a competition (C0 j). The Death Race's broadcast is Gate 66's.

**21. Multiplayer (Gate 9).** Solo or co-op. Crewmates copy recipes in the crew Locker. A guest at your base may run your bench, and the batch is billed to the guest. Ammunition may be traded under Gate 9's rules. An invader takes what Gate 9 says; boxes in a bag go with the bag (A3).

**22. Links.**

| System | This side | Other side |
| --- | --- | --- |
| Weapons (Gates 13 to 22) | Loads fit rows by `applies_to`; no fixed fact moves (A1) | Each gate's rows |
| Bench and parts (Gate 24) | The ammo slot and calibre job read these families | Gate 24 A3, A8 |
| Houses, counters, frisks (Gate 23) | Makers, counters, CX legality | Gate 23 D7, D10 |
| Combat model (Gate 27) | A1's keys are working keys | Gate 27 retunes |
| Balance sheet (Gate 28) | Unowned types named (B) | Gate 28 |
| Carry (Gate 7) | A2's places | Gate 7 D1, D2; XC-20 |
| Alert and heat (Gate 45; C.13) | Quiet Edge; forensics links | Gate 45; XQ-104 |
| Safari and Lodge (Gates 47 to 49) | Key loads; venom | Gate 47 (Lodge, Signs), 48 (MI-052's run; MI-053's haul), 49 (the Brood) |
| Death Race (Gate 66) | Rig fills | RIG.AMR; crane crates |
| Citizen Strike (Gate 71) | No row; the musket's kit is issued | Gate 71 |
| Base (Gate 89) | The bench and magazine room | Gate 89 |
| Economy (Gate 92) | Markups PENDING:G92; cargo values; F089's saving | Gate 92; XC-18 |

**23. Era 1.** Only ordinary bought ammunition is shown, as the story has it (XG-092). The bench, keys, specials and every Era 2 load are absent. Nothing above the 19.1 line is shown.

**24. Limits (R-8).**
- Minors: no minor is shown, harmed or employed in any rule, row or line here. No load affects a minor, and the venom slows adults only.
- Troop 66: their arms are never offered, no row is a Troop 66 load, and Troop 66's gun has no row in any catalogue (Gate 10 E4), so no load lists it.
- Stein Island: not touched.
- Real-person parodies: none (Bates Defense is Gate 23's, unchanged).
- Nothing science-fictional in Era 1.
- No real-world construction, modification or acquisition detail: every load is a stat card; the bench is a dial, a hold, an hour and a bill.

**25. No chores (C0 l; XG-137).**
- Batches run unattended for an in-game hour.
- A recipe is read once, never per batch.
- Components are billed, never stocked or carried.
- Kits and the bench never wear.
- Boxes go to the magazine room by themselves.
- Handloading earns its place by its payoff (Leans the store cannot sell) and is never required: every weapon has a store load (GP-08).

**26. Telemetry hooks.**
1. Share of rounds fired that are handloads at hours 20 and 50: aim 20% and 40%.
2. Lean mix: no Lean over 45% of recipes.
3. Recipe grades: aim A or B on 70% of saves by hour 30.
4. Misfires per hour on D recipes: aim at least one, so the risk is felt.
5. Runs reaching into spares per hour: aim under one by hour 20.
6. Contraband confiscations per hour carried: aim one per 3 to 5 hours.
7. Forensics links per 10 hours: aim one, and a re-save after it.
8. Silver from the Lodge against MI-052's run: aim 50:50 by the third moon.

**27. Open questions.** XQ-103 to XQ-105 (K).

**28. A new player's first fifteen minutes.**
1. (0:00) Era 2 is open. The player's revolver shows four rounds.
2. (0:30) An arms counter. The clerk: "Fifty in a box. That's fifty dollars, and it fits what you're carrying." The player buys AMO.HGN.0001. The box goes in a pocket (the one small item).
3. (2:00) The tag beside it: hollow-point, $81, arrows +1 hit, −1 cover. The player buys a box of it too; with the pocket full, it goes in the backpack (A2).
4. (4:00) The player holds Reload 0.5 s, the load wheel shows two boxes, and they choose hollow-point.
5. (7:00) A street fight. One opponent is behind a car door. The hollow-point does not get through, so the player swaps back to ball (a full reload) and wins.
6. (10:00) The player runs dry after the fight and digs the hollow-point box out of the backpack: the weapon's reload plus 2 s (A2).
7. (13:00) Back at the counter, the clerk: "Armour-piercing? Not over the glass. Not legal, either." The player learns the web route and the frisk cost (A12).
8. (15:00) A poster on a corner board: "the red-label handloads" (someone else's signature). The player now knows handloads exist and that the police learn them.

**29. An expert's session.**
1. Friend of the House with Copperbend. At base, the player saves a Hot hollow-point recipe (HGN.0012) for their pistol-calibre carbine (WPN.RFL.0072) for a bank job. Customization choice (field 12): Hot over Long, giving up 8% recoil recovery for +1 Stopping, since the bank is close range. The dial read (field 10) lands A on the first nudge.
2. Two batches run while they case the bank. Their Soft service-ball recipe (HGN.0011), used in two jobs in this district already, is re-saved under a new label before the third.
3. The bank. Ready-load planning (field 10): three reloads on the belt, none in the bag.
4. On the way out, a frisk point. The AP magazine is in the trunk (Gate 7 D2), not on the player.
5. Full moon. The Lodge has sold this month's box, so the crew runs the Back Nine (MI-052): steal the silver, reach an Iron Cradle foundry, back before the moon sets. Two hunts' shells.

---

## H. Sources carried

| Source | What it asks of Gate 26 | Here | How |
| --- | --- | --- | --- |
| SB-007 The Reloading Room (adopted; critics A, B, C Yes; no Fix lines) | Physical, weighted ammo (300 rifle rounds about 9 kg, and it slows you); thirty types; a handloading bench with pressure signs; signature loads that forensics learn; $1 to $500 a round, components save 60%; Era 2 for exotic loads, Era 1 for ordinary bought ammo; shipments as contract targets | Carried, abstracted | A2 (weight and places: 300 rounds needs a duffel); B (every type); A4 to A8; F1; A12; A3 (shipments). Its real-world reloading controls and pressure signs are replaced by the Push dial and abstract tells (A6), so that no real-world reloading detail appears. Its "blown case and wrecked gun" is read as the D grade's misfire and its extra wear, inside the ×1.5 cap (ED-491) |
| SB-071 The Batch Book (adopted, Gate 26) | Batches of 100; Leans Hot, Soft, Long, Thrift; Consistency A to D; D fails 1 in 50; store ammo A, no Lean; a link after a Lean is used in three jobs | Carried | A4 to A8. **Critic A's Fix** ("Hot's +1 Stopping costs no point and passes the grade total (Gate 6 G), so add −1 Handling"; "keep SB-007's pressure signs, not a bare menu"): met by its aim, version 2 (ED-490; XC-22). In a Gate 6 competition no Lean moves a rating, so Hot gains no point and every grade total holds. In the open world Hot pays −1 Handling (recoil recovery), which is a load-card step, not a Gate 6 rating. The read is the dial with its tells. **Critic B's Fix** ("once per recipe, not a rhythm prompt each batch") and **critic C's Fix** ("once per saved recipe"): A6 |
| SB-072 Crew Locker, critics B and C's Fixes | Cap total wear when Hot stacks on 1.5× issued wear | Carried | A5: total capped at ×1.5, misfire wear included (ED-491) |
| SB-073 The Quarry Lodge, critics B and C's Fixes | "peg nets and loads to the boss's tier"; "silver shot stays Lodge-only for handloaders too" | Carried | A9; F3 (KN2 for silver; heads at the 2% point); the bench never makes silver |
| SB-006 Prototype Row | Duplex and triplex rounds (ED-401: Gate 26's) | Carried | AMO.RFL.0051, 0052 |
| SB-067 Issue on Contract | Faction-only cells; keyed pieces' cells billed by the quartermaster | Carried | AMO.FAC rows and SPL.0003: keyed pieces take none (ED-406) |
| SB-014 The Brood | The Toads re-cut, venom kept | Carried | AMO.SPL.0002, from a Brood kill (Gate 49); `legal=No` (A12) |
| SB-001 The Armoury Codex | "+5% reload or recovery" per family | Linked | A1: loads add no Codex bonus |
| SB-063 The Street Card, SB-064 Band Edges, SB-075, SB-002 (declined) | A five-key card; unpriced Edges; others | Considered, not adopted | The load card is A1's working keys on the weapon's card. Soft's "Quiet Edge" is SB-071's own term for a priced, paid step, not SB-064's unpriced Edge. No house-bound loads |
| SB-074 Last Thirty (split) | Tells before failure | Not used | No load uses its tells; the misfire is A6's own |
| MI-052 The Back Nine (adopted; critics A to C Yes; critic C's Fix keeps the Wolfman unnamed and the club clear of FG-37 to FG-39) | The only silver fit for buckshot is the members' own, melted at any Iron Cradle foundry, back before the moon sets | Carried with XC-10's working reading | A9; SPL.0001's Craft route; Gate 48 writes the run; nothing names the Wolfman |
| MI-050, MI-053 (adopted) | The nitrogen charge comes only from the tank farm through the tanker haul | Carried | EXP.0061 (ED-375 stands) |
| MI-181 (duelling loads; Gate 2 D field 15: "The ammunition is Gate 26's black-powder loads") | Duelling loads | Carried | AMO.HGN.0061 |
| XG-087 Trunk inventory (Gates 7 and 26) | Where things are carried | Carried | A2; every row's `carry` |
| XG-137 No domestic chores | C0 l | Carried | Field 25 |
| GP-08 Handloading that earns its place | A payoff, never a required chore | Carried | A5, F2, field 25 |
| GP-10 Boss keys | Keys per boss kind, sold against a Sign | Carried (Gate 26's part) | A9 |
| XG-042, XG-063, XG-092, XG-093, Gate 21's XG rows | Doors and eras | Carried | D; every row |
| Gates 14 to 22 (what they sent here) | Calibre tokens; Gate 16 ED-335, ED-343; Gate 17 ED-353, ED-354; Gate 18 C, E5, ED-361, ED-362, ED-375, XQ-82; Gate 19 E6, ED-389; Gate 20 E6, ED-401; Gate 21 E6, ED-406; Gate 22 ED-418 and its five legend tokens; Gate 24's ammo slot | Carried | A11; B; ED-488, ED-489 |
| Map ideas through Gate 1 E | MI ideas landing in Gate 26 | Carried | MI-052, MI-053 and MI-181 as above. No other MI idea names this gate |

## I. GDD lines that touch this gate, and how each is read

| GDD line | Reading |
| --- | --- |
| Section 6, the Poacher's stock: "elephant rifles, explosive harpoons, silver buckshot, sonar buoys, and live-capture shock nets" | Explosive harpoon heads (EXP.0053, 0054) and silver (SPL.0001) are rows. Under ED-370 and ED-374 keys sell at the Quarry Lodge against a Sign, and the Poacher's back room is one of the Lodge's doors. `doc04_row` 100 on these three (the safari, as Gate 17's KY rows) |
| Section 6: the Wolfman "(requires melted Boomer silverware buckshot)" (p11) | SPL.0001; MI-052's run; XC-10 |
| Section 6: the Toads yield "venom melee coating" (as the Brood, SB-014); Appendix C: crafted gear "stays as written" | The melee coating is named for Gate 28 and Gate 49 (Gate 10 B4's BOS `crafted_gear`) (B). SB-007's gel-poison for rounds is SPL.0002, crafted, Not cash, contraband at a frisk |
| Section 8: "Every rack of Homing Hellfires, Ricochet Bombs, Remote C4, .50-caliber depleted uranium belts ... must be bought upfront with physical cash from your safe ... or brawl over crane-dropped ammo crates" | The dense-core fill AMO.HVY.0072 (`doc04_row` 121) and the two plain fills under ED-361. The crates are Gate 66's. "Depleted uranium" is not used as a row name: the row is named by kind ("dense-core") |
| Appendix (activities): the Death Race's "ammo/heat rationing" | ED-361's upfront fills; F3 |
| C.14 / Appendix C: "each boss needs the right kit (silver buckshot for the Wolfman, liquid nitrogen for the Blob ...), bought at the Poacher's Butcher Shop (C.10) or won from smaller hunts" | Keys bought at the Lodge (ED-370's doors include the Poacher's back room). "Won from smaller hunts" = Signs, leads or cash, never a key (ED-370). Liquid nitrogen is hauled (ED-375) |
| Section 8 (Citizen Strike): the 1776 Flintlock Musket's "18-sec manual denture reload" and the skillet that "ricochets 5.56 rounds" | Gate 71's issued kit: no row here (B) |
| The opening chase: C-Note fires back "with limited ammo" | A story scene: the story's ammunition, Era 1, no row |
| C.6 money sinks; C.8 gear-gated | F1; field 15 |
| Section 11, step 7 (the arsenal prep; DOC-04 row 136) | Its weapons fire EXP and HVY rows here; no load is named, so no `doc04_row` 136 |

---

## J. Decisions

| ID | Decision | Reason | Revisit |
| --- | --- | --- | --- |
| ED-475 | **Families, serials, filing and the sample.** AMO has ten families: BOW, HGN, RFL, HVY, EXP, LSL, PRO, FAC (one per WPN family that fires a load), SPL, CMP. There is no MEL or LEG family (ED-418). Serials run in blocks of ten per sub-family. Filing is by Gate 10 A2's order (D). Merges and readings: Gate 17's full-power rifle tokens are AMO.RFL (full-power) under ED-353 (XC-19); Gate 16's pistol-calibre guns fire AMO.HGN (service) (ED-343); duplex and triplex are AMO.RFL; the dense-core fill is AMO.HVY; SPL holds what a passed gate names SPL or what fits several families. Gate 10 D's sample AMO.HGN.0001 is kept at $50 and renamed by class ("Heavy handgun round, lead round-nose, box of 50") | Gate 10 A1, A2; ED-353; ED-343; ED-401; ED-213 | Gate 10 (codes); Gate 28 |
| ED-476 | **The ammunition ladder.** A0 Not cash; A1 $1 to $99; A2 $100 to $499; A3 $500 to $1,999; A4 $2,000 to $4,999; A5 $5,000 to $24,999; A6 $25,001 to $100,000 (a box or load). F089 per round $1 to $500; F088 for prototype and exotic loads; F080 for sealed missiles and rig fills (ED-361). Working figures that collided with a priced row moved by the smallest step (F1) | ED-212; ED-360, ED-372; Gate 4 F080, F088, F089 | Gate 92 |
| ED-477 | **The load card.** A1's working keys. A load never changes a fixed fact (as ED-460). No rating points, no Codex page; in a Gate 6 competition its effects follow ED-491 (Gate 6 C.6; version 1 cited a non-existent "C.14" section). One load at a time; a swap is a full reload. Rounds are consumables (Gate 6 E). Drops give loaded rounds only | ED-316, ED-336, ED-368, ED-460; Gate 6 C.6, D.7, E; SB-001; ED-359, ED-385 | Gate 27 |
| ED-478 | **Ready load and carrying.** A weapon's ready load (its load plus three reloads; a quiver or pouch; one fitted belt; a launcher's loaded round) rides with the weapon in its D1 place at no cost. Spares use D1's places with their costs: pockets one box; backpack 5 kg; a duffel −10% sprint; the trunk (D2); the base's magazine room. Reloading from spares adds 2 s (backpack) or 3 s (duffel) | SB-007 (300 rounds, 9 kg, slows you); Gate 7 D1 ("refine weapon slots inside these limits"), D2; XG-087 | Gate 7 (XC-20); Gate 89 |
| ED-479 | **The Reloading Room.** Bench AMO.CMP.0001 at any base, one per base; kits 0002 to 0006. Recipes: one load row plus at most one Lean, 12 per bench, saved with one dial read. Batches: 100 rounds (24 arrows, one belt), 1 in-game hour, unattended. Components billed, never stocked. Makes only rows with a kit in `components`: never contraband, ordnance, keys, silver, prototype, faction or plasma loads. Era 2 | SB-007; SB-071; SB-073 critic C; XG-137; GP-08 | Gate 89 (bench place) |
| ED-480 | **Superseded by ED-490 (version 2).** **Leans and Consistency.** As A5 and A6, with SB-071's three Fixes. Hot +1 Stopping, −1 Handling, ×1.5 wear (capped at ×1.5 with SB-072's issued wear). Soft: Quiet Edge (alert radius −25%), −1 Reach. Long: +1 Reach, −1 Tempo. Thrift: 40% bill, −1 Stopping. Consistency A to D comes from one Push-dial read per saved recipe, with abstract tells; misfire chances never, 1 in 1,000, 1 in 200, 1 in 50. Store loads are A with no Lean. No Lean adds rating points; Hot's +1 is paid by its −1 in a competition | SB-071 and critics A, B, C; SB-072 critics B, C; Gate 6 G | Gate 27; Gate 28 |
| ED-481 | **The bill and F089's saving.** The base bill is the Stranger list price of the same quantity of the store load. Plain 70%, Hot 120%, Soft 100%, Long 110%, Thrift 40%. F089's "own components save 60%" is Thrift's saving; others save less or cost more (XC-18) | Gate 4 F089; SB-071 (Thrift 40%) | Gate 92; XC-18 |
| ED-482 | **Signature loads and forensics.** A recipe's label is its signature; crew copy it via the Locker. A Lean recipe used in three jobs in one C.13 heat area is linked: posters name it, and its rounds at a frisk add Heat there. Re-saving breaks the link. Store loads and plain recipes never link | SB-007; SB-071; C.13 | Gate 45; XQ-104 |
| ED-483 | **Key loads.** Silver buckshot (SPL.0001) is the Wolfman's key (ED-213): $8,340 a hunt in ED-387's KN2 (Tier II), sold at the Quarry Lodge only against a Wolfman Sign (ED-367, ED-374), one hunt's box per member per full moon. It is also made by MI-052's run, two hunts per run (XQ-105). It fires from any Gate 17 shotgun (ED-354); the bench never makes it. The heads (EXP.0053, 0054) stand at ED-362's $8,000 and $30,000, Lodge-only, one kind each (ED-374). The nitrogen charge (EXP.0061) is hauled, never sold (ED-375). No key load carries points | ED-213, ED-354, ED-362, ED-367, ED-370, ED-374, ED-375, ED-387; SB-073 critics B, C; MI-052; XC-10 | Gates 47, 48, 49 |
| ED-484 | **Special loads, rig fills, sealed missiles.** Venom gel (SPL.0002): crafted from a Brood kill, coats 50 rounds, slows an adult 30% for 4 s, no effect on bosses. Rig fills (HVY.0071 to 0073) follow ED-361 in full; the dense-core fill is the GDD's depleted-uranium belts by kind. Sealed missiles (EXP.0003, 0004) are read under F080. The plasma cell load (SPL.0003) is three cells for the Unkeyed piece | GDD Sections 6, 8; SB-014; ED-361; ED-335; ED-406 | Gates 49, 66, 92 |
| ED-485 | **Hand-offs adopted.** Gates 18 to 21's working figures are adopted (A11), moved only to avoid a shared price. Gate 19's per-round figures are boxed. Gate 20 and 21's loads fill their weapons three times, Web only; keyed faction pieces take none. Gate 22's legends fire ordinary rows, each named with its sub-family (ED-488, ED-489) | Gate 18 E5; Gate 19 E6 (ED-389); Gate 20 E6 (ED-401); Gate 21 E6 (ED-406); ED-418 | Gate 92 |
| ED-486 | **Stores, makers, doors, Era 1 and legality.** Makers are Gate 23 houses, for Gate 23 to confirm. Each weapon has a load at or before its own door. AP, incendiary and explosive rounds are contraband: Web only, to a base, `legal=No` (XQ-103). Era 1: ordinary bought ammunition is the story's; everything else is Era 2. New places for other gates: the base magazine room (Gate 89); MI-052's Iron Cradle foundries as a service, not a counter (Gate 23 to note) | Gate 23 D7, D10; Gate 5 T5; SB-007's Era line; XG-092 | Gate 23; Gate 89; XQ-103 |
| ED-488 | **Gate 22's legend tokens and the Kraken Harpoon's load.** ED-418's "its kind's ordinary AMO" is named per legend, with its sub-family, in E's `applies_to`: WPN.LEG.0011 (1880s single-action revolver) and 0012 (1900s two-barrel derringer) fire AMO.HGN (heavy), HGN.0001 to 0003, as Gate 15's six-gun 0002 and over-under derringer 0032 do; 0013 (1940s bolt rifle) fires AMO.RFL (full-power), RFL.0021 to 0023, 0025, 0026, 0051 and 0052, as Gate 16's bolt rifles do; 0022, the Kraken Harpoon (a shoulder line-fired harpoon gun), fires a new ordinary row, **AMO.EXP.0055 Shoulder harpoon and reel line, $148** (A2; the next free serial in the spear and harpoon block; a price held by no priced row of Gates 13 to 24 or E), at Stranger, Liberty Hollow's counter and the web, `era_1` Nothing; 0032 is ED-489. A legend's own card keys always stand. Still no AMO.LEG family and no legendary load | Gate 22 ED-418 and rows 0011 to 0032 (the tokens name no sub-family); Gate 15 0002, 0032; Gate 16 BL; Gate 18 C (0051 spearguns, 0052 the boat-only deck cannon, 0053 and 0054 Lodge-only keys); a1 R-1 | Gate 22; Gate 28 |
| ED-489 | **The Vespers Mortar's token.** Gate 22's 0032 carries "AMO.EXP", but it is a 1700s muzzle-loaded hand mortar, and the hand-mortar kind's ordinary shell is AMO.BOW.0061, AMO.BOW (shell), fired by Gate 14's WPN.BOW.0073. Under ED-418's "its kind's ordinary AMO" and Gate 10 A2's first family that fits, the token is read as **AMO.BOW (shell)**: BOW.0061 names WPN.LEG.0032. No AMO.EXP row is written for it. The legend's card keys (blast_m 4, true_m 3) stand; the shell adds its fuse only. No passed text changes (XC-21, as XC-19) | ED-418; Gate 14 0073 and its calibre map; Gate 10 A2; XC-19's model; a1 R-1 | Gate 22; Gate 28 |
| ED-490 | **Leans and Consistency (supersedes ED-480).** As ED-480: Hot, Soft, Long and Thrift with their open-world gains, costs and bills (70%, 120%, 100%, 110%, 40%); Consistency A to D from one Push-dial read per saved recipe, with abstract tells; misfires never, 1 in 1,000, 1 in 200, 1 in 50; store loads A with no Lean; Hot's wear capped with SB-072's at ×1.5. **Changed:** in any Gate 6 competition a Lean moves no rating and no card number. A recipe fires as, and counts as, the plain store load it copies, so every grade keeps its Gate 6 G total. Outside Gate 6 competitions the Leans keep their open-world trades as load-card steps ("Stopping", "Reach", "Handling" and "Tempo" are SB-071's labels, not Gate 6 ratings). SB-071 critic A's Fix is met by its stated aim (no point gained, the grade total passes); its "−1 Handling" stays as Hot's open-world cost (XC-22). A13's safari stand-in follows this rule | SB-071 and critics A, B, C; SB-072 critics B, C; Gate 6 D.7 and G (an item's points, Spread); a1 R-2 | Gates 27, 28, 47 |
| ED-491 | **Loads in Gate 6 competitions, misfire wear, the safari hunt load.** (1) Under Gate 6 C.6, in any game Gate 6 grades, every load fires as its sub-family's plain load: card effects and Leans are off, so no load is an uncounted trick. Keys keep their one job (D.7). Gate 47 (the safari's graded rifles) and Gate 66 (the dense-core fill's `pen +2`) may each make one named load effect a C.6 trick in their own game, at its stated worth. (2) A D recipe's misfire costs the weapon one more use's wear. A weapon's wear in one fight (Hot, SB-072's issued wear, misfires) is capped at ×1.5 its row's wear per use, Gate 6 G's +50% edge. (3) The safari hunt load at 2% of the same grade's rifle price per hunt is this gate's own reading, logged for Gate 47 (Gate 6 G's line names only bait, tranquillisers and nets) | Gate 6 C.6, D.7, E, G; SB-072 critics B, C; a1 M-7, M-12, M-15 | Gates 27, 47, 66 |
| ED-492 | **Names, version 2.** AMO.PRO.0001's art brief uses Gate 20's category word, rocket-bullet, with swept fold-flat fins and one flared exhaust bell, varied away from the real round's look; no row names a real product. The bench seller is renamed **Orrin Tullock**, an invented name, screened under Gate 3 C3: steps 1 and 5, a web search of the full name, found no real person or product; the surname is shared with a real economist, a common-surname near-hit, recorded; step 6 found no "Orrin" or "Tullock" in the program, map or story sources. It goes to Gate 3's screen with the other working names | Gate 3 A1, A5, C3 (L60, L128); Gate 10 B's art_brief rule; Gate 20 L64 and K4; a1 R-3, M-13 | Gate 3 |
| ED-493 | **Catalogue rules, version 2.** (1) Gate 26 claims serials 0001 to 0999 in each of its ten AMO families on Gate 10's Codes sheet (A1); Gate 47 writes its hunting loads from 1000. (2) The CM rows read F089 per round of the first batch they make ($6.20 to $202.08), since Gate 4 has no bench row; Gate 92 may add one. (3) The bench and kits never wear: `repair` NONE; a bench or kit lost in a raid is bought again. (4) Venom (SPL.0002, and anything coated with it) is `legal=No`: confiscated and fined at a frisk. (5) Gate 18's XQ-82 is read: Uncle Slag's contract restocks on-foot AMO.EXP and OR rows free at the arms counter; rig fills and key loads stay paid | Gate 10 A1, B4, C entry 47; Gate 4 F089; Gate 6 E; Gate 23 D7; Gate 18 XQ-82, ED-361; a1 M-5, M-8, M-10, M-11, M-14 | Gates 10, 23, 66, 92 |

## K. Questions

These are logged working assumptions (no blockers; the lead may veto later). Version 2 adds no question.

| ID | To | Question | Working assumption |
| --- | --- | --- | --- |
| XQ-103 | Rachel | Should armour-piercing, incendiary and explosive rounds be web-only contraband (illegal at a frisk, never sold at a counter), or sold at a counter's back room? | Web-only and illegal (ED-486), as XQ-100's working assumption for suppressors |
| XQ-104 | Rachel; Gate 45 | Should handloads with a Lean be linked by forensics after three jobs in one heat area, with posters naming the label and Heat at a frisk? | Yes (ED-482); Gate 45 sets the Heat |
| XQ-105 | Map thread; Gate 48 | MI-052: how many hunts' shells does one melt run make, and how often does the Lodge restock silver? | Two hunts a run; the Lodge holds one hunt's box per member per full moon; the clubhouse silver restocks once a moon (XC-10's reading) |

## L. Conflicts and asks to other gates

**Conflict-register entries appended** (`working/conflict_register.md`):
- **XC-18:** F089's "own components save 60%" against SB-071's Thrift-only 40% bill.
- **XC-19:** Gate 17's "AMO.HVY (full-power rifle)" tokens, filed here as AMO.RFL (full-power) under ED-353.
- **XC-20:** the ready load, read as part of the weapon in its Gate 7 D1 place.
- **XC-21** (version 2): Gate 22's Vespers Mortar token "AMO.EXP", read as AMO.BOW (shell), AMO.BOW.0061 (ED-489).
- **XC-22** (version 2): SB-071 critic A's "add −1 Handling" against Gate 6's ratings, which have no Handling; met by its aim in competitions (ED-490).

No row of Gates 13 to 24 is changed. XC-10 stays open; this gate takes its working reading.

**Asks** (for the lead author's logging step; none changes a passed gate's text):
- **Gate 10:** add AMO's ten family codes to A2's code list (BOW, HGN, RFL, HVY, EXP, LSL, PRO, FAC, SPL, CMP). Note that D's sample AMO.HGN.0001 is renamed by class at $50 (ED-475). Record on the Codes sheet Gate 26's claim of serials 0001 to 0999 in each AMO family (ED-493).
- **Gate 12:** mark C done for Gate 26's part of XG-087 (carry and trunk ammunition) and XG-137 (field 25). Mark G's GP-08 (handloading) and GP-10 (Gate 26's key loads) carried.
- **Gate 17:** read its full-power rifle tokens as AMO.RFL (XC-19). No text change is needed now; Gate 28 may rewrite the tokens.
- **Gate 23:** confirm the makers in E. Note MI-052's Iron Cradle foundries as a melt service. Note that Copperbend sells the bench.
- **Gate 3:** screen "the Push dial", the Leans' names, "Orrin Tullock" (C3 steps 1, 5 and 6 done here, ED-492) and "the Reloading Room".
- **Gate 22:** its five legend tokens are resolved here (ED-488); 0032's "AMO.EXP" is read as AMO.BOW (shell) (XC-21). No text change is needed now.
- **Gate 6, Gate 47, Gate 66:** loads in Gate 6 competitions fire as plain loads (ED-491); Gates 47 and 66 may name one load effect a C.6 trick. Gate 47: the hunt load's 2% reading (ED-491) and its AMO block from 1000 (ED-493).
- **Rechecks (O-3):** E's makers and A12's frisk rule against Gate 23 version 3; A5's Balance step and G0 parts against Gate 24 when its revision passes.
- **Gate 28:** the unowned types in B (the venom melee coating, with Gate 49, a breaching shell, shot-shell handgun rounds, blanks, a launcher buckshot round, tracer colours).
- **Gate 45:** the forensics link and Quiet Edge's −25% (XQ-104).
- **Gates 47, 48, 49:** the Lodge's silver stock rule; MI-052's run yield and the clubhouse restock (XQ-105); the Brood's venom yield.
- **Gate 66:** the rig fills' rack (RIG.AMR), and gun fills in an event's cost (F3).
- **Gate 89:** the base's magazine room and bench place.
- **Gate 92:** markups (PENDING:G92), F089's saving (XC-18), a full rig load's cost (F3), the cargo values of shipments, and a Gate 4 row for the bench and kits if wanted (ED-493).

## M. Links

Gates 3 (names), 4 (F080, F088, F089, I1, I14, J8), 5 (T5, G, bases), 6 (C.6, D.2, D.7, E, G), 7 (D1, D2), 8 (XG-042, XG-063, XG-087, XG-092, XG-093), 9 (trades, Locker), 10 (schema), 11 (rumours), 12 (C, G), 13 to 22 (the weapons), 23 (houses, counters, frisks), 24 (ammo slot, noise radii), 25 (tracer colours), 27 (combat model), 28 (balance sheet), 45 (heat, forensics), 47 to 49 (Lodge, runs, bosses), 66 (racks), 71 (Citizen Strike), 89 (base), 92 (markups, audit), 93 (map requests).

---

## Record (author's self-check)

### Criterion (1): K1, every row has every field

134 rows (version 2 adds AMO.EXP.0055). Every Gate 10 field is resolved for every row through D's field map and E's table. A script expanded each row to 51 fields (28 B2, 17 B3, and AMO's 6 ext keys `calibre_class`, `load_type`, `special_effect`, `box_size`, `components`, `weight`). Every field was present and non-empty, and no cell holds both a value and a token. The only `PENDING` tokens are `web_markup` PENDING:G92 and `more=PENDING:G27`.
- Codes: `game` NONE everywhere (no load feeds a Kit Rating; Gate 10 A3's SAF is for slot gear); `repair` Replace for consumables and NONE for the CM rows, which never wear (Gate 10's list; ED-493); `resale` Never sold, or for CM rows Store-new 70% and the Fence ladder.
- `carry` and `delivery` use Gate 7 D1's places with their on-foot costs (A2).

### Criterion (2): K2, coverage

B lists every AMO family Gate 10 A2 names and every load a passed gate sent here, with rows. It also covers SB-007's thirty types, each with a row or a reason. Every family named in B, C and D has rows in E, and every row's family is in those tables (script: 10 of 10). Notable types no gate owns are named for Gate 28 (B). Version 2's coverage script read all 491 WPN rows of Gates 13 to 22: every row with an AMO token is in some row's `applies_to`, Gate 22's five legends included (ED-488, ED-489), and every ID in an `applies_to` exists.

### Criterion (3): K3, ranges and a choice at each band

F, checked by script over E:
- every price in its band;
- every F089 row inside $1 to $500 a round;
- no price shared with Gates 13 to 24 or within E;
- no row dominated within its calibre class and `applies_to`.

F2 gives each shared slot's win and give-up, F4 each band's choice, and F4 every superlative. Durability, tier and points are trivially met (consumables, NONE, G0).

### Criterion (4): K4, names

Every load is named by kind and era (service handgun round, full-power rifle round, rock-salt shells, dense-core rig fill). No real maker, brand, calibre designation or box livery is used: "30 mm" (EXP.0072) and "four-bore" (HVY.0052) are generic bore sizes, not cartridge designations. "Depleted uranium" stays in the GDD's line and is not a row name. Five art briefs that drew one real product's look were varied (D); version 2 rewrote AMO.PRO.0001's brief with Gate 20's category word, rocket-bullet, and no row names a real product (a search of E for the real rocket-pistol round's name finds nothing; ED-492). Version 1's bench seller shared a real person's full name; version 2 renames him Orrin Tullock, an invented name screened under Gate 3 C3 (ED-492). He, the Push dial and the Leans are working names, to Gate 3's screen. House names are Gate 23's.

### Criterion (5): S1, the Gate 2 template in full

G fills fields 1 to 29. Field 20 says "none" with its reason.

### Criterion (6): S2, precise enough to build and tune

Every rule in A has its number:
- carry places and reload penalties;
- bench price, batch size and time;
- the Lean steps and bills;
- the Consistency grades and misfire chances;
- the forensics count;
- the key-load prices and stock rules;
- the rig-fill shares.

Field 26 names eight numbers to tune.

### Criterion (7): S3, owned XG rows covered

XG-087 (Gate 26's part: carry and the trunk, A2), XG-137 (field 25), GP-08 (A4 to A6, field 25) and GP-10 (A9) are covered. Each is to be marked for Gate 26 in Gate 12 C and G at review (L).

### Criterion (8): S4, the paper walkthrough

Field 28 (a new player's first fifteen minutes) and field 29 (an expert's session, with the dial read and ready-load planning from field 10 and the Hot-over-Long choice from field 12).

### The Phase 2 rule

C gives each family's handling model, skill rewarded, economy place and era, with the depth paragraph.

### C0

| Item | Result |
| --- | --- |
| a | Depth paragraph in C; template fields 8 to 15; numbers, not adjectives |
| b | No contradiction with a passed gate, Rachel's rulings or an adopted MI idea without a register entry: XC-18 to XC-22 logged (XC-21 Gate 22's Vespers Mortar token; XC-22 SB-071 critic A's Handling); XC-10's working reading taken; no row of Gates 13 to 24 changes |
| c | XG rows on every row (D); Era 1 only ordinary bought ammunition; `doc04_row` only on the GDD's named items (100 on silver and the heads; 121 on the depleted-uranium fill); nothing above the 19.1 line |
| d | F080, F088, F089, I1, J8 used as written; F089's saving read with XC-18; the CM rows read per round of a first batch (ED-493); ladder stated (ED-476); one price per item; no collision (F5, rerun for version 2); in Gate 6 competitions no load or Lean moves a rating (ED-490, ED-491) |
| e | K4 |
| f | R-8: field 24. No minor shown or harmed; no Troop 66 load or arm offered; no real-world construction, modification or acquisition detail, only stat cards, a dial, holds, times and bills |
| g | H: SB-007 (no Fix lines), SB-071 (all three Fixes; critic A's met by its aim, ED-490, XC-22), SB-072 and SB-073's Fixes, MI-052 (critic C's Fix kept), MI-053, MI-181; SB-063, SB-064, SB-075, SB-002 considered |
| h | XQ-103 to XQ-105 and XC-10's reading are marked as working assumptions, not decided |
| i | Gates 13 to 23 at their passed versions (Gate 18 v3; Gate 23 v3, ED-487); Gate 22's ED-418 applied to all five legend tokens (ED-488, ED-489); Gate 6 G kept in competitions (ED-490, ED-491); Gate 24 cited by section, in revision; DOC-04 rows from the 9 Dec export (pending, R-9) |
| j | Not a competition; no broadcast moments; the Death Race's is Gate 66's |
| k | Troop 66: no row, no load, no arm offered (Gate 10 E4) |
| l | Field 25 |

### Lessons from earlier gates, applied

| Lesson | Where |
| --- | --- |
| Boss keys per boss kind, sold only against that kind's Sign (ED-367, ED-374) | A9: silver against a Wolfman Sign; each head for one kind |
| MI ideas are canon until Rachel rules; clashes go to the register (ED-060) | MI-052 carried with XC-10; MI-053 through ED-375 |
| Inside a street sub-family a dearer row is never less durable (ED-369, ED-376) | F5 (no row wears) |
| R-10 placeholder mark at the top | Top of file |
| Gate 7 D1 carry and `delivery` values with on-foot costs | A2; D; XC-20 |
| Filing reason in Gate 10 A2's order | D (dense-core fill, rock salt, duplex, SPL, CMP, Gate 17's rifle rounds) |
| No band floor equals another's ceiling (ED-360, ED-372) | F1 |
| Every "fastest", "only", "cheapest" claim true | F4 |
| Vary art briefs that draw one real product's look | D (four varied) |
| A reading of every GDD line that touches the gate; C.14 "won from smaller hunts" is Signs, leads or cash (ED-370) | I |
| No price shared with Gates 13 to 22 (here 13 to 24) | F5; script |
| No change to any row of Gates 13 to 24; a needed change is a decision and a register entry | L; XC-19 |
| Conditions and unlocks reachable with the row; cite passed lines; name unowned types for Gate 28 | Every door is a T5 rank, the web with a base, the Lodge by rumour, the Odd Shelf, a hunt or a haul; B names six types for Gate 28 |
| Gate 10 A3 game codes; `doc04_row` only on the GDD item's row | D (`game` NONE); I |
| Codex bonus "+5% reload or recovery" as SB-001 says | A1 |
| Damage classes only from ED-359 and ED-385; new stores named for Gate 23 | A1; F5 (12 classes used); no new counter; the foundries and magazine room named (ED-486) |
| Never widen or narrow a passed gate's rule without a decision and a register entry | ED-481 and XC-18; ED-478 and XC-20; ED-475 and XC-19; ED-489 and XC-21; ED-490 and XC-22 |
| `modes` as ED-341 | A1: no load touches `modes` |

### Scripts rerun for version 2

The row, price and coverage scripts were rerun over version 2's E (kept outside the repository):
- **Rows:** 134 rows, 21 columns each, no empty cell, no duplicate ID. Families: BOW 16, HGN 16, RFL 15, HVY 23, EXP 28, LSL 8, PRO 13, FAC 6, SPL 3, CMP 6. Classes: ST 42, BP 17, CX 6, OR 25, LL 8, PX 15, FX 7, KL 3, HL 2, RG 3, CM 6.
- **Prices:** every price inside its band (A0 2, A1 53, A2 38, A3 7, A4 4, A5 20, A6 4, key 3, rig 3); no two E rows share a price; no E price is held by any of the 508 distinct figures in the ID rows of Gates 13 to 24, except the two key heads at $8,000 and $30,000, which are Gate 18's own figures for these same rows (F5). The new row's $148 is free.
- **Coverage:** all 491 WPN rows of Gates 13 to 22 read; every row with an AMO token is named in some E row's `applies_to`, including the five legends (0011, 0012 in HGN.0001 to 0003; 0013 in RFL.0021 to 0023, 0025, 0026, 0051, 0052; 0022 in EXP.0055; 0032 in BOW.0061); every ID in an `applies_to` exists.
- **Names:** no row contains the real rocket-pistol round's name or any part of it.

## Version 2 changes

| Finding | Fix | Where |
| --- | --- | --- |
| **R-1** Gate 22's legend tokens unresolved | Each of the five LEG rows is named with its sub-family in the `applies_to` of the ordinary rows it fires: 0011 and 0012 AMO.HGN (heavy); 0013 AMO.RFL (full-power); 0022 the new ordinary row AMO.EXP.0055, Shoulder harpoon and reel line, $148 (next free serial in the spear and harpoon block; unique price); 0032 read as AMO.BOW (shell), BOW.0061, with its card keys standing. B's Gate 22 line, the L206 claim and A11 corrected; counts updated to 134 rows | Owns; A11; B; E (HGN.0001 to 0003, RFL.0021 to 0026 and 0051, 0052, BOW.0061, EXP.0055); D; F1; ED-488, ED-489; XC-21 |
| **R-2** Leans break Gate 6 G | One rule: in any Gate 6 competition a Lean moves no rating and no card number, and a recipe counts as the plain store load, so every grade total holds. A13's stand-in follows it. ED-480 superseded by ED-490. SB-071 critic A's Fix met by its aim; "−1 Handling" kept as an open-world cost only. Outside competitions the Leans keep their trades | A5; A13; F2; H (SB-071); ED-490; XC-22 |
| **R-3** Real product name in an art brief | AMO.PRO.0001's brief now reads as rocket-bullet rounds with swept fold-flat fins and one flared exhaust bell; no row names the real product; K4 record updated | E; D (art briefs); K4; ED-492 |
| M-1 C and G figures differ | One pair everywhere: skill edge 3.0 s, kit gap 1.1 s | C; fields 10, 15 |
| M-2 Match load on a carbine | Field 15 counts only loads the pistol-calibre carbine WPN.RFL.0072 fires (AP and a Hot ball recipe): 1.1 s | Field 15 |
| M-3 Load sets no weapon has | Hour ten, hour fifty and fields 9, 10, 29 use WPN.RFL.0072 and its real loads (HGN.0011 to 0015); quiet handloads are Soft recipes of a kit row | C; fields 9, 10, 29 |
| M-4 Two boxes in pockets | Field 28: the second box goes in the backpack and costs 2 s to reach | Field 28 |
| M-5 CMP rows under F089 | The CM rows read F089 per round of the first batch they make ($6.20 to $202.08); Gate 92 may add a bench row | F1; E (CM `price_ref`); ED-493 |
| M-6 FX `xg_rows` pointed at NONE notes | XG IDs written in the field map's FX cell | D |
| M-7 "Gate 6 C.14" and load effects in competitions | Cites C.6; every load fires as its plain load in Gate 6 games; Gates 47 and 66 may name one load effect a C.6 trick | A1; A13; ED-477's citation; ED-491 |
| M-8 Venom legality | Venom tin and coated rounds are `legal=No`, contraband at a frisk | A10; A12; E (SPL.0002 notes); ED-493 |
| M-9 Venom melee coating | Gate 49 named next to Gate 28 | A10; B; I; L; SPL.0002 |
| M-10 XQ-82 unread | Read in one line: free on-foot AMO.EXP and OR restock for a contract holder; rig fills and keys stay paid | A11; field 14; ED-493 |
| M-11 Bench repair Replace | `repair` NONE (never wears); raid loss stated in A4 | A4; D; ED-493 |
| M-12 Misfire damage vs the wear band | Each misfire costs one more use's wear, inside the ×1.5 cap (Gate 6 G's +50% edge) | A5; A6; field 13; ED-491 |
| M-13 Real person's name | Renamed Orrin Tullock (invented) and screened under Gate 3 C3 | Field 1; field 17; L; K4; ED-492 |
| M-14 No serial block | 0001 to 0999 claimed in each AMO family on the Codes sheet; Gate 47 from 1000 | Owns; L (Gate 10); ED-493 |
| M-15 Safari ammunition price credited to Gate 6 G | Stated as this gate's own reading (2% per hunt), logged for Gate 47 | A13; ED-491 |
| O-1 | Dial-read edge against a B recipe noted; the bench's band (A4) stated in field 15 | Fields 10, 15 |
| O-2 | "30 mm" and "four-bore" recorded as generic bore sizes | K4 |
| O-3 | Rechecks against Gate 23 version 3 and Gate 24's revision listed | L |

## Gate 26 passed (attempt 2, 10 December 2026)

Attempt 2 (`reviews/gate-26/findings_a2.md`, fresh critic, Opus 5.5 max, 16:10Z to 16:39Z): **PASS**, 0 required, 11 minor and 6 optional (XF-688). a1's R-1, R-2 and R-3 are confirmed fixed (XF-680 to XF-682 closed). M-1, M-2 and M-5 go to the Gate 98 repair pass; the other minors to Gate 28's gap check (ED-501). XG-087 and XG-137 are marked in Gate 12 C.
