"""Part 6: world bosses. (a) regeneration prompts for the seven existing sheets, (b) the Brood and the
Plague Sensei, (c) every other boss: creature sheet, lair key art, fight key art, trophy-mount views."""
from common import REG, STYLE, NEGATIVE, ORIGINAL_CREATURE, short, tail
from sheets import creature, lair, trophy, bossaction

PART = "06_world_bosses.md"
SECTIONS = {}

HOUSE = ("Style: match the existing world-boss sheet exactly: pencil and ink with grey wash and selective muted "
         "colour on warm aged, slightly stained cream sketch paper, one large main figure, a head study and one "
         "small inset detail, loose scribbled annotation marks that are not readable words, portrait 2:3.")


def regen(name, png, body, inset, flags="", status="[CANON look]", src=None, era="2"):
    text = (f"Regeneration of the existing concept sheet {png}: {name}, {body} Inset: {inset} "
            f"{HOUSE} {ORIGINAL_CREATURE} {NEGATIVE}")
    core = f"Redraw of {png}, {name}: {body} Inset: {inset}"
    src = src or "C.14; concept_art/world_bosses/" + png
    if "likeness-fail" in flags:
        src += "; fails A5: reference only, do not render for production"
    return REG.add(PART, name, "Regeneration of existing sheet", src,
                   era, status, text, short(core, "creature"), flags)


def boss(b, sheets=("creature", "lair", "fight", "trophy")):
    b.setdefault('era', "2")
    b.setdefault('status', "[LOOK PROPOSED]")
    first = None
    for s in sheets:
        if s == "creature":
            i = creature(PART, b)
        elif s == "lair":
            i = lair(PART, b)
        elif s == "fight":
            i = bossaction(PART, b)
        elif s == "trophy":
            i = trophy(PART, b)
        elif s == "fullbody":
            bb = dict(b, trophy=b['full'], trophy_short=b['full_short'])
            i = trophy(PART, bb)
            REG.items[-1]['sheet'] = "Trophy-mount view (full body)"
        first = first or i
    return first


TIER_HEAD = "A head mount on a dark wood shield plaque on a wall, brass plate with no lettering."

# ------------------------------------------------------------------ (a) regeneration
def part_a():
    a = regen("Barnacle Davey", "barnacle_davey_ghost_pirate.png",
              "a ghost pirate captain: tricorn hat, a skeletal barnacle-crusted undead face with a stringy beard, coral "
              "growths on the shoulders, a tattered long coat hung with belts, a salt-pitted cutlass in one hand, a dice "
              "cup in the other, a lantern glowing green at his hip, standing on a ship's deck; head study of the skull face.",
              "dice and coins on a table.", flags="likeness-fail: A5 (see [PROPOSAL] rebuild below)")
    regen("Escaped Velociraptor", "reserve_raptor_shock_collar.png",
          "a feathered grey-green raptor stalking through foggy redwoods beside a barbed-wire fence, a broken metal "
          "shock collar on its neck with a small yellow light and a stub antenna; head study in profile.",
          "a three-toed track in mud beside a boot print, with margin notes drawn as unreadable marks.",
          flags="likeness-fail: A5 (see [PROPOSAL] rebuild below)")
    regen("The Megalodon", "megalodon_harbour_breach.png",
          "a colossal prehistoric shark breaching in the harbour, jaws lit orange from within the spray, container "
          "cranes on the left, grey naval ships at the piers on the right, a tugboat and a lit buoy for scale, gulls "
          "scattering. Landscape 16:9 for this one sheet.",
          "none; this sheet is a single scene.")
    toads = [("purple", "a mechanic toad with a purple bandana and goggles, shirtless, a tool bag and cargo trousers, boots, a collapsible steel staff", "the staff collapsed and extended."),
             ("orange", "a wildcard toad in an orange bandana mask, a sleeveless hoodie, knee pads, one boot, a chain nunchaku", "the nunchaku's chain links."),
             ("blue", "a disciplined toad in a blue headband and tank top, a harness with twin katanas crossed on the back, wrapped forearms, shown from behind", "the crossed hilts."),
             ("red", "a muscular brawler toad in a red bandana and open vest, a pair of sai, a chain at the belt", "a sai's guard.")]
    for col, body, inset in toads:
        regen("Mutant Toad (%s)" % col, "mutant_toad_%s.png" % {"purple": "purple_staff", "orange": "orange_nunchaku",
                                                                  "blue": "blue_katanas", "red": "red_sai"}[col],
              body + ".", inset, flags="likeness-fail: A5 four coloured-bandana shinobi toads; superseded by the Brood (XO-03)")
    return a


