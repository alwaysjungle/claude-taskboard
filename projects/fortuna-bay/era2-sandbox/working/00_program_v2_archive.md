# Fortuna Bay Era 2 sandbox program (start here), version 2

Rachel's Era 2 sandbox program: the complete design of everything the player does in Fortuna Bay once the story ends, built under her 1% rule, the same way as the story program ("The Road to Triple A") and the map program (`fortuna-map/`). This file is the program's rules. The 100 gates are in `01_roadmap.md`. The public findings ledger is `02_findings_ledger.md`. The record of every critic run is `03_audit_log.md`. The standing idea man's public ledger is `working/sandbox_idea_ledger.md`. Version 1 of this file, the roadmap and Gate 1 are archived in `working/` (`*_v1_archive.md`); the changes are listed at the end of the roadmap. Gate deliverables are in `gates/`, critic reports and briefs in `reviews/gate-NN/`.

## 1. The goal, and what 100% means

Rachel asked for "serious content … layers and layers of play, easy to play hard to master, fully customizable, everything" in Era 2 (XD-01, section 7), then: "do it the same way we are doing the map and the story, so its indepth and well thought out" (XD-02), with "public ledger for each working thread" and "an iea man" for this thread (XD-03). She has since added the Bates body surgery (XD-04) and the island, broadcast and sponsor-challenge directions (XD-05).

**100% means an Era 2 design package that a game-design, systems and content team could build without inventing a rule, a control, a number, an item, a name, a brand, a progression step or a reward.** Concretely, at 100%:

1. Every Era 2 activity and system has a full design spec, and every competition has its broadcast presentation (XD-05): its rules and controls, its layers of play (minute one, hour ten, hour fifty), what the player customizes, how it progresses, how it fails and what that costs, what money buys in it and what it pays, and what stands of it in Era 1. "Every Era 2 activity and system" is the Era 2 content register of Gate 1 (XG rows): every GDD item that DOC-04 19.4 parks or places above the Era 1 line, every Appendix C system, every Era 2 activity in an adopted map idea, every adopted sandbox idea (SB-nnn) and every Rachel direction.
2. The catalogues are complete, with stats: every weapon family Rachel's "every known weapon in existence even ones of urban legend and experimental" asks for, with attachments, skins and ammunition; every bionic part; every car part and tuning parameter; every clothing house, street label, sneaker maker and collection; every world boss and hunt.
3. Every activity plays with the feel of the reference Rachel named for it (program R-5's list): Concrete Jam like the classic arcade two-on-two basketball game, street racing like the classic night-highway duel racer, a garage that "feels like changing parts in modern day racing game", dance with fighting-game combo inputs, skateboarding like the classic trick-skating games with an X-Games-style event, robot fights like the boxing-robot film, the death matches like the classic car-combat games, and invasions and feuds like souls-like games; each written to control and number level.
4. The economy is modelled on paper: earn rates per activity, every price band, every sink and upkeep, checked by a spreadsheet model so that the money purpose Rachel asked for (MD-04, MD-05 in the map program) holds across the whole sandbox.
5. Every name is original and cleared: no real trademark, model name, catchphrase, track name or franchise look, in this package or in the GDD items it carries (originality register, XO rows, all closed).
6. The systems meet: every pair of systems that touch each other has its rule written (the integration gates).
7. Every place the sandbox needs is requested from the map program and answered, and every story fact it rests on is checked against the story program.
8. The deliverables exist: the Era 2 design bible (the GDD appendix text), the item database spreadsheet, the economy model spreadsheet, and the art and audio briefs.
9. Every idea-man session is voted and recorded, and every adopted idea is carried by the gate it lands in.
10. The final repair pass has closed every finding in the ledger.

Implementation, code, art production, audio recording and playtesting are outside this program. Every check in it is a paper review, and is labelled as such. Nothing in this program writes story; where the sandbox needs a story fact that canon has not fixed, the program proposes and the story thread (or Rachel) decides.

## 2. The rules that bind every gate

**R-1. Story canon governs.** The story thread's canon (Canon baseline B10 and Rachel's directions D-01 onward; Story spine S6.3 or later; DOC-04, including 19.1's Era line and 19.4's home for every GDD item; DOC-05; adopted story ideas) outranks the GDD and Appendix C where they differ. This program never edits those files. A conflict is raised with the story thread and logged in `working/conflict_register.md` until it is answered.

