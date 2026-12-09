# Gate 29: The bionic body map (Version 3)

Roadmap entry: `../01_roadmap.md`, "### 29." *(spec)*. **Needs:** Gates 6, 7, 12 (all passed). **Acceptance:** S1 to S4, and C0 (a) to (l). Written 9 December 2026 on branch `era2-program`; version 2 answers critic report a1 ("Fixes in version 2"; version 1 in `working/`). Paths are repo paths (`PATHS_IN_THIS_REPO.md`).

**What this gate owns.** The body as a game board: twelve slots, three trunk lines, and SB-009's four limits (**Load, Heat, Rejection, Upkeep**) with the dial and Strain; the in-game names of GDD Section 7's parts and of "Ripperdoc"; EMP and Brain-Link rules; XD-11's chip as a body-map entry for followers. All of it is game rules. **Not owned:** part rows and makers (Gate 30); installs, rolls, servicing prices, harvest and the fence (Gate 31); Juice, Habit and the belt (Gate 32); stacking caps (Gate 34); weapon numbers (Gate 27). DOC-04 19.4 rows are from the 9 Dec export (pending, R-9).

---

## A. The spec (Gate 2 template, fields 1 to 29)

### B1. Identity

**1. Name and ID.** "The body map". Spec ID **SPC.029.0001** (Gate 10 A7). Chrome's item family codes, one per slot, are set here (Gate 10 A2: "Gate 29 sets the slot codes"; ED-236): SKL, EYE, VOX, JAW, SPN, THX, DRM, LFA, RTA, HND, LGS, FTS, and two non-slot entries, CEL (the spine cell) and BLC (the Brain-Link chip, followers only). Each was checked against Gate 10 A2 and A3 and every `XXX-n` prefix in the programs' files (no clash). SKL replaces version 1's SKU ("stock-keeping unit"; ED-273).

**2. One line.** You know what would be cool if your body was a wired build sheet, and every part you added made the rest run hotter, hungrier or shakier?

**3. Sources.**

