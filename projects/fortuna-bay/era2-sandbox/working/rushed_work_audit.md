# Rushed work audit (T-007 Phase 0, step 3)

*Written 9 December 2026 by claude-f, the author taking over the program on the taskboard. This file is an audit, not a gate: it passes nothing, decides no canon and changes no passed gate.*

## 1. What counts as rushed work, and where it is

**Rushed work counts zero and is never canon** (T-007 brief, Phase 0 step 3). Searched on 9 December 2026: every branch of `alwaysjungle/claude-taskboard` and the project's shared folder. One body of rushed work was found:

| Rushed work | Where it is now | How it was "passed" |
| --- | --- | --- |
| The street-racing "Road to 100" (100 gates, a 500-car roster, 300 rivals, a ledger of 391 decisions D-R01 to D-R391, ideas RI-001 to RI-065, Python tools) | Archived unchanged on branch `archive/era2-rushed`, folder `projects/fortuna-bay/era2-rushed/racing-design-branch/` (from branch `racing-design`, commit `485058b`), plus `project-folder-8dec/` (three later copies from the shared folder, adding Gate 99.6, D-R389 to D-R391) | Every gate file's line 4 says "PASSED by self-critic"; the whole program arrived in one commit; no fresh critic, no audit log, no findings file |

No other Era 2 gates written outside this program were found (the task branches T-002 to T-006 hold side deliverables under `RULES.md`, not gates).

It is rushed work because it designs systems the Era 2 program owns (program section 5: "Every Era 2 system, number and catalogue") without the program's method: Nerve (SB-022, Gate 59), the Night Ring (SB-023, Gate 60), the rival roster (SB-024, Gate 61), formats and stakes (SB-025, Gate 62), the garage (Gates 63 to 65), and the racing table of passed Gate 6.

**How to read the quotes.** "Rushed" paths are relative to `projects/fortuna-bay/era2-rushed/racing-design-branch/` on branch `archive/era2-rushed` (line numbers are the same as on `racing-design`). Other paths are relative to `projects/fortuna-bay/` on this branch. Quotes are copied exactly; "..." marks a cut.

## 2. Contradictions with passed gates, the decisions log or canon

Each row quotes both sides. "Holds" says which side governs: in every case the passed gate, the decision or the canon holds, and the rushed text is void.

### C-01. A 500-car roster of its own, against roster v3 and Gate 6's 108 street vehicles
- Rushed: `gate_01_pillars_and_scope.md` L65: "**500 cars**: 440 buyable, 40 rare or hidden (barn finds, kits), 20 one-offs and rival-only (won only by pink slip)." Also `gate_23_roster_table.md` and `roster_cars.csv` (500 rows, 60 invented makers).
- Real: `era2-sandbox/gates/gate-06_racing_table.md` L1: "# Gate 6 racing table: roster v3's 108 street vehicles". `sources/briefing/fortuna_bay_passdown.md` L48: "**Standing rule: roster vehicles are never renamed or re-bodied in a program's own files. Any such change is put to the director as a proposal**". Ownership (passdown L78, A3 rule 5): "the roster thread owns vehicles".
- Holds: roster v3 and Gate 6. A second roster written outside the roster thread is not a proposal the roster thread received.

### C-02. Motorcycles struck out of racing
- Rushed: `gate_01_pillars_and_scope.md` L147: "| D-R03 | Cars, vans and trucks only. No motorcycles in racing v1 |"; `gate_76_rival_framework.md` L167: "Bike gangs don't race."
- Real: `era2-sandbox/gates/gate-06_racing_table.md` L3: "(sheets JDM & 90s-00s Tuners, Muscle & Domestic, Euro Exotics & GT, Motorcycles & Bikes)", and L95 onward rate MOT-01 to MOT-20 in the brackets (L95: "| MOT-01 | Peregrine 1340 ('Busa') |"). `sources/gdd/appendix_c_rough_concepts_v2_12.md` L337 (C.7): "Every road car and bike".
- Holds: Gate 6.

### C-03. A different rating (the Street Index) for the same job as Gate 6's measured Speed
- Rushed: `gate_04_classes_and_street_index.md` L20: "**SI = 100 + round(899 × S)**, where"; `gate_01_pillars_and_scope.md` L150: "The car rating is called the **Street Index (SI)** to avoid clashing with Era 2's "Kit Rating"".
- Real: `era2-sandbox/gates/gate-06_racing_table.md` L3: "Base = (stock PI − 150) ÷ 85, rounded, 1 to 10. Speed caps: T1 830, T2 1,085, T3 1,340, T4 1,595, T5 1,850." Gate 6 was rebuilt on measured Speed by escalation XE-01 after three failures on exactly this question.
- Holds: Gate 6 (passed at attempt 7). Every rushed gate that prices, classes or balances by SI (3, 4, 24, 26 to 45, 96) rests on a rating the program does not use.

