# T-004 brief: Fortuna Bay radio stations, DJ banter and in-world ad scripts

*Paths are relative to `projects/fortuna-bay/`. Budget: a full session of about 4 to 5 hours. Read `RULES.md` first; it binds this task.*

## Goal

Open-world crime games live on their car radio and their fake ads. Fortuna Bay has none designed yet; the GDD only mentions that radio DJs report feuds and that one station plays only ad-libs. Write a complete **[PROPOSAL]** radio package: stations, hosts, playlists of original fictional songs and artists, DJ links, call-in segments, news bulletins, and parody ads for the world's fictional companies. It goes to Rachel and the story thread as a proposal; it changes no canon.

## Sources

- Passdown Part B in full (tone 3.1 to 3.4 matters more here than anywhere: this is written comedy and voice). The tone bible's three-question test (3.1) applies to every line.
- `sources/gdd/Fortuna_Bay_Master_GDD_v2_12.pdf`: search it (`pdftotext`, then grep) for radio, DJ, broadcast, Bates, Brain-Link, the factions and the districts, for things worth advertising and reporting.
- `sources/gdd/appendix_c_rough_concepts_v2_12.md` and `appendix_d_era2_sandbox_content_v1.md` for Era 2 products and events (Brain-Link tiers, the web store, Fashion Week, Release Day, the Night Ring).
- `sources/fashion/fortuna_bay_fashion_road_to_100_prompt.md` and `sources/vehicles/fortuna_bay_vehicle_roster_v3.xlsx` (Brand Decoder Codex sheet) for brands that can buy airtime. Use only names already there or new original ones you run through the likeness test.

## Rules specific to this task

- **Era split.** Every station has an Era 1 rotation and an Era 2 rotation. Era 1 shows nothing sci-fi or supernatural: Brain-Link is a product and a rumour there, never a visible marvel.
- **Story facts are read-only.** News bulletins may report what the passdown says happened in the world, in the world's own spin, but must not reveal a story beat early, invent a plot event, or decide an open question. When a bulletin needs a story fact the sources do not give, leave a slot such as `[STORY: outcome of …]` and list it in the review sheet.
- **Real people.** Parodies stay fictional under their own names. No real musicians, songs, lyrics, stations or slogans. Genre is fine; likeness is not.
- **Never sanitise.** Profanity, prejudice and ugly opinions where the host would have them. Flag hesitations; do not cut them. C-Note's hatred of mumble rap and the Hood's ad-lib station are good starting points.
- ID prefix: `EXT-RAD-###` for stations and segments, `EXT-AD-###` for ads, `EXT-SONG-###` for songs.

## Deliverables (branch `task/T-004-radio`, folder `radio/`)

1. `00_overview.md`: 10 to 14 stations (genre, format, home district, host roster, sponsor, who listens, how it changes in Era 2, the station's own contradiction).
2. `01_<station>.md`, one file per station: the host's voice card (how they talk, swear, who they hate), 25+ original fictional song titles with fictional artists, 30+ DJ links, two call-in segments, and station idents.
3. `02_news.md`: the news format and 40+ bulletins (traffic, crime, weather, markets, sports, Troop 66 cookie season, Bates Foundation PR), each tagged with the era and any story slot.
4. `03_talk_shows.md`: three talk shows (for example a finance show for the Billionaire Cliffs, a conspiracy call-in from Sector 51's outskirts, a self-help show), each with a 10-minute segment script.
5. `04_ads.md`: 60+ ads, 20 to 45 seconds each, full script with voices and sound cues. Cover the fictional fashion houses, car makers, Bates Chemicals & Pharmaceuticals and Brain-Link (Era 1 and Era 2 versions), First Fortuna Trust, BlackStone, the Peninsula Club's legitimate front, district businesses from the sources, and in-world services. Each ad ends with a tagline that passes the likeness test.
6. `05_reactive_lines.md`: 50+ short DJ lines that react to what the player did (a crime wave in a district, a race won, a boss killed, a house war), keyed to the trigger, for both eras.
7. `06_index.csv`: every station, segment, ad and song with ID, era, length, characters named, flags.
8. `99_director_review.md`: per `RULES.md` rule 12, plus every story slot left open.
