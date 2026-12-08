from sheets import turnaround, expressions, outfits, keyart
from common import REG, tail, ORIGINAL
from sheets import short

PART = "02_antagonists.md"

THAYER = dict(
    name='Conrad Thayer, "the Teller"',
    src="DOS-01 (card not readable here); passdown 4.1, 5.2; helper notes cite DOS-01 Look (no rings, no watch)",
    era="1", status="[LOOK PROPOSED]",
    body=("a 74-year-old banker, the only real crime lord in Fortuna Bay, small and spare and very upright, "
          "thin silver hair combed straight back, a soft-spoken old face with fine wrinkles, pale blue patient "
          "eyes behind plain rimless spectacles, liver spots on the backs of clean hands, a man who has never "
          "held a gun and does not need to"),
    face=("a 74-year-old banker with thin silver hair combed straight back, a fine-wrinkled soft face, pale blue "
          "eyes behind plain rimless spectacles, and a quiet, attentive mouth"),
    wear=("a charcoal three-piece suit in plain worsted, a white shirt, a dark navy tie, a plain gold pen in the "
          "breast pocket, black lace-up shoes, no rings and no watch"),
    short=("74, small and upright, silver hair combed back, rimless spectacles, charcoal three-piece suit, "
           "navy tie, gold pen, no rings, no watch, a kind banker's face"),
    short_face="74, silver hair, rimless spectacles, kind patient face",
    expr=[
        "the teller's patience: a small polite smile, head tilted as if a customer is counting out coins",
        "the unbanked sector: gentle amusement, eyes creased, about to say something mild",
        "the number: eyes lowered to an unseen page, lips slightly pursed, perfectly precise",
        "the offer: leaning in, warm, almost fatherly, one eyebrow lifted",
        "the threat with no weapon: the same kind face, a little closer, the smile gone and nothing else changed",
        "the last word: serene and bright-eyed, the face of a man who has already won by losing",
    ],
    outfits=[
        "the bank: the charcoal three-piece suit, navy tie, gold pen, no jewellery",
        "the dock at dawn: a long camel overcoat over the suit, a grey scarf, a black umbrella furled, waiting",
        "the deck of his yacht: a navy double-breasted blazer, white shirt open at the neck, grey trousers, deck shoes",
        "the leadership retreat: a cream linen suit, pale blue shirt, no tie, a leather folio under one arm",
    ],
    short_outfits="charcoal three-piece; camel overcoat at the dock; navy blazer on the yacht deck; cream linen at the retreat",
)

KRANE = dict(
    name='Viktor "the Regulator" Krane',
    src="DOS-02 (card not readable here); passdown 4.1, 4.4, 5.2; GDD 10.2",
    era="1", status="[LOOK PROPOSED]",
    body=("the Bond's auditor, a man who looks about fifty-five and has looked it for twenty years, medium height "
          "and exact posture, iron-grey hair cut short and parted as if with a rule, a smooth unlined face with "
          "a long straight nose and pale grey eyes that rarely blink, no breath in the cold, perfectly still "
          "when not moving"),
    face=("a man who looks about fifty-five with iron-grey hair parted as if with a rule, a smooth unlined face, "
          "a long straight nose and pale grey eyes that rarely blink"),
    wear=("a plain grey suit, white shirt, grey tie, grey kid gloves, black shoes, everything new-looking and "
          "nothing personal"),
    short=("grey suit, grey tie, grey kid gloves, iron-grey hair parted by a rule, smooth unlined face, pale "
           "grey eyes, unnaturally still"),
    short_face="ageless unlined face, ruled parting, pale unblinking eyes",
    expr=[
        "the audit: complete neutrality, eyes level",
        "hearing an oath: the same face, head turned two degrees toward the speaker",
        "the forfeit called: the same face, eyelids lowered a fraction",
        "a lie detected: the same face, eyes fixed and unblinking",
        "the sealed envelope: the same face, glancing down",
        "the table is in session: the same face, chin raised a fraction; the six are almost identical, which is the point",
    ],
    outfits=[
        "the grey suit, grey tie and grey kid gloves",
        "a winter audit: a grey overcoat and a grey felt hat over the same suit, gloves on",
        "at the count-room glass: the suit, a sealed envelope held flat against the chest",
        "two of him side by side in the same grey suit, the same height, the same parting, standing at opposite ends of the sheet",
    ],
    short_outfits="grey suit and kid gloves; grey overcoat and felt hat; sealed envelope at the chest; two identical men",
    flags="era-turn",
)

