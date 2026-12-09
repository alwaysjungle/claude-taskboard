# XE-01 (Gate 6): the pattern researcher's report

Saved by the author from the agent's returned text (the agent could not write files). Condensed in wording; claims kept.

## Each required finding, traced
| Finding | Root cause | Written in |
| --- | --- | --- |
| a1 R-1 stock cars reach the band | Machines had no base layer, so racing KR was the whole car's PI | v1 |
| a1 R-2 non-point effects escape | The band bounds only rating points in d | v1 |
| a1 R-3 prices vs Gate 4 | Ladders built from grades, not read from F001 to F005 and J8 | v1 |
| a1 R-4 crew training; CS money | Graded slots were the only way in; training and money got none | v1 |
| a2 R-1 hosts vs F040 | The a1 R-4b fix invented a host ladder instead of reading F040 | v2 fix |
| a2 R-2 tricks | The a1 R-2 fix charged band room, which never reaches d; bands are 20 wide | v2 fix |
| a2 R-3 machine gap 3.1 | The a1 R-1 fix: check on plain mean, d on weights | v2 fix |
| a3 R-1 racing point | The a1 R-1 fix gave a point three sizes (85 PI base; a tenth of headroom; 5% of output) | v2 fix, v3 patch |
| a3 R-2 kings at T4 | The a1 R-1 fix squeezed C.11's tiers into five brackets at the top | v2 fix |

## Why the fixes did not hold
1. Every later required finding was written as a fix; v2's racing rebuild (ED-122) alone produced three. Racing was never re-derived.
2. Fixes that read the source's own number held (F040, field 10's units, weighted check, F006); new hand translations failed.
3. Critics sample; the gate computed only what it showed. Each required fault was in what the gate never computed (stock PI, an exhaustive grade search, the roster's HP rows).

## The kind of fault
Translation: a unit-free arcade scale (SB-020) laid over sources with their own numbers, by hand conversions never checked against them. Racing and its machine spill-over: 4 of 9 required findings; Gate 4 prices and money: 3; discrete effects: 2. Racing's sources are a physics simulation (108 roster rows; tuning gain +10% to +1,350%, median +158%; 90 rows exceed +50%). In v3 a full JDM-36 and a stock EUR-25 both read PI 999 yet d makes the JDM-36 win 95%. Next fault already visible: two Racing Kings at 1,400 and 1,500 hp sit below stock EUR-25 (1,775) and EUR-26 (1,914), so C.11 rests on a Nerve penalty that exists only in duels.

## Keep, and rebuild
Keep A, B, C.1 to C.6, D.3 to D.10, E, F, G, H, I, J except G's car-part row and H's racing paragraph. Rebuild D.1 whole, D.2's car half, G's car-part row (XF-427), H's racing paragraph and ED-122; retest every racing claim elsewhere.

## What the rebuild must do differently
1. Derive racing from the roster in one unit (stock reproduces Stock HP and PI, full build its Max Tuned HP, restricted to level b performs like stock at b, stickers +1 hp, swaps move the ceiling).
2. The bracket check tests what decides the contest: a build floor (C.8) and a performance cap (C.11's "class ... close enough").
3. Racing Kings, Troop 66's van included, at T5 KR 100; the Night Stalker T5's secret boss; every source tier placed.
4. Ship the computation: a 108-row table.
5. Run the critic's checks first; close a3 M-1, M-4, M-5, M-11.

## Diagnosis
Gate 6's model is SB-020's unit-free scale applied to every C.8 game, and all nine required findings sit where sources carry their own numbers or structure that the gate translated by hand. Each fix was another hand translation checked only against its own finding. Racing, a physics simulation, was never derived from the roster. **First change:** rebuild D.1 from roster v3 with one physical unit, full build = Max Tuned, kings at T5, all 108 rows verified in a shipped table.
