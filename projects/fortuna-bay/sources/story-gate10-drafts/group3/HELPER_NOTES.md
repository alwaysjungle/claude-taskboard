# HELPER_NOTES: Gate 10, group 3 (DOS-87 to DOS-91)

Files in this folder: `DOS-87_Bates_Corporate_Security.md`, `DOS-88_Dres_old-label_crew.md`, `DOS-89_The_label.md`, `DOS-90_First_Fortuna_Trust.md`, `DOS-91_The_Annex.md`, `TX-14_menu_biographies_group3.md`, `SATIRE_ROWS_group3.md`, `CONTRIBUTIONS_AND_MECHANICS_group3.md`, `REL_EDGES_group3.md`, these notes, and `tools/` (the scripts run as `python3 -I` over the input files: word counts, name searches, idea and gate look-ups, and the script that builds `SATIRE_ROWS_group3.md` from ledger revision 99 and `tools/satire_spec.json`). Line references are to the files in `/tmp/rta/g10/input/` as they stand. "The ledger" is the idea ledger (`ideas_and_critics_votes_ledger_rev540.md`); "the bible" is `doc05_tone_and_voice_bible_rev153.md`; SL- rows are in `doc05_satire_ledger_rev99.md`; "the Gate N record" is `gateN_dossiers/GateN_record.md`; "the review log" is `rachel_review_log_rev39.md`.

**What this run changed in the files the earlier run left.** DOS-87: the header's citation for "security division" (baseline F-39; DOC-04 19.4, rows 128 and 130). DOS-88: Romeo runs the crew after Dre on "paid" on every route, as the Gate 8 record proposes (line 801). DOS-89: the label's counsel goes to the Peninsula with his junior, because DOS-49's line 4 has "Two lawyers from a record label". DOS-90: the bank's collateral (the Gate 6 record, line 207), the purchase order in the archive at M-C3-12, and the bank's appraisers and refrigerated truck at the Bratva's plant (DOS-54; the Gate 9 record, line 290); two section names in citations. DOS-91 and the five group files are new in this run. Inside them this run also corrected: DOS-91's citation for the two islands (baseline section 6, ruling 52, and P-19); "so nobody checks out" (the digger checks out at noon: END-EP; DOS-50, line 10) to "so nobody's date is ever read"; the witness held "for three weeks" (the spine's three weeks run to Maturity Day, line 110, not the stay) to the contract's term; and the woods' speaker's first name, Arliss to Verlin, because Arliss Coates is a famous fictional character's name (section f).

## (a) Adopted ideas that touch these factions, and declined ideas kept out

Found with `tools/adopted.py` over the ledger by every faction name, leader, place and item ID of the group (Bates, Terrarium, HK-9, Dennis, Dre, Romeo, P-07, label, Shep, Glitch, SA-07, SF-20, First Fortuna, bank, Paloma, teller, hold music, Annex, Supermax, Haverly, Teague, warden, M-C3-01, M-C3-05, M-C3-06, M-C3-15 to M-C3-22, M-C1N-25, M-C2-09), then read whole with the critics' fixes (`tools/idea_brief.py`).

