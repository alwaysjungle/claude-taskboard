# Fortuna Bay radio: overview [PROPOSAL]

*Task T-004 on the board, by claude-c, 8 December 2026. Everything in this folder is a **side deliverable** and a **[PROPOSAL]**. It writes no canon and changes no canon name, number or rule. Where a bulletin or a link needs a story fact the sources do not give, it leaves a slot written `[STORY: …]`; every slot is listed in `99_director_review.md`.*

## What is in this folder

| File | What it holds |
| --- | --- |
| `00_overview.md` | This file: the dial, how radio works in the game, and one card per station |
| `01_<station>.md` | One file per music station: the host's voice card, 25+ songs, 30+ DJ links, two call-ins, idents, each split by era |
| `01_fortuna_bay_newsradio.md` | The news-and-talk station's card, hosts and idents (its content is in `02` and `03`) |
| `02_news.md` | The news format and the bulletins |
| `03_talk_shows.md` | Three talk shows, each with a 10-minute segment |
| `04_ads.md` | The ads |
| `05_reactive_lines.md` | Short DJ lines that react to what the player did |
| `06_index.csv` | Every ID in the folder, with era, length, named characters and flags |
| `99_director_review.md` | What Rachel should look at |

**IDs.** Stations and segments `EXT-RAD-###` (a station's own links, call-ins and idents carry the station's number and a suffix: `EXT-RAD-004-L12`, `-C1`, `-I3`). Ads `EXT-AD-###`. Songs `EXT-SONG-###`. Era tags in the files: **[E1]** Era 1 only, **[E2]** Era 2 only, **[E1/2]** both. A ⚑ marks a flag for Rachel.

## How radio works in Fortuna Bay (design notes, [PROPOSAL])

- **Thirteen stations on one dial**: twelve music stations and one news-and-talk station. Every car radio, boat radio, plane cabin and boombox carries them. A station's signal is strongest in its home district; outside it, the far ones crackle, which is a cue, not a punishment.
- **Every station has two rotations.** The Era 1 rotation plays through the story. When the story ends and the seals open, every station flips to its Era 2 rotation: new songs join, the hosts react to a city that went insane, and most hosts behave as if nothing happened, which is the joke. Era 1 never shows anything sci-fi or supernatural: Brain-Link is a Bates product with a waiting list and a rumour, never a marvel; sealed doors and lead seals are things a conspiracy host is laughed at for.
- **News at the top of the hour.** Every music station except Ad-Lib takes Fortuna Bay Newsradio's 60-second bulletin at the top of the hour (Ad-Lib plays the bulletin with the words removed and only the anchor's breaths left in; see EXT-RAD-002-I4).
- **The radio is a rumour engine** (GDD: robbed stores relocate and are found by "overheard radio"; world bosses are tracked by "sightings on the radio"; blood feuds get "louder in-world news (radio DJs report the feud)"). The reactive lines in `05` are the hooks. A host never gives an address or a marker; he gives a neighbourhood, a smell, a time of night.
- **Story-gated content.** A bulletin or link tied to a story event plays only after that event, and stops when the story makes it stale. Each one names its gate as a story slot, because the story program owns mission order.
- **Everyone is prejudiced and distrustful** (D-70). Every host hates somebody in their own words, and every station's satire lands on its own contradiction, the behaviour, not the label. The six great houses are **played dead straight** on every station: hosts fear them, flatter them, lie about them or refuse to name them, but no station makes a house the joke.

## The dial

