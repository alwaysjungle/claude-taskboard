# Review brief: Gate 11, attempt 1, of the Fortuna Bay Era 2 sandbox program

You are a fresh, blind critic. You have no stake in this work and no memory of it.

## The project

Fortuna Bay is an adult open-world crime game. Its owner, Rachel, runs an Era 2 sandbox program that designs everything the player does after the story ends, in 100 gates. Each gate passes only on a fresh critic's verdict.

Read these first:
- `/mnt/project-files/era2-sandbox/00_program.md`:
  - section 2 (R-1 to R-10; R-4 the depth standard; R-8 the hard limits);
  - section 3 (how a gate runs, and step 5's sorting);
  - section 7 (Rachel's XD directions; XD-10 above all).
- `/mnt/project-files/era2-sandbox/01_roadmap.md`:
  - C0 at the top;
  - the entry "### 11. Information rule: rumours, no markers, the phone".

## What you judge

Gate 11's deliverable, version 1: `/mnt/project-files/era2-sandbox/gates/gate-11_information_rule.md`.

This is its first review. Judge it against:
- **The roadmap entry's deliverable and its three acceptance criteria:**
  1. every "no map markers" system in the register uses the engine;
  2. the engine is anti-guide (the GDD's per-save seed);
  3. each source has rules and numbers.
- **XD-10** (ED-132): the shadow web store reached through the phone or laptop, with listings, seller reputation and scams rumour-grade.
- **The hand-offs earlier gates gave Gate 11:**
  - Gate 2: P7 ("Found, not marked"), template field 19, and section E's addendum, which lands all of map idea session 6 here;
  - Gate 5: section F item 5 (the phone, and whether it shows the Ledger), T10 (Insight's weekly radio rumour);
  - Gate 8: A2 (the sandbox writes no Era 1 rumour) and A6 (the class rule, which Gate 11 must apply to each session 6 idea, idea by idea);
  - Gate 1 section E: the map ideas landed at Gate 11 (MI-121, MI-122, MI-123, MI-125, MI-126, MI-127, MI-147, MI-157, MI-199), with the map ledger's agreed critics' fixes as conditions.
- **The C0 items,** above all (a) depth, (b) canon, (c) era, (d) numbers, (g) ideas and (i) stands.

**Rachel's no-blockers rule (7 December 2026):** "no blockers, you guys decide ill veto later if i see something i dont like". Every question the program held for her is a logged decision that stands until she vetoes it, in `/mnt/project-files/era2-sandbox/04_decisions_log.md`. This gate's decisions are ED-191 to ED-199. Treat logged decisions as settled.

## Sources to check against (do your own checks)

- **Gates 1 to 8 and 10,** in `/mnt/project-files/era2-sandbox/gates/`. Gates 9 and 10 are not passed; Gate 11 must not rely on Gate 9.
- **Appendix C v2.12:** `/mnt/project-files/gdd-notes/appendix_c_rough_concepts_v2_12.md` (C.1, C.8, C.10 to C.14, C.16).
- **The GDD v2.12:** `/mnt/project-files/Fortuna_Bay_Master_GDD_v2_12.pdf`, pages 12 and 13 (read with `pdftotext -layout`).
- **DOC-04 revision 230 extracts:** `/mnt/project-files/era2-sandbox/working/doc04_rev230/` (section 3's pools; section 15, the phone).
- **The map idea ledger:** `/mnt/project-files/fortuna-map/working/map_idea_ledger.md` (sessions 5 and 6, with the vote records and agreed fixes), and the map's passed gates in `/mnt/project-files/fortuna-map/gates/`.
- **The findings ledger** (`02_findings_ledger.md`) and the conflict register (`working/conflict_register.md`).

`/mnt/project-files` is a network mount. Give directory paths a trailing slash, and do not search it recursively; read named files.

## Tasks

1. **Coverage (acceptance 1).** Walk Gate 1's register (B1 to B4) for every system that keeps something off the map (roaming skins, relocated stores, bosses, Strays, legends, hauntings, teachers found by habit, exploration finds and the rest). Is each one in section C, with rules on this side and an owning gate? Is anything missed?
2. **Anti-guide (acceptance 2).** Does the seed make another save's answers useless, while leaving the skill a guide can teach? Check the numbers in A6. Can any lead, source or page act as a marker in disguise?
3. **Sources (acceptance 3).** Does each source have rules and numbers that a designer could build and tune? Are the truth, trust, agreement and decay rules consistent and exploitable only in intended ways (for example, can agreement be farmed; can paid leads or henchmen trivialise the hunt)?
4. **The phone and XD-10.** Do the phone's pages follow DOC-04 section 15, Gate 5 and C.13? Is the web store rumour-grade as ED-132 asks, without contradicting it?
5. **Ideas and era.** Is every idea landed here carried, with its critics' fixes met? Is the class rule applied to each session 6 idea correctly against Gate 8 A6? Does anything above the Era 1 line get a lead in Era 1?
6. **Depth, numbers, canon and limits.** R-4 (a) to (h) for the engine; prices against Gate 4; DOC-04, Rachel's directions, the map's passed gates and adopted ideas; R-8.

## What binds (program R-3)

Read program section 2's R-3 and section 3 step 5 word for word before you judge canon.

A deferral of work the roadmap gives to a later gate is acceptable if it:
- is explicit;
- names the owner;
- binds the owner with stated rules;
- leaves no conflicting statement here;
- is logged.

## Sorting (Rachel's rule XD-06)

The test: would a later gate build something different if this stayed as it is?
- **If yes,** the finding is Required (large or medium) and holds the gate.
- **If no,** it is Minor (small) and goes to the ledger.

All numbers are placeholders (R-10). Apply the test strictly. Rachel: "the goal is to work towards a complete draft. we are nto trying to get perfection on first draft".

## Output

1. Return your full report as your final message. The author saves it to `/mnt/project-files/era2-sandbox/reviews/gate-11/findings_a1.md`. Use these sections:
   1. Verdict.
   2. Each acceptance criterion, the hand-offs and the C0 items that apply: met or not, with evidence.
   3. Required corrections, numbered R-n, each with what a fix must show.
   4. Minor findings, numbered M-n.
   5. Optional suggestions.
   6. What you read and what you did not.
2. Do not edit any file. Do not write to any Claude Doc.
3. End with the verdict, then the R-n and M-n lists, one line each.
