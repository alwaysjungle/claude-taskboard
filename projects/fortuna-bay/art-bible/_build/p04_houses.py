from sheets import lineup, emblem, scene, livery

PART = "04_great_houses.md"
STRAIGHT = ("Played dead straight: stone-cold crime cinema, no comedy, no caricature; every figure is dangerous "
            "and dignified.")

HOUSES = [
    dict(
        name="the Castellano Commission", dos="DOS-53",
        what="the Italian house of Little Italy by the docks: old-world port-union bosses, construction rackets and car-bomb discipline",
        ranks=["the boss, Don Settimo Castellano: a frail man in his eighties, beaked nose, thick white hair, black-rimmed glasses, a grey cardigan over shirt and tie, a fedora and carved cane",
               "the lieutenant, a capo in his fifties: broad, silver temples, a chalk-stripe Sartoria Corvaglia three-piece whose lining is embroidered with his crew's name (no readable letters shown), a gold signet",
               "the soldier, a union dock enforcer: huge hands, a flat cap, an Ossian Grey waxed Pilot Coat in oilskin yellow over a navy knit sweater, work boots",
               "the specialist, the car-bomb man: a quiet balding electrician in his sixties in a grey shop coat, a small toolbox, a jeweller's head-loupe pushed up on his forehead",
               "the civilian face, the owner of the Commission's cement batch plant: a hi-vis vest over a good grey suit, a white hard hat under one arm, a route ledger"],
        short_ranks="frail don with fedora and cane; chalk-stripe capo; dock enforcer in yellow waxed coat; quiet car-bomb electrician; batch-plant owner in hi-vis over a suit",
        emblem=("An original house crest: a bronze dock bollard with a rope tied round it in a closed figure-eight knot, "
                "inside a wreath of olive leaves. Around it: (1) the crest as a small tattoo on the web of the right "
                "thumb; (2) a hand sign drawn as two studies, the right knuckles rapping twice on a table, then the "
                "palm laid flat (the dock knock); (3) an oxblood pennant with the cream bollard, flown from a tug's "
                "mast; (4) the crest stitched in cream thread inside a suit lining; (5) a brass union-hall door "
                "plaque bearing only the bollard."),
        colours="oxblood red, cream, charcoal pinstripe, brass",
        short_emblem="bronze dock bollard with a figure-eight rope knot in an olive wreath; thumb-web tattoo; the dock knock hand sign; oxblood pennant; lining stitch",
        turf=("Turf-dressing sheet: one street corner of Little Italy by the docks, cranes rising beyond the roofs. "
              "The union hall's brick front carries a painted mural of dockworkers hauling a rope (no lettering); "
              "a wall shrine in a niche holds a plaster saint, candles and small framed photographs of dead men; "
              "oxblood awnings over an espresso bar; the bronze bollard crest cast into a kerbside bollard; a cement "
              "mixer parked half on the pavement; laundry lines between balconies. All signage is blank or abstract."),
        turf_short="Little Italy dockside corner: union-hall mural of dockworkers, wall shrine with candles and photos, oxblood awnings, bollard crest, cement mixer",
        vehicle=dict(id="DOM-20", name="Funeral Coach '59", kind="late-1950s funeral coach",
                     body="sky-high chrome tailfins, long black body, velvet coffin rollers in the rear bay",
                     livery=("gloss black with a single thin oxblood pinstripe along the fins, the cream bollard crest small "
                             "on each rear door, wide whitewall tyres, chrome polished like a mirror, oxblood velvet "
                             "curtains drawn in the rear windows."),
                     short="gloss black, thin oxblood pinstripe on the fins, small cream bollard crest on rear doors, oxblood curtains",
                     src="DOS-53 (card not readable here); roster v3 DOM-20 (Little Italy Mafia Enforcer)"),
    ),
    dict(
        name="the Volkov Bratva", dos="DOS-54",
        what="the Russian house of 'Russia', the Bratva's end of the docks under the bluff: ex-KGB meatpacking butchers running heavy arms and freighters",
        ranks=["the boss, the Pakhan Anatoly Volkov: huge, sixties, shaved head, grey beard, small wet blue eyes, a black wool overcoat over a charcoal suit with a white butcher's apron tied over it",
               "the lieutenant, a brigadier in his fifties with a former security officer's bearing: grey crew cut, a long black leather coat, a steel-grey roll-neck, cold patience",
               "the soldier, a plant butcher and enforcer: a blood-flecked white plant coat over a navy tracksuit, rubber boots, a steel meat hook held loosely",
               "the specialist, the arms quartermaster: a woman in her forties in a steel-grey parka with a fur-trimmed hood, a freighter manifest folder and a crate key on a chain",
               "the civilian face, the manager of the Bratva's banquet hall: a sleek man in a burgundy dinner jacket, a crystal chandelier implied behind him"],
        short_ranks="huge Pakhan with butcher's apron over a suit; leather-coated brigadier; blood-flecked plant butcher with hook; arms quartermaster in grey parka; banquet-hall manager",
        emblem=("An original house mark: a steel meat hook bent into the shape of a ship's anchor, its eye formed by a "
                "single chain link. Around it: (1) the mark as a tattoo on the back of the left hand; (2) a hand sign, "
                "a closed fist knocked once against the chest over the heart; (3) a steel-grey pennant with the white "
                "hook-anchor, flown from a freighter's stern; (4) the mark stamped into a white enamel plant badge; "
                "(5) the mark burned into the lid of a wooden crate."),
        colours="steel grey, frost white, dried-blood maroon",
        short_emblem="a steel meat hook bent into a ship's anchor with a chain-link eye; back-of-hand tattoo; fist to chest sign; steel-grey pennant; stamped crate lid",
        turf=("Turf-dressing sheet: a street in 'Russia' under the bluff by the docks. A meatpacking plant's white "
              "tiled front with refrigerated trucks backed into the bays; steel meat hooks hung along a chain-link "
              "fence as the house's boundary mark; a banquet hall with heavy maroon curtains and a crystal chandelier "
              "glowing in its window; a small onion-domed chapel at the end of the street; a freighter's hull filling "
              "the gap between warehouses. All signage is blank or abstract."),
        turf_short="'Russia' under the bluff: white-tiled meat plant, hooks hung on a fence as boundary marks, chandelier-lit banquet hall, onion-domed chapel, freighter hull",
        vehicle=dict(id="AIR-12", name="Snowbound 'Babushka'", kind="Soviet-era transport helicopter",
                     body="a long boxy fuselage, five-blade main rotor, clamshell rear doors",
                     livery=("faded steel-grey with a frost-white belly band, the white hook-anchor mark on the tail boom, "
                             "a maroon stripe under the cockpit, clamshell doors open to show carpet on the cabin walls "
                             "and a brass samovar bolted by the door."),
                     short="faded steel grey, frost-white belly band, white hook-anchor on the tail, maroon stripe, carpeted cabin and samovar",
                     src="DOS-54 (card not readable here); roster v3 AIR-12 (Volkov ship-to-shore lifter; renamed ED-046)"),
    ),
    dict(
        name="the Red Lotus Triads", dos="DOS-55",
        what="the Chinese house of Chinatown on the gorge floor: wet-market rackets, firework smuggling, hit squads with pistols and cleavers, keepers of the Notary",
        ranks=["the boss, the Dragon Head Mak Ching-lun: lean, sixties, very short grey hair, a long calm face, a jade ring, a black mandarin-collar jacket",
               "the lieutenant, the enforcer captain: a man in his forties in a black Golden Needle Hall Thousand-Pocket Jacket, a cleaver holstered at the small of his back",
               "the soldier, a hit-squad gunman: a black windbreaker with a red silk lining showing, a pistol in each hand held low, a cleaver at the belt",
               "the specialist, the firework master: an old man with burn-spotted hands, a heavy canvas apron, coils of fuse over one shoulder",
               "the civilian face, a wet-market fishmonger: white rubber boots, a rubber apron, a gold tooth, a cleaver for fish"],
        short_ranks="Dragon Head in mandarin collar and jade ring; enforcer captain in a silk jacket; gunman with two pistols and a cleaver; burn-handed firework master; wet-market fishmonger",
        emblem=("An original house mark: a lotus flower whose red petals are drawn as fanned firework rockets, its "
                "centre a single round coin with a square hole. Around it: (1) a lotus bud tattooed on the inner "
                "wrist; (2) a hand sign, the thumb pressed to the third finger with the others straight; (3) a red "
                "pennant with a black lotus flown from a firework barge; (4) the mark pressed in red wax on the seal of "
                "a firework crate; (5) the mark carved in a jade ring."),
        colours="lacquer red, black, old gold, a cold jade-green accent",
        short_emblem="red lotus of fanned firework rockets round a square-holed coin; wrist bud tattoo; thumb-to-third-finger sign; red pennant; wax crate seal; jade ring",
        turf=("Turf-dressing sheet: a Chinatown street on the gorge floor, cliffs rising on either side. Red paper "
              "lanterns without characters strung across the street; a small street shrine with oranges, incense and "
              "a red lotus painted behind it; a wet market's tiled stalls, steam and fish crates; a mural of carp "
              "swimming up a waterfall on a gable end; firework crates stacked behind a shop grille. All signage is "
              "blank or abstract shapes."),
        turf_short="Chinatown gorge street: character-free red lanterns, street shrine with oranges and incense, wet market steam, carp mural, firework crates",
        vehicle=dict(id="SEA-32", name="Firework Barge 'Dragon Deck'", kind="flat harbour barge rigged for firework barrages",
                     body="a broad flat steel deck crowded with mortar racks and launch tubes, a small wheelhouse aft",
                     livery=("lacquer-red hull with an old-gold band at the gunwale, the black-and-red lotus mark large on "
                             "the wheelhouse, black mortar racks, red pennants on short masts, paper lanterns along the "
                             "rails."),
                     short="lacquer-red hull with old-gold band, big lotus mark on the wheelhouse, black mortar racks, red pennants",
                     src="DOS-55 (card not readable here); roster v3 SEA-32 (Chinatown firework barrages, Red Lotus Triads)"),
    ),
    dict(
        name="the Kuro-Kai Syndicate", dos="DOS-56",
        what="the Japanese house of Little Okinawa on the bluff, with a corporate tower in New Downtown: centuries-old blood oaths and blade precision",
        ranks=["the boss, the oyabun Tokuzo Ebisawa: slight and very straight, late seventies, short white hair, the tip of his left little finger missing, a charcoal three-piece suit",
               "the lieutenant, Michiyo Ebisawa, the oyabun's daughter who leads the drift enforcers: about thirty, short black hair, an indigo racing jacket over a black suit, thin driving gloves",
               "the soldier, a clan man: a black suit, a white shirt open at the collar, a short blade wrapped in an indigo cloth bag, a full back of original tattoo work showing at the collar",
               "the specialist, the clan's insurance man from the New Downtown tower: a grey suit, rimless glasses, a slim laptop and a thick paper file",
               "the civilian face, a pachinko parlour manager: a shiny silver waistcoat, a bow tie, a headset, a tray of steel balls"],
        short_ranks="slight oyabun, missing fingertip; Michiyo in indigo racing jacket over a suit; clan man with cloth-wrapped blade; insurance man with file; pachinko manager in silver waistcoat",
        emblem=("An original house mark: an indigo circle broken by a single clean black diagonal stroke like a blade "
                "cut, with three small dots beneath. Around it: (1) original back tattoo work of sea waves and a "
                "shisa lion-dog (Okinawan guardian), shown on a figure's back; (2) a hand sign, two fingers laid flat "
                "across the opposite palm like a blade on a whetstone; (3) an indigo cloth banner hung in a doorway "
                "with the white cut-circle; (4) the mark as a lapel pin in brushed steel; (5) the mark etched on a "
                "steering wheel's centre."),
        colours="indigo, black, bone white",
        short_emblem="indigo circle cut by one black blade stroke, three dots; wave-and-shisa back tattoo; two fingers on palm sign; indigo doorway banner; steel lapel pin",
        turf=("Turf-dressing sheet: a street on the Little Okinawa bluff above the sea. Indigo doorway curtains "
              "without characters; stone shisa lion-dogs on gateposts and roof ridges; a small roadside shrine with "
              "a weathered stone and a fresh offering; a pachinko parlour's glow at the corner; roll-up garage "
              "shutters with tuned cars inside; the mountain road's switchbacks visible behind. All signage is blank "
              "or abstract."),
        turf_short="Little Okinawa bluff street: character-free indigo curtains, stone shisa on gateposts and roofs, roadside shrine, pachinko glow, garage shutters",
        vehicle=dict(id="JDM-28", name="the roster's Kuro-Kai drift-enforcer sedan (in-world name kept in the roster)", kind="1990s four-door executive sedan, slammed",
                     body="a long low four-door saloon on deep-dish wheels, VIP stance, white lace seat covers",
                     livery=("deep indigo pearl paint, the white cut-circle mark small on each rear pillar, black "
                             "deep-dish wheels, white lace seat covers visible through tinted glass, a thin bone-white "
                             "pinstripe along the sill."),
                     short="deep indigo pearl, small white cut-circle mark on rear pillars, black deep-dish wheels, white lace seat covers",
                     src="DOS-56 (card not readable here); roster v3 JDM-28 (Kuro-Kai Drift Enforcers); named by ID and kind (DOS-74 precedent)",
                     flags="roster in-world name carries a real model word; named by ID and kind"),
    ),
    dict(
        name="the Sovereign Crown", dos="DOS-57",
        what="the street council of the Hood in Old Downtown: a disciplined housing-project coalition taxing every block, in purple and gold",
        ranks=["the boss, the council's chairman Leland Mabry: a heavy man in his sixties in a purple double-breasted suit with a gold pocket square",
               "the lieutenant, Marcus 'Cardinal' Hale: tall, shaved head, full black beard, a deep red overcoat over a black roll-neck, a gold signet",
               "the soldier, a corner-crew captain: a purple BLOCKSMITH Throne Tracksuit with gold piping, a gold chain, white sneakers, a walkie-talkie",
               "the specialist, the block tax collector: a woman in her fifties in a gold-buttoned purple cardigan, a tally book and a zip cash bag",
               "the civilian face, a shoe-shine throne operator: a man in a gold waistcoat and purple apron beside his raised leather throne chair"],
        short_ranks="chairman in purple double-breasted; Cardinal Hale in red overcoat; corner captain in purple tracksuit; tax collector with tally book; shoe-shine throne man",
        emblem=("An original house mark: a crown whose five points are five housing-project towers, gold on purple. "
                "Around it: (1) the tower-crown tattooed on the side of the neck; (2) a hand sign, the right hand flat "
                "and raised with the three middle fingers spread like crown points; (3) a purple banner with the gold "
                "tower-crown hung from a project balcony; (4) gold stitching of the mark on a tracksuit's chest; "
                "(5) the mark as a gold signet."),
        colours="royal purple and gold, on brick red and black",
        short_emblem="gold crown of five housing towers on purple; neck tattoo; three-finger crown sign; balcony banner; chest stitch; gold signet",
        turf=("Turf-dressing sheet: a block of the Hood in Old Downtown, brick project towers around a courtyard. "
              "Railings and stoops painted purple and gold; a gable-end mural of a crowned tower skyline (no "
              "lettering); a shoe-shine throne on the corner; the Gold Cage streetball court's chain-link behind; a "
              "new condo going up behind hoardings painted in the Crown's own purple and gold. All signage is blank "
              "or abstract."),
        turf_short="the Hood: purple-and-gold railings and stoops, crowned-tower mural, shoe-shine throne, caged court, condo hoardings in the Crown's own colours",
        vehicle=dict(id="DOM-02", name="the roster's Rich Ghetto takeover muscle car (in-world name kept in the roster)", kind="modern supercharged muscle coupe",
                     body="a long-hood two-door coupe with a supercharger bulge and a front splitter",
                     livery=("deep purple metallic with fine gold pinstripes on the hood bulge, gold multi-spoke wheels, "
                             "the gold tower-crown small on each front wing, black leather inside."),
                     short="deep purple metallic, fine gold pinstripes, gold wheels, small gold tower-crown on the front wings",
                     src="DOS-57 (card not readable here); roster v3 DOM-02 (The Rich Ghetto Takeover King); named by ID and kind",
                     flags="roster in-world name carries a real trim word; named by ID and kind"),
    ),
    dict(
        name="the Cártel del Eclipse", dos="DOS-60",
        what="the narco house of Latin Town and the Marina, Ambrose's: armoured convoys, semi-submersibles, never a theatrical act, every murder done on paper",
        ranks=["the boss, Ambrose: a heavy calm man in his sixties, white hair and moustache, a plain navy suit, no rings",
               "the lieutenant, Leandro 'Ruedas' Cuevas, head of the runs: a heavy man in a plain work jacket with a pistol under it, who never walks further than from a cab to a counter",
               "the lieutenant's opposite, Ellis Ketley, the envelope man and head of the quiet men: lean, forties, a plain navy suit, a sealed envelope",
               "the soldier, a convoy driver: a plain dark work jacket with nothing on it, jeans, work boots, a thermos",
               "the civilian face, a clerk at the bonded customs shed on the Marina: a short-sleeved white shirt, a lead seal crimper on a lanyard"],
        short_ranks="Ambrose in plain navy; Ruedas in a work jacket with a gun under it; envelope man Ketley; plain-jacketed convoy driver; customs-shed clerk with seal crimper",
        lineup_note="Navy and plain, no rings, nothing anyone could describe: the house's look is its absence of one.",
        emblem=("The house shows no colours, so its identity sheet shows the absence: (1) at the centre, an original "
                "blind-embossed paper seal, a black disc sliding over a thin navy ring (an eclipse), pressed into a "
                "cream document with no ink; (2) a plain forearm with no tattoo, drawn as a study; (3) a hand sign, "
                "two fingers laid on a closed ledger; (4) a plain navy pennant with nothing on it on a "
                "semi-submersible's mast; (5) a lead seal on a customs-shed door."),
        colours="navy, sun-faded white, lead grey",
        short_emblem="blind-embossed eclipse seal on cream paper; a bare forearm (no tattoos by rule); two fingers on a closed ledger; blank navy pennant; lead seal",
        turf=("Turf-dressing sheet: a canal street in Latin Town at the Marina's edge. Clean pastel villa walls with no "
              "graffiti at all; plain convoy trucks parked in a perfect row; a bonded customs shed with a lead seal "
              "on its street door; a cathedral's bell tower at the end of the street; a canal with a moored launch. "
              "Nothing marks the ground, and that is the mark. All signage is blank."),
        turf_short="Latin Town canal street: spotless pastel walls, plain convoy trucks in a perfect row, customs shed with a lead seal, cathedral tower",
        vehicle=dict(id="SVC-04", name="Caravan 6x6 Convoy Truck", kind="six-wheel-drive armoured convoy truck",
                     body="a tall cab-forward truck on six big wheels with an armoured box body",
                     livery=("plain navy, completely unmarked, no stripes and no emblem, clean as if washed that morning, "
                             "dark tinted armoured glass, black wheels."),
                     short="plain navy, completely unmarked, spotless, dark armoured glass, black wheels",
                     src="DOS-60 draft (navy and plain; convoys); roster v3 SVC-04 (Cártel del Eclipse, BlackStone)"),
        src="DOS-60 draft (group 1, unreviewed); passdown 4.1, 6.1",
    ),
    dict(
        name="the Chinchilla Kings", dos="DOS-59",
        what="the street kings of the Hood who answer to the Sovereign Crown: floor-length chinchilla coats, platform alligator shoes and diamond goblets",
        ranks=["the boss, the King: a tall man in his fifties in a floor-length silver-grey chinchilla coat over a purple silk suit, platform alligator shoes, a diamond-set goblet in one hand, a gold cane",
               "the lieutenant, Sticker, who grades cars: a sharp man in his forties in a short chinchilla jacket, a gold chain, a roll of orange grading stickers on his wrist",
               "the soldier, a lowrider driver: a pressed white shirt buttoned to the collar, creased black trousers, a gold rope chain, slicked hair",
               "the specialist, the fur keeper: an older woman in black with a fur brush and a cedar garment bag",
               "the civilian face, the owner of a velvet-and-chandelier lounge: a man in a burgundy smoking jacket with a cigar"],
        short_ranks="the King in floor-length chinchilla, platform gators, diamond goblet; Sticker with grading stickers; lowrider driver; fur keeper; lounge owner",
        emblem=("An original house mark: a diamond-faceted goblet beneath a small gold crown of tower points (the "
                "Crown's mark, worn small, in deference). Around it: (1) the goblet tattooed on the back of the hand; "
                "(2) a hand sign, the goblet raised with the little finger out; (3) a purple velvet banner with the gold "
                "goblet in a lounge window; (4) the mark engraved on a gold cane head; (5) the mark in gold leaf on a "
                "lowrider's trunk lid."),
        colours="silver-grey fur, gold, a purple accent that defers to the Crown",
        short_emblem="diamond goblet under a small Crown tower-crown; hand tattoo; goblet-raise sign; purple velvet banner; gold cane head; gold-leaf trunk mark",
        turf=("Turf-dressing sheet: the Kings' block of the Hood at night. Lowriders lined at the kerb, one lifted on "
              "its hydraulics; a ground-floor lounge with velvet curtains and a crystal chandelier glowing through "
              "the window; a shoe-shine throne; purple and gold railings that show whose ground it is. All signage "
              "is blank or abstract."),
        turf_short="the Kings' block at night: lowriders at the kerb, one lifted on hydraulics, velvet-and-chandelier lounge, shoe-shine throne, purple-gold railings",
        vehicle=dict(id="DOM-19", name="Chinchilla Low-64", kind="mid-1960s full-size lowrider",
                     body="a long low hardtop on gold wire knock-off rims with competition hydraulics",
                     livery=("silver-grey candy paint with gold-leaf scrollwork, the gold goblet mark on the trunk lid, a "
                             "velvet and chandelier interior, the body lifted on its hydraulics at the front."),
                     short="silver-grey candy, gold-leaf scrollwork, goblet mark on the trunk, velvet chandelier interior, nose up on hydraulics",
                     src="DOS-59 (card not readable here); roster v3 DOM-19 (Chinchilla Kings Lowrider)"),
        src="DOS-59 (card not readable here); GDD p13 (Chinchilla Kings); helper notes (Sticker's car grades)",
    ),
]


