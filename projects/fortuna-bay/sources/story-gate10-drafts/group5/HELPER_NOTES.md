# Helper notes, Gate 10, group 5 (DOS-73, DOS-74, DOS-75, DOS-76, DOS-79)

Files: `DOS-73_Peninsula_Club.md`, `DOS-74_2_Fast_2_Familia.md`, `DOS-75_Iron_Hogs_MC.md`, `DOS-76_Trailer_Park.md`, `DOS-79_Billionaire_Apex_Club.md`, `TX-14_menu_biographies_group5.md`, `SATIRE_ROWS_group5.md`, `CONTRIBUTIONS_AND_MECHANICS_group5.md`, `REL_EDGES_group5.md` and this file, all in `/tmp/rta/g10/h5/draft/`. Scripts in `tools/` (`namesearch.py`, `ctx.py`, `wordcount.py`, `ideas_hits.py`, `ngram_overlap.py`), each run as `python3 -I`. Line references are to the files in `/tmp/rta/g10/input/`.

**What this run checked and changed after the restart.** The five dossiers and four group files from the earlier run were read against the briefs, canon and each other. Changes made: Mercer's line 6 retagged to M-C3-07.C1; each faction given a report at M-C3-07.C1 (Gate 77's acceptance asks every recruited ally to do something visible across both parts of the night; d, item 26), timed at six, before its front; Mercer takes off his hat in FS-10.C2 (the Gate 8 record's DOS-49 proposal 9); Rafe's slur "rice-burner" replaced by "slopes", because the Gate 9 record makes "rice-burner" Moultrie's coined word (lines 100 and 852); Ormsby's line 3 corrected to the spine's rule that every guest arrives on the island's own aircraft (spine line 140); Dwight's "the chair recognizes", cardigan and "son" removed, because they are the Crown's council's (DOS-40, lines 35, 53, 78 and 82), and the Crown's council named as a near joke in DOS-75 and DOS-73; postgame (`ERA = 2`) rows proposed for FS-10, FS-11, FS-12, FS-13 and FS-15 under DOC-04 section 16 (BlackStone and the police walked off the job; the curfew and the tip line over), replacing DOS-76's "BlackStone's successor in law" and "a year old"; the not-recruited Peninsula card made unambiguous ("BlackStone's regional director"); a proposed PG-07.L1 line for Rafe; DOS-79's Where it appears given M-C1D-14.S1 and M-C1D-15.S2 (I-077); repeated phrases between speakers removed ("Mind the", "Write it down", "not starting", "Thirty-one years." as an opener, "sit down", Clem's "Once is plenty"); the bond between the treasurer and the prospect, who both count every penny, stated in DOS-75; "the flats" marked as the hill's shared word in DOS-79; DOS-75's swearing note and Era 2 sentence corrected. The satire rows were updated to match (SL-29's distrust cell; M-C3-07.C1 and the Chapter 1 party parts in "Where it speaks").

**Last pass: phrases another speaker already owns (L-202).** Every sample line's four-word sequences were searched in every canon file but the GDDs (`tools/ngram_overlap.py`), and the address words and voice markers by hand. Changed: Opal's "Write it down." (C-Note's to Mani, DOS-07, lines 33 and 72) to "without prejudice"; her "the gentleman" to "the defendant", her own voice rule; "The motion is that" (Mabry calling a vote, DOS-40, line 47) to "Motion as moved by the defendant:"; and "young man" (Miss Odessa Crane's, DOS-43, line 35) to "defendant" (each "defendant" of Opal's is now "respondent": the author's check, phase A, DOS-76 changes 5 to 7). Mercer's "Let the record show" (C-Note's, in the same court, DOS-07, line 137) to "The court enters the deceased's first name"; his "pay to the cent" (Thayer's, DOS-01, line 38; Simon Abel's, DOS-12, line 60) to "pay before they leave the room". Vera's "Every man on this corridor" (Bates's "Every man on this hill", DOS-05, line 88) to "The whole corridor". Dwight's "The gentleman in the doorway" (Mabry's "the gentleman with the gun", DOS-40, line 53) to "The citizen in the doorway", the biker's word for a man who does not ride; his "kid" to Ryo (C-Note's word for Ryo, DOS-07, line 103) dropped; his "All in favor. Opposed." (Opal's call) to "Ayes? Nays?"; his wound "over a parking space" (the Moms' and Las Tóxicas' war: inventory line 723; satire ledger line 66) to "over who rode at the front"; his Voice now says why he speaks as "the chair", like the Crown's chairman and the arbitrator, and how his use differs, and gives "put down" for line 7. Pennies' "to the cent" to "down to the penny" and "every penny" (Clem keeps I-191's "to the cent"). Clem's line 3 (Brandi Kline's "The Italians look at the camera. The Russians look at you like you did it.", DOS-45, line 56) rewritten. Ansel's "pulls left under braking" (Lev Volkov's, DOS-30, line 44) to a clutch that bites at the top. "Not one of them" taken out of Vera's, Dwight's and Rafe's lines (Mercer keeps it). Virgil's "you think I don't know" (Junior Whitlock's, DOS-40, line 139) to "Thirty-one years I've known where I'm parked." Seddon's line 6 (Novak's "a man to stand in my kitchen", DOS-48, line 50; the Kuro-Kai's paid vigil-sitter, DOS-56, line 43) rewritten, and "every one of them" and "never once" taken out of her lines 1 and 8. Ormsby's "I'm not asking you to ... I'm asking you to ..." (Vance's and Thayer's, DOS-04, line 99; DOS-01, line 74) to I-113's "vanish, ethically", and his "never once asked for" (Dulce's, DOS-06, line 127; Bates's, DOS-05, line 100) to "the subject of a garden has never come up". DOS-74's one-joke paragraph now names the Sovereign Crown's "family" (DOS-57; SL-61). SL-30 and SL-34 quote the new lines; SL-34's "I don't charter", which no dossier line said, is replaced by Ormsby's line 3.

## (a) Adopted ideas that touch the five factions, and how each dossier carries them; declined ideas kept out

Every row below was found with `tools/ideas_hits.py` over `ideas_and_critics_votes_ledger_rev540.md`, searching the faction names, leaders, item IDs (W-03, W-04, W-07, W-08, W-10, FS-10 to FS-13, FS-15, the five fronts and five landing parts), SEA-38, "steakhouse", "Robert's Rules", "arbitrator", "billionaire", "depositor" and "Cliffs". Ledger lines are the idea row, then the vote row.

| Idea (ledger lines) | What it gives (with its critics' fix) | How the dossiers carry it |
| --- | --- | --- |
| I-011 (17, 225) | M-C2-11: the Peninsula's ruling that the plaintiff is alive | DOS-73, Who they are and Agenda (M-C2-11.C1); Relationships, C-Note's row |
| I-012 (18, 226) | The cut verse becomes "evidence for the Peninsula" (M-C2-08; TX-17, TX-19) | DOS-73 neither uses nor contradicts it; what the court hears in evidence is Gate 43's (M-C2-11.C1) |
| I-028 (34, 242); critic B's fix: drop the photocopied-ID gag, keep "adult, as contracted" | Stein Island's paperwork: vanities itemised, waivers handed to the invaders | DOS-79, M-C3-11.S14: the members' staff sign waivers, every vice itemised, every guest an adult; no ID gag. DOS-73 keeps the arbitrator's invitation (spine line 140) and leaves his invoice to Gate 82 (the Gate 8 record's DOS-49 proposal 5) |
| I-042 (48, 261) | The garrison cannot return fire without an approved incident report; the park serves the missile battery with a restraining order; approvals clear on a timer; one contractor fires anyway | DOS-76, contribution and M-C3-11.S12; DOS-73, M-C3-11.S7 (the officers taken before any can sign); DOS-75, M-C3-11.S11 (the club's motion against the approval clock, and the contractor who fires anyway in the survivor's fire) |
| I-043 (49, 262); critic A: "forty-one years"; critics B and C: stage it in M-C3-11.S12 | The committee's first yes, Ida's "That boat was my Harold's ... Aye.", the BlackStone escort rammed with SEA-38 | DOS-76: rule 1 and Opal's line 2 (forty-one years), Opal's line 8, Ida's vote verbatim, the mechanic of M-C3-11.S12; TX-14 holds back "never yes" because this breaks it |
| I-050 (56, 269) | The waiting list: a million dollars a year to be chosen to carry; the receipts become Clean Bay's evidence | DOS-79: Agenda, Rites, the satire target, Seddon's wound (line 5), Dulce's affidavit (/D) |
| I-061 (67, 280) | Every seal opens at midnight on Maturity Day; the Cliffs' paper snows on the city; members chase it in bathrobes | DOS-79: Era 2 under every route and every value of CH-21; Where it appears 15 |
| I-077 (83, 301) | M-C1D-15.S2: the Cliffs drink to their bank while the father speaks to a door | DOS-79, Where it appears 3 (added this run) |
| I-080 (86, 304) | The import as C-Note's memorial tour; "the Cliffs and the block, drawn as grief" | DOS-79 neither uses nor contradicts it (M-C2-04's gate) |
| I-093 (99, 317) | The import followed down the ladder from a billionaire's jet | DOS-79, Where it appears 6 (M-C2-04.S1, the clients still fly the product in) |
| I-103 (109, 342) | SF-12: the client dying in a hospice suite on the Cliffs, "the richest man nobody visits" | DOS-79, Who they are and Where it appears 7: a client of Dulce's, not said to be a member |
| I-104 (110, 343) | SF-19.S1: Novak signs the park's ram-boat "Houseboat", "Seaworthy" | DOS-76, Where it appears 8 and Relationships (Novak); the boat is SEA-38 (b) |
| I-113 (119, 352); critic B: the postcard comes later, through the ethics officer | FS-15: the witness made to vanish ethically, the laminated checklist, "Is this a trick?" "No. It's ethics." | DOS-79: FS-15's three parts, Ormsby as the member, the postcard through the ethics officer |
| I-117 (123, 356) | SF-02: a white-glove client kidnapped for a weekend, a delivery route on the Cliffs | DOS-79, Where it appears 5: a client, not said to be a member |
| I-127 (133, 366) | FS-13: three inches over the chair's line, "Contents. That's me.", "I'm not moving. It is.", "It looked better where it was.", the double no, the walking-pace chase | DOS-76: FS-13's mechanic, Opal's wound, contradiction and line 6, Virgil's lines and his own four, rule 1's double no |
| I-152 (158, 396); critic C: "nineteen years of peace (spine), not forty killing" | FS-10: the first death nobody arranged, the cleaners who will not touch him, killers in robes, the first name on Dulce's route, BlackStone's regional director in the bed | DOS-73: FS-10's mechanic, Mercer's lines 4 and 5, Marchbank's lines 1 and 3, the hat; nowhere does the dossier say the old man killed for forty years |
| I-153 (159, 397) | FS-17's lowrider family, which is not the Familia | DOS-74 is not in FS-17 and cites W-04 only; no Familia line touches the lowrider family |
| I-167 (173, 416) | FS-07: "a Peninsula fence" among the three crews that want to authenticate the box | DOS-73, Where it appears 10: read as Vera (DOS-15's proposal; the Gate 8 record, line 404) |
| I-171 (177, 420) | M-C3-12.C1: Vance reads "The Peninsula." from her file | DOS-73, Where it appears 14 |
| I-181 (187, 430) | Answers the spine's "a billionaire's jet is never searched" | DOS-79, Dress and places: the private strip, where the clients' jets are never searched |
| I-185 (191, 434) | Gus answers the Peninsula's record by booking a second mass; his men on the Cliffs (SA-01.S1) start hunting a man | DOS-73, the note under Relationships (the Eclipse learns from the record; DOC-04 section 13, line 465); DOS-79 says nothing of the hunt on the Cliffs |
| I-186 (192, 435) | W-07's four miles: the founder's last ride, the booth, the brass plate, the rib-eye, the recount, twenty-six men in their sixties and seventies, the hands raised to the steakhouse window on Curfew Night | DOS-75 throughout; the founder is named here (Arne Kessling) |
| I-187 (193, 436) | M-C2-11.S1, A member for life: the key at the desk, the room turned down | DOS-73: rule 2, Marchbank, Where it appears 3 |
| I-191 (197, 440); critic B's fix: "Ryo also took the M-C2-08 convoy, so his answer is not Once."; critic C: "Ryo's Once pays off M-C1R-06" | FS-12's prospect, his pension to the cent, the one blow, "Vested." | DOS-75: Clem, FS-12's mechanic and lines; Ryo's "Once." is kept as DOS-08 gives it (d, item 1) |
| I-068 (74, 292), I-175 (181, 424), I-183 (189, 432) | The Cliffs as ground only (the hunt never runs there; a hotel selling a criminal's past as décor; a tailor's shop on the edge of the hill) | DOS-79 states nothing about them and contradicts none |

**Declined, and kept out.**

- I-039 (45, 258; declined): the seating chart of contempt in which the LARPers despise the billionaires. Neither DOS-76 nor DOS-79 gives the LARPers any view of the Cliffs.
- I-073 (79, 297; declined): the Boomers' emergency meeting under Robert's Rules. Kept out; DOS-75's "one joke" paragraph names it as declined only to show that canon keeps Robert's Rules for the Hogs.
- I-149 (155, 393; declined, because the uncle's notebook made the Familia "the one fair bank in the city", a favoured portrait D-55 rules out): DOS-74 has no notebook, no fair-rates reveal, no torn-out traitor's page, and neither "Your receipt." nor "Now you're a customer." The receipt itself is FS-11's canon premise ("the cousin who asked for a receipt", inventory line 972); the receipt Rafe writes at FS-11's end (a proposal) prices the nephew ("one nephew. Family rate."), so the family-as-invoice joke keeps its teeth. The Gate 7 record, line 308, says no file has I-149.
- I-169 (175, 418; declined): the city queueing at the seals like depositors. DOS-79's Era 2 has the members chasing their paper (I-061), and no queue.

## (b) Facts the dossiers add, with the gate that owns each; record proposals taken up

Every fact below is a proposal: no canon file gives it, and a later gate's writer would have to read the dossier to know it. Gates: M-C2-11 43; M-C3-05 73; W-03 and W-04 69; W-07 70; W-08 and W-10 71; FS-15 74 (Inventory checks, line 507); M-C3-07 77; M-C3-08 78; M-C3-11 81; M-C3-12 82; END-EP 83; SF-19 88; FS-07 89; FS-10, FS-11 and FS-12 90; FS-13 91; TX-09 93; PG-02 to PG-08 94. Every sample line is also offered to the gate that scripts its tagged part.

**Group-wide.**

- Each faction's report at M-C3-07.C1, The fronts report, where recruited, at six (Gate 77): the court's call (Mercer's line 6); Rafe on the radio mid-toast; the chair from the clubhouse car park, the formation mounting; the park through the bullhorn, gate chained and pickups hitched; counsel naming the judge and the commanders the stay will name.
- END-EP.L2's ten cards, one per value of CH-21 for each faction (Gate 83), worded in each dossier's Outcome.
- PG-07.L1 lines for Rafe, Dwight, Opal and Seddon, where recruited (Gate 94); Mercer's is DOS-49's sample line 10.
- Each FS chain's MISSED reading when its W- item was never done, and its postgame rows under DOC-04 section 16 (Gates 74, 90, 91).

**DOS-73, the Peninsula Club.**

1. Who leads: Mercer, by sitting; the concierge runs the house; the club has no owner, and each member holds his room for life (Gates 43, 69, 90, 94).
2. Sixty-one resident members, the youngest fifty-four; the cleaners; the clerk (Gates 69, 78, 81, 90).
3. The concierge: Cyril Marchbank, sixty-eight, thirty-four years at the desk; his voice (the passive, "we", no question, no "no", no first name, prices in coins), no swearing, prejudice as room allocation (the Russians on the ground floor by the stairs; the Hood's men to the service lift); his four lines (Gates 43, 69, 78, 90).
4. Rules 4 to 7: "the Club doesn't see its members"; every death on the docket heard first, the sentence money or death, a man let live leaves by the stairs; gold for work and chocolate-foil for service; rooms for life whether the court sits or not (Gates 43, 69, 89, 90).
5. Rites: the court at nine, called by a teaspoon (DOS-49); the bench taken by the senior killer on his floor who has never had a ruling refused; the turn-down coin laid at nine at night and taken at seven. Money: houses' fees and posted holdings; Chapter 3 on members' savings. Dress: grey suits on the bench, black at the desk, no weapon in sight (Gates 43, 69, 90).
6. W-03's play: the hearing reads CH-34 into the charge; the stairs as the sentence (forty floors, one try per member, in a corridor or stairwell and never in a room, a checkpoint every tenth floor, skip-ahead after three fails at one landing, Mercer and the concierge protected, more doors open on floors where CH-34 records members dead); the terms, one night's work, behind TX-12's warning (Gate 69).
7. Mercer's six new lines and Vera's four new lines, hers on Dulce's route only, because she never meets C-Note or Ryo (DOS-15) (Gates 69, 77, 78, 90).
8. FS-10's play: the carry before noon, the survivor unable to run or draw, a time fail rewinding to the corridor's start; Mercer takes off his hat; on /D the first name, Emory, entered in the record; "four hundred deaths"; the thirty-ninth floor the oldest member's since before the peace (Gate 90).
9. FS-10 on W-03 MISSED: opens in the postgame, the concierge says the robbery stands unsettled; postgame rows: the regional director checks in on his own card (Gate 90).
10. M-C3-08.S4's play: the desk reads the appointments like room numbers; each member walks out to one named BlackStone field officer; the survivor is the diversion and may not take the named man himself; a checkpoint per appointment (Gate 78; the field officers are DOS-61's, section g).
11. M-C3-11.S7: the officers taken in their quarters, the second building on the left past the villas, before any signs an incident report; Mercer at its gate; the commander awake at her door, taken by three of the oldest members (group 1's request, DOS-63) (Gate 81).
12. END-EP.L2: "The court sits every morning at nine." / "The Peninsula Club sat out the war. Its only client did its own killing." (Gate 83).
13. What would turn it: a client, and none will hire it (Gate 69).

**DOS-74, 2 Fast 2 Familia.**

1. In-world they say "the family" and nobody inside says the crew's name (Gates 69, 90, 93).
2. Ground: a three-bay garage under the Beltway overpass at the edge of L-08, the Sunday table in the third bay, the framed dead heats in the second (Gates 69, 90).
3. Ninety-odd cousins, some forty cars, a dozen race drivers (Gates 69, 78, 81).
4. Rafe Vantreese, "Uncle Rafe": fifty-eight, forty years a highway racer, thirty at the head of the table; founded with his brother; the brother lost by a length eleven years ago and never came back; the law made the next Sunday; the empty chair billed weekly and the envelope returned; his look, voice, swearing (never in a toast), prejudice ("slopes" for the bluff's crews since they beat him in 1989; the cousins' Japanese-built cars; white men with second houses that fly) and eight lines (Gates 69, 78, 81, 90).
5. The co-boss is Rafe's sister (unnamed), who takes the seat fees at the door in cash, into a money belt over her tank top, and drives JDM-23 (Gates 69, 90).
6. Ansel Vantreese: nephew, thirty-one, the accounts desk of a tyre wholesaler; a napkin receipt every Sunday for eleven years, in a shoebox in his JDM-04's spare-wheel well; swears only at machines; four lines (Gates 78, 90).
7. Rules and money: forty dollars a Sunday; the toast record of fifty-two minutes; nobody swears in a toast; level finishes by a manner everyone knows; strangers may be beaten and the purse goes to the table; repairs at cost for family and three times cost for others; no receipts; the traitor's seat, then the stranger's rate billed for every Sunday he ever sat; the surname taken after a year's fees (Gates 69, 90).
8. W-04's play: sitting down is an ACTION (pay or talk standing); the toast as in-play lines; twelve family cars; each engine the tip line logs closes a street within a minute; no car left and no cousin passed (Gate 69).
9. FS-11's play: a race against out-of-town strangers with the cousins level behind; each relative answers for a fee (double for Dulce); the shoebox; the accused may not drive at his own trial, so the survivor drives Ansel's JDM-04 against Rafe's DOM-01 and must finish within half a length; FS-11's end, the receipt on the back of the toast card (Gate 90).
10. FS-11 on W-04 MISSED (the stranger's rate); postgame rows on open roads with no tip line (Gate 90).
11. M-C3-08.S5's play: the GDD's harpoon rigs welded into the hatches; BlackStone's roadblock trucks dragged off Old Downtown's surface roads and the highways; Ansel on the rig; a time fail (Gate 78).
12. M-C3-11.S8's play: cars parked across the runway, nose wheels harpooned, the tugs and bowsers raced (Gate 81).
13. The leads: Dulce billed the rich-cousin rate, paying for every seat, toasted forty minutes before the run like any survivor and fifty-two at the family table after FS-11's race; C-Note toasted with his own lyrics, wrongly; Ryo made to promise to lift (Gates 69, 90).
14. END-EP.L2: "The roads opened again after six. The family went back to Sunday dinner, and billed the night to everyone who rode it." / "The family stayed in the garage on the night of the curfew, and toasted the roads until morning." (Gate 83). PG-07.L1, Rafe's line (Gate 94).
15. What would turn them: the roads reopened at night, which the Mayor will not do (Gate 69).

**DOS-75, the Iron Hogs MC.**

1. Members say "the club", never "gang" (Gate 70).
2. The clubhouse, a cinder-block hall with a meeting room, a coffee urn and a car park, beside the Beltway at the edge of L-05; the steakhouse four miles along at the first Old Downtown exit (L-01) (Gates 70, 78, 93).
3. Dwight Boyce, "Robert": seventy-one; chair since the spring after the founder's last ride; the club's enforcer before; runs meetings from the founder's taped copy of Robert's Rules; his wound (a man killed in the car park over who rode at the front, in the club's first year; the bylaws written in a week), said once at W-07.C2; look, voice ("the chair rules", "the chair will entertain a motion", "the ayes have it"; never "I" in the chair; "citizen" for a man who does not ride; "put down" outside a motion), swearing (never with a motion on the floor), prejudice ("Jap bikes", e-bikers "on a toaster"), the leads ("the suit", "the music", "Four Wheels"), eight lines (Gates 70, 78, 81, 90).
4. The founder's name, Arne Kessling (Gates 70, 78).
5. Floyd Henning, "Pennies", the treasurer: figures to the penny, the recount as duty, "you lying son of a whore" at exit six for twenty-three years, his bond with the prospect; four lines (Gates 70, 90).
6. Clement Lindqvist, "Clem", the prospect (I-191's unnamed driver): twenty-two years in a cab with a camera, never swears, "the company", "restructured"; four lines (Gate 90).
7. Rules 3 to 6: no swearing with a motion on the floor (from a vote voided in the club's second year); patching after one approved job done with outside help and never a patched member; vested on patching; the dental plan by motion, Earl's claims a standing item (Gates 70, 90).
8. Rites (the Thursday meeting, the plate polished the week before, the patching); offices elected yearly and the same men elected; censure read into the minutes for a year (Gate 70).
9. Money: dues; a protection book on four Beltway truck stops for thirty years, collected against receipts, which pays the pension; the steakhouse never charged (Gates 70, 90, 93).
10. Dress: cuts over golf shirts and pressed flannel; the GDD's ape-hangers for the ride, touring baggers otherwise; the chains hung in the clubhouse (Gate 70).
11. What would turn it: a permit for the ride (Gate 70).
12. W-07's play: the survivor ruled out of order until new business; the timed drive ahead of a formation that will not slow down; the checkpoint at mile two with a barrier truck, gunners and a spotlight; the terms moved, seconded, carried and recounted in the booth (Gate 70).
13. FS-12's play: the committee's questions, an answer that breaks the plan ruled out of order; alongside at a hundred to the third overpass; the bags in the briefing's order, the third left with its dye pack; one blow; a chase car; skip-ahead never on the blow; the patching (Gate 90; the truck is Gate 90's to choose, Inventory checks line 907).
14. FS-12 on W-07 MISSED (the anniversary ridden late); postgame rows with no chase car (Gate 90).
15. M-C3-08.S8's play: the flank at twenty-five; a motion on the radio at each ramp; fire on "Carried" (Gate 78).
16. M-C3-11.S11's play: the runway as the open ground from the landing craft to the garrison's gate, three posts and the tower; the motion against the approval clock (Gate 81).
17. END-EP.L2: "The Iron Hogs rode the Beltway on the night of the curfew at twenty-five miles an hour. The minutes were approved the following Thursday." / "The Iron Hogs did not ride on their anniversary for the first time in thirty-one years. The minutes record why." (Gate 83). PG-07.L1, Dwight's line (Gate 94).
18. Era 2: the ride goes on; a missed anniversary ridden late in Era 2's first week and minuted "late"; the five-mile motion, the first of Dwight's ever to fail, failing every year (Gate 94).
19. Every member is white (a proposal, at group 1's request: Sorley's line 2, DOS-63) (Gates 70, 81).

**DOS-76, the Trailer Park.**

1. Residents say "the park"; they call each other by lot number (Gates 71, 91).
2. The laundry trailer, where the committee meets, and the creek landing, where the boats are moored (Gates 71, 81).
3. Sixty-odd trailers, about a hundred and forty residents, a committee of seven (Gates 71, 78).
4. Opal Tenney, "Two": seventy-three; chair for twenty-eight years; writes every filing; her survey thirty-one years ago and her never asking anyone for anything since; her look, voice, swearing ("shit-for-brains", "fuckwit", "you bastards"; never at Virgil), prejudice and eight lines (Gates 71, 78, 81, 91).
5. Virgil Bascom, "One" (I-127's old man): voice ("course", "my program"), "damn" and "hell", four lines (Gate 91).
6. Ida Kittredge, "Fourteen", the oldest resident (I-043's widow; Harold is I-043's, the surname is this dossier's): never swears; four lines (Gates 71, 78, 81).
7. Rules 2 to 5: filings copied off the internet and signed with lawyers' names; every trailer keeps its wheels by bylaw; lot numbers for names; nobody sells to an outsider, and every will is contested. Rites: the meeting in the laundry trailer, the filing of the week nailed to the gate post, the lot lines measured, the lawn chairs. Money: benefit checks, pensions, odd jobs and settlements paid to make the park stop suing. The chair stays because every motion to replace her fails; a resident who breaks ranks is sued (Gate 71).
8. The frozen house that pledged the land is never named on screen; the park has never known its landlord's name (Gates 71, 91).
9. W-08's play: the motion puzzle (move what you do not want and let it fail); the defence against towing, repo wreckers (IND-15, for Gate 71's section N row), the mud pits, the chair's filings tying up the foreclosure officer; the motion that the park not help fails (Gate 71).
10. FS-13's play: the hitch to a row-crop tractor (IND-07, for Gate 91's choice); the walking pace, the chair's lot, the fails (Gate 91).
11. FS-13 on W-08 MISSED; postgame rows with a freelance repo crew working BlackStone's unserved notices (Gate 91).
12. The ram-boat Novak certifies at SF-19.S1 is SEA-38, Harold's boat, built from half the Kittredges' first trailer and four fuel tanks (Gates 81, 88).
13. M-C3-08.S9's play: the residents' pickups (DOM-05, by kind) drag the trailers into a ring around Virgil's; the ring held, a filing on every trailer (Gate 78).
14. M-C3-11.S12's play: the boat held on course through the vote; the ram; the chair escorted to staple the order, handwritten, to the battery's gate (Gate 81).
15. The leads: Dulce served for trespass; C-Note's lawyers' names asked for; Ryo's plates taken; the park's limit is five (Gate 71).
16. END-EP.L2: "The Trailer Park held its land on the night of the curfew. Its committee has voted yes once, at sea. It has not done it again." / "The Trailer Park was served in the first week of Clean Bay. Nobody moved. It is suing everyone involved." (Gate 83). PG-07.L1, Opal's line (Gate 94).
17. Era 2: the adverse-possession filing against the county, pending when the postgame opens (Gate 94). The wetland the park sued the county to declare (Opal's line 4; Gate 71).
18. L-02.C1: no resident speaks to the survivor as he crosses the park; only the park's street pool (TX-09.L27) is heard along its road (decided at phase A for group 6's DOS-81) (Gate 58).

**DOS-79, the Billionaire Apex Club.**

1. Members say "the club"; counsel says "my clients" (Gates 71, 74).
2. The club has no house and never meets; its address is counsel's office in New Downtown (L-02) (Gates 71, 78).
3. Honora Seddon: counsel since the founding month, who drafted the account in the Club's name and is the club's only officer; fifty-eight; her wound (she told them to keep the receipts), said once at W-10.C2; contradiction, look, voice, swearing, prejudice, the leads, eight lines (Gates 71, 74, 77, 78, 94).
4. Peyton Ormsby: member since the founding; FS-15's member (I-113's); two itemised visits to the island; four lines (Gates 74, 81).
5. Rules 2 to 5: no meetings, a conference line on mute; the invitation drafted by counsel once a year; fees, never settlements; nothing in writing but the invoice; a member who talks is written to that he was never a member. Rites: the annual invitation to Mr. Bates, who writes back asking what the club is for (Seddon's line 3); foundations and galas. Money: counsel bills the club by the hour and each member by the minute (Gates 71, 73, 74).
6. What would turn it: a carve-out from the emergency order, which the Mayor cannot give (Gates 71, 73).
7. W-10's play: counsel's intake interview with forty members on mute; the order served by hand on the officer named in its caption before he signs the inventory, inside a cordon, with appraisers tagging the rooms and the officer moved to the boathouse; the retainer at an insulting rate (Gate 71). On /D, Dulce's affidavit that the clients were never paid to carry (Gate 71).
8. FS-15's play: C1 in a conference room at the bank the Cliffs bank with; C1 reads W-10's state (counsel sends the member, or the ethics officer finds him); C2 the checklist's items signed off one by one; S1 an electric car on one charge, Clean Bay's process servers, nobody hurt; postgame: the deposition in the club's suit for damages against the city, the process servers the city's (Gates 74, 94).
9. M-C3-08.S11: the judge stays the order for everyone until a hearing, though the club asked for the Cliffs only; each commander served pulls his unit back to wait for his own legal department; Seddon in the passenger seat; command posts behind the fronts (Gate 78).
10. M-C3-11.S14: the survivor's people checked in as a member's staff, with waivers and wristbands, along the guests' itinerary to the archive's side door; a compliance alarm for a drawn weapon or a step off the itinerary (Gate 81).
11. END-EP.L2: "The Billionaire Apex Club won a stay at midnight, for everyone. Its counsel is appealing that part." / "The Billionaire Apex Club fought Clean Bay in court. It lost every hearing, and is still filing." (Gate 83). PG-07.L1, Seddon's line; Era 2, she files a claim for every page (Gate 94).
12. Vehicles: SEA-03's turbine catamarans in the Cliffs' boathouses (the roster's location for SEA-03), and EUR-05, EUR-03, EUR-23 and JDM-15, the roster's Apex Club labels, by kind (Gates 71, 78).
13. The clients of SF-02 and SF-12 are not made members; the billionaires as a class stay nobody's allies, and the club allies through counsel (Gates 71, 73).

**Gate 6 to 9 record proposals that name Gate 10 or these dossiers, and how each was taken up.**

| Record, line | Proposal | Taken up |
| --- | --- | --- |
| Gate 6, line 228 | What the Cliffs buried is on the one account the Apex Club's members opened at the founding in the Club's name (Gate 10, DOS-79; Gate 71) | Accepted: DOS-79, Who they are, rule 1, Seddon (she drafted it) |
| Gate 6, line 229 | The recital's order: the Apex Club's account recited as "the Cliffs' surrender" | Accepted: DOS-79, Where it appears 13 (M-C3-10.S3) |
| Gate 6, line 301 | The Apex Club has asked Bates to join every year for twenty years (Gates 10, 71, 81) | Accepted: DOS-79, rule 3, Rites, Seddon's line 3; TX-14 line 3 |
| Gate 6, line 106 | I-113's member is the Apex Club's | Accepted: Ormsby |
| Gate 6, line 398 | Bates never on Stein Island and no Apex member | Accepted: DOS-79, Who they are |
| Gate 6, line 427 | AIR-07's "Bates Fleet": no jet used for the trade is Bates's | Accepted: DOS-79 gives AIR-07 to the clients only |
| Gate 7, line 251 | I-043 assigned to "The sea battle's, Gate 79" | Not taken: superseded by I-043's critics' fix and the Gate 8 record's (d) 3; the ramming is in M-C3-11.S12 (d, item 2) |
| Gate 7, line 287 | I-186 is W-07's | Accepted: DOS-75 |
| Gate 7, line 308 | I-149: no file has it | Kept so (a) |
| Gate 8, line 573 | Whether the Club's rules include "the Club doesn't see its members", and whether resident members keep their rooms after W-03 | Accepted: DOS-73, rules 4 and 7 |
| Gate 8, line 2126 (DOS-49, 1) | "Mercer, H." on the manifest (Gates 43, 82) | Cited: DOS-73, Where it appears 14 |
| Gate 8, line 2127 (DOS-49, 2) | He killed for every house before the peace and took the bench first (Gate 43; Gate 10, DOS-73) | Accepted: DOS-73, The leader; the rite of the bench |
| Gate 8, line 2128 (DOS-49, 3) | No death on his docket without a hearing (Gates 43, 69, 90) | Accepted: DOS-73, rule 5 |
| Gate 8, line 2131 (DOS-49, 6) | The W-03 hearing and its terms, one night's work (Gate 69) | Accepted: W-03's mechanic |
| Gate 8, line 2132 (DOS-49, 7) | "This court is adjourned. Go to work." at M-C3-08.S4 (Gate 78) | Accepted |
| Gate 8, line 2133 (DOS-49, 8) | At M-C3-11.S7 he points the way and does not go in (Gate 81) | Accepted |
| Gate 8, line 2134 (DOS-49, 9) | FS-10: he takes off his hat; on /D he enters the first name (Gate 90) | Accepted: FS-10.C2's row; Mercer's line 5 |
| Gate 8, line 2135 (DOS-49, 10) | He speaks for the club at PG-07.L1 if DOS-73 names no other leader (Gate 94; Gate 10, DOS-73) | Accepted: Mercer leads and speaks |
| Gate 8, line 2136 (DOS-49, 11) | The teaspoon on a saucer (Gate 43) | Used in DOS-73's rites |
| Gate 8, lines 2272 and 2282 | The Peninsula's killers: "Go to work."; who leads the club and speaks at PG-07.L1 | Accepted, as above |
| Gate 8, lines 2327 and 2554 | The park's ram-boat is not in the M-C3-09 fleet; the park's boats sail only in M-C3-11.S12 | Accepted: DOS-76 |
| Gate 8, lines 396 to 404 (DOS-15) | Vera keeps her room after the holdings fall; she buys the hill's walls the morning BlackStone comes (Gate 73); she is FS-07's Peninsula fence (Gate 89) | Accepted: DOS-73 rule 7 and Where it appears 10; DOS-79, Relationships and Where it appears 8 |
| Gate 8, line 2466 (DOS-48) | Novak's "trailer people" | Cited: DOS-76, Relationships |
| Gate 9, lines 903 and 985 | DOS-74 keeps its eleven years as the family-rate joke, distinct from the Kings' eleven titles | Accepted: DOS-74, rule 3 (a manner everyone at the table knows, after DOS-59) |
| Gate 9, line 975 | SL-29's eleven years named as a nearest joke | Agreed |
| Gate 9, lines 100 and 852 | Each coined word for a lead is one speaker's; "rice-burner" is Moultrie's | Accepted: Rafe's word changed to "slopes" |

## (c) The author's limit, hesitated lines, and the Rachel review log

**Places under entry 20.** None. No new line in the five dossiers calls for either word. The one place that touches the group is canon's: DOS-49's sample line 6, where "pansies" stands for the anti-gay slur that begins with f (the Gate 8 record, lines 133 and 2193; review log entry 50). DOS-73 cites the line ("sent us the minutes", Relationships, the G-Mafia's row) and does not repeat it; the satire row SL-17 names the word.

**Lines written as they should be and hesitated over.**

- DOS-73: Mercer 1 ("Japs settle", the card's dock word, to Ryo); Marchbank 3 ("A Russian will not get into a box he cannot shoot his way out of") and his Prejudice note (the Hood's men shown to the service lift "because it is quicker"); Vera 3 (the Irishman, the two Belgians, the Corsican, as a catalogue).
- DOS-74: Rafe 6 ("The slopes up on the bluff"), Rafe 8 ("every one a white man's second house with the furniture on fire"), Rafe 2 ("those tip-line motherfuckers"); Ansel 2 ("The Russians at the docks pay cash with the bank band still on it").
- DOS-75: Dwight 6 ("the Jap-bike kids"), Dwight 5 ("Those BlackStone cocksuckers"), Dwight 2 (Earl beaten by "a grown man on a toaster with a helmet shaped like a lightbulb"); Pennies 1 ("the Korean is seven dollars short again ... you lying son of a whore"); Clem 3 ("In the Italian blocks the old men cross themselves when the truck goes by. In the Russian blocks they count the guards.").
- DOS-76: Opal 3 ("they sent a German with a list. Last time a German turned up with a list, it did not go well for the people on it."), Opal 7 (a Jehovah's Witness), Opal 4 ("fuckwit"); Virgil 1 ("a Swede with a tape measure who couldn't read it"); Ida 2 ("never trust a boat a Frenchman built").
- DOS-79: Seddon 6 ("The Russians hire the most expensive man in the building and never let him open his mouth. The Italians hire a godson who passed the bar on the third try and let him talk until the judge gives up."), Seddon 8 ("a woman with an election to lose ... in a fucking dictionary"); Ormsby 2 ("Our Nepali couple ... Some people are simply better at gratitude."), Ormsby 4 ("People from the flats swear because nobody taught them a better word").
- Pattern, stated as a fact: three speakers run down the Japanese (Mercer, Rafe, Dwight) and four the Russians (Marchbank, Ansel, Clem, Seddon). "Jap" is one of the city's common slurs, which the Gate 9 record (line 852) lets speakers share.

**Rachel review log entries that touch the five factions.**

- Entry 20 (the author's limit): followed; no place.
- Entry 27 (DOS-05, Bates's Orientation bullet): DOS-79 repeats nothing of it; Bates appears only as the neighbour who is invited (DOS-05, line 23).
- Entry 50 (DOS-49, line 6, "pansies"): stands as ruled; not repeated.
- Entry 55 (Dre's "a Cliffs crowd that claps on one and three"): the Cliffs run down by another speaker; DOS-79 agrees (SL-68).
- Entry 57 (Gate 8 group D, including DOS-33): Kanzaki's "2 Fast 2 Familia are a wedding with engines" is quoted in DOS-74.
- Entry 58 (Gate 8 group E, including DOS-49): Mercer's card stands; DOS-73 adds six lines in its voice.
- Entry 59 (Gate 8 group F, including DOS-48 and DOS-52): Novak's "trailer people" and Rook's indifference cited in DOS-76 and DOS-79.
- Entry 60 (names kept: the Peninsula Club and 2 Fast 2 Familia; the sandbox's "Cornerstone Club" and "Familia Floor It, a never-ending family wedding that hijacks trucks by procession" offered): both canon names used; neither proposal used. The choice stays Rachel's.
- Entry 62 (Lev's "boys from the Cliffs who've been driven to school all their lives") and entry 64 (Talbert's "White boys from the Cliffs ..."; Moultrie's "Rice-burner"): the Cliffs as others' target, unchanged; Rafe's word changed so that "rice-burner" stays Moultrie's.
- Stays for Rachel: every hesitated line above, and the two names of entry 60.

## (d) Contradictions and gaps in canon, and how they were handled

1. **Ryo's "Once."** DOS-08, line 188 (Gate 7 card) gives FS-12's "You've done this before." "Once."; I-191's critic B (ledger line 440) fixes it to "not Once", because Ryo also took the M-C2-08 convoy; critic C (same line) keeps "Once" as M-C1R-06's payoff. Handled: the card wins (the brief: a carded person keeps every fact); DOS-75 /R keeps "Once."
2. **I-043's part.** The Gate 7 record, line 251, assigns I-043 to "The sea battle's, Gate 79" (M-C3-09); the ledger, line 262 (critics B and C), and the Gate 8 record, lines 2327 and 2554, put the ramming in M-C3-11.S12. Handled: M-C3-11.S12; the boat never sails in M-C3-09.
3. **The ram-boat's roster ID.** The Gate 8 record, line 2554, says DOS-48 gives the ram-boat no roster ID; I-043 (ledger line 49) rams with SEA-38, and Inventory checks line 896 makes SEA-38 the park's sea boat. Handled: DOS-76 makes the ram-boat SEA-38 (proposal).
4. **"Eleven" three times.** SL-29 (satire ledger line 63, eleven years), SL-08 and I-119 (ledger line 125, eleven titles; the Gate 9 record, line 903), and I-186's eleven days (ledger line 192). Handled: the Familia keep eleven years (Gate 9 record line 985); the Hogs' eleven days is said once, by Pennies (line 2).
5. **"Thirty-one years" twice.** I-186 (ledger line 192, the founder's last ride) and I-127 (ledger line 133) with FS-13's premise (inventory line 974). Handled: both kept, each inside its own faction; no two speakers open a line on the same words (Dwight's line 3 reworded).
6. **"Oldest" three times.** I-152 (the club's oldest member), I-043 (the park's oldest resident), FS-13 (the park's oldest trailer). Handled: the oldest resident is Ida (Fourteen), the oldest trailer Virgil's (One).
7. **CH-34 has no values.** Inventory line 1274 ("How the crew leaves the Peninsula", set at M-C2-11, read at W-03) and Inventory checks line 453; no file lists its values. Handled: W-03 reads it by kind (whether members died on the way out); the values are Gate 43's.
8. **The gold.** I-152's "the gold gone" against F-26's gold coins and FS-10's chocolate-foil coins (inventory line 971). Handled: DOS-73 rule 6, gold for work and foil for service.
9. **"Forty killing."** I-152's text has the old man kill for the houses for forty years; critic C (ledger line 396) fixes it to the spine's nineteen years of peace. Handled: DOS-73 never states his years of killing.
10. **The armoured truck.** Inventory checks line 902 gives SVC-02 to M-C1R-06; line 907 leaves FS-12's armoured car to the gate that writes it. Handled: DOS-75 cites SVC-02's roster note for the kind (rear doors that open only from inside, roster line 282) and leaves the truck to Gate 90.
11. **FS-15's opening.** DOC-04 10.5 opens a chain when its opening mission is DONE; FS-15's premise (inventory line 976) has no tie to W-10, and Inventory checks line 507 moved it to Gate 74. Handled: FS-15 opens at M-C3-05's DONE and C1 reads W-10's state (proposal).
12. **The frozen house** that pledged the park's land is unnamed in canon (spine checks line 55; W-08). Handled: never named on screen.
13. **MOT-15 and MOT-17.** The roster's biker labels "Docks & Cradle Bikers" and "Iron Cradle Outlaws" (roster lines 183 and 185) are crews named only in the roster, sorted at Gate 10 (spine checks line 65; DR-015). Handled: not the Hogs'; left to DOS-85 (g).
14. **One airstrip, two parts.** M-C3-11.S8 (inventory line 502) and M-C3-11.S11 (line 505) both play on the island's airstrip (M-C3-11.S1, line 495). Handled: the Familia hold the aprons and runway against aircraft; the Hogs ride the runway to the garrison's gate and take its posts.
15. **Three paper contributions** (M-C3-08.S7, the Sneakerheads' badges; M-C3-08.S11, the Apex Club's injunctions; I-042's restraining order). Handled: forged, real and homemade, each said in the nearest-contribution sections.
16. **Procedure three times.** The Hogs' chair (DOC-05 line 145), the park's committee chair (inventory line 974), and the Crown's council, whose chair says "the chair recognises" and "the minutes will show" and votes a man's death five to none (DOS-40, lines 13, 35, 53 and 176). Handled: the Hogs and the park are set apart in both "Nearest faction" sections; Dwight no longer uses Mabry's phrase, Ransome's cardigan or the council's "son"; the Crown's council is named as a near joke in DOS-75 and DOS-73.
17. **Mercer at a front.** DOS-49's "Can he die" (line 8) puts him never at a front, while his sample line 8 (line 65) is tagged M-C3-08.S4. Handled: he says it in the club's corridor and stays in the building; the members walk out.
18. **AIR-07's "Bates Fleet"** (roster line 195; Gate 6 record line 427). Handled: the jets are the clients'; none is Bates's.
19. **The park as a route.** Inventory checks line 923: L-02.C1 crosses the park, locals only, W-08 and FS-13 not played there. Handled: the crossing unlocks nothing (TX-14 file); no resident speaks there, and only the park's street pool is heard (phase A, for group 6's DOS-81).
20. **D-55's tone check** (Inventory checks line 604) gave behaviour to the Familia, the Hogs and the park as factions shown only favourably. Handled: each is roasted for a behaviour (billing family; a pension paid by extortion with receipts; freedom on unpaid bills).
21. **SL-68's columns.** Satire ledger line 145 gives section 10's five columns; the brief asks for eight. Handled: three cells marked as proposals.
22. **For and nobody's allies.** Spine checks line 57 (the Apex Club a wildcard against the Purge) and line 61 (the billionaires "targets of the Purge, and nobody's allies"). Handled: the club allies through counsel; the class, Bates and Rook take no side.
23. **The guests' aircraft.** Spine line 140: every guest arrives on the island's own aircraft. The earlier draft's Ormsby line ("both on my own aircraft") contradicted it. Corrected.
24. **The postgame.** DOC-04 section 16 (lines 527 and 535): BlackStone and the police have walked off the job, every chain stays open, and postgame rows are written where Chapter 3's would be false. The earlier draft had DOS-76's notice resent by "BlackStone's successor in law" after "a year". Corrected; postgame rows proposed for all five chains.
25. **Wildcards in Part 1 of the night.** Gate 77's acceptance (roadmap 69 to 100, Gate 77: "every ally the player recruited does something visible and specific across both parts of the night") against the inventory, which gives wildcards fronts only in M-C3-08 (lines 465 to 472) and DOC-04 17 (line 570), which plays territory fronts in M-C3-07. Gap: no wildcard part in M-C3-07. Handled: each faction's report at M-C3-07.C1, The fronts report, proposed for Gate 77.
26. **Length.** The brief's standard dossier is about 1,800 to 3,000 words; the five run 5,344 to 6,393 (section e, after the author's check, phase A). Stated as a fact.
27. **"To the cent" in three canon voices.** Thayer pays what is owed to the cent (DOS-01, lines 38 and 102), Simon Abel pays and fines to the cent (DOS-12, lines 60 and 68 to 69), and I-191's prospect counts his pension to the cent (ledger line 197). Handled: Clem keeps I-191's words; the Hogs' treasurer reads figures "down to the penny" and counts "every penny"; Mercer no longer says it (preface, last pass).
28. **"Family" for whoever pays, twice in canon.** SL-61 (satire ledger line 131) gives the word to the Familia, who bill it, and to the Crown, which calls its tenants it; DOS-57 (line 13) has the Crown call everyone who pays it family. Handled: DOS-74's one-joke paragraph names the Crown and the difference (the Crown's family can be evicted; the Familia's is only billed), and SATIRE_ROWS says so under SL-61.
29. **A parking space.** The Moms and Las Tóxicas are at war over a parking space (inventory line 723; satire ledger line 66; DOS-58, line 35, names it as a near joke). The earlier draft's Dwight had killed a man over one. Handled: over who rode at the front (preface, last pass).

## (e) Counts

**Sample lines per speaker.** DOS-73: Harlan Mercer 6 (new, carded), Cyril Marchbank 4, Vera Strand 4 (new, carded): 14. DOS-74: Rafe Vantreese 8, Ansel Vantreese 4: 12. DOS-75: Dwight Boyce 8, Floyd Henning 4, Clement Lindqvist 4: 16. DOS-76: Opal Tenney 8, Virgil Bascom 4, Ida Kittredge 4: 16. DOS-79: Honora Seddon 8, Peyton Ormsby 4: 12. Group total: 70. Proposed lines outside the samples: ten END-EP.L2 cards, four PG-07.L1 lines (Rafe, Dwight, Opal, Seddon) and FS-11's written receipt.

**Biographies.** Four lines each, five biographies: 20 lines. Lines written in both tenses: 0. Budgets: 4 each; group total 20. TX-14 stays at 368 lines (4 × 91 + 1 + 3).

**Word counts** (`tools/wordcount.py`, recounted after the author's check, phase A): DOS-73 6,285; DOS-74 5,648; DOS-75 6,393; DOS-76 5,636; DOS-79 5,344; TX-14 file 2,547; satire rows 3,041; contributions and mechanics 3,224; relationship edges 2,192. Sample lines (70) and biography lines (20) are unchanged: phase A rewrote words inside lines and added none.

## (f) Names given, and what was searched

**Renamed by the author at the cross-group check (8 December).** Seven groups drafted at once, and some coined the same names. Each clash was resolved by keeping the name in the group that used it most and renaming the rest. Every replacement was searched across all input files and all seven drafts, with 0 hits. In this group: Peyton Ashcombe became Peyton Ormsby (group 1 keeps Ashcombe); Lowell "Pennies" Henning became Floyd "Pennies" Henning (group 2 keeps Lowell).


Every first name and surname was searched whole-word, case-insensitive, in every `.md` and `.txt` file under `/tmp/rta/g10/input/` (`tools/namesearch.py`), and checked against real people, famous fictional characters and the cast for names a player could confuse.

| Name | Who | Search result |
| --- | --- | --- |
| Cyril Marchbank | The Peninsula's concierge | 0 hits each |
| Emory | The Peninsula's dead member's first name (FS-10, /D) | 0 hits |
| Rafe Vantreese, "Uncle Rafe" | 2 Fast 2 Familia's head | 0 hits each |
| Ansel Vantreese | Rafe's nephew | 0 hits |
| Dwight Boyce, "Robert" | The Iron Hogs' chair | Dwight, Boyce: 0 hits; "Robert" only in "Robert's Rules", which the road name comes from |
| Arne Kessling | The Hogs' dead founder (I-186) | 0 hits each |
| Floyd Henning, "Pennies" | The Hogs' treasurer | Floyd, Henning: 0 hits; "Pennies": 1 hit, GDD-A, as a common noun |
| Clement Lindqvist, "Clem" | The prospect (I-191) | 0 hits each |
| Opal Tenney ("Two") | The park's chair | 0 hits each |
| Virgil Bascom ("One") | The oldest trailer's owner (I-127) | 0 hits each |
| Ida Kittredge ("Fourteen") | The oldest resident, Harold's widow (I-043) | Ida, Kittredge: 0 hits; Harold: 3 hits, all I-043's own |
| Honora Seddon | The Apex Club's counsel | 0 hits each |
| Peyton Ormsby | FS-15's member | 0 hits each |

Kept from canon: Harold (I-043), Earl (DOC-05, rule 9), Harlan Mercer (DOS-49), Vera Strand (DOS-15). Coined words for a lead, each one speaker's (Gate 8 ruling 5.3; Gate 9 record line 100): "the suit", "the music" and "Four Wheels" (Dwight, for Dulce, C-Note and Ryo), 0 hits each. Rafe's slur "slopes": 0 hits. Names rejected before settling, for a clash found in the search: Gordon (Gorski), Kreutzer (Krane), Quist (Lindqvist's near twin), Otis and Leland (the Crown's council), Hollis, Gerald (canon), Alton (Alvin), Thurman (Thayer), Ashby (Ashcombe, this member's surname before the author's rename, now group 1's), Merle (Mercer), Vern (Vera), Kettering (Kittredge), Pruett (Pruitt). Near pairs checked and kept: Opal and Odessa, Marchbank and Mercer, Peyton and Petrak, Seddon and Settimo, Kittredge and Kessling, Virgil and Vera. No name points to one country in a way that touches Dulce (ruling 20).

## (g) Facts stated about other groups' factions, with canon sources; facts needed from their dossiers

**Group 1.**

- BlackStone Asset Group (DOS-61). Stated with a source: the Bond's carrier and bailiff, which forecloses street by street and does the city's police work by emergency order (spine checks line 38); the only client left, which does its own killing (spine checks line 53; W-03); its regional director checks into the dead member's room (I-152); the checkpoint across mile two (W-07; I-186); the foreclosure of the park in the first week, the notice "and its contents", the repo truck (spine checks line 55; I-127); the Cliffs foreclosed (M-C3-05.S1); the drivers' pension restructured into nothing, Clem twenty-two years in its cab (I-191); its escort rammed (I-043); its appraisers (I-132; Gate 9 record line 985); its response, and Curfew Night door to door (DOC-04 section 17); walking off the job in the postgame (DOC-04 section 16; Gate 9 record line 682). Stated without a source, as play each mechanic needs: named field officers giving orders on the New Downtown front (DOS-73, M-C3-08.S4); roadblock trucks rolling into the closed roads (DOS-74, M-C3-08.S5); convoys moving between fronts along the Beltway and up its ramps (DOS-75, M-C3-08.S8); the checkpoint's barrier truck, gunners and spotlight (DOS-75, W-07.S1); a chase car behind the armoured truck (DOS-75, FS-12.S1); repo wreckers and a foreclosure officer at the park's gate (DOS-76, W-08.S1); commanders at command posts behind the fronts, who pull back when served to wait for their own legal department (DOS-79, M-C3-08.S11); a cordon round a foreclosed house and an officer named in the order who signs the inventory (DOS-79, W-10.S1). Needed from DOS-61: what it calls its officers and commanders on Curfew Night and whether they work from command posts; whether its armoured runs have a chase car; whether it serves foreclosures with wreckers; whether a court order goes to its legal department before a unit moves. Each mechanic works with whatever names DOS-61 gives.
- The Stein Island garrison (DOS-63). With a source: an airstrip, a missile battery, a contractor garrison and guest villas, run like a compliance department, every vice itemised and every guest arriving on the island's own aircraft (spine line 140); no return fire without an approved incident report, approvals on a timer, one contractor who fires anyway (I-042); its officers taken at the villas (M-C3-11.S7), in their quarters, the second building on the left (DOS-49, line 9); waivers for invaders (I-028). Without a source: its officers are those who sign incident reports, and its commander is taken at her door by three of the oldest members (DOS-73, at group 1's request, DOS-63 line 106); three guard posts and a tower along the runway, which runs from the landing craft to the garrison's gate (DOS-75); tugs and fuel bowsers on the aprons (DOS-74); a guest-relations desk, a guest wing with an itinerary, wristbands, a compliance alarm and a side door to the archive (DOS-79); the battery's gate (DOS-76). Needed from DOS-63: who signs an incident report; the island's layout from the beach to the gate and the archive; whether the guest desk is staffed on the night.
- The Cártel del Eclipse (DOS-60): the Peninsula's record (M-C2-11) is what first makes it sure Dulce is alive (DOC-04 section 13, line 465; I-185). Nothing needed.
- The ship's company (DOS-62): nothing stated.

**Group 2.**

- Antifun (DOS-66): staff the tip line (spine line 120; P-04) and report every engine heard after six (spine checks line 54); ACT-06's shutdown ends with the Purge (DOC-04 line 539); FS-17's lowrider family is not the Familia (I-153). The tip line's reports closing streets on the survivor's map is DOC-04 section 17's step 1 played in DOS-74's mechanics. Nothing needed.
- The Boomers (DOS-65): one of the "two kinds of neighbour" the Hogs run down (SL-30, satire ledger line 64). Nothing needed.
- The F.B.P.D. (DOS-64): "the police, as amateurs" to the club (SL-17, line 45); "the police, as cousins who went wrong" (SL-29, line 63); walked off the job in the postgame (DOC-04 section 16). Nothing needed.

**Group 3.**

- First Fortuna Trust (DOS-90): the bank the Cliffs bank with, where FS-15.C1's deposition is held, read from Inventory checks line 507 with spine line 35 (Paloma a vice-president there) and baseline P-04 (the Reserve under First Fortuna Trust). Needed from DOS-90: that a deposition can sit in its conference room (Gate 74).
- The label (DOS-89): the defendant overruled and sent down the stairs (DOS-49, line 2; its defence that the plaintiff is dead, spine line 88). Nothing needed.
- Bates Corporate Security (DOS-87): Bates fights Clean Bay with hardware, not lawyers (spine checks line 61: his security fights BlackStone to a standstill and helps no one else; DOS-05). Nothing needed.

**Group 4.**

- The G-Mafia (DOS-69): settle everything at a sit-down and charge the families twelve points (spine §4); "sent us the minutes" (DOS-49, line 6); hold the Palazzo (M-C3-08.S6) and read the archive's books (M-C3-11.S9), by title only. Nothing needed.
- The Sneakerheads (DOS-70): can authenticate or counterfeit any paper or badge BlackStone prints (spine §4); counterfeit badges (M-C3-08.S7) and passes that open the gates (M-C3-11.S10), by title; one of the three crews in FS-07 beside "a Peninsula fence" (I-167). Nothing needed.
- The Black Cats (DOS-71): take the villas' rooftops (M-C3-11.S5), by title. Nothing needed.

**Group 6.**

- The racing crews and two-wheel gangs (DOS-85): run the cars between the fronts, with no condition (M-C3-08.S14; DOC-04 section 17, item 4); the Redline Crotch-Rockets and the Manbun E-Bike Gang ride with the racing crews (DOC-04 19.4, row 90, line 744); "people with cars and no family" (SL-29). Needed from DOS-85: whether MOT-15's "Docks & Cradle Bikers" and MOT-17's "Iron Cradle Outlaws" are its crews (DOS-75 does not take them).
- The LARPers (DOS-81): their war council is reached across the park (L-02.C1; Inventory checks line 923). Nothing needed.
- The first army: holds the Iron Cradle (M-C3-08.S12), by title, as DOS-76's nearest mechanic. Nothing needed.

**Group 7.** Nothing stated.

## (h) Lines in DOC-04 sections 22 and 23 and DOC-05's samples and sorting test

| Line | Speaker or subject | Agree or change |
| --- | --- | --- |
| DOC-05 rule 9, pass (bible line 145): IRON HOGS CHAIR, "The motion is to kill everyone at the checkpoint. Is there a second? Seconded. Discussion. Earl, you have two minutes, and not on the dental plan this time." | The Hogs' chair (Dwight) | Agree. DOS-75's line 4 declares the result of the same vote; Earl's dental claims are rule 6's standing item |
| DOC-05 rule 9, fail (line 146): IRON HOG, "Are we seriously voting on a murder? We're the dumbest biker gang in history." | A Hog | Agree: no Hog in DOS-75 points at the joke |
| Sample 4.3, rows 630 to 660 (lines 534 to 537): Dulce and Paloma on the clients who carry one suitcase each, fly the product home and ask the bank whether the jet is deductible | The Cliffs | Agree. DOS-79, Where it appears 3; SL-68 |
| Sample 4.3, row 870 (line 566): "The Cliffs are on their third case, the Peninsula fence is pricing the fucking chandeliers" | The Cliffs; Vera | Agree. DOS-73, Where it appears 2; DOS-79, Where it appears 3 |
| Sample 4.2, row 040 (line 358): SHEP, "She's an intern. Cliffs kid, unpaid." | The Cliffs as a class | Agree; nothing in DOS-79 changes it |
| The sorting test (section 5, from line 580) | None | No line by these speakers or about these factions |
| DOC-04 22.1, line 964: "the only trade on the Cliffs and in New Downtown that no house serves in its own name"; direction rows 010, 180 and 350 (lines 1130, 1147, 1163), the app's map of the Cliffs; line 1186, "the only white-glove trade on the Cliffs" | The Cliffs | Agree (spine §2: no house serves the Cliffs in its own name). DOS-79, Agenda |
| DOC-04 23.6, line 1376: END-EP L2's ten wildcard cards by CH-21; a card with no subject plays its ELSE | The five factions' cards | Agree: each dossier gives one card for each value of CH-21 (Gate 83) |
| DOC-04 22.2, 22.3 and 23.1 to 23.5 | None | No line by these speakers or about these factions |

## Author's check, phase A

Every change made in this check, file by file, one line each, with its reason. Canon files are under /tmp/rta/g10/input/; "line" is the file's line number. Group 1's and group 4's requests are cited by their draft files.

**DOS-73 The Peninsula Club**

1. Its killers in Chapter 3: the officers are taken "in their quarters, the second building on the left past the villas", not "in their sleep" in the villa; the commander is awake at her door with three of the oldest members in it and surrenders her officers; "the officers who approve" becomes "the officers who sign the reports". Reason: DOS-49 line 66 (sample line 9: the court stayed in "that villa"; the officers sleep in "the second building on the left") and line 89 (the villas and the garrison's quarters are two places); group 1's request (h1 HELPER_NOTES line 356; DOS-63 line 106); the S7 row's own "before any of them signs".
2. The nearest contribution: the Peninsula's men are "in the second building past" the villas, not "inside them". Reason: DOS-49 line 66.
3. Mission mechanic, M-C3-11.S7: the setting names the officers' quarters past the villas and the commander taken at her door by three old members, never by the survivor. Reason: DOS-49 line 66; group 1's request (DOS-63 lines 99 and 106: she never meets the survivor face to face).
4. Mercer's line 3: the tag puts him on the twentieth-floor landing "outside his own room". Reason: his line 2 (DOS-73 line 105) says "The court does not watch"; out of session at his own door, he is not watching.
5. Vera Strand: her four new lines are tagged /D and spoken to Dulce, and a sentence says why. Reason: DOS-15 line 46 ("She never meets C-Note or Ryo, except as two faces on the Club's camera at M-C2-11").
6. Relationships, the garrison: its officers are taken in their quarters past the villa the court stayed in, the commander by three old members. Reason: DOS-49 line 66; group 1's request (DOS-63 line 106).
7. Where it appears, item 2: Vera is present at M-C1D-18.C1 and M-C1D-14.S1, and row 870's line is spoken at M-C1D-15.C1. Reason: DOS-15 lines 88 and 89; bible line 681.
8. Where it appears, item 10: FS-07's Peninsula fence is Vera, who loses the box to the Row and is not met face to face on C-Note's or Ryo's route. Reason: group 4's request (h4 DOS-70 lines 65 and 153; REL_EDGES_group4 line 37; HELPER_NOTES lines 255 and 260); DOS-15 lines 46 and 92; Gate 8 record line 404.
9. Culture, rule 7: "Residents keep their rooms for life ... the members and the residents who are not members alike", with Vera as the club's fence, replaces "Resident members keep their rooms for life". Reason: DOS-73's own Size (line 8: the sixty-one resident members are every one a contract killer), which Vera is not (DOS-15 lines 4 and 5: a fence who lives at the Club by its rules); the Gate 8 record line 573 is still answered.
10. Outcome, /D, Not recruited: END-EP.L2's card ends "Its only client did its own killing." instead of "BlackStone's regional director kept his room.". Reason: the card plays only where W-03 was not finished when Curfew Night started (DOS-73 line 10), so FS-10, in which the director takes the room (FS-10.S1), has not opened by END-EP and opens only in the postgame (DOS-73 line 181; DOC-04 10.5, line 392); the new sentence is canon's reason for that branch (DOS-49 line 115: "because BlackStone, the only client, does its own killing"; inventory line 717, W-03's premise).

**DOS-74 2 Fast 2 Familia**

1. Culture, rule 2: a race also ends at the family table with a toast. Reason: inventory line 972 (FS-11: "Every race ends at the family table with a toast nobody may shorten").
2. Rites: the co-boss takes the seat fees in cash into a money belt, not on a card reader. Reason: L-202 (CHECK_A_COMMON item 6): the card reader is the Moms' (ledger line 160, I-154; h7 DOS-77 lines 30, 61, 68, 115 and 127); rule 6, no receipts, also fits cash.
3. The one joke it owns: the bill is "paid into the co-boss's money belt". Reason: as change 2.
4. Mission mechanic, W-04.C1: "the co-boss's money belt at the door". Reason: as change 2.
5. Mission mechanic, FS-11.C1: the race ends at the family table with a toast nobody may shorten. Reason: inventory line 972.
6. Rafe's outcome, /D: Dulce sits through the forty-minute toast before the run like any survivor; the fifty-two-minute record toast moves to the family table at the end of FS-11's race. Reason: inventory line 718 (W-04: the survivor "is toasted for forty minutes before they let him drive").
7. Outcome, /D, Stance: the same move. Reason: inventory line 718.
8. Why the player loves, fears or hates them: the bill is "collected at the door into a money belt". Reason: as change 2.
9. Ansel's Voice: a sentence names the city's other written napkins, Shep Lerner's schemes and Dulce's note of Ambrose's last term, and says how Ansel's differ (receipts, the paper the family will not give, all kept). Reason: L-202 (CHECK_A_COMMON item 6): Shep Lerner draws on napkins (DOS-19 line 36; bible line 648), and Dulce writes Ambrose's last term on one (I-160; DOS-10 line 126; DOS-01 line 113).
10. Rafe's Look: "a pocket calculator in his waistband for the bill" replaces "reading glasses pushed up on his head for the bill". Reason: L-202 names this very prop: reading glasses pushed up into the hair of three Gate 8 cards (critic_findings/gate8_attempt2_findings.md line 21, item (c); gate9_attempt1_findings.md line 33); no speaker in canon or the seven drafts carries a calculator (searched).

**DOS-75 The Iron Hogs MC**

1. Size and standing: the members are "all of them white (proposal)". Reason: group 1's request (h1 HELPER_NOTES line 357; DOS-63 lines 125 and 129, Sorley's "white trash on pension plans"); canon gives no race (D-89).
2. The satire target: "no recount has ever changed a count, the first unanimous one included" replaces "the only vote on violence the club ever recounted was the first unanimous one". Reason: the treasurer recounts every vote (DOS-75 rule 1, line 30; Pennies' line 3; TX-14, the Iron Hogs' line 4); ledger line 192 (I-186: he "still insists on a recount, because the founder would have").
3. Dwight's Voice: his chair "never says 'the chair recognises'" replaces "never recognises anyone". Reason: bible line 145 (the pass line gives Earl the floor: "Earl, you have two minutes"); DOS-40 line 35 owns "the chair recognises".
4. Dwight's line 4: "The chair will see the membership in the car park on the anniversary." replaces "Mount up.", because the vote is taken eleven days before the ride; the number itself stays Pennies' alone, as (d), item 4 has it. Reason: ledger line 192 (I-186: "the anniversary ride is in eleven days"); DOS-75 line 20 and Pennies' line 2; Gate 9 record line 903 ("Eleven" twice); W-07.S1 leaves from the car park (DOS-75 line 74).
5. Dwight's Look: Arne's book is kept "in a freezer bag", not "in a plastic sleeve". Reason: L-202: the plastic sleeve is Mani's, the royalty statement she slides down the table to Shep (bible lines 353 and 366); no speaker in canon or the seven drafts keeps anything in a freezer bag (searched).

**DOS-76 The Trailer Park**

1. Ground and seat: at L-02.C1 no resident speaks to the survivor; only the park's street pool (TX-09.L27) is heard along its road as he drives through. Reason: group 6's request (h6 HELPER_NOTES line 310; DOS-81 line 40); Inventory checks line 923 (the park's people are locals only there).
2. From the survivor: a stranger is "a respondent who has not been served yet". Reason: Opal's word for strangers changes (change 5).
3. Mission mechanic, M-C3-11.S12: the restraining order is "handwritten". Reason: group 1's request (h1 HELPER_NOTES line 353; DOS-63 line 131, Sorley's "Restraining order, handwritten"); DOS-76 rule 2 (line 31: the chair writes the filings herself).
4. Opal's Who: she and Virgil "have sued each other for most of thirty-one years". Reason: ledger line 133 (I-127: "they have sued each other for most of those years").
5. Opal's Voice: strangers are "the respondent", not "the defendant". Reason: L-202 (CHECK_A_COMMON item 6): "the defendant" is Ivey's word for property (h2 DOS-64 lines 108 and 109), and Mercer says it of Ryo in court (DOS-73 line 104).
6. Opal's line 2: "respondent" for "defendant", three times. Reason: as change 5.
7. Opal's line 5: "respondent" for "defendant". Reason: as change 5.
8. Opal's line 6: "I have had him in court for most of them" for "I have sued him for every one of them". Reason: ledger line 133 (I-127).
9. Ida's Voice: "dear" for everyone from outside the park, and residents by their lot numbers, the chair included. Reason: her line 3 ("Put me in the minutes, Two."); DOS-76 rule 4 (line 33).
10. Why the player loves, fears or hates them: "the woman he has been suing, and been sued by, for most of thirty-one years". Reason: ledger line 133 (I-127).
11. Where it appears, item 2: as change 1. Reason: group 6's request (h6 HELPER_NOTES line 310; DOS-81 line 40).
12. Opal's Look: a sentence names Otis Gaines's bullhorn and the difference ("his leads a march, and hers serves notice on whoever comes for the park"). Reason: L-202: the bullhorn is Gaines's look and voice (DOS-40 lines 112 and 116; Gate 9, DOS-57 lines 30 and 162), and Opal's runs through this dossier (Look, Swearing, lines 3, 4 and 7, W-08.S1, M-C3-07.C1), so the dossier says why rather than losing it.

**DOS-79 The Billionaire Apex Club**

1. Seddon's Look: "two phones, and a legal pad she never writes on in front of a client" becomes "with the account's signature card in her wallet, her name the only one on it". Reason: L-202 (CHECK_A_COMMON item 6): Vance, the other woman lawyer of New Downtown, "writes nothing down in front of anyone" (DOS-04 line 44; TX-14 Gate 6 line 59; Gate 6 record line 268); a count of phones is Lil Glitch's mother's (four phones, then one: DOS-20 line 86), and "two phones" was also the Rugpull Boyz' until group 6's check changed theirs (h6 DOS-82 line 61; h6 HELPER_NOTES, phase A). The signature card is this dossier's own (Contradiction, DOS-79 line 99).

**TX-14_menu_biographies_group5.md**

1. The Peninsula Club, line 3: "Has a rule against first names." replaces "Uses no first names.". Reason: on Dulce's route the court enters a first name in its record (DOS-73 line 108, Mercer's line 5; DOS-49 line 91; ledger line 158, I-152), and every line must hold on every branch (this file, line 11).
2. The Peninsula Club, Sources for line 3: Dulce is a member, not "a guest", and the court enters the name, so the sentence "the club did not" is gone; the rule stands. Reason: DOS-73 rule 2 (line 31) and this biography's line 2; DOS-73 line 108.
3. When each unlocks, the Peninsula's "Its lines hold" cell: line 3 is a rule the club has on every route, though on Dulce's route the court enters one first name. Reason: as change 1.
4. The Iron Hogs MC, line 3: "Rides the four miles from its clubhouse to a steakhouse once a year." replaces "Rides four miles a year, from its clubhouse to a steakhouse.". Reason: on the recruited branch the club also rides the Beltway and the runway (DOS-75 lines 79 and 80; M-C3-08.S8, M-C3-11.S11), and "no line states a habit a branch breaks" (this file, line 11).
5. When each unlocks, the Iron Hogs' "Its lines hold" cell: says why line 3 holds on both values of CH-21. Reason: as change 4.
6. The Iron Hogs MC, Sources: says why line 3 is worded as a yearly ride. Reason: as change 4.

**SATIRE_ROWS_group5.md**

1. SL-30, roasted for: "no recount has ever changed a count, its first unanimous one included" replaces "the only vote on violence the club ever recounted was its first unanimous one". Reason: as DOS-75, change 2 (DOS-75 line 30; ledger line 192).
2. SL-30, what changed: "the recount that has never changed a count" replaces "the one recounted vote". Reason: as change 1.
3. SL-31, distrusts: "the man she has been suing, and been sued by, for most of thirty-one years" replaces "the man she has sued for thirty-one years". Reason: ledger line 133 (I-127).

**CONTRIBUTIONS_AND_MECHANICS_group5.md**

1. Table (a), DOS-73, the contribution: on Stein Island the officers are taken in their quarters, the second building on the left past the villa the court stayed in, most of them asleep and the commander at her door; "who sign" replaces "who approve". Reason: DOS-49 line 66; group 1's request (DOS-63 line 106); as DOS-73, change 1.
2. Table (a), DOS-73, the difference: "in the second building past them" replaces "inside them". Reason: DOS-49 line 66.
3. Table (a), DOS-75, the difference: "the officers who sign" replaces "the officers who approve". Reason: as DOS-73, change 1.
4. Table (b), M-C3-11.S7: Mercer at the gate of the officers' quarters past the villas; the survivor goes room by room through the quarters, not the villas; the commander is taken at her door by three of the oldest members. Reason: DOS-49 line 66; group 1's request (DOS-63 line 106).

**REL_EDGES_group5.md**

1. DOS-73 to Thayer: his garrison's officers are taken in their quarters, the second building on the left past the villa the court stayed in. Reason: DOS-49 line 66.
2. DOS-73 to the garrison: the officers taken in their quarters, asleep, and the commander at her door by three of the oldest members. Reason: group 1's request (h1 HELPER_NOTES line 356; DOS-63 line 106).
3. DOS-73 to Vera Strand: "A resident, not a member; her room kept for life" replaces "A resident member, kept for life". Reason: as DOS-73, change 9 (DOS-73 line 8).
4. DOS-74 to Dulce: the rich-cousin rate at W-04.C1 /D, and the fifty-two-minute toast moved to FS-11.C1 /D at the family table. Reason: inventory line 718 (W-04's forty minutes) and line 972 (FS-11's toast at the family table).
5. DOS-76 to the survivor: "A respondent not yet served". Reason: as DOS-76, change 5.
6. Vera Strand to the Peninsula Club: her four new lines are on Dulce's route only. Reason: DOS-15 line 46.

**HELPER_NOTES.md**

1. Line 7, the writer's L-202 pass: says that each "defendant" of Opal's is now "respondent". Reason: as DOS-76, change 5.
2. (b), DOS-73 item 7: Vera's four new lines are on Dulce's route only. Reason: as DOS-73, change 5 (DOS-15 line 46).
3. (b), DOS-73 item 11: the officers taken in their quarters past the villas; Mercer at its gate; the commander taken at her door by three of the oldest members. Reason: as DOS-73, change 1 (DOS-49 line 66; h1 DOS-63 line 106).
4. (b), DOS-73 item 12: the not-recruited END-EP.L2 card. Reason: as DOS-73, change 10.
5. (b), DOS-74 item 5: the seat fees in cash, into a money belt. Reason: as DOS-74, change 2.
6. (b), DOS-74 item 13: forty minutes before the run, fifty-two at the family table after FS-11's race. Reason: as DOS-74, change 6 (inventory lines 718 and 972).
7. (b), DOS-75 item 19, added: every member white, a proposal, at group 1's request. Reason: as DOS-75, change 1.
8. (b), DOS-76 item 14: the order is handwritten. Reason: as DOS-76, change 3.
9. (b), DOS-76 item 18, added: at L-02.C1 no resident speaks to the survivor, and only TX-09.L27 is heard along the park's road. Reason: as DOS-76, change 1.
10. (d), item 19: the same decision added to "Handled". Reason: as DOS-76, change 1 (Inventory checks line 923).
11. (d), item 26: the five dossiers now run "5,344 to 6,393". Reason: the recount in (e).
12. (e), word counts: recounted after this check (DOS-73 6,285; DOS-74 5,648; DOS-75 6,393; DOS-76 5,636; DOS-79 5,344; TX-14 file 2,547; satire rows 3,041; contributions and mechanics 3,224; relationship edges 2,192). Sample lines (70) and biography lines (20) recounted, unchanged. Reason: `tools/wordcount.py` on the current files; CHECK_A_COMMON item 7.
13. (f), names rejected: "Ashby (Ormsby)" becomes "Ashby (Ashcombe, this member's surname before the author's rename, now group 1's)". The rename had swapped in the new surname, so the line gave Ashby a clash with Ormsby that does not exist. Reason: CHECK_A_COMMON, "Renames" (a line that relied on the old name); this file's line 251 (group 1 keeps Ashcombe).
14. (g), the garrison: its officers in their quarters, the second building on the left; "who sign" for "who approve"; the commander taken at her door by three of the oldest members. Reason: as DOS-73, change 1 (DOS-49 line 66; h1 DOS-63 line 106).
15. This section and "Requests from other groups (author's check, phase A)" added. Reason: CHECK_A_COMMON, sections 3 and 4.

**Checked and left as they stand.**

- Ryo's "Once." at FS-12.S1 (DOS-75 line 201) is his card's (DOS-08 line 188), and the card stands over I-191's critic B; (d), item 1 says so.
- "The villas" as the place of M-C3-11.S7 (DOS-73 lines 90, 210 and 220) is the tag of Mercer's sample line 9 (DOS-49 line 66: "Stein Island, the villas"); the officers' quarters are the second building past them.
- "Rides four miles a year" in DOS-75's opening (line 16) is W-07's premise (inventory line 721) and SL-30's. Only the TX-14 line, which must hold on every branch, is reworded.
- "Defendant" for the county and for BlackStone (REL_EDGES line 50; DOS-76 line 103; SL-31) names parties the park sues, not Opal's word for a stranger. Mercer's "the defendant" (DOS-73 line 104) is the court's.
- The brass plate on Arne's booth is I-186's (ledger line 192), as Vance's is DOS-04's: both canon.
- Clem's "to the cent" is I-191's, and DOS-75 says why he and Pennies share their counting (line 132). Group 7's treasurer also counts "to the cent" (h7 DOS-77 line 117), as Thayer (DOS-01 line 38) and Simon Abel (DOS-12 line 60) do; that is group 7's to settle.
- Clem Lindqvist (DOS-75) and group 6's Soren Quist (h6 DOS-85 line 109) make a near pair, the one (f) rejected "Quist" for; a cross-group name for the author.
- The dossiers' length (5,344 to 6,393 words against the brief's 1,800 to 3,000) is stated in (d), item 26, and not trimmed.

## Requests from other groups (author's check, phase A)

Decided under D-89. Line numbers are those of the requesting files as they stand at this check.

| Requested by (file:line) | The fact | Accepted or declined | Where it now stands in your files, or what the requester must say instead |
|---|---|---|---|
| `h1/draft/HELPER_NOTES.md`:356; `h1/draft/DOS-63_The_Stein_Island_garrison.md`:6, 99, 106, 113 | DOS-73: the Peninsula's killers at M-C3-11.S7: three of its oldest members in the doorway of the officers' quarters, the second building on the left past the villas, where the commander, back from her operations room, surrenders her officers by her contract; she never meets the survivor face to face | Accepted | DOS-73, Its killers (line 64), the S7 row (line 79) and Relationships, the garrison (line 156); CONTRIBUTIONS (a) line 9 and (b) line 22; REL_EDGES, Thayer and the garrison (lines 12 and 13); notes (b), DOS-73 item 11, and (g). The other officers are taken asleep, room by room, before any of them signs an incident report |
| `h1/draft/HELPER_NOTES.md`:356, 342; `h1/draft/DOS-61_BlackStone_Asset_Group.md`:83, 99, 105 | DOS-73: the Peninsula's oldest guest carried down before BlackStone's regional director takes his room at noon (FS-10.S1; I-152) | Accepted; it already stood | DOS-73, FS-10.C2 row (line 76: the carry, before noon), FS-10.S1 row (line 77: the check-in at noon), Mercer's lines 4 and 5, Vera's line 4 (/D); Where it appears, item 9. Group 1's (g) row (h1 HELPER_NOTES line 342) should say he is carried down in FS-10.C2, before FS-10.S1, as DOS-61 line 99's tag already does ("carried down that morning") |
| `h1/draft/HELPER_NOTES.md`:357; `h1/draft/DOS-63_The_Stein_Island_garrison.md`:125, 129 | DOS-75: the Iron Hogs' race, on which Sorley's "white trash on pension plans" depends | Accepted (a proposal; canon gives none) | DOS-75, Size and standing (line 8): "all of them white (proposal)"; notes (b), DOS-75 item 19 |
| `h1/draft/HELPER_NOTES.md`:353; `h1/draft/DOS-63_The_Stein_Island_garrison.md`:40, 129 | DOS-75 at M-C3-11.S11: the bikers on the runway "stopped at the threshold to vote", and their motion passed before the garrison's number | Accepted, except the stop, which is declined: the formation steers itself down the runway at twenty-five (DOS-75 line 80) and never slows down (lines 31, 79 and 114; I-186's "respectful twenty-five") | DOS-63 must say the column voted at the threshold without slowing down, for example Sorley's line 2: "...white trash on pension plans, and they voted at the threshold without slowing down. Their motion passed before our number did." The vote, the threshold and the motion passing first all stand (DOS-75 lines 65 and 80) |
| `h1/draft/HELPER_NOTES.md`:353; `h1/draft/DOS-63_The_Stein_Island_garrison.md`:40, 131 | DOS-76 at M-C3-11.S12: the battery served with a restraining order, handwritten, against it by name, through the fence at its gate | Accepted | DOS-76, the S12 row (line 77: the chair staples the order, handwritten, to the battery's gate); rule 2 (the chair writes the filings herself); notes (b), DOS-76 item 14 |
| `h1/draft/HELPER_NOTES.md`:353; `h1/draft/DOS-63_The_Stein_Island_garrison.md`:40, 67 | Each landing's own play as the garrison meets it: S7, S8 (the aprons, tugs and fuel bowsers), S11 (the runway's three posts and tower), S12 (the battery's gate), S14 (the guest desk checks the members and their staff in as pax) | Accepted; it already stood | DOS-73 line 79; DOS-74 line 78; DOS-75 line 80; DOS-76 line 77; DOS-79 line 81; CONTRIBUTIONS (b), lines 22, 26, 30, 34 and 38 |
| `h4/draft/HELPER_NOTES.md`:255, 260; `h4/draft/DOS-70_Sneakerheads.md`:65, 153, 204; `h4/draft/REL_EDGES_group4.md`:37 | DOS-73: Vera Strand (DOS-15) is FS-07's Peninsula fence, one of three authenticators of the sealed box, and loses it to the Row | Accepted (canon: DOS-15 lines 92, 100, 107 and 114; Gate 8 record line 404) | DOS-73, Where it appears, item 10 (line 182), where the club itself takes no part. She never meets C-Note or Ryo (DOS-15 line 46), so on /N and /R DOS-70 must not put her face to face with the survivor: the C2 carry "to each in turn" (line 65) and Abena's line 2 "to the Peninsula fence" in the grandmother's front room (line 153) must reach her through another hand on those routes, or play on /D only |
| `h6/draft/HELPER_NOTES.md`:310; `h6/draft/DOS-81_LARPers.md`:40, 93 | DOS-76: whether the Trailer Park's people say anything to the survivor on the track at L-02.C1 | Accepted and answered: nothing | DOS-76, Ground and seat (line 6) and Where it appears, item 2 (line 175): no resident speaks to the survivor; only the park's street pool (TX-09.L27) is heard along its road as he drives through; nothing of W-08 or FS-13 plays there (Inventory checks line 923). Notes (b), DOS-76 item 18, and (d), item 19. DOS-81 may stay as written |
