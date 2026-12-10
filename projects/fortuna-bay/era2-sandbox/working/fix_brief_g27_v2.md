# Fix brief: Gate 27, version 2 (combat model)

You are revising one gate of a game-design program for a fictional open-world video game: its combat rules as a game system (hit points, timings, damage tables, AI behaviour by tier, balance). Repository `/home/claude/claude-taskboard`, branch `era2-program`, program folder P = `projects/fortuna-bay/era2-sandbox/`.

Edit `P/gates/gate-27_combat_model.md` (version 1 is archived at `P/working/gate-27_combat_model_v1_archive.md`). Read the critic report `P/reviews/gate-27/findings_a1.md` in full; Gate 22's WPN.LEG.0003 row and B (`P/gates/gate-22_legendary.md` L170 to L180, L290 to L300); Gate 7 C2 and C5 (`P/gates/gate-07_player_in_era2.md` L205 to L290).

## Fix

1. **R-1: The Ploughshare.** Take option (a), which changes no passed gate: C3 reads WPN.LEG.0003 exactly as its row writes it (Mid window, one pistol, rifle or shotgun hit; define what one "hit" is for a Shot cone: the whole cone of one trigger press). Keep the narrower Tight, Pierce, Medium-or-lighter rule for chrome's `bullet_parry` only (F1), and say so. Make G1 L438 and L20 agree.
2. **R-2: NPC melee by tier and Kung Fu.** Add a short subsection to C (or D2) with a table for grunt, soldier, specialist and veteran: wind-up read time (ms), chance to guard the line attacked, parry use and its timing error (ms), feint and chain use, and how each tier closes to its reach. State what D4's "one grade above" penalty means for a melee card (for example a longer read time and a wider parry error). Write Gate 7 C5's Kung Fu G1 to G5 as setting those numbers in the open world, the way Expert Marksman sets Aim (D2), with the follower's tier in that discipline as Gate 7 C5 writes it. Run one short melee fight against a soldier through it in the record.
3. **Minors M-1 to M-24**, each as its line says, where cheap. Take O-2 for M-3 (the pool always loses the full harm; Health takes 0.8, 0.5 or 0 of it for pen below, equal to and above the class) and recheck Fight A's numbers and G2's crush line; take O-1 for M-9 if it keeps the numbers sane. M-8: state where each key's range comes from (the owning gate's row minimum and maximum, with A1's floors). Route anything not cheap to Gate 28 or the Gate 98 repair pass in section L, by name.
4. Recheck field 10 and field 15's C2 numbers after M-1 and M-2; the skill edge must still beat the kit gap, or change the walkthrough's skills so it does, honestly.
5. Add a section "Version 2 changes" mapping each finding to its fix. Change the title and status line to version 2.

## IDs you may use

Decisions ED-537 to ED-545 only. Conflict entry XC-32 only, if truly needed (append to `P/working/conflict_register.md`; re-read it just before appending, another agent may append XC-33 onward). No new questions.

## Rules

Edit only this gate file (and the conflict register if needed); do not commit. Keep the document game-systems focused: every number is a game value. Keep within about 50 tool calls. Reply with: what changed per finding, the decisions used (full rows, ready to paste), and anything left open.
