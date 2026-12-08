"""Part 5: every other faction. Lineup, emblem, leader portrait, a scene, and liveries on roster vehicles."""
from common import REG, guard_short
from sheets import lineup, emblem, scene, livery, portrait

PART = "05_other_factions.md"
SECTIONS = {}

SATIRE = ("The joke is in what they do, never in who they are: every figure is drawn as a real, specific "
          "person with dignity of craft, and the comedy comes from behaviour and props.")
STRAIGHT = "Played straight: grounded crime-drama realism, no caricature."

# Era 1 has a real-world tech ceiling (DOS-87): present-day quadruped security robots and drones exist.
TECH_FIX = ("no robots or implants on show",
            "no robots beyond present-day commercial quadruped security robots and quadrotor drones, "
            "nothing glowing or futuristic, no implants on show")


def _src(dos, extra=""):
    s = "%s draft (Gate 10, unpublished)" % dos
    return s + ("; " + extra if extra else "")


def faction(fx):
    """fx keys: name, dos, what, ranks, short_ranks, emblem, colours, short_emblem, leader (dict),
    scenes (list), vehicles (list), era, status, flags, lineup_note, src."""
    era = fx.get('era', "1")
    status = fx.get('status', "[LOOK PROPOSED]")
    src = fx.get('src') or _src(fx['dos'])
    flags = fx.get('flags', "")
    note = fx.get('lineup_note', '') + " " + fx.get('register', SATIRE)
    f = dict(name=fx['name'], what=fx['what'], ranks=fx['ranks'], short_ranks=fx['short_ranks'],
             emblem=fx['emblem'], colours=fx['colours'], short_emblem=fx['short_emblem'], src=src,
             era=era, status=status, lineup_note=note.strip(), lineup_sheet="Lineup sheet", flags=flags)
    start = len(REG.items)
    lineup(PART, f)
    emblem(PART, f)
    ld = fx.get('leader')
    if ld:
        c = dict(name=ld['name'], body=ld['body'], wear=ld['wear'], short=ld['short'], src=ld.get('src', src),
                 era=ld.get('era', era), status=ld.get('status', status), flags=ld.get('flags', flags))
        portrait(PART, c, ld['setting'], ld['sshort'])
    for s in fx.get('scenes', []):
        scene(PART, f, dict(s, note=(s.get('note', '') + " " + fx.get('register', SATIRE)).strip()))
    for v in fx.get('vehicles', []):
        livery(PART, f['name'], dict(v, src=v.get('src', src + "; roster v3 " + v['id']), era=v.get('era', era),
                                     status=v.get('status', status)))
    if fx.get('short_guard'):
        for i in REG.items[start:]:
            i['short'] = guard_short(i['short'], fx['short_guard'])
    if fx.get('techfix'):
        for i in REG.items[start:]:
            i['text'] = i['text'].replace(*TECH_FIX)
            i['short'] = i['short'].replace("Nothing sci-fi visible.", "Present-day tech only, nothing futuristic.")
    return REG.items[start]['id']


GROUPS = []

# ---------------------------------------------------------------- the city's power
POWER = [
    dict(name="BlackStone Asset Group", dos="DOS-61",
         what="the private-equity security contractor that buys the city's distress: armed appraisers who value a block while they clear it",
         ranks=["the regional director, Preston Esterly: forties, pleasant, a grey quarter-zip over an open collar, a conference badge from another city still clipped to his belt",
                "the chief appraiser, Doreen Pennock: fifties, reading glasses on a beaded chain, a charcoal fleece, a clipboard of orange valuation stickers",
                "a contractor: charcoal fleece over a plate carrier, a bodycam on the chest, a four-tube night-vision mount folded up on the helmet, a carbine slung low",
                "a bailiff: a hi-vis tabard over the fleece, a pry bar and a roll of orange stickers",
                "the civilian face, a leasing agent: a navy blazer, a branded tote with no visible mark, a tablet showing a floor plan"],
         short_ranks="pleasant director in grey quarter-zip with conference badge; chief appraiser with orange stickers; contractor in charcoal fleece, bodycam, four-tube NVGs; bailiff in hi-vis; leasing agent",
         emblem=("An original company mark: a plain black square with one corner cut away, like a folded property "
                 "deed. Around it: (1) the mark as a small embroidered patch on a charcoal fleece chest; (2) an "
                 "orange circular valuation sticker with only a bar code-like pattern of lines, slapped on a door; "
                 "(3) the mark stencilled matte on an armoured truck's door; (4) a lanyard card with the mark; (5) "
                 "the hand sign, a flat palm held out at chest height, the 'stay back' of a man paid by the hour."),
         colours="charcoal, matte black, safety orange",
         short_emblem="black square with one corner cut like a folded deed; fleece patch; orange valuation sticker; matte truck stencil; flat-palm 'stay back'",
         leader=dict(name="Preston Esterly", body="BlackStone's regional director, forties, white, trim, pleasant and tired, the face of a man between flights",
                     wear="a grey quarter-zip over an open collar, a conference badge from another city clipped to his belt, a wallet thick with hotel key cards",
                     short="pleasant forties director in grey quarter-zip, another city's conference badge on his belt",
                     setting="a requisitioned school gym turned field office, folding tables, maps of the city's blocks in orange stickers; he checks his phone.",
                     sshort="requisitioned school gym field office, orange-stickered block maps"),
         scenes=[dict(sheet="Scene key art", style="keyart", lead="Key art for",
                      scene=("A residential block at dawn: two armoured trucks at the kerb, charcoal-fleeced contractors "
                             "with bodycams walking a family's furniture out to the pavement while an appraiser presses "
                             "an orange sticker onto the front door; a BlackStone light helicopter hangs over the roofs."),
                      short="dawn eviction: armoured trucks, contractors carrying out furniture, appraiser stickering the door, helicopter overhead")],
         vehicles=[dict(id="SVC-03", name="Kurier 3500 Armored Van", kind="armoured high-roof cargo van",
                        body="slab-sided armoured panels, ballistic glass, run-flat tyres, roof hatch",
                        livery="matte charcoal with the black cut-corner square small on the front doors, safety-orange reflective chevrons on the rear doors, a roof light bar unlit.",
                        short="matte charcoal, small cut-corner square on doors, orange rear chevrons, unlit light bar"),
                   dict(id="AIR-16", name="Little-Bird 6 'Killer Egg'", kind="small egg-shaped light helicopter with skids",
                        body="bulbous glass nose, short tail boom, side benches over the skids",
                        livery="matte charcoal with a safety-orange tail band and the cut-corner square on the tail; drawn by ID and kind because the roster name carries a real aircraft nickname.",
                        short="matte charcoal, orange tail band, cut-corner square on tail",
                        flags="roster-name-real-word: named by ID and kind")]),
    dict(name="The ship's company of the MY Good Standing", dos="DOS-62",
         what="the crew of the carrier-sized gigayacht where the city's owners meet offshore, a staff that serves and guards in one uniform",
         ranks=["the captain, Edmund Ashcombe: tall and narrow, owner's whites without ribbons, hands behind his back",
                "the chief steward, Clive Haddow: compact, sixties, a white mess jacket, a silver tray held level as a spirit level",
                "a steward: a white mess jacket cut loose under the left arm, where a short carbine hangs on a sling, white gloves",
                "a deckhand: navy polo and shorts, deck shoes, a mooring line coiled over a shoulder",
                "the civilian face, a guest liaison: a linen suit, an earpiece, a guest list on a leather folder"],
         short_ranks="tall captain in ribbonless whites; chief steward with level tray; white-jacketed steward with carbine under the left arm; navy deckhand; linen-suited guest liaison",
         emblem=("An original ship's mark: a ring buoy with a single horizontal line through it like a balance beam. "
                 "Around it: (1) the mark in gold thread on a white mess-jacket cuff; (2) a navy house flag with the "
                 "white mark at the stern; (3) the mark etched on a crystal tumbler; (4) the mark on a tender's bow; "
                 "(5) a pocket-square fold the stewards all use, three points."),
         colours="white, navy, pale gold",
         short_emblem="ring buoy crossed by one level beam; gold-thread cuff; navy house flag; etched tumbler; three-point pocket fold",
         leader=dict(name="Captain Edmund Ashcombe", body="master of the MY Good Standing, sixties, tall and narrow, weathered pale skin, a still, unreadable face",
                     wear="the owner's whites without ribbons, a white cap held under the arm",
                     short="tall narrow sixties captain in ribbonless whites",
                     setting="the bridge wing, the ship's long white deck behind; the bridge has no wheel and he touches nothing.",
                     sshort="bridge wing with no wheel, long white deck behind"),
         scenes=[dict(sheet="Location key art", lead="Environment concept art for",
                      scene=("The MY Good Standing at dusk at anchor off the coast, a ship the length of an aircraft "
                             "carrier in white and navy, its stern garage open, a black limousine tender gliding out, "
                             "tiny white-jacketed stewards lining the rail, the city's lights low on the horizon."),
                      short="carrier-length white gigayacht at dusk, stern garage open, limo tender gliding out, stewards at the rail")],
         vehicles=[dict(id="SEA-29", name="Limo Tender 12 'Night Call'", kind="enclosed limousine tender boat",
                        body="long low enclosed cabin, tinted glass, varnished deck",
                        livery="gloss navy hull, white enclosed cabin, pale-gold pinstripe, the ring-buoy mark small on the bow.",
                        short="gloss navy hull, white cabin, pale-gold pinstripe, ring-buoy mark on bow"),
                   dict(id="SEA-30", name="Orange Pod Lifeboat", kind="enclosed davit-launched lifeboat",
                        body="fully enclosed rounded orange shell, hatch and small portholes",
                        livery="regulation safety orange with a thin navy waterline and the ring-buoy mark in white beside the hatch.",
                        short="safety orange, thin navy waterline, white ring-buoy mark by the hatch")],
         register=STRAIGHT),
    dict(name="The Stein Island garrison", dos="DOS-63",
         what="the private garrison of the financier's island: contractors with an airstrip and a missile battery, guarding guests who are all adults",
         ranks=["the commander, Judith Tremlett: grey hair scraped back, tan field shirt with no insignia, an earpiece, a map case",
                "the approvals officer, Gavin Sorley: thin, a clipboard of guest manifests, a polo shirt and lanyard",
                "a guard: tan field shirt with a sleeve number patch, plate carrier, a rifle held at the low ready",
                "a missile-battery technician: coveralls, ear defenders round the neck",
                "the civilian face, the dock receptionist, an adult woman in her thirties: a white sundress and a tablet, smiling at the jetty"],
         short_ranks="commander in plain tan field shirt with map case; approvals officer with manifests; numbered-sleeve guard; battery tech in coveralls; smiling dock receptionist",
         emblem=("An original garrison mark: a closed padlock drawn as a palm tree, the shackle as the fronds. "
                 "Around it: (1) a sleeve number patch, the digits shown as plain abstract bars; (2) the mark on a "
                 "jetty gate; (3) a tan pennant on the airstrip windsock pole; (4) the hand sign, two fingers tapped to "
                 "the earpiece; (5) the mark on a guest wristband."),
         colours="tan, sand, sea-glass green",
         short_emblem="padlock drawn as a palm tree; sleeve patch; jetty gate; tan pennant; two fingers to the earpiece",
         leader=dict(name="Judith Tremlett", body="commander of the Stein Island garrison, fifties, lean, sun-lined, utterly composed",
                     wear="grey hair scraped back, a tan field shirt with no insignia, an earpiece, the statement of work in a map case carried like a sidearm",
                     short="lean fifties commander, grey hair scraped back, plain tan field shirt, map case like a sidearm",
                     setting="the island airstrip in hard noon light, a missile battery under netting at the edge.",
                     sshort="island airstrip at noon, missile battery under netting"),
         scenes=[dict(sheet="Location key art", lead="Environment concept art for",
                      scene=("Stein Island from the water: a white jetty, a palm-lined airstrip, a radar dome, a missile "
                             "battery under camouflage netting on the headland, a tan-shirted patrol on the beach."),
                      short="island from the water: white jetty, palm airstrip, radar dome, netted missile battery, beach patrol")],
         flags="hard-limit: no minors anywhere on the island; Gill Bates never on Stein Island",
         register=STRAIGHT),
    dict(name="FBPD and the Loose Cannon Precinct", dos="DOS-64",
         what="the city's police, run as a press office: the brass for the camera and the Loose Cannon Precinct for everything else",
         ranks=["the acting chief, Warren Quarles: tall, grey dress uniform, cap under his arm, standing behind an unseen mayor's left shoulder",
                "the precinct sergeant, Randall Ivey: thick-set, rolled sleeves, a coffee cup that never leaves his hand",
                "a Loose Cannon detective: rumpled raincoat, loosened tie, a shotgun on a sling under the coat",
                "a patrol officer: dark blue uniform, an original shield-shaped badge with no readable text, a radio on the shoulder",
                "the civilian face, the press officer: a navy pantsuit, a lectern microphone clipped to her lapel"],
         short_ranks="tall acting chief in grey dress uniform, cap under arm; sergeant with coffee; rumpled Loose Cannon detective with shotgun under raincoat; patrol officer; press officer",
         emblem=("An original city police shield: a seven-point shield shape with a lighthouse and three waves, no "
                 "words. Around it: (1) the shield as a cap badge; (2) a shoulder patch; (3) the precinct's unofficial "
                 "mark, a cannon with a cracked barrel, as a coffee-mug sticker; (4) the shield on a car door; (5) the "
                 "press-conference backdrop, the shield repeated in a grid."),
         colours="dark navy, silver, sodium yellow",
         short_emblem="seven-point shield with lighthouse and waves; cap badge; patch; precinct's cracked-cannon mug sticker; car door; press backdrop grid",
         leader=dict(name="Acting Chief Warren Quarles", body="the acting chief of police, late fifties, tall, silver-haired, a face arranged for cameras",
                     wear="a grey dress uniform with an original silver shield, white gloves, cap under his arm",
                     short="tall silver-haired acting chief in grey dress uniform, cap under arm",
                     setting="the steps of City Hall during a press conference, flashbulbs, a lectern just out of frame.",
                     sshort="City Hall steps, flashbulbs"),
         scenes=[dict(sheet="Scene key art", style="keyart", lead="Key art for",
                      scene=("A night command post: an armoured police truck with its rear doors open, monitors inside, "
                             "officers in dark navy behind a line of sawhorses, the chief giving a statement to cameras "
                             "while behind him, out of the light, the Loose Cannon detectives load shotguns into a sedan."),
                      short="night command post: armoured truck, sawhorses, chief briefing cameras while detectives load shotguns behind")],
         vehicles=[dict(id="DOM-10", name="Interceptor Crown V8", kind="2011-era full-size police sedan",
                        body="long boxy sedan body, push bar, spotlight on the A-pillar",
                        livery="black and white doors, the seven-point shield on each front door, a roof light bar, no lettering; drawn by ID and kind because the roster name carries a real model word.",
                        short="black-and-white, shield on doors, light bar, push bar",
                        flags="roster-name-real-word: named by ID and kind"),
                   dict(id="AIR-14", name="Jet-Ranger 206 'Eye in the Sky'", kind="light police helicopter",
                        body="slim cabin, long tail boom, nose searchlight",
                        livery="dark navy with a silver belly band and the shield on the tail, searchlight lit; drawn by ID and kind because the roster name carries a real model name.",
                        short="dark navy, silver belly band, shield on tail, searchlight",
                        flags="roster-name-real-word: named by ID and kind"),
                   dict(id="SEA-18", name="Harbor Patrol Defender 33", kind="aluminium harbour patrol boat",
                        body="grey foam collar, enclosed wheelhouse, triple outboards",
                        livery="dark navy hull, grey collar, a sodium-yellow stripe, the shield on the wheelhouse.",
                        short="navy hull, grey collar, yellow stripe, shield on wheelhouse")],
         register=STRAIGHT + " " + SATIRE),
]

