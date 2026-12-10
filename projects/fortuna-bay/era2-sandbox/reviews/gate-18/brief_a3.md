# Review brief: Gate 18, attempt 3, of the Fortuna Bay Era 2 sandbox program

You are a fresh, blind critic of a video-game design document. You have no stake in this work and no memory of it.

## The project

Fortuna Bay is a fictional open-world crime video game. Its late game ("Era 2") is science fiction. A design program writes it in 100 gates; each gate passes only on a fresh critic's verdict. This gate is a catalogue: item rows for in-game equipment, each a game object with a stat card. Your job is game-design review: schema completeness, coverage, balance at each price band, consistency with the passed gates, and originality of names.

Repository: `/home/claude/claude-taskboard`. Program folder P = `projects/fortuna-bay/era2-sandbox/`. Read the repository **at commit `0a7f19672c2b4a047feac43d0d2f50160882163f` only** (`git show 0a7f19672c2b4a047feac43d0d2f50160882163f:<path>`, or the working tree, which matches it for these files; check with `git diff 0a7f19672c2b4a047feac43d0d2f50160882163f -- <path>`). Commit nothing, edit nothing. Old files cite `/mnt/project-files/...` paths: read them through `P/PATHS_IN_THIS_REPO.md`; on this machine `/mnt/project-files/` is a different folder, do not use it.

Read first:
- `P/00_program.md`: section 2 (R-1 to R-10; R-4 the depth standard; R-8 the hard limits), section 3 (how a gate runs; step 5's sorting), section 7 (the owner's directions).
- `P/01_roadmap.md`: C0 at the top (criteria a to l), the catalogue acceptance K1 to K4, and the entry "### 18." with the Phase 2 preamble.
- `P/gates/gate-10_item_database.md` (the item schema K1 asks for) and `P/gates/gate-06_stats_kit_rating.md` G (the ranges and the no-strictly-better rule K3 asks for).

## What you judge

`P/gates/gate-18_launchers_explosives_heavy.md`, version 3. Launcher, explosive, flame and heavy-weapon equipment as game objects: 67 item rows (WPN.EXP), a shared field map, a per-family handling table, mounts for vehicles and rigs, keys for bosses, and price-band checks.

