# Gate 6 (Stats, Kit Rating and the skill-versus-gear rule), version 3: findings of critic a3

Saved by the author from the critic's final report (fresh general-purpose session, Opus 5.5, max effort; 8 Dec 2026, about 46 minutes, 119 tool calls). Condensed in wording; findings, evidence and fix requirements kept.

## 1. Verdict

**REVISE.** Version 3 fixes every required finding of attempts 1 and 2 (one part of a2 R-2, trick pricing, remains as Minor M-1). Every formula, table and money figure recomputes exactly, and every cited Gate 4 row matches Gate 4's text and workbook. Two new faults, both in racing (D.1), hold the gate: R-1 (what one racing rating point means physically) and R-2 (racing's Real Deals placed at T4). 15 minor findings.

## 2. Acceptance criteria

- **(1) Met.** D.1 to D.9 cover C.8's eight rows; weights sum to 1 and slot points to 100 in every row; player, crew, gear, wear and repair modelled.
- **(2) Met.** H recomputes: 1.71%, 14.19%, 38.94%, 53.74%; 38.9% at skill 2; 50% one ladder down; 0.95% against base 9; best-of-5 0.0049%; stock with trick 3.08% (1 in 3,597 finals); racing stock 1.48%; Citizen Strike KR 69 and 28, $15.5M charges, $18M host and rig; $13.2M crew = 26.4 h and 6.6 h. C2.3 now passes by construction (4 > 2); the real test moves to field 10's conversions (O-1). Two H figures do not follow (M-8); F's "98 in 100" is 97 in the bots and Death Race (M-7).
- **(3) Not met.** The band is marked. D.1's placement of racing's Real Deals at T4 changes C.8 ("Syndicate 'Real Deals' ... sit at the top of the KR range") and C.11 ("Tier 3 cars are fully built") without a proposal mark, while the header, J and ED-122 claim racing keeps C.8 and C.11 (R-2).
- **(4) Met except racing parts.** No combination escapes the band (chrome, power sneakers on chrome legs, unique kit, sponsor parts, stickers, crew training, tricks). The physical meaning of a racing rating point is unusable (R-1). Gaps M-1, M-5, M-6, M-14.

**C0.** (a) met; (b) not met (R-1, R-2), all else holds; (c) met; (d) met with minor exceptions; (e) met; (f) met, no content hesitation; (g) met; (h) met for the band, not for racing's Real Deals; (i) met, Gates 1 to 5 stand; (j) not applicable; (k) met; (l) met.

**Earlier required findings.** a1 R-1 to R-4 fixed; a2 R-1 fixed; a2 R-2 fixed except trick pricing (M-1); a2 R-3 fixed by construction (weighted KR). a2 minors fixed or on the ledger.

## 3. Required corrections

**R-1. Racing's "one rating point" cannot be built (D.1; medium).** D.1: "One rating point is 5% of that rating's physical output". A full G5 build (+10) adds a flat 50% to every car. Roster v3 (108 street vehicles): 90 have Max Tuned HP more than 50% above stock, median about +160% (JDM-36 210 to 810 hp in the roster but 315 under D.1; DOM-11 75 to 650; MOT-06 +1,350%); 17 gain less (EUR-25 1,775 to 2,200, but D.1 gives 2,663; EUR-26 +10%). GDD section 8: $2,500 shitboxes into triple-nitrous monsters; Tier 1 Boomers' 1968 Corvettes "hiding 1,000-hp drag motors" (DOM-12 360 to 1,020 in the roster; D.1 allows 540); Tier 2's 900-hp muscle; Tier 3's 1,400 and 1,500-hp kings. SB-027 (Gate 63): "Any engine into any car". D.1 gives a point three sizes: a base point is 85 PI; a gear point moves PI by a tenth of the headroom to 999; any point is 5% of output. So the base-cap restrictor has no defined size (EUR-25 restricted to base 6 keeps 1,420 hp by the 5% line, against JDM-36's 210 at base 6; or PI 660 by the base formula). D.2 shares the problem. Gates 63 and 64 would build parts on a flat percentage or contradict this gate. **A fix must show** either what one racing rating point means physically for base and gear, consistent with the roster (a full build reaches its roster ceiling), the PI readout, the restrictor (a car restricted to base b performs like a stock car of base b) and engine swaps; or the flat 5% struck for racing, the roster's stock and Max Tuned figures named as Gate 63's binding range, and how d's claims (2-point kit gap, C2.3, C.8's stock player) are read when physics decides the race. The same edit can settle XF-427.