PURGE = [
    dict(name="The Boomers", dos="DOS-65",
         what="the retirees who vote, petition and, on Curfew Night, patrol: neighbourhood watch with a county plat book",
         ranks=["the leader, Beverly Sandquist, 76: grey wool coat, an armband, a whistle on a shoelace, the county plat book under her arm",
                "a block captain: golf shirt, khakis, a handheld radio, a visor",
                "a patroller: a windbreaker, reading glasses up on the head, a big torch",
                "a petition driver: a cardigan, a clipboard and a pen on a string",
                "the civilian face, a retired dentist with a garden hose and a lawn sign with no text"],
         short_ranks="Beverly, 76, grey wool coat, armband, whistle on a shoelace, plat book; golf-shirt block captain with radio; windbreaker patroller with torch; cardigan petitioner; retiree with hose",
         emblem=("An original watch mark: an open eye inside a house outline with a picket fence for lashes. Around it: "
                 "(1) an armband with the mark; (2) a lawn sign with only the mark; (3) a window sticker; (4) the hand "
                 "sign, two fingers pointed at the eyes then at you; (5) the mark on a golf cart's front."),
         colours="beige, navy, sun-faded red",
         short_emblem="eye inside a house outline with picket-fence lashes; armband; lawn sign; window sticker; eyes-on-you sign",
         leader=dict(name="Beverly Sandquist", body="leader of the Boomers, 76, small, upright, white perm, sharp eyes",
                     wear="a grey wool coat, an armband, a whistle on a shoelace, the county plat book under her arm",
                     short="upright 76-year-old in grey wool coat, armband, whistle on a shoelace, plat book",
                     setting="a church-hall folding table during a zoning meeting, coffee urn behind.",
                     sshort="church-hall zoning meeting"),
         scenes=[dict(sheet="Scene key art", style="keyart", lead="Key art for",
                      scene=("Curfew Night on a block of old brownstones: retirees in wool coats and golf shirts patrol with "
                             "torches and radios, an armoured golf cart idling at the kerb, every stoop light on, "
                             "curtains twitching."),
                      short="brownstone block on Curfew Night: retirees patrol with torches and radios, armoured golf cart, stoop lights")],
         vehicles=[dict(id="DOM-12", name="Mako-Ray Split '63", kind="1963 split-rear-window sports coupe",
                        body="long hood, split rear window, chrome bumpers",
                        livery="sun-faded red paint kept perfect, a small house-and-eye sticker in the rear window, a canvas golf bag strapped to the luggage rack.",
                        short="perfect sun-faded red, eye sticker in rear window, golf bag on rack")]),
    dict(name="Antifun", dos="DOS-66",
         what="young activists against everything the city enjoys, organising by group chat and bicycle",
         ranks=["the organiser, Tobias Larrimore, 28: black wool coat, hands open, a mask folded in his pocket",
                "the second, Wren Pardee, 24: cropped hair, a canvas tote of leaflets with blank pages, a megaphone",
                "a marcher: black hoodie, scarf over the nose, a placard with an abstract symbol",
                "a medic: a backpack with a strip of white tape, a water bottle",
                "the civilian face, a barista in an apron, the same scarf at her neck"],
         short_ranks="organiser in black wool coat, hands open; second with tote and megaphone; scarfed marcher with abstract placard; volunteer medic; barista",
         emblem=("An original mark: a party hat with a line struck through it. Around it: (1) a sticker on a "
                 "lamppost; (2) a patch on a tote; (3) a stencil on a wall, done neatly; (4) the hand sign, a flat hand "
                 "lowered slowly, 'turn it down'; (5) the mark on a bicycle mudguard."),
         colours="black, oat beige, dusty green",
         short_emblem="party hat with a strike-through line; lamppost sticker; tote patch; neat wall stencil; 'turn it down' hand sign",
         leader=dict(name="Tobias Larrimore", body="Antifun's organiser, 28, slight, earnest, very polite",
                     wear="a black wool coat, hands open, a folded mask in the pocket",
                     short="earnest 28-year-old in black wool coat, hands open",
                     setting="a co-op café back room with a whiteboard covered in abstract diagrams.",
                     sshort="co-op café back room"),
         scenes=[dict(sheet="Scene key art", style="keyart", lead="Key art for",
                      scene=("A protest outside a nightclub: black-clad young people on bicycles, placards with abstract "
                             "symbols, pale smoke drifting from a canister, the bouncers watching in disbelief."),
                      short="bicycle protest outside a nightclub, abstract placards, pale smoke, baffled bouncers")]),
    dict(name="The White Hoods", dos="DOS-67",
         what="a small sawmill-town bigots' lodge: angry, badly organised old men whose hoods are pillowcases",
         ranks=["the Grand Sawyer, Lyman Strickler, 67: lean and stooped, sawdust in his eyebrows, overalls, a pillowcase hood folded in his bib pocket, a BlackStone armband",
                "the reader, Delmar Raybold: thick glasses, a cardigan, a stapled newsletter with no readable text",
                "a member: overalls, a plaid shirt, a pillowcase with crooked eye holes worn askew",
                "a member: a hunting jacket, a pillowcase hood pushed up on his head like a chef's hat",
                "the civilian face, the hardware-store owner: a shop apron, smiling for customers"],
         short_ranks="Grand Sawyer in overalls, sawdust eyebrows, pillowcase in bib, armband; bespectacled reader; overalled member in a crooked pillowcase; hood pushed up; hardware-store owner",
         emblem=("An original lodge mark: a crossed saw and broom ('the clean sweep'), with no other symbol. Around "
                 "it: (1) the mark on a sawmill's tin door; (2) a pillowcase hood with mismatched eye holes, drawn as a "
                 "plain bedding pillowcase with a floral hem; (3) the newsletter's masthead as an abstract block; (4) a "
                 "lapel pin; (5) a BlackStone armband worn over flannel."),
         colours="sawdust tan, flannel red, faded white",
         short_emblem="crossed saw and broom; floral-hem pillowcase hood with crooked eye holes; tin-door mark; lapel pin; armband over flannel",
         leader=dict(name="Lyman Strickler", body="the Grand Sawyer, 67, white, lean and stooped, sawdust caught in his eyebrows",
                     wear="overalls over flannel, a pillowcase hood folded in the bib pocket, a BlackStone armband",
                     short="lean stooped 67-year-old in overalls, sawdust in his eyebrows, pillowcase hood in bib",
                     setting="the sawmill floor, a big blade at rest, a folding table of newsletters.",
                     sshort="sawmill floor, newsletters on a folding table"),
         scenes=[dict(sheet="Scene key art", style="keyart", lead="Key art for",
                      scene=("A lodge meeting in a sawmill at night: a handful of old men in overalls sit on sawhorses, "
                             "pillowcases on their laps, the reader holding up the newsletter, every man wearing a BlackStone armband "
                             "he has never questioned; a single work lamp. Ordinary and small, not mythic."),
                      short="sawmill lodge meeting: old men on sawhorses, pillowcases on laps, newsletter read aloud, BlackStone armbands, one lamp")],
         short_guard="No robes, crosses, fire or real hate symbols.",
         flags="hesitation-kept: hate-group satire; no real robes, crosses, fire or real extremist insignia; hoods are plain pillowcases",
         register=("Satire on behaviour: the joke is the newsletter and the contractor's armband they wear without "
                   "noticing whose it is; never powerful or glamorous, and no mockery of class or looks. No real "
                   "hate-group symbols, robes, crosses or fire.")),
    dict(name="The Cave Emirate", dos="DOS-68",
         what="a quarry-tunnel cell more devoted to its video production than to anything else, filming from Sector 51",
         ranks=["the Emir, Nabil Hajjar, 52: grey beard, a dust mask round his neck, a headlamp, a black scarf he wears only for the camera",
                "the cameraman, Munir Sabbagh: a camcorder on his shoulder, a gaffer-taped light, a battery belt",
                "a fighter: quarry overalls, a dust mask, an old rifle, hard hat",
                "a sound man: a boom pole and headphones, sitting on a crate",
                "the civilian face, the quarry's night watchman, paid to look away"],
         short_ranks="grey-bearded Emir with dust mask, headlamp, camera-only black scarf; cameraman with camcorder; dusty fighter in overalls; boom-pole sound man; night watchman",
         emblem=("An original mark: a pickaxe crossed with a camcorder, inside a tunnel arch. Around it: (1) the mark "
                 "on a dust-ochre cloth backdrop with no script; (2) a lens sticker; (3) the mark spray-stencilled on a tunnel "
                 "wall; (4) a hand sign, a rectangle framed with two hands; (5) a BlackStone armband worn over overalls."),
         colours="quarry grey, black, dust ochre",
         short_emblem="pickaxe crossed with a camcorder in a tunnel arch; ochre cloth backdrop without script; framing hand sign",
         leader=dict(name="Nabil Hajjar, 'the Emir'", body="leader of the Cave Emirate, 52, grey beard, tired eyes, a director's fussiness",
                     wear="a dust mask round his neck, a headlamp, quarry overalls, a black scarf held ready for the camera",
                     short="52-year-old Emir, grey beard, dust mask, headlamp, scarf held for the camera",
                     setting="a quarry tunnel lit by work lamps, a camcorder on a tripod pointed at him.",
                     sshort="quarry tunnel, camcorder on tripod"),
         scenes=[dict(sheet="Scene key art", style="keyart", lead="Key art for",
                      scene=("Inside the quarry tunnels of Sector 51: a makeshift video set, a dust-ochre bedsheet backdrop pinned "
                             "to rock, the Emir mid-take while the cameraman waves for another, dust in the work lights."),
                      short="quarry-tunnel video set: ochre bedsheet backdrop on rock, Emir mid-take, cameraman calling for another, dusty lights")],
         short_guard="No religious symbols, script or real flags.",
         flags="hesitation-kept: terror-cell satire; no religious symbols, no script, no real flags; joke is video vanity",
         register=("Satire on behaviour (vanity about their video production), never on faith, ethnicity or language. "
                   "No religious symbols, no script, no real flag.")),
]

