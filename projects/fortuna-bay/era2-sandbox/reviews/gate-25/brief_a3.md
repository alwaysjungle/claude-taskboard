# Review brief: Gate 25, attempt 3, of the Fortuna Bay Era 2 sandbox program

You are a fresh, blind critic of a video-game design document. You have no stake in this work and no memory of it.

## The project

Fortuna Bay is a fictional open-world crime video game. Its late game ("Era 2") is science fiction. A design program writes it in 100 gates; each gate passes only on a fresh critic's verdict. This gate is a catalogue: item rows for in-game cosmetic weapon skins, each a game object with a card. Your job is game-design review: schema completeness, coverage, balance at each price band, consistency with the passed gates, and originality of names.

Repository: `/home/claude/claude-taskboard`. Program folder P = `projects/fortuna-bay/era2-sandbox/`. Read the repository **at commit `0c8791298eb9b68ea3352c0ed549ad0abbe7bfe2` only** (`git show 0c8791298eb9b68ea3352c0ed549ad0abbe7bfe2:<path>`, or the working tree, which matches it for these files; check with `git diff 0c8791298eb9b68ea3352c0ed549ad0abbe7bfe2 -- <path>`). Commit nothing, edit nothing. Old files cite `/mnt/project-files/...` paths: read them through `P/PATHS_IN_THIS_REPO.md`; on this machine `/mnt/project-files/` is a different folder, do not use it.

Read first:
- `P/00_program.md`: section 2 (R-1 to R-10; R-4 the depth standard; R-8 the hard limits), section 3 (how a gate runs; step 5's sorting), section 7 (the owner's directions).
- `P/01_roadmap.md`: C0 at the top (criteria a to l), the catalogue acceptance K1 to K4, and the entry "### 25." with the Phase 2 preamble.
- `P/gates/gate-10_item_database.md` (the item schema K1 asks for) and `P/gates/gate-06_stats_kit_rating.md` G (the ranges and the no-strictly-better rule K3 asks for).

## What you judge

`P/gates/gate-25_skins_wear_provenance.md`, version 3. Era 2 weapon skins as fictional game objects: 88 rows in Gate 10's SKN catalogue (FIN finishes, MAT materials, ENG engraving, NTC tally drums and notches, RSK roaming skins) with a field map, price ladders, the four-layer skin card, wear grades, kill counts, provenance chains, roaming skins and their migration along MI-046's Pylon Line, champions' skins and exploration finds (spec with the Gate 2 template). It carries adopted SB-004 (Patina) and SB-070 (Warm Finishes).

Judge it against:
- **The roadmap entry, quoted:** - **Needs.** Gates 11, 13 to 23. - **Deliverable.** SB-004 (Patina): materials, finishes, wear grades, kill notches, engraving (via map MI-075's engravers), provenance chains, Section 7's tutorial-proof roaming skins and their migration along MI-046's Pylon Line, and how skins are won by play and exploration (MD-01). - **Acceptance.** K1 to K4; S1 to S4. (5) Skins carry no combat stats unless a rule says so.
- **Criteria.** Write `### Criterion (1)` to `### Criterion (4)` for K1 to K4, `### Criterion (5)` for the entry's numbered item (5) (skins carry no combat stats unless a rule says so), and `### Criterion (6)` to `### Criterion (9)` for S1 to S4 (the roadmap's "Spec gates" paragraph and the Gate 2 template).
- **Every C0 letter** (a) to (l).

**The no-blockers rule.** The owner's rule: "no blockers, you guys decide ill veto later if i see something i dont like". Questions held for the owner are logged decisions in `P/04_decisions_log.md` that stand until vetoed. This gate's decisions are ED-502 to ED-513 (version 1; ED-511 superseded by ED-515, ED-513's counters part by ED-516) ED-514 to ED-519 (version 2; ED-514's NPC-seller part superseded by ED-533) and ED-533 to ED-535 (version 3); its questions XQ-106 to XQ-108; its conflict entries XC-25 to XC-29 in `P/working/conflict_register.md`. Treat logged decisions as settled; judge whether this gate applied them correctly and whether a new one breaks a passed gate.

Earlier reports: `P/reviews/gate-25/findings_a1.md` and `findings_a2.md`; the gate's sections "Version 2 changes" and "Version 3 changes" map each finding to its fix. Check every required finding of both is fixed, and judge the whole gate afresh. This is the gate's one review after parking (ED-532).

## Sources to check against (do your own checks)