# ------------------------------------------------------------------ (b) proposals for Davey, raptor; the Brood
DAVEY = dict(name="Barnacle Davey (rebuild)", status="[PROPOSAL]", src="C.14; originality bible A5 / R-1 rebuild",
             body=("a drowned 1920s rum-runner captain in a ruined dinner suit and bow tie, waterlogged and grey, eyes "
                   "milky, hair slicked by the sea, a pocket watch stopped on a chain; no tricorn, no beard of tentacles, "
                   "no barnacles on him (barnacles only on his ship's hull); his crew are drowned bootleggers in "
                   "flat caps and braces"),
             sheet_note="Head study of the drowned face; inset of a toll of glass bottles stacked on a seabed rock.",
             short="drowned 1920s rum-runner in a ruined dinner suit, milky eyes, stopped pocket watch; crew of drowned bootleggers; toll in bottles",
             lair="the seabed outside Atlantis, a sunken galleon lying on its side, barnacles thick on its hull, lit by a small submarine's lamps; the galleon stays sunk.",
             lair_light="Cold blue-green light, drifting silt.",
             body_short="a drowned rum-runner in a ruined dinner suit",
             lair_short="sunken galleon on its side outside Atlantis, barnacled hull, submarine lamps, the captain on deck",
             fight=("a duel on the seabed in brass hard-hat diving suits, each tethered by an air hose to the galleon's "
                    "old pump, cutlass against cutlass, the drowned crew watching from the rail."),
             fight_short="seabed duel in brass hard-hat diving suits tethered to the galleon's pump, cutlasses, drowned crew watching",
             trophy=("the galleon's wheel mounted on a wall, the drowned captain's ghost faintly visible standing behind it, "
                     "a tray of salvaged bottles beneath."),
             trophy_short="galleon's wheel on a wall with the drowned captain's ghost faint behind it, salvaged bottles",
             flags="proposal: A5 rebuild")
RAPTOR = dict(name="Escaped Velociraptor (rebuild)", status="[PROPOSAL]", src="C.14; originality bible A5 / R-1 rebuild",
              body=("a single feathered raptor the size of a large dog, mottled grey-green feathers, a broken shock collar "
                    "on its neck (dead, no light), long tail held level, intelligent eyes; it mimics sounds, a bell-ringer's "
                    "whistle and car alarms"),
              sheet_note="Head study with the beak half open as if mimicking; inset of an incubator hatch from the Lab Coat Cabal, cracked open.",
              short="single mottled grey-green feathered raptor, broken dead shock collar, mimics whistles and car alarms; inset cracked lab incubator",
              lair="a fog-filled Reserve forest of fallen trunks at dawn, the raptor crouched on a mossy log, its breath visible.",
              lair_light="Grey dawn fog, shafts of pale light.",
              body_short="a single mottled grey-green feathered raptor with a broken collar",
              lair_short="foggy Reserve forest of fallen trunks at dawn, raptor crouched on a mossy log",
              fight=("hunters with a strobe light flaring in fog, the raptor striking from behind a fallen trunk, blinded "
                     "mid-leap."),
              fight_short="strobe light flares in fog as the raptor strikes from behind a fallen trunk, blinded mid-leap",
              trophy="the raptor's head mounted on a plaque, collar kept on, feathers fanned.",
              trophy_short="raptor head on a plaque, collar kept on, feathers fanned",
              full="a full-body mount of the raptor mid-leap from a mossy log, on a plinth.",
              full_short="full-body raptor mid-leap from a mossy log on a plinth",
              flags="proposal: A5 rebuild; contradiction: GDD pack of three vs single")

BROOD_COMMON = ("a six-foot-five scarred cane toad standing upright, mottled brown-green skin with milky warts, the "
                "same colouring as the others of the Brood, told apart only by silhouette and scars, no bandanas, no "
                "colour coding")
BROOD = [
    dict(name="The Gaff", body=BROOD_COMMON + "; huge and slow, a dock gaff hook and a length of chain, the one who drags you into the water",
         short="huge slow upright cane toad, mottled brown-green, milky warts, dock gaff and chain"),
    dict(name="Old Lantern", body=BROOD_COMMON + "; hunched and half blind, one eye clouded, a kusarigama, a green sewer lantern on a pole",
         short="hunched half-blind upright cane toad with kusarigama and green sewer lantern"),
    dict(name="Wet Nurse", body=BROOD_COMMON + "; eggs carried in pockets on her back, swollen venom glands behind the eyes, a blowgun",
         short="upright cane toad with eggs in her back, venom glands, blowgun"),
    dict(name="The Mute", body=BROOD_COMMON + "; the tongue cut out, mouth scarred shut, a studded iron club (tetsubo), ambushes from the water",
         short="upright cane toad with scarred-shut mouth and iron tetsubo, half in sewer water"),
]
SENSEI = dict(name="The Plague Sensei", src="SB-014; C.14", era="2", status="[LOOK PROPOSED]",
              body=("a seven-foot hairless plague rat standing upright, blind white eyes, in a rotted surgeon's coat, "
                    "swinging a brass censer of drug smoke on a chain; the Brood's jailer, not their teacher"),
              sheet_note="Head study of the blind face; inset of the brass censer, smoke curling.",
              short="seven-foot hairless blind plague rat in a rotted surgeon's coat swinging a brass censer of drug smoke")


