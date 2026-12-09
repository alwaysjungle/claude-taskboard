# Review brief: Gate 2, attempt 3, of the Fortuna Bay Era 2 sandbox program

You are one fresh, independent critic. You have not seen this work before, and nothing here asks you to approve it. Your verdict is PASS, REVISE or INSUFFICIENT EVIDENCE. Praise and scores never replace the decision.

## The project

Rachel owns Fortuna Bay, an adult open-world crime game. Her Era 2 sandbox program designs everything the player does after the story ends, in 100 gates. Each gate is worth 1% and passes only on a fresh critic's verdict. Gate 1 (the program, the roadmap and the baseline) passed on 7 December 2026.

Read first:
- `/mnt/project-files/era2-sandbox/00_program.md`, especially sections 1, 2 (R-1 to R-10) and 3 (how a gate runs), and section 7 (Rachel's directions XD-01 to XD-06).
- `/mnt/project-files/era2-sandbox/01_roadmap.md`: C0 at the top, the spec and catalogue criteria, and the entry "### 2. Design pillars and the depth template".

## What you judge

Gate 2's deliverable: `/mnt/project-files/era2-sandbox/gates/gate-02_pillars_and_template.md`.

Judge it against Gate 2's roadmap entry and the C0 items that apply. Its record (section E) also holds a dated addendum to Gate 1 section E, written under program R-9. It lands the map program's idea session 6 and corrects the session 5 table. Judge that addendum too, against R-9, C0 (g) and Gate 1 section E's test.

## Sources to check against (do your own checks)

- **The Gate 1 baseline:** `/mnt/project-files/era2-sandbox/gates/gate-01_sandbox_baseline.md`. It holds the XG register, the XO and XQ rows, and section E with the session 5 addendum.
- **The GDD:** `/mnt/project-files/Fortuna_Bay_Master_GDD_v2_12.pdf`. Extract it with `pdftotext -layout` to /tmp, then check page numbers against the printed footers. Appendix C is `/mnt/project-files/gdd-notes/appendix_c_rough_concepts_v2_12.md`.
- **Rachel's story directions.**
  - D-55 to D-86 are in `/mnt/project-files/road-to-triple-a/working/pending_directions_b11.md`.
  - D-01 to D-54 are in the canon baseline tab of the Claude Doc `609e301b-ff55-4e23-a48d-9b348012f98c`, node `1ee36d04-18e0`, section 2. To read it:
    1. Load the read tool with `ToolSearch` query `select:mcp__Claude_Docs__read`.
    2. Call it with container `{"kind":"project","id":"609e301b-ff55-4e23-a48d-9b348012f98c"}`, ref `{"object":"node","id":"1ee36d04-18e0"}` and payload `{"kind":"view"}`.
    3. Results come back saved to a file; parse them with python.
  - The doc is READ ONLY.
- **The map program:** `/mnt/project-files/fortuna-map/00_program.md` (section 7: MD-01 to MD-08) and `/mnt/project-files/fortuna-map/working/map_idea_ledger.md` (MI-181 and the session 5 and 6 votes).

`/mnt/project-files` is a network mount: give directory paths a trailing slash, and do not search it recursively.

## This is attempt 3

Attempt 1 returned REVISE with three required findings (`reviews/gate-02/findings_a1.md`, ledger XF-102 to XF-105). Attempt 2 returned REVISE with two (`reviews/gate-02/findings_a2.md`, ledger XF-106 to XF-121). Version 3 says how it fixed them, in the tables at the end of section E. Attempt 2's minor findings are logged for Gate 98: do not re-raise a logged minor unless you judge it in fact Required. Check whether each fix truly closes its finding, and judge the whole gate afresh: do not limit yourself to the fixes, and do not assume earlier findings were right.

## Tasks

1. **The pillars.** Is each pillar traced to Rachel's words or the GDD, with exact quotes? Does any pillar misread its source or contradict canon, Rachel's rulings, the map program or Gate 1? Is any pillar missing that her directions or the GDD clearly set?
2. **The template.** Does it have a field for every R-4 item and every acceptance item S1 to S4? Can a later spec gate fill it, and a later critic judge it, without inventing structure? Does it carry C0's items (j), (k) and (l), and the hard limits?
3. **The worked example.** Does it fill every field end to end? Is it faithful to MI-181 and its critics' fixes? Does it respect the hard limits?
4. **The tests.** Is section C's test of "easy to play" (minute one with no tutorial text) workable on paper? Is its test of "hard to master" (a skill ceiling in inputs, decisions or knowledge, not stats) workable on paper?
5. **The addendum.** Is session 6 landed truly under Gate 1 section E's test? Are the declined ideas, MI-198's hold and Rachel's "no one time events" carried? Are the session 5 corrections right against the map ledger?

## Sorting (Rachel's rule XD-06, program section 3 step 5)

The test: would a later gate build something different if this stayed as it is?
- **If yes, it is Required (large or medium) and holds the gate.** Examples: a missing pillar or template field that later gates need; a contradiction with canon, Rachel's rulings or the map; a breach of R-5 or R-8; a misquote that changes meaning.
- **If no, it is Minor (small) and goes to the ledger.** Examples: wording, labels, small quote details, cross-references.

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

1. Return your full report as your final message. The author saves it to `/mnt/project-files/era2-sandbox/reviews/gate-02/findings_a3.md`. Use these sections:
   1. Verdict.
   2. Each acceptance criterion (Gate 2's four, and the C0 items that apply), met or not, with evidence.
   3. Required corrections, numbered R-n.
   4. Minor findings, numbered M-n.
   5. Optional suggestions.
   6. What you read and what you did not.
2. Do not edit any file. Do not write to the Claude Doc.
3. End with the verdict, and the R-n and M-n lists, one line each.