ORG = [
    dict(name="The G-Mafia", dos="DOS-69",
         what="the old Paradise Strip family who keep the city's count: twelve points of every house's money, counted twice, and widows paid by name",
         ranks=["the Elder, Lorcan Fitzhenry, 76: tall and spare, white close hair, a dark double-breasted suit of an old photograph's cut, a black silk band on the left sleeve",
                "the street captain, Octave Lacasse, 44: Black Creole, a fitted dark suit, a chain of taken wedding bands under his shirt collar",
                "a count clerk: a dark three-piece suit, sleeve garters, a rubber thumb",
                "a crew man: a dark peacock-blue overcoat, a motorcycle helmet under the arm",
                "the civilian face, a valet at the private tables in a short white jacket"],
         short_ranks="tall spare Elder in old-cut double-breasted suit with black sleeve band; captain with taken wedding bands on a chain; three-piece count clerk; peacock-coated crew man; valet",
         emblem=("An original mark: twelve tally strokes bound by a ribbon, like a counted bundle. Around it: (1) the "
                 "mark on a cash band; (2) a black silk sleeve band; (3) a gold tie bar engraved with the bundle; "
                 "(4) the hand sign, the thumb flicking twice across the fingertips, counting; (5) a widow's envelope "
                 "sealed with black wax."),
         colours="black, peacock blue, old gold",
         short_emblem="twelve tally strokes bound by a ribbon; cash band; black sleeve band; gold tie bar; double count flick; black-wax envelope",
         leader=dict(name="Lorcan Fitzhenry, 'the Elder'", body="head of the G-Mafia, 76, tall and spare, white hair cut close, pale eyes, an unhurried stillness",
                     wear="a dark double-breasted suit of the old photographs' cut, a black silk band on the left sleeve for the widows",
                     short="tall spare 76-year-old, white close hair, old-cut double-breasted suit, black sleeve band",
                     setting="the back room of the count, money stacked in banded bricks, a row of folding chairs along the back wall.",
                     sshort="count back room, banded bricks, folding chairs for the widows"),
         scenes=[dict(sheet="Scene key art", style="keyart", lead="Key art for",
                      scene=("The first of the month in the back room: the Elder reads from a list while women in black "
                             "sit on folding chairs along the wall; clerks in three-piece suits pass out envelopes; banded "
                             "cash on green baize."),
                      short="first of the month: Elder reads the widows' list, women in black on folding chairs, clerks hand out envelopes")],
         vehicles=[dict(id="MOT-11", name="Diavolo Power-Cruiser", kind="muscular modern power-cruiser motorcycle",
                        body="massive fuel tank, fat rear tyre, low seat, short exhausts",
                        livery="gloss black with a thin peacock-blue pinstripe and the ribbon-bound tally mark small on the tank.",
                        short="gloss black, peacock-blue pinstripe, tally mark on tank")],
         flags="hesitation-kept: no stereotype coding; the look is old-money respectability",
         register=STRAIGHT + " The family is drawn with no stereotype coding: their look is old-money respectability."),
    dict(name="The Sneakerheads", dos="DOS-70",
         what="the resale cartel of Hype Row: a trading floor for trainers, authenticators who enforce, and a walk that never creases",
         ranks=["the boss, Theo Pyo, 'Ask', 44: Korean-American, a grey suit with no tie, plain white trainers, a loupe on a cord, a phone in his left hand",
                "an authenticator of the 'Crease Police': black gloves, a UV torch, a loupe, an apron",
                "a runner: a hoodie, two shoe boxes under each arm, a bike helmet",
                "a floor trader: a puffer vest, two phones, shouting numbers silently",
                "the civilian face, a queue-camper in a folding chair with a sleeping bag"],
         short_ranks="Ask in grey suit, no tie, plain white trainers, loupe on cord; gloved authenticator with UV torch; runner with boxes; puffer-vest floor trader; queue-camper",
         emblem=("An original mark: a shoe box lid seen from above with a single crease line through it. Around it: "
                 "(1) a lapel pin; (2) a sticker on a box; (3) the authenticators' seal, a round wax-like sticker; (4) the "
                 "hand sign, a flat hand drawn across the toes, 'no crease'; (5) the mark on a trading-floor board with "
                 "abstract figures."),
         colours="box orange, white, graphite",
         short_emblem="shoe-box lid with one crease line; lapel pin; seal sticker; flat-hand 'no crease' sign",
         leader=dict(name="Theo Pyo, 'Ask'", body="boss of the Sneakerheads, 44, Korean-American, lean, unsmiling, a careful no-crease walk",
                     wear="a grey suit with no tie, plain white trainers, a loupe on a cord, a phone in his left hand",
                     short="lean 44-year-old in grey suit, no tie, plain white trainers, loupe on cord",
                     setting="the Hype Row trading floor, walls of boxes, screens with abstract price graphs.",
                     sshort="Hype Row trading floor, walls of boxes"),
         scenes=[dict(sheet="Location key art", lead="Environment concept art for",
                      scene=("Hype Row's trading floor: a converted shoe warehouse with walls of orange boxes to the "
                             "ceiling, traders on two phones each, authenticators under UV lamps at a long bench."),
                      short="converted shoe warehouse: walls of orange boxes, traders on phones, authenticators under UV lamps")],
         vehicles=[dict(id="JDM-21", name="Z-350 Widebody", kind="2000s two-seat widebody sports coupe",
                        body="long hood, short tail, wide arches, low stance",
                        livery="graphite with box-orange accents and a single white crease line along the flank; drawn by ID and kind because the roster name echoes a real model.",
                        short="graphite, box-orange accents, a white crease line on the flank",
                        flags="roster-name-real-word: named by ID and kind")]),
    dict(name="The Black Cats", dos="DOS-71",
         what="old men of a rooftop self-defence brigade, now billing for the protection they once gave free",
         ranks=["the Chairman, Thaddeus Rakestraw, 70: a leather beret, a cardigan over an old field jacket, an invoice book",
                "Brother Amos Reed, 72: tall, grey beard, binoculars, a bolt-action rifle with a worn sling",
                "a roof watcher: a knit cap, a thermos, an old rifle across the knees",
                "a runner: a younger man in a track jacket carrying invoices",
                "the civilian face, the barber downstairs, who pays on time"],
         short_ranks="Chairman in leather beret and cardigan over field jacket with invoice book; tall bearded Brother Amos with binoculars; roof watcher; runner; barber",
         emblem=("An original mark: a cat's silhouette sitting on a chimney, drawn in one line. Around it: (1) a "
                 "lapel pin; (2) the mark on an invoice book's cover; (3) the hand sign, two fingers pointed up to the "
                 "roofs; (4) a beret badge; (5) a paid sticker on a shop window. No colours flown on the roof."),
         colours="black, olive drab, brick",
         short_emblem="one-line cat on a chimney; lapel pin; invoice book; two fingers to the roofs; beret badge",
         leader=dict(name="Thaddeus Rakestraw, 'the Chairman'", body="chairman of the Black Cats, 70, Black, compact, white goatee, a patient accountant's eyes",
                     wear="a leather beret, a cardigan over an old field jacket, an invoice book in hand",
                     short="70-year-old Chairman, white goatee, leather beret, cardigan over field jacket, invoice book",
                     setting="a tar rooftop at dusk, old men with rifles at the parapet behind.",
                     sshort="tar rooftop at dusk, old men at the parapet"),
         scenes=[dict(sheet="Scene key art", style="keyart", lead="Key art for",
                      scene=("Rooftops at dusk: in the foreground the Chairman writes out an invoice in his book for a shopkeeper; behind him old men in berets and field jackets at the parapets with binoculars and "
                             "old rifles, folding chairs and thermoses, the street far below; no flags or colours on the roof."),
                      short="dusk rooftops: Chairman writing an invoice in the foreground, old men with binoculars and rifles behind, no flags")],
         register=SATIRE + " The joke is the invoice book: protection once given free, now billed."),
    dict(name="The Chosen Ones", dos="DOS-72",
         what="the diamond house: a guild that weighs stones and money with equal care, moving both in armoured vans",
         ranks=["the Scale, Margriet Claes, 63: Flemish, small, grey, dressed in black, stone tweezers and a fold of stone paper",
                "the van captain, Garo Melikian: a tailored dark coat, a machine pistol under it, an earpiece",
                "a van crewman: a long tailored coat over body armour, gloves",
                "a cutter: a grey shop coat, a loupe, a polishing wheel behind",
                "the civilian face, a jeweller behind a counter of rings"],
         short_ranks="small grey Scale in black with stone tweezers; van captain in tailored coat over a machine pistol; armoured van crewman; cutter with loupe; jeweller",
         emblem=("An original mark: a brass balance scale whose pans are two cut stones. Around it: (1) a lapel pin; "
                 "(2) a folded stone paper embossed with the mark; (3) the mark on a van's rear doors, small; (4) the hand "
                 "sign, two fingers pressed together and lifted, weighing; (5) a brass scale weight with the mark."),
         colours="black, brass, ice white",
         short_emblem="brass balance scale with two cut stones as pans; stone paper; van doors; two-finger weighing sign",
         leader=dict(name="Margriet Claes, 'the Scale'", body="head of the Chosen Ones, 63, Flemish, small and grey, a precise still face",
                     wear="plain black, stone tweezers in one hand, a fold of stone paper in the other",
                     short="small grey 63-year-old in black with stone tweezers and stone paper",
                     setting="the scale room, a long table of brass scales, one per member house.",
                     sshort="scale room, brass scales in a row"),
         scenes=[dict(sheet="Location key art", lead="Environment concept art for",
                      scene=("The scale room: a long oak table with a row of brass balance scales under green lamps, "
                             "folded stone papers, armoured vans visible through a barred window in the loading bay."),
                      short="scale room: oak table of brass scales under green lamps, stone papers, armoured vans beyond bars")],
         register=SATIRE + " The joke is the care: cash and stones weighed with the same ceremony, to the gram.",
         vehicles=[dict(id="SVC-03", name="Kurier 3500 Armored Van", kind="armoured high-roof cargo van",
                        body="slab-sided armoured panels, ballistic glass, run-flat tyres",
                        livery="gloss black with a thin brass pinstripe and the scale mark small above the rear door handle, smoked glass.",
                        short="gloss black, brass pinstripe, small scale mark on rear doors")]),
    dict(name="The Peninsula Club", dos="DOS-73",
         what="the private members' tower of New Downtown, where the city's appetites are served discreetly by staff in black",
         ranks=["the member, Mercer: silk robe in the corridor, a grey suit on the bench, never photographed",
                "the concierge, Cyril Marchbank: black tailcoat, white gloves, a leather book of names",
                "a front-desk attendant: plain black suit, an earpiece",
                "a cleaner: grey tunic, a trolley of folded towels and sealed bags",
                "the civilian face, a doorman under the awning"],
         short_ranks="member in silk robe; concierge in black tailcoat with book of names; front-desk attendant; grey-tunic cleaner with trolley; doorman",
         emblem=("An original club mark: a closed door with a keyhole shaped like a peninsula. Around it: (1) a brass "
                 "key fob; (2) a wax-sealed invitation; (3) the mark embroidered on a robe; (4) the hand sign, one finger "
                 "laid to the lips; (5) the mark on a lift button."),
         colours="black, silk ivory, deep bottle green",
         short_emblem="closed door with a peninsula-shaped keyhole; brass key fob; wax seal; robe embroidery; finger to lips",
         leader=dict(name="Cyril Marchbank", body="concierge of the Peninsula Club, sixties, immaculate, a face that remembers everything and says nothing",
                     wear="a black tailcoat, white gloves, a leather book of names",
                     short="immaculate sixties concierge in black tailcoat and white gloves with a book of names",
                     setting="the tower's hushed lobby, bottle-green marble, a single lift.",
                     sshort="hushed bottle-green lobby"),
         scenes=[dict(sheet="Location key art", lead="Environment concept art for",
                      scene=("A corridor in the Peninsula Club's tower: thick carpet, closed doors, a member in a silk "
                             "robe disappearing round a corner, a cleaner waiting with eyes down beside a trolley."),
                      short="tower corridor: thick carpet, closed doors, robed member turning a corner, cleaner waiting eyes down")],
         flags="naming: Cornerstone Club proposal not used here (canon name kept)",
         register=STRAIGHT),
    dict(name="2 Fast 2 Familia", dos="DOS-74",
         what="a street-racing crew that calls itself family at every turn, led by an uncle with a calculator",
         ranks=["Uncle Rafe Vantreese: bald, white tank top, gold chain, a pocket calculator, a glass in hand",
                "Ansel, the wheelman: shaved head, tank top, gold chain, sunglasses at night",
                "a crew driver: tank top, gold chain, sunglasses, driving gloves",
                "a mechanic: overalls rolled at the waist, a torque wrench",
                "the civilian face, a cousin running the family cookout grill"],
         short_ranks="bald Uncle Rafe in white tank top, gold chain, calculator, glass; shaved-head wheelman in sunglasses at night; crew driver; mechanic; cousin at the grill",
         emblem=("An original mark: a steering wheel with a heart for a hub. Around it: (1) a tattoo on the forearm; "
                 "(2) a chain pendant; (3) the hand sign, a fist bumped twice to the chest then pointed; (4) a window "
                 "decal; (5) the mark on a barbecue apron."),
         colours="black, gold, under-glow green",
         short_emblem="steering wheel with a heart hub; forearm tattoo; chain pendant; chest-bump sign; window decal",
         leader=dict(name="Uncle Rafe Vantreese", body="head of 2 Fast 2 Familia, fifties, bald, thick-set, sentimental eyes",
                     wear="a white tank top, gold chain, a pocket calculator, a glass in hand",
                     short="bald thick-set fifties man in white tank top and gold chain with calculator and glass",
                     setting="a backyard cookout at night, cars with green under-glow beyond the fence.",
                     sshort="night backyard cookout, green under-glow beyond"),
         scenes=[dict(sheet="Scene key art", style="keyart", lead="Key art for",
                      scene=("A midnight family cookout in a garage forecourt: shaved heads, tank tops and gold chains "
                             "round a long table, black cars with green under-glow lined up, everybody raising a glass."),
                      short="midnight forecourt cookout: tank tops, gold chains, long table, black cars with green under-glow, glasses raised")],
         vehicles=[dict(id="DOM-01", name="Executioner R/T '70", kind="1970 muscle coupe with a blown V8",
                        body="long hood, supercharger poking through, hidden headlights",
                        livery="gloss black with a satin black hood and green under-glow; drawn by ID and kind because the roster name carries a real trim word.",
                        short="gloss black, satin hood, supercharger, green under-glow", flags="roster-name-real-word: named by ID and kind"),
                   dict(id="JDM-23", name="Sovereign Mk4 Turbo", kind="1990s twin-turbo Japanese sports coupe",
                        body="rounded long body, big rear wing",
                        livery="black with gold wheels and green under-glow; drawn by ID and kind because the roster name echoes a real model.",
                        short="black, gold wheels, big wing, green under-glow", flags="roster-name-real-word: named by ID and kind"),
                   dict(id="JDM-04", name="Metro Hatch VX", kind="1990s small front-drive tuner hatchback",
                        body="short hatch, low stance, wide exhaust",
                        livery="black with a gold stripe and green under-glow; drawn by ID and kind because the roster name carries a real chassis code.",
                        short="black, gold stripe, green under-glow", flags="roster-name-real-word: named by ID and kind")],
         flags="likeness-fail: XO-17 fails A5; see the Familia Floor It proposal"),
    dict(name="Familia Floor It (proposal for 2 Fast 2 Familia)", dos="DOS-74", status="[PROPOSAL]",
         src="XO-17 proposal (originality bible); DOS-74 draft (Gate 10, unpublished)",
         what="the XO-17 rebuild: a never-ending family wedding that robs trucks, boxing them in with a slow, honking procession and unloading the cargo at a staged roadside reception as wedding gifts",
         ranks=["the father of the bride, sixties, a tuxedo with a corsage, a cash box for the seat fees",
                "the bride, thirties, a wedding dress and veil, flagging down a truck with one raised arm",
                "the groom, thirties, a tuxedo, a never-ending toast held in one hand",
                "a bridesmaid, an adult, in a satin bridesmaid dress with a walkie-talkie",
                "a cousin in a rented tuxedo holding out a receipt book"],
         short_ranks="father of the bride in tuxedo with seat-fee cash box; bride in dress and veil flagging a truck; groom mid-toast; adult bridesmaid with walkie-talkie; cousin with receipt book",
         lineup_note="All adults: no flower girls and no ring bearers.",
         emblem=("An original mark: two interlinked wedding rings drawn as tyre treads. Around it: (1) a ribbon on a "
                 "car aerial; (2) a cake topper of two figures in a tiny stretch limo; (3) the hand sign, a raised "
                 "champagne glass held still; (4) tin cans on a string; (5) a corsage pinned to a lapel."),
         colours="ivory, champagne gold, sage green",
         short_emblem="two wedding rings drawn as tyre treads; aerial ribbon; limo cake topper; tin cans; corsage",
         scenes=[dict(sheet="Scene key art", style="keyart", lead="Key art for",
                      scene=("A slow, honking wedding procession on a highway at golden hour: station wagons, an uncle's "
                             "pickup and a white stretch limo tied with ribbons and trailing tin cans box in a moving "
                             "truck, the bride in her veil leaning from the limo to flag the driver down. All adults."),
                      short="slow honking wedding procession: wagons, pickup and white stretch limo with ribbons and tin cans box in a truck, bride flags it down"),
                 dict(sheet="Scene key art", style="keyart", lead="Key art for",
                      scene=("A staged roadside reception in a lay-by: folding tables, a tiered cake, fairy lights strung "
                             "from the truck's mirrors, guests in tuxedos and bridesmaid dresses unloading the truck's "
                             "crates onto a gift table as wedding presents. All adults."),
                      short="roadside reception in a lay-by: cake, fairy lights on the truck, guests unload crates onto the gift table")],
         flags="proposal: XO-17 likeness rebuild; adults only"),
    dict(name="The Iron Hogs MC", dos="DOS-75",
         what="a motorcycle club of twenty-six men in their sixties and seventies, cuts over golf shirts, on choppers and baggers",
         ranks=["the president, Dwight Boyce, 'Robert', 71: 6'3\", white square beard, flannel buttoned under his cut, a book in a freezer bag",
                "the road captain: a leather cut over a golf shirt, a bandana, reading glasses on a cord",
                "a member: denim cut over a polo, knee braces, a cooler",
                "a prospect, a mere fifty-eight, carrying everyone's coffee",
                "the civilian face, a retired dentist on a bagger"],
         short_ranks="6'3\" president with white square beard, flannel under cut, book in a freezer bag; road captain in cut over golf shirt; member in knee braces; 58-year-old prospect with coffees; retired dentist",
         emblem=("An original back patch: a hog's head in an iron helmet with wings made of spanners. Around it: (1) the "
                 "patch on a leather cut; (2) a chest rocker shown as abstract bars; (3) a pin; (4) the hand sign, a "
                 "low wave from the handlebar; (5) the mark on a tank."),
         colours="black leather, rust orange, chrome",
         short_emblem="hog's head in an iron helmet with spanner wings; back patch; rocker; low handlebar wave",
         leader=dict(name="Dwight Boyce, 'Robert'", body="president of the Iron Hogs, 71, 6'3\", white square beard, slow and kind",
                     wear="a flannel shirt buttoned under a leather cut, a book in a freezer bag under his arm",
                     short="6'3\" 71-year-old, white square beard, flannel under leather cut, book in freezer bag",
                     setting="a diner car park at noon, choppers in a row.",
                     sshort="diner car park, choppers in a row"),
         scenes=[dict(sheet="Scene key art", style="keyart", lead="Key art for",
                      scene=("Twenty-six old bikers ride two by two along the coast road at golden hour, choppers and "
                             "baggers, cuts over golf shirts, one stopping to help an old lady across."),
                      short="old bikers riding two by two on the coast road at golden hour, cuts over golf shirts")],
         vehicles=[dict(id="MOT-17", name="Widow-Rake Hardtail", kind="1970s long-fork outlaw chopper",
                        body="raked front fork, ape-hanger bars, hardtail frame, peanut tank",
                        livery="black with rust-orange flames kept faded, chrome, the hog patch small on the tank.",
                        short="black, faded rust-orange flames, chrome, hog mark on tank"),
                   dict(id="MOT-15", name="Road-Hog Bagger 117", kind="modern touring bagger motorcycle",
                        body="batwing fairing, hard saddlebags, big windscreen",
                        livery="black with a rust-orange stripe, a cup holder and a cooler strapped to the luggage rack.",
                        short="black, rust-orange stripe, cooler on the rack")]),
    dict(name="The Trailer Park", dos="DOS-76",
         what="a trailer park that governs itself by binder, bullhorn and lawn chair on the lot line",
         ranks=["the manager, Opal Tenney, 73: a quilted housecoat, rubber boots, a bullhorn, a binder with coloured tabs",
                "a lot captain: a mesh cap, a vest, a citronella candle",
                "a member: a sleeveless shirt, a garden hose, a folding chair",
                "a handyman: a tool belt, a blue tarp folded on his shoulder",
                "the civilian face, the ice-cream truck driver who parks by the gate"],
         short_ranks="Opal, 73, quilted housecoat, rubber boots, bullhorn, tabbed binder; lot captain with citronella; member with hose and chair; handyman with blue tarp; ice-cream driver",
         emblem=("An original mark: a lawn chair under a crescent moon. Around it: (1) a tin sign on a fence; (2) a "
                 "blue tarp with the mark painted on; (3) a bumper sticker; (4) the hand sign, a raised bullhorn; (5) a "
                 "tabbed binder cover."),
         colours="tarp blue, faded flamingo pink, rust",
         short_emblem="lawn chair under a crescent moon; tin fence sign; painted tarp; raised bullhorn",
         leader=dict(name="Opal Tenney", body="manager of the Trailer Park, 73, sturdy, sun-weathered, the voice of a bullhorn without one",
                     wear="a quilted housecoat, rubber boots, a bullhorn, a binder with coloured tabs",
                     short="sturdy 73-year-old in quilted housecoat and rubber boots with bullhorn and tabbed binder",
                     setting="her lawn chair on the lot line, blue tarps and pink flamingos behind.",
                     sshort="lawn chair on the lot line, tarps and flamingos"),
         scenes=[dict(sheet="Location key art", lead="Environment concept art for",
                      scene=("The trailer park at sunset: rows of trailers under blue tarps, lawn chairs in a line along "
                             "the lot boundary, a homebuilt pontoon houseboat on the creek behind, citronella smoke."),
                      short="sunset trailer park: blue tarps, lawn chairs on the lot line, homebuilt pontoon on the creek")],
         vehicles=[dict(id="SEA-38", name="Sea-Wide Pontoon 'Double-Wide'", kind="homebuilt pontoon houseboat",
                        body="a trailer home welded onto pontoon floats, truck engines on outboard legs",
                        livery="faded flamingo-pink trailer siding, blue tarp roof, rust streaks, a lawn chair on the front deck.",
                        short="flamingo-pink siding, blue tarp roof, rust, lawn chair on deck")]),
    dict(name="The Billionaire Apex Club", dos="DOS-79",
         what="the very richest men's club of hunters and yachtsmen, represented by a lawyer who signs for them",
         ranks=["the counsel, Honora Seddon, 58: a navy suit, flat shoes, a signature card",
                "a member: cashmere quarter-zip, a fleece vest, a hunting rifle in a soft case",
                "a member: a linen shirt, deck shoes, a phone held to the ear",
                "a guide: khaki, a radio, a rifle on a sling",
                "the civilian face, the yacht-club bartender"],
         short_ranks="counsel in navy suit and flat shoes with signature card; cashmere member with cased rifle; linen yachtsman on phone; khaki guide; bartender",
         emblem=("An original mark: a mountain peak with a crown of three points on top. Around it: (1) a cufflink; (2) "
                 "a burgee flown on a yacht; (3) the mark embroidered on a fleece vest; (4) the hand sign, a finger "
                 "raised to the sky; (5) a signature card with the mark."),
         colours="navy, cashmere grey, gold",
         short_emblem="mountain peak crowned with three points; cufflink; burgee; fleece embroidery",
         leader=dict(name="Honora Seddon", body="counsel to the Billionaire Apex Club, 58, composed, neat silver bob",
                     wear="a navy suit, flat shoes, a signature card in her hand",
                     short="composed 58-year-old counsel in navy suit with signature card",
                     setting="a private jet's open door on the tarmac.",
                     sshort="private jet door on the tarmac"),
         scenes=[dict(sheet="Scene key art", style="keyart", lead="Key art for",
                      scene=("A private airfield at golden hour: a long-range business jet, men in cashmere unloading "
                             "rifle cases and coolers, a turbine catamaran visible at the marina beyond."),
                      short="private airfield at golden hour: business jet, men in cashmere unloading rifle cases, turbine cat beyond")],
         vehicles=[dict(id="SEA-03", name="Turbine Cat C-5000", kind="turbine-powered offshore racing catamaran",
                        body="long twin hulls, enclosed cockpit, turbine intakes",
                        livery="gloss navy with a gold pinstripe and the crowned-peak mark on the intake; drawn by ID and kind because the roster name echoes a real model code.",
                        short="gloss navy, gold pinstripe, crowned peak on intake", flags="roster-name-real-word: named by ID and kind"),
                   dict(id="AIR-07", name="Longhaul 'Non-Extradition'", kind="long-range business jet",
                        body="long slim fuselage, rear engines, winglets",
                        livery="white with a navy belly and a gold cheat line, the crowned peak on the tail.",
                        short="white, navy belly, gold cheat line, crowned peak on tail")]),
]

