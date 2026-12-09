# Gate 6 (Stats, Kit Rating and the skill-versus-gear rule), version 2: findings of critic a2

Saved by the author from the critic's final report (fresh general-purpose session, Opus 5.5, max effort; 8 Dec 2026, about 43 minutes, 129 tool calls). Wording condensed where marked; findings, evidence and fix requirements kept in full.

## 1. Verdict

**REVISE.** Version 2 fixes most of attempt 1: racing is rebuilt on fitted parts (a1 R-1 fixed); crew training and Citizen Strike have graded slots (a1 R-4 fixed); the war-rig, chrome and shoe ladders agree with Gate 4 (a1 R-3 fixed for the items it named); every headline number recomputes exactly. Three faults hold the gate: R-1 (Citizen Strike host ladder against F040), R-2 (the trick rule bounds count, not worth, and is free at or below the floor), R-3 (machine games' band checked on the plain mean lets the in-bracket gap reach about 3.1 points). Each fix is small. 15 minor findings.

## 2. Acceptance criteria

- **(1) Every game has its stat list and KR formula: met.** D.1 to D.9 cover C.8's table; weights sum to 1 and every rating's slot points to 100 (Clutch fed by the jersey alone, as stated). Player, crew, gear, wear and repair modelled. Small gaps M-1, M-11.
- **(2) Worked example: met.** H recomputes: 1.71%, 14.2%, 38.9%, 53.7%; one ladder down 50%; base-9 Real Deals 0.95%; best-of-5 0.0049% (about 1 in 20,400); $13.2M crew = 26.4 h at A07 S2, 6.6 h at S3. In street brackets a stock entrant may carry a trick of unbounded worth at no cost (R-2).
- **(3) Changes to C.8 marked: met.** The band is the one change, marked in F and ED-113 with a veto fallback. Racing no longer changes C.8 or C.11. Fallback gap M-9.
- **(4) Ranges: partly met.** G gives grade shares, spread, price within a grade, repair and wear bounds, unique kit, sponsor parts, keys, two price families. Not met: a trick's worth has no range and a trick is free at or below the floor (R-2); machine builds escape the band on single ratings (R-3); one ladder contradicts Gate 4 (R-1).

**Attempt 1's required findings.** R-1 fixed (stock car KR 0; base from stock PI; brackets on the build; stock JDM-30 in T5 is 5 against 19 to 20). R-2 partly fixed (one rule for non-point effects; chrome replaces a named slot in Concrete Jam, dojos, safari; not fixed: worth and cost, R-2; Citizen Strike chrome slot, M-1). R-3 fixed for the items named (new contradiction R-1; band ends M-3). R-4 fixed (prices are R-1). Minor fixes present; M-10 on the ledger.

**C0.** (a) Met as far as it applies; no Era sentence (M-15). (b) Not met for F040 (R-1); story canon, Rachel's rulings (C.5, C.6, C.8, C.9, C.11, C.13, C.14, XD-07) and map ideas hold; MI-085 unmapped (M-14); GDD tensions M-2, M-5, M-7. (c) Met in substance. (d) Not met: R-1, R-3, M-3; everything else recomputes (C.3, C.4, C.5's about 20%, H, the bot ladder, $4.4M and $13.2M, every price against Gate 4's text and workbook). (e) Met. (f) Met; no content hesitation. (g) Met. (h) Met. (j) Not applicable. (k) Met. (l) Met. (i) Gates 1, 2, 3 and 5 stand; Gate 4 stands but Gate 6 contradicts F040 (R-1); sources current.

## 3. Required corrections

**R-1. Citizen Strike's host ladder contradicts Gate 4's F040, and the gate misreads what F040 prices.** F040 is "Citizen Strike whale rig (Flesh Auction hosts) | $1M to $15M | per rig"; F050 is the operator rig, $600k each; GDD section 8: "Whales drop $1M–$15M at the Flesh Auction for ex-SWAT triathletes, $600k operator rigs". Gate 6 reads F040 as host plus operator rig and prices hosts $250k to $12M; even on its own reading the G1 pair ($400k) is below F040's $1M floor; on Gate 4's reading G1 and the lower G2 band fall below it. One item has two prices (R-10, C0 d). A fix must show: F040 read as the host at $1M to $15M and F050 as the operator rig; every host grade inside $1M to $15M (or a recorded source for cheaper hosts, logged and passed to Gate 92); the operator rig's other grades recorded as new prices for Gate 92; D.9, G and H restated (G5 host and rig alone are KR 60; KR 100 needs charges on top), and the KR-30 "buying smarter" example repriced.

**R-2. The trick rule limits how many tricks a competitor carries, not what a trick is worth, and it costs nothing at or below a bracket's floor.** Bands are 20 KR wide, so "capped 20 KR below the band top" is the floor: an entrant at or below it gives up nothing (H's stock and mid rows, the Granny). Nothing bounds what the trick does ("cannot be knocked out", "revive once", flawless aim, knockdown immunity, moon-gravity leaps). Street brackets are a large share of the ladder. In machine games a gear-bonus cap cannot apply (C.2). So: "a trade, not a stack" is false at or below the floor; C.5, F and H's stock figures are computed without tricks; field 15 cannot convert a street bracket's top kit; G gives Gates 29 to 34 and 80 no limit; a trick-carrying item is strictly better at the same price for a below-floor user. A fix must show (1) a bound on a trick's worth on the gate's scale, in G's tricks row, with named exceptions and reasons (such as Citizen Strike's oddballs); (2) what a trick costs at or below the floor, or a plain statement that it is free, with C.5, F and H restated for street brackets, including machine games; (3) how field 15 counts a trick for C2.3, and how a trick prices against an item of the same grade and slot without one.

