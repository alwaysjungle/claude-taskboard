# Fortuna Bay radio: reactive lines [PROPOSAL]

*Short DJ lines that react to what the player did. Each line is keyed to a trigger, an era and a host. The game picks a line from the host of the station the player is listening to (or, if none fits, from the news). Lines never give an address, a marker or a name the player has not earned: they give a district, a smell, a time of night (pillar 7, "found, not marked"). Era tags as elsewhere.*

## How lines fire (design note, [PROPOSAL])

- **When.** Within one in-game hour of the trigger, between songs, at most one reactive line per station per hour, so the radio notices without nagging.
- **Where.** Only stations whose home district or audience cares. Overpass reacts to races, Stoop Radio to the Hood, the Cold Room to the Docks, and so on. Newsradio reacts to anything big.
- **Escalation.** A trigger that repeats in the same district escalates the host's tone (the second crime wave in a week gets a different line). This doubles as the Crime Footprint's voice (C.13: areas only get harder; they cool down with time).
- **Never.** No line names the player (Era 1 protagonists are never named on air for crimes); no line reveals a story beat; no line rewards farming (the radio gets bored and says so).
- **Story events.** Story-mission reactions are in the station files and `02_news.md` behind story slots. The lines here are for open-world play.

## Triggers

| Trigger | Fires when |
| --- | --- |
| CRIME-WAVE | Five or more violent crimes by the player in one district in one in-game day |
| CRIME-WAVE-2 | The same district again within a week |
| STORE-ROBBED | The player robs a store (it relocates, C.13 in Era 2; it just closes in Era 1) |
| BANK-JOB | The player robs a bank, armoured truck or casino cage |
| WANTED-HIGH | A chase at the top wanted levels |
| COP-DOWN | The player kills police |
| RACE-WON | The player wins a street race (Era 1 street races or Era 2 Night Ring duels) |
| SLIP-TAKEN | The player wins a pink slip |
| SLIP-LOST / WELCH | The player loses a slip and pays, or welches |
| HOUSE-HIT | The player attacks a great house's men or ground |
| HOUSE-WAR | Two houses or crews are at open war after the player's actions (Era 2 free roam; in Era 1 only where the story allows) |
| SCOUT-INCIDENT | The player bothers a Troop 66 table (no scout is ever hurt; D-60: hit by a car, a scout gets up) |
| COOKIE-TRUCE | The player buys from a Troop 66 table during a chase |
| BOSS-KILLED | The player kills a world boss (Era 2) |
| BOSS-MOUNTED | The player mounts a trophy (Era 2) |
| FEUD-ROUND | A blood-feud round ends (Era 2, C.4) |
| BASE-RAIDED | The player raids, or is raided at, a base (Era 2) |
| INVASION | The player invades another crew's job (Era 2, C.2) |
| STALKER | The player pushes past max heat and the Dark Stalker appears (Era 2, D-66) |
| BOLT-WIN | The player's robot wins at the Bolt Club or Smelter Pit (Era 2) |
| JAM-WIN | The player wins a Concrete Jam game or tour stop (Era 2) |
| DANCE-WIN | The player wins a breaking battle (Era 2, XD-07) |
| DROP-ROBBED | The player robs a Release Day truck (Era 2, SB-037) |
| CHIPPED | The player chips someone (Era 2, XD-11) |
| SCULPTED | The player has Bates body sculpting (Era 2) |
| BIG-BUY | The player buys a big asset: a penthouse, a plane, a yacht, an island |
| VEHICLE-STOLEN | The player steals an aircraft, a yacht or an armoured car |
| FARMING | The player repeats the same crime in the same place enough that the game's anti-farming rules kick in |

## Lines

### Crime in a district

