# Author brief: Gate 17, version 1 (shotguns, machine guns and sniper rifles)

You are writing one gate of a design program for a fictional open-world crime video game (Fortuna Bay). This gate is a **catalogue**: item rows for in-game equipment, each a game object with a stat card (price, grade, handling keys, durability, carry, era, where the player gets it). It is game-design work: schema, coverage, balance at each price band, progression and economy. Patterns are described by kind and era, never by a real maker or real model name.

Repository: `/home/claude/claude-taskboard`, branch `era2-program`. Program folder P = `projects/fortuna-bay/era2-sandbox/`. Old files cite `/mnt/project-files/...` paths: read them through `P/PATHS_IN_THIS_REPO.md`.

## What to write

`P/gates/gate-17_shotguns_mgs_snipers.md`, version 1. The roadmap entry (P/01_roadmap.md "### 17."):
- **Needs.** Gates 6, 10, 12.
- **Deliverable.** Pump, break, semi and drum shotguns; light, medium and heavy machine guns (the cookie-table gun is Troop 66's and is not offered, this program's rule; 19.4 row 77); bolt and anti-materiel rifles; elephant guns (Section 6).
- **Acceptance.** K1 to K4.

## The model to follow

- **Also read Gates 15 and 16** (`P/gates/gate-15_handguns.md`, passed; `P/gates/gate-16_smgs_carbines_rifles.md`, being revised to version 2 in parallel) and their critic reports in `P/reviews/gate-15/` and `P/reviews/gate-16/`: the safari slot is shared, so merge Gate 14's, 15's and 16's graded rows into your checks (no shared price, durability order across the slot, no repeated lean at a grade), use the fire-mode key `modes` with values like Semi/Auto (Gate 15 ED-322), and make every cross-family table claim true by numbers (Gate 16 a1 R-1: each family must win at least one fixed fact with its number at every grade it shares). Gate 16 ED-338 sends anti-materiel rifles, sniper rifles and the elephant double rifle here; Gate 15 F names the elephant gun row 0095 as not the key gun.
- **Template: Gate 14** (`P/gates/gate-14_bows_thrown_blackpowder.md`), which passed its critic at attempt 1. Follow its structure: owns / does not own, sub-family table (handling model, skill rewarded, economy, era for each family: the Phase 2 rule in the roadmap's Phase 2 preamble), a field map that resolves every Gate 10 field for every row (defaults per class, then per row), the row table, the price-band choice check, sources carried, decisions, questions, and an author's self-check against K1 to K4, the numbered acceptance and C0 (a) to (l).
- Read its critic report `P/reviews/gate-14/findings_a1.md` and avoid its minors (M-1 to M-18).
- Read `P/reviews/gate-13/findings_a1.md` R-1 and `findings_a2.md` R-1 (the same-price rule): under ED-316, Gate 6 G's rules ("rows of one grade, slot and price differ only in spread"; "better durability only at a higher price") run inside one family of a slot, and where two families share a slot, write a table showing each wins one fixed fact and gives up another. Run a small script over your own rows to check every price band, tier, spread, duplicate lean and dearer-row step before you finish; every family named in your family table must have rows, and every row's family must be in the table.
- Schema: `P/gates/gate-10_item_database.md` (A1 serial blocks, A2 family codes, B1 to B4 fields, E1 to E4). Stat model: `P/gates/gate-06_stats_kit_rating.md` (C.6 tiers and tricks, D competition slots, E wear and repair, G ranges and the no-strictly-better rule). Prices: `P/gates/gate-04_economy_model.md` (F080 and the F rows). Carry: `P/gates/gate-07_player_in_era2.md` D. Eras: `P/gates/gate-08_era_line.md`. Register: `P/gates/gate-12_foundations_integration.md` C (XG rows naming Gate 17) and G (GP rows).
- Ideas: search `P/working/sandbox_idea_ledger.md` for adopted ideas whose landing names Gate 17 and carry each with every critic Fix line; name declined ones that touch this gate as considered. Check `P/gates/gate-01_sandbox_baseline.md` E and `P/gates/gate-02_pillars_and_template.md` (addendum, around L300 to L420) for map ideas (MI-nnn) that land in Gate 17; carry them with the Fix lines in `projects/fortuna-bay/sources/map/map_idea_ledger.md`.
- GDD named items: grep `projects/fortuna-bay/sources/gdd/appendix_c_rough_concepts_v2_12.md` and the GDD PDF in `projects/fortuna-bay/sources/gdd/` (pdftotext -layout to a file you then grep) for items this gate owns. Names: `P/gates/gate-03_originality_bible.md` (A2, A5, XS rows).

## IDs you may use

Decisions ED-345 to ED-354; questions XQ-79 to XQ-81. Do not touch any other ID range. Questions for the owner are logged working assumptions (the owner's rule: "no blockers, you guys decide, ill veto later").

## Rules

- Edit only your gate file. Do not edit any other file, do not commit, do not push. The lead author logs and commits.
- Keep the document game-systems focused: stat cards, handling as controls and timings, prices, progression doors. No real-world construction, modification or acquisition detail of any kind.
- Program hard limits (P/00_program.md R-8): no harm to minors, Troop 66 scouts are never hurt and their arms are never offered to the player.
- When done, reply with: the file path, the row count, the decisions and questions you used, anything you could not resolve, and a list of every other file the logging step must update (decisions log rows, questions, Gate 12 C marks).
