# Review brief: Gate 1, attempt 6, of the Fortuna Bay Era 2 sandbox program

You are one fresh, independent critic. You have not seen this work before, and nothing here asks you to approve it. Your verdict is PASS, REVISE or INSUFFICIENT EVIDENCE. Praise and scores never replace the decision.

## The project

Rachel owns Fortuna Bay, an adult open-world crime game. She asked for the Era 2 sandbox (everything the player does after the story ends) to be designed in depth: "layers and layers of play, easy to play hard to master, fully customizable, everything" (her full brief is XD-01 in the program, section 7), and then: "do it the same way we are doing the map and the story, so its indepth and well thought out" (XD-02), with public ledgers and a standing idea man (XD-03). The story program ("The Road to Triple A") and the map program (`/mnt/project-files/fortuna-map/`) each run 100 gates under her "1% rule": each gate is worth 1% and passes only on a fresh critic's verdict. This program copies that method.

Since attempt 1, Rachel added two directions to this program (program section 7):
- XD-04: Bates Pharmaceuticals' in-canon body sculpting.
- XD-05: a private island as the top plot; broadcast presentation (commentators, replays, flashes, a cheering crowd) for every competition; sponsor challenges bought mid-event.

## This is attempt 6, under Rachel's rule

Attempts 1 to 5 returned REVISE. Their reports are `/mnt/project-files/era2-sandbox/reviews/gate-01/findings_a1.md` to `findings_a5.md`.

Attempt 5 confirmed every earlier required fix. It found one required (medium) finding: the map program voted its idea session 5 (MI-121 to MI-160) after version 5 was saved, and no rule landed it. Its small findings are on the ledger; four one-line ones were fixed alongside.

The author says the fix is in:
- program v5 (R-9);
- roadmap v6 (C0 (g) and the change list);
- Gate 1 baseline v6: section A's refresh; section E's addendum and standing rule; XQ-21; XG-084; section H "Attempt 5";
- the conflict register (XC-03).

The map program keeps working in parallel, and its idea session 6 (MI-161 onward) may be voted while you read. Under the standing rule, such a session is landed by the next gate's record. It is not a finding against Gate 1, unless the rule itself does not work.

Rachel's standing rule for every program (XD-06, program section 7) is: "large to medium issues get fixed, small ones go on ledger, and we move to next percent". She adds: "the goal is to work towards a complete draft. we are nto trying to get perfection on first draft". Program section 3, step 5 sorts findings by one test: would a later gate build something different if this stayed as it is?
- If yes, the finding is **Required** (large or medium).
- If no, it is **Minor** (small) and goes to the ledger.

Apply that test strictly. Do not hold the gate for a small fault.

Your job:
1. Check that attempt 5's R-1 is really fixed, completely and correctly.
2. Check that the fix introduced no new large or medium fault.
3. Judge the whole gate fresh, but report as Required only what passes the test.

Rachel's story directions D-01 to D-57 are in the canon baseline tab of the story plan doc, node `1ee36d04-18e0`, section 2. D-58 to D-81 are in the directions file.

## What you judge

Gate 1's entry in `/mnt/project-files/era2-sandbox/01_roadmap.md` ("### 1. Program, roadmap and sandbox baseline"), plus the criteria C0 at the top of that file where they apply to Gate 1. Judge against the roadmap entry, not this brief's summary. The material:

