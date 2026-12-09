# Gate 6, version 5: findings of critic a5

Fresh general-purpose session, Opus 5.5, max effort. About 28 minutes, 128 tool calls. Returned as text; saved by the author.

## 1. Verdict

**REVISE.** One required finding holds the gate.

Version 5 fixes attempt 4's R-1 and R-2, and every earlier required finding on the terms each set, except part (3) of a2 R-2.

- Recomputed and holding: C.3's curve, C.4's table, C.5, every row of H, the best-of-5 figures; racing 0.158% and 0.287%; Death Race 1.27%; Citizen Strike KR 69, KR 28, $15.5M and $18M; Concrete Jam $240k mid kit, $4.4M a player, $13.2M for three, 26.4 h at A07 Stage 2 and 6.6 h at Stage 3; every slot table and weight set; all 108 racing rows against roster v3 (0 mismatches, 39 over 830); every Gate 4 row cited.
- The one failure (R-1): in street racing a trick counts toward the bracket's fixed Speed cap but not toward the 170-Speed street refusal, which is what holds racing's in-class gap. The street in-class gap reaches 4 rating points and Gate 2's C2.3 fails there (4 is not larger than 4).
- Minor findings: 8.

## 2. Acceptance criteria

**(1) Every C.8 game has its stat list and KR formula: met.** D.1 to D.9 cover C.8's table (street racing; Death Race and Cradle Carnage; Concrete Jam; bowling and darts; Bolt Club, Smelter Pit and Bantam Circuit; the dojos; safari and world bosses; dance and skate; Citizen Strike). Each has ratings whose d weights sum to 1; slots summing to 100 per rating (script-checked; Build weights sum to 1); a KR formula; brackets; the meaning of one rating point; wear. Player, crew (A; F006 training) and gear modelled. Wear and repair in E (store 30%, base bay 15%, max-condition loss, consumables, lapsing training). One gap: the Death Race's two-part KR (M-2).

**(2) The worked example: met.** H recomputes: 1.71%, 14.19%, 38.94%, 53.74%; 38.9% at skill 2; the T3 coin flip; 0.947% at base 9; 3.08% with a trick; best-of-5 1 in 20,436 and 1 in 3,597. C.8's claim holds: person games 98.3 in 100; bots 97 in 100 (3.08%; 2.66% against Frame-Perfect); Death Race 98.7; racing 99.84, or 99.71 with a trick, in any format. C2.3 testable, except street racing (R-1).