**R-3. In the machine games the band does not hold the in-bracket gap at 2 rating points.** The band is checked on the plain mean KR and parts above it count. Exhaustive search: best weighted gear bonus of a legal build is racing 2.6, 4.88, 7.1, 8.8, 10 at band tops 20 to 100 (balanced 2, 4, 6, 8, 10); bots 2.8, 4.9, 6.7, 8.32, 10; Death Race 6.75, 8.67, 10 at T3 to T5. Example: a T3 car with G5 engine, drivetrain and tyres and G4 suspension is KR 60 but gives +7.1 in d, 3.1 points over a balanced floor build (71.7% at equal skill, not 64.6%). B's per-rating cap would prevent it, but C.2 says a machine's extra cannot be ignored: two rules for Gate 63 and Gates 59 to 62, 66, 67. C2.3 still passes (4 > 3.1); person games unaffected. A fix must show one machine-game rule that keeps the stated gap (for example, the scrutineer checks the d-weighted KR), or the machine gap stated in C.2, C.4, C.5 and I with C2.3 redone; and B's cap sentence saying whether it applies to machine games.

## 4. Minor findings

- **M-1.** Citizen Strike's chrome slot is unnamed though ED-118 admits chrome there; "chrome frame" is not one of SB-009's twelve slots; chrome arms need per-arm points and price. Name the slots or take Citizen Strike out of ED-118.
- **M-2.** ED-118 silently closes the GDD's on-foot Smelter Pit bouts (sections 7 and 8; XG-050); flag for Gate 67 against C.5 and D-80.
- **M-3.** G's 25% bands run past Gate 4's rows at the ladder ends (F006, F090, F041/F042, J8, F001 to F005, F091, F092); clip each band at its row.
- **M-4.** Sticker horsepower has no conversion to points (0.17 points on EUR-25, 37.5 on MOT-07); say stickers count inside the engine part's grade share.
- **M-5.** Racing: no mechanism for the Tier 1 base cap on a machine; which check C.11's acceptance makes (class or KR; GDD puts Apex hypercars in Tier 1); the PI-999 readout cannot move.
- **M-6.** C.9's "prices scale with the car" replaced by a flat ladder with no recorded reason.
- **M-7.** The GDD's Granny draft carries three tricks (Meemaw's traits, the Flintlock, the skillet) against the one-trick rule.
- **M-8.** The Shoe-Shine Throne restores a G5 competition pair for $500, removing the shoe sink; say whether it takes competition shoes.
- **M-9.** The veto fallback lets full kits farm low brackets (C.13); keep a refusal above a bracket's range.
- **M-10.** Wording: C.4's "3.5 to 14" and "cannot beat" (a stock T2 entry wins 26% to 35% against lower-tier AI); E's "a fifth" is condition, not points; boss base 8 above the T1 and T2 caps; no 99-OVR mapping.
- **M-11.** Missing "one rating point" definitions (bowling Speed, Slide; darts Release; Death Race Ram, Ammo; bots Push, Control, Reliability; dojo Grapple, Footwork; safari Reach, Steadiness, Tracking, Haul; skate Grind, Flip, Air, Style; Citizen Strike Mobility, Firepower, Revives, Support); the Death Race rig's base; D.2's KR not B's mean; ammo racks durable vs consumable ammo.
- **M-12.** Unspent Citizen Strike charges are durable KR with no wear.
- **M-13.** SB-036's makers' stat roles must live on competition models under ED-120.
- **M-14.** MI-085's three tiers and graduation are not mapped onto the five bands (Gate 67).
- **M-15.** ED-114 ("3 to 5") and ED-115 ("matching T12's tiers") log text is stale; the model has no Era sentence.

## 5. Optional suggestions

O-1 keep an open Granny lobby so the GDD's broke-player-against-Gill joke lands; O-2 add a street-bracket line to H once R-2 is bounded; O-3 a provisional street or sanctioned split per bracket; O-4 print the scrutineer's d-weighted KR on the kit card; O-5 the roadmap's critic A credit should be critic B.

## 6. What the critic read

Read in full: the brief, Gate 6 v2, attempt 1's findings, the roadmap's C0, K1 to K4 and Gate 6 entry, Appendix C v2.12 C.5, C.6, C.8, C.9, C.10, C.11, C.14, Gate 4's F rows, A01 to A17, the big-purchase table, J8, I6 and the store-new cap. In part: the program, the decisions log, the conflict register, Appendix D v1, the idea ledger, Gates 1, 2, 3 and 5, Gate 4's workbook, roster v3 (108 street cars), GDD v2.12 sections 5, 7 and 8, the map idea ledger. Own scripts for every formula and money figure, slot sums, an exhaustive grade search (racing, bots) and a local search (Death Race), and sticker hp. Not read: Gate 3 in full, DOC-04 and story canon files, the map gates, Gate 4's simulation, other review files, Gate 6 v1, the roster's revision history.

---

Verdict: REVISE. R-1 Citizen Strike host ladder vs F040; R-2 trick worth unbounded and free at or below the floor; R-3 machine-game gap about 3.1 points. M-1 to M-15 as listed.
