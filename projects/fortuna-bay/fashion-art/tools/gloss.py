"""Builds inline garment and emblem notes so lookbook and wardrobe prompts are self-contained."""
import re
from brands import HOUSES, LABELS, SHOEMAKERS, WATCHMAKERS


def _short(what):
    w = re.split(r", (?:the|from|made|named|which|whose|worn|shown|an?) ", what)[0]
    w = re.sub(r",? (laid flat|folded|laid side by side|shown together|coiled in a spiral|graphic side up)$", "", w)
    return w


def _entries():
    import p01, p02, p03, p04
    E = []  # (name, maker, short)
    for mk, items in list(p01.PIECES.items()) + list(p02.PIECES.items()):
        for it in items:
            name = it[0]
            if "," in name:
                continue
            base = name[4:] if name.startswith("The ") else name
            E.append((base, mk, _short(it[3]) + "; " + it[4].split(";")[0]))
    for mk, items in p03.MODELS.items():
        for it in items:
            E.append((it[0], mk, _short(it[3]) + ", " + it[5]))
    for g in p03.GRAILS:
        E.append((g[1], g[0], g[3].split(";")[0]))
    for it in p04.WATCHES:
        E.append((it[1], it[0], it[4].split(",")[0] + ", " + it[4].split(",")[1]))
    for it in p04.JEWELS:
        base = it[1][4:] if it[1].startswith("The ") else it[1]
        E.append((base, it[0], it[4].split(",")[0]))
    E.sort(key=lambda e: -len(e[0]))
    return E


ALL = {}
for d in (HOUSES, LABELS, SHOEMAKERS, WATCHMAKERS):
    ALL.update(d)


def notes(text):
    found, seen, t = [], set(), text
    for name, mk, short in _entries():
        if name in t and name not in seen:
            seen.add(name)
            found.append(f"{name} ({mk}): {short}")
            t = t.replace(name, "")
    makers = [m for m in ALL if m in text or any(f.split(" (")[1].startswith(m) for f in found)]
    out = ""
    if found:
        out += " Garment notes: " + "; ".join(found) + "."
    if makers:
        out += " Emblems, each drawn small only where its maker puts it: " + "; ".join(f"{m}, {ALL[m]['emblem']}" for m in makers) + "."
    return out