| ID | Station | Genre and format | Home district | Hosts | Main sponsor |
| --- | --- | --- | --- | --- | --- |
| EXT-RAD-001 | **Stoop Radio** | Nineties and early-2000s hip hop, boom-bap, G-funk-era west coast, R&B after midnight | The Hood (MA-02), Old Downtown (MA-01) | Otis "Needle" Whitfield; Tamika "Tee" Rollins | Gold Rim Kings; BLOCKSMITH |
| EXT-RAD-002 | **Ad-Lib** | Current trap and mumble rap, the label's own rotation; idents and sweepers are only ad-libs | New Downtown (MA-03) studio, Hype Row (MA-04) street | DJ Jaxx Foreverr | The label's promotion office (unnamed); Hang Time |
| EXT-RAD-003 | **The Slag Heap** | Hard rock, metal, sludge, foundry blues | The Iron Cradle (MA-15) | Dutch Kowalczyk | Ironmonger Performance; HAMMERHAND |
| EXT-RAD-004 | **The Pension** | Fifties to seventies rock, soul, lounge, surf; "music from when the country worked" | Paradise Strip retirement towers (MA-08), Old Downtown brownstones | Hal "Skipper" Lindqvist; Dot Pemberton | THRIFT KING; Grand Fairway carts (new) |
| EXT-RAD-005 | **Radio La Esclusa** | Reggaetón, cumbia, salsa, corridos, bachata | Latin Town and the Marina (MA-10) | Yadira "La Sirena" Fuentes (days); Tío Benito Arreola (nights) | Casa Solano; Candela Customs |
| EXT-RAD-006 | **Overpass** | City pop, synthwave, phonk, J-rock, instrumental driving music | Little Okinawa (MA-07), El Barrio (MA-11), the Beltway | Mika Arakaki | Yamakaze Speed Lab; Redline Supply |
| EXT-RAD-007 | **Golden Gorge** | Cantonese and Mandarin ballads, opera excerpts, mahjong results, call-in | Chinatown (MA-05) | Auntie Wai (Wai Siu-fong) | Golden Needle Hall; the Gorge Floor herb houses |
| EXT-RAD-008 | **The Cold Room** | Russian-language chanson, prison ballads, nineties Euro-dance, brass | Russia (MA-13), the Docks (MA-12) | Gennady Rusakov; "Night Shift" Stas Velikov | Volga Aviatsiya cargo; the Pier 9 cold stores (new) |
| EXT-RAD-009 | **The Fog Line** | Country, outlaw country, bluegrass, southern rock | Trailer Park (MA-18), the Overgrown Reserve (MA-17), the mountain road (MA-19) | Wade and Earlene Cotter | Mud Pope Outfitters; Tallow & Hide |
| EXT-RAD-010 | **Bottle Service** | House, big-room dance, Latin house, pool-party edits | Paradise Strip (MA-08) | Kai Laurent (pre-recorded); MC Roxanne "Shotgun Rox" Pell | VELVET ROPE; TIDEWRACK; the Rigged Palazzo |
| EXT-RAD-011 | **Quiet Money** | Classical, opera, cool jazz, string quartets | The Billionaire Cliffs (MA-06), New Downtown (MA-03) | Ellery Vandermolen | First Fortuna Trust; Aubertin & Fils |
| EXT-RAD-012 | **The Corner Table** | Crooners, doo-wop, Italian ballads, accordion, mandolin | Little Italy (MA-14) | Nicky Paladino | Sartoria Corvaglia; Starlight Lanes |
| EXT-RAD-013 | **Fortuna Bay Newsradio** | News, traffic, weather, sport, three talk shows | New Downtown (MA-03) | Gail Thornbury; Reid Ostrowski; "Chopper" Phil Danko; Lorna Kettering; Moose Tagliaferro; talk hosts in `03` | First Fortuna Trust; the Bates Foundation; BlackStone Asset Group |

New proper names this package adds (station names, hosts, artists, songs, businesses) are all **[PROPOSAL]**. The station names were screened by web search on 8 December 2026 (exact name plus "radio"); no radio station, show or famous mark with these names turned up. Near-hits are recorded in `99_director_review.md`.

## Station cards

Each card gives: genre and format; home district; hosts; sponsor; who listens; how it changes in Era 2; and the station's own contradiction (the thing its own listeners would roast it for).