**R-2. Racing's Real Deals sit at T4, against C.8, C.11 and the gate itself (D.1; medium).** D.1: "Tier 3 the Racing Kings (T4), the Night Stalker and the sanctioned finals (T5)". The GDD's "Tier 3 — Apex Syndicate Racing Kings ('The Real Deals' — Hardest Mortal Bosses)" include Troop 66's cookie van. Contradicts C.8, C.11, Gate 6's C.1 (Real Deals at KR 100 in T5) and A (Troop 66 at the top of T5 in every game), and the header, J and ED-122. At T4 a build above KR 80 is refused, so the kings can never be fully built, and their pink slips give at most G4 parts. C.11's stock-cannot-win holds either way (4.1% at T4, 1.7% at T5). **A fix must show** either the Racing Kings at T5 at KR 100, the Night Stalker as T5's secret boss, the lower tiers spread over T1 to T4, and C.1, A, J and ED-122 consistent; or the T4 placement marked as a proposal for Rachel in F and ED-122, with A and C.1 corrected.

## 4. Minor findings

- **M-1.** Pricing a trick item on the C.6 family does not make it dearer for safari kit, chrome, the war rig (same price), or Citizen Strike hosts and rigs and low-grade crew training and tuition (cheaper; a host would fall below F040). G's "differ only in spread" also forbids a trick item at its own price. Fix: one rule inside each family's 25% band (a trick item priced above every trick-free item of its grade and slot; hosts inside F040); add tricks to what a dearer item may buy.
- **M-2.** E's Gate 92 wear check omits A10 (T5 charges cost $7.75M to $15.5M a match; buying smarter $1.55M a match against A10's S1 $60k an hour).
- **M-3.** D.3 still lets the $500 Shoe-Shine Throne restore competition shoes; E says fashion only.
- **M-4.** Chrome "torso" and ED-124's "frame" are not SB-009 slots (skull, eyes, ears and voice, jaw, spine, heart and lungs, skin, left arm, right arm, hands, legs and feet); arm-pair price unclear; chrome is not dearer than safari kit.
- **M-5.** G does not say how the 25% band is clipped at single-price rows; F050 missing from the list.
- **M-6.** Clutch gets points but has no weight in d or KR; give Gate 55 a rule.
- **M-7.** F's "98 in 100" fails for bots and Death Race (base below 4 hits the floor of 1): 3.1% a game.
- **M-8.** H's Granny "stock row" ignores the draft's one trick (say 1.7% is "on stats"); the mid kit's "$350k" matches no KR-50 kit ($240k with G2 training, $490k with G3; cheapest $180k).
- **M-9.** D.1, D.3 and D.9 say "the mean", not the d-weighted mean.
- **M-10.** F006's "training, gear and chrome" narrowed to training without a record.
- **M-11.** The Nerve-bar penalty exists only in street duels; sanctioned racing and the Death Race need the C.3 form.
- **M-12.** The GDD's Open Tier "99-rated set-shots" cannot exist under C.1's caps; Gate 58 needs a reading of single-rating display.
- **M-13.** Cradle Carnage's Signature Specials, freeze combos, shields and special racks not placed under the trick rule.
- **M-14.** C.15's S-rank gear has no place in G.
- **M-15.** Tier IV does not say whether it checks the hunter's KR or the mech's.

## 5. Optional suggestions

O-1 ask each spec's field 10 to convert at least one skill into rating points with a number; O-2 a cheaper first step for Citizen Strike (G1 host and G2 rig, no charges, KR 22 for $1.3M); O-3 say open-world stat values belong to the weapons gates and Gate 27.

## 6. What the critic read

The brief; program v5; roadmap v7 (C0, K1 to K4, Gates 6, 13 to 15, 19, 21, 25 to 27, 29 to 34, 47, 55 to 58, 63, 64, 66, 67, 69 to 73, 78 to 81, 92); Gate 6 v3 in full; findings a1 and a2; decisions log (named rows, ED-113 to ED-130); conflict register; ledger XF-414 to XF-437; Appendix C v2.12 (C.5, C.6, C.8 to C.11, C.13 to C.16); Appendix D v1 (SB-008 to SB-010, SB-017 to SB-022, SB-027 to SB-031, SB-036 to SB-039); Gates 1, 2, 4, 5 in the parts named; roster v3 every row; GDD v2.12 sections 7 and 8; map ideas MI-060, MI-075, MI-085, MI-087. Own scripts for every table, odds, stock cases, Citizen Strike KRs, bot ladder, slot sums, prices, roster tuning gains, KR-50 kit costs. Not read: DOC-04 and story files, map gates, Gate 3 in full, Gate 4's simulation, earlier Gate 6 versions.

---

Verdict: REVISE. R-1 racing's rating point; R-2 racing's Real Deals at T4. M-1 to M-15 as listed.
