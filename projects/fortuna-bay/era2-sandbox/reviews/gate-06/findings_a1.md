# Gate 6 (Stats, Kit Rating and the skill-versus-gear rule), version 1: findings of critic a1

Saved verbatim in substance by the author from the critic's final report (fresh general-purpose session, Opus 5.5, max effort; 8 Dec 2026, about 45 minutes, 138 tool calls).

## 1. Verdict

**REVISE.** Four required corrections.

The core model holds and is easy to check: the penalty curve, the win-chance table and the worked example's rows follow from the stated formulas; the band is marked as a proposal for Rachel; most of Gate 4's prices are matched.

Four things would make later gates build something different:
- Street racing's KR lets a stock car sit at a bracket's band top. That breaks C.8's and C.11's gear gate, and it is not marked as a change to C.8 (R-1).
- Chrome effects, maker set bonuses and the power sneakers' buffs have no range or rule, so they get past the band (R-2).
- Three price ladders contradict Gate 4 (R-3).
- Two games in C.8's table are not fully modelled: Concrete Jam's crew training, and Citizen Strike's rule for turning money into ratings (R-4).

## 2. Acceptance criteria

**(1) Every game has its stat list and KR formula: partly met.** All eight C.8 rows have a section D entry (D.1 to D.9); weights sum to 1; slots feeding each rating sum to 100 (all but racing). Section A models player, crew and gear; section E covers wear and repair. Not met: Concrete Jam's crew training (R-4a); Citizen Strike's rig-value KR cannot be turned into per-rating bonuses (R-4b); racing's rating-point conversion contradicts its own formula (R-1b); darts has three ratings against the 4-to-8 rule (M-5).

**(2) Worked example: met, with one error.** Section H shows stock, mid, band-floor and fully kitted crews against the Real Deals, the stat gap, what skill closes, base ratings, a T3 comparison, Citizen Strike, and money and hours. The mid row's KR is 60, not 50 (M-1); conclusions survive.

**(3) Any change to C.8 marked as a proposal: not met.** The band is marked (header, F, ED-113, I). Racing's PI-class brackets (ED-116) are a second, unmarked change to C.8 and C.11, while the deliverable calls the band "the one change to C.8" (R-1a).

**(4) Ranges for catalogue gates: partly met.** Section G gives grade shares, spread, price within 25% of a ladder, repair and wear bounds, unique kit at G5 inside the band, rule-breakers with no points. Grade windows never overlap, so K3 can be met for points. Stickers, sponsor parts (G3, bound) and the T17 prototype (G5) stay inside. Not met: non-point gear effects are unbounded and the chrome slot has no points (R-2); shoe, chrome and war-rig prices contradict Gate 4 (R-3); crew training and Citizen Strike items have no ladder (R-4).

**The math, recomputed.** Penalty gap 2 + 0.15 × shortfall gives 3.5, 5, 8, 11, 14: correct. Win chances 50.0, 57.4, 64.6, 71.1, 76.9, 87.5, 95.3, 98.5%: correct. Section H rows from their stated KRs: −13.5 → 1.71%; −6 → 14.19%; −1.5 → 38.94%; +0.5 → 53.74%: correct, as are "38.9%", "6 in 7" and the T3 coin flip. $7.2M crew = 14.4 hours at A07 S2, 3.6 at S3. C.8 holds as a strong tendency in every game except street racing (1.7% per game; 0.95% against base 9; at most 3.1% base-10 stock against base-8 champion; about 0.005% over a best-of-5). C2.3 becomes testable (kit gap 2 rating points, skills at least 3), with caveats M-3, O-1 and R-1b.

**C0.** (a) Depth met in substance; gaps M-12, M-10. (b) Canon not met: racing contradicts C.8 and C.11 with no register entry (R-1); XD-07, C.5, C.14 keys and MI-060 hold. (c) Era: no DOC-04 19.4 rows (M-10); nothing shown in Era 1. (d) Numbers not met (R-1b, R-3, M-1); bots F007 to F009, buy-ins, F039/F040, F041/F042, F059, F090 and A07 match. (e) Originality met; "the Blob" is now the Slurry (M-7). (f) Limits met; cite ED-011 for Troop 66 (M-14). (g) Ideas met: SB-020 carried; no map idea lands in Gate 6; no carriage record (M-9). (h) Proposals partly met (R-1). (i) Passed gates stand; Gate 6 must change to fit Gate 4's F001 to F005 and J8 (R-3); M-11 on income; Gate 5 T12 defines no five tiers (M-7); XG-119 (M-8); roster v3 renamed in place on 7 Dec with no PI or price change (M-9). (j) Not applicable. (k) Partly met (M-14). (l) Partly met (M-12).

## 3. Required corrections

