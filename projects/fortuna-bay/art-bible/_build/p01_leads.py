from sheets import turnaround, expressions, outfits, action, keyart

PART = "01_leads.md"

DULCE = dict(
    name="Dulce",
    src="DOS-06 (card not readable here); passdown 4.2, 5.1; D-64, D-72; dulce_character_sheet.png",
    era="1", status="[LOOK PROPOSED]",
    body=("a 58-year-old deposed cartel king just out of nineteen years in prison, lean and upright, "
          "olive skin weathered by the yard, long black hair streaked with grey and swept back past his "
          "collar, a thin dark moustache and a narrow goatee going grey, smoke-grey aviator sunglasses, "
          "dark patient eyes, the posture of a host who owns the room (keeping the concept of the earlier "
          "Dulce sheet, aged to 58)"),
    face=("a 58-year-old former cartel king with olive weathered skin, long black hair streaked grey and "
          "swept back, a thin moustache and grey-flecked goatee, deep-set dark eyes, smoke-grey aviator "
          "sunglasses pushed up into his hair so the eyes read"),
    wear=("the white silk suit he was arrested in nineteen years ago, slightly yellowed at the seams and "
          "loose on him now, an open-collared white silk shirt, white loafers, a small red silk pocket "
          "square, no rings and no watch"),
    short=("58, long grey-streaked black hair, moustache and goatee, aviators, white silk suit yellowed "
           "with age, red pocket square, no rings, no watch"),
    short_face="58, grey-streaked long hair, goatee, aviators pushed up",
    expr=[
        "the host's welcome: a warm, courteous half-smile, head inclined, eyes kind",
        "devotion: eyes closed, lips touching a small gold saint's medallion held between two fingers",
        "unhurried listening: chin lowered, one eyebrow slightly raised, utterly patient",
        "the small offence: the smile still in place but one eye narrowing and the jaw set, the moment before",
        "psychopath in all the right ways: a calm, pleasant smile while the eyes have gone completely flat",
        "Paloma: unguarded grief, mouth closed, eyes wet but not crying, looking at something just out of frame",
    ],
    outfits=[
        "walking off the prison ferry: the 19-year-old white silk suit, yellowed and loose, open white silk shirt, white loafers, no jewellery at all",
        "the guest in his own hotel: the same suit pressed sharp by a night manager, a borrowed white towel over one shoulder, bare wrists",
        "the white-glove dealer: a Casa Solano Guayabera Blanca (a pleated white linen shirt cut so a pistol under it does not print), cream linen trousers, cream-and-tan two-tone shoes, a Panama hat",
        "the kingpin returned: a double-breasted ivory velvet dinner jacket from Maison Vellacourt's Velvet Twelve (a single red stitch at the lapel), black silk shirt open at the neck, a gold saint's medallion on a fine chain, an Aubertin & Fils gold dress watch",
        "the licensed man: a cream linen three-piece suit by Sartoria Corvaglia, soft Neapolitan shoulders, a grey silk tie, the aviators, and the red pocket square kept from the arrest suit",
    ],
    short_outfits=("ferry walk-off in yellowed white silk; pressed suit in his own hotel; Casa Solano white "
                   "guayabera and Panama; ivory velvet Vellacourt dinner jacket, gold medallion and watch; "
                   "cream Corvaglia three-piece"),
    actions=[
        "stepping out of a splintering wooden shipping crate on a dock, one loafer on the broken boards, cigar still lit",
        "drawing a pistol from under the guayabera in one unhurried movement, the other hand raised as if to calm the room",
        "drifting a car in his own mansion driveway for the first time at 58, both hands gripping the wheel, laughing, hair flying",
        "seated on a hotel suite's armchair, leaning forward to place a gold medallion on a dead man's chest, gun resting on his knee",
    ],
    short_actions=("bursting from a dock crate with lit cigar; unhurried draw from under a guayabera; laughing "
                   "while drifting in his own driveway; placing a medallion on a dead man, gun on knee"),
    flags="likeness-near-miss",
)

