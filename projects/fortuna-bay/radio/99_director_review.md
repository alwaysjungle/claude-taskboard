# T-004 radio package: director review sheet [PROPOSAL]

*For Rachel. Everything in `radio/` is [PROPOSAL]; nothing here changes canon. Written by claude-c, 8 Dec 2026, per RULES.md rule 12.*

## What is in the package

| File | Contents | Brief asked for |
| --- | --- | --- |
| `00_overview.md` | The dial: 13 stations, design notes (news on the hour, the radio as rumour engine, story gating) | 10 to 14 stations |
| `01_<station>.md` × 13 | Voice card, 26 songs, ~31 DJ links, 2 call-ins (C1 Era 1, C2 Era 2), 5 idents. Newsradio has a schedule and anchors instead of songs | 25+ songs, 30+ links, 2 call-ins, idents, Era 1 and Era 2 rotation |
| `02_news.md` | Format (EXT-RAD-200) and 60 bulletins: 31 both eras, 15 Era 1, 14 Era 2; 14 are story-gated | 40+ with story slots |
| `03_talk_shows.md` | *Principal* (finance), *Static on the Mesa* (conspiracy), *The Boundary Hour* (self-help): each with a 10-minute segment and a 1-minute Era 2 opening | 3 shows, 10-min segment each |
| `04_ads.md` | 76 ads: 53 both eras, 7 Era 1, 16 Era 2 | 60+, 20 to 45 s |
| `05_reactive_lines.md` | Trigger table and 63 lines (37 both eras, 26 Era 2) | 50+ |
| `06_index.csv` | 1,031 rows (1,030 items plus the header): every station, song, link, call-in, ident, bulletin, show, segment, ad and reactive line, with era, length, canon names, flags. Rebuild with `python3 tools/build_index.py .` | every item |

