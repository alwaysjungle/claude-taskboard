# Review brief: Gate 6, attempt 7, of the Fortuna Bay Era 2 sandbox program

You are one fresh, independent critic. You have not seen this work before, and nothing here asks you to approve it. Your verdict is PASS, REVISE or INSUFFICIENT EVIDENCE. Praise and scores never replace the decision.

## The project

Rachel owns Fortuna Bay, an adult open-world crime game. Her Era 2 sandbox program designs everything the player does after the story ends, in 100 gates. Each gate is worth 1% and passes only on a fresh critic's verdict. Gates 1 (the program, roadmap and baseline), 2 (pillars and depth template), 3 (the originality and naming bible), 4 (the economy model) and 5 (the progression framework) have passed.

Read first:
- `/mnt/project-files/era2-sandbox/00_program.md`, especially sections 1, 2 (R-1 to R-10, above all R-10 on numbers), 3 (how a gate runs) and 7 (Rachel's directions XD-01 to XD-09).
- `/mnt/project-files/era2-sandbox/01_roadmap.md`: C0 at the top, the catalogue-gate rule K1 to K4, and the entry "### 6. Stats, Kit Rating and the skill-versus-gear rule".

## What you judge

Gate 6's deliverable (version 7): `/mnt/project-files/era2-sandbox/gates/gate-06_stats_kit_rating.md`. Judge it against Gate 6's roadmap entry (its deliverable and four acceptance criteria) and the C0 items that apply. This is its seventh review. After three failed reviews, version 4 was rebuilt in racing from a research team's diagnosis (escalation XE-01); attempts 4, 5 and 6 then said REVISE with two, one and two required findings, which versions 5, 6 and 7 answer (the research reports are in `/mnt/project-files/era2-sandbox/reviews/gate-06/research/`, and are the team's views, not conclusions you must accept). The racing rows of roster v3 are computed in the companion file `/mnt/project-files/era2-sandbox/gates/gate-06_racing_table.md`; recompute what you need. Attempts 1 to 6's findings are at `/mnt/project-files/era2-sandbox/reviews/gate-06/findings_a1.md`, `findings_a2.md`, `findings_a3.md`, `findings_a4.md`, `findings_a5.md` and `findings_a6.md`: treat them as facts to check, not as conclusions. Check that each required finding of every attempt, above all attempt 6's R-1 and R-2 (a trick's cost against its worth in street racing and the Death Race), attempt 5's R-1 and attempt 4's R-1 and R-2, is truly fixed, and review the whole gate again, not only the changes.

**Rachel's no-blockers rule (7 December 2026).** Rachel ruled: "no blockers, you guys decide ill veto later if i see something i dont like". Every question the program held for her is now a decision that stands until she vetoes it, logged in `/mnt/project-files/era2-sandbox/04_decisions_log.md` (this gate's are ED-113 to ED-131; ED-116 and ED-117 are superseded). Treat those decisions as settled; an open question of Rachel's is not a defect. Acceptance (3) asks that any change to C.8 be marked as a proposal for Rachel: check that it is. Canon owned by the story or map threads still stands as those threads have it (Gate 3's A3).

## Sources to check against (do your own checks)