**R-2. The map program owns places.** Every site, venue, route, habitat and store position belongs to the map program (`fortuna-map/`). This program says what a place must hold and how big it must be; the map places it. Adopted map ideas (MI-nnn) bind this program where they define an Era 2 activity's rules (for example MI-085's Bantam Circuit, MI-091's Ledger). A conflict with the map program is logged in the conflict register and raised with the map thread.

**R-3. Rachel's rulings in the GDD's Appendix C hold.** Appendix C is "NOT CANON. NOT LOCKED.", but the lines it marks as Rachel's call are her directions and bind this program: the robot club is robots only (C.5; story D-80, "yes only robot"), everything that makes you stronger costs money (C.6), certifications come only with the vehicle (C.7), you cannot walk in and win (C.8), car parts change stats (C.9), stores are distinct and robbable (C.10), street racing is the gang-challenge style (C.11), no farming (C.13), world bosses are big-game hunting with head or full-body mounts and the R-800 is the first trophy (C.14; see XC-03). C.12 (the Alibi Hotels) carries no such line and is raw input. Names in Appendix C are working names: C.16 lists "The Fur Coat Economy", "Turf Crash", "Deeds", "Bolt Club" and "The Alibi Hotels" as placeholders, and the story program calls the club "the Fist Club (robot fights, D-80)" until a name is set (XQ-10). The rest of Appendix C is raw input, judged gate by gate.

**R-4. The depth standard.** Every activity and system spec states, in this order: (a) minute one, what a new player does with no instruction beyond the world; (b) hour ten; (c) hour fifty, what mastery looks like and what separates the best players; (d) customization, what the player changes and how far; (e) stakes, what failure costs; (f) money, what it buys and what it pays (C.6); (g) links, which other systems it touches; (h) Era 1, what stands of it, grounded, before the seals open. A spec missing one of these is incomplete. Gate 2 fixes the template.

