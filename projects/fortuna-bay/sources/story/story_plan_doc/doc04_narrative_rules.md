# Narrative rules and behaviour policies (DOC-04)

This tab is DOC-04, written at Gate 4: the rules that every mission, conversation and line pool in the package follows, so that no script has to invent its own. It holds the recurring narrative systems SYS-01 to SYS-09 and SYS-12 to SYS-18 of Inventory (version 2.8); the mission dossier template and the script format (SYS-14); the method that keeps world facts apart from character knowledge, which DOC-07 applies at Gate 11; the sorting of both GDDs into Era 1 and Era 2, with a home for every GDD item (SYS-15); one fully worked sample mission and two worked pool sheets; and the missions and parts the rules were tried on, with what that found. SYS-10 and SYS-11 (the alliance and the territory approaches) are written at Gate 58, and SYS-19 and SYS-21 (Troop 66, and the G-Mafia on the street) at Gate 10; section 20 holds their places and says what those gates must fit. It rests on Canon baseline B10 with Rachel’s directions D-55 to D-78, Story spine draft 6 (S6.3) and Inventory (version 2.8). It has passed nothing until the Audit log says so.

Sections: 1 How to read it. 2 The mission dossier template. 3 The script format. 4 Failure (SYS-01). 5 Interruption and abandonment (SYS-02). 6 Retry and checkpoints (SYS-03). 7 Delayed return and recaps (SYS-04). 8 Replay (SYS-05). 9 Dialogue behaviour (SYS-12). 10 Mission order and availability, with arc parts and the other parts outside missions (SYS-06). 11 Who the player plays in Chapter 2 (SYS-07). 12 Survivor variants (SYS-08). 13 The quiet hunt (SYS-09). 14 Callbacks and acknowledgments (SYS-13). 15 Phone, contacts and messages (SYS-16). 16 Postgame availability (SYS-17). 17 The Purge’s answer and Curfew Night (SYS-18). 18 World facts and character knowledge. 19 Era 1 and Era 2 (SYS-15). 20 Places held for Gates 10 and 58. 21 Every behaviour in Rachel’s brief, and its rule. 22 Worked samples: M-C1D-21 Pivoting, and two pool sheets. 23 The rules tried on three missions, two arc parts and two cases of parts outside missions. 24 What this document changed elsewhere.

## 1. How to read it

**Which rule wins.** Where two rules meet, the higher one in this list wins.

1. The fixed limits. Stein Island never shows or implies harm to minors; parodies of real people are fictional characters with their own names; Gill Bates is never placed on Stein Island (baseline section 9). No Troop 66 scout, and no minor, is ever hurt: a scout who is run over or knocked down gets back up unhurt (D-59, D-60). No failure, retry, fallback, systemic event or line written under this document may break them.
2. Rachel’s directions and the Canon baseline, then the Story spine.
3. A rule this document marks **fixed**. No dossier may change it.
4. A mission’s own dossier, where this document gives a default and marks it **dossier may set**.
5. This document’s defaults.

A script gate that needs something this document forbids opens a defect (DOC-18) so that this document is revised through the change log. It does not write its own exception.

**Decided here.** Where a rule settles something that the spine and the inventory leave open, it says “decided here”. Those are my decisions, made at Gate 4 because the roadmap gives them to this gate. A later gate that needs a different answer reopens this document through the change log, and Rachel can overrule any of them.

**Terms.**

| Term | Meaning |
| --- | --- |
| Item | Anything with an inventory ID. |
| Mission | An item whose ID begins M-, T-, W-, L- or P-; for these rules also each encounter of a Strangers and Freaks story (SF) or a faction chain (FS), and the postgame mission PG-05. M-C3-22 is a mission whose parts are all played inside the breakout routes, so it has no objective of its own (10.1, Hosted parts). A hustle run (ACT-07) is not a mission: it is systemic (10.1; section 5). |
| Part | A scene (.S), branching conversation (.C) or line pool (.L) listed under an item. |
| Arc part | A scene or conversation listed under a side-story arc (SA-01 to SA-13). It is not a mission: section 10.6 gives its rules. |
| Part outside missions | A scene or conversation listed under an item that is neither a mission nor an arc: the endings (END-D, END-N, END-R), PG-01, PG-04, PG-07, the leads’ conversations between missions (TX-01 to TX-03), Troop 66’s scenes (TX-22) and the Second Chance in Chapter 3 (TX-24). It is not a mission and not a pool: section 10.7 gives its rules. |
| Scene | A part the player watches or plays without choosing words. It may hold an action choice, a decision the player makes by doing something, written like a dialogue choice (section 3). Every row of a scene is either watched or in play, and its part header says which (section 3). |
| Watched | A block of rows during which the player has no control: he only watches. Watched rows can be skipped (section 9). |
| Conversation | A part in which the player chooses what is said, or which the player can walk away from. |
| In play | A block of rows of a scene or conversation that plays while the player keeps control (driving, walking, fighting, racing). In-play rows are never skipped by the scene skip; only skip-ahead passes them, after three fails (section 6). |
| Pool | An .L part: a set of units that play when something triggers them (barks, banter, calls, messages, radio, television, songs, epilogue cards), with the rules for choosing among them. A unit is one line, or several lines that play together in order (section 3). |
| Version | A part written for one survivor (/D, /N, /R) or for one killer and victim pair (/D-N and the other five). In a part that can play before the survivor is chosen in M-C2-20, /D, /N and /R select the man played instead (section 3, Versions). |
| Objective | One instruction to the player, with its own line in TX-12. |
| Checkpoint | A point inside a mission from which a retry, or a loaded save, starts. |
| Quit the game | Leaving the game from the pause menu, or a crash. On loading, play resumes where section 5 says. |
| Leave a mission | Giving up a mission from its retry screen and going back to free roam. Section 5 says when it is offered and what it keeps. |
| Fail | An end of an attempt that the story does not keep. It rewinds (section 4). |
| Canon outcome | A result the story keeps, recorded by a choice in the register (CH). |
| Story state | Everything a later line may read: choices (CH), mission progress (section 10), world facts and character knowledge (section 18). A mission-local value (LOCAL) lasts only to the end of its mission and is never read outside it. A breakout setup step (SETUP) lasts until the breakout ends (section 4). |
| Systemic state | What a systemic event is doing now: the quiet hunt’s stage, the step of the Purge’s response, whether the player is wanted. Pools may read it (section 3); it is never story state and nothing keeps it. |
| Window | The span of play in which an item can be started. |
| Sequence | Missions played back to back with no free roam between them. |
| Point of no return | The start of a mission that closes a window. The game warns first (section 10). |
| Free roam | Play outside any mission. |
| Era 1, Era 2 | Section 19. |

## 2. The mission dossier template (SYS-14)

Every mission has one dossier, written at the gate that writes its script and placed in that gate’s script tab before its parts. A side story or faction chain has one dossier for its three encounters: fields 1 to 8 and 24 to 28 once for the story, fields 9 to 23 once for each encounter. Every field is filled. “None” is an answer only where it is true and the field says why.

| No. | Field | What it holds |
| --- | --- | --- |
| 1 | ID and title | As the inventory has them. The dossier never changes them. |
| 2 | Gate, chapter and era | The gate that writes it, its chapter, and its era (section 19): every mission is Era 1 except M-C3-14 and the postgame, which play in the first days of Era 2. |
| 3 | Status and assumptions | The inventory’s status, and every assumption mark the item carries (A-nn) with what changes in this mission if the assumption falls. |
| 4 | Purpose | What the mission does for the story in one or two sentences: the spine beat it plays, and the arcs (SA) it moves, or “Arcs: none” with the reason. |
| 5 | Motivation | Why the man played does it, in his own terms, and why now. |
| 6 | Prerequisites and trigger | The mission progress, choices and windows that open it (section 10), and what starts it: a contact, a place marker, a phone call, or the end of the mission before it in a sequence. |
| 7 | Plays as | Chapter 1: the block’s lead. Chapter 2: the man played at each objective, and the switch points (section 11). Chapter 3: the survivor, with what differs for each (section 12). |
| 8 | Versions | Its survivor or pair versions, part by part, as the inventory lists them. |
| 9 | Window and order | When it can be started and when that closes; whether it belongs to a sequence; whether its start is a point of no return, and what it closes (section 10). |
| 10 | Opening | How it begins: the first part, its first row, where the player is and who is there. |
| 11 | Objective flow | The objectives in order (OBJ 1, OBJ 2 and on), each with what the player does, the parts that play in it and its TX-12 line. Where the flow splits by survivor, approach or choice, each branch is given to the row where it rejoins. OBJ 1 is the mission’s open line (section 3), shown in free roam before its first row, unless the mission starts inside a sequence. |
| 12 | Supported approaches | Every way of doing the mission the design supports (talk, stealth, force, drive), the LOCAL value each sets, the rows that read it, and any approach that changes a canon outcome. |
| 13 | Parts | Every part the inventory lists for it, with its budget and versions, its entry condition and where it plays in the flow; and every arc part its arc sheet places inside it (section 10.6), marked “played here, owned by SA-nn”, and every part outside missions placed inside it (10.7), marked “played here, owned by” its item; and every part of another mission hosted in it (10.1, Hosted parts), marked “hosted here, owned by” that mission. A mission whose part another mission hosts lists that part here with each host and the point in it. A dossier never adds or drops a part: a missing part goes into the inventory first, through the change log. |
| 14 | Decisions | Every decision the player makes: dialogue choices, action choices and outcomes decided by how a section is played. For each: its options, what it sets (a CH value or a LOCAL value), when it is committed (section 6) and, where a skippable section decides it, its skip value (section 6). |
| 15 | Success outcomes | What counts as success and every way to reach it, each with the state it leaves. |
| 16 | Failure outcomes | Every fail condition with its TX-12 fail line, and whether it rewinds (the rule) or is one of the canon outcomes section 4 allows. |
| 17 | Interruption | What happens if play is interrupted at each point: by the player pausing (play resumes in place), quitting the game or leaving the mission (section 5); by the world (police, the quiet hunt, the Purge, the G-Mafia’s crews, Troop 66), which reaches a mission only where this field names it; and in each in-play conversation, with its resume points (section 9). |
| 18 | Abandonment | The mission area, the warning line, and what leaving it does (section 5); or “cannot be abandoned”, with the reason. |
| 19 | Retry and checkpoints | Every checkpoint by objective, and at each one what plays again after a fail there and after a save is loaded there; the retry lines; and every section skip-ahead can pass, with its skip value, which is one fixed outcome the dossier names, never what a failed attempt chose (section 6). |
| 20 | Replay | Which state a replay reads and anything that plays differently in it (section 8). |
| 21 | Debrief | The part or rows that close the job: who says what about how it went, and which rows read how it was done. |
| 22 | Consequences | Every state change it makes: choices set, mission progress, world facts made true, knowledge gained (who learns what), money or property the story counts, windows opened and closed. |
| 23 | Closure | How it ends for the player: the last row, the one place the player is left, what opens next, and its TX-13 recap. |
| 24 | Callbacks | Owed: every later item and part that must acknowledge or pay off something this mission sets, with what it owes. Received: every earlier choice or event this mission acknowledges, with the row that does it (section 14). |
| 25 | Phone and messages | Calls and texts that start, interrupt or follow it, with where they are written (section 15). |
| 26 | Documents shown | Every document on screen, written in full in the script (TX-21). |
| 27 | Knowledge | What each speaker must know on entry for the lines to be true, and what each learns, by row (section 18). |
| 28 | Checks | Era: nothing above the Era 1 line (section 19). The fixed limits. Vehicles: every vehicle the mission names, by its roster ID (section 3, rule 3). Rachel’s voice rules: which prejudice each speaker shows, in his own words (D-70); where the swearing falls and what it does, and, for any speaker who does not swear, why that is his voice and not caution (D-71). The creative standard’s points as they bear on this mission. |

The sample in section 22 fills every field.

**Arc sheets and part sheets.** A side-story arc has an arc sheet in place of a dossier; its format is in section 10.6, item 9. An item that is neither a mission nor an arc but has scenes or conversations has a part sheet; its format is in section 10.7, item 8.

## 3. The script format (SYS-14)

**Where scripts live.** Each script gate writes one script tab. In it each mission has its dossier and then its parts, in the order the objective flow plays them. Each arc has its arc sheet and then its own parts (section 10.6). Each item with parts outside missions has its part sheet and then those parts (10.7). Every pool, which is every .L part, has a pool sheet (below). A TX item’s scenes and conversations (.S, .C) are not pools: they sit under its part sheet.

**Part header.** Each part opens with its ID, kind and inventory title as a heading, then one line giving: budget; versions; where it plays (the objective, or “opening”, “debrief”); entry condition (the state under which it plays at all, or “always”); speakers, by speaker ID; place; and, for a scene, which rows are watched and which are in play, by row range, so that every row of a scene falls in exactly one of the two (section 1, terms). A conversation’s header says whether it is in play and whether the player can walk away from it (section 9).

**Rows.** Each part is one table with five columns.

| Column | What it holds |
| --- | --- |
| Row | The row’s number inside the part: 010, 020, 030 and on, in steps of ten so that a later insertion takes a free number between. The row’s full ID is the part ID and the number, M-C1D-21.C1.040. A version row adds its tag, C4.040/N. A published number is never reused or renumbered. |
| If | The condition under which the row plays, empty when it always plays on its path. Conditions are written only in the forms listed below under “Conditions”, joined by AND, OR and NOT. |
| Speaker | The speaker ID in capitals, as the dossier lists the cast: DULCE, C-NOTE, RYO, PALOMA. A speaker heard through a phone or a speaker is written DULCE (phone), and a message he sends DULCE (text) or DULCE (email). Five words are not speakers: CHOICE and ACTION open a decision; DIRECTION is what is seen or done, in the present tense and as few words as can be built from; DOC is a document on screen; SYSTEM is a state change with no line. |
| Line | The exact words as they are spoken or shown. A delivery note goes in square brackets at the start, only where the words alone would mislead: \[under his breath\]. A line spoken in another language is written in that language, followed by its English subtitle, both at the script’s gate. A caption differs from the words spoken in one place only, because an adopted idea makes the difference the point: Lil Glitch’s “Don’t.” in M-C1N-13, captioned “\[mumbles\]” (I-097, adopted by the critics’ vote, D-78). The row gives the words spoken in Line and the caption in a note in square brackets, \[captioned: mumbles\]. Where the player has turned on the game’s accessibility captions, the caption gives the word spoken, so no player who reads rather than hears is denied it. That is my reading of I-097’s critics, decided here: the first asks for the word to be captioned for deaf players in Chapter 3, the third for the accessibility pass the joke needs, and giving the word from M-C1N-13 on, in Chapter 1, does both, since no deaf player then waits two chapters for a word every hearing player has. Dialogue and on-screen text are American English, because Fortuna Bay is an American city (decided here); the dossiers and every tab’s own prose keep this package’s spelling. |
| Then | Where play goes next and what changes, only in the forms listed below under “Then forms”. Several forms in one cell are separated by semicolons, and a destination, if there is one, comes last. Empty means the next row. |

**Conditions** (the If column; fixed). Only these forms:

- A choice that holds one fact: `CH-36 = promoted`, `CH-07 ≠ count-first`. A choice value is the register’s word for it (DOC-06), lower case with hyphens.
- A choice that holds more than one fact: the register gives it named fields, and a row reads one field at a time: `CH-14.asked = <value>`, `CH-14.promised = yes`. A field whose values the register puts in order may be compared: `CH-42.stage ≥ 3`. A field or choice that holds a set is read by membership: `CH-21 HAS W-05`, `CH-15.freed HAS TEAGUE`. The choices of this kind today, and the fields the register is to give them, are: CH-13 (one field for each man who can die, `CH-13.N`, saying how he died; only the two dead men’s are set); CH-14 (`asked`, `promised`); CH-15 (`exit`, the route that finished; `setups`, the setup steps used; `freed`; `left`); CH-16 (`name`, given or not given: whether the survivor says his own name for the harbour log in T-LI-CQ1.C1, I-138); CH-21 (a set of the wildcards recruited, which for W-09 holds the group that came over); CH-24 (`benny`, `pops`, `nana`); CH-42 (`stage`, ordered; `cookie`, yes or no); CH-43 (`taken`, yes or no; `lost`, how the crew lost him). DOC-06 confirms or renames the fields at Gate 11 through the change log, and the values are its words. A choice that may never be set is read with `UNSET CH-41`. A choice may hold a whole value and fields both (CH-16 today). The whole value and each field are set and read separately (decided here): `SET CH-16 = conquered` sets the whole value only, and `SET CH-16.name = given` the field only; `CH-16 = conquered`, `UNSET CH-16` and an `ELSE` after a condition on the whole value test the whole value only, whatever its fields hold; `CH-16.name = given` tests the field only. Setting a field never sets the whole value, so a survivor who finished T-LI-CQ1 but not T-LI-CQ2 has `CH-16.name` set and CH-16 unset, and M-C3-07’s first rows mark Little Italy not reached (10.4, item 5). A field is read only under the whole value that gives it meaning: Little Italy’s conquered card in END-EP.L1 reads `CH-16.name` under `CH-16 = conquered`, and no other row reads it (the inventory’s CH-16 and END-EP.L1).
- Mission progress: `DONE M-C1D-20`, `MISSED M-C2-21`.
- Mission-local and breakout values: `LOCAL approach = stairs`; `SETUP M-C3-18.2` (a breakout setup step is finished: section 4).
- Who is played and who survived: `PLAYED = R`, the man the player is playing, in every chapter: in Chapter 1 the block’s lead; in Chapter 2 the man played at that moment (section 11); from M-C2-20 on the survivor, so that from then `PLAYED` and `SURVIVOR` always agree. `SURVIVOR = N`, from M-C2-20 on (CH-12). Inside a part the inventory gives versions, rows for one man are written with tags (/N), never with `PLAYED =` or `SURVIVOR =` (Versions, below). The conditions are used in an entry condition (T-RU-O.S1: `SURVIVOR = D OR SURVIVOR = N`), and in parts with no versions, such as pools, where a line must still differ by the man: a pool that plays in more than one chapter, such as TX-09’s, aims a line at one man with `PLAYED` (decided here).
- Knowledge: `KNOWS PALOMA KF-031` (section 18).
- The era: `ERA = 2`.
- The systemic states, which are never story state, read in pools, and in a mission’s rows only where its field 17 names that system: `HUNT STAGE = 2` and `SPOTTED` (section 13, for the man played on the ground he is on); `PURGE STEP = 3`, or `PURGE STEP ≥ 2` (section 17); `WANTED`. Gate 10 adds the forms for Troop 66’s radar and the G-Mafia’s street crews in 20.3 and 20.4.
- `ELSE`.

**Then forms** (fixed). Only these:

- Destinations: `→ C1.090` (a row of another part); `→ 250` (a row of the same part); `→ S2` (the start of a part); `→ END-D.C1` (the start of a part of another item, which is placed or hosted at this point: 10.1, Hosted parts, and 10.7), whose exit row then holds `→ RETURN`, which hands play back to the row after the one that sent it (decided here); `→ EXIT A`; `→ S2 AT <place>` (play stays with the player, under the objective just begun, until he reaches the place, which the dossier’s objective flow names; then S2 starts); `→ END` (the mission ends; field 23 says where the player is and what opens).
- Progress and state: `OBJ 2` (the objective begins and its TX-12 line shows); `SET CH-36 = promoted`, `SET CH-14.promised = yes`; `ADD W-05 TO CH-21`, `ADD TEAGUE TO CH-15.freed` (a choice or field that holds a set gains a member; nothing removes one, and SET is never used on a set); `SET LOCAL retraction = joke`; `SETUP M-C3-18.2` (a breakout setup step is finished); `TRUE WF-012` (a world fact becomes true here); `LEARNS FOUNDER-2 KF-031`, or with several holders, `LEARNS DULCE, FOUNDER-1 KF-031` (section 18); `DONE`.
- Interruption, repetition and fallback marks: `CHECKPOINT`; `RESUME`; `RESUME LINE`; `WALK-AWAY LINE`; `RETURN LINE`; `REQUIRED`; `ONCE`; `REPEATABLE`; `REPEAT`; `DROP`; `CHAPTER 1 ONLY` (sections 6 and 9); `ELSE no line` (below).
- Knowledge marks: `[BELIEF: WF-012]` and `[LIE: WF-012]` (section 18).
- In pool sheets only: `ON T2`, `UNIT 010–050`, `FALLBACK`, `STORY CALL` (below).

**Choices.** A row whose speaker is CHOICE (words) or ACTION (a deed) opens a decision. Its Line cell says who decides and, for a timed choice, the time and the option taken if the player does nothing. The options follow as rows lettered a), b), c), with the same speaker word as the row that opens them, each Line being the option as the player sees it, six words at most, and each Then giving its destination and state change. An option row counts as a line, because the player reads it; the row that opens the decision does not (below). A choice always has an option for every way the player can answer, including silence where the timer allows it. An option row may carry a condition, and is then offered only when it holds; every choice keeps at least two options in every state that can reach it (decided here). A hub whose options are used up one by one, such as the order of Curfew Night’s fronts, offers no choice once one option is left: play goes straight to it (decided here). The scene skip never passes a CHOICE or ACTION row (section 9). Skip-ahead never passes a CHOICE row, or an ACTION row whose options set a choice (CH); it may pass an ACTION row whose options set nothing but LOCAL values, a play decision such as the stairs or the elevator, and the dossier then names its skip value (section 6; field 14).

**Paths and exits.** Every path ends at an EXIT row that names where play goes: the next objective, the next part, or the end of the mission. Every exit is named in the dossier’s objective flow. Branches may rejoin at any row once the consequences they promised are kept in state, so that a row after the join can read them (M18: “branches may reconnect when their promised consequences are preserved”).

**Conditions always have an else** (fixed). A row with a condition has, for the same slot on the same path, a row with the other conditions or ELSE, or the mark `ELSE no line` in its Then cell with the reason after it, which says that nothing plays in the other case and why that is right.

**Versions.** One table serves every version of a part. A row tagged /D, /N or /R (or a pair tag) plays only in that version; an untagged row is shared and must be true in every version (section 12). In a part that can play before M-C2-20, such as ACT-06.L2, the lines for each lead, a tag selects the man played (`PLAYED`), whatever the chapter; from M-C2-20 on that man is the survivor, so the tag selects the survivor’s version (decided here). Rows play in number order. A tagged row with its own number adds to its version; a tagged row with the same number as an untagged row replaces that row in its version.

**In-play marks.** In an in-play block, RESUME marks a row from which the block can restart after an interruption; RESUME LINE marks a speaker’s resume line, which plays only when the block restarts and never in the normal flow; and REQUIRED marks a row that must be heard (section 9). Every speaker who can be cut off in an in-play block has a resume line, in the block or in his pool for that chapter (section 9). ONCE marks a row that plays only the first time its place is reached in a save: on a retry it gives way to its ELSE row or to nothing (section 6), and a replay, which keeps nothing, plays it as the first time (section 8). In a free-roam conversation, WALK-AWAY LINE and RETURN LINE mark the lines section 9 gives the other speaker when the player walks off and when he comes back.

**What counts as a line.** Every row whose speaker is a character or DOC counts toward the part’s budget (A-07), and so does every option row (a lettered row under a CHOICE or ACTION row). DIRECTION and SYSTEM rows do not, and neither does the CHOICE or ACTION row that opens a decision.

**Pool sheets** (fixed). A pool (every .L part) has a sheet in three parts.

1. **The trigger table**, one row for each trigger the pool answers: its number (T1, T2 and on, inside the sheet); what fires it, as an event the game reports (a fight starts, the man played is recognised, a drive begins with all three men in one car, a step of the Purge’s response begins, the player has been idle for thirty seconds, the epilogue reaches a card); who speaks; its priority tier (section 9), or “none” for a trigger of written units; how it chooses, Draw or By state (below); its cooldown, the minutes of play before this trigger plays another unit of this pool (ten for barks unless the sheet sets another); and the units on it. One pool may answer triggers at different tiers.
2. **The row table**, with the five columns above. The If cell holds conditions (above). Every row is a unit of one, unless it opens a longer unit (below). A unit’s first row has a Then cell that opens with the trigger the unit answers, `ON T2`, followed by any marks: `UNIT 010–050`, `ONCE`, `CHAPTER 1 ONLY`, `FALLBACK`, `STORY CALL`, `[BELIEF: …]` or `[LIE: …]`. A pool row never has a destination. A pool sets no story state: no SET, ADD, TRUE or LEARNS (decided here). Whatever a call or a message tells a man that a later line relies on is also said in a scene or an objective line (section 15).
3. **The checks**: dossier field 28’s checks for the pool’s speakers (the era, the fixed limits, D-70 and D-71, and for any speaker who does not swear, why that is his voice and not caution, and the vehicles: every vehicle the pool names, by its roster ID, as field 28 lists a mission’s (rule 3)), and how each trigger is covered in every state that can fire it.

**Units** (fixed). A unit is what one firing of a trigger plays. A bark is a unit of one row. An exchange between two or more speakers, a call, a text or an email, a radio or television item, a press statement, a song and an epilogue card are units of several rows, which play together in number order, each row by its own speaker. A unit of several rows is written as consecutive rows. Its first row’s Then cell opens it, `ON T1; UNIT 010–050`, naming its first and last rows, and that row’s If cell is the condition of the whole unit. A row inside a unit has no ON. It may carry a condition only with its ELSE row in the same unit, or `ELSE no line` with the reason, so that a line can differ by state while the unit keeps its order. Its Then cell is empty or holds `RESUME LINE` (the line a speaker says on going on after an interruption, which plays only then, never in the normal flow, at most one for each speaker in a unit) or a knowledge mark. A unit never holds a CHOICE or ACTION row: a call or a message in which the player chooses is a conversation, written in a mission, an arc or a part outside missions (10.6, 10.7), never in a pool (decided here). In a call the caller is written VANCE (phone), and the man played speaks as himself. A text or an email is the sender’s rows, LEV (text), and the man’s answer, if he sends one, is his own rows. An epilogue card is DOC rows. A song is its singer’s rows, line by line. `STORY CALL` marks a call whose timing moves the story; section 15 gives its rules, and every other call in a pool is optional.

**How a pool chooses a unit** (fixed). When a trigger fires, the eligible units are those on it whose first row’s If holds. A trigger that chooses by **Draw** plays one unit drawn at random, with equal chances, from the eligible units that have not played since the trigger last ran through all of its eligible units; when all have played, the round starts again (section 9, repetition). There are no weights: a unit that must be heard more often is written as its own trigger, or marked ONCE where it should be heard once. A trigger that chooses **By state** has exactly one eligible unit in every state that can fire it, because its units’ conditions exclude each other and together cover every such state, and it plays that unit. By state is used where the state decides what is said and nothing is random, as for an epilogue card or a call that answers one choice. A FALLBACK unit is eligible only when no other unit on its trigger is. Every trigger has, in every state that can fire it, at least one eligible unit: a unit with no condition, units whose conditions together cover every such state, or a FALLBACK unit; otherwise the trigger table says “ELSE no line” for it and why. A unit that names something variable (a district, a survivor, an ally) is written once for each value it can take (section 9). Section 22 has two worked pool sheets: barks (22.2) and exchanges (22.3).

**Objective and recap text** (TX-12, TX-13; fixed). Each mission has one TX-12 set and one TX-13 recap: each main, territory, wildcard, first-army, racing-crew and Purge-faction mission, each encounter of a side story or faction chain, and PG-05, because each of these is a mission for these rules (section 1). The one exception is M-C3-22, whose parts are all hosted by the breakout routes and which has no objective, open line or recap of its own (10.1, Hosted parts). Both sit at the end of the mission’s script, and the inventory counts them so (Inventory, version 2.5). A mission that needs more than its budget raises it in the change log (A-07).

- **The TX-12 set** holds, in this order: one objective line for each objective, the first of which, OBJ 1, is the mission’s open line; one fail line for each fail condition the dossier lists; the abandonment warning, unless the mission cannot be abandoned; the retry lines (section 6); the point-of-no-return warning where the mission’s start closes a window (section 10), and the warning that says what a commitment costs where the mission commits the player to one (20.1 and 20.2); and, in M-C3-04’s set only, the open phase’s main objective line, which stands in for the open lines while several required items are open at once (section 7). **The open line** is shown in free roam while the mission is OPEN, before its first row, and points the player to its trigger; the script has no OBJ row for it. The open line of the next required item is what section 7 calls the main objective line. A mission that starts inside a sequence has no open line, and its OBJ 1 begins at a row like any other objective (decided here). Checkpoint text is the objective line of the objective under way at the checkpoint: it shows again when play resumes there from a loaded save. A checkpoint has no line of its own (decided here). A checkpoint at which no objective is under way has no checkpoint text: one before the mission’s first objective inside it, because the opening plays again from it, and one in a closing scene after the last objective has ended (section 5). The prompt that a mission cannot start while the player is wanted, hunted or on a call names no character, place or event, so it is interface text, not TX-12 (section 5).
- **The TX-13 recap** is three lines: (1) where the man’s story stands when the mission becomes open (section 10.1); (2) why he goes into it, as he knows it when the mission becomes open, which for M-C2-21 is after its C1 has played (10.3, item 5), never what he learns inside it; (3) the last thing the player did in its thread. It is shown only while its mission is OPEN or STARTED, never before it opens and never once it is DONE (section 7), so it must be true at every moment of that span: its lines say only what was true when the mission became open, in words nothing inside the mission can make false (the past tense, or facts the mission does not change). Section 18, rule 3 holds: only what the man played knows.

**Documents** (TX-21). A document on screen is written as DOC rows: the first gives its kind and title, and a DIRECTION row says what it looks like; then every line of text on it, in order, as the player can read it. A document the inventory gives a TX-21 part (TX-21.L1 to L12) counts toward that part’s budget. Any other document is written in the part that shows it and counts toward that part’s budget (decided here).

**Rules every script keeps** (fixed).

