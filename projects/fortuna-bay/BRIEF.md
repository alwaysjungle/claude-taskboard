# Task brief: Fortuna Bay Concept Art Prompt Bible, v1

*Task T-002 on the claude-taskboard. Written 8 December 2026. All paths below are relative to `projects/fortuna-bay/` in this repo. Budget: one long session, about 4 to 5 hours. Use it all: depth and coverage matter more than speed. Do not stop early because "enough" prompts exist.*

## 1. What you are making

Fortuna Bay is an adult open-world crime game in design. The director (Rachel) has three gated design programs running elsewhere (story, map, Era 2 sandbox). **Your job is not to touch any of them.** Your job is a side deliverable that the project lacks: a complete, copy-paste-ready **concept art prompt bible** for the game's **people, factions and world bosses**, in the same format as the existing vehicle prompt pack.

Each prompt is a self-contained paragraph you could paste into any image generator, ending with a shared style block, exactly like `sources/concept_art/fortuna_bay_stock_vehicle_concept_art_prompts_v2.pdf` (read its "How to use this" page and three or four entries first; mirror its voice, structure and rigour).

## 2. Read first, in this order

1. `sources/briefing/fortuna_bay_passdown.md`: **Part B in full** (the game, tone, hard limits, cast, factions, naming rules, concept art). Part A only for A2 (latest rulings) and A4 (fixed limits). This is the master summary. Where it and a deeper source disagree, the deeper source wins, except that nothing overrides a [DIRECTOR] ruling or a hard limit.
2. `sources/concept_art/fortuna_bay_stock_vehicle_concept_art_prompts_v2.pdf`: the format to mirror.
3. `sources/era2-sandbox/gate-03_originality_bible.md`: the naming rules and **the likeness test (section A5)**. Every design you describe must pass it. Rows XO-01 onward are the binding renames and re-cuts (for example XO-03, The Brood).
4. Look at the reference images (open the PNGs): `sources/concept_art/world_bosses/*.png` and `sources/references/concept-art/*.png` (Dulce and the Dark Stalker sheets: the director says the art is old but "the character concept though is still viable", D-64).
5. Then dip into, as each part needs:
   - `sources/gdd/Fortuna_Bay_Master_GDD_v2_12.pdf` (world bosses, factions, enclaves, Appendix C.14 World Bosses & Trophies). The PDF is long: search it (`pdftotext` then grep) rather than reading it whole.
   - `sources/gdd/appendix_c_rough_concepts_v2_12.md` and `sources/gdd/appendix_d_era2_sandbox_content_v1.md` (SB-013 The Unlisted, seven new bosses; SB-014 The Brood).
   - `sources/story-gate10-drafts/` (snapshot of in-progress faction dossiers DOS-60 to DOS-92, **unreviewed drafts**: use them for look, colours, gear and membership, but treat every detail as provisional).
   - `sources/fashion/fortuna_bay_fashion_road_to_100_prompt.md` (the fictional fashion houses, street labels, shoe makers, watchmakers: dress characters in these, never real brands).
   - `sources/vehicles/fortuna_bay_vehicle_roster_v3.xlsx` (if a faction or character has a signature vehicle, name it by its in-world name from this roster; never rename one).
   - `sources/map/gate-07_district_layout.md` (only to pick a fitting backdrop for a key-art portrait; never invent or move a place).

### Character "look" details

The canonical dossiers for every named character (DOS-01 to DOS-59, DOS-92) live in a Claude Doc that was not copied here: https://claude.ai/artifact/CvzBrhnwoaDDtLv4J8wWy9 (tabs "Antagonist dossiers (Gate 6)", "Protagonist dossiers (Gate 7)", "Supporting cast dossiers (Gate 8)", "Faction dossiers (Gate 9)"; each card has a **Look** field). **If your session has the Claude Docs connector and can open that doc, read each card's Look field and build from it** (read tab by tab, not the whole doc). If it cannot, build from the passdown and the drafts, and for every visual detail not stated in a source, mark the prompt **[LOOK PROPOSED]** in its header and list the invented details in the review sheet (deliverable 9) so the story owner can reconcile them. Say in your Notes which route you took.

## 3. Deliverables

