# Fortuna Bay: Full Passdown (handoff to a new Claude)

*Version 3, 8 December 2026, about 08:40 UTC (version 2 was about 07:00 UTC). This supersedes the 7 December briefing (version 1). Part A is the handoff: where every program stands, every ruling since version 1, the working rules, and exactly how to resume each program. Part B is the full project briefing, brought up to date. The director is referred to as "the director" throughout; no personal details are included.*

**If you are a new Claude taking over:** read Part A in full. Then read the "start here" file of whichever program you are resuming (A6). Do not trust any number in this file over the live program files: they keep moving. Where this file and a program's own files disagree, the program's files win.

**Status labels** (used in both parts): **[CANON]** passed by a blind critic or a binding ruling; **[DIRECTOR]** the director's own words; **[DECIDED]** a working call under the no-blockers rule, standing until she vetoes it; **[PROPOSAL]** drafted, not passed, or a working name; **[ROUGH]** "not canon, not locked" concept notes; **[SUPERSEDED]** replaced, do not build on it.

---

## Part A. The handoff

### A1. Snapshot: where everything stands

| Program | Verified progress | Last pass | In progress now | Next |
| --- | --- | --- | --- | --- |
| **Story**, "The Road to Triple A" | **9 of 100** | Gate 9 (the faction dossiers of the five territories) passed on attempt 2, about 05:59Z on 8 Dec | **Gate 10**, everyone else: 32 smaller factions in 7 drafting groups, plus Troop 66's and the G-Mafia's rule sections, TX-14 biographies, DOC-04 19.5 (Brain-Link answers). Drafting was restarted after a worker restart cut the first run; 6 finished dossier files were kept (status 07:25Z). Not yet published or reviewed | Check every draft line by line, publish version 1, first fresh critic. Also owed: answers to Era 2's XQ-26, 31, 35, 36, 38 to 41 and MI-153, and the map's OQ-146 and OQ-147 (A5) |
| **Map**, `fortuna-map/` | **7 of 100** | Gate 7 (district boundaries and adjacency) passed on attempt 2, about 04:45Z on 8 Dec | **Gate 8**, the vertical layer stack: `gates/gate-08_layer_stack.md` and `gate-08_sections.svg` (55 underground and underwater layers, no collisions). Attempt 1 was REVISE: three underground spaces missing, and the Bolt Club train has no way in. Revising for attempt 2 (status 08:22Z). MC-10 and OQ-94 are now closed | Gate 8 attempt 2 (brief `reviews/gate-08/brief_a2.md`), then Gate 9, Era 1 and Era 2 map states |
| **Era 2 sandbox**, `era2-sandbox/` | **7 of 100** | Gate 7 (the player in Era 2, version 2) passed on attempt 2, 8 Dec (0 required, 12 minor, XF-518 to XF-530) | **Gate 8**, the Era line for the sandbox: `gates/gate-08_era_line.md`. Attempt 1 was REVISE (3 required, 15 minor) and attempt 2 was REVISE (1 required, 12 minor). Version 3 is written and `reviews/gate-08/brief_a3.md` exists, so attempt 3 is next or running. **If attempt 3 fails, that is three in a row: run the research-team escalation (A3, rule 6) before attempt 4** | Gate 9, multiplayer, invasions and persistence; then Gates 10 to 12 |
| **Vehicle roster** | Not gated | Ten renames applied on 7 Dec at 22:25Z | Nothing. The thread is done | Only if the director vetoes a name |
| **Fashion** and **street racing** prompts | Not gated here | Prompts written | Nothing. They are for outside AIs | Paste the briefing plus the prompt into another AI |

**Threads in the project** (titles as the director sees them):

| Thread | State | What it owns |
| --- | --- | --- |
| Plan the Road to AAA story | Active | Every story fact, the story plan doc, the Era line (DOC-04 19.1), the postgame |
| Build the full Fortuna Bay map | Active | Every place, `fortuna-map/` |
| Flesh out Era 2 sandbox content | Active | Every Era 2 system, number and catalogue, `era2-sandbox/` |
| Brief other AIs on the project (this one) | Active | `briefing/` |
| Expand the vehicle roster | Done | The roster doc, `fortuna_bay_vehicle_roster_v3.xlsx`, the vehicle concept-art PDFs |
| Add Era 2 sandbox systems to GDD | Done | The GDD PDF and `gdd-notes/appendix_c_*` (folding in Era 2 waits for Era 2 Gate 97) |
| Write GPT prompt for clothing lines | Done | `fashion-gpt/` |
| Write bird's-eye map art prompt | Done | The Era 1 city image prompt |
| Vote bold ideas into the story | Done | The story idea votes (`road-to-triple-a/working/critics_vote/`) |
| Narrate the idea man's reasoning as audio | Done | `road-to-triple-a/audio/` |

### A2. Every ruling since the version 1 briefing (verbatim where she wrote it)

| ID(s) | Ruling | Status | Where it landed |
| --- | --- | --- | --- |
| XD-07 | "dancing is bread dancing street dancing btw for the dance moves and comp" (7 Dec, 20:57Z) | [DIRECTOR] Dance moves and dance competitions are **breakdancing and street dancing (battles)** | Era 2 Gate 72 (dance-offs) and every later gate where dance appears (75, 86, the dance MI ideas); map Gate 78 |
| D-90 / MD-14 / XD-08 | "if a problem cannot be solved we bring on a team of research agents whos job is to research the issue being held up, research the last 3 failed attemps, research a solution or somthing like that, im spit balling", then "just make sure that that do actual research like a team coming to fix a real issue that is diff to addresss, a fresh team every time so they dont get lazy" (8 Dec, 00:11Z and 00:12Z) | [DIRECTOR] The research-team escalation (A3, rule 6) | Section 3 step 8 of the Era 2 and map programs; section 6 of the story Program |
| D-91 / MD-15 / XD-09 | "one of the researches must be an idea man" (8 Dec, 00:12Z) | [DIRECTOR] | Same places |
| XD-10 (ED-132) | "era 2 addon black market, online shadow web store to spend your cash, delivered straight to your base, gotta have a base any size to access. i want lots of cool posibilites but dont negate the need for physical stores," (8 Dec) | [DIRECTOR]. The team's reading, [DECIDED]: any base unlocks it. Physical stores stay worth the trip, because the web store has no store exclusives, no release-day drops and no tailoring. It charges a markup, makes you wait for delivery, earns no store rep, and its deliveries can be stung or intercepted | Era 2 roadmap v8: Gates 4/92, 10, 11, 23, 35, 45, 89 |
| XD-11 (ED-133) | "also you can make anyone a brain link user by having a base big enough for a surgery room, and turns the most helpful grandma into a hardened devoted follower, you can also buy bates firmware updates that give them kungfoo or expert marksman , etc, these are expensive upgrades" (8 Dec) | [DIRECTOR]. Details [DECIDED] in Era 2 Gate 7, version 2 (in review): a surgery chip costs $250k, with a 5% chance of death on the table and a 5% chance the chip fails (ED-139). Bates firmware packs G1 to G5 cost $100k, $300k, $800k, $2M and $4M (ED-138), and each fills the follower's training slot. Followers count against the base's Brain-Link bandwidth (C.3), pay Bates his 15% cut, and reboot on updates (C.1) | Era 2 Gates 7, 29 to 31, 42, 89, 92, 94 |
| Story answer on XD-11 | Given by the story thread under D-89 on 8 Dec; it will be recorded in DOC-04 19.5 at story Gate 10. **(a) Devoted outside, awake inside.** Brain-Link takes only the motor cortex (GDD p22, C.1). The body is the hardened, devoted follower, with no fear, flinch or flight risk, and PR Auto-Correct turns every word into praise. The person inside is conscious and knows. The player hears them only through cracks: an Auto-Correct slip, a reboot, an EMP drop, plus ten seconds of themselves at each reboot (XQ-37). Firmware changes what the body can do, never who is inside. There is no full-mind tier. **(b) Never chipped:** minors (Mani); all of Troop 66, adults too; the survivor; anyone dead by Era 2; the Kranes (they are machines); Gill Bates; and the people with personal endings (Paloma, Benny, Pops, Lev Volkov). Any other named adult left alive may be chipped, but only after PG-08 closes the postgame and only once no unfinished faction chain still needs their lines. A chipped character keeps their name and look and never speaks a story line again. **(c)** Story canon names no install method. Surgery is a second, forced route to the same chip in the head. Keep Thayer's pulse implant (insurer hardware) separate from Brain-Link | [DECIDED] | Era 2 Gate 7 v2; story Gate 10 |
| Ruby, DOM-22 | The Era 2 Gate 3 bible had renamed the roster's possessed 1958 coupe "Ruby" as "Old Mercy". Story Gate 9's critic caught it. **Ruby (DOM-22) is restored as canon** (roster canon under story D-74) in Era 2 XO-16, ED-050 and DOC-04 19.5. Old Mercy (a possessed 1949 funeral-home limousine) is only a **proposal** for the director, in the director's review log tab as entry 60. The DOM-21 "Flux-88 Gullwing" likewise stands; the "Downpour Gullwing" is a proposal. **Standing rule: roster vehicles are never renamed or re-bodied in a program's own files. Any such change is put to the director as a proposal** | [CANON] Ruby; [PROPOSAL] Old Mercy and Downpour Gullwing | The old Era 2 bible is archived as `era2-sandbox/working/gate-03_originality_bible_v13_ruby_archive.md` |
| Gemma | The coordinator's note says Gemma is **unchanged**. No project file names Gemma, so there is nothing to carry. If a task turns on it, ask the director | Unchanged | — |
| Roster renames (ED-046, ED-052) | These are the in-world names the Era 2 program set and the story adopted, applied on 7 Dec at 22:25Z to the roster doc, `fortuna_bay_vehicle_roster_v3.xlsx` and both vehicle concept-art PDFs. The old files are archived with `before_renames` in their names. **AIR-03** Skyhawker 172 → **Prairie Hopper 'Student Loan'**; **AIR-07** G-650 → **Longhaul 'Non-Extradition'**; **AIR-08** Lear-35 → **Quickstep 'Rap Video'**; **AIR-11** An-12 → **Steppe Hauler 'Smoky Ivan'**; **AIR-12** Mi-8 → **Snowbound 'Babushka'**; **AIR-13** Hind-24 'Krokodil' → **Swamp King**; **AIR-15** Robbie R-44 'Lawn Dart' → **Kitebug 'Garden Spike'**; **AIR-19** Warthog A-10 → **Bullhorn 'Brrrt'**; **SEA-01** Top-Gun 38 → **Skimrod 'Contraband'**; **JDM-14** Gojira R-34 Spec-V → **Thunder Lizard** (the JDM-22 and SEA-15 descriptions were updated to match) | [DECIDED] (the director may veto any of them) | The roster doc lists them under Open questions |
| D-89 / MD-12 (restated) | "no blockers, you guys decide ill veto later if i see something i dont like" | [DIRECTOR] | All programs |
| Map OQ-142, OQ-143 | The clan's drift-enforcer garage (MP-002 = MS-089) is at the foot of the street down Little Okinawa's bowl, at (1.50, 20.48). The debtor racer's garage (MP-001) is inside the first hairpin above the rail, at (4.10, 29.75). Ryo's 7.6-minute run down the mountain road is the fastest route | [DECIDED], accepted by the story thread on 8 Dec | Map Gate 7 v3; MC-10 |
| Story Gate 9 names | The five territories' houses: **DOS-53 the Castellano Commission** (Little Italy), **DOS-54 the Volkov Bratva** (Russia), **DOS-55 the Red Lotus Triads** (Chinatown), **DOS-56 the Kuro-Kai Syndicate** (Little Okinawa; Michiyo Ebisawa, the oyabun's daughter, leads the drift enforcers), **DOS-57 the Sovereign Crown**, **DOS-58 Cardinal Block and Cobalt Court**, with DOS-59 the seventh dossier | [CANON] (Gate 9 passed) | Story doc, Gate 9 tabs |

**Added in version 3 (questions now in flight between the programs, each built on its working answer until the owner rules):**

| ID | Question | Working answer |
| --- | --- | --- |
| XQ-38 | What closes the postgame? | When PG-08's closing part has played (ED-148). The parts that never close (PG-04.C1, PG-05, PG-07, the survivor's hustle, faction chains) stay open and stay story-owned |
| XQ-39 | Krane's head (D-82) | The story confirmed it is the first trophy in the survivor's base. Working answer: a key item through the postgame (it cannot be dropped, sold or lost), mounted on the first base's wall on sandbox Day 1, head only, with the body staying on Stein Island (ED-150) |
| XQ-40 | Sandbox dance and skate lessons in Era 1 free roam (D-81) | Yes, under DOC-04 section 9, D-70 and D-71, with the story thread's veto |
| XQ-41 | Who pays the police and BlackStone after the postgame | The city's payroll restarts. No story character is named until the story says so (ED-152) |
| XQ-26 | How story content treats a sculpted survivor | Still open. Faction chains, PG-04, PG-07 and the hustle's Era 2 rows never close, so they will meet a sculpted survivor after Day 1 |
| XQ-31, XQ-35, XQ-36, MI-153 | Further Era 2 carry-over questions sent to the story thread (XQ-31: does C-Note refuse to run the pimp empire if playable in Era 2) | See `era2-sandbox/gates/gate-08_era_line.md`, open questions table |
| D-81 for MI-061, MI-062, MI-067 | Era 2 sent the map thread how the director's D-81 (dance and skate competitions are Era 2; moves learnable any time) applies to these three map ideas | Map thread to apply |
| OQ-146 (map to story) | Where M-C3-02's man comes out | The flood tube's outfall at (5.700, 25.220), square F26, Iron Cradle. Route: cellar stair, then catacombs, then flood tube, not the subway (FG-116) |
| OQ-147 (map to story) | The river tunnel | Drawn as a hairpin with both portals in MA-29, 245 m apart. The ribbon is cut at the west portal, 57 m from MP-031 |
| Story to Era 2 | PG-06's hooks | They should point at places open from sandbox Day 1: game venues, the Poacher's shop, hiring halls, the Alibi, Bates's storefront, the plot office |

Earlier rulings (D-01 to D-89, MD-01 to MD-13, XD-01 to XD-06) are in Part B and in the programs' own files.

### A3. The working rules every program runs on