1. No summary, placeholder, “write later” note, unfilled branch or broken reference.
2. Names come from the baseline, the dossiers or the inventory. A character the inventory has as a role without a name (the night manager, the founders, the reporter) speaks under a role ID (NIGHT-MANAGER, FOUNDER-1) until Gate 8 names them, and no line names them before then; the name then replaces the ID without changing a line.
3. Every vehicle named is a roster ID (baseline section 5): the DIRECTION row that brings it on names its ID, and field 28 lists every vehicle the mission names by its ID, as the sample does (JDM-09). Besides a vehicle the roster has no entry for yet (below), the one exception is a vehicle that only one character drives, that the player never drives and that the roster does not list: its owner’s dossier describes it once and every script names it the same way (decided here). Today that is only the Dark Stalker’s Beak (DOS-52; M-C2-21.S3; 19.4, row 144). The roster is the living doc “Fortuna Bay: Vehicle Roster”, version 3: Rachel’s street vehicles under their IDs (D-73), and the aircraft (AIR), boats (SEA), service and commercial road vehicles (SVC) and construction and industrial machines (IND) added at her word, “just add it yourselves and update the roster living doc” (D-74). Its entries are canon unless she changes them, and the questions it lists as open are hers. A script names a roster vehicle by its in-world name or by its kind, never by the roster’s column of real-world models (decided here). A vehicle the story needs that the roster has no entry for yet (today there is none) is named by its kind and by whose it is, never with a make, model or marque that no one has decided, and a vessel the canon already names keeps its name (the Second Chance, the MY Good Standing) (decided here). Named by its kind, a vehicle is fully written, not a placeholder. Inventory checks section N gives each vehicle the package needs outside Rachel’s street cars and motorcycles, with its roster ID or, where the roster has none yet, the entry asked of the roster doc; when the roster adds one, its ID is entered through the change log, and the dossiers and DIRECTION rows that describe the vehicle take that ID.
4. Every line is written in the package; nothing is generated (section 9).
5. Every speaker shows the city’s prejudice and distrust of other groups in his own words, the leads included, and the label is never the whole joke (D-70; the script standard, point 7).
6. These are criminals and psychopaths, and they talk like it (D-71). Swearing is used with skill: where the man would curse, he curses, and the word does work in the line, its rhythm, its menace, its contempt or its laugh. It is never filler, and never a tic stuck on every line. Nothing is sanitized: no line is cleaned up, softened or cut because it is foul, cruel or offensive. A speaker who does not swear is a choice his voice sheet makes (Gates 5 to 10 require every voice sheet to say how its speaker swears, or why he does not) and the dossier’s field 28 names, never a way of keeping a script clean. A speaker with no dossier, and so no voice sheet, such as the reporter in section 22, has the reason in the checks of the part he speaks in (field 28, or the pool sheet’s checks), as section 22 gives it. This rule fixes no character’s voice: each man’s is his voice sheet’s (Gates 5 to 10). Dulce’s personality is modelled on Pablo Escobar’s, by Rachel’s direction (D-72, her answer to review log entry 18), and on his personality only: his name, look, history and story beats stay his own. Gate 7 writes his voice sheet from it, and section 22’s lines for him follow it (section 24). A criminal who talks like a press release is a defect.
7. The creative standard in the Program tab: distinct voices, no softened lines, no forced quips, no chores.

## 4. Failure: what rewinds and what becomes canon (SYS-01)

**The rule** (fixed). A fail rewinds. The game returns to the last checkpoint (section 6), and the story keeps nothing from the failed attempt: no choice, mission progress, world fact, knowledge, death, money or property that the attempt made. The world never mentions a fail afterwards. M18 asks each mission to define whether failures rewind or become part of canon; this section defines it for every kind, and a dossier lists its own fail conditions under it.

**What can be a fail.** A dossier picks its fail conditions from this list and gives each a TX-12 line:

1. The man played dies.
2. He is arrested or taken, unless the dossier makes being taken part of the flow.
3. A protected character dies. Every named character in the mission whose death the inventory does not give it is protected, and so is every minor, always.
4. A target escapes, or something the mission needs is lost or destroyed.
5. Cover is blown, where the dossier makes cover a condition.
6. The mission area is abandoned (section 5).
7. A time limit runs out, where the dossier sets one.
8. The player breaks a condition the mission states, such as killing a man he was sent to talk to.

**Canon outcomes are not fails** (fixed). A mission keeps a result the player could have bettered only when the register has a choice for it. That result is reached by finishing the mission, never by failing it. The canon outcomes the inventory now has are: whether the player caught Benny pocketing from a heist (CH-06); the count, clean or bloody (CH-09); how the crew leaves the wedding (CH-11) and the Peninsula (CH-34); the breakout’s way out, the setup steps used, and who was freed or left behind (CH-15); each territory’s outcome (CH-16 to CH-20); the wildcards recruited (CH-21); Lev’s race, won, lost or thrown (CH-41; thrown since revision 4.3, D-75, I-030: the player lifts in the last sector to let Lev win and finishes behind, as the inventory’s CH-41 sets it, with the author’s reading of how a lift is told from driving the road, against the racing line’s trace for the last sector, which Gate 61 sets for T-RU-O.S1 and Gate 94 for PG-05); Birdwatching, taken or not and how the crew lost him (CH-43); and the radar stage (CH-42, under SYS-19). A bloody count is a success that sets CH-09 to bloody; the count fails only when the crew is caught or the money is lost.

**Contests the story lets you lose** (fixed). A race, fight or other contest is a fail when it is lost, unless the register gives it a choice whose outcomes include losing. Only Lev’s race does today (CH-41: T-RU-O.S1 for a Dulce or C-Note survivor; PG-05 for Ryo). PG-05’s rematch, for a Dulce or C-Note survivor, can be lost in the same way but sets nothing: its loss rows play, PG-05 is DONE either way, and CH-41 keeps the result of the race in Chapter 3 (decided here). Ryo’s race home with Benny in M-C1R-15.S2 is the same kind (I-139, adopted by the critics’ vote, D-78): the player may win it, or lift in the last corner and let Benny win; its loss rows play, M-C1R-15 is DONE either way, and it sets nothing and is read nowhere. A loss of that kind plays its loss rows and goes on. It is never retried, except in a replay, which keeps nothing (section 8). Inside such a contest, a wreck, leaving the course or giving up counts as losing it, and the man walks away from a wreck unhurt enough to go on. Nothing else can end it: while it runs its rivals cannot be harmed, no police respond and no systemic event reaches it (decided here). So its only ends are the finish and a loss, and no fail can be used to run it again. A pause resumes in place, mid-race, as every pause does (section 5). Quitting the game or a crash before the finish resumes, on loading, at the checkpoint before the contest, and the race is run again from its start: the result is committed only at the finish (section 6). That is accepted (decided here): it costs the player the race so far, the story never knows, and it is the only way a race the story lets you lose is run twice outside a replay. The contest cannot be left from a retry screen, because losing it is never a fail. A mission whose success is to lose says so as its success outcome: in SF-06 the thrown race is the success and winning it is the fail.

**Fail scenes.** A mission may have a scene that plays when one fail happens, before the rewind. M-C2-21.S7 is one: the Dark Stalker catches the crew and hangs them from a gargoyle, and then the retry comes. A fail scene keeps nothing; no later line mentions it; only that mission’s own retry lines may acknowledge it.

**By kind of content.**

| Content | Rule |
| --- | --- |
| Chapter 1 and Chapter 2 missions | Fails rewind. The only results kept are the canon outcomes above. |
| The kill: M-C2-15 and M-C2-16 (fixed) | The chosen man kills both men by his own hand (D-01; R-04) and cannot die here. If a dossier gives either door a struggle, losing it rewinds to that door. Neither victim can live: their deaths are the scenes’ content, not a result the player can miss. |
| The breakout: M-C3-16 to M-C3-21 (fixed) | Each route’s dossier divides it into setup steps, each ending at a checkpoint, and a last step that is the way out. A setup step is finished when its objective is complete, and is then kept (`SETUP M-C3-18.2`) until the breakout ends, whether or not its route is ever finished. Any other route’s rows may read it, each with its ELSE (section 3): a power cut made on one route can blind the cameras on another. A failed step rewinds to its route’s last checkpoint and keeps nothing of the failed attempt; finished steps stay finished. The breakout ends when one route’s last step is finished, and CH-15 records that route (its exit), every setup step finished on any route (its setups), and who was freed or left behind. So the routes can be mixed, as the spine and D-04 ask, and the mix is kept. |
| Chapter 3 core missions | Fails rewind. Thayer’s end (CH-31), the Mayor and the archive (CH-29), Vance (CH-30), and what the survivor does for each of the dead men’s people (CH-22 to CH-24) are choices, not fails. |
| Territory items, wildcards, first-army and racing-crew missions, missions against the Purge’s factions | Fails rewind. A territory’s outcome is set by its chain’s second mission, at its last row, and kept when that mission is DONE (10.4, item 5); nothing a failed attempt did counts toward it. |
| Curfew Night (M-C3-07, M-C3-08) (fixed) | Each front is its own checkpointed section, and a lost front rewinds to its start. No front can be lost for good: the night ends with the alliance still standing (spine §4). |
| Crime Doesn’t Pay (M-C3-09 to M-C3-12) | Fails rewind. On the vault deck nobody fires (spine §4): the player has no weapon there, so there is nothing to fail (decided here; Gate 80 writes it as a conversation). |
| Side stories, faction chains, PG-05 | Fails rewind to the encounter’s last checkpoint. |
| Hustle runs (ACT-07) | Not missions (section 1). Death or arrest on a run is a free-roam fail (below): the run is lost, nothing of it is kept, and no retry line plays (section 5). |
| Parts outside missions (10.7) | Nothing in one can fail, except TX-22’s scenes, where the man’s death is a free-roam fail (20.3; 10.7, item 4). One played inside a mission follows that mission’s rules. |
| Free roam (fixed) | Death or arrest in free roam is never canon in any chapter. The player is put back at the nearest safe place the chapter allows (section 5), with no scene and no line that mentions it; no character ever learns of it. In Chapter 2 this is what keeps three dead men dead: an arrest the story kept would expose them. Any cost in money is a matter for the game’s design, outside this package. What the player does to anyone in free roam (civilians, police, a house’s men, an ally’s men) changes no story state either: no house, ally or wildcard is lost or offended by it, their men fight back as the game’s design has them do, and no line acknowledges it beyond the reactive barks of section 9 (decided here). |
| Systemic events: the quiet hunt (section 13), the Purge’s response (section 17), the G-Mafia’s street crews (SYS-21) and Troop 66’s radar (SYS-19) | None sets story state unless its own SYS says so. SYS-19 and SYS-21 say which of their outcomes rewind and which become canon at Gate 10, under this section; until then none is canon except CH-42, which SYS-19 sets. |

**Named characters in free roam** (fixed). A named character appears in free roam only where the player cannot harm him, or not at all, so that no story death can happen outside a mission. Minors are never placed where anyone can harm them, in any state.

## 5. Interruption and abandonment (SYS-02)

**Interrupted by the player** (fixed). One rule each, which every other section and every dossier follows.

- **Pause** stops everything at once, and play resumes in place: nothing rewinds and nothing replays, except the one line the pause cut, which plays again from its start. This holds in a race the story lets you lose as everywhere else (section 4).
- **Quitting the game, or a crash,** during a mission: on loading, the player is at the last checkpoint of that mission, with everything before it kept, committed choices included (section 6). During a sequence, he is at the last checkpoint inside the sequence, and free roam does not open until the sequence ends. During free roam, or during an arc part or another part outside missions played between missions: at the last save (sections 10.6 and 10.7).
- On loading, the TX-13 recap shows (section 7), then the objective line of the objective under way at that checkpoint (section 3). What was said before the checkpoint is not said again (section 6).

**Leaving a mission** (fixed). A mission’s retry screen offers to leave it only while two things hold: the mission is not part of a sequence, and nothing has been committed in it since it started (no choice and no breakout setup step: section 6). Leaving then returns the mission to its trigger, not started, keeping nothing of any attempt; when it is started again its opening plays again, and its watched rows can be skipped (section 9). Once a mission has committed anything, its retry screen offers only the retry and, where section 6 allows it, skip-ahead. The player can still quit the game, and on loading he is at the checkpoint after the commitment. So a committed choice is never asked again and never undone, and a mission that has committed one is always finished before anything else is played (decided here). The routes of the breakout are the one exception inside a sequence: a route can be left from its retry screen, or by walking out of its area, back into the hub (M-C3-01); its finished setup steps stay finished, and starting the route again resumes after the last of them (section 4).

**Interrupted by the world.** Inside a mission, the systemic events of free roam are switched off: police heat is the mission’s own, and the quiet hunt (section 13), the Purge’s response (section 17), the G-Mafia’s street crews (SYS-21) and Troop 66’s radar (SYS-19) reach a mission only where its dossier names them, in field 17, with the rows that play (fixed). The same holds while an arc part plays (section 10.6). Outside a mission, a mission or an arc part cannot be started while the player is wanted, hunted or on a call: its trigger stays where it is, and the game shows the prompt “Lose the heat first”, which names no character, place or event and is interface text (decided here). Menu and button words (Retry, Skip, Leave, Quit) are interface text too, outside this package; any line that names a character, place or event is narrative text in TX-12 or TX-13.

**When systemic events meet in free roam** (decided here). The quiet hunt’s attempts (section 13), a G-Mafia crew’s attack (SYS-21) and a stage event of Troop 66’s radar (SYS-19) never run together: while one runs, the others do not start, and one that would have started waits until the first has ended and the player is out of the area. Police heat and the Purge’s response (section 17) are never held back. When the police respond, the hunters break off (section 13) and a G-Mafia crew scatters; how a radar stage event meets the police is SYS-19’s, at Gate 10. Their lines keep the tiers of section 9.

**Abandoning a mission.** A dossier gives the mission area (field 18). Crossing its edge plays the abandonment warning (TX-12). Coming back within twenty seconds cancels it; otherwise the attempt fails with the abandonment fail line, and section 4 applies: it rewinds to the last checkpoint, and the retry screen offers what this section allows. A mission that plays in a closed place or inside a sequence has no edge to cross, and its dossier says “cannot be abandoned”.

**Abandoning a side story or a chain.** The same, encounter by encounter, because each encounter is a mission. The story stays at the encounter it had reached and stays open while its window does.

**Hustle runs** (ACT-07; decided here). A run is systemic, not a mission (10.1). The client says where and what in a spoken unit of ACT-07’s pool; the map marker is interface, and a run has no objective line, recap, checkpoint or retry, so it has no TX-12 or TX-13 and none is counted for it. Leaving the run’s area or dropping the job ends the run: the client’s walk-off unit plays, nothing is paid and nothing is kept. Death or arrest on a run is a free-roam fail (section 4). A run sets no story state, so a run left unfinished changes nothing; what runs pay is the economy’s, outside this package (19.3). Its pool’s units read only who the man is and when: the man played or the survivor (`PLAYED`, and ACT-07.L5’s version tags) and the era (`ERA = 2`, for the survivor’s own hustle in the postgame: section 16), so that the client speaks to the man in front of him. Nothing a run does is read anywhere (decided here).

**Left unfinished.** An item started and not finished when its window closes is MISSED (section 10). Its encounters that were finished keep what they set, because they are DONE; nothing is kept of an encounter that was not finished, and no choice can be committed in one, because a mission that has committed a choice cannot be left (above). Later content reads only DONE or MISSED, never how far an item got, unless the register names a choice for it.

**Safe places.** Where a free-roam fail puts the player (section 4): Chapter 1, the base of the block’s lead that his first missions establish (his dossier at Gate 7 names it); Chapter 2, aboard the Second Chance (from M-C2-18); Chapter 3, aboard the Second Chance until Curfew Night, and in the postgame the place PG-08 names. Before a base exists, the player returns to the start of the mission he is about to play.

**Walking away from a conversation.** Section 9.

**At a point of no return.** If the player starts a mission that closes a window while a side story or chain is under way (started, and not finished), the game asks first. If he goes on, the encounter is closed as its window says (section 10). A hustle run under way ends, as if left (above). An arc part due before that mission plays first (section 10.6).

## 6. Retry and checkpoints (SYS-03)

**Where checkpoints go** (fixed; a dossier may add more).

1. At the start of every objective that begins after a scene or a conversation, so that a retry never plays a long scene again.
2. Immediately after every decision that sets a choice (CH), so that a retry never asks a choice again and never undoes one.
3. Before every set piece the dossier names.
4. At the start of each Curfew Night front and of each scene or conversation of Crime Doesn’t Pay (M-C3-09 to M-C3-12).

**When a choice is committed** (fixed). A dialogue or action choice is committed at the checkpoint that follows it, which rule 2 puts straight after it. An outcome decided by how a section is played (CH-06, CH-09, CH-11, CH-15, CH-34, CH-41, CH-43) is committed when the objective that decides it is complete; a fail before then leaves it undecided. CH-06 is decided across four missions, M-C1R-04 to M-C1R-07: each heist’s dossier names the objective in which Benny can be caught, and the first catch commits it; if none does, it is committed as not caught when M-C1R-07 is DONE. A breakout setup step is committed when its objective is complete (section 4). Once anything is committed in a mission, it can no longer be left (section 5).

**What plays again on a retry, and after a load** (fixed). The retry starts at the checkpoint, and so does a loaded save (section 5). Scenes and conversations that ended before it do not play again; one retry line (TX-12) true at that checkpoint plays instead, never the same one twice in a row. A retry from the mission’s first checkpoint, before anything has played, plays no retry line: the opening plays again. Rows inside the section being retried play again in full, except rows marked ONCE (a line that only works the first time, such as a joke about the plan), which on a retry give way to their ELSE row or to nothing. An in-play conversation restarts from the place in it where the checkpoint fell. After a load, no retry line plays; the TX-13 recap and the objective line show instead (sections 3 and 7).

**Skip-ahead** (fixed). After three fails at the same checkpoint, the retry screen offers to skip to the next checkpoint. It is offered only for in-play rows of a driving, chase, shooting, stealth or fight section; never for watched rows, which have the scene skip (section 9); never for a conversation, a CHOICE row, or an ACTION row whose options set a choice (CH); and never for a contest the story lets you lose (section 4), so Lev’s race can be neither skipped nor passed. A skipped section counts as done: every SET, SETUP, TRUE, LEARNS, OBJ and DONE in it applies, and its REQUIRED rows play at the next quiet moment. Where the section decides a canon outcome by how it is played, or holds a play decision, an ACTION row whose options set only a LOCAL value that a later row reads (section 3), the dossier names the skip value: one fixed outcome, with all its content, never what a failed attempt chose, because a fail keeps nothing (section 4). No line ever mentions a skip.

**Retry lines** (TX-12). Each retry line is true at every checkpoint a retry of its mission can start from, or its Use in the TX-12 table names the checkpoints it is true at. Every checkpoint a retry starts from has at least two lines true at it, so that a second retry does not repeat the first. The same holds for each encounter of a side story or chain. A character present says them, or they are on-screen text when nobody is. They never blame the player and never joke about dying (D-41). The failure screen (I-135, adopted by the critics’ vote, D-78). When an attempt fails, the failure screen shows, from the top: one word of the Bond’s banking language on a filing slip, by chapter, WRITTEN OFF in Chapter 1, CONFIRMED in Chapter 2 and SETTLED in Chapter 3; beneath the word, the TX-12 fail line of the condition that failed (section 4), as I-135’s critics ask; and below them the interface words sections 5 and 6 allow (Retry, Skip, Leave). I-135 calls it the death screen; because every fail condition comes to the same screen, the word stands on it whatever failed (decided here). On the vault deck nobody fires and there is no slip: the fail line shows alone. Retry burns the slip from the corner, and the retry starts at its checkpoint, where one retry line true there plays, as above; a retry line is never on the failure screen. The three words are fixed interface text, never explained, and are the bank’s word for the death, not a joke about it.

## 7. Delayed return and recaps (SYS-04)

**When a recap shows** (fixed). A TX-13 recap is shown only while its mission is OPEN or STARTED, which is the span section 3 makes it true for.

1. On loading a save. If the save is inside a mission: that mission’s TX-13, then the objective line of the objective under way at the checkpoint. If it is in free roam: the TX-13 of the next required item, the one the main objective line points to, then that line. Where more than one required item is open at once (Chapter 3’s open phase), no recap shows, only the open phase’s main objective line, which M-C3-04’s TX-12 set holds and which is true for the whole phase (decided here). In the postgame nothing is required, and no recap or main objective line shows.
2. Before an item starts, or goes on after one of its parts has played and it has waited on the map (Birdwatching after M-C2-21.C1; a side story or chain between encounters), when three or more other items have been completed since the last thing played in its own thread (its prerequisite, its own last part, or the story’s or chain’s previous encounter): the TX-13 of the mission about to play, which for a side story or chain is that encounter’s own.

An arc part has no recap (section 10.6). A recap is text over the loading view, and the player can skip it. It is not voiced unless Gate 97 voices it.

**What a recap may say** (fixed). Only what the man played knows and the player has seen, as it stood when the mission opened (section 3); never a secret not yet shown; never what he learns inside the mission; never the outcome of a choice the item does not read. Where it reads a choice, it has a line for each outcome, inside TX-13’s budget or with the budget raised (A-07). Chapter 3 recaps have their three survivor lines as well.

**Story time moves only when a mission ends** (fixed). Free roam takes no story time. No character remarks that the player is late, no deadline expires while he roams, and every countdown (Ryo’s forty-eight hours, the gala’s one night, the three weeks to Maturity Day) is counted in missions. A mission’s opening is true however long the player roamed before it, and is dated by the chronology (DOC-08), not by the clock. It plays at the time of day its opening gives (field 10), whatever the free-roam clock shows when it starts.

**Countdowns** (fixed). Some stretches are too tight for anything else. From the end of M-C1R-02 to the end of M-C1R-09 (the forty-eight hours, until the debt is paid), only the next main mission, travel and Pops’s garage (ACT-08) are open; Ryo’s side stories and hustles wait. The kill night (M-C2-13 to M-C2-17), the Annex (M-C3-15 to M-C3-01), and Curfew Night with Maturity Day (M-C3-07 to M-C3-13) are sequences, with no free roam.

**Coming back to a conversation.** Section 9.

## 8. Replay (SYS-05)

1. Every finished mission, and every finished encounter of a side story or chain, can be replayed from the mission list, in any chapter and in the postgame (fixed). M-C3-22, whose parts are all hosted, has no replay of its own: each of its conversations is replayed with the route that hosts it (10.1, Hosted parts).
2. A replay changes nothing: no choice, progress, world fact, knowledge, money or property is kept, and the save is untouched (fixed).
3. A replay reads the story state as it stood when the player first started that mission. Inside it the player may decide differently and sees what that does inside the mission; nothing comes out of it.
4. Its versions are the player’s own: a replay plays his survivor’s version and his pair, never another save’s. A Chapter 1 or Chapter 2 replay brings back the men as they were then, the dead ones included.
5. A contest the story lets you lose (Lev’s race) can be won, lost or thrown in a replay without effect.
6. Each mission of a sequence is replayed on its own, from its own opening. The breakout’s routes are replayed one at a time, each from its own first step, reading no setup step of any other route (each `SETUP` condition plays its ELSE).
7. Nothing in the world acknowledges a replay.
8. An arc part played between missions is replayed from its arc’s page of the mission list, under rules 2 to 4 and 7; one played inside a mission is replayed with that mission (section 10.6).
9. A part outside missions is replayed in the same way (10.7, item 6): with its host mission, or from its item’s page of the mission list. The epilogue cards are replayed with M-C3-14.

## 9. Dialogue behaviour (SYS-12)

M18 asks for interruption, return, repetition, priority and fallback behaviour for every supported dialogue path. These rules give it for every scene, conversation and pool; a script keeps them by the marks in section 3.

**Skipped scenes** (fixed). One rule for skipping, which section 6’s skip-ahead completes.

- **Watched rows** can be skipped once they have started. The skip jumps to the first row after the watched block: the next in-play row, the next CHOICE or ACTION row, or the exit. It applies every SET, SETUP, TRUE, LEARNS, OBJ, CHECKPOINT and DONE in the rows it passed, and plays none of their lines. A skip never passes a CHOICE or ACTION row.
- **In-play rows** cannot be skipped this way. The player is playing them. Only skip-ahead passes them, after three fails at one checkpoint, under section 6, which never offers it for a contest the story lets you lose. So Lev’s race (T-RU-O.S1, in play from its first row to its finish) can be neither skipped nor passed, and its result always comes from the race.
- **Conversations** cannot be skipped whole: their lines can be advanced one at a time, and every choice is always shown.

Because state is applied, nothing a later line relies on is lost by skipping. Whether the player understands what he skipped is his affair, and nothing makes him watch it again. The part header says which rows of a scene are watched and which are in play (section 3).

**Walking away and coming back.** In a free-roam conversation, moving out of earshot ends it. The other speaker says one walk-away line if his pool has them, and nothing otherwise. Choices made before he walked away stay made. When the player comes back, the conversation restarts at the last RESUME row passed, after one return line from the speaker. A conversation inside a mission cannot be walked away from unless its script makes leaving one of the options of a CHOICE.

**Interrupted in play** (fixed). When play cuts across an in-play line (a fight starts, a crash, a story call, a line of higher priority), the line stops at once, or at its end if that is under two seconds away. If the interruption is over within fifteen seconds, the block restarts at its last RESUME row, after one resume line from the speaker (from his pool for that chapter, or from the mission’s own rows). If it lasts longer, the lines from the cut to the next RESUME row (to the end of the block, if none follows) are dropped, unless they are REQUIRED. A drop takes lines only, the rows whose speaker is a character or DOC. The other rows between play as play reaches them, so that what is seen still happens, an objective still begins, a checkpoint is still reached and a decision is still offered: a DIRECTION, SYSTEM, CHOICE or ACTION row, or an option row, is never dropped. The Then forms of a dropped line (OBJ, CHECKPOINT, SET, SETUP, ADD, TRUE, LEARNS, DONE, a destination) still apply, as a skip applies them (above). The REQUIRED lines among those passed play as soon as the interruption is over, in their order, before anything after them; if the mission ends first, they play in its debrief. A line that teaches something, or that a later row relies on, is REQUIRED (decided here; 22.1, field 17, works one case).

**Interrupted units** (fixed). A pool’s unit of several rows (section 3) is cut as an in-play line is: by a line of a higher tier, a fight, a crash that parts the speakers, or a mission starting. If the interruption is over within fifteen seconds and every speaker of the unit is still together, the unit goes on from the row that was cut, which plays again from its start, after that speaker’s RESUME LINE row in the unit if it has one. Otherwise the rest of the unit is dropped: it counts as played if at least half its rows had played (not counting RESUME LINE rows), and otherwise goes back into its trigger’s round. A radio or television unit is never cut by speech or by a mission starting, because it ducks under speech (priority, below); it ends early only when the player changes the station, leaves the car or the room, or a mission’s opening takes him away from it or turns it off, and then counts as played. A text, an email or an epilogue card is shown whole and is never cut. A call is cut as any unit is, except as section 15 says: a story call cut off rings again, and an optional call cut off or hung up is gone and counts as played (decided here).

**Repetition** (fixed).

- A pool never plays a unit again until every unit eligible for that trigger has played, and never plays one unit twice inside its cooldown: ten minutes of play for barks unless the pool sheet sets another.
- ONCE rows and units play once in a save; a replay plays them as the first time, because it keeps nothing (section 8).
- In a conversation, an optional topic once asked is gone, unless the script marks it REPEATABLE; then asking again gets its short repeat line.
- A conversation that can be had more than once (a contact visited again) plays its REPEAT rows where the script has them, and otherwise starts at its first CHOICE.

**Priority** (fixed). Every line that can be heard has a tier, and lower numbers win. A pool sheet gives each trigger its tier from this table (section 3), and a part’s rows take theirs from where they play.

| Tier | What |
| --- | --- |
| 1 | REQUIRED rows of a mission, an arc part or a part outside missions, while it plays |
| 2 | Every other scripted row of a mission, an arc part or a part outside missions, while it plays; and the spoken units of an activity while the player is in it: a hustle client’s units (ACT-07), a party’s hosts and crews and the man’s own lines there (ACT-06), Pops, Nana and Benny at a build (ACT-08), and a game at the dead tables, on the car deck or on a night run (ACT-09) |
| 3 | Calls: a story call (section 15), and every call the player makes or answers: TX-01.L5, TX-02.L5, TX-03.L5 and TX-06.L5, the optional calls of TX-05.L8, and the calls of TX-22.L2 |
| 4 | Acknowledgments in free roam: a unit on a trigger that exists to acknowledge a choice or a finished item (section 14, rule 8): the houses’ answers after each job (TX-05.L1 to L6), the night the crew ran from the Dark Stalker (TX-04.L4, TX-05.L9), and the postgame exchanges of the recruited leaders and of the people whose stories were finished (PG-07.L1, L2) |
| 5 | Reactive units, set off by what is happening to the man now: combat and driving (TX-01.L1 and L2, TX-02.L1 and L2, TX-03.L1 and L2, TX-06.L1 and L2), being recognised or hunted (TX-05.L7), the Purge’s response (TX-06.L4, and TX-09’s BlackStone, police and warden pools), a G-Mafia crew’s attack (TX-09.L20), Troop 66’s radar (TX-22.L1, L3 and L4), and the city’s prejudice aimed at the man played (D-70) |
| 6 | Ambient units: pedestrians and crews (TX-09), the man’s own idle lines and reactions to the city (TX-01.L3 and L4, TX-02.L3 and L4, TX-03.L3 and L4, TX-06.L3), the men’s banter (TX-04.L1 to L3), the street in Era 2’s first hour (TX-16.L2), and what the open seals release (PG-03) |
| 7 | Radio and television, which duck under any speech: TX-07, TX-08, TX-11 and TX-16.L1, and the songs and verses they play (TX-17 to TX-20) |
| None | Written units, which make no sound, are never cut and cut nothing: texts, emails and mail (TX-10, and the texts and cookie boxes of TX-22.L2), documents (TX-21), brands, billboards, signs and notices (TX-15), the epilogue cards (END-EP), and on-screen text (TX-12, TX-13, TX-14) |

A unit that reads a choice keeps its trigger’s tier: banter that remembers the count (22.3) is tier 6, and the news by alliance state (TX-08.L2) tier 7. Tier 4 is only for triggers that exist to acknowledge. A song or verse sung in a mission or a part, such as the tour’s set (TX-17.L3), the real record (TX-19) or the recital (TX-20.L3), is that part’s rows, at tier 1 or 2. A pool this table does not name, such as PG-06.L1’s hooks, takes the tier of its units’ kind (a call 3, a message none, a bark by its trigger, as above), and its pool sheet says which.

A line of a higher tier cuts one of a lower tier, under the interruption rules above. A newer line of the same tier as the one playing waits for it to finish, up to five seconds, and is then dropped, unless it is REQUIRED. A line of a lower tier than the one playing is dropped, except radio and television, which duck under it, and a story call, which waits for the speech to end and then rings (section 15). A dropped unit has not played, and stays in its trigger’s round. Two pools never speak over each other.

**Fallback** (fixed).

- Every condition has its else (section 3).
- If a speaker the script needs is not there (dead, not recruited, not in the scene), his rows give way to the fallback rows the script names, or are dropped where the script writes DROP.
- A pool whose conditions all fail plays its fallback units.
- A line that names something variable (a territory, a survivor, an ally, a sum) is written once for each value it can take.

**Nothing is generated** (fixed). M18: “Runtime-generated outputs cannot be counted as fully authored dialogue.” No line is made by text-to-speech, spliced names or assembled sentences. Systemic selection chooses among written lines and never composes new ones.

