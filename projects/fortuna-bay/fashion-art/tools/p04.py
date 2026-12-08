from lib import Part, EMBLEM_TAIL
from brands import WATCHMAKERS as W

SRC_W = "Fashion prompt §8; SB-040; originality bible E1"
SRC_J = "Fashion prompt §8; SB-040"
SRC_D = "Fashion prompt §8 (pimp-empire Drip)"

WATCHES = [
 ("Aubertin & Fils", "Corvanne", "C", "the maker's slim dress watch",
  "a 38 mm polished steel case only 7 mm thick, a silvered guilloché sunburst dial, slim applied baton indices, leaf hands, no date, a black alligator-grain leather strap with a pin buckle, a sapphire caseback showing a finely decorated movement",
  "the dial below the hands' centre and on the crown"),
 ("Aubertin & Fils", "Everwind", "C", "the maker's perpetual-calendar dress watch",
  "a 40 mm rose-gold case, a cream enamel dial with three small sunken subdials for day, date and month and a moon-phase aperture at six showing a gold moon on deep blue, leaf hands, a brown leather strap",
  "the dial at twelve and the crown"),
 ("Aubertin & Fils", "Corvanne in solid gold", "P", "the slim dress watch made entirely in solid yellow gold",
  "a 38 mm solid yellow-gold case and an integrated solid-gold woven bracelet, a gold sunburst dial with applied gold batons, leaf hands, no date, heavy and warm in the light",
  "the dial at twelve and the bracelet clasp"),
 ("Tidecaster", "Tidecaster 300m", "C", "the maker's dive watch, rated to three hundred metres",
  "a 42 mm brushed steel round case, a matte harbour-grey dial with big luminous squares at the hours, a sword hour hand and an arrow-tipped minute hand, a unidirectional bezel marked with plain dashes and a single round luminous dot at the top, a plain screw-down crown with no guard, a heavy steel link bracelet with a diver's extension, no date window",
  "the dial at twelve and the clasp"),
 ("Mainspring Brothers", "Lantern Hand", "C", "the maker's open-face pocket watch for river pilots, named for its lantern-shaped hour hand",
  "a 50 mm open-face silver pocket watch with a white enamel dial, bold black dot-and-baton minute track, a large lantern-shaped blued-steel hour hand and a slim minute hand, a small seconds subdial, a fob chain coiled beside it",
  "the bow above the crown and the inside of the case lid"),
 ("Mainspring Brothers", "Hunter-case pocket watch", "C", "one of the maker's engraved hunter-case pocket watches, shown with its lid open",
  "a 50 mm gold hunter case whose closed-lid side, shown beside the open watch, is engraved with a paddle steamer churning up a river; inside, a white enamel dial with black hands; a heavy gold fob chain with a T-bar",
  "the engraved lid and the inner case"),
 ("Kurotetsu Tokei", "Ten-Thousand-Year", "C", "the maker's precision-quartz calendar watch, which never needs setting",
  "a 41 mm blackened-iron finished case, a washi-paper-textured off-white dial crowded but orderly with five small subdials for day, date, month, the twenty-four solar seasons and the moon, hairline blackened hands, a black leather strap with an iron buckle",
  "a tiny iron-black seal at twelve"),
 ("Halcrow", "Pacecall Chrono", "C", "the maker's racing chronograph",
  "a 40 mm round steel case with round pushers, a stepped polished bezel marked with plain dashes, a reverse two-tone dial (cream with black sunken subdials), a long signal-orange chronograph seconds hand, a perforated black leather rally strap",
  "the dial at twelve and the crown"),
]

JEWELS = [
 ("Frostline Jewellers", "The Harbor Link chain", "C", "the city's signature heavy interlocking link chain, the chain a feud can start over, here as set and finished by the jeweller",
  "a thick 14 mm solid yellow-gold chain of flat, tightly interlocked rounded links with a high polish, a heavy box clasp set with a small row of white diamonds, coiled loosely so its weight shows",
  "a tiny engraved emblem on the clasp"),
 ("Frostline Jewellers", "Rope chain", "C", "a classic heavy rope chain",
  "a 6 mm yellow-gold rope chain of twisted links catching the light in a spiral, laid in a loose S-curve",
  "the clasp"),
 ("Frostline Jewellers", "Tennis chain", "C", "a diamond tennis chain",
  "a single unbroken line of white round diamonds in four-prong white-gold settings, laid in a circle, blazing",
  "the clasp"),
 ("Frostline Jewellers", "Franco chain", "C", "a heavy franco chain",
  "a dense square-profile yellow-gold franco chain of V-shaped links, laid straight",
  "the clasp"),
 ("Frostline Jewellers", "Crew chain piece", "C", "a custom crew pendant on a Harbor Link chain, built from stones the crew stole themselves",
  "a large pendant of an invented crew emblem (a coiled serpent around a cash safe) set with pavé white diamonds and a ruby eye, on a heavy Harbor Link chain",
  "the pendant bail"),
 ("Frostline Jewellers", "Trophy boss-head pendant", "C", "a custom chain piece of a beaten boss's head, worn as a trophy",
  "a large yellow-gold pendant sculpted as the snarling head of a great shark with open jaws set with tiny white diamond teeth and emerald eyes, on a rope chain",
  "the pendant bail"),
 ("Frostline Jewellers", "Car pendant", "C", "a custom chain piece of the owner's car",
  "a white-gold pendant of a low invented coupe in profile, its body paved in blue sapphires, its wheels set with black diamonds, on a tennis chain",
  "the pendant bail"),
 ("Frostline Jewellers", "Pinky signet ring", "C", "a heavy gold signet ring",
  "a yellow-gold signet with a flat oval face set with a single onyx, its shoulders engraved with rope work",
  "inside the band"),
 ("Frostline Jewellers", "Cluster ring", "C", "a cocktail cluster ring",
  "a large white-gold ring with a dome of mixed-cut diamonds and one pink stone at the centre",
  "inside the band"),
 ("Frostline Jewellers", "Gold grill", "C", "a set of custom gold grills",
  "a top and bottom set of yellow-gold tooth covers on a plain grey dental model, the top six teeth set with pavé white diamonds, the canines cut sharp",
  "a small mark on the inside of the top piece"),
 ("Frostline Jewellers", "Raw stones", "C", "uncut diamonds as they come out of a heist",
  "a small pile of rough uncut diamonds, cloudy and greasy-looking, in a torn leather pouch, beside a jeweller's loupe and tweezers",
  "the pouch's brass snap"),
 ("Frostline Jewellers", "Cut and graded parcel", "C", "the same stones after Frostline has cut and graded them",
  "a folded white stone paper opened to show a row of brilliant-cut diamonds of different sizes, beside a frosted-white Frostline box and a plain grading card with no readable text",
  "the box lid"),
]