- **EXT-RAD-401** [E1/2] · CRIME-WAVE (the Hood) · Stoop Radio, OTIS: "Somebody's been busy in the Hood today. Five bodies, two cars on fire, and Mrs. Greer's hydrangeas. Whoever you are: not the hydrangeas."
- **EXT-RAD-402** [E1/2] · CRIME-WAVE-2 (the Hood) · Stoop Radio, OTIS: "Same somebody, same Hood, second time this week. Building, I'm going to say this once: whoever's doing this is not from here. Here doesn't do it twice."
- **EXT-RAD-403** [E1/2] · CRIME-WAVE (Little Italy) · The Corner Table, NICKY: "Remembrances will be long tonight, family. Very long. Somebody came to the espresso court today without respect. *(beat)* Somebody will be remembered too, eventually."
- **EXT-RAD-404** [E1/2] · CRIME-WAVE (Chinatown) · Golden Gorge, AUNTIE: "The gorge was loud today. Somebody was very rude in a place that is not theirs. The old people say: the rude guest always pays for the dinner. Sometimes with a finger."
- **EXT-RAD-405** [E1/2] · CRIME-WAVE (Russia, the Docks) · The Cold Room, GENNADY: "My dear listeners, there was shooting in Russia today, and not by Russians. *(in Russian, subtitled: "Somebody is about to have a very short life.")*"
- **EXT-RAD-406** [E1/2] · CRIME-WAVE (Latin Town) · La Esclusa, SIRENA: "¡Ay, mi amor! Somebody shot up the Plaza today! Benito's already writing a corrido and the man hasn't even paid!"
- **EXT-RAD-407** [E1/2] · CRIME-WAVE (Paradise Strip) · Bottle Service, ROX: "Somebody's tearing up the Strip today. Babes, it's two in the afternoon. Have some class. Do it after ten."
- **EXT-RAD-408** [E1/2] · CRIME-WAVE (the Iron Cradle) · The Slag Heap, DUTCH: "Somebody's killing people in the Cradle. *(a pause)* Son, everybody's killing people in the Cradle. You'll have to try harder to get on this station."
- **EXT-RAD-409** [E1/2] · CRIME-WAVE (the Cliffs) · Quiet Money, ELLERY: "There was unpleasantness on the hill this afternoon. Several gates. A fountain. I shan't say more. The hill will not forget the fountain."
- **EXT-RAD-410** [E1/2] · CRIME-WAVE (New Downtown) · Newsradio, GAIL: "Police are responding to what they describe as 'sustained violence' in New Downtown's business district. Office workers are advised to remain at their desks. Most of them were going to anyway."
- **EXT-RAD-411** [E1/2] · CRIME-WAVE (Trailer Park, Reserve) · The Fog Line, WADE: "Neighbours, somebody from the city come up to the Park today and shot the place up. *(beat)* The king's bear is very upset. I'd leave the county."

### Stores, banks and heat

- **EXT-RAD-412** [E1/2] · STORE-ROBBED · Newsradio, REID: "A store was robbed in broad daylight today. It has closed. The owner says it will not reopen, and that he remembers faces." *(C.13: in Era 1 a robbed store closes; moving away is Era 2.)*
- **EXT-RAD-413** [E2] · STORE-ROBBED (second time, same store) · Bottle Service, ROX: "That shop got hit again. Third address this year. Now there's a door camera and a man with a shotgun behind the till. Babe, you're not robbing a store anymore. You're robbing a fortress for the same twelve hundred dollars." *(C.13: the take does not grow with the security.)*
- **EXT-RAD-414** [E1/2] · BANK-JOB · Principal, LYNDON: "A bank was robbed this afternoon, principals. Cash, not numbers. Physical. Heavy. Whoever has it now knows exactly where it is, and so, I promise you, does everyone else."
- **EXT-RAD-415** [E1/2] · BANK-JOB (casino cage) · Bottle Service, ROX: "Somebody hit a casino cage on the Strip tonight. Babes. The house always wins. *(beat)* Tonight the house is in the car park looking for its money."
- **EXT-RAD-416** [E1/2] · WANTED-HIGH · Newsradio, PHIL: "Gail! I've got a pursuit! I've got eleven police cars, two helicopters, and a police drone the size of a sofa, and they are all chasing one car! This is outstanding radio!"
- **EXT-RAD-417** [E1/2] · COP-DOWN · Stoop Radio, OTIS: "Two officers shot in Old Downtown. *(a long pause)* I'm not going to say how I feel about that on air. I'm going to say: the Hood's going to get raided for a week for something it didn't do. Thanks for that."
- **EXT-RAD-418** [E1/2] · COP-DOWN · The Pension, HAL: "Folks, somebody shot a policeman. Back in my day, you didn't shoot a policeman. You bribed him, like a gentleman."
- **EXT-RAD-419** [E1/2] · VEHICLE-STOLEN (aircraft) · Newsradio, PHIL: "Gail, someone has just stolen a plane from the airfield, and he's flying it under the Gorge Span, and I've been asked not to admire it, and I'm admiring it."
- **EXT-RAD-420** [E1/2] · VEHICLE-STOLEN (yacht) · Quiet Money, ELLERY: "A yacht was taken from its mooring this evening. A substantial yacht. Its owner is said to be inconsolable, and, I'm told, already in talks for a larger one."
- **EXT-RAD-421** [E1/2] · VEHICLE-STOLEN (armoured car) · The Cold Room, GENNADY: "Somebody stole an armoured saloon from in front of the Silber-Stern dealership. With the doors closed. My dear listeners, I said it closes like a prison. I did not say it could not be stolen like one."