STREET = [
    dict(name="The Copper Tweakers", dos="DOS-80",
         what="wiry wire thieves who strip the city's power lines for copper",
         ranks=["the boss, Delbert 'Fuse' Mayhew: small and wiry, grey-skinned, scarred palms, a stiff little finger, a lineman's belt with insulated cutters",
                "a climber: a hi-vis vest stolen from a crew, climbing spikes",
                "a stripper: sitting on a spool, a box cutter, a pile of copper",
                "a driver: a cap, a cigarette, a kei truck's keys",
                "the civilian face, the scrap-yard weigh clerk"],
         short_ranks="small wiry Fuse with scarred palms and lineman's belt; climber in stolen hi-vis; stripper on a spool; driver; scrap clerk",
         emblem=("An original mark: a lightning bolt bent into a copper coil. Around it: (1) a tattoo on a scarred palm; "
                 "(2) a spray mark on a utility pole; (3) a hand sign, a pinch of two fingers, cutting; (4) the mark on "
                 "a cable spool; (5) a sticker on a bucket truck."),
         colours="copper, hazard yellow, grime grey",
         short_emblem="lightning bolt bent into a copper coil; pole spray mark; cutting pinch sign",
         leader=dict(name="Delbert 'Fuse' Mayhew", body="boss of the Copper Tweakers, small, wiry, grey-skinned, burn-scarred palms, a stiff little finger",
                     wear="a lineman's belt with insulated cutters, a torn hi-vis vest",
                     short="small wiry grey-skinned man with scarred palms and lineman's belt",
                     setting="up a utility pole at night, sparks below.",
                     sshort="up a pole at night"),
         scenes=[dict(sheet="Scene key art", style="keyart", lead="Key art for",
                      scene=("Night on an industrial road: a stolen bucket truck raised to the lines, thieves cutting "
                             "cable while a kei truck waits loaded with copper, street lights flickering out one by one."),
                      short="night industrial road: stolen bucket truck at the lines, kei truck loaded with copper, lights going out")],
         vehicles=[dict(id="JDM-12", name="Kei-Mite Hauler", kind="tiny Japanese kei pickup truck",
                        body="cab-forward micro truck, flat bed with drop sides",
                        livery="primer grey, copper coils piled in the bed, a hazard-yellow stripe hand-painted.",
                        short="primer grey, copper coils in the bed, hand-painted yellow stripe"),
                   dict(id="IND-16", name="Line-Hog Bucket Truck", kind="utility aerial bucket truck",
                        body="heavy pickup chassis with an articulated boom and bucket",
                        livery="utility white with the original crew marks scraped off, the copper-coil mark sprayed on the boom.",
                        short="utility white, marks scraped off, copper-coil mark sprayed on boom")]),
    dict(name="The LARPers", dos="DOS-81",
         what="a live-action role-play kingdom in the nature reserve, in a castle of sheet metal, who are better at it than they should be",
         ranks=["the Seneschal, Norman Kettleby: grey square beard, a gambeson over a security-guard shirt, a leaf-spring sword, a brass horn",
                "a knight: plate made from car bonnets, a foam-padded shield",
                "an archer: a hooded cloak, a compound bow",
                "a cook: an apron over a tunic, a ladle",
                "the civilian face, the reserve ranger who pretends not to see"],
         short_ranks="Seneschal with grey square beard, gambeson over security shirt, leaf-spring sword, brass horn; bonnet-plated knight; hooded archer; cook; ranger",
         emblem=("An original heraldic mark: a sheet-metal tower on a green field with a horn above. Around it: (1) a "
                 "painted shield; (2) a banner; (3) a tabard; (4) the hand sign, a fist raised with the horn; (5) a wax "
                 "seal on a scroll with no readable script."),
         colours="forest green, tin silver, mustard",
         short_emblem="sheet-metal tower on green with a horn above; painted shield; banner; tabard",
         leader=dict(name="Norman Kettleby, the Seneschal", body="the Seneschal of the LARPers, fifties, broad, grey square beard, stern and happy",
                     wear="a gambeson over a security-guard shirt, a sword forged from a leaf spring, a brass horn",
                     short="broad fifties Seneschal, grey square beard, gambeson over security shirt, leaf-spring sword",
                     setting="the sheet-metal castle gate in the reserve, banners above.",
                     sshort="sheet-metal castle gate in the woods"),
         scenes=[dict(sheet="Location key art", lead="Environment concept art for",
                      scene=("A castle of corrugated sheet metal and car bonnets in a forest clearing, banners, a "
                             "drawbridge of pallets, cooking smoke, knights training with real steel."),
                      short="sheet-metal castle in a forest clearing, banners, pallet drawbridge, knights training")]),
    dict(name="The Rugpull Boyz", dos="DOS-82",
         what="young crypto promoters who are now broke and armed, driving a leased SUV they no longer pay for",
         ranks=["the founder, Kyler Dunmore: thin, sunburnt, a hoodie from a bankrupt conference, an empty hardware wallet on a lanyard",
                "the hype man: sunglasses on the head, a podcast microphone",
                "a 'community manager': a gaming chair carried like a shield",
                "a muscle: a gilet over a bare chest, a pistol in the waistband",
                "the civilian face, a landlord holding an eviction notice with no readable text"],
         short_ranks="thin sunburnt founder in bankrupt conference hoodie with empty hardware wallet; hype man with podcast mic; community manager with gaming chair; gilet muscle; landlord",
         emblem=("An original mark: a gold doubloon coin with a rocket on it, cracked in half. Around it: (1) a hoodie "
                 "print; (2) a laptop sticker; (3) a gold chain pendant; (4) the hand sign, both hands miming a rocket "
                 "launch; (5) a sticker on a SUV."),
         colours="gold, neon violet, black",
         short_emblem="cracked gold doubloon with a rocket; hoodie print; laptop sticker; rocket hand sign",
         leader=dict(name="Kyler Dunmore", body="founder of the Rugpull Boyz, late twenties, thin, sunburnt, desperate grin",
                     wear="a hoodie from a bankrupt conference, an empty hardware wallet on a lanyard",
                     short="thin sunburnt late-twenties man in bankrupt conference hoodie with hardware wallet",
                     setting="an emptied penthouse with only a ring light left.",
                     sshort="emptied penthouse, ring light"),
         scenes=[dict(sheet="Scene key art", style="keyart", lead="Key art for",
                      scene=("An emptied penthouse at night: the furniture gone, a ring light and a gaming chair, young men "
                             "filming a livestream with pistols on the floor beside the laptop."),
                      short="emptied penthouse: ring light, gaming chair, young men livestreaming, pistols beside the laptop")],
         vehicles=[dict(id="EUR-08", name="Toro-X Crypto SUV", kind="angular super-SUV",
                        body="aggressive wedge nose, huge wheels, hexagonal vents",
                        livery="matte neon violet with gold wheels and the cracked doubloon on the bonnet, a repossession boot on the front wheel.",
                        short="matte violet, gold wheels, cracked doubloon on bonnet, wheel clamp")]),
    dict(name="Alpha Swole", dos="DOS-83",
         what="a gym crew of livestreaming lifters who settle disputes with dumbbells and content",
         ranks=["the leader, Jarrod Bixler: huge, orange-tanned, shaved head, a lifting belt, a phone on a gimbal",
                "a spotter: a tank top, chalk on his hands",
                "a cameraman: a smaller man with a gimbal and a ring light",
                "a member: a stringer vest, a shaker bottle, a dumbbell",
                "the civilian face, the supplement shop clerk"],
         short_ranks="huge orange-tanned leader with lifting belt and gimbal phone; chalked spotter; cameraman; member with shaker and dumbbell; supplement clerk",
         emblem=("An original mark: a dumbbell drawn as a crown. Around it: (1) a stringer-vest print; (2) a shaker-bottle "
                 "sticker; (3) the hand sign, a double bicep flex; (4) a tattoo on a calf; (5) the mark on a gym door."),
         colours="orange tan, black, chrome",
         short_emblem="dumbbell drawn as a crown; stringer-vest print; double-bicep sign",
         leader=dict(name="Jarrod Bixler", body="leader of Alpha Swole, thirties, enormous, orange spray-tan, shaved head",
                     wear="a lifting belt over a stringer vest, a phone on a gimbal",
                     short="enormous orange-tanned shaved-head leader with lifting belt and gimbal",
                     setting="a mirrored gym at night.", sshort="mirrored gym at night"),
         scenes=[dict(sheet="Scene key art", style="keyart", lead="Key art for",
                      scene=("A car park fight under sodium light: huge tanned men swinging dumbbells while one films on a "
                             "gimbal and another holds the ring light steady."),
                      short="car park fight under sodium light: tanned lifters swing dumbbells while one films")]),
    dict(name="The Iron Cradle Scrappers", dos="DOS-84",
         what="the scrapyard family under the freeway who weigh everything twice and crush the rest",
         ranks=["the boss, Eamon Grogan: big, red-faced, white stubble, a scale tape, the scale-house key on a chain",
                "a crane operator: ear defenders, overalls",
                "a cutter: a welding mask flipped up, a torch",
                "a yard dog handler: a heavy jacket, a leashed mastiff",
                "the civilian face, a man selling his grandmother's car for scrap"],
         short_ranks="big red-faced Eamon with white stubble, scale tape and scale-house key; crane operator; cutter with torch; dog handler with mastiff; seller",
         emblem=("An original mark: a horseshoe magnet holding a cradle. Around it: (1) a painted mark on the scale-house "
                 "door; (2) a jacket patch; (3) the hand sign, a fist dropping open, 'let go'; (4) a brass scale weight; "
                 "(5) the mark on a crane cab."),
         colours="rust, yellow, oily black",
         short_emblem="horseshoe magnet holding a cradle; scale-house door; jacket patch; 'let go' fist sign",
         leader=dict(name="Eamon Grogan", body="boss of the Iron Cradle Scrappers, sixties, big, red-faced, white stubble",
                     wear="a heavy canvas coat, a scale tape, the scale-house key on a chain",
                     short="big red-faced sixties man with white stubble, scale tape and key",
                     setting="the scale house window, the yard behind.", sshort="scale house window"),
         scenes=[dict(sheet="Location key art", lead="Environment concept art for",
                      scene=("A scrapyard under a freeway: towers of crushed cars, a giant electromagnet crane lifting a "
                             "sedan, sparks from cutting torches, the scale house lit at the gate."),
                      short="scrapyard under a freeway: crushed-car towers, giant magnet crane lifting a sedan, torches sparking")],
         vehicles=[dict(id="IND-20", name="100-Ft Electromagnet Freeway Crane", kind="1950s scrapyard gantry electromagnet crane",
                        body="steel gantry legs, a cab high up, a huge round magnet on cables",
                        livery="faded yellow with rust, the magnet mark painted on the cab.",
                        short="faded yellow, rust, magnet mark on the cab")],
         register=STRAIGHT),
    dict(name="The racing crews", dos="DOS-85",
         what="the city's five racing crews: Blown-V8 Wreckers, the Touge Drift Kings, the Manbun E-Bike Gang, the Redline crotch-rocket riders and the Baja Trophy Raiders",
         ranks=["Hazel 'Plow' Gentry of the Blown-V8 Wreckers: broad, a grey braid, welding burns on her forearms, a feud book bound with an inner-tube strap",
                "Masaru Kanzaki of the Touge Drift Kings: about forty, long black hair tied back, a trimmed beard, tinted glasses, a white leather racing jacket with a gold phoenix on the back",
                "Soren Quist of the Manbun E-Bike Gang: a man bun, a linen shirt, a helmet with a plant sticker",
                "a Redline rider: a full leather suit and an unmarked helmet",
                "a Baja Trophy Raider: dusty desert gear, goggles and a bandana"],
         short_ranks="broad grey-braided Plow with welding burns and feud book; long-haired Kanzaki in white phoenix jacket; man-bun e-biker in linen; leather-suited superbike rider; dusty Baja raider",
         emblem=("Five original crew marks on one sheet: (1) Wreckers, a plough blade over a blower; (2) Drift Kings, a "
                 "hairpin curve drawn as a crown; (3) E-Bike Gang, a leaf with a lightning bolt; (4) Redline, a rev "
                 "needle at the red; (5) Baja Raiders, a dust plume over a cactus."),
         colours="each crew its own: Wreckers red and grey; Drift Kings white and indigo; E-Bike matcha green; Redline black and red; Baja sand and orange",
         short_emblem="five crew marks: plough over blower; hairpin crown; leaf with bolt; rev needle at red; dust plume over cactus",
         leader=dict(name="Hazel 'Plow' Gentry", body="leader of the Blown-V8 Wreckers, fifties, broad, a long grey braid, welding burns on her forearms",
                     wear="a work shirt with the sleeves rolled, the feud book under an inner-tube strap",
                     short="broad fifties woman, long grey braid, welding burns, feud book",
                     setting="her garage, a muscle car with a welded plough on the front.",
                     sshort="garage, muscle car with welded plough"),
         scenes=[dict(sheet="Scene key art", style="keyart", lead="Key art for",
                      scene=("The five crews at a desert-edge meet at dusk: a plough-fronted muscle car, drifting coupes, "
                             "e-bikes, superbikes and desert trucks, each crew grouped by its colours."),
                      short="desert-edge meet at dusk: plough muscle car, drift coupes, e-bikes, superbikes, desert trucks")],
         vehicles=[dict(id="MOT-19", name="Soy-Volt Matcha-Surge 72V", kind="over-volted electric dirt bike",
                        body="slim frame, battery box, knobbly tyres",
                        livery="matcha green with a cream seat and the leaf-and-bolt mark on the battery box.",
                        short="matcha green, cream seat, leaf-and-bolt mark"),
                   dict(id="MOT-01", name="Peregrine 1340", kind="2000s hyperbike sport motorcycle",
                        body="long aerodynamic fairing, tucked tail",
                        livery="black with a red rev-needle graphic; drawn by ID and kind because the roster name carries a real nickname.",
                        short="black, red rev-needle graphic", flags="roster-name-real-word: named by ID and kind")]),
    dict(name="The Manbun E-Bike Gang", dos="DOS-85",
         what="eco-smug commuters on over-volted e-bikes who run red lights in formation and lecture drivers at the next one",
         ranks=["the leader, Soren Quist: thirties, a man bun, a linen shirt, a helmet with a plant sticker",
                "a rider: a merino hoodie, a reusable cup in a bar mount",
                "a rider: cycling sandals, a fanny pack, a phone recording drivers",
                "a mechanic: an apron, a battery charger",
                "the civilian face, a café owner handing out oat lattes"],
         short_ranks="man-bun Soren in linen with plant-sticker helmet; merino rider with cup mount; sandal rider filming drivers; mechanic; café owner",
         emblem=("An original mark: a leaf with a lightning bolt as its vein. Around it: (1) a helmet sticker; (2) a "
                 "tote print; (3) the hand sign, two fingers to the eyes then at a car; (4) a frame decal; (5) a "
                 "battery-box stencil."),
         colours="matcha green, cream, linen",
         short_emblem="leaf with a lightning-bolt vein; helmet sticker; tote; eyes-on-you sign at a car"),
    dict(name="Redline", dos="DOS-85",
         what="the crotch-rocket crew who run 200 mph on the freeway at night, all leathers and no faces",
         ranks=["the lead rider: a full black leather suit with red panels, an unmarked smoked-visor helmet",
                "a rider: leathers, knee sliders scuffed to the plastic",
                "a rider: a backpack, a helmet camera",
                "a tuner: a work shirt, a laptop on a fuel tank",
                "the civilian face, a toll-booth attendant who has seen them all"],
         short_ranks="lead rider in black-and-red leathers and smoked visor; scuffed knee-slider rider; helmet-cam rider; tuner with laptop; toll attendant",
         emblem=("An original mark: a rev needle pinned at the red line. Around it: (1) a leather shoulder patch; (2) a "
                 "visor sticker; (3) the hand sign, a wrist twisted as if opening a throttle; (4) a tank decal; (5) a "
                 "knee-slider stencil."),
         colours="black, signal red, smoked chrome",
         short_emblem="rev needle at the red line; shoulder patch; visor sticker; throttle-twist sign"),
    dict(name="The Purse-Head Moms", dos="DOS-77",
         what="a school-gate committee who rob with designer bags over their heads, compact pistols drawn from minivan sliding doors",
         ranks=["the Chair, Sloane Ridgeway: a perfect blowout, a cream quilted vest, white trainers, a cream bag over her head with eye holes, a whistle",
                "the treasurer, Kirsten Halvorsen: a puffer jacket, a laptop bag, a calculator",
                "a robber: activewear, a quilted bag over the head, a compact handgun",
                "a getaway driver at a minivan's sliding door, sunglasses",
                "the civilian face, a café owner holding a tray of lattes"],
         short_ranks="Chair with blowout, cream quilted vest, white trainers, cream bag over head with eye holes, whistle; treasurer; activewear robber; minivan driver; café owner",
         emblem=("An original mark: a handbag with two eye holes cut in it. Around it: (1) a car sticker; (2) a "
                 "keyring; (3) the hand sign, a whistle raised; (4) a committee badge; (5) a monogram-like abstract pattern "
                 "on a bag, no real maker's mark."),
         colours="cream, blush, gold hardware",
         short_emblem="handbag with two eye holes; car sticker; keyring; whistle; abstract monogram pattern",
         leader=dict(name="Sloane Ridgeway, the Chair", body="chair of the Purse-Head Moms, forties, toned, with a perfect blowout",
                     wear="a cream quilted vest, white trainers, a whistle, a cream designer-style bag with eye holes held ready",
                     short="toned forties Chair with blowout, cream quilted vest, white trainers, eye-hole bag ready",
                     setting="her kitchen island at dawn, a committee binder open, a whistle on the marble.",
                     sshort="kitchen island at dawn, committee binder"),
         scenes=[dict(sheet="Scene key art", style="keyart", lead="Key art for",
                      scene=("A bank robbery at mid-morning: women in activewear with bags over their heads pouring from "
                             "a minivan's sliding door, the Chair blowing her whistle, startled tellers. Adults only."),
                      short="mid-morning robbery: bag-headed women in activewear pour from a minivan, Chair blows whistle")],
         vehicles=[dict(id="DOM-06", name="Carpool-XL Sliding Van", kind="late-2010s family minivan",
                        body="tall boxy body, sliding side doors, roof rails",
                        livery="pearl cream with a family of stick-figure decals in the rear window, all drawn as plain figures, one with an eye-hole bag head.",
                        short="pearl cream, stick-figure family decals, one with a bag head")],
         flags="hard-limit: adults only in every image; no children near the guns"),
    dict(name="Las Tóxicas", dos="DOS-78",
         what="a lash-studio crew of Paradise Strip who run the strip's gossip and its guns with the same manicure",
         ranks=["the boss, Noelle 'Mink' Thibodeaux: mink lashes, almond nails, a gold chain with a lash-tweezer pendant, a black smock, a cropped jacket over two gold-plated micro machine pistols",
                "Octavia 'Tay Reads' Brumfield: big glasses, a ring light behind her, a phone",
                "a technician: a smock, a magnifying lamp",
                "a driver: a satin jacket, jet-ski keys",
                "the civilian face, a customer with one eye done"],
         short_ranks="Mink with mink lashes, almond nails, tweezer pendant, black smock, cropped jacket over gold micro pistols; Tay with glasses and phone; technician; driver; customer",
         emblem=("An original mark: a single curled eyelash drawn as a scythe. Around it: (1) a nail art design; (2) a "
                 "gold pendant; (3) the hand sign, a flick of the nails; (4) a studio door decal; (5) the mark on a jet ski."),
         colours="black, gold, hot rose",
         short_emblem="curled eyelash drawn as a scythe; nail art; gold pendant; nail flick",
         leader=dict(name="Noelle 'Mink' Thibodeaux", body="boss of Las Tóxicas, thirties, sharp, flawless lashes, a calm and dangerous smile",
                     wear="a black smock, a cropped jacket over two gold-plated micro machine pistols, a gold chain with a lash-tweezer pendant",
                     short="thirties boss with mink lashes, almond nails, black smock, gold tweezer pendant",
                     setting="her lash studio with a ring light behind.", sshort="lash studio, ring light"),
         scenes=[dict(sheet="Location key art", lead="Environment concept art for",
                      scene=("A lash studio on Paradise Strip at night: rose neon, a row of reclining chairs, technicians "
                             "at magnifying lamps, a jet ski on a trailer outside."),
                      short="Paradise Strip lash studio at night: rose neon, reclining chairs, magnifying lamps, jet ski outside")],
         vehicles=[dict(id="JDM-07", name="Solis Targa V-Cam", kind="1990s small targa-top coupe",
                        body="removable roof, short rear deck",
                        livery="hot rose with gold wheels and the eyelash mark on the doors.",
                        short="hot rose, gold wheels, eyelash mark"),
                   dict(id="SEA-08", name="Otani Wave-Raider 1800", kind="supercharged personal watercraft",
                        body="sleek hull, high seat",
                        livery="black with gold and rose swirls.",
                        short="black with gold and rose swirls")]),
]