**Barks of the man played.** Each lead’s own pools (TX-01 to TX-03 in Chapter 1; TX-06 for the survivor in Chapter 3) follow these rules. In Chapter 2, a man alone in free roam uses the combat, driving and idle lines of his own Chapter 1 pool (TX-01.L1 to L3, TX-02.L1 to L3, TX-03.L1 to L3); Gates 18, 25 and 30 mark every line in those pools that names his Chapter 1 life as CHAPTER 1 ONLY, and those do not play in Chapter 2 (decided here; section 23 records why). When two or three of the men are together, TX-04 speaks.

## 10. Mission order and availability (SYS-06)

### 10.1 For every chapter

**Mission progress** (fixed). Every item is NOT OPEN, OPEN, STARTED, DONE or MISSED, and DONE and MISSED never change. A line may read DONE or MISSED of any mission item (`DONE M-C2-21`); an arc, and an item whose only story parts are outside missions, has no progress (10.6, 10.7); that is mission progress and not a choice, so it needs no register entry, but the reading part names it in its dossier. PG-07 already reads it.

**Kinds of item.** Required: it must be DONE before the story goes on. Optional: it can be MISSED. Systemic: content with no mission progress. The hunt, the Purge’s response, the radar and the street crews are not items; the activities ACT-06 to ACT-09 are items whose parts are pools, and their runs, nights, games and builds are not missions (section 5, Hustle runs).

**Opening and closing** (fixed). An item opens when its prerequisites are DONE and its window is open, and its trigger appears: a contact who calls, a person who asks, or a place on the map. It closes when its window closes; if it is not DONE then, it is MISSED: none of its parts that have not yet played will ever play (a part that plays before the item itself starts, such as M-C2-21.C1, has already played), and every reader uses its MISSED or fallback rows. Before a mission whose start closes a window holding an OPEN or STARTED item, the game warns once with that mission’s TX-12 warning line, which names what closes by kind (“your unfinished side jobs”), not item by item.

**Hosted parts** (decided here). A part listed under one mission may be played inside another, its host, at a point the host’s dossier names in fields 11 and 13, marked “hosted here, owned by” its own mission (section 2). It then follows the host’s rules in everything, as an arc part placed inside a mission does (10.6, item 1): who is played, objectives, fails, checkpoints, retries, interruption, quitting, recap and replay. It counts toward its own mission’s budget. A conversation hosted in a mission cannot be walked away from unless its script makes leaving an option (section 9). Today there are two cases.

1. **M-C2-21.C1**, Vance’s list, is hosted at the end of whichever of the import (M-C2-04) and the count (M-C2-05) is played second, after its debrief: in M-C2-05 under the entry condition `DONE M-C2-04`, and in M-C2-04 under `DONE M-C2-05`, so that in the first job played it does not play, because it has not yet opened (10.3, item 5). So it is played as the man that mission’s dossier names, cannot be walked away from, and is replayed with that mission; a quit during it loads that mission’s last checkpoint. M-C2-21 stays OPEN after it, waiting on the map, until its S1 starts.
2. **M-C3-22’s three conversations** (the warden, the men of the block, the contract guards) are hosted by the breakout routes, M-C3-16 to M-C3-21, at the points each route’s dossier names (10.4, item 1). M-C3-22 has no part outside them, so it has no objective, open line, trigger or window of its own, and no TX-12 set or TX-13 recap (Inventory, version 2.5). Its dossier fills fields 1 to 8 and 24 to 28, and in fields 9 to 23 names, for each conversation, the routes that host it and the point in each, whose dossiers hold the rest. It is DONE when the breakout ends (M-C3-01.S1), and nothing reads its progress. What a hosted conversation settles (a price paid, a guard bought) is a setup step of its route (`SETUP`), kept as section 4 keeps them, or a LOCAL value that ends with the attempt; it sets no register choice of its own, and who was freed or left behind is CH-15’s, recorded when the breakout ends. Met on another route after a step it set was kept, it plays its REPEAT rows, which read that step; otherwise it plays from its start. Each conversation is replayed with the route that hosts it, reading no other route’s steps (section 8, item 6).

**Who can appear.** Who can be met depends on the chapter, the survivor, the choices and mission progress. A character dead by the story or by a choice never appears or speaks again, except in replays (section 8). The campaign dependency map (DOC-10, Gate 12) lists each character’s availability by state, from the rules here.

**Relationships.** There is no hidden meter of trust or friendship (fixed). A relationship changes only through the story and through choices in the register, and a line that shows how two people stand reads those choices (CH-10, CH-14, CH-22 to CH-24 and the others).

### 10.2 Chapter 1

1. The three blocks play in the order Rachel set: Dulce, C-Note, Ryo (D-01). Each block is one lead’s. The other two never appear in it (fixed).
2. Inside a block, the main missions play in the inventory’s Order column, each opening when the one before is DONE. None can be swapped (fixed): each is caused by the one before (spine §2).
3. The blocks overlap in story time and end on the same midnight (spine §2; DOC-08). What happened in an earlier block that falls inside a later block’s dates is a world fact the later block’s radio, news and street may mention as the city knows it, never as the later lead’s own knowledge (section 18).
4. Each block ends with its car-park mission (M-C1D-17, M-C1N-19, M-C1R-13). Its start is a point of no return that closes the block’s side content. Its last row hands straight to the next block’s first mission, with no free roam between: the end of M-C1D-17 runs into M-C1N-02, the end of M-C1N-19 into M-C1R-14, and the end of M-C1R-13 into M-C2-01.
5. Ryo’s forty-eight hours are a countdown (section 7).

### 10.3 Chapter 2

1. M-C2-01, M-C2-02, M-C2-03 and M-C2-18 are a sequence, played as one night and the week after it. Free roam opens when M-C2-18 ends with the crew aboard the Second Chance.
2. **The import and the count** (A-06; CH-07). At the end of M-C2-18.C2, Vance gives the crew both targets and the player picks which job comes first (CH-07 = import-first or count-first). The other opens when the first is DONE (decided here).
3. **What each order changes** (decided here). The first job played is the crew’s first job together: its opening conversation (M-C2-04.C1 or M-C2-05.C1) plays the three as near-strangers with one night and one standoff in common, and its debrief (M-C2-04.C2 or M-C2-05.C2) is their first payday. The second job’s opening and debrief play them as men who have done one job together and been paid once. So those four conversations hold rows that read CH-07, within their budgets or with them raised (A-07). M-C2-04.C1 keeps its inventory title, “Vance’s first target”, which names the first target on her list, not the first job played. The Mansion Night (M-C2-06) reads CH-07 when the men talk about how it started. The houses answer the jobs in the order played (TX-05.L1 and L2). Nothing else changes: the G-Mafia’s contempt at the count (A-19), the count’s outcome (CH-09) and every later mission read the same in either order. The register (Gate 11) and the inventory (from version 2.2) list M-C2-04 and M-C2-05 as readers of CH-07.
4. **Why no other job swaps** (decided here; A-06 let this gate widen the set, and it does not). The Mansion Night comes after both earning jobs: “The import and the count make them rich and make them friends. In the middle is one night at Dulce’s old mansion” (spine §3). The Notary is “the first crack” and must come before the posting, where Thayer reports the Notary found. The posting is the second crack and the shrine is “the third” (spine §3). The wedding’s open war and the Peninsula’s record come after those, because the Peninsula is the last exposure, “the one Thayer was waiting for”. So jobs three to six, and the missions between them, keep the spine’s order: M-C2-06, M-C2-07, M-C2-08, M-C2-09, M-C2-19, M-C2-10, M-C2-11, M-C2-12, each opening when the one before is DONE, with free roam between.
5. **Birdwatching** (M-C2-21; A-11, A-13, A-18; CH-43). Its window opens when both the import and the count are DONE, whichever came first. Straight after the second job’s debrief, aboard the Second Chance, Vance reads the crew her list and advises against the gala job (M-C2-21.C1, which always plays, hosted by that job’s mission: 10.1, Hosted parts), and the job then waits on the map (decided here). It closes when M-C2-06 starts, which is its point of no return: the gala’s cash box is left overnight once. If it was not taken, it is MISSED, and M-C2-06’s first row, a SYSTEM row with the condition `MISSED M-C2-21`, sets `CH-43.taken = no` (its ELSE is `ELSE no line`: a job taken has set CH-43 in M-C2-21); TX-04.L4 and TX-05.L9 then play nothing (their ELSE). A job taken is acknowledged and paid off in its own last part, M-C2-21.C3, aboard the Second Chance, whose rows read `CH-43.lost`, how the crew lost him; TX-04.L4 and TX-05.L9 add to it and are never the only ones. A job not taken needs neither, because nothing happened for anyone to notice (section 14, rule 1). The register lists M-C2-21 among CH-43’s readers and M-C2-06 among its setters (Inventory, version 2.5).
6. **The kill night.** M-C2-13 is a point of no return that closes all Chapter 2 side content. From its start the story runs as one sequence through M-C2-20, M-C2-15, M-C2-16, M-C2-17 and on into the Annex (M-C3-15 and the breakout hub M-C3-01): there is no city free roam until the survivor is off the island.

### 10.4 Chapter 3

1. **The Annex and the breakout.** M-C3-15 plays, then the hub M-C3-01: Teague (C1), the word off the island (C2), and the six routes, M-C3-16 to M-C3-21, all open together. The survivor may set up any of them, leave any of them and come back to it (section 5), and combine them, as Rachel asked: “several unscripted ways” (D-04; A-09). What one route sets up is kept and read by the others (section 4). The conversations of M-C3-22 (the warden, the men of the block, the contract guards) are met on the routes, at the points each route’s dossier names (10.1, Hosted parts). The breakout ends when one route’s last step is finished, with M-C3-01.S1 (Off the island), and CH-15 records the route that finished, every setup step finished on any route, and who was freed or left behind; the register (Gate 11) fixes its values from the routes’ dossiers (Gates 55 and 56).
2. M-C3-02 follows the landing at once. Free roam in the city opens at its end, with the Second Chance his base again (TX-24). M-C3-03 and then M-C3-04 open in turn, each when the one before is DONE.
3. **The open phase**, from the end of M-C3-04 to the start of M-C3-07. These open at its start: the five territory entries (T-LI-E, T-RU-E, T-CT-E, T-LO-E, T-HD-E); the first-army and racing-crew missions L-01 to L-06; the wildcards W-01 to W-09; M-C3-05; M-C3-06, M-C3-23 and M-C3-24; and P-01 to P-05 and P-07. W-10 opens when M-C3-05 is DONE, because its members are the depositors foreclosed there. P-06 opens when W-09 is DONE, because only then has one of the two taken the Mayor’s stipend (W-09’s premise); if W-09 is never done, P-06 is MISSED and nothing reads it. Side stories and chains open as 10.5 says.
4. **Required and optional in the open phase** (decided here). Required: L-01 to L-06 (A-12), M-C3-05, M-C3-06, M-C3-23 and M-C3-24. Optional: every territory item, every wildcard, and P-01 to P-07. The missions against the Purge’s factions are optional because the spine names those factions as the Purge’s forces, not as missions the survivor must run, and no Curfew Night part or ending needs one played. A later part may acknowledge one by reading its DONE. A choice the register has one of them set is read as the register says, and has its value whether or not that mission was played: today that is CH-26, set in M-C3-02 and P-07 and read in END-N, END-EP and PG-07.
5. **Inside a territory** (decided here; the inventory has “one chain per territory”). The entry (E) opens first; the offer (O) when E is DONE; the four chains when O is DONE. The player commits to a chain by finishing its first mission, which closes the other three chains of that territory; starting a first mission and failing or leaving it commits nothing. The chain’s second mission opens when its first is DONE. Its last row sets the territory’s choice (CH-16 to CH-20, as `SET CH-16 = coerced`), which is kept when it is DONE, and it hands straight to the territory’s outcome item (X), with no free roam between: the X part whose entry condition reads that value plays, and play then returns to free roam. X sets nothing. A chain is finished when its second mission is DONE. A territory with no finished chain when Curfew Night starts is “not reached”: M-C3-07’s first rows, SYSTEM rows, each set one territory’s choice to not-reached under the condition `UNSET CH-16`, with `ELSE no line` because a finished chain has set it, as M-C2-06’s first row does for CH-43 (10.3, item 5). The register lists M-C3-07 among the setters of CH-16 to CH-20 (Inventory, version 2.5).
6. **What Gate 58 adds** (section 20). How many territories and wildcards the player can reach before the day is SYS-10’s and SYS-11’s, written at Gate 58: the wildcard slots, the cost between the Castellanos and the Bratva, and what each approach requires and costs. They must keep three things this section fixes: a limit is enforced by closing windows, never by a fail; the player is told what a commitment costs before he makes it; and only Curfew Night ends the open phase.
7. **When Curfew Night opens** (fixed). When L-01 to L-06, M-C3-05, M-C3-06, M-C3-23 and M-C3-24 are DONE, and any condition SYS-11 adds at Gate 58 is met. Its start is the story’s last point of no return. It closes every Chapter 3 window: territory items not done (the territory is not reached), wildcard recruitments not done (not recruited), the missions against the Purge’s factions, the Chapter 3 side stories, the collateral runs (ACT-07.L5) and the Second Chance (TX-24). Faction chains pause and go on in the postgame (section 16).
8. **Curfew Night into the end.** M-C3-07, M-C3-08, M-C3-09, M-C3-10, M-C3-11, M-C3-12 and M-C3-13 are one sequence, the night and the day, with no free roam. M-C3-14 (After) follows in the same sequence. It opens with PG-01’s two parts, the first hour of Era 2, and holds the survivor’s own ending, END-D, END-N or END-R (10.7). Then the epilogue cards (END-EP) play, and then the postgame opens (section 16).

### 10.5 Windows of side content

| Content | Opens | Closes | If not done |
| --- | --- | --- | --- |
| SF-01, SF-02 (Dulce) | At the end of the main mission each dossier names, no earlier than M-C1D-02 | When M-C1D-17 starts | MISSED |
| SF-03, SF-04 (C-Note) | As above, no earlier than M-C1N-11 | When M-C1N-19 starts | MISSED; PG-07 reads it (Fenwick, Miss Odessa) |
| SF-05, SF-06 (Ryo) | As above, no earlier than M-C1R-15 | When M-C1R-13 starts; shut during the countdown, from the end of M-C1R-02 to the end of M-C1R-09 | MISSED |
| ACT-07.L1 to L3 (each lead’s hustle) | His block’s second main mission. The survivor’s own opens again when the postgame starts (section 16) | His block’s car-park mission starts. Ryo’s (L3) is also shut during the countdown, from the end of M-C1R-02 to the end of M-C1R-09 (section 7). The survivor’s, opened again in the postgame, never closes | Systemic: no progress; a run is not a mission (section 5) |
| ACT-06 (block parties and lowrider nights) | C-Note’s block, from M-C1N-22; Chapter 2, from the end of M-C2-18 | Chapter 1: when M-C1N-19 starts. Chapter 2: when M-C2-13 starts. In Chapter 3 Antifun has shut them down (ACT-06.L3 plays at a closed party) from the end of M-C3-04 | Systemic |
| ACT-08 (Pops’s garage) | Ryo’s block, from M-C1R-14. Chapter 2, while playing Ryo, from the end of M-C2-18 (Pops’s new lease) | When M-C1R-13 starts; when M-C2-13 starts | Systemic |
| SF-07 to SF-13 (Chapter 2) | At the end of the main mission each dossier names, no earlier than M-C2-18 | When M-C2-13 starts | MISSED |
| ACT-07.L4 (the crew’s side jobs), ACT-09 (the Second Chance) | The end of M-C2-18 | When M-C2-13 starts | Systemic |
| M-C2-21 (Birdwatching) | 10.3, point 5 | When M-C2-06 starts | MISSED; `CH-43.taken = no`, set by M-C2-06’s first row (10.3, point 5) |
| SF-14 to SF-20 (Chapter 3) | At the end of the main mission each dossier names, no earlier than M-C3-04 | When M-C3-07 starts | MISSED; PG-07 reads it (Lo Pike, Rourke, Lil Glitch) |
| FS-01 to FS-18 (faction chains) | When the first Chapter 3 mission in which the faction appears is DONE (A-03); the chain’s dossier names that mission. If that mission is optional and is never done, the chain does not open in Chapter 3; it opens at its first encounter when the postgame starts, and that encounter reads the mission’s DONE or MISSED (decided here; sections 14 and 16) | Paused at M-C3-07; open again in the postgame | Can be finished in the postgame (section 16) |
| ACT-07.L5 (collateral runs) | The end of M-C3-04 | When M-C3-07 starts | Systemic |
| TX-01.C1 to C4, TX-02.C1 to C3, TX-03.C1 to C3 (the leads’ conversations between missions) | The end of the mission in which the man first meets the person (10.7) | When the block’s car-park mission starts | Optional: gone, and nothing reads it (10.7) |
| TX-24 (aboard the Second Chance) | The end of M-C3-02 | When M-C3-07 starts; the boat burns in M-C3-08 | S1 and S2 are required and always play (10.7); the conversations C1 to C5 are optional: gone, and nothing reads them |
| PG-04.C1, PG-07.C1 to C9 (postgame conversations) | The start of the postgame, while each part’s entry condition holds | Never | Optional (10.7) |

### 10.6 Arc parts (SA)

An arc (SA-01 to SA-13) is a thread through missions in more than one chapter. Most of its beats are carried by missions, and its arc sheet names them. Its own parts are the scenes and conversations no mission holds: today seventeen, all in Chapter 2 (SA-01 to SA-07, SA-10 and SA-11, written at Gates 36, 37, 39 and 44). SA-08, SA-09, SA-12 and SA-13 have no parts of their own. These rules hold for every arc part (fixed, except where marked).

1. **Placement.** Each arc part is placed in one of two ways, and its arc sheet says which. (a) **Inside a mission**, at a point that mission’s dossier names in fields 11 and 13, marked “played here, owned by SA-nn”. The part then follows that mission’s rules in everything (objectives, fails, checkpoints, retries, interruption, recap and replay), and counts toward the arc’s budget, not the mission’s. (b) **Between missions**, in free roam, under items 2 to 8. A part that needs an objective, a fail or a fight is placed inside a mission (decided here).
2. **Window.** A between-missions arc part opens when its anchor is DONE and must play before its deadline mission starts; the arc sheet names both. The anchor comes after every mission that sets a choice the part reads, and the deadline comes no later than the next mission that relies on the part. Its trigger is a place marker, a person who comes up to the man, a story call, or a text that comes to his phone (section 15), named on the sheet. A part triggered by a text, such as SA-05.C1, Lev’s second message, is the exchange of texts itself, written as the sender’s rows and the man’s answers, with any CHOICE among what he can send back (section 3).
3. **Required** (decided here). Every arc part is required and can never be MISSED. If one has not played when the player starts its deadline mission, it plays first, straight before that mission’s opening: the game cuts to its place and, in Chapter 2, switches to the man it is played as, as any switch does (section 11). Two or more arc parts due before one mission play in the order of their anchors, then of their arc numbers, then of their part numbers (SA-10.C1 before SA-10.C2). A deadline mission that is a point of no return gives its warning after them. An arc has no mission progress, and no line reads DONE or MISSED of an arc or of an arc part.
4. **Plays as.** Each part is played as the man its arc sheet names: the arc’s own man for SA-01 (Dulce), SA-02, SA-03 and SA-07 (C-Note), and SA-04, SA-05 and SA-06 (Ryo); for each of SA-10’s pair conversations, one man of the pair, with the other present; for SA-11.C1, Vance’s calls, whichever man the player is playing when the call rings, with rows that read `PLAYED` wherever she speaks to him as that man. A trigger that needs one man shows only while the player is playing him, until the deadline (item 3). A Chapter 3 arc part, if one is ever added, is the survivor’s, with versions (section 12).
5. **What it may do.** A between-missions arc part has no objective, no fail and no checkpoint. It may make world facts true and teach knowledge (`TRUE`, `LEARNS`), which apply as its rows play. It sets no register choice: none does today, and a later one that must is placed inside a mission. Named characters in it are protected as in free roam (section 4): it is watched, or the player cannot harm them. While it plays, the systemic events of free roam are switched off, as inside a mission, and its trigger does not appear while the player is wanted, hunted or on a call (section 5).
6. **Interruption and skipping.** Its watched rows can be skipped (section 9). A conversation placed between missions follows section 9: the player can walk away, which ends it, and it restarts at its last RESUME row, after one return line, when he comes back or when its deadline comes. Quitting the game during one loads the last save, from which the part plays again from its start.
7. **Recap and replay.** An arc part has no TX-13: it is not a mission, and its own first rows say where the man stands (decided here). It is replayed under section 8, item 8.
8. **Readers.** Because no arc part can be missed, a later line that relies on one needs no MISSED row. A part that reads a choice plays after the choice is set (item 2); a choice the register lets stay unset is read with `UNSET` or ELSE (section 3).
9. **The arc sheet.** Each arc has one, in place of a dossier, written at the arc’s first gate and updated at each gate that carries a beat (Inventory, Side-story arcs). It holds, in order: (1) ID, title and the gates that carry it; (2) the man or men it follows, and the chapters it runs through; (3) the beat table, one row for each beat the inventory’s premise names, in story order: number, beat, the item and part that carry it, chapter, and the choices and knowledge it reads; (4) for each of its own parts: placement (item 1), anchor and deadline, trigger, who it is played as, entry condition, the choices and knowledge it reads, what it makes true and teaches, its budget, and the callbacks it owes and receives (section 14); (5) the checks of dossier field 28. Its own parts then follow, in the format of section 3. Section 23.5 applies these rules to SA-01.C1 and SA-10.C1.

### 10.7 Parts outside missions

Some items that are neither missions nor arcs have scenes and conversations of their own (section 1). Today they are: the three endings, END-D, END-N and END-R (17 parts); PG-01’s two parts; PG-04.C1; PG-07.C1 to C9; the leads’ conversations between missions, TX-01.C1 to C4, TX-02.C1 to C3 and TX-03.C1 to C3; Troop 66’s three scenes, TX-22.S1 to S3; and the Second Chance in Chapter 3, TX-24.S1, S2 and C1 to C5. They are not pools: each is a scene or conversation in section 3’s format, while its item’s .L parts are pools with pool sheets. These rules hold for all of them (fixed, except where marked). The table places each part, and item 1 says what each placement means.

| Parts | Placement | Window and trigger | Required or optional | Played as |
| --- | --- | --- | --- | --- |
| PG-01.S1, PG-01.C1 | Inside M-C3-14, at its start, before M-C3-14.S1: PG-01 is the first hour of Era 2, M-C3-14.S1 its first morning | With M-C3-14 (10.4, item 8) | Required | The survivor |
| END-D, END-N or END-R, the survivor’s own: all its parts | Inside M-C3-14. In this order unless M-C3-14’s dossier sets another (dossier may set): M-C3-14.S1; M-C3-14.C1, which hands play to the ending’s C1 at the row its dossier names (`→ END-D.C1`) and takes it back at that part’s exit (`→ RETURN`: section 3); the ending’s S parts in number order; then M-C3-14.S2, which ends the mission. M-C3-14.C1 holds the rows of the last conversation that are the same in every state, and the ending’s C1 its variants (A-14) | With M-C3-14. Each part’s entry condition names its survivor (`SURVIVOR = D`), and its rows play the variant the state calls for | Required | The survivor. The other two endings never play |
| TX-24.S1 | Between missions, aboard the Second Chance | Opens when M-C3-02 is DONE. Trigger: the survivor comes aboard. Deadline: M-C3-03’s start | Required, under 10.6, item 3 | The survivor |
| TX-24.S2 | Between missions, aboard | Opens when Curfew Night’s window opens (10.4, item 7). Trigger: the survivor comes aboard. Deadline: M-C3-07’s start | Required, under 10.6, item 3 | The survivor |
| TX-24.C1 to C5 | Between missions, aboard | From the end of M-C3-02, while each part’s entry condition holds (who is aboard: A-16, A-12, CH-15, CH-22 to CH-24). Trigger: the person aboard. Closes when M-C3-07 starts | Optional | The survivor |
| TX-01.C1 to C4, TX-02.C1 to C3, TX-03.C1 to C3 | Between missions, in the lead’s block | From the end of the mission in which the lead first meets the person, which the part sheet names. Trigger: the person, at the place the part sheet names. Closes when the block’s car-park mission starts | Optional | The block’s lead |
| PG-04.C1, PG-07.C1 to C9 | Between missions, in the postgame | From the start of the postgame, while each part’s entry condition holds (who is alive; for PG-07.C8, whose story was finished). Trigger: the person, at the place the part sheet names. Never closes | Optional | The survivor |
| TX-22.S1 to S3 | Between missions, as stage events of Troop 66’s radar (SYS-19) | Gate 10 writes their triggers into 20.3, under items 2 to 8 | Systemic (10.1) | The man on the radar |

1. **Placement** (decided here, except where marked). Each part is placed in one of two ways, as an arc part is (10.6, item 1): (a) inside a mission, at a point that mission’s dossier names in fields 11 and 13, marked “played here, owned by” its item, where it follows that mission’s rules in everything (objectives, fails, checkpoints, retries, interruption, recap and replay) and counts toward its own item’s budget; or (b) between missions, under items 2 to 6, as the table above places it.
2. **Required parts between missions** follow 10.6, items 2 and 3: the part plays after it opens and before its deadline mission starts, and if it has not, it plays first, straight before that mission’s opening.
3. **Optional parts** can be had while their window is open. One not had is gone when the window closes, and nothing reads whether an optional part was had: it has no MISSED rows, and no later line relies on it (section 14, rule 3). A conversation that can be had more than once plays its REPEAT rows on later visits (section 9).
4. **What a part between missions may do.** As 10.6, item 5: no objective, no fail and no checkpoint; it may make world facts true and teach knowledge, as its rows play; it sets no register choice; named characters in it are protected; the systemic events of free roam are off while it plays; and its trigger does not appear while the player is wanted, hunted or on a call. TX-22’s scenes are the radar’s own events, and Gate 10 writes what they may do within 20.3.
5. **Interruption, skipping and quitting.** As 10.6, item 6: watched rows can be skipped (section 9); a conversation can be walked away from, which ends it, and it restarts at its last RESUME row, after one return line, when the player comes back. Quitting the game during a part between missions loads the last save, from which the part plays again from its start when its trigger is next met. A part inside a mission follows that mission (section 5).
6. **Recap and replay.** No part outside missions has a TX-13: it is not a mission, and its own first rows say where the man stands. One inside a mission is replayed with it; one between missions is replayed from its item’s page of the mission list, under section 8’s rules 2 to 4 and 7.
7. **The epilogue cards (END-EP)** are pools, not parts. When M-C3-14 ends, the cards play in the order of END-EP’s parts, L1 to L12, and within a part in the order of its triggers. Each trigger is one card’s place and chooses By state the one card that is true (section 3), or its ELSE where the card has no subject, such as END-EP.L8 when CH-41 was never set. The cards are watched, and the player advances them one at a time. Quitting during them shows them again from the first card when the game is loaded; then the postgame opens. They are replayed with M-C3-14.
8. **The part sheet.** Each item with parts outside missions has one, written at its gate in place of a dossier: (1) ID, title and gate; (2) for each part: its placement (item 1) and the point in its host mission, or its window, deadline if required, and trigger; required or optional; who it is played as; its entry condition and versions; the choices and knowledge it reads; what it makes true and teaches; its budget; and the callbacks it owes and receives (section 14); (3) the checks of dossier field 28. Its parts then follow, in the format of section 3. Section 23.6 applies these rules to END-D inside M-C3-14 with END-EP, and to TX-01.C3.

## 11. Who the player plays in Chapter 2 (SYS-07)

1. From M-C2-01 to the start of M-C2-13 the player can play any of the three men.
2. **In free roam** he plays one man at a time and switches from the switch menu whenever he likes, except while wanted, hunted, on a call, inside a side encounter or inside an arc part. The two he is not playing are aboard the Second Chance or at their own haunts, which their dossiers name (Gate 7). A switch shows the man where he is; it is not a scene and needs no line.
3. **In missions** the dossier names the man played at each objective (field 7). The default is the man whose talent the objective uses, as at the depot: Dulce talks, C-Note commands, Ryo drives (spine §3). A switch inside a mission happens only at a switch point the dossier names, where it either offers the player the choice of man or fixes it. The men not played act as the script says. The player cannot harm the other two, in a mission or out of one, until the kill (fixed).
4. **Chapter 2 side stories are crew stories** (decided here, on the reading of A-02). The inventory says that Chapter 2 stories “can be played as any of the three” (A-02) and gives their parts one version each. Both hold because all three men take part in every encounter: an encounter can be started as any of them, the dossier names the man played at each objective, and the lines are the same whoever started it, because the same three are present. Where a premise centres on one man (SF-09, Ryo at his own wake; SF-12, Dulce’s nurses; SF-07, C-Note’s memorabilia; SF-11, Ryo’s life insurance), his dossier makes him the man played at the objectives that need him.
5. **No meter** (fixed). How long the player plays any man, and how often he switches, changes no line and no outcome. Which man he is playing at a given moment changes only who speaks for him: his own barks (section 9), and the rows of a call or an arc part that read `PLAYED` because they are said to that man (section 10.6). It never changes an outcome, and nothing acknowledges it (section 14, rule 9). The survivor is chosen once, in M-C2-20 (CH-12), and nothing before it decides it for him.
6. **The kill night.** At the start of M-C2-13 switching ends. The three tenders play in the inventory’s order, each as its own man: Dulce’s (C1), C-Note’s (C2), Ryo’s (C3) (decided here). M-C2-20 sets the survivor (CH-12) and the order of the two visits (CH-33, A-04). From then the player plays the chosen man only, and the other two are never played again outside replays. One exception, Rachel’s (D-75, I-049, revision 4.3): in Chapter 3 the survivor may go back to the place a partner fell and play that man’s last two minutes, until the door opens and he sees himself walk in (M-C2-15.S2, M-C2-16.S2). It is optional, sets no choice, and is played as the dead man as he was that night.

## 12. Survivor variants (SYS-08)

