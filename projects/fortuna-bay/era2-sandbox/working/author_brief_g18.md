# Author brief: Gate 18, version 1 (launchers, explosives, flame and heavy weapons)

You are writing one gate of a design program for a fictional open-world crime video game (Fortuna Bay). This gate is a **catalogue**: item rows for in-game equipment, each a game object with a stat card (price, grade, handling keys, durability, carry, era, where the player gets it). It is game-design work: schema, coverage, balance at each price band, progression and economy. Patterns are described by kind and era, never by a real maker or real model name.

Repository: `/home/claude/claude-taskboard`, branch `era2-program`. Program folder P = `projects/fortuna-bay/era2-sandbox/`. Old files cite `/mnt/project-files/...` paths: read them through `P/PATHS_IN_THIS_REPO.md`.

## What to write

`P/gates/gate-18_launchers_explosives_heavy.md`, version 1. The roadmap entry (P/01_roadmap.md "### 18."):
- **Needs.** Gates 6, 10, 12.
- **Deliverable.** Rocket and grenade launchers, recoilless rifles, mortars, flamethrowers, mines, grenades, demolition charges (including the GDD's pink-soap putty), harpoon guns (Section 6), mounted and vehicle weapons (Death Race, Cradle Carnage, the Tomorrow-Man's hardpoints are Gate 66 and 68's, cross-referenced).
- **Acceptance.** K1 to K4. (5) Ordnance prices match Section 8's "every missile rack costs physical safe cash" and Gate 4.

Write `### Criterion (5)` evidence in your self-check. Every item is a game object: a stat card with blast radius in metres, damage class, arming/fuse time in seconds, carry, price and doors. Describe nothing about how anything is made or works in the real world.

## The model to follow

- **Also read Gates 15, 16 and 17** (`P/gates/gate-15_handguns.md` and `gate-16_smgs_carbines_rifles.md`, passed; `gate-17_shotguns_mgs_snipers.md`, being revised in parallel) and their critic reports in `P/reviews/`. Gate 17 ED-353 sends every vehicle, boat, turret and rig mount (and boat use of its tripod and crank guns) here or to Gate 66: name those Gate 17 IDs. Gate 17's heavy price bands H1 to H3 (ED-346) and its key ladder (ED-347) exist: do not share a price with any priced row of Gates 13 to 17, and if any row enters a graded competition slot, merge that slot's graded rows into your checks (no shared price, durability order, no repeated lean at a grade, each family wins one fixed fact with its number at every shared grade: ED-316, ED-336). Use the fire-mode key `modes` as Gate 16 ED-341 does. Gate 17 a1's minors to avoid here: a placeholder mark under R-10 at the top of the file; carry and `delivery` values that Gate 7 D1 actually lists (state the on-foot cost of anything heavy); a filing reason that follows Gate 10 A2's order; no price band floor equal to another band's ceiling; wording claims ("fastest", "every") true by the numbers.
- **Template: Gate 14** (`P/gates/gate-14_bows_thrown_blackpowder.md`), which passed its critic at attempt 1. Follow its structure: owns / does not own, sub-family table (handling model, skill rewarded, economy, era for each family: the Phase 2 rule in the roadmap's Phase 2 preamble), a field map that resolves every Gate 10 field for every row (defaults per class, then per row), the row table, the price-band choice check, sources carried, decisions, questions, and an author's self-check against K1 to K4, the numbered acceptance and C0 (a) to (l).
- Read its critic report `P/reviews/gate-14/findings_a1.md` and avoid its minors (M-1 to M-18).
- Read `P/reviews/gate-13/findings_a1.md` R-1 and `findings_a2.md` R-1 (the same-price rule): under ED-316, Gate 6 G's rules ("rows of one grade, slot and price differ only in spread"; "better durability only at a higher price") run inside one family of a slot, and where two families share a slot, write a table showing each wins one fixed fact and gives up another. Run a small script over your own rows to check every price band, tier, spread, duplicate lean and dearer-row step before you finish; every family named in your family table must have rows, and every row's family must be in the table.
- Schema: `P/gates/gate-10_item_database.md` (A1 serial blocks, A2 family codes, B1 to B4 fields, E1 to E4). Stat model: `P/gates/gate-06_stats_kit_rating.md` (C.6 tiers and tricks, D competition slots, E wear and repair, G ranges and the no-strictly-better rule). Prices: `P/gates/gate-04_economy_model.md` (F080 and the F rows). Carry: `P/gates/gate-07_player_in_era2.md` D. Eras: `P/gates/gate-08_era_line.md`. Register: `P/gates/gate-12_foundations_integration.md` C (XG rows naming Gate 17) and G (GP rows).
- Ideas: search `P/working/sandbox_idea_ledger.md` for adopted ideas whose landing names Gate 18 and carry each with every critic Fix line; name declined ones that touch this gate as considered. Check `P/gates/gate-01_sandbox_baseline.md` E and `P/gates/gate-02_pillars_and_template.md` (addendum, around L300 to L420) for map ideas (MI-nnn) that land in Gate 18; carry them with the Fix lines in `projects/fortuna-bay/sources/map/map_idea_ledger.md`.
- GDD named items: grep `projects/fortuna-bay/sources/gdd/appendix_c_rough_concepts_v2_12.md` and the GDD PDF in `projects/fortuna-bay/sources/gdd/` (pdftotext -layout to a file you then grep) for items this gate owns. Names: `P/gates/gate-03_originality_bible.md` (A2, A5, XS rows).

## IDs you may use

Decisions ED-357 to ED-366; questions XQ-82 to XQ-84. Do not touch any other ID range. Questions for the owner are logged working assumptions (the owner's rule: "no blockers, you guys decide, ill veto later").

## Rules

- Edit only your gate file. Do not edit any other file, do not commit, do not push. The lead author logs and commits.
- Keep the document game-systems focused: stat cards, handling as controls and timings, prices, progression doors. No real-world construction, modification or acquisition detail of any kind.
- Program hard limits (P/00_program.md R-8): no harm to minors, Troop 66 scouts are never hurt and their arms are never offered to the player.
- When done, reply with: the file path, the row count, the decisions and questions you used, anything you could not resolve, and a list of every other file the logging step must update (decisions log rows, questions, Gate 12 C marks).
