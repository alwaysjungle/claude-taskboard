from lib import Part
from brands import HOUSES as H, LABELS as L, SHOEMAKERS as S, WATCHMAKERS as W

# (group, maker, item, era, status, source, scene)
SCENES = [
 # Flagships
 ("Flagships", "Maison Vellacourt", "Flagship salon on a glass arcade's top floor", "1+2", "C", "SB-034",
  f"Key art of the Maison Vellacourt flagship salon on the top floor of a living glass shopping arcade: black velvet walls, a vaulted glass roof with night sky above, a single runway of black lacquer down the middle, twelve dinner jackets on twelve headless forms in the year's twelve velvet colours, a private fitting room behind a heavy red-stitched curtain, a doorman in black. House emblem ({H['Maison Vellacourt']['emblem']}) in silver on the fitting-room curtain only"),
 ("Flagships", "Maison Vellacourt", "Neon-strip salon", "1+2", "C", "SB-034",
  "Key art of Maison Vellacourt's second salon on a neon casino strip: a small jewel-box room of black velvet banquettes and mirrored walls, showgirl feather costumes from 1958 preserved in glass cases, an after-hours private sale under way with a few adult clients in evening wear seen from behind, red light from the strip leaking under the door. The house needle emblem in silver above a mirror"),
 ("Flagships", "Ossian Grey", "Docks shopfront with the original counter", "1+2", "C", "SB-034",
  f"Key art inside Ossian Grey's original 1880s outfitter's shop: a long scarred oak counter worn hollow by a century of elbows, brass scales, wooden drawers to the ceiling, waxed storm coats on iron hooks, oilskin-yellow coats glowing under a storm lantern, rain on the small-paned window. The house emblem ({H['Ossian Grey']['emblem']}) cast in brass on the counter front"),
 ("Flagships", "Sartoria Corvaglia", "Gianna's floor", "1+2", "C", "SB-034",
  f"Key art of the upper floor of Sartoria Corvaglia, run by the elder twin: an airy tailoring room over a café, bolts of chalk stripe and linen on shelves, a cutting table with paper patterns and chalk, a three-way mirror, a half-finished three-piece suit on a form, afternoon light through tall shutters. On the floorboards near the stairs, a painted line where the twins' territories meet. Emblem ({H['Sartoria Corvaglia']['emblem']}) painted on the glass of the door"),
 ("Flagships", "Sartoria Corvaglia", "Paolo's floor", "1+2", "C", "SB-034",
  "Key art of the lower floor of Sartoria Corvaglia, run by the younger twin: darker and richer than the floor above, green leather chairs, a bar cart, rows of finished suits under dust covers, a client's family-name lining being embroidered at a machine by an older adult tailor, the café's espresso smell implied by a cup on the cutting table. A ceiling vent leads up to the other floor. The split-shield emblem carved into the counter"),
 ("Flagships", "Nagare-Ya", "The loom hall", "1+2", "C", "SB-034",
  f"Key art of the Nagare-Ya denim works: a long timber loom hall full of restored wooden shuttle looms weaving narrow indigo selvedge, a sunken indigo dye vat with froth on its surface, hanks of yarn drying overhead, finished raw jeans folded on a long table, an adult craftsman restoring a loom. Emblem ({H['Nagare-Ya']['emblem']}) stamped on cotton banners"),
 ("Flagships", "Golden Needle Hall", "Up the stairs behind the herbalist", "1+2", "C", "SB-034",
  f"Key art of Golden Needle Hall's fitting room at the top of a narrow staircase behind a herbalist's shop: red lacquer panels, a moon-gate doorway, bolts of silk, a measuring station with no tape measure because the head tailor measures by eye, jackets with secret pockets turned inside out on a table to show the linings, warm lantern light. Emblem ({H['Golden Needle Hall']['emblem']}) in gold over the moon gate"),
 ("Flagships", "Casa Solano", "The house on the plaza", "1+2", "C", "SB-034",
  f"Key art of Casa Solano's shop on a sunlit plaza: tall arched doors open to the square, ceiling fans turning, white guayaberas hanging in a long row, straw hats on wooden heads, a cutting table with linen, terracotta floor tiles, palms and a fountain through the doors. Emblem ({H['Casa Solano']['emblem']}) in gold on the door glass"),
 # Label shops
 ("Street label shops", "BLOCKSMITH", "Home-block shop", "1+2", "C", "SB-035",
  f"Key art of the BLOCKSMITH shop on its home block: a converted corner unit with purple walls, hoodies on gold rails, a heat press still running in the back room, a framed first-ever tee from a kitchen print run, a drop-day queue visible through the window. Emblem ({L['BLOCKSMITH']['emblem']}) in gold neon"),
 ("Street label shops", "TIDEWRACK", "The van", "1+2", "C", "SB-035",
  f"Key art of TIDEWRACK's original surf van parked on the sand by a sea wall: side door open, boardshorts on a rail inside, decks stacked, a cooler as a counter, sun-faded everything. Emblem ({L['TIDEWRACK']['emblem']}) painted faded on the van's side"),
 ("Street label shops", "HAMMERHAND", "Co-op store", "1+2", "C", "SB-035",
  f"Key art of the HAMMERHAND cooperative's store in a foundry yard: canvas jackets on pipe racks, a union notice board with only pictograms, a sewing floor visible through a window where adult workers stitch canvas, slag-grey light. The round emblem ({L['HAMMERHAND']['emblem']}) painted on a steel door"),
 ("Street label shops", "NULL SIGNAL", "The dead-zone shop", "1+2", "C", "SB-035",
  f"Key art of NULL SIGNAL's shop: a windowless black room lined floor to ceiling with copper mesh like a shielded lab, garments hung on magnetic rails, phones on a table showing no signal (screens dark), one red light. Emblem ({L['NULL SIGNAL']['emblem']}) printed reflective on the door"),
 ("Street label shops", "VELVET ROPE", "Shop in an armoured SUV's boot", "1+2", "C", "SB-035",
  f"Key art of VELVET ROPE's shop: the open boot of a black armoured SUV in a nightclub car park, rails of pink puffers and satin pieces hanging inside, a velvet stanchion rope across the bumper, two adult women in charge seen from behind. Emblem ({L['VELVET ROPE']['emblem']}) in rhinestones on the tailgate"),
 ("Street label shops", "COLD SHOULDER", "Merch garage", "1+2", "C", "SB-035",
  f"Key art of COLD SHOULDER's merch garage: a tuner workshop where one wall is racing jackets and the rest is a car on a lift, patch machines stitching sponsor patches, a trophy shelf. Emblem ({L['COLD SHOULDER']['emblem']}) in ice-blue neon"),
 ("Street label shops", "THRIFT KING", "The dead department store", "1+2", "C", "SB-035",
  f"Key art of the THRIFT KING empire inside a dead department store: four floors of second-hand clothes on endless racks, a stopped escalator piled with shoes, a tower of sealed Estate Boxes in the old atrium under a dusty skylight. Emblem ({L['THRIFT KING']['emblem']}) hung where the old store sign was"),
 # Other stores
 ("Other stores", "Hang Time", "Streetball shop with a half court", "1+2", "C", "Fashion prompt §8",
  f"Key art of Hang Time, a streetball shop with its own half court inside: a wall of Updraft shoes on lit shelves, a scuffed half court with a chain-net hoop, bleachers, adults testing shoes on the court. Updraft emblem ({S['Updraft Athletic']['emblem']}) on the shoe wall"),
 ("Other stores", "Cut & Sew", "Crew uniform workshop", "1+2", "C", "Fashion prompt §8; SB-033",
  "Key art of Cut & Sew in the garment district: a workshop making crew uniforms, bolts of armour-weave fabric, holster patterns on the cutting table, uniforms in team colours on forms, a wall of colour swatches and patch samples (shapes only), adult tailors at work. No maker emblem other than a plain pair of crossed needles painted on the wall"),
 ("Other stores", "Overwatch Outfitters", "Tactical gear sold like handbags", "1+2", "C", "Fashion prompt §2, §8",
  "Key art of Overwatch Outfitters on the Billionaire Cliffs: a hushed white luxury boutique where plate carriers, helmets and holsters sit on lit plinths like designer handbags, a sales associate in a cream suit presenting a camouflage vest on velvet, a glass case of gold-plated night-vision goggles. Emblem: a plain shield outline with a single open eye inside, in brushed steel, on the back wall"),
 ("Other stores", "Frostline Jewellers", "The cutting room", "1+2", "C", "SB-040",
  f"Key art inside Frostline Jewellers: a narrow, high-security cutting room, a cutter's wheel spinning, a loupe and a rough stone in tweezers under a bright lamp, a velvet tray of graded stones, a chain piece half built on a bench, a steel door with no handle on this side. Emblem ({W['Frostline Jewellers']['emblem']}) etched on the door glass"),
 # Release Day
 ("Release Day", "Hype Row", "The release wall", "2", "C", "SB-037",
  "Key art of the wheat-pasted release wall on the city's sneaker strip: a long brick wall layered with dozens of text-free drop posters (shoe silhouettes, emblems, colour blocks), torn and pasted over each other, a lone adult pasting a new one at night under a streetlight"),
 ("Release Day", "Hype Row", "The campout", "2", "C", "SB-037; MI-016",
  "Key art of a 48-hour sneaker campout queue at night on a shopping strip: tents, folding chairs, line-sitters in masks selling spots, a fight breaking out halfway down, rain starting, the boutique's shutters down at the front with light leaking underneath; all adults"),
 ("Release Day", "Hype Row", "The raffle draw", "2", "C", "SB-037",
  "Key art of a noon raffle draw inside a sneaker boutique: a glass drum full of tickets, a crowd of adults in obvious disguises (fake moustaches, hi-vis vests, wigs) pressing in, the shoe on a plinth under a spotlight"),
 ("Release Day", "Hype Row", "The back door", "2", "C", "SB-037",
  "Key art of a sneaker boutique's loading dock before dawn: an adult stock clerk handing a shoebox through a half-open roller door to a buyer in a hoodie holding a fat cash tip, the front-of-store queue visible at the far end of the alley"),
 ("Release Day", "Hype Row", "The truck", "2", "C", "SB-037",
  "Key art of a robbed sneaker delivery van at night: back doors blown open, hundreds of shoeboxes spilling onto wet asphalt, masked robbers loading boxes into a getaway car, headlights of armed resellers arriving at the end of the street"),
 ("Release Day", "The Tape", "Resale floor in a dead bank hall", "2", "C", "SB-037",
  "Key art of The Tape, a cash-only sneaker resale floor inside a dead bank's marble hall: glass counters, sneakers on velvet, a huge old ticker board on the wall showing only abstract coloured bars and arrows, stacks of banded cash, a legit-check booth with a blacklight at the brass door, adult traders shouting"),
 ("Release Day", "The Tape", "The legit check at the door", "2", "C", "SB-037; SB-038",
  "Key art close on the legit-check booth at The Tape's brass door: an authenticator in purple blacklight inspecting a sneaker with a loupe, a scale beside her, a queue of nervous adult sellers behind, a rejected pair being dropped into a bin"),
 # Cobbler's Bench
 ("The Cobbler's Bench", "Player base", "Bench in a base", "2", "C", "SB-038",
  "Key art of a cobbler's bench in a penthouse base: a heavy wooden workbench with shoe trees, a heat gun, a sole-swap kit, an airbrush, a blacklight, a loupe and a scale laid out, a UV box with a yellowed sneaker inside, a half-finished hand-painted custom on a stand"),
 ("The Cobbler's Bench", "Little Italy cobbler", "Rented bench by the hour", "2", "C", "SB-038",
  "Key art of an old Italian cobbler's shop: a cramped room of lasts hanging from the ceiling, a finishing machine with brushes, men's dress shoes waiting with paper tickets (no writing), a rented bench near the window for customers to work at"),
 ("The Cobbler's Bench", "Chinatown cobbler", "Rented bench by the hour", "2", "C", "SB-038",
  "Key art of a Chinatown cobbler under a staircase: a tiny bright workshop, rows of glue pots, a sewing machine, sneakers stacked to the ceiling, a rented bench lit by a hanging bulb, rain beyond a bead curtain"),
 ("The Cobbler's Bench", "Hype Row cobbler", "Rented bench by the hour", "2", "C", "SB-038",
  "Key art of a modern sneaker-restoration studio on the sneaker strip: white benches, UV boxes glowing purple, a de-creasing station with heat gun and shoe trees, a wall of before-and-after pairs"),
 ("The Cobbler's Bench", "Sully Paints", "The customiser's studio", "2", "C", "SB-038",
  "Key art of Sully Paints' customising studio in Chinatown: an airbrush booth, jars of leather paint, dozens of hand-painted one-of-one sneakers on shelves each signed on the heel tab with an illegible flourish, a painter's stool, warm cluttered light"),
 ("The Cobbler's Bench", "Shoe-Shine Thrones", "Throne in the Hood", "1+2", "C", "Fashion prompt §7",
  "Key art of a street-corner Shoe-Shine Throne in the Hood: a raised purple-and-gold padded chair on a platform like a throne, brass footrests, a shiner working a polishing rag, a customer in a sharp suit reading nothing, a small crowd watching"),
 ("The Cobbler's Bench", "Shoe-Shine Thrones", "Throne in Little Italy", "1+2", "C", "Fashion prompt §7",
  "Key art of a Shoe-Shine Throne in Little Italy: a carved wooden throne chair under a café awning, brass footrests, an old shiner with a cloth, an espresso cup on the arm"),
 ("The Cobbler's Bench", "Player base", "The Sneaker Wall", "2", "C", "Fashion prompt §7",
  "Key art of a floor-to-ceiling Sneaker Wall in a player's penthouse: a glowing grid of lit cubbies holding hundreds of sneakers, the power grails in special cases at the centre, a library ladder on a rail, city lights through the window"),
 # Mirror Trade
 ("The Mirror Trade", "Garment district", "Street-grade stall", "1+2", "C", "SB-046",
  "Key art of a knock-off stall in a night market: cheap fakes of the city's labels piled on folding tables, obviously wrong logos and colours (fictional emblems drawn crooked), a hand-lettered price board with only symbols, adult shoppers"),
 ("The Mirror Trade", "Garment district", "Batch-grade factory floor", "2", "C", "SB-046",
  "Key art of a Batch-grade counterfeit factory in a garment-district loft: rows of industrial sewing machines worked by adult workers, stacks of fake hoodies and sneakers, pattern pieces taped to the walls, a lookout at a window, harsh strip light"),
 ("The Mirror Trade", "Garment district", "Mirror and Ghost atelier", "2", "C", "SB-046",
  "Key art of a high-end counterfeit atelier: a clean, quiet room with a stolen house sample pinned to a form, a pattern maker tracing it, a loupe on a stand, a single perfect fake velvet jacket beside the original, a vault door"),
 ("The Mirror Trade", "Deadstock Cartel", "Gunpoint legit check", "2", "C", "Fashion prompt §3; SB-046",
  "Key art of a gunpoint legit check on the sneaker strip: armed resellers in tag-covered ski masks holding a man against a wall while one shines a UV blacklight on his sneakers, the man already stripped down to bloody socks, other confiscated shoes in a pile"),
 ("The Mirror Trade", "Garment district", "Forged-papers desk", "2", "C", "SB-046; SB-040",
  "Key art of a forger's desk for watch papers and invitations: embossing presses, blank certificates, a magnifying lamp, rubber seals, a light box with a genuine certificate traced under a blank, nothing legible"),
 ("The Mirror Trade", "Swap meet", "Counterfeit row at the drive-in swap meet", "1+2", "C", "SB-046; MI-077",
  "Key art of the counterfeit row at a drive-in swap meet: car boots open full of fake sneakers and watches, a giant blank drive-in screen behind, dusk, adult buyers haggling"),
 # Fashion Week
 ("Fortuna Fashion Week", "Maison Vellacourt", "Show in the casino ballroom", "2", "C", "SB-045",
  "Key art of Maison Vellacourt's Fashion Week show in a grand casino ballroom: a black lacquer runway between gaming tables, adult models in velvet dinner jackets, front-row guests in evening wear, camera flashes, chandeliers"),
 ("Fortuna Fashion Week", "Ossian Grey", "Show on a pier in the rain", "2", "C", "SB-045",
  "Key art of Ossian Grey's Fashion Week show on a working pier in the rain: models in waxed storm coats walking between stacked containers, a crowd under black umbrellas, a tugboat behind, flashes catching the rain"),
 ("Fortuna Fashion Week", "Sartoria Corvaglia", "Show in a church", "2", "C", "SB-045",
  "Key art of Sartoria Corvaglia's Fashion Week show in an old church: models in chalk stripe and linen walking the aisle, guests in the pews, candlelight and stained-glass colour, the two feuding twins seated on opposite sides seen from behind"),
 ("Fortuna Fashion Week", "Nagare-Ya", "Show in the loom hall", "2", "C", "SB-045",
  "Key art of Nagare-Ya's Fashion Week show in the loom hall: models in raw indigo walking between running shuttle looms, indigo cloth hanging from the rafters, a dye-vat glow"),
 ("Fortuna Fashion Week", "Golden Needle Hall", "Show in the night market", "2", "C", "SB-045",
  "Key art of Golden Needle Hall's Fashion Week show threading through a night market: models in black silk walking past food stalls and hanging lanterns, crowds parting, red and gold light"),
 ("Fortuna Fashion Week", "Casa Solano", "Show on the plaza", "2", "C", "SB-045",
  "Key art of Casa Solano's Fashion Week show on a plaza at golden hour: a runway around the fountain, models in white linen, a live band, guests in straw hats"),
 ("Fortuna Fashion Week", "Street labels", "Street-label show on the backlot", "2", "C", "SB-045; MI-076",
  "Key art of the street-label Fashion Week show on a film studio backlot: a runway down a fake city street facade, models in BLOCKSMITH, TIDEWRACK, HAMMERHAND, NULL SIGNAL, VELVET ROPE and COLD SHOULDER, a raucous crowd on scaffolding, flares"),
 ("Fortuna Fashion Week", "All houses", "The sample vault", "2", "C", "SB-045",
  "Key art of a house sample vault in transit during Fashion Week: a steel vault-room on wheels inside a venue's loading bay, its door open to show one-of-one samples on forms behind glass, guards in suits, a suspicious adult guest in evening wear glancing back"),
 ("Fortuna Fashion Week", "All houses", "Closing night party", "2", "C", "SB-045",
  "Key art of the Fashion Week closing party: a packed ballroom of the best-dressed adults in the city, a confetti fall, a photographer's wall of flashes, a stage where a trophy waits for the best-dressed winner"),
 ("Fortuna Fashion Week", "Era 1", "The shuttered 2007 poster", "1", "C", "SB-045",
  "Key art of a faded, torn Fashion Week poster from 2007 still pasted on a shuttered shopfront in a recession-hit street: the poster shows only a silhouette of a model and a blank space where the words have peeled away, graffiti-free, rain-streaked"),
 # Your Name on the Tag
 ("Your Name on the Tag", "Player label", "Design studio", "2", "C", "SB-044",
  "Key art of a player's label design studio in a garment-district loft: a big screen showing a hoodie design with a blank placeholder emblem, swatch walls, sample hoodies on forms, a cutting table, a rail of a first collection"),
 ("Your Name on the Tag", "Player label", "Hype Row flagship win", "2", "C", "SB-044",
  "Key art of a player label's flagship on the sneaker strip on opening night: a queue around the block, the shop's sign a plain glowing placeholder shape, NPC adults wearing the label in the crowd"),
 # Ink and Fade
 ("Ink and Fade", "Tattoo artists", "Seven artists' flash", "1+2", "C", "SB-043",
  "Key art of a tattoo studio wall pinned with seven framed flash panels side by side, one per district artist of the city, with no lettering: Chinatown hand-poke (fine dot-work cranes), Little Okinawa traditional (bold waves and storm clouds), Latin Town fine-line (single-needle roses and saints), Iron Cradle blackwork (solid geometric bands), Docks old-school sailor (swallows, anchors, ships), the Hood portrait (realistic faces in grey wash, invented people), Paradise Strip neo-trad (bold jewel-tone tigers and roses); an empty tattoo chair in the foreground"),
 ("Ink and Fade", "Barbers", "Barbershop rumour mill", "1+2", "C", "SB-043",
  "Key art of a busy barbershop that is the neighbourhood's rumour mill: three chairs, a barber lining up a fade with clippers, two adults leaning in to listen, a radio, framed photos of haircuts (no text), warm light"),
]


def build(pack):
    p = Part(pack, "07_storefronts_and_events.md", "Part 7: Storefronts and events",
             "Key art for each house flagship, the street-label shops, the city's specialist stores, Release Day, the Cobbler's Bench, the Mirror Trade's workshops and Fortuna Fashion Week, plus the player label and the Ink and Fade chairs. "
             "Nothing here is sited on the map: every prompt describes an interior or a kind of street, never an address. Where SB rows name a district, the map team decides where the building stands. "
             "The canon names the store or event; the look of every space is a [PROPOSAL].")
    cur = None
    for (grp, maker, item, era, st, src, scene) in SCENES:
        if grp != cur:
            p.h2(grp)
            cur = grp
        sheet = "keyart"
        p.add(maker, item, sheet, scene, src, era, st, "interior-only")
    p.write()
