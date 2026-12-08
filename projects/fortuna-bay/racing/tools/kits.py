"""Gate 53: body kit makers and coverage. Run: python3 -I kits.py"""
import csv, os, collections
HERE = os.path.dirname(os.path.abspath(__file__))
# maker: (origin, styles, bodies)
MAKERS = {
 "Oni-Gawara Aero":      ("JP", ["Street", "Aero"], ["coupe", "sedan", "hatch", "gt"]),
 "Hachimaki Works":      ("JP", ["Street", "Retro"], ["coupe", "sedan", "hatch", "kei", "wagon", "kei_truck"]),
 "Shinkiro Design":      ("JP", ["Street"], ["coupe", "sedan", "hatch", "kei", "wagon", "gt", "van", "exotic"]),
 "Rokusho Widebody":     ("JP", ["Widebody"], ["coupe", "sedan", "hatch", "kei", "gt", "muscle"]),
 "Shitamachi Van Works": ("JP", ["Street", "Widebody"], ["van", "kei", "kei_truck", "truck"]),
 "Hot Iron Customs":     ("US", ["Street", "Drag"], ["muscle", "sedan", "truck", "coupe", "wagon"]),
 "Sunset Coachcraft":    ("US", ["Boulevard"], ["muscle", "sedan", "truck", "van", "wagon", "gt"]),
 "Baja Line Fabrication":("US", ["Off-road"], ["truck", "van", "kei_truck", "wagon", "hatch"]),
 "Vetta Aero":           ("IT", ["Aero"], ["exotic", "gt", "coupe", "hyper"]),
 "Skerry Composites":    ("NO", ["Aero"], ["exotic", "hyper", "gt", "coupe", "hatch"]),
 "Breitbau Werke":       ("DE", ["Widebody", "Aero"], ["coupe", "gt", "sedan", "exotic", "hatch", "muscle", "wagon", "hyper"]),
 "Halden & Pike":        ("UK", ["Retro", "Street"], ["coupe", "hatch", "sedan", "gt", "exotic", "wagon", "hyper"]),
}
STYLE = {"Street": 1.0, "Retro": 1.2, "Boulevard": 1.3, "Off-road": 1.4, "Aero": 1.4, "Drag": 1.4, "Widebody": 2.25}
KIT_BASE = {"D": 2000, "C": 3500, "B": 5000, "A": 8000, "S": 14000, "X": 25000, "L": 40000}

def kits_for(r):
    return [(m, s) for m, (o, styles, bodies) in MAKERS.items() if r["body"] in bodies for s in styles]

if __name__ == "__main__":
    R = list(csv.DictReader(open(os.path.join(HERE, "..", "roster_cars.csv"))))
    buy = [r for r in R if r["source_gate"] not in ("18", "19", "20")]
    per = [len({m for m, s in kits_for(r)}) for r in buy]
    fit = sum(len(kits_for(r)) for r in buy)
    styles = sum(len(v[1]) for v in MAKERS.values())
    print(f"{len(MAKERS)} makers, {styles} styles; buyable cars {len(buy)}: fewest makers per car {min(per)}, median {sorted(per)[len(per)//2]}; full-kit fitments {fit}")
    print("price range", min(KIT_BASE.values()) * min(STYLE.values()), max(KIT_BASE.values()) * max(STYLE.values()))
