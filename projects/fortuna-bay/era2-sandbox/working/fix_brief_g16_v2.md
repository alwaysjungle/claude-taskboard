# Fix brief: Gate 16, version 2 (submachine guns, carbines and rifles)

You are revising one catalogue gate of a game-design program for a fictional open-world video game: item rows for in-game equipment, each a game object with a stat card. Repository `/home/claude/claude-taskboard`, branch `era2-program`, program folder P = `projects/fortuna-bay/era2-sandbox/`.

Edit `P/gates/gate-16_smgs_carbines_rifles.md` (version 1 is archived at `P/working/gate-16_smgs_carbines_rifles_v1_archive.md`). Read the critic report `P/reviews/gate-16/findings_a1.md` in full, and `P/reviews/gate-15/findings_a1.md` M-11 and M-12 (Gate 15 has passed, so clashes between the two are cleared on Gate 16's side; do not edit Gate 15).

## Fix

1. **R-1, all three points of its "A fix must show" list.** Give the bolt rifles (BL) a fixed fact with a number that they win against the hunting marksman rifles (DM) at every grade they share (for example a harder hit class, a longer held-breath steady window, quieter noise or a lighter carry), or take one family out of the shared grades, and log the choice. Make E1's cross-family table true by numbers for every family pair that shares a grade (correct BR's cover claim and DM's price claim). Recheck 0040 against 0084 and every dearer row in the slot.
2. **Gate 15 clashes (Gate 15 M-11, M-12; Gate 16 M-1, M-2, M-5):** merge Gate 15's graded rows (WPN.HGN 0021 to 0024, 0040 to 0043) and Gate 14's into E1's slot checks: no shared price, no dearer row less durable across the slot, no repeated lean at a grade. Use Gate 15's fire-mode key `modes` with values like Semi/Auto (ED-322) in every cell. Refile or remove 0009 (it is a machine pistol, Gate 15's 0091 kind) and point 0010 at the Gate 15 pattern whose facts it shares (or change 0010's facts to match HGN.0094).
3. **Cheap minors:** M-3 (keep SB-001's two Codex families 7 and 8, or log the change), M-4 (make the durability claims true), M-6 field slips, M-7 (name SB-067 on 0011 and leave its values to Gate 21), M-9 (the White Hoods' antique rifles, row 83, and Section 9's old ranch rifle: rows or reasons), M-10 (mark the car-seat rule as working design for Gate 27). Leave M-8 to the ledger unless cheap.
4. Run a small script over all your rows (and the merged slot) for bands, tiers, spreads, leans, durability order and the cross-family table; say in E that you ran it.
5. Add a section "Version 2 changes" at the end mapping each finding to its fix. Change the title to version 2.

## IDs you may use

Decisions ED-340 to ED-344 only. No new questions unless essential (none reserved).

## Rules

Edit only this gate file; do not commit. Keep the document game-systems focused (stat cards, timings, prices, progression doors); no real-world construction, modification or acquisition detail. Keep within about 60 tool calls. Reply with: what changed per finding, the decisions used, and anything left open.