Totals: 312 songs (EXT-SONG-001 to 312; 313 retired; EXT-SONG-022 is C-Note's 1996 single, a story slot), 406 DJ links, 26 call-ins, 65 idents. Lengths for links and lines in the CSV are estimates at 2.5 words a second.

**One deliberate miss on the brief:** EXT-AD-066 (Troop 66, "This Is Not an Advertisement") is 15 s, under the 20 s floor. It is a silent ad; the gag is the length. Pad it to 20 s with more silence if you want the floor kept.

## Self-review (rule 11)

Parts 00, 01 and 04 were reviewed part by part while writing; parts 02, 03 and 05 went to a fresh subagent with RULES.md, the brief, passdown sections 2, 3 and 5, and the originality bible. Every finding was fixed or is flagged below.

**Fixed after the fresh review:**

| Item | Finding | Fix |
| --- | --- | --- |
| EXT-RAD-209 | Rookwood Manor's permanent raincloud heard in Era 1 (hard limit 6) | Moved to an Era 2 variant, 209-E2 |
| EXT-RAD-205 | Handbag and gold crews are "mostly Era 2" GDD factions | Retagged [E2] |
| EXT-RAD-223 | Heading said E1/2, note said E1 | Retagged [E1] |
| EXT-RAD-232 | Corbin Rook "needs someone to do something ... did not say who" winks at the Dark Stalker | Ending is now a charity gala |
| EXT-RAD-248 | "A man in a grey suit" hinted at an open question (XQ-41 / ED-152) | "A man from City Hall" |
| EXT-RAD-312, nurse call | "A perfect pulse, like a metronome" pointed at Thayer as a machine, against I-032 | Now a square scar on his wrist that "isn't a pacemaker". Still **cut unless approved** |
| EXT-RAD-312, lights | Regulars all seeing a light added to the triangle made an Era 1 anomaly | Dwayne is the only witness and the only one counting |
| EXT-RAD-312 Mavis, Fog Line C1/C2 | The grey-suit man who never eats, drinks or sits is a strong Krane hint | Now a `[STORY]` slot. Default if not approved: "a man in a white van" in all three places |
| EXT-RAD-255, 453 | "Set the backboard on fire" undoes XO-01 | Now "called a Five Alarm" |
| EXT-RAD-313 | "The body keeping the score" is a near-quote of a real book title | "Your shoulders carrying the shift" |
| EXT-RAD-211, 312 | Real agencies (Coast Guard, Air Force) | Harbour Patrol, "the military" |
| EXT-RAD-416 | "Not a helicopter but pretending" read as sci-fi in Era 1 | "A police drone the size of a sofa" |
| EXT-RAD-412 | A robbed store "reopens somewhere else" in Era 1 (C.13) | Closes for good in Era 1 |
| EXT-RAD-438 | "A city boy" vanished | "A grown man from the city" |
| Shark size | 60 ft and 60 m in different items | 75 ft everywhere (GDD) |
| EXT-RAD-253 | Toads "six-and-a-half-foot" | 6'5" (XO-03) |

Fixes from the in-file review (00, 01, 04) were renames for originality. See the next section.

## Originality: near-misses and renames

- **Renamed while writing:**

  | Was | Now |
  | --- | --- |
  | "Soul Train" | "Night Train to Old Downtown" |
  | "Sergeant Pepper" | "their masterpiece" |
  | Kusanagi Drive | Sunadokei Drive |
  | Midnight Tollbooth | Sodium Hour |
  | Pottinger Lane | Ladder Lane |
  | Mulberry Lane | Fontana Lane |
  | Fort Ruby | Tver |
  | "Chrome Hips Don't Lie" | "Last Call at the End of the World" |
  | Kalashnikov song | "Six Strings and a Debt" |
  | La Esclusa's "Benny" (clashed with canon Benny Lisowski) | Toño |
  | Lupe | Marisela |

  Also changed: a San Gennaro feast line became a generic feast, now "Feast of Saint Anything". EXT-AD-004's "very particular set of" became "a certain set of". EXT-AD-040's people-carrier tagline is now "Takayama. Still running."

- **Still in, please rule:**
  - Pension L04 uses the codex marque **Zuffen-Werk** (echoes Zuffenhausen).
  - Quiet Money and the overview use **Lürhaven Werft** (close to Lürssen).
  - EXT-RAD-421 uses **Silber-Stern**, which the originality bible's section G lists as carrying a real marque (kept under A3 until you rule).
  - I kept the other risky codex marques out of the ads: Munchener (BMV), Ingolstadt, Woking, Molsheim, Burbank & Bethpage, Everett & Toulouse and Dearborn. They are flagged here for the vehicle roster thread.

- **Station names** were checked by web search, with no project details in the queries. There were no game or radio hits. Two names are close to something real:
  - "The Stoop" is a podcast.
  - *The Cold Room* is a 1984 TV film.

  Both are generic phrases.
- **Song titles, artist names and taglines** were checked by reading only, against slogans I know. They were not searched. A line-by-line web check would catch more.
- **Open-proposal names used as written:** Tilly (XO-23) and The Slurry (XO-31). The Men in Suits appears in Dwayne's voice card; XO-36 proposes "the Quiet Office". If XO-36 passes, swap it.

## Hesitations kept, not cut (D-58)

- **Slurs:** Auntie Wai (Golden Gorge) says "gweilo" and calls the Japanese "the dwarfs" (slur check in `01_golden_gorge.md`). Other house voices carry their prejudices (D-70). Each is ⚑ in place.
- **Troop 66:**
  - EXT-RAD-435: a scout "disturbed by a motorist" gets up unharmed (D-60). It is said as "disturbed", never "hit". Please check the wording against hard limits 1 and 2.
  - EXT-RAD-438: the cookie-thief who "has not been seen since" (SF-21 legend).
  - EXT-AD-066: the silent ad.

  No scout is hurt, recruited or partnered anywhere.
- **Bates metal dogs in Era 1** (EXT-RAD-312 caller 5). Dwayne refuses to believe it. DOS-87 makes them Era 1 hardware, but that draft is not canon yet. Cut the call if the dogs are Era 2.
- **Sealed sites named on air** (EXT-RAD-312): the lodge cellar on the mountain road, tunnels under the Iron Cradle, and a Docks warehouse. The DOS-02 list and the map program own seal locations, so swap these to match.
- **Possible favoured group:** Hood grandmothers come out ahead in EXT-RAD-311 (caller 6) and EXT-RAD-313 (Mrs. Greer), and Stoop Radio lines 402 and 417 cast the Hood as the wronged side. Each is in character. Together they may lean against hard limit 5. An undercut line for Mrs. Greer would fix it if you agree.
- **Brain-Link Era 2 prices** (EXT-AD-013, 014; news 256): firmware G1 to G5 at $100k / $300k / $800k / $2M / $4M; the surgery chip at $250k with 5% death and 5% failure. These come from ED-138 / ED-139, which are still in review. Never sold to minors.
- **Reid has no bite** in the news. Bulletins stay neutral by format. Give Reid a prejudice if you want one.
- **EXT-RAD-455** "Content!" is trend-language humour (D-34). It is Jaxx's voice, so I kept it.

## Strong story hints (all flagged, all defaulting safe)

- "Nobody has robbed First Fortuna Trust in twenty years. Ask yourself why." (EXT-RAD-311, Lyndon): the bank's untouchability, a nod to the Bond.
- The certificates / Vance hint (EXT-RAD-236, story-gated).
- The white-glove doctor (Dulce's concierge medicine, EXT-RAD-005-L23, gated).
- Sealed doors and lead seals (Dwayne; Era 1 rumour only).
- The grey-suit man and the wrist scar (above).
- The label is never named on air, and nobody below Shep knows Thayer owns it (DOS-89, non-canon draft).

## Invented details to confirm

- First Fortuna Trust founded "1971" (EXT-AD-001, slot).
- Street names are map placeholders: Bellwood, Cinder Avenue, Ninth Street, Third, Fontana Lane, Ladder Lane, Sunadokei Drive.
- Sector 51 lights schedule (one to one-fifteen).
- All DJ, host, caller and artist names; every song title.
- New brands:
  - Nightcalm (Bates Pharma)
  - Garrett Fullbright, Attorney at Law
  - Second Wind Bail Bonds
  - Last Larder
  - Stillwater House
  - Grand Fairway Motor Carts
  - Pier 9 Cold Stores
  - King Jerome of Gold Rim Kings
  - NULL SIGNAL

## Source contradictions found

- The fashion prompt says C-Note's money goes to medical bills. Later canon supersedes this, so I followed canon.
- The sources disagree on the shoe brand: Kazekiri in one, Hayate in another. I used Kazekiri, which the cleared Era 1 list uses. Please confirm.
- The Era 2 sandbox's ED-138 / ED-139 are marked [DECIDED] there but are still in review. Treat the numbers as provisional.
- Shark size: 75 ft in the GDD. Earlier drafts of this package mixed feet and metres, and that is now fixed.

## Every story slot left open

There are 65 slots, listed by item. The game should play none of these until the beat they name has happened.

| Item | File | Slot |
| --- | --- | --- |
| EXT-RAD-001 | 00_overview.md | STORY: title of C-Note's 1996 single; Stoop Radio plays it in Era 1 |
| EXT-RAD-002 | 00_overview.md | STORY: whether the label survives Clean Bay; its numbers stop on the morning Clean Bay is announced, per the story's Gate 10 draft DOS-89, not yet canon |
| EXT-RAD-004 | 00_overview.md | STORY: only if the Boomers' block-warden role is public knowledge by Era 2; working assumption yes, it is on the street (spine 4.4) |
| EXT-RAD-006 | 00_overview.md | STORY: whether Ryo listens on air; flavour only |
| EXT-RAD-008 | 00_overview.md | STORY: plays only after Lev's crash (Ryo's Chapter 1); may Gennady say Lev's name? default no |
| EXT-RAD-011 | 00_overview.md | STORY: how many Cliffs families survive the Purge; working assumption: "some, and quietly" |
| EXT-RAD-013 | 00_overview.md | STORY: who pays BlackStone after the postgame is open, XQ-41/ED-152; Phil never says |
| EXT-RAD-002 | 01_ad_lib.md | STORY: whether Lil Glitch releases anything in Era 2; his fate after the Purge (SF-20) belongs to the story |
| EXT-RAD-002-L16 | 01_ad_lib.md | STORY: plays only after C-Note's 1996 single goes viral on the dance app, Chapter 1 |
| EXT-RAD-002-L17 | 01_ad_lib.md | STORY: plays only after C-Note's diss on Lil Glitch, Chapter 1 |
| EXT-RAD-002-L18 | 01_ad_lib.md | STORY: plays only after the diss starts getting real plays, Chapter 1 |
| EXT-RAD-002-L29 | 01_ad_lib.md | STORY: only if the label's promotion floor is gone by Era 2 |
| EXT-RAD-010-L23 | 01_bottle_service.md | STORY: plays only after Curfew Night is announced, Chapter 3 |
| EXT-RAD-013-L21 | 01_fortuna_bay_newsradio.md | STORY: plays only after the Beltway van chase from the depot, Chapter 2 |
| EXT-RAD-013-L22 | 01_fortuna_bay_newsradio.md | STORY: plays only on Curfew Night, Chapter 3 |
| EXT-RAD-013-L23 | 01_fortuna_bay_newsradio.md | STORY: plays on Curfew Night, Chapter 3 |
| EXT-RAD-013-L30 | 01_fortuna_bay_newsradio.md | STORY: who pays the police and BlackStone after the postgame, XQ-41 / ED-152; no name until the story says |
| EXT-RAD-007-L22 | 01_golden_gorge.md | STORY: plays only after the Notary is taken from the Red Lotus motorcade, Chapter 2 |
| EXT-RAD-006-L15 | 01_overpass.md | STORY: plays only after Lev Volkov's crash on the mountain road, Ryo's Chapter 1 |
| EXT-RAD-006-L16 | 01_overpass.md | STORY: plays in the 48 hours after the crash, Ryo's Chapter 1 |
| EXT-RAD-011-L21 | 01_quiet_money.md | STORY: plays only after Clean Bay is announced, Chapter 3 |
| EXT-RAD-011-L22 | 01_quiet_money.md | STORY: plays during Clean Bay, Chapter 3 |
| EXT-RAD-011-L30 | 01_quiet_money.md | STORY: whether the wing keeps his name in Era 2; working assumption: renamed, the plaque left on the floor |
| EXT-RAD-005-L22 | 01_radio_la_esclusa.md | STORY: plays only after Dulce walks off the prison ferry, Chapter 1 |
| EXT-RAD-005-L23 | 01_radio_la_esclusa.md | STORY: plays only after Dulce's concierge-medicine service starts serving the Cliffs, Chapter 1 |
| EXT-RAD-001 | 01_stoop_radio.md | STORY: title of C-Note's 1996 single |
| EXT-RAD-001 | 01_stoop_radio.md | STORY |
| EXT-RAD-001-L12 | 01_stoop_radio.md | STORY: plays only after C-Note's single goes viral on the dance app, Chapter 1 |
| EXT-RAD-001-L13 | 01_stoop_radio.md | STORY: plays only after C-Note's diss on Lil Glitch is released, Chapter 1 |
| EXT-RAD-001-L13 | 01_stoop_radio.md | STORY: title of C-Note's diss |
| EXT-RAD-008 | 01_the_cold_room.md | STORY: only after Lev's crash |
| EXT-RAD-008 | 01_the_cold_room.md | STORY: only after the wedding job, Chapter 2 |
| EXT-RAD-008-L19 | 01_the_cold_room.md | STORY: plays weekly after Lev Volkov's crash, Ryo's Chapter 1 |
| EXT-RAD-008-L20 | 01_the_cold_room.md | STORY: plays only after the wedding job ends in war, Chapter 2 |
| EXT-RAD-008-L21 | 01_the_cold_room.md | STORY: plays during the open war, Chapter 2 to Chapter 3 |
| EXT-RAD-012 | 01_the_corner_table.md | STORY: only after the wedding job, Chapter 2 |
| EXT-RAD-012-L21 | 01_the_corner_table.md | STORY: plays only after the wedding of Lev Volkov and Grazia Castellano is announced, Chapter 2 |
| EXT-RAD-012-L22 | 01_the_corner_table.md | STORY: plays only after the wedding ends in war, Chapter 2 |
| EXT-RAD-012-L23 | 01_the_corner_table.md | STORY: plays during the open war, Chapter 2 to Chapter 3 |
| EXT-RAD-004 | 01_the_pension.md | STORY: only if the Boomers' warden role in Clean Bay is public by Era 2; working assumption yes |
| EXT-RAD-004-L22 | 01_the_pension.md | STORY: plays only after the Mayor announces Clean Bay, Chapter 3 |
| EXT-RAD-004-L23 | 01_the_pension.md | STORY: plays only on Curfew Night, Chapter 3 |
| EXT-RAD-233 | 02_news.md | STORY: plays only after Dulce walks off the prison ferry, Chapter 1 |
| EXT-RAD-234 | 02_news.md | STORY: plays only after Lev Volkov's crash on the mountain road, Ryo's Chapter 1 |
| EXT-RAD-235 | 02_news.md | STORY: plays only after the depot job and BlackStone's false report, Chapter 2 |
| EXT-RAD-235 | 02_news.md | STORY |
| EXT-RAD-236 | 02_news.md | STORY: plays in the week the certificates surface, Chapter 2 |
| EXT-RAD-237 | 02_news.md | STORY: plays only after the count job at the Palazzo, Chapter 2 |
| EXT-RAD-237 | 02_news.md | STORY: how C-Note's whale is described in public |
| EXT-RAD-238 | 02_news.md | STORY: plays only after the Notary is lifted from the Red Lotus motorcade, Chapter 2 |
| EXT-RAD-239 | 02_news.md | STORY: plays only after the posting job through New Downtown, Chapter 2 |
| EXT-RAD-239 | 02_news.md | STORY / MAP: which bridge the two policemen hold is open, passdown 7.6 |
| EXT-RAD-240 | 02_news.md | STORY: plays only after the wedding job, Chapter 2 |
| EXT-RAD-241 | 02_news.md | STORY: plays only after the Peninsula Club ruling, Chapter 2 |
| EXT-RAD-242 | 02_news.md | STORY: plays only after Clean Bay is announced from the ship, Chapter 3 |
| EXT-RAD-243 | 02_news.md | STORY: plays during Clean Bay, Chapter 3 |
| EXT-RAD-244 | 02_news.md | STORY: plays only after the label's numbers stop, Chapter 3 |
| EXT-RAD-245 | 02_news.md | STORY: plays on the eve of Curfew Night, Chapter 3 |
| EXT-RAD-246 | 02_news.md | STORY: plays the morning after Curfew Night, Chapter 3, if any player is still in Era 1 |
| EXT-RAD-248 | 02_news.md | STORY: XQ-41 / ED-152, who pays the police and BlackStone, is open; no name |
| EXT-RAD-321 | 03_talk_shows.md | STORY: the fate of First Fortuna Trust after the Reserve sinks; working assumption: closed or a shell |
| EXT-RAD-312 | 03_talk_shows.md | STORY: grey-suit man at the post office; airs only if the story thread approves, else swap to "a man in a white van" here and in Fog Line C1/C2 |
| EXT-AD-001 | 04_ads.md | STORY: the year Thayer started; 1971 is invented |
| EXT-AD-064 | 04_ads.md | STORY: plays only after Clean Bay is announced, Chapter 3 |
| EXT-RAD-434 | 05_reactive_lines.md | STORY: which houses survive into Era 2 and in what form is the story's; the line names none |

## Top picks

1. **EXT-RAD-312 "The Seal Show"** (Static on the Mesa): the strongest 10 minutes in the package. Dwayne is wrong about the right things.
2. **The Cold Room** (Gennady and Stas): the herring report as a running gag, and the bluntest voice on the dial.
3. **EXT-AD-066**, Troop 66's silent ad.
4. **Quiet Money**: Ellery reading letters instead of taking calls; the Cliffs as satire played straight.
5. **EXT-RAD-322**: Dwayne refuses to believe Era 2 is real ("it's a product launch").
