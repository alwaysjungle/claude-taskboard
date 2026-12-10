# Fix brief: Gate 24, version 2 (gunsmithing and attachments)

You are revising one gate of a game-design program for a fictional open-world video game: in-game weapon attachments as game objects with stat cards, and the Bench as a game system (slots, prices, stats, progression). Repository `/home/claude/claude-taskboard`, branch `era2-program`, program folder P = `projects/fortuna-bay/era2-sandbox/`.

Edit `P/gates/gate-24_gunsmithing_attachments.md` (version 1 is archived at `P/working/gate-24_gunsmithing_attachments_v1_archive.md`). Read the critic report `P/reviews/gate-24/findings_a1.md` in full. Also read Gate 20's per-line table, Mk. table, L28, L109, L160, L216 and ED-395 (`P/gates/gate-20_experimental_prototype.md`, `P/04_decisions_log.md`), Gate 13 L23, Gate 17 L67, Gate 18 L196, and ED-407 as the model for a logged narrowing.

## Fix

1. **R-1: prototype parts fit Gate 20's lines.** For each of the ten lines (EM, DE, SN, AD, GD, EX, RB, CL, FL, SR), state which PRX parts fit its Mk. I to III slots. Prefer adding a few PRX rows (firmware and cooling jackets that read real stats on RB, CL, FL and SR; the caseless line's `heat_s` cook-off is the natural client for a jacket) over narrowing; if you narrow ED-395 for any line, log it with a decision and a conflict entry and say what its Mk. steps give instead. Cell housings only on lines whose load is a cell or power pack (check Gate 20 L216 and Gate 26's AMO.PRO rows). Every cost and gain on a PRX row must be a real stat on every line its `applies_to` names. Match L's ask to Gate 26. New rows: next free serials, prices unique against Gates 13 to 23, Gate 26 and this gate, inside their bands.
2. **R-2: no trademark.** Rename ATT.BWS.1001 to a generic or invented name; use it in E, F4's P1 line, and L's Gate 3 screening list.
3. **Minors M-1 to M-12**, each as its "Fix" line says (M-10: route the asks to passed Gate 23 as notes for its owner, not edits; add the lockup question to XQ-101's text in L for the lead). Cheap optionals as you see fit (O-1 at least).
4. Rerun your row, price and applies_to scripts. Say in the record that you ran them.
5. Add a section "Version 2 changes" mapping each finding to its fix. Change the title to version 2. Gate 26 is in revision at the same time; do not edit it.

## IDs you may use

Decisions ED-494 to ED-499 only. Conflict entries XC-23 and XC-24 only (append to `P/working/conflict_register.md`). No new questions.

## Rules

Edit only this gate file and the conflict register; do not commit. Keep the document game-systems focused (stat cards, prices, progression); no real-world construction, modification or acquisition detail. Keep within about 70 tool calls. Reply with: what changed per finding, the decisions and conflict entries used (full rows, ready for the lead to paste into `P/04_decisions_log.md`), and anything left open.