**(3) Changes to C.8 marked as proposals: met.** The band (header, F, ED-113, with a veto fallback keeping racing's refusal and restrictor). Nothing else amends C.8.

**(4) Ranges: not met for street racing (R-1); otherwise met.** G gives the ranges, points by grade, spread rule, price bands clipped at Gate 4, trick items priced above trick-free ones, condition loss, wear ±50%, S-rank, unique kit, sponsor parts, tricks, keys. K3 holds. Stacks (chrome, unique kit, sponsor parts, stickers, crew training, person/machine tricks) do not escape the 2-point gap, except the street-racing trick. Death Race gap about 3 points, C2.3 still passes (M-2).

**C0:** (a) depth met; (b) canon met (C.5, C.6, C.8, C.9, C.11, C.14; XD-07; ED-011; MI-075 Fix; MI-060, MI-085, MI-087; roster v3); (c) era met (XF-414); (d) numbers not met for street racing (R-1), Gate 4 rows F001-F009, F016-F020, F039-F042, F050-F053, F059, F063, F067, F080, F090-F092, J8, A07 match (small points M-4, M-6); (e) originality met (M-3); (f) limits met, no content hesitation for Rachel; (g) ideas met (SB-020; no map idea lands in Gate 6; MI-075 Fix in A); (h) proposals met (ED-113; JDM-14 a reading for Gate 61); (i) stands met; (j) not applicable; (k) Troop 66 met; (l) no chores met.

**ED-131's deferral** to Gates 63, 64 and 66 passes R-3's deferral test.

**Earlier required findings:** a1 R-1 to R-4 fixed; a2 R-1 fixed; a2 R-2 fixed in person and machine games, part (3) fails in street racing (R-1); a2 R-3 fixed for bots and rig, Death Race's two-part KR opens a similar gap (M-2); a3 R-1, R-2 fixed; a4 R-1 fixed; a4 R-2 fixed.

## 3. Required corrections

**R-1. In street racing the trick is not counted in the 170-Speed refusal, so the street in-class kit gap is 4 points and C2.3 fails.**

D.1: "a street rival refuses a car more than 170 Speed faster than their own. So the kit gap a skill must beat is 2 rating points"; "Each street competitor may carry one (C.6), counted as 170 Speed toward the cap." C.6: "The in-bracket kit gap stays 2 rating points, because the trick and the gear share the same 20 KR." B: "2 rating points in every game."

T5 example: rival 1,500 Speed, no trick. Challenger 1,670 is not refused; carries a trick: 1,840, under the 1,850 cap; both above floor. Gap 2 + 2 = 4 points; faster side wins 76.9% at equal skill against field 15's 64.6%. C2.3 passes only when summed skill edges exceed the kit gap; 4 is not larger than 4. Open against any rival at or below cap − 340 (490, 745, 1,000, 1,255, 1,510). Affects every street duel against a trickless rival, and a King with one against a player without. Sanctioned racing and the person and machine games hold at 2. Claim also in C.4, I's Gate 2 row, ED-128's reason, ED-129.

Required because Gates 59 and 61 would build the refusal on Speed alone and Gate 59's field 15 would copy 2 against a real 4. This is a2 R-2 (3) again in racing's class.

**A fix must show:** a street rule holding the in-class gap at 2 with a trick carried (e.g. a rival refuses a car whose Speed plus 170 for a trick is more than 170 above the rival's own Speed plus 170 for theirs); B, C.4, C.6, D.1, G's tricks row, I's rows for Gates 2, 59, 61, 62, ED-122 and ED-128 consistent; or the gap stated as 4 and C2.3 redone by a rule change so it passes.

## 4. Minor findings

- M-1. B: "A trick carried adds 20 KR to it" contradicts C.6 and ED-128 ("never counts toward the floor"). Write "counts 20 KR toward the band-top check only".
- M-2. Death Race in-bracket gap is not 2: KR half car Build, half rig KR, but d's car half reads Speed. With a 170 class: Build 100 + G3 rig (KR 60; combined 80) against Build 100 + G5 rig in a car 170 faster = 3 points (71.1%). Without a class: 2.4 to 2.9 points if fade reads the car's Build; up to 3.8 if it reads the combined KR. D.2 states neither. C2.3 passes in every reading. Fix: check each half on its own (car Build floor with a class, rig KR in band: 1 + 1 = 2), or state the gap for Gate 66.
- M-3. D.1 quotes C.9's "DANGER TO MANIFOLD" (film-series line); XO-29 and ED-058 replace it with "BOOST GREED DETECTED". Cite ED-058's line.
- M-4. C.1's buy-in column vs Gate 4: F020 prices Apex and Death Race at $1M+ per entry (A06, A09), column puts Death Race T3/T4 at F017/F018; sanctioned T1/T2 racing has no clean band (F016 pays dirty; F018 names only Smelter Pit and Concrete Jam); Citizen Strike Granny tier buys in on F039 ($100k). State that a game's own Gate 4 row governs (Gates 62, 66, 71, 92).
- M-5. Team aggregation in d unstated. A's "one star cannot carry two stock players" holds if d takes the members' mean (17 with two 3s against three 17s: d −9.3, about 7%), not under per-matchup or best-player readings. Give Gate 55 the rule.
- M-6. E's "T5's floor needs about $2.95M carried": four Overclocks and two Defibs ($2.7M) reach KR 79.8, rounding to 80.
- M-7. B's readout gives Real Deals at base 9 a 95; GDD shows "99 OVR" and "99-OVR". Joins XF-449 for Gate 58.
- M-8. F090 prices tuition "per style" but D.6 and G make tuition one graded slot. Say what a style's price buys and what a second style adds (Gate 70).

## 5. Optional

- O-1. Simplest R-1 fix: in street racing a carried trick counts as 170 Speed toward both the cap and the refusal.
- O-2. Night Stalker's talon-cables and jump-rams: say "one trick, two named effects, 2 points in all".
- O-3. H's racing case uses "a king who carries none" while D.1 gives every King a trick; say it is the bounding case.

## 6. Read

Brief; program sections 1, 2, 3, 7; roadmap v7 (C0, K1-K4, Gates 6, 34, 59, 61, 62, 66); Gate 6 v5 in full, racing table, v4 archive diffed; findings a1-a4; research reports; decisions log (ED-011, ED-058, ED-113-131); ledger; conflict register; Appendix C v2.12; Appendix D v1; idea ledger; Gates 1-5 relevant parts; roster v3; GDD v2.12 sections 7 and 8; map idea ledger. Not read: DOC-04 and story files, map gates, Gate 4 simulation, Gate 6 v1-v3, roster service and industrial sheets in detail, the Claude Doc.

**Verdict:** REVISE. **Required:** R-1. **Minor:** M-1 to M-8.
