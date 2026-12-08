"""Shared style blocks, sheet frames and the prompt registry for the T-002 art bible.

Run build.py from this folder to regenerate every part file. Every prompt is built from
these constants, so a change here changes the whole bible consistently.
"""

STYLE = {
    "character": (
        "Style: professional video-game character concept sheet, confident pencil and ink "
        "linework with muted watercolour and warm grey wash on warm aged cream sketch paper, "
        "faint construction lines and registration marks, realistic adult proportions, grounded "
        "crime-drama realism, soft even studio light, plain paper background with a soft ground "
        "shadow, portrait 2:3."
    ),
    "lineup": (
        "Style: professional video-game faction lineup sheet, pencil and ink linework with muted "
        "watercolour and grey wash on warm aged cream paper, the figures standing side by side at "
        "one shared scale on a common ground line, faint unnumbered height guide lines behind them, "
        "even studio light, landscape 16:9."
    ),
    "emblem": (
        "Style: professional video-game faction identity sheet, flat graphic design in ink and "
        "gouache on warm aged cream paper, the emblem large at the centre with its variations "
        "arranged around it in a tidy grid, a limited palette of the faction's colours plus black "
        "and cream, clean confident edges, landscape 16:9."
    ),
    "creature": (
        "Style: professional video-game creature concept sheet, pencil and ink with grey wash and "
        "selective muted colour on warm aged, slightly stained cream paper, one large full-body "
        "study with a head study and one detail inset, a plain grey adult human silhouette beside "
        "the creature for scale, dramatic but readable light, portrait 2:3."
    ),
    "keyart": (
        "Style: cinematic video-game key art, painterly digital illustration with realistic light "
        "and fine film grain, anamorphic 35 mm lens feel, shallow depth of field, rich but grounded "
        "colour grade, landscape 16:9."
    ),
    "environment": (
        "Style: professional video-game environment concept painting, painterly digital "
        "illustration with accurate perspective and believable materials, eye-level street camera "
        "with a 28 mm lens feel, readable silhouettes, grounded colour grade, landscape 16:9."
    ),
    "vehicle": (
        "Style: professional video-game vehicle concept art, clean digital painting with crisp "
        "linework, realistic materials and reflections, soft even studio lighting, plain pale-grey "
        "backdrop with a soft ground shadow, whole vehicle in frame, 16:9."
    ),
}

NEGATIVE = (
    "Do not include: any text, letters, numbers, captions, labels or signatures; watermarks; "
    "real-world brands, logos, trademarks, or sports and team insignia; real flags or real "
    "political, extremist or religious-order symbols; the face or likeness of any real person; "
    "any character, costume or creature from an existing film, game or comic."
)

ERA1_NEG = (
    "Era 1 image: nothing science-fictional or supernatural is visible: no glowing technology, "
    "no robots or implants on show, no monsters, no magic."
)

VEHICLE_NEG = (
    "No people, no lettering, no number plates with characters, no watermark, no real-world "
    "logos; any badge is an original flat graphic described here."
)

ORIGINAL = "An original character design, not the likeness of any real person or existing fictional character."
ORIGINAL_CREATURE = "An original creature design, not a creature from any existing film, game or comic."

# Sheet frames: the layout part of each prompt.
FRAME = {
    "turnaround": (
        "Turnaround sheet: four full-body views of the same figure at the same scale, left to right "
        "front, side profile, back and three-quarter front, relaxed neutral stance with the arms "
        "slightly away from the body, identical proportions across the views, faint horizontal "
        "guide lines at head, shoulder, waist and knee height."
    ),
    "expressions": (
        "Expression sheet: six head-and-shoulders studies of the same face in a three-by-two grid, "
        "all at the same three-quarter angle and light so only the expression changes, left to right "
        "and top to bottom:"
    ),
    "outfits": (
        "Outfit sheet: full-body figures of the same character in a row at one scale, each in a "
        "three-quarter front stance, one look per figure, left to right:"
    ),
    "action": (
        "Action-pose sheet: four dynamic full-body poses of the same character at one scale with "
        "clear readable silhouettes and motion in the cloth, left to right:"
    ),
    "portrait": (
        "Character portrait: head and torso, three-quarter view, eye-level camera, an 85 mm lens "
        "feel, the background a soft, out-of-focus suggestion of the setting."
    ),
    "lineup": "Rank lineup sheet, left to right:",
    "emblem": "Emblem and colours sheet:",
}


class Registry:
    """Holds every prompt in order and hands out sequential EXT-ART ids."""

    def __init__(self):
        self.items = []

    def add(self, part, subject, sheet, source, era, status, text, short, flags=""):
        pid = "EXT-ART-%03d" % (len(self.items) + 1)
        if "minor" in flags:
            text = text.replace("realistic adult proportions", "realistic, age-appropriate child proportions")
        if era == "1":
            short = guard_short(short, "Nothing sci-fi visible.")
        if "minor" in flags:
            short = guard_short(short, "Age-appropriate, neutral pose, no weapons.")
        if len(short) > 349:
            raise ValueError("compact prompt too long for %s (%d)" % (pid, len(short)))
        self.items.append(dict(id=pid, part=part, subject=subject, sheet=sheet, source=source,
                               era=era, status=status, text=" ".join(text.split()),
                               short=" ".join(short.split()), flags=flags))
        return pid


REG = Registry()


def tail(style, era):
    """The shared ending: style block, negative block, and the Era 1 block where it applies."""
    parts = [STYLE[style], NEGATIVE]
    if era == "1":
        parts.append(ERA1_NEG)
    return " ".join(parts)


def vtail(era):
    parts = [STYLE["vehicle"], VEHICLE_NEG]
    if era == "1":
        parts.append(ERA1_NEG)
    return " ".join(parts)


SHORT_TAIL = {
    "character": "Pencil, ink and wash on cream paper. No text, logos or real likeness.",
    "lineup": "Lineup, pencil and wash on cream paper. No text, logos or real likeness.",
    "emblem": "Flat ink and gouache identity sheet. No text, real logos or real symbols.",
    "creature": "Creature sheet, ink and wash on cream paper, human scale. Original design, no film creature. No text.",
    "keyart": "Cinematic painterly key art, 16:9. No text, logos or real likeness.",
    "environment": "Environment concept painting, 16:9. No text or real logos.",
    "vehicle": "Vehicle concept art, pale-grey studio. No people, text or real logos.",
}


def short(core, style):
    s = core.strip().rstrip(".") + ". " + SHORT_TAIL[style]
    if len(s) > 349:
        # trim the core at a word boundary so the tail always survives
        room = 349 - len(SHORT_TAIL[style]) - 3
        c = core.strip()[:room]
        c = c[: c.rfind(" ")].rstrip(",;:")
        s = c + ". " + SHORT_TAIL[style]
    return s


def guard_short(s, extra):
    """Insert a safeguard sentence before the compact tail, trimming the core so the result stays under 350."""
    if extra in s:
        return s
    tail_txt = next((t for t in SHORT_TAIL.values() if s.endswith(t)), "")
    core = s[: len(s) - len(tail_txt)].rstrip()
    room = 349 - len(tail_txt) - len(extra) - 2
    if len(core) > room:
        core = core[:room]
        core = core[: core.rfind(" ")].rstrip(",;:.") + "."
    return (core + " " + extra + " " + tail_txt).strip()
