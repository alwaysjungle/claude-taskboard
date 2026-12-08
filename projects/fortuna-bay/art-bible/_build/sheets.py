import re
"""Builders that turn a character, faction or creature record into complete prompts."""

from common import REG, FRAME, ORIGINAL, ORIGINAL_CREATURE, tail, vtail, short


def _numbered(items):
    return "; ".join("(%d) %s" % (i + 1, s.rstrip(".")) for i, s in enumerate(items)) + "."


def turnaround(part, c, flags=""):
    text = (f"Character concept art of {c['name']}, {c['body']}. Wearing {c['wear']}. "
            f"{FRAME['turnaround']} {c.get('turn_note', '')} {ORIGINAL} {tail('character', c['era'])}")
    core = f"{c['name']} turnaround (front, side, back, 3/4): {c['short']}"
    return REG.add(part, c['name'], "Turnaround", c['src'], c['era'], c['status'], text,
                   short(core, "character"), c.get('flags', flags))


def expressions(part, c, flags=""):
    names = "; ".join(e.split(":")[0] for e in c['expr'])
    text = (f"Character concept art of {c['name']}, {c['face']}. {FRAME['expressions']} "
            f"{_numbered(c['expr'])} The expressions are drawn, not captioned. {ORIGINAL} "
            f"{tail('character', c['era'])}")
    core = f"{c['name']} expression sheet, six heads: {names}. {c['short_face']}"
    return REG.add(part, c['name'], "Expression sheet", c['src'], c['era'], c['status'], text,
                   short(core, "character"), c.get('flags', flags))


def outfits(part, c, flags=""):
    text = (f"Character concept art of {c['name']}, {c['body']}. {FRAME['outfits']} "
            f"{_numbered(c['outfits'])} Every garment is an original design; any maker named is a "
            f"fictional in-world house, drawn with no visible logo. {ORIGINAL} {tail('character', c['era'])}")
    core = f"{c['name']} outfit sheet, {len(c['outfits'])} looks: {c['short_outfits']}"
    return REG.add(part, c['name'], "Outfit sheet", c['src'], c['era'], c['status'], text,
                   short(core, "character"), c.get('flags', flags))


def action(part, c, flags=""):
    text = (f"Character concept art of {c['name']}, {c['body']}, wearing {c['wear']}. "
            f"{FRAME['action']} {_numbered(c['actions'])} {ORIGINAL} {tail('character', c['era'])}")
    core = f"{c['name']} action poses: {c['short_actions']}"
    return REG.add(part, c['name'], "Action-pose sheet", c['src'], c['era'], c['status'], text,
                   short(core, "character"), c.get('flags', flags))


def keyart(part, c, k, sheet="Key-art portrait", flags=""):
    """k: dict(scene=..., light=..., short=...)."""
    text = (f"Key-art portrait of {c['name']}, {c['body']}, wearing {k.get('wear', c['wear'])}. "
            f"{k['scene']} {k['light']} The figure is the clear focal point, framed from the knees "
            f"up or closer. {ORIGINAL} {tail('keyart', k.get('era', c['era']))}")
    core = f"{c['name']} key art: {k['short']}"
    return REG.add(part, c['name'], sheet, k.get('src', c['src']), k.get('era', c['era']),
                   k.get('status', c['status']), text, short(core, "keyart"), k.get('flags', c.get('flags', flags)))


def portrait(part, c, setting, sshort, flags=""):
    text = (f"Character concept art of {c['name']}, {c['body']}, wearing {c['wear']}. "
            f"{FRAME['portrait']} Setting: {setting} {ORIGINAL} {tail('character', c['era'])}")
    core = f"{c['name']} portrait: {c['short']}; {sshort}"
    return REG.add(part, c['name'], "Character portrait", c['src'], c['era'], c['status'], text,
                   short(core, "character"), c.get('flags', flags))


def lineup(part, f, flags=""):
    text = (f"Faction concept art: {f['name']}, {f['what']}. {FRAME['lineup']} "
            f"{_numbered(f['ranks'])} {f.get('lineup_note', '')} Each figure is an individual with "
            f"their own face, age and build; the group shares a look, not a face. Original character "
            f"designs, not the likeness of any real person or existing fictional group. "
            f"{tail('lineup', f['era'])}")
    core = f"{f['name']} lineup: {f['short_ranks']}"
    return REG.add(part, f['name'], f.get('lineup_sheet', "Lineup sheet"), f['src'], f['era'],
                   f['status'], text, short(core, "lineup"), f.get('flags', flags))