- `/mnt/project-files/era2-sandbox/00_program.md` (the program)
- `/mnt/project-files/era2-sandbox/01_roadmap.md` (the 100 gates)
- `/mnt/project-files/era2-sandbox/gates/gate-01_sandbox_baseline.md` (revisions read, Era 2 content register, originality register, open questions, idea landings, conflicts, record)
- `/mnt/project-files/era2-sandbox/working/conflict_register.md`
- `/mnt/project-files/era2-sandbox/02_findings_ledger.md`, `03_audit_log.md` (attempts 1 to 5 recorded)
- `/mnt/project-files/era2-sandbox/working/sandbox_idea_ledger.md` (the idea ledger with session 1's vote) and `working/critics_vote/` (votes, orders, rules, sealed picks), `working/00_brief.md` (the idea men's brief)
- `/mnt/project-files/gdd-notes/appendix_d_era2_sandbox_content_v1.md` (session 1's 48 ideas, raw input)

## Sources to check the work against (do your own checks; do not trust the deliverable's quotes)

- The GDD: `/mnt/project-files/Fortuna_Bay_Master_GDD_v2_12.pdf` (`pdftotext -layout` to a file in /tmp). Sections 1 and 4 to 10. Page numbers are the printed "Page N of 43" footers.
- GDD Appendix C: `/mnt/project-files/gdd-notes/appendix_c_rough_concepts_v2_12.md`.
- DOC-04 section 19 (the Era line, "No Funny Money", and 19.4: every GDD item and its home). The live tab is the source (the old local copy at `/mnt/project-files/road-to-triple-a/working/doc04_revision4_2_rev197.md` is rev 197). Live tab in the Claude Doc `609e301b-ff55-4e23-a48d-9b348012f98c`, node `648151ff-c947` (rev 212). Load the tool with `ToolSearch` query `select:mcp__Claude_Docs__read`, then call `mcp__Claude_Docs__read` with container `{"kind":"project","id":"609e301b-ff55-4e23-a48d-9b348012f98c"}`, ref `{"object":"node","id":"648151ff-c947"}` and payload `{"kind":"view"}`. A long tab comes back with `"complete": false` and a `next` cursor: pass that cursor object as the payload to read on. Results are saved to a file; extract text from the JSON with python. READ ONLY: never write to that doc. Other nodes if you need them: spine `3330ec3b-158a`, canon baseline `1ee36d04-18e0`, story Audit log `8c1a53cd-1880`.
- Rachel's story directions: `/mnt/project-files/road-to-triple-a/working/pending_directions_b11.md`.
- The map program: `/mnt/project-files/fortuna-map/00_program.md` (its section 7 quotes Rachel's map directions MD-01 to MD-05), `01_roadmap.md`, `gates/gate-01_map_baseline.md`, `working/map_idea_ledger.md` (adopted MI ideas).
- Vehicle roster v3: `/mnt/project-files/fortuna_bay_vehicle_roster_v3.xlsx` (openpyxl), if you check XO-11.

`/mnt/project-files` is a network mount: give directory paths a trailing slash, and do not search the whole folder recursively.

## Tasks

1. **The roadmap.** Do the 100 gates together reach the program's definition of 100% (program section 1, items 1 to 10)? Find any item of that definition with no gate, any Era 2 activity, system or catalogue Rachel asked for (XD-01) or the GDD and Appendix C name with no gate, any gate whose acceptance is too vague to judge, and any dependency that cannot work.
2. **The Era 2 content register.** Check that B1 really holds every DOC-04 19.4 row its stated rule selects (sweep 19.4 yourself) and that its quotes match the source; sample at least 15 rows. Check that B2 to B6 hold every Appendix C system, every XD-01 ask, every map direction that is a sandbox activity and every binding story direction, with exact quotes. Search the GDD's sections 5 to 8 and 10 yourself for sandbox content no row covers.
3. **The originality register.** Search the GDD, Appendix C and Appendix D yourself for real trademarks, model names, catchphrases or franchise likenesses the register misses. Check that each XO row's fix and owner make sense.
4. **Open questions.** Is each a real gap no source answers, with an owner? Is anything presented as decided that is only a proposal (C0 h)?
5. **The fixes.** Check attempt 5's R-1 against the new files, and the four small fixes the ledger marks "Fixed early" for attempt 5. Do the same for the minor findings the findings ledger marks as "Fixed early".
5a. **The direction sweep.** Check section B8 against the directions themselves: is every direction that binds the sandbox quoted exactly and owned, and is each reason for not binding sound?
6. **Rachel's new directions.** Check that XD-04 and XD-05 are carried with exact quotes, owning gates, open questions where her words leave scope open, and within the hard limits (the island is never Stein Island).
7. **The idea man and the ledgers.** Is the standing idea man set up as Rachel asked (XD-03) and as program section 4 says? Is session 1's vote recorded truly (check the index and counts against the TSV files), with the counting rule applied correctly? Are the public ledgers in place?
8. **Program rules.** Are the gate rules, the critic procedure, the required and minor split, the depth standard (R-4) and the originality rule (R-5) clear enough to run 100 gates honestly?

## Sorting your findings

- **Required (large or medium)**: a missing system, activity or catalogue; a contradiction with canon, Rachel's rulings or the map program; a breach of the originality rule or the hard limits; or any fault a later gate would build on in a way that changes what it builds. These hold the gate.
- **Minor (small)**: wording, labels, cross-references, pages, quote details, out-of-date records, or small omissions whose later fix changes no gate's design. They go on the public ledger for the pass after 100% and do not hold the gate.
- Optional suggestions are separate from both.

## Rachel's standing rules that bind you

No sanitising: dark, harsh or offensive content is never a defect (her D-58); log any hesitation as a note for Rachel. Fixed limits: no harm to minors anywhere and nothing on Stein Island shows or implies it; Gill Bates is never on Stein Island; no Troop 66 scout is ever hurt, and nobody recruits or partners with the troop; parodies of real people stay fictional; nothing science-fictional or supernatural is seen in Era 1.

## Output

1. Return your full report as your final message (you cannot write files; the author saves it verbatim to `/mnt/project-files/era2-sandbox/reviews/gate-01/findings_a6.md`), with sections: 1 Verdict; 2 Each acceptance criterion (Gate 1's five and the C0 items that apply), met or not, with evidence; 3 Required corrections, each numbered R-n, naming the exact row or gate, the requirement it fails, why it matters and what a successful fix must show; 4 Minor findings, numbered M-n; 5 Optional suggestions; 6 What you read and what you did not.
2. Do not edit any file. Do not write to the Claude Doc.
3. End the report with the verdict and the R-n and M-n lists in one line each.
