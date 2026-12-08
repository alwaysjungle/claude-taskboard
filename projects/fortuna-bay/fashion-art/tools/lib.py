"""Shared helpers for the T-003 fashion prompt pack generator."""
import csv, os

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

NEG = ("No lettering, no readable text or numbers, no watermark, no real-world logos, monograms, "
       "wordmarks, stripes, swooshes, checks or trade dress")

STYLE = {
 "flat": ("Style: professional video-game fashion concept art, photoreal product rendering, top-down flat lay "
          "on a matte warm-grey card surface, soft even overhead studio light, fabric texture, stitching and "
          "hardware in sharp focus, whole item in frame with a clear margin, 4:5. No people. " + NEG +
          "; the only marks are the fictional emblems described."),
 "ghost": ("Style: professional video-game fashion concept art, photoreal ghost-mannequin product shot (the "
           "garment holds its worn shape with nobody inside it), front view, plain pale-grey seamless backdrop, "
           "soft even studio light, fabric texture, stitching and hardware in sharp focus, whole garment in frame, "
           "4:5. No people. " + NEG + "; the only marks are the fictional emblems described."),
 "shoe34": ("Style: professional video-game footwear concept art, photoreal product rendering, a single right "
            "shoe in front three-quarter view at shoe height, floating just above a plain pale-grey seamless "
            "backdrop with a soft contact shadow, soft even studio light, materials and stitching in sharp focus, "
            "whole shoe in frame, 4:3. No people. " + NEG + "; the only marks are the fictional emblems described."),
 "shoeside": ("Style: professional video-game footwear concept art, photoreal product rendering, a single right "
              "shoe in exact lateral side profile, toe pointing right, on a plain pale-grey seamless backdrop with "
              "a soft ground shadow, soft even studio light, materials and stitching in sharp focus, whole shoe in "
              "frame, 3:2. No people. " + NEG + "; the only marks are the fictional emblems described."),
 "watch": ("Style: professional video-game accessory concept art, photoreal macro product photograph, the watch "
           "lying at a slight angle on dark slate, hands set at ten past ten, soft raking light that shows dial "
           "texture and case finishing, shallow depth of field, 1:1. No people. " + NEG +
           "; dial numerals are plain batons or dots, and the only marks are the fictional emblems described."),
 "jewel": ("Style: professional video-game accessory concept art, photoreal product photograph, the piece laid "
           "on deep black velvet, a single soft spotlight from upper left, crisp highlights and true metal and "
           "stone colour, shallow depth of field, 1:1. No people. " + NEG +
           "; the only marks are the fictional emblems described."),
 "emblem": ("Style: professional video-game brand identity concept sheet, clean flat graphic design on an "
            "off-white board: the emblem large at centre in its true colours, a one-colour version beside it, "
            "and a row of small applications along the bottom, each carrying the emblem alone, 16:9. " + NEG +
            "; the emblem must look nothing like any real brand's mark."),
 "lookbook": ("Style: professional video-game fashion concept art, photoreal editorial lookbook image, one "
              "original adult model, clearly in their thirties or older, with an invented face that resembles no "
              "real person, full-length pose, setting and light as described, 2:3. " + NEG +
              "; the only marks are the fictional emblems described."),
 "poster": ("Style: street-label drop poster artwork, bold screen-printed look in two to four flat ink colours "
            "with slight registration drift, printed on cheap paper and shown flat, 2:3. No lettering, numbers, "
            "dates or readable text of any kind, no watermark, no real-world logos or trade dress; the only mark "
            "is the fictional label emblem described."),
 "keyart": ("Style: professional video-game environment concept art, cinematic digital painting, wide interior "
            "view at standing eye level, rich practical lighting, any people are adults with invented faces that "
            "resemble no real person, 16:9. No readable signage, lettering or numbers, no watermark, "
            "no real-world logos, brands or trade dress; the only marks are the fictional emblems described."),
 "grade": ("Style: professional video-game item-condition reference sheet, photoreal product rendering on a "
           "plain pale-grey backdrop, the item large at left and three circular magnified loupe insets at right "
           "showing the details named, thin plain leader lines from each inset to its spot, soft even studio "
           "light, 16:9. No people. " + NEG + "; the only marks are the fictional emblems described."),
 "wardrobe": ("Style: professional video-game costume concept sheet, clean digital painting, the adult figures "
              "described standing full-length in front view in a line-up on a plain pale-grey backdrop, small "
              "detail callouts of key pieces floating around them, even studio light, every face invented and "
              "resembling no real person, 16:9. " + NEG + "; the only marks are the fictional emblems described."),
}

SHEET_NAME = {
 "flat": "flat lay", "ghost": "ghost mannequin", "shoe34": "sneaker three-quarter",
 "shoeside": "side profile", "watch": "watch macro", "jewel": "jewellery on black velvet",
 "emblem": "emblem sheet", "lookbook": "lookbook", "poster": "drop poster", "keyart": "key art",
 "grade": "grade sheet", "wardrobe": "wardrobe sheet",
}

EMBLEM_TAIL = "; an original flat graphic with no lettering, nothing like any real brand's mark."


class Pack:
    def __init__(self):
        self.n = 0
        self.rows = []

    def nid(self):
        self.n += 1
        return f"EXT-FSH-{self.n:03d}"


class Part:
    def __init__(self, pack, fname, title, intro):
        self.pack, self.fname = pack, fname
        self.lines = [f"# {title}", "", intro.strip(), ""]

    def h2(self, text, note=None):
        self.lines += [f"## {text}", ""]
        if note:
            self.lines += [note.strip(), ""]

    def add(self, maker, item, sheet, body, source, era, status, flags="", sheet_label=None):
        """body is the prompt text before the style block."""
        pid = self.pack.nid()
        label = sheet_label or SHEET_NAME[sheet]
        body = body.strip()
        if not body.endswith("."):
            body += "."
        prompt = body + " " + STYLE[sheet]
        st = "[CANON item]" if status == "C" else "[PROPOSAL]"
        era_txt = {"1": "Era 1", "2": "Era 2", "1+2": "Era 1 and 2"}.get(era, era)
        self.lines += [f"### {pid} · {maker} · {item} · {label}",
                       f"Source: {source} · Era: {era_txt} · Status: {st}", "",
                       "> " + prompt, ""]
        self.pack.rows.append(dict(id=pid, file=self.fname, maker=maker, item=item, sheet_type=label,
                                   source_ids=source, era=era_txt, status=st.strip("[]"), flags=flags))
        return pid

    def write(self):
        os.makedirs(OUT, exist_ok=True)
        with open(os.path.join(OUT, self.fname), "w") as f:
            f.write("\n".join(self.lines).rstrip() + "\n")


def write_index(pack):
    with open(os.path.join(OUT, "08_index.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["id", "file", "maker", "item", "sheet_type", "source_ids",
                                          "era", "status", "flags"])
        w.writeheader()
        for r in pack.rows:
            w.writerow(r)
