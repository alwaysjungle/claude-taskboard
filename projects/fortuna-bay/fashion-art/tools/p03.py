from lib import Part, EMBLEM_TAIL
from brands import SHOEMAKERS

SRC_M = "Fashion prompt §8; SB-036"
SRC_G = "Fashion prompt §8; SB-039; originality bible XO-02, E1"

# (model, status, era, kind, features, colour)
MODELS = {
 "Updraft Athletic": [
  ("Updraft 1", "C", "1+2", "the first of the yearly numbered basketball line, a canvas-and-leather high-top",
   "cotton canvas upper with leather toe cap and heel, a thick outsole cut with a deep tyre-tread pattern as a nod to the founder's carved tyre soles, a padded ankle collar, flat cotton laces", "off-white canvas, black leather, black tread"),
  ("Updraft 2", "C", "1+2", "the second yearly model, an all-leather high-top",
   "smooth tumbled leather, a perforated toe box, a tall padded collar with an ankle strap that buckles, a cupsole", "hardwood tan and white"),
  ("Updraft 3 \"Rainmaker\"", "C", "1+2", "the third yearly model in its storied colourway, worn in the flooded final",
   "a water-shedding nubuck mid with a gusseted tongue, sealed seams and a deep rain-channel outsole; faint water stains at the toe as if it has played in a flood", "storm grey, slate blue and rain white"),
  ("Updraft 4", "C", "1+2", "the fourth yearly model, a mesh-window high-top",
   "perforated leather side panels, a moulded heel cup, a thick cupsole with a cut-out arch", "white and slate grey"),
  ("Updraft 5", "C", "1+2", "the fifth yearly model, a high-top with a translucent heel",
   "a smoky translucent heel counter that shows the foam inside, a padded tongue, a chunky midsole", "white and smoke grey"),
  ("Updraft 6", "C", "1+2", "the sixth yearly model, a sleek mid with a pull loop",
   "a one-piece leather upper, a moulded rubber heel pull loop, a scooped collar, a low-profile cupsole", "royal blue and white"),
  ("Updraft 7 \"Gold Cage\"", "C", "1+2", "the seventh yearly model in its storied colourway, named for the year the city's most famous streetball cage was welded",
   "a high-top whose leather overlays are embossed with a welded chain-link fence texture, gold mesh underlays, a gold-tipped lace set, a black cupsole", "black, chain-link grey and gold"),
  ("Updraft 8", "C", "1+2", "the eighth yearly model, a high-top with asymmetric lacing",
   "laces that run off-centre to the outside of the foot, a wide lockdown panel, a stiff heel counter", "white and court green"),
  ("Updraft 9", "C", "1+2", "the ninth yearly model, a sock-collar mid",
   "a stretch-knit inner sock collar, a leather outer shell, a split-tooling midsole", "triple white"),
  ("Updraft 10", "C", "1+2", "the tenth yearly model, a high-top with a moulded lace cage",
   "a rigid moulded lace cage over a nubuck upper, a carbon-look shank plate visible in the arch", "black and electric orange"),
  ("Updraft 11", "C", "1+2", "the eleventh yearly model, a low-cut speed shoe",
   "a thin synthetic upper with fused overlays, a low collar, a herringbone outsole wrapped up the toe", "neon yellow and black"),
  ("Updraft 12", "C", "1+2", "the twelfth yearly model, a stitched-panel leather mid",
   "a seamless one-piece leather toe, a raised stitched ridge running around the collar, a mid-height heel", "oxblood and cream"),
  ("Updraft 13", "C", "1+2", "the thirteenth yearly model, a sculpted high-top",
   "a sculpted foam midsole wrapping up the heel, a woven upper, a tall padded tongue", "grey and jersey purple"),
  ("Updraft 14", "C", "1+2", "the fourteenth and newest yearly model, a modern knit high-top",
   "a single-piece engineered knit upper, a thin fused heel counter, a full-length visible foam midsole", "black and gold"),
  ("Rimrattler", "C", "1+2", "a low-top streetball shoe",
   "a durable leather low with a thick abrasion toe for outdoor courts, a herringbone outsole, a padded low collar", "white, black and asphalt grey"),
  ("Glasshouse", "C", "1+2", "a basketball shoe with a fully clear sole",
   "a clear translucent rubber outsole and midsole that show every tread line, a white leather upper, a padded collar", "white with clear sole"),
 ],
 "Kazekiri": [
  ("Kiri runner", "C", "1+2", "the maker's marathon running shoe",
   "an ultra-light engineered mesh upper, a thick soft foam midsole with a rocker toe, a thin heel tab", "mist white and persimmon"),
  ("Ikazuchi spike", "C", "1+2", "a track spike",
   "a sock-like knit upper, a stiff spike plate under the forefoot with short steel spikes, almost no heel", "electric teal and black"),
  ("Sora trail", "C", "1+2", "a trail running shoe",
   "a rugged mesh upper with a toe bumper, a deep-lug outsole, a quick-pull lace with a stash pocket on the tongue", "slate and moss"),
  ("Kiri Shun", "P", "1+2", "a faster, lower-stack sibling of the marathon runner",
   "a thin translucent mesh upper, a firmer foam midsole with a visible flex groove, a notched heel", "night navy and electric teal"),
  ("Shimo", "P", "1+2", "a winter running shoe",
   "a water-resistant upper with a gaiter-like collar, a grippy outsole with small metal ice studs", "frost grey and persimmon"),
  ("Yudachi", "P", "1+2", "a rain-racing running shoe built for wet streets",
   "a drainage-port upper, a sticky wet-grip outsole with siping, a low profile", "storm navy and white"),
  ("Tsumuji", "P", "1+2", "a breaking and street-dance trainer",
   "a reinforced toe for toe-stands, a flat pivot-friendly outsole with a round spin spot under the ball of the foot, a padded collar for floor work", "black and spark orange"),
  ("Ikazuchi XC", "P", "1+2", "a cross-country spike",
   "a tougher mesh upper, shorter spikes in a lugged plate, a slight heel", "mud brown and teal"),
 ],
 "Halberton": [
  ("Halberton 31", "C", "1+2", "the maker's 1931 low white leather court shoe",
   "a clean full-grain white leather low, a cupped white rubber sole with a thin raised rand, a padded collar, a smooth side panel with no perforations or side marks", "white with a tan suede heel tab"),
  ("Halberton 31 \"Last Supper\"", "C", "1+2", "the low court shoe in its storied colourway, the pair worn at a famous dinner of the old Italian family",
   "the same clean low court shoe in cream leather with wine-red suede heel tab and lining, a faint wine-drop stain on the toe that the colourway is famous for", "cream, wine red and gold"),
  ("Halberton Club", "C", "1+2", "the maker's white leather high-top, favoured by bowling champions for its slide",
   "a tall smooth leather high-top with a padded collar, a slick leather slide patch under the forefoot of the sole", "white with a black heel tab"),
  ("Halberton Deck", "C", "1+2", "the maker's canvas deck shoe",
   "a cotton canvas low with a gum sole, a thin foxing line, plain laces", "navy canvas and gum"),
  ("Halberton 31 Mid", "P", "1+2", "a mid-height version of the 1931 court shoe",
   "the same clean leather upper rising to the ankle with a padded collar and a pull loop", "black with a white heel tab"),
  ("Halberton Chalk", "P", "1+2", "a suede court shoe",
   "soft suede upper on the 1931 last, a cream cupsole, a suede heel tab", "chalk grey and cream"),
  ("Halberton Lane", "P", "1+2", "a bowling-derived court shoe",
   "a two-tone leather low with a leather slide sole on one foot and a rubber brake on the heel", "tan, cream and red"),
  ("Halberton Vestry", "P", "1+2", "a slip-on court shoe",
   "a laceless white leather upper with hidden elastic gores, the 1931 cupsole", "white with a tan suede heel tab"),
 ],
 "Deadweight": [
  ("Vulc 9", "C", "1+2", "the maker's vulcanised skate shoe",
   "a suede and canvas low with a thick vulcanised rubber foxing tape, a padded collar, a hexagonal cell tread", "iron black and oxide red"),
  ("Grind Pro", "C", "1+2", "a pro skate shoe",
   "a reinforced suede ollie panel, a cupsole with a thicker heel, doubled stitching at wear points", "concrete grey and black"),
  ("Slab", "C", "1+2", "a super-wide skate shoe",
   "an extra-wide puffy padded upper, a fat tongue, a wide flat vulcanised sole", "raw canvas and black"),
  ("Vulc 9 Hi", "P", "1+2", "a high-top version of the vulcanised skate shoe",
   "suede high-top with a padded ankle, a thick foxing tape, a hexagonal cell tread", "oxide red and black"),
  ("Ballast", "P", "1+2", "a chunky padded skate boot",
   "a puffed nubuck mid with heavy padding, a thick tongue, a reinforced toe", "grip-tape black"),
  ("Sinker", "P", "1+2", "a laceless skate slip-on",
   "a plain suede upper with hidden elastic gores, a vulcanised sole, no pattern of any kind on the upper", "concrete grey"),
  ("Plumb", "P", "1+2", "a slim skate cupsole",
   "a minimal leather low with a thin cupsole, a single-piece toe", "raw canvas and oxide red"),
  ("Cinderblock", "P", "1+2", "a mid-height skate shoe",
   "a heavy suede mid with a concrete-grey panelled heel, a thick padded collar", "cinder grey and black"),
 ],
 "Tallow & Hide": [
  ("Ranger 10-inch", "C", "1+2", "the maker's tall hunting boot",
   "a ten-inch oiled leather shaft, speed hooks, a padded collar, a lug sole, a silent soft tread zone under the forefoot", "tobacco brown"),
  ("Engineer", "C", "1+2", "a pull-on motorcycle boot",
   "a tall smooth leather pull-on shaft with a brass-buckled strap at the top and across the instep, a heavy heel", "black"),
  ("Wader Hi", "C", "1+2", "a high waterproof wading boot",
   "a knee-high rubberised lower and leather upper, a drawstring top, a slip-resistant outsole", "moss and black"),
  ("Ranger 6-inch", "P", "1+2", "a short work boot",
   "a six-inch oiled leather boot with brass eyelets, a padded collar, a lug sole, dark brown welt stitching", "oxblood"),
  ("Treestand", "P", "1+2", "an insulated hunting boot",
   "an eight-inch roughout leather boot with a shearling-lined collar, a quiet rubber lug sole", "moss green roughout"),
  ("Fireline Logger", "P", "1+2", "a high-heeled logger boot",
   "a nine-inch heavy leather boot with a raised logger heel and a deep lug sole, hooks up the front", "lead grey"),
  ("Pinewood Chelsea", "P", "1+2", "an elastic-sided boot",
   "a smooth oiled-leather chelsea with dark elastic gores, a pull tab, a thin lug sole", "tobacco brown"),
  ("Ridgeback Chukka", "P", "1+2", "a two-eyelet ankle boot",
   "a roughout leather chukka with brass eyelets, a cork-and-rubber wedge sole", "sand roughout"),
 ],
 "Nightjar": [
  ("NJ-1 Assault Low", "C", "1+2", "the maker's tactical low",
   "a ballistic nylon and suede upper, a TPU toe cap, an aggressive lug outsole, a quick-lace with a lace garage", "black"),
  ("NJ-2 Mid", "C", "1+2", "the maker's tactical mid",
   "a mid-height suede and nylon upper with ankle support, a side zip for fast entry, a quiet outsole", "wolf grey"),
  ("Doorkicker Boot", "C", "1+2", "the maker's breaching boot",
   "a tall black boot with a reinforced composite toe and a stiff shank built for kicking doors, a heavy lug sole", "black"),
  ("NJ-3 Approach", "P", "1+2", "a tactical approach shoe for climbing",
   "a sticky climbing-rubber rand wrapping the toe, lace-to-toe closure, a suede upper", "coyote tan"),
  ("NJ-4 Desert Mid", "P", "1+2", "a hot-weather tactical mid",
   "a breathable suede and mesh upper, a sand-shedding collar, a lug outsole", "coyote tan"),
  ("NJ-5 Jungle", "P", "1+2", "a jungle boot",
   "a canvas and leather upper with drainage eyelets, a steel shank, a deep-channel outsole", "ranger green"),
  ("Stairwell Mid", "P", "1+2", "an urban close-quarters mid",
   "a slim, quiet suede mid with a soft rubber sole made to climb stairs silently", "black"),
  ("Hallway Low", "P", "1+2", "an urban tactical low",
   "a sleek all-black nylon low with a minimal profile and a soft outsole", "black"),
 ],
}