### C-04. A five-tier "Nobody to Legend" ladder against C.11's tiers and Gate 6's T1 to T5
- Rushed: `gate_08_progression_ladder.md` L22: "| **1** | **Nobody** | 0 to 999 | 1,000 Rep, beat 3 named rivals, own 2 cars |"; L27: "| **Legend** | by your Name | 60,000 and up |".
- Real: `sources/gdd/appendix_c_rough_concepts_v2_12.md` L493 (C.11, Rachel's call section): "**Tiers follow Section 8:** Tier 1 street and suburban sleepers, Tier 2 specialist crews and sci-fi interceptors, Tier 3 the syndicate Racing Kings, then the Night Stalker at 3:00 AM." `era2-sandbox/gates/gate-06_stats_kit_rating.md` L205: "| T5 | Tier 3, the Racing Kings ("The Real Deals", Troop 66's van among them) at Build 100, and the Night Stalker as T5's secret boss at 3:00 AM |". `era2-sandbox/gates/gate-05_progression_framework.md` L85: "| T4 | **Racing Rep, titles and the Wall** (C.11, SB-026) |".
- Holds: C.11, Gates 5 and 6.

### C-05. The Night Stalker renamed and split from his canon identity
- Rushed: `gate_01_pillars_and_scope.md` L148: "| D-R04 | "Night Stalker" kept as design label; in-game name proposed "the Last Toll" |"; `gate_86_aces_bosses_legend.md` makes "the Last Toll" a separate legend above the aces.
- Real: `era2-sandbox/gates/gate-03_originality_bible.md` L301: "| The Night Stalker (p8, p14, p18, p22, p59) | **Open: Rachel, through the story thread (and the map thread for MI-008).** He is Corbin Rook's racing persona, the same man as the Dark Stalker". Gate 6 L205 (above) makes him T5's secret boss at 3:00 AM. SB-025's critics: "the Night Stalker's route stays his".
- Holds: Gate 3 (the name is Rachel's to rule) and Gate 6. A legend who is not Corbin Rook contradicts the GDD identity Gate 3 records.

### C-06. The Strays replaced by "freelance wheelmen"
- Rushed: `gate_01_pillars_and_scope.md` L195: "- **Freelance wheelmen replace the Strays.**"
- Real: `era2-sandbox/gates/gate-03_originality_bible.md` L171: "| XO-07 | **Strays** (SB-024) | Rachel; GDD thread | Open (proposal) |". SB-024 is adopted (`era2-sandbox/working/sandbox_idea_ledger.md` L194: "640 readable rivals in 48 crews with rival cards gives C.11 its collection hunt; renaming the genre's real "Wanderers" term to Strays is right"). C.11 L494 keeps conditional lone racers ("**Wanderers.** Lone named racers who only appear under conditions").
- Holds: SB-024, Gate 3 XO-07 and C.11.

### C-07. Troop 66 struck out of racing
- Rushed: `gate_74_official_competition.md` L27: "- **Troop 66 enters no team** (Gate 1: nobody races a scout troop)."; `gate_76_rival_framework.md` L167: "Troop 66 never races (hard limits)."
- Real: `era2-sandbox/gates/gate-06_stats_kit_rating.md` L205: "the Racing Kings ("The Real Deals", Troop 66's van among them)". `era2-sandbox/04_decisions_log.md` L23 (ED-011): "Canon's rule, as written: a scout may be knocked down or run over in play, and always gets back up unhurt". SB-024's critics: "Troop 66 van raced, never recruited or hurt". `sources/briefing/fortuna_bay_passdown.md` L704: "the Real Deals (and an undefeated Troop 66) as championship bosses".
- Holds: Gate 6, ED-011 and the GDD. Racing the troop's van is not recruiting or partnering (R-8); the rushed reading turns a hard limit into a rule it does not state.

### C-08. Alien tourists above the Real Deals, outside Gate 6's T5 cap
- Rushed: `gate_01_pillars_and_scope.md` L219: "| SC-14 | **The secret top tier: the alien tourists.** Above the great houses' championship sits a race nobody admits exists."; `gate_86_aces_bosses_legend.md` L13: "L-class cars at the top of the model, no rubber band, Nerve drained only by being outdriven".
- Real: `era2-sandbox/gates/gate-06_stats_kit_rating.md` L207: "This is C.8 as written: the Real Deals are at the top of the KR range"; L218: "Every Racing King's full build, and the Night Stalker's, is at least 170 Speed (2 points) faster than the fastest stock car (999)" with a ceiling under T5's 1,850 cap.
- Holds: Gate 6 and C.8. A tier above the T5 cap, with a Nerve rule of its own, is a new system no gate has passed.

### C-09. 300 rivals from the factions only, against SB-024's 48 crews and 640 racers
- Rushed: `gate_01_pillars_and_scope.md` L146: "| D-R02 | 300 named rivals |"; L213: "It replaces the 7 invented crews, the 40 Strays and the racing-only crew names".
- Real: SB-024, adopted Yes, Yes, Yes (`era2-sandbox/working/sandbox_idea_ledger.md` L194, quoted at C-06); Gate 4 A05 cites "SB-022 to SB-026".
- Holds: SB-024 (a requirement of Gate 61 under C0 (g)).

### C-10. Money on a scale fifty times smaller than Gate 4
- Rushed: `gate_09_racing_money.md` L39: "| 1 | $500 to $2,000 | $1,000 | 8 | 60% | about $4,500 | about $2,900 |" (net kept per hour at Tier 1; about $420,000 at Legend, L44).
- Real: `era2-sandbox/gates/gate-04_economy_model.md` L117: "| A05 | Street racing and pink slips | C.11; SB-022 to SB-026 | Pays dirty | $150k | $900k | $3M | $7M |". ED-070 (`04_decisions_log.md` L99): "The survivor brings $1M into Era 2, all dirty".
- Holds: Gate 4. Every rushed price, stake, purse and hours-to-buy figure (Gates 9, 21, 26 to 58, 96, 98) is on the wrong scale.

### C-11. Car resale priced by a market model, against Gate 4's one vehicle rule
- Rushed: `gate_22_certifications.md` L96: "trade-in credit (credit only, 70%)"; `gate_21_buying.md` prices private, dealer and auction sales by fair value and condition.
- Real: `era2-sandbox/gates/gate-04_economy_model.md` L488: "Every car, aircraft, boat and sub sells to a dealer at 50% of roster price, in its colour (I8), whether bought or won by pink slip."
- Holds: Gate 4 (attempt 1's required finding was "resale priced two ways").

### C-12. Clean cash without laundering
- Rushed: `gate_22_certifications.md` L96: "legal private sales to buyers who pay by cheque (half of private buyers)" as a clean source; `gate_09_racing_money.md` L25: "| Selling a car on the used market, privately | Either; private buyers pay dirty |".
- Real: `era2-sandbox/gates/gate-04_economy_model.md` L69: "**Money keeps its colour (rule I8).** Anything bought with cash keeps the colour of that cash, and so does any claim on it" (a car bought dirty "sells for dirty cash, wherever it is sold"); L9: "laundering routes are the only way dirty cash becomes clean".
- Holds: Gate 4 I8.

### C-13. "Certification" reused for road cars, which Rachel's call exempts
- Rushed: `gate_22_certifications.md` L19: "| **Cert** | The car's **certified spec** ... | The car is road-legal only in the stock spec on its title |" (a $300 inspection plus $100 a part, a "cert gap" that raises heat).
- Real: `sources/gdd/appendix_c_rough_concepts_v2_12.md` L332 (C.7): "Rachel's call: flying, sailing, submarine and military vehicles need a **certification**. You only get a certification by **buying a vehicle that comes with it**."; L337: "| Every road car and bike: JDM & tuners, muscle, euro exotics and hypercars, rally, motorcycles".
- Holds: C.7 (program R-3). A road-legality inspection may be designed later, but not under the word Rachel gave to C.7.

### C-14. Store names Gate 3 changed
- Rushed: `gate_40_stores.md` L19: "| **Redline Supply** | El Barrio, on the drag avenue |"; L21: "| **Atelier Veloce** | New Downtown, two streets from the Peninsula Club |"; the project-folder copy of `gate_99_ledger_clear.md` adds D-R389, "Atelier Veloce keeps its briefing name".
- Real: `era2-sandbox/gates/gate-03_originality_bible.md` L275: "| Redline Supply | C.10 | Car-parts store | **Changed → Tachline Supply**"; L269: "| Atelier Veloce | C.10 | Euro-exotic car-parts store | **Changed → Atelier Fibra**".
- Holds: Gate 3.

### C-15. Places sited outside the map program
- Rushed: `gate_63_ring_routes_sections.md` L11: "about 30 km, 6 pull-offs no more than 7 km apart, exactly 3 straights of 2 km or more, 2 tolls, 2 tunnels"; twelve named sections with kilometre marks (63.1); `gate_90_sanctioned_events.md` L32 sites Bayside Raceway "on the edge of the industrial corridor".
- Real: `era2-sandbox/00_program.md` L28: "**R-2. The map program owns places.** Every site, venue, route, habitat and store position belongs to the map program". SB-023's critic A: "Fix: the map program sets the geography".
- Holds: R-2. The rushed text flags some of these as the map's (its A-03 and L-124), but its gates are built on them.

### C-16. A Kuro-Kai racing leader invented over story canon
- Rushed: `gate_83_great_houses_2.md` L20: "**Rentaro Ishida**, head of security at the tower in New Downtown" leads the Syndicate's own team.
- Real: `sources/briefing/fortuna_bay_passdown.md` L53 (story Gate 9 names, canon): "**DOS-56 the Kuro-Kai Syndicate** (Little Okinawa; Michiyo Ebisawa, the oyabun's daughter, leads the drift enforcers)".
- Holds: story canon (R-1). Who drives for a great house is the story's fact.

### C-17. Story characters seated (flagged, not a contradiction)
- Rushed: `gate_83_great_houses_2.md` L24 seats Masaru Kanzaki in an invented top crew ("the Yamagami"); `gate_86_aces_bosses_legend.md` L42 holds a seat for Lev Volkov in "a hand-controlled Volkov car".
- Real: both are flagged to the story thread in the rushed text (L-119, L-120). Gate 8 XG-145 (`era2-sandbox/gates/gate-08_era_line.md` L431) keeps "Lev cannot walk".
- Holds: R-1. Recorded so no later gate copies the seats as settled.

### C-18. The Peninsula Club as racing's sanctioning body (flagged proposal)
- Rushed: `gate_01_pillars_and_scope.md` L191: "**The sanctioning body is the Peninsula Club** ... It rules on pink slips and keeps the Welcher Blacklist."
- Real: `sources/briefing/fortuna_bay_passdown.md` L515: "**The Peninsula Club:** the contract killers' hotel, now an arbitration court". C.11 and Gate 4 L475 give the Welcher's brand and the "$500k Iron Cradle blood-tax" without the Club.
- Holds: story canon; the rushed text calls it a working proposal. It is not adopted here.

### C-19. A world clock of its own
- Rushed: `gate_93_live_seasons.md` L18: "Racing assumes the Era 2 world clock runs **one game day in 48 real minutes**".
- Real: `era2-sandbox/04_decisions_log.md` L130 (ED-094): "Every progression period runs on in-game time (1 day = 1 hour of play)"; `gates/gate-04_economy_model.md` L27: "this model reads one in-game day as one hour of play".
- Holds: ED-094 and Gate 4.

### C-20. ID schemes that collide with the story's
- Rushed: cars are `C-nnn` (`gate_23_roster_table.md`), working assumptions `A-01` to `A-14`, critic rows `C-1` onward.
- Real: `era2-sandbox/00_program.md` L36 (R-6): "Every ID in this program starts with "X", or is `SB-nnn`, so that it cannot be taken for a story or map ID". The story already uses `C-` (story C-33, program section 7, XD-11's row) and `A-` (A-17, A-03 in Gates 1 and 8).
- Holds: R-6. No rushed ID may be carried into this program.

### C-21. A loaner car against C.11's stake (tension)
- Rushed: `gate_69_pink_slips.md` L57: "the landlord of their starting Lock-up (A-10) lends them a tired D-class car: the **loaner**."
- Real: C.11 L488: "Lose and you hand over your keys and get dropped on the roadside: walk home, call a ride, or steal a car." Gate 2 P6 (permanent stakes) and P13 ("no forgiveness").
- Holds: C.11 and Gate 2 until Gate 62 decides otherwise with a record.

### C-22. Welchers and Trophy Lots on different rules (tension)
- Rushed: `gate_70_welchers_trophy_lots.md` L25 (a welcher held under 20 km/h for 5 s hands over the keys) and L74 ("A winner has 14 days to collect, for Gate 22's $500 certification").
- Real: `era2-sandbox/gates/gate-01_sandbox_baseline.md` L408 (MI-037, adopted): "Pink-slip losses: win the car back or pay at the booth before the magnet; climbing the fence alone does not make a Welcher"; Gate 4 L475: "the $500k Iron Cradle blood-tax, the Welcher penalty paid per branding".
- Holds: MI-037 (with its Fix) and Gate 4.

**Summary.** 22 rows: 18 contradictions with a passed gate, the decisions log, Rachel's calls or story canon (C-01 to C-16, C-19, C-20), 2 flagged proposals (C-17, C-18) and 2 tensions (C-21, C-22). Two rushed rules match the program and are noted as matches, not keepers: stickers at +1 hp each capped at +15 (rushed `gate_38_sponsor_stickers.md` L15; ED-019), and Nerve's base rule (rushed `gate_05_nerve_system.md` L10; C.11 L488 onward).

## 3. What is worth keeping (idea-man input only)

None of these is adopted. Each may enter only as idea-man input: the next idea session puts it to the three-critic blind vote (program section 4) under a new `SB-` ID from the next free number (SB-049 at this writing), restated in the program's own terms (measured Speed, Gate 4's scale, roster v3, R-6 IDs). Only an adopted idea lands, and only through the gate it names.

| Keep | What | Rushed source | Gate it would land in | Must be restated so that |
| --- | --- | --- | --- | --- |
| K-01 | Pressure: the trailing car's earned comeback, which never changes speed or grip | `gate_05_nerve_system.md` L55 to L69 | 59 | It sits inside SB-022 and C.11's base rule |
| K-02 | Each rival cracks in its own way (crack types) | `gate_05_nerve_system.md` 5.6 | 59, 61 | It reads as SB-022's "rival tempers", not a new bar |
| K-03 | Engine failure risk bands with a "lift to save it" tell | `gate_43_engine_risk.md` | 63, 64 | Risk is priced on Gate 4's scale |
| K-04 | Reading a rival's build at the party; sleeper builds hide parts, never the rating | `racing_ideas.md` RI-034; `gate_89_parties_meets.md` | 62, 74 | It uses measured Speed, not SI |
| K-05 | Strip the slip: take two parts instead of the car | RI-047; `gate_69_pink_slips.md` | 62 | It keeps C.11's "the car is the stake" as the default |
| K-06 | Sponsor poaching read from a rival's stickers | RI-044; `gate_38_sponsor_stickers.md` | 65, 74 | Stickers stay ED-019's +1 hp, capped |
| K-07 | The welcher chase (box the welcher in to take the keys) | `gate_70_welchers_trophy_lots.md` L25 | 62 | C.11's brand, MI-037 and Gate 4's blood tax stand |
| K-08 | Heat never on the HUD, read from the world (CB chatter, an officer looking down at his screen) | `gate_72_police_heat.md` L43 | 45, 60 | It fits P7 and Gate 11's no-marker rule |
| K-09 | Party side bets and a raid warning tied to the music | `gate_89_parties_meets.md` | 74, 86 | Bets keep their colour (I8) |
| K-10 | Engine provenance (an engine from a named rival's car carries its story) | RI-039 | 63 | It uses SB-004's provenance rule |
| K-11 | Bracket nights at the drag avenue | `gate_71_drag_roll.md` | 62 | The drag avenue is the map's (R-2) |
| K-12 | A used and salvaged parts market | `gate_41_used_parts.md` | 63, 92 | Resale follows Gate 4's one rule per family |
| K-13 | Pick the road in open-road duels | RI-041 | 60 | Routes are the map's |
| K-14 | "They know the colour": rivals and crowds recognise a car's paint | RI-055 (adopted by the director of the racing program, 7 Dec; that vote does not bind this program) | 61, 87 | It passes this program's own vote |
| K-15 | A caption fallback for engine voices | `gate_56_sound.md` | 96 | — |

## 4. Rushed gate by rushed gate

"Real gate" is the Era 2 roadmap gate (or canon) the rushed gate overlaps. "Contradictions" points to section 2. "Keep" points to section 3.

| Rushed gate | File | Real gate | Contradictions | Keep |
| --- | --- | --- | --- | --- |
| 1 | `gate_01_pillars_and_scope.md` (pillars and scope) | 1 (baseline), 2 (pillars), 59 to 62 | C-01, C-02, C-04, C-05, C-06, C-08, C-09, C-20 | Scope list as a checklist for Gates 59 to 62 |
| 2 | `gate_02_glossary_and_naming.md` (glossary and naming) | 3 (naming bible) | C-05, C-06, C-20 | — |
| 3 | `gate_03_car_stat_model.md` (car stat model) | 6 (D.1 racing), 63, 64 | C-03 | — |
| 4 | `gate_04_classes_and_street_index.md` (classes and street index) | 6 (D.1, the T1 to T5 caps) | C-03, C-04 | — |
| 5 | `gate_05_nerve_system.md` (nerve system) | 59 (SB-022 Nerve), 6 (the Nerve seat) | none against a passed gate (C.11 base rule kept) | K-01, K-02 |
| 6 | `gate_06_controls_and_feel.md` (controls and feel) | 59, 64 | none found | — |
| 7 | `gate_07_damage_wear_repair.md` (damage wear repair) | 6 (wear and repair), 7 (B4), 63 | not compared figure by figure: Gate 6 governs | — |
| 8 | `gate_08_progression_ladder.md` (progression ladder) | 5 (T4), 6 (T1 to T5) | C-04 | — |
| 9 | `gate_09_racing_money.md` (racing money) | 4 (A05, A06, I8) | C-10, C-12 | — |
| 10 | `gate_10_foundations_integration.md` (foundations integration) | 12 | C-03, C-04, C-10 (carried) | — |
| 11 | `gate_11_japanese_tuners_1.md` (japanese tuners 1) | roster thread; 6 (racing table); 61 | C-01, C-02 | — |
| 12 | `gate_12_japanese_tuners_2.md` (japanese tuners 2) | roster thread; 6 (racing table); 61 | C-01, C-02 | — |
| 13 | `gate_13_american_muscle_1.md` (american muscle 1) | roster thread; 6 (racing table); 61 | C-01, C-02 | — |
| 14 | `gate_14_american_2.md` (american 2) | roster thread; 6 (racing table); 61 | C-01, C-02 | — |
| 15 | `gate_15_european.md` (european) | roster thread; 6 (racing table); 61 | C-01, C-02 | — |
| 16 | `gate_16_kei_hatch.md` (kei hatch) | roster thread; 6 (racing table); 61 | C-01, C-02 | — |
| 17 | `gate_17_vans_trucks.md` (vans trucks) | roster thread; 6 (racing table); 61 | C-01, C-02 | — |
| 18 | `gate_18_legends_oneoffs.md` (legends oneoffs) | roster thread; 6 (racing table); 61 | C-01, C-02 | — |
| 19 | `gate_19_rare_hidden.md` (rare hidden) | roster thread; 6 (racing table); 61 | C-01, C-02 | — |
| 20 | `gate_20_rare_kits.md` (rare kits) | roster thread; 6 (racing table); 61 | C-01, C-02 | — |
| 21 | `gate_21_buying.md` (buying) | 4 (resale rule), 63 | C-11, C-12 | — |
| 22 | `gate_22_certifications.md` (certifications) | C.7 (Rachel's call), 4 (B, I8) | C-12, C-13 | — |
| 23 | `gate_23_roster_table.md` (roster table) | roster thread; 6 (racing table) | C-01, C-20 | — |
| 24 | `gate_24_car_balance.md` (car balance) | 6 (D.1), 92 | C-01, C-03 | — |
| 25 | `gate_25_cars_integration.md` (cars integration) | 6, 12 | C-01, C-03 | — |
| 26 | `gate_26_parts_model.md` (parts model) | 63, 64 (parts and tuning), 6 (C.9 parts change stats), 4 (prices) | C-03, C-10 (prices on the rushed scale) | — |
| 27 | `gate_27_engine_internals.md` (engine internals) | 63, 64 (parts and tuning), 6 (C.9 parts change stats), 4 (prices) | C-03, C-10 (prices on the rushed scale) | — |
| 28 | `gate_28_forced_induction.md` (forced induction) | 63, 64 (parts and tuning), 6 (C.9 parts change stats), 4 (prices) | C-03, C-10 (prices on the rushed scale) | — |
| 29 | `gate_29_boost_fuel_nitrous.md` (boost fuel nitrous) | 63, 64 (parts and tuning), 6 (C.9 parts change stats), 4 (prices) | C-03, C-10 (prices on the rushed scale) | — |
| 30 | `gate_30_swaps.md` (swaps) | 63, 64 (parts and tuning), 6 (C.9 parts change stats), 4 (prices) | C-03, C-10 (prices on the rushed scale) | — |
| 31 | `gate_31_drivetrain.md` (drivetrain) | 63, 64 (parts and tuning), 6 (C.9 parts change stats), 4 (prices) | C-03, C-10 (prices on the rushed scale) | — |
| 32 | `gate_32_suspension.md` (suspension) | 63, 64 (parts and tuning), 6 (C.9 parts change stats), 4 (prices) | C-03, C-10 (prices on the rushed scale) | — |
| 33 | `gate_33_brakes.md` (brakes) | 63, 64 (parts and tuning), 6 (C.9 parts change stats), 4 (prices) | C-03, C-10 (prices on the rushed scale) | — |
| 34 | `gate_34_weight_chassis_aero.md` (weight chassis aero) | 63, 64 (parts and tuning), 6 (C.9 parts change stats), 4 (prices) | C-03, C-10 (prices on the rushed scale) | — |
| 35 | `gate_35_electronics.md` (electronics) | 63, 64 (parts and tuning), 6 (C.9 parts change stats), 4 (prices) | C-03, C-10 (prices on the rushed scale) | — |
| 36 | `gate_36_tyres.md` (tyres) | 63, 64 (parts and tuning), 6 (C.9 parts change stats), 4 (prices) | C-03, C-10 (prices on the rushed scale) | — |
| 37 | `gate_37_rims.md` (rims) | 63, 64 (parts and tuning), 6 (C.9 parts change stats), 4 (prices) | C-03, C-10 (prices on the rushed scale) | — |
| 38 | `gate_38_sponsor_stickers.md` (sponsor stickers) | 63, 65; ED-019 | none: +1 hp a sticker, capped at +15, matches ED-019 | K-06 |
| 39 | `gate_39_parts_brands.md` (parts brands) | 63, 65 (tuner makers); 3 | C-10; names not screened by Gate 3 | — |
| 40 | `gate_40_stores.md` (stores) | 1 (store table), 3 (E2 store names), 5 (T5), 63 | C-14 | — |
| 41 | `gate_41_used_parts.md` (used parts) | 63, 92 | C-10, C-12 | K-12 |
| 42 | `gate_42_black_market_prototypes.md` (black market prototypes) | XD-10 (ED-132), 41, 63 | C-10 | — |
| 43 | `gate_43_engine_risk.md` (engine risk) | 63, 64 | C-03 | K-03 |
| 44 | `gate_44_build_ceilings_trims.md` (build ceilings trims) | 6 (D.1 build ceilings), 63 | C-01, C-03 | — |
| 45 | `gate_45_parts_integration.md` (parts integration) | 63, 12 | C-03, C-10 | — |
| 46 | `gate_46_garage_spaces_tools.md` (garage spaces tools) | 63 to 65 (garage), 89 (bases), 7 (D2) | C-10 (prices); names not screened by Gate 3 | K-15 (gate 56 only) |
| 47 | `gate_47_garage_menu.md` (garage menu) | 63 to 65 (garage), 89 (bases), 7 (D2) | C-10 (prices); names not screened by Gate 3 | K-15 (gate 56 only) |
| 48 | `gate_48_tuning.md` (tuning) | 63 to 65 (garage), 89 (bases), 7 (D2) | C-10 (prices); names not screened by Gate 3 | K-15 (gate 56 only) |
| 49 | `gate_49_dyno.md` (dyno) | 63 to 65 (garage), 89 (bases), 7 (D2) | C-10 (prices); names not screened by Gate 3 | K-15 (gate 56 only) |
| 50 | `gate_50_test_track.md` (test track) | 63 to 65 (garage), 89 (bases), 7 (D2) | C-10 (prices); names not screened by Gate 3 | K-15 (gate 56 only) |
| 51 | `gate_51_paint.md` (paint) | 63 to 65 (garage), 89 (bases), 7 (D2) | C-10 (prices); names not screened by Gate 3 | K-15 (gate 56 only) |
| 52 | `gate_52_wraps_livery.md` (wraps livery) | 63 to 65 (garage), 89 (bases), 7 (D2) | C-10 (prices); names not screened by Gate 3 | K-15 (gate 56 only) |
| 53 | `gate_53_body_kits.md` (body kits) | 63 to 65 (garage), 89 (bases), 7 (D2) | C-10 (prices); names not screened by Gate 3 | K-15 (gate 56 only) |
| 54 | `gate_54_lights_underglow_tint.md` (lights underglow tint) | 63 to 65 (garage), 89 (bases), 7 (D2) | C-10 (prices); names not screened by Gate 3 | K-15 (gate 56 only) |
| 55 | `gate_55_interiors.md` (interiors) | 63 to 65 (garage), 89 (bases), 7 (D2) | C-10 (prices); names not screened by Gate 3 | K-15 (gate 56 only) |
| 56 | `gate_56_sound.md` (sound) | 63 to 65 (garage), 89 (bases), 7 (D2) | C-10 (prices); names not screened by Gate 3 | K-15 (gate 56 only) |
| 57 | `gate_57_crew_garages.md` (crew garages) | 7 (crew), 63, 89 | C-06 (wheelmen from the Strays) | — |
| 58 | `gate_58_garage_integration.md` (garage integration) | 63 to 65, 76 | C-10 | — |
| 59 | `gate_59_format_framework.md` (format framework) | 62 (SB-025 formats) | C-04 | — |
| 60 | `gate_60_finding_starting.md` (finding starting) | 60, 11 (no markers) | none found | K-13 |
| 61 | `gate_61_traffic_ring.md` (traffic ring) | 60 (SB-023 the Night Ring) | C-15 | — |
| 62 | `gate_62_weather_night.md` (weather night) | 60, 90 (world clock) | C-19 | — |
| 63 | `gate_63_ring_routes_sections.md` (ring routes sections) | 60 (SB-023); map program (R-2) | C-15 | — |
| 64 | `gate_64_mountain_touge.md` (mountain touge) | 62; map program | C-15 | — |
| 65 | `gate_65_sprints_point_to_point.md` (sprints point to point) | 62 | C-15 | — |
| 66 | `gate_66_top_speed_runs.md` (top speed runs) | 62 | C-15 | — |
| 67 | `gate_67_circuits_drift.md` (circuits drift) | 62 | C-15 | — |
| 68 | `gate_68_team_battles.md` (team battles) | 62 (crew battles) | C-06 | — |
| 69 | `gate_69_pink_slips.md` (pink slips) | 62; C.11 (Rachel's call) | C-21 | K-05 |
| 70 | `gate_70_welchers_trophy_lots.md` (welchers trophy lots) | 62; C.11; 4 (blood tax); MI-037 | C-22 | K-07 |
| 71 | `gate_71_drag_roll.md` (drag roll) | 62 | none found | K-11 |
| 72 | `gate_72_police_heat.md` (police heat) | 45; C.13 | none against a passed gate (Gate 45 not written) | K-08 |
| 73 | `gate_73_secret_dark_crowd.md` (secret dark crowd) | 62 | C-05 (the legend outside the Night Stalker) | — |
| 74 | `gate_74_official_competition.md` (official competition) | 62, 74 (broadcast); C.8; 6 | C-07, C-08, C-18 | — |
| 75 | `gate_75_racing_integration.md` (racing integration) | 76 | C-04, C-07 | — |
| 76 | `gate_76_rival_framework.md` (rival framework) | 61 (SB-024) | C-06, C-07, C-09 | — |
| 77 | `gate_77_street_circus.md` (street circus) | 61 | C-02, C-09 | — |
| 78 | `gate_78_highway_gangs.md` (highway gangs) | 61 | C-02, C-09 | — |
| 79 | `gate_79_standing_turf.md` (standing turf) | 61 | C-09 | — |
| 80 | `gate_80_mid_tier.md` (mid tier) | 61 | C-09 | — |
| 81 | `gate_81_wildcards.md` (wildcards) | 61 | C-09 | — |
| 82 | `gate_82_great_houses_1.md` (great houses 1) | 61; story canon (Gate 9 houses) | C-09 | — |
| 83 | `gate_83_great_houses_2.md` (great houses 2) | 61; story canon (DOS-56) | C-16, C-17 | — |
| 84 | `gate_84_great_houses_3.md` (great houses 3) | 61; story canon | C-17 | — |
| 85 | `gate_85_freelance_wheelmen.md` (freelance wheelmen) | 61 (SB-024 Strays) | C-06 | — |
| 86 | `gate_86_aces_bosses_legend.md` (aces bosses legend) | 61; 6 (T5, the Night Stalker) | C-05, C-08, C-17 | — |
| 87 | `gate_87_rival_ai_names_barks.md` (rival ai names barks) | 61, 74 (barks) | C-05 | K-14 |
| 88 | `gate_88_rivals_integration.md` (rivals integration) | 61, 76 | C-06, C-07, C-08 | — |
| 89 | `gate_89_parties_meets.md` (parties meets) | 74, 86 (nightlife); 9 | none against a passed gate | K-04, K-09 |
| 90 | `gate_90_sanctioned_events.md` (sanctioned events) | 62, 74; 4 (A06, clean buy-ins) | C-15, C-18 | — |
| 91 | `gate_91_media_price_guide.md` (media price guide) | 11 (information rule), 74 | none against a passed gate | — |
| 92 | `gate_92_leaderboards_collecting.md` (leaderboards collecting) | 5 (T4, the Wall), 53 | C-04 | — |
| 93 | `gate_93_live_seasons.md` (live seasons) | 90; ED-094, ED-165 | C-19 | — |
| 94 | `gate_94_multiplayer_racing.md` (multiplayer racing) | 9 (not passed) | none against a passed gate | — |
| 95 | `gate_95_item_database.md` (item database) | 10 (not passed), 95 | C-20 | — |
| 96 | `gate_96_balance_simulation.md` (balance simulation) | 92 | C-03, C-10 | — |
| 97 | `gate_97_art_audio_briefs.md` (art audio briefs) | 96 | none found | K-15 |
| 98 | `gate_98_first_ten_hours.md` (first ten hours) | 91 | C-10 | — |
| 99 | `gate_99_ledger_clear.md` (ledger clear) | 98 | C-05, C-14 (gate 99.6 in the project-folder copy) | — |
| 100 | `gate_100_design_bible.md` (design bible) | 97 | all of the above (it summarises them) | — |

## 5. What happens next

1. This audit is logged as ED-200 (decisions log, section 5) and in the handoff note at the top of `01_roadmap.md`.
2. The fifteen keepers go to an idea session under program section 4 (one idea man and three blind critics, four launches). Under XD-12's daily ceiling it waits for a window with four launches spare after the gates in the handoff note's order.
3. When Gates 59 to 65 are written, their authors read section 2 so the same contradictions are not written again, and read section 3 only through the idea ledger.
4. The racing-design branch and the shared-folder copies stay as they are. This program never edits them.