def part_b():
    first = None
    for d in (DAVEY, RAPTOR):
        i = boss(d, sheets=("creature", "lair", "fight", "trophy") + (("fullbody",) if 'full' in d else ()))
        first = first or i
    brood_first = None
    for t in BROOD:
        b = dict(t, src="SB-014; XO-03", era="2", status="[LOOK PROPOSED]",
                 sheet_note="Head study showing the scars; inset of the weapon.", flags="proposal-name: XO-03 Brood")
        i = creature(PART, b)
        brood_first = brood_first or i
    creature(PART, SENSEI)
    group = dict(name="The Brood and the Plague Sensei", src="SB-014; XO-03; C.14", era="2", status="[LOOK PROPOSED]",
                 body=("four six-foot-five scarred cane toads of one colour, told apart by silhouette (huge, hunched, "
                       "egg-backed, scar-mouthed) and weapons (gaff and chain, kusarigama and lantern, blowgun, tetsubo), "
                       "with the seven-foot blind plague rat in a rotted surgeon's coat holding his censer behind them"),
                 sheet="Group sheet", sheet_note="All five side by side at one scale on a common ground line, landscape 16:9.",
                 short="four scarred one-colour upright cane toads told apart by silhouette and weapon, blind plague rat with censer behind",
                 lair=("the main sewer sanctum: a vaulted brick cistern, green lantern light, the censer's smoke hanging, "
                       "the toads chained loosely to the pillars as if kept."),
                 lair_light="Sickly green lantern light, haze.",
                 body_short="four scarred cane toads and a blind plague rat with a censer",
                 lair_short="vaulted brick sewer cistern, green lantern light, censer smoke, toads chained to pillars",
                 fight=("the censer smashed on the bricks, the smoke clearing, and the four toads turning on the Plague "
                        "Sensei while the players' squad takes cover."),
                 fight_short="censer smashed, smoke clearing, the four toads turn on the Plague Sensei",
                 trophy=("the Brood diorama: all four toads and the Sensei posed in a recreated cistern corner behind "
                         "glass, filling a two-floor Trophy Hall."),
                 trophy_short="Brood diorama: four toads and the Sensei posed in a recreated cistern behind glass, two-floor hall",
                 flags="proposal-name: XO-03 Brood")
    creature(PART, group)
    lair(PART, group)
    bossaction(PART, group)
    trophy(PART, group)
    return first, brood_first