def build():
    for h in HOUSES:
        src = h.get('src', "%s (card not readable here); passdown 6.1, A2 (Gate 9 names)" % h['dos'])
        f = dict(name=h['name'][0].upper() + h['name'][1:], what=h['what'], ranks=h['ranks'],
                 short_ranks=h['short_ranks'], emblem=h['emblem'], colours=h['colours'],
                 short_emblem=h['short_emblem'], src=src, era="1", status="[LOOK PROPOSED]",
                 lineup_note=STRAIGHT + " " + h.get('lineup_note', ''), lineup_sheet="Rank lineup sheet")
        lineup(PART, f)
        emblem(PART, f)
        scene(PART, f, dict(sheet="Turf-dressing sheet", scene=h['turf'] + " " + STRAIGHT, short=h['turf_short'],
                            lead="Environment concept art for"))
        livery(PART, f['name'], dict(h['vehicle'], status="[LOOK PROPOSED]"))


INTRO = """# Part 4: The great houses

The six great houses, "the Real Deals" (DOS-53 to DOS-57 and DOS-60, the Cártel del Eclipse), plus the Chinchilla Kings (DOS-59), who answer to the Sovereign Crown. DOS-58, Cardinal Block and Cobalt Court, is the Crown's own two blocks; their men (Cardinal Hale, Cobalt Reyes) are drawn in part 3 and Cardinal stands in the Crown's lineup here.

Per house: a rank lineup (boss, lieutenant, soldier, specialist, and a civilian front-business face), an original emblem and colours sheet (insignia, tattoo, hand sign, flag), a turf-dressing sheet (how their streets are marked, without text), and a crew-vehicle livery on a roster vehicle. **The great houses are played dead straight**: no comedy in their art; what gets roasted in each is its contradiction, which the turf sheets show without a wink (the Crown's own condo hoardings, the Castellano shrine to men whose widows it robs).

**Route for look details.** The Gate 9 dossiers were not readable here. Purple and gold for the Crown is canon; "navy and plain" for the Eclipse is the DOS-60 draft's proposal from DOS-10; the Chinchilla Kings' coats, gators and goblets are the GDD's. Every emblem, tattoo, hand sign, flag and the rest of the colours are [LOOK PROPOSED], screened against real gang, national and organised-crime marks (no real yakuza crest, no thieves' stars, no real triad or street-gang sign), and listed in the review sheet.

**Vehicles.** Each livery uses a roster vehicle by its ID. Where the roster's in-world name carries a real model word (JDM-28, DOM-02), the prompt names the vehicle by ID and kind, following the DOS-74 draft's precedent, and the review sheet says so. No roster vehicle is renamed.
"""
