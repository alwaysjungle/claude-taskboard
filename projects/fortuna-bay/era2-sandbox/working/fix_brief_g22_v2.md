# Fix brief: Gate 22, version 2 (legendary and urban-legend weapons)

You are revising one catalogue gate of a game-design program for a fictional open-world video game: item rows for in-game equipment, each a game object with a stat card. Repository `/home/claude/claude-taskboard`, branch `era2-program`, program folder P = `projects/fortuna-bay/era2-sandbox/`.

Edit `P/gates/gate-22_legendary.md` (version 1 is archived at `P/working/gate-22_legendary_v1_archive.md`). Read the critic report `P/reviews/gate-22/findings_a1.md` in full, and Gate 11 (`P/gates/gate-11_information_rule.md`) A6, A10, the guide test and field 19. Do not edit any other file.

## Fix

1. **R-1: chains that cannot be skipped.** For each of the 11 rows the report names (0001, 0002, 0003, 0005, 0011, 0013, 0014, 0021, 0022, 0031, 0032), apply one of the report's options: (a) end candidates in at least 3 areas with at least 4 sites each, so the last clue narrows them (as 0033 does); (b) a find that needs something only the chain gives (as 0004's tallies and 0012's ticket); or (c) an A10 entry with its reason. Prefer (a) or (b); use (c) only where the map canon fixes the end (for example MI-048's sarcophagi), and then pair it with (b). Keep map canon under ED-060: never move an adopted MI site; where an end area must change, choose areas the map can hold (not the water areas MA-30 and MA-31 for shops; see M-14). Then: recompute the guide test in visits for a chain-follower and for a guide-holder who goes straight to the end, for every row; correct ED-419 with a new decision; and say what starts the rival when a find comes with no written lead (for example, the first visit to any candidate end site starts it). Fix M-14 here too: each rival is a faction of the end's area, or name its presence there.
2. **R-2: MI-162's main mass recurs** on the world clock at an interval Gate 90 sets (Rachel's 07:32Z ruling; map ledger L71, L242; Gate 2 L400; Gate 11 L50). Fix E6's "How many" column, F's MI-162 row and ED-424 (supersede with a new decision citing the ruling). Fix M-6 there (carry over 10 kg; an Era line per Gate 8 L116).
3. **R-3: no PENDING token in an owned field.** 0005's `relocation` holds only its value; state the Cliffs' fog in words as XQ-96's working answer in F or `notes`; correct the claims at L118, L201 and L397; check no other owned cell holds a token beside a value.
4. **Minors, cheaply:** M-1 (rename D's `kind` column `legend_kind`), M-2, M-3 (use Gates 13 and 16's words; melee keys to Gate 27), M-4 (13 of 16), M-5 (one cord figure), M-7 (note the Due for Gate 92 as a new sink; no new numbers needed), M-8 (rename Ambrose Vell to an invented name that repeats no canon name; note the Thirsting Blade for Gate 3's screen), M-9 (Knight Plate keeps its deflection), M-10, M-11 (a visible tell per legend), M-12 (name the Gate 7 B4 narrowing with a decision), M-13 (Gate 21 passed, ED-425; Gate 13 parked; B2's codes; XQ-96's text), M-15 (bound the door, the blackout, "while carried"), M-16. Optionals as you see fit.
5. Rerun your scripts over all rows (pairs, extremes, no PENDING in owned fields). Say in E that you ran them.
6. Add a section "Version 2 changes" at the end mapping each finding to its fix. Change the title to version 2.

## IDs you may use

Decisions ED-438 to ED-444 only. Edit XQ-94 to XQ-96's text in the gate if needed; no new questions.

## Rules

Edit only this gate file; do not commit. Keep the document game-systems focused (stat cards, timings, prices, progression doors); no real-world construction, modification or acquisition detail. Keep within about 70 tool calls. Reply with: what changed per finding, the decisions used (full rows, so the lead can log them), and anything left open.