TROOP = dict(name="Troop 66", dos="DOS-86",
             what="a cookie troop whose sales operation the adults of the city are afraid of; the menace is in staging, never in what the children hold",
             ranks=["Ada Kimbrough, 'Top Seller', 12: small for her age, two braids under a green hat, a sash hanging to her knee with original badges, a clipboard",
                    "the adult leader, Lynette Tuttle: forties, a green polo and lanyard, a cash box",
                    "Philippa 'Full Sash' Pask, 11: a green sash full of badges, a pencil behind her ear",
                    "a scout pulling a red wagon stacked with cookie boxes in plain pastel colours",
                    "the civilian face, an adult neighbour holding three boxes, looking nervous"],
             short_ranks="Ada, 12, braids under green hat, knee-long badge sash, clipboard; adult leader with cash box; Philippa, 11, full sash; scout with red wagon of pastel boxes; nervous neighbour",
             lineup_note=("The children are drawn with realistic, age-appropriate child proportions, in age-appropriate "
                          "clothes, standing neutrally and confidently; no weapons anywhere; nothing suggestive; no "
                          "injury. Every uniform, badge and box is an original design that resembles no real scouting "
                          "organisation."),
             emblem=("An original troop mark: a cookie with a bite out of it shaped like the number six, drawn as an "
                     "abstract curve, inside a plain green round badge. Around it: (1) an original sew-on badge; "
                     "(2) a pastel cookie box, Mint Medallions in mint green and Coconut Canoes in sand, with no lettering; "
                     "(3) a green hat badge; (4) the hand sign, a clipboard tapped twice; (5) a red wagon flag."),
             colours="forest green, mint, sand, wagon red",
             short_emblem="bitten cookie in a round green badge; original sew-on badge; pastel boxes; clipboard tap",
             leader=dict(name="Ada Kimbrough, 'Top Seller'", body="Troop 66's top seller, 12, small for her age, a serious, confident girl, a minor drawn with care",
                         wear="two braids pinned under a green hat, a green sash full of original badges hanging to her knee, a clipboard on her arm",
                         short="12-year-old girl, braids under green hat, knee-long badge sash, clipboard",
                         setting="a folding table of pastel cookie boxes outside a supermarket in afternoon light; she stands calmly with her clipboard.",
                         sshort="cookie table outside a supermarket", flags="minor: age-appropriate, no weapons, neutral pose"),
             scenes=[dict(sheet="Scene key art", style="keyart", lead="Key art for",
                          scene=("Late afternoon outside a supermarket: a folding table of pastel cookie boxes, small "
                                 "girls in green hats and sashes standing calmly behind it with clipboards, while adults "
                                 "cross the street to avoid them, long shadows, a red wagon at the kerb. The menace is all "
                                 "staging; nothing in any child's hand but a clipboard or a box."),
                          short="supermarket cookie table: calm girls in green hats with clipboards, adults crossing the street to avoid them",
                          flags="minor: staging menace only, no weapons, no real scouting marks"),
                     dict(sheet="Location key art", lead="Environment concept art for",
                          scene=("The troop's cookie warehouse: a wall of pastel boxes stacked to the rafters, an adult "
                                 "player figure seen from behind looking up at it, forklift pallets, a single wagon. No "
                                 "children in this image."),
                          short="cookie warehouse: pastel box wall to the rafters, adult figure seen from behind, pallets")],
             vehicles=[dict(id="MOT-20", name="Amalfi Espresso 150", kind="classic 1970s step-through scooter",
                            body="rounded side panels, front leg shield, a front basket",
                            livery="mint green with a sand seat, the bitten-cookie mark on the leg shield, cookie boxes in the basket; parked, no rider.",
                            short="mint green, sand seat, cookie mark, boxes in basket, parked")],
             flags="minor: Troop 66 hard limits",
             short_guard="Original uniform, no real scouting marks, no weapons.",
             register=("No weapon in any child's hand, ever; no real scouting organisation's uniform, badge or "
                       "product. Menace is staging only."))