DRIP = [
 ("Rabbit fur coat", "C", "ghost", "the first tier of the street's statement furs",
  "a hip-length coat of soft dyed rabbit fur in caramel, a wide notched collar, a single hook closure, a satin lining"),
 ("Chinchilla coat", "C", "ghost", "the high tier of the street's statement furs",
  "a knee-length coat of dense blue-grey chinchilla, a huge shawl collar, deep cuffs, a purple satin lining"),
 ("The Floor-Length", "C", "ghost", "the top tier of the street's statement furs, a coat that sweeps the floor",
  "an ankle-sweeping full-length white fox fur coat with an enormous collar and wide sleeves, so long the hem pools on the floor"),
 ("Cane and goblet set", "C", "flat", "the matched cane and goblet of the city's flashiest street kings",
  "a black lacquered walking cane with a heavy gold handle shaped like a crown and a diamond collar, laid beside a gold goblet with a twisted stem and a ring of purple stones, on purple velvet"),
]


def build(pack):
    p = Part(pack, "04_watches_jewellery.md", "Part 4: Watches, jewellery and Drip",
             "Each watchmaker's emblem and dial-language sheet, every named watch, the jeweller's emblem, every named jewellery item, the chain pieces SB-040 describes, and the pimp-empire Drip tiers. "
             "Watches, jewellers and pawnshops stand in Era 1; grading, set bonuses, custom chain pieces and the collection system are Era 2.")
    p.h2("Watchmakers")
    for maker in ["Aubertin & Fils", "Tidecaster", "Mainspring Brothers", "Kurotetsu Tokei", "Halcrow"]:
        m = W[maker]
        p.add(maker, "Emblem and dial language", "emblem",
              f"Brand identity sheet for {m['desc']}. The emblem: {m['emblem']}. Beside it, three blank dial studies in the house dial language: {m['dial']}. Applications along the bottom: an applied dial emblem, an engraved crown, a caseback engraving, a watch box lid, each with the emblem alone",
              SRC_W, "1+2", "P", "new-emblem")
        for (mk, name, st, what, feat, place) in WATCHES:
            if mk != maker:
                continue
            p.add(maker, name, "watch",
                  f"Concept art of the {name}, {what}, from {m['desc']}. Key features: {feat}. Maker emblem: {m['emblem']}, appearing only on {place}{EMBLEM_TAIL}",
                  SRC_W + ("; XO-05" if st == "P" else ""), "1+2", st, "" if st == "C" else "new-reference;XO-05-open")
    p.add("Aubertin & Fils", "Full set: watch, box and papers", "flat",
          f"Concept art of a full set from {W['Aubertin & Fils']['desc']}: the Corvanne slim dress watch on its black strap laid in an open dark-green leather box with a cream suede cushion, beside folded cream papers with an embossed seal and only illegible fine print, and an outer cardboard sleeve. A full set is worth twice the watch alone. Maker emblem: {W['Aubertin & Fils']['emblem']}, appearing only on the box lid and the paper's embossed seal{EMBLEM_TAIL}",
          SRC_W, "1+2", "C", "full-set")
    p.h2("Frostline Jewellers and the chains")
    f = W["Frostline Jewellers"]
    p.add("Frostline Jewellers", "Emblem", "emblem",
          f"Brand identity sheet for {f['desc']}, who cut stolen stones without asking. The emblem: {f['emblem']}. Applications along the bottom: a frosted-white ring box, a folded stone paper, a jeweller's loupe case, a chain clasp engraving, each with the emblem alone. Palette chips: frosted white, platinum, yellow gold and black velvet",
          SRC_J, "1+2", "P", "new-emblem")
    for (mk, name, st, what, feat, place) in JEWELS:
        p.add(mk, name, "jewel",
              f"Concept art of {('the ' + name) if not name.startswith('The') else name.replace('The', 'the', 1)}, {what}, made by {f['desc']}. Key features: {feat}. Maker emblem: {f['emblem']}, appearing only as {place}{EMBLEM_TAIL}",
              SRC_J, "2" if name in ("Crew chain piece", "Trophy boss-head pendant", "Car pendant") else "1+2", st,
              "" if st == "C" else "new-item")
    p.h2("Drip: statement furs and the cane and goblet",
         "The pimp-empire Drip tiers from the fashion canon. Maker unassigned in canon; drawn unbranded.")
    for (name, st, sheet, what, feat) in DRIP:
        p.add("Unbranded", name, sheet,
              f"Concept art of {('the ' + name) if not name.startswith('The') else name.replace('The', 'the', 1)}, {what}. Key features: {feat}. No maker emblem anywhere",
              SRC_D, "1+2", st, "aura-Era-2;maker-unassigned")
    p.write()
