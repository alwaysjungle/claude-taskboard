# Fix brief: Gate 17, version 2 (shotguns, machine guns and sniper rifles)

You are revising one catalogue gate of a game-design program for a fictional open-world video game: item rows for in-game equipment, each a game object with a stat card. Repository `/home/claude/claude-taskboard`, branch `era2-program`, program folder P = `projects/fortuna-bay/era2-sandbox/`.

Edit `P/gates/gate-17_shotguns_mgs_snipers.md` (version 1 is archived at `P/working/gate-17_shotguns_mgs_snipers_v1_archive.md`). Read the critic report `P/reviews/gate-17/findings_a1.md` in full. Gate 16 has passed (`P/gates/gate-16_smgs_carbines_rifles.md`, its report `P/reviews/gate-16/findings_a2.md` M-5), so clashes with it are cleared on Gate 17's side; do not edit Gate 16. Gate 18 (`P/gates/gate-18_launchers_explosives_heavy.md`, in review) names this gate's guns in its mounts (its ED-360, ED-363); read those two rows and stay consistent, but do not edit Gate 18.

## Fix

1. **R-1, option (a): keys per boss kind (the lead's call).** Each elephant-gun key row is a finishing hit on exactly one boss kind, sold only against that kind's Sign (SB-073 as adopted). State it in the KY class line, the notes of 0121 to 0123, L53, L62, L64 and F (Carried, true). Supersede ED-347/ED-348/XQ-81's tier wording with a new decision (prices stay on ED-347's tier ladder); say Gate 48 (Tier I and II) and Gate 49 (Tier III) list each KY row on one kind, and further kinds get their own KY rows from serial 0124 onward, priced by tier, with no shared price.
2. **Gate 16 clashes (Gate 16 a2 M-5; Gate 17 a1 M-2):** write lever, bolt and pump guns as `modes=Semi` with the cycle in `action`, as Gate 16 ED-341 does (drop Pump, Bolt, Single and Crank as `modes` values unless a logged reason keeps one), name one fixed-fact list for the merged safari slot (Gate 16's, or say why both hold), state AM's follow-up time, and list family 8's Codex pages so they agree with Gate 16.
3. **Minors:** M-1 (move the five mlpr values so a dearer street row is never less durable inside its sub-family, and reword L230), M-3 (correct the Gate 7 D2 towing citation, name Gate 18 or Gate 66 for 0061's boat and 0091's carriage, state the tripod guns' on-foot carry and cost), M-4 (record a reading of C.14's "won from smaller hunts": smaller hunts win Signs, leads or cash, not keys), M-5 (the Poacher's back-room door follows Gate 5 T5's Friend rank or say why not; name an owner gate for the Lodge, its steward, doors and $250k membership), M-6 (vary one defining feature of the art looks of 0008, 0113, 0052, 0082), M-7 (list "The Quarry Lodge" and the steward name for Gate 3's screen), M-8 (one line for the findings ledger on Gate 14's hand cannon; the lead logs it). Cheap optionals: O-2 (drop "magnum" from 0104's name), O-3 (ED-352 covers 0025), O-4 (add the types to L31's list). Also: add an R-10 placeholder mark at the top if absent, and read the heavy ladder's lower edges $1 above the graded ceilings (H1 from $25,001, H2 from $100,001, H3 from $400,001), matching Gate 18 ED-360.
4. Rerun your scripts over all rows and the merged safari slot (Gates 14 to 17): bands, tiers, spreads, leans, durability order inside each sub-family and across the slot, the cross-family table, no shared price with any priced row of Gates 13 to 16 or Gate 18. Say in E that you ran them.
5. Add a section "Version 2 changes" at the end mapping each finding to its fix. Change the title to version 2.

## IDs you may use

Decisions ED-367 to ED-372 only. No new questions.

## Rules

Edit only this gate file; do not commit. Keep the document game-systems focused (stat cards, timings, prices, progression doors); no real-world construction, modification or acquisition detail. Keep within about 60 tool calls. Reply with: what changed per finding, the decisions used (full rows, so the lead can log them), and anything left open.