| Source | What it gives | Status |
| --- | --- | --- |
| XG-050 (Ripperdoc chrome; Smelter mech fights) | The body map and the named parts; the mech fights are Gate 67's | Carried (Gate 29's part) |
| XG-087 (Section 9's passes: cyberware) | "Cyberware trees" read as slot × tier × maker builds | Carried; reading put as XQ-50 |
| XG-102 (bionic body parts) | The whole model | Carried |
| XG-116 (XD-04 sculpting: ties to bionics) | A sculpt never touches slots or meters (field 22) | Carried (Gate 29's tie) |
| XG-004 with XD-11 (ED-133, ED-138, ED-139) | The chip as a body-map entry for followers | Carried (field 7.11) |
| GDD Section 7 p11; Appendix C.6, C.10 | "Hydraulic gorilla fists, subdermal plating, and pneumatic double-jump calves at underground clinics"; T1 $25k to T5 $5M a slot; Chrome & Co. | Carried; one name changed (XQ-48) |
| SB-009 The Meat Ledger | Twelve slots; Load, Heat, Rejection, Upkeep; EMP; Brain-Link | Carried, with all three critics' Fix ("chop-doc", pending XO-04) |
| SB-049 Trunk Lines | Three trunks, spread, bypass, the chip | Carried. A's Fix: the chip takes no reboot Heat or EMP time, draws Upper Load. C's: the trunk stall replaces the per-part stall. B: none |
| SB-050 Swap Collars | Collared limb slots | Carried. A's Fix: shelved parts billed as cold storage, no meds. B's and C's: a first fit into a collar takes an SB-010 route and roll |
| SB-052 The Dial | Eco, Stock, high setting; Strain | Carried. A's Fix: high setting ×1.5 Load; "gorilla arm" renamed. B's: renamed **Push** (clear of SB-054's Hot); always-on eyes and ears get a use. C's: a step-up past capacity is refused |
| SB-057 The Habit Meter | The **Governor** (Heart and lungs) | Carried (7.2, 7.9). All three Fixes rename "Easy Off" (B also "Juice Club"): passed to Gate 32 |
| SB-059 Stack Sheet and Redline | The meters Redline reads | Carried (7.12). A's Fix: no ribs-or-Burns pick. A, B and C: dials locked at Stock, not tricks; B and C: once per fight |
| SB-061 Meat Premium | Natural slots as a build | **Declined; considered and not taken** (ED-249): its Clean scan lets dirty money past Hōsei's rule (SB-010) and hidden parts into chrome-banning circuits (ED-118). Its remnant is XQ-52 |
| SB-010, 011, 053, 054, 055, 058, 060, 062 | Makers, harvest, Service, Hot parts, Juice, belt, Trust, serials | Linked: Gates 30 to 34; here only the meter or slot each reads |
| MI-137 The Ex-Voto Wall | Chrome votives; the "Unblessed" Rejection penalty | Carried as rules (7.13), a proposal to the map thread (XQ-49). No Fix lines |
| XO-04 ("Ripperdoc") | "chop-doc" for the back-alley installer, "licensed clinic" for the legal kind | Used as Gate 3 D proposes; **logged by ED-040, open to Rachel's veto** (C0 h) |

**4. Era.** DOC-04 19.4 **row 108** (Ripperdoc chrome and Smelter mech fights): Era 2, Parked; **row 123** (Brain-Link OS): Era 2. Rows this gate uses but does not own: **131 and 132** (Juice's Surge and Crash; above the line, Gate 32), **97** (the harpoons; above the line is Era 2) and **143** (DOC-04 19.2 gives the Dark Stalker the EMP mine in Era 1, where it meets no chrome). None puts this gate into Era 1. Gate 8 C: XG-050 and XG-102 are Nothing in Era 1 and **Found** in Era 2 (Chrome & Co. is not on B3's Day 1 list). It opens from Era 2's Day 1 by finding a doc (field 19); the follower chip needs a Medium base (Gate 7 C5).

**5. Feel reference.** None named by Rachel for chrome. The feel is genre convention (body upgrades as a build puzzle). Echoed: the build sheet and limits. Not echoed: any franchise's implant names, maker names, "humanity" meter or "overclock" term (field 24).

### B2. Play

**6. The core verb and controls.** *Run your chrome*: **use** a part, **dial** it, **glance** at it. Three inputs. Placeholders (pad):
- **Use.** Each active part rides an existing input: ram fists on melee, pneumatic calves on a second jump press in the air, eyes on aim (d-pad up cycles an eye's modes), grapple on melee-hold. No new buttons for the core.
- **Dial.** Hold LB: a radial of the body's active parts opens without pausing. Flick toward a part, then tap A to **step up** (Eco → Stock → Push) or B to **step down** (Push → Stock → Eco). There is no wrap. Each step takes 0.3 s. A refused step-up gives a dead click (7.3); a step-down is never refused (ED-267).
- **Glance.** Tap d-pad down: he turns his left wrist up. A light strip under the skin (free with the first install) shows three trunk bars, a Load bar and a Rejection tick row for 2 s. There is no other readout (P13).
- **Bypass** (needs a T3+ Spine part): hold both bumpers 0.5 s, flick from the hot trunk to the target trunk.
- **Redline** (7.12): while it is offered, the wrist strip pulses red; click both sticks to fire it.
- **At a doc** (Gate 31 runs the visit): the doc's wall carries a hand-chalked body chart; the player points at a slot, picks a part from the tray, pays.

**7. Rules.**

**7.1 Slots.** Twelve slots, one part each, each part at tier T1 to T5 (= Gate 6 grade G1 to G5). An empty slot is natural flesh and gives nothing (ED-249).

| Code | Slot | Trunk | Code | Slot | Trunk |
| --- | --- | --- | --- | --- | --- |
| SKL | Skull | Upper | DRM | Skin | Core |
| EYE | Eyes (one pair) | Upper | HND | Hands (one pair) | Core |
| VOX | Ears and voice | Upper | LFA | Left arm | Limb |
| JAW | Jaw | Upper | RTA | Right arm | Limb |
| SPN | Spine | Core | LGS | Legs (one pair) | Limb |
| THX | Heart and lungs | Core | FTS | Feet (one pair) | Limb |

Two **fixed entries** sit outside the twelve: the **spine cell** (CEL, every chromed body) and the **Brain-Link chip** (BLC, followers only, 7.11). Neither can be removed by harvest.

**7.2 Parts: class and numbers** (`combat_stats` keys for Gate 30's rows, Gate 10 B3). Every part is one of three classes:
- **Passive (P):** always on. Draws Load, makes no Heat, keeps working through an EMP.
- **Burst (B):** fires on its input. Heat per use at Stock = **4 + 2 × tier** (T1 6, T5 14).
- **Sustained (S):** runs while held or toggled. Heat per second at Stock = **0.5 × tier**.

**Rejection per part:** T1 to T3 add 1; T4 and T5 add 2. Gate 30's makers move **one number per part** by ±1 (never below 0): Load (the draw, before spread and dial), Heat (per use for a burst part; ±0.25 a second for a sustained one) or Rejection (ED-269). In Gate 10's rows `class` and `trunk` are `combat_stats` keys, and the maker's ±1 goes in CHR's `quirk` (`load+1`, `heat-1`, `rej+1`).

| Slot | Part (in-game kind name) | Class | Key: T1 / T2 / T3 / T4 / T5 at Stock |
| --- | --- | --- | --- |
| SKL | Reflex booster | B (on sprint start) | `slowmo`: world at 0.8 / 0.75 / 0.7 / 0.65 / 0.6 speed for 2 / 2.5 / 3 / 3.5 / 4 s. Trick in competition (Gate 6 C.6): once per match |
| SKL | Skull plate | P | `head_dr`: head damage −10 / 20 / 30 / 40 / 50% |
| SKL | Memory jack | P | `bot_ctrl`: bot and mech control lag −5 / 10 / 15 / 20 / 25% (C.5; Gate 67 converts) |
| EYE | Zoom eyes | S (while aiming) | `zoom`: ×2 / 3 / 4 / 6 / 8 |
| EYE | Thermal eyes | S | `thermal_m`: 15 / 25 / 40 / 60 / 80 m; Push sees through one thin wall |
| EYE | Night eyes | S | `night`: dark treated as dusk out to 20 / 30 / 45 / 60 / 80 m |
| EYE | Read eyes (threat-tag) | S | `read`: after a 1 s look, a person's weapon state and hostility tint him while he stays in direct sight; holds 1 / 2 / 3 / 4 / 5 people. Never through walls; never on a hidden subject (Gate 11 A7) |
| EYE | Drop eyes (replaces SB-009's "ballistic trajectory overlay") | P | `drop_comp`: bullet drop as if range were −10 / 20 / 30 / 40 / 50% (P13 bars a drawn arc; ED-243) |
| VOX | Sound amplifier | S | `hear`: footsteps and speech at 10 / 15 / 20 / 25 / 30 m; through one wall from T3; Push adds one wall |
| VOX | Voice changer | P | `voice`: copies a voice heard for 30 s; holds 1 / 2 / 3 / 4 / 5 voices (SB-015; Gate 39) |
| VOX | Throat speaker | B | `shout`: stagger cone 2 / 3 / 4 / 5 / 6 m |
| JAW | Steel jaw | P | `ko_resist`: melee knockdown chance −20 / 30 / 40 / 50 / 60%. Trick in competition: survives the first knockout of a match (Gate 6 C.6 L159's bounded form; v3, a2 R-1) |
| SPN | Stabiliser | P | `recoil`: recoil sway −10 / 20 / 30 / 40 / 50%. Trick in competition |
| SPN | Shock absorber | P | `fall`: safe fall 6 / 8 / 10 / 13 / 16 m |
| SPN | Reinforced spine | P | `carry`: +10 / 20 / 30 / 40 / 50% carry; +1 belt pocket (SB-058, Gate 32) |
| THX | Kickstart coil (replaces SB-009's "second heart") | B (on a down) | `revive`: once per in-game day, rise after 3 s at 20 / 25 / 30 / 35 / 40 health. Trick in competition: one revive |
| THX | Tank lungs | P | `breath`: 60 / 120 / 180 / 240 / 300 s under water |
| THX | Adrenal pump | P | Holds one Juice dose; +1 belt pocket, Juice only (Gate 32). Its dose fires on the pump's setting (Down, Low or Manual; Gate 32 C5), **never as a revive** (SB-055 A's Fix) |
| THX | Governor (SB-057; T2 to T5 only) | P | `habit_cap`: Habit never above 2 (Gate 32). **Fitted at Habit 3+**, it drops Habit to 2 at once, each skipped step paid as an in-game day of the Shakes (+20% sway); `shakes_cut`: that sway −0 / 25 / 50 / 75% at T2 / T3 / T4 / T5. Removed, Habit may rise again (ED-268; XQ-58) |
| DRM | Subdermal plating (GDD s7) | P | `body_dr`: body damage −6 / 12 / 18 / 24 / 30% (any health bonus is Gate 31's, Gate 7 B2) |
| DRM | Heat mesh | P | `cool`: +1 / 2 / 3 / 4 / 5 Heat per second shed on every trunk |
| DRM | Chameleon skin (Sector 51 only, T4 and T5) | S | `camo`: seen at −50 / −60% of normal range while still or walking |
| LFA, RTA | **Ram fists** (GDD s7 "hydraulic gorilla fists"; XQ-48) | B | `punch`: melee damage ×1.5 / 2 / 2.5 / 3 / 3.5; a wooden door in 4 / 3 / 3 / 2 / 2 hits; a vault door in 10 / 8 / 6 / 4 / 4 hits, halved at Push (SB-052's "two hits, not four") |
| LFA, RTA | Blade arm | B | `blade`: a forearm blade; damage per Gate 27 at the tier's share |
| LFA, RTA | Gun arm | B | A pistol in the forearm; Gate 27's handgun numbers at the tier's share; cannot be disarmed |
| LFA, RTA | Grapple arm | B | `grapple`: 10 / 15 / 20 / 25 / 30 m line |
| LFA, RTA | Tool arm | P | `tool`: lockpick, drill and torch time −10 / 20 / 30 / 40 / 50% (Gates 36, 37) |
| HND | Fast hands | P | `reload`: −10 / 20 / 30 / 40 / 50%; pickpocket window +0.1 s per tier (Gate 38) |
| HND | Steady hands | P | `sway`: aim sway −10 / 20 / 30 / 40 / 50%; safecracking per SB-016 (Gate 37) |
| HND | Magnetic palms | S | `grip`: climb bare metal at 1 / 1.25 / 1.5 / 1.75 / 2 m/s |
| LGS | **Pneumatic calves** (GDD s7) | B | `jump2`: second jump 1.5 / 2 / 2.5 / 3 / 3.5 m, ×1.5 at Push (a two-storey clear at T4 and T5). Trick in competition (the double jump) |
| LGS | Sprinter legs | P | `speed`: sprint +4 / 8 / 12 / 16 / 20% |
| LGS | Stomp legs | B | `stomp`: landing shockwave 2 / 3 / 4 / 5 / 6 m |
| FTS | Silent pads | P | `noise`: footsteps −20 / 40 / 60 / 80 / 100% |
| FTS | Climbing claws | P | `climb`: climb brick and wood at 0.5 / 0.75 / 1 / 1.25 / 1.5 m/s |
| FTS | Mag boots | S | `mag`: walk on steel walls and hulls; T1 and T2 floors only, T3+ walls |

Gate 30 writes the rows and may add kinds only inside these classes and formulas. A pair of ram fists is two parts: two prices, two Rejection.

**7.3 Load.** Every part draws power from the **spine cell**.
- **Cell capacity:** stock cell 8 (free, fitted with the first part); cell T1 / T2 / T3 / T4 / T5 = 12 / 16 / 20 / 26 / 32. A cell is priced on F001 to F005 and adds no Rejection.
- **A part's draw:** passive = its tier; burst or sustained = its tier + 1. **× trunk spread** (SB-049): a trunk carrying 1 or 2 parts draws ×0.8, 3 parts ×1.0, 4 parts ×1.2. **× dial**: Eco ×0.5, Stock ×1, Push ×1.5.
- **Load in use** = the sum of every part's draw. It must stay at or under capacity. A dial step-up that would pass capacity is **refused** (dead click; SB-052 C's Fix); a step-down always goes through. At install, the body must fit with every active part at Eco, or the doc refuses (Gate 31).
- Worked check: a full T5 body draws about 79 at Stock; the T5 cell holds 32. Nobody runs everything at full power (SB-009).

**7.4 Heat.** Three trunk pools, **100 each** (SB-049).
- Burst and sustained parts heat their own trunk only (7.2's formulas; Eco ×0.5, Push ×2).
- **Cooling:** a trunk with no part used in the last 2 s sheds **8 per second**; otherwise 2 per second. Heat mesh adds its `cool` to both rates.
- **Cues:** vents steam at 60, seams glow at 80, a hiss at 95.
- **Overheat at 100: every active part on that trunk stalls for 6 s** (this replaces SB-009's per-part stall; SB-049 C's Fix), the survivor takes **Burns** (Gate 7 B3), and the trunk drops to 50. Burns do not stack: a new one restarts its 3 days.
- **Bypass** (any Spine part at T3+): once per fight, move all of one trunk's Heat into another. If the target passes its pool, it overheats: the player's call.
- **A fight** begins at the first hostile shot or blow aimed at the survivor or by him, and ends when no hostile has seen him for 30 s.

**7.5 Rejection.** The body fights the metal.
- **Limit: 12.** Every part adds 7.2's Rejection; a swap collar adds 1 (7.8); an Unblessed part adds 2 (7.13).
- **The limit moves:** Habit −1 per step (Gate 32, SB-057); unpaid meds −4 until paid (7.6); a chipped follower +6 (7.11).
- **Juice** (Gate 32, SB-055): during Surge, Rejection counts as 0; during Crash, as ×1.5 (SB-009's suppress-then-spike).
- **Over the limit** (Rejection − limit):
  - 1 or 2 over: **tremor**, aim sway +10% per point over;
  - 3 or 4 over: tremor, plus a **pain fit** every 45 s of a fight (1.5 s with no aim and no part use; movement stays);
  - 5 or more: pain fits every 20 s. Sway is capped at +50%.
- A doc will not install a part that puts the body more than 4 over at Stock, an Unblessed +2 included (Gate 31). 5 and over comes only from Habit, Crash or unpaid meds.
- **Cues:** a hand tremor; a grunt 0.5 s before a fit.
- Worked check: twelve T1 to T3 parts, or six T4 or T5, fill the limit. Riding 1 or 2 over is a choice (field 10).

**7.6 Upkeep.** Two halves, both drawn with base upkeep, never a chore (P9; Gate 4 G).
- **Meds:** each installed part costs **0.05% of its new price per in-game day** (0.35% a week; under Gate 4 J's "under 2% of the chrome's price per in-game week", with servicing). Unpaid, the limit drops by 4 until paid.
- **Service Condition** (SB-053's four states as SB-009's fourth limit; Gate 31 owns the loop, prices and bench slots): **Fresh** (to 3 in-game days after service): its trunk's pool is 115, once per trunk (SB-053 B's Fix), and Push builds Strain at half rate (A's Fix); **Good** (to day 10): normal; **Due** (to day 20): each overheat rolls 10% that one part on the trunk stalls for the rest of the fight; **Overdue:** each fight's start rolls 10% per part for the same stall. Auto-pay holds Good. Servicing stays under 1.6% of price a week, so the total is under 2% (Gate 31).
- **Death** (Gate 7 B4): chrome is worn gear and stays installed. It does not wear (Gate 6 G), so it loses no condition; instead every part drops one Service step (Fresh to Good, Good to Due, Due to Overdue), and the kickstart coil counts as spent for the day.

**7.7 The dial and Strain** (SB-052). Every burst or sustained part has **Eco** (70% effect, ×0.5 Load, ×0.5 Heat), **Stock**, and **Push** (150% effect, ×1.5 Load, ×2 Heat, plus **Strain**). Passive parts have no dial.
- **Strain:** +1 per Push use of a burst part, +1 per 5 s of a sustained part at Push. At **20**, Push is locked on that part until a **rebuild** (40% of its new price, Gate 31), which sets it to 0; nothing else lowers it. Strain never stalls or fails a part at Eco or Stock.
- Always-on eyes and ears (SB-052 B's Fix): Eco stretches their reach to 70% and halves their Heat for a long stake-out; Push gives 150% reach and the one-wall bonus in 7.2.
- **Competition:** the scrutineer locks every dial at Stock (C.6). Dials are never tricks (SB-059's Fix).

**7.8 Swap collars** (SB-050). A collar is fitted to one limb slot: LFA, RTA, HND, LGS or FTS.
- **Fit:** one install at the slot's current tier price ÷ 4; +1 Rejection, for good.
- **A part's first fit into a collar** goes through one of SB-010's three install routes and its roll (Gate 31; B and C's Fix). After that, it swaps in 60 s at a base med bay or an Alibi room (C.12), or in 90 s, exposed, from a **field case** in a vehicle trunk ($150k item, Gate 30).
- **Shelved parts** take no meds; each is billed **cold storage** at half its meds price (A's Fix). They stay at their base (Gate 9's raids never take them; a base sold moves them on). A **field case** is trunk contents, lost with its vehicle (Gate 7 D2).
- **Harvest:** a collared part comes off in **4 s**, not 8 to 20 (SB-011; Gate 9 F7's band and meters still apply).

**7.9 The Heart and lungs slot.** It holds one of the kickstart coil, tank lungs, the adrenal pump or the **Governor** (SB-057: "caps Habit at 2 but takes the adrenal pump's slot"). So a Juice build (pump) and a clean-off build (Governor) and a survival build (coil) are three answers to one slot.

**7.10 EMP.** EMP grenades (Gate 18), EMP harpoons (GDD s5, Red Lotus Triads; row 97), the Dark Stalker's EMP mine in Era 2 (Gate 45 or 21; row 143), and SB-005's Death Ray, **pending Gate 22** (SB-005 was declined; Gate 22 reconsiders it).
- **Reach** (Gate 27's placeholders): grenade or mine **6 m**; harpoon, the body hit; Death Ray, its beam. A sprint covers about 4 m in the chirp's 0.6 s, so leaving works only near the edge; deeper in, a Static Tab.
- A hit **stalls every burst and sustained part on the body**: grenade, mine or harpoon 4 s; Death Ray 8 s; parts at Push 2 s longer. Passive parts keep working (plating is still metal). A stalled part draws no Load and makes no Heat, and each trunk drops 20 Heat.
- A downed survivor under a stall does not get the coil's revive.
- **Static Tab** (Gate 32) shrugs one EMP in its 10 s.
- **Tells** (placeholders for Gate 27): a pin chirp 0.6 s before a grenade pops; a coil whine 0.8 s before a harpoon.
- **Bates kill-switch** (SB-010; Gate 30 says which parts): when the wearer robs or attacks a Bates site or employee (Gate 36), every Bates part on the body stalls as if hit, until a chop-doc flashes it (Gate 31).

**7.11 Brain-Link (XD-11; Gate 7 C5).**
- **The survivor is never chipped** (Gate 7 C5). A **Bates-made eye** (Gate 30) carries Bates's ads instead: once an in-game day, at a random moment, which may be a fight, vision dims 50% for 5 s unless he pays **$50k** at that moment (one press; the GDD's "$50,000 [SKIP AD]"; SB-009).
- **A follower's body map** (any of Gate 7 C5's three routes): the same twelve slots, plus the chip as a fixed **Upper-trunk entry: 1 Load, no Heat, no Rejection** (SB-049 A's Fix: no reboot Heat, no extra EMP time). The chip gives:
  - **Rejection limit +6** (18): SB-009's "a chipped character runs more chrome without rejection";
  - **no pain fits** (the body is "devoted outside": no flinch, Gate 7 C5). Tremor sway still applies;
  - **no initiative at the dial:** the player sets each follower's preset at a base, Eco or Stock only, and it never changes in a fight.
- **Spread, price, loss** (ED-271): the chip never counts toward Upper's spread (its 1 Load is added flat). A follower's chrome is priced on F001 to F005 (F006 is training, not parts) and is lost with a follower who dies in an NPC raid, as the chip is (Gate 7). Henchmen carry no chrome (Gate 89 may add it).
- **Reboots and EMP:** the weekly Firmware Update's 10 s reboot stalls a follower's chrome; an EMP throws them to the Tangerine Screen (Gate 7 C5; 10 s, Gate 27) and stalls it too.
- **Who installs:** the base surgery room (Gate 31; XD-11). Firmware packs (Gate 7 C5) take no slot and no Load.
- **Never harvested by a player:** followers are saved with the world (Gate 9 A2); Gate 9 F7 lets a player harvest only another player.

**7.12 Redline's meters** (SB-059; Gate 34 owns the caps). Redline is open world only, **once per fight**, and is offered only while Load ≥ 80% of capacity, any trunk ≥ 80 Heat, and Rejection ≥ 80% of the limit, all at once. Its cost is fixed: **Cracked ribs** (Gate 7 B3) and a 10 s stall of every active part (A's Fix: no ribs-or-Burns pick).

**7.13 The Ex-Voto Wall** (MI-137; MA-15's chapel; the place is the map's).
- In Era 2 it holds 40 to 80 seeded parts at a time, Sawbones grade (hidden condition, Gate 30), each with a Scrapper's name, at T1 to T3; the high vault, reached by the votive chains, holds **6 to 10** parts at T4 and T5 (placeholder; XQ-49).
- **Pay the box:** 50% of the part's new price (the fence rung, Gate 4 I1), and the part is clean.
- **Take it unpaid:** the part is **Unblessed**: +2 Rejection on that part, no fence or doc in the city will buy or wash it, and the Scrappers barricade the street (C.13). It is blessed when the taker comes back and pays **double** (100% of new). A chop-doc will fit it, still Unblessed; a licensed clinic will not (ED-272).
- **Resale:** a paid wall part sells only at the fence rung (50%, F139), never as harvested chrome (F094): the Scrapper's name is on it, so the box price is its best resale.
- The wall refills on the season (Gate 11 A5's cache clock).

**8. Minute one (R-4 a).** The player has followed a lead or a regular to a chop-doc's back room (field 19). Only the chop-doc route: Chrome & Co.'s licensed install waits a day (field 11).
- **Seen:** a hand-chalked body chart on the wall with twelve outlines; a tray of parts under a lamp; the doc's own chrome hand.
- **Heard:** the doc: "Eyes are the cheap date. Twenty-five grand, you see the bastard before he sees you."
- **Do:** point at the eyes on the chart, pick the T1 zoom eye, pay $25k (the stock cell comes fitted). Step out, aim: the world jumps ×2. First success inside 60 s.
- **Visible failure:** aim at a streetlamp or the sun at zoom: the eye **flares** white for 2 s and the survivor flinches. Readable, no text.
- **Cheap start:** $25k, the lowest band (F001); or $12.5k at the Ex-Voto Wall's box, or a part cut from a downed enemy with a $10k cutter kit (Gate 31).
- **Pull to come back:** eleven empty outlines; the doc's enforcer with ram fists "who owes me for those"; a chromed Volkov heavy on the street.

**9. Hour ten (R-4 b).** Eight parts at T1 to T3, one of them in a swap collar (Rejection 8 + 1 = 9), on a T2 cell, some at Eco to fit. He has learned that spaced bursts cool a trunk, two Limb parts at Push cook it, and Eco on the eyes buys a Push. His first tremor came in a Juice Crash (9 × 1.5 = 13.5, over 12). **Chasing:** a T3 Spine part for the bypass; a maker three-set (Gate 30); a trusted chop-doc (SB-060); a named enforcer's arm (SB-011).

**10. Hour fifty (R-4 c).** Mastery is running a build that never stalls when it matters, and choosing when it does.

**Outcome measure: active uptime**, the share of a fight's seconds in which every active part the player calls responds (not stalled, refused or in a pain fit). Reference fight: 90 s against six armed hostiles with one EMP grenadier, eight parts, T4 cell. Unskilled baseline about 70%.

| Skill | Lives in | How it is measured | Edge in seconds | In uptime |
| --- | --- | --- | --- | --- |
| **Heat cadence:** spacing bursts past 2 s unused, when a trunk sheds 8/s, not 2/s (with a T2 mesh, 4 s apart sheds 28; 2 s apart, 8) | Inputs (timing) | Overheats per fight | Avoids one 6 s trunk stall | 6 ÷ 90 = **+7 pts** |
| **Bypass timing:** dumping a trunk at 90+ into a cold one, before the stall, and never into a trunk about to fire | Inputs and decisions | Second overheats avoided | Avoids a second 6 s stall | **+7 pts** |
| **EMP reads:** hearing the pin chirp (0.6 s) and leaving the 6 m radius when near its edge, or a Static Tab timed to it deeper in (7.10) | Knowledge (tells) | EMP stalls taken | Avoids one 4 s stall (6 s at Push) | 4 ÷ 90 = **+4 pts** |
| **Dial budgeting:** stepping idle parts down to Eco (never refused) so a Push fits under the cell when it counts | Decisions (resource use) | Refused step-ups | Avoids about 3 s of refusals and lost bursts | **+3 pts** |
| **Riding Rejection:** running 1 to 2 over (tremor only), and timing a Juice Surge so the fight's peak sits at Rejection 0 and the Crash lands in the getaway | Decisions (risk) | Pain fits taken | Avoids two 1.5 s fits | **+3 pts** |

Summed skill edge: **+24 points of uptime**. None is a stat: strike every stat and all five remain. Each has two good answers and a cost.

**Still learning at hour fifty:** each maker's quirks of Heat and Load (Gate 30); quirks of harvested parts (SB-011); the named chromed rivals and their builds (field 17); the high vault at the Ex-Voto Wall.

**11. Progression.** Tiers are money tiers (Gate 6 G; C.6). Nothing levels by time. **Assumptions** (ED-270): chrome is gear, not a holding, so it adds nothing to net worth and never moves Gate 4 C's stage; a chop-doc takes any cash. Hours are read by price from Gate 4 D's simulation (saving everything): the $3M bot (any cash) at 13 / 31 / 50 for the Hustler / Competitor / Mogul, and its clean-only buys by straight line, an upper bound. Calendars use the Competitor. Placeholders for Gate 92.

| Milestone | Cost | Hours from Day 1 (Hustler / Competitor / Mogul) | Casual (5 h/wk) | Steady (10) | Grinder (20) |
| --- | --- | --- | --- | --- | --- |
| First T1 part | $25k | 0.2 | first session | first session | first session |
| Five T3 parts and a T2 cell | about $2.1M | about 10 / 20 / 35 | 4 weeks | 2 weeks | 1 week |
| Eight parts (four T4, four T3) and a T4 cell | about $9.1M | about 40 / 45 / 70 ($3.8M to $15M) | 9 weeks | 4.5 weeks | 2.25 weeks |
| Top build (four T5, four T3) and a T5 cell | about $26.6M | about 70 / 65 / 105 ($18M to $68M) | 13 weeks | 6.5 weeks | 3.25 weeks |

The only limit in game time: a licensed install takes one in-game day (Gate 31); a chop-doc fits the same visit. Gate 5 has no body track; chrome moves Kit Rating only by Gate 6's slot rule.

### B3. The player's stake

**12. Customization (R-4 d).** **Changes play:** slots and parts (7.2's keys; Gate 6 slot points in competition); tier T1 to T5 (= grade); trunk spread (×0.8 to ×1.2 Load); up to 3 dial presets per job, saved at a base; bypass direction; collars on five limb slots (7.8); the Heart and lungs choice (7.9); maker (Gate 30: ±1 Load, Heat or Rejection, set bonuses). **Shows status only:** finish (chrome, matte, skin-covered, gold, carbon; SB-009), seen by NPCs (Bratva respect a steel jaw), at the Alibi bar and on feud calling cards. Skin-covered hides a part from eyes, never from scanners.

**13. Stakes and failure (R-4 e).** In a fight, at every tier: an overheat (6 s trunk stall and Burns), pain fits, EMP stalls. **Lost for good:** nothing by death (7.6). A part is lost only by **harvest**: one part per fight, only inside Gate 9 F7's band (effective rank within 2, Notoriety within 1), metered at the cut; it is **won back** by a feud raid while Mister Spare holds it (Gate 9 F7; SB-011). The victim wakes with SB-011's hook-and-strap prosthetic (no kinds, no Load). A T5 arm is $5M, so a collared one (4 s harvest) is a real risk.

**14. Money (R-4 f).** **Start:** $25k (F001, F092 T1); the stock cell comes fitted. **Per part:** F091 (licensed clinic, clean only) or F092 (chop-doc, any cash, worse roll) at $25k, $100k, $400k, $1.5M, $5M, each within 25% (Gate 6 G); cells on the same ladder. **Keep-up:** meds 0.05% of price a day; servicing under 1.6% a week (Gate 31); rebuild 40% at Strain 20; collar tier ÷ 4; cold storage half meds; field case $150k; ad skips $50k (Bates eyes). **Pays:** nothing directly; it lifts the rates of the activities it serves and wins its slot in Gate 6's games. **Big purchase:** a T5 part, Sector 51 chameleon skin (S-rank, SB-010) or a Hōsei three-set, shown off in a gold or carbon finish at the Alibi bar and in feuds. **Chrome & Co.** carries Gate 5 T5's hobby-store rep: 5% to 15% off (inside Gate 4 I6), raised by the owner's job (test new chrome in a fight the owner names); robbing it brings T5's markup or ban.

**15. Gear (C.8).** Chrome **is** the gear: Gate 30's `CHR.<slot>.nnnn` rows with Gate 10 B4's fields (`body_slot` from field 1; `meds_per_day` = 0.05% of price). **In competition** chrome replaces its slot at grade (ED-124): legs the street-court shoes, an arm pair the dojo gloves, Heart and lungs the conditioning programme, eyes the safari scope. Its five tricks: at most 2 points, 20 KR. Banned in Citizen Strike (ED-118), the sanctioned dojo circuit, and for chipped entrants where chrome is banned (Gate 7 C5). **Whole in-bracket kit gap:** C.8 sets no bracket for open-world chrome, so the bracket is one tier (one Gate 4 band). Inside a tier a kind gives the same points (Gate 6 G); makers move one number per part by ±1 (7.2; Gate 30). **Whole build, worst makers against best, in field 10's reference fight** (ED-269): Rejection up to 8 apart, but the doc's refusal caps a body at 4 over: two pain fits, **3 s**; Heat 13 against 11 a T4 burst, about one more overheat, **6 s**; Load up to 16 apart, about field 10's refusals, **3 s**. Even if every part were worst on all three (it moves one), that is 12 s of 90: **at most about 13 points**, against the skills' +24. In competition it stays Gate 6's 2 rating points.

**16. Anti-farming (C.13).** Chrome is bought, not dropped. Harvest donors are named and do not respawn on a schedule, and gangs answer with chromeless hit squads (SB-011). Player parts are metered (Gate 9 A3). The Ex-Voto Wall's box price equals its best resale (fence 50%, Gate 4 I1), and an Unblessed part has no buyer.

### B4. The world around it

**17. People.** Voice: Rachel's D-70 and D-71 (each speaker's prejudice in his own words; the swearing falls where it bites).
- **Dr. Imogen Vask**, Chrome & Co.'s fitter (new). Quit Bates's onboarding team the day they made her read the smiling script; chalks every client's chart by hand and charges for the chalk. Her prejudice: back-alley "meat mechanics" and anyone paying in damp bills.
  - "Clean money, clean seams. Whatever you're carrying in that bag can go back to whoever bled on it."
  - "Twelve outlines. You will want all twelve. You will not get all twelve. That's not me, that's your immune system."
  - "Some Docks butcher put this in? Christ. Sit down, I'm billing you for the archaeology."
- **Lottie Breen**, a chop-doc who works the waterfront's back rooms (new; one of field 19's six; Gate 31 may keep her for SB-060). Twenty years stitching longshoremen, three fingers of her own in chrome. Her prejudice: uptown money and Hōsei's waiting list.
  - "Cash on the table, arm on the table. One of those two leaves today."
  - "Hōsei'll fit you in March, sugar. I'll fit you in ten minutes and a bottle."
  - "That's tremor, not nerves. You stacked too much shit on one wire. Spread it or shake."
- **Mother Sabina**, the Ex-Voto Wall's keeper (MI-137's; lines proposed to the map thread). In her eighties; has hung every limb for sixty years. Her prejudice: "company men" in clean shirts.
  - "The box, child. The saint doesn't take cards and neither do I."
  - "Took it without paying? It'll itch you every night until you come back. Twice the price. Saints keep books."
  - "The Bates man came to bless the wall with a logo. I put him out with the broom."
- **Named chromed rivals** (the gang gates write them): a Volkov-arm Bratva enforcer, a Hōsei-eyed Kuro-Kai fixer, a Scrapper boss.

**18. Places (requests to the map program, R-2, Gate 93).**
- Chop-doc rooms (19.1; XQ-59): six docs' trees, at least 96 rooms, none shared. Each a back room over or behind an ordinary trade, about 6 × 8 m, back door on a yard or alley, dressed with the chalk chart and chalked door only while a doc is in it. Era 2 only.
- Chrome & Co. (C.10, MA-05) as the GDD places it; no new request (field 19.2).
- MI-137's chapel (MA-15): the high vault's chain climb must reach a separate shelf for T4 and T5 parts.
- Mister Spare's freezer at Cold Row (MI-006): no new request.

**19. Found, not marked (P7; Gate 11).** What this gate hides, in Gate 11 C's form for an owning gate (ED-265, ED-266); Gate 34 checks it (A10). No pin, icon or glow (A7).

**19.1 The chop-docs: six Relocator subjects** (A1; C.13: they move when raided), one subject each.
- **Candidates, as a tree:** **4 districts** a doc and **at least 4 rooms** (P3 sites) in each, in **at least 3 areas, none holding over half** the district's rooms; no room in two trees; sited by the map (XQ-59). Lore (Lottie's waterfront) fixes only which 4 districts are hers.
- **Odds:** the seed picks the district evenly, then the room evenly (A5): each district 1/4. At the start the live set speaks at P1 (4 districts), P2 (12+ areas, none over 1/8) and P3 (16+ rooms), as A3 asks.
- **Trigger:** robbed (C.13; Gate 36) or raided (Gate 31). It reopens the next in-game day in one of the 3 districts it did not leave, evenly, then a room evenly, a past room as likely as any (A5). No rota.
- **Free tells, as the candidates each leaves** (A6): the boarded room and the footprint map's symbol (D3) leave the other 3 districts (12+ rooms); **MI-122's arrow** on it (A10) leaves the new district (4+ rooms in 3+ areas), so after a move no P1 is spoken, P2 and P3 are. Nothing else: no adverts, no doc texts her new room, a chromed passer-by points nowhere until followed. Never fewer than 4.
- **Sources** (each hears Relocators, B1), highest rung: bar talk (overheard P1, asked P2, P3 at trust 4+); barbers (P2; P3 at trust 3+); the Listening Places (P2); Loyal workers (P2); tips from a chrome-trade contact, such as a doc visited or a parts fence (P2, never on herself); informants whose trade covers chrome, and Lo Pike (P3, inside B12's cap); henchmen on watch (presence at a lead's P3, B13); Insight (P2); regulars (P4). **Not** chop-shop chatter (vehicles) or Chop Radio's wall (skins). Version 1's "a chromed NPC asked 'who cut you?'" is no source: its line is bar talk ("Who cut you?" "Lottie. She's down the Docks this month."), and the patient is a regular.
- **Tells (P4):** the **chalked twelve-outline body** on the back door, seen only inside the site, scrubbed when the doc moves; B11's **3 regulars** (fresh stitches, a chrome digit) who walk there once a day.
- **Fixed by an idea or gate:** nothing. Gate 31's Doc Trust (SB-060) adds no channel unless an ED amends Gate 11 A11.

**19.2 Chrome & Co.'s A10 line** (C.10; MA-05; Gate 8 B3: Found, not Day 1).

| Subject | What is fixed | What the seed chooses | Guide-able by design, and why |
| --- | --- | --- | --- |
| **Chrome & Co.** | Its MA-05 storefront (C.10), licensed trade (F091), Dr. Vask | Nothing while it stands; once robbed, a relocated store (XG-085; A5, the map's candidates, XQ-23) | Yes until robbed, as the Poacher's Butcher Shop: a GDD venue found by word (bar talk, contacts); its challenge is clean money and the day's wait |

**19.3 Not hidden.** The **Ex-Voto Wall**: a visible chapel (MI-137, MA-15), stock on show, refilled on A5's cache clock; public lore (A10). **Named chromed rivals** are their gang gates' Persons; **Mister Spare's freezer** (MI-006) is Gate 31's.

**20. Broadcast moments.** None: a system, not a competition (the Smelter Pit is Gate 67's).

**21. Multiplayer (Gate 9).** Solo; goods. Installed chrome and its meters are saved with the **character** (A2, worn gear); shelved parts, field cases and followers with the **world**. No sharing in co-op. Harvest only under F7; the cutter kit crosses as gear; pairs' harvests are void (A3). EMP works the same on every player.

**22. Links (R-4 g).**

| System | Rule on this side | Other side |
| --- | --- | --- |
| Kit Rating, tricks | Slot at grade; dials at Stock; five tricks | Gate 6 (passed); 34 |
| Injuries, death | Burns, Cracked ribs; death drops a Service step | Gate 7 B3, B4 (passed) |
| Followers | The chip entry (7.11) | Gate 7 C5 (passed); 31; 89 |
| Rows, makers | Classes, keys, formulas, codes | 30 |
| Installs, servicing, harvest, Hot parts, Trust | Refusal past +4; Service states; collar first fit | 31 |
| Juice, Habit, belt, Governor | Surge 0, Crash ×1.5, Habit −1, THX slot, pockets; the Governor fitted at Habit 3+ (7.2; XQ-58) | 32 |
| Sculpting (XG-116) | A sculpt changes no slot, part or meter (XQ-20); serials survive (SB-062) | 33 |
| Stacking, Redline | Meters and trigger (7.12) | 34 |
| Combat, EMP weapons | Stall times, tells; arms at the tier's share | 27, 18, 22, 45 |
| Crimes | Tool arm, hands, voice changer | 36 to 39 |
| Bots, mechs | Memory jack | 67 |
| Multiplayer; information; economy | Character-saved chrome; docs as Relocators, Chrome & Co.'s A10 line (field 19); F001 to F005, F091 to F093, 2% upkeep | 9, 11, 4 (passed); 92 |
| Hobby-store rep | Chrome & Co. carries T5's rep, discounts and robbery memory (field 14) | Gate 5 T5 (passed) |
| Map | Doc rooms; MI-137's vault shelf | Map program via 93 |

**23. Era 1 (R-4 h).** Nothing of the body map: no chrome, chip, cell, dial or doc's chart is seen or heard of (row 108; Gate 8 C). The Ex-Voto Wall stands with wax, tin and iron votives only (MI-137); its 1920s steel arm is not row 59's robot. Gate 7's back-alley clinics treat injuries and hold no chrome.

### B5. Checks

**24. Limits (R-8).**
- **Minors:** never chromed, chipped or harvested (SB-011; Gate 7 C5).
- **Stein Island:** nothing here is placed there.
- **Troop 66:** no scout carries chrome or is harvested (SB-011; ED-011).
- **Real-person parodies:** Gill Bates appears only through his company's ads and kill-switch.
- **Nothing sci-fi in Era 1:** field 23.
- **Satire:** Bates is the target; the makers and the Scrappers are trades, not jokes about a people.
- **Adult floor:** every chromed body is an adult's.
- **Names (Gate 3):** "second heart" and "gorilla arm" (a known game's implant names) become **kickstart coil** and **ram fists** (ED-243; ram fists to Rachel, XQ-48; "gorilla fists" stays a design label; XQ-48 owed as a Gate 3 D XO row). "Ripperdoc" becomes **chop-doc** (XO-04: logged by ED-040, open to Rachel's veto); "Hot" becomes **Push**. No "humanity", "overclock" or franchise maker name; the new names are plain compounds (A2). **Reflex booster** is a **near-hit** on Deus Ex: Human Revolution's "Quicksilver Reflex Booster" (plain words; XQ-60). **Gate 3 C1's six searches are still owed** on each new name, Vask and Breen included. Notes owed at logging: Gate 6 L151 ("the second heart"); Gate 8 L319, L386 and Gate 10 L408 ("the ripperdocs").

**25. No chores (C0 l).** Meds and servicing are auto-drawn with upkeep (P9). Each loop earns its place: a **bench slot** buys Fresh headroom (Gate 31); **collars** buy versatility for a faster harvest; **dial presets** are a heist plan; the **cooler run** is a chase with a clock (SB-011). None is needed to keep chrome at Good.

**26. Telemetry hooks** (placeholder: intended effect).
- Rejection limit 12: bounds part count; about one tremor-riding choice per build.
- Trunk pool 100, cooling 8/s idle and 2/s in use: about one overheat a minute for a careless T4 build.
- Burst Heat 4 + 2 × tier: 8 to 17 bursts to overheat before cooling (100 ÷ 14 and 100 ÷ 6, rounded up).
- Cells 8 to 32: no full-power body above mid tiers.
- Spread ×0.8 / 1.0 / 1.2: cluster against spread is worth about one part of Load.
- Strain 20: about one rebuild per heist.
- EMP 4 s (8 s Death Ray; +2 at Push): feared, not run-ending.
- Meds 0.05% a day: upkeep under Gate 4's 2% a week.
- Uptime 70% unskilled, 94% skilled.

**27. Open questions.**

| ID | Question | Owner | Working assumption |
| --- | --- | --- | --- |
| XQ-48 | May "hydraulic gorilla fists" (GDD s7) appear in-game as **ram fists**, since "gorilla arm" is a known game's implant name? | Rachel; GDD thread | Yes; the GDD wording stays a design label (Gate 3 A1) |
| XQ-49 | MI-137 is "held for later" until Rachel's own systems are expanded. Does this gate's chrome model end the hold for the wall's rules (box, Unblessed, vault)? | Map thread | Yes for the rules, as a proposal; the chapel is unchanged |
| XQ-50 | Does Section 9's "cyberware trees" mean anything beyond slot × tier × maker builds (for example a skill tree)? | Rachel; GDD thread | No: the tree is the body map and Gate 30's makers |
| XQ-51 | Do story-owned Era 2 scenes (the postgame, PG-08) show a chromed survivor as he is? | Story thread | Yes, shown as he is; no line names chrome (as XQ-26 for sculpting) |
| XQ-52 | Should SB-061's remnant (+1 Rejection limit per natural slot, no Clean scan) be resubmitted to a later idea session? | Program; next idea session | Not resubmitted; natural slots give nothing |
| XQ-58 | Does Gate 32 C3.4 take 7.2's rule for the Governor fitted at Habit 3+ (Habit to 2, a Shakes day per skipped step, cut by tier; removed, Habit may rise)? | Gate 32's author | **Answered: Gate 32 v2 C3.4 takes it (same day)** |
| XQ-59 | Can the map site the six docs' trees (19.1: at least 96 back rooms, none shared)? | Map thread (Gate 93) | Yes; if not, fewer docs, never fewer candidates |
| XQ-60 | Keep "reflex booster", a near-hit (field 24)? | Rachel; Gate 3 D | Keep: plain words, SB-009's and Gate 6's |

**Where logged** (a1 M-11): XQ-48 by ED-243, XQ-49 by ED-248, XQ-52 by ED-249, XQ-50, XQ-51 and XQ-58 to XQ-60 by ED-274. Owed at logging: XQ-49, XQ-51, XQ-58, XQ-59 to `CROSS_THREAD_QUESTIONS.md`; XQ-48 and XQ-60 as Gate 3 D XO rows; the roadmap's next free IDs, ED-275 and XQ-61.

### B6. The paper walkthrough (S4)

**28. A new player's first fifteen minutes** (Day 1 done; $180k in hand; chop-doc route).
1. **0:00.** In a Docks bar he asks the bartender, a stranger, about chrome ($220; bar talk asked, B2). "Who cut you, you mean? Lottie Breen. She's down the Docks this month." A **P2 lead**, true at 60% (it is, this time).
2. **1:00.** A longshoreman at the bar flexes a fresh chrome thumb, settles up and leaves. He is one of Lottie's three **regulars** (B11). The survivor follows, not too close.
3. **4:00.** A yard behind a chandler's; a back door with a chalked twelve-outline body: the world's last step. Lottie's line (field 17).
4. **5:00.** He points at the eyes on the chart; T1 zoom eye, $25k (F092), dirty cash. Gate 31 runs the install and its roll.
5. **7:00.** Outside he aims: ×2. He aims at the harbour floodlight: a 2 s **flare** and a flinch.
6. **8:00.** D-pad down by accident: his wrist lights, one short Upper bar and a thin Load line. No text.
7. **9:00.** "Legs next, if you want to jump fences." T1 pneumatic calves, $25k. "Two on a wire, cool and cheap. Four on one, you'll cook."
8. **11:00.** He double-jumps the yard's fences, one a second, never stopping: 6 Heat a jump, 2 a second shed in use (4n + 2 after n). Steam at the 15th (62), seams glow at the 20th (82), a **hiss** at the 24th (98), and at the 25th (102) a 6 s **stall** and a scorched shirt (Burns). He never stopped.
9. **13:00.** The radial: he steps the calves down to Eco. Shorter jumps (70%), half the Heat, no hiss.
10. **14:00.** Lottie: "There's a Bratva boy with ram fists. He owes me for those." Eleven empty outlines, a name to find (no place given), a $10k cutter kit on her shelf.

**29. An expert's session** (eight parts, T4 cell; a vault job).
1. **Customization:** at his base he loads preset "Vault": ram fists (RTA, T4, collared) on Stock; calves (LGS, T4) on Eco; sound amp (VOX, T3) on Eco; read eyes (EYE, T4) on Stock; stabiliser (SPN, T3, so he has the bypass); steady hands (HND, T4); heat mesh (DRM, T2); adrenal pump (THX, T3) holding one Juice dose. Load: Upper 5.6, Core 14.4 (four parts, ×1.2), Limb 6.0, so 26.0 of 26. Rejection: 13 of 12, one over. He keeps the tremor (+10% sway) because steady hands cut sway by 40% (**riding Rejection**).
2. The day before, he books a bench slot (Gate 31): every part is Fresh, so every pool is 115.
3. **At the vault:** at Eco the sound amp reaches 14 m, through one wall: two guards, one of them reloading.
4. He steps the fists up to Push: dead click, refused (it would need 28.0 Load). He steps the read eyes down to Eco (−2.0; a step-down is never refused), then the fists up to Push: it fits at 26.0 (**dial budgeting**).
5. Two Push blows on the vault door, **4 s apart** (**heat cadence**): 24 Heat each. Limb sheds 4 a second for 2 s (2 + the mesh's 2), then 10 a second unused (8 + 2): 28, so the first 24 is gone and Limb ends at 24 (2 s apart: 40). The door is down in two hits. Strain on the fists: 1 (two Push uses, halved by Fresh).
6. The vault guard throws an EMP grenade. He is 4 m from it, hears the **pin chirp** and dives the 2 m out of its 6 m (**EMP read**): no stall.
7. In the firefight, brawling at Stock pushes Limb to 92. He **bypasses** Limb into Upper, which is at 20: Upper reaches 112, under its Fresh 115. No stall (**bypass timing**).
8. A guard downs him; the pump (set to Down) fires its dose, so the downed timer runs 45 s (Gate 32 C5) and his crew lifts him into the Surge. Surge puts Rejection at 0 for the escape. The Crash lands in the car, not in the fight.
9. His uptime in the fight is about 95%. Strain on the fists is 1 of 20, so no rebuild is due yet.

---

## B. Decisions (for the decisions log)

| ID | Decision | Reason | Revisit |
| --- | --- | --- | --- |
| ED-236 | SPC.029.0001; chrome codes SKL (SKU in version 1; ED-273), EYE, VOX, JAW, SPN, THX, DRM, LFA, RTA, HND, LGS, FTS; non-slot CEL, BLC; to Gate 10's Codes sheet | Gate 10 A2, A6 hand them here; clash check clean | Gate 30 |
| ED-237 | Three trunks of 100 Heat; overheat stalls the trunk's active parts 6 s, replacing the per-part stall | SB-049, its C Fix | Gate 34 |
| ED-238 | Load: cell 8 to 32; draw = tier (+1 active) × spread × dial; refusals past capacity; installs fit at Eco | SB-009, SB-049, SB-052 Fixes | Gate 34 |
| ED-239 | Heat 4 + 2 × tier per burst, 0.5 × tier per second; cooling 8 and 2 per second; bypass once per fight; "fight" defined | SB-009, SB-049 | Gate 34 |
| ED-240 | Rejection limit 12; +1 (T1 to T3), +2 (T4, T5); tremor, then fits; refusal past +4; Surge 0, Crash ×1.5, Habit −1, unpaid meds −4 | SB-009, 055, 057 | Gate 34 |
| ED-241 | Meds 0.05% a day; SB-053's states as the fourth limit, with its A and B Fixes; servicing under 1.6% a week; death drops a step | SB-009, 053; Gate 4 J | Gate 31 |
| ED-242 | Dial Eco, Stock, **Push**; Strain, rebuild at 20 (40%); competition locks Stock; never a trick | SB-052, SB-059 Fixes | Gate 31 |
| ED-243 | Names: kickstart coil, ram fists (XQ-48), tank lungs, read eyes, drop eyes (P13 bars a drawn arc), chop-doc (XO-04) | Vote notes; Gate 3 A1, A2 | Rachel; Gate 3 |
| ED-244 | Collars on five limb slots: tier ÷ 4, +1 Rejection, first fit by an install route, cold storage, 4 s harvest | SB-050, all Fixes | Gate 31 |
| ED-245 | EMP stalls active parts 4 s (Death Ray 8, Push +2), frees Load, −20 Heat a trunk, blocks the coil | SB-009, SB-049 | Gate 27 |
| ED-246 | The chip: followers only, fixed Upper entry, 1 Load, limit +6, no fits, Eco or Stock presets, stalls on reboot and EMP, never player-harvested | XD-11, ED-133; Gate 7 C5 | Gates 31, 89 |
| ED-247 | THX holds one of coil, lungs, pump, Governor; the pump never revives; Governor T2+ caps Habit at 2 | SB-057; SB-055 A's Fix | Gate 32 |
| ED-248 | MI-137: box 50% of new; Unblessed +2 Rejection, unsellable until paid double; vault T4 and T5; seasonal refill | MI-137; Gate 4 I1 | Map thread (XQ-49) |
| ED-249 | SB-061 not taken: natural slots give nothing. Redline: all three meters at 80%+, once per fight, Cracked ribs and a 10 s stall | The vote's conflicts; SB-059 Fixes | XQ-52; Gate 34 |

**Version 2 decisions** (a1's findings):

| ID | Decision | Reason | Revisit |
| --- | --- | --- | --- |
| ED-265 | Chop-docs: six Relocators as 19.1; "who cut you?" no source | R-1; Gate 11 A1 to A6, B1, C | Gates 31, 34 |
| ED-266 | Chrome & Co.'s A10 line; minute one at a chop-doc; T5 rep | R-1, M-15 | Gates 31, 34 |
| ED-267 | Dial up (A), down (B), no wrap; down never refused | M-1 | Gate 34 |
| ED-268 | Governor at Habit 3+: Habit to 2, Shakes a day a step, cut by tier | M-7 | Gate 32 |
| ED-269 | Maker ±1 on one number a part (7.2); row fields; kit gap ≤ 13 points | M-5, M-16 | Gate 30 |
| ED-270 | Hours from Gate 4 D by price; chrome is not net worth | M-6 | Gate 92 |
| ED-271 | Followers' chrome: F001 to F005, lost with them; no henchmen; chip off spread | M-13 | Gate 89 |
| ED-272 | Vault 6 to 10; Unblessed fitted by chop-docs only; fence-rung resale | M-14 | XQ-49; 31 |
| ED-273 | Small rules (6, 7.4, 7.7, 7.8, 7.10); tricks; SKL (amends ED-236) | M-8, M-16, O-2 | Gates 27, 30, 34 |
| ED-274 | XQ-50, 51, 58 to 60 logged as field 27 | M-11 | Owners |

---

## C. Register marks (S3)

For Gate 12 C's "done" column (ED-226) and Gate 10's Codes sheet; all **entered at logging, 9 Dec v2**, by the program owner (this pass edits no other file).

| XG row | Gate 29's part | Where done |
| --- | --- | --- |
| XG-050 | Ripperdoc chrome: the body map, Section 7's parts named, chop-doc (ED-040). Mech fights stay Gate 67's | Fields 7.1 to 7.7; 24 |
| XG-087 | Section 9's cyberware: the build model | Field 7; XQ-50 |
| XG-102 | Bionic body parts: slots, classes, meters | Field 7 |
| XG-116 | Ties to bionics: a sculpt never touches slots or meters | Field 22 |
| XG-004 (XD-11's chip) | The chip for followers; Gate 29 added to its owners ("71; 8; 7") | Field 7.11 |
| Codes sheet | ED-236's codes, SKL for the Skull | Field 1 |

---

## Fixes in version 2

| Finding | Fix (where) |
| --- | --- |
| **R-1** | Field 19 in Gate 11 C's form (ED-265, ED-266): (1) every source hears Relocators; chop-shop chatter and Chop Radio's wall struck; (2) "a chromed NPC asked" dropped, its line bar talk, the patient a regular; (3) docs one kind with candidates, tree, odds, rungs, free-tell sets (never under 4), P4 tells, trigger; Chrome & Co. an A10 line; (4) Gate 31 gets only raids and Doc Trust, adding no channel. Fields 17, 18, 22, 28 follow |
| M-1 | Step up and step down, no wrap; 29.4 rechecked (fields 6, 7.3, 10; ED-267) |
| M-2 | Blows 4 s apart: Limb ends at 24 (2 s: 40); field 10 restated |
| M-3 | 25 Stock jumps, one a second: stall at the 25th (28.8) |
| M-4 | The ninth point is a swap collar (field 9) |
| M-5 | Whole-build sum: 3 + 6 + 3 s, about 13 points (field 15) |
| M-6 | Assumptions stated; hours from Gate 4 D (field 11; ED-270) |
| M-7 | Fitting at Habit 3+ drops Habit to 2; `shakes_cut` acts on the skipped steps' Shakes (7.2; ED-268) |
| M-8 | Reflex booster's trick marked; the jaw reads Gate 6 C.6's bounded form, "survives the first knockout of a match", which Gate 6 L159 itself sets, so no note is owed (corrected in v3 after a2 R-1) (7.2) |
| M-9 | Recorded (fields 3, 24, 27): searches, near-hit (XQ-60), XO-04 per ED-040; XO rows and Gate 6, 8, 10 notes owed, as no other file is edited |
| M-10 | Entered at logging, 9 Dec v2, XG-004's owner included (section C) |
| M-11 | Questions listed with where logged (field 27; ED-274) |
| M-12 | Rows cited; Death Ray pending Gate 22 (field 4; 7.10) |
| M-13 | Ruled (7.11; ED-271) |
| M-14 | Ruled (7.13; ED-272) |
| M-15 | Minute one on the chop-doc route; Gate 5 T5 linked (fields 8, 14, 22) |
| M-16 | All eight ruled (6, 7.2, 7.4, 7.7, 7.8, 7.10; ED-269, ED-273) |
| O-2, O-3 | SKL; 8 to 17 bursts (field 26). O-1 not taken (D-70, D-71) |

---

## Record (author's self-check)

Version 2, after critic report a1 (REVISE).

| Criterion | Where met | Note |
| --- | --- | --- |
| **S1** | Fields 1 to 29 in order; field 20 "none" with its reason | Met |
| **S2** | 7.2 to 7.13; field 26 | M-1, M-2, M-7, M-13, M-14, M-16 ruled. Uptime figures are placeholders (D-48); EMP and Tangerine Screen times are Gate 27's |
| **S3** | Section C | Entered at logging, 9 Dec v2 |
| **S4** | Fields 28, 29 | Rechecked: 28.8 (4n + 2), 29.1 (Load 26.0, Rejection 13), 29.4 (24.0 + 2.0), 29.5 (ends at 24), 29.6 (2 m to the edge), 29.7 (112 of 115) |
| C0 (a) | Fields 8 to 16, 23 | Minute one at a chop-doc (M-15) |
| C0 (b) | Gates 5 T5, 7 C5, 9 F7, 11 (field 19); ED-118, ED-124 | R-1 fixed: only hearings Gate 11 gives |
| C0 (c) | Fields 4, 23 (rows 97, 108, 123, 131, 132, 143); 7.10 | Rows pending (R-9); Death Ray pending Gate 22 |
| C0 (d) | F001 to F005, F091 to F094, F139; Gate 4 C, D, J; Gate 6 G | Fields 9, 11, 15, 28 redone |
| C0 (e) | Field 24, ED-243 | Searches owed; near-hit XQ-60; XQ-48 pending |
| C0 (f), (k) | Field 24 | Met |
| C0 (g) | Field 3: every Fix of SB-049, 050, 052, 057, 059; SB-061; MI-137 | Met |
| C0 (h) | XO-04 (ED-040), XQ-48 to XQ-52, XQ-58 to XQ-60, MI-137 as proposal | Logging: field 27 |
| C0 (i) | Passed Gates 4 to 12; Gate 11 met by field 19 | Story rows pending |
| C0 (j), (l) | Fields 5, 20; field 25 | Met |
| **C1** | Field 8 | Met on the chop-doc route |
| **C2.1, C2.2, C2.4** | Fields 9, 10: five non-stat skills, +24 points | Met on paper |
| **C2.3** | **Not applicable:** no contest; Gate 6's 2-point gap holds in competitions | Shown anyway: +24 against at most about 13 |

**Left open:** XO-04's veto; XQ-48 to 52, 58 to 60; Gate 3's searches; notes at Gates 6, 8, 10 and field 27's logging lines; Gate 27's EMP numbers; Gate 31's servicing prices and raids.

## Version 3 (9 Dec 23:40Z) and parking

Attempt 2 (`reviews/gate-29/findings_a2.md`) was REVISE with one Required finding: 7.2's steel jaw trick had been changed in version 2 to "cannot be knocked out", which removes a loss condition and breaks passed Gate 6 C.6 (L159) and G (L384). Version 3 restores Gate 6's bounded form, "survives the first knockout of a match", in 7.2 and corrects the Fixes table's M-8 line (fix items 1 and 2); the other four tricks are unchanged (item 3). Nothing else changed; a2's minors M-1 to M-11 and optionals go to the ledger (XF-640, XF-641).

**Parked (ED-286).** Under michael's cost rules a gate gets at most two critic passes; a2 was the second. Gate 29 is therefore not passed and is parked as backlog (XF-642) with version 3 ready for one critic pass when the backlog is worked. Gates 30, 31 and 34 need Gate 29 passed before they can be reviewed (roadmap Needs).
