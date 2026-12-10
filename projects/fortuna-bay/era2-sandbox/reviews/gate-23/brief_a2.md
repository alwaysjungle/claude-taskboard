# Review brief: Gate 23, attempt 2, of the Fortuna Bay Era 2 sandbox program

You are a fresh, blind critic of a video-game design document. You have no stake in this work and no memory of it.

## The project

Fortuna Bay is a fictional open-world crime video game. Its late game ("Era 2") is science fiction. A design program writes it in 100 gates; each gate passes only on a fresh critic's verdict. This gate is an economy and content spec: the fictional arms houses behind the equipment catalogues of Gates 13 to 22, and the in-game arms trade as game systems. Your job is game-design review: coverage, numbers, consistency with the passed gates, and originality of names.

Repository: `/home/claude/claude-taskboard`. Program folder P = `projects/fortuna-bay/era2-sandbox/`. Read the repository **at commit `24c93b84c2b84b77e8c267758d449ba1e37fc869` only** (`git show 24c93b84c2b84b77e8c267758d449ba1e37fc869:<path>`, or the working tree, which matches it for these files; check with `git diff 24c93b84c2b84b77e8c267758d449ba1e37fc869 -- <path>`). Commit nothing, edit nothing. Old files cite `/mnt/project-files/...` paths: read them through `P/PATHS_IN_THIS_REPO.md`; on this machine `/mnt/project-files/` is a different folder, do not use it.

Read first:
- `P/00_program.md`: section 2 (R-1 to R-10; R-4 the depth standard; R-8 the hard limits), section 3 (how a gate runs; step 5's sorting), section 7 (the owner's directions).
- `P/01_roadmap.md`: C0 at the top (criteria a to l), and the entry "### 23." with the Phase 2 preamble.
- `P/gates/gate-10_item_database.md` (the `maker` and `store` fields, XL-079), `P/gates/gate-03_originality_bible.md` (A2, A5, C1, the XO and XS rows) and `P/gates/gate-04_economy_model.md` (the F rows and play-style income).

## What you judge

`P/gates/gate-23_arms_makers_trade.md`, version 2. Eleven original arms houses, a maker-assignment table for all 504 rows of Gates 13 to 22 (398 with a maker, 106 with a stated reason), model-name rules per house, and the arms trade (counters, black market, fences, deliveries to steal, legality and frisks, the shadow web store) with numbers.

Judge it against:
- **The roadmap entry, quoted:** - **Needs.** Gates 3, 4, 13 to 22. - **Deliverable.** The original arms houses (declined SB-002 reconsidered with its fixes), their lines, price bands and faction loyalties; the arms trade: stores, black market, fences, deliveries to steal, legality and frisks. - **Acceptance.** (1) Every catalogue row has a maker or a reason. (2) Every maker passes Gate 3. (3) The trade has buy, find, win and steal routes (C.8) with numbers. (4) Every pattern of Gates 13 to 22 gets an original maker and model name from these houses. - **Rachel's XD-10 (ED-132).** Which arms sell on the shadow web store and which stay counter-only; crates delivered to the base.
- **Criteria.** Write `### Criterion (1)` to `### Criterion (4)` for the four numbered acceptance points, and `### Criterion (5)` for Rachel's XD-10.
- **Every C0 letter** (a) to (l).

**The no-blockers rule.** The owner's rule: "no blockers, you guys decide ill veto later if i see something i dont like". Questions held for the owner are logged decisions in `P/04_decisions_log.md` that stand until vetoed. This gate's decisions are ED-426 to ED-437; and, for version 2, ED-448 to ED-455; its questions XQ-97 to XQ-99; its conflict entries XC-11 to XC-14 in `P/working/conflict_register.md`. Treat logged decisions as settled; judge whether this gate applied them correctly and whether a new one breaks a passed gate.

## This is the first counted review

Version 1 was reviewed once before its Needs had passed (ED-445). That report (`P/working/held_reviews/gate-23_findings_a1_held.md`) was PASS with 15 minors; it is held, not counted, and is not a findings file. Version 2 answers those minors, Gate 13 a3's M-2 (Drop on G4 and G5 rows) and Gate 22 a2's M-2 (where a Keeper stands), in a section "Version 2 changes" (ED-448 to ED-455). Version 1 is archived as `P/working/gate-23_arms_makers_trade_v1_archive.md`. You may read the held report and diff version 1, but judge version 2 fresh and on its own merits; the held verdict binds nothing.