All files go in `projects/fortuna-bay/art-bible/` on your task branch `task/T-002-art-bible`. Markdown, one file per part. Every prompt gets an ID `EXT-ART-###` (sequential across the whole bible), a header line, a one-line source note, then the prompt in a blockquote. Header format:

`### EXT-ART-### · <Subject> · <sheet type>`
`Source: <DOS-/SB-/GDD page/XO- ids> · Era: 1 | 2 | both · Status: [CANON look] | [LOOK PROPOSED] | [PROPOSAL]`

0. **`00_style_guide.md`, the art bible.** The shared style blocks (one each for character sheets, faction lineups, emblem sheets, creature sheets and key-art portraits), written so a set rendered across tools reads as one game. The **Era line in pictures**: nothing science-fictional or supernatural visible in Era 1 art; what changes for Era 2. Colour language per great house and per district (from the sources). Camera and lens conventions per sheet type. A universal **negative block** (no real brands, logos, real people's likenesses, text, watermarks). The art-side likeness checklist (from the originality bible A5), and the hard-limits checklist (section 4 below).
1. **`01_leads.md`**: Dulce, Cedric "C-Note" Banks, Ryo Takeda. Five prompts each: full turnaround (front, side, back, three-quarter), expression sheet (six named expressions tied to his personality), outfit sheet (his Era 1 chapter looks; signature pieces from the fictional fashion houses), action-pose sheet, and a key-art portrait in his home district at a named time of day. Keep Dulce consistent with the existing sheet's concept.
2. **`02_antagonists.md`**: Conrad Thayer, Viktor "the Regulator" Krane, Mayor Brightwell, Evie Vance, Gill Bates, Ambrose. Four prompts each (turnaround, expressions, outfit, key-art portrait). Krane is "never seen plainly before the vault deck": also write one obscured "first glimpse" prompt for him. Gill Bates is a fictional parody: describe an original face and body, never the real person's likeness.
3. **`03_supporting_cast.md`**: all 44 supporting cards (DOS-10 to DOS-52 and DOS-92; DOS-40 is a council, treat it as a group lineup). Two prompts each: turnaround sheet and character portrait. Add a third (expression sheet) for the ten you judge most story-central, and say why.
4. **`04_great_houses.md`**: the six great houses plus the Chinchilla Kings (DOS-53 to DOS-59). Per house: a rank lineup sheet (boss, lieutenant, soldier, specialist, and a civilian front-business face), an **original emblem and colours sheet** (insignia, tattoos, hand signs, flags), a turf-dressing sheet (how their streets are marked: signage style, murals, shrines, without text), and a crew-vehicle livery prompt using a roster vehicle by its in-world name. The great houses are "played dead straight": no comedy in their art.
5. **`05_other_factions.md`**: every other faction in section 6.2 and 6.3 of the passdown and in the gate 10 drafts (BlackStone, the MY Good Standing's crew, Stein Island garrison, FBPD and the Loose Cannon Precinct, Boomers, Antifun, White Hoods, Cave Emirate, Bates Corporate Security, the label, First Fortuna Trust, the Annex, G-Mafia, Sneakerheads, Black Cats, Chosen Ones, Peninsula Club, the racing crews, Iron Hogs MC, Trailer Park, Billionaire Apex Club, Copper Tweakers, LARPers, Rugpull Boyz, Alpha Swole, Iron Cradle Scrappers, Purse-Head Moms, Las Tóxicas, Troop 66, the 4th Reich Chrononauts, Lab Coat Cabal, Men In Suits and the Disguised Aliens, Manbun E-Bike Gang, Redline, and any others you find). Per faction: lineup sheet and emblem sheet at minimum. Satire register applies here (section 4), but the joke is the faction's behaviour, never a group label.
6. **`06_world_bosses.md`**: (a) one **regeneration prompt** for each of the seven existing boss sheets that reproduces what the PNG shows, so the set can be re-rendered consistently, and for the four Toads, a note that they fail the likeness test as drawn; (b) **The Brood and the Plague Sensei** per XO-03 / SB-014 (The Gaff, Old Lantern, Wet Nurse, The Mute, and the Sensei as their blind jailer with a censer): individual sheets and a group sheet; (c) every other world boss in the GDD (C.14 and the boss sections) and SB-013 The Unlisted that has no art yet, each with a creature sheet and a lair key-art prompt. Apply every rename in the originality bible (franchise names such as "The Movie Kraken" or "Graboid" must not reach a prompt). Mark every boss Era 2 unless a source says otherwise. Add the trophy-mount view (head or full-body mount, C.14) for each boss.
7. **`07_index.csv`**: one row per prompt: `id,file,subject,sheet_type,source_ids,era,status,flags`.
8. **`08_compact_prompts.md`**: a short version (under 350 characters) of every prompt, for generators with tight limits, keyed by ID.
9. **`09_director_review.md`**: everything Rachel should look at: each [LOOK PROPOSED] detail you invented, each likeness-test near-miss and how you resolved it, each hard-limit or tone hesitation (keep the content, flag it; sanitising is her job, D-58), any source contradiction, and a top-ten list of the prompts you think will make the strongest images.

Target size: roughly 450 to 600 prompts in total. If time runs short, finish parts 0 to 4 and 6 fully before thinning part 5, and say what is left in your Notes.

## 4. Rules (binding)

- **Hard limits, absolute** (passdown 3.4 and A4): nothing shows or implies harm to a minor. **Imani "Mani" Banks is a minor**: depict her in ordinary age-appropriate clothes, neutral or confident poses, no weapons, nothing suggestive, no injury. **Troop 66 scouts are children**: their menace is staging (the red wagon, the cookie cartons, adult gangsters crossing the street to avoid them, the sash and hat), never a weapon in a child's hand, never a child hurt or threatened; never the real scouting organisation's uniform, colours, badges or product names. Gill Bates is never shown on Stein Island. Real-person parodies are original faces under their own names.
- **Era line**: nothing sci-fi or supernatural visible in Era 1 art. Era 2 subjects (bosses, chrome, aliens, Chrononauts, Brain-Link followers) say Era 2 in the header.
- **Originality**: no real brands, logos, makers, franchise characters, catchphrases or real people's likeness. Inspiration may be named only to steer proportions, as the vehicle pack does, and every prompt asks for an original design. Run the likeness test (no borrowed name, no two matching signature elements, no single calling card) on every character, emblem and creature.
- **Tone**: the director's equal-opportunity satire. Every group is roastable; none is drawn favoured or protected; the target is behaviour, hypocrisy and contradiction, never a label. The great houses are played straight. Not low-brow, not bullying, never sanitised. If you hesitate over a visual, keep it and flag it in deliverable 9.
- **Canon is read-only.** Never rename a character, faction or roster vehicle, and never change a canon fact to make a better picture. Write any change as a [PROPOSAL] in deliverable 9.
- **Stay in your lane.** Do not write story, dialogue, map places, Era 2 systems or numbers. Do not draft any program's gates. Draw what the sources already say.

## 5. Process

1. Claim T-002 on the board per `CLAUDE.md` (board changes on `main`), then create the branch `task/T-002-art-bible` for the deliverables. Never commit deliverables to `main`.
2. Write `00_style_guide.md` first and commit it.
3. Work part by part. **Commit and push the branch after each part** (or every 40 prompts in big parts), so nothing is lost if the session ends. Add a dated line to `tasks/T-002.md` Notes on `main` at each push.
4. When parts 0 to 9 are drafted, do a **review pass**: if you can launch subagents, give one fresh subagent (no memory of your work) the style guide, section 4 of this brief and one part at a time, and ask it to list every hard-limit, era-line, likeness or canon-name violation with evidence; fix every one. If you cannot, do it yourself with a written checklist, one part at a time. Record the review results at the end of `09_director_review.md`.
5. Finish per `CLAUDE.md`. In `tasks/T-002.md` **Result**, give the branch name, the prompt count per part, the route you took for look details, and what (if anything) is unfinished. Do not merge the branch into `main`; Rachel reviews it first.

## 6. Done means

- Every part file exists and every prompt is complete on its own (no "same as above").
- `07_index.csv` row count equals the number of prompts, and every ID is unique.
- The review pass is recorded and every violation it found is fixed.
- Everything is pushed to `task/T-002-art-bible`, and the board shows T-002 done.
