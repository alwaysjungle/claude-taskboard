# T-006 brief: Fortuna Bay GDD v2.13 change digest (read-only audit)

*Paths are relative to `projects/fortuna-bay/`. Budget: a full session of about 4 to 5 hours. Read `RULES.md` first; it binds this task.*

## Goal

The Master GDD (`sources/gdd/Fortuna_Bay_Master_GDD_v2_12.pdf`, plus appendices C and D in `sources/gdd/`) has fallen behind the decisions made since: director rulings, story canon from gates 1 to 9, map decisions, the Era 2 decisions log, the originality bible's renames, and the roster renames. Produce a **change digest** that tells whoever writes GDD v2.13 exactly what to change, page by page. You do **not** edit the GDD and you do not write v2.13. This is an audit.

## Sources

- `sources/gdd/Fortuna_Bay_Master_GDD_v2_12.pdf`: convert with `pdftotext -layout` and work from the text, keeping page numbers (`pdftotext -f N -l N` per page, or split on form feeds).
- `sources/briefing/fortuna_bay_passdown.md`: Part A (A2 rulings since version 1, A5 open items) and Part B in full. Part B marks every fact [CANON], [DIRECTOR], [DECIDED], [PROPOSAL], [ROUGH] or [SUPERSEDED]; section 4.6 lists the superseded GDD story.
- `sources/era2-sandbox/04_decisions_log.md` (ED- rows) and `sources/era2-sandbox/gate-03_originality_bible.md` (XO- rows and the cleared or changed names table).
- `sources/map/map_00_program.md` (section 7, the director's map rulings MD-01 onward, verbatim) and `sources/map/gate-07_district_layout.md`.
- `sources/vehicles/fortuna_bay_vehicle_roster_v3.xlsx` (the ten renames of 7 Dec are in passdown A2).

## Rules specific to this task

- **Only [CANON], [DIRECTOR] and [DECIDED] items create a change.** [PROPOSAL] and [ROUGH] items go in a separate "pending" list; they must not be folded in.
- **Era 2 systems are not folded in yet**: the Era 2 program folds its content into the GDD at its own Gate 97. For Era 2, list only director rulings and binding renames that make GDD text wrong today, and mark everything else "waits for Era 2 Gate 97".
- Quote the GDD's current text exactly, and cite the source of the change by its ID.

## Deliverables (branch `task/T-006-gdd-digest`, folder `gdd-digest/`)

ID prefix: `EXT-GDD-###`.

1. `01_change_digest.md`: one row per needed change, in GDD page order: `ID | GDD page and section | current text (quoted) | what it should say | source ID(s) | status of the source | severity (wrong / stale / missing)`.
2. `02_rename_sweep.csv`: every occurrence of every renamed name in the GDD text (old name, new name, page, line excerpt, source row). Do it mechanically with grep over the text, then check each hit by eye.
3. `03_superseded_story.md`: every GDD passage that tells the superseded story (passdown 4.6), with what replaces it in current canon, or "no replacement yet: the story program owns it".
4. `04_missing_sections.md`: canon that has no home in the GDD yet (for example the Bond, the three chapters, the great houses' dossier names, the 33 map areas), with a proposed section outline for v2.13. Outline only; do not write the sections.
5. `05_pending.md`: proposals and open questions that would change the GDD if Rachel accepts them, each with its owner.
6. `06_contradictions.md`: places where sources contradict each other, with which one wins under the passdown's rules, or "needs Rachel".
7. `99_director_review.md`: per `RULES.md` rule 12, plus a one-page summary: how many changes, by severity and by section.
