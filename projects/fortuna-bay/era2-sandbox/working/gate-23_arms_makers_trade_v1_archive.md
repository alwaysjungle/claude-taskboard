# Gate 23: Arms makers and the arms trade (version 1)

> **Placeholders (program R-10).** Every price, markup, fee, fine, cut, wait, weight, stock count, chance, star and percentage in this gate is a tuning placeholder, marked once here. Each figure is still consistent: one price per item everywhere (no row price in Gates 13 to 22 moves), every share sits inside Gate 4's economy (F080, F081, I1, I6, I8 and section B's cash rules), and the coverage, store and name tables in B and C are checked by script against the row tables of Gates 13 to 22.

**Owns.** The arms houses: eleven makers, their lines, price spans, F081 marks, faction loyalties, looks and voices (A). The `maker` value of every row of Gates 13 to 22 (Gate 10 B2; cross-system row XL-079), with a reason where a row has none (B). The `store` value of every row its gate left as PENDING:G23 (B). The model-name rule for every house pattern (C). The arms trade: the counters, the black-market door, the fences, the deliveries to steal, papers, frisks and legality (D). Rachel's XD-10 part that the roadmap gives this gate: which arms sell on the shadow web store and which stay at the counter, and the crates delivered to a base (E). The homes of every store, counter, fence and keeper the catalogue gates named for Gate 23 (D10).

**Does not own.** Any row's price, stats, carry, source or `sold_where` (Gates 13 to 22; nothing here changes one). The shadow web store's whole spec: listings, flash auctions, seller reputation and scams, delivery routes and crate size by base size (Gate 89, ED-231; Gate 11 D4, ED-195). Web markups (Gate 92; the figure in E is a working figure). Heat, stings, checkpoints and intercepted crates as systems (Gate 45; the figures in D8 are working figures for it). Venue door pat-downs (Gates 43 and 46, using D7's table; XC-13). Legal and illegal builds (SB-003's Legality, Gate 24). Finishes and provenance value (Gate 25; SB-004, SB-069). Heist sites and their layouts (Gate 44). The Alibi's bartender's board, minibar and S-rank armourer as places (Gate 46). The Quarry Lodge (Gate 47, ED-378). Sites on the map (the map thread, XQ-98).

**Read for this gate (10 December 2026, branch era2-program):** `01_roadmap.md` (C0, entry 23); `00_program.md` R-4, R-5, R-8, R-9, R-10; this gate's brief (`working/author_brief_g23.md`); Gates 13 (v4, parked), 14, 15, 16, 17, 18 (v3, parked), 19, 20, 21 and 22 (in review), every row table and field map, with the critic reports in `reviews/gate-13` to `reviews/gate-22` (Gate 13 a1 and a2 R-1; Gate 14 a1 M-1 to M-18; Gate 18 a2 R-1; Gate 19 and 20 a1 minors); Gate 3 A2, A5, C1 to C3, D (XO-12, XO-25), E1, E2; Gate 4 B, F001 to F005, F039, F044, F080 to F083, I1 to I14, A01, J8; Gate 5 T5, T17, D (the closed act table); Gate 6 C.6, D.7, D.9, E, G; Gate 7 D1, D2; Gate 8 A4, B3, C; Gate 9 A2, A3, D4; Gate 10 A1 to A3, B1 to B4, E1 to E4; Gate 11 D4; Gate 12 C (XG-082, XG-087, XG-092, XG-147) and G (GP-06, GP-16); `04_decisions_log.md` (ED-060, ED-097, ED-106, ED-132, ED-187, ED-195, ED-231, ED-316, ED-333, ED-352, ED-360, ED-364, ED-367, ED-370, ED-372, ED-374, ED-391, ED-395 to ED-398, ED-410, ED-417); `CROSS_THREAD_QUESTIONS.md` (XQ-71, XQ-75, XQ-78 to XQ-80, XQ-89, XQ-90, XQ-92, XQ-94, XQ-96); `working/sandbox_idea_ledger.md` (SB-002, SB-064, SB-067, SB-068, SB-069 with every critic line); `working/session2_context.md`; Appendix D (SB-001, SB-002); Gate 1 E and its session-5 addendum; Gate 2's addendum (MI-121's find rule, pending Rachel); the map idea ledger (MI-006, MI-077, MI-121 with their critics' lines); `working/conflict_register.md`; the vehicle roster v3 (all sheets, for the clash check); GDD v2.12 (pdftotext: Sections 4 to 10 and Appendix C.6, C.8, C.10, C.12, C.13, C.14).

---

## A. The houses

