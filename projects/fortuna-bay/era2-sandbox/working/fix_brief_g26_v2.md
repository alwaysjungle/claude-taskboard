# Fix brief: Gate 26, version 2 (ammunition and handloading)

You are revising one gate of a game-design program for a fictional open-world video game: in-game ammunition as game objects with stat cards, and handloading as a game system (prices, stats, progression, balance). Repository `/home/claude/claude-taskboard`, branch `era2-program`, program folder P = `projects/fortuna-bay/era2-sandbox/`.

Edit `P/gates/gate-26_ammunition_handloading.md` (version 1 is archived at `P/working/gate-26_ammunition_handloading_v1_archive.md`). Read the critic report `P/reviews/gate-26/findings_a1.md` in full. Also read Gate 22's rows L178 to L185 and ED-418 (`P/gates/gate-22_legendary.md`, `P/04_decisions_log.md`), Gate 6 D.7, C.6 and G (`P/gates/gate-06_stats_kit_rating.md`), Gate 20 L64 and L521, and XC-19 in `P/working/conflict_register.md` as the model for a token-conflict entry.

## Fix

1. **R-1: Gate 22's legend tokens.** Name each of the five LEG rows (0011, 0012, 0013, 0022 Kraken Harpoon, 0032 Vespers Mortar) with its sub-family in the `applies_to` of the ordinary E rows it fires, or record a reason. Add an ordinary Kraken Harpoon load row (next free serial in its block, a price unique against Gates 13 to 24 and this gate) or log a reason it fires an existing row. Read the Vespers Mortar's AMO.EXP token against AMO.BOW.0061 and log the reading in a decision and a conflict entry, as XC-19 does. Correct B's Gate 22 line and the L206 claim.
2. **R-2: Leans keep every Gate 6 grade total.** Choose one rule for Leans in Gate 6 competitions: either a Lean moves no rating there and a recipe counts as the plain hunt load, or each +1 is paid by -1 on another rating the same slot feeds (Hot: +1 Stopping power, -1 Reach; Long: +1 Reach, -1 Stopping power). Apply it to A5, A13's stand-in, the decision that ED-480 holds (supersede it with a new decision), and say how SB-071 critic A's Fix is met. Outside Gate 6 competitions the Leans may keep their open-world trades.
3. **R-3: no real product name.** Rewrite AMO.PRO.0001's art brief as rocket-bullet rounds with a look of their own (fins and nozzle varied away from the real round). No "gyro" anywhere in a row. Update the K4 record.
4. **Minors M-1 to M-15**, each as its "A fix" line says (M-13: rename the character to an invented name and screen it; M-14: claim 0001 to 0999 in each AMO family). Cheap optionals as you see fit.
5. Rerun your row, price and coverage scripts (133+ rows, unique prices, every AMO token of Gates 13 to 22 resolved, LEG included). Say in the record that you ran them.
6. Add a section "Version 2 changes" mapping each finding to its fix. Change the title to version 2. Status: Gates 13 to 23 all passed (Gate 23 at version 3, ED-487). Gate 24 is in revision at the same time; do not edit it.

## IDs you may use

Decisions ED-488 to ED-493 only. Conflict entries XC-21 and XC-22 only (append to `P/working/conflict_register.md`). No new questions.

## Rules

Edit only this gate file and the conflict register; do not commit. Keep the document game-systems focused (stat cards, prices, progression); no real-world construction, load data or procedure. Keep within about 70 tool calls. Reply with: what changed per finding, the decisions and conflict entries used (full rows, ready for the lead to paste into `P/04_decisions_log.md`), and anything left open.
