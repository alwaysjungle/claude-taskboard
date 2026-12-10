# Fix brief: Gate 23, version 2 (arms makers and the arms trade)

You are revising one gate of a game-design program for a fictional open-world video game: the fictional arms houses behind its in-game equipment catalogues, and the in-game arms trade as game systems (prices, stores, progression). Repository `/home/claude/claude-taskboard`, branch `era2-program`, program folder P = `projects/fortuna-bay/era2-sandbox/`.

Edit `P/gates/gate-23_arms_makers_trade.md` (version 1 is archived at `P/working/gate-23_arms_makers_trade_v1_archive.md`). Version 1 was reviewed too early (ED-445): its report is `P/working/held_reviews/gate-23_findings_a1_held.md` (PASS, 15 minors). Gate 23 will get a fresh review once Gate 18 passes. Gates 13 and 22 have since passed (ED-446, ED-447); Gate 22 is now at version 2 (its legends need no maker; check its 14 rows still match your B table).

## Fix

1. **The held report's minors, M-1 to M-15**, each as its "Fix" line says. For M-1, move the CL sub-family and HGN.0082 / RFL.0007 to houses whose origin does not point at one real maker, and write OW's Gate 3 A5 line. For M-2, run the per-code screen now and apply ED-428's 9xx fallback to every code that matches a real code of the same kind (record it in Criterion (2)). Cheap optionals as you see fit.
2. **Gate 13 a3 M-2** (`P/reviews/gate-13/findings_a3.md`): Gate 13's Drop on G4 and G5 rows has no door. Your loyal-house drops (D3) must give it one: say that a faction drop is G1 to G3 only, or give G4 and G5 drops a door, with Gate 6 E's found-gear roll as the condition. Do not edit Gate 13.
3. **Gate 22 a2 M-2** (`P/reviews/gate-22/findings_a2.md`): where a Keeper stands is circular between Gate 22 and Gate 23. Write one rule in your Keepers line (for example: a fixed post in a named area of the row, not moved by the reseed; the map thread sites it under XQ-96 or XQ-98) and say that Gate 22's D names the area. Do not edit Gate 22.
4. Rerun your maker-table checker over the row tables of Gates 13 to 22 at their current versions. Say in your record that you ran it.
5. Add a section "Version 2 changes" at the end mapping each finding to its fix. Change the title to version 2. Update status lines (Gates 13 and 22 passed; Gate 18 parked at version 3, in its post-park review).

## IDs you may use

Decisions ED-448 to ED-455 only; conflict entries XC-14 onward (append to `P/working/conflict_register.md`). Edit XQ-97 to XQ-99's text in the gate if needed; no new questions.

## Rules

Edit only this gate file and the conflict register; do not commit. Keep the document game-systems focused (makers, prices, stores, progression); no real-world construction, modification or acquisition detail. Keep within about 70 tool calls. Reply with: what changed per finding, the decisions used (full rows, so the lead can log them), and anything left open.
