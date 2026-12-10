# Author brief: Gate 27, version 1 (combat model)

You are writing one gate of a design program for a fictional open-world crime video game (Fortuna Bay). This gate is a **spec**: the game's combat model as a game system, written as rules and numbers a builder can implement and a tuner can move (controls, timings, damage and armour arithmetic, hit zones, cover, suppression, how gear, chrome and skill combine). It is game-design work about a video game's mechanics, at the level of a design document for any shooter or brawler. Weapons are fictional game objects already written as rows in Gates 13 to 22.

Repository: `/home/claude/claude-taskboard`, branch `era2-program`. Program folder P = `projects/fortuna-bay/era2-sandbox/`. Old files cite `/mnt/project-files/...` paths: read them through `P/PATHS_IN_THIS_REPO.md`.

## What to write

`P/gates/gate-27_combat_model.md`, version 1. The roadmap entry (P/01_roadmap.md):

### 27. Combat model *(spec)*
- **Needs.** Gates 6, 7, 13 to 26.
- **Deliverable.** Gunplay (recoil, handling, damage, armour, limb damage), the melee grammar (SB-008), cover, suppression, and how chrome, gear and skill combine.
- **Acceptance.** S1 to S4. (5) Every weapon family's handling from Gates 13 to 22 is expressed in the model's terms.

Write a self-check with `### Criterion (n)` evidence: Criterion (1) to (4) for S1 to S4 (the roadmap's "Spec gates" paragraph) and Criterion (5) for the numbered item, plus C0 (a) to (l).

## What the model must do

- **Read the card keys the catalogues already use.** Gates 13 to 22 each define their row keys (melee: reach class, lean, parry window, tempo; guns: damage class, fire modes, magazine, reload_s, recoil and handling keys, heat_s, noise; Gate 18's blast and the damage-class list ED-359; Gate 20's Mk. steps and fail_pct; Gate 19's less-lethal effects). Collect every key with a short script and give each one a meaning in the model (a formula, a timing or a rule). Criterion (5) is met by a table: one line per family and sub-family of Gates 13 to 22, saying how its handling reads in the model's terms. Do not change any row (ED-316); where a key cannot be read, log a conflict entry.
- **Gate 24's parts and Gate 26's loads** move steps on the card (Gate 24 A1: Balance, Recoil, Noise, Heat, Reliability, Weight, clamped at ±3; Gate 26's load card, noise_step, Leans). State how a step changes the model's numbers, how steps stack (Gate 26 a2 M-8 asks how noise steps, Soft's −25% and a suppressor stack), and the order of operations.
- **Asks other gates left for Gate 27** (grep "Gate 27" across `P/gates/` and `P/working/sandbox_idea_ledger.md`; give each an answer or a reason): among them SB-072 Crew Locker (adopted; it also holds and copies Gate 26's saved recipes), SB-074 Last Thirty's failure curve (split, pending Rachel, carried as a working assumption with the No's Fix), Gate 24's harsh-place wear rule (Gate 24 a2 M-4: which places or weather count and how much, inside Gate 6 G's ±50%), Gate 25's standoff (the veteran tag's 10% back-down; Gate 25 ED-506), Gate 26's `more=PENDING:G27` combat stats.
- **Melee grammar:** SB-008 (adopted; full text in `projects/fortuna-bay/sources/gdd/appendix_d_era2_sandbox_content_v1.md`) with every critic Fix line, and Gate 13's actions, lean and parry rules.
- **Chrome, gear and skill:** Gate 6 (C tiers and tricks, D competition slots, E wear and failure, G ranges), Gate 7 (the player's body, injuries, carry D1), Gate 32 (juice and consumables, passed). Gate 29 (the body map) is parked and Gates 30, 31, 33, 34 are not written: define the interface chrome plugs into, not the chrome itself.
- **Gate 2 template in full** (fields 1 to 29, `P/gates/gate-02_pillars_and_template.md`), including field 10's C2 test exactly as Gate 2 writes it (three or more mastery skills that are not stats, one outcome measure, each edge converted, what the best still learn at hour fifty) and field 15's kit gap against the summed skill edge. Fields 28 and 29 are the walkthroughs (S4).
- Register: `P/gates/gate-12_foundations_integration.md` C and G (XG and GP rows naming Gate 27); `P/gates/cross_system_table.md`.

## Lessons from the critics of Gates 23 to 26 (avoid from the start)

Read `P/reviews/gate-24/findings_a1.md`, `P/reviews/gate-25/findings_a1.md` and `P/reviews/gate-26/findings_a1.md`. Their faults: citing a section that does not exist (check every citation's section and line); stats that are void on rows they name; a rule paid in a rating that Gate 6 does not have; rank moved by spending (Gate 5 L203 forbids it); C2 test failures in field 10; two figures for one number in different sections; real product names or looks (Gate 3); a split idea held instead of carried (ED-289). No map markers anywhere (Gate 2 P7, P13; Gate 11 A7).

## IDs you may use

Decisions ED-520 to ED-531; questions XQ-109 to XQ-111; conflict-register entries XC-30 to XC-32. Do not touch any other ID range. Questions for the owner are logged working assumptions (the owner's rule: "no blockers, you guys decide, ill veto later").

## Rules

- Edit only your gate file (and, if needed, append XC entries to `P/working/conflict_register.md`; another agent is revising Gate 25 and may append too, so re-read the register just before you append). Do not edit any other file, do not commit, do not push.
- Keep the document game-systems focused: controls, timings, formulas, tuning numbers. No real-world weapon handling instruction, ballistics data, construction or acquisition detail.
- Program hard limits (P/00_program.md R-8): no harm to minors; Troop 66 scouts are never hurt and their arms are never offered.
- Keep within about 90 tool calls. When done, reply with: the file path, the decisions and questions you used, anything you could not resolve, and a list of every other file the logging step must update.