# ------------------------------------------------------------------ (c) every other boss
OTHERS = [
    dict(name="The Man-Eating Bengal Tiger", src="C.14 (Tier I); GDD section 6",
         body="a huge Bengal tiger, scarred muzzle, a torn jewelled collar from its days as a narco's pet",
         sheet_note="Head study snarling; inset of the torn jewelled collar.",
         short="huge scarred Bengal tiger with a torn jewelled collar from a narco's pet days",
         lair="Latin Town's rooftops and canals at night, the tiger crossing a laundry-strung gap between roofs above a canal.",
         lair_light="Warm window light, blue night.", body_short="a huge scarred Bengal tiger",
         lair_short="Latin Town rooftops over a canal at night, tiger leaping a laundry-strung gap",
         fight="a canal boat chase, the tiger leaping from a bridge onto the boat's roof as hunters raise rifles.",
         fight_short="canal boat chase, tiger leaping from a bridge onto the boat's roof",
         trophy="the tiger's head on a plaque, the jewelled collar draped beneath.", trophy_short="tiger head with jewelled collar beneath",
         full="the full tiger mid-pounce on a rooftop-tile plinth.", full_short="full tiger mid-pounce on a tile plinth"),
    dict(name="The Nosferatu", src="C.14 (Tier I); GDD section 6",
         body="a giant vampire bat with a twenty-foot wingspan, ragged leathery wings, a pale old face like a wrinkled man's, long ears",
         sheet_note="Head study; inset of a clawed wing thumb.",
         short="giant vampire bat, twenty-foot ragged wings, pale wrinkled old face, long ears",
         lair="a Gothic belfry at midnight, the bat hanging among the bells, moonlight through the louvres.",
         lair_light="Cold moonlight.", body_short="a giant vampire bat with a pale wrinkled face",
         lair_short="Gothic belfry at midnight, giant bat hanging among the bells, moonlight",
         fight="the bat swooping from the belfry over rooftops, hunters with flare guns lighting the sky.",
         fight_short="bat swooping over rooftops, hunters firing flares",
         trophy="the bat's head on a plaque, ears high.", trophy_short="bat head on a plaque, ears high",
         full="the full bat with wings spread wide across a ceiling.", full_short="full bat, wings spread across a ceiling",
         flags="cleared: Nosferatu public domain"),
    dict(name="Mister Merriment", src="C.14 (Tier I); XO-15", status="[PROPOSAL]",
         body="a funhouse barker in a mildewed ringmaster's coat with tarnished buttons, a cracked top hat, a long cane, a gaunt bare face with an old scar pulling one corner of the mouth into a permanent grin; no paint, no balloons, no clown makeup, no shape-shifting",
         sheet_note="Head study of the scarred grin; inset of the cane's carved head.",
         short="funhouse barker in a mildewed ringmaster's coat, cracked top hat, cane, scar-pulled bare-faced grin; no paint, no balloons",
         lair="a ruined pier dance-hall at night, a broken orchestrion playing a waltz, the barker waiting under a sagging bunting arch.",
         lair_light="Flickering bulbs, sea mist.", body_short="a funhouse barker in a mildewed ringmaster's coat",
         lair_short="ruined pier dance-hall at night, broken orchestrion, barker under sagging bunting",
         fight="the barker waltzing between hunters on a tilting dance floor as the pier sags, the orchestrion grinding.",
         fight_short="barker waltzing between hunters on a tilting pier dance floor",
         trophy="the barker's head under a glass dome with his cracked top hat.", trophy_short="barker head under a glass dome with cracked top hat",
         full="the full barker posed with cane raised beside a salvaged orchestrion.", full_short="full barker with cane raised beside an orchestrion",
         flags="proposal-name: XO-15"),
    dict(name="Old Wallace", src="C.14 (Tier II); XO-15", status="[PROPOSAL]",
         body="a giant constrictor snake, sixty feet long, olive with dark blotches, drowsing and fed, a bulge in its middle",
         sheet_note="Head study; inset of the bulge in the coils.",
         short="sixty-foot olive constrictor with dark blotches, drowsing and fed, a bulge in its middle",
         lair="the Sawmill Bayou at dusk, the snake coiled under a half-sunk sawmill, cypress knees, mist.",
         lair_light="Warm dusk, green water.", body_short="a giant olive constrictor",
         lair_short="Sawmill Bayou at dusk, giant snake coiled under a half-sunk sawmill",
         fight="hunters dumping ice water from a tanker into the bayou, the snake slowing, coils sluggish.",
         fight_short="hunters dump ice water into the bayou, the giant snake slowing",
         trophy="the giant constrictor's head, as long as a man is tall, mounted mouth-closed on a long cypress-plank plaque, olive scales with dark blotches varnished to a shine, a brass hook beneath for a coil of its shed skin.", trophy_short="man-length olive constrictor head on a long cypress plank, varnished scales, shed skin coiled beneath",
         full="the full snake coiled around a cypress trunk filling a hall.", full_short="full snake coiled round a cypress trunk",
         flags="proposal-name: XO-15"),
    dict(name="The 35-ft Albino Sewer Croc", src="C.14 (Tier II)",
         body="a thirty-five-foot albino crocodile, pale pink-white hide, red eyes, scarred back where 9 mm rounds glanced off",
         sheet_note="Head study; inset of flattened bullets on the hide.",
         short="35-ft albino crocodile, pale pink-white hide, red eyes, bullet-scarred back",
         lair="the flooded drain canals, the croc gliding under a storm-drain grate, torchlight on the water.",
         lair_light="Torchlight, green water.", body_short="a 35-ft albino crocodile",
         lair_short="flooded drain canal, albino croc gliding under a storm grate",
         fight="the croc bursting from a drain onto a service walkway, hunters with an elephant rifle.",
         fight_short="albino croc bursting onto a drain walkway, elephant rifle raised",
         trophy="the croc's head on a plaque, jaws open.", trophy_short="albino croc head, jaws open",
         full="the full croc along a Trophy Hall floor.", full_short="full albino croc along a hall floor"),
    dict(name="The Maelstrom kraken", src="C.14 (Tier III); label rule",
         body="a colossal cephalopod with eight long arms, scarred grey-red skin, huge golden eyes",
         sheet_note="Head study of an eye; inset of a sucker.",
         short="colossal cephalopod, eight arms, scarred grey-red skin, huge golden eyes",
         lair="the Maelstrom, a whirlpool at sea in a storm, the kraken's arms rising round a trawler.",
         lair_light="Storm light, lightning.", body_short="a colossal cephalopod",
         lair_short="storm whirlpool at sea, kraken arms rising round a trawler",
         fight="the kraken pulling boats under while gunners target its eyes from a pitching deck.",
         fight_short="kraken pulling boats under, gunners target its eyes from a pitching deck",
         trophy="the kraken's eye and beak mounted in a glass case.", trophy_short="kraken eye and beak in a glass case",
         full="a kraken arm curling through a two-floor Trophy Hall.", full_short="kraken arm curling through a two-floor hall",
         flags="naming: label rule, named by kind"),
    dict(name="The Megalodon", src="C.14 (Tier III); megalodon_harbour_breach.png", status="[CANON look]",
         body="a seventy-five-foot prehistoric shark, scarred grey, jaws lit orange in spray",
         sheet_note="Head study; inset of a tooth beside a hand for scale.",
         short="75-ft prehistoric shark, scarred grey, jaws lit orange",
         lair="the Deep Trench, the shark rising from darkness past a sonar buoy.",
         lair_light="Deep blue darkness.", body_short="a 75-ft prehistoric shark",
         lair_short="Deep Trench, shark rising from darkness past a sonar buoy",
         fight="the shark breaching beside the container cranes as harpoon boats close.",
         fight_short="shark breaching by the cranes as harpoon boats close",
         trophy="the shark's jaws mounted in a penthouse.", trophy_short="shark jaws mounted in a penthouse",
         full="the full shark suspended above a two-floor Trophy Hall.", full_short="full shark suspended in a two-floor hall"),
    dict(name="The Crater Sappers", src="C.14 (Tier II); XO-15", status="[PROPOSAL]",
         body="armoured eyeless burrowers twenty feet long, hunting by heat and the smell of fuel, rock-plated heads, no tongues",
         sheet_note="Head study; inset of a rock-plate.",
         short="armoured eyeless 20-ft burrowers hunting by heat and fuel smell, rock-plated heads, no tongues",
         lair="Sector 51's crater at noon, a Sapper erupting under a fuel truck.",
         lair_light="Harsh noon.", body_short="armoured eyeless burrowers",
         lair_short="Sector 51 crater at noon, Sapper erupting under a fuel truck",
         fight="hunters throwing rock salt from a truck bed as the Sappers writhe in the sand.",
         fight_short="hunters throw rock salt as Sappers writhe",
         trophy="a Sapper's rock-plated head on a plaque.", trophy_short="rock-plated Sapper head",
         full="the full Sapper bursting from a sand floor in a hall.", full_short="full Sapper bursting from a sand floor",
         flags="proposal-name: XO-15"),
    dict(name="The Trillionaire Wolfman", src="C.14 (Tier II)",
         body="a huge wolf-man in the shredded remains of a bespoke suit and silk tie, a heavy gold watch on a hairy wrist",
         sheet_note="Head study; inset of silver buckshot made from melted silverware.",
         short="huge wolf-man in shredded bespoke suit and silk tie, gold watch on hairy wrist",
         lair="a Cliffs mansion lawn under a full moon, the beast on a terrace.",
         lair_light="Full moon.", body_short="a wolf-man in a shredded suit",
         lair_short="Cliffs mansion terrace under a full moon",
         fight="hunters with shotguns of silver buckshot on a moonlit lawn.",
         fight_short="silver buckshot on a moonlit lawn",
         trophy="the wolf's head on a plaque, silk tie still knotted.", trophy_short="wolf head with silk tie still knotted",
         full="the full beast in a wingback chair.", full_short="full wolfman in a wingback chair"),
    dict(name="The Slurry", src="C.14 (Tier II); XO-31", status="[PROPOSAL]",
         body="a rust-red ooze the size of a garbage truck, a mass of coolant, oil and iron filings that bristles like a magnet field, growing overlapping iron plates on its back as it feeds on scrap",
         sheet_note="Main study of the ooze pooling over a crushed car; head-study equivalent of its leading edge; inset of iron filings bristling round a magnet.",
         short="rust-red ooze of coolant, oil and iron filings, growing iron plates",
         lair="the Iron Cradle scrapyard at night, the ooze climbing a car tower.",
         lair_light="Sodium light.", body_short="a rust-red iron-filing ooze",
         lair_short="scrapyard at night, rust-red ooze climbing a car tower",
         fight="the Lab Coat Cabal's superconducting magnet cannon tearing the plates off the ooze.",
         fight_short="magnet cannon tearing plates off the ooze",
         trophy="a laboratory bell jar holding the Slurry's rust-red core, still bristling, on a steel stand, three of its iron plates mounted on the wall behind.", trophy_short="jar of ooze core with iron plates",
         flags="proposal-name: XO-31"),
    dict(name="Glass-Eyes", src="C.14 (Tier II); XO-15", status="[PROPOSAL]",
         body="a human-sized hunter, tall and rangy, dressed head to foot in stitched hides of what he has killed, a stitched-hide hood drawn close round a weathered human face with pale, glassy eyes, taxidermy needles and wire on his belt, a long rifle; no mask, no cloaking, no mandibles, no dreadlocks",
         sheet_note="Head study of the hooded face; inset of the stitching on the hides.",
         short="rangy human hunter in stitched hides and a hide hood, pale glassy eyes, taxidermy wire on belt, long rifle; no mask, no cloak",
         lair="the Burning Plaza (MI-027) at noon: a sun-scorched paved square, heat shimmer off the stone, the hunter crouched in the shade of a dry fountain, small mounted heads stitched into the hides he wears.",
         lair_light="Hard white noon light, heat shimmer.", body_short="a hunter in stitched hides",
         lair_short="Burning Plaza at noon, hunter in the shade of a dry fountain, heat shimmer",
         fight="hunters with flamethrowers driving him out from the dry fountain across the scorched plaza, his hides catching fire.",
         fight_short="flamethrowers drive him across the scorched plaza, hides catching fire",
         trophy="his stitched-hide coat on a tailor's dummy in a glass case, one of his glassy eyes in a small dish at its foot.", trophy_short="his stitched-hide coat on a dummy in a glass case",
         flags="proposal-name: XO-15"),
    dict(name="Kuthulu", src="C.14 (Tier IV)",
         body="a colossal old god of the sea, as tall as a skyscraper, a head like a vast octopus with a beard of writhing tentacles, small furled bat-like wings of torn green-black membrane, rubbery green-grey hide crusted with barnacles and kelp, two deep-set eyes the colour of old brass",
         sheet_note="A tiny tugboat beside its foot for scale; head study of the tentacled face; inset of one of the eldritch idols, carved green soapstone.",
         short="skyscraper-tall old sea god, octopus head with tentacle beard, torn green-black wings, barnacled green-grey hide, brass eyes",
         lair="rising out of the harbour off the pier in a storm wave, water sheeting off its shoulders, the city's towers lit by lightning behind, tiny boats in the swell.", lair_light="Storm light, green lightning.", body_short="a skyscraper-tall tentacle-faced sea god",
         lair_short="rising off the harbour pier in a storm",
         fight="a storm-wave naval battle: a squat steel walking machine (Project TOMORROW) wading through the harbour with players at its controls, naval ships firing, the old god's tentacles sweeping boats aside, rain in sheets.",
         fight_short="storm naval battle with Project TOMORROW",
         trophy="a black stone altar on a penthouse terrace and a severed tentacle, thick as a subway car, draped down the outside of the skyscraper from the roof to the street, glistening in the rain.", trophy_short="altar and tentacle down a skyscraper",
         flags="pd-echo: Lovecraft"),
    dict(name="The R-800 (Krane's endoskeleton)", src="C.14 first trophy; XO-19", status="[LOOK PROPOSED]",
         body="a scorched chrome humanoid endoskeleton, naval-sentry armature, crushed central CPU, amber sonar-ring eyes dark",
         sheet_note="Inset of the crushed CPU.",
         short="scorched chrome endoskeleton, naval-sentry armature, crushed CPU, dark amber eyes",
         trophy="the scorched chrome skull, its cast steel face-plate half burned away and its amber lens rings dark, on a black plinth in a small base.", trophy_short="scorched chrome skull on a plinth",
         full="the whole burnt endoskeleton standing in a Medium base.", full_short="whole burnt endoskeleton standing",
         flags="likeness-near-miss: robot skull; source-conflict: XQ-39 head only vs C.14 full body"),
]