LABEL = [
    dict(name="Bates Corporate Security", dos="DOS-87", techfix=True,
         what="Gill Bates's private security: a handler and her pack of ninety-six headless robot dogs with hydraulic jaws, and armed drones",
         ranks=["the Handler, Dagmar Holm: a grey fleece over a coverall, a tablet on her belt, a whistle in the chest pocket, a scar on the left forearm",
                "a security officer: a pale-grey coverall, a tablet, a plain helmet",
                "a headless quadruped robot dog: pale grey shell, hydraulic jaw at the front instead of a head",
                "a drone operator: a visor, a controller",
                "the civilian face, a lab technician in a cleanroom suit"],
         short_ranks="Handler in grey fleece over coverall with tablet and whistle; grey-coveralled officer; headless robot dog with hydraulic jaw; drone operator; cleanroom tech",
         emblem=("An original mark: a paw print made of four hexagons. Around it: (1) a shoulder patch; (2) the mark "
                 "on a robot dog's flank; (3) a drone's belly; (4) the hand sign, an open palm then a fist, 'heel'; (5) a "
                 "lanyard card."),
         colours="pale grey, white, safety green",
         short_emblem="paw print of four hexagons; shoulder patch; robot-dog flank; drone belly; 'heel' sign",
         leader=dict(name="Dagmar Holm, 'the Handler'", body="head of Bates Corporate Security, forties, Scandinavian, weathered, a former police dog handler's calm",
                     wear="a grey fleece over a coverall, her old K-9 patch sewn inside the collar, a tablet on her belt, a whistle in the chest pocket, a white scar on her left forearm",
                     short="weathered forties handler in grey fleece over coverall, tablet and whistle, scar on forearm",
                     setting="a kennel bay of charging robot dogs in rows.", sshort="kennel bay of charging robot dogs"),
         scenes=[dict(sheet="Scene key art", style="keyart", lead="Key art for",
                      scene=("A dawn perimeter at the Bates campus: a pack of headless quadruped robot dogs trotting along "
                             "a fence line, armed quadrotor drones above, the Handler following with a tablet."),
                      short="dawn perimeter: pack of headless robot dogs trotting along a fence, drones above, Handler behind")],
         vehicles=[dict(id="AIR-24", name="HK-9 Pursuit Drone", kind="armed quadrotor security drone",
                        body="four rotors, a slung gimbal, a compact gun pod",
                        livery="pale grey with safety-green rotor tips and the hexagon paw on the belly.",
                        short="pale grey, green rotor tips, hexagon paw on belly")],
         flags="era1-tech-ceiling: present-day quadruped robots and drones only", register=STRAIGHT),
    dict(name="Dre's old-label crew", dos="DOS-88",
         what="the road crew of Dre's old record label, stagehands who move anything and anyone under 'Artist Services' call sheets",
         ranks=["the crew chief: stage blacks, gloves, gaffer tape on a belt loop, a headset",
                "a rigger: a harness, a coil of rope",
                "a loader: a black hoodie, a hand truck",
                "Romeo, the driver: a car coat, a seven iron",
                "the civilian face, a venue manager with a clipboard"],
         short_ranks="crew chief in stage blacks with gaffer tape and headset; rigger; loader with hand truck; Romeo with a seven iron; venue manager",
         emblem=("An original mark: a road case corner drawn as a star. Around it: (1) a stencil on a road case; (2) a "
                 "laminated pass with no text; (3) gaffer tape torn into the mark; (4) the hand sign, two fingers "
                 "circling, 'wrap it'; (5) the old tour livery on a box truck."),
         colours="black, gaffer silver, tour gold",
         short_emblem="road-case corner drawn as a star; stencil; laminate; torn gaffer tape; 'wrap it' sign",
         scenes=[dict(sheet="Scene key art", style="keyart", lead="Key art for",
                      scene=("A loading dock at 3 am: stagehands in blacks rolling road cases into a box truck in faded "
                             "old tour livery, one case suspiciously heavy, a man with a seven iron watching the street."),
                      short="3 am loading dock: stagehands roll road cases into a faded tour truck, a man with a seven iron watches")],
         register=STRAIGHT),
    dict(name="The label", dos="DOS-89",
         what="the record label that holds C-Note's masters: Shep's company, its counsel and interns, and the memorial tour bus",
         ranks=["the label boss, Shep Lerner: mid-sixties, deep tan, slicked-back silver hair, very white veneers, a heavy gold ring, a navy blazer with one red stitch over a black silk shirt, a phone at his ear",
                "the counsel, Crispin Mulready: a pinstripe suit, a contract case",
                "an intern: a lanyard, three coffees",
                "an A&R scout: a leather jacket, earbuds",
                "the civilian face, a receptionist under gold discs with no readable text"],
         short_ranks="tanned silver-haired Shep in navy blazer on the phone; pinstriped counsel with contract case; intern with coffees; A&R scout; receptionist under gold discs",
         emblem=("An original label mark: a vinyl record with a padlock as its centre hole. Around it: (1) a gold disc "
                 "frame; (2) a lanyard; (3) a tour laminate; (4) the hand sign, a hand closing over a disc; (5) the mark "
                 "on a tour coach."),
         colours="black, gold, oxblood",
         short_emblem="vinyl record with a padlock centre hole; gold disc; lanyard; tour laminate",
         scenes=[dict(sheet="Location key art", lead="Environment concept art for",
                      scene=("The label's office: a glass box in a converted warehouse, gold discs on brick, a contract on "
                             "a desk, a tour coach visible in the loading yard below."),
                      short="label office: glass box in a warehouse, gold discs on brick, tour coach in the yard")],
         vehicles=[dict(id="SVC-01", name="Entertainer H-45 'Reunion Tour'", kind="converted entertainer tour coach",
                        body="long coach body, tinted windows, bay doors",
                        livery="black with gold and oxblood swooshes and the padlock-vinyl mark, a memorial wreath on the grille; no lettering.",
                        short="black, gold and oxblood swooshes, padlock-vinyl mark")],
         register=STRAIGHT),
    dict(name="First Fortuna Trust", dos="DOS-90",
         what="the old bank of the city, its hall staff and its depositors queuing",
         ranks=["the hall supervisor, Winifred Hobday: sixties, a grey cardigan, a key ring, half-moon glasses",
                "a teller: a white blouse, a name badge with no text, behind brass grille",
                "a guard: a grey uniform, a revolver",
                "a loan officer: a brown suit, a pen",
                "the civilian face, a depositor in a raincoat holding a passbook"],
         short_ranks="hall supervisor in grey cardigan with keys and half-moon glasses; teller behind brass grille; guard; loan officer; depositor with passbook",
         emblem=("An original bank seal: a lighthouse inside a coin. Around it: (1) a passbook cover; (2) a brass door "
                 "plate; (3) a teller's badge; (4) a cheque watermark; (5) the hand sign, a stamp brought down."),
         colours="bank green, brass, marble white",
         short_emblem="lighthouse inside a coin; passbook; brass plate; teller badge; stamp",
         scenes=[dict(sheet="Location key art", lead="Environment concept art for",
                      scene=("The First Fortuna Trust banking hall at opening: marble floor, brass teller grilles, a long "
                             "queue of depositors in raincoats, the supervisor unlocking the inner gate."),
                      short="marble banking hall at opening: brass grilles, long queue of depositors, supervisor unlocking")],
         register=STRAIGHT),
    dict(name="The Annex", dos="DOS-91",
         what="the prison annex on Supermax Island, its warden, staff, its inmates and the woods shot-caller who runs the yard",
         ranks=["the warden, Marjorie Haverly: a woman in her fifties, a grey skirt suit, a heavy key ring, reading glasses on a chain",
                "a guard: issue greys, a baton",
                "the woods shot-caller, Verlin Coker: issue greys, shaved head, a calm hard face",
                "an inmate: greys, a mop",
                "the civilian face, the ferry deckhand"],
         short_ranks="Warden Marjorie Haverly in grey skirt suit with keys; guard in greys; shaved-head shot-caller Verlin Coker; inmate with mop; ferry deckhand",
         emblem=("An original Bay Corrections mark: a key inside a lighthouse beam. Around it: (1) a guard's patch; "
                 "(2) the mark on the ferry; (3) a gate plate; (4) an inmate number shown as abstract bars; (5) the "
                 "hand sign, a key turned in the air."),
         colours="issue grey, rust, sea grey",
         short_emblem="key inside a lighthouse beam; guard patch; ferry; gate plate",
         scenes=[dict(sheet="Location key art", lead="Environment concept art for",
                      scene=("Supermax Island in grey morning fog: the Annex's concrete walls, a prison ferry docking at a "
                             "concrete landing, guards in greys on the ramp."),
                      short="Supermax Island in fog: concrete walls, prison ferry docking, guards on the ramp")],
         vehicles=[dict(id="SEA-17", name="Supermax Ferry 'The Last Commute'", kind="prison ferry and landing craft",
                        body="blunt bow ramp, caged deck, wheelhouse",
                        livery="issue grey with rust streaks and the key-in-beam mark on the wheelhouse.",
                        short="issue grey, rust, key-in-beam mark")],
         flags="hard-limit: no real prison-gang symbols", register=STRAIGHT),
]

