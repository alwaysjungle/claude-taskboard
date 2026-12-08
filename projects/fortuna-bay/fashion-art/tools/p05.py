from lib import Part, EMBLEM_TAIL
from brands import SHOEMAKERS as S, HOUSES as H, LABELS as L, WATCHMAKERS as W

SRC_W = "Fashion prompt §7 (skins with patina); SB-033; SB-038"
SRC_C = "Fashion prompt §8 (The Mirror Trade); SB-046; SB-038"

ITEMS = {
 "gold_cage": dict(
   maker="Updraft Athletic", item="Updraft 7 \"Gold Cage\"",
   base="the Updraft 7 \"Gold Cage\", a basketball high-top whose black leather overlays are embossed with a welded chain-link fence texture over gold mesh underlays, with gold-tipped laces and a black cupsole",
   emblem=S["Updraft Athletic"]["emblem"], place="the tongue and the perforated heel vent panel",
   wear={
    "Mint": ("box-fresh, with paper still in the toe and the original box, lid and spare gold-tipped laces beside it", "the crisp chain-link emboss, the unworn outsole tread, the untouched gold mesh"),
    "Light": ("worn a handful of times: one soft first crease across the toe box, faint dust on the outsole", "the first toe crease, a faint dust line in the tread, a bright but slightly lifted gold mesh"),
    "Carried": ("clearly played in: settled creases, scuffs on the toe and heel, the gold mesh dulled and slightly frayed, sole edges greyed", "a deep toe crease, a heel scuff, the frayed gold mesh"),
    "Worked": ("a hard life: deep creases, the toe cap scraped through to the lining, dried mud and a brown blood spatter on the side, the outsole worn smooth at the ball, one lace replaced with a plain black lace", "the scraped toe cap, the blood spatter, the bald outsole"),
    "Relic": ("a famous pair that has lived a whole history: leather cracked like old paint, gold mesh worn to threads, the midsole yellowed, the heel re-glued with a visible seam, yet whole and unmistakably the same shoe", "the cracked leather, the yellowed midsole, the re-glued heel seam"),
   },
   fake={
    "Street": ("an obvious fake: the toe too bulky and the collar too low, the chain-link emboss printed flat instead of pressed, shiny plastic-looking leather, glue squeezed out along the sole, the emblem drawn with the strokes the wrong way round", "the flat printed chain-link, the glue squeeze-out, the misdrawn emblem"),
    "Batch": ("a decent fake that fools a passer-by: shape nearly right, but stitching spaced too wide, the emblem a little off-centre on the tongue, and the gold mesh a brassy yellow", "the wide stitch spacing, the off-centre tongue emblem, a blacklight inset where the side stitching glows bright blue-white"),
    "Mirror": ("a fake that fools most experts, with a single tell: under the loupe the chain-link emboss is shallower than a real pair's", "a side-by-side loupe view of a deep real emboss and the shallow fake emboss, the otherwise perfect tongue emblem, the perfect stitching"),
    "Ghost": ("a fake no bench can find: every material, stitch and emboss perfect; shown beside its box, whose label carries a barcode-like serial block that is identical in pattern to the label of a second, genuine box placed beside it", "two box labels side by side with matching serial-block patterns, the perfect emboss, the perfect stitching"),
   }),
 "velvet_twelve": dict(
   maker="Maison Vellacourt", item="The Velvet Twelve",
   base="the Velvet Twelve, a midnight-black double-breasted velvet dinner jacket with silk-faced peak lapels, a nipped waist and a single red stitch at the left lapel buttonhole",
   emblem=H["Maison Vellacourt"]["emblem"], place="the covered-button backs and the woven neck label",
   wear={
    "Mint": ("as delivered, on a padded hanger with its black garment bag, the velvet pile perfect", "the perfect pile, the crisp lapel roll, the single red stitch"),
    "Light": ("worn to a few dinners: the velvet pile slightly crushed at the elbows and the seat of the back", "the crushed elbow pile, the lapel roll softened, the red stitch intact"),
    "Carried": ("a favourite jacket: shiny crushed pile at the cuffs and elbows, a faint cigar burn on one lapel, a button re-sewn with slightly different thread", "the shiny cuffs, the small burn, the re-sewn button"),
    "Worked": ("a jacket that has seen violence: a torn pocket, rain spots that dried pale, a dark wine-and-blood stain down one front, silk lapel facing fraying", "the torn pocket, the dried stain, the frayed facing"),
    "Relic": ("a legend's jacket: velvet worn bald in patches and faded to charcoal, the lining replaced, a bullet hole neatly darned, the single red stitch still there", "the bald velvet, the darned hole, the surviving red stitch"),
   },
   fake={
    "Street": ("an obvious fake: flat cheap polyester velvet, a boxy waist, lapels too narrow, three red stitches instead of one, glued-on buttons", "the flat synthetic pile, the three red stitches, the glued buttons"),
    "Batch": ("a decent fake: right shape and real velvet, but the single red stitch is on the right lapel instead of the left, and the lining jacquard repeat is too large", "the wrong-side red stitch, the oversized lining repeat, a blacklight inset where the red thread glows"),
    "Mirror": ("a near-perfect fake with one tell: the red stitch is a slightly brighter red than the house's red", "a colour comparison of the true red stitch and the brighter fake stitch, the perfect pile, the perfect lapel"),
    "Ghost": ("a perfect fake: nothing wrong with the jacket at all; its tell is a missing provenance, shown as a blank house ledger page beside it where a genuine jacket's client entry would be", "the perfect jacket, a blank ledger page, a genuine ledger page with an entry written in illegible script"),
   }),
 "tuyere": dict(
   maker="BLOCKSMITH", item="Tuyere Hoodie",
   base="the Tuyere Hoodie, a Crown-purple 500 gsm heavyweight hoodie with a large raised gold-thread emblem on the chest and gold metal aglets on thick gold drawcords",
   emblem=L["BLOCKSMITH"]["emblem"], place="the gold-thread chest embroidery",
   wear={
    "Mint": ("folded fresh from the drop bag, the purple deep and even", "the dense raised embroidery, the bright aglets, the crisp rib"),
    "Light": ("worn a few times: fleece slightly softened, cuffs relaxed", "the softened cuff rib, a little pilling under the arm, the embroidery still bright"),
    "Carried": ("an everyday hoodie: purple faded unevenly, pilling at the cuffs, one aglet missing and the cord knotted", "the faded purple, the missing aglet, the pilling"),
    "Worked": ("a hoodie that lives on the street: torn kangaroo pocket, cigarette burns, sludge stains at the hem, frayed gold embroidery", "the torn pocket, the sludge stain, the frayed embroidery"),
    "Relic": ("a block legend's hoodie: purple faded to lavender, cuffs cut off, embroidery worn half bald, patched elbows, yet unmistakably an original", "the lavender fade, the half-bald embroidery, the patched elbow"),
   },
   fake={
    "Street": ("an obvious fake: thin fleece, a printed flat gold emblem instead of raised embroidery, plastic aglets painted gold", "the flat print, the painted plastic aglet flaking, the thin fleece edge"),
    "Batch": ("a decent fake: heavy enough, embroidered, but the hammer in the emblem strikes from the wrong side and the purple is a shade too blue", "the mirrored emblem, the off-shade purple beside a true swatch, a blacklight inset of glowing stitching"),
    "Mirror": ("a near-perfect fake with one tell: only two sparks fly off the hammer in the embroidery instead of three", "the two-spark embroidery beside a three-spark original, the perfect fleece, the perfect aglets"),
    "Ghost": ("a perfect fake: the hoodie is flawless; its drop bag's sealed tag carries a numbered-run block that matches the tag of another hoodie from the same drop laid beside it", "two drop tags with matching run-block patterns, the flawless embroidery, the flawless aglets"),
   }),
 "corvanne": dict(
   maker="Aubertin & Fils", item="Corvanne",
   base="the Corvanne, a slim 38 mm polished steel dress watch with a silvered guilloché sunburst dial, slim baton indices, leaf hands and a black leather strap",
   emblem=W["Aubertin & Fils"]["emblem"], place="the dial below the hands and the crown",
   wear={
    "Mint": ("unworn in its box with papers, protective film still on the caseback", "the unscratched polish, the crisp guilloché, the film on the caseback"),
    "Light": ("worn carefully: hairline scratches on the clasp, the strap creased once", "the hairline clasp scratches, the creased strap, the perfect dial"),
    "Carried": ("worn daily: desk-diving swirls on the case, a strap darkened by wear, a small ding on one lug", "the swirl marks, the lug ding, the darkened strap"),
    "Worked": ("a watch that has been through fights: a deep gouge on the case side, a cracked crystal edge, a replacement strap of the wrong colour, a service crown that is not original", "the gouge, the crystal crack, the non-original crown"),
    "Relic": ("a famous old watch: case polished soft and rounded by decades, dial patinated to warm cream with a spotted edge, hands slightly faded, still running", "the soft polished case, the patinated dial, the faded hands"),
   },
   fake={
    "Street": ("an obvious fake: a thick case, a printed flat dial with no guilloché texture, hands too short, a light hollow feel and a quartz-like seconds hand", "the flat printed dial, the short hands, the thick case side"),
    "Batch": ("a decent fake: right size, textured dial, but the escape-wheel emblem has the wrong number of teeth and the caseback shows a plain undecorated movement", "the emblem tooth count, the plain movement through the caseback, the slightly rough polish"),
    "Mirror": ("a near-perfect fake with one tell: the watch weighs a few grams light on a jeweller's scale beside the genuine piece", "a jeweller's scale under the fake with a slightly lower dial reading than one under the genuine watch (dials with marks only, no readable numbers), the perfect dial, the perfect movement"),
    "Ghost": ("a perfect fake: case, dial, movement and weight all right; it is betrayed only by its forged papers, whose embossed seal is pressed a hair off-centre compared with a real certificate", "two certificates' embossed seals side by side, the perfect dial, the perfect movement"),
   }),
}