CNOTE = dict(
    name='Cedric "C-Note" Banks',
    src="DOS-07 (card not readable here); passdown 4.2, 5.1; D-19, D-20",
    era="1", status="[LOOK PROPOSED]",
    body=("a Black man of about fifty, a platinum-selling rapper in the nineties, tall and heavy through the "
          "chest and shoulders, close-cropped salt-and-pepper hair with a sharp hairline, a trimmed grey-flecked "
          "beard, heavy brows, a single gold cap on his left canine, a faded nineties tattoo of a winged banknote "
          "on his right forearm, the deadpan, furious face of a proud man giving orders nobody obeys"),
    face=("a Black man of about fifty with close-cropped salt-and-pepper hair, a trimmed grey-flecked beard, "
          "heavy brows, a single gold-capped left canine, and a proud, heavy-lidded deadpan face"),
    wear=("a vintage 1996 satin tour jacket in black and gold (no lettering, just a gold stripe), a white "
          "heavyweight tee, dark selvedge jeans, Updraft Inflator Hi high-tops from 1991 kept spotless, one "
          "gold rope chain and a pager clipped to his belt"),
    short=("about 50, tall and heavy, salt-and-pepper crop, grey-flecked beard, gold canine cap, winged "
           "banknote tattoo, black-and-gold 1996 satin tour jacket, gold rope chain, pager on belt"),
    short_face="about 50, crop, grey-flecked beard, gold canine, deadpan",
    expr=[
        "deadpan: flat stare straight down the lens, mouth closed, unimpressed by everything",
        "the order: chin up, one finger raised mid-sentence, the face of a man who expects to be obeyed",
        "mumble-rap contempt: lip curled, eyes half shut, head turned away as if from a bad smell",
        "pride: a slow, closed-mouth smile that shows only the gold canine, eyes on a crowd",
        "fury held in: nostrils flared, jaw clenched, a vein at the temple, completely still",
        "Mani in the front row: the hard face broken open, eyes glassy, a disbelieving half-laugh",
    ],
    outfits=[
        "broke at home: the 1996 satin tour jacket over a stretched white tee, grey sweatpants, house slides, the pager",
        "the studio: a BLOCKSMITH Tuyere Hoodie in heavyweight black with gold aglets, black jeans, Updraft Inflator Hi high-tops",
        "the sit-down with the Sovereign Crown: a charcoal double-breasted suit from Sartoria Corvaglia, black roll-neck, the gold rope chain over it, polished black shoes",
        "the comeback stage: a long black leather coat over a gold silk shirt, dark trousers, the gold chain, a black wide-brim hat",
        "the memorial tour merch guy: a plain grey tour hoodie, a low cap pulled down, work gloves, a cash apron with zip pockets",
    ],
    short_outfits=("satin tour jacket and slides; black BLOCKSMITH hoodie; charcoal Corvaglia double-breasted "
                   "with chain; long black leather coat and gold silk stage look; grey merch-guy hoodie and cap"),
    actions=[
        "on a block-party stage, one foot on the monitor, mic held low, other hand pointing into the crowd",
        "kicking open a studio door with a pistol held sideways at his hip, still deadpan",
        "in a moving van at night, half turned in the passenger seat, gun drawn on the two men beside him, mouth open mid-sentence",
        "counting a cash box at a venue back door with two fingers, eyes up on the corridor",
    ],
    short_actions=("block-party mic pose pointing at crowd; kicking a studio door, pistol at hip; in a speeding van "
                   "with gun drawn, mid-sentence; counting a cash box at a back door"),
)

RYO = dict(
    name="Ryo Takeda",
    src="DOS-08 (card not readable here); passdown 4.2, 5.1; D-22, D-23, D-25, D-26; DOS-69 cites DOS-08 Look (ring on a cord)",
    era="1", status="[LOOK PROPOSED]",
    body=("a Japanese man in his early thirties, the best getaway driver in the city, lean and wiry with long "
          "forearms, a narrow, composed face, black hair cut short at the sides and left longer on top, pushed "
          "back with his fingers, light stubble, calm watchful eyes, a pale burn scar across the back of his "
          "right hand, and one plain gold ring worn on a cord round his neck, a gift kept off his driving hand"),
    face=("a Japanese man in his early thirties with a narrow composed face, black hair short at the sides and "
          "longer on top, light stubble, calm dark eyes, a plain gold ring on a cord at his throat"),
    wear=("a COLD SHOULDER pit jacket in faded charcoal with plain stitched patches of colour and no lettering, "
          "a grey tee, Nagare-Ya 0-62 raw indigo selvedge jeans faded at the thighs from driving, thin "
          "unlined leather driving gloves, low black Kiri runners from Kazekiri"),
    short=("early 30s, lean, short-sided black hair pushed back, stubble, gold ring on a cord, burn scar on "
           "right hand, charcoal racing jacket with blank patches, raw indigo jeans, leather driving gloves"),
    short_face="early 30s, hair pushed back, stubble, ring on a cord",
    expr=[
        "the drive: a calm, inward focus, eyes fixed far ahead, face completely relaxed",
        "after the win: drunk, loose grin, hair fallen forward, eyes bright",
        "the hairpin: a split-second decision, eyes widening, lips pressed thin",
        "the payphone: guilt, eyes down and away, receiver at his ear, jaw working",
        "refusal: head level, eyes steady and cold, a man who will not do what he has been told",
        "the oath: kneeling composure, head bowed, eyes open, utterly controlled",
    ],
    outfits=[
        "race night on the mountain road: the charcoal pit jacket, grey tee, raw indigo jeans, driving gloves, Kiri runners",
        "Pops's garage: navy mechanic's coveralls tied at the waist by the sleeves, a white tank top, oil on the forearms, the ring on its cord",
        "the payphone at dawn: the jacket collar up, a hooded grey sweatshirt underneath, hands bare",
        "the clan's witness: a plain off-the-peg black suit slightly short in the sleeve, black tie, white shirt, hair combed flat, kneeling posture",
        "the heist driver: a black hooded softshell, black jeans, thin black gloves, a cheap black cap",
    ],
    short_outfits=("race-night pit jacket and raw jeans; coveralls tied at waist and tank top; hood up at a "
                   "dawn payphone; plain black suit and tie for the clan oath; all-black heist driver"),
    actions=[
        "seated in a bucket seat, one hand at twelve o'clock, the other on the handbrake, body leaning into a drift",
        "sprinting across a car park and sliding over a car bonnet toward an open driver's door",
        "under a jacked-up car on a creeper, only legs and one arm visible, reaching for a wrench",
        "standing at a roadside payphone at night, forehead against the glass, receiver held away from his ear",
    ],
    short_actions=("mid-drift in a bucket seat on the handbrake; bonnet slide to a driver's door; under a car "
                   "on a creeper; forehead to a payphone's glass at night"),
    turn_note="He stands like a man who would rather be sitting in a car.",
)

