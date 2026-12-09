"""Gate 44: build ceilings (platform limits) and factory trims. Run: python3 -I ceilings.py [table|trims|write]"""
import os, sys, csv, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build import *
from carcalc import derived

HERE = os.path.dirname(os.path.abspath(__file__))
# body: (headroom over stock SI, hard cap)
PLATFORM = {"kei": (350, 699), "kei_truck": (300, 649), "van": (350, 799), "truck": (400, 849), "wagon": (400, 849),
            "hatch": (450, 899), "coupe": (450, 899), "sedan": (400, 899), "muscle": (400, 899), "gt": (350, 899),
            "exotic": (250, 899), "hyper": (150, 999)}
FLAGSHIP_BONUS = 50        # Gate 4.2: flagship cars (stock SI 700 and up, S class or better) may climb to L, 50 over the body cap
CLS = [(900, "L"), (800, "X"), (700, "S"), (600, "A"), (500, "B"), (400, "C"), (0, "D")]
def cls(si): return next(c for lim, c in CLS if si >= lim)

def ceiling(r):
    head, cap = PLATFORM[r["body"]]
    if int(r["si"]) >= 700 and r["body"] not in ("kei", "kei_truck", "van"): cap += FLAGSHIP_BONUS
    stock = int(r["si"])
    return max(stock, min(cap, stock + head, 999))

def maxbuild(car, r, ti):
    ps = gate27_parts(r["engine"], ti) + gate28_parts(r["engine"], ti)[:2] + gate31_parts(car, ti) + gate32_parts(car, ti) \
         + gate33_parts(car, ti) + gate34_parts(car, ti) + gate35_parts(car, ti) + [tyre_part("Slick", int(r["tyre_mm"]) + 40)]
    return apply(car, ps)[0]

def rows():
    return list(csv.DictReader(open(os.path.join(HERE, "..", "roster_cars.csv"))))

def table():
    R = rows(); by = collections.defaultdict(list)
    for r in R:
        car = car_from_row(r); proto = derived(maxbuild(car, r, 4))["si"]
        by[r["body"]].append((int(r["si"]), ceiling(r), proto))
    print("| Body | Cars | Headroom | Cap | Stock SI (median) | Ceiling (median) | Unlimited Prototype build (median) | Ceiling binds on |")
    print("| --- | --- | --- | --- | --- | --- | --- | --- |")
    for b, v in sorted(by.items(), key=lambda kv: PLATFORM[kv[0]][1]):
        med = lambda i: sorted(x[i] for x in v)[len(v) // 2]
        binds = sum(1 for s, c, p in v if p > c)
        print(f"| {b} | {len(v)} | +{PLATFORM[b][0]} | {PLATFORM[b][1]} | {med(0)} | {med(1)} | {med(2)} | {binds} of {len(v)} |")
    cc = collections.Counter(cls(ceiling(r)) for r in R)
    print("\nCeiling class counts: " + ", ".join(f"{k} {cc[k]}" for k in "DCBASXL"))

if __name__ == "__main__":
    arg = sys.argv[1] if len(sys.argv) > 1 else "table"
    if arg == "table": table()

# ---------------- Factory trims (closes L-50) ----------------
SUFFIX = {"11": "Kai", "12": "Kai", "13": "Stage One", "14": "Stage One", "15": "Leggera", "16": "Hot", "17": "Trail"}
def trim_parts(car, r):
    ps = gate27_parts(r["engine"], 1)[:2] + gate32_parts(car, 1) + gate33_parts(car, 1) + [tyre_part("Performance")]
    if r["source_gate"] == "17": ps = gate27_parts(r["engine"], 1)[:2] + gate32_parts(car, 1, lift=True) + [tyre_part("All-terrain")]
    return ps

def trims():
    R = [r for r in rows() if r["source_gate"] in SUFFIX and r["class"] in "DCBAS" and int(r["year"]) >= 1965]
    bym = collections.defaultdict(list)
    for r in R: bym[r["maker"]].append(r)
    out = []
    for m in sorted(bym):
        n = 0
        for r in sorted(bym[m], key=lambda r: int(r["price"])):
            if n == 3: break
            car = car_from_row(r); c, _ = apply(car, trim_parts(car, r)); d = derived(c)
            if d["si"] < int(r["si"]) + 10: continue      # a trim must be worth having
            n += 1
            out.append(dict(id=r["id"] + "T", base=r["id"], name=f'{r["model"]} {SUFFIX[r["source_gate"]]}', year=r["year"],
                            hp=c["hp"], si=d["si"], cls=d["cls"], base_si=r["si"], base_cls=r["class"],
                            price=int(round(int(r["price"]) + 0.7 * sum(tyre_price(q["name"].split()[0], r["class"]) if q["cat"] == "Tyres"
                                      else price(q, r["class"]) for q in trim_parts(car, r)), -2)), base_price=r["price"], ceiling=ceiling(r)))
    return out

if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] in ("trims", "write"):
    T = trims()
    if sys.argv[1] == "write":
        with open(os.path.join(HERE, "data", "trims.csv"), "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(T[0])); w.writeheader(); w.writerows(T)
    print(len(T), "trims;", collections.Counter((t["base_cls"], t["cls"]) for t in T).most_common(12))
    print(collections.Counter(t["name"].split()[-1] if not t["name"].endswith("Stage One") else "Stage One" for t in T))