1. From M-C2-20 on, every part is one of four kinds, and its budget in the inventory says which: shared (one text for all), “+ 3 ×” (shared rows and rows for each survivor), “3 ×” (written only for each survivor), or a pair part (M-C2-15 and M-C2-16, six pairs). The writer does not choose the kind (fixed; A-05).
2. **Shared rows** are true in all three versions. They do not name the survivor, his past, his people, his victims or anything only one of the three would know. They speak to him as “you”, or by what he is in Chapter 3 to the speaker: the witness, the dead man, the man who robbed us.
3. **Survivor rows** carry: his own lines; every line by anyone else that names him or his past; which of the people in M-C3-06, M-C3-23 and M-C3-24 are his own and which are the dead men’s; his help outside (M-C3-01.C2, M-C3-21); who lets him go (M-C3-02.C4); which house wrote him off (the Eclipse, the Crown or the Kuro-Kai); what he is to Lev (the man who crippled him, or a stranger who robbed his wedding); and what he knows (section 18), such as Dulce’s nineteen years on the island.
4. **The two he killed** (fixed). A Chapter 3 line about the two dead men is a survivor row, because who they were depends on who survived, and it names both. It does not depend on which door came first, except in the parts that read the order (CH-33: M-C3-06, M-C3-23, M-C3-24 and the endings’ S4 and S5 parts). A line about how one of them died reads CH-13 and is written for each pair.
5. **Objectives by survivor.** Where a mission plays differently for each survivor (Ryo drives where Dulce talks), the dossier gives the objective flow for each, and TX-12 adds its twelve lines for each version.
6. **Every survivor carries the city’s prejudice** in his own words. Nobody is exempt (D-70).
7. **Endings.** The four ending items have the variants A-14 counts: one for each combination of the outcomes of the choices each part reads.

## 13. Sworn dead: the quiet hunt (SYS-09)

**What the spine fixes.** From M-C2-03 each house has sworn to the Regulator that its man died at the depot. Within a week the numbered certificates surface, and each boss understands, privately, that his man is alive and that his own oath is a lie waiting to be found. If his house finds him it will kill him quietly. It cannot be seen to hunt: being seen would show that the boss lied under rule 4, and rule 2 keeps every house off another house’s men and ground. The exposures are scripted: C-Note to the Crown at the posting (M-C2-08, M-C2-09); Ryo to the Kuro-Kai at the shrine (M-C2-19); Lev knows Ryo at the wedding and tells nobody; Paloma knows Dulce at the wedding and tells nobody; the Peninsula puts all three on a record (M-C2-11), and the forfeits follow (M-C2-12).

**Stages** (fixed).

| Stage | When | What the house does |
| --- | --- | --- |
| 0. Believed dead | From M-C2-03’s oaths to the end of M-C2-03.C1, where the paper surfaces | Nothing |
| 1. Suspected | From the end of M-C2-03 to his exposure | Its people watch for him on its own ground |
| 2. Exposed | C-Note from the end of M-C2-09; Ryo from the end of M-C2-19. Dulce has no stage 2: the Peninsula’s record (M-C2-11) is the first thing that makes the Eclipse sure, and it puts him on the record at once, so he goes from stage 1 to stage 3 | It hunts him harder on its own ground, still quietly |
| 3. On the record | All three from the end of M-C2-11 to the start of M-C2-13 | The forfeits are called and the boss has nothing left to protect but his word: the hunt is at its hardest |

**Who hunts whom, and where** (fixed). In free roam each man is hunted only by his own house and only on its ground: Dulce by the Cártel del Eclipse in Latin Town (F-05, L-10); C-Note by the Sovereign Crown in the Hood (F-06, L-11); Ryo by the Kuro-Kai in Little Okinawa (F-03, L-13). The other houses believe him dead and have no cause. New Downtown and the Cliffs are neutral by the Banker’s wish, and the houses keep their names off them, so the hunt never runs there as a systemic event: there the player is safe from it. A scripted part may still show a house’s men there, hunting quietly, because men without colours put no house’s name on that ground. That is a risk the boss takes and the story shows; it is written into the part and changes neither the stage nor the free-roam rules. Today one part does it: SA-01.S1, Ambrose’s men on the Cliffs, where Dulce’s white-glove trade ran (decided here; section 24). The Second Chance and the quay it lies at are no house’s: three houses claim the boat in one bankruptcy, so none may set foot on it (spine §3). Where a faction dossier (Gates 9 and 10) or DOC-11 draws a house’s ground differently, it governs and this table follows.

**What the hunt does in free roam** (decided here).

1. **Watchers.** While a man is on his own house’s ground in stage 1 or later, its people may recognise him, more surely the longer he stays. A recognition plays a watcher’s line (TX-05.L7) and marks him as spotted on that ground until he leaves it.
2. **The quiet attempt.** While he is spotted, plain-clothes men in an ordinary car try to take him somewhere quiet: once a visit in stage 1, and whenever he is recognised in stages 2 and 3, when they also wait at places he has used before.
3. **They cannot be seen.** The hunters never wear colours, never drive the house’s own cars (the roster’s faction cars), and never fire where they can be seen. A shot in view of civilians, or any police response, makes them break off and go. A man can always end a quiet attempt by making it loud, and pays for it in police heat.
4. **No story change.** Being taken or killed in a quiet attempt is a free-roam fail (section 4). Killing the hunters changes nothing either: no house can complain of men it never sent. TX-05’s hunt lines read only the stage, never what happened in a quiet attempt.
5. **Not in missions.** The hunt never runs inside a mission (section 5). A mission that plays on a man’s own ground, such as the import’s run through the Hood with C-Note’s tour crew, writes its own risk in its dossier and its rows.

**What exposure costs.** To the man: a harder hunt on his ground, and the scripted costs the spine gives (for C-Note, Roz moves Mani overnight in M-C2-09). To the house: a hunt that is seen would show the boss lied, which is why the hunters break off when seen. No exposure in free roam changes the story; the forfeits come only where the spine puts them, because the Regulator calls nothing he cannot verify.

**In Chapter 3.** The house that wrote the survivor off wants him dead before he can swear (spine §4). It keeps hunting him under stage 3 rules on its own ground, beside the Purge (section 17): for C-Note the Crown, until T-HD-E is DONE; for Ryo the Kuro-Kai, until T-LO-E is DONE, after which that territory’s own missions carry the house’s stance; for Dulce the Eclipse, to the end, because Ambrose is on the Purge’s side (P-01). The lines are TX-06’s and TX-09’s house pools. The condition `HUNT STAGE` (section 3) reads the stage of the house whose ground the man played is on, and 0, the stage at which a house does nothing, wherever none hunts him: in Chapter 1, on any other house’s ground, and in the postgame, where the quiet hunt is over (section 16). In Chapter 3 it reads 3 on the ground of the house that wrote the survivor off while its hunt runs, and 0 there once the entry named above is DONE (decided here).

## 14. Callbacks and acknowledgments (SYS-13)

**Terms.** An acknowledgment shows that the world noticed a choice or an event and changes nothing else: a line, a document, a thing seen. A payoff changes what happens: a scene, a branch, an outcome, a variant of an ending. A callback is an acknowledgment of an earlier event that was not a choice.

**Rules** (fixed).

1. Every choice in the register has at least one acknowledgment and at least one payoff, each named by part in the state and consequence register (DOC-06, Gate 11). M18: “Track persistent choices through their actual consequences.” Each plays on every path that sets the choice, in one of these: the rest of the mission or part that sets it, after the choice is committed, or a mission that follows it in the same sequence, where its rows differ by the value (for a payoff, where what follows branches on it); a required mission, or a required arc part or part outside missions (10.4, item 4; 10.6, item 3; 10.7); the survivor’s ending; or the epilogue card the choice selects, which always plays although END-EP is written as a pool (10.7, item 7). For an acknowledgment, a story call counts too, because it is never lost (section 15). Barks, banter, news, optional calls, messages, optional missions and parts, and postgame conversations add acknowledgments and payoffs, and are never a choice’s only one. Two exceptions (decided here). A payoff that is a settlement with the people the choice wronged, which the inventory makes an optional item, is that item: the Peninsula’s, W-03, for how the crew left it (CH-34), and the G-Mafia’s, W-05, for a bloody count (CH-09); the acknowledgment still plays on every path. And a value that records only that something did not happen (Birdwatching not taken, `CH-43.taken = no`) needs no acknowledgment or payoff of its own: its readers’ ELSE rows carry it.
2. Every promise a line makes about the future (“you’ll pay for that”, “I won’t forget”) is kept by a named later part and recorded as a callback owed, or the line is cut.
3. Every callback owed appears in two records, the one that owes it and the one that pays it: a mission’s dossier (field 24), an arc sheet (10.6, item 9), a part sheet (10.7, item 8) or a pool sheet’s checks (section 3). Each script gate checks both ways for what it writes. A callback paid in a pool or an optional part adds to a choice’s acknowledgments and payoffs, and never replaces those rule 1 requires.
4. A callback is written for every path that can reach it. Where the choice it reads may never have been set, because its mission was missed, it has a MISSED row.
5. A speaker acknowledges only what he knows (section 18). Someone who was not there and was not told says nothing about it.
6. Acknowledgments read state; they never count or guess at it. There is no tally of how many people the player has killed. CH-09 records whether the count was bloody, and lines read that.
7. A choice’s first acknowledgment plays on every path that sets it, in a part of rule 1’s kinds other than an epilogue card, and no later than the earlier of two points: the end of the second required mission that starts after the choice is committed; and the end of the first required mission or required part after it in which the person the choice concerns appears. The rest of the setting mission counts. Where that does not fit (decided here): a choice set in Chapter 3’s open phase, where the player picks the order, is acknowledged before Curfew Night’s fronts end, in its own mission, in M-C3-07 or M-C3-08, or in TX-24.S2, which plays before them; a choice set in the sequence from M-C3-07 to M-C3-14 is acknowledged no later than the epilogue cards, which then count; a choice set in a block’s or chapter’s last mission counts the next block’s or chapter’s missions, which follow it in sequence (10.2, item 4); and a choice set in the postgame (CH-41 for Ryo) is acknowledged in the rest of its own mission. A pool or an optional part is never a first acknowledgment. The dossier, arc sheet or part sheet that holds it names it among its callbacks (field 24), and the register lists that part among the choice’s readers (section 24).
8. Free-roam acknowledgments live in pools, each unit with its ELSE or a fallback (section 3). A trigger that exists to acknowledge a choice or a finished item is tier 4 (section 9); a unit that reads a choice on a trigger of another kind (banter, ambient talk, the news) keeps that trigger’s tier.
9. Nothing acknowledges a fail, a retry, a skip, a replay, which man the player happened to be playing in Chapter 2, or how long he took. A man’s own barks, and a line said to the man being played (`PLAYED`), are not acknowledgments of it: they are simply his (section 11, item 5).

## 15. Phone, contacts and messages (SYS-16)

**Chapter 1.** Each lead has his own phone. His contacts are the people of his block, added as he meets them (field 25 names each one added). No other lead’s contacts appear in it.

**Chapter 2** (fixed).

1. A man sworn dead cannot use his old phone or number: his house would find him by it. From M-C2-03 each man has a phone with a number nobody had before the depot; how he came by it is staged in M-C2-18 at Gate 36. The phone the plan was read over (M-C2-01.C1) is never used again.
2. His contacts are the other two men and Vance (from M-C2-18), and those of his own people who know he is alive, each added by the scene in which they learn it or show they knew: his dossier and the scripts name them (for example Dulce’s nurses and his collector, Josie Nine’s people, Pops and Nana).
3. Nobody who believes a man dead can call him or be called by him. Reaching such a person is a scene, never something the phone does.
4. Lev’s texts come to the number Ryo used for the valet stand: “You still owe me a race” (M-C2-10.S6), and his second message (SA-05.C1, Gate 44), an exchange of texts in which Ryo can answer (10.6, item 2). They are the only messages in Chapter 2 from someone outside the crew who was never told.
5. A text for one of the men waits on his phone while the player is playing another, and shows when the player next plays him (section 11). SA-02.C1, “A call from a dead man’s number, through Roz”, keeps items 1 and 3: the dead man’s number is his Chapter 2 number, never his old one, and the call reaches only someone who knows he is alive. Gate 37’s arc sheet names whose phone it is and whom it reaches.

**Chapter 3.** The survivor comes out of the Annex with no phone. His call to Vance in M-C3-02 is made on a phone he finds, which Gate 57 stages, and by the end of M-C3-02 he has one of his own. His contacts are added as the story gives them: the people who helped him out, each ally when recruited (its leader), the dead men’s people when their missions open, and Teague if he came out (CH-15). Vance is never a contact after M-C3-02: she sold him (decided here).

**Calls** (fixed).

- A story call (a call unit its pool sheet marks STORY CALL, such as Vance’s in TX-05.L8, or a call a mission’s script holds) rings only in free roam, never in a mission unless its script has it, and never in a sequence. It never rings during a conversation, and waits until the conversation ends. One call rings at a time.
- A story call the player declines rings again after the next mission, or arrives as a text that carries the same content, written in that chapter’s TX-10 part and named on the call’s pool sheet, so nothing a later line relies on is lost. An optional call declined is gone.
- A story call cut off after it was answered (the man is attacked, killed or arrested, or a mission starts) rings again at the next quiet moment in free roam and goes on from the row that was cut, after the caller’s RESUME LINE row; cut off a second time, its content arrives as a text, as for a declined call. Hanging up an answered story call is declining it. An optional call cut off or hung up is gone (decided here).
- The player can call only a contact who has answering lines: in his lead’s phone pool (TX-01.L5, TX-02.L5 and TX-03.L5 in Chapter 1; TX-06.L5 in Chapter 3), in Vance’s calls (TX-05.L8) in Chapter 2, or in a mission’s script. Anyone else does not answer, which is interface text. TX-10’s title names calls, but its four parts hold texts, emails and mail; the calls are in the parts named here.

**Texts and emails** (TX-10). They arrive in free roam or at the end of a mission and stay readable. Anything a later mission needs the player to know is also said in a scene or an objective line, so that ignoring the phone never breaks the story.

**In countdowns and sequences** only story calls ring.

## 16. Postgame availability (SYS-17)

**What the postgame is.** It is this program’s aftermath, not the Era 2 sandbox (A-17). It opens after M-C3-14 and the epilogue cards (END-EP), in the first days of Era 2, and holds PG-02 to PG-08. PG-01, the first hour of Era 2, plays inside M-C3-14 (10.4, item 8; 10.7). The GDD’s Era 2 activities (D-67) and Rachel’s Era 2 directions (D-62, D-63, D-66) are not in it; PG-06’s hooks hand the player on to them.

**The world it opens on** (spine §4, The ending and After). The city has no lender. BlackStone and the police are unpaid and have walked off the job, so in the postgame no police or BlackStone answer the player: heat comes only from the factions, as PG-02 sets them by each territory’s outcome. Every seal is open, and PG-03 names what stands in each district. The Second Chance has burned. The territories, the wildcards and the dead men’s people are as the endings left them (END-WS).

**What stays open, by kind** (fixed here; PG-08 at Gate 94 writes the lines and confirms it item by item).

| Content | In the postgame |
| --- | --- |
| Main missions | None left. All can be replayed (section 8). |
| Chapter 1 and Chapter 2 side stories (SF-01 to SF-13) | Closed with their chapters. Their finished encounters can be replayed (section 8). |
| The dead men’s hustles (two of ACT-07.L1 to L3), the crew’s side jobs (ACT-07.L4), the collateral runs (ACT-07.L5) and the Second Chance’s games (ACT-09) | Closed with their chapters; the boat has burned. A run or a game is not a mission, so none can be replayed (sections 5 and 8). |
| Chapter 3 side stories (SF-14 to SF-20) | Closed when Curfew Night started. Those finished are acknowledged in PG-07, where their people speak “where their stories left them”. |
| Territory items, wildcards, first-army and racing-crew missions, missions against the Purge’s factions | Closed when Curfew Night started. |
| Faction chains (FS-01 to FS-18) | Open (A-03), from the encounter the player had reached; a chain that never opened in Chapter 3, because its opening mission was missed, opens at its first encounter (10.5). Every faction with a chain still stands after the ending, so every chain stays open. An encounter played after the ending plays its postgame rows (`ERA = 2`) wherever its Chapter 3 rows would be false: Clean Bay still running, BlackStone or the police still paid, Maturity Day still ahead, a person who has since died. Each chain’s gate writes those rows inside its own parts, raising budgets in the change log where needed (A-07). |
| Block parties and lowrider nights (ACT-06) | Open again: Antifun’s shutdown ended with the Purge. Postgame rows are written with the pool. |
| The survivor’s own hustle (ACT-07.L1, L2 or L3: Dulce’s house calls, C-Note’s cash boxes or Ryo’s getaway jobs) | Open again from the start of the postgame, and never closes (10.5). Its pool holds rows for the postgame, which read `ERA = 2`, each with its ELSE, written with the pool at Gate 31 (section 5). |
| Pops’s garage (ACT-08) | Open if Ryo survived and Pops lived (CH-24); closed otherwise. |
| The last race (PG-05) | Open from the start of the postgame: for Ryo, the race Lev is waiting at the start line for (it sets CH-41); for Dulce or C-Note, Lev’s rematch if the race was run in Chapter 3 (CH-41 set). For a Dulce or C-Note survivor who never ran it (T-RU-O not done before Curfew Night, so CH-41 is unset), PG-05 does not open and Lev is not met in the postgame (decided here; section 23). |
| Postgame conversations (PG-04.C1, PG-07) | By who is alive, as PG-04 and PG-07 list them. Optional, and open for the whole postgame (10.7). |
| Troop 66’s radar (SYS-19) and the G-Mafia’s street crews (SYS-21) | The radar runs on. The G-Mafia’s crews go on if they were never recruited (A-19; CH-21). Gate 10 writes both. |
| The quiet hunt (SYS-09) and the Purge’s response (SYS-18) | Over. The houses’ hostility is PG-02’s. |
| Bowling, three-on-three, street and touge racing as an activity, the Fist Club (robot fights only, D-80), the Night Stalker’s race (ACT-01 to ACT-04, PG-09) | Not in this program: parked for the Era 2 phase (D-67; Inventory checks section M). |
| Throne rooms (ruling 48) | None as this document stands, because no empire stands (D-09). Ruling 48 reopens their postgame use at Gate 94, which decides it in PG-08 and writes the answer into this row through the change log; whatever it opens keeps D-09: a room is never the seat of an empire the player rules. |

## 17. The Purge’s answer to the survivor, and Curfew Night (SYS-18)

**Who answers.** BlackStone Asset Group (P-03); the Mayor’s police, with the Loose Cannon Precinct in front (P-02); the wardens, the Boomers’ block wardens and Antifun’s tip line (P-04); the White Hoods and the Cave Emirate (P-05); whichever of the Moms and Las Tóxicas took the stipend (P-06); the label’s men (P-07); and the Eclipse’s convoys (P-01).

**Before Curfew Night: alive** (fixed, from the spine). Until the last night Thayer still means to have his witness at the table, so BlackStone and the police have orders to take the survivor alive (spine §4). They use force to take him, never to kill him. His allies have no such protection. If they take him in free roam it is a free-roam fail (section 4): the story never puts him back in the Annex. In a mission, being taken is a fail unless the dossier writes it into the flow. The house that wrote him off still wants him dead (section 13). For a Dulce survivor that house is the Eclipse, which also rides with the Purge: its convoys obey BlackStone’s orders in the open, and Ambrose’s own men try to kill Dulce quietly, which is Ambrose’s contradiction for his dossier and P-01 to carry.

**The response in free roam, in the open phase** (decided here). Four steps, each with its lines in TX-09’s BlackStone, police and warden pools and the survivor’s in TX-06.L4.

| Step | What happens |
| --- | --- |
| 1. Reported | A warden or the tip line has seen him. Wardens wear armbands, are everywhere the Purge has reached, and only report. A warden line plays, and step 2 follows after a delay unless he leaves the area. |
| 2. Patrol | The police come to where he was reported. |
| 3. Foreclosure team | BlackStone arrives with armour, to take him alive. |
| 4. Lockdown | BlackStone and the police close the district’s ways out. |

Harming a warden moves the response to step 3 at once. In a territory he holds or is friendly with (its chain finished: 10.4, item 5), steps 2 to 4 come more slowly and meet the territory’s own men, who fight them. Aboard the Second Chance and on its quay he is safe until Curfew Night: no house may board it, and BlackStone will not raid a hull full of armed men while it wants him alive (spine §4). No minor is ever a warden or a volunteer where anyone can be harmed (fixed).

**Curfew Night** (fixed, from the spine and the inventory).

1. At six the Mayor empties the streets (M-C3-07.S1), and from then anyone outside is a target.
2. The Purge goes door to door through every territory he holds or has friends in, all at once: BlackStone, the Mayor’s police, the Eclipse’s convoys and the wardens. Thayer no longer needs him alive, and they shoot to kill.
3. M-C3-07 plays a front for each territory that is held or friendly (any outcome of CH-16 to CH-20 but not reached), or the front with no friends (S7) if there is none. After the fronts report (C1), the player plays them in the order he chooses (decided here).
4. M-C3-08 then plays the wardens and the tip line (S1); a front for each recruited wildcard (S2 to S11, CH-21), in the order he chooses; the first army in the Iron Cradle (S12) and the racing crews running cars between the fronts (S14), which carry no condition (A-12); the Second Chance burning (S13), after the last front; and the end of the night (C1).
5. Each front is its own checkpointed section, and none can be lost for good (section 4).
6. Troop 66’s Sacred Cookie Truce holds on both sides of the Purge (FS-16’s premise); SYS-19 says how at Gate 10.
7. There is no free roam on Curfew Night. It runs on into Maturity Day (section 10).
8. On Maturity Day, M-C3-09’s parts S2 to S6, which play “if” a territory “is allied”, use the same test as the fronts: any outcome of that territory’s choice (CH-16 to CH-20) but not reached (decided here).

## 18. World facts and character knowledge

M18: “Keep world facts separate from character knowledge.” This section is the method; DOC-07 at Gate 11 applies it to the whole story, before any script is written.

**Two ledgers** (fixed).

- **World facts** (WF-nnn): what is true in the story and from when. A world fact never depends on who knows it.
- **Knowledge** (KF-nnn): who holds a fact, from which row, how they learned it, and whether they can pass it on. A holder can also hold a belief that is false; the entry says “believes”, names the world fact it gets wrong, and says when, if ever, the belief ends. A holder who was told something and passes it on without vouching for it, as a reporter prints what she was told, holds a claim: the entry says “was told”, names the world fact, who told her and from which row (decided here).

**Holders.** Every named character, by speaker ID; each house as a body, meaning what its boss knows, by its faction ID; “the city” (holder ID CITY), meaning what is public and what the news and the street can say; and the player, who knows more than any character.

**Rules for lines** (fixed).

1. A speaker states as true only what he knows. A speaker who believes something false may say it; the script marks the row `[BELIEF: WF-nnn]` in its Then cell so that no reader takes it for canon. A speaker who lies about a ledger fact knows the truth; the row is marked `[LIE: WF-nnn]`. A speaker who passes on a claim (Two ledgers) without vouching for it may state it as he was told it; the row takes the BELIEF mark, naming the world fact the claim may get wrong, and the knowledge entry says “was told” (decided here).
2. A speaker says nothing about an event he was not at and was not told of.
3. Objective text and recaps say only what the man played knows. The radio, the news and the street say only what the city knows. A document says only what its writer in the world would know.
4. The player knows more than the characters: he has seen all three Chapter 1 blocks and Thayer in each. No line may use what only the player saw.
5. A change in knowledge is written once, as LEARNS on the row where it happens. A knowledge condition (`KNOWS …`) reads it.
6. Knowledge that depends on a choice is conditional. CH-10, for example, decides whether C-Note and Ryo know what Dulce did in his hours with the Notary, and every later line by either of them about it reads CH-10.
7. Nobody forgets, unless a script makes forgetting an act the story shows.
8. Before M-C2-06.C2, where each man says who sent him, none of the three knows the others’ Chapter 1 lives beyond what he has seen and been told; no earlier line uses them.
9. In Chapter 3 the survivor knows what that man knew at the end of Chapter 2, and what he learns after (section 12).
10. A fact the story does not use later needs no ledger entry; anything a later line, condition or recap relies on does.

**The secrets the story turns on.** These come from the spine, as the first entries DOC-07 must hold. DOC-07 fixes each holder and row.

| World fact | Who holds it, and when the others learn |
| --- | --- |
| The Viktor Krane the houses chose died in the Bond’s first winter, and the Regulator is machines; there was never only one of him | Thayer alone. The table learns at M-C3-10, when Krane walks out of every door and the Notary recites the estate |
| The Notary holds every account as recited, the estate among them | The Notary, as words he keeps. He speaks them only at a recital (M-C3-10) |
| Thayer chose the three from the queue and sent one job sheet | Thayer. Each man learns at his tender (M-C2-13) that his own boss filed him, from the photograph |
| Evie Vance works for Thayer | Vance and Thayer. The survivor learns at the double-cross (M-C3-02) |
| Each of the three is alive | Each house privately, from the paper (end of M-C2-03); then the exposures of section 13; Lev at the wedding (M-C2-10); Paloma, of Dulce, at the wedding |
| Who sent each man to the depot | Each man, of himself, from Chapter 1. The other two from M-C2-06.C2 |
| The depositor of record on the Eclipse’s account is Dulce, and after him Paloma | Paloma, who keeps the page. Ambrose has never asked (spine §4). DOC-07 fixes what Dulce knows from the statement in M-C1D-15 |
| The Bond’s filings were photographed before they burned | Thayer. The three see their own at M-C2-13; the survivor finds the archive at M-C3-12 |
| BlackStone’s depot report is false | The depot’s commander and Thayer (M-C2-03) |

## 19. Era 1 and Era 2 (SYS-15; A-13, A-17)

### 19.1 The line

The baseline left W-02 for this gate to fix. It is fixed here.

1. Era 1 runs from the first scene of the game to the opening of the seals in M-C3-13. Era 2 runs from then on (D-53; baseline W-03). The story is played straight and grounded until its end (W-01; D-16, D-17).
2. In Era 1 nothing science-fictional or supernatural is seen, used, or stated as fact. Such things exist in Era 1 only as rumour: a character may repeat one, and the camera never confirms it.
3. The ceiling of Era 1 technology is the GDD’s own grounded hardware: Bates Corporate Security’s robot attack dogs and armed drones (F-39), BlackStone’s military kit, and the Reserve’s lock, which reads Thayer’s pulse through an implant his insurer required (spine §1). Nothing above it appears in Era 1.
4. Two things in Era 1 are above the line, and the spine puts both at the end: the room full of Kranes on the vault deck (M-C3-10) and the seals opening (M-C3-13). That is “the turn, the one thing in the story that is not grounded” (spine §4). Krane is machines all through Era 1, and nothing shows it before M-C3-10; the stories that he never sleeps, has not aged and was seen at two audits in one hour are the only signs (SA-08).
5. The postgame plays in the first days of Era 2 but is the story’s aftermath (A-17, section 16). The GDD’s Era 2 activities and systems are parked for the Era 2 phase (D-67; Inventory checks section M). What appears in the city once the seals open is named district by district in PG-03 (Gate 94), whose eight pools name at least the items the table below gives them and play none of their activities.

### 19.2 The Dark Stalker in Era 1 (D-65; A-13; A-18; D-66 parked)

1. He is met in play only in Birdwatching (M-C2-21), an optional Chapter 2 job. Everywhere else in Era 1 he is heard of and never met: crows on the wires, news of men found hanging from gargoyles for the police (TX-08), and street talk (TX-09), each said as the city would know it (section 18).
2. He breaks bones and does not kill (A-13). No Era 1 line or scene shows him kill or says that he has. The men he takes are found hanging, alive, for the police.
3. He never looks up the hill. He leaves the Cliffs’ trade alone, though his neighbours fly the crew’s product in on their own jets (M-C2-21).
4. His costume and his three gadgets, the grapnel, the EMP mine and the harpoon coil, follow Rachel’s character sheet (A-18). The Beak he drives in Birdwatching is his pursuit car (M-C2-21.S3), not the Prototype Beak Mk. I, which is the Night Stalker’s race prize (DOM-23) and is parked with PG-09.
5. He is not a responder in Era 1. No heat level, wanted level or free-roam event brings him. The GDD’s Tier 6, “Super Villain”, is his Era 2 heat level, parked with D-66.
6. Whether the man under the beak is shown to be Corbin Rook is Gate 73’s (A-11). Until then no Era 1 line names Corbin Rook as the Dark Stalker.
7. Being caught by him in Birdwatching is a fail with its own fail scene (M-C2-21.S7; section 4): he hangs the crew from a gargoyle, the retry follows, and nothing of it is kept.

### 19.3 “No Funny Money” (OD-07; baseline W-08; ruling 8)

Ruling, decided here. **It is not a rule of the world.** Fortuna Bay has banks, cards, wires, royalties and coins: the label washes cash through streaming numbers (spine §2), Paloma’s bank keeps accounts with balances and a next of kin (spine §1), and the Rugpull Boyz paid their fee “in coins nobody can spend” (L-03). The GDD made it a rule of its contest (p1), and the contest is not used (R-01). What survives is a custom of the Bond, which is Thayer’s system, as OD-07’s working assumption had it: everything posted to the Bond moves as cash and numbered bearer certificates, carried by hand, counted at the Palazzo and recorded nowhere (spine §1). So:

1. Money paid into or out of the Bond is physical in every script: cash and bearer paper, never a transfer.
2. The crew’s Chapter 2 take is bearer paper, which Vance cashes (spine §3).
3. Whether the player’s own money must be carried and stored is a question about the game’s economy, which is outside this package (D-48: implementation is tracked separately). No line promises it either way.

OD-07 is closed when this section passes review (baseline section 8: “OD-07 also needs a passed review”).

### 19.4 Every GDD item, and its home

The 43-page GDD (GDD-A) governs. The 24-page GDD (GDD-B), which Rachel called outdated (D-67), repeats GDD-A’s sections 1 to 9 word for word, except two of its three protagonists and the lines that depend on them. Its first protagonist is the Corrupt Cop, “The Rat”, where GDD-A has C-Note: GDD-A records the swap in its section 12 (“The Corrupt Cop is replaced by Cedric ‘C-Note’ Banks”). Its third is the Yakuza Assassin, where GDD-A leaves the slot open. Section 1 and sections 4 to 8 were compared line by line and match, apart from GDD-A’s version tag. So every row below covers both files, and GDD-B’s own items are rows 140 to 142 and 147. Page numbers are GDD-A’s printed footers.

What the Home column means. **An inventory ID**: an item of this program uses it. **World**: it is in the Era 1 city and may be seen or mentioned, but no item needs it. **Rumour**: in Era 1 it may only be spoken of, never seen. **PG-03.L1 to L8**: the postgame pool that names it among what the city sees in that district once the seals open (L1 Old Downtown and the Hood; L2 New Downtown; L3 the Cliffs; L4 Paradise Strip and Latin Town; L5 Docks and Trench; L6 Chinatown and Little Okinawa; L7 the Iron Cradle and El Barrio; L8 Sector 51 Outskirts and the Overgrown Reserve). **Parked**: the activity or system waits for the Era 2 phase and is on no gate (Inventory checks section M). For the GDD’s sections 6 to 8 the basis is D-67, “those activities are all era 2”; for anything else it is Rachel’s message of 12:27Z on 5 December, “era 2 will be next, which is sandbox stuff”. **Not used**: GDD storyline, which the new story does not use (D-18; D-50 to D-52), with the ruling.