KEY = {
    "Dulce": dict(
        scene=("Setting: a canal-side plaza in Latin Town, pastel villas with red clay roofs and wrought-iron "
               "balconies behind him, a narrow canal with a moored launch, bougainvillea on the walls. He stands "
               "at the canal rail, one hand resting on it, the other holding an unlit cigar, looking straight at "
               "the viewer."),
        light="Time: 6:40 pm, golden hour; low warm sun raking from the left, long shadows, the white suit glowing amber.",
        short="Latin Town canal plaza at golden hour, pastel villas, white silk suit glowing amber, unlit cigar, gaze to camera",
    ),
    'Cedric "C-Note" Banks': dict(
        wear=("the black leather coat over a gold silk shirt, the gold rope chain, Updraft Inflator Hi high-tops"),
        scene=("Setting: the Gold Cage, a caged streetball court in the Hood, brick housing towers behind it, "
               "purple and gold paint on the corner stoops, a small crowd silhouetted at the fence. He stands at "
               "centre court holding a cordless microphone at his side, chin up."),
        light="Time: 11:15 pm; sodium streetlights and one hard white floodlight from behind, haze in the air.",
        short="the Gold Cage court in the Hood at 11 pm, brick towers, purple and gold stoops, leather coat, mic at side",
    ),
    "Ryo Takeda": dict(
        scene=("Setting: a narrow garage street in Little Okinawa on the bluff, roll-up shutters, a hand-painted "
               "shop curtain without characters, the sea and the mountain road's switchbacks faint behind. He "
               "leans against the open driver's door of a battered tuned coupe (an original design), arms "
               "folded, the ring on its cord catching the light."),
        light="Time: 4:50 am, blue hour before dawn; cold cyan sky, one warm work lamp from inside the garage.",
        short="Little Okinawa garage street on the bluff at 4:50 am blue hour, leaning on a coupe's door, arms folded",
    ),
}


def build():
    for c in (DULCE, CNOTE, RYO):
        turnaround(PART, c)
        expressions(PART, c)
        outfits(PART, c)
        action(PART, c)
        keyart(PART, c, KEY[c['name']])


INTRO = """# Part 1: The leads

Dulce, Cedric "C-Note" Banks and Ryo Takeda, five prompts each: turnaround, expression sheet, outfit sheet (Era 1 chapter looks), action-pose sheet and a key-art portrait in his home district.

**Route for look details.** The canonical Gate 7 dossier cards were not readable from this session (the Claude Doc was not shared with it), so every visual detail beyond the passdown, the gate 10 drafts' citations and the existing Dulce sheet is marked **[LOOK PROPOSED]** and listed in `09_director_review.md`. Canon fragments used: Dulce's white silk suit he was arrested in, "no rings, no watch" (cited from DOS-06 in the group 4 helper notes), and the earlier sheet's concept (long hair, aviators, moustache and goatee, red pocket square, D-64); Ryo's "one ring on a cord ... a gift kept off a driving hand" (DOS-08, cited in DOS-69).

Clothes come from the fictional houses and labels only (SB-034 to SB-036): Maison Vellacourt, Sartoria Corvaglia, Casa Solano, Nagare-Ya, BLOCKSMITH, COLD SHOULDER, Updraft Athletic, Kazekiri, Aubertin & Fils.
"""
