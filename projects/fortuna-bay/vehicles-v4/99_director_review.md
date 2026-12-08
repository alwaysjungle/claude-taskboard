# T-005 · 99 Director review sheet

*For Rachel. Task T-005, roster v4 proposals, claude-d, 8 Dec 2026. Everything in `vehicles-v4/` is a **[PROPOSAL]**. Nothing in roster v3, the story, the map or Era 2 files was changed.*

## What is here

| File | What it is |
| --- | --- |
| `00_gap_audit.md` | Each of the 33 areas, the factions and the systems, checked against v3; 19 gap groups ranked |
| `fortuna_bay_vehicle_roster_v4_proposals.xlsx` | 90 rows, v3's 15 master columns plus `gap_filled`, `era`, `faction_or_turf`, `certification_needed`, `status`; sheets for the new makers' Codex entries and a by-gap index |
| `01_prompts.md` | 90 stock concept-art prompts in the v2 pack's format and style block |
| `02_new_makers.md` | Five new makers with emblems, Codex entries and name screening; the A5 likeness tests |
| `tools/data_v4.py`, `tools/build_v4.py` | Single source and generator: edit a row once, rebuild both the workbook and the prompts |

## My top 15 picks

| # | Proposal | Why |
| --- | --- | --- |
| 1 | 001 Patrol Utility 'Second Shift' | The Crime Level ladder's default responder; every chase uses it |
| 2 | 004 Breach-Box Armored Rescue Truck | C.13 level 3 "SWAT vans" have no vehicle |
| 3 | 014 Return-to-Normal 8x8 Carrier | C.13 level 4 names APCs; it carries the Mayor's line |
| 4 | 015 Main Battle Tank 'Summary Judgment' | C.7 M2 is empty; the GDD's 5-star tanks need a model |
| 5 | 020 Super-Heavy Prototype '57 'Grand Jury' | Fills M3 and ties Era 2's sealed war stock to something the player can buy |
| 6 | 022 Pumper 1500 'Hydrant Hog' | A dense city with no fire engine |
| 7 | 029 Box Ambulance 'Meter Running' | No ambulance in v3; the cordon-running getaway |
| 8 | 009 Corrections Coach 'Window Seat' | Supermax transfers on land; a possible Ch. 3 breakout route |
| 9 | 038 Old Line Subway Car 'Third Rail' | The old line is in the GDD and the map roadmap with no train |
| 10 | 037 Overpass Monorail 'Glass Aisle' | New Downtown's elevated monorail; a rooftop chase stage |
| 11 | 068 Pastel Route Van 'Sold Out' | Troop 66's van is GDD canon (Section 8 Tier 3) and missing |
| 12 | 010 Escrow V8 Interceptor | BlackStone has no road car, yet escorts every posting and leads the Purge |
| 13 | 083 Lock-Out 6 'Wet Porch' | The hard-hat depth band and salvage need it; the bible's Davey proposal assumes one |
| 14 | 082 Trench Sphere 'Crush Depth' | "Want to explore below the sea, need a sub, expensive" (MD-04); v3's sub stops short of the Trench |
| 15 | 059 Stretch Limousine 'Red Carpet' | XO-17 records that the roster has no limo |

## Flags for your ruling