### Racing

- **EXT-RAD-422** [E1/2] · RACE-WON · Overpass, MIKA: "Somebody won on the loop tonight. Clean line through the Harbour Spur, no contact. I don't know who. I know how. That's better."
- **EXT-RAD-423** [E1/2] · RACE-WON (mountain road) · Overpass, MIKA: "A fast car came down the mountain tonight. Faster than anyone this month. *(a pause)* Not as fast as some. Come back next week."
- **EXT-RAD-424** [E1/2] · SLIP-TAKEN · Overpass, MIKA: "A pink slip changed hands on the drag avenue. The loser walked home. Eleven miles. He'll think about the third corner."
- **EXT-RAD-425** [E1/2] · SLIP-TAKEN · La Esclusa, BENITO: "A young man from the Barrio lost his car tonight on the avenue. He came to the studio to ask for a corrido about how it was not his fault. Bronze. It was his fault."
- **EXT-RAD-426** [E2] · WELCH · Overpass, MIKA: "A welcher tonight. Lost his slip at the Lantern Deck, drove off with the car. Every crew on the Ring has his plate. He'll be walking by Friday, and not because he lost."
- **EXT-RAD-427** [E2] · RACE-WON (Night Ring leader) · Overpass, MIKA: "A crew leader went down on the Ring tonight. Their sticker's changed hands. The pull-offs will be talking about it at three. *(beat)* So will the crew. Watch your mirrors."

### The great houses (played straight)

- **EXT-RAD-428** [E1/2] · HOUSE-HIT (Castellano ground) · The Corner Table, NICKY: "Somebody touched what isn't theirs today. On our street. *(a long pause, no tears)* I'll play a song. That's all I'll do. Other people will do other things."
- **EXT-RAD-429** [E1/2] · HOUSE-HIT (Bratva ground) · The Cold Room, STAS: "Three a.m. The cold stores are closed tonight. Something happened on the Docks that the Docks will remember. Herring: no price."
- **EXT-RAD-430** [E1/2] · HOUSE-HIT (Red Lotus ground) · Golden Gorge, AUNTIE: *(no words; she plays an opera aria in full and goes to the mahjong results without comment)*
- **EXT-RAD-431** [E1/2] · HOUSE-HIT (Kuro-Kai ground) · Overpass, MIKA: "There was trouble on the bluff. The quiet drivers were out at midnight. Three cars. Same speed. Same gap. *(beat)* Whoever you are, don't take the tunnel home."
- **EXT-RAD-432** [E1/2] · HOUSE-HIT (Crown ground) · Stoop Radio, OTIS: "Somebody went at purple and gold today. *(a long pause)* I'm going to play a record and I'm going to keep my windows."
- **EXT-RAD-433** [E1/2] · HOUSE-HIT (Eclipse ground) · La Esclusa, SIRENA: *(the gossip stops mid-sentence; a song plays; when she returns she talks about the weather for one minute, and only the weather)*
- **EXT-RAD-434** [E2] · HOUSE-WAR · Newsradio, GAIL: "Two of the city's oldest families are at war again tonight. Residents of the affected neighbourhoods are asked to stay indoors. Residents of the other neighbourhoods are asked to stay out of the affected ones." `[STORY: which houses survive into Era 2 and in what form is the story's; the line names none]`