**R-1. Street racing: stock vehicles reach a bracket's band top, so C.8's gear gate fails, and the change is not marked; racing's rating-point conversion contradicts its own formula.**
(a) With KR = (PI − 400) ÷ 5 and PI classes, stock cars enter T5 with no shortfall (JDM-29 PI 812 $41.5k; JDM-06 PI 804; MOT-09 superbikes PI 835 $17.2k) or sit at the band top as bought (JDM-30 PI 905; DOM-13 PI 935 $185k; EUR-10 PI 912; MOT-12 PI 902 $26.5k). The intro pink-slip car JDM-36 (PI 645) sits at the top of T2. Such an entry has d = 0 against a built champion and wins 53.7% with perfect play, with no part fitted. This contradicts C.8 ("a stock player against a fully kitted champion loses even with perfect play") and C.11 ("Tier 3 cars are fully built, so you cannot win them with a stock car"), and makes C.9's parts useless for cars over their class cap. The deliverable says the opposite in the header, section F and ED-113; no proposal mark, no conflict-register entry.
(b) "One rating point is 10 PI" contradicts the formula, under which one rating point is 10 KR = 50 PI.
A fix must show either a racing KR and bracket rule under which no stock vehicle reaches a bracket's band without parts (for example KR measured on the PI that parts add, or the floor checked on the build), or the change marked as a second proposal for Rachel amending C.8 and C.11 with ED-116 updated, a register entry and the "stock still loses" claims corrected; either way one PI-per-rating-point figure that follows from the formula.

**R-2. Gear effects that are not rating points have no range or rule, so they escape the band.** SB-009 chrome parts (steel jaw "cannot be knocked out", second heart "revive once", reflex booster "slow-motion on sprint", stabiliser "no recoil sway", pneumatic calves "double jump"); SB-010 maker sets ("Hōsei three-set: flawless aim; Volkov three-set: knockdown immunity"); row 110's power sneakers, whose buffs XO-02 keeps (Space Force Ones' "30-ft moon-gravity vertical leaps", "zero-fall-damage hover landings", fielded by a Concrete Jam playoff team in GDD section 8); moveset costumes (row 107, Gate 33); combat drugs (Gate 32). Section I's "the band caps every stack, chrome included" is not true. The chrome slot is undefined: D.6's chrome slot has no points while the other slots already give 100; D.3 and D.7 have none though ED-118 allows chrome there; SB-009 has twelve body slots. A fix must show a rule for every non-point effect in every C.8 competition (off, banned in sanctioned brackets, or allowed under a stated bound), the chrome slot's points, ratings and ladder in every game ED-118 opens, and section I corrected.

**R-3. Three price ladders contradict Gate 4.** (a) The Death Race rig ladder starts at $25k and $100k, against J8's "Tier 3 to tier 5 gear prices ($400k to $5M a part)". (b) F001 to F005 price "Gear and stats ... (armour, chrome, weapon mods, sneakers)" at $25k to $5M per slot; section G puts Concrete Jam stat shoes at $1k to $400k and dance and skate at $100 to $40k, and the 25% rule then excludes F004/F005 on the court, every F tier in dance and skate, and every F tier on the dojo ladder chrome would use. ED-120 wrongly says Gate 4 has no row for Concrete Jam kit. Shoe ladders do not line up with F125 to F128 (general release is G0 yet a G1 dance shoe costs $75 to $125; no Gate 4 band holds a new stat shoe at $3.75k to $6.25k). A fix must show one price per item across Gates 4 and 6, the rig ladder inside J8, stat shoes and chrome priced on F001 to F005 or split in a stated, recorded way (for example competition shoes as their own family, F001 to F005's sneakers as row 110's power pairs under R-2), and how a shoe's grade relates to its F125 to F128 release price.

**R-4. Two games are not fully modelled.** (a) Concrete Jam's crew training (C.8 "jerseys and crew training"; C.10 Hang Time's "crew training packages"; Gate 55's deliverable; C.6 and F006 crew upgrades, "Direct stat increases for the crew", $50k to $2M per member per tier) has no slot, points or ladder; as a slot it needs points, and as a base raise it sits outside the band. (b) Citizen Strike's KR is "the rig's value", but section B builds bonuses from graded slot points; the five slots have no grades or graded prices (F050 to F053 are single figures); "the rig" is undefined (host alone, F040, or all five); consumables' counting is unstated. A fix must show crew training's slot or base-rating rule with points, ladder (from F006) and band treatment, and one Citizen Strike rule from money to per-rating points with what the rig includes.

## 4. Minor findings

