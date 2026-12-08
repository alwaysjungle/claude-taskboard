# T-005 brief: Fortuna Bay vehicle roster v4 proposals and their concept art prompts

*Paths are relative to `projects/fortuna-bay/`. Budget: a full session of about 4 to 5 hours. Read `RULES.md` first; it binds this task.*

## Goal

Roster v3 (`sources/vehicles/fortuna_bay_vehicle_roster_v3.xlsx`) has 205 models in 31 classes. Find what the world needs that the roster lacks, and propose about 80 to 100 new vehicles as **roster v4 proposals**, each with a full roster row and a concept art prompt in the v2 prompt pack's format. Nothing in v3 is changed: no renames, no re-bodies, no removals (passdown A2's standing rule). v4 is a separate proposal file for Rachel.

## Sources

- The roster workbook (all sheets: the dashboard, the **Brand Decoder Codex** of fictional makers, the master list, and the class sheets). Read its column structure first and copy it exactly.
- `sources/concept_art/fortuna_bay_stock_vehicle_concept_art_prompts_v2.pdf`: the prompt format and the maker emblem descriptions. New vehicles from an existing maker use its existing emblem.
- Passdown Part B (factions, districts in 7.3, the Era 2 rulings on certifications in MD-04, private islands, the deep ocean) and `sources/map/gate-07_district_layout.md` for what each turf would plausibly spawn.
- `sources/gdd/` (search the GDD PDF for vehicles, police, emergency, Death Race, Bolt Club, the Night Ring, submarine, tank) and appendix D (SB-022 to SB-030: Nerve, the Night Ring, the Thousand Plates, the Body Shop, the Makers).
- `sources/era2-sandbox/gate-03_originality_bible.md` for vehicle naming rules and roster-related XO rows.

## Method

1. **Gap audit first.** Write `00_gap_audit.md`: for each district, faction and activity in the sources, which vehicles it needs and whether v3 has them. Typical gaps to check: police, FBPD and Loose Cannon Precinct units by tier; fire, ambulance, coroner, prison transport; transit (buses, the monorail and subway rolling stock, ferries, the prison ferry); faction signature vehicles (Boomers' armoured golf carts, Purse-Head Moms' minivans, Manbun E-Bike Gang, Iron Hogs MC, the Trailer Park); Death Race and Bolt Club machines; deep-sea submersibles for the Trench; Era 2 exotics. Only propose what the audit shows is missing.
2. Rank the gaps and propose vehicles in that order.

## Deliverables (branch `task/T-005-vehicles-v4`, folder `vehicles-v4/`)

ID prefix: `EXT-VEH-###` for proposals (the roster owner assigns real class IDs if Rachel accepts them).

1. `00_gap_audit.md`, as above.
2. `fortuna_bay_vehicle_roster_v4_proposals.xlsx`: a **new** workbook with the same columns as v3's master sheet, one row per proposal, plus columns `gap_filled`, `era`, `faction_or_turf`, `certification_needed` and `status` (always PROPOSAL). Use openpyxl; keep formatting simple and readable.
3. `01_prompts.md`: one stock concept art prompt per proposal, in the v2 pack's exact format and style block. New makers get an emblem description and a Brand Decoder entry.
4. `02_new_makers.md`: any new fictional makers, with the likeness check written out.
5. `99_director_review.md`: per `RULES.md` rule 12, plus your top 15 proposals and why.

Target: 80 to 100 vehicles.
