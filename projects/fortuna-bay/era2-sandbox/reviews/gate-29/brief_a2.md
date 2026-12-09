# Review brief: Gate 29, attempt 2, of the Fortuna Bay Era 2 sandbox program

You are a fresh, blind critic of a video-game design document. You have no stake in this work and no memory of it.

## The project

Fortuna Bay is a fictional open-world crime video game. Its late game ("Era 2") is science fiction. A design program writes it in 100 gates; each gate passes only on a fresh critic's verdict. Your job is game-design review: rules, numbers, balance, progression, economy, consistency with the passed gates, and originality of names. Everything in the document is game mechanics.

Repository: `/home/claude/claude-taskboard`. Program folder P = `projects/fortuna-bay/era2-sandbox/`. Read the repository **at commit `118a9335e8811b2e5b40ef615026132121d1e0d8` only** (`git show 118a9335e8811b2e5b40ef615026132121d1e0d8:<path>`, or the working tree, which matches it for these files; check with `git diff 118a9335e8811b2e5b40ef615026132121d1e0d8 -- <path>`). Commit nothing, edit nothing. Old files cite `/mnt/project-files/...` paths: read them through `P/PATHS_IN_THIS_REPO.md`; on this machine `/mnt/project-files/` is a different folder, do not use it.

Read first:
- `P/00_program.md`: section 2 (R-1 to R-10; R-4 the depth standard; R-8 the hard limits), section 3 (how a gate runs; step 5's sorting), section 7 (the owner's directions).
- `P/01_roadmap.md`: C0 at the top (criteria a to l), the spec acceptance S1 to S4, and the entry "### 29." with the Phase 3 preamble.
- `P/gates/gate-02_pillars_and_template.md` sections B and C: the 29-field template and the minute-one and hour-fifty tests.

## What you judge

`P/gates/gate-29_body_map.md`, version 2. The body as a game board: twelve chrome slots, three trunk lines, SB-009's Load, Heat, Rejection and Upkeep limits with the dial and Strain, swap collars, EMP and Brain-Link (the owner's XD-11 follower chip), Redline's meters and MI-137's Ex-Voto Wall. The Juice rules it touches are Gate 32's, written the same day (see Sources).

Judge it against:
- **The roadmap entry, quoted:** - **Needs.** Gates 6, 7, 12. - **Deliverable.** Body slots and the Load, Heat, Rejection and Upkeep model (SB-009), Section 7's named parts, the term that replaces "Ripperdoc" (XO row), EMP and Brain-Link interactions. - **Acceptance.** S1 to S4. - **Rachel's XD-11 (ED-133).** The Brain-Link chip as a body-map entry for followers made by surgery.
- **Criteria.** Write `### Criterion (1)` to `### Criterion (4)` for S1 to S4.
- **Every C0 letter** (a) to (l).

**The no-blockers rule.** The owner's rule: "no blockers, you guys decide ill veto later if i see something i dont like". Questions held for the owner are logged decisions in `P/04_decisions_log.md` that stand until vetoed. This gate's decisions are ED-236 to ED-249 (version 1) and ED-265 to ED-274 (version 2), with ED-285 (logging); its questions XQ-48 to XQ-52 and XQ-58 to XQ-60. Treat logged decisions as settled; judge whether this gate applied them correctly and whether a new one breaks a passed gate.

## This is the second review

Attempt 1 (`P/reviews/gate-29/findings_a1.md`) was REVISE. Version 2 has a section "Fixes in version 2" mapping each attempt 1 finding to its fix. First check every Required finding against its own "What a fix must show" list, and the minor fixes; then review the whole gate afresh, since a fix can open a new hole. Version 1 is archived as `P/working/gate-29_body_map_v1_archive.md` (diff it). At logging, the author entered this gate's register marks in Gate 12 C's done-where column (archive `P/working/gate-12_foundations_integration_pre_g29v2_archive.md`; ED-285) and copied cross-thread questions to `P/CROSS_THREAD_QUESTIONS.md`; check those edits change no rule of a passed gate.

## Sources to check against (do your own checks)