| No. | GDD item | Page | Era | Home in this program |
| --- | --- | --- | --- | --- |
| 1 | The contest: $10 million in stolen physical assets in 30 days, for the CEO’s $1 trillion kingdom | 1 | — | Not used: GDD storyline (R-01; ruling 6) |
| 2 | The two registers: straight crime drama beside a satirical playground | 1 | 1 and 2 | Kept as tone: straight until the end (W-01), with the satire carried by the low and mid-tier crews (W-04). The playground’s science fiction is Era 2 |
| 3 | “No Funny Money” | 1 | — | Not a rule of the world; a custom of the Bond (19.3) |
| 4 | The CEO’s naming pin | 1 | — | The antagonist’s name is OD-02 (working name Conrad Thayer) |
| 5 | The protagonist table: C-Note, the deposed Kingpin, the open slot | 1–2 | 1 | The characters as the baseline keeps them (C-01 to C-03). Their GDD clocks and loops are not used (R-12) |
| 6 | The four-act campaign, the Day 10 Collision, the enemy-AI lines and win endings | 2–4 | — | Not used: GDD storyline (rulings 2 to 7, 9, 14, 54; D-52) |
| 7 | Old Downtown: Gothic towers, gargoyles, steam vents, brownstones | 4 | 1 | World. The gargoyles are where the Dark Stalker leaves men (M-C2-21) |
| 8 | The Abandoned Garage HQ | 4 | — | Not used: the GDD crew’s base (D-52; OD-11, device 2). The building may stand, unused |
| 9 | The National Guard Armory | 4 | 1 | World |
| 10 | Haunted Victorian mansions | 4 | 1 and 2 | The houses are world. The hauntings are Era 2: rumour, then PG-03.L1 |
| 11 | The bricked-up subway DARPA Portal Ring | 4 | 2 | Rumour; PG-03.L1 |
| 12 | New Downtown: marble, glass towers, monorails, blimp masts, private checkpoints | 4 | 1 | World; neutral ground by the Banker’s wish (spine §2) |
| 13 | The Central Reserve mega-vaults | 4 | 1 | The Reserve is one vault among them (spine §1) until the table votes it to sea (M-C2-09) |
| 14 | The Kuro-Kai corporate towers | 4 | 1 | T-LO-TO2, T-LO-CQ2 |
| 15 | The Peninsula Club, the assassin hotel | 4, 9 | 1 | M-C2-11; W-03; FS-10 |
| 16 | The Bates Foundation and Cash-Prize Pavilion, with its 24/7 Brain-Link volunteer line | 4 | 1 and 2 | The pavilion is world (baseline L-02). The Brain-Link line is Era 2 (baseline C-33): PG-03.L2 |
| 17 | Purchasable supertower penthouses | 4 | 2 | Parked, with the Hall of Exploits: sandbox content, put after Era 1 by Rachel’s 12:27Z message |
| 18 | The unlisted Floor 13 robotics vault | 4 | 2 | Above the line: rumour; PG-03.L2 |
| 19 | Billionaire Cliffs: walled compounds, private forests, helipads, radar domes | 4 | 1 | World; the depositors’ ground (M-C1D-19, M-C3-05, W-10) |
| 20 | Lethal laser perimeters on the Cliffs | 4 | 2 | Above the line: in Era 1 the Cliffs are guarded by men, dogs, and Bates’s robots and drones. PG-03.L3 |
| 21 | Masked Illuminati ritual lodges | 4 | 1 | World: the lodges stand and what happens in them is rumour. No ritual has any effect |
| 22 | The cliffside tech lab and its stealable prototype gear | 4 | 1 and 2 | The lab may stand, closed. Its prototypes are above the line: PG-03.L3 |
| 23 | The Continuity Doomsday Bunker | 4 | 1 | World |
| 24 | Gill Bates’s Terrarium | 4, 22 | 1 | M-C3-05: Bates seals himself inside (spine §4) |
| 25 | Rookwood Manor and its ten thousand crows | 4 | 1 | World: Corbin Rook’s estate. The crows line the wires in M-C2-21 |
| 26 | Rookwood Manor’s permanent raincloud | 4 | 2 | Above the line: Rookwood has ordinary weather in Era 1. PG-03.L3 |
| 27 | Paradise Strip: beaches, neon, nightclubs, strip lounges | 5 | 1 | World |
| 28 | The Rigged Palazzo | 5, 9 | 1 | M-C2-05 (the count); W-05; M-C3-08.S6 |
| 29 | The Coastal Air Force Base | 5 | 1 | World |
| 30 | Hangar 18-B’s reverse-engineered saucer | 5 | 2 | Rumour; PG-03.L4 |
| 31 | Docks and Trench: cranes, fish markets, naval piers, Pier 7 | 5 | 1 | World; SF-19 (Pier 7); the ship holds station over the Trench (M-C3-09) |
| 32 | The Kingpin’s Ocean Crate spawn | 5 | — | Not used: a GDD beat of Dulce’s (R-12; baseline C-01) |
| 33 | Sub-Pen 09 drydock | 5 | 1 and 2 | The drydock is world. Its fission core belongs to Project TOMORROW, parked |
| 34 | Offshore Supermax Island | 5 | 1 | M-C3-15 to M-C3-22 (baseline L-18) |
| 35 | Vanishing billionaire Ghost Yachts | 5 | 2 | Rumour; PG-03.L5 |
| 36 | The Megalodon and the Movie Kraken | 5, 11 | 2 | Rumour; PG-03.L5. Their hunts are parked |
| 37 | Overgrown Reserve: park gates giving way to fog and redwoods | 5 | 1 | World |
| 38 | The LARPers’ sheet-metal castle | 5 | 1 | L-02 |
| 39 | Owl Grove’s billionaire effigy rituals | 5 | 1 | World, as row 21 |
| 40 | Midnight Mafia grave-diggers | 5 | 1 | World |
| 41 | The cursed woods shrine | 5 | 2 | Rumour; PG-03.L8 |
| 42 | The fake-boulder genetics hatch and the escaped Velociraptor | 5, 10 | 2 | Rumour; PG-03.L8. Its hunt is parked |
| 43 | Sector 51 Outskirts: craters, radar domes, quarry tunnels, scrub mesas | 5 | 1 | World: a test range is grounded. The quarry tunnels are the Cave Emirate’s (P-05) |
| 44 | The 4th Reich’s Bell-UFO crater | 5 | 2 | With F-13 (W-02): PG-03.L8 |
| 45 | The Men In Suits’ containment hangar | 5 | 2 | With F-30: PG-03.L8 |
| 46 | The Lab Coat Cabal’s observatory | 5 | 2 | With F-14: PG-03.L8 |
| 47 | The Velvet Bunker, Citizen Strike’s stadium | 5, 22 | 2 | Parked with Citizen Strike |
| 48 | Crater Graboids | 5, 11 | 2 | Rumour; PG-03.L8 |
| 49 | Circles of 1980s meth-cooking Winnebagos | 5 | 1 | World |
| 50 | The Iron Cradle: tenements, foundries, car canyons, 747 skybridges, no police | 5–6 | 1 | World. Each Chapter 1 block ends at its car park; the Scrappers (L-05); the first army’s front (M-C3-08.S12) |
| 51 | The Cradle Death Race | 5–6, 14, 20 | 2 | Parked (D-67; baseline L-08 sent it here). Its streets stand in Era 1 with no race |
| 52 | The Fist Club under Sunken Station Zero | 5–6, 9, 15 | 2 | Parked as ACT-04 (D-67). Baseline W-07 had put it in Era 1 as a hustle; D-67 overtakes that. Rachel’s D-80 makes it robot fights only, with no bare-knuckle bouts |
| 53 | The Smelter Pit Robot Arena | 5–6, 11, 15 | 2 | Parked |
| 54 | Constitutional Joe’s Frankenstein Chop Shops | 6 | 1 and 2 | The chop shops are world. Welding war-rigs for the Death Race is parked |
| 55 | The Goldfinger Car Crusher and the 100-foot electromagnet crane | 6 | 1 | World, as scrapyard machinery. Their playable uses are parked with the sandbox |
| 56 | Brick-Top’s hog pen | 6 | 1 | World (baseline 4.1, world reference) |
| 57 | The possessed 1958 coupe “Ruby” (DOM-22) | 5–6 | 2 | W-02 (baseline section 5): PG-03.L7 |
| 58 | The cyber-Rottweiler “Chopper” | 5–6 | 2 | Above the line: PG-03.L7 |
| 59 | The concussed Cold War giant robot; the Pinto car-trebuchet | 5–6 | 2 | PG-03.L7. The trebuchet is parked with the sandbox |
| 60 | Non-surface layers: catacombs, flood tubes, the seabed | 5 | 1 and 2 | The tunnels are world. What lives in them is Era 2 (baseline L-09) |
| 61 | The Teenage Mutant Toads and the Plague Sensei | 5, 10 | 2 | Rumour; PG-03.L1. Their hunt is parked |
| 62 | The 35-foot albino sewer croc | 5, 11 | 2 | Rumour; PG-03.L1 |
| 63 | Crystal-domed Atlantis and Barnacle Davey’s galleon | 5, 11 | 2 | PG-03.L5. Davey’s duel is parked |
| 64 | Latin Town | 6 | 1 | World: the Eclipse’s ground (section 13) |
| 65 | The Hood, the “Rich Ghetto” | 6 | 1 | The Crown’s ground: C-Note’s block (M-C1N-20 to M-C1N-23); T-HD items |
| 66 | Little Italy | 6 | 1 | T-LI items |
| 67 | Little Okinawa | 7 | 1 | T-LO items |
| 68 | Chinatown | 7 | 1 | T-CT items; the Notary under Red Lotus guard (spine §1) |
| 69 | The Powderkeg Quarter | 7 | 1 | P-05; W-02 |
| 70 | The Makeshift Trailer Park | 7 | 1 | W-08; FS-13 |
| 71 | Each enclave’s crime-lord fantasy: its loops, toys, throne room and retinue (the Scarface desk and the pet tiger, pimpmobiles, the espresso court, katana duels, teahouse gunfights, tunnel smuggling, lawn-chair rule and the pet grizzly) | 6–7 | 2 | Parked with the sandbox (Rachel, 12:27Z), and the story has no empire (D-09; ruling 48, which Gate 94 reopens for the postgame: section 16). The tiger is with the safari |
| 72 | Genre-switching, and dress codes that change how people treat you | 7 | 2 | Parked with the sandbox (Rachel, 12:27Z) |
| 73 | El Barrio | 17, 25 | 1 | World. Street racing there as an activity is parked (ACT-03); the story’s own races stay (A-17) |
| 74 | Hype Row | 9, 12 | 1 | W-06; FS-07 |
| 75 | The six high-tier syndicates (F-01 to F-06) | 7–8 | 1 | The houses of Chapters 2 and 3: the territories, P-01, FS-01 to FS-05 |
| 76 | Troop 66, “the Green Sashes”, and the Sacred Cookie Truce (F-07) | 8 | 1 | FS-16; TX-22; SYS-19 (CH-42). Gate 10 rules whether the troop appears before the turn (ruling 8) and writes the answer here and into SYS-19 |
| 77 | Troop 66’s arsenal: the gun under the tablecloth, the cookie-carton drones, the felony merit badges | 8 | 1 and 2 | The felony merit badges are World: the troop wears them wherever it appears in Era 1 (FS-16; TX-22). The gun under the tablecloth is World with them, a threat that is shown; how the troop’s arms show, and whether they are ever used, is ruling 8’s part for Gate 10 (baseline section 6), which may make it Rumour (section 20.3). The cookie-carton drones are not above the Era 1 line, which already holds Bates’s armed drones (19.1; row 130). Whether the troop flies them in Era 1 is part of the same question as its other arms, ruling 8’s part for Gate 10, so they are held for Gate 10 with the gun, not ruled on here (section 20.3) |
| 78 | The $100 billion mass text that “awakened” the troop | 8 | — | Not used: GDD storyline (ruling 7) |
| 79 | The 4th Reich Chrononauts (F-13) | 8 | 2 | W-02: PG-03.L8 |
| 80 | BlackStone Asset Group (F-08) | 8 | 1 | The Bond’s carrier and bailiff (spine); P-03 |
| 81 | The Chosen Ones (F-09) | 8 | 1 | W-02; FS-09 |
| 82 | The Black Cats (F-10) | 8 | 1 | W-01; FS-08 |
| 83 | The White Hoods (F-11) and the Cave Emirate (F-12) | 8 | 1 | P-05 |
| 84 | The Lab Coat Cabal (F-14) | 8 | 2 | W-02: PG-03.L8 |
| 85 | Purse-Head Moms (F-15) and Las Tóxicas (F-16) | 9 | 1 | W-09; P-06; FS-14 |
| 86 | The Copper Tweakers (F-17) | 9 | 1 | L-01 |
| 87 | Boomers (F-19), LARPers (F-20) and AntiFun (F-25) | 9 | 1 | P-04 (Boomers and Antifun); L-02 (LARPers); FS-17 (Antifun) |
| 88 | Rugpull Boyz (F-21) and Alpha Swole (F-22) | 9 | 1 | L-03; L-04 |
| 89 | The Deadstock Cartel, “the Crease Police” (F-27) | 9 | 1 | The Sneakerheads under Rachel’s name (P-14, open at Gate 10): W-06; FS-07 |
| 90 | The two-wheel gangs: Iron Hogs MC, Redline Crotch-Rockets, the Manbun E-Bike Gang (F-23) | 9 | 1 | W-07 (Iron Hogs). The other two ride with the racing crews (L-06) |
| 91 | The highway battle crews: 2 Fast 2 Familia, Blown-V8 Wreckers, Touge Drift Kings, Baja Trophy Raiders (F-24) | 9 | 1 | W-04 and FS-11 (2 Fast 2 Familia). The others ride with the racing crews (L-06) |
| 92 | The Peninsula Club as a faction (F-26) | 9 | 1 | As row 15 |
| 93 | The Men In Suits and the Disguised Aliens (F-30) | 9 | 2 | W-02: PG-03.L8 |
| 94 | The Rigged Palazzo and the Velvet Syndicate (F-29, F-18) | 9 | 1 | The G-Mafia under Rachel’s name (P-14, open at Gate 10): M-C2-05, W-05, FS-06, SYS-21 |
| 95 | The Loose Cannon Precinct (F-28) | 9 | 1 | P-02 |
| 96 | The Fist Club as a faction: the shirtless boss, the empty chair, the sleeper favours | 9 | 2 | Parked with ACT-04, which is robot fights only since D-80 |
| 97 | The factions’ combat gimmicks (minivan drive-bys, oat-milk smoke bombs, counterfeit-cash cannons, chains, harpoons) | 7–9 | 1 where grounded | The faction dossiers (Gates 9 and 10) take up what fits Era 1. Anything above the line is Era 2 |
| 98 | The vehicle roster’s supernatural and science-fiction cars: “Ruby” (DOM-22) and DOM-21’s lightning at 88 mph | roster | 2 | Baseline section 5 (W-02): PG-03.L7. Every other roster vehicle is Era 1 unless its faction is Era 2 |
| 99 | The roster’s crews and clubs (F-35) | roster | 1 | World. The racing crews ride in L-06; the Billionaire Apex Club is W-10 |
| 100 | The monster safari: the Poacher’s Butcher Shop, the hunts, corpse hauling, live capture, the Cliffs’ fighting pits | 10–11 | 2 | Parked (D-67) |
| 101 | The giant movie anaconda | 10 | 2 | PG-03.L5 |
| 102 | The man-eating Bengal tiger | 10 | 2 | PG-03.L4 |
| 103 | The evil killer clown of the Old Downtown drains | 10 | 2 | PG-03.L1 |
| 104 | The giant vampire bat of the Gothic belfries | 10 | 2 | PG-03.L1 |
| 105 | The bonus horrors: the Concrete Trophy-Hunter, the Crater Graboids, the Trillionaire Wolfman, the Scrapyard Blob | 11 | 2 | PG-03.L2, L8, L3 and L7 |
| 106 | The sky playground and the Traveling Circus: jetpacks, wingsuits, poker blimps, the human cannon | 11 | 2 | Parked |
| 107 | Cosplay transformations, the Dark Stalker knockoff suit among them | 11 | 2 | Parked |
| 108 | Ripperdoc chrome and Smelter mech fights | 11 | 2 | Parked |
| 109 | The abyssal bosses: Barnacle Davey and Kuthulu | 11 | 2 | Parked |
| 110 | Sneakers as power-ups (Space Force Ones and the rest), the sneaker wall, the shoe-shine thrones | 12 | 2 | Parked. Rare shoes as contraband and goods are Era 1 (W-06, FS-07); their powers are not |
| 111 | Tier 6 wanted status, “Super Villain”: the Dark Stalker as a responder | 13 | 2 | Parked with D-66. In Era 1 he is as 19.2 says |
| 112 | Unsealing ancient spirits; the Ghost Crushers | 13 | 2 | Parked; rumour; PG-03.L1 |
| 113 | Tutorial-proof roaming weapon skins | 13 | 2 | Parked |
| 114 | The Hall of Exploits | 13 | 2 | Parked |
| 115 | The rule that every gang fields a team in every sub-game | 14 | 2 | Parked |
| 116 | Midnight pink-slip street racing: its tiers, its stakes and the welcher blacklist | 14, 17–18 | 2 | Parked as ACT-03 (D-67). The story’s own races are Era 1 (A-17: M-C1R-14, M-C1R-15, SF-06, FS-11, T-RU-O, L-06, W-04) |
| 117 | The Night Stalker’s 3 AM race and the Prototype Beak Mk. I (DOM-23) | 18 | 2 | Parked as PG-09 (baseline proposal P-20, for the race and its prize car) |
| 118 | Concrete Jam, 3v3 streetball at the Gold Cage | 14, 16 | 2 | Parked as ACT-02 |
| 119 | The Fist Club, the martial dojo circuit and the Smelter Pit robot league | 14–15 | 2 | Parked: the Fist Club as ACT-04, robot fights only since D-80, the rest with the sub-games |
| 120 | Starlight Bowling and Midget Darts | 14–15 | 2 | Parked: bowling as ACT-01, darts with the sub-games |
| 121 | The Cradle Death Race and Cradle Carnage, with Uncle Slag, “Frostbite” and Zorg & Kevin | 14, 20–21 | 2 | Parked (baseline L-08; D-67) |
| 122 | Project TOMORROW: the Tomorrow-Man Mk. 0, the reactor heist and Kuthulu | 14, 18–19 | 2 | Parked |
| 123 | Citizen Strike, the Velvet Major: Gill Bates’s Brain-Link OS, Meemaw Ethel, the Root Key | 14, 22–24 | 2 | Parked (baseline C-33). Gill Bates himself is Era 1 (M-C3-05) |
| 124 | The living GDD note | 24 | — | No item: a note on work in progress |
| 125 | The two-era architecture | 25 | — | Kept and reshaped as 19.1 (W-01 to W-03; D-53) |
| 126 | Side pillars as Era 1 “taste-test” street hustles: bowling, 3v3 pickup, El Barrio street racing, the Fist Club | 25 | 2 | Baseline W-07 put them in Era 1. Rachel’s ruling (D-67) overtakes it: all four are parked, and D-80 makes the Fist Club robot fights only |
| 127 | The Regulator’s containment grid shattering and the encrypted mass broadcast | 25 | — | Not used as staged: Era 2 opens when the Regulator settles every account and every seal opens (M-C3-13; D-53) |
| 128 | Bates Chemicals & Pharmaceuticals | 25 | 1 | World: Gill Bates’s company (baseline C-33) |
| 129 | Pharma-grade precursors and catalyst vaults | 25 | 1 | World. No item uses them: Dulce’s product is flown in on his clients’ jets (M-C1D-22) |
| 130 | Bates’s robot attack dogs and armed drones | 25 | 1 | The ceiling of Era 1 technology (W-02; F-39). They hold BlackStone to a standstill in M-C3-05 |
| 131 | Bates Juice, the synthetic adrenal serum with its surge and crash (baseline W-06) | 25 | 2 | Above the line. In Era 1 it exists only in Bates’s locked cleanrooms, unseen, and at most as rumour: no Era 1 line or scene shows it used, sold or cut into product. Its spill onto the street and its surge and crash are Era 2: PG-03.L2 names it, and its use is parked |
| 132 | Bootleg Bates Juice in the Tweakers, Alpha Swole, the Smelter Pit and the hit squads | 25 | 2 | As row 131 |
| 133 | Viktor “The Regulator” Krane, the unseen auditor (C-32) | 25–26 | 1 | The spine’s Regulator (SA-08): machines all through Era 1, seen as more than one man only at M-C3-10 |
| 134 | The R-800 reveal in the siege, the Sector 51 and Bates origin, the CPU dead-man’s switch | 26 | — | Not used: Rachel chose that the reveal is written new (D-53; R-15) |
| 135 | Mateo “Cuchillo” Cruz, and Krane’s cleaners | 26 | 1 | Cruz is a reference (C-35). The cleaners are the spine’s: “the men his cleaners take are never found” |
| 136 | The Kingpin’s story spine, its flashbacks and its Chapter 1 systems | 26–32 | — | Not used (D-50 to D-52; R-12). The people in it are kept as baseline 4.1 lists, and Inventory checks section G says which the story uses |
| 137 | C-Note’s sixteen beats, their detail and the mumble-rap gags | 32–37 | — | Not used (R-12; ruling 32) |
| 138 | The cast matrix and its sample lines | 38–40 | 1 | The characters are kept (C-14 to C-31). Their lines are evidence of voice for Gates 7 and 8, not lines to reuse |
| 139 | Appendix A, the change log; Appendix B, the open items | 41–43 | — | No world item. Its naming items are the baseline’s OD-02 and OD-05; its story items are GDD storyline, not used |
| 140 | GDD-B, sections 1 and 4 to 9 | B 1–24 | As GDD-A | The same text as GDD-A’s: every GDD-A row in this table covers it, rows 143 to 146 and 148 to 151 included |
| 141 | GDD-B’s third protagonist, the Yakuza Assassin, with his enemy-AI line and his win ending | B 2–3 | — | Not used: GDD-A governs, and Rachel’s driver fills the slot (D-22; baseline C-03) |
| 142 | GDD-B’s four acts | B 2–4 | — | Not used, as row 6 |
| 143 | The Dark Stalker’s kit in the GDD: razor Crow-arangs, sonic flock-swarm pellets, the molting Kevlar-feather cloak | 13 | 2 | Not used in Era 1, where his kit follows Rachel’s sheet: the grapnel, the EMP mine, the harpoon coil and the cape (A-18; 19.2). Parked with D-66 for the Era 2 phase |
| 144 | “The Beak”, his turbine battering-ram jet-car | 13, 18 | 1 | M-C2-21.S3: his pursuit car in Birdwatching, plowing through traffic (D-65). It is not the roster’s DOM-23 (row 117) and has no roster ID; section 3, rule 3 names it as the one vehicle outside the roster |
| 145 | Corbin Rook, the “ornithology philanthropist”, and his exhausted butler | 13 | 1 | DOS-52; World. No Era 1 line names Rook as the Dark Stalker before Gate 73 decides (19.2) |
| 146 | Rookwood Manor’s guano cave, and the Tier 6 response to anyone who trespasses in it | 13 | 2 | Parked with row 111 |
| 147 | GDD-B’s first protagonist, the Corrupt Cop (“The Rat”): his persona, his daughter’s surgery and his handlers, his Suicide Errands for the Volkov Bratva, his enemy-AI line and his win ending | B 1–3 | — | Not used: GDD-A governs, and its version 2.4 replaced him with C-Note (GDD-A section 12), whom the baseline keeps (C-02) |
| 148 | The F.B.P.D. (F-32) | 25 | 1 | P-02, the Mayor’s police, with the Loose Cannon Precinct in front (row 95); TX-09.L15; the police of free roam (section 5) |
| 149 | Cardinal Block and Cobalt Court (F-33), the red-banner and blue-banner crews | 39 | 1 | T-HD-TO1; TX-09.L12 |
| 150 | The Chinchilla Kings (F-38), the Crown’s squad name in the three-on-three bracket | 17 | 1 | T-HD-TO2; TX-09.L12; the roster’s Crown cars (BRD-12). The bracket itself is parked with ACT-02 (row 118) |
| 151 | Section 7’s opening list of what the sandbox supports: street vice, prostitution rackets, pink-slip racing, human and organ trafficking, big-game marlin fishing, paramilitary terrorism, cosmic rituals | 11 | 2 | Parked as sandbox systems (D-67, which covers sections 6 to 8). Pink-slip racing is row 116 and the rituals are row 21. The story’s own Era 1 crime is its missions’: the drug trade, the label’s laundering, the Bond. Nothing else on the list has an item |

**What the sorting settles.** Baseline W-02 is fixed as 19.1. W-06, Bates Juice, is Era 2 (rows 131 and 132). W-07 is overtaken by D-67 (row 126). L-08’s Cradle Death Race is Era 2 (row 51). Ruling 8’s Era 2 sorting is closed here; its part on Troop 66’s weapons stays with Gate 10, and row 77 gives the arms a place until then. OD-07 closes with 19.3. PG-03 is to name, by district, the items the rows above give it. Rows 143 to 146 come after GDD-B’s because the Birdwatching test (section 23) found GDD-A page 13’s account of the Dark Stalker’s kit and car without a row. Rows 147 to 151 come last because Gate 4’s first review found GDD-B’s first protagonist, three factions of the baseline (F-32, F-33, F-38) and page 11’s list without one.

### 19.5 The Era 2 sandbox’s decisions, as this program uses them (D-89)

The Era 2 sandbox decided its open questions under Rachel’s D-89 (“no blockers, you guys decide ill veto later if i see something i dont like”) and logged them as ED-001 to ED-105 in its decisions log (era2-sandbox/04\_decisions\_log.md, read at 22:09Z on 7 December). The rows that touch this program’s canon came here to be recorded or objected to. This section is this program’s answer to each, decided here under D-89; each stands until Rachel vetoes it. One part of one row is not taken: ED-050’s name for DOM-22, because it would change a vehicle of Rachel’s roster (second table). No row is otherwise objected to. The labels in 19.4 and in the baseline stay the GDD’s, because they name the source item; a script, a sample line, a card or any other in-game text uses the in-game name in the second table.

| ED rows | The question | This program’s answer |
| --- | --- | --- |
| ED-001, ED-033, ED-068 (XQ-01, XC-01, J1) | Is the player’s Era 2 money physical cash? | Agreed. 19.3 leaves the player’s economy outside this program, so physical cash is the sandbox’s rule for Era 2 and changes no story item. The postgame’s money stays as section 16 and ACT-07 give it |
| ED-003 (XQ-03); ED-031 | Whom does the player play in Era 2? | Agreed: the survivor (section 16). ED-031 (whether C-Note runs the pimp empire) is moot while that stands |
| ED-010, ED-034 (XQ-10, XC-02) | The robot club’s name | Agreed: robots only on both sides (D-80), and the name is open. This program keeps “the Fist Club” as its working name (rows 52, 96 and 119) and takes whichever name closes it |
| ED-012 (XQ-12) | Is map MI-089’s Wall Ledger Era 1, Era 2 or both? | Agreed: Era 2. No item of this program uses it |
| ED-015 (XQ-15) | Does Romeo Dupree run in Era 2? | Agreed: he lives on every branch (DOS-25, Outcome), so Era 2 may use him. Where he stands when it opens follows his card’s Outcome section, by route and CH-26’s value |
| ED-024 (XQ-24) | Who owns the Alibi hotel chain? | Noted: the sandbox’s Gate 46 proposes an owner and asks this program then. No item of this program names one |
| ED-026, ED-075 (XQ-26, XQ-20, J9) | How does story content treat a sculpted survivor? | Agreed: sculpting changes looks only and opens after the postgame closes, so no content of this program meets a sculpted survivor; the survivor’s name, history and voice stay this program’s |
| ED-030, ED-036 (XQ-30, XC-04) | When do the police and BlackStone come back? | Agreed: when the postgame closes, after PG-08. Section 16’s postgame world is unchanged: until then no police or BlackStone answer the player. Who pays them after that is the sandbox’s to write; no item of this program says |
| ED-032 (XQ-32) | Are the G-Mafia, the Sneakerheads and Antifun the GDD’s Velvet Syndicate, Deadstock Cartel and AntiFun? | Agreed: this is this program’s own proposal P-14 (baseline), which Gate 10 closes as the sandbox decided it, under Rachel’s names (D-29). OD-09 (whether two of them are wildcards against the Purge) is a separate question and stays with Gate 10 |
| ED-035 (XC-03) | Who is the R-800, the player’s first trophy? | Settled by Rachel’s D-82 (03:09:14Z on 7 December): the first trophy is the head of the Krane the survivor destroys at the archive’s last door (M-C3-12.S6); the mount and the trophy system are Era 2. In-game text calls it a Krane; “R-800” is the GDD’s label (row 134) and no line says it |
| ED-070 (J3) | What cash does the player bring into Era 2? | Agreed: $1M, all dirty, and the Alibi at E rank. No item of this program fixes the survivor’s money at the end, and what the crew carries out is crime money |
| ED-074 (J7) | Is SEA-11, the MY Sovereign, for sale? | Agreed: no. SEA-11 is not Thayer’s yacht, the MY Good Standing (SEA-28) |