## Sources to check against (do your own checks)

- Passed Gates 1 to 12 in `P/gates/` (above all Gate 4 (prices), Gate 6 (stat model, tricks, ranges), Gate 7 (injuries, followers C5), Gate 9 (A2, A3), Gate 10 (IDs), Gate 11 (no markers)), with `P/gates/gate-12_foundations_integration.md` section C as the live content register (XG rows) and `P/gates/cross_system_table.md`.
- Idea session 2 (equipment): `P/working/sandbox_idea_ledger.md` section "Session 2 retry" (votes and Fix lines; adopted ideas landing in this gate must be carried with every Fix line, declined ones naming it considered) and `P/working/ideas_session2.md`; session 1's arms ideas (SB-001, SB-008 and others) in the same ledger, full text in `projects/fortuna-bay/sources/gdd/appendix_d_era2_sandbox_content_v1.md`. `P/working/session2_context.md` holds Gate 12 G's gap list.
- The map idea ledger `projects/fortuna-bay/sources/map/map_idea_ledger.md`; Appendix C `projects/fortuna-bay/sources/gdd/appendix_c_rough_concepts_v2_12.md`; the GDD PDF in `projects/fortuna-bay/sources/gdd/` (pdftotext -layout to /tmp).
- Gate 14 (`P/gates/gate-14_bows_thrown_blackpowder.md`) and Gate 15 (`P/gates/gate-15_handguns.md`) have passed; Gate 13 (`P/gates/gate-13_melee.md`, passed at version 4) holds ED-316, the same-price reading for families sharing a slot. Gates 16 and 17 (`P/gates/gate-16_smgs_carbines_rifles.md`, `P/gates/gate-17_shotguns_mgs_snipers.md`) have passed; Gate 17's ED-367 sets keys per boss kind. Gate 18 (`P/gates/gate-18_launchers_explosives_heavy.md`, passed at version 3, ED-456) holds the damage-class list (ED-359) and its own keys (ED-374); its reports are in `P/reviews/gate-18/`. Gates 13 to 22 have all passed (Gate 13 at version 4, ED-447; Gate 18 at version 3, ED-456; Gate 22 at version 2, ED-446); their latest reports are in `P/reviews/`. Gate 22's legends need no maker. Check the maker table against the row tables of Gates 13 to 22 yourself (a short script is fine). Note any clash, but judge only Gate 23.

## Tasks

1. **Makers (criteria 1 and 4).** Every row of Gates 13 to 22 falls in exactly one maker assignment or a stated reason; the model-name rule gives an original name for every house pattern.
2. **Names (criterion 2, C0 e).** Every house and store name passes Gate 3; flag anything you believe is a real arms maker, model name or franchise term, or that points at one real maker by origin plus era plus product.
3. **Trade (criterion 3).** Buy, find, win and steal routes each have numbers inside Gate 4's economy and Gate 9's legality; the shadow web store split answers XD-10.
4. **Numbers (C0 d).** Markups, fence cuts, delivery sizes, frisk odds and heat against Gate 4 and the catalogue rows yourself.
5. **Ideas (C0 g).** Adopted ideas and Fix lines carried; SB-002 reconsidered with its fixes; MI ideas landing here carried or reasoned.
6. **Passed gates stand (C0 i).** No price, stat or source of a passed catalogue row changes without a logged decision.

## Sorting (the owner's rule XD-06)

The test: would a later gate build something different if this stayed as it is? If yes, the finding is Required and holds the gate. If no, it is Minor. All numbers are placeholders (R-10); apply the test strictly. The owner: "the goal is to work towards a complete draft. we are nto trying to get perfection on first draft".

## Output: your final message is your full report, in exactly this shape

The author saves it verbatim as `P/reviews/gate-23/findings_a2.md` and may not edit it; a checker (`P/tools/check_gates.py`) rejects a report that does not follow this shape.

```
Reviewed commit: 24c93b84c2b84b77e8c267758d449ba1e37fc869
Deliverable: gates/gate-23_arms_makers_trade.md
Critic: <agent type>, Opus 5.5, max effort, launched <ISO time>
Started: <ISO time>
Finished: <ISO time>
Tool calls: <number>
Verdict: PASS | REVISE | INSUFFICIENT EVIDENCE

### Criterion (1)
Met: yes | no
> E: gates/gate-23_arms_makers_trade.md L123: "exact text copied from that line, at least 20 characters"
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