def build(pack):
    p = Part(pack, "05_grades.md", "Part 5: Wear grades and counterfeit grades",
             "Four canon items (one sneaker, one house piece, one label piece, one watch), each shown at the five wear grades (Mint, Light, Carried, Worked, Relic; fashion prompt §7) and the four counterfeit grades (Street, Batch, Mirror, Ghost; SB-046). "
             "Every counterfeit sheet shows the tells a sharp-eyed fence would spot, in loupe insets. The grading systems are Era 2; in Era 1 clothes simply get dirty and knock-off stalls are world. "
             "Which specific tell each grade carries is a [PROPOSAL]; SB-046 fixes only how many tells each grade has.")
    for key, it in ITEMS.items():
        p.h2(f"{it['maker']} · {it['item']}")
        for g, (state, insets) in it["wear"].items():
            p.add(it["maker"], it["item"], "grade",
                  f"Condition reference sheet: {it['base']}, at wear grade {g}: {state}. Loupe insets show {insets}. Maker emblem: {it['emblem']}, appearing only on {it['place']}{EMBLEM_TAIL}",
                  SRC_W, "2", "C", f"wear-{g}", sheet_label=f"wear grade: {g}")
        for g, (state, insets) in it["fake"].items():
            p.add(it["maker"], it["item"], "grade",
                  f"Counterfeit reference sheet: a fake of {it['base']}, at counterfeit grade {g}, {state}. Loupe insets show the tells: {insets}. The genuine maker emblem for comparison: {it['emblem']}{EMBLEM_TAIL}",
                  SRC_C, "2", "C", f"fake-{g};tells-proposal", sheet_label=f"counterfeit grade: {g}")
    p.h2("The fence's bench")
    p.add("Unbranded", "Authentication kit", "flat",
          "Concept art of a fence's authentication kit laid out on a scarred wooden bench: a handheld blacklight torch, a jeweller's loupe, a small digital scale with a blank screen, a thick dog-eared reference book closed with coloured tabs, cotton gloves, tweezers, a soft brush and a pair of sneakers waiting to be checked. No maker emblems anywhere",
          SRC_C, "2", "C", "SB-038-tools")
    p.add("Unbranded", "Provenance tag", "flat",
          "Concept art of a provenance record for a grail taken from a named boss: a heavy brass luggage-style tag on a waxed cord, its face engraved with an ornate scroll that is deliberately illegible, a wax seal, and a creased photograph of a pair of sneakers on a dark floor, all laid beside the sneakers themselves. No maker emblems anywhere",
          "Fashion prompt §7 (provenance)", "2", "P", "provenance-look")
    p.write()