BRIGHTWELL = dict(
    name="Mayor Brightwell",
    src="DOS-03 (card not readable here); passdown 4.4, 5.2; DOS-64 draft (Acting Chief Quarles at her shoulder)",
    era="1", status="[LOOK PROPOSED]",
    body=("the fictional mayor of Fortuna Bay, a woman in her mid-fifties eighteen months from an election she is "
          "losing, an original face with a broad camera-ready smile, ash-blonde hair in a lacquered chin-length "
          "bob, sharp blue eyes that check the room for cameras, a trim build held very straight behind a "
          "lectern"),
    face=("a woman in her mid-fifties with an original face, a lacquered ash-blonde chin-length bob, a broad "
          "camera-ready smile and sharp blue eyes"),
    wear=("a civic-blue tailored skirt suit, a cream silk blouse, low navy heels, and a gold lapel pin of an "
          "invented city seal (a coin with three waves across it)"),
    short=("mid-50s woman, original face, lacquered ash-blonde bob, civic-blue skirt suit, gold coin-and-waves "
           "lapel pin, camera-ready smile"),
    short_face="mid-50s, lacquered blonde bob, camera smile, blue eyes",
    expr=[
        "press-conference concern: brows drawn together, lips pressed, nodding slightly",
        "the rename: a bright presenter's smile, one hand open toward something unseen beside her",
        "blame: eyebrows up, a small disappointed shake of the head, chin turned toward someone off camera",
        "the poll: the smile frozen in place while the eyes drop to something below frame",
        "Clean Bay: grave and resolute, jaw set, eyes on the far horizon",
        "off camera: flat, bored contempt, the smile switched off",
    ],
    outfits=[
        "the podium: the civic-blue skirt suit, cream blouse, gold seal pin",
        "the emergency order: a navy trouser suit, a city emergency windbreaker over it, sleeves pushed up for the cameras",
        "the deck of the yacht: a white tailored coat over the suit, sunglasses pushed up, the pin moved to the coat",
        "the ribbon-cutting: a red suit, oversized ceremonial scissors in one hand",
    ],
    short_outfits="civic-blue skirt suit; navy suit with emergency windbreaker; white coat on the yacht; red suit with giant scissors",
    flags="real-person-parody-check",
)

VANCE = dict(
    name="Evie Vance",
    src="DOS-04 (card not readable here); passdown 4.3, 4.4, 5.2",
    era="1", status="[LOOK PROPOSED]",
    body=("an ice-cold New Downtown laundering attorney of about forty, tall and narrow, pale skin, platinum-"
          "blonde hair cut in a hard straight bob at the jaw, pale grey eyes, no laughter lines, a still, "
          "economical way of standing as if she bills for movement"),
    face=("a woman of about forty with a platinum-blonde jaw-length bob, pale skin, pale grey eyes and a face "
          "with no laughter lines"),
    wear=("a black Maison Vellacourt trouser suit with sharp shoulders and a nipped waist (one red stitch at the "
          "lapel, the house's mark), a white silk shell, black pointed pumps, a slim steel watch, a black "
          "document case"),
    short=("about 40, tall, platinum jaw-length bob, pale grey eyes, black Vellacourt trouser suit with one red "
           "stitch, black document case"),
    short_face="about 40, platinum bob, pale grey eyes, no smile lines",
    expr=[
        "the cold read: eyes half lidded, measuring the man in front of her",
        "the price: a very small closed smile, one eyebrow up",
        "the sell: open and warm for exactly one second, entirely performed",
        "the double-cross: a level, unbothered look straight down the lens",
        "her own name: tired for once, eyes on a document, jaw tight",
        "contempt: lip barely lifted, chin down",
    ],
    outfits=[
        "the office: the black Vellacourt trouser suit, white shell, steel watch",
        "court: a charcoal skirt suit, hair pinned back, a thin file under her arm",
        "the condemned casino boat: a long camel coat over black, leather gloves, sunglasses at night",
        "the sale: a dark belted raincoat, black gloves, a burner phone held loosely",
    ],
    short_outfits="black Vellacourt suit; charcoal court suit; camel coat and gloves; dark belted raincoat with burner phone",
)