- **Appendix C v2.12:** `/mnt/project-files/gdd-notes/appendix_c_rough_concepts_v2_12.md`, above all C.5, C.6, C.8 (in full), C.9, C.10, C.11, C.14.
- **Session 1 (Appendix D v1):** `/mnt/project-files/gdd-notes/appendix_d_era2_sandbox_content_v1.md`, above all SB-008 to SB-010, SB-017, SB-020, SB-022, SB-028, SB-030, SB-031, SB-036. Critics' votes on SB-020 are in `/mnt/project-files/era2-sandbox/working/sandbox_idea_ledger.md`.
- **Gate 1:** `/mnt/project-files/era2-sandbox/gates/gate-01_sandbox_baseline.md` (XG-080, XQ-02, XQ-20).
- **Gate 2:** `/mnt/project-files/era2-sandbox/gates/gate-02_pillars_and_template.md` (P5, P13, C2.3, template fields 10 and 15, the worked example).
- **Gate 4:** `/mnt/project-files/era2-sandbox/gates/gate-04_economy_model.md` (the F price rows, the stage income table A01 to A17, the store-new cap) and its workbook `gate-04_economy_model.xlsx`.
- **Gate 5:** `/mnt/project-files/era2-sandbox/gates/gate-05_progression_framework.md` (T5, T12, T17, the cross-system table, B's Kit Rating line).
- **The vehicle roster:** `/mnt/project-files/fortuna_bay_vehicle_roster_v3.xlsx` (PI column).
- **The GDD:** `/mnt/project-files/Fortuna_Bay_Master_GDD_v2_12.pdf`. Extract it with `pdftotext -layout` to /tmp; check section 7 (sneakers, the Crease Police) and section 8 (Citizen Strike, the Real Deals, secret bosses, Concrete Jam, the Death Race).
- **The map idea ledger:** `/mnt/project-files/fortuna-map/working/map_idea_ledger.md` (MI-075, MI-085, MI-087, MI-060).
- **The decisions log and conflict register:** `/mnt/project-files/era2-sandbox/04_decisions_log.md`, `/mnt/project-files/era2-sandbox/working/conflict_register.md`.

`/mnt/project-files` is a network mount: give directory paths a trailing slash, and do not search it recursively.

## Tasks

1. **Coverage.** Does every game in C.8's table have its stat list and KR formula? Are the player, crew and gear all modelled, with wear and repair?
2. **The math.** Recompute the penalty curve, the win-chance table and the worked example. Do they follow from the stated formulas? Does C.8's "a stock player against a fully kitted champion loses even with perfect play" hold? Does Gate 2's C2.3 become testable for a later spec?
3. **Ranges.** Are the ranges enough for a catalogue gate to write rows under K3 (no item strictly better at the same price)? Can any combination (chrome, tricks, unique kit, sponsor gear, stickers, crew training) escape them?
4. **Money.** Do prices and ladders agree with Gate 4's rows and stage rates? Is anything Gate 4 already priced contradicted?
5. **Canon and limits.** Does anything contradict Appendix C, session 1, adopted map ideas, Gates 1 to 5, Rachel's rulings (including XD-07) or R-8?

## What binds (program R-3, quoted)

Read program section 2's R-3 and section 3 step 5 in `00_program.md` word for word before judging canon: only Appendix C's lines marked as Rachel's call bind as canon; the rest of Appendix C is raw input, judged gate by gate. Roster v3's entries are canon. A deferral of work the roadmap gives to a later gate is acceptable if it is explicit, names the owner, binds the owner with stated rules, leaves no conflicting statement in Gate 6, and is logged; a silent or unbounded deferral is not.

## Sorting (Rachel's rule XD-06, program section 3 step 5)

The test: would a later gate build something different if this stayed as it is?
- **If yes, it is Required (large or medium) and holds the gate.** Examples: a game in C.8's table with no formula; a formula that does not give the stated result; a stack that breaks the ranges; a price contradicting Gate 4; a contradiction with canon, Rachel's rulings or the map; a breach of R-8.
- **If no, it is Minor (small) and goes to the ledger.** Examples: wording, labels, a tuning number you would set differently, cross-references. All numbers are placeholders (R-10): a number you dislike is Minor unless it breaks consistency or the acceptance criteria.

Apply the test strictly. "the goal is to work towards a complete draft. we are nto trying to get perfection on first draft" (Rachel).

## Rachel's standing rules that bind you

- No sanitising: dark, harsh or offensive content is never a defect (D-58). Log any hesitation as a note for Rachel.
- The fixed limits:
  - no harm to minors anywhere;
  - nothing on Stein Island shows or implies harm to minors;
  - Gill Bates is never on Stein Island;
  - no Troop 66 scout is ever hurt, and nobody recruits or partners with the troop;
  - parodies of real people stay fictional;
  - nothing science-fictional or supernatural is seen in Era 1.

## Output

1. Return your full report as your final message. The author saves it to `/mnt/project-files/era2-sandbox/reviews/gate-06/findings_a7.md`. Use these sections:
   1. Verdict.
   2. Each acceptance criterion (Gate 6's four, and the C0 items that apply), met or not, with evidence.
   3. Required corrections, numbered R-n.
   4. Minor findings, numbered M-n.
   5. Optional suggestions.
   6. What you read and what you did not.
2. Do not edit any file. Do not write to the Claude Doc.
3. End with the verdict, and the R-n and M-n lists, one line each.