Eleven makers stand behind the catalogue. Nine keep an arms counter. Bates Defense Solutions keeps none: its arms reach the player only by theft, the web's Mk. 0 listings and the calibration lab, as Gate 20 has them. Slag Bros Armoury is the Death Race's store (Gate 3 E2) and makes only its own rack fills. A house is a maker and a seller of its own rows; graded, keyed and curio rows keep the stores their gates gave them (the Poacher's Butcher Shop, the Quarry Lodge, Shisa Martial Supply, the Odd Shelf), so a house's name can sit on a row that another store sells.

**Era.** Every house and counter is Era 2 from Day 1 (Gate 8 B3: hobby stores open at Stranger without being found; the police return the same day). Nothing in this gate is shown before Day 1 (Gate 8 A4): no house mark, counter, van or price. Whether the story's grounded weapons (Gate 14 ED-309, "The story's") may carry a house mark in Era 1 is the story thread's call (XQ-99); until it rules they carry none.

**Price span and F081 mark.** Gate 4 F081 maps SB-002's house marks to the C.6 tiers: $ = tier 1 ($25k), $$ = tier 2 ($100k), $$$ = tier 3 ($400k), $$$$ = tier 4 ($1.5M), $$$$$ = tier 5 ($5M). This gate reads a house's mark as the tier of its dearest row (ED-426). No house carries $$$$$, because no row of Gates 13 to 22 reaches $5M (the dearest is Tallis & Bramwell's TB-H116 at $4.95M). A house whose dearest row is under $25k carries no mark. The street ladder is Gate 14's (ED-302): S1 $1 to $499, S2 $500 to $1,999, S3 $2,000 to $7,999, S4 $8,000 to $18,749; anything from $18,750 up sits on the ladder its own gate names (Gate 6 G's grades, the H bands of ED-360 and ED-372, Gate 20's PV and Gate 21's FV ladders). No new band is written here, so no floor can meet another band's ceiling.

| House (mark on the code) | Gate 3 | Families (rows) | Price span; F081 mark; street steps | Faction loyalty | Look (one line) | Voice (one line) |
| --- | --- | --- | --- | --- | --- | --- |
| **Tallis & Bramwell, Gunmakers** (TB) | E1: changed from Kestrel & Bramwell, cleared | BOW 4, HGN 6, RFL 9, HVY 10, EXP 5 (34) | $1,500 to $4.95M; $$$$; S2 to S4 and above | None. It sells to whoever can pay; its book is the Cliffs' collectors and safari clients | Blued steel, colour-hardened actions, walnut and scroll engraving, each gun in a fitted oak case lined in green baize | A fitting-room hush: prices are written on a card, never said aloud |
| **Ostvald Werke** (OW) | E1: cleared | HGN 12, RFL 7, HVY 10, EXP 9, LSL 14, PRO 16 (68) | $35 to $1.93M; $$$$; S1 to S4 and above | BlackStone Asset Group and the F.B.P.D. (issue stock; their officers and guards drop OW less-lethal rows, Gate 19) | Matte grey phosphate and polymer, stencilled serials, plain card boxes with a parts list on the lid | Procurement deadpan: every sale is a form, every gun a spec sheet |
| **Krasny Kuznets** ("Red Smith") (KK) | Gate 3 XO-12's proposed rename of SB-002's Krasny Molot; screened here (Record, Criterion 2) | MEL 2, HGN 4, RFL 8, HVY 9, EXP 31 (54) | $70 to $142,000; $$; S1 to S4 and above | The Volkov Bratva ("running heavy arms and freighters", GDD faction list) | Stamped sheet steel, laminated stocks, wooden crates stencilled with a red hammer-and-tongs smith's mark, grease paper inside | A dockside salesman reading the manifest aloud and counting the cash twice |
| **Calavera Armas** (CA) | E1: cleared | HGN 10, RFL 2, HVY 1 (13) | $1,700 to $1.2M; $$$; S2 to S4 and above | Cártel del Eclipse; Las Tóxicas (their "dual gold" pistols are CA-R010) | Gold and nickel plate, marigold-and-skull scrollwork, pearl-white grips, velvet presentation boxes | A jeweller's showroom patter: "for the occasion" |
| **Tsurugi Kōsaku** (TK) | E1: cleared | MEL 12, BOW 1, RFL 5, HVY 1 (19) | $85 to $4.6M; $$$$; S1 to S4 and above | The Kuro-Kai Syndicate ("blade precision", GDD faction list) | Folded-steel blades with a visible grain, black lacquer, silk-cord wraps; long guns in milled matte black | Few words; every piece ranked by the smith's grade stamped on the tang or receiver |
| **Golden Carp Arsenal** (GC) | E1: cleared | MEL 7, BOW 1, HGN 1, EXP 2, LSL 2 (13) | $45 to $47,000; $; S1 to S4 and above | The Red Lotus Triads ("meat-cleaver alley brawls", "firework smuggling") | Red lacquer, brass fittings, carp-scale engraving, fireworks in red paper | A festival-market barker; every sale wrapped in red paper |
| **Liberty Hollow Firearms Co.** (LH) | E1: cleared | MEL 7, BOW 12, HGN 15, RFL 15, HVY 14, EXP 2, LSL 7, HNT.CAP 13, PRO 4 (89) | $80 to $1.61M; $$$$; S1 to S4 and above | The Boomers (their 1940s service rifles in the GDD's Section 8: LH-R051) and the Trailer Park | Walnut, brass and blued steel, a hand-stamped hollow-tree logo on the receiver | A county-fair salesman with a story about somebody's grandfather for every gun |
| **Bates Defense Solutions** (BD) | E1: cleared (Bates is canon) | PRO 32 (32) | $33,900 to $3.58M; $$$$; above S4 only | Bates's own security (in-house robotic deterrence: "Bates never calls F.B.P.D. when robbed", GDD). No counter, no gang | White composite housings stencilled with test numbers, a serial screen on the stock | A product launch read over terms-of-service small print |
| **Pell & Quarrel, Period Arms** (PQ) | New; screened here (Record, Criterion 2) | MEL 39, BOW 19 (58) | $75 to $4.4M; $$$$; S1 to S4 and above | The LARPers (they buy PQ's reproductions; their own sharpened prop broadsword stays a prop of no house, MEL.0066) | Hand-forged reproductions, leather and linen wraps, a museum-style card tied to each piece with its period | Re-enactor pedantry about the century of every rivet |
| **Copperbend Tool & Powder Co.** (CB) | New; screened here (Record, Criterion 2) | EXP 3, LSL 11 (14) | $78 to $4,650; no mark; S1 to S3 | None (a hardware trade; the Copper Tweakers steal from it, which is its owner's job, D4) | Orange-painted handles, copper rivets, stick charges in paper inside slatted wooden boxes | Hardware-counter plainness: "measure twice" |
| **Slag Bros Armoury** (SL) | E2: cleared | EXP 4 (the RF rack fills) | $5,150 to $14,600; no mark; S3 to S4 | The Cradle Death Race (its store) | As Gate 18's RF rows: welded racks, hand-painted serials | Uncle Slag's: cash upfront, no credit (ED-361) |

**The houses' trade facts (ED-316's same-price rule, read for counters; ED-430).** Most street price steps hold rows of several houses (S1: OW, KK, TK, GC, LH, PQ, CB; S2: TB, OW, KK, CA, TK, GC, LH, PQ, CB; S3: all nine counters and SL; S4: all but CB, with SL). Rows of different houses at one step are different weapons whose card rules belong to their own gates; what the house adds is how it trades. Each counter wins exactly two of five fixed trade facts and gives up the other three, and no two counters hold the same pair, so no counter dominates another (a counter that dominated would need a third win). The facts never touch a row's card, price or rank door.

| Counter | Stock | Black-market door (D2) | Made to order | Frisk look (D7) | Hours | Wins | Gives up |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Tallis & Bramwell | Thin | No | **Yes** | Marked | **All hours** (by appointment) | Made to order; all hours | Thin stock; no black-market door; Marked |
| Ostvald Werke | **Deep** | No | No | **Plain** | Day | Deep; Plain | No door; no orders; day only |
| Krasny Kuznets (the truck) | Thin | **Yes** | No | **Plain** | Night | Door; Plain | Thin; no orders; night only |
| Calavera Armas | Thin | **Yes** | **Yes** | Marked | Night | Door; made to order | Thin; Marked; night only |
| Tsurugi Kōsaku | Thin | No | **Yes** | **Plain** | Day | Made to order; Plain | Thin; no door; day only |
| Golden Carp Arsenal | **Deep** | **Yes** | No | Marked | Night | Deep; door | No orders; Marked; night only |
| Liberty Hollow | **Deep** | No | **Yes** | Marked | Day | Deep; made to order | No door; Marked; day only |
| Pell & Quarrel | Thin | **Yes** | No | Marked | **All hours** | Door; all hours | Thin; no orders; Marked |
| Copperbend (hardware counter) | Thin | No | No | **Plain** | **All hours** | Plain; all hours | Thin; no door; no orders |

What each fact means, in numbers:
- **Stock.** Deep: three of each row the player's rank opens, restocked every in-game day at 6 AM by the house van (D9). Thin: one of each, restocked every second in-game day. A sold-out row waits for the restock (or an order, where the house takes orders).
- **Made to order.** Any of the house's rows that its counter sells, ordered at the counter, paid in full, ready to collect there in 2 in-game days. No surcharge; the rank door still applies.
- **Black-market door.** D2's door, from the first plot.
- **Frisk look.** Marked pieces (engraving, plating, lacquer, period work, a big stamped logo) add 10 points to D7's frisk odds in the pocket and holster-and-belt places. Plain pieces add nothing. The look follows the maker, wherever the row was bought.
- **Hours.** Day 8 AM to 8 PM; Night 8 PM to 8 AM; All hours. A closed counter can still be burgled (D5).

---

## B. Maker assignment (acceptance 1; XL-079)

**How to read the table.** Families are Gate 10 A2's, in the order their gates are numbered; HNT.CAP is Gate 19's second family. "Serials" lists ranges of written serials: a range covers every serial written in that family between its two ends (unwritten serials are gaps that hold nothing; Gate 10 A1). The `maker` value is the house's full name from A. A row with no maker carries `maker` NONE and its reason code in `notes` ("maker: R4, faction-built"). Gates 13 (v4) and 18 (v3) are parked; their rows are assigned from those versions, and any row their next versions add takes its house from the same sub-family's line in this table (the nearest house row of its sub-family; Gate 28 checks).

**Reasons for no maker (ED-427).** Checked in this order; the first that fits is the row's reason:
- **R6, lore maker (a legend).** Gate 22's legends: their makers are characters in each chain, not houses, and no counter sells a legend (Gate 22 C; Gate 11's working rule).
- **R4, faction-built.** Gate 21's faction lines (FK, keyed and unkeyed) and the Lab Coat Cabal's nitrogen cannon key (EXP.0091): each faction builds its own (SB-067); stolen ones are Unkeyed, not re-made by a house.
- **R5, rig-built or scavenged.** Death Race rig weapons (Gate 18 RW, Gate 21 RW; built on the rig, Gate 66) and the scavenged vehicle weapon EXP.0112.
- **R3, issued kit or a prize.** Rows handed out or won as one object: the 1776 Flintlock and the Golden Flintlock (BOW.0088, 0089), the Citizen Strike skillets (MEL.0067, 0076), the duelling society's sabres (MEL.0072, 0073), Gate 15's prize pair and reward (HGN.0045, 0046), Gill Bates's own (FAC.0061).
- **R7, a GDD gadget or prop of no house.** The Crow-arang (MEL.0065) and the LARPers' sharpened prop broadsword (MEL.0066).
- **R2, an antique of no house.** Curios and antiques older than any house's line, sold by the Odd Shelf or the Poacher's as single pieces (MEL.0055 to 0057, BOW curios and the pneumatic pair, LSL.0091 and 0092).
- **R1, handmade, found or an everyday object.** Slings and stones, the handmade atlatl and dart rows, improvised and prison-made weapons, and the everyday objects of Gate 19 (PP): no house makes a chair, a pool cue or a traffic cone into a line.

| Family (gate) | Maker or reason | Serials | Rows | Sub-families |
| --- | --- | --- | --- | --- |
| WPN.MEL (13) | Krasny Kuznets (KK) | 0011 to 0012 | 2 | hand weapons |
| WPN.MEL (13) | Tsurugi Kōsaku (TK) | 0010, 0022 to 0025, 0036, 0041, 0046, 0048, 0054, 0059 to 0060 | 12 | chain and flexible, clubs and bats, knives and daggers, martial-arts weapons, polearms and staves, swords |
| WPN.MEL (13) | Golden Carp Arsenal (GC) | 0005, 0017, 0028, 0047, 0051, 0061 to 0062 | 7 | chain and flexible, knives and daggers, martial-arts weapons, polearms and staves, swords |
| WPN.MEL (13) | Liberty Hollow (LH) | 0004, 0006 to 0007, 0015, 0033 to 0034, 0050 | 7 | chain and flexible, clubs and bats, knives and daggers, swords |
| WPN.MEL (13) | Pell & Quarrel (PQ) | 0001 to 0003, 0008 to 0009, 0013 to 0014, 0016, 0018 to 0021, 0026 to 0027, 0029 to 0032, 0035, 0037 to 0040, 0042 to 0045, 0049, 0052 to 0053, 0058, 0063 to 0064, 0068 to 0071, 0074 to 0075 | 39 | axes, chain and flexible, clubs and bats, hand weapons, knives and daggers, maces and hammers, martial-arts weapons, polearms and staves, primitive, shields, short swords, swords |
| WPN.MEL (13) | NONE: R2 antique of no house | 0055 to 0057 | 3 | chain and flexible |
| WPN.MEL (13) | NONE: R3 issued kit or prize | 0067, 0072 to 0073, 0076 | 4 | GDD and society |
| WPN.MEL (13) | NONE: R7 a GDD gadget or prop | 0065 to 0066 | 2 | GDD and society |
| WPN.BOW (14) | Tallis & Bramwell (TB) | 0082, 0094 to 0096 | 4 | CB, FL |
| WPN.BOW (14) | Tsurugi Kōsaku (TK) | 0032 | 1 | TH |
| WPN.BOW (14) | Golden Carp Arsenal (GC) | 0062 | 1 | XB |
| WPN.BOW (14) | Liberty Hollow (LH) | 0031, 0033, 0037, 0053, 0055 to 0057, 0061, 0064, 0091 to 0093 | 12 | BW, CB, TH, XB |
| WPN.BOW (14) | Pell & Quarrel (PQ) | 0021, 0034 to 0036, 0038, 0051 to 0052, 0054, 0058, 0063, 0066 to 0081, 0083 to 0086 | 19 | BG, BW, FL, ML, TH, XB |
| WPN.BOW (14) | NONE: R1 handmade or found | 0001 to 0004, 0011 | 5 | AT, SL |
| WPN.BOW (14) | NONE: R2 antique of no house | 0005 to 0006, 0012, 0022, 0039, 0101 to 0102 | 7 | AT, BG, PN, SL, TH |
| WPN.BOW (14) | NONE: R3 issued kit or prize | 0088 to 0089 | 2 | FL |
| WPN.HGN (15) | Tallis & Bramwell (TB) | 0035 to 0036, 0040 to 0043 | 6 | DS |
| WPN.HGN (15) | Ostvald Werke (OW) | 0010 to 0011, 0037, 0051, 0054, 0056 to 0058, 0060 to 0061, 0082 to 0083 | 12 | DS, RV, SA, SX |
| WPN.HGN (15) | Krasny Kuznets (KK) | 0053, 0081, 0092 to 0093 | 4 | MP, SA, SX |
| WPN.HGN (15) | Calavera Armas (CA) | 0012 to 0024, 0059, 0062, 0084 to 0091, 0094 | 10 | MP, RV, SA, SX |
| WPN.HGN (15) | Golden Carp Arsenal (GC) | 0063 | 1 | SA |
| WPN.HGN (15) | Liberty Hollow (LH) | 0001 to 0009, 0031 to 0034, 0052, 0055 | 15 | DS, RV, SA |
| WPN.HGN (15) | NONE: R3 issued kit or prize | 0045 to 0046 | 2 | DS |
| WPN.RFL (16) | Tallis & Bramwell (TB) | 0034 to 0042 | 9 | BL |
| WPN.RFL (16) | Ostvald Werke (OW) | 0007 to 0008, 0032, 0064 to 0065, 0073, 0082 | 7 | AR, BL, CB, DM, SM |
| WPN.RFL (16) | Krasny Kuznets (KK) | 0002 to 0004, 0011, 0031, 0061 to 0062, 0081 | 8 | AR, BL, DM, SM |
| WPN.RFL (16) | Calavera Armas (CA) | 0005, 0010 | 2 | SM |
| WPN.RFL (16) | Tsurugi Kōsaku (TK) | 0006, 0074, 0083 to 0085 | 5 | CB, DM, SM |
| WPN.RFL (16) | Liberty Hollow (LH) | 0001, 0021 to 0025, 0033, 0051 to 0055, 0063, 0071 to 0072 | 15 | AR, BL, BR, CB, LV, SM |
| WPN.HVY (17) | Tallis & Bramwell (TB) | 0024 to 0026, 0061, 0114 to 0123 | 10 | AM, BK, EL, PT |
| WPN.HVY (17) | Ostvald Werke (OW) | 0003, 0008, 0043, 0074, 0093, 0102 to 0104, 0112 to 0113 | 10 | AM, HM, LM, PU, SE, SN |
| WPN.HVY (17) | Krasny Kuznets (KK) | 0051, 0053, 0071, 0073, 0082 to 0083, 0092, 0101, 0111 | 9 | AM, DR, HM, LM, MM, SN |
| WPN.HVY (17) | Calavera Armas (CA) | 0052 | 1 | DR |
| WPN.HVY (17) | Tsurugi Kōsaku (TK) | 0105 | 1 | SN |
| WPN.HVY (17) | Liberty Hollow (LH) | 0001 to 0002, 0004 to 0007, 0021 to 0023, 0041 to 0042, 0072, 0081, 0091 | 14 | BK, HM, LM, MM, PU, SE |
| WPN.EXP (18) | Tallis & Bramwell (TB) | 0083 to 0085, 0104 to 0105 | 5 | HG, MT |
| WPN.EXP (18) | Ostvald Werke (OW) | 0002, 0004, 0011 to 0013, 0015, 0057 to 0058, 0073 | 9 | DC, GL, GR, RL |
| WPN.EXP (18) | Krasny Kuznets (KK) | 0001, 0003, 0005, 0014, 0021 to 0042, 0051 to 0055, 0059, 0061 to 0065, 0072, 0074, 0101 to 0103, 0111, 0113 to 0114 | 31 | DC, FL, GL, GR, MN, MO, MT, RC, RL, VW |
| WPN.EXP (18) | Golden Carp Arsenal (GC) | 0043, 0056 | 2 | FL, GR |
| WPN.EXP (18) | Liberty Hollow (LH) | 0081 to 0082 | 2 | HG |
| WPN.EXP (18) | Copperbend (CB) | 0071, 0075, 0077 | 3 | DC |
| WPN.EXP (18) | Slag Bros Armoury (SL) | 0131 to 0134 | 4 | RF |
| WPN.EXP (18) | NONE: R1 handmade or found | 0060, 0076 | 2 | DC, GR |
| WPN.EXP (18) | NONE: R4 faction-built | 0091 | 1 | NC |
| WPN.EXP (18) | NONE: R5 rig-built or scavenged | 0112, 0121 to 0127 | 8 | RW, VW |
| WPN.LSL (19) | Ostvald Werke (OW) | 0001 to 0032 | 14 | BT, IR, KI, SG |
| WPN.LSL (19) | Golden Carp Arsenal (GC) | 0061 to 0062 | 2 | FG |
| WPN.LSL (19) | Liberty Hollow (LH) | 0041 to 0054 | 7 | DG, NL |
| WPN.LSL (19) | Copperbend (CB) | 0071 to 0082 | 11 | TL |
| WPN.LSL (19) | NONE: R1 handmade or found | 0101 to 0129 | 16 | EP, PR |
| WPN.LSL (19) | NONE: R2 antique of no house | 0091 to 0092 | 2 | TL |
| HNT.CAP (19) | Liberty Hollow (LH) | 0001 to 0023 | 13 | CN, KN, SD |
| WPN.PRO (20) | Ostvald Werke (OW) | 0011 to 0034, 0061 to 0064 | 16 | CL, FL, SN, SR |
| WPN.PRO (20) | Liberty Hollow (LH) | 0001 to 0004 | 4 | RB |
| WPN.PRO (20) | Bates Defense Solutions (BD) | 0041 to 0058, 0071 to 0094 | 32 | AD, DE, EM, EX, GD |
| WPN.FAC (21) | NONE: R3 issued kit or prize | 0061 | 1 | RK |
| WPN.FAC (21) | NONE: R4 faction-built | 0001 to 0055 | 30 | BL, BM, CR, DS, GV, SK |
| WPN.FAC (21) | NONE: R5 rig-built or scavenged | 0071 to 0077 | 7 | RW |
| WPN.LEG (22) | NONE: R6 lore maker | 0001 to 0033 | 14 | LB, LH, LP, LT |

Totals: 504 rows. 398 have a maker (TB 34, OW 68, KK 54, CA 13, TK 19, GC 13, LH 89, BD 32, PQ 58, CB 14, SL 4); 106 have a reason (R1 23, R2 12, R3 9, R4 31, R5 15, R6 14, R7 2).

**Store values for rows left PENDING:G23 (ED-429).** Every row whose gate wrote `store` PENDING:G23 (Gate 13's AC rows; Gate 14's ST rows but 0001 and 0101; Gates 15 and 17's ST rows; Gate 16's ST and XS rows; Gate 18's ST, OR, MT and VW rows but 0076 and 0112; Gate 19's ST, ML and OR rows but the nets and dart guns, with TL rows at "a hardware counter") takes its maker's counter. The five handmade rows sold at a counter (BOW.0002 to 0004 and 0011, R1) take the Pell & Quarrel counter, which carries local makers' pieces on consignment; EXP.0060 (R1) takes the Krasny Kuznets truck. Every other `store` value stands as its gate wrote it (the Poacher's Butcher Shop, the Quarry Lodge, Shisa Martial Supply, the Odd Shelf, Slag Bros Armoury, the sites of Gates 20 and 21, the calibration lab, the five quartermasters, NONE). 252 rows change, by this table:

| Store value | Rows | Family and serials |
| --- | --- | --- |
| Tallis & Bramwell counter | 10 | BOW 0082; HGN 0035 to 0036; HVY 0024 to 0026, 0061; EXP 0083, 0104 to 0105 |
| Ostvald Werke counter | 52 | HGN 0010 to 0011, 0037, 0051, 0054, 0056 to 0058, 0060 to 0061, 0082 to 0083; RFL 0007 to 0008, 0032, 0064 to 0065, 0073, 0082; HVY 0003, 0008, 0043, 0074, 0093, 0102 to 0104, 0112 to 0113; EXP 0002, 0004, 0011 to 0013, 0015, 0057 to 0058, 0073; LSL 0001 to 0032 |
| Krasny Kuznets truck | 54 | MEL 0011 to 0012; HGN 0053, 0081, 0092 to 0093; RFL 0002 to 0004, 0031, 0061 to 0062, 0081; HVY 0051, 0053, 0071, 0073, 0082 to 0083, 0092, 0101, 0111; EXP 0001, 0003, 0005, 0014, 0021 to 0042, 0051 to 0055, 0059 to 0065, 0072, 0074, 0101 to 0103, 0111, 0113 to 0114 |
| Calavera Armas counter | 8 | HGN 0012, 0059, 0062, 0084 to 0091, 0094; RFL 0005; HVY 0052 |
| Tsurugi Kōsaku counter | 4 | BOW 0032; RFL 0006, 0074; HVY 0105 |
| Golden Carp Arsenal counter | 7 | MEL 0005; BOW 0062; HGN 0063; EXP 0043, 0056; LSL 0061 to 0062 |
| Liberty Hollow counter | 51 | MEL 0004, 0006 to 0007, 0015, 0033 to 0034, 0050; BOW 0031, 0033, 0037, 0061, 0091 to 0093; HGN 0001 to 0009, 0031 to 0034, 0052, 0055; RFL 0001, 0021 to 0022, 0033, 0051 to 0052, 0063, 0071 to 0072; HVY 0001 to 0002, 0004, 0021 to 0023, 0041 to 0042, 0072, 0081, 0091; EXP 0081 to 0082 |
| Pell & Quarrel counter | 52 | MEL 0001 to 0003, 0008 to 0009, 0014, 0016, 0018 to 0021, 0026 to 0027, 0029 to 0032, 0035, 0037 to 0040, 0042 to 0045, 0049, 0063 to 0064, 0068 to 0071, 0074 to 0075; BOW 0002 to 0004, 0011, 0021, 0034 to 0036, 0038, 0051 to 0052, 0071 to 0081, 0083 to 0084 |
| Copperbend hardware counter | 14 | EXP 0071, 0075, 0077; LSL 0071 to 0082 |

The arms counters are C.10 stores on Gate 5's T5 track (XG-082): Stranger, Known (5% off), Regular (10%), Friend of the House (15%), Family (15% and the owner's side job), inside Gate 4 I6's 25% cap. Every rank door the catalogue gates wrote for "the arms counter" now reads "the maker's counter" and stands as written (Gate 16 ED-333, Gate 17 ED-352, Gate 18 ED-364, Gate 19 ED-391, and the Stranger doors of Gates 13 to 15). Rep is per counter, so a player at Regular with Liberty Hollow is still a Stranger at the Krasny Kuznets truck.

---

## C. Model names (acceptance 4)

**Reading (ED-428).** A "pattern" is a row a house makes: each of the 398 rows with a maker gets one model name by rule, and each sub-family a house makes is one naming pattern, with an example below. The 106 reason rows are not house patterns; they keep the names their gates gave them (by kind, or the GDD's own), which Gate 3 A2 allows for weapons ("named by kind ... or by an in-world maker").

**The rule (one per house; ED-428).** A model name is `<house short name> <mark>-<family letter><last three digits of the serial>`. The family letters are: MEL **M**, BOW **A**, HGN **P**, RFL **R**, HVY **H**, EXP **X**, LSL **L**, HNT.CAP **N**, PRO **Q**. The three digits keep a leading zero (LH-P001, not "P1"), so no code reads as a short real model code. Because the mark, family and serial are unique, no two rows share a model name (script: 398 names, 398 distinct). The card shows the model name above the row's own name ("Liberty Hollow LH-R051 · 1940s semi-auto service rifle"); the name is derived from `maker` and `id`, so no new field is needed (Gate 10 may store it at its next version). **Screen fallback:** if Gate 3's C1.1 search (at Gate 28, or when a name first appears in a script) finds a generated code to be a real model code in the arms trade, the code's first digit becomes 9 (LH-R051 becomes LH-R951); no serial of Gates 13 to 22 is above 0134, so the fallback stays unique.

| House | Short name | Mark | Examples |
| --- | --- | --- | --- |
| Tallis & Bramwell, Gunmakers | Tallis & Bramwell | TB | Tallis & Bramwell TB-A082 (cased duelling pistols, pair); TB-P035 (single-shot target pistol, 1900s pattern); TB-H116 (anti-materiel hunting rifle, master grade, G5) |
| Ostvald Werke | Ostvald | OW | Ostvald OW-P010 (eight-shot competition revolver, 1990s pattern); OW-R007 (modern polymer SMG); OW-L001 (pocket contact stun gun) |
| Krasny Kuznets | Kuznets | KK | Kuznets KK-M011 (brass knuckle-duster); KK-R002 (1940s stamped SMG); KK-X051 (segmented fragmentation grenade, 1940s pattern) |
| Calavera Armas | Calavera | CA | Calavera CA-P012 (engraved presentation six-gun, 1870s pattern); CA-R010 (gold-plated micro machine pistols, pair); CA-H052 (revolving-cylinder twelve-shot shotgun, 1980s pattern) |
| Tsurugi Kōsaku | Tsurugi | TK | Tsurugi TK-M010 (tanto); TK-A032 (throwing stars, set of six); TK-R006 (integrally suppressed SMG) |
| Golden Carp Arsenal | Golden Carp | GC | Golden Carp GC-M005 (heavy butcher's cleaver); GC-A062 (repeating crossbow); GC-L061 (brass break-open flare pistol, 1910s pattern) |
| Liberty Hollow Firearms Co. | Liberty Hollow | LH | Liberty Hollow LH-P001 (six-shot service revolver, 1890s pattern); LH-R051 (1940s semi-auto service rifle); LH-N021 (shock-net key, Tier I) |
| Bates Defense Solutions | Bates Defense | BD | Bates Defense BD-Q041 (hand coilgun, Mk. 0); BD-Q071 (heat-beam crowd projector, Mk. 0); BD-Q094 (exoskeleton autocannon, Mk. III) |
| Pell & Quarrel, Period Arms | Pell & Quarrel | PQ | Pell & Quarrel PQ-M001 (knapped flint knife); PQ-A021 (cane blowgun); PQ-A071 (matchlock arquebus) |
| Copperbend Tool & Powder Co. | Copperbend | CB | Copperbend CB-X071 (dynamite, bundle of three); CB-L071 (steel crowbar); CB-L079 (chainsaw) |
| Slag Bros Armoury | Slag Bros | SL | Slag Bros SL-X131 (guided missile rack fill, four) |

**Every pattern, with one model name per house that makes it** (75 patterns; sub-family codes as each gate writes them; script output from D's row names):

| Family | Pattern (sub-family) | Houses | One model name per house (code, then the row's own name) |
| --- | --- | --- | --- |
| WPN.MEL | knives and daggers | PQ, LH, GC, TK | PQ-M001 Knapped flint knife; LH-M004 Folding lock-knife; GC-M005 Heavy butcher's cleaver; TK-M010 Tanto |
| WPN.MEL | primitive | PQ | PQ-M002 Hafted stone axe |
| WPN.MEL | hand weapons | KK, PQ | KK-M011 Brass knuckle-duster; PQ-M013 Katar |
| WPN.MEL | short swords | PQ | PQ-M014 Gladius-pattern short sword |
| WPN.MEL | swords | LH, PQ, GC, TK | LH-M015 Eighteen-inch machete; PQ-M016 Arming sword; GC-M017 Dao; TK-M022 Katana |
| WPN.MEL | axes | PQ | PQ-M030 Kopis |
| WPN.MEL | clubs and bats | LH, PQ, TK | LH-M033 Ash baseball bat; PQ-M035 Blackthorn cudgel; TK-M036 Tetsubo |
| WPN.MEL | maces and hammers | PQ | PQ-M037 Flanged mace |
| WPN.MEL | polearms and staves | TK, PQ, GC | TK-M041 Bo staff; PQ-M042 Leaf-blade spear; GC-M047 Guandao |
| WPN.MEL | chain and flexible | LH, GC, PQ, TK | LH-M050 Braided bullwhip; GC-M051 Steel chain whip; PQ-M052 Urumi; TK-M054 Kusarigama |
| WPN.MEL | martial-arts weapons | PQ, TK, GC | PQ-M058 Rattan escrima sticks, pair; TK-M059 Tonfa, pair; GC-M061 Butterfly swords, pair |
| WPN.MEL | shields | PQ | PQ-M063 Steel buckler |
| WPN.BOW | BG | PQ | PQ-A021 Cane blowgun |
| WPN.BOW | TH | LH, TK, PQ | LH-A031 Throwing knives, set of four; TK-A032 Throwing stars, set of six; PQ-A034 Steel throwing ring |
| WPN.BOW | BW | PQ, LH | PQ-A051 Self bow; LH-A053 Recurve hunting bow, G1 |
| WPN.BOW | XB | LH, GC, PQ | LH-A061 Pistol crossbow; GC-A062 Repeating crossbow; PQ-A063 Windlass crossbow, G2 |
| WPN.BOW | ML | PQ | PQ-A071 Matchlock arquebus |
| WPN.BOW | FL | PQ, TB | PQ-A081 Flintlock pistol; TB-A082 Cased duelling pistols, pair |
| WPN.BOW | CB | LH, TB | LH-A091 Cap-and-ball revolver; TB-A094 Percussion hunting rifle, G3 |
| WPN.HGN | RV | LH, OW, CA | LH-P001 Six-shot service revolver, 1890s pattern; OW-P010 Eight-shot competition revolver, 1990s pattern; CA-P012 Engraved presentation six-gun, 1870s pattern |
| WPN.HGN | DS | LH, TB, OW | LH-P031 Single-shot pocket derringer, 1870s pattern; TB-P035 Single-shot target pistol, 1900s pattern; OW-P037 Fountain-pen gun, 1940s pattern |
| WPN.HGN | SA | OW, LH, KK, CA, GC | OW-P051 Early pocket semi-automatic, 1900s pattern; LH-P052 Single-stack service semi-automatic, 1910s pattern; KK-P053 Wartime single-stack semi-automatic, 1930s pattern; CA-P059 Big-bore gas-operated semi-automatic, 1980s pattern; GC-P063 Matched twin semi-automatics, pair, 1990s pattern |
| WPN.HGN | SX | KK, OW, CA | KK-P081 Stocked select-fire pistol, 1930s pattern; OW-P082 Three-round-burst service pistol, 1970s pattern; CA-P084 Select-fire heavy pistol, 1990s pattern |
| WPN.HGN | MP | CA, KK | CA-P091 Open-bolt compact machine pistol, 1970s pattern; KK-P092 Stamped-sheet machine pistol, 1980s pattern |
| WPN.RFL | SM | LH, KK, CA, TK, OW | LH-R001 1920s drum-fed SMG; KK-R002 1940s stamped SMG; CA-R005 1960s roller-delayed SMG; TK-R006 Integrally suppressed SMG; OW-R007 Modern polymer SMG |
| WPN.RFL | LV | LH | LH-R021 Lever-action pistol-calibre carbine |
| WPN.RFL | BL | KK, OW, LH, TB | KK-R031 Surplus service bolt rifle; OW-R032 Straight-pull bolt rifle; LH-R033 Light sporting bolt rifle; TB-R034 Sporting bolt rifle, G1 |
| WPN.RFL | BR | LH | LH-R051 1940s semi-auto service rifle |
| WPN.RFL | AR | KK, LH, OW | KK-R061 1940s first-generation assault rifle; LH-R063 Light-alloy assault rifle; OW-R064 Bullpup assault rifle |
| WPN.RFL | CB | LH, OW, TK | LH-R071 1940s light carbine; OW-R073 Modern service carbine; TK-R074 Short-barrel carbine |
| WPN.RFL | DM | KK, OW, TK | KK-R081 1960s marksman rifle; OW-R082 Lightweight marksman rifle; TK-R083 Hunting marksman rifle, G3 |
| WPN.HVY | PU | LH, OW | LH-H001 Exposed-hammer pump shotgun, 1890s pattern; OW-H003 Tactical pump shotgun, extended tube, today |
| WPN.HVY | BK | LH, TB | LH-H021 Single-barrel break-action shotgun, 1900s pattern; TB-H024 Over-under field shotgun, 1930s pattern |
| WPN.HVY | SE | LH, OW | LH-H041 Long-recoil semi-automatic shotgun, 1900s pattern; OW-H043 Tactical semi-automatic shotgun, today |
| WPN.HVY | DR | KK, CA | KK-H051 Box-magazine semi-automatic shotgun, 1990s pattern; CA-H052 Revolving-cylinder twelve-shot shotgun, 1980s pattern |
| WPN.HVY | PT | TB | TB-H061 Punt gun |
| WPN.HVY | LM | KK, LH, OW | KK-H071 Pan-fed light machine gun, 1910s pattern; LH-H072 Heavy automatic rifle, 1920s pattern; OW-H074 Squad light machine gun, belt or box, 1980s pattern |
| WPN.HVY | MM | LH, KK | LH-H081 Water-cooled machine gun on tripod, 1910s pattern; KK-H082 High-rate belt-fed machine gun, 1940s pattern |
| WPN.HVY | HM | LH, KK, OW | LH-H091 Hand-cranked revolving-barrel gun, 1870s pattern; KK-H092 Heavy machine gun on tripod, 1930s pattern; OW-H093 Electric six-barrel rotary machine gun, 1960s pattern |
| WPN.HVY | SN | KK, OW, TK | KK-H101 Scoped service sniper rifle, 1940s pattern; OW-H102 Police precision bolt rifle, 1970s pattern; TK-H105 Integrally suppressed precision bolt rifle, today |
| WPN.HVY | AM | KK, OW, TB | KK-H111 Single-shot anti-tank rifle, 1910s pattern; OW-H112 Bolt-action anti-materiel rifle, 1990s pattern; TB-H114 Anti-materiel hunting rifle, G4 |
| WPN.HVY | EL | TB | TB-H121 Elephant double rifle, Tier I key |
| WPN.EXP | RL | KK, OW | KK-X001 Shoulder rocket tube, 1940s pattern; OW-X002 Single-use folding rocket tube, 1960s pattern |
| WPN.EXP | GL | OW, KK | OW-X011 Single-shot break-open grenade launcher, 1960s pattern; KK-X014 Automatic grenade launcher on tripod, 1960s pattern |
| WPN.EXP | RC | KK | KK-X021 Shoulder recoilless rifle, 1940s pattern |
| WPN.EXP | MO | KK | KK-X031 Light commando mortar, hand-held, 1940s pattern |
| WPN.EXP | FL | KK, GC | KK-X041 Backpack flamethrower, 1940s pattern; GC-X043 Four-tube incendiary rocket launcher, 1970s pattern |
| WPN.EXP | GR | KK, GC, OW | KK-X051 Segmented fragmentation grenade, 1940s pattern; GC-X056 Coloured smoke grenade; OW-X057 Stun grenade, today |
| WPN.EXP | MN | KK | KK-X061 Pressure-plate blast mine |
| WPN.EXP | DC | CB, KK, OW | CB-X071 Dynamite, bundle of three; KK-X072 Plastic explosive block with remote detonator; OW-X073 Shaped breaching charge |
| WPN.EXP | HG | LH, TB | LH-X081 Band-powered speargun; TB-X083 Deck harpoon cannon, 1880s whaling pattern |
| WPN.EXP | MT | KK, TB | KK-X101 Pickup-bed pedestal mount; TB-X104 Disappearing base turret |
| WPN.EXP | VW | KK | KK-X111 Vehicle autocannon, 1960s pattern |
| WPN.EXP | RF | SL | SL-X131 Guided missile rack fill, four |
| WPN.LSL | SG | OW | OW-L001 Pocket contact stun gun |
| WPN.LSL | BT | OW | OW-L011 Hardwood nightstick |
| WPN.LSL | IR | OW | OW-L021 Pocket pepper spray |
| WPN.LSL | KI | OW | OW-L031 Less-lethal pump shotgun |
| WPN.LSL | NL | LH | LH-L041 Net pistol |
| WPN.LSL | DG | LH | LH-L051 Gas dart pistol |
| WPN.LSL | FG | GC | GC-L061 Brass break-open flare pistol, 1910s pattern |
| WPN.LSL | TL | CB | CB-L071 Steel crowbar |
| HNT.CAP | SD | LH | LH-N001 Sedative dart load, G1 (one hunt) |
| HNT.CAP | CN | LH | LH-N011 Capture shock net, G1 (one hunt) |
| HNT.CAP | KN | LH | LH-N021 Shock-net key, Tier I |
| WPN.PRO | RB | LH | LH-Q001 Rocket-bullet pistol, 1960s test pattern, Mk. 0 |
| WPN.PRO | CL | OW | OW-Q011 Caseless carbine, 1980s test pattern, Mk. 0 |
| WPN.PRO | FL | OW | OW-Q021 Flechette rifle, 1960s test pattern, Mk. 0 |
| WPN.PRO | SR | OW | OW-Q031 Stacked-round block gun, 1990s test pattern, Mk. 0 |
| WPN.PRO | EM | BD | BD-Q041 Hand coilgun, Mk. 0 |
| WPN.PRO | DE | BD | BD-Q051 Laser dazzler pistol, Mk. 0 |
| WPN.PRO | SN | OW | OW-Q061 Shoulder acoustic cannon, Mk. 0 |
| WPN.PRO | AD | BD | BD-Q071 Heat-beam crowd projector, Mk. 0 |
| WPN.PRO | GD | BD | BD-Q081 Guided-round carbine, Mk. 0 |
| WPN.PRO | EX | BD | BD-Q091 Exoskeleton autocannon, Mk. 0 |

---

## D. The trade (acceptance 3)

GDD C.8 gives four ways to get gear: **win** ("the best gear, but you have to beat someone first"), **buy** ("reliable, and expensive at the top end"), **find** ("free, but random, and you need to follow rumours") and **steal** ("fast and cheap, but it brings Heat and the store or gang remembers you"). Each route below keeps that trade-off and gives it numbers. All four open on Day 1 of Era 2 (Gate 8 B3), the black-market door and the web with the first plot.

### D1. The doors at a glance

| Door | Opens | Price | Cash (Gate 4 B, I8) | Papers | Rep (T5) | Takes |
| --- | --- | --- | --- | --- | --- | --- |
| The maker's counter | Day 1, Stranger; rank doors as each gate wrote them | Row price, less T5's discount (I6) | Any cash | Always papered, in the buyer's name | Moves only by the owner's jobs (T5: arms counters hold no contest, and buying never raises rep) | The house's rows its counter sells (B) |
| The black-market door (SB-068's Back Room) | The first plot (any base, C.3; Gate 8 B3), at the four counters that have one (A) | Row price + 20%; no discount | Any cash | Never | None | The same rows, at the same rank doors as the counter |
| The shadow web store (XD-10) | A base of any size (ED-132) | Row price + Gate 92's markup (working +25%); no discount | Any cash, drawn from the base safe | Never | None (ED-132) | Rows marked Web or Both (E) |
| The fences and pawnshops | Day 1 | They buy: D6 | They pay dirty | Papers void on sale | None | Anything not bound (I14) |
| The faction quartermasters | A faction contract (Gate 21, SB-067) | Issue, deposit, hire fee, cells and the 125% Buyout, as Gate 21 has them | As Gate 21 | Keyed rows carry the faction's tag, not papers | Faction terms (Gate 21) | The faction's FK rows only |

### D2. Buy

**The counter.** The row's price, less the T5 discount (5%, 10%, 15%; never more than 25% with Presence, I6). Any cash (Gate 4 B: "Everyone else takes any cash: ... arms counters"); C.6's "dirty cash buys street gear" holds. Every counter sale is **papered**: a registration slip in the buyer's name that travels with the weapon (Gate 9 A2 carries the weapon between worlds; the slip goes with it). What papers do is in D7. A counter never papers a row stolen from its own house (its serial is on the house's stolen list), and no row stolen anywhere is ever papered.

**Papering a weapon bought elsewhere.** A weapon bought unpapered (black-market door, web) is papered at the counter that sells its row, for 15% of the row's price, **clean cash only** (SB-068). Rows no counter sells (`sold_where` Web or None) can never be papered. Paying clean for the slip does not clean the weapon: a weapon keeps the colour of the cash that bought it (I8; mixed counts as dirty), so papering is never a laundering route.

**The black-market door (ED-432).** At Krasny Kuznets, Calavera Armas, Golden Carp Arsenal and Pell & Quarrel, a door at the back opens once the player owns any plot. It sells the same rows the counter sells, at the same T5 rank doors (no rank is skipped, so no passed gate's door moves), for 120% of the row price, any cash, never papered, with no discount and no rep. It answers XQ-75, XQ-78 and XQ-79's "Gate 23 may add a Back Room door" by adding a door that is unpapered rather than earlier; whether military rifles, machine guns and anti-materiel rifles should be black-market **only** stays Rachel's (XQ-97). Gate 5 T5's own "back room at Friend" is a different room: at Friend of the House every counter, with or without a black-market door, takes "rare stock on request" there, at counter terms and papered.

**The owner's jobs (T5, ED-106).** Each counter's owner offers jobs at the counter; doing one moves T5 with that counter only (Gate 5 D's existing act). One job per counter, by kind (each open from Day 1): Tallis & Bramwell, carry a cased T&B piece to a Cliffs client before a set hour; Ostvald Werke, bring back an OW less-lethal row dropped by police, guards or security (Gate 19's drops); Krasny Kuznets, move the truck to its next night spot without losing it to a tail; Calavera Armas, deliver a presentation box to a Latin Town buyer; Tsurugi Kōsaku, recover a blade the owner lent to a debtor; Golden Carp Arsenal, light the owner's festival fireworks from three rooftops before the police arrive; Liberty Hollow, run the owner's range day (ten targets, one LH long gun, a set time); Pell & Quarrel, deliver a crate of reproductions to the LARPers' field before dawn; Copperbend, fetch a named tool back from a Copper Tweakers scrap rig.

### D3. Find

The find route never hands out a row whose `source` lacks Find or Drop; it chooses among the rows that have it (Gates 13 to 22's field maps: for example Gate 14's and Gate 15's street rows and Gate 19's tool rows carry Find; Gate 13's street rows, Gate 18's ordnance and Gate 19's police and street rows carry Drop).

- **Drops and faction loyalty (ED-437).** Where a passed gate names a faction's drop, that row stands (the Boomers' LH-R051, Gate 16; the police and guards' OW less-lethal rows, Gate 19; the LARPers' prop broadsword, Gate 13). Otherwise, when a member of a loyal faction (A) drops a weapon, it is a row of the loyal house 70% of the time, where that house makes a droppable row of that kind (Red Lotus cleavers and swords: Golden Carp; Kuro-Kai blades: Tsurugi; Volkov knuckle-dusters, grenades and mines: Krasny Kuznets); the other 30%, and every faction whose house makes no droppable row of the kind, follow the passed gate's own rule. A dropped weapon is unpapered, at the condition its gate's drop rule sets.
- **Vessels (MI-121, Era 2).** About one seeded vessel in ten holds an arm, so about one vessel in forty (MI-121 seeds one in four). The arm is a Find row of the district's grammar (a cellar rifle in Old Downtown is never a Docks crate's grenade), **seized**: it cannot fire until restored at its maker's counter for 25% of the row price ("find the right, pay for the thing", MI-121 rule 3), and until then only that counter buys it, at 10% of the row price. Rule 3 is pending Rachel (Gate 2 addendum): if she keeps C.8's raw "free, but random", the find fires as found, at condition 30 to 70, unpapered. No vessel stands on a cookie-table pad or a school (MI-121's canon check), and an emptied vessel refills elsewhere after a season (one real-time month).
- **Junkyard pulls (C.8).** The Salvage Cathedral's yard yields tool rows (Gate 19 TL, whose `source` includes Find), never a firearm.
- **Rumour.** Legends are found through Gate 22's chains (R6); prototype schematics through Gate 20's Dud Field (ED-398). Both are their gates' finds; this gate adds none.

### D4. Win

Wins already written stand, each a fixed count: the Golden Flintlock and the Blood-Seasoned Skillet (one per world, F062; Gates 13 and 14); the duelling society's honour sabre (Gate 70's Champion rank); Gate 15's prize pair; Gill Bates's own (FAC.0061); the rig weapons, one per player by beating its seed (Gate 21 ED-411); MI-017's auction lots (Gate 21, XQ-92); a faction's Buyout at 125% at the end of a contract (SB-067); the Odd Shelf's curios through its Curio contracts (SB-076).

This gate adds one: **the owner's pick.** The first owner's job done at each T5 rank at a counter (Known, Regular, Friend of the House, Family) also gives one street row of that house priced under $8,000 (S1 to S3), papered, that the player's new rank opens. Four per counter, nine counters: at most 36 picks in a playthrough, worth under $288,000 together, so the route never competes with C.6's sinks.

**C.14's "won from smaller hunts" (ED-370).** Read as Signs, leads or cash, never keys: keys (EL, harpoon, cold and shock-net rows) are sold only at the Quarry Lodge against a Sign of the one boss kind each serves (ED-367, ED-374). This gate gives no key by any route.

### D5. Steal

| Steal | What is taken | Numbers | Consequence |
| --- | --- | --- | --- |
| **Stick-up at a counter** (open hours) | The till and the floor | Till: $15,000 at a Deep counter, $5,000 at a Thin one (dirty). Up to 3 street rows (priced under $18,750) from the floor; graded, cased and keyed pieces are in the safe, which is a heist (Gate 44) | T5: rep drops to Stranger, capped at Known, 25% markup at every site; a second robbery, or one while Friend or Family, bans you (Gate 5 T5). The counter relocates with one more security tier (C.13; Gate 4 I2). The loyal faction sends one crew after you within the in-game day ("its regulars come after you", ED-097). Heat D8 |
| **After-hours burglary** (C.8: "rob a store after hours") | The floor only (the till is emptied at closing) | Up to 6 street rows. An alarm trips on 40% of entries, plus 10 points per security tier | As the stick-up, if the alarm trips or a witness sees you; otherwise the owner finds the loss, the counter adds a tier, and T5 does not move |
| **The house van** (C.8: "hijack a delivery truck"; SB-068's robbable vans) | The restock | Each counter's van runs at 6 AM on its restock day (D9). Its manifest (3 to 6 street rows) is a clipboard on the dashboard, readable from beside the van | If the driver gets away, T5 treats it as a robbery of that counter. Heat D8 |
| **The Krasny Kuznets container** | A freighter container at the docks, once an in-game week, before the truck collects it | 6 to 10 street rows of KK's list, unpapered | The Volkov Bratva's crew, as the stick-up; heat D8 |
| **The police property room** | Confiscated arms (D7's frisks, seized crates in E) | Each held weapon stays 7 in-game days, then is destroyed | A Gate 44 heist site and Gate 45's heat |
| **Prototype and faction sites** | Gate 20 and 21's rows | As those gates: recovery teams, Unkeyed rows, Mk. 0 on the web | Gates 20, 21, 44, 45 |

Stolen rows are unpapered and dirty (I8: anything taken by force is dirty). The best stick-up nets under $45,000 at the fence (3 rows at most $18,749 each, at 50%, plus a $15,000 till), inside Gate 4 A01's robbery rates ($150k to $1.5M an hour), and no take grows with heat (I3).

### D6. Fences and resale (GP-16; ED-434)

| Who buys | Pays (Gate 4 I1) | Takes | Home |
| --- | --- | --- | --- |
| Pawnshops, the rain pawnshop among them | 30% of row price, dirty | Any arm, papered or not; the rain pawnshop also holds a legend against a pawn ticket and never buys or sells one (Gate 22; Gate 11's rule; XQ-94) | Street pawnshops in every district (map thread); the rain pawnshop's five doorways (XQ-96) |
| The Alibi's bartender | 50%, dirty | Light-carry arms only ("fences small goods", C.12) | The Alibi lobby bar (Gate 46) |
| The Salvage Cathedral | 50%, dirty | Any carry, prototypes included: a fenced prototype's serial resurfaces on the web as a Mk. 0 (Gate 20 ED-397, XQ-90) | Its yard (Gate 3 E2; XO-25) |
| Frostline | 70%, its colour | Only with I1a's full set; for an arm that is its fitted case (rows that ship in one), papers, receipt and a G1 to G5 grade. Never prototypes or faction arms (Gates 20, 21) | Its own (Gate 4) |
| The maker's counter (buy-back) | 50% of row price, less the repair to full condition (Gate 6 E), in the colour the weapon was bought with (I8) | Its own house's papered rows only | Each counter |
| A seized find's maker (D3) | 10% of row price | Its own unrestored finds | Each counter |

Nothing pays above I1's 70% cap on a store-new piece. Faction issue is returned, never fenced (Gate 21); legends are never sold (Gate 22, R6); no-cash prizes are never sold (I14). SB-069's pedigree tickets are split and with Rachel: this gate adds no provenance premium (Gate 25 owns provenance value, SB-004).

### D7. Papers, legality and frisks (ED-435)

**Frisk zones from Day 1 (SB-068; Gate 8 B3).** Police checkpoints (random, at Crime Level 2 and up: C.13's Task Force); gang checkpoints on faction turf (Gate 45 places them); venue doors (Gates 43 and 46 run their own pat-downs with this table, XC-13). A frisk checks the player only.

**Odds per stop, by Gate 7 D1 place:**

| Place | Chance a frisk finds it |
| --- | --- |
| Pocket (one small item, a "Light; pocket" row) | 10% |
| Holsters and belt: a Light sidearm, a melee weapon, throwables | 25% each |
| Holsters and belt: a Medium sidearm (Gate 15 ED-324 marks these for this frisk) | 40% |
| Backpack | 30% |
| A duffel | 60% |
| Sling | Always: a long gun on the sling is seen without a frisk |
| Vehicle trunk at a police stop | 50% (Gate 7 D2's hidden compartment hides a quarter of the trunk from it) |
| Marked house look (A) | +10 points in the pocket and holster-and-belt places |

**What a found weapon costs.**
- **Papered, legal build:** it passes. A legal build is SB-003's Legality as Gate 24 writes it; papers never clear an illegal build (SB-068 critic B's Fix).
- **Unpapered, or an illegal build:** confiscated to the police property room (D5), and a fine of 10% of the row price, paid on the spot in any cash from the pockets. Refusing, or running, adds a star (D8).
- **Contraband** (`sold_where` Web: Mk. 0 prototypes and unkeyed faction arms): always confiscated, and the fine doubles to 20% of the row price.
- **Tools** (Copperbend's TL rows) are legal to carry and pass unpapered: a crowbar is a crowbar.
- **At a gang checkpoint** papers mean nothing: a weapon of a house loyal to that gang's rival turns the stop hostile; any other weapon passes on a toll (Gate 45 sets it).

**Traced (working, for Gate 45).** Papers protect at a frisk but name the owner: a papered weapon fired at a crime the police attend adds one star when they reach the scene. An unpapered weapon is never traced. That is the choice papers make: the counter's slip for the checkpoint, the black-market door for the job.

**Legality (Gate 9).** Gate 9 writes no legality rule. Its one line that touches this gate is A2: weapons in hand or holstered travel with the character. This gate reads "Gate 9's legality" as that, plus Gate 8 B3's police return and Gate 45's heat: papers and frisks are world rules of the world the player stands in, and the slip travels with the weapon.

### D8. Heat (working figures for Gate 45)

Personal wanted stars and the area's Crime Level are C.13's; Gate 45 owns them. Working figures: a counter stick-up +2 stars; a tripped burglary alarm +1; a van or container hijack +2; refusing or running from a frisk +1; a traced weapon +1. A counter's relocation follows C.13 ("only harder, never richer", Gate 4 I3).

### D9. Deliveries to steal

| Delivery | Runs | Carries | Readable | Steal |
| --- | --- | --- | --- | --- |
| House vans (nine counters) | 6 AM each restock day: Deep counters daily, Thin counters every second in-game day | 3 to 6 street rows | Clipboard on the dash | D5 |
| The Krasny Kuznets container | Once an in-game week, docks to the truck yard | 6 to 10 street rows | Stencilled manifest on the door | D5 |
| Web crates (E) | The order's wait, by Gate 89's routes (drone, sewer pipe, bribed courier) | One order | Gate 89 | Seized by police or stung (Gate 45, working figures in E); a player takes another player's crate only inside Gate 9's invasion rules |

### D10. Homes for every store, counter, fence and keeper named for Gate 23

| Named in | Name | Home (sites are proposals to the map thread, XQ-98) |
| --- | --- | --- |
| Gates 13 to 19 ("the arms counter", "an arms counter") | The nine counters (A, B) | Tallis & Bramwell, Billionaire Cliffs; Ostvald Werke, New Downtown; Krasny Kuznets, a refrigerated truck that parks each night at one of three docks yards (OQ-01, the Volkov plant's site, stays open; MI-006 is not touched); Calavera Armas, Latin Town; Tsurugi Kōsaku, Little Okinawa; Golden Carp Arsenal, Chinatown; Liberty Hollow, beside the Trailer Park; Pell & Quarrel, Old Downtown; Copperbend, the Iron Cradle |
| Gate 19 ("a hardware counter") | Copperbend's hardware counter | As above |
| Gates 15 to 17 (SB-068's Back Room) | The black-market doors (D2) | Behind the KK, CA, GC and PQ counters |
| Gate 20 (XQ-89: "a back room Gate 23 places with its keeper") | The calibration lab | Behind Copperbend's Iron Cradle machine shop. Keeper: the Bates engineer who wants his chip removed (C.12), one of Gate 20's two named keepers (ED-395). His terms: Gate 20's fees only ($100,000, $400,000, $1,500,000 by step), cash upfront, no rank, no rep; he never reports a serial, and the lab holds no stock to steal. Open to any player who holds a row it calibrates, from Day 1 |
| Gate 21 (ED-410) | The five faction quartermasters (the Cabal's, the Men In Suits', the Disguised Aliens', the Chrononauts', the Haunt Haulers') | At each faction's own site (Gate 21 B), staffed by a member; SB-067's terms as Gate 21 writes them |
| Gate 21 (C.12's agent) | C.12's Men In Suits agent, a Reward source for unkeyed alien rows (Gate 21) | The Alibi's special contacts (Gate 46); he gives, never sells, so he is not a counter |
| Gate 22 | The Keepers | People at their Gate 22 posts, not counters; they sell nothing |
| Gate 22 | The rain pawnshop | A pawnshop (D6); its five doorways are Gate 22's (XQ-96) |
| Gates 13, 14, 19 (SB-076) | The Odd Shelf, Ottilie Varnes | Screened here (Record, Criterion 2); site with the map thread (XQ-71) |
| Gates 17 to 19 (SB-073) | The Quarry Lodge | Screened here; Gate 47 owns it (ED-378) |
| Gates 14 to 17, 19 | The Poacher's Butcher Shop | Its Little Italy meat locker on Cold Row (MI-006; in Era 1 only the locker shows, critic B's Fix) |
| Gate 13 | Shisa Martial Supply | Its own (Gate 3 E2) |
| Gates 18, 21 | Slag Bros Armoury | Its own (Gate 3 E2; Gate 66) |
| C.12 | The Alibi's bartender (fence), minibar and S-rank armourer | The Alibi (Gate 46). The bartender is a fence rung here (D6); the minibar may stock Gate 18's GR rows (Gate 18); the armourer's "special weapons" are Gate 46's list, from house rows at their counters' rank doors |
| Gate 4 I1 | Pawnshops, the Salvage Cathedral, Frostline | D6 |
| MI-077 | The Drive-In Swap Meet | No arms are sold there: its Era 2 trade is skins, costumes and powered shoes. Gate 23's part is that weapon skins (Gate 25, no stats) change hands on its Era 2 rows at Gate 25's prices |

### D11. Depth (C0 a; program R-4)

- **Minute one (Day 1).** The player walks into the nearest counter as a Stranger and buys a papered sidearm at the row's price; the first checkpoint shows what papers are for.
- **Hour ten.** The first plot opens the black-market door and the web. The player learns the papers choice (slip for checkpoints, unpapered for jobs), reads a van's clipboard, and has Known or Regular at one or two counters through the owners' jobs.
- **Hour fifty.** Friend of the House at a favourite counter (15% off, rare stock on request), made-to-order graded pieces from Tallis & Bramwell, a web crate a day to the base, and a ledger of which counters will still serve them after the robberies they chose.
- **Customization.** Which houses to court (rep is per counter), which look to carry (Plain for checkpoints, Marked for show), papered or not, and which faction to annoy by robbing its house.
- **Stakes.** Confiscation and fines, a ban at every site a counter moves to, a loyal faction's crew, a seized crate.
- **Money.** Row prices, T5's discounts, the door's +20%, the web's markup, the 15% slip, the 10% fine, the fence ladder (D6), all inside Gate 4.
- **Links.** Gates 5 (T5), 7 (carry), 9 (travel), 20 and 21 (prototypes, quartermasters), 22 (pawnshop), 24 (Legality), 25 (skins, provenance), 43 to 46 (pat-downs, heists, heat, the Alibi), 47 (the Lodge), 89 (web spec), 92 (markups).
- **Era 1.** None: no house, counter, frisk or price shows before Day 1 (Gate 8 A4; XQ-99).

### D12. GDD lines that touch this gate, and how each is read

| GDD line | Reading |
| --- | --- |
| C.6: "Dealers want clean money ... dirty cash buys street gear, clean cash buys licences" | Counters take any cash (Gate 4 B); the clean-only payment is the paper slip, a licence in all but name (D2; XC-11) |
| C.8: win, buy, find, steal and their trade-offs | D2 to D5, one route each, with numbers |
| C.10: distinct stock, rep discounts, robbery closes and relocates a store, the owner remembers, regulars come after you | B (stock by house), A (trade facts), D5 (T5's terms) |
| C.12: the bartender "fences small goods"; the minibar "sells grenades at airport prices"; the S-rank armourer sells "special weapons" | D6 and D10; the minibar and armourer are Gate 46's |
| C.13: Crime Level, Task Force checkpoints at Level 2, relocation, "only harder, never richer" | D7, D8, D5 |
| C.14: keys "bought at the Poacher's Butcher Shop (C.10) or won from smaller hunts" | Keys stay Quarry Lodge rows sold against a Sign (ED-367, ED-374); "won from smaller hunts" is Signs, leads or cash, never keys (ED-370) |
| GDD district table: the Powderkeg Quarter's "Arms Dealer / Tunnel Warlord" (DOC-04 19.4 row 69) | A story character, not a house or a counter; his surplus shoulder-fired missiles are read as Krasny Kuznets rocket tubes (KK-X001) if the story places him in Era 2 (XQ-99) |
| GDD faction list: the Volkov Bratva "running heavy arms and freighters"; the Kuro-Kai's "blade precision"; the Red Lotus's cleavers and fireworks | A's loyalties; D9's container |
| GDD faction list and Section 8: Las Tóxicas' dual gold machine pistols; the Boomers' 1940s rifles | Calavera Armas (CA-R010) and Liberty Hollow (LH-R051), as rows Gates 15 and 16 already wrote |
| GDD: the Black Cats "raided police armories" | Their members carry Ostvald Werke police stock; their drops follow Gate 19's rule (D3) |
| GDD: the National Guard Armory (Old Downtown landmark) | A heist site (Gate 44); its stock is OW and KK military rows whose `source` includes Steal |
| GDD: "Bates never calls F.B.P.D. when robbed" | Bates Defense Solutions has no counter and no papers; its arms are stolen, webbed or calibrated (Gate 20) |
| SB-002's Bates SmartShot (F082, F083) | Declined as a player row (ED-437): Gate 6 reads the "auto-aim smart-rifles" as part of Gill Bates's cheat, above the band. Bates Defense's voice keeps the subscription satire in its web listings' small print. F082 and F083 are unused (XC-12) |
| Troop 66 (GDD; program R-8) | No house sells to a scout, no frisk touches a minor, no vessel stands on a cookie-table pad, and the troop's arms are never offered (no row is a Troop 66 weapon) |

---

## E. XD-10: which arms sell on the web, and crates to the base (ED-433)

**The list.** Rachel's XD-10 (ED-132) asks which arms sell on the shadow web store and which stay counter-only. The answer is each row's `sold_where` as its passed gate wrote it; this gate changes none (script over the field maps of Gates 13 to 22):

| Family (gate) | On the web (Both or Web) | Counter only | Never sold (None) |
| --- | --- | --- | --- |
| MEL (13) | 67: every arms-counter and Shisa row | 3: the Odd Shelf's curios | 6: the GDD and society rows |
| BOW (14) | 27: street rows | 21: safari rows, curios and the antique air rifle (0101) | 3: the stone (0001), the 1776 Flintlock, the Golden Flintlock |
| HGN (15) | 37: street rows | 11: graded rows, the two fitted cases and Gate 10 D's sample (0001, 0012, 0062) | 2: the prize pair and reward (0045, 0046) |
| RFL (16) | 26: street rows | 18: graded rows | 2: the gold pair and the rigged SMG (0010, 0011) |
| HVY (17) | 22: pump, break-action, semi-auto and drum shotguns, sniper rifles | 23: punt guns, machine guns, anti-materiel rifles (ED-352, XQ-79), graded rows, keys | 0 |
| EXP (18) | 2: the spearguns (0081, 0082) | 63: launchers, explosives, ordnance, keys, mounts, vehicle and rig weapons, rack fills | 2: 0076 (found), 0112 (scavenged) |
| LSL (19) | 27: stun, baton, irritant, kinetic and tool rows | 9: net guns and dart guns (at the Poacher's), curios | 16: improvised and everyday objects |
| HNT.CAP (19) | 0 | 13: capture loads and keys | 0 |
| PRO (20) | 13: Mk. 0 rows (contraband) | 0 | 39: calibrated rows |
| FAC (21) | 6: unkeyed Mk. 0 rows (contraband) | 0 | 32: issue, calibrated, Gill Bates's own, rig weapons |
| LEG (22) | 0 | 0 | 14 |
| **All** | **227** (208 Both, 19 Web) | **161** | **116** |

So the web carries light and medium street arms and fenced contraband; the counter keeps everything heavy, graded, keyed, cased or one of a kind (SB-068: "heavy families stay counter"). Nothing that needs a Sign (keys) or a contract (faction issue) is ever on the web, and the web is never cheaper than the counter (Gate 10 E3).

**Price and cash (SB-068 critic C's Fix).** A web row costs its price plus Gate 92's markup (working figure +25%, kept as PENDING:G92 in `web_markup`), with no T5 discount and no rep (ED-132). It takes any cash, drawn from the base safe when the order is placed (as Gate 4 draws Bates's bills and upkeep from the base safe). Web arms are never papered.

**The wait, by the row's carry class (SB-068: 1 to 3 in-game days).** Light: 1 in-game day. Medium: 2. Heavy: 3.

**The crate, delivered to the base the order names (ED-132).** One crate per row. Working weights: Light 2 kg, Medium 5 kg, Heavy 15 kg. Gate 89 sets the largest crate each base size takes (ED-231). Moving a crate on foot uses Gate 7 D1: a 2 kg or 5 kg crate rides in the backpack at no cost; a 15 kg crate is more than a duffel's 10 kg, so it is carried in both hands like two duffels (no weapon, sprint −25%), or put in any vehicle's trunk (D2).

**Interception (Gate 45's, working figures).** A crate in transit is seized by police on 0%, 0%, 5%, 10% or 20% of orders as the delivery base's area stands at Crime Level 0 to 4. A seized crate is lost with no refund and goes to the police property room (D5). Stings follow Gate 11 D4 and Gate 45.

---

## F. Sources carried

| Source | What it asks of Gate 23 | Here | How |
| --- | --- | --- | --- |
| SB-002 The Eight Houses (declined; reconsidered by the roadmap) | Eight houses tied to gangs, house marks, the SmartShot and its subscription | Carried, changed | A: the house-per-gang loyalty the critics praised is kept as loyalties and drops (D3) and retaliation (D5). Both critics' Fixes applied: Krasny Molot renamed (Krasny Kuznets, Gate 3 XO-12), Kestrel cleared (Tallis & Bramwell, Gate 3 E1). SB-002's product names ("Novia", "Kagero", "Homesteader") are not used; the last collides with a real carbine (Gate 16 F). The SmartShot is declined (ED-437, XC-12) |
| SB-068 Four Doors (adopted; Gates 23, 45, 89) | Counter, Back Room, Shadow Store crates, fences, vans, frisks from Day 1, papers | Carried | D1 to D9, E. Critic B's Fix (papers never clear an illegal build): D7. Critic C's Fix (the Shadow Store's price and cash): E. "Counter clean only" read against Gate 4 B (XC-11) |
| SB-067 Issue on Contract (adopted; Gate 23 = quartermasters as sellers) | Issue, Buyout, cells, the loyalty lock | Carried | The quartermasters' homes (D10) and their place in D1; every figure and all three Fixes (Buyout inside the band, deposit, hire fee against pay) are Gate 21's as it passed |
| SB-069 Pedigree Tickets (split, with Rachel) | Provable provenance, appraisal, forgeries | Considered, held | No provenance premium here (D6); Gate 25 and Rachel |
| SB-064 Band Edges (declined; named Gate 23's frisk reading Pocket and Clean) | Edges a frisk reads | Considered, not adopted | The need is met by Gate 7 D1 places and the house's frisk look (D7), with no Edge list |
| SB-001 The Armoury Codex (adopted) | Families and prices as C.6 tiers | Linked | F080 and F081 read in A; the Codex bonus ("+5% reload or recovery") is the catalogue gates', untouched |
| SB-003 The Bench; SB-004 Patina (adopted) | Legality; provenance | Linked | Legality decides a frisk (D7); provenance value is Gate 25's |
| SB-073 The Quarry Lodge; SB-076 The Odd Shelf (adopted) | Lodge and shelf as stores | Linked | Names screened (Record), homes in D10 |
| MI-006 Cold Row (adopted; Gate 1 E lands it at 47, 52, 53 and 23) | The Poacher's shop on the cold alley | Carried | D10: the Poacher's home, with critic B's Fix (Era 1 shows only the Little Italy locker) and critics A and C's (the L5 cold store stays sealed; the Volkov end waits on OQ-01, so the KK truck does not park at the Volkov plant) |
| MI-077 The Drive-In Swap Meet (adopted; Gate 1 E: 23, 63, 81) | "Trade in skins, costumes and powered shoes" | Carried | D10: weapon skins change hands on its Era 2 rows; no arms are sold there; MI-046 keeps the rumour board (its canon check) |
| MI-121 The Hiding Grammar (adopted; lands at 11, 4, 23, 28, 93) | Find route: fixed vessels, seeded contents, "find the right, pay for the thing" | Carried, pending Rachel | D3: seized finds restored at the maker's counter; the alternative if Rachel keeps C.8's "free, but random" is written beside it |
| XG-082 C.10 hobby stores (owners 4, 23, 88) | The arms counters as C.10 stores | Carried | B, D2, D5 (Gate 12 C mark for the logging step) |
| XG-147 the shadow web store (owners 89, 10, 11, 23, 35, 45, 92) | Gate 23's part: which arms | Carried | E (Gate 12 C mark) |
| XG-087, XG-092 | Weapons on the trunk; every known weapon by rank | Linked | Rank doors stand (B); trunk frisks (D7) |
| GP-06 the arms trade's routes (23, 45, 89) | Counter, black market from the first plot, web, fences, deliveries, frisks from Day 1 | Carried | D, E |
| GP-16 second-hand arms and provenance (23, 25) | What a used weapon is worth | Carried | D6 |
| XL-079 | Makers for every arms row | Carried | B |
| Gate 4 F080 to F083, F044, I1 to I14 | Prices, house marks, the SmartShot, rep discounts, resale | Carried | A (F081), D2 (F044, I6), D6 (I1), ED-437 (F082, F083) |

---

## G. Decisions

| ID | Decision | Reason | Revisit |
| --- | --- | --- | --- |
| ED-426 | **The houses.** Eleven makers (A): SB-002's houses as Gate 3 cleared them (Tallis & Bramwell for Kestrel & Bramwell; Krasny Kuznets for Krasny Molot, XO-12), plus Pell & Quarrel and Copperbend, plus Slag Bros as maker of its own rack fills. F081's mark is the tier of a house's dearest row; no house reaches $$$$$ | Roadmap 23; SB-002 and both critics' Fixes; Gate 3 E1, XO-12; F081 | Gate 28; Gate 92 |
| ED-427 | **Maker assignment.** B's table fills `maker` for all 504 rows: 398 with a house, 106 NONE with a reason code (R6, R4, R5, R3, R7, R2, R1, first that fits) written in `notes`. Rows added to parked Gates 13 and 18 take the house of their sub-family's line | Acceptance 1; XL-079; Gate 10 B2 | Gate 28 |
| ED-428 | **Model names.** Acceptance 4 reads "pattern" as a row a house makes; each such row gets `<short name> <mark>-<family letter><three digits>`, derived from `maker` and `id`; a screen hit moves the first digit to 9. Reason rows keep their kind or GDD names (Gate 3 A2) | Acceptance 4; Gate 3 A2 (model codes short and invented) | Gate 28 (screen); Gate 10 (a stored field, if wanted) |
| ED-429 | **Stores.** Every `store` PENDING:G23 becomes the maker's counter (B), with the R1 consignment and EXP.0060 exceptions; other `store` values stand. The counters are C.10 stores on T5, open Day 1 at Stranger; every passed rank door stands; one owner's job per counter (D2) | Gate 5 T5; Gate 8 B3; XG-082 | Gates 28, 46 |
| ED-430 | **Trade facts.** Five fixed facts per counter (stock, black-market door, made to order, frisk look, hours); each counter wins exactly two, no two the same pair, so none dominates | ED-316 read for counters; Gate 13 a1 and a2 R-1 | Gate 28 |
| ED-431 | **Cash and papers.** Counters take any cash; every counter sale is papered in the buyer's name; papering an unpapered row costs 15% of its price, clean only, at the counter that sells it; stolen rows are never papered; papers travel with the weapon; a papered weapon fired at a crime the police attend is traced (+1 star, working) | Gate 4 B; C.6; SB-068; Gate 9 A2; I8 | Gate 45; Rachel (XQ-97); XC-11 |
| ED-432 | **The black-market door.** At KK, CA, GC and PQ, from the first plot: the counter's rows at the counter's rank doors, 120% of price, any cash, unpapered, no discount, no rep. T5's "back room at Friend" stays a separate room at every counter | SB-068; Gate 8 B3; XQ-75, XQ-78, XQ-79 ("Gate 23 may add a door"); no passed rank door moves | Rachel (XQ-97); Gate 45 |
| ED-433 | **XD-10.** The web list is the passed `sold_where` values (E), unchanged; web price is row + Gate 92's markup (working +25%), any cash from the base safe; waits 1, 2, 3 in-game days by carry class; crates 2, 5, 15 kg with D1's on-foot costs; police seizure by Crime Level 0%, 0%, 5%, 10%, 20% (working, Gate 45) | ED-132; ED-187; ED-231; SB-068 critic C | Rachel (XQ-97); Gates 45, 89, 92 |
| ED-434 | **Fences and resale.** Pawnshops 30% (the rain pawnshop never buys or sells a legend); the Alibi bartender 50% for Light arms; the Salvage Cathedral 50% for any arm, prototypes included; Frostline 70% only with I1a's full set, never prototypes or faction arms; the maker's counter buys back its own papered rows at 50% less repair, in the weapon's colour; no provenance premium (SB-069 held) | Gate 4 I1, I8; C.12; Gates 20, 21, 22 | Gates 25, 92; Rachel (SB-069) |
| ED-435 | **Frisks and legality.** Zones, odds by D1 place, Marked +10, outcomes (confiscation and 10% fine; contraband double; tools legal; papers never clear an illegal build); Gate 23 owns street frisks and the table, Gates 43 and 46 run venue pat-downs with it | SB-068 and critic B; SB-003; Gate 7 D1, D2; roadmap 23; Gate 19's links (XC-13) | Gates 24, 43, 45, 46 |
| ED-436 | **Steal routes and heat.** D5's stick-up, burglary, vans, container and property room, with T5's own robbery terms and C.13's relocation; working heat figures for Gate 45 (D8) | C.8; C.10; C.13; Gate 4 A01, I2, I3, I8; Gate 5 T5 | Gates 44, 45 |
| ED-437 | **Find, win, loyalties and the rest.** Drops follow passed rules, else the loyal house 70%; vessels hold an arm in one of ten seeded vessels, seized until restored at 25% (pending Rachel on MI-121's rule 3); the owner's pick (first job at each rank, one street row under $8,000); D10's homes; the SmartShot declined as a player row (F082, F083 unused) | C.8; C.14 (ED-370); MI-121; Gate 6 (smart-rifles are the cheat); Gate 5 T5 | Rachel (MI-121); Gates 11, 28, 92 (XC-12) |

---

## H. Questions

| ID | To | Question | Working assumption |
| --- | --- | --- | --- |
| XQ-97 | Rachel | XD-10 and SB-068 together: (a) is E's list right, with light and medium street arms and fenced contraband on the web and everything heavy, graded, keyed or cased at the counter; (b) should military rifles, machine guns and anti-materiel rifles be black-market only, or (as now) at the counter by rank with an unpapered black-market door at the same rank (this consolidates XQ-75, XQ-78 and XQ-79); (c) may the counter take any cash (Gate 4 B) with clean cash needed only for papers, rather than SB-068's "clean only" counter? | (a) Yes, unchanged from the passed gates. (b) Counter by rank plus the unpapered door (ED-432). (c) Any cash at the counter; papers clean only (ED-431; XC-11) |
| XQ-98 | Map thread | Can the map site the nine counters (D10's districts), the Krasny Kuznets truck's three docks yards (away from the Volkov plant while OQ-01 is open), the calibration lab behind Copperbend's Iron Cradle machine shop, the street pawnshops, and the black-market doors? | Sites follow D10's districts; no row depends on a site |
| XQ-99 | Story thread | May the story's grounded weapons carry these house marks in Era 1 (as world names only, no counter or price)? And is the Powderkeg Quarter's Arms Dealer / Tunnel Warlord (DOC-04 19.4 row 69) an Era 1 character only, or also an Era 2 black-market contact? | No marks in Era 1 (Gate 8 A4); the Arms Dealer is the story's, Era 1 only, and no counter is his |

---

## I. Links

Gates 3 (names: Krasny Kuznets, Pell & Quarrel, Copperbend, Odd Shelf, Ottilie Varnes, Quarry Lodge to its E list), 4 (F081 to F083, I1), 5 (T5), 7 (carry), 8 (Day 1), 9 (travel), 10 (`maker`, `store`, a model-name field if wanted), 11 (D4, MI-121's find rule), 12 (XG-082, XG-147 marks), 13 to 22 (each row's `maker` and `store` at its next version), 20 and 21 (the calibration lab, the quartermasters), 22 (the rain pawnshop, the Keepers), 24 (Legality), 25 (skins, provenance), 28 (the arms balance sheet, the screen of codes, XC-11 to XC-13), 43 and 46 (pat-downs, the Alibi), 44 (safes, the property room, the Armory, prototype sites), 45 (heat, checkpoints, seizures), 47 (the Lodge), 66 (rig weapons), 89 (the web store's spec), 92 (markups, F082 and F083).

---

## Record (author's self-check)

### Criterion (1): every catalogue row has a maker or a reason

B's table covers every row of Gates 13 to 22: 504 rows, 398 with a house and 106 with a stated reason (R1 23, R2 12, R3 9, R4 31, R5 15, R6 14, R7 2). A script (run on this file, 10 December 2026) parsed every row table of Gates 13 to 22, then read B's table back from this file and expanded each range over the written serials of its family: every one of the 504 rows falls in exactly one assignment or reason; none is missing, none falls in two, and no listed serial is unwritten. The same run read the store table back (252 rows, each the maker's counter but the five stated R1 exceptions) and the model names (398, all distinct). Parked Gates 13 (v4) and 18 (v3) are included; a row either adds later takes its sub-family's house (ED-427).

### Criterion (2): every maker passes Gate 3

Each house is checked by Gate 3 C1's six searches against the arms trade's classes (C2: firearms and ammunition makers; optics and ballistics instruments) and against famous marks in any trade (A2), with A5 where a look could be a calling card. C3 lines:

| Name | Trade | What the search found | Clash check (C1.6) | Result |
| --- | --- | --- | --- | --- |
| Tallis & Bramwell, Gunmakers | Gunmaker, engraver | Gate 3 E1's line (no maker, engraver or arms brand of either word; Thomas Tallis a near-hit in another field) | "Bramwell" repeats Appendix D's maker on purpose (the same maker, renamed) | Cleared (Gate 3 E1) |
| Ostvald Werke, Calavera Armas, Tsurugi Kōsaku, Golden Carp Arsenal, Liberty Hollow Firearms Co., Bates Defense Solutions | Arms houses | Gate 3 E1: no arms maker found; Bates is canon | None in the GDD, Appendices C and D, the roster or the program's files beyond SB-002 itself | Cleared (Gate 3 E1). A5 on looks: two rows that together would have drawn one real house's signature pair (a 1960s roller-delayed SMG and a 1950s battle rifle under one German-named police supplier) were given to Calavera Armas and Liberty Hollow, so Ostvald Werke's line mixes service patterns of many origins and matches no single maker |
| Krasny Kuznets ("Red Smith") | Arms house | Exact name with factory and arms: no maker, brand or product. Near-hits: Krasnaya Kuznitsa, a ship-repair yard in Arkhangelsk (another trade, a different word, not famous); JSC Kuznetsov, an aero-engine maker (a different word, three letters longer); "Krasny" is the generic word "red" of many Soviet factory names (a near-hit, not a mark). No real model or mark of the word in arms; no famous mark | No other "Kuznets" or "Krasny" in the GDD, the roster, the story's or map's ledgers; "Krasny" appears only as SB-002's discarded Krasny Molot (this rename) | Cleared (XO-12's proposal, carried) |
| Pell & Quarrel, Period Arms | Arms house (period reproductions) | Exact name with arms, weapons and reproductions: no maker or brand; results were heraldry and the medieval "pell" training post. "Pell" and "quarrel" are trade words (a practice post; a crossbow bolt), used here in their ordinary meaning: a plain-English compound (A2) | "Pell" appears only in a discarded story-draft helper note, not canon; "quarrel" in no name | Cleared |
| Copperbend Tool & Powder Co. | Hardware, blasting powder | "Copperbend" with tools, hardware, powder and arms: no hit. "Tool & Powder Co." is generic | Shares the common word "copper" with the GDD's Copper Tweakers (a near-hit, recorded: different word, different thing); no "Copperbend" anywhere | Cleared |
| The Odd Shelf (store), Ottilie Varnes (owner) | Store; character | "Odd Shelf": generic near-hits (an odd-lot chain, "The Odd Shop" gift shops), no famous mark. "Ottilie Varnes": a given name and an uncommon surname, no famous character or person; A5: an antique dealer with no borrowed look or line | Only SB-076 and its gates | Cleared (Gate 14 M-10 answered) |
| The Quarry Lodge | Store (members' lodge) | No arms store or famous mark of the name; generic lodge and quarry near-hits | Only SB-073 and its gates | Cleared |
| Model codes (C) | Model names | Pattern-built codes with a leading zero (LH-P001); A2's "never" list (A-10, Mk48, 747 and the like) cannot be generated by the pattern | Unique by construction (script) | Cleared as a rule; each code is screened again when first shown (ED-428's fallback) |

Every new store and counter name is a house name plus "counter", "truck" or "hardware counter", or a name already on Gate 3's list (Shisa, Slag Bros, the Poacher's, the Salvage Cathedral).

### Criterion (3): buy, find, win and steal routes with numbers

- **Buy (D2):** row price less T5's 5%, 10%, 15% (I6 cap 25%); door +20%; web + working 25%; slip 15% clean; made to order in 2 in-game days; stock 3 or 1 a row, restocked every 1 or 2 in-game days.
- **Find (D3):** loyal-house drops 70%; one arm in ten seeded vessels (about one vessel in forty); restoration 25%, unrestored buy-back 10%; refill after one real-time month.
- **Win (D4):** the existing fixed-count wins; the owner's pick, four a counter, under $8,000 each, at most 36 and under $288,000 a playthrough.
- **Steal (D5):** till $15,000 or $5,000; 3 rows on a stick-up, 6 on a burglary, alarm 40% + 10 a tier; vans 3 to 6 rows; the container 6 to 10 rows weekly; property room 7 days; T5's 25% markup and bans; heat +1 or +2 stars; fences 30%, 50%, 70% (D6). The best stick-up nets under $45,000, inside A01.

### Criterion (4): every pattern gets an original maker and model name

C's rule names all 398 house rows (script: 398 names, all distinct, each matching the pattern), and C's pattern table gives one example for each of the 75 house patterns, for every house that makes it. The 106 reason rows are not house patterns (ED-428). Every house passes Gate 3 (Criterion 2).

### XD-10

E answers Rachel's XD-10 for arms: the web/counter list by family (227 on the web, 161 counter only, 116 never sold, from the passed `sold_where`), the web's price and cash, the wait by carry, the crate to the base and its on-foot cost, and the seizure odds for Gate 45. XQ-97 asks Rachel to confirm.

### C0

| Item | Result |
| --- | --- |
| C0 a | D11: minute one, hour ten, hour fifty, customization, stakes, money, links, Era 1, each a rule or a number |
| C0 b | No row's price, stats, source or `sold_where` changes. No passed rank door moves (the black-market door sells at the counter's rank). Every clash is in the conflict register: XC-11 (SB-068's clean-only counter against Gate 4 B), XC-12 (the SmartShot against Gate 6), XC-13 (frisk ownership, roadmap and Gate 15 against Gate 19's links). MI-006, MI-077 and MI-121 are kept as adopted (ED-060) |
| C0 c | Nothing is shown in Era 1 (Gate 8 A4; XQ-99). GDD items carry their rows: the Powderkeg Arms Dealer (19.4 row 69, the story's); rows' own `doc04_row` values are untouched |
| C0 d | Every figure sits inside Gate 4: F080 (no row moves), F081 (marks by tier), F044 and I6 (discounts), I1 (fence ladder, 70% cap), I3 (no take grows with heat), I8 (colour), A01 (robbery rate). The owner's pick totals under $288,000 |
| C0 e | Criterion (2); C's codes by rule; no real maker or model name; art lines in A describe finishes, not one real product |
| C0 f | R-8: no scout is sold to, frisked or hurt; no Troop 66 weapon is offered; frisks check the player only; the carry rule's "never a minor" (Gate 7 D1) stands |
| C0 g | F: SB-002 (with both Fixes), SB-068 (with Fixes B and C), SB-067 (Gate 21's Fixes stand), SB-069 and SB-064 considered, MI-006 (all three critics' Fixes), MI-077, MI-121 (pending Rachel, marked) |
| C0 h | XQ-97 to XQ-99 are working assumptions, not decided; MI-121's rule 3, SB-069, the Era 1 marks and every site are marked pending |
| C0 i | Gates 13 to 22 read at their current versions (13 v4 and 18 v3 parked, 22 in review: their rows are assigned and any revision takes its sub-family's house, ED-427); Gates 3 to 12 as passed |
| C0 j | No competition is added; the counters' hobby wins are Gate 5's existing ones |
| C0 k | Troop 66: XQ-11's working assumption held (C0 f) |
| C0 l | No chore: restock, papers and crates are one action each (buy, pay the slip, collect); no cleaning or upkeep loop; the owner's jobs are jobs with a payoff (rank, the pick) |

**Gate 14's a1 minors, avoided here.** M-1 and M-3 (a door or question narrower than its idea): XQ-97 asks all three XD-10 parts that ED-431 to ED-433 decide. M-2 and M-6 (claims true by the numbers): every "only", "never" and "best" in D and E was checked against the tables (no house at $$$$$, the dearest row $4.95M; the best stick-up under $45,000). M-5 (pending ideas cited): SB-069 and MI-121's rule 3 are marked. M-7 (decision cites): each row cites its own ED. M-8 (labels): no rarity is written here. M-10 (screens recorded): Criterion (2). M-11 (unowned types): no notable arms type is left without a house; the types Gate 14 M-11 named (wheellock, slingshot, percussion pistol, volley gun, rifled musket) are still Gate 28's to add, and each would take Pell & Quarrel's line (period arms) by ED-427. M-13 (field slips): `maker` and `store` values come from one script and the reason code goes in `notes`. M-17 (GP rows): GP-06 and GP-16 are in F. The rest (M-4, M-9, M-12, M-14 to M-16, M-18) concern row cards, which this gate does not write.

**Scripts run before finishing (10 December 2026).** (1) Every row table of Gates 13 to 22 parsed: 504 rows (13: 76, 14: 51, 15: 50, 16: 46, 17: 45, 18: 67, 19: 65, 20: 52, 21: 38, 22: 14), all IDs unique. (2) B's maker table read back from this file: every row's serial falls in exactly one assignment or reason. (3) B's store table read back: 252 rows, each a row its gate left PENDING:G23. (4) C's names: 398, all distinct. (5) E's counts from the field maps' `sold_where` rules. Results are in Criterion (1).