ERA2 = [
    dict(name="The 4th Reich Chrononauts", dos="GDD Era 2 faction", era="2",
         src="GDD Era 2 factions; roster v3 AIR-25",
         what="time-lost soldiers from a 1945 bell-shaped craft, baffled by billboards and drive-throughs",
         ranks=["the commander: a long grey leather coat with invented insignia only, a peaked cap with no real eagle or symbol, binoculars",
                "a soldier: a field-grey tunic with invented rank bars, a helmet, a strange bronze rifle",
                "a technician: a lab coat over field grey, a ticking device",
                "a pilot: a leather flight cap, goggles",
                "a soldier staring at a drive-through menu board"],
         short_ranks="commander in long grey leather coat with invented insignia; field-grey soldier with bronze rifle; technician; pilot; soldier baffled by a drive-through",
         emblem=("An original invented emblem: a bronze bell with a clock face, inside a gear. No swastika, no real "
                 "eagle, no SS runes, no real military insignia. Around it: (1) an invented collar tab; (2) a bell craft "
                 "nose marking; (3) a cap badge; (4) an armband with only the bell; (5) a hand sign, a hand tapping a "
                 "wristwatch."),
         colours="field grey, bronze, black",
         short_emblem="invented bronze bell with clock face in a gear; collar tab; cap badge; watch-tap sign; no real Nazi marks",
         scenes=[dict(sheet="Scene key art", style="keyart", lead="Key art for",
                      scene=("A bronze bell-shaped craft half-buried in a mall car park at night, soldiers in field grey "
                             "staring up at neon billboards, one holding a soft drink cup in confusion."),
                      short="bronze bell craft in a mall car park at night, field-grey soldiers staring at billboards, one with a soft drink")],
         vehicles=[dict(id="AIR-25", name="Die Glocke 'Bronze Bell'", kind="bell-shaped bronze craft", era="2",
                        body="a tall bronze bell, rivets, a ring of vents at the base",
                        livery="aged bronze with verdigris, the invented clock-bell emblem; no real insignia.",
                        short="aged bronze with verdigris, invented clock-bell emblem")],
         short_guard="Invented insignia only, no real Nazi marks.",
         flags="hesitation-kept: Nazi satire; no swastika or real Nazi insignia; invented emblem only"),
    dict(name="The Lab Coat Cabal", dos="GDD Era 2 faction", era="2", src="GDD Era 2 factions",
         what="evil scientists in a condemned observatory with freeze rays, shrink beams and armoured chimps",
         ranks=["the chief scientist: a stained lab coat, goggles, a freeze-ray pistol",
                "a scientist: a lab coat, a clipboard, a shrink-beam rifle",
                "an armoured chimp: a riveted steel helmet and chest plate",
                "an engineer: a welding mask, a superconducting magnet cannon",
                "the civilian face, a grant officer"],
         short_ranks="chief scientist with freeze ray; scientist with shrink beam; armoured chimp; engineer with magnet cannon; grant officer",
         emblem=("An original mark: a flask with a lightning bolt. Around it: (1) a lab coat pocket patch; (2) a chimp's "
                 "helmet; (3) the observatory dome; (4) a hand sign, two fingers to goggles; (5) a crate stamp."),
         colours="lab white, chemical green, brass",
         short_emblem="flask with a lightning bolt; pocket patch; chimp helmet; observatory dome",
         scenes=[dict(sheet="Location key art", lead="Environment concept art for",
                      scene=("A condemned observatory at night with the dome cracked open, green light pouring out, "
                             "armoured chimps on the roof, a big magnet cannon on rails."),
                      short="cracked observatory dome at night, green light, armoured chimps on the roof")],
         status="[LOOK PROPOSED]"),
    dict(name="The Men In Suits", dos="GDD Era 2 faction", era="2", src="GDD Era 2 factions; C.1, C.14",
         what="the government men who tidy up alien business and try to hijack monster catches; the canon faction, drawn without the film calling cards (see the XO-36 proposal that follows)",
         ranks=["the section head: an ordinary grey suit, a narrow tie, a hat, a folder",
                "an agent: a grey suit, a hard-sided case for a confiscated alien part",
                "an agent: a grey suit, a tow cable over one shoulder for a boss carcass",
                "a driver: a chauffeur's cap beside a plain sedan",
                "the civilian face, a witness with a blank expression"],
         short_ranks="grey-suited section head with hat and folder; agent with hard case; agent with tow cable; driver; blank-faced witness",
         emblem=("An original mark: a plain filing-cabinet drawer with a star where the handle should be. Around it: "
                 "(1) a tie clip; (2) a card wallet; (3) the hand sign, a finger tapped on a folder; (4) a sticker on a "
                 "crate; (5) the mark on a sedan's visor. No black suits with sunglasses, no memory-wiping pen."),
         colours="grey, slate, manila",
         short_emblem="filing drawer with a star for a handle; tie clip; card wallet; finger on folder",
         flags="canon name kept; look avoids the film calling cards (XO-36 open)"),
    dict(name="The Quiet Office (proposal for the Men In Suits)", dos="XO-36", era="2", status="[PROPOSAL]",
         src="XO-36 (originality bible A5); GDD Era 2 factions",
         what="the government men who make alien business disappear, the XO-36 rebuild: never transforming sedans, violet forms gas and blanking puffs",
         ranks=["the section chief: a grey suit, a grey tie, a clipboard",
                "an agent: a navy suit, the 'Fill This Out' violet gas rig on the back",
                "an agent: a grey suit holding a Blanker puffer",
                "a driver: a chauffeur's cap",
                "the civilian face, a witness filling out a form"],
         short_ranks="grey-suited chief with clipboard; navy-suited agent with violet gas rig; agent with Blanker puffer; driver; witness filling a form",
         emblem=("An original mark: a rubber stamp shaped like a closed eye. Around it: (1) a tie clip; (2) a form "
                 "header with no text; (3) the gas rig's canister; (4) a hand sign, a palm drawn down over the face; (5) "
                 "a sedan's plain number-free plate."),
         colours="grey, navy, violet",
         short_emblem="rubber stamp shaped like a closed eye; tie clip; gas canister; palm-over-face sign",
         scenes=[dict(sheet="Scene key art", style="keyart", lead="Key art for",
                      scene=("A night street: grey sedans that do not transform, agents in plain suits puffing a violet mist "
                             "over a dazed crowd who fill out forms on clipboards."),
                      short="night street: grey sedans, plain-suited agents puff violet mist over dazed crowd filling out forms")],
         flags="proposal: XO-36 likeness rebuild"),
    dict(name="The Disguised Aliens", dos="GDD Era 2 faction", era="2", src="GDD Era 2 factions",
         what="aliens passing as humans in 'Fellow Human' outfits and fooling no one",
         ranks=["three aliens stacked in one trench coat",
                "an alien in socks and sandals, a fake moustache",
                "an alien in a slogan T-shirt with no readable text",
                "an alien in a business suit too long in the arms",
                "the civilian face, a human waiter politely pretending"],
         short_ranks="three aliens in one trench coat; socks and sandals with fake moustache; slogan shirt without text; suit too long in the arms; polite waiter",
         emblem=("An original mark: a pair of glasses with a fake nose and three eyes. Around it: (1) a lapel pin; (2) a "
                 "name tag with no text; (3) a hand sign, a stiff wave; (4) a sticker; (5) a hat badge."),
         colours="beige, sky blue, alien teal",
         short_emblem="glasses and fake nose with three eyes; blank name tag; stiff wave",
         scenes=[dict(sheet="Scene key art", style="keyart", lead="Key art for",
                      scene=("A diner at noon: disguised aliens in trench coats and sandals ordering, one's tentacle poking "
                             "from a sleeve, the waitress smiling politely."),
                      short="noon diner: disguised aliens in trench coats ordering, a tentacle poking from a sleeve")]),
    dict(name="The Brain-Link followers", dos="GDD Era 2 faction", era="2", src="GDD Era 2 factions; DOC-04 19.5",
         what="adults taken over by the Brain-Link: grinning devoted bodies who are awake inside; all adults, never a child",
         ranks=["a follower in office clothes, grinning, eyes frightened",
                "a follower in a jogging outfit, grinning",
                "a follower in a waiter's uniform",
                "a follower in a hard hat",
                "the civilian face, a relative holding a photo of how they used to be"],
         short_ranks="grinning followers in office, jogging, waiter and hard-hat clothes, eyes frightened; a relative holding a photo",
         emblem=("An original mark: a small round implant scar behind the ear with a pulsing ring. Around it: (1) a "
                 "button pin; (2) a sticker; (3) a hand sign, two fingers to the temple; (4) a lanyard; (5) a "
                 "light-ring glow."),
         colours="clinical white, soft blue, skin tone",
         short_emblem="round implant mark behind the ear with a ring; temple-tap sign",
         scenes=[dict(sheet="Scene key art", style="keyart", lead="Key art for",
                      scene=("A commuter platform at dawn: rows of grinning followers moving in step, one woman's eyes "
                             "full of fear behind her smile."),
                      short="dawn commuter platform: grinning followers moving in step, one woman's frightened eyes")]),
]