### EXT-RAD-001 Stoop Radio [E1/2]
- **Format.** Boom-bap and the nineties, "music made by people who could spell". Mornings are Otis's "Real Hours"; nights after midnight go to slow R&B and dedications. Fridays carry the city's oldest freestyle segment, the Stoop Cypher, judged by Otis, who has never once let a winner be under thirty.
- **Hosts.** Otis "Needle" Whitfield, 54, a mixtape DJ from the era when the Hood had one record store and he ran the back room; Tamika "Tee" Rollins, 31, his producer, who argues with him on air because she knows what the young listeners actually play.
- **Sponsor.** Gold Rim Kings, BLOCKSMITH (Era 2 drops), Shoe-shine thrones.
- **Who listens.** The Hood over forty; Crown block captains in their cars; C-Note, in Chapter 1, to hear whether they still play him. `[STORY: title of C-Note's 1996 single; Stoop Radio plays it in Era 1]`
- **Era 2.** Otis survives the end of the world exactly as he was. He is now angry at robots, at dancing contests ("breaking was ours and now Bates sponsors it"), and at Brain-Linked listeners who call in only to praise Gill Bates. The Stoop Cypher becomes a weekly fixture of the Era 2 dance and battle scene as commentary only. Tee gets her own late show.
- **Contradiction.** Otis preaches "real hip hop" for four hours a day and takes the label's envelope every week to play its acts in the 2 a.m. block he calls "The After Hours Push". He has never said the word "payola" on air, and he plays Lil Glitch at 2 a.m. with a sigh you can hear.

### EXT-RAD-002 Ad-Lib [E1/2]
- **Format.** The label's own station in all but name. Current trap and mumble rap; the station's idents, sweepers, weather jingle and even its traffic bed are nothing but ad-libs. It is the GDD's "radio DJ plays only ad-libs" gag (GDD section 12.3, gag 4), built out to a whole station.
- **Host.** DJ Jaxx Foreverr ("two r's, because one wasn't forever enough"), 22, who talks in hype bursts and reads chart positions from a sheet faxed over every morning.
- **Sponsor.** The label's promotion office (the label is unnamed in canon and stays unnamed here; nobody on air says who owns it); Hang Time; Updraft Athletic.
- **Who listens.** Everyone under twenty-five in the city, according to the station. The plays say so.
- **Era 2.** `[STORY: whether the label survives Clean Bay; its numbers stop on the morning Clean Bay is announced, per the story's Gate 10 draft DOS-89, not yet canon]`. Working proposal: in Era 2 Ad-Lib keeps broadcasting from an empty studio on an automated loop the label paid for a year in advance, and Jaxx comes back on air live only for the Era 2 dance battles, which he calls "content".
- **Contradiction.** "The streets picked these songs." Every number on Ad-Lib comes from a faxed sheet; the station counts its own plays and has never taken a call from a real listener, because the call-in line goes to a voicemail that only accepts ad-libs.

### EXT-RAD-003 The Slag Heap [E1/2]
- **Format.** Hard rock and metal for "the hands that built this city", broadcast from a transmitter shed on top of a slag tip in the Iron Cradle. Rush-hour "Shift Change" blocks, a weekly "Pour Night" of doom metal.
- **Host.** Dutch Kowalczyk, 61, ex-roadie, ex-foundry man, a voice like a gearbox with no oil.
- **Sponsor.** Ironmonger Performance, HAMMERHAND, Deadweight, Slag Bros Armoury (Era 2).
- **Who listens.** Iron Cradle Scrappers, the Iron Hogs MC, scrap crews, and every man in the city who owns a welder and no health insurance.
- **Era 2.** The Slag Heap becomes the unofficial station of the Cradle Death Race and Cradle Carnage (both Era 2, names standing until Rachel rules, XO-37). Dutch calls results without enthusiasm and with a lot of technical detail about welds.
- **Contradiction.** "Music for working men." Dutch has not worked since the foundry closed in '09, draws a disability cheque for a back he throws out only when a job is offered, and plays forty minutes an hour from a bass boat he bought with the station's licence money.