- **M-1.** H's mid row: G3 on every slot is KR 60 (effective 12, d −5, 20.6%; one ladder down 57.4%), not 50; or keep KR 50 and describe a kit that gives it.
- **M-2.** "Never" and "every time" are used for 1.7%; state the residual chance in F and the best-of-5 figure (about 0.005%) for Citizen Strike.
- **M-3.** The skill scale: perfect play is 4 while sums run 3 to 5 against fixed AI skill 3 and 3.5 (46.3% to 61.1% with equal kit); GDD calls the dojo and Bolt Club Real Deals "Frame-Perfect Bosses"; "at most 5" is not what stops a stock win. Tie AI skill to each game's sum or fix the sum.
- **M-4.** Wear is subtracted twice (B's KR "after wear" and A's "− wear").
- **M-5.** Darts has three ratings against the 4-to-8 rule.
- **M-6.** G's 40% spread floor excludes the Concrete Jam shoe (100/100/60) and the dance outfit (33%).
- **M-7.** Labels: A's "(D.4)" is D.6; C.1's "(D.6)" is D.7; D.2 is Gate 66; D.4 is Gate 69; I's Gate 12 row quotes Gate 34's acceptance (2); "Gate 97's spreadsheet" is Gate 92's; T12 defines no five tiers; shoes crease from section 7's sludge and blood, and the "Crease Police" are the Deadstock Cartel (section 5); grails are F067 ($15k); "the Blob" is the Slurry (XO-31, ED-060); hypercars run PI 895 to 999; street PI runs 240 to 999; the Velvet Major is the whole championship; Sources omit F128.
- **M-8.** XG-119's gear gate is not stated (a sponsor challenger checked against the event's bracket like any entrant).
- **M-9.** No self-check record (SB-020's carriage and critics' notes, the decisions, roster v3's in-place renames with no PI change).
- **M-10.** No DOC-04 19.4 rows or eras (rows 51 to 53, 107, 110, 116, 118).
- **M-11.** "No income figure changes" is not shown (G5 Death Race armour repair $1.35M an event at a store, ammo on a ladder to $5M, tyres 5 to 15% a race). Show an hourly wear cost at T5 or flag it for Gate 92.
- **M-12.** The weekly tuition and conditioning session is undefined (what, cost, time, payoff).
- **M-13.** SB-022's Nerve gear (mirror charm, seat) and SB-030's factory-set bonus sit outside PI.
- **M-14.** Cite ED-011 for Troop 66 in T5 (no scout injury scored; the troop can win); carry MI-075's critic A Fix ("no Troop 66 member is ever a champion whose skin is taken").
- **M-15.** The safari haul rig has no ladder; "2% of the tier price per hunt" does not say which tier.
- **M-16.** MI-075's champions' skins are given stats; Gate 25 (5) says skins carry no combat stats unless a rule says so.

## 5. Optional suggestions

O-1 compare C2.3 in rating points, converting once; O-2 say whether brackets cap base ratings; O-3 a sculpted height leaves ratings as created; O-4 Gill Bates's auto-aim smart-rifles: gear or cheat; O-5 Musicality reads as skill; O-6 map the GDD's "99-OVR" onto the kit card; O-7 items of one grade, slot and price differ in spread, durability only with price; O-8 levelling through paid bracket play (P4); O-9 an injury term for Gate 7, with ED-011; O-10 whose base ratings apply when piloting a host; O-11 the roadmap's Gate 6 entry credits critic A, it was critic B; O-12 the penalty is continuous at 0.05 per KR.

## 6. What the critic read and did not

Read: the brief; program sections 1 to 3 and 7; roadmap C0, K1 to K4 and the entries for Gates 6, 7, 12, 25, 29 to 34, 55, 66 to 73, 80, 92, 97; the deliverable twice; the decisions log (ED-002, ED-011, ED-019, ED-060, ED-111, ED-113 to ED-121); the conflict register; Appendix C v2.12 (C.6, C.8, C.9, C.10, C.11, C.14); Appendix D v1 (SB-009, SB-010, SB-020 in full; lines of SB-022, SB-030, SB-036, SB-039; the vote table); SB-020's votes; Gate 1 (XG-021 to XG-023, XG-052, XG-058, XG-080, XG-119, XO-02, XO-04, XQ-02, XQ-11, landing tables); Gate 2 (P4, P5, P13, fields 10 and 15, C2.3, session 6 addendum); Gate 3 (B1, XO-01, XO-02, XO-04, XO-31); Gate 4 (A01 to A17, D, F rows, J8) and workbook; Gate 5 (T5, T12, T17, B); roster v3 PI and prices against the pre-rename archive; GDD v2.12 sections 7 and 8; map ledger MI-060, MI-075, MI-085, MI-087; the map audit log and gates folder.
Not read: DOC-04 and story files directly; the map gates' texts; SB-008, SB-017, SB-028, SB-031 in full; Gate 4's simulation; the review files of Gates 1 to 5.

---

Verdict: REVISE

R-1: Street racing: stock vehicles reach a bracket's band top, so C.8 and C.11 fail, unmarked; "one rating point is 10 PI" contradicts the formula's 50 PI.
R-2: Non-point gear effects (chrome parts, maker sets, power sneakers, movesets, drugs) have no rule and escape the band; the chrome slot is undefined.
R-3: Prices contradict Gate 4: war-rig G1 and G2 below J8's $400k; stat-shoe and chrome ladders and the 25% rule conflict with F001 to F005 and do not line up with F125 to F128.
R-4: Concrete Jam's crew training has no slot or rule; Citizen Strike's rig-value KR has no mapping to per-rating points.
M-1 to M-16 as listed in section 4.