BATES = dict(
    name="Gill Bates",
    src="DOS-05 (card not readable here); passdown 5.2, 3.4; GDD p13 to p14 (pastel sweater vests)",
    era="1", status="[LOOK PROPOSED]",
    body=("a fictional pastel-vested trillionaire of Bates Chemicals & Pharmaceuticals, a man in his late "
          "sixties with an entirely original face and body: tall and soft-bodied with long arms, a shaved head "
          "deeply tanned under grow lamps, a short neat white goatee, very white even teeth, pale blue eyes and "
          "no glasses, the bright, sincere expression of a man who believes his own keynote"),
    face=("a man in his late sixties with an original face, a shaved tanned head, a short white goatee, very "
          "white even teeth, pale blue eyes and no glasses"),
    wear=("a mint-green knitted sweater vest over an open-collared white shirt, pleated khaki trousers, white "
          "orthopaedic sneakers, a plain lanyard with a blank pass"),
    short=("late 60s, original face, tall and soft, shaved tanned head, short white goatee, white teeth, no "
           "glasses, mint sweater vest over white shirt, khakis, white orthopaedic sneakers"),
    short_face="late 60s, shaved tanned head, white goatee, beaming",
    expr=[
        "the keynote beam: an enormous sincere smile, eyes shining",
        "the fifteen per cent: a small private smile, eyes calculating",
        "terms of service: an earnest head tilt, eyebrows raised in gentle concern",
        "the scouts: visibly sweating, smile stuck, eyes darting sideways",
        "sealed in the Terrarium: a paranoid glance over his shoulder, lips pressed",
        "hurt feelings: petulant, lower lip out, arms crossed at the edge of frame",
    ],
    outfits=[
        "the keynote: the mint sweater vest, white shirt, khakis, a thin headset microphone",
        "the Terrarium: a lilac sweater vest, sleeves of the shirt rolled, gardening gloves, a pruning knife in a holster",
        "the foundation gala: a powder-blue sweater vest under a cream dinner jacket, no tie",
        "the lockdown: a butter-yellow sweater vest over a grey thermal, a fleece blanket around his shoulders",
    ],
    short_outfits="mint vest keynote with headset mic; lilac vest gardening in the Terrarium; powder-blue vest under a dinner jacket; yellow vest and blanket",
    flags="real-person-parody-check",
)

AMBROSE = dict(
    name="Ambrose",
    src="DOS-10 (card not readable here); passdown 4.1, 5.2; DOS-60 draft (navy and plain, no rings, from DOS-10's Look)",
    era="1", status="[LOOK PROPOSED]",
    body=("Dulce's former right hand, now head of the Cártel del Eclipse, a heavy, slow-moving man in his sixties "
          "with a round calm face, close-cut white hair, a neat white moustache, half-lidded brown eyes, and big "
          "clean hands usually folded, a logistics man who has done every one of his murders on paper"),
    face=("a heavy man in his sixties with a round calm face, close-cut white hair, a neat white moustache and "
          "half-lidded brown eyes"),
    wear=("a plain navy suit, white shirt, plain navy tie, black shoes, no rings, no watch, nothing anyone could "
          "describe afterwards; a folded mass card in the breast pocket"),
    short=("60s, heavy and calm, close-cut white hair, white moustache, half-lidded eyes, plain navy suit and "
           "tie, no rings, a mass card in the breast pocket"),
    short_face="60s, round calm face, white moustache, half-lidded eyes",
    expr=[
        "polite: a small courteous smile, head inclined",
        "the filing: eyes lowered, pen poised, no feeling at all",
        "the mass: solemn, eyes closed, hands folded",
        "the schedule: a faint frown of calculation, eyes to one side",
        "Dulce at the door: absolute stillness, the smile held one beat too long",
        "on paper: blank and pleasant while saying something terrible",
    ],
    outfits=[
        "the desk on the Marina: the plain navy suit and tie",
        "the truck stop at four in the morning: a navy cardigan over a white shirt, the tie loosened, reading the schedule",
        "the cathedral: a black suit, black tie, the mass card in his hand",
        "the vault deck: a navy overcoat over the suit, a plain black umbrella",
    ],
    short_outfits="navy suit at the Marina desk; navy cardigan at the truck stop; black suit at the cathedral; navy overcoat on the vault deck",
)