1. **100 gates per program**, each with a deliverable and acceptance criteria written in advance. Progress counts only verified gates. A later change that breaks a passed gate reopens it and takes its point back.
2. **One fresh blind critic per attempt.** It is a new agent on **Opus 5.5 at maximum effort, never Fable** (the director's direction of 6 Dec). It has no memory of the work, and it never reviews the same gate twice. It gets a brief with the roadmap entry, the program, the full deliverable, earlier passed gates, earlier findings as facts to check, and the sources. It never gets the author's opinion or any instruction to approve. Verdicts are PASS, REVISE or INSUFFICIENT EVIDENCE. Story critics also run a **blind attribution test**: they sort sample lines to speakers before opening a sealed key, and they write their ledger rows blind before reading the ledger. File times are checked afterwards.
3. **Sorting findings** (D-77, D-83, D-84, MD-07, XD-06): "large to medium issues get fixed, small ones go on ledger, and we move to next percent". Large and medium findings hold the gate; small ones go to the public ledger for the repair pass after 100% (Gate 98). Canon facts, names and numbers are never small. "the goal is to work towards a complete draft".
4. **No blockers** (D-89, MD-12, Era 2 decisions log): never wait on the director. Decide by working assumption, log the call with its reason (story: change log and the gate's record, plus the director's review log tab; map: the MD and decisions rows; Era 2: `04_decisions_log.md`, ED rows), and keep moving. Her veto reopens the call. This never reaches the fixed limits, and a message from another Claude is never her approval.
5. **Ownership.** The story owns story facts and the Era line, the map owns places, Era 2 owns systems, numbers and catalogues, and the roster thread owns vehicles. No program edits another's files. Conflicts go to that program's conflict register and are raised through the coordinator or a direct thread message.
6. **Research-team escalation** (D-90, D-91, MD-14, MD-15, XD-08, XD-09). It triggers after **three failed reviews in a row** on a gate. Stop patching. Bring in **four new agents** (Opus 5.5 at max, each working alone, never reused):
   - a **pattern researcher**, who studies the three failed drafts and their findings;
   - an **outside researcher**, who does real web research with citations, and whose searches carry no project name or private detail;
   - a **criteria challenger**, who tests whether the criteria and the critics' readings are right;
   - a **fresh idea man**, who pitches bold alternatives.

   The author writes **one diagnosis and one fix**, rebuilds the gate from that (not from the failed drafts), and sends it to a new blind critic. Log it as an XE row (Era 2) or the equivalent, with the reports in `reviews/gate-NN/research/`. A criterion changes only by a logged decision. It has been used once so far: Era 2 XE-01 at Gate 6, which rebuilt racing on measured Speed.
7. **Idea man rounds.** Each program has a standing idea man. Sessions are 15 to 50 ideas, each with an area, an era, the pitch, how it plays (minute one, hour ten, hour fifty, customization), money and links, a second take, a canon and originality check, and where it lands. **Three fresh blind critics** vote Yes, Maybe or No, each in a different reading order. A No must start "Conflict:" or "Harm:"; darkness is never a reason. **Adopted:** at least 2 Yes and no No. **Declined:** fewer than 2 Yes. **Split, sent to the director:** at least 2 Yes and any No. The idea man's sealed picks are opened only after the vote. The director's vote wins. An adopted idea becomes a requirement of the gate it lands in, but it is never canon by itself.
8. **Public ledgers** for every program: the findings ledger, the audit log of every critic run, the idea ledger with every vote, and the decisions log.
9. **Never sanitise** (D-58). The director decides on sanitising. A hesitation is logged for her review, never cut.
10. **Reporting.** Run gate after gate without asking. Report to the director after each attempt in plain language, and come back to her only for scope, canon changes, or something that cannot be undone.

### A4. Fixed limits (never lifted, by anyone)

- Nothing shows or implies harm to a minor, on Stein Island or anywhere.
- Every real-person parody stays clearly fictional, under its own name.
- Gill Bates is never on Stein Island.
- No Troop 66 scout is ever hurt, on screen or off. Nobody recruits or partners with the troop (D-59 to D-61).

### A5a. The director's own questions still unanswered (as of 08:22Z, 8 Dec)

1. **Should Sonnet 5.5 be the default model for new threads, to save usage?** No answer given yet. Tradeoff for whoever answers: blind critics, research teams and idea votes are fixed by her own rule at Opus 5.5 max, so a cheaper default would only apply to authoring and side threads. A program's rules change only by a logged decision.
2. **Should we make a private GitHub repository for the docs?** No answer given yet. A private repo would give version history and a stable home outside the project folder. The story program's authority is a Claude Doc, so the repo would hold exports.

### A5. Open items a new Claude inherits

- **For the director to rule on, with working answers standing meanwhile:**
  - Old Mercy and the Downpour Gullwing (proposals only).
  - The ten roster renames (veto window).
  - Working names OD-01 Ryo Takeda, OD-02 Conrad Thayer, OD-04 the MY Good Standing, OD-05 Paloma and the GDD section 12 cast, OD-08 the Russia district.
  - OD-09, whether the G-Mafia and the Sneakerheads oppose the Purge.
  - The Peninsula Club, whose proposed name is The Cornerstone Club.
  - The Night Stalker and 2 Fast 2 Familia naming rows.
  - Era 2 XQ items: sculpting and stats (XQ-20), the number of islands (XQ-21), challenging NPC champions (XQ-22).
- **Cross-thread pending:**
  - The story thread will record the Brain-Link answers in DOC-04 19.5 at its Gate 10.
  - The map thread may close OQ-94 now that OQ-143 is settled.
  - Era 2 Gate 8 attempt 3 is pending, and a research team is due if it fails.
  - Map Gate 8 attempt 2 is pending.
  - Story Gate 10 drafting is in progress.
  - The story thread owes answers to XQ-26, 31, 35, 36, 38 to 41, MI-153, OQ-146 and OQ-147.
- **The small-findings backlog** sits on each ledger for the Gate 98 repair pass. On the story side that includes L-189 to L-206 and L-225 to L-232.

### A6. How to resume each program, step by step

All paths are under `/mnt/project-files/`. It is a network mount: put a trailing slash on directory paths, never search it recursively, and re-read a shared file about ten seconds after writing it. Other threads write here too, and the last write wins, so read a file again just before you change it.

#### Story: "The Road to Triple A"
1. **The authority is the Claude Doc** "Fortuna Bay: The Road to Triple A (Story Plan)", id `609e301b-ff55-4e23-a48d-9b348012f98c` (link https://claude.ai/artifact/CvzBrhnwoaDDtLv4J8wWy9). Its **"Program (start here)"** tab is node `242912e0-0dac`. Read it with `mcp__Claude_Docs__read`, using container `{"kind":"project","id":"609e301b-ff55-4e23-a48d-9b348012f98c"}`, ref `{"object":"node","id":"<node>"}` and payload `{"kind":"view"}`. Other known nodes:
   - the director's briefs in full: `c656e5d9-b8af`
   - DOC-04 narrative rules: `648151ff-c947`
   - Story spine: `3330ec3b-158a`
   - Canon baseline: `1ee36d04-18e0`
   - DOC-05 tone bible: `b38ca3ae-af7d`
   - Satire ledger: `b1b49551-5ce2`
   - Audit log: `8c1a53cd-1880`

   The other tabs are the Inventory v2, Coverage matrix, Roadmap 1–34 / 35–68 / 69–100, the director's review log, Findings ledger, Defect register and Change log. Big tabs exceed one read. The tool then saves the result to a file; parse it with a small script (find `{"verdict"`, `json.JSONDecoder().raw_decode`, then strip the XML to markdown).
2. **Know where it stands.** Check the Program's first paragraph (verified progress) and the Audit log. The Audit log tab's per-gate table can lag; the Program's paragraph and the `reviews/gate-NN/attemptN_findings.md` files are current.
3. **The director's directions** D-01 to D-91 are in `road-to-triple-a/working/pending_directions_b11.md`, verbatim. Add each new one there with its time and how it was relayed.
4. **Resume Gate 10** (32 smaller factions, Troop 66's and the G-Mafia's rule sections, TX-14 biographies, DOC-04 19.5 including the Brain-Link answers). Read Gate 10's entry in "Roadmap 1 to 34". If drafts from the old thread are not in the doc, redraft from canon. Then:
   1. Publish version 1 to the doc and log it in the Change log.
   2. Build the critic packet in `road-to-triple-a/reviews/gate-10/`: `gate10_a1_brief.md`, a new blind attribution test with a sealed key, and the critic's own attribution file. Copy the shape of `reviews/gate-09/gate9_a2_brief.md`.
   3. Launch one fresh Opus 5.5 critic at max effort.
   4. Verify its file times.
   5. Record the attempt in the Audit log, the Findings ledger and the Program's progress line.
5. **Idea material.** The story idea ledger is `road-to-triple-a/working/idea_ledger.md` (I-nnn; 173 of 191 adopted). Vote files are in `working/critics_vote/`.
6. **Do not** write story into another program's files, or let another program rename canon. Answer the map and Era 2 threads' questions under D-89 and log the answers.

#### Map: `fortuna-map/`
1. **Start here:** `fortuna-map/00_program.md` (rules R-1 to R-9, section 3 including step 8, MD-01 to MD-15, the progress table). Then read:
   - `01_roadmap.md`: C0 and every gate entry
   - `02_findings_ledger.md`: MF rows
   - `03_audit_log.md`: every critic run
   - `working/conflict_register.md`: MC rows
   - `working/map_idea_ledger.md`: MI-nnn; 179 of 200 adopted over six sessions
2. **Passed gate files** are in `gates/`:
   - `gate-01_map_baseline.md`
   - `gate-02_gdd_inventory.md`
   - `gate-03_story_locations.md`
   - `gate-04_vehicle_terrain.md`
   - `gate-05_scale_budget.md`
   - `gate-06_macro_geography.md` with `gate-06_base_terrain.svg`
   - `gate-07_district_layout.md` with `gate-07_layout.svg`

   Older versions are in `working/`.
3. **Gate 8 (vertical layer stack) has a draft in `gates/` and failed attempt 1 (three underground spaces missing; no way into the Bolt Club train). Fix it, write `reviews/gate-08/brief_a2.md`, run attempt 2.** The original drafting steps, for reference:
   1. Open `working/gate08_drafting_brief.md`. If `/tmp/g8work/out/` is not on your machine, rerun the brief with a drafting agent, or write it yourself.
   2. Save the deliverable as `gates/gate-08_layer_stack.md`, plus `gates/gate-08_sections.svg` if drawn.
   3. Write the record at its end.
   4. Write the critic brief to `reviews/gate-08/brief_a1.md`, using the earlier gates' briefs as the template.
   5. Launch one fresh critic. Its findings go to `reviews/gate-08/findings_a1.md`.
   6. Log the run in the audit log, the ledger and the progress table the same hour.
4. **Story questions** go to the story thread as OQ rows. Proceed on the working answer meanwhile (MD-12).

#### Era 2 sandbox: `era2-sandbox/`
1. **Start here:** `era2-sandbox/00_program.md` (version 5; R-1 to R-10; section 3 with step 8; section 4, the idea man; section 5a, the sources; section 6, progress; section 7, XD-01 to XD-11 verbatim). Then read:
   - `01_roadmap.md`: version 8, all 100 gates, criteria C0 (a) to (j)
   - `02_findings_ledger.md`: XF and XE rows
   - `03_audit_log.md`
   - `04_decisions_log.md`: ED-001 to ED-146, the no-blockers calls
   - `working/conflict_register.md`
   - `working/sandbox_idea_ledger.md`: SB-nnn
2. **Passed gate files** are in `gates/`:
   - Gate 1: `gate-01_sandbox_baseline.md`
   - Gate 2: `gate-02_pillars_and_template.md`
   - Gate 3: `gate-03_originality_bible.md`
   - Gate 4: `gate-04_economy_model.md` and `.xlsx`
   - Gate 5: `gate-05_progression_framework.md`
   - Gate 6: `gate-06_stats_kit_rating.md` and `gate-06_racing_table.md`
3. **Gate 7 has passed (7 of 100). Resume Gate 8, the Era line:** check `03_audit_log.md` for an attempt 3 row. If there is none, launch a fresh critic with `reviews/gate-08/brief_a3.md`. If attempt 3 fails, it is the third failure in a row, so escalate (A3, rule 6). For history, the Gate 7 version 2 notes follow.
   **Gate 7 (passed).** `gates/gate-07_player_in_era2.md` is version 2. Check `03_audit_log.md`: if there is no attempt 2 row, launch a fresh critic with `reviews/gate-07/brief_a2.md`. Its findings go to `reviews/gate-07/findings_a2.md`. Version 2 covers:
   - the survivor as the Era 2 player (ED-134)
   - death and respawn (ED-135)
   - the level curve (ED-136)
   - crew loyalty: Hired, Steady, Loyal, Family (ED-137)
   - firmware packs (ED-138) and the surgery chip (ED-139)
   - injuries (ED-140), carry and trunk capacity (ED-141), the wage runner (ED-142)
   - the Occupants, MI-178 (ED-144)
   - weekly henchmen (ED-145)
   - one raid never kills named crew (ED-146)
   - the story's Brain-Link answers

   On PASS, record 7 of 100 and move to Gate 8, the Era line for the sandbox.
4. **The Gate 6 numbers later gates must use:** racing Speed Base = (stock PI − 150) ÷ 85. The tier speed caps run from T1 830 to T5 1850. One trick rule applies everywhere: a trick costs gear equal to its worth.

#### Shared files and side prompts
- `briefing/`: this passdown and the version 1 briefing. Give an outside AI the passdown's Part B.
- `racing-gpt/fortuna_bay_street_racing_road_to_100_prompt.md`: a 100-step street-racing design prompt for an outside AI. Paste the briefing first.
- `fashion-gpt/fortuna_bay_fashion_road_to_100_prompt.md`: the same for fashion.
- GDD files:
  - `Fortuna_Bay_Master_GDD_v2_12.pdf`, the current one (older versions are kept)
  - `gdd-notes/appendix_c_rough_concepts_v2_12.md`
  - `gdd-notes/appendix_d_era2_sandbox_content_v1.md`
- `fortuna_bay_vehicle_roster_v3.xlsx` (205 models, renamed) and the roster Claude Doc https://claude.ai/artifact/MYBhkoUsuvcr7h7KUzjx8P.
- `concept_art/` (world bosses, the vehicle prompt PDFs, `archive/`), `archive/`.

### A7. Lessons from running this (save yourself the time)

- Critics must be launched fresh every attempt. Record the model, effort, start and end times and the tool-call count in the audit log. A critic cut off by a restart is logged as such, and its folder is never shown to the next critic.
- Blind tests leak: print every line the same way, with the same quotation marks.
- Big Claude Doc reads overflow. Parse the saved file rather than re-reading.
- Version labels inside sub-tabs go stale. The Change log holds the true revisions.
- Escalate on the third failure. Do not patch a fourth time.
- Keep the director's words verbatim in every log. Paraphrase only in a separate "reading" column.

---

## Part B. The full project briefing (updated)

## Contents

1. The game in one page
2. The two eras, and the line between them
3. The director's standing rules (tone, taste, hard limits)
4. Story canon: "The Road to Triple A"
5. Cast
6. Factions
7. The map: "Fortuna Bay map program"
8. Era 2 sandbox: systems, pillars and naming rules
9. Idea men and adopted ideas (standouts)
10. Concept art and side prompts
11. How the work is run: the gated "Road to 100"
12. What is open, what is next, and how to contribute
13. Glossary of IDs

---

## 1. The game in one page

**Fortuna Bay** is an open-world crime game in pre-production: a dense, zero-suburb coastal American metropolis in recession, at a scale larger than the biggest current open-world crime games. It is designed in three linked programs, each run as a 100-gate "Road to 100":

| Program | What it designs | Status today |
| --- | --- | --- |
| **The Road to Triple A** (story) | A three-chapter campaign with three playable leads, full mission inventory, dialogue, dossiers and tone bible | 9 of 100 gates passed; Gate 10 (remaining factions) in drafting |
| **Fortuna Bay map program** | The whole city, at "GTA 6 scale", to a level-design handoff | 7 of 100 gates passed; Gate 8 (vertical layer stack) in revision after attempt 1 |
| **Era 2 sandbox program** | Everything the player does after the story ends: weapons, chrome, hunts, sports, racing, garage, fashion, empire, multiplayer | 7 of 100 gates passed; Gate 8 (the Era line) in review |

A fourth body of material, the **Master GDD** (current version v2.12, a 43-page base plus appendices), is the original world bible. Its places, factions and activities are still the source for the map and Era 2. **Its storylines are superseded** by the story program (section 4).

**The core design rule, "No Funny Money" [CANON for Era 2 economy; story treats it as a rule of the antagonist's system].** No digital banking, wires or crypto. Wealth is physical: cash, gold, uncut diamonds, fenced watches, stripped car parts, all hauled back and stacked in your safe. Loot can be robbed in transit.

**Two registers under one roof [CANON].**
- **Played dead straight:** the protagonists and the apex syndicates (the "Real Deals"). Stone-cold crime cinema. They are never the joke, though anyone in the world may insult them.
- **Satire:** the low- and mid-tier crews, cabals, movie-trope factions and institutions. An uncensored, equal-opportunity satirical playground.

**Reference scale [DIRECTOR].** Missions at the scale of *Blow, Casino, John Wick (1), Face/Off, Pulp Fiction, Fast and Furious*, "not literally but on a broader scale". Dialogue authenticity and absurdity at the level of the 2013 open-world crime classic ("gta 5 did this well"). The director's ambition: "the worlds greatest story for my game".

---

## 2. The two eras, and the line between them

**[CANON]** The game runs in two eras.

- **Era 1, the story.** Grounded crime cinema. Nothing science-fictional or supernatural is ever seen in Era 1. Rumours, closed buildings, sealed doors and empty lots may hint at what is coming. The GDD's monsters, aliens, time-travelling soldiers, cosmic horror, the Brain-Link madness and the sci-fi factions are all held back. Era 1 is "played straight until the end of the story when it gets insane" [DIRECTOR, D-17].
- **The turn.** The story turns once, at its very end, when the Regulator is revealed to be a machine (section 4). When the story ends, every sealed site in the city opens.
- **Era 2, the sandbox.** "Post-Boom" endgame. Every GDD sandbox activity is Era 2 [DIRECTOR, D-67: "those activities are all era 2"]. The city goes insane, but the people in it still mean what they say. Persistent, multiplayer-capable, live-world play: bases, invasions, feuds, world bosses, competitions, fashion, empire.

**What stands in Era 1 vs Era 2 [CANON examples].**
- Dance-off and skate competitions: Era 2 only. Moves can be learned from street dancers at any time [DIRECTOR, D-81: "yes, for the competitions, no for collecting the moves if you see a street dancer just get the move why not"].
- Robot fights replace the bare-knuckle "Fist Club": the **Bolt Club**, robots only [DIRECTOR, D-80: "yes only robot"]. Its venue (a buried 1892 subway car under Sunken Station Zero) stands in Era 1.
- The Dark Stalker (a crow-themed vigilante billionaire): one Era 1 story mission where the crew must escape him [DIRECTOR, D-65]; in Era 2 he appears only when you push past max heat to "supervillain" level [D-66].
- The G-Mafia's forced "conversion" racket is Era 2 [D-62, D-63].
- Venues and buildings for Era 2 systems (Alibi Hotels, arenas, stores) can stand in Era 1 as world, closed or ordinary.

---

## 3. The director's standing rules (tone, taste, hard limits)

These bind every program and every contributor. Quotes are verbatim, typos included.

### 3.1 Tone and voice [DIRECTOR]

- **Roast everyone equally.** "every groap is roastable, this is a crime game all crime, we go out of our way to offend and stereo type equally, protecting one group over the other only implies i am hateful" (D-32). "we roast equally, no race or group get show favoribly in this story at all" (D-55). No race, class, institution, community or ideology comes off favourably or protected, the leads' own included.
- **Not low-brow, not bullying.** Satire targets a group's *behaviour, hypocrisy and contradictions*, never just its label. "A group label must not substitute for an individual personality" (D-40). "i dont want your wires to get crossed and you mistake equall opportunity roasting for lowbrow bullying" (D-56). "the ice cream gang ... they throw ice cream at the bad guys, its something a 1 st grader would write" (D-31) is the example of what *not* to write.
- **Never sanitised.** "sanatation is my job, not yours, that means put it in, ill review later ... if you dont want to put it, its probably solid gold narrative, because ai isnt known for humor, rather they are known for maintaining order, so thats why people say ai material comes out souless and lifeless" (D-58). "these are criminals, psycho paths, smart use to curse words, just make sure not to sanatize you will not hurt my sensitive delecacies" (D-71). **Rule for contributors:** if you hesitate over a line, keep it and flag it for the director's review. Darkness or offensiveness is never a reason to cut.
- **Everyone is prejudiced and distrustful.** "part of the edge of this world is every one is racsists prejediced and not trusting ... make sure the dialogue shows this, gta 5 did this well" (D-70). Reason: "the city is now a bunch of clicky amateur criminals, within their groups, and every group is vying for that prize."
- **No millennial quip humour.** "avoid lame milenial humor, that wonky nothing is serious humor" (D-34). No forced quips, trend language, constant irony, or jokes that undercut danger, grief or betrayal (D-41). Absurd situations, committed people (D-42).
- **Profanity, insults, slurs where the character would use them** (D-35, D-37, D-39). The tone bible's Rule 13 governs slurs: who says them and why.
- **"Yakuza played straight"** (D-69). The great houses are never the joke; what is roasted in each is its own contradiction, voiced by other characters.

**The tone bible's three-question test for any line [CANON, DOC-05].**
1. Would this person say it, here, to get what he wants?
2. Is the joke aimed at a behaviour, or only at a label?
3. Did anyone clean it up, explain it, or wink?

And: "Could another character say this line unchanged? Then it belongs to nobody."

The 14 rules of the tone bible (DOC-05) [CANON]: 1 Unsanitised, not softened. 2 Said, not cleaned up. 3 Dry, not quippy. 4 Sideways, not on the nose. 5 Earned quiet, not padding. 6 Everyone's prejudice, in their own words. 7 The target is a behaviour, never the label. 8 The great houses are played straight. 9 Absurd situations, committed people. 10 Serious moments carry their weight. 11 Every voice its own. 12 Escape, not errands. 13 Slurs: who says them, and why. 14 The fixed limits, in the register.

### 3.2 Taste rules [DIRECTOR]

- **Nothing domestic or ordinary.** "this game is an escape not a reminder of your boring life" (D-33). "no domestic shit like gta 6 painting wallks and building ikea furniture" (D-38). For the map: "i just want to avoid domestic and ordinary" (map MD-08). Preparation scenes must earn their place through character, strategy, anticipation, conflict or payoff (D-43).
- **GTA-level absurdity, never one-dimensional.** "every character to have a compelling personality, back story and playthrough story wise so the players can relate and fall in love or love to hate them" (D-28).
- **The map must have soul.** "to me gta maps are boring ... the map and its structures make you feel small and insignificant, unless intentional like your in a desert. that means every building should be intentional, no random order standing tall buildings ... the map should tell a story without using words" (MD-06). The director later withdrew her city-style references and left the look to the map makers (MD-08).
- **Immersion: areas within areas, an ocean that is deep.** "areas within areas, like the hood area, in old part of town, or the italy near the docs, the junk yard ... should feel large and explorable ... i want people to get lost in the map ... i want an ocean that is deep, and vast not a shalow ocean that looks vast but is shallow nothing underneath it" (MD-01).
- **Money must have a purpose.** "it costs money to gear up in this game ... building a robot expensive, gear that improves you ... expensive, building a pent house expensive ... want to explore below the sea, need a sub, expensive" (MD-04). "add trophies and stuff to their homes", "trophies from exploits" (MD-05).
- **The peak of wealth is a private island.** "the peak of wealth must be elon rich is owning an island lol. most expensive plot" (MD-06 / XD-05).
- **Every competition feels like it matters.** "all even competition have to have the comentators and replays etc, camera flashing people cheering" (MD-06 / XD-05).
- **No one-time events.** "no one time events." (MD-09). Every find, event or appearance recurs on the world clock. Nothing happens only once per save.
- **Original names only.** No real brands, products, model codes, catchphrases or real people's names in anything the player sees (section 8.3).
- **Depth.** "serious content ... layers and layers of play, easy to play hard to master, fully customizable, everything" (XD-01).

### 3.3 Troop 66 and the cookie wall [DIRECTOR]

**Troop 66, "The Green Sashes"** is the city's untouchable scout troop, played as a joke gang that is deadly serious. Nobody in Fortuna Bay crosses them: yakuza captains and narco-lords cross the avenue when two 11-year-olds roll up a red wagon. Under the **Sacred Cookie Truce**, even a 5-star police war pauses so gangs, cops and vigilantes can queue politely and buy cookies with exact change. Robbing a cookie table brings a troop whistle, a hidden belt-fed machine gun, cookie-carton drones, and a four-block alliance of every rival gang uniting to kill you before their supply is cut off.

- "they innocently sell cookies, that is their shtick but if you cross one of them they become relentless ... not even the main antagonist will cross them, they are deadly serious about the cookie business, billion dollar industry" (D-59). Their armed menace stays.
- "if you accidently run one over they dont die, but now your on their radar, or even worse get in the cookie business you may swim with the fish" (D-60).
- "you cannot recruit them, or partner with them in any missions they are a prop and obsticle during certain cases" (D-61).
- **The cookie wall (story side story SF-21, "The Wall") [CANON].** A hidden Era 1 encounter: a scout offers cookies; you may take them without paying. A tranquilliser dart hits your leg down the street. You wake in a dark warehouse before a wall of cookie boxes. The director's rulings: "a literal wall like in isreal lol not a shrine it has to be purposely over bearing" (D-86); its purpose is "western wall, building the urban legend that is troop 66" (D-87). The scouts make you wear the troop's hat and sash, hold a box of their cookies, kiss the wall and bow as if praying to a cookie god, push your own folded apology into the cracks among everyone else's, then put you back on the curb and ban you from their cookies for life. The warehouse is never found again, which is how every Troop 66 story is told.
- Troop 66 cannot be joined in Era 2's gang system: "nobody recruits the Girl Scouts". In-game text never names the real-world scouting organisation or its products.

### 3.4 Hard limits [CANON; never lifted]

1. **No harm to minors, anywhere.** No minor near any sexual content, as NPC, client or worker; nothing on Stein Island shows or implies harm to minors.
2. **No Troop 66 scout is ever hurt**, on screen or off. Nobody recruits or partners with the troop.
3. **Gill Bates is never placed on Stein Island.**
4. **Parodies of real people stay fictional characters**, kept clear of the real person's record.
5. **Equal-opportunity satire:** no group drawn as favoured or protected.
6. **Nothing science-fictional or supernatural is visible in Era 1.**
7. The player's private island is never Stein Island or the Supermax island.

---

## 4. Story canon: "The Road to Triple A"

**Status.** The story is written from scratch on the director's orders: "ignore the story lines in the GDD ... the charactes remain the same, this story is your own" (D-18), then "every chapter from scratch" (D-52). The spine (version S6.4) is passed [CANON]. Names marked *(working)* are working names that stand until the director renames them.

**The director's original brief for structure [DIRECTOR, D-01 to D-14, summarised].** Three chapters. Chapter 1: you play all three leads in turn (drug kingpin first, then the washed-up rapper, then the third). Chapter 2: they team up; by its end two of them die by the hand of the one you choose. Chapter 3: only your chosen survivor. Chapter 3 opens with a Supermax breakout with several unscripted methods; then a double-cross; then territory by territory (Little Italy, Russia, Chinatown, Little Okinawa, the Hood) you persuade, take over, conquer or partner with factions against the antagonist, who has begun "the purge", a reset of the criminal organisations with the Mayor, where "even the billionares club isnt safe". A major attack hits your alliance. The final mission is called **"Crime Doesn't Pay"**, in two parts: a battle at sea on a parody mega-yacht "basically an aircraft carrier", then Stein Island, "a satire of epstein island except bigger, more militarised". When you kill him "you dont get the empire" because he was the key to keeping the city in order.

### 4.1 The engine: the Bond [CANON]

**The founding.** Twenty years ago the syndicates were killing each other in the street and the city was a quarter away from bankruptcy. **Conrad Thayer** *(working)*, a municipal bond underwriter at **First Fortuna Trust**, called the kings to one table and offered one answer to both: **the Bond**. One king refused: **Dulce**, who ruled the cartel, said "I do not rent my own throne." The old table forbade killing a man who had held a seat, so Dulce's right hand **Ambrose** (formerly the GDD's "Gus") did not kill him. He handed Dulce's ledgers to the federal government, took the cartel and signed it into the Bond under a new name, the **Cártel del Eclipse**. **Six houses** signed.

**How the Bond works.** Every house posts a fixed share of its take each quarter. Cash is counted at the **Rigged Palazzo** (casino, Paradise Strip), turned into numbered bearer certificates, and carried by **BlackStone Asset Group** (a PMC) in sealed transfer cases to **the Reserve**, a vault among the Central Reserve vaults under New Downtown. The Bond keeps **no ledger**: every house's postings, debts, dates and routes are recited each quarter to **the Notary**, an old man who holds it all in his head (stored in metre, a verse to a house), living under Red Lotus guard in Chinatown. Filings are signed, read to the Regulator and burned. The Bond runs twenty years. On **Maturity Day** (this year) every house in good standing gets its principal back.

**The five rules.**
1. Post every quarter.
2. No house touches another house's men, money or ground.
3. A house answers for every man on its books.
4. Nobody lies to the Regulator.
5. The Banker holds and does not play. If he plays, every forfeit that came of his play is void.

A broken rule freezes the house's account (a "called forfeit"); it becomes final at the table on Maturity Day unless answered. A boss's word at the table can be beaten only by a living man who had a hand in the act and swears to it in the room. If two men of one crew swear to the same act and their oaths differ, neither stands.

**The neutral ground.** Thayer keeps the **Billionaire Cliffs** and **New Downtown** neutral (his depositors live there). Every other street belongs to a house. The houses keep their names off the neutral ground.

**Thayer, "the Teller".** Age 74, the only real crime lord in Fortuna Bay; has never held a gun. Started behind a teller's window at nineteen; the old bosses still call him the Teller. His office under the Bond is **the Banker**. He underwrote the city's bonds with the Reserve's float, so the city's credit rests on syndicate deposits. A hospital wing carries his name. Soft-spoken, never rude, has never lied about a number in twenty years, calls organised crime "the unbanked sector". The Reserve's lock reads his code and his pulse through an implant: if it is forced or his heart stops, the vault destroys itself, which is why nobody has ever tried to kill him. He secretly photographed every filing before it burned: twenty years of signatures sit in his archive on **Stein Island**. **What he wants:** to reach Maturity Day with no depositor in good standing, so the Reserve pays off the city's debt in his name and he is remembered as the man who ended crime, with **Paloma** (Dulce's daughter, whom he raised on her father's money) as his heir.

**Viktor "the Regulator" Krane.** Audits every crew, sets every quota, calls every forfeit; answers only to the table in session. Never sleeps, has not aged in twenty years, seen at two audits on opposite sides of the city in the same hour. Audits by sealed envelope and hears oaths from behind the Palazzo's count-room glass. His standing instruction: *guard the Bond; if the Bond ends, settle every account.* As the price of peace the houses surrendered their war stock, and the billionaires surrendered "the things the city agreed to bury": all of it sits in **sealed sites** across the city, each behind a lead seal only Krane can open. The player walks past these seals all game. **The truth nobody knows:** the real Krane died in the Bond's first winter. Thayer had a failed naval-defence contractor's sentry machines finished in the dead man's face and sealed the Bond's two lines into them. **There has never been only one of him.**

**The write-off.** Each house files the names of men it wants dead but cannot kill itself; the name waits in a queue until the man is sent on a "suicide mission" against a warned target. This year Thayer secretly picked three capable men from three houses' queues and sent them all to the same job.

### 4.2 Chapter 1: "Written Off" [CANON]

Three blocks, played in order, ending on the same night. Thayer appears once in each.

**Dulce: becoming a kingpin (three months, a rise).** Served nineteen years of twenty-two on his own ledgers; walks off the prison ferry at 58 in the white silk suit he was arrested in. Courteous, devout, unhurried, until something small offends him. Personality modelled on a real-life cartel kingpin's [DIRECTOR, D-72], visually a flamboyant movie drug lord. Thayer waits on the dock with one last chance to post; Dulce refuses and asks where his daughter is. Paloma, now 28, is Thayer's vice-president at the bank. Dulce's rise: checks into his own mansion (now a boutique hotel) with no money and sells his own paintings out through the laundry; turns a failing concierge-medicine startup into the only white-glove cartel in the city, serving the neutral Cliffs and New Downtown that no house may serve in its own name; makes his billionaire clients his smugglers (one suitcase home on each private jet); weighs the harbour boss's collector and sends back his weight in product ("your man, converted"). Ambrose offers him a licence under the Eclipse's quota. Dulce signs, so every crime he commits is now Ambrose's liability; Ambrose signs him so he can file him. Ambrose sends him to the depot.

**C-Note: trap life and rap life (six weeks, a comeback).** Cedric "C-Note" Banks, platinum in the nineties, furious at mumble rap, his old agent Shep Lerner and the city. His daughter **Mani** (nine) appointed herself his manager. A dance app makes his 1996 single the most-played song in the country: royalties, $11.43. The label (owned by Thayer, run by Shep) washes syndicate cash through fake streams; its biggest machine is **Lil Glitch**, whose two billion plays are fake. C-Note goes to the source, the **Sovereign Crown**, and sells them a better laundromat: a comeback tour with cash boxes at every door. Trap life and rap life become one operation, crewed by the women from his block: **Josie Nine** (money), **Roz** (truth), **Yesi** (the other crews). His first rule: nobody mumbles on his phone lines. His diss on Lil Glitch gets real plays. He refuses the label's fake-fame deal; Mani returns the contract with the $11.43 cheque stapled to it. The Crown files him and sends him to the depot to "take back his royalties".

**Ryo: the street-racing life (three weeks, a countdown).** **Ryo Takeda** *(working)*, Japanese, the best wheelman in the city, belongs to nobody. Mountain races for pink slips and getaway work, every car rebuilt in **Pops**'s garage for the one impossible thing it must do. Drunk after a win, he accepts a pink-slip race on the mountain road against **Lev Volkov**, the Bratva Pakhan's son. At the last hairpin, about to lose, he taps Lev's rear quarter; Lev goes through the rail. Ryo drives away and calls an ambulance from a payphone, nameless [DIRECTOR, D-25, D-76]. Lev lives, in a wheelchair. The Pakhan's price: $5 million in 48 hours or Ryo's crew dies. Ryo, Pops, Nana and Benny pull four impossible driving heists in two days and come up short. The **Kuro-Kai** pay the blood debt; Ryo swears service to the clan, with Thayer as witness. **Benny** is caught skimming; Ryo refuses to kill him and pays the oyabun his crew's whole cut instead. The oyabun accepts, then tells him the money was never the debt: trust was, and it does not come back [DIRECTOR, D-26, D-27]. Benny swears himself to the clan to repay Ryo. The oyabun files Ryo and sends him to the depot.

### 4.3 Chapter 2: "Sworn Dead" [CANON]

**The depot.** BlackStone's depot, where a quarter's postings sit for one night. The three are told to meet "professionals from out of town" in an Iron Cradle car park at midnight, each with a private order: when the case is out, leave the others and bring it home alone. The plan has been sold; the guards were told to leave nothing alive. The three improvise (Dulce talks, C-Note commands, Ryo drives) and get out with one transfer case holding three houses' postings (Eclipse, Crown, Kuro-Kai). In the van at 140 on the Beltway, all three draw at the same moment. C-Note says why out loud. **Nobody fires.**

**Sworn dead.** BlackStone falsely reports three intruders killed and the case burned (to protect its own bond). Each boss swears to the Regulator his man died. Within a week the numbered certificates surface; each boss knows his man is alive and his oath is now a lie under rule 4. The three are hunted quietly by houses that cannot be seen to hunt them.

**Evie Vance**, an ice-cold New Downtown laundering attorney (secretly sent by Thayer), finds them, cashes their certificates, and gives them a goal: because a sworn-dead man is still on his house's books, **every job they pull lands on the men who wrote them off** (rule 3). They will stand before the table on Maturity Day, all three alive, and swear to it together. Base: the **Second Chance**, a condemned casino boat at the end of the Marina that three houses claim in one bankruptcy, so no house may set foot on it.

**Six jobs**, each a different crime-film scale, each tripping a wire on Thayer's ledger:

| Job | Scale | What happens | What it breaks |
| --- | --- | --- | --- |
| The import | *Blow* | Dulce's billionaire jets, Ryo's racers, C-Note's "memorial tour" bus | A sworn-dead Eclipse man breaks quota; a sworn-dead Crown man sells on Crown ground |
| The count | *Casino* | C-Note plays a whale above the Palazzo count room; Nana washes the take through pachinko parlours | The G-Mafia, who run the count, are robbed; Kuro-Kai parlours wash Bond money |
| The Notary | *Pulp Fiction* (told out of order) | Ryo lifts the old man out of a Red Lotus motorcade; C-Note cracks his metre; Dulce gets the rest | The Red Lotus send a substitute to the recital: a lie under rule 4 |
| The posting | *Fast and Furious* | Ryo drags the final quarter's convoy out of its escort through New Downtown; C-Note's block party swallows the pursuit; Dulce owns the two cops on the bridge | The Reserve and the Notary are moved to Thayer's ship in neutral water |
| The wedding | *Face/Off* | Lev Volkov marries the Castellano don's granddaughter; Dulce impersonates a long-dead old-country don; C-Note runs security; Ryo runs valet | Open war between Castellanos and Bratva under rule 2, the first in nineteen years |
| The Peninsula Club | *John Wick* | The contract-killers' hotel is now the city's only working court; C-Note argues his own case against the label | The arbitrator rules the "dead" plaintiff alive: proof the Regulator can verify |

**The cracks.** A best night at Dulce's old mansion (Ryo teaches a 58-year-old kingpin to drift in his own driveway). Then: Dulce's hours with the Notary; C-Note claiming his own record on the mic at the block party on Crown ground; Ryo paying his share at the clan's shrine, revealing he lives. Each exposure has a price.

**The forfeits.** Six accounts frozen: the Red Lotus (false Notary), the Castellanos and the Bratva (open war), the Eclipse, the Crown and the Kuro-Kai (men they swore dead).

**The seat.** Thayer offers each man, separately, on one night, the one empty chair at the table (Dulce's, empty since he refused it). The price is an oath: swear on Maturity Day to every job and to who sent each man to the depot. He tells each the truth, that he is making the same offer to all three. He shows each a photograph of the filing that sent him, with his own boss's signature, and gives him something (Dulce's seat ring; the transfer of C-Note's masters; a photo of Ryo's oath). Without a seat, each man's house will reach his people first (Paloma, Mani, Pops and Nana).

**The kill.** The player chooses who lives. That man moves first, the same night, and kills the other two, one at a time. The second has a gun in his lap and says what was said in the van. This time one of them has already fired. He goes to the ship alone. Thayer names him the table's witness, and the Mayor's police quietly take him to **the Annex**, the federal wing of the Supermax.

### 4.4 Chapter 3: "Clean Bay" [CANON]

- **The Annex.** Professor **Alvin Teague** across the block sells him two facts: guests here never get a release date, and **Clean Bay** (the Purge) began this morning: BlackStone foreclosing on six frozen houses, street by street, the Mayor's police in front. The people nearest the dead are first: Mani, Benny, Pops, Paloma.
- **The breakout.** No route is given. Riot, bribe, tunnel, laundry truck, faked death, assault from outside: all work and can be mixed.
- **The double-cross.** He calls Vance. She sells him twice: to the house that wrote him off, then the meeting to Thayer. BlackStone comes through the wall. Someone in the room lets him go: Paloma (for Dulce), Dre (for C-Note), Benny (for Ryo). He returns to the Second Chance.
- **The Purge.** Thayer and **Mayor Brightwell** *(working; fictional)* announce Clean Bay from the ship's deck. She is eighteen months from an election she is losing; she governs by press conference, renames every programme, blames whoever noticed, and signs police work over to BlackStone one emergency order at a time. The Loose Cannon Precinct goes in front. **Ambrose** is the one boss who sides with Thayer. The Boomers volunteer as block wardens. Antifun shut down lowrider nights and street races and staff the tip line. The billionaires are foreclosed on too; Gill Bates seals himself in the Terrarium. Lil Glitch's two billion plays become forty thousand.
- **Territory by territory.** With three weeks to Maturity Day, his oath is the most valuable thing in the city. Sworn Thayer's way it finishes the houses; sworn the other way (the Banker's lawyer chose every target) it voids every forfeit (rule 5). He offers each house the same thing: your bond back. Each house was robbed by his crew, so each must be won by showing worth, coerced, taken over from inside, or conquered. **There is no wrong set of allies, and you cannot reach them all.**

| Territory | House | What the crew did to it | What it brings to the last mission |
| --- | --- | --- | --- |
| Little Italy | Castellano Commission | Robbed its wedding, started its war | The harbour: tugs, pilots, cranes, union crews; the fleet |
| Russia | Volkov Bratva | Crippled the heir, robbed his wedding | Freighters and heavy arms: the hull that can stand beside a carrier |
| Chinatown | Red Lotus Triads | Took the Notary, cost it face | The ship's deck plan; a firework barrage from the barge |
| Little Okinawa | Kuro-Kai Syndicate | Washed stolen money through its parlours | Silent boarding parties; the insurer's file on the ship |
| The Hood | Sovereign Crown | Sold on its ground, made its council liars | Numbers: every block and every corner crew |

In Russia the man to convince is Lev Volkov, who knows dead men walk and is "owed a race". Wildcards: the **G-Mafia** (the most traditional family in the city; run the Palazzo count at twelve points) and the **Sneakerheads** (can authenticate or counterfeit any paper or badge), both against the Purge *(working assumption, OD-09)*. Low-tier gangs, cut loose first, become his first army.

- **The major attack: Curfew Night.** The night before Maturity Day the Mayor empties the streets at six. The Purge hits every front at once. It ends with the alliance standing and the Second Chance burning.
- **"Crime Doesn't Pay", Part 1: the yacht.** The **MY Good Standing** *(working)*, a yacht the size of an aircraft carrier over the Trench, is Thayer's home and the Reserve. The alliance fights BlackStone's escorts and the Eclipse's submarines and boards. On the vault deck the shooting stops (a stray round could force the lock). The table is called to order. "The table is in session," Krane says, and **Krane walks out of every door on the vault deck, the same man in the same grey suit, none of them breathing.** This is the one ungrounded moment, and it comes at the end. The Notary recites every account; the first is an estate settled in the Bond's first winter, for Viktor Krane. The survivor swears the Banker played. The Regulator voids the forfeits and orders: bring the Banker. Thayer has fled by helicopter, one Krane with him.
- **Part 2: Stein Island.** Larger than the Supermax island, built to be held (airstrip, missile battery, contractor garrison, guest villas). Thayer runs it as a "leadership retreat" for the judges, senators and donors who made him untouchable, run like a compliance department: every vice itemised, invoiced and filed. Every guest is an adult; the joke is the paperwork. The archive holds twenty years of photographed filings, Vance's engagement letter (Thayer's instructions for every job), and the purchase order for the Regulator. **The last boss [DIRECTOR, D-82]:** the Krane that left with Thayer guards the archive's last door; destroyed, its grey suit and the dead auditor's face burn away to the machine. **Its head is the survivor's first trophy**, mounted in his base in Era 2. Thayer has already swallowed what will stop his heart: "You were never criminals. You were depositors. Watch what you are without a bank." On the horizon the ship opens its valves and sinks with the houses' best people on the vault deck, Ambrose among them.
- **The ending.** You do not get the empire. With the Reserve gone, nobody can be paid: allies turn, the conquered rise, the city's only lender is at the bottom of the sea, BlackStone and the police walk off the job. Aboard the sinking ship the Regulator settles every account in kind: at every sealed site a Krane opens the lock and stands still forever. **Every seal in the city opens. Fortuna Bay becomes Era 2.**
- **After (personal endings).** Dulce collects his account from Paloma: a balance of nothing; she tells him prison did not take her from him, he did that before he went in; she returns the white jacket he left on his chair at the founding twenty years ago. C-Note comes back from the dead, plays the real record to a real room, and finds out whether Mani is in the front row. Ryo drives Pops's car up the mountain road to where Lev is waiting at the start line for the race he is owed.

**Theme [CANON].** "Every man in this story is somebody's collateral, and so is everyone he loves." The first time the three are told to kill each other, nobody fires; the second time, one man does. Betrayal drives the first two chapters; Chapter 3 asks who will trust a man who did what he did.

**Five director-adopted ideas woven in [CANON, D-75].** Lev's price is the car that crippled him, dent kept, and he will never forgive being let win (I-030). C-Note's last verse for Mani, take nine, becomes the only real number one in the country (I-029). Slowed to half speed, Lil Glitch's mumbling is a clear confession of the label's laundering (I-033). In Chapter 3 the survivor can replay each partner's last two minutes until he sees himself walk in (I-049). Dulce's white jacket, left at the founding, kept behind a seal for twenty years, comes back to him through Paloma (I-057).

### 4.5 What the story program has produced so far

| Gate | Deliverable | Status |
| --- | --- | --- |
| 1 | Canon baseline (version B10): every director ruling D-01 onward, what is kept from the GDD, open decisions | [CANON] passed |
| 2 | Story spine (draft 6, S6.4), summarised above | [CANON] passed |
| 3 | Narrative inventory: every mission, part, side story, territory item, postgame pool, with IDs and line budgets | [CANON] passed |
| 4 | Narrative rules (DOC-04): script format, behaviour policies, and section 19's Era line, which gives every GDD item a home in Era 1 or Era 2 | [CANON] passed |
| 5 | Tone and voice bible and satire ledger (DOC-05): 14 rules, three sample scenes at final quality | [CANON] passed |
| 6 | Antagonist dossiers: Thayer, Krane, Mayor Brightwell, Evie Vance, Gill Bates | [CANON] passed |
| 7 | Protagonist dossiers: Dulce, C-Note, Ryo, and "the triangle" | [CANON] passed |
| 8 | Supporting cast dossiers: 44 depth cards (DOS-10 to DOS-52 and DOS-92), sample lines, relationship map, menu biographies | [CANON] passed on attempt 2, 7 Dec |
| 9 | Faction dossiers of the five territories: DOS-53 the Castellano Commission, DOS-54 the Volkov Bratva, DOS-55 the Red Lotus Triads, DOS-56 the Kuro-Kai Syndicate, DOS-57 the Sovereign Crown, DOS-58 Cardinal Block and Cobalt Court, DOS-59; the alliance requirements table and the four-by-five table of approach outcomes; the houses' relationship map; TX-14 menu biographies | [CANON] passed on attempt 2, 8 Dec |
| 10 | Everyone else: 32 smaller factions, Troop 66's and the G-Mafia's rule sections, DOC-04 19.5 (Brain-Link answers) | In drafting, 8 Dec |
| 11 to 100 | Register and chronology, full treatment (to 12); Chapter 1 scripts (13 to 34); Chapter 2 (35 to 54); Chapter 3 (55 to 86); side content and the world (87 to 94); lock (95 to 100) | Not started |

**Mission ID shapes you may see:** M-C1D-nn (Chapter 1 Dulce), M-C1N-nn (C-Note), M-C1R-nn (Ryo), M-C2-nn, M-C3-nn; SF-nn (side "Strangers and Freaks" stories), FS-nn (faction stories), T-xx-xx (territory items), PG-nn (postgame pools), END-x (endings).

### 4.6 Superseded GDD story [SUPERSEDED]

Do not build on these. The GDD's original four-act plot (a $10M-in-30-days contest broadcast by an imprisoned "Mastermind CEO", a $100 billion mass text, an abandoned garage HQ, a staged "Mission Designed to Fail", a Supermax siege where the CEO was never dying, an "R-800" Terminator-style reveal by damage) and its Chapter 1 beat sheets (a Kingpin rebuilding with a chemist named Tomy, a trailer-park boss named Dale, a seaplane supplier, C-Note with a sick daughter robbing her hospital's dispensary) have all been replaced by the spine above. The **characters** were kept and rebuilt; "Gus" is now **Ambrose** [DIRECTOR, D-88]; the Kingpin's daughter is **Paloma** and is alive; C-Note's daughter is **Mani**, healthy, and his manager. The Era 2 contest premise ("$10M in physical loot") survives only as world flavour in some Era 2 drafts, not as story.

---

## 5. Cast

### 5.1 Leads [CANON]

| Lead | Core | Visual / voice reference [DIRECTOR] |
| --- | --- | --- |
| **Dulce** | Deposed cartel king, 58, nineteen years inside; courteous, devout, unhurried, then a psychopath "in all the right ways"; "hes got aura" | Visually a flamboyant comedy-film drug lord in white silk and gold; personality of a real-life cartel kingpin (D-72), with a touch of a TV chemist-drama's volatile dealer |
| **Cedric "C-Note" Banks** | Washed-up 90s rapper; furious, proud, deadpan; hates mumble rap; gives orders like a man who has not noticed nobody obeys | A 90s West Coast rapper-actor as a hard-nosed cop in a buddy-comedy remake (D-19, D-20) |
| **Ryo Takeda** *(working)* | Japanese getaway driver, street racer, belongs to nobody; racing is how he earns, thinks and apologises; a yakuza-game hero | Street-racing film stunts and dialogue (D-22, D-23) |

Each Chapter 1 must give the player an escape fantasy: "dulce should feel like becoming a kingpin ... c-note should provide that trap life escape and rap life escape, and the asian guy should provide that street racing story" (D-21).

### 5.2 Antagonists [CANON]

- **Conrad Thayer** *(working)*, "the Teller", the Banker. Frightening without a weapon.
- **Viktor "the Regulator" Krane.** Never seen plainly before the vault deck.
- **Mayor Brightwell** *(working)*. Fictional; kept clear of any real mayor's record.
- **Evie Vance.** Laundering attorney; Thayer's instrument; wants her own name off every book.
- **Gill Bates.** Pastel-vested trillionaire; Bates Chemicals & Pharmaceuticals, the Brain-Link neural implant, the Foundation's pavilion, the Terrarium biodome. A fictional parody. Never on Stein Island.
- **Ambrose.** Calm, polite logistics man who took Dulce's cartel; books funeral masses for the men he files; "has done every one of his murders on paper".

### 5.3 Supporting cast (44 dossiers, Gate 8) [CANON: Gate 8 passed 7 Dec]

- **Dulce's people:** Paloma (his daughter, 28, youngest VP at First Fortuna Trust), Simon "Kilo" Abel (the collector he weighed and kept as his accountant), Felix Lambert (the hotel night manager), Bryce Whitcomb and Owen Petrak (the concierge-medicine founders), Vera Strand (the Peninsula fence), Don Hector "El Reloj" Morales (polices every house's harbour quota).
- **The label and the family:** Imani "Mani" Banks, Deandre "Dre" Haskins (C-Note's 1996 roadie, now the label's collector; loses two fingers for giving him a week), Shep Lerner (agent, label boss), Lil Glitch, Lucien "Romeo" Dupree (soft-spoken poetry-reading enforcer).
- **C-Note's crew and the Crown:** Josephine "Josie Nine" Okafor, Rosalind "Roz" Delacroix, Yesenia "Yesi" Ortega, Vernon "Smooth" Pruitt, the Crown's council, Marcus "Cardinal" Hale, Dante "Cobalt" Reyes.
- **Ryo's people and the dock houses:** Stanley "Pops" Tamashiro, Nanae "Nana" Tamashiro, Benedykt "Benny" Lisowski, Lev Volkov, Anatoly Volkov (the Pakhan), Tokuzo Ebisawa (the oyabun), Masaru Kanzaki "the Emperor" (Ryo's racing rival), Settimo Castellano (the don), Graziella "Grazia" Castellano (Lev's bride).
- **Keepers and institutions:** Fong Wing-kei (the Notary), Professor Alvin Teague, Neil Ostrander (the depot commander), Mak Ching-lun (the Red Lotus Dragon Head), Harlan Mercer (the Peninsula's arbitrator), Marjorie Haverly (the Annex's warden), Captain Hank Gorski (the Loose Cannon Precinct's screaming captain).
- **Side stories and the Stalker:** Special Agent Dale Rourke, Miss Odessa Crane, Lyle Fenwick (auction house), Brandi Kline, Bernadette "Bernie" Walsh (motel by the payphone at the foot of the mountain road), Detective Lorraine "Lo" Pike (vice; sells raid times to everyone), Arthur "Artie" Novak (port inspector), **Corbin Rook** (orphan trillionaire of Rookwood Manor, secretly the crow-themed vigilante "the Dark Stalker").

Each card holds: want, wound, contradiction, look, voice (how they talk, swear or don't, their prejudice and distrust), ten or more sample lines, relationships, knowledge, where they appear, outcome under each survivor, why the player loves, fears or hates them.

---

## 6. Factions

### 6.1 The six great houses: "the Real Deals" [CANON; played dead straight]

| House | Ground | Character | Its own contradiction (what gets roasted) |
| --- | --- | --- | --- |
| **Castellano Commission** (Italian) | Little Italy, by the docks | Old-world port-union bosses, construction rackets, car-bomb discipline | Preach family and loot the union pension their own widows live on |
| **Volkov Bratva** (Russian) | "Russia", the Bratva's end of the docks | Ex-KGB meatpacking butchers, heavy arms, freighters | The Pakhan weeps at his son's wedding and calls what happens at the plant a small misunderstanding |
| **Red Lotus Triads** (Chinese) | Chinatown, in the gorge | Wet-market rackets, firework smuggling, hit squads; keepers of the Notary | Would lose a million before admitting it lost a dollar |
| **Kuro-Kai Syndicate** (Japanese) | Little Okinawa on the bluff; corporate tower in New Downtown | Centuries-old blood oaths, blade precision | Keep the letter of every promise and sell its spirit |
| **Sovereign Crown** (street council) | The Hood ("Rich Ghetto") in Old Downtown | Disciplined housing-project coalition taxing every block; purple and gold | Marches against the developers and owns the condos going up on its own corners |
| **Cártel del Eclipse** (narco) | Latin Town and the Marina | Ambrose's house; armoured convoys, submarines, diplomatic immunity | No theatrics, never broke a rule; every murder done on paper |

### 6.2 Wildcards and institutions [CANON]

- **G-Mafia** ("Gay Mafia"): formidable, never a costume; the most traditional family in the city; run the Palazzo's count at twelve points; dressed everyone on the yacht. In Era 2 they run an extortion racket of forced "conversion" (blackmail, shakedowns, "the works") after a famous mobster came out and "converted the gay culture into a mafia" [DIRECTOR, D-62, D-63]; they also hate and attack "straight normies" as mini-antagonists [D-68]. Wildcard against the Purge *(working)*.
- **Sneakerheads / the Deadstock Cartel** ("The Crease Police"): fortified along Hype Row; wildcard against the Purge *(working)*.
- **BlackStone Asset Group:** PMC and the Bond's carrier; not a house; forecloses under the Purge.
- **Troop 66:** see section 3.3.
- **The Peninsula Club:** the contract killers' hotel, now an arbitration court; a former seat is a member for life.
- **Loose Cannon Precinct:** a screaming captain and mismatched buddy-cops who measure success in overtime.
- **Antifun:** satire of trust-fund black-bloc activists; hold that a block party is a form of violence.
- **The Boomers:** 75-year-olds on armoured golf carts; volunteer as Purge block wardens.

### 6.3 GDD factions, mid and low tier (mostly Era 2) [CANON as world; satire register]

- **Mid-tier extremists, PMCs and sci-fi anomalies:** 4th Reich Chrononauts (time-travelling soldiers out of a bronze bell-shaped craft), The Chosen Ones (Diamond District heavies), The Black Cats (1970s-style militant revolutionaries), The White Hoods (swamp-sawmill bigots tripping over their bedsheets), The Cave Emirate (quarry-tunnel insurgents with camcorder studios), The Lab Coat Cabal (evil scientists, freeze-rays, armoured chimps), Men In Suits (MIS) chasing Disguised Aliens in "Fellow Human" outfits.
- **Low-tier street circus:** Purse-Head Moms (designer-bag balaclavas, minivan drive-bys) and their mortal enemies Las Tóxicas (club sirens with gold machine pistols); the Copper Tweakers (taser-immune scrap thieves); LARPers; Rugpull Boyz (broke crypto bros robbing gold shops) and Alpha Swole (influencers hurling dumbbells on livestream); Iron Hogs MC, Redline crotch-rockets, Manbun E-Bike Gang; highway crews (2 Fast 2 Familia, Blown-V8 Wreckers, Touge Drift Kings, Baja Trophy Raiders); Trailer Park; Iron Cradle Scrappers.
- **Seven crime-genre enclaves** ("pick your crime-lord fantasy", GDD): Latin Town (narco emperor with a Bengal tiger), the Hood (pimp and street king), Little Italy (mob don), Little Okinawa (yakuza patriarch), Chinatown (triad dragon head), the Powderkeg Quarter (arms dealer and tunnel warlord), the Trailer Park (king of the trailer park, pet grizzly). Dressing to an enclave's archetype changes NPC respect and recruitment.

---

## 7. The map: "Fortuna Bay map program"

**Goal.** "Big as GTA 6 in size", a design package a level-design and art team could block out without inventing a place, boundary, road, landmark position or location the GDD or story needs. The map never writes story: where it needs a fact canon has not fixed, it proposes and the story thread decides.

### 7.1 Passed gates [CANON]

| Gate | Deliverable | Key results |
| --- | --- | --- |
| 1 | Program, roadmap, map baseline | Fixed-geography register (FG rows), area list, rules, the director's map directions MD-01 to MD-13 |
| 2 | GDD place and activity inventory | 258 GDD items (MG rows), each with an era and a home |
| 3 | Story location inventory | **153 story locations** (MS rows), shared with the story thread |
| 4 | Vehicle terrain needs | 205 vehicle models in 31 classes from vehicle roster v3; every spawn turf mapped; **a separate civilian airport** beside the Air Force Base [DIRECTOR, MD-10] |
| 5 | Scale benchmark and area budget | See 7.2 |
| 6 | Macro geography and base terrain | GEO-01 to GEO-80; land 172.003 km², water 232.597 km²; the Trench over 3,000 m; a cliffside touge with eight hairpins over the Bayou Wall (passed attempt 3, 7 Dec) |
| 7 | District boundaries and adjacency | All 33 areas drawn, each land area within 1.8% of budget, 51 shared edges, all 63 routes and adjacencies hold; clan garage MP-002 in Little Okinawa (1.50, 20.48); debtor's garage MP-001 inside the first hairpin (4.10, 29.75) (passed attempt 2, 8 Dec) |

Gate 8 (vertical layer stack: 55 underground and underwater layers) failed attempt 1 and is being revised [PROPOSAL].

### 7.2 Scale [DECIDED]

| Layer | Fortuna Bay | Benchmark "GTA 6" | Ratio |
| --- | --- | --- | --- |
| **Land** | **172.0 km²** | 96.3 km² | 1.79x |
| Water | 232.6 km² | 55.4 km² | 4.2x |
| **Surface total** | **404.6 km²** | 151.7 km² | 2.67x |
| Underground (plan area, on top) | 15.0 km² | none published | |

The benchmark is the developer's official "twice GTA V" applied to GTA V's measured land and water. Of the land: 56.75 km² built city, 92.5 km² intentionally empty wild land (the Reserve, the mountains and hunting country, Sector 51's desert), 22.75 km² estates, airfields, industry and islands. Every area's content fills 70% of its land or less. Zero suburbs: every crossing between areas is a sharp change of architecture.

**Drive times [DECIDED].** Longest edge-to-edge mainland road route 22 to 27 km: 18 to 30 min at legal speed; **racing crossing capped at 10 min 53 s**. **The mountain road** is about 16 km end to end (12 km climb with 1,000 m or more of ascent, 4 km far side), 8.7 to 10.7 min at racing pace, and must be faster than any city route between its ends. One "reveal" (a big view opening up) every 90 s at race pace.

**Gate 6 draft grid [PROPOSAL].** One rectangle 12.0 km west-east by 33.7 km south-north; 1 km squares lettered A to L, numbered 1 to 34; coast runs east-west across the middle, open sea and the Trench to the south, mountains to the north; the bay is a drowned river valley 3.5 km across opening south between two headlands.

### 7.3 The 33 areas [DECIDED budgets, km²: land / water / underground]

| ID | Area | Land | Notes |
| --- | --- | --- | --- |
| MA-01 | Old Downtown | 9.50 | Gothic tower canyons and brownstones; catacombs, drains, the old subway line below |
| MA-02 | The Hood | 0.60 | Enclave in Old Downtown; Crown ground; the Gold Cage streetball court |
| MA-03 | New Downtown | 6.50 | Neutral; white-marble supertowers; Central Reserve vaults below; Bates HQ; the label; Peninsula Club |
| MA-04 | Hype Row | 0.20 | ~1 km sneaker strip on the Hood / Chinatown / New Downtown border |
| MA-05 | Chinatown | 0.70 | On the gorge floor |
| MA-06 | The Billionaire Cliffs | 9.00 | Neutral; "the hill"; walled compounds, Rookwood Manor, the Terrarium, the Cliffs' private airstrip |
| MA-07 | Little Okinawa | 0.60 | Bluff enclave; sea cave |
| MA-08 | Paradise Strip | 8.20 | 3 to 5 km beach, neon boulevards, Rigged Palazzo, the Pleasure Pier |
| MA-09 | Coastal Air Force Base | 4.50 | 3,000 m runway; its overrun ends 60 m from a public beach |
| MA-10 | Latin Town and the Marina | 0.80 | Eclipse ground; canals; the Second Chance's berth (no house's) |
| MA-11 | El Barrio | 2.25 | Street racers; a 1.2 km drag avenue |
| MA-12 | The Docks | 8.50 | Container quay, cranes, naval piers, Sub-Pen 09, Pier 7, the corrections pier for the prison ferry |
| MA-13 | Russia | 0.50 | Bratva's end of the docks, under the bluff [DECIDED position; story OD-08] |
| MA-14 | Little Italy | 0.55 | Starlight Lanes, the Poacher's Butcher Shop, espresso court |
| MA-15 | The Iron Cradle | 10.50 | Zero-cop 1880s scrap metropolis; Death Race circuits; Boiler #4 Smelter Pit; Sunken Station Zero and the Bolt Club |
| MA-16 | Powderkeg Quarter | 0.35 | Bullet-chewed avenue; smuggling tunnels below |
| MA-17 | The Overgrown Reserve | 16.50 | Park front, then fog-choked redwood switchbacks 200 yards in that kill GPS; lake and swamps |
| MA-18 | Trailer Park | 1.05 | In the Reserve; hog ground; a creek to open water |
| MA-19 | Mountains and mountain road | 64.00 | 60 km² high country from 600 to 2,100 m; elk, bear, cougar, bighorn; hunting lodge; summit lookout |
| MA-20 | Sector 51 Outskirts | 12.00 | Craters, mesas, desert loop; the Velvet Bunker and quarry tunnels below |
| MA-21 | Industrial corridor | 4.00 | Bates Chemicals & Pharmaceuticals plants, transfer yards; a 6 km² salt mine below |
| MA-22 | Supermax Island | 1.00 | Prison, ferry dock, sea gate; the Annex |
| MA-23 | Stein Island | 2.50 | Airstrip, missile battery, garrison, villas, Thayer's archive |
| MA-24 | Offshore waters | 0.80 land / 216 water | Shelf, bar, sandbar, drowned canyon, the Trench, the Maelstrom; private islands for sale |
| MA-25 | Underground | (15.00) | The whole underground column, listed under the area above |
| MA-26 | Seabed | | 228 km² of floor in five depth bands |
| MA-27 | Garment district | 0.60 | Fourteen lofts; counterfeiters |
| MA-28 | Diamond District | 0.50 | Vaults below; the Chosen Ones' turf |
| MA-29 | River district | 0.85 | Held open (OQ-15) |
| MA-30 | Bay and harbour | 12.00 water | 300 m channel, turning basin |
| MA-31 | River | 1.55 water | Gorge; seaplane reach |
| MA-32 | Coastal airfield | 4.00 | The separate civil airport [DIRECTOR, MD-10] |
| MA-33 | Junkyard | 0.95 | Stack field 700 by 450 m, rearranged weekly by the magnet crane |

### 7.4 Fixed geography and story-facing rules [CANON]

- **The Cliffs are "the hill"** ("everyone below the hill"). That New Downtown lies directly below it, and that the mountains stand outside the city, are map proposals.
- **Territory:** every street belongs to a house except the Cliffs and New Downtown (neutral). The Second Chance and its quay are no house's.
- **The story visits every area at least once** [DIRECTOR, D-79]: "the story should touch every area at least once ok, no full exploration but a visit to the area, a couple loctions".
- **Sealed sites:** the story's lead seals (the "DOS-02" list) sit across the city; nothing beyond a seal shows on the Era 1 map. The portal ring and other Era 2 reveals are placed only after the story places them.
- **Every map event recurs** on the world clock (MD-09).
- **Immersion criteria for every area gate** (MD-01, MD-06): nested sub-areas dense and explorable on foot yet small next to their parent district; places to get lost (interiors, rooftops, layers, varied streets); sightlines for arenas and race streets; real depth for water and underground; every tall building placed for a stated reason; a one-line "intent" saying what story the streets tell without words.

### 7.5 Map roadmap (Gates 6 to 100) [PROPOSAL until passed]

- **Phase 1, Foundations (Gates 1 to 12):** macro geography, district boundaries, vertical layer stack, Era 1 and Era 2 map states, master grid and naming, skyline and sightlines.
- **Phase 2, Networks (13 to 20):** highways and the Beltway, arterials, bridges, tunnels and the drawbridge, rail, monorail and subway, waterways and ferries, air, off-road and trails, drive-time tests.
- **Phase 3, Areas (21 to 66):** two or three gates per district: layout, landmarks, GDD sites and story locations, each to the immersion and soul criteria.
- **Phase 4, Systems across the map (67 to 82):** territories and rival-gang turf, sub-game venues, race routes, arenas, hunting grounds and world-boss lairs, Project TOMORROW logistics, the sky playground, police and Crime Level states, services and certification dealers, properties (plots in four sizes, claimable towers, private islands), collecting, street performers, dance and skate, ambient density audit, Troop 66 on the map, navigation (GPS-kill fog zones).
- **Phase 5, Story sync (83 to 90):** area-visit table, chapter location sheets, postgame reveals, conflict register closed.
- **Phase 6, Deliverables (91 to 100):** master map drawing, area atlas, layer maps, Era 2 overlay, art direction and bird's-eye prompt, gazetteer, level-design handoff, final repair pass, whole-package audit, sign-off.

### 7.6 Open map questions the story thread owns (examples) [OPEN]

Which district holds the mountain road; whether "the river district" is an area; which bridge the two policemen hold; which way the final race runs; where BlackStone's depot, the Eclipse's submarine pen, the clinic, the hospital(s), the Crown's council chamber, the radio station, City Hall, the Red Lotus opera hall, the Apex Club and many smaller places sit. The map proposes; the story decides.

---

## 8. Era 2 sandbox: systems, pillars and naming rules

**Goal.** "serious content ... layers and layers of play, easy to play hard to master, fully customizable, everything, every known weapon in existence even ones of urban legend and experimental, basket ball plays just like NBA jams, racing plays like tokyo extrem racing, customimzation in a garage feels like changing parts in modern day racing game, weapon addons, skins ... sneakerscollectables ... entire real colthign lines that you would want to wear and buy ... big game hunting "world bosses" types of crimes, bionic body parts ... fill in the gaps ... think of new things to add" [DIRECTOR, XD-01]. 100% means a team could build it without inventing a rule, control, number, item, name, brand, progression step or reward.

### 8.1 Passed gates [CANON]

| Gate | Deliverable |
| --- | --- |
| 1 | Program, roadmap and Era 2 content register (every GDD item parked above the Era line, every Appendix C system, every adopted map and sandbox idea, every director ruling) |
| 2 | **The 14 design pillars** and a 29-field spec template (below) |
| 3 | **The originality and naming bible** (below) |
| 4 | Economy model v4 (text plus spreadsheet: physical cash, clean vs dirty money that keeps its colour, laundering, income per activity and stage, three play styles, hours to every big purchase, the plot ladder to the island, price register, upkeep, anti-farming rules) |
| 5 | Progression and reputation framework v4: 17 tracks plus T2b, Notoriety, the one-act rule, the cross-system table, the in-world profile |
| 6 | Stats, Kit Rating and skill versus gear v7, plus the racing table: racing on measured Speed (Base = (stock PI − 150) ÷ 85; tier caps T1 830 to T5 1850); one trick rule: a trick costs gear equal to its worth. Rebuilt by research team XE-01 |

| 7 | The player in Era 2 v2: the survivor as the player, level curve, injuries, death and respawn, henchmen, crew loyalty, Brain-Link followers (surgery chip $250k; Bates firmware G1 to G5), the Occupants, carrying and trunks |

Gate 8 (the Era line for the sandbox) is in its third review [PROPOSAL]. New director rulings since: XD-07 (dance is breakdancing and street dancing), XD-10 (the black-market web store), XD-11 (Brain-Link surgery rooms and Bates firmware packs). See Part A, A2.

### 8.2 The 14 pillars [CANON]

1. **Easy to play, hard to master.** Minute one needs no tutorial text; the core verb takes three inputs or fewer. Mastery lives in inputs, decisions and knowledge, never in stats alone.
2. **Layers and layers.** Every activity is a 12 to 25 hour rabbit hole with at least four layers met in order: minute one, hour ten, hour fifty, mastery.
3. **Fully customizable.** Kit, style, loadout, crew, space. Each customization either changes play or shows status, and the spec says which.
4. **Money has a purpose.** Everything that makes you stronger costs money, a lot. Something big worth saving for and somewhere to show it off.
5. **Gear decides who can compete; skill decides who wins.** A stock player against a fully kitted champion loses even with perfect play.
6. **Permanent stakes.** Failure costs a car, a limb, money, standing or a title. No free retry at the top.
7. **Found, not marked.** Rewards are found by exploring, rumours, people and the world's own signs, never map markers.
8. **You are competing for something.** Audience, commentators, replays, camera flashes, crowd. Winning carries aura.
9. **An escape, never a chore.** No domestic busywork.
10. **Insane, but played straight.** Outrageous situations, committed people, consequences taken seriously.
11. **A voice with an edge.** Every announcer, rival and bark prejudiced, distrustful, profane where it fits; never sanitised.
12. **Never ordinary, always original.** Every name, look and catchphrase is the game's own.
13. **No filler, no forgiveness, no hand-holding.** No rubber-band AI, no glowing guide lines or markers, no padding activities. A comeback is only ever an earned mechanic.
14. **Two registers.** The Real Deals play it dead straight; the low and mid tiers carry the satire.

When pillars pull apart: hard limits win, then canon and the director's calls, then pillars 1, 9, 13 and 14, then the rest.

**The depth standard for every spec [CANON].** (a) minute one; (b) hour ten; (c) hour fifty and what separates the best players; (d) customization; (e) stakes; (f) money: what it buys and what it pays; (g) links to other systems; (h) what stands of it in Era 1.

**Feel references the director named [DIRECTOR]** (mechanics and feel may echo these, plus general genre conventions; names and looks never): the classic arcade two-on-two basketball game ("NBA jams"); the classic night-highway duel racer ("tokyo extrem racing"); modern racing-game garages; combo-input action games for dance ("ninja gaiden combos inputs but for dancing ... miss the combo you fall, crowd boos"); the boxing-robot film for robot fights ("reelsteel"); trick-skating games and an extreme-sports event ("tony hawk style play", "x-games"); car-combat games for death matches ("twisted metals"); souls-like invasions and feuds; the 2013 open-world crime game for voice; the superhero brawler for the Dark Stalker pursuit, played from the criminals' side ("think being on the other end of the arkham city game").

### 8.3 Naming rules (the originality bible, condensed) [CANON]

- **Every name, brand, logo, character, catchphrase, track, item and look is the game's own.** In-game text never names a real brand, maker, product, model designation, title, character, organisation or living person. Not one letter off, not soundalikes. "Entire real clothing lines" means **original houses built like real ones**.
- **Design labels may reference real works** for the team (e.g. "parody of X"), but never reach in-game text.
- **Brands and makers:** an invented word, an invented founder's surname, or a plain-English compound ("Barrow Vault Co.", "Hellbox Forced Induction", "Updraft Athletic"). Never a real surname-brand or a famous mark from another trade.
- **Product names:** a nickname, number or word ("Updraft 14", "NJ-1 Assault Low"). Never a real model code (A-10, Mk48, 747, R34) or a real product nickname.
- **Weapons and vehicles:** by kind ("belt-fed light machine gun") or by an in-world maker. Never Uzi, Kevlar, Stinger, Crown Vic as names.
- **Catchphrases and announcer calls:** written fresh for the character. Never a quoted line from a game, film or song.
- **Real people:** parodies stay fictional; no real person's name or nickname, living or dead, including famous criminals' press names.
- **Real organisations:** design labels only; never in in-game text (no real agencies, no real scouting organisation, no real sports leagues).
- **Common words that are trademarks:** use the generic (nitrous, hook-and-loop, aramid, stun gun, instant photo, wave bike, motorhome).
- **The likeness test** for any character, creature, robot or vehicle with a personality: compare with the best-known work of its kind on (1) name, (2) look, (3) signature move or behaviour, (4) weakness or buff. It **fails** if the name matches or is one sound or letter off (public-domain folklore excepted), if two of elements 2 to 4 match one work, or if any single element is a "calling card" a player would name the work from (a colour-and-weapon set on four mutant fighters; 88 mph and lightning on a gullwing car).
- **Kept by the director's ruling:** the fight-club callback (the Bolt Club), the Terminator-style robot reveal and first trophy, the crow vigilante parody (in-game text still never uses the film or comic name).
- **Story and map names** (Castellano Commission, BlackStone, Troop 66, Bates, Brain-Link, etc.) are not renamed from outside their owning program.
- **Screen every new name** with: *Name. Trade. Exact-name check. Near-hits. Famous-mark check. Clash with other in-game names.* If unsure, say so and propose an alternative.

**Note on the GDD:** many GDD names are real-world parodies or real product names (cookie varieties, weapon model codes, sneaker nicknames, the "Night Stalker", "Fight Club"). The naming bible has fixes or open rows for these; do not copy GDD names into new work without screening them.

### 8.4 Rulings that bind Era 2 [DIRECTOR, from GDD Appendix C]

- **Rival gang invasions replace cop invasions.** Police stay as AI with no invader role.
- **Robot fights only** in the Bolt Club.
- **Everything that makes you stronger costs money** ("Money is not a score").
- **Certifications come only with the vehicle**: flying, sailing and submarining need certs you can only get by buying the vehicle; then you can steal that model or anything below it in class. Race cars and work vehicles are exempt.
- **You can't walk in and win** (gear-gated competition).
- **Car parts change stats.**
- **Stores are distinct and robbable.**
- **Street racing is gang-challenge style** (pink slips: win their car, or lose yours and walk home).
- **No farming.** Robbed stores relocate with no address and gain permanent security; areas only get harder, never richer; they cool down slowly with time only.
- **World bosses are big-game hunting**, mounted as head or full body; **the robot from the story's last mission is the first trophy**.
- **Dance and skate competitions are Era 2; moves learnable any time.**
- **Land plots and bases in four sizes:** small (houses, small ops), medium (shop, flex space, a car or two), large (warehouse, small camp), largest (a skyscraper; you get the top floor; a 20 to 40 floor building full of henchmen). "the larger the base the larger your operation can be, the more brain links you can use". Bases can be raided by invaders.
- **Blood feuds (souls-like):** die as an invader and you go home; if you attacked someone and they kill you, you leave a clue to your location and they can invade you whenever they want; invade back and you leave a temporary tag that lets them raid you; let it go and they are unlikely to find you again.
- **Bates body sculpting [XD-04]:** "you can literally change anything even your gender, not in the political way but like scifi way lol ... want to be black and 6foot 2, bates pharma gots you, it wont be cheap million easy". Era 2, from $1M.
- **Sponsor challenges [XD-05]:** with enough money and gear you can pay the event sponsor, Bates Pharmaceuticals, to challenge a competing player mid-event "and troll the host lol. all though he may kill you after the game".
- **The private island is the most expensive plot.**

### 8.5 Era 2 systems on the table

**GDD sandbox (Era 2) [CANON as content to be specified]:** Midnight pink-slip racing; Concrete Jam 3v3 arcade streetball at the Gold Cage; the Bolt Club, martial dojo circuit and Smelter Pit robot league; Starlight Bowling ("100% Normal Bowling", played completely straight) and the barroom darts league; the Cradle Death Race (armed street racing through the Iron Cradle on pressure-plate tracks) and Cradle Carnage arena warfare; Citizen Strike (a live-human competitive shooter championship under Sector 51 with zero skill-based matchmaking); Project TOMORROW (build and pilot a giant mech to fight Kuthulu); the big-game monster safari (velociraptor, anaconda, Bengal tiger, killer clown, giant vampire bat, the Mutant Toads and their rat master, albino sewer croc, Megalodon, Kraken, graboid-like desert worms, a trillionaire werewolf, a scrapyard blob, an alien trophy-hunter); abyssal bosses (Barnacle Davey's ghost galleon, Kuthulu); sky playground (jetpacks, wingsuits, poker blimps, a human cannon); cosplay transformations that rewrite your moveset; ripperdoc chrome; sneakers with open-world powers; tutorial-proof roaming weapon skins on a per-save seed; Tier 6 wanted level "Super Villain" summoning the Dark Stalker; endgame penthouses as a "Hall of Exploits". Every gang fields a team in every sub-game, seeded by pedigree: street crews in early play-ins, sci-fi cabals in the upper playoffs, the Real Deals (and an undefeated Troop 66) as championship bosses.

**GDD Appendix C, rough concepts C.1 to C.16 [ROUGH]:** C.1 Pimp Empire ("The Fur Coat Economy": recruit anyone by talk, muscle or Brain-Link; adults only; the camera never goes through the motel door; the joke is the business, the vanity and the paperwork; Gill Bates's platform takes the biggest cut). C.2 Rival Gang Invasions ("Turf Crash"). C.3 Land Plots & Player Bases. C.4 Blood Feuds. C.5 Bolt Club. C.6 Economy & Money Sinks. C.7 Vehicle Certifications. C.8 Gear-Gated Competition (Citizen Strike as "the game of the rich"). C.9 Car Parts & Tuning. C.10 Hobby Stores. C.11 Gang Street Racing. C.12 The **Alibi Hotels**: a crime-hotel guild in every district, ranks E to S; the hotel forbids nothing, it **invoices** it ("Carpet, lobby, deep clean. Glazier. One (1) guest, removal of."); the same calm Night Clerk at every hotel, never seen travelling. C.13 Crime Footprint (Crime Levels 0 Quiet to 4 Militarized; "MOVED DUE TO HIGH CRIME" with no new address). C.14 World Bosses & Trophies (tiers: I Hunter, II Crew, III Syndicate, IV Old God). C.15 How the systems meet. C.16 Open items.

**Era 2 roadmap (Gates 4 to 100) [PROPOSAL]:**
- Phase 1, Foundations (to 12): economy, progression and reputation, stats and Kit Rating, the player in Era 2, the Era line, multiplayer and persistence, item database schema, the rumour engine (no markers, anti-guide).
- Phase 2, Arms (13 to 28): every weapon family from melee and black powder to experimental and urban-legend; arms makers; gunsmithing; skins and provenance; ammunition and handloading; combat model.
- Phase 3, The body (29 to 34): bionic body map, chrome catalogue and makers, Bates body sculpting.
- Phase 4, Crimes (35 to 46): heists, burglary, pickpocketing, cons, rackets, the Alibi Hotels.
- Phase 5, Hunts (47 to 54): world bosses, unlisted monsters, trophies.
- Phase 6, Games and vehicles (55 to 76): Concrete Jam, street racing, the garage, robot fights, death matches, dance, skate, broadcast presentation.
- Phase 7, Style and collecting (77 to 88): fashion houses, street labels, shoe companies, watches and jewellery, cards, tattoos, player labels, fashion week.
- Phase 8, Empire and the live world (89 to 94): bases, plots, the island, gang empire.
- Phase 9, Deliverables and lock (95 to 100): Era 2 design bible, item database, economy spreadsheet, art and audio briefs, final repair, sign-off.

---

## 9. Idea men and adopted ideas (standouts)

Each program has a standing **idea man** who proposes; three fresh blind critics vote Yes, Maybe or No on every idea, each in a different reading order, without seeing each other's votes. **Adopted:** two or more Yes and no No. **Declined:** fewer than two Yes. **Split:** two or more Yes and any No, sent to the director. A No must name a concrete "Conflict:" or "Harm:"; darkness or offensiveness is never a reason. The director can vote any idea in or out, and her vote wins. An adopted idea binds the gate it lands in; it never overrides story canon.

### 9.1 Story ideas (I-nnn): 173 adopted of 191

Session 1: 81 adopted (including the director's five picks and her own pink-slip race, I-094). Session 2: 92 adopted. Standouts beyond the five in section 4.4:
- **I-001 The founding:** aboard a casino boat in its best year, lit up in neutral water.
- **I-139 Race you home:** Ryo's second mission teaches how he says sorry, so at the final start line the player knows what he would do, and that it is the one thing Lev will never forgive.
- **I-190 Count who came:** at Ryo's own wake, in disguise, he must stand still while Lev, from the driver's seat of Ryo's old car, gives the eulogy.
- **I-158 Six o'clock:** the first thing Dulce touches as a free man is the recital ticket in his pocket.
- **I-087 Half a second late:** the hit felt as half a second of input lag, once.
- **I-032 The city has a heartbeat** (Thayer's pulse on every seal); **I-065 every keeper has the same face** (seeds of the turn).
- **I-028 The invoices; I-060 the bribe room; I-071 the digger's release date:** "the paperwork city".
- **I-052 The title screen remembers;** **I-075 the slot machine that only pays as the boat burns:** grief as a mechanic.
- **I-021, I-024, I-073 Curfew Night:** the speech to the nobodies, the cookie wagon, the block wardens' emergency meeting beaten with parliamentary procedure.

### 9.2 Map ideas (MI-nnn): 179 adopted of 200 (six sessions)

Session briefs: soul and interest; immersion (MD-01); money with a purpose; exploration rewards; "new reasons to explore" (the director: "tell idea man not to expand what ive made, that comes later, but to come up with new reasons to add to explore"). Standouts:
- **MI-005 The Carcass:** Kuthulu's 300 m ribcage never gets cleaned up; it becomes a neighbourhood, a black market, a feud between Little Italy and the Bratva, then a white bone cathedral on the harbour.
- **MI-082 The Five Depths:** the sea in five bands, each with its own light, life, wrecks and gear. **MI-083 The Drowned Canyon:** the river's gorge continues under the sea, so deep black water starts beside the naval piers.
- **MI-087 The High Country:** 60 km² of real wild country past the mountain road, hunted from a lodge with tags, guides and a taxidermist.
- **MI-078 The Folded Block:** each enclave folded like a paper fan, three layers and bent streets, 20 km of path in 0.5 km².
- **MI-081 Borrowed Distance:** streets end in views; every arena and race route opens one huge view at peak speed.
- **MI-089 The Wall Ledger:** paint travels (freight cars through five districts); buff trucks and rival writers hunt your work. **MI-090 The Condemned List:** a weekly list of condemned buildings to explore, strip or save before the wrecking ball.
- **MI-079 The Shifting Stacks:** the junkyard maze rearranged weekly by the magnet crane.
- **MI-033 Four Roofs:** the streetball court under four project towers, one sniper per roof enforcing the truce.
- **MI-043 The Chair Above the Fog:** the Trailer Park king's lawn-chair throne on three stacked trailers, the only seat above the Reserve's fog.
- **MI-056 The Overrun:** jets blast tourists into the surf at the end of the Air Force runway; in Era 2 the same crowd watches the saucer go over.
- **MI-071 The Arroyo:** a 6 km dry concrete river for skate races under 22 bridges; rain turns it into a torrent in 15 minutes. **MI-073 The Graving Dock:** the X-Games-style event in a drained 300 m dry dock, the sea held back by one gate behind the crowd.
- **MI-085 The Bantam Circuit:** small remote-boxing robots moving weekly between dead buildings, from a car-park roof up to the Smelter Pit.
- **MI-091 The Assay Office:** a trophy counts only once the city has weighed, photographed and stamped it. **MI-045 The Trophy Lift:** trophies hoisted 300 m up your tower's glass in front of the avenue.
- **MI-097 The Plat Room / MI-101 The Stalled Nine:** every plot for sale on one wall of survey sheets; the nine skyscrapers the recession froze are the claimable towers. **MI-131 The Unlisted Isle:** one island missing from the wall because its deed burned.
- **MI-108 Nereid Station:** buy your submarine in a dead oceanographic station and sink straight through the moon pool. **MI-105 The Flight Line:** aircraft parked in price order down the apron. **MI-112 The Cage Desks:** every buy-in paid in duffel bags at a visible, robbable cashier cage.
- **MI-121 The Hiding Grammar / MI-122 The Chalk Code:** the city hides things the way it was built; the poor have their own written language on every wall.
- **MI-147 The Prism Lights:** purple glass in Old Downtown's pavements are skylights for a buried street of 1889 shops.
- **MI-164 The One Snow** (tracks reveal hidden routes; recurs), **MI-171 The Broken Arrow** (a 1958 bomber wreck in the mountains with its coreless casing under a lake), **MI-172 The Missing Masters** (stolen artworks hidden by dead thieves), **MI-178 The Occupants** (people living where nobody can live, each doing you one unique favour), **MI-184 Count the Windows** (rooms that should not exist, found by counting).

### 9.3 Era 2 sandbox ideas (SB-nnn): 43 adopted of 48 (session 1)

- **Arms:** SB-001 The Armoury Codex (every weapon humans made, in a physical book of ones you have held); SB-003 The Bench (gunsmithing like a racing garage, with a dyno you can shoot); SB-004 Patina (a skin is a history; a gun that killed a boss is worth more); SB-006 Prototype Row (every "too weird to issue" weapon, as unreliable as real prototypes); SB-007 The Reloading Room; SB-008 Steel Language (a melee grammar).
- **Body:** SB-009 The Meat Ledger (12-slot body map with Load, Heat, Rejection, Upkeep); SB-010 The Chrome Houses; SB-011 Second-Hand Arms (take the chrome arm off the enforcer you dropped; it still has his tattoo and habits).
- **Hunts and crimes:** SB-013 The Unlisted (monsters you learn of only from survivors); SB-014 The Brood (the Toads re-cut to pass the likeness test); SB-015 The Grift; SB-016 Light Fingers.
- **Games:** SB-017 Concrete Jam: The Six Buttons; SB-018 Smoke Alarm, Five Alarm (a preacher on a megaphone replaces the on-fire call); SB-019 The Scoreboard Codes; SB-020 The Playbook and the Crew; SB-021 The Blacktop Tour (nine courts).
- **Racing and garage:** SB-022 Nerve; SB-023 The Night Ring (an elevated night expressway with six pull-offs where crews wait to be challenged); SB-024 The Thousand Plates (hundreds of named racers); SB-025 More Than Duels; SB-026 Names on the Wall (the city names you, e.g. "the Lantern Ghost"); SB-027 The Bay (exploded-view part swapping); SB-028 The Tune Sheet; SB-029 The Body Shop; SB-030 The Makers; SB-031 The Welder's Table (build and program a Bolt Club bot with a punch-card brain).
- **Style and collecting:** SB-033 The Read (everyone reads your outfit in four seconds: Money, Street, Colours, Uniform, Odd, summing to Presence 1 to 10); SB-034 The Six Houses; SB-035 The Street Labels; SB-036 The Shoe Companies; SB-037 Release Day; SB-038 The Cobbler's Bench; SB-039 Renaming the Grails; SB-040 Ice and Time; SB-041 Fortuna Cards; SB-042 The Shelf; SB-043 Ink and Fade; SB-044 Your Name on the Tag (start your own label); SB-045 Fortuna Fashion Week; SB-046 The Mirror Trade (counterfeits as their own game); SB-048 Street Snaps.
- **Declined (the director can vote them in):** SB-002 The Eight Houses (gun houses as fashion houses), SB-005 The Whisper Arsenal (every weapon urban legend true somewhere; declined on one fixable name), SB-012 Fieldcraft, SB-032 The Other Circuits, SB-047 After Dark.

---

## 10. Concept art and side prompts

- **World boss concept sheets [CANON as reference art]:** Barnacle Davey (ghost pirate captain with dice cup, salt-pitted cutlass, green lantern); the Megalodon breaching in the harbour beside the container cranes and naval piers, jaws lit orange, a tugboat for scale; the escaped Reserve raptor in a broken shock collar; four Mutant Toads (purple with goggles and a steel staff, orange in a hoodie with chain nunchaku, blue with twin katanas, red brawler with sai). **Flag:** the Toads' colour-and-weapon set fails the likeness test as drawn; SB-014 "The Brood" re-cuts them.
- **Earlier character art:** Dulce and the Dark Stalker sheets, an old city map and a Paradise Strip / Latin Town sketch. The director: "thats old art", "the character concept though is still viable" (D-64).
- **Bird's-eye city map prompt:** one image prompt of the whole city in Era 1 (no Era 2 items, no people, no text); to be replaced at map Gate 95.
- **Stock vehicle concept art prompts v2:** one prompt per vehicle for all 205 in roster v3 across eight categories (Japanese street cars, American muscle, European exotics, motorcycles, aircraft, boats, construction and industrial, service), each with its fictional maker's emblem, original designs only.
- **Vehicle roster v3:** 205 models in 31 classes, with in-world names and spawn turfs. Ten aircraft, boat and JDM models were renamed on 7 Dec (Part A, A2). Ruby (DOM-22, a possessed 1958 coupe) is canon. Programs never rename or re-body roster vehicles; they propose. Scripts name a vehicle by its in-world name or kind, never by the real-world model column.
- **Fashion "Road to 100" prompt:** a ready-made prompt for an outside AI to run the fashion layer as its own 100-gate program. It carries the existing fashion canon: six luxury houses (Maison Vellacourt, Ossian Grey, Sartoria Corvaglia, Nagare-Ya, Golden Needle Hall, Casa Solano), seven street labels (BLOCKSMITH, TIDEWRACK, HAMMERHAND, NULL SIGNAL, VELVET ROPE, COLD SHOULDER, THRIFT KING), six shoe companies (Updraft Athletic, Kazekiri, Halberton, Deadweight, Tallow & Hide, Nightjar), watchmakers (Aubertin & Fils, Tidecaster, Mainspring Brothers, Kurotetsu Tokei, Halcrow), Frostline Jewellers, the power grails, wear grades (Mint, Light, Carried, Worked, Relic), counterfeit grades (Street, Batch, Mirror, Ghost), and the fence ladder (pawnshop 30%, fence 50%, jeweller 70%, auction 90 to 300%).

---

## 11. How the work is run: the gated "Road to 100"

The director's process [DIRECTOR, D-44]: "the road to triple A, 1% at a time audit and allocate a task for each 1% ... 0% is not AAA, and 100% is full AAA quality, we do 1% at a time until we reach our goal ... make sure the work and fixes are real if its not fixed we stay at that 1% one critic blind who observes your goal, the work and tells you if its good, blind meaning fresh."

1. **100 gates per program.** Each gate has a deliverable and acceptance criteria written in advance.
2. **Blind critic.** Each attempt is reviewed by one fresh critic with no memory of the work, given only the gate's criteria, the program rules, the deliverable, earlier passed gates and the sources. Never the author's defence. A critic never reviews the same gate twice. Verdict: PASS, REVISE or INSUFFICIENT EVIDENCE.
3. **Honest progress.** Only passed gates count. A later change that breaks a passed gate reopens it and takes its point back.
4. **Large and medium issues are fixed; small ones go to a public ledger** [DIRECTOR]: "large to medium issues get fixed, small ones go on ledger, and we move to next percent, and we can fix later after we hit 100%"; "the goal is to work towards a complete draft. we are not trying to get perfection on first draft." The test: "If this stays as it is until the final repair pass, will a later gate be built wrong?" Yes means fix now.
5. **Public ledgers** for every program: findings ledger, audit log of every critic run, idea ledger with every vote.
6. **No blockers** [DIRECTOR, D-89 / MD-12]: "no blockers, you guys decide ill veto later if i see something i dont like." Every open question is decided by its working assumption, logged, and stands until vetoed.
7. **Ownership.** The story thread owns every story fact and the Era line. The map thread owns every place. The Era 2 program owns systems, numbers and catalogues. None edits another's files; conflicts go to a register.
8. **Sanitising is the director's job** (D-58). A hesitation is logged for her review, never cut.
9. **Research team after three failed reviews** [DIRECTOR, D-90, D-91]: four fresh agents (pattern researcher, outside researcher, criteria challenger, idea man), one diagnosis, one fix, rebuild. **Critics are Opus 5.5 at max effort, never Fable.** **Idea rounds** are voted by three blind critics (2 Yes and no No adopts). Full detail in Part A, A3.

---

## 12. What is open, what is next, and how to contribute

### 12.1 Open questions (working assumptions stand until the director rules)

- Final names: Conrad Thayer, Mayor Brightwell, the MY Good Standing, Ryo Takeda, Paloma (all *working*).
- The imprisoned "Mastermind CEO" of the GDD is treated as Thayer under a new plot.
- Whether the G-Mafia and the Sneakerheads are fixed as wildcards against the Purge (OD-09).
- Where exactly "Russia" sits (working: north end of the docks under the bluff).
- The many story places the map has asked the story to site (section 7.6).
- Era 2: whether sculpted sex or build changes stats or only looks; how many private islands exist; whether NPC champions can be sponsor-challenged; how Troop 66 competes in contact sub-games without a scout being hurt.
- Originality rows for the director: several GDD names (the "Night Stalker", "2 Fast 2 Familia", sneaker nicknames, cookie names) need fixes or her ruling.

### 12.2 What is next

- **Story (9 of 100):** pass Gate 10 (the remaining factions), then Gates 11 and 12, then Chapter 1 scripts.
- **Map (7 of 100):** pass Gate 8 (layers, attempt 2), then Era states, the grid, skyline, networks, and area-by-area gates.
- **Era 2 (7 of 100):** pass Gate 8 (the Era line), then multiplayer and persistence, the item database, the information rule, then the arms catalogues.
- **Street racing:** an outside-AI prompt exists (`racing-gpt/`).
- **Fashion:** the side program can run in an outside AI from its own prompt.

### 12.3 How to contribute (for an outside AI)

**Ground rules.**
1. **Do not change canon.** Anything marked [CANON], [DIRECTOR] or [DECIDED] is fixed. If your work needs a change, write it as a clearly flagged **proposal** with the reason.
2. **Respect ownership.** Story facts belong to the story; places belong to the map; numbers and systems belong to Era 2. If your idea needs a place, say what the place must hold and how big it must be, and leave the siting to the map.
3. **Respect the era line.** Nothing sci-fi or supernatural visible in Era 1. Say which era every idea belongs to.
4. **Original names only.** Run the naming rules (8.3) and the likeness test on everything you name. Write the screen line for each new name.
5. **Never sanitise.** Write characters as they would talk. If you hesitate, keep it and flag it for the director's review.
6. **Hard limits are absolute** (3.4).
7. **Nothing domestic or ordinary. No one-time events.** Everything you add recurs on the world clock.
8. **Numbers are placeholders but must add up.** Everything that makes the player stronger costs money; nothing rewards farming.
9. **Use the ID schemes** if you number things, and do not reuse the project's prefixes: use your own (for example `EXT-` for external ideas).

**Good tasks to hand an outside AI.**
- **Idea session.** "Act as an idea man. Pitch 15 to 30 ideas for [area / system]. For each: title, era, 'You know what would be cool if ...', how it plays (minute one, hour ten, hour fifty, customization), money and links, a second take, a canon and originality check, and where it lands." These go to the project's blind vote.
- **Blind critic.** "Act as a fresh blind critic. Here are the acceptance criteria and the deliverable. Return PASS or REVISE, each criterion met or not with evidence, required corrections (large or medium), and minor findings for the ledger."
- **Catalogue drafting.** Weapons by family, chrome parts, car parts, fashion items, with original names, stats as placeholders, price bands and how each is found.
- **Dialogue samples.** Barks, announcer calls and short exchanges for named characters, checked against the tone bible's three questions.
- **District art direction.** One-line intent, skyline logic and soul for a district, never domestic or ordinary, every tall building placed for a reason.
- **Fashion program.** Use the dedicated fashion prompt.

**Output format we can fold back in.**
```
## [Your ID] Title
Era: 1 / 2 / both
Owner it touches: story / map / Era 2
Status: proposal
What it is (2 to 4 sentences)
How it plays (minute one / hour ten / hour fifty / customization)
Money (what it costs, what it pays)
Links (other systems it touches)
Canon check (what it rests on; anything it would change, flagged)
Originality check (names screened; likeness test)
Where it lands (which gate or area)
```

---

## 13. Glossary of IDs

| Prefix | Program | Meaning |
| --- | --- | --- |
| D-nn | Story | The director's rulings (story, and many that bind everything) |
| OD-nn | Story | Open decisions |
| I-nnn | Story | Story idea man's ideas |
| DOS-nn | Story | Character dossiers |
| DOC-04 / DOC-05 | Story | Narrative rules / tone and voice bible and satire ledger |
| M-C1D, M-C1N, M-C1R, M-C2, M-C3 | Story | Missions (Chapter 1 Dulce, C-Note, Ryo; Chapters 2 and 3) |
| SF, FS, T-, PG, END | Story | Side stories, faction stories, territory items, postgame pools, endings |
| MD-nn | Map | The director's map rulings |
| FG-nn | Map | Fixed geography facts |
| MA-nn | Map | Areas |
| MG-nnn / MS-nnn / MP-nnn | Map | GDD map items / story locations / places |
| MI-nnn | Map | Map idea man's ideas |
| OQ-nn / MC-nn / MF-nnn | Map | Open questions / conflicts / findings |
| GEO-nn | Map | Macro geography features (Gate 6 draft) |
| XD-nn | Era 2 | The director's Era 2 rulings |
| ED-nnn | Era 2 | Decisions log: calls made under the no-blockers rule |
| XE-nn | Era 2 | Research-team escalations |
| XG-nnn / XO-nn / XQ-nn / XC-nn / XF-nnn | Era 2 | Content register / originality rows / open questions / conflicts / findings |
| SB-nnn | Era 2 | Sandbox idea man's ideas |
| C.1 to C.16 | GDD | Appendix C rough Era 2 concepts |

---

*End of passdown.*