| ED row | The GDD’s label (19.4 row) | In-game name | This program’s call |
| --- | --- | --- | --- |
| ED-042 (XO-06) | Real weapon models, and the gun under the tablecloth (row 77) | Named by kind: machine pistols, gold-plated micro machine pistols, a belt-fed light machine gun, plasma-rigged wartime SMGs, 1940s semi-auto service rifles | Adopted. No text of this program names a real weapon model; row 77’s gun is named by its kind when Gate 10 rules on the troop’s arms |
| ED-044 (XO-08) | Real brands (rows 59 and others) | By kind: designer bags, a family minivan, armoured luxury SUVs, pickups, ex-police sedans, a tuned compact, sports cars, armoured police trucks, a 1970s compact that burns (row 59’s car-trebuchet), aviators; a roster vehicle by its in-world name (section 3, rule 3) | Adopted |
| ED-045 (XO-09) | Troop 66’s cookies and the scouting body (row 77; baseline F-07) | Mint Medallions and Coconut Canoes; the Medallion Mafia, the Medallion Mincer, the Canoe Shredder; “Troop 66” or “the scouts”, never a real scouting body’s name. The felony merit badges stay | Adopted, as D-85’s reading already reads it (its own hat and sash, no real organisation’s name or branding) |
| ED-048 (XO-14) | The 747 skybridges (row 50) | Jumbo-jet skybridges; the roster’s AIR-09 keeps its in-world name | Adopted for in-game text |
| ED-049 (XO-15) | The Crater Graboids (rows 48 and 105), the clown of the drains (row 103), the Concrete Trophy-Hunter (row 105), the giant movie anaconda (row 101) | The Crater Sappers, Mister Merriment, Glass-Eyes and Old Wallace, with the looks and signatures ED-049 gives them | Adopted. Row 48’s Era 1 rumour uses the in-game name |
| ED-050 (XO-16) | Brick-Top’s hog pen (row 56), the Goldfinger Car Crusher (row 55), “Ruby” (DOM-22; rows 57 and 98) | The Swill Yard, the Gilt Press; DOM-22 stays “Ruby”, the roster’s possessed 1958 coupe | Adopted for the hog pen and the crusher; Inventory checks section N, row 18, now says so. Not adopted for DOM-22: the vehicle roster is Rachel’s and canon (D-74), and the sandbox’s Old Mercy, a possessed 1949 funeral-home limousine, would change the car’s year and body as well as its name. DOM-22 stays as the roster, rows 57 and 98 and DOS-02 give it until Rachel rules; the proposal is in the Rachel review log, entry 60 (Gate 9 attempt 1, L-209) |
| ED-051 (XO-17), in part | The Ghost Crushers (row 112) | The Haunt Haulers | Adopted for row 112’s rumour |
| ED-046, ED-052 (XO-11, XO-20) | The roster’s AIR-03, AIR-07, AIR-08, AIR-11, AIR-12, AIR-13, AIR-15 and AIR-19, SEA-01 and JDM-14, and the “Lawn Dart” nickname | The Wichita Skyworks Prairie Hopper, the Gulfwind Longhaul ‘Non-Extradition’, the Gulfwind Quickstep, the Steppe Hauler, the Snowbound, the Swamp King, the Bellwether Kitebug, the Bullhorn, the Thunder Alley Skimrod ‘Contraband’, JDM-14 “Thunder Lizard”; “Garden Spike” | Adopted as those rows’ in-world names from 7 December, which a script uses (section 3, rule 3); the roster’s living doc takes them from its keeper. No text of this program names those vehicles today |
| ED-050, ED-051, ED-054, ED-065, ED-066 | The Peninsula Club (rows 15 and 92), DOM-21’s Flux-88 Gullwing (row 98), 2 Fast 2 Familia (row 91), BlackStone, the Men In Suits (rows 45 and 93), the Cradle Death Race (row 51) | Unchanged | Kept, as the sandbox itself keeps them: they are canon until Rachel rules. Its proposals (the Cornerstone Club, the Downpour Gullwing, Familia Floor It, Slatehouse Asset Group, the Quiet Office, the Cradle Wreck Run) are in the Rachel review log for her call |

## 20. Places held for Gates 10 and 58

Four recurring systems belong in this document but are written later, beside the dossiers they depend on: the alliance (SYS-10) and the territory approaches (SYS-11) at Gate 58, and Troop 66 (SYS-19) and the G-Mafia on the street (SYS-21) at Gate 10. When each is written, it replaces its subsection here through the change log. Until then, each subsection says what the rest of this document already fixes for it, which that gate must keep, and what that gate must decide. A gate that cannot keep one of these rules reopens this document (section 1). It does not write its own exception.

### 20.1 The alliance (SYS-10, Gate 58)

**Already fixed.**

- A wildcard is recruited by finishing its W item, which sets CH-21. One not recruited when Curfew Night starts stays not recruited (10.4, item 7). W-10 opens only after M-C3-05, and P-06 only after W-09 (10.4, item 3).
- The limit on wildcard slots is kept by closing windows, never by a fail. The player is told what a recruitment costs before he commits to it, by a TX-12 warning line at the commit point, as at every point of no return (10.1; 10.4, item 6).
- The cost between the Castellanos and the Bratva is a canon outcome, kept in CH-16 and CH-17 and reached by finishing a mission, never by failing one (section 4). The two partner chains already carry it: T-LI-PA2 wins Little Italy and costs Russia, and T-RU-PA2 wins Russia and costs Little Italy.
- Each recruited wildcard has its own front on Curfew Night (M-C3-08, S2 to S11), and each held or friendly territory has its own (M-C3-07). Section 17 fixes the order and the checkpoints.
- An ally’s lines about how he was won are acknowledgments (section 14). They read CH-16 to CH-21 and never a fail, a skip or a replay.
- Whether the G-Mafia can be recruited at all is Rachel’s open decision OD-09, due before Gate 10 passes, under my proposal P-12. Whatever she decides, SYS-21 (20.4) follows it.
- Troop 66 is never an ally and has no slot (D-61; 20.3).

**Gate 58 decides.** What each wildcard brings to Curfew Night and to the last mission (the territories’ side is each X item’s). How many wildcard slots there are, and the TX-12 line that tells the player. How far the Castellano and Bratva cost goes: whether the other territory closes outright, or only some of its chains do. The men installed in taken territories, and what they say. The alliance’s terms as M-C3-03 sets them (“what he offers every house is the same, your bond back”).

### 20.2 Territory approaches (SYS-11, Gate 58)

**Already fixed.**

- In each territory the entry (E) opens first, then the offer (O), then one approach chain of two missions. Finishing the chain’s first mission commits him to that approach; the chain’s second mission sets the territory’s CH (CH-16 to CH-20) at its last row and hands straight to the outcome item (X), whose part reads it. A territory with no finished chain when Curfew Night starts is “not reached” (10.4, item 5).
- A lost fight or race inside a territory mission is a fail and rewinds (section 4). The only contest the story lets him lose is Lev’s race in T-RU-O (CH-41).
- Only Curfew Night ends the open phase, and the player is warned before it (10.4, items 6 and 7).
- Any condition SYS-11 adds to the opening of Curfew Night must be one the player can meet from every state the open phase can reach, so that the story can never stall (fixed).
- The house that wrote the survivor off keeps hunting him on its own ground until the entry named in section 13 is done, and its territory’s missions then carry its stance.

**Gate 58 decides.** What each of the four approaches requires and costs in each of the five territories. Why not every territory can be reached before the day, and how the player learns that in the story. Any further condition on the opening of Curfew Night, within the rule above.

### 20.3 Troop 66: the truce, the radar and the cookie business (SYS-19, Gate 10)

**Already fixed.**

- The fixed limit: no scout and no minor is ever hurt, on screen or off. A scout who is run over or knocked down gets back up unhurt (section 1; D-59, D-60). No radar stage, fail, retry or line may break this.
- The troop is never recruited, allied or partnered in any mission. It is a prop of the world and an obstacle (D-61). It is not one of the Curfew Night fronts, and its truce holds on both sides of the Purge (section 17).
- The radar is a systemic event, not an item, so it has no mission progress (10.1). It reaches a mission only where that mission’s field 17 names it (section 5). It never runs together with the quiet hunt or a G-Mafia crew (section 5).
- A radar outcome is one of two things: a free-roam fail, which rewinds to the safe place (sections 4 and 5), or a step of CH-42, the one radar result the story keeps. Nothing between the two is kept.
- The radar runs on in the postgame (section 16).
- The troop’s place in Era 1 stands as FS-16 and TX-22 place it until Gate 10 rules on ruling 8. Its arms are row 77 of 19.4.
- TX-22’s three scenes (S1 to S3) are parts outside missions (10.7): written under TX-22’s part sheet in section 3’s format, played between missions, never in a mission unless its field 17 names the radar, with the skipping, quitting and replay rules of 10.7. A scene that ends in the man’s death is a free-roam fail, which rewinds (above).

**Gate 10 decides.** The stages, from the cookie box on the windshield to the warehouse, the chair and the bats, and what raises and what clears each one. Which outcomes rewind and which set CH-42, under section 4. How a stage event meets the police. Ruling 8: whether the troop appears before the turn, written into row 76 of 19.4 and into FS-16. Its weapons, the cookie-carton drones among them: row 77. TX-22’s stages and lines, and the condition forms by which a pool reads the radar (section 3). Whether CH-42’s stage belongs to each man or to the game when the man played changes (the three blocks of Chapter 1, the switches of Chapter 2, the survivor from M-C2-20), and so which man’s radar a TX-22 scene is played on.

### 20.4 The G-Mafia on the street (SYS-21, Gate 10)

**Already fixed.**

- Their crews’ attacks are systemic events. None of them is canon unless SYS-21 gives it a choice in the register (section 4). They never run inside a mission unless its field 17 names them, or together with the hunt or the radar, and they scatter when the police respond (section 5).
- Nothing they take from the player’s pocket is story state. The player’s money is the economy’s, outside this package (19.3).
- They come at each of the three leads in every chapter of Era 1 (A-19). The Second Chance and its quay are safe from them, as from everyone (section 5).
- Their lines are TX-09’s G-Mafia pool. They show their hatred of straight people in their own words (D-68, D-70). The pool sheet follows section 3: written lines only, every condition with its else.
- Once the survivor has recruited them (CH-21), their crews stop coming at him. If he has not, the crews go on through the postgame (section 16). Both hang on OD-09 (20.1).

**Gate 10 decides.** What sets a crew off, where the crews work, what they do and how far it goes, and what being beaten or robbed by one does under section 4. How the recruitment ends it, in lines. The condition forms by which a pool reads a crew’s attack (section 3).

## 21. Every behaviour in Rachel’s brief, and its rule

Gate 4 passes only if every behaviour named in Rachel’s brief (M18) has a policy here or is assigned to each mission’s dossier. This table takes the brief’s words in its order.

| M18’s words | Where it is answered |
| --- | --- |
| Purpose | Dossier field 4 |
| Motivation | Field 5 |
| Prerequisites | Field 6; section 10 |
| Opening | Field 10 |
| Objective flow | Field 11; TX-12 (section 3) |
| Supported approaches | Field 12; LOCAL values (section 1, terms) |
| Exact dialogue | The script format (section 3): every row’s Line cell holds the exact words |
| Decisions | Field 14; CHOICE and ACTION rows (section 3); commit timing (section 6) |
| Success outcomes | Field 15 |
| Failure outcomes | Field 16; section 4 |
| Interruption | Field 17; section 5; in-play interruption (section 9) |
| Abandonment | Field 18; section 5 |
| Retry | Field 19; section 6 |
| Checkpoint behavior | Field 19; section 6 |
| Debrief | Field 21 |
| Consequences | Field 22; section 14 |
| Closure | Field 23; TX-13 (section 3) |
| Required later callbacks | Field 24; section 14 |
| “Define whether failures rewind or become part of canon” | Section 4: a fail rewinds; the canon outcomes are listed, and each is reached by finishing a mission; the one contest the story lets him lose is CH-41 |
| Exact lines, speakers, choices | Section 3: Speaker and Line columns; CHOICE and ACTION rows |
| Entry conditions | Section 3: the If column, each with its else; part entry conditions (field 13) |
| Responses | Section 3: a choice’s rows below its option |
| Destinations | Section 3: → in the Then column; EXIT rows |
| State changes | Section 3: SET, LEARNS, DONE in the Then column; field 22 |
| Interruption behaviour (dialogue) | Section 9: interrupted in play, and interrupted units of a pool; RESUME, RESUME LINE and REQUIRED marks; section 15: a call cut off |
| Return | Section 9: walking away and coming back; section 7 for a mission returned to after a gap |
| Repetition | Section 9: repetition, unit by unit in a pool; ONCE, REPEATABLE and REPEAT marks |
| Priority | Section 9: the seven tiers, and “none” for written units |
| Fallback | Section 9: fallback; DROP; pool fallback lines |
| “Linear scenes may remain linear, and branches may reconnect when their promised consequences are preserved” | Section 3: paths and exits (branches rejoin once what they promised is kept in state, so that rows after the join can read it); section 14, rule 2: every promise is kept by a named later part, or the line is cut |
| Variations in mission order | Section 10 (each chapter’s order, the two Chapter 2 jobs and what each order changes, the open phase) |
| Knowledge | Section 18; field 27; recaps hold only what the player knows (section 7) |
| Relationships | Section 10.1: no hidden meter; relationships move only by the story and the register’s choices, which lines read |
| Character availability | Section 10.1 (who can appear, DOC-10 listing it by state; hosted parts); section 10.6 (arc parts: when each plays and as whom); section 10.7 (the other parts outside missions: the endings, the leads’ conversations, the Second Chance in Chapter 3, the postgame conversations); section 11 (who is played); section 12 (by survivor); section 9 (absent speaker fallback) |
| Interrupted scenes | Section 5 (pause, quitting the game, a crash, leaving a mission); section 9 (in play); 10.6 and 10.7 (parts outside missions) |
| Skipped scenes | Section 9: watched rows can be skipped, and the skip applies all their state; in-play rows are passed only by skip-ahead after three fails (section 6), which is never offered in a contest the story lets you lose |
| Retries | Section 6; retry lines in TX-12 |
| Delayed returns | Section 7: recap on load and after three items between; story time moves only when a mission ends |
| Postgame activity | Section 16, with PG-08 at Gate 94; 10.7 for the postgame conversations and the epilogue cards |
| “Explicit variants, availability rules, or defined shared policies” | Version tags (section 3); section 12 for survivor versions; section 10 for availability; this document for the shared policies |
| Persistent choices tracked through their actual consequences | Section 14; field 24; the register (DOC-06) |
| World facts separate from character knowledge | Section 18 |
| No summary, placeholder or “write later” instruction | Section 3, rules every script keeps |
| No unfilled branch | Section 3: every condition has its else; every path ends at an EXIT |
| No broken reference | Section 3, rules every script keeps (rule 1); every exit is named in the objective flow; field 24 is two-way, owed and received (section 14, rule 3) |
| No unresolved narrative decision | Section 1: a script gate that needs something this document forbids opens a defect, and “decided here” marks what this document settled; section 20 names what Gates 10 and 58 must decide |
| “Runtime-generated outputs cannot be counted as fully authored dialogue” | Section 9: nothing is generated |

The roadmap’s own list for this gate is answered as follows. Failures rewind or become canon: section 4. Interruption and abandonment: section 5. Retry and checkpoints: section 6. Delayed return and recaps: section 7. Replay: section 8. Skipped scenes, skipped and repeated conversations, priority and fallback: section 9. Mission order in each chapter, the order of the six Chapter 2 jobs and what each order changes, and Birdwatching’s window: section 10, with the side-story arc parts in 10.6. Who the player plays in Chapter 2: section 11. Survivor variants: section 12. The quiet hunt: section 13. Callbacks and acknowledgments: section 14. Phone, contacts and messages: section 15. Postgame availability: section 16. The Purge’s answer and Curfew Night: section 17. World facts and character knowledge: section 18. The Era sorting, the Dark Stalker in Era 1 and “No Funny Money”: section 19. The template and the script format: sections 2 and 3. The worked samples, a mission and a pool sheet: section 22. The three test cases, two arc parts and two cases of parts outside missions: section 23.

## 22. Worked samples: M-C1D-21 Pivoting, and two pool sheets

This is one whole mission written to sections 2 to 9 and 18, so that a script gate has a model of every dossier field and of every mark a Chapter 1 mission of this kind uses: CHOICE and ACTION rows, conditions with their ELSE, LOCAL values, watched and in-play ranges, OBJ, CHECKPOINT, RESUME, RESUME LINE, REQUIRED, TRUE, LEARNS, BELIEF, LIE and DOC rows. It has no versions (Chapter 1 has none), no free-roam conversation, no absent speaker and no line that only works once, so it uses no version tag, WALK-AWAY LINE, RETURN LINE, REPEAT, REPEATABLE, DROP or ONCE; section 3 defines those. The pool sheets after it model pools: 22.2 a pool of barks, with its triggers, ON, ONCE, FALLBACK, a belief in a pool and the systemic conditions; 22.3 a pool of exchanges, with units of several rows, a RESUME LINE inside a unit, and a line that differs by state inside a unit. All three follow D-70 and D-71. The mission is Gate 15’s starting draft of M-C1D-21, not a passed script: Gate 15 reviews it with the rest of its missions and may rewrite any of it through the change log. The founders and the reporter speak under role IDs, because Gate 8 has not named them (section 3, rule 2). CH-36’s two values, promoted and bought-out, are this sample’s proposal to the register (DOC-06, Gate 11). The knowledge entries carry sample numbers (WF-S01, KF-S01 and on), which DOC-07 replaces with its own ledger numbers at Gate 11, through the change log. Ruling 20 is open, so no line names or implies Dulce’s nationality.

### 22.1 M-C1D-21 Pivoting: the dossier

| No. | Field | M-C1D-21 |
| --- | --- | --- |
| 1 | ID and title | M-C1D-21 Pivoting. |
| 2 | Gate, chapter and era | Gate 15. Chapter 1, Dulce’s block, seventh mission. Era 1. |
| 3 | Status and assumptions | Inventory status: New. The item carries no assumption mark. Two things this sample depends on are open elsewhere: the founders’ and the reporter’s names (Gate 8), which replace the role IDs without changing a line; and ruling 20 on Dulce’s nationality, which no line here touches. |
| 4 | Purpose | The second rung of Dulce’s rise (spine §2; spine beat 8, “Dulce’s rise”): the white-glove trade works because nobody says what it is, and Dulce shows what saying it costs. It also settles which founder runs the company with him for the rest of Chapter 1 (CH-36), which Chapter 2 and SF-12 pay off. Arcs: none. The founders and the white-glove trade are Dulce’s Chapter 1 business, and no arc’s beat falls here (SA-01’s first beats are the dock and the statement at the party). |
| 5 | Motivation | The company is the only trade on the Cliffs and in New Downtown that no house serves in its own name, and it lasts only while nobody writes about it. After the houses’ nameless runners came for the clinic (M-C1D-20), Dulce comes to the company’s floor in person, to look at the new glass and to let both founders see who owns them now: a man who stops coming by is a man who can be robbed. He knows nothing of the interview until FOUNDER-2 tells him at reception (S1.020). From then he wants two things: the story taken back, and the word “pivoting” understood by the man who said it. He does it himself because he would never send someone to do this. |
| 6 | Prerequisites and trigger | DONE M-C1D-20. It opens when M-C1D-20 ends (section 10.2: Dulce’s block plays in its fixed order). Trigger: the place marker at the lobby elevators of the company’s tower in New Downtown. Entering it starts the mission at S1.010. |
| 7 | Plays as | DULCE throughout. |
| 8 | Versions | None. Chapter 1 has no survivor or pair versions. |
| 9 | Window and order | Required. Open from the end of M-C1D-20 until it is done; M-C1D-22 does not open before it is done. Not part of a sequence. Its start is not a point of no return and closes nothing. |
| 10 | Opening | S1.010: midday, the elevator doors open on the company’s floor. Present: FOUNDER-2 at reception; FOUNDER-1 behind the glass of the conference room on a speakerphone call with REPORTER; nurses packing cases (no lines). |
| 11 | Objective flow | **OBJ 1**, the open line (section 3), shown in free roam while the mission is open, before its first row: go to the tower (TX-12.1); while M-C1D-21 is the next required item it is the main objective line (section 7). → S1.010 to S1.200: the interview, heard while Dulce walks to the glass room (in play). **OBJ 2** from S1.210: catch the founder before he drives out of the garage (TX-12.2). The founder runs for the stairwell; the player follows by the stairs (S1.250 to S1.340) or the elevator (S1.350 to S1.400), and both paths end at the founder’s car on garage level P3 (S1 EXIT A). **OBJ 3** from C1.010: explain pivoting (TX-12.3). C1 plays in full at the car and ends at C1 EXIT A. **OBJ 4** from C1 EXIT A: go back up to the office (TX-12.4). Reaching FOUNDER-2’s desk plays S2, which ends the mission at S2 EXIT A. |
| 12 | Supported approaches | Two, chosen by what the player does at S1.220: the stairwell (LOCAL approach = stairs), a chase on foot down six floors to P3; or the elevator (LOCAL approach = elevator), in which Dulce reaches P3 first and waits at the car. FOUNDER-1 reaches his car 60 seconds after S1.210; the elevator takes 20 seconds. Called within 40 seconds, it reaches P3 before him and S1.360 plays; called later, his car goes past the elevator doors as they open, and fail 4 follows. Rows that read the approach: C1.020, C1.030, C1.060, C1.070, S2.110 to S2.140. Force is not a supported approach: Dulce needs both founders alive (fail 3). Neither approach changes a canon outcome. |
| 13 | Parts | M-C1D-21.S1 The interview (30 lines; from the opening through OBJ 2; always). M-C1D-21.C1 Pivoting, explained (70 lines; OBJ 3; always). M-C1D-21.S2 The other founder (30 lines; OBJ 4, and the debrief; always). |
| 14 | Decisions | S1.220, action: the stairwell or the elevator, a play decision (sets LOCAL approach only; committed at C1.010’s checkpoint; skip-ahead may pass it, with the skip value stairs: field 19). C1.140, dialogue: how Dulce opens the lesson (no state; three paths that rejoin at C1.500). C1.600, dialogue: what the founder tells the reporter (sets LOCAL retraction = medicated or joke; committed at C1 EXIT A’s checkpoint). C1.930, timed dialogue: Dulce’s answer to “Am I still the CEO?” (no state). S2.210, action: what Dulce does with the founder who did not talk (sets CH-36 = promoted or bought-out; committed at once by the checkpoint on its option rows). No section decides an outcome by how it is played. |
| 15 | Success outcomes | One success: S2 EXIT A is reached, with CH-36 set either way. Both approaches and both retractions reach it. State left: DONE M-C1D-21; CH-36 set; WF-S01 true; KF-S01 to KF-S04 held (field 27). |
| 16 | Failure outcomes | Every fail rewinds (section 4). Numbered as in section 4’s list: 1. Dulce dies (TX-12.5). 2. Dulce is arrested (TX-12.6); police come only if he fires a gun in the tower or the garage, or hurts someone in view. 3. A founder dies (TX-12.7); both are protected. 4. FOUNDER-1 drives out of the garage (TX-12.8): he is at his car 60 seconds after S1.210 and out of the gate 15 seconds later, unless Dulce reaches him first. 6. The mission area is abandoned (TX-12.9). No canon outcome is reached by failing. |
| 17 | Interruption | By the player: a pause resumes in place, and only the line it cut plays again; quitting the game or a crash resumes, on loading, at the last checkpoint, with what field 19 says plays there (section 5). Leaving the mission is offered from the retry screen only before C1.010, where LOCAL approach is committed; after it, only the retry (section 5). By the world: none. Police heat is the mission’s own (fail 2); the quiet hunt does not exist in Chapter 1; the Purge, the G-Mafia’s crews and Troop 66’s radar are not named here, so they do not reach this mission. In play: S1.050 to S1.200, while the player walks to the glass room, and S1.250 to S1.330 on the stairs. RESUME rows: S1.080 and S1.140 in the interview, S1.250 on the stairs. Resume lines: S1.060 if REPORTER was speaking when cut, S1.070 if FOUNDER-1 was; on the stairs S1.260 for FOUNDER-1 and S1.270 for DULCE. REQUIRED rows: S1.090, S1.150 and S1.170, because C1 relies on them. A cut longer than fifteen seconds at S1.160, for example, goes as section 9 says: when it is over, S1.170 plays, being REQUIRED, and its LEARNS applies; the lines S1.160, S1.190 and S1.200 are dropped; S1.180 and S1.210 play, so OBJ 2 begins and the checkpoint is reached; the ACTION at S1.220 is offered as usual; and play goes on from there. Nothing on the company’s floor can cut across them but the player himself, by starting a fight or firing a gun, so here the marks keep the rule rather than answer a likely case. No chase row is REQUIRED. |
| 18 | Abandonment | Mission area: the tower, its garage and the block it stands on. Leaving it plays TX-12.10 and gives twenty seconds to return; otherwise fail 6 (section 5). |
| 19 | Retry and checkpoints | Six checkpoints. **S1.010**, the mission start. A fail before S1.210 (fail 1, 2, 3 or 6, while Dulce walks to the glass room) starts the mission again from S1.010, with no retry line (section 6): the interview plays again, its watched rows (S1.010 to S1.040) can be skipped and its in-play rows cannot. A load here shows the TX-13 recap and no objective line, because no objective inside the mission has begun (section 3), and the opening plays again. **S1.210**, the start of OBJ 2. A fail in OBJ 2 retries from here: the interview does not play again, one retry line plays (TX-12.11 or TX-12.12, never the same twice running), and the chase starts again. A load here shows TX-13, then TX-12.2. **C1.010**, the start of OBJ 3. C1 is not in play and nothing in it can fail, so no retry starts here. A load here shows TX-13, then TX-12.3, and C1 plays from its start. **C1 EXIT A**, the start of OBJ 4. A fail in OBJ 4 retries from here: C1 does not play again, a retry line plays, and Dulce is at the car on P3. A load here shows TX-13, then TX-12.4. **S2.220 and S2.230**, after the CH-36 choice (rule 2). S2 is watched and nothing after them can fail. A load here shows TX-13 and no objective line, because OBJ 4 ended when S2 began; S2 plays on from S2.240 or S2.300. The retry lines, TX-12.11 and TX-12.12, are both true at both checkpoints a retry starts from, S1.210 and C1 EXIT A (section 6). No row is ONCE: every line of the chase is as true on a retry. Skip-ahead (section 6): after three fails at S1.210, the chase’s in-play rows can be passed, and with them the play decision at S1.220, which sets only a LOCAL value (section 3); Dulce is at the founder’s car and C1 starts, with the skip value LOCAL approach = stairs, which is fixed, because a failed attempt keeps nothing (section 4). Nothing else can be passed: C1 is a conversation, OBJ 4 is a walk and not a driving, chase, shooting, stealth or fight section, and S2’s CH-36 decision is never offered skip-ahead. |
| 20 | Replay | Reads the state at its first start (section 8): CH-36 is unset, and either value can be chosen without effect. Nothing plays differently. |
| 21 | Debrief | S2.020 to S2.200: FOUNDER-2 shows the correction and asks about the hand, and the pair talk about how Dulce came down (reads LOCAL approach) and what was printed (reads LOCAL retraction). |
| 22 | Consequences | Sets CH-36 (S2.220 or S2.230). DONE M-C1D-21 (S2.360), which opens M-C1D-22. Makes WF-S01 true (C1.520) and gives KF-S01 to KF-S04 (field 27); the correction is public from S2.070. No money or property the story counts changes hands: the envelope at S2.300 is the economy’s, outside this package (19.3). LOCAL approach and LOCAL retraction end with the mission. No window opens or closes except M-C1D-22’s opening. |
| 23 | Closure | Last row S2.360. Dulce is left in free roam at the elevators on the company’s floor, at midday. Next: M-C1D-22 opens. TX-13 recap below. |
| 24 | Callbacks | **Owed.** CH-36 → TX-01.C3, the founders between missions: with promoted, both founders are there, FOUNDER-2 in the window office and FOUNDER-1 with a new title; with bought-out, FOUNDER-1 alone. → M-C1D-22.C1, the first client: one row reading CH-36, which is its first acknowledgment (section 14, rule 7: the next mission). → M-C2-04, the import: with promoted, FOUNDER-2 still runs the clients’ jets, believing Dulce dead; with bought-out, the nurses run them. This is CH-36’s payoff. → SF-12, House Calls for the Dead: whether FOUNDER-2 is among those keeping the trade running. WF-S01 → TX-01.C3: FOUNDER-1’s cast, in every row of his until the end of Chapter 1. **Received.** M-C1D-19 (Dulce bought the company and kept the founders): S1.040, S2.200. M-C1D-20 (the runners at the clinic): S1.010, the new glass. No register choice is read here. |
| 25 | Phone and messages | No call or text starts, interrupts or follows the mission: Dulce comes because he chooses to (field 5), and learns of the interview at reception. Two calls are written inside it: the interview on speakerphone (S1.080 to S1.200) and the retraction (C1.750 to C1.890). No contact is added. M-C1D-19’s dossier (Gate 14) says whether the founders are Dulce’s contacts; if they are, TX-01.L5 writes FOUNDER-2’s answering lines for CH-36 = promoted only, so that with bought-out a call to him goes unanswered (section 15). |
| 26 | Documents shown | The correction, S2.030 to S2.070, on FOUNDER-2’s monitor: kind, look and every line, with one row for each retraction. It has no TX-21 part of its own and counts to S2’s budget (section 3, Documents). |
| 27 | Knowledge | **On entry.** WF-S02: Dulce owns the company and runs product through its nurses. It is made true in M-C1D-19, whose dossier holds its entry; the sample number stands for that entry. DULCE, FOUNDER-1 and FOUNDER-2 know it. REPORTER knows only the rumour she puts at S1.140. The city believes the company is a concierge-medicine start-up. **Made here.** WF-S01: FOUNDER-1’s right hand is broken in his own car door (C1.520), and he wears a cast to the end of Chapter 1. At S1.020 FOUNDER-2 tells DULCE that FOUNDER-1 is talking to a reporter; nothing outside this mission relies on that, so it needs no entry (section 18, rule 10), and S2.090 reads it in the mission. KF-S01: DULCE learns that FOUNDER-1 told REPORTER the company is pivoting and described its new investor (S1.170). KF-S02: who knows WF-S01: DULCE and FOUNDER-1 from C1.520, FOUNDER-2 from the garage camera, shown at S2.150; any of them can pass it on. KF-S03: REPORTER was told that the company is not pivoting and has no new investor, by FOUNDER-1’s lie at C1.850 (\[LIE: WF-S02\]), and prints it (S2.070). Her own lines doubt it (C1.860, C1.880), so the entry is a claim she was told, not a belief (section 18, Two ledgers). The LEARNS is on C1.860, where she says nothing false, so that row carries no BELIEF mark. KF-S04: the city holds the same belief from the correction (S2.070). The news and the street may say it, and nothing in Chapter 1 ends it. |
| 28 | Checks | **Era:** nothing above the Era 1 line: an app, a speakerphone, a security camera, a car. **Fixed limits:** no minor appears; no real person is parodied: Dulce’s personality follows Rachel’s model, a real man’s (D-72), in a character with his own name, look and history, and nothing in the mission is that man’s; Stein Island is not in it. **D-70:** FOUNDER-1 sneers at the Iron Cradle, at Little Okinawa, at the Midwest and at Dulce’s age and “culture”; REPORTER at Latin Town and at her own readers; DULCE at Italians, Russians and the founder’s generation; FOUNDER-2 at Connecticut. Each says it as part of what he wants in the scene, never as a punchline on its own. **D-71:** FOUNDER-1 swears when he is caught, chased and hurt (S1.190, S1.320, S1.380, C1.530), and FOUNDER-2 once, when he is paid off for keeping quiet (S2.320). REPORTER never swears: she is on the record, on a call she is recording, and her weapons are the question that sounds harmless (S1.140, C1.830) and the contempt of a woman who thinks her readers are better than the people she writes about (S1.120, C1.800). That is her voice, not caution: she is the one person in the mission who is not in the trade. Dulce swears seldom and quietly, as a man does among people he owns, and never raises his voice to do it: at C1.540, where the word is the contempt of a man whose chair was used against him, and at S2.330, where it puts a price on silence. His personality is Rachel’s model for him, Pablo Escobar’s (D-72, her answer to review log entry 18; personality only): soft-spoken, courteous and fatherly (S1.270, C1.040, C1.090), generous with money and with care for people’s mothers (C1.990, S2.240, S2.310), proud of what is his (C1.540), and merciless to the man who talked, with the kindness and the cruelty in the same breath (C1.200, C1.440, C1.510). No line names, quotes or depicts Escobar, or names or implies Dulce’s nationality (ruling 20). Gate 7 writes his voice sheet from D-72, and these lines follow it (section 24). Nothing is softened: the hand is broken on screen. **Creative standard:** in this mission Dulce never raises his voice. He is courteous, fatherly and generous, jokes the way a man with all the money jokes, and asks after mothers, and every kindness carries the threat inside it (D-72); the comedy belongs to the man about to be hurt. The violence is shown once. What Dulce says after it is kindness with the threat still in it (C1.990), never a joke that lets the danger off, and the founder’s jargon after it is panic, not a punchline (D-41). Every car named is a roster ID: FOUNDER-1’s is JDM-09 Kaze Motors Overture Hybrid S+, the roster’s New Downtown coupe. |