GRAILS = [
 ("Updraft Athletic", "Updraft Abductor Lows \"Evidence Bag\"", "a one-off low-top grail that gives moon-gravity leaps, first worn by the Disguised Aliens and sold from the evidence lockers of the men in suits who chase them",
  "a low-top whose upper is wrapped in milky translucent overlays like a sealed evidence bag, a red tamper-seal tape band crossing the toe, a spinning metallic disc lace-lock shaped like a flying saucer at the top of the laces, a pale silver-grey base",
  "the emblem small on the tongue and heel vent"),
 ("Halberton", "Triple-Black Halberton 31 \"Felony\"", "a one-off grail of the 1931 court shoe that makes people nervous on sight: muggers flee and doors breach in one kick",
  "the clean low court-shoe silhouette in all-black full-grain leather, black laces, a black cupsole, a black heel tab; its smooth surface has a faint menacing sheen; no stitching or detail in any other colour",
  "a black-on-black emblem on the heel tab"),
 ("Rookwood", "Rookwood Vanities", "a never-sold patent-leather vanity shoe made only for the master of Rookwood Manor, which gives silent footsteps and leaves black feathers on every roll",
  "a high-top that is half evening pump and half sneaker: a one-piece mirror-gloss black patent upper with no contrast panel or band, a high collar with a soft black silk lining, a solid matte black sole; two black feathers lie beside it",
  "the blind-debossed emblem on the heel"),
 ("Updraft Athletic", "1991 Updraft Inflator Hi", "a one-off grail high-top from 1991 whose tongue pumps up for sprint bursts and, over-pumped, blows like a flashbang; it was won at a midnight raffle campout riot",
  "a chunky early-1990s leather high-top whose tall tongue holds a ribbed bellows bladder pressed by a flat square rubber pad (never a ball), a pressure-release valve at the collar, a slightly yellowed midsole",
  "the emblem small on the square pad and heel vent"),
 ("Halberton", "Harbor Pour Mids", "a one-off mob grail made by Halberton with the Sartoria Corvaglia tailoring house, nicknamed \"Pour Shoes\": its concrete soles give an immovable stance and let the wearer walk the harbour floor",
  "a mid-height dress-sneaker with an upper cut from navy chalk-stripe suiting wool and dark leather trims, sitting on a thick sole of literal cast concrete with visible aggregate stones and a trowel-smoothed edge, very heavy, no printed speckle",
  "the Halberton emblem on the heel tab and the Corvaglia split-shield emblem on the tongue"),
 ("Halberton", "Grass-Stained Groundskeepers", "a one-off grail dad shoe from the maker's \"Weekend\" line that gives no recoil, slip immunity and heals its wearer when they complain out loud",
  "a chunky white leather walking shoe with a thick cushioned sole and a padded collar, cream suede overlays, a tan suede heel tab, heavy green grass stains and a crust of lawn clippings across the toe and the sole edge",
  "the emblem on the heel tab"),
]