KEYS = {
    THAYER['name']: dict(
        scene=("Setting: the banking hall of First Fortuna Trust's head office in New Downtown, white marble, a long "
               "row of brass teller windows, the queue ropes empty. He stands alone behind one teller's window, "
               "hands resting flat on the marble counter, looking through the glass at the viewer."),
        light="Time: 8:59 am, a minute before opening; cold daylight through tall windows, his face lit softly from below by the counter.",
        short="alone behind a brass teller window in a white-marble banking hall at 8:59 am, hands flat on the counter",
    ),
    KRANE['name']: dict(
        scene=("Setting: a back corridor of the Rigged Palazzo casino, plain cream walls, a single steel door. He "
               "stands in the middle of the corridor holding a sealed envelope, while far behind him, at the "
               "corridor's end, a second man in the identical grey suit stands in exactly the same pose, slightly "
               "out of focus."),
        light="Time: 3:10 am; flat fluorescent light, no shadows to speak of, his face unreadable.",
        short="Palazzo back corridor at 3:10 am, holding a sealed envelope, an identical grey-suited man far behind him",
    ),
    BRIGHTWELL['name']: dict(
        scene=("Setting: a press podium on the deck of a carrier-sized white yacht at sea, a row of microphones "
               "without logos, the city skyline small on the horizon, an elderly man in a charcoal suit standing "
               "a step behind her out of focus."),
        light="Time: 10:00 am; hard bright sea light, flashes from cameras off frame, wind in her lacquered hair not moving it.",
        short="podium on a carrier-sized yacht at 10 am announcing Clean Bay, city skyline small behind, camera flashes",
    ),
    VANCE['name']: dict(
        scene=("Setting: the lobby of a white-marble supertower in New Downtown, a black glass wall behind her "
               "reflecting her twice. She stands with her document case, turning her head toward the viewer."),
        light="Time: 11:40 pm; cool lobby downlights, the city's lights in the black glass, her face half in shadow.",
        short="New Downtown marble tower lobby at 11:40 pm, black glass reflecting her twice, document case in hand",
    ),
    BATES['name']: dict(
        scene=("Setting: inside the Terrarium, his sealed glass biodome on the Billionaire Cliffs, lush tropical "
               "planting, misting nozzles, a hexagonal glass roof with the sea beyond. He stands on a garden path "
               "with his arms wide like a host on stage."),
        light="Time: noon; bright diffused sun through the glass, mist catching the light, his tan glowing.",
        short="inside the Terrarium biodome on the Cliffs at noon, arms wide among misted tropical plants",
    ),
    AMBROSE['name']: dict(
        wear="a navy cardigan over a white shirt, loosened plain navy tie, no rings",
        scene=("Setting: a truck stop off the Beltway, a long counter with stools, his drivers eating at a table "
               "behind him out of focus. He sits alone at the counter with a coffee and a folded schedule, turning "
               "his calm face toward the viewer."),
        light="Time: 4:00 am; warm counter lamps, blue night through the window, headlights passing.",
        short="alone at a Beltway truck-stop counter at 4 am with coffee and a schedule, drivers blurred behind",
    ),
}