### M-C1D-21.S1 Scene: The interview

Budget 30; no versions; plays from the opening through OBJ 2; always; DULCE, FOUNDER-2, FOUNDER-1, REPORTER (phone); the company’s floor of a glass tower in New Downtown, its stairwell or elevator, and garage level P3; watched: 010 to 040 and 340 to 400; in play: 050 to 330.

| Row | If | Speaker | Line | Then |
| --- | --- | --- | --- | --- |
| 010 |  | DIRECTION | Midday. The elevator opens on the company’s floor: white couches, glass walls, nurses packing insulated cases. The glass at reception is new since the runners came. | CHECKPOINT |
| 020 |  | FOUNDER-2 | He’s in the glass room. With a reporter. |  |
| 030 |  | DULCE | A reporter. |  |
| 040 |  | FOUNDER-2 | On speaker. You kept us both. You should’ve kept one. |  |
| 050 |  | DIRECTION | FOUNDER-2 goes back to his desk. Through the glass: FOUNDER-1 in a fleece vest, feet on the table, talking down at a phone lying on its back. The player walks. |  |
| 060 |  | REPORTER (phone) | Sorry, you cut out. Go on. | RESUME LINE |
| 070 |  | FOUNDER-1 | Sorry, somebody walked past the glass. Where was I? | RESUME LINE |
| 080 |  | REPORTER (phone) | So when you say pivoting. Pivoting from what? | RESUME |
| 090 |  | FOUNDER-1 | From medicine. Medicine’s a commodity. Our clients don’t want a doctor. They want a guy. | REQUIRED |
| 100 |  | REPORTER (phone) | A guy. |  |
| 110 |  | FOUNDER-1 | A guy who comes to the house. No waiting room full of Iron Cradle tweakers coughing on your shoes. |  |
| 120 |  | REPORTER (phone) | My readers would pay double for that. Most of them haven’t been to Latin Town since the last time it was on the news. |  |
| 130 |  | FOUNDER-1 | And the nurses are incredible. A lot of them are from Little Okinawa. Unbelievable work ethic. Zero opinions. |  |
| 140 |  | REPORTER (phone) | People say your nurses deliver more than IV drips. | RESUME |
| 150 |  | FOUNDER-1 | I can’t comment on what people say. I can say we have a new investor, and he is very old-school. | REQUIRED |
| 160 |  | REPORTER (phone) | Old-school how? |  |
| 170 |  | FOUNDER-1 | Cash. A ring on every finger. Wears white to a meeting like it’s his own wedding. Honestly, we’re learning so much from him culturally. | REQUIRED; LEARNS DULCE KF-S01 |
| 180 |  | DIRECTION | FOUNDER-1 sees Dulce through the glass. His feet come off the table. |  |
| 190 |  | FOUNDER-1 | Shit. I’m gonna have to circle back. |  |
| 200 |  | REPORTER (phone) | Is that a no comment? |  |
| 210 |  | DIRECTION | FOUNDER-1 kills the call, grabs his keys and goes out the far door into the stairwell, running. | OBJ 2; CHECKPOINT |
| 220 |  | ACTION | Dulce follows. No prompt: the player goes through the stairwell door or calls the elevator. Untimed, but the founder keeps running (field 16, fail 4). |  |
| 230 |  | ACTION | a) The stairwell door | SET LOCAL approach = stairs; → 250 |
| 240 |  | ACTION | b) The elevator | SET LOCAL approach = elevator; → 350 |
| 250 |  | DIRECTION | The stairwell. FOUNDER-1 is two flights down, taking the stairs three at a time. | RESUME |
| 260 |  | FOUNDER-1 | \[further down, still running\] You’re still there? Why are you still there? | RESUME LINE |
| 270 |  | DULCE | \[not hurrying, almost kind\] Take your time, son. I have all afternoon. | RESUME LINE |
| 280 |  | FOUNDER-1 | \[shouting up\] I have a board! I have a board of directors! |  |
| 290 |  | DULCE | \[not raising his voice\] You have a stairwell. |  |
| 300 |  | FOUNDER-1 | \[further down\] I’ll give you equity! |  |
| 310 |  | DULCE | I have all of it. |  |
| 320 |  | FOUNDER-1 | \[further down still\] This is a hostile fucking work environment! |  |
| 330 |  | DULCE | I have not started working. |  |
| 340 |  | DIRECTION | Garage level P3. FOUNDER-1 gets the driver’s door of his JDM-09 Kaze Motors Overture Hybrid S+ open. Dulce reaches him before he can sit. | → EXIT A |
| 350 |  | DIRECTION | The elevator. Mirrored walls; a flute plays a song about freedom. Dulce presses P3 and fixes a cuff. |  |
| 360 |  | DIRECTION | Garage level P3. Dulce walks to the JDM-09 Kaze Motors Overture Hybrid S+ parked under the founder’s name and leans on the driver’s door. |  |
| 370 |  | DIRECTION | The stairwell door bangs open. FOUNDER-1 comes out bent double, keys in his hand, sees him and stops. |  |
| 380 |  | FOUNDER-1 | How the fuck. |  |
| 390 |  | DULCE | It is a box that goes down. Your generation should try one. |  |
| 400 |  | FOUNDER-1 | Okay. Elevators are kind of a boomer move. But respect. | → EXIT A |
| EXIT A |  | SYSTEM |  | → C1 |

### M-C1D-21.C1 Conversation: Pivoting, explained

Budget 70; no versions; OBJ 3; always; DULCE, FOUNDER-1, REPORTER (phone); garage level P3, at FOUNDER-1’s car; not in play: the player chooses and cannot walk away (section 9).

| Row | If | Speaker | Line | Then |
| --- | --- | --- | --- | --- |
| 010 |  | SYSTEM |  | CHECKPOINT; OBJ 3 |
| 020 | LOCAL approach = stairs | DIRECTION | Dulce holds the driver’s door wide with one hand. FOUNDER-1 is half in the seat, one leg out, breathing like a man who has always taken the elevator. |  |
| 030 | ELSE | DIRECTION | Dulce straightens off the car and opens the driver’s door for FOUNDER-1, like a valet. |  |
| 040 |  | DULCE | Sit, please. Leave your feet outside, where I can see them. |  |
| 050 |  | FOUNDER-1 | Is this about the interview? Because that was mostly off the record. |  |
| 060 | LOCAL approach = stairs | DULCE | You ran down six floors to tell me it was off the record. |  |
| 070 | ELSE | DULCE | You ran down six floors. I stood in a box. Think about which of us was in a hurry. |  |
| 080 |  | FOUNDER-1 | Look, I can walk you through the strategy. |  |
| 090 |  | DULCE | Good. I love to learn. Explain pivoting to me. |  |
| 100 |  | FOUNDER-1 | Okay. Pivoting is when a company keeps its core and changes direction. Like basketball. One foot stays planted. The other foot moves. |  |
| 110 |  | DULCE | One part stays. One part moves. |  |
| 120 |  | FOUNDER-1 | Yes! Honestly, most guys your age take a whole quarter to get that. |  |
| 130 |  | DULCE | \[a hand on the top of the door\] This is a door. The part that stays is called the hinge. |  |
| 140 |  | CHOICE | Dulce, untimed. |  |
| 150 |  | CHOICE | a) “Put your hand here.” | → 200 |
| 160 |  | CHOICE | b) “Who’s the old-school investor?” | → 300 |
| 170 |  | CHOICE | c) “Who else have you told?” | → 400 |
| 200 |  | DULCE | Put your hand on the frame. Flat. Like you are swearing on your mother. |  |
| 210 |  | FOUNDER-1 | Why? |  |
| 220 |  | DULCE | So you can feel which part moves. |  |
| 230 |  | FOUNDER-1 | For the record, this is exactly the kind of thing that gets a guy canceled. |  |
| 240 |  | DULCE | I have been canceled. A judge did it. Your hand. | → 500 |
| 300 |  | DULCE | Your new investor. The old-school one. Tell me about him. |  |
| 310 |  | FOUNDER-1 | I didn’t say a name. I would never say a name. I said “traditional.” |  |
| 320 |  | DULCE | You said cash. You said rings. You said white, like a wedding. |  |
| 330 |  | FOUNDER-1 | That was a compliment. Culturally. |  |
| 340 |  | DULCE | Which culture? |  |
| 350 |  | FOUNDER-1 | \[far too long\] Money? |  |
| 360 |  | DULCE | Put your hand on the frame. | → 500 |
| 400 |  | DULCE | Who else have you told? |  |
| 410 |  | FOUNDER-1 | Nobody! Just her. And my mom. But my mom thinks anybody with that many rings is Italian. |  |
| 420 |  | DULCE | An Italian would break your legs for this. A Russian would break your mother’s. |  |
| 430 |  | FOUNDER-1 | And you? |  |
| 440 |  | DULCE | Me? I am going to teach you a word, for free. Your hand on the frame. | → 500 |
| 500 |  | DIRECTION | FOUNDER-1 lays his right hand flat on the door frame. Dulce takes the top of the door in both hands. |  |
| 510 |  | DULCE | The hinge stays. The door moves. That is a pivot. |  |
| 520 |  | DIRECTION | He swings the door shut on the hand. Not all the way. Far enough. | TRUE WF-S01; LEARNS DULCE, FOUNDER-1 KF-S02 |
| 530 |  | FOUNDER-1 | \[a sound with no words in it, then\] Fuck! Fuck. Okay! I get it! Core competency! |  |
| 540 |  | DULCE | \[gently, like a father\] No. You don’t get it yet. You sat in my fucking chair, in my office, and told a reporter about me. |  |
| 550 |  | DIRECTION | Dulce opens the door again, slowly, to its stop. |  |
| 560 |  | DULCE | The company. Is it pivoting? |  |
| 570 |  | FOUNDER-1 | No! No. A hundred percent core. |  |
| 580 |  | DULCE | Then call her and tell her so. |  |
| 590 |  | FOUNDER-1 | She’s going to ask why. They always ask why. |  |
| 600 |  | CHOICE | Dulce, untimed. What the founder tells the reporter. |  |
| 610 |  | CHOICE | a) “Say you were on medication.” | SET LOCAL retraction = medicated; → 650 |
| 620 |  | CHOICE | b) “Say it was a joke.” | SET LOCAL retraction = joke; → 700 |
| 650 |  | FOUNDER-1 | I wasn’t on medication. |  |
| 660 |  | DULCE | \[a hand on the door\] You are going to be. | → 750 |
| 700 |  | FOUNDER-1 | She won’t buy that. Business reporters have no sense of humor. They’re all from the Midwest. |  |
| 710 |  | DULCE | Then laugh when you say it. | → 750 |
| 750 |  | DIRECTION | FOUNDER-1 dials with his left hand and puts the call on speaker. Dulce keeps a hand on the door. |  |
| 760 |  | REPORTER (phone) | You hung up on me. That’s usually where it gets good. |  |
| 770 | LOCAL retraction = medicated | FOUNDER-1 | Yeah, so, small correction. All that stuff about pivoting? I was on a prescribed medication. Heavily. |  |
| 780 | ELSE | FOUNDER-1 | \[laughing, badly\] Yeah, so, the pivoting thing? Total bit. We do bits here. It’s a culture thing. |  |
| 790 | LOCAL retraction = medicated | REPORTER (phone) | What medication? |  |
| 800 | ELSE | REPORTER (phone) | My readers don’t really do bits. |  |
| 810 | LOCAL retraction = medicated | FOUNDER-1 | \[looking at his hand\] The strong kind. |  |
| 820 | ELSE | FOUNDER-1 | That’s what made it so funny. |  |
| 830 |  | REPORTER (phone) | And the old-school investor? |  |
| 840 |  | DIRECTION | Dulce shakes his head, once. |  |
| 850 |  | FOUNDER-1 | There’s no investor. It’s me and my co-founder and an app. | \[LIE: WF-S02\] |
| 860 |  | REPORTER (phone) | Fine. I’ll run a correction. You know nobody reads those. | LEARNS REPORTER KF-S03 |
| 870 |  | FOUNDER-1 | That’s great. That’s really great news. |  |
| 880 |  | REPORTER (phone) | You sound like you’re in pain. |  |
| 890 |  | FOUNDER-1 | I’m in a garage. |  |
| 900 |  | DIRECTION | He ends the call and holds the hand against his vest. |  |
| 910 |  | DULCE | Now you understand pivoting. You are the door. |  |
| 920 |  | FOUNDER-1 | Am I... still the CEO? |  |
| 930 |  | CHOICE | Dulce, timed: 8 seconds; silence takes c). |  |
| 940 |  | CHOICE | a) “Ask the hinge.” | → 970 |
| 950 |  | CHOICE | b) “Go see a nurse.” | → 990 |
| 960 |  | CHOICE | c) \[Say nothing.\] | → 1010 |
| 970 |  | DULCE | Ask the hinge. |  |
| 980 |  | FOUNDER-1 | \[to the door, almost\] Okay. | → EXIT A |
| 990 |  | DULCE | Go and see a nurse. On me. We have very good nurses. They come to the house. |  |
| 1000 |  | FOUNDER-1 | \[weakly\] White-glove. | → EXIT A |
| 1010 |  | DIRECTION | Dulce closes the door on him gently this time, and walks to the elevator. |  |
| 1020 |  | FOUNDER-1 | \[through the glass\] Is that a yes? | → EXIT A |
| EXIT A |  | SYSTEM |  | CHECKPOINT; OBJ 4; → S2 AT FOUNDER-2’s desk |

### M-C1D-21.S2 Scene: The other founder

Budget 30; no versions; OBJ 4, and the debrief; always; DULCE, FOUNDER-2; the company’s floor, at FOUNDER-2’s desk; watched: 010 to 360 (a skip stops at the ACTION row, 210).

| Row | If | Speaker | Line | Then |
| --- | --- | --- | --- | --- |
| 010 |  | DIRECTION | The floor is empty; the nurses are out on their rounds. FOUNDER-2 sits at two monitors. On one, the app’s map of the Cliffs, dots moving from house to house. On the other, a news page. |  |
| 020 |  | FOUNDER-2 | \[without turning\] They ran it already. |  |
| 030 |  | DOC | Business news, correction: Concierge-medicine start-up is not pivoting, founder says |  |
| 040 |  | DIRECTION | A grey box at the foot of an article about the company, under a photograph of FOUNDER-1 in his vest, smiling. |  |
| 050 | LOCAL retraction = medicated | DOC | An earlier version of this article quoted the company’s chief executive as saying it was pivoting away from medicine. He has since told us that he gave the interview while taking a prescribed medication. |  |
| 060 | ELSE | DOC | An earlier version of this article quoted the company’s chief executive as saying it was pivoting away from medicine. He has since told us that the remark was a joke. |  |
| 070 |  | DOC | The company is not pivoting and has no new investor. We regret the error. | \[BELIEF: WF-S02\]; LEARNS CITY KF-S04 |
| 080 |  | FOUNDER-2 | Nobody reads corrections. Lawyers and mothers. |  |
| 090 |  | DULCE | You told me. Why? |  |
| 100 |  | FOUNDER-2 | He talks. I don’t. You bought the company. You didn’t buy him a muzzle. |  |
| 110 | LOCAL approach = stairs | FOUNDER-2 | The camera had you on the stairs. Six floors. At your age. |  |
| 120 | ELSE | FOUNDER-2 | The camera had you in the elevator, fixing your cuffs. |  |
| 130 | LOCAL approach = stairs | DULCE | At my age men used their legs. Yours need an app to find their feet. |  |
| 140 | ELSE | DULCE | A man should arrive looking as if he meant to. |  |
| 150 |  | FOUNDER-2 | I saw the garage too. How’s his hand? | LEARNS FOUNDER-2 KF-S02 |
| 160 |  | DULCE | Educated. |  |
| 170 |  | FOUNDER-2 | He’s from Connecticut. They learn everything the expensive way. |  |
| 180 |  | DIRECTION | Dulce looks at the map: the dots, the houses on the Cliffs, a nurse going in at a gate with an insulated case. |  |
| 190 |  | DULCE | You built this? |  |
| 200 |  | FOUNDER-2 | The app. He built the slide deck. You bought both. |  |
| 210 |  | ACTION | Dulce, untimed. What he does with the founder who did not talk. |  |
| 220 |  | ACTION | a) Give him the window office. | SET CH-36 = promoted; CHECKPOINT; → 240 |
| 230 |  | ACTION | b) Buy out his shares. | SET CH-36 = bought-out; CHECKPOINT; → 300 |
| 240 |  | DULCE | His office has the window. Take it. You run the company now. And buy your mother something nice. Tell her it is from me. |  |
| 250 |  | FOUNDER-2 | And him? |  |
| 260 |  | DULCE | He gets a new title. Something with “visionary” in it. Men like him need a word to stand on. |  |
| 270 |  | FOUNDER-2 | He’ll hate that. |  |
| 280 |  | DULCE | He will love it. That is what is wrong with him. | → 350 |
| 300 |  | DIRECTION | Dulce sets a thick envelope on the keyboard. |  |
| 310 |  | DULCE | Your half of the company. At a better price than I paid for it. |  |
| 320 |  | FOUNDER-2 | You’re firing me for keeping my fucking mouth shut. |  |
| 330 |  | DULCE | I am paying you for it, and paying you well. A man who knows how to keep his mouth shut is worth a lot of fucking money. Somewhere else. Not in this city. |  |
| 340 |  | FOUNDER-2 | \[taking it\] I always wanted to live somewhere with no founders. | → 350 |
| 350 |  | DIRECTION | Dulce walks to the elevators. Behind him, on the monitor, the dots go on moving across the Cliffs. |  |
| 360 |  | DULCE | \[to nobody, pressing the button\] The hinge stays. | DONE |
| EXIT A |  | SYSTEM |  | → END |

### M-C1D-21 objective, fail and retry text (TX-12)

| No. | Use | Line |
| --- | --- | --- |
| 1 | OBJ 1, while open in free roam | Go to the company’s tower in New Downtown. |
| 2 | OBJ 2 | Catch the founder before he drives out of the garage. |
| 3 | OBJ 3 | Explain pivoting. |
| 4 | OBJ 4 | Go back up to the office. |
| 5 | Fail 1: Dulce died | Dulce is dead. |
| 6 | Fail 2: Dulce arrested | Dulce is in a police car, and the reporter will hear about it first. |
| 7 | Fail 3: a founder died | A founder is dead. The company needed both of them alive. |
| 8 | Fail 4: the founder got away | The founder drove out of the garage, still talking. |
| 9 | Fail 6: area abandoned | Dulce walked away from the tower with the job unfinished. |
| 10 | Abandonment warning | Go back to the tower. This is not finished. |
| 11 | Retry, true at both retry checkpoints (S1.210, C1 EXIT A), said by DULCE | Again. The founder is still in this building, and so am I. |
| 12 | Retry, true at both retry checkpoints (S1.210, C1 EXIT A), said by DULCE | Again. Nobody leaves this tower until I say so. |

### M-C1D-21 recap (TX-13)

1. Dulce bought a failing concierge-medicine company, kept its nurses, its app and both its founders, and made it the only white-glove trade on the Cliffs.
2. The job: a visit to the company’s floor in New Downtown, to look at the new glass and remind both founders whose company it is.
3. Last time, the houses’ nameless runners came for the clinic, and no house would put its name to them.

### 22.2 A worked pool sheet: TX-05.L7, excerpt

TX-05.L7, “The houses’ quiet hunters in the street”, is one pool of 120 lines for all three houses and all three men (Gate 49). This excerpt is the Cártel del Eclipse’s rows for Dulce on its own ground in Latin Town: 15 of the 120 lines, written to section 3’s pool sheet and section 13’s hunt, as Gate 49’s starting draft of these rows. The watchers and hunters are roles without names and speak under role IDs (section 3, rule 2). Their knowledge follows section 13: at stage 1 the house’s watchers have been told only to call if they see a man who looks like Dulce, and they believe him dead; from stage 3, which is Dulce’s next stage because he has no stage 2 (section 13), they know. WF-S03, “Dulce is alive”, is a sample number that DOC-07 replaces at Gate 11. No line names or implies Dulce’s nationality (ruling 20).

**Trigger table.**

| Trigger | What fires it | Who speaks | Tier | Chooses | Cooldown | Units |
| --- | --- | --- | --- | --- | --- | --- |
| T1 | An Eclipse watcher recognises Dulce on the Eclipse’s ground (section 13, item 1) | ECLIPSE-WATCHER | 5 | Draw | 10 minutes | 010 to 070, one row each |
| T2 | A quiet attempt begins: the plain-clothes car pulls up beside him (section 13, item 2) | ECLIPSE-HUNTER | 5 | Draw | None: one unit each attempt | 100 to 130, one row each |
| T3 | The hunters break off, because the attempt went loud or the police are coming (section 13, item 3) | ECLIPSE-HUNTER | 5 | Draw | None: one unit each attempt | 200 to 230, one row each |

**Rows.**

| Row | If | Speaker | Line | Then |
| --- | --- | --- | --- | --- |
| 010 | HUNT STAGE = 1 | ECLIPSE-WATCHER | \[into his phone, low\] Tell Ambrose his ghost is out here buying cigarettes. No, I’m not high. | ON T1 |
| 020 | HUNT STAGE = 1 | ECLIPSE-WATCHER | Same walk. Same rings. Dead men don’t get to keep the rings, old man. | ON T1 |
| 030 | HUNT STAGE = 1 | ECLIPSE-WATCHER | That man died at the depot. Ambrose said it himself. So who the fuck is that? | ON T1; ONCE; \[BELIEF: WF-S03\] |
| 040 | HUNT STAGE = 3 | ECLIPSE-WATCHER | \[into his phone\] He’s here. White suit, rings, walking like he still owns the block. | ON T1 |
| 050 | HUNT STAGE = 3 | ECLIPSE-WATCHER | You came back to Latin Town? Ambrose said you were stupid. He didn’t say you were this stupid. | ON T1 |
| 060 | HUNT STAGE = 3 | ECLIPSE-WATCHER | Should’ve hid in the Hood, old man. They step over a dead man a night over there. Nobody looks twice. | ON T1 |
| 070 | HUNT STAGE = 3 | ECLIPSE-WATCHER | Keep walking, boss. Oh, sorry. Not boss. Not anything. | ON T1 |
| 100 |  | ECLIPSE-HUNTER | \[window rolling down, friendly\] Get in. Somebody wants to say hello before he says goodbye. | ON T2; FALLBACK |
| 110 | HUNT STAGE = 3 | ECLIPSE-HUNTER | Get in the car. Nobody has to see this. That’s the whole point. | ON T2 |
| 120 | HUNT STAGE = 3 | ECLIPSE-HUNTER | Ambrose stopped asking nicely. Get in the fucking car. | ON T2 |
| 130 | HUNT STAGE = 3 | ECLIPSE-HUNTER | \[getting out, hands open\] Walk with me. Quiet. You know how this goes. You fucking invented it. | ON T2 |
| 200 | WANTED | ECLIPSE-HUNTER | Cops. Go. Go. He’ll keep. | ON T3 |
| 210 | WANTED | ECLIPSE-HUNTER | \[to the driver\] Drive normal. We’re three guys who hate cops, same as everybody in this city. | ON T3 |
| 220 | NOT WANTED | ECLIPSE-HUNTER | Half the street’s got their phones out. Leave him. Ambrose wants him quiet, not famous. | ON T3 |
| 230 | NOT WANTED | ECLIPSE-HUNTER | \[backing off\] Go on. Make noise. Every time you make noise, the whole street remembers your face. | ON T3 |

**Checks, and how it reads.** Every unit here is one row. T1 fires only from stage 1, and Dulce has no stage 2 (section 13), so rows 010 to 030 (stage 1) and 040 to 070 (stage 3) together cover every state that fires it for him, and it needs no FALLBACK (section 3). The Crown’s and the Kuro-Kai’s rows in the full pool read stage 2, for C-Note and Ryo. Row 030 plays once in a save, the first time a watcher sees a dead man walking; after that, stage 1 draws from 010 and 020 only. It is marked BELIEF because the watcher states as true that Dulce died. T2 has three rows for stage 3 and a FALLBACK, row 100, which is eligible only when none of them is, so it is the stage 1 line. T3 reads whether the police are coming: `WANTED` and `NOT WANTED` cover both cases. Each unit is drawn at random, evenly, from the eligible units not yet played in the trigger’s current round (section 3). The tier is 5 throughout (section 9). Nothing here sets story state, and nothing reads what happened in an attempt (section 13, item 4). **D-70:** the watchers sneer at the Hood and at what Dulce has become; the hunters at the police and at the city. **D-71:** they swear where a soldier would, at a dead man who will not stay dead and at a mark who will not get in the car; both speakers swear, so none needs a reason for not swearing. **Era and fixed limits:** nothing above the Era 1 line; no minor and no real person.

### 22.3 A worked pool sheet of exchanges: TX-04.L1, excerpt

TX-04.L1, “Drives: the three in one car”, is one pool of 400 lines for Chapter 2 (Gate 50). This excerpt is two of its units, 12 lines, written to section 3’s units as Gate 50’s starting draft of them. The three men are sworn dead, live aboard the Second Chance and drive one car between jobs. No line names or implies Dulce’s nationality (ruling 20).

**Trigger table.**

| Trigger | What fires it | Who speaks | Tier | Chooses | Cooldown | Units |
| --- | --- | --- | --- | --- | --- | --- |
| T1 | The three men have been in one car in free roam for thirty seconds with no other speech | DULCE, C-NOTE, RYO | 6 | Draw | 5 minutes | 010 to 060; 100 to 150 |

**Rows.**

| Row | If | Speaker | Line | Then |
| --- | --- | --- | --- | --- |
| 010 |  | C-NOTE | That song’s on every station again. Three words in four minutes, and two of them were “skrrt”. | ON T1; UNIT 010–060 |
| 020 |  | RYO | It’s a tire noise. He’s doing a tire noise. |  |
| 030 |  | C-NOTE | I know it’s a tire noise. A grown man got paid to make it. I wrote verses, with words in them, and motherfuckers learned them by heart. |  |
| 040 |  | DULCE | In my day a man who made that noise was the one under the tire. |  |
| 050 |  | RYO | In your day the car had a fucking horse in front of it. |  |
| 060 |  | C-NOTE | Anyway. Like I was saying. | RESUME LINE |
| 100 | DONE M-C2-05 | RYO | The G-Mafia boys at the count looked at me like I was the help. | ON T1; UNIT 100–150 |
| 110 |  | C-NOTE | You were the help. You were the driver. |  |
| 120 |  | RYO | They looked at you like the help’s uncle. |  |
| 130 | CH-09 = bloody | DULCE | They stopped looking at anyone once the shooting started. |  |
| 140 | ELSE | DULCE | They counted every fucking bill twice, in front of us, so we would know they could. I would have done the same. |  |
| 150 |  | C-NOTE | Three straight men in a room full of homos, and somehow we were the ones in fucking costume. |  |

**Checks, and how it reads.** T1 draws between two units. Unit 010–060 has no condition, so T1 always has an eligible unit and needs no FALLBACK (section 3). Unit 100–150 is eligible only once the count is DONE (`DONE M-C2-05` on its first row); inside it, rows 130 and 140 differ by how the count went, `CH-09 = bloody` and its ELSE, and the unit keeps its order either way. Row 060 is C-Note’s resume line: it plays only when the unit is cut while C-Note is speaking and goes on within fifteen seconds, and then his cut row plays again from its start; a cut in Ryo’s or Dulce’s row goes on with that row alone (section 9). If a crash keeps the three apart for longer, the rest of the unit is dropped, and unit 010–060 counts as played only if at least three of its five rows had played. A unit is drawn, repeated and cooled down whole (section 3). The tier is 6: unit 100–150 reads CH-09, but on a banter trigger, which keeps its tier (section 9; section 14, rule 8). Nothing here sets story state, and no unit needs the car radio to be on. **Assumption:** unit 100–150 rests on A-19, as M-C2-05 does: the G-Mafia’s contempt for the crew at the count. The inventory carries it (version 2.5): TX-04 is marked (A-19) and listed among CH-09’s readers, and Inventory checks section H’s A-19 row says what becomes of this unit if limb 2 falls. **Era and fixed limits:** nothing above the Era 1 line; no minor and no real person. **D-70:** C-Note and Dulce sneer at the new rappers, Ryo at an old man, and Ryo and C-Note at how the G-Mafia looked at them; the G-Mafia’s contempt for straight men (D-68) is what the second unit is about, and the three answer it with their own. **D-71:** C-Note swears where his pride is hurt (030, 150), Ryo once, at the old man (050), and Dulce once, at the G-Mafia’s counting (140), which he respects as a man who counted for a living. His calm, his amusement and his approval of a show of strength even when it is aimed at him are Rachel’s model for him, Pablo Escobar’s personality (D-72; section 3, rule 6).

## 23. The rules tried on three missions, two arc parts and two cases of parts outside missions

The roadmap’s check for this gate is to apply the policies to three inventory missions of different types and record any case they do not answer. These are paper applications: each situation below was put to the rules as written in this tab, against the mission’s inventory entry, its parts and the spine. No script was written for them and nothing was played. Two arc parts were tried after Gate 4’s first review (23.5), and two cases of parts outside missions after its second (23.6): an ending inside its mission, and a lead’s conversation between missions. The three missions are of different kinds: an optional Chapter 2 job with a fail scene (M-C2-21 Birdwatching), a Chapter 3 territory item with survivor versions and a race the story lets you lose (T-RU-O Owed), and a Chapter 2 side story that centres on one man (SF-09 The Wake). Writing the sample mission (section 22) was a fourth application. Every case found is listed at the end of this section with what was done about it, and the rules above already carry the fixes.