UNLISTED = [
    dict(name="The Pylon Moth", src="SB-013 (Tier II); MI-046",
         body="a thirty-foot moth, dusty grey wings with eye-spots, drains power lines, sheds hallucinogenic dust",
         short="30-ft dusty grey moth with eye-spot wings, drains power lines",
         lair="the Pylon Line at night, the moth on a pylon, lights dimming.", lair_light="Electric blue.",
         body_short="a 30-ft moth", lair_short="Pylon Line at night, moth on a pylon",
         fight="the moth diving at headlights on a dark road.", fight_short="moth diving at headlights",
         trophy="the moth's wing mounted on a wall.", trophy_short="moth wing on a wall"),
    dict(name="The Salt Wyrm", src="SB-013 (Tier III); MI-084",
         body="a blind serpent in a crust of salt armour that dissolves in water",
         short="blind serpent in salt armour that dissolves in water",
         lair="the Salt Mine, a cavern of white salt.", lair_light="Lamp light on white walls.",
         body_short="a blind salt-armoured serpent", lair_short="white salt cavern",
         fight="hunters flooding the mine as the salt armour melts.", fight_short="flooding the mine, salt armour melting",
         trophy="the wyrm's skull and a salt-scale vest.", trophy_short="wyrm skull and salt-scale vest"),
    dict(name="The Rougarou", src="SB-013 (Tier II); MI-026",
         body="a wolf-headed bayou man in work clothes on fog nights",
         short="wolf-headed bayou man in work clothes",
         lair="the Sawmill Bayou on a fog night.", lair_light="Fog.", body_short="a wolf-headed bayou man",
         lair_short="Sawmill Bayou on a fog night",
         fight="hunters with a salt circle and a silver gig.", fight_short="salt circle and silver gig",
         trophy="the head and a pelt cloak.", trophy_short="head and pelt cloak", flags="cleared: folklore"),
    dict(name="The Goat-Sucker", src="SB-013 (Tier I); MI-071",
         body="a pack of three spined leaping cryptids in Latin Town's goat pens",
         short="pack of three spined leaping cryptids",
         lair="the arroyo goat pens at night.", lair_light="Moonlight.", body_short="spined cryptids",
         lair_short="arroyo goat pens at night",
         fight="hunters with night vision and a dog.", fight_short="night vision and a dog",
         trophy="a skull and a fang knife.", trophy_short="skull and fang knife", flags="cleared: folklore"),
    dict(name="Big Hairy", src="SB-013 (Tier II); MI-087",
         body="a peaceful sasquatch that throws trees when hunted",
         short="peaceful sasquatch that throws trees when hunted",
         lair="the High Country forest.", lair_light="Misty light.", body_short="a sasquatch",
         lair_short="High Country forest",
         fight="the sasquatch hurling a tree at hunters.", fight_short="hurling a tree at hunters",
         trophy="a plaster footprint cast.", trophy_short="plaster footprint cast", flags="cleared: folklore"),
    dict(name="The Bates Chimera", src="SB-013 (Tier III)",
         body="a dog-cat-robotics hybrid that adapts to the last weapon used",
         short="dog-cat-robotics hybrid that adapts to the last weapon",
         lair="the Bates cleanrooms.", lair_light="Clinical white.", body_short="a dog-cat-robot hybrid",
         lair_short="Bates cleanrooms",
         fight="the chimera adapting mid-fight.", fight_short="chimera adapting mid-fight",
         trophy="the head and chrome spine.", trophy_short="head and chrome spine"),
    dict(name="The Dredge", src="SB-013 (Tier III); MI-073",
         body="a two-hundred-foot eel-thing coiling cranes in the Graving Dock",
         short="200-ft eel-thing coiling cranes",
         lair="the Graving Dock.", lair_light="Floodlights.", body_short="a 200-ft eel-thing",
         lair_short="Graving Dock",
         fight="electrocuting it with a crane cable.", fight_short="electrocuting with crane cable",
         trophy="the jaw.", trophy_short="the jaw"),
]