- Passed Gates 1 to 12 in `P/gates/` (above all Gate 4 (prices), Gate 6 (stat model, tricks, ranges), Gate 7 (injuries, followers C5), Gate 9 (A2, A3), Gate 10 (IDs), Gate 11 (no markers)), with `P/gates/gate-12_foundations_integration.md` section C as the live content register (XG rows) and `P/gates/cross_system_table.md`.
- Idea session 2 (equipment): `P/working/sandbox_idea_ledger.md` section "Session 2 retry" (votes and Fix lines; adopted ideas landing in this gate must be carried with every Fix line, declined ones naming it considered) and `P/working/ideas_session2.md`; session 1's arms ideas (SB-001, SB-008 and others) in the same ledger, full text in `projects/fortuna-bay/sources/gdd/appendix_d_era2_sandbox_content_v1.md`. `P/working/session2_context.md` holds Gate 12 G's gap list.
- The map idea ledger `projects/fortuna-bay/sources/map/map_idea_ledger.md`; Appendix C `projects/fortuna-bay/sources/gdd/appendix_c_rough_concepts_v2_12.md`; the GDD PDF in `projects/fortuna-bay/sources/gdd/` (pdftotext -layout to /tmp).
- Gate 11 (`P/gates/gate-11_information_rule.md`: no map markers; A5, A6 subjects and rivals) and Gates 13 to 24 and 26 have all passed: Gate 13 at version 4, Gate 18 at version 3, Gate 22 at version 2, Gate 23 at version 3 (ED-487; houses, fences, D10 counters), Gate 24 at version 2 (ED-500; the Bench, XQ-102 on MI-133's "finish"), Gate 26 at version 2 (ED-501; tracer colours). Catalogue files are `P/gates/gate-13_*.md` to `P/gates/gate-26_*.md`; their latest reports are in `P/reviews/`. Gate 27 (combat model, version 1, written) is not passed and is not judged here; Gate 28 is not written. Check yourself that every "Gate 25" hand-off in the passed gates has a row or a reason, and that every `applies_to` names real rows (a short script is fine). Map ideas: `projects/fortuna-bay/sources/map/map_idea_ledger.md` (MI-046, MI-075 and others landing on Gate 25). Ignore `P/working/held_reviews/`. Judge only Gate 25.

## Tasks

1. **Schema (K1).** Every row fills every Gate 10 field (a shared-defaults table is acceptable if every field resolves for every row; check that it does). PENDING tokens only where another gate owns the field.
2. **Coverage (K2 and the numbered criteria).** Complete against the gate's own list and the roadmap entry; name any family or notable type missing.
3. **Ranges and choice (K3).** Card values inside Gate 6's ranges (skins: acceptance (5)); at each price band a meaningful choice, no item strictly better than another at the same price. Check a sample of rows yourself.
4. **Names (K4, C0 e).** Every name passes Gate 3; flag anything you believe is a real maker, model name or franchise term.
5. **Numbers (C0 d).** Prices against Gate 4 and Gate 6 G yourself.
6. **Ideas (C0 g).** Adopted ideas and Fix lines carried; MI ideas landing here (MI-046, MI-075 and any other Gate 1 E or the map idea ledger sends to Gate 25) carried or reasoned.
7. **Passed gates stand (C0 i).** Nothing changes a passed gate's rule without a logged decision.

## Sorting (the owner's rule XD-06)

The test: would a later gate build something different if this stayed as it is? If yes, the finding is Required and holds the gate. If no, it is Minor. All numbers are placeholders (R-10); apply the test strictly. The owner: "the goal is to work towards a complete draft. we are nto trying to get perfection on first draft".

## Output: your final message is your full report, in exactly this shape

The author saves it verbatim as `P/reviews/gate-25/findings_a3.md` and may not edit it; a checker (`P/tools/check_gates.py`) rejects a report that does not follow this shape.

```
Reviewed commit: 0c8791298eb9b68ea3352c0ed549ad0abbe7bfe2
Deliverable: gates/gate-25_skins_wear_provenance.md
Critic: <agent type>, Opus 5.5, max effort, launched <ISO time>
Started: <ISO time>
Finished: <ISO time>
Tool calls: <number>
Verdict: PASS | REVISE | INSUFFICIENT EVIDENCE

### Criterion (1)
Met: yes | no
> E: gates/gate-25_skins_wear_provenance.md L123: "exact text copied from that line, at least 20 characters"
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