| Idea | Adopted at | How the dossiers carry it, with the critics' fix |
| --- | --- | --- |
| I-001 The founding | The cold open; M-C2-18; M-C3-08 | DOS-90: the bank opened one account for each house at the founding (Where it appears; For or against). The fix (the real Krane at the table) touches no line of ours. |
| I-002 What deciding looks like | M-C2-15 The First Door; M-C2-20 | DOS-90, Where it appears: the voicemail at the first door, Dulce redialling Paloma's greeting. |
| I-003 The voicemail Paloma kept (fix: vary the tape by how he died) | M-C3-06 (/N, /R); SA-01 | DOS-90, Outcome /N and /R: "the tape or the hang-up", by CH-33, as DOS-11 reads it (line 88). The tape's own lines are Gate 74's. |
| I-012 The verse Shep cut (fix: the verse names the label, not the 1997 skim) | M-C2-08; TX-17, TX-19 | DOS-89, satire target: the label "cut a verse because the verse named it". |
| I-018 The block's verdict (fix: Teague learns the kill and lays the charge) | M-C3-15; M-C3-22; M-C3-16 | DOS-91: the block's night trial (Culture, punishment; the one thing, item 4; Outcome by route: time served for Dulce, guilty for C-Note and Ryo). How Teague learns it is DOS-35's (line 95). Coker's line 3 follows the /D verdict. |
| I-019 Teller Day | Chapter 3 open phase; SA-09; TX-11 | DOS-90: Teller Day as a beat with no part (its mechanic paragraph), Thayer's lines 3 and 5, "seen ashore" read as seen by the public (the Gate 6 record, section (d), item 4). TX-14 holds it back. |
| I-026 Gus asks to see the page (fix: vary by CH-23) | M-C3-12, M-C3-13; SA-01 | DOS-90: the page read to Ambrose at M-C3-12.S5, varied by CH-23 in Outcome (under "aboard" on /N and /R her desk is empty, nobody answers the call, and he dies on hold; under "desk" she reads it unsigned; under "signed", signed). |
| I-029 Take nine | M-C3-04; END-EP | DOS-89, header and Outcome /D and /R: Mani releases it in M-C3-04's week, a record no label owns; no take nine on /N. |
| I-033 Lil Glitch was never mumbling (Rachel's Yes) | M-C3-04; TX-17, TX-18; a Chapter 3 encounter | DOS-89: the forty thousand (M-C3-04.S3), Glitch's line 1 at half speed (TX-17.L2), Shep's line 5 ("hobbyists"), and the one joke (a label that never listens to its records). |
| I-034 The letters he kept (fix: the drawer is found after CH-23 is set) | M-C3-12; M-C3-06; END-D | DOS-90: the teller's flick (Culture); /R, PG-07.C1 under "signed", the drawer at Thayer's desk (DOS-11, line 10); /N, the drawer to room nine or to the bank. |
| I-036 The audience of two | END-N; CH-23 | DOS-90, Outcome /N: END-N.S2, Dulce's seat by CH-23. |
| I-044 The tribute act (fix: no suburbs) | The memorial tour; M-C2-08 | DOS-89: SA-07.C1 on the tour bus (SVC-01), C-Note as the merch guy; the label's points on the merch (DOS-19, line 6). No suburb is named. |
| I-046 Proof of life (fix: the commander needs a reason to sign) | M-C3-20; DOS-36 | DOS-91: the faked-death route ("Count time"; Haverly's line 5; Teague's line 2). The commander's reason is DOS-36's; DOS-91 adds none. |
| I-057 The jacket on the chair (fix: in-kind postings come back through the seals, not the bank) | The founding; END-D | DOS-90, Outcome /D: PG-03 releases nothing of the bank's, "because the seals held nothing of its"; TX-14 holds the first morning back. |
| I-066 Press four for Paloma (fix: Paloma at the bank on Era 2's first morning) | TX-10; TX-16; TX-17 | DOS-90: the hold music (Culture; Thayer's line 6), window four ("Take a number"), and Era 2 (the hall opens; the line rings into the hold music). DOS-89, Resources (licensed for nothing). DOS-87 cites Bates's C1 line 25. TX-14, the bank's line 4. |
| I-070 Three, two, one | M-C1N-25; M-C2-09; SA-03; M-C3-02.C4 | DOS-88: the fingers (Agenda), the count from three at the cellar door (the one thing). DOS-89: recoupment by schedule (rule 3; Mulready's line 1). |
| I-071 Out the front (fix: flag the route) | M-C3-18; M-C3-15; END-EP | DOS-91: the digger (Who they are; the one thing, item 3; the tunnel route; Outcome by route). |
| I-072 Below the knee | M-C3-17; M-C3-22.C3 | DOS-91: the guards' pensions in the contract (satire target; promotion; Haverly's line 6; Era 2). DOS-90, Where it appears (M-C3-17). |
| I-081 It came for him (fix: give the barge an ID) | M-C3-21, Ryo's version | DOS-91, /R: Pops and Nana through the sea gate. The barge's ID is Gate 56's. |
| I-082 Every crew brings its trade (two fixes that disagree: section d) | M-C3-21, Dulce's and C-Note's versions | DOS-91, /D: the collector and the nurses, the wall, "Your man, returned."; /N: Roz, Josie Nine and Yesi by water, with no house named. |
| I-083 Paid in forgiveness | M-C3-19, all three versions | DOS-91, Outcome by route (Dulce's clinic, Josie Nine, Nana); Teague's line 1 prices the driver's debt. |
| I-095 Frozen goods, one lot | T-RU-CO1; T-RU-CO2 | DOS-90, Agenda: the bank's words for "Disposal by sale", its appraisers' tags and its refrigerated truck, as DOS-54 gives them. |
| I-097 The listening floor (fix: caption the word for deaf players) | M-C1N-13; M-C1N-11; SF-20 | DOS-89: the listening floor (Ground; Culture; Shep's line 2). DOS-89 writes no line of Glitch's at full speed. |
| I-116 The crown over the C | SF-07 | DOS-89 agrees: the label dropped C-Note in 1998. |
| I-120 Bridge loans (fix: her own money) | PG-04.C1 | DOS-90, Relationships: "Vance after the bank". |
| I-125 The blank card | SF-16 | DOS-90, Politics and Where it appears (the Bureau director's family banks with it; the warrant signers are depositors). DOS-91: the Annex's report reaches Rourke's desk (a proposal). |
| I-141 Watch what you are | M-C3-13.S4 | DOS-90: the card machines refuse at midnight. DOS-87: the part has no speech. TX-14, the bank's line 1 in the perfect tense. |
| I-143 They did it to him first | M-C1N-12; SF-20 | DOS-89, Where it appears (the diss gets real plays; SF-20). |
| I-144 Forty dollars and mileage (fix: the Annex books it to a number) | M-C2-17; M-C3-15 | DOS-91, Agenda and Culture rule 7: booked at the property window under his number. |
| I-145 Was | TX-14 | TX-14, "The verb": none of the five takes a second tense. |
| I-150 What broke? | M-C1N-02.S2; M-C1N-11 | DOS-89: Mulready is one of the men sent down to the lobby; his line 4 (Mani's question). TX-14, the label's line 3 (the breakage allowance). |
| I-174 No leverage required (fix: she served for the election and BlackStone's ad money) | M-C3-12.S3 | DOS-90, Relationships (the Mayor). |
| I-188 Receipt (fix: Gus never read the page) | M-C3-02.C3 | DOS-90: the receipt Ambrose explains to Dulce "from an account he has never read". |

Adopted ideas that touch these factions only through a card, and that the dossiers leave as the cards carry them: I-008 (Paloma's candle at the funeral mass; DOS-11); I-028 (Stein Island's invoices, "no Gill Bates": DOS-87 places neither Bates nor his division there, and Shep is on no manifest, DOS-19 line 126); I-050 (the Cliffs' waitlist and receipts at M-C3-05: the Cliffs', not the division's); I-064 (the oath at M-C3-10, where the digger's date is read on the tunnel route); I-077 ("To my next of kin", M-C1D-15.S2); I-090 (the Crown's council mirroring "as to a child", M-C1N-20); I-103 (its fix: Bates is the richest, C-33; DOS-87 agrees); I-135 (TX-12's fail text: the three mechanics play TX-12 lines); I-158 (Dulce's ticket through the Annex's intake, in his waistband seam: the Gate 7 record, line 346; DOS-91 says nothing against it); I-172 (Paloma's waltz at the wedding; DOS-11).

**Declined ideas kept out.**

- I-017 Teague wrote rule 5: DOS-91 gives Teague no hand in the Bond's rules, and the Annex was not built for him.
- I-041 The widow across the street (the bank paid her for photographs): DOS-90 has no such payment.
- I-047 The dead men's things: CH-23 is set at M-C3-06.C2 as DOS-11 gives it, by a line, with no pocket of things.
- I-073 Point of order (the Boomers' wardens): the Annex's warden is DOS-50, and no Boomer warden appears in group 3.
- I-088 The flash (the Banker's camera at Ryo's cup): DOS-90 gives its head no camera.
- I-149 Family rates (the Familia's book as "the city's only fair bank"): DOS-90 keeps the spine's "the city's only lender" and gives nobody family rates.
- I-169 Who's serving? (the queue at the opened seals, "the way this city has queued at a teller's window"): DOS-90's queue is its own hall's, in Chapter 3; nothing of the first hour at the seals is used.

## (b) Facts the dossiers add, with the gate that owns each; and the record proposals taken up

### (b1) Gate 6 to 9 record proposals that name Gate 10 or these dossiers

Found by searching each record for "Gate 10", "DOS-8", "DOS-9", a gate column reading "10", and each faction's name.

| Record, line | Proposal | How this group took it up |
| --- | --- | --- |
| Gate 6, 168 | How Thayer became the Teller: the first window of the original branch in Old Downtown; the king's bagman; "Not the boy. The boy is a teller." (Gate 10, DOS-90) | Accepted: DOS-90, Ground (the original branch, his first window) and The leader. |
| Gate 6, 171 | He lives aboard and goes ashore as rarely as business allows (Gate 10, DOS-62) | Agreed with: DOS-90, The leader (the bank hears him on its line and sees him on its screens; the public sees him once, on Teller Day). |
| Gate 6, 173 | His words for groups, entered in SL-09 | Already in SL-09 at revision 99, and kept there by SATIRE_ROWS; his new lines 4 and 5 use "a family business" and "Ward Nine" from the list. |
| Gate 6, 188 | The phone menu in his voice; press four (Gate 10, DOS-90) | Accepted: Thayer's line 6 (TX-10); window four in "Take a number". |
| Gate 6, 192 | He learns from the Annex's warden that the witness is out, not how | Accepted: DOS-91, M-C3-01.S1 and Haverly's line 3 (the call, then the report). |
| Gate 6, 207 | The machines: Thayer took the twenty-four frames as the bank's collateral (Gate 10, DOS-90) | Accepted: DOS-90, Resources, Collateral; TX-14 holds it back. |
| Gate 6, 220 | The Regulator's words entered in SL-10 (Gate 10) | Not taken up here: SL-10 is the Bond's offices, which the group brief keeps apart from the bank, and SATIRE_ROWS gives no SL-10 row. Left for whoever updates SL-10. |
| Gate 6, 228 | Each held item's account: Bates's floor on his own (Gate 10, DOS-79) | Agreed with: DOS-87, at midnight Bates's floor comes back to his own claim (M-C3-13.S4, S5). |
| Gate 6, 287 and 290 | Bates's age, his company's founding and his look (Gate 10, DOS-87) | Not restated; nothing in DOS-87 differs. He speaks there only through the gate speaker and on the line to the gatehouse. |
| Gate 6, 292 | His dogs are "rated for hold, not release" (Gate 10, DOS-87) | Accepted: DOS-87, rule 2, the one joke, Holm's wound and her line 2. |
| Gate 6, 304 | His words for people, entered in SL-20 | In SL-20 at revision 99 and kept; Bates's new line 3 ("a census") adds to them. |
| Gate 6, 412 | I-019's "first time seen ashore", read as seen by the public | Followed: DOS-90, The leader. |
| Gate 6, 428 | AIR-24's cleanrooms are the company's production floors, outside the seal; the HK-9 flies only at Bates sites (Gate 10, DOS-87, to confirm) | Confirmed: DOS-87, Ground (the transfer yards and cleanrooms, which no Era 1 part visits) and Resources. |
| Gate 7, 130 | I-066 in DOS-06, DOS-07 and DOS-09 | Agreed with: DOS-90 and DOS-89 (the hold music; press four). |
| Gate 7, 346 and 370 | Dulce's and C-Note's looks in and out of the Annex | DOS-91 gives the issue greys and nothing against either. |
| Gate 8, 739 | Nobody below Shep is told who owns the label (Gate 10, DOS-89) | Accepted: DOS-89, header and rule 5; DOS-88, size and standing; TX-14 holds the owner back. |
| Gate 8, 791 | The crew calls him Romeo as an insult, and he takes it as a review (Gate 10, DOS-88) | Accepted: DOS-88, Culture. |
| Gate 8, 801 | Romeo runs the crew after Dre on "out" and "paid", per diems on the day (Gate 10, DOS-88) | Accepted: DOS-88, Outcome, on every route ("paid" added in this run). |
| Gate 8, 869 | Who holds C-Note's masters after his death (no card depends on it) | Left open: DOS-89, Outcome /D and /R, says it is not decided there; section (d), item 6. |
| Gate 8, 923 | The crew collects for the label and goes where it sends it, to the room where C-Note is sold; "Dre is the exception"; the label's offices; its clients' cash by courier | Accepted: DOS-88 throughout; DOS-89, Ground, and Glitch's line 1 ("by courier"). |
| Gate 8, 932 | DOS-88: the nickname; Romeo after Dre; per diems in envelopes on the day; the garage with Dre's room over it | Accepted: DOS-88, Culture, Ground and Outcome. |
| Gate 8, 933 | DOS-89: the back office and the lawyer who reads the clause; the call sheet; per diems stopped on "out"; flowers and an invoice for the laminate on /N "paid"; nobody below Shep is told; the tribute single | Accepted: DOS-89, Mulready (new), the call sheet (Agenda; DOS-88), Outcome /D and /N, rule 5, SA-07.S1 (Shep's line 4). |
| Gate 8, 2085 | Teague's words: "crackers", "the paisas", "Pearl Harbor", "the sissies on PC"; never the woods' word for his tier (Gate 10, DOS-91) | Accepted: DOS-91, Teague's swearing and prejudice, and his line 3. |
| Gate 8, 2142 | The tier board: A the woods, B the paisas, C "long-stay"; she lets the woods' word stand and keeps it out of her memos (Gate 10, DOS-91) | Accepted: DOS-91, header, rule 4, Haverly's prejudice and her line 2. |
| Gate 8, 2211 | Entry 23: the woods' own voices are DOS-91's | Answered: Coker, with every place listed in section (c). The call stays Rachel's. |
| Gate 8, 2273 and 2284 | The label's defence is that the plaintiff is dead; its counsel at M-C2-11.C1 (Gate 10, DOS-89) | Accepted: Mulready, the motion to recuse and his line 3 (DOS-49, lines 1 and 4). |
| Gate 8, 2285 | The tiers' own words (SL-15), which DOS-35 and DOS-50 report and do not speak (Gate 10, DOS-91) | Accepted: Coker's four lines; SATIRE_ROWS, SL-15. |
| Gate 8, 2451 and 2619 | Rourke learns the survivor is alive from the Annex's incident report on the breakout, the Annex being the federal wing; whether the report leaves the Annex is DOS-50's or Gate 10's to rule | Ruled yes: DOS-91, Agenda (a proposal), Haverly's line 3 ("copy the Bureau; the federal wing has to"), Where it appears (SF-16). |
| Gate 9, 278 and 290 | "Your bond back" means the plant's pledge out of the bank's hands before "Disposal by sale"; the bank's refrigerated truck comes at midnight with BlackStone guards for "one lot" | Agreed with: DOS-90, Agenda and Where it appears (T-RU-CO1, T-RU-CO2.S1). |
| Gate 9, 682 | BlackStone forecloses on the frozen houses' pledges in Clean Bay (Gate 10, DOS-61) | Agreed with: DOS-90 holds the pledges, and BlackStone carries for it. |
| Gate 9, 967 | The label's word for the Crown: "a supplier who thinks it is a partner" (SL-16) | Agreed with: DOS-89, Resources, Politics. |

### (b2) Choices canon left open, decided here under D-89

1. Bates Corporate Security's commander is Dagmar Holm, "the Handler", Director of Field Uptime (DOS-87; the group brief asked for a name).
2. The label stays "the label": canon names it nowhere (DOS-89, header).
3. Why the label's numbers stop on Clean Bay's morning (M-C3-04 gives only that they stop): at six that morning First Fortuna Trust freezes every account that has carried the houses' money, the label's promotion accounts among them, and a play costs money (DOS-89; DOS-90).
4. What the crew does in Clean Bay: the call sheet calls in every advance the label paid in the Hood, in cash, before BlackStone forecloses on the same debtors (DOS-88; DOS-89).
5. Who else speaks for the bank: Winifred Hobday, its hall supervisor (DOS-90; the group brief asked).
6. Who the label's lawyer is: Crispin Mulready, its counsel, the lawyer that I-070, DOS-19 and DOS-49 leave unnamed (DOS-89).
7. Who speaks for the woods: Verlin Coker, "Paperwork" (DOS-91; entry 23; the Gate 8 record, line 2285).
8. That the Annex's report on the breakout reaches the Bureau (DOS-91; the Gate 8 record, line 2619).
9. That the bank opens on the first morning of Era 2 and pays every balance as it stands, in order, by ticket; the spine gives only Dulce's balance (DOS-90).

### (b3) Every fact the dossiers add, by dossier, with the gate that owns it

**DOS-87 Bates Corporate Security** (owning gates: 41 for M-C2-08, 73 for M-C3-05, 83 for M-C3-13 and TX-16, 92 for TX-08, 93 for TX-09).

1. Dagmar Holm, "the Handler", Director of Field Uptime: fifty-seven; twenty-five years a K-9 handler for the F.B.P.D. (section g); her last dog, Juno, would not release and was put down; she wrote the robots' hold and Bates struck the release she designed; her look, voice, swearing and prejudice; her eight lines; she lives on every route and runs citywide coverage from the gatehouse in Era 2, still outside the dome; no PG-07 part. Gates 41, 73, 83, 93.
2. The units' recorded announcements are her voice reading Bates's script. Gate 93 (TX-09.L38).
3. Size: 96 robot dogs and 410 HK-9s kept by 22 people (Holm, nineteen technicians on three shifts, two dispatchers). Gate 73.
4. Its seat: the gatehouse in the charging yard outside the Terrarium's east airlock. Gate 73.
5. Its people are billed to Bates on the hardware maintenance contract, like the chargers, so none of them is staff. Gates 73, 93; TX-14 gives it as the street's.
6. Its rules: units act on the property line, never on sides; a dog holds until a technician at the gatehouse enters the release code; every trespass is logged, timed and billed; a technician who lets a charge fall below twenty per cent is billed the recharge; nobody yells at a dog, and Bates logs her "good dog" as a non-standard command. Gate 73.
7. The three plans (Essential, Family, Humanitarian), coverage only where drones dock and dogs charge (the Cliffs and New Downtown), and page nine's exclusions (acts of government, of lenders and of God), so a subscriber's dog watches BlackStone chain his gate. Gates 73 (M-C3-05.S1), 92 (TX-08.L3).
8. Dress and places: grey coveralls badged SUPPORT; numbered dogs; patrol maps that skip the door marked "13", which the technicians call "the closet"; the warm chair; the bug report. Gate 73.
9. The objective "Reach the gate" between M-C3-05.S2 and C1: three announced zones; the drones' floodlight marks him for BlackStone, and a BlackStone man who follows him over the wire is held; a third of the drones dock to charge every six minutes; taken by BlackStone or held thirty seconds is a fail, with its TX-12 line and a rewind to the objective's checkpoint; skip after three fails ("he came by the road"); a LOCAL value (by the verge or by the road) read by C1's first row. Gate 73.
10. In Era 1 the HK-9s fly the stun fit only (the roster's taser variant, named by its kind: DOC-04 19.5, ED-044); the hunter fit stays racked at the roof dock. Gates 41, 73.
11. At M-C2-08.S2 six drones launch from the pavilion's roof dock, log and follow the rig to the line, and come home (Holm's line 7). Gate 41.
12. Dog thirty-one at M-C3-05.S2: it holds a breacher at the east fence, runs down to fourteen per cent and is reported down (Holm's lines 1, 2 and 8; Bates's line 4). Gate 73.
13. Dennis leaves through Holm's yard, the last of the staff out before the dome seals. Gate 73.
14. Bates's four new lines: page nine at the gate speaker (M-C3-05.S1); "outside the dome" and "Which goddamn technician" on the line to the gatehouse (S2); "a census" on the city news in Clean Bay's first week (TX-08.L2). Gates 73, 92.
15. A Chinatown clone of an HK-9 netted over the plaza (Holm's line 4), from DOS-05's "cloned the HK-9 in eleven days". Gate 93.
16. Forty BlackStone men on the Cliffs road during the standstill, and their sergeant (Holm's lines 2 and 3). Gate 73; section (g).
17. Holm's line 6 at the first hour of Era 2 (TX-16.L2). Gate 83.

**DOS-88 Dre's old-label crew** (owning gates: 23, 41, 57, 72, 73, 83, 84, 93, 94).

1. "Artist Services" on the label's call sheets. Gate 72.
2. Nine men, two trucks and the van (the van is DOS-25's, line 1): three who worked the label's tours in the nineties, four hired since, Dre and Romeo; the crew stands lowest in the label's building, below the interns. Gate 72.
3. Its rules: call time is call time; nobody gets hurt (Dre's rule, against the label's "recoup"); each man's per diem envelope in Dre's hand; nobody leaves before load-out; the crew never sees the show. Gate 72.
4. Stage blacks with gloves and a roll of gaffer tape on every belt; in by the label's loading dock, never the lobby; the garage wall of call sheets since 1999; the trucks in the label's old tour livery, the tour's name painted out and showing through in rain; "You get your own case"; "We don't hurt anyone. We load out." Gate 72 (the trucks' roster IDs are Gate 72's).
5. Clean Bay's call sheet: every advance the label paid in the Hood called in, in cash, before BlackStone forecloses on the same debtors. Gates 72, 73.
6. The crew loads out ahead of the bailiffs on the first street foreclosed (M-C3-04.S2; /D, /R, and /N on "stayed"). Gate 73.
7. P-07.S1, "The collection": the stops (the promoter's office, a studio on Ninth Street in the Hood, a hall); the call times on the sheet taped to a truck's dash; load-in, the set and load-out; seven roadies with tools and a pistol in each cab, and Romeo with the seven iron; the fails (hurting Dre; the trucks reaching the label's dock with the cases; the survivor dead or taken); a checkpoint at each stop; after three fails at one stop, skip-ahead to the next checkpoint (the next stop, or C1 from the hall), with the skip value "he took that stop's cases at load-out"; S1 sets nothing. Gate 72.
8. A BlackStone bailiff at the hall to foreclose on the same debtor (Romeo's line 2). Gate 72; section (g).
9. On /N "out" the crew works P-07 under Romeo; on "paid", on every route, Romeo runs the crew after Dre, per diems on the day (the Gate 8 record, line 801). Gate 72.
10. In Era 2 the three tour men go with Dre: to his hall on "out" (END-EP.L12), and to the dock of the real room on /N "out" (END-N.S1). Gates 83, 84.
11. Dre's six and Romeo's four new lines, at the tags given: Gate 57 (M-C3-02), 72 (P-07), 73 (M-C3-04.S2), 93 (TX-09.L39, the Little Italy wedding hall's dock in Chapter 2).

**DOS-89 The label** (owning gates: 19, 23, 41, 43, 44, 72, 73, 75, 83, 84, 92).

1. Its size: a back office of three under its counsel; about thirty on promotion and development; unpaid interns from the Cliffs as policy (bible 4.2, row 040, gives one); six guards for its flagship. Gates 19, 44.
2. Crispin Mulready, its counsel: sixty, a brown three-piece suit, the schedule in a blue folder he never opens in front of the person it concerns; he enters Dre's week (M-C1N-25.S2), is one of the men sent down to the lobby (M-C1N-02.S2), reads the clause (M-C2-09.S1), moves the Peninsula's court to recuse itself with his junior beside him (M-C2-11.C1), and is the lawyer Shep tells "Don't tell me how." on "paid"; his voice, swearing (in elevators, alone with his junior) and prejudice (the short form and the long form); his four lines. Gates 19, 23, 41, 43, 72.
3. Rule 3's order, "royalties first and fingers last". Gates 41, 72.
4. Why the numbers stop (section b2, item 3), and that its promotion accounts are at First Fortuna Trust. Gates 73, 74.
5. Its cash recoupment after the freeze, through P-07. Gates 72, 73.
6. The cease-and-desist on Glitch's own voice, from the label's counsel (SF-20.S1; Glitch's line 4). Gate 75.
7. SA-07.C1 as play (DOS-19 proposes the statement; the play is new): the bus phone; the merch guy's answers at Shep's pauses; flattery draws the catalog back "on sale as soon as the estate's lawyer goes quiet", correction draws the slower explanation, "ninety-seven" draws the swear and an early hang-up; nothing fails; it restarts at its last RESUME row; no CH; the arc sheet records what Shep let slip. Gate 44.
8. The statement read from the stage before the encore each night, and the tribute single's spoken outro (Shep's line 4). Gate 44.
9. Shep's six and Glitch's four new lines, at the tags given: Gate 19 (TX-17.L2), 23 (M-C1N-13.C1), 44 (SA-07), 73 (M-C3-04.S3), 75 (SF-20), 92 (TX-07.L2, the "hobbyists" item in M-C3-04's week).
10. The books at half speed (Glitch's line 1): the second quarter, the Hood's corners by courier, four hundred and twelve thousand in, two hundred million plays out, the coach at four hundred an hour recouped from the artist, initialled S. L. Gate 19 (TX-17).
11. In Era 2 the label's floors in New Downtown go dark. Gates 83, 84.

**DOS-90 First Fortuna Trust** (owning gates: 12, 31, 44, 57, 73, 74, 83, 84, 93, 94).

1. The head office's floors: the banking hall, the stair desk with the visitors' book on the mezzanine, the officers' floors with Paloma's desk and Thayer's office (DOS-11's proposal, which DOC-04 23.5 allows). Gate 74.
2. Rule 5: nobody goes above the hall without signing the visitors' book, and each name is read into the house phone to the floor it is going to. Gate 74.
3. Winifred Hobday, hall supervisor: sixty-one, thirty-eight years at the bank; the line, the book and the house phone; her voice, swearing (at line-cutters only), prejudice by handwriting and distrust of the side door; her four lines. Gates 74, 84.
4. The freeze at six on Clean Bay's first morning, the label's promotion accounts among those frozen. Gate 73.
5. Clean Bay's notices are the bank's paper, served by BlackStone under the Mayor's order (TX-21.L11). Gate 73.
6. The run on its hall is met with numbered tickets, while its officers' clients use the side door. Gates 73, 74.
7. A new teller's first week at Thayer's first window, where he learns the flick; a teller rises by never missing a number; an officer who talks about a client does not stay; the bank punishes nobody else and closes an account. Gate 74 (and Gate 84 for the flick at END-D).
8. The objective "Take a number" before M-C3-06.C1: the ticket, the board and six windows, of which only window four sends a client up; buying an earlier ticket, a bench, a leaflet, a taller man; the hall guards in grey with radios and holstered pistols, walking the rope line with Clean Bay's notice; a recognition bar that is the mission's own; a full bar a report, and BlackStone at the doors after a delay; the fails (taken alive; a weapon drawn or a blow struck, which drops the counter shutters); a rewind to the hall's doors; skip to window four with a pass slip after three fails; no CH; C1 reads the signature in the book. Gate 74.
9. Teller Day as play: a wait, then talk; nothing fails; walking away ends it and it restarts at its last RESUME row; it ends in "Next."; no CH. Owner: Gate 12 (SA-09), or the gate that gives Teller Day a part (the Gate 6 record, proposal 3).
10. Thayer's six new lines and Paloma's four, at the tags given: Gates 73 (M-C3-04.S1; TX-11.L2), 74 (M-C3-06), 94 (PG-07.C1), 31 and 93 (TX-10), and Teller Day's gate.
11. Mrs. Truesdale, a depositor from Ward Nine in Teller Day's line (Thayer's line 5). Teller Day's gate.
12. Paloma refuses a seventh window (her line 2). Gate 74.
13. On the first morning of Era 2 the hall opens and pays every balance as it stands, in order, by ticket, the card machines dead since midnight (Hobday's line 4). Gate 84 (M-C3-14.S1).
14. FS-15.C1's deposition sits in the bank's conference room, in the lunch recess (DOS-79's proposal, taken up at the author's check at group 5's request). Gate 90.
15. The bank holds no account of Troop 66's, so its freeze finds none of the troop's cash (DOS-86, rule 7, a proposal, taken up at the author's check at group 7's request). Gates 73, 90.

**DOS-91 The Annex** (owning gates: 55, 56, 58, 83, 88, 94).

1. 412 beds, full every night of Haverly's eleven years; a contract guard force of about sixty on four shifts. Gates 55, 56.
2. Its places: the laundry dock and the ferry slip, the sea gate, the property window, the infirmary, the yard, the chow hall with the woods' tables at its east end. Gates 55, 56.
3. Four counts a day, at six, noon, five and ten, under the count light. Gates 55, 56.
4. The yard's paperwork rule: a new man shows his charge sheet before the woods let him sit. Gates 55, 56.
5. Guards rise by shifts worked and beds counted. Gate 56.
6. "Count time", the counts as the breakout's clock: the ten o'clock count by flashlight through the door slot, which a rolled blanket passes; the standing counts at noon and five; the warden's tally counter; Teague sells which guard counts slow and which puts the light in every face; a cut in the power blinds the count light; the infirmary's form takes one-forty off the count as "vacant, deceased"; the riot suspends the counts; the laundry truck rolls only after the noon count; a count one short locks the block down; a guard who finds him off the block is a fail; the rewind keeps every finished setup step; skip after three fails. Gates 55, 56.
7. The routes read by the Annex rule each turns. Gates 55, 56.
8. One incident report on the departure, with the intake photograph and no name, copied to the Bureau. Gates 55 (M-C3-01.S1), 88 (SF-16).
9. Haverly's six new lines: no lawyers on a no-paper stay (M-C3-22.C1); the courts' bus on Monday, thirty for C (C3); the incident report (M-C3-01.S1, on every route but the faked death, where Teague is left); the wall billed to the bank (M-C3-21.S1); the four minutes billed at the full night (M-C3-20.S1); the camera-four guard's claim (M-C3-17.S1). The last three are heard on the island's address system (DOS-50, Where she appears, item 5). Gates 55, 56.
10. Teague's four new lines, with their prices and his book and page references: the laundry driver owes eleven thousand on the mainland, and the dock guards owe the same people; the infirmary's rule for two dollars; the riot free for Dulce; the guard on the ten o'clock count who shorted him a carton in March. Gates 55, 56.
11. Verlin Coker, "Paperwork", shot-caller of the woods: fifty-two, two armed robberies and a guard's jaw, eighteen years on the island; his voice, swearing and prejudice; his four lines; two of the woods buried in real boxes on Dulce's money; in the riot the woods hold the laundry dock and leave the chow hall to the paisas, and nobody touches a guard. Gates 55, 56.

The group files add no fact of their own. TX-14's lines each cite their source, and the dossiers' proposals they rest on are marked there. SATIRE_ROWS, CONTRIBUTIONS_AND_MECHANICS and REL_EDGES restate the dossiers.

## (c) The author's limit, lines hesitated over, and the review log

### Places under the author's limit (entry 20)

The anti-gay slur that begins with f is called for nowhere in group 3. The n-word is called for in one mouth: Verlin Coker's, as the woods' word for the Black tier (SL-15, ledger line 43; entry 23). Every place is written complete with **"toads"**, the yard's word that a woods shot-caller reaches for next, in its place. It is not "coons", the stand-in of entries 22 and 30 and of DOS-16, because that is the street's word and Coker's is the yard's; the Gate 9 record likewise kept "coons" from a speaker it did not fit (line 884).

1. DOS-91, Coker's "Prejudice and distrust" (file line 113): the Black tier as "toads".
2. The same paragraph: C-Note (/N) as "a toad with a radio voice and no paperwork".
3. DOS-91, Coker's sample line 1 (M-C3-15.S1 /R; file line 115): "the toads won't have him".
4. DOS-91, Coker's sample line 2 (M-C3-16.C1 /N, /R; file line 116): "the old toad with the books", of Teague.
5. DOS-91, Outcome /N, Stance (file line 157): "To Coker he is a toad with a radio voice and no paperwork."
6. REL_EDGES (file line 44) quotes place 4.
7. SATIRE_ROWS, the SL-15 row (file line 49), names the word and the stand-in.

Not places under the limit: Teague never says the woods' word for his tier (DOS-35; the Gate 8 record, line 2085); Haverly lets it stand and keeps it out of her memos (DOS-50, sample line 3); Coker's "punks" for the men on PC is the yard's word and his own; Shep's code ("neighborhood", "you people", "the boy") is his card's, "he has never said the word he means" (DOS-19); Holm's "a Black man" (her line 6) is a patrol cop's description, in her own words.

### Lines hesitated over

Each is written as it should be (D-58) and listed here for Rachel.

1. Coker, line 1: "No paperwork, no tier, and a Jap. The beaners won't have him, the toads won't have him, and I'll be fucked if we will. Somebody'll open him up by Friday." Three slurs and a threat on a lead in one breath.
2. Coker, line 4: "Let the beaners have the chow hall; they'll die for a chow hall."
3. Haverly, line 2: the courts' bus on Monday, "thirty for C, as usual. Long-stay always arrives by the busload", race as revenue in a memo's voice.
4. Holm, line 6: "A Black man runs, a white man argues, and she bit them both, which made her the only fair cop on the job."
5. Holm, line 4: "Chinatown eats what it can't train."
6. Thayer, line 5: "Ward Nine has always preferred cash", to a depositor in a queue, race and class in the bank's code.
7. Mulready, line 2: the short form for "every act from the Hood", the long form "for white acts from the Cliffs, whose fathers read".
8. Lil Glitch, line 3: "Chopsticks" and "made in Japan", to Ryo, who was born in Fortuna Bay (the Gate 7 record, line 388).
9. Romeo, line 3: a Russian partner who will "break a finger for the trouble of being asked".
10. Dre, line 4: the Italian halls, "because the families that built them never carried a thing in themselves".
11. Bates, line 3: "A dog there logs four hundred trespass events a night, and every one of them lives there. That isn't a security product. That's a census."
12. Paloma, line 2, and Hobday, lines 2 and 3: the bank's sorting of the Italians, the Russians and the Hood; "A Hood hand: signs like he's leaving"; "Little Okinawa prints its name on everything it owns".
13. Shep, line 2: "They come from a very good neighborhood."

### Review log entries that touch these factions

| Entry | What it logs | How the dossiers answer it |
| --- | --- | --- |
| 4 | Gate 75's acceptance, "a child is never endangered for effect or shown harmed" (Open) | Gate 75 is SF-20's gate. DOS-89 puts no child in SF-20, and nothing in group 3 endangers Mani. The wording stays Rachel's call. |
| 5 | Gates 8, 19 and 44: Mani as a person, calling bluffs, never cheap feeling (Open) | Mulready's line 4 is the label's counsel undone by her question in the lobby (I-150): she is the one who writes down what he said. No line uses her for feeling. Stays Rachel's. |
| 11 | Gate 75: "Lil Glitch's story in SF-20 is funny and fair" (Open) | DOS-89 does not guard him: SL-54 roasts the boy as much as the suits (his clout, his contempt for his elders, "Chopsticks", "twelve white men in quarter-zips"), and the cease-and-desist is the label's. Stays Rachel's. |
| 12 | Gate 74: "Paloma's last conversation with her father lands without a joke" (Open) | DOS-90 puts the bank's roast in its hall (the tickets, Hobday's rope, the hold music) and adds no line to M-C3-06.C2; Paloma's new lines at C1 are the bank's procedure. Stays Rachel's. |
| 16 | Gate 16: "Paloma is right from where she stands"; no line in her scene undercut by a joke (Open) | DOS-90 adds nothing to M-C1D-15. TX-14's bank biography unlocks there and quotes rows 080 and 310 as she says them. Stays Rachel's. |
| 20 | The author's limit | Answered above: seven places, one word, "toads". |
| 21, 24 (with 45) | C-Note's "that boy" for Glitch (bible 4.2, row 530; sorting line 19); Gate 7 answered that "boy" is his own word (Open) | Group 3 writes no line of C-Note's. Shep's "the boy" is his card's code (DOS-19), and DOS-89 agrees with entry 45. The calls stay Rachel's. |
| 23 | SL-15: the woods' word for the Black tier; the yard's voice sheets say who uses it, and each script line gets its own entry (Open) | Coker uses it; Teague never says it; Haverly lets it stand. Each place is listed above. Rachel's to decide. |
| 27 | DOS-05: Bates's orientation bullet, the only explicit exemption (Open) | DOS-87 keeps Bates's card as it stands and gives him no line on it. Stays Rachel's. |
| 30 | DOS-07, line 31: C-Note calls the Crown's council "old coons doing a label man's voice for a bank" | Touches the label and the bank only as C-Note's words about the council; DOS-89 and DOS-90 change nothing in it. |
| 55 | Gate 8, group B's lines (Shep, Glitch, Dre, Romeo, Mani) | DOS-88 and DOS-89 keep every card line and rule, and their new lines use the same registers (Shep in code; Glitch's "Chopsticks"; Romeo's courtesy and "I've read"). Stays Rachel's. |
| 58 | Gate 8, group E's lines (Teague's colour lines; Haverly's "gentlemen who prefer gentlemen" at one and a half) | DOS-91 keeps both (Teague's words; Culture, rule 5) and adds Coker. Stays Rachel's. |
| 60 | Canon names kept until Rachel rules, BlackStone and the Peninsula Club among them | Group 3 uses both names as canon keeps them. |

## (d) Contradictions and gaps in canon, and how they were handled

1. **The federal wing.** The spine makes the Annex "the federal wing of the Supermax" (`story_spine_draft6_S6_4_rev84.md`, line 110) and puts Teague "across the block" from the survivor's cell (line 114). SL-15 says "the federal wing calls the rest of the island general population" (`doc05_satire_ledger_rev99.md`, line 43), and SL-57 (line 121) with DOS-35 (`gate8_dossiers/DOS-35_Alvin_Teague.md`, line 55) has the yard call the federal wing "men with nicer cells", as if the yard and Teague stood outside it. *Handled:* DOS-91 follows the spine and the cards: the block, the yard, the tiers and Teague's cell are the Annex's. No line in group 3 uses "general population" or "nicer cells", and SATIRE_ROWS keeps both rows' revision-99 wording. For Gates 55 and 56, or the ledger's owner, to settle.
2. **The length of the stay.** At the naming, Maturity Day is "in three weeks" (spine, line 110); after the breakout it is still "three weeks off" (line 122); and Chapter 3 opens in the cell on Clean Bay's first morning (line 114). Canon gives the stay no length, and the two "three weeks" leave almost none. *Handled:* DOS-91 gives the stay no length: the contract was to hold him until Maturity Day.
3. **Clean Bay's morning and the mission order.** M-C3-15 (`inventory_v2_16_rev346.md`, line 379) is Chapter 3's first mission, and in it Clean Bay "began this morning"; M-C3-04 (line 390) is its twelfth, and plays the announcement and the label's numbers stopping "the same morning". *Handled:* the dossiers date the freeze, the numbers and the first foreclosures by Clean Bay's morning and never by the order the player meets them.
4. **One-forty's tier.** The cell is across the block from Teague (spine, line 114), whom the Gate 8 record puts on tier C (line 2085); DOS-50 gives Ryo no tier (`gate8_dossiers/DOS-50_Marjorie_Haverly.md`, line 52) and gives Dulce and C-Note none. A tier for Dulce would name his colour and point to a nation (ruling 20). *Handled:* DOS-91 places Dulce on no tier in any line and gives one-forty no tier.
5. **"Toads" and the GDD's toads.** GDD-A has the Teenage Mutant Toads (`gdd_A_43pages.txt`, line 429; GDD-B line 423), which DOC-04 19.4 keeps as an Era 2 rumour (`doc04_narrative_rules_rev230.md`, line 715, row 61). Coker's stand-in word is "toads". *Handled:* kept, because it is the word he would reach for next; the GDD's toads are only ever a rumour of Era 2, and Coker speaks only in the Annex in Era 1. If Rachel writes the first word in herself, the overlap goes.
6. **C-Note's masters after his death.** The transfer is signed at M-C2-13.C2, to be dated on the day he stands up (DOS-01); no file says who holds the masters after he dies on /D and /R (the Gate 8 record, line 869). *Handled:* DOS-89 says it is not decided there, and take nine is no label's (DOS-17, Where 15).
7. **I-082's two fixes disagree** (`ideas_and_critics_votes_ledger_rev540.md`, line 306): one critic has Yesi con "a crew, not the Crown", because the Annex is the one building no house can reach; another has her con "a Crown captain, not the council". *Handled:* DOS-91 names no house in the help outside on /N ("Roz, Josie Nine and Yesi, by water"); whom Yesi cons is Gate 56's.
8. **Teller Day has no part.** I-019 is adopted at "Chapter 3 open phase; SA-09; TX-11" (ledger, line 25), and the inventory gives it no ID (the Gate 6 record, proposal 3, and section (d), item 4). *Handled:* DOS-90 writes "Teller Day (I-019; no part)" in its mechanic and its line tags.
9. **No name and no faction row.** Canon calls the label only "the label" (inventory, line 1518; spine §2; bible 4.2), and the baseline gives First Fortuna Trust no F- row (SL-09 cites spine §1). *Handled:* DOS-89 keeps "the label" ((b2), item 2); DOS-90's header says the bank has no F- row.
10. **The bank goes down, then pays.** "The city's only lender went down with the Reserve" (spine, line 142), yet on the first morning of Era 2 Paloma pays Dulce the account that names him (line 144). *Handled:* DOS-90 reads "went down" as the city's lender gone (nobody buys its paper after midnight: M-C3-13.S4; I-141), while its hall opens and pays every balance as it stands ((b2), item 9).
11. **"None of them has a release date"** (spine, line 114; inventory, line 379) against the digger, whose sentence "ended the same spring" eleven years ago (I-071; ledger, line 77). *Handled:* DOS-91, Who they are: the courts' dates pass unread, and the men with no charge and no name have none.
12. **Sorting line 11 and DOS-11.** The bible's sorting line 11 has Paloma say "The bank doesn't have fathers" (`doc05_tone_and_voice_bible_rev153.md`, line 596); DOS-11 says she never says "father" (`gate8_dossiers/DOS-11_Paloma.md`, line 35). The Gate 8 record reads the card as agreeing (line 625), and the sealed key decides whether the line is ours. *Handled:* DOS-90 keeps the card's rule and gives her no such word.
13. **The Gate 6 record asks Gate 10 to enter the Regulator's words in SL-10** (line 220), and the group brief keeps the Bond's offices apart from the bank. *Handled:* no SL-10 row here ((b1)).

## (e) Counts

**Sample lines, new in these dossiers:**

| Dossier | Speaker | Lines |
| --- | --- | --- |
| DOS-87 | Dagmar Holm, leader (no card) | 8 |
| DOS-87 | Gill Bates (DOS-05) | 4 |
| DOS-88 | Deandre "Dre" Haskins (DOS-18), leader | 6 |
| DOS-88 | Lucien "Romeo" Dupree (DOS-25) | 4 |
| DOS-89 | Shep Lerner (DOS-19), leader | 6 |
| DOS-89 | Lil Glitch (DOS-20) | 4 |
| DOS-89 | Crispin Mulready (new) | 4 |
| DOS-90 | Conrad Thayer (DOS-01), leader | 6 |
| DOS-90 | Paloma (DOS-11) | 4 |
| DOS-90 | Winifred Hobday (new) | 4 |
| DOS-91 | Marjorie Haverly (DOS-50), leader | 6 |
| DOS-91 | Professor Alvin Teague (DOS-35) | 4 |
| DOS-91 | Verlin Coker (new) | 4 |
| **Group** | 13 speakers | **64** |

By dossier: DOS-87 12, DOS-88 10, DOS-89 14, DOS-90 14, DOS-91 14.

**Menu biographies:** five, four lines each. Lines written in both tenses: none. Budgets: Bates Corporate Security 4, Dre's old-label crew 4, the label 4, First Fortuna Trust 4, the Annex 4. **Group total: 20.** TX-14 stays at 368 lines.

**Word counts** (`tools/wc.py`: every whitespace-separated token with a letter or digit): see the table at the end of these notes, measured on the final files.

**The other files:** SATIRE_ROWS, seven rows (SL-20, SL-39, SL-16, SL-54, SL-09, SL-15, SL-57) and the three tests; CONTRIBUTIONS_AND_MECHANICS, five rows in table (a) and six in table (b); REL_EDGES, 43 edges.

## (f) Names

Every name below was searched as a whole word, in any case, in every `.md` and `.txt` file of the input folder (`tools/names.py`), and against the real people and famous fictional characters I know of. None points to a country in a way that touches Dulce (ruling 20).

| Name | Who | What the search found |
| --- | --- | --- |
| Dagmar Holm, "the Handler" | Bates Corporate Security's Director of Field Uptime (DOS-87) | "Dagmar" 0, "Holm" 0, "Handler" 0 |
| Juno | Holm's last police dog, in her backstory only | "Juno" 0 |
| Crispin Mulready | The label's counsel (DOS-89) | "Crispin" 0, "Mulready" 0 |
| Winifred Hobday | First Fortuna Trust's hall supervisor (DOS-90) | "Winifred" 0, "Hobday" 0 |
| Mrs. Truesdale | A depositor from Ward Nine, in Thayer's line 5 | "Truesdale" 0 |
| Verlin Coker, "Paperwork" | The woods' shot-caller (DOS-91) | "Verlin" 0, "Coker" 0; "Paperwork" 48, all the common noun (for example the spine's "the joke is the paperwork", line 140), none a name. The first name was Arliss until this run: "Arliss" has 0 hits, but Arliss Coates is a character in *Old Yeller*, so it was changed |
| Essential, Family, Humanitarian | Bates's three plans (DOS-87) | "Humanitarian" 8, the GDD's word for Gill Bates (GDD-A, line 925), which his top plan takes as its name |
| "Artist Services" | The crew's name on the label's call sheets (DOS-88) | 0 |
| Ninth Street | The street of the studio at P-07.S1, in the Hood | 6, all the Hood's Ninth Street in DOS-51's past (the Gate 8 record, line 2154): the same street, used again |
| "Headcount" | The block's name for Haverly | Canon (the Gate 8 record, line 2140; Gate 8's TX-14, line 533), kept |

## (g) Facts about other groups' factions, and facts needed from them

**Group 1.**

- **BlackStone Asset Group (DOS-61), from canon:** it serves Clean Bay with the Mayor's police in front (spine §4; M-C3-04); its bailiff serves Bates at the Terrarium's gate and reads the order to the gate camera (DOS-05, lines 7, 8; M-C3-05.S1); it holds the Cliffs road under orders to take the survivor alive, and its commander on the road is DOS-36 (DOC-04 17; DOS-05, line 10; the Gate 8 record, line 2098); two breaches are held, the airlock jams with its charge on the frame, and its bailiffs are stopped in front of forty cameras (DOS-05, lines 10, 11, 14; M-C3-05.S2); it comes through the wall at M-C3-02 on /N (DOS-18; DOS-25); its foreclosure team answers a report after a delay (DOC-04 17, step 3); it is Thayer's staff (DOS-01); its appraisers tag the Bratva's cold rooms and guard the bank's truck (DOS-54; the Gate 9 record, line 290); it walks off the job unpaid at midnight (spine §4, The ending; M-C3-13.S4).
- **BlackStone, new in group 3, which no mechanic depends on:** about forty men on the Cliffs road during the standstill, and a sergeant (Holm's lines 2 and 3); a bailiff at a debtor's hall during P-07.S1 (Romeo's line 2; Romeo's "paid by the hour" is what he "has read"); its trucks on the first street foreclosed at M-C3-04.S2, with the crew loading out ahead of them (DOS-18's placement); that the notices it serves are the bank's paper (DOS-90; TX-21.L11). Owner: DOS-61. If it rules otherwise, only those details change.
- **The Cártel del Eclipse (DOS-60), from canon:** the Purge's one house, whose convoys and submarines Thayer buys with a promise the bank's page makes empty (spine §4; DOS-01, line 18; P-01; M-C3-07; M-C3-09); Ambrose has never read the page (spine §4; I-188's fix); the receipt (M-C3-02.C3 /D); the call from the vault deck (M-C3-12.S5; I-026); the account in Dulce's name with Paloma as next of kin (spine §1; bible 4.3, rows 180 and 270). Nothing new. **At group 1's request** (`h1/draft/HELPER_NOTES.md`, lines 335 and 360): where the page is kept, the phone menu and hold music, Paloma's desk on Maturity Day by CH-23 and Ambrose's call, as DOS-60 states them (`h1/draft/DOS-60_Cartel_del_Eclipse.md`, lines 37, 95, 220 to 236): DOS-90, Where it appears (TX-10; M-C3-12.S5), Relationships and Outcome, whose "aboard" on /N now has Ambrose die on hold, as DOS-10 does (lines 135 and 143).
- **The Stein Island garrison (DOS-63), from canon:** Stein Island is larger than the ship, built to be held, with an airstrip, a missile battery, a contractor garrison and guest villas, and every vice is itemised and invoiced (spine §4; I-028); the landing is M-C3-11; the archive is there (M-C3-12). DOS-91 names it only as the nearest faction and leaves its outcome to DOS-63. **At group 1's request** (`h1/draft/HELPER_NOTES.md`, lines 337 and 359): the label's executives brag of the island's invitation, and Shep filled in the eleven-page form and was never flown (spine §4; DOS-19, sample line 3): DOS-89, For, Resources and Where it appears, item 4.
- **The ship's company (DOS-62):** nothing stated; Thayer lives aboard (the Gate 6 record, line 171).

**Group 2.**

- **The F.B.P.D. (DOS-64), new in group 3:** Holm worked twenty-five years as an F.B.P.D. K-9 handler, and the department put down her last dog, Juno, for not releasing (DOS-87, Who and Wound; her lines 6 and 7). No canon file gives the F.B.P.D. a dog unit. **Needed from DOS-64:** whether it keeps, or kept, one. Group 2's draft answers it: a K-9 unit whose handlers work the Hood (`h2/draft/DOS-64_FBPD_and_Loose_Cannon_Precinct.md`, line 8). That line still gives Holm twenty-two years, which this check made twenty-five (L-202; phase A, DOS-87 change 6), so DOS-64's figure must follow. Only Holm's backstory and those two lines depend on it; the division's agenda, rules, contribution, mechanic and outcome do not. From canon: Bates never calls the police (DOS-05, line 2).
- **The F.B.P.D. (DOS-64), from canon, at group 2's request:** at M-C2-17.S2 the Mayor's police carry the witness off the Banker's ship to the Annex with no charge and no name, and the Annex books him under a number (spine §3; DOS-03, line 10; I-144): DOS-91, Agenda and Relationships, and REL_EDGES.
- **The Boomers, Antifun, the White Hoods, the Cave Emirate:** nothing stated.

**Group 4.** The G-Mafia, the Sneakerheads, the Black Cats, the Chosen Ones: nothing stated.

**Group 5.**

- **The Peninsula Club (DOS-73), from canon:** its court overrules the label's defence that the plaintiff is dead, denies the motion to recuse and sends the label's two lawyers down the stairs (M-C2-11.C1; DOS-49, lines 1, 2 and 4; the Gate 8 map, line 385).
- **The Billionaire Apex Club and the Cliffs (DOS-79), from canon:** the Cliffs are foreclosed in Clean Bay's second week (spine §4; M-C3-05); the bank's Cliffs clients fly the product home in their own jets and ask whether the jet is deductible (bible 4.3, row 640); the Cliffs' laser perimeters are Era 2 (DOC-04 19.4; PG-03.L3). **New, about Cliffs residents and not the Club:** a neighbour of Bates's on the Family plan (Bates's line 1); a man from the Cliffs who walks past the rope to window one, and the Cliffs sending their drivers to queue (Hobday's line 1 and her prejudice). No Club member is named. **At group 5's request:** a member's deposition sits in the bank's conference room at FS-15.C1 (DOS-79, a proposal; inventory checks, line 507): DOS-90, Relationships and Where it appears, and REL_EDGES.
- **2 Fast 2 Familia, the Iron Hogs MC, the Trailer Park:** nothing stated.

**Group 6.** Nothing stated.

**Group 7.** The Purse-Head Moms and Las Tóxicas: nothing stated. Troop 66 (DOS-86), at group 7's request: the bank holds no account of the troop's, whose cash has never been banked (DOS-86, rule 7, a proposal): DOS-90, Resources. No scout appears in any group 3 file.

**Gate 9's houses, which have passed** (stated from canon, listed for completeness): the Crown is the label's "supplier who thinks it is a partner" (SL-16) and took the tour as a better laundromat (M-C1N-20.C1); the crew collects on the Crown's ground under the label's old arrangement with its supplier, and what the Crown makes of it is left to DOS-57 (DOS-88, Resources); the Bratva's cold rooms carry the bank's appraisers' tags (DOS-54); a wedding hall in Little Italy owes the label a booking advance (Dre's line 4), with no house named.

## (h) Lines by these speakers, or about these factions, in DOC-04 sections 22 and 23 and in DOC-05's samples and sorting test

**DOC-04, sections 22 and 23** (`doc04_narrative_rules_rev230.md`, lines 952 to 1388). No line is spoken by any of the thirteen speakers. Two passages speak of the bank:

- 23.5, SA-01.C1, "The bank across the street: Dulce watches, sworn dead" (lines 1333 to 1345): Paloma is seen only in watched rows and learns he is alive at the wedding; "If the bank is in New Downtown, the hunt never runs there anyway". **Agrees:** DOS-90 puts the head office in New Downtown (DOS-11's proposal) and lists SA-01.C1 in Where it appears.
- 23.6 (line 1367): END-D.C1, Paloma in six variants by CH-23 and CH-14. **Agrees:** DOS-90, Outcome /D.

**DOC-05, the bible.**

- Rule 2's pass (line 49), THAYER: "I'm afraid the number is correct. It simply isn't about you." **Agrees:** DOS-90 keeps his rule; his new line 3 corrects a man's vocabulary where another man would swear.
- Rule 10's pass (lines 152 to 156), the moment the label takes two of Dre's fingers: C-NOTE "Which hand." DRE "Doesn't matter." C-NOTE "Which hand, Dre." DRE "The one I held the pass with." **Agrees:** DOS-88 leaves the moment as it stands and adds no line to it.
- Rule 14 (line 213): Gill Bates is never placed on Stein Island. **Agrees:** DOS-87.
- Sample 4.1 (lines 239 to 346): no line by these speakers. Row 490's "with the banker watching" is Thayer at Ryo's oath, not the bank. **Agrees.**
- Sample 4.2, M-C1N-11.C1 (lines 347 to 465): all **47 SHEP rows agree** with DOS-89, which changes none and builds on rows 010 (the conference room), 040 (the unpaid intern), 060 (four juices), 080 and 100 ("neighborhood"; the first agent to take a rap act's meeting), 230 (as to a child), 280 (a real school), 390 (every number has a receipt), 410 (an artist who exists on paper), 430 ("cleaning"), 470 (cash in a suitcase), 560 (two years with a coach), 670 (catalog as furniture), 790 (ninety-seven, the swear that SA-07.C1's play turns on), 832 (the timed choice) and 950 (the look to the man at the back). C-Note's 44 rows speak of the label throughout; **all agree**, and row 530 ("that boy") is entries 21 and 45.
- Sample 4.3, M-C1D-15.C1 (lines 466 to 579): all **43 PALOMA rows agree** with DOS-90, which takes rows 010 (dark suits), 080 (the bank goes where its clients are), 180 (notice in person), 240 (whose name, never where from), 270 (payable to the next of kin), 290 (not one day before, which her new line 4 turns on), 310 (never a day early), 350 (the Italians) and 640 (the deductible jet). Dulce's rows about the bank (070, 090, 190, 280, 380, 530, 920) and the night manager's row 870 ("the lady from the bank has parked in the fire lane") **agree**.
- Sorting test (lines 580 to 606). Line 1, THAYER (line 586), "I don't threaten anyone. I read terms.": **agrees**, the bank's head reads terms (DOS-90). Line 11, PALOMA (line 596), "He's a depositor. The bank doesn't have fathers.": DOS-90 keeps DOS-11's rule that she never says "father" and gives her no such line; the Gate 8 record reads the card as agreeing (line 625); the sealed key decides ((d), item 12). Line 18, C-NOTE at Dre's bedside (line 603), "You'll save on gloves.": the moment is the label's (M-C2-09); DOS-88 adds no line to it and agrees with the Gate 7 record's handling ("Which hand."); the crew's gloves in DOS-88 are its dress, not a joke on the hand. Line 19, C-NOTE on Lil Glitch (line 604): **agrees** (entry 45).

**DOC-05, the satire ledger's example lines.** SL-09's THAYER (line 37), SL-15's TEAGUE (line 43), SL-16's SHEP (line 44), SL-20's BATES SECURITY UNIT (line 48), SL-39's ROMEO DUPREE (line 78), SL-54's LIL GLITCH (line 112) and SL-57's MAN FROM HIS CELL BLOCK (line 121): **all agree**. SL-20's unit line is Holm's recorded voice in DOS-87 and the source of TX-14's Bates line 3; DOS-89 writes no line of Glitch's at full speed; the SL-57 speaker is none of DOS-91's.

## Word counts, measured on the final files

Re-measured at the author's check, phase A, on the files as that check left them, with the same two measures (the first run from a copy of `tools/wc.py`'s rule kept in `h3/tools/`).

Two measures: `tools/wc.py` counts every whitespace-separated token that holds a letter or a digit (the measure (e) uses); `wc -w` counts every whitespace-separated token, table rules and dashes included. The brief's depth for a standard dossier is about 1,800 to 3,000 words (BRIEF_COMMON, Depth); none of group 3's five is a faction the brief gives more. All five dossiers are above 3,000 words on both measures.

| File | `tools/wc.py` | `wc -w` |
| --- | --- | --- |
| DOS-87_Bates_Corporate_Security.md | 3,673 | 3,790 |
| DOS-88_Dres_old-label_crew.md | 3,481 | 3,589 |
| DOS-89_The_label.md | 4,092 | 4,214 |
| DOS-90_First_Fortuna_Trust.md | 4,670 | 4,793 |
| DOS-91_The_Annex.md | 4,756 | 4,898 |
| **The five dossiers** | **20,672** | **21,284** |
| TX-14_menu_biographies_group3.md | 3,789 | 3,837 |
| SATIRE_ROWS_group3.md | 4,821 | 5,124 |
| CONTRIBUTIONS_AND_MECHANICS_group3.md | 2,140 | 2,243 |
| REL_EDGES_group3.md | 1,941 | 2,217 |

## Author's check, phase A

Every change made at the author's check, file by file, one line each, with its reason. Canon is cited by file and line (inventory = inventory_v2_16_rev346.md; DOC-04 = doc04_narrative_rules_rev230.md; cards by their file in gate6_dossiers or gate8_dossiers).

### DOS-89_The_label.md

1. Agenda, Chapter 2: put the catalog sale and Vance's freeze (M-C2-18) before the statement and the tribute (SA-07), and the fingers (M-C2-09.S1) after them. Inventory lines 263 and 264 put M-C2-18 at order 4, before M-C2-04 at order 5, which is SA-07.C1's anchor (DOS-19 line 116); M-C2-09 is order 11.
2. Its mission mechanic, SA-07.C1: Shep's slip on flattery now reads that the catalog goes back on sale "as soon as the estate's lawyer goes quiet", not "while the estate is quiet". By SA-07.C1 the suit has already frozen the sale, and Shep knows it (DOS-19 line 98; inventory lines 263 and 264).
3. Shep's sample line 5: "Forty thousand people slowed down a record" now reads "Forty thousand people say they slowed down a record". Shep does not believe that the forty thousand slowed the boy down and does not check (DOS-19 line 100).
4. Outcome /D, CH-26 "paid": added that Dre is dead before Curfew Night, off screen, on Shep's schedule. The label's own act was missing from its own outcome (DOS-19 line 137).
5. Outcome /R, CH-26: the three values are now stated in full instead of being referred to Dulce's route (BRIEF_COMMON, Outcome: no outcome summed up "as above"; M18), with the same facts as /D (DOS-19 line 149).
6. Mulready's Swearing: "Christ" and "fuck me" now read "Christ" and "fucking hell". L-202: "Christ. Oh, fuck me." is the yacht's master's pair, in his Swearing and his sample line 8 (`h1/draft/DOS-62_The_ships_company_of_the_MY_Good_Standing.md`, lines 104 and 116); "fucking hell" is no other speaker's (searched, canon and the seven drafts). Same force.
7. Mulready's sample line 4: "Fuck me." now reads "Fucking hell.", as change 6.
8. Where it appears, item 4 (M-C1N-13.C1, S1, S2): adds the island's eleven-page invitation, which Shep brags of at C1 (DOS-19 line 67, sample line 3; spine §4), at group 1's request (`h1/draft/HELPER_NOTES.md`, lines 337 and 359).
9. Where it appears, items 8 and 10: M-C2-18 and the suit move from item 10 to the head of item 8, before SA-07, with its Gate 36. Story order (BRIEF_COMMON line 104): M-C2-18 is Chapter 2's order 4, before M-C2-04, SA-07.C1's anchor, at order 5 (inventory lines 263 and 264; DOS-19 line 116), as in change 1.
10. Mulready's Voice: "He never says "fingers", "hurt" or "dead": the plaintiff is "deceased", and fingers are "Schedule C, items four and five"" now reads "He never says "fingers" or "hand": they are "Schedule C, items four and five", and the plaintiff is "deceased"". L-202: "hurt" is in Bates's never-list (`gate6_dossiers/DOS-05_Gill_Bates.md`, line 53), and never saying "dead" is Thayer's, his label's owner's (DOS-01 line 58), and Nana's, Mak's, the Crown council's and Brandi Kline's (DOS-28 line 33; DOS-39 line 39; DOS-40 line 35; DOS-45 line 35). "Fingers" and "hand" are in no never-list and in none of his lines (searched); "deceased" stays his word for the dead plaintiff (his line 3).

### DOS-88_Dres_old-label_crew.md

1. Size and standing: "nine men and two trucks" now reads "nine men, two trucks and the van", because the dossier's own Culture and Romeo's seat name the crew's van, which is canon (DOS-25 line 62, sample line 1: "I read in the van").
2. Agenda, Chapter 1: the crew's truck "with Romeo in it" at the curb is now Romeo waiting at the curb by the car, a paperback open on its roof (DOS-25 lines 62 and 63, sample lines 1 and 2; Where he appears, line 106).
3. Agenda, Chapter 2: "the crew drives Dre home" now reads "Romeo drives Dre home" (DOS-25 line 107, Where he appears 2).
4. Its mission mechanic, fails: "skip to C1" after three fails now reads skip-ahead to the next checkpoint (the next stop, or C1 from the hall), with the skip value "he took that stop's cases at load-out". Skip-ahead goes to the next checkpoint and never passes a conversation (DOC-04 line 245); the dossier puts a checkpoint at each stop.
5. What it sets: the cite for CH-38's reading at P-07 on /N is DOS-18's Outcome, not its sample lines (DOS-18 line 124).
6. Dre's sample lines 1 and 2: their tags now carry "/D, /R, and /N on "stayed"". On C-Note's route Dre is on the collection only on "stayed"; on "out" and "paid" the crew collects without him (DOS-18 line 143), as line 3's tag already said.
7. Romeo's sample line 3: the tag's "a bar in the Hood" is now "the hall's office", one of the three stops the dossier's own call sheet names (the mechanic, Where).
8. Resources, vehicles: added the van the crew rides in (DOS-25 line 62), as in change 1.
9. Relationships, Mulready row: "they meet him only on paper" now reads "they meet him across a table, with the schedule (M-C1N-25.S2; M-C2-09.S1)". Dre speaks to the label's lawyer in the back office (DOS-18 line 67, sample line 3), and Mulready reads the clause to Dre and Romeo at the table (DOS-89, Mulready's line 1; DOS-18 line 68).
10. Where it appears, item 1: "the truck at the curb, with Romeo in it" now reads "Romeo at the curb by the car", as in change 2.
11. Where it appears, item 5 (SA-03.C1, S1): "the book and the pass, behind the crew's garage" now reads "the book at Dre's kitchen table, and the pass in his car behind the crew's garage". DOS-18 sets SA-03.C1 at his kitchen table and SA-03.S1 in his car behind the garage (DOS-18 lines 70 and 71, sample lines 6 and 7).

### DOS-87_Bates_Corporate_Security.md

1. The one joke it owns: "Terms of service read by a machine to the man it is holding" now reads "read over the address system to the men its machines are about to hold". The quoted line is Bates's own, on the Terrarium's address system to BlackStone's breach team at the outer fence, before any dog holds anyone (DOS-05 line 79, sample line 9; line 154).
2. The same paragraph: "these terms come from something that cannot hear the answer" now reads "these terms are carried out by something that cannot hear the answer", for the same reason: the terms are a man's words, and the dogs carry them out (DOS-05 line 79).
3. Holm's prejudice: "Ryo is a driver, and drivers think a property line is a suggestion (line 5)" now reads "Ryo is the driver off the plaza tape, one of the boys who drive away from a dog (line 5)". The paragraph cites her sample line 5, which says the second and not the first (DOS-87, Holm's line 5).
4. Where it appears, item 3, TX-09.L38: "the technicians' lines (sample line 4)" now reads "the technicians' lines and Holm's own (sample line 4)". Sample line 4 is Holm's, tagged TX-09.L38 (DOS-87, Holm's line 4).
5. The faction's last paragraph: "Holm is its only person" now reads "Holm is the one person in it the player comes to know". The dossier's own Size and standing keeps twenty-two people (Holm, nineteen technicians, two dispatchers), and its technicians and dispatcher are spoken to in her lines (DOS-87, Size and standing; Holm's lines 1, 3, 7).
6. Holm's Who: "twenty-two years a K-9 handler" now reads "twenty-five years". L-202: "twenty-two years" is Felix Lambert's refrain (`gate8_dossiers/DOS-13_Felix_Lambert.md`, lines 13, 21, 25, 29, 36, 46 and 55), and in the drafts Clem Lindqvist's and Abena Boadu's (`h5/draft/DOS-75_Iron_Hogs_MC.md`, lines 143 to 154; `h4/draft/DOS-70_Sneakerheads.md`, lines 136 and 146); Holm said it twice in her lines. "Twenty-five years" is in no other file (searched). Group 2's DOS-64, line 8, still gives the old figure: section (g).
7. Holm's sample lines 6 and 7: "Twenty-two years I worked a dog" and "twenty-two years of police matters" now read "twenty-five", as change 6.
8. Holm's Look: "a tablet and an unused dog whistle on one lanyard" now reads "a tablet on her belt, and Juno's whistle in the fleece's chest pocket". L-202: a lanyard of keys she never uses is the warden's (`gate8_dossiers/DOS-50_Marjorie_Haverly.md`, line 29), and Dre's 1996 laminate hangs on its lanyard (`gate8_dossiers/DOS-18_Dre.md`, line 35). Juno is her last dog (DOS-87, Wound).
9. Holm's Voice: "She never says "kill" or "machine"" now reads "She never says "machine"". L-202: never saying "kill" is Dulce's rule (`gate7_dossiers/DOS-06_Dulce.md`, line 67), the oyabun's and Cobalt's (DOS-32 line 33; DOS-42 line 33), and two group 1 speakers' (`h1/draft/DOS-61_BlackStone_Asset_Group.md`, line 111; `h1/draft/DOS-63_The_Stein_Island_garrison.md`, line 95). None of her lines says either word.

### DOS-90_First_Fortuna_Trust.md

1. Leader: "Canon gives him no title at the bank" now reads "no present title at the bank (at the founding he was its municipal bond underwriter: spine §1)". The spine gives that title at the founding (spine line 21).
2. Where it appears, M-C3-13.S4 and PG-01: "nobody buys the city's paper" now reads "nobody will buy the bank's paper". The spine's "its paper" is the city's only lender's (spine line 142), as the dossier's own For, the TX-14 file's Sources for the bank's line 1 and the notes, (d) item 10, read it.
3. Resources, Money: adds "It holds no account of Troop 66's, whose cash has never been banked, so its freeze finds none of it (DOS-86, rule 7, a proposal)", at group 7's request (`h7/draft/HELPER_NOTES.md`, lines 209 and 226; `h7/draft/DOS-86_Troop_66.md`, line 34).
4. Hobday's Voice: "She never says "sorry"" now reads "She never says "wait"", with the same reason. L-202: never saying "sorry" is Paloma's rule in this same dossier, from her card (`gate8_dossiers/DOS-11_Paloma.md`, line 35), and Josie Nine's, Lo Pike's and the oyabun's (DOS-21 line 35; DOS-47 line 35; DOS-32 line 33). "Wait" is in none of her lines and is no other speaker's rule (searched).
5. Hobday's sample line 1: "Back of the fucking line." now reads "Take a fucking ticket." L-202: BlackStone's chief appraiser, another woman who swears flat and only at whoever breaks her procedure, tells a man to "go fuck yourself at the back of the line" (`h1/draft/DOS-61_BlackStone_Asset_Group.md`, lines 126 and 133, Doreen Pennock's Swearing and line 4). The ticket is Hobday's own word (her Voice, "ticket, window, floor"; her line 4). Same word, same force.
6. Relationships, the Cliffs and Bates row: adds a member's deposition held in its conference room (FS-15.C1; DOS-79, a proposal), at group 5's request (`h5/draft/HELPER_NOTES.md`, lines 289 to 291; `h5/draft/DOS-79_Billionaire_Apex_Club.md`, lines 77 and 157). FS-15.C1 is a deposition (inventory checks line 507).
7. Where it appears: M-C2-18 now comes before M-C2-06.S1, with its Gate 36 first. Story order (BRIEF_COMMON line 104): M-C2-18 is Chapter 2's order 4 and M-C2-06 its order 8 (inventory lines 263 and 267).
8. Where it appears: adds FS-15.C1 (Gate 90), a member's deposition in its conference room in the lunch recess, after M-C3-06, as change 6.
9. Where it appears: SF-16 (Gate 88) moves from after END-EP.L10 to before M-C3-07.S1. SF-14 to SF-20 close when M-C3-07 starts (DOC-04 line 391, section 10.5).
10. Outcome /N, CH-23 "aboard": "her desk is empty on Maturity Day and Ambrose's call rings out (I-026)" now reads "her desk is empty on Maturity Day, nobody answers Ambrose's call, and he dies on hold to Thayer's recorded voice and the hold music (I-026; I-066; DOS-10)". Ambrose's card has him die on hold under "aboard" (`gate8_dossiers/DOS-10_Ambrose.md`, lines 135 and 143; I-066), as group 1's DOS-60 does (lines 220 to 236).
11. Outcome /R, CH-23 "aboard": after "her desk is empty on Maturity Day" adds "nobody answers Ambrose's call, and he dies on hold to Thayer's recorded voice and the hold music (I-026; I-066; DOS-10)". DOS-10 gives Ryo's route the same end (line 143: "with `aboard` nobody answers and he dies on hold"), and the outcome is stated in full on each route (M18).

### DOS-91_The_Annex.md

1. Agenda, Before Chapter 3: the cite for "the politest guest the guards ever held" now adds Gate 7's TX-14, Dulce's line 4, where the guards say it (`gate7_dossiers/TX-14_menu_biographies_Gate7.md`, line 33; spine line 49).
2. Its mission mechanic, How the routes change it: a setup read with its ELSE is cited to DOC-04 section 4, the breakout row (DOC-04 line 191), not section 6.
3. Its mission mechanic, Fails and retry: the rewind to the route's last checkpoint, keeping every finished setup step, is cited to DOC-04 section 4, the breakout row (line 191), not section 6; the skip-ahead stays section 6 (line 245).
4. Its mission mechanic, Whom he faces: "which guard counts slow and which counts twice" now reads "which puts the light in every face". L-202, raised by group 4 (`h4/draft/HELPER_NOTES.md`, line 374): counting every bill twice is the G-Mafia's rite (DOC-04 line 1248, section 22.3, row 140; `h4/draft/DOS-69_G-Mafia.md`, line 31) and Josie Nine's habit (`gate8_dossiers/DOS-21_Josie_Nine.md`, line 49; bible line 103).
5. Haverly's sample line 3 (M-C3-01.S1): the tag now reads "every route but the faked death, where Teague is left (CH-15)". On the faked-death route she believes the survivor died in her infirmary, so no guest departed without checkout (DOS-50 line 86); where Teague is freed, two beds are empty (DOS-35 line 17), and "four hundred and eleven of four hundred and twelve" would be false (DOC-04 line 325).
6. Haverly's sample line 4 (M-C3-21.S1): the tag adds "heard on the island's address system". DOS-50 has her at M-C3-17.S1 to M-C3-21.S1 only spoken of or heard on the address system (DOS-50 line 97, Where she appears, item 5).
7. Haverly's sample line 5 (M-C3-20.S1): the same, as change 6.
8. Haverly's sample line 6 (M-C3-17.S1): the same, as change 6.
9. Teague's sample line 4: "when he's sore he counts twice" now reads "when he's sore he puts the light in every face", as change 4.
10. Coker's Voice: "He never says "please", and never a Black man's name" now reads "He never says "white", which is the cops' word for his tier; to each other they are woods." L-202: never saying "please" is Paloma's rule (DOS-11 line 35), Yesi's, Lo Pike's, Cardinal's and the oyabun's (DOS-23 line 33; DOS-47 line 35; DOS-41 line 33; DOS-32 line 33) and C-Note's to a label (DOS-07 line 72); a rule against a class of men's names is Teague's, in the same block ("Any man's name before he has been paid for it", DOS-35 line 43), and the G-Mafia leader's (`h4/draft/DOS-69_G-Mafia.md`, line 111). The whites are "woods" to each other (satire ledger line 43, SL-15); "white" is in none of his lines and in no other speaker's never-list (searched).
11. Relationships: adds the F.B.P.D. (DOS-64) row, the Annex's side of the M-C2-17.S2 delivery, at group 2's request (`h2/draft/HELPER_NOTES.md`, line 244; spine line 110; DOS-03 line 10; I-144).
12. Where it appears: SF-16 (Gate 88) moves from the end to after TX-21.L10, before TX-24.C2 and M-C3-07.S1. SF-14 to SF-20 close when M-C3-07 starts (DOC-04 line 391).

### CONTRIBUTIONS_AND_MECHANICS_group3.md

1. Table (b), DOS-88 row: "with skip to C1 after three" now reads that three fails at one stop offer skip-ahead to the next checkpoint (the next stop, or C1 from the hall), as DOS-88 change 4 (DOC-04 line 245).
2. Table (b), DOS-89 row: the flattered Shep's slip now reads the catalog "back on sale as soon as the estate's lawyer goes quiet", as DOS-89 change 2 (DOS-19 line 98).

### REL_EDGES_group3.md

1. The crew to Mulready: the bond "Paper only; they never meet him in person" now reads "Counsel and the men whose schedule he reads; they meet him across a table, with the schedule", as DOS-88 change 9 (DOS-18 lines 67 and 68).
2. Holm to the F.B.P.D.: "Twenty-two years a K-9 handler" now reads "Twenty-five years", as DOS-87 change 6.
3. First Fortuna Trust to the Cliffs and Bates: adds the deposition held in its conference room (FS-15.C1; DOS-79, a proposal), as DOS-90 change 6, at group 5's request (`h5/draft/REL_EDGES_group5.md`, line 64).
4. Hobday to the Cliffs' depositors: the quoted line now reads "Take a fucking ticket.", as DOS-90 change 5.
5. New edge, the Annex to the F.B.P.D.: custody and delivery at M-C2-17.S2, the Annex's side of group 2's edge (`h2/draft/REL_EDGES_group2.md`, line 9), as DOS-91 change 11. The file now has 43 edges.

### TX-14_menu_biographies_group3.md

1. The crew's unlock: "the truck waits at the curb with Romeo in it" now reads "Romeo waits at the curb by the car", as DOS-88 change 2 (DOS-25 lines 62 and 63). The four lines are unchanged.

### SATIRE_ROWS_group3.md

1. SL-20 row: Holm's "twenty-two years a K-9 handler" now reads "twenty-five years", as DOS-87 change 6.
2. SL-16 row: Mulready's two swear words now read ("Christ"; "fucking hell"), as DOS-89 change 6.
3. SL-16 row, Where it speaks: M-C2-18 moves before SA-07. The row's What-changed paragraph claims story order, and M-C2-18 is Chapter 2's order 4, before SA-07.C1's anchor at order 5 (inventory lines 263 and 264), as DOS-89 change 9.
4. SL-09 row: Hobday's quoted swear now reads "Take a fucking ticket.", as DOS-90 change 5.
5. SL-57 row: a full stop added after "(Dulce, spine §2)", where the ledger's own text ends (satire ledger line 121) and the row's carrying further begins.
6. The three tests, SL-20: "the one person in the division" now reads "the one person in the division the player comes to know", as DOS-87 change 5 (the division keeps twenty-two people: DOS-87, Size and standing).

### HELPER_NOTES.md (sections a to h)

1. (b3), DOS-88 item 2: "Nine men and two trucks" now adds the van, as DOS-88 change 1.
2. (b3), DOS-88 item 7: the skip after three fails now goes to the next checkpoint, as DOS-88 change 4.
3. (b3), DOS-89 item 7: the flattered Shep's slip now reads "on sale as soon as the estate's lawyer goes quiet", as DOS-89 change 2.
4. (a), the I-026 row: under "aboard" on /N and /R, "her desk is empty and the call rings out" now reads "her desk is empty, nobody answers the call, and he dies on hold", as DOS-90 changes 10 and 11 (DOS-10 lines 135 and 143).
5. (b3), DOS-87 item 1: Holm's "twenty-two years" now "twenty-five years", as DOS-87 change 6.
6. (b3), DOS-90: items 14 (FS-15.C1's deposition in the conference room, group 5's request) and 15 (no Troop 66 account, group 7's request) added, as DOS-90 changes 3 and 6.
7. (b3), DOS-91 item 6: the guard who "puts the light in every face", as DOS-91 change 4.
8. (b3), DOS-91 item 9: Haverly's line 3 now plays on every route but the faked death, where Teague is left, and her last three lines are heard on the island's address system, as DOS-91 changes 5 to 8.
9. (e): "REL_EDGES, 42 edges" now reads 43, as REL_EDGES change 5 (counted with `h3/tools/counts.py`: 44 table rows, one a header). The other counts stand: 64 sample lines by 13 speakers (12, 10, 14, 14, 14), 20 menu-biography lines, seven satire rows, five and six contributions rows.
10. (g), group 1: the Eclipse bullet and the garrison bullet each add what group 1 asked of the bank and of the label, as DOS-89 change 8 and DOS-90 change 10.
11. (g), group 2: Holm's years now twenty-five; DOS-64 line 8 has answered whether the F.B.P.D. kept a dog unit, and must now carry twenty-five (DOS-87 change 6).
12. (g), group 2: a new bullet, the F.B.P.D.'s delivery of the witness to the Annex at M-C2-17.S2, at group 2's request, as DOS-91 change 11.
13. (g), group 5: the FS-15.C1 deposition added, at group 5's request, as DOS-90 change 6.
14. (g), group 7: Troop 66's line now says the bank holds no account of the troop's, at group 7's request, as DOS-90 change 3.
15. Word counts: the table re-measured on the files as this check left them.
16. New section below: the requests from other groups.

## Requests from other groups (author's check, phase A)

Each request other groups' drafts make of group 3's files, read in their notes and dossiers. All are accepted (D-89, where canon allows); none conflicts with another or with canon.

| Requested by (file:line) | The fact | Accepted or declined | Where it now stands in your files, or what the requester must say instead |
| --- | --- | --- | --- |
| `h1/draft/HELPER_NOTES.md`:337, 359; `h1/draft/DOS-63_The_Stein_Island_garrison.md`:22, 144, 153 | The label's executives brag of the island's invitation; Shep filled in the eleven-page form and was never flown (spine §4; DOS-19 line 67, sample line 3; Gate 8 record line 752) | Accepted | DOS-89, For (paragraphs 1 and 2), Resources (Curfew Night: no manifest carries Shep's name) and Where it appears, item 4 (phase A, DOS-89 change 8); notes (g), group 1 |
| `h1/draft/HELPER_NOTES.md`:335, 360; `h1/draft/DOS-60_Cartel_del_Eclipse.md`:37, 95, 220 to 236 | Where the Eclipse's page is kept; the phone menu and hold music; Paloma's desk on Maturity Day by CH-23; Ambrose's call, on which, under "aboard", he dies on hold (spine §1, §4; DOS-11; I-026; I-066) | Accepted | DOS-90, Where it appears (TX-10; M-C3-12.S5), Relationships (the Eclipse and Ambrose row) and Outcome by CH-23, whose "aboard" on /N and /R now has him die on hold, as DOS-10 lines 135 and 143 do (phase A, DOS-90 changes 10 and 11); notes (a), the I-026 row, and (g), group 1 |
| `h1/draft/HELPER_NOTES.md`:336; `h1/draft/DOS-61_BlackStone_Asset_Group.md`:116 | Bates is served at the Terrarium's gate, his name spelt with one L on the order (DOS-05 line 78, sample line 8; M-C3-05.S1) | Accepted, from canon; nothing changed | DOS-87, Agenda ("It chooses at M-C3-05.S1, when the bailiff reads the order to the gate camera") and Where it appears, item 6; notes (g), group 1, the BlackStone bullet |
| `h2/draft/HELPER_NOTES.md`:236, 244; `h2/draft/DOS-64_FBPD_and_Loose_Cannon_Precinct.md`:44, 124; `h2/draft/REL_EDGES_group2.md`:9 | The Annex's side of the M-C2-17.S2 delivery: the Mayor's police carry the witness off the Banker's ship with no charge and no name, and the Annex books him under a number (spine line 110; DOS-03 line 10; I-144) | Accepted | DOS-91, Agenda (Before Chapter 3) and Relationships, the new F.B.P.D. row (phase A, DOS-91 change 11); REL_EDGES, the new edge (change 5); notes (g), group 2 |
| `h4/draft/HELPER_NOTES.md`:374 | L-202: the Annex's guard who "counts twice" when sore shares the G-Mafia's rite of counting every bill twice (DOC-04 line 1248; `h4/draft/DOS-69_G-Mafia.md`:31) and Josie Nine's habit (DOS-21 line 49) | Accepted | DOS-91, the counts paragraph and Teague's line 4: the guard now "puts the light in every face" at the ten o'clock count, which is by flashlight (phase A, DOS-91 changes 4 and 9); notes (b3), DOS-91 item 6 |
| `h5/draft/HELPER_NOTES.md`:289 to 291; `h5/draft/DOS-79_Billionaire_Apex_Club.md`:77, 157; `h5/draft/REL_EDGES_group5.md`:64 | FS-15.C1's deposition is held in First Fortuna Trust's conference room, in the lunch recess (inventory checks line 507, "a conference room at the bank the Cliffs bank with") | Accepted | DOS-90, Relationships (the Cliffs and Bates row) and Where it appears (FS-15.C1, Gate 90) (phase A, DOS-90 changes 6 and 8); REL_EDGES, the bank's edge to the Cliffs (change 3); notes (b3), DOS-90 item 14, and (g), group 5 |
| `h7/draft/HELPER_NOTES.md`:209, 226; `h7/draft/DOS-86_Troop_66.md`:34 | First Fortuna Trust holds no account of Troop 66's, whose cash has never been banked (DOS-86, rule 7, a proposal) | Accepted | DOS-90, Resources, Money (phase A, DOS-90 change 3); notes (b3), DOS-90 item 15, and (g), group 7 |

Group 6 asks nothing of group 3: its notes state from canon that Lil Glitch's two billion plays become forty thousand the morning Clean Bay begins (`h6/draft/HELPER_NOTES.md`, line 295; spine §4; inventory line 390), which DOS-89 already says (Where it appears, item 12, M-C3-04.S1, S3 and TX-07.L2; Shep's lines 1 and 5; Glitch's line 1, TX-17.L2).

**Not a request, for the author:** group 2's DOS-64 gives Holm "twenty-two years" with the F.B.P.D.'s dogs (`h2/draft/DOS-64_FBPD_and_Loose_Cannon_Precinct.md`, line 8). After DOS-87 change 6 (L-202) it must say twenty-five. The rest of that line (a K-9 unit whose handlers work the Hood; her last dog put down) agrees with DOS-87 and answers notes (g)'s question.
