from lib import STYLE, SHEET_NAME, NEG, OUT
from brands import HOUSES, LABELS, SHOEMAKERS, WATCHMAKERS
import os


def build():
    L = []
    a = L.append
    a("# Fortuna Bay fashion and wearables: style guide (EXT-FSH pack)")
    a("")
    a("*Task T-003 · side deliverable for Rachel's review · reads canon, writes none · every visual design in this pack is a [PROPOSAL]*")
    a("")
    a("## How to use this pack")
    a("")
    a("Each prompt is complete on its own. Copy the quoted paragraph into an image generator as written. Every prompt ends with one of the shared style blocks below, so renders of the same sheet type sit together as one set, the way the stock vehicle pack does.")
    a("")
    a("- **Header.** `### EXT-FSH-### · <Maker> · <Item> · <sheet type>`, then `Source · Era · Status`.")
    a("- **Status.** `[CANON item]` means the item, its name and its maker are in the fashion canon (fashion Road to 100 prompt section 8, SB-033 to SB-046, with the originality bible's renames applied). `[PROPOSAL]` means the item itself is new in this pack. Either way the **look** (cut, colour, emblem, detailing) is a proposal: canon names these things but has never drawn them.")
    a("- **Era.** Says which era the item or scene belongs to. \"Era 1 and 2\" means the item stands as an ordinary good in Era 1 and gains its drops, traits, ranks or powers in Era 2.")
    a("- **Names.** Every name is the current one after the originality bible's E1 renames (for example Kazekiri not Hayate, Halberton not Mercer, TIDEWRACK not SALTRAT, Tuyere Hoodie not Anvil Hoodie, Aubertin & Fils not Oberlin, Lantern Hand not Conductor). Names never appear **in** the images: every prompt forbids lettering.")
    a("- **No real-world names in prompts.** Unlike the vehicle pack, which names real cars to steer proportions, this pack never names a real brand, designer or model, even as a reference. Garments are steered by plain garment words (\"a double-breasted dinner jacket\", \"a vulcanised skate shoe\") instead. Fashion trade dress is too easy to reproduce by accident.")
    a("- **Colour words** may be changed freely without touching the rest of a prompt.")
    a("")
    a("## The universal negative block")
    a("")
    a("Every style block below already contains this, so it never needs adding by hand:")
    a("")
    a("> " + NEG + "; the only marks are the fictional emblems described.")
    a("")
    a("It is backed by a list of trade-dress traps that every prompt in the pack was written to avoid. Keep these out of any edit:")
    a("")
    traps = [
        "Side swooshes, three parallel stripes, crossed or stacked side stripes, a side \"jazz stripe\", or any large flowing side logo on a shoe. Every maker here marks the heel and tongue only.",
        "Checkerboard on skate shoes, waffle-grid outsoles, a red-lacquered sole, yellow welt stitching on boots, wheat-coloured nubuck work boots, a green heel tab with perforated side stripes, gold stamped serial numbers on a heel.",
        "Patent-leather mudguards over mesh with an icy translucent sole (the famous basketball silhouette); a ball-shaped pump on a tongue; speckled \"cement\" print on a midsole; side wings on a lace cage; a reflective tongue.",
        "Interlocking-letter monograms, canvas covered in an initials pattern, a camel-black-red check or any tartan lining, a red tab on a jean pocket, a stitched arc on jean back pockets, a square chest label on workwear.",
        "On watches: a crown logo, a cyclops date lens, a triangle pip on a dive bezel with Mercedes-style hands, a wave-pattern dial, a square racing case, a tonneau skeleton case.",
        "No minors: every model and figure is an adult, and nothing in the pack is a children's line.",
    ]
    for t in traps:
        a(f"- {t}")
    a("")
    a("## The shared style blocks")
    a("")
    a("| Code | Sheet type | Used for |")
    a("| --- | --- | --- |")
    use = {
        "flat": "shirts, knitwear, denim, accessories, small leather goods",
        "ghost": "tailoring, coats, jackets, dresses, hoodies",
        "shoe34": "every shoe, second view",
        "shoeside": "every shoe, first view",
        "watch": "every watch",
        "jewel": "chains, pendants, rings, grills, stones",
        "emblem": "each maker's emblem and monogram or repeat",
        "lookbook": "two looks per house and per label",
        "poster": "one drop poster per street label",
        "keyart": "flagships, Release Day, benches, workshops, Fashion Week",
        "grade": "wear grades and counterfeit grades",
        "wardrobe": "faction wardrobe sheets",
    }
    for k in STYLE:
        a(f"| `{k}` | {SHEET_NAME[k]} | {use[k]} |")
    a("")
    for k, v in STYLE.items():
        a(f"**`{k}` ({SHEET_NAME[k]})**")
        a("")
        a("> " + v)
        a("")
    a("## Emblems")
    a("")
    a("Each maker gets one original emblem, described in the same words every time it appears, the way the vehicle pack repeats each marque's badge. Emblems are pictures, never letters, so a generator cannot spell a near-miss of a real wordmark. The six houses also get a **repeat pattern** in place of a lettered monogram, for linings, garment bags and jacquards.")
    a("")
    a("## Models and figures")
    a("")
    a("- Lookbooks use **one original adult model**, \"clearly in their thirties or older\", with an invented face. Gender, build and skin tone vary across the pack; each prompt states them.")
    a("- Wardrobe sheets show adult figures only, with invented faces, and never a named story character (those belong to T-002 and the story program).")
    a("- No real person's likeness, no celebrity styling cues named, no minors anywhere.")
    a("")
    a("## Colour and material language")
    a("")
    a("### The six luxury houses")
    a("")
    a("| House | Colour and material | Emblem | Repeat (in place of a monogram) |")
    a("| --- | --- | --- | --- |")
    for n, h in HOUSES.items():
        a(f"| **{n}** | {h['palette']} | {h['emblem']} | {h['repeat']} |")
    a("")
    a("### The seven street labels")
    a("")
    a("| Label | Colour and material | Emblem |")
    a("| --- | --- | --- |")
    for n, h in LABELS.items():
        a(f"| **{n}** | {h['palette']} | {h['emblem']} |")
    a("")
    a("### The shoe makers")
    a("")
    a("| Maker | Colour and material | Emblem | Where the emblem goes |")
    a("| --- | --- | --- | --- |")
    for n, h in SHOEMAKERS.items():
        a(f"| **{n}** | {h['palette']} | {h['emblem']} | {h['lang']} |")
    a("")
    a("### Watchmakers and the jeweller")
    a("")
    a("| Maker | Dial language | Emblem |")
    a("| --- | --- | --- |")
    for n, h in WATCHMAKERS.items():
        a(f"| **{n}** | {h['dial'] or 'Cut stones, platinum and white gold settings, frosted-white boxes'} | {h['emblem']} |")
    a("")
    a("## Wear and condition words (used in 05_grades.md)")
    a("")
    a("| Grade | What the camera shows |")
    a("| --- | --- |")
    a("| **Mint** | As new: crisp edges, factory creases only, no marks, tags or box present |")
    a("| **Light** | Worn a few times: soft first creases, faint sole wear, a lifted nap, no stains |")
    a("| **Carried** | Clearly lived in: settled creases, scuffs on high points, softened colour, a mended spot |")
    a("| **Worked** | Hard life: deep creases, worn-through edges, stains from rain, blood, smoke or sludge, repairs that show |")
    a("| **Relic** | A history object: heavily faded, cracked, patched and reshaped, yet whole and clearly the same famous piece |")
    a("")
    a("| Counterfeit grade | What a sharp-eyed fence spots |")
    a("| --- | --- |")
    a("| **Street** | Obvious: wrong proportions, glued not stitched, a misdrawn emblem, cheap shiny materials, the wrong box |")
    a("| **Batch** | Fools a passer-by: shape close, but stitch density low, emblem slightly off-centre, foam or lining the wrong shade, stitching that glows under blacklight |")
    a("| **Mirror** | Fools most experts: one tell only, such as a signature detail in the wrong place or a shallow emboss under the loupe |")
    a("| **Ghost** | No tell a bench can find: only the box label's serial block, which matches another known piece, or broken provenance gives it away |")
    a("")
    with open(os.path.join(OUT, "00_style_guide.md"), "w") as f:
        f.write("\n".join(L).rstrip() + "\n")