Judge it against:
- **The roadmap entry, quoted:** - **Needs.** Gates 6, 10, 12. - **Deliverable.** Rocket and grenade launchers, recoilless rifles, mortars, flamethrowers, mines, grenades, demolition charges (including the GDD's pink-soap putty), harpoon guns (Section 6), mounted and vehicle weapons (Death Race, Cradle Carnage, the Tomorrow-Man's hardpoints are Gate 66 and 68's, cross-referenced). - **Acceptance.** K1 to K4. (5) Ordnance prices match Section 8's "every missile rack costs physical safe cash" and Gate 4.
- **Criteria.** Write `### Criterion (1)` to `### Criterion (5)` for K1 to K4 and acceptance (5).
- **Every C0 letter** (a) to (l).

**The no-blockers rule.** The owner's rule: "no blockers, you guys decide ill veto later if i see something i dont like". Questions held for the owner are logged decisions in `P/04_decisions_log.md` that stand until vetoed. This gate's decisions are ED-357 to ED-366 and, for version 2, ED-374 to ED-380, and for version 3, ED-392; its questions XQ-82 to XQ-84. Treat logged decisions as settled; judge whether this gate applied them correctly and whether a new one breaks a passed gate.

## This is the third review

Attempt 1 (`P/reviews/gate-18/findings_a1.md`) was REVISE (R-1 keys per boss tier; R-2 Lodge-only nitrogen charges); version 2 fixed both. Attempt 2 (`P/reviews/gate-18/findings_a2.md`) was REVISE with one Required finding (R-1, the punt gun allowed on every boat class against passed Gate 17 0061) and minors. The gate was then parked (ED-392). Version 3 has a section "Version 3 changes" mapping a2's findings to their fixes; version 2 is archived as `P/working/gate-18_launchers_explosives_heavy_v2_archive.md` (diff it). First check a2's R-1 against its own "A fix must show" list, point by point, and confirm a1's R-1 and R-2 still hold; then review the whole document fresh. Many other files changed since version 3 (Gates 19 to 23 were written); judge only Gate 18, and note any clash with them. Ignore `P/working/held_reviews/`.

## Sources to check against (do your own checks)

- Passed Gates 1 to 12 in `P/gates/` (above all Gate 4 (prices), Gate 6 (stat model, tricks, ranges), Gate 7 (injuries, followers C5), Gate 9 (A2, A3), Gate 10 (IDs), Gate 11 (no markers)), with `P/gates/gate-12_foundations_integration.md` section C as the live content register (XG rows) and `P/gates/cross_system_table.md`.
- Idea session 2 (equipment): `P/working/sandbox_idea_ledger.md` section "Session 2 retry" (votes and Fix lines; adopted ideas landing in this gate must be carried with every Fix line, declined ones naming it considered) and `P/working/ideas_session2.md`; session 1's arms ideas (SB-001, SB-008 and others) in the same ledger, full text in `projects/fortuna-bay/sources/gdd/appendix_d_era2_sandbox_content_v1.md`. `P/working/session2_context.md` holds Gate 12 G's gap list.
- The map idea ledger `projects/fortuna-bay/sources/map/map_idea_ledger.md`; Appendix C `projects/fortuna-bay/sources/gdd/appendix_c_rough_concepts_v2_12.md`; the GDD PDF in `projects/fortuna-bay/sources/gdd/` (pdftotext -layout to /tmp).
- Gate 14 (`P/gates/gate-14_bows_thrown_blackpowder.md`) and Gate 15 (`P/gates/gate-15_handguns.md`) have passed; Gate 13 (`P/gates/gate-13_melee.md`, parked at version 4) holds ED-316, the same-price reading for families sharing a slot. Gate 16 (`P/gates/gate-16_smgs_carbines_rifles.md`) has passed. Gate 17 (`P/gates/gate-17_shotguns_mgs_snipers.md`, passed at version 2; its reports `P/reviews/gate-17/findings_a1.md` and `findings_a2.md`; its ED-367 keys per boss kind) owns the guns Gate 18's mounts take (its ED-353) and the heavy price ladder (ED-346); note any clash, but judge only Gate 18.

## Tasks

1. **Schema (K1).** Every row fills every Gate 10 field (a shared-defaults table is acceptable if every field resolves for every row; check that it does). PENDING tokens only where another gate owns the field.
2. **Coverage (K2 and the numbered criteria).** Complete against the gate's own list and the roadmap entry; name any family or notable type missing.
3. **Ranges and choice (K3).** Stat values inside Gate 6's ranges; at each price band a meaningful choice, no item strictly better than another at the same price. Check a sample of rows yourself.
4. **Names (K4, C0 e).** Every name passes Gate 3; flag anything you believe is a real maker, model name or franchise term.
5. **Numbers (C0 d).** Prices against Gate 4 and Gate 6 G yourself.
6. **Ideas (C0 g).** Adopted ideas and Fix lines carried; MI ideas landing here carried or reasoned.
7. **Passed gates stand (C0 i).** Nothing changes a passed gate's rule without a logged decision.

## Sorting (the owner's rule XD-06)

The test: would a later gate build something different if this stayed as it is? If yes, the finding is Required and holds the gate. If no, it is Minor. All numbers are placeholders (R-10); apply the test strictly. The owner: "the goal is to work towards a complete draft. we are nto trying to get perfection on first draft".

## Output: your final message is your full report, in exactly this shape

The author saves it verbatim as `P/reviews/gate-18/findings_a3.md` and may not edit it; a checker (`P/tools/check_gates.py`) rejects a report that does not follow this shape.

```
Reviewed commit: 0a7f19672c2b4a047feac43d0d2f50160882163f
Deliverable: gates/gate-18_launchers_explosives_heavy.md
Critic: <agent type>, Opus 5.5, max effort, launched <ISO time>
Started: <ISO time>
Finished: <ISO time>
Tool calls: <number>
Verdict: PASS | REVISE | INSUFFICIENT EVIDENCE

### Criterion (1)
Met: yes | no
> E: gates/gate-18_launchers_explosives_heavy.md L123: "exact text copied from that line, at least 20 characters"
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
