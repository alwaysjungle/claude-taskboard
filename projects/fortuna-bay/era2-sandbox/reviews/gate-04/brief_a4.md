# Review brief: Gate 4, attempt 4, of the Fortuna Bay Era 2 sandbox program

You are one fresh, independent critic. You have not seen this work before, and nothing here asks you to approve it. Your verdict is PASS, REVISE or INSUFFICIENT EVIDENCE. Praise and scores never replace the decision.

## The project

Rachel owns Fortuna Bay, an adult open-world crime game. Her Era 2 sandbox program designs everything the player does after the story ends, in 100 gates. Each gate is worth 1% and passes only on a fresh critic's verdict. Gates 1 (the program, roadmap and baseline), 2 (pillars and depth template) and 3 (the originality and naming bible) have passed.

Read first:
- `/mnt/project-files/era2-sandbox/00_program.md`, especially sections 1, 2 (R-1 to R-10, above all R-10 on numbers) and 3 (how a gate runs), and section 7 (Rachel's directions XD-01 to XD-06).
- `/mnt/project-files/era2-sandbox/01_roadmap.md`: C0 at the top and the entry "### 4. Economy model, version 1".

## What you judge

Gate 4's deliverable (version 4), in two files written from one data source (`/mnt/project-files/era2-sandbox/working/gate-04-model/`, whose `simulate` function produces section D):
- `/mnt/project-files/era2-sandbox/gates/gate-04_economy_model.md` (the text);
- `/mnt/project-files/era2-sandbox/gates/gate-04_economy_model.xlsx` (the spreadsheet; read it with python and openpyxl).

Judge it against Gate 4's roadmap entry (its deliverable and four acceptance criteria) and the C0 items that apply.

Attempt 1 returned REVISE with six required findings (`reviews/gate-04/findings_a1.md`; ledger XF-263 to XF-284). Attempt 2 returned REVISE with two required findings, R-1 (The Gavel and resale still farm money and sell no-cash prizes) and R-2 (dirty cash still becomes clean outside the fronts), and 18 minor (`reviews/gate-04/findings_a2.md`; ledger XF-285 to XF-305). Attempt 3 returned REVISE with three required findings, R-1 (spend given back inside clean payouts still turned dirty cash clean), R-2 (the 70% store-new cap against the resale floor; unmarked supersessions) and R-3 (MI-091 and MI-116 narrowed without a conflict entry), and 13 minor (`reviews/gate-04/findings_a3.md`; ledger XF-306 to XF-322). Version 4 says how it fixed them, in the tables at the end of section K. Check whether each fix truly closes its finding (above all: is there still any route by which dirty cash becomes clean outside a laundering route, or any buy-and-sell loop that profits?), and judge the whole gate afresh. Logged minor findings from attempts 1 to 3: do not re-raise one unless you judge it in fact Required.

**Rachel's no-blockers rule (7 December 2026).** Rachel ruled: "no blockers, you guys decide ill veto later if i see something i dont like". Every working assumption the program was holding for her (including Gate 4's J rows) is now a decision that stands until she vetoes it, logged in `/mnt/project-files/era2-sandbox/04_decisions_log.md`. Treat those decisions as settled for this review; an open question of Rachel's is not a defect. Canon owned by the story or map threads still stands as those threads have it (Gate 3's A3).

## Sources to check against (do your own checks)

- **Appendix C v2.12:** `/mnt/project-files/gdd-notes/appendix_c_rough_concepts_v2_12.md`, above all C.1, C.3, C.5 to C.10, C.12 to C.14 and C.16.
- **Session 1 (Appendix D v1):** `/mnt/project-files/gdd-notes/appendix_d_era2_sandbox_content_v1.md`, every "Money and links" line and every price in SB-001 to SB-048.
- **The Gate 1 baseline:** `/mnt/project-files/era2-sandbox/gates/gate-01_sandbox_baseline.md` (XC-01, XQ-01, XQ-18, XQ-21, XQ-22, XG-078, XG-089, XG-116 to XG-119).
- **Gate 2:** `/mnt/project-files/era2-sandbox/gates/gate-02_pillars_and_template.md` (P4, P6, P9, P13).
- **The GDD:** `/mnt/project-files/Fortuna_Bay_Master_GDD_v2_12.pdf`. Extract it with `pdftotext -layout` to /tmp; check section 8's prices.
- **The story's ruling on money:** DOC-04 section 19.3 in `/mnt/project-files/road-to-triple-a/working/doc04_revision4_2_rev197.md` (a local copy; the live revision is later).
- **The map program:** `/mnt/project-files/fortuna-map/01_roadmap.md` (Gate 76's island) and `/mnt/project-files/fortuna-map/working/map_idea_ledger.md` (MI-131).
- **The map idea ledger** entries that land here: MI-105, MI-111, MI-112, MI-113, MI-116, MI-121, MI-131, MI-174 (Gate 1 section E and its addenda; Gate 2's session 6 addendum), and MI-091, MI-141 and MI-175, which version 4 cites; the conflict register `/mnt/project-files/era2-sandbox/working/conflict_register.md` (XC-05, XC-06); map Gate 5 (OQ-115) and Gate 6's GEO-19 in `/mnt/project-files/fortuna-map/gates/`.
- **The vehicle roster:** `/mnt/project-files/fortuna_bay_vehicle_roster_v3.xlsx` (prices).

`/mnt/project-files` is a network mount: give directory paths a trailing slash, and do not search it recursively.

## Tasks

1. **Coverage.** Is every price in Appendix C and session 1 in the register (section F), or marked superseded with a reason? Are the plot ladder (topped by the island), the body-sculpting ladder and the sponsor-challenge price there?
2. **The arithmetic.** Do the hours-to-purchase figures follow from the stated rates, stages and upkeep? Do the spreadsheet's numbers match the text? Is any item priced two ways?
3. **The design.** Does every activity have something big worth saving for early (P4)? Does any sink only drain (C.6's purpose test)? Can any loop farm money (buy-sell, repeat targets, competitions, laundering, sponsor bonuses), against C.13, C.14 and P13? Is the clean and dirty split workable for later gates?
4. **XC-01.** Is it resolved, or carried as pending with a working assumption, without contradicting DOC-04 19.3?
5. **Limits and canon.** Does anything break R-8 (no minors; never Stein Island; Gill Bates never there) or contradict canon or the map program?

## Sorting (Rachel's rule XD-06, program section 3 step 5)

The test: would a later gate build something different if this stayed as it is?
- **If yes, it is Required (large or medium) and holds the gate.** Examples: a price a later gate needs that is missing or contradictory; a money loop that lets a player farm; hours that do not follow from the rates; a contradiction with canon, Rachel's rulings or the map; a breach of R-8.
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

1. Return your full report as your final message. The author saves it to `/mnt/project-files/era2-sandbox/reviews/gate-04/findings_a4.md`. Use these sections:
   1. Verdict.
   2. Each acceptance criterion (Gate 4's four, and the C0 items that apply), met or not, with evidence.
   3. Required corrections, numbered R-n.
   4. Minor findings, numbered M-n.
   5. Optional suggestions.
   6. What you read and what you did not.
2. Do not edit any file. Do not write to the Claude Doc.
3. End with the verdict, and the R-n and M-n lists, one line each.