**R-5. Originality.** Mechanics and feel may echo the games, films and events Rachel has named, and only those plus general genre conventions: the arcade basketball game ("basket ball plays just like NBA jams", XD-01); the night-highway duel racer ("racing plays like tokyo extrem racing", XD-01); modern racing-game garages (XD-01); the combo-input action game for dance ("think ninja gaiden combos inputs but for dancing", map MD-01); the boxing-robot film for robot fights ("think reelsteel movie", MD-01); the trick-skating games and the extreme-sports event ("tony hawk style play", "an x -games type event", MD-01); the car-combat games for the death matches ("the demolition twisted metals death matches", MD-01); souls-like invasions and feuds ("similar to souls like games", MD-03). Gate 3 lists them. Every name, brand, logo, character, catchphrase, track, item and look is original. No real trademark or model name (gun, car, tuner, sneaker, clothing, watch, card, toy makers). Public-domain historic and legendary names (katana, urumi, Excalibur, Greek fire) are allowed. No character design maps one-for-one onto a franchise (C.16's Toads item is the precedent). Parodies of real people stay fictional characters under their own names. Gate 3 writes the naming bible and the register of flagged names; the register's rows stay open until Rachel rules on each.

**R-6. IDs.** Every ID in this program starts with "X", or is `SB-nnn`, so that it cannot be taken for a story or map ID: sources `XS-nn`, Rachel's sandbox directions `XD-nn`, Era 2 content register rows `XG-nnn`, originality register rows `XO-nn`, open questions `XQ-nn`, conflicts `XC-nn`, findings `XF-nnn`, sandbox ideas `SB-nnn`. Item IDs for catalogues (weapons, parts, clothing and the rest) are fixed at Gate 10. An ID is never reused or renumbered; a withdrawn ID is marked "not used". Story and map IDs are always cited with their scheme ("DOC-04 19.4 row 118", "story D-67", "map MI-085", "map FG-53").

**R-7. Honest progress.** Progress is reported only as verified gates out of 100. A gate counts only after a fresh critic passes it. A later change that breaks a passed gate's criteria reopens that gate and its point is taken back until a fresh critic confirms the fix.

**R-8. Hard limits carried from the story program.** No harm to minors anywhere, and nothing on Stein Island shows or implies it. Gill Bates is never on Stein Island. No Troop 66 scout is ever hurt (story D-59: "The one thing that stays is that no scout is ever hurt"; D-60: "if you accidently run one over they dont die, but now your on their radar"), and nobody recruits or partners with the troop (D-61: "you cannot recruit them, or partner with them in any missions they are a prop and obsticle during certain cases"). How the troop competes in contact and combat sub-games without a scout being hurt is XQ-11, Rachel's. The player's private island is never Stein Island. Parodies of real people stay fictional characters. Nothing science-fictional or supernatural is seen in Era 1 (DOC-04 19.1). Equal-opportunity satire: no group is drawn as favoured or protected (D-55 to D-58). Voice: everyone in this city is prejudiced and distrustful (D-70), and the criminals curse and are not sanitised (D-71); this binds every announcer, shoutcaster and incidental line the sandbox writes. The program does not sanitise: a hesitation about content is logged for Rachel, never cut (D-58); lazy, label-only jokes may be called lazy.

**R-9. When a source changes.** Trigger: a new GDD or Appendix C version, a new vehicle roster version, a story gate reopened or a canon revision past the one a row cites (story Audit log), a map gate passed or reopened, or a message from the story, map or GDD thread. Record: the next gate's record lists every row that cites the changed source and its new status ("pending" while open). Consequence: a passed gate whose criteria depend on a changed fact is reopened under R-7.

**R-10. Numbers are placeholders, but they add up.** Every price, stat and rate is a tuning placeholder, marked so once at the top of each deliverable. Placeholders must still be consistent: the same item has one price everywhere, stat ranges sum as the gate's model says, and the economy gates (4 and 92) check them against each other.

## 3. How a gate runs

1. **Work.** The author (this thread) writes the gate's deliverable to `gates/gate-NN_<name>.md` (and any spreadsheet beside it) against the gate's roadmap entry.
2. **Self-check.** The author checks the acceptance criteria and writes a record at the end of the deliverable: what changed, what was decided and on what source, what is proposed and waiting on whom, which idea-man ideas it carries.
3. **Blind review.** One fresh critic per attempt: a new session, Opus 5.5 at maximum effort (Rachel's standing direction for the story and map critics), never Fable, with no memory of the work. The critic gets a brief (`reviews/gate-NN/brief_aN.md`): the gate's roadmap entry, this program, the deliverable, earlier passed gates, earlier attempts' findings as facts to check, and the sources. It does not get the author's opinion, a defence or any instruction to approve. A critic never reviews the same gate twice. It judges against the roadmap entry, not the brief's summary of it.
4. **Verdict.** PASS, REVISE, or INSUFFICIENT EVIDENCE (the gate stays unpassed). The report, saved to `reviews/gate-NN/findings_aN.md`, has: the verdict; each acceptance criterion met or not, with evidence; required corrections, each with what a fix must show; minor findings; optional points; a check that earlier passed gates still stand; and what the critic read.
5. **Sorting findings.** Required (holds the gate): anything a later gate builds on, anything that contradicts canon, Rachel's rulings, the map program or a passed gate, a missing required item, a wrong number, a wrong quote, a breach of R-5 or R-8. Minor (ledger): a typo, a wording fault or a small omission nothing later builds on (Rachel's D-77 in the story program). Minor findings go on the public findings ledger and are fixed at Gate 98.
6. **Record.** The author enters the run in the audit log, every finding in the findings ledger, and the progress in section 6, the same hour.
7. **Revise.** After REVISE, the author fixes the work, writes a new version (the old one is archived in `working/`), and a new fresh critic reviews the whole gate again. Unchanged work is never resubmitted. A finding is closed by a correction, by a reasoned resolution the next critic sees and can reject, or by Rachel's scope decision. A criterion is never lowered to pass a gate.

After Rachel's authorization (XD-02), the author runs gate after gate without asking for each, reports after each attempt, and comes back to Rachel only for her rulings (open questions, originality register, scope).

## 4. The standing idea man

Rachel asked for "an iea man" for this thread (XD-03), as the map program has one (map MD-02). The idea man is a standing part of the program:

1. **Sessions.** The idea man runs a session before each phase of the roadmap opens, Phase 8 included (its ideas aimed at that phase's gates), and whenever Rachel gives a new brief. Each phase's integration gate (12, 28, 34, 46, 54, 76, 88) and Gate 94 confirm that the phase's session was voted and its adopted ideas carried (definition item 9). A session is 15 to 50 ideas. Session 1 (SB-001 to SB-048, three idea men in parallel, 7 December) answered XD-01 and is recorded in the idea ledger; its text is the raw input `gdd-notes/appendix_d_era2_sandbox_content_v1.md`.
2. **Form.** Each idea carries: Area, Era, the pitch, How it plays, Layers (minute one, hour ten, hour fifty, customization), Money and links, Second take, Canon and originality check, and **Where it lands** (the gate or gates that must carry it). The brief is `working/00_brief.md`, updated per session.
3. **The vote.** Three fresh blind critics (Opus 5.5, never Fable) vote Yes, Maybe or No on every idea, each in a different reading order, without seeing each other's votes or the idea man's sealed picks. A No starts "Conflict:" or "Harm:"; darkness or offensiveness is never a reason (D-58). The counting rule is fixed: **adopted** with at least two Yes and no No; **declined** with fewer than two Yes; **split, to Rachel** with at least two Yes and at least one No. Rachel can vote any idea in or out at any time, and her vote wins.
4. **What adoption means.** An adopted idea, with its critics' Fix lines, is a requirement of the gate its "Where it lands" names (criterion C0 g). It is not canon and never changes story canon or map placement; anything that would is raised with that thread.
5. **The ledger.** `working/sandbox_idea_ledger.md` is public: every idea, every vote and reason, the sealed picks, the index with a column for Rachel's vote.

## 5. Coordination

- **Story thread ("Plan the Road to AAA story").** Owns every story fact, the Era line (DOC-04 19.1), the postgame (PG-03 pools) and what the city shows when the seals open. This program raises conflicts and requests; it never writes into the story plan doc.
- **Map thread (`fortuna-map/`).** Owns every place. This program sends it a site request for each place a spec needs (Gate 93 closes them all) and reads its adopted MI ideas as requirements.
- **GDD thread ("Add Era 2 sandbox systems to GDD").** Owns the GDD file and Appendix C. This program's final text goes into the GDD only at Gate 97, after the gates it rests on pass (XD-02's coordinator note: hold the GDD fold-in until gates pass).

## 5a. Sources (fixed list; a gate may add to it with a record)

| ID | Source | Where |
| --- | --- | --- |
| XS-01 | Master GDD v2.12, sections 1 to 12 (page numbers cited from the v2.4 footers) and Appendix C | `/mnt/project-files/Fortuna_Bay_Master_GDD_v2_12.pdf` |
| XS-02 | GDD Appendix C v2.12, C.1 to C.16 (text) | `/mnt/project-files/gdd-notes/appendix_c_rough_concepts_v2_12.md` |
| XS-03 | Vehicle roster v3 | `/mnt/project-files/fortuna_bay_vehicle_roster_v3.xlsx` |
| XS-04 | DOC-04 narrative rules, section 19 (19.1 the Era line; 19.3 "No Funny Money"; 19.4 every GDD item and its home). Local copy rev 197; live tab rev 212 on 7 December | `road-to-triple-a/working/doc04_revision4_2_rev197.md`; story plan doc node `648151ff-c947` |
| XS-05 | Story spine S6.3 and canon baseline B10 | Story plan doc nodes `3330ec3b-158a`, `1ee36d04-18e0` |
| XS-06 | Rachel's story directions D-55 onward (D-58, D-67, D-77, D-80, D-81 among them) | `road-to-triple-a/working/pending_directions_b11.md` |
| XS-07 | DOC-05 tone and voice bible and satire ledger | Story plan doc nodes `b38ca3ae-af7d`, `b1b49551-5ce2` |
| XS-08 | The story Audit log (which story gates stand) | Story plan doc node `8c1a53cd-1880` |
| XS-09 | Map program: program, roadmap, Gate 1 baseline (its section H lists what Appendix C needs from the map) | `fortuna-map/00_program.md`, `01_roadmap.md`, `gates/gate-01_map_baseline.md` |
| XS-10 | Map idea ledger (adopted MI ideas) | `fortuna-map/working/map_idea_ledger.md` |
| XS-11 | Sandbox idea session 1 (SB-001 to SB-048), the raw input, with critics' fixes applied | `gdd-notes/appendix_d_era2_sandbox_content_v1.md`; votes in `working/sandbox_idea_ledger.md` |
| XS-12 | World-boss concept sheets | `concept_art/world_bosses/` |
| XS-13 | Vehicle concept-art prompts | `concept_art/fortuna_bay_stock_vehicle_concept_art_prompts_v2.pdf` |

The story plan doc is the Claude Doc `609e301b-ff55-4e23-a48d-9b348012f98c`. Critics read it with `mcp__Claude_Docs__read` and never write to it.

## 6. Progress (public)

| Date (UTC) | Verified gates | Note |
| --- | --- | --- |
| 2026-12-07 | 0 of 100 | Program, roadmap, ledgers and Gate 1 baseline written; idea session 1 recorded; Gate 1 attempt 1 in review |
| 2026-12-07 | 0 of 100 | Gate 1 attempt 1 REVISE (12 required, 15 minor). Program and roadmap at version 2, Gate 1 at version 2 (all 12 fixed; Rachel's XD-04 and XD-05 folded in); attempt 2 in review |
| 2026-12-07 | 0 of 100 | Gate 1 attempt 2 REVISE (11 required, 18 minor; 8 of attempt 1's 12 confirmed fixed). Gate 1 version 3 in progress |

## 7. Rachel's sandbox directions (XD), verbatim

| ID | Direction | Source |
| --- | --- | --- |
| XD-01 | "create a thread that fleshes out the era 2 content, listen i want serious content, i want each game to have layers and layers of play, easy to play hard to master, fully customizable, everything, every known weapon in existence even ones of urban legend and experimental, basket ball plays just like NBA jams, racing plays like tokyo extrem racing, customimzation in a garage feels like changing parts in modern day racing game, weapon addons, skins, etc everything even sneakerscollectables,etc entire real colthign lines that you would want to wear and buy, this is just a snippet bring in an idea guy for this, this includes big game hunting "world bosses" types of crimes, bionic body parts, etc, you fill in thegaps in not remembering, flesh them out and think of new things to add." | Rachel, 7 Dec 2026 03:32Z |
| XD-02 | "i wasnt clear do it the same way we are doing the map and the story, so its indepth and well thought out" | Rachel, 7 Dec 2026 03:52Z |
| XD-03 | "remember public ledger for each working thread, and add an iea man to the era 2 thread" | Rachel, 7 Dec 2026 03:53Z |
| XD-04 | "bates pharmasuticals will extreme cometic surgery, were you can literally change anything even your gender, not in the political way but like scifi way lol, basically a cannon way to change your appearance if you want, want to be black and 6foot 2, bates pharma gots you, it wont be cheap million easy to do it" | Rachel, 7 Dec 2026 04:06Z |
| XD-05 | "the peak of wealth must be elon rich is owning an island lol. most expensive plot, also all even competition have to have the comentators and replays etc, camera flashing people cheering, etc, to add aura and excitment builds that feel that your competing for something, find a player competing, got enogh money and gear you can challenge that player mid game by paying the event sponsor bates pharmasuticals, and troll the host lol. all though he may kill you after the game lol." The rest of the same message is for the map program ("tell the map designers i want interesting map … tell the idea man his job is to make sure the map has soul") and is the map thread's | Rachel, 7 Dec 2026 04:17Z |

Rachel's earlier rulings that bind this program are carried by reference: story D-58 (no sanitising), D-67 (the GDD's sections 6 to 8 activities are all Era 2), D-77 (small findings go to the ledger), D-80 (robot fights only), D-81 (dance and skate competitions Era 2, moves learnable any time); map MD-01, MD-03, MD-04, MD-05 (immersion, bases and invasions, money with a purpose, trophies); and the Appendix C calls (R-3).

**How XD-01 to XD-05 are read (author's reading). Readings 2, 3, 5 and 8 to 10 change what later gates build, so they go to Rachel as XQ-06, XQ-13, XQ-14, XQ-20 to XQ-22; readings 1, 4, 6 and 7 restate her words as structure and need no ruling.**
1. "layers and layers of play, easy to play hard to master, fully customizable": the depth standard R-4, applied to every spec.
2. "every known weapon in existence even ones of urban legend and experimental": every weapon family in history is covered, with representative items per family, plus experimental and legendary weapons; "every known weapon" is read as every family and every notable type, not every real model (real model names are barred by R-5).
3. "basket ball plays just like NBA jams" and "racing plays like tokyo extrem racing": the mechanics and feel of those games are the target; names, characters and catchphrases are original (R-5).
4. "customimzation in a garage feels like changing parts in modern day racing game": part-by-part install, tuning and visual customization at the level of current racing games.
5. "weapon addons, skins", "sneakerscollectables", "entire real colthign lines that you would want to wear and buy": full catalogues with original houses and labels a player would want in real life.
6. "big game hunting "world bosses"", "types of crimes", "bionic body parts": each gets its own phase.
7. "you fill in thegaps … think of new things to add": the idea man's standing brief, and the gap check at each integration gate.
8. XD-04, Bates body sculpting: a complete in-canon change of appearance (height, build, skin tone, sex, face, anything), presented as Era 2 science-fiction body technology sold by Bates Pharmaceuticals, not as a statement; priced from $1M (C.6 sink). It is Era 2 because it is above DOC-04 19.1's ceiling. Owned by Gate 33, tied to the bionics of Gates 29 to 31. To confirm with Rachel: whether a change of sex or build also changes stats or only looks (XQ-20).
9. XD-05, the island: a private island is the top plot size, above the skyscraper (C.3), and "the peak of wealth". Its site is the map program's to place; it is never Stein Island or the Supermax island (R-8). Gates 87 and 89 own it; how many islands exist is XQ-21.
10. XD-05, broadcast and sponsor challenges: every competition gets commentators, replays, camera flashes and a cheering crowd (a presentation layer every game spec must carry, Gate 74); a player with enough money and gear can pay the event sponsor, Bates Pharmaceuticals, to challenge a competing player mid-event in that player's world and troll the host, who may come after them afterwards (Gates 9 and 74). Whether the challenge is player-against-player only or also against NPC champions is XQ-22.

