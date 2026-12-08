"""Gate 95: the item database. Gathers every racing item into tools/data/item_db.json and prints counts.
Run: python3 -I item_db.py   (after rival_roster.py and prototypes.py)"""
import csv, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import build
B = os.path.join(HERE, "..")
rd = lambda p: list(csv.DictReader(open(p)))
db = {
 "cars": rd(os.path.join(B, "roster_cars.csv")),
 "trims": rd(os.path.join(HERE, "data", "trims.csv")),
 "rivals": rd(os.path.join(HERE, "data", "rivals.csv")),
 "prototypes": rd(os.path.join(HERE, "data", "prototypes.csv")),
 "parts_brands": sorted(build.BRANDS),
}
txt = lambda g: open(os.path.join(B, g)).read()
mk = {}
for g in sorted(os.listdir(B)):
    if g.startswith("gate_") and g[5:7] in [f"{i:02d}" for i in range(11, 21)]:
        for m, n in re.findall(r"^#### (M-\d+) ([^(\n]+)", txt(g), re.M):
            if m != "M-00": mk.setdefault(m, n.strip())
db["makers"] = sorted(mk.items())
json.dump(db, open(os.path.join(HERE, "data", "item_db.json"), "w"), ensure_ascii=False, indent=0)
for k, v in db.items(): print(f"{k}: {len(v)}")