### Troop 66

- **EXT-RAD-435** [E1/2] · SCOUT-INCIDENT · Newsradio, GAIL: "A Troop Sixty-Six table on Ninth was disturbed today by a motorist. The scout involved is unharmed, completed her sale, and, witnesses say, wrote down a licence plate. *(a pause)* The city has no further comment." ⚑ D-60: a scout hit by a car gets up unharmed, and you are now on the troop's radar. Said as "disturbed", never "hit", on air; check the wording.
- **EXT-RAD-436** [E1/2] · SCOUT-INCIDENT · Stoop Radio, OTIS: "Somebody bothered a cookie table on Bellwood. Building, I'm going to say this as a public service. Whoever you are. Move. Change your name. Change your car. Don't eat a cookie again as long as you live."
- **EXT-RAD-437** [E1/2] · COOKIE-TRUCE · Newsradio, PHIL: "Gail, I've got a pursuit on Fifth, and the car's pulled over, at a Troop Sixty-Six table, and the driver's buying cookies, and the police have pulled over behind him and they're in line too. Nobody's moving. Exact change. *(a pause)* Okay, he's paid. Aaand they're off again."
- **EXT-RAD-438** [E2] · SCOUT-INCIDENT · The Fog Line, WADE: "Neighbours, a grown man from the city stole a box of cookies from the table outside the store. He's not been seen since. His truck's at the bottom of the hill. The radio was still on." ⚑ Echoes the canon cookie wall's legend (SF-21): he is gone, not dead; "never found again" is how the troop's stories are told.

### World bosses and the Era 2 city