### Scope and ownership
- **R-1, two rosters.** The street-racing program's 500-car roster (project files, Era 2 racing) is not in v3 and uses its own 60 makers. v4 deliberately proposes no road or race cars that roster already has. The two rosters, and their makers, need reconciling by their owners.
- **R-2, new classes.** v4 uses classes v3 does not have: Police & Pursuit, Military Ground, Tank, Mech, Fire & Rescue, Ambulance & Medical, Rail & Transit, Off-Road & Snow, Sailing Yacht. That is a catalogue change, so it is the roster owner's call; the rows can be refiled under v3's 31 classes if you prefer.
- **R-3, division scope.** Four v3 makers gain a division: Sainte-Claire (city bus), Moline Greenfield (golf cart), Kronos & Soy-Volt (trike, pedicab), Aquamarina Lago (sailing). The names and emblems are unchanged.
- **R-4, story-owned facts, routed rather than written.** 009 offers the corrections coach as a possible Ch. 3 breakout route; 018 (Bratva APC) and 020 (super-heavy) sit behind lead seals, but which seal is the story's DOS-02 list to say; 031 serves the white-glove medicine business the story owns; 060 is the Mayor's car; 065 is the Red Lotus motorcade from the job "The Notary". Each is written as "if the story uses it".
- **R-5, Era 2 program rows left alone.** The Men In Suits' sedans (XO-36) and the Familia's limo, the Sundae Hearse and the Haunt Haulers (XO-17) are open with you. v4 supplies only stock donors (059, 046, 072) and does not touch the conversions.
- **R-6, the mech hull (021).** Project TOMORROW belongs to the Era 2 program. It is proposed as a roster row only because C.7 lists "mech" under M3 with no vehicle. It is not for sale, so it can't grant a certificate under C.7's buy-only rule. Proposed: operating it needs M3, which comes from buying 020.

### Certifications (C.7 is the Era 2 program's)
- **C-1.** 012, 013 and 017 are unarmoured but military, so they sit on M1, the lowest military tier. 016 (a wheeled launcher) is also M1, since the ladder has no launcher tier.
- **C-2.** The jetpack (089) fits no ladder; none is proposed. The gyrocopter (079) is put on R1 as rotorcraft. The diver scooter (085) is treated as diving gear, with no certificate.
- **C-3.** 082 (the Trench sub) is U1 like the Abyss-3, but the depth may deserve its own tier.
- **C-4.** 083 ($4.1M) and 086 ($3.1M) are priced above C.7's cheapest U1 and S4 entries, so they do not undercut the ladders.
- **C-5.** Rail (037 to 040, 081) is not on any ladder; I assumed it needs no certificate.

### Originality near-misses (kept, recorded)
- **N-1.** "Grand Jury", "Golden Hour" and "Open Bar" are ordinary phrases with scattered uses in other trades.
- **N-2.** The Decoder column and the prompts' "inspired by" clause name real models (BearCat, Stryker, Chaika and so on) as design labels, the same practice as v3 and the v2 pack. They never reach in-game text.
- **N-3.** Longquan (new maker MK-05) is a real Chinese city, used for its sword-making craft meaning. Swap it if you want no real place names on makers.
- **N-4.** The roles say National Guard, Coast Guard and Air Force: generic institutions, as C.13 already does. Flag them if they count as real organisations.
- **N-5.** 031's prompt repeats v3's maker name "Silber-Stern AMG". AMG is a real mark; it is v3 canon (originality bible G5's list) and left alone.
- **N-6.** Only 16 names were web-searched (02, screening record). The other in-game names were checked against the rules and the clash list but need the roster owner's full C1 pass.

### Hesitations I kept (D-58: kept and flagged, not cut)
- **H-1.** 036, a retired school bus as a Death Race donor (GDD p5, p20). It is written as decommissioned, painted over and never carrying passengers. No child is ever near it.
- **H-2.** 068, Troop 66's van races in Era 2 (GDD canon). Added: it is driven only by the troop's adult leader, with no scout aboard, and can only spin out (SB-024). It is never sold and the troop is never recruited.
- **H-3.** 063 and 064, the Bratva. The limousine and the reefer truck are played straight. The reefer's line implies the plant moves more than beef, and says so only sideways.
- **H-4.** 090, the Chrononauts' 1938 streamliner (Era 2). The name avoids "silver" and "arrow" and carries no insignia of any kind, but bare-metal 1930s record cars carry a real-world association with the period. It is kept because the GDD names the racer.
- **H-5.** 061, the 1970s land yacht for the Hood's strip (the GDD enclave's "pimp and street king" archetype). It is not tied to the Sovereign Crown and is painted burgundy, not the Crown's purple.
- **H-6.** Some rows are everyday transport (bus 035, ferry 041, commuter flight 044, parking trike 007). Each is there because the world plainly needs it, and each twist gives it a crime use. Cut any that read as domestic.