def build():
    groups = [("The city's power", POWER), ("The Purge-side movements", PURGE),
              ("The other organised families", ORG), ("Street crews and the Strip", STREET),
              ("Troop 66", [TROOP]), ("Labels, banks and institutions", LABEL), ("Era 2 factions", ERA2)]
    for title, fxs in groups:
        first = None
        for fx in fxs:
            i = faction(fx)
            first = first or i
        SECTIONS[first] = title
    for i in REG.items:
        if i['part'] == PART:
            for tag in (" (proposal for 2 Fast 2 Familia)", " (proposal for the Men In Suits)"):
                i['text'] = i['text'].replace(tag, "")
                i['short'] = i['short'].replace(tag, "")


INTRO = """# Part 5: Every other faction

Every faction that is not a great house: per faction a lineup (leader, lieutenant or second, members, and a civilian face), an original emblem and colours sheet, a leader portrait where the faction has a named leader, a scene or location, and crew-vehicle liveries on roster vehicles where the roster has them.

**Route for look details.** The Gate 10 dossier drafts (DOS-60 to DOS-92) are read here but unpublished; their Look lines are used, and every emblem, colour and hand sign is [LOOK PROPOSED]. The XO-17 and XO-36 rebuilds are [PROPOSAL].

**Satire on behaviour, not label.** The joke in each faction is in what they do, never in who they are. Hesitations kept and flagged in 09: the White Hoods, the Cave Emirate, the Chrononauts, the G-Mafia and Troop 66.

**Troop 66.** Children are drawn with age-appropriate proportions and clothes, in neutral, confident poses, never with a weapon, never in a real scouting organisation's uniform, badges or products. Menace is staging only.

**Vehicles.** Each livery uses a roster vehicle by its ID. Where the roster name carries a real model word, the prompt names the vehicle by ID and kind.
"""
