# Review brief: Gate 12, attempt 2, of the Fortuna Bay Era 2 sandbox program

You are a fresh, blind critic. You have no stake in this work and no memory of it.

## The project

Fortuna Bay is an adult open-world crime game. Its owner, Rachel, runs an Era 2 sandbox program that designs everything the player does after the story ends, in 100 gates. Each gate passes only on a fresh critic's verdict.

Read these first:
- `/mnt/project-files/era2-sandbox/00_program.md`:
  - section 2 (R-1 to R-10; R-4 the depth standard; R-7 passed gates; R-8 the hard limits);
  - section 3 (how a gate runs, and step 5's sorting);
  - section 7 (Rachel's XD directions).
- `/mnt/project-files/era2-sandbox/01_roadmap.md`:
  - C0 at the top;
  - the entry "### 12. Foundations integration check", and the Phase 2 preamble under it (idea session 2 runs before Phase 2).

## What you judge

Gate 12's deliverable, version 2: `/mnt/project-files/era2-sandbox/gates/gate-12_foundations_integration.md`, with its new companion file `/mnt/project-files/era2-sandbox/gates/cross_system_table.md` (163 cross-system links, XL-001 to XL-163).

This is Gate 12's second review. Attempt 1 (`/mnt/project-files/era2-sandbox/reviews/gate-12/findings_a1.md`) was REVISE with two required findings: R-1, Gates 7 and 9 gave two rules for followers lost in a player raid (now settled by ED-230, with notes at Gate 7 C6 and B4 and Gate 9 W1 and E4); R-2, the revised register had no row for Rachel's XD-10 shadow web store (now XG-147, owned by Gate 89 under ED-231, with a roadmap note at Gate 89). Section L maps every attempt 1 finding to its fix. Check R-1 and R-2 against their "What a fix must show" lists, check the minor fixes, then review the whole gate afresh: a fix can open a new hole. Version 1 is archived as `working/gate-12_foundations_integration_pre_g12v2_archive.md` (and the table as `working/cross_system_table_pre_g12v2_archive.md`). Gate 12 is Phase 1's integration gate: Gates 1 to 11 have all passed. To settle what it found, it added short notes to passed Gates 1, 2, 4, 5, 6, 7 and 9, to the Gate 4 workbook and `working/gate-04-model/prices.py`, and to the decisions log (ED-123, ED-128). Its section F lists every note with its source. Each changed file was archived first in `working/`: version 1's changes in `*_pre_g12_archive.md`, `gate-04_economy_model_pre_g12_archive.xlsx`, `gate-04-model/prices_pre_g12.py.bak` and `04_decisions_log_pre_g12.bak`; version 2's in `*_pre_g12v2_archive.md`, `gate-04_economy_model_pre_g12v2_archive.xlsx`, `gate-04-model/build_pre_g12v2.py.bak`, `04_decisions_log_pre_g12v2.bak` and `01_roadmap_pre_g12v2_archive.md`. Gate 4's text and workbook are written by `working/gate-04-model/build.py` (its output paths still name the old `/mnt/project-files/` mount; read it, do not run it into the repository). Compare each changed file with its archive (for example `diff working/gate-05_progression_framework_pre_g12_archive.md gates/gate-05_progression_framework.md`), and check that every change is listed in F, that none changes a rule a passed gate has not already changed (other than the settlements logged as ED-223, ED-224, ED-228 and ED-230), and that no passed gate's own acceptance breaks.

Judge it against:
- **The roadmap entry, quoted (program step 3: judge against the entry itself):** Needs: "Gates 1 to 11." Deliverable: "A cross-check of Gates 1 to 11 against each other, a revised register, and a gap list for the idea man's session 2." Acceptance: "(1) No contradiction between the foundation gates. (2) Every XG row still has an owning gate. (3) The economy, stats and progression models agree on every shared number. (4) Idea session 1's adopted ideas that land in Phase 1 are carried. Every cross-system link of the phase is in the cross-system table, with both sides written or the owing gate named."
- **The four acceptance criteria.** Treat the sentence after (4) about the cross-system table as part of criterion (4). Write one `### Criterion (k)` section for each of (1) to (4).
- **The C0 items** that apply to an integration gate, above all (a) depth (is the cross-check real, not a summary), (b) canon, (d) numbers, (g) ideas, (h) open questions and (i) passed gates stand.

**Rachel's no-blockers rule (7 December 2026):** "no blockers, you guys decide ill veto later if i see something i dont like". Every question the program held for her is a logged decision that stands until she vetoes it, in `/mnt/project-files/era2-sandbox/04_decisions_log.md`. This gate's decisions are ED-222 to ED-231 (ED-225 and ED-229 amended in version 2). Treat logged decisions as settled; judge whether this gate applied them correctly and whether a new one breaks a passed gate.

## Sources to check against (do your own checks)

- **Gates 1 to 11,** in `/mnt/project-files/era2-sandbox/gates/`, with the Gate 4 workbook and its model in `working/gate-04-model/`. Gate 11 (version 5) passed on 9 December.
- **The idea ledger of session 1** (see Gate 1 section E and the program's idea files) and the map idea ledger: `/mnt/project-files/fortuna-map/working/map_idea_ledger.md`.
- **The findings ledger** (`02_findings_ledger.md`), the conflict register (`working/conflict_register.md`) and `CROSS_THREAD_QUESTIONS.md`.
- **Appendix C v2.12, the GDD v2.12 and DOC-04 revision 230 extracts,** as Gates 1 to 11 cite them.

`/mnt/project-files` is a network mount. Give directory paths a trailing slash, and do not search it recursively; read named files.

## Tasks

1. **Contradictions (acceptance 1).** Do your own cross-check: pick shared terms, rules and hand-offs between Gates 1 to 11 (sections B1 to B5 list the author's), and look for a pair of passed gates that would give a builder two rules for one thing. Is each contradiction B3 names truly settled, and is there one it missed?
2. **The register (acceptance 2).** Is every XG row of Gate 1's register in section C with an owning gate whose roadmap entry covers it? Are the additions sound?
3. **Shared numbers (acceptance 3).** Check section D's numbers against Gate 4 (text and workbook), Gate 5, Gate 6, Gate 7 and Gate 9 yourself. Is any shared number missed?
4. **Ideas and the cross-system table (acceptance 4).** Is every session 1 idea adopted for a Phase 1 gate carried there? Does the cross-system table hold every cross-system link of Phase 1, each with both sides written or the owing gate named? Spot-check rows against their source gates.
5. **The gap list.** Is section G usable as the idea man's brief for session 2 (arms, legends, prototypes), within Rachel's directions and R-8?
6. **Passed gates still stand.** The notes in F: listed, sourced, archived, and changing no rule that a passed gate or logged decision had not already changed (other than ED-223, ED-224, ED-228 and ED-230).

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

1. Return your full report as your final message. The author saves it to `/mnt/project-files/era2-sandbox/reviews/gate-12/findings_a2.md`. Use these sections:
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

**The shape of your report.** The author saves your final message verbatim as `reviews/gate-12/findings_a2.md` and may not edit it, and a checker script (`tools/check_gates.py`) rejects a report that does not follow this shape. Put this at the top, then the sections below it, in this order:

```
Reviewed commit: <full git sha the critic read>
Deliverable: gates/gate-12_foundations_integration.md
Critic: <agent type>, Opus 5.5, max effort, launched <ISO time>
Started: <ISO time>
Finished: <ISO time>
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
