# Review brief: Gate 10, attempt 3, of the Fortuna Bay Era 2 sandbox program

You are a fresh, blind critic. You have no stake in this work and no memory of it.

## The project

Fortuna Bay is an adult open-world crime game. Its owner, Rachel, runs an Era 2 sandbox program that designs everything the player does after the story ends, in 100 gates. Each gate passes only on a fresh critic's verdict.

Read these first:
- `/mnt/project-files/era2-sandbox/00_program.md`:
  - section 2 (R-1 to R-10);
  - section 3 (how a gate runs, and step 5's sorting);
  - section 7 (Rachel's XD directions; XD-10 above all).
- `/mnt/project-files/era2-sandbox/01_roadmap.md`:
  - C0 at the top, and the catalogue gates' common acceptance, K1 to K4;
  - the entry "### 10. IDs, data schema and the item database";
  - every entry marked *(catalogue)*.

## What you judge

Gate 10's deliverable, version 3, in two files:
- `/mnt/project-files/era2-sandbox/gates/gate-10_item_database.md`
- `/mnt/project-files/era2-sandbox/gates/gate-10_item_database.xlsx`, the database file. Open it with Python's openpyxl.

This is its third review. Attempt 1's findings are in `/mnt/project-files/era2-sandbox/reviews/gate-10/findings_a1.md` and attempt 2's in `findings_a2.md` (4 required); version 3's section I lists how each of attempt 2's was answered, and section I2 attempt 1's. Versions 1 and 2 are in `/mnt/project-files/era2-sandbox/working/` if you need them. Check every attempt-2 Required finding is truly fixed, then judge the whole gate fresh: a fix can open a new hole. Judge it against:
- **The roadmap entry's deliverable and its three acceptance criteria:**
  1. every catalogue gate's fields are covered;
  2. IDs do not collide with story, map or this program's other schemes;
  3. the sample rows pass K1 to K4.
- **XD-10** (ED-132).
- **The hand-offs earlier gates gave Gate 10:**
  - Gate 2's template, field 1: "ID: fixed at Gate 10";
  - Gate 7 D2, seats and trunk, with XF-519 and XF-520 in the findings ledger;
  - Gate 1's XG-080 and XG-082, and the store table under B2;
  - Gate 6 G, the K3 ranges, and Gate 6 B to E.
- **The C0 items that apply,** above all (b) canon, (c) era, (d) numbers, (e) originality and (i) stands.

**Rachel's no-blockers rule (7 December 2026):** "no blockers, you guys decide ill veto later if i see something i dont like". Every question the program held for her is a logged decision that stands until she vetoes it, in `/mnt/project-files/era2-sandbox/04_decisions_log.md`. This gate's decisions are ED-184 to ED-190 (ED-188 amended in version 2, ED-189 in version 3) and ED-212 to ED-214. Treat logged decisions as settled.

## Sources to check against (do your own checks)

- **Gates 1 to 8,** in `/mnt/project-files/era2-sandbox/gates/`. Gate 9 is not passed and is in escalation; Gate 10 must not rely on it.
- **Roster v3:** `/mnt/project-files/fortuna_bay_vehicle_roster_v3.xlsx`, sheet "All Vehicles Master". Check its IDs and classes.
- **Other schemes, for the collision check:**
  - the map program, `/mnt/project-files/fortuna-map/`: `00_program.md`, `01_roadmap.md`, `gates/`, and `working/map_idea_ledger.md`;
  - the story thread, `/mnt/project-files/road-to-triple-a/working/`;
  - DOC-04 extracts, `/mnt/project-files/era2-sandbox/working/doc04_rev230/`.
- **Appendix C v2.12:** `/mnt/project-files/gdd-notes/appendix_c_rough_concepts_v2_12.md` (C.6, C.8 to C.10 and C.14).
- **The findings ledger** (`02_findings_ledger.md`) and the conflict register (`working/conflict_register.md`).

`/mnt/project-files` is a network mount. Give directory paths a trailing slash, and do not search it recursively; read named files.

## Tasks

1. **Coverage (acceptance 1).** For every catalogue gate, is each thing its roadmap entry names a field in the schema? Are the roadmap's named columns there?
2. **IDs (acceptance 2).** Do the shape, the 26 catalogue codes and the family and game codes avoid every scheme in the three programs? Run your own check. Are the ID rules workable for 100 gates of content (lines, grades, Not used, re-filing, serial blocks, one home per thing, and A7's spec IDs)?
3. **Samples (acceptance 3).** For each sample row, check:
   - K1: every field present, using the tokens as B1 defines them;
   - K3: Gate 6 G's ranges, ladder prices, points as slot × grade share, wear figures, and the base caps;
   - prices against Gate 4's F rows;
   - K4: names against Gate 3;
   - eras against Gate 8, by E4's rule (ED-190), and `tier` and `grade` by ED-189.

   Also judge whether the PENDING tokens make the samples hollow, or are a fair way to fix a schema before its owners exist.
4. **Hand-offs and XD-10.**
   - Are Gate 7's seats and trunk, XF-519 and XF-520 handled?
   - Is Gate 2's spec ID handled?
   - Do the web store's fields follow ED-132?
5. **Canon and limits.**
   - Does anything contradict DOC-04, Rachel's directions, Appendix C's lines marked as Rachel's call, the map's passed gates or adopted ideas, or Gates 1 to 8, without a conflict-register entry?
   - Does R-8 hold?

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

1. Return your full report as your final message. The author saves it to `/mnt/project-files/era2-sandbox/reviews/gate-10/findings_a3.md`. Use these sections:
   1. Verdict.
   2. Each acceptance criterion, the hand-offs and the C0 items that apply: met or not, with evidence.
   3. Required corrections, numbered R-n, each with what a fix must show.
   4. Minor findings, numbered M-n.
   5. Optional suggestions.
   6. What you read and what you did not.
2. Do not edit any file. Do not write to any Claude Doc.
3. End with the verdict, then the R-n and M-n lists, one line each.

## Required report format, and where the files are now (added 9 December 2026 for the taskboard, T-007)

**Where the files are.** The program moved from `/mnt/project-files/` into the git repository `alwaysjungle/claude-taskboard`, unchanged. Read every `/mnt/project-files/...` path in this brief through `projects/fortuna-bay/era2-sandbox/PATHS_IN_THIS_REPO.md` (for example, `/mnt/project-files/era2-sandbox/` is `projects/fortuna-bay/era2-sandbox/`, and the GDD, the roster, DOC-04, the story directions and the map files are under `projects/fortuna-bay/sources/`). On this machine `/mnt/project-files/` is a different folder: do not use it. The Claude Doc of the story plan may not open for you; if it does not, use the exports in `projects/fortuna-bay/sources/story/story_plan_doc/` and say so.

**What you review.** The author gives you a commit sha and a read-only checkout of the repository at that commit. Read the repository at that commit only (the checkout, or `git show <sha>:<path>`). Commit nothing and edit nothing.

**The shape of your report.** The author saves your final message verbatim as `reviews/gate-10/findings_a3.md` and may not edit it, and a checker script (`tools/check_gates.py`) rejects a report that does not follow this shape. Put this at the top, then the sections below it, in this order:

```
Reviewed commit: <full git sha the critic read>
Deliverable: gates/gate-10_item_database.md
Critic: <agent type>, Opus 5.5, max effort, launched <ISO time>
Started: 2026-12-09T15:04Z
Finished: 2026-12-09T15:41Z
Tool calls: <number>
Verdict: PASS | REVISE | INSUFFICIENT EVIDENCE

### Criterion (1)
Met: yes | no
> E: gates/gate-NN_<name>.md L123: "exact text copied from that line, at least 20 characters"
<reasoning>
... one section per acceptance criterion (1)..(n) of the gate's roadmap entry ...
### C0 (a)
... one section for each C0 letter a b c d e f g h i j k l (Met: n/a with a reason where it does not apply) ...
### Required corrections
### Minor findings
### Optional
### Earlier passed gates still stand
### What I read
```

Rules the checker applies to that shape:
- **Started** and **Finished** are your real start and finish times in UTC (run `date -u +%Y-%m-%dT%H:%MZ` at your first and last step). **Tool calls** is your own honest count. Never round them up.
- One `### Criterion (k)` section for each acceptance criterion of the gate's roadmap entry, and one `### C0 (x)` section for each of the twelve letters a b c d e f g h i j k l, each with a `Met: yes`, `Met: no` or `Met: n/a` line.
- **Every** one of those sections, n/a ones included, has at least one evidence line in exactly this form, on a line of its own: `> E: <path> L<line>: "<exact text, at least 20 characters>"`. The text must appear in that file at the reviewed commit within 5 lines of the line number. `<path>` is relative to `projects/fortuna-bay/era2-sandbox/`, or to `projects/fortuna-bay/` when it starts with `sources/`. Copy the text exactly from the file (use `grep -n` or `sed -n`), on one line, with no quotation marks inside it.
- The rest of the report (required corrections R-n with what a fix must show, minor findings M-n, optional points, the check that passed gates still stand, what you read) is as the Output section above asks; keep the R-n and M-n numbering.
