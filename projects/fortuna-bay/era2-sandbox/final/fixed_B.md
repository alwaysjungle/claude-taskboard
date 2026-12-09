# Idea man B: games, racing and the garage (SB-017 to SB-032)

Proposals only. Nothing here is canon until the critics or Rachel adopt it. Built on GDD v2.12 Section 8, Appendix C v2.12 (C.5, C.6, C.8 to C.11) and the map ledger (MI-061 to MI-090, MI-112 to MI-116). Every name below is original; where the GDD itself uses a line or term that is close to a real game, the entry flags it.

## Index

| ID | Title | One line |
| --- | --- | --- |
| SB-017 | Concrete Jam: The Six Buttons | The arcade core: turbo, shove, steal, alley-oop, goaltend, and a turbo meter that is the whole game, learnable in a minute, with frame-tight mastery underneath. |
| SB-018 | Smoke Alarm, Five Alarm | The heating-up and on-fire streak rebuilt with an original announcer, original catchphrases (replacing the GDD's real-game lines), hot spots and a backboard-shatter finisher. |
| SB-019 | The Scoreboard Codes | Secret codes punched into the scoreboard before tip-off (big heads, paper players, iron ball) and 24 secret players unlocked by rumour, never by menu. |
| SB-020 | The Playbook and the Crew | A streetball crew builder: eight ratings, chemistry links, called plays on the D-pad, and a Kit Rating that sits inside a band so gear matters without killing the arcade feel. |
| SB-021 | The Blacktop Tour | Nine courts across the city, each with a live gimmick, a season of promotion and relegation, and a court you build and paint at your own base. |
| SB-022 | Nerve | The duel bar made deep: drafting, near-misses, wall scrapes, traffic weaving, and rivals whose nerve breaks in their own way. |
| SB-023 | The Night Ring | An elevated night expressway on the Beltway with loops, ramps, a bridge and six pull-offs where the crews park, smoke and wait to be challenged. |
| SB-024 | The Thousand Plates | 48 crews with numbered members and leaders, 640 named racers with readable builds, and 30 Strays who only appear under conditions. |
| SB-025 | More Than Duels | Seven race formats on the same streets: crew battles, drag, drift, touge, top-speed runs, the cannonball and the gauntlet. |
| SB-026 | Names on the Wall | A rep and title system: your driver earns titles, your car earns a name, and the pull-offs talk about both. |
| SB-027 | The Bay | Part-by-part installs on an exploded view, engine and drivetrain swaps, and every bolt with a condition. |
| SB-028 | The Tune Sheet | A dyno, tuning sliders, telemetry and a test track, with setups saved and traded as paper tune cards. |
| SB-029 | The Body Shop | Kits, widebodies, a layered livery editor, rims, interiors, gauges and exhaust notes, each with a cost and some with a stat. |
| SB-030 | The Makers | Eight original parts brands with founders, rivalries, a house sound and a philosophy, so a build says who you are. |
| SB-031 | The Welder's Table | The Bolt Club bot builder: weight classes, frames, servos, weapons, and a punch-card brain the player programs. |
| SB-032 | The Other Circuits | Four disciplines the city lacks: harbour powerboat runs, pylon air racing under the bridges, motorbike stunt trials and the drift court, each with its own ladder. |

---

## Concrete Jam

### SB-017 Concrete Jam: The Six Buttons
**Area.** Concrete Jam (GDD Section 8, "Concrete Jam: 3v3 Arcade Streetball Tournament"); C.8 (Kit Rating); C.10 Hang Time.
**Era.** Era 2 (D-67). Era 1 keeps the Old Downtown 3v3 Pickup as a grounded street hustle (Section 10, Era 1 taste-tests): normal gravity, no fire, no codes.
**The pitch.** You know what would be cool if the streetball game played like the classic arcade cabinets, six buttons and a turbo meter, so anyone can dunk in a minute, but the best players live inside the turbo meter for fifty hours?
**How it plays.**
- **Format.** 3v3 to 21, or four 2-minute quarters (Section 8 keeps 3v3). **2-on-2** is a headline ranked mode beside 3v3 (the purest arcade format), and a 2-on-2 **Cutthroat** variant exists for duels and quick hustles.
- **The six buttons.** Shoot/Block, Pass/Steal, Turbo (hold), Shove (Turbo plus Pass/Steal on defence), Call (the D-pad, SB-020), Taunt. On offence Shoot is shoot; on defence it is block. That is the whole controller.
- **The turbo meter.** One bar per player, drains while held, refills when released. Turbo makes everything bigger: faster running, higher dunks, harder shoves, steals that succeed more. Empty turbo means you are slow and every shove you try is weak. The game is turbo economy.
- **Shove.** The GDD's "two-button asphalt shove" is the defensive weapon. A shove with turbo knocks the ball loose; a shove on a shooter mid-jump is a foul the ref only calls if he has been paid (SB-021). Shove has a 1.2-second recovery, so whiffing one leaves you open.
- **Alley-oop.** Pass to a teammate who is in the air with turbo: a two-press combo. Timing window 8 frames for a clean oop, 4 frames for a "double-pump oop" that cannot be blocked.
- **Goaltending.** Blocking a ball on the way down counts the bucket. Experts bait goaltends with lob shots.
- **Dunks.** Turbo plus Shoot inside the dunk zone. Dunk height scales with turbo left, the player's Dunk rating and gear (shoes). The GDD's 35-foot moon-gravity dunks are Era 2 normal.
- **Shot release.** A shot is better when released at the top of the jump. A small arc on the shooter's head shows the window, and it shrinks as the player gets tired (low turbo).
**Layers.**
- *Minute one:* hold Turbo, press Shoot near the rim, dunk. Press Shove when they have the ball.
- *Hour ten:* feathering turbo (tap rather than hold) to keep a reserve; shoving only when the opponent's turbo is empty; lob-baiting goaltends.
- *Hour fifty:* the 4-frame oop, "shove-cancel" (start a shove and cancel it into a steal to bait a pass), dunk-zone geometry per court, reading the opponent's turbo bar and timing your press to their empty moment. Frame-tight, as Section 8 asks.
- *Customization:* button layout, turbo hold or toggle, shot-arc display on or off (off gives a small Rep bonus in ranked), and every player, crew, court and outfit (SB-020, SB-021).
**Money and links.** Buy-ins are duffel bags at a cage (MI-112). Shoes, sleeves and jerseys from Hang Time (C.10) change ratings (SB-020). Injuries carry into the open world (Section 8: "injured starters stay bruised").
**Second take.** I first wrote a full simulation control scheme with post moves and dribble sticks. That is a different game. Six buttons and a turbo meter is what the arcade style is, and depth comes from timing, not inputs.
**Canon and originality check.** Mechanics in the arcade genre (turbo, shove, oops) are common to the genre, not a brand. No real game's name, players or teams. Era 1 pickup stays grounded. Troop 66's Thin Mint Mafia stay opponents only (no recruiting, SB-019).

### SB-018 Smoke Alarm, Five Alarm
**Area.** Concrete Jam's streak system (GDD Section 8: "HE'S HEATING UP", "HE'S ON FIRE" mode, backboard-shatter TKO), its announcer and its hot spots.
**Era.** Era 2.
**The pitch.** You know what would be cool if the on-fire streak had an original voice, a preacher on a megaphone yelling "SMOKE ALARM!", and the court itself caught fire with you?
**How it plays.**
- **Originality flag.** The GDD's current lines "HE'S HEATING UP", "HE'S ON FIRE" and "BOOMSHAKALAKA" are the real arcade game's signature catchphrases. Replace them with the lines below, and rename the mode.
- **The announcer.** **The Reverend Rimshot**, a defrocked street preacher who calls every Gold Cage game through a dented bullhorn from the roof of a lowrider, and gets louder the more you pay him. Era 2 only. Original lines:
  - Two in a row: **"SMOKE ALARM! SMOKE ALARM!"** (the heating-up call)
  - Three in a row: **"FIVE ALARM! SOMEBODY CALL THE CITY!"** (the on-fire call)
  - Big dunk: **"PUT IT ON THE COLLECTION PLATE!"**, **"THAT'S A TITHE!"**, **"WHO OWNS THE RIM? NOT YOU!"**
  - Block: **"DENIED AT THE DOOR!"**, **"NOT IN THIS CHURCH!"**
  - Backboard shatter: **"GLASS IN THE OFFERING!"**
  - Shove: **"CHECK HIS INSURANCE!"**
  - Comeback: **"LAZARUS! LAZARUS!"**
  - He has 300 lines, district jokes and a line for every gang.
- **Five Alarm mode.** Three straight buckets by one player without the other team scoring. While on Five Alarm: unlimited turbo, shots hit more, the ball trails sparks, the net smoulders. It ends when the other team scores or after four of your buckets. As in the GDD, a third Five Alarm dunk in a row shatters the reinforced backboard for an instant TKO.
- **Smoke Alarm (heating up).** Two in a row raises the shooter's ratings a step and lights his shoe soles. A defender who blocks him puts it out ("FIRE DEPARTMENT!").
- **Team Fire.** New: if all three players score in sequence without the opponent scoring, the whole team goes Five Alarm for 20 seconds. Rare, and the reason to pass.
- **Hot spots.** Twice a quarter a hot spot (a painted manhole cover, a puddle, a spray-painted star, depending on the court) glows somewhere on the floor. A shot made from it is worth 4, 5 or 9 points (the 9 is rare, on the half-court logo). Courts place them differently (SB-021).
- **Put it out.** Defence counters: shoving a Five Alarm player to the ground ends it; an "Ice Pack" taunt timed right drains it faster.
**Layers.**
- *Minute one:* score three in a row, see fire, laugh.
- *Hour ten:* feeding one player to get him to Smoke Alarm; saving hot-spot shots for him.
- *Hour fifty:* team-fire routing, denying the opponent's hot player by shoving a teammate into his lane, shatter-TKO setups.
- *Customization:* announcer volume, a second announcer track you buy (**Sister Swish**, his ex-wife, who calls games at the women's tour courts), and fire colours bought at Hang Time ("blue flame", "money green", "chrome smoke").
**Money and links.** Pay the Reverend $5k to be partisan for one game (he hypes you and boos the opponent; crowd morale is a small stat). Fire-colour packs are a sink. Links SB-017, SB-021, MI-064 (crowds judge).
**Second take.** I first kept "HE'S ON FIRE" because it is iconic. It is iconic because it is someone else's. An original voice is worth more.
**Canon and originality check.** Replaces three real catchphrases with originals. The Reverend is fictional. Era 2 only.

### SB-019 The Scoreboard Codes
**Area.** Concrete Jam secrets: codes and secret players.
**Era.** Era 2. In Era 1 the old scoreboards stand dark.
**The pitch.** You know what would be cool if before tip-off you could punch a three-digit code into the court's rusted scoreboard dial, and the whole game changed: giant heads, paper players, an iron ball?
**How it plays.**
- **The dial.** Each court has an old pre-game scoreboard with three rotary dials. Before the jump ball, both teams can enter one code each. Codes are never listed in a menu. You learn them from rumour: chalk on a court wall, a payphone recording, a Hang Time receipt with numbers on the back, a loser who pays you in a code.
- **24 codes (examples).** 
  - **Head Case** (big heads; the GDD-classic genre gag, original name)
  - **Paper Route** (players are flat cardboard cut-outs; shoves blow them over)
  - **Iron Ball** (a cast-iron ball; shots are slow, dunks crack the rim)
  - **Ice Rink** (the court is wet; every turn slides)
  - **Low Ceiling** (no dunks; jumpers only)
  - **Blackout** (the court lights go out; only the ball and players' shoes glow)
  - **No Rules** (fouls never called, shoves knock players into the crowd)
  - **Tiny Town** (all players at half size; the rim stays)
  - **Hot Floor** (every spot is a hot spot)
  - **Grandpa Mode** (everyone moves at Meemaw Ethel speed; a nod to Citizen Strike)
  - **Instant Fire** (Five Alarm from the first bucket)
  - **Moon** (zero gravity hang time; only works if a Disguised Alien is on either team)
- **Codes as stakes.** Ranked games allow no codes. Hustle games let the challenger pick, so a hustler sets up a game with a code he has practised.
- **24 secret players.** Unlocked by finding them and beating them in their place, never by menu. They join your bench (SB-020). Examples:
  - **The Night Clerk** (C.12): found shooting free throws alone in the Alibi Gothic's ballroom at 4 AM; 99 Pass, 10 Dunk.
  - **The Doorman** (the Bolt Club's doorman robot, C.5): beat it at Sunken Station Zero; cannot jump, shoves like a truck.
  - **Kevin** (the Disguised Alien from "Zorg & Kevin", Section 8): beat the Fellow Earth Hoopers; floats.
  - **Uncle Slag** (Section 8): only at the Slaughterbowl; plays in a wheelchair rig with a ram plate.
  - **The Reverend Rimshot** himself (SB-018): beat his bet on his own court.
  - **The Mayor** (the one on TV in C.13): found only at the Gold Cage on election night, once per in-game year; he dribbles under riot shields.
  - **Corbin Rook's butler** (Section 8's sky-hooking butler): beat Rookwood Manor's secret apex team.
  - **A shirtless Bolt Club boss**, **a Brain-Linked accountant** who screams while he plays, **a Flying Napoleon** stuntman who can be thrown at the rim.
  - **Never Troop 66.** The Thin Mint Mafia stay undefeated secret bosses you play against. You cannot recruit a scout (fixed limit).
**Layers.**
- *Minute one:* someone tells you a code; you see big heads.
- *Hour ten:* collecting codes and learning which suit your crew.
- *Hour fifty:* code meta in hustle games, completing the 24-player bench, the "no codes, no shot arc" ranked ladder.
- *Customization:* a crew picks a "house code" for its home court (SB-021).
**Money and links.** Codes can be sold (a code written on a napkin is an item you can trade at MI-077's swap meet). Secret players' signature shoes go on the sneaker wall (Section 7).
**Second take.** I first put codes on a screen. A rusted dial makes entering one a physical secret, which matches the GDD's "no hand-holding" rule.
**Canon and originality check.** Code mechanics are a genre trope; the names are original. No Troop 66 recruiting. The Mayor stays a fictional character. Era 2 only (aliens, robots).

### SB-020 The Playbook and the Crew
**Area.** Concrete Jam roster depth ("deep roster scouting, salary/bribe cap management", Section 8); C.8 Kit Rating; C.10 Hang Time.
**Era.** Era 2.
**The pitch.** You know what would be cool if you built a three-man crew from anyone on the street, with eight ratings, chemistry between friends and a playbook you call with the D-pad, and gear pushed you up but never out of reach of good play?
**How it plays.**
- **Eight ratings, 1 to 10.** Speed, Turbo, Three, Dunk, Pass, Steal, Block, Power (shove). Plus a hidden ninth, **Clutch**, that shows only in the last 30 seconds.
- **Recruit anyone.** Any adult NPC in the city can be scouted: watch them play at a court (a rating card fills in as you watch) and offer cash, a favour or a pair of shoes. Same rule as the pimp empire's recruit-anyone (C.1). Gang players may cost Rep with their gang. Salary cap: the crew's total wages per game cannot pass a limit set by the tour tier, and bribes to refs count against it (Section 8).
- **Player creator.** Make your own player (or your protagonist): face, height (5'6" to 7'2"; taller trades speed for block), build, and 30 points to spread. Your own player levels by playing.
- **Chemistry.** Players who have played 20 games together get a link (shown as a chain on the crew card). Linked players' passes are faster and their oops have wider windows. Some pairs have **rivalry** instead (two members of rival gangs) and refuse to pass to each other on bad days.
- **Playbook.** Up to six plays, each called with a D-pad direction: Pick and Roll, Give and Go, Back Door Cut, Iso (clear out), Sky Lane (set up an oop), Fake Hand-off. Plays are bought from old heads at courts (like MI-072's skate teachers) or written by you on a whiteboard in your base. Calling a play shows a faint route line for your teammates; the AI runs it, and running it well is on you.
- **Kit Rating, the arcade way (C.8).** Gear raises ratings, but each bracket has a **band**: a Kit Rating range. Inside the band, gear adds up to +2 per rating. Above the band your extra gear is ignored. Below it, the gap costs ratings (C.8's penalty). So at the top of the tour everyone is fully kitted, and the arcade skill decides. Gear gates the bracket, skill wins the game.
- **Gear slots.** Shoes (Speed, Dunk), sleeves (Three), jersey (crew morale), wristbands (Steal), knee brace (Power, fewer injuries), headband (Turbo refill). Each piece creases or wears.
**Layers.**
- *Minute one:* pick three good players and play.
- *Hour ten:* building chemistry, finding the plays that suit your crew, scouting cheap NPCs who are secretly good (the night-shift nurse with 9 Three).
- *Hour fifty:* a cap-perfect roster, a custom playbook, rivalry management, matching a crew to each court's gimmick.
- *Customization:* name, logo, colours (from Cut & Sew, C.10), uniforms, player looks, the playbook, the bench order and a "walkout song" for the crew.
**Money and links.** Wages and bribes (C.6), gear (C.8, C.10). A crew can be invaded on its way to a final (C.2) if it carries the buy-in. Players' injuries need back-alley clinics (Section 8).
**Second take.** I first let gear stack without limit, as C.8 says. In an arcade game that turns into a stat check and kills the fun. Bands keep C.8's gate (you cannot enter the top bracket stock) while keeping the final game about play.
**Canon and originality check.** C.8's "a stock player against a fully kitted champion loses" still holds below the band. Recruit-anyone is adults only. No real players or teams.

### SB-021 The Blacktop Tour
**Area.** Concrete Jam venues and seasons; GDD Section 8 (the Gold Cage, gang squads); map ideas MI-064 and MI-081.
**Era.** Era 2. The courts stand as ordinary courts in Era 1.
**The pitch.** You know what would be cool if the tour moved across nine courts, each with a gimmick that changed how you play, and your own base had a court you built and painted?
**How it plays.**
- **The nine courts.** Each has its own hot-spot pattern and a live hazard.
  1. **The Gold Cage** (The Rich Ghetto, Old Downtown): the GDD's home court, lowriders bouncing on the baseline; a hydraulic hop at the wrong moment tips a loose ball back in play.
  2. **The Pier Court** (the Docks): a court on a pier; when the tide is in, spray wets the low block, and a ball out of bounds is gone (lose a possession).
  3. **The Roof** (New Downtown): a tower-top court with wind that pushes long shots; a gust indicator on the flag.
  4. **The Platform** (Sunken Station Zero edge, The Underground): an abandoned platform; a train passes every 90 seconds and shakes the rim.
  5. **The Lot** (El Barrio): a parking-lot court; parked cars are the sideline and a shove into one sets off its alarm (crowd boost to the shover).
  6. **The Cage Yard** (Iron Cradle): a chain-link cage over scrap; no out of bounds, shoves into the fence bounce back.
  7. **Boardwalk Court** (Paradise Strip): beach sand drifts on the court; dribbles die in the sand patches.
  8. **The Pit** (Chinatown): a sunken court under neon; the steam from vents hides players for a moment.
  9. **Rookwood Court** (Rookwood Manor grounds): the secret apex, crows on the backboard. Only after beating every Real Deal crew.
- **Seasons.** A season is 12 in-game weeks. Three divisions (Open, Contender, Real Deal) match Section 8's tiers. The top two crews in a division go up, the bottom two go down. Season finals at the Gold Cage, buy-in by duffel bag (MI-112).
- **Refs.** Each court's ref has a price. Paying him moves foul calls your way. The opponent can outbid you. A ref paid by both sides calls nothing.
- **Your court.** A base court (a Medium base yard or a skyscraper roof floor, C.3): choose the surface (asphalt, wood, glass, sand), paint the lines and logo, place hot spots, set a house code (SB-019), set lighting and a crowd stand. Host games there: visitors pay to get in, and your court can be invaded during a hosted game (C.2).
- **Hustles.** Outside the tour, any court has pickup players to hustle for cash at any time.
**Layers.**
- *Minute one:* play at the nearest court.
- *Hour ten:* learn each court's gimmick and which of your players fits it.
- *Hour fifty:* a promoted crew in the Real Deal division, ref economics, home-court building that favours your crew's style.
- *Customization:* the base court in full.
**Money and links.** Buy-ins, ref bribes, court building costs (surface $40k to $2M for glass). Hosted games earn gate money. Links C.3, C.6, MI-064, MI-081.
**Second take.** I first had one court, the Gold Cage. The tour across the city sends players into every district, which is what C.13 and the map want.
**Canon and originality check.** Rookwood is the Night Stalker's manor, so entering its grounds normally triggers Tier 6 (Section 7); here the court invitation is the one exception and only after the apex unlock, otherwise the rule holds. Courts are placed by the map program. Era 2 only.

## Street racing

### SB-022 Nerve
**Area.** The duel's Nerve bar (C.11: "each driver has a Nerve bar that drains while they trail ... first to empty loses"); GDD Section 8 Midnight High-Beam Street Racing.
**Era.** Era 2. Ryo's Era 1 story races are untouched (C.11).
**The pitch.** You know what would be cool if the Nerve bar was more than distance, so a driver who scrapes a wall, misses a truck by an inch or sits in your slipstream gains or loses nerve, and every rival breaks in his own way?
**How it plays.**
- **The base rule (C.11).** Whoever trails loses Nerve. The bigger the gap, the faster it drains. First to zero loses.
- **What else moves Nerve.**
  - **Wall scrape:** lose 4% at once, more at speed.
  - **Traffic hit:** lose 8%; a head-on with a semi ends the duel.
  - **Near-miss:** passing a traffic car within 30 cm at over 150 km/h **restores** 2%, and drains the rival 1% (they saw it).
  - **Draft:** sitting in the leader's slipstream for 3 seconds stops your drain and starts draining *theirs* slowly ("he's in my mirror").
  - **Clean overtake:** passing back into the lead with no contact drains the overtaken driver 5%.
  - **Flash and hold:** flashing high-beams while trailing close drains the leader a little but warns the police.
- **Rival personalities.** Every rival has a Nerve **temper**:
  - **Ice:** drains slowly, never panics.
  - **Hothead:** drains fast after a wall scrape, but gains nerve when he hits you.
  - **Ghost:** almost immune to drafting; vanishes into traffic.
  - **Bully:** gains Nerve from contact, so do not let him near you.
  - **Choker:** strong for 60 seconds, then collapses.
  - **Showman:** loses Nerve if he is not near-missing traffic, so he takes risks.
  Each rival card shows the temper once you have raced him (SB-024).
- **Last Breath.** At under 10% Nerve, a driver gets a 5-second surge (better grip, small speed) once per duel. Experts save fights for after the rival's Last Breath.
- **Cops.** A duel through a Hot Block (C.13) adds police; a squad car's lights on your tail drains both drivers.
**Layers.**
- *Minute one:* stay ahead, don't hit things.
- *Hour ten:* use drafts and near-misses on purpose; learn tempers.
- *Hour fifty:* "nerve routing" (choosing the busiest lanes for near-miss chains), baiting a Bully into a wall, timing a pass after a Choker's minute, defending against drafts with lane-weaves.
- *Customization:* a HUD option (classic bar, or no bar with only the rival's brake lights flickering as his nerve goes, for a Rep bonus).
**Money and links.** Nerve-boosting gear: a lucky charm hung from the mirror (cosmetic plus 1% start), a seat that cuts wall-scrape loss (C.9 chassis). Pink slips at stake (C.11).
**Second take.** I first made Nerve pure distance, as C.11 has it. That makes the leader win by default. Near-misses and drafting let the trailing driver fight.
**Canon and originality check.** The duel bar is a genre mechanic; "Nerve", tempers and Last Breath are original. Builds on C.11 without changing its rule.

### SB-023 The Night Ring
**Area.** Street racing's map: an elevated expressway built on the Beltway (FG-32, map baseline), its loops and its gathering places.
**Era.** Era 2 for racing. The expressway is ordinary road in Era 1.
**The pitch.** You know what would be cool if the city had an elevated expressway ring at night, with loops, ramps and a long bridge, and six pull-offs where crews park in rows under sodium lights and wait to be challenged?
**How it plays.**
- **The network (placeholders for the map program).**
  - **The Beltway** (canon, FG-32): the inner ring. About 22 km, three lanes each way, elevated through Old Downtown and the Hood (the overpass at FG-82).
  - **The Night Ring:** the racers' name for the Beltway at night.
  - **The Harbour Spur:** a twisting elevated spur down to the Docks, two lanes, tight S-bends between container cranes.
  - **The Gorge Span:** a 1.6 km cable bridge across the gorge between New Downtown and the Iron Cradle; a top-speed run in a crosswind.
  - **The Strip Straight:** an 8 km straight along Paradise Strip's coast; the top-speed run.
  - **The Corkscrew:** a three-level interchange where the Ring meets the Spur; a spiral of ramps and the hardest place to win a duel.
  - **Toll plazas** at two exits: hitting the barrier costs Nerve and draws cops.
- **The six pull-offs.** Where the crews gather. Each is a place with vending machines, a food truck, a toilet block and rows of parked cars. Crews meet at one each night. Parking next to a crew's car is how you signal interest; racers walk over, look at your car and talk.
  1. **Pull-Off 1, The Ashtray** (Iron Cradle edge): oil stains, burnt-out cars, the Copper Tweakers and Scrappers.
  2. **Pull-Off 2, The Vending Row** (by the Hood overpass): a row of 40 vending machines, the busiest meet.
  3. **Pull-Off 3, Harbour Lights** (on the Spur): views of the cranes; the Bratva's AWD monsters.
  4. **Pull-Off 4, The Lantern Deck** (Chinatown edge): a rooftop car park on the expressway level, paper lanterns; the Red Lotus rotaries.
  5. **Pull-Off 5, Okinawa Overlook** (Little Okinawa): the cliffside lay-by at the head of the touge road; the Kuro-Kai.
  6. **Pull-Off 6, The Mirage** (Paradise Strip): neon and palm trees at the start of the Strip Straight; the Eclipse and the Crown.
- **Night rhythm.** Crews arrive from 10 PM and leave by 5 AM. Rain empties the pull-offs except of Strays (SB-024).
- **Saving and fuel.** A pull-off is a save point and a fuel stop. A night's racing is a chain from pull-off to pull-off.
**Layers.**
- *Minute one:* drive the Ring, flash a car, race.
- *Hour ten:* learn lines, which pull-off each crew uses, where the Corkscrew hurts.
- *Hour fifty:* memorized shortcuts ("blind city-shortcut memorization", Section 8), exit-ramp duels, crosswind lines on the Span.
- *Customization:* your crew can claim a pull-off parking row once you own a crew sticker (C.11).
**Money and links.** Tolls are cash. Pull-offs have vending machines that sell parts stickers (C.9) and canned coffee. Pull-offs are neutral ground for C.13 (no crime escalation) unless someone fires a gun.
**Second take.** I first used the whole street grid. Duel racers need a long, fast, readable road; the Beltway is canon and gives it.
**Canon and originality check.** The Beltway and its overpass are canon (FG-32, FG-82); BlackStone's checkpoint on mile two (FG-32) stands, and racers must take the Spur around it or crash through. Pull-off names and the network are original; real expressways are not copied. Map program places it.

### SB-024 The Thousand Plates
**Area.** The rival roster for C.11 (gangs, leaders, wanderers) and Section 8's tiers.
**Era.** Era 2.
**The pitch.** You know what would be cool if there were hundreds of named racers to beat, in crews with numbered members and a leader you only see after beating them all, each with a car whose build you can read and want?
**How it plays.**
- **48 crews, 640 racers.** Each crew has 8 to 16 members numbered on their windscreens (#1 is the leader, the rest climb from the bottom). Crews follow Section 8: Tier 1 street and suburban (16 crews), Tier 2 specialist and sci-fi (16), Tier 3 syndicate kings (8), plus 8 **Ring crews** that belong to no gang and exist only for racing.
- **Ring crew examples.** **The Late Shift** (night nurses in station wagons), **Sodium** (orange-painted coupés, one colour only), **Ninety Proof** (a crew of bartenders who race after closing), **The Undertakers** (hearses with engines from the Death Race), **Paper Moon** (paper-light kei cars), **Northbound** (truckers who race their tractors), **The Accountants** (beige sedans, terrifying gearing), **Silk** (silent electric coupés).
- **The rival card.** After meeting a racer you get a card: name, crew number, car, a build summary (power, weight, tyres, gearing), Nerve temper (SB-022), and a quote. Beating them stamps the card. Cards collect into a binder at your base.
- **Leaders.** Beat every numbered member and the leader appears at the crew's pull-off. Leaders have unique cars and a pre-race scene.
- **Strays (rename of C.11's "Wanderers").** Originality flag: "Wanderers" is the real duel racer's term; rename to **Strays**. 30 lone racers with conditions, for example:
  - **The Pale Mile**: only in fog on the Gorge Span, in a white coupé with no number plates.
  - **Mr. Overtime**: only on payday Fridays at the Vending Row, in an old taxi with a stroked engine.
  - **Saint Agnes**: only after you have lost three pink slips in one week; a nun in a widebody wagon. Win and she returns your last lost car.
  - **Full Moon Freddie**: only under the full moon, and only if you drive a muscle car.
  - **The Commuter**: on the Ring at 6 AM, in rush-hour traffic, in a minivan with 800 hp.
  - **Lady Lightning**: only in thunderstorms on the Strip Straight.
  - **Zero**: only after every crew leader is beaten; the last Stray before the Night Stalker (Section 8).
- **Leaders and Strays steal back.** A leader you beat may challenge you again in a month with an upgraded car.
**Layers.**
- *Minute one:* beat the first numbered racer.
- *Hour ten:* clearing a crew, learning tempers.
- *Hour fifty:* all 640 cards, all 30 Strays, Zero, then the Night Stalker.
- *Customization:* the binder (card sleeves, order, photos of your wins).
**Money and links.** Pink slips (C.11) fill your garages (C.3). Rival builds teach you parts (C.9). Crew stickers are trophies.
**Second take.** I first set 300 racers. Hundreds more gives the collection the size Rachel wants, and 48 crews keep each one readable.
**Canon and originality check.** Tiers from Section 8; Night Stalker stays the final boss. Stray rename avoids the real term. No minors race; Troop 66's van (Section 8, Tier 3) is raced against, never recruited, and no scout is hurt (the van only spins out).

### SB-025 More Than Duels
**Area.** Race formats on the Ring and the city streets; Section 8 (drag hatches, touge emperors, top-speed narco-supercars).
**Era.** Era 2.
**The pitch.** You know what would be cool if the same night streets held seven kinds of race, so a drag car, a drift car and a top-speed car each had a place to win?
**How it plays.**
1. **Duel** (C.11, SB-022): one on one, Nerve.
2. **Crew Battle:** your crew of up to four against theirs, as a relay: each pair duels, and the Nerve your driver has left at the end is carried to the next pair. A crew can win with its weakest driver if the first three built a lead.
3. **Drag:** an eighth or a quarter mile on El Barrio's drag avenues (MI-112). A launch minigame (rev in the green, drop the clutch), shift lights, nitrous timing. Mastery: launch RPM per tyre and track temperature.
4. **Drift:** at the Corkscrew and on the touge. Scored on angle, speed and line, judged by a three-man panel on folding chairs; tandem drift battles where the chaser scores for proximity.
5. **Touge:** Okinawa Overlook's cliff road, one at a time, up then down; the gap at the finish is the score. Mastery: braking points by memory, no guardrail on 4 corners.
6. **Top Speed Run:** the Strip Straight or the Gorge Span, a radar gun at the end, highest speed wins; wind and traffic matter.
7. **The Cannonball:** a point-to-point across all eight districts (the Night Stalker's route uses this, Section 8), with checkpoints you choose your own way between.
8. **The Gauntlet:** beat five numbered members in a row without returning to a pull-off, on one tank of fuel and with no repairs.
- **Each mode has its own rep track and leader board.** Every crew has a specialty (Barrio Primer Kings drag, Kuro-Kai touge, Red Lotus drift).
**Layers.**
- *Minute one:* a duel.
- *Hour ten:* finding the mode that fits your car.
- *Hour fifty:* a garage of specialist cars (drag, drift, touge, top speed) and setups for each (SB-028).
- *Customization:* setups per mode.
**Money and links.** Buy-ins per mode (C.6). Mode-specific parts (drag radials, drift angle kits, C.9). Pink slips on duels and crew battles only; other modes pay cash and trophies.
**Second take.** I first made every race a duel. One format wears thin over fifty hours, and specialist cars give the garage a reason to grow.
**Canon and originality check.** Section 8's crews keep their identities. The Night Stalker's 8-district race stays his.

### SB-026 Names on the Wall
**Area.** Racing progression: rep, titles, the car's own name. C.11 (Rep, stickers).
**Era.** Era 2.
**The pitch.** You know what would be cool if the city named you, not a menu, so the pull-offs start calling you "the Lantern Ghost" because you only race in Chinatown in the rain, and your car gets a name of its own?
**How it plays.**
- **Rep.** Earned per win, more for beating higher numbers, leaders and Strays, and for winning in style (near-misses, no contact). Lost for losing, quitting a duel, or Welching (Section 8).
- **Titles, earned by behaviour.** The game watches how you race and gives a title from 120: **Lantern Ghost** (most wins in rain in Chinatown), **The Mortician** (wins in a hearse), **Coffee Can** (wins in a kei car), **Saint of the Span** (fastest Gorge Span run), **Payday** (most pink slips in a week), **Clean Sheet** (50 wins with no contact). Your title is said aloud by racers when you park.
- **Car names.** A car with 25 wins gets a name from the pull-offs, taken from its colour, its history or its owner ("The Widow" if it took a leader's slip in a funeral, "Blue Lung" for a blue car with nitrous). The name is painted on by a sign-writer at Pull-Off 2 for $2k.
- **The Wall.** At the Vending Row a concrete wall carries the top 50 racers' names in paint, and the names change weekly. Get to #1 and a crew paints your car on the wall.
- **Rep gates.** Leaders only accept challenges from racers with enough Rep (C.11's "class and Rep are close enough").
**Layers.**
- *Minute one:* earn some Rep.
- *Hour ten:* earn a title.
- *Hour fifty:* the #1 spot on the Wall and named cars.
- *Customization:* choose which title to wear, and which car to show.
**Money and links.** Sign-writing, mural commissions. Notoriety links to base flex (MI-091, MI-096).
**Second take.** I first had a menu of titles. Racers saying your name at the pull-off is the reward.
**Canon and originality check.** Original names. Welcher Blacklist as Section 8.

## The garage

### SB-027 The Bay
**Area.** Car building: C.9 Car Parts & Tuning, C.3 base bays, C.10 tuning stores.
**Era.** Era 2 for the full system. In Era 1 garages fix cars and sell basic parts.
**The pitch.** You know what would be cool if the garage felt like a modern racing game's, where you lift the car, the engine bay opens into an exploded view, and you click each part out and the new one in, and every bolt has a condition?
**How it plays.**
- **The lift.** Drive into a bay (your base bay or a store, C.9). The car goes up. The camera orbits.
- **Exploded view.** Choose a system (engine, drivetrain, suspension, brakes, tyres and wheels, chassis, aero, interior, electrics). The car's parts separate in the air in 3D, each labelled with its name, maker (SB-030), condition (0 to 100%) and its stats. Select one, see the swap's effect as before-and-after numbers (power, torque, weight, grip, PI), and install.
- **Install time.** A store fits in minutes for labour cost. In your own bay you do it yourself: each install is a short animation, and big jobs (an engine swap) take an in-game evening. Labour saved is C.9's discount.
- **Condition.** Every part wears. Used and junkyard parts (C.9's hidden condition) show "?" until you put them on the dyno (SB-028) or have a mechanic look.
- **Engine swaps.** Any engine into any car if the bay fits it and you buy the mounts and harness. Each swap has a "fitment" rating: a clean swap, a "needs cutting" swap (lose a little chassis stiffness), or a "frankenswap" that works but breaks more. Classic swaps are rewarded with a fitment bonus.
- **Drivetrain swaps.** FWD to RWD, RWD to AWD, with weight and cost.
- **Forced induction ladder.** Natural, single turbo, twin, big single, supercharger, compound. Boost needs fuel system and internals, or "DANGER TO MANIFOLD" (Section 8).
- **Spare parts shelf.** Every removed part goes on your shelf, not into a menu. Shelves fill your base's parts room. Parts can be sold, traded or fitted to another car.
- **Build sheet.** The car's full parts list, printable as a paper sheet for your binder.
**Layers.**
- *Minute one:* buy an exhaust, see +12 hp.
- *Hour ten:* a balanced build; matching tyres, brakes and power.
- *Hour fifty:* engine swaps with fitment bonuses, a full parts shelf, rebuilding a pink-slip car's stolen parts onto another chassis.
- *Customization:* everything listed.
**Money and links.** Parts from C.10 stores and SB-030 makers; stolen parts (C.9). Base bay size limits how many cars can be on lifts (C.3).
**Second take.** I first used a list menu. The exploded view is what makes a modern garage feel like a garage.
**Canon and originality check.** Genre UI, original parts and brands. C.9's sticker rule holds.

### SB-028 The Tune Sheet
**Area.** Tuning: C.9; GDD Section 8 ("manual gear-ratio tuning, boost-pressure vs. head-gasket heat math").
**Era.** Era 2.
**The pitch.** You know what would be cool if the tuning laptop bolted to your passenger seat (Section 8) opened a real tune sheet, sliders for everything, with a dyno to prove it and a test track to feel it?
**How it plays.**
- **The sliders.** Unlocked as you install adjustable parts:
  - Tyre pressure (front, rear)
  - Gearing: final drive and each gear
  - Camber, toe, caster
  - Anti-roll bars (front, rear)
  - Springs and ride height
  - Damping: bump and rebound
  - Aero: front and rear downforce
  - Brakes: balance and pressure
  - Differential: accel and decel lock, centre split (AWD)
  - Boost pressure and boost by gear
  - Fuel map and ignition timing (risk versus power)
  - Nitrous shot size and window
- **The dyno.** In your bay or a store: run the car and get a dyno sheet: power and torque curves against RPM, air-fuel ratio, boost. Paper printouts. A dyno also reveals used parts' real condition.
- **Telemetry.** After any race, a review: speed trace, brake points, gear changes, tyre temperatures, wheelspin. Shows where you lost time.
- **The test track.** The **Proving Ground**, a dead car-maker's test track on the industrial edge: a skid pad, a slalom, a drag strip and a 3 km circuit. Rent it by the hour. Ghost laps against your best.
- **Tune cards.** Save a setup as a paper card with a name ("Wet Ring", "Touge Down"). Keep up to 6 per car. Trade or sell tune cards; legendary tuners' cards are collectibles.
- **Auto-tune.** For new players, a mechanic's "make it good" button gives a safe 80% tune. Mastery is the last 20%.
**Layers.**
- *Minute one:* press auto-tune.
- *Hour ten:* tyre pressure and gearing per race mode.
- *Hour fifty:* boost-by-gear for the Strip Straight, diff tuning for the Corkscrew, telemetry-driven setups.
- *Customization:* the sliders.
**Money and links.** Track rent, dyno runs ($500 each), adjustable parts. Tune cards are a market (MI-077's swap meet).
**Second take.** I first hid tuning in a single "tune" stat. Rachel asked for modern-racing-game depth, which is sliders and data.
**Canon and originality check.** Genre feature, original names. The Proving Ground is placed by the map program.

### SB-029 The Body Shop
**Area.** Visual customization with real effects: C.9 aero and stickers, C.10 stores.
**Era.** Era 2 (paint shops exist in Era 1).
**The pitch.** You know what would be cool if body kits, widebodies and a layered livery editor sat beside the performance parts, so a car looks like its owner, and some looks change how it drives?
**How it plays.**
- **Kits.** Front bumpers, side skirts, rear bumpers, spoilers, hoods (vented, carbon), fenders, mirrors, canards. 6 to 20 per car per maker (SB-030).
- **Widebody.** Bolt-on overfenders or full widebody; wider track gives grip and a weight hit.
- **Ride.** Ride height, wheel offset, camber look ("stance" cars lose grip for looks).
- **Wheels.** 300 rims across makers: size, width, finish, colour, lip, spokes; tyres with sidewall lettering.
- **Paint.** Gloss, matte, metallic, pearl, chrome, candy, chameleon; Gold Rim Kings sells candy paint (C.10).
- **Livery editor.** Up to 1,000 layers of shapes, text, decals and sponsor logos from original brands; masks, gradients and mirroring. Sponsor stickers still give +1 hp each to the cap (C.9). Liveries can be saved and sold.
- **Interior.** Seats, wheel, gauges (analog, digital, retro), roll cage colour, shift knob, a dashboard ornament, the passenger-seat tuning laptop.
- **Lights.** Headlight colour, underglow, taillight tint (police notice).
- **Sound.** Exhaust and intake choices change the note; a "sound sheet" lets you hear it before you buy. A crew can recognise you by sound alone.
- **Horns.** 40, including the Reverend's bullhorn (SB-018).
**Layers.**
- *Minute one:* paint it.
- *Hour ten:* a kit and wheels that also help.
- *Hour fifty:* a 400-layer livery that wins a car show (Car meets at pull-offs judge looks; prizes are cash and Rep).
- *Customization:* all.
**Money and links.** Kits, wheels, paint, labour. Liveries are an earning trade. Links MI-077, MI-096.
**Second take.** I first kept looks purely cosmetic. C.9 says stickers and cages change stats, so kits and widebodies should too, kept small.
**Canon and originality check.** No real brands or logos; sponsor decals are the original makers in SB-030 and in-world companies.

### SB-030 The Makers
**Area.** The parts scene for C.9 and C.10.
**Era.** Era 2 for the full catalogue; the makers exist in Era 1 as shops and ads.
**The pitch.** You know what would be cool if the parts came from eight original makers with founders, feuds and a house sound, so a build says who you are, like it does in real car culture?
**How it plays.**
- **The eight.**
  1. **Yamakaze Speed Lab** (Little Okinawa): JDM; founded by a retired touge racer who tests every part on the Overlook road at night. Philosophy: light and balanced. Sound: a high, clean rasp. Logo: a mountain with a gust line.
  2. **Ironmonger Performance** (Iron Cradle): American muscle; big blocks, superchargers, drag. Founder: a 70-year-old foundry man who pours his own manifolds. Sound: a deep lope. Feud: Yamakaze.
  3. **Velluto Corse** (New Downtown): Euro exotics; carbon aero, flat-plane cranks, bespoke parts on order only. Sells through Atelier Veloce (C.10). Sound: a scream.
  4. **Candela Customs** (Latin Town): lowriders; hydraulics, candy paint, chrome undercarriages. Rides at the Gold Cage. Sound: a slow burble.
  5. **Mudlark Rally** (Overgrown Reserve edge): rally and off-road; skid plates, long-travel suspension, gravel tyres. Sells through Mud Pope Outfitters.
  6. **Hellbox Forced Induction** (Chinatown back alley): turbos only, huge ones, unsafe at their top settings. Every Hellbox part has a 2% blow-up chance, and a 6% power edge. Founded by an ex-Red Lotus mechanic.
  7. **Quiet Hours EV** (New Downtown): electric swaps for any car; silent, instant torque, heavy batteries. The Silk crew runs them (SB-024). Owned, secretly, by a Bates subsidiary.
  8. **Sixteen Valve Saints** (El Barrio): budget parts for starter cars; cheap, honest, a little heavier. The shop every racer started with.
- **Maker loyalty.** Each maker has a rep with you. Win races on their parts and they sponsor you: discounts, free parts, their sticker (counts to C.9's hp cap) and, at the top, a prototype part no one else can buy.
- **Feuds.** Run Ironmonger parts and Yamakaze's founder will not sell to you at full rep. Mixing makers is allowed and common; full-maker builds get a small "factory set" bonus.
- **Prototypes.** Each maker has three prototype parts, won by beating their test driver, a named racer, at their home track.
**Layers.**
- *Minute one:* buy what is cheap at Sixteen Valve Saints.
- *Hour ten:* choose a maker for a build.
- *Hour fifty:* sponsorships with three makers, prototypes, factory-set builds.
- *Customization:* maker choice is a style choice.
**Money and links.** Makers' parts sell through the C.10 stores; robbing a maker's warehouse is a theft job (C.12) and triggers C.13.
**Second take.** I first had one generic parts catalogue. Real car culture runs on brand loyalty, and originals avoid trademarks.
**Canon and originality check.** Names checked against well-known real tuners, car makers and parts brands; none is a real maker's name. Quiet Hours' Bates link fits Section 10. Era 2.

## Robots and the other circuits

### SB-031 The Welder's Table
**Area.** The Bolt Club bot builder (C.5; MI-085, MI-114; C.10 Servo Saints).
**Era.** Era 2.
**The pitch.** You know what would be cool if building a Bolt Club bot was a real engineering game, with weight classes, frames, servos and weapons, and a punch-card brain you programmed, so your bot fought the way you taught it?
**How it plays.**
- **Weight classes.** Bantam (to 450 kg, MI-085), Middle (to 1 t), Heavy (to 2.5 t). Every part has weight; going over the class limit means fighting up a class.
- **Frame.** Biped, quad, tracked, wheeled, spider (six legs, the Copper Tweakers' style). Frames set base speed, stability and how many hardpoints you have.
- **Power.** Battery packs, a diesel generator, a stolen transformer (C.5) or a Bates cell; more power means stronger servos but more weight and heat.
- **Servos and motors.** Each joint gets a servo: speed against torque.
- **Armour.** Plates per location (head, torso, each limb) with material choices: mild steel, hardened steel, tungsten, salvaged ship plate. Damage carries over (C.5).
- **Weapons.** No guns (C.5). Fists, hammers, spinners, flippers, saws, crushers, lances, a hydraulic headbutt. Each weapon has wind-up and reach.
- **The brain: punch cards.** Below the cockpit controls (you pilot from the booth, C.5), each bot has a punch-card reader. Cards are behaviours you program: "when hit high, guard high", "when opponent is flipped, close and crush", "when my battery is under 20%, back off". Up to 8 cards. Cards act in the gaps between your inputs, so a bot with good cards fights better when you are busy. You punch cards on a machine in your workshop, choosing triggers and actions from a list.
- **Telemetry.** Replay every fight with damage maps.
**Layers.**
- *Minute one:* buy a starter bot from Servo Saints and punch.
- *Hour ten:* armour placement against a rival's weapon; a first card.
- *Hour fifty:* a heavy with 8 cards tuned to counter the Real Deals' bots (Section 8), weight-class edge builds.
- *Customization:* paint, a name, a head design, the walkout music.
**Money and links.** Bots $50k to $3M (C.6). Repairs after every fight. Heads to the reliquary (MI-114).
**Second take.** I first had pure manual piloting. Punch cards add a builder's layer and a reason to watch replays.
**Canon and originality check.** Robots only, no guns, the zero-cash club and the booth hold (C.5). Era 2.

### SB-032 The Other Circuits
**Area.** New competitive disciplines on the water, in the air and on two wheels; C.7 certifications, C.11.
**Era.** Era 2.
**The pitch.** You know what would be cool if the city raced on everything: powerboats through the harbour, planes through the bridges, bikes over the cranes and a drift court?
**How it plays.**
- **The Harbour Run** (powerboats). A night course from the Marina round the cranes, the naval piers' buoys and back. Needs S2 (C.7). Classes by hull. Wave and wake physics: run in another boat's wake and you slam. Rival crews: the Eclipse narco-boats, the Bratva, the Docks pilots. Mastery: wave timing and trim. Pink slips allowed.
- **Pylon Air Racing.** Inflatable pylons through the Gorge Span's cables and under three city bridges. Needs F1 or F2 (C.7). Penalty for missing a gate or flying too high. Mastery: knife-edge turns between cables. The Lawn-Chair Ultralight class is the comedy undercard.
- **Bike Trials** (motorbikes). A stunt course across the Docks' container stacks and the freeway crane (FG-69): a points run of wheelies, stoppies and jumps; time and trick score. Feeds the Two-Wheel Gangs (Section 5) with their own ladder. Mastery: chaining tricks without a dab.
- **The Drift Court.** A disused car park roof in Chinatown, judged tandem battles (SB-025) as a stand-alone league with seasons, plus solo "angle" runs.
- **One rep.** Each has a rep track, a ladder and leaders. Winning all four gives the **Four Elements** title (SB-026).
**Layers.**
- *Minute one:* enter a beginner run.
- *Hour ten:* certify a boat and a plane for the races (C.7).
- *Hour fifty:* all four ladders.
- *Customization:* boats, planes and bikes use the garage (SB-027 to SB-029) with their own parts.
**Money and links.** Certified vehicles are expensive (C.6, C.7). Buy-ins at cages (MI-112).
**Second take.** I first added a separate horse race. The city's vehicle roster and certs already invite racing on water and air, so these four use what is there.
**Canon and originality check.** Certs as C.7. The crane is FG-69 (playable in Era 2). Era 2 only.