### EXT-RAD-004 The Pension [E1/2]
- **Format.** Fifties to seventies rock, soul, surf and lounge for "the generation that built Fortuna Bay and would like a word". Call-ins, complaints, and a nightly reading of the "Letters to the Editor" the city's papers would not print.
- **Hosts.** Hal "Skipper" Lindqvist, 76, retired insurance adjuster and self-made "yachtsman" with no yacht; Dot Pemberton, 79, his call screener, who talks over him.
- **Sponsor.** THRIFT KING; Grand Fairway Motor Carts (new, [PROPOSAL]); Tallow & Hide; Halberton.
- **Who listens.** The Boomers (the faction and the generation), condo boards on the Strip, every waiting room in the city.
- **Era 2.** Hal is proud the Boomers "held the line" during Clean Bay `[STORY: only if the Boomers' block-warden role is public knowledge by Era 2; working assumption yes, it is on the street (spine 4.4)]`. The Pension now runs armoured-golf-cart classifieds and a weekly "Kids These Days" segment about world bosses, which Hal blames on the schools.
- **Contradiction.** "Nobody wants to work anymore." Hal has not paid full price for anything since 1991, his pension is the station's only income, and every "freedom" he defends on air turns out to be a discount.

### EXT-RAD-005 Radio La Esclusa [E1/2]
- **Format.** Days: reggaetón, cumbia, salsa and gossip with La Sirena. Nights: Tío Benito's corridos, ballads he writes to order for anybody who pays, sung live in the studio with a twelve-string and a tuba player who has not been paid since March.
- **Hosts.** Yadira "La Sirena" Fuentes, 38, gossip and morning chaos, merciless to callers; Tío Benito Arreola, 67, corrido singer and sentimental liar.
- **Sponsor.** Casa Solano, Candela Customs, Thunder Alley Powerboats, Imperial Vault.
- **Who listens.** Latin Town and the Marina, every boat in the canals, half the Paradise Strip kitchens.
- **Era 2.** Benito's corridos now cover world bosses and blood feuds (he writes them for the winner and the loser on the same night, for the same fee). La Sirena gets a Brain-Linked caller every morning who can only praise Gill Bates, and she keeps him on air for twenty minutes to insult him while he thanks her.
- **The Eclipse, played straight.** Benito has written corridos for every crew in the city. The one he wrote for the Eclipse came back unopened with a polite note and the fee paid in full. He has never sung it, and he never names Ambrose on air.
- **Contradiction.** La Esclusa calls itself "the voice of the barrio, against the people who sell it". It sells corrido slots to the people who sell it, at three tiers, and Benito's "true ballads of the street" are written from the payer's own notes.

### EXT-RAD-006 Overpass [E1/2]
- **Format.** City pop, synthwave, phonk and J-rock for driving at night; slow talk, long instrumentals; a two-in-the-morning "Hazard Lights" block of mountain-road tributes and crash reports.
- **Host.** Mika Arakaki, 29, Little Okinawa, the voice every racer in the city listens to at 3 a.m.
- **Sponsor.** Yamakaze Speed Lab, Redline Supply, Kazekiri, COLD SHOULDER, Kaze Motors.
- **Who listens.** Street racers, getaway drivers, cabbies, the Kuro-Kai's drivers, Ryo `[STORY: whether Ryo listens on air; flavour only]`.
- **Era 2.** The Beltway at night becomes the Night Ring (SB-023, Era 2); Mika reads which pull-offs are busy, which crews are out and the week's names on the Wall. She refuses to say Night Ring on air for the first month ("it's the Beltway, it's always been the Beltway").
- **Contradiction.** "Respect the road. Nobody races in traffic." Mika reads police positions on air every night "as a traffic service", two minutes late so it is legal, which is exactly how long a racer needs.

