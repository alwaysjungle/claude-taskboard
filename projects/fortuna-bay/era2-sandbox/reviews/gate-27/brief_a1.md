# Review brief: Gate 27, attempt 1, of the Fortuna Bay Era 2 sandbox program

You are a fresh, blind critic of a video-game design document. You have no stake in this work and no memory of it.

## The project

Fortuna Bay is a fictional open-world crime video game. Its late game ("Era 2") is science fiction. A design program writes it in 100 gates; each gate passes only on a fresh critic's verdict. Your job is game-design review: rules, numbers, balance, progression, economy, consistency with the passed gates, and originality of names. Everything in the document is game mechanics.

Repository: `/home/claude/claude-taskboard`. Program folder P = `projects/fortuna-bay/era2-sandbox/`. Read the repository **at commit `497a7cca2e5c6f4abc7523e5ee2af3e03ca5904c` only** (`git show 497a7cca2e5c6f4abc7523e5ee2af3e03ca5904c:<path>`, or the working tree, which matches it for these files; check with `git diff 497a7cca2e5c6f4abc7523e5ee2af3e03ca5904c -- <path>`). Commit nothing, edit nothing. Old files cite `/mnt/project-files/...` paths: read them through `P/PATHS_IN_THIS_REPO.md`; on this machine `/mnt/project-files/` is a different folder, do not use it.

Read first:
- `P/00_program.md`: section 2 (R-1 to R-10; R-4 the depth standard; R-8 the hard limits), section 3 (how a gate runs; step 5's sorting), section 7 (the owner's directions).
- `P/01_roadmap.md`: C0 at the top (criteria a to l), the spec acceptance S1 to S4, and the entry "### 27." with the Phase 2 preamble.
- `P/gates/gate-02_pillars_and_template.md` sections B and C: the 29-field template and the minute-one and hour-fifty tests.

## What you judge

`P/gates/gate-27_combat_model.md`, version 1. The open-world combat model of a fictional video game, as game rules: the hit pipeline and harm table, damage classes, cover and armour values, gun handling (recoil, sway, reload as timings), the melee grammar (adopted SB-008), suppression and the break point, NPC Aim and Health, the Crew Locker (SB-072), the standoff, and the interface that chrome, consumables and injuries plug into. Every number is a game value; nothing in it is real-world handling.

Judge it against:
- **The roadmap entry, quoted:** - **Needs.** Gates 6, 7, 13 to 26. - **Deliverable.** Gunplay (recoil, handling, damage, armour, limb damage), the melee grammar (SB-008), cover, suppression, and how chrome, gear and skill combine. - **Acceptance.** S1 to S4. (5) Every weapon family's handling from Gates 13 to 22 is expressed in the model's terms.
- **Criteria.** Write `### Criterion (1)` to `### Criterion (4)` for S1 to S4, and `### Criterion (5)` for acceptance (5) (check it yourself with a short script over the keys of Gates 13 to 22 against section G).
- **Every C0 letter** (a) to (l).

**The no-blockers rule.** The owner's rule: "no blockers, you guys decide ill veto later if i see something i dont like". Questions held for the owner are logged decisions in `P/04_decisions_log.md` that stand until vetoed. This gate's decisions are ED-520 to ED-531; its questions XQ-109 to XQ-111; its conflict entries XC-30 and XC-31 in `P/working/conflict_register.md`. Treat logged decisions as settled; judge whether this gate applied them correctly and whether a new one breaks a passed gate.

## Sources to check against (do your own checks)

- Passed Gates 1 to 12 in `P/gates/` (above all Gate 4 (prices), Gate 6 (stat model, tricks, ranges G, wear E), Gate 7 (B1 to B4 health and injuries, C2 followers), Gate 10 (`combat_stats`, `armour_value`), Gate 11 (no markers)), with `P/gates/gate-12_foundations_integration.md` section C as the live content register (XG rows) and G (GP rows), and `P/gates/cross_system_table.md`.
- The passed arms catalogues, Gates 13 to 26 (`P/gates/gate-13_*.md` to `P/gates/gate-26_*.md`; latest reports in `P/reviews/`): Gate 13 at version 4, Gate 18 at version 3, Gate 22 at version 2, Gate 23 at version 3, Gate 24 at version 2, Gate 25 at version 3 (ED-536, passed after this gate was written; its ED-506 and ED-507 stand unchanged), Gate 26 at version 2. Check yourself that every "Gate 27" hand-off in them has an answer here or a reason, and that no row's fixed fact is moved. Gate 32 (passed) for consumables; Gate 29 is parked (cite only).
- Idea sessions: `P/working/sandbox_idea_ledger.md` (SB-008, SB-063, SB-072, SB-074 and their critics' Fix lines) and `P/working/ideas_session2.md`; SB-008 full text in `projects/fortuna-bay/sources/gdd/appendix_d_era2_sandbox_content_v1.md`. The map idea ledger `projects/fortuna-bay/sources/map/map_idea_ledger.md` (MI-041 and any other idea sent to Gate 27). The GDD PDF in `projects/fortuna-bay/sources/gdd/` (pdftotext -layout to /tmp). Ignore `P/working/held_reviews/`. Judge only Gate 27.

## Tasks

1. **Template and depth (S1, C0 a).** Every one of the 29 fields of Gate 2's template filled, in order (section H); each depth layer concrete (a rule, a control, a number or a named item).
2. **Buildable (S2).** Could a programmer build and tune every rule from the text? Is the order of operations complete and unambiguous; does every number a weapon card carries reach a defined use; any undefined terms, missing numbers, loops or contradictions (above all between A, B, D and E's stacking)?
3. **Register (S3).** Every XG row this gate owns in Gate 12 C is covered and marked; GP rows it answers are answered.
4. **Walkthroughs (S4).** The paper walkthrough step by step, each consistent with the rules. Run at least two fights of your own through A to E.
5. **Numbers (C0 d).** Check the harm table against Gate 7's health and Gate 6 G's ranges yourself (shots to drop at each tier and band), and any price (the Crew Locker) against Gate 4. Is any weapon family or class strictly dominant under the model?
6. **Ideas (C0 g).** Every adopted idea and its Fix lines carried; MI ideas landing here carried or reasoned.
7. **Originality (C0 e).** Flag any name you believe is a real trademark or a term from a known game or franchise.
8. **Passed gates stand (C0 i).** Nothing here changes a passed gate's rule without a logged decision.

## Sorting (the owner's rule XD-06)

The test: would a later gate build something different if this stayed as it is? If yes, the finding is Required and holds the gate. If no, it is Minor. All numbers are placeholders (R-10); apply the test strictly. The owner: "the goal is to work towards a complete draft. we are nto trying to get perfection on first draft".

## Output: your final message is your full report, in exactly this shape

The author saves it verbatim as `P/reviews/gate-27/findings_a1.md` and may not edit it; a checker (`P/tools/check_gates.py`) rejects a report that does not follow this shape.

```
Reviewed commit: 497a7cca2e5c6f4abc7523e5ee2af3e03ca5904c
Deliverable: gates/gate-27_combat_model.md
Critic: <agent type>, Opus 5.5, max effort, launched <ISO time>
Started: <ISO time>
Finished: <ISO time>
Tool calls: <number>
Verdict: PASS | REVISE | INSUFFICIENT EVIDENCE

### Criterion (1)
Met: yes | no
> E: gates/gate-27_combat_model.md L123: "exact text copied from that line, at least 20 characters"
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