def build():
    a = part_a()
    SECTIONS[a] = "(a) Regeneration prompts for the seven existing sheets"
    first, brood = part_b()
    SECTIONS[first] = "(b) Rebuilds of Barnacle Davey and the raptor"
    SECTIONS[brood] = "(b) The Brood and the Plague Sensei"
    o = None
    for b in OTHERS:
        sheets = ["creature"]
        if 'lair' in b:
            sheets += ["lair", "fight"]
        sheets += ["trophy"]
        if 'full' in b:
            sheets += ["fullbody"]
        i = boss(b, sheets=tuple(sheets))
        o = o or i
    SECTIONS[o] = "(c) Every other boss"
    u = None
    for b in UNLISTED:
        b.setdefault('status', "[LOOK PROPOSED]")
        i = boss(b)
        u = u or i
    SECTIONS[u] = "(c) The Unlisted (SB-013)"
    for i in REG.items:
        if i['part'] == PART:
            i['text'] = i['text'].replace(" (rebuild)", "")
            i['short'] = i['short'].replace(" (rebuild)", "")


INTRO = """# Part 6: World bosses

All world bosses are Era 2. (a) regenerates the seven existing PNG sheets as they stand, with a note that the four Toads, Barnacle Davey and the raptor fail the likeness test. (b) gives [PROPOSAL] rebuilds of Barnacle Davey and the raptor, and the Brood and the Plague Sensei as individual and group sheets. (c) covers every other boss in C.14 and SB-013's Unlisted: a creature sheet, a lair, a fight, and trophy-mount views (head, and full body where C.14's tiers allow it). XO renames are applied: the Crater Sappers, Mister Merriment, Glass-Eyes, Old Wallace, the Slurry, and the Maelstrom kraken named by kind.
"""