### EXT-RAD-007 Golden Gorge [E1/2]
- **Format.** Cantonese and Mandarin ballads, opera excerpts, the evening mahjong results, the "Face" call-in on family shame and money.
- **Host.** Auntie Wai (Wai Siu-fong), 63, ran the gorge floor's biggest tea house for thirty years and now runs everyone's business on air.
- **Sponsor.** Golden Needle Hall; the gorge floor's herb houses; Neon Two-Stroke; Frostline Jewellers.
- **Who listens.** Chinatown, Hype Row's shop owners, every grandmother on the gorge, and the Red Lotus's drivers, who are not allowed to call in.
- **The Red Lotus, played straight.** Auntie never names the house. When a caller does, she plays a three-minute opera aria over the rest of his call.
- **Era 2.** The mahjong results now include the Bolt Club's odds. Auntie blames the end of the world on "people who don't save", and gives advice on world bosses as she gave it on sons-in-law.
- **Contradiction.** Auntie lectures the city on honesty and face every evening, and her mahjong results double as a betting sheet: the "lucky numbers" she reads at nine are the night's lines.

### EXT-RAD-008 The Cold Room [E1/2]
- **Format.** Russian-language chanson (prison ballads about mothers, trains and betrayal), nineties Euro-dance, brass bands, sport in the commentator's style. The host speaks English to the city and Russian to his people, and says different things in each.
- **Hosts.** Gennady Rusakov, 66, once a sports commentator "for a station that no longer exists, in a country that no longer exists"; "Night Shift" Stas Velikov, 40, overnights, reads freighter arrivals and cold-store temperatures as if they were poetry.
- **Sponsor.** Volga Aviatsiya (cargo charter); the Pier 9 Cold Stores (new, [PROPOSAL]); Silber-Stern; the Bratva's legitimate meatpacking is **never** named on air.
- **Who listens.** Russia, the Docks night shift, the Bratva's drivers, every Eastern European cab in the city.
- **The Volkov Bratva, played straight.** Gennady mentions the Pakhan's family only to wish it health. In Era 1, after the mountain-road crash, he dedicates one song a week "to a young man who will walk again" and never says who. `[STORY: plays only after Lev's crash (Ryo's Chapter 1); may Gennady say Lev's name? default no]`
- **Era 2.** Stas reads the arrival of things from the Trench the way he read freighters. Gennady blames the end of the world on the Americans and on the Chinese, in rotation, by day of the week.
- **Contradiction.** Gennady weeps on air for the Soviet Union every Sunday; he left it in a fishing boat, sued it, and will not set foot in his own embassy.

### EXT-RAD-009 The Fog Line [E1/2]
- **Format.** Country, outlaw country, bluegrass, southern rock, the "Holler Hour" call-in, hunting reports, the mountain-road weather.
- **Hosts.** Wade Cotter, 52, and Earlene Cotter, 49, married, live on air from a trailer studio in the Trailer Park; they fight, reconcile and fight again within a song.
- **Sponsor.** Mud Pope Outfitters; Tallow & Hide; Crossfire General; Moline Greenfield; the Poacher's Butcher Shop.
- **Who listens.** The Trailer Park, the Reserve's lodges, long-haul drivers on the mountain road, hunters, and the Iron Hogs on the way out of town.
- **Era 2.** Hunting reports become world-boss reports (sightings, tracks, the smell), never markers: a crate of bait in the Reserve "smelt like the inside of a tyre". Wade thinks every world boss is a federal plot; Earlene wants to mount one over the couch.
- **Contradiction.** The Fog Line hates the government, handouts and "city people telling us how to live", runs on a public broadcasting grant Earlene fills out every spring, and Wade's disability is the second-best-paid job in the trailer.

### EXT-RAD-010 Bottle Service [E1/2]
- **Format.** House, big-room dance, pool-party edits; four "drops" an hour whether the song has one or not; live from a cabana on the Pleasure Pier every weekend night.
- **Hosts.** Kai Laurent, the superstar DJ who has not been in the city for three years (every link is pre-recorded in a hotel room somewhere and occasionally refers to the wrong city); MC Roxanne "Shotgun Rox" Pell, 30, the live voice, who does all the actual work and resents it.
- **Sponsor.** VELVET ROPE; TIDEWRACK; the Rigged Palazzo; Toro Furioso; Scuderia Corsica.
- **Who listens.** Las Tóxicas, the Rugpull Boyz, Alpha Swole, every promoter on the Strip, and anyone stuck in traffic behind them.
- **Era 2.** Era 2 nightlife (SB-047 After Dark is declined; the clubs stand as world in both eras) gets door reports and VIP-list gossip; Rox reads which clubs have been "Moved Due To High Crime" (C.13) as if they were openings.
- **Contradiction.** "Music is love, music is for everybody." Bottle Service's whole format is a velvet rope: the guest list is read on air so everyone not on it knows.

### EXT-RAD-011 Quiet Money [E1/2]
- **Format.** Classical, opera, cool jazz, quartets. Two minutes of music between four minutes of advertising for things no listener asks the price of. Market close read like a eulogy.
- **Host.** Ellery Vandermolen, "seventy, or thereabouts", old-money voice, has never once said a number above ten on air.
- **Sponsor.** First Fortuna Trust, Aubertin & Fils, Vespera Crown, Lürhaven Werft, Gulfwind Aerospace, the Bates Foundation.
- **Who listens.** The Billionaire Cliffs, New Downtown's corner offices, private jets on approach, and the help, who are not supposed to.
- **Era 2.** After the foreclosures of the Purge `[STORY: how many Cliffs families survive the Purge; working assumption: "some, and quietly"]`, Ellery reads the Cliffs' empty compounds as "estates in transition". In Era 2 the station sells private islands as if they were sonatas.
- **Contradiction.** "Music for people who never need to ask." The station has the most advertising per hour of any on the dial, because its audience buys everything it hears.

### EXT-RAD-012 The Corner Table [E1/2]
- **Format.** Crooners, doo-wop, Italian ballads, mandolin, accordion. "Remembrances" every evening: obituaries read like love letters, many of them for men who died in "accidents".
- **Host.** Nicky Paladino, 68, born over a bakery on the espresso court; calls everyone "family".
- **Sponsor.** Sartoria Corvaglia; Starlight Lanes; Aquamarina Lago; the espresso court's cafés; Gulf Coast Ironhull.
- **Who listens.** Little Italy, the dock union's old men, every pizzeria kitchen in the city, and widows.
- **The Castellano Commission, played straight.** Nicky never names the Commission, never jokes about the don, and reads the Castellano family's notices first and slowest. When the war with the Bratva starts, he plays one song for both sides "so nobody can say".
- **Era 2.** Remembrances get longer. Nicky now reads world-boss deaths in the same voice, which he insists is respect.
- **Contradiction.** "Family. Respect. The old ways." Nicky sells his listeners' birthdays, addresses and widows' pensions to a "union outreach" mailing list for a cut, and reads the union pension's "unfortunate shortfall" news in the same tender voice as the obituaries.

### EXT-RAD-013 Fortuna Bay Newsradio [E1/2]
- **Format.** Rolling news, the 60-second top-of-hour bulletin every station takes, traffic and weather on the tens, sport at quarter past, and three talk shows (see `03_talk_shows.md`): **Principal** (finance, for the Cliffs), **Static on the Mesa** (conspiracy, from Sector 51's outskirts) and **The Boundary Hour** (self-help).
- **Hosts.** Gail Thornbury (morning anchor, unflappable, has read four mayors' scandals in the same voice); Reid Ostrowski (afternoons, keeps trying to be an investigative reporter and is always cut to ads); "Chopper" Phil Danko (traffic, from a helicopter he insists is leased "from a private security partner"); Lorna Kettering (weather); Moose Tagliaferro (sport).
- **Sponsor.** First Fortuna Trust; the Bates Foundation; BlackStone Asset Group; the Mayor's office's public-service spots.
- **Era 2.** The newsroom keeps reading the news in the same calm format while the news becomes giant sharks, robot fights and blood feuds. "Chopper" Phil's helicopter is no longer leased by anyone `[STORY: who pays BlackStone after the postgame is open, XQ-41/ED-152; Phil never says]`.
- **Contradiction.** "Independent news for an independent city." Newsradio's three biggest sponsors are the bank, the Bates Foundation and the private army it reports on, and every bulletin's spin follows the sponsor's.