### Source contradictions noticed
- **S-1.** C.7's ladder table still lists pre-rename names ("Skyhawker 172", "Lear-35", "Robbie R-44", "Mi-8", "Hind-24", "Top-Gun 38", "Warthog A-10"). The roster and passdown A2 renamed them on 7 Dec. This is for the GDD thread.
- **S-2.** C.7 says "military vehicles need a certification" but splits nothing below armour, so unarmoured military trucks have no obvious tier (C-1).
- **S-3.** GDD Section 8 uses 5 wanted stars with military tanks, while C.13 has Crime Levels 0 to 4. They are separate systems (C.13 says so); 015 cites both.

## Self-review (rule 11)

One fresh subagent, with no memory of the work, got RULES.md, the passdown's limits and naming sections, the originality bible's A1 to A6, the full deliverable and roster v3. It was asked to list every hard-limit, era-line, originality, canon, tone and number violation with evidence. It ran once, on the whole package rather than one part at a time, to save budget. **What it found and how each was fixed:**

| Finding | Fix |
| --- | --- |
| On 24 rows, the `era` column disagreed with the spawn line's era | The spawn line now starts with the era column's value; the workbook was checked for 0 mismatches |
| 083 mentioned the galleon's lane (Era 2 supernatural) in Both-era text | Removed |
| 015 "Due Process" is a real game title; 057 "Live at Five" a real newscast; 012 "Weekend Warrior" a real RV and trailer brand | Renamed Summary Judgment, Top of the Hour and Drill Weekend |
| "Commute" names echoed SEA-17; "Kurier Concierge" read as a SVC-03 variant; "Booze Cruise" | Renamed Glass Aisle, Thirty Seconds, Concierge Clinic Van and Night Cruise |
| Bratva reefer winked ("sometimes beef") | Rewritten straight: never stopped at a checkpoint, paid for quarterly |
| Label jokes: "Fixed Income", "Oat Wagon", "Wet Floor"; purple on the Hood car | Became Heritage 36 'Quorum' (aimed at the Boomers' warden procedure), Silent Partner, Morning Catch; burgundy paint |
| Pun register: Foam Party, Calf Burn, Crop Circle, Middle Seat, and two maker slogans | Renamed Ninety Seconds, By the Minute, Lawn Landing, Island Hop; slogans rewritten |
| Rescue services drawn favourably (032, 033) | Each now has a behaviour roasted: billing from wheels-up, and no hoist until a payer is confirmed |
| Certificate errors (016 on M2, 020 vs 021 on M3, jetpack and gyro ladders, 083 and 086 undercutting C.7) | Fixed or flagged (C-1 to C-5) |
| 068's numbers contradicted its twist; no scout-safety rule | Twist explains the visible stock numbers; safety rule added (H-2) |
| Story-owned claims (009, 018, 020) | Rewritten as "if the story uses it"; routed to the story (R-4) |
| Emblem placements on parts that do not exist (jetpack, e-bike, pedicab, scooter, baggage tug), impossible poses (quad, snowmobile, pedicab on a side stand; funicular "hanging"), doubled year in 090 | Placements and views fixed; year fixed |
| Missing 99 sheet | This file |
| PIs outside v3's thin per-class ranges | **Not changed.** v3 has one to five rows in most service classes, so its ranges are thin. v4 PIs are placeholders rated within their own category, as v3's note says. Left for the roster owner |
| New class labels | Flagged (R-2) |

**Hard limits:** none found. No minor is placed in or near any vehicle (H-1, H-2). No scout is hurt, recruited or partnered. Gill Bates has no link to Stein Island (016 and 017 are the garrison's). Nothing sci-fi or supernatural is visible in Era 1: 021, 089 and 090 are Era 2 only, and 018 and 020 are sealed until Era 2. The player's island is not touched.
