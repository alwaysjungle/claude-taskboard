# Author brief: Gate 28, version 1 (arms integration and balance sheet)

You are writing one gate of a design program for a fictional open-world crime video game (Fortuna Bay). This gate is the **integration check of the arms phase**: a balance sheet of the game's weapon items (fictional game objects, already written as catalogue rows in Gates 13 to 26) against price and tier, a coverage gap check, and fixes. It is game-balance and economy work on an item database, like a balance pass for any shooter or RPG: prices, bands, stats, acquisition routes, dominance checks.

Repository: `/home/claude/claude-taskboard`, branch `era2-program`. Program folder P = `projects/fortuna-bay/era2-sandbox/`. Old files cite `/mnt/project-files/...` paths: read them through `P/PATHS_IN_THIS_REPO.md`.

## What to write

`P/gates/gate-28_arms_integration.md`, version 1, plus one script `P/tools/arms_balance.py` (standard library only; run with `python3 -I`) that reads the catalogue rows of Gates 13 to 26 and writes `P/gates/gate-28_balance_sheet.csv`. The roadmap entry (P/01_roadmap.md):

### 28. Arms integration and balance sheet
- **Needs.** Gates 13 to 27.
- **Deliverable.** A balance sheet of every weapon against price and tier; a gap check against "every known weapon in existence even ones of urban legend and experimental"; fixes.
- **Acceptance.** (1) No family or notable type is missing (the critic samples ten itself). (2) No dominant item at any band. (3) Every weapon has a buy, find, win or steal route. (4) Idea session 2 is voted and carried. Every cross-system link of the phase is in the cross-system table, with both sides written or the owing gate named.

Write a record with `### Criterion (1)` to `### Criterion (4)` evidence for the four numbered items, plus C0 (a) to (l) (`P/01_roadmap.md` top). Model the layout on Gate 12 (`P/gates/gate-12_foundations_integration.md`, the Phase 1 integration gate), above all its section F: notes added to passed gates under one logged decision.

## The work

1. **Balance sheet (acceptance 2).** The script lists every WPN row of Gates 13 to 22 (and HNT rows if Gate 22 has them) with: id, gate, family, name, price, Gate 4 / ED-302 price band (S1 to S6 or as ED-302 writes it), Gate 6 tier or grade where the row has one, damage class and hit class, the key handling numbers, and route (see 3). For each band and family, it flags **strict dominance**: two rows in the same family and band where one is at least as good on every compared key and no dearer, and better on one. Print the count. Every flagged pair gets a fix (a logged decision that changes the passed row's number, written as a Gate 12 F-style note in this gate, never by editing the passed gate file) or a stated reason it is not a real dominance (a fixed fact the key list misses; Gate 6 ED-336's "each row wins one fixed fact and loses another"). Also check Gates 24 (parts), 25 (skins), 26 (loads) for dominance within their own bands, at least by sample. Use Gate 27's harm table (A2) for hits-to-drop where useful; Gate 27 is in revision, so cite it by section and do not rely on its armour rule A4.
2. **Gap check (acceptance 1).** Write your own list of at least 60 notable weapon types from history, film and games, urban legend and experimental prototypes (as game-object categories only: "a whip-sword", "a rail-launched dart gun", "a ghost-story cursed blade"), each with the row or family that covers it, or a gap. For each true gap, add a row in a small Gate 28 catalogue section in Gate 10's schema (next free serial in the right family, named per Gate 3) or a reasoned exclusion. The critic will sample ten itself, so be broad.
3. **Routes (acceptance 3).** Every WPN row has at least one route: buy (a store, counter or fence), find (a placed find or exploration), win (a contest, a champion, a job reward) or steal (from an NPC, a stash, a heist). The script reads each row's route fields (`store`, `sold_where`, `found`, and the like: list the fields you used) and prints the rows with none. Fix each.
4. **Ideas and links (acceptance 4).** Idea session 2 (`P/working/sandbox_idea_ledger.md`, "Session 2 retry", and `P/working/ideas_session2.md`): a table of every SB idea voted there, its verdict, and the gate and section that carries it (adopted) or names it considered (declined); split ideas (SB-069, SB-074) carried as working assumptions pending Rachel (XQ-65). Map ideas landing in Phase 2 (`projects/fortuna-bay/sources/map/map_idea_ledger.md`, Gate 1 E and the session 6 addendum in Gate 2). Cross-system table (`P/gates/cross_system_table.md`): copy every link of Gates 13 to 27 into it with both sides or the owing gate (you may append XL rows from XL-164).
5. **The backlog sent to Gate 28.** Read `P/02_findings_ledger.md` and settle or route every open minor that names Gate 28: at least XF-647 (O-1 grade rule), XF-659, XF-675, XF-679, XF-683, XF-686, XF-687, XF-688, XF-694, XF-696, XF-697 (its M-2 fence-loop risk and M-10 first) and XF-700 (Gate 27's minors that name Gate 28), plus any other row that says "Gate 28". Also grep "Gate 28" across `P/gates/gate-1[3-9]*.md P/gates/gate-2[0-7]*.md` and answer each hand-off. A table: finding, what was done here (fix note with decision, or routed to a named later gate with a reason).

## Lessons from earlier critics (avoid from the start)

Cite sections and lines that exist (check each). Never move a passed gate's fixed fact without a logged decision and a Gate 12 F-style note. Keep one figure per number. No map markers anywhere (Gate 2 P7, P13; Gate 11 A7). New names screened per Gate 3 (no real makers, models or franchise terms). Rank never moves by spending (Gate 5 L203). Program hard limits (P/00_program.md R-8): no harm to minors; Troop 66 scouts are never hurt and their arms are never offered.

## IDs you may use

Decisions ED-546 to ED-570; questions XQ-112 to XQ-116; conflict-register entries XC-33 to XC-36; cross-system rows from XL-164. Do not touch any other ID range. Another agent is revising Gate 27 at the same time with ED-537 to ED-545 and XC-32; re-read `P/working/conflict_register.md` just before you append. Questions for the owner are logged working assumptions (the owner's rule: "no blockers, you guys decide, ill veto later").

## Rules

- Write only your gate file, the script, its CSV, and appended rows in the conflict register and the cross-system table. Do not edit any passed gate's file, do not commit, do not push.
- Keep the document game-systems focused: prices, stats, routes, balance. No real-world weapon handling, construction or acquisition detail.
- Keep within about 100 tool calls; keep each tool output short (grep -n, then sed ranges). When done, reply with: the file paths, the decisions and questions you used (full rows, ready to paste), the script's printed counts, anything you could not resolve, and every other file the logging step must update.