def emblem(part, f, flags=""):
    text = (f"Faction identity concept art for {f['name']}, {f['what']}. {FRAME['emblem']} "
            f"{f['emblem']} Colours: {f['colours']}. Every mark is an original invented design "
            f"that resembles no real organisation's, company's, gang's, nation's or movement's "
            f"insignia. {tail('emblem', f['era'])}")
    core = f"{f['name']} emblem sheet: {f['short_emblem']}"
    return REG.add(part, f['name'], f.get('emblem_sheet', "Emblem and colours sheet"), f['src'],
                   f['era'], f['status'], text, short(core, "emblem"), f.get('flags', flags))


def scene(part, f, s, flags=""):
    """A turf, scene or set-piece painting for a faction. s: dict(sheet, scene, short, style)."""
    style = s.get('style', 'environment')
    text = (f"{s.get('lead', 'Concept art for')} {f['name']}, {f['what']}. {s['scene']} "
            f"{s.get('note', '')} {tail(style, s.get('era', f['era']))}")
    core = f"{f['name']}, {s['sheet'].lower()}: {s['short']}"
    return REG.add(part, f['name'], s['sheet'], s.get('src', f['src']), s.get('era', f['era']),
                   s.get('status', f['status']), text, short(core, style), s.get('flags', f.get('flags', flags)))


def livery(part, owner, v, flags=""):
    """v: dict(id, name, kind, body, livery, short, era, src, status)."""
    real = "roster-name-real-word" in v.get('flags', flags)
    named = ("" if real else f" and named in the game as {v['name']}")
    liv = re.sub(r";? ?drawn by ID and kind because[^.]*\.", ".", v['livery'])
    text = (f"Concept art of the {owner[4:] if owner.startswith('The ') else owner} crew livery on the roster's {v['id']}, a fictional {v['kind']} "
            f"({v['body']}), redrawn as an original design{named}. "
            f"Livery: {liv} Front three-quarter view at standing eye level, stock ride height "
            f"unless the livery says otherwise. {vtail(v.get('era', '1'))}")
    core = f"{owner} livery on {v['id']} ({v['kind']}): {v['short']}"
    return REG.add(part, owner, "Crew-vehicle livery", v['src'], v.get('era', '1'), v.get('status', '[LOOK PROPOSED]'),
                   text, short(core, "vehicle"), v.get('flags', flags))


def creature(part, b, flags=""):
    text = (f"Creature concept sheet of {b['name']}, {b['body']}. {b.get('sheet_note', '')} "
            f"{ORIGINAL_CREATURE} {tail('creature', b['era'])}")
    core = f"{b['name']} creature sheet: {b['short']}"
    return REG.add(part, b['name'], b.get('sheet', "Creature sheet"), b['src'], b['era'], b['status'],
                   text, short(core, "creature"), b.get('flags', flags))


def lair(part, b, flags=""):
    text = (f"Key art of {b['name']} in its lair: {b['lair']} {b.get('lair_light', '')} "
            f"The creature is shown as described: {b['body_short']}. {ORIGINAL_CREATURE} "
            f"{tail('keyart', b['era'])}")
    core = f"{b['name']} lair key art: {b['lair_short']}"
    return REG.add(part, b['name'], "Lair key art", b['src'], b['era'], b['status'], text,
                   short(core, "keyart"), b.get('flags', flags))


def trophy(part, b, flags=""):
    text = (f"Concept art of the trophy mount of {b['name'][0].lower() + b['name'][1:] if b['name'].startswith('The ') else b['name']} in a player's base: {b['trophy']} "
            f"The trophy is a taxidermy and metalwork piece, lit like a museum exhibit in a dark "
            f"private room; no people. {ORIGINAL_CREATURE} {tail('keyart', b['era'])}")
    core = f"{b['name']} trophy mount: {b['trophy_short']}"
    return REG.add(part, b['name'], "Trophy-mount view", b['src'], b['era'], b['status'], text,
                   short(core, "keyart"), b.get('flags', flags))


def bossaction(part, b, flags=""):
    text = (f"Key art of the {b['name'][4:] if b['name'].startswith('The ') else b['name']} fight: {b['fight']} {ORIGINAL_CREATURE} {tail('keyart', b['era'])}")
    core = f"{b['name']} fight key art: {b['fight_short']}"
    return REG.add(part, b['name'], "Fight key art", b['src'], b['era'], b['status'], text,
                   short(core, "keyart"), b.get('flags', flags))