def krane_extras():
    era1 = tail("keyart", "1")
    t = ("Key art, the first glimpse of Viktor \"the Regulator\" Krane, never seen plainly: the count room of "
         "the Rigged Palazzo seen from the table side, a wall of heavy smoked glass, and behind it only the "
         "outline of a man in a grey suit standing perfectly still, his face lost in reflection and shadow, "
         "one grey-gloved hand holding a sealed envelope flat against the glass. In the foreground, out of "
         "focus, money straps on a green counting table and a nervous clerk's hands. Time: 2:00 am; hard light "
         "on the table, darkness beyond the glass. " + ORIGINAL + " " + era1)
    REG.add(PART, KRANE['name'], "First-glimpse key art (obscured)", KRANE['src'] + "; passdown 5.2 (never seen plainly before the vault deck)",
            "1", "[LOOK PROPOSED]", t,
            short("Krane first glimpse: a grey-suited silhouette behind the Palazzo count room's smoked glass, "
                  "face lost in reflection, gloved hand pressing a sealed envelope to the glass, money on the table", "keyart"))
    t = ("Key art, the turn on the vault deck of the MY Good Standing: a long steel-and-teak deck lined with "
         "watertight doors, and out of every door steps the same man, Viktor \"the Regulator\" Krane, the same "
         "grey suit, grey tie and grey kid gloves, the same parted iron-grey hair and smooth unlined face, a "
         "dozen of him in perfect step, none of them breathing; in the foreground, backs to the viewer, armed "
         "men and women lowering their weapons in disbelief. The only ungrounded moment of the story: nothing "
         "in it glows, nothing is mechanical yet, it is uncanny only because they are identical. Time: night; "
         "cold vault lighting from above, wet deck. " + ORIGINAL + " " + tail("keyart", "2"))
    REG.add(PART, KRANE['name'], "Vault-deck key art (the turn)", KRANE['src'] + "; passdown 4.4 (Crime Doesn't Pay, Part 1)",
            "1 (the turn)", "[LOOK PROPOSED]", t,
            short("Krane, the turn: a dozen identical grey-suited Kranes stepping in step from every watertight door "
                  "of a yacht's vault deck, armed fighters lowering guns in the foreground, cold light, nothing glowing", "keyart"),
            "era-turn")
    t = ("Key art, the last boss: at the archive's last door on Stein Island, the Krane who fled with Thayer stands "
         "in a corridor of steel filing cabinets after an explosion, his grey suit and the dead auditor's face "
         "burning away in curls of flame to show the machine beneath: an original armature built from a naval "
         "defence contractor's sentry hardware, gunmetal and scorched chrome, ribbed like a ship's gun director, "
         "a cast steel face-plate where the skin was, two amber sonar-ring lenses for eyes (not red), one "
         "grey kid glove still on its steel hand. Low camera, smoke, paper ash in the air. Time: before dawn; "
         "firelight and emergency lamps. An original robot design, not the likeness of any existing film robot. "
         + tail("keyart", "2"))
    REG.add(PART, KRANE['name'], "Archive-door key art (the machine)", KRANE['src'] + "; passdown 4.4 (Part 2), D-82; GDD 10.2, C.14 (R-800 kept by ruling, XO-19)",
            "1 (the turn)", "[LOOK PROPOSED]", t,
            short("Krane, the machine: at Stein Island's archive door his grey suit and face burn away to an original "
                  "naval-sentry armature, gunmetal and scorched chrome, amber sonar-ring eyes, one grey glove left, "
                  "paper ash", "keyart"),
            "era-turn; likeness-near-miss")


def build():
    for c in (THAYER, KRANE, BRIGHTWELL, VANCE, BATES, AMBROSE):
        turnaround(PART, c)
        expressions(PART, c)
        outfits(PART, c)
        keyart(PART, c, KEYS[c['name']])
        if c is KRANE:
            krane_extras()


INTRO = """# Part 2: The antagonists

Conrad Thayer, Viktor "the Regulator" Krane, Mayor Brightwell, Evie Vance, Gill Bates and Ambrose: four prompts each (turnaround, expression sheet, outfit sheet, key-art portrait). Krane, who is "never seen plainly before the vault deck", also gets an obscured first-glimpse prompt, plus the two moments of the turn (the vault deck and the archive door), which are the only Era 1 images allowed to show anything ungrounded and are flagged.

**Route for look details.** The Gate 6 dossier cards were not readable here, so looks are [LOOK PROPOSED], built on passdown 4 and 5. Canon fragments used: Thayer "no rings, no watch" (DOS-01, cited in the group 4 helper notes); Ambrose "navy and plain, no rings, nothing anyone could describe" (DOS-10, cited in the DOS-60 draft); Krane's grey suit (passdown 4.4); Gill Bates's pastel sweater vests (GDD).

**Parodies.** Gill Bates and Mayor Brightwell are fictional parodies: each prompt describes an original face and body and asks for no likeness. Gill Bates is never placed on Stein Island; his key art is in the Terrarium on the Billionaire Cliffs.

**Krane in Era 1.** His turnaround, expressions and outfits show only the man: nothing mechanical is visible. Two of him in one picture is the only hint.
"""