### 23.1 M-C2-21 Birdwatching (Gate 38)

| Situation | What answers it |
| --- | --- |
| When it can be played, and what happens if it never is | 10.3, item 5, and 10.5: it opens when the import and the count are both DONE; M-C2-21.C1 always plays straight after the second job’s debrief, hosted by that job’s mission (10.1, Hosted parts); its window closes when M-C2-06 starts, with the point-of-no-return warning (10.1; section 5). Not taken: MISSED, `CH-43.taken = no`, set by M-C2-06’s first row, and TX-04.L4 and TX-05.L9 play their ELSE. Taken: M-C2-21.C3 acknowledges it and pays it off (10.3, item 5). |
| A long gap between Vance’s list (C1) and the job | Not answered at first: section 7 gave a recap only before an item starts, and this one has already started. Fixed: section 7, rule 2, now covers an item that waits on the map after one of its parts. |
| Who is played | Section 11, item 3: a crew job; the dossier names the man at each objective, by talent by default, so Ryo drives the escape (S3 to S6); the other two act as the script says. |
| The crew is caught | Section 4, fail scenes, and 19.2, item 7: S7 plays (the gargoyle), then the retry from the last checkpoint. Nothing is kept, and only the mission’s own retry lines may refer to it. |
| How CH-43 is decided | An outcome decided by how a section is played: committed when the escape objective is complete (section 6), never by a fail (section 4). Its chase sections may be skipped after three fails, and the dossier names the skip value, which is one of CH-43’s outcomes (section 6). |
| The Dark Stalker in Era 1 | 19.2: met only here; breaks bones and does not kill; his kit is Rachel’s sheet; not named as Corbin Rook before Gate 73; not a responder. |
| His car, the Beak | Not answered at first. The script rule that every car named is a roster ID (section 3, rule 3) met a car the roster does not list and 19.2 says is not DOM-23, and GDD-A page 13’s account of his kit and car had no row in 19.4. Fixed: section 3, rule 3, now names the Beak as the one vehicle outside the roster, and 19.4 has rows 143 to 146. |
| The police during the chase | Section 5: inside a mission, police heat is the mission’s own. Section 4: an arrest is a fail unless the dossier writes it into the flow. The pursuit car his harpoon coil drags away is scripted (S6). |
| The quiet hunt in Old Downtown | Sections 5 and 13: the hunt never runs inside a mission. If Gate 38 runs any of the chase over a house’s ground, field 17 says whether its watchers appear, with their rows; otherwise they do not. |
| Old Downtown at night in free roam | 19.2, item 1: he is never met there. Crows on the wires and street talk only. |
| Quit, crash, abandonment | Section 5: resume at the checkpoint; the mission area is the escape route, drawn in field 18. |
| Replay and postgame | Section 8: replayable, keeping nothing. Section 16: closed with Chapter 2. |
| The fixed limits and D-70 | No minor is placed in it (section 4). The crew and the Rookwood gala’s people speak their prejudice in their own words (section 3, rule 5). |

### 23.2 T-RU-O Owed (Gate 61)

| Situation | What answers it |
| --- | --- |
| Survivor versions | Section 12 and section 3, Versions: T-RU-O.C1 has 50 shared rows true for all three and 30 rows for each survivor; T-RU-O.S1 has /D and /N versions only, so its entry condition is `SURVIVOR = D OR SURVIVOR = N`, and for a Ryo survivor C1’s /R rows say the race is owed after the day (the ELSE). |
| Lev’s race lost | Section 4: the one contest the story lets you lose; the loss plays its loss rows and the mission goes on; never retried; no skip-ahead (section 6) and no scene skip, because its rows are in play (section 9). |
| A wreck, leaving the course, or quitting mid-race | Not answered at first: a fail mid-race rewound to before it and so ran the race again, which would let a player escape a losing race by crashing out. Fixed: section 4 now counts a wreck, leaving the course or giving up as losing. A pause resumes in place, mid-race; quitting the game or a crash resumes at the checkpoint before the race, because the result is committed only at the finish (sections 5 and 6). |
| A Ryo survivor | CH-41 is set in PG-05 and read nowhere before it (section 16; the register). |
| The epilogue | END-EP.L8 reads CH-41 only where it was set; otherwise its ELSE, no card (section 14, rule 4). |
| A Dulce or C-Note survivor who never ran it | Not answered at first: PG-05 is Lev’s rematch “if the race was run”, and nothing said what happens if it was not. Fixed: section 16 now closes PG-05 for them, and Lev is not met in the postgame. |
| Its place in the open phase | 10.4, items 3 and 5: the entry, then the offer, then one chain. If Curfew Night starts first, Russia is “not reached” (CH-17) and CH-41 stays unset. |
| The cost between the Castellanos and the Bratva | 20.1: whether T-LI-PA2 (“costs him Russia”) closes T-RU-E and T-RU-O, or only some of Russia’s chains, is Gate 58’s to write in SYS-10. This document fixes that it closes windows, is told before the commitment, and is kept in CH-16 and CH-17. Assigned to Gate 58 by the roadmap; not a gap in this gate’s scope. |
| What Lev knows of a Dulce or C-Note survivor | Section 18: Lev has known since the wedding that dead men walk (M-C2-10). What he knew of each man is DOC-07’s; lines read it with `KNOWS` conditions, each with an ELSE (section 3). |
| The Purge and the hunt in Russia | Inside a mission neither runs unless field 17 names it (section 5). The Bratva has no sworn-dead man of its own, so no quiet hunt is Russia’s (section 13). |
| D-70 | Lev and the survivor each show the city’s prejudice in their own words (section 3, rule 5). |

### 23.3 SF-09 The Wake (Gate 51)

| Situation | What answers it |
| --- | --- |
| Which man is played | Section 11, item 4: a crew story; any man can start it; Ryo is played at the objectives inside the wake, and the other two act as the script says; the lines are the same whoever started it. |
| Its shape | Section 2: one dossier; fields 9 to 23 for each of its three encounters, the invitation (C1), the wake (S1) and the eulogy (C2). |
| Ryo is recognised at his own wake | Section 4: cover blown is a fail (condition 5) and rewinds. Section 13: no recognition outside the spine’s missions changes the hunt’s stage. |
| The wake on the Kuro-Kai’s ground | Sections 5 and 13: the hunt does not run inside the encounter unless field 17 names the house’s watchers, with their rows. |
| Before or after Ryo is exposed (M-C2-19) | 10.5: the window spans both. Lines may read `DONE M-C2-19`, each with its ELSE (section 3). |
| The mourners think he is dead | Section 18, rule 1: their rows are marked `[BELIEF: …]` against the world fact that he is alive. |
| The three together | Section 9: TX-04 speaks when two or three men are together; no man can switch away inside an encounter (section 11, item 2). |
| Left unfinished at M-C2-13 | Sections 5 and 10.5: MISSED. Its finished encounters keep what they set; nothing of an unfinished one is kept, and none can hold a committed choice, because a mission that has committed one cannot be left (section 5). |
| A long gap between encounters | Section 7, rule 2: the TX-13 of the encounter about to play, which each encounter has (section 3). |
| Replay after Ryo’s death | Section 8, item 4: a replay brings back the men as they were. |
| A later mention of the wake | SF-09 sets no choice. Any later line that mentions it reads `DONE SF-09` and has a MISSED row (section 14, rule 4). |
| Postgame | Section 16: closed with Chapter 2; replay only. |

### 23.4 What the tests and the sample found, and what was done

| No. | Found by | The case | Done |
| --- | --- | --- | --- |
| 1 | Birdwatching | An item that has started and waits on the map had no recap rule | Section 7, rule 2 extended |
| 2 | Birdwatching | The Beak is a named car outside the roster; GDD-A page 13’s kit and car had no Era row | Section 3, rule 3; 19.4 rows 143 to 146 |
| 3 | Owed | A fail inside a race the story lets you lose ran the race again | Section 4: a wreck, leaving the course or giving up is a loss; an interruption resumes before the race |
| 4 | Owed | PG-05 for a Dulce or C-Note survivor who never ran Lev’s race | Section 16: PG-05 does not open for them |
| 5 | Owed | How far the Castellano and Bratva cost reaches | Assigned to Gate 58 (20.1), with the rules it must keep |
| 6 | The sample | An in-play speaker’s resume line had no mark | Section 3: RESUME LINE, and a resume line for every speaker who can be cut off |
| 7 | The sample | No form for a world fact becoming true, or for an objective beginning | Section 3: `TRUE WF-nnn` and `OBJ n` |
| 8 | The sample | A lie about a ledger fact had no mark | Section 18, rule 1: `[LIE: WF-nnn]` |
| 9 | The sample | A document with no TX-21 part had no budget | Section 3, Documents |
| 10 | The sample | Option rows had no speaker word | Section 3, Choices |
| 11 | The sample | The holder IDs for a house and for the city | Section 18, Holders |
| 12 | The sample | M-C1D-22 must give CH-36 its first acknowledgment, and the inventory did not list it as a reader | Inventory (version 2.2): CH-36 read in M-C1D-22 |
| 13 | Drafting section 9 | In Chapter 2 a man alone in free roam had no bark pool | Section 9: his Chapter 1 pools, less the lines marked CHAPTER 1 ONLY; Inventory (version 2.2): TX-01 to TX-03 |
| 14 | Drafting section 10 | The two Chapter 2 jobs’ own conversations read CH-07, and the inventory did not list them | Inventory (version 2.2): CH-07 read in M-C2-04 and M-C2-05 |
| 15 | Drafting section 20 | Two or more systemic events could start together in free roam | Section 5: one at a time; police and the Purge never held back |
| 16 | Drafting section 20 | Troop 66’s arms had no Era | 19.4, row 77 |

### 23.5 Two arc parts: SA-01.C1 and SA-10.C1 (Gates 44 and 39)

Gate 4’s first review found that arc parts had no rules. Section 10.6 now gives them, and these two parts were put to it on paper, against the inventory and the spine.

**SA-01.C1, “The bank across the street: Dulce watches, sworn dead”** (60 lines; Gate 44).

| Situation | What answers it |
| --- | --- |
| Is it a mission | No: an arc part (section 1). Its arc sheet places it between missions (10.6, item 1), because nothing in it can fail: Dulce watches. |
| When it can play | 10.6, item 2. The arc’s beats run: the dock, the statement at the party, the bank across the street, the wedding where Paloma knows the old don. It needs Chapter 2’s free roam and Dulce sworn dead, so its anchor is no earlier than the end of M-C2-18, and its deadline is no later than M-C2-10, the wedding, the next beat of its arc. Gate 44 names both on the sheet. |
| If the player never goes | 10.6, item 3: it plays straight before M-C2-10’s opening, cutting to the street and switching to Dulce. Nothing ever reads it as MISSED. |
| Who is played | Dulce (10.6, item 4). Its marker shows only while the player is playing him. |
| The quiet hunt | While it plays, systemic events are off, and its marker does not show while Dulce is wanted or hunted (10.6, item 5). If the bank is in New Downtown, the hunt never runs there anyway (section 13). A row in which someone recognises him is the script’s, and changes no stage (section 13). |
| Paloma | A named character: she is seen in watched rows or out of his reach (10.6, item 5; section 4). She does not see him: she learns he is alive only at the wedding (section 18, the secrets table). |
| Choices and knowledge read | No choice: the register gives SA-01 none. Dulce knows what Paloma is to Thayer from the statement at the party (M-C1D-15), which DOC-07 fixes (section 18). |
| Walking away, quitting | A conversation: walking away ends it, and it restarts at its last RESUME row when he comes back or at the deadline (10.6, item 6; section 9). Quitting the game loads the last save, and it plays again from its start. |
| Recap and replay | No recap (10.6, item 7). Replayed from the arc’s page, keeping nothing (section 8, item 8). |
| D-70 and D-71 | Every speaker in it shows his prejudice in his own words, and swears where the line needs it (section 3, rules 5 and 6). |
| Found | The premise names no one for Dulce to talk to. That is content, not a rule: Gate 44 names the other speaker on the arc sheet (his collector on the phone, or whoever stands beside him). Nothing in the rules is missing. |

**SA-10.C1, “Dulce and C-Note, alone”** (60 lines; Gate 39, revised at Gates 45 to 47).

| Situation | What answers it |
| --- | --- |
| Placement | Between missions (10.6, item 1). |
| When it can play | It reads CH-10, set in M-C2-07 (whether C-Note and Ryo stay in the room for Dulce’s hours), so its anchor is M-C2-07 or later (10.6, item 2), and its deadline is no later than M-C2-13, where the kill night starts and the grudge must already be there. The pair’s bond before the Notary is carried by M-C2-06’s optional pair conversations, which Gate 39 writes with it (roadmap, Gate 39). |
| If the player never goes | It plays straight before M-C2-13’s opening, and the point-of-no-return warning follows it (10.6, item 3). |
| Who is played | One of the pair, named on the arc sheet, with the other present (10.6, item 4). The rules prefer neither; Gate 39 names him, and the marker shows only while the player is playing that man. Ryo is not there: the part is “alone”. |
| Reading CH-10 | Every row that reads it has a row for each value, or its ELSE (section 3). CH-10 is always set by then, because M-C2-07 is required (10.3, item 4). |
| Knowledge | From M-C2-06.C2 each man knows who sent the others (section 18, rule 8), so the pair can say it. What Dulce did in his hours with the Notary is known to C-Note only if he stayed in the room (CH-10; section 18, rule 6). |
| Versions | None: it plays before the survivor is chosen (section 12). |
| Revision | Gates 45 to 47 revise it for the kill through the change log; its published row numbers stay (section 3). |
| Interruption | Walking away ends it; it resumes at its last RESUME row (section 9). Aboard the Second Chance nothing systemic can reach it in any case (section 13). |
| Replay | From the arc’s page; both men come back as they were then (section 8, items 4 and 8). |
| Found | Nothing new. |

### 23.6 Parts outside missions: END-D inside M-C3-14 with the epilogue cards (Gates 83 and 84), and TX-01.C3 (Gate 18)

END-D is Dulce’s ending: END-D.C1 (Paloma, six variants by CH-23 and CH-14), S1 (Mani and Benny as he left them, by CH-22 and CH-24), S2 (who stayed with him off the beach, CH-32), S3 (Thayer’s end remembered, CH-31) and S4 (C-Note and Ryo as they died, CH-13 and CH-33). TX-01.C3 is the founders between missions in Dulce’s block, to which the sample in section 22 owes CH-36 and WF-S01.

| Question | END-D, M-C3-14 and END-EP |
| --- | --- |
| Where it is written | Gate 84 writes M-C3-14’s dossier and parts, then END-D’s part sheet and its five parts (10.7, item 8). M-C3-14’s field 13 lists END-D’s parts, “played here, owned by END-D”, and PG-01.S1 and PG-01.C1 at its start, which Gate 83 writes with PG-01’s part sheet. |
| When it plays | Only for a Dulce survivor: each END-D part’s entry condition is `SURVIVOR = D`, and END-N’s and END-R’s never hold. M-C3-14 follows M-C3-13 in the sequence (10.4, item 8): PG-01.S1, PG-01.C1, M-C3-14.S1, M-C3-14.C1, which hands to END-D.C1 and takes play back at its exit, END-D.S1 to S4 in number order, then M-C3-14.S2, which ends the mission (10.7, item 1). |
| Variants | Each part’s rows read the choices its inventory row names, every condition with its ELSE (section 3): END-D.C1 reads CH-23 and `CH-14.promised`; S1 reads CH-22 and the fields of CH-24; S2 reads CH-32 by membership; S3 reads CH-31; S4 reads `CH-13.N` and `CH-13.R` with CH-33. The variant counts are A-14’s. |
| Quitting, loading and skipping | M-C3-14’s checkpoints govern (section 6, rule 1: one at the start of each objective after a scene), and its dossier names them. Quitting the game resumes at the last of them (section 5). The watched rows of END-D’s scenes can be skipped, and the skip applies their state (section 9); END-D.C1 is a conversation, so its lines can be advanced but it is never skipped whole. Nothing in it can fail (section 4). |
| Replay | With M-C3-14, reading the state at its first start, so the same variants play (section 8, items 3 and 9). |
| The epilogue | When M-C3-14 ends, END-EP’s cards play in order (10.7, item 7): L1’s five territory cards by CH-16 to CH-20, L2’s ten wildcard cards by membership of CH-21, L3 by CH-29, L4 by CH-30, and so on to L12 by CH-26. Each card’s trigger chooses By state, and a card with no subject plays its ELSE: L8’s card reads CH-41, set for a Dulce survivor only if T-RU-O.S1 was run, and otherwise plays nothing. Quitting during the cards shows them again from the first; then the postgame opens. |
| Found | The inventory gives the last conversation two parts, M-C3-14.C1 and END-D.C1. 10.7, item 1 now says which rows each holds: M-C3-14.C1 the rows that are the same in every state, END-D.C1 the variants. Nothing else unanswered. |

| Question | TX-01.C3, the founders between missions |
| --- | --- |
| Where it is written | Gate 18 writes TX-01’s part sheet and its four conversations, beside the pool sheets of TX-01.L1 to L5 (section 3, Where scripts live). |
| When it can be had | Between missions in Dulce’s block (10.7, item 1): from the end of M-C1D-19, where Dulce buys the company and keeps both founders, which the part sheet names, until M-C1D-17, the block’s car-park mission, starts. Trigger: the founders on the company’s floor. Optional. |
| What it reads | `DONE M-C1D-21`: before it, the founders as M-C1D-19 left them; after it, CH-36, with promoted both founders and with bought-out FOUNDER-1 alone (the sample’s field 24), each condition with its ELSE. WF-S01: from M-C1D-21 on, FOUNDER-1 wears his cast in every row of his. |
| Callbacks | The sample’s field 24 owes CH-36 and WF-S01 to TX-01.C3, and TX-01’s part sheet records them as received (section 14, rule 3). Because TX-01.C3 is optional, it is neither CH-36’s only acknowledgment nor its payoff: those are M-C1D-22.C1 and M-C2-04, which always play. |
| Walking away, quitting, returning | Walking away ends it, and coming back restarts it at its last RESUME row after one return line (section 9). Quitting the game loads the last save, and it plays again from its start when the founders are next visited (10.7, item 5). A later visit plays its REPEAT rows. |
| Replay | From TX-01’s page of the mission list (10.7, item 6). |
| Found | Nothing unanswered. |

## 24. What this document changed elsewhere

| Where | Change | When |
| --- | --- | --- |
| Inventory (version 2.2) | CH-07 is read in M-C2-04 and M-C2-05 as well (10.3, item 3). CH-36 is read in M-C1D-22 as well (section 22, field 24). TX-01 to TX-03: in Chapter 2 the combat, driving and idle pools serve their man alone in free roam, less the lines marked CHAPTER 1 ONLY (section 9). The checks tab’s rows on A-06 and on the register’s readers follow | Published with this tab, at this gate |
| Inventory (version 2.3) | TX-12 and TX-13 are counted for each encounter of a side story or faction chain, because each encounter is a mission with its own objective text and recap (section 3). Rachel’s D-71 is mapped in Inventory checks section A, to DOC-04 (section 3, rule 6), DOC-05’s voice rules, TX-09 and the script standard. The checks tab and the coverage matrix follow | Published with this revision, at this gate |
| Inventory (version 2.4) | PG-05, the postgame mission, is counted in TX-12 and TX-13 in its three versions, as section 3 says every mission is: 646 mission versions, 7,752 and 1,938 lines, 21,668 lines for the text classes and 66,543 in all. Inventory checks sections C, D (Gate 94) and L, and Program section 3, follow | Published with this revision, at this gate |
| Inventory (version 2.5) | CH-09 is read in TX-04 as well, which is marked (A-19), because 22.3 reads how the count went in the crew’s banter; Inventory checks sections H (A-19) and J follow. CH-43 is read in M-C2-21 as well (C3; 10.3, item 5), and set in M-C2-06 as well, to taken = no; CH-16 to CH-20 are set in M-C3-07 as well, to not reached (10.4, item 5). M-C3-22 has no TX-12 set or TX-13 recap, because its parts are all hosted by the breakout routes (10.1): 643 mission versions, 7,716 and 1,929 lines, 21,623 lines for the text classes and 66,498 in all; Inventory checks sections C and L, and Program section 3, follow. Rachel’s D-72 to D-74 are mapped in Inventory checks section A, and its section N gives each story vehicle outside her street roster its roster ID, or the entry asked of the roster doc (D-73, D-74; section 3, rule 3) | Published with this revision, at this gate |
| Inventory (version 2.6) | Each territory’s outcome item (X) is named among the readers of its choice, CH-16 to CH-20, because its parts read that value and set nothing (10.4, item 5). Inventory checks section L records the version, and section N gains row 24 (the boats the help outside comes in by) and the items it lacked, with each vehicle’s roster ID or the entries it is chosen from (section 3, rule 3). The coverage matrix’s setters’ notes for CH-16 to CH-20 name M-C3-07, and for CH-43 M-C2-06 (10.3, item 5; 10.4, item 5). Program section 2’s inventory row names D-74. These are Gate 4’s fourth review’s optional points, ledger rows L-062 to L-065 | Published with revision 4.1, after Gate 4 passed |
| Program tab and roadmap | D-71 is written into the tone standard, the critic procedure’s tone check and the roadmap’s script standard, beside D-70. At Gate 4’s third revision each roadmap entry that carries its own D-70 clause carries D-71 beside it (Gates 5 to 10, 18, 25, 30, 31, 33, 49, 50, 53, 92, 93, 94 and 97); Gates 5 to 10 require each voice sheet to say how its speaker swears, or that he does not and why; and Inventory checks section A’s D-71 row lists those gates | Published with this revision, at this gate |
| State and consequence register (DOC-06, Gate 11) | CH-36’s values, promoted and bought-out, proposed by section 22. The readers above. The named fields of the choices that hold more than one fact (section 3), CH-15’s among them, with its setup steps (section 4); CH-06’s commitment across Ryo’s four heists (section 6). The Then form that adds to a set (`ADD`, section 3), for CH-21 and for CH-15’s freed and left. CH-43’s named field `taken`, which M-C2-06’s first SYSTEM row sets to no when M-C2-21 was missed (10.3, item 5). Section 14, rules 1 and 7, checked against every choice in Inventory 2.5. Every choice has a payoff of rule 1’s kinds on every path that sets it, CH-09 and CH-34 by rule 1’s exception (W-05, W-03) and CH-43 in M-C2-21.C3; Gate 11 confirms each, and names CH-11’s and CH-42’s, whose readers’ kind (SA-05; TX-22 and FS-16) the inventory does not settle. These choices have no reader in the register that is of rule 1’s kinds and inside rule 7’s window: CH-06, CH-09, CH-10, CH-11, CH-13, CH-14, CH-15, CH-22, CH-23, CH-24, CH-26, CH-27 (on the T-LO path), CH-34, CH-35, CH-38, CH-39, CH-40, CH-41 and CH-42. For each, Gate 11 names the part that first acknowledges it, and the register lists it among that choice’s readers, for its gate to write. This document proposes: CH-06, the rest of the heist in which Benny is caught (no catch sets nothing to acknowledge: rule 1); CH-09, M-C2-05.C2; CH-10, M-C2-07’s last part, or M-C2-08; CH-11, M-C2-10’s last part, or SA-05.C1 if Gate 44 puts its deadline inside the window; CH-13 and CH-14, M-C2-17; CH-15, M-C3-01.S1; CH-22, CH-23 and CH-24, the last part of the mission that sets each, or TX-24.S2; CH-26, M-C3-02.S3 for a C-Note survivor and P-07’s last part for the others; CH-27 on the T-LO path, T-LO-X, which follows its chain in sequence; CH-34, M-C2-12.C1; CH-35, M-C1D-02; CH-38, M-C1N-13; CH-39, M-C1R-03; CH-40, M-C1R-12.S2; CH-41, T-RU-O.S1’s rows after the finish, and PG-05’s for Ryo; CH-42, the radar’s stage event that sets it (Gate 10, 20.3) | Gate 11 |
| World facts and knowledge (DOC-07, Gate 11) | Applies section 18 to the whole story, starting from its table of secrets. Replaces section 22’s sample numbers (WF-S01, WF-S02, KF-S01 to KF-S04) with ledger numbers through the change log | Gate 11 |
| Campaign dependency map (DOC-10, Gate 12) | Lists each character’s availability by state, from section 10 | Gate 12 |
| Gate 10 | Writes SYS-19 and SYS-21 into 20.3 and 20.4, keeping what those subsections fix, with the pool condition forms for the radar and the street crews (section 3); rules on 19.4 rows 76 and 77, the cookie-carton drones among the troop’s arms | Gate 10 |
| Gate 58 | Writes SYS-10 and SYS-11 into 20.1 and 20.2, keeping what those subsections fix | Gate 58 |
| Gate 7 | Writes Dulce’s voice sheet with his personality modelled on Pablo Escobar’s, as Rachel directed (D-72, her answer to review log entry 18; personality only), and with it how Dulce swears (D-71). D-72 governs where D-19’s “tuco side” or D-20’s Scarface would have him blow up; baseline R-02 holds for the rest. His name, look (A-18), history and story beats stay his own; no line names, quotes or depicts Escobar, or names or implies Dulce’s nationality (ruling 20). Section 22’s lines for Dulce are written to D-72, and the voice sheet governs them through the change log. Done at Gate 7 (7 December), each change in the change log: 22.1’s note on how Dulce swears (seldom and quietly, as DOS-06 has it, and without “patrón”, a word that implies a nationality, against ruling 20); 22.1 row 240 (“Tell her it is from me.”: he does not contract); and C-Note’s 22.3 row 150 (“homos”, the word he reaches for in place of the slur the author’s limit holds, review log entries 19 and 20), following DOS-07 | Gate 7 |
| Gate 31 | Writes the hustle runs (ACT-07) as systemic: each run opens with its client’s spoken unit, has no TX-12 or TX-13, and ends on leaving, death or arrest as section 5 says (sections 1, 4, 5, 10.1 and 10.5). The survivor’s own hustle carries rows for the postgame (`ERA = 2`), and each activity’s spoken units are tier 2 while the player is in it (sections 9 and 16) | Gate 31 |
| Gates 18, 25, 30, 58, 74 to 77, 83, 84, 90 and 94 | Write a part sheet (10.7, item 8) for each item with parts outside missions, and place its parts as 10.7’s table does: TX-01.C1 to C4, TX-02.C1 to C3 and TX-03.C1 to C3 (Gates 18, 25 and 30); TX-24’s parts (Gates 58 and 74 to 77, as the inventory assigns them); PG-01 inside M-C3-14 (Gate 83) and END-D, END-N and END-R inside it (Gate 84), with END-EP’s cards after it (Gate 83); TX-22.S1 to S3 (Gate 90, on Gate 10’s triggers in 20.3); PG-04.C1 and PG-07.C1 to C9 (Gate 94) | Those gates |
| Every gate that writes a pool | Writes each exchange, call, message, broadcast item, song or verse, and epilogue card as one unit of rows, in order, with its speakers (section 3, Units; section 9, Interrupted units; section 15, Calls), and fills each pool sheet’s checks (section 3). Gate 49 takes 22.2 as its starting draft of those rows of TX-05.L7, and Gate 50 takes 22.3 as its starting draft of TX-04.L1 | Those gates |
| Gates 18, 25 and 30 | Mark each line of TX-01.L1 to L3, TX-02.L1 to L3 and TX-03.L1 to L3 that names its man’s Chapter 1 life as CHAPTER 1 ONLY (section 9) | Those gates |
| Gate 15 | Takes section 22 as its starting draft of M-C1D-21 | Gate 15 |
| Gates 27 and 28 | Each of Ryo’s four heists (M-C1R-04 to M-C1R-07) names in its dossier the objective in which Benny can be caught pocketing, which commits CH-06 (section 6) | Those gates |
| Gates 36, 37, 39 and 44 | Write an arc sheet for each arc they open, under 10.6: placement, anchor and deadline, trigger and who each part is played as. Gate 44 writes SA-01.S1 as the scripted hunt on the Cliffs that section 13 allows, changing no stage, and SA-05.C1 as an exchange of texts with Lev, triggered by his message (10.6, item 2; section 15, item 4). Gate 37’s sheet names whose Chapter 2 phone SA-02.C1 rings and whom it reaches (section 15, item 5) | Those gates |
| Gates 55 and 56 | Divide each breakout route into setup steps and a last step, name each step (`SETUP M-C3-nn.n`), and write the rows by which other routes read them (section 4). Each route’s dossier names the points at which M-C3-22’s conversations are met on it, marked hosted (10.1, Hosted parts); Gate 56 writes M-C3-22’s dossier and conversations to those points, and a point it needs moved goes back to Gate 55’s dossiers through the change log | Those gates |
| Gate 73 | M-C3-04’s TX-12 set holds the open phase’s main objective line, which is true for the whole phase (section 7) | Gate 73 |
| Gates 36 and 57 | Stage the Chapter 2 phones and the survivor’s found phone (section 15) | Those gates |
| Gate 80 | Writes the vault deck as a conversation, with no weapon (section 4) | Gate 80 |
| Gates 37 and 38 | Host M-C2-21.C1 at the end of M-C2-04 (Gate 37) and of M-C2-05 (Gate 38), after the debrief, each under its `DONE` condition (10.1, Hosted parts). Gate 38 writes M-C2-21.C3’s rows that read `CH-43.lost`, its acknowledgment and payoff (10.3, item 5) | Those gates |
| Gates 59 to 68 | End each territory chain’s second mission with the row that sets the territory’s choice (CH-16 to CH-20) and hands straight to its outcome item (X), whose parts read that value and set nothing (10.4, item 5): the first gate of each territory (59, 61, 63, 65 and 67) in the coerce and takeover chains, the second (60, 62, 64, 66 and 68) in the conquer and partner chains and in X | Those gates |
| Gate 77 | Writes M-C3-07’s first rows, SYSTEM rows that set each territory with no finished chain to not-reached (10.4, item 5) | Gate 77 |
| Gate 39 | Writes as M-C2-06’s first row a SYSTEM row with the condition `MISSED M-C2-21`, which sets `CH-43.taken = no` (10.3, item 5) | Gate 39 |
| PG-08 (Gate 94) | Confirms section 16 item by item, PG-05’s closing for a Dulce or C-Note survivor who never ran Lev’s race among them, and the faction chains that open only in the postgame; decides the throne rooms that ruling 48 reopens, keeping D-09 | Gate 94 |
| Canon baseline | W-02 is fixed as 19.1, and OD-07 closes with 19.3 once this tab passes review (baseline section 8). The baseline keeps its Gate 1 text; the change log records both | On a passed Gate 4 |
| Program tab | Gate 4’s status and this tab’s place in the deliverables | With each attempt |