_RICH = {
    "The Pylon Moth": dict(
        body="a thirty-foot moth with dusty grey-brown wings marked by two huge pale eye-spots (its weak points), a furred body crackling faintly where it clings to live lines, a haze of glittering hallucinogenic dust shed with every wingbeat",
        lair="the Pylon Line (MI-046) at night: a row of high-voltage pylons marching across scrubland, the moth spread across one pylon's crossarm, every street light in the valley below dimming as it drinks the current, dust drifting like snow.",
        fight="a dark two-lane road under the pylons: the moth diving at a car's headlights, wings filling the windscreen, hunters in the truck bed behind aiming at the pale eye-spots through the glittering dust.",
        trophy="one great wing pinned flat behind glass across a whole wall, its eye-spot centred like a painting."),
    "The Salt Wyrm": dict(
        body="a blind serpent eighty feet long, its body plated in a crust of white salt crystals like armour, pale pink flesh showing where the crust has cracked, no eyes, a wide flat head that tastes the air",
        lair="the Salt Mine (MI-084): a cathedral-sized white cavern carved from rock salt, old rails and ore carts, the wyrm's coils half buried in a drift of salt, miners' lamps abandoned on the floor.",
        fight="hunters blowing an underground water main so the mine floods, the wyrm thrashing as its salt armour dissolves into milky water, pink flesh exposed.",
        trophy="the wyrm's long blind skull on a slate plinth, a vest woven of its salt scales hung on a stand beside it."),
    "The Rougarou": dict(
        body="a tall bayou man with a wolf's head, grey-brown fur, wearing ordinary work clothes (a soaked plaid shirt, suspenders, rubber boots) as if he still goes to work, yellow eyes",
        lair="the Sawmill Bayou (MI-026) on a fog night: a plank walkway between stilt shacks, a single porch light, the figure standing at the end of the walkway half in fog.",
        fight="a hunter pouring a closed circle of salt on the planks while another braces a silver-tipped frog gig as the wolf-headed man lunges out of the fog.",
        trophy="the wolf head mounted on a cypress plank, a pelt cloak hung beside it."),
    "The Goat-Sucker": dict(
        body="a pack of three lean grey cryptids the size of large dogs, a ridge of quills down the spine, long hind legs built for leaping from roof to roof, big dark eyes, small fanged mouths",
        lair="Latin Town's goat pens on the edge of the arroyo (MI-071) at night: corrugated roofs, a scared herd bunched in a corner, three shapes crouched on the roof ridges.",
        fight="a hunter with night-vision goggles and a tracking dog straining on a leash as the three cryptids leap across the corrugated roofs above.",
        trophy="a cryptid skull on a small plaque with a knife made from one fang laid beneath it."),
    "Big Hairy": dict(
        body="a nine-foot sasquatch, shaggy dark-auburn hair, a calm, almost human face, huge flat feet; peaceful until hunted",
        lair="the High Country (MI-087): a misty fir forest above a lake at dawn, the sasquatch sitting on a boulder watching the water.",
        fight="the sasquatch tearing a young fir out of the ground and hurling it end over end at a line of hunters' trucks.",
        trophy="a plaster cast of one huge footprint mounted on a wall; a full-body mount only if taken alive and it dies of age (noted, not drawn)."),
    "The Bates Chimera": dict(
        body="a hybrid of a large dog and a big cat built over a chrome robotic spine and joints, patchy fur over surgical seams, the chrome showing at the shoulders; it adapts its hide to the last weapon used against it",
        lair="the Bates Chemicals cleanrooms: white corridors with airlock doors, smashed glass, the chimera prowling past a row of empty incubation tanks.",
        fight="hunters switching weapons mid-fight, the chimera's hide visibly hardening in plates where the last bullets struck.",
        trophy="the chimera's head on a white plinth, its chrome spine displayed in a long glass case beneath."),
    "The Dredge": dict(
        body="a two-hundred-foot eel-like thing, slick black-green skin, a ring of gill slits, a lamprey-like jaw of hooked teeth",
        lair="the Graving Dock (MI-073) at night: a drained dry dock under floodlights, the creature's coils wrapped round two dockside cranes, water still pouring off it.",
        fight="crews swinging a live crane cable into the flooded dock, sparks arcing along the creature's wet body.",
        trophy="the great hooked jaw mounted open across a wall like a gate."),
}
for _u in UNLISTED:
    _u.update(_RICH.get(_u['name'], {}))