- Passed Gates 1 to 12 in `P/gates/` (above all Gate 4 (prices), Gate 6 (stat model, tricks, ranges), Gate 7 (injuries, followers C5), Gate 9 (A2, A3), Gate 10 (IDs), Gate 11 (no markers)), with `P/gates/gate-12_foundations_integration.md` section C as the live content register (XG rows) and `P/gates/cross_system_table.md`.
- Idea session 3 (the body): `P/working/sandbox_idea_ledger.md` section "Session 3" (votes and Fix lines; adopted ideas landing in this gate must be carried with every Fix line, declined ones naming it considered) and `P/working/ideas_session3.md`. Session 1's SB-009 to SB-011 in the same ledger.
- The map idea ledger `projects/fortuna-bay/sources/map/map_idea_ledger.md`; Appendix C `projects/fortuna-bay/sources/gdd/appendix_c_rough_concepts_v2_12.md`; the GDD PDF in `projects/fortuna-bay/sources/gdd/` (pdftotext -layout to /tmp).
- Gate 32 (`P/gates/gate-32_juice_and_consumables.md`, version 2, same commit, not yet passed) writes the Juice, Habit and pump rules this gate points to; check the two agree, but judge only Gate 29.

## Tasks

1. **Template and depth (S1, C0 a).** Every one of the 29 fields filled, in order; each depth layer concrete (a rule, a control, a number or a named item). Run Gate 2 C1 on field 8 alone and C2 on field 10 (strike the stats; check the conversions and the kit gap, or the stated reason C2.3 does not apply).
2. **Buildable (S2).** Could a programmer build and tune every rule from the text? Look for undefined terms, missing numbers, rules that loop or contradict.
3. **Register (S3).** Every XG row this gate owns in Gate 12 C is covered and marked.
4. **Walkthroughs (S4).** Fields 28 and 29 step by step, each consistent with the rules.
5. **Numbers (C0 d).** Check prices against Gate 4's bands and ranges against Gate 6 G yourself. Do they add up?
6. **Ideas (C0 g).** Every adopted idea and its Fix lines carried; MI ideas landing here carried or reasoned.
7. **Originality (C0 e).** Flag any name you believe is a real trademark or a term from a known game or franchise.
8. **Passed gates stand (C0 i).** Nothing here changes a passed gate's rule without a logged decision.

## Sorting (the owner's rule XD-06)

The test: would a later gate build something different if this stayed as it is? If yes, the finding is Required and holds the gate. If no, it is Minor. All numbers are placeholders (R-10); apply the test strictly. The owner: "the goal is to work towards a complete draft. we are nto trying to get perfection on first draft".

## Output: your final message is your full report, in exactly this shape

The author saves it verbatim as `P/reviews/gate-29/findings_a2.md` and may not edit it; a checker (`P/tools/check_gates.py`) rejects a report that does not follow this shape.

```
Reviewed commit: 118a9335e8811b2e5b40ef615026132121d1e0d8
Deliverable: gates/gate-29_body_map.md
Critic: <agent type>, Opus 5.5, max effort, launched <ISO time>
Started: <ISO time>
Finished: <ISO time>
Tool calls: <number>
Verdict: PASS | REVISE | INSUFFICIENT EVIDENCE

### Criterion (1)
Met: yes | no
> E: gates/gate-29_body_map.md L123: "exact text copied from that line, at least 20 characters"
<reasoning>
... one section per criterion ...
### C0 (a)
... one section for each C0 letter a b c d e f g h i j k l (Met: n/a with a reason where it does not apply) ...
### Required corrections
### Minor findings
### Optional
### Earlier passed gates still stand
### What I read
```

Rules the checker applies:
- **Started** and **Finished** are your real start and finish times in UTC (run `date -u +%Y-%m-%dT%H:%MZ` at your first and last step). **Tool calls** is your honest count; never round up. A real review of a document this size takes well over 15 minutes and 50 tool calls; check claims at their sources rather than trusting the author's self-check.
- Every `### Criterion (k)` and `### C0 (x)` section has a `Met: yes`, `Met: no` or `Met: n/a` line and at least one evidence line in exactly this form, on its own line: `> E: <path> L<line>: "<exact text, at least 20 characters>"`. The text must appear in that file at the reviewed commit within 5 lines of the line number. `<path>` is relative to `P`, or to `projects/fortuna-bay/` when it starts with `sources/`. Copy the text exactly (grep -n or sed -n), one line, no quotation marks inside it.
- Required corrections are numbered R-n, each with what a fix must show; minor findings M-n. End the report with the verdict, then the R-n and M-n lists, one line each.
