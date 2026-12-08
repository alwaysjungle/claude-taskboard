"""Regenerate parts 0 to 8 of the T-002 art bible (part 9 is written by p09_review.py)."""
import csv, os, importlib
from common import REG
import p00_style

OUT = os.path.normpath(os.path.join(os.path.dirname(__file__), ".."))
MODULES = ["p01_leads", "p02_antagonists", "p03_supporting", "p04_houses", "p05_factions", "p06_bosses"]


def write(name, body):
    with open(os.path.join(OUT, name), "w") as f:
        f.write(body.rstrip() + "\n")


def main():
    mods = []
    for m in MODULES:
        try:
            mod = importlib.import_module(m)
        except ModuleNotFoundError:
            continue
        mod.build()
        mods.append(mod)
    write("00_style_guide.md", p00_style.text())
    for mod in mods:
        items = [i for i in REG.items if i['part'] == mod.PART]
        lines = [mod.INTRO.strip(), "", "Prompts in this part: %d (%s to %s)." % (
            len(items), items[0]['id'], items[-1]['id']), ""]
        current = None
        for i in items:
            sec = getattr(mod, "SECTIONS", {}).get(i['id'])
            if sec:
                lines += ["## " + sec, ""]
            lines += ["### %s · %s · %s" % (i['id'], i['subject'], i['sheet']),
                      "Source: %s · Era: %s · Status: %s" % (i['source'], i['era'], i['status']), "",
                      "> " + i['text'], ""]
        write(mod.PART, "\n".join(lines))
    with open(os.path.join(OUT, "07_index.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["id", "file", "subject", "sheet_type", "source_ids", "era", "status", "flags"])
        for i in REG.items:
            w.writerow([i['id'], i['part'], i['subject'], i['sheet'], i['source'], i['era'], i['status'], i['flags']])
    lines = ["# Compact prompts (under 350 characters)", "",
             "One short version of every prompt in the bible, keyed by ID, for generators with tight limits. "
             "Each keeps the subject's identifying details and ends with a short style-and-negative tail. "
             "Use the full prompt whenever the generator allows it; Era 1 subjects still follow the Era line "
             "(nothing sci-fi or supernatural visible).", ""]
    for i in REG.items:
        lines.append("- **%s** (%s · %s): %s" % (i['id'], i['subject'], i['sheet'], i['short']))
    write("08_compact_prompts.md", "\n".join(lines))
    ids = [i['id'] for i in REG.items]
    assert len(ids) == len(set(ids))
    assert all(len(i['short']) < 350 for i in REG.items)
    counts = {}
    for i in REG.items:
        counts[i['part']] = counts.get(i['part'], 0) + 1
    print(counts, "total", len(REG.items))
    try:
        import p09_review
        write("09_director_review.md", p09_review.text(REG, mods))
    except ModuleNotFoundError:
        pass


if __name__ == "__main__":
    main()