def build(pack):
    p = Part(pack, "03_shoes.md", "Part 3: Shoes",
             "Per maker: emblem sheet, then every model the canon names, then enough new **[PROPOSAL]** models to reach eight, each in side profile and three-quarter view. "
             "Brand shoes never carry powers; only the six power grails at the end do (SB-036, SB-039 as renamed by the originality bible). "
             "Shoes as goods stand in Era 1; drops, signature lines and grail powers are Era 2. Proposal names are listed for screening in 99_director_review.md.")
    for maker, m in SHOEMAKERS.items():
        if maker == "Rookwood":
            continue
        p.h2(maker)
        p.add(maker, "Emblem", "emblem",
              f"Brand identity sheet for {m['desc']}. The emblem: {m['emblem']}. Applications along the bottom: a heel tab, a tongue label, a rubber outsole badge, a shoebox lid, a hang tag, each with the emblem alone. A small diagram of a shoe showing where the mark goes: {m['lang']}. A strip of colour and material chips: {m['palette']}",
              SRC_M, "1+2", "P", "new-emblem")
        for (model, st, era, kind, feat, colour) in MODELS[maker]:
            for sheet in ("shoeside", "shoe34"):
                p.add(maker, model, sheet,
                      f"Concept art of the {model}, {kind}, from {m['desc']}. Key features: {feat}. Colourway: {colour}. {m['lang']}. Maker emblem: {m['emblem']}{EMBLEM_TAIL} Stock condition: brand new and unworn, straight out of the box",
                      SRC_M, era, st, "" if st == "C" else "new-model")
    p.h2("The power grails",
         "One-offs with open-world powers (Era 2). Names as renamed in originality bible XO-02 and E1. The shoes are drawn as objects; their powers are never shown as effects, so nothing visibly science-fictional appears on the sheet.")
    rw = None
    for (maker, name, what, feat, place) in GRAILS:
        m = SHOEMAKERS[maker]
        if maker == "Rookwood" and rw is None:
            rw = p.add("Rookwood", "Private emblem", "emblem",
                       f"Identity sheet for {m['desc']}. The emblem: {m['emblem']}. Applications along the bottom: a blind-debossed heel, a black silk lining label, a black lacquered shoe box lid, each with the emblem alone. Palette chips: {m['palette']}",
                       SRC_G, "2", "P", "new-emblem;private-line")
        for sheet in ("shoeside", "shoe34"):
            p.add(maker, name, sheet,
                  f"Concept art of the {name}, {what}, a one-off grail by {m['desc']}. Key features: {feat}. Maker emblem: {m['emblem']}, appearing only as {place}{EMBLEM_TAIL} Shown as a museum-grade object, perfectly lit, with no glow, aura or effect",
                  SRC_G, "2", "C", "grail;rename-pending-XO-02")
    p.write()