- **EXT-RAD-439** [E2] · BOSS-KILLED (harbour shark) · The Cold Room, STAS: "Four a.m. The thing in the harbour is dead. Seventy-five feet. A crew towed it past Pier Nine with the sun coming up. Herring: up. The herring are relieved."
- **EXT-RAD-440** [E2] · BOSS-KILLED (the Brood, a toad) · Golden Gorge, AUNTIE: "Somebody killed one of the big toads under the gorge today and took its sword. Mrs. Lam says it was her boy. It was not her boy. Her boy was here. Eating."
- **EXT-RAD-441** [E2] · BOSS-KILLED (Reserve raptor) · The Fog Line, EARLENE: "The big bird with the collar is dead, neighbours. Some crew from the city brought it down by the lake. Wade's mad. He wanted to do it." WADE: "I had a plan." EARLENE: "You had a net from 1996."
- **EXT-RAD-442** [E2] · BOSS-KILLED (any) · Stoop Radio, OTIS: "Somebody killed a monster today. Good. Now do something about the boy on Ad-Lib."
- **EXT-RAD-443** [E2] · BOSS-MOUNTED · Quiet Money, ELLERY: "A trophy has been mounted in a residence this week. The hill has been invited to view it. The hill has declined. The hill will, however, ask to buy it at the estate sale."
- **EXT-RAD-444** [E2] · FEUD-ROUND · Stoop Radio, TEE: "Feud report: round three on the east side. One crew took the other's chain. The other crew took a photo of their base. That's how round four starts." ⚑ C.4: radio DJs report the feud.
- **EXT-RAD-445** [E2] · FEUD-ROUND (later rounds) · La Esclusa, BENITO: "Round seven. I've sold the same corrido to both sides five times now. The tuba player wants a cut. Chuy, you get nothing. Y así fue."
- **EXT-RAD-446** [E2] · BASE-RAIDED (player raided someone) · The Slag Heap, DUTCH: "Somebody's base in the Cradle got raided tonight. Doors off, vault open, henchmen everywhere. The welds on that vault door were garbage. I could've told him."
- **EXT-RAD-447** [E2] · BASE-RAIDED (player was raided) · Bottle Service, ROX: "Babe, I heard. Somebody went through your front door tonight. Took the safe, left a calling card on the gate. You know what that means. They want you to visit."
- **EXT-RAD-448** [E2] · INVASION · Newsradio, REID: "Another job interrupted tonight by a rival crew. Sources tell me the invaders weren't there for the money. They were there to ruin the evening. Ruined."
- **EXT-RAD-449** [E2] · STALKER · Newsradio, LORNA: "Weather update: the permanent raincloud usually over Rookwood Manor has moved. It is now over Old Downtown. It is following a car. *(a pause)* I don't know what that means, and I'm a meteorologist." ⚑ D-66: the Stalker appears only past max heat. The raincloud is the GDD's Rookwood detail.
- **EXT-RAD-450** [E2] · STALKER · The Pension, HAL: "Folks, there's a man in a cape on the roofs of Old Downtown with ten thousand crows, and I'm told he's after somebody who's done something very, very bad. *(beat)* Bernard, if you're listening, I hope it's not you."
- **EXT-RAD-451** [E2] · BOLT-WIN · The Slag Heap, DUTCH: "New bot won at the Bolt Club tonight. Clean welds. Good balance. Left servo's still loud. Somebody's learning. Somebody's going to get hurt."
- **EXT-RAD-452** [E2] · BOLT-WIN · The Cold Room, GENNADY: "And the new robot TAKES IT! In the third! A FINAL, my friends, a FINAL! *(normal voice)* I don't even know who owns it. I don't care. I have commentated a final."
- **EXT-RAD-453** [E2] · JAM-WIN · Stoop Radio, OTIS: "Somebody went to the Gold Cage tonight and beat the home team. The preacher called a Five Alarm. I hate it. I respect it. I hate that I respect it."
- **EXT-RAD-454** [E2] · DANCE-WIN · Bottle Service, ROX: "Breaking battle on the boardwalk and somebody new took it. Windmills, freezes, a flare that made the Hood crew go quiet. The Hood crew is never quiet."
- **EXT-RAD-455** [E2] · DROP-ROBBED · Ad-Lib, JAXX: "Somebody robbed the Updraft truck before the drop! The whole run! Hype Row's going crazy, crazy, CRAZY! The Deadstock boys are hunting! Somebody's gonna get got! Content!"
- **EXT-RAD-456** [E2] · CHIPPED · La Esclusa, SIRENA: "I'm told somebody in the Barrio has a surgery room in their base now. And a new friend who smiles a lot. Mi amor. Whoever you are. His mother is listening."
- **EXT-RAD-457** [E2] · SCULPTED · Bottle Service, ROX: "There's a new face on the Strip tonight. Gorgeous. Tall. I've never seen it before. *(beat)* Babe, I've seen the walk. Bates can't fix the walk."
- **EXT-RAD-458** [E1/2] · BIG-BUY (penthouse) · Quiet Money, ELLERY: "A penthouse in New Downtown has changed hands. The buyer paid, I'm told, in cash, in person, with a bag. One admires the bag."
- **EXT-RAD-459** [E2] · BIG-BUY (island) · Quiet Money, ELLERY: "An island has been purchased in the offshore waters. Its buyer is new to the hill, which is to say, has never been on the hill. He has skipped it entirely. *(a pause)* One is almost impressed."
- **EXT-RAD-460** [E1/2] · BIG-BUY (plane) · Principal, LYNDON: "Somebody bought a private jet today, principals, with cash. Cash. For a jet. *(a reverent pause)* That's the most honest transaction this city has seen all year."

### Farming (the radio gets bored)

- **EXT-RAD-461** [E1/2] · FARMING · Newsradio, GAIL: "Another robbery at the same location on Bellwood, the fourth this week. Police say they are 'aware'. The store says it is 'aware'. Frankly, Phil, we're all aware."
- **EXT-RAD-462** [E1/2] · FARMING · Stoop Radio, OTIS: "Same corner. Same store. Same man. Brother. There's a whole city. Read a map."
- **EXT-RAD-463** [E2] · FARMING · Bottle Service, ROX: "Whoever keeps hitting the same club, babe: it's moved. It's moved four times. There's nothing in the till. You're robbing a lightbulb." *(C.13: areas only get harder, never richer.)*

**Count:** 63 lines (EXT-RAD-401 to EXT-RAD-463): 37 both eras, 26 Era 2 only.
