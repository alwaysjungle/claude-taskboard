# Gate 6, version 4: findings of critic a4

Saved by the author from the critic's final report (fresh general-purpose session, Opus 5.5, max effort; 8 Dec 2026, about 34 minutes, 155 tool calls). Condensed in wording; findings, evidence and fix requirements kept.

## 1. Verdict

**REVISE.** Version 4 fixes every required finding of attempts 1 to 3 in the terms each set. Racing runs on one measured unit read from roster v3; Build sets the floor and Speed the cap; the Racing Kings sit at T5; the physics is deferred under ED-131's five rules. Every person-game figure recomputes exactly; all 108 racing rows match roster v3 (0 mismatches, 39 over 830); every cited Gate 4 row matches text and workbook. Two faults hold the gate: R-1 (racing's stock-versus-King result depends on contest length, nursing and the street trick) and R-2 (section A's "kit or skin" forbids the Troop 66 van's pink slip). 11 minor findings.

## 2. Acceptance criteria

(1) Met, with one gap (racing's Build has no weights, M-1; D.2's half weight, M-2). (2) Met: H recomputes (1.71%, 14.19%, 38.94%, 53.74%, 38.9%, 50%, 0.947%, 3.08%; racing 5.47% at 90 s, 0.98% at 180 s, drag 0.158%); the general racing claim fails for short formats (R-1). (3) Met for the band; at risk in racing (R-1); fallback M-11. (4) Met: K3 holds; no stack escapes the 2-point gap. C0: (b) not met (R-1, R-2), all else holds; (c) met through XF-414; (d) met except R-1 and M-6; (e), (f), (g), (h), (i), (k), (l) met; (j) not applicable. ED-131's deferral is explicit, owned, bound and logged; loose ends M-1, M-4, M-10; format length deferred to Gates 59 and 62 silently (R-1). Earlier required findings a1 R-1 to a3 R-2 all fixed (a2 R-2 fixed for person games; racing's trick case is R-1 here).

## 3. Required corrections

**R-1. Racing's stock-versus-King result is bounded only in launch formats.** Fade gives a 15-second grace window, then C.3's figure rising every 20 s to 20. By H's method a stock EUR-25 against a King at rule 4's minimum wins: 15 s or less 38.9%; 30 s 25.9%; 45 s 18.0%; 60 s 12.5%; 90 s 5.5%; 180 s 1.0%. Open inputs: (a) format length (C.11's quick duel, the GDD's point-to-point sprints, SB-025's Crew Battle legs, Top Speed Runs, the Gauntlet's five duels; Gates 59 and 62 set lengths, unbound); (b) nursing, unbounded (a 20 s delay lifts the 90 s sprint to 13.6%); (c) the street trick, free below the floor (stock car with a 2-point trick wins 9.5% at 90 s and 53.7% at 15 s); the Kings' own trick is unstated. The Death Race's car half: at equal car Speed a stock entrant wins 7.2% of a 90 s race. The header, J, H and F's racing claims do not follow. **A fix must show** that in every format a below-floor car can enter (SB-025's eight, each Crew Battle leg and Gauntlet duel, the Death Race's car half) a stock car with perfect play loses at least as often as F states, counting nursing and the trick; bound the fade window (from the line in every format, a share of the format's length, or a minimum length binding Gates 59 and 62, logged and listed in I); place nursing inside the 4-point skill sum or bound and count it; state whether the Kings carry a trick or count it; restate F per format and have rule 5 name the formats it covers.

**R-2. Section A's Troop 66 line forbids a pink slip that canon requires.** A: "No Troop 66 member is ever a champion whose kit or skin is taken (MI-075, critic A's Fix)"; the Fix says "skin". A car and its parts are racing's kit, and D.1 places the troop's van among the Kings. C.11: "you race for pink slips. Win their car." GDD section 8 Tier 3: players must claim the pink slips of all major syndicates, including Troop 66's cookie van. SB-024: the van is raced against, never recruited, no scout hurt. **A fix must show** A's line limited to skins, or the van stated as won by pink slip under ED-011, with D.1 consistent.

## 4. Minor findings

- M-1. Racing's Build cites B's d-weighted mean but has no weights; state them or a plain mean.
- M-2. D.2's "half weight" has nothing to halve; write the car half as 0.5 × (Speed gap ÷ 85 − penalty) plus the rig's weighted gaps.
- M-3. Death Race and Cradle Carnage chassis off the street sheets (IND-01 backhoe PI 330 at 25 mph) are not on the street scale; Gate 63 with Gate 66 measures them.
- M-4. The car-part ladder labelled "mid-class" already spans F041's floor to F042's hypercar ceiling.
- M-5. B's "weighted gear bonus can never pass band top ÷ 10", ED-129's wording and G's "base 8 only from T4 play" do not fit racing.
- M-6. E's "at least $7.75M" is a KR-100 player's figure; T5's floor needs about $2.95M of charges.
- M-7. The Night Stalker is outside rule 4; his talon-cables and jump-rams are not placed under the trick rule.
- M-8. The Nerve seat and Durability have no stated effect in racing (C.9's roll cages); the seat's Nerve effect is not named a trick.
- M-9. Drag is 0.16%, not 0.1%; JDM-14 as the Stalker tier's prize is a reading for Gate 61; the Tier 1 hypercars sit under "suburban sleepers".
- M-10. Section I's Gate 63 row lacks ED-131's rules; no Gate 64 row.
- M-11. F's veto fallback does not say whether racing keeps the street refusal and the restrictor.

## 5. Optional

O-1 a pink slip is one race, so consider a per-race target near 1.7% or a rematch rule for Gate 62; O-2 say why the Speed class is racing's bracket under C2.3; O-3 SB-010's Sawbones "better than new" parts: a hidden grade, never above G5.

## 6. Read

Brief; program v5; roadmap v7 (C0, K1 to K4, Gates 6, 10, 55 to 66, 75); Gate 6 v4, v3 diff, racing table (all 108 rows recomputed); findings a1 to a3; the research folder; decisions log; conflict register; ledger's Gate 6 rows; Appendix C v2.12; Appendix D v1; idea ledger; Gates 1 to 5 in the parts named; roster v3 street, master, service and industrial sheets; GDD v2.12 sections 7 and 8; map ideas. Own scripts for all figures. Not read: DOC-04, map gates, Gate 4's simulation, Gate 6 v1 and v2.

---

Verdict: REVISE. R-1 racing result bounded only in launch formats; R-2 Troop 66 "kit or skin". M-1 to M-11 as listed.
