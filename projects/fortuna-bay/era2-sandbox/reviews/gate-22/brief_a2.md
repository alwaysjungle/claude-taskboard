# Review brief: Gate 22, attempt 2, of the Fortuna Bay Era 2 sandbox program

You are a fresh, blind critic of a video-game design document. You have no stake in this work and no memory of it.

## The project

Fortuna Bay is a fictional open-world crime video game. Its late game ("Era 2") is science fiction. A design program writes it in 100 gates; each gate passes only on a fresh critic's verdict. This gate is a catalogue: item rows for in-game equipment, each a game object with a stat card. Your job is game-design review: schema completeness, coverage, balance at each price band, consistency with the passed gates, and originality of names.

Repository: `/home/claude/claude-taskboard`. Program folder P = `projects/fortuna-bay/era2-sandbox/`. Read the repository **at commit `0a7f19672c2b4a047feac43d0d2f50160882163f` only** (`git show 0a7f19672c2b4a047feac43d0d2f50160882163f:<path>`, or the working tree, which matches it for these files; check with `git diff 0a7f19672c2b4a047feac43d0d2f50160882163f -- <path>`). Commit nothing, edit nothing. Old files cite `/mnt/project-files/...` paths: read them through `P/PATHS_IN_THIS_REPO.md`; on this machine `/mnt/project-files/` is a different folder, do not use it.

Read first:
- `P/00_program.md`: section 2 (R-1 to R-10; R-4 the depth standard; R-8 the hard limits), section 3 (how a gate runs; step 5's sorting), section 7 (the owner's directions).
- `P/01_roadmap.md`: C0 at the top (criteria a to l), the catalogue acceptance K1 to K4, and the entry "### 22." with the Phase 2 preamble.
- `P/gates/gate-10_item_database.md` (the item schema K1 asks for) and `P/gates/gate-06_stats_kit_rating.md` G (the ranges and the no-strictly-better rule K3 asks for).

## What you judge

`P/gates/gate-22_legendary.md`, version 2. Era 2 legendary and urban-legend weapons as fictional game objects: 14 once-per-world legend rows (WPN.LEG) with a shared field map, the Keeper's Due holding rule (SB-065), price and slot rules, a rumour chain for every legend in Gate 11's engine, relocation and the no-farming rule, and the rules for visits, raids, death and arrest.

Judge it against:
- **The roadmap entry, quoted:** - **Needs.** Gates 6, 10, 11, 12. - **Deliverable.** The once-per-world legends (declined SB-005 reconsidered with its fix), mythic and cursed weapons, their rumour chains, curses and relocation. - **Acceptance.** K1 to K4. (5) Each legend has a rumour chain in Gate 11's engine and a no-farming rule.
- **Criteria.** Write `### Criterion (1)` to `### Criterion (5)` for K1 to K4 and acceptance (5).
- **Every C0 letter** (a) to (l).

**The no-blockers rule.** The owner's rule: "no blockers, you guys decide ill veto later if i see something i dont like". Questions held for the owner are logged decisions in `P/04_decisions_log.md` that stand until vetoed. This gate's decisions are ED-415 to ED-424 and, for version 2, ED-438 to ED-444; its questions XQ-94 to XQ-96. Treat logged decisions as settled; judge whether this gate applied them correctly and whether a new one breaks a passed gate.

## This is the second review

Attempt 1 (`P/reviews/gate-22/findings_a1.md`) was REVISE with three Required findings (R-1, chain ends a guide-holder could reach without the chain; R-2, MI-162's main mass once per save against Rachel's "recurs" ruling; R-3, a PENDING token in a field Gate 22 owns) and 16 minor. Version 2 has a section "Version 2 changes" mapping each finding to its fix (ED-438 to ED-444). Version 1 is archived as `P/working/gate-22_legendary_v1_archive.md` (diff it). First check R-1 to R-3 against their own "A fix must show" lists, point by point, then review the whole document fresh: a fix may have broken something else. The decisions log, findings ledger and program files were also edited since; check those edits change no rule of a passed gate. Ignore `P/working/held_reviews/` (a held report on another gate).

## Sources to check against (do your own checks)

- Passed Gates 1 to 12 in `P/gates/` (above all Gate 4 (prices), Gate 6 (stat model, tricks, ranges), Gate 7 (injuries, followers C5), Gate 9 (A2, A3), Gate 10 (IDs), Gate 11 (no markers)), with `P/gates/gate-12_foundations_integration.md` section C as the live content register (XG rows) and `P/gates/cross_system_table.md`.
- Idea session 2 (equipment): `P/working/sandbox_idea_ledger.md` section "Session 2 retry" (votes and Fix lines; adopted ideas landing in this gate must be carried with every Fix line, declined ones naming it considered) and `P/working/ideas_session2.md`; session 1's arms ideas (SB-001, SB-008 and others) in the same ledger, full text in `projects/fortuna-bay/sources/gdd/appendix_d_era2_sandbox_content_v1.md`. `P/working/session2_context.md` holds Gate 12 G's gap list.
- The map idea ledger `projects/fortuna-bay/sources/map/map_idea_ledger.md`; Appendix C `projects/fortuna-bay/sources/gdd/appendix_c_rough_concepts_v2_12.md`; the GDD PDF in `projects/fortuna-bay/sources/gdd/` (pdftotext -layout to /tmp).
- Gate 14 (`P/gates/gate-14_bows_thrown_blackpowder.md`) and Gate 15 (`P/gates/gate-15_handguns.md`) have passed; Gate 13 (`P/gates/gate-13_melee.md`, parked at version 4) holds ED-316, the same-price reading for families sharing a slot. Gates 16 and 17 (`P/gates/gate-16_smgs_carbines_rifles.md`, `P/gates/gate-17_shotguns_mgs_snipers.md`) have passed; Gate 17's ED-367 sets keys per boss kind. Gate 18 (`P/gates/gate-18_launchers_explosives_heavy.md`, parked at version 3, ED-392) holds the damage-class list (ED-359) and its own keys (ED-374); its reports are in `P/reviews/gate-18/`. Gate 23 (`P/gates/gate-23_arms_makers_trade.md`) is written but not reviewed. Gates 19, 20 and 21 (`P/gates/gate-19_less_lethal_tools_improvised.md`, `P/gates/gate-20_experimental_prototype.md`, `P/gates/gate-21_faction_scifi.md`) have passed (ED-403, ED-414, ED-425). Gate 11 (`P/gates/gate-11_information_rule.md`) holds the rumour-chain engine this gate must use; check the chains against it yourself. Note any clash, but judge only Gate 22.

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

The author saves it verbatim as `P/reviews/gate-22/findings_a2.md` and may not edit it; a checker (`P/tools/check_gates.py`) rejects a report that does not follow this shape.

```
Reviewed commit: 0a7f19672c2b4a047feac43d0d2f50160882163f
Deliverable: gates/gate-22_legendary.md
Critic: <agent type>, Opus 5.5, max effort, launched <ISO time>
Started: <ISO time>
Finished: <ISO time>
Tool calls: <number>
Verdict: PASS | REVISE | INSUFFICIENT EVIDENCE

### Criterion (1)
Met: yes | no
> E: gates/gate-22_legendary.md L123: "exact text copied from that line, at least 20 characters"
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
